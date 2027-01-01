import sys, math
sys.path.insert(0, "sims")
from common import *

RHO = 1025.0; G = 9.80665; H = 100.0; P0 = 101325.0; PV = 1706.0
DP = RHO * G * H                   # gauge head, Pa
PAMB = P0 + DP
CD = 0.97                          # nozzle velocity coefficient [ASSUMED]
res = {}
res["head"] = dict(rho=V(RHO, "ASSUMED"), g=V(G, "PUBLISHED"), depth_m=V(H, "ASSUMED"), dP_Pa=V(DP, "DERIVED"), P_amb_abs_Pa=V(PAMB, "DERIVED"),
    energy_per_m3_J=V(DP, "DERIVED"), vapor_pressure_Pa=V(PV, "ASSUMED"))
# 1. energy per m^3
e = {}
for eta in (0.6, 0.8, 0.9):
    e["turbine_eta_%g" % eta] = V(eta * DP, "MODELED")
Vw_f = 1.0 - P0 / PAMB
W_sealed = DP - P0 * math.log(PAMB / P0)
e["sealed_air_tank_isothermal"] = dict(water_in_m3=V(Vw_f, "DERIVED"), turbine_work_ideal_J=V(W_sealed, "DERIVED"), air_compression_store_J=V(P0 * math.log(PAMB / P0), "DERIVED"))
g = 1.4
p_f = P0 * 1.0 ** 0
Vw_f_ad = 1.0 - (P0 / PAMB) ** (1.0 / g)
# adiabatic: work extracted = int (PAMB - p) dw, p = P0 (1/(1-w))^g
W_ad = PAMB * Vw_f_ad - P0 * (1.0 - (1.0 - Vw_f_ad) ** (1 - g)) / (1 - g) * -1.0
# int p dw = P0 * int (1-w)^-g dw = P0 * [(1-w)^(1-g)/(g-1)]_0^w
Ip = P0 * ((1.0 - Vw_f_ad) ** (1 - g) - 1.0) / (g - 1.0)
W_ad = PAMB * Vw_f_ad - Ip
e["sealed_air_tank_adiabatic"] = dict(water_in_m3=V(Vw_f_ad, "DERIVED"), turbine_work_ideal_J=V(W_ad, "DERIVED"))
e["pump_ideal_expel_J"] = V(DP, "DERIVED")
e["blow_out_with_1atm_gas_isothermal_J"] = V(PAMB * math.log(PAMB / P0), "DERIVED")
e["blow_over_pump_ratio"] = V(PAMB * math.log(PAMB / P0) / DP, "DERIVED")
for eta in (0.6, 0.8):
    e["round_trip_turbine_then_pump_eta_%g_pump_0p7_net_input_J" % eta] = V(DP / 0.7 - eta * DP, "MODELED")
DPF = 50e3
e["flush_energy_per_m3_flushed_at_50kPa_J"] = V(DPF, "ASSUMED")
e["flush_share_of_head"] = V(DPF / DP, "DERIVED")
e["flood_remaining_after_flush_J"] = V(DP - DPF, "DERIVED")
res["energy"] = e
# 2. staged chambers: pressure per stage, velocity, cavitation number, throttle loss
SIG_CRIT = 1.5
st = {}
for n in (1, 2, 3, 4, 6, 8, 10, 12, 16):
    dp = DP / n
    v = CD * math.sqrt(2 * dp / RHO)
    sig_worst = (P0 + dp - PV) / dp   # first stage: downstream is the lowest ladder level plus one step
    st[str(n)] = dict(stage_dP_Pa=V(dp, "DERIVED"), jet_velocity_m_s=V(v, "DERIVED"), sigma_first_stage=V(sig_worst, "DERIVED"),
        total_throttle_loss_J=V(DP, "DERIVED"), peak_pump_head_per_stage_Pa=V(dp, "DERIVED"))
res["stages"] = st
n_need = 1
while (P0 + DP / n_need - PV) / (DP / n_need) < SIG_CRIT: n_need += 1
res["stages_needed_for_sigma"] = dict(sigma_crit=V(SIG_CRIT, "ASSUMED"), n=V(n_need, "DERIVED"))
# pressure exchanger pair
pe = {}
for ex in (0.80, 0.90, 0.95, 0.98):
    pe["eta_x_%g" % ex] = V(DP * (1 - ex) / 0.7, "MODELED")
