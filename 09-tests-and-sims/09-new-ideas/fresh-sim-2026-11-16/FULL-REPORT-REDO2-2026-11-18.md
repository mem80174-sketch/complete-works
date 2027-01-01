# REDO 2: every invention, every tier, worst / normal / best, with the counters (18 Nov 2026) (PRIVATE)

[Chat quote omitted]

## Questions that must be answered before filing (top of the list)

**F1. Core and qubits.** File the provisional now without the core and qubits, or keep inventing them first? (Nothing was filed; this has been open since the pool pass.)

**F2. Q53, new-media picks.** Of the six candidates (TS-M03, TS-M08, TS-M02, TS-M04, TS-M01, TS-M06) which do you want in your drafts, which stay trade secret and which do you drop? None is picked; none is used in any headline here.

**F3. Q74, headline case.** Which of worst, normal or best do you want a buyer to see first, and which do you plan on?

**F4. Build-today changes.** Goal: keep your build-today Gen-1 package at or above the datasheet in the worst case. Limit: it keeps 47% of paper now (the other losses are in Section 3). To beat: the worst case today, 0.9x at the Edge cell. Which of your own counters (spare lanes, known-good tile sort, laser gating, hold-until-change latch, low-loss connector, anything else of yours) go into the first build?

**F5. Export classification before any outreach.** Do you want counsel to classify Gen-1 and Gen-2 (memory feed, links, packages) under the EAR before anyone outside is contacted?

## 1. The words, logged verbatim, with dates

- **:** "?"
- **:** 
- **:** "."
- **:** "."
- **:** 
- **:** 
- **:** "Do supersolids and supergases too"
- **:** 
- **:** "."
- ** (guardrail):** anything optional-derived stays sealed; the owner gets only open problems (goal, limits, what has to be beaten); the-only results are the headline.

Standing rules in force: every result shows worst, normal and best beside the paper number; the baseline is always the-only builds; nuclear stays separate; military stays generic and held for counsel; nothing sent, filed, paid or shared; no claims or drawings touched; no catalog until all things are complete.

## 2. Method in plain words

Every tier cell is the saved paper number times the survival of the nearest saved package run (a transfer, not a re-climb). Package runs use the same saved model as the headline (it reproduces the saved TB/s within 0.6%) with the saved cooling classes only. **Worst** = every loss at its bad end at once. **Normal** = realistic expected loss. **Best** = over-capped. **With the counters** = the counters from the pool applied: low-loss connector (0.35 dB), normal contact values, 40 C inlet, pump at paper, 3% hot-spot margin, timing guard-band 0.95, post-bond repair 0.98 (spare lanes plus known-good tile sort), DRAM energy x1.10 (hold-until-change latch), laser efficiency 0.92 (gating). The counter-improved normal also takes connector 0.30 dB, DRAM energy x1.00, repair 1.00 and laser 0.95 (assumptions (A)). Public comparison: NVL72 datasheet 1,400 TB/s per 227 kW = 6.17 TB/s per kW; strongest reading 6.96; weakest 5.24 (Section 3 of the derating study lists the sources). Caveat: this compares the memory TB/s per package kW with the whole-rack power of a commercial rack, so the datasheet 'x' is a fair rule-of-thumb and not a lab-grade equivalence.

## 3. Tiers: paper, worst, normal, best, with the counters (the-only)

'x' means TB/s per kW divided by the NVL72 datasheet 6.17. Counter columns show the counters applied to the worst corner and to the normal case. Ceiling = the model's upper limit (best any combination the model allows), shown only as a limit.

| Build (the saved cell) | Paper x | Worst x | Normal x | Best x | The counters on worst x | The counters on normal x | Model ceiling x | Worst vs 3x test | Counters on worst vs 3x |
|---|---|---|---|---|---|---|---|---|---|
| Gen-1 cheapest T1 Edge | 1.4 | 0.9 | 1.17 | 1.52 | 1.18 | 1.31 | 1.54 | behind the datasheet | modest |
| Gen-1 cheapest T3 Datacentre | 3.2 | 2.05 | 2.68 | 3.48 | 2.69 | 3.00 | 3.53 | clear (2 to 3x) | clear |
| Gen-1 cheapest Value T4 | 3.4 | 2.09 | 2.84 | 3.7 | 2.84 | 3.17 | 3.79 | clear (2 to 3x) | clear |
| Gen-1 cheapest Best T4 | 3.6 | 2.21 | 3.01 | 3.91 | 3.01 | 3.35 | 4.01 | clear (2 to 3x) | vast |
| Gen-1 best-in-slot T3 Datacentre | 4.1 | 2.62 | 3.44 | 4.46 | 3.45 | 3.85 | 4.52 | clear (2 to 3x) | vast |
| Gen-1 best-in-slot Best T4 | 5.0 | 3.07 | 4.18 | 5.44 | 4.18 | 4.66 | 5.57 | vast (3x or more) | vast |
| Gen-2 cheapest T3 Datacentre | 4.8 | 2.79 | 4.01 | 5.32 | 4.03 | 4.36 | 5.47 | clear (2 to 3x) | vast |
| Gen-2 cheapest Value T4 | 7.8 | 4.54 | 6.3 | 8.56 | 6.42 | 6.98 | 9.02 | vast (3x or more) | vast |
| Gen-2 cheapest Best T4 | 8.7 | 5.07 | 7.03 | 9.55 | 7.16 | 7.78 | 10.06 | vast (3x or more) | vast |
| Gen-2 best-in-slot T1 Edge | 4.9 | 3.03 | 4.13 | 5.32 | 4.11 | 4.56 | 5.39 | vast (3x or more) | vast |
| Gen-2 best-in-slot T3 Datacentre | 13.4 | 8.27 | 11.3 | 14.55 | 11.24 | 12.48 | 14.74 | vast (3x or more) | vast |
| Gen-2 best-in-slot Value T4 | 14.0 | 8.58 | 11.63 | 15.22 | 11.76 | 12.92 | 15.40 | vast (3x or more) | vast |
| Gen-2 best-in-slot Best T4 | 16.8 | 10.3 | 13.95 | 18.26 | 14.11 | 15.51 | 18.48 | vast (3x or more) | vast |

![Chart R1](work-redo2-2026-11-18/charts/r1_tiers.png)

**Plain words per tier (worst / normal / best, with the counters on the worst case):**

