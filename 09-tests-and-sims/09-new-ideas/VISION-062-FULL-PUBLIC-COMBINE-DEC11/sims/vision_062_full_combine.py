#!/usr/bin/env python3
# VISION-062-FULL-PUBLIC-COMBINE-DEC11: simulation-only full public combine and deterministic chaos-search sweep
# for Vision (062 / #385). . Public material only. No claim work, no packet edits.
# Nothing built, filed, sent or posted. Every result is a paper model and needs a prototype.
# Builds on ../../VISION-062-HARD-RUN-DEC11 (same geometry helpers, same direction seeds, same stress-test scene and
# noise seeds, so the prior winners reproduce inside this run before anything new is added).
# Public portfolio pieces folded in: 057 split-path arrival-time lanes, 040 multi-lane flow and micro-lane cooling,
# 041 hybrid battery-supercapacitor store, 039 waste-heat recovery, 063 dark box / prism / reverse prism,
# eye-anatomy blink and tear cleaners.
# Labels: PUBLISHED (as printed by a named source), DERIVED (arithmetic on published or textbook relations),
# MODELED (output of this script), ASSUMED (input chosen for a sweep).
# Rerun: python3 sims/vision_062_full_combine.py   (numpy). Fixed seeds and fixed chaos maps; output is deterministic.
import json, math, os, itertools, hashlib, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(H, '..', 'results'); os.makedirs(R, exist_ok=True)
PRIOR_JSON = os.path.join(H, '..', '..', 'VISION-062-HARD-RUN-DEC11', 'results', 'vision_062_hard_run.json')
QUICK = os.environ.get('V062_QUICK') == '1'
def g(x): return None if x is None else float(f"{x:.6g}")
OUT = {'labels': 'PUBLISHED / DERIVED / MODELED / ASSUMED as tagged in each key', 'quick_mode': QUICK}
prior = json.load(open(PRIOR_JSON))
_pg = prior['M1_shell_geometry_sweep_MODELED']['per_geometry']['G3c brilliant full-cut 57 + cone apex (58) x 4 time slices']
_pb = prior['M6_vision_brain_false_memory_MODELED']['results_at_tau_2']['dual_pooled']
_pi = prior['M3_inner_eye_MODELED']['per_count']
PRIOR = dict(faces=_pg['faces'], always_on_mW=_pg['always_on_periph_power_mW'], mean_views=_pg['mean_views_per_direction'],
             depth_1m=_pg['depth_sigma_m_at_1m_median'], depth_5m=_pg['depth_sigma_m_at_5m_median'],
             fm=_pb['false_memory_hit_rate'], missed=_pb['missed_event_rate'], creep_miss=_pb['missed_by_kind']['adversarial_moving'],
             recalls=_pb['library_recall_tile_frames'], pushes=_pb['library_pushes'], savings=_pb['net_savings_x_vs_no_memory'],
             onset=_pb['onset_false_memory_rate'], inner3_seen=_pi['N 3']['screen_seen_share'], inner3_fail=_pi['N 3']['seen_share_after_worst_single_eye_failure'])
OUT['prior_figures_read_from_VISION_062_HARD_RUN_MODELED'] = PRIOR

# ====================== shared geometry helpers (same as prior run) ======================
def unit(v): v = np.asarray(v, float); return v / np.linalg.norm(v, axis=-1, keepdims=True)
PHI = (1 + 5 ** 0.5) / 2
GA = math.pi * (3 - 5 ** 0.5)          # golden angle, DERIVED
FIB = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
def ring_about(axis, n, tilt_deg, az0_deg=0.0):
    a = unit(axis)
    tmp = np.array([1.0, 0, 0]) if abs(a[0]) < 0.9 else np.array([0, 1.0, 0])
    e1 = unit(np.cross(a, tmp)); e2 = np.cross(a, e1)
    t = math.radians(tilt_deg); out = []
    for k in range(n):
        az = math.radians(az0_deg + k * 360.0 / n)
        out.append(math.cos(t) * a + math.sin(t) * (math.cos(az) * e1 + math.sin(az) * e2))
    return np.array(out)
def ring(n, tilt_deg, az0_deg, down=False):
    t = math.radians(tilt_deg); out = []
    for k in range(n):
        az = math.radians(az0_deg + k * 360.0 / n)
        z = -math.cos(t) if down else math.cos(t)
        out.append((math.sin(t) * math.cos(az), math.sin(t) * math.sin(az), z))
    return np.array(out)
BR = dict(crown=34.5, pavilion=40.75, star=21.7, upper_girdle=41.6, lower_girdle=42.0)   # same as prior run
EZ = np.array([0, 0, 1.0])
def brill_parts(axis):
    # crown side toward +axis (table, star, crown, upper girdle), pavilion side toward -axis (pavilion, lower girdle, culet cone)
    a = unit(axis)
    crown = np.vstack([ring_about(a, 8, BR['star'], 22.5), ring_about(a, 8, BR['crown'], 0), ring_about(a, 16, BR['upper_girdle'], 11.25)])
    pav = np.vstack([ring_about(-a, 8, BR['pavilion'], 0), ring_about(-a, 16, BR['lower_girdle'], 11.25)])
    return a, crown, pav
rngG = np.random.default_rng(385062)
DIRS = unit(rngG.normal(size=(20000, 3)))
DIRS_V = unit(rngG.normal(size=(120000, 3)))
DIRS_S = DIRS[:2000]                     # search subset
SHELL_R = 0.05; OVERLAP = 1.3; H_CAP = 60.0; SUBPX = 0.1; TELE_H = 2.5; PX_W = 1280   # same ASSUMED values as prior
SLEW = 10.0          # ASSUMED +/-10 deg tilt of a cone tip (prior M4 tilt range)
P_FACE = 60.0        # mid of PUBLISHED IMX636 50-70 mW typical (as prior)
LEAK = 0.5           # ASSUMED mW per power-gated sleeping face
DUTY_Q, DUTY_B, ZONE = 0.05, 0.4, 0.25   # ASSUMED, same tiered wake-up inputs as the ceiling pass
def cell_half_angles(Nrm):
    U, inv = np.unique(np.round(Nrm, 6), axis=0, return_inverse=True)
    d = DIRS_V @ U.T; nearest = d.argmax(1); ang = np.degrees(np.arccos(np.clip(d.max(1), -1, 1)))
    out = np.zeros(len(U)); np.maximum.at(out, nearest, ang)
    return out[np.asarray(inv).reshape(-1)]
def build(wide_n, wide_P, tele_n, tele_P, size=None, overlap=OVERLAP):
    h = np.minimum(overlap * cell_half_angles(wide_n), H_CAP)
    if size is not None: h = np.minimum(h * np.asarray(size), H_CAP)
    tele_n = np.asarray(tele_n, float).reshape(-1, 3); tele_P = np.asarray(tele_P, float).reshape(-1, 3)
    return dict(n=np.vstack([wide_n, tele_n]), P=np.vstack([wide_P, tele_P]), h=np.concatenate([h, np.full(len(tele_n), TELE_H)]),
                tele=np.concatenate([np.zeros(len(wide_n), bool), np.ones(len(tele_n), bool)]))
def sentinels(vis, tele):
    W = vis[:, ~tele]; unc = np.ones(len(vis), bool); chosen = []
    while unc.any():
        gain = W[unc].sum(0); j = int(gain.argmax())
        if gain[j] == 0: break
        chosen.append(j); unc &= ~W[:, j]
    return np.nonzero(~tele)[0][chosen]
def managed_mW(N, S, duty):
    return S * P_FACE + (N - S) * LEAK + duty * ZONE * (N - S) * P_FACE
