# SIM COVERAGE - PRIVATE BUNDLE 11

| idea id | sim | test | gaps |
|---|---|---|---|
| B11_CONE_ENTRY | sim_bundle11_conical.py part A (3 cases: worst, middle, best) | path, skew, corners, energy proxy printed; H-tree reference | modeled geometry only |
| B11_3D_HEX_CUBE_STACK | part B (cube, hex-prism, hollow cube shell, hollow hex ring, with/without door pairings) | node counts, hops, diameter, surface/volume, near-pair share | logical graph model; physical vertical hop energy not separately measured |
| B11_CERAMIC_THERMAL_FRAME | part B2 (bare vs AlN, SiC, Si3N4, composite at 0.25/0.50/1.00 mm + bond sensitivities) | headroom to 60 K | first-order resistance network |
| B11_HG_RAPID_EXIT | part C (light, middle, overload, bursty overload; 1 vs 8 channels) | HoldGate drift check + 100,000-value residual check | cycle model, no RTL |
