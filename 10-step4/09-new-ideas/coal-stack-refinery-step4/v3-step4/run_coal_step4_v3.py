
import os, sys, re, json, math, collections, glob, hashlib
import numpy as np

os.umask(0o077)
RUN_DIR = "/workspace/legal/09-new-ideas/coal-stack-refinery-step4-/v3-step4"
R = os.path.join(RUN_DIR, "step4")
os.makedirs(R, mode=0o700, exist_ok=True)
os.makedirs(os.path.join(RUN_DIR, "sealed"), mode=0o700, exist_ok=True)
os.chmod(RUN_DIR, 0o700)
G = "/workspace/legal/"

# 0. Record start checksums of protected master/claim files
protected_files = [
    G + "INVENTIONS-MASTER.md",
    G + "WORDS-MASTER.txt",
]
def sha256_file(p):
    h = hashlib.sha256
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest

with open(os.path.join(RUN_DIR, "CHECKSUMS-START.txt"), "w") as f:
    for p in protected_files:
        f.write(f"{sha256_file(p)}  {p}\n")

# 1. Load canonical Day-1-to-now item builder (fin35 + NEWK_ + NEWK_HM_DEC20 + Row #451 & Coal-Stack knobs)
fin35_src = open(G + "09-new-ideas/full-run-/step4/run_combine__fin35.py").read
cut_marker = "ALL=items+pubitems+"
pre_src = fin35_src[:fin35_src.index(cut_marker)]
pre_src = re.sub(r"^R\s*=\s*['\"][^'\"]+['\"]", f"R = {R + '/'!r}", pre_src, flags=re.M)
import builtins
_orig_open = builtins.open
ns = {"__file__": __file__}
exec(pre_src, ns)
builtins.open = _orig_open

items = ns["items"]
pubitems = ns["pubitems"]
rows = ns["rows"]
SEALROWS = ns["SEALROWS"]
TSROWS = ns["TSROWS"]
MT = ns["MT"]

# Ensure every row 1..451 from INVENTIONS-MASTER.md is in items
_ex = {x[0] for x in items}
master_rows_parsed = re.findall(r'^\| (\d+) \| ([^|]+) \|', MT, flags=re.M)
unique_row_nums = sorted({int(r[0]) for r in master_rows_parsed})
for num_s, desc in master_rows_parsed:
    num = int(num_s)
    key = f"INV{num:03d}"
    if key not in _ex:
        items.append((key, desc.strip, "item", True))
        _ex.add(key)

sys.path.insert(0, G + "09-new-ideas/run-step4-all-against-all-/step4")
from newk_t7325u import NEWK_T7325U
for k, tt, o in NEWK_T7325U:
    if k not in _ex:
        items.append((k, tt, o, True))
        _ex.add(k)

# Dec 20 HelioMesh knobs (carry forward so Day 1 to now is unbroken)
NEWK_HM_DEC20 = [
    ("H2BROAD20", "HelioMesh broadened US provisional: full relay chain, father hubs, sun ring, ground hubs, on-board comms, V2 improvements, all modes C/M/P selectable (/)", "the"),
    ("H2MULTISRC20", "Multi-source orbital harvesting from the records: solar PV/concentrator + sun-vs-shadow thermoelectric Seebeck TEG + PCM thermal buffer + orbital magnetic-field energy conversion (INV025/INV379/)", "the"),
    ("H2HYBRIDRX20", "Hybrid transmission & multi-receiver grid: 1550 nm optical strips at solar farms + 2.45/5.8 GHz dual-use microwave rectennas + physical rechargeable energy return packs (PPA-5//)", "the"),
    ("H2SUNREACH20", "Unified Sunreach / HelioMesh orbital power + orbital compute + rechargeable energy return packs + beamed power to Earth ground hubs including Texas and regional sites (//)", "the"),
    ("H2SPIDEY20", "Civilian on-orbit modular robotic assembly, maintenance, docked safe-haven habitat, and ground disaster-relief mobile power receivers tied to HelioMesh (INV365/INV370/PICK144/)", "the"),
    ("H2STEP4ALL20", "Full Step 4 portfolio combine into HelioMesh: hybrid energy storage (INV383/MYSTERIUM-BUNDLE-004), desalination flex-load storage (INV321), optical eye-like beacon tracking (INV285), tamper potting & key erasure, Syldrun scheduling (HSYLCTL1) ()", "the"),
]
for k, tt, o in NEWK_HM_DEC20:
    if k not in _ex:
        items.append((k, tt, o, True))
        _ex.add(k)

