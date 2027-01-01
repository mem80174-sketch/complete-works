# Switchable harvester, written before running
Feature: harvester switched between linear and bistable by the filed band rule.
Baseline: a fixed linear harvester, a fixed bistable harvester, and a tunable linear harvester whose resonance follows the dominant frequency.
Model: nondimensional Duffing oscillator, damping 0.05 mechanical and 0.05 electrical, 12 equal tones across each band, forcing 0.6, as in the filing.
Pass: switched harvester averages at least 10 percent more than the best baseline across the three bands.