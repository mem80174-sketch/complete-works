# Flipped-hex bipyramid frustum: airflow, thermal, volume and tip-over parametric sim
Saturday Dec 12, 2026. Private concept screening, modeled only, not a prototype test. No claim text.
Tags: [PUBLISHED] published correlation or data, [MODELED] model output, [DERIVED] computed from other values, [ASSUMED] modeling assumption.

## Question
project : flip the diamond, keep a flat hexagon base for max fill, low incline up and out, waist about 3 inches (76.2 mm) high, then inward faceted taper toward the top 140 mm exhaust. Constraint added later: the flat hex base is the fixed foundation, sized first to fit the mainboard, PSU, front intake and tip stability; the sweep optimizes outward incline, waist height and upper inward taper above that base.

## Fixed foundation and shared inputs
- Flat hex base flat-to-flat 318.697 mm (vertex-to-vertex 368.000 mm), same as the locked 150.0 mm Hex Cupola base [DERIVED, locked geom]. Height 150.0 mm; top flat-to-flat 191.218 mm so the 140 mm top fan fits as locked [DERIVED, locked geom].
- Fans: front 92 mm intake behind the 140.0 x 44.0 mm chin intake, three vertical rear 92 mm exhaust pods, top 140 mm exhaust shifted 5.0 mm rear [locked spec]. Generic quadratic P-Q curves: 92 mm 28.0 Pa / 0.0250 m3/s, 140 mm 22.0 Pa / 0.0560 m3/s [ASSUMED retail class, same as locked model].
- Wall 5.0 mm, base slab 20.0 mm, roof 3.0 mm [ASSUMED, locked geom]. Fin ring z 25.6 to 85.34 mm, radii 45 to 75 mm [DERIVED / ASSUMED, locked stack].
- Air 1.165 kg/m3, cp 1007 J/kgK [ASSUMED, locked model]; mu, k, Pr [PUBLISHED].
- Acoustic match: combined fan estimate 30.0 dBA (middle of the 28-32 dBA budget), fan noise scaling 50 log10(speed) [MODELED]. Loads 220 W and 300 W.

## Shapes compared
1. Current 150 mm Hex Cupola: hex frustum converging upward, wall 23.0221 deg from vertical [DERIVED, locked].
2. Pure upward-converging circular frustum, equal cross-section area to the cupola at every height, smooth wall (swirl accelerator reference, no facet edges).
3. Pure inverted truncated hex frustum: the cupola flipped, base flat-to-flat 191.218 mm, flaring out all the way to 318.697 mm at the top.
4. project bipyramid frustum: fixed hex base, outward flare to a waist, inward faceted crown to the top. Sweep: waist height 50 to 100 mm in 2.5 mm steps plus 76.2 mm (21 values), outward flare 4 to 22 deg in 1 deg steps (19 values), 399 cases, then a fine refinement of 0.5 mm x 0.25 deg around the coarse pick. Height check at 150, 155, 160, 165 mm.

## Method
- Pressure: fan network solved by bisection. Intake branch = chin (K 1.5 [ASSUMED]) + front 92 mm fan + shell shape + fin ring (dense fin law 20 Pa at reference, locked model [ASSUMED]). Exhaust = top 140 mm fan + top grille (K 1.6) in parallel with three rear 92 mm fans + exits (K 1.2) [ASSUMED].
- Shell shape loss: Idelchik diffuser expansion plus friction term for outward segments [PUBLISHED form]; smooth contraction term for inward segments [PUBLISHED range]; Weisbach bend form at the waist ridge with 0.5 rounded-ridge relief [PUBLISHED form, ASSUMED relief]; small facet-edge dissipation [ASSUMED]. Diffuser separation onset at 8 deg half-angle [PUBLISHED, Idelchik about 7-10 deg]; separated diffusers add 0.25 dB per deg beyond onset [ASSUMED] and a mixing penalty [ASSUMED].
- Heat transfer: fin channel Dh = 2 x 3.5 mm gap [ASSUMED]. Fin-channel Reynolds number is about 439 at the matched point, so laminar fully developed parallel-plate Nu = 7.54 [PUBLISHED]; Gnielinski [PUBLISHED] is used only above Re 4000. Fin surface to air by NTU-effectiveness, fin efficiency 0.85, die to fin base 0.06 K/W [ASSUMED, locked model].
- Vortex and swirl gains [MODELED, ASSUMED coefficients]: facet-edge corner vortex gain 0.12 per unit section stretch, weighted by each wall segment's overlap with the fin ring, plus a ridge share, capped at 1.25. Cyclone swirl gain 0.60 x (radius ratio squared - 1) x sin(inward angle), weighted by crown overlap with the fin ring, capped at 1.35. The weighting matters: a vortex or swirl only helps the heatsink where it reaches the fin ring.
- Volume: exact frustum integrals, usable = inside walls between slab top and roof underside [DERIVED].
- Tip-over: static angle atan(support distance / CG height) over a base flat (hex) [DERIVED]. Two CG bases: uniform solid envelope (same basis as the locked 68.5044 deg) and mass-weighted [ASSUMED masses: base assembly 3000 g, fin ring 900 g, shell 700 g, top plate and fan 350 g].

