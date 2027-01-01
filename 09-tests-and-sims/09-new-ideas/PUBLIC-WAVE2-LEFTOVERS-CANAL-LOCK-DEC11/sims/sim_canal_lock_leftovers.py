#!/usr/bin/env python3
# sim_canal_lock_leftovers.py - PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11 (public families only)
# . Simulation and math only. No packet, spec, filing card, claim file or PDF is edited.
# No claim text. Nothing built, bench-tested, filed, sent or posted. Every result is a paper model that needs a bench prototype.
# Builds on ../ALL-AGAINST-ALL-PUBLIC-WAVE2-DEC11/ (Wave-2 public baselines copied as printed there).
# Tags: PUBLISHED = figure printed by a named source, DERIVED = arithmetic on published or textbook relations,
#       MODELED = output of this script, ASSUMED = input chosen for a sweep or a representative value to be replaced by a datasheet.
# Deterministic: fixed seeds, no clock, sorted JSON keys, full float precision.
# Run: python3 sims/sim_canal_lock_leftovers.py   (numpy + scipy)
import json, math, os, hashlib
import numpy as np
from scipy import special, signal, sparse
from scipy.sparse import linalg as spla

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

W2 = dict(spoof_catch_best_passive=V(0.121, 'MODELED', 'Wave-2 vote_2_of_3_diverse, consistent spoof'), spoof_gap=V(0.879, 'MODELED'),
          vib_two_stage_peak=V(24.6427, 'MODELED'), vib_single_peak=V(10.0541, 'DERIVED'), vib_peak_gap=V(14.5886, 'MODELED'),
          vib_two_stage_band_dB=V(-51.2495, 'MODELED'), vib_gain_dB=V(24.582, 'MODELED'),
          copper_1mm_dT=V(44.518, 'MODELED'), graphite_1mm_face_dT=V(269.427, 'MODELED'), graphite_face_penalty=V(224.909, 'MODELED'),
          hybrid_diamond_graphite_dT=V(5.18007, 'MODELED', 'graphite through-plane term dropped in Wave 2 [ASSUMED]'),
          graphene_layer_cost_055=V(0.0227478, 'MODELED'), relay_055_one_layer=V(0.966287, 'MODELED'))
OUT['wave2_anchors'] = W2

# =====================================================================================
# L1 canal-lock signal admission room + extra orthogonal channels (consistent spoof leftover)
# =====================================================================================
rng = np.random.default_rng(SEED)
L = 64; SEAL = 32; NCH = 6; MAIN = [0, 1, 2, 3]; EXTRA = [4, 5]
CHN = ['optical', 'thermal', 'acoustic', 'electrical', 'extra_impedance', 'extra_timing_phase']
G = np.array([1.0, 0.8, 0.6, 1.2, 0.9, 0.7]); LAG = np.array([0, 2, 0, 0, 1, 3]); SN = 0.1
PH_AR = 0.995; SD_AR = 0.8; A_CYC = 0.6; F0 = 1.0 / 50.0; PAD = 8
TAU_HOLD = 200.0; CH_AMP = 0.1; ALPHA = 0.3; FPR_T = 0.01
SDS = math.sqrt(SD_AR ** 2 + A_CYC ** 2 / 2.0); SPOOF = 0.5
MAXLAG = int(LAG.max()); TV = L - MAXLAG  # valid lag-compensated samples 0..TV-1
DW = np.arange(SEAL, TV)  # closed dwell samples used by the lock checks
DEC = np.exp(-(DW - SEAL + 1) / TAU_HOLD)

def gen_state(n, rng, challenge=True):
    tot = L + PAD
    e = rng.standard_normal((n, tot)) * SD_AR * math.sqrt(1 - PH_AR ** 2)
    x0 = rng.standard_normal(n) * SD_AR
    a = signal.lfilter([1.0], [1.0, -PH_AR], e, axis=1, zi=(PH_AR * x0)[:, None])[0]
    ph = rng.uniform(0, 2 * math.pi, n); t = np.arange(tot)
    s = a + A_CYC * np.sin(2 * math.pi * F0 * t[None, :] + ph[:, None])
    ks = PAD + SEAL  # first closed sample in s index
    held = s[:, ks - 1]
    tt = np.arange(ks, tot)
    s[:, ks:] = held[:, None] * np.exp(-(tt - ks + 1) / TAU_HOLD)[None, :]
    p = np.where(rng.random((n, L - SEAL)) < 0.5, -1.0, 1.0)
    r = np.zeros((n, L)); r[:, SEAL:] = signal.lfilter([ALPHA], [1.0, -(1 - ALPHA)], p, axis=1)
    if challenge: s[:, PAD:] += CH_AMP * r
    return s, r
def sense(s, rng, n):
    X = np.empty((n, NCH, L))
    for c in range(NCH): X[:, c, :] = G[c] * s[:, PAD - LAG[c]:PAD - LAG[c] + L]
    return X + SN * rng.standard_normal(X.shape)
def legit(n, rng):
    s, r = gen_state(n, rng); return sense(s, rng, n), r
def spoof(kind, n, rng):
    sg = np.where(rng.random(n) < 0.5, -1.0, 1.0); off = SPOOF * SDS * sg
    if kind in ('K6_in_chamber_step_during_dwell', 'K7_in_chamber_slow_ramp_during_dwell'):
        s, r = gen_state(n, rng)
        if kind.startswith('K6'):
            on = rng.integers(SEAL + 4, L - 8, n); t = np.arange(L + PAD)[None, :]
            s = s + off[:, None] * (t >= (PAD + on)[:, None])
        else:
            t = np.arange(L + PAD); ramp = np.clip((t - PAD - SEAL) / float(L - SEAL), 0, 1)
            s = s + off[:, None] * ramp[None, :]
        return sense(s, rng, n), r
    if kind == 'K4_replay_all6_old_key':
        s_old, _ = gen_state(n, rng)          # recorded block with a different key
        _, r = gen_state(n, rng, challenge=False)  # current key (not seen by attacker)
        X = sense(s_old, rng, n); X += (G * SPOOF * SDS)[None, :, None] * sg[:, None, None]
        return X, r
    X, r = legit(n, rng)
    if kind == 'K1_wave2_consistent_spoof_main4':
        on = rng.integers(8, 57, n)
        for c in MAIN:
            for i in range(n): X[i, c, on[i] + LAG[c]:] += G[c] * off[i]
    elif kind == 'K2_pre_admission_consistent_main4':
        for c in MAIN: X[:, c, :] += G[c] * off[:, None]
    elif kind == 'K3_pre_admission_consistent_all6':
        for c in range(NCH): X[:, c, :] += G[c] * off[:, None]
    return X, r
KINDS = ['K1_wave2_consistent_spoof_main4', 'K2_pre_admission_consistent_main4', 'K3_pre_admission_consistent_all6',
         'K4_replay_all6_old_key', 'K6_in_chamber_step_during_dwell', 'K7_in_chamber_slow_ramp_during_dwell']

