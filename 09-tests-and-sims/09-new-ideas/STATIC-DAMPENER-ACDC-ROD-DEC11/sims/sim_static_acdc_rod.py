#!/usr/bin/env python3
"""Static dampener / charge collector rod + AC/DC damping and harvesting rod.
Public-safe deterministic paper model. Fixed constants, no randomness.
Writes results/sim_static_acdc_rod.json.
Tags used in the report: PUBLISHED, DERIVED, MODELED, ASSUMED.
"""
import json, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "results")
os.makedirs(OUT, exist_ok=True)

EPS0 = 8.8541878128e-12      # PUBLISHED
KB = 1.380649e-23           # PUBLISHED
QE = 1.602176634e-19        # PUBLISHED
T = 293.15                  # ASSUMED 20 C
G = 9.80665                 # PUBLISHED

def db20(x):
    return 20.0 * math.log10(x)

R = {}

# =====================================================================
# PART 1. Static dampener / charge collector rod in flow
# =====================================================================
DP_064 = 1025.0 * G * 100.0                              # DERIVED gauge head at 100 m
V_JET_064 = 0.97 * math.sqrt(2.0 * DP_064 / 1025.0)      # DERIVED nozzle jet, 064 run
D_NOZZLE = 0.02                                          # ASSUMED nozzle diameter, 064 run
L_CH = 0.10                                              # ASSUMED collector channel length
A_CH = math.pi * D_NOZZLE ** 2 / 4.0

media = {
    "064 seawater": dict(kappa=5.0, eps_r=72.0, mu=1.08e-3, rho=1025.0, zeta=-0.020, v=V_JET_064, dP=DP_064),
    "040 freshwater 0.01 S/m": dict(kappa=0.01, eps_r=80.1, mu=1.002e-3, rho=998.2, zeta=-0.050, v=2.0, dP=None),
    "040 freshwater 0.05 S/m": dict(kappa=0.05, eps_r=80.1, mu=1.002e-3, rho=998.2, zeta=-0.050, v=2.0, dP=None),
}
# 040 pressure drop over the collector channel: laminar Hagen-Poiseuille at 2 m/s [ASSUMED speed]
for k in ("040 freshwater 0.01 S/m", "040 freshwater 0.05 S/m"):
    m = media[k]
    m["dP"] = 32.0 * m["mu"] * L_CH * m["v"] / D_NOZZLE ** 2

NOISE_V = 1.0e-6   # ASSUMED 1 uV noise floor for a 1 Hz bandwidth DC reading
stream = {}
for name, m in media.items():
    eps = m["eps_r"] * EPS0
    coeff = eps * m["zeta"] / (m["mu"] * m["kappa"])          # V/Pa Helmholtz-Smoluchowski
    V_oc = coeff * m["dP"]
    I_sc = abs(eps * m["zeta"] / m["mu"]) * A_CH * m["dP"] / L_CH
    R_ch = L_CH / (m["kappa"] * A_CH)
    stream[name] = dict(
        kappa_S_per_m=m["kappa"], zeta_V=m["zeta"], eps_r=m["eps_r"], mu_Pa_s=m["mu"],
        velocity_m_s=m["v"], dP_Pa=m["dP"],
        hs_coeff_V_per_Pa=coeff, hs_coeff_mV_per_bar=coeff * 1e5 * 1e3,
        V_oc_V=V_oc, I_sc_A=I_sc, R_channel_ohm=R_ch,
        P_matched_W=V_oc ** 2 / (4.0 * R_ch),
        charge_relaxation_tau_s=eps / m["kappa"],
        V_oc_check_Isc_times_R=I_sc * R_ch,
        SNR_vs_1uV_dB=db20(abs(V_oc) / NOISE_V),
    )
# 064 streaming at the 12-tooth staged throat velocity 12.401 m/s [MODELED, 064 run]:
# pressure drop per stage 83765.1 Pa; streaming voltage scales with the local drop
eps_sw = 72.0 * EPS0
coeff_sw = eps_sw * (-0.020) / (1.08e-3 * 5.0)
stream["064 seawater per staged tooth (12 teeth)"] = dict(
    dP_Pa=DP_064 / 12.0, V_oc_V=coeff_sw * DP_064 / 12.0,
    SNR_vs_1uV_dB=db20(abs(coeff_sw * DP_064 / 12.0) / NOISE_V))
