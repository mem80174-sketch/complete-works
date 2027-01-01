# Sim coverage — 

- Registry sims: 542; ran OK: 541 (1 data-table entry, _sectors_92, is not callable); errors: 0
- Knobs: 257; unserved: 0; picks unserved: 0 (incl. PICK--SC1..5); combine skipped: 0
- **needs_sim = 0**; tests **145/145** pass

New sims (kept, registered): latch_speed_fit_, latch_placement_, latch_pulse_tower_, latch_amber_, latch_everywhere_, sealed_choices_.

Assumptions to bench-test:
- toggle rate 0.5 / 0.2 / 0.05;
- bimetal snap 1–10 s;
- CMOS latch 10–50 ps;
- 10 Gb/s slot 0.1 ns;
- bursts of 1 / 16 / 64;
- amber rise rates (from).

Public anchors: MEMS flip time (US 6,303,885 B1; Corning US 6,473,545); laser turn-on 1 ns (Demir EcoLaser 2014); VR loop / hub lead .