- **T1 Edge:** paper 1.4x to 4.9x; worst 0.9x to 3.03x; normal 1.17x to 4.13x; best 1.52x to 5.32x; with the counters on the worst case 1.18x to 4.11x.
- **T3 Datacentre:** paper 3.2x to 13.4x; worst 2.05x to 8.27x; normal 2.68x to 11.3x; best 3.48x to 14.55x; with the counters on the worst case 2.69x to 11.24x.
- **Value T4:** paper 3.4x to 14.0x; worst 2.09x to 8.58x; normal 2.84x to 11.63x; best 3.7x to 15.22x; with the counters on the worst case 2.84x to 11.76x.
- **Best T4:** paper 3.6x to 16.8x; worst 2.21x to 10.3x; normal 3.01x to 13.95x; best 3.91x to 18.26x; with the counters on the worst case 3.01x to 14.11x.
- **T2 Workstation:** no saved cell (0 packages at its power class), so there is nothing to derate.

### 3a. C / M / P lines by generation (TB/s per kW, package level)

| Set (the saved class) | Line | Paper | Worst | Normal | Best | The counters on worst | The counters on normal |
|---|---|---|---|---|---|---|---|
| Gen-1 today | Commercial | 24.4 | 8.2 | 16.5 | 27.7 | not run | not run |
| Gen-1 today | Military (generic) | 25.7 | 10.7 | 18.3 | 28.9 | not run | not run |
| Gen-1 today | Private | 26.9 | 12.7 | 19.8 | 30.1 | 20.0 | 22.4 |
| Gen-1 near | Commercial | 37.6 | 22.3 | 30.9 | 40.9 | not run | not run |
| Gen-1 near | Military (generic) | 38.3 | 23.3 | 31.5 | 41.7 | not run | not run |
| Gen-1 near | Private | 38.7 | 23.8 | 32.4 | 42.1 | 32.3 | 36.1 |
| Gen-1 ceiling | Commercial | 39.7 | 24.8 | 33.1 | 43.2 | not run | not run |
| Gen-1 ceiling | Military (generic) | 40.1 | 25.2 | 33.5 | 43.6 | not run | not run |
| Gen-1 ceiling | Private | 40.5 | 25.6 | 33.9 | 43.9 | 33.8 | 37.9 |
| Gen-2 near | Commercial | 118 | 66.4 | 97.0 | 129 | not run | not run |
| Gen-2 near | Military (generic) | 120 | 69.7 | 99.0 | 133 | not run | not run |
| Gen-2 near | Private | 125 | 72.8 | 101 | 137 | 103 | 112 |
| Gen-2 ceiling | Commercial | 140 | 85.1 | 117 | 154 | not run | not run |
| Gen-2 ceiling | Military (generic) | 143 | 86.9 | 120 | 158 | not run | not run |
| Gen-2 ceiling | Private | 146 | 89.3 | 121 | 158 | 122 | 135 |
| Gen-2.5 (A) | Commercial | 147 | 90.8 | 123 | 161 | not run | not run |
| Gen-2.5 (A) | Military (generic) | 150 | 92.8 | 125 | 164 | not run | not run |
| Gen-2.5 (A) | Private | 152 | 93.7 | 128 | 165 | 127 | 141 |
| Gen-3 low (A) | Commercial | 182 | 112 | 151 | 199 | not run | not run |
| Gen-3 low (A) | Military (generic) | 183 | 113 | 154 | 200 | not run | not run |
| Gen-3 low (A) | Private | 186 | 116 | 156 | 200 | 156 | 173 |
| Gen-3 mid (A) | Commercial | 206 | 128 | 172 | 222 | not run | not run |
| Gen-3 mid (A) | Military (generic) | 206 | 129 | 174 | 225 | not run | not run |
| Gen-3 mid (A) | Private | 212 | 132 | 176 | 228 | 177 | 194 |
| Gen-3 high (A) | Commercial | 233 | 147 | 197 | 252 | not run | not run |
| Gen-3 high (A) | Military (generic) | 234 | 148 | 197 | 256 | not run | not run |
| Gen-3 high (A) | Private | 238 | 150 | 201 | 258 | 199 | 218 |
| Gen-4 low (A) | Commercial | 264 | 166 | 222 | 285 | not run | not run |
| Gen-4 low (A) | Military (generic) | 264 | 168 | 223 | 289 | not run | not run |
| Gen-4 low (A) | Private | 268 | 169 | 228 | 290 | 226 | 248 |
| Gen-4 high (A) | Commercial | 307 | 191 | 256 | 330 | not run | not run |
| Gen-4 high (A) | Military (generic) | 307 | 195 | 258 | 331 | not run | not run |
| Gen-4 high (A) | Private | 309 | 197 | 261 | 334 | 262 | 286 |

The M and C lines are lower than P by design (design rule), and their counters follow the same percentages as P.

### 3b. Where the loss comes from (the saved designs)

DRAM energy per bit, the timing and voltage guard-band, post-bond failures and laser or optical loss take 5% to 18% each; heat-path losses matter mainly at build-today Gen-1 (coolant inlet 11%). the counters together win back about half of the worst-case loss. The full table of single-loss effects is in the derating study (Section 6).

## 4. Gap to the model ceiling (open problems, no designs)

The ceiling is the highest TB/s per kW the model reaches when every knob the saved ranges allow is searched (the saved knob ranges and cooling classes only; structured search that combines the best single moves, up to four rounds, five objectives per set, plus 200 random full-range samples at each Gen-1 set) with every parameter at its best value. The full search covers Gen-1 and Gen-2 (the saved tier cells). Gen-2.5, Gen-3 low and Gen-3 mid (assumption sets, marked (A)) had a shorter single-objective search (normal case with counters, two rounds); Gen-3 high and both Gen-4 sets had the re-pick pass only because their search was stopped for time (they are not tier cells, so no tier number depends on them). It is an **upper limit**, not a build. The designs behind it are sealed.

| Tier cell | Normal x | Normal with the counters x | Model ceiling x | The counters as % of ceiling | Gap: ceiling / normal |
|---|---|---|---|---|---|
| Gen-1 cheapest T1 Edge | 1.17 | 1.31 | 1.54 | 85% | 1.32 |
| Gen-1 cheapest T3 Datacentre | 2.68 | 3.00 | 3.53 | 85% | 1.32 |
| Gen-1 cheapest Value T4 | 2.84 | 3.17 | 3.79 | 84% | 1.33 |
| Gen-1 cheapest Best T4 | 3.01 | 3.35 | 4.01 | 84% | 1.33 |
| Gen-1 best-in-slot T3 Datacentre | 3.44 | 3.85 | 4.52 | 85% | 1.31 |
| Gen-1 best-in-slot Best T4 | 4.18 | 4.66 | 5.57 | 84% | 1.33 |
| Gen-2 cheapest T3 Datacentre | 4.01 | 4.36 | 5.47 | 80% | 1.36 |
| Gen-2 cheapest Value T4 | 6.3 | 6.98 | 9.02 | 77% | 1.43 |
| Gen-2 cheapest Best T4 | 7.03 | 7.78 | 10.06 | 77% | 1.43 |
| Gen-2 best-in-slot T1 Edge | 4.13 | 4.56 | 5.39 | 85% | 1.31 |
| Gen-2 best-in-slot T3 Datacentre | 11.3 | 12.48 | 14.74 | 85% | 1.30 |
| Gen-2 best-in-slot Value T4 | 11.63 | 12.92 | 15.40 | 84% | 1.32 |
| Gen-2 best-in-slot Best T4 | 13.95 | 15.51 | 18.48 | 84% | 1.32 |

