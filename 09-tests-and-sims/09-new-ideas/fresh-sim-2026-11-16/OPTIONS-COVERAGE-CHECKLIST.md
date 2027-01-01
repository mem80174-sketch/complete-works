# Options coverage checklist (PRIVATE)

CONFIDENTIAL. Written 16 Nov 2026, on the box only. Nothing was filed, sent or uploaded. project asked at 9:32 PM: "."

*In plain words: this lists every material and option class we could think of, at each level of the build. Each one is marked **Tested** (in an earlier pass), **Tested now** (this pass) or **Not tested**, with the reason. Quick screens were run on any untested class that could plausibly gain at least 1 % or broaden the claims. Results are in FRESH-SIM-REPORT.md §16–§17. **Shapes (every component) and the Gen-3/Gen-4 concept are being handled in a separate parallel job** (`parallel-shapes-gen3/`). They are listed here so the list is complete.*

**Why ceramics were missed.** The earlier passes built the base list from the three bases the industry ships or has announced for AI packages:
- CoWoS-style bridges on an organic substrate (B0opt)
- one big silicon interposer (B1)
- a glass core (B2)

Ceramic appeared only once, as an unrelated "bone/hydroxyapatite" row in a materials table. The thermal side *was* broad: diamond, Cu/vapour-chamber spreaders, liquid-metal TIM, microchannels and interlayer cavities were all in the tower model. **The gap was at the base/interposer level.** Nobody listed every substrate family before picking three. This checklist is meant to stop that. Re-run it at the start of every new pass.

Legend: **T** = tested earlier (file named). **T-now** = tested in this pass. **NT** = not tested (reason given). **QS** = quick screen run now. **PAR** = in the parallel shapes/Gen-3 job (finished 10:55 PM; results in `parallel-shapes-gen3/SHAPES-AND-GEN3-REPORT.md`; tower shape merged into the fixed-seed models, see report §22).

## 1. Package level (dies, towers, attach)

| Class / option | Status | Where / result |
|---|---|---|
| Logic-die thinning (0.3–0.75 mm) | T | verification/thermal2.py (thin-die ΔR) |
| Hybrid bonding / micro-bumps / thermal pillars | T | combos.py S1; prism_materials L3 |
| Finer endpoint pitch (20 µm, 10 µm hybrid bond) | **T-now (QS)** | Gen-2 Best T4, same towers: 20 µm at 50 % I/O area carries every built tower (15,286 vs 14,754 TB/s, **+3.6 %**, C<M<P order holds, +0.1 kW). 10 µm adds nothing more. **Candidate for the tier rebuild** (§18) |
| Towers on top / around, intercept die, aerogel insulator | T | ceiling-v4; prism_materials |
| Interlayer cavities / pin-fins (IBM-style) | T | L5; C3–C5 |
| Microchannels in the top die / lidless top | T | L4; S4–S6; C4/C5 |
| Liquid-metal TIM (Ga alloy) | T + QS | L1 earlier. Now: Cu lid + LM TIM is −0.6 °C vs indium. Bare die + LM TIM is −11 °C (the lidless C4/C5 path already in the model) |
| Indium / solder TIM | T-now | Reference case in spreader_sim |
| Polymer TIM / grease | T-now | Worst practical case (+15 °C vs indium) |
| Phase-change buffers (PCM) | T | prism_materials `pcm` |
| Radiation to space per tower | T | prism_materials |
| Tower / die footprint and outline shapes (square, rectangle, hex, round, triangle, hollow) | **T (PAR, merged)** | Parallel job: 4:1 rectangle +8–18 % Gen-1, +1–4 % Gen-2; hollow 4:1 coolant core +6.6 % Gen-2 near, +2.7 % ceiling (needs invention). Gain is side-wall cooling, not lane edge. Merged into the fixed-seed ceiling model (report §22) |
| Wafer-scale integration (Cerebras-style) | NT | Different product class. Towers could sit on one, but the yield/cost model would be new. Claim breadth only |
| 3-D logic-on-logic / backside power | NT | Not the method; changes GPU watts only |

## 2. Base / interposer / substrate

