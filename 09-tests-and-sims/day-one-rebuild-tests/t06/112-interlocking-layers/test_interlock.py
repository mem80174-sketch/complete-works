"""Meteorite-style interlocking layers: joint model.
Panel: 1 m x 1 m aluminium sandwich, 1 mm faces, 20 mm core. Load: 10 kN in-plane shear per metre of joint and 5 kN/m pull-apart (assumed design load, swept).
Joint options: crossing raised lamellae in 2, 3 or 4 sets (the structure version), one-direction tongue and groove, dovetail strips, bolts, structural adhesive."""
import numpy as np, json, math

# aluminium 6061-T6 public properties
SY = 240e6; SU = 290e6; TAU = 0.577 * SY; E = 68.9e9; RHO = 2700.0
LOAD_SHEAR = 10e3   # N per m of panel width
LOAD_PULL = 5e3     # N per m2
PANEL = 1.0

def directional_ratio(nsets):
    """Smallest over largest resistance to sliding over all directions, resistance = sum |sin(theta - alpha_i)| plus friction ignored."""
    al = [i * math.pi / nsets for i in range(nsets)]
    th = np.linspace(0, math.pi, 3601)
    R = np.array([sum(abs(math.sin(t - a)) for a in al) for t in th])
    return float(R.min / R.max), float(R.min)

def lamella_joint(nsets, pitch=0.020, w=0.004, h=0.003, clearance=0.05e-3, mu=0.3, snap=True, lip=0.0005):
    """Capacity per m2 of joint.
    Sliding: lamella flanks bear. Length of lamella of one set per m2 = 1/pitch. Each set resists the component of sliding normal to it.
    Capacity in direction theta: sum over sets of (flank bearing capacity) * |sin(theta-alpha)| ; flank bearing on one flank of height h.
    Root shear of lamella: width w.
    Pull-apart: snap lips on lamella flanks, lip depth 'lip', shear of lip."""
    L_per_set = 1.0 / pitch
    bearing = L_per_set * h * SY * 1.5      # bearing allowable ~1.5 Sy
    root = L_per_set * w * TAU
    per_set = min(bearing, root)
    ratio, rmin = directional_ratio(nsets)
    # worst direction capacity = per_set * rmin (sum of |sin| in worst direction)
    slide = per_set * rmin
    # pull-apart: lips on both flanks, shear plane at lip root ~ lip depth; lip length = lamella length
    if snap:
        pull = nsets * L_per_set * 2 * lip * TAU * 0.5   # 0.5 accounts for lip bending / partial engagement (assumed)
    else:
        pull = 0.0
    # added mass: lamellae sit in grooves cut into the mating layer, so mass added = lamella volume only if the layer is thickened.
    # If grooves are cut into the face, no mass is added but the face is thinned. Count lamella volume as added thickness on the face.
    vol = nsets * L_per_set * w * h
    mass_added = vol * RHO
    # slip before engagement: clearance on each flank
    return dict(slide_kN_per_m2=slide / 1e3, pull_kN_per_m2=pull / 1e3, mass_added_kg_m2=mass_added, dir_ratio=ratio,
                slip_mm=clearance * 1e3, per_set_kN=per_set / 1e3)

def tongue_groove(pitch=0.020, w=0.004, h=0.003):
    L = 1.0 / pitch
    per = min(L * h * SY * 1.5, L * w * TAU)
    return dict(slide_across_kN_per_m2=per / 1e3, slide_along_kN_per_m2=0.0, mass_added_kg_m2=L * w * h * RHO)

def bolts(spacing=0.150, d=0.006):
    n = (1 / spacing) ** 2
    shear = n * math.pi * d ** 2 / 4 * 0.577 * 310e6   # steel bolt, 310 MPa tensile? use 310 as Su? shear 0.577 Su
    pull = n * math.pi * d ** 2 / 4 * 0.75 * 310e6
    mass = n * (math.pi * d ** 2 / 4 * 0.020 * 7850 + 0.004)  # bolt + nut/insert
    holes_area = n * math.pi * d ** 2 / 4
    return dict(slide_kN_per_m2=shear, pull_kN_per_m2=pull, mass_added_kg_m2=mass, count_per_m2=n, assembly_ops=n)

def adhesive(tau_adh=15.0, t=0.2e-3, rho=1200):
    return dict(slide_kN_per_m2=tau_adh * 1e3, pull_kN_per_m2=tau_adh * 1e3 * 0.5, mass_added_kg_m2=t * rho, cure_h=24)

