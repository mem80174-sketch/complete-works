#!/usr/bin/env python3
"""Day-One Step 4 All-Against-All Combine for the project
Strictly Civilian Layered Tungsten / Boron (B-10) / Hydrogen-Rich + Lanthanide
"Piano-Key" Doped (Gd/La/Ce) + Noble-Gas Ion-Peened & Seeded Ceramic
Radiation & Heat Shielding System (, -).

Uses canonical Day-One loader, tagfix_, step4_loader.py, and step4_scorer.hub_fair_scores.
Syldrun and private trade-secret/nuclear pointers are excluded from open commercial rankings
and written strictly inside sealed/SEALED-LAYERED-RADIATION-CHOICES-AND-SYLDRUN.md (mode 600)."""
import os, sys, re, json, collections
os.umask(0o077)
import numpy as np

RUN = "/workspace/legal/09-new-ideas/step4-layered-radiation-shielding-2026-12-26"
R = os.path.join(RUN, "step4")
SEALED = os.path.join(RUN, "sealed")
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
row_nums = sorted({int(r[0]) for r in master_rows})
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
]
for k, tt, o in CARRY:
    if k not in _ex:
        items.append((k, tt, o, True)); _ex.add(k)

NEWK = [
    ("HRADSTACK26", "Strictly civilian Graded Z-Order 3-Layer Radiation Shield Stack: Outer Layer 1 low-Z hydrogen-rich moderator (HDPE/B4C/BN or ceramic-encapsulated LiBH4) minimizing bremsstrahlung and slowing fast neutrons -> Middle Layer 2 B-10 + 2-5% Gd2O3 piano-key doped neutron capture ceramic -> Inner Layer 3 high-Z Tungsten/WB4 + 1-3% La2O3/CeO2 stabilized gamma & secondary capture-gamma trap (, -)", "the"),
    ("HRADPEEN26", "Noble-Gas (Ar+/He+/Xe+) Ion-Peening (percussion) and Seeded Crystal Growth (horns & winds) ceramic densification for WB4/B4C/SiC shielding tiles: boosts sintered theoretical density from 94% to 98.5-99.4%, eliminates radiation streaming pinholes, and lowers sintering temperature by 150-250 C with net electric kiln savings (-)", "the"),
    ("HRADTHERM26", "High-Temperature Refractory Thermal & Structural Dual-Use Shielding (1,200-1,600 C continuous operation vs 120 C HDPE and 327 C lead melting) with 1-3% La2O3/CeO2 grain-boundary thermal-shock stabilization sourced directly from the refinery spent FCC E-cat recovery for commercial space/orbital compute, civilian SMR/fusion, and lead-free medical/NDT rooms (, -)", "the"),
    ("HRADPIANO26", "Periodic-Table Left+Right+Middle + Bottom-Row Lanthanide Piano-Key Trace-Doped Matrix Architecture (alkali/alkaline-earth + H donors combined with B/C/N/Si/F bridges across W/Hf/Ta/Ti/V/Ni transition metals with 1-5% Gd/La/Ce piano-key tapping and noble-gas percussion + seeded-template loop) for civilian radiation/heat shielding and energy storage (-)", "the"),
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
conc_old, hub_old = step4_scorer.top10_concentration(S_OLD)
conc_new, hub_new = step4_scorer.top10_concentration(S)
top10_idx = np.argpartition(-TW, 10, axis=1)[:, :10]
hc = collections.Counter(top10_idx.ravel)
top_hubs = [(ids[i], round(c / n, 4)) for i, c in hc.most_common(10)]

words_base = step4_loader.load
dec24_25_path = G + "09-new-ideas/step4-full-power-christmas-2026-12-25/DEC24-25-WORDS-SUPPLEMENT-PRIVATE.txt"
dec24_25_msgs = re.findall(r"t\d+u", open(dec24_25_path, encoding="utf-8").read) if os.path.exists(dec24_25_path) else []
dec26_msgs = re.findall(r"t8[78]\d{2}u", open(os.path.join(RUN, "DEC26-LAYERED-RADIATION-SHIELDING-WORDS-SUPPLEMENT-PRIVATE.txt"), encoding="utf-8").read)

ix = {k: i for i, k in enumerate(ids)}
syl = {k for k in ids if "SYL" in k.upper or "syldrun" in ALL[ix[k]][1].lower}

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
    # bottom 3 non-private partners for SKIPPED-AND-LOW-RANKED appendix
    for j in order[::-1]:
        if j == fi or ispriv[j] or ids[j] in syl: continue
        low_ranked.append({"a": fk, "b": ids[j], "score": round(float(row[j]), 4), "desc": ALL[j][1][:100]})
        if len([x for x in low_ranked if x["a"] == fk]) >= 3:
            break

res = {
    "items_total": n,
    "his_items": int(np.sum(~ispub)),
    "pub_items": int(np.sum(ispub)),
    "priv_items": int(np.sum(ispriv)),
    "directed_pairs_total": int(n * (n - 1)),
    "skipped_pairs": 0,
    "cycled_back_in": 0,
    "messages_base": len(words_base),
    "messages_dec24_25_unique": len(set(dec24_25_msgs)),
    "messages_dec26_unique": len(set(dec26_msgs)),
    "messages_total_checked": len(words_base) + len(set(dec24_25_msgs)) + len(set(dec26_msgs)),
    "master_rows_count": len(row_nums),
    "top10_concentration_old": round(float(conc_old), 4),
    "top10_concentration_new": round(float(conc_new), 4),
    "top_hub_old": hub_old,
    "top_hub_new": hub_new,
    "top_hubs": top_hubs,
    "focus_keys": focus_keys,
    "focus_top_open": focus_top,
    "low_ranked_sample": low_ranked,
    "syldrun_open_count": 0,
}

out_json = os.path.join(R, "COMBINE-RESULTS.json")
with open(out_json, "w", encoding="utf-8") as f:
    json.dump(res, f, indent=2)
os.chmod(out_json, 0o600)

# Write sealed file with Syldrun & private/nuclear pointers strictly separated
sealed_md = [
    "# SEALED: Layered Radiation Shielding - Private Choices, Nuclear Pointers & Syldrun Control Notes (MODE 600)",
    "Strictly private. Never mixed into open commercial deliverables or buyer outreach ($0 Syldrun commercial credit).",
    "",
    "## 1. Syldrun Control Layer (HSYLCTL1) Private Notes",
    "- Standing rule (/): Syldrun (HSYLCTL1) remains in the Step 4 registry as a future process-control / ion-beam scheduling / kiln thermal-profile optimizer once built, with $0 commercial credit and zero invented physics gains.",
    "- Private/Syldrun high-scoring pairs captured in Step 4 combine (kept strictly sealed here):",
]
for sp in sealed_syl_pairs[:20]:
    sealed_md.append(f"- {sp['a']} x {sp['b']} (score {sp['score']}): {sp['b_desc']}")
sealed_md += [
    "",
    "## 2. Optional Future Choices (Numbered, optional Notes - Sealed Only)",
    "1. Future separate USPTO provisional filing dedicated solely to the Layered W/B-10/H + Lanthanide Piano-Key Doped + Ion-Peened Radiation & Heat Shielding family (kept strictly separate from the MYSTERIUM-BUNDLE-08 Oil Family).",
    "2. Optional future energy-storage spin-off run for the - Left+Right+Middle + 1-3% La/Ce solid-electrolyte battery lattice.",
    "3. Optional B-10 isotopic enrichment partner integration for Tier P1 fusion monoliths.",
]
sealed_path = os.path.join(SEALED, "SEALED-LAYERED-RADIATION-CHOICES-AND-SYLDRUN.md")
with open(sealed_path, "w", encoding="utf-8") as f:
    f.write("\n".join(sealed_md) + "\n")
os.chmod(sealed_path, 0o600)

print(f"COMBINE_DONE: items={n} pairs={n*(n-1)} msgs={res['messages_total_checked']} conc={res['top10_concentration_old']}->{res['top10_concentration_new']} top_hub={hub_new}")
for fk in focus_keys:
    top3 = ", ".join(f"{p['id']}({p['score']})" for p in focus_top[fk][:3])
    print(f"  {fk}: {top3}")
