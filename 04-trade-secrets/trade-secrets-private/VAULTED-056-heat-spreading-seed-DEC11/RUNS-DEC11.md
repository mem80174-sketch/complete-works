CONFIDENTIAL - TRADE SECRET OF the project

# RUNS, JX-PPA-056, Dec 11, 2026

Source runs: SUPER-COMBINE-DEC10-R2 and R3 (SIM-COVERAGE rows BA-K, BA-LMAX, BA-DT, BA-TEG, BA-SHAPE, CH1-TREE, CH1-TARGET). Labels as in the spec. No measured value is rounded.

| Row | Values (worst / mid / best) | Label |
|---|---|---|
| BA-K | 900 / 1000 / 1300 W/m/K; ratio to copper 2.244389 / 2.493766 / 3.241895 | PUBLISHED |
| BA-LMAX | 2.84605 / 21.213203 / 108.166538 mm useful half-width | DERIVED, inputs ASSUMED |
| BA-DT | 0.445556 / 0.401 / 0.308462 of copper's spreading drop | DERIVED |
| BA-TEG | 0.015422 / 0.047848 / 0.106575 converter efficiency | DERIVED, ZT ASSUMED |
| BA-SHAPE | 0.896217 / 0.989468 / 0.99918 fin efficiency, bar 4 mm x 1 mm | DERIVED |
| CH1-TREE | 0.320117 / 0.14048 / 0.037321 of straight-channel resistance | DERIVED |
| CH1-TARGET | 0.222222 / 0.363636 / 0.533333 share to one chosen spot of 8 | DERIVED |

Rechecks made today (Dec 11) with the standard relations: BA-TEG reproduces exactly with Tc 300 K and hot sides 350 K, 400 K and 500 K for ZT 0.5, 1.0 and 1.5 (the hot sides were not written in the R3 row; now stated in spec 6.4). BA-LMAX worst (k 900, t 0.1 mm, h 1e5) and best (k 1300, t 1 mm, h 1e3) reproduce as 3 x sqrt(k t / h); the mid inputs are not written in R3 and are left as "mid case".

Not run: world-best benchmark, primary-source re-read of the Physics World 900 and 1000 figures (the 1300 figure was opened today at Science, doi 10.1126/science.aat5522), bench measurement of a bonded seed.
