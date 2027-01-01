# SIM-COVERAGE — 

Every new row is mapped to a sim or to needs_sim / needs bench. Existing registered sims (735 after this run’s 12 were added; 723 were already in the library) remain in the run. Sims are pointers, not proof.

| Sim | Serves | worst / mid / best | Unit | Flags |
|---|---|---|---|---|
| sim_convection_loop_ | INV-371, INV-351, INV-276, #276, #151, #356 | 26.5 / 366.9 / 2368.5 | W heat carried (model) | model-only=True; needs bench=True |
| sim_ice_store_capacity_ | INV-351, INV-371, INV-332, #2 | 29.78 / 59.55 / 148.89 | kWh latent (model, usable frac ASSUMED) | model-only=True; needs bench=True |
| sim_ice_placement_buoyancy_ | INV-351, INV-371 | -1 / 0 / 1 | buoyancy-assist sign (model: below / side / above) | model-only=True; needs bench=True |
| sim_steam_riser_power_ | INV-343 | 1.1 / 11.0 / 66.0 | kW electric (model, ASSUMED mdot and eta) | model-only=True; needs bench=True |
| sim_master_flush_sequence_ | INV-367, INV-368, #167, #321 | 560.0 / 280.0 / 96.0 | s to seal+drain 8 sections sequential (model, ASSUMED) | model-only=True; needs bench=True |
| sim_pumpfree_head_cost_ | INV-356, #151 | 31.4 / 11.8 / 3.9 | W continuous lift cost at 0.2 kg/s (model; worst=tallest head) | model-only=True; needs bench=True |
| sim_vibration_recapture_ | INV-345, #171 | 0.05 / 1.5 / 15.0 | W recovered (model, ASSUMED leftover and eta) | model-only=True; needs bench=True |
| sim_latch_outage_battery_ | INV-361, INV-360 | 0.0833 / 0.25 / 0.8333 | Wh stored (model, ASSUMED) | model-only=True; needs bench=True |
| sim_ground_hub_receive_ | INV-369, INV-370, INV-372, #322 | 0.15 / 4.0 / 60.0 | MW delivered at ASSUMED input and PUBLIC eta (model only) | model-only=True; needs bench=True |
| sim_nose_eye_beam_safety_ | STAND-NOSE-EYE, #277, #285, INV-369 | 0 / 1 / 1 | option present (0 no / 1 yes); mid=on-site only, best=path+site | model-only=True; needs bench=True |
| sim_build_in_space_screen_ | STAND-SPACE-BUILD, INV-370, INV-365, INV-354 | None / None / None | see SPACE-BUILD-LIST-.md (open categories only) | model-only=True; needs bench=True |
| sim_twoway_cable_monitor_ | INV-358 | 0 / 1 / 1 | monitor-path available when return energy is unused (0/1) | model-only=True; needs bench=True |

## Gaps found and added
- No dedicated first-order sim existed for the Roman / hot-bottom / cool-top loop as a building store, the ice-above placement, steam-riser credits, lock-door/master-flush sequence, ground hub receive, pump-free head cost, vibration recapture after dampeners, latch-outage battery box, or nose/eye beam-safety option. Those 12 sims were built and registered this run.
- INV337 and INV356 still need a tag-dictionary fix so the combine score is not zero; physics for #356 is in sim_pumpfree_head_cost_.
- Many earlier rows already had registered sims; they were re-included in this full combine, not dropped.
