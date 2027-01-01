# Vision 062 (#385) hard design sweep, Dec 11, 2026 (America/Los_Angeles)

Simulation and report only. No packet, specification, claim file, filing card, PDF or permission outside this folder was changed. Nothing was built, filed, signed, sent or posted. Every result is a paper model and needs a prototype. No claim text is written here.

Labels: [PUBLISHED] as printed by a named source, [DERIVED] arithmetic on published or textbook relations, [MODELED] output of sims/vision_062_hard_run.py, [ASSUMED] an input chosen for a sweep.

Inputs: the prior pass../CEILING-UPGRADE-PASS-DEC11/ (quiet gate-only share 0.110985 [MODELED], single-stage fallback 0.112109 [MODELED], quiet overhead 0.001124 [MODELED], busy cap 1.00978 [MODELED]). Eye-anatomy features: bait-step4-/RESULTS-.md, section add-on (eyes of all kinds), and EYES-.json; the 054 anatomy packet (packet-B2-anatomy-sensing, JX-PPA-054 proposed) covers ears, mouths, nose and fingers and only points to the eye-like sensing of PPA-17 (64/206,028), so its eye features were taken from the list.

## 1. Shell geometry sweep ("trying them all")
Same shell radius 0.05 [ASSUMED] m for every shape, 1280 [PUBLISHED] pixels across per face (IMX636 width), lens half-angle = 1.3 [ASSUMED] x its own cell radius capped at 60 [ASSUMED] deg, sub-pixel precision 0.1 [ASSUMED] px, inner layers at 0.5 [ASSUMED] x half-angle (fine scale), cone apex telephoto half-angle 2.5 [ASSUMED] deg, brilliant crown 34.5 [PUBLISHED] deg and pavilion 40.75 [PUBLISHED] deg (Tolkowsky-type ideal), other facet angles 21.7 / 41.6 / 42.0 [ASSUMED] deg, time slices at 100 [ASSUMED] fps, 20000 [ASSUMED] test directions.

| Geometry | Faces | Blind share | Stereo share (2+ views) | Mean views | Multi-scale range (x) | Depth sigma 1 m (m) | Depth sigma 5 m (m) | Velocity sigma 5 m (m/s) | Always-on power (mW) | Score with power | Score without power |
|---|---|---|---|---|---|---|---|---|---|---|---|
| G3c brilliant full-cut 57 + cone apex (58) x 4 time slices | 58 | 0.0 [MODELED] | 1.0 [MODELED] | 9.83115 [MODELED] | 24.0 [MODELED] | 0.00084787 [MODELED] | 0.0211968 [MODELED] | 0.94795 [MODELED] | 3480.0 [MODELED] | 0.694969 [MODELED] | 0.65 [MODELED] |
| G3b brilliant full-cut 57 + cone apex (58) | 58 | 0.0 [MODELED] | 1.0 [MODELED] | 9.83115 [MODELED] | 24.0 [MODELED] | 0.00084787 [MODELED] | 0.0211968 [MODELED] | 2.99768 [MODELED] | 3480.0 [MODELED] | 0.648987 [MODELED] | 0.604018 [MODELED] |
| G7a 4D tesseract-projected 6+12+6 (24) x 4 time slices | 24 | 0.0 [MODELED] | 1.0 [MODELED] | 4.8727 [MODELED] | 1.69977 [MODELED] | 0.0013434 [MODELED] | 0.0335849 [MODELED] | 1.50196 [MODELED] | 1440.0 [MODELED] | 0.536991 [MODELED] | 0.431724 [MODELED] |
| G3a brilliant single-cut 17 + cone apex (18) | 18 | 0.0 [MODELED] | 1.0 [MODELED] | 4.0458 [MODELED] | 24.0 [MODELED] | 0.00180548 [MODELED] | 0.045137 [MODELED] | 6.38334 [MODELED] | 1080.0 [MODELED] | 0.528204 [MODELED] | 0.403278 [MODELED] |
| G8 hybrid: geodesic 42 context + brilliant 57 fine inner + cone apex (100) x 4 time slices | 100 | 0.0 [MODELED] | 0.9364 [MODELED] | 5.045 [MODELED] | 12.7759 [MODELED] | 0.00121337 [MODELED] | 0.0303343 [MODELED] | 1.35659 [MODELED] | 6000.0 [MODELED] | 0.506067 [MODELED] | 0.498323 [MODELED] |
| G2b hex antiprism (14) | 14 | 0.0 [MODELED] | 0.9061 [MODELED] | 3.2599 [MODELED] | 1.01183 [MODELED] | 0.00128533 [MODELED] | 0.0321333 [MODELED] | 4.54433 [MODELED] | 840.0 [MODELED] | 0.472208 [MODELED] | 0.330108 [MODELED] |
| G6a geodesic (32) | 32 | 0.0 [MODELED] | 1.0 [MODELED] | 3.99965 [MODELED] | 1.0888 [MODELED] | 0.00126838 [MODELED] | 0.0317095 [MODELED] | 4.4844 [MODELED] | 1920.0 [MODELED] | 0.457275 [MODELED] | 0.371667 [MODELED] |
| G5 icosahedron (20) | 20 | 0.0 [MODELED] | 1.0 [MODELED] | 3.30945 [MODELED] | 1.0279 [MODELED] | 0.0016152 [MODELED] | 0.04038 [MODELED] | 5.71059 [MODELED] | 1200.0 [MODELED] | 0.432734 [MODELED] | 0.315008 [MODELED] |
| G7b 4D nested geodesic 92 + icosa 20 inner (112) x 4 time slices | 112 | 0.0 [MODELED] | 0.93275 [MODELED] | 2.95575 [MODELED] | 1.56929 [MODELED] | 0.00165253 [MODELED] | 0.0413131 [MODELED] | 1.84758 [MODELED] | 6720.0 [MODELED] | 0.345739 [MODELED] | 0.345739 [MODELED] |
| G4 dodecahedron (12) | 12 | 0.0 [MODELED] | 0.75725 [MODELED] | 2.01615 [MODELED] | 1.00747 [MODELED] | 0.00251904 [MODELED] | 0.062976 [MODELED] | 8.90615 [MODELED] | 720.0 [MODELED] | 0.293914 [MODELED] | 0.14128 [MODELED] |
| G2a hex prism (8) | 8 | 0.0 [MODELED] | 0.82135 [MODELED] | 1.9933 [MODELED] | 1.0 [MODELED] | 0.00327883 [MODELED] | 0.0819707 [MODELED] | 11.5924 [MODELED] | 480.0 [MODELED] | 0.28961 [MODELED] | 0.109269 [MODELED] |
| G1 cube (6) | 6 | 0.0 [MODELED] | 0.47035 [MODELED] | 1.4963 [MODELED] | 1.0 [MODELED] | 0.00232711 [MODELED] | 0.0581777 [MODELED] | 8.22757 [MODELED] | 360.0 [MODELED] | 0.264393 [MODELED] | 0.0643932 [MODELED] |
| G6b geodesic (42) | 42 | 0.0 [MODELED] | 0.7941 [MODELED] | 2.16715 [MODELED] | 1.1016 [MODELED] | 0.00236957 [MODELED] | 0.0592392 [MODELED] | 8.37769 [MODELED] | 2520.0 [MODELED] | 0.235771 [MODELED] | 0.168746 [MODELED] |
| G6c geodesic (92) | 92 | 0.0 [MODELED] | 0.7568 [MODELED] | 2.0852 [MODELED] | 1.14707 [MODELED] | 0.00232304 [MODELED] | 0.0580759 [MODELED] | 8.21317 [MODELED] | 5520.0 [MODELED] | 0.175152 [MODELED] | 0.16171 [MODELED] |

