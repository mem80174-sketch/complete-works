# 064 Cargo Hull: Internal Hexcomb Sandwich, Sleek Slightly Rounded Bow, Rounded-Tip Micro-Riblets (public study)

Run: Fri Dec 11, 2026, evening PT (America/Los_Angeles). . Public-safe paper model only. Nothing was built, tank-tested, filed, sent or posted. No claim work and no claim text.

Every number below is a paper model with picked inputs and needs tank, bench or structural testing. Tags: [PUBLISHED] outside source or standard formula, [DERIVED] closed-form physics, [MODELED] this sim, [ASSUMED] input picked here. Figures are shown to 6 significant digits; results/sim_064_cargo_hull.json holds the full double-precision values. Sim: sims/sim_064_cargo_hull.py. Re-run with sims/run_all.sh.

the direction tested (Dec 11, 2026):
1. The big win is the cargo one: scale the internal hexcomb core up to cargo hulls .
2. Add micro-riblets and go toward a sleek, sharp yet slightly rounded bow .
3. Do the new riblets for the other families too .

## 0. Ships and reference resistance

Holtrop-Mennen 1982 statistical resistance [PUBLISHED method], ITTC-1957 friction line [PUBLISHED], Mumford wetted surface [PUBLISHED]. Service speeds [ASSUMED]. Lightship [ASSUMED].

| Ship | L, m | B, m | T, m | Cb | Displacement, t | Wetted surface, m2 | TPC, t/cm | Service speed, kt | Reference entrance half-angle, deg | Lightship, t |
|---|---|---|---|---|---|---|---|---|---|---|
| 100 m coastal feeder | 100 | 16 | 6.5 | 0.7 | 7462 | 2225 | 13.448 | 14 | 20 | 1150 |
| 200 m Panamax-class cargo ship | 200 | 32.2 | 12 | 0.72 | 57032.6 | 8716.8 | 55.4484 | 18 | 22 | 8000 |
| 300 m ocean container ship | 300 | 43 | 14.5 | 0.65 | 124622 | 15780 | 105.78 | 22 | 12 | 18000 |

| Ship | V, kt | Fn | Re | Holtrop estimated entrance angle, deg | Rf, N | Ra, N | Rw, N | Rt, N | Skin-friction share of Rt | Wave share | Fuel, t/day |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 100 m coastal feeder | 12 | 0.197133 | 5.18767e+08 | 23.2996 | 88480.7 | 22611.5 | 18775.1 | 129867 | 0.681316 | 0.144572 | 4.67285 |
| 100 m coastal feeder | 14 | 0.229988 | 6.05228e+08 | 23.2996 | 118066 | 30776.8 | 62305.4 | 211148 | 0.559162 | 0.295079 | 8.86372 |
| 100 m coastal feeder | 16 | 0.262844 | 6.91689e+08 | 23.2996 | 151605 | 40198.2 | 146738 | 338541 | 0.447818 | 0.433442 | 16.2417 |
| 100 m coastal feeder | 20 | 0.328555 | 8.64612e+08 | 23.2996 | 230310 | 62809.7 | 553586 | 846707 | 0.272007 | 0.653811 | 50.7765 |
| 200 m Panamax-class cargo ship | 12 | 0.139394 | 1.03753e+09 | 26.2923 | 319107 | 61096.5 | 5932.09 | 386136 | 0.826412 | 0.0153627 | 13.8938 |
| 200 m Panamax-class cargo ship | 16 | 0.185859 | 1.38338e+09 | 26.2923 | 547624 | 108616 | 99753.7 | 755994 | 0.724376 | 0.13195 | 36.2692 |
| 200 m Panamax-class cargo ship | 18 | 0.209091 | 1.5563e+09 | 26.2923 | 683263 | 137467 | 260419 | 1.08115e+06 | 0.631978 | 0.240873 | 58.3524 |
| 200 m Panamax-class cargo ship | 20 | 0.232323 | 1.72922e+09 | 26.2923 | 832903 | 169713 | 572941 | 1.57556e+06 | 0.52864 | 0.363644 | 94.4853 |
| 300 m ocean container ship | 12 | 0.113815 | 1.5563e+09 | 16.3374 | 523309 | 77204.4 | 1187.35 | 601701 | 0.869716 | 0.00197333 | 21.6502 |
| 300 m ocean container ship | 16 | 0.151753 | 2.07507e+09 | 16.3374 | 898828 | 137252 | 29045.4 | 1.06513e+06 | 0.84387 | 0.0272695 | 51.1 |
| 300 m ocean container ship | 20 | 0.189691 | 2.59384e+09 | 16.3374 | 1.36794e+06 | 214457 | 207965 | 1.79036e+06 | 0.764059 | 0.116158 | 107.367 |
| 300 m ocean container ship | 22 | 0.20866 | 2.85322e+09 | 16.3374 | 1.63688e+06 | 259492 | 430480 | 2.32685e+06 | 0.703474 | 0.185005 | 153.494 |

Fuel per day uses SFOC 0.170 kg/kWh and propulsive efficiency 0.70 [ASSUMED]. Reynolds numbers run from about 5.19e+08 to 2.59e+09 over the sweep [DERIVED], matching the 5e8 to 3e9 range in the task.

## 1. Internal hexcomb sandwich hull vs modern stiffened steel hull and thick unstiffened plate

Stiffened baseline [ASSUMED typical cargo practice]: shell plate plus longitudinal stiffeners plus transverse web frames. Steel hexcomb core: foil 1 mm, cell 50 mm, relative density 0.04 [DERIVED]. Aluminium honeycomb relative density 0.05 [ASSUMED]. SPS-type elastomer core 1100 kg/m3 [ASSUMED]. Weld allowance 0.05, detail allowance 0.1, kept transverse-frame share 0.35, sandwich share of shell, deck and inner-bottom area 0.5 [ASSUMED].

Comparison rule: the sandwich replaces the longitudinals and spans between transverse frames, so its bending stiffness D is compared with the stiffened panel stiffness in the longitudinal direction D_long. Axial (hull-girder) area counts faces, core steel and the kept share of transverse frames.

| Ship | Plate mean, mm | Smeared steel, mm | Stiffened mass, kg/m2 | D_long, N m | D_trans, N m | Unstiffened plate, mm | Unstiffened mass, kg/m2 | Sandwich area, m2 | Hull structural steel, t |
|---|---|---|---|---|---|---|---|---|---|
| 100 m coastal feeder | 13 | 16.7571 | 131.544 | 3.92545e+06 | 1.01934e+07 | 28 | 219.8 | 2832.5 | 713 |
| 200 m Panamax-class cargo ship | 17.5 | 22.8635 | 179.478 | 1.07731e+07 | 2.48134e+07 | 38 | 298.3 | 11476.4 | 4960 |
| 300 m ocean container ship | 20 | 26.1389 | 205.191 | 1.80509e+07 | 3.31523e+07 | 45 | 353.25 | 23145 | 11160 |

### 1.1 Steel hexcomb sweep (all faces and cores)

| Ship | Face, mm | Core, mm | Mass, kg/m2 | D, N m | D / stiffened D_long | D / unstiffened plate | Axial steel incl. kept frames, mm | Axial / stiffened smeared | Mass / stiffened | Matches local bending | Matches axial area |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 100 m coastal feeder | 4 | 60 | 85.722 | 1.80278e+06 | 0.459255 | 4.48397 | 10.995 | 0.656138 | 0.651662 | no | no |
| 100 m coastal feeder | 4 | 80 | 92.316 | 3.10388e+06 | 0.790707 | 7.72012 | 11.795 | 0.703879 | 0.70179 | no | no |
| 100 m coastal feeder | 4 | 100 | 98.91 | 4.75663e+06 | 1.21174 | 11.8309 | 12.595 | 0.75162 | 0.751918 | yes | no |
| 100 m coastal feeder | 4 | 120 | 105.504 | 6.76103e+06 | 1.72236 | 16.8163 | 13.395 | 0.799361 | 0.802046 | yes | no |
| 100 m coastal feeder | 5 | 60 | 102.207 | 2.32601e+06 | 0.592545 | 5.78535 | 12.995 | 0.77549 | 0.776982 | no | no |
| 100 m coastal feeder | 5 | 80 | 108.801 | 3.97436e+06 | 1.01246 | 9.8852 | 13.795 | 0.823231 | 0.82711 | yes | no |
| 100 m coastal feeder | 5 | 100 | 115.395 | 6.06227e+06 | 1.54435 | 15.0784 | 14.595 | 0.870972 | 0.877238 | yes | no |
| 100 m coastal feeder | 5 | 120 | 121.989 | 8.58974e+06 | 2.18822 | 21.3648 | 15.395 | 0.918713 | 0.927366 | yes | no |
| 100 m coastal feeder | 6 | 60 | 118.692 | 2.88e+06 | 0.733673 | 7.16327 | 14.995 | 0.894842 | 0.902302 | no | no |
| 100 m coastal feeder | 6 | 80 | 125.286 | 4.8844e+06 | 1.24429 | 12.1487 | 15.795 | 0.942583 | 0.95243 | yes | no |
| 100 m coastal feeder | 6 | 100 | 131.88 | 7.41626e+06 | 1.88928 | 18.4461 | 16.595 | 0.990324 | 1.00256 | yes | no |
| 100 m coastal feeder | 6 | 120 | 138.474 | 1.04756e+07 | 2.66864 | 26.0554 | 17.395 | 1.03806 | 1.05269 | yes | yes |
| 100 m coastal feeder | 8 | 60 | 151.662 | 4.08381e+06 | 1.04034 | 10.1574 | 18.995 | 1.13355 | 1.15294 | yes | yes |
| 100 m coastal feeder | 8 | 80 | 158.256 | 6.82667e+06 | 1.73908 | 16.9796 | 19.795 | 1.18129 | 1.20307 | yes | yes |
| 100 m coastal feeder | 8 | 100 | 164.85 | 1.02728e+07 | 2.61698 | 25.551 | 20.595 | 1.22903 | 1.2532 | yes | yes |
| 100 m coastal feeder | 8 | 120 | 171.444 | 1.44223e+07 | 3.67404 | 35.8717 | 21.395 | 1.27677 | 1.30332 | yes | yes |
| 200 m Panamax-class cargo ship | 4 | 60 | 85.722 | 1.80278e+06 | 0.167341 | 1.79385 | 11.2185 | 0.490672 | 0.477618 | no | no |
| 200 m Panamax-class cargo ship | 4 | 80 | 92.316 | 3.10388e+06 | 0.288113 | 3.0885 | 12.0185 | 0.525662 | 0.514358 | no | no |
| 200 m Panamax-class cargo ship | 4 | 100 | 98.91 | 4.75663e+06 | 0.441527 | 4.73305 | 12.8185 | 0.560653 | 0.551098 | no | no |
| 200 m Panamax-class cargo ship | 4 | 120 | 105.504 | 6.76103e+06 | 0.627582 | 6.72751 | 13.6185 | 0.595643 | 0.587837 | no | no |
| 200 m Panamax-class cargo ship | 5 | 60 | 102.207 | 2.32601e+06 | 0.215908 | 2.31448 | 13.2185 | 0.578148 | 0.569468 | no | no |
| 200 m Panamax-class cargo ship | 5 | 80 | 108.801 | 3.97436e+06 | 0.368914 | 3.95466 | 14.0185 | 0.613138 | 0.606207 | no | no |
| 200 m Panamax-class cargo ship | 5 | 100 | 115.395 | 6.06227e+06 | 0.562721 | 6.03222 | 14.8185 | 0.648129 | 0.642947 | no | no |
| 200 m Panamax-class cargo ship | 5 | 120 | 121.989 | 8.58974e+06 | 0.797329 | 8.54716 | 15.6185 | 0.683119 | 0.679687 | no | no |
| 200 m Panamax-class cargo ship | 6 | 60 | 118.692 | 2.88e+06 | 0.267331 | 2.86572 | 15.2185 | 0.665624 | 0.661317 | no | no |
| 200 m Panamax-class cargo ship | 6 | 80 | 125.286 | 4.8844e+06 | 0.453386 | 4.86018 | 16.0185 | 0.700614 | 0.698057 | no | no |
| 200 m Panamax-class cargo ship | 6 | 100 | 131.88 | 7.41626e+06 | 0.688403 | 7.3795 | 16.8185 | 0.735604 | 0.734797 | no | no |
| 200 m Panamax-class cargo ship | 6 | 120 | 138.474 | 1.04756e+07 | 0.972381 | 10.4237 | 17.6185 | 0.770595 | 0.771537 | no | no |
| 200 m Panamax-class cargo ship | 8 | 60 | 151.662 | 4.08381e+06 | 0.379073 | 4.06357 | 19.2185 | 0.840575 | 0.845016 | no | no |
| 200 m Panamax-class cargo ship | 8 | 80 | 158.256 | 6.82667e+06 | 0.633675 | 6.79283 | 20.0185 | 0.875566 | 0.881756 | no | no |
| 200 m Panamax-class cargo ship | 8 | 100 | 164.85 | 1.02728e+07 | 0.953558 | 10.2219 | 20.8185 | 0.910556 | 0.918496 | no | no |
| 200 m Panamax-class cargo ship | 8 | 120 | 171.444 | 1.44223e+07 | 1.33872 | 14.3508 | 21.6185 | 0.945546 | 0.955236 | yes | no |
| 300 m ocean container ship | 4 | 60 | 85.722 | 1.80278e+06 | 0.0998722 | 1.08019 | 11.2639 | 0.430925 | 0.417767 | no | no |
| 300 m ocean container ship | 4 | 80 | 92.316 | 3.10388e+06 | 0.171952 | 1.85978 | 12.0639 | 0.461531 | 0.449903 | no | no |
| 300 m ocean container ship | 4 | 100 | 98.91 | 4.75663e+06 | 0.263512 | 2.85006 | 12.8639 | 0.492136 | 0.482039 | no | no |
| 300 m ocean container ship | 4 | 120 | 105.504 | 6.76103e+06 | 0.374553 | 4.05105 | 13.6639 | 0.522742 | 0.514175 | no | no |
| 300 m ocean container ship | 5 | 60 | 102.207 | 2.32601e+06 | 0.128858 | 1.39369 | 13.2639 | 0.507439 | 0.498107 | no | no |
| 300 m ocean container ship | 5 | 80 | 108.801 | 3.97436e+06 | 0.220175 | 2.38134 | 14.0639 | 0.538045 | 0.530243 | no | no |
| 300 m ocean container ship | 5 | 100 | 115.395 | 6.06227e+06 | 0.335843 | 3.63237 | 14.8639 | 0.568651 | 0.562379 | no | no |
| 300 m ocean container ship | 5 | 120 | 121.989 | 8.58974e+06 | 0.475862 | 5.14678 | 15.6639 | 0.599256 | 0.594515 | no | no |
| 300 m ocean container ship | 6 | 60 | 118.692 | 2.88e+06 | 0.159549 | 1.72563 | 15.2639 | 0.583953 | 0.578447 | no | no |
| 300 m ocean container ship | 6 | 80 | 125.286 | 4.8844e+06 | 0.27059 | 2.92662 | 16.0639 | 0.614559 | 0.610583 | no | no |
| 300 m ocean container ship | 6 | 100 | 131.88 | 7.41626e+06 | 0.410853 | 4.44365 | 16.8639 | 0.645165 | 0.642719 | no | no |
| 300 m ocean container ship | 6 | 120 | 138.474 | 1.04756e+07 | 0.580337 | 6.27674 | 17.6639 | 0.67577 | 0.674855 | no | no |
| 300 m ocean container ship | 8 | 60 | 151.662 | 4.08381e+06 | 0.226239 | 2.44692 | 19.2639 | 0.736982 | 0.739127 | no | no |
| 300 m ocean container ship | 8 | 80 | 158.256 | 6.82667e+06 | 0.37819 | 4.09038 | 20.0639 | 0.767587 | 0.771263 | no | no |
| 300 m ocean container ship | 8 | 100 | 164.85 | 1.02728e+07 | 0.569103 | 6.15524 | 20.8639 | 0.798193 | 0.803399 | no | no |
| 300 m ocean container ship | 8 | 120 | 171.444 | 1.44223e+07 | 0.798978 | 8.64149 | 21.6639 | 0.828799 | 0.835535 | no | no |

