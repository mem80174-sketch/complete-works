#!/usr/bin/env python3
"""064 cargo-hull study (public-safe paper model, deterministic, no randomness).
Section 1: internal hexcomb sandwich hull vs modern stiffened steel hull vs thick unstiffened plate.
Section 2: sleek, knife-sharp yet slightly rounded bow (half-angle and nose-radius sweep).
Section 3: streamwise micro-riblets with sharp-yet-slightly-rounded tips.
Section 4: combined cargo-hull stack, fuel, CO2, payload revenue, build chain.
Section 5: cross-family rounded-tip micro-riblet sweep (039/042, 040, 048/050, 064).
Writes results/sim_064_cargo_hull.json."""
import json, math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")

# ---------------- constants ----------------
G = 9.80665                 # PUBLISHED standard gravity m/s2
RHO_SW = 1025.0             # PUBLISHED seawater density kg/m3
NU_SW = 1.19e-6             # PUBLISHED seawater kinematic viscosity m2/s, about 15 C (prior run value)
RHO_FW = 998.2              # PUBLISHED fresh water density kg/m3, 20 C
NU_FW = 1.004e-6            # PUBLISHED fresh water kinematic viscosity m2/s, 20 C
RHO_AIR = 1.204             # PUBLISHED air density kg/m3, 20 C
NU_AIR = 1.516e-5           # PUBLISHED air kinematic viscosity m2/s, 20 C
E_ST = 200e9                # PUBLISHED steel Young modulus Pa
E_AL = 69e9                 # PUBLISHED aluminium Young modulus Pa
NU_P = 0.3                  # PUBLISHED Poisson ratio
RHO_ST = 7850.0             # PUBLISHED steel density kg/m3
RHO_AL = 2700.0             # PUBLISHED aluminium density kg/m3
FY = 355e6                  # PUBLISHED AH36 steel yield stress Pa
KT = 0.514444               # PUBLISHED knot in m/s
CF_CO2 = 3.114              # PUBLISHED IMO carbon factor, t CO2 per t HFO/VLSFO
SFOC = 0.170                # ASSUMED specific fuel consumption kg/kWh
ETA_D = 0.70                # ASSUMED propulsive efficiency
DAYS = 280.0                # task input, steaming days per year
FUEL_PRICE = 600.0          # ASSUMED USD per t VLSFO
TEU_T = 14.0
TEU_VOL = 6.058 * 2.438 * 2.591   # PUBLISHED external volume of a 20 ft container, m3                # task input, t per TEU
PV = 101325.0 + 2339.0      # PUBLISHED vapour pressure sum: atmosphere + seawater vapour pressure about 2.339 kPa

def cf_ittc(Re):
    return 0.075 / (math.log10(Re) - 2.0) ** 2

R = {"meta": dict(study="064 cargo hull: internal hexcomb sandwich, sleek slightly rounded bow, rounded-tip micro-riblets, cross-family riblets",
                  deterministic=True, random_used=False)}

SHIPS = [
    dict(name="100 m coastal feeder", L=100.0, B=16.0, T=6.5, D=8.5, Cb=0.70, Cm=0.98, Cwp=0.82,
         Vs_kt=14.0, iE_ref=20.0, stem_r_ref=0.60, TEU=500, lightship_t=1150.0),
    dict(name="200 m Panamax-class cargo ship", L=200.0, B=32.2, T=12.0, D=17.0, Cb=0.72, Cm=0.99, Cwp=0.84,
         Vs_kt=18.0, iE_ref=22.0, stem_r_ref=0.60, TEU=3500, lightship_t=8000.0),
    dict(name="300 m ocean container ship", L=300.0, B=43.0, T=14.5, D=24.5, Cb=0.65, Cm=0.98, Cwp=0.80,
         Vs_kt=22.0, iE_ref=12.0, stem_r_ref=0.60, TEU=10000, lightship_t=18000.0),
]
LCB = -0.75   # ASSUMED longitudinal centre of buoyancy, percent of L aft of midship
for s in SHIPS:
    s["Cp"] = s["Cb"] / s["Cm"]
    s["disp_m3"] = s["Cb"] * s["L"] * s["B"] * s["T"]
    s["disp_t"] = s["disp_m3"] * RHO_SW / 1000.0
    s["S_m2"] = s["L"] * (1.7 * s["T"] + s["Cb"] * s["B"])          # PUBLISHED Mumford formula
    s["Awp_m2"] = s["Cwp"] * s["L"] * s["B"]
    s["TPC_t_per_cm"] = s["Awp_m2"] * RHO_SW / 1e5
    s["hull_structural_steel_t"] = 0.62 * s["lightship_t"]           # ASSUMED share
R["ships"] = SHIPS

# =====================================================================
# Holtrop-Mennen 1982 resistance (statistical method) [PUBLISHED method]
# =====================================================================
def holtrop(s, V, iE=None, L=None, S=None, disp_m3=None):
    L = s["L"] if L is None else L
    B, T, Cb, Cm, Cwp = s["B"], s["T"], s["Cb"], s["Cm"], s["Cwp"]
    Cp = Cb / Cm
    Vol = Cb * s["L"] * B * T if disp_m3 is None else disp_m3
    S = s["S_m2"] if S is None else S
    if L != s["L"]:
        S = S * L / s["L"]
    LR = L * (1 - Cp + 0.06 * Cp * LCB / (4 * Cp - 1))
    k1 = 0.93 + 0.487118 * (B / L) ** 1.06806 * (T / L) ** 0.46106 * (L / LR) ** 0.121563 * (L ** 3 / Vol) ** 0.36486 * (1 - Cp) ** -0.604247
    iE_est = 1 + 89 * math.exp(-(L / B) ** 0.80856 * (1 - Cwp) ** 0.30484 * (1 - Cp - 0.0225 * LCB) ** 0.6367 * (LR / B) ** 0.34574 * (100 * Vol / L ** 3) ** 0.16302)
    BL = B / L
    c7 = 0.229577 * BL ** (1 / 3) if BL < 0.11 else (BL if BL <= 0.25 else 0.5 - 0.0625 * L / B)
    c2 = 1.0
    c5 = 1.0
    c16 = 8.07981 * Cp - 13.8673 * Cp ** 2 + 6.984388 * Cp ** 3 if Cp < 0.8 else 1.73014 - 0.7067 * Cp
    m1 = 0.0140407 * L / T - 1.75254 * Vol ** (1 / 3) / L - 4.79323 * B / L - c16
    L3V = L ** 3 / Vol
    c15 = -1.69385 if L3V < 512 else (-1.69385 + (L / Vol ** (1 / 3) - 8.0) / 2.36 if L3V < 1726.91 else 0.0)
    lam = 1.446 * Cp - 0.03 * L / B if L / B < 12 else 1.446 * Cp - 0.36
    c4 = min(T / L, 0.04)
    Ca = 0.006 * (L + 100) ** -0.16 - 0.00205 + 0.003 * math.sqrt(L / 7.5) * Cb ** 4 * c2 * (0.04 - c4)
    Fn = V / math.sqrt(G * L)
    Re = V * L / NU_SW
    Cf = cf_ittc(Re)
    q = 0.5 * RHO_SW * V * V
    Rf = q * S * Cf * k1
    Ra = q * S * Ca
    def rw(angle):
        c1 = 2223105 * c7 ** 3.78613 * (T / B) ** 1.07961 * (90 - angle) ** -1.37565
        m4 = c15 * 0.4 * math.exp(-0.034 * Fn ** -3.29)
        return c1 * c2 * c5 * Vol * RHO_SW * G * math.exp(m1 * Fn ** -0.9 + m4 * math.cos(lam * Fn ** -2))
    Rw_est = rw(iE_est)
    Rw = rw(iE_est if iE is None else iE)
    return dict(Fn=Fn, Re=Re, Cf=Cf, one_plus_k=k1, iE_estimated_deg=iE_est, Ca=Ca, S_m2=S,
                Rf_N=Rf, Ra_N=Ra, Rw_N=Rw, Rw_at_estimated_iE_N=Rw_est, Rt_N=Rf + Ra + Rw)

