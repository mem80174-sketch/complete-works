# BENCH RECORDER — one-page sheet (the pick SC--1)

**What it does:** you (or a tester) write measured values from the B1–B15 bench tests into one CSV. The script compares them with the model, fits correction factors (heat flux scale, header-loss scale, spread scale) and **re-runs the fin and header sweeps with the measured values**. Nothing is bought or sent; the model inputs stay ASSUMED until measured.

**Run it (on the box, in `STEP4-SIM-LIBRARY/`):**

`python3 bench_recorder.py selftest` (checks the tool with made-up data; recovers the true factors 0.92 and 1.4 to within 0.4 %)

`python3 bench_recorder.py summarize data.csv` (ratios measured/model and pass or fail per window)

`python3 bench_recorder.py refit data.csv --rerun` (fit plus re-run sweeps)

**CSV columns (one row per measurement):** `test, mode_key, measured_dP_kPa, measured_q_W_m2_20K, measured_header_loss_Pa, measured_spread_ratio, notes`. Leave a cell blank if not measured. Raw data comes back from the tester; keep no unit and share only the mode ID, geometry, fluid, head and measurement list.

| Done | Test | Fill this CSV column | Pass window (assumed) | Mode key | Measured | Date |
|---|---|---|---|---|---|---|
| ☐ | B1 Pressure drop vs flow | measured_dP_kPa | ±10 % (±20 % gyroid/foam) |  |  |  |
| ☐ | B2 Heat removed at 20 K | measured_q_W_m2_20K | ±10 % |  |  |  |
| ☐ | B3 Fluid rise along length | notes | ±10 % |  |  |  |
| ☐ | B4 Elliptical-pin multipliers | notes | ±5 % |  |  |  |
| ☐ | B5 Gyroid, foam | measured_dP_kPa / q | ±20 % |  |  |  |
| ☐ | B6 Clogging / fouling | notes | dP rise < 20 % |  |  |  |
| ☐ | B7 Corrosion / erosion | notes | wall loss < 10 % |  |  |  |
| ☐ | B8 Pump power | from B1 | ±10 % |  |  |  |
| ☐ | B9 Orientation, bubbles | notes | q change < 10 % |  |  |  |
| ☐ | B10 Al vs Cu | measured_q_W_m2_20K | ±5 % |  |  |  |
| ☐ | B11 Header split; hybrid wall | measured_header_loss_Pa, measured_spread_ratio | header ±10 % |  |  |  |
| ☐ | B12 Repeat after 1,000 h | measured_q_W_m2_20K | < 10 % change |  |  |  |
| ☐ | B13 Equal-terms vs named product | notes | interval excludes 1.0 |  |  |  |
| ☐ | B14 Real flow lengths | measured_q_W_m2_20K | ±10 % of 0.45-0.75 |  |  |  |
| ☐ | B15 Tier ladder C, M, P | measured_q_W_m2_20K per tier | each step ±10 % |  |  |  |

**Honest note on the tier order (corrected):** the model gives C < M in 264 of 264 mode triples but M < P in only 239 of 264 (lowest P/M 0.883; the recorder's own flat-header baseline run gives 237), because the model heat flux saturates at high head. A P-class pump can be throttled to the M head, so the effective order holds. **A measured value can change the order**; test B15 decides. Earlier text that said a measurement never changes C < M < P was too strong.

Run order: B1+B8, B2+B15, B4, B11, B14+B3, then B5, B10, B13, then B6, B7, B9, B12. Stop and tell project if B1 shows louver, wavy or offset multipliers off by more than 20 %.
