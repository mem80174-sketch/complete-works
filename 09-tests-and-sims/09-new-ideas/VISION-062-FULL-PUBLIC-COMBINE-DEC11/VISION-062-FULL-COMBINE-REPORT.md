# Vision (062 / #385) - full public combine and chaos-search sweep (Dec 11, 2026)


Numbers inside configuration names (for example 57 facets, 3 + 3, 0.1 mm layers) and the test distances 1 m and 5 m are labels for [ASSUMED] inputs.

Builds on VISION-062-HARD-RUN-DEC11. The prior winners were rebuilt inside this run before anything new was added: diamond geometry reproduces True, inner eyes reproduce True, 100,000-frame stress test reproduces True (same seeds).

## Headline before vs after

| Item | Before (prior hard run) | After (this run) |
|---|---|---|
| Shell layout | single brilliant 57 + 1 cone tip | R* radial ring, chaos logistic r=3.99 |
| Cone directions reachable with +/-10 [ASSUMED] deg tilt (share of sphere) | 0.0137 [MODELED] | 0.08135 [MODELED] |
| Cone tips | 1 [MODELED] | 7 [MODELED] |
| Depth error at 1 m (m) | 0.00084787 [MODELED] | 0.000537404 [MODELED] |
| Depth error at 5 m (m) | 0.0211968 [MODELED] | 0.0134351 [MODELED] |
| Average eyes seeing each direction | 9.83115 [MODELED] | 11.2113 [MODELED] |
| Shell power, average (mW) | 3480.0 [MODELED] always on | 253.802 [MODELED] net, with 3+3 Power Brain, tiered wake-up, reverse-prism sentinels and reuse loops (13.7115 [MODELED]x lower) |
| Inner eyes | 3 [MODELED winner] | N6 octahedral spaced (3 normal + 3 flipped) |
| False memory at the prior's 3.66896 [MODELED]x token savings | 0.375438 [MODELED] | 0.249933 [MODELED] (6 inner eyes + lanes + log fix) |
| Slow-creep miss at the same savings | 0.0363636 [MODELED] | 0.02378 [MODELED] |
| Missed events at the same savings | 0.00771605 [MODELED] | 0.00503841 [MODELED] |
| Same threshold (2.0 sigma): false memory / slow-creep miss / missed / savings | 0.375438 [MODELED] / 0.0363636 [MODELED] / 0.00771605 [MODELED] / 3.66896 [MODELED]x | 0.228234 [MODELED] / 0.0218978 [MODELED] / 0.0046332 [MODELED] / 3.26636 [MODELED]x |
| Shared scene log recalled tile-frames | 0 [MODELED] | 2076 [MODELED] (precision 0.987958 [MODELED], returning-background tile hit rate 0.325694 [MODELED]) |

## 1. Diamond stacking, orientation, capping, golden ratio / Fibonacci and chaos placement

Shell radius 0.05 [ASSUMED] m, cone tip telephoto half-angle 2.5 [ASSUMED] deg plus 10.0 [ASSUMED] deg tilt, 60.0 [PUBLISHED] mW per face (mid of IMX636 50-70 mW [PUBLISHED]), sleeping face 0.5 [ASSUMED] mW, wake duty 0.05 [ASSUMED] quiet / 0.4 [ASSUMED] busy over a 0.25 [ASSUMED] zone. Sentinels are the smallest greedy set of wide faces that still sees every test direction; they stay on, the rest sleep until woken. Spaced doubles sit 0.05 [ASSUMED] m apart. phi = 1.618033988749895 [DERIVED], golden angle 2.399963229728653 [DERIVED] rad.

