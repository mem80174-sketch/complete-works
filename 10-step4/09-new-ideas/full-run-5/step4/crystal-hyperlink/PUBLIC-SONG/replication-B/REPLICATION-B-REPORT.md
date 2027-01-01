# REPLICATION-B — blind, independent replication of the public song's residual search

the project, with the AI assistant review (project-tooling). Open science, public-safe. Written Sat Dec 5 2026 (America/Los_Angeles).

## 1. Plain-English summary

I re-checked the song's 44 leftover "rounding" files (the file set says 45 because one of them is the index) and the 5 flags with my own code, from scratch, without opening anyone else's conclusions.

- **Nothing new was found.** Every statistical oddity that survived my strict rules traces to an ordinary cause: 16-bit rounding of a repeating waveform, rounding of a fading tail, or one file being the exact mirror (sign-flipped copy) of another. **Zero candidates for new physics.**
- **Rounding is confirmed as the source.** In all 39 steady series the leftover is uniformly spread between -half and +half of one 16-bit step, never larger, with the expected strength (within 0.1%).
- **Real structure exists, and it is explained.** 15 of 43 series contain true spectral lines (13,818 lines above the global 5% bar, 13,627 of them in one file, singing_coil); 28 series contain none. Where I could test it, the lines sit on a comb of a long repeating pattern (harmonica: 4.1667 s; singing_coil: 16.42 s). That is how rounding of a repeating waveform looks.
- **36 of 38 pre-selected detections** (sample entropy collapsing, repeated motifs, fractal dimension) passed all my rules, and every one is that same deterministic-rounding structure or the decay-tail files (which are not noise-like at all). Two did not replicate in the second time block.
- **The 5 flags:** OF-4 reproduced exactly; OF-1 is an exact zero, whose "-596 dB" label I could not reproduce; OF-3 is built in and I could not recover its definition; OF-5 is two clean 40.00 s exponential decays plus one sustained line (linear ringing); OF-2's count (4123) is not comparable to mine (13,818) but the cause class is confirmed.
- **Plainly:** a numerical analysis of model-generated audio cannot show new physics. At most it can show structure in the files. New physics would need a bench test with real hardware.
- **Honest limits of this check:** my HHT and matrix-profile statistics were blind to the injected test signals (recovery ~0 up to 0.64 sigma), so they cannot give upper limits; the full-length line search tops out at 50-88% recovery for lines of 0.032-0.064 sigma because of its frequency grid.

## 2. Pre-registration and blindness

- Plan frozen before any residual sample value or spectrum was computed: `PLAN-FROZEN.json` (sha256 `84f80ba33e717bab0e582a62f9d60d4f2dffa25fad5a8cb9be6f85c04ba42c6d`). Metadata read before the freeze is listed inside it. Amendments, all disclosed: `PLAN-ADDENDUM-1.json` (all-zero array excluded, per-block normalisation) and `PLAN-ADDENDUM-2.json` (list of every deviation, written after the run).
- Data: 43 analysed series (FULLMIX + 42 notes). `NOTE-decay_Th232` is identically zero and was excluded. `NOTE-decay_K40`, `decay_U235`, `decay_U238` (and partly `canon_phi`) are non-stationary decaying tails; they are reported but flagged.
- Not opened: DEEP-DIG*, REFEREE*, PREPRINT*, NOISE-SONG*, other replication files. Not opened:.
- Methods (own code, `code/repb_lib.py`): multitaper harmonic F-test (NW=4, K=7), Lomb-Scargle on a random 60% subsample, bicoherence, cross-coherence matrix, own EMD + Hilbert, sample entropy, Higuchi fractal dimension, matrix profile (best motif). Nulls: IAAFT, phase-randomised, and a background-resampled Gaussian null (needed because IAAFT and phase-randomisation keep every spectral line, so they cannot test lines). 1000 surrogates each, all 43 series, 3 nulls: 129,000 surrogate analyses.
- Split: discovery block 214 (8192 samples), confirmation block 296, chosen blind by seeded RNG, plus a full-length Tier A line search on 2^21 samples.
- Trials: Tier B = 301 cells + 1,806 pair tests = 2,107 tests. Tier A = 43 x 1,048,576 bins = 45,088,768 tests, threshold F >= 180.5.

