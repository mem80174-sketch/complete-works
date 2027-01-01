#!/usr/bin/env python3
# public_all_against_all_overhaul.py - ALL-AGAINST-ALL-OVERHAUL-DEC11 (public families only)
# . Simulation and math only: no packet, spec, filing card, claim file or PDF is edited.
# No claim text. Nothing built, bench-tested, filed, sent or posted.
# Tags: PUBLISHED = figure printed by a named source (copied as printed from the prior Dec 11 public runs),
#       DERIVED = arithmetic on published or textbook relations, MODELED = output of this script,
#       ASSUMED = input chosen for a sweep. Every value in the JSON carries one tag.
# Deterministic: fixed seeds, no clock, no set ordering, sorted JSON keys. Full float precision in the JSON.
# Run: python3 sims/public_all_against_all_overhaul.py   (numpy only)
import json, math, os, sys, hashlib, itertools
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.normpath(os.path.join(HERE, '..', 'results'))
SEED = 20261211
PHI = (1.0 + math.sqrt(5.0)) / 2.0
GA = math.pi * (3.0 - math.sqrt(5.0))
C0 = 299792458.0; H_PL = 6.62607015e-34; G0 = 9.80665

def num(x):
    if x is None or isinstance(x, (bool, str)): return x
    if isinstance(x, np.integer): return int(x)
    if isinstance(x, int): return x
    return float(x)
def V(x, tag, note=None):
    d = {'value': num(x), 'tag': tag}
    if note: d['note'] = note
    return d
OUT = {}

# ---------------------------------------------------------------- sequences
def logistic(n, x0, r=3.99):
    a = np.empty(n); x = x0
    for i in range(n):
        x = r * x * (1.0 - x); a[i] = x
    return a
def tent(n, x0, mu=1.999):
    a = np.empty(n); x = x0
    for i in range(n):
        x = mu * min(x, 1.0 - x); a[i] = x
    return a
def uniformize(a):  # arcsine invariant density of the logistic map mapped to near-uniform
    return (2.0 / math.pi) * np.arcsin(np.sqrt(np.clip(a, 0.0, 1.0)))
def halton(n, b):
    out = np.empty(n)
    for i in range(n):
        f, r, k = 1.0, 0.0, i + 1
        while k > 0:
            f /= b; r += f * (k % b); k //= b
        out[i] = r
    return out
def rseq(n, d):  # Roberts R_d low-discrepancy sequence; d = 1 is the golden ratio sequence
    g = 2.0
    for _ in range(80): g = (1.0 + g) ** (1.0 / (d + 1))
    alpha = np.array([(1.0 / g) ** (j + 1) for j in range(d)])
    i = np.arange(1, n + 1)[:, None]
    return np.mod(0.5 + alpha[None, :] * i, 1.0)
X0_LOG = [0.1, 0.17, 0.24, 0.31]; X0_TENT = [0.2718281828, 0.3218281828, 0.3718281828, 0.4218281828]
def sampler(method, n, d, k=0):
    if method == 'grid':
        m = int(round(n ** (1.0 / d))); ax = (np.arange(m) + 0.5) / m
        mesh = np.meshgrid(*([ax] * d), indexing='ij')
        return np.stack([g.ravel() for g in mesh], axis=1)
    if method == 'random': return np.random.default_rng(SEED + 101 * k + d).random((n, d))
    if method == 'logistic_raw': return np.stack([logistic(n, X0_LOG[j]) for j in range(d)], 1)
    if method == 'logistic_uniformized': return np.stack([uniformize(logistic(n, X0_LOG[j])) for j in range(d)], 1)
    if method == 'tent': return np.stack([tent(n, X0_TENT[j]) for j in range(d)], 1)
    if method == 'golden_R_sequence': return rseq(n, d)
    if method == 'halton': return np.stack([halton(n, [2, 3, 5, 7][j]) for j in range(d)], 1)
    raise ValueError(method)
METHODS = ['grid', 'random', 'logistic_raw', 'logistic_uniformized', 'tent', 'golden_R_sequence', 'halton']

# ================================================================ M1 geometry: point sets on a disk and a sphere
def disk_sets(N):
    i = np.arange(N); S = {}
    r = np.sqrt((i + 0.5) / N); th = i * GA
    S['golden_angle_sunflower'] = np.c_[r * np.cos(th), r * np.sin(th)]
    def fu(u, v): rr = np.sqrt(u); tt = 2 * math.pi * v; return np.c_[rr * np.cos(tt), rr * np.sin(tt)]
    rng = np.random.default_rng(SEED)
    S['random'] = fu(rng.random(N), rng.random(N))
    S['logistic_raw'] = fu(logistic(N, 0.1), logistic(N, 0.17))
    S['logistic_uniformized'] = fu(uniformize(logistic(N, 0.1)), uniformize(logistic(N, 0.17)))
    S['tent'] = fu(tent(N, X0_TENT[0]), tent(N, X0_TENT[1]))
    S['halton'] = fu(halton(N, 2), halton(N, 3))
    best = None
    for s in np.linspace(0.05, 0.4, 3501):
        m = int(math.floor(1.0 / s)); ax = s * np.arange(-m, m + 1)
        X, Y = np.meshgrid(ax, ax); P = np.c_[X.ravel(), Y.ravel()]; P = P[(P ** 2).sum(1) <= 1.0 + 1e-12]
        if best is None or abs(len(P) - N) < abs(len(best) - N): best = P
    S['square_grid_clipped'] = best
    return S
def cover_pack(P, T):
    d2 = ((T[:, None, :] - P[None, :, :]) ** 2).sum(-1)
    h = math.sqrt(float(d2.min(1).max()))
    pd = ((P[:, None, :] - P[None, :, :]) ** 2).sum(-1); np.fill_diagonal(pd, np.inf)
    sep = math.sqrt(float(pd.min())); n = len(P)
    return dict(n=V(n, 'MODELED'), covering_radius=V(h, 'MODELED'), min_separation=V(sep, 'MODELED'),
                covering_x_sqrt_n=V(h * math.sqrt(n), 'MODELED'), separation_x_sqrt_n=V(sep * math.sqrt(n), 'MODELED'))
ax = np.linspace(-1, 1, 201); X, Y = np.meshgrid(ax, ax); TD = np.c_[X.ravel(), Y.ravel()]; TD = TD[(TD ** 2).sum(1) <= 1.0]
M1 = {'disk_N_ASSUMED': V(89, 'ASSUMED', 'Fibonacci number of points'), 'disk_test_points': V(len(TD), 'ASSUMED'), 'disk': {}}
DS = disk_sets(89)
for k in sorted(DS): M1['disk'][k] = cover_pack(DS[k], TD)
def sphere_sets(N):
    i = np.arange(N); S = {}
    z = 1 - (2 * i + 1) / N; th = i * GA; rr = np.sqrt(1 - z * z)
    S['fibonacci_sphere'] = np.c_[rr * np.cos(th), rr * np.sin(th), z]
    def fu(u, v): zz = 2 * u - 1; tt = 2 * math.pi * v; q = np.sqrt(1 - zz * zz); return np.c_[q * np.cos(tt), q * np.sin(tt), zz]
    rng = np.random.default_rng(SEED + 7)
    S['random'] = fu(rng.random(N), rng.random(N))
    S['logistic_raw'] = fu(logistic(N, 0.1), logistic(N, 0.17))
    S['logistic_uniformized'] = fu(uniformize(logistic(N, 0.1)), uniformize(logistic(N, 0.17)))
    rows, cols = 7, 13; P = []
    for a in range(rows):
        lat = (a + 0.5) / rows * math.pi
        for b in range(cols):
            lon = 2 * math.pi * b / cols; P.append([math.sin(lat) * math.cos(lon), math.sin(lat) * math.sin(lon), math.cos(lat)])
    S['lat_long_grid_7x13'] = np.array(P)
    return S
rng_dirs = np.random.default_rng(SEED + 11)
TS_ = rng_dirs.normal(size=(50000, 3)); TS_ /= np.linalg.norm(TS_, axis=1)[:, None]
M1['sphere'] = {}
for k, P in sorted(sphere_sets(89).items()):
    ang = np.arccos(np.clip(TS_ @ P.T, -1, 1)).min(1).max()
    dd = np.arccos(np.clip(P @ P.T, -1, 1)); np.fill_diagonal(dd, np.inf)
    M1['sphere'][k] = dict(n=V(len(P), 'MODELED'), covering_angle_rad=V(ang, 'MODELED'), covering_angle_x_sqrt_n=V(ang * math.sqrt(len(P)), 'MODELED'),
                          min_separation_rad=V(float(dd.min()), 'MODELED'))
# radial multi-cone ring: union share of the sphere reached by k cone tips (uncapped tips; a capped diamond has 0 tips)
CONE_HALF = math.radians(15.0)
M1['cone_ring'] = {'tip_half_angle_plus_tilt_deg_ASSUMED': V(15.0, 'ASSUMED', '5 deg tip field plus 10 deg tilt'),
                   'single_cap_share_DERIVED': V((1 - math.cos(CONE_HALF)) / 2, 'DERIVED'), 'rows': {}}
TC = np.random.default_rng(SEED + 13).normal(size=(200000, 3)); TC /= np.linalg.norm(TC, axis=1)[:, None]
for kk in [1, 2, 3, 5, 7, 8, 13]:
    row = {}
    i = np.arange(kk)
    pl = {}
    z = 1 - (2 * i + 1) / kk; th = i * GA; rr = np.sqrt(1 - z * z); pl['fibonacci_spread'] = np.c_[rr * np.cos(th), rr * np.sin(th), z]
    a = 2 * math.pi * i / kk; pl['equatorial_ring_even'] = np.c_[np.cos(a), np.sin(a), 0 * a]
    a = i * GA; pl['equatorial_ring_golden_angle'] = np.c_[np.cos(a), np.sin(a), 0 * a]
    for nm in sorted(pl):
        share = float((np.arccos(np.clip(TC @ pl[nm].T, -1, 1)).min(1) <= CONE_HALF).mean())
        row[nm] = V(share, 'MODELED')
    row['no_overlap_upper_bound'] = V(min(1.0, kk * (1 - math.cos(CONE_HALF)) / 2), 'DERIVED')
    M1['cone_ring']['rows'][str(kk)] = row