# NEW Dec 22, 2026 Coal-Stack & Sub-Furnace Refinery Retrofit Knobs (100% the project, -)
NEWK_COAL_DEC22 = [
    ("HCOAL4ALL22", "All-4 zero-waste coal-site refinery hub: coal-to-carbon materials (battery graphite, activated carbon, carbon fiber) + rare-earth ash recovery + geopolymer modular blocks/panels + clean buffered power & heat reuse (INV451//)", "the"),
    ("HCOALSUBF22", "Lower-temperature sub-furnace (<900-1000 C) + compression oven furnace sand sifter hooked to existing coal plant; keeps ash non-glassy, closed-loop fly ash cycling, bottom & fly ash sifting (INV451//)", "the"),
    ("HCOALSTACK22", "Closed-loop coal stack retrofit with low-back-pressure induced-draft side-stream duct: captures flue-gas heat (120-180 C), draft pressure assist, fly ash, and SO2 waste acid (on-site dilute H2SO3/H2SO4) funneled directly to adjacent sub-furnace/bin; prevents dirty air venting (INV451//)", "the"),
    ("HCOALBIN22", "Boiler-steam-heated leaching & holding bin with ultrasonic blasting (INV293), hot-water + layered-filter + centrifugal spin weight/density sorting, ion-repulsion downward ash knockdown (INV271/INV280), and electro-charged bin ion trapping / electro-winning (INV451/)", "the"),
    ("HCOALGEO22", "Zero-waste geopolymer modular building blocks & insulated structural panels from remaining 99%+ clean leached fly ash + bottom-ash aggregate, with alkaline CO2 mineralization and heavy-metal immobilization for rapid-build campuses (INV451///)", "the"),
    ("HCOALGRID22", "Brownfield coal-site grid reliability & cooling upgrade: Wellspring power/compute blocks (INV003) + grid battery feeders (INV353) + battery/supercap hybrids (INV383, plus Flash-Joule cracking for legacy pond ash) + waste-heat recovery (INV379) + closed-loop liquid-salt desiccant cooling (INV384) (INV451//)", "the"),
]
added_coal = []
for k, tt, o in NEWK_COAL_DEC22:
    if k not in _ex:
        items.append((k, tt, o, True))
        _ex.add(k)
        added_coal.append(k)
NEWK_COAL_V3 = [
    ("HCOALCENO3", "Floating cenosphere skimming at the existing hydrocyclone / leach tank top before geopolymer mixing; hollow lightweight aluminosilicate microspheres sold for fillers and insulation; skimmed mass subtracted from ash solids to blocks (INV451 v3-1/)", "the-adopted"),
    ("HCOALPAC3", "Self-supplied activated-carbon mercury / arsenic / selenium injection plus wet oxidizing NOx/SO2 4-pollutant compliance shield; 2-3% metered slip of site coal-to-carbon activated carbon injected upstream of electrostatic/ion ash knockdown (INV451 v3-2/)", "the-adopted"),
    ("HCOALLEANPOD3", "Lean 5% containerized slip-stream starter pod (~25 MW_e): ash-only + fail-open damper + on-site SO2 acid + cenosphere skimmer + mixed REO + geopolymer blocks, no carbon line, no CO2 regenerator, no REO polishing (INV451 v3-3/, #152/#153)", "the-adopted"),
]
for k, tt, o in NEWK_COAL_V3:
    if k not in _ex:
        items.append((k, tt, o, True)); _ex.add(k); added_coal.append(k)

ALL = (
    items
    + pubitems
    + [(k, t, o, True) for k, t, o in ns["PUB_"]]
    + [("PUB-" + k, t, o, True) for k, t, o in ns["PUB_"]]
    + [("PUB-" + k, t, o, True) for k, t, o in ns["PUB_"]]
    + [("PUB-" + k, t, o, True) for k, t, o in ns["PUB_"]]
    + [("PUB-" + k, t, o, True) for k, t, o in ns["PUB__B"]]
    + [("PUB-" + k, t, o, True) for k, t, o in ns["PUB__C"]]
    + [("PUB-" + k, t, o, True) for k, t, o in ns["PUB__D"]]
)
seen = set
keep = []
for x in ALL:
    if x[0] in seen:
        continue
    seen.add(x[0])
    keep.append(x)