## 3. Controls

| control | result |
|---|---|
| F-test null calibration on synthetic white noise (2^21 samples) | P(F>48) = 1.67e-6 observed vs 1.88e-6 expected; max F in three runs 53.5 / 84.3 / 86.7, all below the 180.5 bar |
| Quiet series as built-in negative controls | 28 of 43 series have zero lines above the bar (FULLMIX, FLOW_song, element_chord, mist_chamber, shepard_up/down, Hbeta/Halpha/NaD/OIII, SchF1-3, bubbles, plasma_fp, ...) |
| False-positive rate with nothing injected (A=0, 400 blocks, 21 stat x null columns) | at most 0.0025 per column (1 hit in 400); target was 0.0002 |
| Exact replication inside the data | `NOTE-HIS9` equals `-NOTE-HIS18` sample for sample (max |difference| 0.0); both give identical F-lines, identical sample entropy and coherence 1.0; in a 2^20-sample check all other pairs have |correlation| <= 0.003 |
| Confirmation block | 36 of 38 eligible cells replicate (p <= 0.05); NOTE-Halpha_vis sampen (p=0.18) and NOTE-percussion_eye sampen (p=0.08) do not, so they are **not** candidates |
| Surrogate-type agreement | for all 36 accepted cells the phase-randomised (or BG) null also gives local p <= 0.01 |

### Injection-recovery (injected into IAAFT surrogates of the discovery block, 4 series, 100 trials/level, threshold = global 5% over 308 cells)

| signal / method | 95% recovery amplitude (worst of 4 series) |
|---|---|
| sine, Lomb-Scargle (BG null) | 0.30 sigma (= 2.7e-06 of full scale, -112 dBFS peak) |
| sine, multitaper F (IAAFT null) | 0.54 sigma (= 4.8e-06 of full scale, -106 dBFS peak) |
| sine, multitaper F (BG null) | not reached up to 0.64 sigma |
| phase-locked triplet, bicoherence | 0.31 sigma (= 2.7e-06 of full scale, -111 dBFS peak) |
| logistic-map chaos, Higuchi dimension | 0.50 sigma (= 4.4e-06 of full scale, -107 dBFS peak) |
| common line in two series, cross-coherence | 0.29 sigma (= 2.6e-06 of full scale, -112 dBFS peak) |
| sine, HHT statistic | not reached up to 0.64 sigma |
| repeated 64-sample motif, matrix profile | not reached up to 0.64 sigma |
| chaos, sample entropy | not reached up to 0.64 sigma |

Tier A (full length, 2^21 samples, threshold F>=180.5), recovery fraction of an injected sine (8 trials per cell, random frequency):

| series | A=0.004 sigma | 0.008 | 0.016 | 0.032 | 0.064 |
|---|---|---|---|---|---|
| FULLMIX | 0.00 | 0.00 | 0.25 | 0.88 | 0.75 |
| NOTE-Hbeta_vis | 0.00 | 0.00 | 0.12 | 0.62 | 0.75 |
| NOTE-528 | 0.00 | 0.00 | 0.38 | 0.50 | 0.88 |

Recovery plateaus at 75-88% (at 0.064 sigma) instead of reaching 100% because the F-test is evaluated on a 4x oversampled frequency grid; for strong lines the statistic is very narrow in frequency. Sigma is the residual rms = 8.81e-6 of full scale (one 16-bit step/sqrt(12)); 0.032 sigma = 2.8e-7 of full scale = -131 dBFS peak.

## 4. Upper limits (nothing found in the quiet series)