OUT['M1_geometry_point_sets'] = M1

# ================================================================ M2 chaos vs grid vs golden search at equal budget
def rastrigin(Z): return 10 * Z.shape[1] + (Z ** 2 - 10 * np.cos(2 * math.pi * Z)).sum(1)
def ackley(Z):
    d = Z.shape[1]
    return -20 * np.exp(-0.2 * np.sqrt((Z ** 2).sum(1) / d)) - np.exp(np.cos(2 * math.pi * Z).sum(1) / d) + 20 + math.e
M2 = {}
for d, n in [(2, 625), (4, 1296)]:
    shifts = np.random.default_rng(SEED + 17 + d).uniform(0.2, 0.8, size=(16, d))
    res = {}
    for meth in METHODS:
        vals = {'rastrigin': [], 'ackley': []}
        for k in range(16):
            P = sampler(meth, n, d, k); Z = (P - shifts[k]) * 10.24
            vals['rastrigin'].append(float(rastrigin(Z).min())); vals['ackley'].append(float(ackley(Z / 10.24 * 65.536).min()))
        res[meth] = {f: V(float(np.mean(vals[f])), 'MODELED') for f in vals}
    M2[f'd{d}_budget{n}'] = res
    for f in ['rastrigin', 'ackley']:
        order = sorted(METHODS, key=lambda m: (res[m][f]['value'], m))
        M2[f'd{d}_budget{n}'][f'rank_{f}'] = order
M2['note'] = 'mean best value over 16 shifted copies (lower is better); logistic r 3.99 and tent mu 1.999 [ASSUMED]'
OUT['M2_search_methods'] = M2

# ================================================================ M3 golden-ratio multiscale: harmonic coincidences and branching
def coincidence_fraction(freqs, tol=0.005, mmax=6):
    fr = sorted(freqs); hits = 0; tot = 0
    simple = sorted(set([m / q for m in range(1, mmax + 1) for q in range(1, mmax + 1) if m > q]))
    for a in range(len(fr)):
        for b in range(a + 1, len(fr)):
            r = fr[b] / fr[a]; tot += 1
            if any(abs(r / s - 1) <= tol for s in simple): hits += 1
    return hits / tot if tot else 0.0
OUT['M3_multiscale'] = {}
# ================================================================ M4 Da Vinci non-crossing double helix
def helix_min_sep(R, P):
    u = np.linspace(-8 * math.pi, 8 * math.pi, 400001)
    d = np.sqrt(2 * R * R * (1 + np.cos(u)) + (P * u / (2 * math.pi)) ** 2)
    return float(d.min())
M4 = {'radius_R_ASSUMED': V(1.0, 'ASSUMED'), 'phase_offset_rad_DERIVED': V(math.pi, 'DERIVED'), 'rows': {}}
for pr in [1, 2, 3, 4, 6, 8]:
    s = helix_min_sep(1.0, float(pr))
    M4['rows'][f'P_over_R_{pr}'] = dict(min_separation_over_R=V(s, 'MODELED'), path_per_turn_over_R=V(math.hypot(2 * math.pi, pr), 'DERIVED'),
        grade_angle_deg=V(math.degrees(math.atan(pr / (2 * math.pi))), 'DERIVED'), tan_grade=V(pr / (2 * math.pi), 'DERIVED'))
M4['design_rule'] = 'paths never cross; full 2R spacing needs pitch at or above 4R (below that the nearest approach is P/2 on the next half turn)'
def eps_counter(N): return N / (1 + N)
def eps_parallel(N): return (1 - math.exp(-2 * N)) / 2
def eps_cross(N): return 1 - math.exp((N ** 0.22) * (math.exp(-N ** 0.78) - 1))
M4['exchanger_effectiveness_Cr1'] = {f'NTU_{N}': dict(parallel=V(eps_parallel(N), 'DERIVED'), crossflow_unmixed=V(eps_cross(N), 'DERIVED'),
                                      counterflow_double_helix=V(eps_counter(N), 'DERIVED')) for N in [1, 2, 3, 4, 6]}
OUT['M4_double_helix'] = M4

# ================================================================ M5 reliability: 3+3 dual triad
LAM = 1e-5; TMIS = 5 * 8766.0; MU = 1 / 24.0; COV = 0.99
def r_t(t): return np.exp(-LAM * t)
def k_of_n(r, k, n): return sum(math.comb(n, i) * r ** i * (1 - r) ** (n - i) for i in range(k, n + 1))
tt = np.linspace(0, 40 / LAM, 400001); rr = r_t(tt)
tmr = 3 * rr ** 2 - 2 * rr ** 3
dual = tmr + COV * (1 - tmr) * tmr
def mttf(R): return float(np.trapezoid(R, tt))
r5 = math.exp(-LAM * TMIS); tmr5 = 3 * r5 ** 2 - 2 * r5 ** 3
M5 = dict(lambda_per_h=V(LAM, 'ASSUMED'), mission_h=V(TMIS, 'DERIVED', '5 years of 8766 h'), switch_coverage=V(COV, 'ASSUMED'), repair_rate_per_h=V(MU, 'ASSUMED'),
    R_mission=dict(simplex=V(r5, 'DERIVED'), tmr_2_of_3=V(tmr5, 'DERIVED'), dual_triad_3plus3=V(tmr5 + COV * (1 - tmr5) * tmr5, 'DERIVED'),
                   four_of_six=V(k_of_n(r5, 4, 6), 'DERIVED'), two_of_six=V(k_of_n(r5, 2, 6), 'DERIVED')),
    MTTF_h=dict(simplex=V(mttf(rr), 'MODELED'), tmr_2_of_3=V(mttf(tmr), 'MODELED'), dual_triad_3plus3=V(mttf(dual), 'MODELED'),
                tmr_closed_form=V(5 / (6 * LAM), 'DERIVED'), tmr_with_repair_closed_form=V((5 * LAM + MU) / (6 * LAM * LAM), 'DERIVED')))
M5['MTTF_ratio_vs_simplex'] = {k: V(M5['MTTF_h'][k]['value'] / M5['MTTF_h']['simplex']['value'], 'MODELED') for k in ['tmr_2_of_3', 'dual_triad_3plus3', 'tmr_with_repair_closed_form']}
OUT['M5_reliability_3plus3'] = M5

# ================================================================ M6 size-band filters + multi-parameter observer
rng = np.random.default_rng(SEED + 23)
NL = 200000
leg = np.c_[rng.normal(1.0, 0.05, NL), rng.normal(10.0, 0.5, NL), rng.normal(100.0, 2.0, NL)]
mu_ = np.array([1.0, 10.0, 100.0]); sd_ = np.array([0.05, 0.5, 2.0])
NA = 200000; kind = np.arange(NA) % 4
att = np.c_[rng.normal(1.0, 0.05, NA), rng.normal(10.0, 0.5, NA), rng.normal(100.0, 2.0, NA)]
att[kind == 0, 0] = rng.uniform(0.5, 3.0, (kind == 0).sum())
att[kind == 1, 1] = rng.uniform(1.0, 40.0, (kind == 1).sum())
att[kind == 2, 2] = rng.uniform(50.0, 200.0, (kind == 2).sum())
att[kind == 3] = mu_ + sd_ * rng.uniform(-2.0, 2.0, ((kind == 3).sum(), 3))
def flag_box(Xa, k, cols): return (np.abs((Xa[:, cols] - mu_[cols]) / sd_[cols]) > k).any(1)
def flag_maha(Xa, thr): return (((Xa - mu_) / sd_) ** 2).sum(1) > thr
M6 = {'legit_pulses': V(NL, 'ASSUMED'), 'attack_pulses': V(NA, 'ASSUMED'), 'attack_mix_ASSUMED': 'quarter amplitude glitches, quarter width glitches, quarter frequency glitches, quarter stealth inside 2 sigma', 'filters': {}}
fa_box3 = float(flag_box(leg, 3.0, [0, 1, 2]).mean())
lv = np.sort((((leg - mu_) / sd_) ** 2).sum(1)); thr = float(lv[int(math.ceil((1 - fa_box3) * NL)) - 1])
for nm, f in [('amplitude_only_3sigma', lambda Xa: flag_box(Xa, 3.0, [0])), ('three_band_box_3sigma', lambda Xa: flag_box(Xa, 3.0, [0, 1, 2])),
              ('joint_observer_equal_false_alarm', lambda Xa: flag_maha(Xa, thr))]:
    fa = float(f(leg).mean()); ca = f(att)
    M6['filters'][nm] = dict(false_alarm_per_pulse=V(fa, 'MODELED'), caught_all=V(float(ca.mean()), 'MODELED'),
        caught_non_stealth=V(float(ca[kind != 3].mean()), 'MODELED'), caught_stealth=V(float(ca[kind == 3].mean()), 'MODELED'))
M6['three_band_false_alarm_closed_form'] = V(1 - (1 - math.erfc(3 / math.sqrt(2))) ** 3, 'DERIVED')
OUT['M6_size_band_filters'] = M6