def est_state(X, chans):
    Gc = G[chans]; num_ = np.zeros((X.shape[0], TV))
    for j, c in enumerate(chans): num_ += Gc[j] * X[:, c, LAG[c]:LAG[c] + TV]
    return num_ / float((Gc ** 2).sum())
def movmean(a, m=8):
    cs = np.cumsum(a, axis=-1); cs = np.concatenate([np.zeros(a.shape[:-1] + (1,)), cs], axis=-1)
    return (cs[..., m:] - cs[..., :-m]) / m
def scores(X, r, lockchans):
    n = X.shape[0]; S = {}
    sm = np.zeros((n, L)); g0 = G[[0, 2, 3]]
    sm = (g0[0] * X[:, 0, :] + g0[1] * X[:, 2, :] + g0[2] * X[:, 3, :]) / float((g0 ** 2).sum())
    res = []
    for c in EXTRA:
        pred = G[c] * sm[:, MAXLAG - LAG[c]:L - LAG[c]]; res.append((X[:, c, MAXLAG:] - pred) ** 2)
    S['C1_extra_channel_cross_check'] = movmean(res[0] + res[1]).max(1)
    se = est_state(X, lockchans)[:, DW]; rr = r[:, DW]
    A = np.stack([np.ones_like(rr), np.broadcast_to(DEC, rr.shape), rr], -1)
    AtA = np.einsum('nti,ntj->nij', A, A); Aty = np.einsum('nti,nt->ni', A, se)
    b = np.linalg.solve(AtA, Aty[..., None])[..., 0]
    S['C2_keyed_challenge_response'] = np.abs(b[:, 2] - CH_AMP)
    e = se - np.einsum('nti,ni->nt', A, b); m = e.shape[1]; cs = np.cumsum(e, 1); k = np.arange(1, m)
    cus = np.abs(cs[:, :-1] - (k / m)[None, :] * cs[:, -1:]) / np.sqrt(k * (m - k) / m)[None, :]
    S['C3_closed_hold_step'] = cus[:, 3:-3].max(1)
    return S
CHECKS = ['C1_extra_channel_cross_check', 'C2_keyed_challenge_response', 'C3_closed_hold_step']
CONFIGS = {'extra_channels_only_no_lock': (['C1_extra_channel_cross_check'], list(range(NCH))),
           'lock_challenge_and_hold_main4_only': (['C2_keyed_challenge_response', 'C3_closed_hold_step'], MAIN),
           'full_canal_lock_plus_extra_channels': (CHECKS, list(range(NCH)))}
NTR = 4000; NTE = 4000; NSP = 1000
rtr = np.random.default_rng(SEED + 1); rte = np.random.default_rng(SEED + 2); rsp = np.random.default_rng(SEED + 3)
Xtr, Rtr = legit(NTR, rtr); Xte, Rte = legit(NTE, rte)
SPX = {k: spoof(k, NSP, rsp) for k in KINDS}
lock = {}
for cfg, (chk, lc) in CONFIGS.items():
    Str = scores(Xtr, Rtr, lc); Ste = scores(Xte, Rte, lc)
    def flag(S, q): 
        f = np.zeros(len(S[chk[0]]), bool)
        for c in chk: f |= S[c] > np.quantile(Str[c], q)
        return f
    lo, hi = 0.5, 1.0 - 1e-7
    for _ in range(50):
        mid = 0.5 * (lo + hi)
        if flag(Str, mid).mean() > FPR_T: lo = mid
        else: hi = mid
    q = hi
    det = {}
    for k in KINDS:
        Sk = scores(SPX[k][0], SPX[k][1], lc); det[k] = V(flag(Sk, q).mean(), 'MODELED')
    per = {}
    for c in chk:
        thr = np.quantile(Str[c], 1 - FPR_T)
        per[c] = {k: V((scores(SPX[k][0], SPX[k][1], lc)[c] > thr).mean(), 'MODELED') for k in KINDS}
    lock[cfg] = dict(checks=chk, lock_state_channels=[CHN[c] for c in lc], per_check_quantile=V(q, 'MODELED'),
                     false_reject_test=V(flag(Ste, q).mean(), 'MODELED'), detection=det, single_check_at_0p01=per)
KEYBITS = 32
FILL = 32; SEALT = 2; DWELL = L - SEAL; OPEN = 2; DRAIN = 8; CYC = FILL + SEALT + DWELL + OPEN + DRAIN
thr_ = {str(kc): V(min(1.0, kc * FILL / float(CYC)), 'DERIVED') for kc in [1, 2, 3]}
OUT['L1_canal_lock_signal_admission'] = dict(
    setup=dict(channels=CHN, gains=[V(g, 'ASSUMED') for g in G], lags=[V(int(l), 'ASSUMED') for l in LAG], sensor_noise_sd=V(SN, 'ASSUMED'),
               block_samples=V(L, 'ASSUMED'), seal_sample=V(SEAL, 'ASSUMED'), hold_relax_tau_samples=V(TAU_HOLD, 'ASSUMED'),
               challenge_amp_state_units=V(CH_AMP, 'ASSUMED'), challenge_lowpass_alpha=V(ALPHA, 'ASSUMED'), challenge_key_bits_per_block=V(KEYBITS, 'ASSUMED'),
               spoof_size_state_sd=V(SPOOF, 'ASSUMED', 'same as Wave 2'), target_false_reject=V(FPR_T, 'ASSUMED'),
               rule='downstream gate opens only if every check passes; any flag diverts the block to the dump/bleed lane'),
    configs=lock,
    key_guess_pass_probability=V(2.0 ** -KEYBITS, 'DERIVED', 'synthetic stream that must match a fresh 32-bit keyed challenge by chance'),
    throughput=dict(fill=V(FILL, 'ASSUMED'), seal=V(SEALT, 'ASSUMED'), dwell=V(DWELL, 'ASSUMED'), open=V(OPEN, 'ASSUMED'), drain=V(DRAIN, 'ASSUMED'),
                    cycle_samples=V(CYC, 'DERIVED'), throughput_by_chambers=thr_, chambers_for_full_throughput=V(int(math.ceil(CYC / float(FILL))), 'DERIVED'),
                    mean_latency_samples=V(FILL / 2.0 + SEALT + DWELL + OPEN, 'DERIVED'), max_latency_samples=V(FILL + SEALT + DWELL + OPEN, 'DERIVED'),
                    sample_rate_hz=V(1000.0, 'ASSUMED')))
FULL = lock['full_canal_lock_plus_extra_channels']
leftover('L1', 'pre-admission consistent change on all 6 channels (sensor-equivalent to a genuine input): miss share', 1 - FULL['detection']['K3_pre_admission_consistent_all6']['value'])
leftover('L1', 'in-chamber slow ramp during dwell: miss share', 1 - FULL['detection']['K7_in_chamber_slow_ramp_during_dwell']['value'])
leftover('L1', 'Wave-2 type consistent spoof on main 4: remaining miss share', 1 - FULL['detection']['K1_wave2_consistent_spoof_main4']['value'])
leftover('L1', 'replay of a recorded block (old key) on all 6 channels: miss share', 1 - FULL['detection']['K4_replay_all6_old_key']['value'])
leftover('L1', 'single chamber throughput short of 1', 1 - thr_['1']['value'], tag='DERIVED')