### 1.2 Ship-level result by core type

Net saving = stiffened mass - sandwich mass - kept frames - detail allowance, over the sandwich area. Hull-girder basis also adds back the axial steel shortfall (kept frames counted as axial material). Full-girder sensitivity restores the whole smeared axial steel and does not credit kept frames twice. Positive = saved; negative = heavier.

| Ship | Core | Basis | Face, mm | Core, mm | Panel mass, kg/m2 | Panel net saving, kg/m2 | Net ship saving, local bending basis, t | Net ship saving, hull-girder basis, t | Full-girder sensitivity, t | Hull-girder basis, % of hull steel | Extra TEU at 14 t, hull-girder basis | Draft change at equal payload, cm |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 100 m coastal feeder | SPS-type elastomer core | lightest matching local bending | 5 | 80 | 174.825 | -65.4347 | -185.344 | -322.36 | -322.36 | -45.2117 | -23.0257 | 23.9708 |
| 100 m coastal feeder | SPS-type elastomer core | lightest matching local bending and axial area | none in 4-8 mm / 60-120 mm sweep | - | - | - | - | - | - | - | - | - |
| 100 m coastal feeder | aluminium honeycomb core, steel faces | lightest matching local bending | 4 | 100 | 80.115 | 38.7463 | 109.749 | -71.7373 | -71.7373 | -10.0613 | -5.12409 | 5.33442 |
| 100 m coastal feeder | aluminium honeycomb core, steel faces | lightest matching local bending and axial area | none in 4-8 mm / 60-120 mm sweep | - | - | - | - | - | - | - | - | - |
| 100 m coastal feeder | steel hexcomb | lightest matching local bending | 4 | 100 | 98.91 | 18.0718 | 51.1884 | -41.3573 | -41.3573 | -5.80047 | -2.9541 | 3.07535 |
| 100 m coastal feeder | steel hexcomb | lightest matching local bending and axial area | 6 | 120 | 138.474 | -25.4486 | -72.0831 | -72.0831 | -58.8532 | -10.1098 | -5.14879 | 5.36014 |
| 200 m Panamax-class cargo ship | SPS-type elastomer core | lightest matching local bending | 8 | 120 | 270.48 | -124.475 | -1428.52 | -1973.11 | -1973.11 | -39.7805 | -140.937 | 35.5847 |
| 200 m Panamax-class cargo ship | SPS-type elastomer core | lightest matching local bending and axial area | none in 4-8 mm / 60-120 mm sweep | - | - | - | - | - | - | - | - | - |
| 200 m Panamax-class cargo ship | aluminium honeycomb core, steel faces | lightest matching local bending | 6 | 120 | 115.92 | 45.5413 | 522.65 | -382.302 | -382.302 | -7.7077 | -27.3073 | 6.89473 |
| 200 m Panamax-class cargo ship | aluminium honeycomb core, steel faces | lightest matching local bending and axial area | none in 4-8 mm / 60-120 mm sweep | - | - | - | - | - | - | - | - | - |
| 200 m Panamax-class cargo ship | steel hexcomb | lightest matching local bending | 8 | 120 | 171.444 | -15.5351 | -178.288 | -290.449 | -290.449 | -5.85583 | -20.7464 | 5.23819 |
| 200 m Panamax-class cargo ship | steel hexcomb | lightest matching local bending and axial area | none in 4-8 mm / 60-120 mm sweep | - | - | - | - | - | - | - | - | - |
| 300 m ocean container ship | SPS-type elastomer core | lightest matching local bending | none in 4-8 mm / 60-120 mm sweep | - | - | - | - | - | - | - | - | - |
| 300 m ocean container ship | SPS-type elastomer core | lightest matching local bending and axial area | none in 4-8 mm / 60-120 mm sweep | - | - | - | - | - | - | - | - | - |
| 300 m ocean container ship | aluminium honeycomb core, steel faces | lightest matching local bending | none in 4-8 mm / 60-120 mm sweep | - | - | - | - | - | - | - | - | - |
| 300 m ocean container ship | aluminium honeycomb core, steel faces | lightest matching local bending and axial area | none in 4-8 mm / 60-120 mm sweep | - | - | - | - | - | - | - | - | - |
| 300 m ocean container ship | steel hexcomb | lightest matching local bending | none in 4-8 mm / 60-120 mm sweep | - | - | - | - | - | - | - | - | - |
| 300 m ocean container ship | steel hexcomb | lightest matching local bending and axial area | none in 4-8 mm / 60-120 mm sweep | - | - | - | - | - | - | - | - | - |

### 1.3 Against the thick unstiffened plate (prior-study style baseline)

| Ship | Face, mm | Core, mm | Sandwich mass, kg/m2 | Unstiffened mass, kg/m2 | D ratio | Mass saved, kg/m2 | Mass saved, % | Saved over sandwich area, t | Stiffened hull mass, kg/m2 |
|---|---|---|---|---|---|---|---|---|---|
| 100 m coastal feeder | 4 | 60 | 85.722 | 219.8 | 4.48397 | 134.078 | 61 | 379.776 | 131.544 |
| 200 m Panamax-class cargo ship | 4 | 60 | 85.722 | 298.3 | 1.79385 | 212.578 | 71.2632 | 2439.63 | 179.478 |
| 300 m ocean container ship | 4 | 60 | 85.722 | 353.25 | 1.08019 | 267.528 | 75.7333 | 6191.94 | 205.191 |

### 1.4 Buckling and local limits, steel hexcomb

| Ship | Face, mm | Core, mm | Face wrinkling stress, Pa | Intracell buckling stress, elastic, Pa | Panel buckling with core shear, elastic, Pa | Stiffened plate buckling between longitudinals, Pa |
|---|---|---|---|---|---|---|
| 100 m coastal feeder | 4 | 60 | 6.26713e+09 | 2.81319e+09 | 2.86489e+08 | 2.49378e+08 |
| 100 m coastal feeder | 4 | 120 | 6.26713e+09 | 2.81319e+09 | 8.43129e+08 | 2.49378e+08 |
| 100 m coastal feeder | 8 | 60 | 6.26713e+09 | 1.12527e+10 | 3.5417e+08 | 2.49378e+08 |
| 100 m coastal feeder | 8 | 120 | 6.26713e+09 | 1.12527e+10 | 1.03577e+09 | 2.49378e+08 |
| 200 m Panamax-class cargo ship | 4 | 60 | 6.26713e+09 | 2.81319e+09 | 2.45396e+08 | 3.4599e+08 |
| 200 m Panamax-class cargo ship | 4 | 120 | 6.26713e+09 | 2.81319e+09 | 7.25753e+08 | 3.4599e+08 |
| 200 m Panamax-class cargo ship | 8 | 60 | 6.26713e+09 | 1.12527e+10 | 3.04877e+08 | 3.4599e+08 |
| 200 m Panamax-class cargo ship | 8 | 120 | 6.26713e+09 | 1.12527e+10 | 8.99607e+08 | 3.4599e+08 |
| 300 m ocean container ship | 4 | 60 | 6.26713e+09 | 2.81319e+09 | 1.67773e+08 | 4.00303e+08 |
| 300 m ocean container ship | 4 | 120 | 6.26713e+09 | 2.81319e+09 | 5.00846e+08 | 4.00303e+08 |
| 300 m ocean container ship | 8 | 60 | 6.26713e+09 | 1.12527e+10 | 2.10414e+08 | 4.00303e+08 |
| 300 m ocean container ship | 8 | 120 | 6.26713e+09 | 1.12527e+10 | 6.31735e+08 | 4.00303e+08 |

- 100 m coastal feeder: steel hexcomb core depth needed at 8 mm faces to match stiffened D_long: 58.6624 mm [DERIVED]. Closest sweep member: 5 mm faces, 80 mm core, D / D_long 1.01246 [MODELED].
- 200 m Panamax-class cargo ship: steel hexcomb core depth needed at 8 mm faces to match stiffened D_long: 102.603 mm [DERIVED]. Closest sweep member: 6 mm faces, 120 mm core, D / D_long 0.972381 [MODELED].
- 300 m ocean container ship: steel hexcomb core depth needed at 8 mm faces to match stiffened D_long: 135.219 mm [DERIVED]. Closest sweep member: 8 mm faces, 120 mm core, D / D_long 0.798978 [MODELED].

Honest reading [MODELED]:
- Against the thick unstiffened plate the sandwich saves a large share of panel mass, as in the prior 064 run. Real cargo hulls are not built as thick unstiffened plate; they are stiffened, and the stiffeners already give the panel its bending stiffness at low mass.
- Against the modern stiffened hull, the steel hexcomb saves panel mass on the 100 m feeder only on the local-bending basis, and that saving disappears once the axial steel removed with the longitudinals is restored. On the 200 m and 300 m ships the steel hexcomb within 4-8 mm faces and 60-120 mm core is heavier or does not reach the stiffened stiffness.
- The SPS-type elastomer core is heavier than the stiffened panel on every ship in this model because the core itself weighs about 1100 kg/m3. Its value in practice is fatigue, impact and repair of decks, not hull weight.
- The aluminium honeycomb core gives the best panel mass, but aluminium faces or cores on a steel hull raise galvanic corrosion and joint issues, and the axial steel area is lower, so the hull-girder basis is still negative.
- Where the hexcomb can still help on cargo ships: decks, hatch covers, accommodation decks, bulkheads and other parts governed by local bending rather than hull-girder area, plus noise and vibration damping. That is a smaller but real target and is a leftover to watch.

Tradeoffs to carry:
1. Weld and fatigue inspection: sandwich faces are joined to the core by laser or resistance welds or by elastomer bond lines; the joints sit inside the panel and cannot be seen from outside, so inspection needs ultrasound or thermography.
2. Repairability: a dented sandwich needs face cutting, core replacement and insert pieces; a stiffened plate is cropped and rewelded with known yard practice.
3. Corrosion inside sealed cells: a leak lets seawater into closed hexcomb cells that cannot be drained or coated again; cells need sealing, dry-air fill or corrosion allowance.
4. Classification: steel sandwich panels are accepted case by case for decks and secondary structure; hull-girder use on large cargo ships needs class review of buckling, fatigue and damage cases.
5. Hull-girder strength: longitudinal stiffener area counts toward the hull-girder section modulus; a sandwich removes that area unless the faces are thickened.
6. Fire and heat: elastomer cores soften at elevated temperature; steel hexcomb cores do not.
7. Internal volume: a 60 to 120 mm core is thicker than plate plus stiffener depth only in places; the extra thickness can reduce hold volume where the inner face moves inward.

