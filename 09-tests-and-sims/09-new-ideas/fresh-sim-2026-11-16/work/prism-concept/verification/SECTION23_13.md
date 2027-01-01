
### 23.13 Best sellable thermal combination (11:23– direction)

**project (verbatim):**
- ""

All levers in this section are **implementation options**, not the conception. Every number is an **engineering estimate** from the calibrated 1-D ladder (`verification/combos.py`, `combos_results.json`). The ladder has a 45 K rise budget (40 °C coolant, 85 °C DRAM). Lane rates are unchanged, the budget is 6.0 dB, and the inventive elements are unchanged. Cost figures are rough. They are flagged as assumptions unless a source is cited.

**Why storing heat or relaying it to other towers does not help.** At steady state, every watt the stack makes has to reach the coolant.
- **Storage only delays the problem.** The whole stack holds only about 0.16 J/K (≈0.22 g of silicon). A phase-change material (≈200 J/g, typical paraffin) holding just 50 W of excess for one hour would need ≈0.9 kg.
- **Relaying to other towers doesn't work under AI load.** Neighbouring stacks carry the same load, so they have no spare capacity.
- **What does help is spreading** heat into a larger cold-plate area or a second (bottom) path. That is levers f, h and i below.
- **Thicker dies** add height (JEDEC stack-height limit) and barely change resistance (Section 23.11).
- **"More copper" helps** when it is used as vertical pillars (e), a base or bottom spreader (f), or a sidewall frame (i).

**Levers evaluated (applied on top of a + b + d)**

| Lever | What it is | Source / basis | Model factor (assumption) | Maturity | Rough added cost |
|---|---|---|---|---|---|
| e | Copper thermal TSVs aligned and shorted to dummy bumps | Xylem, MICRO 2017: local die-to-die R ≈30× lower, 0.63–0.81 % area, −5 to −8.4 K | die-to-die R ×0.7 | High (dummy bumps already used in HBM) | Low (≈1 % die area) |
| f | Copper / vapor-chamber base and bottom cold plate ("change the base it connects to") | Vapor-chamber lids ≈10–25 % lower R than copper lids (vendor literature) | bottom R 1.0 → 0.7 K/W | Medium (VC lids are commercial; a bottom path under HBM is new) | Medium (assumption) |
| h | CVD-diamond or Cu-diamond spreader under the lid | Akash Systems: −10 to −20 K GPU hotspot; 4-inch CVD diamond wafer ≈$8,500 (2023), falling ≈3.5 %/yr; Cu-diamond 516–930 W/mK | top R ×0.8 | Medium-high (diamond-cooled servers already sold) | Medium: ≈$150–300 raw diamond per 15×15 mm piece (estimate); Cu-diamond cheaper |
| g | Lidless direct-to-silicon liquid microcooler on the top die | TSMC IMC-Si, ECTC 2025: θJA 0.064 → 0.055 °C/W, >2.6 kW, commercialization ≈2027 (secondary source); Microsoft/Corintis 2025: up to 3× vs cold plates, −65 % peak rise | top R ×0.65 (band 0.5–0.8) | Medium (foundry demo, not shipping) | Medium-high (not published) |
| i | Copper sidewall frame in the mold around the stack | JSTS FEA: 16-die HBM max temperature 115.4 → 99.8 °C (simulation only) | per-die edge path calibrated to −17 % rise | Low-medium (simulation only) | Low material, new mold tooling |
| f+ | Thermally active (liquid-cooled) interposer under the stack | IBM benchmark (Brunschwiler et al., J. Electron. Packag.): dual-side topology holds 672 W within 50 K | bottom R 0.4 K/W | Low (research) | High |
| j | Interlayer microfluidic cavities inside the stack | IBM: ≈180 W/cm² per layer; >200 W/cm² at 1 cm² falling to <100 W/cm² at 4 cm²; cavities 100–200 µm high | 4 cavities at 0.30 K/W each | Very low for 16-high HBM: cavities conflict with ~30 µm dies, TSV pitch and stack height | Very high; yield risk |
| — | Graphite sheets | High in-plane but poor through-plane conductivity (typical datasheet values) | not modelled | — | Rejected: the stack needs vertical conduction |

**Table 23.13-A. Combinations: cooling ceiling, today's maximum, and the 2035 family**