Power column: faces x 50-70 [PUBLISHED] mW IMX636 mid 60 [DERIVED] mW, peripheral tier only, before tiered wake-up. Score weights {"always_on_periph_power_mW": 0.2, "depth_sigma_m_at_1m_median": 0.1, "depth_sigma_m_at_5m_median": 0.1, "multiscale_dynamic_range_x": 0.1, "sphere_seen_share": 0.15, "stacked_layer_gain_x_sqrt_mean_views": 0.1, "stereo_share_2plus_views": 0.15, "velocity_sigma_m_per_s_at_5m": 0.1} [ASSUMED], min-max on log scale for ranges, sigmas and power.

**Winner (with power weighed): G3c brilliant full-cut 57 + cone apex (58) x 4 time slices.** Score 0.694969 [MODELED]; blind share 0.0 [MODELED], stereo share 1.0 [MODELED], multi-scale range 24.0 [MODELED] (finest 0.0681769 [MODELED] mrad/px from the cone apex, coarsest 1.63625 [MODELED] mrad/px), depth sigma 0.00084787 [MODELED] m at 1 m and 0.0211968 [MODELED] m at 5 m, velocity sigma 0.94795 [MODELED] m/s at 5 m.
**Winner without the power weight: G3c brilliant full-cut 57 + cone apex (58) x 4 time slices** (score 0.65 [MODELED]).

Plain words: the diamond (brilliant-cut) shape wins because its mixed facet sizes and angles give every direction many overlapping views (mean 9.83115 [MODELED] vs cube 1.4963 [MODELED]) and the cone apex adds a 24.0 [MODELED] span from wide context to pinpoint. Uniform shapes with more faces (geodesic 42 and 92) got narrower lenses per face under the same lens rule, so their stereo share fell to 0.7941 [MODELED] and 0.7568 [MODELED]; active tilt (section 4) restores it.

## 2. Diamond cone wave horn and pinpointer
Horn treated as a uniform piston of the mouth size times aperture efficiency 0.5 [ASSUMED]; flat-face directivity from the baffled-piston relation [DERIVED]; sound speed 343.0 [ASSUMED] m/s in air and 1481.0 [ASSUMED] m/s in water; radar at 62 GHz, the middle of 60-64 GHz [PUBLISHED] (TI IWR6843). Two-way gain counts transmit and receive through the same horn.