## Results at 30.0 dBA matched acoustics
| Design | Fan speed | Net CFM | dP total Pa | dT 220 W C | dT 300 W C | Nu gain E | Usable L | Envelope L | Tip uniform deg | Tip mass deg |
|---|---|---|---|---|---|---|---|---|---|---|
| Current 150 mm Hex Cupola | 0.7707 | 41.819 | 12.368 | 42.160 | 57.490 | 1.415 | 6.323 | 8.620 | 68.504 | 77.102 |
| Pure converging circular frustum | 0.7707 | 41.819 | 12.368 | 43.292 | 59.035 | 1.350 | 6.323 | 8.620 | 69.442 | 77.698 |
| Pure inverted truncated hex | 0.6483 | 35.119 | 8.794 | 53.570 | 73.050 | 0.983 | 7.101 | 8.620 | 47.619 | 67.321 |
| project bipyramid, selected in sweep (waist 50.0 mm, flare 8.0 deg) | 0.7707 | 41.809 | 12.377 | 42.149 | 57.476 | 1.416 | 8.192 | 10.683 | 68.463 | 77.095 |
| project bipyramid, ~3 in option (waist 76.2 mm, flare 8.0 deg) | 0.7707 | 41.801 | 12.383 | 47.193 | 64.354 | 1.167 | 9.262 | 11.792 | 67.684 | 76.974 |

Pressure split for the cupola: chin 8.969 Pa, fin ring 3.368 Pa, shell shape 0.030 Pa [MODELED]. The shell shape is a very small part of the system resistance, so shape barely changes airflow at matched noise.

## Selected dimensions inside the requested sweep
- Waist height 50.0 mm (1.969 in), at the lower edge of the 50-100 mm sweep [MODELED].
- Outward flare 8.0 deg from vertical, at the diffuser separation onset; 9 deg and above add separation noise and mixing loss [MODELED].
- Inward crown 35.29 deg from vertical [DERIVED].
- Waist flat-to-flat 332.75 mm, 7.03 mm outside the base on each side (14.05 mm across flats) [DERIVED].
- Fine refinement stayed at 50.0 mm and 8.0 deg.

Head-to-head, selected bipyramid vs current Hex Cupola at 30 dBA:
- Junction rise: 57.476 vs 57.490 C at 300 W (-0.014 C), 42.149 vs 42.160 C at 220 W (-0.011 C) [MODELED]. This is a tie within model uncertainty.
- Net airflow 41.809 vs 41.819 CFM; pressure drop 12.377 vs 12.368 Pa [MODELED].
- Usable internal volume 8.192 vs 6.323 L (+1.870 L, +29.6%); envelope 10.683 vs 8.620 L [DERIVED].
- Tip-over: uniform solid 68.463 vs 68.504 deg (-0.041 deg); mass-weighted 77.095 vs 77.102 deg (-0.007 deg) [DERIVED]. Essentially unchanged because the fixed base holds the support and the heavy base keeps the CG low.
- dBA needed to match the cupola 300 W rise: 29.957 vs 30.000 dBA [MODELED].
- At 28 dBA: 58.187 vs 58.202 C; at 32 dBA: 56.834 vs 56.848 C [MODELED].

