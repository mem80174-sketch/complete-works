# PPA-19 source trace and checks (PRIVATE). Do not upload.

Every passage in the upload set is sourced to the rows, picks (which became the when selected them), or already-filed applications incorporated by reference. No new optional-engineering embodiment was added unless it had already been picked.

| Spec section / figures / claims | Row / pick | The words / decision |
|---|---|---|
| 1–2, FIG. 1–2, claims 1–7 | #305 + #301; picks #6, #19 | Hex spider factory; tripod gait and all feet down before a lift (pick #6); park/level before rejoin and lower state before drive (pick #19) |
| 2 unpack, FIG. 3, claims 8–11 | #301; picks #9, #12, #14, #15 | Containerized seed modules (pick #9); counterweight as its own road section (pick #12); colony-style roles (pick #14); roll-up stow inside a legal width (pick #15) |
| 3 print method, FIG. 4, claims 12–15 | #301/#305; spider-print method; pick #174 | Shells/frames/racks/jigs printed; precision tools bought; speed-first rule (pick #174,  goal;  pick) |
| 4 size family / hive / coupler, FIG. 5–6, claims 16–21 | #305 expansions; picks #7, #8, #11, #13, #16; size-family and all-purpose results | Tool-changer (pick #7); jamming and rigid hands (pick #8); legs as arms (pick #11); trunk arm (pick #13); pads for smooth panels (pick #16); kits and civilian heads; hive / motherload |
| 5 space cluster, FIG. 7, claims 22–24 | #318 | Space version, all shapes, detach-reconnect, grappler cluster, water corner-tank shield (card  Nov 27: add #318 now; sealed space-dangerous lane out) |
| 6 carrier, FIG. 8, claims 25–28 | #324; wind standoff pick #169 | Giant spider carrier; default rotor+lift-jet short hops; airship long-range only, switchable per trip; mission planner; rack-cassette; wind standoff (card: add #324 now) |
| 7 observer, FIG. 9, claims 29–32 | #302 narrowed; picks #5, #17, #18 | Ask-first and all-undoable observer, narrowed; answers as training labels (pick #5); one-time token (pick #17); reversible with undo, irreversible always ask (pick #18); self-diag harness |
| 8 memory packages, FIG. 10, claims 33–37 | picks #170–#173, #179 C | Hex still-flat modules, not spheres (#170); interleaved cooling channels (#171); optional stepped stack (#172); faceted capsule of planar dies only as a later variant, thinning methods not described (#173); C-tier hex modules on a rectangular interposer first (pick #179,  "For C. Yes") |
| 8 micro-ring option, claim 36 | pick #10 | Resonant micro-rings, public, to lower optical switching energy; included because filed-text keyword search found no hit; counsel flag for new-matter vs 64/205,038 |
| 9 mechanical stop, FIG. 11, claims 38–44 | picks #175–#178 | Stored-energy trip (#175); two mechanical paths (#176); high-level independent stop in this filing, no keying, no codes, no product name in claim text (#177); default all printers and build equipment, big-only kept as a switchable alternative ("this step have both";  all printers as the default) |
| 10 fuel/power, FIG. 12, claims 45–46 | #319 rider | Platform fuel and power combos only; no recipes (card: add #319 rider now; sealed recipe lane out) |
| 11 nearshore, FIG. 13, claims 47–49 | #316 rider | Short nearshore tsunami add-on: wall, pillar belt, reversible PTO (card: add #316 rider now; low novelty flagged) |
| 12 coastal sliver, FIG. 14, claims 50–51 | #320 civilian sliver only | Sensors, drag array on piles, surge gates; not a storm stopper; no delivery of any kind (card: add #320 rider, civilian coastal sliver only; sealed lanes out) |
| 13 growing structures, FIG. 15, claims 52–53 | #295 rider | Food-security rider tied to waste heat and factory delivery |
| General / recapture / claim 55 | standing recapture rule | Recapture never exceeds energy given off |
| Cross-reference table | record | Exact application numbers and short titles copied from the PPA-18 specification, plus 64/206,175 |

Deferred (not in this packet): #322, #323, #321 v2, #317 (counsel-gated; the  Nov 27 card).

Checks (src/check.py): leak scan clean on all five upload/reference PDFs; FIG. 1–15 all referenced; 55 claims (13 independent / 42 dependent); abstract 150 words; drawing numerals all in the specification after application-number fragments are excluded; PPA-17 and PPA-18 SHA-256 sums unchanged.