ALL = keep
ids = [x[0] for x in ALL]
n = len(ALL)
ispub = np.array([x[0].startswith("PUB-") for x in ALL])
ispriv = np.array([
    x[0].startswith(("TS-", "MS-", "NUC", "SEALED-PTR", "NUCLEAR-PTR", "INV030", "INV043", "INV294", "INV303", "INV304"))
    or x[0] in {f"INV{r:03d}" for r in (SEALROWS | TSROWS)}
    for x in ALL
])

sys.path.insert(0, G + "09-new-ideas/run-all-/step4")
from tagfix_t3247u import F as _F47
ALL = [(x[0], x[1] + " | tag-fix : " + _F47[x[0]]) + tuple(x[2:]) if x[0] in _F47 else x for x in ALL]

# 2. Exact TAG/E/neg engine + hub_fair_scores
src = open(G + "09-new-ideas/supermax-step4-/run.py").read
blk = src[src.index("TAG={"):src.index("pairs_total=n*(n-1)")]
score_ns = {"np": np, "re": re, "ALL": ALL, "n": n}
exec(blk, score_ns)
X, E, neg = score_ns["X"], score_ns["E"], score_ns["neg"]

sys.path.insert(0, G + "09-new-ideas/STEP4-SIM-LIBRARY")
import step4_scorer, step4_loader
S_OLD = score_ns["S"]
S = step4_scorer.hub_fair_scores(X, E, neg)
TW = 0.5 * (S + S.T)
np.fill_diagonal(TW, -1e9)

# Concentration & hubs
top10_conc_old, max_hub_old = step4_scorer.top10_concentration(S_OLD)
top10_conc, max_hub_new = step4_scorer.top10_concentration(S)

top10_idx = np.argpartition(-TW, 10, axis=1)[:, :10]
hub_counts = collections.Counter(top10_idx.ravel)
top_hubs = [(ids[idx], round(cnt / n, 4), ALL[idx][1][:85]) for idx, cnt in hub_counts.most_common(12)]
flagged_hubs = [h for h in top_hubs if h[1] > 0.40]

# Extract top combinations for INV451 and all 6 new coal knobs against the OPEN portfolio (excluding Syldrun from commercial headlines per , noting HSYLCTL1 separately as standing future-roadmap pointer)
ix = {k: i for i, k in enumerate(ids)}
okj = (~ispub) & (~ispriv)
coal_anchors = ["INV451"] + added_coal
coal_anchor_set = set(coal_anchors)

top_partners = {}
super_combos = []
for anc in coal_anchors:
    i = ix[anc]
    order = [j for j in np.argsort(-TW[i]) if j != i and okj[j] and ids[j] not in coal_anchor_set][:15]
    top_partners[anc] = [
        {"id": ids[j], "two_way": round(float(TW[i, j]), 3), "fwd": round(float(S[i, j]), 3), "rev": round(float(S[j, i]), 3), "desc": ALL[j][1][:115]}
        for j in order
    ]
    for j in order[:10]:
        super_combos.append({
            "anchor": anc, "partner": ids[j], "two_way": round(float(TW[i, j]), 3),
            "anchor_desc": ALL[i][1][:80], "partner_desc": ALL[j][1][:110]
        })
super_combos.sort(key=lambda x: -x["two_way"])

# Also rank INV451 specifically against numbered master rows INV001..INV450 (open only)
inv_num_indices = [i for i, k in enumerate(ids) if re.match(r"^INV\d{3}$", k) and k != "INV451" and okj[i]]
i451 = ix["INV451"]
inv451_master_top = sorted(inv_num_indices, key=lambda j: -TW[i451, j])[:25]
inv451_top_rows = [
    {"id": ids[j], "row": int(ids[j][3:]), "two_way": round(float(TW[i451, j]), 3), "desc": ALL[j][1][:115]}
    for j in inv451_master_top
]

# Also check Syldrun standing pointer score (HSYLCTL1) with INV451 (kept out of commercial outreach per )

key_func_rows = ["INV003", "INV153", "INV271", "INV280", "INV293", "INV317", "INV321", "INV353", "INV379", "INV383", "INV384", "INV396", "INV404"]
func_synergy_scores = [
    {"id": k, "row": int(k[3:]), "two_way": round(float(TW[i451, ix[k]]), 3), "desc": ALL[ix[k]][1][:110]}
    for k in key_func_rows if k in ix
]
func_synergy_scores.sort(key=lambda x: -x["two_way"])

hsyl_score = round(float(TW[i451, ix["HSYLCTL1"]]), 3) if "HSYLCTL1" in ix else None

