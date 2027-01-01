# Skipped and low-ranked — 

- Skipped pairs: 0. Low-ranked (bottom 2%) pairs cycled back to the next run: 426,241.
- Low on purpose (kept, not dropped):
  - empty air gap (worst cooling, kept for isolation);
  - dimples on UHV trap surfaces (NO, sim);
  - dimples on the buffer itself (no energy gain);
  - fold-8 on GPU logic (heat fails);
  - qubit-side fold of optical trap chips (optical access).
- Tag artifacts:
  - HPACKRACK1 = HPICKSC4 and HFOLDNON1 = HPACKSTACK1 in pair scores (shared tags);
  - the dimple–HTRAPMK1 pair scores high (98th) even though the sim says NO on UHV surfaces. The sims govern.