| Wave | Flat face | Horn mouth | Horn directivity (dBi) | Gain over flat (dB) | Beamwidth (deg) | Beam narrowing (x) | Two-way echo SNR gain (dB) | Range gain (x, r^4) |
|---|---|---|---|---|---|---|---|---|
| radar 62 GHz (mid of PUBLISHED IWR6843 60-64 GHz) | patch element 5 dBi, 80 deg beam (ASSUMED), 5.0 [MODELED] dBi, 80.0 [MODELED] deg | 20 mm [ASSUMED] | 19.2647 [MODELED] | 14.2647 [MODELED] | 14.2879 [MODELED] | 5.59914 [MODELED] | 28.5294 [MODELED] | 5.16697 [MODELED] |
| radar 62 GHz (mid of PUBLISHED IWR6843 60-64 GHz) | patch element 5 dBi, 80 deg beam (ASSUMED), 5.0 [MODELED] dBi, 80.0 [MODELED] deg | 40 mm [ASSUMED] | 25.2853 [MODELED] | 20.2853 [MODELED] | 7.13006 [MODELED] | 11.2201 [MODELED] | 40.5706 [MODELED] | 10.3339 [MODELED] |
| radar 62 GHz (mid of PUBLISHED IWR6843 60-64 GHz) | patch element 5 dBi, 80 deg beam (ASSUMED), 5.0 [MODELED] dBi, 80.0 [MODELED] deg | 60 mm [ASSUMED] | 28.8071 [MODELED] | 23.8071 [MODELED] | 4.75167 [MODELED] | 16.8362 [MODELED] | 47.6143 [MODELED] | 15.5009 [MODELED] |
| sonar water 200 kHz | bare transducer face 10 mm (ASSUMED), 12.8413 [MODELED] dBi, 44.7795 [MODELED] deg | 20 mm [ASSUMED] | 15.5628 [MODELED] | 2.7215 [MODELED] | 21.9584 [MODELED] | 2.03929 [MODELED] | 5.443 [MODELED] | 1.36797 [MODELED] |
| sonar water 200 kHz | bare transducer face 10 mm (ASSUMED), 12.8413 [MODELED] dBi, 44.7795 [MODELED] deg | 40 mm [ASSUMED] | 21.5834 [MODELED] | 8.7421 [MODELED] | 10.9287 [MODELED] | 4.09743 [MODELED] | 17.4842 [MODELED] | 2.73593 [MODELED] |
| sonar water 200 kHz | bare transducer face 10 mm (ASSUMED), 12.8413 [MODELED] dBi, 44.7795 [MODELED] deg | 60 mm [ASSUMED] | 25.1052 [MODELED] | 12.2639 [MODELED] | 7.27964 [MODELED] | 6.15133 [MODELED] | 24.5279 [MODELED] | 4.1039 [MODELED] |
| ultrasonic air 175 kHz | bare transducer face 3.5 mm (ASSUMED), 14.8225 [MODELED] dBi, 33.4834 [MODELED] deg | 20 mm [ASSUMED] | 27.1082 [MODELED] | 12.2856 [MODELED] | 5.77902 [MODELED] | 5.79396 [MODELED] | 24.5713 [MODELED] | 4.11416 [MODELED] |
| ultrasonic air 175 kHz | bare transducer face 3.5 mm (ASSUMED), 14.8225 [MODELED] dBi, 33.4834 [MODELED] deg | 40 mm [ASSUMED] | 33.1288 [MODELED] | 18.3062 [MODELED] | 2.88859 [MODELED] | 11.5916 [MODELED] | 36.6125 [MODELED] | 8.22833 [MODELED] |
| ultrasonic air 175 kHz | bare transducer face 3.5 mm (ASSUMED), 14.8225 [MODELED] dBi, 33.4834 [MODELED] deg | 60 mm [ASSUMED] | 36.6506 [MODELED] | 21.8281 [MODELED] | 1.92561 [MODELED] | 17.3884 [MODELED] | 43.6561 [MODELED] | 12.3425 [MODELED] |
| ultrasonic air 40 kHz | bare transducer face 10 mm (ASSUMED), 11.3864 [MODELED] dBi, 52.3467 [MODELED] deg | 20 mm [ASSUMED] | 14.2886 [MODELED] | 2.90217 [MODELED] | 25.482 [MODELED] | 2.05426 [MODELED] | 5.80434 [MODELED] | 1.39672 [MODELED] |
| ultrasonic air 40 kHz | bare transducer face 10 mm (ASSUMED), 11.3864 [MODELED] dBi, 52.3467 [MODELED] deg | 40 mm [ASSUMED] | 20.3092 [MODELED] | 8.92277 [MODELED] | 12.662 [MODELED] | 4.13416 [MODELED] | 17.8455 [MODELED] | 2.79343 [MODELED] |
| ultrasonic air 40 kHz | bare transducer face 10 mm (ASSUMED), 11.3864 [MODELED] dBi, 52.3467 [MODELED] deg | 60 mm [ASSUMED] | 23.831 [MODELED] | 12.4446 [MODELED] | 8.43177 [MODELED] | 6.20827 [MODELED] | 24.8892 [MODELED] | 4.19015 [MODELED] |