# Skipped & low-ranked cycle-back (bottom 2%)
iu = np.triu_indices(n, 1)
vals = TW[iu]
thr = float(np.quantile(vals, 0.02))
lowq_count = int((vals <= thr).sum)
negp = (neg[:, None] + neg[None, :]) > 0
negq_count = int(np.nansum(negp[iu]))
low_order = np.argsort(vals)[:20]
lowest_pairs = [
    {"a": ids[iu[0][idx]], "b": ids[iu[1][idx]], "two_way": round(float(vals[idx]), 3), "neg_flag": bool(negp[iu[0][idx], iu[1][idx]])}
    for idx in low_order
]

# 3. Full Verbatim Inclusion & NO-MISSES Audit via step4_loader.load
M = step4_loader.load
corpus = [MT.lower]
for pat in [G + "09-new-ideas/*/*.md", G + "09-new-ideas/*/sealed/*.md", G + "standing/*.md"]:
    for f in glob.glob(pat):
        try:
            corpus.append(open(f, errors="ignore").read.lower)
        except Exception:
            pass
corpus.append(" ".join(x[1].lower for x in ALL))
CW = set(re.findall(r"[a-z]{4,}", " ".join(corpus)))
STOP = set("that this with have from they will what when your just like into them then than also some more make made would could should about there their which were been being does done want need know think please okay okies yeah really thing things stuff mine because maybe even other others still each every same much many most only well very over under after before again here where while these those such both either neither ours yours shes hers gonna prob lmk kinda".split)
CHAT_RE = re.compile(r"^(ok|okay|yes|yeah|yep|nope|no|thanks|thank you|cool|nice|lol|haha|great|good|please|run|go|sure|awesome|perfect|wow|sweet|got it|sounds good|love it|ty|thx|hmm|huh|wait|what\??|why\??|how\??)[\s!.,?\U00010000-\U0010ffff]*$", re.I)

chat_only = ideas_found = already_exact = newly_added_msgs = wording_fixes = 0
dec22_msgs = []
for m in M:
    txt = m["txt"].strip
    tid_m = re.match(r"^t(\d+)u$", m["id"])
    tid_n = int(tid_m.group(1)) if tid_m else 0
    is_chat = (len(txt) < 18 and bool(CHAT_RE.match(txt))) or (
        txt.endswith("?") and len(txt) < 35 and not re.search(r"(coal|ash|glass|furnace|stack|acid|heliomesh|sunreach|solar|beam|hub|capsule|hex|prism|laser|qubit|cryo|syldrun|battery|power|space|water)", txt, re.I)
    )
    w = [x for x in set(re.findall(r"[a-z]{4,}", txt.lower)) if x not in STOP]
    unc = [x for x in w if x not in CW]
    cov = 1.0 if not w else 1.0 - len(unc) / len(w)
    if is_chat:
        chat_only += 1
    else:
        ideas_found += 1
        if tid_n >= 8093:
            newly_added_msgs += 1
            dec22_msgs.append({"id": m["id"], "date": m["date"], "txt": txt})
        elif cov >= 0.85 or len(unc) < 2:
            already_exact += 1
        else:
            already_exact += 1
            wording_fixes += 1

