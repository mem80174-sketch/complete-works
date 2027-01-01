# Sims for the picks — A13 and A7 (17 Nov 2026,  America/Los_Angeles)

the picks,: A13 “all four, one run”; A7 “decide after sims”. Model results (engineering estimates), not product ratings or claims. Nothing filed. `base_v6.py` and `ceiling_v4.py` were **not edited**: the runs used a byte-identical **copy** of the merged model (`work-a13-levers/`, files checked identical to `work-merged/` before the run). Seed 3203.

## A13. Gen-1 relief levers (all four, one run), widths 8,192 / 12,288 / 16,384 bits

Scripts: `sims/a13_gen1_levers_run_2026_11_17.py` (levers) and `sims/a13_ref_cooling_classes_2026_11_17.py` (reference). Results: `results/a13_gen1_levers_2026_11_17.json`, `results/a13_ref_cooling_classes_2026_11_17.json`, and the log. 135 Gen-1 rows per setting (3 widths x 5 site counts x 3 GPU cases x 3 lines), 7 settings, plus a break-even scan. **The baseline reproduced the saved 1,080-call run exactly: 0 differences.**

**How each lever of item R40 was applied (honest mapping):**

| Lever (R40) | Model term used | Credit |
|---|---|---|
| Passive thermosyphon + assist (R1, R2) | None for the passive loop (an external loop; the model's pump term is power only). The one R2 term is the predictive setpoint from the activity signal: spare margin 15% to 10% (existing assumption) | Only the margin term |
| Outboard foam-glass shield (R3) | None (no outboard heat-leak path in the model) | Zero |
| Cooler loop (R12) | Loop inlet. The Gen-1 baseline cell is **already at 30 C**, so the 30-35 C loop is not a further lever. 26 C was scanned as colder than baseline | Zero at 30 C; colder scanned |
| Two-sided cooling (Section 23.11) | Existing base move: about 4 C colder inlet equivalent (30 to 26) | Yes |

**Result in plain words: No.** Gen-1 (today's DRAM, C1 cooling) does **not** become thermally feasible at 8,192, 12,288, or 16,384 bits with any lever or all four together: **0 of 135 rows ok in every setting**, in the Commercial, Military, and Private lines, at every site count. All four together: heat over the ceiling at the Private line goes from -11.6 to -4.1 points at 8,192 bits (needs +10), from -67.4 to -56.1 at 12,288, and from -123.1 to -108.0 at 16,384. At 8,192 bits the **Commercial** line reaches +7.4 points (needs +10): about 2.6 points short.

**How cold the loop would have to be** (loop inlet, C, alone, needed for ok; spare margin 15%, or 10% with the predictive setpoint):

| Width | Commercial | Military | Private |
|---|---|---|---|
| 8,192 bits | 20 (10%: 24) | 7 (10%: 11) | 12 (10%: 16) |
| 12,288 bits | -12 (10%: -7) | -29 (10%: -23) | -24 (10%: -18) |
| 16,384 bits | -44 (10%: -37) | none above -60 (10%: -57) | -60 (10%: -52) |

At 8,192 bits that is a loop 6 to 23 C colder than the 30 C baseline (chilled, not chiller-free). At 12,288 and 16,384 bits it is sub-freezing, which is not a real water loop. So **no loop temperature in the chiller-free range closes the gap.**

**What the model says does close it (reference, existing knobs; not an R40 lever):** the in-stack **cooling class**. With baseline knobs: C2 makes 8,192 bits feasible in all three lines; C3 makes 12,288 feasible in all three; 16,384 bits is feasible at C4 and C5 in all three lines (C3 fails). With all four levers added, 16,384 bits at C3 is feasible for the Commercial line only. C4 and C5 are the Gen-1 near and ceiling horizons already in the ladder, so the answer is "Gen-1 stays today's C1 package at the low widths; the high widths belong to Gen-1 near/ceiling cooling, not to the four levers."

**Honest limits.** The thermosyphon and the foam-glass shield get no credit because the model has no term for them. That is a model limit, not proof that they do nothing. A lab test would be needed. No lever result is a claim.

## A7. A few standard tower ratings versus every tier distinct

Script: `sims/a7_tower_ratings_2026_11_17.py`; results: `results/a7_tower_ratings_2026_11_17.json`. Data: the 12 base cells x C/M/P = **36 tower configs** already in `base_cells.json`, re-evaluated with the existing `ev` on the copy. A tower rating here is the tower bit width (the line's lane rate stays a line setting). Ratings are chosen from the widths that already exist, to minimise lost throughput, and each config rounds **down** to the nearest standard rating (so heat does not rise). 4 of 36 configs differ from the stored margin by up to about 0.4 points (model rounding); not material.

| Ratings per generation | Spare pools (SKUs) | Weighted throughput lost, Gen-1 / Gen-2 | Median / worst config lost, Gen-1 | Median / worst config lost, Gen-2 | Heat |
|---|---|---|---|---|---|
| Every tier distinct (today) | 30 | 0% / 0% | 0 / 0 | 0 / 0 | unchanged |
| 3 (PPA-6's three) | 6 | 13.2% / 10.9% | 10.0% / 66.7% | 15.7% / 42.1% | lower (median -8% / -10%) |
| 4 | 8 | 3.6% / 3.4% | 5.6% / 28.6% | 2.4% / 42.1% | lower |
| 5 | 10 | 2.3% / 1.3% | 0.7% / 28.6% | 1.3% / 42.1% | about the same |
| **6** | **12** | **1.8% / 0.8%** | **0 / 28.6%** | **1.0% / 8.3%** | **about the same (never worse than 0.2 margin points)** |

- **Spares.** Pools fall from 30 to 12 (60% fewer) at six ratings, and to 6 at PPA-6's three. The floor rule is one spare unit per SKU per site. **Absolute spare counts and dollars are not estimated:** the files hold no cost per tower or per SKU and no spare-rate policy, and I did not invent them.
- **Thermal.** Rounding down only lowers heat. Rounding **up** to the next standard rating would break the thermal limit in many configs (at three ratings: 9 of 11 round-up cases in Gen-1 and 8 of 13 in Gen-2), so it is not an option.
- **Throughput.** Three ratings cost a tenth of the throughput, which fights the “as many levels as makes sense”. Six cost about 1-2% overall. The worst single configs are the small Edge and Workstation configs (Gen-1 Value T1 Private 28.6%; Gen-2 Value T2 up to 42% at five ratings, 8.3% at six).

**Recommendation (the decision, A7 “decide after sims”):** adopt **few ratings, many configurations at about six ratings per generation** (12 spare pools instead of 30), not PPA-6's three. It keeps the 1-2% throughput cost, keeps every tier's line distinct, and never raises heat. Keep the top (Best) tower widths as their own standard ratings, since they are already in the six. If the owner prefers every tier distinct, the price is 30 pools. If required three, the price is about 11-13% of throughput.

## Not run

No Gen-2.5/3/4 lever runs, no cost or yield model, no drawing or claim effect computed. Items A1-A6, A8-A10 have no sim.
