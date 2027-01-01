#!/usr/bin/env python3
"""First-order structural and mass model for Bundle 11 Part II interlock rings and quick-drop pods.
Not FEA. Not flight-tested. Worst / middle / best are assumed design cases.
"""
import json, math, os
os.umask(0o077)
OUT = "/workspace/legal/bundle-11-rocket-nozzle-skirt-2026-12-27"
G0 = 9.80665
D = 9.0
R = D / 2.0
CIRC = math.pi * D

# Assumed notch factors. Ranges follow the requested comparison bands and are
# handbook-style assumptions for sharp re-entrant corners, tapered wedges, and
# rounded bulb roots. They are not measured on this joint.
KT = {
    "T_90": {"worst": 4.0, "middle": 3.5, "best": 3.0, "range": "3.0-4.0+"},
    "chevron_wedge": {"worst": 2.2, "middle": 1.9, "best": 1.6, "range": "1.6-2.2"},
    "block_bulb": {"worst": 1.6, "middle": 1.42, "best": 1.25, "range": "1.25-1.6"},
}

# Load cases on one 9 m ring joint. Mass above the joint, axial acceleration,
# and an equivalent bending moment from Max-Q or belly-entry lateral load.
CASES = {
    "worst": {"m_above_kg": 450000.0, "axial_g": 4.0, "lat_g": 0.8, "arm_m": 14.0, "entry_g": 5.0, "entry_lat_g": 1.2, "t_m": 0.012},
    "middle": {"m_above_kg": 280000.0, "axial_g": 3.0, "lat_g": 0.45, "arm_m": 12.0, "entry_g": 3.5, "entry_lat_g": 0.7, "t_m": 0.016},
    "best": {"m_above_kg": 160000.0, "axial_g": 2.2, "lat_g": 0.25, "arm_m": 10.0, "entry_g": 2.5, "entry_lat_g": 0.4, "t_m": 0.020},
}

# Material allowables, assumed aluminum-lithium ring, MPa.
YIELD = 345.0
ENDURANCE = 110.0  # assumed fully reversed endurance, not a coupon test

def ring_stress(case):
    t = case["t_m"]
    area = 2 * math.pi * R * t
    z = math.pi * R**2 * t  # thin-ring section modulus
    f_ax = case["m_above_kg"] * case["axial_g"] * G0
    m_maxq = case["m_above_kg"] * case["lat_g"] * G0 * case["arm_m"]
    f_entry = case["m_above_kg"] * case["entry_g"] * G0
    m_entry = case["m_above_kg"] * case["entry_lat_g"] * G0 * case["arm_m"]
    sig_launch = f_ax / area + m_maxq / z
    sig_entry = f_entry / area + m_entry / z
    sig = max(sig_launch, sig_entry)
    return {
        "wall_t_mm": round(t * 1000, 1),
        "axial_launch_MN": round(f_ax / 1e6, 3),
        "maxq_moment_MNm": round(m_maxq / 1e6, 3),
        "entry_axial_MN": round(f_entry / 1e6, 3),
        "entry_moment_MNm": round(m_entry / 1e6, 3),
        "nominal_launch_MPa": round(sig_launch / 1e6, 2),
        "nominal_entry_MPa": round(sig_entry / 1e6, 2),
        "governing_nominal_MPa": round(sig / 1e6, 2),
        "governing": "launch+Max-Q" if sig_launch >= sig_entry else "belly-entry",
    }

stress = {}
for name, case in CASES.items():
    base = ring_stress(case)
    shapes = {}
    for shape, kt in KT.items():
        k = kt[name]
        peak = base["governing_nominal_MPa"] * k
        shapes[shape] = {
            "Kt_assumed": k,
            "peak_MPa": round(peak, 1),
            "static_notch_SF": round(YIELD / peak, 2),
            "fatigue_notch_SF": round(ENDURANCE / peak, 2),
        }
    stress[name] = {"loads": base, "shapes": shapes}

