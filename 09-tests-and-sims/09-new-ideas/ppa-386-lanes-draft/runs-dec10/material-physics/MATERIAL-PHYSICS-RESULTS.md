# JX-PPA-040 (#386 lanes) material-physics six-tier run for the shaper bars

Run on (America/Los_Angeles). Scripts: runs-dec10/material-physics/mp_core.py (model), mp_run.py (runs), mp_report.py (this file). Full numbers: runs-dec10/material-physics/MATERIAL-PHYSICS-RESULTS.json. Source copies: runs-dec10/material-physics/sources/.
No spec, claim, drawing, filing card, original script or original result was edited (SHA-256 of runs_dec10.py, RUNS-DEC10-RESULTS.json and PPA-386-spec-v4-dec10.md are listed at the end). Nothing was built or bench-tested. Scores are ranking indexes, not dollars or days, and are not for the claims.

Labels: PUBLIC = a published figure with its source (section 11); DERIVED = arithmetic on published figures; ASSUMED = not from a source, stated plainly in section 2 and swept in section 8.

## 0. Short answer
- In the main run (all published figures, all assumptions at their stated values) a mixed bar wins 0 of the 18 case-tier cells. A single-material bar wins every cell: carbon steel in worst tiers 1-3, UHMW-PE in worst tiers 4-6 and in every mid and best tier.
- Material now matters in every tier, through four physical terms: wear life (replacement count and downtime), drag and drive energy, bar thickness needed for stiffness and heat (mass and material cost), and joining. The size of these terms is small next to the part counts of the original model, so the winner is often decided by gaps of a few thousandths. Exact gaps are in sections 4 and 9.
- The mix that comes closest is MIX-A: a carbon steel core with a UHMW-PE facing locked to it (not bonded), which wins 9 of 18 cells if its extra made parts (the facing piece and the locking feature) are counted at 0 and loses all 18 once they are counted at 0.25 or more of the original made-part weight. Break-even weights are in section 7.

## 1. Scoring formula (stated plainly)
Same grid as the Dec 10 run: bars 1, 2, 3, 4, 6, 8; fixed teeth or pins with 4, 8 or 16 levels; no sensing, Si photodiodes or LEDs on tips. The original performance function P0 (completed rebuilds per turn x width match x sensing credit) and the original made and bought part counts are reused unchanged. 79 bar designs in all (4 single materials and 4 mix families, each mix with its joint types and face thicknesses), times 72 configurations, times 3 cases.

Per bar, the physics (section 2 gives every input):
1. Drag. Coulomb passive thrust of the sand on the bar face per metre of bar: q = 0.5 x Kp x gamma x d^2, with Kp = cos^2(phi) / (cos(delta) x (1 - sqrt(sin(phi+delta) x sin(phi) / cos(delta)))^2) and delta the wall friction angle of the face material. At delta = 0 this gives 3.0 for phi = 30 deg, the Rankine value. Drag per bar F = q x L; mean face pressure p = 0.5 x Kp x gamma x d.
2. Wear. Depth rate of a face = k_s,PE x (relative abrasion of the material / 100) x p x v, with k_s,PE the UHMW-PE specific wear rate. Life = wear allowance (1.0 mm, ASSUMED) / depth rate. A thin face of thickness t_f below the allowance wears through to what is under it: life = t_f/rate_face + (allowance - t_f)/rate_under.
3. Stiffness. The bar is a simply supported beam of span L and section depth b = d + clearance. Deflection = 5 q L^4 / (384 EI) plus, for a bonded stack, the thermal bow kappa x L^2 / 8 from the free thermal strains of the layers (exact two-unknown solve for a multilayer, zero for a symmetric stack). Bending and thermal stresses are added in absolute value and must stay under strength / 2 at the peak bar temperature, with the published loss of UHMW-PE strength with temperature. The thickness is walked up in 0.5 mm steps from 3 mm until deflection is at most 0.5 mm and stress and temperature pass; that is the bar thickness used for mass and cost.
4. Heat. Peak bar temperature = case temperature + f_heat x q x v x L^2 / (8 x k x A), the end-clamped conduction rise from a share f_heat of the drag power, with k x A of the structural section; UHMW-PE parts must stay at or under 82.2 C and under the published limiting pressure-velocity of 0.105 MPa m/s.
5. Mass and cost. Mass = volume x density. Material cost = mass x published price per kg. Joining adds published fastener or adhesive cost and made-part features.

Per configuration (k bars), with wm the made-part weight of the case (3 / 2 / 1 as in the Dec 10 run), U = dollars per index unit (ASSUMED 20.0):
- events per year = k x hours / bar life; availability = max(0, 1 - events x replacement downtime / hours); downtime 2 h for a swapped piece, 8 h for a whole bar (ASSUMED).
- P = P0 x availability (and 0 if the bar design is infeasible).
- dollars per year = k x (material + joining) + drive energy + replacements x (replacement material + replacement made-part effort), drive energy = k x F x v / 0.5 x hours x 0.0952 dollars per kWh.
- Cost = made x wm + bought + (extra made parts of a mix) x wm + dollars / U. Speed S = made + extra made parts. Supply factor sc = 1 + highest USGS net import reliance among the materials used (as before).
- Tier 1 = P / Cost. Tier 2 = 1 / (Cost + S), and 0 unless P is at least P of the single carbon steel bar with fixed teeth and no sensing in that case. Tier 3 = P / (Cost x S). Tiers 4, 5, 6 = tiers 1, 2, 3 divided by sc.
- Cases: worst, mid, best keep the Dec 10 values for fill time constant (0.5 / 0.2 / 0.05) and wm (3 / 2 / 1) and now also set the duty, ASSUMED: bed depth d = 0.05 / 0.03 / 0.02 m, bar speed v = 1.0 / 0.5 / 0.2 m/s, service hours per year = 6000 / 4000 / 2000, bar and coolant temperature 70 / 50 / 30 C. Worst is the hardest duty.

Regression check: with every physics term switched off, the new code reproduces all 18 original tier winners and performances (all match = True).

## 2. Inputs
| Input | Value | Label and source |
|---|---|---|
| Carbon steel (AISI 1018 cold drawn) | density 7.87 g/cc, E 200 GPa, yield 370 MPa, k 51.9 W/m-K, CTE 11.5 um/m-C, Brinell 126, U.S. net import reliance 13 % | PUBLIC: MatWeb 1018 cold drawn and 1018 hot rolled sheets; USGS MCS 2026 Iron and Steel |
| Stainless steel 304 | density 8.00 g/cc, E 193 GPa, yield at least 205 MPa, k 16.2 W/m-K, CTE 17.3 um/m-C, reliance 79 % (chromium) | PUBLIC: MatWeb 304 annealed sheet; USGS MCS 2026 Chromium |
| Aluminum 6061-T6 | density 2.70 g/cc, E 68.9 GPa, yield 276 MPa, k 167 W/m-K, CTE 23.6 um/m-C, Brinell 95, UTS 310 MPa at 24 C and 290 MPa at 100 C, reliance 60 % | PUBLIC: MatWeb 6061-T6; USGS MCS 2026 Aluminum |
| UHMW-PE (TIVAR 1000) | specific gravity 0.930, flexural modulus 0.600 GPa, flexural strength 24.1 MPa, tensile strength 40.0 MPa at room temperature and 2.76 MPa at 65 C, CTE 198 um/m-C, k 0.409 W/m-K, long-term service limit 82.2 C, limiting PV 0.105 MPa m/s, reliance 0 (no USGS figure) | PUBLIC: TIVAR 1000 sheet |
| Price per kg (small quantity retail) | carbon steel 11.6142, stainless 26.6056, aluminum 33.3963, UHMW-PE 20.4147 dollars per kg | DERIVED from published vendor prices: Online Metals 0.5 x 2 in bars, 24 in length, price over weight (36.35 dollars / 6.9 lb; 83.27 / 6.9 lb; 35.75 / 2.36 lb); ePlastics 1.000 x 24 x 48 in UHMW sheet 358.41 dollars at 0.930 g/cc |
| Sand | bulk weight 90 lb/ft3 = 14137.8717 N/m3 (dry sand 80-100 lb/ft3) | PUBLIC: Engineering Toolbox densities (bulk figure, its page cautions bulk versus solid density) |
| Sand internal friction angle phi | 30 deg | ASSUMED (inside the 30 to 35 deg repose range used in the Dec 10 sandpile runs) |
| Wall friction angle of sand on the face | carbon steel 23.0, stainless 20.5, UHMW-PE 26.5 deg; aluminum set equal to carbon steel (23.0) deg | PUBLIC but read off a chart: Lanzerstorfer et al. 2021, Figure 4, silica sand F38 at a wall normal stress of about 2000 Pa (S235JR, 1.4301, PE-UHMW), reading uncertainty about 1 deg. The paper states in words that for the coarser silica sand the UHMW-PE wall friction was higher than the steel. Aluminum: ASSUMED equal to carbon steel, no figure found |
| Relative sand abrasion volume loss, UHMW-PE = 100 | carbon steel 160 (published); stainless 360 (DERIVED: 316 stainless about 36 mm3 against UHMW-PE about 10 mm3 read off the Budinski dry sand rubber wheel chart, 3.6 x 100); aluminum 212.2105 (ASSUMED: Archard wear inversely proportional to Brinell hardness, 160 x 126 / 95) | PUBLIC: Redco UHMW engineering data (sand slurry); Curbell white paper Figure 9 after Budinski 1997 (chart read, reading uncertainty about 3 mm3). The TIVAR sheet gives a different sand slurry index: 1018 steel = 100, UHMW-PE = 10; that scale is run in section 8 |
| Absolute wear coefficient of UHMW-PE k_s | 1.785169e-14 m3/(N m) | DERIVED: about 10 mm3 (chart read) over 130 N and 4309 m, which are the ASTM G65 procedure A load and distance (6000 revolutions of a 228.6 mm wheel); the procedure used in the Curbell figure is not stated, so procedure A is ASSUMED. Swept x10 and x0.1 in section 8 |
| Wear allowance before a bar is replaced | 1.0 mm | ASSUMED |
| Bar geometry | span L = 0.30 m, section depth b = d + 0.02 m, allowed deflection 0.5 mm, minimum thickness 3 mm, safety factor 2, end supports simply supported, thermal reference 20 C, edge strip width 10 mm | ASSUMED |
| Frictional heat share into the bar f_heat | 0.01 of the drag power, end-clamped conduction | ASSUMED; swept 0.001 and 0.05 |
| UHMW-PE strength at temperature | straight line from 40.0 MPa at 23 C to 2.76 MPa at 65 C, held at 65 C value above that up to 82.2 C; modulus not reduced | PUBLIC end points; the line and the held value are ASSUMED; modulus at temperature not found |
| Joining: bolted | M5 flat head socket screws at 8.77 dollars per 100, two per piece; slotted, so the face carries no bending; minimum face 10 mm (published range 10-12 mm for countersunk bolts) | PUBLIC: AFT Fasteners M5 x 20 flat socket caps; OKD Polimer UHMW-PE installation guide. Two screws per piece: ASSUMED (published spacing 250-400 mm on a 0.30 m piece) |
| Joining: bonded | epoxy at 42.09 dollars per 50 mL cartridge, bond line 0.2 mm, one face or two faces; the face is then part of the bending stack and the thermal mismatch stress is checked; lap shear of epoxies on flame-treated UHMW-PE to cold rolled steel 650-750 psi | PUBLIC: Hillas 3M DP460 price (DP460 is not on the Garland adhesive list, its use on UHMW-PE is ASSUMED); Garland bonding page for the lap shear. Bond line: ASSUMED |
| Joining: locked | dovetail or captured groove, no consumables, face free to slide, minimum face 2 mm | ASSUMED (no published cost, minimum or behavior found); treated as the bolted case without fasteners |
| Extra made parts of a mix | 2 per bar (the facing, edge or zone piece, and the joining feature) in bolted, bonded and locked, counted at the made-part weight of the case | DERIVED from the original model terms; weight swept from 0 to 1 in section 7 |
| Replacement downtime | 2 h for a swapped piece, 8 h for a whole bar | ASSUMED |
| Dollars per index unit U | 20.0 | ASSUMED; swept 1, 5 and 80 |
| Drive efficiency | 0.5 | ASSUMED |
| Electricity | 0.0952 dollars per kWh (U.S. industrial, Sept 2026) | PUBLIC: EIA Electric Power Monthly Table 5.6.A |
| Supply (USGS net import reliance) | as in the Dec 10 run: carbon steel 13 %, stainless 79 %, aluminum 60 %, UHMW-PE 0, Si photodiodes 50 %, LEDs 100 % | PUBLIC: USGS MCS 2026 (files in runs-dec10/usgs/) |
| Mix zone shares | MIX-C steel smooth zone and UHMW-PE notched zone each half of the length, zones sized separately and spliced; MIX-D steel teeth on half the length | ASSUMED |

