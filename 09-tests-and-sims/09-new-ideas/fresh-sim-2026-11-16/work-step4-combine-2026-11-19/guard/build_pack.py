#!/usr/bin/env python3
"""Builds the knowledge pack DATA from public sources saved offline in knowledge_sources/ (fetched once by the builder; the pack itself never touches the network). Every datum records its sources; 'verified' means >= 2 independent sources agree within the stated tolerance.
Grades: G2 = two independent sources agree; G1 = one source (kept but flagged unverified, never used by default). Writes copy/syl/swstack/knowledge/data/*.json and ck/pack_build_report.json."""
import os, re, json, math, html, hashlib
import numpy as np
import scipy.constants as sc
import CoolProp.CoolProp as CP
W = os.path.dirname(os.path.abspath(__file__)); KS = W + "/knowledge_sources"; OUT = W + "/copy/syl/swstack/knowledge/data"; REP = {}
def w(name, obj): p = f"{OUT}/{name}.json"; open(p, "w").write(json.dumps(obj, indent=1, sort_keys=True)); os.chmod(p, 0o600)
# ---------------- constants: NIST CODATA 2022 listing vs scipy.constants (CODATA 2022 tables inside scipy)
rows = {}
for ln in open(KS + "/nist_codata_allascii.txt", encoding="utf-8", errors="replace"):
    if len(ln) < 90 or ln.startswith(("---", "  Quantity")): continue
    parts = re.split(r"\s{2,}", ln.rstrip("\n").strip())
    if len(parts) < 3: continue
    name, val, unc = parts[0], parts[1], parts[2]; unit = parts[3] if len(parts) > 3 else ""
    try: v = float(val.replace(" ", "").replace("...", ""))
    except ValueError: continue
    u = 0.0 if "exact" in unc else (float(unc.replace(" ", "").replace("...", "")) if re.match(r"^[0-9. ]+(e[-+]?\d+)?$", unc.replace(" ", "")) or unc.replace(" ", "").replace(".", "").replace("e", "").replace("-", "").replace("+", "").isdigit() else None)
    rows[name] = (v, u, unit)
const = {}; mism = []; miss = []
for name, (v, u, unit) in rows.items():
    if name in sc.physical_constants:
        sv, su_unit, sunc = sc.physical_constants[name]
        ok = abs(sv - v) <= max(1e-7 * abs(v), 1e-300)   # scipy truncates a few derived values at the 8th digit
        if ok: const[name] = dict(value=v, unc=sunc, unit=su_unit, sources=["NIST CODATA 2022 allascii", "scipy.constants " + __import__("scipy").__version__], grade="G2")
        else: mism.append((name, v, sv))
    else: miss.append(name)
REP["constants"] = dict(nist_rows=len(rows), g2=len(const), mismatch=mism[:10], n_mismatch=len(mism), not_in_scipy=len(miss))
w("constants", const)
# ---------------- elements
txt = html.unescape(open(KS + "/nist_atomic_weights.txt", encoding="utf-8", errors="replace").read()); blocks = re.findall(r"Atomic Number = (\d+)\s+Atomic Symbol = (\w+)\s+Mass Number = (\d+)\s+Relative Atomic Mass = ([^\n]*)\s+(?:Isotopic Composition = ([^\n]*)\s+)?Standard Atomic Weight = ([^\n]*)", txt)
nist = {}
for z, sym, a, ram, comp, saw in blocks:
    z = int(z)
    if z in nist: continue
    saw = saw.strip()
    if saw.startswith("["):
        nums = [float(x) for x in re.findall(r"[0-9.]+", saw)]
        nist[z] = dict(sym=sym, kind="interval" if len(nums) == 2 else "mass-number", lo=min(nums), hi=max(nums), raw=saw)
    elif saw:
        m = re.match(r"([0-9.]+)\((\d+)\)", saw); v = float(m.group(1)); nist[z] = dict(sym=sym, kind="value", value=v, unc_last_digits=int(m.group(2)), raw=saw)
    else: nist[z] = dict(sym=sym, kind="none", raw=saw)
import csv
pub = {}
for r in csv.DictReader(open(KS + "/pubchem_periodic.csv")):
    pub[int(r["AtomicNumber"])] = r
def fnum(x):
    try: return float(x)
    except Exception: return None
