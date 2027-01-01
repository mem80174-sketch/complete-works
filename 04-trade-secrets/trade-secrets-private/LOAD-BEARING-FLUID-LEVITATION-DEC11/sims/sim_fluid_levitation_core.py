#!/usr/bin/env python3
# PRIVATE - TRADE SECRET - DO NOT SHARE
# ref-item Load-bearing core: zero-contact fluid / field levitation, plus Switchoff 7-path upgrade
# and "Pasta-Maker" piggyback extrusion. .
# Paper models only. Deterministic: fixed seeds 157 / 1570 / 5157, no clock reads.
# Tags: [PUBLISHED] literature value (recalled, re-verify before citing), [MODELED] simulation output,
# [DERIVED] closed form from stated inputs, [ASSUMED] input chosen for this run.
import json, math, os, itertools
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "results", "sim_fluid_levitation_core.json")
f = float
MU0 = 4e-7 * math.pi
EPS0 = 8.8541878128e-12
G = 9.80665

W3 = {"aerogel_band_mean_dB": -106.926, "aerogel_worst_dB": -44.3275, "aerogel_SF": 0.01, "aerogel_impact_N": 303592.0,
      "nanolattice_QZS_band_mean_dB": -83.2222, "nanolattice_QZS_worst_dB": -27.5387, "nanolattice_QZS_SF": 6.0,
      "nanolattice_QZS_impact_N": 33461.0, "aerogel_QZS_columns_1pct_band_mean_dB": -105.901,
      "aerogel_QZS_columns_1pct_worst_dB": -44.3634, "gap_worst_dB": 16.7888,
      "switchoff_2of5_owner": 0.997175, "switchoff_phone_lost": 0.945, "piggyback_attack_mode_catch": 0.507239,
      "piggyback_energy_audit_H1024": 0.494503}
R = {"meta": {"task": "ref-item-157 load-bearing fluid / field levitation core + Switchoff 7-path + Pasta-Maker extrusion",
              "inventor": "the project", "seeds": [157, 1570, 5157],
              "note": "paper models; every result needs hardware prototyping, bench tests and red-teaming",
              "wave3_anchors": W3}}

# =====================================================================
# A. Wave-3 stack metric (copied model) extended with spring and parallel elements
# =====================================================================
MAT = {
    "soil": (1800.0, 0.2e9, 1.0, 0.05), "steel": (7850.0, 200e9, 1.0, 0.001),
    "carbon_nanolattice": (300.0, 3e9, 1.0, 0.02), "diamond_lonsdaleite_coat": (3510.0, 1050e9, 1.0, 0.0005),
    "graphene_aerogel_10kgm3": (10.0, 1e5, 1.0, 0.1),
    # fluids as compressional layers: rho, bulk modulus K, 1, loss  [ASSUMED / PUBLISHED approx, re-verify]
    "water_20C": (998.0, 2.2e9, 1.0, 0.001),
    "ferrofluid_oil_based": (1200.0, 1.3e9, 1.0, 0.01),
    "galinstan_liquid_metal": (6440.0, 6440.0 * 2730.0 ** 2, 1.0, 0.001),
    "superfluid_He4_1p5K": (145.0, 145.0 * 238.0 ** 2, 1.0, 0.0001),
}
def nanolattice_gel_qzs(phi=0.002, q=0.005):
    gel = (1100.0, 2e6, 0.8)
    rho = phi * 1500.0 + (1 - phi) * gel[0]
    E = phi * 30e9 + (1 - phi) * gel[1]
    eta = (phi * 30e9 * 0.02 + (1 - phi) * gel[1] * gel[2]) / E
    return (rho, E, q, eta)
MAT["nanolattice_gel_phi0.002_QZS_q0.005"] = nanolattice_gel_qzs()

def props(m):
    rho, E, q, eta = MAT[m]
    Ed = q * E * (1 + 1j * eta)
    c = np.sqrt(Ed / rho)
    return rho, Ed, c, rho * c

def abcd(el, w):
    kind = el[0]
    if kind == "layer":
        rho, Ed, c, Z = props(el[1]); d = el[2]; k = w / c
        return np.array([[np.cos(k * d), 1j * Z * np.sin(k * d)], [1j * np.sin(k * d) / Z, np.cos(k * d)]])
    if kind == "spring":  # massless areal spring s (N/m3) with loss eta
        s = el[1] * (1 + 1j * el[2])
        return np.array([[1.0, 0.0], [1j * w / s, 1.0]], dtype=complex)
    if kind == "parallel":  # forces add, same end velocities: impedance matrices add
        Zs = np.zeros((2, 2), dtype=complex)
        for sub in el[1]:
            M = chain(sub, w)
            A, B, C, Dd = M[0, 0], M[0, 1], M[1, 0], M[1, 1]
            Zs += np.array([[A / C, B - A * Dd / C], [1 / C, -Dd / C]])
        C = 1 / Zs[1, 0]; Dd = -Zs[1, 1] * C; A = Zs[0, 0] * C; B = Zs[0, 1] + A * Dd / C
        return np.array([[A, B], [C, Dd]])
    raise ValueError(kind)

def chain(els, w):
    M = np.eye(2, dtype=complex)
    for el in els:
        M = M @ abcd(el, w)
    return M