| Layout | Faces | Cone tips | Sphere seen | 2+ views | Mean views | Depth 1 m (m) | Depth 5 m (m) | Cone share with tilt | Raw always-on (mW) | Sentinels | Managed quiet (mW) | Managed busy (mW) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D1 up-down double, both cones out (uncapped ends) / centred | 66 [MODELED] | 2 [MODELED] | 1.0 [MODELED] | 1.0 [MODELED] | 7.13885 [MODELED] | 0.000882802 [MODELED] | 0.0220701 [MODELED] | 0.02535 [MODELED] | 3960.0 [MODELED] | 14 [MODELED] | 905.0 [MODELED] | 1178.0 [MODELED] |
| D1 up-down double, both cones out (uncapped ends) / spaced | 66 [MODELED] | 2 [MODELED] | 1.0 [MODELED] | 1.0 [MODELED] | 7.13885 [MODELED] | 0.000708197 [MODELED] | 0.0177049 [MODELED] | 0.02535 [MODELED] | 3960.0 [MODELED] | 14 [MODELED] | 905.0 [MODELED] | 1178.0 [MODELED] |
| D2 up-down double, tables out, cones in to inner eyes (capped ends) / centred | 82 [MODELED] | 0 [MODELED] | 1.0 [MODELED] | 0.99225 [MODELED] | 4.54435 [MODELED] | 0.00121356 [MODELED] | 0.0303389 [MODELED] | 0.0 [MODELED] | 4920.0 [MODELED] | 26 [MODELED] | 1630.0 [MODELED] | 1924.0 [MODELED] |
| D2 up-down double, tables out, cones in to inner eyes (capped ends) / spaced | 82 [MODELED] | 0 [MODELED] | 1.0 [MODELED] | 0.99225 [MODELED] | 4.54435 [MODELED] | 0.000881234 [MODELED] | 0.0220309 [MODELED] | 0.0 [MODELED] | 4920.0 [MODELED] | 26 [MODELED] | 1630.0 [MODELED] | 1924.0 [MODELED] |
| D3 up-down double hybrid, top cone out, bottom capped / centred | 74 [MODELED] | 1 [MODELED] | 1.0 [MODELED] | 0.9958 [MODELED] | 5.81395 [MODELED] | 0.000980137 [MODELED] | 0.0245034 [MODELED] | 0.01165 [MODELED] | 4440.0 [MODELED] | 22 [MODELED] | 1385.0 [MODELED] | 1658.0 [MODELED] |
| D3 up-down double hybrid, top cone out, bottom capped / spaced | 74 [MODELED] | 1 [MODELED] | 1.0 [MODELED] | 0.9958 [MODELED] | 5.81395 [MODELED] | 0.000756365 [MODELED] | 0.0189091 [MODELED] | 0.01165 [MODELED] | 4440.0 [MODELED] | 22 [MODELED] | 1385.0 [MODELED] | 1658.0 [MODELED] |
| R1 radial alternating cone-in / cone-out, 13 units (Fibonacci), uniform | 117 [MODELED] | 7 [MODELED] | 1.0 [MODELED] | 0.9882 [MODELED] | 4.1721 [MODELED] | 0.000559163 [MODELED] | 0.0139791 [MODELED] | 0.08355 [MODELED] | 7020.0 [MODELED] | 44 [MODELED] | 2731.25 [MODELED] | 3114.5 [MODELED] |
| R2 radial alternating, 12 units (non-Fibonacci control), uniform | 108 [MODELED] | 6 [MODELED] | 1.0 [MODELED] | 0.99705 [MODELED] | 4.56155 [MODELED] | 0.00056749 [MODELED] | 0.0141873 [MODELED] | 0.0712 [MODELED] | 6480.0 [MODELED] | 35 [MODELED] | 2191.25 [MODELED] | 2574.5 [MODELED] |
| S1 single capped + tip (prior G3b/G3c winner) | 58 [MODELED] | 1 [MODELED] | 1.0 [MODELED] | 1.0 [MODELED] | 9.83115 [MODELED] | 0.00084787 [MODELED] | 0.0211968 [MODELED] | 0.0137 [MODELED] | 3480.0 [MODELED] | 9 [MODELED] | 601.25 [MODELED] | 858.5 [MODELED] |
| S2 single uncapped (sharp crown apex + culet tip) | 58 [MODELED] | 2 [MODELED] | 1.0 [MODELED] | 1.0 [MODELED] | 10.1121 [MODELED] | 0.000803975 [MODELED] | 0.0200994 [MODELED] | 0.02535 [MODELED] | 3480.0 [MODELED] | 9 [MODELED] | 601.25 [MODELED] | 858.5 [MODELED] |
| S3 single capped, no tip | 57 [MODELED] | 0 [MODELED] | 1.0 [MODELED] | 1.0 [MODELED] | 9.83085 [MODELED] | 0.00084787 [MODELED] | 0.0211968 [MODELED] | 0.0 [MODELED] | 3420.0 [MODELED] | 9 [MODELED] | 600.0 [MODELED] | 852.0 [MODELED] |
| R* ring best, chaos logistic r=3.99 | 72 [MODELED] | 7 [MODELED] | 1.0 [MODELED] | 1.0 [MODELED] | 11.2113 [MODELED] | 0.000537404 [MODELED] | 0.0134351 [MODELED] | 0.08135 [MODELED] | 4320.0 [MODELED] | 9 [MODELED] | 618.75 [MODELED] | 949.5 [MODELED] |
| R* ring best, chaos Chebyshev T2 | 72 [MODELED] | 6 [MODELED] | 1.0 [MODELED] | 1.0 [MODELED] | 10.5505 [MODELED] | 0.000526628 [MODELED] | 0.0131657 [MODELED] | 0.0727 [MODELED] | 4320.0 [MODELED] | 11 [MODELED] | 736.25 [MODELED] | 1056.5 [MODELED] |
| R* ring best, chaos tent mu=1.999 | 72 [MODELED] | 6 [MODELED] | 1.0 [MODELED] | 1.0 [MODELED] | 10.3314 [MODELED] | 0.000564 [MODELED] | 0.0141 [MODELED] | 0.0716 [MODELED] | 4320.0 [MODELED] | 9 [MODELED] | 618.75 [MODELED] | 949.5 [MODELED] |
| R* ring best, grid | 72 [MODELED] | 8 [MODELED] | 1.0 [MODELED] | 1.0 [MODELED] | 9.6176 [MODELED] | 0.000492747 [MODELED] | 0.0123187 [MODELED] | 0.0968 [MODELED] | 4320.0 [MODELED] | 10 [MODELED] | 677.5 [MODELED] | 1003.0 [MODELED] |
| R* ring best, chaos golden-ratio sequence | 72 [MODELED] | 6 [MODELED] | 1.0 [MODELED] | 1.0 [MODELED] | 9.9296 [MODELED] | 0.00052978 [MODELED] | 0.0132445 [MODELED] | 0.07105 [MODELED] | 4320.0 [MODELED] | 11 [MODELED] | 736.25 [MODELED] | 1056.5 [MODELED] |

