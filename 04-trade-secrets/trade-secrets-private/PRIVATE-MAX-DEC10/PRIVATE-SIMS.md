CONFIDENTIAL - TRADE SECRET OF the project

# PRIVATE MAX DEC10 - SIMS

PRIVATE. Sole inventor the project. Never into any packet, safe summary or public file. No claim text. Not legal advice; counsel confirms. Nothing filed, signed, paid, sent or posted. Written (America/Los_Angeles).

Script: sims/private_sims.py. Data: sims/PRIVATE_SIMS.json. Labels: PUBLISHED (exact, unrounded), DERIVED, MODELED, ASSUMED, CARRIED (unchanged from the Dec 10 R2 run). Sims are pointers, not proof. No nuclear, blast, weapon or element-change numbers.

| Sim | Unit | Worst | Middle | Best | Label | Class | Tier |
|---|---|---|---|---|---|---|---|
| PV-SPACE-SPOT | receiver spot diameter from GEO, m | 74.918707 | 14.983741 | 7.491871 | DERIVED (Airy first-null diameter 2.44 lambda L / D; lambda 858 nm and GEO 35,786 km PUBLISHED; aperture 1 / 5 / 10 m ASSUMED) | COUNSEL-FILING-CANDIDATE (secrecy/export review) | Private / Commercial |
| PV-SPACE-CHAIN | share of laser input electricity delivered as receiver electricity | 0.06 | 0.17325 | 0.35139 | DERIVED (laser 0.30 / 0.45 / 0.60 ASSUMED x space-to-ground path and capture 0.50 / 0.70 / 0.85 ASSUMED x converter 0.40 / 0.55 ASSUMED / 0.689 PUBLISHED Fraunhofer ISE 2021) | COUNSEL-FILING-CANDIDATE | Private |
| PV-SPACE-SUN | W/m2 at 1 AU above the atmosphere | 1360.3 | 1360.8 | 1361.3 | PUBLISHED (Kopp & Lean 2011, total solar irradiance 1360.8 +/- 0.5 W/m2) | COUNSEL-FILING-CANDIDATE | Private |
| SPACE-RAD | W rejected per m2 of one radiating face | 367.440262 | 723.273977 | 1306.454266 | DERIVED (Stefan-Boltzmann, sigma 5.670374419e-8 CODATA 2018; emissivity 0.80 / 0.85 / 0.90 and radiator 300 / 350 / 400 K ASSUMED; deep-space sink taken as 0 K, sun-facing load excluded) | COUNSEL-FILING-CANDIDATE | Private / Military-defensive |
| SPACE-BA-SPREAD | BA seed conductivity over copper | 2.244389 | 2.493766 | 3.241895 | CARRIED PUBLISHED (R2 BA-K: Physics World 9 Jul 2018, about 900 / 1000 / 1300 W/m/K) over copper 401 W/m/K (PUBLISHED, CRC Handbook, 300 K) | PUBLIC SEED + SECRET MAKING | Commercial / Private |
| SPACE-EARTH-SPIN | eastward ground speed given free at launch, m/s | 328.87617 | 408.738841 | 465.10114 | DERIVED (2 pi R / sidereal day, WGS 84 6,378,137 m and 86,164.0905 s PUBLISHED; latitudes 45 / 28.5 / 0 deg ASSUMED examples) | COUNSEL (space host, filing timing) | Private |
| RKT-GROUND | share of exhaust heat taken by PN-9C split cells on a ground power unit or burner exhaust | 0.0722 | 0.1281 | 0.1729 | CARRIED (R2 RKT-G, DERIVED from MODELED JX-PPA-045 exhaust walk) | COUNSEL-FILING-CANDIDATE (timing) | Commercial |
| F8-RELAY | relay match vs plain periscope, x | 1.718213 | 1.718213 | 1.718213 | CARRIED (R2 RESULTS table, MODELED: 8 to 12 coated relay + layer vs plain periscope; single value carried, no spread in R2) | COUNSEL-FILING-CANDIDATE (U.S.-only first, secrecy review) | Commercial / Military-defensive |
| P24-GROUND | end-to-end share of source power delivered to the part with no store and no feed | 0.096 | 0.22275 | 0.400998 | CARRIED (R2 P24-PBL, DERIVED) | FILED (ground) / COUNSEL (space side) | Commercial |
| SYL-SEC-LEARN | share of threat-like disturbance held inside the safe band after 24 learning passes | 0.699948 | 1.0 | 1.0 | MODELED (generic adaptive tracking loop, disturbance 1.6 / 0.9 / 0.3 of the band ASSUMED, gain 0.35 ASSUMED, 24 passes) | PERMANENT TRADE SECRET (security layer) / filed part in PPA-19 | Private |