## 2. Sleek, knife-sharp yet slightly rounded bow

Calm-water wave resistance: Holtrop-Mennen with the entrance half-angle set to the swept value [PUBLISHED method, angle used as input]. Michell thin-ship integral on a parabolic wedge waterplane is shown as a cross-check [PUBLISHED method]; it overpredicts for full hulls and shows interference humps, so it is not used for the absolute level. Added resistance in head seas: ITTC STAWAVE-1 [PUBLISHED] scaled by sin(half-angle) / sin(reference half-angle) [ASSUMED bluntness factor], plus a stem-nose drag term [ASSUMED factors]. Peak period 8 s [ASSUMED]. Stem plate 0.025 m, span 0.8 m [ASSUMED]. A bow whose entrance length exceeds half the ship length is lengthened to fit, which adds friction [ASSUMED rule].

### 2.1 Calm-water resistance by bow half-angle

| Ship | V, kt | Half-angle, deg | Reference angle | Fn | Rw Holtrop, N | Rt calm, N | Michell Rw cross-check, N | Added length, m | Forebody volume change vs reference, m3 | Same in TEU boxes |
|---|---|---|---|---|---|---|---|---|---|---|
| 100 m coastal feeder | 12 | 8 | no | 0.190644 | 12162.3 | 128837 | 48047.3 | 6.92296 | -2338.71 | -61.1147 |
| 100 m coastal feeder | 12 | 12 | no | 0.197133 | 15138.6 | 126231 | 146147 | 0 | -1085.57 | -28.3678 |
| 100 m coastal feeder | 12 | 18 | no | 0.197133 | 16900.7 | 127993 | 398814 | 0 | -183.154 | -4.78616 |
| 100 m coastal feeder | 12 | 25 | no | 0.197133 | 19454.1 | 130546 | 351925 | 0 | 334.448 | 8.73972 |
| 100 m coastal feeder | 12 | 20 | yes | 0.197133 | 17568.5 | 128661 | 610790 | 0 | 0 | 0 |
| 100 m coastal feeder | 16 | 8 | no | 0.254192 | 93897.7 | 295350 | 187962 | 6.92296 | -2338.71 | -61.1147 |
| 100 m coastal feeder | 16 | 12 | no | 0.262844 | 118316 | 310120 | 704110 | 0 | -1085.57 | -28.3678 |
| 100 m coastal feeder | 16 | 18 | no | 0.262844 | 132089 | 323892 | 957305 | 0 | -183.154 | -4.78616 |
| 100 m coastal feeder | 16 | 25 | no | 0.262844 | 152045 | 343848 | 4.53228e+06 | 0 | 334.448 | 8.73972 |
| 100 m coastal feeder | 16 | 20 | yes | 0.262844 | 137308 | 329111 | 1.84497e+06 | 0 | 0 | 0 |
| 100 m coastal feeder | 20 | 8 | no | 0.31774 | 367738 | 675616 | 623726 | 6.92296 | -2338.71 | -61.1147 |
| 100 m coastal feeder | 20 | 12 | no | 0.328555 | 446362 | 739482 | 1.07411e+06 | 0 | -1085.57 | -28.3678 |
| 100 m coastal feeder | 20 | 18 | no | 0.328555 | 498319 | 791440 | 5.12245e+06 | 0 | -183.154 | -4.78616 |
| 100 m coastal feeder | 20 | 25 | no | 0.328555 | 573605 | 866725 | 7.66839e+06 | 0 | 334.448 | 8.73972 |
| 100 m coastal feeder | 20 | 20 | yes | 0.328555 | 518010 | 811130 | 6.16459e+06 | 0 | 0 | 0 |
| 200 m Panamax-class cargo ship | 12 | 8 | no | 0.134582 | 3779.51 | 402886 | 112045 | 14.5575 | -18560.4 | -485.017 |
| 200 m Panamax-class cargo ship | 12 | 12 | no | 0.139394 | 4490.4 | 384694 | 150250 | 0 | -9246.72 | -241.634 |
| 200 m Panamax-class cargo ship | 12 | 18 | no | 0.139394 | 5013.09 | 385217 | 451528 | 0 | -2499.19 | -65.3083 |
| 200 m Panamax-class cargo ship | 12 | 25 | no | 0.139394 | 5770.46 | 385974 | 1.18595e+06 | 0 | 1371.03 | 35.8276 |
| 200 m Panamax-class cargo ship | 12 | 22 | yes | 0.139394 | 5423.18 | 385627 | 419721 | 0 | 0 | 0 |
| 200 m Panamax-class cargo ship | 16 | 8 | no | 0.179443 | 61250.6 | 750087 | 502369 | 14.5575 | -18560.4 | -485.017 |
| 200 m Panamax-class cargo ship | 16 | 12 | no | 0.185859 | 75510.3 | 731751 | 612559 | 0 | -9246.72 | -241.634 |
| 200 m Panamax-class cargo ship | 16 | 18 | no | 0.185859 | 84299.9 | 740540 | 1.12853e+06 | 0 | -2499.19 | -65.3083 |
| 200 m Panamax-class cargo ship | 16 | 25 | no | 0.185859 | 97035.8 | 753276 | 3.99871e+06 | 0 | 1371.03 | 35.8276 |
| 200 m Panamax-class cargo ship | 16 | 22 | yes | 0.185859 | 91195.9 | 747436 | 4.34973e+06 | 0 | 0 | 0 |
| 200 m Panamax-class cargo ship | 20 | 8 | no | 0.224303 | 341082 | 1.39346e+06 | 986975 | 14.5575 | -18560.4 | -485.017 |
| 200 m Panamax-class cargo ship | 20 | 12 | no | 0.232323 | 433697 | 1.43631e+06 | 1.57797e+06 | 0 | -9246.72 | -241.634 |
| 200 m Panamax-class cargo ship | 20 | 18 | no | 0.232323 | 484181 | 1.4868e+06 | 3.64364e+06 | 0 | -2499.19 | -65.3083 |
| 200 m Panamax-class cargo ship | 20 | 25 | no | 0.232323 | 557330 | 1.55995e+06 | 1.33266e+07 | 0 | 1371.03 | 35.8276 |
| 200 m Panamax-class cargo ship | 20 | 22 | yes | 0.232323 | 523788 | 1.5264e+06 | 5.55698e+06 | 0 | 0 | 0 |
| 300 m ocean container ship | 12 | 8 | no | 0.113254 | 1013.1 | 605546 | 92245.1 | 2.98045 | -21508.4 | -562.054 |
| 300 m ocean container ship | 12 | 12 | yes | 0.113815 | 1097.49 | 601611 | 152312 | 0 | 0 | 0 |
| 300 m ocean container ship | 12 | 18 | no | 0.113815 | 1225.24 | 601739 | 296675 | 0 | 14539.8 | 379.95 |
| 300 m ocean container ship | 12 | 25 | no | 0.113815 | 1410.34 | 601924 | 1.13294e+06 | 0 | 22879.4 | 597.88 |
| 300 m ocean container ship | 16 | 8 | no | 0.151005 | 24635 | 1.06763e+06 | 479334 | 2.98045 | -21508.4 | -562.054 |
| 300 m ocean container ship | 16 | 12 | yes | 0.151753 | 26847.1 | 1.06293e+06 | 955960 | 0 | 0 | 0 |
| 300 m ocean container ship | 16 | 18 | no | 0.151753 | 29972.1 | 1.06605e+06 | 2.31455e+06 | 0 | 14539.8 | 379.95 |
| 300 m ocean container ship | 16 | 25 | no | 0.151753 | 34500.3 | 1.07058e+06 | 3.89102e+06 | 0 | 22879.4 | 597.88 |
| 300 m ocean container ship | 20 | 8 | no | 0.188756 | 175740 | 1.76868e+06 | 905272 | 2.98045 | -21508.4 | -562.054 |
| 300 m ocean container ship | 20 | 12 | yes | 0.189691 | 192224 | 1.77462e+06 | 3.24569e+06 | 0 | 0 | 0 |
| 300 m ocean container ship | 20 | 18 | no | 0.189691 | 214599 | 1.797e+06 | 8.25786e+06 | 0 | 14539.8 | 379.95 |
| 300 m ocean container ship | 20 | 25 | no | 0.189691 | 247021 | 1.82942e+06 | 6.1694e+06 | 0 | 22879.4 | 597.88 |

### 2.2 Nose radius at each ship's reference angle: drag cost, stem stress, contact

