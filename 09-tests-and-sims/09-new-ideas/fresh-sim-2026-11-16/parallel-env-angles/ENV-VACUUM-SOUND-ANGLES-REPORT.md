# Sound, vacuum + radiator, places/climates, angles, and nature shapes: parallel-env-angles pass

PRIVATE. the project inventions. Nothing was filed, sent, posted or uploaded, and no money was spent. This is an engineering screen, not legal advice or a freedom-to-operate opinion. Written 17 Nov 2026, about 12:30–. **(A)** marks an assumption. "Model" means the private copies of the fixed-seed ceiling-v4 models in `models/`.

This pass **builds on** the main job's first pass (`../_handoff-env-angles.md`, drafts `../_draft/s20, s21, s23, s24`). That work was not redone. It was **re-run in this folder with its own seeds** to check it, then extended.

## What this means for you

- **Sound and vibration:** none of it moves data or heat better than your light and liquid do. Three small helpers are worth claiming, all tied to your latch signal: fast piezo valves (rack power about −0.13 to −0.15 points more, checked with two seeds), ultrasonic bubble control (two-phase and space builds only), and vibration health checks. One **new** use: your latch's error count can steer a tiny piezo aligner that keeps light beams on target if parts shake or drift. It's a backup for builds where parts are mounted separately.
- **Vacuum:** it only really helps in space, and it keeps a plain glass prism face reflecting. On Earth, a dry-nitrogen case does the same job more cheaply.
- **Radiator (space):** no shape or material can beat the physics of a flat, black, two-sided panel. **Your methods still shrink it.** The latch-predicted heat store plus edge-on pointing cut the area about **17 %**. Adding a long-life ceramic coating takes the cut to about **34 %**, and towers that tolerate heat (80 °C) take it to about **59 %**. A 1 MW rack goes from about 1,600 m² of radiator to about 660–1,060 m². The one new invention worth chasing is **memory towers and latches that run safely at 95–105 °C**.
- **Places and climates:** cold water (sea, deep lake, fjord-fed mine) gives about **+30 % speed per package**. A hot desert without water gives about **−50 %**. Speed per kilowatt hardly moves (within about ±2 %), so **a rack stays about 16.5–16.8× a Vera Rubin NVL72 per kW everywhere**. What changes is how many packages you need. A chiller is the one thing that clearly hurts efficiency.
- **Angles:** the prism turn is the angle that matters most. On the shape-merged model, a bare 45° glass face in air (about 1.1 dB over two turns) now costs **Gen-1 today 8.3 %** and Gen-2 ceiling about 1.4 %. Silicon faces, a mirror coat or a two-bounce turn win that back. **New warning:** a lithium-niobate face at 47° fails if the underfill index goes above about 1.5. Oval cooling pins pointed along the flow are the second big angle lever.
- **Nature shapes (your 12:10 AM idea):**
  - **Egg, golden-ratio rectangle and golden-angle layouts lose** wherever the job is moving heat or packing beams.
  - **Two nature ideas do help:**
    - **Shell-like ribs (scallop or turbinate) on the tower's cooled walls.** Model upper bound: +1 to +7 % Gen-2, +8 % Gen-1 today. Needs a lab test.
    - **Longer, slimmer oval pins** (2.6:1 to 3:1). +9 to +17 % better than the current 2:1 oval at equal pump power in 2-D. The golden² value 2.618 sits in that range but isn't special: 4:1 scores higher still, until strength and clogging limits apply (needs 3-D CFD).
  - **Leaf-vein loops in the coolant network** keep clogged zones alive (16–54 % flow instead of 0 %).
  - **Sphere and egg hulls** use less steel per cubic metre underwater, but a rack fits badly inside one. A Natick-style cylinder still wins for racks.
- Everything fits together physically (see the fit check). The only cost is that hollow towers allow about 12–15 % fewer towers in the first ring around the GPU. That doesn't matter at the 12 sites the models use.

## Ideas logged here as the (verbatim)

| Time (PT, 16–17 Nov 2026) | the words | Covered in |
|---|---|---|
| 10:40 PM | "?" | §1 |
| 10:42 PM | "" | §1, claims |
| 10:43 PM | "" | §2 |
| 10:44 PM | "" | §2 |
| 10:55 PM | "" | §3 |
| 11:08 PM | "" | §4 |
| 11:31 PM | "…" | fallbacks in every section |
| 11:50 PM | "…made is US only … ." | sourcing in every section |
| **12:10 AM (17 Nov)** | **""** | **§5 (new)** |

The 10:40 PM–11:50 PM ideas are already in the decisions log (main job, with backups). **The 12:10 AM idea is not yet in the decisions log**, because this job may only write inside its own folder. MERGE-NOTES item M0 gives the exact entry for the main job to append. All specific values (angles, ratios, devices) are project-tooling implementation options. Inventorship is a question for counsel.

## How it was checked (seeds and runs)

*One line: every sim was re-run here with its own fixed seed. The old results reproduced exactly, and changing seeds moves the numbers by at most a few tenths of a percent.*

| Run | Script (in `code/`) | Model | Seed | Result vs main job |
|---|---|---|---|---|
| env_rngfix_s23 | env_screen.py | rngfix copy | 23 (link-model base) | **identical** to `../results/env_screen.json` |
| env_merged_s23 / s1116104 | env_screen.py | shape-merged copy | 23 / **1116104** | new numbers (shape-merged); the two seeds give identical curves |
| angle_rngfix_s23 | angle_screen.py | rngfix | 23 | **identical** |
| angle_merged_s23 / s1116105 | angle_screen.py (one-line fix: pass the shape argument through) | merged | 23 / **1116105** | new loss and pin maps; seeds identical |
| vacuum_rngfix / vacuum_merged | vacuum_screen.py | both | no random draws | rngfix **identical**; merged gives new space rows |
| radiator_s20261116 / s1116102 / merged_s1116102 | radiator_screen.py | both | vent trace 20261116 / **1116102** | 20261116 **identical**; new seed: store cut 18.7→18.8 % (training), 13.6→14.1 % (inference) |
| acoustic_s20261116 / s1116101 | acoustic_screen.py + vent_sim.py | — | 20261116 / **1116101** | 20261116 **identical**; new seed: piezo gain +0.135 / +0.144 points (was +0.136 / +0.152) |
| ext_s1116106 | ext_checks.py (new) | — | **1116106** | 3-D ray Monte Carlo of the prism turn, tolerance stack, radiator stack, second checks |
| env_rack | env_rack.py (new) | from env_merged | no random draws | rack-level and ×NVL72 view |
| nature_towers / _c30 | nature_towers*.py (new) | merged | **1116107** | §5 |
| nature_pins / _aspect | nature_pins_lbm.py, nature_pins_aspect.py (new; same LBM solver as shapes job) | — | deterministic, **1116108** logged | §5 |
| nature_spreader | nature_spreader.py (new; same FV solver) | — | **1116109**, repeat **1116110** (Voronoi) | §5 |
| nature_geom | nature_geom.py (new) | — | **1116111** | §5 |
| fit_check | fit_check.py (new) | — | none | §5.3 |

