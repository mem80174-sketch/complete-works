CONFIDENTIAL - TRADE SECRET OF the project

# NUCLEAR SIZE / MASS SCALE SWEEP (PRIVATE, CONCEPTUAL ONLY), 2026-11-20 08:49 (America/Los_Angeles)

**PRIVATE. EXPORT-SENSITIVE. Stays only in 06-nuclear/nuclear-private. Lawyer first; do not share.**

project: .: .

**Level and limits.** Conceptual balance of plant only: heat in, conversion, heat rejection (radiator), structure. The heat source and its shielding are BLACK-BOX mass lumps (mass grows as thermal power^0.65 plus a floor). **Not modelled and flagged for the lawyer / licensed people:** reactor core design, fuel form and enrichment, criticality, anything weapons-relevant, specific shield design, safety and control systems, launch-safety approval, and thermal-propulsion engines (those need core design). Space nuclear systems are export-controlled and need government launch approval; counsel should confirm before any of this leaves the folder. Every coefficient is an assumption (A).

**Calibration against public system-level anchors (not design data):** the model gives 243 kg at 1 kWe (published small space systems about 400 kg) and 1096 kg at 10 kWe (published about 1,500 kg). So it is optimistic by roughly 40% and 27% at those sizes; treat small-scale masses as lower bounds. Large-scale numbers (100 kWe to 100 MWe) are extrapolations with no public anchor and rest on the assumed 0.65 power law; see the sensitivity below.

Method: for each power scale and case, pick the conversion type (thermoelectric, Stirling-class, Brayton-class, Rankine-class) and radiator temperature that minimise total system mass; radiator area from the Stefan-Boltzmann balance (two-sided panels, fin efficiency, 3 K sink); structure as a fraction of the rest. **Public** = rigid radiator, standard interface loss, angled truss structure. **The stack** = non-rigid umbrella-type deployable radiator (lighter per area, compact when stowed), BAs spreaders (higher fin efficiency, smaller heat-source-to-converter temperature drop), nature-shape stacked and curved structure (curved won every structural part in the shape sweep). Worst / middle / best cases change heat-source mass coefficient, shield class (distance / dose), radiator areal density, fin efficiency, structure fraction and the size of the gains.

## 1. Power-to-mass and power-to-volume at every scale (public build | the stack)

**worst**

| Scale | Public mass (kg) | W/kg | W/L | Conversion | Limiter (largest mass share) | The mass (kg) | W/kg | Saved kg (% ) | Rocket / spacecraft use (the stack) |
|---|---|---|---|---|---|---|---|---|---|
| 1 kWe | 433 | 2.3 | 2.2 | Stirling-class | heat_source (40%) | 422 | 2.4 | 11 (2.6%) | fits small probe (<= 1,500 kg); specific power too low to be useful |
| 10 kWe | 1,902 | 5.3 | 4.0 | Stirling-class | heat_source (35%) | 1,821 | 5.5 | 81 (4.3%) | fits medium spacecraft (<= 5,000 kg); marginal specific power (>=5 W/kg) |
| 100 kWe | 7,762 | 12.9 | 10.2 | Brayton-class | heat_source (37%) | 7,455 | 13.4 | 307 (4.0%) | fits heavy-lift single launch (<= 20,000 kg); marginal specific power (>=5 W/kg) |
| 1 MWe | 40,741 | 24.5 | 15.8 | Brayton-class | heat_source (32%) | 38,203 | 26.2 | 2,538 (6.2%) | too heavy for one launch (but specific power would be electric-propulsion grade) |
| 10 MWe | 236,845 | 42.2 | 23.2 | Brayton-class | heat_source (26%) | 220,181 | 45.4 | 16,664 (7.0%) | too heavy for one launch (but specific power would be electric-propulsion grade) |
| 100 MWe | 1,546,644 | 64.7 | 32.0 | Brayton-class | conversion (34%) | 1,430,166 | 69.9 | 116,478 (7.5%) | too heavy for one launch (but specific power would be electric-propulsion grade) |
| 1 GWe (stationary) | 700,000,000 | 1.4 | 1.0 | stationary steam plant | whole plant (containment, shield, buildings) (100%) | 700,000,000 | 1.4 | 0 (0.0%) | stationary only |

**mid**