def score(G, dirs, want_vis=False):
    n, P, h, tele = G['n'], G['P'], G['h'], G['tele']
    vis = (dirs @ n.T) >= np.cos(np.radians(h))[None, :]
    nv = vis.sum(1)
    res_rad = 2 * np.radians(np.minimum(h, 89.0)) / PX_W; sig = SUBPX * res_rad
    ia, ib = np.triu_indices(len(n), 1)
    D = P[ia] - P[ib]; D2 = (D ** 2).sum(1); sp = np.maximum(sig[ia], sig[ib])
    best = np.full(len(dirs), np.inf); CH = max(40, int(3e6 / len(ia)))
    for s in range(0, len(dirs), CH):
        u = dirs[s:s + CH]; V = vis[s:s + CH]
        both = V[:, ia] & V[:, ib]
        Bp = np.sqrt(np.maximum(D2[None, :] - (u @ D.T) ** 2, 1e-30))
        best[s:s + CH] = np.where(both, sp[None, :] / Bp, np.inf).min(1)
    fin = np.isfinite(best); comb = best[fin] / np.sqrt(np.maximum(nv[fin] - 1, 1))
    if tele.any():
        ct = np.degrees(np.arccos(np.clip((dirs @ n[tele].T).max(1), -1, 1)))
        cone_fixed = float((ct <= TELE_H).mean()); cone_slew = float((ct <= TELE_H + SLEW).mean())
    else: cone_fixed = cone_slew = 0.0
    sent = sentinels(vis, tele); N = len(n); S = len(sent)
    out = dict(faces=N, wide_faces=int((~tele).sum()), cone_tips=int(tele.sum()), sphere_seen_share=float((nv >= 1).mean()),
               stereo_share_2plus_views=float((nv >= 2).mean()), mean_views_per_direction=float(nv.mean()),
               depth_sigma_m_at_1m_median=float(np.median(comb)) if fin.any() else None,
               depth_sigma_m_at_5m_median=float(np.median(25 * comb)) if fin.any() else None,
               multiscale_dynamic_range_x=float(res_rad.max() / res_rad.min()),
               cone_direction_share_fixed=cone_fixed, cone_direction_share_with_slew=cone_slew,
               raw_always_on_mW=N * P_FACE, sentinel_faces=S, sentinel_widest_half_angle_deg=float(h[sent].max()) if S else None,
               managed_quiet_mW=managed_mW(N, S, DUTY_Q), managed_busy_mW=managed_mW(N, S, DUTY_B))
    if want_vis: return out, vis, sent
    return out
def rnd(d): return {k: (g(v) if isinstance(v, float) else v) for k, v in d.items()}

# ---------- fixed variants ----------
def single(capped=True, tip=True, center=np.zeros(3)):
    a, crown, pav = brill_parts(EZ)
    wide = np.vstack(([a[None, :]] if capped else []) + [crown, pav])
    tele = ([-a] if tip else []) + ([a] if not capped else [])
    return build(wide, center + SHELL_R * wide, np.array(tele), center + SHELL_R * np.array(tele).reshape(-1, 3))
def double(kind, spaced):
    SP = 0.05 if spaced else 0.0      # ASSUMED offset of each diamond's centre along z when spaced
    up = np.array([0, 0, SP]); dn = -up
    band = ring_about(EZ, 16, 90.0, 11.25)     # ASSUMED 16-face girdle band at the joint
    wide = [band]; wP = [SHELL_R * band]; tele = []; tP = []
    for half, ctr, axis in (('top', up, EZ), ('bottom', dn, -EZ)):
        mode = kind[0] if half == 'top' else kind[1]
        a, crown, pav = brill_parts(axis)
        if mode == 'out':        # cone points outward (uncapped end): pavilion + culet tip face the wall, crown hidden in joint
            _, crown2, pav2 = brill_parts(-axis)
            faces = pav2; wide.append(faces); wP.append(ctr + SHELL_R * faces); tele.append(axis); tP.append(ctr + SHELL_R * axis)
        else:                    # capped end: table + crown face the wall, cone points inward to the inner eyes (internal relay)
            faces = np.vstack([a[None, :], crown]); wide.append(faces); wP.append(ctr + SHELL_R * faces)
    return build(np.vstack(wide), np.vstack(wP), np.array(tele).reshape(-1, 3), np.array(tP).reshape(-1, 3))
def fib_sphere(M, rot):
    i = np.arange(M) + 0.5; z = 1 - 2 * i / M; r = np.sqrt(1 - z * z); th = i * GA + rot
    return np.stack([r * np.cos(th), r * np.sin(th), z], 1)
SIZE_MODES = {'uniform': [1.0], 'golden 2-tier (phi^0.5, phi^-0.5)': [PHI ** 0.5, PHI ** -0.5],
              'Fibonacci 3-tier (13/8, 8/8, 5/8)^0.5': [(13 / 8) ** 0.5, 1.0, (5 / 8) ** 0.5]}
def ring_geom(M, nr, t_out, t_in, out_rule, size_mode, overlap, jitter_deg, rot, jit=None, unit_r=0.01):
    D = fib_sphere(M, rot)
    if jitter_deg > 0 and jit is not None:
        for i in range(M):
            a = D[i]; tmp = np.array([1.0, 0, 0]) if abs(a[0]) < 0.9 else np.array([0, 1.0, 0])
            e1 = unit(np.cross(a, tmp)); e2 = np.cross(a, e1)
            ang = math.radians(jitter_deg) * jit[2 * i]; phs = 2 * math.pi * jit[2 * i + 1]
            D[i] = unit(math.cos(ang) * a + math.sin(ang) * (math.cos(phs) * e1 + math.sin(phs) * e2))
    if out_rule == 'alternate': outs = [i % 2 == 0 for i in range(M)]
    elif out_rule == 'all out': outs = [True] * M
    elif out_rule == 'all in': outs = [False] * M
    else: outs = [((i * PHI) % 1.0) < out_rule for i in range(M)]
    sizes = SIZE_MODES[size_mode]
    wn, wP, ws, tn, tP = [], [], [], [], []
    for i, d in enumerate(D):
        s = sizes[i % len(sizes)]; az0 = math.degrees(i * GA)
        if outs[i]:
            f = ring_about(d, nr, t_out, az0); tn.append(d); tP.append(SHELL_R * d + unit_r * d)
        else:
            f = np.vstack([d[None, :], ring_about(d, nr, t_in, az0)])
        wn.append(f); wP.append(SHELL_R * d + unit_r * f); ws += [s] * len(f)
    return build(np.vstack(wn), np.vstack(wP), np.array(tn).reshape(-1, 3), np.array(tP).reshape(-1, 3), size=ws, overlap=overlap), int(sum(outs))

# ====================== M1 diamond stacking / capping / golden-ratio / chaos ======================
fixed = {}
s0 = score(single(True, True), DIRS); fixed['S1 single capped + tip (prior G3b/G3c winner)'] = rnd(s0)
REPRO_M1 = bool(abs(s0['raw_always_on_mW'] - PRIOR['always_on_mW']) < 1e-6 and abs(g(s0['depth_sigma_m_at_1m_median']) - PRIOR['depth_1m']) < 1e-12
                and abs(g(s0['depth_sigma_m_at_5m_median']) - PRIOR['depth_5m']) < 1e-12 and abs(g(s0['mean_views_per_direction']) - PRIOR['mean_views']) < 1e-12)
fixed['S2 single uncapped (sharp crown apex + culet tip)'] = rnd(score(single(False, True), DIRS))
fixed['S3 single capped, no tip'] = rnd(score(single(True, False), DIRS))
for kind, lab in [(('out', 'out'), 'D1 up-down double, both cones out (uncapped ends)'),
                  (('in', 'in'), 'D2 up-down double, tables out, cones in to inner eyes (capped ends)'),
                  (('out', 'in'), 'D3 up-down double hybrid, top cone out, bottom capped')]:
    for spaced, tag in [(False, 'centred'), (True, 'spaced')]:
        fixed[f'{lab} / {tag}'] = rnd(score(double(kind, spaced), DIRS))
for M, lab in [(13, 'R1 radial alternating cone-in / cone-out, 13 units (Fibonacci), uniform'),
               (12, 'R2 radial alternating, 12 units (non-Fibonacci control), uniform')]:
    G, n_out = ring_geom(M, 8, BR['pavilion'], BR['crown'], 'alternate', 'uniform', OVERLAP, 0.0, 0.0)
    fixed[lab] = dict(rnd(score(G, DIRS)), n_out_cones=n_out)

def logistic_stream(x0, n, r=3.99):
    x = x0; out = []
    for _ in range(n): x = r * x * (1 - x); out.append(x)
    return out
def cheby_stream(x0, n):
    x = 2 * x0 - 1; out = []
    for _ in range(n):
        x = math.cos(2 * math.acos(max(-1.0, min(1.0, x)))); out.append(math.acos(max(-1.0, min(1.0, x))) / math.pi)
    return out
def tent_stream(x0, n, mu=1.999):
    x = x0; out = []
    for _ in range(n): x = mu * (x if x < 0.5 else 1 - x); out.append(x)
    return out
def golden_stream(x0, n):
    return [((x0 + (i + 1) * (PHI - 1)) % 1.0) for i in range(n)]      # golden-ratio (Kronecker) low-discrepancy control
MAPS = {'logistic r=3.99': logistic_stream, 'Chebyshev T2': cheby_stream, 'tent mu=1.999': tent_stream, 'golden-ratio sequence': golden_stream}
SEEDS = [0.3141592653, 0.2718281828, 0.5772156649] if not QUICK else [0.3141592653]
Ms = [8, 13, 21] if not QUICK else [13]
nr_opts = [5, 8] if not QUICK else [8]
out_rules = ['alternate', 'all out', 'all in', 0.6180339887, 0.3819660113] if not QUICK else ['alternate', 0.6180339887]
size_modes = list(SIZE_MODES)
overlaps = [1.1, 1.3, 1.5] if not QUICK else [1.3]
def fitness(s):
    if s['sphere_seen_share'] < 0.999: return -1.0
    d1 = max(s['depth_sigma_m_at_1m_median'], 1e-12); d5 = max(s['depth_sigma_m_at_5m_median'], 1e-12)
    return (0.18 * s['sphere_seen_share'] + 0.14 * s['stereo_share_2plus_views']
            + 0.10 * math.log10(s['multiscale_dynamic_range_x']) + 0.12 * min(s['mean_views_per_direction'], 12.0) / 12.0
            + 0.12 * (-math.log10(d1)) / 4.0 + 0.12 * (-math.log10(d5)) / 3.0
            + 0.12 * s['cone_direction_share_with_slew'] + 0.10 * (1.0 - min(s['managed_quiet_mW'], 4000.0) / 4000.0))
