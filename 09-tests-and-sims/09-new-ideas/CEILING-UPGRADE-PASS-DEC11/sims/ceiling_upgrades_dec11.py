#!/usr/bin/env python3
# CEILING-UPGRADE-PASS-DEC11: simulation-only ceiling-upgrade and world-best benchmark pass.
# . Public packets only (062, 050, 048 + GEM public, 044, 049, 056).
# No claim work, no claim text, no packet edits. Nothing built, filed, sent or posted.
# Builds on ../../PUBLIC-CEILING-AND-BENCHMARKS-DEC11/sims/ceiling_benchmarks_dec11.py (same PUE model, same prior figures).
# Labels: PUBLISHED (as printed by a named source), DERIVED (arithmetic on published values),
# MODELED (output of this script), ASSUMED (input chosen for a sweep). Triples are worst / mid / best unless stated.
# Rerun: python3 sims/ceiling_upgrades_dec11.py  (numpy). Seeded; output is deterministic.
import json, math, os
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(H, '..', 'results'); os.makedirs(R, exist_ok=True)
def g(x): return float(f"{x:.6g}")
OUT = {}
c = 299792458.0
KJ_GHz_per_mV = 483.5978  # superconducting frequency-voltage constant, 483597.8 GHz/V, same convention as the prior run

# ---------------- prior figures carried in (MODELED or PUBLISHED in the prior run) ----------------
PRIOR = dict(
  v062_share=dict(quiet_low=0.096667, quiet_mid=0.19667, pfa_high=0.36667, busy=2.0467),
  p050=dict(best=1.04821, best_noUPS=1.03778, mid=1.12825, worst=1.30573, mc_p50=1.14987),
  d1_x=[1.85185, 185.185], d2_GHz_Rs100=354.831, d3_ratio_1mV=0.628049, d3_need_mV=1.59223, aerogel_ratio=209.065,
  gem_skin_h=[0.694, 0.069], gem_yield_Pa=[0.074818, 0.374088, 1.122264],
  g044_tau_ns=2.02811, g044_kept_3p5ps=0.998276, si3n4_tau_ns=351.732,
  u049_flux_ratio=0.0279219, u049_flux_Wcm2=0.31831,
  s056=dict(BAs=1300, diamond=2200, PGS=1950, copper_used=400.999))
OUT['prior_figures_carried_in'] = PRIOR

# ================= 1. 062 VISION (#385) =================
V = {}
# 1a. auto-fallback with hysteresis. Scene activity: AR(1) process on [0,1], 1 s steps, 50 hours. ASSUMED.
rng = np.random.default_rng(20261211)
def scene(n, mean, rho=0.97, sd=0.015):
    a = np.empty(n); a[0] = mean
    e = rng.normal(0, sd, n)
    for i in range(1, n): a[i] = mean + rho * (a[i-1] - mean) + e[i]
    return np.clip(a, 0, 1)
def gate_share(a):
    # piecewise from prior run: quiet duty 0.05 -> 0.096667, 0.15 -> 0.19667 (slope 1.0003); busy 0.4 at 5 fps -> 2.0467
    lowpart = 0.046667 + a
    busy = 0.046667 + 5.0 * a
    return np.where(a < 0.2, lowpart, busy)
def run_fallback(a, thr, hyst, det, keyframe=1.0):
    mode = 0; cost = 0.0; sw = 0
    s = gate_share(a)
    for i in range(len(a)):
        if mode == 0 and a[i] > thr + hyst: mode = 1; sw += 1; cost += keyframe
        elif mode == 1 and a[i] < thr - hyst: mode = 0; sw += 1; cost += keyframe
        cost += (1.0 + det) if mode == 1 else s[i]
    return cost / len(a), sw / (len(a) / 3600.0)
n = 3600 * 50
fb = {}
for mean in [0.05, 0.2, 0.3, 0.4]:
    a = scene(n, mean)
    row = dict(gate_only_share=g(gate_share(a).mean()))
    for hyst in [0.0, 0.02, 0.05]:
        for det in [0.005, 0.01, 0.02]:
            sh, sph = run_fallback(a, 0.2, hyst, det)
            row[f'fallback hyst {hyst} det {det}'] = dict(share=g(sh), switches_per_hour=g(sph))
    fb[f'mean activity {mean}'] = row
