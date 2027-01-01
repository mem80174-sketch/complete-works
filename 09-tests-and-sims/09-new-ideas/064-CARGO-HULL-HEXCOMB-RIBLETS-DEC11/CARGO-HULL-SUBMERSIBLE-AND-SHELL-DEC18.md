# Cargo Hull Dual-Mode Surface, Submersible, and Commercial Storm-Shield Shell Feasibility Report (Dec 18, 2026)

**Scope:** Strictly civilian/commercial marine cargo transport (wave-slam, storm, rogue-wave, floating-debris, and sea-ice protection). Zero military stealth, radar/IR evasion, weapons, or ITAR features.

**Model Honesty Notice:** All assumed engineering parameters are labeled `[ASSUMED]`. Surface hull baselines for Classes 1-3 are taken directly from `results_extratier_dec18.json`; Class 4 (400 m purpose-built offshore-barge submersible) uses explicitly labeled `[ASSUMED]` parametric geometry.

## 1. Hydrostatic Pressure and 20 m Rogue-Wave Attenuation

| Submergence Depth (m) | Hydrostatic Pressure (MPa) | Bar | 200 m Wave Orbital Vel. Reduction | 200 m Wave Drag Reduction | 300 m Wave Orbital Vel. Reduction | 300 m Wave Drag Reduction |
|---:|---:|---:|---:|---:|---:|---:|
| 15 | 0.151 | 1.51 | 37.6% | 61.0% | 27.0% | 46.7% |
| 25 | 0.251 | 2.51 | 54.4% | 79.2% | 40.8% | 64.9% |
| 40 | 0.402 | 4.02 | 71.5% | 91.9% | 56.7% | 81.3% |
| 60 | 0.603 | 6.03 | 84.8% | 97.7% | 71.5% | 91.9% |

Additional deep-transit pressures: 50 m = 0.503 MPa (5.03 bar), 75 m = 0.754 MPa (7.54 bar), 100 m = 1.005 MPa (10.05 bar).

## 2. Critical Submerged Stability Physics (BG > 0 Rule)

- On the surface, a container ship stays upright because waterplane inertia (`BM = I_wp / V`) adds to `KB` so `GM = KB + BM - KG > 0` even when `KG > KB`.
- **When fully submerged, the waterplane vanishes (`BM = 0`), so stability depends solely on `BG = KB_sub - KG_sub > 0`.**
- An unmodified surface container ship with tall open-deck container stacks has `KG > KB` (resulting in negative `BG` from `-2.2 m` to `-9.6 m`) and would capsize if submerged as-is.
- **Required engineering solution for submersible-capable classes:** (1) place heavy cargo and fixed/liquid keel ballast low in the double bottom, (2) keep upper dry buoyancy tanks/wings near the deck edge so `KB_sub` rises above `KG_sub` (`BG >= +0.5 m` to `+2.6 m`), and (3) use enclosed pressure-compensated wet-lock cargo bays (or hold-only cargo) rather than trying to submerge huge dry air-filled deck boxes.

## 3. Ship-Class Feasibility Matrix (Modes A, B, C, and Outer Storm-Shield Shell)

| Ship Class & Variant | Mode A: Surface | Mode B: Storm-Shelter (15-40 m) | Mode C: Deep-Ocean Transit (50-100 m) | Recommended Commercial Storm-Shield Shell |
|---|---|---|---|---|
| Class 1: Coastal Feeder (100-135 m) - Stretched 101 m | Yes (GM 0.58 m) | Conditional (semi-submersible / shallow 5-15 m storm trim only) | No (not practical) | Light retractable curved hexcomb bow/deck storm-shield fairing (optional) |
| Class 1: Coastal Feeder (100-135 m) - Enlarged 135 m | Yes (GM 2.29 m) | Yes (15-25 m storm-shelter submergence with enclosed/wet-lock cargo) | No (coastal routes too shallow) | Retractable curved hexcomb outer storm-shield shell |
| Class 2: Panamax Container Ship (200-266 m) - Stretched 204 m | Yes (GM 2.83 m) | Yes (15-40 m storm-shelter submergence) | Conditional (50-75 m deep transit variant possible, lower payload) | Retractable curved hexcomb outer storm-shield shell + optional full fairing |
| Class 2: Panamax Container Ship (200-266 m) - Enlarged 266 m | Yes (GM 1.27 m) | Yes (15-40 m storm-shelter submergence) | Conditional (50-75 m deep transit variant) | Retractable curved hexcomb outer storm-shield shell |
| Class 3: Ocean Container Ship (300-366 m) - Stretched 303 m | Yes (GM 3.39 m) | Yes (15-40 m storm-shelter submergence) | Yes (50-80 m deep-ocean transit variant with wet-lock cargo pods) | Retractable curved hexcomb storm-shield shell (surface) OR full hydrodynamic outer shell (dual-mode) |
| Class 3: Ocean Container Ship (300-366 m) - Enlarged 366 m | Yes (GM 5.75 m) | Yes (15-40 m storm-shelter submergence) | Yes (50-100 m deep-ocean transit variant with wet-lock cargo pods) | Full streamlined outer hydrodynamic shield shell (dual-mode) OR retractable deck storm-shield shell (surface) |
| Class 4: Ultra-Large Deep-Ocean Submersible Cargo Vessel (350-450 m) - Purpose-Built 400 m Offshore-Barge Submersible | Yes (GM 4.8 m) | Yes (native 15-40 m storm-shelter and transition depth) | Yes (primary design mode: 50-100 m deep-ocean transit) | Full streamlined outer hydrodynamic shield shell (permanent integrated) |

