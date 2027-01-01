# FOLLOWUP-OPT-RESULTS - optimization sweeps on the limit and surprise items

Run: Thu Dec 10, 2026, after (America/Los_Angeles).. No claim text. Nothing filed, sent or posted.
Script: sims/followup_opt_sims.py. Output: sims/FOLLOWUP_OPT_SIMS.json. Every number below is copied from that JSON.
Labels: [PUBLISHED], [DERIVED], [MODELED], [ASSUMED]. Recapture ledger: 13200 energy or power shares checked, all at or below 1 (largest 0.9999976494511804). No over-unity.

## FU1 Wave barriers (V, 051): where row spacing helps and where it hurts
Model: one row passes exp(-2kd) of the energy (Wiegel 1960, on file) [DERIVED]; each row a lossless symmetric scatterer with a 90 deg reflection phase [ASSUMED]; rows chained by transfer matrix; spacing s/lambda swept 0 to 1 in 0.0005 steps [MODELED]. Window positions repeat every 0.5 in s/lambda and shift with the real barrier's reflection phase; window widths and peak values do not.

| draft / wavelength | rows | best blocked | at s/lambda | share of spacings blocking 0.95 or more | dead zone (blocked 0.5 or less), s/lambda | mean over all spacings | old "independent" value |
|---|---|---|---|---|---|---|---|
| 0.1 | 2 | 0.972472 | 0.3395 (within 0.01 of best for 0.252 to 0.427) | 0.475524 | 0.063 to 0.116 | 0.83416 | 0.918997 |
| 0.1 | 3 | 0.997671 | 0.3395 | 0.655345 | 0.0345 to 0.1445 | 0.844935 | 0.976946 |
| 0.159 | 2 | 0.99471 | 0.31 (0.16 to 0.4605) | 0.794206 | 0.0485 to 0.0715 | 0.927304 | 0.981613 |
| 0.159 | 3 | 0.999807 | 0.31 | 0.803197 | 0.0255 to 0.0945 | 0.929695 | 0.997507 |
| 0.2 | 2 | 0.998218 | 0.296 (0.1095 to 0.4825) | 0.882118 | 0.0395 to 0.0525 | 0.95781 | 0.993439 |
| 0.2 | 3 | 0.999962 | 0.296 | 0.861139 | 0.0205 to 0.0715 | 0.958657 | 0.999469 |

Dead-zone minimums: 4.9445e-06 (0.1, 2 rows), 5.79706e-06 (0.1, 3 rows), 2.78785e-06 (0.159, 2 rows), 2.35055e-06 (0.159, 3 rows), 0.00010234 (0.2, 2 rows), 0.00213458 (0.2, 3 rows).
Broadband sea (published Pierson-Moskowitz spectrum shape, fixed 10 m draft [ASSUMED]):

| Peak period | Peak wavelength | 1 row | 2 rows best (spacing) | 2 rows worst (spacing) | 3 rows best (spacing) | 3 rows worst |
|---|---|---|---|---|---|---|
| 6 s | 56.188 m | 0.923485 | 0.984595 (16.8564 m) | 0.830019 (3.37128 m) | 0.987494 (17.9801 m) | 0.818239 |
| 8 s | 99.8897 m | 0.800375 | 0.923691 (31.9647 m) | 0.691419 (6.99228 m) | 0.93354 (34.9614 m) | 0.65495 |
| 10 s | 156.078 m | 0.669911 | 0.834779 (54.6272 m) | 0.579597 (12.4862 m) | 0.857736 (59.3095 m) | 0.53569 |
| 12 s | 224.752 m | 0.554963 | 0.739079 (80.9107 m) | 0.492235 (20.2277 m) | 0.776314 (87.6532 m) | 0.446787 |

Plain words: a real sea smears out the single-wavelength dead zones, but in this model a badly spaced second row still blocks less than one row alone (for example 0.830019 vs 0.923485 at 6 s). Rows spaced about 0.3 to 0.39 of the peak wavelength give the best broadband result. Blocked energy is reflected, not absorbed. The window position needs a tank test or a BEM run on the real barrier shape.