FREQS = np.logspace(math.log10(20), math.log10(5000), 160)
def stack_T(els):
    Z0 = props("soil")[3]; Zn = props("steel")[3]
    out = []
    for fr in FREQS:
        M = chain(els, 2 * math.pi * fr)
        den = M[0, 0] + M[0, 1] / Zn + Z0 * M[1, 0] + Z0 * M[1, 1] / Zn
        T = abs(2.0 / den) ** 2 * (Z0 / Zn).real
        out.append(10 * math.log10(max(T, 1e-300)))
    return np.array(out)

def rev(soft1, soft2):
    # Wave-3 reversed geometry: soil | soft 0.30 | crust 0.15 | soft 0.25 | fill 0.15 | stiff 0.15 | steel
    return [soft1, ("layer", "carbon_nanolattice", 0.15), soft2, ("layer", "carbon_nanolattice", 0.15),
            ("layer", "diamond_lonsdaleite_coat", 0.15)]

P_DESIGN = 1.0e6  # Pa, Wave-3 design static pressure [ASSUMED, Wave 3]
M_AREAL = P_DESIGN / G  # kg/m2 carried at design load [DERIVED]
def s_for_f0(f0, P=P_DESIGN):
    return (P / G) * (2 * math.pi * f0) ** 2  # areal stiffness giving payload natural frequency f0 [DERIVED]
def spring_pair(f0, eta):
    s = s_for_f0(f0)
    return ("spring", 2 * s, eta), ("spring", 2 * s, eta)  # two springs in series = s

def sdof(f0, eta):
    r = FREQS / f0
    T = np.abs((1 + 1j * eta) / (1 - r ** 2 + 1j * eta))
    d = 20 * np.log10(T)
    return f(d.mean()), f(d.max())

A = {"assumptions": {
    "stack_metric": "Wave-3 1-D compressional transfer-matrix stack, soil to steel, band 20 Hz to 5 kHz, 160 log points (model copied from Wave 3); the two soft layers are replaced by the levitation gap element",
    "sdof_metric": "single-degree payload on the levitation spring, transmissibility |(1+j eta)/(1-(f/f0)^2+j eta)| over the same band",
    "design_pressure_Pa_ASSUMED_W3": P_DESIGN, "areal_mass_kg_m2_DERIVED": M_AREAL,
    "spring_loss_eta_magnetic_ASSUMED": 0.01, "spring_loss_eta_air_vessel_ASSUMED": 0.05}}

# reproduction check of Wave-3 anchors
aero = stack_T(rev(("layer", "graphene_aerogel_10kgm3", 0.30), ("layer", "graphene_aerogel_10kgm3", 0.25)))
nlq = stack_T(rev(("layer", "nanolattice_gel_phi0.002_QZS_q0.005", 0.30), ("layer", "nanolattice_gel_phi0.002_QZS_q0.005", 0.25)))
A["reproduction_check"] = {"aerogel_band_mean_dB": f(aero.mean()), "aerogel_worst_dB": f(aero.max()),
                           "nanolattice_QZS_band_mean_dB": f(nlq.mean()), "nanolattice_QZS_worst_dB": f(nlq.max())}

# ---------- A1 diamagnetic ----------
DIA = {"water": (-9.05e-6, 998.0), "pyrolytic_graphite_perp": (-4.5e-4, 2200.0), "bismuth": (-1.66e-4, 9780.0)}
A1 = {"chi_SI_volume_PUBLISHED_approx": {k: v[0] for k, v in DIA.items()}, "materials": {}}
for name, (chi, rho) in DIA.items():
    BdB = MU0 * rho * G / abs(chi)  # T2/m to float the material itself [DERIVED]
    row = {"B_dBdz_to_float_T2_per_m_DERIVED": f(BdB), "density_kg_m3": rho}
    for B in [1.4, 16.0, 45.5]:
        Pm = abs(chi) * B * B / (2 * MU0)  # max lift pressure, field B on the lower face, ~0 above [DERIVED bound]
        row["B%gT" % B] = {"max_lift_pressure_Pa": f(Pm), "lift_kg_per_m2": f(Pm / G),
                           "self_floating_thickness_m": f(Pm / (rho * G)), "SF_at_1MPa": f(Pm / P_DESIGN)}
    row["B_needed_to_float_1MPa_core_T_DERIVED"] = f(math.sqrt(2 * MU0 * P_DESIGN / abs(chi)))
    A1["materials"][name] = row
A1["field_notes"] = {"1.4T": "NdFeB Halbach surface, 0 W [ASSUMED achievable]", "16T": "Berry and Geim class frog levitation field in a resistive Bitter magnet [PUBLISHED approx, magnet power a few MW, re-verify]",
                     "45.5T": "highest DC field reported (NHMFL 2019, HTS insert test coil) [PUBLISHED approx, re-verify]"}
