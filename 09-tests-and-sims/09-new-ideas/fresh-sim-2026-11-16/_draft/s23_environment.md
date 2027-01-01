## 23. Built for the place: space, Earth climates, underground, underwater

**In plain words:** the colder the water or air we can dump heat into, the harder each chip package can run. Cold water (sea, deep lake, fjord-fed mine) gives about 30 % more memory speed per package than a normal data centre. Hot deserts without water give about half. The energy used per unit of speed hardly changes (within about ±3 %) unless a chiller has to run, which costs 10–20 % more energy.

*the idea (10:55 PM, 16 Nov 2026, logged in the decisions log): tune the design to each place and climate. The values below are implementation options. Inventorship is for counsel.*

### 23.1 How it was checked
- **Model run:** the RNG-fixed ceiling-v4 model (`sims/env_screen.py` → `results/env_screen.json`). It reruns the chosen Gen-1 today, Gen-2 near and Gen-2 ceiling designs at coolant inlet temperatures from 15 to 55 °C.
- **Range warning:** the model was only tuned between 30 and 40 °C. Results at 15–25 °C are **extrapolations (A)**, because the model's temperature margin is a straight line.
- **Second check (by hand):**
  - Gen-2 ceiling, seawater: 18,726.9 TB/s ÷ (127.37 kW × 1.015) = 144.85 TB/s per kW.
  - Baseline: 14,352.4 ÷ (99.27 × 1.025) = 141.05.
  - Both match the script.
- **Inlet rule:** the coolant inlet temperature is the sink temperature plus the heat-exchanger approach, rounded up to the next 5 °C step. Approaches (A):
  - dry cooler: 8 K
  - evaporative: 6 K
  - lake or sea heat exchanger: 3 K
  - mine/fjord: 4 K
- **Chiller option:** COP = 50 % of the ideal (Carnot) value (A).
- **Fan and pump energy (A):**
  - baseline: 2.5 % of IT power
  - sea/lake: 1.5 %
  - space pump: 1 %
  - high altitude: fan power × (1/0.70)² = 5.1 %, because the air is thinner
- **What the numbers cover:** package level only. Rack-level × Vera Rubin figures scale by the same percentage.

### 23.2 Results (package TB/s; TB/s per kW including cooling energy)
| Place (design sink, A) | Best inlet / cooling | Gen-2 ceiling TB/s | vs baseline | TB/s per kW | Cooling energy | Gen-1 today TB/s |
|---|---|---|---|---|---|---|
| **Baseline data centre** | 30 °C | 14,352.4 | — | 141.1 | 2.5 % | 101.4 |
| Hot desert, no water (46 °C) | 55 °C free cooling | 7,176.2 | −50 % | 138.9 | 3.5 % | 64.5–92.2* |
| Hot desert, chiller to 20 °C | 20 °C chiller | 17,203.2 | +20 % | 110.1 (−22 %) | ~24 % | 119.8 |
| Hot desert, evaporative (24 °C wet-bulb, uses water) | 30 °C | 14,352.4 | 0 % | 140.4 | 3.0 % | 101.4 |
| Hot humid / tropical (35 °C dry, 28 °C wet-bulb) | 45 °C free cooling | 10,076.2 | −30 % | 140.8 | 3.0 % | 73.7 |
| Temperate (32 °C) | 40 °C free cooling | 11,501.6 | −20 % | 142.5 | 2.5 % | 82.9 |
| Cold / arctic (20 °C summer) | 30 °C free cooling | 14,352.4 | 0 % | 141.7 | 2.0 % | 101.4 |
| High altitude 3,000 m (25 °C) | 35 °C free cooling | 12,877.8 | −10 % | 138.2 | 5.1 % | 92.2 |
| Underground, dry rock (needs surface cooler) | 40 °C | 11,501.6 | −20 % | 141.8 | 3.0 % | 82.9 |
| Underground + fjord/aquifer water 8 °C (Lefdal-type) | 15 °C (A, extrapolated) | 18,726.9 | +30 % | 144.1 | 2.0 % | 129.0 |
| Underwater, seawater 12 °C (Natick-type) | 15 °C (A, extrapolated) | 18,726.9 | +30 % | 144.9 | 1.5 % | 129.0 |
| Underwater, deep lake 6 °C | 15 °C (A, extrapolated) | 18,726.9 | +30 % | 144.9 | 1.5 % | 129.0 |
| Space, radiator, warm 45 °C loop | 45 °C | 10,076.2 | −30 % | 143.6 | 1.0 % | 73.7 |

\*For Gen-1 today, a chiller to 35 °C is the most efficient choice in the dry desert: 92.2 TB/s, 21.4 TB/s per kW, against a baseline of 25.7.

Gen-2 near follows the same pattern:
- baseline: 6,374.4 TB/s at 120.5 TB/s per kW
- sea/lake/fjord: 7,641.6 at 123.7 (this already reaches its limit at 20 °C)
- desert without water: 3,225.6 at 116.4
- space: 4,492.8 at 122.2

