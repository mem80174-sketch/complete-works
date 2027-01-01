#!/usr/bin/env python3
# PUBLIC-20-AND-WORLDBEST-DEC11: all 20 remaining public rough-number checks + world-best benchmark data.
# . Public packets only. No claim text. Nothing filed, sent or posted.
# Labels: PUBLISHED (cited value, unrounded as printed by source), DERIVED (arithmetic on published relations),
# MODELED (model output), ASSUMED (swept input). Triples are worst / middle / best unless stated.
import json, math, os
import numpy as np
from scipy.special import i1, k1
from scipy import sparse
from scipy.sparse.linalg import spsolve
H = os.path.dirname(os.path.abspath(__file__))
OUT = {}; LEDGER = []
def g(x): return float(f"{x:.6g}")
def led(name, v):
    LEDGER.append([name, float(v)]); return v
G0 = 9.80665
# ---------- NIST water saturation table (read-only, already on file) ----------
NIST = '/workspace/legal/09-new-ideas/released-four-dec10/data/nist-water-sat.txt'
L = open(NIST).read.splitlines; hdr = L[0].split('\t')
ip = hdr.index('Pressure (kPa)'); ihl = hdr.index('Enthalpy (l, kJ/kg)'); ihv = hdr.index('Enthalpy (v, kJ/kg)'); icp = hdr.index('Cp (l, J/g*K)')
SAT = {float(l.split('\t')[0]): (float(l.split('\t')[ip]), float(l.split('\t')[ihv]) - float(l.split('\t')[ihl]), float(l.split('\t')[icp])) for l in L[1:]}
KS = sorted(SAT)
def _ip(T, i):
    if T <= KS[0]: return SAT[KS[0]][i]
    if T >= KS[-1]: return SAT[KS[-1]][i]
    for a, b in zip(KS, KS[1:]):
        if a <= T <= b: return SAT[a][i] + (T - a) / (b - a) * (SAT[b][i] - SAT[a][i])
psat = lambda T: _ip(T, 0); hfg = lambda T: _ip(T, 1); cpw = lambda T: _ip(T, 2)
# Conde 2004 LiCl VLE + dilution (PUBLISHED parameters, copied read-only from LEFTOVERS-DEEP-SIMS-DEC10/sims/deep_sims.py)
TC = 647.096
VLE = [0.28, 4.30, 0.60, 0.21, 5.10, 0.49, 0.362, -4.75, -0.40, 0.03]
DIL = [0.845, -1.965, -2.265, 0.6, 169.105, 457.850]
def aw(w, T):
    p0, p1, p2, p3, p4, p5, p6, p7, p8, p9 = VLE; t = (T + 273.15) / TC
    a = 2 - (1 + (w / p0) ** p1) ** p2; b = (1 + (w / p3) ** p4) ** p5 - 1
    pi25 = 1 - (1 + (w / p6) ** p7) ** p8 - p9 * math.exp(-((w - 0.1) ** 2) / 0.005)
    return (a + b * t) * pi25
def dh_dil(w, T):
    H1, H2, H3, H4, H5, H6 = DIL; z = w / (H4 - w); th = (T + 273.15) / TC
    return (H5 + H6 * th) * (1 + (z / H1) ** H2) ** H3
def cp_licl(w, T):  # Conde 2004 cp form; coefficients transcribed for this run (RECHECK against Conde Table)
    A, B, C, Dd, E, F, Gg, Hh = 1.43980, -1.24317, -0.12070, 0.12825, 0.62934, 58.5225, -105.6343, 47.7948
    f1 = A * w + B * w ** 2 + C * w ** 3 if w <= 0.31 else Dd + E * w
    th = (T + 273.15) / 228.0 - 1
    f2 = F * th ** 0.02 + Gg * th ** 0.04 + Hh * th ** 0.06
    return cpw(T) * (1 - f1 * f2)
def wair(pv, P=101.325): return 0.622 * pv / (P - pv)

# ======================= #1 F8 (055) relay transmission =======================
n_bk7 = 1.5168  # Schott N-BK7 nd [PUBLISHED catalog value; page not reloaded this run]
R_unc = ((n_bk7 - 1) / (n_bk7 + 1)) ** 2
AR = 0.995      # [ASSUMED] AR residual 0.5 % per face
tau10 = 0.998   # [ASSUMED] N-BK7 internal transmittance per 10 mm near 546 nm (catalog-typical)
path_mm = 25.0  # [ASSUMED] glass path per prism
COAT = {'protected Al, Edmund Ravg>85% 400-700 nm': 0.85, 'protected Al, Edmund Ravg>90% 400-2000 nm / Thorlabs -F01 >90% 450 nm-2 um': 0.90,
        'enhanced Al, Edmund Ravg>95% 450-650 nm': 0.95, 'protected Ag, Thorlabs -P01 Ravg>97% 450 nm-2 um': 0.97, 'protected Ag, Edmund Ravg>98% 450-800 nm': 0.98}
mir = {c: {str(N): g(led('relay mirror ' + c + str(N), R ** N)) for N in [2, 3, 4, 8, 12]} for c, R in COAT.items}
prism_face_ar = AR ** 2; prism_face_unc = (1 - R_unc) ** 2; absorb = tau10 ** (path_mm / 10)
pr = {}
for name, per_tir in [('right-angle prism, 1 TIR each', 1), ('Porro prism, 2 TIR each', 2)]:
    for faces, ft in [('AR faces', prism_face_ar), ('uncoated faces', prism_face_unc)]:
        for P in [1, 2, 4, 6]:
            pr[f'{name}, {faces}, {P} prisms ({P*per_tir} reflections)'] = g(led('prism', (ft * absorb) ** P))
