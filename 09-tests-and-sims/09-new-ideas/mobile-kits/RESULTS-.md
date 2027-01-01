# RESULTS- — mobile kits, drivers that drive or fly, carrier ground drive, no-oil comparison, aluminium (Fri Nov 27 2026, PST)

Sources (verbatim in WORDS-MASTER.txt): **** and **** (correction). Picks **#180–#190 = the** ("180-190 yes"). All numbers are worst / **mid** / best from registered sims. Baselines are PUBLIC; the systems are the. Nothing was filed, sent or paid.

** correction applied:** the DRIVERS (driver units carried by the carrier) each drive or fly per trip, whichever is best or more convenient. The carrier is NOT the fly-or-drive chooser. Separately, the carrier keeps a **ground-drive mode** to maneuver on the ground before flying. check: no earlier message asked for carrier ground driving; the closest basis is ("like the ones that move superships... 4 legs like the ship ones", i.e. ship-lift carriers, which drive on wheels), and the sims only had a parked straddle stance. So it is credited as ** (basis)**.

## 1. Mobile kits  — mobile_kit_fleet_344

- Carrier payload 79.5 / 84.0 / 90.7 t. All **10/10** larger kit types fit one lift: pellet/shred, residue, digester (empty), e-fuel unit, sodium-ion pack, print/factory section, road-recycling section, ice store (empty), used-oil skid, and Al bale/remelt section.
- A full one-of-each site set takes 4 / 3 / 2 carrier sorties, versus 17 / 14 / 10 truck loads by road.
- **Exception:** iron-air multi-day stores weigh about 1000 / 500 / 333 t per 10 MWh. They go by road or rail, or are built on site. Sodium-ion packs fly.

## 2. Drivers drive or fly (/) — driver_fly_or_drive_344

- Flying uses 5.2 / 5.7 / 7.2× the energy of driving per trip. It pays whenever the driver's time is worth more than about **$9.3/h** (worst $8.5, best $10.2).
- Range on sodium-ion: flying 10.0 / 17.0 / 27.0 km; driving 80.0 / 134.0 / 230.0 km. With a Li-S buffer, flying reaches 29.0 / 51.0 / 83.0 km.
- So the chooser flies short hops and gaps (water, rubble, blocked roads) and drives the longer legs. The carrier drops drivers close and recharges or swaps them.

## 3. Carrier ground drive  — carrier_ground_maneuver_344

- Driving on the ground uses **389.0×** less power than hover-taxiing (worst 262.0×, best 707.0×). That saves 2.5 / 2.09 / 1.77 t of fuel per 10-minute maneuver, with no downwash on people or debris.
- Cost: 6.7 / 4.5 / 2.2 t of drive gear comes out of payload. Soft ground needs the pads and mats.

## 4. No oil vs diesel / jet fuel — noil_powertrain_compare_344, noil_vehicle_range_344

