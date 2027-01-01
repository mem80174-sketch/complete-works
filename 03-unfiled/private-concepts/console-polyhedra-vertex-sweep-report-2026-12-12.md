# Console 3D Polyhedra & Vertex Push/Pull Geometry Sweep (owner notes)
Date: 2026-12-12. Owner: the project (the shapes and ideas: the six geometry sheets, push/pull of vertices, center-raised vs sides-raised vs wavy, rear amphitheater, notched/recessed pockets, pop-out vent cartridges, slide-out charger tray, front face kept solid). Ordinary commercial (C-tier) hardware only. No claim text. First-pass voxel screens (6.0 mm voxels), not CFD, not prototype data. Tags: [PUBLISHED], [MODELED], [DERIVED], [ASSUMED].
Files: console_polyhedra_vertex_sweep.py (script, runs in 5.42 s), console_polyhedra_vertex_sweep_output.txt (full tables).

## Setup
- Every shape is scaled to the same 7.98 L [DERIVED] (baseline hex 320 mm across corners x 120 mm) and must fit the 150.0 mm shelf [ASSUMED]. Shapes taller than 150.0 mm are squashed in height and widened to keep the volume. Voxel volumes land at 7.14-8.21 L [MODELED], so packaging numbers carry about +/-8% volume noise.
- Front (player side) faces stay solid. Vents only go on flat patches that face sides, rear or up and fit a standard 90 x 60 mm pop-out cartridge [ASSUMED] (1 to 4 per patch). The underside is reserved for the dust filter (140 mm) and the slide-out charger tray (100 x 110 mm).
- Thermal: single 200 mm fan, 20 Pa dense radiator [ASSUMED], 30% clogging [ASSUMED], louver K 2.5, Cd 0.60 [ASSUMED], buoyancy chimney from vent height, riblets 4-8% [PUBLISHED] applied to the 2.740% wall-friction share [MODELED prior run]. Calibrated so the hex prism baseline reads 47.59 C at 350 W, the same as the prior run (12.995 L/s [DERIVED]).
- Noise: fan speed is set to hold 50.0 C exhaust at 350 W. dBA at 1 m comes from the vent directions toward a front seated player, with a 10 dB drop [ASSUMED] for any vent the shell itself hides from the player. Wavy and notched shapes get a 1.0 dB [ASSUMED] credit for breaking up fan tone. Read dBA as a ranking, not a meter reading.
- Score weights: thermal 30, acoustic 20, packaging 20, cartridge fit 15, tooling/repair 15. Scores are relative within this sweep.

## Stage 1: base polyhedra ranked [MODELED]
| Rank | Shape | Score | H x W x D mm | Native H mm | Cartridges | W at 50 C | Exhaust 350 W / 420 W | dBA 1 m | Usable vol | 200 mm fan margin | Tray + filter | Panels / face sizes | Tip angle |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Cube (control, squashed to a 234 mm box) | 90.1 | 150 x 234 x 234 | 200.1 | 13 | 397.72 | 47.00 / 51.40 C | 32.82 | 1.000 | +10.3 mm | no fit | 5 / 2 | 57.3 deg |
| 2 | Hex cupola / truncated hex pyramid | 89.3 | 138 x 360 x 312 | 133.5 | 13 | 397.63 | 47.01 / 51.41 C | 33.68 | 0.978 | +38.0 mm | fits, +45 mm spare | 7 / 4 | 69.4 deg |
| 3 | Cuboid (control) | 82.8 | 114 x 282 x 222 | 115.4 | 11 | 393.87 | 47.22 / 51.66 C | 33.28 | 1.000 | +5.1 mm | no fit | 5 / 3 | 62.8 deg |
| 4 | Hex prism (baseline) | 75.8 | 120 x 318 x 276 | 116.7 | 9 | 387.61 | 47.57 / 52.09 C | 34.19 | 0.992 | +30.4 mm | fits, +25 mm | 8 / 5 | 66.0 deg |
| 5 | Elongated hex prism | 70.7 | 102 x 390 x 240 | 106.1 | 8 | 382.76 | 47.86 / 52.43 C | 34.06 | 0.992 | +13.6 mm | no fit | 9 / 3 | 66.9 deg |
| 6 | Double tetrahedron / notched (flat base) | 66.8 | 150 x 306 x 306 | 205.8 | 12 | 396.05 | 47.09 / 51.51 C | 33.44 | 0.740 | +2.3 mm | no fit | 9 / 2 | 44.9 deg |
| 7 | Octahedron (on a face) | 63.4 | 150 x 300 x 342 | 206.6 | 9 | 387.78 | 47.56 / 52.08 C | 35.83 | 0.944 | +15.2 mm | no fit | 8 / 3 | 49.0 deg |
| 8 | Truncated octahedron (tetradecahedron) | 63.1 | 150 x 330 x 330 | 250.7 | 9 | 387.78 | 47.56 / 52.08 C | 35.31 | 0.950 | +48.8 mm | no fit | 9 / 3 | 38.7 deg |
| 9 | Dodecahedron (on a face) | 58.3 | 150 x 324 x 336 | 226.8 | 8 | 382.94 | 47.85 / 52.42 C | 35.89 | 0.939 | +36.0 mm | no fit | 11 / 3 | 49.1 deg |
| 10 | Tetrahemihexahedron-style recessed pocket shell | 52.0 | 150 x 330 x 330 | 228.6 | 8 | 382.91 | 47.85 / 52.42 C | 34.55 | 0.911 | +41.5 mm | no fit | 12 / 4 | 34.1 deg |
| 11 | Icosahedron (on a face) | 14.8 | 150 x 354 x 330 | 234.3 | 4 | 329.13 | 51.58 / 56.90 C | 39.07 | 0.955 | +37.6 mm | no fit | 20 / 3 | 38.5 deg |

