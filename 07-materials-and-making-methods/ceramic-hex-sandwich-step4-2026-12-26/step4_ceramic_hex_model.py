#!/usr/bin/env python3
"""
First-order physics / mechanics model for the Flexible Ceramic-Hex /
Roll-Packed Tube + Braid + Foam (+ GEM/HyperID) Sandwich architecture.
Step 4 check, 2026-12-26. Pointer model only, not test data.

Labels:
  FILED   = number taken from a filed project specification (source named)
  PUB     = typical published engineering value (range), not measured here
  ASSUMED = modelling assumption chosen here, stated so it can be changed
"""
import json, math, os

OUT = os.path.dirname(os.path.abspath(__file__))
FT2_PER_M2 = 10.7639
KG_PER_FT2 = 1.0 / FT2_PER_M2  # kg/m2 -> kg/ft2

R = {}  # results

# ---------------------------------------------------------------- baseline
# FILED MYSTERIUM-BUNDLE-09 (64/235,176) Table 1, 12x12x1/4 in tiles
tile_t = 0.00635  # m
b09 = {
    "TierC": {"kg_tile": 1.62, "cost_WMB": (13.80, 9.85, 6.40), "KIc": 11.8, "air_C": "750-880", "corr_yr": 50},
    "TierM": {"kg_tile": 1.68, "cost_WMB": (19.60, 14.20, 9.90), "KIc": 15.2, "air_C": "1050-1550", "corr_yr": 60},
    "A36":   {"kg_tile": 4.63, "cost_WMB": (15.00, 11.50, 8.50), "KIc": 55.0},
}
for k, v in b09.items():
    v["kg_m2_quarter_in"] = v["kg_tile"] * FT2_PER_M2
    v["rho_kg_m3"] = v["kg_m2_quarter_in"] / tile_t
R["baseline_bundle09"] = b09

rho_C = b09["TierC"]["rho_kg_m3"]
rho_M = b09["TierM"]["rho_kg_m3"]

# ---------------------------------------------------------------- skins
skins = {
    # name: (thickness m, density kg/m3, E GPa, allowable tensile strain, label)
    "Bundle09 Tier C ceramic 3 mm": (0.003, rho_C, 90.0, 0.0010, "rho FILED-derived; E,strain ASSUMED (CMC range 60-120 GPa)"),
    "Bundle09 Tier C ceramic 4 mm": (0.004, rho_C, 90.0, 0.0010, "rho FILED-derived; E,strain ASSUMED"),
    "Bundle09 Tier C ceramic 6.35 mm (filed 1/4 in)": (0.00635, rho_C, 90.0, 0.0010, "rho FILED-derived; E,strain ASSUMED"),
    "Bundle09 Tier M ceramic 4 mm": (0.004, rho_M, 100.0, 0.0010, "rho FILED-derived; E,strain ASSUMED"),
    "E-glass/vinyl-ester laminate 4 mm": (0.004, 1850.0, 20.0, 0.015, "PUB"),
    "E-glass/vinyl-ester laminate 6 mm": (0.006, 1850.0, 20.0, 0.015, "PUB"),
    "5083-H116 marine aluminium 5 mm": (0.005, 2660.0, 70.0, 0.004, "PUB (yield-strain basis ~0.4%)"),
    "A36 steel 6 mm": (0.006, 7850.0, 200.0, 0.00125, "PUB (yield-strain basis ~0.125%)"),
}

cores = {
    # name: (density kg/m3, compressive/plateau strength MPa, shear modulus MPa, label)
    "PVC structural foam 80 kg/m3": (80.0, 1.4, 27.0, "PUB typical"),
    "PVC structural foam 130 kg/m3": (130.0, 3.0, 45.0, "PUB typical"),
    "Foam glass ~130 kg/m3 (PPA-2/PPA-3 filed closed-cell fill)": (130.0, 0.9, 1000.0, "rho,comp from project pykrete comparison table (est.); G ASSUMED brittle"),
    "PET foam 100 kg/m3": (100.0, 1.5, 25.0, "PUB typical"),
    "Braided basalt/SiO2 tube pack + resin, 250 kg/m3 effective": (250.0, 2.5, 40.0, "ASSUMED effective; tube pack density depends on tube wall and spacing"),
    "Braided tube pack + dense foam fill, 300 kg/m3 effective": (300.0, 3.5, 45.0, "ASSUMED effective"),
}