## 4. Detailed Engineering Metrics by Vessel

| Vessel | Unmod BG (m) | Redesigned BG (m) | Wet-Lock Ballast Frac | Dry-Deck Reserve Buoyancy | 25m/40m Pod Wall (mm) | 100m Pod / Full-Hull Wall (mm) | Deep Sub Drag vs Calm / Rough Surf | Shell Mass (t, % Lightship) | Shell dKG (m) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Stretched 101 m | -2.21 | +0.59 | 16.6% | 61.0% | 12.0 / 12.0 | 12.9 / 14.0 | +42.5% / +14.0% | 114.9 t (9.9%) | +0.085 |
| Enlarged 135 m | -1.79 | +0.88 | 24.0% | 62.4% | 12.0 / 12.0 | 18.5 / 20.7 | +44.7% / +15.8% | 191.0 t (8.5%) | +0.087 |
| Stretched 204 m | -2.79 | +1.19 | 20.5% | 63.6% | 12.0 / 13.6 | 21.9 / 28.0 | +41.1% / +12.9% | 441.1 t (5.4%) | +0.091 |
| Enlarged 266 m | -3.03 | +1.37 | 24.0% | 66.5% | 12.0 / 13.6 | 21.9 / 32.3 | +44.1% / +15.3% | 576.3 t (5.1%) | +0.098 |
| Stretched 303 m | -4.17 | +1.71 | 24.0% | 71.7% | 12.0 / 13.6 | 21.9 / 40.3 | +43.8% / +15.0% | 784.7 t (4.3%) | +0.088 |
| Enlarged 366 m | -3.44 | +1.95 | 24.0% | 72.3% | 12.0 / 13.6 | 21.9 / 45.7 | +44.4% / +15.5% | 1034.8 t (4.1%) | +0.093 |
| Purpose-Built 400 m Offshore-Barge Submersible | 1.56 | +2.6 | 16.0% | 34.9% | 12.0 / 13.6 | 21.9 / 42.8 | +26.5% / +1.2% | 950.4 t (1.8%) | +0.050 |

## 5. Key Takeaways and Design Tradeoffs

1. **Every ship class keeps Mode A (Surface Mode)** with the stretched/enlarged hexcomb-riblet hull, retractable waterline collar, and active extra-tier stability/ballast/air-draft control.
2. **Mode B (Shallow Storm-Shelter Submergence, 15-40 m)** is feasible on the **Enlarged Coastal Feeder (135 m, 15-25 m depth)**, **both Panamax variants (204 m and 266 m)**, **both Ocean Container Ship variants (303 m and 366 m)**, and the **Class 4 Ultra-Large Submersible (400 m)**. The narrow **Stretched 101 m Coastal Feeder** is limited to semi-submersible / deck-awash storm trim (5-15 m) unless rebuilt wider. Submerging 25-40 m eliminates free-surface wave slamming and cuts 200 m rogue-wave drag forces by 79%-92%.
3. **Mode C (Deep-Ocean Submersible Transit, 50-100 m)** is practical on **Class 4 (400 m Purpose-Built Offshore-Barge Submersible)** and **Class 3 Ocean Container Ship submersible variants (303-366 m)** using pressure-compensated wet-lock cargo bays + multi-lobe pressure pods (avoiding prohibitive 50+ mm full-hull dry pressure plates). Panamax submersible variants (204-266 m) are conditional at 50-75 m; Coastal Feeders are NOT practical for 50-100 m deep transit due to shallow coastal waters and slow speeds.
4. **Outer Commercial Storm-Shield Shell:** A retractable/folding curved hexcomb storm-shield shell adds 4.1%-5.4% to lightship mass on Panamax and Ocean hulls, 8.5%-9.9% on Coastal Feeders, and 1.8% on the 400 m purpose-built submersible (`dKG` <= +0.10 m across all hulls) while cutting lateral storm wind-heeling moment by ~50% `[ASSUMED Cd 1.10 -> 0.55]` and deflecting green-water wave slam, floating debris, and sea ice. Full streamlined hydrodynamic outer shells belong on dual-mode Ocean submersible variants and Class 4 Ultra-Large Deep-Ocean Submersible vessels.