# PM floating stabilized by diamagnetic plates: stable only if diamagnetic stiffness beats the PM negative stiffness
lam_ratio = 10.0  # PM field decay length / diamagnetic plate field decay length [ASSUMED]
Pdia_g = A1["materials"]["pyrolytic_graphite_perp"]["B1.4T"]["max_lift_pressure_Pa"]
A1["PM_float_diamagnetic_stabilized"] = {"lambda_ratio_ASSUMED": lam_ratio,
    "max_stable_load_Pa_DERIVED": f(Pdia_g * lam_ratio), "SF_at_1MPa": f(Pdia_g * lam_ratio / P_DESIGN),
    "PM_repulsion_pressure_bound_1p2T_Pa_DERIVED": f(1.2 ** 2 / (2 * MU0)),
    "note": "the PM could carry ~0.573 MPa but Earnshaw makes it unstable in at least one axis; graphite plates restore stability only up to the diamagnetic stiffness"}
# isolation: exponential field decay length lam -> f0 = sqrt(2 g / lam) / (2 pi) [DERIVED], independent of material
A1["isolation"] = {}
for lam in [0.002, 0.01, 0.05]:
    f0 = math.sqrt(2 * G / lam) / (2 * math.pi)
    st = stack_T(rev(*spring_pair(f0, 0.01)))
    sm, sw = sdof(f0, 0.01)
    A1["isolation"]["decay_length_%gm" % lam] = {"f0_Hz_DERIVED": f(f0), "stack_band_mean_dB": f(st.mean()), "stack_worst_dB": f(st.max()),
                                                 "sdof_band_mean_dB": sm, "sdof_worst_dB": sw}
A["A1_diamagnetic"] = A1

# ---------- A2 ferrofluid, superconducting, floating on water ----------
A2 = {}
Ms = 3.2e4; Bff = 1.2  # ferrofluid saturation magnetization A/m [ASSUMED typical], magnet field T [ASSUMED]
Pff = Ms * Bff  # mu0 Ms H with H ~ B/mu0 [DERIVED bound]
st_ff = stack_T(rev(("layer", "ferrofluid_oil_based", 0.30), ("layer", "ferrofluid_oil_based", 0.25)))
K_ff = MAT["ferrofluid_oil_based"][1]
f0_ff = math.sqrt(K_ff / 0.55 / M_AREAL) / (2 * math.pi)
A2["ferrofluid_second_order_buoyancy"] = {"Ms_A_per_m_ASSUMED": Ms, "B_T_ASSUMED": Bff, "max_pressure_Pa_DERIVED": f(Pff),
    "SF_at_1MPa": f(Pff / P_DESIGN), "stack_band_mean_dB_enclosed_0p55m": f(st_ff.mean()), "stack_worst_dB_enclosed_0p55m": f(st_ff.max()),
    "enclosed_fluid_f0_Hz_DERIVED": f(f0_ff), "sdof_enclosed": sdof(f0_ff, 0.01),
    "note": "the floated magnet rides on liquid: the carrier liquid transmits compressional waves; stable (no Earnshaw problem) but a fluid load path"}
st_w = stack_T(rev(("layer", "water_20C", 0.30), ("layer", "water_20C", 0.25)))
f0_w = math.sqrt(MAT["water_20C"][1] / 0.55 / M_AREAL) / (2 * math.pi)
A2["float_on_water"] = {"enclosed_water_stack_band_mean_dB": f(st_w.mean()), "enclosed_water_stack_worst_dB": f(st_w.max()),
    "enclosed_water_f0_Hz_DERIVED": f(f0_w), "sdof_enclosed": sdof(f0_w, 0.001),
    "free_surface_float_vertical_transmissibility_DERIVED": 1.0,
    "free_surface_float_vertical_dB_DERIVED": 0.0,
    "draft_needed_at_1MPa_m_DERIVED": f(P_DESIGN / (998.0 * G)),
    "water_wavelength_at_20Hz_m_DERIVED": f(math.sqrt(2.2e9 / 998.0) / 20.0),
    "note": "a pool whose floor accelerates acts like a pool in stronger gravity; a floating body rides with it (column rigid when wavelength >> depth). Horizontal: no shear path except viscosity and waves"}
A2["superconducting"] = {"cryo": {"heat_leak_W_per_m2_ASSUMED": 2.0, "specific_power_77K_W_per_W_ASSUMED": 15.0,
    "wall_power_W_per_m2_DERIVED": 30.0}, "capacity": {}, "isolation": {}}
A2["superconducting"]["capacity"]["YBCO_bulk_PM_bearing_77K"] = {"pressure_Pa_ASSUMED": 1.0e5, "SF_at_1MPa": 0.1}
for Bt in [3.0, 5.0]:
    Pb = Bt * Bt / (2 * MU0); util = 0.3
    A2["superconducting"]["capacity"]["trapped_field_%gT_50K_util0.3" % Bt] = {"pressure_bound_Pa_DERIVED": f(Pb),
        "usable_pressure_Pa_ASSUMED_util": f(Pb * util), "SF_at_1MPa": f(Pb * util / P_DESIGN)}
A2["superconducting"]["capacity"]["record_trapped_field_PUBLISHED_approx"] = "17.6 T in bulk GdBCO at 26 K (Durrell 2014), re-verify"
for f0 in [3.0, 1.0, 0.5]:
    st = stack_T(rev(*spring_pair(f0, 0.01)))
    sm, sw = sdof(f0, 0.01)
    A2["superconducting"]["isolation"]["f0_%gHz" % f0] = {"stack_band_mean_dB": f(st.mean()), "stack_worst_dB": f(st.max()),
        "sdof_band_mean_dB": sm, "sdof_worst_dB": sw}
