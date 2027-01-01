# FINAL COMBINED REPORT — keys, locks, clocks, overlapping rotors, plus the full redo — 18 Nov 2026 — PRIVATE

[Chat quote omitted]

All of it is yours (inventor basis; counsel decides inventorship). Nuclear stays separate. HoldGate and TwinPath are classical; rotating parts do not make them quantum. Military stays generic and held for counsel. Trade secrets stay under NDA.

## 1. What happened, in plain words

1. I saved your words word for word in the idea log and the decisions file, after backing up every file I edit.
2. **Content first:** 10 lock principles and 12 clock principles, 17 mappings to your parts (each tied to your  words and your earlier eye-doctor, pump, flood-gate and freed-fan words), 11 lines of existing art.
3. **Sims:** 15,288 heat rows, 680 aperture rows, 864 pump rows, plus energy, limits, clocks and 18 places. 13 patterns including 3 in a triangle and the triangle spinning; sizes 0.1 mm to 1 m.
4. **Checks:** 43 new checks; I found and fixed six problems on the way (F9 to F14, in `KEYS-LOCKS-CLOCKS-2026-11-18.md`).
5. **Fold-in and redo:** eight new part types (K33 to K40) were added to the inventions file with sizes, counts, materials, places and attachment points; a pump-efficiency sensitivity reran the media model and package stage; the questions and summary were rebuilt.
6. **Honest limits:** the best mechanical gate window is about 45 ns (about 4,500 bit times at 100 Gb/s); the event ceiling is about 1.9e8 per second; bearings wear (13 to 127 rpm-years if rubbing); vacuum forbids oils; dust jams 10 µm gaps; thermal mismatch can exceed the gap.

## 2. Request checklist (every phrase of your  message)

[Chat quote omitted]

| Phrase | Answer | Where |
|---|---|---|
| "Thank u." | Noted with thanks | - |
| "add in at end" | Added after the redo content and before the final report; the redo files were kept and extended (marked Pass 3 sections) | Section 9 |
| "rerun all key and lock principles" | 10 lock principles screened and mapped | `KEYS-LOCKS-CLOCKS` section 2 |
| "clocks like Swiss and grandfather principles" | 12 clock principles: Swiss lever, balance wheel, hairspring, anchor and grandfather pendulum, regulator, gear train, remontoire, complications, tourbillon, planetary, jewels, quartz and MEMS | section 3 |
| "having them overlap while rotating" | Overlap geometry, lens areas, triple overlap, meshing test | section 5 |
| "" | Bits and laser: aperture windows (X2). Energy: magnetic coupling and momentum (X4). Heat: hand-over chains and heat wheel (X1). Cooling: gear and planetary pumps (X3) | section 6 |
| "" | 1 to 9 rotors; triangle, square, pentagon, hex ring, hex plus centre, grid, nested 3 in 6 | section 5 and 6.1 |
| "" | Spinning-carrier versions of triangle, square and hex (rotating and stationary compared) | section 5.2 |
| "try all patterns shapes sizes etc." | 13 patterns, lobes 1 to 24, 9 sizes, 6 speeds, 6 media, 2 rotor materials | section 6 |
| "" | Pass 3 addenda in the inventions and media files; media model, rank and package stage rerun for pump efficiency; question list and summary rebuilt | section 9 |
| "plus checks" | 43 new checks; four older suites rerun; process checks | section 8 |
| "then end with reports and questions" | This report (md and PDF), morning summary, question list 35 to 46, snapshot | sections 10 to 12 |

## 3. Key findings of the keys pass

- **Heat passing:** rotation beats a plain copper bar in 8.4% of rows; best 3.8x for solid copper pockets at 0.3 m and 1 rpm (the nested 3-in-6 conveyor). With water, oil, gas or PCM in a 10 µm gap the gain is about 1.0 to 1.1x.
- **Triangle of three, and spinning:** the three discs share a common region only if r > 0.577 d. Three rotors in a ring cannot mesh in one plane (odd ring). The spinning triangle adds no more than the plain triangle; put rotors at different heights (KC1) or add a sun gear.
- **Laser and bit gating:** shortest window about 45 ns; up to 0.8 million windows per second; per-bit gating is not possible, but a slow burst or time-slot gate and a router are.
- **Pumps:** a 10 to 20 mm water gear pump meets one tower's 43 mL/s at 0.6 to 0.8 total efficiency; planetary multiples work only on meshable (even) patterns.
- **Heat wheel:** about 350 W per 20 K for 3 W fan at 0.3 m (model upper limit; plan with ×0.85); not for vacuum.
- **Clocks:** balance wheel is gravity independent; the grandfather pendulum needs 0.994 m on Earth, 0.164 m on the Moon, nothing in zero g. A mechanical beat cannot be the core clock (P4): ceiling about 1.9e8 events per second at 1 µm features.
- **Magnets and momentum:** contactless coupling works; counter-rotating pairs cancel momentum (even counts only).

### Charts

![k1_gain_vs_size](work-keys-2026-11-18/charts/k1_gain_vs_size.png)

![k2_patterns](work-keys-2026-11-18/charts/k2_patterns.png)

![k3_aperture](work-keys-2026-11-18/charts/k3_aperture.png)

![k4_bearing_life](work-keys-2026-11-18/charts/k4_bearing_life.png)

![k5_ceiling](work-keys-2026-11-18/charts/k5_ceiling.png)

![k6_heatwheel](work-keys-2026-11-18/charts/k6_heatwheel.png)

![k7_pump_eta](work-keys-2026-11-18/charts/k7_pump_eta.png)

![k8_mismatch](work-keys-2026-11-18/charts/k8_mismatch.png)

## 4. Best builds (choices; none adopted)

| # | Build | Choice ids | Gain | Limit |
|---|---|---|---|---|
| B1 | Disc-detainer aperture stack as slow burst or time-slot gate and cycler step (detent wheel, cam schedule) | KC4 KC6 | Windows 45 ns to ms; up to 0.8 M/s | Not per-bit; wear |
| B2 | Gear pump (10 to 20 mm) with remontoire-style buffer; planetary on even rings | KC3 | Meets 43 mL/s per tower | Bearings, seals, filtering; known art |
| B3 | Heat wheel in the freed fan volume | KC2 | About 350 W per 20 K at 0.3 m | No vacuum; known art |
| B4 | Balance-wheel or MEMS slow reference | KC5 | Gravity independent | Not the core clock |
| B5 | Counter-rotating pairs, magnet coupling, contactless bearings | KC7 KC8 KC9 | Zero net momentum; years of life | Cost |
| B6 | Nested rotary thermal conveyor (copper pockets, 0.1 to 0.3 m) | KC1 KC10 | 3.6 to 3.8x a copper bar | A heat pipe or loop is simpler |

## 5. Where they can run

