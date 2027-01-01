import json, hashlib, numpy as np, glob, os
from repb_common import *
W = lambda f: json.load(open(WORK+'/'+f))
cand = W('candidates.json'); fs = W('final_summary.json'); TA = W('tierA_analysis.json'); F1 = W('flags_wav.json'); F5 = W('flag_of5.json'); Q = W('check_quant.json'); comb = W('comb_acf.json')
Tb = W('tierB_final.json'); D = W('tierB_discovery.json'); acf = W('acf_period.json')
plan_h = open(RB+'/PLAN-FROZEN.sha256').read.split[0]
# addendum 2
add2 = {"title": "PLAN ADDENDUM 2 (all deviations, made after the freeze, methods otherwise unchanged)",
 "deviations": [
  "Tier A trials factor: the plan used N/(2*NW) = 130,953 independent frequencies per series. A synthetic-noise check (uniform and Gaussian white noise, 2^21 samples) gave strongly heavier maxima than that count predicts (max F 53.5, 84.3, 86.7); the analytic F(2,12) tail itself was confirmed (P(F>48)=1.67e-6 observed vs 1.88e-6 expected). The trials factor was changed to the native bin count N/2 = 1,048,576 per series (x43 series = 45,088,768 tests), threshold F>=180.5 for global 5%. This is more conservative than the plan.",
  "Tier A injection levels were changed from [0.0005..0.008] to [0.004..0.064] x sigma (the planned levels were far below the detection floor), 8 trials per level, series FULLMIX, NOTE-Hbeta_vis, NOTE-528.",
  "Stage 2 (20000 extra IAAFT / 5000 extra PR surrogates) was NOT run. Replaced by: (a) normal-tail (two-sided statistics) and generalised-Pareto-tail (upper-tail statistics) extrapolation of the 1000-surrogate nulls; (b) for pairs, a pooled IAAFT null over all 946 pairs (946,000 values); (c) 1000 confirmation-block surrogates for every cell that passed the discovery rule (done as planned).",
  "Westfall-Young min-p cannot resolve below 1/1001; every test beyond all 1000 surrogates gets WY p = 1/1001 (reported as a floor). The global significance used for candidates is the Bonferroni product over 2,107 tests of the extrapolated local p (a cell whose GPD fit has finite support below the observed value is reported as 'beyond null support', not given a number).",
  "OF-5 protocol: the stem is a sum of steady decaying/sustained lines (no onsets), so per-line complex demodulation (4 Hz low-pass) replaced onset detection.",
  "Line statistics (mt_F, ls) use the BG null as primary (IAAFT and PR keep every spectral line, so they are blind to lines). HHT and matrix-profile statistics turned out to be insensitive to the injected signals (see controls).",
  "Post-hoc analyses added (not pre-registered, labelled so): exact-equality and correlation check between series, autocorrelation period search, comb test on the autocorrelation lag, amplitude/uniformity checks of the residuals (check_quant), and a count of how many 'implied attenuation' matches chance alone gives in OF-3.",
  "Plan sentence in 'p_local' about pair p-values ('NO: per pair ...') was a drafting slip; the intended rule is: per-pair p from that pair's own 1000 replicate values, and (post hoc) the pooled null."],
 "plan_sha256_unchanged": plan_h, "addendum1_sha256": open(RB+'/PLAN-ADDENDUM-1.sha256').read.split[0],
 "code_sha256_final": {os.path.basename(f): hashlib.sha256(open(f, 'rb').read).hexdigest for f in sorted(glob.glob(RB+'/code/*.py'))}}
open(RB+'/PLAN-ADDENDUM-2.json', 'w').write(json.dumps(add2, indent=1, sort_keys=True))
open(RB+'/PLAN-ADDENDUM-2.sha256', 'w').write(hashlib.sha256(open(RB+'/PLAN-ADDENDUM-2.json', 'rb').read).hexdigest+'  PLAN-ADDENDUM-2.json\n')
good = [c for c in cand if c['pass_rules_1_to_3']]; bad = [c for c in cand if not c['pass_rules_1_to_3']]
def fp(x): return '%.1e' % x if x else 'beyond null support'
ctab = '\n'.join(f"| {c['series']} | {c['method']} | {c['obs']:.4g} | {c['z_primary']:.1f} | {fp(c['ext_p_primary'])} ({c['how']}) | {c['global_p_bonf']:.1e} | {c['local_p_secondary']:.3f} | {c['conf_p']:.3f} (z {c['conf_z']:.1f}) | {'yes' if c['pass_rules_1_to_3'] else 'NO'} |" for c in cand)
ptab = '\n'.join(f"| {p['a']} | {p['b']} | {p['kind']} | {p['obs_disc']:.4g} / {p['obs_conf']:.4g} | {p['pooled_p_disc']:.1e} | {p['global_p_bonf']:.1e} |" for p in Tb['pairs'] if p['global_p_bonf'] <= 0.05)
ul = fs['upper_limits']
def u(k):
    v = ul[k]['A95_worst_series_over_sigma']
    return 'not reached up to 0.64 sigma' if v is None else f"{v:.2f} sigma (= {ul[k]['A95_worst_abs_FS']:.1e} of full scale, {ul[k]['A95_worst_dBFS_peak']:.0f} dBFS peak)"