the ~3 in option (waist 76.2 mm, flare 8.0 deg) vs current Hex Cupola:
- Junction rise 64.354 vs 57.490 C at 300 W (+6.864 C), 47.193 vs 42.160 C at 220 W (+5.033 C) [MODELED].
- Usable volume 9.262 vs 6.323 L (+2.939 L, +46.5%) [DERIVED].
- Tip-over uniform 67.684 vs 68.504 deg (-0.820 deg); mass-weighted 76.974 vs 77.102 deg (-0.128 deg) [DERIVED].
- Inward crown 45.25 deg; waist flat-to-flat 340.12 mm, 10.71 mm out each side [DERIVED].
- Gap to the sweep pick: 6.878 C at 300 W [DERIVED].

Other references vs cupola at 300 W: pure circular frustum 59.035 C (+1.544 C), because smooth walls have no facet-edge corner vortices; pure inverted 73.050 C (+15.559 C), because its 23 deg outward flare is separated (3.76 dB modeled noise penalty forces lower fan speed, 35.119 CFM), it has no converging crown swirl, and its small base cuts tip angle to 47.619 deg uniform [MODELED].

## Why the sweep picked the low waist
The modeled cooling gain of the inward crown comes from swirl that speeds up as the section narrows, and it only helps where the crown overlaps the fin ring (fin top 85.34 mm). A low waist lets the inward crown start low and cover most of the fin ring, close to the cupola. As the waist rises, the crown starts higher, overlaps less fin, and the swirl gain falls: at 76.2 mm E drops to 1.167, and for waist at or above the fin top it is about 1.0 with 300 W rise about 70.2 C. Corner-vortex gains from the flare are small in this model (E corner about 1.02 to 1.05).

## Height check 150-165 mm
At each height the sweep again picked waist 50.0 mm, flare 8.0 deg. 300 W rise: 57.476, 57.476, 57.476, 57.475 C at 150, 155, 160, 165 mm, so taller does not help cooling. Usable volume rises to 8.469, 8.756, 9.037 L; uniform tip angle drops to 67.848, 67.238, 66.632 deg; inward crown eases to 33.98, 32.75, 31.61 deg [MODELED/DERIVED]. Extra height is not needed for cooling.

## Leftovers to watch
- Sweep edge: the pick sits at the 50 mm lower edge. A diagnostic below the requested range at 8 deg gave 57.317 C at 45 mm, 57.159 C at 40 mm, 56.841 C at 30 mm, 56.717 C at 20 mm, still falling slowly. Below about 50 mm the lower flare zone gets short and the shape approaches the cupola with a small outward kink. Kept as a leftover, not used as the pick.
- Top branch direction: the modeled top 140 mm branch runs slightly backward (about -6.08 CFM) at the 30 dBA point for every shape, with the three rear 92 mm fans carrying the exhaust. Prior locked-model notes also saw a passive top vent run backward when side fans pull the core down. Needs a fan-curve and smoke check; it affects all shapes about equally.
- the 3 inch waist: thermally behind in this model, but it gives the most usable volume (+46.5%) and the gentler look the owner sketched. If later tests show crown swirl or corner vortices reaching the fins from above (for example with a taller fin ring or guide vanes), the 76.2 mm waist should be rechecked.
- Gain coefficients (swirl 0.60, edge 0.12, caps) are assumptions; the ranking depends on them. A bench smoke or thermal test of the flare, waist ridge and crown would calibrate them.
- Mass-weighted CG uses assumed component masses; uniform-solid CG matches the locked 68.5044 deg basis.
- Waist overhang (7.03 mm each side at the pick, 10.71 mm at 76.2 mm) widens the silhouette above the base; desk clearance and packaging of side features to check.
- Cartridge pocket and top fan room: the crown is wider than the cupola at z 110-135 mm for all bipyramid cases checked, so the pocket depth and top fan fit are not reduced [DERIVED from profiles].
- Chin intake on an outward-leaning lower front facet: louver angle and lined bend to recheck for the flare wall.

## Files
- flipped_hex_sim.py, flipped_hex_results.json, make_figures.py
- flipped_hex_comparison_chart.png
- flipped_hex_winner_profile.png (sweep pick, waist 50.0 mm)
- flipped_hex_design_3in_profile.png (the ~3 in option, waist 76.2 mm, extra)