See the place table in `REDO-ALL-INVENTIONS-2026-11-18.md` (Pass 3 addendum): gas heat wheels not in vacuum; pendulum not in zero g; dry film or contactless bearings in vacuum; dust seals on Moon and Mars; Invar housings or matched materials to hold a 10 µm gap.

## 6. Sims in one table

| Sim | What | Rows | Headline |
|---|---|---|---|
| X0 | Overlap geometry, meshing, triple overlap | 13 patterns | Odd rings cannot mesh in one plane |
| X1 | Heat chain and heat wheel | 15,288 | Beats copper bar 8.4% of rows, best 3.8x |
| X2 | Aperture windows | 680 | Shortest 45 ns; 0.8 M windows/s max |
| X3 | Gear and planetary pumps | 864 | 10 to 20 mm meets one tower |
| X4 | Magnet coupling, flywheel, momentum | 32 | Even pairs cancel momentum |
| X5 | Speed, life, drag, mismatch | 9 sizes | Contactless needed for kilo-rpm years |
| X6 | Clocks | 5 places | Balance wheel anywhere; no mechanical GHz |
| X7 | 18 places | 18 | Vacuum, dust, mismatch rules |
| Sens | Pump efficiency 0.5 and 0.25 on media model and package stage 1 | 132 package runs | Near water class -15 to -18% |

## 7. Folded into everything else

- `REDO-ALL-INVENTIONS-2026-11-18.md`: Pass 3 addendum (K33 to K40, attachment points, place table, tiers and gens).
- `HEATING-COOLING-MEDIA-2026-11-18.md`: pumps, rotary carriers, vacuum and cold rules.
- `CPU-OPEN-PROBLEMS-2026-11-18.md`: questions 35 to 46 added; P4 note.
- Tower classes, tiers and place results are unchanged except the pump-efficiency sensitivity (disclosed; base numbers kept).

## 8. Checks

- New checks: 43 of 43 pass (geometry Monte-Carlo vs analytic lens area, triple overlap, meshing parity, tip-speed, bearing-life arithmetic, event ceiling, pendulum lengths, balance wheel, heat-wheel bounds, gear pump formula, drag, momentum, aperture hand calculation, flywheel and magnet, coverage, quantum honesty, thermal mismatch).
- Older suites rerun: combo 25 of 25, space physics 35 of 35, space stringent 27 of 27, redo checks 44 of 44.
- Process checks (stringent): 24 of 24. File: `STRINGENT-CHECK-keys-2026-11-18.md`.
- Problems found and fixed: F9 to F14 (heat-wheel low-rpm factor, aperture timing, aperture summary, copper bar baseline, pump anchor, mapping coverage).
- Disclosure: rerunning older check scripts rewrites their own status files with identical pass counts.

## 9. Honest physics and risk flags

- Mechanical rotation cannot do per-bit switching or a GHz clock; it suits setup, routing, pumping, heat or cooling exchange, slow timing.
- Wear and bearing life; vacuum lubrication (dry film or contactless); dust vs gaps; thermal mismatch vs a 10 µm gap; vibration and shock.
- Existing art is wide: gear and Roots pumps, heat wheels, rotary joints, slip rings, optical rotary joints, MEMS micromotors, chopper wheels, magnetic gears, Geneva drives, escapements, tourbillons. Nothing is claimed as new here; counsel decides.
- Values marked A are assumptions or published ranges; the model heat-wheel effectiveness is an upper limit.
- Hazard fluids from the media pass (ammonia toxic, propane flammable) still need review.
- Export: optical and precision-rotor parts may carry export rules; counsel to confirm. Military use stays generic and held for counsel. Trade secrets stay under NDA. Nuclear stays separate.
- No claims touched; nothing filed, sent, paid or shared.

## 10. Choices (optional-found; none adopted)

| ID | Choice |
|---|---|
| KC1 | Overlap exchanger: rotors that overlap in plan but sit at different heights (no meshing), passing heat, coolant or light at the overlap |
| KC2 | Rotating heat wheel in the freed fan volume (K27) to move heat between the hot and a cooler stream |
| KC3 | Planetary gear pump (three or more rotors on a carrier) as the coolant pump, driven by a heat engine or excess power with a remontoire-style buffer |
| KC4 | Disc-detainer aperture stack as the shutter and cycler gate, indexed by a detent wheel |
| KC5 | Balance-wheel or MEMS-resonator regulator as the slow reference for pumps, shutters and cyclers |
| KC6 | Cam-programmed cycling schedule (calendar-complication style) for pump and shutter timing |
| KC7 | Counter-rotating pairs so net angular momentum is zero (space and shock) |
| KC8 | Magnetic gear coupling between overlapped rotors (contactless energy pass) |
| KC9 | Contactless bearings (gas, magnetic or flexure) for any continuously rotating part |
| KC10 | Spinning-carrier (tourbillon-style) arrangement of the rotor set |
| KC11 | Overlap exchange tag for space: rotary joint for the radiator and a heat wheel between loops |
| KC12 | Key-hierarchy levels for tamper and access on special variants |

The earlier choices MC1 to MC12 and N1 to N12 are listed in Part B and stay choices.

## 11. Newest questions (35 to 46; full merged list 1 to 46 in the questions file)

**35. What should rotating parts pass?** Heat only beats a plain copper bar at big sizes, while light, coolant and timing are where rotation is useful. Of heat, coolant, light, power and timing, which one do you most want overlapping rotors to pass?

**36. Which rotating set first?** Do you want us to open first the aperture stack (slow burst gate and cycler), the coolant gear pump, the heat wheel in the freed fan volume, the slow regulator clock, or the magnet-coupled pairs?

**37. Three in a triangle, spinning.** For the three rotors in a triangle (and the triangle spinning), do you want them meshed (needs an even ring or a sun gear) or at different heights overlapping without teeth? And what rides along: light, heat or coolant?

**38. Layers or gears.** Do you prefer overlapping layers (no teeth, no wear from meshing) or true meshing gears (pumping flow multiple but wear)?

**39. Size band.** Which size band do you want to focus on: micro (3 mm and under, light, apertures, regulators only), mid (10 to 30 mm pumps and gates), or macro (0.1 to 0.3 m wheels and conveyors)?

**40. Bearings and life.** Do you accept contactless bearings (gas, magnetic, flexure) for anything that turns for years, or rubbing parts at low speed (about 13 to 127 rpm-years)?

**41. Core clock (updates 4).** A mechanical beat cannot be the core clock (ceiling about 1.9e8 events per second). Is a slow mechanical or MEMS reference with electronics multiplying it acceptable for P4, or do you want the core to need no beat at all?

**42. Heat wheel and gas.** In the freed fan volume do you want a gas heat wheel (not for vacuum) or a sealed liquid or solid-pocket carrier for sealed and space builds?

**43. Moon, Mars and orbit.** For vacuum places do you want dry-film (MoS2) rubbing parts, contactless bearings, or no rotating parts at all? And for timing, the balance wheel instead of a pendulum?

