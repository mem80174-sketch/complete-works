# Software optimal amounts, 18 Nov 2026 (software only; inventions paused)

All figures are modeled stand-ins (A). Generated Pacific Time. Worst case is the rule: the build value is the worst-case optimum, unless a change gains under 0.1% (then the value stays). Gains are shown against the value where provided one; where only a test value or no value existed, the gain is against that stand-in and is NOT a gain over the work.

**Method.** Coordinate descent in four coupled groups (brains/observers/waits, routes/spares, filters/quick-dump/retries, shadows) plus shadow brains, repeated until the largest worst-case gain in a pass was under 0.1% (every group converged within 2 passes: the last pass of each moved nothing). Rerun from a fresh cache: **identical picks and identical per-case optima**. Tests: 105 pass.

## 1. Tunables with the value as the baseline

| Tunable | Baseline | Build value (worst-case rule) | Optimum worst / middle / best | Gain vs baseline worst / middle / best |
|---|---|---|---|---|
| Number of working brains | 3 | **3** | 3 / 2 / 1 | 0.0% / +5.4% / +21.9% |
| Veins branches per level | 8 | **8** | 8 / 8 / 8 | 0.0% / 0.0% / 0.0% |
| Global spare share of lanes and routes | 0.05 | **0.05** | 0.05 / 0.015 / 0.005 | 0.0% / +3.3% / +4.5% |
| Checks applied per item (layers used as filters) | 6 | **6** | 6 / 6 / 6 | 0.0% / 0.0% / 0.0% |
| Repeats (return fire) per word | 2 | **2** | 0 / 0 / 0 | 0.0% / 0.0% / 0.0% |
| Keys in the DMZ key mesh, Commercial | 3 | **2** | 2 / 2 / 1 | +2.1% / +13.5% / +16.3% |
| Keys in the DMZ key mesh, Military | 3 | **3** | 3 / 2 / 2 | 0.0% / +12.4% / +13.6% |
| Keys in the DMZ key mesh, Private | 3 | **3** | 3 / 2 / 2 | 0.0% / +13.3% / +13.6% |
| Sealed copies per cloud, Commercial / US | 1 | **2** | 2 / 2 / 1 | +81.8% / +14.1% / 0.0% |
| Sealed copies per cloud, Commercial / allies | 1 | **2** | 2 / 2 / 1 | +81.8% / +14.1% / 0.0% |
| Sealed copies per cloud, Commercial / global | 1 | **2** | 2 / 2 / 1 | +81.8% / +14.1% / 0.0% |
| Sealed copies per cloud, Military / US | 1 | **3** | 3 / 2 / 2 | +923.3% / +187.1% / +17.1% |
| Sealed copies per cloud, Private / US | 1 | **3** | 3 / 2 / 1 | +216.4% / +42.2% / 0.0% |

Reading: the saved values hold in the worst case for brains (3), branches (8), spares (5% worst, though 1.5% middle and 0.5% best), filter depth (6) and retries (2; the gain from changing is under 0.1% everywhere). Sealed copies per cloud: one copy loses to 2 (Commercial) or 3 (Military, Private) in the worst case, and the middle case wants 2; this follows the tier line (Military and Private are US only). Commercial mesh keys: the model prefers 2 over the 3 by 2.1% worst case. That changes the 'any 2 of 3' threshold, so it is a numbered choice below, not a quiet change.

## 2. Tunables where only a test value existed (optimum only, not a gain over the work)

| Tunable | Baseline | Build value (worst-case rule) | Optimum worst / middle / best | Gain vs baseline worst / middle / best |
|---|---|---|---|---|
| Observer: share of events seen / feed every N events | (1.0, 10) | **(1.0, 5)** | (1.0, 5) / (0.5, 2) / (1.0, 2) | +9.8% / +25.9% / +25.4% |
| Units serving the priority wait | 2 | **12** | 12 / 6 / 2 | +457.6% / +235.7% / 0.0% |
| Quick-dump layer: lane capacity / speed-up | (3, 4) | **(12, 8)** | (12, 8) / (8, 8) / (4, 8) | +235.6% / +171.2% / +91.1% |

## 3. Added by the later ideas (no number on record)

