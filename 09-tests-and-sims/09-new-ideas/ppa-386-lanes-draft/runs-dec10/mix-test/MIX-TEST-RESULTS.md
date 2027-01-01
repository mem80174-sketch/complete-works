# JX-PPA-040 (#386 lanes) mix test: carbon steel + UHMW-PE mixed shaper bars

Add-on test run on (America/Los_Angeles), after project asked whether a steel-and-plastic mixed bar is worth it (claim 71 says the shapers are "made of carbon steel or of ultra-high-molecular-weight polyethylene").

Script: runs-dec10/mix-test/mix_test.py. Full numbers: runs-dec10/mix-test/MIX-TEST-RESULTS.json. Source copies: runs-dec10/mix-test/sources/.
The original script runs-dec10/runs_dec10.py and runs-dec10/RUNS-DEC10-RESULTS.json were not changed (SHA-256 checked before and after: runs_dec10.py 1042d21b4be73dc85938b27356f515022a947f565c8a002500bfc430401290b2, RUNS-DEC10-RESULTS.json 0eca0b61279006a1562cd732545895c0b39a304913a3e8762f5098c3d679768c). No spec, claim, drawing or filing card was edited.

Nothing was built or bench-tested. Scores are ranking indexes, not dollars or days, and are not for the claims.

## 1. How the same model treats a material
The Dec 10 T2 model scores a configuration with:
- Performance = completed rebuilds per turn x width match, with the sensing credit (ASSUMED half credit). It depends only on bar count, notch type and sensing. **Material does not enter performance.**
- Cost index = made parts x weight + bought parts (made-part weight ASSUMED 3 / 2 / 1 for worst / mid / best). Parts are counted per bar, pin carrier, actuator, diode, drive and controller. **Material does not enter cost.**
- Speed index = number of custom (made) parts. **Material does not enter speed.**
- Supply-chain factor = 1 + the highest USGS net import reliance among the materials used: carbon steel (iron and steel) 13 %, UHMW-PE 0 (no USGS figure, counted U.S.-made), silicon photodiodes (silicon metal) 50 %, LEDs (gallium) 100 %.

So in this model the only way a shaper material can change a score is the supply-chain factor, and only in tiers 4, 5 and 6. Wear rate, friction, stiffness, density, cost per kg and bonding are not terms of the model. Adding them would make a different model, so they were not added; the published figures found are listed in section 6 as context only.

Tier scores (same as the original): 1 = P/cost; 2 = 1/(cost+speed), only if P is at least the single carbon-steel bar baseline; 3 = P/(cost x speed); 4 = P/(cost x supply); 5 = 1/((cost+speed) x supply), same baseline gate; 6 = P/(cost x speed x supply).

## 2. Reproduction check
Before scoring any mix, the new script rebuilt the original 288-configuration grid and matched the stored RUNS-DEC10-RESULTS.json tier winners, performances, cost indexes, custom parts, import reliance and baseline in worst, mid and best: **all match = True**.

## 3. Mixed bars tested
- MIX-A: carbon steel core with a UHMW-PE facing where it touches the lanes/carrier.
- MIX-B: UHMW-PE body with carbon steel edge or tips (for wear, or to carry photodiodes or pins).
- MIX-C: split bar, carbon steel smooth zone plus UHMW-PE notched zone (the spec says the two zones may be one piece or two pieces bolted to one bar, 6.9).
- MIX-D: UHMW-PE bar with carbon steel adjustable comb pins or teeth.

Every mix uses carbon steel (13 %) and UHMW-PE (0), so under the model supply rule (highest reliance among the materials used) every mix has 13 %, the same as a carbon steel bar. In the model all four mixes are therefore identical in every score. One row, "mix (A-D, identical)", is shown for all four.

The extended grid has 576 configurations: the original 288 plus the same 288 with the 4 mixes in place of the 4 single materials.

## 4. Results, same model, joining adds no counted part

### 4.1 Tier winners of the extended grid
| Case | Tier | Winner in extended grid |
|---|---|---|
| worst | 1 cheapest-best | 1 bar(s), fixed teeth, sensing: none, shaper material: carbon steel |
| worst | 2 cheapest-fastest | 1 bar(s), fixed teeth, sensing: none, shaper material: carbon steel |
| worst | 3 cheapest-fastest-best | 1 bar(s), fixed teeth, sensing: none, shaper material: carbon steel |
| worst | 4 cheapest-best, US supply | 1 bar(s), fixed teeth, sensing: none, shaper material: UHMW-PE |
| worst | 5 cheapest-fastest, US supply | 1 bar(s), fixed teeth, sensing: none, shaper material: UHMW-PE |
| worst | 6 cheapest-fastest-best, US supply | 1 bar(s), fixed teeth, sensing: none, shaper material: UHMW-PE |
| mid | 1 cheapest-best | 2 bar(s), fixed teeth, sensing: none, shaper material: carbon steel |
| mid | 2 cheapest-fastest | 1 bar(s), fixed teeth, sensing: none, shaper material: carbon steel |
| mid | 3 cheapest-fastest-best | 1 bar(s), fixed teeth, sensing: none, shaper material: carbon steel |
| mid | 4 cheapest-best, US supply | 2 bar(s), fixed teeth, sensing: none, shaper material: UHMW-PE |
| mid | 5 cheapest-fastest, US supply | 1 bar(s), fixed teeth, sensing: none, shaper material: UHMW-PE |
| mid | 6 cheapest-fastest-best, US supply | 1 bar(s), fixed teeth, sensing: none, shaper material: UHMW-PE |
| best | 1 cheapest-best | 4 bar(s), fixed teeth, sensing: none, shaper material: carbon steel |
| best | 2 cheapest-fastest | 1 bar(s), fixed teeth, sensing: none, shaper material: carbon steel |
| best | 3 cheapest-fastest-best | 1 bar(s), fixed teeth, sensing: none, shaper material: carbon steel |
| best | 4 cheapest-best, US supply | 4 bar(s), fixed teeth, sensing: none, shaper material: UHMW-PE |
| best | 5 cheapest-fastest, US supply | 1 bar(s), fixed teeth, sensing: none, shaper material: UHMW-PE |
| best | 6 cheapest-fastest-best, US supply | 1 bar(s), fixed teeth, sensing: none, shaper material: UHMW-PE |

