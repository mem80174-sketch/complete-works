# MANIFOLD v2 — tree manifold, headers below 5 mm, hybrid fin re-tested (pick 5)

**PRIVATE. Model only. Nothing is filed or sent.** Prepared Sat Nov 28, 2026 (Pacific time). All loss coefficients are **ASSUMED** and need bench test B11; the results are the direction of the effect, not a performance claim.

## What v2 adds to the manifold model
- **Header widths below the old 5 mm floor**: 1, 2, 3 and 4 mm are now options (the 5 mm floor was an assumed manufacturing limit, not a physics limit). Floor-sensitivity cases: 1, 2, 3 and 5 mm.
- **Tree (branched) manifold**: a trunk (2, 3, 5, 10 or 20 mm wide) feeds k = 2, 4 or 8 branch headers (1 to 20 mm wide), each serving 1/k of the block width. Loss = trunk ports + trunk friction + tee losses (K 0.5 per split level, ASSUMED) + branch friction; trunk adds footprint.
- **Same 792 modes** as before (720 plain modes plus 72 hybrid modes: fluid x material x tier C/M/P x fin height x shape). All modes, tiers and licence kinds are kept.
- **Hybrid fin re-tested** from 0.5 to 50 kPa for 60 and 100 mm fins in oil, dielectric and water, with the best plain fin of any shape given the same manifold options.

## Result 1 — headers thinner than 5 mm help a little in some modes
| Floor (min makeable width) | Modes where v2 beats v1 | Lowest | Median | Highest gain | Mean |
|---|---|---|---|---|---|
| 1 mm | 375 / 792 | 1.000 | 1.000 | 1.047 | 1.0056 |
| 2 mm | 375 / 792 | 1.000 | 1.000 | 1.047 | 1.0056 |
| 3 mm | 375 / 792 | 1.000 | 1.000 | 1.035 | 1.0054 |
| 5 mm | 0 / 792 | 1.000 | 1.000 | 1.000 | 1.0000 |

Best flat width over the 792 modes (floor 1 mm): 2 mm: 20, 3 mm: 129, 4 mm: 238, 5 mm: 281, 10 mm: 98, 20 mm: 26. Modes where a header under 5 mm is best: **387 of 792** (in 375 of them the gain is more than 0.05 %, the rest are ties). 1 mm is never best (friction and port loss rise faster than the footprint saving). Largest gain **+4.7 %** (tier P); median gain about zero; mean +0.56 %. At a 5 mm floor v2 reproduces v1 exactly (0 wins), which checks the code.

![v2 vs v1](chart-v2-vs-v1.png)
![best width](chart-best-width.png)

## Result 2 — the tree manifold does not beat a flat header in this model
Across all 792 modes (W = 0.10 m) the tree is **never** the best design (tree wins: 0 of 792). A wider sweep over rack-scale and campus-scale blocks (W 0.19, 0.30, 0.45, 1.00 m; L 0.10 and 0.30 m; 3 fluids; tiers C, M, P; fin heights 60, 100, 300 mm; 10 fin shapes; Al; 2,160 cases) is below.

| Block width W (m) | Cases | Tree wins (mean flux) | Median tree / flat | Best tree / flat | Lowest tree / flat |
|---|---|---|---|---|---|
| 0.19 | 540 | 0 | 0.957 | 0.987 | 0.874 |
| 0.30 | 537 | 0 | 0.949 | 0.989 | 0.851 |
| 0.45 | 527 | 0 | 0.940 | 0.980 | 0.759 |
| 1.00 | 486 | 1 | 0.918 | 1.013 | 0.497 |

The tree wins **1 of 2,160** cases (+1.3 % at W = 1.0 m, tier P). Reason in the model: header friction is small beside the fin loss, so the trunk's extra footprint costs more than the branches save. Maldistribution (worst / mean heat flux) is a little better with a tree (0.996 to 0.999 against 0.989 to 0.997 for flat) but the gain is under 1 %. **The tree stays in the drafts as an alternative embodiment, with no performance claim**; it may matter for very wide blocks, for flow-balance rather than heat, or where a thin manifold layer is needed.

![tree vs flat](chart-tree-vs-flat.png)