![Chart R2](work-redo2-2026-11-18/charts/r2_gap.png)

**Problem G1 (goal, limits, to beat).** *Goal:* close as much of the gap as the pool can. *Limits:* DRAM energy per bit, lane timing margin, optical link loss, laser efficiency, the 1.0 W/mm2 heat rule, pitch floor, pad count. *To beat:* the normal-with-counters column above. No route is suggested here.

## 5. Best at every level: the-only baseline and open problems

| Level | The-only baseline (saved) | Open problem (goal / limit / to beat) |
|---|---|---|
| 0 Part (latch cell, path pair, prism, laser, detector, colour) | HoldGate cell 0.005 pJ/b; TwinPath pair; 8.54 dB loss budget; 32 to 128 colours | Goal: lower loss per mated lane. Limit: 0.1 dB typical / 0.35 dB max public connector figures. To beat: 8.54 dB budget; worst case adds 1.0 dB (laser power x1.26). |
| 1 Lane (path pair plus latch) | 1 latch per lane, spare lanes 5% (the pick A6) | Goal: keep the tower whole after post-bond failures. Limit: failure rate (assumed 4% / 1% / 0.1%). To beat: 5% spares repair about 96% in the worst case. |
| 2 Tile (endpoint, hub) | 1.0 W/mm2 rule; 40 / 30 / 20 um pitch today / near / ceiling | Goal: more lanes per tile. Limit: pitch floor and heat rule. To beat: the saved lanes per tile. |
| 3 Column (tower) | 16 layers, 121 mm2 column, hollow core, saved shapes | Goal: higher TB/s per tower at the same heat. Limit: hot-spot flux and bond-gap resistance. To beat: saved tower TB/s per set. |
| 4 Package | the saved sets Gen-1 today to Gen-4 (Section 3a) | Goal: raise normal toward the ceiling (Section 4). Limit: Section 4 list. To beat: normal with the counters. |
| 5 Cooling, power, heat loop | the classes C1 to C7; reverse mode; heat store; radiator | Goal: hold the heat limit when the inlet or the pump is worse. Limit: pump efficiency, channel tolerance, inlet 45 C (public commercial). To beat: saved class per set. |
| 6 Tray, rack, campus | saved rack x per kW with vents; 7 packages per MW | Goal: rack TB/s per kW closer to package TB/s per kW. Limit: fibre count, vents, loop. To beat: rack column in Section 3. |
| 7 Enclosure and place | 18 places, saved loop picks and speed changes (Section 8) | Goal: keep the edge in the harshest place. Limit: inlet, radiator area, dust, salt, vacuum. To beat: place table. |

The-only versus the un-picked choices: the numbered choices C-1 to C-4 (thicker graphite wrap, optional media classes, off-package laser) stay separate with their deltas in the derating study (Section 2); none is picked. the analysis-derived options from the pool are in OPTIONS-AS-PROBLEMS as open problems.

## 6. Superfluids, supersolids, supergases: facts and open problems

Superfluid helium, Bose-Einstein condensates, supersolids and supercritical fluids are known science (prior art). Only a new use joined to the parts could be the. This section gives public facts, the limits and what has to be beaten. It does not say which use to pick.

| Item | Real lab science or speculative | Temperature limit | Maturity |
|---|---|---|---|
| He-4 superfluid (He II) | real, established | below 2.17 K | industrial (accelerator magnets, satellites); demonstrated with a superconducting qubit by immersion (Nat. Commun. 2023) |
| He-3 liquid and superfluid He-3 | real | superfluid below about 1 mK; dilution refrigerators reach about 10 mK | industrial but scarce |
| Bose-Einstein condensate, Fermi condensate | real | nanokelvin to microkelvin | lab only |
| Dipolar supersolid gas (dysprosium), 1D and 2D | real, lab | nanokelvin | lab only |
| Supersolid helium (Kim and Chan) | debated; not confirmed in solid helium | below 1 K | not established |
| Light-based supersolid (polariton condensate, Nature 2025) | real, lab demonstration | cryogenic in the sources I opened (A) | lab only |
| Exciton-polariton condensate at room temperature | real in inorganic perovskites (CsPbCl3, CsPbBr3); not in 2D hybrid perovskites | about 300 K, optically pumped; short lifetimes; relaxation bottleneck | lab only |
| Supercritical CO2 and other supercritical fluids | real, industrial | CO2 above 31.0 C and 7.38 MPa; ethane 32 C 4.87 MPa; N2O 36.4 C 7.24 MPa; xenon 16.6 C 5.84 MPa | power cycles and refrigeration in use |

**Public numbers for the problems (opened 18 Nov 2026):**

| He II heat transport | Worst | Normal | Best |
|---|---|---|---|
| Heat flux limit per cm2 of tube cross-section (NIST TN 675, +-30%) | 0.7 W/cm2 | 1.0 W/cm2 | 1.3 W/cm2 |
| Counterflow flux over 1 m, 1.9 to 1.8 K (CERN: 1.2 W/cm2, 'three orders above copper') | 0.84 W/cm2 | 1.2 W/cm2 | 1.56 W/cm2 |
| Copper bar of the same size (A) | 0.004 W/cm2 | 0.002 W/cm2 | 0.001 W/cm2 |
| Boundary (Kapitza) temperature drop at 0.1 W/cm2 (A) | 0.2 K | 0.1 K | 0.067 K |
| Electrical watts per cold watt at 1.8 K (Carnot x efficiency 0.10 / 0.18 / 0.30, A) | 1657 | 920 | 552 |
| Film creep rate per cm of rim (Daunt-Mendelssohn 7.5e-5 near 1.4 K; zero-head 5e-5) | 5e-5 cm3/s | 7.5e-5 cm3/s | 1.0e-4 cm3/s |
| Fountain pressure per mK at 1.8 K (public: 2 mm head per mK at 1.2 K to 47 mm at 2.0 K; s in A) | 43.6 Pa | 49.5 Pa | 55.3 Pa |
| He-3 price (public: about $2,500 per liter STP, about $20M per kg; US output about 1 kg per year = 7,429 L) | $3,500 per L | $2,700 per L | $2,500 per L |
| He-3 charge and cost per dilution unit (charge 50 / 30 / 10 L STP, A) | $175,000 | $81,000 | $25,000 |

