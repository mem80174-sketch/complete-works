# MERGE-NOTES: parallel-env-angles → main fixed-seed models and report

PRIVATE. For the main job (`fresh-sim-2026-11-16/`). Back up each target file before editing (copy to `_backups/` with a timestamp, as before). Nothing here is filed or sent. Source of every number: `parallel-env-angles/ENV-VACUUM-SOUND-ANGLES-REPORT.md` and `results/`.

## Merge order

### M0. Decisions log (append only)
- Back up `../IDEA-PRISM-OPTICAL-STACK.md`.
- Append this entry at the end:

```
## 2026-11-17 — the new idea (verbatim)
""
Recorded as the idea: nature / biomimetic shapes (egg/ovoid, nautilus and other shells, conch/turbinate, scallop ribs, honeycomb, leaf-vein and tree branching, Voronoi/bone, phyllotaxis, diatom/radiolarian, fish-scale) and golden-ratio proportions and angles, screened at every component level with a fit/integration check. Screened in `fresh-sim-2026-11-16/parallel-env-angles/ENV-VACUUM-SOUND-ANGLES-REPORT.md` §5. Specific values added by project-tooling are implementation options. Inventorship is a legal question for counsel. Nothing filed, published or sent.
```

- Do **not** re-log the 10:40–11:50 PM ideas; they are already logged.

### M1. Report sections §20 / §21 / §23 / §24 (replace the "first pass" markers)
- **§20 (sound):**
  - Keep the draft table.
  - Add the seed-check line: piezo gain +0.135/+0.144 points at seed 1116101 vs +0.136/+0.152 at 20261116.
  - Add the Martin-jet second check (0.7–2.0 W/cm²).
  - Add the new rows "vibration vs beam alignment" and "latch-error-steered micro-aligner".
  - Add the fallbacks, sourcing and claim 2.
  - Source: report §1.
- **§21 (vacuum + radiator):**
  - Replace the space rows with the merged-model rows: S0 95.9, S3 103.4, S5 104.9, S6 82.1 TB/s per m².
  - Add the flux table extended to 95/105 °C and ε 0.92.
  - Add the package/rack/NVL72 area table and the **latch-driven radiator stack table**: 1 MW rack 1,605 → 1,064 (45 °C) → 861 (60 °C) → 664 m² (80 °C), with the decomposition. Note that the latch methods alone give −17 %.
  - Add TB/s per m² of 17× (same panel) / ~25× (the stack) vs NVL72, the invention verdict, fallbacks and sourcing.
  - Source: report §2.
- **§23 (environment):**
  - Replace the Gen-2 ceiling column with the merged values: baseline 14,942 (142.2/kW); sea/lake/fjord 19,415 (+30 %); desert 7,471 (−50 %); tropical/space 10,469 (−30 %); temperate/dry rock 11,944 (−20 %); altitude 13,419 (−10 %); chiller 17,891 at 111.5/kW. Gen-1 today 110.6 → 138.2 with cold water.
  - Add the columns "Rack × VR NVL72 (IT)" (16.5–16.8× everywhere) and "Cooling × baseline".
  - Add the Natick second check (1.065 vs 1.07) and the Uptime 2024 PUE context (1.56).
  - Add the best-combination table with fallbacks, and the hull rule (cylinder for racks; sphere/egg for small pods).
  - Source: report §3 and `results/env_rack.json`.
- **§24 (angles):**
  - Add the 3-D prism check table and the tolerance Monte Carlo, with the **new LN warning** (underfill ≤1.50 or face ≥50°).
  - Add the **merged-model loss map**: Gen-1 today −8.3 % at ≥1 dB extra loss; Gen-2 ceiling −1.3 %/dB. **Restate the prism-turn gain as +8.3 % (Gen-1 today) / +1.4 % (ceiling).**
  - Change the pin map to merged values: +5 % cooling → +3.9 % ceiling, +3.4 % near.
  - Add the fan-out row (tilt ≤10–15°; Rayleigh range 87 µm) and fish-scale louvres.
  - Source: report §4.
- **New §24b (nature shapes):** copy report §5 (tables 5.1, 5.2, 5.3).

### M2. Main fixed-seed models (`work-merged/prism-concept`): optional knob additions
*Apply only if the main job reruns the climb. Otherwise report them as screened options.*
- **M2a. Ribbed walls (A, upper bound).**
  - In `ceiling-v4/sims/ceiling_v4.py`, add SHAPE entries:
    - `"rect4_ribbed": dict(edge_um=55000, side_mm=71.5, mm2=121.0)` (Gen-1 today menu: 110.6 → 119.8)
    - `"hollow_rect4_c30_ribbed": dict(edge_um=65700, side_mm=139.4, mm2=172.9)` (near 7,334, ceiling 15,335)
  - Tag them "needs lab test; linear side-cooling assumption".
  - Recommended: **do not** make them the headline. Add them as a parallel "ribbed option" row, because the gain rests on an assumption.
- **M2b. Prism-turn rule:** no code change needed. The merged model already assumes no bare-glass loss. Add a comment that bare glass 45° (1.14 dB over two turns) would cost Gen-1 today 8.3 %.
- **M2c. Pins:** the model uses cooling strength only. If the longer-pin result is adopted (2.5–3:1 ellipse), raise the cooling multiplier only after CFD. **No model change now.**
- **M2d.** No change to rack or tier models from places/climates. The place sets the inlet; the tier tables stay at the 30 °C baseline.

### M3. OPTIONS-COVERAGE-CHECKLIST.md
- §13–§17: append "superseded/extended by parallel-env-angles (seeds in SEEDS.md)" and the headline numbers above.
- Add **§19 Nature shapes / golden ratio (project, 12:10 AM)**, status T-now (sim), with the rows from report §5.2.

### M4. LAB-PROOF-LIST.md: new items
73. Ribbed / spiral tower wall cooling gain (linear side-cooling assumption).
74. Prism face angle tolerance and real underfill index (LN fails above n ≈ 1.5 at 47°).
75. Gen-1 today light-budget step (merged model: −8.3 % at 1 dB).
76. Ceramic radiator end-of-life emissivity (+15 % vs +40 % margin).
77. Latch-error-steered micro-aligner bandwidth and drift.
78. Elongated (2.6–3:1) pin merit in 3-D with real coolant Pr.
79. Leaf-vein loop network flow under a clog (real manifold).

### M5. Fallbacks (report §25)
- Add the rows from report §1–§5 "Fallbacks".
- F1 (prism turn): add the LN constraint and the 3-D numbers.
- F19 (radiator): add the mechanical louvres option.

### M6. Sourcing section
- Add the per-item US-only / allies / global notes from report §1–§5.
- Note that there is no reliable US-only LN supply (a reason to prefer Si faces).

## Do not merge
- Golden-ratio values as headline choices: they lose or tie everywhere except as one value in a range.
- Egg/sphere hulls for rack builds: the cylinder wins per rack.
- Nautilus spiral septum numbers as gains: upper bound only.