What it says:
- The **hex cupola (sloped upper walls on a hex base)** is the best real design shape: it ties the cube on airflow (397.63 W vs 397.72 W at 50 C), keeps a flat front, holds the 200 mm fan with 38.0 mm to spare, is the only top-tier shape where the filter and slide-out tray sit side by side under the base (45 mm spare), and is the steadiest on the desk (69.4 deg tip angle). Its sloped side walls tilt vents up and back, so 0.4011 of the vent area is hidden from the player by the shell itself.
- The cube only wins as a plain box after being squashed to 150 mm. It has the least room underneath (tray and filter cannot sit side by side) and the 200 mm fan has only 10.3 mm of margin. It stays as the control.
- Every Platonic solid is too tall for the shelf at the same volume (octahedron 206.6 mm, dodecahedron 226.8 mm, icosahedron 234.3 mm, truncated octahedron 250.7 mm native height). Squashed to fit, their faces stop being identical and the flat base shrinks, so the tray does not fit and the tip angles drop to 38.5-49.1 deg.
- The icosahedron is the worst: its triangles are too small for many cartridges (4), the fan has to run at 1.0638x full speed to hold 50 C, so it cannot (51.58 C at 350 W, 56.90 C at 420 W).
- The double tetrahedron shields vents well (0.4187 hidden) but wastes space in its notches (0.740 usable volume), and the fan barely fits (+2.3 mm).
- The recessed pocket shell does give shielded Venturi-style pockets, but at this volume the pockets eat cartridge space (8 cartridges, 216 cm2 open) and it is the tippiest real shape (34.1 deg).
- Thermal spread is small across the good shapes (47.00-47.86 C at 350 W). Once the shell has enough flat rear/side/top area for about 9 or more cartridges, the radiator and fan set the temperature, not the shell. The buoyancy chimney adds only 0.0692-0.1438 Pa [MODELED] (under 1% of fan head), and riblets 0.1644% of core and system loss [DERIVED: 6% x 2.740%], matching the prior run.

## Stage 2: vertex push/pull morphs [MODELED]
Applied to the hex prism baseline and the top two non-control shapes (hex cupola, elongated hex prism), at push/pull amounts of 0.15 and 0.30 of height.

| Morph family | Avg score | Avg W at 50 C | Avg dBA | Avg usable | Best single result |
|---|---|---|---|---|---|
| Wavy / undulating rim | 80.79 | 385.89 | 32.96 | 0.9830 | Hex cupola wavy 0.15: 89.1 |
| Center-raised | 78.77 | 388.56 | 33.60 | 0.9860 | Hex cupola center-raised 0.15: 88.2 |
| Rear-amphitheater | 76.59 | 390.07 | 33.83 | 0.9834 | Hex cupola rear-amphitheater 0.15: 87.8 |
| Sides-raised (bowl) | 76.00 | 389.60 | 33.45 | 0.9719 | Hex cupola sides-raised 0.15: 87.6 |
| Notched / pinched valleys | 68.80 | 374.05 | 34.49 | 0.9889 | Hex prism notched 0.15: 79.1 |

