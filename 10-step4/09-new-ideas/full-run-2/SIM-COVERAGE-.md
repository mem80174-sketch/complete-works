# SIM-COVERAGE — full run
. No over-unity. needs_sim never blocks and never gets an invented number.

## New dedicated sims (19)
| sim | serves | worst / mid / best | unit | label |
|---|---|---|---|---|
| sim_q382_hallpetch_ | #382, Q62, HWIDMAN1, | 158.0 / 500.0 / 1581.0 | MPa added yield strength from plate/lath spacing (upper-bound trend) | derived (Hall-Petch; k ASSUMED 0.5 MPa m^0.5) |
| sim_q382_crack_deflect_ | #382, HWIDMAN1 | 1.0 / 1.5 / 2.0 | x fracture toughness vs same alloy without interlocking (pointer) | sim (ASSUMED toughening ratio from public deflection-model range) |
| sim_q382_heat_aniso_ | #382, HWIDMAN1, HWIDMAN-HOST1 | 1.12 / 1.8 / 3.02 | x along-plate vs across-plate conductivity (steers heat sideways) | derived (rule of mixtures parallel vs series; ratio ASSUMED) |
| sim_q383_pair_mass_ | #383, Q63, HHYBCAP-PAIR1, | 1.092 / 1.37 / 0.917 | paired mass / battery-only mass at peak-to-average 2/5/10 (lower is better) | derived (public typical Wh/kg, kW/kg; 1 kW avg, 1 h, 10 s peaks ASSUMED) |
| sim_q383_blend_vs_pair_ | #383, HHYBCAP-BLEND1, HHYBCAP-PAIR1 | 12.21 / 9.73 / 7.27 | blended one-cell (LIC) mass / paired mass for a 1 h store | derived |
| sim_q383_roundtrip_ | #383, HHYBCAP1, #86 | 0.807 / 0.892 / 0.931 | round-trip fraction when a peak passes battery->capacitor->load | sim (ASSUMED battery 85-95%, capacitor 95-98% round trip) |
| sim_q384_regen_feasible_ | #384, Q64, HSALTAC-WASTE1, | 2 / 2 / 2 | of 3 waste-heat sources hot enough to recharge the salt | derived (threshold ASSUMED from public 50-80 C range) |
| sim_q384_elec_cut_ | #384, HSALTAC1, PSALTAC1 | 21.0 / 32.0 / 45.0 | % of AC electricity removed (heat supplied by waste heat, not grid) | sim (latent share and parasitic share ASSUMED) |
| sim_q384_store_pointer_ | #384, HSALTAC1, #86, HSYLCTL1 | None / None / None | kWh(thermal) per m3 concentrated salt | pointer |
| sim_q385_tokens_per_min_ | #385, Q65, HAIVISION1, #10, #197 | 30960 / 4644 / 1548 | vision tokens per minute of video | derived (tokens/frame ~258 public-doc order, ASSUMED; activity ASSUMED) |
| sim_q385_privacy_leak_ | #385, HAIVIS-PRIV1, HAIVIS-SURV1, #87 | 1.00e-02 / 2.70e-05 / 1.00e-08 | probability a bystander identity passes every redaction layer | sim (per-layer catch ASSUMED; simlib.layered_escape) |
| sim_q385_deepfake_learning_curve_ | #385, HAIVIS-DFAKE1, HOBS1, | 0.529 / 0.569 / 0.706 | held-out accuracy after 20 passes (TOY data) | synthetic (toy separable features; 20 learning passes) |
| sim_q385_nomil_gate_ | #385, HAIVIS-NOMIL1, SEAL | gate on / gate on / gate on | civilian-only license + refusal of targeting tasks | rule check |
| sim_q386_sandpile_capture_ | #386, Q66, HSANDLN-FILL1, | 1.69 / 1.78 / 1.86 | x fill per cell in the deep-wide groove vs flat ground (thin-line ratio in notes) | sim (1-D toppling sandpile; repose 35/32/30 deg public dry-sand range) |
| sim_q386_lane_refill_ | #386, HSANDLN-FILL1, HSANDLN-SHAPER1, #81, PPA-FS-C | 0.373 / 0.045 / 0.005 | mean open gaps on a self-refilling wide lane (thin-lane value in notes) | sim (gap rate 2%/step ASSUMED; refill prob per step ASSUMED 0.05/0.3/0.8; thin lane refills only at shaper every 100 steps) |
| sim_q386_width_switch_ | #386, HSANDLN-COOL1, #110, #104 | 1.95 / 8.0 / 27.0 | x flow of the wide setting vs thin at the same pressure (heat-transfer coefficient ratio in notes) | derived (parallel-plate laminar flow, Nu constant) |
| sim_q386_queue_ | #386, HSANDLN1, HSYLCTL1 | 1.285 / 0.769 / 0.464 | p99 wait new/old at 85% load | sim (simlib.queue_lever; capacity gain from fewer gaps ASSUMED 0/5/15%) |
| sim_q386_lane_crosscheck_pointer_ | #386, #98, #102, #174, #177, PPA-FS-C, PPA-16 | None / None / None | combine percentile vs filed lane rows | pointer |
| sim__mobius_compose_ |, HMOBIUS1, #7, #218, PMOBIUS1 | 1.4e-16 / 2.3e-16 / 4.5e-16 | relative error, one composed Mobius map vs element-by-element (3 / 10 / 100 elements) | derived (ABCD / q-parameter Mobius composition; real equations) |
| heat_all_rows_ | #379 lane on rows #1-#386 | {"recovery pays (sim mid)": 41, "recovery pays only in best case": 164, "gates as modes only (no recovery lane)": 136, "recovery does not pay; heat-triggered capsule/gate modes only": 15, "private": 30} | lane | sim |
| mats_ion_screen_ | all mats | 99 mats | class flag | keyword class |

## Idea -> sim map for the new items
- #382 / HWIDMAN1, HWIDMAN-HOST1 -> sim_q382_hallpetch, sim_q382_crack_deflect, sim_q382_heat_aniso
- #383 / HHYBCAP1, -PAIR1, -BLEND1 -> sim_q383_pair_mass, sim_q383_blend_vs_pair, sim_q383_roundtrip
- #384 / HSALTAC1, -WASTE1 -> sim_q384_regen_feasible, sim_q384_elec_cut, sim_q384_store_pointer (needs_sim)
- #385 / HAIVISION1 + 4 gates -> sim_q385_tokens_per_min, sim_q385_privacy_leak, sim_q385_deepfake_learning_curve (20 learning passes), sim_q385_nomil_gate
- #386 / HSANDLN1, -SHAPER1, -FILL1, -COOL1 -> sim_q386_sandpile_capture, sim_q386_lane_refill, sim_q386_width_switch, sim_q386_queue, sim_q386_lane_crosscheck_pointer
- / HMOBIUS1 -> sim__mobius_compose; / HLEVBI1 -> existing #161 sims

## Registered sims pulled in and re-run
851: {"ok": 723, "ok_script_rerun": 99, "bench_reused": 6, "needs_sim": 4, "ok_new_": 19}. Library results identical to: 723/723. shapes_all_ needed one input file copied into the sandbox, then ran OK. Details: step4/REGISTRY-RERUN-.json.

## Gaps found and added
- Möbius had no sim -> added. #384 store size stays needs_sim (no salt property data). #385 real deepfake detection needs a public benchmark (sealed option 8).
