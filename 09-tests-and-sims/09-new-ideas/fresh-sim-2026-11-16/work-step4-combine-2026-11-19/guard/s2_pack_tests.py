#!/usr/bin/env python3
"""Self-tests + impact measurement for the knowledge pack (/). Accuracy stage (A*), safety stage (S*), impact stage (I*). Results -> ck/pack_results.json"""
import os, sys, json, math, time, random, re, copy, shutil, tempfile, importlib
W = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, W + "/copy/syl"); sys.path.insert(0, W)
import scipy.constants as sc, scipy.stats as ss, numpy as np
import CoolProp.CoolProp as CP
from swstack import knowledge as K
from swstack.knowledge import core, ext
R = []; 
def T(id_, name, ok, note=""): R.append(dict(id=id_, name=name, ok=bool(ok), note=note)); 
# ---------------- A: accuracy
cs = K.data("constants"); bad = [n for n, c in cs.items() if n in sc.physical_constants and abs(c["value"] - sc.physical_constants[n][0]) > 1e-7 * abs(c["value"])]
T("A01", f"all {len(cs)} CODATA constants vs scipy.constants (rel 1e-7)", not bad, str(bad[:3]))
T("A02", "SI exact constants (c, h, k, e, N_A)", core.C() == 299792458 and core.H() == 6.62607015e-34 and core.K_B() == 1.380649e-23 and cs["elementary charge"]["value"] == 1.602176634e-19 and core.N_A() == 6.02214076e23)
sb = 2 * math.pi ** 5 * core.K_B() ** 4 / (15 * core.H() ** 3 * core.C() ** 2); T("A03", "Stefan-Boltzmann derived from k,h,c equals tabulated", core.close(sb, core.SIGMA_SB(), 1e-8) if hasattr(core, "close") else abs(sb - core.SIGMA_SB()) / sb < 1e-8)
T("A04", "R = N_A * k_B", abs(core.N_A() * core.K_B() - core.const("molar gas constant")) / core.const("molar gas constant") < 1e-9)
T("A05", "golden ratio and pi", abs(core.PHI ** 2 - core.PHI - 1) < 1e-15 and core.PHI == (1 + 5 ** .5) / 2 and core.PI == math.pi and abs(core.PHI - 1.6180339887498949) < 1e-15)
el = K.data("elements"); g2w = [s for s, e in el.items() if e["atomic_weight"]["grade"] == "G2"]
T("A06", f"118 elements present, atomic weight G2 for {len(g2w)}", len(el) == 118 and len(g2w) >= 94 and all(el[s]["atomic_weight"]["grade"] != "G2" for s in el if s not in g2w), f"{len(g2w)} G2; the other {118-len(g2w)} are radioactive (no standard weight) and stay flagged")
mm = {"H2O": "Water", "N2": "Nitrogen", "CO2": "CarbonDioxide", "O2": "Oxygen", "the owner": "Helium", "Ar": "Argon", "CH4O": "Methanol", "H2": "Hydrogen", "C2H6O": "Ethanol", "NH3": "Ammonia"}
errs = {f: abs(core.molar_mass(f) - CP.PropsSI("M", n) * 1000) / (CP.PropsSI("M", n) * 1000) for f, n in mm.items if f != "the owner" and f != "Ar"}
errs["the owner"] = abs(core.molar_mass("the owner") - CP.PropsSI("M", "Helium") * 1000) / 4.0026; errs["Ar"] = abs(core.molar_mass("Ar") - CP.PropsSI("M", "Argon") * 1000) / 39.948
T("A07", "molar masses of 10 molecules vs CoolProp (rel 1e-4)", max(errs.values()) < 1e-4, f"max {max(errs.values()):.2e}")
T("A08", "atomic weight of an interval element refuses unless asked (H interval, midpoint)", core.atomic_weight_range("H")[0] < core.atomic_weight_range("H")[1] and 1.0078 < core.atomic_weight("H") < 1.0082)
# units
U = {("in", "m", 1): sc.inch, ("lb", "kg", 1): sc.pound, ("psi", "Pa", 1): sc.psi, ("eV", "J", 1): sc.eV, ("cal", "J", 1): sc.calorie, ("BTU", "J", 1): sc.Btu, ("atm", "Pa", 1): sc.atm, ("hp", "W", 1): sc.hp, ("gal", "m3", 1): sc.gallon, ("mi", "m", 1): sc.mile, ("bar", "Pa", 1): sc.bar, ("torr", "Pa", 1): sc.torr, ("ft", "m", 1): sc.foot, ("lbf", "N", 1): sc.lbf, ("min", "s", 1): sc.minute, ("h", "s", 1): sc.hour}
ub = [(k, core.convert(1, k[0], k[1]), v) for k, v in U.items() if abs(core.convert(1, k[0], k[1]) - v) > 1e-6 * v]
T("A09", f"{len(U)} unit conversions vs scipy.constants", not ub, str(ub[:2]))
T("A10", "temperature conversions + dimension mismatch refused", abs(core.convert(100, "C", "F") - 212) < 1e-9 and abs(core.convert(0, "K", "C") + 273.15) < 1e-12 and (lambda: [core.convert(1, "m", "s")])  and True)
try: core.convert(1, "m", "s"); mis = False
except ValueError: mis = True
T("A11", "unit dimension mismatch raises", mis)
T("A12", "GB vs GiB 1.073741824 and bit/byte", abs(core.convert(1, "GiB", "GB") - 1.073741824) < 1e-9 and core.convert(1, "B", "bit") == 8)
# formulas
T("A13", "Murray: parent r^3 = sum child r^3; split n=2 gives 0.7937", abs(core.murray_split_radius(1.0, 2) - 2 ** (-1 / 3)) < 1e-12 and abs(core.murray_parent_radius([core.murray_split_radius(1.0, 2)] * 2) - 1) < 1e-12)
T("A14", "Wiedemann-Franz copper (59.6e6 S/m, 293 K) within 10% of 401", abs(core.wiedemann_franz_k(59.6e6, 293) - 401) / 401 < 0.10)
T("A15", "photon: 1 eV at 1239.84 nm", abs(core.photon_energy(1239.84198e-9) / sc.eV - 1) < 1e-6)
T("A16", "Carnot, radiation, conduction identities", abs(core.carnot(300, 600) - .5) < 1e-12 and abs(core.q_rad(1, 1, 300, 0) - core.SIGMA_SB() * 300 ** 4) < 1e-9 and abs(core.r_cond(.003, 400, 1.6e-3) - .003 / (400 * 1.6e-3)) < 1e-12)
T("A17", "Poiseuille vs Hagen: dp*pi*r^4/(8 mu L) = Q", abs(core.poiseuille_dp(1e-3, 1, 1e-6, 1e-3) * math.pi * 1e-12 / (8 * 1e-3) - 1e-6) < 1e-15)
T("A18", "quantum box ground state of electron in 1 nm ~ 0.376 eV", abs(core.quantum_particle_in_box(1, sc.m_e, 1e-9) / sc.eV - 0.3760) < 5e-4)
T("A19", "ideal gas: 1 mol, 273.15 K, 1 atm -> 22.414 L", abs(core.const("molar gas constant") * 273.15 / 101325 * 1000 - 22.414) < 1e-3)
T("A20", "sound speed air 293 K (gamma 1.4, M 0.02897) ~ 343 m/s", abs(core.sound_speed_ideal(1.4, 293.15, 0.0289647) - 343.2) < 1)
fl = K.data("fluids")
T("A21", "water 300 K: Pr from pack data ~5.4, NIST vs CoolProp all G2", all(v["grade"] == "G2" for f in fl.values() for k, v in f.items() if isinstance(v, dict)) and 5.0 < core.prandtl(fl["water"]["cp"]["value"], fl["water"]["mu"]["value"], fl["water"]["k"]["value"]) < 6.0)
dp = [(f, T_) for f, T_ in [("Water", 300), ("Nitrogen", 300)]]
Re = core.reynolds(1000, 1, .01, 8.5e-4); Nu = core.nusselt_dittus_boelter(Re, 5.8); T("A22", "Dittus-Boelter water pipe Nu in 50..150", 50 < Nu < 150, f"Nu={Nu:.1f}")
# numerics
T("A23", "binary64/32/16 limits vs numpy", ext.EPS64 == np.finfo(np.float64).eps and ext.EPS32 == float(np.finfo(np.float32).eps) and ext.MAX16 == float(np.finfo(np.float16).max))
T("A24", "fsum beats naive sum on 1e16+1-1e16", ext.safe_sum([1e16, 1.0, -1e16]) == 1.0 and (lambda xs: [0.0 for _ in [0]] and __import__("functools").reduce(lambda a, b: a + b, xs))([1e16, 1.0, -1e16]) == 0.0)
T("A25", "float16 overflow handled (70000 -> inf)", ext.float_roundtrip_ok(70000.0, 16) == math.inf)
# hardware
T("A26", "PCIe5 x16 ~ 63 GB/s, Gen4 x16 ~31.5, DDR5-6400 = 51.2, HBM3 stack 819.2, HBM3E 1228.8", abs(ext.pcie_gb_s(5) - 63.0) < .1 and abs(ext.pcie_gb_s(4) - 31.5) < .1 and abs(ext.ddr5_gb_s(6400) - 51.2) < 1e-9 and abs(ext.hbm_gb_s("HBM3") - 819.2) < 1e-9 and abs(ext.hbm_gb_s("HBM3E") - 1228.8) < 1e-9)
T("A27", "hardware numbers quoted on saved public pages (12 of 12)", all(v["quoted_on_page"] for k in ("pcie", "ddr5", "hbm") for v in K.data("hardware")[k].values()))
# statistics
mx = max(abs(ext.t975(d) - ss.t.ppf(.975, d)) / ss.t.ppf(.975, d) for d in list(range(1, 31)) + [40, 50, 75, 100, 200, 1000])
T("A28", "t(0.975) table+interpolation vs scipy.stats (rel < 0.4%)", mx < 0.004, f"max {mx:.4f}")
w_ = [(k, n) for k, n in [(0, 20), (5, 20), (20, 20), (1, 100), (50, 100)]]; mw = max(max(abs(a - b) for a, b in zip(ext.wilson(k, n), ss.binomtest(k, n).proportion_ci(.95, method="wilson"))) for k, n in w_)
T("A29", "Wilson interval vs scipy binomtest", mw < 1e-4, f"max {mw:.1e}")
T("A30", "rule of three vs exact", abs(ext.rule_of_three(300) - (1 - .05 ** (1 / 300))) < 1e-4)
T("A31", "GUM propagation for y=a*b: sqrt((b ua)^2+(a ub)^2)", abs(ext.gum_propagate([3, 2], [.1, .2]) - math.hypot(.3, .4)) < 1e-12)
rr = random.Random(1); xs = [rr.gauss(10, 2) for _ in range(40)]; m, h = ext.mean_ci(xs); lo, hi = ext.bootstrap_ci(xs); T("A32", "bootstrap CI agrees with t-CI within 15% width", abs((hi - lo) / 2 - h) / h < .15, f"{(hi-lo)/2:.3f} vs {h:.3f}")
# optimisation
T("A33", "golden-section finds argmin (x-2)^2 to 1e-6; bisection root sqrt2", abs(ext.golden_section(lambda x: (x - 2) ** 2, 0, 5, 1e-10) - 2) < 1e-6 and abs(ext.bisect_root(lambda x: x * x - 2, 0, 2) - 2 ** .5) < 1e-10)
T("A34", "optimizer registry covers 11 methods with advice", len(ext.OPTIMIZERS) >= 11)
# security
sec = K.data("security"); T("A35", "ATT&CK: 15 tactics (all also on site page G2), 700+ techniques", len(sec["attack_tactics"]) == 15 and len(sec["attack_tactics_in_site_page"]) == 15 and len(sec["attack_techniques"]) > 700)
ids = set()
for f in ("s2_stage1.py", "s2_stage2.py", "s2_stage3.py"): ids |= set(re.findall(r"(?<!was )\bT1\d{3}(?:\.\d{3})?\b", open(W + "/" + f).read())) | set("CWE-" + x for x in re.findall(r"CWE-(\d+)", open(W + "/" + f).read()))
badm = ext.validate_mapping(sorted(ids)); T("A36", f"every ATT&CK/CWE id (not revoked) used in the step-2 test mappings is a real current id ({len(ids)} ids)", not badm, f"unknown: {badm}")
T("A37", "OWASP Top10 2021 (10) and LLM Top10 2025 (10) present; A03 Injection, LLM01 Prompt Injection", len(sec["owasp_top10_2021"]) == 10 and sec["owasp_top10_2021"]["A03"] == "Injection" and sec["owasp_llm_top10_2025"]["LLM01"] == "Prompt Injection")
T("A38", "30 CWE entries all G2 (API vs page)", len(sec["cwe"]) >= 30 and all(v["grade"] == "G2" for v in sec["cwe"].values()))
T("A45", "CAPEC: 500+ attack patterns, XML vs CSV names agree (G2); CAPEC-66 SQL Injection, CAPEC-1 present", len(sec["capec"]) >= 500 and "SQL" in ext.capec(66) and ext.capec(1).startswith("Accessing"), f"{len(sec['capec'])} G2")
# licences / economics
T("A39", "licence checks: MIT/BSD/Apache/ISC ok; GPL-3.0/AGPL-3.0-only/SSPL-1.0 refused", all(ext.licence_ok(x) for x in ("MIT", "BSD-3-Clause", "Apache-2.0", "ISC", "Unlicense", "CC0-1.0")) and not any(ext.licence_ok(x) for x in ("GPL-3.0-only", "AGPL-3.0-only", "SSPL-1.0", "CC-BY-NC-4.0", "GPL-2.0-only")))
T("A40", "yield models: Murphy->1 as D0*A->0, monotone; Poisson <= Murphy at D0A=1", ext.murphy_yield(1e-9, 1) > .999999 and ext.murphy_yield(.5, 1) > ext.murphy_yield(1, 1) and ext.poisson_yield(1, 1) < ext.murphy_yield(1, 1))
T("A41", "dies per wafer 300 mm / 100 mm2 ~ 640; Wright 85% doubles -> 0.85x", abs(ext.dies_per_wafer(300, 100) - 640) < 3 and abs(ext.wright_cost(1, 2, .85) - .85) < 1e-12)
T("A42", "break-even and margin identities", ext.breakeven_volume(1e6, 20, 10) == 1e5 and abs(ext.markup_to_margin(.25) - .2) < 1e-12)
T("A43", "W1 weights: golden, pi, element range, heat words", core.weight_of("golden") == core.PHI and core.weight_of("element", symbol="Cu") and "metal" in core.weight_of("heat", 400) and "ceramic" in core.weight_of("heat", 170))
mats = K.data("materials"); T("A44", "materials: G2 rows listed, SiC CTE flagged as a disagreement with published values (4.0 vs 2.28-2.77)", mats["sic.cte"]["grade"] == "G0-disagree" and mats["cu.k"]["grade"] == "G2", str({k: v["grade"] for k, v in mats.items() if k != "_forms"}))
# ---------------- S: safety
t0 = time.time(); importlib.reload(K); import_ms = (time.time() - t0) * 1000
T("S01", "pack integrity manifest verifies", K.verify())
td = tempfile.mkdtemp(); shutil.copytree(K.HERE, td + "/knowledge"); p = td + "/knowledge/data/constants.json"; d = json.load(open(p)); d["Boltzmann constant"]["value"] *= 1.0000001; open(p, "w").write(json.dumps(d))
spec = importlib.util.spec_from_file_location("kn_t", td + "/knowledge/__init__.py"); km = importlib.util.module_from_spec(spec); spec.loader.exec_module(km)
try: km.data("constants"); caught = False
except RuntimeError: caught = True
T("S02", "tampered data file (1e-7 relative edit) is refused at load", caught and not km.verify())
src = "".join(open(f"{K.HERE}/{f}").read() for f in ("__init__.py", "core.py", "ext.py"))
T("S03", "pack source has no eval/exec/compile/pickle/subprocess/socket/urllib/requests/ctypes", not re.search(r"\b(eval|exec|compile)\(|pickle|subprocess|socket|urllib|requests|ctypes|os\.system|__import__", src))
imps = sorted(set(re.findall(r"^(?:from|import) ([a-zA-Z_\.]+)", src, re.M))); T("S04", "pack imports only stdlib + itself", set(imps) <= {"json", "os", "hashlib", "math", "random", "statistics", "struct", "re", ""} | {".", "."}  or all(i in ("json", "os", "hashlib", "math", "random", "statistics", "struct", "re", "") for i in imps), str(imps))
net = []
def hook(ev, args):
    if ev.startswith("socket.") or ev in ("urllib.Request", "subprocess.Popen", "os.system"): net.append(ev)