| Ship | V, kt | Hs, m | r_bow, m | Nose drag, N | Nose drag share of calm Rt, % | Rt in waves, N | Peak pressure, Pa | Stem edge stress, Pa | Edge stress / razor | Debris contact pressure, Pa | Contact / razor | Edge SF vs yield | Buckling SF |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 100 m coastal feeder | 12 | 2 | 0.005 | 114.258 | 0.088806 | 135208 | 29061.2 | 3.1515e+07 | 1 | 3.52161e+08 | 1 | 11.2645 | 23.8586 |
| 100 m coastal feeder | 12 | 2 | 0.05 | 1142.58 | 0.88806 | 136237 | 29061.2 | 2.014e+07 | 0.639061 | 1.19296e+08 | 0.338754 | 17.6266 | 23.8586 |
| 100 m coastal feeder | 12 | 2 | 0.15 | 3427.75 | 2.66418 | 138522 | 29061.2 | 1.79166e+07 | 0.56851 | 7.80975e+07 | 0.221766 | 19.814 | 23.8586 |
| 100 m coastal feeder | 12 | 2 | 0.3 | 6855.51 | 5.32836 | 141949 | 29061.2 | 1.7027e+07 | 0.540283 | 6.37663e+07 | 0.181071 | 20.8492 | 23.8586 |
| 100 m coastal feeder | 12 | 2 | 0.6 | 13711 | 10.6567 | 148805 | 29061.2 | 1.6398e+07 | 0.520323 | 5.52233e+07 | 0.156813 | 21.649 | 23.8586 |
| 100 m coastal feeder | 12 | 2 | 1.2 | 27422 | 21.3134 | 162516 | 29061.2 | 1.59532e+07 | 0.506209 | 5.04117e+07 | 0.14315 | 22.2526 | 23.8586 |
| 100 m coastal feeder | 12 | 4 | 0.005 | 114.258 | 0.088806 | 154508 | 35991.4 | 3.90303e+07 | 1 | 3.91908e+08 | 1 | 9.09549 | 19.2646 |
| 100 m coastal feeder | 12 | 4 | 0.05 | 1142.58 | 0.88806 | 155536 | 35991.4 | 2.49428e+07 | 0.639061 | 1.3276e+08 | 0.338754 | 14.2326 | 19.2646 |
| 100 m coastal feeder | 12 | 4 | 0.15 | 3427.75 | 2.66418 | 157821 | 35991.4 | 2.21891e+07 | 0.56851 | 8.6912e+07 | 0.221766 | 15.9988 | 19.2646 |
| 100 m coastal feeder | 12 | 4 | 0.3 | 6855.51 | 5.32836 | 161249 | 35991.4 | 2.10874e+07 | 0.540283 | 7.09633e+07 | 0.181071 | 16.8347 | 19.2646 |
| 100 m coastal feeder | 12 | 4 | 0.6 | 13711 | 10.6567 | 168104 | 35991.4 | 2.03084e+07 | 0.520323 | 6.1456e+07 | 0.156813 | 17.4805 | 19.2646 |
| 100 m coastal feeder | 12 | 4 | 1.2 | 27422 | 21.3134 | 181815 | 35991.4 | 1.97575e+07 | 0.506209 | 5.61014e+07 | 0.14315 | 17.9678 | 19.2646 |
| 100 m coastal feeder | 16 | 2 | 0.005 | 203.126 | 0.0617196 | 335748 | 48790 | 5.29095e+07 | 1 | 4.56299e+08 | 1 | 6.70957 | 14.2111 |
| 100 m coastal feeder | 16 | 2 | 0.05 | 2031.26 | 0.617196 | 337576 | 48790 | 3.38124e+07 | 0.639061 | 1.54573e+08 | 0.338754 | 10.4991 | 14.2111 |
| 100 m coastal feeder | 16 | 2 | 0.15 | 6093.79 | 1.85159 | 341638 | 48790 | 3.00796e+07 | 0.56851 | 1.01192e+08 | 0.221766 | 11.802 | 14.2111 |
| 100 m coastal feeder | 16 | 2 | 0.3 | 12187.6 | 3.70318 | 347732 | 48790 | 2.85861e+07 | 0.540283 | 8.26228e+07 | 0.181071 | 12.4186 | 14.2111 |
| 100 m coastal feeder | 16 | 2 | 0.6 | 24375.1 | 7.40635 | 359920 | 48790 | 2.753e+07 | 0.520323 | 7.15534e+07 | 0.156813 | 12.895 | 14.2111 |
| 100 m coastal feeder | 16 | 2 | 1.2 | 48750.3 | 14.8127 | 384295 | 48790 | 2.67833e+07 | 0.506209 | 6.5319e+07 | 0.14315 | 13.2545 | 14.2111 |
| 100 m coastal feeder | 16 | 4 | 0.005 | 203.126 | 0.0617196 | 355047 | 57660.1 | 6.25285e+07 | 1 | 4.96046e+08 | 1 | 5.67741 | 12.025 |
| 100 m coastal feeder | 16 | 4 | 0.05 | 2031.26 | 0.617196 | 356875 | 57660.1 | 3.99595e+07 | 0.639061 | 1.68037e+08 | 0.338754 | 8.88399 | 12.025 |
| 100 m coastal feeder | 16 | 4 | 0.15 | 6093.79 | 1.85159 | 360938 | 57660.1 | 3.55481e+07 | 0.56851 | 1.10006e+08 | 0.221766 | 9.98647 | 12.025 |
| 100 m coastal feeder | 16 | 4 | 0.3 | 12187.6 | 3.70318 | 367032 | 57660.1 | 3.37831e+07 | 0.540283 | 8.98198e+07 | 0.181071 | 10.5082 | 12.025 |
| 100 m coastal feeder | 16 | 4 | 0.6 | 24375.1 | 7.40635 | 379219 | 57660.1 | 3.2535e+07 | 0.520323 | 7.77862e+07 | 0.156813 | 10.9113 | 12.025 |
| 100 m coastal feeder | 16 | 4 | 1.2 | 48750.3 | 14.8127 | 403594 | 57660.1 | 3.16525e+07 | 0.506209 | 7.10088e+07 | 0.14315 | 11.2155 | 12.025 |
| 100 m coastal feeder | 20 | 2 | 0.005 | 317.385 | 0.0391287 | 817881 | 73601.3 | 7.98157e+07 | 1 | 5.60437e+08 | 1 | 4.44775 | 9.42048 |
| 100 m coastal feeder | 20 | 2 | 0.05 | 3173.85 | 0.391287 | 820737 | 73601.3 | 5.10071e+07 | 0.639061 | 1.8985e+08 | 0.338754 | 6.95981 | 9.42048 |
| 100 m coastal feeder | 20 | 2 | 0.15 | 9521.54 | 1.17386 | 827085 | 73601.3 | 4.5376e+07 | 0.56851 | 1.24286e+08 | 0.221766 | 7.82351 | 9.42048 |
| 100 m coastal feeder | 20 | 2 | 0.3 | 19043.1 | 2.34772 | 836606 | 73601.3 | 4.31231e+07 | 0.540283 | 1.01479e+08 | 0.181071 | 8.23226 | 9.42048 |
| 100 m coastal feeder | 20 | 2 | 0.6 | 38086.2 | 4.69544 | 855649 | 73601.3 | 4.15299e+07 | 0.520323 | 8.78836e+07 | 0.156813 | 8.54805 | 9.42048 |
| 100 m coastal feeder | 20 | 2 | 1.2 | 76172.3 | 9.39089 | 893736 | 73601.3 | 4.04035e+07 | 0.506209 | 8.02264e+07 | 0.14315 | 8.78638 | 9.42048 |
| 100 m coastal feeder | 20 | 4 | 0.005 | 317.385 | 0.0391287 | 837180 | 84411.2 | 9.15383e+07 | 1 | 6.00184e+08 | 1 | 3.87816 | 8.21407 |
| 100 m coastal feeder | 20 | 4 | 0.05 | 3173.85 | 0.391287 | 840037 | 84411.2 | 5.84986e+07 | 0.639061 | 2.03315e+08 | 0.338754 | 6.06852 | 8.21407 |
| 100 m coastal feeder | 20 | 4 | 0.15 | 9521.54 | 1.17386 | 846384 | 84411.2 | 5.20405e+07 | 0.56851 | 1.33101e+08 | 0.221766 | 6.82161 | 8.21407 |
| 100 m coastal feeder | 20 | 4 | 0.3 | 19043.1 | 2.34772 | 855906 | 84411.2 | 4.94566e+07 | 0.540283 | 1.08676e+08 | 0.181071 | 7.17801 | 8.21407 |
| 100 m coastal feeder | 20 | 4 | 0.6 | 38086.2 | 4.69544 | 874949 | 84411.2 | 4.76295e+07 | 0.520323 | 9.41164e+07 | 0.156813 | 7.45336 | 8.21407 |
| 100 m coastal feeder | 20 | 4 | 1.2 | 76172.3 | 9.39089 | 913035 | 84411.2 | 4.63376e+07 | 0.506209 | 8.59161e+07 | 0.14315 | 7.66117 | 8.21407 |
| 200 m Panamax-class cargo ship | 12 | 2 | 0.005 | 210.939 | 0.0547002 | 398865 | 29465.6 | 3.19535e+07 | 1 | 3.54603e+08 | 1 | 11.1099 | 23.5312 |
| 200 m Panamax-class cargo ship | 12 | 2 | 0.05 | 2109.39 | 0.547002 | 400764 | 29465.6 | 2.04202e+07 | 0.639061 | 1.20123e+08 | 0.338754 | 17.3847 | 23.5312 |
| 200 m Panamax-class cargo ship | 12 | 2 | 0.15 | 6328.16 | 1.64101 | 404983 | 29465.6 | 1.81659e+07 | 0.56851 | 7.86389e+07 | 0.221766 | 19.5421 | 23.5312 |
| 200 m Panamax-class cargo ship | 12 | 2 | 0.3 | 12656.3 | 3.28201 | 411311 | 29465.6 | 1.72639e+07 | 0.540283 | 6.42084e+07 | 0.181071 | 20.5631 | 23.5312 |
| 200 m Panamax-class cargo ship | 12 | 2 | 0.6 | 25312.6 | 6.56403 | 423967 | 29465.6 | 1.66261e+07 | 0.520323 | 5.56061e+07 | 0.156813 | 21.3519 | 23.5312 |
| 200 m Panamax-class cargo ship | 12 | 2 | 1.2 | 50625.3 | 13.1281 | 449280 | 29465.6 | 1.61751e+07 | 0.506209 | 5.07612e+07 | 0.14315 | 21.9473 | 23.5312 |
| 200 m Panamax-class cargo ship | 12 | 4 | 0.005 | 210.939 | 0.0547002 | 437948 | 36492.2 | 3.95734e+07 | 1 | 3.94625e+08 | 1 | 8.97068 | 19.0002 |
| 200 m Panamax-class cargo ship | 12 | 4 | 0.05 | 2109.39 | 0.547002 | 439847 | 36492.2 | 2.52898e+07 | 0.639061 | 1.33681e+08 | 0.338754 | 14.0373 | 19.0002 |
| 200 m Panamax-class cargo ship | 12 | 4 | 0.15 | 6328.16 | 1.64101 | 444066 | 36492.2 | 2.24979e+07 | 0.56851 | 8.75145e+07 | 0.221766 | 15.7793 | 19.0002 |
| 200 m Panamax-class cargo ship | 12 | 4 | 0.3 | 12656.3 | 3.28201 | 450394 | 36492.2 | 2.13808e+07 | 0.540283 | 7.14553e+07 | 0.181071 | 16.6037 | 19.0002 |
| 200 m Panamax-class cargo ship | 12 | 4 | 0.6 | 25312.6 | 6.56403 | 463050 | 36492.2 | 2.05909e+07 | 0.520323 | 6.18821e+07 | 0.156813 | 17.2406 | 19.0002 |
| 200 m Panamax-class cargo ship | 12 | 4 | 1.2 | 50625.3 | 13.1281 | 488363 | 36492.2 | 2.00324e+07 | 0.506209 | 5.64904e+07 | 0.14315 | 17.7213 | 19.0002 |
| 200 m Panamax-class cargo ship | 16 | 2 | 0.005 | 375.002 | 0.0501718 | 760839 | 49468.8 | 5.36457e+07 | 1 | 4.59463e+08 | 1 | 6.6175 | 14.0161 |
| 200 m Panamax-class cargo ship | 16 | 2 | 0.05 | 3750.02 | 0.501718 | 764214 | 49468.8 | 3.42829e+07 | 0.639061 | 1.55645e+08 | 0.338754 | 10.355 | 14.0161 |
| 200 m Panamax-class cargo ship | 16 | 2 | 0.15 | 11250.1 | 1.50515 | 771714 | 49468.8 | 3.04981e+07 | 0.56851 | 1.01893e+08 | 0.221766 | 11.6401 | 14.0161 |
| 200 m Panamax-class cargo ship | 16 | 2 | 0.3 | 22500.1 | 3.01031 | 782964 | 49468.8 | 2.89838e+07 | 0.540283 | 8.31956e+07 | 0.181071 | 12.2482 | 14.0161 |
| 200 m Panamax-class cargo ship | 16 | 2 | 0.6 | 45000.3 | 6.02062 | 805464 | 49468.8 | 2.79131e+07 | 0.520323 | 7.20495e+07 | 0.156813 | 12.7181 | 14.0161 |
| 200 m Panamax-class cargo ship | 16 | 2 | 1.2 | 90000.5 | 12.0412 | 850464 | 49468.8 | 2.71559e+07 | 0.506209 | 6.57719e+07 | 0.14315 | 13.0726 | 14.0161 |
| 200 m Panamax-class cargo ship | 16 | 4 | 0.005 | 375.002 | 0.0501718 | 799922 | 58462.3 | 6.33985e+07 | 1 | 4.99485e+08 | 1 | 5.5995 | 11.8599 |
| 200 m Panamax-class cargo ship | 16 | 4 | 0.05 | 3750.02 | 0.501718 | 803297 | 58462.3 | 4.05155e+07 | 0.639061 | 1.69202e+08 | 0.338754 | 8.76207 | 11.8599 |
| 200 m Panamax-class cargo ship | 16 | 4 | 0.15 | 11250.1 | 1.50515 | 810797 | 58462.3 | 3.60427e+07 | 0.56851 | 1.10769e+08 | 0.221766 | 9.84943 | 11.8599 |
| 200 m Panamax-class cargo ship | 16 | 4 | 0.3 | 22500.1 | 3.01031 | 822047 | 58462.3 | 3.42531e+07 | 0.540283 | 9.04425e+07 | 0.181071 | 10.364 | 11.8599 |
| 200 m Panamax-class cargo ship | 16 | 4 | 0.6 | 45000.3 | 6.02062 | 844547 | 58462.3 | 3.29877e+07 | 0.520323 | 7.83255e+07 | 0.156813 | 10.7616 | 11.8599 |
| 200 m Panamax-class cargo ship | 16 | 4 | 1.2 | 90000.5 | 12.0412 | 889547 | 58462.3 | 3.20929e+07 | 0.506209 | 7.15011e+07 | 0.14315 | 11.0616 | 11.8599 |
| 200 m Panamax-class cargo ship | 20 | 2 | 0.005 | 585.941 | 0.038387 | 1.54002e+06 | 74625.4 | 8.09262e+07 | 1 | 5.64323e+08 | 1 | 4.38671 | 9.2912 |
| 200 m Panamax-class cargo ship | 20 | 2 | 0.05 | 5859.41 | 0.38387 | 1.54529e+06 | 74625.4 | 5.17168e+07 | 0.639061 | 1.91166e+08 | 0.338754 | 6.86431 | 9.2912 |
| 200 m Panamax-class cargo ship | 20 | 2 | 0.15 | 17578.2 | 1.15161 | 1.55701e+06 | 74625.4 | 4.60074e+07 | 0.56851 | 1.25148e+08 | 0.221766 | 7.71615 | 9.2912 |
| 200 m Panamax-class cargo ship | 20 | 2 | 0.3 | 35156.5 | 2.30322 | 1.57459e+06 | 74625.4 | 4.37231e+07 | 0.540283 | 1.02183e+08 | 0.181071 | 8.11929 | 9.2912 |
| 200 m Panamax-class cargo ship | 20 | 2 | 0.6 | 70312.9 | 4.60644 | 1.60974e+06 | 74625.4 | 4.21078e+07 | 0.520323 | 8.84929e+07 | 0.156813 | 8.43074 | 9.2912 |
| 200 m Panamax-class cargo ship | 20 | 2 | 1.2 | 140626 | 9.21289 | 1.68006e+06 | 74625.4 | 4.09656e+07 | 0.506209 | 8.07826e+07 | 0.14315 | 8.6658 | 9.2912 |
| 200 m Panamax-class cargo ship | 20 | 4 | 0.005 | 585.941 | 0.038387 | 1.5791e+06 | 85585.7 | 9.2812e+07 | 1 | 6.04345e+08 | 1 | 3.82494 | 8.10135 |
| 200 m Panamax-class cargo ship | 20 | 4 | 0.05 | 5859.41 | 0.38387 | 1.58437e+06 | 85585.7 | 5.93125e+07 | 0.639061 | 2.04724e+08 | 0.338754 | 5.98524 | 8.10135 |
| 200 m Panamax-class cargo ship | 20 | 4 | 0.15 | 17578.2 | 1.15161 | 1.59609e+06 | 85585.7 | 5.27646e+07 | 0.56851 | 1.34023e+08 | 0.221766 | 6.728 | 8.10135 |
| 200 m Panamax-class cargo ship | 20 | 4 | 0.3 | 35156.5 | 2.30322 | 1.61367e+06 | 85585.7 | 5.01447e+07 | 0.540283 | 1.0943e+08 | 0.181071 | 7.07951 | 8.10135 |
| 200 m Panamax-class cargo ship | 20 | 4 | 0.6 | 70312.9 | 4.60644 | 1.64883e+06 | 85585.7 | 4.82922e+07 | 0.520323 | 9.47688e+07 | 0.156813 | 7.35108 | 8.10135 |
| 200 m Panamax-class cargo ship | 20 | 4 | 1.2 | 140626 | 9.21289 | 1.71914e+06 | 85585.7 | 4.69823e+07 | 0.506209 | 8.65117e+07 | 0.14315 | 7.55604 | 8.10135 |
| 300 m ocean container ship | 12 | 2 | 0.005 | 254.884 | 0.042367 | 617354 | 27397.1 | 2.97104e+07 | 1 | 3.4193e+08 | 1 | 11.9487 | 25.3077 |
| 300 m ocean container ship | 12 | 2 | 0.05 | 2548.84 | 0.42367 | 619648 | 27397.1 | 1.89867e+07 | 0.639061 | 1.1583e+08 | 0.338754 | 18.6973 | 25.3077 |
| 300 m ocean container ship | 12 | 2 | 0.15 | 7646.53 | 1.27101 | 624746 | 27397.1 | 1.68906e+07 | 0.56851 | 7.58285e+07 | 0.221766 | 21.0175 | 25.3077 |
| 300 m ocean container ship | 12 | 2 | 0.3 | 15293.1 | 2.54202 | 632392 | 27397.1 | 1.6052e+07 | 0.540283 | 6.19137e+07 | 0.181071 | 22.1156 | 25.3077 |
| 300 m ocean container ship | 12 | 2 | 0.6 | 30586.1 | 5.08404 | 647685 | 27397.1 | 1.5459e+07 | 0.520323 | 5.36189e+07 | 0.156813 | 22.964 | 25.3077 |
| 300 m ocean container ship | 12 | 2 | 1.2 | 61172.2 | 10.1681 | 678271 | 27397.1 | 1.50397e+07 | 0.506209 | 4.89471e+07 | 0.14315 | 23.6042 | 25.3077 |
| 300 m ocean container ship | 12 | 4 | 0.005 | 254.884 | 0.042367 | 663818 | 33930.5 | 3.67954e+07 | 1 | 3.80522e+08 | 1 | 9.64795 | 20.4347 |
| 300 m ocean container ship | 12 | 4 | 0.05 | 2548.84 | 0.42367 | 666112 | 33930.5 | 2.35145e+07 | 0.639061 | 1.28903e+08 | 0.338754 | 15.0971 | 20.4347 |
| 300 m ocean container ship | 12 | 4 | 0.15 | 7646.53 | 1.27101 | 671210 | 33930.5 | 2.09185e+07 | 0.56851 | 8.43869e+07 | 0.221766 | 16.9706 | 20.4347 |
| 300 m ocean container ship | 12 | 4 | 0.3 | 15293.1 | 2.54202 | 678857 | 33930.5 | 1.98799e+07 | 0.540283 | 6.89016e+07 | 0.181071 | 17.8572 | 20.4347 |
| 300 m ocean container ship | 12 | 4 | 0.6 | 30586.1 | 5.08404 | 694150 | 33930.5 | 1.91455e+07 | 0.520323 | 5.96706e+07 | 0.156813 | 18.5422 | 20.4347 |
| 300 m ocean container ship | 12 | 4 | 1.2 | 61172.2 | 10.1681 | 724736 | 33930.5 | 1.86262e+07 | 0.506209 | 5.44715e+07 | 0.14315 | 19.0592 | 20.4347 |
| 300 m ocean container ship | 16 | 2 | 0.005 | 453.128 | 0.0426302 | 1.07887e+06 | 45996.2 | 4.98798e+07 | 1 | 4.43042e+08 | 1 | 7.11711 | 15.0743 |
| 300 m ocean container ship | 16 | 2 | 0.05 | 4531.28 | 0.426302 | 1.08295e+06 | 45996.2 | 3.18762e+07 | 0.639061 | 1.50082e+08 | 0.338754 | 11.1368 | 15.0743 |
| 300 m ocean container ship | 16 | 2 | 0.15 | 13593.8 | 1.27891 | 1.09201e+06 | 45996.2 | 2.83572e+07 | 0.56851 | 9.82519e+07 | 0.221766 | 12.5189 | 15.0743 |
| 300 m ocean container ship | 16 | 2 | 0.3 | 27187.7 | 2.55781 | 1.1056e+06 | 45996.2 | 2.69492e+07 | 0.540283 | 8.02223e+07 | 0.181071 | 13.1729 | 15.0743 |
| 300 m ocean container ship | 16 | 2 | 0.6 | 54375.3 | 5.11562 | 1.13279e+06 | 45996.2 | 2.59536e+07 | 0.520323 | 6.94746e+07 | 0.156813 | 13.6783 | 15.0743 |
| 300 m ocean container ship | 16 | 2 | 1.2 | 108751 | 10.2312 | 1.18717e+06 | 45996.2 | 2.52496e+07 | 0.506209 | 6.34213e+07 | 0.14315 | 14.0596 | 15.0743 |
| 300 m ocean container ship | 16 | 4 | 0.005 | 453.128 | 0.0426302 | 1.12533e+06 | 54358.3 | 5.8948e+07 | 1 | 4.81634e+08 | 1 | 6.02226 | 12.7553 |
| 300 m ocean container ship | 16 | 4 | 0.05 | 4531.28 | 0.426302 | 1.12941e+06 | 54358.3 | 3.76714e+07 | 0.639061 | 1.63155e+08 | 0.338754 | 9.4236 | 12.7553 |
| 300 m ocean container ship | 16 | 4 | 0.15 | 13593.8 | 1.27891 | 1.13847e+06 | 54358.3 | 3.35125e+07 | 0.56851 | 1.0681e+08 | 0.221766 | 10.593 | 12.7553 |
| 300 m ocean container ship | 16 | 4 | 0.3 | 27187.7 | 2.55781 | 1.15207e+06 | 54358.3 | 3.18486e+07 | 0.540283 | 8.72102e+07 | 0.181071 | 11.1465 | 12.7553 |
| 300 m ocean container ship | 16 | 4 | 0.6 | 54375.3 | 5.11562 | 1.17925e+06 | 54358.3 | 3.0672e+07 | 0.520323 | 7.55263e+07 | 0.156813 | 11.5741 | 12.7553 |
| 300 m ocean container ship | 16 | 4 | 1.2 | 108751 | 10.2312 | 1.23363e+06 | 54358.3 | 2.984e+07 | 0.506209 | 6.89457e+07 | 0.14315 | 11.8968 | 12.7553 |
| 300 m ocean container ship | 20 | 2 | 0.005 | 708.012 | 0.0398965 | 1.79082e+06 | 69386.7 | 7.52453e+07 | 1 | 5.44155e+08 | 1 | 4.7179 | 9.99268 |
| 300 m ocean container ship | 20 | 2 | 0.05 | 7080.12 | 0.398965 | 1.79719e+06 | 69386.7 | 4.80863e+07 | 0.639061 | 1.84334e+08 | 0.338754 | 7.38255 | 9.99268 |
| 300 m ocean container ship | 20 | 2 | 0.15 | 21240.4 | 1.19689 | 1.81135e+06 | 69386.7 | 4.27777e+07 | 0.56851 | 1.20675e+08 | 0.221766 | 8.29871 | 9.99268 |
| 300 m ocean container ship | 20 | 2 | 0.3 | 42480.7 | 2.39379 | 1.83259e+06 | 69386.7 | 4.06537e+07 | 0.540283 | 9.85309e+07 | 0.181071 | 8.73228 | 9.99268 |
| 300 m ocean container ship | 20 | 2 | 0.6 | 84961.4 | 4.78757 | 1.87507e+06 | 69386.7 | 3.91519e+07 | 0.520323 | 8.53303e+07 | 0.156813 | 9.06726 | 9.99268 |
| 300 m ocean container ship | 20 | 2 | 1.2 | 169923 | 9.57515 | 1.96003e+06 | 69386.7 | 3.80899e+07 | 0.506209 | 7.78955e+07 | 0.14315 | 9.32006 | 9.99268 |
| 300 m ocean container ship | 20 | 4 | 0.005 | 708.012 | 0.0398965 | 1.83728e+06 | 79577.7 | 8.62967e+07 | 1 | 5.82747e+08 | 1 | 4.11372 | 8.71299 |
| 300 m ocean container ship | 20 | 4 | 0.05 | 7080.12 | 0.398965 | 1.84366e+06 | 79577.7 | 5.51489e+07 | 0.639061 | 1.97408e+08 | 0.338754 | 6.43712 | 8.71299 |
| 300 m ocean container ship | 20 | 4 | 0.15 | 21240.4 | 1.19689 | 1.85782e+06 | 79577.7 | 4.90606e+07 | 0.56851 | 1.29234e+08 | 0.221766 | 7.23596 | 8.71299 |
| 300 m ocean container ship | 20 | 4 | 0.3 | 42480.7 | 2.39379 | 1.87906e+06 | 79577.7 | 4.66246e+07 | 0.540283 | 1.05519e+08 | 0.181071 | 7.614 | 8.71299 |
| 300 m ocean container ship | 20 | 4 | 0.6 | 84961.4 | 4.78757 | 1.92154e+06 | 79577.7 | 4.49022e+07 | 0.520323 | 9.1382e+07 | 0.156813 | 7.90608 | 8.71299 |
| 300 m ocean container ship | 20 | 4 | 1.2 | 169923 | 9.57515 | 2.0065e+06 | 79577.7 | 4.36842e+07 | 0.506209 | 8.342e+07 | 0.14315 | 8.12651 | 8.71299 |