search = []
def run_cand(kind, p):
    G, n_out = ring_geom(p['M'], p['nr'], p['t_out'], p['t_in'], p['out_rule'], p['size_mode'], p['overlap'], p['jitter_deg'], p['rot'], jit=p.get('jit'))
    s = score(G, DIRS_S)
    search.append(dict(kind=kind, params=p, n_out_cones=n_out, fitness=fitness(s), s=s))
for M in Ms:
    for nr in nr_opts:
        for orule in out_rules:
            for sm in size_modes:
                for ov in overlaps:
                    run_cand('grid', dict(M=M, nr=nr, t_out=BR['pavilion'], t_in=BR['crown'], out_rule=orule, size_mode=sm, overlap=ov, jitter_deg=0.0, rot=0.0))
grid_best = max(search, key=lambda r: r['fitness'])
gb = grid_best['params']
N_CHAOS = 12 if not QUICK else 3
for mname, mfn in MAPS.items():
    for seed in SEEDS:
        st_ = mfn(seed, 200 + N_CHAOS * (8 + 2 * gb['M']))[200:]     # 200 burn-in iterations
        for c in range(N_CHAOS):
            v = st_[c * (8 + 2 * gb['M']):(c + 1) * (8 + 2 * gb['M'])]
            p = dict(M=gb['M'], nr=gb['nr'], t_out=30.0 + 18.0 * v[0], t_in=25.0 + 18.0 * v[1], out_rule=0.2 + 0.6 * v[2],
                     size_mode=size_modes[min(int(v[3] * len(size_modes)), len(size_modes) - 1)], overlap=1.05 + 0.6 * v[4],
                     jitter_deg=12.0 * v[5], rot=2 * math.pi * v[6], jit=v[8:8 + 2 * gb['M']])
            run_cand(f'chaos {mname}', p)
search.sort(key=lambda r: -r['fitness'])
by_kind = {}
for r in search:
    by_kind.setdefault(r['kind'], r)
full_scored = []
for kind, r in by_kind.items():
    p = r['params']
    G, n_out = ring_geom(p['M'], p['nr'], p['t_out'], p['t_in'], p['out_rule'], p['size_mode'], p['overlap'], p['jitter_deg'], p['rot'], jit=p.get('jit'))
    s = score(G, DIRS)
    pp = {k: (g(v) if isinstance(v, float) else v) for k, v in p.items() if k != 'jit'}
    full_scored.append(dict(sampler=kind, params=pp, n_out_cones=n_out, fitness_search=g(r['fitness']), fitness_full=g(fitness(s)), **rnd(s)))
full_scored.sort(key=lambda r: -r['fitness_full'])
sampler_summary = {}
for kind in by_kind:
    fs = [r['fitness'] for r in search if r['kind'] == kind]
    sampler_summary[kind] = dict(evaluations=len(fs), best_fitness=g(max(fs)), median_fitness=g(float(np.median(fs))))
fib_vs_non = {}
for M in Ms:
    fs = [r['fitness'] for r in search if r['kind'] == 'grid' and r['params']['M'] == M]
    fib_vs_non[f'M {M}'] = g(max(fs))
cand = [(fitness(s), name, s) for name, s in fixed.items()]
for r in full_scored: cand.append((r['fitness_full'], 'R* radial ring, ' + r['sampler'], r))
cand.sort(key=lambda t: -t[0])
m1_name, m1_win = cand[0][1], cand[0][2]
fixed_ranked = [dict(name=n_, fitness=g(f_)) for f_, n_, _ in cand]
OUT['M1_diamond_stack_cap_chaos_MODELED'] = dict(
    assumptions_ASSUMED=dict(shell_radius_m=SHELL_R, telephoto_half_angle_deg=TELE_H, slew_extra_deg=SLEW, face_power_mW=P_FACE,
        sleep_leak_mW=LEAK, tiered_duty_quiet=DUTY_Q, tiered_duty_busy=DUTY_B, wake_zone_share=ZONE, spaced_offset_m=0.05,
        girdle_band_faces=16, ring_unit_radius_m=0.01, search_directions=len(DIRS_S), full_directions=len(DIRS),
        phi=PHI, golden_angle_rad_DERIVED=GA, fibonacci=FIB, chaos_maps=list(MAPS), chaos_seeds=SEEDS, chaos_burn_in=200,
        fitness_weights=dict(sphere=0.18, stereo=0.14, log_multiscale=0.10, views_over_12=0.12, depth_1m_log=0.12, depth_5m_log=0.12,
                             cone_share_with_slew=0.12, managed_quiet_power=0.10),
        sentinel_rule='greedy set cover of all test directions by wide faces; sentinels always on, others gated'),
    prior_reproduction_matches=REPRO_M1, fixed_variants=fixed, search_evaluations=len(search), grid_best_params={k: v for k, v in gb.items()},
    sampler_summary=sampler_summary, grid_best_fitness_by_unit_count=fib_vs_non, ring_best_per_sampler_full=full_scored,
    ranking=fixed_ranked, winner_name=m1_name, winner=m1_win)
print('M1 done:', m1_name, 'evals', len(search), flush=True)

# ====================== M2 inner eyes, monochrome, penetrating band, prism routing, screens ======================
SCREEN_R = SHELL_R * 0.9; EYE_RAD = 0.004; STALK_RAD = 0.0015   # same ASSUMED values as prior
cube_n = np.array([[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1.0]])
def inner_layout(name):
    if name == 'N1 centred': return np.zeros((1, 3)), np.array([[0, 0, -1.0]]), [[0]]
    if name.startswith('N3'):
        RI = 0.012 if 'centred' in name else 0.02
        Q = ring(3, 90, 0); return Q * RI, unit(Q), [[0, 1, 2]]
    if name.startswith('N6 octahedral'):
        RI = 0.012 if 'centred' in name else 0.02
        Q = np.array([[1, 0, 0], [0, 1, 0], [0, 0, 1], [-1, 0, 0], [0, -1, 0], [0, 0, -1.0]])   # triad A normal (+), triad B flipped (-)
        return Q * RI, unit(Q), [[0, 1, 2], [3, 4, 5]]
    if name.startswith('N6 stacked'):
        top = ring(3, 90, 0) * 0.012 + np.array([0, 0, 0.008]); bot = ring(3, 90, 0) * 0.012 - np.array([0, 0, 0.008])
        Q = np.vstack([top, bot]); return Q, unit(np.vstack([ring(3, 90, 0), ring(3, 90, 0)])), [[0, 1, 2], [3, 4, 5]]
SP_ = unit(np.random.default_rng(7).normal(size=(20000, 3))) * SCREEN_R    # same screen sample as prior
def seg_hits(a, Pts, c, rad):
    d = Pts - a; L2 = (d * d).sum(1); t = np.clip(((c - a) @ d.T) / L2, 0, 1)
    closest = a + t[:, None] * d
    return ((closest - c) ** 2).sum(1) < rad * rad