| Class | Status | Result |
|---|---|---|
| Organic/ABF + Si bridges (CoWoS-L, EMIB) | T | B0opt |
| Large silicon interposer (stitched) | T | B1 |
| Glass core + glass waveguides | T | B2 (preferred) |
| **AlN ceramic core** (thin-film RDL, co-fired channels) | **T-now** | §16. −34 % package TB/s at Gen-2 Best with today's sheet sizes. About equal to glass (−0.5 %) if AlN panels reach glass-panel size. +63 % cost per TB/s (A) |
| **LTCC core** | **T-now** | §16. −40 % at Gen-2 Best. Its 100 µm lines and 100 mm sheets cannot carry the endpoint layer. Good for rugged/RF modules |
| **HTCC (alumina/AlN co-fired, W/Mo metal)** | T-now (by proxy) | Same wiring limits as LTCC. Main use: hermetic laser/latch modules for rugged builds |
| BeO and BeO alternatives | T-now (spreader) | BeO (k 260) ≈ SiC, but its dust is toxic, so reference only. AlN, SiC and Si3N4 are the alternatives |
| Si3N4 | T-now | Spreader and fatigue. Best die-to-base fatigue life of the ceramics (CTE 3.0) |
| SiC (poly) | T-now | Spreader: −0.8 °C vs Cu + indium. Base-model gain is inside the noise |
| CVD diamond / diamond-on-Cu / Cu-diamond | T (S3) + T-now | −5.7 °C at a hot spot vs Cu + indium. +5.8 % package TB/s, but **−9 % rack TB/s per kW** |
| Metal-core (IMS) substrate | NT (reasoned) | Cannot carry µm-scale wiring or optical paths. Board/laser use only |
| Composites: AlSiC, Cu-Mo, Cu-W | T-now (AlSiC) | AlSiC with polymer TIM is +20 °C worse than Cu + indium. Cu-Mo/Cu-W are the same class (not run) |
| Glass-ceramic / photo-structurable glass | NT | Sits between glass and LTCC. Claim wording only ("glass, glass-ceramic or ceramic core") |
| Polymer interposer (CoWoS-R) | T (organic class) | B0opt family |
| Panel-level vs wafer-level processing | NT | Cost driver only; already inside the glass cost multiplier |
| Hybrid: AlN core + laminated glass optical layer | **T-now (claim)** | The model treats it as glass optics + glass thermal → same TB/s as glass. Broadens claims |
| Hybrid: glass core + AlN/SiC/diamond inserts under hot spots | **T-now** | B2_spread runs (§16) |
| Base cell / wiring layout shapes (square vs hex/honeycomb cells, hex bump lattice) | **PAR** | Parallel job |

## 3. Heat spreaders
Peak °C at a 3 W/mm² hot spot (A); cold plate h = 30,000 W/m²K; Cu lid + indium = 60.2 °C.

| Option | Status | Peak °C |
|---|---|---|
| Cu lid + indium (reference) | T-now | 60.2 |
| Cu lid + polymer TIM | T-now | 75.4 |
| AlN 1.0 mm, direct solder (k 170 / 230) | T-now | 62.6 / 60.4 |
| AlN 0.5 mm insert | T-now | 60.3 |
| SiC 1.0 mm | T-now | 59.4 |
| Si3N4 / alumina / LTCC with vias / plain LTCC / glass | T-now | 70.3 / 102.4 / 102.4 / 374.5 / 994 (glass and LTCC are not heat paths) |
| BeO (reference) | T-now | 59.7 |
| AlSiC 1.5 mm | T-now | 80.5 |
| Cu-diamond 1.0 mm | T-now | 56.3 |
| CVD diamond 0.5 mm | T + T-now | 54.5 |
| Vapour chamber 1.5 mm + indium | T (S2 Cu/VC base) + QS | 63.3 (no gain for a 1 mm hot spot) |
| Pyrolytic graphite 1 mm | QS | 160 (through-thickness k too low; side-wall foil use only, as in L2) |
| No lid: bare die + LM TIM / channels on the die back | T (C4/C5) + QS | 48.9 / 48.1. **Biggest lever, already in the model** |
| Spreader shapes (tapered, honeycomb, etc.) | **PAR** | Parallel job |

## 4. Thermal interfaces
Polymer TIM, grease, indium, AuSn/solder, liquid metal, direct bond (no TIM) and graphite pads are all **T or T-now** (table above). Sintered silver is NT: it sits between solder and indium, so no new result is expected.

## 5. Coolants and cooling methods