A["A2_ferrofluid_SC_water"] = A2

# ---------- A3 electrostatic, AC EDS, MHD ----------
A3 = {"electrostatic_static": {}, "EDS_AC_eddy": {}, "MHD_JxB": {}}
for name, er, Ebd, sigma in [("vacuum_mm_gap", 1.0, 3e7, 0.0), ("air_1atm", 1.0, 3e6, 0.0), ("transformer_oil", 2.2, 1e7, 1e-12),
                             ("deionized_water_pulsed_us", 80.0, 3e7, 5.5e-6), ("tap_water", 80.0, 3e7, 0.05)]:
    P = 0.5 * EPS0 * er * Ebd ** 2
    A3["electrostatic_static"][name] = {"eps_r": er, "E_breakdown_V_per_m_ASSUMED_or_PUBLISHED_approx": Ebd,
        "max_pressure_Pa_DERIVED": f(P), "lift_kg_per_m2": f(P / G), "SF_at_1MPa": f(P / P_DESIGN),
        "joule_W_per_m3_at_Ebd_DERIVED": f(sigma * Ebd ** 2), "joule_W_per_m2_1mm_gap_DERIVED": f(sigma * Ebd ** 2 * 1e-3)}
A3["electrostatic_static"]["E_needed_vacuum_for_1MPa_V_per_m_DERIVED"] = f(math.sqrt(2 * P_DESIGN / EPS0))
A3["electrostatic_static"]["note"] = "Earnshaw: static charges cannot hold a stable float; needs active feedback (as in gram-scale electrostatic levitators) or AC"
st_es = stack_T(rev(*spring_pair(1.0, 0.01)))
A3["electrostatic_static"]["active_f0_1Hz_isolation"] = {"stack_band_mean_dB": f(st_es.mean()), "stack_worst_dB": f(st_es.max()),
    "sdof": sdof(1.0, 0.01), "note": "controller-set stiffness [ASSUMED]; sensor noise floor not modeled"}
sig_al = 3.77e7
for fr in [50.0, 1000.0]:
    w = 2 * math.pi * fr
    dlt = math.sqrt(2 / (MU0 * sig_al * w))
    for P in [1e4, 1e5, 1e6]:
        A3["EDS_AC_eddy"]["Al_plate_%gHz_P%gPa" % (fr, P)] = {"skin_depth_m_DERIVED": f(dlt), "plate_loss_W_per_m2_DERIVED": f(P * w * dlt),
            "B_peak_T_DERIVED": f(math.sqrt(4 * MU0 * P)), "SF_at_1MPa": f(P / P_DESIGN)}
f0_eds = math.sqrt(2 * G / 0.02) / (2 * math.pi)
st_eds = stack_T(rev(*spring_pair(f0_eds, 0.02)))
A3["EDS_AC_eddy"]["isolation_decay_0.02m"] = {"f0_Hz_DERIVED": f(f0_eds), "stack_band_mean_dB": f(st_eds.mean()),
    "stack_worst_dB": f(st_eds.max()), "sdof": sdof(f0_eds, 0.02)}
A3["EDS_AC_eddy"]["note"] = "loss per area = lift pressure x omega x skin depth [DERIVED]; coil copper loss not included (lower bound)"
for fl, sg in [("seawater", 5.0), ("galinstan", 3.46e6)]:
    for B in [1.0, 5.0]:
        h = 0.1
        J = P_DESIGN / (B * h)
        A3["MHD_JxB"]["%s_B%gT_h0.1m" % (fl, B)] = {"sigma_S_per_m": sg, "J_A_per_m2_for_1MPa_DERIVED": f(J),
            "joule_W_per_m2_for_1MPa_DERIVED": f(J * J * h / sg)}
st_gs = stack_T(rev(("layer", "galinstan_liquid_metal", 0.30), ("layer", "galinstan_liquid_metal", 0.25)))
A3["MHD_JxB"]["galinstan_fluid_layer_stack"] = {"band_mean_dB": f(st_gs.mean()), "worst_dB": f(st_gs.max()),
    "note": "JxB pushes the fluid; the core still rests on fluid pressure, so compressional waves pass"}
A["A3_electrostatic_EDS_MHD"] = A3

# ---------- A4 superfluid He-4 and hybrids ----------
rhoHe, cHe = 145.0, 238.0
ZHe = rhoHe * cHe; KHe = rhoHe * cHe ** 2
Zs = {"steel": 7850.0 * math.sqrt(200e9 / 7850.0), "concrete": 2400.0 * math.sqrt(30e9 / 2400.0), "water": 998.0 * math.sqrt(2.2e9 / 998.0)}
A4 = {"He4": {"Z_Pa_s_per_m_DERIVED": f(ZHe), "K_Pa_DERIVED": f(KHe), "lambda_point_K_PUBLISHED": 2.17,
      "melting_pressure_MPa_PUBLISHED_approx": 2.5, "static_strain_at_1MPa_linear_DERIVED": f(P_DESIGN / KHe)}, "interface": {}}