Logs: `logs/`. A duplicate chain rerun of acoustic was stopped at 00:15; its output would have been identical, and the 00:06 file stands. The link-model seed (23 vs 1116104/1116105) changed no chosen-design number. That fits the main job's ±0.2 % seed spread at Gen-2 Best.

---

## 1. Sound, frequency and vibration

*One line: sound loses as a data or heat carrier. Three latch-driven helpers and one new alignment helper are worth claiming.*

**Carried from the first pass (re-checked here):** the full table is in `../_draft/s20_acoustic.md`. Results by level:

| Level | Option | Result (re-checked) | Verdict |
|---|---|---|---|
| Package / tray | **Piezo fast valve, latch-timed** (0.2 s → 5–50 ms, A) | Rack power, Gen-2 Best T4: training −1.69 → −1.82 % (seed 20261116), −1.71 → −1.85 % (seed 1116101); inference −1.06 → −1.22 % / −1.20 → −1.34 %. Gain **+0.12–0.16 points**, stable across seeds | **Keep** (claim alternate; below 1 %, but broadens claims) |
| Package (air) | Synthetic jets, vibrating (piezo) fans, acoustic streaming | First pass 0.3–2.9 W/cm². **Second method** (Martin impinging-jet correlation, 1–2 mm orifice, 10–40 m/s): h 150–440 W/m²K → **0.7–2.0 W/cm²** at 45 K. Both methods are **37–110× short** of 75 W/cm² | Loses as main cooling. Small booster in the T2 air workstation only |
| Package, two-phase / space | Ultrasonic boiling enhancement (latch-timed) | Public: critical heat flux +31 to +106 % | Keep for two-phase or space variants only |
| Optics | Acousto-optic modulator / switch / filter | Rise 1.04 ns (GaP, 10 µm), **second method** 0.35/t_r → NRZ ≈ 0.7 Gb/s vs 25–32 Gb/s lanes | Loses as a data path. Slow spare-colour or route swap only |
| Latch | Brillouin acoustic storage, MEMS bistable latch | 3.5–40 ns hold; 10⁴–10⁶× too slow | Loses to HoldGate |
| Clock | MEMS / BAW resonator | 7 fs jitter = 0.02 % of a bit, same as quartz | Equal alternate |
| Board | SAW / BAW signal paths | 50 MHz–1 GHz | Loses; management radios only |
| Tray / rack | Vibration energy harvesting | 4×10⁻⁹ to 1×10⁻⁷ of tray power | Useless for energy; can power wireless sensors |
| Pump, valve, fan | **Vibration health check against the latch-predicted command** | Valve failures 0.06–2 per rack-year | **Keep** (reliability) |

**New in this pass:**

| Option | Result | Verdict |
|---|---|---|
| **Vibration vs beam alignment** | A 0.5 dB coupling loss needs only **0.88 µm** lateral offset (2.6 µm mode radius). A board shaking at 0.5 g (A) moves 12 µm at 100 Hz, 1.4 µm at 300 Hz and 0.12 µm at 1 kHz as a rigid body. Parts bonded into one stack move together (nm-level, A). Parts mounted **separately** (board-to-board free space) can lose light at pump or fan frequencies below about 300 Hz | Keep bonded stacks as the main design. For separately mounted hops, add the fallback below |
| **Latch-error-steered piezo/MEMS micro-aligner** (new tie to the method) | The HoldGate latch already counts mismatches and resends. Using that count (or the detector photocurrent) as the feedback signal for a piezo tip-tilt or MEMS mirror re-centres the beam. Bandwidth needed is <1 kHz (vibration above that is under 0.12 µm) | **Keep as a fallback claim.** Prior art: active alignment with received-power feedback is common in transceivers and free-space optics. The hook is that **the latch's own error/change counts** drive it |
| Ultrasonic anti-fouling on seawater or lake heat exchangers | Known marine practice (A: no gain figure computed). Keeps the 3 K approach in §3 from drifting as fouling builds | Environment option (sea, lake, fjord); prior art, so name it in a list only |

**Fallbacks (different mechanism):**
- Piezo valve: (1) solenoid or shape-memory valve at 0.2 s (current design, −1.69 %); (2) pump-speed-only predictive control (no valves).
- Vibration health check: (1) motor-current signature; (2) pressure or flow signature.
- Ultrasonic boiling: (1) passive porous or textured boiling surface; (2) stay single-phase.
- Micro-aligner: (1) bond parts into one stack (no free hop); (2) expanded 20 µm beam (alignment tolerance about 4× looser).

**Sourcing:**
- **US-only:** piezo ceramics and actuators from CTS Corp. and APC International; MEMS accelerometers from Analog Devices; valves from US industrial makers.
- **Allies:** Physik Instrumente (Germany); TDK and Murata (Japan); Bosch and ST (EU).
- **Global:** Chinese PZT and valve volume.
- PZT contains lead (RoHS exemption). A lead-free option (KNN-type ceramics, A: lower performance) supports the abundant-material version.

**Prior art to distinguish (from first pass, unchanged):**
- US 2020/0049388: piezo cooling driven by predicted heat. **Very close; the hook must be the latch signal.**
- US 12,010,816 and US 2016/0286694: ultrasonic boiling or immersion cooling.
- US 2012/0073788 and US 2015/0104310: synthetic-jet control and health tracking.
- Acousto-optic routing: US 5,173,794; US 5,002,349; US 6,016,216; US 6,052,497.

---

## 2. Vacuum and the radiator

*One line: vacuum matters in space and for glass prism faces. The radiator can't beat physics, but your latch signal plus a hotter, longer-life panel shrink it by a third to more than half.*

### 2.1 Vacuum (re-checked)

