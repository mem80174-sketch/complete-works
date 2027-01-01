# Galaxy-spin test, hypothesis #1 "lopsided space" - RESULTS (PRIVATE)

Run: to, on the box. Data: Galaxy Zoo 1 spin votes for SDSS spectroscopic galaxies (SDSS DR16 SkyServer, table zooSpec). Every number below is copied from the run outputs scripts/results.json and scripts/extra.json (values shown to 4-6 significant digits; full precision is in those files).

## Plain-language summary

- **Raw counts lean anticlockwise, strongly.** With a 0.8 vote cut there are 13855 clockwise (CW) and 15001 anticlockwise (ACW) spirals: 51.986 percent ACW, binomial p = 1.5698e-11. This matches your pre-registered guess on its face.
- **But that lean is known to come from the people voting, not from the sky.** Land et al. 2008 showed the ACW button still wins when the same images are shown mirrored. After their published correction the lean shrinks to 15001 ACW vs 14650 CW (50.592 percent ACW, p = 0.042093). That leftover 1.1838 percent is inside the limit Land et al. put on any real excess (below 2.1 percent at 95 percent confidence), and the correction itself is crude, so it cannot be called a real sky lean.
- **No sky direction (dipole).** Best-fit axis RA 93.428, Dec 69.547, but the strength is what chance gives: p = 0.39130 (2000 shuffles). Clockwise share varies by only plus or minus 1.3680 percent along that axis.
- **No Jupiter-style bands.** Quadrupole to l=4 and 8 bands about the axis: nothing significant (smallest is l=4, p = 0.052974, a leftover to watch).
- **Layers: one weak hint.** In every split (distance, mass, size), the top bin flips sign (from ACW-leaning to CW-leaning). Differences between bins: distance p = 0.20777, mass p = 0.038094, size p = 0.054887. Those three splits are mostly the same galaxies (far galaxies tend to be big and heavy), and the voting bias can change with size and brightness, so this is a leftover to watch, not a finding.
- **The control half-worked.** For ellipticals and for all galaxies together, the long axis lines up with the local filament, more strongly for heavier galaxies (top mass bin p below 0.0005). That is the known high-mass result. The low-mass "spin parallel" side was not seen; spirals alone show nothing.
- **After allowing for the 129 tests run, nothing survives.** The smallest p (0.0019980) becomes 0.22740 after the Sidak correction.
- **Your guess: can't tell, leaning against.** Counterclockwise-dominant: the raw data agree but the bias explains it, so this run can't confirm it. Layered flips: a weak, unproven hint.

## Methods