| Scale | Public mass (kg) | W/kg | W/L | Conversion | Limiter (largest mass share) | The mass (kg) | W/kg | Saved kg (% ) | Rocket / spacecraft use (the stack) |
|---|---|---|---|---|---|---|---|---|---|
| 1 kWe | 243 | 4.1 | 4.2 | Stirling-class | heat_source (49%) | 234 | 4.3 | 9 (3.6%) | fits small probe (<= 1,500 kg); specific power too low to be useful |
| 10 kWe | 1,096 | 9.1 | 7.1 | Stirling-class | heat_source (42%) | 1,034 | 9.7 | 61 (5.6%) | fits small probe (<= 1,500 kg); marginal specific power (>=5 W/kg) |
| 100 kWe | 4,421 | 22.6 | 18.6 | Brayton-class | heat_source (45%) | 4,179 | 23.9 | 242 (5.5%) | fits medium spacecraft (<= 5,000 kg); electric-propulsion-grade specific power |
| 1 MWe | 23,792 | 42.0 | 27.5 | Brayton-class | heat_source (38%) | 21,811 | 45.8 | 1,981 (8.3%) | too heavy for one launch (but specific power would be electric-propulsion grade) |
| 10 MWe | 143,266 | 69.8 | 38.8 | Brayton-class | heat_source (30%) | 129,684 | 77.1 | 13,583 (9.5%) | too heavy for one launch (but specific power would be electric-propulsion grade) |
| 100 MWe | 975,603 | 102.5 | 51.7 | Brayton-class | conversion (41%) | 881,665 | 113.4 | 93,938 (9.6%) | too heavy for one launch (but specific power would be electric-propulsion grade) |
| 1 GWe (stationary) | 400,000,000 | 2.5 | 1.0 | stationary steam plant | whole plant (containment, shield, buildings) (100%) | 400,000,000 | 2.5 | 0 (0.0%) | stationary only |

**best**

| Scale | Public mass (kg) | W/kg | W/L | Conversion | Limiter (largest mass share) | The mass (kg) | W/kg | Saved kg (% ) | Rocket / spacecraft use (the stack) |
|---|---|---|---|---|---|---|---|---|---|
| 1 kWe | 122 | 8.2 | 8.1 | Stirling-class | heat_source (59%) | 117 | 8.5 | 5 (4.2%) | fits small probe (<= 1,500 kg); marginal specific power (>=5 W/kg) |
| 10 kWe | 595 | 16.8 | 12.3 | Stirling-class | heat_source (48%) | 557 | 18.0 | 38 (6.5%) | fits small probe (<= 1,500 kg); marginal specific power (>=5 W/kg) |
| 100 kWe | 2,349 | 42.6 | 32.9 | Brayton-class | heat_source (53%) | 2,196 | 45.5 | 153 (6.5%) | fits medium spacecraft (<= 5,000 kg); electric-propulsion-grade specific power |
| 1 MWe | 13,364 | 74.8 | 45.7 | Brayton-class | heat_source (42%) | 12,128 | 82.5 | 1,236 (9.2%) | fits heavy-lift single launch (<= 20,000 kg); electric-propulsion-grade specific power |
| 10 MWe | 85,890 | 116.4 | 64.5 | Brayton-class | conversion (37%) | 77,528 | 129.0 | 8,361 (9.7%) | too heavy for one launch (but specific power would be electric-propulsion grade) |
| 100 MWe | 627,811 | 159.3 | 81.0 | Brayton-class | conversion (51%) | 567,892 | 176.1 | 59,919 (9.5%) | too heavy for one launch (but specific power would be electric-propulsion grade) |
| 1 GWe (stationary) | 250,000,000 | 4.0 | 1.0 | stationary steam plant | whole plant (containment, shield, buildings) (100%) | 250,000,000 | 4.0 | 0 (0.0%) | stationary only |

Usability test used: small probe <= 1,500 kg, medium spacecraft <= 5,000 kg, heavy-lift single launch <= 20,000 kg; specific power >= 5 W/kg marginal, >= 20 W/kg electric-propulsion grade (public rules of thumb, A).

## 2. What limits shrinking

- **Small end (1 to 10 kWe):** the heat source plus its shield dominate (the black-box floor and the 0.65 power law), so specific power falls as you shrink: mid 4 W/kg at 1 kWe vs 9 at 10 kWe vs 23 at 100 kWe. Shrinking the power-conversion and radiator side barely helps because they are a small share. Whether the source and shield can be made smaller is exactly the part that is flagged and not modelled.
- **Low conversion efficiency at small scale:** thermoelectric-class conversion is light but wastes heat (radiator grows); Stirling-class wins at kWe scale; Brayton-class only pays above about 100 kWe.
- **Radiator:** area scales almost linearly with rejected heat; hotter radiators are much lighter (T^4) but cost conversion efficiency; the non-rigid umbrella-type radiator and BAs fins cut radiator mass about 40% in the mid case, which matters most at 100 kWe and above.
- **Large end (10 MWe+):** conversion hardware and radiators take over; the model's specific power keeps rising only because of the assumed power-law economy of scale, not a measured fact.
- **Stationary 1 GWe** is about 1 to 4 W/kg and about 1 W/L: containment, shielding and buildings make it unusable for flight, which is the expected result.