| Option | Usable kWh/kg (w/m/b) | × diesel per kg | Usable kWh/L | Power density, W/in³ of the motor/engine/stack | W/in² of cell area | Life |
|---|---|---|---|---|---|---|
| diesel engine (fossil, baseline) | 3.57 / 4.28 / 5.0 | 1.0 / 1.0 / 1.0 | 3.0 / 3.6 / 4.2 | 3 / 5 / 8 | — | engine 10k-30k h to overhaul |
| jet fuel turboshaft (fossil, baseline) | 3.0 / 3.6 / 4.2 | 0.84 / 0.841 / 0.84 | 2.4 / 2.9 / 3.3 | 80 / 160 / 250 | — | turbine 3k-6k h between overhauls |
| e-diesel / e-kerosene in the same engine (the plant, PICK183) | 3.57 / 4.28 / 5.0 | 1.0 / 1.0 / 1.0 | 3.0 / 3.6 / 4.2 | 3 / 5 / 8 | — | same as the engine it feeds |
| e-fuel in SOFC-GT hybrid (#319/#73) | 6.0 / 6.9 / 7.7 | 1.681 / 1.612 / 1.54 | 5.0 / 5.8 / 6.5 | 1.6 / 3.3 / 6.6 | 1.9 / 3.2 / 6.5 | stack 20k-60k h (degrades ~0.5-1%/1k h) |
| sodium-ion pack + electric motor (PICK186) | 0.088 / 0.117 / 0.147 | 0.025 / 0.027 / 0.029 | 0.14 / 0.2 / 0.27 | 15 / 30 / 50 | — | 3,000-10,000 cycles (8-27 yr daily); motor 20k-50k h |
| Li-S buffer + motor (#83/#69/#269, early tech) | 0.27 / 0.36 / 0.46 | 0.076 / 0.084 / 0.092 | 0.3 / 0.4 / 0.5 | 10 / 20 / 35 | — | 200-1,000 cycles (short) |
| iron-air (stationary only, PICK186) | 0.009 / 0.018 / 0.027 | 0.003 / 0.004 / 0.005 | 0.01 / 0.02 / 0.04 | 0.02 / 0.05 / 0.1 | — | ~20 yr design life, ~100 h discharge |
| LOHC (MCH/DBT) -> H2 -> fuel cell | 0.55 / 0.65 / 0.75 | 0.154 / 0.152 / 0.15 | 0.45 / 0.55 / 0.65 | 16 / 50 / 80 | 4 / 6.5 / 9 | carrier liquid reused 100s of times; needs ~300 C release heat |
| metal hydride H2 -> fuel cell | 0.2 / 0.35 / 0.5 | 0.056 / 0.082 / 0.1 | 0.6 / 0.9 / 1.2 | 16 / 50 / 80 | 4 / 6.5 / 9 | 1,000s of cycles; heavy |
| aluminium-air (primary, swap Al plates; #78) | 0.3 / 0.8 / 1.3 | 0.084 / 0.187 / 0.26 | 0.6 / 1.5 / 2.5 | 1 / 2 / 4 | — | plates consumed; recycle oxide |

**Range or run time per fill, with realistic installed storage:**

| Vehicle | Diesel / jet | The e-fuel, same engine | e-fuel in SOFC-GT | Sodium-ion | Li-S | Sodium-ion as share of fossil | unit |
|---|---|---|---|---|---|---|---|
| RV / Lifehaven (8 t; 200 L tank vs 1.5 t pack; 0.8 kWh/km) | 759.0 / 910.0 / 1062.0 | 759.0 / 910.0 / 1062.0 | 1275.0 / 1466.0 / 1636.0 | 165.0 / 219.0 / 276.0 | 506.0 / 675.0 / 862.0 | 0.217 / 0.241 / 0.259 | km |
| driver / small spider driving (2 t; 60 kg fuel vs 0.5 t pack; 0.35 kWh/km) | 612.0 / 734.0 / 857.0 | 612.0 / 734.0 / 857.0 | 1029.0 / 1183.0 / 1320.0 | 126.0 / 167.0 / 210.0 | 386.0 / 514.0 / 657.0 | 0.205 / 0.228 / 0.245 | km |
| driver flying (2 t; 150 kg fuel vs 0.5 t pack; 2.8 kWh/km) | 191.0 / 229.0 / 268.0 | 191.0 / 229.0 / 268.0 | n/a for flight peaks (stack too heavy; only as a range extender with a Li-S buffer) | 16.0 / 21.0 / 26.0 | 48.0 / 64.0 / 82.0 | 0.082 / 0.091 / 0.098 | km |
| carrier 224 t hover (33.6 t fuel vs 56 t pack; 41.9 MW) | 2.4 / 2.9 / 3.4 | 2.4 / 2.9 / 3.4 | n/a for hover (stack far too heavy for ~42 MW) | 0.1 / 0.2 / 0.2 | 0.4 / 0.5 / 0.6 | 0.049 / 0.054 / 0.058 | h |

**Plain verdict:**
- **Strength:** yes, as strong or stronger. Electric drives give about 3–10× more power per cubic inch than a diesel engine, with instant torque. Turbines are still the densest per cubic inch, so the carrier keeps turbines running on the e-fuel.
- **Run time per fill:** no, not on batteries alone. A sodium-ion pack holds about 1/35 of diesel's usable energy per kg. With realistic packs that means about 24% of diesel range for an RV or a driver, about 9% for a flying driver, and about 5% of hover time for the carrier.
- **Service life:** yes, longer. Electric motors last 20k–50k h and sodium-ion packs 3k–10k cycles, versus about 10k–30k h for a diesel engine before overhaul and 3k–6k h for a turbine.
- **How the pieces close the range gap:** the e-fuel is a drop-in, giving the same range as oil with no oil. In the SOFC-GT it gives about 1.6× diesel range per kg, but not for hover. The carrier also swaps and charges drivers and spiders, and the solar fold-out, two-store site packs (#186), regen and recapture help further. Iron-air stays stationary.

## 5. Aluminium: sell, keep, or both — al_sell_keep_both_344

- **Value per kg, from Nov 2026 PUBLIC prices** (US yard UBC about $0.75/lb; delivered primary about LME $2,810/t plus the Midwest premium of about $1.05–1.12/lb):
  - Keep for the builds: $2.38 / 3.65 / 4.64/kg.
  - Sell as scrap: $0.93 / 1.65 / 2.64/kg.
  - Burn as fuel: $0.34 / 0.77 / 0.95/kg.
  - Keep, if the tariffs go away: $1.78 / 2.12 / 2.38/kg.
- **Recommendation: BOTH.** Keep what the builds use and sell the rest, for a blended $1.22 / 2.45 / 4.04/kg. Only off-spec or coated scrap goes to the Al-water and Al-air packs (#187).
  - **C:** SELL most (bale on carrier backhaul, sell to a mill for the better grade); keep off-spec for Al-water packs
  - **M:** BOTH: toll-remelt what the builds need, sell the rest
  - **P:** BOTH with the mobile Al remelt/print section on site; surplus sold; off-spec to Al-water/Al-air packs for rafts/islands

## 6. Tiers (C least → P best) — mobile_noil_tiers_344

- **C:** mobile kits trucked or flown one per sortie; drivers drive (sodium-ion), fly short hops only; carrier on e-fuel with ground-drive; Al mostly sold
- **M:** full mobile site set by carrier (3 sorties mid); driver fly-or-drive chooser in Syldrun; Li-S buffers on drivers; carrier ground-drive + e-fuel; Al BOTH
- **P:** M + e-fuel SOFC-GT on RV/airship/site, carrier swaps/charges drivers in the air-ground loop, on-site Al remelt/print section; iron-air built on site

## 7. Combine (shared loader, hub-fair scorer)

- **Items and pairs:** 1,684 items and 2,834,172 pairs, with **0 skipped**. has 2,481 messages.
- **Picks:** 183 picked, with 0 open choices.
- **Hub check:** top-10 concentration is 0.202. INV317 is still the broadest hub, which is flagged.
- **New knobs** (HMOBKIT1, HFLYDRV1, HCARGND1, HNOOILPT1, HALSPLIT1, PICK180–190) pair best with:
  - the container/rack rows (INV153, HCONRACK1);
  - the food/heat farm #295;
  - the water tunnel #321;
  - #317.
  These are tag pointers, not physics.

## 8. PPA-19 draft revised to v2 (NOT filed)

- **Order followed:** content, sims, checks, drawings, claims, then a final check.
- **v1 backup:** ppa-19-packet-2026-11-27-v1-backup-pre-/.
- **Added:**
  - §14 waste-feedstock loop (base plus picks #180–#184, #187 and #189);
  - §15 mobile kits, driver units that drive or fly, and the carrier ground drive;
  - a no-petroleum paragraph in §10;
  - FIG. 16–18;
  - claims 56–70.
- **Now:**
  - spec+claims 31 pp (was 25) and drawings 18 (was 15), so **49 sheets** (was 40), under the 95 cap;
  - **70 claims** (16 independent / 54 dependent);
  - abstract 150 words.
- **Leak scan clean.** All numerals match, PPA-17/18 are unchanged, and SHA256SUMS was regenerated.
- **New prior-art flags (HIGH):**
  - Amazon US 9,305,280 (airborne fulfillment center);
  - truck-launched drones;
  - drive-and-fly vehicles (Airbus Pop.Up, PAL-V, M4 Morphobot);
  - robotic sorting and collection (AMP, TOMRA, Volvo ROAR);
  - electric aircraft taxi (WheelTug, EGTS).
- **Left out** (spillover idea, not the pick): greenhouse CO2 enrichment.
- **Light mentions only:** #185, #186, #188, #190.

## 9. Checks

- **Library:** 312 registered sims re-run: 312 OK, 0 errors.
- **New sims:** 7 `_344` sims, plus T30. All 34 tests pass.
- **needs_sim = 0.**
- **Errata:** appended to RESULTS- through ADDENDA-.md. report.py now re-appends the addenda, so they are no longer lost when the md is rebuilt; PDF regenerated.
- **Housekeeping:** backups were made before every edit; start and end checksums and a snapshot are in this folder; modes 600/700.
- **Military:** military uses are named only (sealed S-O4).
