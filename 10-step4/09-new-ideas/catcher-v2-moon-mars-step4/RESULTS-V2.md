# Catcher v2 (#452): Split Arched Semidome/Bowl Starship Catcher, Orbital Self-Deploy, Solar Tanker & Mini-Lander (Moon + Mars) - Step 4 Results

- **Date:** Tuesday, December 22, 2026 (America/Los_Angeles, PT)
- **Sole Inventor:** the project (100% attribution; private, unfiled)
- **Master Row:** **#452** (INV452; v1 - + Catcher v2 live additions - + sketch project-SKETCH-.jpg)
- **Status:** Private / Unfiled. Nothing has been filed, submitted, sent, paid, or published.
- **Honest Physics & Conservation Notice:** Strict first-order physics (conservation of mass, momentum, energy, and Tsiolkovsky rocket equation) enforced across all 7 simulation modules (**19/19 PASS**; worst/middle/best cases; zero invented numbers, zero over-unity). Three hard physical limits surfaced honestly:
  1. **Arch-spread thrust:** A 26 deg outward-arched split semidome has marginal pure-friction slide margin on Mars (SF_slide = 0.72-1.13), so **angled helical regolith augers** (and/or optional base tension tie-cables) are mandatory (SF_spread = 2.83-13.08 Mars; 5.24-26.12 Moon).
  2. **Solo 1-ship Mars surface-to-Earth direct return wall :** Carrying 405-525 t of return propellant down through Mars thin air triples entry mass to 630-810 t, driving landing dV to 1,400-1,850 m/s and leaving a large propellant deficit from LEO. **Mars Orbit Rendezvous (MOR) 2-ship Trip-1** (Ship 1 + Solar Orbital Tanker) and **Moon Solo Trip-1** both pass cleanly.
  3. **Strict conservation of mass on Solar Tanker & Mini-Lander (-):** Solar power converts delivered feedstock (H2O / CO2) into fuel and cannot create fuel from vacuum. Mars dry-surface ice haul without a surface fuel plant is strictly net-negative (-31.0 to -38.2 t), whereas **Moon polar-ice hydrolox shuttle (+3.73 to +8.95 t net/trip)**, **Mars Catcher v2 ISRU-base shuttle (+13.67 to +21.39 t net/trip)**, and **Phobos/Deimos low-g hopper (+17.90 to +29.35 t, 90-98% net return)** are strongly net-positive.
