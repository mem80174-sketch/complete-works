# STEP4 — max-count sweep and unit-level improvement of TwinPaths and HoldGates

**As of:**, America/Los_Angeles.  
**Inventorship:** 100% the project. review is not a co-inventor.  
**Not a filing. Not a measured close. No invented ev.**

## What was asked

Verbatim : ""

This extends (more TwinPaths / a quad-path, more or improved HoldGates, stacking and/or rotating).

## Fold

Not a new unique invention row. Two the knobs, folded into already-logged **#8**, **#9**, **#10**, and **#148**, extending HQUADPATH1 / HIMPHG1 / HSTACKROT1:

- **HMAXSWEEP1** (public pair PMAXSWEEP1): take TwinPaths and HoldGates to their max amounts — quad, 6, 7, 8, etcetera, and the same for HoldGates — as a parameter sweep.
- **HUNITIMP1** (public pair PUNITIMP1): see whether the TwinPath and HoldGate **units themselves** can be improved, not only using more of them.

Public scaling of lane or channel count, and ordinary incremental path-pair or latch improvements standing alone, are PUBLIC, not the.

## Honest first-order physics (illustration only, not measured)

Let per-lane raw capacity be `C_lane`. For count `N`, raw capacity is `C = N · C_lane`. Utilization `u` is in `(0, 1]` and residual retry/loss `r` is in `[0, 1)`. Useful throughput is:

`T = C · u · (1 − r)`

Raw `C` can scale with lane or gate count. `T` stays bounded. Adding units adds area, heat, and power. The **per-lane physical limit is not beaten** by adding more units. Diminishing returns apply: as `N` grows, heat and area can reduce effective `u`, so `T` need not grow in proportion to `N`.

There is **no invented on-paper maximum** `N` (6, 7, 8, or any larger count) that closes leftover path cap 1.167. A practical max is packaging- and heat-limited and **needs_measurement**.

A better TwinPath or HoldGate **unit** can, in principle, raise `u`, cut `r`, or modestly raise per-lane capability, always under 100%. That is a **direction only**. A sim cannot invent a measured unit improvement or a leftover close. Amounts need real measurement. Recapture of unused return stays `≤` that unused return. No over-unity.

A teaching sweep of `N = 2, 4, 6, 7, 8, 12, 16` (ideal constant `u,r`, plus a qualitative diminishing-returns band whose tax parameter is teaching-only and **not** measured) is in `s4b__max_sweep_and_unit_improvement.py`. Those `T` figures are illustrations. They are **not** leftover ev numbers and they **do not move** the adopted headlines.

## Verdicts

| Question | Verdict |
|---|---|
| Does the max-count sweep close path cap 1.167? | **No. Direction only. Unchanged.** |
| Do unit-level TwinPath / HoldGate improvements close path cap 1.167? | **No. Direction only. needs_measurement. Unchanged.** |
| Energy door 1.875 vs 2.8 | **Not closed. Unchanged.** |
| Store-feed 1.198 / generous 1.258 | **Not closed. Unchanged.** |

CARD1 and CARD2 stay open. Nothing filed or paid.
