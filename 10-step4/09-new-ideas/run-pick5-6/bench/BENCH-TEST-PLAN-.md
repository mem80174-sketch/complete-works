# BENCH-TEST PLAN — standard fin block and the new tiers (pick 3) — CONTENT, nothing bought, nobody contacted

Prepared Sat Nov 28, 2026, Pacific time, for **the project**. Ready to hand to a **buyer** or to a **free, trustworthy and secure tester**. **No purchase is made or priced here** (no dollar figures); this is a count of articles and runs.

**What the tests are for.** The fin model (RESULTS-, RESULTS-) uses ASSUMED compact-fin multipliers, ASSUMED pump classes (C 2 kPa, M 10 kPa, P 50 kPa) and ASSUMED header loss coefficients. These tests replace each ASSUMED number with a measured one, or show it is wrong. Until then every fin number is "model, not measured". project said  that real-world tests cannot be done by the owner alone; a buyer or a trusted free tester does them.

## 1. How the sample counts were set

For each article the plan asks: how many identical units must be built and run to tell, with 95 % confidence and 80 % power, whether the model is right within a window (a one-sample test of the measured mean against the model value). **n = (z(0.975) + z(0.80))^2 x CV^2 / window^2**, rounded up, at least 2 (z sum = 2.802, squared = 7.85). CV = unit-to-unit spread plus measurement spread, **ASSUMED** at three levels: worst 10 %, mid 6 %, best 3 % (to be replaced by the first measured spread). Windows: +/-10 % (standard), +/-5 % (a multiplier we want pinned down), +/-20 % (extrapolated gyroid / foam, and the product comparison). Destructive or screening tests (B6, B7) use a practical **n = 3** per condition, not a power count.

| Window | n at CV 10 %% | n at CV 6 %% | n at CV 3 %% |
|---|---|---|---|
| +/-5 % | 32 | 12 | 3 |
| +/-10 % | 8 | 3 | 2 |
| +/-20 % | 2 | 2 | 2 |

## 2. Article inventory (what must be built)

| Set | What | Designs | Test windows | Replicates per design (CV 10 / 6 / 3 %) | Units (worst / mid / best) |
|---|---|---|---|---|---|
| A1 | 8 plate / pin / honeycomb shapes x 2 gap-wall variants (0.2 mm and 0.5 mm), Al, 100 mm tall, 100 x 100 mm footprint, water | 16 | B1 +/-10%; B2 +/-10%; B8 +/-10% | 8 / 3 / 2 | 128 / 48 / 32 |
| A2 | gyroid lattice x 3 cell sizes and open-cell foam x 3 pore sizes, Al, 100 mm, water (extrapolated correlations: wide window) | 6 | B5 +/-20%; B1 +/-20%; B2 +/-20% | 2 / 2 / 2 | 12 / 12 / 12 |
| A3 | copper copies of the three default shapes (louvered, wavy, elliptical pin), 100 mm, water | 3 | B1 +/-10%; B2 +/-10%; B10 +/-5% | 32 / 12 / 3 | 96 / 36 / 9 |
| A4 | hybrid wall-flow fin, holes 0.2 mm at 10 and 20 % porosity, Al, 100 mm | 2 | B11 +/-10%; B1 +/-10% | 8 / 3 / 2 | 16 / 6 / 4 |
| A5 | default shapes in dielectric (wavy) and oil (elliptical pin, wavy, plate): Al, 100 mm; separate coupons per fluid family | 4 | B2 +/-10%; B4 +/-5% | 32 / 12 / 3 | 128 / 48 / 12 |
| A6 | elliptical pin multiplier check: two pin designs (Euler 0.6 and Nusselt 0.9 are ASSUMED), water and oil | 2 | B4 +/-5% | 32 / 12 / 3 | 64 / 24 / 6 |
| A7 | tall copies 150 mm and 300 mm, Al and Cu, default water shape | 4 | B10 +/-5%; B1 +/-10% | 32 / 12 / 3 | 128 / 48 / 12 |
| A8 | real flow-length coupons: 13 L options of the four builds, default water shape, Al | 13 | B14 +/-10%; B3 +/-10% | 8 / 3 / 2 | 104 / 39 / 26 |
| A9 | aging set: the three fluid defaults, tested at start and after 1,000 h | 3 | B12 +/-10% | 8 / 3 / 2 | 24 / 9 / 6 |
| A10 | clogging screen: 3 gaps (0.2, 0.3, 0.5 mm) x 2 particle loads (destructive) | 6 | B6 screen | 3 / 3 / 3 | 18 / 18 / 18 |
| H1 | header sets: 3 widths (5, 10, 20 mm) x 2 arrangements (U, Z) x 2 block widths (0.1, 0.45 m) | 12 | B11 +/-10% | 8 / 3 / 2 | 96 / 36 / 24 |
| S1 | wall strips 0.2 mm: Al and Cu x water, dielectric, oil x 3 exposure times (corrosion / erosion) | 18 | B7 screen | 3 / 3 / 3 | 54 / 54 / 54 |
| R1 | reference product supplied by the tester (a thin Cu cold plate of the class compared in section 4 of RESULTS) | 1 | B13 +/-20% | 2 / 2 / 2 | 2 / 2 / 2 |

