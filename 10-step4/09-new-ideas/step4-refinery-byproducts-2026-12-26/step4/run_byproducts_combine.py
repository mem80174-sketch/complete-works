#!/usr/bin/env python3
"""Day-One Step 4 All-Against-All Combine for the project
Horizontal Vacuum Sawtooth-Chamber Oil Refinery + Domestic 443 C+ Acid-and-Alkali-Resistant 20 nm Nanofilter
(Dec 26, 2026, - + 4 notebook sketches).
Uses canonical Day-One loader, tagfix_, step4_loader.py, and step4_scorer.hub_fair_scores.
Syldrun and private trade-secret/nuclear pointers are excluded from open commercial rankings
and written strictly inside sealed/SEALED-REFINERY-BYPRODUCTS-CHOICES-AND-SYLDRUN.md (mode 600)."""
import os, sys, re, json, collections
os.umask(0o077)
import numpy as np

RUN = "/workspace/legal/09-new-ideas/step4-refinery-byproducts-2026-12-26"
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
]
for k, tt, o in CARRY:
    if k not in _ex:
        items.append((k, tt, o, True)); _ex.add(k)

NEWK = [
    ("HOILVAC26", "Horizontal Vacuum Multi-Chamber Distillation Block replacing 150-200 ft vertical crude tower; lowers boiling points across all tiers, cuts heat/power, accelerates VGO flash; evaluates single-vacuum vs two-pressure staged vacuum ()", "the"),
    ("HOILROVB26", "Four side-by-side vertical-divider chambers with sawtooth angled roofs in reversed R/O/Y/B thermal order (Red hot -> Orange -> Yellow -> Blue cool) and reverse feed pipe angles ( + sketches 1-4)", "the"),
    ("HOILNAPH26", "Reversed naphtha reflux line piping cooled naphtha into all 4 sections (B->Y->O->R) counter-current to rising vapor, cooling and splitting upward to slash recooling and reheating energy losses (- + sketches 3-4)", "the"),
    ("HOILCUP26", "Two-layer horizontal Bottom base (top crude, bottom heavy bottoms/cake) with tapered cup-shaped bottom focusing pressure and dry steam stripping boost into FCC, heated by lower-temp electric heating rods and Hexformer 64/234,306 power to eliminate flame hot-spot coking (- + sketches 1-4)", "the"),
    ("HOILFCC26", "Sealed slide-out FCC/coker tray (when door is engaged it seals) plus twin alternating lock-chamber cartridge variant for zero-downtime continuous petcoke and spent catalyst harvesting ( + sketches 1-4)", "the"),
    ("HOILWHR26", "Integrated FCC 650-730 C excess heat recovery loop driving the distillation oven/layers plus surplus heat/pressure routed to power converter (expander/ORC/WHR) for battery storage, on-site use, or grid sale (, )", "the"),
    ("HOILZMP26", "Zero-moving-parts passive vacuum refinery vs waste-heat/pressure-powered few-moving-parts variant head-to-head reliability, turnaround, footprint, and CapEx/OpEx optimization (, )", "the"),
    ("HOILNANO26", "Domestic U.S. 443 C+ acid-AND-alkali-resistant 20 nm nanofilter beating Russian PNBI (44% alkali loss): sintered SiC / alumina-zirconia ceramic nanofiber membrane, basalt-ceramic composite, dual-stage PTFE/PBI polish (<5% mass loss in both acid and alkali, -, )", "the"),
    ("HOILFLUE26", "Indirect 150-300 C flue-gas heat-exchange loop (strictly indirect jackets/coils, never mixing O2 flue gas with oil vapor) with density/weight-sorted gas exit ports capturing SOx acid (for sale or catalyst metal leaching) and CO2 (, )", "the"),
    ("HOILSKID26", "Parallel brownfield modular skid pre-build next to live refinery with live tie-in via isolation valves and #451 fail-open bypass damper for zero forced outage (-)", "the"),
    ("HOILSHAP26", "Optimal chamber geometry and skid footprint study comparing tapered cup/frustum, sawtooth/chevron, golden-ratio ovoid, cylinder, and rectangular skid across Tier C, Tier M, and Tier P ()", "the"),
    ("HOILELEC26", "Dielectric-insulated spark-free electrostatic purification rods/plates inside/around R/O/Y/B tiers (Class I Div 1, <30% breakdown voltage) for electro-coalescence and polar impurity knockdown (S/N compounds, water micro-droplets, asphaltene micelles, fine carbon/catalyst mist) plus optional external wrapped AC induction current coils (Hexformer 64/234,306 tie-in) for contactless zone temp trimming and film spreading ()", "the"),
    ("HOILNCOK26", "Modular Tier P Needle-Coke Stop-Point allowing operators to stop at on-site Calcined Needle Coke ($1,500-$3,000/ton, Tier P1a, lower CapEx) OR add the FCC/Hexformer-powered electric graphitization skid for EV battery synthetic graphite ($6,000-$12,000/ton, Tier P1b/P2) ()", "the"),
    ("HOILDIAG26", "Layout C Hybrid Naphtha Piping: 8-12% metered R-first flash-strip naphtha slip + single diagonal \\ half-V inter-tooth pipes between same-pressure pairs (R\\O at 30 mmHg and Y\\B at 350 mmHg) + sealed pressure bulkhead (Y|O) + main cool liquid reflux on B->Y; documents both direct metered and half-V diagonal options (-)", "the"),
    ("HOILBRIN26", "Front-End Crude-Line Brine & Electric/Chemical Pre-Stripper using the seawater/brine separation tech at the desalter stage BEFORE the vacuum oven: 95%+ closed-loop wash-water recycle, 99%+ salt/chloride/sediment stripping (eliminating HCl overhead corrosion in B/Y), NaCl/Mg/Br (+ conservative Li) mineral harvest, and honest metal split (15-35% front-door accessible V/Ni pre-demetallization extending FCC catalyst life + 65-85% back-door porphyrin V/Ni/La/Ce capture in twin sealed FCC trays + SOx acid leach) ()", "the"),
    ("HOILSLOPE26", "Inclined/declined sawtooth-chamber base floors (pipe drip corners) at about 3-8 deg inside each R/O/Y/B chamber while preserving identical internal chamber volume, plus sloped bottom crude entry duct/intake floor for gravity-assisted bottoms drainage, sediment/asphaltene knock-out, and smooth low-turbulence entry; horizontal direction head-to-head left-low/right-high versus left-high/right-low, and resulting lower furnace heat, power, or surplus (, , , )", "the"),
    ("HOILMESH26", "All-electric charged-mesh vacuum cascade pipe refinery: a series of conductive ceramic/SiC/alloy low-voltage resistively or inductively heated plus current-limited dielectric-insulated HVDC-charged meshes inside an angled downhill vacuum trunk pipe (elevated downhill or buried underground for thermal regulation and containment), crude pours through nonstop from crude line to brine filter to bigger pipe, each mesh catches and separates at the correct temperature for each stack tier, naphtha hits each side sawtooth chamber dump along the way, coarse-to-fine mesh grading with dual swing cartridges or polarity-reversal flush anti-fouling, zero open-flame furnace (, , )", "the"),
    ("HOILACID26", "Closed-loop water and acid-gas recovery for the charged-mesh cascade: trace water flashed at the first cool vacuum mesh as sour water, compact DC electro-stripper or thermal-flash reinforced chamber, 95-97% wash and cooling water recycle, captured H2S to elemental sulfur or sulfuric acid for sale or on-site V/Ni metal leaching, NH3 to ammonium sulfate fertilizer, clean C1-C4 light gas to on-site SOFC or microturbine self-power ()", "the"),
    ("HOILCAKE26", "No-arc electric bottom cake finisher: bottom layer collects the cake and direct resistive Joule or inductive electric charge finishes the cake, explicitly not white arc weld flash, no furnace, just FCC charge to finish into anode or needle coke ()", "the"),
    ("HOILHYBE26", "Hybrid Electric-Mesh plus Horizontal Vacuum Sawtooth combo benchmark: charged heated meshes and HVDC stripping placed inside the V3 hybrid sawtooth chambers with FCC heat-to-power, compared head-to-head against the standalone all-electric charged-mesh cascade and the V3 hybrid sawtooth winner ( standalone in same file,  compare to the hybrid winner)", "the"),
    ("HOILBYPR26", "Zero-waste oil refinery byproducts hub converting heavy bottoms and petcoke into needle coke, battery-grade synthetic graphite, and pitch carbon fiber while leaching V, Ni, La, Ce from spent FCC catalyst with captured SOx acid (-, , )", "the"),
    ("HOILGRAPH26", "Synthetic Battery-Grade Graphite (>99.95% C) from modular petroleum needle-coke stop-point () via continuous inductive/Acheson graphitization powered by FCC WHR/Hexformer electric bus + IRA 45X domestic U.S. supply chain, linking to #451 coal-tar needle coke (, , )", "the"),
    ("HOILPCF26", "Pitch-Based High-Modulus / Ultra-High-Modulus Carbon Fiber (HM/UHM, 420-750 GPa, 500-900 W/m-K) from disjoint 8% clean low-sulfur FCC decant oil / vacuum resid slip-stream via mesophase pitch preparation, melt spinning, oxidative stabilization, and carbonization (, )", "the"),
    ("HOILVNI26", "Dual-Door Vanadium (V2O5 99.5% battery-grade) & Nickel (NiSO4.6H2O cathode-grade) hydrometallurgical recovery combining 18-30% front-door brine/electric-mesh strip + 65-82% back-door resid/coke-ash capture using 100% on-site H2SO4 from captured H2S (, , , )", "the"),
    ("HOILLACE26", "Lanthanum (La2O3) & Cerium (CeO2) rare-earth recovery from spent FCC equilibrium catalyst (E-cat, 1.5-3.0 wt% REO) using shared on-site H2SO4 leach + 600 C acid/alkali-resistant domestic ceramic nanofilter (HOILNANO26) + selective precipitation + zero-landfill SCM pozzolan valorization (, , , )", "the"),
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
dec26_msgs = re.findall(r"t87\d{2}u", open(os.path.join(RUN, "DEC26-REFINERY-BYPRODUCTS-WORDS-SUPPLEMENT-PRIVATE.txt"), encoding="utf-8").read)

ix = {k: i for i, k in enumerate(ids)}
syl = {k for k in ids if "SYL" in k.upper or "syldrun" in ALL[ix[k]][1].lower}
okj = (~ispub) & (~ispriv)
anchors = [k for k, _, _ in NEWK]
anchor_set = set(anchors)
inv_idx = [j for j, k in enumerate(ids) if re.match(r"^INV\d{3}$", k) and okj[j] and k not in syl]
priv_idx = [j for j, k in enumerate(ids) if ispriv[j]]

partners, inv_partners = {}, {}
for a in anchors:
    i = ix[a]
    order = [j for j in np.argsort(-TW[i]) if j != i and okj[j] and ids[j] not in anchor_set and ids[j] not in syl][:15]
    partners[a] = [dict(id=ids[j], two_way=round(float(TW[i, j]), 3), desc=ALL[j][1][:180]) for j in order]
    order2 = sorted(inv_idx, key=lambda j: -TW[i, j])[:15]
    inv_partners[a] = [dict(id=ids[j], two_way=round(float(TW[i, j]), 3), desc=ALL[j][1][:180]) for j in order2]

top_cross = []
for a in anchors:
    i = ix[a]
    for j in inv_idx:
        top_cross.append((float(TW[i, j]), a, ids[j], ALL[j][1][:160]))
top_cross.sort(reverse=True)
top_cross_25 = [dict(two_way=round(sc, 3), anchor=a, master_id=mid, desc=d) for sc, a, mid, d in top_cross[:25]]
low_pairs = [dict(two_way=round(sc, 3), anchor=a, master_id=mid, desc=d) for sc, a, mid, d in top_cross[-15:]]

sealed_matches = []
for a in anchors:
    i = ix[a]
    for j in priv_idx:
        sc = float(TW[i, j])
        if sc > 0.45:
            sealed_matches.append((sc, a, ids[j], ALL[j][1][:140]))
sealed_matches.sort(reverse=True)
hsyl = {a: round(float(TW[ix[a], ix["HSYLCTL1"]]), 3) for a in anchors} if "HSYLCTL1" in ix else {}

out = {
    "run_date": "2026-12-26",
    "catalog_total_items": n,
    "open_items": int(okj.sum),
    "public_items": int(ispub.sum),
    "private_pointer_items": int(ispriv.sum),
    "master_inventions_count": len(row_nums),
    "master_inventions_max_row": max(row_nums),
    "words_base_count": len(words_base),
    "dec24_25_supplement_ids": len(set(dec24_25_msgs)),
    "dec26_supplement_ids": len(set(dec26_msgs)),
    "total_directed_pairs": int(n * (n - 1)),
    "total_unordered_pairs": int(n * (n - 1) // 2),
    "skipped_for_volume_or_budget": 0,
    "cycled_back_in": 0,
    "top10_concentration_old": round(float(conc_old), 4),
    "top10_concentration_hub_fair": round(float(conc_new), 4),
    "max_single_hub_share_old": round(float(hub_old), 4),
    "max_single_hub_share_hub_fair": round(float(hub_new), 4),
    "top_hubs": top_hubs,
    "new_oil_anchors": anchors,
    "partners": partners,
    "inv_partners": inv_partners,
    "top_cross_25": top_cross_25,
    "low_ranked_15": low_pairs,
    "sealed_pointer_synergies_count": len(sealed_matches),
}
with open(os.path.join(R, "COMBINE-RESULTS.json"), "w", encoding="utf-8") as f:
    json.dump(out, f, indent=2)
os.chmod(os.path.join(R, "COMBINE-RESULTS.json"), 0o600)

sealed_md = [
    "# SEALED: Refinery Byproducts Recovery Line - Optional Choices, Syldrun Control-Layer & Private Pointers (Dec 26, 2026)",
    "",
    "**CLASSIFICATION:** STRICTLY PRIVATE / SEALED (mode 600 inside mode 700 sealed/).",
    "Syldrun is strictly excluded from all commercial outreach, build-package savings models, and open/patentable output (project rule Dec 21, ).",
    "No secret recipes, no nuclear details, no DOB.",
    "",
    "## 1. Standing Syldrun Control-Layer Pointer Scores (HSYLCTL1 - Future Roadmap Only, Zero Commercial Credit)",
    f"- Total private/trade-secret pointer items in full Step 4 matrix: **{len(priv_idx)}**",
    f"- Directed oil-anchor to private-pointer synergies > 0.45: **{len(sealed_matches)}**",
    "",
    "| Oil Anchor | HSYLCTL1 Two-Way Score | Potential Future Software Control Role (Zero Commercial Credit Taken) |",
    "|---|---:|---|",
]
for a in anchors:
    sealed_md.append(f"| {a} | {hsyl.get(a, 'n/a')} | Future closed-loop vacuum pressure, reflux flow, heating-rod thermal balance, and fail-open safety gating once Syldrun is built |")

sealed_md += [
    "",
    "## 2. Top Private-Pointer Cross-Matches (Pointer IDs Only)",
    "| Two-Way | Oil Anchor | Private Pointer ID | Generic Pointer Note |",
    "|---:|---|---|---|",
]
for sc, a, pid, desc in sealed_matches[:20]:
    sealed_md.append(f"| {sc:.3f} | {a} | {pid} | {desc} |")

sealed_md += [
    "",
    "## 3. optional Optional Engineering Choices (For the Review Only - Not Attributed as the Claims)",
    "1. **Choice O1 (Vacuum Staging):** Single-pressure deep vacuum (25-50 mmHg) vs. Two-pressure staged vacuum (Stage A mild vacuum 300-450 mmHg / 6-9 psia for light naphtha/kerosene condensation with ambient air/water coolers + Stage B deep vacuum 25-40 mmHg for heavy diesel/VGO fast flash). Physics sim favors Two-Pressure Staged Vacuum to cut vacuum-pump vapor volume by >6x and avoid cryogenic overhead refrigeration.",
    "2. **Choice O2 (Slide-Out FCC Tray):** Single sealed pull-out tray (brief batch swap) vs. Twin alternating lock-chamber sealed slide-out trays (zero-downtime continuous petcoke + spent catalyst harvesting).",
    "3. **Choice O3 (Moving Parts):** Zero-moving-parts passive vacuum thermosiphon + internal vapor-lift vs. Waste-heat/pressure-powered few-moving-parts (FCC expander-driven vacuum pump + reflux pump).",
    "4. **Choice O4 (Nanofilter Membrane Stack):** Monolithic sintered SiC + alumina-zirconia ceramic nanofiber (450-600 C, <2.5% acid/alkali loss) vs. Basalt-ceramic composite + PBI/PTFE cold-end polish.",
    "5. **Choice O5 (Modular Build Tier Entry):** Tier C (5-10% slip-stream 10,000 bbl/day starter pod) vs. Tier M (full 150,000 bbl/day crude-unit retrofit) vs. Tier P (full zero-waste refinery + needle-coke/synthetic-graphite + V/Ni/La/Ce hub).",
    "",
]
sealed_path = os.path.join(SEALED, "SEALED-REFINERY-BYPRODUCTS-CHOICES-AND-SYLDRUN.md")
with open(sealed_path, "w", encoding="utf-8") as f:
    f.write("\n".join(sealed_md))
os.chmod(sealed_path, 0o600)

print(json.dumps({k: out[k] for k in [
    "catalog_total_items", "open_items", "public_items", "private_pointer_items",
    "master_inventions_count", "master_inventions_max_row", "words_base_count",
    "dec24_25_supplement_ids", "dec26_supplement_ids",
    "total_directed_pairs", "total_unordered_pairs",
    "top10_concentration_old", "top10_concentration_hub_fair",
    "max_single_hub_share_old", "max_single_hub_share_hub_fair",
    "sealed_pointer_synergies_count"
]}, indent=2))
print("Top 5 cross-matches:", json.dumps(top_cross_25[:5], indent=2))