R["streaming"] = stream
R["inputs_064"] = dict(gauge_head_Pa=DP_064, jet_velocity_m_s=V_JET_064, nozzle_d_m=D_NOZZLE,
                       channel_length_m=L_CH, channel_area_m2=A_CH)

# ---------- triboelectric charging and bleed in air (039/042) ----------
C_ROD = 5.0e-12        # ASSUMED rod plus wiring capacitance
V_LIMIT = 3000.0       # ASSUMED voltage where corona / leakage limits an isolated rod in air
tribo = {"humidity": {}, "charging": {}, "grounded_bleed_rod": {}}
for label, rho_s in (("dry air 20% RH", 1.0e15), ("normal air 50% RH", 1.0e13), ("humid air 80% RH", 1.0e10)):
    R_leak = rho_s * 10.0          # ASSUMED surface path length/width ratio 10
    tribo["humidity"][label] = dict(surface_resistivity_ohm_sq=rho_s, R_leak_ohm=R_leak,
                                    bleed_tau_isolated_s=R_leak * C_ROD)
for label, q_imp, rate in (("039 clean dry air, sparse dust", 1.0e-16, 1.0e2),
                           ("039 dry air, dusty", 1.0e-15, 1.0e3),
                           ("042 droplet laden air", 1.0e-14, 1.0e4)):
    I = q_imp * rate
    row = dict(charge_per_impact_C=q_imp, impact_rate_per_s=rate, I_charge_A=I, by_humidity={})
    for hl, hv in tribo["humidity"].items():
        V_eq = min(I * hv["R_leak_ohm"], V_LIMIT)
        row["by_humidity"][hl] = dict(V_eq_V=V_eq, limited_by_corona=(I * hv["R_leak_ohm"] > V_LIMIT),
                                      stored_energy_J=0.5 * C_ROD * V_eq ** 2,
                                      leakage_power_W=V_eq ** 2 / hv["R_leak_ohm"])
    tribo["charging"][label] = row
R_GND = 1.0e6      # ASSUMED bleed resistor to ground
tribo["grounded_bleed_rod"] = dict(R_to_ground_ohm=R_GND, tau_s=R_GND * C_ROD,
                                   bleed_current_at_1000V_A=1000.0 / R_GND,
                                   power_at_1000V_W=1000.0 ** 2 / R_GND)
R["triboelectric_air"] = tribo

# ---------- MHD voltage across the 064 jet and 040 pipe ----------
GAP = D_NOZZLE
L_ELEC = 0.04        # ASSUMED electrode length along flow
W_ELEC = 0.015       # ASSUMED electrode width inside the 0.02 m bore
A_ELEC = L_ELEC * W_ELEC
Q_JET = V_JET_064 * A_CH
P_JET_KIN = 0.5 * 1025.0 * Q_JET * V_JET_064 ** 2
mhd = []
for med, kap, vv in (("064 seawater", 5.0, V_JET_064),
                     ("064 seawater 12-tooth stage", 5.0, 12.401),
                     ("040 freshwater 0.05 S/m", 0.05, 2.0),
                     ("040 freshwater 0.01 S/m", 0.01, 2.0)):
    for B in (0.1, 0.3, 0.5, 1.0):
        V_oc = B * vv * GAP
        R_int = GAP / (kap * A_ELEC)
        P_m = V_oc ** 2 / (4.0 * R_int)
        # matched load: current density J = kappa * (V_oc / GAP) / 2; braking force J B * volume
        J = kap * (V_oc / GAP) / 2.0
        vol = A_ELEC * GAP
        F_brake = J * B * vol
        dp_brake = F_brake / A_CH
        mhd.append(dict(medium=med, kappa=kap, B_T=B, v_m_s=vv, V_oc_V=V_oc, R_int_ohm=R_int,
                        I_sc_A=V_oc / R_int, P_matched_W=P_m,
                        brake_force_N=F_brake, brake_pressure_Pa=dp_brake,
                        brake_share_of_064_head=(dp_brake / DP_064) if med.startswith("064") else None,
                        P_share_of_jet_kinetic=(P_m / P_JET_KIN) if med.startswith("064 seawater") and med == "064 seawater" else None,
                        sensitivity_V_per_m_s=B * GAP,
                        V_for_1pct_speed_change_V=0.01 * V_oc,
                        SNR_1pct_speed_change_dB=db20(0.01 * V_oc / NOISE_V)))
