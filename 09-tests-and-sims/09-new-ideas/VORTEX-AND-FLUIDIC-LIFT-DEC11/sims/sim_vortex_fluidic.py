#!/usr/bin/env python3
# Vortex tube, outward heat reuse, tapered spreading, hydraulic ram, hydrostatic lift, jet pump.
# Public-safe paper model. Deterministic: no random numbers, sorted JSON keys.
import math, json, os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'results', 'sim_vortex_fluidic.json')
def V(x, t):
    return {'value': float('%.6g' % x), 'tag': t}

# ---------------- constants ----------------
h = 6.62607015e-34; c0 = 2.99792458e8; kB = 1.380649e-23  # PUBLISHED SI exact
LAM = 1550e-9; PSIG = 1e-3  # ASSUMED, same as 063 runs
ISO = 181.99; THR = 158.923  # MODELED / DERIVED in 063 runs
g = 1.4; R = 287.05; cp = 1005.0; pa = 101325.0; Tamb = 300.0  # PUBLISHED air properties; ambient ASSUMED
RHO_STD = 1.204  # PUBLISHED air density 20 C, 1 atm
J = {}

# ---------------- A. 063 Kirchhoff floor, same formula as 063 Wave-3 ----------------
def nocc(nu, T):
    return 1.0 / math.expm1(h * nu / (kB * T))
def floors(T, lam=1550e-9, dlam=0.8e-9):
    nu = c0 / lam; dnu = c0 * dlam / lam ** 2; Ns = PSIG * lam / (h * c0)
    smf = 2 * nocc(nu, T) * dnu
    modes = 2 * (math.pi * (0.5e-3) ** 2 * math.pi * 0.14 ** 2) / lam ** 2
    opn = modes * nocc(nu, T) * dnu
    return 10 * math.log10(Ns / opn), 10 * math.log10(Ns / smf)
def comb(a, b):
    return -10 * math.log10(10 ** (-a / 10) + 10 ** (-b / 10))
def solveT(target, idx):
    lo, hi = 50.0, 300.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if floors(mid)[idx] > target: lo = mid
        else: hi = mid
    return 0.5 * (lo + hi)
A = {}
for T in [300.0, 250.0, 77.0]:
    o, s = floors(T)
    A['T%dK' % T] = dict(open_floor_dB=V(o, 'DERIVED'), smf_floor_dB=V(s, 'DERIVED'),
                         open_total_with_parts_sum_dB=V(comb(o, ISO), 'DERIVED'), smf_total_with_parts_sum_dB=V(comb(s, ISO), 'DERIVED'))
A['wall_T_for_open_floor_at_one_photon_line_K'] = V(solveT(THR, 0), 'DERIVED')
A['wall_T_for_open_floor_at_parts_sum_181p99_K'] = V(solveT(ISO, 0), 'DERIVED')
A['note'] = 'reproduces 063 Wave-3: open 137.258 at 300 K, 164.134 at 250 K, fiber 180.297 at 300 K; totals combine wall glow with the 181.99 parts sum'
J['A_063_floor_anchor'] = A

# ---------------- B. Ranque-Hilsch vortex tube on 063 walls ----------------
def eta_c(mu):  # cold-end drop / isentropic drop, shape fitted to typical vendor charts (ASSUMED)
    return 0.62 * (1 - mu) ** 0.7
def pr_of(pg):
    return (pg * 1e5 + pa) / pa
def dTs(Tin, pg):
    return Tin * (1 - pr_of(pg) ** (-(g - 1) / g))
def Tcold(Tin, pg, mu):
    return Tin - eta_c(mu) * dTs(Tin, pg)
def Thot(Tin, Tc, mu):
    return Tin + mu * (Tin - Tc) / (1 - mu)  # adiabatic tube energy balance
ETA_COMP = 0.6  # ASSUMED isothermal wire-to-air efficiency of a small compressor
def wspec(pg):
    return R * Tamb * math.log(pr_of(pg)) / ETA_COMP  # J per kg of air
PURGE = 0.15  # ASSUMED desiccant dryer purge share needed so 225-250 K air does not frost
M_REF = 8 * 0.000471947 * RHO_STD  # 8 SCFM reference tube at 6.9 bar g (ASSUMED size); 1 SCFM = 0.000471947 m3/s PUBLISHED
def mflow(pg):
    return M_REF * pr_of(pg) / pr_of(6.9)
