# CLEANUP — Gap 1 (–) and Gap 2 (missing sims), 
- Gap 1: – appended verbatim (late ingest, after in file order; the shared loader reads all six).
- Gap 2: 17 new sims in STEP4-SIM-LIBRARY/simlib.py (source copy gap2_sims.py), registered, test T36. Results: scratch/ALL-SIMS-GAP2.json.
  PASS 13; PASS mid/best but FAIL worst 3 (splitbay_interlock_196, power_nose_208, debt_path_216); FLAG 1 (closed_box_203: 45 ft vs CA 40 ft single-vehicle limit).
- Registry: 377 sims re-run, 0 errors; 40 tests OK. needs_sim = 0 for every PICK/CHOICE in the sealed file (#28 declined , kept out).
- Choices 201–203, 205–209, 215–217 are still NOT the until picked; numbers are first-order pointers.