**Totals (units to build; units shared by several tests are counted once, at the highest replicate count any test needs):**

| Case | Fin coupons | Header sets | Wall strips | Reference products (tester supplies) | All units |
|---|---|---|---|---|---|
| worst (CV 10 %) | 718 | 96 | 54 | 2 | 870 |
| mid (CV 6 %) | 288 | 36 | 54 | 2 | 380 |
| best (CV 3 %) | 137 | 24 | 54 | 2 | 217 |

## 3. The 15 tests (B1 to B12 from , plus B13 to B15 new)

| ID | Question | Article sets | Fluids | Points per unit | Pass rule (ASSUMED windows) |
|---|---|---|---|---|---|
| B1 | Pressure drop against flow for every shape and gap (checks Shah-London and the ASSUMED compact-fin multipliers: louver j 1.7 f 2.2, wavy 1.35 / 1.6, offset 2.0 / 3.5) | A1 A2 A3 A4 A7 | water | 6 flow points from 0.25 to 2 x design flow | model dP within +/-10 % (+/-20 % for gyroid and foam) |
| B2 | Heat removed at 20 K base-to-inlet for each fluid, shape and pump class (C 2 kPa, M 10 kPa, P 50 kPa) | A1 A2 A3 A5 | water, dielectric, oil | 3 pump heads x 3 repeats of each | q within +/-10 % of the model value |
| B3 | Fluid temperature rise along the flow length (capacity-rate cap) | A8 | water | 4 heater powers | outlet-inlet rise within +/-10 % of the model |
| B4 | Elliptical-pin Euler and Nusselt multipliers (0.6 and 0.9 ASSUMED) | A5 A6 | oil, water | 6 flow points | multipliers within +/-5 %; else the pin rank in RESULTS is re-run |
| B5 | Gyroid and open-cell foam correlations (extrapolated; test before use) | A2 | water | 6 flow points, 3 sizes each | q and dP within +/-20 %; outside that, drop the mode from the defaults |
| B6 | Gap clogging and strainer mesh with real particles; fouling over time | A10 | water, dielectric | 3 particle loads x 24 h | dP rise under 20 % at the rated load (screening rule, ASSUMED) |
| B7 | Corrosion and erosion of 0.2 mm walls in water, dielectric and oil | S1 | all three | 3 exposure times (100, 500, 1,000 h) | wall loss under 10 % of 0.2 mm at 1,000 h (screening rule, ASSUMED) |
| B8 | Pump power against the model (flow times pressure) | A1 | water | from the B1 data | within +/-10 % |
| B9 | Orientation and air-bubble sensitivity | A1 (three defaults) | water | 4 orientations x 3 repeats | q change under 10 % between orientations |
| B10 | Al against Cu fin efficiency at 100 mm, 150 mm and 300 mm height | A3 A7 | water | 3 heights x 2 metals | efficiency within +/-5 % of the fin formula |
| B11 | Header and manifold: total pressure split, flow spread across the block, hybrid wall gain against plain fins at 0.5, 1, 2 and 5 kPa; replaces the ASSUMED header K values (1.0 per port, 1.0 regain, 1.0 momentum) | H1 A4 | water | 4 heads x 2 arrangements | header loss within +/-10 % of the model; spread (worst-channel / mean) within +/-5 % |
| B12 | Repeat each default after 1,000 hours | A9 | water, dielectric, oil | before and after | q change under 10 % (screening rule, ASSUMED) |
| B13 | Equal-terms comparison with a named product (the model is an ideal base-to-liquid value): same footprint, flow and head as the product datasheet, G = q / 20 K per footprint | A1 (matching size) R1 | water | 3 flow points | report ratio ours / reference with spread; no claim unless the interval excludes 1.0 |
| B14 | Real flow lengths: the 13 L options of the four builds, default water shape | A8 | water | 3 pump heads | q(L) / q(0.1 m) within +/-10 % of the model ratios 0.45 to 0.75 |
| B15 | Tier ladder spot check: C, M and P heads on each fluid default | A1 A5 | water, dielectric, oil | 3 heads | the ranking C < M < P holds and each step is within +/-10 % |