Power-aware ranking (fitness weights in the JSON [ASSUMED]):

- R* radial ring, chaos logistic r=3.99: 0.837389 [MODELED]
- R* radial ring, chaos Chebyshev T2: 0.827421 [MODELED]
- R* radial ring, chaos tent mu=1.999: 0.825951 [MODELED]
- R* radial ring, grid: 0.824474 [MODELED]
- R* radial ring, chaos golden-ratio sequence: 0.818762 [MODELED]
- S2 single uncapped (sharp crown apex + culet tip): 0.807868 [MODELED]
- S1 single capped + tip (prior G3b/G3c winner): 0.802045 [MODELED]
- D1 up-down double, both cones out (uncapped ends) / spaced: 0.768654 [MODELED]

**Winner: R* radial ring, chaos logistic r=3.99** - a radial ring of 8 [MODELED] small diamonds around the inner eyes, mostly cone-out to the wall with cone-in unit(s) relaying to the inner eyes; golden-angle placement, golden 2-tier sizes, placement tuned by the logistic chaos map. Neither up-down double beat the single diamond on the power-aware score; the spaced double does give better depth at 5 m than the single.

Capped vs uncapped winner: uncapped. Among singles the sharp-apex version scores 0.807868 [MODELED] vs capped 0.802045 [MODELED]; the winning ring is a hybrid with 7 [MODELED] uncapped cone-out units and the rest capped cone-in.
Its settings: 8 [MODELED] diamonds placed on a golden-angle (Fibonacci) sphere, 8 [MODELED] ring faces each, cone-out ring tilt 33.7548 [MODELED] deg, cone-in ring tilt 36.8565 [MODELED] deg, cone-out share rule 0.73821 [MODELED] (7 [MODELED] cone-out units and 1 [MODELED] cone-in unit(s) feeding the inner eyes), size tiers 'golden 2-tier (phi^0.5, phi^-0.5)' [MODELED], overlap 1.60716 [MODELED], chaos tip jitter 3.17477 [MODELED] deg, rotation 4.87786 [MODELED] rad.

Single-direction cone limit: the old layout reaches 0.0137 [MODELED] of all directions with a cone tip; the winner reaches 0.08135 [MODELED] (5.93796 [DERIVED]x) with 7 [MODELED] tips pointing different ways.

Capped vs uncapped: single capped + tip 0.0137 [MODELED] cone share vs uncapped 0.02535 [MODELED]; doubles with both cones out (uncapped ends) beat tables-out (capped ends) on depth and cone reach, while capped ends give more wide faces. Spacing the two diamonds 0.05 [ASSUMED] m apart lowers depth error at 5 m from 0.0220701 [MODELED] to 0.0177049 [MODELED] m.

Chaos and golden-ratio samplers (same search budget each, 200 [ASSUMED] burn-in steps):

- chaos Chebyshev T2: 36 [MODELED] evaluations, best 0.829865 [MODELED], median 0.782011 [MODELED]
- chaos golden-ratio sequence: 36 [MODELED] evaluations, best 0.822753 [MODELED], median 0.765386 [MODELED]
- chaos logistic r=3.99: 36 [MODELED] evaluations, best 0.836851 [MODELED], median 0.749663 [MODELED]
- chaos tent mu=1.999: 36 [MODELED] evaluations, best 0.826012 [MODELED], median 0.764714 [MODELED]
- grid: 270 [MODELED] evaluations, best 0.825083 [MODELED], median 0.700193 [MODELED]

Grid best by unit count (Fibonacci 8, 13, 21): M 13 0.778218 [MODELED], M 21 0.793887 [MODELED], M 8 0.825083 [MODELED]. Fibonacci control vs non-Fibonacci 12 units (fixed alternating layout): 13 units 0.0139791 [MODELED] m vs 12 units 0.0141873 [MODELED] m depth error at 5 m. The golden-angle (Fibonacci) spiral is what spreads the units evenly and the golden 2-tier sizing was picked by the search; this run cannot show that a Fibonacci count by itself helps, since only one non-Fibonacci control (12 units) was tested.

## 2. Inner eyes, black-and-white eyes, penetrating channel, prisms and screens

