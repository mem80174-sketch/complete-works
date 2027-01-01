# — warehouse-baseline capacity for #152 / #153

Written: | America/Los_Angeles

PRIVATE. For project only. NOT A FILING. Geometry / packing estimate only. Not a full-system measured ev. Adopted headlines are unchanged. No invented ev.

project, verbatim: 

## The warehouse

Representative mid-size US Class A distribution warehouse, chosen from common public figures: mid-size distribution product is typically 100,000–250,000 sq ft with 32–36 ft clear height. This run uses the midpoint floor and the modern 36 ft clear height.

- Plan: **500 ft × 300 ft = 150,000 sq ft** (152.400 m × 91.440 m = 13935.46 m²).
- Clear height: **36 ft** (10.9728 m).
- Gross volume: **152,911.0 m³**.
- Deducted 50 ft × 300 ft = **15,000 sq ft (10%)** for docks, office, and MEP.
- Perimeter fire/egress aisle: **10 ft** (3.048 m) on the remaining 450 ft × 300 ft rack floor.
- Roof / sprinkler / structure clearance: **3 ft** (0.9144 m), so usable clear is **33 ft** (10.0584 m).
- Usable rack floor: **11,185.53 m²**. Usable volume: **112,508.5 m³**.

## Standard rack unit vs hex cell

- Standard public unit: EIA/IEC **19-inch 42U cabinet**, external **0.600 m × 1.070 m × 2.000 m** (footprint 0.642 m²).
- Usable equipment box: 0.4826 m × 0.800 m × 1.8669 m = 0.7208 m³, at a typical 60% component fill = **0.4325 m³** of components per rack.
- Conventional allocated floor, with a 1.20 m aisle shared by two rows: **1.002 m²** per cabinet.
- Hex cell (#152): a regular hexagon with the **same floor area** as one standard rack (0.642 m²), so one cell = one rack-equivalent unit.
  - Flat-to-flat: **0.8610 m** (2.82 in).
  - Side: **0.4971 m**. Vertex-to-vertex: **0.9942 m**.
  - Cell height: **2.000 m** (one standard rack height).
- Honesty on packing: equal-area hex tiles and equal-area rectangles both fill the plane at 100%. The plan gain vs the public baseline is from **aisle overhead** and, much more, from **using the warehouse height** (#153). The public 15.47% hex-vs-square figure applies to equal circular footprints and is used only as a cylinder-packing volume ceiling, not as a tile-vs-tile bonus.

## Results

**11,163 units baseline → 87,110 units the design (geometry max), ~16,720 realistic after cooling/power/serviceability derate.**

| Case | Units (std-rack equivalent) | Component volume | vs baseline |
|---|---:|---:|---:|
| Baseline — conventional 1-high 42U cabinets + 1.20 m aisles | 11,163 | 4,827.6 m³ | 1.00× |
| The design, geometry max — tessellated hex cells, 5 levels, no aisles | 87,110 | 37,671.9 m³ | 7.80× |
| The design, realistic derate — hex plan, aisles kept, 2 serviceable levels | 16,720 | 7,230.8 m³ | 1.50× |

Baseline cabinets use **2.00 m of 10.97 m** clear height (18.2%). That unused height is real in a conventional data-hall layout, and it is the main reason the raw geometry max is large. It is not a hidden trick, and it is why the realistic derate (only two serviceable levels, aisles retained) is the figure to use for planning.

Volumetric check on the derate: 55% of the usable volume after reserving 25% of floor for corridors = 46,409.8 m³, or **107,314** equivalent typical racks (9.61×). That is the same order as the two-level aisle-kept count.

Equal-cylinder geometric ceiling on usable volume (packing fraction 0.906900): 102,033.9 m³, or 235,936 equivalent typical racks. This is a theoretical component-volume ceiling, not a serviceable unit count.

## What is still needs_sim

- A real cooling and power-delivery model for this warehouse (heat per m³, busway, liquid-loop or CRAH-equivalent capacity) is not in this geometry run. The derate is an explicit access/cooling allowance, not a measured thermal close.
- Mixed component sizes inside #153 stay needs_sim without a specified size mix.
- verbatim was not on file; this warehouse is the tangible baseline requested at.

Adopted headlines are unchanged (leftover 1.167, store-feed 1.198 / 1.258, energy 1.875 vs 2.8, CARD1 mid 4.888 vs 5.0, best 18.476 vs 21.238).

Nothing filed. Inventorship 100% the project.