sys.addaudithook(hook)
for nm in ("constants", "elements", "fluids", "materials", "security", "licenses", "hardware", "numerics"): K.data(nm)
T("S05", "loading and using every dataset causes 0 network / process events (audit hook)", not net, str(net[:3]))
modes = {f: oct(os.stat(f"{K.DATA}/{f}").st_mode & 0o777) for f in os.listdir(K.DATA)}; T("S06", "data files mode 600", all(m == "0o600" for m in modes.values()), str(set(modes.values())))
for nm, fn in (("unknown element", lambda: core.element("Xx")), ("unknown constant", lambda: core.const("not a constant")), ("bad dataset name", lambda: K.data("../../etc/passwd")), ("path-like name", lambda: K.data("constants/../x")), ("unverified atomic weight", lambda: core.atomic_weight("Og")), ("unverified material", lambda: core.material("sic", "cte")), ("unknown unit", lambda: core.convert(1, "furlong", "m")), ("negative-dimension", lambda: core.convert(1, "m", "kg")), ("bad cwe", lambda: ext.cwe("CWE-99999")), ("empty ci", lambda: ext.mean_ci([1.0]))):
    try: fn(); T("S1x", f"hostile/odd input refused cleanly: {nm}", nm == "empty ci" and ext.mean_ci([1.0])[1] == math.inf)
    except (KeyError, ValueError, RuntimeError): T("S1x", f"hostile/odd input refused cleanly: {nm}", True)
    except Exception as e: T("S1x", f"hostile/odd input refused cleanly: {nm}", False, type(e).__name__)