V['1a_auto_fallback_MODELED (det = always-on gate cost, ASSUMED; keyframe 1.0 frame per switch, ASSUMED)'] = fb
V['1a_always_busy_overhead_vs_full_frame_MODELED'] = {f'det {d}': g(d) for d in [0.005, 0.01, 0.02]}
# 1b. rolling scene memory: tokens = share * (1 - hit) + lookup * share
mem = {}
for base_lab, s in [('busy gate only 2.0467', 2.0467), ('busy with fallback 1.01', 1.01), ('quiet 0.096667', 0.096667)]:
    row = {}
    for hit in [0.0, 0.3, 0.5, 0.7, 0.9]:
        for look in [0.01, 0.02, 0.05]:
            t = s * (1 - hit) + look * s
            row[f'hit {hit} lookup {look}'] = dict(share=g(t), reduction_x_vs_fixed=g(1 / t))
    for look in [0.01, 0.02, 0.05]:
        row[f'hit needed to beat 1.0 at lookup {look}'] = g(max(0.0, 1 - 1 / s + look))
    mem[base_lab] = row
V['1b_scene_memory_MODELED (hit rate and lookup cost ASSUMED)'] = mem
# 1c. multi-eye array: tiered wake-up power and coverage
P_periph_mW = (50, 70)          # PUBLISHED IMX636 typical power 50-70 mW
P_fovea_mW = (500, 1000, 2000)  # ASSUMED high-res eye power
eyes = {}
for N in [2, 3, 4, 6]:
    for fov in [90, 120, 180]:
        cover = min(1.0, N * fov / 360.0)
        eyes[f'N {N}, fov {fov} deg'] = dict(ring_coverage_share=g(cover), blind_share=g(1 - cover),
            mean_views_per_direction=g(N * fov / 360.0))
V['1c_coverage_ring_DERIVED (eyes spread evenly around 360 deg, ASSUMED)'] = eyes
wake = {}
for N in [3, 4, 6]:
    for duty in [0.05, 0.15, 0.4]:
        for zone in [0.1, 0.25]:
            for pf in P_fovea_mW:
                always = N * pf
                tiered = N * 60.0 + N * pf * duty * zone   # 60 mW = mid of published 50-70 mW
                wake[f'N {N}, duty {duty}, zone {zone}, fovea {pf} mW'] = dict(always_on_mW=g(always), tiered_mW=g(tiered), saving_x=g(always / tiered))
V['1c_tiered_wake_power_MODELED'] = wake
# multi-baseline stereo depth error: sigma_Z = Z^2 sigma_d / (f B); N eyes on one line, max baseline B: approx sigma / sqrt(N-1)
f_px, sd_px, Bm = 1000.0, 0.1, 0.10  # ASSUMED
st = {}
for Z in [1.0, 5.0, 10.0]:
    s2 = Z * Z * sd_px / (f_px * Bm)
    st[f'Z {Z} m'] = {f'N {N}': g(s2 / math.sqrt(N - 1)) for N in [2, 3, 4, 6]}
V['1c_stereo_depth_sigma_m_MODELED (f 1000 px, disparity sigma 0.1 px, baseline 0.10 m ASSUMED)'] = st
# 1d. echolocation + radio ranging + color split + dark box
radar_B = 4e9  # PUBLISHED TI IWR6843 4 GHz continuous bandwidth
dR = c / (2 * radar_B)
us_sigma = 1.0e-3  # PUBLISHED TDK CH101 1.0 mm RMS at 30 cm (range 4 cm to 1.2 m)
fus = {}
for Z in [0.3, 1.0, 5.0]:
    s_st = Z * Z * sd_px / (f_px * Bm) / math.sqrt(3)  # N 4 stereo
    s_rad = dR / math.sqrt(12)  # bin-limited sigma, DERIVED from resolution, no interpolation
    parts = [s_st, s_rad] + ([us_sigma] if Z <= 1.2 else [])
    s_f = 1 / math.sqrt(sum(1 / p ** 2 for p in parts))
    fus[f'Z {Z} m'] = dict(stereo4_sigma_m=g(s_st), radar_bin_sigma_m=g(s_rad), ultrasonic_sigma_m=(g(us_sigma) if Z <= 1.2 else 'out of 1.2 m range'), fused_sigma_m=g(s_f))