Not found, not used: a published bonded-joint cost of UHMW-PE to steel beyond the adhesive price; a published wear rate of aluminum or stainless in sand against UHMW-PE in the same test; a published wall friction angle of sand on aluminum; UHMW-PE modulus at 50 C or above. Where a number was needed it is labeled ASSUMED above.

## 3. What each bar is, per case (bar level)
Columns: structural thickness (mm; for MIX-C steel zone / UHMW-PE zone), mass of one bar (kg), material dollars, joining dollars, extra made parts, life (hours of service to the wear allowance), drag of one bar (N), peak temperature (C), deflection (mm), highest import reliance of the bar materials (%). Infeasible means no thickness met deflection, stress, temperature or PV.

| Case | Bar | Thickness mm | Mass kg | Material $ | Join $ | Extra made | Life h | Drag N | Peak C | Defl mm | Reliance % |
|---|---|---|---|---|---|---|---|---|---|---|---|
| worst | CS | 3.0 | 0.4958 | 5.7584 | 0.0000 | 0 | 3935.2 | 37.0696 | 71.28 | 0.4137 | 13 |
| worst | SS | 3.0 | 0.5040 | 13.4092 | 0.0000 | 0 | 1959.7 | 33.0840 | 73.65 | 0.3826 | 79 |
| worst | AL | 4.5 | 0.2552 | 8.5211 | 0.0000 | 0 | 2967.0 | 37.0696 | 70.26 | 0.3558 | 60 |
| worst | PE | 47.5 | 0.9277 | 18.9382 | 0.0000 | 0 | 5293.5 | 44.0930 | 82.16 | 0.0413 | 0 |
| worst | MIX-A bolted 1-sided face 10 mm | 3.0 | 0.6911 | 9.7454 | 0.1754 | 2 | 5293.5 | 44.0930 | 71.52 | 0.4921 | 13 |
| worst | MIX-A locked 1-sided face 2 mm | 3.0 | 0.5349 | 6.5558 | 0.0000 | 2 | 5293.5 | 44.0930 | 71.52 | 0.4921 | 13 |
| worst | MIX-A bonded 1-sided face 1 mm | infeasible: no core thickness meets deflection, stress or temperature, or PV limit | | | | | | | | | |
| worst | MIX-A bonded 2-sided face 2 mm | infeasible: no core thickness meets deflection, stress or temperature, or PV limit | | | | | | | | | |
| worst | MIX-B locked steel edge 3 mm | 47.5 | 0.9985 | 19.7609 | 0.0000 | 2 | 3935.2 | 44.0930 | 82.16 | 0.0413 | 13 |
| worst | MIX-D locked steel teeth 3 mm | 47.5 | 0.9631 | 19.3495 | 0.0000 | 2 | 3935.2 | 44.0930 | 82.16 | 0.0413 | 13 |
| worst | MIX-C locked steel smooth zone + UHMW-PE notched zone | 3.0 / 21.0 | 0.4530 | 7.0656 | 0.0000 | 2 | 3935.2 | 40.5813 | 76.88 | 0.4465 | 13 |
| mid | CS | 3.0 | 0.3541 | 4.1132 | 0.0000 | 0 | 13117.5 | 13.3451 | 50.32 | 0.2085 | 13 |
| mid | SS | 3.0 | 0.3600 | 9.5780 | 0.0000 | 0 | 6532.3 | 11.9102 | 50.92 | 0.1928 | 79 |
| mid | AL | 3.5 | 0.1418 | 4.7339 | 0.0000 | 0 | 9890.2 | 13.3451 | 50.09 | 0.3812 | 60 |
| mid | PE | 16.5 | 0.2302 | 4.6990 | 0.0000 | 0 | 17644.9 | 15.8735 | 58.82 | 0.4969 | 0 |
| mid | MIX-A bolted 1-sided face 10 mm | 3.0 | 0.4936 | 6.9610 | 0.1754 | 2 | 17644.9 | 15.8735 | 50.38 | 0.2480 | 13 |
| mid | MIX-A locked 1-sided face 2 mm | 3.0 | 0.3820 | 4.6827 | 0.0000 | 2 | 17644.9 | 15.8735 | 50.38 | 0.2480 | 13 |
| mid | MIX-A bonded 1-sided face 1 mm | 3.0 | 0.3681 | 4.3980 | 2.5254 | 2 | 17644.9 | 15.8735 | 50.38 | 0.4135 | 13 |
| mid | MIX-A bonded 2-sided face 2 mm | 3.0 | 0.4099 | 5.2523 | 5.0508 | 2 | 17644.9 | 15.8735 | 50.38 | 0.2396 | 13 |
| mid | MIX-B locked steel edge 3 mm | 16.5 | 0.3010 | 5.5216 | 0.0000 | 2 | 13117.5 | 15.8735 | 58.82 | 0.4969 | 13 |
| mid | MIX-D locked steel teeth 3 mm | 16.5 | 0.2656 | 5.1103 | 0.0000 | 2 | 13117.5 | 15.8735 | 58.82 | 0.4969 | 13 |
| mid | MIX-C locked steel smooth zone + UHMW-PE notched zone | 3.0 / 15.0 | 0.2817 | 4.1925 | 0.0000 | 2 | 13117.5 | 14.6093 | 52.43 | 0.4363 | 13 |
| best | CS | 3.0 | 0.2833 | 3.2905 | 0.0000 | 0 | 49190.5 | 5.9311 | 30.07 | 0.1158 | 13 |
| best | SS | 3.0 | 0.2880 | 7.6624 | 0.0000 | 0 | 24496.2 | 5.2934 | 30.20 | 0.1071 | 79 |
| best | AL | 3.0 | 0.0972 | 3.2461 | 0.0000 | 0 | 37088.1 | 5.9311 | 30.02 | 0.3363 | 60 |
| best | PE | 14.0 | 0.1562 | 3.1896 | 0.0000 | 0 | 66168.2 | 7.0549 | 32.31 | 0.4519 | 0 |
| best | MIX-A bolted 1-sided face 10 mm | 3.0 | 0.3949 | 5.5688 | 0.1754 | 2 | 66168.2 | 7.0549 | 30.08 | 0.1378 | 13 |
| best | MIX-A locked 1-sided face 2 mm | 3.0 | 0.3056 | 3.7462 | 0.0000 | 2 | 66168.2 | 7.0549 | 30.08 | 0.1378 | 13 |
| best | MIX-A bonded 1-sided face 1 mm | 3.0 | 0.2945 | 3.5184 | 2.0203 | 2 | 66168.2 | 7.0549 | 30.08 | 0.1926 | 13 |
| best | MIX-A bonded 2-sided face 2 mm | 3.0 | 0.3280 | 4.2019 | 4.0406 | 2 | 66168.2 | 7.0549 | 30.08 | 0.1331 | 13 |
| best | MIX-B locked steel edge 3 mm | 14.0 | 0.2271 | 4.0122 | 0.0000 | 2 | 49190.5 | 7.0549 | 32.31 | 0.4519 | 13 |
| best | MIX-D locked steel teeth 3 mm | 14.0 | 0.1917 | 3.6009 | 0.0000 | 2 | 49190.5 | 7.0549 | 32.31 | 0.4519 | 13 |
| best | MIX-C locked steel smooth zone + UHMW-PE notched zone | 3.0 / 13.0 | 0.2142 | 3.1262 | 0.0000 | 2 | 49190.5 | 6.4930 | 30.62 | 0.3440 | 13 |

Reading: the carbon steel, stainless and aluminum bars are set by the 3 mm minimum thickness or close to it (stiffness is no limit); UHMW-PE needs 14.0 / 16.5 / 47.5 mm (best / mid / worst) for the same deflection and, in the worst case, is set by the 82.2 C limit (peak 82.16 C), so heat conduction through a plastic bar is a real size driver. The list of bonded steel-core stacks with a UHMW-PE face has no feasible variant in: worst (the thermal mismatch stress of the face exceeds the strength left in the plastic at that temperature) and has at least one feasible variant in: mid, best. UHMW-PE faces draw 1.1895 times the drag of steel faces, because its wall friction angle in sand is higher (26.5 against 23.0 deg), the opposite of the dry sliding friction on steel quoted on the sheets (0.12 on the TIVAR sheet, kinetic 0.12-0.20 on the Redco sheet).

## 4. Winners per tier, full grid of 72 configurations and 79 bar designs
Gap = best mix minus best single material. A negative gap means the single material wins.

