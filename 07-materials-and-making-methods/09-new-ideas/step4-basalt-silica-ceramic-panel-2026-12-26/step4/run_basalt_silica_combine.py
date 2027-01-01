#!/usr/bin/env python3
"""Day-One Step 4 All-Against-All Combine for the project
Strictly Civilian Tunable Slag-Basalt + Woven High-Silica (SiO2) / SiC Mesh +
Lanthanide-Doped (La/Ce) Noble-Gas Ion-Peened Ceramic Panel Family
(including optional encapsulated light-tungsten and full graded-Z radiation tiers,
-, unified with Layered Radiation & Heat Shielding , -).

Uses canonical Day-One loader, tagfix_, step4_loader.py, and step4_scorer.hub_fair_scores.
Syldrun (HSYLCTL1 kept in registry as needs_sim / $0 commercial credit) and private trade-secret
or nuclear pointers are excluded from open commercial rankings and written strictly inside
SEALED-SUGGESTIONS.md (mode 600)."""
import os, sys, re, json, collections
os.umask(0o077)
import numpy as np

RUN = "/workspace/legal/09-new-ideas/step4-basalt-silica-ceramic-panel-2026-12-26"
R = os.path.join(RUN, "step4")
G = "/workspace/legal/"

fin35_src = open(G + "09-new-ideas/full-run-/step4/run_combine__fin35.py").read
pre_src = fin35_src[:fin35_src.index("ALL=items+pubitems+")]
pre_src = re.sub(r"^R\s*=\s*['\"][^'\"]+['\"]", f"R = {R + '/'!r}", pre_src, flags=re.M)
import builtins
_o = builtins.open
ns = {"__file__": __file__}
exec(pre_src, ns)
builtins.open = _o
items, pubitems = ns["items"], ns["pubitems"]
SEALROWS, TSROWS = ns["SEALROWS"], ns["TSROWS"]

MT = open(G + "INVENTIONS-MASTER.md", encoding="utf-8").read
_ex = {x[0] for x in items}
master_rows = re.findall(r"^\|\s*(\d+)\s*\|\s*([^|]+?)\s*\|", MT, flags=re.M)
for num_s, desc in master_rows:
    key = f"INV{int(num_s):03d}"
    if key not in _ex:
        items.append((key, desc.strip, "item", True)); _ex.add(key)

sys.path.insert(0, G + "09-new-ideas/run-step4-all-against-all-/step4")
from newk_t7325u import NEWK_T7325U
for k, tt, o in NEWK_T7325U:
    if k not in _ex:
        items.append((k, tt, o, True)); _ex.add(k)