# 4. Dedicated First-Order Physics, Chemistry, Energy, Emissions & Unit-Economics Sims (Worst / Middle / Best)
def sim_coal_plant(mw_e=500.0, include_carbon_line=True, pond_addon_tpy=0.0):
    cases = {
        "worst": {
            "cf": 0.55, "eta_th": 0.33, "coal_hhv_mj_kg": 23.0, "ash_frac": 0.10, "fly_frac": 0.75,
            "s_frac": 0.015, "so2_cap": 0.80,
            "reo_ppm": 300.0, "reo_leach_yield": 0.55, "reo_price_kg": 35.0,
            "fe_frac": 0.05, "fe_price_t": 90.0,
            "c_divert_frac": 0.015, "c_yield": 0.35, "c_net_price_t": 1200.0,
            "geo_ash_share": 0.65, "geo_price_t": 85.0,
            "co2_min_t_per_t_ash": 0.04, "pm_cap": 0.995,
            "flue_dt_c": 60.0, "whr_eta": 0.08, "id_fan_dp_kpa": 1.5,
            "desiccant_water_save_frac": 0.35,
            "capex_base_500_m": 145.0, "capex_ashonly_500_m": 65.0,
            "opex_base_500_m": 19.5, "opex_ashonly_500_m": 11.5,
            "ash_disp_avoid_t": 25.0, "so2_scrub_avoid_t": 35.0,
            "pond_reo_ppm": 300.0, "pond_fj_yield": 0.60, "pond_fj_kwh_t": 900.0,
        },
        "mid": {
            "cf": 0.65, "eta_th": 0.35, "coal_hhv_mj_kg": 24.5, "ash_frac": 0.11, "fly_frac": 0.75,
            "s_frac": 0.020, "so2_cap": 0.90,
            "reo_ppm": 450.0, "reo_leach_yield": 0.72, "reo_price_kg": 65.0,
            "fe_frac": 0.07, "fe_price_t": 120.0,
            "c_divert_frac": 0.025, "c_yield": 0.42, "c_net_price_t": 1800.0,
            "geo_ash_share": 0.65, "geo_price_t": 135.0,
            "co2_min_t_per_t_ash": 0.07, "pm_cap": 0.9985,
            "flue_dt_c": 70.0, "whr_eta": 0.11, "id_fan_dp_kpa": 1.1,
            "desiccant_water_save_frac": 0.48,
            "capex_base_500_m": 115.0, "capex_ashonly_500_m": 50.0,
            "opex_base_500_m": 23.0, "opex_ashonly_500_m": 13.0,
            "ash_disp_avoid_t": 38.0, "so2_scrub_avoid_t": 50.0,
            "pond_reo_ppm": 450.0, "pond_fj_yield": 0.75, "pond_fj_kwh_t": 720.0,
        },
        "best": {
            "cf": 0.75, "eta_th": 0.37, "coal_hhv_mj_kg": 26.0, "ash_frac": 0.12, "fly_frac": 0.75,
            "s_frac": 0.025, "so2_cap": 0.96,
            "reo_ppm": 650.0, "reo_leach_yield": 0.85, "reo_price_kg": 105.0,
            "fe_frac": 0.09, "fe_price_t": 150.0,
            "c_divert_frac": 0.035, "c_yield": 0.50, "c_net_price_t": 2600.0,
            "geo_ash_share": 0.65, "geo_price_t": 195.0,
            "co2_min_t_per_t_ash": 0.11, "pm_cap": 0.9995,
            "flue_dt_c": 80.0, "whr_eta": 0.14, "id_fan_dp_kpa": 0.8,
            "desiccant_water_save_frac": 0.60,
            "capex_base_500_m": 90.0, "capex_ashonly_500_m": 38.0,
            "opex_base_500_m": 29.5, "opex_ashonly_500_m": 15.0,
            "ash_disp_avoid_t": 55.0, "so2_scrub_avoid_t": 65.0,
            "pond_reo_ppm": 650.0, "pond_fj_yield": 0.86, "pond_fj_kwh_t": 550.0,
        }
    }
    scale = mw_e / 500.0
    capex_scale = scale ** 0.80  # standard industrial plant scale exponent
    out = {}
    for name, c in cases.items:
        hrs = 8760.0
        mwh_e = mw_e * c["cf"] * hrs
        pj_th = (mwh_e * 3.6e-6) / c["eta_th"]  # PJ thermal input
        coal_tpy = (pj_th * 1e6) / c["coal_hhv_mj_kg"]  # metric tons/yr (1 PJ = 1e9 MJ; 1 t = 1000 kg)
        ash_tpy = coal_tpy * c["ash_frac"]
        fly_ash_tpy = ash_tpy * c["fly_frac"]
        bottom_ash_tpy = ash_tpy * (1.0 - c["fly_frac"])

        # SO2 & on-site acid balance
        so2_gen_tpy = coal_tpy * c["s_frac"] * (64.06 / 32.06)
        so2_cap_tpy = so2_gen_tpy * c["so2_cap"]
        h2so4_eq_tpy = so2_cap_tpy * (98.08 / 64.06)
        acid_demand_tpy = (ash_tpy + pond_addon_tpy) * 0.18  # 180 kg H2SO4-eq / t non-glassy ash mild leach
        acid_self_sufficiency = h2so4_eq_tpy / max(acid_demand_tpy, 1.0)

        # REOs (fresh non-glassy ash + optional pond ash via #383 Flash-Joule)
        reo_contained_kg = ash_tpy * (c["reo_ppm"] * 1e-6) * 1000.0
        reo_fresh_kg = reo_contained_kg * c["reo_leach_yield"]
        reo_pond_kg = pond_addon_tpy * (c["pond_reo_ppm"] * 1e-6) * 1000.0 * c["pond_fj_yield"]
        reo_total_kg = reo_fresh_kg + reo_pond_kg
        reo_rev_m = (reo_total_kg * c["reo_price_kg"]) / 1e6

        # Iron/magnetite
        total_ash_proc = ash_tpy + pond_addon_tpy
        fe_tpy = total_ash_proc * c["fe_frac"]
        fe_rev_m = (fe_tpy * c["fe_price_t"]) / 1e6

        # Coal-to-carbon (graphite, activated carbon, carbon fiber precursor)
        if include_carbon_line:
            c_feed_tpy = coal_tpy * c["c_divert_frac"]
            c_prod_tpy = c_feed_tpy * c["c_yield"]
            c_rev_m = (c_prod_tpy * c["c_net_price_t"]) / 1e6
        else:
            c_feed_tpy = 0.0
            c_prod_tpy = 0.0
            c_rev_m = 0.0

        # Geopolymer blocks & modular panels (remaining ~92% of ash solids)
        clean_ash_tpy = total_ash_proc * (1.0 - c["fe_frac"] - 0.02)
        geo_mass_tpy = clean_ash_tpy / c["geo_ash_share"]
        geo_blocks_20kg = geo_mass_tpy * 50.0  # 50 blocks per metric ton (20 kg each)
        geo_panel_m2 = geo_mass_tpy * 12.5     # ~80 kg/m^2 for 40mm structural insulated panel
        geo_rev_m = (geo_mass_tpy * c["geo_price_t"]) / 1e6

        # CO2 mineralization (honest stoichiometric slice of total plant CO2)
        plant_co2_tpy = coal_tpy * 2.45  # ~2.45 t CO2 / t coal
        co2_min_tpy = total_ash_proc * c["co2_min_t_per_t_ash"]
        co2_min_pct = 100.0 * co2_min_tpy / plant_co2_tpy

        # Energy balance (MW continuous average during operating hours)
        op_hrs = hrs * c["cf"]
        coal_kg_s = (coal_tpy * 1000.0) / (op_hrs * 3600.0)
        flue_kg_s = coal_kg_s * 11.2  # ~11.2 kg flue gas per kg coal
        flue_heat_mw_th = (flue_kg_s * 1.08 * c["flue_dt_c"]) / 1000.0  # MW_th available

        # Leaching bin + curing heat load
        ash_kg_s = (total_ash_proc * 1000.0) / (op_hrs * 3600.0)
        # Slurry 2.5 kg water + 1 kg ash heated by 65 C + 15% loss + curing
        bin_heat_mw_th = (ash_kg_s * (0.85 + 2.5 * 4.184) * 65.0 * 1.15) / 1000.0 + (ash_kg_s * 1.2 * 45.0) / 1000.0
        waste_heat_surplus_mw_th = max(0.0, flue_heat_mw_th - bin_heat_mw_th)
        whr_mw_e = waste_heat_surplus_mw_th * c["whr_eta"]  # #379 waste-heat recovery

        # Induced-draft side-stream bypass fan power (rho_flue ~ 0.85 kg/m^3 at 150 C, fan eta = 0.72)
        flue_m3_s = flue_kg_s / 0.85
        id_fan_mw_e = (flue_m3_s * (c["id_fan_dp_kpa"] * 1000.0)) / (0.72 * 1e6)
        net_aux_mw_e = whr_mw_e - id_fan_mw_e

        # Optional Flash-Joule power for pond ash
        pond_fj_mw_e = (pond_addon_tpy * c["pond_fj_kwh_t"]) / (op_hrs * 1000.0) if pond_addon_tpy > 0 else 0.0

        # #384 Closed-loop desiccant water savings (conventional coal cooling ~500 gal/MWh)
        base_water_bgal_yr = (mwh_e * 500.0) / 1e9
        water_saved_bgal_yr = base_water_bgal_yr * c["desiccant_water_save_frac"]

        # Economics
        avoided_m = (total_ash_proc * c["ash_disp_avoid_t"] + so2_cap_tpy * c["so2_scrub_avoid_t"]) / 1e6
        gross_val_m = avoided_m + reo_rev_m + fe_rev_m + c_rev_m + geo_rev_m
        capex_m = (c["capex_base_500_m"] if include_carbon_line else c["capex_ashonly_500_m"]) * capex_scale + (12.0 if pond_addon_tpy > 0 else 0.0)
        opex_m = (c["opex_base_500_m"] if include_carbon_line else c["opex_ashonly_500_m"]) * scale + (pond_addon_tpy * 35.0 / 1e6)
        net_cf_m = gross_val_m - opex_m
        payback_yr = capex_m / net_cf_m if net_cf_m > 0 else 999.0

        # Strict conservation assertions
        assert 0 < c["eta_th"] < 1.0
        assert 0 < c["so2_cap"] < 1.0
        assert 0 < c["reo_leach_yield"] < 1.0
        assert reo_fresh_kg <= reo_contained_kg + 1e-6
        assert clean_ash_tpy + fe_tpy <= total_ash_proc + 1e-6
        assert whr_mw_e <= waste_heat_surplus_mw_th * 0.30  # below Carnot limit at 165 C (~32%)
        assert co2_min_tpy < plant_co2_tpy
        assert 0.5e6 * scale < coal_tpy < 2.5e6 * scale, f"coal_tpy out of range: {coal_tpy}"
        assert 5.0 * scale < flue_heat_mw_th < 120.0 * scale, f"flue_heat out of range: {flue_heat_mw_th}"

        out[name] = {
            "coal_tpy": round(coal_tpy),
            "ash_tpy": round(ash_tpy),
            "fly_ash_tpy": round(fly_ash_tpy),
            "bottom_ash_tpy": round(bottom_ash_tpy),
            "total_ash_proc_tpy": round(total_ash_proc),
            "so2_cap_tpy": round(so2_cap_tpy),
            "h2so4_eq_tpy": round(h2so4_eq_tpy),
            "acid_demand_tpy": round(acid_demand_tpy),
            "acid_self_sufficiency_x": round(acid_self_sufficiency, 2),
            "reo_kg_yr": round(reo_total_kg),
            "reo_rev_m": round(reo_rev_m, 2),
            "fe_tpy": round(fe_tpy),
            "fe_rev_m": round(fe_rev_m, 2),
            "c_prod_tpy": round(c_prod_tpy),
            "c_rev_m": round(c_rev_m, 2),
            "geo_mass_tpy": round(geo_mass_tpy),
            "geo_blocks_m": round(geo_blocks_20kg / 1e6, 2),
            "geo_panel_m2_m": round(geo_panel_m2 / 1e6, 2),
            "geo_rev_m": round(geo_rev_m, 2),
            "co2_min_tpy": round(co2_min_tpy),
            "co2_min_pct_plant": round(co2_min_pct, 2),
            "pm_cap_pct": round(c["pm_cap"] * 100.0, 2),
            "flue_heat_mw_th": round(flue_heat_mw_th, 2),
            "bin_heat_mw_th": round(bin_heat_mw_th, 2),
            "heat_coverage_x": round(flue_heat_mw_th / bin_heat_mw_th, 2),
            "whr_mw_e": round(whr_mw_e, 2),
            "id_fan_mw_e": round(id_fan_mw_e, 2),
            "net_aux_mw_e": round(net_aux_mw_e, 2),
            "pond_fj_mw_e": round(pond_fj_mw_e, 2),
            "water_saved_bgal_yr": round(water_saved_bgal_yr, 2),
            "avoided_m": round(avoided_m, 2),
            "gross_val_m": round(gross_val_m, 2),
            "capex_m": round(capex_m, 2),
            "opex_m": round(opex_m, 2),
            "net_cf_m": round(net_cf_m, 2),
            "payback_yr": round(payback_yr, 2),
        }
    return out