res["exchanger_pair_electric_per_m3_expelled_J"] = pe
res["exchanger_inputs"] = dict(booster_pump_eta=V(0.7, "ASSUMED"), note=V("exchanger efficiencies are swept inputs, not measured", "ASSUMED"))
# 3. jet pump (Venturi eductor)
ETA_D, K_TH = 0.85, 0.1
def H_of(M, R, cn=CD, eta=ETA_D, k=K_TH):
    return 2 * cn ** 2 * (R * (1 + M * M * R / (1 - R) - R * (1 + M) ** 2) + (eta - k) * R * R * (1 + M) ** 2 / 2.0)
def Mstar(R, eta=ETA_D, k=K_TH):
    return (2 - (eta - k)) / (2 * (R / (1 - R) + (eta - k) / 2.0))
def solve_M(Hv, R):
    ms = Mstar(R)
    if Hv >= H_of(0.0, R): return 0.0
    if Hv <= H_of(ms, R): return ms
    lo, hi = 0.0, ms
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if H_of(mid, R) > Hv: lo = mid
        else: hi = mid
    return 0.5 * (lo + hi)
res["jet_inputs"] = dict(nozzle_velocity_coeff=V(CD, "ASSUMED"), diffuser_recovery=V(ETA_D, "ASSUMED"), throat_loss_coeff=V(K_TH, "ASSUMED"))
best = (0, None, None)
tab = {}
for R in (0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.40, 0.50, 0.60):
    ms = Mstar(R); bestR = (0, 0, 0)
    for i in range(1, 4001):
        M = ms * i / 4000.0
        Hh = H_of(M, R)
        if Hh <= 0 or Hh >= 1: continue
        eta = M * Hh / (1 - Hh)
        if eta > bestR[0]: bestR = (eta, M, Hh)
    tab["R=%g" % R] = dict(H0_shutoff_head_fraction=V(H_of(0.0, R), "MODELED"), max_efficiency=V(bestR[0], "MODELED"), M_at_max=V(bestR[1], "MODELED"), H_at_max=V(bestR[2], "MODELED"), M_star=V(ms, "DERIVED"))
    if bestR[0] > best[0]: best = (bestR[0], R, bestR)
res["jet_table"] = tab
res["jet_best"] = dict(max_efficiency=V(best[0], "MODELED"), R=V(best[1], "MODELED"), reference_prior_run_max=V(0.363065, "MODELED"))
# lossless reference (Cn=1, no friction, full diffuser recovery)
bl = 0
for R in [i / 200.0 for i in range(2, 180)]:
    ms = (2 - 1.0) / (2 * (R / (1 - R) + 0.5))
    for i in range(1, 2001):
        M = ms * i / 2000.0
        Hh = H_of(M, R, cn=1.0, eta=1.0, k=0.0)
        if 0 < Hh < 1: bl = max(bl, M * Hh / (1 - Hh))
res["jet_lossless_max_efficiency"] = V(bl, "DERIVED")
# 4. self-start from the valved intake at depth: nozzle, suction, duration
DN = 0.020; AN = math.pi * DN ** 2 / 4
v0 = CD * math.sqrt(2 * DP / RHO)
Qp = AN * v0
res["self_start"] = dict(nozzle_diameter_m=V(DN, "ASSUMED"), nozzle_area_m2=V(AN, "DERIVED"), nozzle_velocity_m_s=V(v0, "DERIVED"),
    motive_flow_m3_s=V(Qp, "DERIVED"), dynamic_head_Pa=V(0.5 * RHO * v0 ** 2, "DERIVED"), static_drop_from_ambient_Pa=V(DP, "DERIVED"),
    cavitation_number_jet_at_1atm=V((P0 - PV) / (0.5 * RHO * v0 ** 2), "DERIVED"), check_valve_crack_Pa=V(5000.0, "ASSUMED"),
    electric_primer_power_W=V(0.0, "DERIVED"))
