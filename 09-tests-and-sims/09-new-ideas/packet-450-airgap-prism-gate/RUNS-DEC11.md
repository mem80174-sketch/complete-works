# RUNS, JX-PPA-063 (row 450), Dec 11, 2026

Walk of the words "light would enter and not escape" into two checks, run today with standard relations (python, this build). Labels: DERIVED = from public relations; ASSUMED = input chosen for the run. No measured value is rounded.

| Check | Inputs | Result | Label |
|---|---|---|---|
| Stray light left after n bounces in the trap, R^n | R 0.05 / 0.02 / 0.01 (ASSUMED dark linings); n 1, 2, 3, 5 | n 3: 0.000125 / 8e-06 / 1e-06; n 5: 3.125e-07 / 3.2e-09 / 1e-10; n 1: 0.05 / 0.02 / 0.01; n 2: 0.0025 / 0.0004 / 0.0001 | DERIVED |
| Vent tube as waveguide below cutoff, round tube | 54.58 / (1.706 D) dB per unit length | 31.992966 dB per diameter; 3 D: 95.978898 dB; 5 D: 159.96483 dB | DERIVED |

Limits: the trap figure ignores light that reaches the mouth without bouncing (the C-shaped path is there to remove that line of sight) and is in addition to the gate and the hardware rule that no emitter inside faces the entry. The waveguide figure holds only far below cutoff.
Not run: world-best benchmark against commercial data diodes, measured isolation of a built entry, gate behavior of 64/210,233 in this use (bench).
