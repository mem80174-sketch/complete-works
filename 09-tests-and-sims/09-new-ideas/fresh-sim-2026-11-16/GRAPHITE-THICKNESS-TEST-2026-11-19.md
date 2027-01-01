# GRAPHITE SIDE-WRAP THICKNESS TEST, 19 Nov 2026

PRIVATE. For the project only (mode 600). Asked for in (19 Nov 2026): . Check only: **no baseline or results file was changed.** All numbers are model results (A): worst / middle / best cases, not lab data.

## 1. Plain answer

- **Thicker beats 25 um, but only up to about 50-70 um.** A 50 um sheet moves about 12% more heat out of a tower than 25 um (middle case; worst +7%, best +16%), and the hottest memory layer runs about 4.7 C cooler at the same power.
- **Gains flatten at 50-70 um.** 70-75 um adds only about 1 more point over 50 um. **100 um is worse than 70-75 um**, because the published in-plane conductivity of graphite sheet falls as it gets thicker (1,600 W/mK at 25 um, 1,300 at 50 um, 1,000 at 70 um, 700 at 100 um), so a 100 um sheet carries the same heat sideways as a 70 um one and adds more resistance going in.
- **Best single sheet per place:** tower side wrap 50 um (70 um if a little more matters and room allows); top spreader foil under the lid 25-50 um (thicker than 50 um is worse there); outside covers and foils 25 um (lightest) or 100 um (most spreading for its weight); 50 and 75 um are never best for covers.
- **Stacked thin sheets beat one thick sheet** when they are bonded well: 3 x 25 um (85 um total) gives about +14% middle (+28% best, +8% worst). This is a common public method (COMMON).
- **Size and spacing:** every thickness tested fits. On the two 12.8 mm sides of the HBM4-class footprint there is about 0.9 mm of spare room per side around the 11 x 11 mm column, so a wrap up to 0.9 mm thick changes no pitch at all there. Wrapping all four sides adds 2 x (sheet + bond) to the 11 mm direction: +60 um at 25 um, +110 um at 50 um, +150 um at 70 um, +210 um at 100 um. Weight is 4-13 mg per tower and cost about 5 cents per tower at retail sheet prices, so neither limits anything.
- **Correction:** the earlier media pass (18 Nov) said a 50-100 um wrap adds about 31% tower heat. That assumed conductivity stays the same at every thickness. With the datasheet values it is about +12% (middle). The 25 um baseline is unchanged.

## 2. Published sheet properties used (cited)

Panasonic PGS graphite sheet datasheet (a-b plane conductivity, density, thickness tolerance): 10 um 1,950 W/mK, 2.13 g/cm3; 17 um 1,850, 2.10 (+/-5 um); 25 um 1,600, 1.90 (+/-10 um); 40 um 1,350, 1.80; 50 um 1,300, 1.70; 70 um 1,000, 1.21 (+/-15 um); 100 um 700, 0.85 (+/-30 um). Heat resistance 400 C; bend test R5 mm 180 degrees 10,000 cycles. Sources: Panasonic PGS datasheets, api.pim.na.industrial.panasonic.com/file_stream/main/fileversion/910 and industrial.panasonic.com/cdbs/www-data/pdf/AYA0000/AYA0000C27.pdf (opened 19 Nov 2026). Through-thickness conductivity 10-20 W/mK (as cited in the saved prism_materials.py notes; used 10 / 15 / 20 for worst / middle / best). Price: 115 x 180 mm 25 um sheet about $10.63 each at qty 1 (distributor listings, 19 Nov 2026); thicker sizes assumed the same per area (A). 35 and 75 um are not catalog sizes; their values are interpolated (40 and 70 um are the nearest real sizes).

## 3. Model