# =====================================================================================
# L2 canal-lock staged damping + parallel bypass channels on the two-stage core-mantle mount
# =====================================================================================
FN = 2.0; ZV = 0.05; fv = np.logspace(-1, math.log10(400.0), 1200); bandv = (fv >= 10.0) & (fv <= 200.0); WV = 2 * math.pi * fv
def T1s(f): r = f / FN; return np.sqrt((1 + (2 * ZV * r) ** 2) / ((1 - r * r) ** 2 + (2 * ZV * r) ** 2))
M1 = 1.0; KS = M1 * (2 * math.pi * FN) ** 2
def mount(mu=3.0, kr=1.0, extra=None):
    extra = extra or {}
    k2 = KS * (1 + kr) / kr; k1 = kr * k2; m2 = mu * M1
    c1 = 2 * ZV * math.sqrt(k1 * M1); c2 = 2 * ZV * math.sqrt(k2 * M1)
    masses = [M1, m2 + extra.get('rigid_add', 0.0)]; els = []  # (i, j, z array) j=-1 base
    els.append((0, 1, k1 + 1j * WV * c1)); els.append((1, -1, k2 + 1j * WV * c2))
    if 'kelvin_c2_zeta' in extra: els.append((1, -1, 1j * WV * 2 * extra['kelvin_c2_zeta'] * math.sqrt(k2 * M1)))
    for key, (i, j, kref) in {'maxwell_core_base': (1, -1, k2), 'maxwell_core_base_2': (1, -1, k2), 'maxwell_payload_core': (0, 1, k1)}.items():
        if key in extra:
            kd_r, fr = extra[key]; kd = kd_r * kref; cd = kd / (2 * math.pi * fr)
            els.append((i, j, kd * 1j * WV * cd / (kd + 1j * WV * cd)))
    for key, host in {'tmd_core': 1, 'tmd_payload': 0}.items():
        if key in extra:
            mr, ft, za = extra[key]; ma = mr * masses[host]; ka = ma * (2 * math.pi * ft) ** 2; ca = 2 * za * math.sqrt(ka * ma)
            masses.append(ma); els.append((len(masses) - 1, host, ka + 1j * WV * ca))
    n = len(masses); A = np.zeros((len(fv), n, n), complex); b = np.zeros((len(fv), n), complex)
    for i, mi in enumerate(masses): A[:, i, i] -= mi * WV ** 2
    for i, j, z in els:
        A[:, i, i] += z
        if j >= 0: A[:, j, j] += z; A[:, i, j] -= z; A[:, j, i] -= z
        else: b[:, i] += z
    x = np.linalg.solve(A, b[..., None])[..., 0]
    T = np.abs(x[:, 0])
    out = dict(peak=float(T.max()), band_dB=float(20 * np.log10(T[bandv].max())), f_peak=float(fv[np.argmax(T)]))
    if n > 2: out['tmd_rel_peak'] = float(np.abs(x[:, 2] - x[:, 1 if 'tmd_core' in extra else 0]).max())
    return out, T
base, Tb = mount()
# resonance frequencies of the baseline
pk = [i for i in range(1, len(fv) - 1) if Tb[i] > Tb[i - 1] and Tb[i] > Tb[i + 1]]
FR = [float(fv[i]) for i in pk]
cands = {}
for z in [0.05, 0.1, 0.2, 0.3, 0.5, 1.0]:
    cands['kelvin_c2_extra_zeta_%g' % z] = {'kelvin_c2_zeta': z}
for kd in [0.1, 0.3, 1.0, 3.0]:
    for fi, fr in enumerate(FR):
        for s in [0.5, 1.0, 2.0]:
            cands['maxwell_bleed_core_base_kd%g_f%d_s%g' % (kd, fi, s)] = {'maxwell_core_base': (kd, fr * s)}
            cands['maxwell_bleed_payload_core_kd%g_f%d_s%g' % (kd, fi, s)] = {'maxwell_payload_core': (kd, fr * s)}
for kd in [0.3, 1.0]:
    for s in [0.5, 1.0, 2.0]:
        if len(FR) >= 2: cands['staged_2chamber_bleed_core_base_kd%g_s%g' % (kd, s)] = {'maxwell_core_base': (kd, FR[0] * s), 'maxwell_core_base_2': (kd, FR[1] * s)}
for host in ['tmd_core', 'tmd_payload']:
    for mr in [0.02, 0.05, 0.1, 0.2]:
        for fi, fr in enumerate(FR):
            for tr in [0.8, 0.9, 0.95, 1.0]:
                for za in [0.05, 0.1, 0.2, 0.3]:
                    cands['%s_m%g_f%d_t%g_z%g' % (host, mr, fi, tr, za)] = {host: (mr, fr * tr, za)}
vres = {}
for k in sorted(cands):
    o, _ = mount(extra=cands[k]); vres[k] = o
# same added mass bolted rigidly to the core (fair control for the tuned-mass branch)
ctrl = {}
for mr in [0.02, 0.05, 0.1, 0.2]:
    o, _ = mount(extra={'rigid_add': mr * 3.0}); ctrl['rigid_mass_core_m%g' % mr] = o
def best_under(lim):
    keep_ = [k for k in vres if vres[k]['band_dB'] <= lim]
    return min(keep_, key=lambda k: (vres[k]['peak'], k)) if keep_ else None
b0 = best_under(base['band_dB'] + 1e-9); b1 = best_under(base['band_dB'] + 1.0); b3 = best_under(base['band_dB'] + 3.0)
bu = min(vres, key=lambda k: (vres[k]['peak'], k))
# combo: best core TMD + best staged bleed
_tc = [k for k in vres if k.startswith('tmd_core')]
_tk = [k for k in _tc if vres[k]['band_dB'] <= base['band_dB'] + 1.0] or _tc
bt = min(_tk, key=lambda k: (vres[k]['peak'], k))
bm = min([k for k in vres if k.startswith('maxwell') or k.startswith('staged')], key=lambda k: (vres[k]['peak'] + 0.0 * vres[k]['band_dB'], k))
combo_ex = dict(cands[bt]); combo_ex.update(cands[bm]); combo, _ = mount(extra=combo_ex)
def pv(k): return dict(peak=V(vres[k]['peak'], 'MODELED'), band_dB=V(vres[k]['band_dB'], 'MODELED'), f_peak_Hz=V(vres[k]['f_peak'], 'MODELED'),
                      **({'tmd_rel_motion_peak': V(vres[k]['tmd_rel_peak'], 'MODELED')} if 'tmd_rel_peak' in vres[k] else {}))