def sim_run(R, gamma, nint=4000):
    ms = Mstar(R); H0 = H_of(0.0, R)
    pdmax = P0 + H0 * DP
    pcrack = 5000.0
    def Vw_of_p(p): return 1.0 - (P0 / p) ** (1.0 / gamma)
    def p_of_Vw(w): return P0 * (1.0 / (1.0 - w)) ** gamma
    V1 = Vw_of_p(pdmax); V2 = Vw_of_p(PAMB - pcrack)
    def simpson(f, a, b, n):
        h = (b - a) / n; s = f(a) + f(b)
        for i in range(1, n): s += (4 if i % 2 else 2) * f(a + i * h)
        return s * h / 3.0
    def inv_q1(w):
        p = p_of_Vw(w); Hv = (p - P0) / DP; M = solve_M(Hv, R)
        return 1.0 / (Qp * (1 + M))
    def ent(w):
        p = p_of_Vw(w); Hv = (p - P0) / DP; M = solve_M(Hv, R)
        return M / (1 + M)
    def inv_q2(w):
        p = p_of_Vw(w); return 1.0 / (AN * CD * math.sqrt(2 * (PAMB - p) / RHO))
    t1 = simpson(inv_q1, 0.0, V1, nint); vs = simpson(ent, 0.0, V1, nint)
    t2 = simpson(inv_q2, V1, V2, nint)
    def t_to(p):
        w = Vw_of_p(p)
        if w <= V1: return simpson(inv_q1, 0.0, w, nint)
        return t1 + simpson(inv_q2, V1, w, nint)
    out = dict(H0=V(H0, "MODELED"), P_d_max_Pa=V(pdmax, "MODELED"), P_d_max_bar_gauge=V((pdmax - P0) / 1e5, "MODELED"),
        phase1_water_in_m3=V(V1, "MODELED"), phase1_time_s=V(t1, "MODELED"), entrained_m3=V(vs, "MODELED"),
        motive_m3_phase1=V(V1 - vs, "MODELED"), phase2_time_s=V(t2, "MODELED"), total_time_to_valve_close_s=V(t1 + t2, "MODELED"),
        water_in_total_m3=V(V2, "MODELED"),
        t50_s=V(t_to(P0 + 0.5 * DP), "MODELED"), t90_s=V(t_to(P0 + 0.9 * DP), "MODELED"), t99_s=V(t_to(P0 + 0.99 * DP), "MODELED"))
    return out
res["self_start_runs"] = {}
for R in (0.15, 0.25, 0.30, 0.40):
    for gname, gam in (("isothermal", 1.0), ("adiabatic_1.4", 1.4)):
        res["self_start_runs"]["R=%g|%s" % (R, gname)] = sim_run(R, gam)
# cascade of eductors (suction from previous chamber, motive always sea)
casc = {}
for R in (0.25, 0.30):
    for Mt in (0.25, 0.5, 1.0):
        if Mt > Mstar(R) or H_of(Mt, R) <= 0:
            casc["R=%g|M=%g" % (R, Mt)] = dict(reachable=V(False, "DERIVED"), H_at_this_M=V(H_of(Mt, R), "DERIVED"))
            continue
        lo, hi = 0.0, H_of(0.0, R)
        for _ in range(80):
            mid = 0.5 * (lo + hi)
            if solve_M(mid, R) > Mt: lo = mid
            else: hi = mid
        h = 0.5 * (lo + hi)
        row = {}
        for n in (1, 2, 3, 4, 6, 8):
            row[str(n)] = V((1 - h) ** n, "MODELED")
        casc["R=%g|M=%g" % (R, Mt)] = dict(reachable=V(True, "DERIVED"), H_per_stage=V(h, "MODELED"), remaining_gap_fraction_after_n_stages=row)
    H0 = H_of(0.0, R)
    casc["R=%g|shutoff" % R] = dict(stages_to_reach_99pct_of_gauge_head_at_zero_flow=V(math.ceil(math.log(0.01) / math.log(1 - H0)), "DERIVED"), H0=V(H0, "MODELED"))
res["cascade"] = casc
# why the sea cannot be the motive for expelling to the sea at the same depth
res["expel_limit"] = dict(note=V("jet pump needs motive pressure above discharge pressure; discharge to sea equals motive pressure so entrainment M = 0", "DERIVED"),
    H_at_discharge_equals_motive=V(1.0, "DERIVED"), H0_best=V(max(v["H0_shutoff_head_fraction"]["v"] for v in tab.values()), "MODELED"))

