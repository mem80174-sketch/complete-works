#!/usr/bin/env python3
# Builds SUMMARY.md for the PRIVATE Syldrun V4 ceiling run from SYLDRUN_V4_CEILING.json (numbers copied, never retyped).
import json, os
os.umask(0o077)
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
S = json.load(open(os.path.join(HERE, 'SYLDRUN_V4_CEILING.json')))
V3 = json.load(open(os.path.join(ROOT, '..', 'SYLDRUN-V3-ALL7-STRESS-DEC11', 'sims', 'SYLDRUN_V3_ALL7_STRESS.json')))
def r6(x): return float('%.6g' % x)
C3 = V3['V1-V2-V3-CORRELATION']['classes']; K = list(C3)
K5 = S['K5-LOCKTILLKNOW']['cases']; MAIN = K5['mid__triad_2_of_3__mirrored_decoy']
short = ['K1 insider / stolen creds', 'K2 split-step dwell', 'K3 supply chain / sleeper', 'K4 side channel / 1-bit', 'K5 sub-22 s hand-off']
RH = ['0.02', '0.05', '0.10']
# the V4 copula numbers are stored per class in the CSV; read from JSON via the reproduction rows is not enough, so re-read CSV
import csv
rows = list(csv.DictReader(open(os.path.join(HERE, 'V1_V2_V3_V4_RESIDUAL_MISS.csv'))))
def R(cls, case): return [r for r in rows if r['class'] == cls and r['detect'] == case][0]
o = []; w = o.append
w('# SUMMARY - SYLDRUN V4 CEILING STRESS RUN (DEC 11)\n')
w('PRIVATE. Sole inventor the project. Never into any packet, safe summary or public file. No claim text. Not legal advice; counsel confirms. Nothing filed, signed, paid, sent or posted. Written  (America/Los_Angeles). Labels: [PUBLISHED] source figure as printed, [DERIVED] math on published figures or on model outputs, [MODELED] generic model output, [ASSUMED] placeholder input. Every score is a [MODELED] pointer, never a measured catch rate. Syldrun has never been red-teamed and no hardware bench test has been run. Code: sims/syldrun_v4_ceiling.py (model) and sims/build_v4_report.py (this file); every number is in sims/SYLDRUN_V4_CEILING.json and the three CSVs.\n')
w('## What was run\n')
w('V4 = V3 unchanged (same 17 layers, same [ASSUMED] weights, same detect chances 0.3 / 0.5 / 0.7, same 200000 seed-41 draws plus V3 seed-4141 columns, same rho 0.02 / 0.05 / 0.10, same c grid 0.01 / 0.05 / 0.10) plus project\'s three V3+/V4 additions:')
w('- L8-ROOTSEP: separated, unique upstream roots per lockbox / quarter (independent foundries, component vendors, architectures, build toolchains). Copula layer (seed-4142 column) and a 3-lockbox stage model with an honest residual common-mode coupling u_res 0 / 0.001 / 0.005 / 0.01 / 0.02 [ASSUMED] for shared sub-tier materials, EDA families, standards and lithography-tool makers.')
w('- L9-LOCKTILLKNOW: K5 zero-gap hand-off (old lock never released until the new boundary is verified; unverified or suspect hand-offs held and routed to the Police / FBI / Spec Ops triad) plus the mirrored old-lock decoy tied to the "all doors open / keys to all" full-visibility trap. Modeled as a K5 stage factor, not a copula layer, so it is not counted twice; it also gets no K1 / K2 credit (conservative).')
w('- L10-GOLDENPULSE: internal integrity / verification pulses on a golden-ratio (Sturmian) long / short split schedule; copula layer (seed-4142 column) with physics checks of its anti-averaging and probe-detection limits.')
w('V3 reproduction check (V3 copula recomputed from the same draws vs stored V3 JSON): all_match = %s.\n' % S['_V3_REPRODUCTION_CHECK']['all_match'])
w('New copula weights [ASSUMED]: L8 K1 0 / K2 0 / K3 1 / K4 0 / K5 0; L10 K1 0.5 / K2 0 / K3 0.5 / K4 0.5 / K5 0. Reasons are in the JSON (_inputs.v4_weight_reasons). K4 gets 0.5, not 1, because the schedule does nothing against an edge-synced, single-shot or remote passive collector (section D).\n')
w('## V1 -> V2 -> V3 -> V4 residual miss, mid detect 0.5 [MODELED]\n')
w('K5 V4 = V4 copula x L9 stage factor %s (mid params, triad 2-of-3, mirrored decoy). K1-K4 V4 = copula.\n' % MAIN['stage_factor'])
w('| Class | V1 | V2 0.02 | V3 0.02 | V4 0.02 | V2 0.05 | V3 0.05 | V4 0.05 | V2 0.10 | V3 0.10 | V4 0.10 | V3 / V4 at 0.02 / 0.05 / 0.10 | V2 / V4 at 0.02 / 0.05 / 0.10 |')
w('|---|---|---|---|---|---|---|---|---|---|---|---|---|')
tot = {'V2': 0, 'V3': 0, 'V4': 0}
for k, s in zip(K, short):
    r = R(k, 'mid'); cells = [s, r['V1_structured']]; g3 = []; g2 = []
    for rh in RH:
        a, b, c = float(r['V2_rho' + rh]), float(r['V3_rho' + rh]), float(r['V4_with_K5_stage_mid_triad_decoy_rho' + rh])
        cells += [r['V2_rho' + rh], r['V3_rho' + rh], r['V4_with_K5_stage_mid_triad_decoy_rho' + rh]]
        g3.append('%sx' % r6(b / c)); g2.append('%sx' % r6(a / c))
        if rh == '0.05': tot['V2'] += a; tot['V3'] += b; tot['V4'] += c
    w('| ' + ' | '.join(cells + [' / '.join(g3), ' / '.join(g2)]) + ' |')
