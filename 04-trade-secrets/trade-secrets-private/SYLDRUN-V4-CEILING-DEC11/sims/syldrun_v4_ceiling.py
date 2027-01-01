#!/usr/bin/env python3
# PRIVATE SYLDRUN V4 CEILING STRESS RUN DEC 11 2026 - sole inventor the project. No claim text. Not legal advice.
# Labels: [PUBLISHED] source figure as printed, [DERIVED] math on published, [MODELED] generic model output, [ASSUMED] placeholder input.
# Pointers only, never catch rates. Syldrun has never been red-teamed and no hardware bench test has been run. Defensive only.
# Builds directly on V3 (SYLDRUN-V3-ALL7-STRESS-DEC11, read-only): same 17 columns (seed 41 x15 + seed 4141 x2), same weights,
# same detect chances, same rho grid, same c grid. V4 adds L8-ROOTSEP and L10-GOLDENPULSE as copula layers (seed 4142 columns)
# and L9-LOCKTILLKNOW (K5 zero-gap hand-off + mirrored old-lock decoy) as a K5 stage model (not a copula layer, to avoid double count).
import json, math, os, csv
import numpy as np
from scipy.stats import norm
os.umask(0o077)
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'SYLDRUN_V4_CEILING.json')
V3DIR = os.path.join(HERE, '..', '..', 'SYLDRUN-V3-ALL7-STRESS-DEC11', 'sims')
V3 = json.load(open(os.path.join(V3DIR, 'SYLDRUN_V3_ALL7_STRESS.json')))
S = {}
def r6(x):
    if not isinstance(x, (int, float)) or x == 0: return x
    y = float('%.6g' % x)
    return x if (y == 1.0 and x != 1.0) else y

PHI = (1 + 5 ** 0.5) / 2
PUB = dict(V3['_published']['values'])
PUB['golden_ratio_phi_exact'] = '(1 + sqrt(5)) / 2'
PUB['fibonacci_sturmian_sequence_spectrum'] = 'pure-point (Bragg peaks at frequencies indexed by two integers), not flat; Sturmian words are balanced (bounded discrepancy) - standard results on quasicrystal / Sturmian sequences'
PUB['wheeler_ddc'] = 'D. A. Wheeler, Countering Trusting Trust through Diverse Double-Compiling, ACSAC 2005'
S['_published'] = dict(label='[PUBLISHED] carried unchanged from V3 plus the math / literature facts listed (stated as printed, no new numbers fetched)', values=PUB)