CARRY = [
    ("H2BROAD20", "HelioMesh broadened US provisional: full relay chain, father hubs, sun ring, ground hubs, on-board comms, V2 improvements, all modes C/M/P selectable (/)", "the"),
    ("HMARSCRAD22", "Pre-deployed modular mesh-weave Mars/Lunar Starship catch-cradle (INV452/)", "the"),
    ("HCV2ARCH22", "Catcher v2 split arched semidome/bowl topology (INV452/)", "the"),
    ("H451COAL22", "Closed-loop coal-stack and sub-furnace refinery retrofit (INV451, filed 64/227,083)", "the"),
    ("H453STEEL23", "Tiered graphite-free steel recovery furnace and steel-plant stack/slag/dust refinery (INV453, filed 64/228,045)", "the"),
    ("H312CASC25", "3 -> 1 -> 2 Super-Battery and Fuel-Cell Thermal/Power Cascade: SOFC + aerogel Al-S + depot-swappable Al-Air (-)", "the"),
    ("HALSCL25", "Aluminum-Sulfur (Al-S) rechargeable chloro-aluminate battery with silica aerogel thermal armor (-)", "the"),
    ("HALAIRSW25", "Depot-swappable Aluminum-Air (Al-Air) fuel-battery cassette with closed-loop Al(OH)3 recycling (, )", "the"),
    ("HNETMARG25", "Waste-to-Mobility closed-loop mineral refinery with SiOx anodes, SAF/bio-ethylene, acid/lye BMED regen (-)", "the"),
    ("HHEXLOCK25", "Filleted 6-sided hex-lock polygon drive hub and clockwork planetary gears ()", "the"),
    ("HHEXFORM25", "Hexformer modular solid-core hexagonal grid transformer with replaceable DC/AC power modules (filed 64/234,306, -)", "the"),
    ("HDCROD25", "Hexformer DC heating/bus rod modular power delivery architecture (64/234,306, )", "the"),
    ("HDUALWALL25", "Dual-wall hardened thermal/EM enclosure for modular industrial power units (64/234,306, )", "the"),
    ("HSURGECAP25", "Modular surge-capacitor buffer bank for grid-tied industrial electric heating (64/234,306, )", "the"),
    ("HOILVAC26", "Horizontal Vacuum Multi-Chamber Distillation Block replacing vertical crude tower ()", "the"),
    ("HOILROVB26", "Four side-by-side vertical-divider sawtooth chambers in reversed R/O/Y/B thermal order ()", "the"),
    ("HOILNAPH26", "Reversed naphtha reflux line piping cooled naphtha into all 4 sections B->Y->O->R (-)", "the"),
    ("HOILCUP26", "Two-layer horizontal bottom base with tapered cup-shaped bottom and electric rods (-)", "the"),
    ("HOILFCC26", "Sealed slide-out FCC/coker tray plus twin alternating lock-chamber cartridge variant ()", "the"),
    ("HOILWHR26", "Integrated FCC 650-730 C excess heat recovery loop + ORC/WHR surplus power (, )", "the"),
    ("HOILZMP26", "Zero-moving-parts passive vacuum refinery vs few-moving-parts variant optimization (, )", "the"),
    ("HOILNANO26", "Domestic U.S. 600 C acid-and-alkali-resistant 20 nm ceramic nanofilter beating Russian PNBI (-, )", "the"),
    ("HOILFLUE26", "Indirect 150-300 C flue-gas heat-exchange loop with density-sorted gas exit ports (, )", "the"),
    ("HOILSKID26", "Parallel brownfield modular skid pre-build with live tie-in isolation valves (-)", "the"),
    ("HOILSHAP26", "Optimal chamber geometry and skid footprint study across Tiers C, M, P ()", "the"),
    ("HOILELEC26", "Dielectric-insulated spark-free electrostatic purification rods/plates + wrapped AC coils ()", "the"),
    ("HOILNCOK26", "Modular Tier P Needle-Coke Stop-Point allowing stop at needle coke or EV graphite add-on ()", "the"),
    ("HOILDIAG26", "Layout C Hybrid Naphtha Piping with diagonal inter-tooth pipes and pressure bulkhead (-)", "the"),
    ("HOILBRIN26", "Front-End Crude-Line Brine & Electric/Chemical Pre-Stripper at desalter stage ()", "the"),
    ("HOILSLOPE26", "Inclined/declined sawtooth-chamber base floors at 5.5 deg + sloped bottom crude entry (-)", "the"),
    ("HOILMESH26", "All-electric charged-mesh vacuum cascade pipe refinery with zero open-flame furnace (-)", "the"),
    ("HOILACID26", "Closed-loop water and acid-gas recovery converting H2S to H2SO4 and NH3 to fertilizer ()", "the"),
    ("HOILCAKE26", "No-arc electric bottom cake finisher via resistive Joule or inductive baking ()", "the"),
    ("HOILHYBE26", "Hybrid Electric-Mesh plus Horizontal Vacuum Sawtooth combo benchmark (-)", "the"),
    ("HOILBYPR26", "Zero-waste oil refinery byproducts hub converting bottoms/petcoke and leaching V/Ni/La/Ce (-)", "the"),
    ("HOILGRAPH26", "Synthetic Battery-Grade Graphite (>99.95% C) from needle coke powered by FCC WHR (, , )", "the"),
    ("HOILPCF26", "Pitch-Based High-Modulus / Ultra-High-Modulus Carbon Fiber from disjoint 8% slip-stream (, )", "the"),
    ("HOILVNI26", "Dual-Door Vanadium (V2O5) & Nickel (NiSO4) recovery using 100% on-site H2SO4 (, , )", "the"),
    ("HOILLACE26", "Lanthanum (La2O3) & Cerium (CeO2) rare-earth recovery from spent FCC E-cat via ceramic nanofilter (, , )", "the"),
    ("HRADSTACK26", "Strictly civilian Graded Z-Order 3-Layer Radiation Shield Stack: Outer low-Z H/B moderator -> Middle B-10 + 2.0% Gd piano-key capture -> Inner W/WB4 + 1-3% La/Ce gamma trap (, -)", "the"),
    ("HIONPEEN26", "Noble-gas (Ar+/He+) ion-peening + seeded ceramic crystal growth raising density to 98.5-99.4% TD, cutting pinhole leaks to 0.85%, and dropping kiln temp -150 to -250 C (-)", "the"),
    ("HLACEGRAD26", "1-3% La2O3/CeO2 grain-boundary thermal-shock stabilization sourced from refinery spent FCC E-cat giving 3.2-8.0x thermal-shock life at 1,200-1,600 C (, -)", "the"),
    ("HRADTIERS26", "Strictly civilian 6-tier radiation & heat shielding commercialization roadmap C1/C2/M1/M2/P1/P2 (-)", "the"),
]
for k, tt, o in CARRY:
    if k not in _ex:
        items.append((k, tt, o, True)); _ex.add(k)