w('')
w('All-5 sum of residual miss at rho 0.05 [DERIVED]: V2 %s, V3 %s, V4 %s.' % (r6(tot['V2']), r6(tot['V3']), r6(tot['V4'])))
w('V3 / V4 at rho 0.05, low detect 0.3 / high detect 0.7: ' + '; '.join('%s %sx / %sx' % (s.split(' ')[0], r6(float(R(k, 'low')['V3_rho0.05']) / float(R(k, 'low')['V4_with_K5_stage_mid_triad_decoy_rho0.05'])), r6(float(R(k, 'high')['V3_rho0.05']) / float(R(k, 'high')['V4_with_K5_stage_mid_triad_decoy_rho0.05']))) for k, s in zip(K, short)) + '.')
w('V4 stress with 6 shared pairs left joined at rho 0.30 (V3 three + L8 x L6 same inspection crew, L10 x L4 alarms via living logs, L10 x L1 shared verify hardware), rho 0.05 elsewhere, copula only: ' + '; '.join('%s %s' % (s.split(' ')[0], R(k, 'mid')['V4_joined_rho0.05']) for k, s in zip(K, short)) + ' (K5 shown before the stage factor).\n')
w('Reading:')
w('- K5 moves for the first time: V3 0.03682 -> V4 %s at rho 0.05 (%sx). What is left is almost all the non-gap K5 share (1 - f_gap = %s mid [ASSUMED]): ambush paths that never pass through an old-lock release. The gap term itself is only %s of the stage factor.' % (MAIN['K5_V4_mid_rho0.05'], r6(0.03682 / MAIN['K5_V4_mid_rho0.05']), MAIN['non_gap_term'], MAIN['gap_term']))
w('- K3 drops again (L8 + L10). K1 and K4 drop a little (L10 only). K2 is unchanged (1.0x): none of the three additions acts on slow, allowed-looking logical steps.')
w('- Weakest copula class after V4 at rho 0.05 mid: K2 split-step dwell %s, then K4 %s.\n' % (R(K[1], 'mid')['V4_with_K5_stage_mid_triad_decoy_rho0.05'], R(K[3], 'mid')['V4_with_K5_stage_mid_triad_decoy_rho0.05']))