**Supercritical fluid properties at the coolant temperatures (30 to 45 C, CoolProp 8.0), the baseline water at 3 atm:**

| Fluid and condition | Volumetric heat capacity MJ/m3K | Lowest thermal conductivity W/mK | Mean viscosity Pa s | Pressure needed |
|---|---|---|---|---|
| water (the baseline loop and cavity fluid) | 4.15 | 0.615 | 6.9e-04 | 0.30 MPa |
| CO2, 28 to 43 C | 3.80 | 0.035 | 3.1e-05 | 7.60 MPa |
| CO2, 30 to 45 C | 3.73 | 0.037 | 3.1e-05 | 8.00 MPa |
| CO2, 35 to 50 C | 2.57 | 0.067 | 5.5e-05 | 12.00 MPa |
| ethane, 30 to 45 C | 2.73 | 0.044 | 2.6e-05 | 5.50 MPa |
| nitrous oxide, 30 to 45 C | 4.83 | n/a (no public model) | n/a | 8.00 MPa |
| xenon, 30 to 45 C | 0.37 | n/a (no public model) | n/a | 6.50 MPa |

*Hazards (public):* ethane is flammable; nitrous oxide decomposes exothermically and supports combustion; xenon is expensive; 7 to 12 MPa is about 70 to 120 times atmospheric pressure, applied inside a 150 um cavity between thin dies (the hazard-review rule applies).

**Problem S1 (He-II / He-3 and the cold stage, open Q).** *Goal:* a cold stage or qubit fridge piece that is the. *Limits:* He II works only below 2.17 K and is flux-limited (about 1 W/cm2); the boundary resistance dominates below 2 K; helium-4 conducts poorly below about 10 mK; He-3 costs about $2,500 per liter and the US makes about 1 kg a year; dilution refrigerators and He-3 are export-controlled (Section 9). *To beat:* the saved cold-stage status: still open. No route is suggested.

**Problem S2 (heat transport with a liquid that has no viscosity).** *Goal:* move heat in any of the parts with very high effective conductivity. *Limits:* film creep (about 7.5e-5 cm3/s per cm of rim) leaks out of any non-closed container and evaporates at warm ends; the fountain effect needs a heater and a porous plug (about 40 Pa per mK at 1.8 K). *To beat:* the saved pump and cavity classes at 30 to 45 C.

**Problem S3 (supercritical fluids as coolant or in reverse mode).** *Goal:* a fluid for the cavities or the reverse-mode loop that uses a 31 to 80 C window. *Limits:* table above (pressure, hazards, the narrow heat-capacity peak); a low-temperature power cycle is limited by Carnot (about 16% at 80 C against 25 C, real cycles a fraction of that). *To beat:* water in the cavity (4.15 MJ/m3K) and the heat store.

**Problem S4 (supersolids, condensates).** *Goal:* any joined use with the light-path parts (prism, colour per layer, latch). *Limits:* nanokelvin to cryogenic for atomic and helium systems; polariton condensates are optically pumped with picosecond lifetimes at room temperature; no demonstrated wall-plug efficiency. *To beat:* the saved laser or LED source efficiency (0.20 to 0.30).

## 7. Ionization, electrolysis, dissociation, thermochemical and field effects: facts and open problems

All of these are known science; only new uses joined to the parts could be the. Numbers are public unless marked (A); no pick is made here.

| Effect | What it does | Public figure (worst / normal / best) | Hazard | Maturity |
|---|---|---|---|---|
| Ionic wind / EHD (corona) | moves air with no moving parts | local heat-transfer gain 1.3x / 2.0x / 4.2x over natural convection (public range 30 to 320%) | high voltage, ozone about 10 ppm, breakdown | lab to niche |
| Electrolysis plus fuel cell | stores energy as hydrogen | round trip 27% / 37% / 55% (Li-ion 75 to 90%) | hydrogen flammable 4 to 75% in air | industrial |
| Hot-filament / catalytic dissociation (diamond films) | atomic hydrogen for film growth | film conductivity 300 / 1000 / 1800 W/mK (A) against copper 400 | filament about 2,000 C, hydrogen | industrial for tools; the ceiling class already lists a diamond-like bond fill |
| Thermochemical store: the sodium acetate | latent heat at 58 C | 0.23 / 0.31 / 0.38 GJ/m3 | none | in the drafts |
| Salt hydrate (MgSO4 7H2O, A) | stores heat as bound water | 1.12 / 1.5 / 1.87 GJ/m3 at 150 C charge | slow kinetics | lab to pilot |
| Zeolite 13X plus water (A) | adsorption heat store | 0.35 / 0.47 / 0.58 GJ/m3 at 180 C | vacuum loop | pilot |
| Metal hydride LaNi5 / MgH2 | stores heat as hydrogen | 0.83 / 1.11 / 1.39 GJ/m3 (20 to 80 C) / 2.46 / 3.28 / 4.1 GJ/m3 (450 C, 40 to 100 bar) | hydrogen flammable | pilot |
| Ammonia cracking / synthesis (A) | stores heat as chemical energy | 1.1 / 1.47 / 1.84 GJ/m3 at 400 to 500 C | toxic, 150 to 300 bar | industrial |
| Elastocaloric (NiTi) | cooling by stress cycling | 19.2 W/cm3 (dT 12 K, 1.0 Hz) / 64.0 W/cm3 (dT 20 K, 2.0 Hz) / 168.0 W/cm3 (dT 30 K, 3.5 Hz); public device COP 1.4 to 1.8, kW-scale device 1,284 W (Nature 2025) | fatigue, 10^5 to 10^7 cycles | lab to pilot |
| Magnetocaloric (Gd, A) | cooling by field cycling | 2.4 W/cm3 (dT 2 K, 1.0 Hz) / 30.0 W/cm3 (dT 5 K, 5.0 Hz) | rare earth, magnets | niche |
| Electrocaloric (A) | cooling by field on a film | 1.2 W/cm3 (dT 1 K, 1.0 Hz) / 100.0 W/cm3 (dT 8 K, 10.0 Hz) | high field | lab |
| Thermoelectric cooling and power | Peltier and Seebeck | cooling COP at 20 K lift 1.36 / 2.66 / 4.43 (ZT 0.5 / 1 / 2); generation efficiency 70 vs 30 C 1% / 2% / 3% | none | industrial niche |
| Photochemical splitting | sunlight to hydrogen | solar-to-hydrogen 0.4% / 1% / 9.2% | hydrogen | lab to pilot |

the reference numbers for these problems: one Gen-1 tower dissipates about 512 W through a 1.21 cm2 column (424 W/cm2 at the top; the heat rule 1.0 W/mm2 = 100 W/cm2); the liquid cold plate class is about 11,000 W/m2K; the reverse-mode store is 45 to 120 C; the latch cell uses 0.005 pJ/bit.

