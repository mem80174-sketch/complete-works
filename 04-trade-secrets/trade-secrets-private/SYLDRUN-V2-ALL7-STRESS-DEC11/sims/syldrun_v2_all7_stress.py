#!/usr/bin/env python3
# PRIVATE SYLDRUN V2 ALL-7 STRESS RE-RUN DEC 11 2026 - sole inventor the project. No claim text. Not legal advice.
# Labels: [PUBLISHED] source figure as printed, [DERIVED] math on published, [MODELED] generic model output, [ASSUMED] placeholder input.
# Pointers only, never catch rates. Syldrun has never been red-teamed and no hardware bench test has been run. Defensive only.
# Reads the V1 run (SYLDRUN-5LAYER-STRESS-DEC11) READ-ONLY for the apples-to-apples check.
import json, math, os
import numpy as np
from scipy.stats import norm
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'SYLDRUN_V2_ALL7_STRESS.json')
V1JSON = os.path.join(HERE, '..', '..', 'SYLDRUN-5LAYER-STRESS-DEC11', 'sims', 'SYLDRUN_5LAYER_STRESS.json')
S = {}
def r6(x):
    if not isinstance(x, (int, float)) or x == 0: return x
    y = float('%.6g' % x)
    return x if (y == 1.0 and x != 1.0) else y   # never print a near-1 value as exactly 1

PUB = {
 'dbir2025_credential_abuse_initial_vector_pct': 22, 'dbir2025_third_party_share_pct': 30, 'dbir2025_confirmed_breaches': 12195,
 'ibm2025_malicious_insider_avg_cost_usd_millions': 4.92, 'ibm2025_supply_chain_avg_cost_usd_millions': 4.91,
 'ibm2025_global_avg_breach_cost_usd_millions': 4.44,
 'mtrends2026_median_dwell_days_2025': 14, 'mtrends2026_espionage_median_dwell_days': 122, 'mtrends2026_brickstorm_avg_dwell_days': 393,
 'mtrends2026_median_handoff_seconds_2025': 22,
 'tcsec_covert_acceptable_bps': 1, 'tcsec_covert_audit_bps': 0.1, 'tcsec_covert_high_bps': 100,
}
S['_published'] = dict(label='[PUBLISHED] carried unchanged from the V1 run SYLDRUN-5LAYER-STRESS-DEC11 (verified there)', values=PUB)

CLASSES = ['K1 insider / stolen admin credentials', 'K2 split-step allowed-looking multi-day dwell',
           'K3 supply-chain / firmware / day-one sleeper chip', 'K4 timing / resource / 1-bit side-channel exfiltration',
           'K5 sub-22 s hand-off + attacker-triggered DoS shutoff hijack']
BASE = ['MARK', 'ONEWAY', 'DECOY', 'QUAR', 'KILL', 'RECORD', 'BAIT327', 'OBS302', 'SHADOW']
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
S['_inputs'] = dict(label='[ASSUMED] coverage weights (1 applies, 0.5 partial, 0 none) and per-layer detect chances, identical to V1 so V1 vs V2 is apples-to-apples',
                    baseline_layers=BASE, new_layers=NEW, baseline_weights=BW, new_weights=NW, detect_chance=PD,
                    shared_pairs=[dict(a=a, b=b, shared_weak_point=t) for a, b, t in SHARED],
                    v2_choice='V2 keeps the same layer set and weights as V1; the 7 fixes and additions change the correlation structure (separation) and add separate stage models (probation, jail release, bootstrap). No credit is given in the copula for extra detection from the new stages, so the copula gain is separation only.')

N = 200000
rng = np.random.default_rng(41)
Z = rng.standard_normal((N, len(ALL)))

def copula_miss(qs, idx, R):
    L = np.linalg.cholesky(R[np.ix_(idx, idx)])
    lat = Z[:, idx] @ L.T
    hit = np.all(lat < norm.ppf(qs), axis=1)
    m = float(np.mean(hit)); se = math.sqrt(max(m * (1 - m), 0) / N)
    return m, se

def equi(rho, n):
    R = np.full((n, n), rho); np.fill_diagonal(R, 1.0); return R