## Verdicts
- PV-SPACE-SPOT: Receiver size scales as 1/aperture; sets the ground site footprint for the counsel-held space-beaming side. Beam intensity and safety limits NOT computed (counsel and safety review).
- PV-SPACE-CHAIN: Pointer only; below the R2 ground P24 chain at worst because the space path loses more. Value is reach and no wires, not efficiency. Over-unity impossible (product of shares under 1).
- PV-SPACE-SUN: Upper bound on what any orbital collector can intercept per m2; any HelioMesh/Sun ring stage must stay under this times its area.
- SPACE-RAD: Space version of the cooling must dump all heat by radiation; hotter radiators shrink area fast (T^4). Ties to BA seed spreading and tree-vein channels feeding the radiator.
- SPACE-BA-SPREAD: Spreading under a space radiator hot spot: a 2.244 to 3.242 x better spreader per unit thickness; grown size still caps it (about 4 x 2 x 1 mm PUBLISHED). Making and seeding methods #306 #307 #309 stay secret; only public CVT is cited.
- SPACE-EARTH-SPIN: The earth-shape speed boost project named reads as the known eastward-launch gain; public physics, so only the combination with the units and timing has value; held with the space version.
- RKT-GROUND: Ground versions take 0.0722 to 0.1729 of exhaust heat into PN-9C cells; filing waits for the space-version filing day; engine core never in text.
- F8-RELAY: Strongest held filing candidate on structure; civil version files as 055 after a counsel 35 USC 181 look; any military see-through use stays counsel only.
- P24-GROUND: Already filed (PPA-16 / PN-8A); the private run only stacks the space side on it.
- SYL-SEC-LEARN: Learning curve reaches its last value at pass 24 / 7 / 1 (worst / mid / best); the worst case is still rising at pass 24, so more passes help there; a pointer for the Syldrun security layer (private) and #302 observer; no catch-rate number is claimed or moved from another leftover (rule).

## Recapture ledger (no over-unity)
| Source | Route | Input share | Converter (labeled) | Returned share | Over-unity |
|---|---|---|---|---|---|
| space radiator hot spot | BA seed spreader to thermoelectric skin | 1.0 | 0.106575 | 0.106575 | False |
| rocket ground exhaust | PN-9C split cells thermoelectric skin (R2 BA-TEG mid efficiency, DERIVED) | 0.1729 | 0.047848 | 0.008273 | False |
| space-beam receiver waste heat | tree-vein loop to store | 0.311 | 0.5 | 0.1555 | False |
| Syldrun gating idle power | shared store (#85 pockets) | 0.1 | 0.85 | 0.085 | False |

## Learning curves (Syldrun security layer, MODELED)
- worst: 0.0, 0.024, 0.2606, 0.41439, 0.514353, 0.57933, 0.621564, 0.649017, 0.666861, 0.67846, 0.685999, 0.690899, 0.694084, 0.696155, 0.697501, 0.698375, 0.698944, 0.699314, 0.699554, 0.69971, 0.699812, 0.699877, 0.69992, 0.699948
- mid: 0.465, 0.66975, 0.802837, 0.889344, 0.945574, 0.982123, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0
- best: 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0

## Kept on purpose without numbers (needs_sim, never dropped)
- TS-M01 to TS-M10 media and Media A / B (needs_sim, file-before-sale trigger)
- Making methods #282 the-method part, #296 to #299, #308, #310, picks #1 to #4, MS-22 (process secrets)
- #306 #307 #309 BA making, seeding, boron target
- #311 to #314 recipes, semiconductors, superconductor, conductors
- Hyperid making method
- Protective field dress and GEM protective dress (needs datasheet; protective only)
- PN-5A to PN-5D and PN-8H (held drafts, export check)
- Military sealed B-series and C-series (defensive only)
- 36 private science items (test directions only)
- Sealed boundary items: element-change trapping, alchemy nuclear side, S-A, S-B, GEM stun (no capability numbers, by the non-harm rule)

## Published inputs used
- Stefan-Boltzmann constant 5.670374419e-8 W m-2 K-4 (CODATA 2018).
- Total solar irradiance 1360.8 +/- 0.5 W/m2 (Kopp and Lean 2011, Geophysical Research Letters 38, L01706).
- WGS 84 equatorial radius 6,378,137 m; sidereal day 86,164.0905 s; geostationary altitude 35,786 km.
- GaAs photonic power converter 68.9 percent at 858 nm (Fraunhofer ISE, 2021), carried from R2.
- BA conductivity about 900 / 1000 / 1300 W/m/K (Physics World, 9 Jul 2018), carried from R2; copper 401 W/m/K as used in R2.
