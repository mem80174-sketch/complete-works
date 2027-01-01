# Software optimal amounts, final version after to, 18 Nov 2026 (software only; inventions paused)

All figures are modeled stand-ins (A). Generated Pacific Time. Worst case is the rule: the build value is the worst-case optimum, unless a change gains under 0.1% (then the value stays). Gains are shown against the value where provided one; where only a test value or no value existed, the gain is against that stand-in and is NOT a gain over the work.

**Method.** Coordinate descent in four coupled groups (brains/observers/waits, routes/spares, filters/quick-dump/retries, shadows) plus shadow brains, repeated until the largest worst-case gain in a pass was under 0.1% (every group converged within 2 passes: the last pass of each moved nothing). Rerun from a fresh cache: **identical picks and identical per-case optima**. Tests: 136 pass (all parts, run after clearing every cache). Re-tuned after to with one model change (mesh keys now use the t-of-n model; see 3b); all other picks unchanged, last-pass gain 0.0% in every group.

## 1. Tunables with the value as the baseline

| Tunable | Baseline | Build value (worst-case rule) | Optimum worst / middle / best | Gain vs baseline worst / middle / best |
|---|---|---|---|---|
| Number of working brains | 3 | **3** | 3 / 2 / 1 | 0.0% / +5.4% / +21.9% |
| Veins branches per level | 8 | **8** | 8 / 8 / 8 | 0.0% / 0.0% / 0.0% |
| Global spare share of lanes and routes | 0.05 | **0.05** | 0.05 / 0.015 / 0.005 | 0.0% / +3.3% / +4.5% |
| Checks applied per item (layers used as filters) | 6 | **6** | 6 / 6 / 6 | 0.0% / 0.0% / 0.0% |
| Repeats (return fire) per word | 2 | **2** | 0 / 0 / 0 | 0.0% / 0.0% / 0.0% |
| Keys in the DMZ key mesh, Commercial | 3 | **2** | 2 / 2 / 1 | +30.1% / +13.6% / +16.3% |
| Keys in the DMZ key mesh, Military | 3 | **4** | 4 / 3 / 3 | +243.0% / 0.0% / 0.0% |
| Keys in the DMZ key mesh, Private | 3 | **4** | 4 / 3 / 3 | +67.3% / 0.0% / 0.0% |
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

**Shadow brains .** Temporary, sealed, owner-only. Peak speed gain +185% / +58% / +13% (mean time) and +295% / +151% / +59% (high-priority time), worst / middle / best. 0 leaks in 1,400 probes, 0 leftover entries after expiry. Amounts above (max alive, spin-up backlog, life in jobs) are the optimum of my stand-in costs; **their length of life is now set at run time **.

## 3b. The answers to (worst / middle / best)

** (adaptive main brains, 3 / 2 / 1).** Gain of the adaptive controller over a fixed 3, with a 2 job-time switching pause: -2.7% / -6.1% / +3.6% (worst / middle / best); with no pause +0.7% / +2.4% / +6.2%; break-even pause about 0.4 / 0.5 / 5 job-times. Fixed 3 stays the default; the switch pays only on light, steady load. Brains not main are read-only sub-observers. Rerun identical.

** (card 1 pad).** Next-slot pad, spread over the parts or on one side: both exact. Worst case sends 3.0M bits against 36.0M for the common-multiple pad (12x fewer), split 12x faster. Spread for short values (0.0 against 0.2 to 3.0 difference bits), one side for huge ones (spread gains under 0.1% of bits, 1.6x time). Hybrid kept. Rerun: every bit count identical (only wall-clock milliseconds vary).

** (timer decider).** Main brain, or all 3 by agreement / majority, against one fixed timer; total loss worst 0.122 fixed, 0.082 main, 0.066 vote, 0.069 hybrid, 0.064 auto; middle 0.034 / 0.022 / 0.025 / 0.019 / 0.021; best 0.022 / 0.0064 / 0.018 / 0.007 / 0.0068. Vote wins the worst case, a mix the middle, the main brain alone the best; the built `auto` follows them. Rerun identical.

** (mesh key count).** Model (A): each key is lost or compromised with chance 1e-2 / 1e-3 / 1e-4; a session passes when 2 of 2, 2 of 3, 3 of 4 or 3 of 5 keys mesh (every key in the group closes with another key of the group). Pick by case (Military and Private floor 3):

| Profile | Worst | Middle | Best |
|---|---|---|---|
| Commercial | 2 (best of 1 to 6: 2; +30.1% vs fixed 3) | 2 (best of 1 to 6: 2; +13.6% vs fixed 3) | 1 (best of 1 to 6: 1; +16.3% vs fixed 3) |
| Military | 4 (best of 1 to 6: 4; +243.0% vs fixed 3) | 3 (best of 1 to 6: 2; +0.0% vs fixed 3) | 3 (best of 1 to 6: 2; +0.0% vs fixed 3) |
| Private | 4 (best of 1 to 6: 4; +67.3% vs fixed 3) | 3 (best of 1 to 6: 2; +0.0% vs fixed 3) | 3 (best of 1 to 6: 2; +0.0% vs fixed 3) |

