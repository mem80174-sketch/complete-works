#!/usr/bin/env python3
# LEFTOVERS-DEEP-SIMS-DEC10: deeper single-part sims and datasheet swaps for the R2 leftovers.
# . No claim text. Labels: PUBLISHED (cited, unrounded), DERIVED (arithmetic on
# published relations), MODELED (model output), ASSUMED (input swept worst / middle / best).
# Today-equipment versions only: off-the-shelf parts are swapped in for rough guesses; the inventions and Version B are untouched.
import json, math, os
H = os.path.dirname(os.path.abspath(__file__))
REL = '/workspace/legal/09-new-ideas/released-four-dec10'
R4 = json.load(open(REL + '/RUNS-RESULTS.json'))
REGEN_BEFORE = json.load(open(REL + '/RUNS-384-REGEN.json'))
OUT = {}
# ---------------- NIST water saturation table (already on file, PUBLISHED) ----------------
L = open(REL + '/data/nist-water-sat.txt').read.splitlines; hdr = L[0].split('\t')
ip = hdr.index('Pressure (kPa)'); ihl = hdr.index('Enthalpy (l, kJ/kg)'); ihv = hdr.index('Enthalpy (v, kJ/kg)')
SAT = {float(l.split('\t')[0]): (float(l.split('\t')[ip]), float(l.split('\t')[ihv]) - float(l.split('\t')[ihl])) for l in L[1:]}
KS = sorted(SAT)
def _interp(T, i):
    if T <= KS[0]: return SAT[KS[0]][i]
    if T >= KS[-1]: return SAT[KS[-1]][i]
    for a, b in zip(KS, KS[1:]):
        if a <= T <= b: return SAT[a][i] + (T - a) / (b - a) * (SAT[b][i] - SAT[a][i])
psat = lambda T: _interp(T, 0); hfg = lambda T: _interp(T, 1)
# ---------------- Conde 2004 (IJTS 43:367-382), Table 3 and Table 11, PUBLISHED parameters ----------------
TC = 647.096  # K, IAPWS-95 critical temperature (PUBLISHED); Conde theta = T / Tc
CONDE_VLE = {'LiCl': [0.28, 4.30, 0.60, 0.21, 5.10, 0.49, 0.362, -4.75, -0.40, 0.03],
             'CaCl2': [0.31, 3.698, 0.60, 0.231, 4.584, 0.49, 0.478, -5.20, -0.40, 0.018]}
CONDE_DIL = {'LiCl': [0.845, -1.965, -2.265, 0.6, 169.105, 457.850], 'CaCl2': [0.855, -1.965, -2.265, 0.8, -955.690, 3011.974]}
def aw(salt, w, Tc_):
    p0, p1, p2, p3, p4, p5, p6, p7, p8, p9 = CONDE_VLE[salt]
    t = (Tc_ + 273.15) / TC
    a = 2 - (1 + (w / p0) ** p1) ** p2
    b = (1 + (w / p3) ** p4) ** p5 - 1
    pi25 = 1 - (1 + (w / p6) ** p7) ** p8 - p9 * math.exp(-((w - 0.1) ** 2) / 0.005)
    return (a + b * t) * pi25
def dh_dil(salt, w, Tc_):  # kJ per kg water, differential enthalpy of dilution
    H1, H2, H3, H4, H5, H6 = CONDE_DIL[salt]
    z = w / (H4 - w); th = (Tc_ + 273.15) / TC
    return (H5 + H6 * th) * (1 + (z / H1) ** H2) ** H3
CLIM = [(25, 50), (30, 50), (35, 40), (40, 30), (30, 80)]
W = {'worst (strongest, 0.40)': 0.40, 'middle (0.35)': 0.35, 'best (weakest, 0.30)': 0.30}
def regen_T(salt, w, Ta, RHa):
    pa = RHa / 100 * psat(Ta); T = 20.0
    while T <= 90.0 and aw(salt, w, T) * psat(T) <= pa: T += 0.01
    return round(T, 2) if T <= 90.0 else '>90'