for k, Zw in Zs.items():
    t = 4 * Zw * ZHe / (Zw + ZHe) ** 2
    A4["interface"][k] = {"Z_wall": f(Zw), "single_interface_power_T_DERIVED": f(t), "single_interface_dB": f(10 * math.log10(t)),
                          "two_interfaces_incoherent_dB": f(20 * math.log10(t))}
st_he = stack_T(rev(("layer", "superfluid_He4_1p5K", 0.30), ("layer", "superfluid_He4_1p5K", 0.25)))
f0_he = math.sqrt(KHe / 0.55 / M_AREAL) / (2 * math.pi)
A4["He4_bulk_fill_0p55m"] = {"stack_band_mean_dB": f(st_he.mean()), "stack_worst_dB": f(st_he.max()), "f0_Hz_DERIVED": f(f0_he),
                            "sdof": sdof(f0_he, 0.0001)}
# shear: normal-fluid viscosity only; Couette coupling across gap d, payload areal mass M
eta_n = 1.3e-6  # Pa s normal-fluid viscosity near 1.5 K [ASSUMED, re-verify]
A4["shear"] = {}
for d in [0.001, 0.01]:
    w = 2 * math.pi * FREQS
    T = (eta_n / d) / np.abs(1j * w * M_AREAL + eta_n / d)
    dbs = 20 * np.log10(T)
    A4["shear"]["gap_%gm" % d] = {"band_mean_dB": f(dbs.mean()), "worst_dB": f(dbs.max()),
        "note": "fluid shear path only; any lateral guide spring or service line dominates"}
# hybrids
hyb = {}
sSC = s_for_f0(1.0)
el_sc = ("spring", 2 * sSC, 0.01)
st_h1 = stack_T(rev(el_sc, el_sc))
hyb["vacuum_gap_plus_SC_f0_1Hz"] = {"band_mean_dB": f(st_h1.mean()), "worst_dB": f(st_h1.max())}
el_par = ("parallel", [[el_sc], [("layer", "superfluid_He4_1p5K", 0.001)]])
st_h2 = stack_T(rev(el_par, el_par))
hyb["enclosed_He4_film_1mm_plus_SC_f0_1Hz"] = {"band_mean_dB": f(st_h2.mean()), "worst_dB": f(st_h2.max()),
    "He4_film_stiffness_N_per_m3_DERIVED": f(KHe / 0.001)}
for f0, nm in [(1.0, "1Hz"), (0.5, "0.5Hz")]:
    el = ("spring", 2 * s_for_f0(f0), 0.05)
    st = stack_T(rev(el, el))
    hyb["vacuum_gap_plus_air_vessel_QZS_" + nm] = {"band_mean_dB": f(st.mean()), "worst_dB": f(st.max()), "sdof": sdof(f0, 0.05)}
# flanking through service lines (steel bridging, Wave-3 column model)
col = stack_T([("layer", "steel", 1.0)])
for fa in [1e-4, 1e-5, 1e-6]:
    lin = (1 - fa) * 10 ** (st_h1 / 10) + fa * 10 ** (col / 10)
    d = 10 * np.log10(lin)
    hyb["vacuum_SC_1Hz_with_steel_service_flank_%g" % fa] = {"band_mean_dB": f(d.mean()), "worst_dB": f(d.max())}
A4["hybrids"] = hyb
# f0 and damping sweep for a magnetic QZS spring (SC bearing plus negative-stiffness magnets) in a vacuum gap
sw = {}
for f0 in [1.0, 0.5, 0.3, 0.2, 0.15, 0.1, 0.07, 0.05]:
    for eta in [0.01, 0.05, 0.2]:
        st = stack_T(rev(*spring_pair(f0, eta)))
        sm, swc = sdof(f0, eta)
        sw["f0_%gHz_eta%g" % (f0, eta)] = {"stack_band_mean_dB": f(st.mean()), "stack_worst_dB": f(st.max()), "sdof_band_mean_dB": sm, "sdof_worst_dB": swc,
            "linear_spring_static_sag_m_DERIVED": f(G / (2 * math.pi * f0) ** 2)}
A4["QZS_magnetic_sweep"] = sw
def worst_at(f0, eta):
    return stack_T(rev(*spring_pair(f0, eta))).max()
cross = {}
for eta in [0.05, 0.2]:
    lo, hi = 0.01, 1.0
    for _ in range(40):
        mid = math.sqrt(lo * hi)
        if worst_at(mid, eta) <= W3["aerogel_worst_dB"]:
            lo = mid
        else:
            hi = mid
    cross["eta%g" % eta] = {"f0_to_match_aerogel_worst_Hz_MODELED": f(lo), "worst_dB_at_that_f0": f(worst_at(lo, eta)),
        "aerogel_equivalent_areal_stiffness_N_per_m3_DERIVED": f(1e5 / 0.55),
        "linear_spring_static_sag_m_DERIVED": f(G / (2 * math.pi * lo) ** 2)}
A4["QZS_crossover_to_aerogel_worst"] = cross
best = stack_T(rev(*spring_pair(0.15, 0.2)))
fl = {}
for fa in [1e-4, 1e-5, 1e-6, 1e-7]:
    lin = (1 - fa) * 10 ** (best / 10) + fa * 10 ** (col / 10)
    d = 10 * np.log10(lin)
    fl["steel_service_flank_%g" % fa] = {"band_mean_dB": f(d.mean()), "worst_dB": f(d.max())}