DELTA = 5.0  # ASSUMED approach between wall and spent cold air
TW = 250.0
LOADS = {'full_box_0p1m_25mm_foam': 0.03 * 0.06 / 0.025, 'small_cold_shield_around_detector_view': 0.005}  # UA W/K ASSUMED
PG = [4.0, 5.0, 6.0, 7.0, 8.0]; MU = [0.2, 0.3, 0.4, 0.5, 0.6, 0.7]
B = {'grid': {}}
best = None
for pg in PG:
    for mu in MU:
        Tc = Tcold(Tamb, pg, mu); Th = Thot(Tamb, Tc, mu)
        q = mu * cp * (TW - DELTA - Tc)  # J per kg inlet air at 250 K wall
        cop = q / wspec(pg) if q > 0 else 0.0
        cop_dry = q / (wspec(pg) / (1 - PURGE)) if q > 0 else 0.0
        m = mflow(pg); row = dict(T_cold_K=V(Tc, 'MODELED'), T_hot_K=V(Th, 'MODELED'), isentropic_drop_K=V(dTs(Tamb, pg), 'DERIVED'),
                 mass_flow_kg_s=V(m, 'ASSUMED'), compressor_W=V(m * wspec(pg), 'MODELED'), COP_at_250K_wall=V(cop, 'MODELED'),
                 COP_at_250K_wall_with_dryer_purge=V(cop_dry, 'MODELED'))
        for ln, UA in LOADS.items():
            C = mu * m * cp
            Tw = (C * (Tc + DELTA) + UA * Tamb) / (C + UA)
            o, s = floors(Tw)
            row['fixed_8scfm_tube_' + ln] = dict(wall_K=V(Tw, 'MODELED'), open_floor_dB=V(o, 'MODELED'), open_total_dB=V(comb(o, ISO), 'MODELED'))
        B['grid']['p%gbar_mu%g' % (pg, mu)] = row
        if best is None or cop > best[0]: best = (cop, pg, mu)
B['best_COP_point'] = dict(COP=V(best[0], 'MODELED'), p_bar_g=V(best[1], 'ASSUMED'), cold_fraction=V(best[2], 'ASSUMED'),
                          COP_with_dryer_purge=V(best[0] * (1 - PURGE), 'MODELED'))
# lowest wall temperature (no load)
Tmin = min(Tcold(Tamb, pg, mu) for pg in PG for mu in MU) + DELTA
B['lowest_wall_K_no_load_plain'] = V(Tmin, 'MODELED'); B['lowest_wall_open_floor_dB_plain'] = V(floors(Tmin)[0], 'MODELED')
# regenerative: spent cold air (at TW - DELTA) precools the inlet, effectiveness 0.8 ASSUMED
EPS = 0.8; regen = {}; bestr = None
for pg in PG:
    for mu in MU:
        Tin = Tamb - EPS * mu * (Tamb - (TW - DELTA))
        Tc = Tcold(Tin, pg, mu); q = mu * cp * (TW - DELTA - Tc)
        cop = q / wspec(pg) if q > 0 else 0.0
        regen['p%gbar_mu%g' % (pg, mu)] = dict(T_inlet_precooled_K=V(Tin, 'MODELED'), T_cold_K=V(Tc, 'MODELED'), COP_at_250K_wall=V(cop, 'MODELED'))
        if bestr is None or cop > bestr[0]: bestr = (cop, pg, mu)
B['regenerative_precool'] = dict(rows=regen, best_COP=V(bestr[0], 'MODELED'), best_p_bar_g=V(bestr[1], 'ASSUMED'), best_mu=V(bestr[2], 'ASSUMED'),
                                 effectiveness=V(EPS, 'ASSUMED'))
# full regenerative loop limit at zero load: inlet precooled by its own cold exhaust, fixed point
def regen_zero_load(pg, mu):
    Tin = Tamb
    for _ in range(500):
        Tc = Tcold(Tin, pg, mu); Tin = Tamb - EPS * mu * (Tamb - Tc)
    return Tcold(Tin, pg, mu)
