CONFIDENTIAL. the project, sole inventor. Private. Not filed, not sent. Generated.

# SIM-COVERAGE 

| Idea/knob | Sim | Test |
|---|---|---|
| PK0-PK9 package options | package_compare_ (step4/sims_.py) | C<M<P saving; no over-unity; 3D-only heat fails worst |
| HGPUBLKC1/M1/P1 block design | block_design_ | peak formula; FP16=FP8/2; clock within public band; within budget; C<M<P peak |
| vs public GPUs | eff_vs_public_, vs_public_, same_power_vs_rubin_ | anchors cited |
| HGPUCHAIN1 build chain | package_compare PK0 + block_design | C<M<P |
| Combine (all items both ways) | combine_.py | 0 skipped; top-10 concentration 0.188 |

Gaps found: graphics raster/texture sizing (no graphics workload sim) and a cycle-level performance sim. Both are listed as open, not invented.

## Addendum –
| Idea id | Sims | Tests |
|---|---|---|
| HREVPRISMWDM1 / HPRISMBOTH1 / HPINDIODE1 | sims_crystal_.optics | in-stack copper beats optics; passive prism saves tuning share only; boost cost |
| HCRYSTAL1 / HSINGLEUNIT1 / HRACKPADBASE1 | sims_crystal_.shape_geom, wafer, single_unit | hex reach < square; capsule tiles <100 %; modular yield > monolithic |
| HDIMPLEPIMPLE1 | sims_crystal_.surfaces, p_hard_crystal | multiplier in [1,2); P-hard >= before |
| HSHAPEALL1 / HHOLLOWCORE1 / HGROOVERIFLE1 | sims_shapes_ (34,944 combos) + fin_hybrids_ | hollow shortens distance; hollow costs area; inradius geometry; H-tree < straight; 3 cases each |
| HTUBETUNNEL1 / HWATERCUBE1 / HNONSTICK1 | sims_watercube_ | plates top; gel main path fails; 1550 nm loss; blue loss; no over-unity |
| HFULLCOMBINE1 | combine_ | 0 skipped; top-10 concentration 0.16 |
Gaps found and added: prism spacer (needs_sim, kept). Gaps left: hollow pins, hex duct in silicon, gel damping figure (needs bench).

## Addendum: crystal improve pass
- New sim: step4/sims_crystal_improve_.py → SIM-CRYSTAL-IMPROVE-.json (6/6 tests). Covers L1–L5, gel burst, same-power reinvest for all 12 tier rows, P-hard with designed caps (sustained + burst), package options. needs_sim kept: CoPoS panel PF, superunit link losses, converter efficiency, field failure rate, W2 / W7 figures.

## Addendum -: ladder, chain ledger, filed audit, PN-9A draft
- New: step4/ladder_.py (gel burst filled for all 12 crystal-improved rungs via the registered solve), step4/ledger_.py (grep of the 32 filed texts), step4/combine_.py (2,693 items; 7,249,556 ordered pairs; 0 skipped; 8 rounds to a fixed point; top-10 concentration 0.154). needs_sim kept: CoPoS panel, superunit link losses.