ref_rows = []
for s in SHIPS:
    for vk in sorted(set([12.0, 16.0, 20.0, s["Vs_kt"]])):
        h = holtrop(s, vk * KT)
        ref_rows.append(dict(ship=s["name"], V_kt=vk, **h,
                             friction_and_allowance_share=(h["Rf_N"] + h["Ra_N"]) / h["Rt_N"],
                             skin_friction_share=h["Rf_N"] / h["Rt_N"],
                             wave_share=h["Rw_N"] / h["Rt_N"],
                             PE_kW=h["Rt_N"] * vk * KT / 1000.0,
                             fuel_t_per_day=h["Rt_N"] * vk * KT / 1000.0 / ETA_D * 24.0 * SFOC / 1000.0))
R["reference_resistance"] = ref_rows

# =====================================================================
# 1. Structure
# =====================================================================
def plate_D(E, t):
    return E * t ** 3 / (12.0 * (1.0 - NU_P ** 2))

def sand_D(Ef, tf, hc, Ec=0.0):
    d = hc + tf
    return Ef * tf * d * d / (2.0 * (1.0 - NU_P ** 2)) + 2.0 * Ef * tf ** 3 / (12.0 * (1.0 - NU_P ** 2)) + Ec * hc ** 3 / 12.0

def hex_rel(t_wall, cell):
    l = cell / math.sqrt(3.0)
    return (2.0 / math.sqrt(3.0)) * (t_wall / l)      # DERIVED regular hexagonal honeycomb

CORE_WALL_MM, CORE_CELL_MM = 1.0, 50.0                 # ASSUMED steel hexcomb foil and cell size
REL_HEX_ST = hex_rel(CORE_WALL_MM, CORE_CELL_MM)
REL_AL = 0.05                                         # ASSUMED aluminium honeycomb relative density
RHO_PU, E_PU, G_PU = 1100.0, 750e6, 270e6              # ASSUMED elastomer core (steel-polymer-steel type)
WELD_ALLOW = 0.05                                     # ASSUMED joint and weld allowance on sandwich mass
DETAIL_ALLOW = 0.10                                   # ASSUMED closures, inserts, brackets allowance on sandwich mass
SAND_AREA_FRAC = 0.50                                 # ASSUMED share of shell, deck and inner-bottom area built as sandwich
FRAME_KEEP = 0.35                                     # ASSUMED share of transverse web-frame steel kept with sandwich
DECK_INNER_FACTOR = 1.9                               # ASSUMED weather deck plus inner bottom area as multiple of L x B

STIFF = {
    "100 m coastal feeder": dict(t_side=12.0, t_bottom=14.0, long_spacing=0.70, frame_spacing=2.40,
                                 long_hw=160.0, long_tw=9.0, frame_hw=300.0, frame_tw=10.0, frame_fw=90.0, frame_ft=12.0, t_unst=28.0),
    "200 m Panamax-class cargo ship": dict(t_side=16.0, t_bottom=19.0, long_spacing=0.80, frame_spacing=2.60,
                                           long_hw=220.0, long_tw=11.0, frame_hw=400.0, frame_tw=11.0, frame_fw=120.0, frame_ft=14.0, t_unst=38.0),
    "300 m ocean container ship": dict(t_side=18.0, t_bottom=22.0, long_spacing=0.85, frame_spacing=3.16,
                                       long_hw=260.0, long_tw=12.0, frame_hw=450.0, frame_tw=12.0, frame_fw=150.0, frame_ft=16.0, t_unst=45.0),
}

def stiffened(p):
    tp = 0.5 * (p["t_side"] + p["t_bottom"]) * 1e-3
    b = p["long_spacing"]; a = p["frame_spacing"]
    A_l = p["long_hw"] * p["long_tw"] * 1e-6
    A_f = (p["frame_hw"] * p["frame_tw"] + p["frame_fw"] * p["frame_ft"]) * 1e-6
    def D_dir(A_s, hw, tw, sp):
        z = tp / 2.0 + hw * 1e-3 / 2.0
        zn = A_s * z / (tp * sp + A_s)
        I = sp * tp ** 3 / 12.0 + sp * tp * zn * zn + tw * 1e-3 * (hw * 1e-3) ** 3 / 12.0 + A_s * (z - zn) ** 2
        return E_ST * I / (sp * (1.0 - NU_P ** 2))
    D_long = D_dir(A_l, p["long_hw"], p["long_tw"], b)
    D_trans = D_dir(A_f, p["frame_hw"], p["frame_tw"], a)
    smear = tp + A_l / b + A_f / a
    sig_cr = 4.0 * math.pi ** 2 * E_ST / (12.0 * (1.0 - NU_P ** 2)) * (tp / b) ** 2
    return dict(t_plate_mean_mm=tp * 1e3, smeared_thickness_mm=smear * 1e3,
                longitudinal_area_smeared_mm=A_l / b * 1e3, frame_area_smeared_mm=A_f / a * 1e3,
                mass_plate_kg_m2=RHO_ST * tp, mass_long_kg_m2=RHO_ST * A_l / b, mass_frame_kg_m2=RHO_ST * A_f / a,
                mass_total_kg_m2=RHO_ST * smear, D_long_N_m=D_long, D_trans_N_m=D_trans,
                plate_buckling_elastic_Pa=sig_cr)

CORES = ("steel hexcomb", "SPS-type elastomer core", "aluminium honeycomb core, steel faces")

def sandwich(kind, tf_mm, hc_mm, frame_spacing):
    tf, hc = tf_mm * 1e-3, hc_mm * 1e-3
    d = hc + tf
    if kind == "steel hexcomb":
        m_core = RHO_ST * REL_HEX_ST * hc
        D = sand_D(E_ST, tf, hc)
        axial_steel = 2 * tf + REL_HEX_ST * hc
        Ec_eff = E_ST * REL_HEX_ST
        Gc = 0.4 * E_ST / (2 * (1 + NU_P)) * REL_HEX_ST       # ASSUMED 0.4 honeycomb shear efficiency
    elif kind == "SPS-type elastomer core":
        m_core = RHO_PU * hc
        D = sand_D(E_ST, tf, hc, E_PU)
        axial_steel = 2 * tf
        Ec_eff = E_PU
        Gc = G_PU
    else:
        m_core = RHO_AL * REL_AL * hc
        D = sand_D(E_ST, tf, hc, E_AL * REL_AL)
        axial_steel = 2 * tf
        Ec_eff = E_AL * REL_AL
        Gc = 0.3 * E_AL / (2 * (1 + NU_P)) * REL_AL
    m = (2 * RHO_ST * tf + m_core) * (1 + WELD_ALLOW)
    S_sh = Gc * d * d / hc
    sig_wr = 0.5 * (E_ST * Ec_eff * Gc) ** (1 / 3)                 # PUBLISHED face-wrinkling estimate
    sig_ic = 2.0 * E_ST / (1 - NU_P ** 2) * (tf / (CORE_CELL_MM * 1e-3)) ** 2   # PUBLISHED form, intracell buckling
    a = frame_spacing
    P_E = math.pi ** 2 * D / a ** 2
    P_cr = P_E / (1 + P_E / S_sh)
    sig_pan = P_cr / axial_steel
    return dict(mass_kg_m2=m, core_mass_kg_m2=m_core, D_N_m=D, axial_steel_equiv_mm=axial_steel * 1e3,
                axial_with_kept_frames_mm=None, face_wrinkling_stress_Pa=sig_wr,
                intracell_buckling_stress_Pa=sig_ic, panel_buckling_stress_with_shear_Pa=sig_pan,
                core_shear_modulus_Pa=Gc)