def areal(t, rho):
    return t * rho

# ---------------------------------------------------------------- areal mass
mass_rows = []
for sname, (tf, rhof, Ef, eps, lab) in skins.items():
    mass_rows.append({"skin": sname, "t_mm": tf * 1000, "kg_m2": areal(tf, rhof), "kg_ft2": areal(tf, rhof) * KG_PER_FT2})
R["skin_areal_mass"] = mass_rows

# sandwich builds: outer skin + core (hc) + inner skin
builds = []
def sandwich(name, outer, core, hc, inner, extras_kg_m2=0.0, extra_note=""):
    to, ro = skins[outer][0], skins[outer][1]
    ti, ri = skins[inner][0], skins[inner][1]
    rc = cores[core][0]
    m = to * ro + hc * rc + ti * ri + extras_kg_m2
    extra_t = 0.003 if "GEM" in name else 0.0
    builds.append({
        "build": name, "outer": outer, "core": core, "core_mm": hc * 1000, "inner": inner,
        "extras_kg_m2": extras_kg_m2, "extra_note": extra_note,
        "kg_m2": m, "kg_ft2": m * KG_PER_FT2,
        "total_thickness_mm": (to + hc + ti + extra_t) * 1000,
        "floats_as_slab_in_seawater": m < 1025.0 * (to + hc + ti + extra_t),
        "slab_density_kg_m3": m / (to + hc + ti + extra_t),
    })
    return builds[-1]

C3 = "Bundle09 Tier C ceramic 3 mm"
C4 = "Bundle09 Tier C ceramic 4 mm"
G4 = "E-glass/vinyl-ester laminate 4 mm"
G6 = "E-glass/vinyl-ester laminate 6 mm"
sandwich("S1 Tier C: ceramic hex 3 mm + PVC80 20 mm + glass/VE 4 mm", C3, "PVC structural foam 80 kg/m3", 0.020, G4, 0.6, "adhesive + seam sealant ASSUMED 0.6 kg/m2")
sandwich("S2 Tier C: ceramic hex 4 mm + PVC80 25 mm + glass/VE 4 mm", C4, "PVC structural foam 80 kg/m3", 0.025, G4, 0.6, "adhesive + seam sealant ASSUMED 0.6 kg/m2")
sandwich("S3 Tier M: ceramic hex 4 mm + braided tube pack 30 mm + glass/VE 4 mm", "Bundle09 Tier M ceramic 4 mm", "Braided basalt/SiO2 tube pack + resin, 250 kg/m3 effective", 0.030, G4, 0.8, "adhesive + seams ASSUMED 0.8")
sandwich("S4 Tier M: ceramic hex 4 mm + tube pack+foam 40 mm + glass/VE 6 mm (bow/keel)", "Bundle09 Tier M ceramic 4 mm", "Braided tube pack + dense foam fill, 300 kg/m3 effective", 0.040, G6, 1.0, "adhesive + seams ASSUMED 1.0")
sandwich("S5 Tier C: ceramic hex 4 mm + foam glass 30 mm + glass/VE 4 mm (fire/buoyant)", C4, "Foam glass ~130 kg/m3 (PPA-2/PPA-3 filed closed-cell fill)", 0.030, G4, 0.8, "adhesive + seams ASSUMED 0.8")
sandwich("S6 all-composite baseline: glass/VE 4 mm + PVC80 25 mm + glass/VE 4 mm", G4, "PVC structural foam 80 kg/m3", 0.025, G4, 0.3, "adhesive ASSUMED 0.3")
sandwich("S7 Tier P: ceramic hex 4 mm + tube pack 30 mm + GEM gel interlayer 3 mm + glass/VE 4 mm", "Bundle09 Tier M ceramic 4 mm", "Braided basalt/SiO2 tube pack + resin, 250 kg/m3 effective", 0.030, G4, 0.8 + 0.003 * 1050, "GEM silicone gel 3 mm at ~1050 kg/m3 ASSUMED + seams")
R["sandwich_builds"] = builds