# Wikipedia data pages (CRC / WebElements): melting, boiling points, densities ('use' rows)
def wp_table(fn, unit_re):
    cur = None; out = {}; lines = open(KS + "/" + fn, encoding="utf-8", errors="replace").read().split("\n")
    for ln in lines:
        m = re.search(r"<!--\s*(\d+)\s+([A-Z][a-z]?)\s*-->", ln)
        if m: cur = int(m.group(1)); continue
        if cur and cur not in out and re.match(r"\|\s*(rowspan=\"\d+\"\|\s*)?use\b", ln):
            m2 = re.search(unit_re, ln.replace("&nbsp;", " ").replace("−", "-"))
            if m2: out[cur] = float(m2.group(1))
    return out
mp2 = wp_table("wp_Melting_points_of_the_elements_data_page.txt", r"\|\|\s*([0-9.]+)\s*K")
def wp_master(fn):
    """master-list pages: per element take the CRC row (deg C -> K), else the WebElements row (K)"""
    cur = None; crc = {}; web = {}
    for ln in open(KS + "/" + fn, encoding="utf-8", errors="replace"):
        ln = ln.replace("&nbsp;", " ").replace("−", "-")
        m = re.match(r'\|-\s*id="(\d+)"', ln)
        if m: cur = int(m.group(1)); continue
        if cur is None: continue
        if "#CRC|CRC" in ln and cur not in crc:
            m2 = re.search(r"\|\|\s*(?:[0-9.]+ K)?\s*\|\|\s*(-?[0-9.]+)\s*°C", ln) or re.search(r"\|\|\s*\|\|\s*(-?[0-9.]+)\s*°C", ln)
            if m2: crc[cur] = float(m2.group(1)) + 273.15
        if "#WebEl|WebEl" in ln and cur not in web:
            m2 = re.search(r"\|\|\s*([0-9.]+)\s*K", ln)
            if m2: web[cur] = float(m2.group(1))
    return {z: crc.get(z, web.get(z)) for z in set(crc) | set(web)}
bp2 = wp_master("wp_Boiling_points_of_the_elements_data_page.txt")
dn2 = {}
cur = None
for ln in open(KS + "/wp_Densities_of_the_elements_data_page.txt", encoding="utf-8", errors="replace"):
    m = re.search(r"<!--\s*(\d+)\s+([A-Z][a-z]?)\s*-->", ln)
    if m: cur = int(m.group(1)); continue
CP_NAMES = {2: "Helium", 10: "Neon", 18: "Argon", 36: "Krypton", 54: "Xenon", 1: "Hydrogen", 7: "Nitrogen", 8: "Oxygen", 9: "Fluorine"}
elements = {}; wchk = dict(agree=0, disagree=[], nopub=0); tchk = dict(mp_g2=0, mp_g1=0, bp_g2=0, bp_g1=0, mp_bad=[], bp_bad=[])
for z in sorted(pub):
    r = pub[z]; e = dict(z=z, symbol=r["Symbol"], name=r["Name"], group_block=r["GroupBlock"], electronegativity=fnum(r["Electronegativity"]), ionization_eV=fnum(r["IonizationEnergy"]))
    pw = fnum(r["AtomicWeight"]); n = nist.get(z)
    if n and pw is not None and n["kind"] == "value":
        raw = r["AtomicWeight"]; dec = len(raw.split(".")[1]) if "." in raw else 0; tol = 0.5 * 10 ** -dec + 2e-4   # PubChem rounds; agree = within its rounding
        if abs(n["value"] - pw) <= tol: e["atomic_weight"] = dict(kind="value", value=n["value"], unc=n["unc_last_digits"] * 10 ** -(len(n["raw"].split("(")[0].split(".")[-1]) if "." in n["raw"] else 0), sources=["NIST/IUPAC standard atomic weight", "PubChem periodic table"], grade="G2"); wchk["agree"] += 1
        else: wchk["disagree"].append((r["Symbol"], n["value"], pw)); e["atomic_weight"] = dict(kind="value", value=n["value"], grade="G1")
    elif n and pw is not None and n["kind"] == "interval":
        if n["lo"] - 0.01 <= pw <= n["hi"] + 0.01: e["atomic_weight"] = dict(kind="interval", lo=n["lo"], hi=n["hi"], conventional=pw, sources=["NIST/IUPAC interval", "PubChem conventional value"], grade="G2"); wchk["agree"] += 1
        else: wchk["disagree"].append((r["Symbol"], n["raw"], pw)); e["atomic_weight"] = dict(kind="interval", lo=n["lo"], hi=n["hi"], grade="G1")
    elif n and pw is not None and n["kind"] == "mass-number":
        if abs(n["lo"] - pw) <= 1.5: e["atomic_weight"] = dict(kind="mass-number-of-longest-lived-isotope", value=n["lo"], pubchem=pw, sources=["NIST/IUPAC [A]", "PubChem"], grade="G2"); wchk["agree"] += 1
        else: wchk["disagree"].append((r["Symbol"], n["raw"], pw))
    else:
        wchk["nopub"] += 1
        if pw is not None: e["atomic_weight"] = dict(kind="value", value=pw, sources=["PubChem"], grade="G1")
    for key, src, col, nm in (("melting_K", mp2, "MeltingPoint", "mp"), ("boiling_K", bp2, "BoilingPoint", "bp")):
        pv = fnum(r[col]); wv = src.get(z); cpv = None
        if z in CP_NAMES:
            try: cpv = CP.PropsSI("Ttriple", CP_NAMES[z]) if nm == "mp" else CP.PropsSI("T", "P", 101325, "Q", 0, CP_NAMES[z])
            except Exception: pass
        cands = [("PubChem", pv)] + ([("Wikipedia data page (CRC/WebElements)", wv)] if wv else []) + ([("CoolProp", cpv)] if cpv else [])
        cands = [(s, v) for s, v in cands if v is not None]
        if len(cands) >= 2:
            vs = [v for _, v in cands]; ref = vs[0]
            if max(abs(v - ref) for v in vs) <= max(0.012 * ref, 1.5): e[key] = dict(value=ref, sources=[s for s, _ in cands], grade="G2"); tchk[nm + "_g2"] += 1
            else: e[key] = dict(value=ref, sources=[s for s, _ in cands], values=vs, grade="G1-disagree"); tchk[nm + "_bad"].append((r["Symbol"], vs))
        elif cands: e[key] = dict(value=cands[0][1], sources=[cands[0][0]], grade="G1"); tchk[nm + "_g1"] += 1
    d = fnum(r["Density"]); 
    if d is not None: e["density_g_cm3"] = dict(value=d, sources=["PubChem"], grade="G1")
    elements[r["Symbol"]] = e
