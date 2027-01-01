# SIM-COVERAGE . Model-only, needs bench.

| Idea id | Sim function(s) | Tests | Gap found → added |
|---|---|---|---|
| W11 / TriAttention baseline | run_paged (none/order/hole), calibrate, evaluate | tri_anchor_reproduced_speed/mem; order_compaction_frees_most_blocks; evict_in_place_frees_almost_nothing | — |
| #117/#118 (/), #87 archive | evaluate (R, link, tier_bits), light_energy | recall_never_exceeds_full; no_over_unity | divert B3072 case added; R sweep 1024/2048/4096 added |
| #147 , K4 (Q5) | run_paged k=128/64/32/16, hw | test_loops_fixed_point_equal_exhaustive | k<128 with S≠16 first skipped → cycled back in (16 paged runs) |
| #108 cul-de-sacs | run_paged none S=1/4/8/32 | — | no-compaction block-size sweep added |
| #342 packing + catch-net | bits_eff, QPEN, CATCHNET_3BIT_RECOVERY | — | 3-bit without catch-net added as a comparator |
| marking bits | POSMETA (hole-fill tags) | — | — |
| #107 Syldrun | syldrun_learning (6 passes) | — | — |
| crystal unit HW engine / tunnel HBM (/) | evaluate hw, hbm | — | — |
| cube light-trap, #96/#190/PIN/#188 | cavity_capture, sweep_light, light_energy | capture_le_1, clear_walls_leak_most, retro_corners_worse_than_faces | — |
| rooms tailored vs one-size, moving cells | kv_rooms, speed_table, rooms knob in merged loop | physical_turn_too_slow_for_token | — |
| shapes/materials/reflectors/channels | area_unit_volume, cooling_rank (reuses /), lattice_hops, improve_loop | capsule_less_wall_than_cube, sphere_is_min, hex_fewer_hops, loops_converged | hollow 15% added |
| #149 doors | lattice_hops | hex_fewer_hops | — |
| #286 H-tree | — | — | needs_sim on KV (kept, no number) |
| cube floorplan | speed_table, loop_rubik_physical | — | — |
