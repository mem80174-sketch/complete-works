## 24. Angle sweep (project, 11:08 PM)

**In plain words:** we tried changing angles everywhere they matter.
- **Two angle changes help a lot:** the prism turn (choose the right face angle, number of bounces or face material, or the light can leak out) and the angle the coolant meets the cooling pins.
- **The rest change things by well under 1 %.** They are still worth naming as ranges in the claims.

*the idea (11:08 PM, 16 Nov 2026, logged in the decisions log). Specific angles below are implementation options. Inventorship is for counsel.*

**How it was checked.**
- **Script:** `sims/angle_screen.py` → `results/angle_screen.json`.
- **Optics:** exact Fresnel / total-internal-reflection (TIR) equations, averaged over the real spread of a light beam (Gaussian beam, 1.31 µm). We used a 5 µm beam straight out of a waveguide and a 20 µm expanded beam.
- **Feeding the chip model:** every optical loss or cooling change was fed into the RNG-fixed tower model.
- **Loss → speed:** each 1 dB of extra loss = −1.4 % Gen-2 ceiling TB/s (14,352.4 → 14,155.8). That matches the prism-location screen (§17.3, same −1 dB value). Gen-2 near: −1.2 %. Gen-1 today: no change (heat-limited, not light-limited).
- **Cooling → speed:** cooling strength +5 % → +4.1 % Gen-2 ceiling TB/s (14,942.2); +10 % → +8.2 %; −10 % → −8.2 %.

