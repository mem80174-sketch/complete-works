# SIM COVERAGE — 
- Registry: 613 sims (+19 this turn, all `LIB-<fn>_`, added -20261128). Ran OK: 612. Errors: []. needs_sim = 0; unserved new keys 0; picks unserved 0 (PICK--1..6 and PICK--1..8 included); skipped 0; missing 0.
- Tests: 212/212 pass (193 earlier + 19 new in class).
- Backups before touching the library: simlib.py, REGISTRY.json, test_simlib.py `.bak-<ts>-pre-`.
- New sims, key -> sim -> test (each with worst / mid / best):
  - PICK--1, HRELAYFILL1 -> relay_can_fillers_ (test_relay_can_coating_beats_filler_beats_cleaner) [W/M/B 17.0 / 137.0 / 696.0]
  - PICK--2, HCLEARCARRIER1, HRELAYFILL1 -> clear_carrier_fill_coat_clean_ (test_clear_carriers_bounded_and_ordered) [W/M/B 1.001 / 1.173 / 1.358]
  - PICK--1, HRELAYFILL1 -> fill_coat_clean_survey_ (test_survey_covers_earlier_items) [W/M/B 17 / 17 / 17]
  - PICK--4, HFARADAY1, PICK--6 -> faraday_places_ (test_faraday_return_falls_with_isolators) [W/M/B -28.3 / -43.9 / -68.3]
  - PICK--3, HGYRO1, HPICK3258CONFIRM1 -> gyro_stabilizer_options_ (test_gyro_hybrid_beats_rigid_and_passive_gyro_alone) [W/M/B 3.014 / 10.782 / 11.518]
  - PICK--3, HPRISMFOCUS1 -> prism_focus_spread_ (test_prism_focus_is_a_trade_not_a_free_gain) [W/M/B 1.0 / 1.0 / 1.205]
  - PICK--4, HCAPDOTS1 -> capsule_dots_energy_ (test_dots_do_not_pack_more_energy_by_packing_alone) [W/M/B 0.286 / 0.559 / 0.865]
  - PICK--5, HDAMPCLEAN1, HDAMPTYPES1 -> damper_types_cleaner_reuse_ (test_damper_hybrid_and_cleaner) [W/M/B 4 / 2 / 1]
  - PICK--6, HLAYOUTROT1 -> light_strip_layouts_ (test_light_strip_shapes_are_not_a_capacity_win) [W/M/B 1.011 / 0.988 / 1.001]
  - PICK--1, HPINHOLE1 -> pinhole_vent_cool_speed_ (test_pinhole_no_compromise_window) [W/M/B 205.3 / 958.7 / 1787.2]
  - PICK--2, HHOPCONFIG1 -> hop_shapes_configs_ (test_hop_light_aimed_beats_open_loop) [W/M/B 0.2122 / 1.0 / 1.0]
  - PICK--3, HPILOTFB1 -> pilot_feedback_sensors_ (test_pilot_loop_delay_decides) [W/M/B 3.547 / 10.586 / 10.598]
  - PICK--4, HCLEARGEL1 -> clear_body_encase_ (test_clear_body_water_wavelength) [W/M/B 2.06e-09 / 0.9048 / 0.9801]
  - PICK--5, HLATCHSIZE1 -> latch_shapes_sizes_materials_ (test_latch_shapes) [W/M/B 0.095 / 0.107 / 0.476]
  - PICK--7, HAPPLYOTHERS1 -> apply_prism_black_dimple_ (test_black_prism_dimple_apply) [W/M/B 3.456736890471498 / 2.075992283354982 / 1.3744649328080738]
  - PICK--8, HFINWAY1 -> his_fin_ways_ (test_fin_ways_and_record) [W/M/B 1376.3910437530515 / 2535.1398278593833 / 16633.335638910416]
  - PICK--7, HFILINGUPD1 -> filing_updates_ (test_filing_updates_content_only) [W/M/B 14]
  - CHOICE--1, CHOICE--2, CHOICE--3, CHOICE--4, CHOICE--5, CHOICE--6 -> sealed_choices_ (test_sealed_and_picks_map) [W/M/B 6]
  - PICK--1, PICK--2, PICK--3, PICK--4, PICK--5, PICK--6, PICK--1, PICK--2, PICK--3, PICK--4, PICK--5, PICK--6, PICK--7, PICK--8 -> adopt_everywhere_ (test_sealed_and_picks_map) [W/M/B 14]

Sim-library standing rules kept: sims never deleted; ASSUMED inputs labelled; bench tests flagged; honest worst / mid / best.
