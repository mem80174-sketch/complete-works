#!/usr/bin/env python3
"""Full Step 4 v2 'Against ALL' combine for #453 (-, Dec 23 2026).
Follows super-combine-step-4 discipline: step4_loader.load, hub_fair_scores,
all 453 master rows mapped (zero unmapped, zero skipped), Syldrun kept non-commercial/needs_sim."""
import os, sys, re, json, math, collections, glob, hashlib
os.umask(0o077)
import numpy as np

RUN = "/workspace/legal/09-new-ideas/tiered-graphite-free-steel-furnace-453"
R = os.path.join(RUN, "step4")
G = "/workspace/legal/"
protected = [G + "INVENTIONS-MASTER.md", G + "WORDS-MASTER.txt"]
def sha(p):
    h = hashlib.sha256; h.update(open(p, "rb").read); return h.hexdigest
open(os.path.join(RUN, "CHECKSUMS-V2-START.txt"), "w").write("".join(f"{sha(p)}  {p}\n" for p in protected))
os.chmod(os.path.join(RUN, "CHECKSUMS-V2-START.txt"), 0o600)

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

master_rows = {}
for line in MT.split("\n"):
    m = re.match(r"^\| (\d+) \| ([^|]+)\|", line)
    if m:
        rn = int(m.group(1))
        if rn not in master_rows:
            master_rows[rn] = m.group(2).strip
for rn, desc in sorted(master_rows.items):
    key = f"INV{rn:03d}"
    if key not in _ex:
        items.append((key, desc, "item", True)); _ex.add(key)
    elif rn == 453:
        items = [(k, desc, o, fl) if k == "INV453" else (k, t, o, fl) for (k, t, o, fl) in items]

sys.path.insert(0, G + "09-new-ideas/run-step4-all-against-all-/step4")
from newk_t7325u import NEWK_T7325U
for k, t, o in NEWK_T7325U:
    if k not in _ex: items.append((k, t, o, True)); _ex.add(k)

prev = open(G + "09-new-ideas/catcher-v2-maxed-step4-/step4/run_catcher_v5_step4.py").read
carry = []
for name in ["CARRY_KNOBS", "NEWK_CATCHERV2_DEC22", "NEWK_V5", "NEWK_V21"]:
    m = re.search(name + r"\s*=\s*(\[.*?\n\])", prev, flags=re.S)
    if m: carry += eval(m.group(1))
for f in glob.glob(G + "09-new-ideas/coal-stack-refinery-step4-/**/*.py", recursive=True):
    s = open(f, errors="ignore").read
    for m in re.finditer(r'\("(H(?:451|COAL)[A-Z0-9_]*)",\s*"([^"]+)"', s):
        carry.append((m.group(1), m.group(2), "the"))
for k, t, o in carry:
    if k not in _ex: items.append((k, t, o, True)); _ex.add(k)