# Twist geometry. Unlock twist 3 to 10 deg.
twist = {}
for deg in (3.0, 6.0, 10.0):
    arc = R * math.radians(deg)
    twist[f"{deg:.0f}_deg"] = {"arc_travel_m": round(arc, 3), "arc_travel_mm": round(arc * 1000, 1)}

# Axial push-in stroke equals lug engagement height.
stroke = {"worst_mm": 80.0, "middle_mm": 55.0, "best_mm": 40.0}

# Chevron self-centering axial preload on twist.
# A wedge flank angle draws the faces together. Preload fraction of the
# circumferential twist force is tan(flank). First-order only.
chevron_preload = {}
for flank_deg, label in ((12.0, "shallow"), (20.0, "middle"), (28.0, "steep")):
    chevron_preload[label] = {
        "flank_deg": flank_deg,
        "axial_preload_per_unit_twist_force": round(math.tan(math.radians(flank_deg)), 3),
    }

# Mass model, one joint, kg. Density 2700 kg/m3 aluminum-lithium assumed.
RHO = 2700.0

def ring_mass(radial_m, thick_m, count=1):
    # annular flange: pi*((R+w)^2 - R^2)*t
    vol = math.pi * ((R + radial_m)**2 - R**2) * thick_m
    return count * vol * RHO

bolted = {
    "worst": ring_mass(0.16, 0.022, 2) + 220 * 0.35,
    "middle": ring_mass(0.13, 0.018, 2) + 180 * 0.28,
    "best": ring_mass(0.10, 0.014, 2) + 144 * 0.22,
}
# Twist rings: two mating rings plus lugs. Lug volume depends on shape.
# 48 lugs around the circumference.
N_LUG = 48

def lug_mass(shape, case):
    # bounding lug volume, m3
    if shape == "T_90":
        v = 0.090 * 0.070 * 0.028
    elif shape == "chevron_wedge":
        v = 0.085 * 0.060 * 0.024 * 0.72  # tapered, less material
    else:
        v = 0.080 * 0.055 * 0.026 * 0.85  # rounded bulb, necked
    scale = {"worst": 1.15, "middle": 1.0, "best": 0.85}[case]
    return N_LUG * v * scale * RHO

twist_ring = {}
for case, flange_w, flange_t in (("worst", 0.14, 0.020), ("middle", 0.11, 0.016), ("best", 0.09, 0.013)):
    base = ring_mass(flange_w, flange_t, 2)
    twist_ring[case] = {}
    for shape in KT:
        lugs = lug_mass(shape, case)
        latch = {"worst": 28.0, "middle": 18.0, "best": 12.0}[case]
        seal = {"worst": 16.0, "middle": 11.0, "best": 7.0}[case]
        total = base + lugs + latch + seal
        twist_ring[case][shape] = {
            "two_rings_kg": round(base, 1),
            "lugs_kg": round(lugs, 1),
            "secondary_latch_kg": latch,
            "seam_lip_seal_purge_hardware_kg": seal,
            "joint_total_kg": round(total, 1),
            "bolted_flange_baseline_kg": round(bolted[case], 1),
            "mass_delta_vs_bolted_kg": round(total - bolted[case], 1),
        }

# Latch lock: anti-rotation. Holding torque from circumferential component.
# Assume latch shear capacity.
latch = {
    "worst": {"count": 2, "each_shear_kN": 80.0, "anti_rotation_torque_kNm": round(2 * 80.0 * R, 1)},
    "middle": {"count": 3, "each_shear_kN": 120.0, "anti_rotation_torque_kNm": round(3 * 120.0 * R, 1)},
    "best": {"count": 4, "each_shear_kN": 160.0, "anti_rotation_torque_kNm": round(4 * 160.0 * R, 1)},
}
latch_note = "Redundant secondary latch locks rotation after the twist engages. Emergency standalone latch-release mode uses the latch alone, without a twist, for quick separation and connection. Capacities are assumed, not tested."

