# Lean 4 checks 

Credit: the project, with the AI assistant review (project-tooling). Project: `SongProofs/` (Lean 4 v4.36.0 + Mathlib, created with `lake new SongProofs math`; no earlier Mathlib project was found on this box).

**Lean proves the math, not the physics.** Each theorem checks a formula the pipeline uses. Whether air, oil and speakers obey that formula is a separate question for the bench.

Build: `cd SongProofs && lake exe cache get && lake build`. Status: **all files compile, no `sorry`**. `#print axioms` lists only the standard `propext`, `Classical.choice`, `Quot.sound`.

| theorem | file | statement |
|---|---|---|
| `antiphase_cancel` | StillPoint.lean | equal-amplitude antiphase sinusoids from equidistant sources sum to 0 for all t |
| `null_depth_sq` | StillPoint.lean | |1-(1+d)e^(i phi)|^2 = d^2 + 2(1+d)(1-cos phi) (the null-depth formula in the code) |
| `null_depth_matched` | StillPoint.lean | with d = 0 the null depth is 2(1-cos phi) |
| `null_floor_amp` | StillPoint.lean | the null can never be deeper than the amplitude mismatch d^2 allows (d >= -1) |
| `mde_iff` | Stats.lean | threshold/MDE inequality: z_b <= (a - z_a s)/s  iff  a >= (z_a + z_b) s |
| `sidak_le_bonferroni` | Stats.lean | 1-(1-p)^n <= n p for 0 <= p <= 1 |
| `fixed_antiwave_cannot_cancel` | Stats.lean | for any fixed s, sum (n_i - s)^2 >= sum (n_i - mean)^2 (a fixed anti-wave cannot remove random noise) |
| `lever_small_angle_under` | Stats.lean | optical lever: 2 L theta <= L tan(2 theta) for 0 < 2 theta < pi/2 (the small-angle formula slightly under-reads) |