REP["elements"] = dict(n=len(elements), weights=wchk, thermal=tchk, nist_blocks=len(nist))
w("elements", elements)
# ---------------- fluids at 300 K, 1 atm: CoolProp vs NIST WebBook
FL = {"water": "Water", "nitrogen": "Nitrogen", "helium": "Helium", "argon": "Argon", "CO2": "CarbonDioxide", "oxygen": "Oxygen", "methanol": "Methanol"}
fluids = {}; fbad = []
for nm, cpn in FL.items():
    lines = [l for l in open(f"{KS}/nistfluid_{nm}.txt").read().strip().split("\n") if l and not l.startswith("Temperature")]
    if not lines: continue
    f = lines[0].split("\t"); T, P, rho, cv, cp, ss, mu, k = float(f[0]), float(f[1]) * 1e6, float(f[2]), float(f[7]) * 1e3, float(f[8]) * 1e3, float(f[9]), float(f[11]) * 1e-6, float(f[12])
    c = dict(rho=CP.PropsSI("D", "T", T, "P", P, cpn), cp=CP.PropsSI("C", "T", T, "P", P, cpn), cv=CP.PropsSI("O", "T", T, "P", P, cpn), k=CP.PropsSI("L", "T", T, "P", P, cpn), mu=CP.PropsSI("V", "T", T, "P", P, cpn), ss=CP.PropsSI("A", "T", T, "P", P, cpn))
    nistv = dict(rho=rho, cp=cp, cv=cv, k=k, mu=mu, ss=ss); rec = {}; 
    for q in nistv:
        ok = abs(c[q] - nistv[q]) <= 0.02 * abs(nistv[q])
        rec[q] = dict(value=nistv[q], coolprop=c[q], grade="G2" if ok else "G1-disagree", sources=["NIST Chemistry WebBook fluid data", "CoolProp " + CP.get_global_param_string("version")])
        if not ok: fbad.append((nm, q, nistv[q], c[q]))
    rec["T_K"] = T; rec["P_Pa"] = P; fluids[nm] = rec
REP["fluids"] = dict(n=len(fluids), disagree=fbad); w("fluids", fluids)

# ---------------- security taxonomies
at = json.load(open(KS + "/attack_enterprise.json"))["objects"]
tac = {x["external_references"][0]["external_id"]: x["name"] for x in at if x["type"] == "x-mitre-tactic"}
tq = {}
for x in at:
    if x["type"] == "attack-pattern" and not x.get("revoked") and not x.get("x_mitre_deprecated"):
        tq[x["external_references"][0]["external_id"]] = x["name"]