# Seam purge, reuse choked-slot idea at ring seam.
purge = {}
for name, gap_mm, dp in (("worst", 1.0, 4000.0), ("middle", 0.4, 2500.0), ("best", 0.15, 1500.0)):
    gap = gap_mm / 1000.0
    area = CIRC * gap
    # nitrogen-like, choked estimate mdot = A*P/sqrt(T) * const
    # Use a simple orifice: mdot = Cd * A * sqrt(2*rho*dp), rho~1.2
    mdot = 0.65 * area * math.sqrt(2 * 1.2 * dp)
    purge[name] = {
        "residual_gap_mm": gap_mm,
        "purge_dp_Pa": dp,
        "slot_area_m2": round(area, 4),
        "mdot_kg_s": round(mdot, 3),
        "purge_gas_12min_kg": round(mdot * 720, 1),
    }

# Pods. Cylinder diameter 9 m. Full disk = full cylinder length; partial disk = sector or shorter length.
pods = {}
defs = {
    "crew_extra_safety": {"L_full_m": 6.0, "L_partial_m": 3.0, "fit_density": 80.0, "note": "crew or extra safety; may be one room or partitioned"},
    "fuel_propellant": {"L_full_m": 8.0, "L_partial_m": 4.0, "fit_density": 0.0, "note": "propellant pod; interior is tank volume, not living rooms"},
    "cargo": {"L_full_m": 7.0, "L_partial_m": 3.5, "fit_density": 120.0, "note": "cargo"},
    "construction_surface_base": {"L_full_m": 7.0, "L_partial_m": 3.5, "fit_density": 150.0, "note": "construction or surface-base equipment"},
}
AREA = math.pi * R**2
for name, d in defs.items():
    full_v = AREA * d["L_full_m"]
    part_v = AREA * d["L_partial_m"] * 0.5  # partial disk taken as half-length sector equivalent? 
    # Better: partial = half circumference sector of the full length, i.e. half the disk.
    part_v = 0.5 * AREA * d["L_full_m"]
    pods[name] = {
        "full_cylinder_volume_m3": round(full_v, 1),
        "partial_half_disk_volume_m3": round(part_v, 1),
        "usable_fraction_assumed": 0.82,
        "full_usable_m3": round(0.82 * full_v, 1),
        "partial_usable_m3": round(0.82 * part_v, 1),
        "note": d["note"],
    }

# Interiors from : whole space, one room or more.
interiors = {
    "single_room_full_volume": "partitions omitted; usable volume is the full usable cylinder or partial disk",
    "multi_room": {
        "partition_count_example": 3,
        "partition_mass_kg_each_assumed": 180.0,
        "partition_mass_total_kg": 540.0,
        "volume_lost_fraction_assumed": 0.04,
        "roles": ["galley or kitchen", "living quarters", "recreation or play quarters", "robotics bay", "medical bay", "safety or crew", "fuel", "cargo", "construction"],
    },
}

tiers = {
    "Tier_C": "bolted or latch-only quick connect option, T or simple lug, one full cylinder pod, single-room interior, throw-away or reusable latch",
    "Tier_M": "chevron twist ring plus secondary latch, full or partial disk pod, multi-room option, overlapping seam lip and purge",
    "Tier_P": "rounded or flat block-bulb lugs plus redundant latch, interchangeable crew/safety, fuel, cargo, and construction pods, multi-room fitted interiors, sealed purged seam",
}

