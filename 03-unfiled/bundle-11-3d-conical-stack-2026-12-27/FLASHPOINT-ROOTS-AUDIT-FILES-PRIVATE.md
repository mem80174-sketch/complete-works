# Inclusion / coverage / no-misses / low-ranked summary -- - (PRIVATE)

## Inclusion matrix
| Idea | Verbatim words | Earliest id | Where included | Sims | Status |
|---|---|---|---|---|---|
| Tapered tree/root/vein all-direction spreading | "?" |, | Bundle 10 Sec. 8C.6, Claim 94, Table 14 | sim_flashpoint_roots_maxloops.py (taper, cooling) | Included |
| Unequal direct-to-exit paths + Flashpoints | "." |, | Bundle 10 Sec. 8C.6, Claims 95-96, Table 14 | same (routes, Flashpoint placement) | Included |
| Step 4 max ceiling loops | "Step4 please max ceiling loops" |, | STEP4-FLASHPOINT-ROOTS-MAXLOOPS-PRIVATE.md/.json; 7 optimization loops | step4/run_step4_flashpoint_roots_.py | Done |
| Fold into Bundle 10 |  |, | Bundle 10 Sec. 8C.6 | n/a | Done |

## Sim coverage
- B10_TAPER_ROOT_VEIN: taper_eval (power/fluid, data floor), cooling_pump, cooling_equal_volume.
- B10_UNEQUAL_DIRECT_EXIT: path_stats (manhattan vs direct), HoldGate release skew, D/P capillary.
- B10_FLASHPOINT_EXIT: flash_energy for centralized / staged_mid / exit_bay_before_pad / exit_pad; deep exponents symbolic.
- HSYLCTL1 + recapture: Loop 6 utilization-only scheduling and bounded recapture.

## No-misses
- 4 new messages checked; 4 ideas/instructions found; 4 included; 0 missing.

## Low-ranked / honest limits
- Fixed-trunk branch narrowing raises cooling pumping proxy (+154.86% half taper, +1524.75% full taper); only equal-volume Murray sizing helps cooling.
- D/P capillaries cost ~1% energy (Loop 5 -0.045% relative) in exchange for fault delivery.
- Unequal direct paths do not change percentage savings vs same-path baseline; they cut absolute path 23.6%.
- Flashpoint area and conversion energy not in wire proxy; off-chip full-width pad drive still needed if consumer requires it.
- Secret/sealed/nuclear/Syldrun-secret crossings kept private only.
