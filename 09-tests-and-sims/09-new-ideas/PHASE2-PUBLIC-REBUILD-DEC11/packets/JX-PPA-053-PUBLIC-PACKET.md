# JX-PPA-053 Public Packet - Phase 2 Clean Rebuild


All [MODELED] figures are paper simulation results with picked inputs; they require bench, tank or structural testing before any performance statement. [PUBLISHED] = outside source; [DERIVED] = closed-form physics or arithmetic; [ASSUMED] = an input picked for the model. Published material is cited as background and as boundaries of the combination; it is not claimed on its own.

## 1. Title

Chaotic-path fin fields and latch-switched two-setting vibration harvester with chaos-keyed channel gating

## 2. Technical Field

Heat-sink fin fields and vibration harvesting.

## 3. Background and Verified Prior Art Distinction

Dimples [C22]; [C23], sensor challenge-response [C24].

Distinction: Using the same logistic-map chaos that lays out the fins to key per-channel sensor gating is not shown.

- [C22] Chyu, M. K., Yu, Y., Ding, H., Downs, J. P., Soechting, F. O. (1997). Concavity enhanced heat transfer in an internal cooling passage. ASME 97-GT-437. doi:10.1115/97-GT-437 https://doi.org/10.1115/97-gt-437
- [C23] Ligrani, P. M., Oliveira, M. M., Blaskovich, T. (2003). Comparison of heat transfer augmentation techniques. AIAA Journal 41(3). doi:10.2514/2.1964 https://arc.aiaa.org/doi/10.2514/2.1964
- [C24] Shoukry, Y., Martin, P., Yona, Y., Diggavi, S., Srivastava, M. (2015). PyCRA: physical challenge-response authentication for active sensors under spoofing attacks. ACM CCS 2015. doi:10.1145/2810103.2813679 https://dl.acm.org/doi/10.1145/2810103.2813679

Full verification notes: PRIOR-ART-VERIFICATION.md.

## 4. Summary and Verified Performance Ceilings

Each figure carries its tag; the source JSON and report for every figure are listed in section 11.

- Chaos-scaled channel widths with chaos-keyed gating gave the best mean catch 0.9704 [MODELED].
- Three-way surface rule (heat walls): concave dimples reach thermal performance factor 1.63988 [DERIVED] to 1.77625 [DERIVED] at the published dimple point [C22]; [C23], while rounded-tip riblets on a heat wall score only 0.988313 [MODELED].
- Harvester honest power: 1 mm at 50 Hz up to 0.131595 [MODELED] W; 1 um only up to 1.31595e-07 [MODELED] W.

## 5. Parts List (BOM)

| Item | Part | Specification |
|---|---|---|
| 1 | Fin field | chaotic-path fins |
| 2 | Harvester | latch-switched two-setting beam |
| 3 | Gating | keyed chaos schedule generator |

## 6. Assembly Steps

1. Lay fins on chaos path.
2. Fit harvester.
3. Key the sensor gating.

## 7. Full Staged Build Chain

- Stage 1 - today, off-the-shelf existing equipment: Machined fins.
- Stage 2 - intermediate upgrades and retrofits: Dimpled fin walls, harvester.
- Stage 3 - advanced integrated build: Printed fin field by the build units when built.

## 8. Drawing Reference Callouts

Figures are in drawings/ and in COMBINED-FOLLOWON-PROVISIONAL/COMBINED-PROVISIONAL-DRAWINGS.pdf.
- FIG. 6: 600 input field; 602 canal-lock admission room; 604 entry gate; 606 exit gate; 608 first channel; 610 second channel; 612 third channel; 614 fourth channel; 616 fifth channel; 618 per-channel iris; 620 keyed chaotic schedule generator; 622 per-block key store; 624 cross-channel consistency check (D1); 626 keyed challenge injector (C2); 628 closed-hold step check (C3); 630 constrained hold-trend check (C4); 632 signed outside reference input; 634 release controller

## 9. Electronics and Safety Block

Electronics and safety block (applies to every powered embodiment): firmware with a signed image and a fixed boot order; calibration at assembly and on a schedule against a reference standard, with the calibration record stored next to the per-block key; EMI and grounding by a single-point ground, shielded sensor leads and the bleed path to earth; fault and safe state, in which any failed admission check, out-of-range reading or lost heartbeat drives actuators, valves and contactors to their safe position; diagnostics that log every check result and self-test at power-up; connectors and mounting with keyed, latched connectors and vibration-rated mounts.

## 10. Rough Placeholder Claim Outline

Placeholder only. Final claims are in COMBINED-FOLLOWON-PROVISIONAL/FINAL-CLAIMS-FOR-project-REVIEW.md for review all at once before filing.
1. A fin field and harvester whose sensor channels are gated by a keyed chaotic schedule.

## 11. Figure Ledger (exact values and sources)

| Value | Tag | Source JSON (under 09-tests-and-sims/09-new-ideas) | JSON path | Report |
|---|---|---|---|---|
| 1.63988 | DERIVED | HOTSPOT-COATING-DIMPLES-SWEEP-DEC11/results/sim_D_fluid.json | /tpf_secondary_protrusion_range/low/v | HOTSPOT-COATING-DIMPLES-SWEEP-DEC11/HOTSPOT-COATING-DIMPLES-REPORT.md |
| 1.77625 | DERIVED | HOTSPOT-COATING-DIMPLES-SWEEP-DEC11/results/sim_D_fluid.json | /tpf_secondary_protrusion_range/high/v | HOTSPOT-COATING-DIMPLES-SWEEP-DEC11/HOTSPOT-COATING-DIMPLES-REPORT.md |
| 0.988313 | MODELED | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/results/sim_064_cargo_hull.json | /section5_cross_family/heat_transfer/rows/2/TPF | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/064-CARGO-HULL-HEXCOMB-RIBLETS-REPORT.md |
| 0.9704 | MODELED | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/results/sim_asym_channels_tuning_fork.json | /A_asymmetric_channels/best_by_N/N5/mean_catch_A2_to_A6/value | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/ASYMMETRIC-CHANNELS-TUNING-FORK-REPORT.md |
| 0.131595 | MODELED | STATIC-DAMPENER-ACDC-ROD-DEC11/results/sim_static_acdc_rod.json | /harvest_vibration/14/P_matched_load_W | STATIC-DAMPENER-ACDC-ROD-DEC11/STATIC-DAMPENER-ACDC-ROD-REPORT.md |
| 1.31595e-07 | MODELED | STATIC-DAMPENER-ACDC-ROD-DEC11/results/sim_static_acdc_rod.json | /harvest_vibration/4/P_matched_load_W | STATIC-DAMPENER-ACDC-ROD-DEC11/STATIC-DAMPENER-ACDC-ROD-REPORT.md |