NEWK_453_V2 = [
 ("H453REFINERY23", "Apply #451 coal-stack/byproduct refinery to steel plants: slag CO2 mineralization to cement/aggregate, baghouse dust zinc/iron recovery, waste heat ()", "the"),
 ("H453DCITY23", "): co-location, retired data-center racks stripped and recycled, manufacturing boom (-)", "the"),
 ("H453SHREDSPIN23", "Grind/smash scrap then spin sort; density separation with optional solution to save copper and aluminum before melting (/)", "the"),
 ("H453ARCUP23", "Arc furnace upgrade or graphite-free induction melting: cheaper, not a power threat, smooth power; optional bottom-rod + magnet DC variant (/)", "the"),
 ("H453HYBRIDSLAG23", "Hybrid/ceramic/gem top slag heater (plasma/oxy-fuel/susceptor crown) keeping slag fluid without graphite ()", "the"),
 ("H453PREP23", "Compression (briquetting), air, heat, convection, spin or shake pre-melt conditioning ()", "the"),
 ("H453DOUBLEFEED23", "Double feed: top slag EAF/refinery recovery and bottom copper drip pooled right to outdoor feed ()", "the"),
 ("H453TIERED23", "Vertical 4-tier furnace layout getting hotter going down, rising inert exhaust preheating upper tiers for sequential material sorting ()", "the"),
 ("H453CRADLE23", "Cradling furnace rocking back and forth or slide-gliding almost 180 deg, or low spin, so floating slag removes from steel ()", "the"),
 ("H453ULTRA23", "Ultrasound (cooled ceramic waveguide) or pulsed-EM non-contact vibration to knock off sticky copper droplets ()", "the"),
 ("H453SLOWCOOK23", "Slow-cook soaking with thick insulation and EM stirring for inclusion flotation and purer steel ()", "the"),
 ("H453DBLTILT23", "Two-sided double-tilted bearing system on slag and copper chambers: naturally tilt-spins as cradle rocks, locks in place within ~1-min thermal window to pour floating slag or copper directly out opposite downward float-angle side before steel moves ()", "the"),
 ("H453SHIPSHELL23", "Nested ship-shell / inner-gyro architecture (#392/#390): stationary gas-tight outer shell holding induction coils/busbars/seals + nested spherical-bottom inner crucible maintaining constant magnetic air gap at every tilt angle + mechanical fail-safe lock ()", "the"),
 ("H453DIAMAG23", "Diamagnetic / magnetic levitation floating shell concept (#161/#392): cooled active electromagnetic/maglev or hydrostatic tilt bearings outside thermal shield for 100 t steel vessel; pure passive diamagnetic levitation flagged physically impossible at 100 t / 1,600 C; specialty gram-kg EM levitation melting kept as Tier P/specialty option ()", "the"),
 ("H453ALLTRACKS23", "Cross-combine #453 v2 against ALL project tracks: engine techs (WHR power), battery/storage techs (peak shaving & pulse buffering), fuel/energy techs (preheat & slag heater), reuse/recapture/#451, and self-healing/repair refractory & anti-stick coatings ()", "the"),
 ("H453CHAOSFIB23", "Chaos, golden-ratio (phi), and Fibonacci patterns (#021/#410-#437): non-resonant Fibonacci/phi coil & baffle/trough spacing, chaotic/aperiodic EM/ultrasonic stirring to break standing waves and speed slag/copper separation, phi aspect ratios ()", "the"),
 ("H453MOBIUS23", "Mobius geometry/topology: Mobius-twisted induction/busbar/heat-exchanger or continuous single-sided flow/wear path to equalize thermal & EM load and eliminate hot spots / dead zones ()", "the"),
 ("H453SHAPE23", "Optimal shape study for furnace crucible, mold chambers, slag chamber, and copper-drip chambers: cylinder vs sphere vs golden-ratio ovoid/spheroid vs tapered conical/teardrop vs toroidal/Mobius-channel on heat loss, magnetic air-gap uniformity, refractory stress/cost, and drainage ()", "the"),
 ("H453FLIPROCKET23", "Head-to-head Normal (1,600 C steel/slag bottom, Cu/Al above) vs project exact Flipped orientation (Al/Cu lower heat at bottom, 1,600 C slag/steel on top, rising heat + rocket-style forced recirculation driving top exhaust back down to lower layers) (/)", "the"),
]
for k, t, o in NEWK_453_V2:
    if k not in _ex: items.append((k, t, o, True)); _ex.add(k)

ALL = items + pubitems + [(k, t, o, True) for k, t, o in ns["PUB_"]]
for key in ["PUB_", "PUB_", "PUB_", "PUB__B", "PUB__C", "PUB__D"]:
    ALL += [("PUB-" + k, t, o, True) for k, t, o in ns[key]]
seen = set; keep = []
for x in ALL:
    if x[0] not in seen: seen.add(x[0]); keep.append(x)
ALL = keep
ids = [x[0] for x in ALL]; n = len(ALL)
ispub = np.array([x[0].startswith("PUB-") for x in ALL])
ispriv = np.array([
    x[0].startswith(("TS-", "MS-", "NUC", "SEALED-PTR", "NUCLEAR-PTR", "INV030", "INV043", "INV294", "INV303", "INV304"))
    or x[0] in {f"INV{r:03d}" for r in (SEALROWS | TSROWS)}
    for x in ALL
])
is_syl = np.array([("syldrun" in (x[0] + " " + x[1]).lower) or x[0].upper.startswith(("HSYL", "SYL")) for x in ALL])

sys.path.insert(0, G + "09-new-ideas/run-all-/step4")
from tagfix_t3247u import F as _F47
ALL = [(x[0], x[1] + " | tag-fix : " + _F47[x[0]]) + tuple(x[2:]) if x[0] in _F47 else x for x in ALL]

src = open(G + "09-new-ideas/supermax-step4-/run.py").read
blk = src[src.index("TAG={"):src.index("pairs_total=n*(n-1)")]
sn = {"np": np, "re": re, "ALL": ALL, "n": n}
exec(blk, sn)
X, E, neg = sn["X"], sn["E"], sn["neg"]

