# ERRATA LOG 


---
## ERRATA (added Sat Nov 28, 2026, run): tier ladder wording
Earlier text in this run said or implied that the tier order C < M < P holds for the model heat flux in every mode, and that a measured value never changes it. **Corrected result (paired per mode, 264 mode triples):** C is below M in 264 of 264; M is below P in 239 of 264 (lowest P/M ratio 0.883) (a second run, the recorder's own flat-header baseline, gives 237 of 264; both show the same effect). The 25 exceptions are modes where the model heat flux saturates at high head (a cap on the heat the liquid can carry), so more head adds nothing and the forced full head costs a little. A P-class pump can be throttled to the M head, so P is never worse in use and the effective ladder holds. The pump classes are ordered by head (2, 10, 50 kPa, ASSUMED), not by guaranteed heat flux. **A measurement can change this; bench test B15 decides.** The earlier per-fluid-mean statement was not wrong on average, only too strong per mode. All other numbers in this file are unchanged.

**Files touched or to be read with this note:**
- `run-pick5-/RESULTS-.md/.pdf` and `manifold3/MANIFOLD-V3-.md/.pdf`: errata appended (backups `.bak-<TS>-pre--errata`).
- `run-pick5-/bench/BENCH-CHECKLIST-B1-B15-` (row B15 and the sentence about a measured value): superseded by this note; the new one-page sheet is `bench/BENCH-RECORDER-SHEET-.pdf`. The original is left unchanged.
- `run-pick5-/decisions/CLAIM-SCOPE-DECISIONS-` item 5 ("keeps C < M < P"): read as "pump classes ordered by head"; unchanged claim (pump classes remain a dependent claim only).
- `run-pick5-/gov/` and `matrix/`: "C < M < P is set by pump class" means by head; unchanged.
- PN-3 draft : wording corrected; test `test_c_lt_m_lt_p_still_holds` updated to the paired per-mode form.

**Stale-on-pick items corrected this run:** `COUNSEL-INTAKE-CHEAT-SHEET.md` (two provisionals, $130, "I plan two") now nine provisionals, US only, $585 micro; decision item 19 (eight provisionals, $520) now nine, $585.