## Result 3 — hybrid fin re-tested to 50 kPa
At 2 kPa the hybrid / best plain ratio is 0.84 to 0.98 (loses) with either floor. It beats the best plain fin only in **7 of 48** (fluid x height x head) cases, all at or below 1 kPa (best +13.5 % at water, 60 mm fin, 0.5 kPa). Allowing thinner headers does not change this: the hybrid's best header stays at or above 5 mm. This confirms the conclusion: keep the hybrid as an option mode only for very low pump head.

![hybrid v2](chart-hybrid-v2.png)

### Hybrid grid
| Fluid | H mm | Head kPa | Hybrid / best plain (floor 1 mm) | Hybrid / best plain (floor 5 mm) |
|---|---|---|---|---|
| oil | 60 | 0.5 | 0.998 | 0.998 |
| oil | 60 | 1.0 | 1.027 | 1.027 |
| oil | 60 | 2.0 | 0.951 | 0.951 |
| oil | 60 | 3.0 | 0.929 | 0.929 |
| oil | 60 | 5.0 | 0.873 | 0.873 |
| oil | 60 | 10.0 | 0.866 | 0.866 |
| oil | 60 | 20.0 | 0.823 | 0.823 |
| oil | 60 | 50.0 | 0.744 | 0.744 |
| oil | 100 | 0.5 | 0.914 | 0.914 |
| oil | 100 | 1.0 | 0.916 | 0.916 |
| oil | 100 | 2.0 | 0.887 | 0.887 |
| oil | 100 | 3.0 | 0.855 | 0.855 |
| oil | 100 | 5.0 | 0.865 | 0.865 |
| oil | 100 | 10.0 | 0.838 | 0.837 |
| oil | 100 | 20.0 | 0.790 | 0.790 |
| oil | 100 | 50.0 | 0.718 | 0.719 |
| dielectric | 60 | 0.5 | 1.127 | 1.127 |
| dielectric | 60 | 1.0 | 1.106 | 1.106 |
| dielectric | 60 | 2.0 | 0.984 | 0.984 |
| dielectric | 60 | 3.0 | 0.915 | 0.915 |
| dielectric | 60 | 5.0 | 0.818 | 0.818 |
| dielectric | 60 | 10.0 | 0.704 | 0.704 |
| dielectric | 60 | 20.0 | 0.683 | 0.683 |
| dielectric | 60 | 50.0 | 0.567 | 0.567 |
| dielectric | 100 | 0.5 | 1.068 | 1.068 |
| dielectric | 100 | 1.0 | 0.971 | 0.971 |
| dielectric | 100 | 2.0 | 0.880 | 0.880 |
| dielectric | 100 | 3.0 | 0.830 | 0.830 |
| dielectric | 100 | 5.0 | 0.760 | 0.760 |
| dielectric | 100 | 10.0 | 0.668 | 0.668 |
| dielectric | 100 | 20.0 | 0.649 | 0.649 |
| dielectric | 100 | 50.0 | 0.543 | 0.543 |
| water | 60 | 0.5 | 1.135 | 1.135 |
| water | 60 | 1.0 | 1.117 | 1.117 |
| water | 60 | 2.0 | 0.944 | 0.944 |
| water | 60 | 3.0 | 0.845 | 0.845 |
| water | 60 | 5.0 | 0.760 | 0.760 |
| water | 60 | 10.0 | 0.670 | 0.670 |
| water | 60 | 20.0 | 0.611 | 0.611 |
| water | 60 | 50.0 | 0.561 | 0.561 |
| water | 100 | 0.5 | 1.109 | 1.109 |
| water | 100 | 1.0 | 0.983 | 0.983 |
| water | 100 | 2.0 | 0.843 | 0.843 |
| water | 100 | 3.0 | 0.724 | 0.724 |
| water | 100 | 5.0 | 0.665 | 0.665 |
| water | 100 | 10.0 | 0.605 | 0.607 |
| water | 100 | 20.0 | 0.565 | 0.567 |
| water | 100 | 50.0 | 0.539 | 0.539 |

## What this means for the filing
- Thinner header (down to 2 to 4 mm): claim as a range/option in the fin-block provisional (PN-3), with the model gain stated as illustrative only (up to a few percent, ASSUMED K).
- Tree manifold (k = 2, 4, 8 branches, trunk): claim as a dependent claim and an alternative embodiment; no gain claimed.
- Hybrid: keep as option at low head; no claim of superiority above about 1 kPa.
- Bench test B11 is still the gate for every manifold number.
