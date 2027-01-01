# SCIENCE-LAYER PREREG ADDENDUM 7: veto channels, muon tag, vortex A/B, hydraulic gain, Tier 4 names 

Frozen before any bench data exist. Hypotheses unchanged: primary P-DARK; secondaries KICK-VS-HISS, ORIENTATION, SONG-LOCKED STREAMING (still 3). Everything below is a control or exploratory arm, not a new secondary.

1. **VETO-CHANNELS.** Every run logs five auxiliary channels (seismometer or geophone, magnetometer, barometer, light meter, mains pickup) with the rig clock. Veto half-window fixed in advance at 1.0 s (twin: 77% of glitch triggers removed, 95% true-event survival); a second window of 2.0 s is a robustness check only. Before use, each veto channel is tested for signal safety by injecting the true-signal template with the aux channels recording; a channel that vetoes injected signal is dropped and the fact is reported. Each channel/window choice counts in the trials factor. Precedents: LIGO PEM channels (Abbott et al. 2016) and hveto (Smith et al. 2011).
2. **REVEAL pair rule** (prompt + delayed pair, gap and tolerance frozen per condition before data) applies to the surviving triggers.
3. **MUON TAG (WATER-CHERENKOV x CosmicWatch).** Rig events coincident (+-100 ns tag window) with a muon tag are classed cosmic and reported separately; accidental tag rate is reported.
4. **TWISTED-LIGHT** is an exploratory A/B/C (plain, +l, -l, randomized). Candidate only if B-C (sign-odd) survives plate swap and flip.
5. **HYDRAULIC-MAGNIFIER**: gain, corner frequency and thermal-expansion floor are calibrated with a known piston step before use; the input-referred noise is reported at the lock-in frequency.
6. **SENSOR-BAND**: IR bins above 1000 nm use InGaAs or thermopile; a Si zero there is not a null. UV only at eye-safe level.
7. **Tier 4 (partner licensed lab)** tests are named only: decay-constancy under the song lock-in, neutron transmission through a sealed oil tray, neutron interferometry with tilt-and-subtract and a test-mass swap. They are proposals for a licensed facility. No source, flux, dose, shielding or handling numbers are in public files; no acquisition guidance.
8. **Gravity-probe framing** of the inverted tray (BENCH-TEST-PLAN): slope vs cos(tilt) must match 0.5 within the stated error before any anomaly claim.