## 4. Run order (cheapest information first)

1. **B1 + B8** on the 16 plate / pin / honeycomb coupons (water): pressure drop and pump power. If the louver, wavy and offset multipliers fail by more than 20 %, stop and re-run the shape ranking before building anything else.
2. **B2 + B15** on the same coupons: heat at 20 K at three heads. This is the central number for C, M and P.
3. **B4** (elliptical pin) in oil and water: the oil default depends on it.
4. **B11** headers and the hybrid wall: this decides whether the hybrid mode keeps its flag or is dropped (the model says the gain exists only below about 1 kPa).
5. **B14 + B3** real flow-length coupons: tells which L options are real.
6. **B5** gyroid and foam; **B10** tall and copper; **B13** product comparison.
7. Long tests last: **B6, B7, B9, B12**.

## 5. Measurements and instruments (classes ASSUMED, to be replaced by the tester's calibrated values)

Flow: calibrated meter, about 1-2 % of reading. Differential pressure: transducer across the inlet and outlet ports of the block, about 0.5 % of full scale; separate taps on the header and across the fin field for B11. Temperature: RTD or fine thermocouples in the base (at least 4 sites) and at inlet and outlet, about 0.2 K. Heater: electric heater of the footprint size on the base with a copper spreader; heater power by a power meter, about 0.5 %. Steady state = base temperature drift under 0.1 K per minute for 5 minutes. Record every run on `BENCH-DATASHEET-TEMPLATE-.csv`. Safety: pressure test every unit to 1.5 x the highest head before use; follow the fluid's own safety sheet; this plan adds no safety claim.

## 6. What a tester must be, and what is shared

**A buyer or a free, trustworthy, secure tester.** Before any design file is handed over, project and counsel (counsel intake is Dec 7) decide: (1) a written agreement on confidentiality, ownership of any new result and who may publish; (2) that the tester returns raw data, not only a summary; (3) that no unit is kept, copied or reverse-engineered beyond the test; (4) whether the test should wait until the relevant provisional is filed (a disclosure to a tester before filing can start the one-year US clock and lose foreign rights). **Nothing in this plan contacts anyone.**

**Share only:** the mode ID, fin geometry (shape, gap, wall, height, flow length), fluid, pump head, and the measurement list above. **Never share:** any sealed, secret, military or nuclear item; the Syldrun control layer; making methods held as trade secrets. The bench units are plain fin coupons and headers, which need none of these.

## 7. What each result changes

Pass: the number moves from "model" to "measured within the window" and the mode stays in the ladder. Fail: the mode is re-ranked with the measured multiplier (the simulator takes the measured value) and any filed or draft sentence that quotes the model number is reworded as an example. A measured number never raises or lowers a tier on its own: C < M < P stays by pump class.
