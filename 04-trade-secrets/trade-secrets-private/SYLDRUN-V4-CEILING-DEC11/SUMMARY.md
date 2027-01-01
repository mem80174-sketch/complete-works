CONFIDENTIAL - TRADE SECRET OF the project

# SUMMARY - SYLDRUN V4 CEILING STRESS RUN (DEC 11)

PRIVATE. Sole inventor the project. Never into any packet, safe summary or public file. No claim text. Not legal advice; counsel confirms. Nothing filed, signed, paid, sent or posted. Written (America/Los_Angeles). Labels: [PUBLISHED] source figure as printed, [DERIVED] math on published figures or on model outputs, [MODELED] generic model output, [ASSUMED] placeholder input. Every score is a [MODELED] pointer, never a measured catch rate. Syldrun has never been red-teamed and no hardware bench test has been run. Code: sims/syldrun_v4_ceiling.py (model) and sims/build_v4_report.py (this file); every number is in sims/SYLDRUN_V4_CEILING.json and the three CSVs.

## What was run

V4 = V3 unchanged (same 17 layers, same [ASSUMED] weights, same detect chances 0.3 / 0.5 / 0.7, same 200000 seed-41 draws plus V3 seed-4141 columns, same rho 0.02 / 0.05 / 0.10, same c grid 0.01 / 0.05 / 0.10) plus the three V3+/V4 additions:
- L8-ROOTSEP: separated, unique upstream roots per lockbox / quarter (independent foundries, component vendors, architectures, build toolchains). Copula layer (seed-4142 column) and a 3-lockbox stage model with an honest residual common-mode coupling u_res 0 / 0.001 / 0.005 / 0.01 / 0.02 [ASSUMED] for shared sub-tier materials, EDA families, standards and lithography-tool makers.
- L9-LOCKTILLKNOW: K5 zero-gap hand-off (old lock never released until the new boundary is verified; unverified or suspect hand-offs held and routed to the Police / FBI / Spec Ops triad) plus the mirrored old-lock decoy tied to the "all doors open / keys to all" full-visibility trap. Modeled as a K5 stage factor, not a copula layer, so it is not counted twice; it also gets no K1 / K2 credit (conservative).
- L10-GOLDENPULSE: internal integrity / verification pulses on a golden-ratio (Sturmian) long / short split schedule; copula layer (seed-4142 column) with physics checks of its anti-averaging and probe-detection limits.
V3 reproduction check (V3 copula recomputed from the same draws vs stored V3 JSON): all_match = True.

New copula weights [ASSUMED]: L8 K1 0 / K2 0 / K3 1 / K4 0 / K5 0; L10 K1 0.5 / K2 0 / K3 0.5 / K4 0.5 / K5 0. Reasons are in the JSON (_inputs.v4_weight_reasons). K4 gets 0.5, not 1, because the schedule does nothing against an edge-synced, single-shot or remote passive collector (section D).

## V1 -> V2 -> V3 -> V4 residual miss, mid detect 0.5 [MODELED]

K5 V4 = V4 copula x L9 stage factor 0.252161 (mid params, triad 2-of-3, mirrored decoy). K1-K4 V4 = copula.

