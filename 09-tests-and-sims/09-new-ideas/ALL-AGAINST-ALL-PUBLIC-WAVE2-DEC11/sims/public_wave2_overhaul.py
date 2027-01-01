#!/usr/bin/env python3
# public_wave2_overhaul.py - ALL-AGAINST-ALL-PUBLIC-WAVE2-DEC11 (public families only)
# . Simulation and math only. No packet, spec, filing card, claim file or PDF is edited.
# No claim text. Nothing built, bench-tested, filed, sent or posted. Every result is a paper model that needs a hardware prototype.
# Builds on Wave 1: ../ALL-AGAINST-ALL-OVERHAUL-DEC11/ (baselines copied as printed there).
# Tags: PUBLISHED = figure printed by a named source, DERIVED = arithmetic on published or textbook relations,
#       MODELED = output of this script, ASSUMED = input chosen for a sweep or a representative handbook value to be replaced by a datasheet.
# Deterministic: fixed seeds, no clock, sorted JSON keys, full float precision.
# Run: python3 sims/public_wave2_overhaul.py   (numpy + scipy)
import json, math, os, hashlib
import numpy as np
from scipy import special, signal

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.normpath(os.path.join(HERE, '..', 'results'))
SEED = 20261212
PHI = (1.0 + math.sqrt(5.0)) / 2.0
GA_DEG = 360.0 * (1.0 - 1.0 / PHI)
G0 = 9.80665

def num(x):
    if x is None or isinstance(x, (bool, str)): return x
    if isinstance(x, (np.integer, int)): return int(x)
    return float(x)
def V(x, tag, note=None):
    d = {'value': num(x), 'tag': tag}
    if note: d['note'] = note
    return d
OUT = {}
LEFT = []   # leftovers to watch
def leftover(area, item, gap, tag='MODELED', unit=''):
    LEFT.append(dict(area=area, item=item, gap=V(gap, tag), unit=unit))

def logistic(n, x0, r=3.99):
    x = x0; o = []
    for _ in range(n): x = r * x * (1 - x); o.append(x)
    return np.array(o)
def uniformize(a): return 2.0 / math.pi * np.arcsin(np.sqrt(a))
def fib(n):
    a, b = 1, 1; o = []
    for _ in range(n): o.append(a); a, b = b, a + b
    return o

# =====================================================================================
# W1 multi-signal and diverse filter suites
# =====================================================================================
rng = np.random.default_rng(SEED)
W = 64; NCH = 4; CHN = ['optical', 'thermal', 'acoustic', 'electrical']
GAIN = np.array([1.0, 0.8, 0.6, 1.2]); LAGS = np.array([0, 2, 0, 0]); SN = 0.1
PH_AR = 0.995; SD_AR = 0.8; A_CYC = 0.6; F0 = 1.0 / 50.0; PAD = 12; FPR_T = 0.01

def gen(n, L, rng, extra=None, onset=None):
    tot = L + PAD
    e = rng.standard_normal((n, tot)) * SD_AR * math.sqrt(1 - PH_AR ** 2)
    x0 = rng.standard_normal(n) * SD_AR
    a = signal.lfilter([1.0], [1.0, -PH_AR], e, axis=1, zi=(PH_AR * x0)[:, None])[0]
    ph = rng.uniform(0, 2 * math.pi, n); t = np.arange(tot)
    s = a + A_CYC * np.sin(2 * math.pi * F0 * t[None, :] + ph[:, None])
    X = np.empty((n, NCH, L))
    for c in range(NCH):
        X[:, c, :] = GAIN[c] * s[:, PAD - LAGS[c]:PAD - LAGS[c] + L]
    if extra is not None:  # delay slip: channel extra[i] gets 4 more samples of lag from onset on
        idx = np.arange(n)
        for i in idx:
            c = extra[i]; lo = PAD - LAGS[c] - 4
            X[i, c, onset:] = GAIN[c] * s[i, lo + onset:lo + L]
    X += SN * rng.standard_normal(X.shape)
    return X

GLITCHES = ['overt_spike', 'overt_step', 'stealth_offset', 'stealth_tone', 'stealth_drift', 'stealth_delay', 'consistent_spoof']
def make_glitch(kind, n, L, onset, rng, sd, sds):
    j = rng.integers(0, NCH, n); sg = np.where(rng.random(n) < 0.5, -1.0, 1.0)
    if kind == 'stealth_delay':
        return gen(n, L, rng, extra=j, onset=onset)
    X = gen(n, L, rng); t = np.arange(L); ii = np.arange(n)
    if kind == 'overt_spike': X[ii, j, onset] += 6.0 * sd[j] * sg
    elif kind == 'overt_step': X[ii, j, onset:] += (5.0 * sd[j] * sg)[:, None]
    elif kind == 'stealth_offset': X[ii, j, onset:] += (0.5 * sd[j] * sg)[:, None]
    elif kind == 'stealth_tone':
        ph = rng.uniform(0, 2 * math.pi, n)
        X[ii[:, None], j[:, None], t[None, onset:]] += 0.25 * sd[j][:, None] * np.sin(2 * math.pi * 0.23 * (t[None, onset:] - onset) + ph[:, None])
    elif kind == 'stealth_drift':
        X[ii[:, None], j[:, None], t[None, onset:]] += (0.8 * sd[j] * sg)[:, None] * ((t[None, onset:] - onset) / float(L - onset))
    elif kind == 'consistent_spoof':
        for c in range(NCH):
            X[:, c, onset + LAGS[c]:] += (GAIN[c] * 0.5 * sds * sg)[:, None]
    return X

Xtr = gen(4000, W, rng)
MU = Xtr.mean(axis=(0, 2)); SD = Xtr.std(axis=(0, 2))
SDS = math.sqrt(SD_AR ** 2 + A_CYC ** 2 / 2.0)
# cross-channel regression
flat = Xtr.transpose(0, 2, 1).reshape(-1, NCH)
REG = []
for c in range(NCH):
    o = [k for k in range(NCH) if k != c]; A = np.c_[np.ones(len(flat)), flat[:, o]]
    b, *_ = np.linalg.lstsq(A, flat[:, c], rcond=None); r = flat[:, c] - A @ b; REG.append((o, b, float(r.var())))
# Kalman model
om = 2 * math.pi * F0; co, si = math.cos(om), math.sin(om)
FK = np.array([[PH_AR, 0, 0, 0, 0], [1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 0, 0, co, si], [0, 0, 0, -si, co]], float)
HK = np.zeros((NCH, 5))
for c in range(NCH):
    if LAGS[c] == 0: HK[c] = [GAIN[c], 0, 0, GAIN[c], 0]
    else:
        c2, s2 = math.cos(2 * om), math.sin(2 * om); HK[c] = [0, 0, GAIN[c], GAIN[c] * c2, -GAIN[c] * s2]
QK = np.diag([SD_AR ** 2 * (1 - PH_AR ** 2), 0, 0, 1e-8, 1e-8]); RK = SN ** 2 * np.eye(NCH)
def kalman_gains(L):
    P = np.diag([SD_AR ** 2] * 3 + [A_CYC ** 2 / 2] * 2); P[0, 1] = P[1, 0] = PH_AR * SD_AR ** 2; P[1, 2] = P[2, 1] = PH_AR * SD_AR ** 2; P[0, 2] = P[2, 0] = PH_AR ** 2 * SD_AR ** 2
    Ks, Sis = [], []
    for _ in range(L):
        P = FK @ P @ FK.T + QK; S = HK @ P @ HK.T + RK; Si = np.linalg.inv(S); K = P @ HK.T @ Si
        P = (np.eye(5) - K @ HK) @ P; Ks.append(K); Sis.append(Si)
    return Ks, Sis
KG = kalman_gains(W)
HB = np.arange(7, 33)  # rfft bins above 0.1 cycles per sample [ASSUMED band]
HW = np.hanning(W); EXPF = np.exp(-2j * math.pi * F0 * np.arange(W))
def movmean(a, m=16):
    cs = np.cumsum(a, axis=-1); cs = np.concatenate([np.zeros(a.shape[:-1] + (1,)), cs], axis=-1)
    return (cs[..., m:] - cs[..., :-m]) / m

def raw_scores(X):
    n = X.shape[0]; S = {}
    S['D0_single_amplitude'] = np.abs((X - MU[None, :, None]) / SD[None, :, None]).max(axis=(1, 2))
    R = np.empty((n, NCH, W))
    for c, (o, b, rv) in enumerate(REG):
        R[:, c, :] = (X[:, c, :] - b[0] - np.einsum('k,nkt->nt', b[1:], X[:, o, :])) ** 2 / rv
    S['Da_cross_channel_residual'] = movmean(R).max(axis=(1, 2))
    z = np.zeros((n, 5)); nis = np.empty((n, W)); Ks, Sis = KG
    for t in range(W):
        z = z @ FK.T; inn = X[:, :, t] - z @ HK.T
        nis[:, t] = np.einsum('ni,ij,nj->n', inn, Sis[t], inn); z = z + inn @ Ks[t].T
    S['Db_kalman_observer'] = movmean(nis[:, 8:]).max(axis=1)
    en = []; a = X.copy()
    for l in range(4):
        d = (a[..., 0::2] - a[..., 1::2]) / math.sqrt(2); a = (a[..., 0::2] + a[..., 1::2]) / math.sqrt(2); en.append((d ** 2).sum(-1))
    S['_wav'] = np.stack(en, -1)  # n,4,4 normalised later
    sw = np.lib.stride_tricks.sliding_window_view(X, 7, axis=2)
    med = np.median(sw, axis=-1); mad = np.median(np.abs(sw - med[..., None]), axis=-1)
    S['Dd_hampel_robust'] = (np.abs(sw[..., 3] - med) / (1.4826 * mad + 1e-9)).max(axis=(1, 2))
    P = np.abs(np.fft.rfft(X * HW, axis=-1)) ** 2
    S['_sp'] = P[..., HB]
    Z = (X * HW * EXPF).sum(-1)
    S['_ph'] = np.angle(Z[:, 1:] * np.conj(Z[:, :1])); S['_la'] = np.log(np.abs(Z[:, 1:]) / np.abs(Z[:, :1]))
    return S
def chunked(X, f=raw_scores, ch=3000):
    parts = [f(X[i:i + ch]) for i in range(0, len(X), ch)]
    return {k: np.concatenate([p[k] for p in parts]) for k in parts[0]}
RTR = chunked(Xtr)
WAVM = RTR['_wav'].mean(0)
PHM = np.angle(np.exp(1j * RTR['_ph']).mean(0)); PHS = np.std(np.angle(np.exp(1j * (RTR['_ph'] - PHM))), axis=0)
LAM_ = RTR['_la'].mean(0); LAS = RTR['_la'].std(0)
SPM = RTR['_sp'].mean(0)
DETS = ['D0_single_amplitude', 'Da_cross_channel_residual', 'Db_kalman_observer', 'Dc_wavelet_band_energy', 'Dd_hampel_robust', 'De_phase_coherence', 'Df_spectral_line']
def finish(S):
    S = dict(S)
    S['Dc_wavelet_band_energy'] = np.log(S.pop('_wav') / WAVM).max(axis=(1, 2))
    ph = np.abs(np.angle(np.exp(1j * (S.pop('_ph') - PHM)))) / PHS; la = np.abs(S.pop('_la') - LAM_) / LAS
    S['De_phase_coherence'] = np.maximum(ph, la).max(1)
    S['Df_spectral_line'] = (S.pop('_sp') / SPM).max(axis=(1, 2))
    return S