| Case | Tier | Winner (score) | Best single material | Best mix | Gap |
|---|---|---|---|---|---|
| worst | 1 cheapest-best | CS @ 1 bar(s), pins 16, Si photodiodes on tips = 0.0842 | CS @ 1 bar(s), pins 16, Si photodiodes on tips = 0.0842 | MIX-A locked 1-sided face 2 mm @ 1 bar(s), pins 16, Si photodiodes on tips = 0.0667 | -0.0175 |
| worst | 2 cheapest-fastest | CS @ 1 bar(s), fixed teeth, none = 0.0745 | CS @ 1 bar(s), fixed teeth, none = 0.0745 | MIX-A locked 1-sided face 2 mm @ 1 bar(s), fixed teeth, none = 0.0493 | -0.0252 |
| worst | 3 cheapest-fastest-best | CS @ 1 bar(s), fixed teeth, Si photodiodes on tips = 0.0820 | CS @ 1 bar(s), fixed teeth, Si photodiodes on tips = 0.0820 | MIX-A locked 1-sided face 2 mm @ 1 bar(s), fixed teeth, Si photodiodes on tips = 0.0205 | -0.0616 |
| worst | 4 cheapest-best, US supply | PE @ 1 bar(s), pins 16, none = 0.0733 | PE @ 1 bar(s), pins 16, none = 0.0733 | MIX-A locked 1-sided face 2 mm @ 1 bar(s), pins 16, none = 0.0517 | -0.0216 |
| worst | 5 cheapest-fastest, US supply | PE @ 1 bar(s), fixed teeth, none = 0.0717 | PE @ 1 bar(s), fixed teeth, none = 0.0717 | MIX-A locked 1-sided face 2 mm @ 1 bar(s), fixed teeth, none = 0.0436 | -0.0281 |
| worst | 6 cheapest-fastest-best, US supply | PE @ 1 bar(s), fixed teeth, none = 0.0732 | PE @ 1 bar(s), fixed teeth, none = 0.0732 | MIX-A locked 1-sided face 2 mm @ 1 bar(s), fixed teeth, none = 0.0162 | -0.0570 |
| mid | 1 cheapest-best | PE @ 1 bar(s), fixed teeth, none = 0.2729 | PE @ 1 bar(s), fixed teeth, none = 0.2729 | MIX-A locked 1-sided face 2 mm @ 1 bar(s), pins 16, Si photodiodes on tips = 0.1612 | -0.1117 |
| mid | 2 cheapest-fastest | PE @ 1 bar(s), fixed teeth, none = 0.1655 | PE @ 1 bar(s), fixed teeth, none = 0.1655 | MIX-A locked 1-sided face 2 mm @ 1 bar(s), fixed teeth, none = 0.0834 | -0.0821 |
| mid | 3 cheapest-fastest-best | PE @ 1 bar(s), fixed teeth, none = 0.2729 | PE @ 1 bar(s), fixed teeth, none = 0.2729 | MIX-A locked 1-sided face 2 mm @ 1 bar(s), fixed teeth, Si photodiodes on tips = 0.0522 | -0.2207 |
| mid | 4 cheapest-best, US supply | PE @ 1 bar(s), fixed teeth, none = 0.2729 | PE @ 1 bar(s), fixed teeth, none = 0.2729 | MIX-A locked 1-sided face 2 mm @ 1 bar(s), fixed teeth, none = 0.1354 | -0.1374 |
| mid | 5 cheapest-fastest, US supply | PE @ 1 bar(s), fixed teeth, none = 0.1655 | PE @ 1 bar(s), fixed teeth, none = 0.1655 | MIX-A locked 1-sided face 2 mm @ 1 bar(s), fixed teeth, none = 0.0738 | -0.0917 |
| mid | 6 cheapest-fastest-best, US supply | PE @ 1 bar(s), fixed teeth, none = 0.2729 | PE @ 1 bar(s), fixed teeth, none = 0.2729 | MIX-A locked 1-sided face 2 mm @ 1 bar(s), fixed teeth, none = 0.0451 | -0.2277 |
| best | 1 cheapest-best | PE @ 4 bar(s), fixed teeth, none = 0.7995 | PE @ 4 bar(s), fixed teeth, none = 0.7995 | MIX-C locked steel smooth zone + UHMW-PE notched zone @ 3 bar(s), fixed teeth, none = 0.3716 | -0.4278 |
| best | 2 cheapest-fastest | PE @ 1 bar(s), fixed teeth, none = 0.2369 | PE @ 1 bar(s), fixed teeth, none = 0.2369 | MIX-C locked steel smooth zone + UHMW-PE notched zone @ 1 bar(s), fixed teeth, none = 0.1216 | -0.1153 |
| best | 3 cheapest-fastest-best | PE @ 1 bar(s), fixed teeth, none = 0.4656 | PE @ 1 bar(s), fixed teeth, none = 0.4656 | MIX-C locked steel smooth zone + UHMW-PE notched zone @ 1 bar(s), fixed teeth, none = 0.0957 | -0.3699 |
| best | 4 cheapest-best, US supply | PE @ 4 bar(s), fixed teeth, none = 0.7995 | PE @ 4 bar(s), fixed teeth, none = 0.7995 | MIX-C locked steel smooth zone + UHMW-PE notched zone @ 3 bar(s), fixed teeth, none = 0.3289 | -0.4706 |
| best | 5 cheapest-fastest, US supply | PE @ 1 bar(s), fixed teeth, none = 0.2369 | PE @ 1 bar(s), fixed teeth, none = 0.2369 | MIX-C locked steel smooth zone + UHMW-PE notched zone @ 1 bar(s), fixed teeth, none = 0.1076 | -0.1293 |
| best | 6 cheapest-fastest-best, US supply | PE @ 1 bar(s), fixed teeth, none = 0.4656 | PE @ 1 bar(s), fixed teeth, none = 0.4656 | MIX-C locked steel smooth zone + UHMW-PE notched zone @ 1 bar(s), fixed teeth, none = 0.0847 | -0.3809 |

### 4.1 What drives each cell, in 1 bar fixed teeth no sensing
Components of Cost in index units: base = made x wm + bought; extra = extra made parts x wm; mat+join = (material + joining dollars) / U; energy = drive energy dollars / U; replace = replacement dollars / U. Availability multiplies P.

| Case | Bar | P0 | Availability | P | base | extra | mat+join | energy | replace | Cost | Reliance % |
|---|---|---|---|---|---|---|---|---|---|---|---|
| worst | CS | 0.9482 | 0.9980 | 0.9463 | 5.0000 | 0.0000 | 0.2879 | 2.1174 | 5.0130 | 12.4184 | 13 |
| worst | SS | 0.9482 | 0.9959 | 0.9443 | 5.0000 | 0.0000 | 0.6705 | 1.8898 | 11.2378 | 18.7981 | 79 |
| worst | AL | 0.9482 | 0.9973 | 0.9456 | 5.0000 | 0.0000 | 0.4261 | 2.1174 | 6.9282 | 14.4717 | 60 |
| worst | PE | 0.9482 | 0.9985 | 0.9468 | 5.0000 | 0.0000 | 0.9469 | 2.5186 | 4.4737 | 12.9392 | 0 |
| worst | MIX-A locked 1-sided face 2 mm | 0.9482 | 0.9996 | 0.9478 | 5.0000 | 6.0000 | 0.3278 | 2.5186 | 3.4456 | 17.2920 | 13 |
| worst | MIX-C locked steel smooth zone + UHMW-PE notched zone | 0.9482 | 0.9995 | 0.9477 | 5.0000 | 6.0000 | 0.3533 | 2.3180 | 4.7935 | 18.4648 | 13 |
| mid | CS | 1.3769 | 0.9994 | 1.3761 | 4.0000 | 0.0000 | 0.2057 | 0.2541 | 0.6726 | 5.1323 | 13 |
| mid | SS | 1.3769 | 0.9988 | 1.3752 | 4.0000 | 0.0000 | 0.4789 | 0.2268 | 1.5179 | 6.2236 | 79 |
| mid | AL | 1.3769 | 0.9992 | 1.3758 | 4.0000 | 0.0000 | 0.2367 | 0.2541 | 0.9046 | 5.3954 | 60 |
| mid | PE | 1.3769 | 0.9995 | 1.3763 | 4.0000 | 0.0000 | 0.2349 | 0.3022 | 0.5067 | 5.0438 | 0 |
| mid | MIX-A locked 1-sided face 2 mm | 1.3769 | 0.9999 | 1.3767 | 4.0000 | 4.0000 | 0.2341 | 0.3022 | 0.4598 | 8.9962 | 13 |
| mid | MIX-C locked steel smooth zone + UHMW-PE notched zone | 1.3769 | 0.9998 | 1.3767 | 4.0000 | 4.0000 | 0.2096 | 0.2782 | 0.6412 | 9.1290 | 13 |
| best | CS | 1.5000 | 0.9998 | 1.4997 | 3.0000 | 0.0000 | 0.1645 | 0.0226 | 0.0473 | 3.2345 | 13 |
| best | SS | 1.5000 | 0.9997 | 1.4995 | 3.0000 | 0.0000 | 0.3831 | 0.0202 | 0.1129 | 3.5162 | 79 |
| best | AL | 1.5000 | 0.9998 | 1.4996 | 3.0000 | 0.0000 | 0.1623 | 0.0226 | 0.0627 | 3.2476 | 60 |
| best | PE | 1.5000 | 0.9999 | 1.4998 | 3.0000 | 0.0000 | 0.1595 | 0.0269 | 0.0350 | 3.2214 | 0 |
| best | MIX-A locked 1-sided face 2 mm | 1.5000 | 1.0000 | 1.4999 | 3.0000 | 2.0000 | 0.1873 | 0.0269 | 0.0309 | 5.2451 | 13 |
| best | MIX-C locked steel smooth zone + UHMW-PE notched zone | 1.5000 | 1.0000 | 1.4999 | 3.0000 | 2.0000 | 0.1563 | 0.0247 | 0.0440 | 5.2250 | 13 |

## 5. Requested configurations, six tiers, worst / mid / best
Columns: P (with availability), Cost, custom parts, reliance %, then the six tier scores. Best mix = the highest scoring mix in that cell, with its name in the line below the table.

**1 bar(s), fixed teeth, sensing: none**

| Material | Case | P | Cost | Custom | Reliance % | T1 | T2 | T3 | T4 | T5 | T6 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| carbon steel (AISI 1018 cold drawn) | worst | 0.9463 | 12.4184 | 1.0 | 13 | 0.0762 | 0.0745 | 0.0762 | 0.0674 | 0.0660 | 0.0674 |
| carbon steel (AISI 1018 cold drawn) | mid | 1.3761 | 5.1323 | 1.0 | 13 | 0.2681 | 0.1631 | 0.2681 | 0.2373 | 0.1443 | 0.2373 |
| carbon steel (AISI 1018 cold drawn) | best | 1.4997 | 3.2345 | 1.0 | 13 | 0.4637 | 0.2362 | 0.4637 | 0.4103 | 0.2090 | 0.4103 |
| stainless steel 304 | worst | 0.9443 | 18.7981 | 1.0 | 79 | 0.0502 | 0.0000 | 0.0502 | 0.0281 | 0.0000 | 0.0281 |
| stainless steel 304 | mid | 1.3752 | 6.2236 | 1.0 | 79 | 0.2210 | 0.0000 | 0.2210 | 0.1234 | 0.0000 | 0.1234 |
| stainless steel 304 | best | 1.4995 | 3.5162 | 1.0 | 79 | 0.4264 | 0.0000 | 0.4264 | 0.2382 | 0.0000 | 0.2382 |
| aluminum 6061-T6 | worst | 0.9456 | 14.4717 | 1.0 | 60 | 0.0653 | 0.0000 | 0.0653 | 0.0408 | 0.0000 | 0.0408 |
| aluminum 6061-T6 | mid | 1.3758 | 5.3954 | 1.0 | 60 | 0.2550 | 0.0000 | 0.2550 | 0.1594 | 0.0000 | 0.1594 |
| aluminum 6061-T6 | best | 1.4996 | 3.2476 | 1.0 | 60 | 0.4618 | 0.0000 | 0.4618 | 0.2886 | 0.0000 | 0.2886 |
| UHMW-PE | worst | 0.9468 | 12.9392 | 1.0 | 0 | 0.0732 | 0.0717 | 0.0732 | 0.0732 | 0.0717 | 0.0732 |
| UHMW-PE | mid | 1.3763 | 5.0438 | 1.0 | 0 | 0.2729 | 0.1655 | 0.2729 | 0.2729 | 0.1655 | 0.2729 |
| UHMW-PE | best | 1.4998 | 3.2214 | 1.0 | 0 | 0.4656 | 0.2369 | 0.4656 | 0.4656 | 0.2369 | 0.4656 |
| best mix per tier | worst | | | | | 0.0548 | 0.0493 | 0.0183 | 0.0485 | 0.0436 | 0.0162 |
| best mix per tier | mid | | | | | 0.1530 | 0.0834 | 0.0510 | 0.1354 | 0.0738 | 0.0451 |
| best mix per tier | best | | | | | 0.2871 | 0.1216 | 0.0957 | 0.2540 | 0.1076 | 0.0847 |

