# NUCLEAR RACE, 19 Nov 2026 (SEPARATE FILE, EXPORT-SENSITIVE)

PRIVATE and kept apart from every other file by design rule (17 Nov: "And nuclear separate ofc"). **Site-level, balance-of-plant and non-safety-side items only. No reactor core, fuel, enrichment, weapons, reprocessing or plant-control detail is included or should ever be added.** Atomic-energy applications go through DOE review (see `reactor-and-portfolio/REACTOR-CONCEPTS.md` section 1, 180-day rule). Not nuclear-safety or legal advice. Nothing filed, sent or paid. All figures modeled (A).

The methods applied to site-level pieces (each reactor application is an implementation option added earlier, to accept or reject): steam extraction driving absorption cooling, an ice or thermal store buffering data-centre peaks (Cold-Core), and fibre sensing with hold-until-change reporting.

## Tally (🏆)

| 🏆 tally (nuclear) | Lane A (the software method) | Lane B (usual methods) |
|---|---|---|
| Decisive wins (better figure of merit by more than 0.1%) | 1 | 0 |
| Ties within 0.1% (awarded to fewer evaluations) | 8 | 0 |
| Total races (item x worst/middle/best) | 9 | |
| Total incl. ties | 9 | 0 |

| Item | worst | middle | best |
|---|---|---|---|
| N1-extraction-cooling | 🏆A (tie) | 🏆A (tie) | 🏆A (tie) |
| N2-ice-store | 🏆A (tie) | 🏆A (tie) | 🏆A (tie) |
| N3-fibre-sensing | 🏆A (tie) | 🏆A (tie) | 🏆A |


### N1-extraction-cooling: Site steam extraction driving absorption cooling (site-level)
Unit: net MWe-equivalent gained. Space: 180 points. The baseline: MWt=10, T_extract=90, chiller=single, T_cond=35.

| Case | Baseline | Lane A | Lane B | Winner (steps A / B) | Gain of winner | The-registry-only best | Brute-force true best |
|---|---|---|---|---|---|---|---|
| worst | -0.04495 | 0.2945 | 0.2945 | 🏆A (tie) (38 / 92) | n/a (baseline infeasible) | 0.2945 (n/a (baseline infeasible)) | 0.2945 |
| middle | 0.4156 | 1.267 | 1.267 | 🏆A (tie) (25 / 75) | +205% | 1.267 (+205%) | 1.267 |
| best | 0.917 | 3.011 | 3.011 | 🏆A (tie) (25 / 77) | +228% | 3.011 (+228%) | 3.011 |

Winning settings (middle case): MWt=20, T_extract=150, chiller=double, T_cond=35
Winning settings (worst case): MWt=20, T_extract=80, chiller=single, T_cond=35. Best case: MWt=20, T_extract=150, chiller=double, T_cond=35.
Checks: determinism rerun identical; brute force confirms lanes never beat the true optimum (worst lane regret A 0.00% / B 0.00%); physics assertions all pass; Monte Carlo (300 draws): winner >= baseline in 90%, median gain +205%, 5th-percentile gain -47%.

### N2-ice-store: Ice / thermal store buffering a flat-running site against data-centre cooling peaks (10 MW peak)
Unit: MWh-electric saved per volume penalty. Space: 176 points. The baseline: store=ice, hours=6, dT_sensible=8.

| Case | Baseline | Lane A | Lane B | Winner (steps A / B) | Gain of winner | The-registry-only best | Brute-force true best |
|---|---|---|---|---|---|---|---|
| worst | 0.6584 | 0.6817 | 0.6817 | 🏆A (tie) (30 / 61) | +4% | 0.6817 (+4%) | 0.6817 |
| middle | 0.7901 | 0.8181 | 0.8181 | 🏆A (tie) (30 / 60) | +4% | 0.8181 (+4%) | 0.8181 |
| best | 0.9876 | 1.023 | 1.023 | 🏆A (tie) (30 / 60) | +4% | 1.023 (+4%) | 1.023 |

