# Joint Check: Hex Cupola Shell + Center Hot Core / Hybrid Rear-and-Top Exhaust (2026-12-12)

Ordinary commercial hardware only. No claim text. First-pass lumped screens, not CFD and not prototype data. Every figure is tagged [PUBLISHED], [MODELED], [DERIVED] or [ASSUMED]. Script: console_cupola_hybrid_verify.py (runs in about 1.2 s); full raw output: console_cupola_hybrid_verify_output.txt (also appended below).

## Headline (dusty filters 30%, 20 Pa dense stack, hottest-branch rule, full speed)
Config P = standard 140 x 25 mm top fan, three 92 mm rear fans, locked stack rule (the conservative case). Config S = slim 140 x 15 mm top fan on a derated curve [ASSUMED].

| Item | 138.0 mm | 145.0 mm | 150.0 mm |
|---|---|---|---|
| Shelf margin vs 150.0 mm [DERIVED] | +12.0 mm | +5.0 mm | +0.0 mm |
| Exact-geometry volume [DERIVED] | 7.9305 L | 8.3328 L | 8.6201 L |
| Tip angle, uniform solid [DERIVED] | 70.0837 deg | 69.1584 deg | 68.5044 deg |
| Fin height available, std 25 mm fan, locked rule [DERIVED] | 47.74 mm | 54.74 mm | 59.74 mm |
| Fin height available, slim 15 mm fan, locked rule [DERIVED] | 57.74 mm | 64.74 mm (cap 60.0) | 69.74 mm (cap 60.0) |
| Fin height available, explicit bottom-up stack, std fan [DERIVED] | 72.40 mm | 79.40 mm | 84.40 mm |
| P headroom at 50.0 C, unshrouded / shrouded [MODELED] | 934.1 W / 1004.8 W | 971.7 W / 1044.0 W | 996.5 W / 1069.9 W |
| P headroom at 55.0 C, unshrouded / shrouded [MODELED] | 1109.9 W / 1194.7 W | 1155.0 W / 1241.8 W | 1184.8 W / 1272.8 W |
| P SoC at 350 W / 420 W / 500 W (limit 95.0 C) [MODELED] | 72.09 / 83.29 / 96.10 C | 68.75 / 79.17 / 91.07 C | 66.84 / 76.80 / 88.18 C |
| P VRM / PSU / NVMe at 500 W [MODELED] | 48.90 / 46.89 / 41.84 C | 49.20 / 46.55 / 41.82 C | 49.41 / 46.32 / 41.81 C |
| S headroom at 50.0 C shrouded [MODELED] | 1033.5 W | 1045.6 W | 1045.0 W |
| S SoC at 500 W [MODELED] | 89.92 C | 88.64 C | 88.66 C |
| P noise at 350 W, shrouded, straight front intake, flat top [MODELED ranking] | 10.35 dBA | 6.61 dBA | 4.38 dBA |
| P noise, shrouded, lined 90 deg bend, 45 deg rear louvers [MODELED ranking] | 7.30 dBA | 3.55 dBA | 1.32 dBA |
| S noise, shrouded, straight, flat top / lined + 45 deg louvers [MODELED ranking] | 5.94 / 2.89 dBA | 4.93 / 1.88 dBA | 4.94 / 1.89 dBA |
| Filter-to-tray gap, max (target 45.0 mm) [DERIVED] | 50.222 mm (+5.222) | 51.114 mm (+6.114) | 51.700 mm (+6.700) |
| 92 mm rear fan: face-to-ring radial margin (15.0 mm gap) / outboard bulge needed [DERIVED] | -18.347 / 20.209 mm | -16.423 / 17.940 mm | -15.136 / 16.446 mm |
| 80 mm rear fan: radial margin / bulge needed [DERIVED] | -13.315 / 14.667 mm | -11.594 / 12.665 mm | -10.443 / 11.346 mm |

Calibration: the same script rebuilds the prior Hybrid taller (155.76 mm, vertical walls) at 993.1 W, 1065.6 W and 1180.6 W, matching the earlier study exactly.