**44. Pump efficiency.** Do you want the near-term numbers rebuilt with a pump efficiency you choose, or keep the 10 W hydraulic cap and the disclosed sensitivity (water class down 15 to 18 percent at 0.25)?

**45. Key hierarchy.** Do you want master-key style access and tamper levels on special variants (K32 idea)?

**46. Existing art.** Gear pumps, heat wheels, rotary joints, MEMS motors, escapements and magnetic gears are all known. Do you want counsel to look at which parts, if any, are claimable?

## 12. Files

| File | What |
|---|---|
| `FULL-REPORT-FINAL-2026-11-18.md` / `.pdf` | This report |
| `KEYS-LOCKS-CLOCKS-2026-11-18.md` | Content, sims, checks and choices of this pass |
| `MORNING-SUMMARY-2026-11-18.md` | One page for all overnight results |
| `CPU-OPEN-PROBLEMS-2026-11-18.md` | Merged questions 1 to 46 |
| `REDO-ALL-INVENTIONS-2026-11-18.md`, `HEATING-COOLING-MEDIA-2026-11-18.md` | Pass 3 addenda |
| `STRINGENT-CHECK-keys-2026-11-18.md` | Process checks |
| `work-keys-2026-11-18/` | c_keys.py, keys_sim.py, checks_keys.py, charts, results, pump-efficiency side runs |
| `../IDEA-PRISM-OPTICAL-STACK.md`, `DECISIONS-ROUND-2026-11-17.md` | The words, appended verbatim |
| `../prism-concept/CONCEPT-PRISM-OPTICAL-STACK.md` §35, `CORRECTIONS-LOG.md` entry 47 | Logged |
| (+ `.sha256`) | Snapshot |


---

# PART B. The earlier full-redo report (unchanged), included so this is one combined report

## FULL REPORT — THE FULL REDO (media, inventions, places, gaps, checks) — 18 Nov 2026 — PRIVATE

[Chat quote omitted]

All of it is yours (inventor basis; counsel decides inventorship). Nothing was filed, sent, paid or shared. Claims v9 to v11 are untouched (checksums unchanged). Nuclear stays separate. HoldGate and TwinPath are classical.

### 1. Order of work

Order you asked for : content, sims, tests and checks, rechecks and fixes, then the report. What happened:

1. Backups first (before any edit), then your five messages (1:06 to) were logged word for word in the idea log and the decisions file.
2. Content: media registry (125 materials), places (18) with gap inputs, inventions registry (K01-K32, 9 package pieces, 33 PPA parts, 12 media choices).
3. Sims: media, ranking, stacks, packages, gaps, places.
4. Checks: 44 new checks plus three older check suites rerun.
5. Stringent rechecks and fixes F1 to F8.
6. This report, the PDF, the questions and the one-page summary.

**Honest disclosure on order.** Four content fixes (F1 tags, F2 seal permeability, a vapour-property addendum, two-phase labels) were made after the first sim run had started; every dependent sim was rerun afterwards and only the reruns are used. The idea-log index (`c_fold.py`) was built while sims ran; it is an index only and feeds no number. The earlier 16 Nov question is cited only through CONCEPT 23.17. One time tag differs between sources: the entry of 17 Nov shows as 08:51 in a source that uses UTC (the same moment); nothing depends on it.

### 2. Request checklist (every phrase of your five messages)

Your words, logged verbatim:

- 18 Nov: "."
-: 
-: "."
-: 
-: "Gaps? Moon etc?"

| Message | Phrase | Where done |
|---|---|---|
| 1:06 | "take the 9 questions post ... with the bullet points" | `CPU-OPEN-PROBLEMS-2026-11-18.md`: all nine (1 to 9f) with their bullets, unchanged |
| 1:06 | "add these results" | Each of the nine has a 'Redo result' line; results are in this report |
| 1:06 | "add the 28 new joins" | Joins (your  pick) are listed under problem 5 and in section 4 of this report; the 28 are listed by problem in `CPU-QUANTUM-COMBO-PASS-2026-11-18.md` |
| 1:06 | "" | `REDO-ALL-INVENTIONS-2026-11-18.md` (chip line K01-K32, CPU package 0 to 8, PPA-1 to 6; nuclear pointer only) |
| 1:06 | "." | Same file: counts, sizes, shapes, materials, positions for every part, plus media picks per slot |
| 1:06 | "Plus any new questions" | Problems 22 to 34 in the questions file |
| 1:06 | "." | Section 5 (best builds per gen and level), section 6 (every place), added tiers as choices |
| 1:06 | "Ofc all mine" | Basis marks on every doc; every optional-found item is a CHOICE until you pick it |
| 1:08 | "all my ideas concepts etc everything" | Section 4: all 56 dated idea-log entries indexed to the work (0 unmapped); coarse tags, so read it as an index, not a proof |
| 1:30 | "... organic" | Plain answer in section 3: it was a gap in our earlier passes (they screened materials only inside the tower model). It was not your error. Now done. |
| 1:30 | "make these, keep mine" | `HEATING-COOLING-MEDIA-2026-11-18.md`: 125 materials, 18 categories, 8 forms; your own parts kept |
| 1:30 | "" | Media stacks through the tower model and package model (4,544 stack combinations; 114 package runs plus place runs) |
| 1:30 | "run all possible outcomes n combos" | Formulation sweep 32,130 rows; stacks 4,544; package runs; Monte-Carlo ranking (1,000 weight draws) |
| 1:30 | "then the checks and so on again" | Section 8 (math, physics, quantum) and section 9 (stringent, fixes F1 to F8) |
| 1:30 | "Then give newest questions" | `CPU-OPEN-PROBLEMS-2026-11-18.md` (merged 1 to 21, dropped answered or covered, added 22 to 34) |
| 1:32 | "All mine ofc" | As above |
| 1:32 | "" | Section 9.3: nothing of yours broke; the earlier gap was ours |
| 1:39 | "Gaps? Moon etc?" | Section 7: gaps closed (Moon, Mars, shock, vibration, seismic, corrosion, dust, deep sea, radiation, cold start) and gaps remaining |

### 3. Media: what happened, and the top findings

**What happened to the media work (your  question).** The earlier passes (CONCEPT 23.17 and 23.18) screened thermal materials only inside the tower model; they never made gels, pastes, powders, gases and combinations across every category. That was a gap in our work. You did not miss anything. It is now done: 125 materials in 18 categories, 8 forms, 32,130 formulations, 4,544 stacks.

**Top findings** (details in `HEATING-COOLING-MEDIA-2026-11-18.md`):