inner = {}
for name in ['N1 centred', 'N3 centred (prior winner)', 'N3 spaced', 'N6 octahedral centred (3 normal + 3 flipped)',
             'N6 octahedral spaced (3 normal + 3 flipped)', 'N6 stacked triads (no rotation)']:
    Q, S, triads = inner_layout(name); N = len(Q)
    occ = []
    for j in range(N):
        occ.append((Q[j], EYE_RAD, j))
        L = np.linalg.norm(Q[j]) if N > 1 else 0.0
        for t in np.linspace(EYE_RAD + STALK_RAD, SCREEN_R - L, 12): occ.append((Q[j] + S[j] * t, STALK_RAD, -1 - j))
    seen = np.zeros((N, len(SP_)), bool)
    for j in range(N):
        blocked = np.zeros(len(SP_), bool)
        for c, rad, owner in occ:
            if owner == j: continue
            blocked |= seg_hits(Q[j], SP_, c, rad)
        seen[j] = ~blocked
    cnt = seen.sum(0)
    single_fail = min(((cnt - seen[j]) >= 1).mean() for j in range(N)) if N > 1 else 0.0
    triad_fail = min(((cnt - seen[tr].sum(0)) >= 1).mean() for tr in triads) if len(triads) > 1 else 0.0
    per_triad_seen = [float((seen[tr].sum(0) >= 1).mean()) for tr in triads]
    sig_th = SUBPX * math.pi / 3840
    if N > 1:
        best = np.full(len(SP_), np.inf); u = unit(SP_)
        for a_, b_ in itertools.combinations(range(N), 2):
            both = seen[a_] & seen[b_]; D = Q[a_] - Q[b_]
            Bp = np.sqrt(np.maximum((D @ D) - (u @ D) ** 2, 1e-30))
            best = np.where(both, np.minimum(best, sig_th / Bp), best)
        fin = np.isfinite(best); layer_sig = float(np.median(SCREEN_R ** 2 * best[fin])) if fin.any() else None
    else: layer_sig = None
    inner[name] = dict(eyes=N, triads=len(triads), screen_seen_share=g((cnt >= 1).mean()), redundant_2plus_share=g((cnt >= 2).mean()),
        seen_after_worst_single_eye_failure=g(single_fail), seen_after_worst_whole_triad_failure=g(triad_fail),
        each_triad_alone_seen_share=[g(x) for x in per_triad_seen], layer_depth_sigma_m=g(layer_sig) if layer_sig else None,
        latency_ms_virtual=g(0.3 * (N - 1)), latency_ms_physical_screens=g(1000 / 240 * 2 + 0.3 * (N - 1)), power_mW_always_on=g(500.0 * N),
        flipped_sight_cost_ms=0.0)
REPRO_M2 = bool(abs(inner['N3 centred (prior winner)']['screen_seen_share'] - PRIOR['inner3_seen']) < 1e-12)
def inner_fit(r):
    return (0.25 * r['screen_seen_share'] + 0.15 * r['redundant_2plus_share'] + 0.2 * r['seen_after_worst_single_eye_failure']
            + 0.15 * r['seen_after_worst_whole_triad_failure'] + 0.15 * (min(r['triads'], 2) / 2.0) + 0.10 * (1 - r['power_mW_always_on'] / 3000.0))
inner_rank = sorted(((g(inner_fit(r)), k) for k, r in inner.items()), reverse=True)

# ---- monochrome luminance eyes on the M1 winner (outer) and inner eyes ----
def winner_geom():
    if m1_name.startswith('S1'): return single(True, True)
    if m1_name.startswith('S2'): return single(False, True)
    if m1_name.startswith('S3'): return single(True, False)
    if m1_name.startswith('D'):
        kind = ('out', 'out') if m1_name.startswith('D1') else (('in', 'in') if m1_name.startswith('D2') else ('out', 'in'))
        return double(kind, 'spaced' in m1_name)
    if m1_name.startswith('R1'): return ring_geom(13, 8, BR['pavilion'], BR['crown'], 'alternate', 'uniform', OVERLAP, 0.0, 0.0)[0]
    if m1_name.startswith('R2'): return ring_geom(12, 8, BR['pavilion'], BR['crown'], 'alternate', 'uniform', OVERLAP, 0.0, 0.0)[0]
    kind = m1_name.split(', ', 1)[1]; r = by_kind[kind]; p = r['params']
    return ring_geom(p['M'], p['nr'], p['t_out'], p['t_in'], p['out_rule'], p['size_mode'], p['overlap'], p['jitter_deg'], p['rot'], jit=p.get('jit'))[0]
GW = winner_geom()
sw, visW, sentW = score(GW, DIRS, want_vis=True)
NW = len(GW['n']); teleW = GW['tele']
T_MONO = 3.0          # ASSUMED: no colour filter passes about 3x the light of a Bayer pixel (each Bayer pixel keeps about one third of the visible band)
EDGE_MONO = 1.25      # ASSUMED: demosaic costs about 0.8 of luminance edge resolution, so mono edges are 1/0.8 sharper
def mono_eval(mask):
    t = np.where(mask, T_MONO, 1.0)
    lum = (visW * t[None, :]).sum(1); lum0 = visW.sum(1)
    col = (visW & ~mask[None, :]).sum(1)
    seen = visW.sum(1) >= 1
    gain = np.sqrt(lum[seen] / lum0[seen])
    return dict(mono_faces=int(mask.sum()), colour_seen_share=g((col >= 1).mean()), mono_seen_share=g(((visW & mask[None, :]).sum(1) >= 1).mean()),
                luma_shot_snr_gain_median_x=g(float(np.median(gain))), luma_shot_snr_gain_min_x=g(float(gain.min())),
                edge_sharpness_gain_where_mono_x=g(EDGE_MONO if mask.any() else 1.0))
masks = {'none (all colour)': np.zeros(NW, bool), 'every 3rd wide face mono': np.array([(i % 3 == 2) and not teleW[i] for i in range(NW)]),
         'sentinel tier mono (night watch)': np.isin(np.arange(NW), sentW), 'cone tips mono': teleW.copy(),
         'sentinels + cone tips mono': np.isin(np.arange(NW), sentW) | teleW}
mono_outer = {k: mono_eval(m) for k, m in masks.items()}
mono_inner = {'N3: 1 of 3 mono': dict(luma_snr_gain_x_DERIVED=g(math.sqrt((T_MONO + 2) / 3)), colour_eyes=2),
              'N6: 1 mono per triad (2 of 6)': dict(luma_snr_gain_x_DERIVED=g(math.sqrt((2 * T_MONO + 4) / 6)), colour_eyes=4),
              'N6: whole flipped triad mono (3 of 6)': dict(luma_snr_gain_x_DERIVED=g(math.sqrt((3 * T_MONO + 3) / 6)), colour_eyes=3)}
mono_single_face = dict(photon_gain_x_ASSUMED=T_MONO, shot_snr_gain_x_DERIVED=g(math.sqrt(T_MONO)))

# ---- optional penetrating band channel (add-on, not passive) ----
lam62 = 299792458.0 / 62e9
pen = {'mmWave 62 GHz radar channel (practical everyday option)': dict(
          band_GHz_PUBLISHED='60 to 64 (TI IWR6843)', bandwidth_GHz_PUBLISHED=4.0, range_resolution_m_DERIVED=g(299792458.0 / (2 * 4e9)),
          wavelength_m_DERIVED=g(lam62), lateral_resolution_m_at_1m_with_40mm_cone_horn_DERIVED=g(1.22 * lam62 / 0.04),
          sees_through='clothing, plastic, drywall, smoke, dust and fog [ASSUMED general radar behaviour]; not through metal or much water',
          role='surface plus shallow subsurface depth layer fused into the pin-depth matrix'),
       'X-ray channel (medical / industrial bay only)': dict(
          needs='an active ionizing source, shielding and licensed operation; nothing is seen in ordinary room light',
          dose_reference_PUBLISHED='chest X-ray about 0.1 mSv effective dose, about 10 days of natural background (RadiologyInfo.org)',
          role='internal structure layer for inspection or medical scans, kept as an optional bay, not a consumer eye'),
       'MRI channel (medical bay only)': dict(
          needs='a strong static magnet, gradient and RF coils; not a camera-type sensor and not portable inside a 0.05 m shell',
          role='soft-tissue internal layer imported as a separate data feed and co-registered with the outer depth map; no number modeled')}

# ---- prism routing: Bayer vs normal 3-way prism vs reverse prism (combiner) vs hybrid ----
T_PRISM = 0.9         # ASSUMED prism transmission (same as ceiling pass)
T_COMB = 0.9          # ASSUMED loss per reverse-prism combining stage
RES_MAX_MRAD = 5.0    # ASSUMED coarsest sentinel resolution still useful for wake-up
S_W = len(sentW); h_sent = float(GW['h'][sentW].max())
def sent_res_mrad(k): return 2 * math.radians(min(h_sent, 89.0)) / (PX_W / math.sqrt(k)) * 1e3
kmax = max([k for k in [1, 2, 3, 4, 6, 8, 9, 12, 16] if sent_res_mrad(k) <= RES_MAX_MRAD] or [1])
def route_power(k_funnel, prism_on_tele, duty):
    sensors_sent = math.ceil(S_W / k_funnel)
    n_rest = NW - S_W; n_tele = int(teleW.sum())
    woken = duty * ZONE * n_rest
    tele_share = n_tele / max(n_rest, 1)
    extra = woken * tele_share * (2 * P_FACE if prism_on_tele else 0.0)     # 3-sensor prism adds 2 sensors on woken tips
    return sensors_sent * P_FACE + n_rest * LEAK + woken * P_FACE + extra