## Plain-English reading
- Vertical stack: at 138.0 mm the locked stack rule leaves only 47.74 mm of fin height with the standard 25 mm top fan (12.26 mm under the 60.0 mm design fin), which costs 59.0 W of unshrouded 50.0 C headroom against the 155.76 mm shell (934.1 W vs 993.1 W) and puts the SoC at 96.10 C at 500 W, 1.10 K over the 95.0 C limit. A slim 15 mm top fan restores 57.74 mm of fin and brings 500 W to 89.92 C, but its curve is an assumed derate. The explicit bottom-up stack is 24.66 mm lighter than the locked rule, so the true fin height lies between the two; a bench stack measurement decides it.
- At 145.0 mm every power level passes with the standard fan (SoC 91.07 C at 500 W, 3.93 K margin) and the shelf margin is +5.0 mm. At 150.0 mm the thermals are best (88.18 C) and quietest (4.38 dBA) but the shelf margin is exactly 0.0 mm and the tip angle falls to 68.5044 deg.
- The 92 mm rear fans fit the sloped rear facets themselves (slant room +27.979 to +39.250 mm, facet width margin +30.852 to +34.834 mm). What does not fit is the 15.0 mm air gap between the fan face and the 75.0 mm radius fin ring: the sloped wall leans inward, so the fan face lands 15.136 to 18.347 mm short. Fixes: an outboard bulge or angled shroud of 16.446 to 20.209 mm for 92 mm fans, or 11.346 to 14.667 mm for 80 mm fans, or a smaller ring (a radius of 56.653 to 59.864 mm would fit at 92 mm). The 80 mm option loses 56.4 W of shrouded 50.0 C headroom at 145.0 mm (987.6 W vs 1044.0 W) and is 1.58 dBA louder.
- Noise: the straight front intake against the lined 90 deg bend is worth 2.50 dBA at 138.0 mm and 2.50 dBA at 145.0 mm (P shrouded), and the 45 deg rear louvers add 0.31 dBA of benefit on top (flat top vs louvers, straight intake). Every cupola row sits at or just above the 0.30 minimum stable speed.
- Stability and underside: the tray and 140 mm filter fit side by side with 50.222 to 51.700 mm of gap, but only if the filter sits 70.111 to 70.850 mm behind the core center. With the filter centered under the core (y = +10.0 mm) the tray overlaps it by 19.150 to 19.889 mm. About 0.38 of the fin-ring footprint sits over the filter in the rear-shifted position, and the intake duct from the shifted filter is not modeled.

## Recommendation (for project to decide; the locked flagship text still says about 138 mm until choice open)
- Cupola height 145.0 mm (shelf margin +5.0 mm, tip angle 69.1584 deg against about 69.4 deg, gap -0.2416 deg).
- Fan stack: 140 x 25 mm standard top fan with the 45 deg rear-angled louver grille on the flat top (flat inner width 181.218 mm vs 144.0 mm frame, 37.218 mm spare), three 92 mm rear fans on the sloped rear facets with a 17.940 mm outboard bulge or angled shroud, front intake through a lined 90 deg bend, shrouded and vaned swirl, radial fins at 54.74 mm (locked rule) up to 60.0 mm (if the bench stack confirms the lighter explicit stack).
- Modeled result at 145.0 mm: 971.7 W (1044.0 W shrouded) at 50.0 C, 1155.0 W (1241.8 W shrouded) at 55.0 C, SoC 68.75 C / 79.17 C / 91.07 C at 350 / 420 / 500 W, 3.55 dBA ranking with the lined bend and louvers.
- Optional upgrade: slim 15 mm top fan at 145.0 mm gives fin 60.0 mm, 1045.6 W shrouded, SoC 88.64 C at 500 W and 4.93 dBA straight / 1.88 dBA lined with louvers, pending a measured slim fan curve.
- 138.0 mm works only with the slim top fan (SoC 89.92 C at 500 W); with the standard fan it is 1.10 K over the SoC limit at 500 W.