fam_best = {}
for fam in ['kelvin', 'maxwell_bleed_core_base', 'maxwell_bleed_payload_core', 'staged_2chamber', 'tmd_core', 'tmd_payload']:
    ks = [k for k in vres if k.startswith(fam)]
    kk = min(ks, key=lambda k: (vres[k]['peak'], k)); kc = [k for k in ks if vres[k]['band_dB'] <= base['band_dB'] + 1e-9]
    fam_best[fam] = dict(lowest_peak=dict(name=kk, **pv(kk)), lowest_peak_keeping_band=(dict(name=min(kc, key=lambda k: (vres[k]['peak'], k)), **pv(min(kc, key=lambda k: (vres[k]['peak'], k)))) if kc else None))
single_peak = float(T1s(fv).max()); single_band = float(20 * np.log10(T1s(fv)[bandv].max()))
OUT['L2_canal_lock_damping_two_stage_mount'] = dict(
    setup=dict(mu=V(3.0, 'ASSUMED', 'Wave-2 best mu_3_k_equal'), k_split=V(1.0, 'ASSUMED'), fn_single_Hz=V(FN, 'ASSUMED'), damping=V(ZV, 'ASSUMED'),
               note='Maxwell element = spring kd in series with a bleed orifice dashpot cd (one lock chamber that bleeds through an orifice); staged = two chambers tuned to the two modes; TMD = parallel tuned-mass bypass channel'),
    baseline=dict(single_peak=V(single_peak, 'DERIVED'), single_band_dB=V(single_band, 'DERIVED'), two_stage_peak=V(base['peak'], 'MODELED'), two_stage_band_dB=V(base['band_dB'], 'MODELED'),
                  mode_freqs_Hz=[V(f, 'MODELED') for f in FR]),
    best_keeping_full_band=dict(name=b0, **pv(b0)) if b0 else None, best_within_1dB=dict(name=b1, **pv(b1)) if b1 else None,
    best_within_3dB=dict(name=b3, **pv(b3)) if b3 else None, lowest_peak_any_band=dict(name=bu, **pv(bu)),
    by_family=fam_best, rigid_mass_controls={k: dict(peak=V(v['peak'], 'MODELED'), band_dB=V(v['band_dB'], 'MODELED')) for k, v in ctrl.items()},
    tmd_core_best_by_mass={('m%g' % mr): (lambda kk: dict(name=kk, **pv(kk), band_loss_dB=V(vres[kk]['band_dB'] - base['band_dB'], 'MODELED'),
        rigid_same_mass_band_dB=V(ctrl['rigid_mass_core_m%g' % mr]['band_dB'], 'MODELED'), rigid_same_mass_peak=V(ctrl['rigid_mass_core_m%g' % mr]['peak'], 'MODELED')))(
        min([k for k in vres if k.startswith('tmd_core_m%g_' % mr) and vres[k]['band_dB'] <= base['band_dB'] + 1.0] or [k for k in vres if k.startswith('tmd_core_m%g_' % mr)], key=lambda k: (vres[k]['peak'], k)))
        for mr in [0.02, 0.05, 0.1, 0.2]},
    combo_tmd_plus_bleed=dict(parts=[bt, bm], peak=V(combo['peak'], 'MODELED'), band_dB=V(combo['band_dB'], 'MODELED')), candidates=len(vres))
VB = OUT['L2_canal_lock_damping_two_stage_mount']
if b0: leftover('L2', 'best peak keeping full Wave-2 band isolation: remaining rise over single stage', vres[b0]['peak'] - single_peak)
leftover('L2', 'best tuned-mass bypass within 1 dB: band dB given up vs Wave-2 two-stage', vres[b1]['band_dB'] - base['band_dB'], unit='dB')
leftover('L2', 'best tuned-mass bypass: band isolation short of a rigid bolt-on of the same mass', VB['tmd_core_best_by_mass']['m0.2']['band_dB']['value'] - VB['tmd_core_best_by_mass']['m0.2']['rigid_same_mass_band_dB']['value'], unit='dB')
leftover('L2', 'best tuned-mass bypass: peak relative stroke of the tuned mass (per unit base motion)', vres[b1]['tmd_rel_peak'])
leftover('L2', 'best tuned-mass bypass peak minus single-stage peak (negative means below the single stage)', vres[b1]['peak'] - single_peak)
leftover('L2', 'lowest peak at any band cost: band dB given up vs Wave-2 two-stage', vres[bu]['band_dB'] - base['band_dB'], unit='dB')

# =====================================================================================
# L3 thermal: axisymmetric 2-D (r, z) finite-volume spreader with extra parallel vertical channels
# =====================================================================================
Q = 100.0; A_SPOT = 0.005; H_BACK = 5000.0; R_OUT = 0.1
def spread_dT_w2(k_in, k_z, t):
    m = math.sqrt(H_BACK / (k_in * t)); x = m * A_SPOT
    return Q * special.k0(x) / (2 * math.pi * k_in * t * x * special.k1(x)) + Q * t / (k_z * math.pi * A_SPOT ** 2)
NR = 140
rf = np.concatenate([np.linspace(0, A_SPOT, 31)[:-1], A_SPOT * np.geomspace(1, R_OUT / A_SPOT, NR - 29)])  # faces
rc = 0.5 * (rf[1:] + rf[:-1]); NRc = len(rc); AR = math.pi * (rf[1:] ** 2 - rf[:-1] ** 2)
def fv_solve(layers):
    # layers: list of (thickness, nz, kr_fn(r), kz_fn(r)) top to bottom
    dz = []; KR = []; KZ = []
    for t, nz, kr, kz in layers:
        for _ in range(nz): dz.append(t / nz); KR.append(kr(rc)); KZ.append(kz(rc))
    nzt = len(dz); N = nzt * NRc; idx = lambda iz, ir: iz * NRc + ir
    rows = []; cols = []; vals = []; rhs = np.zeros(N); diag = np.zeros(N)
    for iz in range(nzt):
        d = dz[iz]
        for ir in range(NRc - 1):
            rface = rf[ir + 1]
            R1 = math.log(rface / rc[ir]) / (2 * math.pi * KR[iz][ir] * d); R2 = math.log(rc[ir + 1] / rface) / (2 * math.pi * KR[iz][ir + 1] * d)
            g = 1.0 / (R1 + R2); a_, b_ = idx(iz, ir), idx(iz, ir + 1)
            diag[a_] += g; diag[b_] += g; rows += [a_, b_]; cols += [b_, a_]; vals += [-g, -g]
        if iz < nzt - 1:
            g = AR / (dz[iz] / (2 * KZ[iz]) + dz[iz + 1] / (2 * KZ[iz + 1]))
            for ir in range(NRc):
                a_, b_ = idx(iz, ir), idx(iz + 1, ir); diag[a_] += g[ir]; diag[b_] += g[ir]; rows += [a_, b_]; cols += [b_, a_]; vals += [-g[ir], -g[ir]]
    gb = AR / (dz[-1] / (2 * KZ[-1]) + 1.0 / H_BACK)
    for ir in range(NRc): diag[idx(nzt - 1, ir)] += gb[ir]
    spot = rc < A_SPOT; qa = Q / (math.pi * A_SPOT ** 2)
    for ir in np.where(spot)[0]: rhs[idx(0, ir)] += qa * AR[ir]
    M = sparse.csr_matrix((np.concatenate([vals, diag]), (np.concatenate([rows, np.arange(N)]), np.concatenate([cols, np.arange(N)]))), shape=(N, N))
    T = spla.spsolve(M.tocsc(), rhs).reshape(nzt, NRc)
    top = T[0]; gtop = AR / (dz[0] / (2 * KZ[0])) * 0 + 1.0
    # surface temperature: half-cell correction under the spot
    surf = top + np.where(spot, qa * dz[0] / (2 * KZ[0]), 0.0)
    return float(surf[0]), float((surf[spot] * AR[spot]).sum() / AR[spot].sum())