# ================================================================ M7 random quick checks, chaos timing, 2-up / 1-down
TCK = 100.0; HOR = 2.0e6
rq = np.random.default_rng(SEED + 29)
sched = {}
sched['periodic'] = np.arange(37.0, HOR, TCK)
sched['poisson_keyed_random'] = np.cumsum(rq.exponential(TCK, int(HOR / TCK * 1.2))); sched['poisson_keyed_random'] = sched['poisson_keyed_random'][sched['poisson_keyed_random'] < HOR]
lg = logistic(int(HOR / TCK) + 10, 0.1234567); iv = lg / lg.mean() * TCK; sched['logistic_chaos_intervals'] = np.cumsum(iv); sched['logistic_chaos_intervals'] = sched['logistic_chaos_intervals'][sched['logistic_chaos_intervals'] < HOR]
ii = np.arange(int(HOR / TCK)); sched['golden_kronecker'] = np.sort(TCK * (ii + np.mod(ii / PHI, 1.0)))
starts = np.random.default_rng(SEED + 31).uniform(0, HOR - 200, 100000)
M7 = {'mean_interval': V(TCK, 'ASSUMED'), 'horizon': V(HOR, 'ASSUMED'), 'schedules': {}}
for nm in sorted(sched):
    s = sched[nm]; gaps = np.diff(s); row = {'checks': V(len(s), 'MODELED'), 'max_gap': V(float(gaps.max()), 'MODELED'), 'distinct_gaps_rounded_1e6': V(len(np.unique(np.round(gaps, 6))), 'MODELED')}
    for w in [10, 25, 50, 100]:
        j = np.searchsorted(s, starts); nxt = np.where(j < len(s), s[np.minimum(j, len(s) - 1)], np.inf)
        row[f'evade_uninformed_w{w}'] = V(float((nxt > starts + w).mean()), 'MODELED')
        row[f'evade_informed_w{w}'] = V(1.0 if gaps.max() >= w else 0.0, 'MODELED')
    M7['schedules'][nm] = row
M7['note'] = 'informed means the schedule (or the chaos map and its state) is known; a chaos map with a known state is fully predictable, so the timing state must stay keyed and hidden'
def campaign(adaptive, p_fixed=None, H=200000, w=25, A=1000, Lmax=6):
    u = np.random.default_rng(SEED + 37).random(H); L = 0; checks = 0; caught = 0; att_n = 0; in_att = False; hit = False
    for t in range(H):
        ph = (t - 500) % A
        if t >= 500 and ph == 0: in_att = True; hit = False; att_n += 1
        p = (min(1.0, (1 / TCK) * PHI ** L) if adaptive else p_fixed)
        chk = u[t] < p
        if chk:
            checks += 1
            if in_att:
                hit = True
                if adaptive: L = min(Lmax, L + 2)
            elif adaptive: L = max(0, L - 1)
        if in_att and ph == w - 1:
            in_att = False; caught += 1 if hit else 0
    return checks, caught, att_n
ca, cc, an = campaign(True)
cf, ccf, anf = campaign(False, p_fixed=ca / 200000.0)
M7['two_up_one_down'] = dict(adaptive_checks=V(ca, 'MODELED'), adaptive_attempts_caught_share=V(cc / an, 'MODELED'),
    fixed_rate_same_checks=V(cf, 'MODELED'), fixed_attempts_caught_share=V(ccf / anf, 'MODELED'), attempts=V(an, 'MODELED'),
    rate_step_ASSUMED=V(PHI, 'ASSUMED', 'rate multiplied by phi per level; anomaly +2 levels, clean check -1 level, max level 6'))
OUT['M7_quick_checks'] = M7

# ================================================================ M8 dither, noise masking, A/B firmware
M8 = {}
M8['laser_fault_dither'] = {f'A_um_{A}': V(min(1.0, (0.5 / A) ** 2), 'DERIVED') for A in [1, 2, 5, 10]}
M8['laser_fault_dither_note'] = 'hit chance of a 1 um [ASSUMED] attack spot under uniform random dither over a disk of radius A'
M8['adc_dither_enob_gain_bits'] = {f'N_{n}': V(0.5 * math.log2(n), 'DERIVED') for n in [4, 16, 64, 256]}
M8['speckle_contrast_vs_patterns'] = {f'M_{m}': V(1 / math.sqrt(m), 'DERIVED') for m in [1, 4, 16, 64]}
def anc_db(a, phi_deg): return -10 * math.log10(1 + a * a - 2 * a * math.cos(math.radians(phi_deg)))
M8['anc_attenuation_dB'] = {f'a{a}_phi{p}deg': V(anc_db(a, p), 'DERIVED') for a in [0.9, 0.95, 0.99] for p in [1, 5, 10]}
SNR0 = 100.0
M8['masking_leak_capacity_ratio'] = {f'mask_over_noise_{m}': V(math.log2(1 + SNR0 / (1 + m)) / math.log2(1 + SNR0), 'DERIVED') for m in [1, 10, 100, 1000, 10000]}
M8['masking_note'] = 'eavesdropper SNR 100 [ASSUMED]; leak never reaches zero, and an eavesdropper averaging K samples of stationary masking regains SNR by K, so masking must be non-stationary and keyed'
UPD = 12; PF = 0.01
def avail(t_h): return 1 - UPD * PF * t_h / 8766.0
M8['firmware'] = dict(updates_per_year=V(UPD, 'ASSUMED'), fail_share_per_update=V(PF, 'ASSUMED'),
    downtime_h=dict(ab_rollback=V(60 / 3600.0, 'ASSUMED'), reflash_local=V(4.0, 'ASSUMED'), reflash_remote_site_visit=V(48.0, 'ASSUMED')),
    availability=dict(ab_rollback=V(avail(60 / 3600.0), 'DERIVED'), reflash_local=V(avail(4.0), 'DERIVED'), reflash_remote=V(avail(48.0), 'DERIVED')),
    downtime_ratio_local_over_ab=V(4.0 / (60 / 3600.0), 'DERIVED'), downtime_ratio_remote_over_ab=V(48.0 / (60 / 3600.0), 'DERIVED'))
OUT['M8_dither_masking_firmware'] = M8

# ================================================================ family framework
FAM = {}
def run_family(fid, spec):
    groups = spec['groups']; names = [g[0] for g in groups]
    base_cfg = {g[0]: g[2][0] for g in groups}
    bval, bfeas, bext = spec['eval'](base_cfg)
    hb = spec['higher_better']
    def gain(v): return (v / bval) if hb else (bval / v)
    rows = []
    for c in itertools.product(*[g[2] for g in groups]):
        cfg = dict(zip(names, c)); v, f, ext = spec['eval'](cfg)
        nchg = sum(1 for k in names if cfg[k] != base_cfg[k])
        rows.append((cfg, v, f, ext, nchg))
    feas = [r for r in rows if r[2]]
    key = (lambda r: (-r[1], r[4], json.dumps(r[0], sort_keys=True))) if hb else (lambda r: (r[1], r[4], json.dumps(r[0], sort_keys=True)))
    feas.sort(key=key); best = feas[0]
    bg = gain(best[1])
    lean = sorted([r for r in feas if (gain(r[1]) - 1) >= 0.99 * (bg - 1) - 1e-15], key=lambda r: (r[4], key(r)))[0] if bg > 1 else best
    singles = {}
    for g in groups:
        opts = []
        for ch in g[2][1:]:
            cfg = dict(base_cfg); cfg[g[0]] = ch; v, f, _ = spec['eval'](cfg)
            if f: opts.append((v, ch))
        if opts:
            v, ch = (max(opts) if hb else min(opts))
            singles[g[0]] = dict(mechanism=g[1], best_choice=ch, value=V(v, 'MODELED'), gain=V(gain(v), 'MODELED'),
                                 all_choices={c2: dict(value=V(v2, 'MODELED'), gain=V(gain(v2), 'MODELED')) for v2, c2 in opts})
        else:
            singles[g[0]] = dict(mechanism=g[1], best_choice=None, value=None, gain=V(1.0, 'MODELED', 'no feasible alternative'))
    lim = spec['limit']
    out = dict(title=spec['title'], metric=spec['metric'], unit=spec['unit'], higher_better=hb,
        baseline=dict(config=base_cfg, value=V(bval, spec.get('base_tag', 'MODELED')), feasible=bool(bfeas), source=spec['base_source'], extras=bext),
        best=dict(config=best[0], value=V(best[1], 'MODELED'), gain=V(bg, 'MODELED'), changes=best[4], extras=best[3]),
        lean=dict(config=lean[0], value=V(lean[1], 'MODELED'), gain=V(gain(lean[1]), 'MODELED'), changes=lean[4]),
        single_lever=singles, combos_tested=V(len(rows), 'MODELED'), combos_feasible=V(len(feas), 'MODELED'),
        limit=lim, groups=[dict(group=g[0], mechanism=g[1], choices=g[2]) for g in groups],
        notes=spec.get('notes', []), secondary=spec.get('secondary', {}))
    if lim and isinstance(lim.get('value'), float) and lim['value'] != 0:
        out['best_vs_limit'] = V((best[1] / lim['value']) if hb else (lim['value'] / best[1]), 'MODELED', 'share of the limit reached (1.0 means equal)')
    out['leftovers'] = spec['leftovers'](out) if 'leftovers' in spec else []
    FAM[fid] = out

# ---------------- 039 duct heat recovery
C39 = 0.02; FOUL = 0.2
def tune_ntu(method, f, eps):
    obj = lambda N: eps(f * N) - C39 * N
    if method == 'fixed_NTU_2': return 2.0, obj(2.0)
    lo, hi = 0.5, 10.0
    if method == 'grid_16': pts = np.linspace(lo, hi, 16)
    elif method == 'logistic_uniformized_16': pts = lo + (hi - lo) * uniformize(logistic(16, 0.1))
    elif method == 'golden_section_16':
        a, b = lo, hi; ir = 1 / PHI; c = b - ir * (b - a); d = a + ir * (b - a); fc, fd = obj(c), obj(d); pts = [c, d]
        for _ in range(14):
            if fc > fd: b, d, fd = d, c, fc; c = b - ir * (b - a); fc = obj(c); pts.append(c)
            else: a, c, fc = c, d, fd; d = a + ir * (b - a); fd = obj(d); pts.append(d)
    vals = [(obj(N), N) for N in pts]; v, N = max(vals); return N, v
