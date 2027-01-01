# Step-4 master ingest log — 

, America/Los_Angeles. NOT A FILING.

## Words

- logged typo-accurately into WORDS-MASTER.txt, including the thinking-face emoji, "how bout just angles", "one giant open lane/s", and "just angles catching the straight power."
- Backup:
- Inventions backup:

## Folds (not a new unique row)

- HOPENLANE1 (one giant open lane/s, plus some fast thin lanes) folded into #8 / #108 / #148 / #156, tied to HPATHDRV1.
- HANGLE1 (angles default, prism only when color/wavelength split is used; laser and prism-only-if-splitting placed after the steer / open-lane section) folded into #7 / #10 / #155.

## Sims (self-tests PASS)

Write-up: STEP4--OPENLANE-ANGLES.md /.json

(a) Many narrow lanes vs one wide-open lane, same total aperture. Wider can raise raw capacity; thinner isolated lanes can stay closer to low-dispersion / faster behavior. 'Slower means more energy loss to the next place' is not a general law of a linear guide (attenuation is primarily vs length, not transit time); dispersion or dwell leakage can still cut useful bits per joule. The trade is not automatic: a low-wall narrow array can beat a more-dispersive open lane (illustration useful 0.76 vs 0.70); a moderate-dispersion open lane can beat a wall-heavy narrow array (0.85 vs 0.6175). A hybrid (open plus some fast thin lanes) keeps both sides. Direction only.

(b) Angles-only vs prism steering when no color-split is used. Yes — in public optics, angles/reflectors/TIR generally cut insertion loss vs a steering-only transmissive prism. Uncoated n=1.5 two-face Fresnel T=0.9216 in this illustration; a mid metal or dielectric angle reflector is higher. If split is needed, a prism or grating is the right tool. Placing the laser after unused prism stages can cut insertion loss on the long run, but it does not cancel wide-lane dispersion, so 'already fast, therefore the slower lane will not matter as much' should not be overclaimed.

Neither comparison moves or closes leftover path cap 1.167. needs_measurement. No invented ev. No over-unity.

## Checker

- check_master_ingest: PASS — rows 156/156 mapped; the knobs 126 (HOPENLANE1, HANGLE1 added, folded, not a new unique row); word tags 445; unmapped 0
- ev mid-edge 1.609 / 1.609 (generic mid geometry, not the unique-worst leftover); each new knob alone leaves mid-edge unchanged
- soft-check: 4x adjust_keep (CARD2, CARD1, SYL-S1, SYL-S2)
- Claim md5s unchanged: v9 66a68b41822707b683d1d50b45e4b952; v10 1db53e092f737cdc07fc9c4b201daad5; v11 bf97ece11552815f8a1fc79c07d5f85e
- Perms 600/700
- Headlines unchanged: path cap 1.167 still OPEN; store-feed 1.198 / 1.258 still open; energy door 1.875 vs 2.8 still open
- Nothing filed, paid, or sent. No prior-art or drawings work.