## Leftovers to watch (near-misses with exact gaps)
- 138.0 mm, standard fan, 500 W: SoC 96.10 C, 1.10 K over the 95.0 C limit. 145.0 mm: 3.93 K under.
- Rear fan ring gap short by 18.347 mm (92 mm) and 13.315 mm (80 mm) at 138.0 mm; 16.423 and 11.594 mm at 145.0 mm; 15.136 and 10.443 mm at 150.0 mm.
- Locked-rule fin height under the 60.0 mm design fin by 12.26 mm (138.0), 5.26 mm (145.0), 0.26 mm (150.0).
- Filter must sit 70.111 mm behind the core center; centered, the tray overlaps it by 19.889 mm; the tray runs under the front 24.889 mm of the ring footprint at 138.0 mm.
- 150.0 mm cupola has 0.0 mm of shelf margin.
- Exact-geometry volume 7.9305 L is 0.0495 L under the quoted 7.98 L; tip angle 70.0837 deg is 0.6837 deg over the quoted 69.4 deg (the voxel sweep and this exact geometry differ).
- Slim 15 mm fan curve (0.80 x pressure, 0.85 x flow, +1.0 dBA) and the 4.0 / 8.0 / 3.0 mm stack pieces are [ASSUMED].
- Earlier leftovers still open: controller ring thumb margin 0.00 to +0.50 mm, detached 15 W pad 1.20 K over 38.0 C, front rim 27.79 mm short, wavy-rim noise credit of 1.0 dB [ASSUMED].

## Appendix: full script output
Ordinary commercial hardware only. No claim text. First-pass lumped screens, not CFD or prototype data. Every figure carries a tag.
Inputs read from console_amphitheater_vortex_study.py (fan curves, 20.0 Pa dense fins, 30% dust, heat split 250/30/35/20/15 W, limits SoC 95.0 C, VRM 105.0 C, PSU 90.0 C, NVMe 70.0 C, targets 50.0 C at 350 W and 55.0 C at 420 W and 500 W) and console_polyhedra_vertex_sweep.py (Hex Cupola unit shape: base circumradius 1, top 0.6, height 0.75, flat front face, 20.0 mm base slab, 140 mm filter disk, 100 x 110 mm tray).

### 0. Calibration against the prior Hybrid taller
Prior H-tall (S4 155.76 mm, vertical walls) rebuilt here [MODELED]: headroom at 50.0 C 993.1 W (prior 993.1 W), shrouded 1065.6 W (prior 1065.6 W), 55.0 C 1180.6 W (prior 1180.6 W).

### 1. Cupola geometry (same footprint, three heights) [DERIVED]
Unit shape scaled so the 138.0 mm variant is the sweep shape: base circumradius 184.000 mm, top 110.400 mm (ratio 0.6), wall 5.0 mm [ASSUMED]. The 145.0 and 150.0 mm variants stretch only the height.

| Height | Base flat-to-flat x vertex-to-vertex | Top flat-to-flat | Wall tilt from vertical | Slant length | Volume | Shelf margin (150.0 mm) | Centroid height | Tip angle |
|---|---|---|---|---|---|---|---|---|
| 138.0 mm | 318.697 x 368.000 mm | 191.218 mm | 24.7913 deg | 152.009 mm | 7.9305 L | +12.0 mm | 57.735 mm | 70.0837 deg |
| 145.0 mm | 318.697 x 368.000 mm | 191.218 mm | 23.7295 deg | 158.391 mm | 8.3328 L | +5.0 mm | 60.663 mm | 69.1584 deg |
| 150.0 mm | 318.697 x 368.000 mm | 191.218 mm | 23.0221 deg | 162.981 mm | 8.6201 L | +0.0 mm | 62.755 mm | 68.5044 deg |

- Quoted earlier: 7.98 L and 69.4 deg [MODELED, voxel sweep]. Exact-geometry volume at 138.0 mm is 7.9305 L (gap 0.0495 L) and uniform-solid tip angle 70.0837 deg (gap +0.6837 deg from 69.4) [DERIVED].