# check against Greenspan saturated LiCl at 25 C: 11.30 +/- 0.27 % (PUBLISHED); Conde at w=0.45 shown for reference
OUT['B1_check_conde_vs_greenspan'] = dict(conde_LiCl_aw_w045_25C=round(aw('LiCl', 0.45, 25), 6), greenspan_sat_LiCl_25C='11.30 +/- 0.27 %RH')
reg = {}
for salt in ['LiCl', 'CaCl2']:
    for case, w in W.items:
        for Ta, RHa in CLIM:
            reg[f'{salt} {case} | ambient {Ta} C {RHa} %'] = regen_T(salt, w, Ta, RHa)
OUT['B1_working_solution_regen_start_C (MODELED from PUBLISHED Conde 2004 + NIST)'] = reg
OUT['B1_saturated_before (R2 table 6.4 run, LiCl)'] = {k: v for k, v in REGEN_BEFORE.items if 'lithium chloride' in k}
# dehumidification floor (equilibrium RH) of working solutions
floor = {}
for salt in ['LiCl', 'CaCl2']:
    for case, w in W.items:
        floor[f'{salt} {case}'] = {str(T): round(100 * aw(salt, w, T), 4) for T in [25, 30, 35, 40, 45]}
OUT['B1_equilibrium_RH_pct_of_working_solutions (MODELED)'] = floor
# ---- #384 C1 rerun with CaCl2 (Conde) on the same grid and same ASSUMED effectiveness as R2 ----
def stull(T, RH): return T*math.atan(0.151977*(RH+8.313659)**0.5)+math.atan(T+RH)-math.atan(RH-1.676331)+0.00391838*RH**1.5*math.atan(0.023101*RH)-4.686035
eps = {'worst': 0.5, 'mid': 0.7, 'best': 0.9}
c1 = {}
for case, e in eps.items:
    gains = []
    for T in [25, 30, 35, 40, 45]:
        for RH in [10, 20, 30, 40, 50, 60, 70, 80]:
            req = 100 * aw('CaCl2', 0.40, T)
            if RH <= req: gains.append(0.0); continue
            RHo = max(5.0, RH - e * (RH - req)); gains.append(stull(T, RH) - stull(T, RHo))
    c1[f'calcium chloride 0.40 | {case}'] = dict(mean_extra_wetbulb_drop_C=round(sum(gains)/len(gains), 4), max_C=round(max(gains), 4))
OUT['B1_384_C1_CaCl2 (MODELED; effectiveness still ASSUMED as in R2)'] = c1
OUT['B1_384_C1_before_R2'] = {k: v for k, v in R4['#384']['C1_isothermal_drying_then_evaporative'].items if 'chloride' in k}
# ---- heat of dilution and the PN-9C warm loop -> #384 regeneration combo (X1) ----
dil = {}
for salt in ['LiCl', 'CaCl2']:
    for case, w in W.items:
        d = dh_dil(salt, w, 80.0)
        dil[f'{salt} {case}'] = dict(dh_dilution_kJ_per_kg_80C=round(d, 4), hfg_80C=round(hfg(80.0), 3), regen_heat_over_latent=round((hfg(80.0) + d) / hfg(80.0), 6))
OUT['B2_heat_of_dilution_80C (MODELED from PUBLISHED Conde 2004 Table 11)'] = dil
x1b = R4['combos']['X1 PN-9C x #384']; etaR = {'worst': 0.5, 'mid': 0.7, 'best': 0.85}
caseW = {'worst': 0.40, 'mid': 0.35, 'best': 0.30}
x1a = {}
for c in ['worst', 'mid', 'best']:
    q = x1b[c]['warm_heat_kW']; d = dh_dil('LiCl', caseW[c], 80.0)
    w_out = q * etaR[c] / (hfg(80.0) + d) * 3600; cool = w_out * hfg(25.0) / 3600
    x1a[c] = dict(warm_heat_kW=q, LiCl_w=caseW[c], water_out_kg_per_h=round(w_out, 4), latent_cooling_kW=round(cool, 4), before_water_out=x1b[c]['water_out_kg_per_h'], change_pct=round((w_out / x1b[c]['water_out_kg_per_h'] - 1) * 100, 4))
    assert cool < q, 'recapture ledger: cooling must stay below heat in'