routing = {}
for lab, k, pt in [('Bayer only, no funnel', 1, False), ('normal 3-way prism on every face', 1, 'all'),
                   ('reverse prism funnel on sentinel tier', kmax, False), ('hybrid: reverse-prism sentinels + normal prism on cone tips', kmax, True)]:
    if pt == 'all':
        q = 3 * managed_mW(NW, S_W, DUTY_Q) - 2 * NW * LEAK; b_ = 3 * managed_mW(NW, S_W, DUTY_B) - 2 * NW * LEAK
        photons = g(3 * T_PRISM); stages = 0
    else:
        q = route_power(k, pt, DUTY_Q); b_ = route_power(k, pt, DUTY_B)
        photons = g(3 * T_PRISM) if pt else 1.0; stages = int(math.ceil(math.log2(k))) if k > 1 else 0
    routing[lab] = dict(funnel_faces_per_sensor=k, sentinel_sensors=int(math.ceil(S_W / k)), sentinel_light_share=g(T_COMB ** stages),
                        sentinel_res_mrad_per_px=g(sent_res_mrad(k)), tip_photons_per_colour_channel_vs_bayer_x=photons,
                        quiet_mW=g(q), busy_mW=g(b_))
illum = dict(flood_full_sphere_mW_ASSUMED=400.0, steered_to_wake_zone_mW_MODELED=g(400.0 * ZONE / (T_COMB ** 2)),
             saving_x_MODELED=g(1 / (ZONE / T_COMB ** 2)), note='dark-mode IR illumination only; reverse prism steers one emitter into the woken zone through 2 stages')

# ---- screen thickness sweep around the inner eyes ----
PITCH_UM = 50.0; N_IDX = 1.5; VIEW_DEG = 30.0; SURF = 0.01; ALPHA_PER_MM = 0.1; GAP_MM = 5.0; LAYERS = 3   # ASSUMED
lay_sig_mm = (inner['N3 centred (prior winner)']['layer_depth_sigma_m'] or 1e-4) * 1e3
def screen_stack(ts):
    Ts = [(1 - SURF) ** 2 * math.exp(-ALPHA_PER_MM * t) for t in ts]
    front = float(np.prod(Ts[:-1]))
    ang = math.asin(math.sin(math.radians(VIEW_DEG)) / N_IDX)
    xt = [t * math.tan(ang) * 1e3 / PITCH_UM for t in ts[:-1]]
    gap = [GAP_MM + t for t in ts[:-1]]
    return dict(layer_thickness_mm=ts, light_reaching_back_layer=g(front), worst_front_layer_crosstalk_px=g(max(xt) if xt else 0.0),
                slice_separation_margin_x=g(min(gap) / lay_sig_mm), total_stack_mm=g(sum(ts) + GAP_MM * (len(ts) - 1)),
                latency_ms=g(1000 / 240 * 2), note='latency set by refresh and capture, not thickness')
screens = {'thin 0.1 mm x3': screen_stack([0.1] * LAYERS), 'standard 0.5 mm x3': screen_stack([0.5] * LAYERS),
           'thick 1.5 mm x3': screen_stack([1.5] * LAYERS), 'mixed thin front 0.1 + 0.1, thick back 1.5': screen_stack([0.1, 0.1, 1.5]),
           'mixed thin 0.1 x5 (more layers)': screen_stack([0.1] * 5)}
screens['virtual screens (software inner eye)'] = dict(layer_thickness_mm=[0.0], light_reaching_back_layer=1.0, worst_front_layer_crosstalk_px=0.0,
                                                    slice_separation_margin_x=None, total_stack_mm=0.0, latency_ms=g(0.3 * 2), note='no physical screen; prior run 0.6 ms for 3 eyes')
OUT['M2_inner_eyes_optics_screens_MODELED'] = dict(
    assumptions_ASSUMED=dict(screen_radius_m=g(SCREEN_R), eye_body_radius_m=EYE_RAD, stalk_radius_m=STALK_RAD, inner_ring_centred_m=0.012,
        inner_ring_spaced_m=0.02, inner_eye_power_mW=500, mono_light_gain_x=T_MONO, mono_edge_gain_x=EDGE_MONO, prism_transmission=T_PRISM,
        reverse_prism_stage_transmission=T_COMB, sentinel_res_limit_mrad=RES_MAX_MRAD, screen_pitch_um=PITCH_UM, screen_index=N_IDX,
        view_angle_deg=VIEW_DEG, surface_loss=SURF, bulk_loss_per_mm=ALPHA_PER_MM, layer_gap_mm=GAP_MM),
    prior_reproduction_matches=REPRO_M2, inner_eyes=inner, inner_ranking=inner_rank,
    winner_geometry_used=m1_name, winner_faces=NW, winner_sentinels=S_W,
    monochrome_outer=mono_outer, monochrome_inner_DERIVED=mono_inner, monochrome_single_face=mono_single_face,
    penetrating_band_addons=pen, prism_routing=routing, reverse_prism_max_funnel=kmax, illumination_steering=illum, screen_thickness=screens)
print('M2 done', inner_rank[0], 'kmax', kmax, flush=True)

# ====================== M3 split-path (057) + multi-lane (040) + fixed scene log, 100,000-frame stress test ======================
T, K = 100000, 32
rs = np.random.default_rng(6203)
bgA = rs.normal(0, 3, K); bgB = rs.normal(0, 3, K)
state = np.zeros(T, np.int8); light = np.zeros(T); wt = rs.uniform(0.7, 1.3, K)
t = 0; s_ = 0; switches = []
while t < T:
    L = int(rs.geometric(1 / 3000)); state[t:t + L] = s_; t += L; s_ ^= 1
    if t < T: switches.append(t)
lev = 0.0; t = int(rs.geometric(1 / 4000)); light_ev = []
while t < T:
    new = lev + rs.choice([-1, 1]) * rs.uniform(2, 5)
    ramp = 1 if rs.random() < 0.5 else 20
    light[t:t + ramp] = np.linspace(lev, new, ramp + 1)[1:]; light[t + ramp:] = new
    light_ev.append(t); lev = new; t += max(ramp, int(rs.geometric(1 / 4000)))
obj = np.zeros((T, K), np.float32); events = []
def add_event(kind, t0):
    dur = int(rs.integers(5, 61)) if kind != 'occlusion' else int(rs.integers(3, 31))
    nt = int(rs.integers(1, 5)) if kind != 'occlusion' else int(rs.integers(4, 13))
    k0 = int(rs.integers(0, K)); tiles = [(k0 + i) % K for i in range(nt)]
    t1 = min(T, t0 + dur)
    sgn = rs.choice([-1, 1])
    if kind == 'strong': prof = np.full(t1 - t0, rs.uniform(3, 8))
    elif kind == 'subtle': prof = np.full(t1 - t0, rs.uniform(1.0, 2.5))
    elif kind == 'occlusion': prof = np.full(t1 - t0, rs.uniform(2, 6))
    else:
        rate = rs.uniform(0.02, 0.08); top = rs.uniform(1.5, 4); prof = np.minimum(top, rate * np.arange(1, t1 - t0 + 1))
    if kind == 'adversarial_moving':
        step = int(rs.integers(3, 8))
        for i, tt in enumerate(range(t0, t1)):
            sh = i // step
            for k in tiles: obj[tt, (k + sh) % K] += sgn * prof[i]
    else:
        for k in tiles: obj[t0:t1, k] += sgn * prof
    events.append((kind, t0, t1, tiles))
for t0 in np.nonzero(rs.random(T) < 0.01)[0]:
    u = rs.random(); add_event('strong' if u < 0.4 else ('subtle' if u < 0.7 else 'adversarial_moving'), int(t0))
for t0 in np.nonzero(rs.random(T) < 0.003)[0]: add_event('occlusion', int(t0))
truth = obj != 0
semb = np.where(state[:, None] == 0, bgA[None, :], bgB[None, :])
SEM = (semb + obj).astype(np.float32)        # meaning of the tile (no light, no noise)
DELTA = 0.5                                  # ASSUMED smallest change that matters, in noise sigma
base = semb + light[:, None] * wt[None, :]
X = (base + obj).astype(np.float32)

if QUICK:
    T = 20000; truth = truth[:T]; SEM = SEM[:T]; X = X[:T]; state = state[:T]
    events = [e for e in events if e[1] < T]; switches = [s for s in switches if s < T]; light_ev = [s for s in light_ev if s < T]