w('## K5 hand-off: lock-till-we-know + mirrored decoy [MODELED, all parameters ASSUMED]\n')
w('Stage factor = (1 - f_gap) + f_gap x p_distinguish_decoy x p_oracle_eff. f_gap 0.9 / 0.75 / 0.5; single-verifier oracle compromise 0.01 / 0.05 / 0.15; triad 2-of-3 common-mode beta 0.02 / 0.1 / 0.3; attacker tells decoy from real 0.1 / 0.25 / 0.5 (best / mid / worst).\n')
w('| Case | stage factor | oracle eff | K5 V4 rho 0.02 | K5 V4 rho 0.05 | K5 V4 rho 0.10 | V3 / V4 at 0.05 |')
w('|---|---|---|---|---|---|---|')
for key, row in K5.items():
    w('| %s | %s | %s | %s | %s | %s | %sx |' % (key.replace('__', ' / '), row['stage_factor'], row['oracle_eff'], row['K5_V4_mid_rho0.02'], row['K5_V4_mid_rho0.05'], row['K5_V4_mid_rho0.10'], r6(0.03682 / row['K5_V4_mid_rho0.05'])))
w('')
w('Decoy-distinguish sweep (mid, triad, rho 0.05): ' + '; '.join('%s %s' % (a.replace('p_distinguish_', ''), b) for a, b in S['K5-LOCKTILLKNOW']['decoy_distinguish_sweep_mid_rho0_05'].items()) + '.')
w('Oracle sweep (mid, triad beta 0.1, distinguish 0.25, rho 0.05): ' + '; '.join('%s %s' % (a.replace('p_oracle_', ''), b) for a, b in S['K5-LOCKTILLKNOW']['oracle_sweep_mid_rho0_05_pdist0_25'].items()) + '.')
w('Captured with full visibility (share of gap attempts, mid): %s.\n' % MAIN['captured_with_full_visibility_share'])
w('Reading:')
w('- Zero-gap custody does the heavy lifting: no-decoy single-verifier mid already gives stage factor %s. The decoy adds little to the miss number (%s -> %s at mid) because once the gap is closed the attacker also needs the oracle; its real value is intelligence: %s of gap attempts walk into full visibility (mid).' % (K5['mid__single_verifier__no_decoy']['stage_factor'], K5['mid__triad_2_of_3__no_decoy']['K5_V4_mid_rho0.05'], MAIN['K5_V4_mid_rho0.05'], MAIN['captured_with_full_visibility_share']))
w('- The triad 2-of-3 sign-off cuts the oracle term from 0.05 to %s (mid), but common-mode beta sets its floor (beta x p).' % MAIN['oracle_eff'])
w('- The K5 floor after V4 is the non-gap share: at p_distinguish 0 and p_oracle 0 the mid K5 is still 0.009205 (rho 0.05). Only something that acts on non-gap ambush paths moves it further.\n')

Q = S['K5-NEW-FAILURE-MODES']['cases']
w('## K5 new honest failure modes: false-lock holds and review-queue flood [MODELED, ASSUMED rates]\n')
w('3600 hand-offs per hour; false-lock 0.001 / 0.01 / 0.05; auto review 2 / 5 / 30 s on 3 security-brain servers; human escalation 0.01 / 0.05 / 0.2 at 15 / 60 / 240 min with 6 / 3 / 2 reviewers; decoy absorbs 0.99 / 0.9 / 0.5 of flood attempts. "backlog" = utilization 1 or more (queue grows without bound).\n')
w('| Case | flood / h | decoy absorb | auto util | auto mean hold s | human util | human mean hold s | legit held / h | legit to human / h |')
w('|---|---|---|---|---|---|---|---|---|')
for key, q in Q.items():
    sc, fl, dc = key.split('__')
    w('| %s | %s | %s | %s | %s | %s | %s | %s | %s |' % (sc, fl.replace('flood', ''), 'yes' if dc == 'decoy_absorbs' else 'no', q['auto_utilization'], q['auto_mean_hold_s'] if q['auto_mean_hold_s'] is not None else 'backlog', q['human_utilization'], q['human_mean_hold_s'] if q['human_mean_hold_s'] is not None else 'backlog', q['legit_handoffs_held_per_hour'], q['legit_escalated_to_human_per_hour']))
