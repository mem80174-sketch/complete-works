#!/usr/bin/env python3
# PUBLIC-CEILING-AND-BENCHMARKS-DEC11: public max-ceiling physics checks and missing world-best benchmarks.
# . Public packets only. No claim work, no claim text. Nothing built, filed, sent or posted.
# Labels: PUBLISHED (value as printed by a named source), DERIVED (arithmetic on published relations),
# MODELED (output of this script), ASSUMED (input chosen for a sweep). Triples are worst / mid / best unless stated.
# Rerun: python3 sims/ceiling_benchmarks_dec11.py  (numpy, scipy). Seeded; output is deterministic.
import json, math, os, csv
import numpy as np
from scipy.special import i1, k1
from scipy.optimize import brentq
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(H, '..', 'results')
OUT = {}
def g(x): return float(f"{x:.6g}")
G0 = 9.80665
PUB = {}  # published figures used, with source and level
def pub(key, val, src, level):
    PUB[key] = dict(value=val, source=src, level=level); return val

# ============ A. 050 earth-sheltered data center PUE ============
pub('google_fleet_TTM_PUE_2025', 1.09, 'Google, datacenters.google/efficiency (2025 fleet-wide average; 2026 yearly report Q2 fleet quarterly 1.08, TTM 1.09; best campus Lancaster OH 1.04)', 'opened')
pub('google_campus_best_TTM', 1.04, 'Google efficiency page, 2026 report, Central Ohio (Lancaster)', 'opened')
pub('natick_PUE', 1.07, 'DCD, Project Natick analysis (Northern Isles SSDC-002)', 'opened')
pub('lefdal_guaranteed_PUE_2N_UPS', 1.15, 'Lefdal Mine Datacenter, lower power usage page (2N UPS, inline cooling)', 'opened')
pub('lefdal_range', [1.08, 1.15], 'Lefdal Mine Datacenter cooling page (depends on cooling, UPS, scale; 8 C seawater)', 'opened')
pub('lefdal_noUPS_DLC_below', 1.10, 'Lefdal: without UPS and with DLC or immersion, guaranteed below 1.10', 'opened')
pub('uptime_2025_avg_PUE', 1.54, 'Uptime Institute 2025 Global Data Center Survey, as quoted on the Google efficiency page', 'opened (secondary)')
pub('ups_double_conversion', 0.97, 'Schneider Electric Galaxy VS brochure: up to 97 percent in double conversion', 'opened')
pub('ups_econversion', 0.99, 'Schneider Electric Galaxy VS brochure: 99 percent in eConversion mode', 'opened')
RHO_AIR, CP_AIR = 1.2, 1006.0  # ASSUMED air near 20 C
def pue_case(c):
    dist = 1.0 / (c['eta_tx'] * c['eta_ups'] * c['eta_pdu']) - 1.0            # loss per unit IT
    heat = 1.0 + dist                                                             # heat to reject per unit IT
    load = heat * (1.0 - c['soil_share'])                                         # part left after the earth cover sink
    fan = c['dp_Pa'] / (c['eta_fan'] * RHO_AIR * CP_AIR * c['dT_K']) * load       # air movement
    desic = c['desiccant_dp_Pa'] / (c['eta_fan'] * RHO_AIR * CP_AIR * c['dT_K']) * load * c['desiccant_hours']
    evap = c['pump_frac'] * load
    mech = c['mech_hours'] * load / c['cop_mech']
    cool = fan + desic + evap + mech
    misc = c['misc']
    pue = 1.0 + dist + (cool + misc) / c['eta_tx']
    return dict(PUE=g(pue), parts=dict(distribution=g(dist), fans=g(fan), desiccant_fans=g(desic), evap_pumps=g(evap), mechanical_trim=g(mech), misc=g(misc)))