The winners are the same as in the original grid. No mix wins any tier in any case.

### 4.2 Best mix vs best single-material bar, per tier
Gaps are best mix score minus best single-material score (unrounded values, then to 4 decimals).

| Case | Tier | Best mix | Mix score | Best single-material | Single score | Gap |
|---|---|---|---|---|---|---|
| worst | 1 cheapest-best | 1 bar(s), fixed teeth, sensing: none, MIX-A carbon steel core with UHMW-PE facing where it touches the lanes/carrier | 0.1896 | 1 bar(s), fixed teeth, sensing: none, carbon steel | 0.1896 | 0.0000 |
| worst | 2 cheapest-fastest | 1 bar(s), fixed teeth, sensing: none, MIX-A carbon steel core with UHMW-PE facing where it touches the lanes/carrier | 0.1667 | 1 bar(s), fixed teeth, sensing: none, carbon steel | 0.1667 | 0.0000 |
| worst | 3 cheapest-fastest-best | 1 bar(s), fixed teeth, sensing: none, MIX-A carbon steel core with UHMW-PE facing where it touches the lanes/carrier | 0.1896 | 1 bar(s), fixed teeth, sensing: none, carbon steel | 0.1896 | 0.0000 |
| worst | 4 cheapest-best, US supply | 1 bar(s), fixed teeth, sensing: none, MIX-A carbon steel core with UHMW-PE facing where it touches the lanes/carrier | 0.1678 | 1 bar(s), fixed teeth, sensing: none, UHMW-PE | 0.1896 | -0.0218 |
| worst | 5 cheapest-fastest, US supply | 1 bar(s), fixed teeth, sensing: none, MIX-A carbon steel core with UHMW-PE facing where it touches the lanes/carrier | 0.1475 | 1 bar(s), fixed teeth, sensing: none, UHMW-PE | 0.1667 | -0.0192 |
| worst | 6 cheapest-fastest-best, US supply | 1 bar(s), fixed teeth, sensing: none, MIX-A carbon steel core with UHMW-PE facing where it touches the lanes/carrier | 0.1678 | 1 bar(s), fixed teeth, sensing: none, UHMW-PE | 0.1896 | -0.0218 |
| mid | 1 cheapest-best | 2 bar(s), fixed teeth, sensing: none, MIX-A carbon steel core with UHMW-PE facing where it touches the lanes/carrier | 0.3568 | 2 bar(s), fixed teeth, sensing: none, carbon steel | 0.3568 | 0.0000 |
| mid | 2 cheapest-fastest | 1 bar(s), fixed teeth, sensing: none, MIX-A carbon steel core with UHMW-PE facing where it touches the lanes/carrier | 0.2000 | 1 bar(s), fixed teeth, sensing: none, carbon steel | 0.2000 | 0.0000 |
| mid | 3 cheapest-fastest-best | 1 bar(s), fixed teeth, sensing: none, MIX-A carbon steel core with UHMW-PE facing where it touches the lanes/carrier | 0.3442 | 1 bar(s), fixed teeth, sensing: none, carbon steel | 0.3442 | 0.0000 |
| mid | 4 cheapest-best, US supply | 2 bar(s), fixed teeth, sensing: none, MIX-A carbon steel core with UHMW-PE facing where it touches the lanes/carrier | 0.3157 | 2 bar(s), fixed teeth, sensing: none, UHMW-PE | 0.3568 | -0.0410 |
| mid | 5 cheapest-fastest, US supply | 1 bar(s), fixed teeth, sensing: none, MIX-A carbon steel core with UHMW-PE facing where it touches the lanes/carrier | 0.1770 | 1 bar(s), fixed teeth, sensing: none, UHMW-PE | 0.2000 | -0.0230 |
| mid | 6 cheapest-fastest-best, US supply | 1 bar(s), fixed teeth, sensing: none, MIX-A carbon steel core with UHMW-PE facing where it touches the lanes/carrier | 0.3046 | 1 bar(s), fixed teeth, sensing: none, UHMW-PE | 0.3442 | -0.0396 |
| best | 1 cheapest-best | 4 bar(s), fixed teeth, sensing: none, MIX-A carbon steel core with UHMW-PE facing where it touches the lanes/carrier | 0.9179 | 4 bar(s), fixed teeth, sensing: none, carbon steel | 0.9179 | 0.0000 |
| best | 2 cheapest-fastest | 1 bar(s), fixed teeth, sensing: none, MIX-A carbon steel core with UHMW-PE facing where it touches the lanes/carrier | 0.2500 | 1 bar(s), fixed teeth, sensing: none, carbon steel | 0.2500 | 0.0000 |
| best | 3 cheapest-fastest-best | 1 bar(s), fixed teeth, sensing: none, MIX-A carbon steel core with UHMW-PE facing where it touches the lanes/carrier | 0.5000 | 1 bar(s), fixed teeth, sensing: none, carbon steel | 0.5000 | 0.0000 |
| best | 4 cheapest-best, US supply | 4 bar(s), fixed teeth, sensing: none, MIX-A carbon steel core with UHMW-PE facing where it touches the lanes/carrier | 0.8123 | 4 bar(s), fixed teeth, sensing: none, UHMW-PE | 0.9179 | -0.1056 |
| best | 5 cheapest-fastest, US supply | 1 bar(s), fixed teeth, sensing: none, MIX-A carbon steel core with UHMW-PE facing where it touches the lanes/carrier | 0.2212 | 1 bar(s), fixed teeth, sensing: none, UHMW-PE | 0.2500 | -0.0288 |
| best | 6 cheapest-fastest-best, US supply | 1 bar(s), fixed teeth, sensing: none, MIX-A carbon steel core with UHMW-PE facing where it touches the lanes/carrier | 0.4425 | 1 bar(s), fixed teeth, sensing: none, UHMW-PE | 0.5000 | -0.0575 |