# 5. staggered angled-tooth / partial-baffle narrowed Venturi letdown (), intake shapes (), graduated sizes ()
import numpy as np
NS = (1, 2, 4, 6, 8, 12)
CV_TH = CD                        # throat / vena-contracta velocity coefficient [ASSUMED]
CC_BELL, CC_CONE, CC_SHARP = 0.99, 0.90, 0.62   # contraction coefficients [ASSUMED]
ZETA_SMOOTH = 0.15                # total-pressure loss per smooth converging-diverging stage, throat dynamic-head units [ASSUMED]
ZETA_LAB = 1.5                    # sharp tooth gap plus turn loss per stage [ASSUMED]
REC = {"smooth": 0.60, "labyrinth": 0.20}   # share of the throat dynamic head recovered as static pressure after the throat [ASSUMED]
ANG = (0.0, 15.0, 30.0, 45.0)
ANG_REC = (1.0, 1.10, 1.25, 1.15)  # recovery multiplier versus tooth angle to the flow axis [ASSUMED]; 30 deg best, 45 deg adds turning loss
NARROW = (1.0, 0.75, 0.5, 0.375, 0.25)   # throat diameter ratio d/d0 versus the 0.02 m nozzle [ASSUMED]
Q0 = Qp
K1 = 1.0 / CV_TH ** 2             # baseline single smooth nozzle loss coefficient

def jet_best(cn, R=0.3):
    bestE = 0.0; bestM = 0.0
    ms = Mstar(R)
    for i in range(1, 3001):
        M = ms * i / 3000.0
        Hh = H_of(M, R, cn=cn)
        if 0 < Hh < 1:
            ee = M * Hh / (1 - Hh)
            if ee > bestE: bestE, bestM = ee, M
    return bestE, bestM

def n_needed(fn, target):
    n = 1
    while fn(n) < target and n < 100000: n += 1
    return n

def stage_loss(N, style):
    return (N * (ZETA_SMOOTH if style == "smooth" else ZETA_LAB) + K1) 

def stage_state(N, style, ang_i=0):
    """Worst point: last stage, discharging into the receiving chamber near 1 atm. Returns throat dynamic head, minimum pressure, sigma."""
    dp = DP / N
    q = CV_TH ** 2 * dp                                   # throat dynamic head from the stage drop
    eta = REC[style] * (ANG_REC[ang_i] if style == "labyrinth" else 1.0)
    p_min = P0 if style == "smooth" else P0               # throat / vena contracta reaches about the stage downstream pressure
    if style == "smooth":
        p_min = P0 - 0.0
    else:
        p_min = P0 - 0.0
    # a recovering diffuser or angled tooth lets the throat sit below the stage exit only if the exit velocity head is recovered;
    # the recovered rise is reported separately, and the throat minimum is taken as the stage downstream pressure (conservative for the smooth case)
    return q, p_min, (p_min - PV) / q, eta

ST = {"inputs": dict(sigma_single_stage_reference=V((P0 - PV) / (0.5 * RHO * v0 ** 2), "DERIVED"),
    throat_velocity_coefficient=V(CV_TH, "ASSUMED"), smooth_stage_loss_zeta=V(ZETA_SMOOTH, "ASSUMED"), labyrinth_stage_loss_zeta=V(ZETA_LAB, "ASSUMED"),
    smooth_recovery_share=V(REC["smooth"], "ASSUMED"), labyrinth_recovery_share_square_tooth=V(REC["labyrinth"], "ASSUMED"),
    tooth_angles_deg=V(", ".join("%g" % a for a in ANG), "ASSUMED"), angle_recovery_multiplier=V(", ".join("%g" % a for a in ANG_REC), "ASSUMED"),
    contraction_bellmouth=V(CC_BELL, "ASSUMED"), contraction_cone=V(CC_CONE, "ASSUMED"), contraction_sharp=V(CC_SHARP, "ASSUMED"))}

cav = {}
for N in NS:
    q, ps, ss, es = stage_state(N, "smooth")
    row = dict(stage_dP_Pa=V(DP / N, "DERIVED"), throat_velocity_m_s=V(math.sqrt(2 * q / RHO), "MODELED"),
        throat_dynamic_head_Pa=V(q, "MODELED"), min_pressure_Pa=V(ps, "MODELED"), sigma_smooth=V(ss, "MODELED"),
        sigma_valve_form_downstream_over_drop=V((P0 - PV) / (DP / N), "DERIVED"))
    for i, a in enumerate(ANG):
        ql, pl, sl, el = stage_state(N, "labyrinth", i)
        row["labyrinth_angle_%g" % a] = dict(sigma=V(sl, "MODELED"), recovery_share=V(el, "ASSUMED"),
            static_pressure_rise_after_gap_Pa=V(el * ql, "MODELED"))
    row["smooth_static_pressure_rise_after_throat_Pa"] = V(es * q, "MODELED")
    cav[str(N)] = row