CLASSES = list(V3['V1-V2-V3-CORRELATION']['classes'].keys())
BASE = ['MARK', 'ONEWAY', 'DECOY', 'QUAR', 'KILL', 'RECORD', 'BAIT327', 'OBS302', 'SHADOW']
BW = {CLASSES[0]: [0.5, 0.5, 1, 0.5, 0, 1, 1, 0.5, 0.5], CLASSES[1]: [0.5, 0, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
      CLASSES[2]: [0.5, 0.5, 0, 0.5, 0.5, 0.5, 0, 0, 0.5], CLASSES[3]: [0.5, 1, 0.5, 0.5, 0, 0.5, 0.5, 0.5, 0.5],
      CLASSES[4]: [0.5, 0.5, 0.5, 0.5, 0, 0, 0.5, 0.5, 0.5]}
NEW = ['L1-VERIFY', 'L2-CLOUDTEMP', 'L3-CUSTODY', 'L4-LIVINGLOGS', 'L5-SPECOPS', 'CHAOS']
NW = {CLASSES[0]: [1, 0.5, 0.5, 0.5, 0.5, 0.5], CLASSES[1]: [0.5, 1, 0, 0.5, 0.5, 0.5], CLASSES[2]: [0, 0.5, 1, 0.5, 0, 0.5],
      CLASSES[3]: [0, 0.5, 0.5, 1, 0.5, 0.5], CLASSES[4]: [0.5, 0.5, 0, 0.5, 1, 0.5]}
V3L = ['L6-VAULTROOM', 'L7-TIMEBUBBLE']
V3W = {CLASSES[0]: [0.5, 0], CLASSES[1]: [0, 0.5], CLASSES[2]: [1, 1], CLASSES[3]: [0.5, 0], CLASSES[4]: [0, 0]}
V4L = ['L8-ROOTSEP', 'L10-GOLDENPULSE']
V4W = {CLASSES[0]: [0, 0.5], CLASSES[1]: [0, 0], CLASSES[2]: [1, 0.5], CLASSES[3]: [0, 0.5], CLASSES[4]: [0, 0]}
V4W_WHY = {
 CLASSES[0]: 'L8 none (separate roots do not stop stolen credentials). L10 partial: an insider placing a contact probe on a monitored path shifts the short/long arrival ratio; credential misuse without touching hardware is untouched.',
 CLASSES[1]: 'L8 none. L10 none: multi-day small allowed-looking steps are logical, not physical or timing probes.',
 CLASSES[2]: 'L8 full: an upstream implant must now land in 3 unrelated roots to survive the 3-build match. L10 partial: an implant that taps or loads a monitored path shifts the ratio; dormant implants off the monitored paths are untouched.',
 CLASSES[3]: 'L10 partial, not full: the irrational schedule only hurts an averager that syncs to a fixed clock; a self-triggering or single-shot capture syncs on each edge, and remote passive EM collection loads nothing. L8 none (runtime leakage happens on whichever root serves).',
 CLASSES[4]: 'Copula weight 0 for L8 and L10; K5 gain is modeled by the L9 lock-till-we-know stage model below.'}
ALL3 = BASE + NEW + V3L; ALL4 = ALL3 + V4L
PD = dict(low=0.3, mid=0.5, high=0.7)
RHOS = [0.02, 0.05, 0.10]
JOINED_V3 = [('L6-VAULTROOM', 'L3-CUSTODY'), ('L7-TIMEBUBBLE', 'L2-CLOUDTEMP'), ('L7-TIMEBUBBLE', 'L5-SPECOPS')]
JOINED_V4 = [('L8-ROOTSEP', 'L6-VAULTROOM', 'same incoming-inspection crew in the vault room'),
             ('L10-GOLDENPULSE', 'L4-LIVINGLOGS', 'ratio alarms reported through the living-log feed'),
             ('L10-GOLDENPULSE', 'L1-VERIFY', 'verification pulses share the verify hardware')]
S['_inputs'] = dict(label='[ASSUMED] weights and detect chances; V1-V3 weights identical to V3; V4 copula layers and weights below', v4_layers=V4L, v4_weights=V4W, v4_weight_reasons=V4W_WHY,
                    detect_chance=PD, rhos=RHOS, v4_joined_pairs_stress=JOINED_V4)

N = 200000
Z2 = np.random.default_rng(41).standard_normal((N, 15))
Z3x = np.random.default_rng(4141).standard_normal((N, 2))
Z4x = np.random.default_rng(4142).standard_normal((N, 2))
Z4 = np.hstack([Z2, Z3x, Z4x])

def copula_miss(Z, qs, idx, R):
    L = np.linalg.cholesky(R[np.ix_(idx, idx)])
    lat = Z[:, idx] @ L.T
    m = float(np.mean(np.all(lat < norm.ppf(qs), axis=1)))
    return m, math.sqrt(max(m * (1 - m), 0) / N)
def equi(rho, n):
    R = np.full((n, n), rho); np.fill_diagonal(R, 1.0); return R
def beta(rho, qs): return rho * min(qs) + (1 - rho) * float(np.prod(qs))
def qi(w, p):
    i = [k for k, x in enumerate(w) if x > 0]; return i, [1 - p * w[k] for k in i]

v3c = V3['V1-V2-V3-CORRELATION']['classes']
res = {}; repro = []
for cls in CLASSES:
    res[cls] = {}
    for case, p in PD.items():
        w3 = BW[cls] + NW[cls] + V3W[cls]; i3, q3 = qi(w3, p)
        w4 = w3 + V4W[cls]; i4, q4 = qi(w4, p)
        w8 = w3 + [V4W[cls][0], 0]; i8, q8 = qi(w8, p)
        w10 = w3 + [0, V4W[cls][1]]; i10, q10 = qi(w10, p)
        st = v3c[cls][case]
        row = dict(V1_structured=st['V1_structured'], baseline9_rho0_05=st['baseline9_rho0_05'], v4_layers_active=len(i4), v4_effective_layers=sum(w4))
        for rho in RHOS:
            k = 'rho%.2f' % rho
            R = equi(rho, len(ALL4))
            m3, _ = copula_miss(Z4, q3, i3, R)
            repro.append(dict(cls=cls, detect=case, rho=rho, recomputed=r6(m3), stored=st['V3_' + k]['copula']))
            m4, se4 = copula_miss(Z4, q4, i4, R)
            m8, _ = copula_miss(Z4, q8, i8, R)
            m10, _ = copula_miss(Z4, q10, i10, R)
            Rj = equi(rho, len(ALL4))
            for a, b in JOINED_V3:
                ia, ib = ALL4.index(a), ALL4.index(b); Rj[ia, ib] = Rj[ib, ia] = 0.30
            for a, b, _ in JOINED_V4:
                ia, ib = ALL4.index(a), ALL4.index(b); Rj[ia, ib] = Rj[ib, ia] = 0.30
            mj, _ = copula_miss(Z4, q4, i4, Rj)
            row['V2_' + k] = st['V2_' + k]
            row['V3_' + k] = st['V3_' + k]['copula']
            row['V4_copula_' + k] = dict(copula=r6(m4), copula_se=r6(se4), beta_factor=r6(beta(rho, q4)), joined_6_pairs_at_0_30=r6(mj), L8_only=r6(m8), L10_only=r6(m10))
        res[cls][case] = row
S['_V3_REPRODUCTION_CHECK'] = dict(label='V3 copula recomputed from the same seed-41 + seed-4141 draws vs stored V3 JSON (must match exactly)', all_match=all(r['recomputed'] == r['stored'] for r in repro), rows=repro)

# ---------------- B. K5 lock-till-we-know zero-gap hand-off + mirrored old-lock decoy (stage model) ----------------
SC = ('best', 'mid', 'worst')
K5P = dict(f_gap_share_of_K5_residual_via_release_gap=dict(best=0.9, mid=0.75, worst=0.5),
           p_oracle_single_verifier_compromise=dict(best=0.01, mid=0.05, worst=0.15),
           beta_oracle_common_mode=dict(best=0.02, mid=0.1, worst=0.3),
           p_attacker_distinguishes_decoy=dict(best=0.1, mid=0.25, worst=0.5),
           p_full_visibility_capture_if_lured=dict(best=0.95, mid=0.9, worst=0.8))
def oracle_eff(p, b):  # 2-of-3 triad sign-off; common-mode share b fools all three at once
    return b * p + (1 - b) * (3 * p * p - 2 * p ** 3)
k5 = {}
for sc in SC:
    fg = K5P['f_gap_share_of_K5_residual_via_release_gap'][sc]; po = K5P['p_oracle_single_verifier_compromise'][sc]
    bo = K5P['beta_oracle_common_mode'][sc]; pd_ = K5P['p_attacker_distinguishes_decoy'][sc]; pv = K5P['p_full_visibility_capture_if_lured'][sc]
    for orc in ('single_verifier', 'triad_2_of_3'):
        pe = po if orc == 'single_verifier' else oracle_eff(po, bo)
        for dec in ('no_decoy', 'mirrored_decoy'):
            pdx = 1.0 if dec == 'no_decoy' else pd_
            factor = (1 - fg) + fg * pdx * pe
            row = dict(stage_factor=r6(factor), oracle_eff=r6(pe), gap_term=r6(fg * pdx * pe), non_gap_term=r6(1 - fg),
                       lured_into_decoy_share_of_gap_attempts=r6(0 if dec == 'no_decoy' else 1 - pd_),
                       captured_with_full_visibility_share=r6(0 if dec == 'no_decoy' else (1 - pd_) * pv))
            for case in PD:
                for rho in RHOS:
                    k = 'rho%.2f' % rho
                    base = res[CLASSES[4]][case]['V4_copula_' + k]['copula']
                    row['K5_V4_%s_%s' % (case, k)] = r6(base * factor)
            k5['%s__%s__%s' % (sc, orc, dec)] = row
# decoy-distinguish sweep (mid other params, triad)
sweep = {}
fg = K5P['f_gap_share_of_K5_residual_via_release_gap']['mid']; pe_mid = oracle_eff(0.05, 0.1)
for pdx in (0.0, 0.1, 0.25, 0.5, 0.75, 1.0):
    sweep['p_distinguish_%.2f' % pdx] = r6(res[CLASSES[4]]['mid']['V4_copula_rho0.05']['copula'] * ((1 - fg) + fg * pdx * pe_mid))
# oracle sweep
osweep = {}
for po in (0.0, 0.01, 0.05, 0.15, 0.3, 0.5):
    osweep['p_oracle_%.2f' % po] = r6(res[CLASSES[4]]['mid']['V4_copula_rho0.05']['copula'] * ((1 - fg) + fg * 0.25 * oracle_eff(po, 0.1)))
S['K5-LOCKTILLKNOW'] = dict(label='[MODELED] K5 residual = V4 copula residual (equal to V3 for K5, since L8/L10 do not act on K5) x stage factor. Stage factor = (1 - f_gap) + f_gap x p_distinguish x p_oracle_eff. f_gap = share of K5 residual that goes through the old-lock release gap (the window lock-till-we-know closes). With zero-gap custody the old lock is never released until the new boundary is verified, so a gap attack succeeds only if (a) the attacker tells the real lock from the mirrored decoy and (b) forges or compromises the verification that releases the old lock. Triad 2-of-3 sign-off with common-mode share beta. Non-gap K5 paths (1 - f_gap) are untouched. Independence between copula and stage [ASSUMED]. L9 gets no K1/K2 credit (conservative). All parameters [ASSUMED].',
    params=K5P, cases=k5, decoy_distinguish_sweep_mid_rho0_05=sweep, oracle_sweep_mid_rho0_05_pdist0_25=osweep)

# K5 new operational failure modes: false-lock holds and flood DoS on the triad review queue (Erlang C)
def erlang_c_wait(lam, mu, c):
    a = lam / mu; rho_ = a / c
    if rho_ >= 1: return None, rho_
    s = sum(a ** k / math.factorial(k) for k in range(c)); top = a ** c / math.factorial(c) / (1 - rho_)
    pw = top / (s + top); return pw / (c * mu - lam), rho_
Q = dict(handoffs_per_hour=3600, p_false_lock=dict(best=0.001, mid=0.01, worst=0.05),
         auto_review_seconds=dict(best=2.0, mid=5.0, worst=30.0), auto_servers=3,
         human_escalation_share=dict(best=0.01, mid=0.05, worst=0.2), human_review_minutes=dict(best=15.0, mid=60.0, worst=240.0),
         human_reviewers=dict(best=6, mid=3, worst=2), attacker_flood_suspect_per_hour=[0, 100, 1000, 10000],
         decoy_absorbs_flood_share=dict(best=0.99, mid=0.9, worst=0.5))
qrows = {}
for sc in SC:
    for A in Q['attacker_flood_suspect_per_hour']:
        for dec in ('no_decoy_absorb', 'decoy_absorbs'):
            ab = 0.0 if dec == 'no_decoy_absorb' else Q['decoy_absorbs_flood_share'][sc]
            lam_auto = (Q['handoffs_per_hour'] * Q['p_false_lock'][sc] + A * (1 - ab)) / 3600.0
            mu_auto = 1.0 / Q['auto_review_seconds'][sc]
            wa, ua = erlang_c_wait(lam_auto, mu_auto, Q['auto_servers'])
            lam_h = lam_auto * Q['human_escalation_share'][sc]
            mu_h = 1.0 / (Q['human_review_minutes'][sc] * 60.0)
            wh, uh = erlang_c_wait(lam_h, mu_h, Q['human_reviewers'][sc])
            legit_held_per_hour = Q['handoffs_per_hour'] * Q['p_false_lock'][sc]
            qrows['%s__flood%d__%s' % (sc, A, dec)] = dict(
                auto_utilization=r6(ua), auto_mean_wait_s=(None if wa is None else r6(wa)), auto_mean_hold_s=(None if wa is None else r6(wa + Q['auto_review_seconds'][sc])),
                human_utilization=r6(uh), human_mean_wait_s=(None if wh is None else r6(wh)),
                human_mean_hold_s=(None if wh is None else r6(wh + Q['human_review_minutes'][sc] * 60.0)),
                legit_handoffs_held_per_hour=r6(legit_held_per_hour), legit_escalated_to_human_per_hour=r6(legit_held_per_hour * Q['human_escalation_share'][sc]),
                unstable_backlog=(wa is None or wh is None))
S['K5-NEW-FAILURE-MODES'] = dict(label='[MODELED] honest cost of lock-till-we-know: legitimate hand-offs that fail verification falsely are held locked (availability delay, not a breach). An attacker can flood suspect hand-offs to load the triad queue (DoS on review). Auto tier: Erlang C, 3 security-brain servers; human tier: escalated share, Erlang C. None = utilization >= 1 (unbounded backlog). Decoy absorb = share of flood attempts that the mirrored decoy swallows without needing review. All rates [ASSUMED].', params=Q, cases=qrows)

# ---------------- C. Separated unique upstream roots: 3-lockbox comparison ----------------
A = V3['VAULT-BLIND-QUARTER']['params']
up = {}
for c in (0.01, 0.05, 0.10):
    for sc in SC:
        v, s, mc, ii, fi = (A[k][sc] for k in ('v_vetting_factor', 's_single_quarter_implant_feasible', 'm_multispectrum_rf_camera_miss', 'i_incoming_inspection_miss_upstream', 'f_insider_share_of_per_build_c'))
        c3 = c * fi * v * s * mc + c * (1 - fi) * ii
        v3row = V3['VAULT-BLIND-QUARTER']['cases']['c%.2f__%s__specleak0.00' % (c, sc)]
        v3b = v3row['u0.1']['V3_three_lockbox_in_vault_room']
        row = dict(V3_per_build_c=r6(c3), V2_three_lockbox_u0_1=v3row['u0.1']['V2_three_lockbox'], V3_three_lockbox_u0_1=v3b, V3_upstream_floor_u0_1=v3row['u0.1']['V3_upstream_floor'])
        for ur in (0.0, 0.001, 0.005, 0.01, 0.02):
            v4b = ur * c * ii + (1 - ur) * c3 ** 3
            fl = ur * c * ii
            row['u_res%.3f' % ur] = dict(V4_three_lockbox=r6(v4b), reduction_V3_over_V4=r6(v3b / v4b), V4_common_mode_floor=r6(fl),
                                       floor_share_of_V4=r6(fl / v4b), reduction_V2_over_V4=r6(v3row['u0.1']['V2_three_lockbox'] / v4b))
        # path neither V3 nor V4 base table counts: hardware-only implant in ONE root, invisible to the bit-for-bit compare of build outputs
        cup = c * (1 - fi) * ii
        for hh in (0.2, 0.4, 0.6):
            row['hw_only_single_root_h%.1f' % hh] = dict(single_serve_one_of_three=r6(3 * cup * hh * (1.0 / 3)), runtime_2_of_3_vote=r6(3 * (cup * hh) ** 2 - 2 * (cup * hh) ** 3))
        up['c%.2f__%s' % (c, sc)] = row
S['UPSTREAM-ROOTSEP'] = dict(label='[MODELED] 3-lockbox build compromise. V3 = u x c x i + (1-u) x c3^3 with shared upstream root u 0.1 (V3 stored). V4 = separated, unique roots per lockbox / quarter (independent foundries, component vendors, architectures, toolchains): the shared-root term drops to an honest residual u_res for real-world common-mode sub-tier coupling that no vendor split removes (same wafer / substrate / chemical suppliers, same EDA tool families, same standards, same lithography-tool makers). c3 is V3 per-build compromise (spec leak 0). Extra rows: hardware-only implant in a single root that does not change the compared build output (share h [ASSUMED]); with one lockbox serving alone it reaches 1/3 of units, with a runtime 2-of-3 vote it needs two roots. Bit-for-bit match across different architectures / compilers needs reproducible builds or diverse double-compiling (Wheeler 2005) on the compared artifact.', cases=up)

# ---------------- D. Golden-ratio split-path pulse timing: physics of the anti-averaging and tamper parts ----------------
def sturmian_intervals(n, x0=0.0):
    a = 1.0 / PHI ** 2
    k = np.arange(n)
    sym = np.floor((k + 1) * a + x0) - np.floor(k * a + x0)   # 1 -> short, 0 -> long; short freq 1/phi^2
    Ssh = PHI ** 2 / (PHI ** 2 + 1); Llo = PHI * Ssh             # mean period 1
    return np.where(sym == 1, Ssh, Llo), Ssh, Llo
NPUL = 2584
iv, Ssh, Llo = sturmian_intervals(NPUL)
t_fib = np.concatenate([[0.0], np.cumsum(iv)[:-1]])
t_per = np.arange(NPUL, dtype=float)
rr = np.random.default_rng(4143)
iv_r = np.where(rr.random(NPUL) < 1 / PHI ** 2, Ssh, Llo)
t_rnd = np.concatenate([[0.0], np.cumsum(iv_r)[:-1]])
def peak_line(t, fmin=0.05, fmax=3.0):
    fr = np.arange(fmin, fmax, 1.0 / (8 * len(t)))
    best = 0.0; bf = None
    for j in range(0, len(fr), 2000):
        f = fr[j:j + 2000]
        X = np.abs(np.exp(-2j * np.pi * np.outer(f, t)).sum(axis=1)) ** 2 / len(t) ** 2
        m = int(np.argmax(X))
        if X[m] > best: best, bf = float(X[m]), float(f[m])
    return best, bf
spec = {}
for name, t in (('periodic', t_per), ('golden_sturmian', t_fib), ('random_iid_same_L_S_mix', t_rnd)):
    pk, pf = peak_line(t)
    dev = t - np.arange(len(t)) * 1.0
    spec[name] = dict(strongest_line_fraction_of_coherent=r6(pk), at_freq_per_mean_period=r6(pf), max_abs_phase_dev_mean_periods=r6(float(np.max(np.abs(dev - dev.mean())))),
                      rms_phase_dev_mean_periods=r6(float(np.std(dev))))
# clock-referenced averager: Gaussian leak feature width w (in mean periods); alignment loss exp(-d^2/(4 w^2))
avg = {}
for name, t in (('golden_sturmian', t_fib), ('random_iid_same_L_S_mix', t_rnd)):
    dev = t - np.arange(len(t)); dev = dev - dev.mean()
    for wv in (0.01, 0.05, 0.2):
        Aamp = float(np.mean(np.exp(-dev ** 2 / (4 * wv ** 2))))
        avg['%s__w%.2f' % (name, wv)] = dict(coherent_amplitude=r6(Aamp), traces_needed_multiplier=r6(1 / Aamp ** 2) if Aamp > 0 else None)
avg['edge_self_triggered_or_schedule_known'] = dict(coherent_amplitude=1.0, traces_needed_multiplier=1.0, note='attacker who syncs on each visible pulse edge, or reconstructs the deterministic schedule (phi and start offset), loses nothing')
S['GOLDEN-ANTI-AVERAGING'] = dict(label='[MODELED] 2584-pulse trains, mean period 1. Golden schedule = Sturmian (Fibonacci) long/short intervals with L/S = phi. Strongest spectral line as a fraction of a fully coherent line (periodic = 1 at every clock harmonic). Phase deviation from the mean clock. Clock-referenced averager alignment loss for a Gaussian leak feature of width w.', spectrum=spec, averaging=avg,
    short_interval=r6(Ssh), long_interval=r6(Llo), seed_random_compare=4143)

# tamper: probe loading shifts one branch delay; ratio compare cancels uniform drift
TP = dict(Z0_ohm=50.0, probe_pF={'passive_scope_10pF': 10.0, 'active_probe_1pF': 1.0, 'micro_probe_0.1pF': 0.1, 'near_field_EM_0.01pF': 0.01, 'remote_passive_EM_or_photon_emission': 0.0},
          timing_rms_ps=dict(best=1.0, mid=5.0, worst=20.0), threshold_sigma=6.0, averages=[1, 100, 10000],
          tau_short_ns=1.0, gradient_tempco_ppm_per_K=50.0, gradient_K=[0.1, 1.0])
tam = {}
for pn, cp in TP['probe_pF'].items():
    dps = TP['Z0_ohm'] * cp * 1e-12 / 2 * 1e12
    for sc in SC:
        for Nav in TP['averages']:
            sig = TP['timing_rms_ps'][sc] * math.sqrt(2) / math.sqrt(Nav)   # difference of two branch measurements
            z = dps / sig
            tam['%s__%s__N%d' % (pn, sc, Nav)] = dict(added_delay_ps=r6(dps), z=r6(z), detect_prob=r6(float(norm.cdf(z - TP['threshold_sigma']))))
fa = float(norm.sf(TP['threshold_sigma']))
grad = {('dT%.1fK' % g): r6(TP['tau_short_ns'] * 1000 * PHI * TP['gradient_tempco_ppm_per_K'] * 1e-6 * g) for g in TP['gradient_K']}
S['GOLDEN-TAMPER'] = dict(label='[MODELED] lumped capacitive probe on a matched line adds about Z0 x C / 2 delay [DERIVED first-order]. Ratio compare of short vs long branch: a uniform temperature change scales both branches and cancels to first order; a gradient across only the long branch does not. Detection at a 6-sigma threshold on the branch difference.', params=TP,
    false_alarm_per_measurement_6sigma=r6(fa), gradient_shift_on_long_branch_ps=grad, cases=tam)

# ---------------- E. C2-key sleepers after V4 ----------------
c2 = {}
for ur in (0.0, 0.005, 0.01, 0.02):
    for dm in (0.05, 0.1, 0.3):
        c2['u_res%.3f__lockstep_miss%.2f' % (ur, dm)] = dict(
            before_deployment_caught=0.0,
            single_serve_unit_compromised_on_wake=r6(ur + (1 - ur) * (1.0 / 3)),
            lockstep_2_of_3_output_compromised_on_wake=r6(ur),
            lockstep_divergence_seen_at_wake=r6((1 - ur) * (1 - dm)),
            lockstep_divergence_missed=r6((1 - ur) * dm))
S['C2-KEY-SLEEPERS-V4'] = dict(label='[MODELED] external key / C2-activated sleeper planted upstream in ONE root (V4 separated roots). Before deployment the wake key never appears, so no stage reaches it (0). If one lockbox serves alone, 1/3 of units carry it. If the 3 diverse lockboxes run in runtime lockstep with 2-of-3 vote [ASSUMED design option, not yet project\'s stated design], a single-root sleeper is outvoted at wake and its divergence is seen unless the compare misses it (lockstep_miss). A sleeper in a common-mode sub-tier (u_res) wakes in all 3 at once and the vote cannot see it. Shares of planted C2 sleepers [ASSUMED].', cases=c2,
    V3_share_evading_at_50y_mid_mix=V3['TB-VS-V2-BURNIN']['evasion_by_class_50y_mid']['loguniform_1d_to_50y [ASSUMED]']['mid']['c2key'])

S['_rules'] = dict(claim_text=False, catch_rates_claimed=False, red_teamed=False, hardware_bench_tested=False, personal_info=False)
json.dump(S, open(OUT, 'w'), indent=1)

with open(os.path.join(HERE, 'V1_V2_V3_V4_RESIDUAL_MISS.csv'), 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['class', 'detect', 'baseline9_rho0.05', 'V1_structured'] + sum([['V2_rho%.2f' % r, 'V3_rho%.2f' % r, 'V4_copula_rho%.2f' % r, 'V4_with_K5_stage_mid_triad_decoy_rho%.2f' % r, 'V4_joined_rho%.2f' % r] for r in RHOS], []))
    for cls in CLASSES:
        for case in PD:
            row = res[cls][case]; out = [cls, case, row['baseline9_rho0_05'], row['V1_structured']]
            for r in RHOS:
                k = 'rho%.2f' % r
                v4 = row['V4_copula_' + k]['copula']
                v4s = k5['mid__triad_2_of_3__mirrored_decoy']['K5_V4_%s_%s' % (case, k)] if cls == CLASSES[4] else v4
                out += [row['V2_' + k], row['V3_' + k], v4, v4s, row['V4_copula_' + k]['joined_6_pairs_at_0_30']]
            w.writerow(out)
with open(os.path.join(HERE, 'UPSTREAM_3LOCKBOX_V3_V4.csv'), 'w', newline='') as f:
    w = csv.writer(f); urs = ['u_res%.3f' % u for u in (0.0, 0.001, 0.005, 0.01, 0.02)]
    w.writerow(['c_case', 'V2_u0.1', 'V3_u0.1', 'V3_floor'] + sum([[u + '_V4', u + '_V3_over_V4', u + '_floor_share'] for u in urs], []))
    for key, row in up.items():
        w.writerow([key, row['V2_three_lockbox_u0_1'], row['V3_three_lockbox_u0_1'], row['V3_upstream_floor_u0_1']] + sum([[row[u]['V4_three_lockbox'], row[u]['reduction_V3_over_V4'], row[u]['floor_share_of_V4']] for u in urs], []))
with open(os.path.join(HERE, 'K5_HANDOFF_STAGE.csv'), 'w', newline='') as f:
    w = csv.writer(f); cols = ['stage_factor', 'oracle_eff', 'gap_term', 'non_gap_term'] + ['K5_V4_mid_rho%.2f' % r for r in RHOS]
    w.writerow(['case'] + cols)
    for key, row in k5.items(): w.writerow([key] + [row[c] for c in cols])
print('written', OUT, os.path.getsize(OUT), 'V3 reproduction all_match =', S['_V3_REPRODUCTION_CHECK']['all_match'])