## FU2 Clear drone shell (F8, 055): where the weight add becomes practical
Polycarbonate 1.20 g/cm3 [PUBLISHED, Makrolon 2405]; envelope radius scaled as mass^(1/3) from the on-file 0.125 m [ASSUMED]; coverage shares and wall thickness [ASSUMED]. Mass add in % of takeoff mass [DERIVED].

| Craft | Envelope radius | Full shell 0.5 mm | Full 1.0 mm | Upper hemisphere 0.5 / 1.0 mm | Top cap 60 deg (0.25) 0.5 / 1.0 mm | Skirt band +/-15 deg 0.5 / 1.0 mm | Relay windows only (0.1) 0.5 / 1.0 mm | Largest share for 10 % / 15 % at 1.0 mm |
|---|---|---|---|---|---|---|---|---|
| 249 g | 0.125 m | 47.3131 % | 94.6263 % | 23.6566 / 47.3131 % | 11.8283 / 23.6566 % | 12.2455 / 24.4911 % | 4.73131 / 9.46263 % | 0.105679 / 0.158518 |
| 2 kg | 0.250334 m | 23.625 % | 47.25 % | 11.8125 / 23.625 % | 5.90625 / 11.8125 % | 6.1146 / 12.2292 % | 2.3625 / 4.725 % | 0.21164 / 0.31746 |
| 10 kg | 0.428066 m | 13.816 % | 27.632 % | 6.90799 / 13.816 % | 3.45399 / 6.90799 % | 3.57584 / 7.15168 % | 1.3816 / 2.7632 % | 0.3619 / 0.54285 |
| 25 kg | 0.580974 m | 10.1797 % | 20.3594 % | 5.08985 / 10.1797 % | 2.54492 / 5.08985 % | 2.6347 / 5.2694 % | 1.01797 / 2.03594 % | 0.491174 / 0.736761 |

Plain words: on a 249 g craft only relay window patches (4.73131 % at 0.5 mm) or a 0.5 mm top cap or skirt (11.8283 / 12.2455 %) reach the 10 to 15 % range. From 2 kg up a 0.5 mm canopy reaches it (11.8125 %), and from 10 to 25 kg a full 0.5 mm shell sits at 13.816 % and 10.1797 %. Not included: the opaque body shell the clear shell replaces (which lowers the net add), and the stiffness and impact check of a 0.5 mm wall (bench or FE item).

## FU3 Magnetic supports (V, 051): eddy-drag fix
Same sizes as DEEP-SIMS-31 #84 (10 t inner hull, GM 0.5 m, ring 2 m, 1 m2 pole, 10 mm plate, 10 deg roll at 10 s) [ASSUMED]. Eddy drag F = sigma v B^2 x volume [DERIVED upper bound]; slotting or laminating by the lamination scaling (w/a)^2 with a 1 m pole span [MODELED, scaling ASSUMED].

| Backing | Inner tilt at 0.5 T | 0.3 T | 0.1 T |
|---|---|---|---|
| Aluminum solid (2.65e-8 ohm m [PUBLISHED]) | 57.5604 deg | 17.6875 deg | 1.93458 deg |
| Aluminum slotted, 50 mm strips | 0.120888 deg | 0.0435197 deg | 0.00483552 deg |
| Aluminum slotted, 20 mm strips | 0.0193421 deg | 0.00696315 deg | 0.000773683 deg |
| Aluminum laminated, 5 mm | 0.00120888 deg | 0.000435197 deg | 4.83552e-05 deg |
| Stainless 304 solid (7.2e-7 ohm m, typical datasheet value, recheck) | 1.78003 deg | 0.64072 deg | 0.0711896 deg |
| CFRP backing (1e4 S/m [ASSUMED], real range 5e3 to 5e4) | 0.0128141 deg | 0.00461309 deg | 0.000512565 deg |
| MnZn ferrite flux return (about 1 ohm m [ASSUMED]) | 1.28141e-06 deg | 4.61309e-07 deg | 5.12565e-08 deg |
| GFRP backing (insulator) | 0 | 0 | 0 |