| Class | V1 | V2 0.02 | V3 0.02 | V4 0.02 | V2 0.05 | V3 0.05 | V4 0.05 | V2 0.10 | V3 0.10 | V4 0.10 | V3 / V4 at 0.02 / 0.05 / 0.10 | V2 / V4 at 0.02 / 0.05 / 0.10 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| K1 insider / stolen creds | 0.013805 | 0.00545 | 0.00421 | 0.00335 | 0.009475 | 0.007735 | 0.00648 | 0.018295 | 0.015895 | 0.013965 | 1.25672x / 1.19367x / 1.1382x | 1.62687x / 1.46219x / 1.31006x |
| K2 split-step dwell | 0.044365 | 0.02149 | 0.01715 | 0.01715 | 0.030365 | 0.02524 | 0.02524 | 0.04702 | 0.040675 | 0.040675 | 1.0x / 1.0x / 1.0x | 1.25306x / 1.20305x / 1.15599x |
| K3 supply chain / sleeper | 0.071875 | 0.04466 | 0.01323 | 0.00551 | 0.05586 | 0.019265 | 0.00934 | 0.07625 | 0.0315 | 0.01818 | 2.40109x / 2.06263x / 1.73267x | 8.10526x / 5.98073x / 4.19417x |
| K4 side channel / 1-bit | 0.0309 | 0.014225 | 0.011225 | 0.008785 | 0.021045 | 0.01737 | 0.01433 | 0.034845 | 0.03033 | 0.026365 | 1.27775x / 1.21214x / 1.15039x | 1.61924x / 1.4686x / 1.32164x |
| K5 sub-22 s hand-off | 0.053365 | 0.027145 | 0.027145 | 0.00684491 | 0.03682 | 0.03682 | 0.00928457 | 0.054865 | 0.054865 | 0.0138348 | 3.96572x / 3.96572x / 3.96572x | 3.96572x / 3.96572x / 3.96572x |

All-5 sum of residual miss at rho 0.05 [DERIVED]: V2 0.153565, V3 0.10643, V4 0.0646746.
V3 / V4 at rho 0.05, low detect 0.3 / high detect 0.7: K1 1.12467x / 1.35385x; K2 1.0x / 1.0x; K3 1.49656x / 3.24638x; K4 1.12813x / 1.28097x; K5 3.96572x / 3.96573x.
V4 stress with 6 shared pairs left joined at rho 0.30 (V3 three + L8 x L6 same inspection crew, L10 x L4 alarms via living logs, L10 x L1 shared verify hardware), rho 0.05 elsewhere, copula only: K1 0.00722; K2 0.02715; K3 0.01223; K4 0.01559; K5 0.03682 (K5 shown before the stage factor).

Reading:
- K5 moves for the first time: V3 0.03682 -> V4 0.00928457 at rho 0.05 (3.96572x). What is left is almost all the non-gap K5 share (1 - f_gap = 0.25 mid [ASSUMED]): ambush paths that never pass through an old-lock release. The gap term itself is only 0.00216094 of the stage factor.
- K3 drops again (L8 + L10). K1 and K4 drop a little (L10 only). K2 is unchanged (1.0x): none of the three additions acts on slow, allowed-looking logical steps.
- Weakest copula class after V4 at rho 0.05 mid: K2 split-step dwell 0.02524, then K4 0.01433.

## K5 hand-off: lock-till-we-know + mirrored decoy [MODELED, all parameters ASSUMED]

Stage factor = (1 - f_gap) + f_gap x p_distinguish_decoy x p_oracle_eff. f_gap 0.9 / 0.75 / 0.5; single-verifier oracle compromise 0.01 / 0.05 / 0.15; triad 2-of-3 common-mode beta 0.02 / 0.1 / 0.3; attacker tells decoy from real 0.1 / 0.25 / 0.5 (best / mid / worst).