A4["QZS_0.15Hz_eta0.2_with_service_flank"] = fl
A4["cryo"] = {"heat_leak_W_per_m2_ASSUMED": [0.1, 1.0], "specific_power_1p8K_W_per_W_ASSUMED": 1000.0,
              "carnot_1p8K_W_per_W_DERIVED": f((300 - 1.8) / 1.8), "wall_power_W_per_m2_DERIVED": [100.0, 1000.0]}
A["A4_superfluid_He4_hybrids"] = A4

# impact: 10 kg at 10 m/s onto a floated core of 1 m2 at design load [ASSUMED], support force = M w0 v_core [DERIVED]
IMP = {}
Mcore = M_AREAL * 1.0
vcore = 10.0 * 10.0 / (Mcore + 10.0)
for nm, f0, gap in [("SC_f0_1Hz_gap2mm", 1.0, 0.002), ("SC_f0_0.5Hz_gap2mm", 0.5, 0.002), ("diamag_f0_15.76Hz_gap0.5mm", math.sqrt(2 * G / 0.002) / (2 * math.pi), 0.0005),
                    ("air_vessel_f0_1Hz_gap20mm", 1.0, 0.02), ("He4_bulk_f0_%gHz" % round(f0_he, 4), f0_he, 0.05)]:
    w0 = 2 * math.pi * f0
    IMP[nm] = {"core_velocity_m_s": f(vcore), "excursion_m": f(vcore / w0), "gap_m_ASSUMED": gap,
               "bottoms_out": bool(vcore / w0 > gap), "support_peak_force_N_DERIVED": f(Mcore * w0 * vcore)}
A["impact_10kg_10ms_on_1m2_core"] = IMP
R["A_levitation"] = A

# =====================================================================
# S. Switchoff 7-path upgrade (Bat Phone in vault + 3rd phone)
# =====================================================================
PHONE_OK = 0.95
ONSITE = 0.5
BASE = [("P1_physical_analog_switch_breaker", 0.5, 0.001), ("P2_primary_phone_2way", 0.97, 0.0001),
        ("P3_primary_phone_3intent_lockscreen_pad", 0.97, 0.0001), ("P4_email_or_fax_out_of_band", 0.9, 0.001),
        ("P5_deadman_missed_checkin", 0.99, 0.0005)]
P6 = ("P6_bat_phone_locked_in_vault", 0.98, 1e-5)  # given owner on site [ASSUMED]
P7 = {"on_person": ("P7_third_phone_on_person", 0.97, 1e-4, 0.3),      # avail given not co-lost, spoof, P(co-lost | primary lost)
      "offsite_trustee": ("P7_third_phone_offsite_trustee", 0.9, 5e-4, 0.0)}
def switch_eval(npaths, k, v7="offsite_trustee", primary_lost=False, owner_unavail=0.0, override=False, trustee_acts=False):
    av = 0.0
    for phone in ([False] if primary_lost else [True, False]):
        pph = 1.0 if primary_lost else (PHONE_OK if phone else 1 - PHONE_OK)
        for onsite in [True, False]:
            pon = ONSITE if onsite else 1 - ONSITE
            co_opts = [(False, 1.0)]
            if npaths >= 7 and v7 == "on_person" and not phone:
                cl = P7[v7][3]; co_opts = [(True, cl), (False, 1 - cl)]
            for colost, pco in co_opts:
                avs = [1.0 if onsite else 0.0, BASE[1][1] if phone else 0.0, BASE[2][1] if phone else 0.0, BASE[3][1], BASE[4][1]]
                if npaths >= 6:
                    avs.append(P6[1] if onsite else 0.0)
                if npaths >= 7:
                    avs.append(0.0 if colost else P7[v7][1])
                pk = np.zeros(len(avs) + 1); pk[0] = 1.0
                for a in avs:
                    pk = np.concatenate([pk[:-1] * (1 - a), [0.0]]) + np.concatenate([[0.0], pk[:-1] * a])
                av += pph * pon * pco * pk[k:].sum()
    sp_list = [b[2] for b in BASE] + ([P6[2]] if npaths >= 6 else []) + ([P7[v7][2]] if npaths >= 7 else [])
    pk = np.zeros(len(sp_list) + 1); pk[0] = 1.0
    for s in sp_list:
        pk = np.concatenate([pk[:-1] * (1 - s), [0.0]]) + np.concatenate([[0.0], pk[:-1] * s])
    sp = pk[k:].sum()
    sp_override = 1 - (1 - sp) * (1 - BASE[4][2]) if override else sp
    if owner_unavail > 0:
        au = BASE[4][1] if (override or k <= 1) else 0.0
        if trustee_acts and npaths >= 7 and v7 == "offsite_trustee":
            au = 1 - (1 - au) * (1 - P7[v7][1]) if (override or k <= 1) else (BASE[4][1] * P7[v7][1] if k == 2 else 0.0)
        av = (1 - owner_unavail) * av + owner_unavail * au
    return f(av), f(sp), f(sp_override)