onfile = [0.582, 0.782, 0.953]
new_T = {'worst (4 front mirrors, protected Al at spec floor 0.85)': 0.85 ** 4,
         'middle (4 front mirrors, protected Ag 0.97)': 0.97 ** 4,
         'best (2 Porro prisms, TIR, AR faces: 4 reflections)': (prism_face_ar * absorb) ** 2}
for k, v in new_T.items: led('relay new ' + k, v)
def Sstar(Lmax, tau_layer, T): return Lmax / (1 - tau_layer * T)
S = {}
for k, T in new_T.items:
    S[k] = {'T': g(T), 'LG 55EW5PG-S 38 % 150 nit': g(Sstar(150, 0.38, T)), 'LG 55EW5PG-S 38 % 400 nit': g(Sstar(400, 0.38, T)),
            'AUO transparent microLED 60 % 800 nit': g(Sstar(800, 0.60, T))}
OUT['C01_relay_055'] = dict(N_BK7_uncoated_face_R=g(R_unc), per_prism_AR_transmission=g(prism_face_ar * absorb), per_prism_uncoated_transmission=g(prism_face_unc * absorb),
    mirrors=mir, prisms=pr, onfile=onfile, new_triple={k: g(v) for k, v in new_T.items}, Sstar_nit=S,
    ratio_new_to_onfile=[g(a / b) for a, b in zip(new_T.values, onfile)])

# ======================= #2 384 (042) / PN-9C (039) contactor + regenerator =======================
D_va = 0.26e-4; nu_a = 15.89e-6; rho_a = 1.1614; Sh = 7.541  # Incropera A.8 / A.4 [PUBLISHED]; Shah & London both walls [PUBLISHED]
ctr = {}
for lab, gap, Lc, V, wet in [('worst', 0.008, 0.3, 3.0, 0.6), ('middle', 0.005, 0.5, 2.0, 0.8), ('best', 0.003, 1.0, 1.5, 1.0)]:
    Dh = 2 * gap; Re = V * Dh / nu_a; hm = Sh * D_va / Dh; NTU = hm * 2 * Lc * wet / (V * gap); eps = 1 - math.exp(-NTU)
    dp = 96 / Re * (Lc / Dh) * 0.5 * rho_a * V ** 2
    ctr[lab] = dict(gap_m=gap, length_m=Lc, air_m_s=V, wetted_share=wet, Re=g(Re), hm_m_s=g(hm), NTU=g(NTU), effectiveness=g(led('contactor eps ' + lab, eps)), pressure_drop_Pa=g(dp))
# extra grid to show where 0.5 / 0.7 / 0.85 sit
grid = {}
for gap in [0.003, 0.005, 0.008]:
    for Lc in [0.2, 0.3, 0.5, 1.0]:
        V = 2.0; Dh = 2 * gap; NTU = Sh * D_va / Dh * 2 * Lc / (V * gap); grid[f'gap {gap*1000:g} mm, L {Lc} m, 2 m/s, full wetting'] = g(1 - math.exp(-NTU))
Treg, Tamb, RHamb = 80.0, 30.0, 50.0
reg = {}
for lab, Xw, Xs, eHX, eA, f in [('worst', 0.35, 0.40, 0.5, 0.9, 0.80), ('middle', 0.33, 0.40, 0.7, 0.8, 0.85), ('best', 0.30, 0.40, 0.85, 0.7, 0.90)]:
    msol = Xs / (Xs - Xw)
    cpm = cp_licl((Xw + Xs) / 2, (Treg + Tamb) / 2)
    Qsens = msol * cpm * (Treg - Tamb) * (1 - eHX)
    lat = hfg(Treg); dil = dh_dil(Xs, Treg); Qlat = lat + dil
    win = wair(RHamb / 100 * psat(Tamb)); pv_out = f * aw(Xw, Treg) * psat(Treg); wout = wair(pv_out)
    Tao = Tamb + eA * (Treg - Tamb); mair = 1 / (wout - win); Qair = mair * (1.006 + 1.86 * win) * (Tao - Tamb)
    eta_scav = lat / (Qsens + Qlat + Qair); eta_cond = lat / (Qsens + Qlat)
    reg[lab] = dict(weak=Xw, strong=Xs, sol_kg_per_kg_water=g(msol), cp_sol_kJ_kgK=g(cpm), HX_eff=eHX, sensible_kJ=g(Qsens), latent_kJ=g(lat), dilution_kJ=g(dil),
        air_kg_per_kg_water=g(mair), air_out_C=g(Tao), air_sensible_kJ=g(Qair), eta_scavenging_air=g(led('eta scav ' + lab, eta_scav)), eta_condenser_type=g(led('eta cond ' + lab, eta_cond)))
warm = [18.6, 24.24, 27.08]
labs = ['worst', 'middle', 'best']
water_old = [g(q * e * 3600 / hfg(80)) for q, e in zip(warm, [0.5, 0.7, 0.85])]
water_scav = [g(q * reg[l]['eta_scavenging_air'] * 3600 / hfg(80)) for q, l in zip(warm, labs)]
water_cond = [g(q * reg[l]['eta_condenser_type'] * 3600 / hfg(80)) for q, l in zip(warm, labs)]
OUT['C02_contactor_regen_042_039'] = dict(contactor=ctr, contactor_grid_2ms=grid, regenerator_80C_ambient_30C_50pct=reg,
    water_kg_h_old=water_old, water_kg_h_scavenging=water_scav, water_kg_h_condenser=water_cond, cp_check_note='Conde cp coefficients transcribed this run; recheck')

# ======================= #3 V (051) fusion heat =======================
def store(Lf, Tm, Tc):  # kJ/kg: fusion + liquid sensible from melt to charge temperature, Wang 2021 cp (T in K) [ASSUMED transfer]
    a, b = 1.30138, 0.0005; T1, T2 = Tm + 273.15, Tc + 273.15
    return Lf + a * (T2 - T1) - b / 2 * (T2 ** 2 - T1 ** 2)
