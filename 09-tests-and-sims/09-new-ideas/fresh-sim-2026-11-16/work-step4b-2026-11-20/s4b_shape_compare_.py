#!/usr/bin/env python3
""" shape comparison: hex vs spheres vs web vs forest.

Public textbook geometry and Fourier / isoperimetric facts only.
No invented ev, no over-unity, no headline movement, nothing filed.
"""
from __future__ import annotations

import json
import math
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

PT = ZoneInfo("America/Los_Angeles")
W = Path(__file__).resolve.parent

# Same warehouse baseline as s4b_warehouse_capacity_.py ().
USABLE_VOL_M3 = 112508.4948793344
USABLE_FLOOR_M2 = 11185.526015999998
USABLE_CLEAR_M = 10.0584
RACK_W, RACK_D, RACK_H = 0.6, 1.07, 2.0
RACK_VOL = RACK_W * RACK_D * RACK_H  # 1.284
RACK_FOOT = RACK_W * RACK_D  # 0.642
BOX_W, BOX_D, BOX_H = 0.4826, 0.800, 1.8669000000000002
BOX_VOL = BOX_W * BOX_D * BOX_H
TYPICAL_FILL = 0.6
COMP_PER_RACK = BOX_VOL * TYPICAL_FILL  # 0.4324636512
BASELINE_UNITS = 11163
HEX_TILE_GEOM_MAX_UNITS = 87110  # 5 levels, no aisles, from 
HEX_TILE_REALISTIC_UNITS = 16720  # aisles retained, 2 serviceable levels
LEVELS_GEOM_MAX = 5
LEVELS_REALISTIC = 2
AISLE_FLOOR_KEPT = 0.75  # 25% reserved for corridors, same as  volumetric check
CORRIDOR_FRACTION = 0.25

# Public packing fractions
ETA_FCC = math.pi / (3.0 * math.sqrt(2.0))          # equal spheres, Kepler / FCC / HCP
ETA_SC = math.pi / 6.0                                # equal spheres, simple cubic
ETA_HEX_CYL = math.pi / (2.0 * math.sqrt(3.0))        # equal cylinders, hex (circle packing)
ETA_SQ_CYL = math.pi / 4.0                            # equal cylinders, square
ETA_TILE = 1.0                                        # space-filling hex or rectangular tiles


def now_pt -> str:
    return datetime.now(PT).strftime("%A, %b %-d, %Y, %-I:%M %p PT") + " | America/Los_Angeles"


def sphere_radius_from_volume(v: float) -> float:
    return (3.0 * v / (4.0 * math.pi)) ** (1.0 / 3.0)


def surface_rect(w, d, h) -> float:
    return 2.0 * (w * d + w * h + d * h)


def hex_prism_side_from_area(area: float) -> float:
    # Regular hexagon area = (3*sqrt(3)/2) * s^2
    return math.sqrt(area / (3.0 * math.sqrt(3.0) / 2.0))


def surface_hex_prism(area: float, height: float) -> float:
    s = hex_prism_side_from_area(area)
    perimeter = 6.0 * s
    return perimeter * height + 2.0 * area


def inscribed_box_in_sphere_ratio(w, d, h) -> dict:
    diameter = math.sqrt(w * w + d * d + h * h)
    r = diameter / 2.0
    v_sph = (4.0 / 3.0) * math.pi * r ** 3
    return {
        "box_m": {"W": w, "D": d, "H": h, "volume_m3": w * d * h},
        "circumscribed_sphere_diameter_m": diameter,
        "circumscribed_sphere_volume_m3": v_sph,
        "box_volume_over_sphere_volume": (w * d * h) / v_sph,
    }