| Optical apex telephoto | Zoom vs 60 deg face (x) | Resolution (mrad/px) | Pointing at 0.1 px (mrad) | Aperture needed to match diffraction at 550 nm (mm) |
|---|---|---|---|---|
| apex telephoto half-angle 1 deg [ASSUMED] | 60.0 [MODELED] | 0.0272708 [MODELED] | 0.00272708 [MODELED] | 24.6051 [DERIVED] |
| apex telephoto half-angle 2.5 deg [ASSUMED] | 24.0 [MODELED] | 0.0681769 [MODELED] | 0.00681769 [MODELED] | 9.84204 [DERIVED] |
| apex telephoto half-angle 5 deg [ASSUMED] | 12.0 [MODELED] | 0.136354 [MODELED] | 0.0136354 [MODELED] | 4.92102 [DERIVED] |

Headline: a 40 mm cone horn on the 62 GHz radar gives 20.2853 [MODELED] dB over a flat patch, beam 7.13006 [MODELED] deg instead of 80 [ASSUMED] deg, and 40.5706 [MODELED] dB two-way echo SNR (10.3339 [MODELED]x range). The same cone gives 18.3062 [MODELED] dB for 175 kHz air ultrasound and 8.7421 [MODELED] dB for 200 kHz sonar against the bare faces listed.

## 3. Full-360 inner eye, flipped sight and the eye anatomy
Inner eyes sit on a ring of radius 0.012 [ASSUMED] m inside screens at 0.045 [ASSUMED] m; body radius 0.004 [ASSUMED] m, mount stalk radius 0.0015 [ASSUMED] m, each eye full-sphere dual-fisheye 16588800 [ASSUMED] px, screens 240 [ASSUMED] Hz, capture 240 [ASSUMED] fps, fusion 0.3 [ASSUMED] ms per extra eye, 500 [ASSUMED] mW per eye, stacked screen layers 0.005 [ASSUMED] m apart.

| Inner eyes | Screen seen share | 2+ views share | Seen share after worst single-eye failure | Layer depth sigma (m) | Layer separation margin (x) | Pixel keep vs winning outer shell | Latency, physical screens (ms) | Latency, virtual inner eye (ms) | Power (mW) | Score |
|---|---|---|---|---|---|---|---|---|---|---|
| N 3 | 0.99935 [MODELED] | 0.9911 [MODELED] | 0.99635 [MODELED] | 8.11941e-06 [MODELED] | 615.809 [MODELED] | 0.931034 [MODELED] | 8.93333 [MODELED] | 0.6 [MODELED] | 1500.0 [MODELED] | 0.888185 [MODELED] |
| N 4 | 0.99885 [MODELED] | 0.99885 [MODELED] | 0.99885 [MODELED] | 8.49419e-06 [MODELED] | 588.638 [MODELED] | 1.0 [MODELED] | 9.23333 [MODELED] | 0.9 [MODELED] | 2000.0 [MODELED] | 0.849243 [MODELED] |
| N 6 | 0.99865 [MODELED] | 0.99865 [MODELED] | 0.99865 [MODELED] | 7.02869e-06 [MODELED] | 711.37 [MODELED] | 1.0 [MODELED] | 9.83333 [MODELED] | 1.5 [MODELED] | 3000.0 [MODELED] | 0.793101 [MODELED] |
| N 2 | 0.97885 [MODELED] | 0.97735 [MODELED] | 0.97805 [MODELED] | 7.93679e-06 [MODELED] | 629.978 [MODELED] | 0.62069 [MODELED] | 8.63333 [MODELED] | 0.3 [MODELED] | 1000.0 [MODELED] | 0.680444 [MODELED] |
| N 1 | 0.97905 [MODELED] | 0.0 [MODELED] | 0.0 [MODELED] | None [MODELED] | 0.0 [MODELED] | 0.310345 [MODELED] | 8.33333 [MODELED] | 0.0 [MODELED] | 500.0 [MODELED] | 0.201951 [MODELED] |

**Optimum: N 3 inner eyes** (score 0.888185 [MODELED]; next N 4 at 0.849243 [MODELED]). One eye cannot see behind its own mount (0.97905 [MODELED] seen) and has no backup; three eyes reach 0.99935 [MODELED] seen and 0.99635 [MODELED] after losing any one eye.