R["mhd"] = dict(rows=mhd, jet_flow_m3_s=Q_JET, jet_kinetic_power_W=P_JET_KIN,
                electrode_area_m2=A_ELEC, gap_m=GAP)

# ---------- galvanic / sacrificial anode / ICCP rod, seawater battery ----------
E_ZN = -1.03           # PUBLISHED typical zinc anode potential vs Ag/AgCl
E_MG = -1.55           # PUBLISHED typical magnesium anode potential vs Ag/AgCl
E_STEEL = -0.80        # PUBLISHED typical steel protection potential vs Ag/AgCl
galv = []
for anode, Ea in (("zinc rod", E_ZN), ("magnesium rod", E_MG)):
    V_drive = E_STEEL - Ea
    for area in (0.001, 0.01):
        for j in (0.05, 0.1, 0.5):      # ASSUMED anode current densities A/m2
            I = j * area
            galv.append(dict(anode=anode, area_m2=area, V_drive_V=V_drive, j_A_m2=j, I_A=I,
                             chemical_power_W=V_drive * I,
                             bond_harvest_limit_W=I * 0.05))   # ASSUMED 0.05 V max bond drop to keep protection
batt = []
for V_cell, j, area in ((1.2, 1.0, 0.01), (1.2, 5.0, 0.01), (1.0, 10.0, 0.05)):   # ASSUMED cell values
    I = j * area
    batt.append(dict(V_cell_V=V_cell, j_A_m2=j, area_m2=area, I_A=I, load_fraction=0.5,
                     P_W=V_cell * I * 0.5))
iccp = dict(steel_area_m2=1.0, j_A_m2=0.1, I_A=0.1, supply_V=12.0, P_supply_W=1.2)
R["galvanic"] = dict(anodes=galv, seawater_battery=batt, iccp=iccp)

# ---------- piezo / inductive vortex shedding rod ----------
ST = 0.20        # PUBLISHED Strouhal number, circular cylinder, subcritical
D31 = 150e-12    # ASSUMED PZT d31 magnitude C/N
G31 = 0.011      # ASSUMED PZT g31 V m / N
EPS_PZT = 1500.0 * EPS0   # ASSUMED relative permittivity 1500
ETA = 0.05       # ASSUMED share of cycled mechanical power converted to electricity
CL_RMS = 0.5     # ASSUMED rms fluctuating lift coefficient
E_ROD = 70.0e9   # ASSUMED aluminium rod Young modulus
RHO_ROD = 2700.0 # ASSUMED aluminium density
ZETA_ROD = 0.02  # ASSUMED structural damping ratio of the rod
viv = []
for name, rho, v, D, L in (("064 seawater jet, 4 mm rod", 1025.0, V_JET_064, 0.004, 0.02),
                           ("064 seawater 12-tooth stage, 4 mm rod", 1025.0, 12.401, 0.004, 0.02),
                           ("040 freshwater pipe, 6 mm rod", 998.2, 2.0, 0.006, 0.05),
                           ("039/042 air duct, 6 mm rod", 1.204, 10.0, 0.006, 0.05)):
    f = ST * v / D
    q = 0.5 * rho * v * v
    F_rms = CL_RMS * q * D * L
    I_rod = math.pi * D ** 4 / 64.0
    k = 3.0 * E_ROD * I_rod / L ** 3                 # cantilever tip stiffness
    m_eff = 0.25 * RHO_ROD * math.pi * D ** 2 / 4.0 * L   # ASSUMED effective tip mass
    f_n = math.sqrt(k / m_eff) / (2 * math.pi)
    y_static = F_rms / k
    # dynamic amplification off resonance
    rr = f / f_n
    amp = 1.0 / math.sqrt((1 - rr ** 2) ** 2 + (2 * ZETA_ROD * rr) ** 2)
    y = y_static * amp
    # resonant case only if shedding locks in (f within 10% of f_n)
    lock_in = abs(rr - 1.0) < 0.10
    c_rod = 2.0 * ZETA_ROD * math.sqrt(k * m_eff)
    P_mech = c_rod * (2 * math.pi * f) ** 2 * y ** 2 / 2.0   # mean power dissipated in rod damping, y is rms amplitude
    # piezo patch at the root: strain = M c / (E I), M = F L
    c_rad = D / 2.0
    strain = F_rms * L * c_rad / (E_ROD * I_rod)
    stress = E_ROD * strain
    V_pzt = G31 * stress * 0.0005        # ASSUMED 0.5 mm piezo patch thickness; upper bound, patch takes the aluminium surface stress
    viv.append(dict(case=name, rho=rho, v_m_s=v, D_m=D, L_m=L, f_shed_Hz=f, dynamic_pressure_Pa=q,
                    F_rms_N=F_rms, k_tip_N_m=k, f_natural_Hz=f_n, freq_ratio=rr, dyn_amplification=amp,
                    lock_in_possible=lock_in, tip_amplitude_m=y, root_strain=strain,
                    P_damped_W=P_mech, P_elec_W=ETA * P_mech, c_rod_N_s_m=c_rod,
                    V_piezo_rms_V=V_pzt, SNR_vs_1uV_dB=db20(V_pzt / NOISE_V),
                    blockage_share_of_20mm_bore=(D / 0.02) if name.startswith("064") else None))