### 2.3 Lowest resistance in waves among sleek, slightly rounded bows (half-angle <= 18 deg, r_bow 0.05 to 0.30 m), ignoring cargo volume

| Ship | V, kt | Hs, m | Half-angle, deg | r_bow, m | Rt in waves, N | Reference Rt in waves, N | Change vs reference, % | Calm change, % | Added length, m | Forebody volume change, m3 | Edge stress drop vs razor, % | Contact pressure drop vs razor, % | Edge SF | Buckling SF |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 100 m coastal feeder | 12 | 2 | 12 | 0.05 | 131284 | 148805 | -11.7744 | -1.88866 | 0 | -1085.57 | 36.0939 | 66.1246 | 18.6973 | 25.3077 |
| 100 m coastal feeder | 12 | 4 | 8 | 0.05 | 140451 | 168104 | -16.4504 | 0.13699 | 6.92296 | -2338.71 | 36.0939 | 66.1246 | 15.5822 | 21.0913 |
| 100 m coastal feeder | 16 | 2 | 8 | 0.05 | 299999 | 359920 | -16.6482 | -10.2582 | 6.92296 | -2338.71 | 36.0939 | 66.1246 | 11.4947 | 15.5587 |
| 100 m coastal feeder | 16 | 4 | 8 | 0.05 | 307853 | 379219 | -18.8193 | -10.2582 | 6.92296 | -2338.71 | 36.0939 | 66.1246 | 9.72641 | 13.1652 |
| 100 m coastal feeder | 20 | 2 | 8 | 0.05 | 681408 | 855649 | -20.3637 | -16.7068 | 6.92296 | -2338.71 | 36.0939 | 66.1246 | 7.61978 | 10.3138 |
| 100 m coastal feeder | 20 | 4 | 8 | 0.05 | 689261 | 874949 | -21.2227 | -16.7068 | 6.92296 | -2338.71 | 36.0939 | 66.1246 | 6.64397 | 8.99297 |
| 200 m Panamax-class cargo ship | 12 | 2 | 12 | 0.05 | 394034 | 423967 | -7.06026 | -0.241887 | 0 | -9246.72 | 36.0939 | 66.1246 | 18.6973 | 25.3077 |
| 200 m Panamax-class cargo ship | 12 | 4 | 12 | 0.05 | 415726 | 463050 | -10.2202 | -0.241887 | 0 | -9246.72 | 36.0939 | 66.1246 | 15.0971 | 20.4347 |
| 200 m Panamax-class cargo ship | 16 | 2 | 12 | 0.05 | 742731 | 805464 | -7.78843 | -2.09859 | 0 | -9246.72 | 36.0939 | 66.1246 | 11.1368 | 15.0743 |
| 200 m Panamax-class cargo ship | 16 | 4 | 12 | 0.05 | 764423 | 844547 | -9.48726 | -2.09859 | 0 | -9246.72 | 36.0939 | 66.1246 | 9.4236 | 12.7553 |
| 200 m Panamax-class cargo ship | 20 | 2 | 8 | 0.05 | 1.40416e+06 | 1.60974e+06 | -12.7714 | -8.70978 | 14.5575 | -18560.4 | 36.0939 | 66.1246 | 7.61978 | 10.3138 |
| 200 m Panamax-class cargo ship | 20 | 4 | 8 | 0.05 | 1.41868e+06 | 1.64883e+06 | -13.9584 | -8.70978 | 14.5575 | -18560.4 | 36.0939 | 66.1246 | 6.64397 | 8.99297 |
| 300 m ocean container ship | 12 | 2 | 8 | 0.05 | 618463 | 647685 | -4.51183 | 0.654149 | 2.98045 | -21508.4 | 36.0939 | 66.1246 | 19.2981 | 26.121 |
| 300 m ocean container ship | 12 | 4 | 8 | 0.05 | 649565 | 694150 | -6.42286 | 0.654149 | 2.98045 | -21508.4 | 36.0939 | 66.1246 | 15.5822 | 21.0913 |
| 300 m ocean container ship | 16 | 2 | 8 | 0.05 | 1.08253e+06 | 1.13279e+06 | -4.43673 | 0.442719 | 2.98045 | -21508.4 | 36.0939 | 66.1246 | 11.4947 | 15.5587 |
| 300 m ocean container ship | 16 | 4 | 8 | 0.05 | 1.11363e+06 | 1.17925e+06 | -5.56459 | 0.442719 | 2.98045 | -21508.4 | 36.0939 | 66.1246 | 9.72641 | 13.1652 |
| 300 m ocean container ship | 20 | 2 | 8 | 0.05 | 1.78613e+06 | 1.87507e+06 | -4.74342 | -0.334754 | 2.98045 | -21508.4 | 36.0939 | 66.1246 | 7.61978 | 10.3138 |
| 300 m ocean container ship | 20 | 4 | 8 | 0.05 | 1.81723e+06 | 1.92154e+06 | -5.42817 | -0.334754 | 2.98045 | -21508.4 | 36.0939 | 66.1246 | 6.64397 | 8.99297 |