| Option | Status | Note |
|---|---|---|
| Water / PG25 cold plate | T | C1–C3; vent sim |
| Microfluidic, in-lid / in-die | T | C4/C5 |
| Two-phase (pumped refrigerant, in-cavity boiling) | T | C5 assumption |
| Jet impingement (h ≈ 100k) | T-now (QS) | Every peak drops ~24 K; ranking unchanged |
| Single-phase immersion (dielectric) | NT (listed as "Known" in CEILING-v4) | Lower h than cold plates at >1 W/mm². Claim breadth only |
| Two-phase immersion (HFO/fluoroketone) | NT | PFAS phase-out and fluid supply risk. Claim breadth only |
| Liquid-metal coolant loops | NT | Niche. Claim breadth |
| **Thermoelectric (TEC) temperature hold for lasers/latches** | **NT → missed, add** | AlN is the standard TEC base. Fits the latch activity signal: pre-cool the laser before a burst. **New claim-breadth item** |
| Heat reuse | T | prism_heatreuse |
| Predictive vents/valves (project 8:49 PM) | T | §9 |
| Channel / pin-fin / fractal coolant-network shapes | **PAR** | Parallel job |
| Rear-door heat exchanger | NT | Room level, not the method |

## 6. Optical parts

| Option | Status | Note |
|---|---|---|
| InP lasers, comb shelf/tray, gating | T | All passes |
| Glass waveguides (ion exchange) | T | B2 |
| SiN / Si waveguides | T | B1; light tiles |
| Thin-film lithium niobate | T | verification/REPORT.md |
| VCSEL 850 nm | T | PEAK-CEILING-STUDY (niche; Si is opaque) |
| Prisms, colour per layer, bounce/flip, shaft-to-edge | T | Concept sims |
| **Polymer waveguides** | **NT → missed** | Could route light on an opaque ceramic base, removing its need for Si bridges. Loss ~0.05–0.1 dB/cm (A, not re-verified). Claim-breadth item |
| **microLED / incoherent wide-and-slow links** | **NT → missed (competitor workaround)** | Could carry tower traffic without a laser, side-stepping "laser gating" wording. HoldGate and TwinPath still apply. Claim text should say "any light source, coherent or incoherent" |
| Fibre attach / connectors | T | B2 attach 0.6 dB |
| Prism / light-path / shaft / pillar shapes | **PAR** | Parallel job |

## 7. Board level

| Option | Status | Note |
|---|---|---|
| 800 V → 12 V LLC, base IVR | T | base-v6 |
| Board laminate (Megtron-class, glass-core boards) | NT | Inside the 1 % I²R term; ≤1 % |
| **Ceramic inserts in the board under the GPU** | **NT → missed** | Industry already embeds ceramic in hot board areas (Zhongtai report). Matters for package-to-board fatigue with ceramic/glass bases (§16). Claim-breadth item |
| Column-grid (CCGA) attach for ceramic packages | T-now (reasoned) | Needed for ceramic packages on organic boards (§16) |
| Optical midplane | T | BASE-v6 |
| Board shape | **PAR** | Parallel job |

## 8. Tray level
Light shelf vs tray lasers vs tray + backup (T). CPU per tray (T). Tray vents (T). GaN vs SiC power stages: NT. GaN needs gallium (100 % imported); SiC is US-made (already in §8 gaps). Tray shape/airflow: **PAR**.

## 9. Rack level
1 MW / 227 kW racks, 800 VDC, CDU, gated vs package-only links, signal levels L1–L3: all T. Rack vents: T (avoid). Storage smoothing: T. Rack/airflow layout shapes: **PAR**.

## 10. Cooling case (vented enclosure)

| Material | Status | Result |
|---|---|---|
| Aluminium, steel, polymer | T-now | Wall heat leak is 0.036 % of a 126 kW package tray. **Material does not matter thermally** |
| Alumina, AlN, Si3N4, SiC/SiC CMC, silica-fibre heat-shield tile | T-now | Leak 0.02–0.04 %. Cost 10–1,000× aluminium. No EMI shielding unless metallised. **Ceramics do not help the case**, except for fire, very high temperature or space outgassing |
| Ceramic valve seats / flaps (alumina, SiC, zirconia) | T-now (reasoned) | Package valves cycle ~10⁷ times a year (A). Ceramic seats are the standard wear fix. Implementation option |
| Vent / grille / enclosure shapes (honeycomb etc.) | **PAR** | Parallel job |