Plain words: slotting the aluminum into 50 mm strips takes the 0.3 T tilt from 17.6875 deg to 0.0435197 deg in this model, and a non-conductive GFRP backing with a ferrite or Halbach flux return removes eddy drag. With no conductor there is also no passive electrodynamic lift, and Earnshaw's rule still needs active gap control, which stays a bench item. The (w/a)^2 scaling is first-order; a 3-D eddy FE run on the real plate is the next check.

## FU4 Pressure hull at 200 m (V, 051), safety factor 2.0 on every mode
Pressure 2,012,365.76793 Pa [DERIVED, ITTC density 1026.0210 kg/m3]. Relations: Bresse-Bryan long cylinder, Windenburg-Trilling interframe buckling, Levy ring buckling, hoop yield [PUBLISHED relations]; E 200 GPa, nu 0.3, steel 7850 kg/m3, flat-bar frames h/8 thick, sphere knockdown 0.5 [ASSUMED].

| Steel, diameter | Unstiffened wall / mass | Ring-stiffened best: spacing, shell, frame (h x t), mass | Stiffened / unstiffened mass | Sphere wall |
|---|---|---|---|---|
| A36, 2 m | 41.8411 mm / 2063.73 kg per m | 0.25 m, 16.5 mm, 180 x 22.5 mm, 1684.78 kg per m | 0.816377 | 8.04946 mm |
| A36, 5 m | 104.603 mm / 12898.3 kg per m | 0.25 m, 40.5 mm, 285 x 35.625 mm, 10287.2 kg per m | 0.797563 | 20.1237 mm |
| A36, 10 m | 209.205 mm / 51593.2 kg per m | 0.25 m, 80.5 mm, 405 x 50.625 mm, 40897.2 kg per m | 0.792686 | 40.2473 mm |
| 80 ksi class [ASSUMED grade], 2 m | 41.8411 mm / 2063.73 kg per m | 0.25 m, 7.5 mm, 125 x 15.625 mm, 779.342 kg per m | 0.377638 | 5.76626 mm |
| 80 ksi class, 5 m | 104.603 mm / 12898.3 kg per m | 0.5 m, 18.5 mm, 280 x 35 mm, 4833.36 kg per m | 0.374729 | 14.4156 mm |
| 80 ksi class, 10 m | 209.205 mm / 51593.2 kg per m | 1.0 m, 36.5 mm, 555 x 69.375 mm, 19023.9 kg per m | 0.368729 | 28.8313 mm |

Plain words: ring frames cut hull mass to about 0.37 of an unstiffened tube with 80 ksi class steel. With A36 the shell is held by hoop yield (in this conservative model the shell carries all hoop load), so frames only save about 0.18 to 0.21; higher-yield steel is the larger lever. A sphere is thinnest of all. Frame tripping, frame-shell sharing and out-of-roundness are not modeled; a class rule sets real scantlings.

## FU5 Lock tab bending (382, 043; also 383 and 384 locks)
Cantilever tab, sigma = 6 F x / b(x)^2 [PUBLISHED beam relation]; first yield and plastic collapse (1.5x) [DERIVED]; root taper stands in for a fillet or gusset [ASSUMED shape]. Reproduces DEEP-SIMS-31 A36 worst case 20833.3 N/m.

| Geometry (tip width, height, root/tip) | A36 | 6061-T6 | 4140 annealed (417.1 MPa, typical, recheck) | 4140 Q&T (655 MPa [ASSUMED]) | Ti-6Al-4V |
|---|---|---|---|---|---|
| 1 mm, 2 mm, 1 (DEEP-SIMS-31 worst) | 20833.3 | 23000 | 34758.3 | 54583.3 | 73333.3 |
| 1 mm, 2 mm, 2 (tapered root) | 83333.3 | 92000 | 139033 | 218333 | 293333 |
| 2 mm, 2 mm, 1 | 83333.3 | 92000 | 139033 | 218333 | 293333 |
| 2 mm, 2 mm, 2 | 333333 | 368000 | 556133 | 873333 | 1173330 |
| 2 mm, 4 mm, 1.5 | 93750 | 103500 | 156412 | 245625 | 330000 |
| 6 mm, 1 mm, 1 | 1500000 | 1656000 | 2502600 | 3930000 | 5280000 |

