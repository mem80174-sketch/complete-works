# SIM-COVERAGE Test 52 / 52b / 52c 
PRIVATE.

| test | words (time PT) | sims | status |
|---|---|---|---|
| 52 sizing sets | Dec 6 3:13 + 3:15 PM | Frame A (Test 49 scorer + 3/4-loop + FWM) on 8 sets; improvement loop 49 evaluations; Frame B test loop on 9 sets x 8 cases (design, 3 fab tolerances unlocked, locked, 3 thermal gradients); walls hybrid 4 sets x 3 wall pairs x 3 cases | simmed |
| 52 cost/footprint | | proxy table (designs, spread, length) | simmed (mask cost needs_measurement) |
| 52 prior art | | short generic search, 3 queries | done (short check only) |
| 52b gravity | | g*h/c^2 vs linewidth; closed-loop net; orientation | computed |
| 52c magnets | | (a) spinning pin (b) fixed magnet + garnet per feed (c) shared magnet at tip; back-leak, hold, size/weight | computed from cited figures |

Files: sizing_.py, extras_52bc.py, write_results.py, sizing_results.json, extras_52bc.json, run.log, RESULTS-T52-SIZING.md/.pdf.