- best mix per tier, worst: T1 MIX-A locked 1-sided face 2 mm; T2 MIX-A locked 1-sided face 2 mm; T3 MIX-A locked 1-sided face 2 mm; T4 MIX-A locked 1-sided face 2 mm; T5 MIX-A locked 1-sided face 2 mm; T6 MIX-A locked 1-sided face 2 mm
- best mix per tier, mid: T1 MIX-A locked 1-sided face 2 mm; T2 MIX-A locked 1-sided face 2 mm; T3 MIX-A locked 1-sided face 2 mm; T4 MIX-A locked 1-sided face 2 mm; T5 MIX-A locked 1-sided face 2 mm; T6 MIX-A locked 1-sided face 2 mm
- best mix per tier, best: T1 MIX-C locked steel smooth zone + UHMW-PE notched zone; T2 MIX-C locked steel smooth zone + UHMW-PE notched zone; T3 MIX-C locked steel smooth zone + UHMW-PE notched zone; T4 MIX-C locked steel smooth zone + UHMW-PE notched zone; T5 MIX-C locked steel smooth zone + UHMW-PE notched zone; T6 MIX-C locked steel smooth zone + UHMW-PE notched zone

**2 bar(s), fixed teeth, sensing: none**

| Material | Case | P | Cost | Custom | Reliance % | T1 | T2 | T3 | T4 | T5 | T6 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| carbon steel (AISI 1018 cold drawn) | worst | 1.1756 | 22.8368 | 2.0 | 13 | 0.0515 | 0.0403 | 0.0257 | 0.0456 | 0.0356 | 0.0228 |
| carbon steel (AISI 1018 cold drawn) | mid | 2.1379 | 8.2647 | 2.0 | 13 | 0.2587 | 0.0974 | 0.1293 | 0.2289 | 0.0862 | 0.1145 |
| carbon steel (AISI 1018 cold drawn) | best | 2.9789 | 4.4689 | 2.0 | 13 | 0.6666 | 0.1546 | 0.3333 | 0.5899 | 0.1368 | 0.2949 |
| stainless steel 304 | worst | 1.1708 | 35.5961 | 2.0 | 79 | 0.0329 | 0.0266 | 0.0164 | 0.0184 | 0.0149 | 0.0092 |
| stainless steel 304 | mid | 2.1353 | 10.4472 | 2.0 | 79 | 0.2044 | 0.0803 | 0.1022 | 0.1142 | 0.0449 | 0.0571 |
| stainless steel 304 | best | 2.9779 | 5.0324 | 2.0 | 79 | 0.5917 | 0.1422 | 0.2959 | 0.3306 | 0.0794 | 0.1653 |
| aluminum 6061-T6 | worst | 1.1741 | 26.9434 | 2.0 | 60 | 0.0436 | 0.0346 | 0.0218 | 0.0272 | 0.0216 | 0.0136 |
| aluminum 6061-T6 | mid | 2.1371 | 8.7908 | 2.0 | 60 | 0.2431 | 0.0927 | 0.1216 | 0.1519 | 0.0579 | 0.0760 |
| aluminum 6061-T6 | best | 2.9786 | 4.4951 | 2.0 | 60 | 0.6626 | 0.1540 | 0.3313 | 0.4141 | 0.0962 | 0.2071 |
| UHMW-PE | worst | 1.1769 | 23.8785 | 2.0 | 0 | 0.0493 | 0.0386 | 0.0246 | 0.0493 | 0.0386 | 0.0246 |
| UHMW-PE | mid | 2.1386 | 8.0877 | 2.0 | 0 | 0.2644 | 0.0991 | 0.1322 | 0.2644 | 0.0991 | 0.1322 |
| UHMW-PE | best | 2.9791 | 4.4428 | 2.0 | 0 | 0.6706 | 0.1552 | 0.3353 | 0.6706 | 0.1552 | 0.3353 |
| best mix per tier | worst | | | | | 0.0362 | 0.0259 | 0.0060 | 0.0320 | 0.0229 | 0.0053 |
| best mix per tier | mid | | | | | 0.1338 | 0.0455 | 0.0223 | 0.1184 | 0.0402 | 0.0197 |
| best mix per tier | best | | | | | 0.3526 | 0.0692 | 0.0588 | 0.3120 | 0.0612 | 0.0520 |

- best mix per tier, worst: T1 MIX-A locked 1-sided face 2 mm; T2 MIX-A locked 1-sided face 2 mm; T3 MIX-A locked 1-sided face 2 mm; T4 MIX-A locked 1-sided face 2 mm; T5 MIX-A locked 1-sided face 2 mm; T6 MIX-A locked 1-sided face 2 mm
- best mix per tier, mid: T1 MIX-A locked 1-sided face 2 mm; T2 MIX-A locked 1-sided face 2 mm; T3 MIX-A locked 1-sided face 2 mm; T4 MIX-A locked 1-sided face 2 mm; T5 MIX-A locked 1-sided face 2 mm; T6 MIX-A locked 1-sided face 2 mm
- best mix per tier, best: T1 MIX-C locked steel smooth zone + UHMW-PE notched zone; T2 MIX-C locked steel smooth zone + UHMW-PE notched zone; T3 MIX-C locked steel smooth zone + UHMW-PE notched zone; T4 MIX-C locked steel smooth zone + UHMW-PE notched zone; T5 MIX-C locked steel smooth zone + UHMW-PE notched zone; T6 MIX-C locked steel smooth zone + UHMW-PE notched zone

**4 bar(s), fixed teeth, sensing: none**

| Material | Case | P | Cost | Custom | Reliance % | T1 | T2 | T3 | T4 | T5 | T6 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| carbon steel (AISI 1018 cold drawn) | worst | 1.3164 | 43.6735 | 4.0 | 13 | 0.0301 | 0.0210 | 0.0075 | 0.0267 | 0.0186 | 0.0067 |
| carbon steel (AISI 1018 cold drawn) | mid | 2.7817 | 14.5293 | 4.0 | 13 | 0.1915 | 0.0540 | 0.0479 | 0.1694 | 0.0478 | 0.0424 |
| carbon steel (AISI 1018 cold drawn) | best | 5.5040 | 6.9378 | 4.0 | 13 | 0.7933 | 0.0914 | 0.1983 | 0.7021 | 0.0809 | 0.1755 |
| stainless steel 304 | worst | 1.3055 | 69.1923 | 4.0 | 79 | 0.0189 | 0.0137 | 0.0047 | 0.0105 | 0.0076 | 0.0026 |
| stainless steel 304 | mid | 2.7748 | 18.8944 | 4.0 | 79 | 0.1469 | 0.0437 | 0.0367 | 0.0820 | 0.0244 | 0.0205 |
| stainless steel 304 | best | 5.5004 | 8.0648 | 4.0 | 79 | 0.6820 | 0.0829 | 0.1705 | 0.3810 | 0.0463 | 0.0953 |
| aluminum 6061-T6 | worst | 1.3129 | 51.8867 | 4.0 | 60 | 0.0253 | 0.0179 | 0.0063 | 0.0158 | 0.0112 | 0.0040 |
| aluminum 6061-T6 | mid | 2.7795 | 15.5816 | 4.0 | 60 | 0.1784 | 0.0511 | 0.0446 | 0.1115 | 0.0319 | 0.0279 |
| aluminum 6061-T6 | best | 5.5028 | 6.9903 | 4.0 | 60 | 0.7872 | 0.0910 | 0.1968 | 0.4920 | 0.0569 | 0.1230 |
| UHMW-PE | worst | 1.3192 | 45.7569 | 4.0 | 0 | 0.0288 | 0.0201 | 0.0072 | 0.0288 | 0.0201 | 0.0072 |
| UHMW-PE | mid | 2.7834 | 14.1753 | 4.0 | 0 | 0.1964 | 0.0550 | 0.0491 | 0.1964 | 0.0550 | 0.0491 |
| UHMW-PE | best | 5.5049 | 6.8856 | 4.0 | 0 | 0.7995 | 0.0919 | 0.1999 | 0.7995 | 0.0919 | 0.1999 |
| best mix per tier | worst | | | | | 0.0210 | 0.0133 | 0.0017 | 0.0186 | 0.0118 | 0.0015 |
| best mix per tier | mid | | | | | 0.0930 | 0.0238 | 0.0077 | 0.0823 | 0.0211 | 0.0069 |
| best mix per tier | best | | | | | 0.3696 | 0.0372 | 0.0308 | 0.3271 | 0.0329 | 0.0273 |

- best mix per tier, worst: T1 MIX-A locked 1-sided face 2 mm; T2 MIX-A locked 1-sided face 2 mm; T3 MIX-A locked 1-sided face 2 mm; T4 MIX-A locked 1-sided face 2 mm; T5 MIX-A locked 1-sided face 2 mm; T6 MIX-A locked 1-sided face 2 mm
- best mix per tier, mid: T1 MIX-A locked 1-sided face 2 mm; T2 MIX-A locked 1-sided face 2 mm; T3 MIX-A locked 1-sided face 2 mm; T4 MIX-A locked 1-sided face 2 mm; T5 MIX-A locked 1-sided face 2 mm; T6 MIX-A locked 1-sided face 2 mm
- best mix per tier, best: T1 MIX-C locked steel smooth zone + UHMW-PE notched zone; T2 MIX-C locked steel smooth zone + UHMW-PE notched zone; T3 MIX-C locked steel smooth zone + UHMW-PE notched zone; T4 MIX-C locked steel smooth zone + UHMW-PE notched zone; T5 MIX-C locked steel smooth zone + UHMW-PE notched zone; T6 MIX-C locked steel smooth zone + UHMW-PE notched zone

**8 bar(s), fixed teeth, sensing: none**

| Material | Case | P | Cost | Custom | Reliance % | T1 | T2 | T3 | T4 | T5 | T6 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| carbon steel (AISI 1018 cold drawn) | worst | 1.3871 | 85.3471 | 8.0 | 13 | 0.0163 | 0.0107 | 0.0020 | 0.0144 | 0.0095 | 0.0018 |
| carbon steel (AISI 1018 cold drawn) | mid | 3.2050 | 27.0587 | 8.0 | 13 | 0.1184 | 0.0285 | 0.0148 | 0.1048 | 0.0252 | 0.0131 |
| carbon steel (AISI 1018 cold drawn) | best | 8.5509 | 11.8757 | 8.0 | 13 | 0.7200 | 0.0503 | 0.0900 | 0.6372 | 0.0445 | 0.0797 |
| stainless steel 304 | worst | 1.3640 | 136.3845 | 8.0 | 79 | 0.0100 | 0.0069 | 0.0013 | 0.0056 | 0.0039 | 0.0007 |
| stainless steel 304 | mid | 3.1891 | 35.7888 | 8.0 | 79 | 0.0891 | 0.0228 | 0.0111 | 0.0498 | 0.0128 | 0.0062 |
| stainless steel 304 | best | 8.5397 | 14.1296 | 8.0 | 79 | 0.6044 | 0.0452 | 0.0755 | 0.3376 | 0.0252 | 0.0422 |
| aluminum 6061-T6 | worst | 1.3796 | 101.7734 | 8.0 | 60 | 0.0136 | 0.0091 | 0.0017 | 0.0085 | 0.0057 | 0.0011 |
| aluminum 6061-T6 | mid | 3.1998 | 29.1632 | 8.0 | 60 | 0.1097 | 0.0269 | 0.0137 | 0.0686 | 0.0168 | 0.0086 |
| aluminum 6061-T6 | best | 8.5473 | 11.9806 | 8.0 | 60 | 0.7134 | 0.0500 | 0.0892 | 0.4459 | 0.0313 | 0.0557 |
| UHMW-PE | worst | 1.3930 | 89.5139 | 8.0 | 0 | 0.0156 | 0.0103 | 0.0019 | 0.0156 | 0.0103 | 0.0019 |
| UHMW-PE | mid | 3.2090 | 26.3506 | 8.0 | 0 | 0.1218 | 0.0291 | 0.0152 | 0.1218 | 0.0291 | 0.0152 |
| UHMW-PE | best | 8.5538 | 11.7711 | 8.0 | 0 | 0.7267 | 0.0506 | 0.0908 | 0.7267 | 0.0506 | 0.0908 |
| best mix per tier | worst | | | | | 0.0113 | 0.0067 | 0.0005 | 0.0100 | 0.0060 | 0.0004 |
| best mix per tier | mid | | | | | 0.0555 | 0.0122 | 0.0023 | 0.0491 | 0.0108 | 0.0020 |
| best mix per tier | best | | | | | 0.3079 | 0.0193 | 0.0128 | 0.2725 | 0.0171 | 0.0114 |