CASES = {
 'best': dict(eta_tx=0.995, eta_ups=0.99, eta_pdu=0.995, soil_share=0.05, dp_Pa=250, eta_fan=0.70, dT_K=15, desiccant_dp_Pa=100, desiccant_hours=0.10, pump_frac=0.003, mech_hours=0.0, cop_mech=7.0, misc=0.005),
 'mid':  dict(eta_tx=0.99, eta_ups=0.97, eta_pdu=0.99, soil_share=0.02, dp_Pa=400, eta_fan=0.60, dT_K=12, desiccant_dp_Pa=150, desiccant_hours=0.25, pump_frac=0.005, mech_hours=0.05, cop_mech=6.0, misc=0.01),
 'worst':dict(eta_tx=0.985, eta_ups=0.94, eta_pdu=0.985, soil_share=0.004, dp_Pa=600, eta_fan=0.50, dT_K=10, desiccant_dp_Pa=200, desiccant_hours=0.50, pump_frac=0.01, mech_hours=0.20, cop_mech=4.5, misc=0.02),
}
A = {k: dict(inputs_ASSUMED=v, **pue_case(v)) for k, v in CASES.items}
# liquid (direct-to-chip) variant for the best case: fans cut to 30 percent of heat, pumps 0.01 (ASSUMED)
dlc = dict(CASES['best']); dlc['dp_Pa'] = 250 * 0.3; dlc['pump_frac'] = 0.01
A['best_with_liquid_to_chip'] = dict(inputs_ASSUMED=dlc, **pue_case(dlc))
nups = dict(CASES['best']); nups['eta_ups'] = 1.0
A['best_no_UPS_like_Lefdal_sub_1p10_offer'] = dict(inputs_ASSUMED=nups, **pue_case(nups))
rng = np.random.default_rng(20261211)
def U(a, b, n): return rng.uniform(min(a, b), max(a, b), n)
N = 200000
mc = dict(eta_tx=U(0.985, 0.995, N), eta_ups=U(0.94, 0.99, N), eta_pdu=U(0.985, 0.995, N), soil_share=U(0.004, 0.05, N), dp_Pa=U(250, 600, N),
          eta_fan=U(0.5, 0.7, N), dT_K=U(10, 15, N), desiccant_dp_Pa=U(100, 200, N), desiccant_hours=U(0.1, 0.5, N), pump_frac=U(0.003, 0.01, N),
          mech_hours=U(0.0, 0.2, N), cop_mech=U(4.5, 7.0, N), misc=U(0.005, 0.02, N))
dist = 1 / (mc['eta_tx'] * mc['eta_ups'] * mc['eta_pdu']) - 1; load = (1 + dist) * (1 - mc['soil_share'])
cool = (mc['dp_Pa'] + mc['desiccant_dp_Pa'] * mc['desiccant_hours']) / (mc['eta_fan'] * RHO_AIR * CP_AIR * mc['dT_K']) * load + mc['pump_frac'] * load + mc['mech_hours'] * load / mc['cop_mech']
P = 1 + dist + (cool + mc['misc']) / mc['eta_tx']
A['monte_carlo_200000'] = dict(p05=g(np.percentile(P, 5)), p50=g(np.percentile(P, 50)), p95=g(np.percentile(P, 95)), mean=g(P.mean),
    share_below_google_1p09=g((P < 1.09).mean), share_below_natick_1p07=g((P < 1.07).mean), share_below_lefdal_1p15=g((P < 1.15).mean), share_below_uptime_1p54=g((P < 1.54).mean))
cover_only = {}
for wm2 in [4.0, 50.0]:
    cover_only[f'{wm2:g} W/m2'] = dict(cover_m2_for_100MW=g(1e8 / wm2))
A['cover_as_only_sink_DERIVED'] = cover_only
A['bars_PUBLISHED'] = {k: PUB[k]['value'] for k in ['google_fleet_TTM_PUE_2025', 'google_campus_best_TTM', 'natick_PUE', 'lefdal_guaranteed_PUE_2N_UPS', 'lefdal_range', 'lefdal_noUPS_DLC_below', 'uptime_2025_avg_PUE']}
A['overhead_ratio_vs_bars_DERIVED'] = {f'{c} vs {b}': g((A[c]['PUE'] - 1) / (bv - 1)) for c in ['best', 'mid', 'worst'] for b, bv in [('Google 1.09', 1.09), ('Natick 1.07', 1.07), ('Lefdal 1.15', 1.15), ('Uptime 1.54', 1.54)]}
OUT['A_050_PUE'] = A

