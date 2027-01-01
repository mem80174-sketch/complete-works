# B2 vessel and stabilization family (JX-PPA-051) RUNS, Dec 10, 2026

Run Thursday, Dec 10, 2026, about 6:00- (America/Los_Angeles). Scripts and numbers: runs/runs_vessel_gyro.py, runs/RUNS-VESSEL-GYRO.json, runs/tiers_b2.py, runs/TIERS-B2.json. Labels: PUBLIC, DERIVED, MODELED, ASSUMED. Nothing was built or measured. Earlier Dec 2-4 sims for INV390-INV394 (full-run-, many PARTIAL) were read; their numbers are not reused except where they match these runs.

## Walks from where the owner started
- R1 hull sections (the W, V, Y, upright or inverted; crotch curved, sloped or angled; walnut-like 2 to 9 faces; hexagon and tapered hexagon): all at equal area and beam; full table in spec 6.3. More faces lower friction girth (2.8284 at 2 faces to 2.6074 at 9) but flatten the keel (Cp 3.467 at 2 faces, 147.122 at 8). Straight W crotch roof rising 0.5 or more keeps crotch Cp at 7.349 or lower; an arched crotch is level at its apex.
- R2 depth (the 200 m start, walked up): share of surface motion at 200 m is 0.000318669 at T = 10 s and 0.133609 at T = 20 s; depth for 1 % residual 114.395 m (10 s) to 457.58 m (20 s). Tsunami current in 4,000 m of water 0.024757 to 0.099029 m/s for 0.5 to 2 m amplitude (ASSUMED).
- R3 shell supports: inner tilt asin(mu r / GM) - 0.0573 to 0.2865 deg rolling, 2.866 to 8.6269 deg sliding (r/GM = 1), 0 magnetic.
- R4 the order (dampers first, reuse, then gyroscope): stack gives the smallest roll from forcing 0.1 up (1.7491 vs 3.4907 gyroscope only and 2.0 dampers only at forcing 0.4).
- R5 hexagonal cells: 6.9395 % less shared wall than square; triangle 13.9754 % more.
- R6 sea salt: 35.875 kg salt per m3; latent store 17.2847 MJ per m3 of salt per charge; boiling costs 129.1581 times one charge, so harvest once and cycle; Mg 2205.4294 mAh/g, Al 2979.9842 mAh/g.
- R7 rows: one row at d/L 0.159 blocks 0.864401; three rows 0.997507 (independent rows ASSUMED).

## Cross-combinations
| Combo | Link | Result | In the packet |
|---|---|---|---|
| x #382 interlocking layers (JX-PPA-043) | the Dec 2 hexagon flood compartments in quick-assembly interlocking layers | hex cells -6.9395 % wall vs square | 6.4, claim 15 |
| x #383 hybrid store (JX-PPA-041) | the note that one stores more and one releases faster | recapture to the higher-capacity part, gyroscope spin-up from the faster part; not computed | 6.2, claim 8 |
| x #384 desiccant / salt liquid (JX-PPA-042) | fresher water and salt handling | shared separation stage; not computed | 6.5, claim 22 |
| x PN-9C (JX-PPA-039) | high-temperature exhaust | NaCl latent store needs heat above 800.7 C (PUBLIC); only the top of the PN-9C 250-950 C exhaust walk can charge it; below that, sensible storage | 6.5, claim 21 |
| x #386 lanes (JX-PPA-040) | none direct | not computed | not added |
| x filed PPA-3, PPA-19, PN-4, PN-8BC, PPA-17 | panels, work units, pointing-stage gyro sensor, gyroscope option, latches and recapture | own-units version | 6.7, claims 14, 28, 30 |
| x B2 chaos uses (JX-PPA-053) | heat path 159 of the stack enclosure | alternating-turn fins could serve the heat path; not computed | not added |

## Six tiers, 36 configurations, listed C, M, P
Performance basis: performance = (best girth / girth) x sqrt(best slam Cp / slam Cp) x (best roll / roll at forcing 0.2); equal weighting ASSUMED; composite resin and glass: no USGS figure in the folder, counted as 0. Cost and custom parts are ASSUMED index weights. Grade: C = lowest performing pick, M = middle, P = ceiling.

| Grade | Tier | Pick | Performance | Cost | Custom | Max import reliance |
|---|---|---|---|---|---|---|
| C | 1 cheapest-best | walnut 2 faces; damper with recapture; carbon steel | 0.7129 | 3 | 2 | 13 % |
| C | 2 cheapest-fastest | walnut 2 faces; damper with recapture; carbon steel | 0.7129 | 3 | 2 | 13 % |
| C | 3 cheapest-fastest-best | walnut 2 faces; damper with recapture; carbon steel | 0.7129 | 3 | 2 | 13 % |
| C | 4 cheapest-best U.S. supply | walnut 2 faces; damper with recapture; carbon steel | 0.7129 | 3 | 2 | 13 % |
| C | 5 cheapest-fastest U.S. supply | walnut 2 faces; damper with recapture; carbon steel | 0.7129 | 3 | 2 | 13 % |
| C | 6 cheapest-fastest-best U.S. supply | walnut 2 faces; damper with recapture; carbon steel | 0.7129 | 3 | 2 | 13 % |
| P | ceiling (performance only) | walnut 2 faces; stack: damper first, gyro above a rate gate; carbon steel | 0.9308 |  |  |  |


## Leftovers to watch (exact gaps)
- Curved W crotch: arch is level at its apex, so slam protection there is not given by the Wagner wedge form; needs an apex ridge or fin, not modeled.
- Odd face counts (3, 5, 7, 9) put a flat face at the keel; Wagner form not valid there; slam not computed.
- Keels and full-length ridges (0 or more): no damping or drag numbers run.
- Plan-view walnut tapers (bow, stern and side tapers): no resistance or seakeeping run; section only.
- Rate gate 0.3 is ASSUMED; at forcing 0.05 the gate kept the gyroscope off (stack 0.25 vs gyroscope only 0.125).
- Magnetic supports: eddy and gap-control forces not modeled (tilt 0 from friction only).
- Pressure hull at 200 m (2,010,363.25 Pa gauge) and deeper: no hull thickness or buckling run.
- Rows in the wave array treated as independent; reflections not modeled. Barrier and wave-energy prior art not searched in depth.
- Lower-melting salt mixes from sea salt for lower exhaust heat: not looked up.
- Concentration store sizing on a vessel: not computed.
- Earlier Dec 2-4 ship sims: 44 PARTIAL (INV392), 47 PARTIAL (INV394), 1 FAIL (INV393, salt as a fuel) remain on the ledger; the FAIL matches R6 (salt is a store, not a fuel).
- Field or ion options on the shell (the Dec 2 words): left out, not run.

## Held
Naval and defense versions and the government-version note: held for the lawyer, not run.