### 2.4 Volume-feasible choice (no added length, forebody volume loss <= 5% of displacement volume, half-angle no blunter than the reference angle)

| Ship | V, kt | Hs, m | Found | Half-angle, deg | r_bow, m | Rt in waves, N | Reference Rt in waves, N | Change vs reference, % | Calm change, % | Forebody volume change, m3 | Same in TEU boxes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 100 m coastal feeder | 12 | 2 | yes | 18 | 0.05 | 134948 | 148805 | -9.3122 | -0.519051 | -183.154 | -4.78616 |
| 100 m coastal feeder | 12 | 4 | yes | 18 | 0.05 | 152385 | 168104 | -9.35092 | -0.519051 | -183.154 | -4.78616 |
| 100 m coastal feeder | 16 | 2 | yes | 18 | 0.05 | 331736 | 359920 | -7.83064 | -1.58589 | -183.154 | -4.78616 |
| 100 m coastal feeder | 16 | 4 | yes | 18 | 0.05 | 349173 | 379219 | -7.9232 | -1.58589 | -183.154 | -4.78616 |
| 100 m coastal feeder | 20 | 2 | yes | 18 | 0.05 | 800426 | 855649 | -6.454 | -2.42755 | -183.154 | -4.78616 |
| 100 m coastal feeder | 20 | 4 | yes | 18 | 0.05 | 817863 | 874949 | -6.52449 | -2.42755 | -183.154 | -4.78616 |
| 200 m Panamax-class cargo ship | 12 | 2 | yes | 18 | 0.05 | 398073 | 423967 | -6.10763 | -0.106344 | -2499.19 | -65.3083 |
| 200 m Panamax-class cargo ship | 12 | 4 | yes | 18 | 0.05 | 430313 | 463050 | -7.06994 | -0.106344 | -2499.19 | -65.3083 |
| 200 m Panamax-class cargo ship | 16 | 2 | yes | 18 | 0.05 | 755037 | 805464 | -6.26065 | -0.922629 | -2499.19 | -65.3083 |
| 200 m Panamax-class cargo ship | 16 | 4 | yes | 18 | 0.05 | 787277 | 844547 | -6.78119 | -0.922629 | -2499.19 | -65.3083 |
| 200 m Panamax-class cargo ship | 20 | 2 | yes | 18 | 0.05 | 1.5034e+06 | 1.60974e+06 | -6.60617 | -2.59485 | -2499.19 | -65.3083 |
| 200 m Panamax-class cargo ship | 20 | 4 | yes | 18 | 0.05 | 1.53564e+06 | 1.64883e+06 | -6.8646 | -2.59485 | -2499.19 | -65.3083 |
| 300 m ocean container ship | 12 | 2 | yes | 12 | 0.05 | 619648 | 647685 | -4.32884 | 0 | 0 | 0 |
| 300 m ocean container ship | 12 | 4 | yes | 12 | 0.05 | 666112 | 694150 | -4.03908 | 0 | 0 | 0 |
| 300 m ocean container ship | 16 | 2 | yes | 12 | 0.05 | 1.08295e+06 | 1.13279e+06 | -4.40011 | 0 | 0 | 0 |
| 300 m ocean container ship | 16 | 4 | yes | 12 | 0.05 | 1.12941e+06 | 1.17925e+06 | -4.22674 | 0 | 0 | 0 |
| 300 m ocean container ship | 20 | 2 | yes | 12 | 0.05 | 1.79719e+06 | 1.87507e+06 | -4.15351 | 0 | 0 | 0 |
| 300 m ocean container ship | 20 | 4 | yes | 12 | 0.05 | 1.84366e+06 | 1.92154e+06 | -4.05307 | 0 | 0 | 0 |

Reading [MODELED]:
- Sharpness in plan (small half-angle) lowers wave resistance and added resistance in head seas, but a very fine bow loses forebody volume or needs a longer hull. The 8 deg bow needs 14.5575 m extra length on the 200 m ship and loses 18560.4 m3 of forebody volume [MODELED].
- Slight rounding of the stem nose: on the 100 m feeder at 16 kt, Hs 2 m, the stem edge stress relative to the razor nose (0.005 m) is 0.639061 at r 0.05 m, 0.56851 at r 0.15 m and 0.540283 at r 0.30 m; debris contact pressure ratio 0.338754, 0.221766, 0.181071. The gain from rounding is largest between 0.005 m and 0.05 m and flattens after about 0.15 to 0.30 m, while nose drag keeps rising with radius (share of calm Rt 0.617196%, 1.85159%, 3.70318%, and 7.40635% at 0.60 m).
- Sweet spot for rounding: r_bow about 0.05 to 0.15 m removes most of the razor-edge stress and contact damage while adding little nose drag. The razor nose has the lowest drag but the highest edge stress (razor edge stress 5.29095e+07 Pa vs 3.38124e+07 Pa at 0.05 m).
- Stem plate buckling safety factors stay high in this model (lowest in table 8.10135), so the stem limit here is local edge stress and contact damage, not plate buckling. The slamming pressure model is a stagnation estimate and does not include flare slamming or whipping.
- Contact pressures from the elastic Hertz estimate exceed steel yield, so they are a comparative index of damage risk, not a true elastic stress.
- For the 300 m container ship the reference angle is already 12 deg, so making it finer mainly costs length; the gain there comes from rounding the nose less than the assumed 0.60 m reference and from head-sea behaviour.

## 3. Streamwise micro-riblets with sharp-yet-slightly-rounded tips

Spacing s+ = 15 at the wall [PUBLISHED optimum near 15 to 17]. Peak sharp-riblet skin-friction reduction 0.08 [PUBLISHED upper end, about 8%]. Tip rounding: effective protrusion height falls by about the tip radius, retention = 1 - (r_tip/s) / (h/s), h/s = 0.5 [MODELED scaling after Bechert and Garcia-Mayoral protrusion-height ideas; the sources were not opened in this run].