def ev039(c):
    f = 1 / (1 - FOUL / 2) if c['dither'] == 'piezo_micro_dither' else 1.0
    eps = eps_counter if c['flow'] == 'double_helix_counterflow' else eps_cross
    N, v = tune_ntu(c['tuning'], f, eps)
    return v, True, dict(NTU_area=V(N, 'MODELED'), effectiveness=V(eps(f * N), 'MODELED'))
fc = 1 / (1 - FOUL / 2); Nst = (math.sqrt(fc / C39) - 1) / fc
run_family('039', dict(title='039 (PN-9C) beyond drying: duct waste-heat recovery', metric='net recovered share of duct heat (effectiveness minus fan cost per NTU)', unit='share',
    higher_better=True, base_source='this run: crossflow exchanger at NTU 2 [ASSUMED]; fan cost 0.02 per NTU and fouling 0.2 of 1/U [ASSUMED]',
    groups=[('flow', 'da_vinci_double_helix', ['crossflow', 'double_helix_counterflow']), ('dither', 'piezo_micro_dither', ['none', 'piezo_micro_dither']),
            ('tuning', 'logistic_tent_chaos_tuning', ['fixed_NTU_2', 'grid_16', 'logistic_uniformized_16', 'golden_section_16'])],
    eval=ev039, limit=dict(value=eps_counter(fc * Nst) - C39 * Nst, tag='DERIVED', basis='analytic optimum of the counterflow model with dither; effectiveness 1.0 and Carnot 0.6936 at 973.15 K [PUBLISHED, prior run] bound the exergy'),
    leftovers=lambda o: [dict(item='best vs analytic optimum', gap=V(o['limit']['value'] - o['best']['value']['value'], 'MODELED')),
                         dict(item='fouling cut by dither is an assumption; no field figure opened', gap=V(FOUL / 2, 'ASSUMED'))]))

# ---------------- 040 multi-lane branching
def branch_R(k, n=6):
    a = sum((1 / (2 * k ** 4)) ** j for j in range(n + 1)); b = sum((2 * k * k) ** j for j in range(n + 1)); return a * b * b
KS = {'area_preserving_k_2^-1/2': 2 ** -0.5, 'no_taper_k_1': 1.0, 'golden_inverse_k_1/phi': 1 / PHI, 'golden_root_k_phi^-1/2': PHI ** -0.5, 'murray_k_2^-1/3': 2 ** (-1 / 3)}
RB = branch_R(2 ** -0.5)
def ev040(c):
    v = branch_R(KS[c['taper']]) / RB
    leak = 0.1 if c['supply_return'] == 'double_helix' else 1.0
    return v, True, dict(supply_return_heat_leak_relative=V(leak, 'MODELED'))
run_family('040', dict(title='040 (#386) multi-lane flow network', metric='pumping power at equal flow and equal channel volume, relative to the area-preserving split', unit='ratio',
    higher_better=False, base_source='this run: 6-generation binary split, equal segment lengths [ASSUMED], area-preserving taper as baseline [ASSUMED]',
    groups=[('taper', 'golden_ratio_multiscale', list(KS.keys())), ('supply_return', 'da_vinci_double_helix', ['side_by_side', 'double_helix'])],
    eval=ev040, limit=dict(value=branch_R(2 ** (-1 / 3)) / RB, tag='DERIVED', basis='Murray cube law is the exact minimum of this cost model (Lagrange result)'),
    secondary=dict(heat_leak_note='double-helix supply and return at pitch 4R sit 2R apart vs a 0.2R [ASSUMED] shared wall: conduction leak 0.1 of side-by-side [MODELED]'),
    leftovers=lambda o: [dict(item='golden root taper phi^-1/2 vs Murray 2^-1/3', gap=V(2 ** (-1 / 3) - PHI ** -0.5, 'DERIVED'),
                              pump_gap=V(branch_R(PHI ** -0.5) / RB - branch_R(2 ** (-1 / 3)) / RB, 'MODELED'))]))