ST["cavitation_by_N"] = cav
ST["N_needed"] = dict(
    sigma_1=V(n_needed(lambda n: stage_state(n, "smooth")[2], 1.0), "DERIVED"),
    sigma_1p5=V(n_needed(lambda n: stage_state(n, "smooth")[2], 1.5), "DERIVED"),
    note=V("sigma depends on the stage drop and the stage downstream pressure, not on the tooth style, when the throat reaches the stage downstream pressure; N counts equal staggered teeth and the worst point is the last gap, which discharges into the receiving chamber while it is near 1 atm", "DERIVED"))

# runtime: conductance of N stages in series with narrowed throats; baseline is the single 0.02 m nozzle, Cd 0.97
def conductance_ratio(N, style, dr):
    return dr * dr * math.sqrt(K1 / stage_loss(N, style))
rt = {}
b_iso = res["self_start_runs"]["R=0.3|isothermal"]
b_adi = res["self_start_runs"]["R=0.3|adiabatic_1.4"]
for style in ("smooth", "labyrinth"):
    for N in NS:
        for dr in NARROW:
            qr = conductance_ratio(N, style, dr)
            rt["%s|N=%d|d_ratio=%g" % (style, N, dr)] = dict(flow_ratio_to_baseline=V(qr, "MODELED"), flow_m3_s=V(Q0 * qr, "MODELED"),
                entrainment_phase_isothermal_s=V(b_iso["phase1_time_s"]["v"] / qr, "MODELED"),
                entrainment_phase_adiabatic_s=V(b_adi["phase1_time_s"]["v"] / qr, "MODELED"),
                time_to_valve_close_isothermal_s=V(b_iso["total_time_to_valve_close_s"]["v"] / qr, "MODELED"),
                runtime_extension_factor=V(1.0 / qr, "MODELED"))
ST["runtime"] = rt
ST["runtime_baseline"] = dict(entrainment_phase_isothermal_s=V(b_iso["phase1_time_s"]["v"], "MODELED"),
    entrainment_phase_adiabatic_s=V(b_adi["phase1_time_s"]["v"], "MODELED"),
    time_to_valve_close_isothermal_s=V(b_iso["total_time_to_valve_close_s"]["v"], "MODELED"),
    note=V("time scales as 1 / flow ratio because the pressure history is unchanged when only the conductance changes; the entrainment ratio M does not depend on absolute flow", "DERIVED"))

# pressure recovery and entrainment tradeoff
tr = {}
for style in ("smooth", "labyrinth"):
    for N in NS:
        q, p_min, sg, eta = stage_state(N, style, 0)
        cn_eff = 1.0 / math.sqrt(stage_loss(N, style))
        eB, mB = jet_best(cn_eff)
        tr["%s|N=%d" % (style, N)] = dict(
            throat_dynamic_head_Pa=V(q, "MODELED"),
            static_pressure_rise_after_throat_Pa=V(eta * q, "MODELED"),
            static_pressure_rise_fraction_of_stage_drop=V(eta * q / (DP / N), "MODELED"),
            min_static_pressure_Pa=V(p_min, "MODELED"),
            inlet_stagnation_pressure_Pa=V(PAMB, "DERIVED"),
            exit_stagnation_pressure_Pa=V(P0, "DERIVED"),
            total_head_loss_Pa=V(DP, "DERIVED"),
            motive_velocity_coefficient_effective=V(cn_eff, "MODELED"),
            jet_pump_max_efficiency=V(eB, "MODELED"), jet_pump_M_at_max=V(mB, "MODELED"))
ST["tradeoff"] = tr
eB0, mB0 = jet_best(CD)
ST["tradeoff_baseline_single_nozzle"] = dict(jet_pump_max_efficiency=V(eB0, "MODELED"), jet_pump_M_at_max=V(mB0, "MODELED"))
ST["tradeoff_note"] = V("static pressure rises after each throat by the recovered share of the throat dynamic head, but the stagnation pressure at the letdown exit equals the receiving-chamber pressure plus a negligible exit velocity head and cannot exceed the inlet stagnation pressure; the head is converted or dissipated, never created", "DERIVED")

