# DEEP-DIG: second pass on the 5 ODD-FINDER flags and 45 residual files

Credit: the project, with the AI assistant review (project-tooling). Plan frozen first in `DEEP-DIG-PREREG-.json` (sha256 next to it) and `FIXES-PREREG-ADD-.json`.

## Bottom line
No unexplained structure. All 5 flags are artifacts or by design; per-voice line hits are deterministic undithered-quantization distortion (verified by the dither re-test, DD-PART-D); the only strong cross-array correlation is the HIS18/HIS9 exact cancellation (fixed in v3); no line passes the pre-registered global 5-sigma; complexity, bicoherence, EMD and persistent-homology measures sit inside surrogate spread. Bench plan additions are therefore calibration tools (KNOWN-FAINT-REFERENCE), not anomaly follow-ups.

## The 5 flags
| Flag | Class | Root cause |
|---|---|---|
| OF-1 | artifact (by design) | Li = -L exactly (render_song line 'Li, Ri = -L, -R'); IEEE x+(-x)=0 exactly, so peak_sum is the 1e-30 epsilon (test_overlay_and_protocol: 'peak_sum = max/s/ + 1e-30'), giving 20*log10(1e-30/0.6306) = -596.0 dB. True valu |
| OF-2 | artifact (miscalibrated statistic) | unblind_residual_search: 'z = (ps - med)/med' on raw Hann periodogram bins, which are ~exponential (chi^2_2), not Gaussian. A bin exceeds z=7.15 with probability 2^-(8.15)=0.0035, so ~4600 exceedances (fewer as local max |
| OF-3 | model-explained; old proxy VOID (circular) | Difference of the mix and a 20 ms delayed 0.2x copy; with low correlation at 20 ms lag it is ~quadrature sum sqrt(a^2+b^2-2*rho*a*b). Built into the proxy (main.py line 'outside[dly:] = 0.2 * mid[:n-dly]'). |
| OF-4 | artifact (sign error in a reported field) | ch_song_finish_.py lead_water_shifts: 'Minnaert_pitch_shift_cents=1200*log2(1.0 + 0.5*mass_frac)' has the wrong sign; f ~ rho^-1/2 so pitch drops. Magnitude 8.66e-5 cents is right; f_pb in make_drip_tracks uses t |
| OF-5 | by design (truncated stand-in ring-down) | exp(-t/40) over 60 s ends at exp(-1.5)=0.22 amplitude, then the 0.5 s fade cuts it; the audible 'ring-down' is truncated by duration and fade (make_srf_and_decay). Q=pi*f*tau=6.6e4 is a stand-in, not lab SRF Q. |

Re-runs: bit-exact reproduction at 44.1 kHz; seeds 4461/4462 change only the stochastic voices; an 88.2 kHz re-render differs by about -19 dB, which traces to hard-gated tone edges (aliasing is rate-dependent synthesis, not new structure; see DD-PART-A2).

## The residual files (44 arrays, 58,212,044 frequency bins)
- Global threshold p = 2.87e-07 (5 sigma) gives a per-bin local threshold of 2.47e-15 (Sidak over all bins, 2 methods).
- FULLMIX (the residual of the actual song): **no line passes**.
- Per-voice residuals with very small p: NOTE-528, NOTE-F12, NOTE-F15, NOTE-HIS13, NOTE-bubbles, NOTE-canon_phi, NOTE-decay_K40, NOTE-decay_U235, NOTE-decay_U238, NOTE-harmonica, NOTE-percussion_eye, NOTE-singing_coil. All hits are per-voice residuals: undithered rounding of one isolated periodic voice. Quantization error of a deterministic periodic signal is itself deterministic and has strong distortion lines (Gray 1990). DD-PART-D re-test: a synthetic 144/233/528 Hz voice quantized without dither gives bin p ~ 0; with TPDF dither the smallest p is ~1e-7, below the 1e-13 per-bin threshold. Gated voices (canon_phi 62% exact zeros, decay_K40 28%) fail the uniform-amplitude KS test and show envelope lines at the gate rate by construction. FULLMIX (the residual that matters) shows no line above threshold. Classification: model-explained.
- Higuchi fractal dimension and sample entropy against phase-randomized and IAAFT surrogates: smallest rank p over 44 arrays = 0.0256 and 0.05. That is what chance gives across 44 tests.
- Cross-array: the only pair above 6 sigma is [['NOTE-HIS18', 'NOTE-HIS9', -1.0]] (the HIS18/HIS9 exact cancellation, fixed in v3). Full-mix bicoherence rank p = 0.95. EMD log-energy vs log-period slope -0.244 (white-noise reference -0.248). Persistent-homology rank p = 0.1.

## The quiet leftover at about -96 dBFS, now a calibration tool
The old truncating WAV quantizer added a signal-correlated component -0.5 LSB x sign(signal) that nobody had planted on purpose; ODD-FINDER and DEEP-DIG caught it.
- It correlates with sign(signal) at r = -0.866, sits at -96.3 dB re full scale (relative amplitude 1.53e-05), and the fitted amplitude is 1.0003 x native.
- Significance: Matched-template z for the native component on the 60 s render is ~(0.5 LSB x sqrt(2.6e6))/0.5 LSB ~ 1600 sigma: an overwhelming, unambiguous detection of a real but mundane effect.
- It is a real effect and a mundane one: a quantizer bug. It now serves as the **KNOWN-FAINT-REFERENCE** (`v3/KNOWN-FAINT-REFERENCE-TRUNCATED-V3-.wav`). Every analysis and bench run must recover it first.
- Recovery ladder in 6 dB steps (dB re native): digital pipeline -36.0, acoustic bright port 0.0, acoustic dark port -12.0. Dark over bright = 12.0 dB. Leak drift caps this well below the -29.6 dB null depth. Details are in `../virtual-bench/VIRTUAL-BENCH.md`.

## Bench additions
Nothing is left unexplained, so no anomaly follow-up is needed (the `BENCH-TEST-PLAN-ADD` criterion was not met). The additions are calibration: the KNOWN-FAINT-REFERENCE ladder and the dark-port calibration pattern (see `science-layer/SCIENCE-LAYER-PREREG-ADD4-DARKPORT.md`).

## Files
`DEEP-DIG-RESULTS.json`, `DD-PART-A/A2/B/C/D-*.json`, `BICOHERENCE-MAP-.png`, `RESIDUAL-COHERENCE-MATRIX-.png`, `SURROGATE-DISTRIBUTIONS-.png`.