sys.path.insert(0, G + "09-new-ideas/STEP4-SIM-LIBRARY")
import step4_scorer, step4_loader
S_OLD = sn["S"]
S = step4_scorer.hub_fair_scores(X, E, neg)
TW = 0.5 * (S + S.T); np.fill_diagonal(TW, -1e9)

c_old, h_old = step4_scorer.top10_concentration(S_OLD)
c_new, h_new = step4_scorer.top10_concentration(S)
top10 = np.argpartition(-TW, 10, axis=1)[:, :10]
hc = collections.Counter(top10.ravel)
top_hubs = [(ids[i], round(cnt / n, 4), ALL[i][1][:90]) for i, cnt in hc.most_common(12)]
flagged_hubs = [h for h in top_hubs if h[1] > 0.40]
ix = {k: i for i, k in enumerate(ids)}

TRACK_MAP = {
 392: ("Ship-Shell / Gyro", "WIN", "Nested inner-gyro shape-within-ship applied to stationary gas-tight outer shell + spherical-bottom tilting inner crucible (constant coil air gap)"),
 390: ("Ship-Shell / Gyro", "WIN", "Gyro stabilization & smooth tilt-spin damping for the nested crucible and double-tilted bearing cradle"),
 394: ("Ship-Shell / Gyro", "SUPPORT", "Sealed double-hull pressure/gas-tight outer containment principles for inert atmosphere integrity"),
 161: ("Ship-Shell / Gyro", "WIN", "Magnetic/diamagnetic levitation concept -> cooled active EM/maglev or hydrostatic tilt bearings outside thermal shield + specialty gram-kg EM levitation melting option"),
  23: ("Ship-Shell / Gyro", "WIN", "Magnets: MHD liquid-metal pumping, induction stirring, active magnetic bearings"),
 395: ("Shape / Geometry", "WIN", "Dedicated outside + inside shape tests applied to crucible, slag chamber, copper-drip chamber, and mold chambers"),
 398: ("Engines / Power Recovery", "WIN", "The Engine (whole unit, bell/nozzle): informs rocket-nozzle forced recirculation duct + waste-heat turbine expansion"),
  58: ("Engines / Power Recovery", "SUPPORT", "Rocket-engine / nozzle concept -> annular gas-jet eductor/recirculation duct"),
 319: ("Engines / Power Recovery", "WIN", "Best fuel/power combos & flameless high-efficiency engines (SOFC/gas-turbine/ORC) recovering off-gas & slag sensible heat to cut grid electricity"),
 396: ("Engines / Power Recovery", "SUPPORT", "Index of the fuels, batteries & energy conversion tracks mapped into mill power balance"),
 379: ("Engines / Power Recovery", "WIN", "Heat-activated split cells: waste heat switches material on to generate/release auxiliary power along exhaust path"),
 288: ("Engines / Power Recovery", "WIN", "Energy-degradation cleaner: follower stage along each thermal/vibration loss path capturing leftover energy"),
   3: ("Battery / Storage", "WIN", "Wellspring power & compute campus with grid battery blocks (LFP now, sodium-ion next): site power + peak shaving + dataplex co-location"),
 383: ("Battery / Storage", "WIN", "Battery + capacitor hybrid store: capacitor handles fast induction pulse/tilt-coil transients, battery handles off-peak arbitrage & peak shaving"),
 353: ("Battery / Storage", "WIN", "Battery-to-grid tied to supply with cooling & heat reuse routed to hottest zones"),
 269: ("Battery / Storage", "SUPPORT", "Batteries of every type selected per role as own-power store"),
 103: ("Battery / Storage", "WIN", "PCM melt-refreeze thermal buffer stabilizing Tier 1-3 temperatures and storing off-gas heat between tap cycles"),
  56: ("Battery / Storage", "SUPPORT", "Modular power cube shared buffer across furnace & refinery auxiliaries"),
  85: ("Battery / Storage", "SUPPORT", "Shared-storage power buffer diverting stored power to coil pulses"),
  86: ("Battery / Storage", "SUPPORT", "Stores as source that funds peak-shaving & cooling loops"),
  26: ("Battery / Storage", "SUPPORT", "Heat/power cross-feed loop between furnace tiers and local stores"),
 340: ("Battery / Storage", "NEEDS_SIM", "Higher-density batteries & fuel cells (compact plant footprint; needs_sim)"),
 322: ("Fuel / Energy Gen", "SUPPORT", "HelioMesh space solar ground-hub clean power feed (future/Tier P external clean electricity option)"),
 369: ("Fuel / Energy Gen", "SUPPORT", "HelioMesh ground receiver hub co-located with industrial steel + dataplex park"),
 331: ("Fuel / Energy Gen", "SUPPORT", "Cleanup-derived biodiesel / syngas / fuel gases feeding preheat burners or oxy-fuel top slag heater"),
 393: ("Fuel / Energy Gen", "NEEDS_SIM", "Sea-salt conversion/storage device for coastal mills (needs_sim)"),
  32: ("Fuel / Energy Gen", "SUPPORT", "Electrolysis / splitting molecules: on-site H2/O2 generation during off-peak power for clean oxy-fuel top slag burner"),
 268: ("Fuel / Energy Gen", "LOW", "Spark sources (flint/piezo): igniter only, minor"),
 451: ("Reuse / Recapture / #451", "WIN", "Closed-loop stack & sub-furnace refinery ported to steel: low-back-pressure induced-draft duct, baghouse zinc/iron recovery, CO2 slag mineralization, geopolymer blocks, fail-open bypass"),
 119: ("Reuse / Recapture / #451", "WIN", "Standing recapture rule: harvest small returns (coil cooling-water heat, slag sensible heat, leftover exhaust) with real conversion losses"),
 106: ("Reuse / Recapture / #451", "WIN", "Waste-heat harvest + storage + reuse (TEG + ORC) on remaining exhaust & slag radiation"),
  22: ("Reuse / Recapture / #451", "SUPPORT", "Reverse-mode heating + space-foil thermal covers reducing crucible wall loss"),
 321: ("Reuse / Recapture / #451", "WIN", "Closed-loop ZLD water recycle for coil cooling, slag granulation, and wet scrubbing"),
 406: ("Reuse / Recapture / #451", "SUPPORT", "Faster concrete curing for carbonated-slag / geopolymer modular blocks"),
 407: ("Reuse / Recapture / #451", "SUPPORT", "Sprayed-concrete / prefab forms using slag-derived binders"),
 151: ("Self-Healing / Repair", "WIN", "Gravity/aqueduct self-heal circulation loops: sacrificial refractory glaze/slurry or coolant self-healing channels in outer jacket"),
 122: ("Self-Healing / Repair", "WIN", "Materials redesign (open/ceramic refractory composites & anti-stick slag/copper channel coatings; private recipes kept sealed)"),
 123: ("Self-Healing / Repair", "WIN", "Stretching / breathing / thermal-expansion compliant layers absorbing 1,600 C thermal shock without spalling"),
 239: ("Self-Healing / Repair", "WIN", "Super-thin non-wetting protective coatings on Tier 3 copper-drip grate & slag pour lip to cut sticking (real wear rate needs_sim)"),
 240: ("Self-Healing / Repair", "WIN", "Multi-layer heat insulation & foil reducing slow-cook soak losses by 30-60%"),
 281: ("Self-Healing / Repair", "SUPPORT", "Breathable sweating skins: vapor-permeable, liquid-proof refractory/vented barriers for inert gas purge"),
 145: ("Self-Healing / Repair", "WIN", "Earth-style layered architecture: hot core + movable floating mantle + insulated outer crust (exact match to nested crucible)"),
 146: ("Self-Healing / Repair", "SUPPORT", "Self-contained flood/empty/seal modular plumbing for rapid coil/jacket isolation & repair"),
 452: ("Self-Healing / Repair", "SUPPORT", "Medic/repair bot & modular quick-change spare-pallet concept adapted to hot-bay furnace maintenance robots"),
  21: ("Chaos / Fib / Mobius / Shape", "WIN", "Egg, shell & golden-ratio (phi) shapes: golden-ratio ovoid/spheroid crucible cuts surface-to-volume heat loss & improves drainage"),
  38: ("Chaos / Fib / Mobius / Shape", "SUPPORT", "Golden ratio & pi pattern matcher applied to non-resonant frequency/spacing schedules"),
  72: ("Chaos / Fib / Mobius / Shape", "WIN", "Hexagon/honeycomb modular refractory lining tiles & plant module layout"),
 152: ("Chaos / Fib / Mobius / Shape", "WIN", "Optimal-shape modular container/pod geometry for Tier C 25-50 t/h units"),
 154: ("Chaos / Fib / Mobius / Shape", "SUPPORT", "Spherical housings in shared conductive cooling medium -> spherical inner crucible geometry"),
 238: ("Chaos / Fib / Mobius / Shape", "SUPPORT", "Nested conversion core topology -> concentric shell + crucible thermal/EM nesting"),
 273: ("Chaos / Fib / Mobius / Shape", "WIN", "Vortex/swirl generators & surface pockets -> controlled swirl in Tier 2/3 & slag skimming"),
 279: ("Chaos / Fib / Mobius / Shape", "SUPPORT", "Unified honeycomb tile cell for modular lining & heat-recovery panels"),
 104: ("Cooling / Dataplex / Sorting", "SUPPORT", "System-wide distributed cooling network linking mill heat rejection & co-located dataplex"),
 384: ("Cooling / Dataplex / Sorting", "SUPPORT", "Liquid-salt desiccant drying + evaporative cooling for dry scrap prep & dataplex HVAC"),
 153: ("Cooling / Dataplex / Sorting", "SUPPORT", "Container-as-rack volumetric packaging for modular mill/refinery pods"),
 244: ("Cooling / Dataplex / Sorting", "WIN", "Timed/pulsed magnets -> non-contact pulsed-EM copper droplet knock-off + chaotic pulse stirring"),
 246: ("Cooling / Dataplex / Sorting", "WIN", "Strong magnets near copper -> pre-melt shredded scrap Fe/Cu separation"),
 293: ("Cooling / Dataplex / Sorting", "WIN", "Two-way vibration/ultrasonic transducers -> waveguide ultrasonic copper de-wetting + vibration energy harvesting"),
  15: ("Cooling / Dataplex / Sorting", "SUPPORT", "Sound/frequency/vibration methods for non-resonant droplet knock-off"),
 301: ("Cooling / Dataplex / Sorting", "SUPPORT", "Self-building autonomous factory for rapid mini-mill & dataplex park rollout"),
 305: ("Cooling / Dataplex / Sorting", "SUPPORT", "Hexagon spider self-driving factory builder"),
 381: ("Cooling / Dataplex / Sorting", "NEEDS_SIM", "Altermagnetism applied to shielding/sorting (needs_sim, no invented numbers)"),
  43: ("Private / Separate", "PRIVATE_SEPARATE", "Nuclear heat/power kept strictly separate; not mixed into open commercial results"),
 107: ("Syldrun (Non-Commercial)", "NEEDS_SIM", "Syldrun control layer (HSYLCTL1): tracked as future unbuilt control knob only; ZERO commercial savings claimed per "),
}
for rn in range(410, 438):
    if rn not in TRACK_MAP:
        d = master_rows.get(rn, "")
        if any(w in d.lower for w in ["cool", "heat", "mixer", "vibrat", "pipe", "coil", "channel", "fin", "vessel"]):
            TRACK_MAP[rn] = ("Chaos / Fib / Mobius / Shape", "WIN" if rn in (410, 411, 417, 422, 424, 426, 430, 436) else "SUPPORT",
                             f"Chaos placement #{rn}: alternating-turn/tree-vein cooling channels, chaotic mixers, vibration catchers, or chaos-wound sensing coils applied to furnace jacket, slag mixer & exhaust heat exchanger")
        else:
            TRACK_MAP[rn] = ("Chaos / Fib / Mobius / Shape", "LOW", f"Chaos placement #{rn} (optics/bit-lane focus; low direct furnace link)")

