# SIM-COVERAGE . Model-only, needs bench.

| Idea | Sim | Tests | Gap → added |
|---|---|---|---|
| Cube+diodes per item | sims_cube_all_.py (light capture, leak, energy, hops vs hypercube, W1 share, diode drops, shapes) | hypercube_beats_hex, w1_gain_small, schottky_core_hurts, ideal_48V_tiny, every_item_has_verdict (5/5) | hypercube comparison added (hex first marked helps on RACKLINK → corrected to neutral) |
| CUDA crush vs best public | sims_crush_.py (public and the knob spaces, loop to max with 1- and 2-knob moves, conditional, link ceiling) | tri_reproduced, loops_fixed_point, his_ge_public, link_ceiling_bounded (4/4) | two-knob moves added (budget+divert must move together); isolation of learned recall vs link added |
| W2 store-free feed | — | — | no number possible (needs_sim) |
| Physical Rubik turn time | constant (ASSUMED 10–100 ms) | — | needs bench |