- **Syldrun Policy :** Excluded from commercial/filing headline models and buyer savings until built; tracked only as standing internal audit pointer (HSYLCTL1 score with #452: **1.786**).

---

## 1. Run Counts & Hub-Fair Scorer Audit

| Metric | Value |
|---|---|
| Total Items Combined (Day 1 to Now) | **3,111** |
| Directed Two-Way Pairs Evaluated | **9,675,210** (0 skipped) |
| Master Rows Covered | **#001 - #452** (446 unique rows) |
| Verbatim Words Master Entries Audited | **7,530** (0 missed; 7 new v2 msgs -) |
| Hub-Fair Top-10 Concentration | **0.1348** (old sqrt: 0.3471) |
| Max Single-Item Top-10 Hub Share | **24.27%** (flagged >40%: **0**) |
| Honest-Physics Unit Tests | **19/19 PASS** |

---

## 2. Split Arched Semidome/Bowl Geometry (+ Sketch)

| Topology | Base R (m) | Plume Clr (m) | Outer Heat Cut | Mars Fric SF | Mars Auger SF | Moon Auger SF | Dock Rel | Cargo Gap (m) | Hex Tiles (kg) |
|---|---|---|---|---|---|---|---|---|---|
| **2-Half Split (6 pods)** | 13.67 | 7.94 | **66.6%** | 0.92 | **7.11** | **14.1** | **94.1%** | **10.46** | **571.9** (464 tiles) |
| **3-Third Split (6 pods)** | 13.67 | 7.94 | **66.6%** | 0.92 | **7.11** | **14.1** | **95.6%** | **7.08** | **571.9** (464 tiles) |
| Open-C (7 pods) | 7.91 | 2.18 | 29.2% | 2.55 | 22.53 | 45.08 | 91.3% | 15.28 | 710.5 (576 tiles) |
| Closed Ring (10 pods) | 7.25 | 1.52 | 21.8% | 3.2 | 39.01 | 79.42 | 80.8% | 0.0 | 1218.0 (988 tiles) |

---

## 3. Optional Ground Hexpad: Mars vs Moon 

| Case | Mars Legs q (kPa) | Mars Catcher q (kPa) | Mars Drop | Mars No-Pad OK? | Moon Legs q (kPa) | Moon Catcher q (kPa) | Moon Drop | Moon Single OK? |
|---|---|---|---|---|---|---|---|---|
| Worst (17.0 m) | 663.3 | 42.6 | **15.6x** | YES | 109.3 | 4.07 | **26.9x** | YES |
| Middle (18.5 m) | 360.2 | 17.4 | **20.7x** | **YES** | 58.7 | 1.74 | **33.7x** | **YES** |
| Best (20.0 m) | 203.3 | 7.3 | **27.7x** | **YES** | 33.1 | 0.8 | **41.4x** | **YES** |

---

## 4. Mars & Moon End-to-End Missions (-)

### 4A. Mars Mission (Orbital Self-Deploy + Honest  Check + MOR 2-Ship)
| Metric | Worst | Middle | Best |
|---|---|---|---|
| Catcher v2 6-Pod Manifest (t / % bay vol) | 29.7 t / 33.7% | **24.3 t / 29.6%** | 19.5 t / 26.0% |
| Remaining 2/3 Bay Aux Propellant Cap (t) | 451.2 t | 479.1 t | 503.6 t |
| Moon Slingshot dV Savings (m/s) | 180.0 | 280.0 | 400.0 |
| Solo 1-Ship Mars->Earth Entry Mass (t) | 1048.7 t | **789.8 t** | 630.4 t |
| Solo 1-Ship Direct Return Feasible? | NO (deficit 446.4 t) | **NO (deficit 121.2 t)** | YES |
| MOR 2-Ship Trip-1 Ascent Prop (t) | 245.9 t | **198.1 t** | 166.3 t |
| MOR 2-Ship Trip-1 Feasible? (TEI from Solar Tanker) | YES (101.3 t TEI) | **YES (79.5 t TEI)** | **YES (64.7 t TEI)** |

### 4B. Moon Mission (Single Lunar Starship Solo Trip-1 Round-Trip)
| Metric | Worst | Middle | Best |
|---|---|---|---|
| Pure-Retro Catcher v2 (6 pods LLO mass) | 21.48 t | **16.41 t** | 12.56 t |
| Ship Descent Prop (LLO -> Catcher v2) | 234.3 t | 176.3 t | 137.7 t |
| Ship Ascent Prop (Catcher v2 -> LLO) | 108.7 t | 87.7 t | 74.3 t |
| Optional TEI Prop (LLO -> Earth) | 35.4 t | 28.7 t | 24.1 t |
| Total Solo Round-Trip Prop (% of 1,200 t tank) | 378.4 t (31.5%) | **292.7 t (24.4%)** | 236.1 t (19.7%) |
| Solo 1-Ship Trip-1 Round-Trip Feasible? | **YES** | **YES** | **YES** |

---

## 5. Solar-Powered Permanent Orbital Tanker  & Feedstock Mini-Lander Shuttle 

### 5A. Solar Orbital Tanker / Depot (ZBO Cryocoolers + Onboard Processor + EP Station-Keeping)
| Orbit & Case | Avg Solar (kW) | ZBO Cryo (kW) | 0% Boil-Off? | Surplus (kW) | Hydrolox (t/yr) | Methalox (t/yr) | Tier P HelioMesh (t/yr) | EP SK (t/yr) |
|---|---|---|---|---|---|---|---|---|
| Mars Orbit (Worst) | 23.6 | 26.7 | Needs +35% array | 0.0 | 0.0 | 0.0 | 37.3 | 1.15 |
| **Mars Orbit (Mid)** | **43.3** | **12.1** | **YES** | **27.2** | **41.1** | **18.6** | **107.5** | 0.51 |
| Mars Orbit (Best) | 74.0 | 5.5 | YES | 64.5 | 104.6 | 50.4 | 224.1 | 0.24 |
| **Lunar Orbit (Mid)** | **99.9** | **12.1** | **YES** | **83.8** | **126.6** | **57.4** | **262.5** | 0.51 |
| Lunar Orbit (Best) | 170.8 | 5.5 | YES | 161.2 | 261.5 | 126.1 | 526.7 | 0.24 |

### 5B. Reusable Feedstock-Harvester Mini-Lander Shuttle 
| Shuttle Mode | Worst Net/Trip | Middle Net/Trip | Best Net/Trip | Honest Physics Verdict |
|---|---|---|---|---|
| **Moon Polar Ice (Hydrolox, no surface plant)** | -2.36 t | **+3.73 t (+9.3%)** | **+8.95 t (+18.7%)** | **NET POSITIVE** at Isp >= 450 s |
| Moon Polar Ice (Methalox, no surface plant) | -14.07 t | -9.11 t | -5.32 t | Net-negative unless surface-refueled |
| **Moon Polar Ice (Surface-Refueled)** | +29.24 t | **+37.88 t** | +46.23 t | **HUGE NET POSITIVE** |
| Mars Dry-Surface Ice Haul (no surface plant) | -38.16 t | -33.64 t | -30.97 t | **STRICTLY NET NEGATIVE** (deep 3.95 km/s well) |
| **Mars Catcher v2 ISRU-Base Shuttle** | +13.67 t | **+17.11 t** | +21.39 t | **STRONG NET POSITIVE** |
| **Phobos / Deimos Low-g Hopper (<20 m/s esc)** | +17.9 t (89.5%) | **+23.75 t (95.0%)** | +29.35 t (97.8%) | **HIGHEST NET RETURN** (if hydrated regolith present) |

---

## 6. Fleet Economics: Landing Legs vs Catcher v2 (1, 10, 100 Ships)
| Case | Leg Tax/Ship | Mars Breakeven | Mars Net Saved (1 / 10 / 100 ships) | Moon Breakeven | Moon Net Saved (1 / 10 / 100 ships) |
|---|---|---|---|---|---|
| Worst | 3.5 t | 8.5 ships | -26.2 / +5.3 / **+320.3 t** | 6.5 ships | -19.3 / +12.2 / **+327.2 t** |
| **Middle** | **4.5 t** | **5.4 ships** | -19.8 / **+20.7** / **+425.7 t** | **4.1 ships** | -14.1 / **+26.4** / **+431.4 t** |
| Best | 6.0 t | 3.2 ships | -13.5 / +40.5 / **+580.5 t** | 2.5 ships | -9.0 / +45.0 / **+585.0 t** |

---

## 7. Top Portfolio Combinations with #452 (Hub-Fair, Syldrun Excluded from Commercial Headlines)

### 7A. Top Master Rows by Two-Way Hub-Fair Score
| Row | Score | Master Description |
|---|---|---|
| #395 | 2.030 | OUTSIDE + INSIDE SHAPE TESTS (dedicated; were supposed to already be in): (a) PHOTO shape (shape only; the co |
| #397 | 1.960 | STANDING RULES FOR EVERY LATER RUN (-; bundled as one row so the rules are in the master the full run reads) |
| #394 | 1.949 | SUBMARINE-SHIP HYBRID, SURFACE OR SUBSURFACE, TO SHELTER THE STORM:  on  |
| #396 | 1.923 | the FUELS, BATTERIES AND ENERGY CONVERSION: INDEX + DERIVED INPUT (they are NOT gone; this row only points to the existi |
| #386 | 1.919 | SELF-REFILLING / SELF-RESHAPING WIDE-AND-THIN LANES, using a FIXED SHAPER THAT SWITCHES CHANNEL WIDTH: apply the "fillin |
| #167 | 1.909 | Canals, plumbing, and traps as a fluid system that pumps the wire, hose, or cable and also provides cooling; fill, push, |
| #163 | 1.897 | Compressible spring- or VVV-shaped channel (hose / wire / cable analog) that can be squeezed to slow, stop, or increase  |
| #191 | 1.897 | Energy-per-bit right-sizing: , never extra for heat i |
| #238 | 1.874 | A nested conversion core: an outer glass  the best materials, plus an inner core th |
| #269 | 1.871 | BATTERIES, every type: each type usable as the-power store (chosen per role by the control layer); the battery pack  |
| #194 | 1.867 | Apply already-logged artillery / rifle-volley / machine-gun delivery to path throughput and to SerDes, DAC, and ADC (t23 |
| #162 | 1.856 | Central circulate-and-exit pathway hub: an octagon or whatever size or shape is best, that takes incoming traffic, lets  |

### 7B. Top Functional Aerospace / Robotics / Energy Synergies
| Row | Score | Synergy Role with Catcher v2 |
|---|---|---|
| #317 | 2.067 | SEE-THROUGH + LOW-HEAT CRAFT AND ADAPTIVE SKINS (civilian side open): " |
| #153 | 1.994 | Container-as-rack / volumetric fill (and  folded in): today a container is pretty much the coo |
| #394 | 1.949 | SUBMARINE-SHIP HYBRID, SURFACE OR SUBSURFACE, TO SHELTER THE STORM:  driv |
| #396 | 1.923 | the FUELS, BATTERIES AND ENERGY CONVERSION: INDEX + DERIVED INPUT (they are NOT gone; this row only points to the e |
| #386 | 1.919 | SELF-REFILLING / SELF-RESHAPING WIDE-AND-THIN LANES, using a FIXED SHAPER THAT SWITCHES CHANNEL WIDTH: apply the "f |
| #152 | 1.905 | Optimal-shape rack and box / container redesign, enabled by the gravity / aqueduct plumbing of #151 and by #146 plu |
| #285 | 1.852 | EYE-LIKE SENSING of all kinds: compound arrays (wide view, no moving parts), mantis-shrimp polarization/multi-band  |
| #451 | 1.725 | CLOSED-LOOP COAL-STACK & SUB-FURNACE REFINERY RETROFIT (FILED US Prov 64/227,083 (2026-12-22), private; 100% project |
| #248 | 1.712 | A pin-periscope measuring probe for loss and the rest, with the scope 360 degrees or the best sizes and shapes, use |
| #404 | 1.712 | WATER-SIDE BUILDING RETROFITS = PN-7 (packet JX-PPA-029; this row only POINTS to the packet title and the yes, no n |
| #250 | 1.664 | Radio waves used for the core, or the converter ('convertor' in the typo-accurate words), or both (typo-accu |
| #379 | 1.595 | HEAT-ACTIVATED SPLIT CELLS: use the heat the things already waste to switch a material on so it makes or releases e |

---

## 8. Three Build Tiers (Multiple Options per Tier, Moon + Mars)

- **Tier C (Commercial Baseline - Fastest Deployment, Lowest Cost):**
  - **C1 (Mars 2-Half Split Arch):** 6 pods (2x135 deg outward arch, 24.3 t), angled helical augers, 464 clip-on Starship hex tiles (~572 kg), no ground hexpad, single-Starship orbital self-deploy.
  - **C2 (Mars 3-Third Split Arch):** 6 pods (3x90 deg, 95.6% dock reliability, 3 cargo corridors), zero loop-closure tolerance risk.
  - **C3 (Moon Solo Trip-1 HLS Pad):** 6 pure-retro lunar pods (18.6 t LLO), enables single Lunar Starship orbital drop-and-catch + solo Trip-1 liftoff back to LLO/Earth.
- **Tier M (Middle / Military / Mission-Critical Reusable Hub):**
  - **M1 (Mars MOR 2-Ship Trip-1 Zero-ISRU Architecture):** Ship 1 orbital self-deploy Catcher v2 + ascent back to LMO + Ship 2 Solar ZBO Orbital Tanker (0% boil-off) for immediate Trip-1 Earth return without waiting for surface ISRU.
  - **M2 (Moon Polar-Ice Hydrolox Mini-Lander + Solar Depot):** Hydrolox mini-lander shuttle (+3.7 to +9.0 t net/cycle, or +29 to +46 t with surface electrolyzer) feeding the permanent Lunar solar ZBO depot.
  - **M3 (High-Cycle Pad + Optional Snap-On/Sintered Hexpad):** Adds modular interlocking ceramic/basalt hexpad for 5+ Lunar vacuum flights and full-thrust Mars return launches.
- **Tier P (Private / Top-End Best Planetary & Orbital Fuel-Hub Ecosystem):**
  - **P1 (HelioMesh #025 Solar Orbital Refinery Depot):** 4x HelioMesh solar array powering 80-220 t/yr orbital methalox/hydrolox synthesis from Phobos/Deimos hopper (90-98% net return) or Lunar polar ice + electric station-keeping for 10-20 yr depot life.
  - **P2 (Mars Catcher v2 ISRU Base + Orbital Shuttle Loop):** Surface ISRU-refueled mini-lander (+13.7 to +21.4 t net/flight) continuously restocking the Mars orbital solar depot.
  - **P3 (Full Portfolio Integration):** Integrates #317 low-heat adaptive skins, #152/#153 volumetric container cargo bays, #285 wide-field optical catch beacons, #386 self-reshaping umbilical/loading lanes, and #394 resilient storm/dust-sheltered habitats.

---

## 9. Hub-Fair Top-10 Concentration Table
| Hub ID | Top-10 Share | Description |
|---|---|---|
| INV317 | 24.27% | SEE-THROUGH + LOW-HEAT CRAFT AND ADAPTIVE SKINS (civilian side open): "use my thin |
| INV275 | 17.33% | SYLDRUN BAIT / DECEPTION LAYER: baits with no legitimate use placed all over the invention |
| PCONRACK1 | 13.05% | row#153 Container-as-rack / volumetric fill (and  folded in): today a |
| HCONRACK1 | 12.95% | row#153 Container-as-rack / volumetric fill (and  folded in): today a |
| INV153 | 12.79% | Container-as-rack / volumetric fill (and  folded in): today a contain |
| HSYSCOOL1 | 11.89% | the system-wide distributed cooling network : build the cooling so it runs through |
| INV396 | 11.31% | the FUELS, BATTERIES AND ENERGY CONVERSION: INDEX + DERIVED INPUT (they are NOT gone; this |
| HSEASTATE1 | 11.19% | public sea-state table (e.g. WMO sea-state code) as worst/middle/best inputs shared by #39 |
| INV452 | 10.54% | PRE-DEPLOYED MODULAR MESH-WEAVE MARS/LUNAR STARSHIP CATCH-CRADLE & UNLOADING PAD (Unfiled, |
| HSPILL2 | 9.45% | compute campus #3/#6 firmed by two-store pack, waste heat to #295 farm  compute co |
