# Catcher v2 Maxed (#452) - Full Step 4 (v5) Results

- **Date:** Tuesday, December 22, 2026 (PT)
- **Sole Inventor:** the project (private, unfiled). Nothing filed, sent, paid, or published.
- **New messages logged verbatim:** - (total Dec-22 v2/v4 messages: 21).
- **Combine:** 3,121 items, 9,737,520 directed pairs, 0 skipped.
- **Hub-fair scorer:** top10_concentration = 0.1378 (old: 0.36); max_hub = 24.29% (0 hubs > 40%).
- **No-misses audit:** 7,544 verbatim messages checked (Day 1 through), 0 missed.
- **Unit tests:** 46/46 PASS.
- **Commercial exclusion:** Syldrun strictly excluded from commercial/filing headlines per (internal standing pointer score 1.788).

## All 9 Engineering Choices Explicitly Locked by project (/)
1. Angled helical regolith augers (~35 deg inward) + optional base tension tie-cables (arch-spread SF 2.83-13.08 Mars, 5.24-26.12 Moon).
2. Passive self-centering catch-lip bumpers (+/- 0.4 m) preventing pin pinch across independent split arcs.
3. Optional snap-on ceramic/basalt hexpad kit (skipped on Trip 1; deployed for 5+ flight Lunar vacuum bases & Mars full-thrust return-launch hubs).
4. Worst-case Mars orbital tanker solar array (>= 300 m^2) + MLI sunshield for 0% boil-off through aphelion/dust/eclipse.
5. Lunar feedstock mini-lander locked to hydrolox (>= 450 s) or small surface electrolyzer (net-positive +3.73 to +8.95 t/cycle).
6. Phobos/Deimos co-orbiting solar depot option for Mars (90-98% net feedstock mass return, +17.9 to +29.4 t/trip).
7. Compacted/bagged loose regolith cover over collapsible/inflatable inner habitat frame + 3-5 cm sintered outer crust + soil-cohesion probe & 15-20 cm layer compaction .
8. Larger Trip-1 roll-out solar array (50-75 kW, 3.2-3.8 t) using spare Starship cargo bay margin.
9. Lunar-night power storage (240-600 kWh, 1.8-3.0 t) for continuous/extended operations across the 14-day lunar dark window.

## 1. Dual Trip-1 Unloading Physics (/)
| Case | Body | Arch Hoist Force (kN) | Hoist Power (kW) | Hoist Cycle (min) | Cable SF | Ship Weight (t-force Earth) | Per-Pod Load (t-force) | 6-Pod Jack Power (kW) | Stroke Time (min) | Buckling SF | Tipping SF |
|---|---|---|---|---|---|---|---|---|---|---|---|
| worst | mars | 74.4 | 15.5 | 7.4 | 5.65 | 75.9 | 16.4 | 42.51 | 10.0 | 15.57 | 7.34 |
| worst | moon | 32.4 | 6.75 | 7.4 | 12.96 | 33.0 | 7.2 | 18.51 | 10.0 | 35.75 | 10.73 |
| mid | mars | 55.8 | 15.35 | 5.8 | 7.53 | 66.4 | 13.8 | 50.63 | 5.2 | 28.4 | 9.72 |
| mid | moon | 24.3 | 6.68 | 5.8 | 17.28 | 28.9 | 6.0 | 22.05 | 5.2 | 65.23 | 12.58 |
| best | mars | 37.2 | 12.98 | 4.9 | 11.29 | 56.9 | 10.9 | 50.73 | 3.3 | 54.8 | 13.01 |
| best | moon | 16.2 | 5.65 | 4.9 | 25.93 | 24.8 | 4.7 | 22.09 | 3.3 | 125.84 | 14.79 |

Both unloading systems pass every safety factor across worst/mid/best on both Mars (0.38g) and Moon (0.165g). Self-locking ACME/trapezoidal screw-jacks prevent drop on power loss.