### 2. Vertical Z-stack at the core center (under the flat top)
Explicit bottom-up pieces [ASSUMED]: feet 6.0, underside bay (140 mm filter 10.0 mm, tray 9.0 mm side by side) 10.0, base plate with pad channel 3.0, PCB 1.6, TIM pad 1.0, vapor chamber 4.0 (liquid cold-plate option 12.0), fan-to-roof clearance 4.0, 45 deg rear louver grille 8.0, roof 3.0 = 40.6 mm without fan and fins [DERIVED].
Locked rule from the prior study [DERIVED]: shell height minus 55.26 mm non-zone, fin + fan + 10.0 mm gap must fit the zone. The explicit pieces are 24.66 mm lighter than the locked rule, so the true fin height lies between the two columns.

| Height | Top fan | Fin height, locked rule | Fin height, locked rule + 3.0 mm regained | Fin height, locked rule + 6.0 mm regained | Fin height, explicit, vapor chamber | Fin height, explicit, cold plate | Design cap |
|---|---|---|---|---|---|---|---|
| 138.0 mm | 25 mm std | 47.74 mm (-12.26 vs 60.0) | 50.74 mm | 53.74 mm | 72.40 mm | 64.40 mm | 60.0 mm |
| 138.0 mm | 15 mm slim | 57.74 mm (-2.26 vs 60.0) | 60.74 mm | 63.74 mm | 82.40 mm | 74.40 mm | 60.0 mm |
| 145.0 mm | 25 mm std | 54.74 mm (-5.26 vs 60.0) | 57.74 mm | 60.74 mm | 79.40 mm | 71.40 mm | 60.0 mm |
| 145.0 mm | 15 mm slim | 64.74 mm (+4.74 vs 60.0) | 67.74 mm | 70.74 mm | 89.40 mm | 81.40 mm | 60.0 mm |
| 150.0 mm | 25 mm std | 59.74 mm (-0.26 vs 60.0) | 62.74 mm | 65.74 mm | 84.40 mm | 76.40 mm | 60.0 mm |
| 150.0 mm | 15 mm slim | 69.74 mm (+9.74 vs 60.0) | 72.74 mm | 75.74 mm | 94.40 mm | 86.40 mm | 60.0 mm |
- Regained 3.0 to 6.0 mm is the aerogel barrier the top face no longer carries now that the charger is a slide-out tray [DERIVED from the prior study, not applied to the thermal runs below].
- Top flat inner width 181.218 mm / 181.218 mm / 181.218 mm against the 144.0 mm frame of the 140 mm fan (same at all heights): margin 37.218 mm [DERIVED].

### 2.1 Rear exhaust fans on the sloped rear facets (slab 20.0 mm, wall 5.0 mm, fin ring radius 75.0 mm, air gap 15.0 mm to the fan face)

| Height | Fan | Frame | Slant room left (6.0 mm top margin) | Facet width at fan top vs frame | Fan face to fin ring radial margin | Outboard bulge needed | Ring radius that would fit | Verdict |
|---|---|---|---|---|---|---|---|---|
| 138.0 mm | 92 mm | 96.0 mm | +27.979 mm | 126.852 mm vs 96.0 mm (+30.852 mm) | -18.347 mm | 20.209 mm | 56.653 mm | fits with outboard bulge |
| 138.0 mm | 80 mm | 84.0 mm | +39.979 mm | 132.662 mm vs 84.0 mm (+48.662 mm) | -13.315 mm | 14.667 mm | 61.685 mm | fits with outboard bulge |
| 145.0 mm | 92 mm | 96.0 mm | +34.544 mm | 129.240 mm vs 96.0 mm (+33.240 mm) | -16.423 mm | 17.940 mm | 58.577 mm | fits with outboard bulge |
| 145.0 mm | 80 mm | 84.0 mm | +46.544 mm | 134.816 mm vs 84.0 mm (+50.816 mm) | -11.594 mm | 12.665 mm | 63.406 mm | fits with outboard bulge |
| 150.0 mm | 92 mm | 96.0 mm | +39.250 mm | 130.834 mm vs 96.0 mm (+34.834 mm) | -15.136 mm | 16.446 mm | 59.864 mm | fits with outboard bulge |
| 150.0 mm | 80 mm | 84.0 mm | +51.250 mm | 136.253 mm vs 84.0 mm (+52.253 mm) | -10.443 mm | 11.346 mm | 64.557 mm | fits with outboard bulge |
- Front tech zone (45.0 mm) margin at mid-height, core center y = +10.0 mm: 138.0 mm: +11.971 mm; 145.0 mm: +12.017 mm; 150.0 mm: +12.046 mm [DERIVED].