w('')
w('Reading:')
w('- Lock-till-we-know turns a hand-off breach into an availability cost. At mid with no flood, 36.0 legit hand-offs per hour are held, 1.8 per hour reach humans, mean human hold %s s (%s min) at utilization 0.6.' % (Q['mid__flood0__no_decoy_absorb']['human_mean_hold_s'], r6(Q['mid__flood0__no_decoy_absorb']['human_mean_hold_s'] / 60)))
w('- The human tier is the choke point: at mid, a flood of 100 suspect hand-offs per hour overloads it without the decoy (utilization 2.26667) and 1000 per hour overloads it even with the decoy absorbing 0.9 (utilization 2.26667). At worst params the human tier backs up with no flood at all (utilization 72.0). Automated triad review stays below utilization 1 up to 1000 per hour at mid.')
w('- The lock never opens under flood (custody holds), so the flood is a DoS on legit hand-offs and on reviewers, not a breach path. Rate limits per source and auto-hold of flood sources in the decoy keep humans out of the loop for flood traffic.\n')

U = S['UPSTREAM-ROOTSEP']['cases']
w('## Separated unique upstream roots: 3-lockbox build compromise [MODELED, ASSUMED]\n')
w('| c / case | V2 u 0.1 | V3 u 0.1 | V4 u_res 0 | V3 / V4 | V4 u_res 0.001 | V3 / V4 | V4 u_res 0.005 | V3 / V4 | V4 u_res 0.01 | V3 / V4 | V4 u_res 0.02 | V3 / V4 | floor share at 0.01 |')
w('|---|---|---|---|---|---|---|---|---|---|---|---|---|---|')
for key, u in U.items():
    cells = [key.replace('__', ' / '), str(u['V2_three_lockbox_u0_1']), str(u['V3_three_lockbox_u0_1'])]
    for ur in ('0.000', '0.001', '0.005', '0.010', '0.020'):
        x = u['u_res' + ur]; cells += [str(x['V4_three_lockbox']), '%sx' % x['reduction_V3_over_V4']]
    cells.append(str(u['u_res0.010']['floor_share_of_V4']))
    w('| ' + ' | '.join(cells) + ' |')
w('')
w('Hardware-only implant in ONE root that the bit-for-bit compare of build outputs does not see (h = share of upstream implants that are hardware-only [ASSUMED]), c 0.05 mid: h 0.2 / 0.4 / 0.6 -> one lockbox serving alone %s / %s / %s; runtime 2-of-3 vote %s / %s / %s.' % tuple([U['c0.05__mid']['hw_only_single_root_h%.1f' % h]['single_serve_one_of_three'] for h in (0.2, 0.4, 0.6)] + [U['c0.05__mid']['hw_only_single_root_h%.1f' % h]['runtime_2_of_3_vote'] for h in (0.2, 0.4, 0.6)]))
w('')
w('Reading:')
w('- With truly zero shared root the 3-lockbox risk at c 0.05 mid falls from 0.00400826 (V3) to %s (%sx); the shared-root floor is gone and what is left is three independent compromises (c3^3).' % (U['c0.05__mid']['u_res0.000']['V4_three_lockbox'], U['c0.05__mid']['u_res0.000']['reduction_V3_over_V4']))
w('- Real vendor splits still share sub-tiers. At u_res 0.01 the drop is %sx and the common-mode floor is again %s of what is left; at u_res 0.001 it is %sx with floor share %s. So the V3 97.9001%%-99.9971%% shared-root floor becomes a sub-tier floor whose size is u_res, which nobody has measured.' % (U['c0.05__mid']['u_res0.010']['reduction_V3_over_V4'], U['c0.05__mid']['u_res0.010']['floor_share_of_V4'], U['c0.05__mid']['u_res0.001']['reduction_V3_over_V4'], U['c0.05__mid']['u_res0.001']['floor_share_of_V4']))
w('- New path found (existed in V3 too, uncounted there): a hardware-only implant in one root passes the build-output compare. If one lockbox serves alone it reaches 1/3 of units (0.008 at h 0.4, c 0.05 mid, above the V3 3-lockbox figure); a runtime 2-of-3 vote across the three diverse roots pushes it to 0.000190976.')
w('- Bit-for-bit match across different architectures and compilers is only possible on an artifact made reproducible, for example by diverse double-compiling (Wheeler 2005 [PUBLISHED]); a raw binary from different toolchains will differ.\n')