- In the 28 quiet series, no sinusoidal line is present above F=180.5 at global 5%. Full-length recovery was 12-38% at 0.016 sigma, 50-88% at 0.032 sigma and 75-88% at 0.064 sigma, so a steady sine of **>= 0.064 sigma (5.6e-7 of full scale, about -125 dBFS peak)** would have been flagged in at least ~75% of cases; weaker ones are not excluded with 95% power.
- Block level (8192 samples): sinusoid > 0.3 sigma (Lomb-Scargle), > 0.54 sigma (multitaper), common line in two series > 0.29 sigma, phase-locked triplet > 0.31 sigma.
- No limits can be quoted for HHT or matrix-profile motifs from this run (they never recovered the injections up to 0.64 sigma).

## 5. Candidate list (global significance)

Rule (all fixed in advance): extrapolated local p times 2,107 tests <= 0.05 against the primary null; local p <= 0.01 against the secondary null; replication in the confirmation block (p <= 0.05); injection-recovery sensitivity of the method. Westfall-Young global p, resolution floor: **0.001** (every listed test sits beyond all 1000 surrogates, so the floor applies; stage 2 was not run, see addendum 2).

| series | statistic | observed | z (primary null) | local p, extrapolated | global p (Bonferroni, 2107) | secondary null p | confirmation block p | passes 1-3 |
|---|---|---|---|---|---|---|---|---|
| NOTE-15Hz | sampen | 0.6923 | -152.1 | beyond null support (z=-152.06) | 0.0e+00 | 0.002 | 0.002 (z -150.4) | yes |
| NOTE-15Hz | hfd | 2.022 | 9.6 | 8.8e-22 (z=9.59) | 1.9e-18 | 0.002 | 0.002 (z 8.4) | yes |
| NOTE-15Hz | mp | 0.999 | 16.8 | beyond null support (GPD) | 0.0e+00 | 0.001 | 0.001 (z 17.0) | yes |
| NOTE-16Hz | sampen | 0.6816 | -153.5 | beyond null support (z=-153.53) | 0.0e+00 | 0.002 | 0.002 (z -150.5) | yes |
| NOTE-16Hz | hfd | 2.018 | 11.1 | 7.4e-29 (z=11.15) | 1.6e-25 | 0.002 | 0.002 (z 10.5) | yes |
| NOTE-16Hz | mp | 0.9599 | 14.8 | beyond null support (GPD) | 0.0e+00 | 0.001 | 0.001 (z 17.3) | yes |
| NOTE-5.82fold | sampen | 1.406 | -85.1 | beyond null support (z=-85.07) | 0.0e+00 | 0.002 | 0.002 (z -44.9) | yes |
| NOTE-F10 | sampen | 1.108 | -111.4 | beyond null support (z=-111.43) | 0.0e+00 | 0.002 | 0.002 (z -74.4) | yes |
| NOTE-F10 | mp | 0.9678 | 16.4 | beyond null support (GPD) | 0.0e+00 | 0.001 | 0.001 (z 12.6) | yes |
| NOTE-F11 | sampen | 1.911 | -29.6 | 1.0e-192 (z=-29.61) | 2.2e-189 | 0.002 | 0.002 (z -8.0) | yes |
| NOTE-F12 | sampen | 2.095 | -9.5 | 1.8e-21 (z=-9.52) | 3.7e-18 | 0.002 | 0.002 (z -17.0) | yes |
| NOTE-HIS13 | sampen | 0.9473 | -130.5 | beyond null support (z=-130.46) | 0.0e+00 | 0.002 | 0.002 (z -104.4) | yes |
| NOTE-HIS13 | mp | 0.7258 | 5.6 | beyond null support (GPD) | 0.0e+00 | 0.001 | 0.038 (z 2.0) | yes |
| NOTE-HIS18 | sampen | 1.327 | -90.4 | beyond null support (z=-90.40) | 0.0e+00 | 0.002 | 0.002 (z -46.6) | yes |
| NOTE-HIS41 | sampen | 0.7982 | -145.6 | beyond null support (z=-145.58) | 0.0e+00 | 0.002 | 0.002 (z -125.1) | yes |
| NOTE-HIS41 | mp | 0.9784 | 16.3 | beyond null support (GPD) | 0.0e+00 | 0.001 | 0.001 (z 15.1) | yes |
| NOTE-HIS7 | sampen | 1.008 | -123.7 | beyond null support (z=-123.70) | 0.0e+00 | 0.002 | 0.002 (z -88.2) | yes |
| NOTE-HIS9 | sampen | 1.327 | -93.0 | beyond null support (z=-93.05) | 0.0e+00 | 0.002 | 0.002 (z -48.2) | yes |
| NOTE-Halpha_vis | sampen | 2.129 | -6.2 | 4.9e-10 (z=-6.22) | 1.0e-06 | 0.002 | 0.180 (z -1.3) | NO |
| NOTE-NaD1_vis | sampen | 2.052 | -13.9 | 3.8e-44 (z=-13.94) | 7.9e-41 | 0.002 | 0.002 (z -4.6) | yes |
| NOTE-NaD2_vis | sampen | 2.026 | -17.2 | 2.1e-66 (z=-17.21) | 4.5e-63 | 0.002 | 0.002 (z -5.1) | yes |
| NOTE-SchF1 | sampen | 1.651 | -55.2 | beyond null support (z=-55.24) | 0.0e+00 | 0.002 | 0.002 (z -32.1) | yes |
| NOTE-SchF2 | sampen | 1.495 | -72.3 | beyond null support (z=-72.29) | 0.0e+00 | 0.002 | 0.002 (z -43.7) | yes |
| NOTE-SchF3 | sampen | 1.054 | -119.8 | beyond null support (z=-119.85) | 0.0e+00 | 0.002 | 0.002 (z -97.9) | yes |
| NOTE-bubbles | sampen | 0.7207 | -152.0 | beyond null support (z=-151.96) | 0.0e+00 | 0.002 | 0.002 (z -132.9) | yes |
| NOTE-bubbles | mp | 0.8227 | 9.5 | beyond null support (GPD) | 0.0e+00 | 0.001 | 0.001 (z 11.6) | yes |
| NOTE-decay_K40 | ls | 0.5062 | 49.5 | 3.9e-15 (GPD) | 8.2e-12 | 0.001 | 0.001 (z 53.9) | yes |
| NOTE-decay_K40 | hfd | 1.114 | -8.5 | 1.9e-17 (z=-8.50) | 4.0e-14 | 0.002 | 0.002 (z -2.1) | yes |
| NOTE-decay_K40 | mp | 1 | 1.4 | beyond null support (GPD) | 0.0e+00 | 0.001 | 0.001 (z 1.3) | yes |
| NOTE-decay_U235 | ls | 0.5055 | 51.4 | beyond null support (GPD) | 0.0e+00 | 0.001 | 0.001 (z 53.5) | yes |
| NOTE-decay_U235 | hfd | 1.114 | -8.8 | 8.8e-19 (z=-8.85) | 1.8e-15 | 0.002 | 0.002 (z -8.6) | yes |
| NOTE-decay_U235 | mp | 1 | 1.4 | beyond null support (GPD) | 0.0e+00 | 0.001 | 0.001 (z 1.3) | yes |
| NOTE-decay_U238 | ls | 0.5057 | 48.8 | 6.4e-22 (GPD) | 1.3e-18 | 0.001 | 0.001 (z 51.3) | yes |
| NOTE-decay_U238 | mp | 1 | 1.3 | beyond null support (GPD) | 0.0e+00 | 0.001 | 0.001 (z 1.4) | yes |
| NOTE-percussion_eye | sampen | 2.026 | -16.0 | 9.0e-58 (z=-16.02) | 1.9e-54 | 0.002 | 0.082 (z -1.8) | NO |
| NOTE-percussion_eye | mp | 0.9547 | 12.0 | beyond null support (GPD) | 0.0e+00 | 0.001 | 0.001 (z 15.2) | yes |
| NOTE-red750 | sampen | 2.09 | -10.3 | 5.7e-25 (z=-10.32) | 1.2e-21 | 0.002 | 0.002 (z -17.5) | yes |
| NOTE-singing_coil | sampen | 2.134 | -5.9 | 4.2e-09 (z=-5.87) | 8.9e-06 | 0.002 | 0.002 (z -5.1) | yes |