- best mix per tier, worst: T1 MIX-A locked 1-sided face 2 mm; T2 MIX-A locked 1-sided face 2 mm; T3 MIX-A locked 1-sided face 2 mm; T4 MIX-A locked 1-sided face 2 mm; T5 MIX-A locked 1-sided face 2 mm; T6 MIX-A locked 1-sided face 2 mm
- best mix per tier, mid: T1 MIX-A locked 1-sided face 2 mm; T2 MIX-A locked 1-sided face 2 mm; T3 MIX-A locked 1-sided face 2 mm; T4 MIX-A locked 1-sided face 2 mm; T5 MIX-A locked 1-sided face 2 mm; T6 MIX-A locked 1-sided face 2 mm
- best mix per tier, best: T1 MIX-C locked steel smooth zone + UHMW-PE notched zone; T2 MIX-C locked steel smooth zone + UHMW-PE notched zone; T3 MIX-C locked steel smooth zone + UHMW-PE notched zone; T4 MIX-C locked steel smooth zone + UHMW-PE notched zone; T5 MIX-C locked steel smooth zone + UHMW-PE notched zone; T6 MIX-C locked steel smooth zone + UHMW-PE notched zone

**8 bar(s), pins 16, sensing: Si photodiodes on tips**

| Material | Case | P | Cost | Custom | Reliance % | T1 | T2 | T3 | T4 | T5 | T6 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| carbon steel (AISI 1018 cold drawn) | worst | 2.2733 | 133.3471 | 16.0 | 50 | 0.0170 | 0.0067 | 0.0011 | 0.0114 | 0.0045 | 0.0007 |
| carbon steel (AISI 1018 cold drawn) | mid | 5.2525 | 67.0587 | 16.0 | 50 | 0.0783 | 0.0120 | 0.0049 | 0.0522 | 0.0080 | 0.0033 |
| carbon steel (AISI 1018 cold drawn) | best | 14.0138 | 43.8757 | 16.0 | 50 | 0.3194 | 0.0167 | 0.0200 | 0.2129 | 0.0111 | 0.0133 |
| stainless steel 304 | worst | 2.2354 | 184.3845 | 16.0 | 79 | 0.0121 | 0.0050 | 0.0008 | 0.0068 | 0.0028 | 0.0004 |
| stainless steel 304 | mid | 5.2265 | 75.7888 | 16.0 | 79 | 0.0690 | 0.0109 | 0.0043 | 0.0385 | 0.0061 | 0.0024 |
| stainless steel 304 | best | 13.9954 | 46.1296 | 16.0 | 79 | 0.3034 | 0.0161 | 0.0190 | 0.1695 | 0.0090 | 0.0106 |
| aluminum 6061-T6 | worst | 2.2610 | 149.7734 | 16.0 | 60 | 0.0151 | 0.0060 | 0.0009 | 0.0094 | 0.0038 | 0.0006 |
| aluminum 6061-T6 | mid | 5.2441 | 69.1632 | 16.0 | 60 | 0.0758 | 0.0117 | 0.0047 | 0.0474 | 0.0073 | 0.0030 |
| aluminum 6061-T6 | best | 14.0079 | 43.9806 | 16.0 | 60 | 0.3185 | 0.0167 | 0.0199 | 0.1991 | 0.0104 | 0.0124 |
| UHMW-PE | worst | 2.2830 | 137.5139 | 16.0 | 50 | 0.0166 | 0.0065 | 0.0010 | 0.0111 | 0.0043 | 0.0007 |
| UHMW-PE | mid | 5.2591 | 66.3506 | 16.0 | 50 | 0.0793 | 0.0121 | 0.0050 | 0.0528 | 0.0081 | 0.0033 |
| UHMW-PE | best | 14.0185 | 43.7711 | 16.0 | 50 | 0.3203 | 0.0167 | 0.0200 | 0.2135 | 0.0112 | 0.0133 |
| best mix per tier | worst | | | | | 0.0134 | 0.0049 | 0.0004 | 0.0089 | 0.0033 | 0.0003 |
| best mix per tier | mid | | | | | 0.0538 | 0.0077 | 0.0017 | 0.0359 | 0.0051 | 0.0011 |
| best mix per tier | best | | | | | 0.2346 | 0.0109 | 0.0073 | 0.1564 | 0.0073 | 0.0049 |

- best mix per tier, worst: T1 MIX-A locked 1-sided face 2 mm; T2 MIX-A locked 1-sided face 2 mm; T3 MIX-A locked 1-sided face 2 mm; T4 MIX-A locked 1-sided face 2 mm; T5 MIX-A locked 1-sided face 2 mm; T6 MIX-A locked 1-sided face 2 mm
- best mix per tier, mid: T1 MIX-A locked 1-sided face 2 mm; T2 MIX-A locked 1-sided face 2 mm; T3 MIX-A locked 1-sided face 2 mm; T4 MIX-A locked 1-sided face 2 mm; T5 MIX-A locked 1-sided face 2 mm; T6 MIX-A locked 1-sided face 2 mm
- best mix per tier, best: T1 MIX-C locked steel smooth zone + UHMW-PE notched zone; T2 MIX-C locked steel smooth zone + UHMW-PE notched zone; T3 MIX-C locked steel smooth zone + UHMW-PE notched zone; T4 MIX-C locked steel smooth zone + UHMW-PE notched zone; T5 MIX-C locked steel smooth zone + UHMW-PE notched zone; T6 MIX-C locked steel smooth zone + UHMW-PE notched zone

## 6. Face thickness walk for MIX-A (steel core, UHMW-PE facing)
Face thickness walked over 0.5, 1, 2, 3, 5, 8, 10, 12, 15, 20 and 25 mm for each joint. Scores in tier 1 and tier 4 are shown for two configurations. A dash means no steel core thickness met the limits, or the face was thinner than the joint minimum (bolted 10 mm published; locked 2 mm ASSUMED; bonded 0.5 mm ASSUMED).

**1 bar(s), fixed teeth, sensing: none**

| Variant | worst T1 | mid T1 | best T1 | worst T4 | mid T4 | best T4 |
|---|---|---|---|---|---|---|
| MIX-A bolted 1-sided face 0.5 mm | - | - | - | - | - | - |
| MIX-A bolted 1-sided face 1 mm | - | - | - | - | - | - |
| MIX-A bolted 1-sided face 2 mm | - | - | - | - | - | - |
| MIX-A bolted 1-sided face 3 mm | - | - | - | - | - | - |
| MIX-A bolted 1-sided face 5 mm | - | - | - | - | - | - |
| MIX-A bolted 1-sided face 8 mm | - | - | - | - | - | - |
| MIX-A bolted 1-sided face 10 mm | 0.0537 | 0.1505 | 0.2805 | 0.0475 | 0.1332 | 0.2482 |
| MIX-A bolted 1-sided face 12 mm | 0.0534 | 0.1499 | 0.2792 | 0.0473 | 0.1327 | 0.2471 |
| MIX-A bolted 1-sided face 15 mm | 0.0531 | 0.1491 | 0.2774 | 0.0470 | 0.1319 | 0.2455 |
| MIX-A bolted 1-sided face 20 mm | 0.0524 | 0.1477 | 0.2744 | 0.0464 | 0.1307 | 0.2429 |
| MIX-A bolted 1-sided face 25 mm | 0.0518 | 0.1463 | 0.2715 | 0.0459 | 0.1295 | 0.2403 |
| MIX-A bonded 1-sided face 0.5 mm | - | 0.1409 | 0.2789 | - | 0.1247 | 0.2468 |
| MIX-A bonded 1-sided face 1 mm | - | 0.1429 | 0.2792 | - | 0.1264 | 0.2470 |
| MIX-A bonded 1-sided face 2 mm | - | 0.1420 | 0.2785 | - | 0.1256 | 0.2465 |
| MIX-A bonded 1-sided face 3 mm | - | 0.1411 | 0.2779 | - | 0.1249 | 0.2460 |
| MIX-A bonded 1-sided face 5 mm | - | 0.1394 | 0.2753 | - | 0.1234 | 0.2436 |
| MIX-A bonded 1-sided face 8 mm | - | 0.1369 | 0.2707 | - | 0.1212 | 0.2396 |
| MIX-A bonded 1-sided face 10 mm | - | 0.1353 | 0.2682 | - | 0.1198 | 0.2374 |
| MIX-A bonded 1-sided face 12 mm | - | 0.1343 | 0.2671 | - | 0.1189 | 0.2364 |
| MIX-A bonded 1-sided face 15 mm | - | 0.1320 | 0.2628 | - | 0.1168 | 0.2326 |
| MIX-A bonded 1-sided face 20 mm | - | 0.1294 | 0.2589 | - | 0.1145 | 0.2291 |
| MIX-A bonded 1-sided face 25 mm | - | 0.1268 | 0.2551 | - | 0.1122 | 0.2257 |
| MIX-A bonded 2-sided face 0.5 mm | - | 0.1385 | 0.2733 | - | 0.1225 | 0.2419 |
| MIX-A bonded 2-sided face 1 mm | - | 0.1403 | 0.2733 | - | 0.1242 | 0.2418 |
| MIX-A bonded 2-sided face 2 mm | - | 0.1399 | 0.2721 | - | 0.1238 | 0.2408 |
| MIX-A bonded 2-sided face 3 mm | - | 0.1394 | 0.2709 | - | 0.1233 | 0.2398 |
| MIX-A bonded 2-sided face 5 mm | - | 0.1384 | 0.2687 | - | 0.1225 | 0.2378 |
| MIX-A bonded 2-sided face 8 mm | - | 0.1369 | 0.2653 | - | 0.1212 | 0.2348 |
| MIX-A bonded 2-sided face 10 mm | - | 0.1360 | 0.2631 | - | 0.1203 | 0.2329 |
| MIX-A bonded 2-sided face 12 mm | - | 0.1351 | 0.2610 | - | 0.1195 | 0.2310 |
| MIX-A bonded 2-sided face 15 mm | - | 0.1337 | 0.2578 | - | 0.1183 | 0.2282 |
| MIX-A bonded 2-sided face 20 mm | - | 0.1315 | 0.2527 | - | 0.1163 | 0.2237 |
| MIX-A bonded 2-sided face 25 mm | - | 0.1293 | 0.2478 | - | 0.1144 | 0.2193 |
| MIX-A locked 1-sided face 0.5 mm | - | - | - | - | - | - |
| MIX-A locked 1-sided face 1 mm | - | - | - | - | - | - |
| MIX-A locked 1-sided face 2 mm | 0.0548 | 0.1530 | 0.2860 | 0.0485 | 0.1354 | 0.2531 |
| MIX-A locked 1-sided face 3 mm | 0.0547 | 0.1527 | 0.2853 | 0.0484 | 0.1352 | 0.2525 |
| MIX-A locked 1-sided face 5 mm | 0.0544 | 0.1521 | 0.2841 | 0.0482 | 0.1346 | 0.2514 |
| MIX-A locked 1-sided face 8 mm | 0.0540 | 0.1513 | 0.2822 | 0.0478 | 0.1339 | 0.2497 |
| MIX-A locked 1-sided face 10 mm | 0.0538 | 0.1507 | 0.2809 | 0.0476 | 0.1334 | 0.2486 |
| MIX-A locked 1-sided face 12 mm | 0.0535 | 0.1501 | 0.2797 | 0.0473 | 0.1329 | 0.2475 |
| MIX-A locked 1-sided face 15 mm | 0.0531 | 0.1493 | 0.2779 | 0.0470 | 0.1321 | 0.2459 |
| MIX-A locked 1-sided face 20 mm | 0.0525 | 0.1479 | 0.2749 | 0.0465 | 0.1309 | 0.2433 |
| MIX-A locked 1-sided face 25 mm | 0.0519 | 0.1465 | 0.2720 | 0.0459 | 0.1296 | 0.2407 |