1. **Data.** All 667944 rows of SDSS DR16 zooSpec (Galaxy Zoo 1, Lintott et al. 2011), joined in SQL to SpecObj (redshift, zWarning), PhotoObj (petroR50_r, expAB_r axis ratio, expPhi_r position angle, petroMag_r) and galSpecExtra (MPA-JHU stellar mass lgm_tot_p50). I downloaded 671118 rows in 72 RA chunks. After removing join duplicates there were 667944 unique specobjid. Keeping one spectrum per photometric object (the one with most votes) left 664308. Requiring a good redshift (zWarning = 0, 0.005 < z < 0.35) left 625124.
2. **Spin labels.** CW (Z-wise) = clockwise as seen from Earth, ACW (S-wise) = anticlockwise as seen from Earth. Raw rule: P_CW >= cut or P_ACW >= cut.
3. **Bias correction (primary).** Land et al. 2008 (MNRAS 388, 1686; arXiv:0803.3247), section 2.3: "Z-wise clean and superclean classification criteria of 0.78 and 0.94 respectively brings the numbers of S and Z-wise galaxies into agreement within 1 sigma". So at the 0.8 cut the CW threshold is lowered to 0.78 and ACW stays at 0.80; at 0.95 it is CW 0.94, ACW 0.95. The supporting mirror numbers (their Table 2, average class weights in percent): monochrome Z 5.525, S 6.032; mirrored Z 5.646, S 5.942. In their clean-sample check: (Z, S) = (839, 923) monochrome, (864, 905) mirrored, and (739, 739) when an image had to pass both. Their upper limit on any true S-wise excess is |NS - NZ|/(NS + NZ) < 0.021 (0.028) at 95 (99.7) percent. For the 0.7 and 0.9 robustness cuts there is no published threshold, so I lowered the CW threshold by the Land shift interpolated in a straight line (0.02 at 0.80, 0.01 at 0.95). This is my own extension and is labelled "landx". I first tried dividing ACW votes by the bias factor implied by Table 2 (1.07192). It badly over-corrected (at 0.9 it gave 34.594 percent ACW), so I dropped it. Important: Land's correction works by balancing the counts, so the corrected net lean is not an independent measurement of the sky.
4. **Primary sample:** Land-corrected 0.8 cut, N = 29651 (14650 CW, 15001 ACW).
5. **Local filament direction (own estimate).** The Tempel et al. 2014 catalogue could not be fetched because CDS/VizieR was offline (see SOURCES.md). For each galaxy I took neighbours from the same SDSS spectroscopic sample within 600 km/s in velocity and 0.3 to 3 Mpc/h in projected comoving distance (flat model, Omega_m 0.3, H0 = 100h), with at least 5 neighbours. I took the main axis of their 2D spread on the sky as the projected filament direction, and kept only clearly stretched cases (elongation e > 0.3). Directions were found for 362296 galaxies. This 2D method avoids redshift-space "fingers of god", but it is cruder than the Tempel 3D Bisous filaments.
6. **Control A, alignment.** Angle psi = galaxy position angle (expPhi_r) minus filament position angle. A disk's spin axis is its projected minor axis, so mean cos(2 psi) < 0 means spin parallel to the filament and > 0 means spin perpendicular. Cuts: axis ratio < 0.7, z < 0.12, mass known, filament e > 0.3. Null: 2000 shuffles of position angles. Honest limit: handedness only gives the sign of the line-of-sight part of the spin. The full 3D spin vector still has a two-way ambiguity (which side of the disk is nearer), and the projected axis does not use handedness at all. So "handedness vs filament" can be tested only in this projected, sign-free way.
7. **Control B, handedness model.** A logistic regression of CW vs ACW on cos 2psi, sin 2psi, cos 2psi times mass, filament present, mass, mass squared, log size, axis ratio and magnitude. Residual handedness = observed (+1 CW, -1 ACW) minus model expectation (2p - 1). All sky fits use this residual. Because filaments have no handedness, this model can only remove property-linked trends (such as size- or inclination-dependent voting bias). It cannot predict a CW/ACW sign from the cosmic web.
8. **Sky fits.** Weighted least squares on the real galaxy positions (no full-sky assumption). Dipole: residual = a + D.n. Multipoles: real spherical harmonics up to l=4, orthogonalised in order on the real positions. The statistic for each l is the drop in residual sum of squares when l is added on top of all lower l. Bands: 8 equal-area bands in cos(angle) about the best-fit axis, with the dipole removed. The statistics are chi-square of the band means and the count of sign changes.
9. **Nulls.** 2000 label shuffles for the overall fit and 1000 for each shell, bin and robustness run. Each shuffle refits the axis, so the look-elsewhere effect of choosing the axis is included. I also ran 1000 random sky rotations about the pole: each galaxy takes the residual of the real galaxy nearest its rotated spot (within 1 degree). Only the overlap is used (median 8197 galaxies), so this is a weaker check. A rigid rotation of positions together with labels would change nothing on its own. The smallest p a shuffle can give is 1/(n+1) (0.00049975 for 2000).
10. **Layers.** z shells are quartiles of the primary sample. Mass bins are log M below 10, 10-10.5, 10.5-11 and 11 and up. Size bins are quartiles of log10 petroR50_r in physical kpc/h. For each I report net lean (binomial), dipole, l=1..4, and the projection of the layer dipole on the overall axis (sign = which way that layer leans along the overall axis).