V['1d_radar_range_resolution_m_DERIVED c/(2B)'] = g(dR)
V['1d_fused_range_sigma_MODELED'] = fus
# color split: light use per channel, Bayer about 1/3 per pixel per channel vs 3-way prism with transmission t (ASSUMED)
col = {}
for t in [0.8, 0.9, 0.95]:
    gain = t / (1.0 / 3.0)
    col[f'prism transmission {t}'] = dict(photon_gain_x=g(gain), shot_noise_snr_gain_x=g(math.sqrt(gain)))
V['1d_color_split_vs_bayer_MODELED (Bayer 1/3 light per channel ASSUMED ideal)'] = col
db = {}
for lab, Rr in [('worst', 0.05), ('mid', 0.02), ('best', 0.01)]:
    for nb in [3, 5]:
        att = -10 * math.log10(Rr ** nb)
        db[f'{lab} R {Rr}, {nb} bounces'] = dict(stray_rejection_dB=g(att), stray_share_left=g(10 ** (-att / 10)))
V['1d_dark_box_stray_light_MODELED (same trap model as prior 063 run)'] = db
# 1e. layered stacking + pin-relief depth matrix (virtual height field built from fused depth)
pin = {}
for W_, H_ in [(1280, 720), (640, 360)]:   # PUBLISHED IMX636 1280x720
    for K in [16, 64, 256]:
        for rng_m in [1.2, 10.0]:
            slice_m = rng_m / K
            pin[f'{W_}x{H_}, {K} slices, depth span {rng_m} m'] = dict(pins=W_ * H_, slice_thickness_m=g(slice_m),
                bytes_per_relief_frame=W_ * H_ * (1 if K <= 256 else 2), relief_pins_per_s_at_100fps=g(W_ * H_ * 100))
V['1e_pin_relief_matrix_MODELED (virtual height field; slices ASSUMED)'] = pin
V['1e_bars_PUBLISHED'] = dict(ouster_os1='128 channels, up to 10.4 million points per second, 90 m at 10 percent, 250 m max',
    imx636='1280x720, HDR beyond 120 dB, 50-70 mW typical, under 100 mW peak', ch101='4 cm to 1.2 m, 1.0 mm RMS at 30 cm, 13 uA (10 cm) / 15 uA (1.0 m) at 1 sample/s',
    iwr6843='60 to 64 GHz, 4 GHz continuous bandwidth')
V['1e_relief_vs_os1_points_per_s_DERIVED'] = {f'{W_}x{H_} at 100 fps': g(W_ * H_ * 100 / 10.4e6) for W_, H_ in [(1280, 720), (640, 360)]}
# physical pin matrix settle time t = sqrt(2 L / a)  (ASSUMED stroke and acceleration)
V['1e_physical_pin_settle_ms_MODELED'] = {f'stroke {L*1e3:g} mm, accel {a_:g} m/s2': g(math.sqrt(2 * L / a_) * 1e3) for L in [1e-3, 5e-3] for a_ in [10.0, 100.0, 1000.0]}
OUT['V_062'] = V

# ================= 2. 050 DATAPLEX with 041 store and 042/039 drying + heat recovery =================
RHO_AIR, CP_AIR = 1.2, 1006.0
def pue_case(c_):
    dist = 1.0 / (c_['eta_tx'] * c_['eta_ups'] * c_['eta_pdu']) - 1.0
    heat = 1.0 + dist
    load = heat * (1.0 - c_['soil_share'])
    fan = c_['dp_Pa'] / (c_['eta_fan'] * RHO_AIR * CP_AIR * c_['dT_K']) * load
    desic = c_['desiccant_dp_Pa'] / (c_['eta_fan'] * RHO_AIR * CP_AIR * c_['dT_K']) * load * c_['desiccant_hours']
    evap = c_['pump_frac'] * load
    mech = c_['mech_hours'] * (1 - c_.get('mech_cut', 0.0)) * load / c_['cop_mech']
    salt = c_.get('salt_pump', 0.0) * load
    cool = fan + desic + evap + mech + salt
    pue = 1.0 + dist + (cool + c_['misc']) / c_['eta_tx']
    return pue