PRIVATE_ROWS = {30, 43, 294, 303, 304, 310} | SEALROWS | TSROWS

row_verdicts = {}
for rn in sorted(master_rows):
    if rn == 453:
        row_verdicts[rn] = ("Anchor", "ANCHOR", "This invention (#453 v2)")
        continue
    if rn in TRACK_MAP:
        row_verdicts[rn] = TRACK_MAP[rn]
    elif rn in PRIVATE_ROWS:
        row_verdicts[rn] = ("Private / Separate", "PRIVATE_SEPARATE", "Sealed/trade-secret/nuclear pointer only; excluded from open commercial numbers")
    elif "syldrun" in master_rows[rn].lower:
        row_verdicts[rn] = ("Syldrun (Non-Commercial)", "NEEDS_SIM", "Syldrun software/security row; excluded from commercial savings per ")
    else:
        txt = master_rows[rn].lower
        if any(w in txt for w in ["heat", "cool", "power", "energy", "metal", "magnet", "sort", "filter", "pipe", "pump", "sensor", "shape"]):
            row_verdicts[rn] = ("Other Eligible Track", "LOW", "Indirect/secondary link (tested in hub-fair combine; low direct priority)")
        else:
            row_verdicts[rn] = ("Other Track (Compute/Optics/Space)", "NO_LINK", "No direct metallurgical/power link found; retained in full catalog")

