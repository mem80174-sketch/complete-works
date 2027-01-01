# Science layer — pre-registration (frozen before the rig simulation is run)

the project, with the AI assistant review (project-tooling)

This is the **science layer** of the universal-song project. The **song layer** (all music, all modules as voices) stays as is and is not touched by this document. This file is frozen. Its SHA-256 hash is in `SCIENCE-LAYER-PREREG.sha256`. Any later change must be a new, dated addendum and cannot change the analysis below.

## Question

When the composed song is played into a small, dent-shaped, vibrated oil tray, does anything inside the dent differ from the outside ring *more than* it does for a control with the same spectrum but scrambled phases?

## Rig (tabletop, low power, no toxic materials)

- A tray 3D-printed or machined with the dent profile (inner dent radius 20 mm, outer ring to 60 mm, dent 3 mm deeper than ring), filled with ~20 cSt silicone oil, mounted on a speaker/shaker driven at an 80 Hz carrier just below the Faraday threshold so droplets walk.
- An incense-smoke column above the tray (outdoors or under a hood; no other combustion).
- Phone camera at 60 fps (droplets, smoke) and 240 fps (surface pattern), contact microphone on the tray, cheap hydrophone in the oil.

## Stimuli (mixed into the drive at a fixed low level, randomized order, operator blind to labels)

1. S = composed song, forward.
2. I = composed song, polarity-inverted.
3. C = phase-scrambled control: the same amplitude spectrum, random phases (new seed per run).
4. Z = silence (carrier only).

## Detectors

- Walking-droplet position histograms (camera tracking).
- Smoke streaming paths (camera tracking of the smoke column).
- Surface (Faraday) pattern (240 fps camera; contact mic and hydrophone as a cross-check).

## Primary hypothesis (one)

H1: D = (droplet occupancy density inside the dent) − (density in the outside ring), normalized by the overall density, differs between S and C.
Test: two-sided permutation test on per-run D, S vs C. Null: no difference.

## Secondary hypotheses (at most three)

- H2: forward-vs-inverse null. Per-run D for S vs I. Expected null by symmetry in the linear model; a difference means nonlinearity or a rig artifact.
- H3: smoke path divergence (mean lateral spread of smoke tracer paths over the dent), S vs C.
- H4: surface-mode coherence (magnitude-squared coherence between drive and contact mic in the 40–160 Hz band), S vs C.

## Error control (science layer only)

Four tests. Family-wise α = 0.05 with Holm–Bonferroni (smallest p vs 0.0125). Reported separately: whether any p passes a 5-sigma global threshold (2.87e-7 one-sided, Sidak over 4 tests → 7.2e-8). Only the primary test can support a "positive result" headline. Song-layer trials are **not** part of this family.

## Excluded from the science layer (song only)

Superfluid helium, SRF/superconductors, lead mist/lead water (toxic), moon focus, and all nuclear/decay-intensity items. They stay as song voices only.

## Simulation before any lab run

The whole rig is simulated with a reduced walker model (constant-speed walker steered by its own decaying wave field, Bessel J0 waves at λF = 4.75 mm, plus song-band forcing on dish modes), a smoke-tracer model (Rayleigh streaming + Brownian + buoyant rise), and a surface-mode model. The simulation reports: the null distribution of each metric, the power and minimum detectable effect (by injecting a small extra dent potential ε), and the number of runs needed for 80% power at the primary α. It is a model of known physics; it cannot show new physics.

## Stopping rule

Fixed number of runs per condition, chosen from the simulated power before data are taken. No optional stopping. Every run is kept and reported.

## Blinding

Stimulus files are given coded names; the key is held separately until analysis code is frozen.