CASES = {
 'best': dict(eta_tx=0.995, eta_ups=0.99, eta_pdu=0.995, soil_share=0.05, dp_Pa=250, eta_fan=0.70, dT_K=15, desiccant_dp_Pa=100, desiccant_hours=0.10, pump_frac=0.003, mech_hours=0.0, cop_mech=7.0, misc=0.005),
 'mid':  dict(eta_tx=0.99, eta_ups=0.97, eta_pdu=0.99, soil_share=0.02, dp_Pa=400, eta_fan=0.60, dT_K=12, desiccant_dp_Pa=150, desiccant_hours=0.25, pump_frac=0.005, mech_hours=0.05, cop_mech=6.0, misc=0.01),
 'worst':dict(eta_tx=0.985, eta_ups=0.94, eta_pdu=0.985, soil_share=0.004, dp_Pa=600, eta_fan=0.50, dT_K=10, desiccant_dp_Pa=200, desiccant_hours=0.50, pump_frac=0.01, mech_hours=0.20, cop_mech=4.5, misc=0.02),
}
# upgrade inputs, all ASSUMED: 041 store on a DC bus replaces double conversion (eta_store); exhaust-heat-driven salt-liquid
# drying takes the latent load off mechanical trim (mech_cut) and replaces the desiccant wheel fan pressure (desiccant_dp scale),
# at the cost of a salt-loop pump (salt_pump share of heat).
UPG = {'best': dict(eta_ups=0.995, mech_cut=0.9, desic_scale=0.5, salt_pump=0.001),
       'mid':  dict(eta_ups=0.99, mech_cut=0.7, desic_scale=0.7, salt_pump=0.002),
       'worst':dict(eta_ups=0.975, mech_cut=0.5, desic_scale=0.9, salt_pump=0.003)}
D = {}
for k, base in CASES.items():
    u = dict(base); up = UPG[k]
    before = pue_case(base)
    s1 = dict(base); s1['eta_ups'] = up['eta_ups']; only_store = pue_case(s1)
    s2 = dict(base); s2['mech_cut'] = up['mech_cut']; s2['desiccant_dp_Pa'] = base['desiccant_dp_Pa'] * up['desic_scale']; s2['salt_pump'] = up['salt_pump']; only_dry = pue_case(s2)
    u.update(eta_ups=up['eta_ups'], mech_cut=up['mech_cut'], desiccant_dp_Pa=base['desiccant_dp_Pa'] * up['desic_scale'], salt_pump=up['salt_pump'])
    after = pue_case(u)
    D[k] = dict(before=g(before), only_041_store=g(only_store), only_042_039_drying=g(only_dry), both=g(after), drop=g(before - after), upgrade_inputs_ASSUMED=up)
nb = dict(CASES['best']); nb['eta_ups'] = 1.0; nb['mech_cut'] = 0.9; nb['desiccant_dp_Pa'] = 50; nb['salt_pump'] = 0.001
D['best_no_UPS_with_drying'] = dict(before=PRIOR['p050']['best_noUPS'], after=g(pue_case(nb)))
rng2 = np.random.default_rng(20261211)
def U(a, b, n): return rng2.uniform(min(a, b), max(a, b), n)
N = 100000
mc = dict(eta_tx=U(0.985, 0.995, N), eta_pdu=U(0.985, 0.995, N), soil_share=U(0.004, 0.05, N), dp_Pa=U(250, 600, N),
          eta_fan=U(0.5, 0.7, N), dT_K=U(10, 15, N), desiccant_dp_Pa=U(100, 200, N), desiccant_hours=U(0.1, 0.5, N), pump_frac=U(0.003, 0.01, N),
          mech_hours=U(0.0, 0.2, N), cop_mech=U(4.5, 7.0, N), misc=U(0.005, 0.02, N))
def mc_pue(eta_ups, mech_cut, desic_scale, salt):
    dist = 1 / (mc['eta_tx'] * eta_ups * mc['eta_pdu']) - 1; load = (1 + dist) * (1 - mc['soil_share'])
    cool = (mc['dp_Pa'] + mc['desiccant_dp_Pa'] * desic_scale * mc['desiccant_hours']) / (mc['eta_fan'] * RHO_AIR * CP_AIR * mc['dT_K']) * load \
         + mc['pump_frac'] * load + mc['mech_hours'] * (1 - mech_cut) * load / mc['cop_mech'] + salt * load
    return 1 + dist + (cool + mc['misc']) / mc['eta_tx']