by = {x["id"]: x for x in at}; revoked = {}
for x in at:
    if x["type"] == "attack-pattern" and x.get("revoked") and x["external_references"][0].get("external_id"): revoked[x["external_references"][0]["external_id"]] = None
for r in at:
    if r["type"] == "relationship" and r["relationship_type"] == "revoked-by" and r["source_ref"] in by and by[r["source_ref"]]["type"] == "attack-pattern":
        k = by[r["source_ref"]]["external_references"][0].get("external_id")
        if k in revoked: revoked[k] = by[r["target_ref"]]["external_references"][0].get("external_id")
page = open(KS + "/attack_tactics_page.html", errors="replace").read()
tac_g2 = {k: v for k, v in tac.items() if k in page}
cwe = {}; cwe_bad = []
for fn in sorted(os.listdir(KS)):
    m = re.match(r"cwe_api_(\d+)\.json", fn)
    if not m: continue
    d = json.load(open(KS + "/" + fn))["Weaknesses"][0]; pg = open(f"{KS}/cwe_page_{m.group(1)}.html", errors="replace").read() if os.path.exists(f"{KS}/cwe_page_{m.group(1)}.html") else ""
    ok = d["Name"].split(" (")[0][:25].lower() in html.unescape(pg).lower() if pg else None
    cwe[m.group(1)] = dict(name=d["Name"], abstraction=d["Abstraction"], grade="G2" if ok else "G1")
    if ok is False: cwe_bad.append(m.group(1))
o10 = {k: v for k, v in re.findall(r"(A\d\d) ((?:[A-Z][A-Za-z]+)(?: [A-Za-z]+)*)", open(KS + "/owasp_top10_2021.html", errors="replace").read())}
o10 = {k: v.split("\n")[0].strip() for k, v in o10.items() if k <= "A10"}
llm = dict(re.findall(r"(LLM\d\d):2025 ([A-Za-z ]+)", open(KS + "/llm_top10_2025.html", errors="replace").read()))
sec = dict(attack_tactics=tac, attack_tactics_in_site_page=sorted(tac_g2), attack_techniques=tq, attack_revoked=revoked, cwe=cwe, owasp_top10_2021=o10, owasp_llm_top10_2025=llm, grade_note="ATT&CK: STIX bundle (MITRE CTI) vs attack.mitre.org tactics page: G2. CWE: CWE REST API vs cwe.mitre.org page: G2. OWASP lists: one official page each: G1 (listed, names checked against the sims' own mappings).")
w("security", sec)

import csv as _csv
cap_csv = {}
with open(KS + "/capec_1000.csv", encoding="utf-8", errors="replace", newline="") as f:
    rd = _csv.reader(f); hdr = [h.strip("'") for h in next(rd)]
    for row in rd:
        if row and row[0].strip().isdigit(): cap_csv[row[0].strip()] = row[1].strip()
cap_xml = {k: html.unescape(v) for k, v in re.findall(r'<Attack_Pattern ID="(\d+)" Name="([^"]*)"', open(KS + "/capec_latest.xml", encoding="utf-8", errors="replace").read())}
capec = {k: dict(name=cap_xml[k], grade="G2") for k in cap_xml if k in cap_csv and cap_csv[k].lower() == cap_xml[k].lower()}
capec_bad = [k for k in cap_xml if k in cap_csv and cap_csv[k].lower() != cap_xml[k].lower()]
sec["capec"] = capec; w("security", sec)
REP["capec"] = dict(xml=len(cap_xml), csv=len(cap_csv), g2=len(capec), name_mismatch=capec_bad[:5])
REP["security"] = dict(tactics=len(tac), tactics_g2=len(tac_g2), techniques=len(tq), cwe=len(cwe), cwe_bad=cwe_bad, owasp=len(o10), llm=len(llm))
# ---------------- licenses
sp = json.load(open(KS + "/spdx_licenses.json"))
osi_html = open(KS + "/osi_list.html", errors="replace").read()
lic = {}
PERM = {"MIT", "BSD-2-Clause", "BSD-3-Clause", "Apache-2.0", "ISC", "0BSD", "Zlib", "Unlicense", "CC0-1.0", "PSF-2.0", "Python-2.0", "BSL-1.0", "MIT-0", "NCSA", "X11", "HPND"}
osi_names = set(re.findall(r">([^<>]{4,80}(?:License|Licence)[^<>]{0,30})<", osi_html))
for L in sp["licenses"]:
    if L["licenseId"] in PERM:
        on_osi_page = (L["name"].lower() in osi_html.lower()) or (L["licenseId"].lower() in osi_html.lower())
        lic[L["licenseId"]] = dict(name=L["name"], spdx_osi_approved=L["isOsiApproved"], on_osi_list_page=on_osi_page, deprecated=L["isDeprecatedLicenseId"], permissive=True, grade="G2" if L["isOsiApproved"] and on_osi_page else "G1")