plate_baselines = {
    "A36 steel 6 mm plate": 0.006 * 7850,
    "A36 steel 8 mm plate": 0.008 * 7850,
    "5083 aluminium 5 mm plate": 0.005 * 2660,
    "5083 aluminium 6 mm plate": 0.006 * 2660,
    "Solid glass/VE laminate 10 mm": 0.010 * 1850,
    "Bundle 09 Tier C solid 1/4 in panel (filed)": b09["TierC"]["kg_m2_quarter_in"],
}
R["plate_baselines_kg_m2"] = {k: {"kg_m2": v, "kg_ft2": v * KG_PER_FT2} for k, v in plate_baselines.items()}

# ---------------------------------------------------------------- flexural rigidity
# Task formula (symmetric thin faces): D = E_f * t_f * (h_c + t_f)^2 / 2   [per unit width]
# General asymmetric thin-face formula used as cross-check:
#   d = hc + (t1 + t2)/2 ;  D = (E1 t1 * E2 t2)/(E1 t1 + E2 t2) * d^2
def D_sym(Ef_GPa, tf, hc):
    return Ef_GPa * 1e9 * tf * (hc + tf) ** 2 / 2.0

def D_asym(E1, t1, E2, t2, hc):
    a = E1 * 1e9 * t1
    b = E2 * 1e9 * t2
    d = hc + (t1 + t2) / 2.0
    return a * b / (a + b) * d ** 2

flex = []
for b in builds:
    o = skins[b["outer"]]; i = skins[b["inner"]]
    hc = b["core_mm"] / 1000
    Ds = D_sym(o[2], o[0], hc)
    Da = D_asym(o[2], o[0], i[2], i[0], hc)
    # allowable moment per unit width limited by outer-face allowable strain (curvature kappa = M/D; face strain ~ kappa * d/2)
    d = hc + (o[0] + i[0]) / 2
    M_allow = Da * (2 * o[3] / d)
    flex.append({"build": b["build"], "D_task_formula_sym_Nm": Ds, "D_asymmetric_Nm": Da,
                 "M_allow_outer_face_Nm_per_m": M_allow,
                 "min_radius_outer_face_strain_m": d / (2 * o[3])})
# monolithic plate baselines D = E t^3 / 12
for name, E, t in [("A36 steel 6 mm plate", 200, 0.006), ("A36 steel 8 mm plate", 200, 0.008),
                   ("5083 aluminium 6 mm plate", 70, 0.006), ("Solid glass/VE laminate 10 mm", 20, 0.010),
                   ("Bundle 09 Tier C solid 6.35 mm", 90, 0.00635)]:
    flex.append({"build": name, "D_monolithic_Nm": E * 1e9 * t ** 3 / 12})
R["flexural_rigidity"] = flex

# ---------------------------------------------------------------- hex seam articulation radius
# Rigid hex tile, across-flats width w. Seam gap g. Sealant allowable tensile strain eps_s.
# Joint rotation limited by opening at the outer edge of the seam: theta ~ eps_s * g / t_tile (rad).
# R_min ~ pitch / theta, pitch = w + g. Also geometric lip contact limit if seam closes on compression side.
artic = []
for w_mm in (50, 100, 150, 300):
    for g_mm in (3, 5, 8):
        for t_mm in (3, 4, 6.35):
            for eps_s, sname in ((0.25, "polysulfide/PU sealant 25% movement (PUB typical)"),):
                w = w_mm / 1000; g = g_mm / 1000; t = t_mm / 1000
                theta = eps_s * g / t
                Rmin = (w + g) / theta
                artic.append({"hex_across_flats_mm": w_mm, "seam_gap_mm": g_mm, "tile_t_mm": t_mm,
                              "sealant": sname, "joint_rotation_deg": math.degrees(theta), "R_min_m": Rmin})