| Hull | V, kt | Re | u_tau, m/s | s at s+ 10, um | s at s+ 15, um | s at s+ 20, um | r_tip/s | r_tip, um | Retention | Skin-friction reduction | Skin-friction share of Rt | Total resistance reduction | 100 um biofilm / riblet height | Tip bending stress / razor |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 100 m coastal feeder | 12 | 5.18767e+08 | 0.178029 | 66.843 | 100.265 | 133.686 | 0 | 0 | 1 | 0.08 | 0.681316 | 0.0545053 | 1.99472 | 1 |
| 100 m coastal feeder | 12 | 5.18767e+08 | 0.178029 | 66.843 | 100.265 | 133.686 | 0.02 | 2.00529 | 0.96 | 0.0768 | 0.681316 | 0.0523251 | 1.99472 | 0.0625 |
| 100 m coastal feeder | 12 | 5.18767e+08 | 0.178029 | 66.843 | 100.265 | 133.686 | 0.05 | 5.01323 | 0.9 | 0.072 | 0.681316 | 0.0490548 | 1.99472 | 0.01 |
| 100 m coastal feeder | 12 | 5.18767e+08 | 0.178029 | 66.843 | 100.265 | 133.686 | 0.08 | 8.02117 | 0.84 | 0.0672 | 0.681316 | 0.0457844 | 1.99472 | 0.00390625 |
| 100 m coastal feeder | 12 | 5.18767e+08 | 0.178029 | 66.843 | 100.265 | 133.686 | 0.12 | 12.0317 | 0.76 | 0.0608 | 0.681316 | 0.041424 | 1.99472 | 0.00173611 |
| 100 m coastal feeder | 12 | 5.18767e+08 | 0.178029 | 66.843 | 100.265 | 133.686 | 0.2 | 20.0529 | 0.6 | 0.048 | 0.681316 | 0.0327032 | 1.99472 | 0.000625 |
| 100 m coastal feeder | 16 | 6.91689e+08 | 0.233036 | 51.065 | 76.5976 | 102.13 | 0 | 0 | 1 | 0.08 | 0.447818 | 0.0358255 | 2.61105 | 1 |
| 100 m coastal feeder | 16 | 6.91689e+08 | 0.233036 | 51.065 | 76.5976 | 102.13 | 0.02 | 1.53195 | 0.96 | 0.0768 | 0.447818 | 0.0343924 | 2.61105 | 0.0625 |
| 100 m coastal feeder | 16 | 6.91689e+08 | 0.233036 | 51.065 | 76.5976 | 102.13 | 0.05 | 3.82988 | 0.9 | 0.072 | 0.447818 | 0.0322429 | 2.61105 | 0.01 |
| 100 m coastal feeder | 16 | 6.91689e+08 | 0.233036 | 51.065 | 76.5976 | 102.13 | 0.08 | 6.12781 | 0.84 | 0.0672 | 0.447818 | 0.0300934 | 2.61105 | 0.00390625 |
| 100 m coastal feeder | 16 | 6.91689e+08 | 0.233036 | 51.065 | 76.5976 | 102.13 | 0.12 | 9.19171 | 0.76 | 0.0608 | 0.447818 | 0.0272274 | 2.61105 | 0.00173611 |
| 100 m coastal feeder | 16 | 6.91689e+08 | 0.233036 | 51.065 | 76.5976 | 102.13 | 0.2 | 15.3195 | 0.6 | 0.048 | 0.447818 | 0.0214953 | 2.61105 | 0.000625 |
| 100 m coastal feeder | 20 | 8.64612e+08 | 0.287226 | 41.4308 | 62.1463 | 82.8617 | 0 | 0 | 1 | 0.08 | 0.272007 | 0.0217606 | 3.21821 | 1 |
| 100 m coastal feeder | 20 | 8.64612e+08 | 0.287226 | 41.4308 | 62.1463 | 82.8617 | 0.02 | 1.24293 | 0.96 | 0.0768 | 0.272007 | 0.0208902 | 3.21821 | 0.0625 |
| 100 m coastal feeder | 20 | 8.64612e+08 | 0.287226 | 41.4308 | 62.1463 | 82.8617 | 0.05 | 3.10731 | 0.9 | 0.072 | 0.272007 | 0.0195845 | 3.21821 | 0.01 |
| 100 m coastal feeder | 20 | 8.64612e+08 | 0.287226 | 41.4308 | 62.1463 | 82.8617 | 0.08 | 4.9717 | 0.84 | 0.0672 | 0.272007 | 0.0182789 | 3.21821 | 0.00390625 |
| 100 m coastal feeder | 20 | 8.64612e+08 | 0.287226 | 41.4308 | 62.1463 | 82.8617 | 0.12 | 7.45755 | 0.76 | 0.0608 | 0.272007 | 0.0165381 | 3.21821 | 0.00173611 |
| 100 m coastal feeder | 20 | 8.64612e+08 | 0.287226 | 41.4308 | 62.1463 | 82.8617 | 0.2 | 12.4293 | 0.6 | 0.048 | 0.272007 | 0.0130564 | 3.21821 | 0.000625 |
| 200 m Panamax-class cargo ship | 12 | 1.03753e+09 | 0.17039 | 69.8396 | 104.759 | 139.679 | 0 | 0 | 1 | 0.08 | 0.826412 | 0.0661129 | 1.90914 | 1 |
| 200 m Panamax-class cargo ship | 12 | 1.03753e+09 | 0.17039 | 69.8396 | 104.759 | 139.679 | 0.02 | 2.09519 | 0.96 | 0.0768 | 0.826412 | 0.0634684 | 1.90914 | 0.0625 |
| 200 m Panamax-class cargo ship | 12 | 1.03753e+09 | 0.17039 | 69.8396 | 104.759 | 139.679 | 0.05 | 5.23797 | 0.9 | 0.072 | 0.826412 | 0.0595016 | 1.90914 | 0.01 |
| 200 m Panamax-class cargo ship | 12 | 1.03753e+09 | 0.17039 | 69.8396 | 104.759 | 139.679 | 0.08 | 8.38075 | 0.84 | 0.0672 | 0.826412 | 0.0555349 | 1.90914 | 0.00390625 |
| 200 m Panamax-class cargo ship | 12 | 1.03753e+09 | 0.17039 | 69.8396 | 104.759 | 139.679 | 0.12 | 12.5711 | 0.76 | 0.0608 | 0.826412 | 0.0502458 | 1.90914 | 0.00173611 |
| 200 m Panamax-class cargo ship | 12 | 1.03753e+09 | 0.17039 | 69.8396 | 104.759 | 139.679 | 0.2 | 20.9519 | 0.6 | 0.048 | 0.826412 | 0.0396678 | 1.90914 | 0.000625 |
| 200 m Panamax-class cargo ship | 16 | 1.38338e+09 | 0.223212 | 53.3125 | 79.9687 | 106.625 | 0 | 0 | 1 | 0.08 | 0.724376 | 0.0579501 | 2.50098 | 1 |
| 200 m Panamax-class cargo ship | 16 | 1.38338e+09 | 0.223212 | 53.3125 | 79.9687 | 106.625 | 0.02 | 1.59937 | 0.96 | 0.0768 | 0.724376 | 0.0556321 | 2.50098 | 0.0625 |
| 200 m Panamax-class cargo ship | 16 | 1.38338e+09 | 0.223212 | 53.3125 | 79.9687 | 106.625 | 0.05 | 3.99843 | 0.9 | 0.072 | 0.724376 | 0.0521551 | 2.50098 | 0.01 |
| 200 m Panamax-class cargo ship | 16 | 1.38338e+09 | 0.223212 | 53.3125 | 79.9687 | 106.625 | 0.08 | 6.39749 | 0.84 | 0.0672 | 0.724376 | 0.0486781 | 2.50098 | 0.00390625 |
| 200 m Panamax-class cargo ship | 16 | 1.38338e+09 | 0.223212 | 53.3125 | 79.9687 | 106.625 | 0.12 | 9.59624 | 0.76 | 0.0608 | 0.724376 | 0.0440421 | 2.50098 | 0.00173611 |
| 200 m Panamax-class cargo ship | 16 | 1.38338e+09 | 0.223212 | 53.3125 | 79.9687 | 106.625 | 0.2 | 15.9937 | 0.6 | 0.048 | 0.724376 | 0.0347701 | 2.50098 | 0.000625 |
| 200 m Panamax-class cargo ship | 20 | 1.72922e+09 | 0.27528 | 43.2288 | 64.8432 | 86.4575 | 0 | 0 | 1 | 0.08 | 0.52864 | 0.0422912 | 3.08437 | 1 |
| 200 m Panamax-class cargo ship | 20 | 1.72922e+09 | 0.27528 | 43.2288 | 64.8432 | 86.4575 | 0.02 | 1.29686 | 0.96 | 0.0768 | 0.52864 | 0.0405996 | 3.08437 | 0.0625 |
| 200 m Panamax-class cargo ship | 20 | 1.72922e+09 | 0.27528 | 43.2288 | 64.8432 | 86.4575 | 0.05 | 3.24216 | 0.9 | 0.072 | 0.52864 | 0.0380621 | 3.08437 | 0.01 |
| 200 m Panamax-class cargo ship | 20 | 1.72922e+09 | 0.27528 | 43.2288 | 64.8432 | 86.4575 | 0.08 | 5.18745 | 0.84 | 0.0672 | 0.52864 | 0.0355246 | 3.08437 | 0.00390625 |
| 200 m Panamax-class cargo ship | 20 | 1.72922e+09 | 0.27528 | 43.2288 | 64.8432 | 86.4575 | 0.12 | 7.78118 | 0.76 | 0.0608 | 0.52864 | 0.0321413 | 3.08437 | 0.00173611 |
| 200 m Panamax-class cargo ship | 20 | 1.72922e+09 | 0.27528 | 43.2288 | 64.8432 | 86.4575 | 0.2 | 12.9686 | 0.6 | 0.048 | 0.52864 | 0.0253747 | 3.08437 | 0.000625 |
| 300 m ocean container ship | 12 | 1.5563e+09 | 0.166219 | 71.5925 | 107.389 | 143.185 | 0 | 0 | 1 | 0.08 | 0.869716 | 0.0695773 | 1.86239 | 1 |
| 300 m ocean container ship | 12 | 1.5563e+09 | 0.166219 | 71.5925 | 107.389 | 143.185 | 0.02 | 2.14777 | 0.96 | 0.0768 | 0.869716 | 0.0667942 | 1.86239 | 0.0625 |
| 300 m ocean container ship | 12 | 1.5563e+09 | 0.166219 | 71.5925 | 107.389 | 143.185 | 0.05 | 5.36943 | 0.9 | 0.072 | 0.869716 | 0.0626196 | 1.86239 | 0.01 |
| 300 m ocean container ship | 12 | 1.5563e+09 | 0.166219 | 71.5925 | 107.389 | 143.185 | 0.08 | 8.5911 | 0.84 | 0.0672 | 0.869716 | 0.0584449 | 1.86239 | 0.00390625 |
| 300 m ocean container ship | 12 | 1.5563e+09 | 0.166219 | 71.5925 | 107.389 | 143.185 | 0.12 | 12.8866 | 0.76 | 0.0608 | 0.869716 | 0.0528788 | 1.86239 | 0.00173611 |
| 300 m ocean container ship | 12 | 1.5563e+09 | 0.166219 | 71.5925 | 107.389 | 143.185 | 0.2 | 21.4777 | 0.6 | 0.048 | 0.869716 | 0.0417464 | 1.86239 | 0.000625 |
| 300 m ocean container ship | 16 | 2.07507e+09 | 0.217841 | 54.6271 | 81.9407 | 109.254 | 0 | 0 | 1 | 0.08 | 0.84387 | 0.0675096 | 2.44079 | 1 |
| 300 m ocean container ship | 16 | 2.07507e+09 | 0.217841 | 54.6271 | 81.9407 | 109.254 | 0.02 | 1.63881 | 0.96 | 0.0768 | 0.84387 | 0.0648092 | 2.44079 | 0.0625 |
| 300 m ocean container ship | 16 | 2.07507e+09 | 0.217841 | 54.6271 | 81.9407 | 109.254 | 0.05 | 4.09703 | 0.9 | 0.072 | 0.84387 | 0.0607587 | 2.44079 | 0.01 |
| 300 m ocean container ship | 16 | 2.07507e+09 | 0.217841 | 54.6271 | 81.9407 | 109.254 | 0.08 | 6.55525 | 0.84 | 0.0672 | 0.84387 | 0.0567081 | 2.44079 | 0.00390625 |
| 300 m ocean container ship | 16 | 2.07507e+09 | 0.217841 | 54.6271 | 81.9407 | 109.254 | 0.12 | 9.83288 | 0.76 | 0.0608 | 0.84387 | 0.0513073 | 2.44079 | 0.00173611 |
| 300 m ocean container ship | 16 | 2.07507e+09 | 0.217841 | 54.6271 | 81.9407 | 109.254 | 0.2 | 16.3881 | 0.6 | 0.048 | 0.84387 | 0.0405058 | 2.44079 | 0.000625 |
| 300 m ocean container ship | 20 | 2.59384e+09 | 0.268741 | 44.2805 | 66.4207 | 88.561 | 0 | 0 | 1 | 0.08 | 0.764059 | 0.0611247 | 3.01111 | 1 |
| 300 m ocean container ship | 20 | 2.59384e+09 | 0.268741 | 44.2805 | 66.4207 | 88.561 | 0.02 | 1.32841 | 0.96 | 0.0768 | 0.764059 | 0.0586797 | 3.01111 | 0.0625 |
| 300 m ocean container ship | 20 | 2.59384e+09 | 0.268741 | 44.2805 | 66.4207 | 88.561 | 0.05 | 3.32104 | 0.9 | 0.072 | 0.764059 | 0.0550122 | 3.01111 | 0.01 |
| 300 m ocean container ship | 20 | 2.59384e+09 | 0.268741 | 44.2805 | 66.4207 | 88.561 | 0.08 | 5.31366 | 0.84 | 0.0672 | 0.764059 | 0.0513447 | 3.01111 | 0.00390625 |
| 300 m ocean container ship | 20 | 2.59384e+09 | 0.268741 | 44.2805 | 66.4207 | 88.561 | 0.12 | 7.97049 | 0.76 | 0.0608 | 0.764059 | 0.0464548 | 3.01111 | 0.00173611 |
| 300 m ocean container ship | 20 | 2.59384e+09 | 0.268741 | 44.2805 | 66.4207 | 88.561 | 0.2 | 13.2841 | 0.6 | 0.048 | 0.764059 | 0.0366748 | 3.01111 | 0.000625 |
| 10 m craft (prior run reference) | 4.85962 | 2.10084e+07 | 0.0909596 | 130.827 | 196.241 | 261.655 | 0 | 0 | 1 | 0.08 | - | - | 1.01916 | 1 |
| 10 m craft (prior run reference) | 4.85962 | 2.10084e+07 | 0.0909596 | 130.827 | 196.241 | 261.655 | 0.02 | 3.92482 | 0.96 | 0.0768 | - | - | 1.01916 | 0.0625 |
| 10 m craft (prior run reference) | 4.85962 | 2.10084e+07 | 0.0909596 | 130.827 | 196.241 | 261.655 | 0.05 | 9.81204 | 0.9 | 0.072 | - | - | 1.01916 | 0.01 |
| 10 m craft (prior run reference) | 4.85962 | 2.10084e+07 | 0.0909596 | 130.827 | 196.241 | 261.655 | 0.08 | 15.6993 | 0.84 | 0.0672 | - | - | 1.01916 | 0.00390625 |
| 10 m craft (prior run reference) | 4.85962 | 2.10084e+07 | 0.0909596 | 130.827 | 196.241 | 261.655 | 0.12 | 23.5489 | 0.76 | 0.0608 | - | - | 1.01916 | 0.00173611 |
| 10 m craft (prior run reference) | 4.85962 | 2.10084e+07 | 0.0909596 | 130.827 | 196.241 | 261.655 | 0.2 | 39.2482 | 0.6 | 0.048 | - | - | 1.01916 | 0.000625 |

Reading [MODELED]:
- Optimum spacing is tens of micrometres on cargo hulls, smaller at higher speed. Rounded tips keep most of the benefit at small rounding: retention 0.96 at r_tip/s 0.02 and 0.90 at 0.05, falling to 0.60 at 0.20.
- Total ship resistance reduction is the skin-friction reduction times the skin-friction share of total resistance, so it is smaller on ships and speeds where wave resistance is large.
- Durability: tip bending stress ratio versus a razor tip (taken as r_tip/s 0.005) falls as the tip is rounded [MODELED section-modulus estimate]. Rounded tips also resist chipping and handling damage.
- Biofouling reality: a 100 um biofilm is thicker than the riblet height on most cargo cases above, so fouling buries the riblets unless they are made in a foul-release silicone or fluoropolymer film and groomed on a schedule. Hull roughness of 150 um (ITTC standard) is already larger than the riblet height, so riblets only help on a smooth, clean, newly coated hull.

## 4. Combined cargo-hull stack

Stack: sleek slightly rounded bow (volume-feasible choice at service speed) + rounded-tip micro-riblet foul-release film (r_tip/s 0.05) + retractable waterline collar (stowed penalty 0.002 of total resistance [ASSUMED]) + MHD/piezo fouling sensor (saving 0.01 [ASSUMED], from earlier cleaning) + internal hexcomb only where it saves mass. 280 steaming days per year, fuel 600 USD/t [ASSUMED], CO2 factor 3.114 [PUBLISHED].

| Ship | Service, kt | Reference fuel, t/yr | Bow angle, deg | Bow r, m | Bow saving, Hs 2 m head sea | Bow saving, calm | Riblet s15, um | Riblet total reduction | Stowed collar penalty | Sensor saving | Combined resistance saving | Fuel saved, t/yr | Fuel cost saved, USD/yr | CO2 cut, t/yr |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 100 m coastal feeder | 14 | 2481.84 | 18 | 0.05 | 0.10137 | 0.029459 | 86.7979 | 0.0402597 | 0.002 | 0.01 | 0.144465 | 358.54 | 215124 | 1116.49 |
| 200 m Panamax-class cargo ship | 18 | 16338.7 | 18 | 0.05 | 0.0823821 | 0.0373161 | 71.5925 | 0.0455024 | 0.002 | 0.01 | 0.13116 | 2142.99 | 1.28579e+06 | 6673.26 |
| 300 m ocean container ship | 22 | 42978.4 | 12 | 0.05 | 0.0518654 | 0.0140026 | 60.7196 | 0.0506501 | 0.002 | 0.01 | 0.107107 | 4603.3 | 2.76198e+06 | 14334.7 |

| Ship | Structure panel | Panel net saving, kg/m2 | Net ship saving, hull-girder basis, t | Extra payload, t | Extra TEU | Extra cargo revenue, USD/yr | Bow forebody volume change, m3 |
|---|---|---|---|---|---|---|---|
| 100 m coastal feeder | 6 mm faces, 120 mm core | -25.4486 | -72.0831 | 0 | 0 | 0 | -183.154 |
| 200 m Panamax-class cargo ship | 8 mm faces, 120 mm core | -15.5351 | -290.449 | 0 | 0 | 0 | -2499.19 |
| 300 m ocean container ship | 8 mm faces, 120 mm core | 9.8205 | - | 0 | 0 | 0 | 0 |

The combined saving uses the head-sea (Hs 2 m) bow saving; in calm water the bow saving is smaller, so the calm-water combined saving is lower. Fuel saving is proportional to resistance saving at constant speed [ASSUMED].

Retractable waterline collar, scaled geometrically from the prior 10 m craft run [MODELED scaling, hypothesis only]:

