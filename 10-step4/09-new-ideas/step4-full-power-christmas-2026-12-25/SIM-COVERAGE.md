# SIM-COVERAGE (Full-Power Christmas Day Step 4 V6 Grand Master, Dec 25, 2026)

| Idea / Group | Dedicated Sim Function | Unit Tests | Gaps Found & Added |
| --- | --- | --- | --- |
| H312CASC25, HALSCL25, HALAIRSW25 | super_battery_cascade() | test_02, test_06..test_10, test_12 | Thermal jacket, Cl2 loop, H2 recapture, honest Al-Air RT |
| HNETMARG25, HW2MREF24, HW2MBATT24, HW2MCONC24, HW2MTIRE24 | run_tier(), run_tier_v2() | test_01..test_05, test_13..test_18 | Full opex/capex, H2/Cl2 credits, co-location, Tier P ethylene removal |
| HHEXLOCK25, HDBLDONUT25, HW2MHUB24 | mechanical_hex_vs_spline() | test_11 | Hex vs spline stress, unsprung mass |
| HBASALTREB25, HF453BAS25, HCUSHWALL25, HVERTINT25 | basalt_hex_rebar(), furnace_453_basalt_melt(), cushion_wall_panel(), vertical_integration_feedstocks() | test_19..test_23 | Stiffness caveat, melt energy, areal density, feedstock routes |
| HSTLHYBREB25, HPRETENSBAS25 | steel_basalt_hybrid_rebar(), pretensioned_basalt_rebar() | test_24, test_25 | Rule of mixtures, pre-tension offset |
| HWELLSUB25 | wheel_well_subsystem() | test_26 | Braking-only recapture strictly below 100%; cruise net <= 0 |
| HBALLJNT25 | ball_socket_drive_joint() | test_27 | Latch capacity vs peak torque; platform traction split |
| HBASEBLEED25 | base_bleed_rear_wake() | test_28 | Base-bleed drag-cut bound with duct penalty |
| HRUBBEROFF25 | none yet | none | needs_sim |
| INV001-INV453 + private pointers (90) | run_full_power_combine.py (step4_scorer.hub_fair_scores) | full matrix, 0 skipped | Sealed cross-match table |

## V6 additions

| Idea | Dedicated Sim | Unit Tests | Gaps Found & Added |
| --- | --- | --- | --- |
| HHEXFORM25 | hexformer_modular_transformer() | test_29 | Lead time, cost saving, stray-loss share, N-1 pod capacity |
| HDCROD25 | dc_rod_spine_feed_door() | test_30 | Blind-mate swap capacity; beamed vs wired loss |
| HDUALWALL25 | dual_wall_hex_jacket() | test_31 | Salt isolation; wall heat flux; wall-only field caveat |
| HSURGECAP25 | surge_overvoltage_recapture() | test_32 | Swell recapture strictly below 100%; lightning to ground |