FACES = [4.0, 5.0, 6.0, 8.0]
CORES_MM = [60.0, 80.0, 100.0, 120.0]
sec1 = dict(inputs=dict(core_wall_mm=CORE_WALL_MM, core_cell_mm=CORE_CELL_MM, rel_density_steel_hexcomb=REL_HEX_ST,
                        rel_density_aluminium_honeycomb=REL_AL, pu_density=RHO_PU, pu_E_Pa=E_PU, pu_G_Pa=G_PU,
                        weld_allowance=WELD_ALLOW, detail_allowance=DETAIL_ALLOW, sandwich_area_fraction=SAND_AREA_FRAC,
                        frame_share_kept=FRAME_KEEP, deck_inner_bottom_factor=DECK_INNER_FACTOR,
                        faces_mm=FACES, cores_mm=CORES_MM))
panel_rows = []
ship_summ = []
for s in SHIPS:
    p = STIFF[s["name"]]
    st = stiffened(p)
    D_req = st["D_long_N_m"]       # sandwich replaces longitudinals and spans between transverse frames
    t_un = p["t_unst"] * 1e-3
    un = dict(t_mm=p["t_unst"], mass_kg_m2=RHO_ST * t_un, D_N_m=plate_D(E_ST, t_un))
    kept_frame_mm = FRAME_KEEP * st["frame_area_smeared_mm"]
    rows = []
    for kind in CORES:
        for tf in FACES:
            for hc in CORES_MM:
                sw = sandwich(kind, tf, hc, p["frame_spacing"])
                sw["axial_with_kept_frames_mm"] = sw["axial_steel_equiv_mm"] + kept_frame_mm
                r = dict(ship=s["name"], core=kind, face_mm=tf, core_mm=hc, **sw)
                r["D_over_stiffened_long"] = sw["D_N_m"] / D_req
                r["D_over_stiffened_trans"] = sw["D_N_m"] / st["D_trans_N_m"]
                r["D_over_unstiffened_plate"] = sw["D_N_m"] / un["D_N_m"]
                r["axial_over_stiffened_smeared"] = sw["axial_with_kept_frames_mm"] / st["smeared_thickness_mm"]
                r["mass_over_stiffened"] = sw["mass_kg_m2"] / st["mass_total_kg_m2"]
                r["matches_local_bending"] = bool(sw["D_N_m"] >= D_req)
                r["matches_axial_area"] = bool(sw["axial_with_kept_frames_mm"] >= st["smeared_thickness_mm"])
                rows.append(r)
    panel_rows += rows
    # core depth needed at 8 mm faces to reach D_req (bisection), steel hexcomb
    def D_of(hc_mm, kind="steel hexcomb", tf=8.0):
        return sandwich(kind, tf, hc_mm, p["frame_spacing"])["D_N_m"]
    lo, hi = 1.0, 2000.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if D_of(mid) < D_req:
            lo = mid
        else:
            hi = mid
    core_needed_8mm = 0.5 * (lo + hi)
    A_shell = s["S_m2"] + 2.0 * s["L"] * (s["D"] - s["T"])
    A_panel = A_shell + DECK_INNER_FACTOR * s["L"] * s["B"]
    A_sand = SAND_AREA_FRAC * A_panel
    cases = {}
    for kind in CORES:
        c1 = [r for r in rows if r["core"] == kind and r["matches_local_bending"]]
        light_local = min(c1, key=lambda r: (r["mass_kg_m2"], r["face_mm"], r["core_mm"])) if c1 else None
        c2 = [r for r in rows if r["core"] == kind and r["matches_local_bending"] and r["matches_axial_area"]]
        light_both = min(c2, key=lambda r: (r["mass_kg_m2"], r["face_mm"], r["core_mm"])) if c2 else None
        out = {}
        for label, cand in (("lightest_matching_local_bending", light_local), ("lightest_matching_local_bending_and_axial_area", light_both)):
            if cand is None:
                out[label] = None
                continue
            # Per panel square metre: stiffened mass includes longitudinals and all transverse frames.
            # Sandwich mass excludes frames; kept share of transverse frames is added back.
            kept_kg = FRAME_KEEP * st["mass_frame_kg_m2"]
            detail_kg = DETAIL_ALLOW * cand["mass_kg_m2"]
            panel_net_kg = st["mass_total_kg_m2"] - cand["mass_kg_m2"] - kept_kg - detail_kg
            # axial area: longitudinal stiffener area is hull-girder material; faces plus core steel plus kept frames
            short_local = max(0.0, st["smeared_thickness_mm"] - cand["axial_with_kept_frames_mm"])
            # full hull-girder sensitivity: restore the whole smeared axial steel
            short_full = max(0.0, st["smeared_thickness_mm"] - cand["axial_steel_equiv_mm"])
            add_local_kg = short_local * 1e-3 * RHO_ST
            add_full_kg = short_full * 1e-3 * RHO_ST
            net_girder_kg = panel_net_kg - add_local_kg
            net_full_kg = panel_net_kg - add_full_kg + kept_kg
            A = A_sand / 1000.0
            out[label] = dict(panel=dict((k, cand[k]) for k in ("face_mm", "core_mm", "mass_kg_m2", "D_N_m", "D_over_stiffened_long",
                                                                  "D_over_stiffened_trans", "D_over_unstiffened_plate",
                                                                  "axial_steel_equiv_mm", "axial_with_kept_frames_mm",
                                                                  "axial_over_stiffened_smeared", "mass_over_stiffened")),
                              panel_net_saving_kg_m2=panel_net_kg, kept_frames_kg_m2=kept_kg, detail_allowance_kg_m2=detail_kg,
                              axial_shortfall_kept_frames_counted_mm=short_local, axial_shortfall_full_girder_mm=short_full,
                              net_saved_local_bending_basis_t=panel_net_kg * A,
                              net_saved_hull_girder_basis_t=net_girder_kg * A,
                              net_saved_full_girder_sensitivity_t=net_full_kg * A,
                              net_saved_hull_girder_basis_pct_of_hull_steel=100.0 * net_girder_kg * A / s["hull_structural_steel_t"],
                              net_saved_hull_girder_basis_pct_of_lightship=100.0 * net_girder_kg * A / s["lightship_t"],
                              extra_payload_hull_girder_basis_t=net_girder_kg * A, extra_TEU_hull_girder_basis=net_girder_kg * A / TEU_T,
                              draft_change_equal_payload_hull_girder_basis_cm=-net_girder_kg * A / s["TPC_t_per_cm"],
                              extra_payload_local_basis_t=panel_net_kg * A, extra_TEU_local_basis=panel_net_kg * A / TEU_T,
                              draft_change_equal_payload_local_basis_cm=-panel_net_kg * A / s["TPC_t_per_cm"])
        cases[kind] = out
    cu = [r for r in rows if r["core"] == "steel hexcomb" and r["D_over_unstiffened_plate"] >= 1.0]
    bu = min(cu, key=lambda r: (r["mass_kg_m2"], r["face_mm"], r["core_mm"]))
    vs_un = dict(face_mm=bu["face_mm"], core_mm=bu["core_mm"], sandwich_mass_kg_m2=bu["mass_kg_m2"],
                 unstiffened_mass_kg_m2=un["mass_kg_m2"], D_ratio=bu["D_over_unstiffened_plate"],
                 mass_saved_kg_m2=un["mass_kg_m2"] - bu["mass_kg_m2"],
                 mass_saved_pct=100.0 * (1 - bu["mass_kg_m2"] / un["mass_kg_m2"]),
                 mass_saved_over_sandwich_area_t=(un["mass_kg_m2"] - bu["mass_kg_m2"]) * A_sand / 1000.0,
                 stiffened_mass_kg_m2=st["mass_total_kg_m2"])
    # closest in sweep to D_req for steel hexcomb (for ships where no sweep member matches)
    cl = min([r for r in rows if r["core"] == "steel hexcomb"], key=lambda r: abs(r["D_N_m"] - D_req))
    ship_summ.append(dict(ship=s["name"], stiffened=st, unstiffened=un, D_required_N_m=D_req,
                          kept_frame_smeared_mm=kept_frame_mm,
                          A_shell_plus_topsides_m2=A_shell, A_panel_total_m2=A_panel, A_sandwich_m2=A_sand,
                          hull_structural_steel_t=s["hull_structural_steel_t"], lightship_t=s["lightship_t"],
                          TPC_t_per_cm=s["TPC_t_per_cm"], cases=cases, vs_thick_unstiffened=vs_un,
                          steel_hexcomb_core_needed_at_8mm_faces_mm=core_needed_8mm,
                          closest_steel_hexcomb_in_sweep=dict((k, cl[k]) for k in ("face_mm", "core_mm", "mass_kg_m2", "D_over_stiffened_long"))))