def main -> None:
    # --- packing fractions ---
    shapes = {
        "space_filling_tiles_hex_or_rectangle": {
            "role": "hex tiles (#152 candidate) and rectangular boxes both tessellate at 100% when cells have equal plan area. Equal-area hex tiles do not beat equal-area rectangles on cell packing.",
            "solid_fraction": ETA_TILE,
            "void_fraction": 1.0 - ETA_TILE,
            "void_can_carry_coolant_inherently": False,
            "source": "space-filling tessellation, public Euclidean geometry",
            "packing_status": "computed",
        },
        "hex_packed_equal_cylinders": {
            "role": "circular / cylindrical footprints packed on a hexagonal lattice. This is the public 2-D circle-packing figure often quoted as 'hex takes less space than squares' for equal circles (15.47% more circles in the same area than a square lattice).",
            "solid_fraction": ETA_HEX_CYL,
            "void_fraction": 1.0 - ETA_HEX_CYL,
            "void_can_carry_coolant_inherently": True,
            "source": "public equal-circle hexagonal packing, pi/(2*sqrt(3))",
            "vs_square_lattice_ratio": ETA_HEX_CYL / ETA_SQ_CYL,
            "vs_square_lattice_percent_more": (ETA_HEX_CYL / ETA_SQ_CYL - 1.0) * 100.0,
            "packing_status": "computed",
        },
        "equal_spheres_fcc_hcp": {
            "role": "equal spheres in FCC / HCP close packing. Named candidate on #154. Sizes in the idea are non-uniform; equal-sphere packing is the grounded public bound used here.",
            "solid_fraction": ETA_FCC,
            "void_fraction": 1.0 - ETA_FCC,
            "void_can_carry_coolant_inherently": True,
            "source": "public Kepler / Gauss FCC equal-sphere packing, pi/(3*sqrt(2)) ≈ 0.74048",
            "packing_status": "computed",
        },
        "equal_spheres_simple_cubic": {
            "role": "looser public equal-sphere packing, shown only as a comparison, not a design choice",
            "solid_fraction": ETA_SC,
            "void_fraction": 1.0 - ETA_SC,
            "void_can_carry_coolant_inherently": True,
            "source": "public simple-cubic sphere packing, pi/6",
            "packing_status": "computed",
        },
        "nonuniform_spheres": {
            "role": "the stated sizes: different because some components are smaller or larger. Mixed-size sphere packings can exceed the equal-sphere FCC fraction. No size mix was specified, so no packing number is invented.",
            "solid_fraction": None,
            "void_fraction": None,
            "void_can_carry_coolant_inherently": True,
            "source": "qualitative public fact only; no mix given",
            "packing_status": "needs_sim",
        },
        "web": {
            "role": "web / string is a branching or network topology, not a single packing lattice. It has no unique textbook solid fraction without a specified branch volume and connectivity. It can serve as a coolant / power / structural path through any of the other packings.",
            "solid_fraction": None,
            "void_fraction": None,
            "void_can_carry_coolant_inherently": "depends_on_specified_branch_volume",
            "source": "no unique public packing fraction",
            "packing_status": "needs_sim",
        },
        "forest": {
            "role": "forest / tree is a branching distribution topology, not a single packing lattice. Same limit as web: no unique textbook solid fraction without a specified branch volume and connectivity. It can serve as a coolant / power / structural path through any of the other packings.",
            "solid_fraction": None,
            "void_fraction": None,
            "void_can_carry_coolant_inherently": "depends_on_specified_branch_volume",
            "source": "no unique public packing fraction",
            "packing_status": "needs_sim",
        },
    }

    # --- rack-equivalent housing surface area (equal volume 1.284 m3, fully wetted) ---
    v = RACK_VOL
    r_sph = sphere_radius_from_volume(v)
    a_sph = 4.0 * math.pi * r_sph ** 2
    a_rect = surface_rect(RACK_W, RACK_D, RACK_H)
    a_hex = surface_hex_prism(RACK_FOOT, RACK_H)
    cooling_geometry = {
        "assumption": "Equal external housing volume of one standard rack (1.284 m3). Surface comparison is a geometry fact (Fourier q = -k A grad T; Newton's law of cooling q = h A dT). No heat-transfer coefficient, fluid k, or temperature-rise budget is assumed, so there is no invented cooling 'winner' number.",
        "isoperimetric": "A sphere has the minimum surface area of any body of a given volume. Fully wetted, a sphere therefore has less housing surface per volume than a box or hex prism of the same volume.",
        "immersion_void_tradeoff": "Equal-sphere FCC leaves ≈25.95% connected interstitial volume that can carry the cooling fluid — a real immersion benefit that costs packing density versus space-filling tiles (0% inherent void) or hex-packed cylinders (≈9.31% inherent void).",
        "conductive_inter_sphere_transfer": "Inter-housing transfer through the shared fluid is a real public heat-transfer path. Its rate needs a named fluid k and a flow / temperature budget and stays needs_sim.",
        "surfaces_m2_for_1_284_m3_housing": {
            "sphere": a_sph,
            "rectangular_rack": a_rect,
            "regular_hex_prism_same_footprint_and_height": a_hex,
        },
        "surface_relative_to_sphere": {
            "sphere": 1.0,
            "rectangular_rack": a_rect / a_sph,
            "regular_hex_prism_same_footprint_and_height": a_hex / a_sph,
        },
        "sphere_diameter_m": 2.0 * r_sph,
        "headline_effect": "no_move",
        "cooling_winner_declared": False,
        "reason": "Packing density and inherent immersion void trade off; wetted surface favors non-spheres; a thermal-resistance number needs fluid and flow data. No single best shape is declared.",
    }

    inscribed_rack = inscribed_box_in_sphere_ratio(RACK_W, RACK_D, RACK_H)
    inscribed_box = inscribed_box_in_sphere_ratio(BOX_W, BOX_D, BOX_H)
    cube_side = 1.0
    inscribed_cube = inscribed_box_in_sphere_ratio(cube_side, cube_side, cube_side)

    # --- warehouse capacity ---
    def units_from_eta(eta: float, vol_factor: float, levels_height: float | None = None) -> int:
        if levels_height is None:
            vol = USABLE_VOL_M3 * vol_factor
        else:
            vol = USABLE_FLOOR_M2 * vol_factor * levels_height
        return math.floor(vol * eta / RACK_VOL)

    # Sphere of rack-equivalent volume packed in usable warehouse volume at FCC
    sph_geom_max = units_from_eta(ETA_FCC, 1.0)
    # Looser check: 25% floor corridors reserved (this is NOT the official  realistic
    # comparison, which retains the 1.20 m aisles of the baseline cabinet layout).
    sph_loose_full_height = units_from_eta(ETA_FCC, AISLE_FLOOR_KEPT)
    sph_loose_2_levels = units_from_eta(ETA_FCC, AISLE_FLOOR_KEPT, levels_height=LEVELS_REALISTIC * RACK_H)

    cyl_geom_max = units_from_eta(ETA_HEX_CYL, 1.0)
    cyl_loose_2_levels = units_from_eta(ETA_HEX_CYL, AISLE_FLOOR_KEPT, levels_height=LEVELS_REALISTIC * RACK_H)

    # Apples-to-apples realistic: same aisle-retained floor as the conventional
    # 1.20 m aisle cabinet layout (baseline 11,163 footprints on the usable floor)
    # and the same 2 serviceable levels (4.00 m). Pack that envelope at the shape's
    # solid fraction. FCC voids already count as coolant, so no extra cooling derate.
    aisle_retained_floor_m2 = BASELINE_UNITS * RACK_FOOT
    envelope_2lev_m3 = aisle_retained_floor_m2 * (LEVELS_REALISTIC * RACK_H)
    sph_realistic_2_levels = math.floor(envelope_2lev_m3 * ETA_FCC / RACK_VOL)
    cyl_realistic_2_levels = math.floor(envelope_2lev_m3 * ETA_HEX_CYL / RACK_VOL)
    tile_2lev_same_aisles = BASELINE_UNITS * LEVELS_REALISTIC  # 22326; official  hex-aisle figure is 16720 because hex row-pitch + aisle allocates more floor per cell

    # Component volume if a rectangular rack envelope is inscribed in each packed sphere
    packed_frac_inscribed_rack = ETA_FCC * inscribed_rack["box_volume_over_sphere_volume"]
    packed_frac_inscribed_box = ETA_FCC * inscribed_box["box_volume_over_sphere_volume"]
    packed_frac_inscribed_cube = ETA_FCC * inscribed_cube["box_volume_over_sphere_volume"]
    # Thin-shell spheres filled at the same typical 0.6 component fill used for racks
    packed_frac_thin_shell_typical = ETA_FCC * TYPICAL_FILL

    def equiv_units(frac: float) -> int:
        return math.floor((USABLE_VOL_M3 * frac) / COMP_PER_RACK)

    warehouse = {
        "baseline_same_as_": {
            "warehouse": "Representative mid-size US Class A distribution warehouse: 150,000 sq ft, 36 ft clear (500 ft x 300 ft). Usable rack floor after 10% dock/office/MEP and a 10 ft perimeter fire aisle; usable height after 3 ft roof/sprinkler clearance.",
            "usable_volume_m3": USABLE_VOL_M3,
            "units": BASELINE_UNITS,
            "layout": "Conventional single-height 42U cabinets, 1.20 m aisle shared by two rows. Does not fill the 36 ft clear height.",
        },
        "his_open_shape_menu_space_filling_tiles": {
            "what": "Equal-area hex tiles or rectangles tessellate at 100%. Geometry max = 5 levels of 2.00 m under 33 ft usable clear, no aisles (same  figure). Realistic = aisles retained, 2 serviceable levels.",
            "geometry_max_units": HEX_TILE_GEOM_MAX_UNITS,
            "realistic_derated_units": HEX_TILE_REALISTIC_UNITS,
        },
        "hex_packed_equal_cylinders_rack_equivalent_volume": {
            "solid_fraction": ETA_HEX_CYL,
            "geometry_max_units": cyl_geom_max,
            "realistic_derated_units_same_aisles_2_levels": cyl_realistic_2_levels,
            "looser_25pct_corridor_2_levels_check": cyl_loose_2_levels,
        },
        "equal_spheres_fcc_rack_equivalent_volume": {
            "solid_fraction": ETA_FCC,
            "sphere_diameter_m_for_1_284_m3": 2.0 * r_sph,
            "geometry_max_units": sph_geom_max,
            "realistic_derated_units_same_aisles_2_levels": sph_realistic_2_levels,
            "looser_25pct_corridor_2_levels_check": sph_loose_2_levels,
            "looser_25pct_corridor_full_usable_height_check": sph_loose_full_height,
            "note": "Units here are spheres of volume equal to one standard rack envelope, packed at the public FCC fraction. The official realistic comparison uses the same 1.20 m aisle-retained floor as the baseline cabinet layout and 2 serviceable levels, so it is not mixed with a looser 25% corridor check. This is a geometry estimate, not a measured ev.",
        },
        "sphere_internal_housing_waste": {
            "what": "If a rectangular component or rack is inscribed in a sphere, a lot of the sphere volume is unused. Packed component fraction = FCC fraction times (box / circumscribed-sphere).",
            "inscribed_standard_rack": inscribed_rack,
            "inscribed_usable_equipment_box": inscribed_box,
            "inscribed_cube_textbook": {
                **inscribed_cube,
                "formula": "V_cube / V_sphere = 2 / (pi * sqrt(3)) for a cube inscribed in a sphere",
            },
            "packed_component_fraction_inscribed_rack": packed_frac_inscribed_rack,
            "packed_component_fraction_inscribed_box": packed_frac_inscribed_box,
            "packed_component_fraction_inscribed_cube": packed_frac_inscribed_cube,
            "packed_component_fraction_thin_shell_typical_0_6_fill": packed_frac_thin_shell_typical,
            "equivalent_units_if_whole_usable_volume_at_inscribed_rack_fraction": equiv_units(packed_frac_inscribed_rack),
            "equivalent_units_if_whole_usable_volume_at_thin_shell_typical_fill": equiv_units(packed_frac_thin_shell_typical),
            "note": "Inscribing a long 42U cabinet in a sphere is a harsh case and is shown for honesty, not as the intended design. Thin-shell housings fitted to each component are closer to the words; mixed sizes stay needs_sim.",
        },
        "headline_capacity_line": {
            "text": (
                f"{BASELINE_UNITS} units baseline → {HEX_TILE_GEOM_MAX_UNITS} units the-design geometry max "
                f"(space-filling tiles, 5 levels, no aisles) → ~{HEX_TILE_REALISTIC_UNITS} realistic after "
                f"cooling / power / serviceability derate (aisles retained, 2 serviceable levels). "
                f"Equal-sphere FCC rack-equivalent geometry max is {sph_geom_max} units "
                f"(~{sph_realistic_2_levels} with the same 1.20 m aisle-retained floor and 2 serviceable levels). "
                f"Hex-packed cylinders geometry max is {cyl_geom_max} units "
                f"(~{cyl_realistic_2_levels} with the same aisle and level derate). "
                "These are geometry packing estimates, not a measured ev."
            ),
            "baseline_units": BASELINE_UNITS,
            "his_design_geometry_max_units": HEX_TILE_GEOM_MAX_UNITS,
            "his_design_realistic_derated_units": HEX_TILE_REALISTIC_UNITS,
            "equal_sphere_fcc_geometry_max_units": sph_geom_max,
            "equal_sphere_fcc_realistic_2_level_units": sph_realistic_2_levels,
            "hex_cylinder_geometry_max_units": cyl_geom_max,
            "hex_cylinder_realistic_2_level_units": cyl_realistic_2_levels,
        },
        "label": "geometry / packing estimate, capped by cooling, power, and serviceability; not a full-system measured ev; headlines unchanged",
    }

    winner = {
        "single_best_shape_declared": False,
        "why": (
            "project asked for whatever shape is genuinely best, and said hex only popped into the head first. "
            "On equal-unit solid packing, space-filling tiles (hex or rectangle) score 1.0, hex-packed cylinders "
            f"{ETA_HEX_CYL:.6f}, and equal spheres {ETA_FCC:.6f}. On inherent immersion-coolant void, the order reverses: "
            f"equal spheres {1-ETA_FCC:.6f}, cylinders {1-ETA_HEX_CYL:.6f}, tiles 0.0 unless channels are added. "
            "On wetted surface per equal housing volume, a sphere has the least area. Web and forest have no unique "
            "textbook packing fraction and stay needs_sim. Mixed sphere sizes stay needs_sim. So this sim does not "
            "declare a single winner; the 'best' shape depends on the objective and on a still-unspecified size mix."
        ),
        "packing_rank_equal_units_highest_solid_first": [
            "space_filling_tiles_hex_or_rectangle (1.00000)",
            f"hex_packed_equal_cylinders ({ETA_HEX_CYL:.5f})",
            f"equal_spheres_fcc_hcp ({ETA_FCC:.5f})",
            "web / forest: needs_sim",
            "nonuniform spheres: needs_sim (can exceed equal-sphere FCC, amount not computed)",
        ],
        "immersion_void_rank_highest_first": [
            f"equal_spheres_fcc_hcp ({1-ETA_FCC:.5f})",
            f"hex_packed_equal_cylinders ({1-ETA_HEX_CYL:.5f})",
            "space_filling_tiles (0.00000 inherent; channels must be added and then reduce solid fraction)",
            "web / forest: needs_sim",
        ],
        "headline_effect": "no_move",
    }

    headlines = {
        "leftover": 1.167,
        "store_feed": 1.198,
        "generous": 1.258,
        "energy": 1.875,
        "energy_bar": 2.8,
        "card1_mid": 4.888,
        "card1_best": 18.476,
        "unchanged": True,
        "cards_still_open": ["CARD1", "CARD2", "SYL-S1", "SYL-S2"],
        "sealed_energy_door": "project answers it the owner; this sim does not suggest a lever or pre-empt the solution.",
    }

    out = {
        "written": now_pt,
        "private": True,
        "filing": False,
        "source": " shape comparison (hex, spheres, web, forest) on the  warehouse baseline",
        "inventorship": "100% the project for the novel combo (#154 HSPHERE1 and the open #152 shape menu). Public packing fractions, immersion cooling, spherical vessels, and conductive-medium heat transfer standing alone are not the.",
        "shapes": shapes,
        "cooling_geometry": cooling_geometry,
        "warehouse": warehouse,
        "winner": winner,
        "headlines": headlines,
        "no_over_unity": True,
        "no_invented_ev": True,
    }

    json_path = W / "STEP4-SHAPE-COMPARE-.json"
    md_path = W / "STEP4-SHAPE-COMPARE-.md"
    json_path.write_text(json.dumps(out, indent=2) + "\n")
    json_path.chmod(0o600)

    md = f"""# Step-4 shape comparison —  (hex vs spheres vs web vs forest)

Written: {out['written']}. PRIVATE. For project only. NOT A FILING.

This is a geometry and packing estimate on public textbook figures, using the same warehouse baseline as  (150,000 sq ft, 36 ft clear; usable volume {USABLE_VOL_M3:.4f} m³). It is not a full-system measured ev. Adopted headlines are unchanged. CARD1, CARD2, SYL-S1, and SYL-S2 stay open. The sealed energy-door card is not answered here.

 correction: “start with” hexagons meant begin tests with that shape, not that hex is best. The shape menu is open. This sim does not assume hex is best, and it does not declare a single winner.

## Packing (equal units, public figures)

| Shape | Solid fraction | Inherent coolant void | Status |
|---|---:|---:|---|
| Space-filling tiles (equal-area hex or rectangle) | {ETA_TILE:.5f} | {0.0:.5f} | computed |
| Hex-packed equal cylinders | {ETA_HEX_CYL:.5f} | {1-ETA_HEX_CYL:.5f} | computed |
| Equal spheres, FCC / HCP | {ETA_FCC:.5f} | {1-ETA_FCC:.5f} | computed (public Kepler / FCC, π/(3√2)) |
| Equal spheres, simple cubic (comparison only) | {ETA_SC:.5f} | {1-ETA_SC:.5f} | computed |
| Non-uniform spheres (the stated sizes) | — | — | needs_sim (can exceed 0.74048; no size mix given, no number invented) |
| Web / string | — | — | needs_sim (topology, not a unique packing lattice) |
| Forest / tree | — | — | needs_sim (topology, not a unique packing lattice) |

Hex tiles and rectangles of equal plan area both tessellate at 100%. The public “hex takes less space than squares” figure of {(ETA_HEX_CYL/ETA_SQ_CYL - 1)*100:.3f}% more units applies to packing equal *circles* (or cylinders) on a hex lattice versus a square lattice, not to space-filling tiles.

Web and forest can still be the coolant, power, or structural path through any of these packings. That use is not given a packing number here.

## Cooling / heat transfer (geometry only)

- Equal-sphere FCC leaves about {(1-ETA_FCC)*100:.2f}% connected interstitial volume that can carry the cooling fluid. That is a real immersion-cooling benefit, and it costs packing density versus space-filling tiles.
- A sphere has the minimum surface area of any body of a given volume. For one 1.284 m³ housing, fully wetted surface is {a_sph:.4f} m² for a sphere, {a_rect:.4f} m² for the rectangular rack ({a_rect/a_sph:.3f}× the sphere), and {a_hex:.4f} m² for a regular hex prism of the same footprint and height ({a_hex/a_sph:.3f}× the sphere).
- Inter-sphere transfer through the shared fluid is a real public heat-transfer path (Fourier / conductive or convective medium). A rate or heat-transfer coefficient is not invented; that stays needs_sim until a fluid and a temperature / flow budget are named.
- No cooling “winner” number is declared.

If a standard rack envelope is inscribed in a sphere, box/sphere volume = {inscribed_rack['box_volume_over_sphere_volume']:.5f}, so the packed component fraction at FCC is only {packed_frac_inscribed_rack:.5f}. That is a harsh case (a tall 42U box inside a sphere) and is shown for honesty, not as the intended design. Thin-shell housings fitted to each component, filled at the same typical 0.60 used for racks, pack to a component fraction of {packed_frac_thin_shell_typical:.5f}. Mixed sizes stay needs_sim.

## Warehouse-baseline capacity ( warehouse)

**{BASELINE_UNITS} units baseline → {HEX_TILE_GEOM_MAX_UNITS} units the-design geometry max (space-filling tiles, 5 levels, no aisles) → ~{HEX_TILE_REALISTIC_UNITS} realistic after cooling / power / serviceability derate (aisles retained, 2 serviceable levels).**

Parallel geometry estimates, same warehouse, rack-equivalent unit volume 1.284 m³:

- Equal-sphere FCC geometry max: {sph_geom_max} units (sphere diameter {2*r_sph:.4f} m). With the same 1.20 m aisle-retained floor as the baseline layout and 2 serviceable levels: {sph_realistic_2_levels} units. A looser 25% corridor check is {sph_loose_2_levels} at 2 levels, or {sph_loose_full_height} at full usable height (FCC voids already count as coolant); that looser check is not mixed into the official realistic comparison.
- Hex-packed equal cylinders geometry max: {cyl_geom_max} units. With the same aisle-retained floor and 2 serviceable levels: {cyl_realistic_2_levels} units.

These are geometry packing estimates, not a measured ev. They do not move leftover 1.167, store-feed 1.198 (generous 1.258), energy door 1.875 vs 2.8, or CARD1 mid 4.888 / best 18.476.

## Honest conclusion

No single best shape is declared. Solid packing favors space-filling tiles; inherent immersion void favors spheres; wetted surface per volume favors non-spheres; web / forest and mixed sizes remain needs_sim. Inventorship: the novel combo is 100% the project. Public packing fractions, immersion cooling, spherical vessels, and conductive-medium heat transfer standing alone are not the. Nothing filed.
"""
    md_path.write_text(md)
    md_path.chmod(0o600)
    print("wrote", json_path)
    print("wrote", md_path)
    print("HEADLINE", warehouse["headline_capacity_line"]["text"])
    print("sphere geom max", sph_geom_max, "realistic 2lev", sph_realistic_2_levels, "loose 2lev", sph_loose_2_levels, "loose full h", sph_loose_full_height)
    print("cyl geom max", cyl_geom_max, "realistic 2lev", cyl_realistic_2_levels)
    print("eta fcc", ETA_FCC, "eta hex cyl", ETA_HEX_CYL)
    print("surfaces", a_sph, a_rect, a_hex)


if __name__ == "__main__":
    main