# ---------------- 041 hybrid store split tuning
DT = 0.1; tl = np.arange(0, 3600, DT); LOAD = 1.0 + 4.0 * ((tl % 60.0) < 10.0); EMAX = 20.0
_c41 = {}
def split41(tau):
    if tau in _c41: return _c41[tau]
    a = DT / (tau + DT); ib = np.empty_like(LOAD); y = float(LOAD.mean())
    for i in range(len(LOAD)): y += a * (LOAD[i] - y); ib[i] = y
    e = np.cumsum((LOAD - ib) * DT); E = float(e[len(e) // 2:].max() - e[len(e) // 2:].min())
    heat = float((ib ** 2).mean() / (LOAD ** 2).mean()); _c41[tau] = (heat, E); return heat, E
def obj41(lt):
    h, E = split41(float(math.exp(lt))); return h + (10.0 * (E - EMAX) if E > EMAX else 0.0)
def tune41(m):
    lo, hi = math.log(1.0), math.log(300.0)
    if m == 'fixed_tau_2s': pts = [math.log(2.0)]
    elif m == 'grid_12': pts = list(np.linspace(lo, hi, 12))
    elif m == 'logistic_uniformized_12': pts = list(lo + (hi - lo) * uniformize(logistic(12, 0.1)))
    else:
        a, b = lo, hi; ir = 1 / PHI; c = b - ir * (b - a); d = a + ir * (b - a); fc_, fd_ = obj41(c), obj41(d); pts = [c, d]
        for _ in range(10):
            if fc_ < fd_: b, d, fd_ = d, c, fc_; c = b - ir * (b - a); fc_ = obj41(c); pts.append(c)
            else: a, c, fc_ = c, d, fd_; d = a + ir * (b - a); fd_ = obj41(d); pts.append(d)
    v, lt = min((obj41(p), p) for p in pts); return v, math.exp(lt)
def _con41():
    lo, hi = 1.0, 300.0
    for _ in range(40):
        mid = math.sqrt(lo * hi)
        if split41(mid)[1] <= EMAX: lo = mid
        else: hi = mid
    return split41(lo)[0], lo
CON41 = _con41()
def ev041(c):
    v, tau = tune41(c['tuning']); h, E = split41(tau)
    return h, E <= EMAX, dict(tau_s=V(tau, 'MODELED'), supercap_energy_units=V(E, 'MODELED'))
run_family('041', dict(title='041 hybrid battery-supercap split', metric='battery Joule heat relative to battery alone (pulse load 1 to 5 [ASSUMED], 10 s of every 60 s [ASSUMED])', unit='ratio',
    higher_better=False, base_source='this run: low-pass split at tau 2 s [ASSUMED], supercap window 20 load-seconds [ASSUMED]; prior run range 0.025447 to 0.144654 [MODELED] used a different load',
    groups=[('tuning', 'logistic_tent_chaos_tuning', ['fixed_tau_2s', 'grid_12', 'logistic_uniformized_12', 'golden_section_12'])],
    eval=ev041, limit=dict(value=float(LOAD.mean() ** 2 / (LOAD ** 2).mean()), tag='DERIVED', basis='constant-current floor mean^2 / mean-square'),
    secondary=dict(window_constrained_optimum=V(CON41[0], 'MODELED', 'bisection on the 20 load-second window'), window_constrained_tau_s=V(CON41[1], 'MODELED'),
                   window_needed_for_floor_units=V(split41(300.0)[1], 'MODELED', 'window at tau 300 s')),
    leftovers=lambda o: [dict(item='best vs constant-current floor (needs a larger supercap window)', gap=V(o['best']['value']['value'] - o['limit']['value'], 'MODELED')),
                         dict(item='best vs window-constrained optimum', gap=V(o['best']['value']['value'] - CON41[0], 'MODELED'))]))

# ---------------- 042 desiccant regeneration
def ev042(c):
    eps = {'crossflow_NTU2': eps_cross(2.0), 'double_helix_counterflow_NTU2': eps_counter(2.0), 'double_helix_counterflow_NTU4': eps_counter(4.0)}[c['shx']]
    if c['dither'] == 'piezo_micro_dither':
        N = {'crossflow_NTU2': 2.0, 'double_helix_counterflow_NTU2': 2.0, 'double_helix_counterflow_NTU4': 4.0}[c['shx']] * fc
        eps = eps_cross(N) if c['shx'] == 'crossflow_NTU2' else eps_counter(N)
    q = 1.0 + 0.6 * (1 - eps); w = 0.3 if c['waste_heat'] == 'recovered_from_050_062' else 0.0
    return q - w, True, dict(solution_hx_effectiveness=V(eps, 'MODELED'))
run_family('042', dict(title='042 / 039 salt-liquid drying regeneration', metric='bought regeneration heat per unit latent load', unit='ratio',
    higher_better=False, base_source='this run: sensible share 0.6 of latent [ASSUMED], crossflow solution exchanger NTU 2 [ASSUMED]; LiCl onset 33.72 C mid [MODELED, prior run] unchanged',
    groups=[('shx', 'da_vinci_double_helix', ['crossflow_NTU2', 'double_helix_counterflow_NTU2', 'double_helix_counterflow_NTU4']),
            ('dither', 'piezo_micro_dither', ['none', 'piezo_micro_dither']), ('waste_heat', 'drying_heat_recovery_042_039', ['none', 'recovered_from_050_062'])],
    eval=ev042, limit=dict(value=0.7, tag='DERIVED', basis='latent floor 1.0 at perfect exchange minus the 0.3 [ASSUMED] free waste-heat share'),
    leftovers=lambda o: [dict(item='best vs latent floor', gap=V(o['best']['value']['value'] - 0.7, 'MODELED'))]))

# ---------------- 043 lattice
def ev043(c): return 1.0 / 3.0, True, {}
run_family('043', dict(title='043 (#382) triangulated net', metric='in-plane stiffness per relative density (E/Es per rho)', unit='ratio', higher_better=True,
    base_source='rho/3 [PUBLISHED, Gibson-Ashby, prior run]', base_tag='PUBLISHED',
    groups=[('lattice', 'golden_ratio_multiscale', ['triangular_net', 'golden_hierarchical_2_level', 'fibonacci_quasi_periodic'])], eval=ev043,
    limit=dict(value=1.0 / 3.0, tag='DERIVED', basis='2-D isotropic upper bound at low density equals rho/3; no lattice can exceed it'),
    leftovers=lambda o: [dict(item='hierarchy can raise buckling strength (not stiffness); no figure computed', gap=V(0.0, 'MODELED'))]))

# ---------------- 044 gel light gate
TR, TG = 351.732, 2.02811
def ev044(c):
    f = {'gel_only': 1.0, 'fill_0.1': 0.1, 'fill_0.01': 0.01, 'fill_0.001': 0.001}[c['fill']]
    tau = 1 / (f / TG + (1 - f) / TR); g = {'none': 0.0, 'gain_0.9': 0.9, 'gain_0.99': 0.99}[c['gain']]
    return tau / (1 - g), True, dict(passive_hold_ns=V(tau, 'MODELED'), switching_swing_share=V(f, 'MODELED'))
run_family('044', dict(title='044 tunable gel-on-Si3N4 light gate', metric='light hold time', unit='ns', higher_better=True,
    base_source='gel loop 2.02811 ns [MODELED, prior run]; ring limit 351.732 ns [DERIVED from Q 4.22e8 PUBLISHED]',
    groups=[('fill', 'gel_light_gate_044', ['gel_only', 'fill_0.1', 'fill_0.01', 'fill_0.001']), ('gain', 'gel_light_gate_044', ['none', 'gain_0.9', 'gain_0.99'])],
    eval=ev044, limit=dict(value=TR, tag='DERIVED', basis='passive ring limit; gain beyond it is set by added amplifier noise, not modeled'),
    secondary=dict(gain_needed_for_1us_at_fill_0p001=V(1 - (1 / (0.001 / TG + 0.999 / TR)) / 1000.0, 'DERIVED')),
    leftovers=lambda o: [dict(item='gain-compensated hold exceeds the passive limit only on paper; amplifier noise not modeled', gap=V(o['best']['value']['value'] - TR, 'MODELED')),
                         dict(item='fill 0.001 leaves 0.001 of the gel switching swing', gap=V(0.001, 'MODELED'))]))

# ---------------- 045 waste hubs
FUEL45 = 658.523 / 0.434; EXH = 0.25; CARN45 = 1 - 303.15 / 723.15
def ev045(c):
    v = 658.523
    if c['orc'] == 'orc_bottoming':
        eps = eps_counter(2.0) if c['recuperator'] == 'double_helix_counterflow' else eps_cross(2.0)
        v += FUEL45 * EXH * eps * 0.3 * CARN45
    return v, True, {}
run_family('045', dict(title='045 waste-energy hubs', metric='electric output per tonne', unit='kWh_e/t', higher_better=True,
    base_source='658.523 kWh_e/t [MODELED, prior run]; fuel energy backed out at 0.434 engine efficiency [DERIVED, top of the 43.2 to 43.4 percent PUBLISHED range]',
    groups=[('orc', 'drying_heat_recovery_042_039', ['none', 'orc_bottoming']), ('recuperator', 'da_vinci_double_helix', ['crossflow', 'double_helix_counterflow'])],
    eval=ev045, limit=dict(value=658.523 + FUEL45 * EXH * CARN45, tag='DERIVED', basis='all exhaust heat (0.25 of fuel [ASSUMED]) at Carnot 723.15 K to 303.15 K [ASSUMED temperatures]'),
    notes=['ORC at 0.3 of Carnot [ASSUMED]; exchanger NTU 2 [ASSUMED]'],
    leftovers=lambda o: [dict(item='best vs Carnot limit on exhaust', gap=V(o['limit']['value'] - o['best']['value']['value'], 'MODELED'))]))

# ---------------- 046 pipe pins
RP, RW, NP, LZ = 0.06, 0.1, 13, 1.3
th_w = np.linspace(0, 2 * math.pi, 72, endpoint=False); z_w = np.linspace(0, LZ, 130, endpoint=False)
TW, ZW = np.meshgrid(th_w, z_w); WX, WY, WZ = RW * np.cos(TW).ravel(), RW * np.sin(TW).ravel(), ZW.ravel()
def pins(layout):
    i = np.arange(NP); z = (i + 0.5) * LZ / NP
    if layout == 'single_inline_row': th = 0 * i
    elif layout == 'three_rows_120deg': th = (i % 3) * 2 * math.pi / 3
    elif layout == 'golden_angle_helix': th = i * GA
    elif layout == 'logistic_uniformized_angles': th = 2 * math.pi * uniformize(logistic(NP, 0.1))
    return th, z
def ev046(c):
    th, z = pins(c['layout']); J = np.zeros_like(WX)
    for img in [-1, 0, 1]:
        for a, b in zip(th, z):
            d2 = (WX - RP * math.cos(a)) ** 2 + (WY - RP * math.sin(a)) ** 2 + (WZ - (b + img * LZ)) ** 2; J += 1 / d2
    return float(J.min() / J.mean()), True, {}
run_family('046', dict(title='046 pipe pins (inner-wall protection)', metric='inner-wall current uniformity min/mean (1/d^2 spread)', unit='ratio', higher_better=True,
    base_source='this run: 13 pins at 0.6 of a 0.1 m bore radius over 1.3 m, periodic [ASSUMED]; prior 0.940291 rating kept [MODELED] unchanged',
    groups=[('layout', 'golden_angle_fibonacci', ['single_inline_row', 'three_rows_120deg', 'golden_angle_helix', 'logistic_uniformized_angles'])], eval=ev046,
    limit=dict(value=1.0, tag='DERIVED', basis='perfectly uniform wall current'),
    secondary=dict(mmwave_62GHz_bore_cutoff_TE11_GHz_for_0p1m_radius=V(1.8412 * C0 / (2 * math.pi * RW) / 1e9, 'DERIVED'),
                   mmwave_range_resolution_m_4GHz=V(C0 / (2 * 4e9), 'DERIVED')),
    leftovers=lambda o: [dict(item='best vs uniform', gap=V(1.0 - o['best']['value']['value'], 'MODELED'))]))

# ---------------- 047 gravity movers
ETA47 = 0.0248175 / (1000 * G0 * 10 / 3.6e6); CRR = 0.002; HM = 100.0; MP = 10000.0
def ev047(c):
    if c['path'] == 'vertical_single_cage':
        eta = ETA47; rate = 1.0 / (2 * HM / 5.0 + 2 * 20.0)
    else:
        pr = 4.0 if c['pitch'] == 'P_4R' else 8.0; f = CRR / (pr / (2 * math.pi)); eta = ETA47 * (1 - f)
        rate = (2.0 / 15.0) * (1.0 if c['path'] == 'double_helix_down_up' else 0.5)
    return rate * MP * G0 * HM * eta / 1e6, True, dict(one_way_efficiency=V(eta, 'MODELED'), round_trip_efficiency=V(eta * eta, 'MODELED'), pods_per_s=V(rate, 'MODELED'))
run_family('047', dict(title='047 gravity movers', metric='power per shaft (10 t [ASSUMED] pods, 100 m [ASSUMED] drop)', unit='MW', higher_better=True,
    base_source='one-way 0.911047 [DERIVED from 0.0248175 kWh/t/10 m, prior run]; cage 5 m/s with 20 s dwell [ASSUMED]; helix pods 2 m/s every 15 m [ASSUMED]; rolling resistance 0.002 [ASSUMED]',
    groups=[('path', 'da_vinci_double_helix', ['vertical_single_cage', 'single_helix_shared', 'double_helix_down_up']), ('pitch', 'da_vinci_double_helix', ['P_4R', 'P_8R'])],
    eval=ev047, limit=None, notes=['gravity block storage about 83 percent and pumped hydro about 80 percent round trip [PUBLISHED, prior run]'],
    leftovers=lambda o: [dict(item='helix rolling loss lowers one-way efficiency vs the cage', gap=V(ETA47 - o['best']['extras']['one_way_efficiency']['value'], 'MODELED'))]))

# ---------------- 048 gel cooling ceiling
def ev048(c):
    L = {'L_1mm': 1e-3, 'L_golden_0.618mm': 1e-3 / PHI, 'L_0.5mm': 0.5e-3}[c['spacing']]
    dte = 35.0 - (5.0 if c['channel'] == 'single_pass_5K' else 2.5)
    return 2 * 0.6 * dte / L ** 2 / 1e6, True, {}
run_family('048', dict(title='048 gel computing medium + GEM public cooled skin', metric='heat ceiling in the gel', unit='W/cm3', higher_better=True,
    base_source='gel k 0.6 W/mK, 35 K allowed rise [ASSUMED, prior run]; coolant rise 5 K [ASSUMED]; prior isothermal-wall figure 42 W/cm3 at 1 mm [MODELED]',
    groups=[('channel', 'da_vinci_double_helix', ['single_pass_5K', 'double_helix_counterflow_5K']), ('spacing', 'golden_ratio_multiscale', ['L_1mm', 'L_golden_0.618mm', 'L_0.5mm'])],
    eval=ev048, limit=None, notes=['smaller spacing raises coolant pressure drop; not modeled here'],
    leftovers=lambda o: [dict(item='pump pressure at 0.5 mm spacing not modeled', gap=V(0.0, 'MODELED'))]))

# ---------------- 049 emitter layout mismatch
gx = (np.arange(400) + 0.5) / 400; GX, GY = np.meshgrid(gx, gx)
def emit_pts(layout):
    n = 16; i = np.arange(n)
    if layout == 'grid_4x4': a = (np.arange(4) + 0.5) / 4; A, B = np.meshgrid(a, a); return np.c_[A.ravel(), B.ravel()]
    if layout == 'golden_sunflower': r = 0.45 * np.sqrt((i + 0.5) / n); t = i * GA; return np.c_[0.5 + r * np.cos(t), 0.5 + r * np.sin(t)]
    if layout == 'logistic_uniformized': return np.c_[uniformize(logistic(n, 0.1)), uniformize(logistic(n, 0.17))]
    if layout == 'random': return np.random.default_rng(SEED + 41).random((n, 2))
def mismatch(layout, sb=0.12):
    I = np.zeros_like(GX)
    for x, y in emit_pts(layout): I += np.exp(-((GX - x) ** 2 + (GY - y) ** 2) / (2 * sb * sb))
    cells = I.reshape(4, 100, 4, 100).sum(axis=(1, 3)); return float(cells.min() / cells.mean())
def ev049(c):
    las = 0.76 if c['laser'] == '76pct_10C' else 0.772145
    m = mismatch(c['layout']); return las * 0.95 * 0.689 * m, True, dict(series_mismatch_factor=V(m, 'MODELED'))
run_family('049', dict(title='049 direct-facet VCSEL / unit-array light power link', metric='link efficiency into a 4x4 [ASSUMED] series converter', unit='share', higher_better=True,
    base_source='laser 76 percent [PUBLISHED], coupling 0.95 [ASSUMED], converter 68.9 percent [PUBLISHED]; -50 C net 0.772145 at half Carnot cooler [MODELED, prior run]; beam sigma 0.12 of width [ASSUMED]',
    groups=[('layout', 'golden_angle_fibonacci', ['grid_4x4', 'golden_sunflower', 'logistic_uniformized', 'random']), ('laser', 'direct_facet_vcsel_049', ['76pct_10C', '85pct_minus50C_half_carnot'])],
    eval=ev049, limit=dict(value=0.85 * 1.0 * 0.689, tag='DERIVED', basis='85 percent laser, perfect coupling and match, 68.9 percent converter (published bars)'),
    leftovers=lambda o: [dict(item='best vs bar product', gap=V(0.85 * 0.689 - o['best']['value']['value'], 'MODELED'))]))

# ---------------- 050 Dataplex
RHO_AIR, CP_AIR = 1.2, 1006.0
MID = dict(eta_tx=0.99, eta_ups=0.99, eta_pdu=0.99, soil_share=0.02, dp_Pa=400, eta_fan=0.60, dT_K=12, desiccant_dp_Pa=150 * 0.7, desiccant_hours=0.25,
           pump_frac=0.005, mech_hours=0.05, mech_cut=0.7, salt_pump=0.002, cop_mech=6.0, misc=0.01)
def pue050(c_, fan_mult=1.0, stack=0.0):
    dist = 1.0 / (c_['eta_tx'] * c_['eta_ups'] * c_['eta_pdu']) - 1.0; load = (1.0 + dist) * (1.0 - c_['soil_share'])
    fan = max(c_['dp_Pa'] - stack, 0.0) / (c_['eta_fan'] * RHO_AIR * CP_AIR * c_['dT_K']) * load * fan_mult
    desic = c_['desiccant_dp_Pa'] / (c_['eta_fan'] * RHO_AIR * CP_AIR * c_['dT_K']) * load * c_['desiccant_hours']
    evap = c_['pump_frac'] * load; mech = c_['mech_hours'] * (1 - c_['mech_cut']) * load / c_['cop_mech']; salt = c_['salt_pump'] * load
    return 1.0 + dist + (fan + desic + evap + mech + salt + c_['misc']) / c_['eta_tx']
PUE_REPRO = pue050(MID)
def tot050(ts, dT, helix):
    c_ = dict(MID); c_['mech_hours'] = 0.05 * math.exp(-(ts - 22.0) / 4.0); c_['dp_Pa'] = 400 * (12.0 / dT) ** 2; c_['dT_K'] = dT
    fm = ((1 - 0.05) / (1 - 0.01)) ** 3 if helix else 1.0; st = RHO_AIR * G0 * 30.0 * dT / 300.0 if helix else 0.0
    p = pue050(c_, fm, st); itfan = 0.02 * max(0.0, (ts - 27.0) / 5.0) ** 3
    return p * (1 + itfan), p
def ev050(c):
    helix = c['helix'] == 'double_helix_shaft'
    if c['setpoint'] == 'fixed_22C_12K': ts, dT = 22.0, 12.0
    else:
        m = {'grid_64': 'grid', 'logistic_uniformized_64': 'logistic_uniformized', 'golden_R_64': 'golden_R_sequence'}[c['setpoint']]
        P = sampler(m, 64, 2); best = None
        for u, v in P:
            ts_, dT_ = 18 + 14 * u, 10 + 10 * v; t, _ = tot050(ts_, dT_, helix)
            if best is None or t < best[0]: best = (t, ts_, dT_)
        _, ts, dT = best
    t, p = tot050(ts, dT, helix)
    return t, True, dict(PUE=V(p, 'MODELED'), supply_C=V(ts, 'MODELED'), delta_T_K=V(dT, 'MODELED'))
run_family('050', dict(title='050 earth-sheltered Dataplex', metric='total facility energy per IT energy including server fan change (TUE-like)', unit='ratio', higher_better=False,
    base_source='mid case with 041 store and 042/039 drying, reproduced from CEILING-UPGRADE-PASS-DEC11 (PUE 1.10043 [MODELED, prior run])',
    groups=[('helix', 'da_vinci_double_helix', ['none', 'double_helix_shaft']), ('setpoint', 'logistic_tent_chaos_tuning', ['fixed_22C_12K', 'grid_64', 'logistic_uniformized_64', 'golden_R_64'])],
    eval=ev050, limit=dict(value=1.0, tag='DERIVED', basis='no overhead at all (PUE floor 1.0); heat export lowers ERE, not PUE'),
    secondary=dict(pue_reproduction=V(PUE_REPRO, 'MODELED'), matches_prior_1p10043=bool(abs(PUE_REPRO - 1.10043) < 5e-6),
                   stack_draft_Pa_30m_12K=V(RHO_AIR * G0 * 30.0 * 12.0 / 300.0, 'DERIVED')),
    notes=['shaft height 30 m, mean 300 K, recirculation 0.05 to 0.01 with separated paths [ASSUMED]; mechanical hours fall e-fold per 4 K of supply rise; server fans add 0.02 x ((Ts-27)/5)^3 [ASSUMED]'],
    leftovers=lambda o: [dict(item='best TUE-like vs 1.0', gap=V(o['best']['value']['value'] - 1.0, 'MODELED')),
                         dict(item='best PUE vs Google best campus 1.04 [PUBLISHED]', gap=V(o['best']['extras']['PUE']['value'] - 1.04, 'MODELED'))]))

# ---------------- 051 wave barrier bank
TB = np.linspace(6, 14, 801); BMAX, QB = 0.6, 2.0
def minblock(Ts):
    tr = np.ones_like(TB)
    for t in Ts: tr *= 1 - BMAX / (1 + QB ** 2 * (TB / t - t / TB) ** 2)
    return float(1 - tr.max())
_c51 = {}
def tuned51(m):
    if m in _c51: return _c51[m]
    P = sampler(m, 1296, 4); best = max((minblock(np.sort(6 + 8 * p)), tuple(np.sort(6 + 8 * p))) for p in P); _c51[m] = best; return best
def ev051(c):
    s = c['spacing']
    if s == 'equal_linear': Ts = [7, 9, 11, 13]
    elif s == 'equal_log': Ts = [6 * (14 / 6) ** ((i + 0.5) / 4) for i in range(4)]
    elif s == 'golden_root_ratio': Ts = [math.sqrt(84) * PHI ** ((i - 1.5) / 2) for i in range(4)]
    else: v, Ts = tuned51({'grid_tuned_1296': 'grid', 'logistic_tuned_1296': 'logistic_uniformized', 'golden_R_tuned_1296': 'golden_R_sequence'}[s])
    return minblock(Ts), True, dict(periods_s=[V(t, 'MODELED') for t in Ts])
run_family('051', dict(title='051 wave/energy-split barrier bank (resonant model)', metric='worst-case blocked energy share over 6 to 14 s [ASSUMED band]', unit='share', higher_better=True,
    base_source='this run: 4 resonant elements, peak block 0.6, Q 2 [ASSUMED]; separate from the prior thin-barrier split figures (0.887053 / 0.820106 [MODELED, prior run])',
    groups=[('spacing', 'golden_ratio_multiscale', ['equal_linear', 'equal_log', 'golden_root_ratio', 'grid_tuned_1296', 'logistic_tuned_1296', 'golden_R_tuned_1296'])],
    eval=ev051, limit=dict(value=1 - (1 - BMAX) ** 4, tag='DERIVED', basis='all four peaks stacked on one period'),
    leftovers=lambda o: [dict(item='best vs stacked-peak limit', gap=V(o['limit']['value'] - o['best']['value']['value'], 'MODELED'))]))

# ---------------- 053 pin-fin wake shadow
def fins(layout):
    n = 21; i = np.arange(n)
    if layout == 'inline_7x3':
        a = (np.arange(7) + 0.5) * 20 / 7; b = (np.arange(3) + 0.5) * 8 / 3; A, B = np.meshgrid(a, b); return np.c_[A.ravel(), B.ravel()]
    if layout == 'staggered_7x3':
        P = []
        for r in range(3):
            for k in range(7): P.append([(k + 0.5 + 0.5 * (r % 2)) * 20 / 7.5, (r + 0.5) * 8 / 3])
        return np.array(P)
    if layout == 'golden_kronecker': return np.c_[20 * np.mod(0.5 + i / PHI, 1.0), 8 * (i + 0.5) / n]
    if layout == 'logistic_uniformized': return np.c_[20 * uniformize(logistic(n, 0.1)), 8 * uniformize(logistic(n, 0.17))]
    if layout == 'random': return np.random.default_rng(SEED + 43).random((n, 2)) * [20, 8]
def ev053(c):
    P = fins(c['layout']); dx = P[:, None, 0] - P[None, :, 0]; dy = np.abs(P[:, None, 1] - P[None, :, 1])
    sh = ((dx > 0) & (dx < 6) & (dy < 1)).any(1); h = float((1 - 0.4 * sh).mean())
    dd = np.sqrt(((P[:, None] - P[None]) ** 2).sum(-1)); np.fill_diagonal(dd, np.inf); ms = float(dd.min())
    return h, ms >= 1.5, dict(min_spacing_d=V(ms, 'MODELED'), shadowed_share=V(float(sh.mean()), 'MODELED'))
run_family('053', dict(title='053 chaos / alternating fins (pin layout)', metric='mean pin heat factor after wake shadowing', unit='ratio', higher_better=True,
    base_source='this run: 21 pins of diameter d in 20d x 8d, wake 6d long and 1d wide costs 0.4 [ASSUMED], minimum spacing 1.5d; prior 4.17112x water mid [MODELED] is a separate multiplier',
    groups=[('layout', 'golden_angle_fibonacci', ['staggered_7x3', 'inline_7x3', 'golden_kronecker', 'logistic_uniformized', 'random'])], eval=ev053,
    limit=dict(value=1.0, tag='DERIVED', basis='no pin in any wake'),
    leftovers=lambda o: [dict(item='best vs no-shadow', gap=V(1.0 - o['best']['value']['value'], 'MODELED'))]))

# ---------------- 054 hearing strip channel spacing
QH = 4.0
def floor_amp(r):
    x = math.sqrt(r) - 1 / math.sqrt(r); return 1 / math.sqrt(1 + QH * QH * x * x)
RAT54 = {'third_octave': 2 ** (1 / 3), 'half_octave': 2 ** 0.5, 'golden_ratio': PHI, 'golden_root_ratio': PHI ** 0.5}
def ev054(c):
    r = RAT54[c['spacing']]; n = int(math.ceil(math.log(1000.0) / math.log(r))) + 1
    fr = [20.0 * r ** i for i in range(n)]; cf = coincidence_fraction(fr); fl = floor_amp(r)
    return 1.0 - cf, fl >= 0.7, dict(channels=V(n, 'MODELED'), coverage_floor=V(fl, 'MODELED'), coincident_pair_share=V(cf, 'MODELED'))
run_family('054', dict(title='054 anatomy sensing: hearing-strip channels 20 Hz to 20 kHz [PUBLISHED hearing range]', metric='share of channel pairs NOT within 0.5 [ASSUMED] percent of a simple ratio m/n (m, n up to 6 [ASSUMED])', unit='share',
    higher_better=True, base_source='this run: third-octave spacing, Q 4 [ASSUMED], coverage floor 0.7 required [ASSUMED]',
    groups=[('spacing', 'golden_ratio_multiscale', list(RAT54.keys()))], eval=ev054, limit=dict(value=1.0, tag='DERIVED', basis='no coincident pairs'),
    secondary=dict(dither_enob_gain_16x=V(2.0, 'DERIVED')),
    leftovers=lambda o: [dict(item='golden ratio spacing fails the 0.7 floor at Q 4', gap=V(0.7 - floor_amp(PHI), 'MODELED'))]))

# ---------------- 055 see-through relay
def ev055(c):
    t = 1e-3 if c['thickness'] == '1mm' else 1e-4; R = 0.04 if c['coating'] == 'uncoated' else 0.005; ns = 4 if c['surfaces'] == '4' else 2
    return (1 - R) ** ns * math.exp(-10.0 * t * (2 if ns == 4 else 1)), True, {}
run_family('055', dict(title='055 see-through relay (surface model)', metric='light transmission', unit='share', higher_better=True,
    base_source='this run: 4 uncoated surfaces at n 1.5 (R 0.04 [DERIVED Fresnel]), 1 mm layers, absorption 10 per m [ASSUMED]; prior best 0.970387 [MODELED] is a separate model',
    groups=[('thickness', 'thin_0p1mm_layers', ['1mm', '0.1mm']), ('coating', 'thin_0p1mm_layers', ['uncoated', 'ar_0.005']), ('surfaces', 'thin_0p1mm_layers', ['4', '2_laminated'])],
    eval=ev055, limit=dict(value=1.0, tag='DERIVED', basis='lossless'),
    leftovers=lambda o: [dict(item='best vs lossless', gap=V(1.0 - o['best']['value']['value'], 'MODELED'))]))

# ---------------- 057 earth detector network layout
ST = 0.0011254; CW = 1481.0; RA = 10000.0
def stations(layout):
    n = 13; i = np.arange(n)
    if layout == 'square_lattice_13':
        L = [(a, b) for a in range(-3, 4) for b in range(-3, 4)]; L.sort(key=lambda p: (p[0] ** 2 + p[1] ** 2, p)); P = np.array(L[:13], float); return P / np.sqrt((P ** 2).sum(1)).max() * RA
    if layout == 'golden_sunflower': r = RA * np.sqrt((i + 0.5) / n); t = i * GA; return np.c_[r * np.cos(t), r * np.sin(t)]
    if layout == 'hex_rings_1_6_6':
        P = [[0, 0]] + [[5000 * math.cos(k * math.pi / 3), 5000 * math.sin(k * math.pi / 3)] for k in range(6)] + [[RA * math.cos(k * math.pi / 3 + math.pi / 6), RA * math.sin(k * math.pi / 3 + math.pi / 6)] for k in range(6)]
        return np.array(P)
    if layout == 'logistic_uniformized': return np.c_[RA * np.sqrt(uniformize(logistic(n, 0.1))) * np.cos(2 * math.pi * uniformize(logistic(n, 0.17))), RA * np.sqrt(uniformize(logistic(n, 0.1))) * np.sin(2 * math.pi * uniformize(logistic(n, 0.17)))]
    if layout == 'random':
        g = np.random.default_rng(SEED + 47); u, v = g.random(n), g.random(n); return np.c_[RA * np.sqrt(u) * np.cos(2 * math.pi * v), RA * np.sqrt(u) * np.sin(2 * math.pi * v)]
sx = np.linspace(-7000, 7000, 21); SX, SY = np.meshgrid(sx, sx); SRC = np.c_[SX.ravel(), SY.ravel()]; SRC = SRC[(SRC ** 2).sum(1) <= 7000 ** 2]
def ev057(c):
    S = stations(c['layout']); sig = []
    for s in SRC:
        d = S - s; r = np.maximum(np.sqrt((d ** 2).sum(1)), 1.0); J = np.c_[-d / r[:, None], np.ones(len(S))]
        Cv = np.linalg.inv(J.T @ J); sig.append(CW * ST * math.sqrt(Cv[0, 0] + Cv[1, 1]))
    sig = np.array(sig); return float(sig.mean()), True, dict(worst_m=V(float(sig.max()), 'MODELED'))
run_family('057', dict(title='057 earth detector network (station layout)', metric='mean source location error inside 7 km [ASSUMED]', unit='m', higher_better=False,
    base_source='arrival-time sigma 1.1254 ms at 10 Hz, E/N0 100 [MODELED, prior run]; 1481 m/s water [DERIVED from prior 1.66671 m]; 13 stations in a 10 km disk [ASSUMED]',
    groups=[('layout', 'golden_angle_fibonacci', ['square_lattice_13', 'golden_sunflower', 'hex_rings_1_6_6', 'logistic_uniformized', 'random'])], eval=ev057,
    limit=dict(value=CW * ST * math.sqrt(2.0 / 13.0) , tag='DERIVED', basis='ideal isotropic geometry: sigma x sqrt(2/N) per axis pair (GDOP floor, origin time known)'),
    secondary=dict(remote_firmware_downtime_ratio=OUT['M8_dither_masking_firmware']['firmware']['downtime_ratio_remote_over_ab']),
    leftovers=lambda o: [dict(item='best vs GDOP floor', gap=V(o['best']['value']['value'] - o['limit']['value'], 'MODELED'))]))

# ---------------- 062 Vision with zoom, recorders, two-way projection
PIX = 4.86e-6; LAMV = 550e-9; FB = 4e-3
def zmax(D): return (2 * PIX * D / (1.22 * LAMV)) / FB
def ev062(c):
    D = 5e-3 if c['aperture'] == 'D_5mm' else 10e-3
    z = zmax(D) if c['zoom'] == 'liquid_lens_to_diffraction' else 1.0
    return 0.0134351 / z, True, dict(zoom_x=V(z, 'MODELED'), finest_spot_at_1m_m=V(1.22 * LAMV * 1.0 / D, 'DERIVED'))
P_REC = 253.802 + 0.05 * 1500.0 + 0.1 * 50.0 + 20.0
run_family('062', dict(title='062 Vision: cone-tip liquid-lens zoom', metric='depth error at 5 m [ASSUMED] inside a zoomed cone-tip field', unit='m', higher_better=False,
    base_source='0.0134351 m at 5 m [MODELED, prior Vision run]; IMX636 pixel 4.86 um [PUBLISHED]; base focal 4 mm, 550 nm [ASSUMED]',
    groups=[('zoom', 'liquid_lens_zoom', ['none', 'liquid_lens_to_diffraction']), ('aperture', 'liquid_lens_zoom', ['D_5mm', 'D_10mm'])], eval=ev062,
    limit=None, notes=['depth error scales as 1 / focal length only inside the narrow zoomed field; wide faces keep 0.0134351 m'],
    secondary=dict(avg_power_with_projection_recorder_zoom_mW=V(P_REC, 'MODELED'),
                   power_inputs=dict(prior_net_mW=V(253.802, 'MODELED'), projector_mW=V(1500.0, 'ASSUMED'), projector_duty=V(0.05, 'ASSUMED'), liquid_lens_mW=V(50.0, 'ASSUMED'), lens_duty=V(0.1, 'ASSUMED'), recorder_mW=V(20.0, 'ASSUMED')),
                   power_ratio_vs_3480_always_on=V(3480.0 / P_REC, 'MODELED'),
                   record_bytes_per_day_raw_changed_tiles=V(1280 * 720 * 30 * 86400 / 3.66896, 'DERIVED'),
                   speckle_contrast_projection_16_dither_patterns=V(0.25, 'DERIVED'),
                   triad_failure_still_seeing=V(0.9983, 'MODELED', 'prior Vision run, N6 spaced')),
    leftovers=lambda o: [dict(item='zoom gain holds only in the narrow tip field', gap=V(0.0134351 - o['best']['value']['value'], 'MODELED'))]))

# ---------------- 063 air-gap one-way prism gate
PHOT_FLOOR_DB = 10 * math.log10(1e-3 * 1550e-9 / (H_PL * C0))
def ev063(c):
    db = {'trap_3_bounce_mid': 50.9691, 'trap_5_bounce_mid': 84.9485}[c['trap']]; il = 0.0
    ng = {'gate_0': 0, 'gate_1': 1, 'gate_2': 2}[c['gate']]; db += 30.0 * ng; il += 1.3 * ng
    if c['helix'] == 'double_helix_paths': db += 20 * math.log10(4.0)
    if c['isolator'] == 'tandem_55dB': db += 55.0; il += 1.0
    return db, il <= 3.0, dict(forward_loss_dB=V(il, 'MODELED'))
run_family('063', dict(title='063 air-gapped one-way optical prism gate', metric='reverse-path suppression', unit='dB', higher_better=True,
    base_source='dark trap 50.9691 dB (3 bounces, mid) [MODELED, prior run]; gate stage 30 dB at 1.3 dB loss [PUBLISHED]; tandem isolator 55 dB [PUBLISHED listing], 1.0 dB loss [ASSUMED]; helix path spacing 4x [ASSUMED]; forward budget 3 dB [ASSUMED]',
    groups=[('trap', 'prism_gate_063', ['trap_3_bounce_mid', 'trap_5_bounce_mid']), ('gate', 'gel_light_gate_044', ['gate_0', 'gate_1', 'gate_2']),
            ('helix', 'da_vinci_double_helix', ['none', 'double_helix_paths']), ('isolator', 'prism_gate_063', ['none', 'tandem_55dB'])], eval=ev063,
    limit=dict(value=PHOT_FLOOR_DB, tag='DERIVED', basis='suppression that leaves under 1 photon/s from 1 mW [ASSUMED] at 1550 nm [ASSUMED]'),
    leftovers=lambda o: [dict(item='best minus single-photon benchmark (positive means past it)', gap=V(o['best']['value']['value'] - PHOT_FLOOR_DB, 'MODELED'))]))

# ---------------- 064 mobile underwater tunnels
def kdeep(T): return 4 * math.pi ** 2 / (G0 * T * T)
def ev064(c):
    z = {'z_50m': 50.0, 'z_75m': 75.0, 'z_100m': 100.0}[c['depth']]; return math.exp(-2 * kdeep(12.0) * z), True, {}
SIG_SEA = 4.8
run_family('064', dict(title='064 mobile underwater tunnels', metric='12 s [ASSUMED] swell energy flux share at body depth', unit='share', higher_better=False,
    base_source='deep-water decay exp(-2kz); 50 m gives 0.0610776 at 12 s [MODELED, prior run]',
    groups=[('depth', 'tunnel_064', ['z_50m', 'z_75m', 'z_100m'])], eval=ev064, limit=None,
    secondary=dict(mmwave_62GHz_skin_depth_seawater_m=V(1 / math.sqrt(math.pi * 62e9 * 4e-7 * math.pi * SIG_SEA), 'DERIVED', 'conductivity 4.8 S/m [ASSUMED]; radar is not a water channel, sound is'),
                   depth_for_0p001_share_12s_m=V(math.log(1000) / (2 * kdeep(12.0)), 'DERIVED'), depth_for_0p001_share_10s_m=V(math.log(1000) / (2 * kdeep(10.0)), 'DERIVED')),
    leftovers=lambda o: [dict(item='seal line load at 300 m still has no published bar (prior leftover)', gap=V(6.785, 'MODELED', 'MN/m, prior run'))]))

# ================================================================ cross-cutting families (no bespoke metric this pass)
CROSS_ONLY = {'057': 'remote', '064': 'remote', '051': 'remote'}
MECHS = ['golden_angle_fibonacci', 'golden_ratio_multiscale', 'logistic_tent_chaos_tuning', 'radial_multi_cone_ring', 'da_vinci_double_helix', 'reverse_prism_funnel',
         'dual_triad_3plus3', 'mono_color_mmwave', 'thin_0p1mm_layers', 'liquid_lens_zoom', 'two_way_stream_projection_4d_record', 'size_band_filters_observers',
         'two_up_one_down_quick_checks', 'piezo_micro_dither', 'active_noise_masking', 'signed_ab_firmware', 'hybrid_store_041', 'drying_heat_recovery_042_039',
         'gel_light_gate_044', 'gel_gem_048', 'direct_facet_vcsel_049', 'prism_gate_063', 'tunnel_064']
EXTRA_FAMS = {'045': 'electronic', '047': 'electronic'}
ELECTRONIC = ['040', '041', '042', '044', '045', '046', '047', '048', '049', '050', '051', '054', '055', '057', '062', '063', '064', '039', '053']
REMOTE = ['051', '057', '064']
mtt_ratio = M5['MTTF_ratio_vs_simplex']['dual_triad_3plus3']['value']
caught = M6['filters']['joint_observer_equal_false_alarm']['caught_non_stealth']['value']
ev_poisson = M7['schedules']['poisson_keyed_random']['evade_uninformed_w25']['value']
PRIOR062 = {'reverse_prism_funnel': (V(618.75 / 138.75, 'DERIVED'), 'quiet watch power 618.75 to 138.75 mW [MODELED, prior Vision run]'),
            'mono_color_mmwave': (V(1.16775, 'MODELED'), 'luma SNR gain, sentinel tier monochrome [MODELED, prior Vision run]'),
            'radial_multi_cone_ring': (V(5.93796, 'MODELED'), 'cone reach 0.0137 to 0.08135 [MODELED, prior Vision run]'),
            'thin_0p1mm_layers': (V(0.9416 / 0.7116, 'DERIVED'), 'light to back layer 94.16 vs 71.16 percent [MODELED, prior Vision run]'),
            'two_way_stream_projection_4d_record': (V(3.66896, 'MODELED'), 'token savings at matched false memory [MODELED, prior Vision run]')}
MATRIX = {}
for fid in sorted(FAM):
    row = {}
    for m in MECHS:
        cell = None
        for gname, s in sorted(FAM[fid]['single_lever'].items()):
            if s['mechanism'] == m and (cell is None or s['gain']['value'] > cell['value']['value']):
                cell = dict(kind='family metric gain (best single lever)', value=s['gain'], choice=s['best_choice'], group=gname)
        if cell is None and fid == '062' and m in PRIOR062:
            cell = dict(kind='prior Vision run figure', value=PRIOR062[m][0], basis=PRIOR062[m][1])
        if cell is None and fid in ELECTRONIC:
            if m == 'dual_triad_3plus3': cell = dict(kind='MTTF vs simplex, no repair', value=V(mtt_ratio, 'MODELED'))
            elif m == 'signed_ab_firmware': cell = dict(kind='downtime cut vs reflash', value=M8['firmware']['downtime_ratio_remote_over_ab' if fid in REMOTE else 'downtime_ratio_local_over_ab'])
            elif m == 'size_band_filters_observers': cell = dict(kind='non-stealth glitches caught', value=V(caught, 'MODELED'))
            elif m == 'two_up_one_down_quick_checks': cell = dict(kind='uninformed evasion, keyed random checks, 25-unit window', value=V(ev_poisson, 'MODELED'))
        row[m] = cell if cell else dict(kind='not applicable this pass', value=None)
    MATRIX[fid] = row
OUT['families'] = FAM
OUT['all_against_all_matrix'] = MATRIX
OUT['mechanisms'] = MECHS
OUT['filed_public_families_note'] = 'filed provisionals were not re-simulated one by one; the cross-cutting rows (3+3, A/B firmware, size-band filters, keyed checks) apply wherever a filed spec has a controller, matching the Dec 11 gap audit counts (firmware absent in 31 of 34, fault/safe state absent in 14 of 34) [from the public gap audit]'

def canon(o): return json.dumps(o, sort_keys=True, separators=(',', ':'), allow_nan=False)
s = canon(OUT); hsh = hashlib.sha256(s.encode()).hexdigest()
if len(sys.argv) > 1 and sys.argv[1] == '--hash-only':
    print(hsh)
else:
    os.makedirs(RES, exist_ok=True)
    with open(os.path.join(RES, 'public_all_against_all_overhaul.json'), 'w') as fh: fh.write(json.dumps(OUT, sort_keys=True, indent=1, allow_nan=False))
    print(hsh)