def structured(bg, hi):
    R = equi(bg, len(ALL))
    for a, b, _ in SHARED:
        i, j = ALL.index(a), ALL.index(b); R[i, j] = R[j, i] = hi
    return R

def beta(rho, qs): return rho * min(qs) + (1 - rho) * float(np.prod(qs))

RV1 = structured(0.05, 0.30)
S['_structured_matrix_min_eigenvalue_V1'] = r6(float(np.linalg.eigvalsh(RV1).min()))
V2BG = [0.02, 0.05, 0.10]
V1 = json.load(open(V1JSON))
res = {}; check = []
for cls in CLASSES:
    res[cls] = {}
    for case, p in PD.items():
        w = BW[cls] + NW[cls]
        idx = [i for i, x in enumerate(w) if x > 0]
        qs = [1 - p * w[i] for i in idx]
        m1, se1 = copula_miss(qs, idx, RV1)
        wb = BW[cls] + [0] * len(NEW); ib = [i for i, x in enumerate(wb) if x > 0]; qb = [1 - p * wb[i] for i in ib]
        mb, _ = copula_miss(qb, ib, equi(0.05, len(ALL)))
        ref = V1['STRESS-5CLASS']['classes'][cls][case]
        check.append(dict(cls=cls, detect=case, v1_structured_recomputed=r6(m1), v1_structured_stored=ref['with_5_layers_plus_chaos']['structured_bg0.05_shared0.30']['copula'],
                          v1_005_recomputed=r6(copula_miss(qs, idx, equi(0.05, len(ALL)))[0]), v1_005_stored=ref['with_5_layers_plus_chaos']['rho_0.05']['copula']))
        row = dict(layers_active=len(idx), effective_layers=sum(w), independent_product=r6(float(np.prod(qs))),
                   baseline9_rho0_05=dict(copula=r6(mb), beta_factor=r6(beta(0.05, qb))),
                   V1_structured_bg0_05_shared0_30=dict(copula=r6(m1), copula_se=r6(se1)),
                   V1_equi_rho0_30_for_reference=dict(copula=r6(copula_miss(qs, idx, equi(0.30, len(ALL)))[0]), beta_factor=r6(beta(0.30, qs))))
        for bg in V2BG:
            m, se = copula_miss(qs, idx, equi(bg, len(ALL)))
            row['V2_all_pairs_rho%.2f' % bg] = dict(copula=r6(m), copula_se=r6(se), beta_factor=r6(beta(bg, qs)))
        v2 = row['V2_all_pairs_rho0.05']['copula']
        row['gain_V1_over_V2_copula_rho0.05'] = r6(m1 / v2)
        row['gain_V1_over_V2_copula_rho0.02'] = r6(m1 / row['V2_all_pairs_rho0.02']['copula'])
        row['gain_V1_over_V2_copula_rho0.10'] = r6(m1 / row['V2_all_pairs_rho0.10']['copula'])
        row['cost_of_leaving_pairs_joined_V1_over_separated'] = r6(m1 / row['V2_all_pairs_rho0.05']['copula'])
        row['gain_baseline9_over_V1'] = r6(mb / m1)
        row['gain_baseline9_over_V2_rho0.05'] = r6(mb / v2)
        res[cls][case] = row
S['V1-VS-V2-CORRELATION'] = dict(label='[MODELED] Gaussian copula Monte Carlo 200000 draws seed 41, same draws for every row; V1 = 5 new layers + chaos with background rho 0.05 and the 15 flagged shared pairs at rho 0.30; V2 = same layers, all pairs at rho 0.05 (sensitivity 0.02 / 0.10). Weights and detect chances [ASSUMED], identical to V1.', classes=res)
S['_V1_REPRODUCTION_CHECK'] = dict(label='recomputed vs stored V1 JSON (must match exactly)', all_match=all(c['v1_structured_recomputed'] == c['v1_structured_stored'] and c['v1_005_recomputed'] == c['v1_005_stored'] for c in check), rows=check)