| Inner layout | Eyes | Triads | Screen seen | 2+ views | After worst eye fails | After a whole triad fails | Layer depth error (m) | Latency virtual (ms) | Latency physical screens (ms) | Always-on power (mW) |
|---|---|---|---|---|---|---|---|---|---|---|
| N1 centred | 1 [MODELED] | 1 [MODELED] | 0.97905 [MODELED] | 0.0 [MODELED] | 0.0 [MODELED] | 0.0 [MODELED] | n/a | 0.0 [MODELED] | 8.33333 [MODELED] | 500.0 [MODELED] |
| N3 centred (prior winner) | 3 [MODELED] | 1 [MODELED] | 0.99935 [MODELED] | 0.9911 [MODELED] | 0.99635 [MODELED] | 0.0 [MODELED] | 8.11941e-06 [MODELED] | 0.6 [MODELED] | 8.93333 [MODELED] | 1500.0 [MODELED] |
| N3 spaced | 3 [MODELED] | 1 [MODELED] | 0.99935 [MODELED] | 0.9948 [MODELED] | 0.99745 [MODELED] | 0.0 [MODELED] | 4.8722e-06 [MODELED] | 0.6 [MODELED] | 8.93333 [MODELED] | 1500.0 [MODELED] |
| N6 octahedral centred (3 normal + 3 flipped) | 6 [MODELED] | 2 [MODELED] | 0.99865 [MODELED] | 0.99865 [MODELED] | 0.99865 [MODELED] | 0.99825 [MODELED] | 7.02869e-06 [MODELED] | 1.5 [MODELED] | 9.83333 [MODELED] | 3000.0 [MODELED] |
| N6 octahedral spaced (3 normal + 3 flipped) | 6 [MODELED] | 2 [MODELED] | 0.99865 [MODELED] | 0.99865 [MODELED] | 0.99865 [MODELED] | 0.9983 [MODELED] | 4.21714e-06 [MODELED] | 1.5 [MODELED] | 9.83333 [MODELED] | 3000.0 [MODELED] |
| N6 stacked triads (no rotation) | 6 [MODELED] | 2 [MODELED] | 0.99875 [MODELED] | 0.99875 [MODELED] | 0.99875 [MODELED] | 0.9978 [MODELED] | 6.36993e-06 [MODELED] | 1.5 [MODELED] | 9.83333 [MODELED] | 3000.0 [MODELED] |

Ranking (weights in the script [ASSUMED]): N6 octahedral spaced (3 normal + 3 flipped) 0.898935 [MODELED]; N6 octahedral centred (3 normal + 3 flipped) 0.898928 [MODELED]; N6 stacked triads (no rotation) 0.89892 [MODELED]; N3 spaced 0.723548 [MODELED]; N3 centred (prior winner) 0.722773 [MODELED]; N1 centred 0.403096 [MODELED].

**Winner: N6 octahedral spaced (3 normal + 3 flipped).** Flipped sight is an index remap, 0.0 [DERIVED] ms. The 6-eye layout is the only one that keeps seeing if a whole triad drops out, and it gives the Vision Brain two triads on separate hardware (see section 3).

Black-and-white eyes on the winning shell (no colour filter: 3.0 [ASSUMED]x light per face, 1.73205 [DERIVED]x shot-noise SNR, edges 1.25 [ASSUMED]x sharper):

| Placement | Mono faces | Colour still seen | Mono seen | Luma SNR gain median (x) | Luma SNR gain worst direction (x) |
|---|---|---|---|---|---|
| cone tips mono | 7 [MODELED] | 1.0 [MODELED] | 0.00265 [MODELED] | 1.0 [MODELED] | 1.0 [MODELED] |
| every 3rd wide face mono | 21 [MODELED] | 1.0 [MODELED] | 0.99935 [MODELED] | 1.29099 [MODELED] | 1.0 [MODELED] |
| none (all colour) | 0 [MODELED] | 1.0 [MODELED] | 0.0 [MODELED] | 1.0 [MODELED] | 1.0 [MODELED] |
| sentinel tier mono (night watch) | 9 [MODELED] | 1.0 [MODELED] | 1.0 [MODELED] | 1.16775 [MODELED] | 1.06458 [MODELED] |
| sentinels + cone tips mono | 16 [MODELED] | 1.0 [MODELED] | 1.0 [MODELED] | 1.16775 [MODELED] | 1.06458 [MODELED] |

- Inner N3: 1 of 3 mono: luma SNR gain 1.29099 [DERIVED]x, colour eyes left 2 [DERIVED]
- Inner N6: 1 mono per triad (2 of 6): luma SNR gain 1.29099 [DERIVED]x, colour eyes left 4 [DERIVED]
- Inner N6: whole flipped triad mono (3 of 6): luma SNR gain 1.41421 [DERIVED]x, colour eyes left 3 [DERIVED]

Penetrating channel (optional add-on, never passive):

- mmWave 62 GHz: band 60 to 64 [PUBLISHED] GHz and 4.0 [PUBLISHED] GHz sweep (TI IWR6843), range resolution 0.0374741 [DERIVED] m, wavelength 0.00483536 [DERIVED] m, side resolution at 1 [ASSUMED] m through a 40 [ASSUMED] mm cone horn 0.147479 [DERIVED] m. Sees through clothing, plastic, drywall, smoke, dust and fog [ASSUMED general radar behaviour], not metal. This is the practical subsurface layer.
- X-ray: needs an active ionizing source, shielding and licensed operation; nothing is seen in ordinary room light. Dose reference: a chest X-ray is about 0.1 mSv [PUBLISHED, RadiologyInfo.org], about 10 days of natural background [PUBLISHED]. Medical or industrial bay only.
- MRI: needs a strong static magnet plus gradient and RF coils; it cannot sit inside a 0.05 [ASSUMED] m shell. Treated as an imported data feed co-registered with the outer depth map; no number modeled.

Prism routing on the winning shell (sentinel resolution limit 5.0 [ASSUMED] mrad per pixel; widest funnel that still meets it: 9 [MODELED] faces per sensor):

