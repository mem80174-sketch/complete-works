# Science layer, pre-registration addendum 3: the combined oil and smoke detector becomes the primary rig (frozen before any rig-simulation result)

the project, with the AI assistant review (project-tooling)

This adds to `SCIENCE-LAYER-PREREG.md` (sha256 91983ab4…f289), ADD1 (0587d992…6d27) and ADD2 (ee213b2a…5212). Those files are frozen and are not edited, so "written into the prereg" means this hashed addendum. Where this addendum and the earlier files differ, **this addendum governs**. No rig-simulation result existed when it was written. Hash: `SCIENCE-LAYER-PREREG-ADD3-OIL-SMOKE-DETECTOR.sha256`. The build is described in `../DETECTOR-BUILD.md`.

## Primary rig

A silicone-oil tray (20 cSt, depth 4 mm, dent profile) on a tactile shaker, with three channels:
- **Oil channel:** a class-2 laser optical lever off the oil surface onto a screen 2 m away, filmed by phone; plus the Faraday threshold and pattern.
- **Smoke channel:** incense smoke above the tray inside a clear draft box, filmed at 240 fps and analysed with PIV (PIVlab or OpenPIV).
- **Acoustic channel:** a contact mic, and a phone or USB mic swept across the still point.

## Stimuli (randomized order, coded names, operator blind)

Song; a **timing-scrambled control** (the same notes and spectrum with onsets and phases shuffled); the **still-point antiphase pair** (with its in-phase control); and silence.

## Primary hypothesis (one)

**P:** the measured maps match the simulation's predictions within the stated error. The pre-specified quantities and tolerances (prediction ± total error from `SCIENCE-LAYER-SIM-PREDICTIONS-.json`, computed before any measurement):
1. Optical-lever surface-slope amplitude at three drive levels.
2. Faraday threshold acceleration and Faraday wavelength.
3. PIV steady-streaming speed near the tray rim at two drive levels.
4. Still-point null depth and ≥10 dB quiet-zone width (antiphase), with no null in the in-phase control.

Test: two one-sided tests (TOST equivalence) on each quantity at α = 0.05. P passes if all quantities fall within tolerance.

**Candidate rule:** a deviation beyond the model counts as a candidate **only if it appears in both the oil and the smoke channels**, at global 5 sigma after correction over all quantities and stimuli.

## Secondary hypotheses (at most three; currently two)

- **S1:** song vs timing-scrambled control. Difference maps in both the oil and smoke channels. Expected null within error.
- **S2 (DROPLET-DETECTOR):** walking-droplet position histograms, inside-dent minus outside-ring density, song vs scrambled control.

## What moved

- The earlier droplet-only primary H1 becomes S2.
- H6 (still-point null) is folded into P, item 4.
- H2 (forward/inverse), H3 (smoke divergence), H4 (surface coherence) and H5 (TRM refocus) become **exploratory**. They are reported but are not in the confirmatory family.
- **Millikan-in-the-node** (NODE-TRAP) is an **optional extension**, not in the family. It needs a 40 kHz levitator and a DC field (kept low-voltage and current-limited).
- **Transparency baseline:** the ghost channel stays as the zero-interaction reference (ADD2).

## Error control

The family is P, S1 and S2, with Holm–Bonferroni at α = 0.05. The 5-sigma reporting rule is unchanged. The song layer is outside the family.

## Excluded (song only)

Superfluid the owner, SRF/superconductors, Pb mist/lead water, moon focus, nuclear/decay-intensity items.
