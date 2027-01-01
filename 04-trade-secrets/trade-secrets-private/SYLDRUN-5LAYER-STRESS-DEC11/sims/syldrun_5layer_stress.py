#!/usr/bin/env python3
# PRIVATE SYLDRUN 5-LAYER STRESS TEST DEC 11 2026 - sole inventor the project. No claim text. Not legal advice.
# Labels: PUBLISHED (source figure as printed), DERIVED (math on published), MODELED (generic model output), ASSUMED (placeholder input).
# Pointers only, never catch rates. Syldrun has never been red-teamed. Defensive only.
import json, math, os
import numpy as np
from scipy.stats import norm
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'SYLDRUN_5LAYER_STRESS.json')
S = {}
def r6(x): return float('%.6g' % x) if isinstance(x, (int, float)) and x != 0 else x

PUB = {
 'dbir2025_credential_abuse_initial_vector_pct': 22, 'dbir2025_third_party_share_pct': 30, 'dbir2025_confirmed_breaches': 12195,
 'ibm2025_malicious_insider_avg_cost_usd_millions': 4.92, 'ibm2025_supply_chain_avg_cost_usd_millions': 4.91,
 'ibm2025_global_avg_breach_cost_usd_millions': 4.44,
 'mtrends2026_median_dwell_days_2025': 14, 'mtrends2026_espionage_median_dwell_days': 122, 'mtrends2026_brickstorm_avg_dwell_days': 393,
 'mtrends2026_median_handoff_seconds_2025': 22,
 'tcsec_covert_acceptable_bps': 1, 'tcsec_covert_audit_bps': 0.1, 'tcsec_covert_high_bps': 100,
}
S['_published'] = dict(label='PUBLISHED (as carried in PRIVATE-DEEP-DEC10 and verified in PRIVATE-NARROWING-SIMS-DEC10)', values=PUB)

CLASSES = ['K1 insider / stolen admin credentials', 'K2 split-step allowed-looking multi-day dwell',
           'K3 supply-chain / firmware / day-one sleeper chip', 'K4 timing / resource / 1-bit side-channel exfiltration',
           'K5 sub-22 s hand-off + attacker-triggered DoS shutoff hijack']