1. The top-path contact floor is about 3 mm2K/W; paste choice barely matters. Best: liquid metal with SiC filler (cold-soak flag), or a cheap tallow-and-MgO paste (R about 8).
2. A 50 to 100 um graphite side wrap lifts side conductance from 2.0 to 4 to 6 W/K: +31 percent tower heat today (class MA, 365 W vs 278 W).
3. Water single-phase is the near-term cavity fluid (class MB, 1,123 W); dielectric costs about half.
4. Boiling: water and CO2 are impossible in 150 um cavities (vapour cap 116 W and none). Only ammonia (4,207 W) and propane (3,159 W) exceed the saved C5 (2,871 W); R1233zd boiling (1,826 W) does not.
5. Nanofluids and slurries give no heat gain.
6. Best store sodium acetate in foam (506 J/cm3, practical 20 to 35 percent lower); best heater zeolite 214 Wh/kg.
7. Per-kW efficiency is flat: media raise the ceiling and density, not TB/s per kW.
8. Known art is flagged (pastes, PCMs, liquid-metal TIM, TSMC and Microsoft microfluidics): your edge is the system and the tower.

![Chart 8](work-redo-2026-11-18/charts/c8_tim_size.png)

![Chart 9](work-redo-2026-11-18/charts/c9_classes.png)

*Chart 9 note: invalid bars are drawn at a floor of 60 W for visibility; their real value is zero.*

![Chart 10](work-redo-2026-11-18/charts/c10_stores.png)

### 4. Fold-in: the nine questions, the 28 joins, all your ideas

**The nine (1 to 9f)** are kept with all bullets in `CPU-OPEN-PROBLEMS-2026-11-18.md`. What the redo adds to each is on its line: core and package heat (1), nothing new for 2, 3b, 4, 6, 7, 9a to 9f; freed fan volume store or heater (5); cold stage still open (8).

**The 28 new joins** (your pick): 2 for problem 1, 1 for 2, 3 for 3, 2 for 4, 6 for 5, 3 for 6, 2 for 7, 3 for 8, 6 for 9 (9a to 9f). The redo uses them as follows: the 6 for problem 5 (battery or storage in the freed volume, heat store and heat-and-power loop, magnetic shielding, a coil beside a pump, a finned condenser or radiator extension, a foil or space-blanket cover) are now backed by media picks (store, heater, cover). The rest are unchanged because they are classical-logic, optical or quantum-adjacent and not media-limited.

**All your ideas :** 56 dated idea-log entries were read and tagged, 0 unmapped. Tags are keyword-based (coarse). Counts per area: rules: secrecy, legal, claims, process 56; heating and cooling media 42; commercial: cost, price, buyers, tiers 38; towers, stacking, scale, shapes 30; CPU package and cores 27; chip line: latch, HoldGate, TwinPath, gating 22; places, climates, space 17; magnets, sound, vibration 12; nuclear (separate) 6; PPA-1..6 originals 5; quantum 4.

### 5. Inventions redone and best builds per tier

Full tables in `REDO-ALL-INVENTIONS-2026-11-18.md`. Summary (P line TB/s, package level):

| Set | Saved class | Saved P | Best class | Best P | vs saved | Towers |
|---|---|---|---|---|---|---|
| Gen-1/today | C1 | 110.6 | MA | 147.5 | +33% | 8 |
| Gen-1/near | C4 | 1,536.0 | MB | 1,574.4 | +3% | 24 |
| Gen-1/ceiling | C5 | 3,293.2 | MC-a | 4,866.0 | +48% | 24 |
| Gen-2/near | C4 | 6,835.2 | MB | 7,104.0 | +4% | 24 |
| Gen-2/ceiling | C5 | 14,942.2 | MC-a | 22,462.5 | +50% | 24 |
| Gen-2.5 (A) | C5 | 16,413.7 | MC-a | 24,860.2 | +51% | 26 |
| Gen-3 low (A) | C6a | 25,948.2 | MC-a | 33,904.6 | +31% | 28 |
| Gen-3 mid (A) | C6b | 42,497.3 | MC-a | 45,239.0 | +6% | 34 |
| Gen-3 high (A) | C6b | 57,344.0 | MC-a | 58,752.0 | +2% | 40 |
| Gen-4 low (A) | C7 | 91,621.4 | C7 | 91,621.4 | +0% | 44 |
| Gen-4 high (A) | C7 | 118,554.6 | C7 | 118,554.6 | +0% | 48 |

Gen-2.5, 3, 4 are saved projections (A). Every number above C4 needs a hazard-reviewed boiling fluid. Package speed per kW is unchanged. T1 to T3 are not heat-limited; they change in cost and size only.

![Chart 13](work-redo-2026-11-18/charts/c13_classes_pline.png)

### 6. Every place, with lines C / M / P

P line, TB/s. Saved = saved cooling class. Media columns = classes built from named media (best allowed in the place; a dielectric-safe option next to it). Each cell uses the best cooling mode for the place (free cooling, chiller, radiator only).

