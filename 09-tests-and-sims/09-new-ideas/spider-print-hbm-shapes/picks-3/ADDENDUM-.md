# ADDENDUM- — #179 picked for C tier only

PRIVATE. (America/Los_Angeles). Nothing filed or sent. No codes recorded.

**The words (, verbatim):** "For C. Yes" — answering sealed choice #179.

#179 is the for **C only**. C ships hex+channel HBM modules on a standard rectangular interposer first, so hex dicing tools are not on the critical path. **M and P are unchanged.** The M half of #179 stays unpicked. #178 stays unpicked. Sim: pick179_C_rect_interposer_331. Registry keys PICK179 / PICK179-C. 281 library sims; 280 clean (same pre-existing `LIB-_sectors_92`). **needs_sim 0.**

## Lean C, M, P (memory combo, updated)

Baseline = today's flat racked stack (thermal 1.0, packing 1.0). Thermal rise lower is better; packing and yield higher are better.

| Tier | Combo | Thermal rise (W/M/B) | Packing (W/M/B) | Yield (W/M/B) |
|---|---|---|---|---|
| **C (updated, #179)** | **hex+channel modules on a standard rectangular interposer** | **0.70 / 0.45 / 0.28** (was 1.20 / 0.97 / 0.82) | **0.88 / 1.02 / 1.12** (was 0.95 / 1.05 / 1.12) | **0.40 / 0.68 / 0.85** (was 0.55 / 0.78 / 0.90) |
| M (unchanged) | #170+#171 hex + channels in #72 and #153 | 0.70 / 0.44 / 0.27 | 1.00 / 1.17 / 1.32 | 0.35 / 0.53 / 0.70 |
| P (unchanged) | #173+#171 capsule + channels, only if thinning works | 0.55 / 0.35 / 0.22 | 0.85 / 1.02 / 1.18 | 0.08 / 0.15 / 0.28 |

C also avoids an assumed 2 / 5 / 8 months of hex-dicing-tool wait (public-order tool lead, not a vendor quote). C packing is a bit below M because a rectangular interposer wastes corners in the #72 honeycomb racks. C yield is better than M (0.68 vs 0.53) because C does not take the hex-dicing yield hit.

Factory and Switchoff combo numbers from are unchanged: factory building-ready mid C 9.9 / M 5.85 / P later 3.15 months; electronics-dead Switchoff trip mid C 95 / M 99.5 / P 99.95%.

Nothing filed. No codes recorded.

## ERRATA — #178 is now the 

The addendum above said #178 stays unpicked. picked #178 with both (a) and (b) kept switchable. See../picks-/ADDENDUM-.md. C/M/P memory numbers in the table above are unchanged. Nothing filed.