The eye-anatomy features folded in (from  list): camera-type eyes (lens and focus); compound (insect) arrays for wide view with no moving parts; mantis-shrimp polarization and multi-band channels (the prisms and polarity flaps); cat-tapetum back reflector for double-pass absorption; pit-viper IR pits for hot-spot watch; eagle-fovea dense centers; iris and pupil apertures (the latches); layered retina-type detector stacks; blink and tears: latch eyelid wiper plus breathable-skin fluid film.

- Eagle-fovea dense center: 10 percent [ASSUMED] of the field at full density, the rest at 1/4 [ASSUMED] linear density, gives pixel share 0.15625 [MODELED] and 6.4 [MODELED]x less compute per inner eye.
- Iris and pupil (the latches): light range 1 / 4 / 16 [DERIVED]x for diameter x1 / x2 / x4, 12.0412 [DERIVED] dB of light control.
- Cat tapetum back reflector behind the screen-eye detectors: absorption 0.5 [ASSUMED] to 0.75 [DERIVED], shot-noise SNR gain 1.22474 [DERIVED]x.
- Mantis-shrimp polarization: 3 [MODELED] color channels to 12 [MODELED] color x polarization channels, each polarization channel getting 0.25 [ASSUMED] of the light.
- Layered retina stack: 3 [ASSUMED] layers per screen-eye pixel. Compound-array angle per face sqrt(4 pi / n) [DERIVED] is listed per geometry in the JSON (winner: 26.6694 [DERIVED] deg).
- Pit-viper IR and blink/tear self-cleaning stay OPEN in the notes; no number was used for them.
- Flipped sight: the lens inversion is undone by an index remap, 0 [DERIVED] arithmetic operations per pixel and 0 [DERIVED] ms added.

Watching like us: the inner eyes take the stacked screens as live video streams; the model keeps them as image streams end to end (no text step). The physical-screen path costs 8.93333 [MODELED] ms and keeps 0.931034 [MODELED] of the outer pixels at N 3 eyes; the same layout as a virtual inner eye (software sphere) costs 0.6 [MODELED] ms.

## 4. Screen-eye shakers and tilting
| Pixel fill | Dither grid | Linear resolution gain (x) | Pixel-count gain (x) | MTF10 limit (x) | Sub-frames |
|---|---|---|---|---|---|
| 0.5 [ASSUMED] | 2x2 [ASSUMED] | 2.0 [MODELED] | 4.0 [MODELED] | 3.63148 [DERIVED] | 4 [DERIVED] |
| 0.5 [ASSUMED] | 3x3 [ASSUMED] | 3.0 [MODELED] | 9.0 [MODELED] | 3.63148 [DERIVED] | 9 [DERIVED] |
| 0.5 [ASSUMED] | 4x4 [ASSUMED] | 3.63148 [MODELED] | 13.1877 [MODELED] | 3.63148 [DERIVED] | 16 [DERIVED] |
| 0.7 [ASSUMED] | 2x2 [ASSUMED] | 2.0 [MODELED] | 4.0 [MODELED] | 2.59392 [DERIVED] | 4 [DERIVED] |
| 0.7 [ASSUMED] | 3x3 [ASSUMED] | 2.59392 [MODELED] | 6.72841 [MODELED] | 2.59392 [DERIVED] | 9 [DERIVED] |
| 0.7 [ASSUMED] | 4x4 [ASSUMED] | 2.59392 [MODELED] | 6.72841 [MODELED] | 2.59392 [DERIVED] | 16 [DERIVED] |
| 1.0 [ASSUMED] | 2x2 [ASSUMED] | 1.81574 [MODELED] | 3.29692 [MODELED] | 1.81574 [DERIVED] | 4 [DERIVED] |
| 1.0 [ASSUMED] | 3x3 [ASSUMED] | 1.81574 [MODELED] | 3.29692 [MODELED] | 1.81574 [DERIVED] | 9 [DERIVED] |
| 1.0 [ASSUMED] | 4x4 [ASSUMED] | 1.81574 [MODELED] | 3.29692 [MODELED] | 1.81574 [DERIVED] | 16 [DERIVED] |

| Active tilt sweep | Stereo share | Depth sigma 5 m (m) |
|---|---|---|
| G1 cube (6), tilt 0 deg [ASSUMED] | 0.47035 [MODELED] | 0.0581777 [MODELED] |
| G1 cube (6), tilt 10 deg [ASSUMED] | 0.7676 [MODELED] | 0.0681126 [MODELED] |
| G1 cube (6), tilt 15 deg [ASSUMED] | 0.8669 [MODELED] | 0.0725641 [MODELED] |
| G1 cube (6), tilt 5 deg [ASSUMED] | 0.6369 [MODELED] | 0.0632584 [MODELED] |
| G6c geodesic (92), tilt 0 deg [ASSUMED] | 0.7568 [MODELED] | 0.0580759 [MODELED] |
| G6c geodesic (92), tilt 10 deg [ASSUMED] | 1.0 [MODELED] | 0.0251969 [MODELED] |
| G6c geodesic (92), tilt 15 deg [ASSUMED] | 1.0 [MODELED] | 0.0224273 [MODELED] |
| G6c geodesic (92), tilt 5 deg [ASSUMED] | 0.99715 [MODELED] | 0.0526381 [MODELED] |

