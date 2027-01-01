#!/usr/bin/env python3
"""Rev 6 geometry / sizing pass for the utility schematic sheets.
Imports the Rev 5 geometry functions unchanged (the same ones run_rev6_drawerfree_sweep.py calls).
Tags: [DERIVED] computed from spec geometry, [NOMINAL] nominal range for provisional breadth, [ASSUMED] carried model assumption.
No claim text. Commercial Tier-C consumer hardware only."""
import sys, os, json, math
sys.dont_write_bytecode = True
sys.path.insert(0, "/workspace/legal/private-concepts/rev5-hex-diamond-sim-2026-12-12")
import run_rev5_hex_diamond_sweep as r5
HERE = os.path.dirname(os.path.abspath(__file__))
S3 = math.sqrt(3.0)

def shell_dims(F, H):
    g = r5.geometry(F, H, 50.0, 8.0, True)
    fin = r5.set_fin(H, 0.0)
    return dict(base_F2F_mm=F, height_mm=H, waist_F2F_mm=g["F2F_waist"], top_F2F_mm=2 * g["a_top"],
                top_hex_orientation="rotated 30 deg (12 triangular crown facets); front and rear top corners are vertices",
                top_corner_to_corner_mm=4 * g["a_top"] / S3,
                base_corner_to_corner_mm=g["across_corners_base"], waist_corner_to_corner_mm=g["across_corners_waist"],
                base_facet_edge_mm=g["base_edge_mm"], waist_facet_edge_mm=g["waist_edge_mm"],
                flare_facet_from_horizontal_deg=g["flare_facet_from_horizontal_deg"],
                crown_facet_from_horizontal_deg=g["crown_facet_from_horizontal_deg"],
                crown_trapezoid_slope_from_vertical_deg=g["trapezoid_crown_from_vertical_deg"],
                fin_h_mm=fin["fin_h_mm"], fin_z_from_floor_mm=[fin["z_fin0"], fin["z_fin1"]],
                top_fan_fit_margin_mm=r5.top_fan_fit(g)["margin_mm"], tag="[DERIVED]")

sizes = {
    "flagship_318p697x150": shell_dims(318.6973485926734, 150.0),
    "sleek_318p697x140": shell_dims(318.6973485926734, 140.0),
    "compact_290x150": shell_dims(290.0, 150.0),
    "compact_300x150": shell_dims(300.0, 150.0),
}

# ---- vertical stack, z measured upward from the base underside (shell bottom); floor is 6.0 mm lower ----
FEET, PLATE, PCB, PAD, VC = 6.0, 3.0, 1.6, 1.0, 4.0
z_plate1 = PLATE; z_pcb1 = z_plate1 + PCB; z_pad1 = z_pcb1 + PAD; z_vc1 = z_pad1 + VC
stack = {}
for key, H in (("H150", 150.0), ("H140", 140.0)):
    fin1 = (H - 64.66) - FEET          # model z_fin1 is from the floor; convert to base-underside datum
    fan_bot = H - 40.0                 # Rev 5 cartridge check reserves the top 40.0 mm of shell height for the top fan + louvers
    stack[key] = dict(
        datum="z = 0 at the shell base underside; floor at z = -6.0 (feet)",
        under_base_air_gap_mm=[-FEET, 0.0],
        full_base_aluminum_spreader_plate_mm=[0.0, z_plate1],
        hex_FR4_board_mm=[z_plate1, z_pcb1],
        thermal_pad_mm=[z_pcb1, z_pad1],
        central_vapor_chamber_mm=[z_pad1, z_vc1],
        fin_stack_mm=[z_vc1, fin1], fin_height_mm=fin1 - z_vc1,
        top_plenum_and_inverted_bowl_ceiling_mm=[fin1, fan_bot], top_plenum_height_mm=fan_bot - fin1,
        top_140_fan_plus_louvers_reserved_zone_mm=[fan_bot, H],
        top_fan_frame_depth_mm=25.0, top_fan_frame_depth_tag="[ASSUMED] 25 mm axial fan depth used in the Rev 4 cupola check",
        roof_skin_mm=[H - 3.0, H], roof_skin_tag="[ASSUMED] 3.0 mm roof",
        total_height_mm=H, tag="[DERIVED]")

