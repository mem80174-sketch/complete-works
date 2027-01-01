# Console amphitheater back half, 3D hex multi-face vortex fan core, detachable charger, Layout A vs B vs Hybrid (owner notes)
Date: 2026-12-12. Owner: the project (the ideas: slide-out fully detachable charger tray, stepped/sloped amphitheater back half, 3D hex fan core with inverted front intake and outward faces plus top, overlapping fans for push and swirl, wall riblets, underside hotspot pads/channels, center-fan vs center-hot choice). Ordinary commercial hardware only. No claim text. First-pass lumped screens, not CFD, not prototype data. Tags: [PUBLISHED], [MODELED], [DERIVED], [ASSUMED].
Files: console_amphitheater_vortex_study.py (script), console_amphitheater_vortex_study_output.txt (full tables). Calibration: the network rebuilds the prior baseline exactly (200 mm axial, 20 Pa dense core, 30% mesh + intake clogging: 13.209 L/s, 47.59 C at 350 W, 52.10 C at 420 W [MODELED]).

## Head-to-head (full speed, dusty, hottest single exhaust branch held to the target) [MODELED]
| Layout | Headroom @50 C, no overlap | With shrouded vortex | Headroom @55 C | SoC at 500 W with pads (limit 95.0 C [ASSUMED]) | Largest single PCB share | SPL at player, shrouded, slowest passing speed |
|---|---|---|---|---|---|---|
| Prior baseline (single 200 mm) | 387.4 W | 387.4 W | 464.9 W | 109.84 C | 0.6700 | 17.33 dBA |
| A taller (92 mm hex core faces, 92 mm top) | 604.9 W | 803.3 W | 714.9 W | 89.72 C | 0.0869 | 12.87 dBA |
| A flatter (60 mm faces, top passive) | 463.0 W | 588.9 W | 544.6 W | 101.84 C | 0.2038 | 23.58 dBA |
| B taller (center hot core, 5 x 92 mm, 120 mm top) | 914.0 W | 1072.0 W | 1106.4 W | 82.82 C | 0.3549 | 9.77 dBA |
| B flatter (5 walls x 2 x 60 mm, 120 mm top) | 669.8 W | 804.6 W | 815.9 W | 104.75 C | 0.3549 | 22.24 dBA |
| Hybrid taller (center hot core, 140 mm top chimney, 3 rear 92 mm, FL/FR passive intake) | 993.1 W | 1065.6 W | 1180.6 W | 89.96 C | 0.3828 | 4.38 dBA (fans at the 0.30 minimum speed) |
| Hybrid flatter (120 mm top, 3 rear walls x 2 x 60 mm) | 858.2 W | 919.7 W | 1018.8 W | 113.03 C | 0.3828 | 24.55 dBA |

Absolute dBA rests on [ASSUMED] fan class levels and directivity; read the column as a ranking, not a meter reading.