### 3. Joint thermal and airflow (20.0 Pa dense stack, mesh and intake 30% clogged, hottest-branch rule, full speed)
Cupola vent area per facet from slant length and facet width [DERIVED]; wall K scaled by (locked vertical wall area / facet area)^2. Configs: P = std 25 mm top fan + 3 x 92 rear (locked stack rule, conservative); S = slim 15 mm top fan (derated curve, 0.80 x pressure, 0.85 x flow [ASSUMED]); R = 3 x 80 mm rear; U = explicit stack, fin 60.0 mm (upper bracket).

| Config | Height | Fin height | Flow shrouded | Headroom 50.0 C | Headroom 50.0 C shrouded | Headroom 55.0 C | Headroom 55.0 C shrouded |
|---|---|---|---|---|---|---|---|
| P | 138.0 mm | 47.74 mm | 53.982 L/s | 934.1 W | 1004.8 W | 1109.9 W | 1194.7 W |
| P | 145.0 mm | 54.74 mm | 55.801 L/s | 971.7 W | 1044.0 W | 1155.0 W | 1241.8 W |
| P | 150.0 mm | 59.74 mm | 57.023 L/s | 996.5 W | 1069.9 W | 1184.8 W | 1272.8 W |
| S | 138.0 mm | 57.74 mm | 53.725 L/s | 957.3 W | 1033.5 W | 1137.7 W | 1229.2 W |
| S | 145.0 mm | 60.00 mm | 55.219 L/s | 969.0 W | 1045.6 W | 1151.8 W | 1243.6 W |
| S | 150.0 mm | 60.00 mm | 56.147 L/s | 968.6 W | 1045.0 W | 1151.3 W | 1242.9 W |
| R | 138.0 mm | 47.74 mm | 50.621 L/s | 896.8 W | 958.8 W | 1065.1 W | 1139.5 W |
| R | 145.0 mm | 54.74 mm | 51.811 L/s | 925.0 W | 987.6 W | 1099.0 W | 1174.1 W |
| R | 150.0 mm | 59.74 mm | 52.585 L/s | 943.1 W | 1006.0 W | 1120.7 W | 1196.2 W |
| U | 138.0 mm | 60.00 mm | 54.759 L/s | 997.9 W | 1071.8 W | 1186.5 W | 1275.1 W |
| U | 145.0 mm | 60.00 mm | 56.110 L/s | 998.2 W | 1071.8 W | 1186.8 W | 1275.1 W |
| U | 150.0 mm | 60.00 mm | 57.038 L/s | 997.8 W | 1071.2 W | 1186.3 W | 1274.4 W |

### 3.1 Component temperatures with underside pads, shrouded, full speed [MODELED]