RHO = 0.3; NOISE = 1.0; C_OBS = 0.005          # same as prior
C_LANE = 0.001                                 # ASSUMED cost per tile per extra lane (arithmetic only, no observer call)
K3 = math.sqrt(RHO + (1 - RHO) / 3)
RG6, RT6 = 0.1, 0.2                            # ASSUMED six-eye noise: global share 0.1, own-triad share 0.2 (within-triad correlation stays 0.3)
def k6(six): return math.sqrt(RG6 + RT6 / 2 + (1 - RG6 - RT6) / 6) if six else math.sqrt(RHO + (1 - RHO) / 6)
CUSUM_K, CUSUM_H = 0.5, 5.0                    # ASSUMED standard CUSUM drift and alarm level (in noise sigma)
STRONG = 2.0                                   # ASSUMED: a fast-lane trip above 2 x threshold resets the long baseline
LREF_N = 20                                    # ASSUMED long-baseline window (frames) before it turns into a slow EMA
LREF_A = 0.05
NB_F = 0.75                                    # ASSUMED neighbour-lane threshold factor
RECALL_MIN = 0.3                               # ASSUMED share of tiles that must match a stored background before recall is trusted
LIB_MAX = 4; PUSH_GAP = 30; QUIET_TRIP = 0.15  # ASSUMED scene-log settings
CFG = {}
for tu in [1.5, 2.0]: CFG[f'P prior 3+3 dual_pooled tau {tu}'] = dict(tau=tu, creep=False, nb=False, logfix=False, six=False)
CFG['A1 + slow-creep lanes only tau 2.0'] = dict(tau=2.0, creep=True, nb=False, logfix=False, six=False)
CFG['A2 + neighbour lane only tau 2.0'] = dict(tau=2.0, creep=False, nb=True, logfix=False, six=False)
CFG['A3 + scene-log fix only tau 2.0'] = dict(tau=2.0, creep=False, nb=False, logfix=True, six=False)
for tu in [1.5, 2.0, 2.5, 3.0]: CFG[f'F3 full lanes + log fix, 3 inner eyes tau {tu}'] = dict(tau=tu, creep=True, nb=True, logfix=True, six=False)
for tu in [2.0, 2.5, 3.0, 3.5]: CFG[f'F6 full lanes + log fix, 6 inner eyes (3 normal + 3 flipped) tau {tu}'] = dict(tau=tu, creep=True, nb=True, logfix=True, six=True)
if QUICK: CFG = {k: v for k, v in CFG.items() if k.endswith('tau 2.0')}
st = {}
for name, cf in CFG.items():
    st[name] = dict(b=np.repeat(X[0][None, :], 6, 0).astype(np.float64), lib=[], rec=np.zeros((T, K), bool), stale=np.zeros((T, K), bool),
                    recm=np.zeros((T, K), bool), recok=np.zeros((T, K), bool), sem=SEM[0].astype(np.float64).copy(), stable=np.zeros(K), recalls=0, recall_ok=0, lib_pushes=0,
                    Lref=X[0].astype(np.float64).copy(), Lcnt=np.ones(K), Sp=np.zeros(K), Sm=np.zeros(K), Wp=np.zeros(K), Wm=np.zeros(K),
                    prev_change=np.zeros(K, bool), settled=None, last_push=-10 ** 9, lane_creep=0, lane_win=0, lane_nb=0)
nr = np.random.default_rng(99); nr2 = np.random.default_rng(6206)
CH = 2000; ALPHA = np.array([0.05] * 3 + [0.0] * 3)[:, None]
for c0 in range(0, T, CH):
    shared = nr.normal(size=(CH, K)); indiv = nr.normal(size=(CH, 6, K))
    sA = nr2.normal(size=(CH, K)); sB = nr2.normal(size=(CH, K))
    for i in range(CH):
        tt = c0 + i
        if tt >= T: break
        x3 = X[tt][None, :] + NOISE * (math.sqrt(RHO) * shared[i][None, :] + math.sqrt(1 - RHO) * indiv[i])
        trs = np.vstack([np.repeat(sA[i][None, :], 3, 0), np.repeat(sB[i][None, :], 3, 0)])
        x6 = X[tt][None, :] + NOISE * (math.sqrt(RG6) * shared[i][None, :] + math.sqrt(RT6) * trs + math.sqrt(1 - RG6 - RT6) * indiv[i])
        for name, cf in CFG.items():
            S = st[name]; x = x6 if cf['six'] else x3; b = S['b']
            S['stale'][tt] = np.abs(SEM[tt] - S['sem']) > DELTA
            res = x - b; res = res - np.median(res, axis=1, keepdims=True)
            thr = cf['tau'] * K3
            mA = np.abs(res[:3].mean(0)); mB = np.abs(res[3:].mean(0))
            cached = (mA < thr) & (mB < thr)
            fast_trip = ~cached
            lane = np.zeros(K, bool); strong = (np.maximum(mA, mB) > STRONG * thr)
            K6 = k6(cf['six'])
            if cf['nb']:
                nb = (np.roll(S['prev_change'], 1) | np.roll(S['prev_change'], -1)) & cached
                m6 = np.abs(res.mean(0))
                t_nb = nb & (m6 >= NB_F * cf['tau'] * K6)
                S['lane_nb'] += int(t_nb.sum()); lane |= t_nb
            if cf['creep']:
                y = x.mean(0)
                d = y - S['Lref']; d = d - np.median(d)
                z = d / (K6 * np.sqrt(1.0 + 1.0 / S['Lcnt']))
                S['Sp'] = np.maximum(0.0, S['Sp'] + z - CUSUM_K); S['Sm'] = np.maximum(0.0, S['Sm'] - z - CUSUM_K)
                zw = (np.roll(z, 1) + z + np.roll(z, -1)) / math.sqrt(3.0)
                S['Wp'] = np.maximum(0.0, S['Wp'] + zw - CUSUM_K); S['Wm'] = np.maximum(0.0, S['Wm'] - zw - CUSUM_K)
                a1 = ((S['Sp'] > CUSUM_H) | (S['Sm'] > CUSUM_H)) & cached
                wa = (S['Wp'] > CUSUM_H) | (S['Wm'] > CUSUM_H)
                a2 = (wa | np.roll(wa, 1) | np.roll(wa, -1)) & cached & ~a1
                S['lane_creep'] += int(a1.sum()); S['lane_win'] += int(a2.sum()); lane |= a1 | a2
            via = np.full(K, -1)
            scene_change = (~cached).mean() >= 0.5
            if scene_change and S['lib']:
                for j, (P, Psem) in enumerate(S['lib']):
                    rp = x - P; rp = rp - np.median(rp, axis=1, keepdims=True)
                    cj = (np.abs(rp[:3].mean(0)) < 0.75 * thr) & (np.abs(rp[3:].mean(0)) < 0.75 * thr) & ~cached & (via < 0)
                    if cf['logfix'] and cj.mean() < RECALL_MIN: continue
                    via = np.where(cj, j, via)
            rec = (fast_trip & (via < 0)) | (lane & (via < 0))
            S['rec'][tt] = rec; S['recm'][tt] = via >= 0
            if not cf['logfix']:
                # prior rule kept verbatim (push needs median stable run above 20 frames)
                cached2 = cached | (via >= 0)
                if scene_change and np.median(S['stable']) > 20:
                    S['lib'] = ([(b.copy(), S['sem'].copy())] + S['lib'])[:2]; S['lib_pushes'] += 1
                for j, (P, Psem) in enumerate(S['lib']):
                    m = via == j
                    if m.any(): S['recok'][tt][m] = np.abs(Psem[m] - SEM[tt][m]) <= DELTA; S['sem'][m] = Psem[m]; S['recalls'] += int(m.sum()); S['recall_ok'] += int((np.abs(Psem[m] - SEM[tt][m]) <= DELTA).sum())
            else:
                for j, (P, Psem) in enumerate(S['lib']):
                    m = via == j
                    if m.any():
                        S['recok'][tt][m] = np.abs(Psem[m] - SEM[tt][m]) <= DELTA; S['sem'][m] = Psem[m]; S['recalls'] += int(m.sum()); S['recall_ok'] += int((np.abs(Psem[m] - SEM[tt][m]) <= DELTA).sum())
                if scene_change and S['settled'] is not None and tt - S['last_push'] > PUSH_GAP:
                    Pn, Psn = S['settled']; keep = []
                    for (P, Psem) in S['lib']:
                        dd = Pn - P; dd = dd - np.median(dd, axis=1, keepdims=True)
                        if np.median(np.abs(dd.mean(0))) >= 1.0: keep.append((P, Psem))
                    S['lib'] = ([(Pn, Psn)] + keep)[:LIB_MAX]; S['lib_pushes'] += 1; S['last_push'] = tt
            rk = rec | (via >= 0)
            b[:] = np.where(rk[None, :], x, b + ALPHA * (x - b))
            S['sem'] = np.where(rec, SEM[tt], S['sem'])
            S['stable'] = np.where(rec, 0, S['stable'] + 1)
            if cf['creep']:
                reset = (fast_trip & strong) | lane | (via >= 0)
                y = x.mean(0)
                S['Lref'] = np.where(reset, y, np.where(S['Lcnt'] < LREF_N, S['Lref'] + (y - S['Lref']) / (S['Lcnt'] + 1), S['Lref'] + LREF_A * (y - S['Lref'])))
                S['Lcnt'] = np.where(reset, 1.0, np.minimum(S['Lcnt'] + 1, LREF_N))
                for key in ('Sp', 'Sm', 'Wp', 'Wm'): S[key] = np.where(reset | rec, 0.0, S[key])
            S['prev_change'] = ((fast_trip & strong) | lane) & ~np.full(K, scene_change)
            if cf['logfix'] and (~cached).mean() < QUIET_TRIP:
                S['settled'] = (b.copy(), S['sem'].copy())