R["vortex_rod"] = viv

# cavitation acoustic sensing: small piezo, sensitivity -190 dB re 1 V/uPa [ASSUMED]
SENS = 10 ** (-190.0 / 20.0)
cav = []
for label, p_pa in (("non cavitating flow noise", 10.0), ("incipient cavitation", 300.0),
                    ("developed cavitation", 3000.0)):     # ASSUMED acoustic pressure levels
    cav.append(dict(state=label, p_rms_Pa=p_pa, V_sensor_rms_V=SENS * p_pa * 1.0e6,
                    level_vs_flow_noise_dB=db20(p_pa / 10.0)))
R["cavitation_acoustic"] = dict(sensitivity_V_per_uPa=SENS, sensitivity_dB_re_1V_per_uPa=-190.0, rows=cav)

# fouling seen as MHD electrode film resistance, fixed load = clean internal resistance
B = 0.5
V_oc = B * V_JET_064 * GAP
R_int = GAP / (5.0 * A_ELEC)
foul = []
for film, frac in (("clean", 0.0), ("light biofilm", 0.2), ("heavy fouling", 1.0), ("scaled", 3.0)):
    Rf = frac * R_int
    V_load = V_oc * R_int / (R_int + Rf + R_int)
    foul.append(dict(state=film, R_film_over_R_int=frac, R_film_ohm=Rf, V_load_V=V_load,
                     change_vs_clean_dB=db20(V_load / (V_oc / 2.0))))
R["fouling_mhd"] = dict(B_T=B, V_oc_V=V_oc, R_int_ohm=R_int, rows=foul)

# =====================================================================
# PART 2. AC/DC damping and harvesting rod, 051 mounts and 063 enclosures
# =====================================================================
BL = 8.0          # ASSUMED voice coil force factor T m
R_COIL = 6.0      # ASSUMED coil resistance
MASS = 2.0        # ASSUMED suspended mass kg
FN = 10.0         # ASSUMED mount natural frequency
WN = 2 * math.pi * FN
ZETA_P = 0.02     # ASSUMED passive damping ratio
C_SHORT = BL ** 2 / R_COIL
C_MATCH = BL ** 2 / (2.0 * R_COIL)
C_PASS = 2 * ZETA_P * MASS * WN
SIG_CU = 5.8e7    # PUBLISHED copper conductivity
T_WALL = 0.002    # ASSUMED conducting tube wall
A_POLE = 0.001    # ASSUMED pole area
B_EDDY = 0.5      # ASSUMED
C_EDDY = SIG_CU * T_WALL * B_EDDY ** 2 * A_POLE   # order-of-magnitude eddy damping coefficient
R["damping"] = dict(
    Bl_T_m=BL, R_coil_ohm=R_COIL, mass_kg=MASS, fn_Hz=FN,
    c_short_N_s_m=C_SHORT, c_matched_N_s_m=C_MATCH, c_passive_N_s_m=C_PASS,
    zeta_passive=ZETA_P, zeta_short=C_SHORT / (2 * MASS * WN), zeta_matched=C_MATCH / (2 * MASS * WN),
    zeta_short_plus_passive=(C_SHORT + C_PASS) / (2 * MASS * WN),
    c_eddy_rod_N_s_m=C_EDDY, zeta_eddy_rod=C_EDDY / (2 * MASS * WN),
    eddy_inputs=dict(sigma=SIG_CU, wall_m=T_WALL, pole_area_m2=A_POLE, B_T=B_EDDY))