OUT['B2_X1_PN9C_x_384_with_dilution (MODELED; regenerator efficiency still ASSUMED 0.5/0.7/0.85)'] = x1a
# ---- battery waste heat (35-45 C) for regeneration: the R2 near-miss L7/U7 ----
WMAX = {'LiCl': 0.45, 'CaCl2': 0.40}  # kept below the 25 C solubility limits (ASSUMED caps)
def max_w_regen(salt, Tb, Ta, RHa):
    pa = RHa / 100 * psat(Ta); best = None; w = 0.05
    while w <= WMAX[salt] + 1e-9:
        if aw(salt, w, Tb) * psat(Tb) > pa: best = w
        w = round(w + 0.0025, 4)
    return best
bh = {}
for salt in ['LiCl', 'CaCl2']:
    for Tb in [35.0, 40.0, 45.0]:
        for Ta, RHa in CLIM:
            wm = max_w_regen(salt, Tb, Ta, RHa)
            fl = round(100 * aw(salt, wm, float(Ta)), 4) if wm else None
            bh[f'{salt} | battery heat {Tb} C | ambient {Ta} C {RHa} %'] = dict(max_w_regenerable=wm, floor_RH_pct_at_ambient_T=fl, drier_than_ambient=(fl is not None and fl < RHa))
OUT['B3_battery_heat_regen (MODELED)'] = bh
# ---------------- #383 hybrid store with real cells (PUBLISHED datasheets) ----------------
A123 = dict(mass_kg=0.076, Ah=2.5, V=3.3, R_ac_1kHz=0.006, I_cont=50.0, I_pulse10s=120.0, P_datasheet_W_per_kg=2600.0)
BCAP = dict(F=3000.0, V=2.7, ESR_dc_max=0.00029, Pd=5900.0, Pmax=12000.0, Emax_Wh_per_kg=6.0, mass_kg=0.510)
e_b = A123['Ah'] * A123['V'] / A123['mass_kg']  # Wh/kg DERIVED
pb = {'worst': A123['I_cont'] * A123['V'] / A123['mass_kg'], 'mid': A123['P_datasheet_W_per_kg'], 'best': A123['P_datasheet_W_per_kg']}
pc = {'worst': BCAP['Pd'], 'mid': BCAP['Pd'], 'best': BCAP['Pmax']}
ec = BCAP['Emax_Wh_per_kg']; usable = 0.75
sel = {}
for case in ['worst', 'mid', 'best']:
    wins = {'battery': 0, 'capacitor': 0, 'hybrid': 0}; ratios = []
    for r in [1, 2, 3, 5, 10, 20, 50, 100]:
        for tau in [0.1, 1, 10, 60, 600]:
            Pavg = 1000.0; Ppk = r * Pavg; E = Pavg * 3600.0
            mb = max(E / 3600.0 / e_b, Ppk / pb[case])
            mc = max(E / 3600.0 / (ec * usable), Ppk / pc[case])
            mh = max(E / 3600.0 / e_b, Pavg / pb[case]) + max((Ppk - Pavg) * tau / 3600.0 / (ec * usable), (Ppk - Pavg) / pc[case])
            best = min((mb, 'battery'), (mc, 'capacitor'), (mh, 'hybrid'))[1]; wins[best] += 1; ratios.append(mh / mb)
    sel[case] = dict(battery_Wh_per_kg=round(e_b, 4), battery_W_per_kg=round(pb[case], 4), cap_W_per_kg=pc[case], wins_of_40=wins, lightest_hybrid_vs_battery=round(min(ratios), 6))