## 3. Is each scale light enough for spacecraft or rockets (the stack, mid case)

- 1 kWe: 234 kg, 4.3 W/kg: fits small probe (<= 1,500 kg); specific power too low to be useful.
- 10 kWe: 1,034 kg, 9.7 W/kg: fits small probe (<= 1,500 kg); marginal specific power (>=5 W/kg).
- 100 kWe: 4,179 kg, 23.9 W/kg: fits medium spacecraft (<= 5,000 kg); electric-propulsion-grade specific power.
- 1 MWe: 21,811 kg, 45.8 W/kg: too heavy for one launch (but specific power would be electric-propulsion grade).
- 10 MWe: 129,684 kg, 77.1 W/kg: too heavy for one launch (but specific power would be electric-propulsion grade).
- 100 MWe: 881,665 kg, 113.4 W/kg: too heavy for one launch (but specific power would be electric-propulsion grade).
- 1 GWe (stationary): 400,000,000 kg, 2.5 W/kg: stationary only.

Reading: in the mid case the 1 kWe to 100 kWe range fits probes and medium spacecraft, and from about 100 kWe the specific power reaches electric-propulsion grade; megawatt-class systems are too heavy for one launch unless the best-case coefficients hold (best case: 1 MWe at about 12 t). **For rockets proper (thermal propulsion), nothing is claimed**: that needs core design, which is flagged and not modelled.

## 4. Cross-application with the recent ideas

| Idea | Applied here | Result |
|---|---|---|
| Nature-shape stacking, curved vs angled, rigid vs non-rigid | structure fraction down 8 / 15 / 20% (worst/mid/best), non-rigid radiator | part of the saved mass in section 1; curved structure won every structural part in the shape sweep |
| Saved mass for payload | the 'Saved kg' column is mass that can go to payload, fuel or local reinforcement | mid: 61 kg at 10 kWe, 242 kg at 100 kWe, 1,981 kg at 1 MWe |
| Umbrella / deployable shape | non-rigid radiator, 0.58x areal density (mid), compact stowed | largest single gain above 100 kWe |
| BAs spreaders | fin efficiency +8 pts, interface temperature drop 80 K to 45 K (mid) | raises conversion efficiency slightly and shrinks the radiator |
| Heat-to-power cycles (the N4 idea) | the conversion block is the cycle; no extra cascade modelled | the Brayton-class choice at 100 kWe+ is the public version of it |
| Counter-agents, pulsing, optical memory, Syldrun | not applicable to this mass question | skipped |

## 5. Sensitivity: the heat-source exponent (mid case, the stack)

| Heat-source exponent | 100 kWe W/kg | 1 MWe W/kg | 10 MWe W/kg |
|---|---|---|---|
| 0.55 | 38.0 | 76.9 | 124.4 |
| 0.65 | 23.9 | 45.8 | 77.1 |
| 0.8 | 11.1 | 17.0 | 25.5 |
| 0.95 | 4.9 | 5.7 | 6.4 |

With an exponent near 1 (no economy of scale) megawatt-class specific power falls about eight-fold (46 to 5.7 W/kg at 1 MWe), so the large-scale spacecraft verdicts are fragile; the small-scale verdicts are fragile the other way (published anchors say the real mass is higher).

## 6. Both directions 

The items against nuclear targets and nuclear assets against the targets are in `NUCLEAR-CROSS-ALL-VS-ALL-PRIVATE-2026-11-20.md` (same folder). Secret-dependent pairs are noted by ID only in the private trade-secrets catalog.

## 7. Tests

- PASS: mass rises with power (public, mid)
- PASS: the never heavier than public (all scales and cases)
- PASS: worst heavier than mid heavier than best (public, every scale)
- PASS: public anchors: model 243 kg at 1 kWe vs published ~400 kg; 1096 kg at 10 kWe vs published ~1,500 kg (within a factor 2)
- PASS: the saving is between 0 and 60% of system mass at every scale (not a free lunch)

## 8. Government-flagged, named for the lawyer, NOT modelled

- reactor core design and geometry; fuel form, enrichment and criticality
- weapons-relevant isotopes, materials and effects
- specific shielding design and dose analysis
- safety, control and protection systems
- launch-safety analysis and government launch approval; export classification of space nuclear systems
- thermal-propulsion engine design (nuclear thermal / pulsed concepts)