| Case | stage factor | oracle eff | K5 V4 rho 0.02 | K5 V4 rho 0.05 | K5 V4 rho 0.10 | V3 / V4 at 0.05 |
|---|---|---|---|---|---|---|
| best / single_verifier / no_decoy | 0.109 | 0.01 | 0.0029588 | 0.00401338 | 0.00598028 | 9.17431x |
| best / single_verifier / mirrored_decoy | 0.1009 | 0.01 | 0.00273893 | 0.00371514 | 0.00553588 | 9.9108x |
| best / triad_2_of_3 / no_decoy | 0.100443 | 0.00049204 | 0.00272652 | 0.00369831 | 0.0055108 | 9.9559x |
| best / triad_2_of_3 / mirrored_decoy | 0.100044 | 0.00049204 | 0.0027157 | 0.00368363 | 0.00548893 | 9.99558x |
| mid / single_verifier / no_decoy | 0.2875 | 0.05 | 0.00780419 | 0.0105857 | 0.0157737 | 3.47828x |
| mid / single_verifier / mirrored_decoy | 0.259375 | 0.05 | 0.00704073 | 0.00955019 | 0.0142306 | 3.85542x |
| mid / triad_2_of_3 / no_decoy | 0.258644 | 0.011525 | 0.00702088 | 0.00952326 | 0.0141905 | 3.86632x |
| mid / triad_2_of_3 / mirrored_decoy | 0.252161 | 0.011525 | 0.00684491 | 0.00928457 | 0.0138348 | 3.96572x |
| worst / single_verifier / no_decoy | 0.575 | 0.15 | 0.0156084 | 0.0211715 | 0.0315474 | 1.73913x |
| worst / single_verifier / mirrored_decoy | 0.5375 | 0.15 | 0.0145904 | 0.0197907 | 0.0294899 | 1.86047x |
| worst / triad_2_of_3 / no_decoy | 0.543763 | 0.087525 | 0.0147604 | 0.0200213 | 0.0298335 | 1.83904x |
| worst / triad_2_of_3 / mirrored_decoy | 0.521881 | 0.087525 | 0.0141665 | 0.0192157 | 0.028633 | 1.91614x |

Decoy-distinguish sweep (mid, triad, rho 0.05): 0.00 0.009205; 0.10 0.00923683; 0.25 0.00928457; 0.50 0.00936413; 0.75 0.0094437; 1.00 0.00952326.
Oracle sweep (mid, triad beta 0.1, distinguish 0.25, rho 0.05): 0.00 0.009205; 0.01 0.00921376; 0.05 0.00928457; 0.15 0.00968602; 0.30 0.0107542; 0.50 0.0126569.
Captured with full visibility (share of gap attempts, mid): 0.675.

Reading:
- Zero-gap custody does the heavy lifting: no-decoy single-verifier mid already gives stage factor 0.2875. The decoy adds little to the miss number (0.00952326 -> 0.00928457 at mid) because once the gap is closed the attacker also needs the oracle; its real value is intelligence: 0.675 of gap attempts walk into full visibility (mid).
- The triad 2-of-3 sign-off cuts the oracle term from 0.05 to 0.011525 (mid), but common-mode beta sets its floor (beta x p).
- The K5 floor after V4 is the non-gap share: at p_distinguish 0 and p_oracle 0 the mid K5 is still 0.009205 (rho 0.05). Only something that acts on non-gap ambush paths moves it further.

## K5 new honest failure modes: false-lock holds and review-queue flood [MODELED, ASSUMED rates]

3600 hand-offs per hour; false-lock 0.001 / 0.01 / 0.05; auto review 2 / 5 / 30 s on 3 security-brain servers; human escalation 0.01 / 0.05 / 0.2 at 15 / 60 / 240 min with 6 / 3 / 2 reviewers; decoy absorbs 0.99 / 0.9 / 0.5 of flood attempts. "backlog" = utilization 1 or more (queue grows without bound).