| Option | Result | Second check | Verdict |
|---|---|---|---|
| Vacuum light path / gaps | Same loss as dry air; uncoated faces 0.15 dB (glass) to 1.6 dB (Si); keeps glass TIR | — | Claim "air, dry/inert gas or vacuum" |
| Vacuum thermal break, GPU ↔ towers | Per m² across 1 mm at 25 K: air 650, aerogel 375, vacuum low-e 6.5 W/m² (A ε 0.05) | Re-derived here: low-e 0.05 → 6.0 W/m²; ε 0.03 → 3.6; bare ε 0.9 → 192 (first pass 209, A temperatures) | No TB/s gain in liquid builds |
| Vacuum case on Earth | 101 kN/m² on the walls; radiation alone ~225 W/m² | 0.9·σ(333⁴−298⁴) = **225 W/m²** ✓ | Loses vs dry N₂. **Nature shells help here** (§5): a sphere or egg needs 2.4–2.7 mm of steel vs 5.5 mm for a ring-stiffened cylinder (A) |
| Vacuum-channel transistors | 0.45 THz, but 8–100× switch energy, no logic yet | — | Far-term rad-hard option |
| Heat pipes / vapour chambers | 3 K worse than copper at the hot spot | — | Use for distance (tray → radiator) |
| Space rows (merged model, Gen-2 ceiling) | TB/s per m² of radiator: S0 95.9, S3 latch-gated 103.4, **S5 warm 45 °C loop 104.9**, S6 cold loop 82.1 | Same ranking as rngfix (95.3 / 104.0 / 104.8 / 82.4) | **Warm loop + latch gating** wins in space |

### 2.2 Radiator flux and areas

**Flux** (two-sided panel, 150 W/m² absorbed, A). The σT⁴ values were checked against a numerical Planck integral and agree to 0.01 W/m².

| Panel temperature | ε 0.90 | ε 0.92 (ceramic, A) | ε 0.95 |
|---|---|---|---|
| 25 °C | 656 | 674 | 701 |
| 45 °C | 896 | 919 | 954 |
| 60 °C | 1,107 | 1,135 | 1,177 |
| 80 °C | 1,437 | 1,473 | 1,526 |
| 95 °C | 1,725 | 1,767 | 1,829 |
| 105 °C | 1,937 | 1,984 | 2,053 |

These are W/m². Second check: Starcloud's public figure is about 633 W/m² net at 20 °C, which lies between our 15 °C and 25 °C rows.

**Area, plain panel, ε 0.9, no margins** (m²):

| Load | 25 °C | 45 °C | 60 °C | 80 °C | 95 °C | 105 °C |
|---|---|---|---|---|---|---|
| Gen-2 Best T4 package (83.15 kW) | 126.6 | 92.8 | 75.1 | 57.8 | 48.2 | 42.9 |
| Gen-2 Value T4 package (12 kW) | 18.2 | 13.4 | 10.8 | 8.3 | 6.9 | 6.2 |
| T2 workstation package (2 kW) | 3.0 | 2.2 | 1.8 | 1.4 | 1.2 | 1.0 |
| **project 1 MW rack** | 1,523 | 1,116 | 903 | 696 | 580 | 516 |
| VR NVL72 rack (227 kW), reference | 346 | 253 | 205 | 158 | 132 | 117 |

### 2.3 the radiator: the methods stacked (new)

*One line: the same panel physics, but sized smarter by your latch signal, and running hotter and longer-lived.*

The design, "latch-driven radiator":
- **Latch-predicted heat store:** wax PCM, 13–20 kg per MW. The latch change count pre-charges and drains it ahead of each burst, so the panel is sized for average heat, not peak: **−14 to −19 %** (two seeds).
- **Signal-switched emissivity or deployable sections**, so a panel sized for full load doesn't over-cool at idle (ε range needed about 0.32–0.40 to 0.9; second check with absorbed flux included gives 0.40 at 35 % idle).
- **Edge-on to the Sun, flat panels:** pointing held to ±5° instead of ±10°.
- **Ceramic high-ε coating** (SiC/AlN or Z-93-type white ceramic, ε about 0.92, A). This cuts the end-of-life margin from +40 % to about +15 % (A; the main uncertain lever).
- **Hot-tolerant towers:** a 60–95 °C loop. This is an invention target, not yet an invention.

| 1 MW rack | Plain panel (45 °C, peak-sized, +40 % EOL, ±10° pointing) | **The stack, 45 °C** | **The stack, 60 °C** | **The stack, 80 °C** | The stack, 95 °C |
|---|---|---|---|---|---|
| Area m² | 1,605 | **1,064 (−34 %)** | 861 (−46 %) | **664 (−59 %)** | 553 (−66 %) |
| Panel mass t (4–8 kg/m², A) | 6.4–12.8 | 4.3–8.5 | — | 2.7–5.3 | — |
| Per Gen-2 Best T4 package | 133 | 88 | 72 | 55 | 46 |
| Per T2 workstation | 3.2 | 2.1 | 1.7 | 1.3 | 1.1 |

Where the 34 % comes from (multiplying):
- store ×0.839
- ceramic end-of-life ×0.821 **(A, largest uncertainty)**
- ε ×0.975
- pointing ×0.986

**Without the ceramic assumption, the latch methods alone give −17 %.**

TB/s per m² of radiator (space build, 45 °C loop):
- project rack about 105 TB/s per kW. With the same plain panel that is **17× NVL72**; with the stack it is about **25×** (96 vs 3.9 TB/s per m²).
- The 17× is just the per-kW advantage. The extra comes from the latch-driven sizing.

**Does project need to invent something better?**
1. **The panel itself cannot be beaten.** Stefan–Boltzmann fixes the W/m² at a given temperature and emissivity.
2. **Yes, two inventions would beat today's radiators:**
   - **(a) Hot-tolerant memory towers and HoldGate latches (95–105 °C).** This is the biggest lever: −40 to −66 % area. It needs DRAM or another memory and photodetectors rated hotter. It also helps warm-water heat reuse on Earth.
   - **(b) The latch-driven radiator system** above. The parts exist separately; the latch signal as the controller of store, emissivity and deployment is the hook.
3. **Not worth it:**
   - a heat pump: it never beats a plain 25 °C panel once the solar-array area is counted (first pass, confirmed)
   - fractal, nautilus or V-folded radiators: they see themselves; a fold costs 8.5 % at 120° (§4)
   - liquid-droplet radiators: a 1980s NASA concept with lower mass per kW but unproven in orbit. Name it in a list only