Reading: in tiers 1, 2 and 3 the best mix ties the best single-material bar (gap 0.0000 in every case). In tiers 4, 5 and 6 (U.S. supply) the best mix is behind the best single-material bar, which is UHMW-PE, in every case.

### 4.3 Side by side in the requested configurations
Columns: performance; cost index; custom parts; highest import reliance (%); then tier scores 1 to 6.

**1 bar(s), fixed teeth, sensing: none**

| Material | Case | Perf. | Cost | Custom | Reliance % | T1 | T2 | T3 | T4 | T5 | T6 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| carbon steel | worst | 0.9482 | 5 | 1 | 13 | 0.1896 | 0.1667 | 0.1896 | 0.1678 | 0.1475 | 0.1678 |
| carbon steel | mid | 1.3769 | 4 | 1 | 13 | 0.3442 | 0.2000 | 0.3442 | 0.3046 | 0.1770 | 0.3046 |
| carbon steel | best | 1.5000 | 3 | 1 | 13 | 0.5000 | 0.2500 | 0.5000 | 0.4425 | 0.2212 | 0.4425 |
| UHMW-PE | worst | 0.9482 | 5 | 1 | 0 | 0.1896 | 0.1667 | 0.1896 | 0.1896 | 0.1667 | 0.1896 |
| UHMW-PE | mid | 1.3769 | 4 | 1 | 0 | 0.3442 | 0.2000 | 0.3442 | 0.3442 | 0.2000 | 0.3442 |
| UHMW-PE | best | 1.5000 | 3 | 1 | 0 | 0.5000 | 0.2500 | 0.5000 | 0.5000 | 0.2500 | 0.5000 |
| mix (A-D, identical) | worst | 0.9482 | 5 | 1 | 13 | 0.1896 | 0.1667 | 0.1896 | 0.1678 | 0.1475 | 0.1678 |
| mix (A-D, identical) | mid | 1.3769 | 4 | 1 | 13 | 0.3442 | 0.2000 | 0.3442 | 0.3046 | 0.1770 | 0.3046 |
| mix (A-D, identical) | best | 1.5000 | 3 | 1 | 13 | 0.5000 | 0.2500 | 0.5000 | 0.4425 | 0.2212 | 0.4425 |

**2 bar(s), fixed teeth, sensing: none**

| Material | Case | Perf. | Cost | Custom | Reliance % | T1 | T2 | T3 | T4 | T5 | T6 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| carbon steel | worst | 1.1804 | 8 | 2 | 13 | 0.1476 | 0.1000 | 0.0738 | 0.1306 | 0.0885 | 0.0653 |
| carbon steel | mid | 2.1405 | 6 | 2 | 13 | 0.3568 | 0.1250 | 0.1784 | 0.3157 | 0.1106 | 0.1579 |
| carbon steel | best | 2.9798 | 4 | 2 | 13 | 0.7450 | 0.1667 | 0.3725 | 0.6593 | 0.1475 | 0.3296 |
| UHMW-PE | worst | 1.1804 | 8 | 2 | 0 | 0.1476 | 0.1000 | 0.0738 | 0.1476 | 0.1000 | 0.0738 |
| UHMW-PE | mid | 2.1405 | 6 | 2 | 0 | 0.3568 | 0.1250 | 0.1784 | 0.3568 | 0.1250 | 0.1784 |
| UHMW-PE | best | 2.9798 | 4 | 2 | 0 | 0.7450 | 0.1667 | 0.3725 | 0.7450 | 0.1667 | 0.3725 |
| mix (A-D, identical) | worst | 1.1804 | 8 | 2 | 13 | 0.1476 | 0.1000 | 0.0738 | 0.1306 | 0.0885 | 0.0653 |
| mix (A-D, identical) | mid | 2.1405 | 6 | 2 | 13 | 0.3568 | 0.1250 | 0.1784 | 0.3157 | 0.1106 | 0.1579 |
| mix (A-D, identical) | best | 2.9798 | 4 | 2 | 13 | 0.7450 | 0.1667 | 0.3725 | 0.6593 | 0.1475 | 0.3296 |