# ============ B1. #385 vision tokens and latency ============
pub('visionzip_tokens', 0.10, 'VisionZip, arXiv 2412.04467: nearly 95 percent of performance with only 10 percent of tokens (LLaVA-1.5), 8x prefill time cut (LLaVA-NeXT 7B)', 'opened')
pub('visionzip_prefill_x', 8, 'VisionZip abstract', 'opened')
pub('fastv_flops_cut', 0.45, 'FastV, arXiv 2403.06764 (ECCV 2024): 45 percent FLOPs reduction, 50 percent image tokens dropped after layer 2', 'opened')
pub('imx636_latency_us', 100, 'Prophesee IMX636 under 100 us at 1000 lux (as cited in GAP-SIMS VISION-385 report)', 'listing (prior run)')
the = {'duty 0.05, pfa 0.001': 0.096667, 'duty 0.15, pfa 0.001': 0.19667, 'duty 0.05, pfa 0.01': 0.36667, 'duty 0.4, 5 fps, full frame': 2.0467}  # MODELED, GAP-SIMS vision_385_results
B1 = {}
for k, f in the.items:
    B1[k] = dict(token_share_of_fixed_1fps=f, reduction_x=g(1 / f), stacked_with_visionzip_10pct_share=g(f * 0.10), stacked_reduction_x=g(1 / (f * 0.10)),
                 vs_visionzip_10x=g((1 / f) / 10))
vt, pre, eff = 381.2e9, 8.064e12, 296.7e12  # MODELED inputs of the prior run (FLOPs, effective FLOP/s)
B1['latency_ms_one_frame'] = dict(prior_run=g((vt + pre) / eff * 1e3), with_10pct_tokens_prefill_scaled=g((vt + pre * 0.10) / eff * 1e3),
    with_fastv_45pct_cut_on_prefill=g((vt + pre * 0.55) / eff * 1e3), camera_frame_wait_30fps_ms=g(1000 / 30))
OUT['B1_385_vision'] = B1

# ============ B2. 056 heat-spreading seed ============
pub('cvd_diamond_TM200', 2000, 'Element Six TM200 webstore: thermal conductivity >2000 W/mK at 293 K; Diafilm TM grades 1000 / 1800 / 2000 / 2200', 'opened')
pub('cvd_diamond_top_grade', 2200, 'Element Six Diafilm TM grade list', 'opened')
pub('pgs_max', 1950, 'Panasonic PGS catalogue: 700 to 1950 W/(m K) in plane', 'opened')
pub('BAs_seed_best', 1300, 'Science doi 10.1126/science.aat5522 (opened in the 056 RUNS file)', 'opened (prior run)')
k_cu = 1300 / 3.241895  # back-out of the copper value used in the 056 RUNS (BA-K ratio), about 401
B2 = dict(copper_k_used=g(k_cu))
for name, k in [('BAs worst 900', 900), ('BAs mid 1000', 1000), ('BAs best 1300', 1300), ('PGS top 1950', 1950), ('diamond TM200 2000', 2000), ('diamond top 2200', 2200)]:
    B2[name] = dict(k=k, spreading_drop_vs_copper=g(k_cu / k), useful_halfwidth_vs_BAs1300=g(math.sqrt(k / 1300)))
B2['BAs1300_over'] = dict(diamond_2200=g(1300 / 2200), diamond_2000=g(1300 / 2000), PGS_1950=g(1300 / 1950))
OUT['B2_056_spreader'] = B2