| Dynamic parallax from a shake lever | Baseline (m) | One-face depth sigma 1 m (m) | One-face depth sigma 5 m (m) |
|---|---|---|---|
| lever 0.01 m, tilt +/-10 deg [ASSUMED] | 0.00347296 [MODELED] | 0.0471138 [MODELED] | 1.17785 [MODELED] |
| lever 0.01 m, tilt +/-2 deg [ASSUMED] | 0.00069799 [MODELED] | 0.234423 [MODELED] | 5.86057 [MODELED] |
| lever 0.01 m, tilt +/-5 deg [ASSUMED] | 0.00174311 [MODELED] | 0.0938691 [MODELED] | 2.34673 [MODELED] |
| lever 0.05 m, tilt +/-10 deg [ASSUMED] | 0.0173648 [MODELED] | 0.00942277 [MODELED] | 0.235569 [MODELED] |
| lever 0.05 m, tilt +/-2 deg [ASSUMED] | 0.00348995 [MODELED] | 0.0468845 [MODELED] | 1.17211 [MODELED] |
| lever 0.05 m, tilt +/-5 deg [ASSUMED] | 0.00871557 [MODELED] | 0.0187738 [MODELED] | 0.469345 [MODELED] |

Static adaptation: an event pixel sees nothing from a still scene (0.0 [MODELED] of edges); a 0.5 [ASSUMED] px micro-saccade at threshold 0.2 [ASSUMED] refreshes 0.449329 [MODELED] of edges (edge contrast mean 0.5 [ASSUMED], exponential). Motion blur: tilt stabilization at 20 [ASSUMED] dB cuts blur 10 [MODELED]x (e.g. 3.05577 [MODELED] px to 0.305577 [MODELED] px at 0.5 [ASSUMED] rad/s, 10 [ASSUMED] ms).
Actuator power (piezo, half the energy recovered 0.5 [ASSUMED]): 0.3 [MODELED] to 20.0 [MODELED] mW per face; 100 faces all on 30.0 [MODELED] to 2000.0 [MODELED] mW, or 3.0 [MODELED] to 200.0 [MODELED] mW when only the woken tenth shakes.

## 5. Chained auto-fallback and quiet-scene rate tuner
Chain: micro gate 16x9 thumbnail, cost DERIVED 0.00015625 frame -> medium gate 160x90, cost DERIVED 0.015625 frame -> full frame. Tuner: halve poll rate after 3 calm seconds (activity under 0.08), jump to 100 fps on any trip. Medium gate latency 2.0 [ASSUMED] ms, threshold 0.2 [ASSUMED], hysteresis 0.02 [ASSUMED], always-busy cap 1.01562 [DERIVED]. Same scene seed as the prior pass; the prior quiet figures were reproduced exactly: gate only 0.110985 [MODELED], single-stage fallback 0.112109 [MODELED].

| Activity | Gate only | Single fallback | Chain (floor 25 fps, switch 0.25, poll overhead 0) | Chain (floor 25 fps, switch 0.25, poll overhead 0.0005) | Chain (floor 10 fps, switch 1.0, poll overhead 0.0005) | Switches per hour (chain) |
|---|---|---|---|---|---|---|
| 0.05 [ASSUMED] | 0.110985 [MODELED] | 0.112109 [MODELED] | 0.0815451 [MODELED] | 0.108312 [MODELED] | 0.103356 [MODELED] | 3.84 [MODELED] |
| 0.2 [ASSUMED] | 0.760208 [MODELED] | 0.674822 [MODELED] | 0.616578 [MODELED] | 0.666106 [MODELED] | 0.684487 [MODELED] | 88.66 [MODELED] |
| 0.3 [ASSUMED] | 1.52489 [MODELED] | 0.98841 [MODELED] | 0.982991 [MODELED] | 1.03299 [MODELED] | 1.03723 [MODELED] | 20.38 [MODELED] |
| 0.4 [ASSUMED] | 2.04563 [MODELED] | 1.00978 [MODELED] | 1.01518 [MODELED] | 1.06518 [MODELED] | 1.06527 [MODELED] | 0.42 [MODELED] |

**Quiet-scene result (activity 0.05 [ASSUMED]):** the single-stage fallback added 0.00112334 [MODELED] over gate only; the chain plus tuner lands at -0.0294404 [MODELED] (negative means below gate only) with zero poll overhead and -0.00267356 [MODELED] with 0.0005 [ASSUMED] frame of fixed cost per poll, at a worst wake latency of 42.0 [MODELED] ms (102.0 [MODELED] ms at a 10 fps floor, 22.0 [MODELED] ms at 50 fps) and 12.0 [MODELED] ms when active. Busy scenes (activity 0.4 [ASSUMED]) sit at 1.01518 [MODELED] vs the single fallback 1.00978 [MODELED].