P0 = mc_pue(U(0.94, 0.99, N), 0.0, 1.0, 0.0)
P1 = mc_pue(U(0.975, 0.995, N), U(0.5, 0.9, N), U(0.5, 0.9, N), U(0.001, 0.003, N))
def summ(P): return dict(p05=g(np.percentile(P, 5)), p50=g(np.percentile(P, 50)), p95=g(np.percentile(P, 95)), mean=g(P.mean()),
    share_below_google_fleet_1p09=g((P < 1.09).mean()), share_below_google_best_1p04=g((P < 1.04).mean()), share_below_natick_1p07=g((P < 1.07).mean()),
    share_below_lefdal_1p08=g((P < 1.08).mean()), share_below_lefdal_1p15=g((P < 1.15).mean()))
D['monte_carlo_100000_before_same_draws'] = summ(P0)
D['monte_carlo_100000_after'] = summ(P1)
D['note_prior_run_MC'] = 'prior run used 200000 draws, P50 1.14987; the before column here is a fresh 100000-draw rerun of the same model'
# peak shaving and ERE (Green Grid: ERE = (total - reuse) / IT; reuse counts only outside the data-center control volume)
ere = {}
for k in ['best', 'mid', 'worst']:
    pu = D[k]['both']
    for reuse in [0.0, 0.1, 0.3, 0.5]:
        ere[f'{k} PUE {pu}, exported heat {reuse} of IT'] = g(pu - reuse)
D['ERE_MODELED (exported heat share ASSUMED)'] = ere
ps = {}
for peak in [1.3, 1.5]:
    for cap in [0.2, 0.3]:
        ps[f'peak/avg {peak}, store covers {cap} of avg'] = dict(grid_peak_over_avg=g(max(1.0, peak - cap)), peak_cut_share=g(min(cap, peak - 1.0) / peak))
D['041_peak_shave_DERIVED (load shape ASSUMED)'] = ps
D['bars_PUBLISHED'] = dict(google_fleet=1.09, google_best_campus=1.04, natick=1.07, lefdal=[1.08, 1.15])
D['gaps_to_bars_DERIVED'] = {f'{k} vs {bn}': g(D[k]['both'] - bv) for k in ['best', 'mid', 'worst'] for bn, bv in [('Google best 1.04', 1.04), ('Natick 1.07', 1.07), ('Google fleet 1.09', 1.09)]}
D['gaps_to_bars_DERIVED']['MC P50 after vs Google fleet 1.09'] = g(D['monte_carlo_100000_after']['p50'] - 1.09)
D['gaps_to_bars_DERIVED']['MC P50 after vs Natick 1.07'] = g(D['monte_carlo_100000_after']['p50'] - 1.07)
OUT['D_050'] = D

# ================= 3. 048 GEL COMPUTING + GEM PUBLIC =================
G = {}
# D1: transit-limited clock f ~ mu V / L^2 ; scale prior band by (mu ratio) / (L ratio)^2
d1 = {}
for lab, f0 in [('mid low 111.1111 kHz', 111111.1), ('mid high 11.1111 MHz', 11.1111e6)]:
    for mu_r in [1.0, 2.0, 5.0]:
        for L_r in [1.0, 0.5, 0.25]:
            f = f0 * mu_r / L_r ** 2
            d1[f'{lab}, mobility x{mu_r}, spacing x{L_r}'] = dict(f_Hz=g(f), vs_flexrv_60kHz_x=g(f / 60e3), with_20_stage_clock_x=g(f / 20 / 60e3))
G['D1_MODELED (mobility and spacing ratios ASSUMED; 60 kHz Flex-RV PUBLISHED)'] = d1
# D2: f_c = 1 / (2 pi Rs Cj); Cj backed out from prior 354.831 GHz at 100 ohm
Cj0 = 1 / (2 * math.pi * 100 * 354.831e9)
d2 = dict(Cj_backed_out_fF=g(Cj0 * 1e15))
for Rs in [100, 30, 10, 3, 1]:
    for cj_r in [1.0, 0.5, 0.25]:
        fc = 1 / (2 * math.pi * Rs * Cj0 * cj_r)
        d2[f'Rs {Rs} ohm, Cj x{cj_r}'] = dict(fc_GHz=g(fc / 1e9), vs_2THz=g(fc / 2e12))