Reading it: sampen z-values of -85 to -153 mean the residual is far more regular than a random sequence with the same spectrum and histogram. mp near 1.0 means a 64-sample stretch repeats almost exactly. For `NOTE-15Hz` the matched stretch is a clean sawtooth-like rounding pattern (values -0.54, 0.26, -0.93, -0.13, 0.69 ... of half a step), i.e. rounding of a slowly drifting signal. Matrix-profile cells: the method did not recover injected motifs, so those rows show structure, not a calibrated amplitude. decay_* rows come from non-stationary tails and the stationary null does not strictly apply to them.

Pair (cross-coherence) detections with global p <= 0.05 (pooled null of 946,000 values; max-coherence 99.99% level 0.80, mean-coherence 99.99% level 0.053):

| series A | series B | statistic | observed (discovery / confirmation) | pooled p | global p |
|---|---|---|---|---|---|
| NOTE-HIS18 | NOTE-HIS9 | pair_max | 1 / 1 | 1.1e-06 | 2.3e-03 |
| NOTE-HIS18 | NOTE-HIS9 | pair_mean | 1 / 1 | 1.1e-06 | 2.3e-03 |
| NOTE-decay_K40 | NOTE-decay_U235 | pair_max | 1 / 1 | 1.1e-06 | 2.3e-03 |
| NOTE-decay_K40 | NOTE-decay_U235 | pair_mean | 0.97 / 0.4976 | 1.1e-06 | 2.3e-03 |
| NOTE-decay_K40 | NOTE-decay_U238 | pair_max | 1 / 1 | 1.1e-06 | 2.3e-03 |
| NOTE-decay_K40 | NOTE-decay_U238 | pair_mean | 0.5084 / 0.3893 | 1.1e-06 | 2.3e-03 |
| NOTE-decay_U235 | NOTE-decay_U238 | pair_max | 1 / 1 | 1.1e-06 | 2.3e-03 |
| NOTE-decay_U235 | NOTE-decay_U238 | pair_mean | 0.4118 / 0.9526 | 1.1e-06 | 2.3e-03 |