R["hex_articulation"] = artic

# ---------------------------------------------------------------- impact / crush energy
# Energy per area = plateau stress * densification strain * crushable thickness.
def crush_energy_kJ_m2(sigma_MPa, thickness_m, dens_strain):
    return sigma_MPa * 1e6 * dens_strain * thickness_m / 1000.0

impact = []
for cname, hc in [("PVC structural foam 80 kg/m3", 0.025), ("PVC structural foam 130 kg/m3", 0.025),
                  ("PET foam 100 kg/m3", 0.025),
                  ("Braided basalt/SiO2 tube pack + resin, 250 kg/m3 effective", 0.030),
                  ("Braided tube pack + dense foam fill, 300 kg/m3 effective", 0.040)]:
    sig = cores[cname][1]
    for ds in (0.5, 0.6, 0.7):
        impact.append({"core": cname, "thickness_mm": hc * 1000, "plateau_MPa": sig, "densification_strain": ds,
                       "energy_kJ_m2": crush_energy_kJ_m2(sig, hc, ds)})
# foam glass: brittle, crushes by fracture; use compressive strength * 0.5 strain as rough upper pointer, flag brittle
impact.append({"core": "Foam glass ~130 kg/m3 (brittle crush, pointer only)", "thickness_mm": 30, "plateau_MPa": 0.9,
               "densification_strain": 0.5, "energy_kJ_m2": crush_energy_kJ_m2(0.9, 0.030, 0.5),
               "note": "Foam glass fails by progressive brittle crushing; real absorbed energy is lower and scattered"})
# ceramic face local puncture: filed drop-impact survival of 1/4 in Tier C panel 42-88 J (FILED). Thin 3-4 mm skin lower; not filed.
R["impact_crush"] = impact
R["filed_drop_impact_quarter_in_tierC_J"] = [42, 88]

# local contact: ceramic tile bending over a soft core. Peak force limited by core crush.
# Tile behaves as plate on elastic/crushing foundation; a hard point load punches through if
# contact pressure exceeds ceramic flexural capacity. Pointer: compare core plateau vs steel yield.
R["impact_note"] = ("Ceramic face spreads a point load only while it stays intact; over a soft foam core the tile bends and "
                    "can crack in tension on its back face at modest point loads. Braided tube pack raises local support. "
                    "No filed point-load data exists for 3-4 mm skins; filed 42-88 J is for the 1/4 in solid Tier C panel.")

# ---------------------------------------------------------------- buoyancy / watertightness
buoy = []
for b in builds:
    buoy.append({"build": b["build"], "slab_density_kg_m3": b["slab_density_kg_m3"],
                 "floats_as_slab": b["floats_as_slab_in_seawater"],
                 "net_buoyancy_kg_per_m2_if_submerged_slab": 1025.0 * (b["total_thickness_mm"] / 1000) - b["kg_m2"]})
R["buoyancy"] = buoy
R["buoyancy_note"] = ("A hull floats because of enclosed volume, not because the skin floats. Slab buoyancy only matters for "
                      "flooded compartments / reserve buoyancy fill. Closed-cell cores (PVC, PET, foam glass, sealed tubes) keep "
                      "water out of the core IF seams and edges stay sealed; an open puncture that reaches the core lets water in "
                      "through seam or edge paths. Roll-packed tubes localize a puncture only if each tube is sealed at its ends.")