**4 bar(s), fixed teeth, sensing: none**

| Material | Case | Perf. | Cost | Custom | Reliance % | T1 | T2 | T3 | T4 | T5 | T6 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| carbon steel | worst | 1.3272 | 14 | 4 | 13 | 0.0948 | 0.0556 | 0.0237 | 0.0839 | 0.0492 | 0.0210 |
| carbon steel | mid | 2.7885 | 10 | 4 | 13 | 0.2788 | 0.0714 | 0.0697 | 0.2468 | 0.0632 | 0.0617 |
| carbon steel | best | 5.5076 | 6 | 4 | 13 | 0.9179 | 0.1000 | 0.2295 | 0.8123 | 0.0885 | 0.2031 |
| UHMW-PE | worst | 1.3272 | 14 | 4 | 0 | 0.0948 | 0.0556 | 0.0237 | 0.0948 | 0.0556 | 0.0237 |
| UHMW-PE | mid | 2.7885 | 10 | 4 | 0 | 0.2788 | 0.0714 | 0.0697 | 0.2788 | 0.0714 | 0.0697 |
| UHMW-PE | best | 5.5076 | 6 | 4 | 0 | 0.9179 | 0.1000 | 0.2295 | 0.9179 | 0.1000 | 0.2295 |
| mix (A-D, identical) | worst | 1.3272 | 14 | 4 | 13 | 0.0948 | 0.0556 | 0.0237 | 0.0839 | 0.0492 | 0.0210 |
| mix (A-D, identical) | mid | 2.7885 | 10 | 4 | 13 | 0.2788 | 0.0714 | 0.0697 | 0.2468 | 0.0632 | 0.0617 |
| mix (A-D, identical) | best | 5.5076 | 6 | 4 | 13 | 0.9179 | 0.1000 | 0.2295 | 0.8123 | 0.0885 | 0.2031 |

**8 bar(s), fixed teeth, sensing: none**

| Material | Case | Perf. | Cost | Custom | Reliance % | T1 | T2 | T3 | T4 | T5 | T6 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| carbon steel | worst | 1.4101 | 26 | 8 | 13 | 0.0542 | 0.0294 | 0.0068 | 0.0480 | 0.0260 | 0.0060 |
| carbon steel | mid | 3.2207 | 18 | 8 | 13 | 0.1789 | 0.0385 | 0.0224 | 0.1583 | 0.0340 | 0.0198 |
| carbon steel | best | 8.5621 | 10 | 8 | 13 | 0.8562 | 0.0556 | 0.1070 | 0.7577 | 0.0492 | 0.0947 |
| UHMW-PE | worst | 1.4101 | 26 | 8 | 0 | 0.0542 | 0.0294 | 0.0068 | 0.0542 | 0.0294 | 0.0068 |
| UHMW-PE | mid | 3.2207 | 18 | 8 | 0 | 0.1789 | 0.0385 | 0.0224 | 0.1789 | 0.0385 | 0.0224 |
| UHMW-PE | best | 8.5621 | 10 | 8 | 0 | 0.8562 | 0.0556 | 0.1070 | 0.8562 | 0.0556 | 0.1070 |
| mix (A-D, identical) | worst | 1.4101 | 26 | 8 | 13 | 0.0542 | 0.0294 | 0.0068 | 0.0480 | 0.0260 | 0.0060 |
| mix (A-D, identical) | mid | 3.2207 | 18 | 8 | 13 | 0.1789 | 0.0385 | 0.0224 | 0.1583 | 0.0340 | 0.0198 |
| mix (A-D, identical) | best | 8.5621 | 10 | 8 | 13 | 0.8562 | 0.0556 | 0.1070 | 0.7577 | 0.0492 | 0.0947 |

**8 bar(s), pins 16, sensing: Si photodiodes on tips**