S = {"assumptions": {"base_paths_W3": [{"name": n, "avail": a, "spoof": s} for n, a, s in BASE], "primary_phone_ok_W3": PHONE_OK,
     "owner_on_site_ASSUMED": ONSITE, "P1_given_on_site": 1.0, "P6_bat_phone": {"avail_given_on_site_ASSUMED": P6[1], "spoof_ASSUMED": P6[2]},
     "P7_variants": {k: {"avail_ASSUMED": v[1], "spoof_ASSUMED": v[2], "co_lost_with_primary_ASSUMED": v[3]} for k, v in P7.items()},
     "note": "P1 and P6 share the on-site common cause; P2 and P3 share the primary phone; P1 marginal 0.5 as Wave 3"}, "results": {}}
S["results"]["W3_reproduce_2of5"] = switch_eval(5, 2)[:2]
S["results"]["W3_2of5_spoof_with_deadman_override"] = switch_eval(5, 2, override=True)[2]
S["results"]["W3_reproduce_2of5_primary_lost"] = switch_eval(5, 2, primary_lost=True)[0]
for v7 in ["offsite_trustee", "on_person"]:
    for n, k in [(6, 2), (7, 2), (7, 3)]:
        if n == 6 and v7 == "on_person":
            continue
        tag = "%d_of_%d" % (k, n) + ("" if n == 6 else "|" + v7)
        a, s, _ = switch_eval(n, k, v7)
        _, _, so = switch_eval(n, k, v7, override=True)
        al, _, _ = switch_eval(n, k, v7, primary_lost=True)
        au, _, _ = switch_eval(n, k, v7, owner_unavail=0.05)
        ao, _, _ = switch_eval(n, k, v7, owner_unavail=0.05, override=True)
        at, _, _ = switch_eval(n, k, v7, owner_unavail=0.05, override=True, trustee_acts=True)
        S["results"][tag] = {"owner_stop_normal": a, "owner_stop_primary_lost": al, "spoof_k_votes": s,
            "spoof_with_deadman_override": so, "owner_unavail_0.05_strict": au, "owner_unavail_0.05_deadman_override": ao,
            "owner_unavail_0.05_override_plus_trustee_may_stop": at}
R["S_switchoff"] = S

# =====================================================================
# P. Pasta-Maker piggyback extrusion
# =====================================================================
H = 1024; GAP = 4; NTR = 3000; PHI = 0.95; WHITE = 0.3
FEATS = [("energy_per_op_and_current", 1.0, 0), ("heat", 0.6, 30), ("timing_latency", 0.8, 0), ("memory_footprint", 0.3, 0)]
E_SYS, E_IND = 0.01, 0.05  # job-model error: shared per job and per strand, fraction of load [ASSUMED]
def ar_drift(rng, n, T):
    x = np.zeros((n, T)); e = rng.standard_normal((n, T)) * math.sqrt(1 - PHI ** 2)
    x[:, 0] = rng.standard_normal(n)
    for t in range(1, T):
        x[:, t] = PHI * x[:, t - 1] + e[:, t]
    return x
def lowpass(u, tau):
    if tau <= 0:
        return u
    a = 1 - math.exp(-1.0 / tau); y = np.zeros_like(u)
    for t in range(1, u.shape[1]):
        y[:, t] = y[:, t - 1] + a * (u[:, t] - y[:, t - 1])
    return y
def run_strands(rng, M, amp_per_strand, gaps=True, canary_frac=0.0625, gap_len=None):
    # amp_per_strand: (n, M) extra load per strand (piggyback). Returns per-feature strand residual arrays (n, F, M)
    L = H // M; g = (GAP if gap_len is None else gap_len) if gaps else 0
    T = M * L + (M + 1) * g
    n = amp_per_strand.shape[0]
    canary = np.zeros(M, bool)
    if canary_frac > 0 and M >= 16:
        canary[np.arange(0, M, int(round(1 / canary_frac)))] = True
    esys = E_SYS * rng.standard_normal((n, 1)); eind = E_IND * rng.standard_normal((n, M))
    err = np.where(canary[None, :], 0.0, esys + eind)
    true_load = 2.0 * (1 + err) + amp_per_strand
    load = np.zeros((n, T)); st_idx = []
    for s in range(M):
        a = g + s * (L + g); st_idx.append((a, a + L)); load[:, a:a + L] = true_load[:, s:s + 1]
    out = np.zeros((n, len(FEATS), M))
    for fi, (nm, sens, tau) in enumerate(FEATS):
        y = sens * lowpass(load, tau) + ar_drift(rng, n, T) + WHITE * rng.standard_normal((n, T))
        for s, (a, b) in enumerate(st_idx):
            sm = y[:, a:b].mean(axis=1)
            if gaps:
                base = 0.5 * (y[:, a - g:a].mean(axis=1) + y[:, b:b + g].mean(axis=1))
            else:
                base = 0.0
            out[:, fi, s] = sm - base - sens * 2.0 * (1 - math.exp(-L / tau) if tau > 0 else 1.0) * 1.0
    return out, canary
def stats(res, gen_sd, gen_mu):
    z = (res - gen_mu[None]) / gen_sd[None]
    wf = np.array([x[1] for x in FEATS]) ** 2
    wf = wf / wf.sum()
    zs = np.einsum("f,nfm->nm", np.sqrt(wf), z)  # per-strand combined z
    s_sum = zs.sum(axis=1) / math.sqrt(zs.shape[1])
    s_max = np.abs(zs).max(axis=1)
    return s_sum, s_max
