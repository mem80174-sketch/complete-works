# REAL FLOW LENGTHS PER BUILD, WITH OPTIONS PER TIER — pick 4 (the "set real flow lengths, try to have options")

Prepared Sat Nov 28, 2026 (Pacific time). Model values with the computed header; ASSUMED pump classes (C 2 kPa, M 10 kPa, P 50 kPa); nothing measured. C < M < P by pump class is kept.

## 1. Builds, their real size and L options

| Build | Block width W | Flow-length options L | Fin height options | Where the size comes from |
|---|---|---|---|---|
| B-CHIP (chip-module cold plate) | 0.063 m | 0.03, 0.05, 0.063, 0.09 m | 10, 20 mm | module cold plate; 63 x 63 mm is the CoolIT reference plate in the Supermicro / CoolIT white paper; the other L are ASSUMED options |
| B-TRAY (tray cold plate) | 0.19 m | 0.1, 0.19, 0.235 m | 15, 25 mm | tray cold plate; 235 x 190 x 30 mm is the envelope of the ToneCooling GB200 kit datasheet (a published example); heights limited by the 30 mm envelope |
| B-RACK (rack-width block) | 0.45 m | 0.2, 0.3, 0.45 m | 60, 100, 150 mm | rack-width fin block; the 19 in rack opening (EIA-310, about 450 mm) sets the largest L; the others are ASSUMED options |
| B-CAMPUS (campus heat-exchange block) | 1 m | 0.3, 0.6, 1 m | 100, 150, 300 mm | campus loop heat-exchange block; sizes ASSUMED (no named product found) |

Only the named sources are facts; every other size is an ASSUMED option and stays an option, so several L stay selectable per tier.

## 2. Heat per footprint by L, three tiers (water, Al, the build's smallest fin height, default shape, kW/m2 of footprint)

| Build | H mm | L m | Tier C | Tier M | Tier P | Best-shape name at M |
|---|---|---|---|---|---|---|
| B-CHIP | 10 | 0.03 | 867 | 1130 | 1174 | offset-strip plate |
| B-CHIP | 10 | 0.05 | 664 | 1169 | 1440 | louvered plate |
| B-CHIP | 10 | 0.063 | 609 | 1040 | 1454 | wavy plate |
| B-CHIP | 10 | 0.09 | 487 | 861 | 1399 | plate (stretched vertical rect duct) |
| B-TRAY | 15 | 0.1 | 449 | 783 | 1243 | plate (stretched vertical rect duct) |
| B-TRAY | 15 | 0.19 | 333 | 600 | 1023 | wavy plate |
| B-TRAY | 15 | 0.235 | 288 | 511 | 897 | plate (stretched vertical rect duct) |
| B-RACK | 100 | 0.2 | 662 | 1107 | 1560 | wavy plate |
| B-RACK | 100 | 0.3 | 507 | 898 | 1463 | plate (stretched vertical rect duct) |
| B-RACK | 100 | 0.45 | 422 | 728 | 1217 | wavy plate |
| B-CAMPUS | 150 | 0.3 | 544 | 927 | 1415 | plate (stretched vertical rect duct) |
| B-CAMPUS | 150 | 0.6 | 378 | 668 | 1123 | plate (stretched vertical rect duct) |
| B-CAMPUS | 150 | 1 | 287 | 492 | 851 | plate (stretched vertical rect duct) |

![L](flowlen/chart-q-vs-L.png)

Heat per footprint falls as L grows (the liquid warms and the header share grows). Ratio of longest to shortest L at tier M: {'B-CHIP': 0.64, 'B-TRAY': 0.64, 'B-RACK': 0.64, 'B-CAMPUS': 0.5}.

## 3. All 576 option cells

Every cell (build x tier x L x fin height x fluid x material: best shape and the named default shape, header width, arrangement) is in `FLOW-LENGTH-BUILDS-.csv`. Each tier has 192 cells, so every tier keeps many selectable options.

## 4. Where lower tiers already equal or beat today's named products

Metric: **conductance per footprint G = q / 20 K, W/m2K**. Product G = 1 / (R x plate area) from its published figure. Model = ideal base-to-liquid with the computed header (no spreader, no interface, no fouling, no pipe loss), so **only the direction is trusted**. Ratio = model G / product G.

| Product (published figure) | Tier C (2 kPa) | Tier M (10 kPa) | Tier P (50 kPa) | Product G W/m2K | Source read |
|---|---|---|---|---|---|
| CoolIT reference cold plate (Cu, 100 fins / in = 0.26 mm pitch) | 7.21 | 12.29 | 19.43 | 5477 | Supermicro / CoolIT white paper, Table 1.2 (0.046 C/W at 1 L/min, 0.88 psi, 63 x 63 mm) |
| Lytron CP25 Ascent flat-tube cold plate (all Cu, 3 mm thick) | 0.71 | 1.33 | 2.32 | 30303 | Lytron CP20 / CP25 datasheet (0.05 C-in2/W = 0.33 C-cm2/W at 1 gpm); plate size and dP not read, L 0.05 m and fin height 1.5 to 3 mm ASSUMED |
| Lytron CP20 flat-tube cold plate (Al, 3.3 mm thick) | 1.65 | 2.95 | 4.98 | 11905 | Lytron CP20 / CP25 datasheet (0.13 C-in2/W = 0.84 C-cm2/W at 1 gpm); L 0.05 m and fin height 1.5 to 3 mm ASSUMED |
| Lytron CP12G01 tubed cold plate (Al plate, Cu tube, 6 x 5 in) | 6.77 | 12.22 | 20.62 | 2583 | Lytron CP12G01 listing (0.02 C/W at 0.5 gpm, 1.0 psi; 6 in x 5 in plate) |
| Tuckerman and Pease 1981 silicon microchannel sink (research benchmark) | 0.35 | 0.52 | 0.75 | 111268 | IEEE EDL-2 (1981): 790 W/cm2 at 71 K rise, 214 kPa, 1 x 1 cm, 50 um channels 302 um deep |

![comm](flowlen/chart-commercial.png)

**Reading it honestly.** Tier C (2 kPa, the lowest) already **exceeds** the CoolIT reference plate (7.2x), the Lytron CP20 (1.65x) and the tubed CP12G01 (6.8x) on this metric. Tier C is **below** the Lytron CP25 (0.71x); tiers M and P pass it (1.33x and 2.32x). All three tiers sit **below** the Tuckerman and Pease 1981 research sink (0.35 / 0.52 / 0.75) because that sink used a 214 kPa head. At 214 kPa the model gives 1.003 of it, which may be coincidence. The size of any gap is **not** trusted: product values include spreaders, interfaces and real flow paths. **Bench test B13** measures a named product and our block on equal terms before any such claim is made to a buyer. No figure here is invented; ASSUMED matched sizes are stated in the source column.

## 5. Limits

Sizes marked ASSUMED are options; the ToneCooling GB200 kit (235 x 190 x 30 mm, 2.5 L/min, 35 kPa) is only the envelope for the tray build; the campus sizes have no named product. Pump classes and header K are ASSUMED. Water results shown; dielectric and oil are in the CSV.
