# Sim coverage — 

- Registry sims: 536; ran OK: 535 (1 data-table entry, _sectors_92, is not a callable sim; same as); errors: 0
- Knobs checked: 222; unserved: 0; picks unserved: 0 (incl. PICK--SC1..5); combine skipped: 0
- **needs_sim = 0**
- Tests: 140/140 pass

New sims (kept, registered): pick1_link_modes_, pick2_buffer_dimples_, pick3_traffic_light_, pick4_one_pack_, pick5_fold_mix_, picks_everywhere_.

Assumptions flagged for a bench test:
- cell surface flux 1,000 W/m²;
- 1 mm gaps;
- coolant h 1,000–5,000 W/m²K;
- averaged dimple Nu 1.3/1.6/2.0 and friction 2.0/1.5/1.2;
- change rate 0.5/0.2/0.05;
- rise rate 1/0.5/0.1 K/s;
- 5 K amber band;
- pack overhead 10/15/20%, N 4/8/16;
- 3% loss and 4 m² footprint.