Side conductance per tower = contact (88 mm2 of tower side, contact 20 / 10 / 5 mm2K/W worst / middle / best, plus half the sheet thickness through-plane) in series with the sheet's sideways path (conductivity x thickness x 44 mm perimeter / effective path). The path is calibrated so the saved 25 um sheet gives the saved 2.0 W/K in the middle case. Worst also takes 10% off the in-plane conductivity (datasheet spread). Stacked sheets: each extra layer is reached through a 5 um bond (0.15 / 0.20 / 0.50 W/mK). The side conductance then goes into the saved tower model (ceiling_v4 tower ladder, cooling classes C1 today, C2 near, C3 future; square and 4:1 rectangle columns). Temperature = hottest memory layer at the saved 25 um power with a 40 C inlet. Script: work-improve-2026-11-19/graphite_test.py; data ck/graphite.json.

## 4. Tower side wrap (K14; the same per tower in the laptop/workstation package, CPU package level 3)

| Sheet (um) | side W/K worst / mid / best | Tower W, C1 today (worst / mid / best) | vs 25 um (mid) | C2 near (mid) | C3 future (mid) | 4:1 rect C1 (mid) | Hottest layer at same power, C1 (mid) | Added width, 4 sides | Mass per tower |
|---|---|---|---|---|---|---|---|---|---|
| 25 (the saved) | 1.51 / 2.00 / 2.27 | 256.4 / 277.6 / 289.3 | +0.0% | 425.3 (+0.0%) | 657.6 (+0.0%) | 299.4 | 85.0 C | +60 um | 4.18 mg |
| 35 (not a catalog size) | 1.72 / 2.34 / 2.72 | 265.4 / 292.4 / 309.1 | +5.3% | 439.5 (+3.3%) | 671.7 (+2.1%) | 317.9 | 82.7 C | +80 um | 5.65 mg |
| 40 (catalog) | 1.78 / 2.45 / 2.88 | 268.2 / 297.3 / 316.0 | +7.1% | 444.1 (+4.4%) | 676.3 (+2.8%) | 324.0 | 82.0 C | +90 um | 6.34 mg |
| 50 (catalog) | 1.95 / 2.74 / 3.30 | 275.3 / 310.0 / 334.4 | +11.7% | 456.3 (+7.3%) | 688.5 (+4.7%) | 340.0 | 80.3 C | +110 um | 7.48 mg |
| 70 (catalog) | 1.98 / 2.81 / 3.42 | 276.5 / 313.1 / 339.7 | +12.8% | 459.2 (+8.0%) | 691.4 (+5.1%) | 343.8 | 79.9 C | +150 um | 7.45 mg |
| 75 (not a catalog size) | 1.98 / 2.83 / 3.45 | 276.7 / 313.7 / 341.0 | +13.0% | 459.8 (+8.1%) | 692.0 (+5.2%) | 344.6 | 79.8 C | +160 um | 7.59 mg |
| 100 (catalog) | 1.91 / 2.73 / 3.33 | 273.7 / 309.3 / 335.5 | +11.4% | 455.6 (+7.1%) | 687.8 (+4.6%) | 339.0 | 80.4 C | +210 um | 7.48 mg |
| 2 x 25 stacked (55 total) | 1.93 / 2.73 / 3.58 | 274.3 / 309.7 / 346.4 | +11.6% | 456.0 (+7.2%) | 688.2 (+4.7%) | 339.5 | 80.3 C | +120 um | 8.36 mg |
| 3 x 25 stacked (85 total) | 2.00 / 2.89 / 4.10 | 277.4 / 316.4 / 369.5 | +14.0% | 462.4 (+8.7%) | 694.6 (+5.6%) | 348.0 | 79.5 C | +180 um | 12.54 mg |
| 4 x 17 stacked (83 total) | 1.85 / 2.64 / 3.85 | 271.0 / 305.5 / 358.2 | +10.1% | 452.0 (+6.3%) | 684.2 (+4.0%) | 334.3 | 80.9 C | +176 um | 12.57 mg |
| 5 x 10 stacked (70 total) | 1.54 / 2.12 / 3.10 | 257.4 / 283.0 / 325.7 | +1.9% | 430.5 (+1.2%) | 662.8 (+0.8%) | 306.2 | 84.1 C | +150 um | 9.37 mg |