out = {
    "honesty": "First-order modeled mechanics only. Not FEA, not a coupon test, and not flight-tested. Kt values are assumed notch factors inside the stated comparison bands. Loads, wall thickness, allowables, and masses are assumed cases.",
    "ring_diameter_m": D,
    "circumference_m": round(CIRC, 3),
    "assumed_allowables_MPa": {"yield": YIELD, "endurance": ENDURANCE},
    "kt_bands": {k: v["range"] for k, v in KT.items()},
    "stress": stress,
    "twist_angle": twist,
    "axial_push_in_stroke_mm": stroke,
    "chevron_self_centering_preload": chevron_preload,
    "joint_mass": twist_ring,
    "latch_lock": latch,
    "latch_note": latch_note,
    "ring_seam_purge": purge,
    "pod_volumes": pods,
    "interiors_": interiors,
    "tiers": tiers,
}
jp = os.path.join(OUT, "BENCHMARK-BUNDLE11-INTERLOCK.json")
json.dump(out, open(jp, "w"), indent=1)
os.chmod(jp, 0o600)

lines = ["# Bundle 11 Part II — first-order interlock and quick-drop pod model", "", out["honesty"], ""]
lines.append(f"Ring diameter {D} m, circumference {CIRC:.3f} m.")
lines.append("")
lines.append("## Governing nominal stress and notch results")
for name in ("worst", "middle", "best"):
    b = stress[name]["loads"]
    lines.append(f"### {name}")
    lines.append(f"- Governing nominal stress: {b['governing_nominal_MPa']} MPa ({b['governing']}); launch+Max-Q {b['nominal_launch_MPa']} MPa; belly-entry {b['nominal_entry_MPa']} MPa.")
    for shape in KT:
        s = stress[name]["shapes"][shape]
        lines.append(f"- {shape}: Kt {s['Kt_assumed']}, peak {s['peak_MPa']} MPa, static notch SF {s['static_notch_SF']}, fatigue notch SF {s['fatigue_notch_SF']}.")
    lines.append("")
lines.append("## Twist, stroke, latch, purge")
for k, v in twist.items():
    lines.append(f"- Twist {k}: arc travel {v['arc_travel_mm']} mm.")
lines.append(f"- Axial push-in stroke: worst {stroke['worst_mm']} mm, middle {stroke['middle_mm']} mm, best {stroke['best_mm']} mm.")
for k, v in chevron_preload.items():
    lines.append(f"- Chevron flank {v['flank_deg']} deg ({k}): axial preload / twist force = {v['axial_preload_per_unit_twist_force']}.")
for name in ("worst", "middle", "best"):
    L = latch[name]
    lines.append(f"- Latch {name}: {L['count']} latches x {L['each_shear_kN']} kN, anti-rotation torque {L['anti_rotation_torque_kNm']} kN·m.")
lines.append(latch_note)
for name, v in purge.items():
    lines.append(f"- Seam purge {name}: gap {v['residual_gap_mm']} mm, {v['mdot_kg_s']} kg/s, {v['purge_gas_12min_kg']} kg over 12 min.")
lines.append("")
lines.append("## Joint mass versus bolted flange")
for case in ("worst", "middle", "best"):
    for shape in KT:
        m = twist_ring[case][shape]
        lines.append(f"- {case} {shape}: joint {m['joint_total_kg']} kg vs bolted {m['bolted_flange_baseline_kg']} kg, delta {m['mass_delta_vs_bolted_kg']} kg.")
lines.append("")
lines.append("## Pod volumes")
for name, v in pods.items():
    lines.append(f"- {name}: full usable {v['full_usable_m3']} m3 of {v['full_cylinder_volume_m3']} m3; partial half-disk usable {v['partial_usable_m3']} m3. {v['note']}")
lines.append("Interiors may use the whole space as one room or as more than one room, stocked as galley/kitchen, living quarters, recreation/play quarters, robotics bay, medical bay, safety/crew, fuel, cargo, or construction. Example three partitions: about 540 kg and about 4% volume loss, assumed.")
lines.append("")
lines.append("## Tiers")
for k, v in tiers.items():
    lines.append(f"- {k}: {v}")
mp = os.path.join(OUT, "BENCHMARK-BUNDLE11-INTERLOCK.md")
open(mp, "w").write(chr(10).join(lines) + chr(10))
os.chmod(mp, 0o600)
print(open(mp).read())