## 6. Vision Brain false-memory stress test (3 + 3 observers)
100000 [ASSUMED] frames x 32 [ASSUMED] tiles; 1330 moving objects [MODELED draw] (40 percent strong 3-8 sigma, 30 percent subtle 1-2.5 sigma, 30 percent adversarial ramp-in moving 0.02-0.08 sigma per frame to 1.5-4 sigma) [ASSUMED], occlusions 0.003 [ASSUMED] per frame, 33 returning-background switches and 26 lighting shifts [MODELED draw], observer noise correlation 0.3 [ASSUMED], observer cost 0.005 [ASSUMED] per tile. False memory = tile reused from cache while its meaning (background state plus objects, no light, no noise) differs from the cached meaning by more than 0.5 sigma [ASSUMED definition].

Configurations: raw = 1 log, alpha 0.05, no lighting normalization; triad = 3 private logs alpha 0.05, lighting normalization, 2 of 3 vote; dual = triad A alpha 0.05 + triad B anchored private logs (alpha 0, keep the frame at last recompute), shared scene log of 2 past backgrounds recalled only on scene-change frames at 0.75 x threshold, both triads must vote cached (cross-check); dual_pooled = same logs as dual, but each triad averages its 3 residuals (noise factor DERIVED sqrt(rho + (1 - rho)/3)) and both triad averages must pass [ASSUMED designs].

| Config, threshold (sigma) | False-memory rate (per stale tile-frame) | False memory at change onset | Missed-event rate | Net savings vs no memory (x) |
|---|---|---|---|---|
| dual tau 1.0 | 0.0930475 [MODELED] | 0.0725689 [MODELED] | 0.00154919 [MODELED] | 1.41795 [MODELED] |
| dual tau 1.5 | 0.29921 [MODELED] | 0.174425 [MODELED] | 0.00849421 [MODELED] | 2.73911 [MODELED] |
| dual tau 2.0 | 0.581002 [MODELED] | 0.274441 [MODELED] | 0.0192753 [MODELED] | 6.86096 [MODELED] |
| dual_pooled tau 1.0 | 0.0720574 [MODELED] | 0.0558399 [MODELED] | 0.000775194 [MODELED] | 1.39998 [MODELED] |
| dual_pooled tau 1.5 | 0.192563 [MODELED] | 0.114548 [MODELED] | 0.00231839 [MODELED] | 2.12371 [MODELED] |
| dual_pooled tau 2.0 | 0.375438 [MODELED] | 0.183003 [MODELED] | 0.00771605 [MODELED] | 3.66896 [MODELED] |
| raw tau 1.0 | 0.235011 [MODELED] | 0.148825 [MODELED] | 0.00232198 [MODELED] | 2.06517 [MODELED] |
| raw tau 1.5 | 0.444289 [MODELED] | 0.22948 [MODELED] | 0.00850077 [MODELED] | 3.4692 [MODELED] |
| raw tau 2.0 | 0.654981 [MODELED] | 0.299087 [MODELED] | 0.019216 [MODELED] | 7.11896 [MODELED] |
| triad tau 1.0 | 0.23934 [MODELED] | 0.152417 [MODELED] | 0.00464037 [MODELED] | 2.20345 [MODELED] |
| triad tau 1.5 | 0.524317 [MODELED] | 0.257883 [MODELED] | 0.0123267 [MODELED] | 5.28278 [MODELED] |
| triad tau 2.0 | 0.802091 [MODELED] | 0.33606 [MODELED] | 0.0415065 [MODELED] | 18.108 [MODELED] |

Matched savings (log-linear between the three thresholds; blank where a design does not reach that savings):

| Savings | raw | triad | dual | dual_pooled |
|---|---|---|---|---|
| 1.5x [ASSUMED] | - | - | FM 0.110661 [MODELED], missed 0.00214255 [MODELED] | FM 0.0920133 [MODELED], missed 0.00103075 [MODELED] |
| 2.0x [ASSUMED] | - | - | FM 0.200739 [MODELED], missed 0.00517701 [MODELED] | FM 0.175207 [MODELED], missed 0.00209613 [MODELED] |
| 3.0x [ASSUMED] | FM 0.385662 [MODELED], missed 0.00676984 [MODELED] | FM 0.339909 [MODELED], missed 0.0073529 [MODELED] | FM 0.327131 [MODELED], missed 0.00956243 [MODELED] | FM 0.308108 [MODELED], missed 0.00572878 [MODELED] |
| 3.5x [ASSUMED] | FM 0.44688 [MODELED], missed 0.00863253 [MODELED] | FM 0.390147 [MODELED], missed 0.0087079 [MODELED] | FM 0.374438 [MODELED], missed 0.0113724 [MODELED] | FM 0.359669 [MODELED], missed 0.00725061 [MODELED] |

At threshold 2.0 sigma [ASSUMED], by kind (false-memory rate):