**Problem X1 (field or chemistry effects for cooling).** *Goal:* take heat off a 512 W tower through 1.21 cm2 without exceeding the heat rule. *Limits:* flux per effect and the table above, plus COP and Carnot at the lift needed. *To beat:* the saved cavity classes C4 to C7.

**Problem X2 (power from heat or storage).** *Goal:* return power from the reverse-mode heat at 45 to 120 C, or store energy for a burst or a cold start. *Limits:* Carnot, the efficiencies above, hydrogen safety. *To beat:* the heat store (no conversion) and a battery buffer (75 to 90% round trip).

**Problem X3 (speed, bits, light).** *Goal:* any effect that raises lane rate, lowers energy per bit or improves the light source. *Limits:* ion-based memory and plasma bonding are public art. *To beat:* the lane rate, 0.005 pJ/bit latch, laser efficiency 0.20 to 0.30.

## 8. Places (the saved loop picks), three cases

Place speed and efficiency come from the saved place study (saved class per set), times the set's survival (transfer). 'x' = per kW against the datasheet 6.17. Gen-1 today and Gen-2 ceiling shown; the other sets are in the saved place files.

| Place | Gen-1 today paper x | worst x | normal x | best x | Gen-2 ceiling paper x | worst x | normal x | best x |
|---|---|---|---|---|---|---|---|---|
| E01 Baseline data centre (temperate, chiller to 30 C) | 4.2 | 2.0 | 3.1 | 4.8 | 23.1 | 14.1 | 19.2 | 25.1 |
| E02 Hot desert (dry, little water) | 3.5 | 1.7 | 2.6 | 3.9 | 22.6 | 13.9 | 18.8 | 24.6 |
| E03 Hot desert with evaporative water | 4.2 | 2.0 | 3.1 | 4.7 | 22.9 | 14.1 | 19.1 | 24.9 |
| E04 Hot humid / tropical | 3.8 | 1.8 | 2.8 | 4.2 | 22.7 | 13.9 | 18.9 | 24.7 |
| E05 Temperate | 4.0 | 1.9 | 2.9 | 4.4 | 22.9 | 14.1 | 19.0 | 24.9 |
| E06 Cold / arctic | 4.3 | 2.0 | 3.2 | 4.8 | 23.2 | 14.2 | 19.2 | 25.2 |
| E07 High altitude 3,000 m | 4.0 | 1.9 | 2.9 | 4.5 | 22.5 | 13.8 | 18.7 | 24.4 |
| E08 Underground, dry rock | 3.9 | 1.9 | 2.9 | 4.4 | 22.8 | 14.0 | 18.9 | 24.8 |
| E09 Underground with fjord or aquifer water | 4.5 | 2.1 | 3.3 | 5.1 | 23.3 | 14.3 | 19.3 | 25.3 |
| E10 Underwater, seawater subsea module | 4.6 | 2.2 | 3.4 | 5.1 | 23.4 | 14.3 | 19.4 | 25.4 |
| E11 Underwater, deep lake | 4.6 | 2.2 | 3.4 | 5.1 | 23.4 | 14.3 | 19.4 | 25.4 |
| E12 Space / orbit (radiator only, vacuum) | 3.9 | 1.8 | 2.8 | 4.3 | 23.2 | 14.2 | 19.2 | 25.2 |
| E13 Vacuum enclosure on Earth | 4.0 | 1.9 | 2.9 | 4.4 | 22.9 | 14.1 | 19.0 | 24.9 |
| E14 Pools, lakes, rivers (open water, non-subsea) | 4.5 | 2.1 | 3.3 | 5.0 | 23.5 | 14.4 | 19.5 | 25.5 |
| P01 Moon surface, equator (day and night, about 29.5 Earth days) | 3.9 | 1.8 | 2.8 | 4.3 | 23.2 | 14.2 | 19.2 | 25.2 |
| P02 Moon pole, sunlit ridge and permanently shadowed crater | 3.9 | 1.8 | 2.8 | 4.3 | 23.2 | 14.2 | 19.2 | 25.2 |
| P03 Mars surface (thin carbon-dioxide air, dust storms) | 3.9 | 1.8 | 2.8 | 4.3 | 23.2 | 14.2 | 19.2 | 25.2 |
| P04 Venus surface (737 K, 92 bar) - stated honestly, not a target | not a target | not a target | not a target | not a target | not a target | not a target | not a target | not a target |

Places with a not-a-target flag (Venus surface) are stated honestly and not derated.

## 9. Gen-1 market paths (planning only; counsel decides)

**Plain facts from public sources (opened 18 Nov 2026):**