st = {}
for basis, Lf, Tm in [('Wei 2020 DSC neighbour 199.3 J/g, melt 388.5 C (Villada)', 199.3, 388.5), ('Wei 2020 DSC neighbour 199.3 J/g, own melt 383.5 C', 199.3, 383.5),
                      ('Wang 2021 248.32 J/g, melt 401.4 C (on file basis)', 248.32, 401.4), ('Wang 2021 low 1-sigma 240.95 J/g', 240.95, 401.4), ('Wang 2021 high 1-sigma 255.69 J/g', 255.69, 401.4)]:
    row = {}
    for Tc in [450, 500, 537.78]:
        E = store(Lf, Tm, Tc); rho = 1958.8438 - 0.56355 * Tc
        row[str(Tc)] = dict(kJ_per_kg=g(E), kg_per_kWh=g(3600 / E), m3_per_kWh=g(3600 / E / rho))
    st[basis] = row
OUT['C03_fusion_heat_051'] = dict(stores=st, composition_gap_molpct=dict(NaCl=g(33.70 - 32.5), KCl=g(18.5 - 17.80), MgCl2=g(49.0 - 48.50)),
    spread_published_fusion_pct=g((248.32 / 199.3 - 1) * 100), exhaust_low_vs_Wei_melt_K=g(382.22 - 383.5), exhaust_low_vs_Villada_onset_K=g(382.22 - 388.20))

# ======================= #4 383 (041) A123 pulse temperature rise =======================
Cc, Cs, Rc, Ru = 67.0, 4.5, 1.83, 3.03   # Lin et al. 2013 IEEE TCST, A123 26650 [PUBLISHED]
def Re_T(TC_): return 0.091e-3 * math.exp(1543.0 / (TC_ + 273.15))  # Lin 2013 Arrhenius fit [PUBLISHED]
Rcases = {'worst (Lin fit at 0 C)': Re_T(0.0), 'middle (Lin fit at 25 C)': Re_T(25.0), 'best (datasheet 1 kHz AC 6 mOhm)': 0.006}
def run_pulse(R, I, ton, period, total, scale=1.0, Tf=25.0, dt=0.01):
    Tc_ = Ts = Tf; t = 0.0; peak = Tf; acc = 0.0; n = 0
    while t < total:
        on = (t % period) < ton; q = (I ** 2 * R * scale) if on else 0.0
        dTc = (q + (Ts - Tc_) / Rc) / Cc; dTs = ((Tf - Ts) / Ru - (Ts - Tc_) / Rc) / Cs
        Tc_ += dTc * dt; Ts += dTs * dt; t += dt; peak = max(peak, Tc_); acc += Tc_; n += 1
    return peak - Tf, acc / n - Tf
bt = {}
for rl, R in Rcases.items:
    row = {'R_mOhm': g(R * 1000)}
    row['single 120 A 10 s core rise K'] = g(run_pulse(R, 120, 10, 1e9, 10)[0])
    row['single 50 A 10 s core rise K'] = g(run_pulse(R, 50, 10, 1e9, 10)[0])
    pk, mn = run_pulse(R, 120, 10, 60, 3600, dt=0.05)
    row['120 A 10 s every 60 s, 1 h: peak / mean core rise K, battery alone'] = [g(pk), g(mn)]
    for sl, sc in [('pair worst share 0.144654', 0.144654), ('pair best share 0.025447', 0.025447)]:
        pk2, mn2 = run_pulse(R, 120, 10, 60, 3600, scale=sc, dt=0.05)
        row[f'120 A 10 s every 60 s, 1 h: peak / mean core rise K, {sl}'] = [g(pk2), g(mn2)]
        row[f'fade factor vs 25 C from mean rise, {sl}'] = g(1.514342 ** (mn2 / 10))
    row['fade factor vs 25 C from mean rise, battery alone'] = g(1.514342 ** (mn / 10))
    row['reversible heat share at 120 A if |dU/dT| = 0.1 mV/K [ASSUMED bound]'] = g(120 * 298.15 * 1e-4 / (120 ** 2 * R))
    bt[rl] = row
OUT['C04_A123_pulse_041'] = dict(params=dict(Cc_J_K=Cc, Cs_J_K=Cs, Rc_K_W=Rc, Ru_K_W=Ru, cell_g=76, Ah=2.5, V=3.3, Wh_per_kg=g(2.5 * 3.3 / 0.076)), results=bt)

# ======================= #5 045 yields =======================
CH4_LHV = 802.3; CH4_HHV = 890.7; VM = 22.41396954  # kJ/mol [PUBLISHED, LHV standard table value], L/mol
lhv_m3 = CH4_LHV / VM; hhv_m3 = CH4_HHV / VM
old = []
for vs, bmp, eta in [(0.15, 0.20, 0.30), (0.20, 0.35, 0.36), (0.25, 0.50, 0.40)]:
    old.append(g(1000 * vs * bmp * hhv_m3 * eta / 3.6))
new = []
for ts, vsts, bmp, prac, eta in [(0.20, 0.90, 0.435, 0.80, 0.38), (0.25, 0.90, 0.534, 0.85, 0.40), (0.30, 0.90, 0.628, 0.90, 0.434)]:
    m3 = 1000 * ts * vsts * bmp * prac; e = m3 * lhv_m3 * eta / 3.6
    led('engine eta 045', eta); new.append(dict(TS=ts, VS_per_TS=vsts, BMP_m3_kgVS=bmp, full_scale_share=prac, eta_e_LHV=eta, CH4_Nm3_per_t=g(m3), kWh_e_per_t=g(e)))
OUT['C05_yields_045'] = dict(CH4_LHV_MJ_Nm3=g(lhv_m3 / 1000 * 1000), CH4_HHV_MJ_Nm3=g(hhv_m3), old_kWh_e_per_t_HHV_basis=old, new=new)