def brain_metrics(name):
    S = st[name]; cf = CFG[name]; rec0 = S['rec']; stale = S['stale']; recm = S['recm']; rec = rec0 | S['recok']   # a correct recall counts as served, a wrong recall stays false memory
    fm = (~rec & stale).sum() / max(1, stale.sum())
    kinds = ['strong', 'subtle', 'adversarial_moving', 'occlusion']
    missed = {k: [0, 0] for k in kinds}; lat = []; miss_diag = []
    for kd, t0, t1, tiles in events:
        cols = np.arange(K) if kd == 'adversarial_moving' else np.array(tiles)
        win = stale[t0:t1][:, cols] & truth[t0:t1][:, cols]
        if not win.any(): continue
        missed[kd][1] += 1
        caught = (rec[t0:t1][:, cols]) & win
        hit = np.nonzero(caught.any(1))[0]
        if len(hit) == 0:
            missed[kd][0] += 1
            if kd == 'adversarial_moving':
                lv = np.abs(obj[t0:t1]).max(1); sf = win.any(1)
                miss_diag.append(dict(level_sigma_when_stale_max=g(float(lv[sf].max())), stale_frames=int(sf.sum()), duration=int(t1 - t0)))
        else: lat.append(int(hit[0] - np.nonzero(win.any(1))[0][0]))
    total_m = sum(v[0] for v in missed.values()); total_e = sum(v[1] for v in missed.values())
    lanes = (1 if cf['nb'] else 0) + (2 if cf['creep'] else 0)
    share = rec0.mean() + 6 * C_OBS + lanes * C_LANE
    prev_ok = np.vstack([np.ones((1, K), bool), (~stale[:-1]) | rec[:-1]])
    onset = stale & prev_ok; onsets = int(onset.sum()); caught_onset = int((onset & rec).sum())
    returns = switches[1:]
    hit_ret = []
    for e in returns:
        w = slice(e, min(T, e + 5)); bg = ~truth[w]
        got = (recm[w] & bg).any(0); base_ = bg.any(0)
        hit_ret.append(got[base_].mean() if base_.any() else 0.0)
    return dict(false_memory_hit_rate=g(fm), missed_event_rate=g(total_m / max(1, total_e)),
        missed_by_kind={k: g(v[0] / max(1, v[1])) for k, v in missed.items()}, events_scored=int(total_e),
        slow_creep_miss_rate=g(missed['adversarial_moving'][0] / max(1, missed['adversarial_moving'][1])),
        slow_creep_events=int(missed['adversarial_moving'][1]),
        detection_delay_frames_median=g(float(np.median(lat))) if lat else None, detection_delay_frames_p95=g(float(np.percentile(lat, 95))) if lat else None,
        onset_false_memory_rate=g(1 - caught_onset / max(1, onsets)), recompute_share=g(rec0.mean()), false_memory_tile_frames=int((~rec & stale).sum()), stale_tile_frames=int(stale.sum()), net_token_share=g(share),
        net_savings_x_vs_no_memory=g(1 / share), library_pushes=int(S['lib_pushes']), library_recall_tile_frames=int(S['recalls']),
        recall_precision=g(S['recall_ok'] / S['recalls']) if S['recalls'] else None,
        returning_background_tile_hit_rate=g(float(np.mean(hit_ret))) if hit_ret else None, returning_switches=len(returns),
        missed_slow_creep_detail=miss_diag, lane_trips=dict(creep_tile=S['lane_creep'], creep_window=S['lane_win'], neighbour=S['lane_nb']))
brain_all = {k: brain_metrics(k) for k in CFG}
def at_savings(prefix, target, key):
    pts = sorted((brain_all[k]['net_savings_x_vs_no_memory'], brain_all[k][key]) for k in brain_all if k.startswith(prefix))
    xs_ = [math.log(p[0]) for p in pts]; ys_ = [p[1] for p in pts]
    lt = math.log(target)
    if len(pts) < 2 or lt < xs_[0] or lt > xs_[-1]: return None
    return g(float(np.interp(lt, xs_, ys_)))
prior_key = 'P prior 3+3 dual_pooled tau 2.0'
p2 = brain_all.get(prior_key)
REPRO_M3 = bool(p2 is not None and not QUICK and p2['false_memory_hit_rate'] == PRIOR['fm'] and p2['missed_event_rate'] == PRIOR['missed']
                and p2['slow_creep_miss_rate'] == PRIOR['creep_miss'])
matched = {}
for tg in ([PRIOR['savings'], 3.0, 2.0] if not QUICK else []):
    matched[f'savings {g(tg)}x'] = {fam: {key: at_savings(fam, tg, key) for key in ('false_memory_hit_rate', 'missed_event_rate', 'slow_creep_miss_rate', 'onset_false_memory_rate')}
                                    for fam in ('P prior', 'F3 ', 'F6 ')}
OUT['M3_split_path_multilane_scene_log_stress_MODELED'] = dict(
    assumptions_ASSUMED=dict(frames=T, tiles=K, scene_and_noise_seeds='same as prior (6203, 99); six-eye triad noise from seed 6206',
        lane_cost_per_tile=C_LANE, observer_cost_per_tile=C_OBS, six_eye_noise=dict(global_share=RG6, own_triad_share=RT6),
        cusum_k=CUSUM_K, cusum_h=CUSUM_H, strong_trip_factor=STRONG, long_baseline_frames=LREF_N, long_baseline_ema=LREF_A,
        neighbour_threshold_factor=NB_F, recall_min_tile_share=RECALL_MIN, library_size=LIB_MAX, push_gap_frames=PUSH_GAP, quiet_frame_trip_share=QUIET_TRIP,
        lanes=dict(fast='057 split path, fast branch: per-frame 3+3 pooled check (prior)', creep_tile='057 slow branch: long-baseline CUSUM per tile',
                   creep_window='040 multi-lane: 3-tile window CUSUM that follows slow movers across tile edges',
                   neighbour='040 multi-lane: lowered threshold on tiles next to a real change last frame'),
        scene_log_fix='snapshot the last quiet frame; push it on every scene change (dedupe, keep 4); recall only when 30 percent of tiles match'),
    prior_reproduction_matches=REPRO_M3, results=brain_all, matched_savings=matched)
print('M3 done', flush=True)

# ====================== M4 3+3 Power Brain + public heat / energy reuse loop ======================
P_BASE = PRIOR['always_on_mW']
inner_win = inner_rank[0][1]; N_IN = inner[inner_win]['eyes']
k_hyb = kmax
P_FW1, P_MW1 = 0.10, 0.02          # ASSUMED single-observer false-wake and missed-wake chance per wake decision
def maj(p): return 3 * p * p - 2 * p ** 3     # DERIVED 2-of-3 vote with independent observers
brain_rules = {'1 observer': dict(false_wake=P_FW1, missed_wake=P_MW1),
               'one triad 2-of-3': dict(false_wake=maj(P_FW1), missed_wake=maj(P_MW1)),
               '3+3 wake if either triad votes wake (safety rule)': dict(false_wake=1 - (1 - maj(P_FW1)) ** 2, missed_wake=maj(P_MW1) ** 2),
               '3+3 wake only if both triads agree (saver rule)': dict(false_wake=maj(P_FW1) ** 2, missed_wake=1 - (1 - maj(P_MW1)) ** 2)}