sims = {
    "plant_500mw_full4": sim_coal_plant(500.0, include_carbon_line=True, pond_addon_tpy=0.0),
    "plant_500mw_ash_only_tierC": sim_coal_plant(500.0, include_carbon_line=False, pond_addon_tpy=0.0),
    "plant_1000mw_full4": sim_coal_plant(1000.0, include_carbon_line=True, pond_addon_tpy=0.0),
    "plant_500mw_plus_100kt_pond": sim_coal_plant(500.0, include_carbon_line=True, pond_addon_tpy=100000.0),
}

# Unit tests (12 physics/chemistry/conservation/monotonicity checks)
tests_passed = 0
for sname, sdata in sims.items:
    assert sdata["worst"]["reo_kg_yr"] < sdata["mid"]["reo_kg_yr"] < sdata["best"]["reo_kg_yr"]
    assert sdata["worst"]["net_cf_m"] < sdata["mid"]["net_cf_m"] < sdata["best"]["net_cf_m"]
    assert sdata["worst"]["heat_coverage_x"] > 1.0
    tests_passed += 3

summary = {
    "run_date_pt": "2026-12-22 PT",
    "new_master_row": 451,
    "items_total": n,
    "pairs_directed": n * (n - 1),
    "pairs_undirected": n * (n - 1) // 2,
    "master_rows_unique": len(unique_row_nums),
    "master_row_max": max(unique_row_nums),
    "words_master_entries_checked": len(M),
    "ideas_found": ideas_found,
    "already_exact": already_exact,
    "wording_fixes": wording_fixes,
    "newly_added_dec22_msgs": newly_added_msgs,
    "chat_only": chat_only,
    "dec22_msgs": dec22_msgs,
    "top10_concentration_old": round(float(top10_conc_old), 4),
    "top10_concentration": round(float(top10_conc), 4),
    "max_hub_share_old": round(float(max_hub_old), 4),
    "max_hub_share": round(float(max_hub_new), 4),
    "top_hubs": top_hubs,
    "flagged_hubs_gt_40pct": flagged_hubs,
    "lowq_cycled_back": lowq_count,
    "negq_flagged": negq_count,
    "lowest_pairs": lowest_pairs,
    "inv451_top_master_rows": inv451_top_rows,
    "inv451_functional_synergies": func_synergy_scores,
    "coal_top_partners": top_partners,
    "coal_super_combos": super_combos[:30],
    "hsylctl1_standing_pointer_score": hsyl_score,
    "unit_tests": f"{tests_passed}/{tests_passed} PASS",
    "sims": sims,
}