# ---------------------------------------------------------------- fire / thermal barrier
# 1-D transient conduction, explicit finite difference, outer face held at hot temperature.
def fire_time_minutes(layers, T_hot, T_limit_back, h_back=10.0, T_amb=20.0, t_max_s=3600):
    # layers: list of (thickness m, k W/mK, rho, cp)
    dx_target = 0.0005
    cells = []
    for (L, k, rho, cp) in layers:
        n = max(2, int(round(L / dx_target)))
        dx = L / n
        for _ in range(n):
            cells.append([dx, k, rho * cp])
    T = [T_amb] * len(cells)
    # stability
    alpha_max = max(k / rc for (_, k, rc) in [(c[0], c[1], c[2]) for c in cells])
    dx_min = min(c[0] for c in cells)
    dt = 0.4 * dx_min ** 2 / alpha_max
    t = 0.0
    while t < t_max_s:
        newT = T[:]
        # outer boundary: face at T_hot (furnace-like exposure)
        for j in range(len(cells)):
            dxj, kj, rcj = cells[j]
            # left neighbour
            if j == 0:
                q_left = kj * (T_hot - T[j]) / (dxj / 2)
            else:
                dxp, kp, _ = cells[j - 1]
                kint = (dxj + dxp) / (dxj / kj + dxp / kp)
                q_left = kint * (T[j - 1] - T[j]) / ((dxj + dxp) / 2)
            if j == len(cells) - 1:
                q_right = -h_back * (T[j] - T_amb)
            else:
                dxn, kn, _ = cells[j + 1]
                kint = (dxj + dxn) / (dxj / kj + dxn / kn)
                q_right = kint * (T[j + 1] - T[j]) / ((dxj + dxn) / 2)
            newT[j] = T[j] + dt * (q_left + q_right) / (rcj * dxj)
        T = newT
        t += dt
        if T[-1] >= T_limit_back:
            return t / 60.0
    return None

cer = (1.5, 2700, 900)     # k ASSUMED 1.5 W/mK for basalt/alumina CMC (range ~1-3)
pvc = (0.035, 80, 1400)    # PUB
fglass = (0.050, 130, 840) # PUB foam glass
glass = (0.30, 1850, 1000) # PUB
tube = (0.08, 250, 1000)   # ASSUMED resin-rich tube pack
steel = (50.0, 7850, 470)
alum = (120.0, 2660, 900)

fire_cases = []
for label, layers in [
    ("ceramic 4 mm + PVC80 25 mm + glass 4 mm", [(0.004, *cer), (0.025, *pvc), (0.004, *glass)]),
    ("ceramic 4 mm + foam glass 30 mm + glass 4 mm", [(0.004, *cer), (0.030, *fglass), (0.004, *glass)]),
    ("ceramic 4 mm + tube pack 30 mm + glass 4 mm", [(0.004, *cer), (0.030, *tube), (0.004, *glass)]),
    ("ceramic 6.35 mm solid Tier C (filed thickness)", [(0.00635, *cer)]),
    ("glass/VE 4 mm + PVC80 25 mm + glass 4 mm (no ceramic)", [(0.004, *glass), (0.025, *pvc), (0.004, *glass)]),
    ("A36 steel 6 mm", [(0.006, *steel)]),
    ("5083 aluminium 6 mm", [(0.006, *alum)]),
]:
    row = {"build": label}
    for T_hot in (800, 1000):
        for Tlim, lname in ((120, "back_120C_resin_softening"), (200, "back_200C")):
            m = fire_time_minutes(layers, T_hot, Tlim)
            row[f"{T_hot}C_{lname}_min"] = None if m is None else round(m, 1)
    fire_cases.append(row)
R["fire_barrier"] = fire_cases

def steady_back(layers, T_hot, h_back, T_amb=20.0):
    Rth = sum(L / k for (L, k, rho, cp) in layers) + 1.0 / h_back
    return T_amb + (T_hot - T_amb) * (1.0 / h_back) / Rth