HIS9/HIS18: exact sign-flipped copies. decay_K40/U235/U238: three exponentially fading tails that are coherent with one another in the block (max-coherence 1.0); not noise-like. No other pair passes (FLOW_song/SchF1 and bubbles/shepard_down pairs had local p=0.001 against their own 1000 replicates but pooled global p > 0.05).

**Root causes of the candidates:** (a) rounding of repeating or slowly drifting waveforms; (b) decaying tails below half a step; (c) exact mirror copy. **Candidates for anything new: 0.** Tier A lines: 15 series, 13,818 lines, all with a deterministic origin; under the null 0.05 are expected.

## 6. The five flags

### OF-1 cancel_dB = -596.0 (forward + inverse)
- Independent check: x + (-x) is **exactly 0** for all 18 public WAVs, in int16 and float64 (max |sum| = 0).
- Reproducing -596.0 as 20*log10(eps/ref): the pattern fits eps = 1e-30 and a reference level of 0.631 = -4.0 dBFS exactly. Of 288 combinations (18 tracks x 4 eps x 2 references x 2 formulas) **0 matched within 0.05 dB**, because no public track has peak or rms at -4.0 dBFS (peaks are -3.0 dBFS; rms 0.085-0.212).
- Root cause: exact cancellation reported through a tiny guard constant. Not physics. The precise formula is **unexplained from public files**.