NEWK = [
    ("HSLAGBASALT26", "Zero-tungsten structural/wear/corrosion ceramic panel combining steel-slag-derived basalt fiber/braid (Pillar 4 BUNDLE-07 64/234,306) + Al2O3/SiC/recycled FCC pozzolan + 1-3% piano-key La/Ce doping + noble-gas Ar+/He+ ion-peening, beating mild steel A36, AR500, and 304 stainless on cost, mass, hardness, and rust (-)", "the"),
    ("HSILICAMESH26", "Woven or braided high-silica (SiO2, 96-99%) and/or silicon carbide (SiC, from domestic sand + refinery carbon/coke) mesh/braid mixed with slag-basalt braid + La/Ce ceramic + noble-gas ion-peening raising continuous air heat tolerance to 1,050-1,550 C with zero tungsten and zero air-oxidation risk ()", "the"),
    ("HLIGHTWMIX26", "Optional tunable light tungsten (W or WC, 5-15 vol%, nominal 8-12 vol%) hermetically encapsulated inside 98.5-99.4% dense noble-gas ion-peened ceramic/silicide matrix to prevent >550 C air oxidation and >800 C volatile WO3 loss for extreme erosion/wear and high thermal-mass industrial tiers ()", "the"),
    ("HCOMPTRITIER26", "Unified strictly civilian 3-tier tunable materials family linking Tier C (Zero-W Slag-Basalt Panel), Tier M (Woven High-Silica SiO2/SiC Mesh + Slag-Basalt High-Heat Panel + optional M+ encapsulated light-W), and Tier P (Full Graded-Z W/B-10/H-rich + 2% Gd + La/Ce + Ion-Peened Radiation & Heat Shield) with steel-slag and refinery feedstock loops (-)", "the"),
]
for k, tt, o in NEWK:
    if k not in _ex:
        items.append((k, tt, o, True)); _ex.add(k)

ALL = (items + pubitems
       + [(k, t, o, True) for k, t, o in ns["PUB_"]]
       + [("PUB-" + k, t, o, True) for k, t, o in ns["PUB_"]]
       + [("PUB-" + k, t, o, True) for k, t, o in ns["PUB_"]]
       + [("PUB-" + k, t, o, True) for k, t, o in ns["PUB_"]]
       + [("PUB-" + k, t, o, True) for k, t, o in ns["PUB__B"]]
       + [("PUB-" + k, t, o, True) for k, t, o in ns["PUB__C"]]
       + [("PUB-" + k, t, o, True) for k, t, o in ns["PUB__D"]])
seen, keep = set, []
for x in ALL:
    if x[0] in seen: continue
    seen.add(x[0]); keep.append(x)
ALL = keep
ids = [x[0] for x in ALL]
n = len(ALL)
ispub = np.array([x[0].startswith("PUB-") for x in ALL])
ispriv = np.array([x[0].startswith(("TS-", "MS-", "NUC", "SEALED-PTR", "NUCLEAR-PTR", "INV030", "INV043", "INV294", "INV303", "INV304"))
                   or x[0] in {f"INV{r:03d}" for r in (SEALROWS | TSROWS)} for x in ALL])

sys.path.insert(0, G + "09-new-ideas/run-all-/step4")
from tagfix_t3247u import F as _F47
ALL = [(x[0], x[1] + " | tag-fix : " + _F47[x[0]]) + tuple(x[2:]) if x[0] in _F47 else x for x in ALL]

src = open(G + "09-new-ideas/supermax-step4-/run.py").read
blk = src[src.index("TAG={"):src.index("pairs_total=n*(n-1)")]
sns = {"np": np, "re": re, "ALL": ALL, "n": n}
exec(blk, sns)
X, E, neg = sns["X"], sns["E"], sns["neg"]