BASE = ['MARK', 'ONEWAY', 'DECOY', 'QUAR', 'KILL', 'RECORD', 'BAIT327', 'OBS302', 'SHADOW']
# Baseline weights: K1=old C5, K2=old C2, K3=old C3, K4=old C4 (PRIVATE-DEEP-DEC10, ASSUMED); K5 new ASSUMED row
BW = {CLASSES[0]: [0.5, 0.5, 1, 0.5, 0, 1, 1, 0.5, 0.5],
      CLASSES[1]: [0.5, 0, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
      CLASSES[2]: [0.5, 0.5, 0, 0.5, 0.5, 0.5, 0, 0, 0.5],
      CLASSES[3]: [0.5, 1, 0.5, 0.5, 0, 0.5, 0.5, 0.5, 0.5],
      CLASSES[4]: [0.5, 0.5, 0.5, 0.5, 0, 0, 0.5, 0.5, 0.5]}
NEW = ['L1-VERIFY', 'L2-CLOUDTEMP', 'L3-CUSTODY', 'L4-LIVINGLOGS', 'L5-SPECOPS', 'CHAOS']
NW = {CLASSES[0]: [1, 0.5, 0.5, 0.5, 0.5, 0.5],
      CLASSES[1]: [0.5, 1, 0, 0.5, 0.5, 0.5],
      CLASSES[2]: [0, 0.5, 1, 0.5, 0, 0.5],
      CLASSES[3]: [0, 0.5, 0.5, 1, 0.5, 0.5],
      CLASSES[4]: [0.5, 0.5, 0, 0.5, 1, 0.5]}
ALL = BASE + NEW
PD = dict(low=0.3, mid=0.5, high=0.7)
S['_inputs'] = dict(label='ASSUMED coverage weights (1 applies, 0.5 partial, 0 none) and per-layer detect chances', baseline_layers=BASE, new_layers=NEW,
                    baseline_weights=BW, new_weights=NW, detect_chance=PD,
                    note='K1..K4 baseline rows are the PRIVATE-DEEP-DEC10 rows C5, C2, C3, C4; K5 baseline row is new and ASSUMED (KILL weight 0 because an owner-only kill is human speed and is itself a lever; RECORD 0 because it is after the fact).')

# Shared-weak-point pairs from the trust-root audit (poorly-separated scenario sets these to 0.30)
SHARED = [('L1-VERIFY', 'L3-CUSTODY', 'same phone/PC for 2FA codes and the out-of-band Syldrun confirmation device'),
          ('L2-CLOUDTEMP', 'L5-SPECOPS', 'cloud-temp staging and the sealed jail on the same host OS / hypervisor / cloud tenant'),
          ('L2-CLOUDTEMP', 'L4-LIVINGLOGS', 'rolling memory and living logs in the same store with the same clock'),
          ('L4-LIVINGLOGS', 'L5-SPECOPS', 'spec ops bots triggered only by L4 detector feed'),
          ('L3-CUSTODY', 'L4-LIVINGLOGS', 'power/heat sensors bought through the same supply chain they are meant to watch'),
          ('L1-VERIFY', 'L5-SPECOPS', 'jail release decided through the same identity checks the attacker holds'),
          ('CHAOS', 'L1-VERIFY', 'one shared entropy / randomness source'), ('CHAOS', 'L2-CLOUDTEMP', 'one shared entropy source'),
          ('CHAOS', 'L3-CUSTODY', 'one shared entropy source (crew rotation draws)'), ('CHAOS', 'L4-LIVINGLOGS', 'one shared entropy source (timing jitter)'),
          ('CHAOS', 'L5-SPECOPS', 'one shared entropy source'),
          ('SHADOW', 'L2-CLOUDTEMP', 'shadow cloud and cloud temp on the same provider'),
          ('QUAR', 'L5-SPECOPS', 'old quarantine and new jail on the same sandbox engine'),
          ('RECORD', 'L4-LIVINGLOGS', 'tamper-evident record and living logs on the same storage'),
          ('KILL', 'L1-VERIFY', 'owner kill and tier-top verification on the same owner device')]
S['_shared_pairs'] = [dict(a=a, b=b, shared_weak_point=t) for a, b, t in SHARED]

N = 200000
rng = np.random.default_rng(41)
Z = rng.standard_normal((N, len(ALL)))

def copula_miss(qs, idx, R):
    Rs = R[np.ix_(idx, idx)]
    L = np.linalg.cholesky(Rs)
    lat = Z[:, idx] @ L.T
    th = norm.ppf(qs)
    hit = np.all(lat < th, axis=1)
    m = float(np.mean(hit)); se = math.sqrt(max(m * (1 - m), 0) / N)
    return m, se

def equi(rho, n):
    R = np.full((n, n), rho); np.fill_diagonal(R, 1.0); return R

def structured(bg, hi):
    R = equi(bg, len(ALL))
    for a, b, _ in SHARED:
        i, j = ALL.index(a), ALL.index(b); R[i, j] = R[j, i] = hi
    return R

RHOS = [0.0, 0.05, 0.10, 0.30]
Rst = structured(0.05, 0.30)
S['_structured_matrix_min_eigenvalue'] = r6(float(np.linalg.eigvalsh(Rst).min()))
res = {}
for cls in CLASSES:
    res[cls] = {}
    for case, p in PD.items():
        out = {}
        for tag, weights in (('baseline', BW[cls] + [0] * len(NEW)), ('with_5_layers_plus_chaos', BW[cls] + NW[cls]),
                             ('with_5_layers_no_chaos', BW[cls] + NW[cls][:5] + [0])):
            idx = [i for i, w in enumerate(weights) if w > 0]
            qs = [1 - p * weights[i] for i in idx]
            row = dict(layers_active=len(idx), effective_layers=sum(weights), independent_product=r6(float(np.prod(qs))))
            for rho in RHOS:
                beta = rho * min(qs) + (1 - rho) * float(np.prod(qs))
                m, se = copula_miss(qs, idx, equi(rho, len(ALL)))
                row['rho_%.2f' % rho] = dict(beta_factor=r6(beta), copula=r6(m), copula_se=r6(se))
            if tag != 'baseline':
                m, se = copula_miss(qs, idx, Rst)
                row['structured_bg0.05_shared0.30'] = dict(copula=r6(m), copula_se=r6(se))
            out[tag] = row
        res[cls][case] = out
S['STRESS-5CLASS'] = dict(label='MODELED (independent product, beta-factor common-shock, Gaussian copula Monte Carlo 200000 draws seed 41; all weights and detect chances ASSUMED; pointer only, not a catch rate)', classes=res)

# Improvement factors at mid detect chance
imp = {}
for cls in CLASSES:
    b = res[cls]['mid']['baseline']; a = res[cls]['mid']['with_5_layers_plus_chaos']
    d = {}
    for rho in RHOS:
        k = 'rho_%.2f' % rho
        d[k] = dict(beta_factor_x=r6(b[k]['beta_factor'] / a[k]['beta_factor']),
                    copula_x=(r6(b[k]['copula'] / a[k]['copula']) if a[k]['copula'] > 0 else None))
    imp[cls] = d
S['IMPROVEMENT-MID'] = dict(label='MODELED ratio baseline residual / after residual (mid detect 0.5 ASSUMED)', classes=imp)

# Learning-loop worst-case ceiling (same generic loop: worst floor 0.8 of band, safe half-band 0.5)
lc = {}
for cls in CLASSES:
    lc[cls] = {}
    for rname, r in (('weak_r0.85', 0.85), ('mid_r0.70', 0.70), ('strong_r0.50', 0.5)):
        row = {}
        for rho in RHOS:
            k = sum(NW[cls]) * (1 - rho)
            fl = 0.8 * r ** k
            row['rho_%.2f' % rho] = dict(k_eff=r6(k), worst_floor=r6(fl), worst_ceiling=r6(max(0.0, min(1.0, 1 - max(0.0, fl - 0.5)))))
        lc[cls][rname] = row
S['LEARN-CEILING'] = dict(label='MODELED (baseline worst-case ceiling 0.7 from PRIVATE-DEEP-DEC10 100-pass run; k_eff = sum of new-layer weights x (1 - rho) ASSUMED discount)', baseline_worst_ceiling=0.7, classes=lc)

# K5 timing: exponential hand-off with PUBLISHED median 22 s (shape ASSUMED)
def p_before(t, med=22.0): return 1 - 2 ** (-t / med)
k5 = dict(human_response=dict(), bot_intercept=dict())
for m in (1, 5, 15, 60): k5['human_response']['%d_min' % m] = r6(p_before(m * 60))
for s in (1, 2, 5, 10, 22): k5['bot_intercept']['%d_s' % s] = r6(p_before(s))
S['K5-HANDOFF-RACE'] = dict(label='MODELED (chance the hand-off finishes before containment; exponential shape ASSUMED, median 22 s PUBLISHED M-Trends 2026; response times ASSUMED)', **k5)
# DoS hijack exposure: share of live service lost per attacker-forced false trigger
dos = dict(global_shutoff=1.0)
for n in (10, 100, 1000):
    for m in (1, 10):
        if m <= n: dos['jail_%d_of_%d_sessions' % (m, n)] = r6(m / n)
S['K5-DOS-EXPOSURE'] = dict(label='MODELED (fraction of live service lost per forced trigger; session counts ASSUMED)', cases=dos)

# K4 chaos timing as channel noise: binary symmetric channel capacity 1 - H(p)
def H(p): return 0.0 if p in (0, 1) else -p * math.log2(p) - (1 - p) * math.log2(1 - p)
bits14 = 1.0 * 14 * 86400; bits122 = 1.0 * 122 * 86400
ch = {}
for p in (0.0, 0.1, 0.2, 0.3, 0.4, 0.45, 0.49):
    c = 1 - H(p)
    ch['crossover_%.2f' % p] = dict(capacity_fraction=r6(c), bytes_1bps_14d=r6(bits14 * c / 8), bytes_1bps_122d=r6(bits122 * c / 8))
S['K4-CHAOS-CHANNEL'] = dict(label='DERIVED/MODELED (Shannon BSC capacity; chaos jitter as bit-flip chance p ASSUMED; 1 bit/s TCSEC and 14 / 122 day dwell PUBLISHED)', cases=ch)
det = {}
for d in (0.1, 0.3, 0.5, 0.9):
    for p in (0.0, 0.3):
        c = 1 - H(p)
        det['daily_detect_%.1f__crossover_%.1f' % (d, p)] = dict(mean_days_to_detect=r6(1 / d), mean_bytes_leaked_1bps=r6(86400 * c / d / 8))
S['K4-SORTER-DETECT'] = dict(label='MODELED (1-bit sorter catches the leak each day with chance d ASSUMED; geometric wait)', cases=det)

# K2 random surprise checks vs dwell windows (cadence ASSUMED)
rs = {}
for yrs in (1, 2, 3):
    for dw in (14, 122, 393):
        rs['every_%dy__dwell_%dd' % (yrs, dw)] = r6(1 - math.exp(-dw / (365.0 * yrs)))
S['K2-SURPRISE-CHECK-HIT'] = dict(label='DERIVED (Poisson surprise checks, mean cadence ASSUMED; dwell PUBLISHED)', chance_at_least_one_check_in_window=rs,
                                 daily_check_note='daily comparison checks land 14 / 122 / 393 times inside those windows (DERIVED)')

# K3 chain of custody: tamper slipping through S build steps
cc = {}
for c in (0.01, 0.05):
    for kname, k in (('known_or_repeat_crews_k1.0', 1.0), ('blind_fresh_crews_k0.1', 0.1)):
        for dch in (0.9,):
            for dw in (0.0, 0.5):
                per = (c * (1 - c) * (1 - dch) + c * c * k) * (1 - dw)
                for st in (20, 50):
                    cc['c%.2f__%s__checker%.1f__covert%.1f__steps%d' % (c, kname, dch, dw, st)] = r6(1 - (1 - per) ** st)
S['K3-CUSTODY-COLLUSION'] = dict(label='MODELED (c = share of compromised staff ASSUMED; k = chance two compromised people coordinate ASSUMED; checker catch 0.9 and covert-watcher catch 0 / 0.5 ASSUMED)', chance_tamper_survives_build=cc)

# Friction
fr = {}
for a in (50, 200, 1000):
    for s in (2, 5, 10):
        fr['actions%d__verify%ds' % (a, s)] = r6(a * s / 60.0)
S['FRICTION-2WAY'] = dict(label='MODELED minutes per day spent on 2-way verification (action counts and seconds ASSUMED)', minutes_per_day=fr)
fp = {}
for name, bps in (('1Mbps', 1e6), ('100Mbps', 1e8), ('1Gbps', 1e9), ('10Gbps', 1e10)):
    for f in (1e-9, 1e-12, 1e-15):
        fp['%s__perbit_fa_%g' % (name, f)] = r6(bps * 86400 * f)
S['FRICTION-1BIT-FALSE-LOCKDOWN'] = dict(label='MODELED false lockdowns per day = bits per day x per-bit false-alarm chance (ASSUMED)', per_day=fp)
stg = {}
for name, bps in (('1Mbps', 1e6), ('100Mbps', 1e8), ('1Gbps', 1e9), ('10Gbps', 1e10)):
    for ov in (1, 8, 32):
        stg['%s__tag_bits_per_bit_%d' % (name, ov)] = r6(bps * 86400 * ov / 8 / 1e12)
S['STORAGE-1BIT-LOG'] = dict(label='MODELED TB per day of 1-bit log tags (tag bits per data bit ASSUMED; decimal TB)', TB_per_day=stg)
lat = {}
for ms in (5, 20, 50, 150):
    for a in (200, 1000, 10000):
        lat['added%dms__actions%d' % (ms, a)] = r6(ms * a / 1000.0)
S['LATENCY-CLOUDTEMP'] = dict(label='MODELED seconds per day added by cloud-temp staging (added ms per action and action counts ASSUMED)', seconds_per_day=lat)

S['_rules'] = dict(claim_text=False, catch_rates_claimed=False, red_teamed=False, weapon_numbers=0, nuclear_numbers=0, personal_info=False)
json.dump(S, open(OUT, 'w'), indent=1)
print('written', OUT, os.path.getsize(OUT))