# intake shape
SHAPES = {"smooth_bellmouth": (0.98, CC_BELL), "tapered_cone": (0.85, CC_CONE), "sharp_edged_orifice": (0.61, CC_SHARP)}
shp = {}
for nm, (cd, cc) in SHAPES.items():
    Qs = cd * AN * math.sqrt(2 * DP / RHO)
    vvc = cd / cc * math.sqrt(2 * DP / RHO)
    dyn = 0.5 * RHO * vvc * vvc
    shp[nm] = dict(Cd=V(cd, "ASSUMED"), Cc=V(cc, "ASSUMED"), flow_m3_s=V(Qs, "MODELED"), flow_ratio_to_baseline_Cd097=V(Qs / Q0, "DERIVED"),
        vena_contracta_velocity_m_s=V(vvc, "MODELED"), sigma_at_vena_contracta=V((P0 - PV) / dyn, "MODELED"),
        entrainment_phase_isothermal_s=V(b_iso["phase1_time_s"]["v"] / (Qs / Q0), "MODELED"),
        entrainment_phase_adiabatic_s=V(b_adi["phase1_time_s"]["v"] / (Qs / Q0), "MODELED"))
ST["intake_shapes"] = shp

# graduated intake diameters and graduated compartment volumes: dynamic chain of N sealed interlocking compartments
def grad_list(N, kind):
    if kind == "equal": wts = [1.0] * N
    elif kind == "increasing_small_to_large": wts = [float(i + 1) for i in range(N)]
    else: wts = [float(N - i) for i in range(N)]
    return [x / sum(wts) for x in wts]

def area_list(N, kind):
    if kind == "equal": f = [1.0] * N
    elif kind == "small_first_wider_later": f = [1.0 + 0.5 * i for i in range(N)]
    else: f = [1.0 + 0.5 * (N - 1 - i) for i in range(N)]
    return [AN * x for x in f]

def chain(N, vols, areas, gamma, cd=0.97, cc=CC_BELL):
    vols = np.array(vols, float); areas = np.array(areas, float)
    w = np.zeros(N)
    def press():
        return P0 * (vols / np.maximum(vols - w, 1e-12)) ** gamma
    Q0a = cd * areas[0] * math.sqrt(2 * DP / RHO)
    dt = 0.002 * vols.sum() / Q0a
    min_sig = np.full(N, np.inf); max_dp = np.zeros(N); t = 0.0; t99 = float("nan"); steps = 0
    while steps < 6000000:
        p = press()
        pu = np.concatenate([[PAMB], p[:-1]])
        dpl = pu - p
        Q = np.where(dpl > 0, cd * areas * np.sqrt(2 * np.maximum(dpl, 0) / RHO), 0.0)
        act = dpl > 0
        max_dp = np.maximum(max_dp, np.where(act, dpl, 0))
        vvc = Q / (cc * areas)
        sg = np.where(act & (vvc > 0), (p - PV) / np.maximum(0.5 * RHO * vvc * vvc, 1e-30), np.inf)
        min_sig = np.minimum(min_sig, sg)
        inflow = np.concatenate([Q, [0.0]])
        w = np.minimum(w + (inflow[:-1] - inflow[1:]) * dt, vols * (1 - 1e-12))
        t += dt; steps += 1
        if press()[N - 1] >= P0 + 0.99 * DP:
            t99 = t; break
    return t99, [float(x) for x in min_sig], [float(x) for x in max_dp], steps

grad = {}
for N in (4, 6):
    for vk in ("equal", "increasing_small_to_large", "decreasing_large_to_small"):
        for ak in ("equal", "small_first_wider_later", "large_first_narrower_later"):
            for gname, gam in (("isothermal", 1.0), ("adiabatic_1.4", 1.4)):
                t99, ms_, md, steps = chain(N, grad_list(N, vk), area_list(N, ak), gam)
                grad["N=%d|vol=%s|intake=%s|%s" % (N, vk, ak, gname)] = dict(
                    t99_last_compartment_s=V(t99, "MODELED"), worst_sigma=V(min(ms_), "MODELED"),
                    min_sigma_by_intake=V(", ".join("%.6g" % x for x in ms_), "MODELED"),
                    max_stage_dP_Pa=V(", ".join("%.6g" % x for x in md), "MODELED"),
                    volumes_m3=V(", ".join("%.6g" % x for x in grad_list(N, vk)), "DERIVED"),
                    intake_area_ratio=V(", ".join("%.6g" % (x / AN) for x in area_list(N, ak)), "DERIVED"), steps=V(steps, "DERIVED"))
ST["graduated"] = grad
res["staggered_teeth"] = ST

dump(res, "results/sim_E_ballast.json")
print("done E")