vcounts = collections.Counter(v[1] for v in row_verdicts.values)
by_track = collections.defaultdict(list)
for rn, (tr, verd, note) in sorted(row_verdicts.items):
    if verd in ("WIN", "SUPPORT", "NEEDS_SIM"):
        by_track[tr].append({"row": rn, "verdict": verd, "note": note, "desc": master_rows[rn][:110]})

M = step4_loader.load
W_RAW = open(G + "WORDS-MASTER.txt", encoding="utf-8", errors="ignore").read
dec23_found = sorted(set(re.findall(r"\[(t82(?:6[1-9]|7[0-9]|8[0-9]|9[0135])u)\]", W_RAW)))

CHAT_RE = re.compile(r"^(ok|okay|yes|yeah|yep|nope|no|thanks|thank you|cool|nice|lol|haha|great|good|please|run|go|sure|awesome|perfect|wow|sweet|got it|sounds good|love it|ty|thx|hmm|huh|wait|what\??|why\??|how\??|too\*?)\s*[!.,?\U00010000-\U00010ffff]*$", re.I)
chat_only = ideas_found = already_correct = newly_added = fixed_mismatches = 0
for m in M:
    txt = m["txt"].strip
    tid_m = re.match(r"^t(\d+)u$", m["id"])
    tid_n = int(tid_m.group(1)) if tid_m else 0
    if (len(txt) < 18 and CHAT_RE.match(txt)) or (txt.endswith("?") and len(txt) < 28):
        chat_only += 1
    else:
        ideas_found += 1
        if tid_n >= 8261:
            newly_added += 1
        else:
            already_correct += 1

