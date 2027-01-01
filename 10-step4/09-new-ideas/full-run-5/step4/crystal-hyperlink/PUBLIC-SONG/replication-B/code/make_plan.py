# PUBLIC REDACTION of a frozen file. The original frozen file and its SHA-256 are held privately; this copy differs only in one privacy wording line (generic project label). Do not use this copy's hash as the pre-registration commitment.
import json, hashlib, time, os
from repb_common import *
names = series_names; d, c = blocks
S = len(names); P = S*(S-1)//2
nind = (22050-20)/(2*4.0/(2**21/44100))
plan = {
 "title": "REPLICATION-B pre-registered analysis plan (frozen BEFORE any residual sample value was read)",
 "credit": "the project, with the AI assistant review (Project-tooling Bot)",
 "frozen_local_time": time.strftime('%Y-%m-%d %H:%M:%S %Z'),
 "blindness": "Only metadata was read before freezing: file names, array shapes/dtypes, the residual index 'what/credit/privacy' text, and one per-series 'rms' field (F10: 8.8e-6, equal to the 16-bit LSB/sqrt(12)). No DEEP-DIG, REFEREE, PREPRINT, NOISE-SONG or other replication file was opened. Residual sample values and all spectra were NOT looked at before this freeze.",
 "data": {"n_series": S, "series": names, "note": "44 residual .npy arrays (FULLMIX + 43 NOTE) plus the index JSON = 45 files; each array has 2,646,000 samples at 44,100 Hz (60 s)."},
 "seed": SEED,
 "design": {
   "discovery_block_index": d, "confirmation_block_index": c, "block_len": NBLK,
   "block_selection": "numpy default_rng([20261205,1]); blocks of 8192 samples, indices 8..313; confirmation block is a different, non-adjacent block. Chosen blind, same blocks for all series.",
   "tierA": {"segment": [TIERA_START, TIERA_START+TIERA_LEN], "method": "full-length multitaper harmonic F-test, NW=4, K=7 DPSS tapers, 4x zero-padded", "analytic_null": "F(2,12): p=(1+F/6)^-6", "independent_frequencies_per_series": round(nind), "trials_tierA": round(nind)*S},
   "tierB_stats": {
     "mt_F": "max over f>=20 Hz of Thomson harmonic F-statistic (NW=4,K=7, 4x oversampled) on the 8192-sample block",
     "ls": "max normalised Lomb-Scargle power (generalised, no floating mean) on a fixed random 60% sub-sample of the block (mask seeded [seed,2,block]); computed exactly via masked FFTs",
     "bic": "max squared bicoherence b2(f1,f2), Welch L=256 hop 128 Hann (63 segments), f1>=f2, f1<=64 bins (<=11 kHz), f1+f2<=128 bins",
     "hht": "own EMD (cubic-spline envelopes, <=9 IMFs, <=10 sifts, SD<0.2); stat = max over IMFs with energy fraction>=1e-3 of (energy fraction)/(amplitude-weighted std(IF)/mean(IF)) from the Hilbert transform",
     "sampen": "sample entropy m=2, r=0.2*std on first 4096 samples of the block (two-sided test)",
     "hfd": "Higuchi fractal dimension, kmax=16, full block (two-sided test)",
     "mp": "matrix profile best motif: max z-normalised Pearson r over all non-trivial window pairs, window m=64, exclusion m, first 4096 samples (upper tail = repeated motif)",
     "xcoh": "cross-coherence matrix, Welch L=256 hop 128 Hann (63 segs): per pair (a) max over bins of magnitude-squared coherence, (b) broadband mean coherence; null from independently surrogated series"},
   "nulls": {
     "iaaft": "IAAFT (<=40 iterations; keeps amplitude distribution and power spectrum) -- PRIMARY null for amplitude-distribution, phase-coupling, entropy, FD, motif and HHT statistics",
     "pr": "phase-randomised (keeps the periodogram exactly) -- SECONDARY null",
     "bg": "background-resampled Gaussian noise with the running-median (129 bins) smoothed spectrum -- used because IAAFT and phase-randomised surrogates keep every spectral line exactly, so a periodogram-line statistic is vacuous against them; this null destroys narrow lines while keeping the broadband shape",
     "n_surrogates_each": NSURR, "stage2": "any cell with local p<=0.01 gets 20000 extra IAAFT and 5000 extra PR surrogates (discovery block) and 1000 of each on the confirmation block"},
   "p_local": "(1+#{null>=obs})/(1+B), one-sided upper tail; for mp lower tail is not used (high r = repeated motif); sampen and hfd two-sided = min(1, 2*min(upper,lower)). Cross-coherence p per pair computed against the pooled null of all pairs in each replicate? NO: per pair, from that pair's own 1000 replicate values.",
 },
 "trials_factor": {
   "tierB_cells": S*7, "pair_tests": P*2, "tierB_total_tests": S*7+P*2,
   "tierA_tests": round(nind)*S,
   "global_primary": "Westfall-Young max-T style family-wise p: for every replicate b, take the minimum over all tierB tests of the rank-based p of that replicate's statistic against the other replicates; global p = (1+#{b: minp_b <= observed minp})/(1+B). Computed separately against the IAAFT, PR and BG nulls.",
   "global_secondary": "Sidak/Bonferroni: min(1, N_tests * p_local) with N_tests above; Benjamini-Hochberg q at 0.05 across all tierB tests; tierA: Sidak with trials_tierA.",
   "gpd_tails": "for injection-recovery thresholds only: generalised Pareto fit to the top 10% of the IAAFT null, extrapolated to p=0.05/(46*7)."},
 "candidate_rule": "A CANDIDATE needs ALL of: (1) global WY p<=0.05 against the primary (IAAFT) null (or tierA Sidak p<=0.05); (2) local p<=0.01 against the PR null for non-line statistics, or against the BG null for line statistics; (3) replication in the confirmation block (same statistic, local p<=0.05 from its own surrogates, and for line statistics same frequency within 2 bins); (4) injection-recovery shows the method could see an effect of that size. Anything else is reported as 'not a candidate'. Cells with local p<=0.01 are listed as 'near candidates' (about 1% of tests are expected by chance).",
 "injection_recovery": {
   "series_chosen": "4 series: FULLMIX plus 3 chosen by default_rng([20261205,5]).choice from the NOTE series",
   "levels_A_over_sigma": [0.02,0.04,0.08,0.16,0.32,0.64], "trials_per_level": 100,
   "injected_into": "an IAAFT surrogate of the discovery block (so recovery does not depend on the real data); threshold = GPD-extrapolated IAAFT-null quantile (primary, per cell family) at p=0.05/(46*7)",
   "types": {"sine": "random-frequency sinusoid (mt_F, ls, hht, sampen, hfd, mp)", "coupled": "three phase-locked sinusoids f1,f2,f1+f2 with amplitude A each (bic)", "motif": "random 64-sample pattern at relative amplitude A repeated 8 times at random positions (mp)", "chaos": "logistic-map r=3.9 series scaled to A*sigma (sampen, hfd)", "common_line": "one sinusoid of amplitude A added to two series (cross-coherence)"},
   "tierA_injection": "3 series, A/sigma levels in [0.0005,0.001,0.002,0.004,0.008], 10 trials per level, full-length pipeline, threshold = Sidak global 5% analytic F",
   "upper_limit_definition": "95% upper limit on a sinusoid amplitude = smallest A with >=95% recovery (linear interpolation of recovery vs log A); converted to absolute units with each series' rms; expressed in 16-bit LSB and dBFS"},
 "hypotheses_predicted_before_looking": {
   "H_quant": "The residuals are 16-bit rounding errors (uniform in +-LSB/2, rms about 8.8e-6 on a +-1 scale). Prediction P1: broadband, near-white spectrum, near-uniform amplitude histogram (kurtosis about 1.8). Prediction P2: for tonal notes whose frequency has a short period against 44,100 Hz, rounding error is periodic, so lines sit at integer multiples of one fundamental f0; test = comb test (>=90% of tierA lines with F>=Sidak threshold within 0.5 Hz of integer multiples of the lowest line). Prediction P3: the 'candidates after LEE = 4123' count of OF-2 is explained by comb lines and leakage; my own count will be reported next to it.",
   "H_null": "No line, coupling, motif or cross-series structure beyond H_quant."},
 "flag_protocols": {
   "OF-1": "cancel_dB=-596: (a) compute x+(-x) in float64 and int16 for the public WAVs: expect exactly 0. (b) Test whether -596.0 can be reproduced as 20*log10((eps)/ref) for eps in {1e-30,1e-300,2.2e-16,1e-12} and ref in {rms, peak} of every public WAV (mono-mixed); report any combination within 0.5 dB, with the number of combinations tried as the trials factor. Root cause class expected: floor/epsilon guard, not physics.",
   "OF-2": "n_candidates_after_LEE=4123: run my own line search (tierA F-test, Sidak 5%) on all series; report my count, and how many lines are exact-harmonic (H_quant P2). Root cause class: rounding periodicity and leakage.",
   "OF-3": "inside_minus_outside_rms=0.08712682991419995: for the public mono tracks and the 2-channel tracks mixed to mono, compute rms R, and the implied attenuation a=1-0.0871268/R of a zero-delay attenuated copy; test whether a matches a round dB value k in {0.5,1,...,24} dB within 0.5% (number of tracks*48 candidates = trials factor). Also show that for any attenuated/delayed copy the rms difference is R*sqrt(1+a^2-2a*rho(d)), i.e. built in. If no match: 'definition not recoverable from public files; difference is built-in by construction, not a field effect'.",
   "OF-4": "Minnaert frequency f ~ 1/R*sqrt(3*gamma*p/rho): df/f=-0.5*drho/rho. For 100 ug/L lead in water: (i) drho/rho=1e-7 mass-addition -> cents=1200*log2(1-0.5e-7); (ii) with displaced-water correction drho/rho=1e-7*(1-1000/11340). Compare with 8.656170014763026e-05 cents. No data needed beyond constants.",
   "OF-5": "Analyse PUBLIC-STEM-SRF-COUNTER-DECAY WAV: Hilbert envelope (20 ms smoothing), onset detection, for each event fit log-envelope slope -> tau; report distribution of tau, ratio of long to short tau, linearity tests (log-envelope linear R^2; tau independent of event amplitude, Spearman). Expect two clusters of tau with mono-exponential decay = linear resonators tau=Q/(pi f); no reversal of any decay."},
 "limits_stated_up_front": [
   "A simulation / numerical analysis of model-generated audio cannot show new physics. At most it can show structure in the files; physical novelty needs a bench test.",
   "Surrogate p-values are resolved to 1/1001 (stage 1) so global significance at 5% for a family of ~2200 tests relies on the Westfall-Young min-p construction, GPD tails and stage 2."],
 "privacy": "No dates of birth, no private-project design details, no addresses or phones, nothing from the owner's private notes.",
 "code_sha256_at_freeze": {f: hashlib.sha256(open(f,'rb').read).hexdigest for f in ['repb_lib.py','repb_common.py','stage_real.py','stage_null.py','stage_tierA.py']},
}
b = json.dumps(plan, indent=1, sort_keys=True).encode
open(RB+'/PLAN-FROZEN.json','wb').write(b)
h = hashlib.sha256(b).hexdigest
open(RB+'/PLAN-FROZEN.sha256','w').write(h+'  PLAN-FROZEN.json\n')
print(h)