OUT['B4_383_selector_with_datasheets (DERIVED from PUBLISHED A123 ANR26650M1-B and Maxwell BCAP3000)'] = sel
OUT['B4_383_selector_before_R2'] = {c: dict(wins_of_40=R4['#383']['results'][c]['wins_of_40'], battery_W_per_kg=R4['#383']['results'][c]['battery_W_per_kg']) for c in R4['#383']['results']}
OUT['B4_battery_C_rates_PUBLISHED'] = dict(continuous_C=A123['I_cont'] / A123['Ah'], pulse_10s_C=A123['I_pulse10s'] / A123['Ah'], R2_assumed_C=[1.0, 2.0, 4.0])
# resistance split: 4s battery string beside a 6s capacitor string (first-order RC, MODELED)
Rb_cell = {'worst': 0.006, 'mid': 0.012, 'best': 0.018}  # worst = PUBLISHED 1 kHz AC (DC is higher); mid/best = 2x/3x ASSUMED DC/AC ratio
Rc = 6 * BCAP['ESR_dc_max']; Ceq = BCAP['F'] / 6
rs = {}
for case, rcell in Rb_cell.items:
    Rb = 4 * rcell; tau = (Rb + Rc) * Ceq; s0 = Rb / (Rb + Rc); row = {}
    for tp in [0.1, 1.0, 10.0, 60.0]:
        share = s0 * tau / tp * (1 - math.exp(-tp / tau))
        row[f'pulse {tp} s'] = dict(cap_share_of_pulse_charge=round(share, 6))
        # battery I^2 R heat during pulse relative to battery alone (integral of (1-f(t))^2)
        f = lambda t: s0 * math.exp(-t / tau); n = 2000; dt = tp / n
        heat = sum((1 - f((i + 0.5) * dt)) ** 2 for i in range(n)) * dt / tp
        row[f'pulse {tp} s']['battery_I2R_heat_vs_alone'] = round(heat, 6)
    rs[case] = dict(Rb_ohm=Rb, Rc_ohm=round(Rc, 6), C_F=Ceq, tau_s=round(tau, 6), initial_split=round(s0, 6), pulses=row)
OUT['B5_383_resistance_split (MODELED from PUBLISHED R and C; replaces the ASSUMED 0.5 credit)'] = rs
# cycle life (Wang et al. 2011, J. Power Sources 196:3942, PUBLISHED model for A123 26650 LFP cells)
Rg = 8.314462618; T = 298.15; z = 0.55
Btab = [(0.5, 31630.0), (2.0, 21681.0), (6.0, 12934.0)]  # 10C point not used (fetched copy truncated)
def Bc(C):
    if C <= Btab[0][0]: return Btab[0][1]
    for (c1_, b1), (c2_, b2) in zip(Btab, Btab[1:]):
        if c1_ <= C <= c2_: return b1 + (C - c1_) / (c2_ - c1_) * (b2 - b1)
    return Btab[-1][1]
def kC(C): return Bc(C) * math.exp(-(31700.0 - 370.3 * C) / (Rg * T))
def life_ratio(Cbase, Cpk, duty, s):
    # u = Q^(1/z) grows by k(C)^(1/z) per Ah; EOL at the same Q, so throughput ratio = inverse of weighted rate
    def rate(Cp):
        ah_b = (1 - duty) * Cbase; ah_p = duty * Cp
        return ((ah_b * kC(Cbase) ** (1 / z) + ah_p * kC(Cp) ** (1 / z)) / (ah_b + ah_p))
    Cp_h = Cbase + (1 - s) * (Cpk - Cbase)
    # capacitor share s of the peak excess is recharged by the battery at base rate (same total battery Ah)
    alone = rate(Cpk)
    ah_b = (1 - duty) * Cbase + duty * s * (Cpk - Cbase); ah_p = duty * Cp_h
    hyb = (ah_b * kC(Cbase) ** (1 / z) + ah_p * kC(Cp_h) ** (1 / z)) / (ah_b + ah_p)
    return alone / hyb