## What the numbers say
- Every new layout beats the 387.4 W baseline. Hybrid taller is the best all-round: most headroom without vortex (993.1 W), highest 55 C headroom (1180.6 W), quietest (its fans can idle at the minimum speed at 350 W), no exhaust face pointed at the player, one center board (0.3828 share). B taller has the coolest SoC (82.82 C at 500 W) and edges the Hybrid only with shrouded vortex (1072.0 W vs 1065.6 W).
- Layout A (fan core in the middle, hot parts around the sides): 68.471 L/s of air at full speed but flow is split evenly while heat is not; the SoC branch runs 38.42 C while three branches carry 7.50-35.00 W. Zoning the cool faces to 0.6x speed drops it from 12.87 to 9.46 dBA. Its cost is packaging: the core plus discharge gap leaves a largest single board of 63.0 cm2 (0.0869 share), so the board becomes a ring of pieces.
- In flatter A the 60 mm outward faces pull the core below room pressure and the passive top vent runs backward (-6.735 L/s, acts as an intake).
- Flatter versions of B and Hybrid hold 350 W but the SoC goes over 95.0 C at 500 W (104.75 C, 113.03 C): the 35 mm fin ring is too short. Tall cores need the 155.76 mm shell (zone 100.50 mm, +4.50 mm margin).
- Vortex / overlap: bare overlap loses 27.4 to 140.7 W of headroom (15.0% recirculation [ASSUMED], +3.0 dB tone). Shrouded, tangentially staggered fans with vanes gain +61.5 to +198.4 W (swirl turned to 4.432-5.704 Pa of pressure, 16.30-20.15% of fan head [DERIVED]), and the mixing pulls the hottest branch toward the average. The swirl idea works when it is shrouded and vaned.
- Underside pads/channels (350 W, A taller): SoC -5.36 K, VRM -16.46 K, PSU -12.01 K, NVMe -21.65 K; without them NVMe exceeds 70.0 C in the baseline (88.37 C) and in both A versions (70.46 C, 70.63 C). Pads are needed for Layout A.
- Amphitheater: buoyancy push over 100-150 mm is 0.0919-0.1379 Pa [DERIVED], under 1% of fan head, so the heat-rise benefit is for idle and fan-off. On noise, a slope or riser that rises toward the back faces the player: vents on a riser are the loudest top choice (Hybrid flatter top fan 15.46 dBA). Vents on treads with 45 deg rearward louvers are the quietest (8.58 dBA vs 12.14 dBA flat top). The raised back adds 7.73% (S2) to 16.28% (S3) volume and more rear vent area facing away from the player. An all-sides rim of 15.0 mm does not block anything; it needs over 42.79 mm.
- Many small vs few large fans: B taller 5 x 92 mm 9.77 dBA, 5 x 80 mm 10.39 dBA, 10 x 60 mm 13.41 dBA; A taller 92 mm 12.87 vs 80 mm 14.80 dBA. Bigger fans are quieter. The inverted front intake fan faces the player and is often the loudest single source; a lined 90 deg bend cuts Hybrid taller from 4.38 to 1.90 dBA.
- Riblets: flow is turbulent (Re 18,250-20,111), riblet spacing for s+ 15 is 1.461-1.591 mm, but wall friction is only 2.740% of the SoC branch loss, so the [PUBLISHED] 4-8% riblet gain is 0.1096-0.2192% of branch loss. Helix angle is 71.99-73.71 deg; straight riblets at that angle become a 1.00-2.00% penalty. What matters is wall and vane angles that follow the swirl.
- Detachable charger: detached beside the player at 25.0 C, the pad reaches 29.73 C at 5 W, 32.10 C at 7.5 W, 34.47 C at 10 W, and 39.20 C at 15 W. Compare 52.26 C at 15 W on the top deck before. The top face is now free for the exhaust fan. A tray cell of 3.70 Wh [ASSUMED] gives 11.10 min at 15 W, so USB-C tether is the main power path. Packaging conflict: with a 140 mm filter centered under the core, a 100 x 110 mm tray overlaps it in plan from every face (by 18.74 to 51.86 mm). The filter must shrink or move, or the tray must sit outside the filter footprint.

## Leftovers to watch (exact gaps)
- Hybrid/B flatter core stack: +0.50 mm margin in the 70.50 mm zone.
- Tall shells (155.76 mm) over the 150.0 mm shelf by 5.76 mm; S5 by 35.76 mm. Stepped core (short front, tall rear) to pair a tall core with a rear-only amphitheater: untested.
- Detached pad at 15 W: 39.20 C, 1.20 K over the 38.0 C target.
- S3 front rim: 15.0 mm vs 42.79 mm needed (gap 27.79 mm).
- Riblets: 0.1096-0.2192% of branch loss; recheck in the top exhaust throat.
- Charger tray vs underside filter: overlap 18.74 mm (best case, A from rear face) to 51.86 mm.
- SoC at 500 W in flatter variants: A 101.84 C, B 104.75 C, Hybrid 113.03 C vs 95.0 C.
- Prior leftovers stay open (200 mm fan 0.10 mm stack gap now moot in taller shells; ring controller margin).

## Prototype bench checks
- Real P-Q and dBA curves for 60/80/92/120/140 mm fans at 30-100% PWM.
- 3D hex core: bare overlap vs shrouded with tangential vanes; flow box, smoke at corners, blade-pass tones.
- Fin stack and radial ring pressure drop and h at 0.5-3 m/s.
- Thermocouples on SoC, VRM, PSU, NVMe with/without underside pads and channels at 350/420/500 W, clean and 30% loaded filter.
- Sound meter at 1 m, seated ear height: flat vs stepped rear vs all-sides raised; top vent flat vs tread with rearward louvers; front intake straight vs lined bend.
- Riblet coupons at 1.461-1.591 mm spacing aligned to the helix; charger tray 10,000 slide cycles, filter clearance, and real-phone pad temperature at 5/7.5/10/15 W.