**Honest reading:**
1. **Efficiency hardly changes.** TB/s per kW stays within about ±3 % across every place that can avoid a chiller. Power drops along with speed when the inlet is warm.
2. **What the place really changes is speed per package.** That means how many packages, towers and dollars you need for the same total speed.
3. **A chiller costs more energy than it gains.** It raises speed but lowers TB/s per kW by 6–22 %.

### 23.3 Best picks per place (implementation options tied to the methods)
| Place | Cooling | Materials (incl. ceramics, §16) | Shape (§22) | Enclosure / vents | Sound / vacuum (§20–21) |
|---|---|---|---|---|---|
| Space / orbital | Warm 45 °C loop to a two-sided radiator. Latch-predicted heat routing plus variable-emissivity panels (§21). About 78 m² for the 69.5 kW Gen-2 ceiling package at 45 °C (from §21: 1.12 m²/kW) | Ceramic (AlN) base and spreaders, die-joint fatigue and hermetic seal (§16 rugged/space tier); rad-hard parts | rect4 (buildable); hollow core only if invented | Sealed, no vents; vacuum keeps glass prism total internal reflection (TIR) working | Ultrasonic boiling for the two-phase loop; vibration health checks for launch |
| Hot desert, no water | Dry cooler at 55 °C, or hot-tolerant towers (95–105 °C, top invention target) | Ceramic / high-ε coatings on dry-cooler fins | rect4 side-wall cooling helps most when the inlet is hot | Sealed against dust; filtered vents; piezo latch-timed valves | Piezo valves (§20) |
| Desert with water / evaporative | Evaporative cooling to 30 °C (uses water) | Standard organic base | rect4 | Standard | — |
| Tropical | Dry cooler at 45 °C. Do not go below the 26 °C dew point unless the case is sealed with dry N₂ | Corrosion-resistant / conformal coat | rect4 | Sealed dry-N₂ case (Natick-style) needed only for inlets below the dew point | Piezo valves |
| Temperate | Dry cooler at 40 °C, with a chiller in summer if speed matters more than energy | Standard | rect4 | Standard; hex vents (§22) | Piezo valves |
| Cold / arctic | Free cooling at 30 °C all year; glycol against freezing; heat reuse for district heating | Standard; ceramic for thermal cycling in outdoor units | rect4 | Insulated; preheat on start-up | — |
| High altitude | Liquid loop, not air (fan power ×2) | Ceramic for cycling; extra soft-error protection (more cosmic rays, A) | rect4 | Sealed liquid loop; two-phase fluid boils lower (needs re-rating) | Vacuum-gap insulation not needed |
| Underground | Only with water (fjord/aquifer). Dry rock alone sheds only ~20 W/m² long-term (A), which means ~50,000 m² of tunnel wall per MW. A ground loop needs ~20 km of borehole per MW (A at 50 W/m) | Standard; humidity control | rect4 / hollow | Sealed; radon/humidity control (A) | Vibration health checks (quiet, stable site) |
| Underwater, sea / lake | Seawater or lake heat exchanger at 15 °C (+30 % speed per package) | Titanium/CuNi heat exchanger; ceramic hermetic package for a no-service life | Hollow core gains most when the coolant is cold (needs invention); rect4 is buildable | Pressure hull, dry N₂ at 1 atm, sealed for years, no vents | Biofouling: ultrasonic anti-fouling on the heat exchanger (prior art exists, A); vibration health checks for the hull |
| Pool (finite water) | **Not a steady heat sink.** A 1 MW load warms a 1,000 m³ pool by 0.86 K/h (+20 K in under a day). 10,000 m³ gives ~10 days; 100,000 m³ ~97 days. The surface sheds only ~0.15–0.6 MW for 500–2,000 m² at ~300 W/m² (A) | — | — | — | **Useful as a thermal store** for latch-predicted peaks (same idea as the §21 PCM store) |

### 23.4 Claim notes (draft for counsel — not filed)
- **Possible dependent claim:** the latch-predicted heat routing and per-package speed settings, where the coolant inlet target and package operating point are chosen from the deployment environment's sink temperature (space radiator, sea/lake water, mine water, dry/evaporative air).
- **Possible claim alternates:**
  - a sealed dry-gas or vacuum enclosure that lets the inlet run below the dew point (tropical)
  - a water-volume thermal store charged on predicted peaks (pool)
  - a radiator with signal-switched emissivity (space)
- **Prior art to disclose and work around:**
  - **Microsoft Project Natick:** subsea, dry N₂ at 1 atm, PUE 1.07, about 1/8 the land failure rate; Phase 1 2015 off the Pacific coast, Phase 2 off Orkney.
  - **Lefdal Mine Datacenter, Norway:** fjord water, PUE ~1.08–1.15.
  - **HiCloud / Highlander, Hainan:** subsea, PUE ~1.1.
  - **Starcloud, Google Suncatcher and SpaceX** space-compute work (§21).
  - Arctic free-cooling sites and evaporative cooling are long-standing practice.
- **Claim risk:** placing a data centre underwater, underground or in space is **not new**. Any claim value has to come from the optical memory methods (latch timing, predicted heat routing, TwinPath/HoldGate) combined with the environment. The environment alone does not carry a claim.