sec1["panel_rows"] = panel_rows
sec1["ships"] = ship_summ
sec1["tradeoffs"] = [
    "Weld and fatigue inspection: sandwich faces are joined to the core by laser or resistance welds or by elastomer bond lines; the joints sit inside the panel and cannot be seen from outside, so inspection needs ultrasound or thermography.",
    "Repairability: a dented sandwich needs face cutting, core replacement and insert pieces; a stiffened plate is cropped and rewelded with known yard practice.",
    "Corrosion inside sealed cells: a leak lets seawater into closed hexcomb cells that cannot be drained or coated again; cells need sealing, dry-air fill or corrosion allowance.",
    "Classification: steel sandwich panels are accepted case by case for decks and secondary structure; hull-girder use on large cargo ships needs class review of buckling, fatigue and damage cases.",
    "Hull-girder strength: longitudinal stiffener area counts toward the hull-girder section modulus; a sandwich removes that area unless the faces are thickened.",
    "Fire and heat: elastomer cores soften at elevated temperature; steel hexcomb cores do not.",
    "Internal volume: a 60 to 120 mm core is thicker than plate plus stiffener depth only in places; the extra thickness can reduce hold volume where the inner face moves inward.",
]
R["section1_structure"] = sec1

# =====================================================================
# 2. Bow
# =====================================================================
ANGLES = [8.0, 12.0, 18.0, 25.0]
RADII = [0.005, 0.05, 0.15, 0.30, 0.60, 1.20]
SPEEDS = [12.0, 16.0, 20.0]
HS_LIST = [2.0, 4.0]
TP = 8.0                 # ASSUMED peak period of head sea, s
STEM_T = 0.025           # ASSUMED stem plate thickness, m
STEM_SPAN = 0.80         # ASSUMED unsupported stem plate span between breast hooks, m
NOSE_DRAG_FACTOR = 0.15  # ASSUMED local dynamic-pressure factor at the stem near the free surface
CD_NOSE = 0.6            # ASSUMED cross-flow drag coefficient of the rounded stem strip
K_EDGE = 0.5             # ASSUMED coefficient in edge stress factor 1 + K sqrt(t / r)
DEBRIS_R = 0.30          # ASSUMED radius of floating debris for contact check, m
SLAM_K = 1.0             # ASSUMED slamming coefficient on stagnation pressure

def entrance_length(s, ha):
    return (s["B"] / 2.0) / math.tan(math.radians(ha))

def wedge_volume(s, ha):
    a = entrance_length(s, ha)
    Lh = s["L"] / 2.0
    if a >= Lh:
        integ = (s["B"] / 2.0) * (Lh - Lh ** 3 / (3.0 * a * a))
    else:
        integ = (s["B"] / 2.0) * (a - a / 3.0)
    return 2.0 * integ * s["T"]

# Michell thin-ship cross-check
_gx, _gw = np.polynomial.legendre.leggauss(96)

def michell_Rw(s, V, L, ha, ntheta=720):
    B, T = s["B"], s["T"]
    a = min(entrance_length(s, ha), L / 2.0)
    k0 = G / (V * V)
    th = (np.arange(ntheta) + 0.5) * (math.pi / 2.0) / ntheta
    sec = 1.0 / np.cos(th)
    kk = k0 * sec ** 2
    Z = (1.0 - np.exp(-kk * T)) / kk
    x = a * _gx
    w = a * _gw
    f = -(B / 2.0) * 2.0 * x / (a * a)
    kx = np.outer(k0 * sec, x)
    P = np.cos(kx) @ (w * f)
    Q = np.sin(kx) @ (w * f)
    I = ((P * P + Q * Q) * Z * Z * sec ** 3).sum() * (math.pi / 2.0) / ntheta
    return 4.0 * RHO_SW * G * G / (math.pi * V * V) * I

def stawave1(s, Hs):
    # PUBLISHED ITTC STAWAVE-1 mean added resistance in head waves
    return RHO_SW * G * Hs ** 2 * s["B"] ** 2 / (16.0 * s["L"])

calm_rows, bow_rows = [], []
for s in SHIPS:
    for vk in SPEEDS:
        V = vk * KT
        mic_ref = None
        for ha in ANGLES + ([] if s["iE_ref"] in ANGLES else [s["iE_ref"]]):
            a = entrance_length(s, ha)
            extra_len = max(0.0, a - s["L"] / 2.0)
            L_used = s["L"] + extra_len
            h = holtrop(s, V, iE=ha, L=L_used)
            mic = michell_Rw(s, V, L_used, ha)
            vol_change = wedge_volume(s, s["iE_ref"]) - wedge_volume(s, ha)
            calm_rows.append(dict(ship=s["name"], V_kt=vk, half_angle_deg=ha, is_reference_angle=bool(ha == s["iE_ref"]),
                                  entrance_length_m=a, added_length_m=extra_len, hull_length_used_m=L_used,
                                  Fn=h["Fn"], Rf_N=h["Rf_N"], Ra_N=h["Ra_N"], Rw_N=h["Rw_N"], Rt_calm_N=h["Rt_N"],
                                  michell_Rw_N=mic, forebody_volume_change_vs_reference_m3=vol_change,
                                  forebody_volume_change_in_TEU_boxes=vol_change / TEU_VOL ))
        for c in [c for c in calm_rows if c["ship"] == s["name"] and c["V_kt"] == vk]:
            for r in RADII:
                for Hs in HS_LIST:
                    R_aw0 = stawave1(s, Hs)
                    blunt = math.sin(math.radians(c["half_angle_deg"])) / math.sin(math.radians(s["iE_ref"]))
                    R_aw = R_aw0 * blunt
                    R_nose = 0.5 * RHO_SW * V * V * CD_NOSE * (2.0 * r) * s["T"] * NOSE_DRAG_FACTOR
                    R_ref_aw = R_aw0 * 1.0 + 0.5 * RHO_SW * V * V * CD_NOSE * (2.0 * s["stem_r_ref"]) * s["T"] * NOSE_DRAG_FACTOR
                    v_orb = math.pi * Hs / TP
                    V_rel = V + v_orb
                    p_stag = 0.5 * RHO_SW * V_rel ** 2
                    p_peak = SLAM_K * p_stag * (1.0 + 0.5 * math.sin(math.radians(c["half_angle_deg"])))
                    sig_plate = p_peak * STEM_SPAN ** 2 / (2.0 * STEM_T ** 2)
                    Kt_edge = 1.0 + K_EDGE * math.sqrt(STEM_T / r)
                    sig_edge = sig_plate * Kt_edge
                    E_star = E_ST / (2.0 * (1.0 - NU_P ** 2))
                    F_line = p_peak * 2.0 * DEBRIS_R       # ASSUMED debris contact load per metre set by debris size, not nose width
                    r_c = 1.0 / (1.0 / r + 1.0 / DEBRIS_R)
                    p_contact = math.sqrt(F_line * E_star / (math.pi * r_c))
                    sig_b = min(4.0 * math.pi ** 2 * E_ST / (12.0 * (1.0 - NU_P ** 2)) * (STEM_T / STEM_SPAN) ** 2, FY)
                    bow_rows.append(dict(ship=s["name"], V_kt=vk, half_angle_deg=c["half_angle_deg"],
                                         is_reference_angle=c["is_reference_angle"], r_bow_m=r, Hs_m=Hs,
                                         Rt_calm_N=c["Rt_calm_N"], Rw_calm_N=c["Rw_N"],
                                         R_added_stawave1_N=R_aw0, bluntness_factor=blunt, R_added_bow_N=R_aw, R_nose_N=R_nose,
                                         Rt_in_waves_N=c["Rt_calm_N"] + R_aw + R_nose,
                                         reference_bow_added_N=R_ref_aw,
                                         V_rel_m_s=V_rel, p_peak_Pa=p_peak, stem_plate_bending_stress_Pa=sig_plate,
                                         edge_stress_factor=Kt_edge, stem_edge_stress_Pa=sig_edge,
                                         stem_edge_safety_factor_vs_yield=FY / sig_edge,
                                         debris_contact_pressure_Pa=p_contact,
                                         stem_panel_buckling_stress_Pa=sig_b, buckling_safety_factor=sig_b / sig_plate))