Security trade-off at the worst case: 2 keys compromise 1.0e-4 against 3.0e-4 for the 3, but deny 1.99% of good sessions against 0.03% and tolerate no failed key (3 tolerate 1). 4 keys (3 must mesh) compromise 4.0e-06 and deny 0.059%. 1 key (best case, Commercial only) has no mesh, only its own code lock, so any key holder passes. The floor of 3 holds for Military and Private in all three cases: no smaller count is no worse on both compromise and denial. The 'any 2 of 3' reading stays the 3-key rule. The old all-keys-must-be-stolen model said 2 keys gain 2.1% in the worst case; the shipped model (t of n) says 30.1%.

** (divide-by-zero word).** All 129 candidates (the 8 codes plus colour, alone and in combos of up to 3; combos send one word per code in parallel lanes and need all lanes to agree) at a slot-flip chance of 1e-2 / 1e-3 / 1e-4 (A); silent-wrong weighted 10,000 slot-times. **Winner: dots in the worst and middle cases, prime in the best case; build: dots.** Best combo is `binary+prime`, which loses to dots alone at the worst case.

| Code | Mean slots | Silent / detected, worst | Silent / detected, middle | Silent / detected, best | Score (worst) |
|---|---|---|---|---|---|
| dots | 5.50 | 1.48e-07 / 0.0585 | 1.50e-11 / 0.0060 | 1.44e-15 / 0.0006 | 0.1711 |
| tally | 5.88 | 1.48e-07 / 0.0585 | 1.50e-11 / 0.0060 | 1.44e-15 / 0.0006 | 0.1602 |
| prime | 3.50 | 1.52e-02 / 0.0242 | 1.55e-03 / 0.0024 | 1.55e-04 / 0.0002 | 0.0064 |
| roman | 6.75 | 1.35e-02 / 0.0544 | 1.43e-03 / 0.0056 | 1.43e-04 / 0.0006 | 0.0070 |
| braille | 6.00 | 2.17e-02 / 0.0368 | 2.24e-03 / 0.0037 | 2.25e-04 / 0.0004 | 0.0045 |
| alphabet | 5.00 | 2.19e-02 / 0.0271 | 2.24e-03 / 0.0027 | 2.25e-04 / 0.0003 | 0.0045 |
| binary | 3.00 | 2.97e-02 / 0.0000 | 3.00e-03 / 0.0000 | 3.00e-04 / 0.0000 | 0.0033 |
| oddeven | 3.00 | 2.97e-02 / 0.0000 | 3.00e-03 / 0.0000 | 3.00e-04 / 0.0000 | 0.0033 |
| colour | 3.00 | 2.97e-02 / 0.0000 | 3.00e-03 / 0.0000 | 3.00e-04 / 0.0000 | 0.0033 |
| binary+prime | 6.50 | 8.55e-05 / 0.0584 | 8.81e-07 / 0.0060 | 8.84e-09 / 0.0006 | 0.1289 |

Dots beat the stand-in (odd/even) by 5034% / 496% / 9.0% (worst / middle / best) because a flipped binary, odd/even or colour word is silently another valid kind, while a flipped dots word is almost always flagged. Rerun identical.

## 4. Sensitivity cases (none adopted; the open questions)

- Shadow expiry (lookups) per sensitivity low / mid / high, worst case: 30000 / 30000 / 3000.
- Temp-cloud life per sensitivity low / mid / high, worst case: 100 / 100 / 100 ticks.
- Card 1 pad extent: LCM-wide pad overhead 1500.0% worst case versus next-whole-slot pad 0.0015%. Both fit and round-trip exactly. Open.
- Branches beyond 8: the saved engine has no per-switch size cost, so it rises without limit (flat); with a size cost it is flat from 8 upward. Only 2, 4, 8 are validated, so 8 stays.
- Spare share by lane count (worst case): 1,024 lanes 6.0%, 2,048 lanes 5.5%, 4,096 and 8,192 lanes 5.0%.
- Halving or doubling the outage and leak weights moves copies and keys by at most one step (Military copies 3 to 4 at x2).

## 5. Cards and orders

Cards 1 to 4 are closed on the readings logged; `convert_format` stays open. Card 6 hybrid: **fixed order** for load, store, wait and jump; **tailored orders** for add, subtract, multiply, divide, convert and compare. Temp clouds: 0 leaks, 0 leftovers.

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
2. (Settled by : the key count is adaptive; see section 3b.)
3. Shadow-brain defaults from the optimum above (their timers are now decided at run time).
4. Test-value tunables (observer feed, wait units, quick-dump lane) set at the optimum above.

## 8. Still open (TODO(project))

Prices (market-based); the layer-to-check mapping and what each layer contains; `convert_format`; the key-mesh family and the reading of 'any 2 of 3'; the 'unordered' compare outcome and card 4 resolve odds (flagged readings); the command list and the other items in STUBS-AWAITING-project.md. Closed since the last version: card 1 pad extent , timer lengths , mesh key count , the non-number code .

## 9. Paused invention work

Paused (the 5:20 PM stop and 'Finish software first'; software only here) at the START snapshot (SWSTACK / BRIEF optimal-START 20261118-162425). No invention, compound or fluid figure was changed. Claims v9 to v11 untouched. Nothing filed, sent or paid.