# ---- front 92 mm intake behind the 44 mm chin louver ----
FAN_T = 25.0; WALL = 5.0
def front(F, H):
    g = r5.geometry(F, H, 50.0, 8.0, True)
    skin = lambda z: r5.front_skin_y(z, g)
    z_lo, z_hi = 4.0, 4.0 + 92.0                 # fan frame standing on the base plate, 92 mm tall
    # fan frame tilted 1.0 deg; frame parallel to the 8 deg facet would lean 8 deg. Use facet-parallel as the conservative bound.
    rows = []
    for z in (z_lo, 26.0, 48.0, z_hi):
        inner_skin = skin(z) - WALL / math.cos(math.radians(8.0))
        rows.append(dict(z_mm=z, inner_front_wall_y_mm=-inner_skin))
    # fan front face just inside the wall at z 48 (narrowest gap above the louver top is higher up)
    fan_front_y_at_bottom = -(skin(z_lo) - WALL / math.cos(math.radians(8.0)))
    fan_back_y = fan_front_y_at_bottom + FAN_T
    ring_front_y = -75.0
    return dict(
        chin_louver_mm=dict(width=140.0, height=44.0, z_range=[4.0, 48.0]),
        front_92_fan_mm=dict(frame=92.0, depth=FAN_T, tilt_deg=1.0, z_range=[z_lo, z_hi],
                             note="92 mm frame height exceeds the 44.0 mm chin louver height by 48.0 mm, so the fan stands behind the louver in a short intake pocket: air enters z 4.0-48.0 and turns up inside the pocket to reach the upper half of the fan face (z 48.0-96.0)"),
        fan_top_to_cartridge_bay_bottom_gap_mm=109.5 - z_hi if H == 150.0 else None,
        fan_back_to_fin_ring_front_gap_mm=(-ring_front_y) - fan_back_y,
        fan_top_z_mm=z_hi, inner_wall_samples=rows, tag="[DERIVED]")
fronts = {k: front(F, H) for k, (F, H) in dict(flagship=(318.6973485926734, 150.0), sleek=(318.6973485926734, 140.0), compact_290=(290.0, 150.0), compact_300=(300.0, 150.0)).items()}

# ---- Layout G facet assignment (flat-front hex: flats at front and rear) ----
facets = dict(
    front="92 mm intake fan behind the 140.0 x 44.0 mm chin louver",
    front_left_lower="80 mm lower-side assist intake #1 (lower part of the front-left flare facet)",
    front_right_lower="80 mm lower-side assist intake #2 (lower part of the front-right flare facet)",
    rear_left="120 mm exhaust",
    rear_right="120 mm exhaust",
    middle_rear="center I/O bay",
    basis="Spec: side vent cartridge 120 x 50 mm on front-left/right facets; Layout G winner text; front-left/front-right are the only facets not already used by the front intake, rear exhausts and middle rear I/O bay",
    facet_edge_at_z26_mm={k: r5.facet_edge_at(26.0, r5.geometry(F, H, 50.0, 8.0, True)) for k, (F, H) in dict(flagship=(318.6973485926734, 150.0), compact_290=(290.0, 150.0), compact_300=(300.0, 150.0)).items()},
    side_vent_cartridge_mm=[120.0, 50.0], assist_fan_mm=80.0, tag="[DERIVED]")

# ---- controller ----
sil = json.load(open(os.path.join(HERE, "rev7_silhouettes.json")))
mn, mx = sil["mn"], sil["mx"]
ctrl = dict(source="rev7_controller_dims.json overall_bbox_mm, cross-checked on the Rev 7 Blender mesh",
            width_x_mm=232.6, depth_y_mm=93.5, height_z_mm=124.2,
            blender_mesh_bbox_mm=dict(width_x=mx[0] - mn[0], depth_y=mx[1] - mn[1], height_z=mx[2] - mn[2]),
            previous_schematic_side_depth_mm=39.54741453491137 - (-60.93027404970501),
            previous_note="ctrl.py HEAD_PTS used the untilted head ellipse (42.0 mm face half-length along Yf), which pushed the head front to y +39.55; the Rev 7 mesh head front is y +32.29",
            tag="[DERIVED]")

nominal = dict(
    universal_quick_release_latch=dict(dovetail_rail_width_mm=[20.0, 40.0], dovetail_rail_thickness_mm=[4.0, 8.0], dovetail_angle_deg=[45.0, 75.0],
                                      latch_body_length_mm=[40.0, 80.0], latch_body_width_mm=[30.0, 60.0], tag="[NOMINAL]"),
    forearm_holster_brace=dict(wrist_cuff_brace_length_mm=[150.0, 250.0], extended_past_elbow_brace_length_mm=[300.0, 450.0],
                               cuff_strap_width_mm=[25.0, 50.0], swivel_range_deg=dict(inside_swivel_down=[0.0, 90.0], outside_flip_back=[0.0, 180.0]), tag="[NOMINAL]"),
    companion_screen_kickstand=dict(width_mm=180.0, width_tag="spec", thickness_mm=[2.0, 4.0], recess_depth_mm=[2.0, 5.0], deployed_angle_deg=[30.0, 75.0], tag="[NOMINAL]"),
)

out = dict(title="Rev 6 drawer-free Hex Diamond console and ecosystem: derived dimensions for utility schematic sheets",
           date="2026-12-13", tier="C-tier commercial consumer hardware only",
           shell_sizes=sizes, vertical_stack_from_base_underside=stack, front_92_intake_behind_chin_louver=fronts,
           layout_G_facet_assignment=facets, controller_overall=ctrl, nominal_ranges=nominal)
p = os.path.join(HERE, "rev6_derived_dimensions.json")
json.dump(out, open(p, "w"), indent=1)
os.chmod(p, 0o600)
print(json.dumps(out, indent=1))