sys.path.insert(0, G + "09-new-ideas/STEP4-SIM-LIBRARY")
import step4_scorer, step4_loader
S_OLD = sns["S"]
S = step4_scorer.hub_fair_scores(X, E, neg)
TW = 0.5 * (S + S.T); np.fill_diagonal(TW, -1e9)
conc_old, max_share_old = step4_scorer.top10_concentration(S_OLD)
conc_new, max_share_new = step4_scorer.top10_concentration(S)
top10_idx = np.argpartition(-TW, 10, axis=1)[:, :10]
hc = collections.Counter(top10_idx.ravel)
top_hubs = [(ids[i], round(c / n, 4)) for i, c in hc.most_common(10)]

words_base = step4_loader.load
dec24_25_path = G + "09-new-ideas/step4-full-power-christmas-2026-12-25/DEC24-25-WORDS-SUPPLEMENT-PRIVATE.txt"
dec26_rad_path = G + "09-new-ideas/step4-layered-radiation-shielding-2026-12-26/DEC26-LAYERED-RADIATION-SHIELDING-WORDS-SUPPLEMENT-PRIVATE.txt"
dec26_new_path = os.path.join(RUN, "DEC26-BASALT-SILICA-CERAMIC-WORDS-SUPPLEMENT-PRIVATE.txt")

dec24_25_msgs = set(re.findall(r"t\d+u", open(dec24_25_path, encoding="utf-8").read)) if os.path.exists(dec24_25_path) else set
dec26_rad_msgs = set(re.findall(r"t8[78]\d{2}u", open(dec26_rad_path, encoding="utf-8").read)) if os.path.exists(dec26_rad_path) else set
dec26_new_msgs = set(re.findall(r"t88\d{2}u", open(dec26_new_path, encoding="utf-8").read))
dec26_all_unique = dec26_rad_msgs | dec26_new_msgs
messages_total = len(words_base) + len(dec24_25_msgs) + len(dec26_all_unique)

ix = {k: i for i, k in enumerate(ids)}
syl = {k for k in ids if "SYL" in k.upper or "syldrun" in ALL[ix[k]][1].lower}
has_hsylctl1 = "HSYLCTL1" in ix

focus_keys = [k for k, _, _ in NEWK]
focus_top = {}
low_ranked = []
sealed_syl_pairs = []

for fk in focus_keys:
    fi = ix[fk]
    row = TW[fi]
    order = np.argsort(-row)
    open_partners = []
    for j in order:
        if j == fi: continue
        pj = ids[j]
        sc = float(row[j])
        if pj in syl or ispriv[j]:
            if len(sealed_syl_pairs) < 40 and sc > 0.0:
                sealed_syl_pairs.append({"a": fk, "b": pj, "score": round(sc, 4), "b_desc": ALL[j][1][:140]})
            continue
        if len(open_partners) < 12:
            open_partners.append({"id": pj, "score": round(sc, 4), "pub": bool(ispub[j]), "desc": ALL[j][1][:140]})
    focus_top[fk] = open_partners
    for j in order[::-1]:
        if j == fi or ispriv[j] or ids[j] in syl: continue
        low_ranked.append({"a": fk, "b": ids[j], "score": round(float(row[j]), 4), "desc": ALL[j][1][:100]})
        if len([x for x in low_ranked if x["a"] == fk]) >= 3:
            break

res = {
    "n_items": n,
    "his_items": int(np.sum(~ispub)),
    "pub_items": int(np.sum(ispub)),
    "priv_items": int(np.sum(ispriv)),
    "n_directed_pairs": int(n * (n - 1)),
    "n_skipped": 0,
    "cycled_back_in": 0,
    "messages_base": len(words_base),
    "messages_dec24_25_unique": len(dec24_25_msgs),
    "messages_dec26_unique": len(dec26_all_unique),
    "messages_dec26_new_panel": len(dec26_new_msgs),
    "n_messages": messages_total,
    "top10_concentration_old": round(float(conc_old), 4),
    "top10_concentration": round(float(conc_new), 4),
    "max_hub_share_old": round(float(max_share_old), 4),
    "max_hub_share": round(float(max_share_new), 4),
    "top_hubs": top_hubs,
    "hsylctl1_present_in_registry": has_hsylctl1,
    "syldrun_commercial_credit_usd": 0,
    "new_keys": focus_keys,
    "focus_top": focus_top,
    "low_ranked": low_ranked,
    "sealed_syl_pairs": sealed_syl_pairs,
}
out_path = os.path.join(R, "COMBINE-RESULTS.json")
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(res, f, indent=2)
os.chmod(out_path, 0o600)
print(json.dumps({k: res[k] for k in ["n_items", "n_messages", "n_directed_pairs", "n_skipped", "top10_concentration_old", "top10_concentration", "hsylctl1_present_in_registry", "top_hubs"]}, indent=2))
