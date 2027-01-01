# SIM-COVERAGE 

| Knob / route | Sims and tests | Gap found → added |
|---|---|---|
| R01 height/gravity to motion | E15; Lean stage/chain ledger; Syldrun loop | added this run |
| R02 motion to electricity (generator, regen braking) | E16; Lean stage/chain ledger; Syldrun loop | added this run |
| R03 electricity to motion (motors, pumps) | E16 (motor eta OPEN); Lean stage/chain ledger; Syldrun loop | added this run |
| R04 fuel burning to heat (with catalytic clean-up) | E14; Lean stage/chain ledger; Syldrun loop | added this run |
| R05 light to chemical (plants) | E17; Lean stage/chain ledger; Syldrun loop | added this run |
| R06 battery / fuel cell / electrolysis | E14; Lean stage/chain ledger; Syldrun loop | added this run |
| R07 electricity to light (lasers, LEDs) | E6 (wall-plug OPEN); Lean stage/chain ledger; Syldrun loop | added this run |
| R08 light to electricity (solar, photodiodes) | E4, E5, E6; Lean stage/chain ledger; Syldrun loop | added this run |
| R09 electricity to heat (resistance) | E8; Lean stage/chain ledger; Syldrun loop | added this run |
| R10 heat to electricity (thermoelectric) | E3, MC; Lean stage/chain ledger; Syldrun loop | added this run |
| R11 heat to work (engines, expansion) | E1, E2, E14; Lean stage/chain ledger; Syldrun loop | added this run |
| R12 waste-heat recapture | E1, E3, MC, Lean recapture; Lean stage/chain ledger; Syldrun loop | added this run |
| R13 conduction spreading | E11; Lean stage/chain ledger; Syldrun loop | added this run |
| R14 convection (fluids, gases) | E12; Lean stage/chain ledger; Syldrun loop | added this run |
| R15 radiating heat away | E7; Lean stage/chain ledger; Syldrun loop | added this run |
| R16 friction to heat | E1 (friction heat recapture); Lean stage/chain ledger; Syldrun loop | added this run |
| R17 tension / springs / constriction | Lean ledger (elastic eta OPEN); Lean stage/chain ledger; Syldrun loop | added this run |
| R18 metabolism / biological | E18 (biology only); Lean stage/chain ledger; Syldrun loop | added this run |
| R19 melt-freeze / boil-condense storage | E13; Lean stage/chain ledger; Syldrun loop | added this run |
| R20 magnetic fields and radio | E20; Lean stage/chain ledger; Syldrun loop | added this run |
| Mat classes (11) | E11 conduction, E12 convection, E13 phase change, E14 chemical, E19 plasma; Lean every_mat_has_route | added |
| Every invention row | routes mapped per row (HEADLINES-PER-INVENTION.json), sims by route | added |
| Core A / converter Z | E6, E8, E10, E12 + sims | extended |
| Pendulum (/) | Lean loop_no_gain, chain_out_le_first_in | added |