d2['Rs needed for 2 THz at prior Cj (ohm)'] = g(1 / (2 * math.pi * 2e12 * Cj0))
G['D2_MODELED (RC cutoff only)'] = d2
# D3: f = KJ * IcRn, compared with 770 GHz
d3 = {}
for lab, v in [('prior 1 mV', 1.0), ('MgB2 4.2 K low 0.4 mV', 0.4), ('MgB2 4.2 K high 1.3 mV', 1.3), ('MgB2 50 mK 2.0 mV', 2.0),
               ('NbN Jc 3000 A/cm2 2.9 mV', 2.9), ('NbN Jc 1700 A/cm2 2.6 mV', 2.6), ('NbN Jc 614 A/cm2 3.8 mV', 3.8)]:
    f = KJ_GHz_per_mV * v
    d3[lab] = dict(f_GHz=g(f), vs_770GHz=g(f / 770.0))
G['D3_DERIVED (IcRn PUBLISHED: MgB2 Ueda et al. 0.4-1.3 mV at 4.2 K, 2.0 mV at 50 mK; NbN/AlN/NbN on Si 2.6-3.8 mV at 4.2 K)'] = d3
# cooling loop to cancel the 209.065x aerogel heating penalty
cool = dict(heat_share_loop_must_remove_to_match_heavy_carrier=g(1 - 1 / PRIOR['aerogel_ratio']))
for dT in [2.0, 5.0, 10.0]:
    mdot = 1.0 / (4186.0 * dT)
    cool[f'water loop per W at coolant rise {dT} K'] = dict(kg_per_s=g(mdot), mL_per_min=g(mdot / 1000.0 * 1e6 * 60))
G['D3_cooling_loop_DERIVED (water cp 4186 J/kgK ASSUMED handbook)'] = cool
# GEM (a) switch speed: diffusion time t = L^2 / D
gem_a = {}
for trig, Dv in [('thermal trigger, alpha 1.4e-7 m2/s', 1.4e-7), ('ionic trigger, D 1e-9 m2/s', 1e-9), ('ionic trigger, D 1e-10 m2/s', 1e-10)]:
    for L in [1e-3, 0.5e-3, 0.25e-3]:
        t = L * L / Dv
        gem_a[f'{trig}, skin {L*1e3:g} mm'] = dict(t_s=g(t), lift_vs_prior_0p069h=g(0.069 * 3600 / t))
G['GEM_a_skin_switch_time_MODELED (diffusivities ASSUMED)'] = gem_a
G['GEM_a_bars_PUBLISHED'] = dict(hokkaido_PAA_Ca='hardens 1800-fold when heated', high_entropy_PAA_Ca_AAm='760-fold storage modulus rise, recovery time 28 s (stiffening within seconds)',
    PNIPAm_ionogel='about 600 Pa to 85 MPa')
G['GEM_a_ionogel_swing_DERIVED'] = g(85e6 / 600)
# GEM (b) power body: battery LFP A123 2.5 Ah x 3.3 V / 76 g, 2600 W/kg; supercap BCAP3000 6.4 Wh/kg, 8.0 kW/kg (lower printed values)
E_b = 2.5 * 3.3 / 0.076; P_b = 2600.0; E_c = 6.4; P_c = 8000.0
gem_b = dict(A123_Wh_per_kg_DERIVED=g(E_b))
for x in [0.5, 0.8, 0.9]:
    for mc_ in [0.3, 0.5, 0.7]:
        E = mc_ * (x * E_b + (1 - x) * E_c); Pw = mc_ * (x * P_b + (1 - x) * P_c)
        gem_b[f'battery share {x}, cell mass share {mc_}'] = dict(Wh_per_kg=g(E), W_per_kg=g(Pw), vs_A123_energy=g(E / E_b), vs_A123_power=g(Pw / P_b))
G['GEM_b_power_body_MODELED (mass shares ASSUMED; gel carries no energy)'] = gem_b
# GEM (c) thermal ceiling: slab half-thickness L, k_gel 0.6 W/mK ASSUMED, allowed rise 35 K ASSUMED
k_gel, dTa = 0.6, 35.0
gem_c = {}
for L in [5e-3, 2e-3, 1e-3]:
    q_loop = 2 * k_gel * dTa / L ** 2
    for h in [5.0, 10.0, 25.0]:
        q_air = 1 / (L / h + L * L / (2 * k_gel)) * dTa  # surface film + conduction, per unit volume
        gem_c[f'half-thickness {L*1e3:g} mm, no loop h {h}'] = dict(W_per_cm3=g(q_air / 1e6))
    gem_c[f'half-thickness {L*1e3:g} mm, cooled walls (loop)'] = dict(W_per_cm3=g(q_loop / 1e6))