# ======================= #6 047 round-trip =======================
e10 = 1000 * G0 * 10 / 3.6e6
rte = {'worst 0.70 [ASSUMED, kept]': 0.70, 'middle 0.80 [PUBLISHED DOE 2023 typical new PSH]': 0.80, 'best 0.83 [PUBLISHED ~83 % EVx Rudong test, Energy Vault Q3 2024]': 0.83}
OUT['C06_rte_047'] = dict(ideal_kWh_per_t_10m=g(e10), one_way=dict((k, g(math.sqrt(led('rte', v)))) for k, v in rte.items),
    kWh_per_t_10m=dict((k, g(e10 * math.sqrt(v))) for k, v in rte.items), old=[0.022791, 0.024365, 0.025115])

# ======================= #7 V (051) magnetic supports =======================
def kfac(w, Lp, N=200):
    s = sum(math.tanh(n * math.pi * Lp / (2 * w)) / n ** 5 for n in range(1, 2 * N, 2))
    return 1 - 192 / math.pi ** 5 * (w / Lp) * s
sig_al = 1 / 2.65e-8; mu0 = 4e-7 * math.pi; om = 2 * math.pi / 10
skin = math.sqrt(2 / (om * mu0 * sig_al))
kf = {f'{w*1000:g} mm strip in 1 m pole': g(kfac(w, 1.0)) for w in [0.005, 0.02, 0.05, 0.1, 0.25, 1.0]}
tilt_corr = {'50 mm, 0.5 / 0.3 / 0.1 T deg': [g(0.120888 * kfac(0.05, 1)), g(0.0435197 * kfac(0.05, 1)), g(0.00483552 * kfac(0.05, 1))],
             '20 mm, 0.5 / 0.3 / 0.1 T deg': [g(0.0193421 * kfac(0.02, 1)), g(0.00696315 * kfac(0.02, 1)), g(0.000773683 * kfac(0.02, 1))]}
lev = 1.7 * 10  # kW, Transrapid 1.7 kW/t [PUBLISHED, Wikipedia citing operator data] x 10 t
v_amp = math.radians(10) * om * 1.0; v_mean = 2 / math.pi * v_amp
roll = {f'Crr {c}': g(c * 10000 * G0 * v_mean) for c in [0.001, 0.002]}
OUT['C07_magnetic_051'] = dict(skin_depth_m_at_10s=g(skin), rect_factor=kf, tilt_with_rect_factor=tilt_corr, EMS_levitation_kW_10t=g(lev),
    rolling_loss_W=roll, ratio_EMS_to_rolling=[g(lev * 1000 / v) for v in roll.values])

# ======================= #8 V (051) wave barrier phase (Ursell 1947 exact, deep water) =======================
def ursell(Ka):
    C = 1 / (math.pi * i1(Ka) + 1j * k1(Ka)); R = math.pi * i1(Ka) * C; T = R - 1; return R, T
def chain(R, T, ks, N):
    M1 = np.array([[(T * T - R * R) / T, R / T], [-R / T, 1 / T]], dtype=complex)
    P = np.array([[np.exp(1j * ks), 0], [0, np.exp(-1j * ks)]], dtype=complex)
    M = M1.copy
    for _ in range(N - 1): M = M1 @ P @ M
    t = 1 / M[1, 1]; r = -M[1, 0] / M[1, 1]; return abs(t) ** 2, abs(r) ** 2
wav = {}
svals = np.arange(0.0005, 1.0, 0.0005)
for dl in [0.1, 0.159, 0.2]:
    Ka = 2 * math.pi * dl; R, T = ursell(Ka)
    led('ursell energy sum', abs(R) ** 2 + abs(T) ** 2)
    row = dict(Ka=g(Ka), one_row_blocked_Ursell=g(abs(R) ** 2), one_row_blocked_Wiegel=g(1 - math.exp(-2 * Ka)), R_phase_deg=g(math.degrees(np.angle(R))), T_phase_deg=g(math.degrees(np.angle(T))),
               R_minus_T_phase_deg=g(math.degrees(np.angle(R) - np.angle(T))))
    for N in [2, 3]:
        bl = np.array([1 - chain(R, T, 2 * math.pi * s, N)[0] for s in svals])
        for s_, b_ in zip(svals, bl): led('chain', 1 - b_)
        i = int(np.argmax(bl)); dz = svals[bl <= abs(R) ** 2]
        row[f'{N}_rows'] = dict(best_blocked=g(bl[i]), at_s_over_L=g(svals[i]), mean=g(bl.mean), share_ge_0p95=g((bl >= 0.95).mean), min_blocked=g(bl.min), at_min=g(svals[int(np.argmin(bl))]),
                                share_of_spacings_worse_than_one_row=g((bl < abs(R) ** 2).mean))
    wav[str(dl)] = row
def pm_band(Tp, draft, sp, N):
    wp = 2 * math.pi / Tp; ws = np.linspace(0.5 * wp, 4 * wp, 1500)
    Sw = ws ** -5 * np.exp(-1.25 * (wp / ws) ** 4)
    tr = []
    for w in ws:
        k = w * w / G0; R, T = ursell(k * draft)
        tr.append(chain(R, T, k * sp, N)[0] if N > 1 else abs(T) ** 2)
    tr = np.array(tr); return 1 - float((tr * Sw).sum / Sw.sum)
band = {}
for Tp in [6, 8, 10, 12]:
    Lp = G0 * Tp ** 2 / (2 * math.pi); one = pm_band(Tp, 10.0, 0, 1)
    sps = np.linspace(0.02, 0.6, 117) * Lp
    two = [pm_band(Tp, 10.0, s, 2) for s in sps]
    i, j = int(np.argmax(two)), int(np.argmin(two))
    band[f'{Tp} s'] = dict(peak_wavelength_m=g(Lp), one_row=g(one), two_best=g(two[i]), two_best_spacing_m=g(sps[i]), two_best_s_over_Lp=g(sps[i] / Lp), two_worst=g(two[j]), two_worst_spacing_m=g(sps[j]))