R["section2_bow"] = dict(inputs=dict(angles_deg=ANGLES, radii_m=RADII, speeds_kt=SPEEDS, Hs_m=HS_LIST, Tp_s=TP,
                                     stem_plate_t_m=STEM_T, stem_span_m=STEM_SPAN, nose_drag_factor=NOSE_DRAG_FACTOR,
                                     Cd_nose=CD_NOSE, edge_coefficient=K_EDGE, debris_radius_m=DEBRIS_R),
                         calm=calm_rows, rows=bow_rows)

sweet = []
for s in SHIPS:
    for vk in sorted(set(SPEEDS + [s["Vs_kt"]])):
        if vk in SPEEDS:
            sub = [b for b in bow_rows if b["ship"] == s["name"] and b["V_kt"] == vk]
        else:
            sub = None
        if sub is None:
            continue
        ref = [b for b in sub if b["is_reference_angle"] and b["r_bow_m"] == s["stem_r_ref"] and b["Hs_m"] == 2.0][0]
        ref4 = [b for b in sub if b["is_reference_angle"] and b["r_bow_m"] == s["stem_r_ref"] and b["Hs_m"] == 4.0][0]
        for Hs, rr in ((2.0, ref), (4.0, ref4)):
            cands = [b for b in sub if b["Hs_m"] == Hs and not b["is_reference_angle"] and b["half_angle_deg"] <= 18.0
                     and 0.05 <= b["r_bow_m"] <= 0.30]
            b = min(cands, key=lambda x: (x["Rt_in_waves_N"], x["half_angle_deg"], x["r_bow_m"]))
            razor = [x for x in sub if x["Hs_m"] == Hs and x["half_angle_deg"] == b["half_angle_deg"] and x["r_bow_m"] == 0.005][0]
            c = [x for x in calm_rows if x["ship"] == s["name"] and x["V_kt"] == vk and x["half_angle_deg"] == b["half_angle_deg"]][0]
            sweet.append(dict(ship=s["name"], V_kt=vk, Hs_m=Hs, half_angle_deg=b["half_angle_deg"], r_bow_m=b["r_bow_m"],
                              Rt_in_waves_N=b["Rt_in_waves_N"], reference_Rt_in_waves_N=rr["Rt_in_waves_N"],
                              change_vs_reference_pct=100.0 * (b["Rt_in_waves_N"] / rr["Rt_in_waves_N"] - 1.0),
                              calm_change_vs_reference_pct=100.0 * (b["Rt_calm_N"] / rr["Rt_calm_N"] - 1.0),
                              razor_edge_stress_Pa=razor["stem_edge_stress_Pa"], chosen_edge_stress_Pa=b["stem_edge_stress_Pa"],
                              edge_stress_drop_vs_razor_pct=100.0 * (1.0 - b["stem_edge_stress_Pa"] / razor["stem_edge_stress_Pa"]),
                              razor_contact_pressure_Pa=razor["debris_contact_pressure_Pa"], chosen_contact_pressure_Pa=b["debris_contact_pressure_Pa"],
                              contact_pressure_drop_vs_razor_pct=100.0 * (1.0 - b["debris_contact_pressure_Pa"] / razor["debris_contact_pressure_Pa"]),
                              added_length_m=c["added_length_m"], forebody_volume_change_m3=c["forebody_volume_change_vs_reference_m3"],
                              stem_edge_SF_vs_yield=b["stem_edge_safety_factor_vs_yield"], buckling_SF=b["buckling_safety_factor"],
                              p_peak_Pa=b["p_peak_Pa"]))
R["section2_bow"]["sweet_spot"] = sweet

# radius effect table at each ship's reference angle
rad_tab = []
for s in SHIPS:
    for vk in SPEEDS:
        for Hs in HS_LIST:
            grp = [b for b in bow_rows if b["ship"] == s["name"] and b["V_kt"] == vk and b["Hs_m"] == Hs and b["is_reference_angle"]]
            razor = [b for b in grp if b["r_bow_m"] == 0.005][0]
            for b in grp:
                rad_tab.append(dict(ship=s["name"], V_kt=vk, Hs_m=Hs, half_angle_deg=b["half_angle_deg"], r_bow_m=b["r_bow_m"],
                                    R_nose_N=b["R_nose_N"], nose_drag_share_of_calm_pct=100.0 * b["R_nose_N"] / b["Rt_calm_N"],
                                    Rt_in_waves_N=b["Rt_in_waves_N"], p_peak_Pa=b["p_peak_Pa"],
                                    stem_edge_stress_Pa=b["stem_edge_stress_Pa"],
                                    edge_stress_vs_razor=b["stem_edge_stress_Pa"] / razor["stem_edge_stress_Pa"],
                                    debris_contact_pressure_Pa=b["debris_contact_pressure_Pa"],
                                    contact_vs_razor=b["debris_contact_pressure_Pa"] / razor["debris_contact_pressure_Pa"],
                                    stem_edge_SF_vs_yield=b["stem_edge_safety_factor_vs_yield"],
                                    buckling_SF=b["buckling_safety_factor"]))
R["section2_bow"]["radius_table"] = rad_tab