| Config | Strong | Subtle | Adversarial ramp-in mover | Occlusion | Returning background | Dwell frames per onset | Adaptation frames median / p95 |
|---|---|---|---|---|---|---|---|
| dual | 0.1364 [MODELED] | 0.695262 [MODELED] | 0.760158 [MODELED] | 0.179581 [MODELED] | 0.680667 [MODELED] | 1.33403 [MODELED] | 0.0 [MODELED] / 4.1 [MODELED] |
| dual_pooled | 0.119342 [MODELED] | 0.459209 [MODELED] | 0.599469 [MODELED] | 0.0947439 [MODELED] | 0.414378 [MODELED] | 0.59108 [MODELED] | 1.0 [MODELED] / 4.0 [MODELED] |
| raw | 0.248232 [MODELED] | 0.781415 [MODELED] | 0.795482 [MODELED] | 0.262304 [MODELED] | 0.674106 [MODELED] | 1.81073 [MODELED] | 1.0 [MODELED] / 3.0 [MODELED] |
| triad | 0.237473 [MODELED] | 0.843062 [MODELED] | 0.869203 [MODELED] | 0.308846 [MODELED] | 0.857208 [MODELED] | 3.72721 [MODELED] | 0.0 [MODELED] / 1.0 [MODELED] |

**Winner: dual_pooled (3 + 3 with private logs, triad B anchored, both triads must agree).** At 3.0 [ASSUMED]x savings its false-memory rate is 0.308108 [MODELED] vs raw 0.385662 [MODELED] and single triad 0.339909 [MODELED]; at 2.0 [ASSUMED]x it is 0.175207 [MODELED] vs dual (votes) 0.200739 [MODELED]; raw and single triad do not reach a savings as low as 2.0x in this threshold sweep. At 2.0 sigma it misses 0.00771605 [MODELED] of events vs raw 0.019216 [MODELED] and single triad 0.0415065 [MODELED]. Majority voting alone (single triad, or dual with votes) saves more tokens but lets more stale tiles through; averaging inside each triad is what lowers false memory.

## 7. Leftovers to watch (exact gaps)
- Geometry: the winner's always-on peripheral power is 3480.0 [MODELED] mW vs cube 360.0 [MODELED] mW (9.666667 [MODELED]x); tiered wake-up from the prior pass is not stacked in here.
- Geometry: the brilliant cut has no girdle-facing faces; side directions rely on lens overlap at the 60 [ASSUMED] deg cap. The lens rule (1.3 x cell radius) is one choice; a different rule can reorder the uniform shapes.
- Geometry: geodesic 92 stereo share 0.7568 [MODELED] at zero tilt rises to 1.0 [MODELED] with 10 [ASSUMED] deg tilt; the tilted case is not in the composite table.
- Cone apex: one telephoto looks along one axis only; pinpointing elsewhere needs tilt or a turret. At half-angle 1 [ASSUMED] deg the pixel is finer than a 3 mm aperture can resolve; matching diffraction needs 24.6051 [DERIVED] mm.
- Wave horn: horn gain is an upper-bound piston model at efficiency 0.5 [ASSUMED]; the bare-face baselines are assumed sizes, so the dB gains move with those choices. A 40 mm horn is a large part on a 0.05 [ASSUMED] m shell.
- Inner eye: N 3 is the score optimum; N 4 scores 0.849243 [MODELED], a gap of 0.038942 [MODELED]. Physical screens add 8.93333 [MODELED] ms and keep 0.931034 [MODELED] of the outer pixels; 4 or more inner eyes keep 1.0 [MODELED].
- Shakers: super-resolution needs a still scene over the sub-frames and optics sharper than the pixel; diffraction was not stacked onto the MTF10 limit. Full-fill pixels cap at 1.81574 [DERIVED]x whatever the grid.
- Quiet tuner: savings depend on the micro gate costing 0.00015625 [DERIVED] frame per poll; with 0.0005 [ASSUMED] fixed cost per poll and a 50 fps floor the chain sits 0.00726334 [MODELED] above gate only.
- Vision Brain: false memory stays high under this adversarial mix at every threshold: dual_pooled at 2.0 sigma still reuses 0.375438 [MODELED] of stale tile-frames and misses 0.0363636 [MODELED] of ramp-in movers; the onset rate is 0.183003 [MODELED] and dwell 0.59108 [MODELED] frames, so most misses are caught within about 1 frame.
- Vision Brain: the shared scene log recalled 0 [MODELED] tile-frames at 2.0 sigma (library pushes 0 [MODELED]); the returning-background benefit did not show in this run and needs a better push rule.
- Vision Brain: single triad at 2.0 sigma has the most savings (18.108 [MODELED]x) but the highest false memory (0.802091 [MODELED]); a pooled single triad (no 3 + 3 cross-check) was not run.

## 8. Reproduce
python3 sims/vision_062_hard_run.py, then python3 sims/make_report.py. The script was run twice; both runs gave the same results hash (see CHECKSUMS.txt and LEAK-CHECK.txt).