cl = {}
for name, (Cb, Cp, d) in {'worst (1C base, 2C peaks, 10 % duty)': (1.0, 2.0, 0.1), 'middle (1C base, 4C peaks, 20 % duty)': (1.0, 4.0, 0.2), 'best (0.5C base, 6C peaks, 20 % duty)': (0.5, 6.0, 0.2)}.items:
    cl[name] = {f'cap share {s}': round(life_ratio(Cb, Cp, d, s), 6) for s in [0.198, 0.5, 0.648, 0.9]}
OUT['B6_383_cycle_life_gain (MODELED, Wang 2011; battery throughput to 20 % loss, hybrid over battery alone)'] = cl
OUT['B6_per_Ah_fade_rate_by_C (MODELED, Wang 2011 at 25 C; relative to C/2)'] = {str(C): round(kC(C) / kC(0.5), 6) for C in [0.5, 1.0, 2.0, 4.0, 6.0]}
OUT['B6_temperature_route (DERIVED, Arrhenius Ea 31700 J/mol from Wang 2011; fade-rate multiplier for a cell running dT warmer than 25 C)'] = {f'+{dT} K': round(math.exp(31700.0 / Rg * (1 / T - 1 / (T + dT))), 6) for dT in [5, 10, 15]}
# ---------------- PN-9C heat-store hold time (NaCl latent store + Microtherm PANEL-1000R) ----------------
k_tab = [(200, 0.023), (400, 0.026), (600, 0.031), (800, 0.039)]  # W/m K, Promat TDS, PUBLISHED
def k_ins(Tm):
    for (a, ka), (b, kb) in zip(k_tab, k_tab[1:]):
        if a <= Tm <= b: return ka + (Tm - a) / (b - a) * (kb - ka)
    return k_tab[0][1] if Tm < 200 else k_tab[-1][1]
T_melt = 1075.2 - 273.15  # NIST metal-halide compilation, PUBLISHED (1075.2 +/- 0.9 K)
dHf = 28.0e3 / 58.443e-3  # J/kg from 28.0 kJ/mol (NIST, +/- 0.6) and M = 58.443 g/mol
rho = 2170.0  # kg/m3, 2.17 g/cm3 (PUBLISHED, Wikipedia citing CRC)
hold = {}
for mname, m in {'100 kg': 100.0, '1000 kg': 1000.0, '10000 kg': 10000.0}.items:
    Ls = (m / rho) ** (1 / 3)
    for tname, t in {'50 mm': 0.05, '100 mm (2 panels)': 0.10, '200 mm (4 panels)': 0.20}.items:
        Tm = (T_melt + 25.0) / 2; k = k_ins(Tm); A = 6 * (Ls + t) ** 2
        Q = k * A * (T_melt - 25.0) / t
        hold[f'{mname} | {tname}'] = dict(cube_side_m=round(Ls, 6), k_mean_W_mK=round(k, 6), loss_W=round(Q, 4), latent_only_hold_h=round(m * dHf / Q / 3600, 4))
OUT['B7_PN9C_heat_store_hold (MODELED, latent only, flat-wall conduction, no edge loss, no sensible heat counted)'] = hold
# ---------------- exhaust share at 537.78 C (same A2 model as R2) ----------------
def xlen(Tin, T_): return math.log((Tin - 25.0) / (T_ - 25.0)) if T_ < Tin else 0.0
def duct(Tin):
    tot = xlen(Tin, 100.0); so = (xlen(Tin, 600) - xlen(Tin, min(1000, Tin))) / tot if Tin > 600 else 0.0
    pr = (xlen(Tin, 400) - xlen(Tin, min(600, Tin))) / tot if Tin > 400 else 0.0
    return so + pr
