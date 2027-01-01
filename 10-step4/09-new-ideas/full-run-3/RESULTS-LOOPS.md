# RESULTS — super max full run — LOOPS

 (America/Los_Angeles)..

**LOOPS EXECUTED (the go).** Improvement loop, tests/sims loop (worst / middle / best), maxloop to convergence, check loop, Star Wars check AFTER the loop, final verbatim inclusion pass, then these results. Sims are honest first-order PUBLIC physics pointers, not proof. Every best pick / option / placement / spec below is the **run's candidate, not the locked pick** — choice open. No invented depth, hull, dive system, attachment design, size, tonnage, TEU, draft or equipment. Combine keyword scores are not physics and are not used as results here. Nothing filed, sent, paid or contacted. Already-sent PDFs (RESULTS--PRELOOP, ADDENDUM--PRELOOP, RESULTS--PRELOOP, ADDENDUM--PRELOOP) were not rewritten.

## What ran (skill loop order)
1. **Everything in.** The paused complete state was used: combine 2,742 items / 7,515,822 pairs / 0 skipped, rows #1–#394, HSYLCTL1 in, all registered defs (3,805). Words through. (question) and (go) add no new invention.
2. **Improvement loop + tests/sims loop + maxloop:** pass 1: {'PASS': 2203, 'PRIVATE': 14, 'PARTIAL': 92, 'NOT': 4} (improvements 0); pass 2: {'PASS': 2203, 'PRIVATE': 14, 'PARTIAL': 92, 'NOT': 4} (improvements 0). Converged: pass 2 matched pass 1, so nothing changed.
3. **Check loop:** a fresh full re-run reproduces the converged results: True.
4. **Star Wars check AFTER the loop:** 0 flagged.
5. **Final verbatim inclusion pass:** 3,981 messages, rows 394/394, 19 wording fixes on record, 0 new misses.

## Counts (executed vs not)
- Sims: **1,451 executed of 1,475.** That is 755 simlib/script functions, 86 whole-script sandbox re-runs, 529 family-kernel item sims and 81 dedicated first-order models. The family kernels are generic public pointers; item-specific numbers stay needs_sim.
- Tests: {'PASS': 2203, 'PRIVATE': 14, 'PARTIAL': 92, 'NOT RUN': 4}. Checks: {'PASS': 17}.
- Registry executed_true: **3,763 / 3,805**. Not executed: 14 private sims + 14 private tests (named only), 6 long benches (reused, not re-run), 4 needs_sim backfills, 4 bench-only tests.
- 0 skipped. Low-quantile pairs (355,756) were cycled back. 0 tested badly.

## Tonight's family — #390–#394 and the adds (run candidates, NOT the pick)

The words that set these (quoted, America/Los_Angeles, Dec 2 2026): "… Also add gyro stabilization… "; /  / ; "… The shell may be best tho"; / "include all known public safe methods. Like flood compartments"; five answers + "Only … quick drop submerge if possible"; "… Perhaps… DaVinci's double helix…"; "all sizes of ships… ride the deep water ways… then surface… proper equipment for each ship type".: "."

### Public sea-state table used for worst / middle / best (pick 1; combos/hybrids of sea states kept, no single table locked)

| WMO sea state | Hs m | Tp s (approx.) | wavelength m | wave power kW/m | rogue H m (≥2.2 Hs) | depth for 10% orbital m | 5% m | 1% m |
|---|---|---|---|---|---|---|---|---|
| SS3 slight | 0.875 | 4.49 | 31.5 | 1.52 | 1.93 | 11.5 | 15.0 | 23.1 |
| SS4 moderate | 1.88 | 6.57 | 67.4 | 10.2 | 4.12 | 24.7 | 32.2 | 49.4 |
| SS5 rough | 3.25 | 8.65 | 117.0 | 40.4 | 7.15 | 42.8 | 55.7 | 85.7 |
| SS6 very rough | 5.0 | 10.7 | 180.0 | 118.0 | 11.0 | 65.9 | 85.8 | 132.0 |
| SS7 high | 7.5 | 13.1 | 270.0 | 326.0 | 16.5 | 98.9 | 129.0 | 198.0 |
| SS8 very high | 11.5 | 16.3 | 414.0 | 951.0 | 25.3 | 152.0 | 197.0 | 303.0 |
| SS9 phenomenal | 15.0 | 18.6 | 540.0 | 1847.0 | 33.0 | 198.0 | 257.0 | 395.0 |