## 11. Versions
Gen-1 and Gen-2 (T). Best / in-between / cheapest-fastest per tier, plus lower versions (cut-down, partial builds, latch-only retrofit): **T-now** (§18). **Gen-3 (~2031–35) and Gen-4: PAR, done — projection table copied into report §22, labelled as projection.**

## 13. Sound, frequency and vibration (project, 10:40 PM) — **T-now (QS)**, report §20

*Superseded / extended by `parallel-env-angles/ENV-VACUUM-SOUND-ANGLES-REPORT.md` (seeds in `parallel-env-angles/SEEDS.md`); merged into report §20/§21/§23/§24.*

| Class / option | Level | Status | Result (vs current design) |
|---|---|---|---|
| Piezo fast valves in the vented enclosure (0.2 s → 5–50 ms) | package / tray | **T-now (sim)** | Vent model rerun: guard 1.1–2.0 K → 0.01 K; rack power −1.69 → −1.82 % (training), −1.06 → −1.22 % (inference). **Small win (+0.12–0.16 points)**, margin already at its 5 % floor, so no extra TB/s |
| Synthetic jets / piezo fans / acoustic streaming (air) | package / board (air builds) | **T-now (QS)** | h 72–650 W/m²K → 0.3–2.9 W/cm² at 45 K: 26–231× short of the 75 W/cm² GPU average. **Loses as main cooling.** As a booster on the T2 air workstation: +9–22 % channel h for 1.6 W → about 2–4 % more thermal budget (A) |
| Ultrasonic boiling enhancement | package (two-phase variant only) | **T-now (QS)** | CHF +31 to +106 % (public). Design is single-phase; only a two-phase / immersion / space variant gains. Textured + acoustic 460 W/cm² covers a 300 W/cm² hot spot |
| Piezo micropumps | package / tray | **T-now (QS)** | 119 L/min needed per Gen-2 Best package vs ≤1 L/min: **loses** (119–12,000× short) |
| Acousto-optic modulators / switches / tunable filters | optics | **T-now (QS)** | Rise time 0.66·D/v: best ~0.67 Gb/s vs 25–32 Gb/s lanes (37–48× short) and ~750–1,500 pJ/b vs 0.16–0.38: **loses as data path**. Usable only as slow (µs) colour / route reconfiguration |
| Acoustic (Brillouin) light storage | latch | **T-now (QS)** | 3.5–40 ns storage, 15–32 % read-out: **loses** to hold-until-change latch |
| MEMS / acoustic resonators (clock, latch) | package / board | **T-now (QS)** | Clock: 7 fs jitter = 0.02 % of a 31 ps bit, equal to quartz (alternate, no gain). Mechanical latch: 10⁴–10⁶× too slow; only set-and-forget states |
| SAW / BAW signal paths | board | **T-now (QS)** | 50 MHz–1 GHz bandwidth, 90–330 ns/mm delay: **loses**; RF / management radios only |
| Vibration energy harvesting | tray / rack | **T-now (QS)** | 4×10⁻⁹ to 1×10⁻⁷ of tray power: **useless for energy**; can power wireless sensors |
| Vibration / acoustic health monitoring | pump, valve, fan, solder | **T-now (QS)** | Cheap ($5–30 per sensor, A). Valve failures 0.06–2 per rack per year (vent sim MTBF). Latch signal says what each actuator *should* do next → early fault flag. **Keep (reliability claim)** |

## 14. Vacuum (project, 10:43 PM) — **T-now (QS)**, report §21

*Superseded / extended by `parallel-env-angles/ENV-VACUUM-SOUND-ANGLES-REPORT.md` (seeds in `parallel-env-angles/SEEDS.md`); merged into report §20/§21/§23/§24.*