cst = lambda v: (lambda r: np.full_like(r, v, dtype=float))
K_CU = 401.0; K_GIN = 1700.0; K_GZ = 5.0; K_D = 2000.0; RHO = dict(cu=8960.0, g=2100.0, d=3515.0); AMASS = 8.96
def comp(f, via):
    # via in {'cu_vias', 'edge_on_radial_graphite', 'edge_on_random_graphite'}; f = area fill of vertical channels (array or float)
    if via == 'cu_vias': kz_v, kr_v, rho_v = K_CU, K_CU, RHO['cu']
    elif via == 'edge_on_radial_graphite': kz_v, kr_v, rho_v = K_GIN, K_GIN, RHO['g']
    else: kz_v, kr_v, rho_v = K_GIN, math.sqrt(K_GIN * K_GZ), RHO['g']
    return kz_v, kr_v, rho_v
def stack(td, f_of_r, via, tB=None):
    kz_v, kr_v, rho_v = comp(0, via)
    favg = float((f_of_r(rc) * AR).sum() / AR.sum()) if callable(f_of_r) else f_of_r
    fr_ = f_of_r if callable(f_of_r) else cst(f_of_r)
    rhoB = favg * rho_v + (1 - favg) * RHO['g']
    if tB is None: tB = (AMASS - RHO['d'] * td) / rhoB
    lay = []
    if td > 0: lay.append((td, 3, cst(K_D), cst(K_D)))
    lay.append((tB, 12, lambda r: fr_(r) * kr_v + (1 - fr_(r)) * K_GIN, lambda r: fr_(r) * kz_v + (1 - fr_(r)) * K_GZ))
    return fv_solve(lay), tB
th = {}
th['anchor_w2_formula'] = dict(copper_1mm=V(spread_dT_w2(401.0, 401.0, 1e-3), 'MODELED'), graphite_1mm_face=V(spread_dT_w2(1700.0, 5.0, 1e-3), 'MODELED'))
cu1 = fv_solve([(1e-3, 12, cst(K_CU), cst(K_CU))]); gr1 = fv_solve([(1e-3, 12, cst(K_GIN), cst(K_GZ))])
cuM = fv_solve([(AMASS / RHO['cu'], 12, cst(K_CU), cst(K_CU))])
hyb_w2, tgh = stack(0.3e-3, 0.0, 'cu_vias')
th['fv_2d_baselines'] = dict(copper_1mm_peak=V(cu1[0], 'MODELED'), copper_1mm_spot_mean=V(cu1[1], 'MODELED'),
                             graphite_1mm_face_peak=V(gr1[0], 'MODELED'), graphite_1mm_face_spot_mean=V(gr1[1], 'MODELED'),
                             graphite_face_penalty_peak=V(gr1[0] - cu1[0], 'MODELED'),
                             hybrid_0p3mm_diamond_plus_flat_graphite_equal_mass_peak=V(hyb_w2[0], 'MODELED', 'graphite through-plane resistance now included'),
                             hybrid_graphite_thickness_mm=V(tgh * 1e3, 'DERIVED'))
eqt = {}
for via in ['cu_vias', 'edge_on_radial_graphite', 'edge_on_random_graphite']:
    for f in [0.02, 0.05, 0.1, 0.2, 0.5, 1.0]:
        (pk_, mn_), _ = stack(0.0, f, via, tB=1e-3); eqt['%s_f%g' % (via, f)] = dict(peak=V(pk_, 'MODELED'), penalty_vs_copper_1mm=V(pk_ - cu1[0], 'MODELED'))
th['equal_thickness_1mm_channels'] = eqt
gr1f = fv_solve([(1e-3, 24, cst(K_GIN), cst(K_GZ))]); cu1f = fv_solve([(1e-3, 24, cst(K_CU), cst(K_CU))])
hyf = fv_solve([(0.3e-3, 6, cst(K_D), cst(K_D)), (tgh, 24, cst(K_GIN), cst(K_GZ))])
th['grid_check_double_z_cells'] = dict(copper_1mm_peak=V(cu1f[0], 'MODELED'), graphite_1mm_face_peak=V(gr1f[0], 'MODELED'), hybrid_peak=V(hyf[0], 'MODELED'))
eqm = {}
for td in [0.0, 0.1e-3, 0.2e-3, 0.3e-3]:
    for via in ['cu_vias', 'edge_on_radial_graphite', 'edge_on_random_graphite']:
        for f in [0.0, 0.02, 0.05, 0.1, 0.2, 0.3, 0.5, 1.0]:
            (pk_, mn_), tB = stack(td, f, via)
            eqm['td%gmm_%s_f%g' % (td * 1e3, via, f)] = dict(peak=V(pk_, 'MODELED'), spot_mean=V(mn_, 'MODELED'), spreader_mm=V(tB * 1e3, 'DERIVED'),
                                                             gain_vs_copper_equal_mass=V(cuM[0] / pk_, 'MODELED'))
# tree-branched (Christmas-tree / constructal) channel taper: fill high under the spot, thinning outward, same channel mass as uniform 0.1
def taper(p, f_mean=0.1, via='cu_vias'):
    shape = lambda r: np.minimum(1.0, (np.maximum(r, A_SPOT) / A_SPOT) ** (-p))
    sc = f_mean * AR.sum() / float((shape(rc) * AR).sum())
    return lambda r: np.minimum(1.0, sc * shape(r))
tree = {}
for via in ['cu_vias', 'edge_on_radial_graphite']:
    for p in [0.0, 0.5, 1.0, 1.5]:
        (pk_, mn_), tB = stack(0.3e-3, taper(p, 0.1, via), via)
        tree['%s_taper_p%g_mean_fill_0p1' % (via, p)] = dict(peak=V(pk_, 'MODELED'), gain_vs_copper_equal_mass=V(cuM[0] / pk_, 'MODELED'))