| Case | flood / h | decoy absorb | auto util | auto mean hold s | human util | human mean hold s | legit held / h | legit to human / h |
|---|---|---|---|---|---|---|---|---|
| best | 0 | no | 0.000666667 | 2.0 | 0.0015 | 900.0 | 3.6 | 0.036 |
| best | 0 | yes | 0.000666667 | 2.0 | 0.0015 | 900.0 | 3.6 | 0.036 |
| best | 100 | no | 0.0191852 | 2.00002 | 0.0431667 | 900.0 | 3.6 | 0.036 |
| best | 100 | yes | 0.000851852 | 2.0 | 0.00191667 | 900.0 | 3.6 | 0.036 |
| best | 1000 | no | 0.185852 | 2.01662 | 0.418167 | 912.417 | 3.6 | 0.036 |
| best | 1000 | yes | 0.00251852 | 2.0 | 0.00566667 | 900.0 | 3.6 | 0.036 |
| best | 10000 | no | 1.85252 | backlog | 4.16817 | backlog | 3.6 | 0.036 |
| best | 10000 | yes | 0.0191852 | 2.00002 | 0.0431667 | 900.0 | 3.6 | 0.036 |
| mid | 0 | no | 0.0166667 | 5.00003 | 0.6 | 4664.23 | 36.0 | 1.8 |
| mid | 0 | yes | 0.0166667 | 5.00003 | 0.6 | 4664.23 | 36.0 | 1.8 |
| mid | 100 | no | 0.062963 | 5.00177 | 2.26667 | backlog | 36.0 | 1.8 |
| mid | 100 | yes | 0.0212963 | 5.00007 | 0.766667 | 6653.84 | 36.0 | 1.8 |
| mid | 1000 | no | 0.47963 | 5.69012 | 17.2667 | backlog | 36.0 | 1.8 |
| mid | 1000 | yes | 0.062963 | 5.00177 | 2.26667 | backlog | 36.0 | 1.8 |
| mid | 10000 | no | 4.6463 | backlog | 167.267 | backlog | 36.0 | 1.8 |
| mid | 10000 | yes | 0.47963 | 5.69012 | 17.2667 | backlog | 36.0 | 1.8 |
| worst | 0 | no | 0.5 | 34.7368 | 72.0 | backlog | 180.0 | 36.0 |
| worst | 0 | yes | 0.5 | 34.7368 | 72.0 | backlog | 180.0 | 36.0 |
| worst | 100 | no | 0.777778 | 57.5134 | 112.0 | backlog | 180.0 | 36.0 |
| worst | 100 | yes | 0.638889 | 41.2446 | 92.0 | backlog | 180.0 | 36.0 |
| worst | 1000 | no | 3.27778 | backlog | 472.0 | backlog | 180.0 | 36.0 |
| worst | 1000 | yes | 1.88889 | backlog | 272.0 | backlog | 180.0 | 36.0 |
| worst | 10000 | no | 28.2778 | backlog | 4072.0 | backlog | 180.0 | 36.0 |
| worst | 10000 | yes | 14.3889 | backlog | 2072.0 | backlog | 180.0 | 36.0 |

Reading:
- Lock-till-we-know turns a hand-off breach into an availability cost. At mid with no flood, 36.0 legit hand-offs per hour are held, 1.8 per hour reach humans, mean human hold 4664.23 s (77.7372 min) at utilization 0.6.
- The human tier is the choke point: at mid, a flood of 100 suspect hand-offs per hour overloads it without the decoy (utilization 2.26667) and 1000 per hour overloads it even with the decoy absorbing 0.9 (utilization 2.26667). At worst params the human tier backs up with no flood at all (utilization 72.0). Automated triad review stays below utilization 1 up to 1000 per hour at mid.
- The lock never opens under flood (custody holds), so the flood is a DoS on legit hand-offs and on reviewers, not a breach path. Rate limits per source and auto-hold of flood sources in the decoy keep humans out of the loop for flood traffic.

## Separated unique upstream roots: 3-lockbox build compromise [MODELED, ASSUMED]