res = {}
res["directional_ratio"] = {n: directional_ratio(n) for n in [1, 2, 3, 4, 6]}
res["lamella"] = {n: lamella_joint(n) for n in [2, 3, 4]}
res["lamella_no_snap"] = {n: lamella_joint(n, snap=False) for n in [3, 4]}
res["tongue_groove_one_set"] = tongue_groove
res["bolts"] = {s: bolts(s) for s in [0.10, 0.15, 0.20]}
res["adhesive"] = adhesive
# dovetail strips: two sets? dovetail locks pull-apart and sliding across the strip, slides along it unless pinned.
dv = tongue_groove
dv["pull_kN_per_m2"] = dv["slide_across_kN_per_m2"] * 0.6
res["dovetail_strips_one_direction"] = dv

# pitch sweep for 3 sets
res["pitch_sweep_3sets"] = {p: lamella_joint(3, pitch=p) for p in [0.010, 0.020, 0.040]}
# clearance sweep: slip
res["clearance_sweep_slip_mm"] = {c: c for c in [0.02, 0.05, 0.1, 0.2]}

# ---- bending: sandwich panel, 1 m span, simply supported, partial composite action from joint slip
def sandwich_D(tf=0.001, c=0.020, Ef=70e9, Gc=150e6):
    d = c + tf
    D = Ef * tf * d ** 2 / 2
    S = Gc * d ** 2 / c
    return D, S

def panel_deflection(P=1000.0, L=1.0, slip_factor=1.0):
    """Central point load on a square panel approximated as a beam of unit width. slip_factor multiplies core shear stiffness."""
    D, S = sandwich_D
    return P * L ** 3 / (48 * D) + P * L / (4 * S * slip_factor)

# faces bonded: slip_factor 1. Interlocked layers: joint between face and core or between stacked layers.
# If the joint slips by clearance before engaging, extra deflection ~ slip * geometry. Model: a shear slip s at the interface
# gives extra rotation; for a beam, extra deflection ~ s * L / (2 * d) * d? Use: interface slip delta_s causes deflection ~ delta_s * L / (2 * h) for h = distance between faces.
def slip_deflection(slip, L=1.0, h=0.021):
    return slip * L / (2 * h)

D, S = sandwich_D
base_defl = panel_deflection
res["bending"] = dict(D_Nm=D, bonded_deflection_mm=base_defl * 1e3,
                      with_slip={c: dict(extra_mm=slip_deflection(c * 1e-3) * 1e3, total_mm=(base_defl + slip_deflection(c * 1e-3)) * 1e3,
                                         ratio=(base_defl + slip_deflection(c * 1e-3)) / base_defl) for c in [0.02, 0.05, 0.1, 0.2]})
# solid plate of equal mass to sandwich
# sandwich mass: 2 faces 1 mm + core ~ 50 kg/m3 * 0.02
m_sand = 2 * 0.001 * RHO + 50 * 0.02
t_solid = m_sand / RHO
D_solid = E * 1e6 * t_solid ** 3 / 12
res["bending"]["sandwich_mass_kg_m2"] = m_sand
res["bending"]["solid_equal_mass_D_ratio"] = D / D_solid

# hexcomb mounting version: 2 mm faces, 80 mm core vs thick plate
tf, c = 0.002, 0.080
d = c + tf
D_hex = 70e9 * tf * d ** 2 / 2
m_hex = 2 * tf * RHO + 50 * c
t_eq = m_hex / RHO
D_plate = 70e9 * t_eq ** 3 / 12
res["hexcomb_mount"] = dict(D_hex=D_hex, mass_hex=m_hex, equal_mass_plate_t_mm=t_eq * 1e3, D_plate=D_plate, ratio=D_hex / D_plate,
                            steel_stiffened_note="stiffened plate comparison needs section; ratio to equal-mass flat plate only")

# push-and-twist ring: n lugs around circumference, compare with bolted flange
def twist_ring(Dm=0.5, n=8, lug_w=0.030, lug_h=0.010, lug_t=0.006):
    # axial pull-apart carried by lug shear: each lug shear area lug_w * lug_t
    pull = n * lug_w * lug_t * TAU
    # torque to unlock: friction under axial preload plus caret ramp; not locking against rotation unless secondary latch
    return dict(pull_kN=pull, n=n)
def bolted_flange(Dm=0.5, n=16, d=0.008):
    pull = n * math.pi * d ** 2 / 4 * 0.75 * 310e6
    return dict(pull_kN=pull, n=n, ops=n)
res["push_twist_ring"] = dict(ring=twist_ring, bolted=bolted_flange, twist_ring_16=twist_ring(n=16))

json.dump(res, open("results.json", "w"), indent=1, default=float)
print(json.dumps(res, indent=1, default=float))