## Results tables

### Net lean CW vs ACW (all good-z galaxies, binomial two-sided p)

| Labels | N | CW | ACW | ACW share | (ACW-CW)/N | p |
|---|---|---|---|---|---|---|
| raw 0.7 | 38056 | 18401 | 19655 | 0.516476 | 0.032951 | 1.3310e-10 |
| raw 0.8 | 28856 | 13855 | 15001 | 0.519857 | 0.039714 | 1.5698e-11 |
| raw 0.9 | 17559 | 8300 | 9259 | 0.527308 | 0.054616 | 4.7810e-13 |
| raw 0.95 | 10478 | 4825 | 5653 | 0.539511 | 0.079023 | 6.3037e-16 |
| Land 0.8 (CW 0.78) | 29651 | 14650 | 15001 | 0.505919 | 0.011838 | 0.042093 |
| Land 0.95 (CW 0.94) | 11194 | 5541 | 5653 | 0.505003 | 0.010005 | 0.29412 |
| landx 0.7 (CW 0.6733) | 39453 | 19798 | 19655 | 0.498188 | -0.0036246 | 0.47467 |
| landx 0.9 (CW 0.8867) | 18417 | 9158 | 9259 | 0.502742 | 0.0054841 | 0.46120 |

The raw ACW excess grows as the cut gets stricter. That is what a voting bias looks like (Land et al. saw the same).

### Control A: galaxy axis vs own filament direction (mean cos 2psi; + = spin perpendicular, - = spin parallel)

| log M* bin | spirals N | spirals mean | p | ellipticals N | ellipticals mean | p | all galaxies N | all mean | p |
|---|---|---|---|---|---|---|---|---|---|
| < 10.0 | 10028 | 0.0019055 | 0.77661 | 459 | 0.0087742 | 0.78811 | 39146 | 0.0047478 | 0.18041 |
| 10.0-10.5 | 9011 | 0.0010317 | 0.89155 | 2243 | 0.029938 | 0.040980 | 43728 | 0.011962 | 0.00049975 |
| 10.5-11.0 | 10268 | -0.0019001 | 0.79510 | 5785 | 0.044060 | 0.00049975 | 48402 | 0.011073 | 0.00049975 |
| >= 11.0 | 2636 | 0.0068614 | 0.62069 | 2900 | 0.092018 | 0.00049975 | 10869 | 0.030470 | 0.00049975 |

(0.00049975 = the floor of 2000 shuffles, meaning p below 0.0005.) Reading: the high-mass "perpendicular" side is reproduced clearly and grows with mass. The low-mass "parallel" side is NOT reproduced; the spiral bins are all consistent with zero. So the mass flip is only half reproduced, and weakly on the spiral side. Likely reasons: my 2D filament estimate, and the fact that spin-confident spirals are mostly face-on, where position angles are poorly defined.

Control B (handedness model): likelihood-ratio statistic 19.489 on 9 degrees of freedom, p = 0.021338. The largest terms are log size (+0.17939, larger galaxies lean CW) and axis ratio (-0.19399, rounder images lean ACW). The filament terms are small (cos 2psi 0.014444, cos 2psi times mass 0.070700). So handedness depends a little on how a galaxy looks (consistent with a voting bias that changes with size and inclination), not on the filament.

### Overall residual sky fit (N = 29651)