# ============ B3. 057 earth-detector network timing ============
pub('white_rabbit', 'sub-nanosecond accuracy, picoseconds precision, typical 10 km between elements', 'CERN White Rabbit official site', 'opened')
pub('silixa_carina', '100x (20 dB) lower noise floor than standard fibre', 'Silixa Carina page', 'opened')
pub('das_1e-12', '1e-12 strain per root Hz, fully distributed fibre strain sensor', 'J. Lightwave Technol. 2019, doi 10.1109/jlt.2019.2904560 (title)', 'listing')
pub('dart_sampling_s', 15, 'NOAA DART pages (opened in 057 RUNS file)', 'opened (prior run)')
B3 = {'timing_sigma_ms (CRLB, sigma = 1/(2 pi B_rms sqrt(2 E/N0)))': {}, 'position_sigma_m': {}}
for B in [1.0, 10.0, 100.0, 1000.0]:
    for snr in [10.0, 100.0, 1000.0]:
        s = 1 / (2 * math.pi * B * math.sqrt(2 * snr))
        B3['timing_sigma_ms (CRLB, sigma = 1/(2 pi B_rms sqrt(2 E/N0)))'][f'B_rms {B:g} Hz, E/N0 {snr:g}'] = g(s * 1e3)
        B3['position_sigma_m'][f'B_rms {B:g} Hz, E/N0 {snr:g}'] = {f'v {v:g} m/s': g(v * s) for v in [343.0, 1481.0, 3000.0, 6000.0]}
B3['clock_term_vs_signal_term'] = dict(white_rabbit_1ns_over_best_CRLB_case=g(1e-9 / (1 / (2 * math.pi * 1000 * math.sqrt(2000)))))
B3['station_count_scatter_DERIVED'] = {f'N {n}': g(math.sqrt(4 / n)) for n in [4, 16, 64, 256]}
B3['dart_15s_vs_dual_path'] = dict(dart_interval_s=15, nyquist_Hz=g(1 / 30))
OUT['B3_057_network'] = B3

# ============ B4. 063 air-gap / prism / gate ============
pub('isolator_typ', '30 to 40 dB typical, at least 55 dB in tandem', 'RP Photonics and Thorlabs (as cited in GAP-SIMS ROW450 report)', 'listing (prior run)')
pub('tfln_mod', '1.4 V half-wave (20 mm), 30 dB extinction ratio, 210 Gbit/s at 100 Gbaud, response measured 35 to 100 GHz', 'Wang et al., Nature 562, 101 (2018), s41586-018-0551-y', 'opened')
pub('aos_LN', '80 fJ, about 46 fs switching, 3.7e-27 J s', 'Guo et al., Nature Photonics 2022, s41566-022-01044-5', 'opened')
pub('aos_graphene', '35 fJ, 260 fs', 'Ono et al., Nature Photonics 2020, s41566-019-0547-7', 'opened')
pub('owl_diode', 'up to 100 Gbps one-way', 'Owl Talon Torrent page', 'opened')
B4 = {}
for Rr, lab in [(0.05, 'worst'), (0.02, 'mid'), (0.01, 'best')]:
    B4[f'trap R {Rr}'] = {f'n {n}': g(-10 * math.log10(Rr ** n)) for n in [1, 2, 3, 5]}
B4['vent_waveguide_dB'] = {f'{L} D': g(54.58 / 1.706 * L) for L in [1, 3, 5]}
B4['bars_dB'] = dict(isolator_low=30, isolator_high=40, tandem=55, tfln_extinction=30)
B4['trap_n3_minus_isolator_40dB'] = {lab: g(-10 * math.log10(Rr ** 3) - 40) for Rr, lab in [(0.05, 'worst'), (0.02, 'mid'), (0.01, 'best')]}
B4['tap_main_loss_dB'] = {f'tap {t}': g(-10 * math.log10(1 - t)) for t in [0.001, 0.01, 0.05]}
B4['tap_reference_dB'] = {f'tap {t}': g(10 * math.log10(t)) for t in [0.001, 0.01, 0.05]}
OUT['B4_063_gate'] = B4