Trz = min(regen_zero_load(pg, mu) for pg in PG for mu in MU)
B['regenerative_lowest_cold_K_zero_load'] = V(Trz, 'MODELED'); B['regenerative_lowest_wall_open_floor_dB'] = V(floors(Trz + DELTA)[0], 'MODELED')
# competitors for 250 K wall, heat rejected at 310 K (ASSUMED sink 10 K over ambient)
TH = 310.0; TCw = TW - DELTA; ZT = 0.8  # ZT ASSUMED typical Bi2Te3
def cop_tec(Tc, Th, zt=ZT):
    s = math.sqrt(1 + zt); return Tc / (Th - Tc) * (s - Th / Tc) / (s + 1)
c1 = cop_tec(TCw, TH)
best2 = None
for i in range(1, 650):
    Ti = TCw + i * (TH - TCw) / 650.0
    a, b = cop_tec(TCw, Ti), cop_tec(Ti, TH)
    if a > 0 and b > 0:
        cop2 = 1.0 / (1.0 / a + (1 + 1.0 / a) / b)
        if best2 is None or cop2 > best2[0]: best2 = (cop2, Ti)
cvc = 0.35 * TCw / (TH - TCw)  # 0.35 of Carnot ASSUMED for a miniature vapor-compression unit
cst = 0.12 * 72.0 / (TH - 72.0)  # 77 K walls, 72 K cold tip, 0.12 of Carnot ASSUMED small Stirling
COMP = dict(vortex_best=best[0], vortex_best_with_dryer=best[0] * (1 - PURGE), vortex_regenerative_best=bestr[0], tec_single_stage=c1, tec_two_stage=best2[0],
            mini_vapor_compression=cvc)
B['competitors_250K'] = {k: dict(COP=V(v, 'MODELED'), **{('input_W_' + ln): V(UA * (Tamb - TW) / v, 'MODELED') for ln, UA in LOADS.items()}) for k, v in COMP.items()}
B['competitors_250K']['tec_two_stage']['intermediate_K'] = V(best2[1], 'MODELED')
B['carnot_COP_245K_to_310K'] = V(TCw / (TH - TCw), 'DERIVED')
B['stirling_77K_walls'] = dict(COP=V(cst, 'MODELED'), **{('input_W_' + ln): V(UA * (Tamb - 77.0) / cst, 'MODELED') for ln, UA in LOADS.items()},
                               note='vortex tube cannot reach 77 K in this grid; Stirling cold heads vibrate and need their own isolation')
# acoustic and vibration penalty on an optical cavity
SPL0 = 95.0; MUFF = 20.0; DIST = 20 * math.log10(3.0); TL = 30.0  # ASSUMED unmuffled 95 dB at 1 m, muffler 20 dB, 3 m away, 30 dB enclosure loss
def disp(spl):
    p = 20e-6 * 10 ** (spl / 20); F = p * 0.01; return F / 1e6  # 0.01 m2 panel, 1e6 N/m mount ASSUMED
ac = {}
for name, spl in [('tube_on_box_unmuffled', SPL0), ('tube_on_box_muffled', SPL0 - MUFF), ('muffled_3m_away', SPL0 - MUFF - DIST), ('muffled_3m_away_inside_30dB_enclosure', SPL0 - MUFF - DIST - TL)]:
    d = disp(spl)
    ac[name] = dict(SPL_dB=V(spl, 'MODELED'), panel_motion_m=V(d, 'MODELED'), share_of_lambda_over_100=V(d / (LAM / 100), 'MODELED'), share_of_0p1nm_lock=V(d / 1e-10, 'MODELED'))
B['acoustic_penalty'] = ac
J['B_063_vortex_wall_cooling'] = B

# ---------------- C. vortex dual-stream water capture 039 / 042 ----------------
def psat(T):
    t = T - 273.15
    if t >= 0: return 611.2 * math.exp(17.62 * t / (243.12 + t))  # PUBLISHED Magnus (WMO) over water
    return 611.2 * math.exp(22.46 * t / (272.62 + t))  # PUBLISHED Magnus over ice
def wsat(T, p):
    ps = psat(T); return 0.622 * ps / (p - ps)
