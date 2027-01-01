import json, hashlib, os, time
from pathlib import Path
D = Path("PUBLIC-SONG/deep-dig")
plan = {
 "what": "DEEP-DIG pre-registration, frozen before any new test is run on the residuals.",
 "credit": "the project, with the AI assistant review (Project-tooling Bot)",
 "frozen_at_local": time.strftime("%Y-%m-%d %H:%M %Z"),
 "data": "PUBLIC-SONG/residuals: 44 float64 arrays (1 full-mix + 43 per-voice) + 1 index JSON = 45 files. Plus the 5 ODD-FINDER flags.",
 "hypotheses_for_flags": {
  "OF-1": "cancel_dB=-596 is exact float zero (x + (-x) == 0) plus the 1e-30 epsilon in test_overlay_and_protocol; not a measured floor.",
  "OF-2": "4123 candidates come from miscalibrated statistic z=(P-median)/median on exponential periodogram bins, judged against a Gaussian 5-sigma; injection SNR defined per-sample, so recovery saturates by FFT processing gain.",
  "OF-3": "inside-outside rms = quadrature sum of mid and a 20 ms delayed 0.2x copy (weakly correlated).",
  "OF-4": "dilute-solution formula; check sign of cents field.",
  "OF-5": "tau=40 s stand-in inside a 60 s window; ring-down is truncated by duration and fade.",
 },
 "re_runs": ["float64 re-render at 44100 (bit-exact reproduction check)", "re-render at 88200 Hz (aliasing)", "seed 4461 and 4462 (seed-dependent parts)", "actual WAV truncation error vs rounding residual"],
 "spectral_estimators": ["Hann", "Blackman-Harris", "DPSS multitaper NW=4 K=7 with Thomson harmonic F-test"],
 "residual_tests": ["amplitude uniformity (KS vs U(-LSB/2,LSB/2))", "spectral flatness", "zero-lag correlation and Welch magnitude-squared coherence matrix across all 44 arrays", "bicoherence (nfft 256) vs phase-randomized surrogates", "cyclostationarity: spectrum of r^2 envelope at cycle frequencies", "Morlet wavelet power of envelope", "EMD/Hilbert-Huang IMF energy and instantaneous frequency", "targeted frequencies: the 41,18,7,9,13 Hz and octaves 40-4000 Hz, Schumann 7.83/14.3/20.8/27.3/33.8 Hz, tempo 1.58208 Hz x k=1..20, golden ratio phi-multiples of 55 Hz, Fibonacci 55..1597 Hz, orbit-ratio set from planetary period ratios folded to 40-4000 Hz", "Higuchi fractal dimension kmax=10, sample entropy m=2 r=0.2 sd on 4000-sample segments", "persistent homology H1 max persistence of a delay embedding (500 points) via ripser"],
 "surrogates": {"phase_randomized": 19, "IAAFT": 19, "IAAFT_iterations": 30, "white_uniform_same_rms_for_frozen_old_pipeline": 10},
 "decision_rules": {
  "candidate": "global p < 2.87e-7 (5 sigma one-sided) after a global look-elsewhere correction over all tests listed here (Sidak over the counted number of independent trials), AND agreement of at least 2 independent methods (e.g., multitaper F-test and Blackman-Harris peak), AND survival of surrogate comparison.",
  "surrogate_tests": "rank-based p = (1 + #surrogates as extreme) / (1 + N); with N=19 the floor is 0.05, so surrogate tests can only veto, never create a 5-sigma candidate.",
  "classification": ["artifact (cause shown)", "model-explained", "unexplained"]
 },
 "noise_song": "Built only after the tests are frozen; its measurements are descriptive, not detections.",
 "red_team": "Each candidate attacked for code bugs, leakage, multiple testing, p-hacking; REFEREE-REPORT lists survivors.",
 "principle": "A simulation of known physics cannot show new physics. Residuals of a model-generated track are expected to be quantization and numerical error.",
 "privacy": "the numbers: 41, 18, 7, 9, 13. No date and no origin is recorded."
}
b = json.dumps(plan, indent=1, sort_keys=True).encode
p = D / "DEEP-DIG-PREREG-.json"
assert not p.exists
fd = os.open(p, os.O_WRONLY|os.O_CREAT|os.O_EXCL, 0o600); os.write(fd, b); os.close(fd)
h = hashlib.sha256(b).hexdigest
q = D / "DEEP-DIG-PREREG-.sha256"
fd = os.open(q, os.O_WRONLY|os.O_CREAT|os.O_EXCL, 0o600); os.write(fd, (h + "  DEEP-DIG-PREREG-.json\n").encode); os.close(fd)
print(h)