| c / case | V2 u 0.1 | V3 u 0.1 | V4 u_res 0 | V3 / V4 | V4 u_res 0.001 | V3 / V4 | V4 u_res 0.005 | V3 / V4 | V4 u_res 0.01 | V3 / V4 | V4 u_res 0.02 | V3 / V4 | floor share at 0.01 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c0.01 / best | 0.0010009 | 0.000500014 | 1.58605e-08 | 31525.6x | 5.01584e-06 | 99.6869x | 2.50158e-05 | 19.9879x | 5.00157e-05 | 9.99714x | 0.000100016 | 4.99936x | 0.999686 |
| c0.01 / mid | 0.0010009 | 0.000800066 | 7.34285e-08 | 10895.9x | 8.07336e-06 | 99.0996x | 4.00731e-05 | 19.9652x | 8.00727e-05 | 9.99175x | 0.000160072 | 4.99816x | 0.999092 |
| c0.01 / worst | 0.0010009 | 0.00100021 | 2.38328e-07 | 4196.78x | 1.02381e-05 | 97.695x | 5.02371e-05 | 19.9098x | 0.000100236 | 9.97856x | 0.000200234 | 4.99522x | 0.997646 |
| c0.05 / best | 0.0051125 | 0.00250178 | 1.98257e-06 | 1261.89x | 2.69806e-05 | 92.7252x | 0.000126973 | 19.7033x | 0.000251963 | 9.92917x | 0.000501943 | 4.98419x | 0.99221 |
| c0.05 / mid | 0.0051125 | 0.00400826 | 9.17856e-06 | 436.698x | 4.91694e-05 | 81.5194x | 0.000209133 | 19.1661x | 0.000409087 | 9.79807x | 0.000808995 | 4.95462x | 0.977788 |
| c0.05 / worst | 0.0051125 | 0.00502681 | 2.9791e-05 | 168.736x | 7.97612e-05 | 63.0232x | 0.000279642 | 17.9759x | 0.000529493 | 9.49363x | 0.0010292 | 4.88421x | 0.944299 |
| c0.10 / best | 0.0109 | 0.00501427 | 1.58605e-05 | 316.147x | 6.58447e-05 | 76.153x | 0.000265781 | 18.8662x | 0.000515702 | 9.72319x | 0.00101554 | 4.93752x | 0.969552 |
| c0.10 / mid | 0.0109 | 0.00806609 | 7.34285e-05 | 109.85x | 0.000153355 | 52.5975x | 0.000473061 | 17.0508x | 0.000872694 | 9.24275x | 0.00167196 | 4.82433x | 0.916701 |
| c0.10 / worst | 0.0109 | 0.0102145 | 0.000238328 | 42.859x | 0.00033809 | 30.2124x | 0.000737136 | 13.857x | 0.00123594 | 8.26453x | 0.00223356 | 4.57319x | 0.809098 |

Hardware-only implant in ONE root that the bit-for-bit compare of build outputs does not see (h = share of upstream implants that are hardware-only [ASSUMED]), c 0.05 mid: h 0.2 / 0.4 / 0.6 -> one lockbox serving alone 0.004 / 0.008 / 0.012; runtime 2-of-3 vote 4.7872e-05 / 0.000190976 / 0.000428544.

Reading:
- With truly zero shared root the 3-lockbox risk at c 0.05 mid falls from 0.00400826 (V3) to 9.17856e-06 (436.698x); the shared-root floor is gone and what is left is three independent compromises (c3^3).
- Real vendor splits still share sub-tiers. At u_res 0.01 the drop is 9.79807x and the common-mode floor is again 0.977788 of what is left; at u_res 0.001 it is 81.5194x with floor share 0.813514. So the V3 97.9001%-99.9971% shared-root floor becomes a sub-tier floor whose size is u_res, which nobody has measured.
- New path found (existed in V3 too, uncounted there): a hardware-only implant in one root passes the build-output compare. If one lockbox serves alone it reaches 1/3 of units (0.008 at h 0.4, c 0.05 mid, above the V3 3-lockbox figure); a runtime 2-of-3 vote across the three diverse roots pushes it to 0.000190976.
- Bit-for-bit match across different architectures and compilers is only possible on an artifact made reproducible, for example by diverse double-compiling (Wheeler 2005 [PUBLISHED]); a raw binary from different toolchains will differ.

## Golden-ratio split-path pulse timing: physics limits [MODELED]