| Quantity | Value | p (2000 shuffles) |
|---|---|---|
| Dipole axis (CW side) | RA 93.428, Dec 69.547 (antipode RA 273.428, Dec -69.547) | |
| Dipole amplitude (in +1/-1 units) | 0.027360 (CW share swing +-0.013680) | 0.39130 |
| Shuffle-null median amplitude | 0.024284 | |
| Rotation null (1000 rotations, overlap median 8197 gal.) | null median 0.10314 | 0.94406 |
| l=1 (nested drop in RSS) | 2.1222 | 0.55872 |
| l=2 | 6.6308 | 0.25287 |
| l=3 | 2.3158 | 0.95252 |
| l=4 | 17.051 | 0.052974 |
| 8 bands about axis, chi-square after dipole | 0.57009 | 0.98151 |
| Band sign changes | 3 | 0.86257 (p of >= 3) |

The axis is near the edge of the SDSS footprint. Land et al. (cleanbc) set a 95 percent upper limit on the dipole of D < 0.018 in probability units; this run's 0.013680 is within it.

Band means of the residual (cos of angle to axis, N, mean, z-score): -0.5 to -0.25: 450, -0.00014747, -0.0031239; -0.25 to 0: 3803, -0.0087764, -0.54143; 0 to 0.25: 7168, -0.0078487, -0.66494; 0.25 to 0.5: 7690, -0.0036929, -0.32396; 0.5 to 0.75: 6838, 0.012169, 1.0067; 0.75 to 1: 3702, 0.0094245, 0.57320. The two bands nearest the antipode hold no galaxies (outside the footprint).

### Layers (residual fits, 1000 shuffles each; lean uses the Land 0.8 labels)

| Layer | N | ACW share | lean p | dipole amp | axis RA, Dec | dipole p | proj. on overall axis | proj p | l=2 p | l=3 p | l=4 p |
|---|---|---|---|---|---|---|---|---|---|---|---|
| z 0.008536-0.045914 | 7413 | 0.512883 | 0.027324 | 0.025273 | 277.94, -29.408 | 0.89610 | -0.019297 | 0.64835 | 0.98601 | 0.89311 | 0.27273 |
| z 0.045914-0.072203 | 7412 | 0.510793 | 0.064763 | 0.048478 | 109.09, 9.8573 | 0.49451 | 0.023846 | 0.55445 | 0.041958 | 0.68432 | 0.93606 |
| z 0.072203-0.10625 | 7413 | 0.502361 | 0.69292 | 0.039450 | 49.688, 48.105 | 0.62637 | 0.034165 | 0.39960 | 0.36563 | 0.88611 | 0.10290 |
| z 0.10625-0.31537 | 7413 | 0.497639 | 0.69292 | 0.079553 | 225.91, 84.571 | 0.13187 | 0.072427 | 0.096903 | 0.99600 | 0.61838 | 0.53546 |
| log M < 10.0 | 4839 | 0.512916 | 0.074647 | 0.060692 | 46.993, 59.761 | 0.50050 | 0.056490 | 0.29371 | 0.39860 | 0.65435 | 0.66733 |
| log M 10.0-10.5 | 8034 | 0.505228 | 0.35445 | 0.0034151 | 63.925, -41.990 | 0.99900 | -0.0013687 | 0.97203 | 0.41958 | 0.45155 | 0.49550 |
| log M 10.5-11.0 | 11794 | 0.510853 | 0.018868 | 0.024170 | 171.91, 11.892 | 0.79321 | 0.0063173 | 0.83716 | 0.59441 | 0.70529 | 0.47253 |
| log M >= 11.0 | 4934 | 0.488042 | 0.095771 | 0.10231 | 44.339, 71.902 | 0.094905 | 0.098395 | 0.055944 | 0.59341 | 0.95005 | 0.0069930 |
| size -0.7115 to 0.4917 | 7409 | 0.517209 | 0.0031659 | 0.040075 | 224.46, 21.725 | 0.63736 | 0.0053578 | 0.90410 | 0.66034 | 0.62338 | 0.76623 |
| size 0.4917-0.6022 | 7408 | 0.502295 | 0.70142 | 0.035023 | 95.513, 10.591 | 0.70929 | 0.018054 | 0.65035 | 0.38961 | 0.92507 | 0.27273 |
| size 0.6022-0.7029 | 7409 | 0.508571 | 0.14324 | 0.034934 | 61.971, -3.1004 | 0.72328 | 0.0086277 | 0.83916 | 0.43956 | 0.57443 | 0.70529 |
| size 0.7029-2.0984 | 7409 | 0.495478 | 0.44322 | 0.082019 | 357.10, 81.558 | 0.098901 | 0.075552 | 0.062937 | 0.74226 | 0.64935 | 0.048951 |