### OF-2 n_candidates_after_LEE = 4123 (residual line search)
- My own count: **13,818** lines above the global 5% bar, in 15 of 43 series (singing_coil 13,627; harmonica 134; percussion_eye 28; the other 12 series 1-5 each; 28 series zero). Different definition and trials factor, so not comparable with 4123.
- Cause: rounding of repeating waveforms. Harmonica: 96 of 134 lines sit on a 0.24 Hz comb (period 183,750 samples = 4.1667 s from the autocorrelation peak; chance fraction 3.3%, binomial p = 1.7e-109). singing_coil: 176 of 200 lines sit on a 0.0609 Hz comb (period 724,226 samples = 16.42 s; p = 1.6e-126). The pre-registered comb search (periods up to 30,000 samples) returned 26,250 samples for harmonica (p=1.2e-14; exactly 1/7 of the 183,750-sample period) and 27,983 for singing_coil (p=2.6e-5; not a divisor of the true period, so treat as spurious). The long-period tests above are post hoc.
- Lines are tiny: 0.004-0.017 sigma in most series, 0.05 sigma in singing_coil.
- For the 12 series with 1-5 lines, the comb origin is likely but **not proven** (unexplained at line level).

### OF-3 inside_minus_outside_rms = 0.0871268
- Any attenuated, delayed copy gives rms difference R*sqrt(1+a^2-2a*rho(d)): the number is built in.
- Implied attenuation for each public track is in `work/flags_wav.json`. One track matched a round value (STEM-BUBBLES-12s: a = 0.1994 vs 14 dB = 0.1995, 0.06% off), but chance alone gives 0.16 per track, i.e. about 2.4 matches over the 15 usable tracks. Treated as coincidence.
- Root cause: built in by construction. The exact definition is **not recoverable** from public files.

### OF-4 Minnaert shift at 100 ug/L = 8.656170e-05 cents
- Mass-addition only (density change 1e-7, frequency changes by half of it): 8.656170e-05 cents. Ratio to the flag: 1.00000005. **Reproduced exactly.**
- With the displaced water counted (density change 9.118e-8): 7.893e-05 cents (8.8% lower).
- Root cause: a tiny density change; inaudible; not a discovery.

### OF-5 SRF vs decay (audible contrast)
- In `PUBLIC-STEM-SRF-COUNTER-DECAY`: 528 Hz and 792 Hz lines decay exponentially with tau = 39.997 s and 40.020 s (R^2 = 0.999996 and 0.99987; -12.49 dB over 57.5 s). Equivalent Q = pi*f*tau = 66346 and 99577.
- The 396 Hz line is sustained: after a rise (-40.6 dB at 1 s to -24.9 dB at 10 s) its level moves by 0.043 dB between 20 s and 58 s.
- This stem has no short-decay tails; the contrast is between the two 40 s decays and the sustained line. A real superconducting cavity at Q ~ 1e10 would ring about 1e5 times longer than the modelled Q ~ 1e5.
- Root cause: linear resonance with a chosen time constant; mono-exponential; no reversal of any decay.

## 7. What this does and does not show
- It shows the files behave like 16-bit rounding of a rich, partly repeating waveform, with exact, explainable structure.
- It cannot show new physics (simulation of model-generated audio). Survivors beyond known causes: **0**.
- Tier A threshold F >= 180.5 (global 5%); Tier B thresholds as in section 5; all numbers above come from files under `work/` and `PLAN-ADDENDUM-*.json`.

## 8. Files
See `FILE-LIST.txt` for the full list with modes. Main outputs: `REPLICATION-B-REPORT.md`, `REPLICATION-B.md`, `REPLICATION-B.json`, `png/REP-B-fig1..4*.png`, `work/*.json`, `code/*.py`.