brain_rules = {k: {kk: g(vv) for kk, vv in v.items()} for k, v in brain_rules.items()}
RULE = '3+3 wake if either triad votes wake (safety rule)'
BRAIN_mW = 6 * 1.5           # ASSUMED 1.5 mW per observer core
TUNER_Q = 0.5                # ASSUMED quiet-scene tuner halves sentinel event-sensor activity (prior M5 halving rule)
SHAKE_WOKEN, SHAKE_SENT = 1.0, 0.3   # MODELED in prior run (0.1 uF, 10 V, 100 Hz / 30 Hz, half recovered)
WIPE_mJ, WIPE_S = 2.0, 30.0  # ASSUMED blink wiper energy and period per face
PUMP_mW = 15.0               # ASSUMED 040 micro-lane pump
INNER_P, INNER_IDLE = 500.0, 0.1     # ASSUMED inner-eye power and idle share
T_COLD = 298.15; TEG_SHARE = 0.5; ZT = 1.0; HARV = 0.5   # ASSUMED; ZT 1.0 is an upper value for commercial Bi2Te3 (PUBLISHED: zone-melted ZT < 1.0)
MIX_Q, MIX_B = 0.8, 0.2      # ASSUMED share of time quiet / busy
SUPPLY_MARGIN = 1.1; BURST_S = 10.0; RT_EFF = 0.95 ** 2; SC_WH_KG = 6.4   # ASSUMED, except 6.4 Wh/kg PUBLISHED (Maxwell BCAP3000 lower printed value)
NREST = NW - S_W; NTELE = int(teleW.sum())
def shell_parts(mode, k=k_hyb, rule=RULE, tuner=True, prism_tips=True, cleaners=True, pump=True, brain=True):
    duty = DUTY_Q if mode == 'quiet' else DUTY_B
    fwk = brain_rules[rule]['false_wake'] if brain else P_FW1
    sent = math.ceil(S_W / k) * P_FACE * (TUNER_Q if (tuner and mode == 'quiet') else 1.0)
    woken = duty * (1 + fwk) * ZONE * NREST
    parts = dict(sentinel_sensors=sent, sleeping_leak=NREST * LEAK, woken_faces=woken * P_FACE,
                 tip_prism_extra=(woken * (NTELE / max(NREST, 1)) * 2 * P_FACE) if prism_tips else 0.0,
                 shakers=woken * SHAKE_WOKEN + S_W * SHAKE_SENT, cleaners=(NW * WIPE_mJ / WIPE_S) if cleaners else 0.0,
                 cooling_pump=PUMP_mW if pump else 0.0, power_brain=BRAIN_mW if brain else 0.0)
    parts['total'] = sum(parts.values()); return parts
def inner_mW(mode, n=N_IN):
    duty = DUTY_Q if mode == 'quiet' else DUTY_B
    return n * INNER_P * (INNER_IDLE + (1 - INNER_IDLE) * duty)
def teg(P_heat, dT, cooling_on):
    dTe = dT * (0.5 if cooling_on else 1.0)        # ASSUMED: micro-lane cooling halves the gradient left for the TEG
    Th = T_COLD + dTe; carnot = dTe / Th
    eta = carnot * (math.sqrt(1 + ZT) - 1) / (math.sqrt(1 + ZT) + T_COLD / Th)
    return dict(delta_T_K=dTe, carnot_eff=carnot, teg_eff=eta, carnot_ceiling_all_heat_mW=P_heat * carnot,
                recovered_mW=P_heat * TEG_SHARE * eta * HARV)
def full(k=k_hyb, rule=RULE, tuner=True, dT=10.0, cooling_on=True, with_inner=False, **kw):
    q = shell_parts('quiet', k, rule, tuner, **kw); b = shell_parts('busy', k, rule, tuner, **kw)
    Pq, Pb = q['total'], b['total']
    if with_inner: Pq += inner_mW('quiet'); Pb += inner_mW('busy')
    avg = MIX_Q * Pq + MIX_B * Pb
    h = teg(avg, dT, cooling_on)
    supply = SUPPLY_MARGIN * avg
    burst_J = max(0.0, Pb - supply) * 1e-3 * BURST_S
    store_loss = MIX_B * max(0.0, Pb - supply) * (1 - RT_EFF)
    net = avg - h['recovered_mW'] + store_loss
    return dict(quiet=q, busy=b, quiet_mW=Pq, busy_mW=Pb, mix_average_mW=avg, heat=h, supply_rating_mW=supply,
                peak_cut_mW=Pb - supply, store_burst_energy_J=burst_J, supercap_mass_g=burst_J / 3600 / SC_WH_KG * 1e3,
                store_round_trip_loss_mW=store_loss, net_average_mW=net, vs_3480_baseline_x=P_BASE / net)
def rr(d):
    if isinstance(d, dict): return {k: rr(v) for k, v in d.items()}
    return g(d) if isinstance(d, float) else d
steps = {}
# stepwise ladder on the winning geometry (shell sensors and support loads, inner eyes excluded)
steps['0 prior baseline: 58 faces always on'] = dict(net_average_mW=P_BASE)
steps['1 winner geometry, all faces always on'] = dict(net_average_mW=NW * P_FACE)
plain_q = managed_mW(NW, S_W, DUTY_Q); plain_b = managed_mW(NW, S_W, DUTY_B)
steps['2 + tiered wake-up (sentinel cover set)'] = dict(net_average_mW=MIX_Q * plain_q + MIX_B * plain_b)
r3 = full(k=1, rule='1 observer', tuner=False, prism_tips=False, cleaners=False, pump=False, brain=False, dT=0.0)
steps['3 + shakers on woken faces and sentinels'] = dict(net_average_mW=r3['net_average_mW'])
r4 = full(k=k_hyb, rule='1 observer', tuner=False, prism_tips=False, cleaners=False, pump=False, brain=False, dT=0.0)
steps['4 + reverse-prism funnel on sentinels'] = dict(net_average_mW=r4['net_average_mW'])
r5 = full(k=k_hyb, rule=RULE, tuner=True, prism_tips=False, cleaners=False, pump=False, brain=True, dT=0.0)
steps['5 + 3+3 Power Brain (safety wake rule) + quiet tuner'] = dict(net_average_mW=r5['net_average_mW'])
r6 = full(k=k_hyb, rule=RULE, tuner=True, prism_tips=True, cleaners=True, pump=True, brain=True, dT=0.0)
steps['6 + normal prism on cone tips, blink cleaners, 040 pump'] = dict(net_average_mW=r6['net_average_mW'])
r7 = full(k=k_hyb, rule=RULE, tuner=True, dT=10.0, cooling_on=True)
steps['7 + 039-style TEG side loops into 041 store (dT 10 K, cooling on) + store losses'] = dict(net_average_mW=r7['net_average_mW'])
for k_, v in steps.items(): v['vs_3480_x'] = P_BASE / v['net_average_mW']
grid = []
for k in sorted(set([1, 2, 4, 8, k_hyb])):
    for rule in brain_rules:
        for dT in [5.0, 10.0, 20.0]:
            for cool in [True, False]:
                r = full(k=k, rule=rule, dT=dT, cooling_on=cool)
                grid.append(dict(funnel=k, rule=rule, dT=dT, cooling_on=cool, net_average_mW=g(r['net_average_mW']),
                                 recovered_mW=g(r['heat']['recovered_mW']), missed_wake=brain_rules[rule]['missed_wake']))
grid.sort(key=lambda r: r['net_average_mW'])
safe_grid = [r for r in grid if r['missed_wake'] <= 0.001]
heat_table = {f'dT {dT:g} K, cooling {"on" if c else "off"}': rr(teg(r7['mix_average_mW'], dT, c)) for dT in [5.0, 10.0, 20.0] for c in (True, False)}
with_inner = full(with_inner=True)
OUT['M4_power_brain_heat_reuse_MODELED'] = dict(
    assumptions_ASSUMED=dict(single_observer_false_wake=P_FW1, single_observer_missed_wake=P_MW1, brain_mW=BRAIN_mW, quiet_tuner_factor=TUNER_Q,
        shaker_mW_woken_face=SHAKE_WOKEN, shaker_mW_sentinel=SHAKE_SENT, wipe_mJ=WIPE_mJ, wipe_period_s=WIPE_S, pump_mW=PUMP_mW,
        inner_eye_mW=INNER_P, inner_idle_share=INNER_IDLE, T_cold_K=T_COLD, teg_heat_share=TEG_SHARE, ZT=ZT, harvester_eff=HARV,
        mix_quiet=MIX_Q, mix_busy=MIX_B, supply_margin=SUPPLY_MARGIN, burst_s=BURST_S, store_round_trip=RT_EFF,
        supercap_Wh_per_kg_PUBLISHED=SC_WH_KG, funnel_used=k_hyb, wake_rule_used=RULE,
        published_notes=['Bi2Te3 zone-melted commercial ZT < 1.0; lab peaks up to 1.4 (PMC8290941)', 'LTC3108 starts from inputs as low as 20 mV (Analog Devices)',
                         'IMX636 50-70 mW typical (prior run)', 'Maxwell BCAP3000 6.4 Wh/kg lower printed value (ceiling pass)']),
    winner_geometry=m1_name, faces=NW, sentinels=S_W, cone_tips=NTELE, inner_eye_winner=inner_win, brain_wake_rules=brain_rules,
    ladder=rr(steps), final=rr(r7), final_with_inner_eyes=rr(with_inner), heat_recovery_table=heat_table,
    grid_best=grid[:5], grid_best_safe=safe_grid[:3], grid_size=len(grid),
    thermo_note='All electric power ends as heat. Recovery is bounded by Carnot (dT/Th) and by the TEG figure of merit; no loop returns more than it takes.')
print('M4 done', g(r7['net_average_mW']), flush=True)

js = json.dumps(OUT, indent=1, sort_keys=True, default=lambda o: o.tolist() if hasattr(o, 'tolist') else str(o))
with open(os.path.join(R, 'vision_062_full_combine.json'), 'w') as fh: fh.write(js + '\n')
print('results sha256', hashlib.sha256((js + '\n').encode()).hexdigest())