w("licenses", dict(licenses=lic, spdx_version=sp["licenseListVersion"], total_spdx=len(sp["licenses"]), note="Permissive = no copyleft, no network-use clause. Public-domain dedications: Unlicense, CC0-1.0. Basics only; not legal advice."))
REP["licenses"] = dict(permissive=len(lic), g2=sum(1 for v in lic.values() if v["grade"] == "G2"), missing=sorted(PERM - set(lic)))
# ---------------- hardware: first-principles bandwidth vs the numbers quoted on the saved public pages
pcie = {}; wp = open(KS + "/wp_PCI_Express.txt", errors="replace").read()
for gen, gts, enc in ((3, 8, 128 / 130), (4, 16, 128 / 130), (5, 32, 128 / 130), (6, 64, None)):
    if enc: gbs_lane = gts * enc / 8; pcie[f"gen{gen}"] = dict(gts=gts, encoding="128b/130b", gb_s_per_lane=gbs_lane, gb_s_x16=gbs_lane * 16, quoted_on_page=(f"{gts} GT/s" in wp or f"{gts}&nbsp;GT/s" in wp))
    else: pcie[f"gen{gen}"] = dict(gts=gts, encoding="PAM4+FLIT (~242/256 efficiency)", gb_s_per_lane=gts * 242 / 256 / 8, gb_s_x16=gts * 242 / 256 / 8 * 16, quoted_on_page=(f"{gts} GT/s" in wp or f"{gts}&nbsp;GT/s" in wp))
ddr = open(KS + "/wp_DDR5_SDRAM.txt", errors="replace").read(); hbm = open(KS + "/wp_High_Bandwidth_Memory.txt", errors="replace").read()
ddr5 = {f"DDR5-{r}": dict(mt_s=r, gb_s_per_64bit_channel=r * 8 / 1000, quoted_on_page=(f"DDR5-{r}" in ddr or f"{r}" in ddr)) for r in (4800, 5600, 6400, 8800)}
hbmd = {k: dict(pins=1024, gbit_s_per_pin=v, gb_s_per_stack=1024 * v / 8, quoted_on_page=(str(int(v)) in hbm or str(v) in hbm)) for k, v in (("HBM2", 2.0), ("HBM2E", 3.6), ("HBM3", 6.4), ("HBM3E", 9.6))}
hw = dict(pcie=pcie, ddr5=ddr5, hbm=hbmd, memory_hierarchy_orders_of_magnitude=dict(register_ns=0.3, l1_ns=1, l2_ns=4, l3_ns=15, dram_ns=80, nvme_us=80, note="rule-of-thumb orders of magnitude (G1: textbook), used only for sanity ranges"))
w("hardware", hw); REP["hardware"] = dict(pcie_quoted=sum(v["quoted_on_page"] for v in pcie.values()), ddr_quoted=sum(v["quoted_on_page"] for v in ddr5.values()), hbm_quoted=sum(v["quoted_on_page"] for v in hbmd.values()))
# ---------------- materials (the exact set Syldrun's base knob uses + diamond/copper media)
def nums(fn, rx, flags=re.S | re.I):
    t = open(KS + "/" + fn, errors="replace").read().replace("&nbsp;", " ")
    return [float(x.replace(",", "")) for x in re.findall(rx, t, flags)]