TA = 303.15; RH = 0.6  # ASSUMED ambient
w0 = 0.622 * RH * psat(TA) / (pa - RH * psat(TA))
HFG = 2.45e6  # PUBLISHED latent heat near 20 C, J/kg
QREG = 3.5e6  # ASSUMED desiccant regeneration energy per kg water
CAPT = 0.7  # ASSUMED share of desorbed vapor condensed against ambient air
C = {'ambient_humidity_ratio': V(w0, 'DERIVED'), 'rows': {}}
bestw = None
for pg in PG:
    for mu in MU:
        m = mflow(pg); W = m * wspec(pg); Tc = Tcold(Tamb, pg, mu); Th = Thot(Tamb, Tc, mu)
        wA = max(0.0, w0 - wsat(313.15, pr_of(pg) * pa)) * m  # aftercooler condensate at 40 C
        Qc = max(0.0, mu * m * cp * (273.15 - Tc))
        dw = w0 - wsat(280.15, pa); qa = (1006 + 1860 * w0) * (TA - 280.15) + HFG * dw
        wB = Qc / qa * dw
        Qh = max(0.0, (1 - mu) * m * cp * (Th - 333.15)); wC = CAPT * Qh / QREG
        Lk = lambda kg_s: kg_s * 3600.0 / (W / 1000.0)
        row = dict(compressor_W=V(W, 'MODELED'), T_hot_K=V(Th, 'MODELED'), aftercooler_L_per_h=V(wA * 3600, 'MODELED'), cold_condenser_L_per_h=V(wB * 3600, 'MODELED'),
                   hot_desiccant_L_per_h=V(wC * 3600, 'MODELED'), L_per_kWh_cold_only=V(Lk(wB), 'MODELED'), L_per_kWh_cold_plus_hot=V(Lk(wB + wC), 'MODELED'),
                   L_per_kWh_all_three=V(Lk(wA + wB + wC), 'MODELED'))
        C['rows']['p%gbar_mu%g' % (pg, mu)] = row
        tot = Lk(wA + wB + wC)
        if bestw is None or tot > bestw[0]: bestw = (tot, pg, mu, Lk(wB), Lk(wB + wC), (wA + wB + wC) * 3600)
C['best'] = dict(L_per_kWh_all_three=V(bestw[0], 'MODELED'), p_bar_g=V(bestw[1], 'ASSUMED'), mu=V(bestw[2], 'ASSUMED'),
                 L_per_kWh_cold_only=V(bestw[3], 'MODELED'), L_per_kWh_cold_plus_hot=V(bestw[4], 'MODELED'), L_per_h_if_air_is_free=V(bestw[5], 'MODELED'))
C['compressor_dehumidifier_L_per_kWh'] = V(2.0, 'ASSUMED')
C['thermodynamic_floor_L_per_kWh'] = V(3.6e6 / (461.5 * TA * math.log(1 / RH)), 'DERIVED')
C['gap_factor_dehumidifier_over_vortex_best'] = V(2.0 / bestw[0], 'MODELED')
J['C_039_042_vortex_water'] = C

# ---------------- D. outward heat reuse on the vortex hot stream and compressor ----------------
def teg_eff(Th, Tc=300.0, zt=ZT):
    s = math.sqrt(1 + zt); return (1 - Tc / Th) * (s - 1) / (s + Tc / Th)
Dd = {}
for pg in [6.9, 8.0]:
    for mu in [0.5, 0.7]:
        m = mflow(pg); W = m * wspec(pg); Tc = Tcold(Tamb, pg, mu); Th = Thot(Tamb, Tc, mu)
        Qh = (1 - mu) * m * cp * (Th - Tamb)
        teg = teg_eff(0.5 * (Th + Tamb)) * Qh  # mean hot-side temperature as the stream cools
        orc = 0.4 * (1 - Tamb / (0.5 * (Th + Tamb))) * Qh  # 0.4 of Carnot ASSUMED
        Qc = mu * m * cp * (TW - DELTA - Tc)
        comp_heat = 0.8 * W  # ASSUMED recoverable compressor heat
        Dd['p%gbar_mu%g' % (pg, mu)] = dict(T_hot_K=V(Th, 'MODELED'), hot_stream_heat_W=V(Qh, 'MODELED'), TEG_W=V(teg, 'MODELED'), TEG_share_of_compressor=V(teg / W, 'MODELED'),
            ORC_W=V(orc, 'MODELED'), cold_W_at_250K=V(max(Qc, 0.0), 'MODELED'), preheat_reuse_W_hot_plus_compressor=V(0.8 * Qh + comp_heat, 'MODELED'),
            useful_out_per_electric_in_cooling_plus_heat_reuse=V((max(Qc, 0.0) + 0.8 * Qh + comp_heat) / W, 'MODELED'), compressor_W=V(W, 'MODELED'))