**Fallbacks:**
- signal-switched ε → (1) fixed panels sized for peak heat plus a latch-predicted bypass valve or heater (+16–23 % area, F19); (2) mechanical louvres (spacecraft standard)
- PCM store → (1) sensible-heat coolant tank; (2) run the latch-gated light harder at low activity
- ceramic coat → white silicone paint with a +40 % EOL margin
- hot towers → a 45 °C loop with today's DRAM

**Sourcing:**
- **US-only:** AZ Technology (AZ-93 white coatings, US), Eclipse Energy Systems (electrochromic VED, US), CoorsTek (US ceramics), Advanced Cooling Technologies (US heat pipes), US space primes for deployables.
- **Allies:** Airbus and Thales (EU); Japanese AlN (Tokuyama) and SiC.
- **Global:** Chinese SiC and AlN volume.
- Paraffin PCM and ammonia or propylene-glycol loops are commodities in all three.

**Prior art:** Boeing US 7,691,284; MPB US 7,761,053; US 2011/0111147; EclipseVED; Starcloud / Google Suncatcher / SpaceX orbital compute; PCM storage is common spacecraft practice; NASA liquid-droplet radiator studies.

---

## 3. Places and climates

*One line: the place sets how fast each package can run, not how efficient it is. Use the coldest free sink you can get, and avoid chillers.*

**Method:** the merged model rerun at a 15–55 °C coolant inlet (below 30 °C is extrapolated, A). Each place picks the best of free cooling or a chiller (COP = 50 % of Carnot, A). Rack TB/s per IT kW is scaled from the package ratio (A); the base rack is Gen-2 Best T4 at 103.1 TB/s per kW.

| Place (sink, A) | Best cooling | Gen-2 ceiling pkg TB/s (merged) | vs baseline | TB/s per kW incl. cooling | Rack × VR NVL72 (IT) | Cooling energy (% of IT; × baseline) |
|---|---|---|---|---|---|---|
| Baseline data centre | 30 °C inlet | 14,942 | — | 142.2 | 16.7× | 2.5 % (1.0×) |
| Hot desert, no water (46 °C) | 55 °C dry cooler | 7,471 | **−50 %** | 139.5 | 16.6× | 3.5 % (1.4×) |
| Hot desert, chiller to 20 °C | chiller | 17,891 | +20 % | 111.5 (**−22 %**) | — | ~24 % (~10×) |
| Hot desert, evaporative (uses water) | 30 °C | 14,942 | 0 % | 141.5 | 16.7× | 3.0 % (1.2×) + water |
| Tropical (35 °C, dew 26 °C) | 45 °C | 10,469 | −30 % | 140.1 | 16.5× | 3.0 % (1.2×) |
| Temperate (32 °C) | 40 °C | 11,944 | −20 % | 141.4 | 16.6× | 2.5 % (1.0×) |
| Arctic (20 °C summer) | 30 °C + heat reuse | 14,942 | 0 % | 142.9 | 16.7× | 2.0 % (0.8×) |
| High altitude 3,000 m | 35 °C, liquid only | 13,419 | −10 % | 138.5 | 16.7× | 5.1 % (2.0×) |
| Underground, dry rock | 40 °C (surface cooler) | 11,944 | −20 % | 140.7 | 16.6× | 3.0 % |
| Underground + fjord water 8 °C (Lefdal-type) | 15 °C (A) | 19,415 | **+30 %** | 143.6 | 16.8× | 2.0 % (0.8×) |
| Underwater, sea 12 °C (Natick-type) | 15 °C (A) | 19,415 | **+30 %** | 144.4 | 16.8× | 1.5 % (0.6×) |
| Underwater, deep lake 6 °C | 15 °C (A) | 19,415 | +30 % | 144.4 | 16.8× | 1.5 % (0.6×) |
| Pool (finite) | thermal store only | — | — | — | — | 1 MW heats 1,000 m³ by 0.861 K/h (hand check ✓) |
| Space / orbital | 45 °C loop + radiator (§2) | 10,469 | −30 % | 142.9 | 16.5× | 1.0 % (0.4×) |

Gen-1 today (merged) runs 110.6 TB/s at baseline and 138.2 with cold water (+25 %).

**Second checks:**
- **Natick:** the sea row's cooling-only 1.015, plus about 5 % electrical losses (A), gives about 1.065. Microsoft reported PUE 1.07 for Natick ✓.
- **Context:** the industry-average PUE is **1.56** (Uptime Institute 2024 survey, flat five years). The model counts cooling only, so its 1.5–5 % overhead is not a full PUE.
- **Seeds:** link-model seed 23 vs 1116104 gave identical curves.

**Honest reading:**
1. Efficiency hardly moves (±2 %) without a chiller.
2. A hot place halves speed per package, so it needs about 2× the packages (and cost) for the same total speed.
3. NVL72 is a fixed product with a 45 °C maximum inlet. the design trades speed for inlet temperature, so it keeps running in a 55 °C desert at half speed with no chiller. That flexibility is a selling point, not a claim.

**Best combination per place** (all tied to the latch-predicted cooling; materials per §16 ceramics; shapes per §5 and the shapes job):

| Place | Cooling | Materials | Shapes | Enclosure / vents | Sound / vacuum | Fallback |
|---|---|---|---|---|---|---|
| Space / orbital | 45 °C loop (60–80 °C if hot towers), latch-driven radiator §2.3 | AlN/SiC base and spreaders, ceramic radiator coat, rad-hard drivers | hollow 4:1 tower (sealed core loop), flat panels edge-on | Sealed, no vents | Ultrasonic bubble control (two-phase), vibration health checks for launch; vacuum allows glass TIR | Fixed peak-sized panels + louvres |
| Hot desert | Dry cooler 55 °C, or evaporative if water exists; **no chiller** | Ceramic case (sand, UV) | rect/hollow 4:1 | **Fish-scale overlapping louvres** for sand/rain (new, §5; costs ~0.85 % of IT at 30°) plus hex honeycomb filter | Vibration health checks (dust in fans) | Evaporative + sealed dry case |
| Tropical | 45 °C free cooling; below 26 °C dew point only in a sealed dry-N₂ case | Corrosion-resistant coatings | same | Sealed dry case or hex vents with louvres | — | Desiccant dryer |
| Temperate | 40 °C free cooling | standard | same | Hex honeycomb vents | Piezo valves | Standard dry cooler |
| Arctic | 30 °C + heat reuse (district heat) | glycol loop | same | Hex vents, inlet heating | — | Same as temperate |
| High altitude | Liquid only (fans ×2 in thin air) | standard | same | Sealed liquid trays | — | Larger dry cooler |
| Underground | Fjord/aquifer water where available; dry rock alone sheds only ~20 W/m² (A) | standard | same | Sealed rooms | — | Surface dry cooler |
| Underwater (sea/lake) | 15 °C seawater heat exchanger (3 K approach) | Cu-Ni or titanium heat exchangers; ultrasonic anti-fouling | **Cylinder hull for racks**; sphere/egg only for small single-package pods (§5) | Dry N₂ at 1 atm (Natick) | Vibration health (no service visits) | Shore-side lake/sea intake |
| Pool | Store for latch-predicted peaks | — | — | — | — | Normal cooler |