Spectrum (2584 pulses, mean period 1; strongest line as a fraction of a fully coherent line; frequency grid 1/(8N), so the periodic train reads 0.991802 instead of 1 at its harmonic 3 [grid offset]):
- periodic: strongest line 0.991802 at f = 2.99998 per mean period; RMS phase drift from the mean clock 0.0, max 0.0 mean periods.
- golden_sturmian: strongest line 0.900317 at f = 2.61801 per mean period; RMS phase drift from the mean clock 0.129099, max 0.223559 mean periods.
- random_iid_same_L_S_mix: strongest line 0.0373483 at f = 2.62522 per mean period; RMS phase drift from the mean clock 3.07354, max 6.99626 mean periods.
Clock-referenced averager, extra traces needed (leak feature width w in mean periods): golden_sturmian w0.01 159.152x; golden_sturmian w0.05 6.38618x; golden_sturmian w0.20 1.2212x; random_iid_same_L_S_mix w0.01 172716.0x; random_iid_same_L_S_mix w0.05 5314.05x; random_iid_same_L_S_mix w0.20 339.116x; edge_self_triggered_or_schedule_known 1.0x; edge-synced or schedule-known attacker 1.0x.
Probe loading on a 50 ohm line, added delay about Z0 x C / 2 [DERIVED first-order], 6-sigma threshold (false alarm 9.86588e-10 per measurement), timing RMS 1 / 5 / 20 ps [ASSUMED]:
- passive_scope_10pF: +250.0 ps; detect single-shot best / mid / worst 1.0 / 1.0 / 0.997736; mid with 100 / 10000 averages 1.0 / 1.0.
- active_probe_1pF: +25.0 ps; detect single-shot best / mid / worst 1.0 / 0.00686088 / 1.55945e-07; mid with 100 / 10000 averages 1.0 / 1.0.
- micro_probe_0.1pF: +2.5 ps; detect single-shot best / mid / worst 1.15691e-05 / 8.1899e-09 / 1.69388e-09; mid with 100 / 10000 averages 0.00686088 / 1.0.
- near_field_EM_0.01pF: +0.25 ps; detect single-shot best / mid / worst 2.88617e-09 / 1.22583e-09 / 1.04174e-09; mid with 100 / 10000 averages 8.1899e-09 / 0.00686088.
- remote_passive_EM_or_photon_emission: +0.0 ps; detect single-shot best / mid / worst 9.86588e-10 / 9.86588e-10 / 9.86588e-10; mid with 100 / 10000 averages 9.86588e-10 / 9.86588e-10.
Uniform temperature change cancels in the short / long ratio to first order; a 1 K gradient over only the long branch (50 ppm/K [ASSUMED], 1 ns short branch) shifts it 0.0809017 ps, below the 1 ps best timing floor.

Reading:
- A golden (Sturmian) schedule does not flatten the spectrum. It moves the clock comb to quasi-periodic Bragg peaks: the strongest stays at 0.900317 of coherent, at f = 2.61801 (phi squared = 2.618034 [DERIVED]). Because Sturmian words are balanced, phase drift from the mean clock stays bounded (max 0.223559 mean periods), so a clock-referenced averager loses 159.152x traces only for sharp leak features (w 0.01) and 1.2212x for broad ones (w 0.2). An i.i.d. random long / short mix drifts without bound and costs the averager 339.116x at w 0.2.
- The schedule is deterministic. An attacker who syncs on each visible pulse edge, captures single-shot broadband, or learns phi and the start offset loses nothing. Anti-averaging needs a secret (keyed) start offset or keyed dither on top; the golden ratio itself keeps the tamper reference clean.
- Tamper evidence is real for contact probes (10 pF single-shot 0.997736 or higher at every timing floor; 1 pF single-shot at best floor, and at mid with 100 averages), weak for 0.1 pF micro-probes unless averaged 10000x, and blind to near-field EM (0.25 ps) and to remote passive EM or photon-emission collection (no load at all). The jitter floor sets this limit, not the schedule.

## Key / C2-activated sleepers after V4 [MODELED, ASSUMED]

V3 share of all sleepers evading at 50 y (mid mix): 0.25. V4 does not change pre-deployment catch: the wake key never appears before deployment, so it stays 0.
With separated roots a single-root C2 sleeper sits in one lockbox. If one lockbox serves alone, 1/3 of units carry it (u_res 0: 0.333333). If the three diverse lockboxes ran in runtime lockstep with a 2-of-3 vote [design option, not yet stated by project], the output is compromised on wake only through the common-mode sub-tier: u_res 0 / 0.005 / 0.01 / 0.02 -> 0.0 / 0.005 / 0.01 / 0.02; the divergence of the one bad root is seen at wake unless the compare misses it (miss 0.1, u_res 0.01: 0.099).