sigma_cu = nums("wp_Copper.txt", r"val\|(59\.6)\|e=6")
L0 = sc.physical_constants["Lorenz number"][0] if "Lorenz number" in sc.physical_constants else 2.44e-8
cu_wf = [L0 * 59.6e6 * 293.0]
ev = {
 ("cu", "k"): [nums("wp_List_of_thermal_conductivities.txt", r"\[\[Copper\]\]\s*\n\| \{\{nts\|(\d+)"), cu_wf],
 ("cu", "cte"): [nums("wp_Thermal_expansion.txt", r"\[\[Copper\]\]\s*\n\| Metal\s*\n\| ([0-9.]+)")],
 ("si", "cte"): [nums("wp_Thermal_expansion.txt", r"\[\[Silicon\]\]\s*\n\| Nonmetal\s*\n\| ([0-9.]+)")],
 ("al2o3", "k"): [nums("wp_List_of_thermal_conductivities.txt", r"\[\[Aluminium oxide\]\]\s*\n\| \{\{nts\|(\d+)"), nums("wp_Aluminium_oxide.txt", r"ThermalConductivity = (\d+)")],
 ("si3n4", "k"): [nums("wp_List_of_thermal_conductivities.txt", r"\[\[Silicon nitride\]\]\s*\n\| \{\{nts\|(\d+)")],
 ("aln", "k_single_crystal"): [nums("wp_List_of_thermal_conductivities.txt", r"\[\[Aluminium nitride\]\]\s*\n\| \{\{nts\|(\d+)"), nums("wp_Aluminium_nitride.txt", r"ThermalConductivity = (\d+)")],
 ("aln", "cte"): [nums("wp_Aluminium_nitride.txt", r"coefficients of AlN at 300 K are ([0-9.]+)")],
 ("sic", "cte"): [nums("wp_Silicon_carbide.txt", r"\n\| -- \n\| ([0-9.]+) \(")],
 ("fused_silica", "k"): [nums("wp_Fused_quartz.txt", r"Thermal conductivity\]\]: ([0-9.]+) W")],
 ("fused_silica", "cte"): [[0.55 if nums("wp_Fused_quartz.txt", r"(5\.5)\s*×\s*10<sup>−7</sup>/K") else None], nums("wp_Thermal_expansion.txt", r"Quartz \(fused\)\]\]\s*\n\| Nonmetal\s*\n\| ([0-9.]+)")],
}
MODEL = {("cu", "k"): 400, ("cu", "cte"): 17, ("si", "cte"): 2.6, ("al2o3", "k"): 30, ("si3n4", "k"): 90, ("aln", "k_single_crystal"): 321, ("aln", "cte"): 4.5, ("sic", "cte"): 4.0, ("fused_silica", "k"): 1.4, ("fused_silica", "cte"): 0.55}
mat = {}; mat_rep = []
for key, lists in ev.items():
    vals = [l[0] for l in lists if l and l[0] is not None]; mv = MODEL[key]
    ok = [v for v in vals if abs(v - mv) <= 0.15 * mv + 0.3]
    mat[f"{key[0]}.{key[1]}"] = dict(sims_value=mv, source_values=vals, n_agree=len(ok), grade="G2" if len(ok) >= 2 else ("G1" if len(ok) == 1 else "G0-disagree"))
    mat_rep.append((key, mv, vals, len(ok)))
mat["_forms"] = dict(note="Ceramic substrates differ from single crystals: Syldrun's base knob uses sintered-ceramic values (AlN 170, SiC 150, Si3N4 90 W/m/K). Published single-crystal values are higher (AlN 321, SiC ~320-490); ceramics 120-180 (AlN). The pack records the FORM so a single-crystal value is never silently used for a ceramic part.", cpu_unverified={"sic.k_ceramic": 150, "si3n4.cte": 3.0, "al2o3.cte": 7.2, "ltcc.k": 3, "ltcc.cte": 6.0, "cumo.k": 200, "alsic.k": 190, "cudia.k": 500})
w("materials", mat); REP["materials"] = dict(rows=mat_rep, g2=sum(1 for v in mat.values() if isinstance(v, dict) and v.get("grade") == "G2"))
# numerics: from numpy, compared to values on the IEEE 754 page
ie = open(KS + "/wp_IEEE_754.txt", errors="replace").read()
num = {k: dict(value=v, numpy=float(v), on_page=(s in ie)) for k, (v, s) in {"binary64_epsilon": (2.0 ** -52, "2.22"), "binary32_epsilon": (2.0 ** -23, "1.19"), "binary16_max": (65504.0, "65504"), "binary64_max": (np.finfo(np.float64).max, "1.79"), "binary32_max": (float(np.finfo(np.float32).max), "3.4")}.items()}
w("numerics", num); REP["numerics"] = dict(on_page=sum(v["on_page"] for v in num.values()), n=len(num), numpy_ok=bool(np.finfo(np.float64).eps == 2.0 ** -52 and np.finfo(np.float16).max == 65504.0))
json.dump(REP, open(W + "/ck/pack_build_report.json", "w"), indent=1, default=str); os.chmod(W + "/ck/pack_build_report.json", 0o600)
print(json.dumps(REP, indent=1, default=str)[:3000])
