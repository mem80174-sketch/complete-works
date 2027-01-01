# SIM-COVERAGE — FULL RUN

 (America/Los_Angeles)

Sims in the loop: 1705; executed 1680. Not executed: 14 private (named only), 6 long benches (reused, not re-executed), 4 backfills (needs_sim, covered by LIB sims), 1 recording only (needs_cmp_buyers_, not physics).
Tests: 2321 (PASS 2211, PARTIAL 92 ordering notes, PRIVATE 14, NOT RUN 4, FAIL 0). Checks: {'PASS': 16, 'DEFERRED': 1}.

## Gaps found at the pre-run gate and added (now executed)

| id | serves | model | headline (worst / middle / best) | unit |
|---|---|---|---|---|
| earlier_s4b_rocket_chamber_ |, HENG-NOV20-1 | sims_.s4b_chamber | 0.9511 / 0.881 / 0.5286 | score edge of the best the chamber option over the best PUBLIC option, "more push" priority (step 4 priority score, first-order) |
| earlier_s4_rocket_ |, HENG-NOV20-1 | sims_.s4_rocket | 162 / 239 / 310 | throat gas-side wall temperature cut (K) of the lowest the channel method vs plain channels; all methods kept as modes |
| earlier_s4_channels_ |, HENG-NOV20-1 | sims_.s4_channels | 16.7465 / 13.9706 / 11.2502 | hottest-spot wall rise (K) of the lowest channel method in each case; all methods kept as modes (straight, tree, leaf vein, cluster root, co |
| needs_engine_sketch_items_ |, | sims_.sketch_items | 1.2 / 1.5 / 2 | wall surface multiplier of ribbed panels vs smooth (1 + 2 h/p) for rib height/pitch 0.1 / 0.25 / 0.5 (EXAMPLE sweep, NOT the) |
| needs_engine_bunch_move_stack_ |, HENG-BUNCH-SAMEBELLS1, HENG-STACK3HOLES1 | sims_.bunch_move_stack | 0.6462 / 0.6863 / 0.7778 | hole fill share for same-size engines packed in one hole at the starting counts and the 7-count step (PUBLIC packing), shown for 3 / 4 / 7 e |
| needs_engine_holes_nipple_flame_fuel_ |, HENG-HOLE-CONTAINS-ENGINES1 | sims_.strong_short_fuel | 0.5057 / 0.4046 / 0.3034 | vertical gravity-loss share of ideal delta-v for one burn, mass ratio 3 (EXAMPLE), upper bound; stronger push = shorter burn = smaller share |
| needs_engine_name_or_size_ |, HENG-NAME-OR-WHATEVER1, HENG-NOT-ALL-SAME-SIZE1 | sims_.one_type_one_size | 1.4243 / 1.1765 / 1 | unit build-cost multiplier vs one engine type and size (Wright learning curve, PUBLIC): 3 sizes at 80% / 2 sizes at 85% / one size |
| needs_engine_twoway_onetype_ |, HENG-TWOWAY-STEPS1 | sims_.twoway_onetype | 0.5759 / 0.2879 / 0.1152 | share of engines that must move to reach a side-force need of 10% / 5% / 2% of thrust at a 10 deg swing (EXAMPLE need and swing, NOT the) |
| needs_engine_flame_effects_ |, HENG-FLAME-EFFECTS1, HENG-FLAME-BOTTOM1 | sims_.flame_effects | flame out the open bottom / where the 2-way up arrow meets the engine / short strokes = flame effects (the marks) | rule check of the confirmed flame-effects location (label, no numbers) |
| needs_engine_shafts_company_ |, HENG-SHAFTS-COOLANT-FUEL1 | sims_.shafts_company | 16.7465 / 13.9706 / 11.2502 | hottest-spot wall rise (K) of the lowest channel method in each case; all methods kept as modes (straight, tree, leaf vein, cluster root, co |
| needs_engine_holes_clusters_move_ |, HENG-HOLES-T4085U1 | sims_.holes_clusters_move | 0.6462 / 0.6863 / 0.7778 | hole fill share for same-size engines packed in one hole at the starting counts and the 7-count step (PUBLIC packing), shown for 3 / 4 / 7 e |
| needs_engine_shaft_count_size_ |, | sims_.shaft_count_size | 0.9236 / 0.9659 / 1 | turbulent heat-gain / pressure-drop-gain ratio, N shafts vs one, same total flow area (N^0.6 / N^0.625): N=24 / N=4 / N=1 (SWEEP, NOT the); |
| needs_all_shapes_full_ |, | sims_.all_shapes_full | 0.0583 / 0.0682 / 0.0858 | laminar heat moved per unit pressure drop, Nu_H/fRe (PUBLIC constants), across all tested shapes (hex, capsules, triangles, comb, and shapes |

## dedicated tests

| test | status | info |
|---|---|---|
| test__queued_items_executed | PASS | 13 queued - items executed by dedicated first-order models |
| test__no_overunity | PASS | E_out <= E_in on all models |
| test__no_invented_count_size | PASS | none of ['the shaft count is', 'the shaft size is', 'the number is', '3 is best', '4 is best', 'the layout is', 'the locked', 'the best is'] in model outputs |
| test__holes_kept | PASS | 12 and 6/2/6 both kept; no locked total; 8 not the |
| test__starship_heights | PASS | all three PUBLIC heights kept; none picked |
| test__all_shapes_full | PASS | hex, capsules, triangles, comb + shapes already in run tested across the full item set (19 shape words) |
| test__private_absent | PASS | private words absent from loop outputs |
| test__earlier_s4_rerun | PASS | Nov 20 scripts re-run in sandbox, byte-identical; labelled earlier run-recorded, NOT the locked pick; vein is one |

Still not run: test_item_HALSR1, test_item_HWHOLESYL-ON, test_item_HWHOLESYL-OFF, test_item_HCUDAGAP1 (no executed sim serves them yet; needs_sim, kept, no invented numbers). needs_cmp_buyers_ is a recording of the C/M/P buyer words, not a physics sim.