# volume-feasible choice: sleek (half angle <= 18), slightly rounded (0.05 to 0.30 m), no added hull length,
# forebody volume loss no more than 5 percent of displacement volume [ASSUMED limit]
vol_choice = []
for s in SHIPS:
    for vk in SPEEDS:
        for Hs in HS_LIST:
            sub = [b for b in bow_rows if b["ship"] == s["name"] and b["V_kt"] == vk and b["Hs_m"] == Hs]
            ref = [b for b in sub if b["is_reference_angle"] and b["r_bow_m"] == s["stem_r_ref"]][0]
            cands = []
            for b in sub:
                if b["half_angle_deg"] > min(18.0, s["iE_ref"]) or not (0.05 <= b["r_bow_m"] <= 0.30):
                    continue
                c = [x for x in calm_rows if x["ship"] == s["name"] and x["V_kt"] == vk and x["half_angle_deg"] == b["half_angle_deg"]][0]
                if c["added_length_m"] > 0.0:
                    continue
                if -c["forebody_volume_change_vs_reference_m3"] > 0.05 * s["disp_m3"]:
                    continue
                cands.append((b, c))
            if not cands:
                vol_choice.append(dict(ship=s["name"], V_kt=vk, Hs_m=Hs, found=False))
                continue
            b, c = min(cands, key=lambda t: (t[0]["Rt_in_waves_N"], t[0]["half_angle_deg"], t[0]["r_bow_m"]))
            vol_choice.append(dict(ship=s["name"], V_kt=vk, Hs_m=Hs, found=True, half_angle_deg=b["half_angle_deg"], r_bow_m=b["r_bow_m"],
                                   Rt_in_waves_N=b["Rt_in_waves_N"], reference_Rt_in_waves_N=ref["Rt_in_waves_N"],
                                   change_vs_reference_pct=100.0 * (b["Rt_in_waves_N"] / ref["Rt_in_waves_N"] - 1.0),
                                   calm_change_vs_reference_pct=100.0 * (b["Rt_calm_N"] / ref["Rt_calm_N"] - 1.0),
                                   forebody_volume_change_m3=c["forebody_volume_change_vs_reference_m3"],
                                   forebody_volume_change_in_TEU_boxes=c["forebody_volume_change_in_TEU_boxes"],
                                   limit_5pct_disp_m3=0.05 * s["disp_m3"]))
R["section2_bow"]["volume_feasible_choice"] = vol_choice

# =====================================================================
# 3. Riblets
# =====================================================================
RTIP = [0.00, 0.02, 0.05, 0.08, 0.12, 0.20]
DR_PEAK_SHARP = 0.08      # PUBLISHED upper end of optimized sharp riblet skin-friction reduction, about 8 percent
H_OVER_S = 0.5           # ASSUMED riblet height over spacing for V / blade riblets
SP15 = 15.0

def retention(rt):
    # MODELED: protrusion-height scaling; rounded tip shortens the effective height by about the tip radius
    return max(0.0, 1.0 - rt / H_OVER_S)

def tip_root_factor(rt):
    # MODELED: tip bending section grows with tip radius; razor tip taken as r/s = 0.005
    return max(rt, 0.005) / 0.005

rib_rows = []
for s in SHIPS + [dict(name="10 m craft (prior run reference)", L=10.0)]:
    speeds = SPEEDS if s["L"] != 10.0 else [2.5 / KT]
    for vk in speeds:
        V = vk * KT
        Re = V * s["L"] / NU_SW
        Cf = cf_ittc(Re)
        ut = V * math.sqrt(Cf / 2.0)
        sp = {k: k * NU_SW / ut for k in (10.0, 15.0, 20.0)}
        s15 = sp[15.0]
        for rt in RTIP:
            ret = retention(rt)
            dr = DR_PEAK_SHARP * ret
            h_um = H_OVER_S * s15 * 1e6
            rib_rows.append(dict(hull=s["name"], V_kt=vk, V_m_s=V, Re=Re, Cf=Cf, u_tau_m_s=ut,
                                 spacing_s10_um=sp[10.0] * 1e6, spacing_s15_um=s15 * 1e6, spacing_s20_um=sp[20.0] * 1e6,
                                 riblet_height_um=h_um, r_tip_over_s=rt, r_tip_um=rt * s15 * 1e6,
                                 effective_height_um=max(0.0, h_um - rt * s15 * 1e6),
                                 retention=ret, skin_friction_reduction=dr,
                                 slime_50um_over_height=50.0 / h_um, biofilm_100um_over_height=100.0 / h_um,
                                 tip_section_factor_vs_razor=tip_root_factor(rt),
                                 tip_bending_stress_ratio_vs_razor=1.0 / tip_root_factor(rt) ** 2))
# total resistance reduction at each ship's own reference resistance
for r in rib_rows:
    if r["hull"].startswith("10 m"):
        r["total_resistance_reduction"] = None
        continue
    h = holtrop([x for x in SHIPS if x["name"] == r["hull"]][0], r["V_m_s"])
    share = h["Rf_N"] / h["Rt_N"]
    r["skin_friction_share_of_total"] = share
    r["total_resistance_reduction"] = r["skin_friction_reduction"] * share
R["section3_riblets"] = dict(inputs=dict(r_tip_over_s=RTIP, peak_sharp_reduction=DR_PEAK_SHARP, height_over_spacing=H_OVER_S,
                                         s_plus_optimum=SP15), rows=rib_rows)

# =====================================================================
# 4. Combined stack
# =====================================================================
FREIGHT = {"100 m coastal feeder": 25.0, "200 m Panamax-class cargo ship": 20.0, "300 m ocean container ship": 15.0}  # ASSUMED USD per t per voyage
VOYAGES = {"100 m coastal feeder": 100.0, "200 m Panamax-class cargo ship": 40.0, "300 m ocean container ship": 24.0}  # ASSUMED laden voyages per year
RT_CHOSEN = 0.05
FOUL_SENSOR_SAVE = 0.01     # ASSUMED fuel saving from earlier cleaning triggered by fouling sensor
STOWED_COLLAR_PENALTY = 0.002  # ASSUMED stowed-collar drag share of total resistance

def pick_structure(ss):
    c = ss["cases"]["steel hexcomb"]["lightest_matching_local_bending_and_axial_area"]
    if c is None:
        c = ss["cases"]["steel hexcomb"]["lightest_matching_local_bending"]
    return c