**Sourcing:** subsea vessels from naval yards (Naval Group built Natick, France = allies); US shipyards for US-only. Titanium has global supply risk (Russia/China), so Cu-Ni is the allies option. Dry N₂, glycol and dry coolers are available in all three tiers.

**Prior art:** Microsoft Natick (subsea, dry N₂, PUE 1.07, ~1/8 failure rate); Lefdal Mine (PUE ~1.08–1.15); HiCloud Hainan subsea; Starcloud / Suncatcher; arctic free cooling; evaporative cooling. **The place alone carries no claim.** Value comes only from combining it with the latch-predicted cooling and speed setting.

---

## 4. Angles

*One line: get the prism turn right and point oval pins along the flow. Every other angle moves results by well under 1 % and only needs a claim range.*

### 4.1 Prism turn: independent 3-D check plus tolerances (new)

**3-D ray Monte Carlo** (seed 1116106, 200,000 rays, true vector reflections; second method for the first pass's 1-D average), 5 µm beam waist, 1.31 µm:

| Turn | Behind the face | 1-D (first pass) dB/turn | **3-D (here)** dB/turn |
|---|---|---|---|
| glass 45° | air / vacuum | 0.58 | **0.57** |
| glass 45° | coolant n 1.29 | fails (20–24) | **20.5 (fails)** |
| glass 2 × 67.5° | coolant n 1.29 | 0.015 | **0.015** |
| glass 2 × 67.5° | water n 1.33 | 2.1 | **2.47** (out-of-plane rays add loss) |
| glass 3 × 75° | coolant | 0 | **0** |
| Si 45° | underfill / oxide | 0 | **0** |
| LN 45° | underfill n 1.50 | 0.84 | **0.83** |
| SiN 45° / 2 × 67.5° | oxide | 4.65 / 0 | **4.63 / 0** |

**Tolerance Monte Carlo** (A: face angle σ 0.3°, beam waist 4.5–5.5 µm, backing index ranges below, 300 builds):

| Turn | Backing index range | Median | 95th pct | 99th pct |
|---|---|---|---|---|
| Si 45° | underfill 1.45–1.60 | 0 | **0** | 0 |
| glass 2 × 67.5° | coolant 1.27–1.31 | 0.02 | **0.23** | 0.37 dB |
| glass 45° | air | 0.59 | 0.93 | 1.08 dB |
| **LN 47°** | underfill 1.45–1.60 | **2.2** | **7.5** | 8.0 dB |

**New warning: LN faces need underfill n ≤ 1.50 or a face angle of 50° or more.** Silicon is the robust choice.

**Effect on speed (merged model, new):**
- Gen-2 ceiling loses 1.3 % per dB (14,942 → 14,746).
- **Gen-1 today loses 8.3 % (110.6 → 101.4) once extra loss reaches 1 dB.** In the merged model Gen-1 sits on a light-budget step.
- So a bare glass 45° design (2 turns ≈ 1.14 dB) would cost Gen-1 today 8.3 %. **Si faces, a mirror coat or a 2 × 67.5° turn are worth +8.3 % at Gen-1 today and about +1.4 % at the ceiling.**

### 4.2 Other angles (first pass re-checked, plus new items)

| Where | Best angle | Tolerance band | Effect | Claim range |
|---|---|---|---|---|
| Prism face (Si) | 45° | 30–60° | 0 dB with any backing | 40–80° incidence; 1–3 reflections per 90° turn |
| Prism face (glass, air/vacuum only) | ≥50° | 47–80° | 0 dB at ≥50° (path turns 80°, tilt the tower 10°) | as above |
| Two-reflection turn (glass) | 67.5° | ±1° with coolant ≤1.31 (95th pct 0.23 dB); ±3° in air | ~0 dB | as above |
| Mirror coat | any | any | 0.02–0.09 dB | any |
| TwinPath split / delay | n/a | — | delay set by length; no angle gain | any |
| Beam entry | 0° | ±1.6–3.8° for 0.5 dB | none inside the band | ±4° |
| Facet against back-reflection | 8° | 6–10° | ≤ −40 dB (APC prior art) | 4–12° |
| Latch detector incidence | 5–10° | 0–20° | ≤0.003 dB | 0–40° |
| **Tower tilt / sun-ray fan-out** (new) | ≤10° | ≤15° | extra path 1/cos θ: 1.5 % at 10°, 3.5 % at 15°, 15 % at 30°. The beam's Rayleigh range in glass is only 87 µm, so any hop over ~175 µm needs a lens or taper whatever the tilt | 0–30° |
| **Cooling-pin attack angle** | 0° (long axis along the flow) | ±10° (≥96 % of best) | merged model: +5 % cooling → **+3.9 %** ceiling, +3.4 % near. **Second method** (drag + perimeter estimate): oval 2:1 at 0° ≈ 1.2× (crude) vs 1.36× (first pass); the LBM gives 1.26–1.39× merit | aspect 1.5–4, attack 0–30° |
| Coolant branch | 37.5° per side (Murray) | — | ≤0.25 % | half-angle 20–60° |
| Vent louvres | 0° | ≤10° | 10°: +0.07 % IT; 30°: +0.85 %; 45°: +2.8 % | 0–30° (fish-scale louvres for sand/rain at 20–35°) |
| Rack inlet | straight | ±10° | ≤0.1 % | 0–30° |
| Space radiator sun angle | edge-on | ±5° (+1.3–3.4 % area) | face-on needs 1.18–1.61× area | 0–30° |
| Radiator fold | flat | ≥150° (+2 %) | 120°: +8.5 % | 120–180° |

**Fallbacks:**
- Prism: Si face → mirror coat → 2 × 67.5° glass (coolant ≤1.31) → grating turn (−5.8 % at ceiling).
- Pins: oval → teardrop or longer ellipse (§5) → straight tall channels.
- Entry: passive alignment → expanded beam → latch-error-steered micro-aligner (§1).

**Sourcing:**
- Si prisms: US fabs (Intel, GlobalFoundries, SkyWater) / allies / global.
- Dielectric mirror stacks: Si/SiO₂ or TiO₂/SiO₂ are abundant (avoid Ta₂O₅ for the abundant version); several US coating houses (A).
- LN wafers are mostly Japan and China (Shin-Etsu, Sumitomo Metal Mining), so there is no reliable US-only LN. That's another reason to prefer Si.

**Prior art:** APC facets, TIR micro-prisms, turning mirrors, oval pin fins, Murray branching and ISS radiator pointing are all known. **Value comes only from tying them to the prism/TwinPath/HoldGate methods**, plus the design rule "incidence exceeds critical angle by at least the beam half-angle plus tolerance for the actual backing index."

---

## 5. Nature shapes, egg, shells and golden ratio (project, 12:10 AM, new)

*One line: nature's packing and branching tricks mostly match what we already chose. Shell ribs on cooled walls, a longer leaf-shaped pin and leaf-vein loops help. Eggs, golden rectangles and golden angles don't, except as hulls.*

Same solvers as the shapes job (tower model, 2-D lattice-Boltzmann pins, 2-D finite-volume spreader) plus new geometry, hydraulics and shell screens. Current winners were re-run as controls in each sim.

### 5.1 Results by component

**Towers (merged model, seed 1116107; package TB/s; side-wall cooling scaled linearly, A = optimistic for ribs and spirals):**

| Footprint | Gen-1 today | Gen-2 near | Gen-2 ceiling | Verdict |
|---|---|---|---|---|
| Current choice (today rect4 / near hollow c20 / ceiling hollow c30) | 110.6 | 6,835 | 14,942 | control |
| Square | 101.4 | 5,107 | 13,025 | loses |
| **Egg / ovoid 1.3:1** | 92.2 (−17 %) | 4,570 (−33 %) | 11,747 (−21 %) | **loses** (shortest outline) |
| Egg / ovoid 2:1 | 101.4 | 4,954 | 12,632 | loses |
| **Golden rectangle 1.618:1** | 101.4 (−8 %) | 5,222 (−24 %) | 13,369 (−11 %) | **loses** to 4:1 |
| Golden² 2.618:1 | 101.4 | 5,683 | 14,352 | loses to 4:1 |
| **Scallop-shell ribbed sides, rect 4:1** (outer wall ×1.3, A) | **119.8 (+8.3 %)** | 6,374 | 14,647 | **win for Gen-1 today** (buildable now if die edges can be scalloped by plasma dicing, A) |
| Hollow c20 + ribbed (turbinate) core, inner ×1.5 | 138.2* | 6,989 (+2.2 %) | 14,942 | small win |
| Hollow c30 + ribbed core | — | 7,142 (+4.5 %) | 15,090 (+1.0 %) | small win |
| **Scallop outer + ribbed core, hollow c30** | — | **7,334 (+7.3 %)** | **15,335 (+2.6 %)** | **win (needs lab test)** |
| Hollow c30 + nautilus spiral septum, inner ×3 (upper bound) | — | 7,603 (+11 %) | 15,680 (+4.9 %) | upper bound only. The spiral's flow resistance is not modelled; a claim embodiment |

\*Hollow towers aren't in the Gen-1 "today" menu (the core needs invention #6).

**Cooling pins (2-D LBM, equal area, merit = heat at equal pumping power vs a circle):**

| Pin shape | Re 60: heat / pressure drop / **merit** | Re 150: heat / pressure drop / **merit** | Merit vs 2:1 oval (Re 60 / 150) |
|---|---|---|---|
| Circle (reference) | 1.00 / 1.00 / **1.00** | 1.00 / 1.00 / **1.00** | -21 % / -28 % |
| Ellipse 1.618:1 (golden ratio) | 1.05 / 0.71 / **1.18** | 1.02 / 0.54 / **1.25** | -7 % / -10 % |
| **Ellipse 2:1 (current winner)** | 1.08 / 0.63 / **1.26** | 1.05 / 0.43 / **1.39** | +0 % / +0 % |
| Ellipse 2.618:1 (golden²) | 1.13 / 0.55 / **1.37** | 1.11 / 0.35 / **1.57** | +9 % / +13 % |
| Ellipse 3:1 (honesty check) | 1.15 / 0.54 / **1.41** | 1.14 / 0.34 / **1.63** | +11 % / +17 % |
| Ellipse 4:1 (honesty check) | 1.21 / 0.51 / **1.52** | 1.22 / 0.30 / **1.81** | +20 % / +31 % |
| Egg 1.3:1, blunt end to flow | 1.00 / 0.83 / **1.06** | 0.97 / 0.74 / **1.08** | -16 % / -22 % |
| Egg 1.3:1, pointed end to flow | 1.03 / 0.82 / **1.10** | 1.02 / 0.70 / **1.15** | -13 % / -17 % |
| Egg-oval 2:1, blunt end to flow | 1.08 / 0.63 / **1.26** | 1.03 / 0.44 / **1.36** | -1 % / -2 % |

- **Reproduction:** the 2:1 control gives 1.26 / 1.39, the same as the shapes job ✓.
- **Honest reading:** merit keeps rising with length (1.618 → 2 → 2.618 → 3 → 4:1). **The golden numbers aren't special.** "Longer and slimmer along the flow" is what helps.
- **Eggs lose** (−13 to −22 %). An egg-oval at 2:1 equals the plain 2:1 oval.
- This 2-D, single-row, Pr 1 model doesn't capture what will stop the trend:
  - pin strength and fin efficiency (thin pins conduct less)
  - streamwise pitch in real arrays
  - clogging
- **Recommendation:** treat **2.5:1–3:1** as the likely sweet spot to test (+9 to +17 % merit over 2:1). Claim aspect 1.5–4. Run 3-D CFD before any number goes into a model.
- **Grid refinement (second method):** the 2.618:1 ellipse at D30 gives merit 1.369 vs 1.373 at D20 (converged within 0.3 %). Against the shapes job’s D30 2:1 value (1.27), it is +8 %.


**Heat spreader (2-D FV, 15 % diamond area, peak rise above coolant):**

| Pattern | Peak rise °C | vs copper | vs 8-arm star (winner) |
|---|---|---|---|
| uniform copper | 20.76 | — | +1.98 |
| **8-arm star (current winner)** | 18.78 (refined 18.86) | −1.98 | — |
| **Diatom (hex pores + 8 radial ribs)** | 18.91 (refined 18.93) | −1.85 | **+0.07 (tie, alternate)** |
| radiolarian (6 spokes + 2 rings) | 19.16 | −1.60 | +0.38 |
| nautilus golden spiral, 4 / 8 arms | 19.53 / 19.58 | −1.2 | +0.75 / +0.80 |
| sunflower phyllotaxis dots (137.5°) | 19.78 | −0.98 | +1.00 |
| fish-scale arcs | 19.79 | −0.97 | +1.01 |
| Voronoi / bone-trabecular (seeds 1116109 / 1116110) | 19.92 / 19.87 | −0.86 | +1.1 (seed spread 0.05) |
| leaf-vein, honeycomb (shapes job) | 19.71 / 20.03 | −1.05 / −0.73 | +0.9 / +1.3 |

Straight radial veins from the hot spots win. Spirals are longer paths to the same place. **The diatom pattern ties the star and is a valid alternate.**

**Light shaft beam packing (same minimum spacing, circular shaft):**

| Shaft radius / spacing | Hex | Square | Sunflower (golden angle) |
|---|---|---|---|
| 5 | **91** | 81 | 59 |
| 10 | **367** | 317 | 238 |
| 20 | **1,459** | 1,257 | 954 |

The golden angle spreads points evenly but packs **35 % fewer** beams than hex. **Hex (the current winner) is the densest.** Diatom and radiolarian lattices are hex-based, so they are the same as the winner.

**Coolant network (16 outlets, equal channel volume, zones at 1× / 4× the tree's resistance, A):**

| Network | Pumping vs equal-pipe H-tree | Imbalance | One branch clogged: worst 4 zones get |
|---|---|---|---|
| H-tree, equal pipes | 1.00 | 1.00 | **0 %** |
| **Leaf-vein / Murray-sized tree** | **0.74 / 0.90** | 1.00 | 0 % |
| **Leaf-vein Murray + cross-loops** | 0.82 / 0.93 | 1.00 | **16–28 % / 46–54 %** |

- Murray sizing cuts pumping 10–26 %, but pumping is ≤2.5 % of power, so the total saving is ≤0.65 %. Keep it as a claim alternate.
- **Cross-loops keep clogged zones alive.** This is a reliability fallback worth claiming with the latch-predicted valves, since the valves can reroute through the loops.

**Shells / hulls (steel, safety factor 1.5, buckling knock-down 0.25, A):**

| Case | Sphere R 1.5 m | Egg 1.3:1 | Cylinder R 1.4 m, ring bays 1 m |
|---|---|---|---|
| Earth vacuum case (1 atm) | 2.4 mm | 2.7 mm | 5.5 mm |
| 30 m depth | 4.1 mm | 4.7 mm | 8.5 mm |
| 100 m | 7.5 mm | 8.6 mm | 13.5 mm |
| 1,000 m | 32 mm | 37 mm | 60 mm |
| Hull steel per m³ enclosed (100 m) | 0.12 t | — | 0.15 t |

- A sphere or egg uses **20–40 % less steel per m³**. But one rack fills only **20 %** of the smallest sphere that holds it, against about 35–45 % for a cylinder (A). **Per rack, the cylinder wins** (about 0.38 vs 0.60 t of hull per m³ of rack at 100 m).
- **Egg or sphere wins only for small single-package pods**, deep sensors or edge nodes, and as an Earth vacuum case for a single device. Claim it as an embodiment.

**Golden ratio (1.618) and golden angle (137.5°), honestly:**
- As a tower or channel aspect ratio, 1.618 loses to 4:1.
- As a pin aspect, φ² ≈ 2.6 does well, but 3:1 and 4:1 do better still. It's "longer is better," not the golden number.
- The golden angle loses to hex for packing and to straight veins for spreading.
- No radiator benefit (W/m² doesn't depend on aspect).
- **Golden ratios don't help on their own.** They can be named as one value inside broader claim ranges.

**Other levels:**
- **Case:** rounded bellmouth entries are already chosen. A shell-like rounded case is negligible (<1 Pa).
- **Vents:** hex honeycomb stays. **Fish-scale overlapping louvres** cost ~0.85 % of IT at 30° but shed sand and rain: an environment option for desert and tropical.
- **Die:** dies must stay rectangular for dicing. Scalloped edges by plasma dicing are possible (A).
- **Radiator:** flat panels win. Leaf-vein heat-pipe layouts inside a flat panel could raise fin efficiency (not simulated; claim only).

### 5.2 Winners vs current winners

| Part | Current winner | Nature result | Keep |
|---|---|---|---|
| Tower | hollow 4:1 with coolant core | **+ scallop/turbinate ribbed walls** (+1–7 % Gen-2, +8 % Gen-1 today, A upper bound) | **Yes, add as an option; needs a lab test** |
| Arrangement | sun-ray (sunburst) | phyllotaxis: no gain | No (claim embodiment only) |
| Pins | oval 2:1 | longer ellipse 2.5–3:1: +9 to +17 % merit (2-D); eggs −13 to −22 %; golden ratio not special | **Yes, as the next option to test (CFD)** |
| Shaft beams | hex | sunflower −35 % | No |
| Spreader | 8-arm radial diamond strips | diatom ties; others lose | Diatom as alternate |
| Channels / manifolds | H-tree / centre-fed | **leaf-vein Murray + loops**: −7 to −18 % pumping, clog-tolerant | **Yes** (reliability) |
| Vents | hex honeycomb | fish-scale louvres for sand/rain | Environment option |
| Case / hull | box / Natick cylinder | sphere/egg for small pods and the Earth vacuum case | Embodiment |
| Radiator | flat, edge-on | no nature shape wins | No |

### 5.3 Fit / integration check (new; `results/nature/fit_check.json`)

*One line: the winners fit together. A few combinations must be avoided.*

- **Towers around the GPU (sunburst, 1 mm gaps):**
  - T4: rect4 34 first-ring sites, hollow c20 31, hollow c30 29.
  - T3: 24 / 22 / 21.
  - The models use 12 sites, so **all fit**. The hollow core only costs first-ring room above about 21 (T3) or 29 (T4) sites.
  - The ring's outer square grows from 103 to 111 mm (T4).
- **Coolant core:** 2.75 mm (c20) or 3.6 mm (c30) wide, 11–14 mm long, with flow along the tower's height. **Use axial ribs (scallop/turbinate) in the core, not pins.** Oval pins belong in the base cold plate, where flow is in-plane. At 0.2 mm pins and 4D pitch, 3–4 rows would fit across the core if pins were wanted (A).
- **Light shaft:** sits at the tower edge (shaft-to-edge), not in the core. Light-core plus coolant-core splits lose (shapes job). Hex beams fit inside the shaft.
- **Prism faces next to coolant or underfill:** Si faces only, or mirror-coated. Never bare glass 45°. LN only with underfill ≤1.50 or faces ≥50°.
- **Manifold:** an equal-path H-tree needs 2ⁿ outlets. With 24–36 towers, use 32 + centre-fed, 3-way splits, or the leaf-vein loop network (balance 1.00 in the model).
- **Spreader:** the 8-arm star or diatom sits under the GPU hot spots. The towers have their own core cooling, so there is no clash.
- **Environments:**
  - Space: sealed, no vents, flat radiator.
  - Subsea: cylinder hull with dry N₂, no vents.
  - Desert and tropical: fish-scale louvres + hex filter.
  - Air workstation: hex vents, louvres ≤10°.
  - Ribbed walls are inside the sealed package, so they work in every place.

**Fallbacks:**
- ribbed walls → plain hollow core
- leaf-vein loops → H-tree + spare valve
- diatom → 8-arm star
- egg pod → cylinder

**Sourcing:** all nature shapes are geometry. They use the same Si, Cu, diamond and steel supply as the winners, so the US-only / allies / global options are unchanged. Plasma dicing for scalloped edges: US tool makers exist (A: e.g. Plasma-Therm, US); allies: SPTS (UK), Disco (Japan).

**Prior art:**
- biomimetic leaf-vein, Murray and fractal cold plates (many papers and patents)
- TPMS or Voronoi lattice heat sinks
- elliptical and airfoil pin fins
- ribbed microchannels
- spherical pressure hulls (submersibles)
- phyllotaxis antenna arrays
- **Value only comes from combining these with the towers and latch methods.**

---

## 6. Claim suggestions (drafts for counsel; project decides)

1. **Latch-signal-driven auxiliary actuators:** a piezoelectric valve, synthetic jet or ultrasonic transducer driven ahead of a heat rise by the HoldGate latch change count / gating signal. Must be distinguished from US 2020/0049388 by the signal source.
2. **Latch-error-steered alignment:** a piezo or MEMS beam positioner whose feedback is the latch mismatch/resend count or detector photocurrent of the optical memory link.
3. **Vibration health check against the latch-predicted actuator command.**
4. **Latch-driven radiator:** in a vacuum or space build, the latch signal pre-charges a phase-change store and/or switches radiator emissivity, louvres or deployable sections ahead of load. A ceramic high-ε radiator surface is a dependent claim.
5. **Hot-tolerant towers (invention target):** towers and latches rated 95–105 °C so the radiator runs hotter. File only once there's a real means.
6. **Environment-set operating point:** coolant inlet target and package speed chosen from the site's sink temperature (radiator, sea, lake, fjord, dry or evaporative air), combined with latch-predicted heat routing.
7. **Turning element design rule:** incidence exceeds the critical angle by at least the beam half-angle plus tolerance for the backing (air, gas, vacuum, coolant, oxide, underfill). Faces of index ≥1.9 or mirror-coated; 1–3 reflections per 90° turn; incidence 40–80°.
8. **Ribbed (scalloped or turbinate) cooled walls** on the tower's outer wall and/or coolant core, with rib geometry or flow steered by the latch-predicted valves. Embodiment: a spiral (nautilus) septum.
9. **Leaf-vein branched coolant network with cross-loops**, rerouted by latch-predicted valves when a branch clogs. Murray-sized branches as a dependent claim.
10. **Elongated pins** (aspect 1.5–4, attack 0–30°), with 2.5–3:1 as the preferred test range. Golden² 2.618 can be named as one value.
11. **Range language** naming air/dry gas/vacuum paths; gas/aerogel/vacuum thermal breaks; sphere/ovoid/cylinder sealed enclosures; diatom/star spreader insert patterns; fish-scale louvres.

## 7. Risks and what still needs lab proof (add to LAB-PROOF-LIST)

- **Ribbed or spiral wall gain:** the model scales side cooling linearly with wall length. Real fin efficiency and flow sharing are unknown, so the gains are upper bounds. Needs CFD plus a test coupon.
- **Prism tolerance:** face angle σ 0.3° and backing index ranges are assumptions. Measure the real underfill index (LN risk).
- **Gen-1 today light-budget step** in the merged model (−8.3 % at 1 dB): confirm the measured link budget.
- **Radiator:** the ceramic end-of-life margin (+15 % vs +40 %) is the largest lever and is assumed. The emissivity range needed is 0.32–0.40 to 0.9.
- **Below-30 °C inlets** (sea, lake, fjord) are extrapolated.
- **Pin merit:** 2-D LBM, Pr 1, laminar. Real coolant Pr 4–7 and 3-D effects need CFD.
- **Hull numbers:** classical buckling with a 0.25 knock-down; real hulls need code design.
- **Network:** Poiseuille only, zones lumped.
- **Piezo valve:** 5 ms response and lifetime (lab-list item 72 already).
- **Micro-aligner:** bandwidth and drift with the latch error count as the sensor.

## 8. Files (all in `fresh-sim-2026-11-16/parallel-env-angles/`)

- `ENV-VACUUM-SOUND-ANGLES-REPORT.md` (this file), `MERGE-NOTES.md`, `SEEDS.md`
- `code/`:
  - copies of the main job's scripts: `acoustic_screen.py`, `vacuum_screen.py`, `radiator_screen.py`, `env_screen.py`, `angle_screen.py`, `vent_sim.py` (seed and output-dir overrides only; angle_screen has a one-line shape pass-through fix)
  - copies of the shapes job's solvers: `t3_pinfin_lbm.py`, `t4_spreader_planform.py`, `t2_geometry_screens.py`, `common.py`
  - new scripts: `ext_checks.py`, `env_rack.py`, `nature_towers.py`, `nature_towers_c30.py`, `nature_pins_lbm.py`, `nature_pins_aspect.py`, `nature_spreader.py`, `nature_geom.py`, `fit_check.py`, `run_all.sh`, `run_side.sh`
- `models/rngfix`, `models/merged`: private copies of the work models (seed override only)
- `results/<run>/…json`, `results/env_rack.json`, `results/nature/*.json`
- `logs/`
- Snapshot:
