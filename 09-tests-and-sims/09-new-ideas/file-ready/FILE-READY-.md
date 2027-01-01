# FILE-READY — summary (private)

Tuesday, December 1, 2026 (PT). The ask : "". Nothing filed, paid, sent or contacted. PN-9A and the filed packets were not touched.

## Packets
| Docket | Name | Item | Spec pages | Drawing sheets | Total | Claims | Fee |
|---|---|---|---|---|---|---|---|
| JX-PPA-038 | PN-9B | #378 plug-in memory stick family | 8 | 8 | 16 | 10 | $65 (3005) |
| JX-PPA-039 | PN-9C | #379 exhaust-heat lane (#260 #330 #331 #348) | 9 | 8 | 17 | 12 | $65 (3005) |

## #378 after max-improve (sim)
- Path A stick, DDR5-5600: 3.36 / 5.94 / 11.71 W without Syldrun, which is 0.57 / 1.01 / 1.99x of the 5.9 W budget (best / mid / worst). With Syldrun at 0.7, mid is 4.32 W (0.73x). Worst case at 0.5 is 1.04x.
- Path A, DDR5-8000, mid: 1.4x without Syldrun, 1.01x at 0.7, 0.75x at 0.5.
- Path B, x8: link + towers 6.62 W, leaving 18.4 W (25 W slot) or 33.4 W (40 W 2T slot) for the controller core.
- Path B, x16 card: 13.24 W, leaving 61.8 W of 75 W.
- Path C fits as-is.
- Limit: Bandwidth: AT LIMIT - each path is capped by its slot link (44.8/64 GB/s DIMM, 31.5 GB/s x8, 63 GB/s x16); Syldrun cannot exceed the link. Power: fits on B and the x16 card with wide headroom; DIMM path A at DDR5-5600 is 1.01x at mid without Syldrun (borderline) and 0.73x with Syldrun 0.7; worst-case interface energy needs Syldrun 0.5 to reach 1.04x; DDR5-8000 needs Syldrun (1.40x without, 1.01x at 0.7, 0.75x at 0.5). Height of towers under 31.25 mm and capacity per stick are NOT modelled (needs sim/bench).

## #379 exhaust lane after max-improve (sim / public physics), worst / mid / best
- Carnot: 43.01 / 55.71 / 65.85 %
- C (thermoelectric skin): 5.261 / 12.375 / 19.893 % electric
- M (cascade): 51.8 / 73.0 / 87.6 % of the heat put to use, which is 11.21 / 19.9 / 28.35 % work-equivalent
- P (split cell): exhaust heat can pay a recharge heat share of at most 10.7 / 14.3 / 19.2 % (JANAF). At 250 C the lane is off; at 400 C it needs a bench check.
- Limit: AT LIMIT for electricity: Carnot 55.71% at mid (43.0/55.7/65.9% worst/mid/best); a TE skin reaches 5.3/12.4/19.9% and the cascade 11.2/19.9/28.4% work-equivalent. Heat USE reaches 51.8/73.0/87.6% only because leftover heat is used as heat (share ASSUMED). The ion-ceramic P mode does not turn heat into power; it lets exhaust heat keep the cell conductive and, in reverse, pay up to 14.3% (400 C) / 19.2% (600 C) of the splitting energy as heat instead of electricity (thermodynamic ceiling, JANAF). Further gains need bench data (real ZT, real heat demand, real cell losses).

## Files
- Packets: ../packet-JX-PPA-038-PN-9B/ and ../packet-JX-PPA-039-PN-9C/
- Scripts: scripts/ (s1_maximprove.py, pk.py, b_pn9b.py, b_pn9c.py, b_docs.py)
- Sim output: outputs/maximprove_.json
- Source: sources/NIST-JANAF-H-064-water-gas.txt
- Sealed: OPTIONAL-IMPLEMENTATIONS--SEALED.md