# ============ C1. 048 gel computing upgrades ============
pub('flexrv', '60 kHz, under 6 mW, 32-bit RISC-V on IGZO TFTs', 'Ozer et al., Nature 2024, s41586-024-07976-y', 'opened')
pub('vdi_schottky', 'GaAs Schottky diodes for about 100 GHz to over 2 THz', 'Virginia Diodes product note', 'opened')
pub('rsfq_770', '770 GHz T flip-flop', 'Chen et al., IEEE Trans. Appl. Supercond. 1999, doi 10.1109/77.783712 (title)', 'listing')
C1 = {}
C1['D1_vs_flexrv_60kHz'] = {lab: g(f / 60e3) for lab, f in [('low 10 kHz', 10e3), ('mid low 111.1111 kHz', 111111.1), ('mid high 11.1111 MHz', 11.1111e6), ('high 1 GHz', 1e9)]}
C1['D1_clock_if_20_stage_delays'] = {lab: g(f / 20 / 60e3) for lab, f in [('mid low', 111111.1), ('mid high', 11.1111e6), ('high', 1e9)]}
C1['D2_vs_vdi_2THz'] = {lab: g(f / 2e12) for lab, f in [('low', 3.5483e9), ('Rs 1000', 35.4831e9), ('Rs 100', 354.831e9), ('Rs 10', 3.5483e12), ('top', 22.177e12), ('contact 1 Mohm', 35.4796e6)]}
C1['D3_vs_rsfq_770GHz'] = {f'{v} mV': g(483.5978e9 * v / 770e9) for v in [0.1, 0.2, 0.5, 1.0]}
C1['D3_IcRn_needed_for_770GHz_mV'] = g(770e9 / 483.5978e9)
C1['carrier_heat_10K_s'] = dict(heavy=41.813, foam=1.5, aerogel=0.2, ratio_heavy_over_aerogel=g(41.813 / 0.2))
OUT['C1_048_gel'] = C1

# ============ C2. 051 / 064 counter-wave split and golden spacing ============
def ursell(Ka):
    C = 1 / (math.pi * i1(Ka) + 1j * k1(Ka)); Rr = math.pi * i1(Ka) * C; T = Rr - 1; return Rr, T
def M1(Rr, T): return np.array([[(T * T - Rr * Rr) / T, Rr / T], [-Rr / T, 1 / T]], dtype=complex)
def chain_sp(Rr, T, k, spacings):
    M = M1(Rr, T)
    for s in spacings:
        P = np.array([[np.exp(1j * k * s), 0], [0, np.exp(-1j * k * s)]], dtype=complex); M = M1(Rr, T) @ P @ M
    return abs(1 / M[1, 1]) ** 2
def pm_w(Tp, n=1500):
    wp = 2 * math.pi / Tp; ws = np.linspace(0.5 * wp, 4 * wp, n); Sw = ws ** -5 * np.exp(-1.25 * (wp / ws) ** 4); return ws, Sw
def rows_T(ws, draft, spacings):
    out = []
    for w in ws:
        k = w * w / G0; Rr, T = ursell(k * draft)
        out.append(chain_sp(Rr, T, k, spacings) if spacings else abs(T) ** 2)
    return np.array(out)
def split_T(ws, dL, alpha=1.0, phase_err=0.0):
    k = ws * ws / G0; ph = k * dL + phase_err
    return np.abs(1 + alpha * np.exp(1j * ph)) ** 2 / 4  # 50/50 split, rejoin at a 50/50 junction; rest leaves by the other port
C2 = {}
best_sp = {10: 46.0429, 12: 52.8167}  # PUBLIC-20 two-row best spacings (m)
draft = 10.0
for Tp in [10, 12]:
    ws, Sw = pm_w(Tp); Lp = G0 * Tp ** 2 / (2 * math.pi); dL = Lp / 2
    Tr2 = rows_T(ws, draft, [best_sp[Tp]]); Tr1 = rows_T(ws, draft, [])
    blk2 = 1 - (Tr2 * Sw).sum / Sw.sum; blk1 = 1 - (Tr1 * Sw).sum / Sw.sum
    row = dict(peak_wavelength_m=g(Lp), half_wavelength_m=g(dL), one_row_blocked=g(blk1), two_rows_blocked=g(blk2))
    for alpha in [1.0, 0.9, 0.7]:
        Ts = split_T(ws, dL, alpha)
        row[f'split_only_blocked_alpha_{alpha}'] = g(1 - (Ts * Sw).sum / Sw.sum)
        row[f'two_rows_plus_split_blocked_alpha_{alpha}'] = g(1 - (Tr2 * Ts * Sw).sum / Sw.sum)
        row[f'monochromatic_at_peak_split_left_alpha_{alpha}'] = g(abs(1 + alpha * np.exp(1j * math.pi)) ** 2 / 4)
    sens = {}
    for err in [0.01, 0.05, 0.10, 0.20]:
        Ts = split_T(ws, dL * (1 + err)); sens[f'path length error {int(err*100)} percent'] = dict(split_only=g(1 - (Ts * Sw).sum / Sw.sum), with_two_rows=g(1 - (Tr2 * Ts * Sw).sum / Sw.sum))
    for deg in [10, 30, 60, 90]:
        Ts = split_T(ws, dL, 1.0, math.radians(deg)); sens[f'phase error {deg} deg'] = dict(split_only=g(1 - (Ts * Sw).sum / Sw.sum), with_two_rows=g(1 - (Tr2 * Ts * Sw).sum / Sw.sum), mono_left=g(math.sin(math.radians(deg) / 2) ** 2))
    row['sensitivity'] = sens
    other = 12 if Tp == 10 else 10
    ws2, Sw2 = pm_w(other); Ts = split_T(ws2, dL)
    row[f'split_tuned_{Tp}s_in_{other}s_sea_split_only_blocked'] = g(1 - (Ts * Sw2).sum / Sw2.sum)
    C2[f'{Tp} s'] = row