fire_sets = {
    "ceramic 4 mm + PVC80 25 mm + glass 4 mm": [(0.004, *cer), (0.025, *pvc), (0.004, *glass)],
    "ceramic 4 mm + foam glass 30 mm + glass 4 mm": [(0.004, *cer), (0.030, *fglass), (0.004, *glass)],
    "ceramic 4 mm + tube pack 30 mm + glass 4 mm": [(0.004, *cer), (0.030, *tube), (0.004, *glass)],
    "ceramic 6.35 mm solid Tier C (filed thickness)": [(0.00635, *cer)],
    "glass/VE 4 mm + PVC80 25 mm + glass 4 mm (no ceramic; outer glass burns, pointer only)": [(0.004, *glass), (0.025, *pvc), (0.004, *glass)],
    "A36 steel 6 mm": [(0.006, *steel)],
    "5083 aluminium 6 mm": [(0.006, *alum)],
}
steady = []
for label, layers in fire_sets.items():
    row = {"build": label}
    for T_hot in (800, 1000):
        row[f"steady_back_C_{T_hot}C_open_air_h10"] = round(steady_back(layers, T_hot, 10.0), 0)
        row[f"steady_back_C_{T_hot}C_enclosed_h2"] = round(steady_back(layers, T_hot, 2.0), 0)
    # enclosed battery-box style: back side poorly cooled, 60 min horizon
    for Tlim in (120, 200):
        m = fire_time_minutes(layers, 800, Tlim, h_back=2.0, t_max_s=3600)
        row[f"800C_enclosed_back_{Tlim}C_min"] = None if m is None else round(m, 1)
    steady.append(row)
R["fire_steady_and_enclosed"] = steady
R["fire_note"] = ("Conduction-only pointer. Polymer resin/foam behind the ceramic decomposes around 300-400 C and the "
                  "bond line fails earlier; the ceramic face itself survives 750-1550 C (FILED) but does not stop heat flow "
                  "quickly because CMC conductivity (~1-3 W/mK ASSUMED) is far above foam. Seams between hex tiles are the "
                  "weak path: elastomer sealant burns, so a fire-rated seam needs an intumescent or ceramic-fibre joint.")

# ---------------------------------------------------------------- bond line thermal shear
# Differential free expansion between ceramic face and composite backing over dT, restrained by adhesive of thickness ta, shear modulus Ga.
# Shear-lag: tau_max ~ dEps * sqrt(Ga * K / ta) where K = 1/(1/(E1 t1) + 1/(E2 t2))
def bond_shear_MPa(a1, E1, t1, a2, E2, t2, dT, Ga_MPa, ta_mm):
    dEps = abs(a1 - a2) * dT
    K = 1.0 / (1.0 / (E1 * 1e9 * t1) + 1.0 / (E2 * 1e9 * t2))
    tau = dEps * math.sqrt(Ga_MPa * 1e6 * K / (ta_mm / 1000))
    return dEps, tau / 1e6

bond = []
CTE_cer = 6.0e-6     # ASSUMED basalt/alumina CMC
CTE_glass = 12.0e-6  # PUB in-plane glass/VE ~10-14e-6
CTE_steel = 12e-6
for label, dT in [("marine/auto -40 to +80 C (dT 60 from 20 C cure)", 60), ("marine/auto full swing 120", 120),
                  ("aerospace -55 to +150 C (dT 130 from 20 C)", 130), ("aerospace full swing 205", 205)]:
    for Ga, ta, adh in ((1.0, 0.5, "toughened flexible adhesive Ga 1 MPa, 0.5 mm"), (300.0, 0.3, "stiff epoxy Ga 300 MPa, 0.3 mm")):
        dEps, tau = bond_shear_MPa(CTE_cer, 90, 0.004, CTE_glass, 20, 0.004, dT, Ga, ta)
        bond.append({"case": label, "adhesive": adh, "delta_strain": dEps, "edge_shear_MPa_infinite_panel": tau})
R["bond_thermal_shear"] = bond
R["bond_note"] = ("Infinite-panel shear-lag upper bound at the tile edge. Real hex tiles are small (50-300 mm), so edge shear "
                  "is lower than this bound, roughly scaled by tanh(beta*L/2). Flexible adhesive (low Ga) cuts shear stress "
                  "strongly; stiff epoxy drives high edge shear. Typical structural adhesive lap-shear strength ~10-25 MPa (PUB), "
                  "but fatigue and moisture reduce allowable values.")