| Material | Case | Perf. | Cost | Custom | Reliance % | T1 | T2 | T3 | T4 | T5 | T6 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| carbon steel | worst | 2.3109 | 74 | 16 | 50 | 0.0312 | 0.0111 | 0.0020 | 0.0208 | 0.0074 | 0.0013 |
| carbon steel | mid | 5.2782 | 58 | 16 | 50 | 0.0910 | 0.0135 | 0.0057 | 0.0607 | 0.0090 | 0.0038 |
| carbon steel | best | 14.0321 | 42 | 16 | 50 | 0.3341 | 0.0172 | 0.0209 | 0.2227 | 0.0115 | 0.0139 |
| UHMW-PE | worst | 2.3109 | 74 | 16 | 50 | 0.0312 | 0.0111 | 0.0020 | 0.0208 | 0.0074 | 0.0013 |
| UHMW-PE | mid | 5.2782 | 58 | 16 | 50 | 0.0910 | 0.0135 | 0.0057 | 0.0607 | 0.0090 | 0.0038 |
| UHMW-PE | best | 14.0321 | 42 | 16 | 50 | 0.3341 | 0.0172 | 0.0209 | 0.2227 | 0.0115 | 0.0139 |
| mix (A-D, identical) | worst | 2.3109 | 74 | 16 | 50 | 0.0312 | 0.0111 | 0.0020 | 0.0208 | 0.0074 | 0.0013 |
| mix (A-D, identical) | mid | 5.2782 | 58 | 16 | 50 | 0.0910 | 0.0135 | 0.0057 | 0.0607 | 0.0090 | 0.0038 |
| mix (A-D, identical) | best | 14.0321 | 42 | 16 | 50 | 0.3341 | 0.0172 | 0.0209 | 0.2227 | 0.0115 | 0.0139 |

Gaps, mix minus single material, for these configurations (difference of the 4-decimal scores shown above; where this differs by 0.0001 from a gap in 4.2, the cause is rounding, for example mid tier 4, 2 bars: 0.3157 - 0.3568 = -0.0411 from the shown scores, -0.0410 from the unrounded values):

| Configuration | Case | vs carbon steel T1-T3 | vs carbon steel T4 / T5 / T6 | vs UHMW-PE T1-T3 | vs UHMW-PE T4 / T5 / T6 |
|---|---|---|---|---|---|
| 1 bar(s), fixed teeth, sensing: none | worst | 0.0000, 0.0000, 0.0000 | 0.0000 / 0.0000 / 0.0000 | 0.0000, 0.0000, 0.0000 | -0.0218 / -0.0192 / -0.0218 |
| 1 bar(s), fixed teeth, sensing: none | mid | 0.0000, 0.0000, 0.0000 | 0.0000 / 0.0000 / 0.0000 | 0.0000, 0.0000, 0.0000 | -0.0396 / -0.0230 / -0.0396 |
| 1 bar(s), fixed teeth, sensing: none | best | 0.0000, 0.0000, 0.0000 | 0.0000 / 0.0000 / 0.0000 | 0.0000, 0.0000, 0.0000 | -0.0575 / -0.0288 / -0.0575 |
| 2 bar(s), fixed teeth, sensing: none | worst | 0.0000, 0.0000, 0.0000 | 0.0000 / 0.0000 / 0.0000 | 0.0000, 0.0000, 0.0000 | -0.0170 / -0.0115 / -0.0085 |
| 2 bar(s), fixed teeth, sensing: none | mid | 0.0000, 0.0000, 0.0000 | 0.0000 / 0.0000 / 0.0000 | 0.0000, 0.0000, 0.0000 | -0.0411 / -0.0144 / -0.0205 |
| 2 bar(s), fixed teeth, sensing: none | best | 0.0000, 0.0000, 0.0000 | 0.0000 / 0.0000 / 0.0000 | 0.0000, 0.0000, 0.0000 | -0.0857 / -0.0192 / -0.0429 |
| 4 bar(s), fixed teeth, sensing: none | worst | 0.0000, 0.0000, 0.0000 | 0.0000 / 0.0000 / 0.0000 | 0.0000, 0.0000, 0.0000 | -0.0109 / -0.0064 / -0.0027 |
| 4 bar(s), fixed teeth, sensing: none | mid | 0.0000, 0.0000, 0.0000 | 0.0000 / 0.0000 / 0.0000 | 0.0000, 0.0000, 0.0000 | -0.0320 / -0.0082 / -0.0080 |
| 4 bar(s), fixed teeth, sensing: none | best | 0.0000, 0.0000, 0.0000 | 0.0000 / 0.0000 / 0.0000 | 0.0000, 0.0000, 0.0000 | -0.1056 / -0.0115 / -0.0264 |
| 8 bar(s), fixed teeth, sensing: none | worst | 0.0000, 0.0000, 0.0000 | 0.0000 / 0.0000 / 0.0000 | 0.0000, 0.0000, 0.0000 | -0.0062 / -0.0034 / -0.0008 |
| 8 bar(s), fixed teeth, sensing: none | mid | 0.0000, 0.0000, 0.0000 | 0.0000 / 0.0000 / 0.0000 | 0.0000, 0.0000, 0.0000 | -0.0206 / -0.0045 / -0.0026 |
| 8 bar(s), fixed teeth, sensing: none | best | 0.0000, 0.0000, 0.0000 | 0.0000 / 0.0000 / 0.0000 | 0.0000, 0.0000, 0.0000 | -0.0985 / -0.0064 / -0.0123 |
| 8 bar(s), pins 16, sensing: Si photodiodes on tips | worst | 0.0000, 0.0000, 0.0000 | 0.0000 / 0.0000 / 0.0000 | 0.0000, 0.0000, 0.0000 | 0.0000 / 0.0000 / 0.0000 |
| 8 bar(s), pins 16, sensing: Si photodiodes on tips | mid | 0.0000, 0.0000, 0.0000 | 0.0000 / 0.0000 / 0.0000 | 0.0000, 0.0000, 0.0000 | 0.0000 / 0.0000 / 0.0000 |
| 8 bar(s), pins 16, sensing: Si photodiodes on tips | best | 0.0000, 0.0000, 0.0000 | 0.0000 / 0.0000 / 0.0000 | 0.0000, 0.0000, 0.0000 | 0.0000 / 0.0000 / 0.0000 |

