# SIM-COVERAGE — 

Fri Nov 27, 2026 | America/Los_Angeles (PT)

| idea id | knobs | sim(s) | worst / mid / best | unit | test class |
|---|---|---|---|---|---|
| N1 | HSWTARGET1 (extension of HSYLCTL1+HMAKEALL1+HTHINDENSE1; no duplicate row) | sw_target_thin_ | 1.017 / 1.076 / 1.165 | stack-density gain x from software targeting alone (same floor, tighter spread) | |
| N2 | HVORTEX2, HVORTSEP1, HVORTCOMBO1, HVORTEDGE1, HVORTGATE1, HVORTSIZE1 | vortex_edge_ | 1.07 / 0.36 / 0.11 | spin-thinned film um after 60 s (1 mm start, water-like) | |
| N3 | HHYPO1, HHYPOFLOW1, HHYPOMORE1 | hypocaust_wall_ | 50.0 / 342.0 / 2051.0 | W per metre of wall moved by passive stack flow (no fan) | |
| S1 | HNVSOLAR1 | nv_solar_prism_ | 0.07 / 0.66 / 5.83 | shot-noise SNR per pixel per frame at night (no gain) | |
| S2 | HSYNBRAIN1 | synth_brain_ | 1150.0 / 125.0 / 5.0 | x more energy per event in silicon neuromorphic vs brain (lower = closer) | |
| S3 | HTONGUE1, HTONGUEFORMS1, HTONGUECOMBO1, HTONGUELEARN1 | tongue_all_species_ | 0.8 / 0.999 / 0.999 | toy classification accuracy of a cross-reactive sensor array + learner | |
| S3 | HTONGUE1, HTONGUEFORMS1, HTONGUECOMBO1, HTONGUELEARN1 | tongue_learning_curve_ | 0.785 / 0.909 / 0.971 | accuracy after 12 learning passes | |
| S4 | HREVNOISE1 (+ #184) | reverse_noise_force_ | 0.567 / 17.919 / 179.193 | acoustic radiation pressure Pa on a reflector | |
| S5 | HSCREEN1, HFOLD1, HLENS1 | screen_fold_ | 2.5 / 1.0 / 0.375 | minimum fold radius mm for ultra-thin glass at its strain limit | |
| S6 | HSPYGEO1, HSPYVOLC1 (+SEAL-VOLC) | spider_geo_vent_ | 0.021 / 0.783 / 10.08 | MWe from one vent (field) tapped at the source | |
| S7 | HSPYCORD1 | spider_print_cord_ | 1.0 / 0.025 / 0.0025 | loss fraction, 1 kW over 100 m printed silver line | |
| S8 | HSPYDIG1 | spider_dig_ | 9.2 / 110.0 / 618.8 | metres/day of 10 cm bore in hard rock per spider (power-limited, nonstop with uptime) | |
| B1 | HB1A1, HB1B1, HB1EAUTO1, HB1EHP1, HB1EGAS1, HB1EHYB1, HB1EOTHER1, PICK-B1 | b1_steam_hp_ | 0.0 / 0.0 / 0.521 | fraction saved vs gas-only by E-auto (cheaper-at-the-time) | |
| SH | HSYLSIDE1, HSYLSIDE2, HKEEPIMPROVE1, HSECSPREAD1 | security_spread_ | 3 / 6 / 9 | of 12 families where the security add-on passes the worth-it gate | |
| SH/cross | see registry | side1_divergence_ | 0.597 / 0.8 / 0.948 | toy detection rate of exploit-like divergence (old vs new stack) | |
| SH/cross | see registry | side1_unlock_outage_ | 3.65 / 0.417 / 0.0 | expected customer down-days/yr from unlock outages | |
| SH/cross | see registry | side2_decoy_dwell_ | 0.471 / 0.721 / 0.846 | toy P(attacker touches a decoy before goal) | |
| SH/cross | see registry | side2_graded_vs_binary_ | 0.8 / 0.9 / 0.97 | containment of graded response (kill = 1.0) | |
| SH/cross | see registry | side2_quorum_ | 0.972 / 0.9928 / 0.9988 | 2-of-3 quorum availability to fire | |
| SH/cross | see registry | side2_record_integrity_ | 0.005 / 0.0003 / 2e-05 | P(record lost) with separate out-of-band channel | |
| SH/cross | see registry | side2_mark_mesh_ | 0.7 / 0.85 / 0.97 | attack-path coverage with marks | |
| SH/cross | see registry | security_spread_ | 3 / 6 / 9 | of 12 families where the security add-on passes the worth-it gate | |
| SH/cross | see registry | run_all_cross_ | 146 / 8 / 28 | ordered pairs: low(<=1) / middle / viable(>=3) | |
| PICK-C1 | (alias added) | septic_ride_through_ | 0.0 / 16.0 / 60.0 | hours sewage-rated coverage | |
| PICK-C2C3 | (alias added) | apt_hp_ice_ | 0.0 / 9.3 / 23.2 | hours of 10 kW reject into fibre-ice store | |
| PICK-C6 | (alias added) | vault_flood_cool_ | 0.0 / 40.0 / 120.0 | W electric from vault flood-flow hydro (small) | |

**Gaps found and added this run:** B1 had no sim (built `b1_steam_hp_`); the 8 queued shield sims T1-A, T1-B, T2-A..T2-E did not exist (built 7 + security spread; T1-C = reuse of existing sealed-zone/decoy overhead sims, no new build; Lean extension and real-phone/red-team items are not sims - still open); no sims existed for any - seed (built 9); seeds (2) and (1) built. Registry **475 -> 497**; unit tests **102 -> 114, all pass**.

**needs_sim check:** registry 497, ran OK 496 (+1 helper), errors 0, new keys 67, unserved 0, picks unserved 0, combine skipped 0, missing in combine 0 -> **needs_sim = 0**.

---
## ADDENDUM (| America/Los_Angeles; earlier text unchanged)
Re-audit after selected SC--1..9 and added /. Script: `step4/run_combine__audit.py`. Keys: `step4/newk_.py`, which is the 67 earlier knobs plus PICK-SC1..9, HSYLOVR1 and HSYLINH1, 78 in total.

| check | result |
|---|---|
| messages audited | 2,622 (last,  , ; all at coverage 1.0) |
| flagged | 39 (same chat/ack lines as before; none new) |
| master rows | 327 / 327 in combine |
| combine | 1,968 items, 3,871,056 pairs scored, 0 skipped, top-10 concentration 0.167 |
| new knobs in combine | 78 / 78, missing 0 |
| picks served by sims | PICK-C1, C2C3, C6, B1 and PICK-SC1..SC9; unserved 0 |
| needs_sim | **0** (`NEEDS-SIM-CHECK-.json`) |
| tests | 114 / 114 pass |