comb = []
for s in SHIPS:
    V = s["Vs_kt"] * KT
    h = holtrop(s, V)
    Rt0 = h["Rt_N"]
    # bow: volume-feasible sleek slightly rounded bow at service speed
    best = None
    for ha in ANGLES:
        if ha > 18.0:
            continue
        a = entrance_length(s, ha)
        extra_len = max(0.0, a - s["L"] / 2.0)
        vol_change = wedge_volume(s, s["iE_ref"]) - wedge_volume(s, ha)
        if extra_len > 0.0 or -vol_change > 0.05 * s["disp_m3"]:
            continue
        hh = holtrop(s, V, iE=ha, L=s["L"])
        for r in (0.05, 0.15, 0.30):
            R_aw = stawave1(s, 2.0) * math.sin(math.radians(ha)) / math.sin(math.radians(s["iE_ref"]))
            R_nose = 0.5 * RHO_SW * V * V * CD_NOSE * (2.0 * r) * s["T"] * NOSE_DRAG_FACTOR
            tot = hh["Rt_N"] + R_aw + R_nose
            if best is None or tot < best[0]:
                best = (tot, ha, r, hh["Rt_N"], vol_change)
    ref_aw = stawave1(s, 2.0) + 0.5 * RHO_SW * V * V * CD_NOSE * (2.0 * s["stem_r_ref"]) * s["T"] * NOSE_DRAG_FACTOR
    ref_tot_waves = Rt0 + ref_aw
    bow_saving_waves = 1.0 - best[0] / ref_tot_waves
    bow_saving_calm = 1.0 - best[3] / Rt0
    bow_vol = best[4]
    # riblets
    Re = V * s["L"] / NU_SW
    Cf = cf_ittc(Re)
    ut = V * math.sqrt(Cf / 2)
    s15 = 15 * NU_SW / ut
    dr = DR_PEAK_SHARP * retention(RT_CHOSEN)
    rib_total = dr * h["Rf_N"] / Rt0
    # structure
    ss = [x for x in ship_summ if x["ship"] == s["name"]][0]
    pc = pick_structure(ss)
    if pc is None:
        cl = ss["closest_steel_hexcomb_in_sweep"]
        stf = ss["stiffened"]
        panel_net = stf["mass_total_kg_m2"] - cl["mass_kg_m2"] - FRAME_KEEP * stf["mass_frame_kg_m2"] - DETAIL_ALLOW * cl["mass_kg_m2"]
        pc = dict(panel=cl, net_saved_hull_girder_basis_t=None, net_saved_local_bending_basis_t=None, panel_net_saving_kg_m2=panel_net)
    net_g = pc["net_saved_hull_girder_basis_t"]
    net_l = pc["net_saved_local_bending_basis_t"]
    panel_net_kg = pc["panel_net_saving_kg_m2"]
    # displacement effect: lighter ship at equal payload -> lower displacement -> resistance scales about displacement^(2/3) for friction
    disp_frac = max(net_g or 0.0, 0.0) / s["disp_t"]
    weight_saving = (2.0 / 3.0) * disp_frac * (h["Rf_N"] + h["Ra_N"]) / Rt0
    collar_pen = STOWED_COLLAR_PENALTY
    total_saving = 1.0 - (1.0 - rib_total) * (1.0 - max(bow_saving_waves, 0.0)) * (1.0 - weight_saving) * (1.0 - FOUL_SENSOR_SAVE) * (1.0 + collar_pen)
    fuel_day = Rt0 * V / 1000.0 / ETA_D * 24.0 * SFOC / 1000.0
    fuel_year = fuel_day * DAYS
    saved_t = fuel_year * total_saving
    payload_extra = max(net_g or 0.0, 0.0)
    revenue = payload_extra * FREIGHT[s["name"]] * VOYAGES[s["name"]]
    comb.append(dict(ship=s["name"], service_speed_kt=s["Vs_kt"], Fn=h["Fn"], Rt_reference_N=Rt0,
                     fuel_t_per_day_reference=fuel_day, fuel_t_per_year_reference=fuel_year,
                     bow_half_angle_deg=best[1], bow_r_m=best[2], bow_forebody_volume_change_m3=bow_vol,
                     bow_saving_in_Hs2_head_sea=bow_saving_waves, bow_saving_calm=bow_saving_calm,
                     riblet_spacing_s15_um=s15 * 1e6, riblet_r_tip_over_s=RT_CHOSEN, riblet_skin_friction_reduction=dr,
                     riblet_total_resistance_reduction=rib_total,
                     structure_net_saved_hull_girder_basis_t=net_g, structure_net_saved_local_basis_t=net_l,
                     structure_panel_net_saving_kg_m2=panel_net_kg,
                     structure_panel=(pc["panel"] if pc else None),
                     weight_effect_on_resistance=weight_saving,
                     fouling_sensor_saving_assumed=FOUL_SENSOR_SAVE, stowed_collar_penalty_assumed=collar_pen,
                     combined_resistance_saving=total_saving,
                     fuel_saved_t_per_year=saved_t, fuel_cost_saved_usd_per_year=saved_t * FUEL_PRICE,
                     co2_cut_t_per_year=saved_t * CF_CO2,
                     extra_payload_t=payload_extra, extra_TEU_at_14t=payload_extra / TEU_T,
                     freight_usd_per_t=FREIGHT[s["name"]], laden_voyages_per_year=VOYAGES[s["name"]],
                     extra_cargo_revenue_usd_per_year=revenue))
R["section4_combined"] = dict(inputs=dict(days_per_year=DAYS, fuel_price_usd_per_t=FUEL_PRICE, sfoc_kg_per_kWh=SFOC,
                                          eta_d=ETA_D, co2_factor=CF_CO2, riblet_r_tip_over_s=RT_CHOSEN,
                                          fouling_sensor_saving=FOUL_SENSOR_SAVE, stowed_collar_penalty=STOWED_COLLAR_PENALTY),
                              rows=comb)

# collar scaled from prior 10 m run: baffled collar roll/heave damping; scale by waterplane and lever [MODELED scaling]
prior = dict(roll_energy_baffled_J=94.6672, heave_energy_baffled_J=278.219, slap_baffled_J_m2=628.239,
             slap_smooth_J_m2=62.8239, stowed_drag_share_of_friction=0.188852, craft_L_m=10.0, craft_B_m=3.0)  # prior run values
col = []
for s in SHIPS:
    scale_len = s["L"] / prior["craft_L_m"]
    # energy dissipated by drag plates scales with rho, Cd, area, velocity^3, time; area scales with L^2, lever with L for roll
    area_ratio = (s["L"] * s["B"]) / (prior["craft_L_m"] * prior["craft_B_m"])
    col.append(dict(ship=s["name"], area_ratio_vs_10m_craft=area_ratio,
                    roll_energy_per_cycle_scaled_J=prior["roll_energy_baffled_J"] * area_ratio * scale_len,
                    heave_energy_per_cycle_scaled_J=prior["heave_energy_baffled_J"] * area_ratio,
                    note="geometric scaling only; ship roll and heave amplitudes differ from the craft"))
R["section4_combined"]["collar_scaled"] = dict(prior=prior, rows=col)

# MHD fouling sensor carried from prior run
R["section4_combined"]["mhd_sensor_prior"] = dict(B_T=0.5, jet_m_s=42.9583, V_oc_V=0.429583, matched_power_W=0.00692031,
                                                  light_biofilm_loaded_change_dB=-0.827854, scaled_loaded_change_dB=-7.9588,
                                                  note="prior run STATIC-DAMPENER-ACDC-ROD-DEC11 values, reused as inputs")

# =====================================================================
# 5. Cross-family rounded-tip micro-riblets
# =====================================================================
def f_haaland(Re, rel=0.0):
    if Re < 2300.0:
        return 64.0 / Re
    return (-1.8 * math.log10((rel / 3.7) ** 1.11 + 6.9 / Re)) ** -2

def u_tau_pipe(U, f):
    return U * math.sqrt(f / 8.0)

def duct_cf_flat(Re):
    return cf_ittc(Re)

cross = []

def add_turb(family, case, fluid, rho, nu, U, L_or_D, Dh, length, kind, wall_area, note=""):
    if kind == "duct":
        Re = U * Dh / nu
        f = f_haaland(Re)
        ut = u_tau_pipe(U, f)
        base_fric = f / 4.0          # Fanning = Darcy / 4
        kind = "flat"
    elif kind == "pipe":
        Re = U * Dh / nu
        f = f_haaland(Re)
        ut = u_tau_pipe(U, f)
        base_fric = f
    else:
        Re = U * L_or_D / nu
        Cf = duct_cf_flat(Re)
        ut = U * math.sqrt(Cf / 2.0)
        base_fric = Cf
    s15 = 15.0 * nu / ut
    q = 0.5 * rho * U * U
    out = dict(family=family, case=case, fluid=fluid, U_m_s=U, Re=Re, regime=("turbulent" if Re >= 2300 else "laminar"),
               friction_coeff=base_fric, u_tau_m_s=ut, spacing_s15_um=s15 * 1e6, length_m=length, Dh_m=Dh, note=note)
    tips = []
    for rt in (0.00, 0.02, 0.05):
        dr = DR_PEAK_SHARP * retention(rt)
        if kind == "pipe":
            f_new = base_fric * (1 - dr)
            dp0 = base_fric * length / Dh * q
            dp1 = f_new * length / Dh * q
            # flow gained at equal head: Q scales as 1/sqrt(f) for fully rough-independent turbulent, iterate
            Q_ratio = math.sqrt(base_fric / f_new)
            for _ in range(50):
                Re2 = Re * Q_ratio
                f2 = f_haaland(Re2) * (1 - dr)
                Q_ratio = math.sqrt(base_fric * 1.0 / f2) * 1.0
            tips.append(dict(r_tip_over_s=rt, r_tip_um=rt * s15 * 1e6, retention=retention(rt), friction_reduction=dr,
                             f_with_riblets=f_new, head_loss_Pa_smooth=dp0, head_loss_Pa_riblets=dp1,
                             head_loss_cut_pct=100.0 * dr, flow_gain_equal_head_pct=100.0 * (Q_ratio - 1.0),
                             pumping_power_cut_equal_flow_pct=100.0 * dr))
        else:
            tips.append(dict(r_tip_over_s=rt, r_tip_um=rt * s15 * 1e6, retention=retention(rt), friction_reduction=dr,
                             Cf_with_riblets=base_fric * (1 - dr), fan_or_drag_power_cut_pct=100.0 * dr))
    out["tips"] = tips
    cross.append(out)
    return out

