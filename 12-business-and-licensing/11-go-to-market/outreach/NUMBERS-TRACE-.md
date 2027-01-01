# Number trace to FILED applications , Dec 1, 2026 PT

**PRIVATE.** Filed set: all earlier filings (PPA-1 to PPA-20D, FS-A to FS-G, PN-3, PN-4, PN-6, PN-7, PN-8A, PN-8BC, PN-8D, PN-8E1, PN-8E2) plus PN-9A 64/210,233 and PN-9B 64/210,235. PN-9C (#379, heat-activated split cells) is NOT filed and no figure here depends on it (checked: the figures come from the GPU-block ladder, the fin sweep, the Bloom comparison and the spidey-builders sim; none from run-heat-split-cell-). No sealed, secret, military, nuclear or PN-8H / PN-5 items.

| # | Figure on the pages | Source file (private) | Traces to (filed) | Status |
|---|---|---|---|---|
| 1 | 600 W lowest version 3.2 to 8.3 PF vs 1.01 PF (RTX PRO 6000, public) | run-gpu-block-/BUILD-CHAIN-LADDER-.md, T2 row 1C (3.2 / 4.5 / 8.25) | PN-9A spec ladder table, same row; claim 14 (own-processor version) | KEEP |
| 2 | 130 W lowest edge version 0.69 to 1.79 PF vs 0.517 PF (Jetson Thor, public) | same, T1 row 1C | PN-9A ladder table, same row | KEEP |
| 3 | Entry option equal PF at 15.6 to 29.3 % less power | same, step 0 rows | PN-9A ladder table (step 0) and options table (saved 15.6-29.3 %); claim 14 (partial version fitted around a third-party part) | KEEP |
| 4 | NEW: next-generation processor unit, lowest version, 600 W: 3.9 to 12.4 PF (mid 6.2) vs 1.01 PF | same, T2 row 4C (3.86 / 6.18 / 12.37) | PN-9A ladder table, same row | KEEP, patent pending |
| 5 | NEW: same unit at 1.8 kW: 11.6 to 29.9 PF (mid 18.6) vs 17.5 PF (Rubin, public; its power not official) | same, T4 row 4C (11.58 / 18.55 / 29.88) | PN-9A ladder table, same row | KEEP, patent pending |
| 6 | Heat removal up to about 193 W/cm2 (water, 20 K rise, mid case) | run-fin-hybrids-/RESULTS-.md: best single plate (offset-strip, water) 1,928,248 W/m2 = 192.8 W/cm2; the series hybrid 1,934,114 is a variant not in the filing | PN-3 64/209,221: offset-strip plate (claim 2), water as working liquid (claim 3) | KEEP; model assumes a mid pumping class |
| 7 | Efficiency add-on +1.1 / 1.8 / 2.9 points (assumed inputs) | run-bloom-fp64-/RESULTS-.md, heat-reuse row (sim) | PPA-17 64/206,028: waste-heat harvest and reuse loop (row INV106) | KEEP with caveat: the converter is public technology at assumed 3/5/8 %, so the gain is not exclusively the; label says assumed inputs |
| 8 | Fleet uptime 97.4 to 99.9 % vs about 60 to 70 % for a single machine leaving site to refuel | spidey-builders-/RESULTS-.md (resupply 50 / 20 / 5 km) | PPA-20D 64/209,236 (hive and resupply rows PICK98, PICK99, HWTSPIDEY1, at general level), PPA-19 64/209,179, PN-8E2 64/209,410 section 9 numeral 6111 | KEEP; general-level support, so counsel should confirm; military deltas excluded |

## Taken OUT
- **49 / 57 / 62 % power efficiency vs about 40 % generator set** (was on Crusoe v3): rests on a public fuel-cell and gas-turbine design (PUB-SOFC, "not the alone") with an unresolved size assumption flagged in the Bloom report. Weak trace to anything the; removed from all pages.
- **"77 of 79 options beat or equal the market"**: the count includes the held wafer-scale rung and superseded rows that are not in the filed PN-9A table, so it cannot be traced; removed. (PN-9A's table has fewer rows.)
- **1.14x Rubin and about 2x per watt (1.8 kW, M and P tiers):** the M and P rows are labelled military and private tiers, and the per-watt statement assumes the same chip node and is not in the PN-9A table; replaced by the lowest-version figure (#5), which is in the filed table.
- **Emulated FP64 about 3x B300:** the FP64 mode is not in PN-9A and rests on a public paper and a carried-over efficiency fraction; removed.
- Anything about #379 exhaust split cells, PN-9C, the wafer-scale P-max, qubit and altermagnet placements: absent.

## Cautions for counsel and project
- Processor figures (#1 to #5) are in the advanced-computing class under export rules (HELD-FOR-COUNSEL note in the PN-9A packet). A performance figure in an email to a US company is not technical data, but counsel should confirm before sending, and nothing goes outside the US without her check.
- #8 and #7 are supported only at general level or by a public converter; keep the "model estimate, not benched" and "assumed inputs" labels.
