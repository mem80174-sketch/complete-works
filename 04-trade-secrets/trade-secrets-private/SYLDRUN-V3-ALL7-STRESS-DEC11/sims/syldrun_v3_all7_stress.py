#!/usr/bin/env python3
# PRIVATE SYLDRUN V3 ALL-7 STRESS RUN DEC 11 2026 - sole inventor the project. No claim text. Not legal advice.
# Labels: [PUBLISHED] source figure as printed, [DERIVED] math on published, [MODELED] generic model output, [ASSUMED] placeholder input.
# Pointers only, never catch rates. Syldrun has never been red-teamed and no hardware bench test has been run. Defensive only.
# Builds directly on V2 (SYLDRUN-V2-ALL7-STRESS-DEC11, read-only): same 9 baseline + 6 V1/V2 layers, same weights, same detect
# chances, same 200000 draws seed 41, same rho grid 0.02 / 0.05 / 0.10, same bootstrap c grid. V3 adds L6-VAULTROOM and L7-TIMEBUBBLE.
import json, math, os, csv
import numpy as np
from scipy.stats import norm
os.umask(0o077)
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'SYLDRUN_V3_ALL7_STRESS.json')
V2JSON = os.path.join(HERE, '..', '..', 'SYLDRUN-V2-ALL7-STRESS-DEC11', 'sims', 'SYLDRUN_V2_ALL7_STRESS.json')
S = {}
def r6(x):
    if not isinstance(x, (int, float)) or x == 0: return x
    y = float('%.6g' % x)
    return x if (y == 1.0 and x != 1.0) else y

PUB = {
 'mtrends2026_median_dwell_days_2025': 14, 'mtrends2026_espionage_median_dwell_days': 122, 'mtrends2026_brickstorm_avg_dwell_days': 393,
 'mtrends2026_median_handoff_seconds_2025': 22,
 'sunburst_initial_dormant_period': 'up to two weeks (Mandiant/FireEye SUNBURST report, Dec 2020)',
 'sunburst_write_time_threshold_days': '12 to 14 days prior to current time, exact threshold selected randomly from an interval (same report)',
 'stuxnet_lnk_spread_stop_date': '2012-06-24 (Kaspersky Securelist, The Day The Stuxnet Died, 25 Jun 2012)',
 'boltzmann_constant_eV_per_K': 8.617333262e-5,
}
S['_published'] = dict(label='[PUBLISHED] M-Trends figures carried unchanged from V1/V2; SUNBURST and Stuxnet facts fetched Dec 11, 2026 (cloud.google.com Mandiant SUNBURST blog; securelist.com/the-day-the-stuxnet-died/33206/); Boltzmann constant CODATA exact value', values=PUB)

CLASSES = ['K1 insider / stolen admin credentials', 'K2 split-step allowed-looking multi-day dwell',
           'K3 supply-chain / firmware / day-one sleeper chip', 'K4 timing / resource / 1-bit side-channel exfiltration',
           'K5 sub-22 s hand-off + attacker-triggered DoS shutoff hijack']