Winning settings (middle case): store=ice, hours=8, dT_sensible=12
Winning settings (worst case): store=ice, hours=8, dT_sensible=12. Best case: store=ice, hours=8, dT_sensible=12.
Checks: determinism rerun identical; brute force confirms lanes never beat the true optimum (worst lane regret A 0.00% / B 0.00%); physics assertions all pass; Monte Carlo (300 draws): winner >= baseline in 100%, median gain +4%, 5th-percentile gain +4%.
Time-stepped sim: worst: {'stored_MWh': 80.0, 'peak_MW': 10.0, 'hours': 8, 'covers_peak_hours': True}; middle: {'stored_MWh': 80.0, 'peak_MW': 10.0, 'hours': 8, 'covers_peak_hours': True}; best: {'stored_MWh': 80.0, 'peak_MW': 10.0, 'hours': 8, 'covers_peak_hours': True}.

### N3-fibre-sensing: Radiation-tolerant fibre sensing with hold-until-change reporting (non-safety side, advisory)
Unit: $M per year net (modeled). Space: 192 points. The baseline: points=10000, hold_pct=5, hz=100, conservatism_drop_pct=2.

| Case | Baseline | Lane A | Lane B | Winner (steps A / B) | Gain of winner | The-registry-only best | Brute-force true best |
|---|---|---|---|---|---|---|---|
| worst | 0.285 | 0.5557 | 0.5557 | 🏆A (tie) (30 / 92) | +95% | 0.5557 (+95%) | 0.5557 |
| middle | 0.6794 | 1.132 | 1.132 | 🏆A (tie) (30 / 93) | +67% | 1.132 (+67%) | 1.132 |
| best | 0.7614 | 1.248 | 1.246 | 🏆A  (30 / 44) | +64% | 1.248 (+64%) | 1.248 |

Winning settings (middle case): points=3000, hold_pct=5, hz=20, conservatism_drop_pct=3
Winning settings (worst case): points=3000, hold_pct=5, hz=20, conservatism_drop_pct=3. Best case: points=3000, hold_pct=5, hz=20, conservatism_drop_pct=3.
Checks: determinism rerun identical; brute force confirms lanes never beat the true optimum (worst lane regret A 0.00% / B 0.17%); physics assertions all pass; Monte Carlo (300 draws): winner >= baseline in 100%, median gain +72%, 5th-percentile gain +65%.

## Checks

Brute force of every space (lanes never exceeded the true optimum), determinism rerun identical, assertions pass (extraction: lost electricity is at most heat times Carnot; store: stored energy equals power times hours, night COP above peak COP; sensing: raw rate 16 Mb/s at 10,000 points and 100 Hz, held rate not above raw), store dispatch sim covers 10 MW for 8 h (80 MWh). Monte Carlo: N2 and N3 winners at or above baseline in 100% of 300 draws; **N1 (extraction cooling) only 91%, with a 5th-percentile gain of -47%**, so its middle and best winner (a 20 MWt, 150 C, double-effect set) is fragile when electric chillers are efficient; the worst-case winner (80 C single-effect) is the safer pick.

## Flags

1. N1: lost electricity uses a Carnot x 0.55 to 0.80 turbine factor (A); extraction at 150 C costs more turbine output in practice than the Carnot form shows, and the plant owner decides whether any extraction is allowed.
2. N2: store volume and COP ratios are assumptions; ice is the best store in the registry for a 10 MW peak (modeled).
3. N3: the uprate value ($ per year) needs a regulator-approved reduction in conservatism; this is advisory, non-safety-side sensing only, and the feasibility rules (hold threshold, rate, point count) are my stand-ins.
4. Boron-nitride spreaders stay away from any neutron field (the TS-M04 rule); this race uses none.
5. No nuclear item used the race-2 library additions, so no sealed choice came from nuclear.

<!-- supermax-section -->

## Supermax-ceiling pass (phase 2): nuclear items (kept separate)

design rule : best possible outcomes, fastest and most accurate; test by priority; ; learn to the max. Stages: (1) scaled-down coarse screen of every cell , (2) multi-start coordinate descent from the screen's top 3 in the learned knob order (Lane A, Syldrun), (3) three-seed Bayesian optimisation (Lane B), (4) compare with the exhaustive best and with the first-pass result. All values are model values.

| Domain | cells | A within 0.1% of exhaustive best | B within 0.1% | mean change vs first pass A / B | evaluations A / B |
|---|---|---|---|---|---|
| nuc | 9 | 9 | 9 | +0.00% / +0.00% | 738 / 1,478 |

Total cells 9 (this report's items; the whole pass had 426 cells in one run, wall time 3 s). Top 3 per cell for both lanes are in `ck/supermax.json` (`A_top3`, `B_top3`), for the 'more or less' choice.

