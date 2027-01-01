#!/usr/bin/env python3
# PRIMARY-SOURCES-5-DEC11 delta check. Reads the Dec 11 run read-only; writes only into this folder.
import math, json, os
H = os.path.dirname(os.path.abspath(__file__))
def g(x): return float(f"{x:.6g}")
# ---- NIST water (same read-only table and same linear interpolation as run_20_and_benchmarks.py) ----
NIST = '/workspace/legal/09-new-ideas/released-four-dec10/data/nist-water-sat.txt'
L = open(NIST).read().splitlines(); hdr = L[0].split('\t')
ip = hdr.index('Pressure (kPa)'); ihl = hdr.index('Enthalpy (l, kJ/kg)'); ihv = hdr.index('Enthalpy (v, kJ/kg)'); icp = hdr.index('Cp (l, J/g*K)')
SAT = {float(l.split('\t')[0]): (float(l.split('\t')[ip]), float(l.split('\t')[ihv]) - float(l.split('\t')[ihl]), float(l.split('\t')[icp])) for l in L[1:]}
KS = sorted(SAT)
def _ip(T, i):
    if T <= KS[0]: return SAT[KS[0]][i]
    if T >= KS[-1]: return SAT[KS[-1]][i]
    for a, b in zip(KS, KS[1:]):
        if a <= T <= b: return SAT[a][i] + (T - a) / (b - a) * (SAT[b][i] - SAT[a][i])
psat = lambda T: _ip(T, 0); hfg = lambda T: _ip(T, 1); cpw = lambda T: _ip(T, 2)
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
# Conde Table X (LiCl-H2O), as printed in the M. Conde Engineering 2004 report (verified primary)
A, B, C, Dd, E, F, Gg, Hh = 1.43980, -1.24317, -0.12070, 0.12825, 0.62934, 58.5225, -105.6343, 47.7948
# Conde Figure 21 inset, modified Sato (1989) water cp, kJ/(kg K)
W_LO = [830.54602, -1247.52013, -68.60350, 491.27650, -1.80692, -137.51511]   # theta <= 0 C
W_HI = [88.7891, -120.1958, -16.9264, 52.4654, 0.10826, 0.46988]             # theta > 0 C
def cp_water_conde(T):
    th = (T + 273.15) / 228.0 - 1
    a, b, c, d, e, f = W_LO if T <= 0 else W_HI
    return a + b * th ** 0.02 + c * th ** 0.04 + d * th ** 0.06 + e * th ** 1.8 + f * th ** 8
def f1f2(w, T):
    f1 = A * w + B * w ** 2 + C * w ** 3 if w <= 0.31 else Dd + E * w
    th = (T + 273.15) / 228.0 - 1
    f2 = F * th ** 0.02 + Gg * th ** 0.04 + Hh * th ** 0.06
    return f1 * f2
cp_run = lambda w, T: cpw(T) * (1 - f1f2(w, T))          # as coded Dec 11 (NIST water cp)
cp_conde = lambda w, T: cp_water_conde(T) * (1 - f1f2(w, T))  # full Conde form
def wair(pv, P=101.325): return 0.622 * pv / (P - pv)
Treg, Tamb, RHamb = 80.0, 30.0, 50.0
def regen(cpfun):
    reg = {}
    for lab, Xw, Xs, eHX, eA, f in [('worst', 0.35, 0.40, 0.5, 0.9, 0.80), ('middle', 0.33, 0.40, 0.7, 0.8, 0.85), ('best', 0.30, 0.40, 0.85, 0.7, 0.90)]:
        msol = Xs / (Xs - Xw)
        wm = (Xw + Xs) / 2; Tm = (Treg + Tamb) / 2
        cpm = cpfun(wm, Tm)
        Qsens = msol * cpm * (Treg - Tamb) * (1 - eHX)
        lat = hfg(Treg); dil = dh_dil(Xs, Treg); Qlat = lat + dil
        win = wair(RHamb / 100 * psat(Tamb)); pv_out = f * aw(Xw, Treg) * psat(Treg); wout = wair(pv_out)
        Tao = Tamb + eA * (Treg - Tamb); mair = 1 / (wout - win); Qair = mair * (1.006 + 1.86 * win) * (Tao - Tamb)
        reg[lab] = dict(w_mean=wm, T_mean_C=Tm, cp_sol_kJ_kgK=cpm, sensible_kJ=Qsens, latent_kJ=lat, dilution_kJ=dil,
                        eta_scavenging_air=lat / (Qsens + Qlat + Qair), eta_condenser_type=lat / (Qsens + Qlat))
    return reg
R0 = regen(cp_run); R1 = regen(cp_conde)
warm = [18.6, 24.24, 27.08]; labs = ['worst', 'middle', 'best']
out = {'conde_coefficients_table_X_LiCl': dict(A=A, B=B, C=C, D=Dd, E=E, F=F, G=Gg, H=Hh),
       'run_coefficients': dict(A=1.43980, B=-1.24317, C=-0.12070, D=0.12825, E=0.62934, F=58.5225, G=-105.6343, H=47.7948)}
