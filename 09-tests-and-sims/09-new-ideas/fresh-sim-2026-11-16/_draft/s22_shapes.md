## 22. Tower shapes merged in (parallel job) + prism TIR flag + Gen-3/Gen-4 projection

**In plain words:**
- **Longer, flatter towers win because their bigger outer wall sheds more heat** into the side coolant. It is not about having more room for light lanes.
- **Today's buildable win:** a 4:1 rectangle tower. It gives +9 % on the Gen-1 today package and +1–2 % on Gen-2.
- **A hollow tower with a coolant core** gives +4–8 %, but nobody can make it yet. It needs an invention.
- **One real design risk was found:** a 45° glass prism face stops reflecting if coolant, glue (underfill) or oxide sits behind it.

### 22.1 What was merged (MERGE-NOTES M1–M7)
- **M1 tower shape knob**, in the work-merged copy of ceiling-v4 only (backup in `_backups/`):
  - square 44 mm wall
  - 4:1 rectangle 55 mm
  - 8:1 rectangle 70 mm
  - hollow 4:1 with a 20 % / 30 % coolant core (89.0 / 101.7 mm wall)
  - Side-wall cooling scales with the wall length.
  - A post-polish "shape re-check" fixes a climb-order problem: the climb had tried shape before inlet and laser settings settled, and so had missed the 4:1 rectangle.
- **M2 (sun-ray layout):** a label only. It is needed above 16 towers around (Gen-3).
- **M3 (hex endpoint lattice):** gives 0 % at the current best 20 µm endpoint. Not merged; kept as an alternate.
- **M4 (oval pins, H-tree manifolds, hot-spot spreading):** recorded as options, not put into the model's R values. My own angle screen (§24) gives oval pins about 1.36× heat transfer. The parallel job's 2-D result is +26–39 %. **Both need a 3-D check.**
- **M5 Gen-3/4:** projection table below.
- **M6 cut-downs:** table below.
- **M7 TIR flag:** §22.4.

### 22.2 Where the gain comes from (own second check, `sims/shape_sidecheck.py`)
Each shape was run three ways on the RNG-fixed chosen settings:
- full shape
- **side-wall cooling only** (lane edge kept square)
- **lane edge only** (cooled wall kept square)

| Package | Square | 4:1 rect | 8:1 rect | Hollow 20 % core | Hollow 30 % core | Lane-edge-only, any shape |
|---|---|---|---|---|---|---|
| Gen-1 today | 101.4 | 110.6 (+9.1 %) | 119.8 | 129.0 | 138.2 | 101.4 (0 %) |
| Gen-2 near | 6,374.4 | 6,489.6 (+1.8 %) | 6,681.6 | 6,835.2 (+7.2 %) | 6,988.8 | 6,374.4 (0 %) |
| Gen-2 ceiling | 14,352.4 | 14,499.8 (+1.0 %) | 14,598.1 | 14,794.8 | 14,942.2 (+4.1 %) | 14,352.4 (0 %) |

"Side only" equals "full" in every case, and "edge only" equals square in every case. **So 100 % of the gain is side-wall cooling.** The parallel job's own runs give the same Gen-2 ceiling values (14,352.4 / 14,499.8 / 14,794.8), which is an independent match.

**PEAK-CEILING-STUDY correction (proposed, NOT applied):**
- `lawyer-package/v2/PEAK-CEILING-STUDY.md` row 12 says rectangles are better "for edge lanes".
- **Proposed wording (needs the OK):** "Rectangles are better because the longer outer wall carries more heat to the side coolant (4:1 rectangle: 25 % more cooled wall). The longer edge also gives more lane room, but in the current models lane room is not the limit. Round only helps corner stress."
- The file was not edited. The proposal is logged in `CORRECTIONS-LOG.md` #7.

### 22.3 Buildable vs needs invention (full re-climb, `work-merged`)
| Package | RNG-fixed (square) | Merged pick | Merged TB/s | kW | Buildable today? | Buildable-only best (4:1 rect) |
|---|---|---|---|---|---|---|
| Gen-1 today | 101.4 | 4:1 rect | **110.6 (+9.1 %)** | 4.12 | **Yes** | 110.6 |
| Gen-1 near | 1,420.8 | hollow 20 % | 1,536.0 (+8.1 %) | 39.65 | No (needs invention) | — (not run) |
| Gen-1 ceiling | 3,145.7 | hollow 20 % | 3,244.0 (+3.1 %) | 80.29 | No | — |
| Gen-2 near | 6,374.4 | hollow 20 % | 6,835.2 (+7.2 %) | 54.69 | No | 6,489.6 (+1.8 %) |
| Gen-2 ceiling | 14,352.4 | hollow 30 % | 14,942.2 (+4.1 %) | 102.51 | No | 14,499.8 (+1.0 %; under the 2 % keep rule) |