J['D_outward_heat_reuse'] = dict(rows=Dd, note='TEG ZT 0.8, ORC 0.4 of Carnot, 0.8 of hot-stream heat and 0.8 of compressor input recoverable as low-grade heat, all ASSUMED; heat reuse is low-grade heat, not electricity')

# ---------------- E. outward blow-off and tapered diamond-graphite spreading ----------------
KCU, KD, KG = 401.0, 2000.0, 1500.0  # copper PUBLISHED; CVD diamond and graphite in-plane ASSUMED
E = {}
for share in [0.986818, 0.995749]:  # fluorescence heat share MODELED in 063 Wave-3
    P = PSIG * share
    dcu = P / (2 * math.pi * KCU * 1e-4) * math.log(10 / 0.5)
    dtp = P / (2 * math.pi) * (math.log(1.0 / 0.5) / (KD * 3e-4) + math.log(10.0 / 1.0) / (KG * 1e-4))
    rows = {}
    for Tw in [300.0, 250.0]:
        f = math.pi * (1e-3) ** 2 / 0.01  # spot share of viewed wall area ASSUMED 0.01 m2
        nu = c0 / LAM
        for nm, dT in [('copper_0p1mm', dcu), ('tapered_diamond_0p3mm_then_graphite_0p1mm', dtp)]:
            n_eff = (1 - f) * nocc(nu, Tw) + f * nocc(nu, Tw + dT)
            base = floors(Tw)[0]; new = base - 10 * math.log10(n_eff / nocc(nu, Tw))
            rows['T%dK_%s' % (Tw, nm)] = dict(spot_rise_K=V(dT, 'DERIVED'), open_floor_dB=V(new, 'MODELED'), loss_vs_uniform_dB=V(base - new, 'MODELED'))
    E['heat_share_%g' % share] = dict(heat_W=V(P, 'DERIVED'), rows=rows)
E['note'] = 'fluorescence heat in 063 is at the 1 mW signal scale, so spreading changes the floor only slightly; the 063 floor is set by the whole wall temperature'
# 048/050/041 hot spot, 1 W into 1 mm radius
def spot(P, t_d, t_g):
    return P / (2 * math.pi) * (math.log(1.0 / 0.5) / (KD * t_d) + math.log(10.0 / 1.0) / (KG * t_g))
E['hotspot_1W_048_050'] = dict(copper_1mm_K=V(1.0 / (2 * math.pi * KCU * 1e-3) * math.log(10 / 0.5), 'DERIVED'),
                               tapered_diamond_0p3mm_graphite_1mm_K=V(spot(1.0, 3e-4, 1e-3), 'DERIVED'),
                               prior_public_Christmas_tree_taper_K=V(7.01791, 'MODELED'), note='simple radial conduction, sink at 10 mm radius; prior public figure from the canal-lock leftovers run')
# 041 battery: TEG harvesting from a 20 K pack-to-ambient gap
E['battery_041_TEG'] = dict(efficiency_at_20K_gap=V(teg_eff(320.0, 300.0), 'MODELED'), harvest_W_per_100W_heat=V(100 * teg_eff(320.0, 300.0), 'MODELED'),
                            note='low-grade; outward blow-off to ambient or cabin preheat is the larger lever')
J['E_blowoff_and_tapered_spreading'] = E

# ---------------- F. vortex spot cooling 048 / 050 ----------------
F = {}
bs = None
for pg in PG:
    for mu in MU:
        Tc = Tcold(Tamb, pg, mu)
        cop = mu * cp * (325.0 - Tc) / wspec(pg)
        if bs is None or cop > bs[0]: bs = (cop, pg, mu, Tc)