OUT['C08_wave_phase_051'] = dict(monochromatic=wav, PM_10m_draft=band, note='thin rigid barrier, deep water, wide-spacing (no evanescent coupling)')


# ======================= #9 V (051) hull resistance envelope (needs the lines) =======================
nu_sw = 1.18831e-6  # ITTC 15 C seawater kinematic viscosity [PUBLISHED, ITTC 7.5-02-01-03, not refetched]
hull = {}
for Lh in [10.0, 20.0, 40.0]:
    for kn in [5.0, 10.0]:
        V = kn * 0.514444; Rn = V * Lh / nu_sw; Cf = 0.075 / (math.log10(Rn) - 2) ** 2
        hull[f'L {Lh:g} m, {kn:g} kn'] = dict(Rn=g(Rn), Cf_ITTC57=g(Cf), viscous_coeff_strong_taper=g(1.19515 * Cf), viscous_coeff_blunt=g(1.34662 * Cf), blunt_over_taper=g(1.34662 / 1.19515))
OUT['C09_hull_051'] = dict(envelope=hull, needs='the hull lines (sections, waterplane, displacement) for Holtrop wave part, Ikeda hull-pressure part and strip-theory seakeeping')

# ======================= #10 V (051) ring frames: class-style checks on FU4 sizes =======================
E = 200e9; nu = 0.3; p = 2012365.76793; pd = 2 * p
def frame_checks(R, t, Ls, h, tw, sy, Lcs):
    out = {}
    sig_web = 0.43 * math.pi ** 2 * E / (12 * (1 - nu ** 2)) * (tw / h) ** 2
    out['flat_bar_web_buckling_MPa'] = g(sig_web / 1e6); out['web_buckling_over_yield'] = g(sig_web / sy)
    Le = min(Ls, 1.56 * math.sqrt(R * t))
    As, Af = Le * t, h * tw
    ys, yf = 0.0, t / 2 + h / 2
    yc = (As * ys + Af * yf) / (As + Af)
    Ie = Le * t ** 3 / 12 + As * (ys - yc) ** 2 + tw * h ** 3 / 12 + Af * (yf - yc) ** 2
    cmax = t / 2 + h - yc
    out['effective_shell_width_m'] = g(Le); out['Ie_m4'] = g(Ie)
    sm = p * R * Ls / (Ls * t + Af); out['smeared_hoop_MPa_at_p'] = g(sm / 1e6); out['FU4_shell_only_hoop_MPa_at_p'] = g(p * R / t / 1e6)
    gi = {}
    for Lc in Lcs:
        lam = math.pi * R / Lc; best = None
        for n in range(2, 12):
            pn = E * t / R * lam ** 4 / ((n * n + lam * lam / 2 - 1) * (n * n + lam * lam) ** 2) + (n * n - 1) * E * Ie / (R ** 3 * Ls)
            if best is None or pn < best[1]: best = (n, pn)
        n, pn = best; delta = 0.005 * R
        sb = E * cmax * delta * (n * n - 1) * pd / (R ** 2 * (pn - pd)) if pn > pd else float('inf')
        sf_mean = pd * R * Ls / (Ls * t + Af)
        gi[f'compartment {Lc:g} m'] = dict(n=n, p_n_MPa=g(pn / 1e6), p_n_over_design_SF2_pressure=g(pn / pd), oor_bending_MPa_at_SF2=g(sb / 1e6),
                                         frame_total_MPa_at_SF2=g((sb + sf_mean) / 1e6), total_over_yield=g((sb + sf_mean) / sy))
    out['general_instability'] = gi
    return out
OUT['C10_ring_frames_051'] = {'80 ksi class, 5 m (FU4 best)': frame_checks(2.5, 0.0185, 0.5, 0.280, 0.035, 551.58e6, [10, 15, 20]),
                              'A36, 5 m (FU4)': frame_checks(2.5, 0.0405, 0.25, 0.285, 0.035625, 250e6, [10, 15, 20]),
                              'note': 'OOR 0.5 % of R [ASSUMED tolerance]; compartment length [ASSUMED]; Bryant general instability and Kendrick-type OOR bending [PUBLISHED forms]'}

# ======================= #11 044 switch insertion loss + published switch time =======================
IL = 1.3; tpass = 10 ** (-IL / 10)
loops = {'CaF2 + thermo-optic': [0.908084, 0.90919, 0.909695], 'Si3N4 ring + thermo-optic': [0.233328, 0.548114, 0.809386], 'gel + electro-optic (FU7 assumed 100/50/10 ps)': [0.799575, 0.848002, 0.888847]}
sw = {k: dict(one_pass=[g(led('sw', v * tpass)) for v in vals], two_pass=[g(led('sw', v * tpass ** 2)) for v in vals]) for k, vals in loops.items}
tau_gel = 0.8503  # ns, on file
gel_door = {f'{ts:g} ns': g(math.exp(-ts / tau_gel)) for ts in [0.01, 0.1, 1.0, 3.0]}
gel_trap = [0.899362, 0.911938]
OUT['C11_switch_044'] = dict(published_IL_dB=IL, one_pass_transmission=g(tpass), two_pass=g(tpass ** 2), nets=sw, gel_door_kept_vs_switch_time=gel_door,
    gel_net_at_3ns_one_pass=[g(x * math.exp(-3 / tau_gel) * tpass) for x in gel_trap])