| Routing | Faces per sentinel sensor | Sentinel sensors | Sentinel light kept | Sentinel res (mrad/px) | Cone-tip light per colour vs Bayer (x) | Quiet (mW) | Busy (mW) |
|---|---|---|---|---|---|---|---|
| Bayer only, no funnel | 1 [MODELED] | 9 [MODELED] | 1.0 [MODELED] | 1.63625 [MODELED] | 1.0 [MODELED] | 618.75 [MODELED] | 949.5 [MODELED] |
| hybrid: reverse-prism sentinels + normal prism on cone tips | 9 [MODELED] | 1 [MODELED] | 0.6561 [MODELED] | 4.90874 [MODELED] | 2.7 [MODELED] | 149.25 [MODELED] | 553.5 [MODELED] |
| normal 3-way prism on every face | 1 [MODELED] | 9 [MODELED] | 1.0 [MODELED] | 1.63625 [MODELED] | 2.7 [MODELED] | 1784.25 [MODELED] | 2776.5 [MODELED] |
| reverse prism funnel on sentinel tier | 9 [MODELED] | 1 [MODELED] | 0.6561 [MODELED] | 4.90874 [MODELED] | 1.0 [MODELED] | 138.75 [MODELED] | 469.5 [MODELED] |

Dark-mode light: one 400.0 [ASSUMED] mW flood vs 123.457 [MODELED] mW steered by reverse prism into the woken zone (3.24 [MODELED]x less).

**Winner: hybrid** (reverse prism funnels the sentinel tier onto few sensors; normal 3-way prism only on the woken cone tips). Using the normal prism on every face triples sensors and power.

| Screen stack | Light reaching back layer | Front-layer crosstalk (px) | Slice margin (x) | Stack depth (mm) | Latency (ms) |
|---|---|---|---|---|---|
| mixed thin 0.1 x5 (more layers) | 0.886563 [MODELED] | 0.707107 [MODELED] | 628.124 [MODELED] | 20.5 [MODELED] | 8.33333 [MODELED] |
| mixed thin front 0.1 + 0.1, thick back 1.5 | 0.941575 [MODELED] | 0.707107 [MODELED] | 628.124 [MODELED] | 11.7 [MODELED] | 8.33333 [MODELED] |
| standard 0.5 mm x3 | 0.869183 [MODELED] | 3.53553 [MODELED] | 677.389 [MODELED] | 11.5 [MODELED] | 8.33333 [MODELED] |
| thick 1.5 mm x3 | 0.711627 [MODELED] | 10.6066 [MODELED] | 800.551 [MODELED] | 14.5 [MODELED] | 8.33333 [MODELED] |
| thin 0.1 mm x3 | 0.941575 [MODELED] | 0.707107 [MODELED] | 628.124 [MODELED] | 10.3 [MODELED] | 8.33333 [MODELED] |
| virtual screens (software inner eye) | 1.0 [MODELED] | 0.0 [MODELED] | n/a | 0.0 [MODELED] | 0.6 [MODELED] |

**Winner: thin front layers** (0.1 [ASSUMED] mm). Thickness does not change latency (set by refresh and capture); thin layers pass more light and leak less sideways. A thick back layer costs nothing optically because no light passes through it. Virtual screens (software inner eye) remain the fastest path.

## 3. Split path (057) + multi-lane (040) + fixed scene log, 100,000-frame adversarial test

Same scene and noise seeds as the prior run. New lanes: 057 slow branch: long-baseline CUSUM per tile; 040 multi-lane: 3-tile window CUSUM that follows slow movers across tile edges; 040 multi-lane: lowered threshold on tiles next to a real change last frame [ASSUMED designs]. CUSUM k 0.5 [ASSUMED], h 5.0 [ASSUMED]; lane cost 0.001 [ASSUMED] per tile. Scene-log fix: snapshot the last quiet frame; push it on every scene change (dedupe, keep 4); recall only when 30 percent of tiles match [ASSUMED]. Six inner eyes: triads share only 0.1 [ASSUMED] of noise instead of 0.3 [ASSUMED]. A recall counts as served only when the recalled meaning is within 0.5 sigma of the truth; a wrong recall stays a false memory.