th['tree_taper_equal_channel_mass'] = tree
bestm = min(eqm, key=lambda k: (eqm[k]['peak']['value'], k))
best_practical = min([k for k in eqm if 'radial' not in k], key=lambda k: (eqm[k]['peak']['value'], k))
th['equal_mass_channels'] = eqm; th['copper_equal_mass_peak'] = V(cuM[0], 'MODELED')
th['best_equal_mass'] = dict(name=bestm, **eqm[bestm]); th['best_equal_mass_without_ideal_radial'] = dict(name=best_practical, **eqm[best_practical])
th['setup'] = dict(Q_W=V(Q, 'ASSUMED'), spot_radius_m=V(A_SPOT, 'ASSUMED'), back_h=V(H_BACK, 'ASSUMED'), outer_radius_m=V(R_OUT, 'ASSUMED'),
                   k=dict(copper=V(K_CU, 'PUBLISHED'), graphite_in=V(K_GIN, 'ASSUMED'), graphite_through=V(K_GZ, 'ASSUMED'), diamond=V(K_D, 'ASSUMED')),
                   note='axisymmetric finite-volume model; channel layers are smeared as an anisotropic composite (parallel mixing [ASSUMED]); radial edge-on graphite assumes ideal branching lamellae so k_r = k_z = in-plane value (axisymmetry hides the 5 W/mK hoop direction [ASSUMED])')
OUT['L3_thermal_extra_vertical_channels'] = th
leftover('L3', 'Wave-2 hybrid (0.3 mm diamond + flat graphite) once the graphite through-plane path is counted: peak rise above the Wave-2 5.18007 K figure', hyb_w2[0] - 5.18007, unit='K')
leftover('L3', 'Wave-2 lumped formula penalty (224.909 K) vs 2-D model penalty for 1 mm graphite through its face (method gap)', 224.909 - (gr1[0] - cu1[0]), unit='K')
leftover('L3', 'grid check: hybrid peak change when z cells are doubled', hyb_w2[0] - hyf[0], unit='K')
leftover('L3', 'random-orientation edge-on graphite vs ideal radial branching, best equal-mass peaks gap', min(eqm[k]['peak']['value'] for k in eqm if 'random' in k) - min(eqm[k]['peak']['value'] for k in eqm if 'radial' in k), unit='K')

# =====================================================================================
# L4 optical: graphene rib grids around open clear apertures vs full sheets (055 / 062)
# =====================================================================================
TL = 0.977; RELAY = 0.989035; Z0 = 376.730313668
RSN = {1: (125.0, 'PUBLISHED Bae et al. 2010'), 2: (62.5, 'ASSUMED 125/2'), 4: (30.0, 'PUBLISHED Bae et al. 2010 doped'), 8: (15.0, 'ASSUMED 30/2')}
def se_db(rs): return 20 * math.log10(1 + Z0 / (2 * rs))
opt = {}
for n, (rs, tg) in RSN.items():
    Tn = TL ** n
    opt['full_sheet_%d_layer' % n] = dict(relay_T=V(RELAY * Tn, 'MODELED'), Rs=V(rs, tg.split()[0]), shield_dB=V(se_db(rs), 'DERIVED'), zero_order_scatter=V(0.0, 'DERIVED'), barrier_coverage=V(1.0, 'DERIVED'))
    for geom in ['square', 'triangle', 'lines_one_polarization']:
        for x in [0.02, 0.05, 0.1, 0.2, 0.3]:
            if geom == 'square': F = 1 - (1 - x) ** 2; Rg = rs / x
            elif geom == 'triangle': F = 1 - (1 - x) ** 3; Rg = rs / (1.5 * x)
            else: F = x; Rg = rs / x
            Tt = 1 - F * (1 - Tn); T0 = (1 - F * (1 - math.sqrt(Tn))) ** 2
            opt['%s_%dlayer_ribs_w_over_p_%g' % (geom, n, x)] = dict(rib_fill=V(F, 'DERIVED'), relay_T=V(RELAY * Tt, 'MODELED'), relay_T_zero_order=V(RELAY * T0, 'MODELED'),
                scatter_out_of_zero_order=V(RELAY * (Tt - T0), 'MODELED'), Rs_eff=V(Rg, 'DERIVED'), shield_dB=V(se_db(Rg), 'DERIVED'), barrier_coverage=V(F, 'DERIVED'))
# equal-shielding comparisons
def match(target_rs):
    rowsm = {}
    for geom, fac, fil in [('square', 1.0, lambda x: 1 - (1 - x) ** 2), ('triangle', 1.5, lambda x: 1 - (1 - x) ** 3), ('lines_one_polarization', 1.0, lambda x: x)]:
        best = None
        for n, (rs, tg) in RSN.items():
            x = rs / (fac * target_rs)
            if x > 0.3: continue  # thin-rib regime only; the conductance formulas are small-w/p approximations [ASSUMED]
            F = fil(x); Tt = RELAY * (1 - F * (1 - TL ** n))
            if best is None or Tt > best[1]: best = (n, Tt, x, F)
        rowsm[geom] = dict(layers=best[0], relay_T=V(best[1], 'MODELED'), w_over_p=V(best[2], 'DERIVED'), rib_fill=V(best[3], 'DERIVED')) if best else None
    fulls = [(n, RELAY * TL ** n) for n, (rs, tg) in RSN.items() if rs <= target_rs]
    rowsm['full_sheet'] = dict(layers=max(fulls, key=lambda a: a[1])[0], relay_T=V(max(fulls, key=lambda a: a[1])[1], 'MODELED')) if fulls else None
    return rowsm
eqs = {'Rs_%g' % r: dict(shield_dB=V(se_db(r), 'DERIVED'), designs=match(r)) for r in [1000.0, 500.0, 250.0, 125.0, 30.0, 15.0]}
PITCH = 10e-6
OUT['L4_optical_clear_window_channels'] = dict(rows=opt, equal_sheet_resistance=eqs,
    pitch_m=V(PITCH, 'ASSUMED'), first_order_angle_deg_550nm=V(math.degrees(math.asin(550e-9 / PITCH)), 'DERIVED'),
    rf_aperture_note=dict(half_wave_rule_freq_limit_Hz=V(3e8 / (2 * PITCH), 'DERIVED'), note='mesh acts as a sheet only when pitch << wavelength/2 [DERIVED rule of thumb]'),
    figure_of_merit=dict(square_or_triangle_loss_per_conductance_vs_sheet=V(2.0, 'DERIVED', 'small w/p limit'), lines_vs_sheet=V(1.0, 'DERIVED', 'one polarization only')),
    note='graphene absorption 2.3 percent per layer [PUBLISHED Nair et al. 2008]; relay factor 0.989035 from Wave 2 [MODELED]; grids only win when the needed conductance is below what one full layer gives')
e1k = eqs['Rs_1000']['designs']
leftover('L4', 'square grid at equal sheet resistance to a full 1 layer (125 ohm/sq): transmission short of the full sheet', eqs['Rs_125']['designs']['full_sheet']['relay_T']['value'] - eqs['Rs_125']['designs']['square']['relay_T']['value'])
leftover('L4', 'no thin-rib grid (w/p up to 0.3, up to 8 layers) reaches 30 ohm/sq; lowest grid sheet resistance reached (ohm/sq)', min(v['Rs_eff']['value'] for k, v in opt.items() if 'ribs' in k and 'lines' not in k), tag='DERIVED', unit='ohm/sq')
leftover('L4', 'open apertures: gas-barrier coverage lost at the 1000 ohm/sq square grid', 1 - e1k['square']['rib_fill']['value'], tag='DERIVED')
leftover('L4', 'best 1000 ohm/sq square grid: transmission still below a bare relay', RELAY - e1k['square']['relay_T']['value'])