Sims added this run (registered in STEP4-SIM-LIBRARY, tests in test_simlib.T27, needs_sim 0 for the gaps found): LIB-food_heat_farm_337 (INV295), LIB-resonant_microring_switch_337 (PICK10), LIB-observer_selfdiag_337 (PICK5 / INV302). Library total after this run: 285 registered sims. Other IN NOW rows were already served by earlier library entries (carrier, spider-print, memory shapes, mechanical-stop A/B, coastal, fuel, and factory sims).


## Revision v2 source trace (/)
| Packet item | Source | Sim |
|---|---|---|
| §14 loop 920, rule 922, head 924, streams 926, section 928/930, digester 932, fuel unit 934, feedstock 936, used oil 938, metal 940; claims 56–62 | (spiders doing garbage) + picks #180–#184, #187, #189 | spider_garbage_loop_341, spider_onsite_process_341, garbage_biogas_co2_341, efuel_his_plant_341, print_material_sub_341, asphalt_lube_alts_341, al_sell_keep_both_344 |
| §15 kit modules 960/962/964/966; claims 63–64 | ("all larger kits mobile") | mobile_kit_fleet_344 |
| §15 driver units 980/982/984, chooser 986, point 994; claims 65–67 |, corrected (drivers drive or fly, carried by carrier) | driver_fly_or_drive_344 |
| §6 ground-drive 988; claims 68–69 | (basis ship-lift carriers) | carrier_ground_maneuver_344 |
| §10 no-petroleum paragraph; claim 70 | / ("No oil") + pick #183 | noil_powertrain_compare_344, noil_vehicle_range_344 |

Checks v2 (src/check.py): leak scan clean on all upload/reference PDFs; FIG. 1–18 referenced; 70 claims (16 independent / 54 dependent); abstract 150 words; all drawing numerals in the specification; PPA-17 and PPA-18 unchanged.


## Revision v3 source trace (card)

| Where | Source | Sim |
|---|---|---|
| §16 unit 740–753, dock 754; claim 71 | the small flying spider drones (Nov 27, key HSPYDRONE1); builds on the drone fan-tech-for-climbers and superlink-mapping messages, picks #97 (climber swarm), #98 (hive), #117 (rescue sensing), #324 carrier cassette | spider_drone_endurance_346, _survey_346, _search_346, _traffic_346, _link_346, _climber_assist_346 |
| perch-and-watch 756; claims 72, 76 | pick #191 | spider_drone_endurance_346 (perch hours) |
| climber-back dock 758; claim 73 | pick #192 | spider_drone_dock_192 |
| line-carry 760/762; claim 74 | pick #193 | spider_drone_linecarry_193 |
| tether 764/766; claim 75 | pick #194 | spider_drone_tether_194 |
| search planner 768/770/772; claims 77–78 | pick #195 | spider_drone_podgrid_195, spider_drone_search_346 |

Checks v3 (src/check.py): leak scan clean on all upload/reference PDFs; FIG. 1–20 referenced; 78 claims (18 independent / 60 dependent); abstract 149 words; all drawing numerals in the specification and vice versa; PPA-17 and PPA-18 unchanged.

## v4 build-detail addendum (Fri Nov 27 2026, America/Los_Angeles)
| v4 item | Source | Rows |
|---|---|---|
| §17 tables for §1–§15 parts (where / does / made of) | Restated from PPA-19 v3 §1–§15 text (same numerals) | #301, #305, #318, #324, #302 (list only), #319, #316, #320, #295 |
| Bought-vs-printed list under 152/146 | RESULTS- "Printable vs not" (/ spider-print + speed-first picks) | #301, #305 |
| Terrain kits 1001–1009, FIG. 21, claim 79 | RESULTS- kit table (all-terrain / #305 expansions) — kit kinds only; no sim numbers copied | #305, #318 |
| Site making order, claim 80 | v3 §2–§3 + RESULTS- speed-first order | #301, #305 |
| Stop 600 fitting order | v3 §9 | mechanical stop (picks #178) |
| Waste-loop site order | v3 §14–§15 | #180–#190 picks |
check.py (numerals extended to 4-digit 1000–1999): ALL OK. Trade-secret screen (PPA-20 method): 0 hits. needs_sim 0.