| Combo | Ceiling (W, 45 K) | Today's DRAM: max feasible @ C16 / P18 / M17 | TB/s | 2035 family feasible (of 9) | Buildability / cost |
|---|---|---|---|---|---|
| S0 a+b+d (Section 23.11) | 125 | 2,304 / 2,048 / 2,176 b | 4.6 | 4 (+2 marginal) | baseline |
| S1 + e | 127 | same | 4.6 | 4 (+3 marginal: P/M-10240, C-12288) | low |
| S2 + e + f | 146 | 2,688 / 2,432 / 2,560 b | 5.4–5.5 | 6 (+3 marginal) | low-medium |
| **S3 + e + f + h (RECOMMENDED)** | **164** | **3,072 / 2,688 / 2,944 b** | **6.0–6.3** | **9 (P-12288 narrow)** | **medium; all parts exist today** |
| S4 + e + f + g | 185 | 3,456 / 3,072 / 3,200 b | 6.8–6.9 | 9 | medium-high; ≈2027 |
| S5 + e + f + g + i (premium) | 201 | 3,712 / 3,328 / 3,584 b | 7.4–7.6 | 9 | medium-high; sidewall is simulation-only |
| P1 S5 + active interposer + g@0.5 | 277 | 5,248 / 4,608 / 4,864 b | 10.3–10.5 | 9 | high; research |
| P2 P1 + interlayer microfluidics | ≈820 | ≥ 8,192 b (sweep cap) | ≥ 16 | 9 | very high; research (TRL 3–4) |

**Older lane rates (C 8 / P 11 / M 10) under S3, today's DRAM:** C-6,016, P-4,480 and M-4,864 bits, about 6.0–6.2 TB/s. These rates cost more laser energy per bit.

**Recommended sellable combo: S3.** It is a + b + d plus:
- (e) copper thermal pillars,
- (f) a copper or vapor-chamber base with a bottom cold plate,
- (h) a Cu-diamond or CVD-diamond spreader.

Every element is already made somewhere in the industry. No liquid enters the stack, and no change is needed to the DRAM dies beyond about 1 % area for thermal pillars.

**Table 23.13-B. Under S3**

| Version | Lane rate (Gb/s) | TB/s | In-stack W | Ceiling W | Package W (incl. laser) | Link (6.0 dB) | Verdict |
|---|---|---|---|---|---|---|---|
| Today: C-3072 | 16 | 6.14 | 137 | 164 | 209 | feasible | **feasible** |
| Today: P-2688 | 18 | 6.05 | 135 | 164 | 199 | feasible | **feasible** |
| Today: M-2944 | 17 | 6.26 | 140 | 164 | 210 | feasible | **feasible** |
| 2035: C-8192 / 10240 / 12288 | 16 | 16.4 / 20.5 / 24.6 | 84 / 105 / 126 | 165 | 281 / 346 / 426 | feasible | **feasible** |
| 2035: P-8192 / 10240 / 12288 | 18 | 18.4 / 23.0 / 27.6 | 93 / 117 / 140 | 165 | 289 / 367 / 428 | feasible | **feasible** (P-12288 narrow: 140 vs 140.4 limit) |
| 2035: M-8192 / 10240 / 12288 | 17 | 17.4 / 21.8 / 26.1 | 89 / 111 / 133 | 165 | 287 / 365 / 418 | feasible | **feasible** |

Worst-lane launch power is about 10.2–10.6 dBm (C/P) and 6.8–7.1 dBm (M), within the link budget. Timing and WDM results are unchanged from Section 23 because lane rates and the color plan are unchanged.

**Premium option: S4/S5** (adds a lidless direct-to-silicon liquid top, plus a copper sidewall).
- With today's DRAM: ≈6.8–7.6 TB/s.
- With 2035 DRAM: all 9 versions have wide margin.
- In the sensitivity check (top factor 0.5–0.8, or no base gain), all 9 stay feasible.
- Cost is higher and depends on foundry availability (TSMC ≈2027).

**Research tier: P1/P2** (active interposer, interlayer microfluidics) would unlock ≥10 TB/s with today's DRAM, but it is not sellable soon.

**Honest caveats:**
1. Heat moved out of the stack still has to be removed somewhere. Package power including the external laser is 200–430 W per stack.
2. The 0.65 / 0.7 / 0.8 lever factors are assumptions anchored to the cited results, not measurements on an HBM-class stack.
3. The bottom heat path (two-sided cooling) beside a GPU on an interposer is unproven.
4. A diamond-to-silicon interface and CTE mismatch add warpage risk.
5. The model is 1-D: no lateral hotspots, no refresh derating.

Private written-concept material only. Not filed, not published, not a legal opinion. FIG. 15 is new.