V_RECT = 0.3      # ASSUMED Schottky bridge drop threshold (peak)
hv = []
for X in (1e-6, 1e-4, 1e-3, 5e-3):
    for f in (1.0, 5.0, 10.0, 20.0, 50.0):
        w = 2 * math.pi * f
        v_rms = w * X / math.sqrt(2.0)     # ASSUMED relative velocity above resonance equals base velocity
        V_rms = BL * v_rms
        hv.append(dict(X_m=X, f_Hz=f, v_rms_m_s=v_rms, V_rms_V=V_rms, V_peak_V=V_rms * math.sqrt(2.0),
                       P_matched_load_W=(BL * v_rms) ** 2 / (4.0 * R_COIL),
                       P_shorted_heat_W=(BL * v_rms) ** 2 / R_COIL,
                       peak_above_rectifier_drop=(V_rms * math.sqrt(2.0)) > V_RECT))
R["harvest_vibration"] = hv

eddy = []
for X in (1e-6, 1e-4, 1e-3):
    for f in (1.0, 10.0, 50.0):
        v_rms = 2 * math.pi * f * X / math.sqrt(2.0)
        eddy.append(dict(X_m=X, f_Hz=f, v_rms_m_s=v_rms, P_dissipated_heat_W=C_EDDY * v_rms ** 2))
R["eddy_rod"] = eddy

# ---------- electrostatic / AC-DC charge bleed rod inside 063 ----------
DUST_D = 10e-6
DUST_RHO = 2000.0
m_d = DUST_RHO * math.pi * DUST_D ** 3 / 6.0
Fg = m_d * G
esd = []
for V_surf in (100.0, 1000.0, 5000.0):
    gap = 0.01
    E = V_surf / gap
    a = DUST_D / 2.0
    q = 12.0 * math.pi * EPS0 * E * a ** 2     # Pauthenier saturation charge, conducting sphere
    F_e = q * E
    esd.append(dict(surface_V=V_surf, gap_m=gap, E_V_m=E, q_dust_C=q, F_electric_N=F_e,
                    F_gravity_N=Fg, electric_over_gravity=F_e / Fg))
C_OPT = 2.0e-12
bleed = []
for label, Rl in (("isolated optic, dry", 1.0e16), ("isolated optic, humid", 1.0e11),
                  ("antistatic bleed path 1 Gohm", 1.0e9), ("bleed rod 1 Mohm to ground", 1.0e6)):
    bleed.append(dict(path=label, R_ohm=Rl, C_F=C_OPT, tau_s=Rl * C_OPT,
                      time_to_1pct_s=Rl * C_OPT * math.log(100.0)))
R["esd_063"] = dict(dust_diameter_m=DUST_D, dust_mass_kg=m_d, dust_weight_N=Fg, rows=esd, bleed=bleed)

# =====================================================================
# PART 4. 064 hull surface and core textures at 100 m (, )
# =====================================================================
NU_SW = 1.19e-6        # PUBLISHED seawater kinematic viscosity, approx 15 C
RHO_SW = 1025.0
P_ATM = 101325.0
P_GAUGE_100 = RHO_SW * G * 100.0
P_ABS_100 = P_ATM + P_GAUGE_100
hull = {"inputs": dict(nu_m2_s=NU_SW, rho=RHO_SW, p_atm_Pa=P_ATM, p_gauge_100m_Pa=P_GAUGE_100, p_abs_100m_Pa=P_ABS_100)}