| Config | False memory | Missed events | Slow-creep miss | Onset false memory | Token savings (x) | Recalled tile-frames | Recall precision | Returning-background tile hit rate |
|---|---|---|---|---|---|---|---|---|
| A1 + slow-creep lanes only tau 2.0 | 0.287007 [MODELED] | 0.0108025 [MODELED] | 0.0509091 [MODELED] | 0.152805 [MODELED] | 3.58081 [MODELED] | 0 [MODELED] | n/a | 0.0 [MODELED] |
| A2 + neighbour lane only tau 2.0 | 0.374579 [MODELED] | 0.00848765 [MODELED] | 0.04 [MODELED] | 0.185881 [MODELED] | 3.62974 [MODELED] | 0 [MODELED] | n/a | 0.0 [MODELED] |
| A3 + scene-log fix only tau 2.0 | 0.385573 [MODELED] | 0.0077101 [MODELED] | 0.0362319 [MODELED] | 0.187275 [MODELED] | 3.67662 [MODELED] | 1816 [MODELED] | 0.962004 [MODELED] | 0.345164 [MODELED] |
| F3 full lanes + log fix, 3 inner eyes tau 1.5 | 0.167503 [MODELED] | 0.00309119 [MODELED] | 0.014652 [MODELED] | 0.10265 [MODELED] | 2.08775 [MODELED] | 5195 [MODELED] | 0.983831 [MODELED] | 0.0882708 [MODELED] |
| F3 full lanes + log fix, 3 inner eyes tau 2.0 | 0.291082 [MODELED] | 0.00848111 [MODELED] | 0.0398551 [MODELED] | 0.154321 [MODELED] | 3.54945 [MODELED] | 1858 [MODELED] | 0.97578 [MODELED] | 0.329652 [MODELED] |
| F3 full lanes + log fix, 3 inner eyes tau 2.5 | 0.415184 [MODELED] | 0.0107941 [MODELED] | 0.0471014 [MODELED] | 0.199221 [MODELED] | 6.83315 [MODELED] | 1326 [MODELED] | 0.972851 [MODELED] | 0.449912 [MODELED] |
| F3 full lanes + log fix, 3 inner eyes tau 3.0 | 0.531962 [MODELED] | 0.0138462 [MODELED] | 0.0609319 [MODELED] | 0.248342 [MODELED] | 12.5938 [MODELED] | 749 [MODELED] | 0.971963 [MODELED] | 0.503556 [MODELED] |
| F6 full lanes + log fix, 6 inner eyes (3 normal + 3 flipped) tau 2.0 | 0.228234 [MODELED] | 0.0046332 [MODELED] | 0.0218978 [MODELED] | 0.122256 [MODELED] | 3.26636 [MODELED] | 2076 [MODELED] | 0.987958 [MODELED] | 0.325694 [MODELED] |
| F6 full lanes + log fix, 6 inner eyes (3 normal + 3 flipped) tau 2.5 | 0.351713 [MODELED] | 0.00693909 [MODELED] | 0.0326087 [MODELED] | 0.171422 [MODELED] | 6.32881 [MODELED] | 1512 [MODELED] | 0.984127 [MODELED] | 0.414359 [MODELED] |
| F6 full lanes + log fix, 6 inner eyes (3 normal + 3 flipped) tau 3.0 | 0.498218 [MODELED] | 0.0123267 [MODELED] | 0.0541516 [MODELED] | 0.220769 [MODELED] | 12.1353 [MODELED] | 937 [MODELED] | 0.979723 [MODELED] | 0.457217 [MODELED] |
| F6 full lanes + log fix, 6 inner eyes (3 normal + 3 flipped) tau 3.5 | 0.603526 [MODELED] | 0.0161663 [MODELED] | 0.0683453 [MODELED] | 0.252875 [MODELED] | 17.0803 [MODELED] | 593 [MODELED] | 0.986509 [MODELED] | 0.512871 [MODELED] |
| P prior 3+3 dual_pooled tau 1.5 | 0.192563 [MODELED] | 0.00231839 [MODELED] | 0.010989 [MODELED] | 0.114548 [MODELED] | 2.12371 [MODELED] | 0 [MODELED] | n/a | 0.0 [MODELED] |
| P prior 3+3 dual_pooled tau 2.0 | 0.375438 [MODELED] | 0.00771605 [MODELED] | 0.0363636 [MODELED] | 0.183003 [MODELED] | 3.66896 [MODELED] | 0 [MODELED] | n/a | 0.0 [MODELED] |

What worked: the 6-eye version (two triads on separate hardware) is the one that cuts slow-creep misses; the new lanes with 3 inner eyes cut false memory but, at matched savings, leave slow-creep misses slightly worse than the prior. The scene-log fix makes the shared log work (0 [MODELED] recalls before, 1816 [MODELED] after on its own), but on its own false memory moves from 0.375438 [MODELED] to 0.385573 [MODELED] because a few recalls bring back an old meaning.

Matched token savings (log interpolation across the threshold sweep; rows where a family does not reach the target are left out, the 6-eye family starts at 3.26636 [MODELED]x):

| Savings | Family | False memory | Missed events | Slow-creep miss | Onset false memory |
|---|---|---|---|---|---|
| savings 3.0x [ASSUMED target] | F3 | 0.25192 [MODELED] | 0.00677305 [MODELED] | 0.0318683 [MODELED] | 0.137946 [MODELED] |
| savings 3.0x [ASSUMED target] | P prior | 0.308108 [MODELED] | 0.00572878 [MODELED] | 0.0270214 [MODELED] | 0.1578 [MODELED] |
| savings 3.66896x [ASSUMED target] | F3 | 0.297356 [MODELED] | 0.00859805 [MODELED] | 0.0402215 [MODELED] | 0.156591 [MODELED] |
| savings 3.66896x [ASSUMED target] | F6 | 0.249933 [MODELED] | 0.00503841 [MODELED] | 0.02378 [MODELED] | 0.130896 [MODELED] |
| savings 3.66896x [ASSUMED target] | P prior | 0.375438 [MODELED] | 0.00771605 [MODELED] | 0.0363636 [MODELED] | 0.183003 [MODELED] |

## 4. 3+3 Power Brain and the public heat / energy reuse loop

Wake decisions: one observer misses 0.02 [ASSUMED] and false-wakes 0.1 [ASSUMED] of the time. Rules:

- 1 observer: false wake 0.1 [DERIVED], missed wake 0.02 [DERIVED]
- 3+3 wake if either triad votes wake (safety rule): false wake 0.055216 [DERIVED], missed wake 1.40186e-06 [DERIVED]
- 3+3 wake only if both triads agree (saver rule): false wake 0.000784 [DERIVED], missed wake 0.0023666 [DERIVED]
- one triad 2-of-3: false wake 0.028 [DERIVED], missed wake 0.001184 [DERIVED]

Rule used: 3+3 wake if either triad votes wake (safety rule) (safety first). Brain 9.0 [ASSUMED] mW, quiet tuner x0.5 [ASSUMED] on sentinels, mix 0.8 [ASSUMED] quiet / 0.2 [ASSUMED] busy.

Step 6 adds cost on purpose (prism colour on the cone tips, blink cleaners and the micro-lane pump buy image quality, not savings).

| Step (shell sensors plus support loads) | Average (mW) | vs 3,480 mW (x lower) |
|---|---|---|
| 0 prior baseline: 58 faces always on | 3480.0 [MODELED] | 1.0 [MODELED] |
| 1 winner geometry, all faces always on | 4320.0 [MODELED] | 0.805556 [MODELED] |
| 2 + tiered wake-up (sentinel cover set) | 684.9 [MODELED] | 5.08103 [MODELED] |
| 3 + shakers on woken faces and sentinels | 705.422 [MODELED] | 4.93322 [MODELED] |
| 4 + reverse-prism funnel on sentinels | 226.358 [MODELED] | 15.3739 [MODELED] |
| 5 + 3+3 Power Brain (safety wake rule) + quiet tuner | 206.468 [MODELED] | 16.855 [MODELED] |
| 6 + normal prism on cone tips, blink cleaners, 040 pump | 253.978 [MODELED] | 13.702 [MODELED] |
| 7 + 039-style TEG side loops into 041 store (dT 10 K, cooling on) + store losses | 253.802 [MODELED] | 13.7115 [MODELED] |

| Load | Quiet (mW) | Busy (mW) |
|---|---|---|
| cleaners | 4.8 [MODELED] | 4.8 [MODELED] |
| cooling_pump | 15.0 [MODELED] | 15.0 [MODELED] |
| power_brain | 9.0 [MODELED] | 9.0 [MODELED] |
| sentinel_sensors | 30.0 [MODELED] | 60.0 [MODELED] |
| shakers | 3.53098 [MODELED] | 9.34786 [MODELED] |
| sleeping_leak | 31.5 [MODELED] | 31.5 [MODELED] |
| tip_prism_extra | 11.0798 [MODELED] | 88.6381 [MODELED] |
| total | 154.77 [MODELED] | 617.158 [MODELED] |
| woken_faces | 49.859 [MODELED] | 398.872 [MODELED] |

Thermodynamics (honest bounds): all electric power ends as heat. At the final mix average 247.247 [MODELED] mW, a 5.0 [ASSUMED] K usable gradient gives a Carnot limit of 0.0164935 [DERIVED]; even catching all heat at Carnot returns only 4.07797 [DERIVED] mW. A real Bi2Te3 module (ZT 1.0 [ASSUMED]; commercial zone-melted ZT below 1.0 [PUBLISHED]) on 0.5 [ASSUMED] of the heat through a 0.5 [ASSUMED] harvester (LTC3108-class, starts from 20 mV [PUBLISHED]) returns 0.17612 [MODELED] mW.

| Gradient case | Usable dT (K) | Carnot | TEG efficiency | Carnot limit, all heat (mW) | Recovered (mW) |
|---|---|---|---|---|---|
| dT 10 K, cooling off [ASSUMED] | 10.0 [ASSUMED] | 0.0324517 [DERIVED] | 0.0056437 [DERIVED] | 8.0236 [DERIVED] | 0.348847 [MODELED] |
| dT 10 K, cooling on [ASSUMED] | 5.0 [ASSUMED] | 0.0164935 [DERIVED] | 0.0028493 [DERIVED] | 4.07797 [DERIVED] | 0.17612 [MODELED] |
| dT 20 K, cooling off [ASSUMED] | 20.0 [ASSUMED] | 0.0628634 [DERIVED] | 0.011074 [DERIVED] | 15.5428 [DERIVED] | 0.684505 [MODELED] |
| dT 20 K, cooling on [ASSUMED] | 10.0 [ASSUMED] | 0.0324517 [DERIVED] | 0.0056437 [DERIVED] | 8.0236 [DERIVED] | 0.348847 [MODELED] |
| dT 5 K, cooling off [ASSUMED] | 5.0 [ASSUMED] | 0.0164935 [DERIVED] | 0.0028493 [DERIVED] | 4.07797 [DERIVED] | 0.17612 [MODELED] |
| dT 5 K, cooling on [ASSUMED] | 2.5 [ASSUMED] | 0.00831532 [DERIVED] | 0.00143161 [DERIVED] | 2.05594 [DERIVED] | 0.0884907 [MODELED] |

041 hybrid store: the supply can be rated 271.972 [MODELED] mW instead of the busy peak 617.158 [MODELED] mW (cut 345.186 [MODELED] mW). A 10.0 [ASSUMED] s busy burst needs 3.45186 [MODELED] J, about 0.14982 [MODELED] g of supercapacitor at 6.4 Wh/kg [PUBLISHED, Maxwell BCAP3000 lower printed value]. Cycling that energy costs 6.73112 [MODELED] mW on average (round trip 0.9025 [ASSUMED]).