| Config | Height | Power | SoC (95.0 C) | VRM (105.0 C) | PSU (90.0 C) | NVMe (70.0 C) | Hottest exhaust branch | Target | Over limit |
|---|---|---|---|---|---|---|---|---|---|
| P | 138.0 mm | 350 W | 72.09 C | 40.93 C | 42.41 C | 41.84 C | 32.76 C | 50.0 C | none |
| P | 138.0 mm | 420 W | 83.29 C | 44.65 C | 44.50 C | 41.84 C | 34.60 C | 55.0 C | none |
| P | 138.0 mm | 500 W | 96.10 C | 48.90 C | 46.89 C | 41.84 C | 36.71 C | 55.0 C | SOC |
| P | 145.0 mm | 350 W | 68.75 C | 41.13 C | 42.13 C | 41.82 C | 32.45 C | 50.0 C | none |
| P | 145.0 mm | 420 W | 79.17 C | 44.90 C | 44.19 C | 41.82 C | 34.22 C | 55.0 C | none |
| P | 145.0 mm | 500 W | 91.07 C | 49.20 C | 46.55 C | 41.82 C | 36.24 C | 55.0 C | none |
| P | 150.0 mm | 350 W | 66.84 C | 41.27 C | 41.95 C | 41.81 C | 32.26 C | 50.0 C | none |
| P | 150.0 mm | 420 W | 76.80 C | 45.07 C | 43.99 C | 41.81 C | 33.99 C | 55.0 C | none |
| P | 150.0 mm | 500 W | 88.18 C | 49.41 C | 46.32 C | 41.81 C | 35.96 C | 55.0 C | none |
| S | 138.0 mm | 350 W | 67.99 C | 41.34 C | 42.41 C | 41.83 C | 32.53 C | 50.0 C | none |
| S | 138.0 mm | 420 W | 78.22 C | 45.15 C | 44.52 C | 41.83 C | 34.32 C | 55.0 C | none |
| S | 138.0 mm | 500 W | 89.92 C | 49.50 C | 46.94 C | 41.83 C | 36.37 C | 55.0 C | none |
| S | 145.0 mm | 350 W | 67.15 C | 41.40 C | 42.17 C | 41.82 C | 32.44 C | 50.0 C | none |
| S | 145.0 mm | 420 W | 77.18 C | 45.22 C | 44.25 C | 41.82 C | 34.21 C | 55.0 C | none |
| S | 145.0 mm | 500 W | 88.64 C | 49.59 C | 46.63 C | 41.82 C | 36.23 C | 55.0 C | none |
| S | 150.0 mm | 350 W | 67.16 C | 41.40 C | 42.01 C | 41.82 C | 32.45 C | 50.0 C | none |
| S | 150.0 mm | 420 W | 77.19 C | 45.22 C | 44.08 C | 41.82 C | 34.21 C | 55.0 C | none |
| S | 150.0 mm | 500 W | 88.66 C | 49.60 C | 46.43 C | 41.82 C | 36.23 C | 55.0 C | none |
| U | 138.0 mm | 350 W | 66.74 C | 41.28 C | 42.32 C | 41.81 C | 32.25 C | 50.0 C | none |
| U | 138.0 mm | 420 W | 76.67 C | 45.08 C | 44.42 C | 41.81 C | 33.97 C | 55.0 C | none |
| U | 138.0 mm | 500 W | 88.03 C | 49.42 C | 46.81 C | 41.81 C | 35.94 C | 55.0 C | none |
| U | 145.0 mm | 350 W | 66.74 C | 41.28 C | 42.09 C | 41.81 C | 32.25 C | 50.0 C | none |
| U | 145.0 mm | 420 W | 76.67 C | 45.08 C | 44.16 C | 41.81 C | 33.97 C | 55.0 C | none |
| U | 145.0 mm | 500 W | 88.02 C | 49.42 C | 46.52 C | 41.81 C | 35.94 C | 55.0 C | none |
| U | 150.0 mm | 350 W | 66.75 C | 41.28 C | 41.94 C | 41.81 C | 32.25 C | 50.0 C | none |
| U | 150.0 mm | 420 W | 76.68 C | 45.08 C | 43.99 C | 41.81 C | 33.98 C | 55.0 C | none |
| U | 150.0 mm | 500 W | 88.04 C | 49.42 C | 46.32 C | 41.81 C | 35.94 C | 55.0 C | none |

SoC at 500 W without pads (config P, shrouded) [MODELED]: 138.0 mm: 101.43 C; 145.0 mm: 96.02 C; 150.0 mm: 92.92 C.

### 4. Noise ranking at the 1 m front seat, 350 W dusty, slowest speed that holds 50.0 C and all part limits
Same fan-law, directivity and 1/r rules as the locked study; cupola walls tilt up, so every facet normal is tilted by the wall angle; ear 300.0 mm above the top [ASSUMED]. Relative ranking, not a meter reading.