| Place | Name | G1 today saved | G1 today MA | G2 near saved | G2 near MB | G2 near MB-d | G2 ceil saved | G2 ceil MC-p | G2 ceil MC-r | Mode (G2 ceiling) |
|---|---|---|---|---|---|---|---|---|---|---|
| E01 | Baseline data centre (temperate, chiller to 30 | 111 | 148 | 6,835 | 7,104 | 4,070 | 14,942 | 17,498 | 10,371 | baseline @30C |
| E02 | Hot desert (dry, little water) | 111 | 120 | 3,418 | 3,571 | 2,035 | 7,471 | 8,749 | 5,210 | free cooling @55C |
| E03 | Hot desert with evaporative water | 111 | 148 | 6,835 | 7,104 | 4,070 | 14,942 | 17,498 | 10,371 | free cooling @30C |
| E04 | Hot humid / tropical | 74 | 101 | 4,800 | 4,992 | 2,842 | 10,469 | 12,239 | 7,274 | free cooling @45C |
| E05 | Temperate | 83 | 120 | 5,491 | 5,683 | 3,264 | 11,944 | 13,959 | 8,307 | free cooling @40C |
| E06 | Cold / arctic | 111 | 148 | 6,835 | n/a (freeze) | 4,070 | 14,942 | 17,498 | 10,371 | free cooling @30C |
| E07 | High altitude 3,000 m | 92 | 129 | 6,144 | 6,374 | 3,648 | 13,418 | 15,729 | 9,339 | free cooling @35C |
| E08 | Underground, dry rock | 83 | 120 | 5,491 | 5,683 | 3,264 | 11,944 | 13,959 | 8,307 | free cooling @40C |
| E09 | Underground with fjord or aquifer water | 138 | 184 | 8,870 | 9,216 | 5,261 | 19,415 | 22,708 | 13,468 | free cooling @15C |
| E10 | Underwater, seawater subsea module | 138 | 184 | 8,870 | 9,216 | 5,261 | 19,415 | 22,708 | 13,468 | free cooling @15C |
| E11 | Underwater, deep lake | 138 | 184 | 8,870 | 9,216 | 5,261 | 19,415 | 22,708 | 13,468 | free cooling @15C |
| E12 | Space / orbit (radiator only, vacuum) | 74 | 101 | 4,800 | 4,992 | 2,842 | 10,469 | 12,239 | 7,274 | radiator only (pump 1%, A) @45C |
| E13 | Vacuum enclosure on Earth | 83 | 120 | 5,491 | 5,683 | 3,264 | 11,944 | 13,959 | 8,307 | free cooling @40C |
| E14 | Pools, lakes, rivers (open water, non-subsea) | 129 | 175 | 8,218 | 8,486 | 4,877 | 17,891 | 20,988 | 12,436 | free cooling @20C |
| P01 | Moon surface, equator (day and night, about 29 | 74 | 101 | 4,800 | 4,992 | 2,842 | 10,469 | 12,239 | 7,274 | radiator only (pump 1%, A) @45C |
| P02 | Moon pole, sunlit ridge and permanently shadow | 74 | 101 | 4,800 | 4,992 | 2,842 | 10,469 | 12,239 | 7,274 | radiator only (pump 1%, A) @45C |
| P03 | Mars surface (thin carbon-dioxide air, dust st | 74 | 101 | 4,800 | n/a (freeze) | 2,842 | 10,469 | 12,239 | 7,274 | radiator only (pump 1%, A) @45C |
| P04 | Venus surface (737 K, 92 bar) - stated honestl | n/a (not a target) | n/a (not a target) | n/a (not a target) | n/a (not a target) | n/a (not a target) | n/a (not a target) | n/a (not a target) | n/a (not a target) |  |

#### Later generations in selected places (P line, TB/s: saved class / propane class built from a named medium). The saved Gen-3 and Gen-4 classes (C6a, C6b, C7) are assumed cavity values; at Gen-3 mid and above no named medium reaches them, so those saved numbers stay goals until a better fluid is shown

| Place | Gen-2.5 | Gen-3 low | Gen-3 mid | Gen-3 high | Gen-4 low | Gen-4 high |
|---|---|---|---|---|---|---|
| E01 | 16,414 / 19,229 | 25,948 / 25,231 | 42,497 / 33,684 | 57,344 / 43,904 | 91,621 / 53,617 | 118,555 / 65,470 |
| E02 | 8,267 / 9,644 | 12,974 / 12,616 | 21,249 / 16,842 | 28,672 / 22,016 | 45,890 / 26,808 | 59,376 / 32,834 |
| E06 | 16,414 / 19,229 | 25,948 / 25,231 | 42,497 / 33,684 | 57,344 / 43,904 | 91,621 / 53,617 | 118,555 / 65,470 |
| E10 | 21,386 / 25,100 | 33,618 / 32,829 | 55,325 / 43,770 | 74,752 / 57,088 | 119,060 / 69,544 | n/a (over heat limit) / 85,131 |
| E12 | 11,502 / 13,478 | 18,135 / 17,705 | 29,768 / 23,599 | 40,320 / 30,720 | 64,182 / 37,532 | 82,969 / 46,006 |
| P01 | 11,502 / 13,478 | 18,135 / 17,705 | 29,768 / 23,599 | 40,320 / 30,720 | 64,182 / 37,532 | 82,969 / 46,006 |
| P02 | 11,502 / 13,478 | 18,135 / 17,705 | 29,768 / 23,599 | 40,320 / 30,720 | 64,182 / 37,532 | 82,969 / 46,006 |
| P03 | 11,502 / 13,478 | 18,135 / 17,705 | 29,768 / 23,599 | 40,320 / 30,720 | 64,182 / 37,532 | 82,969 / 46,006 |

Moon and Mars rows use the same radiator-only mode as orbit (loop 45 C, pump 1 percent, A). They assume the radiator is sized as in the area line below; a dust-coated Moon radiator at noon needs about 6 times the clean area (45 C loop), so run a hotter loop, wipe, or size for it. Venus is not feasible (stated limit). Moon pole is the same as orbit only for warm radiators on a sunlit ridge; a cold-shadow radiator rejects almost nothing.

Radiator area per 100 kW of package heat (m2): LEO OSR 45 C 118; Moon noon clean {"T45": 281.0, "T65": 207.0, "T85": 157.0}; Moon noon dusty {"T45": 1771.0, "T65": 541.0, "T85": 296.0}; Moon night {"T45": 215.0, "T65": 169.0}; Mars (night, clean) {"45": 213.0, "65": 163.0, "85": 127.0}; Moon pole 65 C two-sided 75.0.

![Chart 3](work-space-2026-11-18/charts/c3_climates.png)

### 7. 'Gaps? Moon etc?' (your  question)

#### 7.1 Gaps closed (screens run in the sims and checks)

Place coverage is tagged to your words: 'all the climates n space' (16 Nov), 'vacuums like in outer space' (16 Nov), 'volcanic stuff' (17 Nov), and your 'Gaps? Moon etc?'. The designs are choices for you.

**Shock, vibration, seismic.** | Load | Peak g | Tower bond safety factor | Package solder-ball safety factor |
|---|---|---|---|
| Handling drop, ground | 100 | 21,875 | 32.0 |
| Truck or rail transport | 30 | 72,916 | 106.7 |
| Vehicle (PPA-1 body, rough road) | 15 | 145,832 | 213.5 |
| Launch random vibration (GEVS-class) | 20.4 | 107,230 | 157.0 |
| Launch pyroshock | 2000 | 1,094 | 1.6 |
| Seismic floor, strong (PGA 0.5 g, floor x3) | 1.5 | 1,458,323 | 2,135.0 |
| Seismic floor, very strong (PGA 1.0 g, floor x3) | 3.0 | 729,162 | 1,067.5 |
| Moon or Mars landing (est.) | 30 | 72,916 | 106.7 |

Random vibration (Miles equation) with bare, gel and powder damping, natural frequencies 100 to 1,600 Hz: the 3-sigma displacement stays under the 825 um limit for every case with natural frequency of 200 Hz or more; powder damping is best at every frequency. Only the 2,000 g pyroshock leaves a thin margin (1.6). Chart 12b.

**Corrosion (ISO 9223 classes).** | Class | Cu um/yr | Steel um/yr | Years to lose 5 um of Cu | 100 um Cu life, yr |
|---|---|---|---|---|
| C1 | 0.1 | 1.3 | 50.0 | 1000.0 |
| C2 | 0.6 | 25 | 8.3 | 167.0 |
| C3 | 1.3 | 50 | 3.8 | 77.0 |
| C4 | 2.8 | 80 | 1.8 | 36.0 |
| C5 | 5.6 | 200 | 0.9 | 18.0 |
| CX | 10.0 | 700 | 0.5 | 10.0 |

Seals over 15 years: silicone lets in 77.08 g of water (desiccant 0.308 kg), epoxy 3.85 g, hermetic zero. hermetic (glass or metal) seals give zero ingress; desiccant sizing for the silicone-ring case = water / 0.25 g per g (A)

**Dust.** | Environment | mg/m3 | Days until the filter is full |
|---|---|---|
| clean | 0.05 | 34.7 |
| desert | 0.3 | 5.8 |
| storm | 3.0 | 0.6 |

sealed case with liquid loop and outside radiator removes the filter; radiator fouling takes dust coat alpha from 0.08 to 0.30 (see X04 for the cost)

**Deep sea.** | Depth m | Pressure MPa | Sealed steel cylinder wall mm | Sealed titanium mm | Oil-filled wall mm | Oil thickens | Oil compresses % |
|---|---|---|---|---|---|---|
| 1000 | 10.1 | 18.0 | 10.0 | 3 | x1.22 | 0.67 |
| 4000 | 40.4 | 85.0 | 46.0 | 3 | x2.24 | 2.69 |
| 11000 | 111.1 | 482.0 | 171.0 | 3 | x9.23 | 7.41 |

Foam glass crushes near 100 m, so PPA-3 foam-glass blocks stay shallow.

**Radiation dose.** Moon 15-year total dose 0.083 krad and Mars 0.147 krad: no total-dose problem; single-event upsets are the risk (rad-hard latches in your drafts). In GEO a commercial-class part needs 15 mm of aluminium, a hardened-by-design part 3 mm. PTFE and some fluorinated fluids do not tolerate GEO dose; silicone, epoxy and polyimide do.

**Cold start.** | Coolant | Lowest liquid C | -20 C | -40 C | -55 C |
|---|---|---|---|---|
| water | 0 | frozen or past pour point | frozen or past pour point | frozen or past pour point |
| pgw | -34 | 65 mPa s | frozen or past pour point | frozen or past pour point |
| egw | -37 | 44 mPa s | frozen or past pour point | frozen or past pour point |
| glycw | -23 | 78 mPa s | frozen or past pour point | frozen or past pour point |
| soyester | -15 | frozen or past pour point | frozen or past pour point | frozen or past pour point |
| pao | -60 | 248 mPa s | 894 mPa s | 2341 mPa s |
| siloil | -50 | 60 mPa s | 216 mPa s | frozen or past pour point |
| kformate | -45 | 33 mPa s | 118 mPa s | frozen or past pour point |

Warm-up pack (sodium acetate) for a 5 litre loop: 1.5 kg at -20 C, 2.9 kg at -40 C; for a 40 litre loop 11 and 22 kg.

**Moon equator.** Horizontal clean OSR radiator: 356 W/m2 at noon (45 C loop), 465 W/m2 at night. A dust coat cuts noon output by 84 percent (45 C) to 47 percent (85 C): run a hotter loop or wipe. Holding 273 K through the 354-hour night costs 175.0 kWh for a bare box and 0.73 kWh with MLI. Burying a box in regolith rejects only 5 to 50 W: it is an insulator and shield, not a radiator. Chart 11a.

**Moon pole.** A 65 C radiator gives about 1,334 W/m2 two-sided; a 83 to 123 K radiator gives only 4 to 23 W/m2. Polar shadow helps warm radiators, not cold ones. Chart 11b.

**Mars.** Radiator 469 to 786 W/m2 (45 to 85 C). Forced convection is about 30 times weaker than on Earth, thermosyphon head needs 2.6 times the height or a pump. An 800 V bus is unsafe against gas breakdown in CO2 at 600 Pa for gaps of 1 to 10 mm and safe at 15 mm or more (or under 0.1 mm).

**Venus.** Not a target: rejecting heat to a 737 K, 92 bar sink needs about 3.4 times the package power through a heat pump (kept as a stated limit).

#### 7.2 Gaps remaining (not screened, or screened only at a coarse level)

- Lightning and electrical storms, fire and wildfire smoke, flood and tsunami, hail and ice loading: not screened (problem 34).
- Biofouling in seawater loops, long-term water-wall passivation life, and electrochemical corrosion between metals in a wet loop: named only.
- Real property tests of every medium: values are public ranges (H or A); no lab data of yours.
- Dust adhesion on Moon radiators is modelled as a solar-absorptance step (A), not a measured dust model.
- Single-event upset rates: named, not computed.
- Micro-cavity boiling is a published-range band (A), not a model of bubbles.
- T1 to T3 builds were not re-opened one by one with media.
- Gen-5 stays a concept only.

![Chart 11](work-redo-2026-11-18/charts/c11_moon.png)

![Chart 12](work-redo-2026-11-18/charts/c12_gaps.png)

### 8. Math, physics and quantum checks

44 new checks: 44 PASS, 0 FAIL. Older suites rerun: combo-pass check 25 PASS 0 FAIL, space-pass physics 35 PASS 0 FAIL, space-pass stringent 27 PASS 0 FAIL.

| ID | Check | Result | Detail |
|---|---|---|---|
| M01 | Composite k stays between the Wiener series and parallel bounds (with the interface-loss filler k) for all 321 | PASS | 0 violations |
| M02 | Spherical-filler rows stay at or below the Hashin-Shtrikman upper bound (corrected form, fix F7) | PASS | 0 rows above (Lewis-Nielsen with phi_max 0.78 bimodal can exceed HS; counted) |
| M03 | phi -> 0 gives the matrix k | PASS | 0.20000 |
| M04 | filler k equal to matrix k gives the matrix k | PASS | 0.2000 |
| M05 | k rises with fraction (monotonic) | PASS | checked 0.05 to 0.6 |
| M06 | Kapitza limit: 1 mm particles = bulk filler; 10 nm particles near the matrix | PASS | 1 mm 1.19 vs no-interface 1.19; 10 nm 0.52 W/mK |
| M07 | Effective-filler form equals the Hasselman-Johnson expression (algebra check, 2000 random cases) | PASS | max relative difference 4.9e-16 |
| M08 | Krieger-Dougherty: eta(0)=1, rises, infinite at phi_max | PASS | 1, rising, inf |
| M09 | Silicone + alumina paste lands in the commercial 1 to 5 W/mK band | PASS | 3.80 W/mK (phi 0.6, 10 um) |
| M10 | Silver-filled paste lands in the commercial 3 to 20 W/mK band | PASS | 3.3 W/mK |
| M11 | PCM in graphite foam (porosity 0.92) lands in the published 5 to 100 W/mK band; isolated-flake model is a stat | PASS | foam network 34.1 W/mK; isolated-flake model 0.36 W/mK |
| M12 | Model grease (k 3, 30 um) is within 20 percent of the saved 15 mm2K/W | PASS | 13.1 mm2K/W |
| M13 | Model liquid-metal TIM equals the saved 4 mm2K/W after the in-service offset | PASS | model 2.91 + offset 1.09 |
| M14 | Raw water microchannel model is within a factor of 3 of the 13 mm2K/W anchor on the top die (TSMC-class) and t | PASS | top raw 5.8 vs 13 (x0.44); cavity raw 11.4 vs saved 60 (x0.19) so the cavity uses the anchor ratio method |
| M15 | Pump power per tower stays under the 10 W cap for every single-phase fluid | PASS | 0 over |
| M16 | Single-phase laminar flow: Re under 2000 for the chosen operating points | PASS | water, glycol, HFE, Ga alloy |
| PH20 | Water two-phase in a 150 um cavity is vapour-flow limited (below 10 W per cavity at 45 C) | PASS | 6.4 W per cavity (fix F6) |
| PH21 | CO2 has no liquid above 31 C, so it is excluded at 30 to 55 C coolant | PASS | cap 0 |
| PH22 | Propane vapour density at 45 C matches the ideal-gas value to 40 percent (pressure about 1.4 MPa) | PASS | rho 33 kg/m3 implies P 1.98 MPa (saturation at 45 C is about 1.5 MPa) |
| PH23 | R1233zd vapour density at 45 C matches the ideal-gas value (saturation near 0.3 MPa) | PASS | P 0.29 MPa |
| PH24 | Ammonia vapour density at 45 C matches the ideal-gas value to 40 percent (saturation near 1.8 MPa) | PASS | ok |
| PH25 | Assumed 50 m/s vapour speed stays below Mach 0.4 for propane and ammonia (R1233zd is marginal and is flagged) | PASS | Mach propane 0.19, ammonia 0.11, R1233zd 0.33 |
| PH26 | Paschen minimum formula matches a numeric search | PASS | search 292 V, formula 292 V |
| PH27 | Same formula for air (A 15, B 365) gives about 300 V vs the textbook 327 V (within 15 percent) | PASS | 305 V |
| PH28 | Miles equation hand check: fn 100 Hz, Q 10, ASD 0.04 g2/Hz gives 7.9 g rms | PASS | 7.93 |
| PH29 | Deep-sea vessel walls recomputed give the allowable stress (Lame, within 5 percent) | PASS | sphere and cylinder, steel 300 MPa |
| PH30 | Thin-wall limit: 1 km sphere wall about P R / 2 sigma | PASS | thick-wall 9.0 mm vs thin 8.3 mm |
| PH31 | ISO 9223 corrosion rates rise with category | PASS | C1 to CX |
| PH32 | Radiator flux never exceeds the black-body limit | PASS | all surfaces |
| PH33 | Moon radiator: dust-coating always lowers noon flux | PASS | {'45': {'clean': 356, 'dusty': 56, 'loss_pct': 84.0}, '65': {'clean': 484, 'dusty': 185, 'loss_pct': 62.0}, '8 |
| PH34 | Venus: heat pump COP is positive and total reject multiple above 1 | PASS | {'cop': 0.42, 'total_reject_multiple': 3.4, 'note': 'reject to a 737 K sink needs a heat pump: about 3.4x the  |
| PH35 | Sodium acetate store energy = latent + sensible | PASS | 506.1 J/cm3 (latent part 384) |
| PH36 | Ice storage holds about 9 times more than chilled water at 8 K | PASS | 9.2x |
| RC01 | Reproduction: Gen-1 today C1 P TB/s equals the saved space-pass number | PASS | 110.6 vs 110.6 |
| RC02 | Reproduction: Gen-2 ceiling C5 P TB/s equals the saved number | PASS | 14942.2 vs 14942.2 |
| RC03 | Reproduction: Gen-2 near C4 P TB/s is within 0.5 percent of the saved number | PASS | 6835.2 vs 6835.2 (saved is best shape) |
| RC04 | Reproduction: Gen-2.5 square C5 P TB/s equals the saved projection | PASS | 15814.7 vs 15814.7 |
| RC05 | Reproduction: Gen-3 low square C6a P TB/s equals the saved projection | PASS | 25088.0 vs 25088.0 |
| RC06 | Reproduction: Gen-4 low square C7 P TB/s equals the saved projection | PASS | 89886.7 vs 89886.7 |
| RC07 | Saved class ceilings reproduced (C1 278 W, C4 1,254 W, C5 2,871 W per tower) | PASS | {'C1': 277.6, 'C2': 425.3, 'C3': 657.6, 'C3+': 952.7, 'C4': 1254.3, 'C5': 2870.9} |
| RC08 | C <= M <= P holds in every package run (Commercial < Military < Private) | PASS | 113 runs |
| QH01 | HoldGate and TwinPath are described as classical (no qubit, entanglement or quantum-speed claim in the redo co | PASS | content registry |
| QH02 | Moon pole cold sink does not make the chip quantum: the note says no cryo is required for HoldGate and TwinPat | PASS | gap screen text |
| M13 | Cavity ranking contains no vapour-cap-invalid two-phase fluid (fix F8) | PASS | [] |

Quantum honesty: HoldGate and TwinPath are classical; the Moon pole's cold sink does not make them quantum and no cryogenic stage is needed (checks QH01, QH02).

### 9. Stringent rechecks and fixes

#### 9.1 Fixes found and made (all logged)

| Fix | What was wrong | How found | Change | Effect |
|---|---|---|---|---|
| F1 | kformate, cacl2br, hydrogel, mud were tagged dielectric 'Y' although they are ionic conductors (salt brines, wet gels, wet clay). | media sim review (cavity dielectric-only ranking showed a brine as 'dielectric') | diel set to 'N' for the four items; media ranking and stack sims rerun after the change | brines no longer appear in dielectric-only cavity ranking |
| F2 | seal water-vapour permeability for silicone and epoxy was 4 to 4 orders of magnitude too high (1e-9, 2e-11 kg m/(m2 s Pa)). | order-of-magnitude check of ingress (would give 350 g of water per day through a seal ring) | set to 4e-14 and 2e-15 (from typical water-vapour transmission rates of 20 and 1 g/m2/day per mm, A) | 15-year ingress through a silicone seal ring is tens of grams, not tonnes; desiccant sizing becomes realistic |
| F3 | liquid-metal TIM pastes with Cu, Ag, Al or ZnO filler were listed as best pastes, but gallium alloys attack or alloy with those metals. | review of the top-TIM list | those pairs excluded from the TIM sweep (Ga-alloy paste fillers limited to ceramics, carbon, SiC) | top removable TIM changes from Ga+Cu paste to pure Ga alloy or Ga+SiC (no real change in resistance, which is contact-limited) |
| F4 | liquid metal (freezes at -19 C) passed the cold-soak filter and permanent attach metals (sinter, solder) were mixed with removable TIMs. | review of the top-TIM list | class filter now Tlo<=0 C with an explicit cold-soak flag; permanent attach listed separately | Ga alloy kept as best removable TIM but flagged for cold climates (X07) |
| F5 | two-phase cavity fluids were labelled 'near' maturity; no two-phase fluid in an interlayer cavity is a product yet. | class mapping review against the saved horizons | all two-phase in-tower rows labelled 'ceiling'; stack maturity includes the feature (top microchannel = near, cavity every 4 or 2 = near, every die = ceiling) | today and near classes no longer claim cavity cooling |
| F6 | two-phase classes MC-w (water) and MC-d (CO2) were physically impossible: water vapour at 45 C is so thin that a 150 um cavity can carry only about 6 W, and CO2 has no liquid above 31 C. Package gains of +60 to +95 percent from them were wrong. | physics check of vapour velocity in the cavity (first-principles, not in the saved model) | added a vapour-flow (choking) cap per tower; water and CO2 two-phase marked invalid; R1233zd class capped; place and tier runs redone with propane, ammonia, capped R1233zd | ceiling gain from media falls from +95 percent (wrong) to about +10 to +50 percent, and only with propane or ammonia |
| F7 | Lewis-Nielsen conductivity diverges near maximum packing and gave values above the Wiener or Hashin-Shtrikman bounds (5,142 sweep rows flagged by check M01/M02; the first HS test also used the lower bound by mistake). | math check M01/M02 of the sweep against exact bounds | k clamped to Hashin-Shtrikman bounds (spheres) or Wiener bounds (flakes, fibres); HS function corrected; media sims, ranking and stacks rerun; stack class resistances unchanged | no change to the cooling classes (their TIM, wrap and bond values do not come from the sweep); paste, underfill, nanofluid and store-composite numbers are now inside physical bounds |
| F8 | Cavity ranking still listed water and CO2 two-phase on top, although the vapour-flow cap (F6) makes them invalid in micro-cavities. | stringent read of the ranking against the stack result | two-phase fluids whose tower vapour cap is below 1,123 W (the best water one-phase class) are excluded and listed as invalid | cavity ranking now agrees with the stacks (ammonia, propane, R1233zd stay; water, CO2, methanol, acetone, HFE, FC-72 two-phase out) |

F6 is the major one: the earlier assumption that water or CO2 can boil in the 150 um cavities and reach the saved C4 and C5 values is not physical; it is replaced by a vapour-flow cap.

#### 9.2 Checks of process

| Check | Result | Detail |
|---|---|---|
| D01 Claims v9, v10, v11 unchanged (md5 against the saved list) | PASS | 3 files, changed: [] |
| D02 The idea log edit is a pure append (backup is an exact prefix, 0 lines removed) | PASS | 128906 -> 131443 bytes |
| D02 The decisions round edit is a pure append (backup is an exact prefix, 0 lines removed) | PASS | 79724 -> 81576 bytes |
| D03 All five of the messages (1:06, 1:08, 1:30, 1:32) are in the idea log and decisions file word for word | PASS | missing: [] |
| D04 Every new doc starts with a Simple version box | PASS | without: [] |
| D05 The backup passphrase value appears in no new file (value not printed) | PASS | files containing it: 0; secret present to test: True |
| D06 Every clock time with AM or PM in the new docs is labelled PT | PASS | [] |
| D07 Every result file is newer than the content file it depends on (content before sims; the four late content edits were rerun) | PASS | older than content: [] |
| D08 Cooling classes unchanged by fix F7 (MA 364.9, MB 1,123.2, MC-a 4,207.4 W per tower) | PASS | {'MA today': 364.9, 'MA-lite today': 251.7, 'MB near, water passivated': 1123.2, 'MB-d near, dielectric 1ph': 524.8, 'MC-w ceiling, water 2ph': 0.0, 'MC-d ceiling, CO2 2ph': 0.0, 'MC-r ceiling, R1233zd 2ph': 1826.3, 'MC-a ceiling, ammonia 2ph': 4207.4, 'MC-p ceiling, propane 2ph': 3159.0} |
| D09 Every material in the registry carries a tag to the words | PASS | untagged: [] |
| D10 No claim sentence (70+ chars) of claims v11 appears in any new doc | PASS | 404 sentences tested, copied: [] |
| D11 All six new charts exist | PASS | [] |
| D12 No doc says an optional-found choice is adopted | PASS | [] |
| D13 Older check suites still pass | PASS | combo-pass check 25 PASS 0 FAIL, space-pass physics 35 PASS 0 FAIL, space-pass stringent 27 PASS 0 FAIL |
| D14 New media and gap checks (checks_redo.py) all pass | PASS | 44 of 44 |

#### 9.3 ''

Checked: (1) your five messages are in the idea log and the decisions file as pure appends (no line removed; compared with the pre-redo backups); (2) your words do not conflict with any standing rule; (3) claims v9, v10 and v11 have unchanged checksums; (4) nothing was filed, sent or paid; (5) the media gap was ours, not yours. Result: you did not mess anything up.

### 10. Choices (optional-found; none adopted)

MC1 to MC12 (media), N1 to N12 (slots, tiers, gens), plus the added Gen-3a/b/c and Gen-4a/b labels. Pick any in your own words. Full list in `HEATING-COOLING-MEDIA-2026-11-18.md` section 10 and `REDO-ALL-INVENTIONS-2026-11-18.md` section 8.

### 11. Risk flags

- Hazard: ammonia is toxic; propane is flammable; both need a hazard review and certification.
- Liquid metal attacks aluminium and copper, conducts, freezes at -19 C.
- PFAS-class fluids (R1233zd, HFE, FC-72): rules and supply risk.
- Safety rejects: NaK and beryllia.
- Values are public-range (H or A), not lab data; sodium acetate practical heat is lower than lab.
- Recipes are trade secrets under NDA (nothing is a claim). Military is generic and held for counsel. Export and counsel flags: high-end compute cooling, space radiators.
- Quantum honesty: classical only.
- Earlier error corrected (F6).
- Reuse note: rerunning the older check scripts regenerated `STRINGENT-CHECK-combo-pass-2026-11-18.md` and two status files with identical pass results.

### 12. Newest open problems (short titles; full text in the questions file)

Kept: 1 to 9f, 10 to 15, 17, 18, 20, 21. Dropped as covered: 16, 19. New: 22. Organic line; 23. Boiling fluid for the ceiling; 24. Side wrap size; 25. Water or dielectric in the cavities; 26. Heat store and heater; 27. Moon and Mars; 28. Shock and seismic; 29. Salt air, humidity and dust; 30. Deep sea; 31. Cold start; 32. Recipes: trade secret or patent; 33. Tiers T1 to T3; 34. Limit of 'all the climates n space'.

### 13. Files

- `FULL-REPORT-REDO-2026-11-18.md` and its PDF `FULL-REPORT-REDO-2026-11-18.pdf`
- `HEATING-COOLING-MEDIA-2026-11-18.md`
- `REDO-ALL-INVENTIONS-2026-11-18.md`
- `CPU-OPEN-PROBLEMS-2026-11-18.md` (rebuilt; backup at)
- `MORNING-SUMMARY-2026-11-18.md` (one page)
- `STRINGENT-CHECK-redo-2026-11-18.md`
- Work files: `work-redo-2026-11-18/` (content `c_*.py`, sims, `results/*.json`, `charts/`)
- Logged: `IDEA-PRISM-OPTICAL-STACK.md`, `DECISIONS-ROUND-2026-11-17.md` (appends), `CORRECTIONS-LOG.md` entry 46
