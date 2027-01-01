# More games / puzzle mechanics as decoys, traps and learning challenges (project)

The words: "". Already the: checkers, chess, go, mahjong, dominoes, connect-four, puzzle pieces where only certain pieces connect, mazes/DOS-like games, mirror-houses, dead ends, bounce-backs. Added here: reversi/othello, backgammon, shogi, xiangqi, nim, sliding puzzles, sudoku, nonograms, mazes of mazes, labyrinths with teleports, card/bluffing, tower of hanoi, constraint/matching, procedurally generated endless levels, adaptive adversarial traps. Generic puzzle logic only, no exploit code.

## How it is measured
- MEASURED rows: I actually generated instances and counted nodes expanded by a naive solver and by a smarter one (heuristic / propagation / closed form) vs the defender cost to generate (and verify) the instance. STAND-IN rows: assumed effort numbers (not measured), so treat them as indicative only.
- Value = attacker effort per unit of defender cost. Cases: worst = attacker has the smart solver, mid = geometric mean, best = naive attacker.

## (a) Decoy value (sorted by mid-case value; value worst / mid / best)
| game | basis | defender cost | attacker naive | attacker smart | value w / m / b | verdict |
|---|---|---|---|---|---|---|
| go (the, bigger board) | stand-in | 361 | 1e+12 | 1e+09 | 2.77e+06 / 8.76e+07 / 1e+09 | REAL VALUE (all attacker strengths) |
| chess | stand-in | 64 | 1e+09 | 1e+07 | 1.56e+05 / 1.56e+06 / 1.56e+07 | REAL VALUE (all attacker strengths) |
| shogi | stand-in | 81 | 5e+08 | 1e+07 | 1.23e+05 / 8.73e+05 / 6.17e+06 | REAL VALUE (all attacker strengths) |
| xiangqi | stand-in | 90 | 5e+07 | 5e+06 | 5.56e+04 / 1.76e+05 / 5.56e+05 | REAL VALUE (all attacker strengths) |
| adaptive adversarial trap (difficulty follows the attacker) | stand-in | 400 | 1e+08 | 5e+06 | 1.25e+04 / 5.59e+04 / 2.5e+05 | REAL VALUE (all attacker strengths) |
| card/bluffing game (poker-like) | stand-in | 52 | 1e+06 | 1e+05 | 1.92e+03 / 6.08e+03 / 1.92e+04 | REAL VALUE (all attacker strengths) |
| procedurally generated endless levels | stand-in | 200 | 1e+06 | 3e+05 | 1.5e+03 / 2.74e+03 / 5e+03 | REAL VALUE (all attacker strengths) |
| reversi/othello | stand-in | 64 | 5e+05 | 5e+04 | 781 / 2.47e+03 / 7.81e+03 | REAL VALUE (all attacker strengths) |
| tower of hanoi (n=22, must submit every move) | measured | 2.12e+03 | 4.19e+06 | 4.19e+06 | 1.98e+03 / 1.98e+03 / 1.98e+03 | REAL VALUE (all attacker strengths) |
| backgammon (dice, luck) | stand-in | 60 | 3e+05 | 3e+04 | 500 / 1.58e+03 / 5e+03 | REAL VALUE (all attacker strengths) |
| connect-four style search (depth 8) | measured | 42 | 2.42e+05 | 4.05e+03 | 96.5 / 745 / 5.75e+03 | REAL VALUE (all attacker strengths) |
| mirror-house / dead ends / bounce-backs | stand-in | 300 | 1e+05 | 2e+04 | 66.7 / 149 / 333 | REAL VALUE (all attacker strengths) |
| sliding puzzle 8 | measured | 9 | 7.54e+03 | 142 | 15.8 / 115 / 838 | REAL VALUE (all attacker strengths) |
| constraint/matching puzzle (jigsaw where only some pieces connect) | stand-in | 300 | 1e+05 | 1e+04 | 33.3 / 105 / 333 | REAL VALUE (all attacker strengths) |
| nonogram | stand-in | 100 | 2e+04 | 2e+03 | 20 / 63.2 / 200 | REAL VALUE (all attacker strengths) |
| sliding puzzle 15 | measured | 16 | 1.31e+04 | 32 | 2 / 40.5 / 821 | real vs generic/naive attackers only |
| labyrinth with teleports | stand-in | 500 | 5e+04 | 2e+03 | 4 / 20 / 100 | real vs generic/naive attackers only |
| sudoku (24 clues) | measured | 81 | 4.11e+04 | 17 | 0.21 / 10.3 / 507 | real vs generic/naive attackers only |
| nim (5 piles up to 7) | measured | 5 | 276 | 1 | 0.2 / 3.32 / 55.2 | real vs naive attackers only |
| maze (40x40) | measured | 3.2e+03 | 2.01e+03 | 3.2e+03 | 1 / 0.793 / 0.629 | JUST COST (attacker effort ~ defender cost) |
| maze of mazes (3 nested 25x25, must solve all) | measured | 3.75e+03 | 2.22e+03 | 3.75e+03 | 1 / 0.769 / 0.592 | JUST COST (attacker effort ~ defender cost) |

## Adaptive trap (difficulty follows the attacker), stand-in
Static instance: attacker time 10 / 100 / 1000 steps (worst/mid/best). Adaptive: 1000 / 10000 / 100000 steps at about 10x the defender cost: the adaptive trap is the strongest time-waster per unit cost, because a fast attacker cannot just out-compute a fixed instance.

## (b) Learning challenges for the observers/brains (stand-in)
Skills trained: planning, constraint propagation, opponent modelling / bluff, spatial / path, combinatorial / counting, adaptivity / non-stationary. Greedy cheapest set that covers all six skills: backgammon (dice, luck), nonogram, reversi/othello, labyrinth with teleports, constraint/matching puzzle (jigsaw where only some pieces connect) (coverage 1.0 on every skill). Adding the rest gives no new skills, only more cost, so for training use a small diverse set; use the larger set for decoys.

## What adds real value vs just cost
- REAL VALUE: tower of hanoi (the attacker must submit every move no matter how smart its solver; defender verifies by sampling), procedurally generated endless levels, adaptive adversarial traps, the big strategy games (chess/go/shogi/xiangqi: huge effort, but these effort numbers are stand-ins), card/bluffing (opponent modelling), constraint/matching, mirror-house/dead-end/bounce-back, nested mazes only when combined with bounce-backs/gates.
- JUST COST: a plain maze, even a maze of mazes (measured: a smart attacker walks it in about the defender's own generation cost), nim (closed form, one operation), sudoku with constraint propagation (measured 17 vs 41,000 nodes), sliding puzzles with a good heuristic. They are only useful against naive attackers, so use them as cheap filler layers, not as the main wall.
- Honest limit: all decoy values assume the attacker cannot tell a decoy from real progress; mirror-house/dead-end/bounce-back and the endless depth (see PRESTAGE-AND-DEPTH report) are what keep that illusion up.

Tests passed: 15/15.