BASE = ['MARK', 'ONEWAY', 'DECOY', 'QUAR', 'KILL', 'RECORD', 'BAIT327', 'OBS302', 'SHADOW']
BW = {CLASSES[0]: [0.5, 0.5, 1, 0.5, 0, 1, 1, 0.5, 0.5], CLASSES[1]: [0.5, 0, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
      CLASSES[2]: [0.5, 0.5, 0, 0.5, 0.5, 0.5, 0, 0, 0.5], CLASSES[3]: [0.5, 1, 0.5, 0.5, 0, 0.5, 0.5, 0.5, 0.5],
      CLASSES[4]: [0.5, 0.5, 0.5, 0.5, 0, 0, 0.5, 0.5, 0.5]}
NEW = ['L1-VERIFY', 'L2-CLOUDTEMP', 'L3-CUSTODY', 'L4-LIVINGLOGS', 'L5-SPECOPS', 'CHAOS']
NW = {CLASSES[0]: [1, 0.5, 0.5, 0.5, 0.5, 0.5], CLASSES[1]: [0.5, 1, 0, 0.5, 0.5, 0.5], CLASSES[2]: [0, 0.5, 1, 0.5, 0, 0.5],
      CLASSES[3]: [0, 0.5, 0.5, 1, 0.5, 0.5], CLASSES[4]: [0.5, 0.5, 0, 0.5, 1, 0.5]}
V3L = ['L6-VAULTROOM', 'L7-TIMEBUBBLE']
V3W = {CLASSES[0]: [0.5, 0], CLASSES[1]: [0, 0.5], CLASSES[2]: [1, 1], CLASSES[3]: [0.5, 0], CLASSES[4]: [0, 0]}
V3W_WHY = {CLASSES[0]: 'L6 partial: vetted US-only workers, ID records, covenants and cameras cut build-time insiders; operational stolen credentials after build untouched. L7 none.',
           CLASSES[1]: 'L6 none. L7 partial: the bubble replays the full expected pathway over compressed time, so multi-day small steps are stitched faster.',
           CLASSES[2]: 'L6 full: blind quarters + multi-spectrum + RF room aimed at build-time implants. L7 full: aimed at time-delayed sleepers.',
           CLASSES[3]: 'L6 partial: RF/EMI sniffers and RF-shielded room catch implanted emitters at build; runtime side channels untouched. L7 none.',
           CLASSES[4]: 'Neither layer acts on sub-22 s runtime hand-offs.'}
ALL2 = BASE + NEW; ALL3 = ALL2 + V3L
PD = dict(low=0.3, mid=0.5, high=0.7)
RHOS = [0.02, 0.05, 0.10]
S['_inputs'] = dict(label='[ASSUMED] weights and detect chances; V1/V2 weights identical to V2; V3 adds two layers with weights below', baseline_layers=BASE, v1v2_layers=NEW,
    v3_layers=V3L, v3_weights=V3W, v3_weight_reasons=V3W_WHY, detect_chance=PD,
    v3_joined_pairs_stress=[('L6-VAULTROOM', 'L3-CUSTODY', 'vault room is the same custody chain and staff pool as L3'),
                            ('L7-TIMEBUBBLE', 'L2-CLOUDTEMP', 'bubble fed by Cloud Temp entry tagging and emulation images'),
                            ('L7-TIMEBUBBLE', 'L5-SPECOPS', 'bubble overseen by the same Police / FBI / Spec Ops triad as the jail')])

N = 200000
rng = np.random.default_rng(41)
Z2 = rng.standard_normal((N, len(ALL2)))            # identical to V2 draws
Z3x = np.random.default_rng(4141).standard_normal((N, len(V3L)))  # extra independent latent columns for V3 layers
Z3 = np.hstack([Z2, Z3x])

def copula_miss(Z, qs, idx, R):
    L = np.linalg.cholesky(R[np.ix_(idx, idx)])
    lat = Z[:, idx] @ L.T
    m = float(np.mean(np.all(lat < norm.ppf(qs), axis=1)))
    return m, math.sqrt(max(m * (1 - m), 0) / N)
def equi(rho, n):
    R = np.full((n, n), rho); np.fill_diagonal(R, 1.0); return R
def beta(rho, qs): return rho * min(qs) + (1 - rho) * float(np.prod(qs))

V2 = json.load(open(V2JSON))
v2c = V2['V1-VS-V2-CORRELATION']['classes']
res = {}; repro = []
for cls in CLASSES:
    res[cls] = {}
    for case, p in PD.items:
        w2 = BW[cls] + NW[cls]; i2 = [i for i, x in enumerate(w2) if x > 0]; q2 = [1 - p * w2[i] for i in i2]
        w3 = w2 + V3W[cls]; i3 = [i for i, x in enumerate(w3) if x > 0]; q3 = [1 - p * w3[i] for i in i3]
        row = dict(V1_structured=v2c[cls][case]['V1_structured_bg0_05_shared0_30']['copula'],
                   baseline9_rho0_05=v2c[cls][case]['baseline9_rho0_05']['copula'], v3_layers_active=len(i3), v3_effective_layers=sum(w3))
        for rho in RHOS:
            k = 'rho%.2f' % rho
            m2, _ = copula_miss(Z3, q2, i2, equi(rho, len(ALL3)))
            stored = v2c[cls][case]['V2_all_pairs_rho%.2f' % rho]['copula']
            repro.append(dict(cls=cls, detect=case, rho=rho, recomputed=r6(m2), stored=stored))
            m3, se3 = copula_miss(Z3, q3, i3, equi(rho, len(ALL3)))
            Rj = equi(rho, len(ALL3))
            for a, b, _ in S['_inputs']['v3_joined_pairs_stress']:
                ia, ib = ALL3.index(a), ALL3.index(b); Rj[ia, ib] = Rj[ib, ia] = 0.30
            mj, _ = copula_miss(Z3, q3, i3, Rj)
            # L6 only (used for stage composition so L7 is not double counted)
            w6 = w2 + [V3W[cls][0], 0]; i6 = [i for i, x in enumerate(w6) if x > 0]; q6 = [1 - p * w6[i] for i in i6]
            m6, _ = copula_miss(Z3, q6, i6, equi(rho, len(ALL3)))
            row['V2_' + k] = r6(m2)
            row['V3_' + k] = dict(copula=r6(m3), copula_se=r6(se3), beta_factor=r6(beta(rho, q3)), joined_3_pairs_at_0_30=r6(mj), L6_only=r6(m6))
            row['gain_V2_over_V3_' + k] = r6(m2 / m3)
            row['gain_V1_over_V3_' + k] = r6(row['V1_structured'] / m3)
            row['delta_V2_minus_V3_' + k] = r6(m2 - m3)
        res[cls][case] = row
S['_V2_REPRODUCTION_CHECK'] = dict(label='V2 copula recomputed from the same seed-41 draws vs stored V2 JSON (must match exactly)', all_match=all(r['recomputed'] == r['stored'] for r in repro), rows=repro)
S['V1-V2-V3-CORRELATION'] = dict(label='[MODELED] Gaussian copula, 200000 draws; columns 1-15 = V2 seed-41 draws, columns 16-17 = seed 4141 for L6/L7. V3 = V2 layers + L6 + L7, all pairs at rho (0.02/0.05/0.10). joined_3_pairs_at_0_30 = V3 with L6xL3, L7xL2, L7xL5 left at rho 0.30. V3 gives L6/L7 detection credit at the same [ASSUMED] detect chance as every other layer.', classes=res)

lc = {}
for cls in CLASSES:
    lc[cls] = {}
    for rname, r in (('weak_r0.85', 0.85), ('mid_r0.70', 0.70), ('strong_r0.50', 0.5)):
        row = {}
        for tag, rho, ws in (('V2_rho0.05', 0.05, sum(NW[cls])), ('V3_rho0.02', 0.02, sum(NW[cls]) + sum(V3W[cls])), ('V3_rho0.05', 0.05, sum(NW[cls]) + sum(V3W[cls])), ('V3_rho0.10', 0.10, sum(NW[cls]) + sum(V3W[cls]))):
            k = ws * (1 - rho); fl = 0.8 * r ** k
            row[tag] = dict(k_eff=r6(k), worst_ceiling=r6(max(0.0, min(1.0, 1 - max(0.0, fl - 0.5)))))
        lc[cls][rname] = row
S['LEARN-CEILING'] = dict(label='[MODELED] same generic learning loop as V1/V2; k_eff adds V3 layer weights', classes=lc)

# ---------------- A. Human air-gapped blind-quarter vault build room ----------------
SC = ('best', 'mid', 'worst')
A = dict(v_vetting_factor=dict(best=0.25, mid=0.5, worst=0.8),
         s_single_quarter_implant_feasible=dict(best=0.1, mid=0.25, worst=0.5),
         m_multispectrum_rf_camera_miss=dict(best=0.1, mid=0.3, worst=0.6),
         g_blind_pair_coordination=dict(best=0.02, mid=0.1, worst=0.3),
         i_incoming_inspection_miss_upstream=dict(best=0.5, mid=0.8, worst=1.0),
         f_insider_share_of_per_build_c=dict(best=0.5, mid=0.5, worst=0.5),
         x_next_team_crosscheck_miss=0.3, quarters=4, spec_leak=[0.0, 0.01, 0.05, 0.10], u_shared_upstream_root=[0.1, 0.5])
vault = {}
for c in (0.01, 0.05, 0.10):
    for sc in SC:
        v, s, mc, g, ii, fi = (A[k][sc] for k in ('v_vetting_factor', 's_single_quarter_implant_feasible', 'm_multispectrum_rf_camera_miss', 'g_blind_pair_coordination', 'i_incoming_inspection_miss_upstream', 'f_insider_share_of_per_build_c'))
        x = A['x_next_team_crosscheck_miss']
        for pl in A['spec_leak']:
            se = s + pl * (1 - s)                      # leaked full design lets one quarter carry a whole implant
            ge = g + pl * (1 - g)                      # leaked design also helps blind workers find each other
            key = 'c%.2f__%s__specleak%.2f' % (c, sc, pl)
            v2_single = c * x
            v3_single = c * v * se * mc * x
            v2_coll = c * c * g                         # V2: hostile builder + hostile next checker, coordinated (blind handoff already in V2)
            v3_coll2 = (c * v) ** 3 * ge ** 2 * mc * math.sqrt(se)   # 2 quarter builders + checker; 2-quarter implant feasibility sqrt(s) [ASSUMED]
            v3_coll4 = (c * v) ** 5 * ge ** 4 * mc                    # all 4 quarter builders + checker
            c3 = c * fi * v * se * mc + c * (1 - fi) * ii              # V3 per-build compromise: insider part cut, upstream part only by incoming inspection
            row = dict(V2_single_insider=r6(v2_single), V3_single_insider=r6(v3_single), single_reduction_V2_over_V3=r6(v2_single / v3_single),
                       V2_colluding_pair=r6(v2_coll), V3_colluding_2_quarters=r6(v3_coll2), V3_colluding_all_4_quarters=r6(v3_coll4),
                       collusion_reduction_V2_over_V3_2q=r6(v2_coll / v3_coll2),
                       V3_per_build_c=r6(c3), per_build_reduction=r6(c / c3))
            for u in A['u_shared_upstream_root']:
                v2b = u * c + (1 - u) * c ** 3
                v3b = u * c * ii + (1 - u) * c3 ** 3
                floor = u * c * ii
                row['u%.1f' % u] = dict(V2_three_lockbox=r6(v2b), V3_three_lockbox_in_vault_room=r6(v3b), reduction=r6(v2b / v3b),
                                        V3_upstream_floor=r6(floor), floor_share_of_V3=r6(floor / v3b))
            row['V2_three_lockbox_testers_witness_u0'] = r6(c ** 3 * 0.01 * 0.3)
            row['V3_three_lockbox_testers_witness_u0'] = r6(c3 ** 3 * 0.01 * 0.3)
            vault[key] = row
S['VAULT-BLIND-QUARTER'] = dict(label='[MODELED] build compromise per unit. c = per-worker / per-build compromise chance [ASSUMED], same grid as V2 bootstrap. V2 = one worker at a time sees the whole unit, next independent team cross-checks (miss x 0.3 [ASSUMED], same as V2 witness miss). V3 = vetted US-only workers with ID records, NDAs and counsel-structured covenants (factor v), blind quarters (one quarter rarely carries a working implant alone: s), multi-spectrum optical/IR/RF/EMI/tamper cameras in RF-shielded room (miss m), blind workers unknown to each other (coordination g per extra member). Spec leak raises s and g toward 1. Upstream: share (1-f) of per-build c comes from foundry/component/toolchain before parts enter the room; only incoming inspection (miss i) acts on it. Shared upstream root u defeats the 3-build bit-for-bit match and the hash testers (reference built on the same root). All parameters [ASSUMED].',
    params=A, cases=vault)

# ---------------- B. Time Bubble vs V2 365-day real-time burn-in ----------------
YD = 365.25
H = {'V2_365d_real': 365.0, 'TB_10y': 10 * YD, 'TB_20y': 20 * YD, 'TB_50y': 50 * YD}
def cdf(dist, t):
    k = dist[0]
    if k == 'exp': return 1 - 2 ** (-t / dist[1])
    if k == 'unif': return min(1.0, max(0.0, (t - dist[1]) / (dist[2] - dist[1])))
    if k == 'logn': return float(norm.cdf((math.log(t) - math.log(dist[1])) / dist[2]))
    if k == 'logu':
        lo, hi = math.log(dist[1]), math.log(dist[2]); return min(1.0, max(0.0, (math.log(t) - lo) / (hi - lo)))
DIST = {'exp_median_14d [PUBLISHED median, exp ASSUMED]': ('exp', 14), 'exp_median_122d [PUBLISHED median, exp ASSUMED]': ('exp', 122),
        'exp_median_393d [PUBLISHED avg as median, exp ASSUMED]': ('exp', 393), 'SUNBURST_uniform_12_14d [PUBLISHED range]': ('unif', 12, 14),
        'lognormal_median_3y_sigma1 [ASSUMED]': ('logn', 3 * YD, 1.0), 'lognormal_median_10y_sigma1 [ASSUMED]': ('logn', 10 * YD, 1.0),
        'loguniform_1d_to_50y [ASSUMED]': ('logu', 1, 50 * YD), 'loguniform_1d_to_100y [ASSUMED]': ('logu', 1, 100 * YD)}
reach = {d: {h: r6(cdf(DIST[d], t)) for h, t in H.items} for d in DIST}
S['TB-TRIGGER-REACH'] = dict(label='[MODELED] chance a pure clock-triggered sleeper fires by the horizon (no awareness, no anchor checks). V2 = 365 real days; TB = virtual horizon. 1 y = 365.25 d [DERIVED].', reach=reach)

TP = dict(ac_clone_aware=dict(best=0.02, mid=0.05, worst=0.15), ab_bubble_aware=dict(best=0.05, mid=0.15, worst=0.40),
          aa_unspoofable_anchor=dict(best=0.02, mid=0.10, worst=0.30), replay_speedup=dict(best=1000, mid=100, worst=10),
          event_type_fidelity=dict(best=0.95, mid=0.8, worst=0.5), bubble_wall_days=30)
MIX = dict(optimistic=dict(clock=0.6, event=0.2, c2key=0.15, aging=0.05), mid=dict(clock=0.4, event=0.25, c2key=0.25, aging=0.10),
           pessimistic=dict(clock=0.25, event=0.25, c2key=0.35, aging=0.15))
# Arrhenius HTOL equivalence for thermally activated aging triggers
Ea = 0.7; Tu = 328.15; Ts = 398.15; hours = 1000.0
AF = math.exp(Ea / PUB['boltzmann_constant_eV_per_K'] * (1 / Tu - 1 / Ts))
htol_days = AF * hours / 24.0
S['AGING-HTOL'] = dict(label='[DERIVED] Arrhenius acceleration factor with Ea 0.7 eV [ASSUMED], use 55 C (328.15 K) [ASSUMED], stress 125 C (398.15 K) [ASSUMED], 1000 h stress [ASSUMED typical HTOL duration]', AF=r6(AF), equivalent_field_days=r6(htol_days), equivalent_field_years=r6(htol_days / YD),
    note='Virtual clocks cannot age silicon; only real time or physical stress does. HTOL wears the part and is sample-based, so an aging trigger beyond about this horizon, or in unsampled parts, stays out of reach.')

def class_catch(dist, sc, h):
    ac, ab, aa = TP['ac_clone_aware'][sc], TP['ab_bubble_aware'][sc], TP['aa_unspoofable_anchor'][sc]
    p365 = cdf(dist, 365.0)
    out = {}
    # clock class
    v2c_ = p365 * (1 - ac)
    if h is None: out['clock'] = v2c_
    else:
        ph = cdf(dist, H[h]); out['clock'] = v2c_ + max(0.0, ph - p365) * (1 - ab) * (1 - aa)
    # event-count class: trigger at event count equal to T days of normal traffic
    v2e = p365 * (1 - ac)
    if h is None: out['event'] = v2e
    else:
        eq = min(H[h], TP['replay_speedup'][sc] * TP['bubble_wall_days'])
        pe = cdf(dist, max(eq, 365.0))
        out['event'] = v2e + max(0.0, pe - p365) * (1 - ab) * TP['event_type_fidelity'][sc]
        out['event_equivalent_days'] = eq
    out['c2key'] = 0.0                                  # no stage trigger without the attacker's signed message
    out['aging'] = p365 * (1 - ac)                       # real-time burn-in ages the real part; bubble adds nothing
    return out

tb = {}
for dname, dist in DIST.items:
    tb[dname] = {}
    for sc in SC:
        for mname, mx in MIX.items:
            key = '%s__mix_%s' % (sc, mname)
            row = {}
            for h in (None, 'TB_10y', 'TB_20y', 'TB_50y'):
                cc = class_catch(dist, sc, h)
                tot = sum(mx[k] * cc[k] for k in ('clock', 'event', 'c2key', 'aging'))
                tag = 'V2_365d_real' if h is None else 'V3_365d_plus_' + h
                row[tag] = dict(total_caught=r6(tot), evades=r6(1 - tot), clock=r6(cc['clock']), event=r6(cc['event']), c2key=0.0, aging=r6(cc['aging']))
            row['V2_as_stored_no_awareness_clock_only'] = r6(cdf(dist, 365.0))
            row['V3_50y_minus_V2_total'] = r6(row['V3_365d_plus_TB_50y']['total_caught'] - row['V2_365d_real']['total_caught'])
            tb[dname][key] = row
# clean evasion-limit breakdown at 50y, mid params, by class (shares of all sleepers that still evade)
lim = {}
for dname, dist in DIST.items:
    lim[dname] = {}
    for mname, mx in MIX.items:
        cc = class_catch(dist, 'mid', 'TB_50y')
        lim[dname][mname] = {k: r6(mx[k] * (1 - cc[k])) for k in ('clock', 'event', 'c2key', 'aging')}
        lim[dname][mname]['total_evades'] = r6(sum(mx[k] * (1 - cc[k]) for k in ('clock', 'event', 'c2key', 'aging')))
S['TB-VS-V2-BURNIN'] = dict(label='[MODELED] share of sleepers caught before promotion. V2 = 365-day real-time Cloud Temp burn-in in the sacrificial clone (real time passes, so external anchors need no spoofing). V3 = the same 365 days PLUS the Time Bubble at 10 / 20 / 50 virtual years with spoofed NTP, TLS cert/CRL/OCSP epochs and peer timestamps. Classes: clock (absolute date / relative timer, incl. write-time checks like SUNBURST), event-count, external crypto-key / C2 activation, physical aging / radiometric / wear-out. Awareness: ac = detects the clone, ab = detects the bubble (TSC rate vs wall clock, missing user entropy, hardware IDs), nested so clone-aware implies bubble-aware; aa = checks a third-party signed anchor the bubble cannot forge (pinned key, CT log head, signed timestamp, chain headers). Event triggers in the bubble reach only replay_speedup x 30 wall days of traffic. All shares and chances [ASSUMED].',
    params=TP, mixes=MIX, cases=tb, evasion_by_class_50y_mid=lim)

# ---------------- K3 stage-composed pointer ----------------
comp = {}
for rho in RHOS:
    k = 'rho%.2f' % rho
    m2 = res[CLASSES[2]]['mid']['V2_' + k]; m6 = res[CLASSES[2]]['mid']['V3_' + k]['L6_only']; m3 = res[CLASSES[2]]['mid']['V3_' + k]['copula']
    for dname in ('exp_median_393d [PUBLISHED avg as median, exp ASSUMED]', 'lognormal_median_3y_sigma1 [ASSUMED]', 'loguniform_1d_to_50y [ASSUMED]'):
        r = tb[dname]['mid__mix_mid']
        comp['%s__%s' % (k, dname.split(' ')[0])] = dict(V2_K3_copula_x_burnin_evade=r6(m2 * r['V2_365d_real']['evades']),
            V3_K3_L6copula_x_burnin_plus_TB50_evade=r6(m6 * r['V3_365d_plus_TB_50y']['evades']),
            ratio=r6((m2 * r['V2_365d_real']['evades']) / (m6 * r['V3_365d_plus_TB_50y']['evades'])),
            V3_K3_full_copula=m3)
S['K3-COMPOSED'] = dict(label='[MODELED] K3 pointer composing the copula residual with the probation stage (mid detect, mid params, mid mix), independence between copula and stage [ASSUMED]. V3 uses the L6-only copula so the Time Bubble is not counted twice.', cases=comp)

S['NOT-MODELED-AS-CLASSES'] = 'V1/V2 have five attack families K1-K5 ("all-7" = project\'s 7 fixes and additions). V3 keeps K1-K5 for apples-to-apples and models the build-room insider and time-shift sleeper as stage models, not new copula classes.'
S['_rules'] = dict(claim_text=False, catch_rates_claimed=False, red_teamed=False, hardware_bench_tested=False, personal_info=False)
json.dump(S, open(OUT, 'w'), indent=1)

# CSV comparison table
with open(os.path.join(HERE, 'V1_V2_V3_RESIDUAL_MISS.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['class', 'detect', 'baseline9_rho0.05', 'V1_structured'] + sum([['V2_rho%.2f' % r, 'V3_rho%.2f' % r, 'V3_joined_rho%.2f' % r, 'V2_over_V3_rho%.2f' % r] for r in RHOS], []))
    for cls in CLASSES:
        for case in PD:
            row = res[cls][case]
            w.writerow([cls, case, row['baseline9_rho0_05'], row['V1_structured']] + sum([[row['V2_rho%.2f' % r], row['V3_rho%.2f' % r]['copula'], row['V3_rho%.2f' % r]['joined_3_pairs_at_0_30'], row['gain_V2_over_V3_rho%.2f' % r]] for r in RHOS], []))
print('written', OUT, os.path.getsize(OUT), 'V2 reproduction all_match =', S['_V2_REPRODUCTION_CHECK']['all_match'])