# tile length effect
beta_rows = []
for L_mm in (50, 100, 150, 300):
    for Ga, ta in ((1.0, 0.5), (300.0, 0.3)):
        K = 1.0 / (1.0 / (90e9 * 0.004) + 1.0 / (20e9 * 0.004))
        beta = math.sqrt(Ga * 1e6 / (ta / 1000) * (1.0 / (90e9 * 0.004) + 1.0 / (20e9 * 0.004)))
        factor = math.tanh(beta * (L_mm / 1000) / 2)
        beta_rows.append({"tile_mm": L_mm, "Ga_MPa": Ga, "edge_factor_vs_infinite": factor})
R["bond_tile_size_factor"] = beta_rows

# ---------------------------------------------------------------- seam drag
# Skin-friction drag penalty from seam step height. Rough estimate: seams act like distributed roughness.
# Use a simple relative roughness pointer: allowable step for hydraulically smooth ~ 100*nu/U.
drag = []
for U in (3, 6, 10, 15):  # m/s (~6, 12, 19, 29 knots)
    nu = 1.19e-6
    k_smooth = 100 * nu / U
    drag.append({"speed_m_s": U, "speed_knots": U * 1.94384, "hydraulically_smooth_roughness_mm": k_smooth * 1000})
R["seam_drag_smooth_limit"] = drag
R["seam_drag_note"] = ("Recessed, flush-faired seams below ~0.05-0.1 mm step keep added drag small at boat speeds; proud seams "
                       "or missing sealant act as roughness and also collect fouling. Biofouling on soft sealant is typically worse "
                       "than on a hard glazed ceramic face, so seam lines may foul first.")

# ---------------------------------------------------------------- cost
# FILED per 1 ft2 at 1/4 in. Thin skins scaled by thickness (material only) - ASSUMED linear.
cost = {}
for tier in ("TierC", "TierM"):
    W, M, B = b09[tier]["cost_WMB"]
    cost[tier] = {}
    for t_mm in (3, 4, 6.35):
        f = t_mm / 6.35
        cost[tier][f"{t_mm}mm_skin_$/ft2_WMB"] = [round(W * f, 2), round(M * f, 2), round(B * f, 2)]
# core and backing costs: ASSUMED market ranges, material only, not installed
core_cost = {
    "PVC foam 80 kg/m3, 25 mm ($/ft2)": (3.0, 2.0, 1.2),
    "braided basalt tube pack + resin 30 mm ($/ft2) ASSUMED": (9.0, 6.0, 4.0),
    "foam glass 30 mm ($/ft2) ASSUMED": (4.0, 3.0, 2.0),
    "glass/VE inner skin 4 mm ($/ft2) ASSUMED": (4.0, 3.0, 2.0),
    "adhesive + seam sealant ($/ft2) ASSUMED": (3.0, 2.0, 1.2),
}
base_cost = {
    "A36 steel 1/4 in (FILED Table 1) $/ft2 W/M/B": (15.00, 11.50, 8.50),
    "5083 aluminium 6 mm $/ft2 W/M/B ASSUMED": (22.0, 16.0, 12.0),
    "glass/VE sandwich 4+25+4 $/ft2 W/M/B ASSUMED": (14.0, 10.0, 7.0),
}
def add(*triples):
    return [round(sum(t[i] for t in triples), 2) for i in range(3)]
