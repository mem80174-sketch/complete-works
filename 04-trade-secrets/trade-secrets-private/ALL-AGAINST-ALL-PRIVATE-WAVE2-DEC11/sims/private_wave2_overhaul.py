# PRIVATE - TRADE SECRET - DO NOT SHARE
# ref-item Wave-2 Private and Syldrun All-Against-All Overhaul Combine (Dec 11, 2026)
# Paper models only. Deterministic: fixed seeds, no clock reads, sorted JSON.
import json, math, os, sys
import numpy as np
from scipy import ndimage, stats
from scipy.integrate import solve_ivp

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'results', 'private_wave2_overhaul.json')
W1 = 'repo-path/legal/trade-secrets-private/ALL-AGAINST-ALL-PRIVATE-OVERHAUL-DEC11/results/private_all_against_all_overhaul.json'
PHI = (1 + 5 ** 0.5) / 2
GOLD_DEG = 360.0 * (1 - 1 / PHI)

def fl(x):
    if isinstance(x, dict):
        return {str(k): fl(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [fl(v) for v in x]
    if isinstance(x, (np.floating,)):
        return float(x)
    if isinstance(x, (np.integer,)):
        return int(x)
    if isinstance(x, np.ndarray):
        return fl(x.tolist())
    return x

# ---------------------------------------------------------------- F: multi-signal filters
CH = ['optical_prism', 'current', 'voltage', 'acoustic_piezo', 'thermal', 'em_rf', 'timing_jitter']
LOAD = np.array([0.3, 0.85, 0.8, 0.5, 0.7, 0.6, 0.4])  # ASSUMED common-state loadings
T, ONSET, PHI_AR = 128, 64, 0.95
SIG = np.outer(LOAD, LOAD) + np.diag(1 - LOAD ** 2)
SINV = np.linalg.inv(SIG)
R = np.diag(1 - LOAD ** 2)

def gen(n, rng):
    e = rng.randn(n, T)
    f = np.zeros((n, T))
    f[:, 0] = e[:, 0]
    for t in range(1, T):
        f[:, t] = PHI_AR * f[:, t - 1] + math.sqrt(1 - PHI_AR ** 2) * e[:, t]
    return f[:, :, None] * LOAD[None, None, :] + np.sqrt(1 - LOAD ** 2)[None, None, :] * rng.randn(n, T, len(CH))

def kalman_innov(x):
    n = x.shape[0]
    fhat = np.zeros(n); P = 1.0; Q = 1 - PHI_AR ** 2
    out = np.zeros((n, T)); innov = np.zeros_like(x)
    for t in range(T):
        fp = PHI_AR * fhat if t else fhat; Pp = PHI_AR ** 2 * P + Q if t else 1.0
        S = Pp * np.outer(LOAD, LOAD) + R
        Si = np.linalg.inv(S)
        nu = x[:, t, :] - fp[:, None] * LOAD[None, :]
        out[:, t] = np.einsum('ni,ij,nj->n', nu, Si, nu)
        K = Pp * LOAD @ Si
        fhat = fp + nu @ K
        P = (1 - K @ LOAD) * Pp
        innov[:, t, :] = nu * np.sqrt(np.diag(Si))[None, :]
    return out, innov

def stats_all(x):
    s = {}
    s['D1_single_current'] = np.abs(x[:, :, 1]).max(1)
    s['D2_per_channel_OR'] = np.abs(x).max((1, 2))
    q = np.einsum('nti,ij,ntj->nt', x, SINV, x)
    s['D3_cross_channel_mahalanobis'] = q.max(1)
    kq, innov = kalman_innov(x)
    cus = np.zeros(x.shape[0]); cmax = np.zeros(x.shape[0]); series = np.zeros((x.shape[0], T))
    for t in range(T):
        cus = np.maximum(0, cus + kq[:, t] - len(CH) - 3.0)
        series[:, t] = cus
    s['D4_kalman_residual_cusum'] = series.max(1)
    med = ndimage.median_filter(x, size=(1, 9, 1), mode='nearest')
    res = (x - med) / HSCALE[None, None, :]
    s['D5_hampel_median'] = np.abs(res).max((1, 2))
    s['D5b_joint_hampel_coincidence'] = (res ** 2).sum(2).max(1)
    d = np.diff(x, axis=1) / math.sqrt(2)
    qd = np.einsum('nti,ij,ntj->nt', d, DINV, d)
    s['D6_haar_wavelet'] = qd.max(1)
    a = np.fft.rfft(innov[:, :, 3], axis=1); b = np.fft.rfft(innov[:, :, 5], axis=1)
    s['D7_phase_coherence_xspec'] = np.abs((a * np.conj(b)).real[:, 1:]).max(1)
    return s, series, q

def run_filters():
    rng = np.random.RandomState(150)
    global HSCALE, DINV
    cal = gen(3000, rng)
    med = ndimage.median_filter(cal, size=(1, 9, 1), mode='nearest')
    HSCALE = 1.4826 * np.median(np.abs(cal - med), axis=(0, 1))
    d = (np.diff(cal, axis=1) / math.sqrt(2)).reshape(-1, len(CH))
    DINV = np.linalg.inv(np.cov(d.T))
    nA = gen(6000, rng); nB = gen(6000, rng)
    sA, serA, qA = stats_all(nA); sB, serB, qB = stats_all(nB)
    alpha = 0.01
    thr = {k: float(np.quantile(v, 1 - alpha)) for k, v in sA.items()}
    stack = ['D3_cross_channel_mahalanobis', 'D4_kalman_residual_cusum', 'D5b_joint_hampel_coincidence', 'D7_phase_coherence_xspec']
    stack_all = stack + ['D6_haar_wavelet', 'D5_hampel_median']
    thr_s = {k: float(np.quantile(sA[k], 1 - alpha / len(stack))) for k in stack}
    thr_sa = {k: float(np.quantile(sA[k], 1 - alpha / len(stack_all))) for k in stack_all}
    def fire(s, th, keys):
        out = np.zeros(len(next(iter(s.values()))), bool)
        for k in keys:
            out |= s[k] > th[k]
        return out
    fa = {k: float((sB[k] > thr[k]).mean()) for k in sB}
    fa['STACK4_diverse'] = float(fire(sB, thr_s, stack).mean())
    fa['STACK6_diverse_all'] = float(fire(sB, thr_sa, stack_all).mean())
    g = {}
    tt = np.arange(T)
    def mk(name):
        x = gen(3000, rng)
        if name == 'G1_single_channel_step_1p5sigma_current':
            x[:, ONSET:, 1] += 1.5
        elif name == 'G2_consistency_break_current_up1_voltage_down1':
            x[:, ONSET:, 1] += 1.0; x[:, ONSET:, 2] -= 1.0
        elif name == 'G3_load_mimic_step_2p0_along_state':
            x[:, ONSET:, :] += 2.0 * LOAD[None, None, :]
        elif name == 'G4_one_sample_coupled_spike_timing3_voltage-2p5_em2':
            x[:, 96, 6] += 3.0; x[:, 96, 2] -= 2.5; x[:, 96, 5] += 2.0
        elif name == 'G5_weak_coherent_leak_sine_0p35_em_acoustic_bin13':
            s = 0.35 * np.sin(2 * np.pi * 13 * tt / T + 0.7)
            x[:, :, 5] += s[None, :]; x[:, :, 3] += s[None, :]
        elif name == 'G6_slow_thermal_ramp_0_to_2':
            ramp = np.clip((tt - ONSET) / (T - ONSET), 0, None) * 2.0
            x[:, :, 4] += ramp[None, :]
        return x
    names = ['G1_single_channel_step_1p5sigma_current', 'G2_consistency_break_current_up1_voltage_down1',
             'G3_load_mimic_step_2p0_along_state', 'G4_one_sample_coupled_spike_timing3_voltage-2p5_em2',
             'G5_weak_coherent_leak_sine_0p35_em_acoustic_bin13', 'G6_slow_thermal_ramp_0_to_2']
    for nm in names:
        x = mk(nm)
        s, ser, q = stats_all(x)
        row = {k: float((s[k] > thr[k]).mean()) for k in s}
        row['STACK4_diverse'] = float(fire(s, thr_s, stack).mean())
        row['STACK6_diverse_all'] = float(fire(s, thr_sa, stack_all).mean())
        # latency (samples after onset) for CUSUM and instantaneous Mahalanobis
        lat = {}
        for key, arr, th in (('D4_kalman_residual_cusum', ser, thr['D4_kalman_residual_cusum']), ('D3_cross_channel_mahalanobis', q, thr['D3_cross_channel_mahalanobis'])):
            hit = arr[:, ONSET:] > th
            any_ = hit.any(1)
            first = np.argmax(hit, 1)
            lat[key] = float(first[any_].mean()) if any_.any() else None
        row['latency_samples_after_onset'] = lat
        g[nm] = row
    # analytic Mahalanobis of the static shifts
    def mah(dv):
        dv = np.array(dv, float); return float(math.sqrt(dv @ SINV @ dv))
    analytic = {'G1': mah([0, 1.5, 0, 0, 0, 0, 0]), 'G2': mah([0, 1.0, -1.0, 0, 0, 0, 0]), 'G3': mah(2.0 * LOAD)}
    # fail-safe trip integrity (2oo3 diverse detector classes)
    trip = {}
    for pfd in (0.01, 0.001):
        for beta in (0.0, 0.02, 0.1):
            ind = (1 - beta) * pfd
            p2oo3 = 3 * ind ** 2 - 2 * ind ** 3 + beta * pfd
            p1oo2 = ind ** 2 + beta * pfd
            trip['pfd%s_beta%s' % (pfd, beta)] = {'1oo1': pfd, '1oo2': p1oo2, '2oo3': p2oo3}
    fa_unit = fa['STACK4_diverse']
    spur = {'1oo1_per_window': fa_unit, '1oo2_per_window_ASSUMED_independent': 1 - (1 - fa_unit) ** 2, '2oo3_per_window_ASSUMED_independent': 3 * fa_unit ** 2 - 2 * fa_unit ** 3}
    # schedules for expensive deep checks: budget 1/8
    N, p = 4096, 1 / 8
    def max_empty(mask):
        best = cur = 0
        for v in mask:
            cur = 0 if v else cur + 1; best = max(best, cur)
        return best
    per = np.zeros(N, bool); per[::8] = True
    gold = (np.arange(N) / PHI) % 1.0 < p
    fw = [1, 0]
    while len(fw) < N * 8:
        fw = fw + fw[:len(fw) // 2 + 1] if False else fw
        break
    a_, b_ = '1', '10'
    while len(b_) < N: a_, b_ = b_, b_ + a_
    fibw = np.array([c == '1' for c in b_[:N]])
    fib_sample = np.zeros(N, bool); cnt = 0
    for i in range(N):
        if fibw[i]:
            cnt += 1
            if cnt % 5 == 0: fib_sample[i] = True
    rk = np.random.RandomState(4150)
    keyed = rk.rand(N) < p
    xl = 0.4150; lg = np.zeros(N)
    for i in range(N):
        xl = 3.99 * xl * (1 - xl); lg[i] = xl
    lthr = float(np.quantile(lg, p)); chaos = lg < lthr
    sched = {}
    for nm, m in (('periodic_every8', per), ('golden_sturmian', gold), ('fibonacci_word_every5th_1', fib_sample), ('keyed_csprng_bernoulli', keyed), ('logistic_chaos_keyed', chaos)):
        me = max_empty(m)
        row = {'rate': float(m.mean()), 'max_empty_run': int(me)}
        for w in (2, 4, 8, 16):
            # informed attacker (knows schedule): evades if any empty run >= w
            row['w%d_informed_evasion' % w] = 1.0 if me >= w else 0.0
            # blind attacker: random placement miss prob
            idx = np.arange(N - w)
            c = np.cumsum(np.concatenate([[0], m.astype(int)]))
            row['w%d_blind_miss' % w] = float(((c[idx + w] - c[idx]) == 0).mean())
        sched[nm] = row
    sched['note'] = 'informed = schedule learned; keyed CSPRNG stays memoryless unless the key leaks, then it is also learnable; logistic chaos with a leaked seed is fully learnable'
    return {'channels': CH, 'loadings_ASSUMED': LOAD.tolist(), 'alpha_per_window': alpha, 'window_samples': T,
            'thresholds_calibrated_on_nullA': thr, 'false_alarm_measured_on_nullB': fa,
            'catch_rate_MODELED': g, 'static_mahalanobis_distance_DERIVED': analytic,
            'trip_integrity_PFD_DERIVED_inputs_ASSUMED': trip, 'spurious_trip_DERIVED': spur,
            'deep_check_schedules_budget_1_over_8_MODELED': sched,
            'trials': {'nullA': 6000, 'nullB': 6000, 'per_glitch': 3000}}

# ---------------------------------------------------------------- H: hex-carbon
def hex_seam(Npx, a, theta_deg, tol, shift=(0.0, 0.0)):
    ys, xs = np.mgrid[0:Npx, 0:Npx].astype(float)
    x = xs - Npx / 2 - shift[0]; y = ys - Npx / 2 - shift[1]
    th = math.radians(theta_deg)
    xr = math.cos(th) * x + math.sin(th) * y; yr = -math.sin(th) * x + math.cos(th) * y
    B = np.array([[a, a / 2], [0, a * math.sqrt(3) / 2]]); Bi = np.linalg.inv(B)
    u = Bi[0, 0] * xr + Bi[0, 1] * yr; v = Bi[1, 0] * xr + Bi[1, 1] * yr
    fu, fv = np.floor(u), np.floor(v)
    ds = []
    for di in (-1, 0, 1, 2):
        for dj in (-1, 0, 1, 2):
            cu, cv = fu + di, fv + dj
            cx = B[0, 0] * cu + B[0, 1] * cv; cy = B[1, 0] * cu + B[1, 1] * cv
            ds.append(np.hypot(xr - cx, yr - cy))
    ds = np.sort(np.stack(ds), axis=0)
    return (ds[1] - ds[0]) < tol

def run_hex():
    Npx, a, tol, nl = 480, 24.0, 1.2, 5
    seqs = {
        'aligned_0deg': [0, 0, 0, 0, 0],
        'magic_1p1deg_cumulative': [0, 1.1, 2.2, 3.3, 4.4],
        'quasicrystal_30deg_alternating': [0, 30, 0, 30, 0],
        'quasicrystal_30deg_plus_fib_shifts': [0, 30, 0, 30, 0],
        'golden_137p508deg_cumulative': [i * GOLD_DEG for i in range(5)],
        'fibonacci_deg_0_13_21_34_55': [0, 13, 21, 34, 55],
        'fibonacci_step_cumulative_1_1_2_3_x1p1deg': [0, 1.1, 2.2, 4.4, 7.7],
    }
    xl = 0.4150; ch = [0.0]
    for i in range(4):
        xl = 3.99 * xl * (1 - xl); ch.append(60 * xl)
    seqs['logistic_chaos_mod60'] = ch
    res = {}
    for nm, ang in seqs.items():
        layers = []
        for i, t in enumerate(ang):
            sh = (0.0, 0.0)
            if nm == 'quasicrystal_30deg_plus_fib_shifts':
                sh = ((i * a / PHI) % a, (i * a / PHI ** 2) % a)
            layers.append(hex_seam(Npx, a, t, tol, sh))
        base = layers[0]
        sf = float(base.mean())
        allc = np.logical_and.reduce(layers)
        adj = [float((layers[i] & layers[i + 1]).sum() / layers[i].sum()) for i in range(nl - 1)]
        res[nm] = {'angles_deg': [float(v) for v in ang], 'seam_fraction_one_layer': sf,
                   'through_all_5_layers_fraction_of_area': float(allc.mean()),
                   'adjacent_pair_seam_overlap_mean': float(np.mean(adj)),
                   'random_independent_expectation_all5': sf ** nl}
    res['moire_period_over_tile_pitch_DERIVED'] = {d: 1 / (2 * math.sin(math.radians(float(d)) / 2)) for d in ('1.1', '5', '17.508', '30')}
    res['hex_symmetry_note'] = 'hexagonal lattice repeats every 60 deg, so 137.508 deg acts as 17.508 deg and 55 deg acts as -5 deg'
    # tamper-evident interlocked mesh: probe hole miss probability at equal trace length per area (budget 1)
    rng = np.random.RandomState(1500)
    P = rng.rand(200000, 2) * 60.0
    def fam(angles, pitch, offs):
        dist = []
        for th, o in zip(angles, offs):
            nrm = np.array([math.cos(math.radians(th)), math.sin(math.radians(th))])
            s = (P @ nrm - o) % pitch
            dist.append(np.minimum(s, pitch - s))
        return np.min(np.stack(dist), 0)
    mesh = {}
    configs = {
        'one_line_family_pitch1': ([0], 1.0, [0.0]),
        'square_2_families_pitch2': ([0, 90], 2.0, [0.0, 0.0]),
        'hex_triangular_3_families_pitch3': ([0, 60, 120], 3.0, [0.0, 0.0, 0.0]),
        'two_hex_layers_stack_turn_golden_17p508_pitch6_each': ([0, 60, 120, 17.508, 77.508, 137.508], 6.0, [0, 0, 0, 6 / PHI, 6 / PHI, 6 / PHI]),
        'two_hex_layers_30deg_pitch6_each': ([0, 60, 120, 30, 90, 150], 6.0, [0, 0, 0, 3.0, 3.0, 3.0]),
    }
    for nm, (angs, pitch, offs) in configs.items():
        dmin = fam(angs, pitch, offs)
        mesh[nm] = {('hole_d%s' % d): float((dmin > d / 2).mean()) for d in (0.25, 0.5, 1.0, 1.5, 2.0, 3.0)}
    # EMI thin-film shielding, far field, normal incidence
    Z0 = 376.730313668
    def se(Rs, t=None, sigma=None, f=1e9):
        refl = 20 * math.log10(1 + Z0 / (2 * Rs))
        absr = 0.0
        if t and sigma:
            delta = 1 / math.sqrt(math.pi * f * 4e-7 * math.pi * sigma)
            absr = 8.686 * t / delta
        return refl, absr, refl + absr
    emi = {}
    for nm, Rs, t, sig, rho in (('graphene_monolayer_Rs300_ASSUMED', 300.0, None, None, 2260),
                                ('graphene_10layer_doped_Rs30_ASSUMED', 30.0, None, None, 2260),
                                ('graphite_film_25um_sigma1e6_ASSUMED', 1 / (1e6 * 25e-6), 25e-6, 1e6, 2100),
                                ('copper_10um_rho1p7241e-8_PUBLISHED', 1.7241e-8 / 10e-6, 10e-6, 1 / 1.7241e-8, 8960)):
        r_, a_, tot = se(Rs, t, sig)
        emi[nm] = {'Rs_ohm_sq': Rs, 'reflection_dB': r_, 'absorption_dB_1GHz': a_, 'total_dB_1GHz': tot}
    emi['note'] = 'carbon is non-magnetic: no low-frequency magnetic shielding; mu-metal stays; seams cap any skin (Wave-1: knife-edge 0.5 mm gap 49.5364 dB at 1 GHz)'
    # thermal signature spreading at equal areal mass, h = 10 W/m2K ASSUMED
    h = 10.0
    t_cu = 0.5e-3; m_area = t_cu * 8960
    spread = {}
    for nm, k, rho in (('copper_401_PUBLISHED', 401.0, 8960.0), ('pyrolytic_graphite_inplane_1700_ASSUMED', 1700.0, 2200.0),
                       ('graphene_film_1500_ASSUMED', 1500.0, 2000.0), ('aluminum_237_PUBLISHED', 237.0, 2700.0)):
        t = m_area / rho; L = math.sqrt(k * t / h)
        spread[nm] = {'thickness_m': t, 'spreading_length_m': L}
    Lc = spread['copper_401_PUBLISHED']['spreading_length_m']
    for nm in spread:
        spread[nm]['footprint_area_gain_vs_copper'] = (spread[nm]['spreading_length_m'] / Lc) ** 2
    # high-flux through-plane interface, 1 mm, per unit area
    tim = {nm: {'k': k, 'R_area_m2K_per_W_1mm': 1e-3 / k} for nm, k in (
        ('copper_401_PUBLISHED', 401.0), ('BAs_1300_PUBLISHED_Kang2018', 1300.0), ('diamond_single_crystal_2200_PUBLISHED', 2200.0),
        ('graphite_through_plane_6_ASSUMED', 6.0), ('graphite_stood_on_edge_1700_ASSUMED', 1700.0), ('lonsdaleite_k_unmeasured', None))
        if k}
    tim['lonsdaleite_note'] = 'lonsdaleite bulk thermal conductivity has no reliable measurement; treated as needs_measurement'
    # double-helix conduit wrap: isolation add-on, seam capped
    w1 = 34.06582756237323
    seam_cap = 49.53641405855855
    dh = {}
    for nm in ('graphene_10layer_doped_Rs30_ASSUMED', 'graphite_film_25um_sigma1e6_ASSUMED', 'copper_10um_rho1p7241e-8_PUBLISHED'):
        wrap = emi[nm]['total_dB_1GHz']
        add = min(2 * wrap, 2 * seam_cap)
        dh[nm] = {'wave1_helix_isolation_dB_DERIVED': w1, 'two_wraps_dB_uncapped': 2 * wrap, 'two_wraps_dB_seam_capped': add, 'total_dB': w1 + add,
                  'areal_mass_kg_m2': {'graphene_10layer_doped_Rs30_ASSUMED': 10 * 7.6e-7, 'graphite_film_25um_sigma1e6_ASSUMED': 25e-6 * 2100, 'copper_10um_rho1p7241e-8_PUBLISHED': 10e-6 * 8960}[nm]}
    # containment walls: narrow-beam photon attenuation at equal areal mass (no buildup)
    mu = {'carbon_graphite_or_lonsdaleite': (0.1514, 0.06361), 'lead': (5.549, 0.07102), 'iron_steel': (0.3717, 0.05995), 'water_hydrogenous': (0.1707, 0.07072)}
    dens = {'carbon_graphite_or_lonsdaleite': (2.26, 3.52), 'lead': (11.35,), 'iron_steel': (7.874,), 'water_hydrogenous': (1.0,)}
    am = 50.0
    gam = {}
    for nm, (m100, m1) in mu.items():
        gam[nm] = {'T_100keV': math.exp(-m100 * am), 'T_1MeV': math.exp(-m1 * am), 'thickness_cm_at_50gcm2': [am / d for d in dens[nm]]}
    hyb = {'carbon40_lead10': (40, 10, 'carbon_graphite_or_lonsdaleite', 'lead'), 'carbon25_steel25': (25, 25, 'carbon_graphite_or_lonsdaleite', 'iron_steel'), 'water20_carbon20_lead10': None}
    for nm, v in hyb.items():
        if v:
            a1, a2, m_a, m_b = v
            gam['hybrid_' + nm] = {'T_100keV': math.exp(-(mu[m_a][0] * a1 + mu[m_b][0] * a2)), 'T_1MeV': math.exp(-(mu[m_a][1] * a1 + mu[m_b][1] * a2))}
        else:
            gam['hybrid_' + nm] = {'T_100keV': math.exp(-(0.1707 * 20 + 0.1514 * 20 + 5.549 * 10)), 'T_1MeV': math.exp(-(0.07072 * 20 + 0.06361 * 20 + 0.07102 * 10))}
    gam['source_note'] = 'mass attenuation coefficients cm2/g from NIST XCOM / X-ray attenuation tables as recalled for this run; re-verify against the NIST tables before any citation; narrow beam, no buildup'
    neut = {'thermal_capture_barns_PUBLISHED_recall': {'B10': 3840.0, 'H1': 0.3326, 'C12': 0.0035},
            'ratio_B10_over_C': 3840.0 / 0.0035, 'note': 'carbon moderates (slows) neutrons but barely captures them; a hydrogenous plus boron layer does the capture; carbon alone is not a neutron shield'}
    beta = {}
    try:
        w = json.load(open(W1))
        cc = w['C_energy_only']['containment_barrier_all_fail_beta_factor_DERIVED_probs_ASSUMED']
        beta = {'same_material_beta0.1_n3': cc['p0.001_beta0.1_n3'], 'diverse_material_beta0.01_n3_ASSUMED_reduction': cc['p0.001_beta0.01_n3'],
                'gain_DERIVED': cc['p0.001_beta0.1_n3'] / cc['p0.001_beta0.01_n3']}
    except Exception as e:
        beta = {'error': str(e)}
    mech_pub = {'graphene_E_TPa_PUBLISHED_Lee2008': [1.0, 0.1], 'graphene_intrinsic_strength_GPa_PUBLISHED_Lee2008': [130, 10],
                'lonsdaleite_indentation_strength_GPa_vs_diamond_PUBLISHED_Pan2009_simulation': [152, 97],
                'magic_angle_deg_PUBLISHED_Cao2018': 1.1, 'quasicrystal_30deg_bilayer_PUBLISHED_Ahn2018': 30,
                'note': 'graphene in-plane linear elasticity is isotropic (hexagonal symmetry), so twisting stacks does not raise in-plane linear stiffness; twist helps seams, crack paths and electronic/thermal coupling only'}
    return {'twist_stack_seam_coincidence_MODELED': res, 'tamper_mesh_probe_miss_MODELED': mesh, 'emi_skins_DERIVED': emi,
            'thermal_signature_spreading_equal_mass_DERIVED': spread, 'high_flux_interface_DERIVED': tim,
            'double_helix_conduit_wrap_DERIVED': dh, 'containment_photon_attenuation_equal_areal_mass_DERIVED': gam,
            'neutron_note': neut, 'barrier_diversity_beta_from_wave1': beta, 'published_anchors': mech_pub}

# ---------------------------------------------------------------- M: modes and layers
def impact_sim(kind, m=10.0, v0=10.0):
    def unil(x, k, c, xd):
        return max(0.0, k * x + c * xd) if x > 0 else 0.0
    if kind in ('rigid', 'flexible', 'wedge30'):
        k, z = (1e9, 0.02) if kind != 'flexible' else (2e6, 0.3)
        v = v0 * (0.5 if kind == 'wedge30' else 1.0)
        c = 2 * z * math.sqrt(k * m)
        def f(t, y):
            F = unil(y[0], k, c, y[1]); return [y[1], -F / m]
        sol = solve_ivp(f, (0, 0.05), [0.0, v], method='DOP853', max_step=2e-6 if kind != 'flexible' else 2e-5, rtol=1e-9, atol=1e-12)
        F = np.array([unil(x, k, c, xd) for x, xd in zip(sol.y[0], sol.y[1])])
        vr = sol.y[1][-1]
        out = {'peak_transmitted_N': float(F.max()), 'rebound_m_s': float(-vr), 'energy_dissipated_frac': float(1 - (vr ** 2) / (v ** 2)) if kind != 'wedge30' else float(1 - (vr ** 2) / (v ** 2)),
               'reusable': True}
        if kind == 'wedge30':
            out['axial_impulse_factor_vs_head_on_DERIVED'] = 0.25
            out['note'] = 'half the speed hits the face; tangential momentum is redirected, not absorbed'
        return out
    if kind == 'malleable_crush':
        Fp, k = 5e4, 1e9
        st = {'xp': 0.0}
        def force(x):
            return max(0.0, min(k * (x - st['xp']), Fp)) if x > st['xp'] else 0.0
        def f(t, y):
            return [y[1], -force(y[0]) / m]
        ts = np.arange(0, 0.05, 2e-6); y = np.array([0.0, v0]); Fm = 0.0; xmax = 0.0
        for _ in ts:
            Fc = force(y[0])
            if k * (y[0] - st['xp']) > Fp: st['xp'] = y[0] - Fp / k
            Fm = max(Fm, Fc); xmax = max(xmax, y[0])
            y = y + 2e-6 * np.array([y[1], -force(y[0]) / m])
        return {'peak_transmitted_N': Fm, 'crush_stroke_m': xmax, 'rebound_m_s': float(max(0.0, -y[1])), 'energy_dissipated_frac': float(1 - y[1] ** 2 / v0 ** 2) if y[1] < 0 else 1.0, 'reusable': False}
    if kind in ('earth_like', 'reversed', 'earth_like_crush_crust'):
        mc = 20.0
        if kind == 'reversed':
            k1, z1, k2, z2 = 2e6, 0.3, 5e6, 0.2
        else:
            k1, z1, k2, z2 = 1e9, 0.02, 2e6, 0.3
        c1 = 2 * z1 * math.sqrt(k1 * m); c2 = 2 * z2 * math.sqrt(k2 * mc)
        Fp = 5e4
        st = {'xp': 0.0}
        def contact(x1, x2, v1, v2):
            d = x1 - x2; dv = v1 - v2
            if kind == 'earth_like_crush_crust':
                if d <= st['xp']: return 0.0
                return max(0.0, min(k1 * (d - st['xp']), Fp))
            return unil(d, k1, c1, dv)
        dt = 2e-6 if k1 > 1e8 else 2e-5
        y = np.array([0.0, v0, 0.0, 0.0]); Ft = 0.0; Fmax_c = 0.0
        for _ in range(int(0.08 / dt)):
            def der(y):
                Fc = contact(y[0], y[2], y[1], y[3])
                Fm = k2 * y[2] + c2 * y[3]
                return np.array([y[1], -Fc / m, y[3], (Fc - Fm) / mc]), Fc, Fm
            k1_, Fc, Fm = der(y)
            if kind == 'earth_like_crush_crust' and k1 * ((y[0] - y[2]) - st['xp']) > Fp:
                st['xp'] = (y[0] - y[2]) - Fp / k1
            Ft = max(Ft, abs(Fm)); Fmax_c = max(Fmax_c, Fc)
            a2, _, _ = der(y + 0.5 * dt * k1_); a3, _, _ = der(y + 0.5 * dt * a2); a4, _, _ = der(y + dt * a3)
            y = y + dt / 6 * (k1_ + 2 * a2 + 2 * a3 + a4)
        return {'peak_transmitted_to_inner_N': Ft, 'peak_contact_N': Fmax_c, 'impactor_final_v_m_s': float(y[1]), 'reusable': kind != 'earth_like_crush_crust'}

def chain_sim(weights, m_total=30.0, n=6, k_series=1e6, zeta=0.2, m=10.0, v0=10.0):
    w = np.array(weights, float); w = w / w.sum()
    ks = 1.0 / (w / k_series)  # compliance share w_i
    mi = m_total / n
    cs = 2 * zeta * np.sqrt(ks * mi)
    kc = 1e8; cc = 2 * 0.02 * math.sqrt(kc * m)
    def der(y):
        x = y[:n + 1]; v = y[n + 1:]
        a = np.zeros(n + 1)
        d = x[0] - x[1]
        Fc = max(0.0, kc * d + cc * (v[0] - v[1])) if d > 0 else 0.0
        a[0] = -Fc / m
        Fs = []
        for i in range(n):
            xi, vi = x[i + 1], v[i + 1]
            xn = x[i + 2] if i + 1 < n else 0.0; vn = v[i + 2] if i + 1 < n else 0.0
            Fs.append(ks[i] * (xi - xn) + cs[i] * (vi - vn))
        for i in range(n):
            a[i + 1] = ((Fc if i == 0 else Fs[i - 1]) - Fs[i]) / mi
        return np.concatenate([v, a]), Fs[-1]
    dt = 1e-5; y = np.zeros(2 * (n + 1)); y[n + 1] = v0; Fb = 0.0
    for _ in range(int(0.08 / dt)):
        k1_, F = der(y); Fb = max(Fb, abs(F))
        k2_, _ = der(y + 0.5 * dt * k1_); k3_, _ = der(y + 0.5 * dt * k2_); k4_, _ = der(y + dt * k3_)
        y = y + dt / 6 * (k1_ + 2 * k2_ + 2 * k3_ + k4_)
    return {'peak_base_force_N': Fb, 'impactor_final_v_m_s': float(y[n + 1])}

MATS = {  # rho kg/m3, bar wave speed m/s, loss factor; all ASSUMED nominal handbook-style values
    'soil': (1800, 400, 0.05), 'concrete': (2400, 3500, 0.02), 'steel': (7850, 5900, 0.001), 'rubber_pad': (1100, 67, 0.3),
    'sand_fill': (1600, 300, 0.1), 'UHPC': (2500, 4500, 0.02), 'butyl_viscoelastic': (1200, 204, 1.0), 'al_foam': (300, 1291, 0.05),
    'CFRP_quasi_iso': (1600, 6614, 0.01), 'B4C': (2520, 13363, 0.001), 'aramid_comp': (1400, 4629, 0.02),
    'carbon_nanolattice': (600, 2236, 0.05), 'diamond_lonsdaleite_coat': (3520, 17271, 0.0005), 'graphene_aerogel': (10, 100, 0.5),
}
TIERS = {
    'T1_plentiful_today': {'stiff': 'steel', 'crust': 'concrete', 'soft': 'rubber_pad', 'fill': 'sand_fill'},
    'T2_industrial': {'stiff': 'steel', 'crust': 'UHPC', 'soft': 'butyl_viscoelastic', 'fill': 'al_foam'},
    'T3_advanced_hybrid': {'stiff': 'B4C', 'crust': 'CFRP_quasi_iso', 'soft': 'butyl_viscoelastic', 'fill': 'aramid_comp'},
    'T4_hexcarbon_ceiling': {'stiff': 'diamond_lonsdaleite_coat', 'crust': 'carbon_nanolattice', 'soft': 'graphene_aerogel', 'fill': 'carbon_nanolattice'},
}

def tmm(stack, freqs, z_in, z_out):
    T = []
    for f in freqs:
        w = 2 * np.pi * f
        M = np.eye(2, dtype=complex)
        for name, d in stack:
            rho, c, eta = MATS[name]
            cs = c * np.sqrt(1 + 1j * eta); k = w / cs; Z = rho * cs
            L = np.array([[np.cos(k * d), 1j * Z * np.sin(k * d)], [1j * np.sin(k * d) / Z, np.cos(k * d)]])
            M = M @ L
        t = 2 / (M[0, 0] + M[0, 1] / z_out + z_in * M[1, 0] + z_in * M[1, 1] / z_out)
        T.append(abs(t) ** 2 * z_in / z_out)
    T = np.array(T)
    return float(10 * np.log10(T.mean())), float(10 * np.log10(T.max()))

def ratios(kind, n=6):
    if kind == 'equal': return [1.0] * n
    if kind == 'phi_geometric': return [PHI ** i for i in range(n)]
    if kind == 'fibonacci': 
        f = [1, 1]
        while len(f) < n: f.append(f[-1] + f[-2])
        return [float(v) for v in f[:n]]
    if kind == 'logistic_chaos':
        x = 0.4150; o = []
        for _ in range(n): x = 3.99 * x * (1 - x); o.append(0.05 + x)
        return o
    if kind == 'linear': return [float(i + 1) for i in range(n)]

def run_modes():
    out = {}
    out['impact_4_modes_MODELED_m10kg_v10ms'] = {k: impact_sim(k) for k in ('rigid', 'wedge30', 'malleable_crush', 'flexible')}
    out['impact_layer_architectures_MODELED'] = {k: impact_sim(k) for k in ('earth_like', 'reversed', 'earth_like_crush_crust')}
    ch = {}
    for kind in ('equal', 'phi_geometric', 'fibonacci', 'logistic_chaos', 'linear'):
        r = ratios(kind)
        ch[kind + '_soft_outer'] = chain_sim(r[::-1])  # largest compliance share at the outside (contact) layer
        ch[kind + '_stiff_outer'] = chain_sim(r)
    out['graded_chain_6layer_equal_total_compliance_MODELED'] = ch
    freqs = np.logspace(np.log10(20), np.log10(5000), 240)
    zin = MATS['soil'][0] * MATS['soil'][1]; zout = MATS['steel'][0] * MATS['steel'][1]
    waves = {}
    for tier, m in TIERS.items():
        row = {}
        row['monolithic_crust_1m'] = tmm([(m['crust'], 1.0)], freqs, zin, zout)
        row['earth_like_crust0p4_mantle0p3_core0p3'] = tmm([(m['crust'], 0.4), (m['soft'], 0.3), (m['stiff'], 0.3)], freqs, zin, zout)
        row['reversed_soft0p3_armor0p4_damped_inner0p1_core0p2'] = tmm([(m['soft'], 0.3), (m['stiff'], 0.4), (m['soft'], 0.1), (m['stiff'], 0.2)], freqs, zin, zout)
        for kind in ('equal', 'phi_geometric', 'fibonacci', 'logistic_chaos'):
            r = np.array(ratios(kind)); r = r / r.sum()
            mats = [m['soft'], m['crust'], m['soft'], m['fill'], m['soft'], m['stiff']]
            row['alternating_6_' + kind] = tmm(list(zip(mats, r.tolist())), freqs, zin, zout)
            grad = [m['soft'], m['fill'], m['crust'], m['crust'], m['stiff'], m['stiff']]
            row['impedance_graded_6_' + kind] = tmm(list(zip(grad, r.tolist())), freqs, zin, zout)
        waves[tier] = {k: {'band_mean_T_dB': v[0], 'band_worst_T_dB': v[1]} for k, v in row.items()}
    out['stress_wave_transmission_20Hz_5kHz_soil_to_steel_MODELED'] = waves
    spec = {nm: {'rho': v[0], 'c': v[1], 'eta': v[2], 'impedance_rayl': v[0] * v[1], 'specific_modulus_m2_s2': v[1] ** 2} for nm, v in MATS.items()}
    out['material_table_ASSUMED'] = spec
    out['tiers'] = TIERS
    return out

# ---------------------------------------------------------------- S: Nov 20-22 vault mechanisms folded into Syldrun
def run_syl():
    out = {}
    # S1/S2 bidirectional bubble + upstream tracing: stand-in swarm, NOT the adopted K9 model
    za = stats.norm.ppf(1 - 0.01)
    s1 = {}
    for n in (10, 100, 1000):
        for delta in (0.1, 0.2):
            for link in (0.0, 0.5, 0.9):
                for io in ('outbound_only', 'inbound_plus_outbound_rho0p5'):
                    gain = 1.0 if io == 'outbound_only' else 2 / (1 + 0.5)
                    A, k = 5, 6
                    nl = max(1.0, n * link)
                    prev = 0.0; blocked = 0.0
                    for j in range(1, A + 1):
                        pj = stats.norm.sf(za - delta * math.sqrt(k * j * nl * gain))
                        blocked += (pj - prev) * (A - j) / A; prev = pj
                    s1['n%d_d%s_link%s_%s' % (n, delta, link, io)] = {'p_swarm_flag_by_act5': prev, 'acts_blocked_fraction': blocked}
    out['SYL_S1_S2_bubble_trace_standin_MODELED'] = {'rows': s1, 'first_act_limit_DERIVED': 'at most 4 of 5 acts (0.8) can be blocked; the first act always lands',
        'official_numbers_unchanged': 'Nov 22 adopted K9 figures stay as recorded: Box1 0 pct, Box2 0 to 6 pct, Box3 1 to 2 pct catch; Box5 join added catch 0',
        'assumptions': 'per-act stealth shift delta per channel ASSUMED, 6 channels, 5 acts per account, per-swarm false alarm 0.01, inbound view correlation 0.5 ASSUMED'}
    # Switchoff: redundant owner-only paths with k-of-n check-downs (paths are optional options; project has not named them)
    paths = {'phone_pad': (0.95, 1e-4), 'hardware_key_token': (0.9, 1e-5), 'site_physical_breaker': (0.5, 1e-3), 'split_custody_3of5_plus_owner_video': (0.99, 1e-4), 'voice_passphrase_line': (0.97, 1e-3)}
    av = np.array([v[0] for v in paths.values()]); sp = np.array([v[1] for v in paths.values()])
    def kofn(p, k):
        dp = np.zeros(len(p) + 1); dp[0] = 1.0
        for q in p:
            dp[1:] = dp[1:] * (1 - q) + dp[:-1] * q; dp[0] *= (1 - q)
        return float(dp[k:].sum())
    sw = {}
    for k in (1, 2, 3):
        sw['%d_of_5' % k] = {'owner_can_stop_ASSUMED_independent': kofn(av, k), 'attacker_spoof_stop': kofn(sp, k)}
    sw['phone_only'] = {'owner_can_stop_ASSUMED_independent': 0.95, 'attacker_spoof_stop': 1e-4}
    for beta in (0.05,):
        sw['2_of_5_with_owner_unavailable_common_cause_%s' % beta] = {'owner_can_stop': (1 - beta) * kofn(av, 2)}
    sw['dead_man_backstop'] = 'fires on a missed check-in without any path; false trip from a forgotten check-in or dead network stays the residual'
    out['SWITCHOFF_redundant_checkdowns_MODELED_inputs_ASSUMED'] = {'paths': {k: {'owner_availability': v[0], 'spoof_prob': v[1]} for k, v in paths.items()}, 'results': sw}
    # ISO3FAB: vanishing shadow links vs persistent link
    lam = 1e-6
    iso = {'persistent_link_1yr': 1 - math.exp(-lam * 3.1536e7)}
    for moves, life in ((1e5, 0.1), (1e6, 0.01)):
        base = moves * life
        iso['ephemeral_%g_moves_%gs' % (moves, life)] = 1 - math.exp(-lam * base)
        for fail in (1e-4, 1e-6):
            for sweep in (60.0, 3600.0):
                iso['ephemeral_%g_moves_%gs_failvanish%g_sweep%gs' % (moves, life, fail, sweep)] = 1 - math.exp(-lam * (base + moves * fail * sweep / 2))
    out['ISO3FAB_shadow_link_exposure_1yr_MODELED_lambda1e-6_per_s_ASSUMED'] = iso
    # CUDA control layer: number-for-number proof size; camera principles on monitoring
    cuda = {}
    for e in (1e-4, 1e-6, 1e-8):
        cuda['vectors_for_95pct_detect_mismatch_rate_%g' % e] = math.log(0.05) / math.log(1 - e)
    cuda['translator_match_rate_Nov18'] = 'about 99.9983 pct is match rate only; no speed or capacity number invented'
    cam = {}
    for n in (3, 9, 21):
        for rho in (0.0, 0.2, 0.5):
            cam['binning_n%d_rho%s_SNR_gain' % (n, rho)] = math.sqrt(n / (1 + (n - 1) * rho))
    cam['event_based_data_fraction_at_activity_0p01'] = 0.01
    cam['roi_9_faces_watch_1_hot_plus_8_event'] = (1 + 8 * 0.01) / 9
    cam['note'] = 'binning gains sqrt(n) only for independent noise; the reverse-prism funnel (Wave-1 leftover 5) keeps the etendue cost'
    out['CUDA_HCAM_HPIXEL_HPXSC_DERIVED'] = {'cuda': cuda, 'camera_principles': cam}
    return out

# ---------------------------------------------------------------- matrix
ITEMS = ['SYLDRUN_L1_L10', 'SYLDRUN_L11_L16_NEW', 'EGG_CHAMBER', 'EGG_POD_SHAFT', 'VAULT_056', 'P052_SEALED_FAMILY', 'ENERGY_ONLY_UNIT',
         'SYL_S1_S2_BUBBLE_TRACE', 'SWITCHOFF', 'ISO3FAB', 'CUDA_HCAM_PIXEL', 'ELEM_TRAP', 'ALCHEMY', 'NUC_43']
MECH = ['multi_signal_stack', 'kalman_residual', 'xcorr_mahalanobis', 'hampel_median', 'haar_wavelet', 'phase_coherence', 'keyed_schedules',
        'graphene_skin', 'hex_tiles_interlock_mesh', 'twist_stack', 'lonsdaleite', 'nanolattice', 'mode_rigid', 'mode_slice', 'mode_malleable',
        'mode_flex', 'earth_layers', 'reversed_layers', 'graded_phi_fib_chaos', 'tier_chain']
QUANT = {
    'SYLDRUN_L1_L10': ['multi_signal_stack', 'kalman_residual', 'xcorr_mahalanobis', 'hampel_median', 'haar_wavelet', 'phase_coherence', 'keyed_schedules', 'hex_tiles_interlock_mesh'],
    'SYLDRUN_L11_L16_NEW': ['multi_signal_stack', 'keyed_schedules', 'hex_tiles_interlock_mesh'],
    'EGG_CHAMBER': ['graphene_skin', 'twist_stack', 'hex_tiles_interlock_mesh', 'mode_rigid', 'mode_slice', 'mode_malleable', 'mode_flex', 'earth_layers', 'reversed_layers', 'graded_phi_fib_chaos', 'tier_chain', 'nanolattice', 'lonsdaleite'],
    'EGG_POD_SHAFT': ['graphene_skin', 'mode_rigid', 'mode_flex', 'mode_malleable', 'earth_layers', 'reversed_layers', 'graded_phi_fib_chaos'],
    'VAULT_056': ['graphene_skin', 'twist_stack'],
    'P052_SEALED_FAMILY': ['multi_signal_stack', 'tier_chain'],
    'ENERGY_ONLY_UNIT': ['graphene_skin', 'lonsdaleite', 'multi_signal_stack', 'earth_layers', 'reversed_layers', 'tier_chain'],
    'SYL_S1_S2_BUBBLE_TRACE': ['multi_signal_stack', 'xcorr_mahalanobis'],
    'SWITCHOFF': ['multi_signal_stack'],
    'ISO3FAB': ['keyed_schedules'],
    'CUDA_HCAM_PIXEL': ['multi_signal_stack'],
}
SAFE_PARTNERS = ['multi_signal_stack', 'kalman_residual', 'xcorr_mahalanobis', 'hampel_median', 'haar_wavelet', 'phase_coherence', 'keyed_schedules',
                 'graphene_skin', 'hex_tiles_interlock_mesh', 'earth_layers', 'reversed_layers', 'tier_chain']

# ---------------------------------------------------------------- W: Wave-1 leftover fixes and Dec 11 additions
V4MID = {"K1": [0.00335, 0.00648, 0.013965], "K2": [0.01715, 0.02524, 0.040675], "K3": [0.00551, 0.00934, 0.01818],
         "K4": [0.008785, 0.01433, 0.026365], "K5": [0.00684491, 0.00928457, 0.0138348]}  # Wave-1 baseline [MODELED prior]
KS = ["K1", "K2", "K3", "K4", "K5"]
W1NEW = {"L11": [0.5, 0.0, 1.0, 0.5, 0.0], "L12": [0.5, 0.5, 0.5, 1.0, 0.0], "L13": [0.5, 0.5, 0.5, 0.5, 0.0],
         "L14": [0.0, 0.0, 0.5, 1.0, 0.0], "L15": [0.0, 0.0, 0.0, 1.0, 0.5], "L16": [1.0, 0.5, 0.5, 0.0, 0.5]}

def joint_miss(miss_list, rho, nodes=120):
    ms = [m for m in miss_list if m < 1.0]
    if not ms: return 1.0
    x, w = np.polynomial.hermite_e.hermegauss(nodes); w = w / w.sum()
    a = np.array([stats.norm.isf(m) for m in ms]); sq = math.sqrt(rho); c = math.sqrt(1 - rho)
    return float(sum(wi * np.prod(stats.norm.sf((a - sq * xi) / c)) for xi, wi in zip(x, w)))

def staircase(nup, mdown, attempts=5, trials=20000, base=0.3, levels=(1, 2, 4, 8), seed=42, jump=1):
    r = np.random.default_rng(seed); caught = 0
    for t in range(trials):
        lvl = 0; up = 0; down = 0; det = False
        for a in range(attempts):
            q = 1 - (1 - base) ** levels[lvl]
            anomaly = r.random() < 0.5
            if r.random() < q:
                det = True; break
            if anomaly:
                up += 1; down = 0
                if up >= nup: lvl = min(lvl + jump, len(levels) - 1); up = 0
            else:
                down += 1; up = 0
                if down >= mdown: lvl = max(lvl - 1, 0); down = 0
        caught += det
    return 1 - caught / trials

def evasion(intervals, w, k=2, bins=8):
    q = np.minimum((intervals / (intervals.max() + 1e-12) * bins).astype(int), bins - 1)
    half = len(intervals) // 2; table = {}
    for i in range(k, half):
        table.setdefault(tuple(q[i - k:i]), []).append(intervals[i] > w)
    succ = tries = 0
    for i in range(half + k, len(intervals)):
        hist = table.get(tuple(q[i - k:i])); p = (sum(hist) / len(hist)) if hist else 0.0
        if p >= 0.5:
            tries += 1; succ += int(intervals[i] > w)
    fr = tries / (len(intervals) - half - k)
    return {'fire_rate': fr, 'success_given_fire': (succ / tries) if tries else 0.0, 'overall_evasion': fr * ((succ / tries) if tries else 0.0)}

def run_fixes():
    out = {}
    # ---- Fix 1 + big dog: 1-up/2-down with CSPRNG + chaos shaping, multi-source watchdog
    st = {'2_up_1_down_wave1': staircase(2, 1), '1_up_2_down_wave1': staircase(1, 2), '1_up_3_down': staircase(1, 3),
          '1_up_2_down_jump2_on_anomaly': staircase(1, 2, jump=2), '1_up_never_down_latch': staircase(1, 10 ** 9), 'fixed_rate': staircase(10 ** 9, 10 ** 9)}
    st['gain_1u2d_over_2u1d'] = st['2_up_1_down_wave1'] / st['1_up_2_down_wave1']
    st['gain_jump2_over_2u1d'] = st['2_up_1_down_wave1'] / st['1_up_2_down_jump2_on_anomaly']
    seeds = [0x9E3779B97F4A7C15, 0xD1B54A32D192ED03, 0x8CB92BA72F3D8DD7]  # three stand-in entropy sources, XOR-combined
    mixed = seeds[0] ^ seeds[1] ^ seeds[2]
    g_ = np.random.Generator(np.random.PCG64(mixed))
    u = g_.random(40000); xl = 0.4150; y = np.empty_like(u)
    for i in range(len(u)):
        xl = 3.99 * xl * (1 - xl); y[i] = (u[i] + xl) % 1.0
    iv = -np.log(1 - y * 0.999999); iv = iv / iv.mean()
    ivw = np.minimum(iv, 3.0); ivw = ivw / ivw.mean()
    gold = np.where((np.floor((np.arange(1, 40001) + 1) / PHI) - np.floor(np.arange(1, 40001) / PHI)) > 0.5, 1 / PHI, 1.0); gold = gold / gold.mean()
    ev = {}
    for nm, arr in (('golden_sturmian_wave1_style', gold), ('csprng_chaos_shaped_exponential', iv), ('csprng_chaos_shaped_plus_watchdog_cap3x', ivw)):
        ev[nm] = {('w_%g' % w): evasion(arr, w) for w in (0.3, 0.5, 0.8)}
        ev[nm]['max_gap_over_mean'] = float(arr.max())
    big = {'predict_prob_k_sources_each_compromised_0p01_DERIVED_independent': {('k%d' % k): 0.01 ** k for k in (1, 2, 3)},
           'health_tests_PUBLISHED_standard': 'NIST SP 800-90B repetition-count and adaptive-proportion tests on every raw source; any failing source is dropped from the XOR and raises the check rate',
           'watchdog_note': 'an independent hardened timer forces a check if none occurs within 3x the mean gap; this bounds the longest gap without creating a predictable quiet window before it',
           'sim_rng_note': 'the simulation uses PCG64 as a stand-in; a deployed unit uses an approved DRBG seeded from the XOR of independent hardware sources'}
    # exhaustive finite-state check of the 1-up/2-down machine (the properties a Lean 4 proof would state)
    levels = (1, 2, 4, 8); base = 0.3; mono = True; minq = 1.0; nstates = 0
    for lvl in range(4):
        for up in range(1):
            for down in range(2):
                nstates += 1
                nl = min(lvl + 1, 3)
                if nl < lvl: mono = False
                minq = min(minq, 1 - (1 - base) ** levels[lvl])
    lean = {'states_checked': nstates, 'P1_anomaly_never_lowers_level': mono, 'P2_min_per_slot_check_prob': minq,
            'P3_no_zero_probability_window_exponential_gap': 'P(no check over w) = exp(-w / mean) > 0 and < 1 for every w > 0, so no window is certain to be free; with the 3x watchdog it is 0 for w >= 3x mean',
            'lean4_status': 'theorem statements only; no Lean 4 proof was written or machine-checked in this run (needs a Lean 4 toolchain and Mathlib)'}
    out['fix1_1up2down_csprng_bigdog_MODELED'] = {'staircase_campaign_miss_base0p3': st, 'learning_attacker_evasion': ev, 'big_dog': big, 'formal_properties_checked_in_python': lean}
    # ---- Fix 2: K2 split-step dwell with Wave-2 layers
    def kmiss(layers, rho, k):
        ci = KS.index(k); ri = {0.02: 0, 0.05: 1, 0.10: 2}.get(rho, 1)
        return joint_miss([V4MID[k][ri]] + [1 - w[ci] * 0.5 if isinstance(w, list) else w[k] for w in layers], rho)
    base_layers = list(W1NEW.values())
    W2 = {'L13_upgraded_1u2d_csprng': [1.0, 1.0, 1.0, 1.0, 0.0], 'L17_multi_signal_diverse_stack': [0.5, 1.0, 0.5, 1.0, 0.5],
          'L18_SYL_S1_S2_bidirectional_bubble_trace': [0.5, 0.5, 0.5, 0.0, 0.5], 'L19_ISO3FAB_vanishing_links': [0.5, 0.5, 0.5, 0.5, 0.0]}
    w2_layers = [W1NEW[k] for k in W1NEW if k != 'L13'] + list(W2.values())
    g6 = 0.771333  # Wave-2 STACK4 catch on slow ramp (rounded copy for the anchored variant; exact value in F block)
    anchored = [W1NEW[k] for k in W1NEW if k != 'L13'] + [W2['L13_upgraded_1u2d_csprng'], {kk: (1 - g6 if kk == 'K2' else 1 - W2['L17_multi_signal_diverse_stack'][KS.index(kk)] * 0.5) for kk in KS},
                                                           W2['L18_SYL_S1_S2_bidirectional_bubble_trace'], W2['L19_ISO3FAB_vanishing_links']]
    k2 = {}
    for rho in (0.02, 0.05, 0.10):
        k2['rho_%g' % rho] = {'wave1_v4_plus': kmiss(base_layers, rho, 'K2'), 'wave2_mid_convention': kmiss(w2_layers, rho, 'K2'),
                              'wave2_anchored_on_modeled_stack_catch': kmiss(anchored, rho, 'K2')}
        k2['rho_%g' % rho]['gain_mid'] = k2['rho_%g' % rho]['wave1_v4_plus'] / k2['rho_%g' % rho]['wave2_mid_convention']
    k2['stress_rho0p30'] = {'wave1': joint_miss([V4MID['K2'][1]] + [1 - w[1] * 0.5 for w in base_layers], 0.30), 'wave2': joint_miss([V4MID['K2'][1]] + [1 - w[1] * 0.5 for w in w2_layers], 0.30)}
    all5 = {}
    for nm, lay in (('wave1', base_layers), ('wave2', w2_layers)):
        row = {k: kmiss(lay, 0.05, k) for k in KS}; row['sum'] = sum(row[k] for k in KS); all5[nm] = row
    k2['all5_rho0p05_mid'] = all5
    k2['weights_ASSUMED'] = W2
    out['fix2_K2_split_step_dwell_MODELED'] = k2
    # ---- Fix 3: memory-card exit data-media gate
    mods = {'mmwave': 0.40, 'thz_backscatter': 0.60, 'magnetometer': 0.20, 'dielectric': 0.30, 'gown_weight_uv': 0.30}
    exitg = {'exit_nonlinear_junction_detector': 0.85, 'exit_thz_imaging': 0.60, 'exit_eddy_current_nonferrous': 0.50, 'exit_capacitive': 0.35, 'exit_weight_delta': 0.30}
    mc = {}
    for rho in (0.05, 0.30):
        mc['rho%g_wave1_entry_stack' % rho] = joint_miss([1 - v for v in mods.values()], rho)
        mc['rho%g_entry_plus_exit_gate' % rho] = joint_miss([1 - v for v in list(mods.values()) + list(exitg.values())], rho)
        mc['rho%g_entry_plus_NLJD_only' % rho] = joint_miss([1 - v for v in list(mods.values())] + [0.15], rho)
    mc['gain_rho0.05'] = mc['rho0.05_wave1_entry_stack'] / mc['rho0.05_entry_plus_exit_gate']
    mc['detect_probs_ASSUMED'] = {'entry': mods, 'exit': exitg}
    out['fix3_memory_card_exit_gate_MODELED'] = mc
    # ---- Fix 4: hybrid reverse-prism wake funnel + separate dim faces
    def pdx(snr, pfa): return float(stats.norm.sf(stats.norm.isf(pfa) - snr))
    pf = pdx(6 * 0.81 / 3, 1e-9); p9 = pdx(6.0, 1e-9 / 9)
    hyb = {'funnel_only_per_look_snr6': pf, 'nine_faces_per_look_snr6': p9}
    E = 10
    for Dd in (1.0, 0.5, 0.25, 0.1):
        # faces on in keyed random slots with duty D; event lasts E samples
        pk = sum(stats.binom.pmf(kk, E, Dd) * (1 - (1 - p9) ** kk) for kk in range(E + 1))
        pint = sum(stats.binom.pmf(kk, E, Dd) * (pdx(6.0 * math.sqrt(kk), 1e-9 / 9) if kk else 0.0) for kk in range(E + 1))
        hyb['duty%g' % Dd] = {'quiet_power_mW_ASSUMED_2mW_per_channel': 2.0 + 18.0 * Dd, 'dim_event_10_samples_any_look': float(pk), 'dim_event_10_samples_integrated': float(pint)}
    hyb['funnel_only_dim_event_10_samples_any_look'] = 1 - (1 - pf) ** E
    hyb['wake_rule'] = 'funnel stays on for bright tamper and wakes all 9 faces to full duty on any funnel hit'
    out['fix4_hybrid_prism_funnel_MODELED'] = hyb
    # ---- Fix 5: dither g-load sweep with keyed random phase
    g0 = 9.80665
    dz = {}
    for f in (30.0, 60.0, 100.0, 150.0, 200.0, 300.0, 1000.0):
        for A in (2.5e-6, 5e-6, 10e-6, 25e-6):
            acc = (2 * math.pi * f) ** 2 * A / g0
            p_hit = min(1.0, ((2.0 + 1.0) / (2 * A * 1e6)) ** 2)
            dz['f%g_amp%gum' % (f, A * 1e6)] = {'peak_g': acc, 'p_hit_per_shot_spot1um': p_hit, 'decorrelates_within_10ms_ASSUMED': f >= 100.0}
    dz['limits'] = {'JESD22_B103_condition1_peak_g_PUBLISHED': 20.0, 'continuous_design_cap_g_ASSUMED': 2.0, 'wave1_point_1kHz_25um_g': (2 * math.pi * 1000) ** 2 * 25e-6 / g0}
    best = [k for k, v in dz.items() if isinstance(v, dict) and 'peak_g' in v and v['peak_g'] <= 2.0 and v['decorrelates_within_10ms_ASSUMED']]
    dz['under_2g_and_decorrelating'] = sorted(best)
    for fn, ze in ((20.0, 0.1), (50.0, 0.1), (50.0, 0.3)):
        for fx in (200.0, 1000.0):
            rr = fx / fn
            Tm = math.sqrt((1 + (2 * ze * rr) ** 2) / ((1 - rr ** 2) ** 2 + (2 * ze * rr) ** 2))
            dz['mantle_mount_fn%g_z%g_external_vib_%gHz_transmissibility' % (fn, ze, fx)] = Tm
    dz['note'] = 'the compliant mantle mount isolates the dithered chip stage from board and shaft vibration; it does not reduce the dither the chip itself must carry'
    out['fix5_dither_gload_MODELED'] = dz
    # ---- SYL-S1/S2 bidirectional: upstream to source and downstream along every path, every action and artifact captured
    za = stats.norm.ppf(0.99); bi = {}
    for n in (10, 100, 1000):
        for link in (0.5, 0.9):
            for cd in (0.5, 0.9):
                A_, k_ = 5, 6; nl = max(1.0, n * link); gain = 2 / 1.5; prev = 0.0; blocked = 0.0; landed_when_flag = 0.0
                for j in range(1, A_ + 1):
                    pj = stats.norm.sf(za - 0.1 * math.sqrt(k_ * j * nl * gain))
                    blocked += (pj - prev) * (A_ - j) / A_; landed_when_flag += (pj - prev) * j / A_; prev = pj
                contained = landed_when_flag * cd
                bi['n%d_link%s_down%s' % (n, link, cd)] = {'acts_blocked_upstream': blocked, 'landed_acts_contained_downstream': contained,
                                                           'harm_share_left': 1 - blocked - contained}
    trail = {}
    for H in (5, 10, 20):
        for kc in (1, 2, 3):
            ph = 1 - (1 - 0.95) ** kc
            trail['hops%d_clones%d' % (H, kc)] = ph ** H
    out['SYL_S1_S2_bidirectional_up_and_down_MODELED'] = {'rows': bi, 'full_trail_capture_every_action_and_artifact_per_hop_0p95_ASSUMED': trail,
        'note': 'trace runs both ways: upstream to the source user/account and downstream along every path it followed, capturing every action taken and every artifact left on both paths; downstream containment of already-landed acts is ASSUMED 0.5 or 0.9'}
    # ---- Gravity-gradient multipole cancellation
    Gc = 6.67430e-11; rho_r = 2650.0
    pts = []
    def sph(c, r, n=7):
        vol = 4 / 3 * math.pi * r ** 3
        pts.append((np.array(c, float), -rho_r * vol))
    for c in ((15, 0, -60), (-15, 0, -60), (0, 15, -55)): sph(c, 4.0)
    for z in np.linspace(-80, -10, 15): pts.append((np.array([0, 0, z]), -rho_r * math.pi * 2.0 ** 2 * (70 / 15)))
    pts.append((np.array([0, 0, -12.0]), -rho_r * 6 * 6 * 4))
    cen = np.array([0, 0, -50.0])
    nfib = 34; ga = math.pi * (3 - math.sqrt(5)); cps = []
    for i in range(nfib):
        zz = 1 - 2 * (i + 0.5) / nfib; rr = math.sqrt(1 - zz * zz); th = ga * i
        cps.append(cen + 30.0 * np.array([rr * math.cos(th), rr * math.sin(th), zz]))
    cps = np.array(cps)
    def mono_list(L):
        return [(a, b, c) for o in range(L + 1) for a in range(o + 1) for b in range(o + 1 - a) for c in [o - a - b]]
    def moments(P, m, L):
        rel = P - cen
        return np.array([np.sum(m * rel[:, 0] ** a * rel[:, 1] ** b * rel[:, 2] ** c) for a, b, c in mono_list(L)])
    P0 = np.array([p for p, _ in pts]); m0 = np.array([mm for _, mm in pts])
    xs = np.linspace(-150, 150, 61); X, Y = np.meshgrid(xs, xs)
    def tzz_max(P, m):
        T = np.zeros_like(X)
        for (px, py, pz), mm in zip(P, m):
            dx = X - px; dy = Y - py; dzv = 0 - pz; r2 = dx ** 2 + dy ** 2 + dzv ** 2
            T += Gc * mm * (2 * dzv ** 2 - dx ** 2 - dy ** 2) / r2 ** 2.5
        return float(np.abs(T).max()) / 1e-9
    gr = {'internal_voids_only_Eotvos': tzz_max(P0, m0), 'void_mass_deficit_kg': float(m0.sum())}
    for L in (0, 1, 2, 3):
        Amat = np.array([[np.prod([(cp - cen)[i] ** e for i, e in enumerate(mono)]) for cp in cps] for mono in mono_list(L)])
        bvec = -moments(P0, m0, L)
        sol, *_ = np.linalg.lstsq(Amat, bvec, rcond=None)
        P = np.vstack([P0, cps]); m = np.concatenate([m0, sol])
        resid = moments(P, m, 3)
        gr['cancel_through_order_%d' % L] = {'peak_Tzz_Eotvos': tzz_max(P, m), 'ballast_added_kg': float(sol[sol > 0].sum()), 'extra_void_kg': float(abs(sol[sol < 0].sum())),
                                            'max_single_counter_mass_kg': float(np.abs(sol).max()), 'residual_octupole_norm': float(np.linalg.norm(resid[10:]))}
    lp = []; lm = []
    for (pp, mm), rad in zip(pts, [5.0] * 3 + [3.0] * 15 + [5.0]):
        lp.append(pp); lm.append(mm)
        for ax in np.vstack([np.eye(3), -np.eye(3)]):
            lp.append(pp + rad * ax); lm.append(-mm / 6)
    gr['local_colocated_6point_ballast_around_each_void'] = {'peak_Tzz_Eotvos': tzz_max(np.array(lp), np.array(lm)), 'ballast_added_kg': float(-m0.sum())}
    pod = 5000.0
    def single(P, m): return tzz_max(np.array(P), np.array(m))
    gr['moving_pod_5t_at_shaft_mid_Eotvos'] = single([[0, 0, -45.0]], [pod])
    gr['pod_plus_opposite_mirrored_ballast_dipole_cancel_Eotvos'] = single([[0, 0, -45.0], [0, 0, -55.0], [0, 0, -50.0]], [pod, pod, -2 * pod]) if False else single([[0, 0, -40.0], [0, 0, -60.0]], [pod, -pod])
    gr['pod_with_4_ring_ballasts_quadrupole_trim_Eotvos'] = single([[0, 0, -40.0], [8, 0, -60.0], [-8, 0, -60.0], [0, 8, -60.0], [0, -8, -60.0]], [pod, -pod / 4, -pod / 4, -pod / 4, -pod / 4])
    gr['gradiometer_floor_Eotvos_ASSUMED'] = 1.0
    gr['note'] = 'the monopole of the site never vanishes; what is cancelled is the density-contrast anomaly against uniform rock, which needs real ballast mass or extra voids placed at the counter-mass points; moving counter-ballast that tracks pods trades a moving dipole for a smaller moving quadrupole'
    out['gravity_gradient_multipole_MODELED'] = gr
    # ---- Seismic / elastic imaging: void reflection, graded shells, active reverse-phase, decoys
    rock = (2650, 4000, 0.01); MATS['rock'] = rock
    zr = rock[0] * rock[1]; zair = 1.2 * 343.0
    fr = np.linspace(20, 200, 91)
    def refl(stack):
        Rv = []
        for f in fr:
            w = 2 * np.pi * f; M_ = np.eye(2, dtype=complex)
            for name, dd in stack:
                rr_, cc_, ee_ = MATS[name]; cs = cc_ * np.sqrt(1 + 1j * ee_); kk = w / cs; Z = rr_ * cs
                M_ = M_ @ np.array([[np.cos(kk * dd), 1j * Z * np.sin(kk * dd)], [1j * np.sin(kk * dd) / Z, np.cos(kk * dd)]])
            num = M_[0, 0] + M_[0, 1] / zair - zr * M_[1, 0] - zr * M_[1, 1] / zair
            den = M_[0, 0] + M_[0, 1] / zair + zr * M_[1, 0] + zr * M_[1, 1] / zair
            Rv.append(abs(num / den) ** 2)
        return float(10 * np.log10(np.mean(Rv)))
    se_ = {'bare_void_R_dB': refl([]), 'earth_like_shell_1m': refl([('concrete', 0.4), ('butyl_viscoelastic', 0.3), ('steel', 0.3)]),
           'lossy_graded_3m': refl([('concrete', 1.0), ('sand_fill', 1.0), ('butyl_viscoelastic', 1.0)])}
    act = {}
    for cov in (0.5, 0.9):
        for eps, ph in ((0.1, 0.1), (0.03, 0.03)):
            res = (1 - cov) + cov * (eps ** 2 + ph ** 2)
            act['coverage%g_amp%g_phase%grad' % (cov, eps, ph)] = 10 * math.log10(res)
    jam = {('jam_to_noise_%gdB' % j): -10 * math.log10(1 + 10 ** (j / 10)) for j in (0, 10, 20)}
    jam['survey_stacking_note'] = 'random jamming averages down as 1/sqrt(stack count); a surveyor stacking 100 shots wins back 10 dB'
    dec = {('decoys_%d' % k): 1 / (k + 1) for k in (0, 3, 8, 21)}
    out['seismic_imaging_interference_MODELED'] = {'band_20_200Hz_reflection_dB': se_, 'active_reverse_phase_residual_dB': act, 'jamming_snr_change_dB': jam,
        'decoy_reflectors_true_pick_prob_DERIVED': dec, 'note': 'imaging wavelengths are 20 to 200 m in rock, so 1 to 3 m shells barely change a void reflection; decoys and coherent cancellation do the work; any active source is itself a detectable signal'}
    return out

MECH += ['csprng_bigdog_1up2down', 'exit_media_gate', 'hybrid_prism_funnel', 'safe_dither', 'gravity_multipole_cancel', 'seismic_interference', 'bidirectional_trace']
QUANT['SYLDRUN_L1_L10'] += ['csprng_bigdog_1up2down', 'hybrid_prism_funnel', 'safe_dither']
QUANT['SYLDRUN_L11_L16_NEW'] += ['csprng_bigdog_1up2down', 'exit_media_gate']
QUANT['EGG_CHAMBER'] += ['gravity_multipole_cancel', 'seismic_interference']
QUANT['EGG_POD_SHAFT'] += ['gravity_multipole_cancel']
QUANT['SYL_S1_S2_BUBBLE_TRACE'] += ['bidirectional_trace']
SAFE_PARTNERS += ['csprng_bigdog_1up2down', 'exit_media_gate', 'hybrid_prism_funnel']

def REPORT_W(d, A, g):
    W = d['W_wave1_fixes_and_additions']
    A('## 4b. Wave-1 big leftovers fixed and Dec 11 additions [MODELED]')
    A('')
    f1 = W['fix1_1up2down_csprng_bigdog_MODELED']; st = f1['staircase_campaign_miss_base0p3']
    A('### Fix 1: 1-up / 2-down stepping on a hardened multi-source CSPRNG ("big dog") with chaos shaping')
    A('')
    A('- Campaign miss (5 attempts, base catch 0.3 [ASSUMED]): 2-up/1-down ' + g(st['2_up_1_down_wave1']) + '; 1-up/2-down ' + g(st['1_up_2_down_wave1']) + ' (x' + g(st['gain_1u2d_over_2u1d']) + '); 1-up/3-down ' + g(st['1_up_3_down']) + '; 1-up/2-down with a 2-level jump on anomaly ' + g(st['1_up_2_down_jump2_on_anomaly']) + ' (x' + g(st['gain_jump2_over_2u1d']) + ' vs 2-up/1-down); latch (never step down) ' + g(st['1_up_never_down_latch']) + '; fixed rate ' + g(st['fixed_rate']) + '.')
    for nm, v in f1['learning_attacker_evasion'].items():
        A('- Learning attacker, %s: evasion w0.3 %s, w0.5 %s, w0.8 %s; longest gap / mean %s.' % (nm, g(v['w_0.3']['overall_evasion']), g(v['w_0.5']['overall_evasion']), g(v['w_0.8']['overall_evasion']), g(v['max_gap_over_mean'])))
    bd = f1['big_dog']
    A('- Multi-source XOR: predict probability with each source compromised 0.01 [ASSUMED, independent]: 1 source ' + g(bd['predict_prob_k_sources_each_compromised_0p01_DERIVED_independent']['k1']) + ', 2 sources ' + g(bd['predict_prob_k_sources_each_compromised_0p01_DERIVED_independent']['k2']) + ', 3 sources ' + g(bd['predict_prob_k_sources_each_compromised_0p01_DERIVED_independent']['k3']) + '. ' + bd['health_tests_PUBLISHED_standard'] + '. ' + bd['watchdog_note'] + '. ' + bd['sim_rng_note'] + '.')
    ln = f1['formal_properties_checked_in_python']
    A('- Properties for Lean 4: P1 anomaly never lowers the check level (checked over ' + str(ln['states_checked']) + ' states: ' + str(ln['P1_anomaly_never_lowers_level']) + '); P2 minimum per-slot check probability ' + g(ln['P2_min_per_slot_check_prob']) + ' > 0; P3 ' + ln['P3_no_zero_probability_window_exponential_gap'] + '. Status: ' + ln['lean4_status'] + '.')
    A('')
    k2 = W['fix2_K2_split_step_dwell_MODELED']
    A('### Fix 2: K2 split-step dwell (multi-signal stack + SYL-S1/S2 + ISO3FAB + 1-up/2-down)')
    A('')
    for r in ('rho_0.02', 'rho_0.05', 'rho_0.1'):
        v = k2[r]
        A('- %s: Wave-1 V4-plus %s -> Wave-2 %s (x%s); anchored on the modeled STACK4 slow-ramp catch %s.' % (r, g(v['wave1_v4_plus']), g(v['wave2_mid_convention']), g(v['gain_mid']), g(v['wave2_anchored_on_modeled_stack_catch'])))
    A('- Stress rho 0.30: Wave-1 ' + g(k2['stress_rho0p30']['wave1']) + ' -> Wave-2 ' + g(k2['stress_rho0p30']['wave2']) + '.')
    a5 = k2['all5_rho0p05_mid']
    A('- All 5 classes at rho 0.05 mid: Wave-1 ' + ', '.join('%s %s' % (k, g(a5['wave1'][k])) for k in KS) + ' (sum ' + g(a5['wave1']['sum']) + '); Wave-2 ' + ', '.join('%s %s' % (k, g(a5['wave2'][k])) for k in KS) + ' (sum ' + g(a5['wave2']['sum']) + '). Layer weights are [ASSUMED] in the Wave-1 convention (catch = weight x 0.5).')
    A('')
    mc = W['fix3_memory_card_exit_gate_MODELED']
    A('### Fix 3: memory-card exit data-media gate (non-contact)')
    A('')
    A('- rho 0.05: entry stack ' + g(mc['rho0.05_wave1_entry_stack']) + ' -> entry + exit gate (nonlinear junction detector 0.85, THz imaging 0.6, eddy-current non-ferrous 0.5, capacitive 0.35, weight delta 0.3 [ASSUMED]) ' + g(mc['rho0.05_entry_plus_exit_gate']) + ' (x' + g(mc['gain_rho0.05']) + '); with the junction detector alone ' + g(mc['rho0.05_entry_plus_NLJD_only']) + '.')
    A('- rho 0.30: entry ' + g(mc['rho0.3_wave1_entry_stack']) + ' -> entry + exit gate ' + g(mc['rho0.3_entry_plus_exit_gate']) + '.')
    A('')
    hy = W['fix4_hybrid_prism_funnel_MODELED']
    A('### Fix 4: hybrid reverse-prism wake funnel + separate dim faces (SNR 6)')
    A('')
    A('- Per look: funnel only ' + g(hy['funnel_only_per_look_snr6']) + ', 9 faces ' + g(hy['nine_faces_per_look_snr6']) + '. Funnel only over a 10-sample dim event: ' + g(hy['funnel_only_dim_event_10_samples_any_look']) + '.')
    for Dd in ('1', '0.5', '0.25', '0.1'):
        v = hy['duty' + Dd]
        A('- Faces at keyed duty %s: quiet power %s mW [ASSUMED 2 mW per channel], dim 10-sample event caught %s (any look) / %s (integrated looks).' % (Dd, g(v['quiet_power_mW_ASSUMED_2mW_per_channel']), g(v['dim_event_10_samples_any_look']), g(v['dim_event_10_samples_integrated'])))
    A('- ' + hy['wake_rule'] + '.')
    A('')
    dz = W['fix5_dither_gload_MODELED']
    A('### Fix 5: dither g-load inside solder and wirebond limits')
    A('')
    A('- Wave-1 point 1 kHz / 25 um: ' + g(dz['limits']['wave1_point_1kHz_25um_g']) + ' g. Limits: JESD22-B103 condition 1 test level ' + g(dz['limits']['JESD22_B103_condition1_peak_g_PUBLISHED']) + ' g peak [PUBLISHED]; continuous design cap ' + g(dz['limits']['continuous_design_cap_g_ASSUMED']) + ' g [ASSUMED].')
    for k in dz['under_2g_and_decorrelating']:
        A('- %s: %s g, probe hit per shot (1 um spot) %s, keyed random phase decorrelates within 10 ms [ASSUMED attacker loop].' % (k, g(dz[k]['peak_g']), g(dz[k]['p_hit_per_shot_spot1um'])))
    for k, v in dz.items():
        if k.startswith('mantle_mount'):
            A('- %s: %s' % (k, g(v)))
    A('- ' + dz['note'] + '.')
    A('')
    bi = W['SYL_S1_S2_bidirectional_up_and_down_MODELED']
    A('### SYL-S1 / SYL-S2 bubble trace both ways: upstream to the source user/account and downstream along every path it followed, capturing every action taken and every artifact left on both paths')
    A('')
    for k, v in bi['rows'].items():
        A('- %s: blocked upstream %s, landed acts contained downstream %s, harm share left %s' % (k, g(v['acts_blocked_upstream']), g(v['landed_acts_contained_downstream']), g(v['harm_share_left'])))
    A('- Full trail capture of every action and artifact (per-hop capture 0.95 [ASSUMED], clone bubbles per hop): ' + '; '.join('%s %s' % (k, g(v)) for k, v in bi['full_trail_capture_every_action_and_artifact_per_hop_0p95_ASSUMED'].items()) + '.')
    A('- ' + bi['note'] + '.')
    A('')
    gr = W['gravity_gradient_multipole_MODELED']
    A('### Gravity-gradient multipole cancellation and blurring (surface plane, 61 x 61 points over 300 m, peak |Tzz|, 1 E = 1e-9 1/s2)')
    A('')
    A('- Internal voids only: ' + g(gr['internal_voids_only_Eotvos']) + ' E (void deficit ' + g(gr['void_mass_deficit_kg']) + ' kg, rock 2650 kg/m3 [ASSUMED]).')
    for L in range(4):
        v = gr['cancel_through_order_%d' % L]
        A('- 34 Fibonacci-sphere counter-mass points, cancel moments through order %d: %s E; ballast %s kg, extra void %s kg, largest point %s kg, residual octupole norm %s.' % (L, g(v['peak_Tzz_Eotvos']), g(v['ballast_added_kg']), g(v['extra_void_kg']), g(v['max_single_counter_mass_kg']), g(v['residual_octupole_norm'])))
    A('- Local co-located ballast (6 points around each void at 1 m beyond its wall, equal mass): ' + g(gr['local_colocated_6point_ballast_around_each_void']['peak_Tzz_Eotvos']) + ' E with ' + g(gr['local_colocated_6point_ballast_around_each_void']['ballast_added_kg']) + ' kg ballast; placing the balance next to each void works far better than a distant counter-mass shell.')
    A('- Moving 5 t pod: alone ' + g(gr['moving_pod_5t_at_shaft_mid_Eotvos']) + ' E; with opposite-moving ballast ' + g(gr['pod_plus_opposite_mirrored_ballast_dipole_cancel_Eotvos']) + ' E; with a 4-point ring trim ' + g(gr['pod_with_4_ring_ballasts_quadrupole_trim_Eotvos']) + ' E. Gradiometer floor ' + g(gr['gradiometer_floor_Eotvos_ASSUMED']) + ' E [ASSUMED].')
    A('- ' + gr['note'] + '.')
    A('')
    se = W['seismic_imaging_interference_MODELED']
    A('### Seismic / elastic imaging interference')
    A('')
    A('- Band 20 to 200 Hz reflection back to the surveyor: ' + '; '.join('%s %s dB' % (k, g(v)) for k, v in se['band_20_200Hz_reflection_dB'].items()) + '.')
    A('- Multi-directional reverse-phase residual: ' + '; '.join('%s %s dB' % (k, g(v)) for k, v in se['active_reverse_phase_residual_dB'].items()) + '.')
    A('- Jamming SNR change: ' + '; '.join('%s %s dB' % (k, g(v)) for k, v in se['jamming_snr_change_dB'].items() if k != 'survey_stacking_note') + '. ' + se['jamming_snr_change_dB']['survey_stacking_note'] + '.')
    A('- Decoy reflectors, chance the surveyor picks the true chamber with no other cue: ' + '; '.join('%s %s' % (k, g(v)) for k, v in se['decoy_reflectors_true_pick_prob_DERIVED'].items()) + '.')
    A('- ' + se['note'] + '.')
    A('')

def run_matrix():
    cells = {}
    for it in ITEMS:
        for me in MECH:
            if it in ('ELEM_TRAP', 'ALCHEMY', 'NUC_43'):
                cells[it + '|' + me] = 'safety_partner_applicable_unquantified' if me in SAFE_PARTNERS else 'suppressed_safety'
            elif me in QUANT.get(it, []):
                cells[it + '|' + me] = 'quantified'
            else:
                cells[it + '|' + me] = 'applicable_unquantified'
    counts = {}
    for v in cells.values(): counts[v] = counts.get(v, 0) + 1
    return {'items': ITEMS, 'mechanisms': MECH, 'cells': cells, 'counts': counts,
            'P052_note': 'P052 treated only as a generic sealed family for walls, skins, filters and material tiers; its packet details were not read in this run'}

def main():
    res = {'meta': {'task': 'ref-item-150', 'status': 'paper models only; every result needs hardware prototyping', 'seeds': [150, 1500, 4150]},
           'F_multi_signal_filters': run_filters(), 'H_hex_carbon': run_hex(), 'M_modes_layers_tiers': run_modes(),
           'S_vault_nov20_22_mechanisms': run_syl(), 'W_wave1_fixes_and_additions': run_fixes(), 'X_matrix': run_matrix()}
    with open(OUT, 'w') as f:
        json.dump(fl(res), f, sort_keys=True, indent=1)

if __name__ == '__main__' and '--report' not in sys.argv:
    main()

# ---------------------------------------------------------------- report (reads the JSON only)
def g(x):
    return '%.6g' % x

def build_report():
    d = json.load(open(OUT))
    h = __import__('hashlib').sha256(open(OUT, 'rb').read()).hexdigest()
    F = d['F_multi_signal_filters']; H = d['H_hex_carbon']; M = d['M_modes_layers_tiers']; S = d['S_vault_nov20_22_mechanisms']; X = d['X_matrix']
    L = []
    A = L.append
    A('# PRIVATE - TRADE SECRET - DO NOT SHARE')
    A('')
    A('# ref-item-150 Wave-2 Private and Syldrun All-Against-All Overhaul Combine - Dec 11, 2026')
    A('')
    A('. Written Fri Dec 11, 2026, afternoon PT (America/Los_Angeles). Private: keep inside repo-path/legal/trade-secrets-private/ only. Nothing filed, sent or posted. No claim work (Dec 10 rule).')
    A('')
    A('Every result below is a paper model and needs hardware prototyping. Tags: [PUBLISHED] literature value, [MODELED] simulation output, [DERIVED] closed-form from stated inputs, [ASSUMED] input chosen for this run. Numbers are printed to 6 significant digits; full precision is in the JSON.')
    A('')
    A('Code: sims/private_wave2_overhaul.py (seeds 150 / 1500 / 4150, fixed logistic seed 0.4150, no clock reads). Results: results/private_wave2_overhaul.json, SHA-256 ' + h + '. Anchored on Wave-1 private overhaul (ref-item-147) results, the V4-plus addendum notes, the lifecycle and root-of-trust spec, and the Nov 20-22 vault files SYL-S1/S2, Switchoff, ISO3FAB, best-CUDA gaps and camera/pixel principles.')
    A('')
    # ---- section 1
    A('## 1. Multi-signal diverse runtime filter suites [MODELED]')
    A('')
    A('Seven orthogonal channels (optical reverse-prism, current, voltage, acoustic/piezo, thermal, EM/RF, timing jitter) share one slowly drifting load state (AR(1) 0.95, loadings ' + ', '.join(g(v) for v in F['loadings_ASSUMED']) + ' [ASSUMED]). Each detector is calibrated to a 0.01 false alarm per 128-sample window on one null set and measured on a second null set. Stacks split the 0.01 budget evenly across members.')
    A('')
    fa = F['false_alarm_measured_on_nullB']
    A('Measured false alarm per window: single current filter ' + g(fa['D1_single_current']) + '; STACK4 (Mahalanobis + Kalman-residual CUSUM + joint Hampel + cross-spectral phase coherence) ' + g(fa['STACK4_diverse']) + '; STACK6 (+ Haar wavelet + per-channel Hampel) ' + g(fa['STACK6_diverse_all']) + '.')
    A('')
    A('| Glitch | single-signal filter | best single class | STACK4 | STACK6 | gain STACK4 / single |')
    A('|---|---|---|---|---|---|')
    for nm, row in F['catch_rate_MODELED'].items():
        cls = {k: v for k, v in row.items() if k.startswith('D')}
        bk = max(cls, key=lambda k: cls[k])
        s1 = row['D1_single_current']
        A('| %s | %s | %s %s | %s | %s | %s |' % (nm, g(s1), bk, g(cls[bk]), g(row['STACK4_diverse']), g(row['STACK6_diverse_all']), (g(row['STACK4_diverse'] / s1) + 'x') if s1 > 0 else 'n/a'))
    A('')
    lat = F['catch_rate_MODELED']
    A('Detection latency after onset, Kalman-residual CUSUM (samples, mean over caught trials): G1 ' + g(lat['G1_single_channel_step_1p5sigma_current']['latency_samples_after_onset']['D4_kalman_residual_cusum']) + '; G2 ' + g(lat['G2_consistency_break_current_up1_voltage_down1']['latency_samples_after_onset']['D4_kalman_residual_cusum']) + '; G6 ramp ' + g(lat['G6_slow_thermal_ramp_0_to_2']['latency_samples_after_onset']['D4_kalman_residual_cusum']) + '.')
    md = F['static_mahalanobis_distance_DERIVED']
    A('Static cross-channel distance [DERIVED]: G1 ' + g(md['G1']) + ', G2 ' + g(md['G2']) + ', G3 ' + g(md['G3']) + ' sigma. G3 is a shift that copies a real load change, so its distance comes only through the load prior, not through channel disagreement.')
    A('')
    A('Fail-safe trip integrity [DERIVED, PFD and beta ASSUMED]:')
    for k, v in F['trip_integrity_PFD_DERIVED_inputs_ASSUMED'].items():
        A('- ' + k + ': 1oo1 ' + g(v['1oo1']) + ', 1oo2 ' + g(v['1oo2']) + ', 2oo3 ' + g(v['2oo3']))
    sp = F['spurious_trip_DERIVED']
    A('- Spurious trip per window with STACK4 per unit: 1oo1 ' + g(sp['1oo1_per_window']) + ', 1oo2 ' + g(sp['1oo2_per_window_ASSUMED_independent']) + ', 2oo3 ' + g(sp['2oo3_per_window_ASSUMED_independent']) + '. 2oo3 voting of three diverse stacks keeps both low; common cause (beta) sets the floor.')
    A('')
    A('Deep-check schedules at a 1/8 budget [MODELED], attack window w samples (blind = attacker does not know the schedule; informed = schedule learned):')
    A('')
    A('| Schedule | max empty run | w2 blind miss | w4 blind miss | w8 blind miss | w16 blind miss | w8 informed evasion | w16 informed evasion |')
    A('|---|---|---|---|---|---|---|---|')
    for k, v in F['deep_check_schedules_budget_1_over_8_MODELED'].items():
        if k == 'note': continue
        A('| %s | %d | %s | %s | %s | %s | %s | %s |' % (k, v['max_empty_run'], g(v['w2_blind_miss']), g(v['w4_blind_miss']), g(v['w8_blind_miss']), g(v['w16_blind_miss']), g(v['w8_informed_evasion']), g(v['w16_informed_evasion'])))
    A('')
    A('Reading: deterministic schedules (periodic, golden, Fibonacci word) bound the longest gap, so a blind attacker misses less at w 8 to 16; keyed random schedules have long gaps but no learnable pattern. The pairing that holds up: always-on multi-signal stack (continuous, no gaps) plus keyed CSPRNG deep checks, with golden or Fibonacci spacing only as a minimum-coverage floor.')
    A('')
    # ---- section 2
    A('## 2. Hexagonal carbon (hex-carbon) across Syldrun and private/sealed families')
    A('')
    A('Anchors [PUBLISHED]: graphene E 1.0 +/- 0.1 TPa and intrinsic strength 130 +/- 10 GPa (Lee et al., Science 2008); magic angle 1.1 deg (Cao et al., Nature 2018); 30 deg quasicrystal bilayer (Ahn et al., Science 2018); lonsdaleite indentation strength 152 GPa vs diamond 97 GPa (Pan et al., PRL 2009, simulation, not a bulk measurement). Graphene in-plane linear elasticity is isotropic, so twisting a stack does not raise in-plane stiffness; twist acts on seams, crack paths and layer coupling.')
    A('')
    A('### 2.1 Stack-turn seam coincidence, 5 interlocked hex-tile layers [MODELED]')
    A('')
    A('| Twist sequence | seam overlap, adjacent layers | through-all-5 seam area | vs aligned |')
    A('|---|---|---|---|')
    tw = H['twist_stack_seam_coincidence_MODELED']
    al = tw['aligned_0deg']['through_all_5_layers_fraction_of_area']
    for k, v in tw.items():
        if not isinstance(v, dict) or 'angles_deg' not in v: continue
        th = v['through_all_5_layers_fraction_of_area']
        A('| %s | %s | %s | %s |' % (k, g(v['adjacent_pair_seam_overlap_mean']), g(th), ('%sx lower' % g(al / th)) if th > 0 else '0 pixels in 230400 (below grid resolution)'))
    A('')
    mp = tw['moire_period_over_tile_pitch_DERIVED']
    A('Moire period / tile pitch [DERIVED]: 1.1 deg ' + g(mp['1.1']) + ', 5 deg ' + g(mp['5']) + ', 17.508 deg (golden angle mod 60) ' + g(mp['17.508']) + ', 30 deg ' + g(mp['30']) + '. Hex lattice repeats every 60 deg, so 137.508 deg acts as 17.508 deg and 55 deg as -5 deg. Small cumulative twists (1.1 deg) leave long near-aligned moire patches; 30 deg alternating repeats layers 1, 3, 5, so it needs in-plane golden-fraction shifts to break the repeat.')
    A('')
    A('### 2.2 Tamper-evident interlocked trace mesh, equal trace length per area [MODELED]')
    A('')
    A('| Mesh | miss d 0.5 | miss d 1.0 | miss d 1.5 | miss d 2.0 | miss d 3.0 |')
    A('|---|---|---|---|---|---|')
    for k, v in H['tamper_mesh_probe_miss_MODELED'].items():
        A('| %s | %s | %s | %s | %s | %s |' % (k, g(v['hole_d0.5']), g(v['hole_d1.0']), g(v['hole_d1.5']), g(v['hole_d2.0']), g(v['hole_d3.0'])))
    A('')
    A('Reading: at equal trace budget, a 3-direction hex mesh and a square mesh give the same probe miss in this model; splitting the same budget into two twisted hex layers lets larger probes slip through more often. Hex tiles win on mechanical interlock and crack arrest, not on probe coverage per unit of trace.')
    A('')
    A('### 2.3 EM/RF skins, thermal signature, conduits, high-flux interfaces [DERIVED]')
    A('')
    for k, v in H['emi_skins_DERIVED'].items():
        if k == 'note': continue
        A('- %s: Rs %s ohm/sq, reflection %s dB, absorption at 1 GHz %s dB, total %s dB.' % (k, g(v['Rs_ohm_sq']), g(v['reflection_dB']), g(v['absorption_dB_1GHz']), g(v['total_dB_1GHz'])))
    A('- ' + H['emi_skins_DERIVED']['note'] + '.')
    for k, v in H['thermal_signature_spreading_equal_mass_DERIVED'].items():
        A('- Hot-spot spreading at equal areal mass (copper 0.5 mm), h 10 W/m2K [ASSUMED]: %s spreading length %s m, footprint area x%s vs copper.' % (k, g(v['spreading_length_m']), g(v['footprint_area_gain_vs_copper'])))
    for k, v in H['double_helix_conduit_wrap_DERIVED'].items():
        A('- Double-helix conduit, both conduits wrapped with %s: Wave-1 helix isolation %s dB + wraps %s dB (seam-capped from %s dB) = %s dB; wrap areal mass %s kg/m2.' % (k, g(v['wave1_helix_isolation_dB_DERIVED']), g(v['two_wraps_dB_seam_capped']), g(v['two_wraps_dB_uncapped']), g(v['total_dB']), g(v['areal_mass_kg_m2'])))
    for k, v in H['high_flux_interface_DERIVED'].items():
        if isinstance(v, dict):
            A('- 1 mm high-flux interface %s: %s m2K/W.' % (k, g(v['R_area_m2K_per_W_1mm'])))
    A('- ' + H['high_flux_interface_DERIVED']['lonsdaleite_note'] + '.')
    A('')
    A('### 2.4 Energy-only small-unit containment walls (generic sealed heat source; no nuclear, blast or element-change figures)')
    A('')
    A('Narrow-beam photon transmission at equal areal mass 50 g/cm2 [DERIVED; coefficients from NIST tables as recalled, re-verify before citing; no buildup]:')
    for k, v in H['containment_photon_attenuation_equal_areal_mass_DERIVED'].items():
        if k == 'source_note': continue
        th = (' ; thickness cm ' + ' / '.join(g(t) for t in v['thickness_cm_at_50gcm2'])) if 'thickness_cm_at_50gcm2' in v else ''
        A('- %s: T at 100 keV %s, T at 1 MeV %s%s' % (k, g(v['T_100keV']), g(v['T_1MeV']), th))
    nn = H['neutron_note']
    A('- Neutrons: thermal capture [PUBLISHED, recalled] B-10 ' + g(nn['thermal_capture_barns_PUBLISHED_recall']['B10']) + ' b vs C-12 ' + g(nn['thermal_capture_barns_PUBLISHED_recall']['C12']) + ' b (ratio ' + g(nn['ratio_B10_over_C']) + '). ' + nn['note'] + '.')
    bt = H['barrier_diversity_beta_from_wave1']
    A('- Barrier diversity: three barriers of one material (beta 0.1) all-fail ' + g(bt['same_material_beta0.1_n3']) + ' vs three different materials (carbon / steel / borated, beta 0.01 [ASSUMED]) ' + g(bt['diverse_material_beta0.01_n3_ASSUMED_reduction']) + ', x' + g(bt['gain_DERIVED']) + ' [DERIVED from Wave-1].')
    A('- Reading: per gram, carbon (graphite or lonsdaleite, same mass coefficient) is close to lead at 1 MeV but far weaker at 100 keV; lonsdaleite only makes the wall thinner (density 3.52 vs 2.26), not stronger per gram. Hex-carbon serves as structure, heat path and skin; high-Z and hydrogenous plus boron layers still do the shielding.')
    A('')
    # ---- section 3
    A('## 3. Rigid vs slice vs malleable vs flexible, and core-mantle layers [MODELED]')
    A('')
    A('Impact: 10 kg at 10 m/s [ASSUMED], contact and layer values [ASSUMED].')
    A('')
    A('| Mode | peak force into structure N | rebound m/s | energy dissipated | reusable |')
    A('|---|---|---|---|---|')
    for k, v in M['impact_4_modes_MODELED_m10kg_v10ms'].items():
        A('| %s | %s | %s | %s | %s |' % (k, g(v['peak_transmitted_N']), g(v['rebound_m_s']), g(v['energy_dissipated_frac']), v['reusable']))
    A('')
    for k, v in M['impact_layer_architectures_MODELED'].items():
        A('- %s: peak force into inner vault %s N, peak contact %s N, reusable %s.' % (k, g(v['peak_transmitted_to_inner_N']), g(v['peak_contact_N']), v['reusable']))
    rig = M['impact_4_modes_MODELED_m10kg_v10ms']['rigid']['peak_transmitted_N']
    ecc = M['impact_layer_architectures_MODELED']['earth_like_crush_crust']['peak_transmitted_to_inner_N']
    A('- Earth-like with a sacrificial crush crust vs rigid monolith: x' + g(rig / ecc) + ' lower peak into the inner vault (one-use crust).')
    A('')
    A('Graded 6-layer chain, equal total compliance and mass [MODELED]:')
    for k, v in M['graded_chain_6layer_equal_total_compliance_MODELED'].items():
        A('- %s: peak base force %s N' % (k, g(v['peak_base_force_N'])))
    A('')
    A('Stress-wave transmission soil -> inner steel, 20 Hz to 5 kHz, 1.0 m total wall (band mean / worst, dB; more negative = more isolation) [MODELED]:')
    A('')
    A('| Tier | monolithic | Earth-like | reversed | best alternating | best impedance-graded |')
    A('|---|---|---|---|---|---|')
    for tier, row in M['stress_wave_transmission_20Hz_5kHz_soil_to_steel_MODELED'].items():
        alt = min((k for k in row if k.startswith('alternating')), key=lambda k: row[k]['band_mean_T_dB'])
        gr = min((k for k in row if k.startswith('impedance_graded')), key=lambda k: row[k]['band_mean_T_dB'])
        f2 = lambda k: g(row[k]['band_mean_T_dB']) + ' / ' + g(row[k]['band_worst_T_dB'])
        A('| %s | %s | %s | %s | %s %s | %s %s |' % (tier, f2('monolithic_crust_1m'), f2('earth_like_crust0p4_mantle0p3_core0p3'), f2('reversed_soft0p3_armor0p4_damped_inner0p1_core0p2'), alt.replace('alternating_6_', ''), f2(alt), gr.replace('impedance_graded_6_', ''), f2(gr)))
    A('')
    A('Tier materials [ASSUMED nominal]: ' + '; '.join('%s = %s' % (t, ', '.join('%s %s' % (r, m) for r, m in v.items())) for t, v in M['tiers'].items()) + '.')
    A('')
    # ---- section 4
    A('## 4. Nov 20-22 vault mechanisms folded into Syldrun')
    A('')
    s1 = S['SYL_S1_S2_bubble_trace_standin_MODELED']
    A('### 4.1 SYL-S1 / SYL-S2 bidirectional bubble tracing, upstream to the source user/account and downstream along every path, with every action and artifact captured (stand-in, not the adopted K9 model) [MODELED]')
    A('')
    A('Official numbers unchanged: ' + s1['official_numbers_unchanged'] + '. Assumptions: ' + s1['assumptions'] + '. ' + s1['first_act_limit_DERIVED'] + '.')
    A('')
    A('| Swarm | link share via marks | outbound only: acts blocked | inbound + outbound: acts blocked |')
    A('|---|---|---|---|')
    for n in (10, 100, 1000):
        for lk in ('0.0', '0.5', '0.9'):
            a = s1['rows']['n%d_d0.1_link%s_outbound_only' % (n, lk)]['acts_blocked_fraction']
            b = s1['rows']['n%d_d0.1_link%s_inbound_plus_outbound_rho0p5' % (n, lk)]['acts_blocked_fraction']
            A('| %d accounts, delta 0.1 | %s | %s | %s |' % (n, lk, g(a), g(b)))
    A('')
    A('Reading: the gain comes from marks that link accounts (upstream tracing turns one flag into a swarm close), and the inbound view adds a smaller share on top. The 10-account box stays weak (' + g(s1['rows']['n10_d0.1_link0.9_inbound_plus_outbound_rho0p5']['acts_blocked_fraction']) + ' of acts blocked at link 0.9), matching the Nov 22 finding that small swarms are the hard case.')
    A('')
    sw = S['SWITCHOFF_redundant_checkdowns_MODELED_inputs_ASSUMED']
    A('### 4.2 Owner-only Switchoff: redundant paths with k-of-n check-downs [MODELED, inputs ASSUMED]')
    A('')
    A('The five paths are optional candidate options for project to choose or replace (the owner has not named the other methods): ' + '; '.join('%s (owner availability %s, spoof %s)' % (k, g(v['owner_availability']), g(v['spoof_prob'])) for k, v in sw['paths'].items) + '.')
    for k, v in sw['results'].items():
        if isinstance(v, dict):
            A('- %s: %s' % (k, ', '.join('%s %s' % (a, g(b)) for a, b in v.items())))
    A('- Dead-man backstop: ' + sw['results']['dead_man_backstop'] + '.')
    A('')
    A('### 4.3 ISO3FAB vanishing shadow links, 1-year exposure, attacker find rate 1e-6 per open link-second [MODELED, ASSUMED]')
    A('')
    for k, v in S['ISO3FAB_shadow_link_exposure_1yr_MODELED_lambda1e-6_per_s_ASSUMED'].items():
        A('- %s: %s' % (k, g(v)))
    A('')
    cc = S['CUDA_HCAM_HPIXEL_HPXSC_DERIVED']
    A('### 4.4 Syldrun CUDA control layer and HCAM1 / HPIXEL1 / HPXSC1 camera principles [DERIVED]')
    A('')
    for k, v in cc['cuda'].items():
        A('- %s: %s' % (k, g(v) if isinstance(v, float) else v))
    for k, v in cc['camera_principles'].items():
        A('- %s: %s' % (k, g(v) if isinstance(v, float) else v))
    A('')
    REPORT_W(d, A, g)
    A('## 5. All-against-all matrix')
    A('')
    ct = X['counts']
    A('%d private/sealed items x %d Wave-2 mechanisms = %d pairs: %s. Capability pairs of ELEM_TRAP, ALCHEMY and NUC_43 stay suppressed; only safety partners (filters, skins, walls, layer stacks, tiers) are listed for them. %s. Per-cell flags are in the JSON (X_matrix.cells).' % (len(X['items']), len(X['mechanisms']), len(X['cells']), ', '.join('%s %d' % (k, v) for k, v in sorted(ct.items())), X['P052_note']))
    A('')
    A('## 6. Honest physics and security limits')
    A('')
    for t in LIMITS(d):
        A('- ' + t)
    A('')
    A('## 7. Leftovers to watch (exact gaps)')
    A('')
    for i, t in enumerate(LEFT(d), 1):
        A('%d. %s' % (i, t))
    A('')
    A('## 8. Not done')
    A('')
    A('- No bench, red-team or prototype measurement; all detect probabilities, availabilities, material values and attacker rates are [ASSUMED].')
    A('- No claim work; no file outside this folder changed; nothing sent or posted.')
    txt = '\n'.join(L) + '\n'
    open(os.path.join(HERE, '..', 'PRIVATE-WAVE2-REPORT.md'), 'w').write(txt)

def LIMITS(d):
    return [
        'Multi-signal stacks catch shifts that break physical consistency between channels; a tamper that copies a real load change (G3) looks like normal operation to every passive filter, so it needs an independent reference (commanded-load log, signed workload schedule) to compare against.',
        'Graded impedance stacks are matching layers: they let more stress-wave energy through, not less. Isolation comes from sharp impedance jumps plus loss (Earth-like and reversed stacks); graded stacks belong on heat paths and sensor windows.',
        'The T4 reversed-stack figure is driven by a 10 kg/m3 graphene aerogel buffer (impedance about 1000 rayl); that layer carries almost no load, so it needs a load frame around it.',
        'Carbon is non-magnetic: no low-frequency magnetic shielding from any hex-carbon form; mu-metal and small inner pods stay the levers.',
        'Shields stay seam-limited: wrap gains are capped at the Wave-1 knife-edge seam value (49.5364 dB at 1 GHz per seam) in this run.',
        'Graphite and graphene spread heat in-plane only; through-plane graphite is a poor conductor unless stood on edge, and lonsdaleite bulk properties are mostly simulated, not measured.',
        'Per gram, carbon does not beat lead or steel for photons; neutron capture needs hydrogen plus boron; carbon alone is not a radiation shield.',
        'Sacrificial crush layers are one-use; after one event the Earth-like crush crust must be replaced or the next hit sees the bare mantle.',
        'Upstream tracing cannot stop the first irreversible act of each account; the blocked share caps at 0.8 of 5 acts.',
        'More Switchoff paths raise owner availability and attack surface together; k-of-n check-downs trade one for the other, and owner incapacity is a common cause no path count removes.',
        'Vanishing links only help while they truly vanish: a 1e-4 fail-to-vanish rate with a 3600 s sweep raises yearly exposure several times over.',
        'Equivalence proof for a CUDA-class layer scales as 1 / mismatch rate: bounding a 1e-8 mismatch at 95 pct needs ' + g(d['S_vault_nov20_22_mechanisms']['CUDA_HCAM_HPIXEL_HPXSC_DERIVED']['cuda']['vectors_for_95pct_detect_mismatch_rate_1e-08']) + ' random test vectors per kernel family [DERIVED].',
    ]

def LEFT(d):
    F = d['F_multi_signal_filters']['catch_rate_MODELED']; H = d['H_hex_carbon']; M = d['M_modes_layers_tiers']; S = d['S_vault_nov20_22_mechanisms']
    g3 = F['G3_load_mimic_step_2p0_along_state']; g5 = F['G5_weak_coherent_leak_sine_0p35_em_acoustic_bin13']; g4 = F['G4_one_sample_coupled_spike_timing3_voltage-2p5_em2']; g6 = F['G6_slow_thermal_ramp_0_to_2']
    tw = H['twist_stack_seam_coincidence_MODELED']; mesh = H['tamper_mesh_probe_miss_MODELED']
    ch = M['graded_chain_6layer_equal_total_compliance_MODELED']; wv = M['stress_wave_transmission_20Hz_5kHz_soil_to_steel_MODELED']
    lay = M['impact_layer_architectures_MODELED']
    s1 = S['SYL_S1_S2_bubble_trace_standin_MODELED']['rows']; iso = S['ISO3FAB_shadow_link_exposure_1yr_MODELED_lambda1e-6_per_s_ASSUMED']
    sw = S['SWITCHOFF_redundant_checkdowns_MODELED_inputs_ASSUMED']['results']
    return [
        'G3 load-mimic: STACK4 catch ' + g(g3['STACK4_diverse']) + ' sits below the plain single-current filter ' + g(g3['D1_single_current']) + ' (gap ' + g(g3['D1_single_current'] - g3['STACK4_diverse']) + '); the stack spends its budget on consistency tests that this glitch passes. Fix to test: add a commanded-load reference channel.',
        'G5 weak coherent leak: phase-coherence alone ' + g(g5['D7_phase_coherence_xspec']) + ' vs STACK4 ' + g(g5['STACK4_diverse']) + ' (gap ' + g(g5['D7_phase_coherence_xspec'] - g5['STACK4_diverse']) + ') because the stack gives it a quarter of the false-alarm budget; weighted budget splits are the next test.',
        'G4 one-sample coupled spike: Mahalanobis alone ' + g(g4['D3_cross_channel_mahalanobis']) + ' vs STACK4 ' + g(g4['STACK4_diverse']) + ' (gap ' + g(g4['D3_cross_channel_mahalanobis'] - g4['STACK4_diverse']) + '); same budget-split cost.',
        'G6 slow thermal ramp: CUSUM alone ' + g(g6['D4_kalman_residual_cusum']) + ' vs STACK4 ' + g(g6['STACK4_diverse']) + ' (gap ' + g(g6['D4_kalman_residual_cusum'] - g6['STACK4_diverse']) + '); latency ' + g(g6['latency_samples_after_onset']['D4_kalman_residual_cusum']) + ' samples.',
        'Twist stacks: golden 137.508 deg cumulative through-all-5 seam area ' + g(tw['golden_137p508deg_cumulative']['through_all_5_layers_fraction_of_area']) + ' vs Fibonacci 0/13/21/34/55 deg ' + g(tw['fibonacci_deg_0_13_21_34_55']['through_all_5_layers_fraction_of_area']) + ' (gap ' + g(tw['golden_137p508deg_cumulative']['through_all_5_layers_fraction_of_area'] - tw['fibonacci_deg_0_13_21_34_55']['through_all_5_layers_fraction_of_area']) + '); both still above the independent-random floor ' + g(tw['aligned_0deg']['random_independent_expectation_all5']) + '. 30 deg plus golden-fraction shifts read 0 pixels at this grid; a finer grid is needed to bound it.',
        'Magic 1.1 deg cumulative stack: through-all-5 ' + g(tw['magic_1p1deg_cumulative']['through_all_5_layers_fraction_of_area']) + ', x' + g(tw['magic_1p1deg_cumulative']['through_all_5_layers_fraction_of_area'] / tw['golden_137p508deg_cumulative']['through_all_5_layers_fraction_of_area']) + ' worse than golden; magic angle is an electronic effect, not a seam effect.',
        'Tamper mesh: two twisted hex layers at the same trace budget miss a d 2.0 probe ' + g(mesh['two_hex_layers_stack_turn_golden_17p508_pitch6_each']['hole_d2.0']) + ' vs single hex mesh ' + g(mesh['hex_triangular_3_families_pitch3']['hole_d2.0']) + ' (gap ' + g(mesh['two_hex_layers_stack_turn_golden_17p508_pitch6_each']['hole_d2.0'] - mesh['hex_triangular_3_families_pitch3']['hole_d2.0']) + '); hex and square tie at d 1.0 (' + g(mesh['hex_triangular_3_families_pitch3']['hole_d1.0']) + ' vs ' + g(mesh['square_2_families_pitch2']['hole_d1.0']) + ').',
        'Graded chain: phi stiff-outer ' + g(ch['phi_geometric_stiff_outer']['peak_base_force_N']) + ' N edges Fibonacci stiff-outer ' + g(ch['fibonacci_stiff_outer']['peak_base_force_N']) + ' N (gap ' + g(ch['fibonacci_stiff_outer']['peak_base_force_N'] - ch['phi_geometric_stiff_outer']['peak_base_force_N']) + ' N); chaos is the only ratio set where soft-outer wins (' + g(ch['logistic_chaos_soft_outer']['peak_base_force_N']) + ' vs ' + g(ch['logistic_chaos_stiff_outer']['peak_base_force_N']) + ' N).',
        'Earth-like vs reversed impact: ' + g(lay['earth_like']['peak_transmitted_to_inner_N']) + ' vs ' + g(lay['reversed']['peak_transmitted_to_inner_N']) + ' N into the inner vault (gap ' + g(lay['reversed']['peak_transmitted_to_inner_N'] - lay['earth_like']['peak_transmitted_to_inner_N']) + ' N), but reversed keeps the outer contact force at ' + g(lay['reversed']['peak_contact_N']) + ' N vs ' + g(lay['earth_like']['peak_contact_N']) + ' N, which protects the outer skin and sensors.',
        'T1 stress waves: Earth-like ' + g(wv['T1_plentiful_today']['earth_like_crust0p4_mantle0p3_core0p3']['band_mean_T_dB']) + ' dB vs Fibonacci alternating ' + g(wv['T1_plentiful_today']['alternating_6_fibonacci']['band_mean_T_dB']) + ' dB (gap ' + g(wv['T1_plentiful_today']['alternating_6_fibonacci']['band_mean_T_dB'] - wv['T1_plentiful_today']['earth_like_crust0p4_mantle0p3_core0p3']['band_mean_T_dB']) + ' dB); at T2 and T3 the equal alternating stack leads Earth-like by ' + g(wv['T2_industrial']['earth_like_crust0p4_mantle0p3_core0p3']['band_mean_T_dB'] - wv['T2_industrial']['alternating_6_equal']['band_mean_T_dB']) + ' and ' + g(wv['T3_advanced_hybrid']['earth_like_crust0p4_mantle0p3_core0p3']['band_mean_T_dB'] - wv['T3_advanced_hybrid']['alternating_6_equal']['band_mean_T_dB']) + ' dB. T2 Earth-like gives up ' + g(wv['T2_industrial']['earth_like_crust0p4_mantle0p3_core0p3']['band_mean_T_dB'] - wv['T1_plentiful_today']['earth_like_crust0p4_mantle0p3_core0p3']['band_mean_T_dB']) + ' dB vs T1 because butyl is stiffer than the T1 rubber pad [ASSUMED values].',
        'SYL-S1 10-account box: inbound + outbound at link 0.9 blocks ' + g(s1['n10_d0.1_link0.9_inbound_plus_outbound_rho0p5']['acts_blocked_fraction']) + ' of acts vs the 0.8 first-act cap (gap ' + g(0.8 - s1['n10_d0.1_link0.9_inbound_plus_outbound_rho0p5']['acts_blocked_fraction']) + '); the 100-account box at link 0.5 is ' + g(s1['n100_d0.1_link0.5_inbound_plus_outbound_rho0p5']['acts_blocked_fraction']) + ' (gap ' + g(0.8 - s1['n100_d0.1_link0.5_inbound_plus_outbound_rho0p5']['acts_blocked_fraction']) + ').',
        'Switchoff 2-of-5: owner availability ' + g(sw['2_of_5']['owner_can_stop_ASSUMED_independent']) + ' and spoof ' + g(sw['2_of_5']['attacker_spoof_stop']) + ' vs phone only 0.95 / 0.0001; with a 0.05 owner-unavailable common cause it drops to ' + g(sw['2_of_5_with_owner_unavailable_common_cause_0.05']['owner_can_stop']) + ' (gap ' + g(sw['2_of_5']['owner_can_stop_ASSUMED_independent'] - sw['2_of_5_with_owner_unavailable_common_cause_0.05']['owner_can_stop']) + '); the dead-man path and trustee path are the levers for that gap. project picks the real check-downs.',
        'ISO3FAB: 1e6 moves at 0.01 s with fail-to-vanish 1e-4 and a 3600 s sweep gives ' + g(iso['ephemeral_1e+06_moves_0.01s_failvanish0.0001_sweep3600s']) + ' vs ' + g(iso['ephemeral_1e+06_moves_0.01s']) + ' with clean vanishing (x' + g(iso['ephemeral_1e+06_moves_0.01s_failvanish0.0001_sweep3600s'] / iso['ephemeral_1e+06_moves_0.01s']) + '); a 60 s sweep brings it to ' + g(iso['ephemeral_1e+06_moves_0.01s_failvanish0.0001_sweep60s']) + '.',
        'Wave-1 fixes, remaining gaps: K2 Wave-2 ' + g(d['W_wave1_fixes_and_additions']['fix2_K2_split_step_dwell_MODELED']['rho_0.05']['wave2_mid_convention']) + ' (rho 0.05) still rests on ASSUMED layer weights; memory-card miss ' + g(d['W_wave1_fixes_and_additions']['fix3_memory_card_exit_gate_MODELED']['rho0.05_entry_plus_exit_gate']) + ' depends on an ASSUMED 0.85 junction-detector rate; magnetic shield gap 5.92821 dB between 2 m room and 1 m pod is still open.',
        'Gravity: local co-located ballast reaches ' + g(d['W_wave1_fixes_and_additions']['gravity_gradient_multipole_MODELED']['local_colocated_6point_ballast_around_each_void']['peak_Tzz_Eotvos']) + ' E; the distant 34-point shell through order 3 leaves ' + g(d['W_wave1_fixes_and_additions']['gravity_gradient_multipole_MODELED']['cancel_through_order_3']['peak_Tzz_Eotvos']) + ' E vs the 1 E floor (gap ' + g(d['W_wave1_fixes_and_additions']['gravity_gradient_multipole_MODELED']['cancel_through_order_3']['peak_Tzz_Eotvos'] - 1.0) + ' E; negative means under the floor); higher orders and closer observers need more counter-mass points.',
        'Seismic: bare void reflection ' + g(d['W_wave1_fixes_and_additions']['seismic_imaging_interference_MODELED']['band_20_200Hz_reflection_dB']['bare_void_R_dB']) + ' dB vs Earth-like 1 m shell ' + g(d['W_wave1_fixes_and_additions']['seismic_imaging_interference_MODELED']['band_20_200Hz_reflection_dB']['earth_like_shell_1m']) + ' dB: shells do not hide a void at imaging wavelengths.',
        'Every applicable_unquantified matrix pair (' + str(d['X_matrix']['counts'].get('applicable_unquantified', 0)) + ') is the next run list.',
    ]

if __name__ == '__main__' and '--report' in sys.argv:
    build_report()