plain = cp * (325.0 - Tamb) / wspec(6.9)
liq = 103.037; fan = 50.0  # liq MODELED Wave-2; fan COP ASSUMED
F['vortex_best_COP_chip_330K'] = V(bs[0], 'MODELED'); F['vortex_best_p_bar_g'] = V(bs[1], 'ASSUMED'); F['vortex_best_mu'] = V(bs[2], 'ASSUMED')
F['plain_air_jet_COP_same_air'] = V(plain, 'MODELED')
F['liquid_gel_pump_COP_wave2'] = V(liq, 'MODELED'); F['liquid_plus_radiator_fan_COP'] = V(1 / (1 / liq + 1 / fan), 'MODELED')
F['gap_factor_liquid_fan_over_vortex'] = V((1 / (1 / liq + 1 / fan)) / bs[0], 'MODELED')
hair = 500.0; hwat = 4.36 * 0.607 / 1.71539e-4  # air jet ASSUMED; water Nu 4.36 PUBLISHED, k 0.607 PUBLISHED, d Wave-2 MODELED
F['air_jet_W_per_cm2_at_330K'] = V(hair * (330.0 - bs[3]) * 1e-4, 'MODELED'); F['water_channel_h_W_m2K'] = V(hwat, 'DERIVED')
F['water_channel_W_per_cm2_35K'] = V(hwat * 35.0 * 1e-4, 'MODELED')
# sub-ambient spot, chip held at 280 K
bsub = max(mu * cp * (275.0 - Tcold(Tamb, pg, mu)) / wspec(pg) for pg in PG for mu in MU)
F['vortex_best_COP_chip_280K_subambient'] = V(bsub, 'MODELED'); F['tec_COP_275K_to_310K'] = V(cop_tec(275.0, 310.0), 'MODELED')
F['jet_pump_secondary_loop_COP'] = None  # filled after section I
J['F_048_050_spot_cooling'] = F

# ---------------- G. hydraulic ram 040 / 064 ----------------
RHO = 997.0; GR = 9.80665  # PUBLISHED water 25 C, standard gravity
def eta_ram(r):
    return max(0.2, 0.75 - 0.02 * r)  # ASSUMED, falls with lift ratio
QD = 1e-3; Dp = 0.05; Lp = 10.0; AW = 1200.0  # drive 1 L/s, 50 mm pipe, 10 m pipe, wave speed, ASSUMED
vd = QD / (math.pi * Dp ** 2 / 4); dpj = RHO * AW * vd; hsurge = dpj / (RHO * GR)
G = {'drive_velocity_m_s': V(vd, 'DERIVED'), 'joukowsky_surge_Pa': V(dpj, 'DERIVED'), 'joukowsky_surge_head_m': V(hsurge, 'DERIVED'),
     'valve_close_time_limit_s': V(2 * Lp / AW, 'DERIVED'), 'rows': {}}
for H in [1.0, 2.0, 3.0, 5.0]:
    for r in [2.0, 5.0, 10.0, 20.0]:
        hd = r * H; e = eta_ram(r); q = e * QD * H / hd
        Ph = RHO * GR * q * hd
        G['rows']['H%gm_ratio%g' % (H, r)] = dict(delivery_head_m=V(hd, 'DERIVED'), efficiency=V(e, 'ASSUMED'), delivered_L_per_day=V(q * 86400 * 1000, 'MODELED'),
            waste_share=V(1 - q / QD, 'MODELED'), hydraulic_W=V(Ph, 'MODELED'), electric_pump_kWh_per_year_same_duty=V(Ph / 0.5 * 8760 / 1000, 'MODELED'),
            within_surge_limit=(hd - H) <= hsurge, brine_1200_head_m=V(hd * 1000 / 1200.0, 'DERIVED'))
vcur = 1.0; hcur = 0.5 * 1025 * vcur ** 2 / (1025 * GR)
G['064_at_100m'] = dict(current_dynamic_head_m=V(hcur, 'DERIVED'), lift_ratio_needed=V(100.0 / hcur, 'DERIVED'), delivered_share_of_drive_flow=V(0.2 * hcur / 100.0, 'MODELED'),
    internal_low_pressure_sink_net_energy_share=V(eta_ram(2.0) - 1.0, 'MODELED'),
    note='no natural fall at depth; an internal 1 atm sink costs more pump work to empty than the ram returns; current-driven surge gives only a dynamic head of about 5 cm')