Note on the 8 bar, 16-level pins, tip photodiode setup: the silicon photodiodes carry 50 % import reliance, which is higher than carbon steel 13 %, so the supply factor is set by the photodiodes for every shaper material. Carbon steel, UHMW-PE and the mixes all tie there, gap 0.0000 in all six tiers.

Across all 48 configurations with 1, 2, 4 or 8 bars (all notch types and sensing options): the mix never scores above carbon steel or above UHMW-PE in any tier or case. It ties carbon steel everywhere. It ties UHMW-PE in tiers 1-3, and in tiers 4-6 whenever sensing is used (the diode reliance is higher); with no sensing it is below UHMW-PE in tiers 4-6. The full table is in MIX-TEST-RESULTS.json (per_config_table).

## 5. Sensitivity: if joining the steel and the plastic adds a counted part (ASSUMPTIONS)
The model does not count a joining step. Two ASSUMPTIONS, not published figures, test what happens if it did: joining adds 1 bought part per bar (fasteners or adhesive), or joining adds 1 made part per bar (a facing or insert made and fitted). Any joining part can only add cost or custom parts, so it can only lower the mix.

| Joining case | Case | Tier | Best mix | Best single | Gap |
|---|---|---|---|---|---|
| join adds 0 (same model) | worst | 1 cheapest-best | 0.1896 | carbon steel 0.1896 | 0.0000 |
| join adds 0 (same model) | worst | 2 cheapest-fastest | 0.1667 | carbon steel 0.1667 | 0.0000 |
| join adds 0 (same model) | worst | 3 cheapest-fastest-best | 0.1896 | carbon steel 0.1896 | 0.0000 |
| join adds 0 (same model) | worst | 4 cheapest-best, US supply | 0.1678 | UHMW-PE 0.1896 | -0.0218 |
| join adds 0 (same model) | worst | 5 cheapest-fastest, US supply | 0.1475 | UHMW-PE 0.1667 | -0.0192 |
| join adds 0 (same model) | worst | 6 cheapest-fastest-best, US supply | 0.1678 | UHMW-PE 0.1896 | -0.0218 |
| join adds 0 (same model) | mid | 1 cheapest-best | 0.3568 | carbon steel 0.3568 | 0.0000 |
| join adds 0 (same model) | mid | 2 cheapest-fastest | 0.2000 | carbon steel 0.2000 | 0.0000 |
| join adds 0 (same model) | mid | 3 cheapest-fastest-best | 0.3442 | carbon steel 0.3442 | 0.0000 |
| join adds 0 (same model) | mid | 4 cheapest-best, US supply | 0.3157 | UHMW-PE 0.3568 | -0.0410 |
| join adds 0 (same model) | mid | 5 cheapest-fastest, US supply | 0.1770 | UHMW-PE 0.2000 | -0.0230 |
| join adds 0 (same model) | mid | 6 cheapest-fastest-best, US supply | 0.3046 | UHMW-PE 0.3442 | -0.0396 |
| join adds 0 (same model) | best | 1 cheapest-best | 0.9179 | carbon steel 0.9179 | 0.0000 |
| join adds 0 (same model) | best | 2 cheapest-fastest | 0.2500 | carbon steel 0.2500 | 0.0000 |
| join adds 0 (same model) | best | 3 cheapest-fastest-best | 0.5000 | carbon steel 0.5000 | 0.0000 |
| join adds 0 (same model) | best | 4 cheapest-best, US supply | 0.8123 | UHMW-PE 0.9179 | -0.1056 |
| join adds 0 (same model) | best | 5 cheapest-fastest, US supply | 0.2212 | UHMW-PE 0.2500 | -0.0288 |
| join adds 0 (same model) | best | 6 cheapest-fastest-best, US supply | 0.4425 | UHMW-PE 0.5000 | -0.0575 |
| join adds 1 bought part per bar (ASSUMPTION) | worst | 1 cheapest-best | 0.1580 | carbon steel 0.1896 | -0.0316 |
| join adds 1 bought part per bar (ASSUMPTION) | worst | 2 cheapest-fastest | 0.1429 | carbon steel 0.1667 | -0.0238 |
| join adds 1 bought part per bar (ASSUMPTION) | worst | 3 cheapest-fastest-best | 0.1580 | carbon steel 0.1896 | -0.0316 |
| join adds 1 bought part per bar (ASSUMPTION) | worst | 4 cheapest-best, US supply | 0.1399 | UHMW-PE 0.1896 | -0.0498 |
| join adds 1 bought part per bar (ASSUMPTION) | worst | 5 cheapest-fastest, US supply | 0.1264 | UHMW-PE 0.1667 | -0.0402 |
| join adds 1 bought part per bar (ASSUMPTION) | worst | 6 cheapest-fastest-best, US supply | 0.1399 | UHMW-PE 0.1896 | -0.0498 |
| join adds 1 bought part per bar (ASSUMPTION) | mid | 1 cheapest-best | 0.3058 | carbon steel 0.3568 | -0.0510 |
| join adds 1 bought part per bar (ASSUMPTION) | mid | 2 cheapest-fastest | 0.1667 | carbon steel 0.2000 | -0.0333 |
| join adds 1 bought part per bar (ASSUMPTION) | mid | 3 cheapest-fastest-best | 0.2754 | carbon steel 0.3442 | -0.0688 |
| join adds 1 bought part per bar (ASSUMPTION) | mid | 4 cheapest-best, US supply | 0.2706 | UHMW-PE 0.3568 | -0.0861 |
| join adds 1 bought part per bar (ASSUMPTION) | mid | 5 cheapest-fastest, US supply | 0.1475 | UHMW-PE 0.2000 | -0.0525 |
| join adds 1 bought part per bar (ASSUMPTION) | mid | 6 cheapest-fastest-best, US supply | 0.2437 | UHMW-PE 0.3442 | -0.1005 |
| join adds 1 bought part per bar (ASSUMPTION) | best | 1 cheapest-best | 0.8111 | carbon steel 0.9179 | -0.1068 |
| join adds 1 bought part per bar (ASSUMPTION) | best | 2 cheapest-fastest | 0.2000 | carbon steel 0.2500 | -0.0500 |
| join adds 1 bought part per bar (ASSUMPTION) | best | 3 cheapest-fastest-best | 0.3750 | carbon steel 0.5000 | -0.1250 |
| join adds 1 bought part per bar (ASSUMPTION) | best | 4 cheapest-best, US supply | 0.7178 | UHMW-PE 0.9179 | -0.2001 |
| join adds 1 bought part per bar (ASSUMPTION) | best | 5 cheapest-fastest, US supply | 0.1770 | UHMW-PE 0.2500 | -0.0730 |
| join adds 1 bought part per bar (ASSUMPTION) | best | 6 cheapest-fastest-best, US supply | 0.3318 | UHMW-PE 0.5000 | -0.1681 |
| join adds 1 made part per bar (ASSUMPTION) | worst | 1 cheapest-best | 0.1185 | carbon steel 0.1896 | -0.0711 |
| join adds 1 made part per bar (ASSUMPTION) | worst | 2 cheapest-fastest | 0.1000 | carbon steel 0.1667 | -0.0667 |
| join adds 1 made part per bar (ASSUMPTION) | worst | 3 cheapest-fastest-best | 0.0593 | carbon steel 0.1896 | -0.1304 |
| join adds 1 made part per bar (ASSUMPTION) | worst | 4 cheapest-best, US supply | 0.1049 | UHMW-PE 0.1896 | -0.0848 |
| join adds 1 made part per bar (ASSUMPTION) | worst | 5 cheapest-fastest, US supply | 0.0885 | UHMW-PE 0.1667 | -0.0782 |
| join adds 1 made part per bar (ASSUMPTION) | worst | 6 cheapest-fastest-best, US supply | 0.0524 | UHMW-PE 0.1896 | -0.1372 |
| join adds 1 made part per bar (ASSUMPTION) | mid | 1 cheapest-best | 0.2676 | carbon steel 0.3568 | -0.0892 |
| join adds 1 made part per bar (ASSUMPTION) | mid | 2 cheapest-fastest | 0.1250 | carbon steel 0.2000 | -0.0750 |
| join adds 1 made part per bar (ASSUMPTION) | mid | 3 cheapest-fastest-best | 0.1147 | carbon steel 0.3442 | -0.2295 |
| join adds 1 made part per bar (ASSUMPTION) | mid | 4 cheapest-best, US supply | 0.2368 | UHMW-PE 0.3568 | -0.1200 |
| join adds 1 made part per bar (ASSUMPTION) | mid | 5 cheapest-fastest, US supply | 0.1106 | UHMW-PE 0.2000 | -0.0894 |
| join adds 1 made part per bar (ASSUMPTION) | mid | 6 cheapest-fastest-best, US supply | 0.1015 | UHMW-PE 0.3442 | -0.2427 |
| join adds 1 made part per bar (ASSUMPTION) | best | 1 cheapest-best | 0.8111 | carbon steel 0.9179 | -0.1068 |
| join adds 1 made part per bar (ASSUMPTION) | best | 2 cheapest-fastest | 0.1667 | carbon steel 0.2500 | -0.0833 |
| join adds 1 made part per bar (ASSUMPTION) | best | 3 cheapest-fastest-best | 0.1987 | carbon steel 0.5000 | -0.3013 |
| join adds 1 made part per bar (ASSUMPTION) | best | 4 cheapest-best, US supply | 0.7178 | UHMW-PE 0.9179 | -0.2001 |
| join adds 1 made part per bar (ASSUMPTION) | best | 5 cheapest-fastest, US supply | 0.1475 | UHMW-PE 0.2500 | -0.1025 |
| join adds 1 made part per bar (ASSUMPTION) | best | 6 cheapest-fastest-best, US supply | 0.1758 | UHMW-PE 0.5000 | -0.3242 |