# ======================= #12 046 pin reach: line model with spreading + axisymmetric FD check =======================
def line_spacing(rho, r, Rp, dV, Npin, Rpa, a=0.00635, spread=True, half=False):
    rl = rho / (math.pi * r * r); gl = 2 * math.pi * r / Rp; Z0 = math.sqrt(rl / gl); al = math.sqrt(rl * gl)
    Ap = math.pi * a * a; Ra = ((rho / (4 * a) if spread else 0.0) + Rpa / Ap) / Npin
    def mid(s):
        if half:  # on-file model: single anode, exponential decay, half the drive at the pin
            phi0 = dV / 2; return phi0 * math.exp(-al * s / 2), phi0
        else:
            Zin = Z0 / math.tanh(al * s / 2) / 2; I = dV / (Ra + Zin); phi0 = I * Zin
        return phi0 / math.cosh(al * s / 2), phi0
    lo, hi = 1e-5, 20.0
    if mid(lo)[0] < 0.1: return 0.0, mid(lo)[1]
    for _ in range(200):
        m = (lo + hi) / 2
        if mid(m)[0] > 0.1: lo = m
        else: hi = m
    return lo, mid(lo)[1]
cases = [('worst', 200.0, 0.05, 1.0), ('middle', 50.0, 0.10, 5.0), ('best', 20.0, 0.15, 10.0)]
metals = {'zinc 0.25 V': 0.25, 'standard Mg 0.70 V': 0.70, 'high-potential Mg 0.90 V': 0.90}
pin = {}
for mname, dV in metals.items:
    for lab, rho, r, Rp in cases:
        old_s, _ = line_spacing(rho, r, Rp, dV, 4, 0.0, half=True)
        row = dict(old_half_voltage_model_m=g(old_s))
        for Npin in [4, 8]:
            s, phi0 = line_spacing(rho, r, Rp, dV, Npin, 0.05)
            row[f'{Npin} pins per ring, Rpa 0.05 ohm m2 [ASSUMED]'] = dict(spacing_m=g(s), pin_polarization_V=g(phi0), share_of_drive_at_pin=g(phi0 / dV))
        pin[f'{mname} | {lab}'] = row
# axisymmetric FD check, middle case, band anode (N pins smeared), standard Mg
def fd_check(rho, Rw, Rp, dV, Npin, Rpa, s, dr=0.00025, dz=0.00025, a=0.00635):
    sig = 1 / rho; nr = int(round(Rw / dr)); nz = int(round(s / 2 / dz))
    wb = Npin * math.pi * a * a / (2 * math.pi * Rw)
    rc = (np.arange(nr) + 0.5) * dr; N = nr * nz
    idx = lambda i, j: i * nz + j
    rows, cols, vals = [], [], []; b = np.zeros(N); diag = np.zeros(N)
    for i in range(nr):
        rf_out = (i + 1) * dr; rf_in = i * dr; Aax = math.pi * (rf_out ** 2 - rf_in ** 2)
        for j in range(nz):
            k_ = idx(i, j)
            if i < nr - 1:
                c = sig * 2 * math.pi * rf_out * dz / dr; rows += [k_, idx(i + 1, j)]; cols += [idx(i + 1, j), k_]; vals += [-c, -c]; diag[k_] += c; diag[idx(i + 1, j)] += c
            if j < nz - 1:
                c = sig * Aax / dz; rows += [k_, idx(i, j + 1)]; cols += [idx(i, j + 1), k_]; vals += [-c, -c]; diag[k_] += c; diag[idx(i, j + 1)] += c
            if i == nr - 1:
                area = 2 * math.pi * Rw * dz; zc = (j + 0.5) * dz
                Rs = (Rpa if zc < wb / 2 else Rp) / area; Rh = (dr / 2) / (sig * area); cb = 1 / (Rs + Rh)
                diag[k_] += cb
                if zc < wb / 2: b[k_] += cb * dV
    A = sparse.coo_matrix((vals + list(diag), (rows + list(range(N)), cols + list(range(N)))), shape=(N, N)).tocsr
    phi = spsolve(A, b)
    # wall polarization (extrapolated to surface via Robin split)
    j_mid = nz - 1; i_w = nr - 1; area = 2 * math.pi * Rw * dz
    def wall(j):
        zc = (j + 0.5) * dz; Rs = (Rpa if zc < wb / 2 else Rp) / area; Rh = (dr / 2) / (sig * area)
        ph = phi[idx(i_w, j)]
        if zc < wb / 2: return ph + (dV - ph) * Rh / (Rs + Rh)
        return ph * Rs / (Rs + Rh)
    Ia = sum((dV - phi[idx(i_w, j)]) / ((Rpa / area) + (dr / 2) / (sig * area)) for j in range(nz) if (j + 0.5) * dz < wb / 2)
    Ic = sum(phi[idx(i_w, j)] / ((Rp / area) + (dr / 2) / (sig * area)) for j in range(nz) if (j + 0.5) * dz >= wb / 2)
    return dict(band_width_mm=g(wb * 1000), mid_span_polarization_V=g(wall(j_mid)), polarization_next_to_band_V=g(wall(int(wb / 2 / dz) + 1)), anode_A_per_half=g(Ia), cathode_A_per_half=g(Ic), current_balance=g(Ic / Ia))
s_line_band, phi_line_band = line_spacing(50.0, 0.10, 5.0, 0.70, 4, 0.05, spread=False)
fd = fd_check(50.0, 0.10, 5.0, 0.70, 4, 0.05, round(s_line_band / 0.0004) * 0.0004, dr=0.0004, dz=0.0004)
led('fd current balance', min(fd['current_balance'], 1.0))
fd_sp = {}
for mname, dV in metals.items:
    lo, hi = 0.004, 0.6
    for _ in range(12):
        m = round((lo + hi) / 2 / 0.0008) * 0.0008
        rr = fd_check(50.0, 0.10, 5.0, dV, 4, 0.05, m, dr=0.0004, dz=0.0004)
        if rr['mid_span_polarization_V'] > 0.1: lo = m
        else: hi = m
        if hi - lo <= 0.0016: break
    rr = fd_check(50.0, 0.10, 5.0, dV, 4, 0.05, lo, dr=0.0004, dz=0.0004)
    led('fd current balance', min(rr['current_balance'], 1.0))
    fd_sp[mname] = dict(spacing_m=g(lo), mid_V=rr['mid_span_polarization_V'], next_to_band_V=rr['polarization_next_to_band_V'], current_balance=rr['current_balance'])