# Learning-loop worst-case ceiling, same generic loop as V1
lc = {}
for cls in CLASSES:
    lc[cls] = {}
    for rname, r in (('weak_r0.85', 0.85), ('mid_r0.70', 0.70), ('strong_r0.50', 0.5)):
        row = {}
        for tag, rho in (('V2_rho0.02', 0.02), ('V2_rho0.05', 0.05), ('V2_rho0.10', 0.10), ('V1_rho0.30', 0.30)):
            k = sum(NW[cls]) * (1 - rho); fl = 0.8 * r ** k
            row[tag] = dict(k_eff=r6(k), worst_ceiling=r6(max(0.0, min(1.0, 1 - max(0.0, fl - 0.5)))))
        lc[cls][rname] = row
S['LEARN-CEILING'] = dict(label='[MODELED] same generic learning loop as V1 (baseline worst-case ceiling 0.7); k_eff = sum of new-layer weights x (1 - rho), [ASSUMED] discount. V1 structured case is not a single rho, so V1 is shown at its shared-pair rho 0.30 as the pessimistic bound.', baseline_worst_ceiling=0.7, classes=lc)

# ---------------- 1-year Cloud Temp probation + sacrificial burn-in clone ----------------
def p_trig(T, D): return 1 - 2 ** (-T / D)   # trigger delay exponential, median D
DW = [('14d_global_median', 14), ('122d_espionage_median', 122), ('393d_upper_tail_avg', 393)]
WIN = [14, 122, 365]
prob = {}
for name, D in DW:
    for T in WIN:
        prob['%s__window_%dd' % (name, T)] = dict(trigger_inside_window_caught_in_clone=r6(p_trig(T, D)), still_dormant_at_handover=r6(1 - p_trig(T, D)))
S['PROBATION-TRIGGER-IN-CLONE'] = dict(label='[MODELED] chance a sleeper/espionage payload triggers while still inside Cloud Temp probation + sacrificial burn-in clone, so it fires in the clone and never reaches live Syldrun. Trigger delay exponential with the [PUBLISHED] dwell figure as median (shape [ASSUMED]; dwell used as a stand-in for time-to-trigger, [ASSUMED] equivalence). 365-day window = project 1-year probation [DERIVED 365 = 1 x 365]. Assumes the payload cannot tell the clone from live Syldrun (full emulation); a clone-aware payload is the honest limit.',
    windows=prob,
    ratios_365_vs_14={name: r6(p_trig(365, D) / p_trig(14, D)) for name, D in DW},
    ratios_365_vs_122={name: r6(p_trig(365, D) / p_trig(122, D)) for name, D in DW})

# Patient sleeper: waits for promotion to live Syldrun. Only checks can catch it during probation.
pat = {}
for d in (0.001, 0.005, 0.01, 0.02):
    for T in WIN:
        pat['daily_detect_%.3f__window_%dd' % (d, T)] = r6(1 - (1 - d) ** T)
S['PROBATION-PATIENT-SLEEPER-DAILY'] = dict(label='[MODELED] patient sleeper that never triggers before reaching live Syldrun; caught only by daily comparison checks in Cloud Temp, each with chance d [ASSUMED]. Geometric.', caught=pat)
sur = {}
for yrs in (1, 2, 3):
    for T in WIN:
        sur['every_%dy__window_%dd' % (yrs, T)] = r6(1 - math.exp(-T / (365.0 * yrs)))
S['PROBATION-SURPRISE-CHECK-HIT'] = dict(label='[DERIVED] Poisson surprise checks, mean cadence [ASSUMED] every 1 / 2 / 3 years (project: every few years or less); chance at least one lands inside the window.', chance=sur)
comb = {}
for d in (0.001, 0.005, 0.01, 0.02):
    for yrs in (1, 2, 3):
        comb['daily_%.3f__surprise_every_%dy__365d' % (d, yrs)] = r6(1 - (1 - d) ** 365 * math.exp(-365 / (365.0 * yrs)))