(Size = log10 petroR50_r in physical kpc/h. The table leaves out l=1 p for layers; it is in results.json.)

Sign flips:
- Net lean signs from first to last bin are ACW, ACW, ACW, CW in all three splits (1 sign change each). The bins differ in lean with chi-square 4.5512 for z (p = 0.20777), 8.4194 for mass (p = 0.038094) and 7.6064 for size (p = 0.054887), each on 3 degrees of freedom.
- Dipole projections on the overall axis: z shells -, +, +, + (1 change); mass bins +, -, +, + (2 changes); size +, +, +, + (0 changes). None of the projections is significant (smallest p = 0.055944).

### Robustness (other label rules; residual = label minus its mean)

| Labels | N | dipole amp | axis RA, Dec | dipole p | l=2 p | l=3 p | l=4 p |
|---|---|---|---|---|---|---|---|
| raw 0.8 | 28856 | 0.022252 | 101.99, 65.813 | 0.52847 | 0.27872 | 0.93107 | 0.039960 |
| raw 0.7 | 38056 | 0.010935 | 142.54, 63.761 | 0.87413 | 0.37463 | 0.88611 | 0.0019980 |
| raw 0.9 | 17559 | 0.023268 | 210.96, 64.385 | 0.70529 | 0.23776 | 0.98601 | 0.36863 |
| landx 0.7 | 39453 | 0.0052189 | 63.608, 55.466 | 0.97702 | 0.46354 | 0.88412 | 0.0049950 |
| landx 0.9 | 18417 | 0.025078 | 229.34, 64.428 | 0.59940 | 0.36464 | 0.97602 | 0.15485 |
| Land 0.95 | 11194 | 0.0074941 | 118.63, 18.997 | 0.99301 | 0.37063 | 0.75624 | 0.051948 |

### Multiple comparisons

There were 129 handedness p-values in total. 11 were below 0.05, against 6.45 expected by chance. The tests overlap heavily (same galaxies under different rules), so they are not independent. The smallest five, with Sidak correction over 129 tests:
- raw 0.7, l=4: p 0.0019980, Sidak 0.22740
- smallest-size bin, lean: p 0.0031659, Sidak 0.33572
- landx 0.7, l=4: p 0.0049950, Sidak 0.47585
- top-mass bin, l=4: p 0.0069930, Sidak 0.59557
- mass 10.5-11 bin, lean: p 0.018868, Sidak 0.91432

## Pre-registered guess (recorded Dec 10, before the test)

- **"Counterclockwise dominant": can't tell, leaning against it as a sky effect.** The raw data are counterclockwise-dominant (p = 1.5698e-11 at 0.8), but the mirrored-image study shows a human bias of the same sign and size. After the published correction, 1.1838 percent ACW remains (p = 0.042093). That is below Land's 2.1 percent limit on a real excess and does not survive multiple comparisons.
- **"Layered, flipping between shells or sizes": weak hint, not supported at a meaningful level.** The top bin flips to CW in all three splits, with mass heterogeneity p = 0.038094 and size p = 0.054887. But the splits overlap, the voting bias is known to depend on size (Control B saw the same), and the dipole directions do not flip in any significant way.
- CW and CCW here are as seen from Earth. A galaxy that looks CW from here looks CCW from the far side, so a real effect would show as a dipole (CW excess on one side of the sky, ACW on the other). No such dipole was found.