STR = finish(RTR)
THR = {k: float(np.quantile(STR[k], 1 - FPR_T)) for k in DETS}
rng_t = np.random.default_rng(SEED + 1)
STE = finish(chunked(gen(4000, W, rng_t)))
SG = {g: finish(chunked(make_glitch(g, 1000, W, W // 2, rng_t, SD, SDS))) for g in GLITCHES}

STACKS = {
    'OR_all_6_diverse': dict(groups=[(DETS[1:], 1)]),
    'OR_4_multi_signal': dict(groups=[(['Da_cross_channel_residual', 'Db_kalman_observer', 'De_phase_coherence', 'Df_spectral_line'], 1)]),
    'vote_2_of_3_diverse': dict(groups=[(['Da_cross_channel_residual', 'Db_kalman_observer', 'Df_spectral_line'], 2)]),
    'vote_3_of_5_diverse': dict(groups=[(['Da_cross_channel_residual', 'Db_kalman_observer', 'Dc_wavelet_band_energy', 'De_phase_coherence', 'Df_spectral_line'], 3)]),
    'triads_3_plus_3_diverse': dict(groups=[(['Da_cross_channel_residual', 'Db_kalman_observer', 'De_phase_coherence'], 2), (['Dc_wavelet_band_energy', 'Dd_hampel_robust', 'Df_spectral_line'], 2)]),
    'hybrid_2of3_OR_spectral': dict(groups=[(['Da_cross_channel_residual', 'Db_kalman_observer', 'De_phase_coherence'], 2), (['Df_spectral_line'], 1)]),
}
def stack_flag(S, st, q):
    f = None
    for names, k in st['groups']:
        v = sum((S[nm] > np.quantile(STR[nm], q)).astype(int) for nm in names); g = v >= k
        f = g if f is None else (f | g)
    return f
def calib(st):
    lo, hi = 0.5, 1.0 - 1e-6
    for _ in range(50):
        mid = 0.5 * (lo + hi)
        if stack_flag(STR, st, mid).mean() > FPR_T: lo = mid
        else: hi = mid
    return hi
STQ = {k: calib(v) for k, v in STACKS.items()}
OPS = {'D0_single_amplitude': 12, 'Da_cross_channel_residual': 28, 'Db_kalman_observer': 85, 'Dc_wavelet_band_energy': 30, 'Dd_hampel_robust': 160, 'De_phase_coherence': 18, 'Df_spectral_line': 40}
def stack_ops(st): return sum(OPS[nm] for names, k in st['groups'] for nm in names)
FS_HZ = 1000.0; PJ_OP = 50e-12
w1 = {'setup': dict(window_samples=V(W, 'ASSUMED'), channels=CHN, channel_gains=[V(g, 'ASSUMED') for g in GAIN], thermal_lag_samples=V(2, 'ASSUMED'),
      sensor_noise_sd=V(SN, 'ASSUMED'), shared_state_ar1=V(PH_AR, 'ASSUMED'), shared_state_sd=V(SD_AR, 'ASSUMED'), operating_cycle_amp=V(A_CYC, 'ASSUMED'),
      operating_cycle_period_samples=V(1 / F0, 'ASSUMED'), target_false_alarm_per_window=V(FPR_T, 'ASSUMED'), sample_rate_hz=V(FS_HZ, 'ASSUMED'), energy_per_op_J=V(PJ_OP, 'ASSUMED'),
      glitch_sizes_in_channel_sd=dict(overt_spike=V(6.0, 'ASSUMED'), overt_step=V(5.0, 'ASSUMED'), stealth_offset=V(0.5, 'ASSUMED'), stealth_tone_amp=V(0.25, 'ASSUMED'),
                                      stealth_drift_end=V(0.8, 'ASSUMED'), stealth_delay_samples=V(4, 'ASSUMED'), consistent_spoof_state_sd=V(0.5, 'ASSUMED')),
      note='stealth glitches stay inside 2 [ASSUMED] channel sd so a single-channel amplitude check cannot separate them from normal operating swing')}
single = {}
for k in DETS:
    single[k] = dict(false_alarm_test=V((STE[k] > THR[k]).mean(), 'MODELED'), ops_per_sample=V(OPS[k], 'ASSUMED'),
                     power_uW=V(OPS[k] * FS_HZ * PJ_OP * 1e6, 'DERIVED'), detection={g: V((SG[g][k] > THR[k]).mean(), 'MODELED') for g in GLITCHES})
stk = {}
for k, st in STACKS.items():
    q = STQ[k]
    det = {g: V(stack_flag(SG[g], st, q).mean(), 'MODELED') for g in GLITCHES}
    stk[k] = dict(per_detector_quantile=V(q, 'MODELED'), false_alarm_test=V(stack_flag(STE, st, q).mean(), 'MODELED'), ops_per_sample=V(stack_ops(st), 'ASSUMED'),
                  power_uW=V(stack_ops(st) * FS_HZ * PJ_OP * 1e6, 'DERIVED'), detection=det,
                  stealth_mean=V(np.mean([det[g]['value'] for g in GLITCHES if g.startswith('stealth')]), 'MODELED'))
w1['single_detectors'] = single; w1['stacks'] = stk

# streaming latency
LS = 192; T0 = 96; HOP = 8; NST = 200
starts = np.arange(0, LS - W + 1, HOP); ends = starts + W
lat = {}
rng_s = np.random.default_rng(SEED + 2)
for g in GLITCHES:
    Xs = make_glitch(g, NST, LS, T0, rng_s, SD, SDS)
    win = np.lib.stride_tricks.sliding_window_view(Xs, W, axis=2)[:, :, starts, :].transpose(0, 2, 1, 3).reshape(-1, NCH, W)
    S = finish(chunked(np.ascontiguousarray(win))); nw = len(starts)
    res = {}
    names = DETS + list(STACKS)
    for nm in names:
        fl = (S[nm] > THR[nm]) if nm in THR else stack_flag(S, STACKS[nm], STQ[nm])
        fl = fl.reshape(NST, nw); post = ends > T0
        first = np.where(fl[:, post].any(1), ends[post][np.argmax(fl[:, post], axis=1)] - T0, -1)
        hit = first >= 0
        res[nm] = dict(caught_share=V(hit.mean(), 'MODELED'), mean_latency_samples=V(first[hit].mean() if hit.any() else float('nan'), 'MODELED') if hit.any() else V(None, 'MODELED', 'never caught'),
                       pre_onset_flag_share=V(fl[:, ~post].any(1).mean(), 'MODELED'))
    lat[g] = res
w1['streaming_latency'] = dict(stream_samples=V(LS, 'ASSUMED'), onset_sample=V(T0, 'ASSUMED'), hop_samples=V(HOP, 'ASSUMED'), streams_per_type=V(NST, 'ASSUMED'), results=lat)

# sampling schedules at 1/4 duty
NS = 20000; n_ = np.arange(NS)
def fibword_gaps(nmax):
    o = []; k = 1
    while len(o) < nmax:
        bit = int(math.floor((k + 1) / PHI) - math.floor(k / PHI)); o.append(5 if bit else 3); k += 1
    return o
gaps = fibword_gaps(NS); pos = np.cumsum(gaps); pos = pos[pos < NS]
lg = uniformize(logistic(NS, 0.1234)); tn = []
x = 0.3141
for _ in range(NS): x = 1.999 * min(x, 1 - x); tn.append(x)
SCHED = {'periodic_every_4': (n_ % 4 == 0), 'golden_kronecker': ((n_ / PHI) % 1.0) < 0.25, 'fibonacci_word_gaps_3_5': np.isin(n_, pos),
         'logistic_chaos_uniformized': lg < 0.25, 'tent_chaos': np.array(tn) < 0.25, 'keyed_random': np.random.default_rng(SEED + 3).random(NS) < 0.25}
sch = {}
for k, m in SCHED.items():
    idx = np.flatnonzero(m); nxt = np.searchsorted(idx, n_[:NS - 400]); wait = idx[nxt] - n_[:NS - 400]
    cov = {}
    for Lb in [1, 2, 3, 4]:
        cs = np.concatenate([[0], np.cumsum(m)]); s0 = n_[:NS - 400]; cov['burst_%d_windows' % Lb] = V(((cs[s0 + Lb] - cs[s0]) > 0).mean(), 'MODELED')
    sch[k] = dict(duty=V(m.mean(), 'MODELED'), distinct_gaps=V(len(np.unique(np.diff(idx))), 'MODELED'), max_wait_windows=V(wait.max(), 'MODELED'),
                  mean_wait_windows=V(wait.mean(), 'MODELED'), burst_catch=cov, evade_if_schedule_known=V(1.0, 'DERIVED'))
w1['sampling_schedules'] = sch
OUT['W1_multi_signal_filters'] = w1

# =====================================================================================
# W2 hexagonal carbon lattices (hex-carbon)
# =====================================================================================
w2 = {}
def hs_E_over_rho(nu, rho):
    Ks = 1.0 / (3 * (1 - 2 * nu)); Gs = 1.0 / (2 * (1 + nu))
    K = Ks + (1 - rho) / (-1.0 / Ks + 3 * rho / (3 * Ks + 4 * Gs))
    G = Gs + (1 - rho) / (-1.0 / Gs + 6 * rho * (Ks + 2 * Gs) / (5 * Gs * (3 * Ks + 4 * Gs)))
    return 9 * K * G / (3 * K + G) / rho
lat043 = {}
for rho in [0.1, 0.01]:
    r = {}
    r['flat_triangulated_net_in_plane'] = V(1.0 / 3.0, 'PUBLISHED', 'Gibson-Ashby, Wave 1 baseline')
    r['flat_kagome_in_plane'] = V(1.0 / 3.0, 'PUBLISHED', 'Hyun-Torquato / Gibson-Ashby')
    r['flat_hex_ring_honeycomb_in_plane'] = V(2.3 * (math.sqrt(3) / 2 * rho) ** 3 / rho, 'DERIVED', 'E/Es = 2.3 (t/l)^3 [PUBLISHED Gibson-Ashby] with rho = (2/sqrt3) t/l')
    r['hex_honeycomb_cell_axis_out_of_plane'] = V(1.0, 'PUBLISHED', 'Gibson-Ashby E3/Es = rho; one axis only')
    r['octet_truss_3d_isotropic'] = V(1.0 / 9.0, 'PUBLISHED', 'Deshpande-Fleck-Ashby 2001')
    r['closed_plate_lattice_3d_isotropic_HS_bound_nu0p2'] = V(hs_E_over_rho(0.2, rho), 'DERIVED', 'Hashin-Shtrikman upper bound, solid Poisson 0.2 [ASSUMED]; plate lattices reach it [PUBLISHED Berger 2017, Crook 2020]')
    lat043['rho_%g' % rho] = r
w2['043_stiffness_per_relative_density'] = dict(units='E/(Es rho)', rows=lat043,
    note='twisted or stacked hexagonal layers keep the same in-plane value: a hexagonal lattice is elastically isotropic in its plane [DERIVED from 6-fold symmetry]')
# sandwich: flexural stiffness at equal areal mass
Es = 1.0; RHO_NET = 0.1; H_NET = 0.010
m_eq = RHO_NET * H_NET  # solid-equivalent thickness
D_net = Es * RHO_NET / 3.0 * H_NET ** 3 / 12.0
sand = {}
for c_core in [0.005, 0.010, 0.020, 0.040]:
    for rc in [0.02, 0.05]:
        tf = (m_eq - rc * c_core) / 2.0
        if tf <= 0: continue
        d_ = c_core + tf; D_s = Es * tf * d_ ** 2 / 2.0; Gc = 0.577 * rc * Es / (2 * 1.3); Sshear = Gc * d_ ** 2 / c_core
        span = 0.5; comp_net = span ** 3 / (48 * D_net); comp_s = span ** 3 / (48 * D_s) + span / (4 * Sshear)
        sand['core_%gmm_rho%g' % (c_core * 1e3, rc)] = dict(face_mm=V(tf * 1e3, 'DERIVED'), bending_stiffness_gain=V(D_s / D_net, 'MODELED'),
                                                               midspan_stiffness_gain_with_core_shear=V(comp_net / comp_s, 'MODELED'))
w2['043_sandwich_vs_flat_net_equal_mass'] = dict(flat_net_relative_density=V(RHO_NET, 'ASSUMED'), flat_net_depth_m=V(H_NET, 'ASSUMED'), span_m=V(0.5, 'ASSUMED'),
    core_shear='G13/Gs = 0.577 rho [PUBLISHED Gibson-Ashby regular hex], solid Poisson 0.3 [ASSUMED]', rows=sand)
# few-layer stack bending: bonded vs slipping
stack_b = {}
for N in [2, 3, 5, 8, 13]:
    stack_b['N_%d' % N] = dict(bonded_over_slipping_bending=V(N ** 2, 'DERIVED'))
w2['043_twisted_stack_bending'] = dict(rows=stack_b, note='fully bonded (AB) stack bends as N^3, fully slipping twisted (incommensurate) layers as N; real few-layer graphene lies between [PUBLISHED Han et al. 2020 Nature Materials, qualitative]; superlubric sliding of incommensurate graphite [PUBLISHED Dienwiebel et al. 2004]')
# laminate twist sequences on anisotropic plies
E1, E2, G12, NU12, TP = 140e9, 10e9, 5e9, 0.3, 0.125e-3
NU21 = NU12 * E2 / E1; Dq = 1 - NU12 * NU21
Q = np.array([[E1 / Dq, NU12 * E2 / Dq, 0], [NU12 * E2 / Dq, E2 / Dq, 0], [0, 0, G12]])
def qbar(th):
    c, s = math.cos(th), math.sin(th)
    T = np.array([[c * c, s * s, 2 * c * s], [s * s, c * c, -2 * c * s], [-c * s, c * s, c * c - s * s]])
    R = np.diag([1, 1, 2.0]); return np.linalg.inv(T) @ Q @ R @ T @ np.linalg.inv(R)
def lam(angles):
    N = len(angles); h = N * TP; zs = np.linspace(-h / 2, h / 2, N + 1)
    A = np.zeros((3, 3)); B = np.zeros((3, 3)); D = np.zeros((3, 3))
    for k, a in enumerate(angles):
        qb = qbar(math.radians(a)); A += qb * (zs[k + 1] - zs[k]); B += qb * (zs[k + 1] ** 2 - zs[k] ** 2) / 2; D += qb * (zs[k + 1] ** 3 - zs[k] ** 3) / 3
    a_ = np.linalg.inv(A / h); Es_ = []
    for th in np.radians(np.arange(0, 180, 0.5)):
        c, s = math.cos(th), math.sin(th); v = np.array([c * c, s * s, c * s])
        Es_.append(1.0 / (v @ a_ @ np.array([c * c, s * s, 2 * c * s])))
    Es_ = np.array(Es_)
    return dict(E_min_over_max=V(Es_.min() / Es_.max(), 'MODELED'), E_mean_GPa=V(Es_.mean() / 1e9, 'MODELED'),
                extension_bending_coupling=V(np.abs(B).max() / (A[0, 0] * h), 'MODELED'), bend_twist_coupling=V((abs(D[0, 2]) + abs(D[1, 2])) / D[0, 0], 'MODELED'))
seqs = {}
for N in [8, 13, 21, 34]:
    fb = np.cumsum(fib(N)) % 180.0
    S_ = {'cross_ply_0_90': [0 if k % 2 == 0 else 90 for k in range(N)], 'quasi_iso_0_45_m45_90': [[0, 45, -45, 90][k % 4] for k in range(N)],
          'helicoid_1p1deg_magic_angle_step': [1.1 * k for k in range(N)], 'helicoid_30deg_step': [30.0 * k for k in range(N)],
          'golden_angle_137p508deg_step': [GA_DEG * k for k in range(N)], 'fibonacci_stepped_deg': list(fb), 'full_turn_bouligand_180_over_N': [180.0 * k / N for k in range(N)]}
    seqs['N_%d' % N] = {k: lam(v) for k, v in S_.items()}
w2['twisted_stack_ply_sequences'] = dict(ply='UD carbon/epoxy E1 140 GPa, E2 10 GPa, G12 5 GPa, nu12 0.3, 0.125 mm [ASSUMED representative]', rows=seqs,
    note='magic angle 1.1 deg and 30 deg quasicrystal stacking are electronic effects in bilayer graphene [PUBLISHED Cao et al. 2018; Ahn et al. 2018]; they carry no in-plane stiffness gain')
# interlocked hex tiles
s_tile = 0.05; n_tiles = int(1.0 / (math.sqrt(3) / 2 * s_tile ** 2))
w2['interlocked_hex_tiles'] = dict(panel_m2=V(1.0, 'ASSUMED'), tile_across_flats_m=V(s_tile, 'ASSUMED'), tiles=V(n_tiles, 'DERIVED'),
    damaged_share_one_hit_monolithic_brittle=V(1.0, 'ASSUMED'), damaged_share_one_hit_tiles_hit_plus_6=V(7.0 / n_tiles, 'DERIVED'),
    damage_containment_gain=V(n_tiles / 7.0, 'DERIVED'), stiffness_knockdown=V(0.5, 'ASSUMED', 'topological interlocking lowers stiffness vs monolithic [PUBLISHED Dyskin et al., qualitative]; not modeled'))
# specific strength and hardness
spec = dict(Ti6Al4V=V(880e6 / 4430 / 1e6, 'DERIVED', '880 MPa, 4430 kg/m3 [PUBLISHED ASM]'), steel_A36=V(250e6 / 7850 / 1e6, 'DERIVED'),
            carbon_nanolattice=V(2.03, 'PUBLISHED', 'Serles et al. 2025 Advanced Materials, densities below 215 kg/m3, micro-scale prints'))
w2['specific_strength_MPa_m3_per_kg'] = dict(rows=spec, nanolattice_over_Ti64=V(2.03 / (880.0 / 4430.0), 'DERIVED'))
w2['lonsdaleite'] = dict(indentation_strength_GPa=V(152.0, 'PUBLISHED', 'Pan et al. 2009 PRL, simulation'), diamond_GPa=V(97.0, 'PUBLISHED', 'same source'),
                         ratio=V(152.0 / 97.0, 'DERIVED'), note='predicted only; no bulk supply; held as a ceiling marker')
# thermal spreaders (048 / 050 / 049)
def spread_dT(k_in, k_z, t, Q=100.0, a=0.005, h=5000.0):
    m = math.sqrt(h / (k_in * t)); x = m * a
    return Q * special.k0(x) / (2 * math.pi * k_in * t * x * special.k1(x)) + Q * t / (k_z * math.pi * a * a)
MATS_T = {'copper': (401.0, 401.0, 8960.0, 'PUBLISHED'), 'aluminum': (237.0, 237.0, 2700.0, 'PUBLISHED'),
          'graphite_sheet_hex_carbon': (1700.0, 5.0, 2100.0, 'ASSUMED'), 'graphene_film_assembled': (1500.0, 5.0, 2000.0, 'ASSUMED'), 'cvd_diamond': (2000.0, 2000.0, 3515.0, 'ASSUMED')}
spr = {}
base_eq = spread_dT(401.0, 401.0, 1e-3)
for nm, (ki, kz, rho, tg) in MATS_T.items():
    t_eqm = 8.96 / rho
    spr[nm] = dict(dT_equal_thickness_1mm_K=V(spread_dT(ki, kz, 1e-3), 'MODELED'), dT_equal_mass_K=V(spread_dT(ki, kz, t_eqm), 'MODELED'),
                   thickness_equal_mass_mm=V(t_eqm * 1e3, 'DERIVED'), gain_vs_copper_equal_thickness=V(base_eq / spread_dT(ki, kz, 1e-3), 'MODELED'),
                   gain_vs_copper_equal_mass=V(base_eq / spread_dT(ki, kz, t_eqm), 'MODELED'), k_tag=tg)
# hybrid: 0.3 mm diamond entry layer + graphite spreader, total areal mass of 1 mm copper
td = 0.3e-3; tg_ = (8.96 - 3515 * td) / 2100.0; a2 = 0.005 + td
kt = 2000 * td + 1700 * tg_; m = math.sqrt(5000.0 / kt); x = m * 0.005
dT_h = 100.0 * special.k0(x) / (2 * math.pi * kt * x * special.k1(x)) + 100.0 * td / (2000 * math.pi * 0.005 ** 2) + 100.0 * tg_ / (5.0 * math.pi * a2 ** 2) * 0.0
spr['hybrid_diamond_entry_plus_graphite'] = dict(dT_equal_mass_K=V(dT_h, 'MODELED', 'graphite through-plane term dropped because heat enters it laterally from the diamond [ASSUMED]'),
                                                  gain_vs_copper_equal_mass=V(base_eq / dT_h, 'MODELED'))
w2['spreader_hotspot'] = dict(Q_W=V(100.0, 'ASSUMED'), hotspot_radius_m=V(0.005, 'ASSUMED'), back_h_W_m2K=V(5000.0, 'ASSUMED'), copper_1mm_dT_K=V(base_eq, 'MODELED'), rows=spr)
# 041 supercap electrode window
DT41 = 0.1; tl = np.arange(0, 3600, DT41); LOAD = 1.0 + 4.0 * ((tl % 60.0) < 10.0)
def split41(tau):
    a = DT41 / (tau + DT41)
    ib = signal.lfilter([a], [1.0, -(1 - a)], LOAD, zi=[(1 - a) * float(LOAD.mean())])[0]
    e = np.cumsum((LOAD - ib) * DT41); E = float(e[len(e) // 2:].max() - e[len(e) // 2:].min())
    return float((ib ** 2).mean() / (LOAD ** 2).mean()), E
def con41(emax):
    lo, hi = 1.0, 300.0
    for _ in range(40):
        mid = math.sqrt(lo * hi)
        if split41(mid)[1] <= emax: lo = mid
        else: hi = mid
    return split41(lo)[0], lo
c41 = {}
for mult in [1.0, 1.25, 1.5, 1.66757, 2.0]:
    h_, tau_ = con41(20.0 * mult); c41['window_x%g' % mult] = dict(window_units=V(20.0 * mult, 'ASSUMED'), battery_heat_ratio=V(h_, 'MODELED'), tau_s=V(tau_, 'MODELED'))
w2['041_supercap_window'] = dict(rows=c41, wave1_window_constrained=V(0.732527, 'MODELED', 'Wave 1 printed value'), floor=V(float(LOAD.mean() ** 2 / (LOAD ** 2).mean()), 'DERIVED'),
    graphene_theoretical_F_per_g=V(550.0, 'PUBLISHED', 'theoretical double-layer value for single-layer graphene'), note='window multipliers stand for electrode energy gains at equal mass [ASSUMED]; practical graphene electrodes fall well below the theoretical value')
# 055 / 062 optical skins and EMI
Z0 = 376.730313668
opt = {}
for nl in [1, 2, 4]:
    Tg = (1 - 0.023) ** nl
    opt['%d_layer' % nl] = dict(transmission_factor=V(Tg, 'DERIVED', '2.3 percent per layer [PUBLISHED Nair et al. 2008]'), relay_055_transmission=V(0.989035 * Tg, 'MODELED'))
emi = {}
for rs, tg in [(30.0, 'PUBLISHED'), (125.0, 'PUBLISHED'), (1000.0, 'ASSUMED')]:
    emi['Rs_%g_ohm_sq' % rs] = dict(shielding_dB=V(20 * math.log10(1 + Z0 / (2 * rs)), 'DERIVED', 'thin-film far-field formula'), sheet_tag=tg)
w2['optical_skin_055_062'] = dict(layers=opt, emi=emi, note='Rs 30 ohm/sq at about 90 percent transmission (doped 4-layer) and 125 ohm/sq at 97.4 percent (1 layer) [PUBLISHED Bae et al. 2010]')
# 053 fins and 039 duct wall
def fin_q(k, t, L=0.03, h=50.0):
    m = math.sqrt(2 * h / (k * t)); return math.sqrt(2 * h * k * t) * math.tanh(m * L)
qa = fin_q(237.0, 1e-3); qg = fin_q(1700.0, 1e-3 * 2700 / 2100.0); qc = fin_q(401.0, 1e-3 * 2700 / 8960.0)
w2['053_fin_equal_mass'] = dict(fin_length_m=V(0.03, 'ASSUMED'), h_air=V(50.0, 'ASSUMED'), graphite_over_aluminum=V(qg / qa, 'MODELED'), copper_over_aluminum=V(qc / qa, 'MODELED'))
def U(k, t=0.5e-3, h=50.0): return 1.0 / (2.0 / h + t / k)
w2['039_042_duct_wall'] = dict(U_gain_graphite_vs_aluminum=V(U(1700.0) / U(237.0), 'MODELED'), U_gain_aluminum_vs_steel=V(U(237.0) / U(50.0), 'MODELED'),
                                note='air films on both sides set the exchanger; wall conductivity barely matters')
# 064 hull / 051 liner buckling at 100 m
P100 = 1025.0 * G0 * 100.0; SF = 2.0
HULL = {'steel_A36': (200e9, 0.29, 7850.0, 250e6, 1), 'aluminum_6061_T6': (68.9e9, 0.33, 2700.0, 276e6, 1), 'Ti6Al4V': (113.8e9, 0.342, 4430.0, 880e6, 2),
        'cfrp_quasi_iso': (60e9, 0.3, 1600.0, 570e6, 2), 'concrete': (30e9, 0.2, 2400.0, 30e6, 1), 'graphene_concrete': (30e9, 0.2, 2400.0, 30e6 * 2.46, 3)}
hull = {}
for nm, (E, nu, rho, sy, tier) in HULL.items():
    tr_b = (SF * P100 * 4 * (1 - nu ** 2) / E) ** (1 / 3.0); tr_y = SF * P100 / sy; tr = max(tr_b, tr_y)
    hull[nm] = dict(tier=tier, t_over_R=V(tr, 'MODELED'), governed_by='buckling' if tr_b >= tr_y else 'strength', wall_mass_per_R2_kg_m3=V(2 * math.pi * rho * tr, 'MODELED'))
# sandwich wall: CFRP faces + hex honeycomb core (crust / mantle / crust), and hex-carbon faces
for nm, Ef, rf, sy, rcore, tier in [('sandwich_cfrp_faces_al_hex_core', 60e9, 1600.0, 570e6, 72.0, 3), ('sandwich_cvd_diamond_faces_hex_carbon_core', 1143e9, 3515.0, 1000e6, 200.0, 4)]:
    best = None
    for cr in np.linspace(0.005, 0.2, 400):
        tf_b = SF * P100 * 2 * (1 - 0.3 ** 2) / (3 * Ef * cr ** 2) * 1.0
        tf_y = SF * P100 / (2 * sy); tf = max(tf_b, tf_y); mass = 2 * math.pi * (2 * rf * tf + rcore * cr)
        if best is None or mass < best[0]: best = (mass, cr, tf)
    hull[nm] = dict(tier=tier, core_over_R=V(best[1], 'MODELED'), face_over_R=V(best[2], 'MODELED'), wall_mass_per_R2_kg_m3=V(best[0], 'MODELED'), governed_by='sandwich optimum')
w2['064_051_hull_at_100m'] = dict(pressure_Pa=V(P100, 'DERIVED'), safety_factor=V(SF, 'ASSUMED'), rows=hull,
    note='long-tube buckling p = E/(4(1-nu^2)) (t/R)^3 [DERIVED textbook]; sandwich p = 3D/R^3 with D = Ef tf c^2/(2(1-nu^2)); core shear and face wrinkling not modeled; graphene concrete +146 percent compressive [PUBLISHED Dimov et al. 2018]')
# 054 membrane
m_mylar = 2e-6 * 1390.0; m_g30 = 30e-9 * 2267.0; m_g1 = 2267.0 * 0.335e-9
w2['054_membrane'] = dict(mylar_2um_kg_m2=V(m_mylar, 'DERIVED'), graphene_30nm_kg_m2=V(m_g30, 'DERIVED'), monolayer_kg_m2=V(m_g1, 'DERIVED'),
                          mass_drop_30nm_vs_mylar=V(m_mylar / m_g30, 'DERIVED'), note='30 nm graphene diaphragm speaker flat across 20 Hz to 20 kHz [PUBLISHED Zhou and Zettl 2013]; mass-controlled sensitivity scales as 1/mass')
w2['046_pipe_pins_note'] = 'graphene coatings block gases short-term [PUBLISHED Bunch et al. 2008] but can speed galvanic corrosion long-term [PUBLISHED Schriver et al. 2013]; no gain claimed'
OUT['W2_hex_carbon'] = w2

# =====================================================================================
# W3 rigid / slicing / malleable / go-with-the-flow and core-mantle layer hybrids
# =====================================================================================
w3 = {}
# name: E Pa, rho kg/m3, compressive cap Pa, tensile cap Pa, loss factor, ductile, tier, source note
MAT = {
 'steel_A36': (200e9, 7850.0, 250e6, 250e6, 0.001, True, 1, 'PUBLISHED handbook E, rho, yield'),
 'aluminum_6061_T6': (68.9e9, 2700.0, 276e6, 276e6, 0.001, True, 1, 'PUBLISHED handbook'),
 'copper_annealed': (117e9, 8960.0, 70e6, 70e6, 0.002, True, 1, 'ASSUMED representative'),
 'basalt_glass_fiber_composite': (25e9, 1900.0, 300e6, 400e6, 0.01, False, 1, 'ASSUMED representative'),
 'natural_rubber': (2e6, 920.0, 1e12, 1e12, 0.1, True, 1, 'ASSUMED representative'),
 'concrete': (30e9, 2400.0, 30e6, 3e6, 0.01, False, 1, 'ASSUMED representative'),
 'Ti6Al4V': (113.8e9, 4430.0, 880e6, 880e6, 0.002, True, 2, 'PUBLISHED ASM'),
 'cfrp_quasi_iso': (60e9, 1600.0, 570e6, 600e6, 0.01, False, 2, 'ASSUMED representative'),
 'sic': (410e9, 3210.0, 3900e6, 400e6, 0.0005, False, 2, 'ASSUMED representative'),
 'polyurethane_viscoelastic': (1e6, 1310.0, 1e12, 1e12, 0.5, True, 2, 'ASSUMED representative'),
 'bmg_vitreloy1': (96e9, 6110.0, 1900e6, 1900e6, 0.001, True, 3, 'PUBLISHED Johnson group values'),
 'al_honeycomb_crush': (1e9, 72.0, 2.5e6, 2.5e6, 0.02, True, 3, 'ASSUMED representative 72 kg/m3 hex core'),
 'shear_thickening_gel': (1e6, 1300.0, 1e12, 1e12, 1.0, True, 3, 'ASSUMED, rate stiffening not modeled'),
 'graphene_reinforced_composite': (72e9, 1600.0, 650e6, 700e6, 0.01, False, 3, 'ASSUMED 1.2x cfrp'),
 'cvd_diamond': (1143e9, 3515.0, 8000e6, 1000e6, 0.0001, False, 4, 'E PUBLISHED Klein-Cardinale 1993; strengths ASSUMED'),
 'carbon_nanolattice': (4e9, 200.0, 406e6, 406e6, 0.02, True, 4, 'crush from 2.03 MPa m3/kg x 200 kg/m3 [DERIVED]; E ASSUMED; real lattices are brittle'),
 'graphene_foam_superelastic': (1e6, 100.0, 1e12, 1e12, 0.2, True, 4, 'ASSUMED, after superelastic graphene monoliths [PUBLISHED Qiu et al. 2012, qualitative]'),
 'hex_carbon_twisted_stack': (36.5e9, 2260.0, 1000e6, 30e6, 0.05, False, 4, 'C33 36.5 GPa [PUBLISHED Blakslee 1970]; slip damping and strengths ASSUMED'),
}
ROLE = {1: dict(stiff='steel_A36', malleable='copper_annealed', compliant='natural_rubber'),
        2: dict(stiff='sic', malleable='Ti6Al4V', compliant='polyurethane_viscoelastic'),
        3: dict(stiff='bmg_vitreloy1', malleable='al_honeycomb_crush', compliant='shear_thickening_gel'),
        4: dict(stiff='cvd_diamond', malleable='carbon_nanolattice', compliant='graphene_foam_superelastic')}
M_A = 20.0; M_I = 2.0; V0 = 10.0; M_P = 50.0; T_I = M_I / 7850.0; E_I = 200e9; KCAP = 1e15; TMAX = 1.5e-3; THK_MAX = 0.1
KE0 = 0.5 * M_I * V0 ** 2
def nrm(v): v = np.array(v, float); return list(v / v.sum())
ch3 = uniformize(logistic(3, 0.37)) + 0.2; ch5 = uniformize(logistic(5, 0.37)) + 0.2
R3 = {'equal': nrm([1, 1, 1]), 'golden': nrm([1, PHI, PHI ** 2]), 'fibonacci': nrm([2, 3, 5]), 'chaos': nrm(ch3)}
R5 = {'equal': nrm([1] * 5), 'golden': nrm([PHI ** i for i in range(5)]), 'fibonacci': nrm([1, 1, 2, 3, 5]), 'chaos': nrm(ch5)}
TYPES3 = {'earth_like_core_mantle_crust': ('stiff', 'compliant', 'stiff'), 'earth_like_ductile_crust': ('malleable', 'compliant', 'stiff'),
          'reversed_core_mantle_crust': ('compliant', 'stiff', 'compliant'), 'reversed_crush_core': ('compliant', 'stiff', 'malleable'),
          'hard_face_crush_back': ('stiff', 'malleable', 'malleable')}
TYPES5 = {'graded_hard_front': ('stiff', 'stiff', 'malleable', 'compliant', 'compliant'), 'graded_soft_front': ('compliant', 'compliant', 'malleable', 'stiff', 'stiff')}
cfgs = []
for tier in [1, 2, 3, 4]:
    r = ROLE[tier]
    for md in ['stiff', 'malleable', 'compliant']:
        cfgs.append(dict(name='T%d_mono_%s' % (tier, md), tier=tier, design='mono_' + md, rule='none', layers=[r[md]] * 5, fracs=[0.2] * 5))
    for tn, roles in TYPES3.items():
        for rn, fr in R3.items():
            cfgs.append(dict(name='T%d_%s_%s' % (tier, tn, rn), tier=tier, design=tn, rule=rn, layers=[r[roles[0]]] + [r[roles[1]]] * 3 + [r[roles[2]]],
                             fracs=[fr[0], fr[1] / 3, fr[1] / 3, fr[1] / 3, fr[2]]))
    for tn, roles in TYPES5.items():
        for rn, fr in R5.items():
            cfgs.append(dict(name='T%d_%s_%s' % (tier, tn, rn), tier=tier, design=tn, rule=rn, layers=[r[x] for x in roles], fracs=fr))
POOL = {'stiff': ['steel_A36', 'sic', 'bmg_vitreloy1', 'cvd_diamond', 'hex_carbon_twisted_stack'], 'malleable': ['copper_annealed', 'Ti6Al4V', 'al_honeycomb_crush', 'carbon_nanolattice'],
        'compliant': ['natural_rubber', 'polyurethane_viscoelastic', 'shear_thickening_gel', 'graphene_foam_superelastic']}
for tn in ['earth_like_core_mantle_crust', 'reversed_core_mantle_crust', 'hard_face_crush_back']:
    roles = TYPES3[tn]; fr = R3['golden']
    for a in POOL[roles[0]]:
        for b in POOL[roles[1]]:
            for c_ in POOL[roles[2]]:
                cfgs.append(dict(name='MIX_%s_%s_%s_%s' % (tn, a, b, c_), tier=0, design=tn, rule='golden', layers=[a, b, b, b, c_], fracs=[fr[0], fr[1] / 3, fr[1] / 3, fr[1] / 3, fr[2]]))
HIST = None
def impact_batch(cl, kcap=KCAP):
    n = len(cl); NN = 7; NS_ = 6
    m = np.zeros((n, NN)); k = np.zeros((n, NS_)); c = np.zeros((n, NS_)); sc = np.zeros((n, NS_)); st = np.zeros((n, NS_)); duct = np.ones((n, NS_), bool)
    co = np.zeros((n, NS_), bool); gap = np.zeros((n, NS_)); thick = np.zeros(n)
    for i, g in enumerate(cl):
        m[i, 0] = M_I; m[i, -1] = M_P; dx = []; P = []
        for L in range(5):
            Mp = MAT[g['layers'][L]]; mm = M_A * g['fracs'][L]; m[i, L + 1] = mm; dx.append(mm / Mp[1]); P.append(Mp)
        thick[i] = sum(dx)
        k[i, 0] = min(kcap, 1.0 / (T_I / (2 * E_I) + dx[0] / (2 * P[0][0]))); sc[i, 0] = P[0][2]; st[i, 0] = 1e30; co[i, 0] = True; gap[i, 0] = 0.7 * dx[0] / 2
        for L in range(4):
            a, b = P[L], P[L + 1]; ca, cb = dx[L] / (2 * a[0]), dx[L + 1] / (2 * b[0]); kk = min(kcap, 1.0 / (ca + cb))
            eta = (a[4] * ca + b[4] * cb) / (ca + cb); mr = m[i, L + 1] * m[i, L + 2] / (m[i, L + 1] + m[i, L + 2])
            k[i, L + 1] = kk; c[i, L + 1] = eta * math.sqrt(kk * mr); sc[i, L + 1] = min(a[2], b[2]); st[i, L + 1] = min(a[3], b[3]); duct[i, L + 1] = a[5] and b[5]
            gap[i, L + 1] = 0.7 * (dx[L] + dx[L + 1]) / 2
        k[i, 5] = min(kcap, 2 * P[4][0] / dx[4]); sc[i, 5] = P[4][2]; st[i, 5] = P[4][3]; duct[i, 5] = P[4][5]; co[i, 5] = False; gap[i, 5] = 0.7 * dx[4] / 2  # back layer bonded to the protected item [ASSUMED]
        c[i, 0] = P[0][4] * math.sqrt(k[i, 0] * M_I * m[i, 1] / (M_I + m[i, 1])); c[i, 5] = P[4][4] * math.sqrt(k[i, 5] * m[i, 5] * M_P / (m[i, 5] + M_P))
    kl = np.where(k < 1e11, 100 * k, 0.0)
    mr_all = m[:, :-1] * m[:, 1:] / (m[:, :-1] + m[:, 1:])
    dt = 0.2 * float(np.sqrt(mr_all / np.maximum(k + kl, 1e-30)).min())
    nst = int(math.ceil(TMAX / dt))
    x = np.zeros((n, NN)); v = np.zeros((n, NN)); v[:, 0] = V0; p = np.zeros((n, NS_)); failed = np.zeros((n, NS_), bool)
    pk = np.zeros(n); dis = np.zeros(n); stroke = np.zeros(n)
    for _ in range(nst):
        s = x[:, 1:] - x[:, :-1]; ds = v[:, 1:] - v[:, :-1]
        f = k * (s - p)
        cmask = co | failed
        yc = f < -sc
        if yc.any():
            pn = np.where(yc, s + sc / k, p); dis += (sc * np.abs(pn - p) * yc).sum(1); p = pn; f = np.where(yc, -sc, f)
        yt = (f > st) & ~cmask
        if yt.any():
            dyt = yt & duct
            pn = np.where(dyt, s - st / k, p); dis += (st * np.abs(pn - p) * dyt).sum(1); p = pn; f = np.where(dyt, st, f)
            failed |= yt & ~duct; cmask = co | failed
        ov = -s - gap; f = f - np.where(ov > 0, kl * ov, 0.0)
        fd = c * ds
        active = ~cmask | (f < 0)
        f = np.where(cmask, np.minimum(f, 0.0), f); fd = np.where(active, fd, 0.0)
        ft = f + fd
        dis += (np.where(active, c * ds * ds, 0.0)).sum(1) * dt
        F = np.zeros((n, NN)); F[:, :-1] += ft; F[:, 1:] -= ft
        v += F / m * dt; x += v * dt
        pk = np.maximum(pk, -ft[:, 5]); stroke = np.maximum(stroke, x[:, 1] - x[:, 5])
        if HIST is not None: HIST.append(-ft[:, 5].copy())
    vi = v[:, 0]
    reb = np.where(vi < 0, 0.5 * M_I * vi ** 2, 0.0) / KE0
    kep = 0.5 * M_P * v[:, -1] ** 2 / KE0
    return dict(peak=pk, rebound=reb, dissipated=dis / KE0, protected_ke=kep, stroke=stroke, thick=thick, dt=dt, steps=nst)

IMP = impact_batch(cfgs)
imp_rows = {}
for i, g in enumerate(cfgs):
    imp_rows[g['name']] = dict(tier=g['tier'], design=g['design'], rule=g['rule'], layers=g['layers'], mass_fractions=[V(f, 'DERIVED') for f in g['fracs']],
        feasible_thickness=bool(IMP['thick'][i] <= THK_MAX), peak_force_on_item_MPa=V(IMP['peak'][i] / 1e6, 'MODELED'), rebound_share=V(IMP['rebound'][i], 'MODELED'),
        dissipated_share=V(IMP['dissipated'][i], 'MODELED'), protected_item_ke_share=V(IMP['protected_ke'][i], 'MODELED'), stroke_mm=V(IMP['stroke'][i] * 1e3, 'MODELED'), thickness_mm=V(IMP['thick'][i] * 1e3, 'MODELED'))
def best_of(filt):
    idx = [i for i, g in enumerate(cfgs) if filt(g) and IMP['thick'][i] <= THK_MAX]
    if not idx: return None
    i = min(idx, key=lambda j: (IMP['peak'][j], cfgs[j]['name'])); return cfgs[i]['name']
imp_best = {}
for tier in [1, 2, 3, 4]:
    imp_best['tier_%d' % tier] = dict(best=best_of(lambda g, t=tier: g['tier'] == t), best_mono_stiff='T%d_mono_stiff' % tier, best_mono_malleable='T%d_mono_malleable' % tier, best_mono_compliant='T%d_mono_compliant' % tier)
    for dz in list(TYPES3) + list(TYPES5):
        imp_best['tier_%d' % tier]['best_' + dz] = best_of(lambda g, t=tier, d=dz: g['tier'] == t and g['design'] == d)
imp_best['all_materials_mix'] = best_of(lambda g: g['tier'] == 0)
for dz in ['earth_like_core_mantle_crust', 'reversed_core_mantle_crust', 'hard_face_crush_back']:
    imp_best['all_materials_mix_best_' + dz] = best_of(lambda g, d=dz: g['tier'] == 0 and g['design'] == d)
rule_rank = {}
for tier in [1, 2, 3, 4]:
    for dz in list(TYPES3) + list(TYPES5):
        vals = {g['rule']: IMP['peak'][i] / 1e6 for i, g in enumerate(cfgs) if g['tier'] == tier and g['design'] == dz and IMP['thick'][i] <= THK_MAX}
        if vals: rule_rank['T%d_%s' % (tier, dz)] = {k: V(v, 'MODELED') for k, v in sorted(vals.items())}
w3['impact_1d_lumped'] = dict(areal_mass_kg_m2=V(M_A, 'ASSUMED'), striker_kg_m2=V(M_I, 'ASSUMED'), striker_speed_m_s=V(V0, 'ASSUMED'), item_kg_m2=V(M_P, 'ASSUMED'),
    max_thickness_m=V(THK_MAX, 'ASSUMED'), stiffness_cap_N_m3=V(KCAP, 'ASSUMED'), time_step_s=V(IMP['dt'], 'MODELED'), steps=V(IMP['steps'], 'MODELED'), duration_s=V(TMAX, 'ASSUMED'),
    materials={k: dict(E_Pa=V(v[0], 'ASSUMED' if 'ASSUMED' in v[7] else 'PUBLISHED'), rho=V(v[1], 'ASSUMED' if 'ASSUMED' in v[7] else 'PUBLISHED'), compressive_cap_Pa=V(v[2], 'ASSUMED'),
                      tensile_cap_Pa=V(v[3], 'ASSUMED'), loss_factor=V(v[4], 'ASSUMED'), ductile=v[5], tier=v[6], source=v[7]) for k, v in MAT.items()},
    roles={str(k): v for k, v in ROLE.items()}, thickness_rules=dict(three_layer={k: [V(x, 'DERIVED') for x in v] for k, v in R3.items()}, five_layer={k: [V(x, 'DERIVED') for x in v] for k, v in R5.items()}),
    rows=imp_rows, best=imp_best, rule_comparison=rule_rank,
    note='1-D lumped column, 5 layers x 1 element; no lateral load spreading (which favors stiff outer shells in 2-D and 3-D), no fracture mechanics beyond a tension cutoff, rate stiffening of gels not modeled; stiffness above the cap is clipped so rigid-mode peaks are lower bounds')
# fluid / wave loads: mount transmissibility over the 6 to 14 s band
def trans(r, z): return math.sqrt((1 + (2 * z * r) ** 2) / ((1 - r * r) ** 2 + (2 * z * r) ** 2))
def motion(r, z): return 1.0 / math.sqrt((1 - r * r) ** 2 + (2 * z * r) ** 2)
band = np.linspace(6.0, 14.0, 161)
MODES = {'rigid_deflect_Tn_0p5s': (0.5, 0.05), 'stiff_tuned_Tn_3s': (3.0, 0.05), 'go_with_flow_Tn_30s_z0p1': (30.0, 0.1), 'go_with_flow_Tn_30s_z0p3': (30.0, 0.3),
         'go_with_flow_golden_Tn_14phi_s_z0p2': (14.0 * PHI, 0.2), 'go_with_flow_fibonacci_Tn_21s_z0p2': (21.0, 0.2), 'go_with_flow_Tn_60s_z0p2': (60.0, 0.2),
         'resonant_trap_Tn_10s_z0p05': (10.0, 0.05)}
wave = {}
for k, (Tn, z) in MODES.items():
    rs = Tn / band
    wave[k] = dict(worst_force_transmissibility=V(max(trans(r, z) for r in rs), 'DERIVED'), best_force_transmissibility=V(min(trans(r, z) for r in rs), 'DERIVED'),
                   worst_relative_motion=V(max(motion(r, z) * r * r for r in rs), 'DERIVED'))
w3['wave_mount_6_to_14s'] = dict(rows=wave, note='single-degree mount under harmonic wave load; go-with-the-flow buys low transmitted force with large body motion; malleable yielding is one-shot and not repeatable for waves')
# slicing through: drag per metre on a 5 m body in 1 m/s current
DRAG = {'flat_plate_broadside_2d': (1.98, 'PUBLISHED Hoerner'), 'circular_tube_subcritical': (1.2, 'PUBLISHED textbook'), 'wedge_or_ellipse_4to1': (0.3, 'ASSUMED'), 'streamlined_strut_fairing': (0.1, 'ASSUMED')}
drag = {k: dict(Cd=V(cd, tg.split()[0]), force_N_per_m=V(0.5 * 1025.0 * cd * 5.0 * 1.0 ** 2, 'DERIVED'), source=tg) for k, (cd, tg) in DRAG.items()}
w3['slicing_drag_064'] = dict(rows=drag, gain_streamlined_vs_tube=V(1.2 / 0.1, 'DERIVED'), diameter_m=V(5.0, 'ASSUMED'), current_m_s=V(1.0, 'ASSUMED'))
# vibration: single vs two-stage (core-mantle) isolation, equal static deflection
FN = 2.0; ZV = 0.05; fv = np.logspace(-1, math.log10(400.0), 1200); bandv = (fv >= 10.0) & (fv <= 200.0)
def T1s(f): r = f / FN; return np.sqrt((1 + (2 * ZV * r) ** 2) / ((1 - r * r) ** 2 + (2 * ZV * r) ** 2))
def T2s(f, mu, kr):
    m1 = 1.0; ks = m1 * (2 * math.pi * FN) ** 2; k2 = ks * (1 + kr) / kr; k1 = kr * k2  # 1/k1 + 1/k2 = 1/ks
    m2 = mu * m1; c1 = 2 * ZV * math.sqrt(k1 * m1); c2 = 2 * ZV * math.sqrt(k2 * m1); w = 2 * math.pi * f
    a11 = -m1 * w * w + k1 + 1j * w * c1; a12 = -(k1 + 1j * w * c1); a22 = -m2 * w * w + k1 + k2 + 1j * w * (c1 + c2); b2 = k2 + 1j * w * c2
    x2 = b2 / (a22 - a12 * a12 / a11); x1 = -a12 * x2 / a11; return np.abs(x1)
vib = {'single_stage': dict(worst_band_dB=V(20 * np.log10(T1s(fv)[bandv].max()), 'DERIVED'), resonance_peak=V(T1s(fv).max(), 'DERIVED'))}
MUS = {'mu_0p1': 0.1, 'mu_1_over_phi3': PHI ** -3, 'mu_1_over_phi2': PHI ** -2, 'mu_1_over_phi': 1 / PHI, 'mu_1': 1.0, 'mu_phi': PHI, 'mu_2': 2.0, 'mu_3': 3.0}
KRS = {'k_equal': 1.0, 'k_phi': PHI, 'k_1_over_phi': 1 / PHI, 'k_fib_3_over_2': 1.5, 'k_fib_5_over_8': 5 / 8.0, 'k_chaos': float(0.25 + 2.5 * uniformize(logistic(1, 0.41))[0])}
two = {}
for mn, mu in MUS.items():
    for kn, kr in KRS.items():
        T = T2s(fv, mu, kr); two['%s_%s' % (mn, kn)] = dict(worst_band_dB=V(20 * np.log10(T[bandv].max()), 'MODELED'), resonance_peak=V(T.max(), 'MODELED'))
bv = min(two, key=lambda k: (two[k]['worst_band_dB']['value'], k))
vib['two_stage_core_mantle'] = two; vib['best_two_stage'] = bv
vib['gain_dB_best_two_stage_vs_single'] = V(vib['single_stage']['worst_band_dB']['value'] - two[bv]['worst_band_dB']['value'], 'MODELED')
w3['vibration_isolation_10_to_200Hz'] = dict(single_stage_fn_Hz=V(FN, 'ASSUMED'), damping_ratio=V(ZV, 'ASSUMED'), rows=vib,
    note='core-mantle stack = compliant mantle, dense core mass, compliant outer mount; equal total static deflection; two resonances replace one')
# thermal shock resistance R = sigma (1-nu)/(E alpha)
TS_ = {'alumina': (300e6, 0.22, 370e9, 8.1e-6, 'fracture'), 'sic': (400e6, 0.14, 410e9, 4.0e-6, 'fracture'), 'cvd_diamond': (1000e6, 0.0691, 1143e9, 1.0e-6, 'fracture'),
       'concrete': (3e6, 0.2, 30e9, 10e-6, 'fracture'), 'soda_lime_glass': (50e6, 0.22, 70e9, 9e-6, 'fracture'), 'graphite_polycrystal_hex_carbon': (30e6, 0.2, 10e9, 4e-6, 'fracture'),
       'copper_annealed': (70e6, 0.34, 117e9, 16.5e-6, 'yield onset'), 'aluminum_6061_T6': (276e6, 0.33, 68.9e9, 23.6e-6, 'yield onset'),
       'Ti6Al4V': (880e6, 0.342, 113.8e9, 8.6e-6, 'yield onset'), 'steel_A36': (250e6, 0.29, 200e9, 11.7e-6, 'yield onset'), 'silicone_rubber': (7e6, 0.49, 2e6, 3e-4, 'tear onset')}
tsr = {k: dict(R_K=V(s * (1 - nu) / (E * a), 'DERIVED'), mode=md) for k, (s, nu, E, a, md) in TS_.items()}
w3['thermal_shock_050_048'] = dict(rows=tsr, inputs='strengths, Poisson, E, CTE are representative [ASSUMED] except diamond E and Poisson [PUBLISHED Klein-Cardinale 1993]')
# graded CTE interlayers copper -> diamond
EA, AA, EB, AB = 117e9, 16.5e-6, 1143e9, 1.0e-6
def max_step(fr):
    f = [0.0] + list(fr) + [1.0]; E_ = [EA + (EB - EA) * x for x in f]; a_ = [AA + (AB - AA) * x for x in f]
    return max(2 * E_[i] * E_[i + 1] / (E_[i] + E_[i + 1]) * abs(a_[i] - a_[i + 1]) / (1 - 0.2) for i in range(len(f) - 1))
grad = {}
def max_step_pair(f1, f2):
    E1_, E2_ = EA + (EB - EA) * f1, EA + (EB - EA) * f2; a1_, a2_ = AA + (AB - AA) * f1, AA + (AB - AA) * f2
    return 2 * E1_ * E2_ / (E1_ + E2_) * abs(a1_ - a2_) / (1 - 0.2)
for N in [1, 3, 5, 8]:
    lin = [(i + 1) / (N + 1) for i in range(N)]
    gw = np.cumsum([PHI ** i for i in range(N + 1)]); gold = list(gw[:-1] / gw[-1])
    fw = np.cumsum(fib(N + 1)); fibr = list(fw[:-1] / fw[-1])
    chs = sorted(list(uniformize(logistic(N, 0.29))))
    lo_, hi_ = 0.0, max_step([])
    for _ in range(60):
        sm = 0.5 * (lo_ + hi_); f = 0.0; frs = []
        for _s in range(N):
            a_, b_ = f, 1.0
            for _b in range(60):
                mid = 0.5 * (a_ + b_)
                if max_step_pair(f, mid) <= sm: a_ = mid
                else: b_ = mid
            f = a_; frs.append(f)
        if max_step_pair(f, 1.0) <= sm: hi_ = sm
        else: lo_ = sm
    grad['N_%d' % N] = {nm: V(max_step(fr) / 1e6, 'MODELED') for nm, fr in [('linear', lin), ('golden_geometric', gold), ('fibonacci', fibr), ('chaos_sorted', chs)]}
    grad['N_%d' % N]['minimax_optimized'] = V(hi_ / 1e6, 'MODELED')
grad['direct_bond_MPa_per_K'] = V(max_step([]) / 1e6, 'MODELED')
w3['graded_cte_copper_to_diamond_MPa_per_K'] = dict(rows=grad, note='max interface mismatch stress per kelvin, biaxial, Poisson 0.2 [ASSUMED]; interlayer properties mixed linearly by fraction [ASSUMED]')
OUT['W3_interaction_modes_and_layers'] = w3

# =====================================================================================
# W4 close the three Wave-1 unmodeled items
# =====================================================================================
w4 = {}
# 048 pump pressure: Hagen-Poiseuille laminar channels
RW_, CPW, KW, MUW = 997.0, 4181.0, 0.607, 0.890e-3
ETA_P = 0.5; DTA = 35.0
def g048(L, dfrac, ell, dTc, kg, dpmax):
    d = dfrac * L
    q_th = (DTA - dTc) / (L * L / (2 * kg) + L * L / (math.pi * 4.36 * KW))
    q_dp = dpmax * math.pi * d ** 4 * RW_ * CPW * dTc / (128 * MUW * ell ** 2 * L * L)
    q_re = 2300.0 * math.pi * MUW * d * RW_ * CPW * dTc / (4 * RW_ * L * L * ell)
    q = min(q_th, q_dp, q_re); Vd = q * L * L * ell / (RW_ * CPW * dTc); dp = 128 * MUW * ell * Vd / (math.pi * d ** 4)
    phi_ch = math.pi * d * d / (4 * L * L); cop = q * L * L * ell / (dp * Vd / ETA_P) if dp > 0 else float('inf')
    lim = 'thermal' if q == q_th else ('pressure' if q == q_dp else 'laminar')
    return dict(q=q, q_net=q * (1 - phi_ch), dp=dp, cop=cop, re=4 * RW_ * Vd / (math.pi * MUW * d), phi=phi_ch, lim=lim)
Ls = list(np.geomspace(0.02e-3, 2e-3, 121)) + [1e-3 / PHI, 0.5e-3, 1e-3]
grid = []
for L in Ls:
    for df in [0.2, 0.3, 0.4, 0.5]:
        for ell in [5e-3, 10e-3, 20e-3, 50e-3]:
            for chn, dTc in [('single_pass_5K', 5.0), ('double_helix_counterflow_eff_2p5K', 2.5)]:
                for kg in [0.6, 1.2, 3.0]:
                    for dpm in [50e3, 200e3]:
                        r = g048(L, df, ell, dTc, kg, dpm); r.update(L=L, df=df, ell=ell, ch=chn, kg=kg, dpm=dpm); grid.append(r)
def pick(filt, key='q_net'):
    c_ = [r for r in grid if filt(r)]
    return max(c_, key=lambda r: (r[key], -r['L'], r['df'], -r['ell'], r['ch'])) if c_ else None
def fmt48(r):
    if r is None: return None
    return dict(spacing_mm=V(r['L'] * 1e3, 'ASSUMED'), channel_d_over_spacing=V(r['df'], 'ASSUMED'), channel_length_mm=V(r['ell'] * 1e3, 'ASSUMED'), channel=r['ch'], gel_k=V(r['kg'], 'ASSUMED'),
                dp_cap_kPa=V(r['dpm'] / 1e3, 'ASSUMED'), heat_W_cm3=V(r['q'] / 1e6, 'MODELED'), heat_net_of_channel_volume_W_cm3=V(r['q_net'] / 1e6, 'MODELED'),
                dp_kPa=V(r['dp'] / 1e3, 'MODELED'), COP=V(r['cop'], 'MODELED'), reynolds=V(r['re'], 'MODELED'), channel_volume_share=V(r['phi'], 'MODELED'), limited_by=r['lim'])
w48 = {}
w48['wave1_point_L0p5mm_with_film_and_dp'] = fmt48(pick(lambda r: abs(r['L'] - 0.5e-3) < 1e-12 and r['df'] == 0.3 and r['ell'] == 10e-3 and r['ch'].startswith('double') and r['kg'] == 0.6 and r['dpm'] == 200e3))
for kg in [0.6, 1.2, 3.0]:
    for cmin in [0, 10, 100, 1000]:
        w48['best_kgel_%g_COP_min_%d' % (kg, cmin)] = fmt48(pick(lambda r, kg=kg, cmin=cmin: r['kg'] == kg and r['cop'] >= cmin))
for ell in [5e-3, 10e-3, 20e-3, 50e-3]:
    w48['best_kgel_0p6_COP_min_100_length_%gmm' % (ell * 1e3)] = fmt48(pick(lambda r, ell=ell: r['kg'] == 0.6 and r['cop'] >= 100 and r['ell'] == ell))
w48['best_golden_spacing_kgel_0p6_COP100'] = fmt48(pick(lambda r: abs(r['L'] - 1e-3 / PHI) < 1e-12 and r['kg'] == 0.6 and r['cop'] >= 100))
w4['048_pump_pressure'] = dict(rows=w48, wave1_ceiling_W_cm3=V(156.0, 'MODELED', 'Wave 1, no film resistance, no pressure drop'), allowed_rise_K=V(DTA, 'ASSUMED'),
    water='rho 997, cp 4181, k 0.607, mu 0.890e-3 near 25 C [PUBLISHED property tables]', pump_efficiency=V(ETA_P, 'ASSUMED'),
    model='gel conduction q L^2/(2k) as Wave 1, laminar film Nu 4.36 [PUBLISHED constant-flux value], Hagen-Poiseuille dP = 128 mu l Q/(pi d^4), laminar cap Re 2300; COP = eta rho cp dTc / dP',
    grid_points=V(len(grid), 'MODELED'))
# 063 stray light around the stacked parts
ISO = 181.99; THR63 = 158.923
rows63 = {}
for coat, Rb, tg in [('bare_metal', 0.5, 'ASSUMED'), ('black_paint', 0.05, 'ASSUMED'), ('cnt_black_hex_carbon', 1 - 0.99965, 'PUBLISHED')]:
    for nb in [0, 1, 2, 3, 4]:
        for encl, Ag in [('shared_enclosure', 1.0), ('split_enclosures_1e-2_aperture', 1e-2), ('split_enclosures_1e-3_aperture', 1e-3)]:
            for tis in [1e-3, 1e-4]:
                for rx, G in [('open_detector_NA0p14', 0.14 ** 2), ('single_mode_fiber', 0.14 ** 2 * (10.4e-6 / 1e-3) ** 2)]:
                    stray = 8 * tis * 0.5 * G * Rb ** nb * Ag
                    tot = 10 ** (-ISO / 10) + stray
                    rows63['%s_b%d_%s_tis%g_%s' % (coat, nb, encl, tis, rx)] = dict(coating=coat, bounces=nb, enclosure=encl, tis=tis, receiver=rx,
                        stray_only_dB=V(-10 * math.log10(stray), 'MODELED'), realistic_total_dB=V(-10 * math.log10(tot), 'MODELED'))
best63 = max(rows63, key=lambda k: (rows63[k]['realistic_total_dB']['value'], k))
pass63 = sum(1 for v in rows63.values() if v['realistic_total_dB']['value'] >= THR63)
typ = rows63['black_paint_b2_shared_enclosure_tis0.0001_open_detector_NA0p14']['realistic_total_dB']['value']
w4['063_stray_light'] = dict(ideal_component_sum_dB=V(ISO, 'MODELED', 'Wave 1'), one_photon_threshold_dB=V(THR63, 'DERIVED', 'Wave 1'), rows=rows63, best=best63,
    best_dB=V(rows63[best63]['realistic_total_dB']['value'], 'MODELED'), configs=V(len(rows63), 'MODELED'), configs_past_threshold=V(pass63, 'MODELED'),
    typical_black_paint_2_bounce_shared_dB=V(typ, 'MODELED'),
    inputs='8 scattering surfaces [ASSUMED], half of scatter heads back [ASSUMED], fiber NA 0.14 and mode field 10.4 um [PUBLISHED Corning SMF-28], 1 mm beam [ASSUMED], CNT black 99.965 percent absorption [PUBLISHED maker figure]')
# 044 amplifier spontaneous emission at 0.699997 cavity gain
TP_ = 300.003; TH = 1000.0
rows44 = {}
for G in [0.0, 0.699997, 0.9, 0.99]:
    te = TP_ / (1 - G); gg = G / TP_
    for nsp in [1.0, 1.5, 2.0]:
        if G == 0.0 and nsp != 1.0: continue
        for N0 in [1.0, 1e2, 1e4, 1e6]:
            Ns = N0 * math.exp(-TH / te); na = nsp * gg * te * (1 - math.exp(-TH / te))
            snr = Ns * Ns / (Ns + 2 * Ns * na + na + na * na)
            rows44['G%g_nsp%g_N0_%g' % (G, nsp, N0)] = dict(gain=V(G, 'ASSUMED' if G not in (0.699997,) else 'DERIVED'), n_sp=V(nsp, 'DERIVED' if nsp == 1.0 else 'ASSUMED'),
                start_photons=V(N0, 'ASSUMED'), hold_ns=V(TH, 'ASSUMED'), tau_eff_ns=V(te, 'DERIVED'), signal_left=V(Ns, 'MODELED'), ase_photons=V(na, 'MODELED'),
                snr_dB=V(10 * math.log10(snr), 'MODELED'), penalty_vs_lossless_dB=V(10 * math.log10(N0 / snr), 'MODELED'))
def r44(G, nsp, N0): return rows44['G%g_nsp%g_N0_%g' % (G, nsp, N0)]
w4['044_ase_noise'] = dict(rows=rows44, passive_tau_ns=V(TP_, 'MODELED', 'Wave 1 passive best'),
    snr_gain_vs_passive_dB_at_1e6_nsp1p5=V(r44(0.699997, 1.5, 1e6)['snr_dB']['value'] - r44(0.0, 1.0, 1e6)['snr_dB']['value'], 'MODELED'),
    model='dn/dt = -n/tau_eff + n_sp G/tau_p; single-mode photon statistics SNR = Ns^2/(Ns + 2 Ns n + n + n^2); quantum-limited amplifier n_sp = 1 [PUBLISHED Caves 1982 noise limit]',
    note='a gain-held pulse cannot keep a single-photon or quantum state: the added noise floor is at least one photon-equivalent')
OUT['W4_closed_items'] = w4

# =====================================================================================
# families, build chain, matrix, leftovers, output
# =====================================================================================
FAM = {
 '039': ('(PN-9C) duct waste-heat recovery', ['thermal', 'electrical', 'acoustic'], ['thermal_shock', 'vibration'], 'duct wall: no gain (air films govern)'),
 '040': ('(#386) multi-lane flow network', ['electrical', 'acoustic', 'thermal'], ['vibration', 'fluid'], 'no hex-carbon lever computed'),
 '041': ('hybrid battery-supercap split', ['electrical', 'thermal'], ['thermal_shock'], 'graphene electrode window raises the supercap share'),
 '042': ('salt-liquid drying regeneration', ['thermal', 'electrical'], ['thermal_shock'], 'exchanger wall: no gain (air films govern)'),
 '043': ('(#382) triangulated net', ['acoustic', 'electrical', 'optical'], ['impact', 'vibration'], 'sandwich depth, cell-axis honeycomb, bonded vs slipping stacks, interlocked tiles'),
 '044': ('tunable gel-on-Si3N4 light gate', ['optical', 'thermal', 'electrical'], ['thermal_shock'], 'no stiffness lever; ASE closed in W4'),
 '045': ('waste-energy hubs', ['thermal', 'electrical', 'acoustic'], ['thermal_shock', 'vibration'], 'exchanger wall: no gain (air films govern)'),
 '046': ('pipe pins (inner-wall protection)', ['electrical', 'thermal', 'acoustic'], ['fluid'], 'graphene coating: long-term galvanic risk, no gain claimed'),
 '047': ('gravity movers', ['electrical', 'acoustic', 'thermal'], ['vibration', 'impact'], 'two-stage core-mantle pod mounts; lighter tier-2+ pod shells'),
 '048': ('gel computing medium + cooled skin', ['thermal', 'electrical', 'optical'], ['thermal_shock'], 'graphene-filled gel k lever (ASSUMED); microchannel pressure closed in W4'),
 '049': ('direct-facet VCSEL light power link', ['optical', 'thermal', 'electrical'], ['thermal_shock'], 'diamond entry + graphite spreader under the emitters'),
 '050': ('earth-sheltered Dataplex', ['thermal', 'electrical', 'acoustic'], ['thermal_shock', 'vibration'], 'diamond entry + graphite spreaders; graded copper-to-diamond bonds'),
 '051': ('wave/energy-split barrier bank', ['acoustic', 'electrical', 'optical'], ['fluid', 'impact'], 'sandwich liners; graphene concrete'),
 '053': ('chaos / alternating fins', ['thermal', 'acoustic', 'electrical'], ['vibration'], 'graphite fins at equal mass'),
 '054': ('anatomy sensing hearing strip', ['acoustic', 'electrical', 'thermal'], ['vibration'], 'graphene diaphragms (mass drop)'),
 '055': ('see-through relay', ['optical', 'electrical', 'thermal'], ['impact'], 'graphene EMI skin costs transmission'),
 '057': ('earth detector network', ['acoustic', 'electrical', 'thermal'], ['vibration'], 'no hex-carbon lever computed'),
 '062': ('Vision cone-tip liquid-lens zoom', ['optical', 'electrical', 'thermal'], ['impact', 'vibration'], 'graphene window skin costs transmission'),
 '063': ('air-gapped one-way optical prism gate', ['optical', 'thermal', 'electrical'], ['vibration'], 'CNT-black (rolled hex-carbon) baffles; stray light closed in W4'),
 '064': ('mobile underwater tunnels', ['acoustic', 'electrical', 'optical'], ['fluid', 'impact'], 'sandwich hull; 62 GHz radar unusable in seawater (Wave 1)'),
}
CHAIN = {
 'impact': {t: imp_best['tier_%d' % t]['best'] for t in [1, 2, 3, 4]},
 'vibration': {1: 'natural_rubber mantle + steel core (two-stage)', 2: 'polyurethane mantle + Ti6Al4V core (two-stage)', 3: 'shear-thickening gel mantle + bmg core (two-stage)', 4: 'graphene foam mantle + cvd_diamond or twisted-stack core (two-stage)'},
 'thermal_shock': {1: 'copper / aluminum spreaders, steel housings', 2: 'Ti6Al4V or SiC parts', 3: 'graphite spreaders, minimax-graded interlayers', 4: 'cvd_diamond entry + graphite spreader'},
 'fluid': {1: 'steel or concrete hull, compliant long-period mount', 2: 'cfrp hull, streamlined fairing', 3: 'cfrp faces + aluminum hex core sandwich, graphene concrete liners', 4: 'diamond-faced hex-carbon-core sandwich (paper ceiling)'},
}
fams = {}
for fid, (title, chans, loads, hexrole) in FAM.items():
    fams[fid] = dict(title=title, filter_channels=chans, filter_stack='vote_2_of_3_diverse (Da cross-channel + Db observer + Df spectral line), plus OR fallback for single-detector stealth types',
                     hex_carbon_role=hexrole, loads=loads, build_chain={l: {str(t): CHAIN[l][t] for t in [1, 2, 3, 4]} for l in loads})
OUT['families'] = fams
OUT['filed_provisionals_control_rows'] = 'the 34 filed provisionals are not re-simulated one by one; the W1 filter stacks apply wherever a filed spec has a controller and two or more sensor channels, and the W3 tier chain applies to housings, mounts and heat paths; shared rows only'
MECH = ['W1_multi_signal_filters', 'W2_hex_carbon', 'W3_modes_layers_chain', 'W4_closed_items']
mat = {}
for fid in FAM:
    mat[fid] = {'W1_multi_signal_filters': 'mapped (generic model)', 'W2_hex_carbon': 'computed' if fid in ('039', '041', '042', '043', '048', '049', '050', '051', '053', '054', '055', '062', '063', '064') else 'mapped or no lever',
                'W3_modes_layers_chain': 'computed (' + ', '.join(FAM[fid][2]) + ')', 'W4_closed_items': 'computed' if fid in ('048', '063', '044') else 'n/a'}
OUT['all_against_all_matrix'] = dict(mechanisms=MECH, rows=mat)

# leftovers to watch (exact gaps)
S1 = OUT['W1_multi_signal_filters']['stacks']
best_spoof = max(S1, key=lambda k: (S1[k]['detection']['consistent_spoof']['value'], k))
leftover('W1', 'physically consistent spoof (all channels moved together): best stack ' + best_spoof + ' catches only this share; gap to full detection', 1 - S1[best_spoof]['detection']['consistent_spoof']['value'])
best_tone = max(S1, key=lambda k: (S1[k]['detection']['stealth_tone']['value'], k))
leftover('W1', 'hidden tone inside one 64-sample window: best stack ' + best_tone + '; gap to full detection (streaming catches it later)', 1 - S1[best_tone]['detection']['stealth_tone']['value'])
leftover('W1', '3-of-5 voting loses stealth catches vs 2-of-3 (stealth mean gap)', S1['vote_2_of_3_diverse']['stealth_mean']['value'] - S1['vote_3_of_5_diverse']['stealth_mean']['value'])
SC = OUT['W1_multi_signal_filters']['sampling_schedules']
leftover('W1', 'logistic chaos schedule max wait vs periodic (windows)', SC['logistic_chaos_uniformized']['max_wait_windows']['value'] - SC['periodic_every_4']['max_wait_windows']['value'], unit='windows')
leftover('W1', 'Fibonacci-word schedule duty short of the 0.25 target', 0.25 - SC['fibonacci_word_gaps_3_5']['duty']['value'])
leftover('W1', 'latency floor is the 8-sample hop of the model, not the filters', 8.0, 'ASSUMED', 'samples')
r01 = w2['043_stiffness_per_relative_density']['rows']['rho_0.1']
leftover('W2', '043 flat hex-ring honeycomb in-plane vs triangulated net at rho 0.1', r01['flat_triangulated_net_in_plane']['value'] - r01['flat_hex_ring_honeycomb_in_plane']['value'])
leftover('W2', '043 twisted / stacked hexagonal layers in-plane gain over rho/3 (exactly none)', 0.0, 'DERIVED')
sq = w2['twisted_stack_ply_sequences']['rows']['N_34']
leftover('W2', 'golden-angle 34-ply isotropy vs full-turn Bouligand (E min/max gap)', sq['full_turn_bouligand_180_over_N']['E_min_over_max']['value'] - sq['golden_angle_137p508deg_step']['E_min_over_max']['value'])
leftover('W2', 'golden-angle 34-ply extension-bending coupling left (non-symmetric stack)', sq['golden_angle_137p508deg_step']['extension_bending_coupling']['value'])
leftover('W2', '1.1 deg helicoid 34 plies stays anisotropic (E min/max)', sq['helicoid_1p1deg_magic_angle_step']['E_min_over_max']['value'])
sp = w2['spreader_hotspot']['rows']
leftover('W2', 'graphite sheet heated through its face, 1 mm: dT penalty vs copper (K)', sp['graphite_sheet_hex_carbon']['dT_equal_thickness_1mm_K']['value'] - sp['copper']['dT_equal_thickness_1mm_K']['value'], unit='K')
c41r = w2['041_supercap_window']['rows']
leftover('W2', '041 2x window still above the constant-current floor (tau capped at 300 s)', c41r['window_x2']['battery_heat_ratio']['value'] - w2['041_supercap_window']['floor']['value'])
leftover('W2', '055 one graphene layer transmission cost', 0.989035 - w2['optical_skin_055_062']['layers']['1_layer']['relay_055_transmission']['value'])
leftover('W2', '039/042 duct wall graphite vs aluminum U gain above 1', w2['039_042_duct_wall']['U_gain_graphite_vs_aluminum']['value'] - 1.0)
leftover('W2', 'carbon nanolattice strength exists only in micro-scale prints; lonsdaleite strength is a simulation', 0.0, 'ASSUMED')
IR = w3['impact_1d_lumped']['rows']
for t in [1, 2, 3]:
    g_ = IR['T%d_graded_hard_front_golden' % t]['peak_force_on_item_MPa']['value']; f_ = IR['T%d_graded_hard_front_fibonacci' % t]['peak_force_on_item_MPa']['value']
    leftover('W3', 'tier %d graded hard-front: golden vs Fibonacci thickness peak force gap (MPa)' % t, f_ - g_, unit='MPa')
for t in [1, 2, 3, 4]:
    nm = imp_best['tier_%d' % t]['best']; mc = IR['T%d_mono_compliant' % t]
    if mc['feasible_thickness']:
        leftover('W3', 'tier %d best layered design vs plain compliant monolith peak force gap (MPa)' % t, mc['peak_force_on_item_MPa']['value'] - IR[nm]['peak_force_on_item_MPa']['value'], unit='MPa')
VR = w3['vibration_isolation_10_to_200Hz']['rows']
leftover('W3', 'two-stage core-mantle resonance peak rise over single stage (transmissibility)', VR['two_stage_core_mantle'][VR['best_two_stage']]['resonance_peak']['value'] - VR['single_stage']['resonance_peak']['value'])
WM = w3['wave_mount_6_to_14s']['rows']
leftover('W3', 'go-with-the-flow 60 s mount body motion vs rigid (relative motion)', WM['go_with_flow_Tn_60s_z0p2']['worst_relative_motion']['value'] - WM['rigid_deflect_Tn_0p5s']['worst_relative_motion']['value'])
GR = w3['graded_cte_copper_to_diamond_MPa_per_K']['rows']['N_8']
leftover('W3', 'golden-geometric grading vs minimax grading, 8 interlayers (MPa/K)', GR['golden_geometric']['value'] - GR['minimax_optimized']['value'], unit='MPa/K')
leftover('W3', 'Fibonacci grading vs minimax grading, 8 interlayers (MPa/K)', GR['fibonacci']['value'] - GR['minimax_optimized']['value'], unit='MPa/K')
R48 = w4['048_pump_pressure']['rows']
leftover('W4', '048 Wave 1 point (0.5 mm) loses heat once film resistance is counted (W/cm3)', 156.0 - R48['wave1_point_L0p5mm_with_film_and_dp']['heat_W_cm3']['value'], unit='W/cm3')
leftover('W4', '048 double-helix 2.5 K coolant rise doubles flow; single pass wins once pressure is counted (COP 100 best is single pass)', 0.0, 'MODELED')
S63 = w4['063_stray_light']
leftover('W4', '063 typical black paint, 2 bounces, shared box vs ideal sum (dB)', 181.99 - S63['typical_black_paint_2_bounce_shared_dB']['value'], unit='dB')
leftover('W4', '063 configs short of the 158.923 dB one-photon line', S63['configs']['value'] - S63['configs_past_threshold']['value'], unit='configs')
R44 = w4['044_ase_noise']['rows']
leftover('W4', '044 gain-held 1 us pulse, n_sp 1.5, 1e6 photons: penalty vs a lossless hold (dB)', R44['G0.699997_nsp1.5_N0_1e+06']['penalty_vs_lossless_dB']['value'], unit='dB')
leftover('W4', '044 single-photon start: SNR stays below 0 dB at every gain (best dB)', max(v['snr_dB']['value'] for k, v in R44.items() if k.endswith('N0_1')), unit='dB')
HL = w2['064_051_hull_at_100m']['rows']
leftover('W2', '064 tier 4 diamond-faced hex-carbon-core sandwich is heavier than the tier 3 cfrp/aluminum-hex sandwich (kg/m3 per R^2)', HL['sandwich_cvd_diamond_faces_hex_carbon_core']['wall_mass_per_R2_kg_m3']['value'] - HL['sandwich_cfrp_faces_al_hex_core']['wall_mass_per_R2_kg_m3']['value'], unit='kg/m3')
IT4 = imp_best['tier_4']['best']; IT3 = imp_best['tier_3']['best']
leftover('W3', 'tier 4 impact best needs a much thicker stack than tier 3 best (mm)', IR[IT4]['thickness_mm']['value'] - IR[IT3]['thickness_mm']['value'], unit='mm')
OUT['leftovers_to_watch'] = LEFT
OUT['meta'] = dict(run='ALL-AGAINST-ALL-PUBLIC-WAVE2-DEC11', builds_on='ALL-AGAINST-ALL-OVERHAUL-DEC11 (Wave 1)', seed=SEED, sole_inventor='the project',
                   statement='all results are paper models that need hardware prototypes; published products are bars only and are never claimed on their own')

def canon(o): return json.dumps(o, sort_keys=True, separators=(',', ':'), allow_nan=False)
txt = canon(OUT)
os.makedirs(RES, exist_ok=True)
with open(os.path.join(RES, 'public_wave2_overhaul.json'), 'w') as fh:
    fh.write(json.dumps(OUT, sort_keys=True, indent=1, allow_nan=False)); fh.write('\n')
print('canonical sha256', hashlib.sha256(txt.encode()).hexdigest())