# Fixed-spacing 3-row arrays across a band of peak periods 6 to 14 s: equal vs golden-ratio spacing
phi = (1 + 5 ** 0.5) / 2
def arr_eval(spacings):
    res = {}
    for Tp in [6, 8, 10, 12, 14]:
        ws, Sw = pm_w(Tp, 600); Tr = rows_T(ws, draft, spacings); res[f'{Tp} s'] = g(1 - (Tr * Sw).sum / Sw.sum)
    v = list(res.values); res['min'] = g(min(v)); res['mean'] = g(sum(v) / len(v)); return res
base = 40.0
arrays = {'equal 40 / 40 m': [base, base], 'golden 40 / 64.7214 m': [base, base * phi], 'golden 40 / 24.7214 m': [base, base / phi],
          'equal 50 / 50 m': [50.0, 50.0], 'golden 50 / 80.9017 m': [50.0, 50.0 * phi],
          'equal same total as golden 40 (52.3607 / 52.3607 m)': [base * (1 + phi) / 2] * 2, 'equal same total as golden 50 (65.4508 / 65.4508 m)': [50.0 * (1 + phi) / 2] * 2}
C2['three_rows_band_6_to_14s'] = {k: dict(spacings_m=[g(x) for x in v], **arr_eval(v)) for k, v in arrays.items}
# tunnel depth: share of deep-water wave energy flux left below depth d = exp(-2 k d)
C2['064_depth_share_exp_minus_2kd'] = {f'{Tp} s': {f'{d} m': g(math.exp(-2 * (2 * math.pi / (G0 * Tp ** 2 / (2 * math.pi))) * d)) for d in [10, 20, 50, 100, 300]} for Tp in [10, 12]}
OUT['C2_051_064_split'] = C2

# ============ C3. gel light-gate with fastest published switches ============
pub('tfln_si3n4_switch', '1.3 dB, under 3 ns', 'OFC 2025 TFLN-on-Si3N4 switch (as cited in PUBLIC-20 WORLD-BEST-BENCHMARKS)', 'listing (prior run)')
c = 299792458.0
def tau_ns(db_per_cm, n): a = db_per_cm * 100 / (10 * math.log10(math.e)); return n / (c * a) * 1e9
C3 = {}
for lossdb, n in [(0.1, 1.40), (0.01, 1.40), (0.23, 1.35), (2.4, 1.35)]:
    t = tau_ns(lossdb, n); row = dict(tau_ns=g(t))
    for name, tsw in [('3 ns published TFLN-Si3N4', 3.0), ('TFLN 100 GHz, 10-90 rise 0.35/BW = 3.5 ps', 0.0035), ('graphene all-optical 260 fs', 260e-6), ('LN all-optical 46 fs', 46e-6)]:
        row[name] = dict(switch_over_tau=g(tsw / t), energy_kept_during_switch=g(math.exp(-tsw / t)))
    row['lift_3ns_to_3p5ps'] = g(math.exp(-0.0035 / t) / math.exp(-3.0 / t))
    row['hold_after_close_1_over_e_ns'] = g(t)
    C3[f'{lossdb} dB/cm, n {n}'] = row
