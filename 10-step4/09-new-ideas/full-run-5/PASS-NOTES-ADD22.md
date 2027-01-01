# Pass, addendum 22 

##: highs, lows and middles of the waves
File: PHASE-.json

Every wave and frequency branch is sampled at four phases:
- rising zero crossing (the middle, going up)
- crest (the high)
- falling zero crossing (the middle, going down)
- trough (the low)

A lock-in is also formed: X = (crest − trough)/2, Y = (rising − falling)/2, R = hypot(X, Y). Phase 0° is crest-aligned.

### Known-physics phases (filled first, then subtracted)
- **Tides and 1/r² flux:** strongest at the crest (high tide; perihelion).
- **Anti-frequency / anti-light:** cancellation is strongest when the anti-drive sits at the trough of the line (opposite phase). A boost sits at the crest (in phase).
- **Moonlight:** strongest at full moon (crest of illumination). Darkest at new moon (trough). Quarters are mid-illumination; spring tides crest at both new and full, so the tide potential is not the same sine as the moonlight.
- **Muon seasonal:** crests in local summer.
- **Solar cycle:** neutron-monitor trough at solar maximum.
- **Forbush:** a trough, not a sine; four-phase sampling is only an approximation.
- **Sidereal / handedness frame:** lock-in at the sidereal day.

### After subtraction
115 trials, z threshold 5.85, 0 survivors. No leftover phase is significantly stronger than the others.

### Strongest leftover phase of each top resonance peak
(These are residual shapes, not detections. Lock-in R is order 1, as expected for noise.)

| Peak | z | In-tune settings | Strongest leftover phase |
|---|---|---|---|
| 1 | 4.15 | 5.82 Hz → 5.89; anti-frequency 11.19; Schumann 7.83 (3:4 and 10:7) | 5.89 crest; anti falling zero; Schumann rising zero |
| 2 | 3.85 | Schumann 7.83 : anti 11.19 = 7:10 | Schumann falling zero; anti crest |
| 3 | 3.23 | spin 9.3 : anti 14.83 = 5:8 | spin trough; anti falling zero |
| 4 | 3.15 | Schumann 7.13 : spin 14.29 = 1:2 | Schumann falling zero; spin crest |
| 5 | 3.04 | Schumann 1.119 : sidereal −0.7 = 8:5 | Schumann rising zero; sidereal trough |