def cf_ittc(Re):
    return 0.075 / (math.log10(Re) - 2.0) ** 2

def dcf_bowden(ks, L):
    return (105.0 * (ks / L) ** (1.0 / 3.0) - 0.64) * 1e-3

HEX_PACK = math.pi / (2.0 * math.sqrt(3.0))    # DERIVED max circular packing fraction
hull["circular_dimple_max_packing"] = HEX_PACK

open_rows = []
for L, U in ((10.0, 2.5), (100.0, 5.0)):
    Re = U * L / NU_SW
    Cf0 = cf_ittc(Re)
    for depth_mm in (0.1, 0.25, 0.5, 1.0):
        d = dcf_bowden(depth_mm * 1e-3, L)
        for tex, cover in (("circular dimples, spaced (coverage 0.5)", 0.5),
                           ("circular dimples, close packed", HEX_PACK),
                           ("hexcomb bowls, tiled (coverage 0.9)", 0.9)):
            dcf_w = d * cover      # ASSUMED linear coverage weighting of the roughness bound
            open_rows.append(dict(L_m=L, U_m_s=U, Re=Re, Cf0=Cf0, texture=tex, depth_mm=depth_mm,
                                  coverage=cover, dCf_full_upper_bound=d, dCf_coverage_weighted=dcf_w,
                                  penalty_full_bound=d / Cf0, penalty_coverage_weighted=dcf_w / Cf0))
hull["open_cavities"] = open_rows

wet = []
for hd in (0.1, 0.25, 0.5):
    wet.append(dict(depth_over_width=hd, extra_wetted_circular=4.0 * hd, extra_wetted_hex=4.0 * hd))
hull["wetted_area"] = wet
xmas = []
for L, U in ((10.0, 2.5), (100.0, 5.0)):
    Re = U * L / NU_SW
    Cf0 = cf_ittc(Re)
    for tiers in (1, 2, 4):
        depth = 0.25e-3 * tiers      # ASSUMED 0.25 mm per tier
        d = dcf_bowden(depth, L)
        xmas.append(dict(L_m=L, U_m_s=U, Re=Re, tiers=tiers, effective_depth_mm=depth * 1e3,
                         dCf=d, penalty=d / Cf0, penalty_coverage_0p9=0.9 * d / Cf0))
hull["christmascene_stepped_hex_bowls"] = xmas

SIGMA = 0.0728        # PUBLISHED water surface tension N/m, 20 C
THETA = 120.0         # ASSUMED advancing contact angle, superhydrophobic coating
H_AIR = 0.78          # ASSUMED Henry solubility of air in seawater, mol/m3 per atm
D_AIR = 2.0e-9        # PUBLISHED air diffusivity in water, approx
DELTA = 50e-6         # ASSUMED diffusion boundary layer thickness
R_GAS = 8.314462618
TC = 293.15
pl = []
for d_um in (100.0, 10.0, 1.0, 0.5, 0.2, 0.1):
    d = d_um * 1e-6
    dp_break = -4.0 * SIGMA * math.cos(math.radians(THETA)) / d
    pl.append(dict(pore_width_um=d_um, breakthrough_pressure_Pa=dp_break,
                   holds_against_gauge_100m=(dp_break >= P_GAUGE_100),
                   margin_vs_gauge=dp_break / P_GAUGE_100))
d_max = -4.0 * SIGMA * math.cos(math.radians(THETA)) / P_GAUGE_100
comp = P_ATM / P_ABS_100
diss = []
for h0_um in (10.0, 50.0, 200.0):
    h_comp = h0_um * 1e-6 * comp
    n_area = P_ABS_100 * h_comp / (R_GAS * TC)
    c_int = H_AIR * P_ABS_100 / P_ATM
    c_bulk = H_AIR * 1.0
    flux = (D_AIR / DELTA) * (c_int - c_bulk)
    diss.append(dict(surface_thickness_um=h0_um, compressed_thickness_um=h_comp * 1e6,
                     gas_mol_m2=n_area, flux_mol_m2_s=flux, dissolve_time_s=n_area / flux))