What it says:
- **Winner by score: wavy rim** (alternating raised and lowered rim vertices). It is the quietest family (32.96 dBA average) and the best on the hex prism (80.6 vs 77.7 baseline). Important: most of that noise edge is the 1.0 dB [ASSUMED] tone-scatter credit. On geometry alone, wavy hex prism 0.15 moves 34.19 to 34.00 dBA class, so the wavy win has to be proven on a sound meter.
- **Best on geometry alone: rear-amphitheater and center-raised on the hex prism.** Rear-amphitheater 0.15 adds 2 cartridges (9 to 11) and 6.30 W at 50 C (387.61 to 393.91 W), exhaust 47.57 to 47.21 C. Center-raised 0.30 adds 1 cartridge, 3.57 W, and drops noise 0.55 dB (34.19 to 33.64) with no assumed credit, but uses the full 150 mm.
- **The plain hex cupola still beats every morph of itself (90.3).** Its sloped walls already do what the push/pull does (tilt vents up and back). Every morph adds panels (7 to 8-11) and face sizes, which costs tooling. Small push/pull (0.15) beats large (0.30) in every family on the cupola.
- **Sides-raised (bowl center)** loses usable volume (down to 0.966) and makes a pocket that collects dust over the top vents. Lowest pick for a top-exhaust box.
- **Notched valleys** cut into the flat walls that hold cartridges, so they lose vent area (elongated hex: 8 to 5 cartridges, 49.87 C at 350 W). Notches help only where they hold a cartridge on a rear-facing notch wall, not as cuts through cartridge faces.

## Combined pick for the next design loop
- Shell: hex cupola base (flat solid front face, sloped upper side and rear walls, flat top) at about 138 x 360 x 312 mm.
- Push/pull: small (0.15) rear-amphitheater lift for the rear treads, or a small wavy rim on the top edge if the sound meter confirms the tone gain. Avoid sides-raised bowls and notches through cartridge faces.
- Keep vent cartridges on one or two face sizes; the cupola needs 4 face sizes at 13 cartridges, the hex prism 5 at 9.

## Leftovers to watch (exact gaps)
- Hex cupola center-raised 0.15: native height 155.65 mm, 5.65 mm over the 150.0 mm shelf (squashed to fit).
- Hex cupola wavy 0.30: native height 150.05 mm, 0.05 mm over the shelf.
- Double tetrahedron: 200 mm fan shroud margin +2.33 mm (fan model radius 105.0 mm).
- Elongated hex notched 0.15 and 0.30: exhaust 49.8741 C at 350 W, 0.1259 K under the 50.0 C target.
- Elongated hex wavy 0.15 / 0.30 and notched 0.15: tray and filter fit side by side with 0.0 mm spare.
- Icosahedron: 51.58 C at 350 W, 1.58 K over target (fan would need 1.0638x full speed).
- Wavy rim noise edge rests on the 1.0 dB [ASSUMED] tone credit; geometry-only gain is about 0.19 dB on the hex prism.
- Prior leftovers still open: tall-core shell 5.76 mm over the shelf, charger tray vs filter overlap in the old layout (here the cupola base gives +45 mm spare), ring controller margin.

## Prototype bench checks
- 3D-print 1:2 scale shells of hex cupola, hex prism, cupola + rear-amphitheater 0.15, cupola + wavy 0.15; smoke test and anemometer at each vent cartridge.
- Sound meter at 1 m, seated ear height: flat rim vs wavy rim vs rear-amphitheater, with the same fan speed. Check blade-pass tone peaks, not just total dBA.
- Real cartridge fit on each face size; count molds needed.
- Underside: filter 140 mm plus 100 x 110 mm tray side by side in the cupola base, 10,000 slide cycles.
- Tip test on wood and glass for each shell with cables pulled.
- Measure real radiator pressure drop and fan curve; confirm that the shell shape changes temperature by under 1 K, as modeled.