OUT['C12_pins_046'] = dict(spacing=pin, fd_check_middle_stdMg_4pins=dict(line_model_band_spacing_m=g(s_line_band), line_model_band_pin_V=g(phi_line_band), fd=fd),
    fd_band_spacing_middle_case_4pins=fd_sp)

# ======================= #13 F8 (055) clear shell stiffness and impact =======================
Epc, nupc, sy_pc = 2.4e9, 0.37, 65.0e6   # Makrolon 2405 [PUBLISHED modulus 2400 MPa, yield 65.0 MPa]; Poisson [ASSUMED]
crafts = [('249 g', 0.249, 0.125), ('2 kg', 2.0, 0.250334), ('10 kg', 10.0, 0.428066), ('25 kg', 25.0, 0.580974)]
q20 = 0.5 * 1.204 * 20 ** 2; q30 = 0.5 * 1.204 * 30 ** 2
sh = {}
for name, m, Rr in crafts:
    for t in [0.0005, 0.001]:
        pcl = 2 * Epc * t ** 2 / (Rr ** 2 * math.sqrt(3 * (1 - nupc ** 2)))
        kR = 4 * Epc * t ** 2 / (math.sqrt(3 * (1 - nupc ** 2)) * Rr)
        row = dict(classical_buckling_Pa=g(pcl), knockdown_0p2_Pa=g(0.2 * pcl), over_q20=g(0.2 * pcl / q20), over_q30=g(0.2 * pcl / q30),
                   point_stiffness_N_per_mm=g(kR / 1000), deflection_mm_at_10N=g(10 / kR * 1000))
        for h in [1.0, 3.0]:
            v = math.sqrt(2 * G0 * h); dlt = v * math.sqrt(m / kR); F = kR * dlt
            row[f'drop {h:g} m linear-model deflection mm / force N / deflection over thickness'] = [g(dlt * 1000), g(F), g(dlt / t)]
        sh[f'{name}, {t*1000:g} mm'] = row
OUT['C13_shell_055'] = dict(results=sh, q20_Pa=g(q20), q30_Pa=g(q30), note='linear Reissner point stiffness; drop deflections far above thickness mean snap-through / large deflection: FE or drop test')

# ======================= #14 CX (049) orb vs pad power =======================
orb = {}
for r in [0.05, 0.3]:
    share = 4e-4 / (4 * math.pi * r * r)
    for eta_pv, lab in [(0.30, 'si-like 0.30 [ASSUMED]'), (0.50, '0.50 [ASSUMED]'), (0.689, 'GaAs 68.9 % laser PPC, Helmers 2021 [PUBLISHED best, monochromatic]')]:
        for wp in [0.5, 0.7]:
            frac = share * eta_pv * wp; led('orb electric fraction', frac)
            orb[f'r {r} m, PV {lab}, source wall-plug {wp} [ASSUMED]'] = dict(face_share=g(share), electric_out_per_electric_in=g(frac), source_W_for_5W_per_unit=g(5 / (share * eta_pv * wp)))
OUT['C14_orb_049'] = orb

# ======================= #15 DC (050) water capture with published WUE =======================
wue = 1.8  # L/kWh site energy, LBNL 2016 (Shehabi et al.) [PUBLISHED]
dc = {}
for share in [0.165, 0.3655]:
    m3h = wue * 100000 / 1000 * share
    dc[f'capture {share}'] = dict(evaporated_m3_per_h=g(wue * 100), captured_m3_per_h=g(m3h), captured_m3_per_year=g(m3h * 8760))
pump = {}
for hh in [10, 20, 30]:
    for eta in [0.5, 0.7]:
        kwh = 1000 * G0 * hh / eta / 3.6e6
        pump[f'head {hh} m, pump eff {eta} [ASSUMED]'] = dict(kWh_per_m3=g(kwh), USD_per_m3_at_0p10_per_kWh=g(kwh * 0.10), USD_per_m3_at_0p20_per_kWh=g(kwh * 0.20))
OUT['C15_water_050'] = dict(at_100MW_site=dc, pole_pumping=pump, needs='local water price, soil and climate data for a named site')

# ======================= #16 F7 (054) added mass G =======================
G_unb = math.pi / 4
slot = {f'b/g {bg:g}': g(bg / 6) for bg in [2, 3, 4.8, 6, 10, 20]}
f_ratio = {}
for Gv in [0.5, 0.67, 0.785398, 0.8, 1.0, 1.66667]:
    for mr in [1.0, 5.0, 20.0]:
        f_ratio[f'G {Gv:g}, rho_f b / (rho t) = {mr:g}'] = g(1 / math.sqrt(1 + Gv * mr))
OUT['C16_added_mass_054'] = dict(G_unbounded_rigid_strip=g(G_unb), G_slot_two_walls_b_over_6g=slot, wet_over_dry_frequency=f_ratio)

# ======================= #18 HY (048) Beris definition =======================
OUT['C18_beris_048'] = dict(Yg_def='Yg = 2 pi R^2 tau_y / F (Kashani et al. 2015 Eq. 2 restating Beris 1985); with F = (4/3) pi R^3 drho g this is 3 tau_y / (2 R drho g)',
    critical=0.143, needed_tau_coeff=g(2 / 3 * 0.143), example_tau_Pa={f'R {R*1000:g} mm, drho {dr:g}': g(2 / 3 * 0.143 * R * dr * G0) for R in [0.001, 0.005, 0.01] for dr in [100, 1000]})