out['coefficient_deltas'] = {k: out['conde_coefficients_table_X_LiCl'][k] - out['run_coefficients'][k] for k in 'ABCDEFGH'}
out['branch_continuity_at_0.31'] = dict(cubic=A*0.31 + B*0.31**2 + C*0.31**3, linear=Dd + E*0.31)
out['water_cp'] = {str(T): dict(NIST=cpw(T), Conde_Sato=cp_water_conde(T), conde_minus_nist=cp_water_conde(T) - cpw(T), rel=(cp_water_conde(T) - cpw(T)) / cpw(T)) for T in [30.0, 55.0, 80.0]}
cases = {}
for lab in labs:
    a, b = R0[lab], R1[lab]
    cases[lab] = dict(w_mean=a['w_mean'], T_mean_C=a['T_mean_C'],
        cp_run_NIST=a['cp_sol_kJ_kgK'], cp_full_Conde=b['cp_sol_kJ_kgK'], cp_delta=b['cp_sol_kJ_kgK'] - a['cp_sol_kJ_kgK'],
        sensible_run=a['sensible_kJ'], sensible_Conde=b['sensible_kJ'],
        eta_scav_run=a['eta_scavenging_air'], eta_scav_Conde=b['eta_scavenging_air'], eta_scav_delta=b['eta_scavenging_air'] - a['eta_scavenging_air'],
        eta_cond_run=a['eta_condenser_type'], eta_cond_Conde=b['eta_condenser_type'], eta_cond_delta=b['eta_condenser_type'] - a['eta_condenser_type'])
out['regen_cases'] = cases
out['water_kg_h'] = dict(warm_kW=warm,
    scav_run=[q * R0[l]['eta_scavenging_air'] * 3600 / hfg(80) for q, l in zip(warm, labs)],
    scav_Conde=[q * R1[l]['eta_scavenging_air'] * 3600 / hfg(80) for q, l in zip(warm, labs)],
    cond_run=[q * R0[l]['eta_condenser_type'] * 3600 / hfg(80) for q, l in zip(warm, labs)],
    cond_Conde=[q * R1[l]['eta_condenser_type'] * 3600 / hfg(80) for q, l in zip(warm, labs)])
# ---- 055 N-BK7 ----
def fres(n): return ((n - 1) / (n + 1)) ** 2
bk = {}
for n, lab in [(1.5168, 'run nd 1.5168'), (1.51680, 'SCHOTT nd 1.51680'), (1.51872, 'SCHOTT ne 546.1 nm 1.51872')]:
    R = fres(n); unc = (1 - R) ** 2; absorb = 0.998 ** 2.5
    bk[lab] = dict(n=n, face_R=R, uncoated_prism_transmission=unc * absorb, AR_prism_transmission=0.995 ** 2 * absorb,
                   uncoated_4_prisms=(unc * absorb) ** 4, AR_2_porro_prisms=(0.995 ** 2 * absorb) ** 2)
bk['published_tau'] = dict(tau_10mm_546nm=0.998, tau_25mm_546nm=0.996, tau_25mm_from_10mm=0.998 ** 2.5)
out['bk7'] = bk
# ---- 045 Jenbacher ----
def hub(eta):
    rows = []
    for ts, vsts, bmp, prac in [(0.20, 0.90, 0.435, 0.80), (0.25, 0.90, 0.534, 0.85), (0.30, 0.90, 0.628, 0.90)]:
        nm3 = ts * 1000 * vsts * bmp * prac
        rows.append(nm3 * 35.7946 * eta / 3.6)
    return rows
jen = {}
for lab, eta in [('run best 0.434', 0.434), ('2020 EN J620 biogas 250 mg 50 Hz 0.432', 0.432),
                 ('2023 US J620 biogas 0.5 g/bhp.hr 60 Hz 0.436', 0.436), ('2025 EN J620 biogas 250 mg 60 Hz 0.435', 0.435),
                 ('2025 EN J620 biogas 250 mg 50 Hz 0.438', 0.438), ('2025 EN J620 biogas 500 mg 60 Hz 0.445', 0.445),
                 ('2025 EN J620 biogas 500 mg 50 Hz 0.448', 0.448)]:
    jen[lab] = dict(eta=eta, kWh_e_per_t=hub(eta), best_case_ratio_to_run=eta / 0.434)
out['jenbacher_045'] = jen
# ---- 048 Beris ----
out['beris'] = dict(critical=0.143, needed_tau_coeff=2 / 3 * 0.143,
                    examples={f'R {R*1000:g} mm, drho {dr:g}': 2 / 3 * 0.143 * R * dr * 9.80665 for R in [0.001, 0.005, 0.01] for dr in [100, 1000]})
json.dump(out, open(os.path.join(H, 'DELTA_CHECK.json'), 'w'), indent=1)
print(json.dumps(out, indent=1))