**8 bar(s), pins 16, sensing: Si photodiodes on tips**

| Variant | worst T1 | mid T1 | best T1 | worst T4 | mid T4 | best T4 |
|---|---|---|---|---|---|---|
| MIX-A bolted 1-sided face 0.5 mm | - | - | - | - | - | - |
| MIX-A bolted 1-sided face 1 mm | - | - | - | - | - | - |
| MIX-A bolted 1-sided face 2 mm | - | - | - | - | - | - |
| MIX-A bolted 1-sided face 3 mm | - | - | - | - | - | - |
| MIX-A bolted 1-sided face 5 mm | - | - | - | - | - | - |
| MIX-A bolted 1-sided face 8 mm | - | - | - | - | - | - |
| MIX-A bolted 1-sided face 10 mm | 0.0131 | 0.0532 | 0.2308 | 0.0088 | 0.0354 | 0.1539 |
| MIX-A bolted 1-sided face 12 mm | 0.0131 | 0.0530 | 0.2301 | 0.0087 | 0.0353 | 0.1534 |
| MIX-A bolted 1-sided face 15 mm | 0.0130 | 0.0528 | 0.2290 | 0.0087 | 0.0352 | 0.1527 |
| MIX-A bolted 1-sided face 20 mm | 0.0129 | 0.0524 | 0.2273 | 0.0086 | 0.0350 | 0.1515 |
| MIX-A bolted 1-sided face 25 mm | 0.0128 | 0.0521 | 0.2256 | 0.0085 | 0.0347 | 0.1504 |
| MIX-A bonded 1-sided face 0.5 mm | - | 0.0505 | 0.2297 | - | 0.0336 | 0.1531 |
| MIX-A bonded 1-sided face 1 mm | - | 0.0510 | 0.2299 | - | 0.0340 | 0.1533 |
| MIX-A bonded 1-sided face 2 mm | - | 0.0508 | 0.2295 | - | 0.0339 | 0.1530 |
| MIX-A bonded 1-sided face 3 mm | - | 0.0506 | 0.2292 | - | 0.0337 | 0.1528 |
| MIX-A bonded 1-sided face 5 mm | - | 0.0501 | 0.2276 | - | 0.0334 | 0.1518 |
| MIX-A bonded 1-sided face 8 mm | - | 0.0494 | 0.2250 | - | 0.0330 | 0.1500 |
| MIX-A bonded 1-sided face 10 mm | - | 0.0490 | 0.2235 | - | 0.0327 | 0.1490 |
| MIX-A bonded 1-sided face 12 mm | - | 0.0487 | 0.2228 | - | 0.0325 | 0.1485 |
| MIX-A bonded 1-sided face 15 mm | - | 0.0481 | 0.2202 | - | 0.0320 | 0.1468 |
| MIX-A bonded 1-sided face 20 mm | - | 0.0473 | 0.2179 | - | 0.0316 | 0.1452 |
| MIX-A bonded 1-sided face 25 mm | - | 0.0466 | 0.2155 | - | 0.0311 | 0.1437 |
| MIX-A bonded 2-sided face 0.5 mm | - | 0.0498 | 0.2264 | - | 0.0332 | 0.1510 |
| MIX-A bonded 2-sided face 1 mm | - | 0.0504 | 0.2264 | - | 0.0336 | 0.1510 |
| MIX-A bonded 2-sided face 2 mm | - | 0.0502 | 0.2258 | - | 0.0335 | 0.1505 |
| MIX-A bonded 2-sided face 3 mm | - | 0.0501 | 0.2251 | - | 0.0334 | 0.1501 |
| MIX-A bonded 2-sided face 5 mm | - | 0.0498 | 0.2237 | - | 0.0332 | 0.1492 |
| MIX-A bonded 2-sided face 8 mm | - | 0.0494 | 0.2217 | - | 0.0330 | 0.1478 |
| MIX-A bonded 2-sided face 10 mm | - | 0.0492 | 0.2204 | - | 0.0328 | 0.1470 |
| MIX-A bonded 2-sided face 12 mm | - | 0.0489 | 0.2191 | - | 0.0326 | 0.1461 |
| MIX-A bonded 2-sided face 15 mm | - | 0.0485 | 0.2172 | - | 0.0324 | 0.1448 |
| MIX-A bonded 2-sided face 20 mm | - | 0.0479 | 0.2141 | - | 0.0319 | 0.1427 |
| MIX-A bonded 2-sided face 25 mm | - | 0.0473 | 0.2111 | - | 0.0315 | 0.1407 |
| MIX-A locked 1-sided face 0.5 mm | - | - | - | - | - | - |
| MIX-A locked 1-sided face 1 mm | - | - | - | - | - | - |
| MIX-A locked 1-sided face 2 mm | 0.0134 | 0.0538 | 0.2340 | 0.0089 | 0.0359 | 0.1560 |
| MIX-A locked 1-sided face 3 mm | 0.0133 | 0.0538 | 0.2336 | 0.0089 | 0.0358 | 0.1557 |
| MIX-A locked 1-sided face 5 mm | 0.0133 | 0.0536 | 0.2329 | 0.0089 | 0.0357 | 0.1552 |
| MIX-A locked 1-sided face 8 mm | 0.0132 | 0.0534 | 0.2318 | 0.0088 | 0.0356 | 0.1545 |
| MIX-A locked 1-sided face 10 mm | 0.0132 | 0.0532 | 0.2311 | 0.0088 | 0.0355 | 0.1540 |
| MIX-A locked 1-sided face 12 mm | 0.0131 | 0.0531 | 0.2304 | 0.0087 | 0.0354 | 0.1536 |
| MIX-A locked 1-sided face 15 mm | 0.0130 | 0.0528 | 0.2293 | 0.0087 | 0.0352 | 0.1529 |
| MIX-A locked 1-sided face 20 mm | 0.0129 | 0.0525 | 0.2276 | 0.0086 | 0.0350 | 0.1517 |
| MIX-A locked 1-sided face 25 mm | 0.0128 | 0.0521 | 0.2258 | 0.0085 | 0.0347 | 0.1506 |

Best MIX-A variant per cell:
- 1 bar(s) fixed teeth none | worst | 1 cheapest-best: MIX-A locked 1-sided face 2 mm (0.0548)
- 1 bar(s) fixed teeth none | worst | 2 cheapest-fastest: MIX-A locked 1-sided face 2 mm (0.0493)
- 1 bar(s) fixed teeth none | worst | 3 cheapest-fastest-best: MIX-A locked 1-sided face 2 mm (0.0183)
- 1 bar(s) fixed teeth none | worst | 4 cheapest-best, US supply: MIX-A locked 1-sided face 2 mm (0.0485)
- 1 bar(s) fixed teeth none | worst | 5 cheapest-fastest, US supply: MIX-A locked 1-sided face 2 mm (0.0436)
- 1 bar(s) fixed teeth none | worst | 6 cheapest-fastest-best, US supply: MIX-A locked 1-sided face 2 mm (0.0162)
- 1 bar(s) fixed teeth none | mid | 1 cheapest-best: MIX-A locked 1-sided face 2 mm (0.1530)
- 1 bar(s) fixed teeth none | mid | 2 cheapest-fastest: MIX-A locked 1-sided face 2 mm (0.0834)
- 1 bar(s) fixed teeth none | mid | 3 cheapest-fastest-best: MIX-A locked 1-sided face 2 mm (0.0510)
- 1 bar(s) fixed teeth none | mid | 4 cheapest-best, US supply: MIX-A locked 1-sided face 2 mm (0.1354)
- 1 bar(s) fixed teeth none | mid | 5 cheapest-fastest, US supply: MIX-A locked 1-sided face 2 mm (0.0738)
- 1 bar(s) fixed teeth none | mid | 6 cheapest-fastest-best, US supply: MIX-A locked 1-sided face 2 mm (0.0451)
- 1 bar(s) fixed teeth none | best | 1 cheapest-best: MIX-A locked 1-sided face 2 mm (0.2860)
- 1 bar(s) fixed teeth none | best | 2 cheapest-fastest: MIX-A locked 1-sided face 2 mm (0.1213)
- 1 bar(s) fixed teeth none | best | 3 cheapest-fastest-best: MIX-A locked 1-sided face 2 mm (0.0953)
- 1 bar(s) fixed teeth none | best | 4 cheapest-best, US supply: MIX-A locked 1-sided face 2 mm (0.2531)
- 1 bar(s) fixed teeth none | best | 5 cheapest-fastest, US supply: MIX-A locked 1-sided face 2 mm (0.1073)
- 1 bar(s) fixed teeth none | best | 6 cheapest-fastest-best, US supply: MIX-A locked 1-sided face 2 mm (0.0844)
- 8 bar(s) pins 16 Si photodiodes on tips | worst | 1 cheapest-best: MIX-A locked 1-sided face 2 mm (0.0134)
- 8 bar(s) pins 16 Si photodiodes on tips | worst | 2 cheapest-fastest: MIX-A locked 1-sided face 2 mm (0.0049)
- 8 bar(s) pins 16 Si photodiodes on tips | worst | 3 cheapest-fastest-best: MIX-A locked 1-sided face 2 mm (0.0004)
- 8 bar(s) pins 16 Si photodiodes on tips | worst | 4 cheapest-best, US supply: MIX-A locked 1-sided face 2 mm (0.0089)
- 8 bar(s) pins 16 Si photodiodes on tips | worst | 5 cheapest-fastest, US supply: MIX-A locked 1-sided face 2 mm (0.0033)
- 8 bar(s) pins 16 Si photodiodes on tips | worst | 6 cheapest-fastest-best, US supply: MIX-A locked 1-sided face 2 mm (0.0003)
- 8 bar(s) pins 16 Si photodiodes on tips | mid | 1 cheapest-best: MIX-A locked 1-sided face 2 mm (0.0538)
- 8 bar(s) pins 16 Si photodiodes on tips | mid | 2 cheapest-fastest: MIX-A locked 1-sided face 2 mm (0.0077)
- 8 bar(s) pins 16 Si photodiodes on tips | mid | 3 cheapest-fastest-best: MIX-A locked 1-sided face 2 mm (0.0017)
- 8 bar(s) pins 16 Si photodiodes on tips | mid | 4 cheapest-best, US supply: MIX-A locked 1-sided face 2 mm (0.0359)
- 8 bar(s) pins 16 Si photodiodes on tips | mid | 5 cheapest-fastest, US supply: MIX-A locked 1-sided face 2 mm (0.0051)
- 8 bar(s) pins 16 Si photodiodes on tips | mid | 6 cheapest-fastest-best, US supply: MIX-A locked 1-sided face 2 mm (0.0011)
- 8 bar(s) pins 16 Si photodiodes on tips | best | 1 cheapest-best: MIX-A locked 1-sided face 2 mm (0.2340)
- 8 bar(s) pins 16 Si photodiodes on tips | best | 2 cheapest-fastest: MIX-A locked 1-sided face 2 mm (0.0109)
- 8 bar(s) pins 16 Si photodiodes on tips | best | 3 cheapest-fastest-best: MIX-A locked 1-sided face 2 mm (0.0073)
- 8 bar(s) pins 16 Si photodiodes on tips | best | 4 cheapest-best, US supply: MIX-A locked 1-sided face 2 mm (0.1560)
- 8 bar(s) pins 16 Si photodiodes on tips | best | 5 cheapest-fastest, US supply: MIX-A locked 1-sided face 2 mm (0.0072)
- 8 bar(s) pins 16 Si photodiodes on tips | best | 6 cheapest-fastest-best, US supply: MIX-A locked 1-sided face 2 mm (0.0049)