G['GEM_c_thermal_ceiling_MODELED'] = gem_c
OUT['G_048'] = G

# ================= 4. 044 GEL LIGHT GATE (public multi-stage / cavity-assisted) =================
L4 = {}
tau_g = PRIOR['g044_tau_ns']; tau_s = PRIOR['si3n4_tau_ns']
er1, il1 = 30.0, 1.3  # PUBLISHED: TFLN 30 dB extinction (Wang 2018); TFLN-on-Si3N4 switch 1.3 dB (listing, prior run)
cas = {}
for Nst in [1, 2, 3, 4, 6]:
    cas[f'N {Nst}'] = dict(extinction_dB=g(Nst * er1), insertion_loss_dB=g(Nst * il1), energy_through=g(10 ** (-Nst * il1 / 10)), hold_1_over_e_ns=g(tau_g),
        kept_during_N_switches_3p5ps=g(math.exp(-Nst * 0.0035 / tau_g)))
L4['cascade_MODELED (hold time does not lift with stage count: light decays with the same gel loss in every stage)'] = cas
hyb = {}
for Gam in [1.0, 0.3, 0.1, 0.03, 0.01, 0.001]:
    t = 1 / (Gam / tau_g + (1 - Gam) / tau_s)
    hyb[f'gel fill {Gam}'] = dict(hold_ns=g(t), lift_x=g(t / tau_g), kept_3p5ps=g(math.exp(-0.0035 / t)), switching_swing_share=g(Gam))
L4['cavity_assisted_hybrid_MODELED (gel as tunable cladding on a Si3N4 Q 4.22e8 ring; fill ASSUMED)'] = hyb
comp = {}
for r in [0.5, 0.9, 0.99]:
    comp[f'loss compensated {r}'] = dict(hold_ns=g(tau_g / (1 - r)))
L4['loss_compensated_loop_MODELED (in-loop gain share ASSUMED; adds noise not modeled)'] = comp
L4['gel_fill_needed_for_100ns_hold'] = g((1 / 100.0 - 1 / tau_s) / (1 / tau_g - 1 / tau_s))
L4['gel_fill_needed_for_1us_hold'] = 'not reachable: 1000 ns is above the 351.732 ns Si3N4 ring limit'
OUT['L_044'] = L4

# ================= 5. 049 UNIT ARRAYS & LIGHT SOURCE =================
U5 = {}
rec_new = 21.0; eta_new = 0.665; rec_old = 11.4; eta_old = 0.689
U5['bars_PUBLISHED'] = dict(ppc_2021='68.9 percent at 11.4 W/cm2', ppc_2024='21 W/cm2 at 66.5 percent (3J GaAs, 840-860 nm)',
    vcsel_array='231 W CW from about 5 x 5 mm chip; 3.5 kW/cm2 QCW peak', laser_wpe='76 percent at 10 C, 85 percent at -50 C')
U5['vcsel_cw_density_DERIVED_W_per_cm2'] = g(231.0 / 0.25)
U5['prior_flux_over_new_21_record'] = g(PRIOR['u049_flux_Wcm2'] / rec_new)
fl = {}
for lab, cr in [('tiled 4 emitters', 4), ('tiled 16 emitters', 16), ('micro-lens concentrator 20x', 20), ('micro-lens 66x', 66), ('direct facet', None)]:
    for eta_c in [0.8, 0.9, 0.95]:
        if cr is None:
            flux_in = 924.0 * eta_c
        else:
            flux_in = PRIOR['u049_flux_Wcm2'] * cr * eta_c
        flux_used = min(flux_in, rec_new / eta_new)  # optical in, capped at what the 21 W/cm2 converter takes
        fl[f'{lab}, coupling {eta_c}'] = dict(optical_in_W_per_cm2=g(flux_in), electric_out_W_per_cm2=g(min(flux_in * eta_new, rec_new)),
            vs_21_record=g(min(flux_in * eta_new, rec_new) / rec_new), converter_limited=bool(flux_in > rec_new / eta_new))