S['PROBATION-PATIENT-SLEEPER-DAILY-PLUS-SURPRISE'] = dict(label='[MODELED] patient sleeper caught by daily checks (d [ASSUMED]) or surprise checks (cadence [ASSUMED]) within 365 days, independent.', caught=comb)
# Mixed: fraction f of payloads patient
mix = {}
for name, D in DW:
    for f in (0.1, 0.25, 0.5):
        for d in (0.005, 0.01):
            trig = p_trig(365, D); pt = 1 - (1 - d) ** 365
            caught = (1 - f) * trig + f * pt
            mix['%s__patient_share_%.2f__daily_%.3f' % (name, f, d)] = dict(caught_in_probation=r6(caught), reaches_live_undetected=r6(1 - caught))
S['PROBATION-MIXED'] = dict(label='[MODELED] share f of payloads [ASSUMED] are patient (never self-trigger in the clone); the rest trigger with the dwell-median delay. 365-day probation.', cases=mix)
S['PROBATION-FACILITY-ISOLATION'] = dict(label='design only, not modeled as a number: sacrificial clone scaled to its own physically separate underground facility, with RF/Faraday shielding and separate power (project , 12:43 AM, ); Cloud Temp keeps its own living logs and its own clock, separate from the vault-room logs and clock (2:09 / ). These support the separation assumption behind V2 rho 0.05; the real rho is unmeasured.')

# ---------------- Jail release: stolen-credential / coerced release ----------------
# Factors, each an [ASSUMED] chance that the attacker/coercer gets past that one gate.
F = dict(
  stolen_single_identity_check=dict(low=0.5, mid=0.8, high=0.95),
  confirm_3_devices_3_ways=dict(low=0.01, mid=0.05, high=0.2),
  clean_evidence_gate=dict(low=0.05, mid=0.2, high=0.5),
  review_window_remaining=dict(),
  single_use_inperson_card=dict(low=0.01, mid=0.05, high=0.2),
  rotating_challenge_response=dict(low=0.001, mid=0.01, high=0.05))
DDR = dict(low=0.2, mid=0.1, high=0.05)   # per-day chance review catches a bad release; 'low' column = best case
for c in ('low', 'mid', 'high'):
    F['review_window_remaining'][c] = {str(W): (1 - DDR[c]) ** W for W in (3, 7, 14, 30)}
jail = {}
for c in ('low', 'mid', 'high'):
    v1_old = F['stolen_single_identity_check'][c]            # V1 rule: release once verified clean, immediate ()
    v1_3d = v1_old * F['confirm_3_devices_3_ways'][c]        # + 2-3 day card (), card by mail or pickup
    up = F['confirm_3_devices_3_ways'][c] * F['clean_evidence_gate'][c] * F['single_use_inperson_card'][c] * F['rotating_challenge_response'][c]
    row = dict(V1_identity_only_immediate=r6(v1_old), V1_plus_3dev_and_2to3day_card_mailed_or_pickup=r6(v1_3d))
    for W in (3, 7, 14, 30):
        row['V2_all_gates_window_%dd' % W] = r6(up * F['review_window_remaining'][c][str(W)])
    row['V2_gain_vs_V1_identity_only_7d'] = r6(v1_old / row['V2_all_gates_window_7d'])
    row['V2_gain_vs_V1_identity_only_30d'] = r6(v1_old / row['V2_all_gates_window_30d'])
    # coerced legitimate user: passes identity and devices; held by evidence gate, window, card, code
    co = F['clean_evidence_gate'][c] * F['single_use_inperson_card'][c] * F['rotating_challenge_response'][c]
    for W in (7, 30):
        row['coerced_user_V2_window_%dd' % W] = r6(co * F['review_window_remaining'][c][str(W)])
    row['coerced_user_V1_immediate'] = 1.0
    jail[c] = row
