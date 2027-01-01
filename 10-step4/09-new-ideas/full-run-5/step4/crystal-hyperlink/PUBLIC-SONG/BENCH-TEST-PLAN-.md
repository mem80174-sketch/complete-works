# Bench-test plan (safe, low-power)

the project, with the AI assistant review (project-tooling)

This is a standalone copy of the bench plan also printed in `PUBLIC-WRITEUP-ADD-EQUATION-.md`. It does not overwrite that file.

ODD-FINDER thresholds were frozen in `ODD-FINDER-BLIND-FREEZE-.json` before listing flags. `ODD-LIST.csv` has five flags. None is labeled 'unexplained by model'. A simulation of known physics cannot show new physics. The tests below are optional confirmations of known physics, with an expected null for new physics. All stay public, low-power, and safe.

- **OF-1** (forward+inverse null): play the forward and inverse tracks together on a linear mixer or digitally; the sum should sit at the noise/quantization floor. Control: a deliberately nonlinear clip.
- **OF-2** (residual lines): repeat the frozen residual search on a re-rendered or re-quantized copy. Control: inject a known sine (injection-recovery). Expected: no line above the frozen threshold except injections.
- **OF-3** (inside/outside): if a physical dent model is ever built, use a low-level speaker and microphones inside vs a ring outside. Expected: ordinary near/far differences, not a hidden-sector excess. The current result is a digital proxy only.
- **OF-4** (lead-water pitch): do **not** make lead water in a home or open lab for a listening test. Lead is toxic; this project is sim-only unless a licensed lab is later asked for and approved. If such a lab ever measures Minnaert pitch in a characterized solution, the predicted shift at 100 µg/L is about 8.66×10^−5 cents (inaudible). Expected: consistent with the dilute formula, or a null at audible resolution.
- **OF-5** (long vs short ring-down): compare a high-Q resonator (even a modest laboratory cavity or a long digital IIR) with a damped bar. Expected: longer ring-down at higher Q, never a reversal of radioactivity. Amplifier noise is bounded by Caves 1982.

the numbers: 41, 18, 7, 9, 13. No date and no origin is recorded.


## Inverted oil tray as a GRAVITY PROBE (added ; twin: `virtual-bench/vbh3_inverted_gsweep_.py`)
Frame: the inverted (levitated) layer's lowest unstable drive threshold Gamma_low depends on the effective gravity g_eff, so the tray is a gravity-opposed *sensor*, not only a curiosity. After the bug fix (viscosity applied, exact-exponential Floquet step) the g-sweep over g/g0 = 0.5 to 1.5 gives Gamma_low rising with g with a log-log slope of 0.50 to 0.56 (20 to 1000 cSt, 60 to 100 Hz), against Kapitza/Apffel-type theory ~0.5 (twin theory value within ~1-2 grid steps of the solver; grid step is 1 in Gamma). The first run's identical tables were a solver bookkeeping bug (viscosity and g did not enter); 49 of the 60 sweep rows now have distinct tables, and the repeats are the shared base case. Viscosity matters little to the threshold (100/500/1000 cSt differ by at most one grid step at 100 Hz); it mainly sets whether a stable window exists (20 cSt has none).
**Self-calibration by tilt:** tilting the tray by angle a gives g_eff = g cos a (1 deg = 1.5e-4, 10 deg = 1.5%, 30 deg = 13%); the threshold should follow Gamma ~ (cos a)^0.5. Use it as the scale: a bench-measured slope that departs from 0.5 beyond error is a *systematic* (layer thickness, surface tension from temperature, drive harmonic content) before anything else.
**Honest sensitivity:** delta g/g ~ 2 delta Gamma/Gamma: 1% threshold precision gives 2%, 0.1% gives 0.2%. Layer thickness enters as Gamma ~ h^-0.38 (h 3.5 to 7 mm in the twin): 1% error in h is ~0.8% in apparent g, so h must be stable to ~0.1% (5 um in 5 mm; oil thermal expansion 9.6e-4/K means 0.1 K). A gravity-linked anomaly at the level a home rig sees (>~1e-3 g) is excluded by equivalence-principle tests by many orders, so any such 'hit' is a leak or systematic first. Lunar tide (1e-7 g) is far below the floor.