| Class / option | Level | Status | Result |
|---|---|---|---|
| Evacuated light path / gaps | optics | **T-now (QS)** | Same loss as dry air; 0.03 % faster. Uncoated faces add 0.15 dB (glass) to 1.6 dB (Si) per face. Keeps glass-prism TIR (needs n ≈ 1 behind the face). Alternate: "air, dry gas or vacuum" |
| Vacuum-gap thermal break GPU ↔ towers | package / base | **T-now (QS)** | 60–100× better than air/aerogel across the gap, but the gap carries only ~0.04–0.07 W/cm² anyway; heat crosses the base. **No TB/s gain** in liquid builds |
| Vacuum-sealed enclosure (Earth) | case | **T-now (QS)** | 101 kN/m² wall load; radiation only ~225 W/m²; liquid must still exit. **Loses** vs a dry-N₂ case |
| Vacuum-channel transistors | latch drive / lasers | **T-now (QS)** | 0.45 THz, radiation-immune, but 2–7 V (8–100× switch energy) and no logic yet. Far-term space option |
| Heat pipes / vapour chambers (already evacuated) | spreader / tray | T (§16 spreader sim) | 3 K worse than Cu at the hot spot; good for distance (tray → radiator) |
| Space / orbital, radiative only | system | **T-now (QS)** | Gen-2 ceiling package ~65–111 m² of radiator; 1 MW rack 700–1,520 m². Latch gating and warm loop give the most TB/s per m² |

## 15. Radiator (project, 10:44 PM) — **T-now (QS)**, report §21

*Superseded / extended by `parallel-env-angles/ENV-VACUUM-SOUND-ANGLES-REPORT.md` (seeds in `parallel-env-angles/SEEDS.md`); merged into report §20/§21/§23/§24.*

Flux vs temperature and emissivity; mean-sized radiator with a latch-predicted store; signal-switched variable emissivity; hotter radiator (towers that run hot vs heat pump); shapes; coatings; Earth vacuum case. All in `results/radiator_screen.json`.

## 16. Place / climate (project, 10:55 PM): **T-now (QS)**, report §23

*Superseded / extended by `parallel-env-angles/ENV-VACUUM-SOUND-ANGLES-REPORT.md` (seeds in `parallel-env-angles/SEEDS.md`); merged into report §20/§21/§23/§24.*

| Place | Status | Result (Gen-2 ceiling package; baseline 14,352.4 TB/s, 141.1 TB/s per kW) |
|---|---|---|
| Space / orbital | **T-now (QS)** | 45 °C loop: 10,076.2 TB/s (−30 %), 143.6 per kW, ~78 m² radiator |
| Hot desert, no water | **T-now (QS)** | 55 °C: −50 % TB/s, 138.9 per kW; chiller to 20 °C: +20 % TB/s but −22 % per kW |
| Hot desert, evaporative | **T-now (QS)** | Same as baseline (uses water) |
| Tropical | **T-now (QS)** | 45 °C: −30 %; dew point 26 °C: dry-N₂ case only needed below it |
| Temperate | **T-now (QS)** | 40 °C: −20 %, 142.5 per kW |
| Cold / arctic | **T-now (QS)** | Same as baseline, 2 % cooling energy, heat reuse |
| High altitude 3,000 m | **T-now (QS)** | −10 %; fans ×2 → use liquid |
| Underground (dry rock / with water) | **T-now (QS)** | Dry rock: −20 % (rock sheds too little heat); fjord water: +30 % (A, extrapolated) |
| Underwater sea / lake | **T-now (QS)** | 15 °C: +30 % TB/s (A, extrapolated), 144.9 per kW, 1.5 % cooling |
| Pool (finite) | **T-now (QS)** | Not a steady sink (1 MW heats 1,000 m³ by 0.86 K/h); thermal store only |

## 17. Angles (project, 11:08 PM) — **T-now (QS)**, report §24

*Superseded / extended by `parallel-env-angles/ENV-VACUUM-SOUND-ANGLES-REPORT.md` (seeds in `parallel-env-angles/SEEDS.md`); merged into report §20/§21/§23/§24.*

| Angle | Status | Result |
|---|---|---|
| Prism face / reflections / face material | **T-now (QS)** | Glass 45°: 0.58 dB per turn in air (5 µm beam); fails with coolant/oxide/underfill. Si faces, mirror coat or 2 × 67.5° turn: ~0 dB. **Keep** |
| TwinPath split / delay angles | **T-now (QS)** | No gain from angle (delay set by length); claim range |
| Beam entry / facet angle | **T-now (QS)** | ±1.6–3.8° for 0.5 dB; 8° facet for back-reflection (APC, prior art) |
| Latch detector incidence | **T-now (QS)** | 0–20°: <0.003 dB change; claim range |
| Tower tilt / sun-ray fan-out | Not modelled | No TB/s change at 12 sites; label only |
| Cooling pin attack angle | **T-now (QS, crude)** | Oval pins at 0° ±10° best; +5 % cooling → +4.1 % TB/s. **Needs CFD** |
| Coolant branch angle | **T-now (QS)** | 37.5° per side (Murray); ≤0.25 % |
| Louver / rack inlet angle | **T-now (QS)** | 0° best; ≤10° costs ≤0.07 % IT; 45° costs 2.8 % |
| Space radiator sun / fold angle | **T-now (QS)** | Edge-on and flat; ±10° costs 2.7–7.1 % area |

