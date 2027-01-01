# Self-naming / numbering / grading as a mechanism (main run) (project , /)

The idea (quote): "" and "That may work well ".

Model: STAND-IN (all rates are assumptions). A pool of 60 options per round, hidden true value, some options harmful and gaming their own grade, 8 peer graders of which some collude, an adaptive attacker that raises its inflation when not picked. Performance 0 = random pick, 1 = oracle. Values are the mean of the last 10 rounds over 30 repeats.

**worst**

| Option | honest perf | attacked perf | harm deployed (honest/attacked) | cost |
|---|---|---|---|---|
| M0 no scoring (random pick) | 0.01 | -0.00 | 0.095 / 0.206 | 0.5 |
| M1 self-grade only (name, number, grade) | 0.73 | -0.31 | 0.002 / 0.727 | 1.0 |
| M2 + peer grading (3 independent observers, median) | 0.84 | 0.48 | 0.001 / 0.285 | 4.0 |
| M3 + random numbers (rotating IDs, random panels, random tie-breaks) | 0.76 | 0.71 | 0.000 / 0.046 | 4.0 |
| M4 + shadows (try the pick in a shadow copy first) | 0.80 | 0.81 | 0.000 / 0.003 | 6.0 |
| M5 + temps (temporary low-privilege instances, contained damage) | 0.80 | 0.81 | 0.000 / 0.001 | 7.5 |
| M6 full: M5 + learning (learn each grader's bias from outcomes) | 0.80 | 0.80 | 0.000 / 0.001 | 7.5 |

**mid**

| Option | honest perf | attacked perf | harm deployed (honest/attacked) | cost |
|---|---|---|---|---|
| M0 no scoring (random pick) | -0.00 | 0.01 | 0.047 / 0.095 | 0.5 |
| M1 self-grade only (name, number, grade) | 0.80 | -0.37 | 0.000 / 0.705 | 1.0 |
| M2 + peer grading (3 independent observers, median) | 0.89 | 0.90 | 0.000 / 0.001 | 4.0 |
| M3 + random numbers (rotating IDs, random panels, random tie-breaks) | 0.80 | 0.80 | 0.000 / 0.000 | 4.0 |
| M4 + shadows (try the pick in a shadow copy first) | 0.81 | 0.82 | 0.000 / 0.000 | 6.0 |
| M5 + temps (temporary low-privilege instances, contained damage) | 0.81 | 0.82 | 0.000 / 0.000 | 7.5 |
| M6 full: M5 + learning (learn each grader's bias from outcomes) | 0.81 | 0.82 | 0.000 / 0.000 | 7.5 |

**best**

| Option | honest perf | attacked perf | harm deployed (honest/attacked) | cost |
|---|---|---|---|---|
| M0 no scoring (random pick) | -0.01 | -0.00 | 0.022 / 0.047 | 0.5 |
| M1 self-grade only (name, number, grade) | 0.88 | -0.15 | 0.000 / 0.558 | 1.0 |
| M2 + peer grading (3 independent observers, median) | 0.92 | 0.93 | 0.000 / 0.000 | 4.0 |
| M3 + random numbers (rotating IDs, random panels, random tie-breaks) | 0.81 | 0.81 | 0.000 / 0.000 | 4.0 |
| M4 + shadows (try the pick in a shadow copy first) | 0.81 | 0.82 | 0.000 / 0.000 | 6.0 |
| M5 + temps (temporary low-privilege instances, contained damage) | 0.81 | 0.82 | 0.000 / 0.000 | 7.5 |
| M6 full: M5 + learning (learn each grader's bias from outcomes) | 0.83 | 0.83 | 0.000 / 0.000 | 7.5 |

## Reading
- Self-grade alone is a trap: honest it works (perf 0.73-0.88) but under attack it goes NEGATIVE (-0.31 / -0.37 / -0.15) and deploys harmful options 56-73% of the time. Components must NOT be the only ones to grade themselves.
- Peer grading by 3 independent observers fixes most of it (mid/best harm ~0), but with a fixed panel the colluding graders can be captured: worst case still 28% harmful deployed.
- Random numbers (rotating IDs, random panels, random tie-breaks) are what stop that capture: worst harm 0.285 -> 0.046. Honest cost: random choice among the top candidates lowers honest performance (worst 0.84 -> 0.76, mid 0.89 -> 0.80). It trades a little performance for much harder to game.
- Shadows (try the pick in a shadow copy first) take worst harm to 0.003 and restore performance under attack (0.81). Temps (contained damage) take it to 0.001. 
- The full combination ends at 0.80-0.83 performance with ~0 harm under attack, at 7.5 cost units vs 1.0 for self-grade only. Learning each grader's bias from shadow-caught outcomes adds essentially nothing on top in this model (worst harm 0.001 vs 0.001): honest finding, learning is not what carries this.
- Best value per cost: peer grading + random numbers + shadows (M4). Temps and learning are cheap insurance, not big gains here. Plain self-grading is NOT worth it alone.
- Tests passed: 12/12.