# 039/042 air ducts
add_turb("039/042 air", "transport duct, high Re", "air", RHO_AIR, NU_AIR, 10.0, 20.0, 0.5, 20.0, "duct", None,
         "straight transport duct, flat-plate Cf on duct length")
add_turb("039/042 air", "heat-transfer duct wall", "air", RHO_AIR, NU_AIR, 10.0, 20.0, 0.05, 2.0, "duct", None,
         "heat-transfer wall; riblets lower near-wall mixing")
# 040 freshwater pipe
add_turb("040 freshwater", "hydraulic pipe 0.2 m", "fresh water", RHO_FW, NU_FW, 3.0, None, 0.2, 100.0, "pipe", None)
add_turb("040 freshwater", "hydraulic-ram drive pipe 0.1 m", "fresh water", RHO_FW, NU_FW, 2.0, None, 0.1, 50.0, "pipe", None)
# 048/050 manifolds
add_turb("048/050 liquid cooling", "turbulent supply manifold 40 mm", "fresh water", RHO_FW, NU_FW, 2.0, None, 0.04, 5.0, "pipe", None)
add_turb("048/050 liquid cooling", "turbulent return manifold 25 mm", "fresh water", RHO_FW, NU_FW, 3.0, None, 0.025, 5.0, "pipe", None)
# 064 intake
add_turb("064 seawater", "internal seawater Venturi / intake duct 0.02 m", "seawater", RHO_SW, NU_SW, 42.9583, None, 0.02, 0.5, "pipe", None,
         "jet speed carried from prior run")
# 064 10 m hull
add_turb("064 seawater", "10 m craft hull at 2.5 m/s", "seawater", RHO_SW, NU_SW, 2.5, 10.0, None, 10.0, "flat", None)

# laminar microchannels 048/050
lam = []
for Dh_mm, U in ((1.0, 0.5), (1.0, 1.0), (2.0, 0.5), (0.5, 1.0)):
    Dh = Dh_mm * 1e-3
    Re = U * Dh / NU_FW
    f = 64.0 / Re
    # V-groove riblets, 90 deg, height h = s/2: wetted perimeter grows by sqrt(2) on grooved wall; laminar dp scales with perimeter for same area only if Dh changes
    perim_ratio = math.sqrt(2.0)
    # for laminar duct, f Re depends on shape; use perimeter increase as friction increase lower bound for fully grooved wall [MODELED]
    lam.append(dict(Dh_mm=Dh_mm, U_m_s=U, Re=Re, regime=("laminar" if Re < 2300 else "turbulent"), f_smooth=f,
                    grooved_wetted_perimeter_ratio=perim_ratio,
                    laminar_friction_increase_pct_full_groove=100.0 * (perim_ratio - 1.0),
                    viscous_length_um=None))
R["section5_cross_family"] = dict(turbulent=cross, laminar_microchannels=lam)

# 064 intake cavitation and wear
V_jet = 42.9583
intake = [c for c in cross if c["case"].startswith("internal seawater")][0]
p_dyn = 0.5 * RHO_SW * V_jet ** 2
# cavitation number sigma = (p_local - p_v) / (0.5 rho V^2); local static pressure at intake from 100 m depth carried: gauge 1.00518e6 Pa
p_local_abs = PV - 2339.0 + 1.00518e6 - p_dyn     # ASSUMED: static pressure = ambient at depth minus dynamic pressure (Bernoulli, inlet loss ignored)
sigma = (p_local_abs - 2339.0) / p_dyn
# groove-scale pressure: riblet valley pressure lower by about Cp 0.1 of dynamic [ASSUMED]
sigma_valley = (p_local_abs - 0.1 * p_dyn - 2339.0) / p_dyn
wall_shear = RHO_SW * intake["u_tau_m_s"] ** 2
R["section5_cross_family"]["intake_064"] = dict(V_jet_m_s=V_jet, dynamic_pressure_Pa=p_dyn,
                                                local_static_pressure_abs_Pa=p_local_abs,
                                                cavitation_number=sigma, cavitation_number_valley=sigma_valley,
                                                wall_shear_Pa=wall_shear, spacing_s15_um=intake["spacing_s15_um"],
                                                tip_radius_0p05_um=0.05 * intake["spacing_s15_um"],
                                                note="100 m gauge head 1.00518e6 Pa carried from prior run")

# heat-transfer comparison for riblets vs dimples
# Reynolds analogy: Stanton ~ Cf / 2 for smooth wall (Pr about 0.7); riblets reduce momentum transfer; heat transfer falls by about half the drag change [ASSUMED]
heat = []
for dr_skin in (DR_PEAK_SHARP * retention(0.0), DR_PEAK_SHARP * retention(0.02), DR_PEAK_SHARP * retention(0.05)):
    nu_ratio = 1.0 - 0.5 * dr_skin
    f_ratio = 1.0 - dr_skin
    tpf = nu_ratio / f_ratio ** (1 / 3)
    heat.append(dict(skin_friction_reduction=dr_skin, Nu_over_Nu0=nu_ratio, f_over_f0=f_ratio, TPF=tpf))
R["section5_cross_family"]["heat_transfer"] = dict(rows=heat, dimple_TPF_published_point=[1.63988, 1.77625],
                                                   note="dimple TPF from HOTSPOT-COATING-DIMPLES-SWEEP-DEC11")

# placement map
R["section5_cross_family"]["placement"] = [
    dict(wall="rounded-tip micro-riblets", where="turbulent low-drag transport walls: cargo hull skin, 039/042 transport ducts, 040 pipes, 048/050 turbulent manifolds, 064 hull and intake"),
    dict(wall="concave dimples", where="heat-transfer walls where mixing raises heat transfer more than friction, 039/042 heat-transfer ducts, cooling plates in turbulent flow"),
    dict(wall="smooth walls", where="laminar microchannels (Re below 2300), 048/050 cold-plate microchannels, where grooves add wetted area"),
]

def clean(o):
    if isinstance(o, dict):
        return {k: clean(v) for k, v in o.items()}
    if isinstance(o, list):
        return [clean(v) for v in o]
    if isinstance(o, (np.floating,)):
        return float(o)
    if isinstance(o, (np.integer,)):
        return int(o)
    if isinstance(o, (np.bool_,)):
        return bool(o)
    return o

os.makedirs(os.path.join(ROOT, "results"), exist_ok=True)
with open(os.path.join(ROOT, "results", "sim_064_cargo_hull.json"), "w") as fh:
    json.dump(clean(R), fh, indent=1, sort_keys=True)
    fh.write("\n")
print("written")