## Leftovers to watch (near-misses, exact numbers, recheck in later data)

- Overall l=4 (16-lobe-scale pattern): p 0.052974. It is stronger under raw 0.7 (p 0.0019980), landx 0.7 (0.0049950), raw 0.8 (0.039960), Land 0.95 (0.051948), the top-mass bin (0.0069930) and the largest-size bin (0.048951). l=4 on a partial sky is sensitive to footprint edges and to the bias, so the next test is to recheck it in an independent survey with a different footprint.
- Top-mass bin (log M >= 11): CW lean, ACW share 0.488042 (lean p 0.095771); dipole p 0.094905; projection on the overall axis p 0.055944.
- Largest-size bin: dipole p 0.098901, projection p 0.062937.
- Farthest z shell (0.10625-0.31537): dipole p 0.13187, projection p 0.096903.
- Size-bin lean heterogeneity p 0.054887; z shell 2 lean p 0.064763; low-mass bin lean p 0.074647; size bin 3 lean p 0.14324; z shell 3 l=4 p 0.10290; landx 0.9 l=4 p 0.15485.
- Smallest-size bin ACW excess (p 0.0031659) and low-z shell ACW excess (p 0.027324). These are most likely the size-dependent voting bias, but they are worth tracking.
- Control B: handedness vs size (+0.17939) and axis ratio (-0.19399), p 0.021338 for the model overall.

## Caveats (honest)

- **The GZ1 table came from SDSS SkyServer (zooSpec), not from data.galaxyzoo.org.** The data.galaxyzoo.org download links point to an Amazon S3 host that is not on the allowed list. zooSpec is the same GZ1 spectroscopic table.
- **No Tempel 2014 filaments.** CDS/VizieR in Strasbourg was offline (an incident notice on vizier.cds.unistra.fr). The filament directions are my own 2D estimate, which is cruder, so the control, and especially the low-mass flip, is weaker than a Tempel-based test would be.
- **Handedness alone cannot fix the 3D spin axis.** The alignment control uses position angles only; handedness fixes only the line-of-sight sign.
- **The bias correction is crude.** It is one global threshold shift (Land et al. say themselves it may vary with redshift, magnitude and size), and it works by balancing counts, so a corrected net lean is not independent. The 0.7/0.9 "landx" shifts are my own interpolation.
- **SDSS covers about a quarter of the sky** (mainly the north cap plus equatorial stripes). Dipole and multipole axes are poorly pinned down, and higher multipoles can pick up footprint edges. The fits use the real positions, and the shuffle null keeps the footprint.
- **Shuffle p-values have floors** (1/2001 and 1/1001). The rotation null is a weaker check because it uses smaller overlaps.
- **There is one survey only.** The hypothesis also needs the same direction in an independent catalogue (for example a machine-classified or deeper survey). That was not tested here.

## Files

- RESULTS.md (this file), skymap.png (Mollweide map of residual handedness per coarse HEALPix pixel, nside 8, pixels with at least 30 galaxies; star = best-fit dipole axis CW side, X = antipode), SOURCES.md
- scripts/01_fetch_sdss.sh, 02_analysis.py, 03_skymap.py, 04_summary.py, 05_extra.py; outputs scripts/results.json, scripts/extra.json, scripts/fetch_log.txt
- data/gz1_ra*.csv (raw query results), data/derived_sample.csv.gz, data/primary_residuals.csv.gz

## Sources

See SOURCES.md for every URL queried. Papers: Lintott et al. 2011, MNRAS 410, 166 (GZ1 data release); Land et al. 2008, MNRAS 388, 1686, arXiv:0803.3247 (bias study and correction); Tempel & Libeskind 2013 and Tempel et al. 2014, MNRAS 438, 3465 (spin-filament alignment and filament catalogue, cited for method; catalogue not obtainable today).