- Exports, re-exports and in-country transfers of advanced computing items (ECCN 3A090, 4A090 and related) to entities headquartered in China, Macau or other Country Group D:5 destinations need a BIS license, even when the entity sits outside those countries (BIS guidance 31 May 2026; FAQ 17 Jun 2026). https://www.bis.gov/media/documents/bis-guidance-may-31-2026.pdf
- High-bandwidth memory is controlled as ECCN 3A090.c (Dec 2024 rule); a narrow License Exception HBM exists for qualifying US and allied exporters below 3.3 GB/s per mm2, with strict conditions, and does not cover distributors. https://www.bis.gov/regulations/ear/part-740/section-740.25/license-exception-high-bandwidth-memory-hbm
- **Renting is covered too.** A BIS interim final rule (announced 15-16 Nov 2026, effective on Federal Register publication 19 Nov 2026, comments to 19 Jan 2027) requires a license when a supplier knows chips will go to a data center giving more than 12,000,000 aggregate TPP of remote compute to or for D:5 or Macau-headquartered companies; it also adds licensing for Indonesia, Malaysia, Singapore, Thailand and Brazil (US-headquartered end users excepted with reporting) and for D:1, D:4, D:5 and the UAE; it formally rescinds the AI Diffusion Rule. https://www.fenwick.com/insights/publications/bis-announces-new-export-controls-remote-access-ai-chips ; https://www.wilmerhale.com/en/insights/client-alerts/20261117-us-government-restricts-remote-access-to-advanced-ai-chips-and-formally-rescinds-the-ai-diffusion-rule
- Cryogenic items are also controlled: ECCN 3A904 (dilution refrigerators, 600 uW at 0.1 K or less), 3A901 (cryo-CMOS), 4A906 (quantum computers) and ECCN 1C232 (helium-3 and products containing it; reasons NP and AT). https://shelton.law/ccl/e/3A904 ; https://eccnfinder.com/eccn/1c232/
- Technology and software are controlled separately; licensing or sharing drawings with a foreign person can itself be an export (deemed export). Counsel to confirm.
- Whether the Gen-1 package or its memory feed falls under 3A090 at all is **not known**; classification (a BIS classification request or counsel's self-classification) is the first step. A weaker Gen-1 is not exempt just because it is weaker: classification follows the performance thresholds.

| Path | Who | Status for planning | What it needs |
|---|---|---|---|
| P1 | US data centers and hyperscalers (sale, lease, rent) | planning path; no export license for a domestic sale | NDA, filed patents first, field-of-use limits |
| P2 | US competitors (chip or memory makers): licence or sale | planning path; domestic | NDA; counsel on deemed-export rules for foreign staff; filed patents first |
| P3 | Allies (Country Group A:5 and A:6 destinations) | planning path; license exceptions may exist; not assumed | classification first; counsel on exceptions |
| P4 | Rental or cloud service run in the US | planning path; remote-access rule applies if D:5 end users exceed 12,000,000 TPP or the buyer is D:5-headquartered | customer due diligence; license check |
| P5 | China, Macau and other D:5 destinations (sale, rental, licence) | HELD: license required; case-by-case review; may not be granted | counsel review first; no contact |
| P6 | Diversion-risk third countries (Indonesia, Malaysia, Singapore, Thailand, Brazil, UAE, D:1/D:4) | licensed for advanced chips from 19 Nov 2026 | license; reporting |

The numbers behind 'is Gen-1 attractive': on the saved designs Gen-1 is 1.4x to 5.0x on paper and 0.9x to 3.2x in the worst case against the datasheet (Section 3), so every Gen-1 cell should be treated as potentially controlled until counsel classifies it. Nothing was contacted; no outreach was made.

## 10. Three new tier axes (internal labels; catalog on hold)

36 saved builds: manufacturability {'Easiest': 12, 'Middle': 20, 'Hardest': 4}; time to build {'Fastest': 12, 'Middle': 12, 'Slowest': 12}; cost {'Cheapest': 13, 'Middle': 12, 'Most costly': 11}. The rubric is the optional (A) and the to change (Q83 to Q85 of the derating study). The full table with worst / normal / best months and package dollars is in DERATING-2026-11-18 Section 1c. The existing axes (size tiers, gens, C/M/P, US / allies / global, places) are unchanged. Sourcing (saved, FRESH-SIM section 18.4): US-only adds about 1% to 46% cost and about 10 months; global saves about 3% with high export risk; headline build $102 to $107 per TB/s (allies), $108 to $143 (US-only), $99 to $106 (global). **No catalog was built** (the 8:10 AM hold); the labels wait for it.

| Tier cell | Make | Time | Cost tier |
|---|---|---|---|
| Gen-1 cheapest T1 Edge | Easiest | Fastest (18 months) | Cheapest |
| Gen-1 cheapest T3 Datacentre | Easiest | Fastest (18 months) | Middle |
| Gen-1 cheapest Value T4 | Easiest | Fastest (18 months) | Most costly |
| Gen-1 cheapest Best T4 | Middle | Fastest (18 months) | Most costly |
| Gen-1 best-in-slot T3 Datacentre | Middle | Slowest (30 months) | Cheapest |
| Gen-1 best-in-slot Best T4 | Hardest | Slowest (30 months) | Most costly |
| Gen-2 cheapest T3 Datacentre | Easiest | Fastest (18 months) | Middle |
| Gen-2 cheapest Value T4 | Easiest | Fastest (18 months) | Middle |
| Gen-2 cheapest Best T4 | Middle | Fastest (18 months) | Most costly |
| Gen-2 best-in-slot T1 Edge | Middle | Slowest (30 months) | Cheapest |
| Gen-2 best-in-slot T3 Datacentre | Middle | Slowest (30 months) | Middle |
| Gen-2 best-in-slot Value T4 | Middle | Slowest (30 months) | Middle |
| Gen-2 best-in-slot Best T4 | Hardest | Slowest (30 months) | Most costly |

## 11. What changed versus the derating study

- Reproduced: paper and the three cases match the derating study (within 0.6% of saved paper numbers).
- Added: the counters applied (worst and normal), the model ceiling and gap per tier, place table with three cases, market paths and export flags, facts and open problems for superfluids, supersolids, supergases, ionization, electrolysis and the other effects.
- Not changed: the saved designs, the claims, the drawings, the words. Optional-derived designs and conclusions are sealed.

## 12. Checks, corrections, snapshot

Automated checks: **27 of 27 pass** (physics reference values, case ordering, combo search never below its start, random cross-check, claims files unchanged by checksum, no catalog or drawing file touched, report rules, the words logged).

| Check | What it tests | Result |
|---|---|---|
| R01 | every set x 6 cases all feasible | pass |
| R02 | worst <= counters-on-worst; normal <= counter-improved normal; worst <= normal <= best | pass |
| R03 | survival values are between 0 and 1.2 of paper | pass |
| R04 | combo search result never below its own start | pass |
| R05 | fixed-class searches stayed in the saved cooling class | pass |
| R06 | random full-range sample did not beat the search by more than 5% | pass |
| R07 | tier list has 13 saved cells | pass |
| R08 | per cell worst <= normal <= best <= 1.2 x paper | pass |
| R09 | the counters never lower the worst case | pass |
| R10 | model ceiling >= normal in every cell that has one | pass |
| R11 | verdict counts add to 13 | pass |
| R12 | tower flux 512 W / 1.21 cm2 = 423 to 424 W/cm2 | pass |
| R13 | He-3 L per kg about 7430 (gas 0.1346 kg/m3 at STP) | pass |
| R14 | CO2 critical point 304.13 K, 7.377 MPa | pass |
| R15 | He-4 critical 5.2 K | pass |
| R16 | He II counterflow ratio vs copper > 100x at 1.9 K (known: He II 1e3 to 1e4 x copper) | pass |
| R17 | claims md5 unchanged (77 files) | pass |
| R18 | no catalog or drawing file touched since start | pass |
| R19 | all 70 options-as-problems in the report | pass |
| R20 | no optional design tokens in the project-facing report | pass |
| R21 | report has MUST-ANSWER and OPTIONAL lists | pass |
| R22 | report has worst, normal and best for tiers | pass |
| R23 | no model or provider names in report | pass |
| R24 | no em dashes in report | pass |
| R25 | no unreplaced placeholder | pass |
| R26 | sealed file exists and is marked internal | pass |
| R27 | idea log has all 8 verbatim entries | pass |

Corrections found in this pass are logged as row 50 of CORRECTIONS-LOG.md (backup of the log from before this pass: backups/CORRECTIONS-LOG.md.pre-redo2-20261118-082335). Claims v9 to v11: checksum list from before the pass, all 77 files unchanged. Nothing was filed, sent, paid, published or shared; no drawings or claims were refreshed; no catalog was built.

Snapshot: (SHA-256 in the file beside it).


## 13. Question lists

### A. MUST-ANSWER before filing (open problems; the-only)

**F1. Core and qubits.** File the provisional now without the core and qubits, or keep inventing them first?

**F2. Q53, new-media picks.** Of the six candidates (TS-M03, TS-M08, TS-M02, TS-M04, TS-M01, TS-M06) which do you want in your drafts, which stay trade secret and which do you drop? None is picked.

**F3. Q74, headline case.** Which of worst, normal or best does a buyer see first, and which do you plan on?

**F4. Build-today changes.** Goal: build-today Gen-1 at or above the datasheet in the worst case. Limit: it keeps 47% of paper now. To beat: 0.9x at the Edge cell. Which of your own counters go into the first build?

**F5. Export classification before any outreach.** Do you want counsel to classify Gen-1 and Gen-2 under the EAR before anyone outside is contacted?

### B. OPTIONAL / DO LATER

**B1. New open problems from this redo (Q86 onward).**

**86. Vastly.** What multiple counts as 'vastly superior' to you (3x, 5x, 10x), and against which comparator: the datasheet, the strongest public reading, or the weakest?

**87. Edge worst case.** Goal: Gen-1 cheapest Edge at or above the datasheet in the worst case. Limit: the worst case today is 0.9x. To beat: that number. Do you want that cell sold as is, improved by your own counters, or left out of a buyer's view?

**88. Gap to ceiling.** Goal: raise normal toward the ceiling in Section 4. Limits: DRAM energy per bit, lane timing margin, link loss, laser efficiency, the heat rule. To beat: normal with your counters. Which tier do you want attacked first?

**89. Counters to fund.** Your own counters together win back about half of the worst-case loss. Which are worth their parts and test time for the first build, and in what order?

**90. Cold stage.** Goal: a cold stage or qubit-fridge piece that is yours. Limits: superfluid helium works only below 2.17 K and carries about 1 W/cm2; helium-3 costs about $2,500 per liter and is export-controlled. To beat: the open status. What would you want it to do first?

**91. Superfluid film and fountain.** Goal: a joined use of film creep or the fountain effect with one of your parts. Limits: creep escapes any open container; the fountain needs a heater and a porous plug. To beat: your saved pump and cavity classes. Worth a lab test?

**92. Supercritical fluids.** Goal: a fluid for your cavities or reverse mode in the 31 to 80 C window. Limits: 7 to 12 MPa inside a 150 um cavity, narrow heat-capacity peak, hazards. To beat: water in your cavity and your heat store. Studied or dropped?

**93. Condensates and supersolids.** Goal: a joined use with your light-path parts. Limits: nanokelvin to cryogenic, or optically pumped with picosecond life at room temperature. To beat: your laser or LED efficiency. Keep, test or drop?

**94. Ionization and plasma.** Goal: any use for cooling, bonding or speed. Limits: ozone about 10 ppm, high voltage, local gain only. To beat: your cold plate and your pitch rule. Which job, if any?

**95. Electrolysis and hydrogen.** Goal: storage or power for a burst, a cold start or a place with no grid. Limits: round trip 27 to 45% against a battery's 75 to 90%; hydrogen is flammable. To beat: your battery buffer and heat store. Kept for places only?

**96. Thermochemical stores and pumps.** Goal: more heat per liter in the 45 to 120 C band. Limits: 0.2 to 2 GJ/m3 across candidates, slow kinetics, gas loops. To beat: 0.3 GJ/m3 for your sodium acetate store. Is a denser store worth a gas loop?

**97. Caloric and thermoelectric.** Goal: remove 512 W from a 1.21 cm2 column or return power from 45 to 120 C. Limits: W/cm3, COP, ZT, Carnot (Section 7). To beat: your cavity classes and your heat store. Any job for these?

**98. Gen-1 first market path.** Which first: sale, licence or rental, and to whom among P1 to P4? China and other restricted destinations stay held for counsel.

**99. Rental model.** Do you want a US-only rental (remote access) as a first path, given the 19 Nov 2026 rule?

**100. Places to lead with.** Which two or three of the 18 places do you want promoted first?

**101. Sealed file.** Do you want the optional sealed conclusions opened to counsel only, to you after you have answered, or never?

**B2. The 70 options as open problems (P-001 to P-070; each is yours to solve, no answers given).**


#### A. Sizes, steps and build rules

**P-001.** The jump in speed between the workstation tier and the datacentre tier is far bigger than any other step on your ladder. What would you do about the empty space between them?

**P-002.** Your smallest named product is still much bigger than a single light lane on one tower. What should exist below it, and what would it be allowed to use for cooling?

**P-003.** The best way to cool and run the stack is different in a cold place, a hot place, space, under the sea and underground. How would you let each place have its own best setting instead of one setting for all?

**P-004.** Above your best build there is a gap where only the strongest cooling reaches the widest builds. What, if anything, belongs on the step above 'best', and what would it need that does not exist yet?

**P-005.** Your projections for the later generations come in low, middle and high versions with no names. Should those steps be named, and what should a buyer be told each one means?

**P-006.** Today the three lines (commercial, military, private) share one endpoint area, sized for the best line. The slower lines may carry area they do not need. How would you size the endpoint area for each line?

**P-007.** Tiles come in one size. Small builds waste a large share of their tile area on round-up. How would you size tiles so small builds waste less, and what does that do to how tiles are tested?

**P-008.** The hollow core in the tower can be sized in many ways, and the slot it must fit is fixed. How would you choose the core size so nothing in the slot is left empty?

**P-009.** There are several places a latch can sit, and each costs a different amount of speed, heat and ruggedness. How would you lay out the latch levels so a buyer can pick one?

**P-010.** A laser gate per lane is the simplest, but it is the most parts. How many lanes should share one gate, and what would you measure to find out?

**P-011.** The area for spare lanes is not charged anywhere in the saved builds, and some builds would need more area if it were. How should spare lanes be counted, and how many of them should each line carry?

**P-012.** Towers along a die edge are all turned the same way, and the leftover edge length goes unused. How would you turn the towers along an edge to use more of it?


#### B. Media, places and heat-path materials

**P-013.** The cooling classes in the saved builds are assumed numbers, not numbers built from named materials. How would you want each class to be defined, and by what?

**P-014.** You mentioned plant and animal materials. Which of them, if any, should be a named family of pastes, waxes, fats and fibres, and what would one family have to do for your tower?

**P-015.** The coolant in the cavity has to be safe for your parts and for people. Is there a plant-derived liquid that could do the job, and how would you know?

**P-016.** A moving liquid metal could carry heat out of the cavity if something moved it with no moving parts. What would move it, and what would stop it from harming the stack?

**P-017.** When the stack gates off and on, heat comes in bursts. What could soak up a burst and give it back later, and how big would it have to be?

**P-018.** A module on the Moon has no air to carry heat away. What, in or around it, could help hold or move heat there?

**P-019.** A shock or an earthquake hits the stack in all directions. What could soften it without adding heat or touching the light path?

**P-020.** In places that corrode things, one leak or a bit of moisture ends a part. What rule would you set for sealing and drying a case?

**P-021.** At the bottom of the sea the case is crushed from outside. How would you balance pressure without letting water near the optics?

**P-022.** Starting cold needs heat before the stack can run. Where would that heat come from, and how little could be stored to execute the step?

**P-023.** Each place has its own medium and role for cooling. How would you want each place described so the same part works in all of them?

**P-024.** Ten hard places (Moon, Mars, corrosion, dust, deep sea, radiation, shock, cold start and more) each have a unique problem. What should be written down first for each?


#### C. Rotating parts, keys, locks and clocks

**P-025.** Two spinning parts can overlap in plan without touching, if they sit at different heights. What could such an overlap carry that a fixed part cannot?

**P-026.** The space freed when the fan is removed has nothing in it. What could turn in that space to move heat from the hot side to a cooler side?

**P-027.** A pump for the coolant could use several turning parts at once. What would drive it, and how would you keep the flow steady when the drive is not?

**P-028.** Shutters and cyclers need a gate that opens at set times. What would set the opening and what would hold it between steps?

**P-029.** Slow parts like pumps and shutters need a time reference slower than the core. What could be that reference, and how steady must it be?

**P-030.** Pump and shutter timing could follow a fixed schedule. How would you write the schedule down, and how would it change with load?

**P-031.** Turning parts push back on their mount. In space or under shock that push can matter. What would you do about it?

**P-032.** Two turning parts could pass motion without touching. What would let them do that, and how much could they pass?

**P-033.** Anything that turns for years wears out where it touches. What would carry the turning part with nothing touching?

**P-034.** The set of turning parts could itself be carried and turned. Does that help any job, and which?

**P-035.** Space has no air and a radiator that has to turn. What would join a turning radiator to the loop, and what would move heat between loops there?

**P-036.** Some variants need to be locked, tamper-evident or accessible only to some people. How many levels of access should exist, and who holds each?


#### D. New-material families (the new-media step)

**P-037.** Your magnets and your organic materials could meet inside a paste or gel on the tower top. What would you want that mixture to do, and how would you tell it did?

**P-038.** A layer can be a good conductor of heat and clear to light at once only with great care. What would you put in the same layer to do both?

**P-039.** The same liquid could carry coolant and light through the hollow core. What would that liquid be, and how would you keep the light path clean?

**P-040.** A gate and a rotor joint could both be closed by a magnet acting on the material between them. What material, and what would it close against?

**P-041.** A heat store could sit inside a scaffold of another material. What goes in the store, what holds it, and what has to be true after a thousand cycles?

**P-042.** Fibres in ice or in a wax store could change how it behaves. Which fibre, which fill, and what would you want it to do under load?

**P-043.** Covers and fills could be made of natural fill in an aerogel or foam. What would you want from the combination that neither has alone?

**P-044.** A paste could act like a switch if its state changed with something you control. What would change it, and what would it switch?

**P-045.** Mixed gases could fill a sealed space. What would you want a gas mix to do there?

**P-046.** A powder could damp a vibration. Which powder, in what cell, and how would you test that it did?


#### E. Heat-path and cooling-medium options from the media pass

**P-047.** The side of the tower holds heat in. How would you get more of it out, and how much room does the side give you?

**P-048.** The film between the tower top and the lid limits how much heat leaves. What would you want in that film to lower its resistance without raising its cost?

**P-049.** A paste could be made to conduct better along one direction. What would you use to line it up, and how would you know it stayed lined up?

**P-050.** The coolant in the cavity may boil for a big gain, but today the fluids that work best are toxic or flammable. What would you want from a boiling coolant that is safe?

**P-051.** A single-phase liquid in the cavity is safe but weaker. What would you do with a plain liquid to make up the difference?

**P-052.** A store that soaks up heat should be small, cheap and reusable. What would it be made of, and how would it be held?

**P-053.** Cold start and reverse mode need heat on demand. What would make that heat, and how would you keep it from leaking while it waits?

**P-054.** The wrap around the tower carries heat to the plate, but the metals that conduct best are costly or heavy. What could carry heat cheaply and lightly?


#### F. Ideas taken from nature (trees, roots, plants, helices)

**P-055.** The coolant has to reach many places from one pipe. How would you split the flow so the pump works less and no place starves?

**P-056.** If one column or one channel fails, the rest should keep running. How would you lay out channels so a break does not starve the others, without using much more length?

**P-057.** Openings or emitters laid out on a regular grid make unwanted copies of the beam. How would you place them to avoid that?

**P-058.** The slow path in TwinPath needs a lot of path length in a little area. How would you fit that length in, and what would it do to the loss?

**P-059.** A pressure wall made of wound fibre can be thin if wound the right way. How would you wind a pipe or hose wall under pressure?

**P-060.** Reverse mode and the flood gate need something that triggers with no power. What would trigger them by temperature alone?

**P-061.** Power to the tower loses heat in the lines. How would you shape the lines so the same copper loses less?

**P-062.** Coolant hoses in the freed fan space must not collapse when bent or squeezed. How would you build one that does not?

**P-063.** A tether between moving parts has to flex without breaking and without taking much force. How would you build one?

**P-064.** A solid heat carrier has to be moved in a tight space. What would move it, and at what angle or pitch?

**P-065.** A layer could pick out one colour of light and pass the rest. What kind of layer could do that in your stack?

**P-066.** Covers and shells could be grown or shaped from living or natural material. What would you want from one that other covers do not give?


#### G. Options raised while testing losses (derating study)

**P-067.** The first cooling measures work in the paper numbers but lose most of their gain in the worst case. What would you change in the heat path to keep it?

**P-068.** The cavity coolant may not flow as well as the paper numbers assume. What would you do to protect heat removal when the pump or channel is worse than planned?

**P-069.** The light source sits on the package and adds heat there. What would you do to keep it from heating the stack, and what would you lose?

**P-070.** Some losses show up only in the worst corner. Which of them would you design out, which would you test for, and which would you accept?

**B3. Earlier lists still open.** Q1 to Q73 (pool pass and before) and Q74 to Q85 (derating study) remain open unless answered; they are in the earlier reports and are not repeated here.

Private; not a filing; not legal advice. Public figures cited above were opened 18 Nov 2026. Files: `work-redo2-2026-11-18/` (scripts, results, charts).
