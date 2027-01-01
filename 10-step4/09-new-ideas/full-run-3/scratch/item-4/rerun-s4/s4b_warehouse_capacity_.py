#!/usr/bin/env python3
""" warehouse-baseline capacity estimate for #152 / #153.

Public mid-size distribution warehouse as the concrete building.
Textbook geometry and stated public rack figures only. Nothing online.
No invented ev. No headline movement. Geometry estimate, derated for
cooling / power / serviceability.
"""
from __future__ import annotations

import json, math, os
from datetime import datetime, timezone, timedelta
from pathlib import Path

HERE = Path("/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20")
OUT_JSON = HERE / "STEP4-WAREHOUSE-CAPACITY-.json"
OUT_MD = HERE / "STEP4-WAREHOUSE-CAPACITY-.md"

FT = 0.3048  # exact international foot
FT2 = FT * FT
PI = math.pi
SQRT3 = math.sqrt(3.0)


def main:
    # --- Building: representative mid-size US Class A distribution warehouse ---
    # Public typ. mid-size product is often 100,000–250,000 sf with 32–36 ft clear.
    # This run picks the midpoint floor and the common 36 ft modern clear height.
    length_ft, width_ft, clear_ft = 500.0, 300.0, 36.0
    floor_sf = length_ft * width_ft  # 150,000
    length_m, width_m, clear_m = length_ft * FT, width_ft * FT, clear_ft * FT
    floor_m2 = floor_sf * FT2
    gross_vol_m3 = floor_m2 * clear_m

    # Dock / office / MEP block: 50 ft x 300 ft = 15,000 sf (10% of floor)
    dock_ft = 50.0
    dock_sf = dock_ft * width_ft
    rack_length_ft = length_ft - dock_ft  # 450
    rack_width_ft = width_ft  # 300
    rack_length_m = rack_length_ft * FT
    rack_width_m = rack_width_ft * FT
    rack_floor_m2 = rack_length_m * rack_width_m

    # Perimeter fire / egress aisle: 10 ft (3.048 m) on the rack floor rectangle
    fire_ft = 10.0
    fire_m = fire_ft * FT
    usable_L = rack_length_m - 2 * fire_m
    usable_W = rack_width_m - 2 * fire_m
    usable_m2 = usable_L * usable_W

    # Roof / sprinkler / structure clearance: 3 ft (public-order warehouse clearance)
    roof_clear_ft = 3.0
    roof_clear_m = roof_clear_ft * FT
    usable_clear_m = clear_m - roof_clear_m
    usable_vol_m3 = usable_m2 * usable_clear_m

    # --- Standard public rack unit (same 42U 19-inch cabinet as the earlier #153 sim) ---
    std_w, std_d, std_h = 0.600, 1.070, 2.000
    std_foot_m2 = std_w * std_d
    rail_w = 0.4826
    u_h = 42 * 0.04445
    usable_depth = 0.800
    usable_box_m3 = rail_w * usable_depth * u_h
    fill_typical = 0.60
    comp_per_std = usable_box_m3 * fill_typical  # component m^3 in one typical public rack

    # Conventional aisle: 1.20 m aisle shared by two rows
    aisle_m = 1.20
    alloc_d = std_d + aisle_m / 2.0
    alloc_m2 = std_w * alloc_d  # 0.600 * 1.670 = 1.002

    # Baseline: conventional single-height 42U cabinets on the usable floor.
    # Honest: this uses 2.00 m of 10.97 m clear height; leftover height is unused
    # in a standard data-hall cabinet layout (not a multi-tier hall, not pallet rack).
    n_base = math.floor(usable_m2 / alloc_m2)
    v_base = n_base * comp_per_std
    height_used_frac = std_h / clear_m

    # --- Hex cell equal in floor area to one standard rack footprint ---
    # Regular hexagon area = (sqrt(3)/2) * F^2  where F is flat-to-flat
    # so F = sqrt(2*A/sqrt(3))
    A = std_foot_m2
    F = math.sqrt(2.0 * A / SQRT3)           # flat-to-flat, m
    side = F / SQRT3                         # side length, m
    vertex = 2.0 * side                      # vertex-to-vertex, m
    # Neighbor center-to-center = F
    # Rows with flats horizontal: horizontal pitch = vertex = 2s; row pitch = (3/2)s = F*sqrt(3)/2
    hex_horiz = vertex
    hex_row = F * SQRT3 / 2.0

    # #152 geometry max, plan only, 1-high, tessellated hex cells, no aisles
    n_152_max_1high = math.floor(usable_m2 / A)

    # #152 realistic, 1-high: keep a 1.20 m aisle every two hex rows
    # Row centers are hex_row apart; two rows + aisle:
    # allocated depth per unit = hex_row + aisle/2, allocated width = hex_horiz? 
    # Two-row block depth = 2*hex_row + aisle; units in the block per width = 2 rows.
    # Mean allocated area per unit = hex_horiz * (hex_row + aisle/2)
    alloc_hex_m2 = hex_horiz * (hex_row + aisle_m / 2.0)
    n_152_real_1high = math.floor(usable_m2 / alloc_hex_m2)

    # Vertical levels if stacking standard-height cells under usable clear
    # Geometry max levels: floor(usable_clear / 2.00). Serviceability of many
    # stacked IT levels is addressed in the derate, not hidden.
    n_levels_max = math.floor(usable_clear_m / std_h)

    # #152+#153 geometry max: tessellated hex cells in plan, stacked to n_levels_max,
    # with no service aisles (raw geometric ceiling in this building envelope).
    n_his_geom_max = n_152_max_1high * n_levels_max
    v_his_geom_max = n_his_geom_max * comp_per_std

    # Alternate geometry ceiling: pack the usable volume at hex equal-cylinder
    # packing fraction pi/(2*sqrt(3)), counted as equivalent typical racks.
    hex_pack_frac = PI / (2.0 * SQRT3)
    v_cyl_ceiling = usable_vol_m3 * hex_pack_frac
    n_cyl_ceiling = math.floor(v_cyl_ceiling / comp_per_std)

    # Use the stricter (lower) of prism-stack units*fill and cylinder packing of volume
    # as the stated geometry max unit count? Actually prism stack of equal-area cells
    # already fills plan 100% and height in 2m steps, so component volume is
    # n * comp_per_std, which is (usable_area/A)*(levels)*0.60*usable_box.
    # That's not the same as packing 90.7% of volume with components, because
    # each "unit" already only has 60% component fill of its usable box, and the
    # usable box is smaller than the cell. Be transparent:
    # Geometry max UNITS = prism tessellation * max levels (one unit = one std rack equivalent).
    # Geometry max COMPONENT VOLUME could also be reported as hex_pack_frac * usable_vol
    # (absolute component m^3 ceiling for equal cylinders).
    # I'll report both, and use prism-stack units as the "Y units" geometry max
    # because the question asks for units vs a standard rack unit.

    # Realistic derate for #152+#153:
    # - Keep 25% of floor for service / fire / equipment corridors (not zero aisles)
    # - Keep top 3 ft already removed
    # - Do not use all max levels: cooling, power delivery, and access make
    #   full 5-high unsable as a dense IT fill. Realistic levels = 2
    #   (a mezzanine / two serviceable horizons), OR equivalently pack 55% of
    #   the already-corridor-derated inner volume with components.
    # Two figures:
    #   (a) 2 serviceable levels, hex plan with aisles retained (like n_152_real_1high * 2)
    #   (b) 55% of (75% floor * usable clear) as component volume, converted to units
    corridor_keep = 0.75
    pack_realistic = 0.55
    n_his_real_levels = 2
    n_his_real_a = n_152_real_1high * n_his_real_levels
    v_his_real_a = n_his_real_a * comp_per_std
    v_his_real_b = usable_vol_m3 * corridor_keep * pack_realistic
    n_his_real_b = math.floor(v_his_real_b / comp_per_std)
    # State the official "realistic" as (a) for unit-count (serviceable levels + aisles),
    # and also report (b) as the volumetric derate check.
    n_his_real = n_his_real_a
    v_his_real = v_his_real_a

    ratios = {
        "geom_max_units_over_baseline": n_his_geom_max / n_base,
        "realistic_units_over_baseline": n_his_real / n_base,
        "geom_max_comp_over_baseline": v_his_geom_max / v_base,
        "realistic_comp_over_baseline": v_his_real / v_base,
        "cyl_ceiling_comp_over_baseline": v_cyl_ceiling / v_base,
    }

    pt = timezone(timedelta(hours=-8))
    now = datetime.now(pt).strftime("%A, %b %d, %Y, %-I:%M %p PT").replace(" 0", " ") + " | America/Los_Angeles"

    payload = {
        "written": now,
        "private": True,
        "filing": False,
        "source": " warehouse-baseline capacity for #152 / #153",
        "label": "geometry / packing estimate, capped by cooling, power, and serviceability; not a full-system measured ev; headlines unchanged",
        "warehouse": {
            "name": "Representative mid-size US Class A distribution warehouse",
            "why": "Public mid-size distribution product is commonly 100,000–250,000 sq ft with 32–36 ft clear height. This run uses 150,000 sq ft and 36 ft clear as a concrete midpoint / modern clear-height example.",
            "plan_ft": {"length": length_ft, "width": width_ft, "area_sq_ft": floor_sf},
            "clear_height_ft": clear_ft,
            "plan_m": {"length": length_m, "width": width_m, "area_m2": floor_m2},
            "clear_height_m": clear_m,
            "gross_volume_m3": gross_vol_m3,
            "deductions": {
                "dock_office_mep_ft": {"length": dock_ft, "width": width_ft, "area_sq_ft": dock_sf, "fraction_of_floor": dock_sf / floor_sf},
                "remaining_rack_floor_ft": {"length": rack_length_ft, "width": rack_width_ft, "area_sq_ft": rack_length_ft * rack_width_ft},
                "perimeter_fire_aisle_ft": fire_ft,
                "roof_sprinkler_structure_clearance_ft": roof_clear_ft,
            },
            "usable_rack_floor_m2": usable_m2,
            "usable_clear_height_m": usable_clear_m,
            "usable_volume_m3": usable_vol_m3,
        },
        "standard_rack_unit": {
            "what": "Public EIA/IEC 19-inch 42U cabinet (same unit as the earlier #153 cabinet sim)",
            "external_m": {"W": std_w, "D": std_d, "H": std_h, "footprint_m2": std_foot_m2, "volume_m3": std_w * std_d * std_h},
            "usable_equipment_box_m": {"W": rail_w, "D": usable_depth, "H": u_h, "volume_m3": usable_box_m3},
            "typical_component_fill_of_usable_box": fill_typical,
            "component_volume_per_typical_rack_m3": comp_per_std,
            "conventional_aisle_m_shared_by_two_rows": aisle_m,
            "allocated_floor_per_cabinet_m2": alloc_m2,
        },
        "hex_cell_vs_standard_rack": {
            "rule": "Regular hexagon with floor area equal to one standard rack footprint, so one hex cell is one rack-equivalent unit in plan",
            "area_m2": A,
            "flat_to_flat_m": F,
            "side_m": side,
            "vertex_to_vertex_m": vertex,
            "cell_height_m": std_h,
            "horizontal_center_pitch_m": hex_horiz,
            "row_pitch_m": hex_row,
            "note": "Equal-area hex tiles and equal-area rectangles both tessellate at 100% in plan. The plan gain vs the public baseline is therefore from aisle overhead and from using more of the warehouse height (#153), not from a 15.47% tile-vs-tile bonus. The 15.47% hex/square figure applies to packing equal circular footprints, and is used here only as a cylinder-packing volume ceiling.",
        },
        "baseline": {
            "layout": "Conventional single-height 42U cabinets, 1.20 m aisle shared by two rows, on the usable rack floor. This is a standard data-hall cabinet layout placed inside the warehouse. It does not fill the 36 ft clear height.",
            "units": n_base,
            "component_volume_m3": v_base,
            "height_of_cabinet_m": std_h,
            "clear_height_m": clear_m,
            "fraction_of_clear_height_used": height_used_frac,
        },
        "his_design": {
            "geometry_max": {
                "what": "Tessellated equal-area hex cells (#152) stacked to the maximum number of 2.00 m levels under the 33 ft usable clear (#153), with no service aisles",
                "levels": n_levels_max,
                "units": n_his_geom_max,
                "component_volume_m3_at_typical_fill": v_his_geom_max,
                "alternate_equal_cylinder_component_ceiling_m3": v_cyl_ceiling,
                "alternate_equal_cylinder_equivalent_units": n_cyl_ceiling,
                "hex_packing_fraction": hex_pack_frac,
            },
            "realistic_derate": {
                "what": "Hex plan with the same 1.20 m aisles retained, and only 2 serviceable vertical levels (cooling, power delivery, and access). A volumetric check uses 55% of the usable volume after also reserving 25% of floor for corridors.",
                "aisles_retained_m": aisle_m,
                "serviceable_levels": n_his_real_levels,
                "units": n_his_real,
                "component_volume_m3": v_his_real,
                "volumetric_check_pack_fraction": pack_realistic,
                "volumetric_check_floor_kept": corridor_keep,
                "volumetric_check_component_m3": v_his_real_b,
                "volumetric_check_equivalent_units": n_his_real_b,
            },
        },
        "headline_line": {
            "text": f"{n_base} units baseline → {n_his_geom_max} units the design (geometry max), ~{n_his_real} realistic after cooling/power/serviceability derate",
            "baseline_units": n_base,
            "geometry_max_units": n_his_geom_max,
            "realistic_units": n_his_real,
            "ratios_his_over_baseline": ratios,
        },
        "honesty": {
            "kind": "geometry / packing estimate",
            "not": "a full-system measured ev or a cooling/power/service sim of a live warehouse",
            "headlines_moved": False,
            "needs_sim_remaining": [
                "A real cooling and power-delivery model for this warehouse (heat per m³, busway, CRAH/CRAH-equivalent, liquid-loop capacity) is still needs_sim; the derate is an explicit access/cooling allowance, not a measured thermal close.",
                "Mixed component sizes (true bin-packing inside #153) are still needs_sim without a specified size mix.",
                " verbatim was not on file; this warehouse comparison is the requested tangible baseline.",
            ],
        },
        "headlines_unchanged": {
            "leftover": 1.167, "store_feed": 1.198, "generous": 1.258,
            "energy": 1.875, "energy_bar": 2.8, "card1_mid": 4.888, "card1_best": 18.476,
        },
    }

    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")
    os.chmod(OUT_JSON, 0o600)

    md = []
    md.append("#  — warehouse-baseline capacity for #152 / #153")
    md.append("")
    md.append(f"Written: {now}")
    md.append("")
    md.append("PRIVATE. For project only. NOT A FILING. Geometry / packing estimate only. Not a full-system measured ev. Adopted headlines are unchanged. No invented ev.")
    md.append("")
    md.append("project,  (), verbatim: \"\"")
    md.append("")
    md.append("## The warehouse")
    md.append("")
    md.append("Representative mid-size US Class A distribution warehouse, chosen from common public figures: mid-size distribution product is typically 100,000–250,000 sq ft with 32–36 ft clear height. This run uses the midpoint floor and the modern 36 ft clear height.")
    md.append("")
    md.append(f"- Plan: **500 ft × 300 ft = 150,000 sq ft** ({length_m:.3f} m × {width_m:.3f} m = {floor_m2:.2f} m²).")
    md.append(f"- Clear height: **36 ft** ({clear_m:.4f} m).")
    md.append(f"- Gross volume: **{gross_vol_m3:,.1f} m³**.")
    md.append(f"- Deducted 50 ft × 300 ft = **15,000 sq ft (10%)** for docks, office, and MEP.")
    md.append(f"- Perimeter fire/egress aisle: **10 ft** ({fire_m:.3f} m) on the remaining 450 ft × 300 ft rack floor.")
    md.append(f"- Roof / sprinkler / structure clearance: **3 ft** ({roof_clear_m:.4f} m), so usable clear is **33 ft** ({usable_clear_m:.4f} m).")
    md.append(f"- Usable rack floor: **{usable_m2:,.2f} m²**. Usable volume: **{usable_vol_m3:,.1f} m³**.")
    md.append("")
    md.append("## Standard rack unit vs hex cell")
    md.append("")
    md.append(f"- Standard public unit: EIA/IEC **19-inch 42U cabinet**, external **0.600 m × 1.070 m × 2.000 m** (footprint {std_foot_m2:.3f} m²).")
    md.append(f"- Usable equipment box: 0.4826 m × 0.800 m × {u_h:.4f} m = {usable_box_m3:.4f} m³, at a typical 60% component fill = **{comp_per_std:.4f} m³** of components per rack.")
    md.append(f"- Conventional allocated floor, with a 1.20 m aisle shared by two rows: **{alloc_m2:.3f} m²** per cabinet.")
    md.append(f"- Hex cell (#152): a regular hexagon with the **same floor area** as one standard rack ({A:.3f} m²), so one cell = one rack-equivalent unit.")
    md.append(f"  - Flat-to-flat: **{F:.4f} m** ({F/FT:.2f} in).")
    md.append(f"  - Side: **{side:.4f} m**. Vertex-to-vertex: **{vertex:.4f} m**.")
    md.append(f"  - Cell height: **2.000 m** (one standard rack height).")
    md.append("- Honesty on packing: equal-area hex tiles and equal-area rectangles both fill the plane at 100%. The plan gain vs the public baseline is from **aisle overhead** and, much more, from **using the warehouse height** (#153). The public 15.47% hex-vs-square figure applies to equal circular footprints and is used only as a cylinder-packing volume ceiling, not as a tile-vs-tile bonus.")
    md.append("")
    md.append("## Results")
    md.append("")
    md.append(f"**{n_base:,} units baseline → {n_his_geom_max:,} units the design (geometry max), ~{n_his_real:,} realistic after cooling/power/serviceability derate.**")
    md.append("")
    md.append("| Case | Units (std-rack equivalent) | Component volume | vs baseline |")
    md.append("|---|---:|---:|---:|")
    md.append(f"| Baseline — conventional 1-high 42U cabinets + 1.20 m aisles | {n_base:,} | {v_base:,.1f} m³ | 1.00× |")
    md.append(f"| The design, geometry max — tessellated hex cells, {n_levels_max} levels, no aisles | {n_his_geom_max:,} | {v_his_geom_max:,.1f} m³ | {ratios['geom_max_units_over_baseline']:.2f}× |")
    md.append(f"| The design, realistic derate — hex plan, aisles kept, 2 serviceable levels | {n_his_real:,} | {v_his_real:,.1f} m³ | {ratios['realistic_units_over_baseline']:.2f}× |")
    md.append("")
    md.append(f"Baseline cabinets use **{std_h:.2f} m of {clear_m:.2f} m** clear height ({height_used_frac*100:.1f}%). That unused height is real in a conventional data-hall layout, and it is the main reason the raw geometry max is large. It is not a hidden trick, and it is why the realistic derate (only two serviceable levels, aisles retained) is the figure to use for planning.")
    md.append("")
    md.append(f"Volumetric check on the derate: 55% of the usable volume after reserving 25% of floor for corridors = {v_his_real_b:,.1f} m³, or **{n_his_real_b:,}** equivalent typical racks ({n_his_real_b/n_base:.2f}×). That is the same order as the two-level aisle-kept count.")
    md.append("")
    md.append(f"Equal-cylinder geometric ceiling on usable volume (packing fraction {hex_pack_frac:.6f}): {v_cyl_ceiling:,.1f} m³, or {n_cyl_ceiling:,} equivalent typical racks. This is a theoretical component-volume ceiling, not a serviceable unit count.")
    md.append("")
    md.append("## What is still needs_sim")
    md.append("")
    md.append("- A real cooling and power-delivery model for this warehouse (heat per m³, busway, liquid-loop or CRAH-equivalent capacity) is not in this geometry run. The derate is an explicit access/cooling allowance, not a measured thermal close.")
    md.append("- Mixed component sizes inside #153 stay needs_sim without a specified size mix.")
    md.append("-  verbatim was not on file; this warehouse is the tangible baseline requested at .")
    md.append("")
    md.append("Adopted headlines are unchanged (leftover 1.167, store-feed 1.198 / 1.258, energy 1.875 vs 2.8, CARD1 mid 4.888 vs 5.0, best 18.476 vs 21.238).")
    md.append("")
    md.append("Nothing filed. Inventorship 100% the project.")
    md.append("")
    OUT_MD.write_text("\n".join(md))
    os.chmod(OUT_MD, 0o600)
    print(json.dumps({
        "warehouse_sf": floor_sf, "clear_ft": clear_ft,
        "usable_m2": usable_m2, "usable_vol": usable_vol_m3,
        "hex_F_m": F, "hex_side_m": side, "hex_vertex_m": vertex,
        "n_base": n_base, "n_geom_max": n_his_geom_max, "n_real": n_his_real,
        "n_real_vol_check": n_his_real_b, "n_cyl": n_cyl_ceiling,
        "levels_max": n_levels_max,
        "ratios": ratios,
        "line": payload["headline_line"]["text"],
    }, indent=2))


if __name__ == "__main__":
    main