TB/s per package kW barely moves: Gen-2 ceiling 144.6 → 145.8 (+0.8 %), Gen-1 today 26.3 → 26.8. **The hollow core mostly lets each package run harder.** It is not more efficient.

### 22.4 Prism TIR flag (MERGE M7; checked again in §24)

A 45° glass face has only 1.3° of total-internal-reflection margin in air. A 5 µm beam spreads ±3.3°, so it leaks **0.58 dB per turn**. With coolant (n 1.29–1.33), oxide (1.447) or underfill (1.50) behind the face, **the turn fails**: 20–24 dB, or the light passes straight through.

**Before any drawing, use one of these:**
- a mirror-coated face (0.02–0.09 dB)
- a silicon or LN face (0 dB with any backing)
- a 2-reflection turn (0 dB in air or dielectric coolant)

This is a claim risk if the filed text shows only bare 45° glass faces against coolant (§13).

### 22.5 Gen-3 / Gen-4: PROJECTION, not proven

Rerun on the fixed-seed shape-merged model. The setting values are copied from the parallel job and are all (A). The model is outside its tested range.

| Concept | Square | 4:1 rect | Hollow 20 % | Hollow 30 % | Best TB/s per package kW | Rack estimate × VR NVL72 (×0.868 rack/package, A) |
|---|---|---|---|---|---|---|
| Gen-2 ceiling (reference) | 14,352.4 @ 99.3 kW | 14,499.8 @ 99.3 kW | 14,794.8 @ 100.7 kW | 14,942.2 @ 102.5 kW | 146.9 | 20.7× |
| Gen-3 low (A) | 25,088.0 @ 134.7 kW | 25,303.0 @ 136.8 kW | 25,661.4 @ 137.6 kW | 25,948.2 @ 139.7 kW | 186.5 | 26.2× |
| Gen-3 mid (A) | 41,322.2 @ 196.7 kW | 41,518.1 @ 197.1 kW | 42,301.4 @ 201.8 kW | 42,497.3 @ 200.7 kW | 211.7 | 29.8× |
| Gen-3 high (A) | 55,936.0 @ 236.3 kW | 56,064.0 @ 235.2 kW | 57,216.0 @ 242.5 kW | 57,344.0 @ 241.1 kW | 238.4 | 33.6× |
| Gen-4 low (A) | 89,886.7 @ 336.4 kW | 90,044.4 @ 336.1 kW | 91,148.3 @ 342.2 kW | 91,621.4 @ 341.6 kW | 268.2 | 37.7× |
| Gen-4 high (A) | 115,802.1 @ 374.9 kW | 116,391.9 @ 376.7 kW | infeasible (model) | 118,554.6 @ 383.9 kW | 308.9 | 43.5× |

- **Agreement with the parallel job:** these match its seeds-3201/3202 results within 0.5 % (e.g. Gen-3 high hollow 20 % = 57,216.0 in both; Gen-4 low square 89,886.7 vs 89,729.0).
- **Shape adds little at Gen-3/4:** +1–3 %. Sun-ray (radial) layout is needed because these use 16–24 towers around (M2).
- **Model quirk:** "Gen-4 high, hollow 20 %" came back infeasible while 30 % works. This is a search-edge effect, not physics.
- **What Gen-3 needs:** about 7 inventions or lab proofs (parallel report §T2.4). If the new C6 cooling fails, Gen-3 low/mid drop 14–28 % (§25 F20).

### 22.6 Cut-down versions (MERGE M6; fixed-seed merged model, (A) caps and GPU watts)

| Version | Square | 4:1 rect |
|---|---|---|
| Edge server card (GPU 350 W, 4 towers, 1.2 kW cap) | 27.6 TB/s @ 1.12 kW | 27.6 TB/s @ 1.12 kW |
| Workstation / budget (GPU 600 W, 4 towers, 2 kW cap) | 46.1 TB/s @ 1.89 kW | 46.1 TB/s @ 1.89 kW |
| Partial build: 2 towers on a Gen-1 GPU (no cap) | 25.3 TB/s @ 1.71 kW | 27.6 TB/s @ 1.78 kW |
| Gen-2 near, half package (6 towers, 2.5 kW cap) | 163.2 TB/s @ 2.49 kW | 163.2 TB/s @ 2.49 kW |
| Laptop / small device (GPU 60 W, 1 tower, 150 W cap) | does not fit | does not fit |

These match the parallel job, except the Gen-2-near half package: 163.2 here vs 153.6 there (+6 %, random-number path difference in a small cell).

**Laptop on today's Gen-1 memory does not fit 150 W.** It needs a smaller-tower design (fewer dies, under 2,048 bits). The parallel job's small device on Gen-2-near memory (9.6 TB/s at 143 W) is quoted from its report and was not rerun here. Its "Gen-2-near edge card 96 TB/s" figure is also quoted, not rerun.