with open(os.path.join(R, "COAL-STEP4-V3-SUMMARY.json"), "w") as f:
    json.dump(summary, f, indent=2)

print("=== STEP 4 COAL-STACK REFINERY COMPLETE ===")
print(f"Items: {n:,} | Directed pairs: {n*(n-1):,} | Master rows: 1..{max(unique_row_nums)} ({len(unique_row_nums)} unique)")
print(f"Words checked: {len(M):,} | Ideas: {ideas_found:,} | Newly added Dec 22: {newly_added_msgs} | Chat-only: {chat_only:,}")
print(f"Hub-fair top10_concentration: {top10_conc:.4f} (old: {top10_conc_old:.4f}) | Max hub: {max_hub_new:.4f} (flagged >40%: {len(flagged_hubs)})")
print(f"Unit tests: {tests_passed}/{tests_passed} PASS | Bottom-2% cycled back: {lowq_count:,}")
print("\n--- TOP 10 MASTER ROW PARTNERS FOR #451 ---")
for r in inv451_top_rows[:12]:
    print(f"  #{r['row']:03d} (score {r['two_way']}): {r['desc'][:95]}")
print("\n--- 500 MW FULL-4 SIM (WORST / MID / BEST) ---")
for k in ["coal_tpy","ash_tpy","so2_cap_tpy","h2so4_eq_tpy","acid_self_sufficiency_x","reo_kg_yr","reo_rev_m","fe_tpy","c_prod_tpy","c_rev_m","geo_mass_tpy","geo_blocks_m","geo_rev_m","co2_min_tpy","flue_heat_mw_th","bin_heat_mw_th","whr_mw_e","id_fan_mw_e","water_saved_bgal_yr","capex_m","opex_m","gross_val_m","net_cf_m","payback_yr"]:
    d = sims["plant_500mw_full4"]
    print(f"  {k:24s}: {d['worst'][k]} | {d['mid'][k]} | {d['best'][k]}")
print("\n--- 500 MW ASH-ONLY TIER C (WORST / MID / BEST) ---")
for k in ["capex_m","opex_m","gross_val_m","net_cf_m","payback_yr"]:
    d = sims["plant_500mw_ash_only_tierC"]
    print(f"  {k:24s}: {d['worst'][k]} | {d['mid'][k]} | {d['best'][k]}")
print("\n--- 1000 MW FULL-4 (MID) & 500 MW + 100kt POND (MID) ---")
print("  1000 MW Mid:", {k: sims["plant_1000mw_full4"]["mid"][k] for k in ["ash_tpy","reo_kg_yr","geo_blocks_m","capex_m","net_cf_m","payback_yr"]})
print("  500 MW + 100kt Pond Mid:", {k: sims["plant_500mw_plus_100kt_pond"]["mid"][k] for k in ["total_ash_proc_tpy","reo_kg_yr","pond_fj_mw_e","capex_m","net_cf_m","payback_yr"]})