J['G_hydraulic_ram'] = G

# ---------------- H. opposing-flow mid-restrictor lift (hydrostatic pad) and mounts ----------------
MUW = 0.89e-3  # PUBLISHED water viscosity 25 C
Rp, R0 = 0.1, 0.05
Aeff = math.pi * (Rp ** 2 - R0 ** 2) / (2 * math.log(Rp / R0))
def Tsd(f, fn, z):
    r = f / fn; return math.sqrt((1 + (2 * z * r) ** 2) / ((1 - r * r) ** 2 + (2 * z * r) ** 2))
fv = [10 ** (-1 + i * (math.log10(400.0) + 1) / 1199.0) for i in range(1200)]
band = [f for f in fv if 10.0 <= f <= 200.0]
def worst(fn, z):
    return 20 * math.log10(max(Tsd(f, fn, z) for f in band))
Hh = {'effective_area_m2': V(Aeff, 'DERIVED'), 'rows': {}}
for mass in [100.0, 1000.0]:
    for gap in [25e-6, 50e-6, 100e-6]:
        W = mass * GR; prr = W / Aeff; ps = 2 * prr
        Q = math.pi * gap ** 3 * prr / (6 * MUW * math.log(Rp / R0)); P = ps * Q / 0.5
        k = 1.5 * W / gap; fn = math.sqrt(k / mass) / (2 * math.pi)
        c = 3 * math.pi * MUW * (Rp ** 4 - R0 ** 4 - (Rp ** 2 - R0 ** 2) ** 2 / math.log(Rp / R0)) / (2 * gap ** 3)
        z = c / (2 * math.sqrt(k * mass))
        ch = MUW * math.pi * (Rp ** 2 - R0 ** 2) / gap; kh = 100.0  # centering spring ASSUMED
        fnh = math.sqrt(kh / mass) / (2 * math.pi); zh = ch / (2 * math.sqrt(kh * mass))
        Hh['rows']['m%gkg_gap%gum' % (mass, gap * 1e6)] = dict(pocket_kPa=V(prr / 1e3, 'DERIVED'), supply_kPa=V(ps / 1e3, 'DERIVED'), flow_L_min=V(Q * 6e4, 'DERIVED'),
            pump_W=V(P, 'MODELED'), vertical_stiffness_N_m=V(k, 'DERIVED'), vertical_fn_Hz=V(fn, 'DERIVED'), vertical_damping_ratio=V(z, 'MODELED'),
            vertical_worst_10_200Hz_dB=V(worst(fn, min(z, 50.0)), 'MODELED'), horizontal_fn_Hz=V(fnh, 'DERIVED'), horizontal_damping_ratio=V(zh, 'MODELED'),
            horizontal_worst_10_200Hz_dB=V(worst(fnh, zh), 'MODELED'))
J['H_hydrostatic_lift'] = Hh
# gas spring from an air vessel (ram-pump style air chamber) for vertical, pad for horizontal
def T2s(f, FN, mu, kr, ZV=0.05):  # same model as Wave-2 public two-stage mount
    m1 = 1.0; ks = m1 * (2 * math.pi * FN) ** 2; k2 = ks * (1 + kr) / kr; k1 = kr * k2
    m2 = mu * m1; c1 = 2 * ZV * math.sqrt(k1 * m1); c2 = 2 * ZV * math.sqrt(k2 * m1); w = 2 * math.pi * f
    a11 = complex(-m1 * w * w + k1, w * c1); a12 = complex(-k1, -w * c1); a22 = complex(-m2 * w * w + k1 + k2, w * (c1 + c2)); b2 = complex(k2, w * c2)
    x2 = b2 / (a22 - a12 * a12 / a11); x1 = -a12 * x2 / a11; return abs(x1)