## What still remains at the physical / cryptographic limit after V4

1. Key / C2-activated sleepers: the wake key never appears before deployment, so no stage, bubble horizon or burn-in fires them (0 caught pre-deployment; 0.25 of sleepers in the mid mix). V4 can only limit them at wake (diverse roots + runtime vote), not find them first.
2. Residual sub-tier common-mode coupling u_res: shared wafer / chemical suppliers, EDA families, standards and lithography-tool makers that no vendor split removes. It sets the new 3-lockbox floor (floor share 0.977788 at u_res 0.01, c 0.05 mid). Its true size is unmeasured.
3. Verification-oracle and human-triad latency: lock-till-we-know is only as strong as the verifier (triad common-mode beta x p sets the floor, 0.005 at mid) and the human tier saturates first under flood (mid utilization 2.26667 at 100 per hour without decoy absorb).
4. Non-gap K5 ambush paths: 0.25 of the mid K5 residual never touches an old-lock release, so zero-gap custody cannot reach it.
5. K2 slow allowed-looking steps: unchanged by V4 (0.02524 at rho 0.05 mid), now the weakest class.
6. Side-channel physics: remote passive EM / photon emission loads nothing (no tamper signal) and single-shot or edge-synced capture beats any public schedule; the timing jitter floor (1-20 ps [ASSUMED]) hides probes below about 0.1 pF.
7. Physical-aging triggers past 8.85756 y of HTOL-equivalent stress and event-count triggers past 3000 replayed days (both carried from V3).

## Leftovers to watch (exact gaps)

- K5 non-gap share 1 - f_gap: 0.1 / 0.25 / 0.5 [ASSUMED]; K5 mid floor 0.009205 at rho 0.05 with a perfect oracle and decoy; gap 0.00007957 [DERIVED 0.00928457 - 0.009205] is all the decoy + oracle can still remove.
- Decoy distinguishability: 0.25 mid [ASSUMED], unmeasured; the K5 number moves only 0.009205 -> 0.00952326 across 0 -> 1, so its value is capture (0.675 of gap attempts at mid), not the miss number.
- Oracle common-mode beta: 0.1 mid [ASSUMED]; triad floor beta x p = 0.005 of the 0.011525 oracle_eff.
- Human review tier: utilization 0.6 at mid with no flood; mean hold 4664.23 s; any flood of 100 or more per hour without decoy absorb backs it up.
- u_res sub-tier coupling: between 0 and 0.02 the c 0.05 mid 3-lockbox number spans 9.17856e-06 to 0.000808995 (88.1396x range [DERIVED]); needs a real bill-of-materials root map.
- Hardware-only single-root implant: 0.008 (h 0.4, c 0.05 mid, one lockbox serving alone) vs 0.000190976 with a runtime 2-of-3 vote; whether lockboxes vote at runtime is an open design question for project.
- Golden schedule: strongest quasi-periodic line 0.900317 at f 2.61801; traces multiplier 1.2212 at w 0.2 (near none). Keyed offset / dither not yet modeled.
- Micro-probe 0.1 pF: single-shot detect 8.1899e-09 at mid floor; 0.00686088 at 100 averages; near-field EM 0.25 ps below every floor.
- Carried from V3: clock-class residual 0.0846994 (lognormal 3 y, 50 y mid); event-count beyond 3000 days; aging beyond 8.85756 y; joined-pair gaps (V4 K3 0.01223 joined vs 0.00934 separated at rho 0.05, gap 0.00289 [DERIVED]).
- the V3 message cut off at "It can easily stop all"; the rest of that thought is still open.

## Honest remaining limits

- Every rho, weight, detect chance, gate chance, share, queue rate and timing floor here is [ASSUMED]; nothing is measured. The probe delay uses a first-order lumped model.
- The K5 stage factor assumes independence from the copula; the decoy, oracle and triad need a real red-team test on a prototype.
- No claim text. Nothing filed, sent or posted. Public folders, the master words file and V1 / V2 / V3 folders untouched (see LEAK-CHECK.txt).