S['JAIL-RELEASE'] = dict(label='[MODELED] escape chance of a jailed malicious session through the release path. Every per-gate bypass chance is [ASSUMED] (low = best case, high = worst case); gates treated independent (independence [ASSUMED]); product of gate bypass chances. V1 = release once verified clean, immediately (project ). Intermediate = 3 devices / 3 ways + 2-3 day card, mailed or pickup (). V2 = 3 separate devices + 3 separate ways + clean Spec Ops jail behavior, 1-bit log and living log + 7 to 30 day review + single-use jail-ID-bound in-person card with short expiry + rotating challenge-response code ().',
    assumed_gate_bypass=F, per_day_review_catch=dict(label='[ASSUMED]', values=DDR), cases=jail,
    coerced_note='Coerced legitimate user passes identity and device checks by definition, so V1 immediate release lets the jailed item out (1.0); V2 holds it behind evidence, window, in-person card and rotating code.')
# window vs patient payload: time bought, not detection
S['JAIL-RELEASE-WINDOW-NOTE'] = 'The 7 to 30 day window only helps if review actually looks; per-day review catch is [ASSUMED]. Longer window = more staff and brain review passes [DERIVED count only].'

# ---------------- Bonus #7: 3-lockbox US-sourced day-one bootstrap ----------------
boot = {}
for c in (0.01, 0.05, 0.10):
    for k in (0.1, 1.0):
        one = c
        three = c ** 3 * k
        for tname, tm in (('testers2_miss0.1', 0.1 ** 2), ('testers3_miss0.1', 0.1 ** 3), ('testers2_miss0.3', 0.3 ** 2)):
            for wname, wm in (('witness_shadow_miss_0.3', 0.3), ('witness_shadow_miss_0.1', 0.1)):
                boot['c%.2f__k%.1f__%s__%s' % (c, k, tname, wname)] = dict(single_build=r6(one), three_builds_match=r6(three),
                    plus_readonly_testers=r6(three * tm), plus_testers_witnesses_shadow_seals=r6(three * tm * wm))
    # common upstream cause: vetted US sources share one root with chance u
    for u in (0.1, 0.5):
        boot['c%.2f__common_upstream_u%.1f' % (c, u)] = dict(three_builds_match_with_common_cause=r6(u * c + (1 - u) * c ** 3))
S['BOOTSTRAP-3-LOCKBOX'] = dict(label='[MODELED] chance a single-vendor/compiler sleeper is in the approved first trusted software/device. c = per-build compromise chance [ASSUMED]; k = chance compromised builds from different hardware/compilers carry the SAME sleeper so the bit-for-bit match still passes (k 1.0 conservative, 0.1 [ASSUMED]); tester miss per person 0.1 / 0.3 and witness + shadow + multi-seal miss 0.3 / 0.1 [ASSUMED]; u = chance the 3 vetted US sources share one compromised upstream root [ASSUMED]. Single build = one lockbox with no cross-match (V1 open bootstrap).',
    cases=boot,
    summary_mid={('c%.2f' % c): dict(single_build=r6(c), three_builds_k1=r6(c ** 3), three_builds_k1_testers2_witness=r6(c ** 3 * 0.01 * 0.3),
                                    ratio_single_over_three_k1=r6(1 / c ** 2), common_upstream_u0_1=r6(0.1 * c + 0.9 * c ** 3)) for c in (0.01, 0.05, 0.10)})

# ---------------- Triad and crypto agility (design, counted not scored) ----------------
S['TRIAD-AND-CRYPTO'] = dict(label='design facts from project notes; no catch-rate credit claimed',
    triad='Police / FBI / Spec Ops security-only brain triads (3 of each) plus one chaos source per layer/source with its own mini-brain and observer; every observer feeds the air-gapped triad strictly one-way (project 2:21 AM, ). Modeled only through separation (chaos pairs moved from rho 0.30 to 0.05).',
    crypto='Day-one crypto-agility: swappable post-quantum modules (NIST ML-KEM / ML-DSA) layered with AES-256; future plug-in slots for QRNG per-source entropy and QKD inter-facility fiber (3:00 / ). Not scored: no quantum-break timeline is assumed.')
S['_rules'] = dict(claim_text=False, catch_rates_claimed=False, red_teamed=False, hardware_bench_tested=False, personal_info=False)
json.dump(S, open(OUT, 'w'), indent=1)
print('written', OUT, os.path.getsize(OUT), 'V1 reproduction all_match =', S['_V1_REPRODUCTION_CHECK']['all_match'])