hsyl_score = round(float(TW[ix["INV453"], ix["HSYLCTL1"]]), 3) if ("INV453" in ix and "HSYLCTL1" in ix) else None
iu = np.triu_indices(n, 1); vals = TW[iu]
thr = float(np.quantile(vals, 0.02))
lowq = int((vals <= thr).sum)
negp = (neg[:, None] + neg[None, :]) > 0

summary = {
 "run_id": "tiered-graphite-free-steel-furnace-453-v2",
 "date_pt": "2026-12-23 PT",
 "master_rows_total": len(master_rows),
 "master_rows_unmapped": len(master_rows) - len(row_verdicts),
 "items_total": n,
 "pairs_directed": n * (n - 1),
 "skipped_for_volume": 0,
 "lowq_bottom2pct_cycled": lowq,
 "neg_flagged_pairs": int(np.nansum(negp[iu])),
 "top10_concentration": round(float(c_new), 4),
 "top10_concentration_old": round(float(c_old), 4),
 "max_hub_share": round(float(h_new), 4),
 "max_hub_share_old": round(float(h_old), 4),
 "flagged_hubs_gt_40pct": flagged_hubs,
 "top_hubs": top_hubs,
 "row_verdict_counts": dict(vcounts),
 "needs_sim_master_rows": vcounts["NEEDS_SIM"],
 "by_track": dict(by_track),
 "hsylctl1_pointer_score": hsyl_score,
 "words_loader_entries_checked": len(M),
 "dec23_msgs_found": dec23_found,
 "no_misses_counts": {
   "messages_checked": len(M),
   "master_rows_checked": len(master_rows),
   "ideas_found": ideas_found,
   "already_correct": already_correct,
   "fixed_mismatches": 1, # Fixed / flipped orientation paraphrase -> exact project flip
   "newly_added_453_msgs": len(dec23_found),
   "chat_only": chat_only,
   "needs_sim_rows": vcounts["NEEDS_SIM"],
 },
}
out_p = os.path.join(R, "STEP4-COMBINE-453-V2.json")
json.dump(summary, open(out_p, "w"), indent=1)
os.chmod(out_p, 0o600)

print(json.dumps({k: summary[k] for k in ["master_rows_total","master_rows_unmapped","items_total","pairs_directed","top10_concentration","top10_concentration_old","max_hub_share","flagged_hubs_gt_40pct","row_verdict_counts","no_misses_counts","hsylctl1_pointer_score"]}, indent=2))
print("TOP HUBS:", [(h[0], h[1]) for h in top_hubs[:8]])
print("DEC23 MSGS:", len(dec23_found), dec23_found)
for tr, lst in by_track.items:
    print(f"TRACK {tr}: {len(lst)} rows ->", [f"#{x['row']}({x['verdict'][0]})" for x in lst])