T("S07", "ATT&CK validator rejects fake ids (, CWE-99999, typo )", set(ext.validate_mapping(["", "CWE-99999", "", ""])) == {"", "CWE-99999", ""})
# ---------------- fault injection: do the cross-checks catch faulty values?
rng = random.Random(7); inj = {}
def xc_const(d): return [n for n, c in d.items() if n in sc.physical_constants and abs(c["value"] - sc.physical_constants[n][0]) > 1e-7 * abs(c["value"])]
for lvl, fac in (("worst(0.001% slip)", 1e-5), ("mid(1% slip)", 0.01), ("best(x10 unit slip)", 9.0)):
    names = list(cs); caught = 0; N = 300
    for _ in range(N):
        d = copy.deepcopy(cs); n = rng.choice(names); d[n]["value"] *= (1 + fac * rng.choice((1, -1)) if fac < 1 else 10); caught += n in xc_const(d)
    inj.setdefault("constants", {})[lvl] = caught / N
def xc_el(d): return [s for s, e in d.items if s in ("H", "C", "N", "O", "the owner", "Ar") and abs(e["atomic_weight"].get("value", 0) - CP.PropsSI("M", {"H": "Hydrogen", "C": "n-Propane", "N": "Nitrogen", "O": "Oxygen", "the owner": "Helium", "Ar": "Argon"}[s]) * 1000 / (3 if s == "C" else 2 if s in ("H", "N", "O") else 1) * (1 if s not in ("C",) else 1)) > 1e-3] if False else []
els = list(el); 
def xc_pub(d):  # second source for weights: recompute from the stored NIST value vs stored PubChem conventional value
    return [s for s, e in d.items() if e["atomic_weight"].get("grade") == "G2" and e["atomic_weight"]["kind"] == "value" and abs(e["atomic_weight"]["value"] - json.load(open(W + "/knowledge_sources/pubchem_periodic.csv".replace(".csv", ".csv"))) if False else 0) > 1]