Reading: where a MIX-A variant is best, the best facing thickness is the thinnest the joint allows (2 mm locked, the ASSUMED minimum), because life depends on the face being at least the 1.0 mm wear allowance and extra plastic only adds mass and cost. The thickness is set by the allowance and the joint minimum, not by a physical optimum between them; the locked minimum of 1 mm is run in section 8.

## 7. Does a mix ever win? Break-even weight of the extra made parts
If a mix is credited with fewer than 2 extra made parts per bar (weight 1.0 = counted in full at the made-part weight of the case), it can win. Weight at which the best mix ties the best single material, per cell (none = the mix does not win even at weight 0):

| Case | Tier | Mix wins at weight 0 | Gap at weight 0 | Best mix at weight 0 | Best single at weight 0 | Break-even weight |
|---|---|---|---|---|---|---|
| worst | 1 cheapest-best | yes | 0.0056 | MIX-A locked 1-sided face 2 mm | CS | 0.1928 |
| worst | 2 cheapest-fastest | yes | 0.0068 | MIX-A locked 1-sided face 2 mm | CS | 0.1408 |
| worst | 3 cheapest-fastest-best | yes | 0.0071 | MIX-A locked 1-sided face 2 mm | CS | 0.0349 |
| worst | 4 cheapest-best, US supply | yes | 0.0010 | MIX-A locked 1-sided face 2 mm | PE | 0.0258 |
| worst | 5 cheapest-fastest, US supply | yes | 0.0003 | MIX-A locked 1-sided face 2 mm | PE | 0.0055 |
| worst | 6 cheapest-fastest-best, US supply | yes | 0.0011 | MIX-A locked 1-sided face 2 mm | PE | 0.0060 |
| mid | 1 cheapest-best | yes | 0.0027 | MIX-A locked 1-sided face 2 mm | PE | 0.0124 |
| mid | 2 cheapest-fastest | yes | 0.0013 | MIX-A locked 1-sided face 2 mm | PE | 0.0080 |
| mid | 3 cheapest-fastest-best | yes | 0.0027 | MIX-A locked 1-sided face 2 mm | PE | 0.0035 |
| mid | 4 cheapest-best, US supply | no | -0.0290 | MIX-A locked 1-sided face 2 mm | PE | None |
| mid | 5 cheapest-fastest, US supply | no | -0.0179 | MIX-A locked 1-sided face 2 mm | PE | None |
| mid | 6 cheapest-fastest-best, US supply | no | -0.0290 | MIX-A locked 1-sided face 2 mm | PE | None |
| best | 1 cheapest-best | no | -0.0014 | MIX-C locked steel smooth zone + UHMW-PE notched zone | PE | None |
| best | 2 cheapest-fastest | no | -0.0002 | MIX-C locked steel smooth zone + UHMW-PE notched zone | PE | None |
| best | 3 cheapest-fastest-best | no | -0.0005 | MIX-C locked steel smooth zone + UHMW-PE notched zone | PE | None |
| best | 4 cheapest-best, US supply | no | -0.0932 | MIX-C locked steel smooth zone + UHMW-PE notched zone | PE | None |
| best | 5 cheapest-fastest, US supply | no | -0.0274 | MIX-C locked steel smooth zone + UHMW-PE notched zone | PE | None |
| best | 6 cheapest-fastest-best, US supply | no | -0.0540 | MIX-C locked steel smooth zone + UHMW-PE notched zone | PE | None |

## 8. Sensitivity of the winner to the ASSUMED inputs
Cells (of 18) where the best mix beats the best single material, and the largest gap (best mix minus best single, over the 18 cells):

| Change | Mix wins (of 18) | Largest gap | Cells where a mix wins |
|---|---|---|---|
| physics only: extra parts for a mix counted at 0 (extra_custom_w=0) | 9 | 0.0071 | worst T1; worst T2; worst T3; worst T4; worst T5; worst T6; mid T1; mid T2; mid T3 |
| extra parts for a mix counted at 0.25 | 0 | -0.0015 | none |
| extra parts for a mix counted at 0.5 | 0 | -0.0076 | none |
| U = 1 dollar per index unit | 0 | -0.0012 | none |
| U = 5 dollars per index unit | 0 | -0.0073 | none |
| U = 80 dollars per index unit | 0 | -0.0291 | none |
| physics only and U = 1 | 12 | 0.0061 | worst T1; worst T2; worst T3; worst T4; worst T5; worst T6; mid T1; mid T2; mid T3; best T1; best T2; best T3 |
| physics only and U = 5 | 12 | 0.0046 | worst T1; worst T2; worst T3; worst T4; worst T5; worst T6; mid T1; mid T2; mid T3; best T1; best T2; best T3 |
| wear scale of the TIVAR sheet (1018 steel = 100, UHMW-PE = 10) | 0 | -0.0152 | none |
| absolute wear coefficient x 10 | 2 | 0.0027 | worst T1; worst T2 |
| absolute wear coefficient x 0.1 | 0 | -0.0428 | none |
| frictional heat share f_heat = 0.05 | 0 | -0.0158 | none |
| frictional heat share f_heat = 0.001 | 0 | -0.0204 | none |
| same wall friction angle for all materials (23.0 deg) | 0 | -0.0190 | none |
| bolted face minimum 12 mm (upper end of published 10-12 mm) | 0 | -0.0175 | none |
| locked face minimum 1.0 mm (the wear allowance) | 0 | -0.0174 | none |
| joining dollars not counted | 0 | -0.0175 | none |
| physics only (w=0) and bolt/lock/bond joints dollars not counted | 9 | 0.0071 | worst T1; worst T2; worst T3; worst T4; worst T5; worst T6; mid T1; mid T2; mid T3 |

Single-material winners under each change (worst / mid / best, tier 1 and tier 4):

| Change | worst T1 | mid T1 | best T1 | worst T4 | mid T4 | best T4 |
|---|---|---|---|---|---|---|
| main run | CS | PE | PE | PE | PE | PE |
| physics only: extra parts for a mix counted at 0 (extra_custom_w=0) | CS | PE | PE | PE | PE | PE |
| extra parts for a mix counted at 0.25 | CS | PE | PE | PE | PE | PE |
| extra parts for a mix counted at 0.5 | CS | PE | PE | PE | PE | PE |
| U = 1 dollar per index unit | CS | CS | PE | CS | PE | PE |
| U = 5 dollars per index unit | CS | CS | PE | CS | PE | PE |
| U = 80 dollars per index unit | PE | PE | PE | PE | PE | PE |
| physics only and U = 1 | CS | CS | PE | CS | PE | PE |
| physics only and U = 5 | CS | CS | PE | CS | PE | PE |
| wear scale of the TIVAR sheet (1018 steel = 100, UHMW-PE = 10) | PE | PE | PE | PE | PE | PE |
| absolute wear coefficient x 10 | PE | PE | PE | PE | PE | PE |
| absolute wear coefficient x 0.1 | CS | CS | PE | PE | PE | PE |
| frictional heat share f_heat = 0.05 | CS | CS | PE | CS | PE | PE |
| frictional heat share f_heat = 0.001 | PE | PE | PE | PE | PE | PE |
| same wall friction angle for all materials (23.0 deg) | PE | PE | PE | PE | PE | PE |
| bolted face minimum 12 mm (upper end of published 10-12 mm) | CS | PE | PE | PE | PE | PE |
| locked face minimum 1.0 mm (the wear allowance) | CS | PE | PE | PE | PE | PE |
| joining dollars not counted | CS | PE | PE | PE | PE | PE |
| physics only (w=0) and bolt/lock/bond joints dollars not counted | CS | PE | PE | PE | PE | PE |

## 9. Leftovers to watch (near-misses with exact gaps)
Best of each material or mix family per cell, as gap to the cell winner (score of the family best minus the winner score; 0.0000 means it is the winner):

| Case | Tier | winner | CS | SS | AL | PE | MIX-A | MIX-B | MIX-C | MIX-D |
|---|---|---|---|---|---|---|---|---|---|---|
| worst | 1 cheapest-best | CS 0.0842 | 0.0000 | -0.0218 | -0.0085 | -0.0023 | -0.0175 | -0.0223 | -0.0207 | -0.0222 |
| worst | 2 cheapest-fastest | CS 0.0745 | 0.0000 | -0.0286 | -0.0173 | -0.0028 | -0.0252 | -0.0292 | -0.0279 | -0.0292 |
| worst | 3 cheapest-fastest-best | CS 0.0820 | 0.0000 | -0.0253 | -0.0103 | -0.0028 | -0.0616 | -0.0633 | -0.0627 | -0.0633 |
| worst | 4 cheapest-best, US supply | PE 0.0733 | -0.0058 | -0.0384 | -0.0260 | 0.0000 | -0.0216 | -0.0256 | -0.0243 | -0.0256 |
| worst | 5 cheapest-fastest, US supply | PE 0.0717 | -0.0058 | -0.0461 | -0.0360 | 0.0000 | -0.0281 | -0.0316 | -0.0305 | -0.0316 |
| worst | 6 cheapest-fastest-best, US supply | PE 0.0732 | -0.0057 | -0.0415 | -0.0283 | 0.0000 | -0.0570 | -0.0585 | -0.0580 | -0.0585 |
| mid | 1 cheapest-best | PE 0.2729 | -0.0047 | -0.0519 | -0.0179 | 0.0000 | -0.1117 | -0.1136 | -0.1132 | -0.1135 |
| mid | 2 cheapest-fastest | PE 0.1655 | -0.0024 | -0.0570 | -0.0463 | 0.0000 | -0.0821 | -0.0833 | -0.0830 | -0.0832 |
| mid | 3 cheapest-fastest-best | PE 0.2729 | -0.0047 | -0.0519 | -0.0179 | 0.0000 | -0.2207 | -0.2215 | -0.2213 | -0.2214 |
| mid | 4 cheapest-best, US supply | PE 0.2729 | -0.0356 | -0.1494 | -0.1135 | 0.0000 | -0.1374 | -0.1399 | -0.1394 | -0.1398 |
| mid | 5 cheapest-fastest, US supply | PE 0.1655 | -0.0211 | -0.1049 | -0.0910 | 0.0000 | -0.0917 | -0.0927 | -0.0925 | -0.0927 |
| mid | 6 cheapest-fastest-best, US supply | PE 0.2729 | -0.0356 | -0.1494 | -0.1135 | 0.0000 | -0.2277 | -0.2286 | -0.2284 | -0.2285 |
| best | 1 cheapest-best | PE 0.7995 | -0.0062 | -0.1175 | -0.0123 | 0.0000 | -0.4297 | -0.4294 | -0.4278 | -0.4287 |
| best | 2 cheapest-fastest | PE 0.2369 | -0.0007 | -0.0834 | -0.0768 | 0.0000 | -0.1156 | -0.1155 | -0.1153 | -0.1154 |
| best | 3 cheapest-fastest-best | PE 0.4656 | -0.0019 | -0.0391 | -0.0038 | 0.0000 | -0.3702 | -0.3702 | -0.3699 | -0.3700 |
| best | 4 cheapest-best, US supply | PE 0.7995 | -0.0974 | -0.4185 | -0.3075 | 0.0000 | -0.4723 | -0.4720 | -0.4706 | -0.4714 |
| best | 5 cheapest-fastest, US supply | PE 0.2369 | -0.0279 | -0.1512 | -0.1368 | 0.0000 | -0.1296 | -0.1295 | -0.1293 | -0.1294 |
| best | 6 cheapest-fastest-best, US supply | PE 0.4656 | -0.0552 | -0.2273 | -0.1770 | 0.0000 | -0.3812 | -0.3812 | -0.3809 | -0.3810 |

