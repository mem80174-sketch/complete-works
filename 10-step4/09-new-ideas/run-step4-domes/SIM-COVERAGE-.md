# Simulation & Test Coverage Table - Step 4 Domes Run 

| Idea ID | Dedicated Sim Function | Verification Assertions | Worst / Middle / Best Cases | Gaps Found & Status |
|---|---|---|---|---|
| `DOME-CLUSTER-1` | `sim_step4_domes_.py::sim_dome_shapes` & `sim_span_diameters` | Hex-Body Capsule #1, `land_util = 1.0`, shared-edge conservation `outer + 2*shared = 6*N`, monotonic uplift scaling, sweet-spot band `[100, 200] m` | All 3 cases | None (PASS) |
| `DOME-BREATHABLE-MEMBRANE-1` | `sim_step4_domes_.py::sim_weave_ratios` | Passive ACH >= 0, Darcy stack scaling across `5 / 15 / 25 Pa`, NRC bounded `<= 0.75` | All 3 cases | None (PASS) |
| `DOME-HYBRID-WEAVE-1` | `sim_step4_domes_.py::sim_weave_ratios` | `eta_pv < 0.337` Shockley-Queisser bound, zero over-unity, daylight/IR physical bounds | All 3 cases | None (PASS) |
| `DOME-COMMS-HUB-1` | `sim_step4_domes_.py::sim_joints_and_comms` | Friis/FSO link margins, Ka-band throughput strictly `< Shannon bound`, `HSYLCTL1` utilization `<= 0.94` | All 3 cases | 2 field-weather items flagged `needs_sim` (UV/dust fouling rate; storm FSO-to-RF handoff jitter) |
| `DOME-JOINTS-RIBS-1` | `sim_step4_domes_.py::sim_joints_and_comms` | Thermal expansion `dL = alpha * L * dT` over `95 K` (`-40 C` to `+55 C`), `150 km/h` wind gust safety factors | All 3 cases | None (PASS) |