hull["plastron"] = dict(rows=pl, max_pore_width_holding_100m_um=d_max * 1e6, compression_ratio=comp,
                        dissolution=diss, theta_deg=THETA, sigma=SIGMA)

rib = []
for L, U in ((10.0, 2.5), (100.0, 5.0)):
    Re = U * L / NU_SW
    Cf0 = cf_ittc(Re)
    u_tau = U * math.sqrt(Cf0 / 2.0)
    for red in (0.05, 0.08, 0.10):     # PUBLISHED range about 5 to 10% for optimized riblets
        rib.append(dict(L_m=L, U_m_s=U, Re=Re, Cf0=Cf0, u_tau_m_s=u_tau,
                        spacing_s15_um=15.0 * NU_SW / u_tau * 1e6,
                        spacing_s10_um=10.0 * NU_SW / u_tau * 1e6,
                        spacing_s20_um=20.0 * NU_SW / u_tau * 1e6,
                        drag_reduction=red, Cf_riblet=Cf0 * (1 - red)))
hull["riblets"] = rib

E_STEEL = 200e9
RHO_STEEL = 7850.0
E_COMP = 70e9          # ASSUMED CFRP face modulus
RHO_COMP = 1600.0      # ASSUMED CFRP density
NU_M = 0.30
R_HULL = 1.0           # ASSUMED hull radius
SF = 3.0               # ASSUMED buckling safety factor
P_DESIGN = SF * P_GAUGE_100
sand = []
for mat, E, rho in (("steel", E_STEEL, RHO_STEEL), ("CFRP", E_COMP, RHO_COMP)):
    t_solid = R_HULL * (P_DESIGN * 4.0 * (1 - NU_M ** 2) / E) ** (1.0 / 3.0)
    m_solid = rho * t_solid
    D_solid = E * t_solid ** 3 / (12.0 * (1 - NU_M ** 2))
    for tf_mm in (2.0, 3.0, 4.0):
        tf = tf_mm * 1e-3
        for hc_mm in (20.0, 40.0, 60.0, 80.0, 100.0, 120.0):
            hc = hc_mm * 1e-3
            rho_rel = 0.05
            m_sand = rho * (2 * tf + rho_rel * hc)
            dd = hc + tf
            D_sand = E * tf * dd ** 2 / (2.0 * (1 - NU_M ** 2)) + 2.0 * E * tf ** 3 / (12.0 * (1 - NU_M ** 2))
            p_ratio = D_sand / D_solid
            sand.append(dict(material=mat, t_solid_m=t_solid, mass_solid_kg_m2=m_solid,
                             face_mm=tf_mm, core_mm=hc_mm, core_rel_density=rho_rel,
                             mass_sandwich_kg_m2=m_sand, mass_ratio=m_sand / m_solid,
                             D_solid=D_solid, D_sandwich=D_sand, stiffness_ratio=p_ratio,
                             stiffness_per_mass_ratio=p_ratio / (m_sand / m_solid),
                             p_design_Pa=P_DESIGN, p_cr_sandwich_scaled_Pa=P_DESIGN * p_ratio))
hull["sandwich"] = sand

HULL_AREA = 60.0      # ASSUMED outer hull area m2
disp = []
for mat in ("steel", "CFRP"):
    cands = [r for r in sand if r["material"] == mat and r["stiffness_ratio"] >= 1.0]
    if not cands:
        disp.append(dict(material=mat, found=False))
        continue
    best = min(cands, key=lambda r: r["mass_sandwich_kg_m2"])
    saved = best["mass_solid_kg_m2"] - best["mass_sandwich_kg_m2"]
    disp.append(dict(material=mat, found=True, face_mm=best["face_mm"], core_mm=best["core_mm"],
                     stiffness_ratio=best["stiffness_ratio"], mass_solid_kg_m2=best["mass_solid_kg_m2"],
                     mass_sandwich_kg_m2=best["mass_sandwich_kg_m2"], mass_saved_kg_m2=saved,
                     hull_area_m2=HULL_AREA, mass_saved_kg=saved * HULL_AREA,
                     extra_buoyancy_volume_m3=saved * HULL_AREA / RHO_SW))
