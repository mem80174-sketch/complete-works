#!/usr/bin/env python3
# sim_asym_channels_tuning_fork.py - ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11 (public families only)
# . Simulation and math only. No packet, spec, filing card, claim file or PDF is edited.
# No claim text. Nothing built, bench-tested, filed, sent or posted. Every result is a paper model that needs a bench prototype.
# Builds on ../PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/ (L1 channel leftovers, L2 tuned-mass leftovers) and
#           ../VORTEX-AND-FLUIDIC-LIFT-DEC11/ (1 Hz and 0.5 Hz air-vessel gas-spring two-stage mounts).
# Tags: PUBLISHED = figure printed by a named source, DERIVED = arithmetic on textbook relations or earlier figures,
#       MODELED = output of this script, ASSUMED = input chosen for a sweep or a representative value to be replaced by a datasheet.
# Deterministic: fixed seeds, no clock, sorted JSON keys, full float precision.
# Run: python3 sims/sim_asym_channels_tuning_fork.py   (numpy + scipy)
import json, math, os, hashlib
import numpy as np
from scipy import signal

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.normpath(os.path.join(HERE, '..', 'results'))
SEED = 20261211
PHI = (1.0 + math.sqrt(5.0)) / 2.0

def num(x):
    if x is None or isinstance(x, (bool, str)): return x
    if isinstance(x, (np.integer, int)): return int(x)
    return float(x)
def V(x, tag, note=None):
    d = {'value': num(x), 'tag': tag}
    if note: d['note'] = note
    return d
OUT = {}
LEFT = []
def leftover(area, item, gap, tag='MODELED', unit=''):
    LEFT.append(dict(area=area, item=item, gap=V(gap, tag), unit=unit))

ANCH = dict(
    K3_all6_pre_admission_miss=V(0.991, 'MODELED', 'PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11 full lock + extra channels'),
    K7_in_chamber_slow_ramp_miss=V(0.994, 'MODELED', 'same run'),
    K4_replay_old_key_miss=V(0.23399999999999999, 'MODELED', 'same run'),
    tmd_core_peak=V(4.3404695548557894, 'MODELED', 'tmd_core_m0.2_f0_t0.9_z0.2'),
    tmd_core_band_dB=V(-51.22848581420289, 'MODELED'),
    tmd_core_stroke=V(7.769821651732848, 'MODELED'),
    tmd_vs_rigid_mass_band_gap_dB=V(1.6879702471888933, 'MODELED'),
    two_stage_2Hz_band_dB=V(-51.24948233571983, 'MODELED'), two_stage_2Hz_peak=V(24.642719979930256, 'MODELED'),
    air_vessel_1Hz_band_dB=V(-73.7432, 'MODELED', 'VORTEX-AND-FLUIDIC-LIFT-DEC11'), air_vessel_1Hz_peak=V(24.5809, 'MODELED'),
    air_vessel_0p5Hz_band_dB=V(-92.0125, 'MODELED'), air_vessel_0p5Hz_peak=V(24.7172, 'MODELED'))
OUT['anchors'] = ANCH

# =====================================================================================
# PART A - asymmetric, individually gated, coordinated channels (N sweep, width families, gating modes)
# =====================================================================================
L = 64; SEAL = 32; PAD = 8; TOT = L + PAD
PH_AR = 0.995; SD_AR = 0.8; A_CYC = 0.6; F0 = 1.0 / 50.0
TAU_HOLD = 200.0; CH_AMP = 0.1; ALPHA = 0.3; FPR_T = 0.01; SN = 0.1
SDS = math.sqrt(SD_AR ** 2 + A_CYC ** 2 / 2.0); SPOOF = 0.5
G6 = [1.0, 0.8, 0.6, 1.2, 0.9, 0.7]; LAG6 = [0, 2, 0, 0, 1, 3]
MAXLAG = 3; TV = L - MAXLAG; DW = np.arange(SEAL, TV); DEC = np.exp(-(DW - SEAL + 1) / TAU_HOLD)
IRIS_LOW = 0.6; SMW = 4; SEG = 8; NSEG = L // SEG
TAU_MEAN = 2.0; TAU_MIN = 0.25; TAU_MAX = 8.0; APER_TOTAL = 6.0
NS = [3, 5, 6, 7, 8, 13]
WIDTHS = ['identical', 'linear', 'golden', 'fibonacci', 'chaos_logistic', 'hybrid_golden_fib']
GATES = ['none', 'lockstep', 'staggered_fixed', 'chaos_keyed', 'golden_word_keyed']
_a, _b = '0', '01'
while len(_b) < 256: _a, _b = _b, _b + _a
FWORD = np.array([int(ch) for ch in _b[:256]])

def fib(n):
    a, b, o = 1, 1, []
    for _ in range(n): o.append(a); a, b = b, a + b
    return o
def logistic_seq(x0, n, r=3.99, burn=16):
    x = x0; o = []
    for i in range(burn + n):
        x = r * x * (1 - x)
        if i >= burn: o.append(x)
    return o
def widths(fam, N):
    if fam == 'identical': w = [1.0] * N
    elif fam == 'linear': w = [float(i + 1) for i in range(N)]
    elif fam == 'golden': w = [PHI ** i for i in range(N)]
    elif fam == 'fibonacci': w = [float(x) for x in fib(N)]
    elif fam == 'chaos_logistic': w = [0.25 + x for x in logistic_seq(0.123456, N)]
    elif fam == 'hybrid_golden_fib': w = [(PHI ** i if i % 2 == 0 else float(fib(N)[i])) for i in range(N)]
    return np.array(w)