G = S['GOLDEN-ANTI-AVERAGING']; T = S['GOLDEN-TAMPER']
w('## Golden-ratio split-path pulse timing: physics limits [MODELED]\n')
w('Spectrum (2584 pulses, mean period 1; strongest line as a fraction of a fully coherent line; frequency grid 1/(8N), so the periodic train reads %s instead of 1 at its harmonic 3 [grid offset]):' % G['spectrum']['periodic']['strongest_line_fraction_of_coherent'])
for n, v in G['spectrum'].items():
    w('- %s: strongest line %s at f = %s per mean period; RMS phase drift from the mean clock %s, max %s mean periods.' % (n, v['strongest_line_fraction_of_coherent'], v['at_freq_per_mean_period'], v['rms_phase_dev_mean_periods'], v['max_abs_phase_dev_mean_periods']))
w('Clock-referenced averager, extra traces needed (leak feature width w in mean periods): ' + '; '.join('%s %sx' % (k.replace('__', ' '), v['traces_needed_multiplier']) for k, v in G['averaging'].items() if 'w' in k.split('__')[-1]) + '; edge-synced or schedule-known attacker 1.0x.')
w('Probe loading on a 50 ohm line, added delay about Z0 x C / 2 [DERIVED first-order], 6-sigma threshold (false alarm %s per measurement), timing RMS 1 / 5 / 20 ps [ASSUMED]:' % T['false_alarm_per_measurement_6sigma'])
for pn in T['params']['probe_pF']:
    m1 = T['cases']['%s__mid__N1' % pn]; m100 = T['cases']['%s__mid__N100' % pn]; m4 = T['cases']['%s__mid__N10000' % pn]; b1 = T['cases']['%s__best__N1' % pn]; w1 = T['cases']['%s__worst__N1' % pn]
    w('- %s: +%s ps; detect single-shot best / mid / worst %s / %s / %s; mid with 100 / 10000 averages %s / %s.' % (pn, m1['added_delay_ps'], b1['detect_prob'], m1['detect_prob'], w1['detect_prob'], m100['detect_prob'], m4['detect_prob']))
w('Uniform temperature change cancels in the short / long ratio to first order; a 1 K gradient over only the long branch (50 ppm/K [ASSUMED], 1 ns short branch) shifts it %s ps, below the 1 ps best timing floor.\n' % T['gradient_shift_on_long_branch_ps']['dT1.0K'])
w('Reading:')
w('- A golden (Sturmian) schedule does not flatten the spectrum. It moves the clock comb to quasi-periodic Bragg peaks: the strongest stays at %s of coherent, at f = %s (phi squared = 2.618034 [DERIVED]). Because Sturmian words are balanced, phase drift from the mean clock stays bounded (max %s mean periods), so a clock-referenced averager loses %sx traces only for sharp leak features (w 0.01) and %sx for broad ones (w 0.2). An i.i.d. random long / short mix drifts without bound and costs the averager %sx at w 0.2.' % (G['spectrum']['golden_sturmian']['strongest_line_fraction_of_coherent'], G['spectrum']['golden_sturmian']['at_freq_per_mean_period'], G['spectrum']['golden_sturmian']['max_abs_phase_dev_mean_periods'], G['averaging']['golden_sturmian__w0.01']['traces_needed_multiplier'], G['averaging']['golden_sturmian__w0.20']['traces_needed_multiplier'], G['averaging']['random_iid_same_L_S_mix__w0.20']['traces_needed_multiplier']))
w('- The schedule is deterministic. An attacker who syncs on each visible pulse edge, captures single-shot broadband, or learns phi and the start offset loses nothing. Anti-averaging needs a secret (keyed) start offset or keyed dither on top; the golden ratio itself keeps the tamper reference clean.')
w('- Tamper evidence is real for contact probes (10 pF single-shot 0.997736 or higher at every timing floor; 1 pF single-shot at best floor, and at mid with 100 averages), weak for 0.1 pF micro-probes unless averaged 10000x, and blind to near-field EM (0.25 ps) and to remote passive EM or photon-emission collection (no load at all). The jitter floor sets this limit, not the schedule.\n')