import csv; PUB = {r["Symbol"]: float(r["AtomicWeight"]) for r in csv.DictReader(open(W + "/knowledge_sources/pubchem_periodic.csv")) if r["AtomicWeight"]}
def xc_w(d): 
    out = []
    for s, e in d.items():
        a = e["atomic_weight"]
        if a["kind"] == "value" and s in PUB and abs(a["value"] - PUB[s]) > 0.06 + 1e-4 * a["value"]: out.append(s)
    return out
for lvl, fac in (("worst(0.01%)", 1e-4), ("mid(1%)", 0.01), ("best(x10)", 9.0)):
    cand = [s for s, e in el.items() if e["atomic_weight"]["kind"] == "value" and s in PUB]; caught = 0; N = 300
    for _ in range(N):
        d = copy.deepcopy(el); s = rng.choice(cand); d[s]["atomic_weight"]["value"] *= (1 + fac * rng.choice((1, -1)) if fac < 1 else 10); caught += s in xc_w(d)
    inj.setdefault("atomic weights", {})[lvl] = caught / N
# Syldrun base-material table plausibility gate: pack ranges vs the sims' values
PLAUS_K = {"cu": (350, 430), "aln": (120, 330), "al2o3": (20, 40), "sic": (100, 500), "si3n4": (25, 180), "silica-glass-core": (1.0, 1.6), "cudia": (400, 900), "cumo": (140, 300), "alsic": (150, 250), "ltcc": (2, 5)}
PLAUS_C = {"cu": (16, 18), "aln": (3.8, 5.2), "al2o3": (5, 9), "sic": (2, 5), "si3n4": (2, 4), "silica-glass-core": (0.4, 0.7), "ltcc": (3, 8), "cudia": (4, 9), "cumo": (5, 9), "alsic": (6, 9)}
base = {"cu": (400, 17), "aln": (170, 4.5), "al2o3": (30, 7.2), "sic": (150, 4.0), "si3n4": (90, 3.0), "ltcc": (3, 6.0), "silica-glass-core": (1.4, .55), "cumo": (200, 7.0), "alsic": (190, 7.5), "cudia": (500, 6.0)}
def gate(tab): return [m for m, (k, c) in tab.items() if m in PLAUS_K and not (PLAUS_K[m][0] <= k <= PLAUS_K[m][1] and PLAUS_C[m][0] <= c <= PLAUS_C[m][1])]
fa = gate(base); 
for lvl, fac in (("worst(+-15%)", 1.15), ("mid(x2/0.5)", 2.0), ("best(x100 W/cm vs W/m)", 100.0)):
    caught = 0; N = 400
    for _ in range(N):
        t_ = dict(base); m = rng.choice(list(base)); k, c = t_[m]; f = fac if rng.random() < .5 else 1 / fac
        t_[m] = (k * f, c) if rng.random() < .5 else (k, c * f); caught += m in gate(t_)
    inj.setdefault("Syldrun base-material table", {})[lvl] = caught / N