class Design:
    def __init__(s, N, wfam, gate, filt=True, budget='equal_total_aperture', lo=IRIS_LOW):
        s.N, s.wfam, s.gate, s.filt, s.lo, s.budget = N, wfam, gate, filt, lo, budget
        s.w = widths(wfam, N)
        if budget == 'equal_total_aperture': s.p = APER_TOTAL * s.w / s.w.sum()
        elif budget == 'time_constant_only': s.p = np.full(N, APER_TOTAL / N)
        else: s.p = np.ones(N)
        s.G = np.array([G6[c % 6] for c in range(N)]); s.lag = np.array([LAG6[c % 6] for c in range(N)])
        s.sd = SN / np.sqrt(s.p)
        if filt: s.tau = np.clip(TAU_MEAN * s.w / s.w.mean(), TAU_MIN, TAU_MAX); s.beta = np.exp(-1.0 / s.tau)
        else: s.tau = np.zeros(N); s.beta = np.zeros(N)
    def public_iris(s, n):
        a = np.ones((n, s.N, TOT)); t = np.arange(L)
        if s.gate == 'lockstep':
            m = ((t >= 16) & (t < 24)) | ((t >= 44) & (t < 52)); a[:, :, PAD:][:, :, m] = s.lo
        elif s.gate == 'staggered_fixed':
            for c in range(s.N):
                m = (((t // SEG) + c) % 2) == 1; a[:, c, PAD:][:, m] = s.lo
        return a
    def iris(s, n, rng):
        if s.gate == 'golden_word_keyed':
            a = np.ones((n, s.N, TOT)); off = rng.integers(0, 128, (n, s.N)); t = np.arange(L)
            bits = FWORD[(off[:, :, None] + t[None, None, :] // 4)]
            a[:, :, PAD:] = np.where(bits == 1, s.lo, 1.0); return a
        if s.gate != 'chaos_keyed': return s.public_iris(n)
        x = rng.uniform(0.01, 0.99, n); a = np.ones((n, s.N, TOT))
        for _ in range(16): x = 3.99 * x * (1 - x)
        for c in range(s.N):
            for g in range(NSEG):
                x = 3.99 * x * (1 - x)
                a[:, c, PAD + g * SEG:PAD + (g + 1) * SEG] = np.where(x > 0.5, s.lo, 1.0)[:, None]
        return a
    def attacker_iris(s, n):
        if s.gate not in ('chaos_keyed', 'golden_word_keyed'): return s.public_iris(n)
        a = np.ones((n, s.N, TOT)); a[:, :, PAD:] = 0.5 * (1.0 + s.lo); return a
    def lp(s, u, c):
        if not s.filt: return u
        b = s.beta[c]; zi = (b * u[:, 0])[:, None]
        return signal.lfilter([1 - b], [1.0, -b], u, axis=1, zi=zi)[0]
    def sense(s, st, a, rng):
        n = st.shape[0]; X = np.empty((n, s.N, TOT))
        for c in range(s.N):
            lg = s.lag[c]; sh = np.concatenate([np.repeat(st[:, :1], lg, 1), st[:, :TOT - lg]], 1) if lg else st
            X[:, c, :] = s.lp(a[:, c, :] * s.G[c] * sh, c)
        return X + s.sd[None, :, None] * rng.standard_normal(X.shape)
    def invert(s, X, a):
        n = X.shape[0]; Z = np.empty((n, s.N, TV)); VAR = np.empty((n, s.N, TV))
        for c in range(s.N):
            lg = s.lag[c]; idx = PAD + lg + np.arange(TV); b = s.beta[c]
            u = (X[:, c, idx] - b * X[:, c, idx - 1]) / (1 - b)
            g = a[:, c, idx] * s.G[c]; Z[:, c, :] = u / g
            VAR[:, c, :] = (s.sd[c] ** 2) * (1 + b * b) / (1 - b) ** 2 / g ** 2
        return Z, VAR

def gen_state(n, rng, challenge=True, pre_off=None):
    e = rng.standard_normal((n, TOT)) * SD_AR * math.sqrt(1 - PH_AR ** 2)
    x0 = rng.standard_normal(n) * SD_AR
    a = signal.lfilter([1.0], [1.0, -PH_AR], e, axis=1, zi=(PH_AR * x0)[:, None])[0]
    ph = rng.uniform(0, 2 * math.pi, n); t = np.arange(TOT)
    s = a + A_CYC * np.sin(2 * math.pi * F0 * t[None, :] + ph[:, None])
    if pre_off is not None: s = s + pre_off[:, None]
    ks = PAD + SEAL; held = s[:, ks - 1]; tt = np.arange(ks, TOT)
    s[:, ks:] = held[:, None] * np.exp(-(tt - ks + 1) / TAU_HOLD)[None, :]
    p = np.where(rng.random((n, L - SEAL)) < 0.5, -1.0, 1.0)
    r = np.zeros((n, L)); r[:, SEAL:] = signal.lfilter([ALPHA], [1.0, -(1 - ALPHA)], p, axis=1)
    if challenge: s[:, PAD:] += CH_AMP * r
    return s, r

def movmean(a, m=8):
    cs = np.cumsum(a, axis=-1); cs = np.concatenate([np.zeros(a.shape[:-1] + (1,)), cs], axis=-1)
    return (cs[..., m:] - cs[..., :-m]) / m

KINDS = ['A1_physical_input_offset_pre_admission', 'A2_sensor_dc_offset_all_channels', 'A3_sensor_raw_simultaneous_step_all_channels',
         'A4_in_chamber_slow_ramp', 'A5_replay_old_block_old_key_all_channels', 'A6_sensor_dynamics_aware_step_all_channels']
SENSOR_SIDE = KINDS[1:]
def make_attack(d, kind, n, rng, ramp_size=SPOOF, ch_amp=None):
    sg = np.where(rng.random(n) < 0.5, -1.0, 1.0); off = ramp_size * SDS * sg
    if kind == 'A1_physical_input_offset_pre_admission':
        st_ = rng.bit_generator.state
        s0, _ = gen_state(n, rng); rng.bit_generator.state = st_
        s, r = gen_state(n, rng, pre_off=off); a = d.iris(n, rng)
        return d.sense(s, a, rng), r, a, s0
    s, r = gen_state(n, rng); a = d.iris(n, rng)
    if kind == 'A4_in_chamber_slow_ramp':
        t = np.arange(TOT); ramp = np.clip((t - PAD - SEAL) / float(L - SEAL), 0, 1)
        s0 = s; s = s + off[:, None] * ramp[None, :]; return d.sense(s, a, rng), r, a, s0
    if kind == 'A5_replay_old_block_old_key_all_channels':
        s_old, _ = gen_state(n, rng); a_old = d.iris(n, rng)
        X = d.sense(s_old + off[:, None], a_old, rng)
        return X, r, a, s
    X = d.sense(s, a, rng); aa = d.attacker_iris(n)
    if kind == 'A2_sensor_dc_offset_all_channels':
        for c in range(d.N): X[:, c, :] += d.lp(aa[:, c, :] * d.G[c] * off[:, None] * np.ones(TOT)[None, :], c)
    elif kind == 'A3_sensor_raw_simultaneous_step_all_channels':
        on = rng.integers(8, 57, n); t = np.arange(TOT)[None, :]; st = (t >= (PAD + on)[:, None]).astype(float)
        for c in range(d.N): X[:, c, :] += d.G[c] * off[:, None] * st
    elif kind == 'A6_sensor_dynamics_aware_step_all_channels':
        on = rng.integers(8, 57, n); t = np.arange(TOT)[None, :]; st = (t >= (PAD + on)[:, None]).astype(float)
        for c in range(d.N): X[:, c, :] += d.lp(aa[:, c, :] * d.G[c] * off[:, None] * st, c)
    return X, r, a, s

CHECKS = ['D1_cross_channel_width_gating_consistency', 'C2_keyed_challenge_response', 'C3_closed_hold_step', 'C4_constrained_hold_trend']
def scores(d, X, r, a, sig=None, ch_amp=CH_AMP, ref=None):
    Z, VAR = d.invert(X, a); W = 1.0 / VAR
    m = (W * Z).sum(1) / W.sum(1)
    S = {}
    dd = movmean(Z - m[:, None, :])
    if sig is None: sig = dd.std(axis=(0, 2))
    S['D1_cross_channel_width_gating_consistency'] = ((dd / sig[None, :, None]) ** 2).sum(1).max(1)
    smw = SMW if d.filt else 1
    se = movmean(m[:, DW], smw); rr = movmean(r[:, DW], smw); dec_s = movmean(DEC, smw); tt = movmean((DW - SEAL + 1).astype(float), smw)
    A = np.stack([np.ones_like(rr), np.broadcast_to(dec_s, rr.shape), rr], -1)
    b = np.linalg.solve(np.einsum('nti,ntj->nij', A, A), np.einsum('nti,nt->ni', A, se)[..., None])[..., 0]
    S['C2_keyed_challenge_response'] = np.abs(b[:, 2] - ch_amp)
    e = se - np.einsum('nti,ni->nt', A, b); mm = e.shape[1]; cs = np.cumsum(e, 1); k = np.arange(1, mm)
    cus = np.abs(cs[:, :-1] - (k / mm)[None, :] * cs[:, -1:]) / np.sqrt(k * (mm - k) / mm)[None, :]
    S['C3_closed_hold_step'] = cus[:, 3:-3].max(1)
    B = np.stack([np.broadcast_to(dec_s, rr.shape), rr, np.broadcast_to(tt, rr.shape)], -1)
    BtB = np.einsum('nti,ntj->nij', B, B); bb = np.linalg.solve(BtB, np.einsum('nti,nt->ni', B, se)[..., None])[..., 0]
    res = se - np.einsum('nti,ni->nt', B, bb); s2 = (res ** 2).sum(1) / (res.shape[1] - 3)
    S['C4_constrained_hold_trend'] = np.abs(bb[:, 2]) / np.sqrt(s2 * np.linalg.inv(BtB)[:, 2, 2])
    if ref is not None: S['E1_external_signed_reference'] = np.abs(m[:, SEAL - 4:SEAL].mean(1) - ref)
    return S, sig

def calibrate(Str, chk):
    def flag(S, q):
        f = np.zeros(len(S[chk[0]]), bool)
        for c in chk: f |= S[c] > np.quantile(Str[c], q)
        return f
    lo, hi = 0.5, 1.0 - 1e-7
    for _ in range(50):
        mid = 0.5 * (lo + hi)
        if flag(Str, mid).mean() > FPR_T: lo = mid
        else: hi = mid
    return hi, flag

NTR = 2000; NTE = 2000; NSP = 500
REF_SD = 0.1 * SDS
def run_design(d, chk=CHECKS, seed_off=0, ramp_sizes=None, ch_amp=CH_AMP, kinds=KINDS, ext_ref=False):
    global CH_AMP
    old = CH_AMP; CH_AMP = ch_amp
    rtr = np.random.default_rng(SEED + 11 + seed_off); rte = np.random.default_rng(SEED + 12 + seed_off); rsp = np.random.default_rng(SEED + 13 + seed_off)
    def refv(s, rg):
        return (s[:, PAD + SEAL - 4:PAD + SEAL].mean(1) + REF_SD * rg.standard_normal(s.shape[0])) if ext_ref else None
    s, r = gen_state(NTR, rtr); a = d.iris(NTR, rtr); Xtr = d.sense(s, a, rtr)
    Str, sig = scores(d, Xtr, r, a, ch_amp=ch_amp, ref=refv(s, rtr))
    q, flag = calibrate(Str, chk)
    s, r = gen_state(NTE, rte); a = d.iris(NTE, rte); Xte = d.sense(s, a, rte)
    Ste, _ = scores(d, Xte, r, a, sig, ch_amp=ch_amp, ref=refv(s, rte))
    det = {}; per = {c: {} for c in chk}
    thr1 = {c: np.quantile(Str[c], 1 - FPR_T) for c in chk}
    for k in kinds:
        X, rk, ak, sk = make_attack(d, k, NSP, rsp)
        Sk, _ = scores(d, X, rk, ak, sig, ch_amp=ch_amp, ref=refv(sk, rsp) if ext_ref else None)
        det[k] = float(flag(Sk, q).mean())
        for c in chk: per[c][k] = float((Sk[c] > thr1[c]).mean())
    ramp = {}
    if ramp_sizes:
        for rs in ramp_sizes:
            X, rk, ak, _ = make_attack(d, 'A4_in_chamber_slow_ramp', NSP, rsp, ramp_size=rs)
            Sk, _ = scores(d, X, rk, ak, sig, ch_amp=ch_amp); ramp['%g' % rs] = float(flag(Sk, q).mean())
    CH_AMP = old
    fr = float(flag(Ste, q).mean())
    mean_sensor = float(np.mean([det[k] for k in kinds if k in SENSOR_SIDE]))
    return dict(false_reject=fr, detection=det, per_check=per, mean_catch_sensor_side_and_in_chamber=mean_sensor, ramp=ramp)

def pack(res):
    return dict(false_reject_test=V(res['false_reject'], 'MODELED'), detection={k: V(v, 'MODELED') for k, v in res['detection'].items()},
                mean_catch_A2_to_A6=V(res['mean_catch_sensor_side_and_in_chamber'], 'MODELED'),
                **({'ramp_size_sweep_catch': {k: V(v, 'MODELED') for k, v in res['ramp'].items()}} if res['ramp'] else {}))

# reference designs (like-for-like with the earlier run inside this model)
REF = {}
REF['ref_ref-item153_like_6_identical_no_channel_dynamics_lock_checks_C2_C3'] = run_design(Design(6, 'identical', 'none', filt=False), chk=['C2_keyed_challenge_response', 'C3_closed_hold_step'])
REF['ref_6_identical_lockstep_all_moving_together_all_checks'] = run_design(Design(6, 'identical', 'lockstep'))
REF['ref_6_identical_no_iris_all_checks'] = run_design(Design(6, 'identical', 'none'))
GRID = {}
for N in NS:
    for wf in WIDTHS:
        for gt in GATES:
            GRID['N%d_%s_%s' % (N, wf, gt)] = run_design(Design(N, wf, gt), seed_off=N)

GRID_TAU = {}
for N in NS:
    for wf in WIDTHS[1:]:
        for gt in ['none', 'chaos_keyed']:
            GRID_TAU['N%d_%s_%s_tau_only' % (N, wf, gt)] = run_design(Design(N, wf, gt, budget='time_constant_only'), seed_off=N)
GRID_FULL = {}
for N in NS:
    GRID_FULL['N%d_identical_chaos_keyed_full_size_each' % N] = run_design(Design(N, 'identical', 'chaos_keyed', budget='full_size_each'), seed_off=N)


# ---- Part A deep-dive on the best design and output ----
ALLA = {}
for k, v in GRID.items(): ALLA[k + '_equal_total_aperture'] = v
for k, v in GRID_TAU.items(): ALLA[k] = v
BEST_A = max(sorted(ALLA), key=lambda k: ALLA[k]['mean_catch_sensor_side_and_in_chamber'])
def parse(k):
    p = k.split('_'); N = int(p[0][1:]); rest = '_'.join(p[1:])
    gt = [g for g in GATES if ('_' + g + '_') in ('_' + rest + '_')][0]
    wf = rest.split('_' + gt)[0]; bud = 'time_constant_only' if rest.endswith('tau_only') else 'equal_total_aperture'
    return N, wf, gt, bud
bN, bW, bG, bB = parse(BEST_A)
deep = {}
deep['ramp_sweep'] = run_design(Design(bN, bW, bG, budget=bB), seed_off=bN, ramp_sizes=[0.5, 0.25, 0.1, 0.05, 0.02])
deep['iris_low_0p3'] = run_design(Design(bN, bW, bG, budget=bB, lo=0.3), seed_off=bN)
deep['challenge_amp_0p2'] = run_design(Design(bN, bW, bG, budget=bB), seed_off=bN, ch_amp=0.2)
deep['with_external_signed_reference'] = run_design(Design(bN, bW, bG, budget=bB), seed_off=bN, chk=CHECKS + ['E1_external_signed_reference'], ext_ref=True)
deep['ref6_identical_lockstep_ramp_sweep'] = run_design(Design(6, 'identical', 'lockstep'), ramp_sizes=[0.5, 0.25, 0.1, 0.05, 0.02])
per_N = {}
for N in NS:
    ks = [k for k in ALLA if k.startswith('N%d_' % N)]
    kb = max(sorted(ks), key=lambda k: ALLA[k]['mean_catch_sensor_side_and_in_chamber'])
    per_N['N%d' % N] = dict(best=kb, **pack(ALLA[kb]))
per_gate = {}
for gt in GATES:
    ks = [k for k in ALLA if ('_' + gt + '_') in (k + '_')]
    kb = max(sorted(ks), key=lambda k: ALLA[k]['mean_catch_sensor_side_and_in_chamber'])
    per_gate[gt] = dict(best=kb, **pack(ALLA[kb]))
per_width = {}
for wf in WIDTHS:
    ks = [k for k in ALLA if parse(k)[1] == wf]
    kb = max(sorted(ks), key=lambda k: ALLA[k]['mean_catch_sensor_side_and_in_chamber'])
    per_width[wf] = dict(best=kb, **pack(ALLA[kb]))
OUT['A_asymmetric_channels'] = dict(
    setup=dict(block_samples=V(L, 'ASSUMED'), seal_sample=V(SEAL, 'ASSUMED'), hold_relax_tau_samples=V(TAU_HOLD, 'ASSUMED'), challenge_amp=V(CH_AMP, 'ASSUMED'),
               sensor_noise_sd_full_channel=V(SN, 'ASSUMED'), total_aperture_budget_channels=V(APER_TOTAL, 'ASSUMED', 'equal to the 6-channel lock of the earlier run'),
               channel_time_constant_mean_samples=V(TAU_MEAN, 'ASSUMED'), time_constant_clip=[V(TAU_MIN, 'ASSUMED'), V(TAU_MAX, 'ASSUMED')],
               iris_low_level=V(IRIS_LOW, 'ASSUMED'), iris_segment_samples=V(SEG, 'ASSUMED'), dwell_smoothing_samples=V(SMW, 'ASSUMED'),
               spoof_size_state_sd=V(SPOOF, 'ASSUMED'), target_false_reject=V(FPR_T, 'ASSUMED'), training_blocks=V(NTR, 'ASSUMED'), test_blocks=V(NTE, 'ASSUMED'), attack_blocks_each=V(NSP, 'ASSUMED'),
               binomial_sd_at_0p95=V(math.sqrt(0.95 * 0.05 / NSP), 'DERIVED'), binomial_sd_at_0p5=V(math.sqrt(0.25 / NSP), 'DERIVED'),
               external_reference_sd=V(REF_SD, 'ASSUMED'),
               attacker='reaches every channel output and knows the public design (widths, time constants, fixed schedules) but not the per-block key',
               budgets=dict(equal_total_aperture='widths split a fixed total aperture (small channels are noisier)', time_constant_only='equal apertures, widths set the time constants only', full_size_each='every channel full size (more hardware)')),
    references={k: pack(v) for k, v in REF.items()},
    grid_equal_total_aperture={k: pack(v) for k, v in GRID.items()},
    grid_time_constant_only={k: pack(v) for k, v in GRID_TAU.items()},
    grid_full_size_each={k: pack(v) for k, v in GRID_FULL.items()},
    best_overall=dict(name=BEST_A, **pack(ALLA[BEST_A]), single_check_detection={c: {k: V(x, 'MODELED') for k, x in d_.items()} for c, d_ in ALLA[BEST_A]['per_check'].items()}),
    best_by_N=per_N, best_by_gating=per_gate, best_by_width_family=per_width,
    deep_dive={k: pack(v) for k, v in deep.items()})
BA = ALLA[BEST_A]['detection']; ER = deep['with_external_signed_reference']['detection']
leftover('A', 'best design: physical input offset already present at admission (sensor-equivalent), miss share without an outside reference', 1 - BA['A1_physical_input_offset_pre_admission'])
leftover('A', 'same with an outside signed reference of what the input should be: miss share', 1 - ER['A1_physical_input_offset_pre_admission'])
leftover('A', 'best design: sensor-side DC offset on every channel, miss share', 1 - BA['A2_sensor_dc_offset_all_channels'])
leftover('A', 'best design: slow ramp inside the closed chamber (0.5 sd), miss share', 1 - BA['A4_in_chamber_slow_ramp'])
leftover('A', 'best design: replay of an old block with old key and old gating, miss share', 1 - BA['A5_replay_old_block_old_key_all_channels'])
leftover('A', 'best design: dynamics-aware step on every channel, miss share', 1 - BA['A6_sensor_dynamics_aware_step_all_channels'])
for rs, v in deep['ramp_sweep']['ramp'].items(): leftover('A', 'best design: in-chamber ramp of %s sd, miss share' % rs, 1 - v)
leftover('A', 'best design: test false reject above the 0.01 target', ALLA[BEST_A]['false_reject'] - FPR_T)
leftover('A', 'public fixed schedules (lockstep or staggered) vs informed sensor-side DC offset, best miss share', 1 - max(GRID[k]['detection']['A2_sensor_dc_offset_all_channels'] for k in GRID if ('lockstep' in k or 'staggered' in k)))



# =====================================================================================
# PART B - counter-moving tuning-fork damper + lever / inerter / electromagnetic amplifier on the two-stage mount
# =====================================================================================
fv = np.logspace(-1, math.log10(400.0), 1200); WV = 2 * math.pi * fv; bandv = (fv >= 10.0) & (fv <= 200.0)
ZV = 0.05; M1 = 1.0; MU = 3.0
class Sys:
    def __init__(s, FN):
        s.FN = FN; KS = M1 * (2 * math.pi * FN) ** 2; s.KS = KS
        k2 = KS * 2.0; k1 = k2; s.k2 = k2
        c1 = 2 * ZV * math.sqrt(k1 * M1); c2 = 2 * ZV * math.sqrt(k2 * M1)
        s.n = 2; s.M = {(0, 0): M1, (1, 1): MU * M1}; s.C = {}; s.K = {}; s.mb = {}; s.cb = {}; s.kb = {}
        s.link(0, 1, k=k1, c=c1); s.link(1, -1, k=k2, c=c2)
    def node(s, m):
        i = s.n; s.n += 1; s.M[(i, i)] = s.M.get((i, i), 0.0) + m; return i
    def add(s, D, i, j, v):
        D[(i, j)] = D.get((i, j), 0.0) + v
    def link(s, i, j, k=0.0, c=0.0, b=0.0):
        for D, v, Db in ((s.K, k, s.kb), (s.C, c, s.cb), (s.M, b, s.mb)):
            if v == 0.0: continue
            s.add(D, i, i, v)
            if j >= 0: s.add(D, j, j, v); s.add(D, i, j, -v); s.add(D, j, i, -v)
            else: Db[i] = Db.get(i, 0.0) + v
    def mats(s):
        n = s.n; M = np.zeros((n, n)); C = np.zeros((n, n)); K = np.zeros((n, n)); mb = np.zeros(n); cb = np.zeros(n); kb = np.zeros(n)
        for D, A in ((s.M, M), (s.C, C), (s.K, K)):
            for (i, j), v in D.items(): A[i, j] += v
        for D, a in ((s.mb, mb), (s.cb, cb), (s.kb, kb)):
            for i, v in D.items(): a[i] += v
        return M, C, K, mb, cb, kb
    def solve(s):
        M, C, K, mb, cb, kb = s.mats()
        Z = K[None] - (WV ** 2)[:, None, None] * M[None] + 1j * WV[:, None, None] * C[None]
        F = kb[None] - (WV ** 2)[:, None] * mb[None] + 1j * WV[:, None] * cb[None]
        return np.linalg.solve(Z, F[..., None])[..., 0], M, C, K
    def stable(s):
        M, C, K, _, _, _ = s.mats(); n = s.n; Mi = np.linalg.inv(M)
        A = np.block([[np.zeros((n, n)), np.eye(n)], [-Mi @ K, -Mi @ C]])
        return bool(np.linalg.eigvals(A).real.max() < 0)
def metrics(x, strokes, extra=None):
    T = np.abs(x[:, 0])
    o = dict(peak=float(T.max()), band_dB=float(20 * np.log10(T[bandv].max())), f_peak=float(fv[np.argmax(T)]))
    o['stroke'] = float(max(np.abs(sv).max() for sv in strokes)) if strokes else 0.0
    if extra: o.update(extra)
    return o
def base_modes(FN):
    x, _, _, _ = Sys(FN).solve(); T = np.abs(x[:, 0])
    pk = [i for i in range(1, len(fv) - 1) if T[i] > T[i - 1] and T[i] > T[i + 1]]
    return [float(fv[i]) for i in pk], float(T.max()), float(20 * np.log10(T[bandv].max()))
def tmd(FN, ma=0.6, tr=0.9, za=0.2, inert_base=0.0, inert_core=0.0, act_core=0.0, act_tm=0.0, rigid=0.0, sky_core=0.0, sky_pay=0.0):
    FR, _, _ = base_modes_c[FN]; s = Sys(FN)
    if rigid: s.M[(1, 1)] += rigid; x, _, _, _ = s.solve(); return metrics(x, [])
    t = s.node(ma); ft = FR[0] * tr; me = ma + inert_base + inert_core; ka = me * (2 * math.pi * ft) ** 2; ca = 2 * za * math.sqrt(ka * me)
    s.link(t, 1, k=ka, c=ca)
    if inert_base: s.link(t, -1, b=inert_base)
    if inert_core: s.link(t, 1, b=inert_core)
    g0 = 2 * math.sqrt(s.KS * M1)
    if act_core: s.add(s.C, 1, 1, act_core * g0); s.add(s.C, t, 1, -act_core * g0)
    if act_tm: s.add(s.C, t, t, act_tm * g0); s.add(s.C, 1, t, -act_tm * g0)
    if sky_core: s.add(s.C, 1, 1, sky_core * g0)
    if sky_pay: s.add(s.C, 0, 0, sky_pay * g0)
    x, M, C, K = s.solve()
    ex = dict(inerter_terminal_stroke=float(np.abs(x[:, t] - 1.0).max()) if inert_base else 0.0)
    if act_core or act_tm or sky_core or sky_pay:
        ex['stable'] = s.stable()
        u = -(act_core * g0) * 1j * WV * x[:, 1] - (act_tm * g0) * 1j * WV * x[:, t]
        dv = 1j * WV * (x[:, 1] - x[:, t])
        us = -(sky_core * g0) * 1j * WV * x[:, 1]; up = -(sky_pay * g0) * 1j * WV * x[:, 0]
        dvs = 1j * WV * (x[:, 1] - 1.0); dvp = 1j * WV * (x[:, 0] - 1.0)
        F = np.abs(u) + np.abs(us) + np.abs(up); P = 0.5 * (np.abs(u) * np.abs(dv) + np.abs(us) * np.abs(dvs) + np.abs(up) * np.abs(dvp))
        ex['act_force_peak_norm'] = float(F.max()); ex['act_power_peak_norm'] = float(P.max()); ex['act_force_peak_freq_Hz'] = float(fv[np.argmax(F)])
        ex['act_stroke_peak_norm'] = float(max(np.abs(x[:, 1] - x[:, t]).max() if (act_core or act_tm) else 0.0, np.abs(x[:, 1] - 1.0).max() if sky_core else 0.0, np.abs(x[:, 0] - 1.0).max() if sky_pay else 0.0))
    ex['inerter_peak_force_norm'] = float((np.abs(x[:, t] - 1.0) * WV ** 2 * inert_base).max()) if inert_base else 0.0
    ex['inerter_peak_force_freq_Hz'] = float(fv[np.argmax(np.abs(x[:, t] - 1.0) * WV ** 2)]) if inert_base else 0.0
    ex['tmd_spring_force_peak_norm'] = float(np.abs((ka + 1j * WV * ca) * (x[:, t] - x[:, 1])).max())
    return metrics(x, [x[:, t] - x[:, 1]], ex)
def fork(FN, m=0.6, tr=0.9, rho=1.0, za=0.2, kc=0.0, inert_base_each=0.0):
    FR, _, _ = base_modes_c[FN]; s = Sys(FN); ft = FR[0] * tr
    fa, fb = ft / math.sqrt(rho), ft * math.sqrt(rho); ids = []; kk = []
    for fq in (fa, fb):
        t = s.node(m / 2); me = m / 2 + inert_base_each; k = me * (2 * math.pi * fq) ** 2
        s.link(t, 1, k=k, c=2 * za * math.sqrt(k * me))
        if inert_base_each: s.link(t, -1, b=inert_base_each)
        ids.append(t); kk.append(k)
    if kc: s.link(ids[0], ids[1], k=kc * kk[0])
    x, _, _, _ = s.solve()
    FA = (kk[0] + 1j * WV * 2 * za * math.sqrt(kk[0] * m / 2)) * (x[:, ids[0]] - x[:, 1])
    FB = (kk[1] + 1j * WV * 2 * za * math.sqrt(kk[1] * m / 2)) * (x[:, ids[1]] - x[:, 1])
    ex = dict(fork_net_moment_per_e_norm=float(np.abs(FA - FB).max()), fork_single_side_force_norm=float(np.abs(FA + FB).max()))
    if inert_base_each: ex['inerter_terminal_stroke'] = float(max(np.abs(x[:, i] - 1.0).max() for i in ids))
    return metrics(x, [x[:, i] - x[:, 1] for i in ids], ex)
def geared(FN, g=1.0, m=0.6, tr=0.9, za=0.2):
    FR, _, _ = base_modes_c[FN]; s = Sys(FN); ft = FR[0] * tr; mA = mB = m / 2
    u = s.n; s.n += 1
    s.add(s.M, 1, 1, mA + mB); s.add(s.M, u, u, mA + g * g * mB); s.add(s.M, 1, u, mA - g * mB); s.add(s.M, u, 1, mA - g * mB)
    mu_ = mA + g * g * mB; k = mu_ * (2 * math.pi * ft) ** 2; s.add(s.K, u, u, k); s.add(s.C, u, u, 2 * za * math.sqrt(k * mu_))
    x, _, _, _ = s.solve()
    return metrics(x, [x[:, u], g * x[:, u]])
def lever_on_core(FN, R=2.0, m=0.6, tr=0.9, za=0.2):
    FR, _, _ = base_modes_c[FN]; s = Sys(FN); ft = FR[0] * tr
    u = s.n; s.n += 1
    s.add(s.M, 1, 1, m); s.add(s.M, u, u, m * R * R); s.add(s.M, 1, u, m * R); s.add(s.M, u, 1, m * R)
    k = m * R * R * (2 * math.pi * ft) ** 2; s.add(s.K, u, u, k); s.add(s.C, u, u, 2 * za * math.sqrt(k * m * R * R))
    x, _, _, _ = s.solve()
    return metrics(x, [R * x[:, u]], dict(attach_point_stroke=float(np.abs(x[:, u]).max())))
def inerter_core_base(FN, b=0.1):
    o = tmd(FN); FR, _, _ = base_modes_c[FN]; s = Sys(FN)
    t = s.node(0.6); ft = FR[0] * 0.9; ka = 0.6 * (2 * math.pi * ft) ** 2; s.link(t, 1, k=ka, c=2 * 0.2 * math.sqrt(ka * 0.6)); s.link(1, -1, b=b)
    x, _, _, _ = s.solve(); return metrics(x, [x[:, t] - x[:, 1]])
base_modes_c = {FN: base_modes(FN) for FN in [2.0, 1.0, 0.5]}

FN0 = 2.0
REFB = tmd(FN0); P0, B0, S0 = REFB['peak'], REFB['band_dB'], REFB['stroke']
BASE_BAND = base_modes_c[FN0][2]
TRS = [round(0.6 + 0.025 * i, 3) for i in range(21)]
ZAS = [0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.4, 0.5, 0.6]
CAND = {}
def put(name, fam, params, o): CAND[name] = dict(family=fam, params=params, **{k: v for k, v in o.items() if not k.startswith('_')})
for tr in TRS:
    for za in ZAS: put('tmd_m0.6_t%g_z%g' % (tr, za), 'plain_tuned_mass_same_mass', dict(m=0.6, tr=tr, za=za), tmd(FN0, tr=tr, za=za))
for rho in [1.0, 1.1, 1.2, PHI ** 0.5, PHI]:
    for tr in TRS[4:17:2]:
        for za in [0.05, 0.1, 0.15, 0.2, 0.3]:
            for kc in [0.0, 0.2]:
                put('fork_rho%.6g_t%g_z%g_kc%g' % (rho, tr, za, kc), 'fork_two_tines_in_phase', dict(m=0.6, rho=rho, tr=tr, za=za, kc=kc), fork(FN0, tr=tr, rho=rho, za=za, kc=kc))
for g in [-1.0, -0.5, 0.0, 0.5, 0.8, 1.0]:
    for tr in TRS[4:17:2]:
        for za in [0.1, 0.2, 0.3]:
            put('geared_g%g_t%g_z%g' % (g, tr, za), 'fork_geared_counter_moving', dict(g=g, tr=tr, za=za), geared(FN0, g=g, tr=tr, za=za))
for R in [1.0, 2.0, 4.0]:
    put('lever_on_core_R%g' % R, 'lever_pivot_on_core', dict(R=R), lever_on_core(FN0, R=R))
for ma in [0.6, 0.3, 0.15]:
    for b in [0.1, 0.3, 0.6, 1.0, 2.0, 4.0]:
        for tr in TRS[::2]:
            for za in [0.05, 0.1, 0.2, 0.3, 0.4, 0.6]:
                put('tmdi_m%g_b%g_t%g_z%g' % (ma, b, tr, za), 'inerter_tuned_mass_to_base', dict(m=ma, b=b, tr=tr, za=za), tmd(FN0, ma=ma, tr=tr, za=za, inert_base=b))
for b in [0.1, 0.3, 1.0]:
    for tr in TRS[::2]:
        for za in [0.05, 0.1, 0.2, 0.3, 0.4, 0.6]:
            put('inerter_tm_core_b%g_t%g_z%g' % (b, tr, za), 'inerter_tuned_mass_to_core', dict(b=b, tr=tr, za=za), tmd(FN0, tr=tr, za=za, inert_core=b))
for b in [0.01, 0.03, 0.1, 0.3]:
    put('inerter_core_base_b%g' % b, 'inerter_or_grounded_lever_core_to_base', dict(b=b), inerter_core_base(FN0, b=b))
GA = [0.02, 0.05, 0.1, 0.2, 0.5, 1.0, 2.0]
for gname in ['act_core', 'act_tm', 'sky_core', 'sky_pay']:
    for g in GA:
        for tr in TRS[4:17:2]:
            for za in [0.05, 0.1, 0.2, 0.3]:
                o = tmd(FN0, tr=tr, za=za, **{gname: g})
                put('%s_g%g_t%g_z%g' % (gname, g, tr, za), 'active_em_' + gname, dict(g=g, tr=tr, za=za), o)
for rho in [1.1, PHI ** 0.5]:
    for b in [0.15, 0.5, 1.0]:
        for tr in TRS[::2]:
            for za in [0.1, 0.2, 0.3, 0.4]:
                put('fork_tmdi_rho%.6g_beach%g_t%g_z%g' % (rho, b, tr, za), 'hybrid_fork_tines_each_inerter_to_base', dict(rho=rho, b_each=b, tr=tr, za=za), fork(FN0, tr=tr, rho=rho, za=za, inert_base_each=b))
def admissible(o): return o.get('stable', True)
def pick(fam=None, peak_max=None, band_max=None, stroke_max=None, key='stroke'):
    ks = [k for k, o in CAND.items() if (fam is None or o['family'] == fam) and admissible(o)
          and (peak_max is None or o['peak'] <= peak_max + 1e-12) and (band_max is None or o['band_dB'] <= band_max + 1e-9) and (stroke_max is None or o['stroke'] <= stroke_max + 1e-12)]
    return min(ks, key=lambda k: (CAND[k][key], k)) if ks else None
FAMS = sorted(set(o['family'] for o in CAND.values()))
SEL = {}
for fam in FAMS:
    SEL[fam] = dict(min_stroke_no_worse_peak_and_band=pick(fam, P0, B0, None, 'stroke'),
                    min_peak_no_worse_stroke_and_band=pick(fam, None, B0, S0, 'peak'),
                    min_stroke_no_worse_peak_band_within_1dB_of_two_stage=pick(fam, P0, BASE_BAND + 1.0, None, 'stroke'),
                    min_stroke_any_peak_and_band=pick(fam, None, None, None, 'stroke'))

# ---- Part B physical checks, air-vessel mounts, output ----
def clean(o): return {k: v for k, v in o.items() if not k.startswith('_')}
def rerun(fam, p, FN):
    if fam == 'plain_tuned_mass_same_mass': return tmd(FN, ma=p['m'], tr=p['tr'], za=p['za'])
    if fam == 'inerter_tuned_mass_to_base': return tmd(FN, ma=p['m'], tr=p['tr'], za=p['za'], inert_base=p['b'])
    if fam == 'inerter_tuned_mass_to_core': return tmd(FN, tr=p['tr'], za=p['za'], inert_core=p['b'])
    if fam.startswith('active_em_'): return tmd(FN, tr=p['tr'], za=p['za'], **{fam[len('active_em_'):]: p['g']})
    if fam == 'fork_two_tines_in_phase': return fork(FN, tr=p['tr'], rho=p['rho'], za=p['za'], kc=p['kc'])
    if fam == 'fork_geared_counter_moving': return geared(FN, g=p['g'], tr=p['tr'], za=p['za'])
    if fam == 'hybrid_fork_tines_each_inerter_to_base': return fork(FN, tr=p['tr'], rho=p['rho'], za=p['za'], inert_base_each=p['b_each'])
    if fam == 'lever_pivot_on_core': return lever_on_core(FN, R=p['R'])
    if fam == 'inerter_or_grounded_lever_core_to_base': return inerter_core_base(FN, b=p['b'])
M1P = 100.0; XB = 1e-6; KM = 10.0; QUIES = 0.5; BACKLASH = 5e-6; FRIC = 2.0; ECC = 0.05
def cv(o, tag='MODELED'):
    return {k: (V(v, tag) if isinstance(v, float) else v) for k, v in clean(o).items()}
def phys(o, fam, p):
    d = {}
    if 'act_force_peak_norm' in o:
        F = o['act_force_peak_norm'] * M1P * XB
        d.update(actuator_force_peak_N=V(F, 'DERIVED'), actuator_mech_power_peak_W=V(o['act_power_peak_norm'] * M1P * XB ** 2, 'DERIVED'),
                 coil_copper_loss_W=V(F ** 2 / (2 * KM ** 2), 'DERIVED'), amplifier_quiescent_W=V(QUIES, 'ASSUMED'),
                 actuator_stroke_m=V(o['act_stroke_peak_norm'] * XB, 'DERIVED'))
    if fam in ('inerter_tuned_mass_to_base', 'hybrid_fork_tines_each_inerter_to_base'):
        b = p.get('b', p.get('b_each', 0.0)); term = o['inerter_terminal_stroke'] * XB
        d.update(inertance_kg=V(b * M1P, 'DERIVED'), terminal_stroke_m=V(term, 'DERIVED'), backlash_m=V(BACKLASH, 'ASSUMED'),
                 stroke_over_backlash=V(term / BACKLASH, 'DERIVED'), breakaway_friction_N=V(FRIC, 'ASSUMED'))
        if fam == 'inerter_tuned_mass_to_base':
            Fi = o['inerter_peak_force_norm'] * M1P * XB
            d.update(inerter_force_peak_N=V(Fi, 'DERIVED'), base_amplitude_to_beat_friction_m=V(FRIC / (o['inerter_peak_force_norm'] * M1P), 'DERIVED'))
    d['tuned_mass_stroke_m'] = V(o['stroke'] * XB, 'DERIVED')
    return d
REFK = 'tmd_m0.6_t0.9_z0.2'
picked = {}
for fam in FAMS:
    for crit, k in SEL[fam].items():
        if k: picked['%s__%s' % (fam, crit)] = k
B_SEL = {}
for nm, k in picked.items():
    o = CAND[k]
    B_SEL[nm] = dict(name=k, peak=V(o['peak'], 'MODELED'), band_dB=V(o['band_dB'], 'MODELED'), stroke=V(o['stroke'], 'MODELED'),
                     stroke_reduction_x=V(S0 / o['stroke'], 'MODELED') if o['stroke'] > 0 else V(None, 'MODELED', 'tuned mass does not move: absorber decoupled'),
                     band_change_vs_reference_dB=V(o['band_dB'] - B0, 'MODELED'), stable=o.get('stable', True), physical=phys(o, o['family'], o['params']))
KEYS = dict(tmdi='inerter_tuned_mass_to_base__min_stroke_no_worse_peak_band_within_1dB_of_two_stage',
            sky_core='active_em_sky_core__min_stroke_no_worse_peak_and_band', sky_pay='active_em_sky_pay__min_stroke_no_worse_peak_and_band',
            act_tm='active_em_act_tm__min_stroke_no_worse_peak_and_band', act_core='active_em_act_core__min_stroke_no_worse_peak_and_band',
            fork_tmdi='hybrid_fork_tines_each_inerter_to_base__min_stroke_no_worse_peak_band_within_1dB_of_two_stage')
fork_bal = fork(FN0, rho=1.0); fork_det = fork(FN0, rho=1.1); single = tmd(FN0)
rock = dict(eccentricity_m=V(ECC, 'ASSUMED'),
            single_tuned_mass_off_center_moment_Nm=V(single['tmd_spring_force_peak_norm'] * ECC * M1P * XB, 'DERIVED'),
            balanced_fork_moment_Nm=V(fork_bal['fork_net_moment_per_e_norm'] * ECC * M1P * XB, 'MODELED', 'numerical zero: matched tines at plus and minus e'),
            detuned_fork_rho1p1_moment_Nm=V(fork_det['fork_net_moment_per_e_norm'] * ECC * M1P * XB, 'MODELED'),
            detuned_fork_rho1p1=cv(fork_det))
AV = {}
for FN in [1.0, 0.5]:
    _, pk, bd = base_modes_c[FN]; row = dict(two_stage_peak=V(pk, 'MODELED'), two_stage_band_dB=V(bd, 'MODELED'), reference_tuned_mass=cv(tmd(FN)))
    for tag_, key in KEYS.items():
        if key in picked: k = picked[key]; o = CAND[k]; row[tag_] = dict(name=k, **cv(rerun(o['family'], o['params'], FN)))
    row['geared_full_counter_moving'] = cv(geared(FN, g=1.0))
    AV['fn%gHz' % FN] = row
OUT['B_tuning_fork_amplifier'] = dict(
    setup=dict(mount='Wave-2 two-stage core-mantle (payload 1, core 3, equal stiffness, damping 0.05) [ASSUMED], base motion input, 0.1 to 400 Hz, 1200 log points',
               mass_budget=V(0.6, 'ASSUMED', '0.2 of the core mass, same as the earlier tuned-mass bypass'), payload_kg_for_physical=V(M1P, 'ASSUMED'), base_amplitude_m=V(XB, 'ASSUMED'),
               motor_constant_N_per_rootW=V(KM, 'ASSUMED'), active_gain_unit='g times 2 root(k m) of the single stage',
               candidates=len(CAND), selection_rules=dict(no_worse='peak at most the reference peak and band at most the reference band', within_1dB='band within 1 dB of the plain two-stage band')),
    reference=dict(name=REFK, peak=V(P0, 'MODELED'), band_dB=V(B0, 'MODELED'), stroke=V(S0, 'MODELED'), two_stage_band_dB=V(BASE_BAND, 'MODELED'),
                   rigid_same_mass=cv(tmd(FN0, rigid=0.6))),
    derived_identities=dict(
        balanced_in_phase_fork=cv(fork_bal), geared_full_counter_moving_g1=cv(geared(FN0, g=1.0)), geared_in_phase_g_minus1=cv(geared(FN0, g=-1.0)),
        lever_on_core_R2=cv(lever_on_core(FN0, R=2.0)), lever_on_core_R4=cv(lever_on_core(FN0, R=4.0))),
    selected=B_SEL, rocking=rock, air_vessel_mounts=AV)
def gs(key, f): return CAND[picked[key]][f]
leftover('B', 'best passive (inerter to base) within 1 dB: band given up vs reference', gs(KEYS['tmdi'], 'band_dB') - B0, unit='dB')
leftover('B', 'best passive (inerter to base) within 1 dB: remaining stroke', gs(KEYS['tmdi'], 'stroke'))
leftover('B', 'best passive (inerter to base): terminal stroke over 5 um backlash at 1 um base', B_SEL[KEYS['tmdi']]['physical']['stroke_over_backlash']['value'], tag='DERIVED')
leftover('B', 'no passive option beat the reference stroke at no-worse peak and band (inerter to base needs extra band)', 0.0 if picked.get('inerter_tuned_mass_to_base__min_stroke_no_worse_peak_and_band') else 1.0, tag='MODELED')
leftover('B', 'skyhook on the core: remaining tuned-mass stroke', gs(KEYS['sky_core'], 'stroke'))
leftover('B', 'core-reacting active (reaction on the tuned mass) gains above which the loop went unstable in the sweep', min([CAND[k]['params']['g'] for k in CAND if CAND[k]['family'] == 'active_em_act_core' and not CAND[k]['stable']] or [float('nan')]), tag='MODELED')
leftover('B', 'geared full counter-moving tines: absorber decoupled, peak returns to', geared(FN0, g=1.0)['peak'])
leftover('B', 'detuned fork rho 1.1: net rocking moment returns (N m at 1 um base)', rock['detuned_fork_rho1p1_moment_Nm']['value'], tag='MODELED')

# =====================================================================================
# PART C - 063 cascaded diodes + tilted refraction (Brewster / TIR) + dispersive prism + ultra-black coated path
# =====================================================================================
def dBp(x): return -10.0 * math.log10(x)
h = 6.62607015e-34; c0 = 2.99792458e8; kB = 1.380649e-23  # PUBLISHED SI exact constants
LAM = 1550e-9; PSIG = 1e-3
NSIG = PSIG * LAM / (h * c0)
ISO = 181.99; THR = 158.923
G_OPEN = 0.14 ** 2; SMF_FACTOR = (10.4e-6 / 1e-3) ** 2; TH_OPEN = 0.14
R_PAINT = 0.05; R_CNT = 1 - 0.99965; R_TREE_CNT = 3.03171e-05
STRAY_BASE = 8 * 1e-4 * 0.5 * G_OPEN * R_PAINT ** 2
ISOS = {'single_stage_38dB_IL0p5': (38.0, 0.5), 'dual_stage_55dB_IL0p8': (55.0, 0.8)}; EDGE = 1e-6
def total_dB(stray, iso=ISO): return dBp(10 ** (-iso / 10.0) + stray)
def nocc(nu, T): return 1.0 / math.expm1(h * nu / (kB * T))
def glow(T, rx):
    nu = c0 / LAM; dnu = c0 * 0.8e-9 / LAM ** 2
    if rx == 'smf': n = 2 * nocc(nu, T) * dnu
    else: n = 2 * (math.pi * (0.5e-3) ** 2 * math.pi * 0.14 ** 2) / LAM ** 2 * nocc(nu, T) * dnu
    return n / NSIG
Lr_d = 10 ** (-55.0 / 10) + EDGE; Tf_d = 10 ** (-0.8 / 10)
F_CO = 1e-3
def stack063(f_co_eff_ratio, rx='open', K=3, f=F_CO, glow_scale=1.0, added=0.0, with_glow=True):
    sf = SMF_FACTOR if rx == 'smf' else 1.0
    st = STRAY_BASE * sf * ((1 - f) * Lr_d ** K + f * Tf_d ** K * f_co_eff_ratio) + added
    return total_dB(st + (glow(300, rx) * glow_scale if with_glow else 0.0))
OC = {}
OC['baseline_reproduced'] = dict(open_stray_only_dB=V(stack063(1.0, with_glow=False), 'MODELED'), open_with_glow_dB=V(stack063(1.0), 'MODELED'),
    smf_stray_only_dB=V(stack063(1.0, 'smf', with_glow=False), 'MODELED'), smf_with_glow_dB=V(stack063(1.0, 'smf'), 'MODELED'),
    f_co=V(F_CO, 'ASSUMED', 'same as the 063 diodes run build chain'),
    f_co_max_open=V(10 ** (-THR / 10) / (STRAY_BASE * Tf_d ** 3), 'DERIVED'), f_co_max_smf=V(10 ** (-THR / 10) / (STRAY_BASE * SMF_FACTOR * Tf_d ** 3), 'DERIVED'))
FCO_OPEN = OC['baseline_reproduced']['f_co_max_open']['value']; FCO_SMF = OC['baseline_reproduced']['f_co_max_smf']['value']

# C1 too bright: cascaded diodes vs attenuator / catcher taps, thermal rotation drift
ABS_ISO = 0.002; RTH = 50.0; ROT_K = 0.07; P_SAT = 1e-3; P_ISO_MAX = 5.0; TAP = 0.5
def core_leak(P):
    dT = ABS_ISO * P * RTH; err = math.radians(ROT_K * dT)
    return 10 ** (-27.5 / 10) + math.sin(err) ** 2, dT
bright = {}
for P in [1e-3, 1e-2, 0.1, 1.0, 10.0]:
    ntap = max(0, int(math.ceil(math.log(P / P_SAT) / math.log(1.0 / TAP) - 1e-12)))
    row = dict(input_W=V(P, 'ASSUMED'), taps_needed_to_reach_detector_limit=V(ntap, 'DERIVED'),
               dual_diode_stages_needed_as_attenuator_alone=V(int(math.ceil(10 * math.log10(P / P_SAT) / 0.8 - 1e-12)) if P > P_SAT else 0, 'DERIVED'),
               power_into_first_catcher_W=V(P * (1 - TAP) if ntap else 0.0, 'DERIVED'),
               one_photon_line_needed_dB=V(THR + 10 * math.log10(P / PSIG), 'DERIVED'),
               line_reachable_under_parts_cap=(THR + 10 * math.log10(P / PSIG)) <= ISO,
               over_isolator_rating=P > P_ISO_MAX)
    for order in ['diodes_first', 'taps_first']:
        Pd = P if order == 'diodes_first' else min(P, P * TAP ** ntap)
        lk, dT = core_leak(Pd); leak3 = (lk ** 2 + EDGE) ** 3
        row[order] = dict(power_through_diodes_W=V(Pd, 'DERIVED'), rotator_rise_K=V(dT, 'DERIVED'),
                          reverse_3dual_dB=V(total_dB(STRAY_BASE * leak3), 'MODELED'),
                          single_dual_stage_isolation_dB=V(dBp(lk ** 2 + EDGE), 'DERIVED'))
    bright['P%gW' % P] = row
OC['C1_too_bright_cascade'] = dict(inputs=dict(isolator_absorption=V(ABS_ISO, 'ASSUMED'), rotator_thermal_resistance_K_per_W=V(RTH, 'ASSUMED'),
    rotation_drift_deg_per_K=V(ROT_K, 'ASSUMED', 'same as 063 diodes run'), detector_linear_limit_W=V(P_SAT, 'ASSUMED'), isolator_rating_W=V(P_ISO_MAX, 'ASSUMED'),
    tap_transmission=V(TAP, 'ASSUMED')), rows=bright,
    note='taps and diodes change absolute power only; every dB figure here is a ratio to the signal, so neither one changes the forward stray to signal ratio')

# C2 tilted TIR edge filters (4 faces, both signs in both axes) + Brewster pile + dispersive prism
def fres(n1, n2, th):
    s = n1 * math.sin(th) / n2
    if s >= 1.0: return 1.0, 1.0
    tt = math.asin(s); ci, ct = math.cos(th), math.cos(tt)
    rs = (n1 * ci - n2 * ct) / (n1 * ci + n2 * ct); rp = (n2 * ci - n1 * ct) / (n2 * ci + n1 * ct)
    return rs * rs, rp * rp
W0 = 0.5e-3; TH_DIV = LAM / (math.pi * W0)
def tir_filter(n, delta):
    thc = math.asin(1.0 / n); th0 = thc - delta
    a = np.linspace(-delta, delta, 4001)[1:-1]
    Tp = lambda th: np.array([1 - fres(n, 1.0, x)[1] for x in th])
    pair = Tp(th0 + a) * Tp(th0 - a); da = a[1] - a[0]
    g = np.exp(-2 * a ** 2 / TH_DIV ** 2); gn = math.sqrt(math.pi / 2) * TH_DIV
    sig1 = float((pair * g).sum() * da / gn); sig = sig1 ** 2
    st = float((pair.sum() * da) ** 2 / (math.pi * TH_OPEN ** 2))
    return dict(signal_T=sig, stray_pass=st, ratio=st / sig, rejection_dB=10 * math.log10(sig / st), signal_clip_share=1 - float(g.sum() * da / gn) ** 2)
TIR = {}
for nm, n in [('fused_silica', 1.444), ('diamond', 2.39)]:
    for dm in [0.5, 1.0, 2.0, 5.0, 10.0, 20.0]:
        o = tir_filter(n, dm * 1e-3)
        TIR['%s_delta%gmrad' % (nm, dm)] = dict(n=V(n, 'ASSUMED'), delta_mrad=V(dm, 'ASSUMED'), signal_T=V(o['signal_T'], 'MODELED'), stray_pass=V(o['stray_pass'], 'MODELED'),
            stray_to_signal_ratio=V(o['ratio'], 'MODELED'), rejection_dB=V(o['rejection_dB'], 'MODELED'), signal_clip_share=V(o['signal_clip_share'], 'MODELED'),
            open_with_glow_dB=V(stack063(o['ratio'], glow_scale=o['ratio']), 'MODELED'), smf_with_glow_dB=V(stack063(1.0, 'smf'), 'MODELED'))
best_tir = max(TIR, key=lambda k: (TIR[k]['open_with_glow_dB']['value'], k))
# Brewster pile: s rejection of unpolarized forward stray (p signal passes)
nB = 2.39; thB = math.atan(nB); RsB = fres(1.0, nB, thB)[0]
pile = {}
for N in [1, 2, 5, 10, 20]:
    Ts = (1 - RsB) ** (2 * N); fac = 0.5 * (1 + Ts)
    pile['plates%d' % N] = dict(s_transmission=V(Ts, 'DERIVED'), unpolarized_stray_factor=V(fac, 'DERIVED'), gain_dB=V(-10 * math.log10(fac), 'DERIVED'))
# prism: Sellmeier fits as listed by their named sources
def sell(B, Cc, lam_um, A0=1.0):
    l2 = lam_um ** 2; return math.sqrt(A0 + sum(b * l2 / (l2 - c) for b, c in zip(B, Cc)))
GL = {'fused_silica_Malitson1965': ([0.6961663, 0.4079426, 0.8974794], [0.0684043 ** 2, 0.1162414 ** 2, 9.896161 ** 2]),
      'diamond_Peter1923': ([0.3306, 4.3356], [0.1750 ** 2, 0.1060 ** 2]),
      'ZnSe_Connolly1979': ([4.45813734, 0.467216334, 2.89566290], [0.200859853 ** 2, 0.391371166 ** 2, 47.1362108 ** 2]),
      'SF11_Schott': ([1.73759695, 0.313747346, 1.89878101], [0.013188707, 0.0623068142, 155.23629])}
PR = {}
for nm, (Bs, Cs) in GL.items():
    l = 1.55; n = sell(Bs, Cs, l); dn = (sell(Bs, Cs, l + 1e-4) - sell(Bs, Cs, l - 1e-4)) / 2e-4
    thb = math.atan(n); A = math.pi - 2 * thb; disp = 2 * math.sin(A / 2) * dn / math.sqrt(1 - (n * math.sin(A / 2)) ** 2)
    b_needed = (LAM * 1e6) / (0.8e-3 * abs(dn)) * 1e-3
    PR[nm] = dict(n_1550=V(n, 'DERIVED', 'Sellmeier coefficients as listed for the named fit [PUBLISHED]; verify against a datasheet'), dn_dlambda_per_um=V(dn, 'DERIVED'),
        brewster_angle_deg=V(math.degrees(thb), 'DERIVED'), brewster_apex_deg=V(math.degrees(A), 'DERIVED'), angular_dispersion_rad_per_um=V(disp, 'DERIVED'),
        resolving_power_per_cm_base=V(1e4 * abs(dn), 'DERIVED'), base_mm_to_split_0p8nm=V(b_needed * 1e3, 'DERIVED'),
        s_loss_per_face_at_brewster=V(fres(1.0, n, thb)[0], 'DERIVED'), p_loss_per_face_at_brewster=V(0.0, 'DERIVED'),
        uncoated_normal_loss_per_face=V(((n - 1) / (n + 1)) ** 2, 'DERIVED'))
PRISM_LEAK = 1e-3; FL_SHARE = 1 - 0.995749
oob = {}
for w in [0.0, 0.1, 0.5, 0.9, 0.99]:
    fac = (1 - w) + w * PRISM_LEAK
    oob['w%g' % w] = dict(out_of_band_share_of_forward_stray=V(w, 'ASSUMED'), forward_stray_factor=V(fac, 'DERIVED'), gain_dB=V(-10 * math.log10(fac), 'DERIVED'),
                          open_with_glow_dB=V(stack063(fac), 'MODELED'))

# C3 ultra-black coated internal path: aperture rings + baffle collars around diodes / prism / tilt faces
def tube(D_mm, L_mm, Rw, nb_min, ring_edge=1e-5):
    th_t = (D_mm / L_mm)
    inside = min(1.0, (th_t / TH_OPEN) ** 2)
    outside = 1 - inside
    via_wall = outside * Rw ** nb_min * (th_t / TH_OPEN) ** 2
    edge = outside * ring_edge
    return inside + via_wall + edge, inside, th_t
WALLS = {'black_paint': R_PAINT, 'CNT_black': R_CNT, 'Christmascene_tree_CNT_tile': R_TREE_CNT}
BL = {}
for wn, Rw in WALLS.items():
    for D, Ln in [(2.0, 100.0), (2.0, 200.0), (1.0, 200.0)]:
        for nb in [1, 2]:
            fac, ins, tht = tube(D, Ln, Rw, nb)
            BL['%s_D%gmm_L%gmm_bounces%d' % (wn, D, Ln, nb)] = dict(wall_return=V(Rw, 'MODELED' if wn != 'black_paint' else 'ASSUMED'), tube_half_angle_rad=V(tht, 'DERIVED'),
                share_inside_tube_acceptance=V(ins, 'DERIVED'), forward_stray_factor=V(fac, 'MODELED'), f_co_effective=V(F_CO * fac, 'MODELED'),
                vs_open_threshold_ratio=V(F_CO * fac / FCO_OPEN, 'MODELED'), vs_smf_threshold_ratio=V(F_CO * fac / FCO_SMF, 'MODELED'),
                open_with_glow_dB=V(stack063(fac, glow_scale=ins), 'MODELED'), smf_with_glow_dB=V(stack063(1.0, 'smf'), 'MODELED'))
best_bl = max(BL, key=lambda k: (BL[k]['open_with_glow_dB']['value'], k))
sig_cut = 1 - math.exp(-2 * (1e-3 * 1.0 / 2) ** 2 / W0 ** 2)

# ---- C4 combined stack, added surface scatter, sunken parabola, output ----
tir_pick = 'diamond_delta2mrad'; trat = TIR[tir_pick]['stray_to_signal_ratio']['value']; tsig = TIR[tir_pick]['signal_T']['value']
tube_pick = 'CNT_black_D2mm_L200mm_bounces2'; tfac = BL[tube_pick]['forward_stray_factor']['value']; tins = BL[tube_pick]['share_inside_tube_acceptance']['value']
pol = pile['plates10']['unpolarized_stray_factor']['value']
comb = {}
for w in [0.0, 0.5]:
    oo = (1 - w) + w * PRISM_LEAK
    for nm, ang, gsc in [('coated_tube_only', tfac, tins), ('tir_only', trat, trat), ('tube_plus_tir', min(tfac, trat), min(tins, trat))]:
        fac = ang * pol * oo
        for tis in [0.0, 1e-6, 1e-5, 1e-4]:
            nsurf = 4 + 2 + 20
            m_s = 1 + nsurf * tis / (8 * 1e-4)  # each added face scatters signal into the box stray pool like the 8 TIS 1e-4 faces of the base model
            added = STRAY_BASE * (m_s - 1) * ((1 - F_CO) * Lr_d ** 3 + F_CO * Tf_d ** 3 * fac)
            comb['%s_pile10_oob%g_tis%g' % (nm, w, tis)] = dict(forward_stray_factor=V(fac, 'MODELED'), stray_pool_multiplier=V(m_s, 'DERIVED'), f_co_effective=V(F_CO * fac, 'MODELED'),
                over_open_threshold_x=V(F_CO * fac / FCO_OPEN, 'MODELED'), added_surface_scatter=V(added, 'MODELED'),
                open_with_glow_dB=V(stack063(fac, glow_scale=gsc, added=added), 'MODELED'), gap_to_one_photon_line_dB=V(THR - stack063(fac, glow_scale=gsc, added=added), 'MODELED'))
SMF_NOTE = 'a single-mode fiber already keeps only the signal mode; tilt faces, coated tubes and Brewster plates wider than that mode remove nothing inside it, so the fiber figure stays at the baseline'
# sunken parabola / recessed parabolic cup vs CPC
TRAP_U = [(0.0, 0.999868), (0.005, 0.999647), (0.01, 0.99646), (0.02, 0.948384)]
def trap_abs(u):
    if u >= 0.02: return 0.948384
    for (u0, a0), (u1, a1) in zip(TRAP_U[:-1], TRAP_U[1:]):
        if u0 <= u <= u1: return a0 + (a1 - a0) * (u - u0) / (u1 - u0)
n_dia = PR['diamond_Peter1923']['n_1550']['value']; RM = 0.98; F_ESC = 0.3; A_RIM = 5e-3
par = {}
for fa in [1.0, 10.0, 100.0, 200.0, 500.0]:
    f = fa * A_RIM; u = math.sin(math.atan(1.0 / (2 * fa)))
    r_abs = 2 * f * TH_DIV; th_acc = r_abs / f; C = (A_RIM / r_abs) ** 2
    cap = 1 - math.exp(-2 * th_acc ** 2 / TH_DIV ** 2); s_in = math.sin(th_acc) ** 2
    ab = trap_abs(u)
    par['f_over_a%g' % fa] = dict(focal_m=V(f, 'DERIVED'), focus_cone_u=V(u, 'DERIVED'), absorber_radius_m=V(r_abs, 'DERIVED'), acceptance_half_angle_rad=V(th_acc, 'DERIVED'),
        concentration=V(C, 'DERIVED'), etendue_check_C_sin2=V(C * s_in, 'DERIVED', 'must stay at or below n^2 (1 in air)'),
        directional_capture=V(cap * RM, 'DERIVED'), resonance_trap_absorption_at_focus_cone=V(ab, 'MODELED', 'interpolated from the 063 diodes run trap figures'),
        directional_absorbed=V(cap * RM * ab, 'DERIVED'), diffuse_share_reaching_focus=V(s_in * RM, 'DERIVED'),
        diffuse_return_plain_mirror_cup=V((1 - s_in) * RM, 'DERIVED'), diffuse_return_ideal_CPC=V(1 - s_in, 'DERIVED'),
        diffuse_return_sunken_black_lined_well=V(s_in * RM * (1 - ab) + (1 - s_in) * R_CNT * F_ESC, 'DERIVED'),
        diffuse_return_sunken_tree_tile_lined_well=V(s_in * RM * (1 - ab) + (1 - s_in) * R_TREE_CNT * F_ESC, 'DERIVED'))
PARA = dict(inputs=dict(rim_radius_m=V(A_RIM, 'ASSUMED'), mirror_reflectance=V(RM, 'ASSUMED'), lining_escape_view_factor=V(F_ESC, 'ASSUMED'),
                        absorber_radius_rule='2 x focal x beam divergence [ASSUMED]', beam_divergence_rad=V(TH_DIV, 'DERIVED')),
            etendue_limits=dict(C_max_diffuse_air=V(1.0, 'DERIVED'), C_max_diffuse_diamond=V(n_dia ** 2, 'DERIVED', 'n at 1550 nm from the Peter 1923 fit'),
                                C_max_diffuse_diamond_visible_n2p4175=V(2.4175 ** 2, 'DERIVED')),
            rows=par, flat_CNT_return=V(R_CNT, 'MODELED'), tree_tile_return=V(R_TREE_CNT, 'MODELED'),
            trap_cone_limit_concentration=V((0.005 / TH_DIV) ** 2, 'DERIVED', 'largest concentration that keeps the focus cone at u 0.005 for the resonance trap'))
OC['C2_tilted_TIR_filters'] = dict(inputs=dict(beam_waist_m=V(W0, 'ASSUMED'), beam_divergence_rad=V(TH_DIV, 'DERIVED'), stray_spread_half_angle_rad=V(TH_OPEN, 'ASSUMED', 'open detector acceptance of the 063 runs'),
                                    note='4 faces set just under the critical angle reject rays past delta on each side in both axes; signal p-polarized; skew rays not traced'), rows=TIR, best=best_tir,
                                    smf_note=SMF_NOTE)
OC['C2_brewster_pile'] = dict(n=V(nB, 'ASSUMED'), brewster_deg=V(math.degrees(thB), 'DERIVED'), Rs_per_face=V(RsB, 'DERIVED'), rows=pile, limit='unpolarized forward stray drops at most by half (3.0103 dB); p-polarized stray is untouched')
OC['C2_dispersive_prism'] = dict(glasses=PR, prism_leak=V(PRISM_LEAK, 'ASSUMED'), out_of_band_rows=oob, trap_fluorescence_reemitted_share=V(FL_SHARE, 'DERIVED', '1 - 0.995749 from Wave 3'),
                                 limit='stray scattered from the signal itself sits at the signal wavelength; a prism cannot split it from the signal')
OC['C3_ultra_black_coated_path'] = dict(rows=BL, best=best_bl, ring_edge_diffraction=V(1e-5, 'ASSUMED'), beam_share_through_1mm_aperture=V(sig_cut, 'DERIVED'),
                                        limit='rays inside the tube acceptance never touch a wall; coating sets the per-bounce return, geometry sets the floor', smf_note=SMF_NOTE)
OC['C4_combined'] = dict(tir=tir_pick, tir_signal_T=V(tsig, 'MODELED'), tube=tube_pick, rows=comb, surfaces_counted=V(26, 'ASSUMED', '4 tilt faces + 2 prism faces + 10 Brewster plates'),
                         smf_with_glow_dB=V(stack063(1.0, 'smf'), 'MODELED'))
OC['C5_sunken_parabola'] = PARA
OUT['C_063_diodes_tilt_prism_black_parabola'] = OC
bc = comb['tube_plus_tir_pile10_oob0_tis0']
leftover('C', 'combined tube + tilt + pile, in-band stray, no added scatter: gap to the one-photon line', bc['gap_to_one_photon_line_dB']['value'], unit='dB')
leftover('C', 'combined: effective forward share over the open threshold 1.13617e-08 (times)', bc['over_open_threshold_x']['value'])
leftover('C', 'combined with 26 added faces at TIS 1e-4: gap to the one-photon line', comb['tube_plus_tir_pile10_oob0_tis0.0001']['gap_to_one_photon_line_dB']['value'], unit='dB')
leftover('C', 'diamond tilt filter at 2 mrad: signal lost share', 1 - tsig)
leftover('C', 'fiber receiver: added gain from tilt, tube, pile (in-mode stray untouched)', 0.0, tag='DERIVED', unit='dB')
leftover('C', 'prism base length to split 0.8 nm in ZnSe (mm)', PR['ZnSe_Connolly1979']['base_mm_to_split_0p8nm']['value'], tag='DERIVED')
leftover('C', 'sunken parabola f/a 100: diffuse return vs flat CNT ratio', par['f_over_a100']['diffuse_return_sunken_black_lined_well']['value'] / R_CNT, tag='DERIVED')
leftover('C', 'fast cup f/a 1: resonance trap absorption lost at the focus cone', 1 - par['f_over_a1']['resonance_trap_absorption_at_focus_cone']['value'])
leftover('C', 'above this input power the one-photon line exceeds the 181.99 dB parts cap (W)', PSIG * 10 ** ((ISO - THR) / 10), tag='DERIVED')

OUT['leftovers_to_watch'] = LEFT
OUT['meta'] = dict(run='ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11', builds_on=['PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11', 'VORTEX-AND-FLUIDIC-LIFT-DEC11', '063-DIODES-DIAMOND-CONES-HEAT-REUSE-DEC11'],
                   seed=SEED, sole_inventor='the project', statement='all results are paper models that need bench verification; published materials are bars only and are never claimed on their own')
def canon(o): return json.dumps(o, sort_keys=True, separators=(',', ':'), allow_nan=False)
os.makedirs(RES, exist_ok=True)
with open(os.path.join(RES, 'sim_asym_channels_tuning_fork.json'), 'w') as fh:
    fh.write(json.dumps(OUT, sort_keys=True, indent=1, allow_nan=False)); fh.write('\n')
print('canonical sha256', hashlib.sha256(canon(OUT).encode()).hexdigest())