tierC_skin4 = tuple(cost["TierC"]["4mm_skin_$/ft2_WMB"])
tierM_skin4 = tuple(cost["TierM"]["4mm_skin_$/ft2_WMB"])
sandwich_costs = {
    "S2 ceramic hex 4 mm + PVC80 25 + glass 4 + adhesive/seams": add(tierC_skin4, core_cost["PVC foam 80 kg/m3, 25 mm ($/ft2)"], core_cost["glass/VE inner skin 4 mm ($/ft2) ASSUMED"], core_cost["adhesive + seam sealant ($/ft2) ASSUMED"]),
    "S3 Tier M ceramic hex 4 mm + tube pack 30 + glass 4 + adhesive/seams": add(tierM_skin4, core_cost["braided basalt tube pack + resin 30 mm ($/ft2) ASSUMED"], core_cost["glass/VE inner skin 4 mm ($/ft2) ASSUMED"], core_cost["adhesive + seam sealant ($/ft2) ASSUMED"]),
    "S5 ceramic hex 4 mm + foam glass 30 + glass 4 + adhesive/seams": add(tierC_skin4, core_cost["foam glass 30 mm ($/ft2) ASSUMED"], core_cost["glass/VE inner skin 4 mm ($/ft2) ASSUMED"], core_cost["adhesive + seam sealant ($/ft2) ASSUMED"]),
}
R["cost_skins"] = cost
R["cost_components_assumed"] = core_cost
R["cost_baselines"] = base_cost
R["cost_sandwich_material_only"] = sandwich_costs
R["cost_note"] = ("Material only, $/ft2, W/M/B. Thin-skin cost scaled linearly from filed 1/4 in tile cost (ASSUMED). "
                  "Labour for tiling hundreds of hexes and sealing every seam is NOT included and is the main cost risk. "
                  "Lifecycle savings (no repaint/corrosion, lower weight) are not quantified here.")

with open(os.path.join(OUT, "step4_ceramic_hex_model_results.json"), "w") as f:
    json.dump(R, f, indent=1)

# ---------------- print summary
def p(x): print(x)
p("BASELINE rho TierC %.0f kg/m3, TierM %.0f kg/m3" % (rho_C, rho_M))
for r in mass_rows:
    p("SKIN %-48s %.2f kg/m2  %.3f kg/ft2" % (r["skin"], r["kg_m2"], r["kg_ft2"]))
for b in builds:
    p("BUILD %-78s %.2f kg/m2 %.2f kg/ft2 t=%.1f mm slab rho %.0f floats=%s" % (b["build"], b["kg_m2"], b["kg_ft2"], b["total_thickness_mm"], b["slab_density_kg_m3"], b["floats_as_slab_in_seawater"]))
for k, v in R["plate_baselines_kg_m2"].items():
    p("PLATE %-40s %.2f kg/m2 %.2f kg/ft2" % (k, v["kg_m2"], v["kg_ft2"]))
for f_ in flex:
    if "D_asymmetric_Nm" in f_:
        p("FLEX %-78s Dsym %.3g Dasym %.3g Mall %.0f Rmin_strain %.2f m" % (f_["build"], f_["D_task_formula_sym_Nm"], f_["D_asymmetric_Nm"], f_["M_allow_outer_face_Nm_per_m"], f_["min_radius_outer_face_strain_m"]))
    else:
        p("FLEX %-78s Dmono %.3g" % (f_["build"], f_["D_monolithic_Nm"]))
for a in artic:
    if a["seam_gap_mm"] in (3, 5, 8):
        p("ARTIC w=%3d g=%d t=%.2f theta=%.2f deg Rmin=%.2f m" % (a["hex_across_flats_mm"], a["seam_gap_mm"], a["tile_t_mm"], a["joint_rotation_deg"], a["R_min_m"]))
for i in impact:
    if i["densification_strain"] == 0.6 or "note" in i:
        p("IMPACT %-60s %.0f mm %.1f MPa -> %.1f kJ/m2" % (i["core"], i["thickness_mm"], i["plateau_MPa"], i["energy_kJ_m2"]))
for f_ in fire_cases:
    p("FIRE " + json.dumps(f_))
for f_ in steady:
    p("FIREST " + json.dumps(f_))
for b in bond:
    p("BOND %-48s %-45s dEps %.5f tau %.2f MPa" % (b["case"], b["adhesive"], b["delta_strain"], b["edge_shear_MPa_infinite_panel"]))
for b in beta_rows:
    p("BETAF tile %d Ga %.0f factor %.3f" % (b["tile_mm"], b["Ga_MPa"], b["edge_factor_vs_infinite"]))
for d in drag:
    p("DRAG %.0f m/s %.1f kn smooth limit %.4f mm" % (d["speed_m_s"], d["speed_knots"], d["hydraulically_smooth_roughness_mm"]))
p("COST " + json.dumps(cost))
p("COST SANDWICH " + json.dumps(sandwich_costs))