# =====================================================================================
# X  Christmascene (stepped hexagonal tree) sweep: molecular layer facts + macro tree-tile geometry
# =====================================================================================
# hex-grid tiles in axial coordinates
def hex_perimeter(cells):
    S = set(cells); nb = [(1, 0), (-1, 0), (0, 1), (0, -1), (1, -1), (-1, 1)]
    inner = sum(1 for (q, r) in S for dq, dr in nb if (q + dq, r + dr) in S)
    return 6 * len(S) - inner
def tree_cells(rows, trunk=1):
    cells = []
    for i in range(rows):
        for j in range(i + 1): cells.append((j - i, i))  # stepped triangle of hexes, row i has i+1 cells
    base_r = rows - 1
    for tkn in range(trunk): cells.append((-(base_r // 2) - tkn // 2 , base_r + 1 + tkn))
    return cells
flower = [(0, 0), (1, 0), (-1, 0), (0, 1), (0, -1), (1, -1), (-1, 1)]
tiles = {'hex_flower_7': flower, 'tree_3rows_trunk1': tree_cells(3, 1), 'tree_4rows_trunk1': tree_cells(4, 1), 'tree_5rows_trunk2': tree_cells(5, 2), 'triangle_4rows_no_trunk': tree_cells(4, 0)}
NT = 461
tl = {}
for k, c in tiles.items():
    n = len(set(c)); per = hex_perimeter(c)
    tl[k] = dict(hexes=V(n, 'DERIVED'), perimeter_edges=V(per, 'DERIVED'), seam_edges_per_hex=V(per / (2.0 * n), 'DERIVED', 'each seam shared by 2 tiles'),
                 single_hit_damage_share_of_461_hex_panel=V(n / float(NT), 'DERIVED', 'one broken tile, interlock holds the rest [ASSUMED]'))
# manifold: equal-path tree vs ladder header, N parallel channels
def ladder(N, rh, rb):
    # header inlet left, outlet right (Z type); nodes: inlet header i, outlet header i; solve linear network
    n = 2 * N; A = np.zeros((n, n)); b = np.zeros(n)
    def add(i, j, g):
        A[i, i] += g; A[j, j] += g; A[i, j] -= g; A[j, i] -= g
    for i in range(N - 1): add(i, i + 1, 1 / rh); add(N + i, N + i + 1, 1 / rh)
    for i in range(N): add(i, N + i, 1 / rb)
    A[0, 0] += 1e6; b[0] = 1e6 * 1.0; A[2 * N - 1, 2 * N - 1] += 1e6
    p = np.linalg.solve(A, b); q = (p[:N] - p[N:]) / rb
    return float((q.max() - q.min()) / q.mean())
man = {}
for N in [8, 16, 32]:
    for ratio in [0.01, 0.05, 0.2]:
        man['ladder_N%d_header_over_branch_%g' % (N, ratio)] = V(ladder(N, ratio, 1.0), 'MODELED')
man['equal_path_tree_any_N'] = V(0.0, 'DERIVED', 'every channel sees the same path resistance by symmetry; real tolerances not modeled')
# molecular Christmascene layer (properties for coating use are not measured anywhere public)
GRAPH_ATOMS_PER_NM2 = 38.2
mol = dict(carbon_atoms=V(39, 'PUBLISHED', 'MPI Microstructure Physics / INL / Empa / TU Dresden news, Dec 10 2026'), height_nm=V(1.0, 'PUBLISHED', 'approximately one nanometer'),
           across_hair=V(50000, 'PUBLISHED', 'about 50,000 molecules span a hair width'), class_='open-shell nanographene from triangulene work; reactive unpaired edge electrons [PUBLISHED, qualitative]',
           footprint_nm2_at_graphene_density=V(39 / GRAPH_ATOMS_PER_NM2, 'DERIVED', 'graphene areal density 38.2 atoms/nm2 [ASSUMED textbook value]'),
           molecules_per_m2_monolayer=V(1e18 * GRAPH_ATOMS_PER_NM2 / 39, 'DERIVED'),
           absorption_per_full_monolayer=V(0.023, 'ASSUMED', 'taken equal to graphene; never measured for this molecule'),
           sheet_resistance=V(None, 'ASSUMED', 'unmeasured; isolated molecules give no lateral conduction unless fused [ASSUMED]'),
           stray_light_black_use=V(1 - 0.023, 'ASSUMED', 'one monolayer passes about 0.977 of light, so it cannot act as a black baffle coating like CNT forests'))
# stepped tree baffle edge: each added step forces at least one more bounce on grazing paths [ASSUMED geometry]
baf = {}
for nm, R in [('black_paint', 0.05), ('cnt_black', 1e-4)]:
    for steps in [1, 2, 4]:
        baf['%s_%d_extra_bounces' % (nm, steps)] = V(-10 * steps * math.log10(R), 'DERIVED')
# staged pressure locks for 064 at 100 m
dP = 1025.0 * 9.80665 * 100.0
locks = {str(N): dict(gate_dP_Pa=V(dP / N, 'DERIVED'), gate_plate_thickness_rel=V(1 / math.sqrt(N), 'DERIVED', 'plate bending t ~ sqrt(dP)'), total_gate_material_rel=V(math.sqrt(N), 'DERIVED'))
         for N in [1, 2, 3, 5]}
OUT['X_christmascene_sweep'] = dict(molecule=mol, macro_tiles=tl, tree_manifold_maldistribution=man, stepped_baffle_extra_dB=baf,
    tree_branched_heat_channels='see L3 tree_taper_equal_channel_mass', twisted_tree_stacks_in_plane_gain=V(0.0, 'DERIVED', 'Wave 2: twisted stacks add exactly 0 in-plane'),
    staged_pressure_locks_064_100m=dict(total_dP_Pa=V(dP, 'DERIVED'), by_stages=locks))
leftover('X', 'Christmascene molecular coating properties (conductance, absorption, stability) unmeasured', 0, tag='ASSUMED')
leftover('X', 'tree_3rows_trunk1 tile vs hex flower: extra seam edges per hex (more seam = more leak paths for light and fields)', tl['tree_3rows_trunk1']['seam_edges_per_hex']['value'] - tl['hex_flower_7']['seam_edges_per_hex']['value'], tag='DERIVED')
leftover('X', 'staged pressure locks: total gate material rise at 3 stages', math.sqrt(3) - 1, tag='DERIVED')

# =====================================================================================
# Family-by-family + combo / hybrid sweep (public filed shared rows + unfiled 039-064)
# =====================================================================================
L1f = FULL['detection']; L2b = VB['best_within_1dB']
def r(x): return x['value']
lock_line = 'spoof lock: Wave-2 type catch %r, false reject %r' % (r(L1f['K1_wave2_consistent_spoof_main4']), r(FULL['false_reject_test']))
vib_line = 'vibration lock bleed / bypass: peak %r at band %r dB' % (r(L2b['peak']), r(L2b['band_dB'])) if L2b else 'vibration: no candidate kept the band'
th_line = 'heat channels: best equal-mass peak %r K (%s)' % (r(th['best_equal_mass']['peak']), bestm)
op_line = 'clear-window grid: at 1000 ohm/sq square grid relay T %r vs full sheet %r' % (r(e1k['square']['relay_T']), r(e1k['full_sheet']['relay_T'])) if e1k['full_sheet'] else 'clear-window grid: at 1000 ohm/sq square grid relay T %r vs best full sheet %r (1 layer, more conductance than needed)' % (r(e1k['square']['relay_T']), RELAY * TL)
FAM = {
 '039': ('duct waste-heat recovery', ['spoof_lock', 'vibration_lock', 'tree_manifold'], 'neutral: air films govern walls (Wave 2)'),
 '040': ('multi-lane flow network', ['spoof_lock', 'vibration_lock', 'tree_manifold'], 'helps: equal-path tree lanes remove ladder maldistribution'),
 '041': ('hybrid battery-supercap split', ['spoof_lock'], 'neutral: no tree geometry lever; molecular electrode unmeasured'),
 '042': ('salt-liquid drying regeneration', ['spoof_lock', 'tree_manifold'], 'helps (flow split) / neutral (walls)'),
 '043': ('triangulated net', ['spoof_lock', 'vibration_lock', 'tree_tiles'], 'mixed: tree tiles longer seams; same single-hit share at 7 hexes'),
 '044': ('tunable gel-on-Si3N4 light gate', ['spoof_lock', 'clear_window_grid'], 'neutral: grid only if a conductive skin is needed'),
 '045': ('waste-energy hubs', ['spoof_lock', 'vibration_lock', 'tree_manifold'], 'helps (flow split) / neutral (walls)'),
 '046': ('pipe pins', ['spoof_lock'], 'neutral: coating role unmeasured; galvanic risk kept'),
 '047': ('gravity movers', ['spoof_lock', 'vibration_lock', 'tree_tiles'], 'helps: lock bleed / tuned bypass on pod mounts'),
 '048': ('gel computing medium + cooled skin', ['spoof_lock', 'heat_channels', 'tree_manifold'], 'helps: vertical channels and tree taper; tree manifold for microchannels'),
 '049': ('direct-facet VCSEL light power link', ['spoof_lock', 'heat_channels'], 'helps: vertical channels under emitters'),
 '050': ('earth-sheltered Dataplex', ['spoof_lock', 'heat_channels', 'vibration_lock'], 'helps: heat channels + mount bleed'),
 '051': ('wave/energy-split barrier bank', ['spoof_lock', 'tree_tiles', 'staged_pressure_locks'], 'not modeled for wave basins; tiles mixed'),
 '053': ('chaos / alternating fins', ['spoof_lock', 'vibration_lock'], 'neutral: air film dominates fins'),
 '054': ('hearing strip', ['spoof_lock', 'vibration_lock'], 'mixed: added damping must not mask the sensed band (not modeled)'),
 '055': ('see-through relay', ['spoof_lock', 'clear_window_grid'], 'helps only below one-layer conductance; worse at equal conductance'),
 '057': ('earth detector network', ['spoof_lock', 'vibration_lock'], 'mixed: mount damping vs sensed signal (not modeled)'),
 '062': ('cone-tip liquid-lens zoom', ['spoof_lock', 'clear_window_grid', 'vibration_lock'], 'mixed: grid scatter into side orders'),
 '063': ('one-way optical prism gate', ['spoof_lock', 'stepped_baffles', 'vibration_lock'], 'helps if steps add bounces [ASSUMED geometry]; molecular coating cannot replace CNT black'),
 '064': ('mobile underwater tunnels', ['spoof_lock', 'staged_pressure_locks', 'tree_tiles'], 'helps per gate; total gate material rises'),
}
LINES = {'spoof_lock': lock_line, 'vibration_lock': vib_line, 'heat_channels': th_line, 'clear_window_grid': op_line,
         'tree_manifold': 'tree manifold: ladder N16 ratio 0.05 maldistribution %r -> equal-path tree 0 [DERIVED]' % r(man['ladder_N16_header_over_branch_0.05']),
         'tree_tiles': 'tree tiles: seam edges per hex %r (tree 3 rows + trunk) vs %r (hex flower)' % (r(tl['tree_3rows_trunk1']['seam_edges_per_hex']), r(tl['hex_flower_7']['seam_edges_per_hex'])),
         'stepped_baffles': 'stepped baffle: +%r dB per extra bounce with CNT black, +%r dB with black paint [ASSUMED bounce count]' % (r(baf['cnt_black_1_extra_bounces']), r(baf['black_paint_1_extra_bounces'])),
         'staged_pressure_locks': '3 staged locks: gate dP %r Pa (from %r), total gate material x%r' % (r(locks['3']['gate_dP_Pa']), dP, r(locks['3']['total_gate_material_rel']))}
fams = {fid: dict(title=t, levers=lv, outcome=oc, numbers=[LINES[x] for x in lv]) for fid, (t, lv, oc) in FAM.items()}
COMBOS = {
 '048+049+050 heat hybrid': (['heat_channels', 'tree_manifold'], 'tree-tapered vertical channels under diamond entry plus equal-path coolant lanes'),
 '055+062+063 optics hybrid': (['clear_window_grid', 'stepped_baffles'], 'open-aperture grids where a skin is required plus stepped dark baffles'),
 '043+047+050 mount hybrid': (['vibration_lock', 'tree_tiles'], 'lock bleed / tuned bypass mount under tree-tile shells'),
 '064+051 marine hybrid': (['staged_pressure_locks', 'tree_tiles'], 'staged pressure locks plus interlocked tile liners'),
 'all electronic families': (['spoof_lock'], 'canal-lock admission room with extra orthogonal channels in front of every controller'),
}
OUT['family_sweep'] = dict(unfiled=fams, combos={k: dict(levers=v[0], plan=v[1], numbers=[LINES[x] for x in v[0]]) for k, v in COMBOS.items()},
    filed_34_shared_rows='the 34 filed provisionals are not re-simulated one by one; the spoof lock applies wherever a filed spec has a controller and two or more sensor channels; the mount, heat-channel and tile rows apply to housings, mounts and heat paths; shared rows only')
OUT['leftovers_to_watch'] = LEFT
OUT['meta'] = dict(run='PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11', builds_on='ALL-AGAINST-ALL-PUBLIC-WAVE2-DEC11', seed=SEED, sole_inventor='the project',
                   statement='all results are paper models that need bench verification; published materials and molecules are bars only and are never claimed on their own')
def canon(o): return json.dumps(o, sort_keys=True, separators=(',', ':'), allow_nan=False)
os.makedirs(RES, exist_ok=True)
with open(os.path.join(RES, 'sim_canal_lock_leftovers.json'), 'w') as fh:
    fh.write(json.dumps(OUT, sort_keys=True, indent=1, allow_nan=False)); fh.write('\n')
print('canonical sha256', hashlib.sha256(canon(OUT).encode()).hexdigest())