| Ship | Area ratio vs 10 m craft | Roll energy per cycle, J | Heave energy per cycle, J |
|---|---|---|---|
| 100 m coastal feeder | 53.3333 | 50489.2 | 14838.3 |
| 200 m Panamax-class cargo ship | 214.667 | 406438 | 59724.3 |
| 300 m ocean container ship | 430 | 1.22121e+06 | 119634 |

MHD fouling sensor carried from the prior run: 0.5 T, open-circuit 0.429583 V at 42.9583 m/s, light biofilm -0.827854 dB, scaled -7.9588 dB on the loaded reading [MODELED, prior run]. On a cargo ship the same electrode pair can be placed in a hull-flush sampling channel or sea chest to track slime growth on the riblet film.

### 4.1 Build chain

| Stage | What is built | Equipment | Main modeled gain | Limit |
|---|---|---|---|---|
| C0 today, retrofit | Foul-release film with rounded-tip micro-riblets (r_tip/s 0.02 to 0.05) on a clean hull; hull-flush MHD/piezo fouling sensor | Dry-dock coating, adhesive film, standard sensors | Riblet total resistance cut of a few percent, sensor times cleaning | Fouling and roughness bury riblets; film life |
| C1 retrofit | Bolt-on or welded bow section with sleek waterline and stem nose rounded to 0.05 to 0.15 m | Normal shipyard steel work | Head-sea resistance cut on blunt-bowed ships | Bow volume and length limits; class approval |
| C2 new build | Retractable waterline hexcomb/baffled collar for heavy-sea roll, heave and slap damping | Hydraulic or electric retraction | Stability and slap damping in heavy seas | Stowed drag; deployed drag when running |
| C3 new build | Steel hexcomb sandwich in decks, hatch covers, bulkheads and secondary structure | Laser-welded sandwich panel lines | Local stiffness per mass | Hull-girder area; inspection; sealed-cell corrosion |
| C4 later | Integrated sandwich hull with internal hexcomb where hull-girder checks allow, with the own work units and construction when built | Future yard capability | Only if hull-girder area is kept | Not supported for full hull by this model against stiffened steel |

Note on the 300 m row: the 8 mm / 120 mm steel hexcomb panel is lighter per square metre than the stiffened panel (net 9.8205 kg/m2) but reaches only D / D_long 0.798978, so it is not an equal-stiffness replacement and no ship-level saving is credited.

the standing rule is kept: a version that works today with normal equipment (C0 to C2) and a version using the inventions for when they are built (C3 to C4).

## 5. Cross-family sleek sharp-yet-slightly-rounded micro-riblets sweep 

Pipe and duct friction: Haaland smooth-pipe Darcy factor [PUBLISHED]; flat hull: ITTC Cf [PUBLISHED]. Pipe u_tau = U sqrt(f/8) [DERIVED].

| Family | Case | Regime | Re | Friction coeff | u_tau, m/s | s at s+ 15, um | r_tip/s | r_tip, um | Friction reduction | Head-loss or drag cut, % | Flow gain at equal head, % |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 039/042 air | transport duct, high Re | turbulent | 329815 | 0.00352379 | 0.41975 | 541.752 | 0 | 0 | 0.08 | 8 | - |
| 039/042 air | transport duct, high Re | turbulent | 329815 | 0.00352379 | 0.41975 | 541.752 | 0.02 | 10.835 | 0.0768 | 7.68 | - |
| 039/042 air | transport duct, high Re | turbulent | 329815 | 0.00352379 | 0.41975 | 541.752 | 0.05 | 27.0876 | 0.072 | 7.2 | - |
| 039/042 air | heat-transfer duct wall | turbulent | 32981.5 | 0.00569949 | 0.53383 | 425.978 | 0 | 0 | 0.08 | 8 | - |
| 039/042 air | heat-transfer duct wall | turbulent | 32981.5 | 0.00569949 | 0.53383 | 425.978 | 0.02 | 8.51957 | 0.0768 | 7.68 | - |
| 039/042 air | heat-transfer duct wall | turbulent | 32981.5 | 0.00569949 | 0.53383 | 425.978 | 0.05 | 21.2989 | 0.072 | 7.2 | - |
| 040 freshwater | hydraulic pipe 0.2 m | turbulent | 597610 | 0.0126599 | 0.119341 | 126.193 | 0 | 0 | 0.08 | 8 | 4.67631 |
| 040 freshwater | hydraulic pipe 0.2 m | turbulent | 597610 | 0.0126599 | 0.119341 | 126.193 | 0.02 | 2.52385 | 0.0768 | 7.68 | 4.47732 |
| 040 freshwater | hydraulic pipe 0.2 m | turbulent | 597610 | 0.0126599 | 0.119341 | 126.193 | 0.05 | 6.30964 | 0.072 | 7.2 | 4.18082 |
| 040 freshwater | hydraulic-ram drive pipe 0.1 m | turbulent | 199203 | 0.0155131 | 0.0880712 | 170.998 | 0 | 0 | 0.08 | 8 | 4.72595 |
| 040 freshwater | hydraulic-ram drive pipe 0.1 m | turbulent | 199203 | 0.0155131 | 0.0880712 | 170.998 | 0.02 | 3.41996 | 0.0768 | 7.68 | 4.52481 |
| 040 freshwater | hydraulic-ram drive pipe 0.1 m | turbulent | 199203 | 0.0155131 | 0.0880712 | 170.998 | 0.05 | 8.5499 | 0.072 | 7.2 | 4.22512 |
| 048/050 liquid cooling | turbulent supply manifold 40 mm | turbulent | 79681.3 | 0.0187011 | 0.0966982 | 155.742 | 0 | 0 | 0.08 | 8 | 4.77733 |
| 048/050 liquid cooling | turbulent supply manifold 40 mm | turbulent | 79681.3 | 0.0187011 | 0.0966982 | 155.742 | 0.02 | 3.11485 | 0.0768 | 7.68 | 4.57397 |
| 048/050 liquid cooling | turbulent supply manifold 40 mm | turbulent | 79681.3 | 0.0187011 | 0.0966982 | 155.742 | 0.05 | 7.78712 | 0.072 | 7.2 | 4.27097 |
| 048/050 liquid cooling | turbulent return manifold 25 mm | turbulent | 74701.2 | 0.0189618 | 0.146055 | 103.112 | 0 | 0 | 0.08 | 8 | 4.78138 |
| 048/050 liquid cooling | turbulent return manifold 25 mm | turbulent | 74701.2 | 0.0189618 | 0.146055 | 103.112 | 0.02 | 2.06224 | 0.0768 | 7.68 | 4.57784 |
| 048/050 liquid cooling | turbulent return manifold 25 mm | turbulent | 74701.2 | 0.0189618 | 0.146055 | 103.112 | 0.05 | 5.15559 | 0.072 | 7.2 | 4.27458 |
| 064 seawater | internal seawater Venturi / intake duct 0.02 m | turbulent | 721988 | 0.0122491 | 1.68094 | 10.619 | 0 | 0 | 0.08 | 8 | 4.66881 |
| 064 seawater | internal seawater Venturi / intake duct 0.02 m | turbulent | 721988 | 0.0122491 | 1.68094 | 10.619 | 0.02 | 0.212381 | 0.0768 | 7.68 | 4.47014 |
| 064 seawater | internal seawater Venturi / intake duct 0.02 m | turbulent | 721988 | 0.0122491 | 1.68094 | 10.619 | 0.05 | 0.530951 | 0.072 | 7.2 | 4.17412 |
| 064 seawater | 10 m craft hull at 2.5 m/s | turbulent | 2.10084e+07 | 0.00264757 | 0.0909596 | 196.241 | 0 | 0 | 0.08 | 8 | - |
| 064 seawater | 10 m craft hull at 2.5 m/s | turbulent | 2.10084e+07 | 0.00264757 | 0.0909596 | 196.241 | 0.02 | 3.92482 | 0.0768 | 7.68 | - |
| 064 seawater | 10 m craft hull at 2.5 m/s | turbulent | 2.10084e+07 | 0.00264757 | 0.0909596 | 196.241 | 0.05 | 9.81204 | 0.072 | 7.2 | - |

| Family | Case | Smooth head loss, Pa | Head loss with riblets, r_tip/s 0.05, Pa |
|---|---|---|---|
| 040 freshwater | hydraulic pipe 0.2 m | 28433.4 | 26386.2 |
| 040 freshwater | hydraulic-ram drive pipe 0.1 m | 15485.2 | 14370.2 |
| 048/050 liquid cooling | turbulent supply manifold 40 mm | 4666.85 | 4330.84 |
| 048/050 liquid cooling | turbulent return manifold 25 mm | 17034.9 | 15808.4 |
| 064 seawater | internal seawater Venturi / intake duct 0.02 m | 289622 | 268769 |

### 5.1 Laminar microchannels (048/050)

| Dh, mm | U, m/s | Re | Regime | f smooth (64/Re) | Grooved wetted perimeter ratio | Laminar friction increase, full groove, % |
|---|---|---|---|---|---|---|
| 1 | 0.5 | 498.008 | laminar | 0.128512 | 1.41421 | 41.4214 |
| 1 | 1 | 996.016 | laminar | 0.064256 | 1.41421 | 41.4214 |
| 2 | 0.5 | 996.016 | laminar | 0.064256 | 1.41421 | 41.4214 |
| 0.5 | 1 | 498.008 | laminar | 0.128512 | 1.41421 | 41.4214 |

Riblets reduce turbulent drag by lifting streamwise vortices off the wall. In laminar flow there are no such vortices, so grooves only add wetted area; the 41.4214% figure is a perimeter-ratio upper estimate for fully grooved walls [MODELED].

### 5.2 Heat-transfer walls: riblets vs concave dimples

| Riblet skin-friction reduction | Nu/Nu0 | f/f0 | TPF |
|---|---|---|---|
| 0.08 | 0.96 | 0.92 | 0.987056 |
| 0.0768 | 0.9616 | 0.9232 | 0.987558 |
| 0.072 | 0.964 | 0.928 | 0.988313 |

Riblet heat-transfer estimate assumes the heat-transfer drop is half the friction drop [ASSUMED, Reynolds-analogy style]. Riblet TPF stays below 1, while concave dimples reached TPF 1.63988 to 1.77625 in the earlier hotspot/dimple run [DERIVED there]. So riblets belong on transport walls, dimples on heat-transfer walls.

### 5.3 064 internal seawater intake at 42.9583 m/s

- Spacing s+ 15: 10.619 um; tip radius at r_tip/s 0.05: 0.530951 um [DERIVED]. This is very small: it needs micro-machining or a fine film, and it is easily buried by scale or biofilm or worn by sand.
- Dynamic pressure 945775 Pa, local static pressure estimate 160730 Pa absolute, cavitation number 0.167472, in the groove valley 0.0674716 [MODELED, 100 m gauge head carried from prior run, inlet losses ignored]. Low cavitation numbers mean cavitation erosion risk on riblet tips; rounded tips reduce local low-pressure peaks.
- Wall shear 2896.22 Pa [DERIVED].

### 5.4 Where each wall texture belongs

| Texture | Where |
|---|---|
| rounded-tip micro-riblets | turbulent low-drag transport walls: cargo hull skin, 039/042 transport ducts, 040 pipes, 048/050 turbulent manifolds, 064 hull and intake |
| concave dimples | heat-transfer walls where mixing raises heat transfer more than friction, 039/042 heat-transfer ducts, cooling plates in turbulent flow |
| smooth walls | laminar microchannels (Re below 2300), 048/050 cold-plate microchannels, where grooves add wetted area |

## 6. Leftovers to watch

1. Steel hexcomb on the 100 m feeder saves 51.1884 t on the local-bending basis but -41.3573 t on the hull-girder basis; the gap is the axial steel that must be restored.
2. 300 m ship: best sweep member reaches only D / D_long 0.798978; core needed at 8 mm faces 135.219 mm, outside the 120 mm sweep limit.
3. Michell thin-ship cross-check overpredicts wave resistance and is non-monotonic with angle at some speeds; Holtrop angle scaling is used for the level.
4. Added-resistance bluntness factor, nose-drag factors, edge-stress factor and slamming coefficient are assumed; towing-tank or CFD checks needed.
5. 8 deg bow on the 100 m feeder loses 2338.71 m3 forebody volume (61.1147 TEU boxes) and adds 6.92296 m length.
6. Riblet retention model is a linear protrusion-height scaling; measured tip-rounding curves may differ.
7. Fouling sensor saving 1% and stowed collar penalty 0.2% are assumed.
8. Collar roll and heave energies are geometric scalings from the 10 m craft, not ship motion calculations.
9. Intake cavitation estimate ignores inlet losses and the Venturi pressure recovery.
11. Stem nose drag term gives 7.40635% of calm Rt for a 0.60 m nose on the 100 m feeder at 16 kt; this assumed term likely overstates blunt-stem drag, and part of the modeled bow saving versus the 0.60 m reference nose comes from it.
10. Sandwich area fraction 0.50, kept frame share 0.35 and allowances are assumed; a yard weight estimate would replace them.

Deterministic script (fixed constants, no randomness). sims/run_all.sh runs the sim and builds this report; sims/verify_twice.sh runs the full set twice and compares SHA-256 of the results file and this report. Verified hashes are in CHECKSUMS.txt and VERIFY-2RUN.txt. Hygiene scan (dashes, verdict words, private terms) is in sims/hygiene_check.py.