U5['flux_sweep_MODELED (converter at 66.5 percent; coupling ASSUMED)'] = fl
U5['concentration_needed_for_21_out_DERIVED'] = g(rec_new / eta_new / PRIOR['u049_flux_Wcm2'])
wpe = {}
for lw, lab in [(0.76, '10 C'), (0.85, '-50 C')]:
    for eta_c in [0.8, 0.9, 0.95]:
        for conv, cl in [(eta_old, '68.9'), (eta_new, '66.5')]:
            wpe[f'laser {lab} {lw}, coupling {eta_c}, converter {cl}'] = g(lw * eta_c * conv)
U5['link_efficiency_MODELED'] = wpe
cold = {}
for frac in [0.2, 0.3, 0.5]:
    cop = frac * 223.15 / (298.15 - 223.15)
    extra = (1 - 0.85) / cop
    cold[f'cooler at {frac} of Carnot'] = dict(cop=g(cop), extra_W_per_W_laser=g(extra), net_laser_wpe=g(0.85 / (1 + extra)), vs_10C_0p76=g(0.85 / (1 + extra) - 0.76))
U5['cooled_minus50C_net_MODELED (cooler share of Carnot ASSUMED)'] = cold
U5['converter_heat_at_21_W_per_cm2_DERIVED'] = g(rec_new / eta_new - rec_new)
OUT['U_049'] = U5

# ================= 6. 056 THERMAL SEEDING =================
S = {}
S['bars_PUBLISHED'] = dict(diamond_top=2200, PGS_top=1950, BAs_natural=1300, BAs_11_isotope=1500, BAs_10_isotope=1420, BAs_nat_same_study=1320)
bl = {}
for k_s in [1300, 1500]:
    for d_um in [10, 100, 1000]:
        for Rb in [1e-9, 1e-8, 3e-8]:
            k_eff = 1 / (1 / k_s + Rb / (d_um * 1e-6))
            bl[f'seed {k_s}, grain {d_um} um, boundary {Rb:g}'] = dict(k_eff=g(k_eff), vs_diamond_2200=g(k_eff / 2200))
S['grain_boundary_MODELED (grain size and boundary resistance ASSUMED)'] = bl
mix = {}
for k_s in [1300, 1500]:
    for phi in [0.3, 0.5, 0.7]:
        kpar = phi * 2200 + (1 - phi) * k_s
        kser = 1 / (phi / 2200 + (1 - phi) / k_s)
        mix[f'seed {k_s} + diamond share {phi}'] = dict(aligned_chain_upper=g(kpar), series_lower=g(kser))
S['blend_bounds_DERIVED'] = mix
# stack resistance per area: plate + TIM vs grown in place with bond
stk = {}
for t_mm in [0.3, 1.0]:
    t = t_mm * 1e-3
    for Rtim in [3e-6, 1e-5, 3e-5]:
        dia = t / 2200 + Rtim
        for k_s, Rbond in [(1300, 1e-8), (1500, 1e-8), (1300, 1e-7)]:
            sd = t / k_s + Rbond
            stk[f't {t_mm} mm, diamond + TIM {Rtim:g} vs seed {k_s} bond {Rbond:g}'] = dict(diamond_stack=g(dia), seed_stack=g(sd), seed_advantage_x=g(dia / sd))
    stk[f't {t_mm} mm, TIM break-even vs seed 1300 bond 1e-8'] = g(t * (1 / 1300 - 1 / 2200) + 1e-8)
    for k_s in [1300, 1500]:
        dia_b = t / 2200 + 1e-8; sd_b = t / k_s + 1e-8
        stk[f't {t_mm} mm, diamond bonded 1e-08 (solder or grown) vs seed {k_s} bond 1e-08'] = dict(diamond_stack=g(dia_b), seed_stack=g(sd_b), seed_advantage_x=g(dia_b / sd_b))
S['stack_m2K_per_W_MODELED (TIM and bond resistances ASSUMED)'] = stk
S['cost_breakeven_DERIVED'] = dict(seed1300_cost_share_of_diamond_for_equal_cost_per_conductivity=g(1300 / 2200), seed1500=g(1500 / 2200))
S['spreading_drop_vs_copper_DERIVED'] = {f'k {k}': g(PRIOR['s056']['copper_used'] / k) for k in [1300, 1500, 1950, 2200]}
OUT['S_056'] = S

with open(os.path.join(R, 'upgrade_results_dec11.json'), 'w') as fh:
    json.dump(OUT, fh, indent=1)
print('wrote', os.path.join(R, 'upgrade_results_dec11.json'))