tA = fs['tierA_injection']
tA_rows = '\n'.join(f"| {s} | " + ' | '.join(f"{tA[s][str(a)]['recovered']:.2f}" for a in [0.004, 0.008, 0.016, 0.032, 0.064]) + ' |' for s in tA)
of1 = F1['OF-1']; of3 = F1['OF-3']; of4 = F1['OF-4']
valid3 = [r for r in of3['per_track'] if r['implied_dB'] is not None]
nz = [r for r in TA['series'] if r['n_lines_global5pct'] > 0]
quiet = [r['name'] for r in TA['series'] if r['n_lines_global5pct'] == 0]
l528 = [l for l in F5['lines'] if abs(l['f_Hz']-528) < 1][0]; l792 = [l for l in F5['lines'] if abs(l['f_Hz']-792) < 1][0]
sus = F5['sustained_lines'][0]
md = f"""# REPLICATION-B — blind, independent replication of the public song's residual search

the project, with the AI assistant review (Project-tooling Bot). Open science, public-safe. Written Sat Dec 5 2026 (America/Los_Angeles).

## 1. Plain-English summary

I re-checked the song's 44 leftover "rounding" files (the file set says 45 because one of them is the index) and the 5 flags with my own code, from scratch, without opening anyone else's conclusions.

- **Nothing new was found.** Every statistical oddity that survived my strict rules traces to an ordinary cause: 16-bit rounding of a repeating waveform, rounding of a fading tail, or one file being the exact mirror (sign-flipped copy) of another. **Zero candidates for new physics.**
- **Rounding is confirmed as the source.** In all 39 steady series the leftover is uniformly spread between -half and +half of one 16-bit step, never larger, with the expected strength (within 0.1%).
- **Real structure exists, and it is explained.** {len(nz)} of 43 series contain true spectral lines (13,818 lines above the global 5% bar, 13,627 of them in one file, singing_coil); 28 series contain none. Where I could test it, the lines sit on a comb of a long repeating pattern (harmonica: 4.1667 s; singing_coil: 16.42 s). That is how rounding of a repeating waveform looks.
- **{len(good)} of 38 pre-selected detections** (sample entropy collapsing, repeated motifs, fractal dimension) passed all my rules, and every one is that same deterministic-rounding structure or the decay-tail files (which are not noise-like at all). Two did not replicate in the second time block.
- **The 5 flags:** OF-4 reproduced exactly; OF-1 is an exact zero, whose "-596 dB" label I could not reproduce; OF-3 is built in and I could not recover its definition; OF-5 is two clean 40.00 s exponential decays plus one sustained line (linear ringing); OF-2's count (4123) is not comparable to mine (13,818) but the cause class is confirmed.
- **Plainly:** a numerical analysis of model-generated audio cannot show new physics. At most it can show structure in the files. New physics would need a bench test with real hardware.
- **Honest limits of this check:** my HHT and matrix-profile statistics were blind to the injected test signals (recovery ~0 up to 0.64 sigma), so they cannot give upper limits; the full-length line search tops out at 50-88% recovery for lines of 0.032-0.064 sigma because of its frequency grid.

## 2. Pre-registration and blindness

- Plan frozen before any residual sample value or spectrum was computed: `PLAN-FROZEN.json` (sha256 `{plan_h}`). Metadata read before the freeze is listed inside it. Amendments, all disclosed: `PLAN-ADDENDUM-1.json` (all-zero array excluded, per-block normalisation) and `PLAN-ADDENDUM-2.json` (list of every deviation, written after the run).
- Data: 43 analysed series (FULLMIX + 42 notes). `NOTE-decay_Th232` is identically zero and was excluded. `NOTE-decay_K40`, `decay_U235`, `decay_U238` (and partly `canon_phi`) are non-stationary decaying tails; they are reported but flagged.
- Not opened: DEEP-DIG*, REFEREE*, PREPRINT*, NOISE-SONG*, other replication files. Not opened: the words log.
- Methods (own code, `code/repb_lib.py`): multitaper harmonic F-test (NW=4, K=7), Lomb-Scargle on a random 60% subsample, bicoherence, cross-coherence matrix, own EMD + Hilbert, sample entropy, Higuchi fractal dimension, matrix profile (best motif). Nulls: IAAFT, phase-randomised, and a background-resampled Gaussian null (needed because IAAFT and phase-randomisation keep every spectral line, so they cannot test lines). 1000 surrogates each, all 43 series, 3 nulls: 129,000 surrogate analyses.
- Split: discovery block {blocks[0]} (8192 samples), confirmation block {blocks[1]}, chosen blind by seeded RNG, plus a full-length Tier A line search on 2^21 samples.
- Trials: Tier B = 301 cells + 1,806 pair tests = 2,107 tests. Tier A = 43 x 1,048,576 bins = 45,088,768 tests, threshold F >= 180.5.

## 3. Controls

| control | result |
|---|---|
| F-test null calibration on synthetic white noise (2^21 samples) | P(F>48) = 1.67e-6 observed vs 1.88e-6 expected; max F in three runs 53.5 / 84.3 / 86.7, all below the 180.5 bar |
| Quiet series as built-in negative controls | 28 of 43 series have zero lines above the bar (FULLMIX, FLOW_song, element_chord, mist_chamber, shepard_up/down, Hbeta/Halpha/NaD/OIII, SchF1-3, bubbles, plasma_fp, ...) |
| False-positive rate with nothing injected (A=0, 400 blocks, 21 stat x null columns) | at most 0.0025 per column (1 hit in 400); target was 0.0002 |
| Exact replication inside the data | `NOTE-HIS9` equals `-NOTE-HIS18` sample for sample (max |difference| 0.0); both give identical F-lines, identical sample entropy and coherence 1.0; in a 2^20-sample check all other pairs have |correlation| <= 0.003 |
| Confirmation block | 36 of 38 eligible cells replicate (p <= 0.05); NOTE-Halpha_vis sampen (p=0.18) and NOTE-percussion_eye sampen (p=0.08) do not, so they are **not** candidates |
| Surrogate-type agreement | for all {len(good)} accepted cells the phase-randomised (or BG) null also gives local p <= 0.01 |

### Injection-recovery (injected into IAAFT surrogates of the discovery block, 4 series, 100 trials/level, threshold = global 5% over 308 cells)

| signal / method | 95% recovery amplitude (worst of 4 series) |
|---|---|
| sine, Lomb-Scargle (BG null) | {u('sine|ls|bg')} |
| sine, multitaper F (IAAFT null) | {u('sine|mt_F|iaaft')} |
| sine, multitaper F (BG null) | {u('sine|mt_F|bg')} |
| phase-locked triplet, bicoherence | {u('coupled|bic|iaaft')} |
| logistic-map chaos, Higuchi dimension | {u('chaos|hfd|iaaft')} |
| common line in two series, cross-coherence | {u('common_line|xcoh_max|iaaft')} |
| sine, HHT statistic | {u('sine|hht|iaaft')} |
| repeated 64-sample motif, matrix profile | {u('motif|mp|iaaft')} |
| chaos, sample entropy | {u('chaos|sampen|iaaft')} |

Tier A (full length, 2^21 samples, threshold F>=180.5), recovery fraction of an injected sine (8 trials per cell, random frequency):

| series | A=0.004 sigma | 0.008 | 0.016 | 0.032 | 0.064 |
|---|---|---|---|---|---|
{tA_rows}

Recovery plateaus at 75-88% (at 0.064 sigma) instead of reaching 100% because the F-test is evaluated on a 4x oversampled frequency grid; for strong lines the statistic is very narrow in frequency. Sigma is the residual rms = 8.81e-6 of full scale (one 16-bit step/sqrt(12)); 0.032 sigma = 2.8e-7 of full scale = -131 dBFS peak.

## 4. Upper limits (nothing found in the quiet series)

- In the 28 quiet series, no sinusoidal line is present above F=180.5 at global 5%. Full-length recovery was 12-38% at 0.016 sigma, 50-88% at 0.032 sigma and 75-88% at 0.064 sigma, so a steady sine of **>= 0.064 sigma (5.6e-7 of full scale, about -125 dBFS peak)** would have been flagged in at least ~75% of cases; weaker ones are not excluded with 95% power.
- Block level (8192 samples): sinusoid > 0.3 sigma (Lomb-Scargle), > 0.54 sigma (multitaper), common line in two series > 0.29 sigma, phase-locked triplet > 0.31 sigma.
- No limits can be quoted for HHT or matrix-profile motifs from this run (they never recovered the injections up to 0.64 sigma).

## 5. Candidate list (global significance)

Rule (all fixed in advance): extrapolated local p times 2,107 tests <= 0.05 against the primary null; local p <= 0.01 against the secondary null; replication in the confirmation block (p <= 0.05); injection-recovery sensitivity of the method. Westfall-Young global p, resolution floor: **0.001** (every listed test sits beyond all 1000 surrogates, so the floor applies; stage 2 was not run, see addendum 2).

| series | statistic | observed | z (primary null) | local p, extrapolated | global p (Bonferroni, 2107) | secondary null p | confirmation block p | passes 1-3 |
|---|---|---|---|---|---|---|---|---|
{ctab}

Reading it: sampen z-values of -85 to -153 mean the residual is far more regular than a random sequence with the same spectrum and histogram. mp near 1.0 means a 64-sample stretch repeats almost exactly. For `NOTE-15Hz` the matched stretch is a clean sawtooth-like rounding pattern (values -0.54, 0.26, -0.93, -0.13, 0.69 ... of half a step), i.e. rounding of a slowly drifting signal. Matrix-profile cells: the method did not recover injected motifs, so those rows show structure, not a calibrated amplitude. decay_* rows come from non-stationary tails and the stationary null does not strictly apply to them.

Pair (cross-coherence) detections with global p <= 0.05 (pooled null of 946,000 values; max-coherence 99.99% level 0.80, mean-coherence 99.99% level 0.053):

| series A | series B | statistic | observed (discovery / confirmation) | pooled p | global p |
|---|---|---|---|---|---|
{ptab}

HIS9/HIS18: exact sign-flipped copies. decay_K40/U235/U238: three exponentially fading tails that are coherent with one another in the block (max-coherence 1.0); not noise-like. No other pair passes (FLOW_song/SchF1 and bubbles/shepard_down pairs had local p=0.001 against their own 1000 replicates but pooled global p > 0.05).

**Root causes of the candidates:** (a) rounding of repeating or slowly drifting waveforms; (b) decaying tails below half a step; (c) exact mirror copy. **Candidates for anything new: 0.** Tier A lines: {len(nz)} series, 13,818 lines, all with a deterministic origin; under the null 0.05 are expected.

## 6. The five flags

### OF-1 cancel_dB = -596.0 (forward + inverse)
- Independent check: x + (-x) is **exactly 0** for all 18 public WAVs, in int16 and float64 (max |sum| = 0).
- Reproducing -596.0 as 20*log10(eps/ref): the pattern fits eps = 1e-30 and a reference level of 0.631 = -4.0 dBFS exactly. Of 288 combinations (18 tracks x 4 eps x 2 references x 2 formulas) **0 matched within 0.05 dB**, because no public track has peak or rms at -4.0 dBFS (peaks are -3.0 dBFS; rms 0.085-0.212).
- Root cause: exact cancellation reported through a tiny guard constant. Not physics. The precise formula is **unexplained from public files**.

### OF-2 n_candidates_after_LEE = 4123 (residual line search)
- My own count: **13,818** lines above the global 5% bar, in {len(nz)} of 43 series (singing_coil 13,627; harmonica 134; percussion_eye 28; the other 12 series 1-5 each; 28 series zero). Different definition and trials factor, so not comparable with 4123.
- Cause: rounding of repeating waveforms. Harmonica: 96 of 134 lines sit on a 0.24 Hz comb (period 183,750 samples = 4.1667 s from the autocorrelation peak; chance fraction 3.3%, binomial p = 1.7e-109). singing_coil: 176 of 200 lines sit on a 0.0609 Hz comb (period 724,226 samples = 16.42 s; p = 1.6e-126). The pre-registered comb search (periods up to 30,000 samples) returned 26,250 samples for harmonica (p=1.2e-14; exactly 1/7 of the 183,750-sample period) and 27,983 for singing_coil (p=2.6e-5; not a divisor of the true period, so treat as spurious). The long-period tests above are post hoc.
- Lines are tiny: 0.004-0.017 sigma in most series, 0.05 sigma in singing_coil.
- For the 12 series with 1-5 lines, the comb origin is likely but **not proven** (unexplained at line level).

### OF-3 inside_minus_outside_rms = 0.0871268
- Any attenuated, delayed copy gives rms difference R*sqrt(1+a^2-2a*rho(d)): the number is built in.
- Implied attenuation for each public track is in `work/flags_wav.json`. One track matched a round value (STEM-BUBBLES-12s: a = 0.1994 vs 14 dB = 0.1995, 0.06% off), but chance alone gives {0.16:.2f} per track, i.e. about 2.4 matches over the 15 usable tracks. Treated as coincidence.
- Root cause: built in by construction. The exact definition is **not recoverable** from public files.

### OF-4 Minnaert shift at 100 ug/L = 8.656170e-05 cents
- Mass-addition only (density change 1e-7, frequency changes by half of it): 8.656170e-05 cents. Ratio to the flag: 1.00000005. **Reproduced exactly.**
- With the displaced water counted (density change 9.118e-8): 7.893e-05 cents (8.8% lower).
- Root cause: a tiny density change; inaudible; not a discovery.

### OF-5 SRF vs decay (audible contrast)
- In `PUBLIC-STEM-SRF-COUNTER-DECAY`: 528 Hz and 792 Hz lines decay exponentially with tau = {l528['tau_s']:.3f} s and {l792['tau_s']:.3f} s (R^2 = {l528['R2_linear']:.6f} and {l792['R2_linear']:.5f}; -12.49 dB over 57.5 s). Equivalent Q = pi*f*tau = {l528['Q_equiv_pi_f_tau']:.0f} and {l792['Q_equiv_pi_f_tau']:.0f}.
- The 396 Hz line is sustained: after a rise (-40.6 dB at 1 s to -24.9 dB at 10 s) its level moves by {sus['spread_dB_20_to_58s']:.3f} dB between 20 s and 58 s.
- This stem has no short-decay tails; the contrast is between the two 40 s decays and the sustained line. A real superconducting cavity at Q ~ 1e10 would ring about 1e5 times longer than the modelled Q ~ 1e5.
- Root cause: linear resonance with a chosen time constant; mono-exponential; no reversal of any decay.

## 7. What this does and does not show
- It shows the files behave like 16-bit rounding of a rich, partly repeating waveform, with exact, explainable structure.
- It cannot show new physics (simulation of model-generated audio). Survivors beyond known causes: **0**.
- Tier A threshold F >= 180.5 (global 5%); Tier B thresholds as in section 5; all numbers above come from files under `work/` and `PLAN-ADDENDUM-*.json`.

## 8. Files
See `FILE-LIST.txt` for the full list with modes. Main outputs: `REPLICATION-B-REPORT.md`, `REPLICATION-B.md`, `REPLICATION-B.json`, `png/REP-B-fig1..4*.png`, `work/*.json`, `code/*.py`.
"""
open(RB+'/REPLICATION-B-REPORT.md', 'w').write(md)
open(RB+'/REPLICATION-B.md', 'w').write(md)
rj = dict(credit="the project, with the AI assistant review (Project-tooling Bot)", plan_sha256=plan_h, n_series=43, tests_tierB=2107, tests_tierA=43*2**20,
          candidates_new_physics=0, candidates_tierB=cand, pair_detections=[p for p in Tb['pairs'] if p['global_p_bonf'] <= 0.05],
          tierA=dict(threshold_F=180.495, total_lines=TA['total_lines'], series_with_lines=len(nz), quiet_series=quiet, per_series=[{k: r[k] for k in ('name', 'n_lines_global5pct', 'max_F', 'max_A_over_sigma')} for r in TA['series']]),
          flags=dict(OF1=of1, OF3=of3, OF4=of4, OF5=F5, comb_post_hoc=comb), controls=dict(quantisation_check=Q, injection=fs['upper_limits'], tierA_injection=fs['tierA_injection'], false_positive_A0=fs['false_positive_A0']),
          note="A simulation cannot show new physics.")
open(RB+'/REPLICATION-B.json', 'w').write(json.dumps(rj, indent=1, default=float))
print('written')