| Tunable | Baseline | Build value (worst-case rule) | Optimum worst / middle / best | Gain vs baseline worst / middle / best |
|---|---|---|---|---|
| Read-only sub-observers beside the main observer | 0 | **2** | 2 / 2 / 2 | +22.6% / +706.9% / +163.7% |
| Temporary shadow brains: (max alive, spin-up backlog in job-times, life in jobs) | (0, 1.0, 300) | **(2, 0.5, 30)** | (2, 0.5, 30) / (1, 0.25, 10) / (2, 0.25, 30) | +180.5% / +84.0% / +35.5% |
| Shadow entries on the short path (cap) | none | **none** | 16384 / 16384 / 4096 | 0.0% / 0.0% / 0.0% |
| Shadow expiry (lookups unused) | none | **30000** | 30000 / 30000 / 30000 | +0.7% / +1.0% / +0.6% |
| Long-path uses before a command moves to the short side | none | **none** | none / 2 / 2 | 0.0% / +0.5% / +1.8% |

**Brain count .** At equal total capacity with brain failure counted: **3 mains win the worst case, 2 win the middle, 1 wins the best case.** One main wins only when brains rarely fail and load is light. the condition ('if one main is better') therefore holds in the best case only. Sub-observers (read-only, one area each, one-way feed to the main observer) were tested in all three cases: learning steps -50.8% / -76.9% / -57.6%, main observer load -42.9% / -73.5% / -51.5%, live path identical, 20/20 write or pull attempts refused. Build: 3 mains plus 2 sub-observers (the sub-observers cost nothing in the live path).

**Shadow brains .** Temporary, sealed, owner-only. Peak speed gain +185% / +58% / +13% (mean time) and +295% / +151% / +59% (high-priority time), worst / middle / best. 0 leaks in 1,400 probes, 0 leftover entries after expiry. Amounts above (max alive, spin-up backlog, life in jobs) are the optimum of my stand-in costs; **their lengths of life stay TODO(project)**.

## 4. Sensitivity cases (none adopted; the open questions)

- Shadow expiry (lookups) per sensitivity low / mid / high, worst case: 30000 / 30000 / 3000.
- Temp-cloud life per sensitivity low / mid / high, worst case: 100 / 100 / 100 ticks.
- Card 1 pad extent: LCM-wide pad overhead 1500.0% worst case versus next-whole-slot pad 0.0015%. Both fit and round-trip exactly. Open.
- Branches beyond 8: the saved engine has no per-switch size cost, so it rises without limit (flat); with a size cost it is flat from 8 upward. Only 2, 4, 8 are validated, so 8 stays.
- Spare share by lane count (worst case): 1,024 lanes 6.0%, 2,048 lanes 5.5%, 4,096 and 8,192 lanes 5.0%.
- Halving or doubling the outage and leak weights moves copies and keys by at most one step (Military copies 3 to 4 at x2).

## 5. Cards and orders

Cards 1 to 4 are closed on the readings logged; the pad extent and `convert_format` stay open. Card 6 hybrid: **fixed order** for load, store, wait and jump; **tailored orders** for add, subtract, multiply, divide, convert and compare. Temp clouds: 0 leaks, 0 leftovers.

## 6. Iteration log
- G1 pass 1: largest worst-case gain 457.6%; changes: observer_share (1.0, 10) to (1.0, 5), wait_units 2 to 12, sub_observers 0 to 2
- G1 pass 2: largest worst-case gain 0%; changes: none
- G2 pass 1: largest worst-case gain 0%; changes: none
- G3 pass 1: largest worst-case gain 235.6%; changes: quickdump (3, 4) to (12, 8)
- G3 pass 2: largest worst-case gain 0%; changes: none
- G4 pass 1: largest worst-case gain 0.7015%; changes: shadow_ttl None to 30000
- G4 pass 2: largest worst-case gain 0%; changes: none
- G5 pass 1: largest worst-case gain 180.5%; changes: shadow_brains (0, 1.0, 300) to (2, 0.5, 30)
- G5 pass 2: largest worst-case gain 0%; changes: none
- Cloud copies and mesh keys: one pass per profile and region (separable, no coupling).
- Verify rerun from empty cache: identical.

## 7. Numbered choices of mine (not the ideas)

1. Keep 3 mains (worst-case rule) or switch to 2 / 1 when load and failure are mild.
2. Commercial mesh keys: keep the 3 or take 2 (+2.1% worst case, changes the threshold).
3. Shadow-brain defaults from the optimum above, pending the timer lengths.
4. Test-value tunables (observer feed, wait units, quick-dump lane) set at the optimum above.

## 8. Still open (TODO(project))

Card 1 pad extent; layer-to-check mapping; timer lengths per sensitivity (shadow, temp cloud, temp shadow brain); prices and the name; the non-number code choice; `convert_format`; the 'unordered' compare outcome and card 4 resolve odds (flagged readings).

## 9. Paused invention work

Paused at the START snapshot (SWSTACK / BRIEF optimal-START 20261118-162425). No invention, compound or fluid figure was changed. Claims v9 to v11 untouched. Nothing filed, sent or paid.
