# REFEREE-REPORT (self-review)

Credit: the project, with the AI assistant review (project-tooling). This is written as a hostile referee would write it, so the weak points are known before anyone else finds them.

## Major
1. **Novelty.** Every standard-physics effect here (Faraday waves, streaming, Gor'kov trapping, nulling, FDT) is textbook. The contribution is a cheap, calibrated, pre-registered method with open twins, not new physics. The paper must say so up front.
2. **Noise models are partly ASSUMED.** Centroid precision, air jitter, repeatability (1-3%), leak drift (1e-3) and room noise (-59 dB) are typical values, not measurements. Twin MDEs can move by about 3x either way. The first bench task is to measure these and re-run the twins.
3. **Dark-port gain is modest.** 12 dB in the KFR ladder and 7.6 dB in the open twin, both limited by leak drift, against a -29.6 dB null. The adaptive double-null and ABBA results use an idealized linear leak, so real speakers with nonlinear, frequency-dependent drift will do worse.
4. **Equivalence (TOST) margins** for P-DARK come from the twin MDEs. The referee will ask whether those margins are physically meaningful. Answer: they are sensitivity statements, and only upper limits are claimed.
5. **Droplet channel.** The 1 mm droplet's thermal motion is invisible (0.5 nm), so the FDT test needs a ~6 um droplet near the levitation minimum and a microscope. That is a separate sub-rig.
6. **Look-elsewhere.** 4 senses x many bins x templates. The prereg fixes the global 5 sigma and the >= 2-sense rule; exploratory channels cannot be promoted after the fact.

## Minor
- The Lorentzian fit from a single 10 min run is ~10% off (fc 0.139 vs 0.155 Hz). Use longer runs or aliasing-corrected fits (Berg-Sorensen & Flyvbjerg 2004).
- The time-reversal focal contrast in the echo box comes from one random realization and is non-monotonic. Average many.
- The 41 kHz conclusion depends on the assumed transducer Q = 20. Measure the batch.
- The inverted-layer windows come from a linear Floquet model with simplified damping. Apffel et al. used different fluids and geometry, so treat the windows as indicative.
- The sound-bullet radiation in air is weak (about 2.4 Pa at 10 cm, focal gain x1.27). It is useful for timing, not force.
- The blind-salt family-mode bug was found after unsealing. It is disclosed and the first pass is kept.
- Per-voice residual lines were initially below threshold. They were shown to be undithered-quantization distortion (dither re-test); FULLMIX is clean.
- BOM prices were not checked live this session.

## What would convince this referee
Measured floors that match the twins within 2x; the KNOWN-FAINT reference recovered in every session; a clean null reported as upper limits; replication by a second rig; and open data.

## Independent replication (REPLICATION-B) vs the deep dig
Source: `replication-B/REPLICATION-B-REPORT.md` (blind, own code, did not read the deep-dig conclusions).
- **Agreement:** 0 candidates for anything new, and every flag has an ordinary cause: 16-bit rounding of repeating or drifting waveforms, rounding of fading tails, and one exact sign-flipped mirror file. This matches the deep dig (quantization distortion, confirmed by the dither re-test; FULLMIX clean). OF-4 reproduced exactly; OF-5 is linear ringing in both reports.
- **Sensitivity:** Replication-B's full-length line search recovers a steady sine at >= 0.064 sigma (about 5.6e-7 of full scale, ~-125 dBFS peak) in ~75-88% of cases. Block-level limits are 0.29-0.54 sigma (-106 to -112 dBFS). Its HHT and matrix-profile methods never recovered injections, so they give no limits. The deep dig's KFR ladder and per-array searches are of comparable depth. Replication-B is the more conservative statement, so quote its numbers as the public upper limits.
- **Disagreements / open items:** OF-1's "-596 dB" label could not be reproduced (0 of 288 formula combinations). OF-3's definition is not recoverable from public files; it is already voided in WHAT-CHANGED. OF-2's 4123 count is not comparable to replication-B's 13,818 Tier-A lines (different grid and threshold), but the cause class matches: a Gaussian threshold applied to exponential periodogram bins, plus deterministic rounding lines. Two sample-entropy cells failed confirmation (p = 0.18, 0.08) and are not candidates.
- **Referee verdict on the residual question:** closed. The residuals contain nothing beyond rounding at the ~-125 dBFS level. The scientific value now lies entirely in the pre-registered bench (P-DARK with lock-in, dummy rig and KFR calibration).

## Late additions reviewed
- The lock-in claim (sigma ~ T^-1/2) holds in the twin (slopes -0.53 and -0.49) under a stated 1/f knee of 0.05 Hz. The real knee must be measured; if it sits above 0.077 Hz, lengthen the period.
- The dummy-rig gain depends on the room. It fails if crosstalk kappa is not measured.
- MATERIAL-SWAP: dense beads need ~160 dB, which may be beyond the array. The eta sensitivity (~1.7e-2 per pair) is a model check, not an EP test.

## final pass: referee view
- All results are twins or public-data analyses; none is a discovery. Real-data legs pending: NANOGrav pairs, GW/GRB/flare stacks, BAO NGC/SGC.
- BAO fit is approximate (2.1 vs 3.1 sigma); SPARC comparison depends on nuisance priors; SLICHTER is a proxy; ranking inputs p_prior and R are judgement.
- Look-elsewhere: 11,013 trials (ex-ALP) so 5 sigma global needs local z 6.6.
- Fringe modules are labeled; analog modules are 'analog, not quantum'.

## late pass: referee view
- New modules are twins or public-data analyses; several are nulls (BIG-WAVE, golden ratio, pulsar after GC exclusion). BAO-REWIND did not recover its injection; the WAVE-DM-RIDE and EMERGENT-SPACE comparisons are model comparisons with named systematics, not discoveries.
- The QUANTUM-FISSION and CLOCK-ENTANGLE home tiers are far from the published sensitivity; the interpretation layer is explicitly labeled.