With either joining assumption the mix falls behind the best single-material bar in all six tiers in every case.

## 6. Published properties (context only, not used in any score)
| Property | Published figure | Source |
|---|---|---|
| UHMW-PE sand slurry abrasion index (1018 steel = 100) | 10 | Mitsubishi Chemical Advanced Materials TIVAR 1000 UHMW-PE ASTM product data sheet, https://qcprecision.com/wp-content/uploads/2020/03/UHMW-DS.pdf |
| UHMW-PE dynamic coefficient of friction, dry vs steel | 0.12 | same TIVAR 1000 data sheet (QTM 55007) |
| UHMW-PE specific gravity | 0.930 g/cc (ASTM D792) | same TIVAR 1000 data sheet |
| UHMW-PE tensile modulus | 0.552 GPa (ASTM D638) | same TIVAR 1000 data sheet |
| Sand slurry relative volumetric abrasion, UHMW-PE = 100 | carbon steel 160 (carbon steel specific gravity 7.45) | Redco UHMW engineering data, https://www.redwoodplastics.com/wp-content/uploads/2010/03/uhmw-engineering-data.pdf |
| Kinetic friction | mild steel on mild steel .25-.35; mild steel on UHMW-PE .12-.20 (ASTM D1894) | same Redco data |
| Iron and steel net import reliance, 2025 estimate | 13 % | USGS Mineral Commodity Summaries 2026, Iron and Steel (runs-dec10/usgs/mcs2026-iron-steel.pdf) |
| Bonding or joining cost, UHMW-PE to steel | no published figure found; not used | - |
| Cost per kg | not used; the model cost index counts parts, not mass or price | - |

