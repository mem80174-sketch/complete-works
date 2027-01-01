# SIM COVERAGE — 
- Registry: 619 sims (+6 this turn, all `LIB-<fn>_`, added -20261128). Ran OK: 618. Errors: none. needs_sim = 0; unserved new keys 0; picks unserved 0 (PICK--1..6, PICK--1..8 and PICK--1..6 included); skipped 0; missing 0.
- Tests: 220/220 pass (212 earlier + 8 new in class).
- Backups before touching the library: simlib.py, REGISTRY.json, test_simlib.py `.bak-<ts>-pre-`.
- New sims (worst / mid / best):
  - PICK--4, HFINSWEEP1, PICK--8, HFINWAY1 -> fin_shape_size_sweep_ [1457 / 28241 / 80487]
  - PICK--4, HFINSWEEP1, PICK--1 -> black_perforated_fin_ [618.8 / 1342.2 / 2137.8]
  - PICK--4, HFINSWEEP1, HFINWAY1 -> fin_his_ways_composite_ [17083 / 41457 / 101814]
  - PICK--1, PICK--2, PICK--3, PICK--4, PICK--5, PICK--6, HPICKS3267CONFIRM1 -> picks_combined_ [3.171 / 10.251 / 10.387]
  - PICK--1, PICK--2, PICK--3, PICK--4, PICK--5, PICK--6 -> picks_modes_ [6 / 6 / 6]
  - PICK--1, PICK--2, PICK--3, PICK--4, PICK--5, PICK--6 -> adopt_everywhere_ [6 / 6 / 6]

Sim-library standing rules kept: sims never deleted; ASSUMED inputs labelled; bench tests flagged; honest worst / mid / best.