## 18. Fallbacks if a demo fails (project, 11:31 PM): **T-now (QS)**, report §25

Every lab-risk part has at least one backup that works by a different mechanism (F1–F20 in report §25), each with its simulated cost or marked "not modelled":
- **Prism turn:** mirror / Si-LN face / 2-reflection / grating
- **TwinPath:** lane / tile / none
- **Latch:** 25 / 18 Gb/s, electronic, ungated
- **Light:** comb / DFB array / shelf / LED
- **Filters:** rings / fewer colours / heater / AWG
- **Cooling:** C5 / C4 / C3+ / ultrasonic
- **Tower:** hollow / rect / square
- **Placement:** on top / around only / more short towers
- **Pins:** oval / round
- **Base:** B2 / B1 / B0opt / ceramic
- **Endpoint:** 20 / 30 µm / hex
- **Coupler:** bridge / expanded beam / adiabatic
- **Valves:** piezo / none
- **Power control:** hub / local
- **Detector:** Ge / InGaAs
- **CPU:** optical / electrical
- **Radiator:** switched ε / fixed / louvers
- **Gen-3 cooling:** C6 / C5

**Highest-cost backups to test first:** rings (−66 %), two-phase (−55 %), towers on top (−50 %).

## 19. Sourcing / materials / cost-cap variants (project, 11:50 PM): **T-now (QS)**, report §18.4

Every tier has these variants, each with cost, performance, time to first unit and supply risk (`results/sourcing_variants.md`):
- US-only (secrecy-capable)
- US + allies
- Global (raw materials and commodity parts only)
- Abundant, practical
- Abundant, strict (later-gen / fallback)
- Cost-capped

## 20. Manufacturing / packaging / factories (project, 12:14 AM): **T-now (QS)**, report §26

**Packaging ideas:**
- latch-BIST known-good-tile sorting
- TwinPath loopback
- activity-signal test thermal control
- modular optical towers / rework
- gated lasers in test
- ceramic co-fired carriers
- shapes

**Factory routes:** contract vs brownfield vs greenfield, by sourcing variant, with sourced land, power and capital benchmarks.

**Not covered:** capital for brownfield cells (needs supplier quotes).

## 21. Nature shapes, egg, shells, golden ratio (project, 12:10 AM): **T-now (sim)**, report §24b

Screened at every component level with a fit check: `parallel-env-angles` §5.2 / §5.3.

**Winners:**
- ribbed walls (upper bound, needs a lab test)
- leaf-vein loop manifold (clog tolerance)
- fish-scale louvres
- cylinder hull for racks; sphere / egg for small pods

**Golden ratio:** ties or loses everywhere. Keep it only as one value inside claimed ranges.

## 22. Hot loop, reverse mode, covers, all skipped options (project, 12:34–12:51 AM): **T-now (QS)**, report §28–§31

**Hot running:**
- Hot-tolerant towers (optional-suggested, projection)
- Hot loop with only the methods: each alone + combined (best / mid / cheapest)

**Reverse mode:**
- Heat engine / thermoelectric / heat reuse
- Stores: water, wax, salt hydrate, sand, basalt (molten salt fails)

**Covers:** MLI, foil, black and white coats, mineral wool, perlite / volcanic ash, basalt, aerogel, organics, gases, vacuum, water jacket, solar, combos.

**Every NT / PARTIAL / skipped item:** now a variant or embodiment (§31; 33 rows + groups).

## 12. Still not covered (honest list) — now all carried as embodiments in report §31.4
None of these looked likely to gain ≥1 % by 2030. All could be named in claim-breadth wording:
- quantum-dot lasers on silicon
- plasmonic modulators
- cryogenic optics
- optical computing inside the tower
- photonic wire bonds as a base replacement
- 2-D materials as spreaders (hBN is a ceramic, ~400 W/mK in-plane, not production-scale)
