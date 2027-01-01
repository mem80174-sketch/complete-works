# Hotspot Pattern-Coating, Dimples and Reverse Dimples, and 064 Ballast Batch Harvest (public sweep)

Run: Fri Dec 11, 2026, evening PT (America/Los_Angeles). . Public-safe paper model only. Nothing was built, bench-tested, filed, sent or posted. No claim work and no claim text.

Every number below is a paper model with picked inputs and needs bench verification. Tags: [PUBLISHED] outside source, [DERIVED] closed-form physics, [MODELED] this sim, [ASSUMED] input picked here. Figures are shown to 6 significant digits; the results/*.json files hold the full double-precision values. Sims: sims/sim_A_hotspot.py, sim_B_well.py, sim_C_dimples.py, sim_D_fluid.py, sim_E_ballast.py (shared sims/common.py). Re-run with sims/run_all.sh.

the ideas tested (Dec 11, 2026):
1. Use chaos, Fibonacci, golden-ratio and worst-case maps to find where light leaks most, then pattern-coat only there .
2. Golf-ball dimples and reverse dimples (bumps), added to every public family and compared .
3. Batch harvest of the 100 m pressure drop when flooding an empty 1 atm ballast tank or flushing a seawater battery , with staged interlocking canal-lock compartments and Venturi eductor staging  and valved seawater intake ports that start the Venturi from ocean pressure .
4. Add diodes, reflectors, coating and patterns onto the sunken parabola well .

Source notes [PUBLISHED, read through search summaries; the original papers were not opened]: Chyu, Yu, Ding, Downs and Soechting (1997) report staggered hemispherical and teardrop concavities raising channel heat transfer about 2.5 times over a smooth wall for Re 10,000 to 50,000, with pressure loss about half that of protruding turbulators. A dimple-plus-secondary-protrusion channel study reports Nu/Nu0 of about 2.1 to 2.2 at f/f0 of about 1.9 to 2.1. Achenbach (1972) gives smooth-sphere critical Re of about 3.5e5; Bearman and Harvey (1976) give golf-ball critical Re of about 6.0e4 (read in Asai et al., SpringerPlus 2013, 2:171). No published heat-transfer or drag data for Fibonacci (phyllotaxis) dimple layouts was found in this run, so every grid-versus-Fibonacci figure here is geometric or ray-based [MODELED] only.

## 1. Leak-hotspot pattern-coating in the 063 optical baffle cavity

Cavity [ASSUMED]: cylinder radius 0.05 m, length 0.2 m, entrance and exit apertures of radius 0.006 m on the end caps (direct line-of-sight half angle 3.43363 deg [DERIVED]). Wall cells: 2208 [DERIVED] (48 around x 40 along the wall plus two caps of 6 x 24). Bare wall: diffuse reflectance 0.5 [ASSUMED]; CNT black 0.00035 [ASSUMED, same as the diode run]; thin uniform black 0.02 [ASSUMED]. Every figure counts only rays with at least one wall bounce (direct rays excluded). 60000 rays per scenario [ASSUMED]; evaluation rays are identical across coatings (paired comparison).

Scenarios: S1 = the stray the map was built for (cosine-law launch from the entrance aperture to 85 deg). S2 = unexpected grazing launch 75 to 89 deg. S3 = unexpected scatter source, a small wall spot at z = 0.12 m emitting diffusely. The map never saw S2 or S3.

Reference return fraction out of the exit aperture [MODELED]: bare walls S1 0.000910489 (-30.4073 dB), S2 0.000522574 (-32.8185 dB), S3 0.00166389 (-27.7888 dB); 100% CNT black S1 2.39308e-07 (-66.2104 dB), S2 7.59191e-08 (-71.1965 dB), S3 5.95206e-07 (-62.2533 dB); 100% thin black S1 1.41351e-05 (-48.497 dB), S2 4.6203e-06 (-53.3533 dB), S3 3.46865e-05 (-44.5984 dB).

### 1.1 Return fraction (dB) by coating strategy and area fraction [MODELED]

| Strategy | Area coated | S1 return, dB | S2 return, dB | S3 return, dB |
|---|---|---|---|---|
| Random patches (no map) | 0.100287 | -31.2152 | -33.8928 | -28.4831 |
| Random patches (no map) | 0.250179 | -32.9483 | -35.8487 | -29.8975 |
| Random patches (no map) | 0.5 | -35.2224 | -39.2608 | -32.2004 |
| Map: random MC pilot | 0.100289 | -31.4259 | -33.4224 | -29.7325 |
| Map: random MC pilot | 0.250155 | -33.4909 | -34.314 | -32.284 |
| Map: random MC pilot | 0.500427 | -37.5905 | -35.7701 | -36.2211 |
| Map: logistic chaos pilot | 0.100289 | -31.6944 | -33.3568 | -29.8146 |
| Map: logistic chaos pilot | 0.250155 | -33.6301 | -34.0457 | -32.6845 |
| Map: logistic chaos pilot | 0.500367 | -36.4809 | -35.6093 | -36.5112 |
| Map: skew-tent chaos pilot | 0.100289 | -31.7239 | -33.527 | -29.668 |
| Map: skew-tent chaos pilot | 0.250304 | -33.3026 | -34.3508 | -32.2666 |
| Map: skew-tent chaos pilot | 0.500098 | -37.3591 | -36.4588 | -36.2037 |
| Map: Arnold-cat chaos pilot | 0.100289 | -31.6886 | -33.5129 | -29.7642 |
| Map: Arnold-cat chaos pilot | 0.250155 | -33.4643 | -34.3672 | -32.525 |
| Map: Arnold-cat chaos pilot | 0.500068 | -37.3023 | -35.9736 | -36.035 |
| Map: Fibonacci / golden-angle pilot | 0.100289 | -31.5367 | -33.4608 | -29.9662 |
| Map: Fibonacci / golden-angle pilot | 0.250155 | -33.242 | -34.2216 | -32.305 |
| Map: Fibonacci / golden-angle pilot | 0.500039 | -37.5893 | -35.8254 | -35.6054 |
| Deterministic one-bounce bound | 0.100289 | -31.5105 | -33.5242 | -28.8864 |
| Deterministic one-bounce bound | 0.250304 | -33.8885 | -34.3708 | -31.1307 |
| Deterministic one-bounce bound | 0.500191 | -37.4538 | -35.5092 | -34.7047 |
| 100% CNT black | 1 | -66.2104 | -71.1965 | -62.2533 |
| 100% thin black (rho 0.02) | 1 | -48.497 | -53.3533 | -44.5984 |
| Bare | 0 | -30.4073 | -32.8185 | -27.7888 |

### 1.2 Gain over random patches at the same area, dB [MODELED] (positive = map lower return than random)

| Strategy | Area | S1 | S2 | S3 |
|---|---|---|---|---|
| Map: random MC pilot | 0.1 | 0.21072 | -0.470355 | 1.24945 |
| Map: random MC pilot | 0.25 | 0.542588 | -1.53467 | 2.38646 |
| Map: random MC pilot | 0.5 | 2.36818 | -3.49075 | 4.02062 |
| Map: logistic chaos pilot | 0.1 | 0.479254 | -0.535993 | 1.33152 |
| Map: logistic chaos pilot | 0.25 | 0.681778 | -1.80298 | 2.78699 |
| Map: logistic chaos pilot | 0.5 | 1.25857 | -3.65151 | 4.31072 |
| Map: skew-tent chaos pilot | 0.1 | 0.508681 | -0.365837 | 1.18487 |
| Map: skew-tent chaos pilot | 0.25 | 0.354335 | -1.49793 | 2.3691 |
| Map: skew-tent chaos pilot | 0.5 | 2.13675 | -2.802 | 4.00324 |
| Map: Arnold-cat chaos pilot | 0.1 | 0.473419 | -0.379922 | 1.28115 |
| Map: Arnold-cat chaos pilot | 0.25 | 0.516058 | -1.48153 | 2.62748 |
| Map: Arnold-cat chaos pilot | 0.5 | 2.0799 | -3.28724 | 3.83453 |
| Map: Fibonacci / golden-angle pilot | 0.1 | 0.32149 | -0.431968 | 1.48313 |
| Map: Fibonacci / golden-angle pilot | 0.25 | 0.293688 | -1.62708 | 2.40745 |
| Map: Fibonacci / golden-angle pilot | 0.5 | 2.36691 | -3.43541 | 3.40496 |
| Deterministic one-bounce bound | 0.1 | 0.295364 | -0.368606 | 0.40326 |
| Deterministic one-bounce bound | 0.25 | 0.940161 | -1.47785 | 1.23314 |
| Deterministic one-bounce bound | 0.5 | 2.23141 | -3.75162 | 2.50422 |

Map quality [MODELED]: share of the 60,000-ray reference leak weight that sits inside the top 25% of area picked by each map: Random patches (no map) 0.249383; Map: random MC pilot 0.388348; Map: logistic chaos pilot 0.389098; Map: skew-tent chaos pilot 0.389831; Map: Arnold-cat chaos pilot 0.385863; Map: Fibonacci / golden-angle pilot 0.394217; Deterministic one-bounce bound 0.352183. Random patches would capture 0.25 on average by construction.

### 1.3 Mass and cost [DERIVED from ASSUMED inputs]

| Coat | Area fraction | Mass, g | Cost, USD |
|---|---|---|---|
| CNT black (10 g/m2, 2000 USD/m2) | 0.1 | 0.0783136 | 15.6627 |
| CNT black (10 g/m2, 2000 USD/m2) | 0.25 | 0.195784 | 39.1568 |
| CNT black (10 g/m2, 2000 USD/m2) | 0.5 | 0.391568 | 78.3136 |
| CNT black (10 g/m2, 2000 USD/m2) | 1.0 | 0.783136 | 156.627 |
| Thin black (1 g/m2, 50 USD/m2) | 1 | 0.0783136 | 3.91568 |

Wall area is 0.0783136 m2 [DERIVED]. Coating only 25% saves 75% of the CNT mass and cost [DERIVED]; the price is the return numbers in 1.1.

### 1.4 Honest read of 1.1 to 1.3 [MODELED]

- Equal-mass test: 10% hotspot CNT (average 1 g/m2) leaves return 0.000701994 on S1, while 100% thin black (also 1 g/m2) leaves 1.41351e-05: the thin uniform coat is 49.6631 times lower [MODELED]. In this geometry thick pockets did not beat a thin full coat at equal mass.
- Why: the leak is carried by many diffuse bounces on uncoated area, so any bare patch at rho 0.5 keeps feeding the exit aperture. Return scales close to the first power of wall rho (fitted exponent 1.00819 [DERIVED] from the two full-coat points), so a thin coat would need rho above about 0.241517 [DERIVED, power-law extrapolation] before 50% hotspot CNT (0.00017421) wins.
- Fibonacci, tent, logistic, cat and random-MC pilots all reach nearly the same map quality (0.385863 to 0.394217) because the next-event score converges with 4,096 rays; chaos and golden-angle sampling showed no measurable edge over random sampling here [MODELED].
- Maps beat random patches on the scenario they were built for (S1) but lose or tie on the unexpected scenarios: see 1.2 (negative entries). A map tuned on one stray model misses scatter from sources it never sampled, and the deterministic one-bounce bound is worst on S3 at small area (it only sees single-bounce paths).

## 2. Golf-ball dimples (concave) and reverse dimples (convex bumps), 063 optics

Surface [ASSUMED]: spherical-cap dimples or bumps of diameter 0.9 x pitch, relief h/D swept 0.05 to 0.5, on three layouts of the same count (81 points [DERIVED]): smooth, square grid, Fibonacci (Vogel golden-angle phyllotaxis, same mean area per point). Surface coverage 0.635594 (grid) and 0.636009 (Fibonacci) [MODELED]. Fibonacci nearest-neighbor spacing: min 0.872256, mean 0.950054, max 0.99384 pitches; pairs closer than one dimple diameter: 1 [DERIVED] (grid: min 1, 0 pairs).
Method: deterministic ray marching over the height field with diffuse (Lambertian) walls, 6000 rays per incidence and azimuth; the effective reflectance for any wall rho is the mean of rho^n over rays that escape after n bounces [MODELED]. Specular mirrors, wave optics and polarization are not modeled; valid only when D is much larger than the wavelength.

### 2.1 Effective reflectance, CNT black wall (rho 0.00035), incidence 45 deg [MODELED]

| h/D | Grid concave | Grid convex | Fibonacci concave | Fibonacci convex | Fibonacci concave vs flat, dB |
|---|---|---|---|---|---|
| 0.05 | 0.000347667 | 0.000348017 | 0.000347638 | 0.00034793 | -0.0294044 |
| 0.1 | 0.000341778 | 0.000341282 | 0.000341894 | 0.000340816 | -0.101761 |
| 0.15 | 0.000330727 | 0.00033166 | 0.000332243 | 0.000332039 | -0.226118 |
| 0.2 | 0.000320842 | 0.000319588 | 0.000319209 | 0.000320113 | -0.399924 |
| 0.3 | 0.000288095 | 0.000292294 | 0.000292615 | 0.000289991 | -0.777721 |
| 0.4 | 0.000262257 | 0.00026249 | 0.000260594 | 0.00025934 | -1.28103 |
| 0.5 | 0.0002335 | 0.000237728 | 0.0002384 | 0.000237262 | -1.66763 |

### 2.2 Effective reflectance, bare diffuse wall (rho 0.5), all incidences [MODELED]

| h/D | Layout | Concave 0 deg | Concave 45 deg | Concave 75 deg | Convex 0 deg | Convex 45 deg | Convex 75 deg |
|---|---|---|---|---|---|---|---|
| 0.1 | grid | 0.493583 | 0.493969 | 0.493833 | 0.493922 | 0.493688 | 0.493479 |
| 0.1 | fib | 0.494125 | 0.494073 | 0.493589 | 0.493083 | 0.493312 | 0.494068 |
| 0.3 | grid | 0.453277 | 0.448998 | 0.452646 | 0.452762 | 0.452479 | 0.449054 |
| 0.3 | fib | 0.454685 | 0.452543 | 0.452773 | 0.45373 | 0.450826 | 0.451993 |
| 0.5 | grid | 0.393037 | 0.390373 | 0.394395 | 0.394368 | 0.392604 | 0.416145 |
| 0.5 | fib | 0.390713 | 0.395237 | 0.394363 | 0.393912 | 0.393113 | 0.414289 |

### 2.3 Comparison with the Christmascene CNT tile figure

Best dimpled or bumped flat CNT wall in this sweep: rho_eff 0.000232714 [MODELED] (h/D 0.5), a factor 1.50399 lower than flat CNT 0.00035 [MODELED]. The earlier Christmascene CNT tile return was 3.03171e-05 [MODELED, 063 diode run], which is 7.67599 times lower than the best dimpled flat wall here [MODELED]. Dimples help a flat black wall modestly; they do not replace the multi-bounce tile geometry.

### 2.4 Honest read [MODELED]

- Concave dimples and convex bumps of equal relief give nearly the same trapping on diffuse walls (valleys between bumps trap like dimples); differences are within 0.0017168 at 45 deg for h/D 0.3. Convex bumps lose at 75 deg and h/D 0.5 (rho_eff 0.414289 vs concave 0.394363 at rho 0.5).
- Grid versus Fibonacci made no meaningful difference to trapping (largest gap across the sweep 0.00486338 in rho_eff, rho 0.5 [MODELED]); the layout matters for coverage uniformity and grating lobes, not for ray trapping at this relief.
- Shallow dimples (h/D 0.05) do almost nothing (rho_eff 0.498271 vs flat 0.5). Only h/D at or above 0.3 gives a visible drop, and the surface area ratio rises to 1.59338 [MODELED] at h/D 0.5.

## 3. Combined 063 test: sunken parabola + diodes + reflectors + ultra-black coating + hotspot and dimple patterns 

Geometry [ASSUMED]: paraboloid floor, focal length 0.015 m, vertex depth 0.045 m, rim at z = -0.03 m, cylindrical side wall radius 0.03 m up to z = 0; entrance aperture radius 0.0259808 m [DERIVED] (set by the collar so every layer sees the same light); pinpoint absorber sphere of radius 0.001 m at the focus with absorptance 0.999868 [MODELED, 063 diode-cone run]. Mirror reflectance 0.95 specular [ASSUMED]; bare wall 0.5 diffuse [ASSUMED]; CNT wall 0.00035 [ASSUMED]; dimpled CNT wall rho_eff 0.000292615 [MODELED, section 2, Fibonacci concave h/D 0.3 at 45 deg]. Internal reflector = specular 15 deg tilted conical collar in the top 0.015 m of wall [ASSUMED]. Diode window [ASSUMED]: single-stage Faraday isolator, 38 dB reverse isolation, forward 0.891251 [MODELED, 063 diode run], acceptance half angle 2 deg, blackened housing face, fused-silica window Fresnel loss 0.0337359 per surface uncoated [DERIVED] or 0.0005 per surface with AR coat [ASSUMED]. 40000 rays per case.

Stray = Lambertian light entering the aperture out to 80 deg. Pinpoint beam = collimated light over the whole aperture with the stated divergence or tilt. Every layer adds to the one above it unless marked as a variant; L1h swaps L1's full coat for a 25% hotspot pattern picked by a Fibonacci-lattice pilot trace on the bare-wall well. Energy balance residual (all outcomes sum to 1) is at most 3.33067e-16 [DERIVED] across layers.

| Layer | Stray return out of aperture, dB | Stray into pinpoint absorber | Beam div 0.5 deg: absorbed | Tilt 2 deg: absorbed | Tilt 4 deg: absorbed | Tilt 4 deg: returned |
|---|---|---|---|---|---|---|
| L0_mirror_well_bare_walls | -3.49863 (0.446825) | 0.00352145 | 0.94991 | 0.949936 | 0.00223298 | 0.411296 |
| L1_plus_ultra_black_walls_100pct | -6.10557 (0.245156) | 0.00296598 | 0.94995 | 0.949942 | 0.00154999 | 0.217716 |
| L1h_hotspot_pattern_25pct_walls | -4.16352 (0.383396) | 0.00294122 | 0.949945 | 0.949941 | 0.00151352 | 0.346051 |
| L2_plus_concave_dimples_on_black_walls | -6.0962 (0.245686) | 0.0036622 | 0.949937 | 0.949946 | 0.000975045 | 0.219412 |
| L3_plus_internal_reflector_collar | -4.16395 (0.383358) | 0.00418632 | 0.949933 | 0.94994 | 0.00717215 | 0.386567 |
| L4_plus_black_outer_mirror_ring | -8.21953 (0.150677) | 0.00257031 | 0.455823 | 0.457221 | 0.00451839 | 0.304049 |
| L5_plus_diode_window | -34.5644 (0.000349592) | 0.00314744 | 0.403767 | 0.4061 | 0.00313264 | 0.300631 |

### 3.1 Etendue and reflection bounds [DERIVED]

- Full-capture half angle onto a sphere of radius 0.001 m under a 0.0259808 m aperture: asin(2 ra / Ra) = 4.415 deg. A perfect concentrator cannot send more of the wide stray to the absorber than 0.00611017 of it (etendue ratio 4 ra^2 / (Ra^2 sin^2 80 deg)); the simulated layers reach at most 0.00418632 of the stray at the absorber, below the bound as required.
- The diode window accepts only 0.00125584 of the stray (sin^2 2 deg / sin^2 80 deg); the rest meets the blackened face. Two uncoated fused-silica surfaces lose 0.0663338 of the pinpoint beam [DERIVED]; with AR coat 0.00099975 [ASSUMED].

### 3.2 What each layer did [MODELED]

- L0 to L1 (ultra-black walls): stray return 0.446825 to 0.245156; pinpoint beam capture unchanged at 0.94995 (mirror reflectance 0.95 limits it).
- L1h (25% hotspot pattern instead of full coat): stray return 0.383396 versus 0.245156 for full coat and 0.446825 for bare walls; 25% of the area gives 0.314518 of the full-coat improvement [MODELED].
- L2 (concave dimples on the black wall): stray return 0.245686 versus 0.245156 without dimples, a change of 0.00937378 dB [MODELED]; the wall was already absorbing, so most of the remaining return is mirror-reflected light that never touches the wall.
- L3 (specular reflector collar): stray return rose to 0.383358 from 0.245686, because a polished collar redirects light back out as well as down. Honest loss: the reflector made wide-angle rejection worse [MODELED]. Tilt-4-deg capture changed from 0.000975045 to 0.00717215.
- L4 (black outer mirror ring, r > 0.018 m): stray return fell to 0.150677 but beam capture fell from 0.949933 to 0.455823, because the mirror area that feeds the pinpoint absorber shrank. A direct trade of pinpoint power for stray rejection [MODELED].
- L5 (diode window): the stray that exits back toward the source drops to 0.000349592 (-34.5644 dB) from 0.150133, but this floor is set by the diode housing face (coat rho 0.00035), not by the 38 dB isolation; the pinpoint beam pays the forward loss, 0.403767 absorbed versus 0.455823. Light already traveling forward is not stopped by the diode (the 063 diode-run caveat stands).
- Pinpoint capture falls off between 2 deg tilt (0.949936) and 4 deg tilt (0.00223298 at L0) because paraboloid coma moves the focal spot off the 1 mm absorber; this is a lens-error limit on top of the etendue limit [MODELED].

## 4. 048/050 cooling plates and 039/042 airflow channels: dimples versus bumps

What this run can and cannot compute: no CFD was run. The figures are (a) geometric area gain from the height fields, (b) published enhancement points, (c) TPF arithmetic, and (d) roughness-style friction bounds. Fibonacci versus grid has no flow data.

### 4.1 Geometric area ratio of the textured surface (pure area, no flow change) [MODELED]

| h/D | Grid | Fibonacci | Coverage grid | Coverage Fibonacci |
|---|---|---|---|---|
| 0.05 | 1.00593 | 1.00598 | 0.635594 | 0.636009 |
| 0.1 | 1.02373 | 1.0239 | 0.635594 | 0.636009 |
| 0.15 | 1.05337 | 1.05376 | 0.635594 | 0.636009 |
| 0.2 | 1.09482 | 1.09551 | 0.635594 | 0.636009 |
| 0.3 | 1.21302 | 1.21453 | 0.635594 | 0.636009 |
| 0.4 | 1.3781 | 1.38043 | 0.635594 | 0.636009 |
| 0.5 | 1.59101 | 1.59338 | 0.635594 | 0.636009 |

Concave and convex of equal relief have the same area ratio. Even at h/D 0.5 the area gain is 1.59338, far below the published Nu/Nu0 of about 2.5, so almost all of the published enhancement comes from flow mixing, not area [DERIVED comparison].

### 4.2 Thermal performance factor TPF = (Nu/Nu0) / (f/f0)^(1/3) [DERIVED arithmetic]

| Nu/Nu0 \ f/f0 | 1.5 | 1.9 | 2.0 | 2.1 | 3.0 | 4.0 | 6.0 |
|---|---|---|---|---|---|---|---|
| 2 | 1.74716 | 1.61478 | 1.5874 | 1.56179 | 1.38672 | 1.25992 | 1.10064 |
| 2.1 | 1.83452 | 1.69551 | 1.66677 | 1.63988 | 1.45606 | 1.32292 | 1.15567 |
| 2.2 | 1.92188 | 1.77625 | 1.74614 | 1.71797 | 1.52539 | 1.38591 | 1.21071 |
| 2.5 | 2.18395 | 2.01847 | 1.98425 | 1.95224 | 1.7334 | 1.5749 | 1.3758 |

- Published dimple plus secondary-protrusion point (Nu/Nu0 2.1 to 2.2, f/f0 1.9 to 2.1): TPF 1.63988 to 1.77625 [DERIVED].
- TPF stays above 1 only while f/f0 < (Nu/Nu0)^3: break-even f/f0 is 8 at Nu/Nu0 2.0, 9.261 at 2.1, 10.648 at 2.2 and 15.625 at 2.5 [DERIVED].
- Chyu et al. found concavity pressure loss about half that of protruding turbulators. If a protruding element has twice the friction at equal Nu, the dimple TPF is 1.25992 times higher [DERIVED]. This supports the expectation that concave dimples beat convex bumps or pin-fins on TPF; the f/f0 value itself was not retrieved, so the expectation is a ratio, not a table value.

### 4.3 Friction penalty if the texture acts like roughness (upper bound) [MODELED]

Colebrook-White pipe flow with sand-grain roughness set equal to the texture depth (a pessimistic bound; real dimples shed vortices and are not sand-grain roughness).

| Dh, m | Re | ks, mm | ks/Dh | f/f0 bound |
|---|---|---|---|---|
| 0.01 | 100000 | 0.1 | 0.01 | 2.1403 |
| 0.01 | 100000 | 0.25 | 0.025 | 2.96938 |
| 0.01 | 100000 | 0.5 | 0.05 | 3.9901 |
| 0.05 | 100000 | 0.1 | 0.002 | 1.39561 |
| 0.05 | 100000 | 0.25 | 0.005 | 1.74023 |
| 0.05 | 100000 | 0.5 | 0.01 | 2.1403 |
| 0.05 | 100000 | 1 | 0.02 | 2.72525 |

Reading: dimples 0.5 mm deep in a 10 mm channel at Re 1e5 would cost at most f/f0 3.9901 if they behaved as sand roughness, against the published f/f0 of about 2 for working dimpled channels; so the published numbers sit near the roughness bound, and deeper texture on larger channels loses TPF quickly [MODELED].

## 5. 064 subsea hulls and intakes, 040 plumbing: drag crisis and skin friction

Model [MODELED]: a sphere or bluff body's Cd(Re) is a logistic step in log10 Re. Inputs: critical Re 3.5e5 smooth and 6.0e4 dimpled [PUBLISHED]; pre-crisis Cd 0.47, smooth post-crisis 0.10 plus 0.04 per decade of Re above 10^5.6, dimpled post-crisis 0.25 plus 0.01 per decade above Re 1e5 [ASSUMED plateau values, not from a source I opened]. Treat plateau heights as placeholders; the crossover Reynolds numbers are the sourced part.

| Re | Cd smooth | Cd dimpled | Dimpled / smooth |
|---|---|---|---|
| 10000 | 0.47 | 0.469987 | 0.999972 |
| 30000 | 0.47 | 0.465008 | 0.989379 |
| 50000 | 0.47 | 0.410389 | 0.873168 |
| 60000 | 0.47 | 0.36 | 0.765958 |
| 100000 | 0.469993 | 0.262935 | 0.559444 |
| 200000 | 0.467157 | 0.253325 | 0.542269 |
| 300000 | 0.393157 | 0.254806 | 0.648103 |
| 350000 | 0.285 | 0.255456 | 0.896335 |
| 500000 | 0.119767 | 0.256992 | 2.14576 |
| 1e+06 | 0.116039 | 0.26 | 2.24063 |
| 1e+07 | 0.156 | 0.27 | 1.73077 |

- Window where dimples win: Re from about 6e4 to 3.5e5. Above the smooth-sphere crisis the dimpled body is 2.14576 times worse at Re 5e5 and 1.73077 times worse at Re 1e7 [MODELED, plateau values ASSUMED]. At Re 3e4 or below there is no difference.
- A 0.3 m bluff cylinder-or-sphere-class intake or sensor pod in seawater (nu 1.19e-6 m2/s [PUBLISHED, approximate, 15 C]) sits at Re 50420.2 at 0.2 m/s and 302521 at 1.2 m/s [DERIVED], inside the window; at 3 m/s it is at Re 756303 [DERIVED], past it.

Drag per frontal-area unit (0.5 rho U^2 Cd, rho 1025 kg/m3) [MODELED]: U 0.2 m/s: smooth 9.635 Pa, dimpled 8.37209 Pa; U 0.5 m/s: smooth 60.2121 Pa, dimpled 32.6501 Pa; U 1 m/s: smooth 230.505 Pa, dimpled 130.229 Pa; U 1.2 m/s: smooth 286.814 Pa, dimpled 188.072 Pa; U 3 m/s: smooth 514.719 Pa, dimpled 1193.66 Pa.

### 5.1 Streamlined hulls and pipes: skin-friction penalty [MODELED]

ITTC-57 line Cf0 = 0.075 / (log10 Re - 2)^2 and Bowden-Davison roughness allowance dCf = (105 (ks/L)^(1/3) - 0.64) x 1e-3 [PUBLISHED formulas], with ks set equal to the texture depth (upper bound).

| L, m | U, m/s | Re | Cf0 | ks, mm | dCf | Penalty vs Cf0 |
|---|---|---|---|---|---|---|
| 100 | 5 | 4.20168e+08 | 0.00170961 | 0.1 | 0.00041 | 0.239821 |
| 100 | 5 | 4.20168e+08 | 0.00170961 | 0.25 | 0.000785069 | 0.45921 |
| 100 | 5 | 4.20168e+08 | 0.00170961 | 0.5 | 0.00115547 | 0.675872 |
| 100 | 5 | 4.20168e+08 | 0.00170961 | 1 | 0.00162216 | 0.948848 |
| 10 | 2.5 | 2.10084e+07 | 0.00264757 | 0.1 | 0.00162216 | 0.612696 |
| 10 | 2.5 | 2.10084e+07 | 0.00264757 | 0.25 | 0.00243022 | 0.917905 |
| 10 | 2.5 | 2.10084e+07 | 0.00264757 | 0.5 | 0.00322823 | 1.21932 |
| 10 | 2.5 | 2.10084e+07 | 0.00264757 | 1 | 0.00423367 | 1.59908 |

Reading: on an already streamlined high-Re hull there is no bluff-body separation to delay, so texture deep enough to matter at the sphere scale costs 24% or more extra skin friction at 100 m length and 61% or more at 10 m length in this bound. Dimples on hulls and straight pipes are a loss in this model; on bluff intakes, fairings behind struts and sensor pods in the 6e4 to 3.5e5 window they can cut drag. The pipe friction bounds in 4.3 apply to 040 plumbing the same way.

## 6. 051 acoustic and vibration surfaces: concave cavity versus convex diffuser

Method [MODELED]: Kirchhoff far field in the x-z plane from a rigid patch (the same 9 x 9 pitch height fields), normal incidence, 33 receivers from -80 to +80 deg; diffusion coefficient d = ((sum I)^2 - sum I^2) / ((n-1) sum I^2) (ISO 17497-2 form). kD = k x dimple diameter; for D = 20 mm in air (343 m/s [PUBLISHED standard value]) kD of 0.5, 1, 2, 4, 8 is about 1.37, 2.73, 5.47, 10.9 and 21.9 kHz [DERIVED].

| kD | Smooth d | Grid h/D 0.3 d | Fibonacci h/D 0.3 d | Specular change h/D 0.3, dB | Grid peak off-specular vs smooth specular, dB | Fibonacci peak off-specular, dB |
|---|---|---|---|---|---|---|
| 0.5 | 0.447718 | 0.447969 | 0.447978 | -0.0413024 | -0.490592 | -0.490161 |
| 1 | 0.223422 | 0.224819 | 0.224968 | -0.165316 | -2.02911 | -2.02791 |
| 2 | 0.0989835 | 0.104047 | 0.103541 | -0.662552 | -9.64934 | -9.66161 |
| 4 | 0.0282677 | 0.0392326 | 0.037919 | -2.6341 | -13.7853 | -13.2705 |
| 8 | 0.00790086 | 0.0691217 | 0.0356419 | -6.19202 | -12.056 | -23.6214 |

- Exact symmetry [DERIVED]: for a rigid surface at normal incidence, flipping a dimple into a bump of equal height conjugates the Kirchhoff phase, which mirrors the pattern in angle. Diffusion coefficient and specular change are identical for concave and convex in this model (they match to all printed digits in results/sim_C_dimples.json). Any concave-versus-convex difference comes from multiple scattering, shadowing and cavity resonance that the model leaves out.
- Below kD 2 the surface is acoustically smooth (d within 0.01 of smooth, specular change under 0.7 dB at h/D 0.3). The first real specular reduction is at kD 4 (-2.6341 dB) and kD 8 (-6.19202 dB) for h/D 0.3 [MODELED].
- At kD 8 the square grid scores a higher d (0.0691217) than Fibonacci (0.0356419) in this single-plane receiver set, because the grid puts energy into discrete grating lobes that land on receivers; the peak off-specular level is -12.056 dB for the grid and -23.6214 dB for Fibonacci relative to the smooth specular peak. A lower peak means the energy is spread rather than concentrated; the diffusion coefficient alone does not capture that [MODELED].
- Rigid dimples do not absorb. The Helmholtz or cavity idea needs a lossy neck or porous fill to remove energy; this model has none, so it does not test absorption. The Kirchhoff method also loses accuracy for deep cavities (h/D 0.3 and up at kD 4 and up).

## 7. 064 ballast flood, seawater battery flush, staged canal-lock compartments and Venturi staging

### 7.1 Energy per 1 m3 flooded at 100 m [DERIVED unless marked]

- Gauge head: rho g h = 1025 x 9.80665 x 100 = 1.00518e+06 Pa [DERIVED] (rho 1025 kg/m3 [ASSUMED]). Ambient absolute pressure 1.10651e+06 Pa. If the tank interior is held at 1 atm (vented to a 1 atm reservoir or gas bag), the pressure step across the flooding valve is exactly the gauge head, so the ideal work per m3 is 1.00518e+06 J [DERIVED] (the 1.005 MJ/m3 figure, now with the exact value).
- Turbine or ram mechanical recovery at assumed efficiencies [MODELED]: 0.6 gives 603109 J, 0.8 gives 804145 J, 0.9 gives 904663 J.
- Sealed tank with trapped 1 atm air (no vent), isothermal fill [DERIVED]: water in 0.908428 m3, ideal turbine work 762951 J, with 242231 J left stored as compressed air. Adiabatic (gamma 1.4) fill: water in 0.818698 m3, ideal turbine work 657679 J. A sealed tank harvests less than the vented case because the air takes back part of the head.
- Seawater or sea-salt battery flush [ASSUMED 50 kPa across the electrolyte channels]: pushing 1 m3 through costs 50000 J, which is 0.0497423 of the head [DERIVED]; the other 955182 J is either throttled or caught by a turbine in series.
- Cycle limit [DERIVED]: harvesting happens once per flood. Expelling 1 m3 against the same head with an ideal pump costs 1.00518e+06 J (>= the harvest, equal only at 100% efficiency in both directions). Blowing it out with 1 atm-sourced gas compressed isothermally to ambient costs 2.64525e+06 J, which is 2.63161 times the pump bound. Round trip with turbine 0.6 and pump 0.7 nets 832865 J input per m3 [MODELED]; at turbine 0.8 it nets 631828 J. So the harvest is not a source of net energy, only a way to avoid throwing the head away.

### 7.2 Staged interlocking canal-lock compartments  [DERIVED]

n equal pressure steps in series; velocity from v = Cd sqrt(2 dP / rho) with Cd 0.97 [ASSUMED]. Cavitation number sigma = (p_downstream - p_vapor) / dP for the first stage, vapor pressure 1706 Pa [ASSUMED].

| Stages n | Stage dP, Pa | Jet velocity, m/s | sigma (first stage) | Peak pump head per stage, Pa | Total throttled loss if no energy is recovered, J |
|---|---|---|---|---|---|
| 1 | 1.00518e+06 | 42.9583 | 1.09911 | 1.00518e+06 | 1.00518e+06 |
| 2 | 502591 | 30.3761 | 1.19821 | 502591 | 1.00518e+06 |
| 3 | 335061 | 24.802 | 1.29732 | 335061 | 1.00518e+06 |
| 4 | 251295 | 21.4791 | 1.39642 | 251295 | 1.00518e+06 |
| 6 | 167530 | 17.5377 | 1.59463 | 167530 | 1.00518e+06 |
| 8 | 125648 | 15.1881 | 1.79284 | 125648 | 1.00518e+06 |
| 10 | 100518 | 13.5846 | 1.99105 | 100518 | 1.00518e+06 |
| 12 | 83765.1 | 12.401 | 2.18927 | 83765.1 | 1.00518e+06 |
| 16 | 62823.9 | 10.7396 | 2.58569 | 62823.9 | 1.00518e+06 |

- Staging does not reduce the total dissipated energy for one fixed drop: n steps of dP/n dissipate the same 1.00518e+06 J [DERIVED]. What staging changes is the peak: valve and pump head per stage falls as 1/n, jet velocity as 1/sqrt(n), and sigma rises from 1.09911 (a cavitating jet) to above 1.5 [ASSUMED threshold] at n = 6 [DERIVED].
- Energy is saved only when stages exchange work, as simultaneously flooding and draining chambers do in an isobaric pressure exchanger. Electric input to expel 1 m3 while another chamber floods, with booster pump efficiency 0.7 [ASSUMED]: exchanger efficiency 0.80 gives 287195 J, 0.90 gives 143597 J, 0.95 gives 71798.7 J, 0.98 gives 28719.5 J [MODELED, exchanger efficiencies are swept inputs]. Net expulsion of a volume that is not matched by a flood still costs rho g h per m3.

### 7.3 Venturi (jet-pump) eductor model [MODELED]

Constant-pressure mixing with throat momentum balance, nozzle velocity coefficient 0.97, throat loss coefficient 0.1, diffuser recovery 0.85 [ASSUMED]. R = nozzle area / throat area; M = entrained flow / motive flow; H = (P_discharge - P_suction) / (P_motive - P_suction); efficiency = M H / (1 - H).

| R | Shutoff head ratio H0 | Max efficiency | M at max | H at max |
|---|---|---|---|---|
| 0.05 | 0.0911497 | 0.139011 | 1.46154 | 0.0868523 |
| 0.1 | 0.176419 | 0.247265 | 1.28571 | 0.161297 |
| 0.15 | 0.255807 | 0.330574 | 1.13333 | 0.225816 |
| 0.2 | 0.329315 | 0.393282 | 1 | 0.28227 |
| 0.25 | 0.396942 | 0.438698 | 0.882353 | 0.332082 |
| 0.3 | 0.458689 | 0.46938 | 0.777778 | 0.37636 |
| 0.4 | 0.56454 | 0.494156 | 0.6 | 0.451632 |
| 0.5 | 0.646869 | 0.479231 | 0.454545 | 0.513218 |
| 0.6 | 0.705675 | 0.432141 | 0.333333 | 0.56454 |

- Best model efficiency 0.494156 at R = 0.4 [MODELED]. The earlier vortex and fluidic run quoted a maximum jet efficiency of 0.363065 [MODELED, earlier run]. The two differ because this model's loss coefficients are picked inputs; use 0.363065 as the conservative planning number until a jet pump is measured. A lossless bound for the same momentum model is 0.944591 [DERIVED].
- Zero moving parts: the motive stream is the sea itself, the entrained stream comes from the lower-pressure chamber, and no electric pump is involved in the eductor.

### 7.4 Valved seawater intake at 100 m that self-starts the Venturi  [MODELED]

Setup [ASSUMED]: intake port with a spring check valve cracking at 5000 Pa; motive nozzle diameter 0.02 m; suction chamber vented to a 1 atm gas bag at 1 atm (holds P_suction at 101325 Pa); receiving chamber 1 m3 sealed, air at 1 atm compressing as water arrives. Phase 1 is the eductor (motive plus entrained water) until entrainment shuts off at P_discharge max; phase 2 is direct inflow through the same valve until the check valve closes (chamber pressure within 5000 Pa of ambient).

- Nozzle velocity v = Cd sqrt(2 dP / rho) = 0.97 x sqrt(2 x 1.00518e+06 / 1025) = 42.9583 m/s [DERIVED] with dP = ambient minus 1 atm suction chamber. Motive flow through a 0.02 m nozzle: 0.0134957 m3/s [DERIVED]. Dynamic head 945775 Pa [DERIVED].
- Suction pressure drop: the static pressure falls from ambient by the full 1.00518e+06 Pa across the nozzle (to the 1 atm suction level) [DERIVED]. Electric primer power: 0 W [DERIVED]; the valve opens on its own whenever ambient exceeds the chamber pressure by more than the crack pressure.
- Honest cavitation limit [DERIVED]: jet cavitation number at a 1 atm suction level is 0.105331, far below 1, so a single-stage jet from 100 m into a 1 atm chamber runs with a cavitating shear layer and the jet-pump numbers below are optimistic for it. Staging (7.2) is how the sigma is raised.

| R | Fill | P_discharge max, bar gauge | Phase 1 time, s | Entrained, m3 | Motive, m3 | Phase 2 time, s | Time to valve close, s | t50, s | t90, s | t99, s |
|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | adiabatic_1.4 | 2.57133 | 21.1866 | 0.30851 | 0.285929 | 28.0364 | 49.223 | 32.9236 | 44.6335 | 48.7033 |
| 0.15 | isothermal | 2.57133 | 25.4467 | 0.373908 | 0.343423 | 23.0673 | 48.514 | 36.1105 | 45.2305 | 48.1458 |
| 0.25 | adiabatic_1.4 | 3.98999 | 27.4097 | 0.310477 | 0.369915 | 20.3045 | 47.7142 | 31.4147 | 43.1246 | 47.1945 |
| 0.25 | isothermal | 3.98999 | 31.9565 | 0.366205 | 0.431276 | 15.8632 | 47.8197 | 35.4162 | 44.5361 | 47.4514 |
| 0.3 | adiabatic_1.4 | 4.61066 | 30.0529 | 0.300418 | 0.405586 | 17.7969 | 47.8498 | 31.5504 | 43.2603 | 47.3301 |
| 0.3 | isothermal | 4.61066 | 34.7175 | 0.351294 | 0.468538 | 13.6753 | 48.3928 | 35.9893 | 45.1092 | 48.0246 |
| 0.4 | adiabatic_1.4 | 5.67465 | 34.8569 | 0.26981 | 0.47042 | 14.1725 | 49.0293 | 33.5293 | 44.4398 | 48.5096 |
| 0.4 | isothermal | 5.67465 | 39.7747 | 0.311706 | 0.536789 | 10.6412 | 50.4159 | 38.6751 | 47.1323 | 50.0477 |

t50, t90 and t99 are the times for the chamber to reach 50%, 90% and 99% of the gauge head. Total water in at valve close: 0.908012 m3 isothermal or 0.818111 m3 adiabatic [DERIVED].

### 7.5 Cascade and the expel-to-sea limit [MODELED]

Chain of eductors, each sucking from the previous chamber with the sea as motive. Each stage closes only a fraction H of the remaining gap to ambient, so the gap shrinks by (1 - H) per stage and never reaches zero at nonzero entrainment.

| Case | H per stage | Gap left after n = 1, 2, 3, 4, 6, 8 stages |
|---|---|---|
| R=0.25, M=0.25 | 0.365395 | 0.634605, 0.402723, 0.25557, 0.162186, 0.0653162, 0.0263043 |
| R=0.25, M=0.5 | 0.344262 | 0.655738, 0.429993, 0.281963, 0.184894, 0.079503, 0.0341857 |
| R=0.25, M=1 | not reachable (above M*) | - |
| R=0.3, M=0.25 | 0.414269 | 0.585731, 0.343081, 0.200953, 0.117704, 0.0403821, 0.0138543 |
| R=0.3, M=0.5 | 0.386861 | 0.613139, 0.375939, 0.230503, 0.14133, 0.0531316, 0.0199743 |
| R=0.3, M=1 | not reachable (above M*) | - |

- R=0.25, shutoff: at zero entrained flow it takes 10 stages to close 99% of the gauge head (H0 0.396942) [DERIVED].
- R=0.3, shutoff: at zero entrained flow it takes 8 stages to close 99% of the gauge head (H0 0.458689) [DERIVED].

- The sea cannot be the motive stream for expelling water to the sea at the same depth: a jet pump needs motive pressure above its discharge pressure, and discharge to the sea equals the motive pressure, so M = 0 [DERIVED]. The best shutoff head ratio in the table is 0.705675, so the eductor chain lifts water only part way up the ladder. The last part of the lift to ambient needs a pump, a stored high-pressure gas source, or a motive stream taken from a deeper intake [MODELED].
- Conservation [DERIVED]: the net P dV work to expel 1 m3 against the gauge head stays bounded below by 1.00518e+06 J; Venturi mixing losses (efficiency below 1) and the check-valve crack pressure add to it. Staged chambers and eductors move the energy between a flooding chamber and a draining chamber; they do not create it. The 'less power' gain is the share of the lift done by the sea's own head and by exchange between chambers, as in 7.2 and 7.4.

### 7.6 Staggered angled-tooth / partial-baffle narrowed Venturi letdown , intake shapes  and graduated sizes 

Setup: the 1.00518e+06 Pa gauge head is split across N equal staggered teeth (partial baffles that do not reach wall to wall), N = 1, 2, 4, 6, 8, 12. Two tooth styles: smooth multi-stage converging-diverging stages (stage loss zeta 0.15 [ASSUMED], recovery share 0.6 [ASSUMED]) and sharp staggered labyrinth teeth (stage loss zeta 1.5 [ASSUMED], recovery share 0.2 for a square tooth [ASSUMED]). Throat velocity coefficient 0.97 [ASSUMED]. Tooth angle to the flow axis 0, 15, 30, 45 deg with recovery multipliers 1, 1.1, 1.25, 1.15 [ASSUMED]; 30 deg is the picked best angle. All loss and recovery coefficients are picked inputs, not measured.

#### 7.6.1 Cavitation number at the worst point [MODELED]

Worst point: the last gap, which discharges into the receiving chamber while that chamber is near 1 atm. sigma = (p_min - p_vapor) / (0.5 rho v_throat^2), with p_min taken as the stage downstream pressure (1 atm at the start). Single-stage reference 0.105331 [DERIVED].

| N teeth | Stage drop, Pa | Throat velocity, m/s | sigma (throat at stage exit pressure) | sigma, valve form (P0 - pv) / stage drop | Smooth: static rise after throat, Pa | Labyrinth square tooth: rise after gap, Pa | Labyrinth 30 deg: rise after gap, Pa |
|---|---|---|---|---|---|---|---|
| 1 | 1.00518e+06 | 42.9583 | 0.105331 | 0.0991055 | 567465 | 189155 | 236444 |
| 2 | 502591 | 30.3761 | 0.210661 | 0.198211 | 283733 | 94577.5 | 118222 |
| 4 | 251295 | 21.4791 | 0.421322 | 0.396422 | 141866 | 47288.8 | 59111 |
| 6 | 167530 | 17.5377 | 0.631983 | 0.594633 | 94577.5 | 31525.8 | 39407.3 |
| 8 | 125648 | 15.1881 | 0.842644 | 0.792844 | 70933.2 | 23644.4 | 29555.5 |
| 12 | 83765.1 | 12.401 | 1.26397 | 1.18927 | 47288.8 | 15762.9 | 19703.7 |

- sigma rises in proportion to N: 0.105331 at N = 1, 0.842644 at N = 8, 1.26397 at N = 12 [MODELED]. It passes 1.0 at N = 10 and 1.5 at N = 15 [DERIVED]. So 12 teeth clears 1.0 but not 1.5; 15 teeth would be needed for 1.5.
- In this model sigma depends on the stage drop and the downstream pressure, not on the tooth style, because the throat or vena contracta is taken to reach the stage downstream pressure. The tooth style changes the pressure recovered after the gap, the loss and the flow, which are in 7.6.2 and 7.6.3. A sharp lip can also pull the local pressure below the downstream pressure; that dip is not resolved here and is listed as a leftover.
- The margin holds only while the receiving chamber is near 1 atm. As the chamber fills and its pressure rises, the last stage drop shrinks and sigma rises further.

#### 7.6.2 Runtime: narrowed staggered paths [MODELED]

Baseline single 0.02 m nozzle, Cd 0.97: entrainment phase 34.7175 s isothermal, 30.0529 s adiabatic; time to valve close 48.3928 s isothermal [MODELED, section 7.4]. Time scales as 1 / flow ratio, because the pressure history does not change when only the conductance changes. Flow ratio = (d/d0)^2 x sqrt(K1 / (N zeta + K1)), K1 = 1 / Cv^2.

| Style | N | d/d0 | Flow ratio | Entrainment phase, s isothermal | Entrainment phase, s adiabatic | Time to valve close, s isothermal | Extension factor |
|---|---|---|---|---|---|---|---|
| smooth | 1 | 1 | 0.93612 | 37.0865 | 32.1037 | 51.6951 | 1.06824 |
| smooth | 1 | 0.5 | 0.23403 | 148.346 | 128.415 | 206.78 | 4.27296 |
| smooth | 1 | 0.25 | 0.0585075 | 593.385 | 513.659 | 827.121 | 17.0918 |
| smooth | 2 | 1 | 0.883101 | 39.3131 | 34.0311 | 54.7987 | 1.13237 |
| smooth | 2 | 0.5 | 0.220775 | 157.252 | 136.124 | 219.195 | 4.52949 |
| smooth | 2 | 0.25 | 0.0551938 | 629.01 | 544.497 | 876.779 | 18.118 |
| smooth | 4 | 1 | 0.799478 | 43.4251 | 37.5906 | 60.5305 | 1.25082 |
| smooth | 4 | 0.5 | 0.19987 | 173.701 | 150.362 | 242.122 | 5.00326 |
| smooth | 4 | 0.25 | 0.0499674 | 694.802 | 601.45 | 968.487 | 20.0131 |
| smooth | 6 | 1 | 0.735849 | 47.1801 | 40.8411 | 65.7645 | 1.35897 |
| smooth | 6 | 0.5 | 0.183962 | 188.72 | 163.364 | 263.058 | 5.4359 |
| smooth | 6 | 0.25 | 0.0459906 | 754.882 | 653.457 | 1052.23 | 21.7436 |
| smooth | 8 | 1 | 0.685337 | 50.6575 | 43.8513 | 70.6117 | 1.45914 |
| smooth | 8 | 0.5 | 0.171334 | 202.63 | 175.405 | 282.447 | 5.83655 |
| smooth | 8 | 0.25 | 0.0428335 | 810.52 | 701.62 | 1129.79 | 23.3462 |
| smooth | 12 | 1 | 0.609301 | 56.9792 | 49.3235 | 79.4234 | 1.64123 |
| smooth | 12 | 0.5 | 0.152325 | 227.917 | 197.294 | 317.694 | 6.5649 |
| smooth | 12 | 0.25 | 0.0380813 | 911.666 | 789.177 | 1270.78 | 26.2596 |
| labyrinth | 1 | 1 | 0.643976 | 53.9111 | 46.6677 | 75.1468 | 1.55285 |
| labyrinth | 1 | 0.5 | 0.160994 | 215.644 | 186.671 | 300.587 | 6.21141 |
| labyrinth | 1 | 0.25 | 0.0402485 | 862.577 | 746.683 | 1202.35 | 24.8456 |
| labyrinth | 2 | 1 | 0.511464 | 67.8786 | 58.7586 | 94.6162 | 1.95517 |
| labyrinth | 2 | 0.5 | 0.127866 | 271.514 | 235.034 | 378.465 | 7.82069 |
| labyrinth | 2 | 0.25 | 0.0319665 | 1086.06 | 940.137 | 1513.86 | 31.2828 |
| labyrinth | 4 | 1 | 0.387918 | 89.497 | 77.4723 | 124.75 | 2.57787 |
| labyrinth | 4 | 0.5 | 0.0969794 | 357.988 | 309.889 | 499.001 | 10.3115 |
| labyrinth | 4 | 0.25 | 0.0242448 | 1431.95 | 1239.56 | 1996 | 41.2459 |
| labyrinth | 6 | 1 | 0.324989 | 106.827 | 92.4735 | 148.906 | 3.07703 |
| labyrinth | 6 | 0.5 | 0.0812472 | 427.306 | 369.894 | 595.624 | 12.3081 |
| labyrinth | 6 | 0.25 | 0.0203118 | 1709.22 | 1479.58 | 2382.49 | 49.2324 |
| labyrinth | 8 | 1 | 0.28524 | 121.713 | 105.36 | 169.657 | 3.50582 |
| labyrinth | 8 | 0.5 | 0.0713099 | 486.853 | 421.44 | 678.626 | 14.0233 |
| labyrinth | 8 | 0.25 | 0.0178275 | 1947.41 | 1685.76 | 2714.5 | 56.0932 |
| labyrinth | 12 | 1 | 0.236121 | 147.032 | 127.277 | 204.949 | 4.23512 |
| labyrinth | 12 | 0.5 | 0.0590303 | 588.13 | 509.11 | 819.796 | 16.9405 |
| labyrinth | 12 | 0.25 | 0.0147576 | 2352.52 | 2036.44 | 3279.18 | 67.7618 |

- More teeth and narrower throats both stretch the entrainment phase past the baseline 30.0529 to 34.7175 s. Example: 12 sharp teeth at full diameter give 147.032 s isothermal (extension 4.23512); at half diameter 588.13 s (extension 16.9405) [MODELED].
- Longer runtime is a slower fill, not more harvested energy: the energy per m3 stays bounded by the head (section 7.1). Narrowing also raises the risk of clogging by debris or marine growth, which is not modeled.

#### 7.6.3 Pressure recovery and entrainment tradeoff [MODELED]

| Style | N | Static pressure rise after throat, Pa | Rise / stage drop | Effective motive velocity coefficient | Jet-pump max efficiency | M at max efficiency |
|---|---|---|---|---|---|---|
| smooth | 1 | 567465 | 0.56454 | 0.908036 | 0.382759 | 0.777778 |
| smooth | 2 | 283733 | 0.56454 | 0.856608 | 0.323128 | 0.777778 |
| smooth | 4 | 141866 | 0.56454 | 0.775494 | 0.246364 | 0.777778 |
| smooth | 6 | 94577.5 | 0.56454 | 0.713774 | 0.199071 | 0.777778 |
| smooth | 8 | 70933.2 | 0.56454 | 0.664777 | 0.167012 | 0.777778 |
| smooth | 12 | 47288.8 | 0.56454 | 0.591022 | 0.126324 | 0.777778 |
| labyrinth | 1 | 189155 | 0.18818 | 0.624657 | 0.143846 | 0.777778 |
| labyrinth | 2 | 94577.5 | 0.18818 | 0.49612 | 0.0849378 | 0.777778 |
| labyrinth | 4 | 47288.8 | 0.18818 | 0.37628 | 0.0466937 | 0.777778 |
| labyrinth | 6 | 31525.8 | 0.18818 | 0.315239 | 0.0321967 | 0.777778 |
| labyrinth | 8 | 23644.4 | 0.18818 | 0.276682 | 0.0245689 | 0.777778 |
| labyrinth | 12 | 15762.9 | 0.18818 | 0.229037 | 0.0166701 | 0.777778 |

- Baseline single nozzle jet-pump max efficiency 0.46938 [MODELED, section 7.3].
- Angled converging-diverging teeth recover static pressure after each throat: the smooth stage recovers 0.56454 of the stage drop, the square labyrinth tooth 0.18818, and the 30 deg tooth more than the square one (see 7.6.1 columns) [MODELED]. This is a local static pressure rise.
- Honest limit: staggered teeth cannot raise the total stagnation pressure above the inlet. Inlet stagnation pressure 1.10651e+06 Pa, exit stagnation pressure 101325 Pa [DERIVED]; the whole 1.00518e+06 Pa head is converted or dissipated, never created.
- Tradeoff against entrainment: if the letdown sits in the motive path of the jet pump, extra stage losses lower the effective motive velocity coefficient, and the jet-pump efficiency falls. Smooth stages keep more of it than sharp labyrinth teeth: at N = 12, smooth 0.126324 versus labyrinth 0.0166701 [MODELED]. The entrainment ratio M at the maximum stays 0.777778 because it is set by the area ratio, while the head ratio and efficiency fall.
- So the safety and runtime gains of staggered teeth and narrowed paths are paid for with lower motive velocity and lower jet-pump efficiency when the teeth are in the motive path. Putting the letdown in the suction or discharge path instead changes where the loss falls; that layout is not modeled.

#### 7.6.4 Intake shape  [MODELED]

| Intake | Cd | Cc | Flow, m3/s | Flow / baseline | Vena-contracta velocity, m/s | sigma at vena contracta | Entrainment phase, s isothermal |
|---|---|---|---|---|---|---|---|
| smooth_bellmouth | 0.98 | 0.99 | 0.0136349 | 1.01031 | 43.8396 | 0.101138 | 34.3632 |
| tapered_cone | 0.85 | 0.9 | 0.0118262 | 0.876289 | 41.8265 | 0.111108 | 39.6187 |
| sharp_edged_orifice | 0.61 | 0.62 | 0.00848702 | 0.628866 | 43.5726 | 0.102381 | 55.2064 |

- The bellmouth passes the most flow (Cd 0.98) and the sharp-edged orifice the least (Cd 0.61), so the sharp orifice stretches the entrainment phase to 55.2064 s isothermal [MODELED].
- sigma at the vena contracta is nearly the same for all three (0.101138, 0.111108, 0.102381) because the vena-contracta velocity is close to Cv sqrt(2 dP / rho) in each case; the shape changes how much flow passes, not the peak velocity much [MODELED]. The bellmouth benefit modeled here is that the flow stays attached, so there is no separated lip region; a local lip pressure dip below the downstream pressure for the sharp edge is not resolved by this one-dimensional model and is a leftover.

#### 7.6.5 Graduated intake diameters and graduated compartment volumes  [MODELED]

Dynamic chain of N sealed interlocking compartments, total volume 1 m3, each starting with air at 1 atm, sea intake Cd 0.97, bellmouth Cc 0.99. Volume grading: equal; increasing (small high-head starter first, weights 1..N); decreasing (large first). Intake grading: equal; small first and wider later (area ratios 1, 1.5, ...); large first and narrower later. Time is when the last compartment reaches 99% of the gauge head.

| N | Volumes | Intakes | Fill | t99 last compartment, s | Worst sigma | Min sigma by intake (sea intake first) | Max stage dP, Pa (sea intake first) |
|---|---|---|---|---|---|---|---|
| 4 | decreasing_large_to_small | equal | adiabatic_1.4 | 86.694 | 0.103234 | 0.103234, 0.58616, 1.68592, 13.4223 | 1.00518e+06, 367531, 143012, 18292.6 |
| 4 | decreasing_large_to_small | equal | isothermal | 93.3627 | 0.103234 | 0.103234, 0.498095, 1.35134, 10.1404 | 1.00518e+06, 399416, 171439, 23602.4 |
| 4 | decreasing_large_to_small | large_first_narrower_later | adiabatic_1.4 | 39.8348 | 0.103234 | 0.103234, 0.450373, 0.807941, 2.29071 | 1.00518e+06, 469706, 308717, 127317 |
| 4 | decreasing_large_to_small | large_first_narrower_later | isothermal | 43.1543 | 0.103234 | 0.103234, 0.373409, 0.643383, 1.60819 | 1.00518e+06, 511226, 357922, 176391 |
| 4 | decreasing_large_to_small | small_first_wider_later | adiabatic_1.4 | 76.9131 | 0.103234 | 0.103234, 1.03762, 6.03206, 82.844 | 1.00518e+06, 199196, 34795.2, 10407 |
| 4 | decreasing_large_to_small | small_first_wider_later | isothermal | 82.2481 | 0.103234 | 0.103234, 0.919196, 5.0294, 60.9586 | 1.00518e+06, 218234, 41059.9, 15200.2 |
| 4 | equal | equal | adiabatic_1.4 | 99.7351 | 0.103234 | 0.103234, 0.476237, 0.913451, 2.74606 | 1.00518e+06, 405020, 230074, 81840 |
| 4 | equal | equal | isothermal | 106.997 | 0.103234 | 0.103234, 0.411548, 0.787655, 2.20293 | 1.00518e+06, 430020, 250546, 98721 |
| 4 | equal | large_first_narrower_later | adiabatic_1.4 | 51.2161 | 0.103234 | 0.103234, 0.369648, 0.526357, 0.685884 | 1.00518e+06, 509684, 394238, 339807 |
| 4 | equal | large_first_narrower_later | isothermal | 55.5434 | 0.103234 | 0.103234, 0.312872, 0.438974, 0.534916 | 1.00518e+06, 542017, 429659, 397145 |
| 4 | equal | small_first_wider_later | adiabatic_1.4 | 83.1373 | 0.103234 | 0.103234, 0.792895, 2.42183, 13.5989 | 1.00518e+06, 241343, 79334.3, 14112.5 |
| 4 | equal | small_first_wider_later | isothermal | 88.1759 | 0.103234 | 0.103234, 0.717618, 2.12094, 11.5043 | 1.00518e+06, 252749, 87784, 19080.2 |
| 4 | increasing_small_to_large | equal | adiabatic_1.4 | 114.406 | 0.103234 | 0.103234, 0.341662, 0.667307, 1.59893 | 1.00518e+06, 453722, 269400, 125881 |
| 4 | increasing_small_to_large | equal | isothermal | 122.409 | 0.103234 | 0.103234, 0.306212, 0.595764, 1.36766 | 1.00518e+06, 468342, 283348, 143030 |
| 4 | increasing_small_to_large | large_first_narrower_later | adiabatic_1.4 | 63.9609 | 0.103234 | 0.103234, 0.264986, 0.395734, 0.487066 | 1.00518e+06, 564753, 443853, 411354 |
| 4 | increasing_small_to_large | large_first_narrower_later | isothermal | 68.9995 | 0.103234 | 0.103234, 0.236289, 0.342257, 0.399423 | 1.00518e+06, 581220, 467919, 453331 |
| 4 | increasing_small_to_large | small_first_wider_later | adiabatic_1.4 | 88.9169 | 0.103234 | 0.103234, 0.581729, 1.53607, 6.25457 | 1.00518e+06, 271748, 109660, 27299 |
| 4 | increasing_small_to_large | small_first_wider_later | isothermal | 94.5483 | 0.103234 | 0.103234, 0.536675, 1.42578, 5.59865 | 1.00518e+06, 279163, 115073, 29999.6 |
| 6 | decreasing_large_to_small | equal | adiabatic_1.4 | 96.4748 | 0.103234 | 0.103234, 0.533112, 1.05766, 2.17264, 7.23044, 63.1001 | 1.00518e+06, 386006, 215471, 110731, 33446.5, 11385.4 |
| 6 | decreasing_large_to_small | equal | isothermal | 104.181 | 0.103234 | 0.103234, 0.457262, 0.906023, 1.75656, 5.41811, 46.4168 | 1.00518e+06, 413927, 235308, 131283, 43382.4, 17979.1 |
| 6 | decreasing_large_to_small | large_first_narrower_later | adiabatic_1.4 | 33.3227 | 0.103234 | 0.103234, 0.44795, 0.746867, 1.07915, 1.70495, 5.37169 | 1.00518e+06, 454834, 305639, 233471, 163321, 55187.3 |
| 6 | decreasing_large_to_small | large_first_narrower_later | isothermal | 36.2442 | 0.103234 | 0.103234, 0.377069, 0.623571, 0.867128, 1.25319, 3.47882 | 1.00518e+06, 489875, 337638, 267803, 209002, 84022.7 |
| 6 | decreasing_large_to_small | small_first_wider_later | adiabatic_1.4 | 78.6915 | 0.103234 | 0.103234, 0.878003, 2.70053, 10.2499, 14.9305, 22.2969 | 1.00518e+06, 230045, 75743.1, 54533.2, 56483.7, 44981.1 |
| 6 | decreasing_large_to_small | small_first_wider_later | isothermal | 84.6192 | 0.103234 | 0.103234, 0.79172, 2.34354, 8.54242, 10.5795, 23.969 | 1.00518e+06, 242687, 84703.7, 72063.6, 76581.7, 36302.8 |
| 6 | equal | equal | adiabatic_1.4 | 115.888 | 0.103234 | 0.103234, 0.473476, 0.851293, 1.30449, 2.17932, 7.31523 | 1.00518e+06, 406060, 243316, 166729, 100450, 30091.7 |
| 6 | equal | equal | isothermal | 124.187 | 0.103234 | 0.103234, 0.40951, 0.746955, 1.13828, 1.81659, 5.71962 | 1.00518e+06, 430802, 258988, 179005, 115419, 37335.9 |
| 6 | equal | large_first_narrower_later | adiabatic_1.4 | 45.4746 | 0.103234 | 0.103234, 0.39718, 0.613642, 0.759292, 0.824167, 0.987986 | 1.00518e+06, 477614, 338201, 287255, 276421, 252444 |
| 6 | equal | large_first_narrower_later | isothermal | 49.4971 | 0.103234 | 0.103234, 0.338088, 0.521493, 0.637058, 0.672891, 0.740226 | 1.00518e+06, 507917, 366147, 315337, 310099, 310227 |
| 6 | equal | small_first_wider_later | adiabatic_1.4 | 86.3976 | 0.103234 | 0.103234, 0.773347, 1.82496, 4.09206, 11.8574, 36.5993 | 1.00518e+06, 246536, 106526, 48644.2, 33101, 24647.2 |
| 6 | equal | small_first_wider_later | isothermal | 92.1772 | 0.103234 | 0.103234, 0.703986, 1.67245, 3.63372, 10.2122, 18.0374 | 1.00518e+06, 255819, 112048, 67677.4, 61138.9, 54574.1 |
| 6 | increasing_small_to_large | equal | adiabatic_1.4 | 136.043 | 0.103234 | 0.103234, 0.337145, 0.652041, 0.997862, 1.49025, 3.96874 | 1.00518e+06, 455389, 272912, 189980, 131688, 50779 |
| 6 | increasing_small_to_large | equal | isothermal | 145.083 | 0.103234 | 0.103234, 0.302447, 0.585221, 0.899879, 1.31978, 3.31059 | 1.00518e+06, 469766, 285597, 199115, 142419, 59440.1 |
| 6 | increasing_small_to_large | large_first_narrower_later | adiabatic_1.4 | 58.6428 | 0.103234 | 0.103234, 0.281486, 0.464768, 0.588479, 0.637057, 0.703599 | 1.00518e+06, 532617, 381003, 324921, 316133, 315118 |
| 6 | increasing_small_to_large | large_first_narrower_later | isothermal | 63.4697 | 0.103234 | 0.103234, 0.251461, 0.406523, 0.508868, 0.540205, 0.55914 | 1.00518e+06, 548350, 401432, 347491, 343465, 363905 |
| 6 | increasing_small_to_large | small_first_wider_later | adiabatic_1.4 | 93.0664 | 0.103234 | 0.103234, 0.575168, 1.38948, 2.66708, 6.05728, 26.1521 | 1.00518e+06, 272652, 122657, 63091.6, 30830.9, 9697.86 |
| 6 | increasing_small_to_large | small_first_wider_later | isothermal | 98.6978 | 0.103234 | 0.103234, 0.531238, 1.31373, 2.50865, 5.54081, 23.5536 | 1.00518e+06, 279901, 143174, 73460.1, 35599.2, 9664.08 |

- The worst sigma is 0.103234 in every grading, and it is always the sea intake [MODELED]. At the start every compartment is at 1 atm, so the sea intake sees the full head no matter how the later compartments or intakes are sized. Grading does not fix the first-intake cavitation; staggered teeth inside the sea intake path (7.6.1) do.
- Small-first, wider-later intakes raise the sigma of the later intakes above the equal-intake case, because the later drops shrink. Example N = 6, equal volumes, isothermal: second-intake minimum sigma 0.703986 for small-first versus 0.40951 for equal intakes [MODELED]. The later intakes are wider, so the fill is faster than equal intakes: 92.1772 s versus 124.187 s.
- Volume grading: with equal intakes, increasing volumes (small starter first) give the longest t99 and decreasing volumes the shortest. N = 6, isothermal: increasing 145.083 s, equal 124.187 s, decreasing 104.181 s [MODELED]. A small starter compartment pressurizes quickly, which lowers the drop across the sea intake sooner, but the last compartment is what sets t99.
- Compartment chains start empty at 1 atm, unlike a labyrinth of teeth in one passage where the intermediate pressures are set by the resistances. The two are different layouts; 7.6.1 models the teeth, 7.6.5 models the compartments.

## 8. Leftovers to watch (kept in notes, not dropped)

1. Hotspot maps beat random patches only on the scenario they were built for (S1); on grazing (S2) and wall-spot (S3) scatter random patches tied or won at some areas. Test a map built from a mixture of scenarios and a map that updates from measured leak.
2. Thin uniform black coat beat 10% to 50% thick hotspot pockets at equal mass; no geometry where pockets win was found with these inputs. Try deeper pockets (blind holes, honeycomb) and a lossy first bounce.
3. Chaos and golden-angle pilots gave no edge over random sampling at 4,096 rays; try the budget at 128 rays and adjoint tracing from the exit aperture, where low-discrepancy sampling should show up.
4. Dimples cut flat-wall reflectance only at h/D of 0.3 or more; combine with the Christmascene tile geometry (3.03171e-05 [MODELED, earlier run]) rather than a flat wall.
5. The specular reflector collar made stray return worse (L3); try a diffuse-black collar, a Winston-cone profile and a knife-edge baffle.
6. Paraboloid coma limits pinpoint capture past 2 deg tilt; try an off-axis or aspheric well and a larger absorber.
7. No Fibonacci-layout dimple data was found, and no CFD was run here, so grid versus Fibonacci for Nu and f is untested. A small RANS or lattice-Boltzmann channel run would settle it.
8. Drag-crisis plateau heights (0.10, 0.25) are placeholders; replace with digitized golf-ball and sphere Cd tables.
9. Roughness bounds treat depth as sand roughness; actual dimples may sit well below the bound for hulls. Needs a towing-tank or CFD point.
10. Kirchhoff acoustics ignores multiple scattering and cavity resonance, so concave versus convex is identical by symmetry; a boundary-element run is the next test, plus a lossy-neck Helmholtz dimple for absorption.
11. Jet-pump loss coefficients are inputs; the model efficiency 0.494156 versus the earlier 0.363065 should be settled by a bench jet pump at several R.
12. Cavitation at a single-stage 100 m jet (sigma 0.105331) is a real design limit; the staged ladder with 6 or more steps is the straightforward fix to test.
13. Sealed-air receiving chamber was modeled as isothermal and adiabatic bounds; real heat transfer sits between them (water-in 0.908012 to 0.818111 m3 [DERIVED]).
14. Pressure exchanger efficiencies 0.80 to 0.98 are swept inputs, not measured values.
15. Staggered-tooth loss, recovery and angle multipliers are picked inputs; a CFD or bench pressure-tap run along the teeth would replace them.
16. Local lip pressure dip at sharp teeth and sharp-edged intakes is not resolved by the one-dimensional model; it could lower sigma below the values in 7.6.1 and 7.6.4.
17. Debris and marine-growth clogging of narrowed tooth gaps is not modeled.
18. Sea intake sees the full head at the start in every compartment grading; staggered teeth or a pre-pressurized first compartment inside the sea intake path is the next layout to test.

## 9. Reproducibility

Deterministic scripts (fixed seeds, numpy PCG64, integer cat map, fixed quadrature). run_all.sh and verify_twice.sh in sims/ run the full set twice and compare SHA-256 of every results file and this report; the verified hashes are in CHECKSUMS.sha256 and VERIFY-2RUN.txt. Hygiene scan (dashes, verdict words, private terms) is in sims/hygiene_check.py.