### 24.1 Results and best angles
| Where | Best angle | Tolerance band | Effect | Keep? |
|---|---|---|---|---|
| **Prism turn, glass, 45°, air/vacuum behind** | — | — | 1.3° margin; the 5 µm beam spreads ±3.3°, so it leaks **0.58 dB per turn** (≈ −0.8 % TB/s per turn; −1.6 % for 2 turns, A) | **Fix needed** |
| Prism, glass, 45°, coolant / oxide / underfill behind | — | — | **The turn fails** (20–24 dB with coolant; light passes straight through with oxide or underfill) | **Must avoid (claim risk, §22)** |
| Glass face tilted to 47° / ≥50° (air or vacuum only) | ≥50° incidence | 47–80° | 0.05 dB at 47°, 0 at ≥50°. The path then turns 80° instead of 90°, so the shaft or tower must tilt about 10° | Keep as an alternate |
| Expanded 20 µm beam at the glass 45° face | 45° | ±1° | 0.001 dB (the beam spreads only ±0.8°) | Keep (lens/taper alternate) |
| **Two-reflection turn (2 × 67.5°), glass** | 67.5° | ±3° in air; ±1° with dielectric coolant (n 1.29) | 0 dB in air/vacuum; 0.015 dB with n 1.29 coolant; 2.1 dB with water; fails with oxide/underfill | **Keep** (matches the parallel job's 0.4–1.6 dB saving) |
| Three-reflection turn (3 × 75°), glass | 75° | ±5° | 0 dB in air and with coolant | Alternate |
| **Silicon prism faces** | 45° | about 30–60° | **0 dB with every backing** (margin 19.5–28.3°) | **Best (1 reflection, no coating)** |
| Lithium niobate (LN) faces | 45–47° | ≥47° with underfill | 0 dB, except 0.84 dB at 45° with underfill | Keep |
| SiN faces | 45° only with air/coolant; 67.5° with oxide | — | Fails at 45° with oxide (4.65 dB) | Keep, 2-reflection only |
| **Mirror-coated face (any material)** | any | any | Gold 0.09 dB per turn; dielectric HR stack 0.02 dB (reflectivity values A) | **Keep** (works in any backing) |
| TwinPath split / turn and delay angles | — | — | Delay is set by path length, not angle. Bend loss depends on bend radius, not angle. **No gain from angle** | Claim range only |
| Beam entry (tilt into the coupler / fibre) | 0° to the mode axis | ±1.6–1.8° for 0.5 dB (5.2 µm mode); ±3.2–3.8° (2.5 µm mode) | Inside the band: no TB/s change | Tolerance spec |
| Facet / entry angle against back-reflection | 8° | 6–10° | Back-reflection ≈ −40 dB or better at 8° (ideal formula; real parts are limited to about −60 dB by surface quality, A). Industry-standard APC practice | Prior art; claim range only |
| Latch detector incidence (Ge, AR coat) | 0–10° | 0–20° | Loss changes only 0.003 dB to 15° and 0.04 dB to 40°. A 5–10° tilt keeps reflections out of the laser | Claim range only |
| Tower tilt / fan-out (sun-ray layout) | — | — | **Not modelled.** At 12 sites the layout does not change TB/s. Sun-ray only matters above 16 sites, and those builds lose anyway (§17.1) | Label only |
| **Cooling pin attack angle (2:1 oval pins)** | 0° (long axis along the flow) | ±10° (≥96 % of best); ±15° (93 %) | Crude estimate (A): oval at 0° gives about 1.36× the heat transfer of a round pin at equal pump power; 45° → 0.92×; 90° → 0.74× (worse than round). The model turns +5 % cooling into +4.1 % TB/s, so **this is the biggest angle lever. It needs CFD before any number is used** | **Keep (≥1 %, needs CFD/lab)** |
| Coolant branch angle (tree distribution) | 37.5° each side (75° total; Murray's minimum-work rule) | — | Pumping is ≤2.5 % of power, so even a 10 % pump saving is ≤0.25 % | Claim range only |
| Vent louvers (air builds) | 0° (blades along the flow) | ≤10° | 10°: +0.07 % of IT power; 30°: +0.85 %; 45°: +2.8 %; 60°: +9.5 % (fan 6 % of IT, louvers 20 % of fan pressure, A) | Keep open-angle rule; workstation only |
| Rack / airflow inlet angle | Straight in (90° to the face) | ±10° | Same loss law as louvers: ≤0.1 % within ±10° | Claim range only |
| **Space radiator sun angle** | Edge-on to the Sun (0°) | ±5° (+1.3–3.4 % area); ±10° (+2.7–7.1 %) | Face-on to the Sun needs 1.18–1.61× the area (solar absorptance 0.1–0.25, A) | **Keep (≥1 %)**. Pointing radiators edge-on is known practice (ISS) |
| Radiator fold (V-shaped panels) | Flat (180°) | ≥150° (+2 %) | 120°: +8.5 % area; 90°: +21 %; 60°: +41 % | Keep flat; folds only for stowage |

### 24.2 What to keep
1. **Prism turn:** use Si faces, a mirror coating, or a 2-reflection turn. Never put a bare 45° glass face against coolant, oxide or underfill. This protects the design and the claims (see §22's TIR flag). Against a bare glass 45° face in air with a 5 µm beam, it wins back about 1.6 % TB/s (2 turns, A).
2. **Oval cooling pins aligned with the flow (±10°):** possibly the largest gain in this section. Before any number goes in a filing, it needs CFD and a lab test.
3. **Radiator edge-on to the Sun, kept flat:** saves 3–60 % of radiator area.

### 24.3 Claim ranges (draft for counsel)
- **Prism / turning element:**
  - incidence angle 40–80°
  - one, two or three reflections per 90° turn
  - faces of material with refractive index ≥ 1.9 (Si, SiN, LN, or others), **or** a reflective coating, **or** a low-index gap (air, dry gas, vacuum)
  - TIR margin of at least the beam spread
- **Beam entry:** within ±4° of the mode axis, with a facet angle of 4–12°.
- **Latch detector incidence:** 0–40°.
- **Elongated cooling pins:** aspect ratio 1.5–4 and attack angle 0–30° to the local flow. These may be steered by the latch-predicted heat signal (the flow direction set by valves).
- **Coolant branch half-angle:** 20–60°.
- **Louver / inlet angle:** 0–30° from the flow.
- **Space radiator:** sun angle 0–30°, panel fold 120–180°, orientation set from the predicted heat load.
- **Prior art:** angled facets (APC), TIR micro-prisms, mirror-coated turning mirrors, oval pin fins, Murray branching and ISS radiator pointing are all known. **Any claim value must come from tying them to the prism/TwinPath/HoldGate methods.**