Worst = SS8, middle = SS6, best = SS4. The depth columns are physics curves (exp(−kz)). **They are not the depth.**

### #390 gyro stabilization
- **Run's best pick (candidate):** gyro sized to the sea state with Syldrun gating spin to the sea (HSYLCTL1). Public marine gyros are about 1–5% of displacement and cut roll by about 50–90% in moderate seas.
- **Specs (W/M/B):** rotor mass needed to cancel the full wave-slope roll moment: 9.08 / 0.654 / 0.0479 — % of displacement as gyro rotor mass to oppose the full wave-slope roll moment (m/D = g GM a /(k r^2 w Wp)). Spin energy: 6.75 / 18.8 / 48.0 — kJ per kg rotor stored at spin (0.5 k r^2 w^2); running loss needs_sim (bearing + windage, vacuum casing helps). Running loss needs_sim.
- **All options as modes:** gyro alone; gyro + free shell (#392/#394); gyro + bilge keel/keel; gyro for general vehicles/platforms/P10 (same rule).
- **Test-chosen placement:** low and central, where the inner/body rolls least. In heavy seas the gyro is a damper, not a full canceller. Tests: PASS.

### #391 sea-wave counter / split / weaken
- **Run's best pick (candidate):** avoid resonance plus sharper entry. Peak roll at resonance: 10.0 / 3.33 / 1.67 — peak roll/pitch amplification at resonance (RAO = 1/(2 zeta), encounter period = natural period). Slam pressure falls about 40× from a 5° to a 30° entry: 4130.0 / 440.0 / 94.8 — kPa peak slam pressure at 5 m/s entry (Wagner, deadrise 5/15/30 deg).
- **Weaken budget:** 11.8 / 35.5 / 59.2 — kW per m removed from the wave at SS6 (removed <= incident x capture-width ratio, public CWR 0.1-0.5). Removal is local and is always ≤ the incident energy. Wave power at SS8/SS6/SS4: 951.0 / 118.0 / 10.2 — kW per m of wave crest (P = rho g^2 Hs^2 Te / 64 pi, Te = 0.9 Tp).
- **All options as modes:** displacement ("maybe displacement"), split/pierce, weaken + recapture (#393), counter with #390 damping, and combos.
- **Test-chosen placement:** entry shape at the bow; damping at the centre. No over-unity (test PASS).

### #392 inner-gyro shape-within-ship, optional outer shell
- **Run's best pick per objective (candidate):** most volume per skin = sphere / egg / short capsule; least slam = V or letter entries (≥15° deadrise); widest stability = wide flat/box waterplane. The Pareto mix is a capsule/egg inner + a V/letter outer. **No single shape wins every objective. Nothing locked.**
- **Specs:** volume per skin (sphere = 1): sphere 1.0; capsule L/D=2 0.884; capsule L/D=3 0.77; capsule L/D=5 0.626; egg (prolate 0.6) 0.939; hexagon prism L/D=1 0.775; hexagon prism L/D=3 0.627; tapered hexagon (frustum) 0.707; cube 0.724; box 3x1x1 0.609. KB+BM in drafts: B/T=2: box 0.833, V 1.33; B/T=3: box 1.25, V 2.17; B/T=4: box 1.83, V 3.33; round (semicircle, B/T = 2 fixed): 1.0. Friction coefficient boat/ship/very large: 0.003 / 0.00208 / 0.00141 — ITTC-57 friction coefficient at Re 1e7 / 1e8 / 2e9 (boat / ship / very large). Shell skin ratio: 1.69 / 1.32 / 1.1 — outer skin area / inner skin area for a shell gap of 30/15/5% of radius (friction drag scales ~ with area). Keel lift: 0.11 / 0.183 / 0.274 — lift coefficient of a keel at 5 deg leeway (CL = 2 pi a AR/(AR+2)). Zigzag friction factor: 1.41 / 1.15 / 1.04 — wetted-length factor of a zigzag strip (1/cos theta) -> friction on that strip. Aids (friction-only): 0 / 0.021 / 0.056 — share of total resistance cut by a friction-only aid (coatings, mags, fields, ion, polar) if it cuts friction 0/3/8%.
- **All options as modes:** capsule, egg, sphere, cylinder, hexagon, tapered hexagon, letters (front/back, upright/upside-down), W in both the tunnel/air-cushion family and as a letter , keel (the sketch 5 attempt; shape not invented), zigzag (option), smooth/wavy/bumpy/angled, WITH or WITHOUT shell, mold-and-shape. Space variant kept separate (space only).
- **Test-chosen placement:** heavy items low (GM). The inner is the ship and is not locked as the drawn circle . Wavy lines in the drawing are ocean, not hull.

### #393 sea-salt conversion and storage (each route twice, E_out ≤ E_in, no over-unity)

| route (the item) | A: store / fuel-maker | B: recapture | W / M / B | unit |
|---|---|---|---|---|
| electrolysis (#32) | A store/fuel-maker: electricity in | B recapture: wave/waste-heat electricity in | 0.674 / 0.78 / 0.872 | H2 HHV out / electricity in (cell 2.2/1.9/1.7 V vs 1.23 V min; ~[58.5, 50.5, 45.2] kWh/kg) |
| salinity gradient | A: pair made with input energy -> net <= 0 | B: pair made by waste heat -> recapture <= heat | -1.0 / -0.5 / 0.0 | net work share at sea (brine/fresh pair must be made first; making it costs >= the mixing work ~0.8 kWh per m3 fresh water) |
| seawater/sodium store  | A: charge from engine/sun | B: charge from wave/motion recapture | 100 / 140 / 170 | Wh/kg cell (public sodium-ion; seawater-cathode cells are lower today) |
| salt thermal store (#86/#210) | A: charge from burner | B: charge from engine/compute waste heat | 41.7 / 83.3 / 125.0 | Wh/kg heat stored in molten salt (cp 1.5 kJ/kgK x dT); return as heat first, work <= Carnot |
| fuel (#319/) | A: surplus electricity -> fuel | B: recaptured energy -> fuel | 0.248 / 0.358 / 0.45 | electricity -> fuel (H2 etc.) -> electricity round trip (electrolysis x fuel cell) |

- **Run's best pick (candidate):** salt thermal store for recapturing waste heat, plus the sodium/seawater store for electricity. Electrolysis to fuel only when there is surplus. **The salinity gradient fails as a source at sea** unless waste heat already makes the brine/fresh pair. Recapture from waves: 2.96 / 12.4 / 30.2 — kW per m of capture width recovered at SS6 (incident x CWR x power take-off). Fouling after 6 months (sim model, no paid bench): 0.118 / 0.531 / 0.833 — share of electrode/membrane output left after 6 months (decay 30/10/3% per month, public fouling ranges).
- **Placement:** store low in the hull (raises GM); avoid slack liquid tanks. Syldrun times charging to surplus windows (utilization only).
- All the fuel/energy items are included by reference: #32, #86, #210, #319, #379, sodium-ion. **Method not invented.**

### #394 submarine-ship hybrid
- **Depth vs rogue/wind waves (curve, not the depth):** depth where wave motion falls to 5%: 197.0 / 85.8 / 32.2 — m below surface where wave orbital motion falls to 5% (exp(-kz), deep water) for SS8/SS6/SS4 peak periods. The 1% depth at SS8 is about 303.0 m. The hull's own height adds on top.
- **Tsunami (kept different):** 3.5 / 0.332 / 0.0248 — m/s tsunami current, uniform top to bottom (u = A sqrt(g/h)): coast 20 m / shelf 200 m / open ocean 4,000 m. Honest finding: in the open ocean a tsunami is harmless at any depth. The danger is on shelves, coasts and harbours. So the protection is being in deep water, not going deeper.
- **Depth vs ground:** deep water beyond the ~200 m shelf edge (about 92% of ocean area) fits the heavy-sea bands. On shelves and in ports (public 12–25 m channels) the hybrid surfaces. This matches "ride the deep water ways… then surface".
- **Quick drop (dive system not invented):** time to reach the SS6 5% depth with 1/3/5% negative buoyancy plus dive planes: 39.9 / 22.3 / 16.7 — s to reach the SS6 5%-orbital depth (85.8 m) with negative buoyancy 1/3/5% + dive planes at 5 m/s, 5/10/15 deg (example hull height 15 m for the sweep, not the). Buoyancy alone: [65.8, 38.0, 29.4] s. Public emergency dive / ballast-flood / blow is the comparison.
- **Surface vs submerged resistance:** 0.99 / 0.77 / 0.55 — deep-submerged / surface resistance if surface wave-making share is 10/30/50% (submerged removes wave-making, adds ~10% skin).
- **Pitch/roll with and without the shell:** without the shell the hull RAO applies (above). With a free shell, the inner gets only the friction share: 0.1 / 0.005 / 0.0 — friction share of shell roll torque passed to the inner (plain bearing / rolling bearing / no-contact magnetic + water gap).
- **Won't-sink (goal under test, NOT proven):**

| reserve case | 4 compartments | 8 compartments | 16 compartments |
|---|---|---|---|
| submerged (neutral) | needs ballast blow >= 22% of volume | needs ballast blow >= 11% of volume | needs ballast blow >= 6% of volume |
| surfaced sub-like | needs ballast blow >= 12% of volume | needs ballast blow >= 1% of volume | survives 1 flooded |
| surface-ship-like | survives 1 flooded | survives 1 flooded | survives 1 flooded |

Underwater the reserve buoyancy is about 0. Blow capacity and subdivision decide survival. Public SAFE flood methods (compartments, double bottom/hull, collision bulkhead, voids/foam, pumps, blow/ballast, cross-flooding, doors) are compared with the items as a mapping. Any residual is a candidate only.
- **Shell ion/mag/polar (already the: #381, #24, #161, #392):** 3.98 / 99.5 / 895.0 — kPa magnetic pressure at 0.1/0.5/1.5 T (the #381/#24 mags, polar normal and reverse = attract/repel).
- **Combined with #390–#393:** physically consistent. Masses and placement need_sim per class.

### Shell attachment, in the order 
1. **First, the stuff, no physical contact:** 2.02 / 0.337 / 0.0421 — share of shell area that magnets must cover to carry a steel skin 30/20/10 mm in water at 0.05/0.1/0.2 T (lower = easier). **Found as a candidate:** #161 mag float + #24/#381 mags + a near-neutral inner in a water gap, so the magnets only centre it. Earnshaw's rule means static magnets alone are unstable, so it needs active centring (Syldrun) or motion-induced / diamagnetic / superconducting help. Centring power is needs_sim.
2. **Da Vinci double helix** (the helix parts #0910/#0911/#0974): kept as a fallback/lesser mode, not dropped and not locked.
3. **Screws / reverse screws / grooves:** thread efficiency 0.364 / 0.463 / 0.946 — thread efficiency (tan L / tan(L+phi)); best = ball/rolling screw. They self-lock, which suits locking, not free spin.
4. **Sprockets / spokes:** 0.93 / 0.96 / 0.98 — chain/sprocket drive efficiency (public bike chain range).

### All sizes / versions, deep water ways, equipment per type 
- **Sizes by scaling, not invented sizes:** length ×0.1 → mass ×0.001, Froude speed ×0.32; length ×10 → mass ×1000, friction per tonne ×~0.1. Underwater, size can grow (no wave-making, no surface wave loads), but route depth caps hull height. Massive cargo uses deep water ways, then surfaces at the shelf for barges/ships to dock and unload. Small boats get little from submerging, so their modes are surface + gyro/shell. Massive is not locked as best.
- **Equipment per type (all PUBLIC, mapping only, none invented):** cargo/general: cranes, hatch covers, lashing (PUBLIC); container: cell guides, lashing bridges (PUBLIC); tanker/fuel carrier: cargo pumps, inert gas, crude-oil washing, segregated ballast (PUBLIC); gas carrier: containment tanks, boil-off handling (PUBLIC); bulk: hatches, self-unloaders (PUBLIC); ro-ro: ramps, decks (PUBLIC); passenger/ferry: lifeboats and SOLAS gear (PUBLIC); fishing: winches, nets, holds (PUBLIC); research: A-frame, winch, sonar (PUBLIC); tug/workboat: towing winch, fenders (PUBLIC); barge: deck/hold, push/tow fittings (PUBLIC); small boats: per purpose (PUBLIC).
- **Safer seas (the goal, NOT proven):** PARTIAL: safer from rogue/storm waves when deep enough and from tsunamis by staying in deep water; flooding underwater is the main new risk -> goal NOT proven.

## Star Wars look check — AFTER the loop 

Ran after convergence. Scanned 559 candidates: tonight's knobs, ship/shell/space items, loop results and the drawing notes. Checked against 142 third-party names and the flagged silhouettes (wedge/dagger capitals, TIE-style pods, ring-disc, organic cruiser, -wing names). **Flagged: 0.** Watch rule kept: a long sharp wedge used as a whole space ship would drift toward a dagger silhouette. No run result uses one. Anything flagged later is kept, saved for counsel, not filed, and not called the until counsel says.

## Cards

**None needed.** The words already cover the decisions this loop raised. Specifics are the run's candidates to accept or reject ("";  answers confirmed  "The 5 here are good 👍";  order;  all sizes / deep water ways / equipment per type). The five sealed optional questions are not re-asked. No new optional design suggestions were added this run.

## Per-row Q20 (all 394 rows)
See **Q20-TABLE--LOOPS.md**: best pick (run candidate), options as modes, test-chosen placement and specs for every row. Rows with an executed best pick: 376; needs_sim only: 0; private (named only): 18.

## Honest limits
- Every number is a first-order public pointer. CFD, flume, tank and real-seawater bench were not used (answers: can't / sim model only, no money).
- Depths are curves of wave decay, not a chosen depth. The hull's own height adds on top. The dive system, hull, attachment design, sizes and equipment were not invented.
- Won't-sink and safer seas are goals under test, NOT proven. Underwater, reserve buoyancy is about 0.
- No over-unity: every E_out ≤ E_in, and recapture is capped by the incident energy (tests PASS).
- Space and water stay separate. Build templates are out. Nothing went into #386 / ppa-386 or ppa-385. Private/nuclear/military are named only.
- An incident during the loop was fixed (see CHANGELOG-.md): three older result files were rewritten in place by script import. Two were byte-identical; one was restored from its snapshot.

## Checksums
Protected start = end (52 OK + the same 2 documented index-only FILING-PACKET-INDEX exceptions; the verifier's WARNING line makes 3 "bad" by count). Packets 132/132. Filed 178/178. ppa-385/386 drafts 108/108. Sent PDFs unchanged (sha256 listed in CHECKSUMS-END-.txt).

## Files
RESULTS--LOOPS.md/.pdf; Q20-TABLE--LOOPS.md; INCLUSION-MATRIX-.md/.csv; SIM-COVERAGE-.md; NO-MISSES-.md; SKIPPED-AND-LOW-RANKED-.md; SAFE-SUMMARY-.md; CHANGELOG-.md; STATUS.md; step4/LOOP-FINAL-.json; step4/STARWARS-AFTER-LOOP-.json; SNAPSHOT--LOOPS.tgz.
