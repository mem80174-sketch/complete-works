# Addendum — the picks, two new rows, airship dual mode + mission load planner
PRIVATE.. 100% the. Nothing filed or sent.

**The words:** card "New choices #159–#167 Yes to all … … own rows"; .

**Added (in the order: add → combines → tests/sims)**
- #159–#167 recorded as PICKED = the in the sealed suggestions file; registry keys PICK159–167.
- Sealed pick #131 (desal flex): oversizing dropped; it is now flex at normal size (that is what the v2.1 water sim already uses, so its numbers don't change).
- New master rows: **#323 Sun ring**  and **#324 Giant spider carrier** (///). The earlier notes under #322/#305 stay as history.
- Carrier P default = rotor + lift-jet on short hops; airship for long range only, with **both modes switchable per trip**.

**Mission load planner (carrier_mission_planner_316)** — 7 test loads, 50–2,200 km, 383 small spiders. Round trips with reserve.

| Case | Before (rotor short hops + airship in max-range mode only) | After (planner picks a mode per load) |
|---|---|---|
| Worst | 353.9 h | 268.8 h (−24%) |
| Mid | 118.1 h | **104.8 h (−11%)**, 0 loads left |
| Best | 59.8 h, 1 load out of reach | 59.8 h, same load out of reach (the best-case bigger airship has a shorter range, 4,312 km) |

Mid plan: 50 and 100 km → rotor+jet; 300, 800 and 1,200 km → airship max spiders (63 small); 1,800 and 2,200 km → airship max range (4,625 km). Single-mode fleets: max-spiders only leaves 2 loads unserved; rotor+jet only leaves 5.

**Combine + checks:** 1,615 items (324 rows, 160 picks), 2,606,610 pairs, 0 skipped; private nuclear 342,380 pairs, 0 skipped (counts only). 2,446 log entries, and the card at 1.0 coverage. 265 sims registered, all re-run, 0 errors; 23 tests OK; **needs_sim 0**.
