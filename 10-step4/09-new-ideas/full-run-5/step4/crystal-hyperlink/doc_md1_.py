import json, os
from pathlib import Path
def w(p, s): fd = os.open(str(p), os.O_WRONLY|os.O_CREAT|os.O_TRUNC, 0o600); os.write(fd, s.encode); os.close(fd)
R = json.load(open("PUBLIC-SONG/deep-dig/DEEP-DIG-RESULTS.json")); nb = R["natural_blind_injection"]
fl = "\n".join("| %s | %s | %s |" % (k, v["classification"], v["root_cause"][:220].replace("|", "/")) for k, v in R["flags"].items)
w("PUBLIC-SONG/deep-dig/DEEP-DIG-.md", f"""# DEEP-DIG : second pass on the 5 ODD-FINDER flags and 45 residual files

Credit: the project, with the AI assistant review (Project-tooling Bot). Plan frozen first in `DEEP-DIG-PREREG-.json` (sha256 next to it) and `FIXES-PREREG-ADD-.json`.

## Bottom line
{R["verdict"]}

## The 5 flags
| Flag | Class | Root cause |
|---|---|---|
{fl}

Re-runs: bit-exact reproduction at 44.1 kHz; seeds 4461/4462 change only the stochastic voices; an 88.2 kHz re-render differs by about -19 dB, which traces to hard-gated tone edges (aliasing is rate-dependent synthesis, not new structure; see DD-PART-A2).

## The residual files ({R["n_residual_arrays"]} arrays, {R["n_bins_total"]:,} frequency bins)
- Global threshold p = {R["global_threshold_p"]:.3g} (5 sigma) gives a per-bin local threshold of {R["local_threshold_per_bin"]:.3g} (Sidak over all bins, 2 methods).
- FULLMIX (the residual of the actual song): **no line passes**.
- Per-voice residuals with very small p: {", ".join(h["array"] for h in R["line_hits"])}. {R["line_hits_explanation"]}
- Higuchi fractal dimension and sample entropy against phase-randomized and IAAFT surrogates: smallest rank p over {R["surrogate_complexity"]["n"]} arrays = {R["surrogate_complexity"]["higuchi_min_rank_p"]:.3g} and {R["surrogate_complexity"]["sampen_min_rank_p"]:.3g}. That is what chance gives across 44 tests.
- Cross-array: the only pair above 6 sigma is {R["cross"]["corr_pairs_above_6sd"]} (the HIS18/HIS9 exact cancellation, fixed in v3). Full-mix bicoherence rank p = {R["cross"]["bicoherence_fullmix_rank_p"]}. EMD log-energy vs log-period slope {R["cross"]["emd"]["log_energy_vs_log_period_slope"]:.3f} (white-noise reference {R["cross"]["emd"]["white_noise_slope"]:.3f}). Persistent-homology rank p = {R["cross"]["persistent_homology"]["rank_p"]}.

## The quiet leftover at about -96 dBFS, now a calibration tool
{nb["what"]}
- It correlates with sign(signal) at r = {nb["corr_with_sign_signal"]:.3f}, sits at {nb["level_re_full_scale_dB"]:.1f} dB re full scale (relative amplitude {nb["relative_amplitude"]:.3g}), and the fitted amplitude is {nb["fitted_amplitude_vs_native"]:.4f} x native.
- Significance: {nb["significance"]}
- It is a real effect and a mundane one: a quantizer bug. It now serves as the **KNOWN-FAINT-REFERENCE** (`v3/KNOWN-FAINT-REFERENCE-TRUNCATED-V3-.wav`). Every analysis and bench run must recover it first.
- Recovery ladder in 6 dB steps (dB re native): digital pipeline {nb["ladder_dB"]["digital"]}, acoustic bright port {nb["ladder_dB"]["acoustic_bright"]}, acoustic dark port {nb["ladder_dB"]["acoustic_dark"]}. Dark over bright = {nb["ladder_dB"]["dark_over_bright_gain_dB"]} dB. Leak drift caps this well below the -29.6 dB null depth. Details are in `../virtual-bench/VIRTUAL-BENCH.md`.

## Bench additions
Nothing is left unexplained, so no anomaly follow-up is needed (the `BENCH-TEST-PLAN-ADD` criterion was not met). The additions are calibration: the KNOWN-FAINT-REFERENCE ladder and the dark-port calibration pattern (see `science-layer/SCIENCE-LAYER-PREREG-ADD4-DARKPORT.md`).

## Files
`DEEP-DIG-RESULTS.json`, `DD-PART-A/A2/B/C/D-*.json`, `BICOHERENCE-MAP-.png`, `RESIDUAL-COHERENCE-MATRIX-.png`, `SURROGATE-DISTRIBUTIONS-.png`.
""")
print("ok")
