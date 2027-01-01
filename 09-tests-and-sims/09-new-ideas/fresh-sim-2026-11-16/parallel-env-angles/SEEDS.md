# Seeds used (parallel-env-angles, 16–17 Nov 2026 PT)

| Sim | Seed(s) | What the seed drives |
|---|---|---|
| env_screen (rngfix, merged) | 23 (reproduction), 1116104 (own) | link-model base seed (redesign.py `_SEED`, per-call generator [seed, crc32(key)]) |
| angle_screen (rngfix, merged) | 23 (reproduction), 1116105 (own) | same |
| vacuum_screen | none | no random draws |
| radiator_screen | 20261116 (reproduction), 1116102 (own) | vent-sim activity traces (VENT_SEED) |
| acoustic_screen + vent_sim | 20261116 (reproduction), 1116101 (own) | vent-sim activity traces |
| ext_checks | 1116106 | 3-D prism ray Monte Carlo and tolerance stack |
| env_rack, fit_check | none | deterministic |
| nature_towers, nature_towers_c30 | 1116107 | link-model base seed |
| nature_pins_lbm, nature_pins_aspect | 1116108 (logged; solver deterministic) | — |
| nature_spreader | 1116109, repeat 1116110 | Voronoi cell centres |
| nature_geom | 1116111 | (generator set; packing, network and shells are deterministic) |