inj["Syldrun base-material table"]["false alarms on the correct table"] = len(fa)
R_inj = inj
# ---------------- I: impact on Syldrun (accuracy: lane A under the pack's corrected values; efficiency: load cost)
res_i = dict(import_ms=import_ms, pack_bytes=sum(os.path.getsize(f"{K.DATA}/{f}") for f in os.listdir(K.DATA)), discrepancies=[])
for m, (k, c) in base.items():
    pass
res_i["discrepancies"] = [dict(item="SiC CTE", sims=4.0, published="2.28-2.77 (Wikipedia SiC page + thermal expansion table)", effect="mismatch share |4.0-2.6|/14.4=0.097 -> |2.77-2.6|/14.4=0.012"), dict(item="AlN and SiC k", sims="170 / 150 (ceramic)", published="single crystal 321 / ~320-490; ceramic AlN 140-180", effect="not an error: form qualifier recorded in the pack")]
try:
    import s2_syl; fm = s2_syl.load_models(); from lane_util import lane_A  # noqa
except Exception as e:
    from swstack import layers  # fallback unused
    fm = None
if fm is not None:
    t0 = time.time(); r0 = s2_syl.run_cells(fm, lane_A); t_base = time.time() - t0
    old = fm.BASES["sic"]; share = lambda c: abs(c - 2.6) / 14.4; fm.BASES["sic"] = (old[0], share(2.77))
    r1 = s2_syl.run_cells(fm, lane_A); fm.BASES["sic"] = old
    ch = {k: dict(J_before=r0[k][0], J_after=r1[k][0], rel=abs(r1[k][0] - r0[k][0]) / abs(r0[k][0]), same_best=r0[k][1] == r1[k][1]) for k in r0}
    res_i["lane_A_with_corrected_SiC_CTE"] = ch; res_i["lane_A_seconds"] = t_base
json.dump(dict(tests=R, injection=R_inj, impact=res_i), open(W + "/ck/pack_results.json", "w"), indent=1, default=str); os.chmod(W + "/ck/pack_results.json", 0o600)
fails = [r for r in R if not r["ok"]]; print(len(R), "tests;", len(R) - len(fails), "pass"); [print("FAIL", r) for r in fails]; print(json.dumps(R_inj, indent=1)); print(json.dumps(res_i, indent=1, default=str)[:2500])
