## 19. Random-number fix: old vs new

**In plain words:** the light-link model used one shared stream of random numbers, so an answer could change slightly depending on what ran before it. Each link now gets its own fixed stream, so the same design always gives the same answer. We reran everything. Almost nothing moved; small cells moved the most.

- **Fix:** in `work-rngfix/prism-concept/verification/redesign.py`, `link()` now wraps the original `_link()` and gives each call its own generator, `np.random.default_rng([23, crc32(repr(key))])`. Originals are untouched.
- **Rerun:** full chain (ceiling-v4 → gpu-v5 → base-v6 27 variants → tiers → cost/supply → tables), 21:55–22:40 PST.

| Number | Before | After | Change |
|---|---|---|---|
| Gen-2 near package (ceiling-v4) | 6,412.8 | 6,374.4 | −0.6 % (climb picked laser efficiency 0.25 instead of 0.2) |
| Gen-2 ceiling package | 14,352.4 | 14,352.4 | 0 |
| Gen-2 ceiling rack S3 / S6 (per kW) | 125.6 / — | 125.2 / 117.7 | −0.3 % (20.3× / 19.1× VR) |
| Gen-2 Best T4 delivered | 14,729.7 | 14,754.3 | +0.2 % |
| Gen-2 Middle T4 | 4,224.0 | 4,262.4 | +0.9 % |
| Gen-2 Value T2 workstation | 158.2 | 175.1 | +10.7 % |
| Gen-2 Value T1 edge | 53.0 | 55.3 | +4.3 % |
| Tiers, Gen-2 Best package geo-mean | 1,008.8 | 1,035.2 | +2.6 % |
| Tiers, Gen-2 In-between rack geo-mean (per kW) | 71.1 | 70.1 | −1.4 % |
| All Gen-1 cells | — | — | 0 % |

The large changes in the small T1/T2 cells match the ±2.8 % randomness measured earlier, plus a different climb path. **Use the RNG-fixed numbers from now on.** The full table, including the shape-merged column, is in `results/compare_runs.md`.