Leftovers, in words:
- MIX-A locked (steel core, UHMW-PE facing): beats the single-material winner in 9 of 18 cells when its two extra made parts are not counted (weight 0), by 0.0003 to 0.0071; those cells are worst | 1 cheapest-best; worst | 2 cheapest-fastest; worst | 3 cheapest-fastest-best; worst | 4 cheapest-best, US supply; worst | 5 cheapest-fastest, US supply; worst | 6 cheapest-fastest-best, US supply; mid | 1 cheapest-best; mid | 2 cheapest-fastest; mid | 3 cheapest-fastest-best. With the extra parts counted in full, the best mix is behind in every cell; gap range of the best mix: worst -0.0616 to -0.0175 (MIX-A locked), mid -0.2277 to -0.0821 (MIX-A locked), best -0.4706 to -0.1153 (MIX-C locked). Break-even weights of the extra parts, where the mix wins at weight 0, run from 0.0035 to 0.1928 (section 7). A bench count of the real work of cutting a facing strip and a locking groove would settle it.
- Why MIX-A is physically attractive: its steel core is 3.0 mm (the minimum) while a UHMW-PE-only bar has to be 14.0 to 47.5 mm thick, the steel core carries the heat away (peak 71.52 C in the worst case against 82.16 C for plain UHMW-PE), and the plastic face keeps the longest wear life (5293.5 h worst-case life against 3935.2 h for carbon steel). This needs the free-sliding (bolted or locked) joint: bonded faces fail the thermal mismatch check in the worst case.
- Steel edge or tips on a UHMW-PE body (MIX-B, MIX-D): the steel edge wears 1.6 times faster than the plastic on the Redco figures, so it shortens bar life; its other possible uses (carrying photodiodes or pins, a tougher tip against impact) are not terms of this model. Gap to the winner is listed in the table above. Leftover: no published test of a steel tip in a plastic body in sand.
- Steel smooth zone plus UHMW-PE notched zone (MIX-C): the best mix in 6 of 18 cells, never a winner; its gaps are in the MIX-C column above. The splice is assumed to carry bending: ASSUMED.
- Stainless steel and aluminum never win a cell. Stainless costs 2.2908 times the carbon steel per kg and its sand wear figure is 3.6 times the UHMW-PE chart value; aluminum is lightest but costs 2.8755 times carbon steel per kg and has 60 % import reliance. Their gaps are in the table above. Leftover: aluminum wear and wall friction in sand have no published figure found (ASSUMED).
- The published sand wall friction chart (Lanzerstorfer 2021) shows UHMW-PE with the higher wall friction angle than steel in silica sand. This reverses the usual low-friction advantage of UHMW-PE; in this model it costs UHMW-PE 18.9466 percent more drag per bar than carbon steel. Leftover: the chart was read by eye (about 1 deg), and the sand tested was a 155 micron silica sand.
- Not modelled, leftovers to watch: notch teeth and pin geometry in the drag and wear; lane-forming edge wear concentration; impact and jamming of pins; UHMW-PE creep under sustained load; modulus of UHMW-PE at temperature; longitudinal thermal mismatch at the MIX-C splice; coolant mode with a real coolant temperature; real dollar prices at volume (the prices used are small-quantity retail; USGS gives a bulk aluminum ingot price of 180 cents per pound for 2025, estimated).

## 10. Claim 76
No mix (and no material other than the winners above) earns a place in the main run, so no claim 76 is proposed. Carbon steel and UHMW-PE, the two materials of claim 71, are exactly the two single-material winners across the 18 cells, which supports leaving claim 71 as written. The bar of claim 57 already covers any combination or hybrid of materials.

Held, NOT earned, NOT proposed: the only mix that wins any cell does so only if its extra made parts are not counted. If project still wants a mixed-bar claim for breadth (a choice, not a result of this run), the text in the style of claims 67-75 would be:

- Claim 76 (held): "76. The lane apparatus of claim 67, wherein each shaper has a core of carbon steel and a facing of ultra-high-molecular-weight polyethylene on the face that meets the loose carrier, the facing being held to the core by a locking groove or a fastener so that the facing can expand and be replaced without replacing the core."
- Supporting sentence (held): "As an option, the shaper may have a core of carbon steel that carries the bending load and conducts heat, and a replaceable facing of UHMW-PE on the face that meets the loose carrier, the facing being locked or bolted to the core so that it can expand freely with temperature."

## 11. Sources
- TIVAR 1000 UHMW-PE ASTM product data sheet (MatWeb copy): https://qcprecision.com/wp-content/uploads/2020/03/UHMW-DS.pdf (specific gravity 0.930, flexural modulus 0.600 GPa, flexural strength 24.1 MPa, tensile strength 40.0 MPa and 2.76 MPa at 65 C, CTE 198 um/m-C, k 0.409 W/m-K, service limit 82.2 C, limiting PV 0.105 MPa m/s, sand slurry abrasion 10 with 1018 steel = 100, dynamic friction 0.12 dry on steel).
- Redco UHMW engineering data: https://www.redwoodplastics.com/wp-content/uploads/2010/03/uhmw-engineering-data.pdf (sand slurry relative volumetric abrasion: UHMW-PE 100, carbon steel 160; kinetic friction mild steel on UHMW-PE .12-.20, mild steel on mild steel .25-.35).
- Curbell Plastics, Plastic Materials for Friction and Wear Applications, Figure 9 after Budinski 1997 (dry sand rubber wheel wear volume): https://www.curbellplastics.com/wp-content/uploads/2022/11/Friction-and-Wear-White-Paper.pdf (chart, values read by eye; copy in sources/curbell-friction-wear.pdf and page image sources/curbell-10.png).
- Lanzerstorfer C., Forsich C., Heim D., Reduction of Wall Friction of Fine Powders by Use of Wall Surface Coatings, Coatings 2021, 11, 427: https://doi.org/10.3390/coatings11040427 (Figure 4 read by eye; copy in sources/lanzerstorfer-2021-wall-friction.pdf and sources/lanz-6.png). Context only: https://www.nature.com/articles/s41598-025-04592-2/tables/6 gives 16.92 deg (coefficient 0.30) for a different silica sand on stainless steel 1.4301.
- MatWeb AISI 1018 cold drawn: https://www.matweb.com/search/datasheet_print.aspx?matguid=3a9cc570fbb24d119f08db22a53e2421 (density, Brinell, yield, modulus, k); MatWeb AISI 1018 hot rolled for the CTE of 11.5 um/m-C: https://www.matweb.com/search/datasheet_print.aspx?matguid=e589db903f884e619e18888723fa0ebd
- MatWeb 304 annealed sheet: https://matweb.com/search/datasheet_print.aspx?matguid=4b43bf1211e84673bae1b2b81c7a2c01&n=1
- MatWeb 6061-T6: https://www.matweb.com/search/datasheet_print.aspx?matguid=b8d536e0b9b54bd7b69e4124d8f1d20a
- Online Metals prices fetched Dec 10, 2026: https://www.onlinemetals.com/en/buy/carbon-steel/0-5-x-2-carbon-steel-rectangle-bar-1018-cold-finish/pid/7505 (24 in, 36.35 dollars, 6.9 lb); https://www.onlinemetals.com/en/buy/stainless-steel/0-5-x-2-stainless-rectangle-bar-304-304l/pid/4435 (24 in, 83.27 dollars, 6.9 lb); https://www.onlinemetals.com/en/buy/aluminum/0-5-x-2-aluminum-rectangle-bar-6061--extruded/pid/1168 (24 in, 35.75 dollars, 2.36 lb).
- ePlastics UHMW sheet: https://www.eplastics.com/UHMWNAT1-000X24X48 (1.000 x 24 x 48 in, 358.41 dollars for 1-2 sheets).
- Garland GAR-DUR bonding: https://garlandmfg.com/uhmw-plastics/bonding/ (epoxy lap shear to cold rolled steel 650-750 psi; clean, roughen, flame-oxidize).
- Hillas 3M Scotch-Weld DP460 50 mL: https://www.hillas.com/Categories/Epoxy-Adhesives/3M-Scotch-Weld-Epoxy-Adhesive-DP460-Off-White-50-ml.html (42.09 dollars).
- AFT Fasteners M5-0.80 x 20 mm flat socket caps, 100 per package: https://www.aftfasteners.com/m5-0-80x20-mm-fully-threaded-flat-socket-caps-coarse-alloy-zinc-bake-cr-3-100-pkg/ (8.77 dollars).
- OKD Polimer, Installing UHMW-PE sheet: https://okdotomasyon.com/en/blog/installing-uhmw-pe-sheet/ (sheet at least 10-12 mm for countersunk bolts, bolt spacing 250-400 mm, one fixed point and slotted holes).
- EIA Electric Power Monthly Table 5.6.A: https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_5_6_a (U.S. industrial 9.52 cents per kWh, September 2026).
- Engineering Toolbox, densities of common products: https://www.engineeringtoolbox.com/density-materials-d_1652.html (sand dry 80-100 lb/ft3).
- Lateral earth pressure with wall friction (Coulomb, Mayniel): https://en.wikipedia.org/wiki/Lateral_earth_pressure
- USGS Mineral Commodity Summaries 2026, net import reliance (2025 estimates): files in runs-dec10/usgs/ (Iron and Steel 13 %, Aluminum 60 %, Chromium 79 %, Silicon, Gallium).

Unchanged files (SHA-256):
- 1042d21b4be73dc85938b27356f515022a947f565c8a002500bfc430401290b2  runs_dec10.py
- 0eca0b61279006a1562cd732545895c0b39a304913a3e8762f5098c3d679768c  RUNS-DEC10-RESULTS.json
- ee8940ca6e96578d78d9f6ffe9db99a8b66aaeee7c14a5a7692e41400ce23e2b  ../src/PPA-386-spec-v4-dec10.md