These published figures point one way on wear and sliding: UHMW-PE shows lower sand-slurry abrasion loss than steel (10 against 1018 steel = 100 on the TIVAR sheet; carbon steel 160 against UHMW-PE = 100 on the Redco sheet) and lower kinetic friction against mild steel. A UHMW-PE facing (MIX-A) or UHMW-PE body (MIX-B, MIX-D) could therefore help wear and drag, while a carbon steel core or edge could add stiffness (UHMW-PE tensile modulus 0.552 GPa) or hold tips, pins or diodes. The model has no wear, friction or stiffness term, so none of this is in the scores. It would need a bench test to become a number.

## 7. Answer to "is a mix worth it?"
- In the same six-tier model, no mix beats a single-material bar in any tier or case.
- Tiers 1-3: mix ties carbon steel and UHMW-PE (gap 0.0000).
- Tiers 4-6 (U.S. supply), no sensing: mix equals carbon steel and is behind UHMW-PE, because the steel in the mix brings the 13 % iron and steel reliance.
- Any setup with tip diodes: all materials tie, because the diode reliance (silicon 50 %, gallium 100 %) is higher than the shaper materials.
- If joining adds a counted part (ASSUMPTION), the mix is behind in every tier.
- A possible wear or friction gain for a UHMW-PE face is published as a material property (section 6) but is outside this model: leftover to watch.

## 8. Claim 76
No mix earned a place in the scores, so no claim 76 is proposed from this test. For reference, claim 57 already says a part "is made of one material or of a combination or hybrid of materials chosen for the medium", and the description 6.11 says every part "may be made of any one material or of a combination or hybrid of materials 9610, chosen for the medium", so a mixed bar is already within the disclosed options. Whether to add a specific mixed-bar dependent claim anyway is the call.

## 9. Leftovers to watch
- Ties, gap 0.0000: mix vs carbon steel in all tiers; mix vs UHMW-PE in tiers 1-3; mix vs both in tiers 4-6 when tip diodes are used. A tie is not a loss; keep the mixes selectable.
- Wear and friction: published UHMW-PE sand slurry index 10 (1018 steel = 100) and carbon steel 160 (UHMW-PE = 100); kinetic friction mild steel on UHMW-PE .12-.20 vs mild steel on mild steel .25-.35. Not in the model. Gap: no bench wear or drag test of a mixed bar in the lane carrier.
- Stiffness: UHMW-PE tensile modulus 0.552 GPa; bar deflection under carrier load not modelled for any material.
- Joining: no published bonding or joining cost found; the joining sensitivity uses ASSUMPTIONS of 1 bought or 1 made part per bar.
- Facing thickness or share of steel vs plastic in a mixed bar: not a term of the model, not walked.
- MIX-D with fixed teeth: carbon steel teeth on a UHMW-PE bar is scored the same as the other mixes (same two materials).
- UHMW-PE U.S.-made count (reliance 0) rests on "no USGS figure", as in the original run.
- Carried from the Dec 10 run: ASSUMED sensing credit and made-part weight; real costs in dollars.