No side wrap at all (C1 / C2 / C3, middle): 190.4 / 342.0 / 574.8 W, so the saved 25 um wrap is already worth +46% in C1.

Reading: as the other cooling gets better (C2, C3), the wrap matters less (+7% and +5% at 50 um). Thickness tolerance matters: a 25 um sheet is +/-10 um and a 100 um sheet +/-30 um, which widens the contact spread; 50 um sits in the middle.

**Common side-wall options (now allowed, labelled COMMON; same model, extrapolated beyond the calibrated 2 W/K, so low confidence):**

| Option | side W/K worst / mid / best | Tower W C1 (worst / mid / best) | C2 mid | C3 mid | Thickness and fit |
|---|---|---|---|---|---|
| vapor-chamber side wall ~300 um | 3.96 / 7.21 / 12.22 | 363.3 / 505.4 / 724.8 | 643.6 | 875.3 | about 0.3 mm (A, ultra-thin vapor chamber class); fits inside the 0.9 mm margin on the two 12.8 mm sides; +0.6 mm per axis if on all 4 sides; not a stock part at tower scale |
| Cu 25 + graphite 25 laminate (55 um) | 1.8 / 2.41 / 2.79 | 268.9 / 295.3 / 312.0 | 442.3 | 674.5 | 55 um; fits like a 50 um sheet |

The vapor-chamber wall is the biggest model gain found anywhere in the wrap (+82% C1 middle) but it is contact-limited, extrapolated, and no maker sells one shaped for a 2 mm-tall memory tower: it needs a maker check before it can be a flagship number. Copper plus graphite laminate is about the same as a 40 um graphite sheet.

## 5. Other places a graphite sheet appears

| Place | Where in the files | Best thickness | Why | Fit / weight |
|---|---|---|---|---|
| Top spreader foil under the lid (U3) | diamond race U3 | 25-50 um | spreading resistance (Song model, 40 mm foil, 20 mm source): 25 um 0.1220, 35 um 0.1217, 50 um 0.1214, 75 um 0.1250, 100 um 0.1303 K/W (middle); worst case 25 um best; thicker than 50 um adds through-plane resistance | inside the lid stack; thickness adds directly to the top-path height |
| Covers, insulation foils (K25, outside tower and enclosure; rack and orbital enclosures) | space pass K25 | 25 um, or 100 um where spreading matters | sideways conductance per square: 25 um 0.040 W/K, 50 um 0.065, 70 um 0.070, 100 um 0.070; areal mass 48 / 85 / 85 / 85 g/m2. 100 um spreads 1.75x more than 25 um for 1.8x the mass; 50 and 75 um weigh the same as 100 um and spread less | mass matters most for Sunreach (PPA-5): use 25 um there |
| Package around the GPU (K18, 8/12/16 sites) | placement pass | same as tower | per-tower result; pitch only changes if all 4 sides are wrapped | +110 um per tower width at 50 um on 4 sides; 0 if 2 sides |
| CPU + core, GPU and rack boards, PPA-1..6, materials M1-M7 | src/ and PPA files | not applicable | no graphite sheet is used there (graphite appears only as battery anode supply in Swiftforge and Wellspring notes) | - |
| New media TS-M01 (aligned graphite flakes in paraffin) | new media screen | flakes, not a sheet | flake size, not sheet thickness, sets it | - |

## 6. Best per place (labels)

- Tower side wrap: **50 um single sheet** (COMMON material in the wrap design; the saved 25 um stays until selection open on the card). Top end: 70 um or 3 x 25 stacked. Not 100 um.
- Top spreader foil: 25-50 um (no change needed).
- Covers / foils: 25 um (orbital, mass first) or 100 um (ground racks, spreading first).
- The thickness is the choice: card W1 in CARDS-ROUND-IMPROVE-1-2026-11-19.md.