C3['loss_needed_for_1us_hold_dB_per_cm_n1.40'] = g(1.40 / (c * 1e-6) / 100 * 10 * math.log10(math.e))
C3['si3n4_Q_4.22e8_tau_ns'] = g(4.22e8 / (2 * math.pi * c / 1570e-9) * 1e9)
OUT['C3_gel_gate'] = C3

# ============ C4. unit-arrays light source ceiling ============
pub('ppc_record', '68.9 +/- 2.8 percent at 858 nm, 11.4 W/cm2', 'Helmers et al., Phys. Status Solidi RRL 2021 (Fraunhofer ISE)', 'listing (prior run)')
pub('laser_wpe', '76 percent at 10 C, 85 percent at -50 C, 975 nm broad-area diode', 'Crump et al., CLEO/QELS 2006 JWB24', 'opened')
C4 = {}
for lab, catch in [('one 4 cm2 face at 0.05 m', 0.0127324), ('hex faces of truncated icosahedron', 0.71862), ('full enclosure, ideal', 1.0)]:
    C4[lab] = {f'source {s}': g(catch * 0.689 * s) for s in [0.5, 0.7, 0.76, 0.85]}
C4['source_W_for_11p4_Wcm2_at_r'] = {f'{r} m': g(11.4 * 4 * math.pi * (r * 100) ** 2) for r in [0.05, 0.1, 0.3]}
C4['flux_now_over_record'] = dict(r0p05_100W=g(0.31831 / 11.4))
C4['heat_left_in_converters_per_W_electric'] = {f'conv {e}': g((1 - e) / e) for e in [0.5, 0.689]}
OUT['C4_unit_arrays'] = C4

# ============ C5. hearing strips to 20 kHz ============
pub('abm_scirep', 'tonotopy 2.92 to 12.6 kHz (piezoelectric cantilever array ABM)', 'Jang et al., Scientific Reports 5:12447 (2015)', 'opened')
pub('human_band', '20 Hz to 20 kHz', 'same paper, introduction', 'opened')
MAT = {'PVDF (E 2.5 GPa, 1780)': (2.5e9, 1780), 'AlN (E 330 GPa, 3260) ASSUMED handbook': (330e9, 3260), 'Si (E 169 GPa, 2329) ASSUMED handbook': (169e9, 2329)}
def fw(E, rho, t, b, G=0.67):
    fd = (4.730 ** 2 / (2 * math.pi)) * (t / b ** 2) * math.sqrt(E / (12 * rho)); return fd / math.sqrt(1 + G * 1000 * b / (rho * t))
C5 = {'check_25um_PVDF_1mm_water_Hz': g(fw(2.5e9, 1780, 25e-6, 1e-3))}
sl = {}
for mn, (E, rho) in MAT.items:
    for t in ([9e-6, 25e-6, 52e-6, 110e-6] if 'PVDF' in mn else [0.5e-6, 1e-6, 2e-6, 5e-6]):
        row = {}
        for G, lab in [(0.5, 'worst'), (0.67, 'mid'), (0.8, 'best')]:
            b = brentq(lambda b: fw(E, rho, t, b, G) - 20000.0, 1e-6, 0.05); row[lab] = g(b * 1e3)
        row['f_at_1mm_mid_Hz'] = g(fw(E, rho, t, 1e-3)); sl[f'{mn}, t {t*1e6:g} um'] = row
C5['slot_mm_for_20kHz_in_water'] = sl
C5['PVDF_1mm_slot_thickness_for_20kHz_um'] = g(brentq(lambda t: fw(2.5e9, 1780, t, 1e-3) - 20000.0, 1e-6, 5e-3) * 1e6)
OUT['C5_054_hearing'] = C5

OUT['PUBLISHED_FIGURES'] = PUB
os.makedirs(R, exist_ok=True)
json.dump(OUT, open(os.path.join(R, 'ceiling_benchmarks_dec11.json'), 'w'), indent=1)
with open(os.path.join(R, 'published_figures_dec11.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['key', 'value', 'source', 'level'])
    for k, v in PUB.items: w.writerow([k, v['value'], v['source'], v['level']])
print(json.dumps(OUT, indent=1)[:200]); print('written')
