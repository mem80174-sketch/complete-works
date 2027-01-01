# Science layer, pre-registration addendum 2: still-point null and ghost transparency control (frozen before the rig simulation runs)

the project, with the AI assistant review (project-tooling)

This adds to `SCIENCE-LAYER-PREREG.md` (sha256 91983ab4…f289) and to addendum 1 (sha256 0587d992…6d27). It changes neither file. No rig-simulation result had been computed when it was written. Its hash is in `SCIENCE-LAYER-PREREG-ADD2-STILLPOINT-GHOST.sha256`.

## Added secondary measurable

- H6 (secondary): **still-point null depth and quiet-zone size.** Two speakers on opposite sides of the dent play the same 72 Hz tone in antiphase. The control is the same pair in phase (not antiphase). A phone microphone is swept across the focal point. Metrics: null depth (dB below the single-speaker level at the focus) and the width of the ≥10 dB quiet zone. Known physics predicts a deep null on the mid-plane for antiphase and no null for the in-phase control. This is a second positive control.

## The limit of at most three secondaries is kept

- The secondaries are now **H2 (forward-vs-inverse null), H5 (TRM refocus, positive control) and H6 (still-point null, positive control).**
- **H3 (smoke path divergence) is moved to exploratory.** Reason: the scale estimate made before running shows that Rayleigh streaming above the tray is micrometres per second, while room drafts are mm/s to cm/s. H3 would be badly underpowered unless the smoke is enclosed. It is still recorded and reported.
- H4 stays exploratory (addendum 1).
- The family is H1, H2, H5, H6: four tests, Holm–Bonferroni at α = 0.05, with the same 5-sigma reporting rule.

## Transparency baseline control (not a hypothesis)

The old pass-through "ghost" channel (the mix delayed 20 ms at 0.2×) is kept as a **zero-interaction reference**. Any measured inside/outside difference is reported relative to this baseline and to the physical propagation model (image source, ISO 9613-1 air absorption, independent ambient noise). The ghost channel is not evidence of anything. It is the reference for "nothing interacted".