**Net shell average: 253.802 [MODELED] mW vs 3480.0 [MODELED] mW always on, 13.7115 [MODELED]x lower.** Almost all of the cut comes from tiered wake-up, the reverse-prism sentinel funnel and the Power Brain tuner; heat reuse adds well under 1 percent. With N6 octahedral spaced (3 normal + 3 flipped) as physical cameras (500 [ASSUMED] mW each, gated) the full system averages 890.883 [MODELED] mW.

Best power grid points: funnel 9 [MODELED], 3+3 wake if either triad votes wake (safety rule), dT 20.0 [ASSUMED] K, cooling off: 253.294 [MODELED] mW; funnel 9 [MODELED], 3+3 wake if either triad votes wake (safety rule), dT 10.0 [ASSUMED] K, cooling off: 253.63 [MODELED] mW; funnel 9 [MODELED], 3+3 wake if either triad votes wake (safety rule), dT 20.0 [ASSUMED] K, cooling on: 253.63 [MODELED] mW.

## 5. Leftovers to watch (exact gaps)

- Raw always-on power of the winning shell is 4320.0 [MODELED] mW vs 3480.0 [MODELED] mW (1.24138 [DERIVED]x); it only wins once the sentinel tier and wake-up are working. Plain tiered wake-up alone on the old single diamond is 601.25 [MODELED] mW quiet vs 618.75 [MODELED] mW for the winner before the funnel.
- Reverse-prism funnel of 9 [MODELED] faces per sensor keeps only 0.6561 [MODELED] of sentinel light and sits at 4.90874 [MODELED] mrad per pixel, 0.09126 [DERIVED] under the 5.0 [ASSUMED] limit.
- Six inner eyes see 0.99865 [MODELED] of the screens vs 0.99935 [MODELED] for three (0.0007 [DERIVED] less, from extra mounts in the way) and cost 3000.0 [MODELED] vs 1500.0 [MODELED] mW if always on.
- Heat reuse returns 0.17612 [MODELED] mW while the store round trip costs 6.73112 [MODELED] mW; the store earns its place by cutting the supply peak, not by saving energy. Micro-lane cooling and the TEG fight over the same gradient.
- Slow-creep misses left in P prior 3+3 dual_pooled tau 2.0: 10 [MODELED] events; 9 [MODELED] of them peaked at or under 1.0 [ASSUMED] sigma while stale (lowest 0.520503 [MODELED], the 'matters' line is 0.5 [ASSUMED] sigma) and stayed stale only 1 [MODELED] to 5 [MODELED] frames, so most sit at the noise floor. The level column is the largest object level in those frames, so the 1 [MODELED] higher readings (7.3306 [MODELED] max) include other objects in view at the same time.
- Slow-creep misses left in F6 full lanes + log fix, 6 inner eyes (3 normal + 3 flipped) tau 2.0: 6 [MODELED] events; 6 [MODELED] of them peaked at or under 1.0 [ASSUMED] sigma while stale (lowest 0.520503 [MODELED], the 'matters' line is 0.5 [ASSUMED] sigma) and stayed stale only 1 [MODELED] to 6 [MODELED] frames, so most sit at the noise floor.
- P prior 3+3 dual_pooled tau 2.0: false memory 0.375438 [MODELED], slow-creep miss 0.0363636 [MODELED], missed 0.00771605 [MODELED], savings 3.66896 [MODELED]x, returning-background tile hit rate 0.0 [MODELED].
- A3 + scene-log fix only tau 2.0: false memory 0.385573 [MODELED], slow-creep miss 0.0362319 [MODELED], missed 0.0077101 [MODELED], savings 3.67662 [MODELED]x, returning-background tile hit rate 0.345164 [MODELED].
- F6 full lanes + log fix, 6 inner eyes (3 normal + 3 flipped) tau 2.0: false memory 0.228234 [MODELED], slow-creep miss 0.0218978 [MODELED], missed 0.0046332 [MODELED], savings 3.26636 [MODELED]x, returning-background tile hit rate 0.325694 [MODELED].
- Scene-log recalls are right 0.987958 [MODELED] of the time in the 6-eye run; the rest bring back an old meaning and count as false memory. Returning backgrounds are served from the log for 0.325694 [MODELED] of tiles, so most tiles are still recomputed after a return.
- The 6-eye family cannot reach savings below 3.26636 [MODELED]x in this sweep (its lowest threshold tested was 2.0 [ASSUMED] sigma), so no matched comparison at 3.0 [ASSUMED]x or 2.0 [ASSUMED]x.
- Penetrating X-ray and MRI channels stay optional bays; only the mmWave layer fits the shell.
- Monochrome luma gains and the 1.25 [ASSUMED] edge gain are paper values; a prototype should measure demosaic loss directly.

## 6. Files

- sims/vision_062_full_combine.py (deterministic; run twice, identical JSON hash in LEAK-CHECK.txt)
- sims/make_report.py (writes this report from the JSON)
- results/vision_062_full_combine.json
- LEAK-CHECK.txt, CHECKSUMS.txt (sha256sum -c CHECKSUMS.txt)