# ======================= #19 C (053) harvester on published spectra =======================
src = [('car engine compartment', 12, 200), ('base of 3-axis machine tool', 10, 70), ('blender casing', 6.4, 121), ('clothes dryer', 3.5, 121), ('car instrument panel', 3, 13),
       ('door frame after closing', 3, 125), ('small microwave oven', 2.5, 121), ('HVAC vents office (high)', 1.5, 60), ('HVAC vents office (low)', 0.2, 60),
       ('window next to busy road', 0.7, 100), ('CD on notebook', 0.6, 75), ('busy office floor', 0.2, 100)]
zm = 0.05; ze = 0.05
hv = {}
for nm, A, f in src:
    w = 2 * math.pi * f
    for m in [0.001, 0.01, 0.1]:
        P = m * ze * A ** 2 / (4 * w * (ze + zm) ** 2); Pin = m * A ** 2 / (4 * w * (ze + zm)); Z = A / (2 * (ze + zm) * w ** 2)
        led('harvester elec/mech', P / Pin)
        hv[f'{nm} ({A} m/s2, {f} Hz), {m*1000:g} g'] = dict(P_uW=g(P * 1e6), rel_amplitude_mm=g(Z * 1000))
OUT['C19_harvester_053'] = hv

# ======================= #20 locks: margin template =======================
cap = {'A36 1x2 mm, root 1 (FU5 worst)': 20833.3, 'A36 1x2 mm, tapered root 2': 83333.3, 'Ti-6Al-4V 1x2 mm, tapered root 2': 293333, 'A36 2x2 mm root 2': 333333}
loads = [1000.0, 5000.0, 20000.0]
OUT['C20_locks_382_383_384'] = {k: {f'line load {l:g} N/m [ASSUMED placeholder]': g(v / l) for l in loads} for k, v in cap.items}

# ======================= World-best benchmark derived numbers =======================
def hs3(rho, nu_s=0.3):
    K1 = 1 / (3 * (1 - 2 * nu_s)); G1 = 1 / (2 * (1 + nu_s))
    K = K1 + (1 - rho) / (-1 / K1 + 3 * rho / (3 * K1 + 4 * G1))
    Gm = G1 + (1 - rho) / (-1 / G1 + 6 * rho * (K1 + 2 * G1) / (5 * G1 * (3 * K1 + 4 * G1)))
    return 9 * K * Gm / (3 * K + Gm)
def hs2(rho, nu_s=0.3):
    K1 = 1 / (2 * (1 - nu_s)); G1 = 1 / (2 * (1 + nu_s))
    K = K1 + (1 - rho) / (-1 / K1 + rho / (K1 + G1))
    Gm = G1 + (1 - rho) / (-1 / G1 + rho * (K1 + 2 * G1) / (2 * G1 * (K1 + G1)))
    return 4 * K * Gm / (K + Gm)
lat = {}
for rho in [0.05, 0.1, 0.2]:
    lat[str(rho)] = dict(triangulated_net_2D=g(rho / 3), HS_2D_bound=g(hs2(rho)), net_over_HS2D=g(rho / 3 / hs2(rho)), octet_axis_rho_9=g(rho / 9), octet_max_rho_5=g(rho / 5),
                         HS_3D_bound=g(hs3(rho)), octet_axis_over_HS3D=g(rho / 9 / hs3(rho)))
salt = dict(andasol_t=28500, andasol_turbine_MW=49.9, andasol_h=7.5, andasol_kWh_e_per_t=g(49.9e3 * 7.5 / 28500),
            andasol_kWh_th_per_t_if_cp1p5_dT100=g(1.5 * 100 / 3.6), design_kWh_th_per_t_Wang=[g(1000 / 12.2206), g(1000 / 9.59604)], design_kWh_th_per_t_Wei=[g(1000 / 13.9511), g(1000 / 10.6316)])
salt['ratio_design_over_andasol_th'] = [g(salt['design_kWh_th_per_t_Wei'][0] / salt['andasol_kWh_th_per_t_if_cp1p5_dT100']), g(salt['design_kWh_th_per_t_Wang'][1] / salt['andasol_kWh_th_per_t_if_cp1p5_dT100'])]
hullb = dict(design_W_over_disp_80ksi_5m=g(4833.36 / (math.pi * 2.5 ** 2 * 1026.021)), design_sphere_W_over_disp=g(3 * 0.0144156 / 2.5 * 7850 / 1026.021),
             LF_sphere_t_over_Ri=g(0.090 / 0.75), LF_depth_pressure_MPa_10935m=g(10935 * 1026.021 * G0 / 1e6))
OUT['WB_derived'] = dict(lattice=lat, salt=salt, hull=hullb,
    relay_vs_displays=dict(relay_T_new=[0.522006, 0.885293, 0.970387], LG_55EW5PG_S_transmission=0.38, AUO_microLED_transmission=0.60),
    vanErp=dict(heat_flux_W_cm2=1700, pump_W_cm2=0.57, ratio=g(1700 / 0.57)),
    supercap=dict(BCAP3000_P270_ESR_mOhm=0.29, Pd_W_kg=5900, Pmax_W_kg=14800, A123_W_kg=2600, A123_Wh_kg=g(2.5 * 3.3 / 0.076), Skeleton_D60_Wh_kg=68, Skeleton_D33_Wh_kg=56))

assert all(v <= 1.0 + 1e-9 for n, v in LEDGER), 'over-unity'
OUT['ledger'] = dict(count=len(LEDGER), max=max(v for n, v in LEDGER), above_1_by_rounding_only=sum(1 for n, v in LEDGER if 1.0 < v <= 1.0 + 1e-9))
json.dump(OUT, open(os.path.join(H, 'PUBLIC_20_AND_WORLDBEST.json'), 'w'), indent=1)
print('done', OUT['ledger'])