for r in sand:
    r["reaches_solid_stiffness"] = r["stiffness_ratio"] >= 1.0
hull["displacement_margin"] = disp

H_W = 1.0
T_W = 5.0
E_WAVE = RHO_SW * G * H_W ** 2 / 8.0
V_ORB = math.pi * H_W / T_W
wave = dict(wave_height_m=H_W, period_s=T_W, energy_J_m2=E_WAVE, orbital_velocity_m_s=V_ORB,
            slap_pressure_Pa=0.5 * RHO_SW * V_ORB ** 2)
collars = []
for label, eta in (("smooth topside", 0.05), ("open bowled hexcomb collar", 0.35), ("baffled hexcomb collar", 0.50)):
    collars.append(dict(surface=label, dissipated_fraction=eta, energy_dissipated_J_m2=eta * E_WAVE,
                        remaining_fraction=1 - eta))
wave["collars"] = collars

A_COLLAR = 0.15 * 8.0 * 2.0
CD_PLATE = 2.0
LEVER = 1.2
ROLL_AMP = math.radians(10.0)
T_ROLL = 6.0
om_roll = 2 * math.pi / T_ROLL
roll = []
for label, cd in (("no collar", 0.0), ("plain collar", CD_PLATE), ("baffled hexcomb collar", CD_PLATE * 1.5)):
    th_dot = ROLL_AMP * om_roll
    v = LEVER * th_dot
    M = 0.5 * RHO_SW * cd * A_COLLAR * v ** 2 * LEVER
    b2 = 0.5 * RHO_SW * cd * A_COLLAR * LEVER ** 3
    E_cyc = (8.0 / 3.0) * b2 * om_roll * ROLL_AMP ** 3
    roll.append(dict(case=label, Cd=cd, collar_area_m2=A_COLLAR, peak_moment_N_m=M,
                     quadratic_damping_b2=b2, energy_per_roll_cycle_J=E_cyc))
wave["roll"] = roll

HEAVE_AMP = 0.3
heave = []
for label, cd in (("plain collar", CD_PLATE), ("baffled hexcomb collar", CD_PLATE * 1.5)):
    v = HEAVE_AMP * om_roll
    F = 0.5 * RHO_SW * cd * A_COLLAR * v ** 2
    b2 = 0.5 * RHO_SW * cd * A_COLLAR
    E_cyc = (8.0 / 3.0) * b2 * om_roll * HEAVE_AMP ** 3
    heave.append(dict(case=label, Cd=cd, peak_force_N=F, energy_per_cycle_J=E_cyc))
wave["heave"] = heave

U_F = 2.5
fwd = []
for label, cd in (("collar frontal drag, plain", 1.0), ("collar frontal drag, baffled", 1.3)):
    area = 0.15 * 2.0 * 2.0
    Fd = 0.5 * RHO_SW * U_F ** 2 * cd * area
    fwd.append(dict(case=label, U_m_s=U_F, Cd=cd, frontal_area_m2=area, drag_N=Fd, power_W=Fd * U_F))
for label, cd, area in (("collar at waterline, half submerged", 1.0, 0.15 * 2.0), ("retractable collar, stowed", 0.05, 0.6)):
    Fd = 0.5 * RHO_SW * U_F ** 2 * cd * area
    fwd.append(dict(case=label, U_m_s=U_F, Cd=cd, frontal_area_m2=area, drag_N=Fd, power_W=Fd * U_F))
Cf0 = cf_ittc(2.5 * 10.0 / NU_SW)
F_fric = 0.5 * RHO_SW * U_F ** 2 * Cf0 * HULL_AREA
for f_ in fwd:
    f_["share_of_hull_friction"] = f_["drag_N"] / F_fric
wave["forward_drag"] = fwd
wave["hull_friction_reference_N"] = F_fric
wave["hull_Cf0"] = Cf0
hull["waves"] = wave

R["hull_064"] = hull

with open(os.path.join(OUT, "sim_static_acdc_rod.json"), "w") as fh:
    json.dump(R, fh, indent=1, sort_keys=True)
    fh.write("\n")
print("wrote results/sim_static_acdc_rod.json")