All values first yield, N per metre of tab; plastic collapse is 1.5x (for example A36 1 / 2 / 1: 31250 N/m). Plain words: doubling root width, or tapering the root to twice the tip, gives 4x; halving tab height gives 2x; swapping A36 for Ti-6Al-4V gives 3.52x at the same size. Fatigue needs the real root radius; a margin still needs the frame and engine load cases.

## FU6 Channel switching in turbulent flow (383, 384; 386 shaper)
Fixed pressure drop, smooth parallel plates, Churchill 1977 all-regime friction [PUBLISHED form, laminar term set to 96/Re for plates, ASSUMED adaptation]; thin gap 0.5 mm, 50 mm long [ASSUMED]; water 300 K [PUBLISHED].

| Thin-gap Re | gap 2 | gap 3 | gap 4 | gap 5 | gap 8 | gap 10 |
|---|---|---|---|---|---|---|
| 20 | 8.0 | 27.0 | 64.0 | 123.102 | 255.534 | 378.386 |
| 50 | 8.0 | 27.0 | 54.7968 | 76.3277 | 174.763 | 257.519 |
| 200 | 8.0 | 17.5088 | 29.1387 | 43.0922 | 97.1796 | 142.351 |
| 1000 | 4.41732 | 9.01288 | 14.843 | 21.7826 | 48.4687 | 70.6203 |

Laminar cube for reference: 8, 27, 64, 125, 512, 1000. Plain words: the cube law holds while the wide channel stays laminar (wide Re below about 2300). Keeping the thin-gap Re near 20 keeps 123.102 at gap ratio 5; at thin Re 200 the real value is 43.0922 (thin laminar, wide turbulent), between the DEEP-SIMS-31 both-turbulent 15.7846 and the cube 125. Parallel or series staging of N channels gives steps of 1/N of the range (gap 5, thin Re 200: 1.0, 11.5231, 22.0461, 32.5692, 43.0922 at quarter steps) but never more than the single-channel ratio. Thin channels still give r times the wetted area per volume. Entrance effects are in DEEP-SIMS-31 #123; shaper wear stays a bench gap.

## FU7 Light loop plus heat-switched door (044)
Loop trapping by the DEEP-SIMS-31 Monte Carlo (400000 rays, new seed 20261211) with band-stop reflectance 0.816479 [DERIVED from PUBLISHED 73.3 / 95.1 %]; door retention from DEEP-SIMS-31 #39 [MODELED]; net = trapping x door [ASSUMED independent].

| Loop core | Trap, no band-stop | Trap with band-stop |
|---|---|---|
| Si3N4 1.977 [PUBLISHED] in silica | 0.46575 | 0.901954 |
| Si3N4 1.977 in air | 0.743578 | 0.952941 |
| CaF2 (1.4261 [ASSUMED typical]) in air | 0.508695 | 0.909835 |
| silica in air | 0.51895 | 0.911717 |
| gel 1.35 in air | 0.451625 | 0.899362 |

(Seed-to-seed spread against DEEP-SIMS-31: silica 0.911717 vs 0.911938, gel 0.899362 vs 0.899543, Monte Carlo noise.)

| Loop and door | Door kept | Net per event |
|---|---|---|
| CaF2 resonator + thermo-optic | 0.998075 / 0.999291 / 0.999846 | 0.908084 / 0.90919 / 0.909695 |
| Si3N4 ring in silica + thermo-optic | 0.258692 / 0.607696 / 0.897369 | 0.233328 / 0.548114 / 0.809386 |
| gel loop + thermo-optic | effectively 0 | effectively 0 (1.11739e-243 / 2.98156e-90 / 3.16348e-20) |
| gel loop + electro-optic (switch 100 / 50 / 10 ps [ASSUMED]) | 0.889047 / 0.942893 / 0.988308 | 0.799575 / 0.848002 / 0.888847 |

Plain words: CaF2 with a thermo-optic door keeps about 0.91 per event; a Si3N4 ring keeps 0.233328 to 0.809386 depending on heater design; gel loops need the electro-optic door, which keeps 0.799575 to 0.888847. This is a per-event share, not a hold time; bends are not modeled.