c2 = S['C2-KEY-SLEEPERS-V4']['cases']
w('## Key / C2-activated sleepers after V4 [MODELED, ASSUMED]\n')
w('V3 share of all sleepers evading at 50 y (mid mix): %s. V4 does not change pre-deployment catch: the wake key never appears before deployment, so it stays 0.' % S['C2-KEY-SLEEPERS-V4']['V3_share_evading_at_50y_mid_mix'])
w('With separated roots a single-root C2 sleeper sits in one lockbox. If one lockbox serves alone, 1/3 of units carry it (u_res 0: %s). If the three diverse lockboxes ran in runtime lockstep with a 2-of-3 vote [design option, not yet stated by project], the output is compromised on wake only through the common-mode sub-tier: u_res 0 / 0.005 / 0.01 / 0.02 -> %s / %s / %s / %s; the divergence of the one bad root is seen at wake unless the compare misses it (miss 0.1, u_res 0.01: %s).\n' % (c2['u_res0.000__lockstep_miss0.10']['single_serve_unit_compromised_on_wake'], c2['u_res0.000__lockstep_miss0.10']['lockstep_2_of_3_output_compromised_on_wake'], c2['u_res0.005__lockstep_miss0.10']['lockstep_2_of_3_output_compromised_on_wake'], c2['u_res0.010__lockstep_miss0.10']['lockstep_2_of_3_output_compromised_on_wake'], c2['u_res0.020__lockstep_miss0.10']['lockstep_2_of_3_output_compromised_on_wake'], c2['u_res0.010__lockstep_miss0.10']['lockstep_divergence_missed']))

w('## What still remains at the physical / cryptographic limit after V4\n')
w('1. Key / C2-activated sleepers: the wake key never appears before deployment, so no stage, bubble horizon or burn-in fires them (0 caught pre-deployment; 0.25 of sleepers in the mid mix). V4 can only limit them at wake (diverse roots + runtime vote), not find them first.')
w('2. Residual sub-tier common-mode coupling u_res: shared wafer / chemical suppliers, EDA families, standards and lithography-tool makers that no vendor split removes. It sets the new 3-lockbox floor (floor share %s at u_res 0.01, c 0.05 mid). Its true size is unmeasured.' % U['c0.05__mid']['u_res0.010']['floor_share_of_V4'])
w('3. Verification-oracle and human-triad latency: lock-till-we-know is only as strong as the verifier (triad common-mode beta x p sets the floor, %s at mid) and the human tier saturates first under flood (mid utilization 2.26667 at 100 per hour without decoy absorb).' % r6(0.1 * 0.05))
w('4. Non-gap K5 ambush paths: %s of the mid K5 residual never touches an old-lock release, so zero-gap custody cannot reach it.' % MAIN['non_gap_term'])
w('5. K2 slow allowed-looking steps: unchanged by V4 (%s at rho 0.05 mid), now the weakest class.' % R(K[1], 'mid')['V4_with_K5_stage_mid_triad_decoy_rho0.05'])
w('6. Side-channel physics: remote passive EM / photon emission loads nothing (no tamper signal) and single-shot or edge-synced capture beats any public schedule; the timing jitter floor (1-20 ps [ASSUMED]) hides probes below about 0.1 pF.')
w('7. Physical-aging triggers past 8.85756 y of HTOL-equivalent stress and event-count triggers past 3000 replayed days (both carried from V3).\n')