P = {"assumptions": {"job_samples_H": H, "idle_rezero_gap_samples_ASSUMED": GAP, "trials": NTR, "drift": "AR(1) 0.95 stationary sd 1 per feature (Wave-3 drift)",
     "white_meter_noise_sd_ASSUMED": WHITE, "features_sensitivity_and_thermal_tau_ASSUMED": FEATS,
     "job_model_error_shared_and_per_strand_ASSUMED": [E_SYS, E_IND], "canary_strand_fraction_ASSUMED": 0.0625,
     "piggyback_W3": "extra 0.5 on a 2.0 job (25 pct)", "fq_total": 0.01, "sample_rate_kHz_ASSUMED": 1.0,
     "W3_layers_kept": {"log_and_observers_flag_M2": 0.0173333, "mixed_probe_M2": 0.008}}, "sweep": {}}
rng = np.random.default_rng(5157)
# bulk reproduction (M = 1, no idle re-zero), energy channel only
def bulk_catch(amp):
    n = NTR
    def one(a):
        L = H; T = H
        d = ar_drift(rng, n, T) + WHITE * rng.standard_normal((n, T))
        e = E_SYS * rng.standard_normal(n)
        return d.mean(axis=1) + 2.0 * e + a
    gen = one(0.0); att = one(amp)
    lo, hi = np.quantile(gen, 0.005), np.quantile(gen, 0.995)
    return f(np.mean((att < lo) | (att > hi)))
P["bulk_M1_MC_catch_amp0.5"] = bulk_catch(0.5)
def strand_case(M, mode, amp, gaps=True, gap_len=None):
    n = NTR
    gl = GAP if gap_len is None else gap_len
    gres, can = run_strands(rng, M, np.zeros((n, M)), gaps, gap_len=gl)
    mu = gres.mean(axis=0); sd = gres.std(axis=0) + 1e-12
    g_sum, g_max = stats(gres, sd, mu)
    t_sum = np.quantile(np.abs(g_sum), 0.995); t_max = np.quantile(g_max, 0.995)
    gres2, _ = run_strands(rng, M, np.zeros((n, M)), gaps, gap_len=gl)
    a2s, a2m = stats(gres2, sd, mu)
    fr = np.mean((np.abs(a2s) > t_sum) | (a2m > t_max))
    if mode == "uniform":
        ap = np.full((n, M), amp)
    else:
        p = mode
        k = max(1, int(round(p * M)))
        ap = np.zeros((n, M))
        for i in range(n):
            ap[i, rng.choice(M, k, replace=False)] = amp * M / k
    ares, _ = run_strands(rng, M, ap, gaps, gap_len=gl)
    s_s, s_m = stats(ares, sd, mu)
    catch = np.mean((np.abs(s_s) > t_sum) | (s_m > t_max))
    return {"catch": f(catch), "false_reject_fresh_genuine": f(fr), "latency_ms": f((H + ((M + 1) * gl if gaps else 0)) / 1.0),
            "idle_overhead_fraction": f(((M + 1) * gl if gaps else 0) / H), "gap_samples": gl}
for M in [1, 4, 16, 64, 128, 256]:
    P["sweep"]["M%d_uniform_amp0.5" % M] = strand_case(M, "uniform", 0.5)
for gl in [1, 2]:
    P["sweep"]["M128_uniform_amp0.5_gap%d" % gl] = strand_case(128, "uniform", 0.5, gap_len=gl)
    P["sweep"]["M64_uniform_amp0.5_gap%d" % gl] = strand_case(64, "uniform", 0.5, gap_len=gl)
P["sweep"]["M1_uniform_amp0.5_no_gaps"] = strand_case(1, "uniform", 0.5, gaps=False)
for M in [64, 256]:
    for pfrac in [0.25, 0.0625]:
        P["sweep"]["M%d_concentrated_p%g_same_total" % (M, pfrac)] = strand_case(M, pfrac, 0.5)
P["ultra_slow_M128_uniform"] = {}
for amp in [0.2, 0.1, 0.05, 0.02, 0.01, 0.005]:
    P["ultra_slow_M128_uniform"]["amp%g" % amp] = strand_case(128, "uniform", amp)
pol = {}
for key in ["M64_uniform_amp0.5", "M128_uniform_amp0.5", "M256_uniform_amp0.5"]:
    c = P["sweep"][key]["catch"]
    pol[key] = f(1 - (1 - 0.0173333) * (1 - 0.008) * (1 - c))
for key, v in P["ultra_slow_M128_uniform"].items():
    pol["M128_ultra_slow_" + key] = f(1 - (1 - 0.0173333) * (1 - 0.008) * (1 - v["catch"]))
P["policy_P_D_with_W3_layers"] = pol
P["notes"] = ["current tracks energy on the same rail, so it is counted in one feature, not two",
              "heat blurs inside thin strands (tau 30 samples), so its per-strand share falls as strands thin",
              "re-zeroing between strands removes the slow drift that hides a bulk piggyback; the gain comes from frequent idle references, which thinning makes possible"]
R["P_pasta_maker"] = P

with open(OUT, "w") as fh:
    json.dump(R, fh, indent=1, sort_keys=True)
print("wrote", OUT)