OUT['B8_045_exhaust_share_at_published_top (DERIVED, same model as R2)'] = {str(T_): round(duct(T_), 6) for T_ in [450.0, 500.0, 537.78, 550.0]}
# ---------------- diesel basis swap for d* ----------------
BTU = 1055.05585262; GAL = 3.785411784e-3
hhv = 138490 * BTU / GAL / 1e9; lhv = 128488 * BTU / GAL / 1e9
dstar_before = {'worst': 52.872, 'mid': 123.11, 'best': 150.71}
OUT['B9_045_diesel'] = dict(AFDC_HHV_MJ_per_L=round(hhv, 6), AFDC_LHV_MJ_per_L=round(lhv, 6), R2_assumed=38.6,
    dstar_km_LHV={c: round(v * 38.6 / lhv, 4) for c, v in dstar_before.items}, dstar_km_HHV={c: round(v * 38.6 / hhv, 4) for c, v in dstar_before.items}, dstar_km_before=dstar_before)
# ---------------- vessel salt gap with published lower-melting mixes ----------------
ex_lo, ex_hi = 382.22, 537.78
mixes = {'MgCl2-KCl-NaCl 49.0-18.5-32.5 mol% onset (DSC)': 388.20, 'same, recommended melt': 388.5, 'same, recommended minimum operating': 420.0, 'NaCl (R2 basis)': 800.7, 'NaCl (NIST 1075.2 K)': T_melt}
OUT['B10_vessel_salt_gap_K (DERIVED; positive = exhaust short of melt)'] = {k: dict(gap_at_exhaust_low=round(v - ex_lo, 4), gap_at_exhaust_high=round(v - ex_hi, 4)) for k, v in mixes.items}
# ---------------- small swaps ----------------
OUT['B11_046_steel_resistivity_reach_factor (DERIVED; reach ~ rho^-1/2 at fixed coating)'] = {k: round(math.sqrt(1.6e-7 / v), 6) for k, v in {'1010 (1.43e-7)': 1.43e-7, '1020 (1.59e-7)': 1.59e-7, '1030 (1.66e-7)': 1.66e-7}.items}
OUT['B12_PN9C_CSZ_vs_8YSZ_1000C (DERIVED from PUBLISHED 0.055 and 0.16 S/cm)'] = dict(conductivity_ratio=round(0.055 / 0.16, 6), area_or_thinness_factor_for_equal_ohmic_loss=round(0.16 / 0.055, 6))
fx = {'2 GPa': math.sqrt(2.0 / 2.5), '4 GPa': math.sqrt(4.0 / 2.5)}
OUT['B13_054_PVDF_band (DERIVED; f ~ sqrt(E) at fixed mass)'] = dict(factors={k: round(v, 6) for k, v in fx.items}, band_low_Hz=[round(7.6488 * fx['2 GPa'], 4), round(7.6488 * fx['4 GPa'], 4)], band_high_Hz=[round(7600.2992 * fx['2 GPa'], 4), round(7600.2992 * fx['4 GPa'], 4)])
c0 = 299792458.0; a = 23.0 * math.log(10) / 10
OUT['B14_044_gel_hold_exact (DERIVED)'] = dict(hold_ns=round(1.35 / (a * c0) * 1e9, 6), earlier_run_ps=843)
OUT['B15_055_layer_transmission (PUBLISHED LG 55EW5PG-S)'] = dict(transparency=0.38, with_touch_film=0.33, brightness_nit_APL100=150, brightness_nit_APL25=400, R2_assumed_max_nit=[400, 1500])
eta_g = {'worst': 0.70, 'mid': 0.80, 'best': 0.85}; e10 = 1000 * 9.80665 * 10 / 3.6e6
OUT['B16_047_045_gravity_both_ways (decision ; DERIVED recheck)'] = dict(standalone_047_kWh_per_t_10m={c: round(e10 * math.sqrt(v), 7) for c, v in eta_g.items},
    folded_045_dropline_kWh_e_per_t='0.069721 / 0.124469 / 0.278231 (R2, unchanged)', note='both apply: 047 stays whole and standalone; 045 also carries the drop line')
for c, v in eta_g.items: assert e10 * math.sqrt(v) < e10
json.dump(OUT, open(H + '/DEEP_SIMS.json', 'w'), indent=1)
print(json.dumps(OUT, indent=0)[:200000])