## 2. Compacted/Bagged Regolith + 3-5 cm Sintered Outer Crust Habitat (Choices #7, #8, #9 +)
| Case | Full Shield (t) | Compacted Fill (t) | Sintered Crust (t) | Mass Cut (%) | Total Energy (MWh) | vs Full Sinter (MWh) | Solar (kW) | Mars Sols (P-Now / P-Full) | Fits 760 Sols? | Moon Days (P-Now / P-Full) |
|---|---|---|---|---|---|---|---|---|---|---|
| worst | 610.3 | 580.8 | 29.5 | 95.2% | 155.0 | 2373.4 | 50.0 | 677.1 / 545.5 | YES / YES | 342.5 / 275.9 |
| mid | 283.6 | 267.9 | 15.7 | 94.5% | 46.0 | 630.3 | 60.0 | 108.1 / 92.6 | YES / YES | 59.2 / 50.8 |
| best | 80.4 | 74.1 | 6.3 | 92.2% | 8.6 | 89.4 | 75.0 | 12.4 / 11.0 | YES / YES | 6.9 / 6.1 |

Compacting 15-20 cm lifts (verified by soil-cohesion probe to 86-92% Proctor density) and sintering only a 3-5 cm outer crust cuts sintering mass by **92.2-95.2%** and total energy by **90.3-93.5%**. With a 50-75 kW Trip-1 roll-out solar array (3.2-3.8 t), **BOTH Tier P-Now and Tier P-Full finish inside the 760-sol Mars window across ALL THREE cases (worst, mid, best)**!

## 3. Autonomous Shift-Rotating Builder Crews 
| Case | Total Bots | Active/Shift | Startup Check (min) | Peak All-On (kW) | Peak Shift (kW) | Peak Cut (%) | Thermal Duty | Battery Life Mult | Full-Shift Avail |
|---|---|---|---|---|---|---|---|---|---|
| worst | 8 | 4 | 30.0 | 12.8 | 6.72 | 47.5% | 50.0% | 2.23x | 99.90% |
| mid | 10 | 5 | 20.0 | 14.0 | 7.35 | 47.5% | 50.0% | 2.46x | 100.00% |
| best | 12 | 6 | 15.0 | 14.4 | 7.56 | 47.5% | 50.0% | 2.91x | 100.00% |

## 3A. Modular Builder Tool & Equipment Loadouts 
Every builder bot in the 8-12 shift-rotating crew (both Existing-Bot and Spider-Builder tracks) carries a complete modular construction loadout with standardized quick-change tool/actuator couplers and dust-sealed swappable battery packs shared identically with the 1-3 medic/repair bots:

| Case | Builders | Scoop/Hopper (kg) | Soil Probe + Compactor (kg) | 3-5 cm Sinter Head (kg) | Auger/Driver + LiDAR (kg) | Swap Battery (kg / kWh) | Quick Coupler (kg) | Total / Bot (kg) | Existing / Spider Util (%) | Fleet + 25% Reserve (t) |
|---|---:|---:|---:|---:|---:|---|---:|---:|---|---:|
| worst | 8 | 55.0 | 35.0 | 45.0 | 24.0 | 38.0 / 4.2 | 14.0 | 211.0 | 79.6% / 74.0% | 2.11 |
| mid | 10 | 45.0 | 28.0 | 36.0 | 19.0 | 30.0 / 5.0 | 11.0 | 169.0 | 70.4% / 63.8% | 2.112 |
| best | 12 | 35.0 | 22.0 | 28.0 | 14.0 | 24.0 / 6.0 | 8.0 | 131.0 | 59.5% / 52.4% | 1.965 |

## 3B. Dedicated Multi-Arm Medic / Repair Bots (1-3 Units,  &)
Dedicated repair crew (1 worst / 2 mid / 3 best) with 2-4 articulated arms, integral onboard tool & spare-parts payload bay (40-120 kg/bot), and a central 0.60-1.20 t modular spare-parts pallet. Services off-shift builders during the 50/50 hibernation/charging window (zero active-shift routine downtime) and performs mutual medic-to-medic repair whenever >= 2 medics are deployed:

| Case | Medics / Builders | Arms / Bot | Carried Bay (kg) | Pallet (t) | Total Mass Existing / Spider (t) | Mutual Medic Repair | Builder MTBF (op sols) | MTTR (h) | 300-Sol Uptime No-Medic vs With-Medic | Off-Shift Power (kW / % Solar) | Spares Margin (t) |
|---|---|---:|---:|---:|---|---|---:|---:|---|---|---:|
| worst | 1 / 8 | 2 | 40.0 | 0.6 | 0.86 / 0.815 | False | 35.0 | 4.5 | 23.0% -> 49.2% (+26.1 pts) | 0.95 kW (1.9%) | +0.188 |
| mid | 2 / 10 | 3 | 80.0 | 0.9 | 1.45 / 1.37 | True | 70.0 | 2.5 | 41.2% -> 96.8% (+55.6 pts) | 1.3 kW (2.17%) | +0.643 |
| best | 3 / 12 | 4 | 120.0 | 1.2 | 2.085 / 1.98 | True | 120.0 | 1.5 | 57.1% -> 99.0% (+42.0 pts) | 1.35 kW (1.8%) | +1.02 |

## 4. Locked Trip-1 Single-Starship Customer Manifests (All 9 Choices + Dual Unloading + Shift Builders)
| Customer Tier | Mars Trip-1 Total (t) | Mars Spare of 100 t (t) | Moon Trip-1 Total (t) | Moon Spare of 100 t (t) | Fits 1 Cargo Starship? |
|---|---|---|---|---|---|
| NASA (civil baseline) | 40.26 | 59.74 | 36.96 | 63.04 | YES (Mars & Moon) |
| Military (hardened high-cycle hub) | 48.36 | 51.64 | 44.76 | 55.24 | YES (Mars & Moon) |
| SpaceX Tier P-Now (top-end, today's built bots) | 42.76 | 57.24 | 39.46 | 60.54 | YES (Mars & Moon) |
| SpaceX Tier P-Full (top-end, spider builders & spider medics) | 41.78 | 58.22 | 38.48 | 61.52 | YES (Mars & Moon) |

## 5. Top Functional Portfolio Synergies with #452 (Hub-Fair Two-Way Scores)
- **#317** (2.092): SEE-THROUGH + LOW-HEAT CRAFT AND ADAPTIVE SKINS (civilian side open): "
- **#153** (2.021): Container-as-rack / volumetric fill (and  folded in): today a container is pretty much the coo
- **#394** (1.977): SUBMARINE-SHIP HYBRID, SURFACE OR SUBSURFACE, TO SHELTER THE STORM:  driv
- **#396** (1.943): the FUELS, BATTERIES AND ENERGY CONVERSION: INDEX + DERIVED INPUT (they are NOT gone; this row only points to the e
- **#386** (1.938): SELF-REFILLING / SELF-RESHAPING WIDE-AND-THIN LANES, using a FIXED SHAPER THAT SWITCHES CHANNEL WIDTH: apply the "f
- **#152** (1.937): Optimal-shape rack and box / container redesign, enabled by the gravity / aqueduct plumbing of #151 and by #146 plu
- **#285** (1.863): EYE-LIKE SENSING of all kinds: compound arrays (wide view, no moving parts), mantis-shrimp polarization/multi-band 
- **#248** (1.759): A pin-periscope measuring probe for loss and the rest, with the scope 360 degrees or the best sizes and shapes, use
- **#451** (1.748): CLOSED-LOOP COAL-STACK & SUB-FURNACE REFINERY RETROFIT (FILED US Prov 64/227,083 (2026-12-22), private; 100% project
- **#404** (1.678): WATER-SIDE BUILDING RETROFITS = PN-7 (packet JX-PPA-029; this row only POINTS to the packet title and the yes, no n