| Config | Height | Mode | Speed | Straight front intake, flat top | Straight, 45 deg rear louvers | Lined 90 deg bend, flat top | Lined bend + 45 deg rear louvers |
|---|---|---|---|---|---|---|---|
| P | 138.0 mm | none | 0.4266 | 11.83 dBA | 11.54 dBA | 9.17 dBA | 8.63 dBA |
| P | 145.0 mm | none | 0.3587 | 8.06 dBA | 7.77 dBA | 5.40 dBA | 4.86 dBA |
| P | 150.0 mm | none | 0.3228 | 5.77 dBA | 5.48 dBA | 3.11 dBA | 2.57 dBA |
| P | 138.0 mm | shrouded | 0.3948 | 10.35 dBA | 10.04 dBA | 7.85 dBA | 7.30 dBA |
| P | 145.0 mm | shrouded | 0.3324 | 6.61 dBA | 6.30 dBA | 4.11 dBA | 3.55 dBA |
| P | 150.0 mm | shrouded | 0.3000 | 4.38 dBA | 4.07 dBA | 1.88 dBA | 1.32 dBA |
| S | 138.0 mm | none | 0.3471 | 7.49 dBA | 7.14 dBA | 4.95 dBA | 4.30 dBA |
| S | 145.0 mm | none | 0.3312 | 6.47 dBA | 6.12 dBA | 3.92 dBA | 3.28 dBA |
| S | 150.0 mm | none | 0.3313 | 6.47 dBA | 6.12 dBA | 3.93 dBA | 3.28 dBA |
| S | 138.0 mm | shrouded | 0.3201 | 5.94 dBA | 5.57 dBA | 3.56 dBA | 2.89 dBA |
| S | 145.0 mm | shrouded | 0.3056 | 4.93 dBA | 4.56 dBA | 2.55 dBA | 1.88 dBA |
| S | 150.0 mm | shrouded | 0.3058 | 4.94 dBA | 4.57 dBA | 2.56 dBA | 1.89 dBA |
| R | 138.0 mm | shrouded | 0.4149 | 11.73 dBA | 11.45 dBA | 9.46 dBA | 8.97 dBA |
| R | 145.0 mm | shrouded | 0.3525 | 8.19 dBA | 7.90 dBA | 5.91 dBA | 5.42 dBA |
| R | 150.0 mm | shrouded | 0.3195 | 6.05 dBA | 5.77 dBA | 3.78 dBA | 3.28 dBA |
- Prior Hybrid taller at 155.76 mm, shrouded: 4.38 dBA straight, 1.90 dBA lined bend [MODELED, prior study]. All cupola rows sit at or near the 0.30 minimum stable speed, so the ranking is set by fan count, directivity and the lined bend.

### 5. Stability and underside fit (filter disk 140.0 mm, tray 100.0 x 110.0 mm, slab 20.0 mm)

| Height | Tip angle (uniform solid) | Inradius at 20.0 mm slab | Tray rear edge y | Filter center for max gap | Filter-to-tray gap (max) | Spare vs 45.0 mm | Gap with filter under the core (y = +10.0) | Filter offset from core center | Share of fin ring over filter |
|---|---|---|---|---|---|---|---|---|---|
| 138.0 mm | 70.0837 deg | 150.111 mm | -40.111 mm | 80.111 mm | 50.222 mm | +5.222 mm | -19.889 mm | 70.111 mm | 0.3819 |
| 145.0 mm | 69.1584 deg | 150.557 mm | -40.557 mm | 80.557 mm | 51.114 mm | +6.114 mm | -19.443 mm | 70.557 mm | 0.3787 |
| 150.0 mm | 68.5044 deg | 150.850 mm | -40.850 mm | 80.850 mm | 51.700 mm | +6.700 mm | -19.150 mm | 70.850 mm | 0.3766 |
- Tray rear edge reaches y = -40.111 mm; the fin ring front edge is y = -65.0 mm, so the tray runs under the front 24.889 mm of the ring footprint at 138.0 mm [DERIVED].