gs = {}
for FN in [2.0, 1.0, 0.5]:
    t2 = [T2s(f, FN, 3.0, 1.0) for f in fv]
    tb = [T2s(f, FN, 3.0, 1.0) for f in band]
    kk = 100.0 * (2 * math.pi * FN) ** 2; pabs = 100.0 * GR / Aeff + pa
    gs['fn%gHz' % FN] = dict(single_worst_dB=V(worst(FN, 0.05), 'MODELED'), single_peak=V(max(Tsd(f, FN, 0.05) for f in fv), 'MODELED'),
        two_stage_mu3_kequal_worst_dB=V(20 * math.log10(max(tb)), 'MODELED'), two_stage_peak=V(max(t2), 'MODELED'),
        gas_volume_L_for_100kg_on_pad=V(1.4 * pabs * Aeff ** 2 / kk * 1000, 'DERIVED'))
Hg = dict(rows=gs, wave2_two_stage_worst_dB=V(-51.2495, 'MODELED'), wave2_single_worst_dB=V(-26.6675, 'DERIVED'), tuned_mass_bypass_peak=V(4.34047, 'MODELED'),
          note='fn 2 Hz row reproduces Wave-2; softer air-vessel springs shift the band down; static sag of a 0.5 Hz gas spring is held by pressure, not deflection')
J['H2_air_vessel_gas_spring_mount'] = Hg
# pure opposing jet (momentum) and plain buoyancy
jet = {}
for v in [5.0, 10.0, 20.0]:
    Fw = 100.0 * GR; Aj = Fw / (RHO * v * v)
    jet['v%gms' % v] = dict(jet_area_m2=V(Aj, 'DERIVED'), jet_power_W=V(Fw * v / 2, 'DERIVED'))
J['H3_opposing_jet_and_float'] = dict(jet_100kg=jet, float_vertical_transmissibility_dB_rigid_tank=V(0.0, 'DERIVED'),
    note='a floating or neutrally buoyant body in a rigid tank moves with the tank vertically (draft does not change with effective gravity), so floating alone does not isolate vertical motion; it does decouple horizontal motion through weak viscous drag')

# ---------------- I. Venturi jet pump (eductor) ----------------
PV = 3169.0  # PUBLISHED water vapor pressure 25 C
Kn, Ks, Kt, Kd = 0.05, 0.1, 0.1, 0.1  # ASSUMED loss factors
PP0 = 300e3 + pa; PS0 = pa
def jetpump(b, M):
    s = M * b / (1 - b)
    den = (1 + Kn) - (1 + Ks) * s * s
    if den <= 0: return None
    Vn = math.sqrt(2 * (PP0 - PS0) / (RHO * den)); Vs = s * Vn; Vt = b * (1 + M) * Vn
    pe = PS0 - (1 + Ks) * RHO * Vs ** 2 / 2
    pt = pe + RHO * (b * Vn ** 2 + (1 - b) * Vs ** 2 - Vt ** 2) - Kt * RHO * Vt ** 2 / 2
    pd = pt + (1 - Kd) * RHO * Vt ** 2 / 2
    N = (pd - PS0) / (PP0 - pd)
    return N, M * N, pe
I = {}
bestj = None
for b in [0.1, 0.15, 0.2, 0.25, 0.3, 0.4]:
    bm = None; mcav = None
    for i in range(1, 501):
        M = i * 0.01; r = jetpump(b, M)
        if r is None: break
        N, e, pe = r
        if pe < PV and mcav is None: mcav = M
        if N > 0 and pe >= PV and (bm is None or e > bm[0]): bm = (e, M, N)
    I['b%g' % b] = dict(max_efficiency=V(bm[0], 'MODELED'), M_at_max=V(bm[1], 'MODELED'), N_at_max=V(bm[2], 'MODELED'),
                        cavitation_onset_M=V(mcav, 'MODELED') if mcav is not None else 'none below M 5 at 300 kPa drive')
    if bestj is None or bm[0] > bestj[0]: bestj = (bm[0], b, bm[1], bm[2])
J['I_jet_pump'] = dict(rows=I, best_efficiency=V(bestj[0], 'MODELED'), best_area_ratio=V(bestj[1], 'ASSUMED'), best_M=V(bestj[2], 'MODELED'), best_N=V(bestj[3], 'MODELED'),
                       drive_kPa_gauge=V(300.0, 'ASSUMED'))
J['F_048_050_spot_cooling']['jet_pump_secondary_loop_COP'] = V(liq * bestj[0], 'MODELED')

with open(OUT, 'w') as fh:
    json.dump(J, fh, indent=1, sort_keys=True)
print('wrote', os.path.normpath(OUT))