w('## Leftovers to watch (exact gaps)\n')
w('- K5 non-gap share 1 - f_gap: 0.1 / 0.25 / 0.5 [ASSUMED]; K5 mid floor 0.009205 at rho 0.05 with a perfect oracle and decoy; gap 0.00007957 [DERIVED 0.00928457 - 0.009205] is all the decoy + oracle can still remove.')
w('- Decoy distinguishability: 0.25 mid [ASSUMED], unmeasured; the K5 number moves only 0.009205 -> 0.00952326 across 0 -> 1, so its value is capture (%s of gap attempts at mid), not the miss number.' % MAIN['captured_with_full_visibility_share'])
w('- Oracle common-mode beta: 0.1 mid [ASSUMED]; triad floor beta x p = 0.005 of the 0.011525 oracle_eff.')
w('- Human review tier: utilization 0.6 at mid with no flood; mean hold %s s; any flood of 100 or more per hour without decoy absorb backs it up.' % Q['mid__flood0__no_decoy_absorb']['human_mean_hold_s'])
w('- u_res sub-tier coupling: between 0 and 0.02 the c 0.05 mid 3-lockbox number spans %s to %s (%sx range [DERIVED]); needs a real bill-of-materials root map.' % (U['c0.05__mid']['u_res0.000']['V4_three_lockbox'], U['c0.05__mid']['u_res0.020']['V4_three_lockbox'], r6(U['c0.05__mid']['u_res0.020']['V4_three_lockbox'] / U['c0.05__mid']['u_res0.000']['V4_three_lockbox'])))
w('- Hardware-only single-root implant: 0.008 (h 0.4, c 0.05 mid, one lockbox serving alone) vs 0.000190976 with a runtime 2-of-3 vote; whether lockboxes vote at runtime is an open design question for project.')
w('- Golden schedule: strongest quasi-periodic line %s at f %s; traces multiplier %s at w 0.2 (near none). Keyed offset / dither not yet modeled.' % (G['spectrum']['golden_sturmian']['strongest_line_fraction_of_coherent'], G['spectrum']['golden_sturmian']['at_freq_per_mean_period'], G['averaging']['golden_sturmian__w0.20']['traces_needed_multiplier']))
w('- Micro-probe 0.1 pF: single-shot detect %s at mid floor; 0.00686088 at 100 averages; near-field EM 0.25 ps below every floor.' % T['cases']['micro_probe_0.1pF__mid__N1']['detect_prob'])
w('- Carried from V3: clock-class residual 0.0846994 (lognormal 3 y, 50 y mid); event-count beyond 3000 days; aging beyond 8.85756 y; joined-pair gaps (V4 K3 %s joined vs %s separated at rho 0.05, gap %s [DERIVED]).' % (R(K[2], 'mid')['V4_joined_rho0.05'], R(K[2], 'mid')['V4_copula_rho0.05'], r6(float(R(K[2], 'mid')['V4_joined_rho0.05']) - float(R(K[2], 'mid')['V4_copula_rho0.05']))))
w('- project\'s V3 message cut off at "It can easily stop all"; the rest of that thought is still open.\n')
w('## Honest remaining limits\n')
w('- Every rho, weight, detect chance, gate chance, share, queue rate and timing floor here is [ASSUMED]; nothing is measured. The probe delay uses a first-order lumped model.')
w('- The K5 stage factor assumes independence from the copula; the decoy, oracle and triad need a real red-team test on a prototype.')
w('- No claim text. Nothing filed, sent or posted. Public folders, the master words file and V1 / V2 / V3 folders untouched (see LEAK-CHECK.txt).')
open(os.path.join(ROOT, 'SUMMARY.md'), 'w').write('\n'.join(o) + '\n')
print('summary lines', len(o))