### 6. Recommendation values
- 138.0 mm: config P fin 47.74 mm, headroom 50.0 C 934.1 W / shrouded 1004.8 W, 55.0 C 1109.9 W / shrouded 1194.7 W; config S fin 57.74 mm, headroom 50.0 C shrouded 1033.5 W; rear 92 mm radial margin -18.347 mm (bulge 20.209 mm), rear 80 mm -13.315 mm; shelf margin +12.0 mm [MODELED/DERIVED].
- 145.0 mm: config P fin 54.74 mm, headroom 50.0 C 971.7 W / shrouded 1044.0 W, 55.0 C 1155.0 W / shrouded 1241.8 W; config S fin 60.00 mm, headroom 50.0 C shrouded 1045.6 W; rear 92 mm radial margin -16.423 mm (bulge 17.940 mm), rear 80 mm -11.594 mm; shelf margin +5.0 mm [MODELED/DERIVED].
- 150.0 mm: config P fin 59.74 mm, headroom 50.0 C 996.5 W / shrouded 1069.9 W, 55.0 C 1184.8 W / shrouded 1272.8 W; config S fin 60.00 mm, headroom 50.0 C shrouded 1045.0 W; rear 92 mm radial margin -15.136 mm (bulge 16.446 mm), rear 80 mm -10.443 mm; shelf margin +0.0 mm [MODELED/DERIVED].

### Leftovers to watch (near-misses with exact gaps)
- 92 mm rear fan on the 138.0 mm cupola: face is 18.347 mm short of the 15.0 mm air gap to the fin ring; needs a 20.209 mm outboard bulge or a lower ring.
- 80 mm rear fan on the 138.0 mm cupola: face is 13.315 mm short of the 15.0 mm air gap to the fin ring; needs a 14.667 mm outboard bulge or a lower ring.
- 138.0 mm cupola, locked stack rule: fin height 47.74 mm is 12.26 mm under the 60.0 mm design fin.
- 92 mm rear fan on the 145.0 mm cupola: face is 16.423 mm short of the 15.0 mm air gap to the fin ring; needs a 17.940 mm outboard bulge or a lower ring.
- 80 mm rear fan on the 145.0 mm cupola: face is 11.594 mm short of the 15.0 mm air gap to the fin ring; needs a 12.665 mm outboard bulge or a lower ring.
- 145.0 mm cupola, locked stack rule: fin height 54.74 mm is 5.26 mm under the 60.0 mm design fin.
- 92 mm rear fan on the 150.0 mm cupola: face is 15.136 mm short of the 15.0 mm air gap to the fin ring; needs a 16.446 mm outboard bulge or a lower ring.
- 80 mm rear fan on the 150.0 mm cupola: face is 10.443 mm short of the 15.0 mm air gap to the fin ring; needs a 11.346 mm outboard bulge or a lower ring.
- 150.0 mm cupola, locked stack rule: fin height 59.74 mm is 0.26 mm under the 60.0 mm design fin.
- Filter must sit 70.111 mm behind the core center to keep 50.222 mm of gap to the tray; centered under the core the tray overlaps it by 19.889 mm (138.0 mm cupola).
- SoC at 500 W, config P, 138.0 mm: 96.10 C, margin -1.10 K to the 95.0 C limit.
- SoC at 500 W, config P, 145.0 mm: 91.07 C, margin +3.93 K to the 95.0 C limit.
- SoC at 500 W, config S, 138.0 mm: 89.92 C, margin +5.08 K to the 95.0 C limit.
- Exact-geometry volume 7.9305 L vs the quoted 7.98 L (gap 0.0495 L); tip angle 70.0837 deg vs 69.4 deg (gap +0.6837 deg).
- 150.0 mm cupola: shelf margin 0.0 mm (zero).

### Prototype bench checks
- Print the cupola in the three heights; measure real wall tilt, rear fan seating, and fin ring clearance with calipers; measure a slim 140 x 15 mm fan P-Q curve and dBA at 30-100% PWM.
- Flow-box and thermocouple the SoC lid, VRM, PSU hotspot and NVMe at 350 W, 420 W, 500 W with 30% filter loading; sound meter at 1 m for straight vs lined front bend and flat vs 45 deg louver top.
- Duct test for the filter moved behind the core center: measure intake pressure loss with the tray fully inserted and detached.

Runtime 1.18 s
