# MERGE NOTES: which shape winners go into the main fixed-seed models, and how (PRIVATE)

Written Mon 16 Nov 2026,. This job edited **nothing** outside `parallel-shapes-gen3/`. The main job's owner applies these to **its own work copies**, **after** its randomness fix is in, then reruns with fixed seeds. Back up before every edit (standing rule).

**Where to patch.** One place is enough. `gpu-v5/sims/gpu_v5.py` and `base-v6/sims/base_v6.py` both `exec` `ceiling-v4/sims/ceiling_v4.py`, so a patch there carries through to every package, tier and rack number.

---

## M1: tower footprint shape (MERGE; the biggest gain)

*In plain words: add a "tower shape" knob that changes side-wall cooling and lane edge, the way this job tested it.*

1. In `ceiling_v4.py` `_ev()`, replace the literal in
   `pitch=44000*K["rows"]/math.ceil(Lk["lanes"]/K["lam"])`
   with `pitch=SHAPE[K.get("shape","square")]["edge_um"]*K["rows"]/...`
2. In `cool(name)`, multiply `g_side` by `SHAPE[shape]["side_mm"]/44.0`. `cool()` takes only the level name today, so pass the shape in, or set a module-level factor before each `family()` call (this job used a module-level factor, `common.py`).
3. Add the table (121 mm² of silicon per die, perimeters in mm):

| shape key | edge_um (lane edge) | side_mm (cooled wall) | footprint mm² | horizon allowed | why |
|---|---|---|---|---|---|
| `square` | 44,000 | 44.0 | 121.0 | all | current |
| `rect4` | 55,000 | 55.0 | 121.0 | today, near, ceiling | buildable; −3.2 % dies/wafer |
| `rect8` | 70,000 | 70.0 | 121.0 | near, ceiling | −6.5 % dies/wafer, warp risk (A) |
| `hollow_rect4_c20` | 61,500 | 89.0 | 151.2 | near, ceiling (needs invention #6) | coolant core 20 % |
| `hollow_rect4_c30` | 65,700 | 101.7 | 172.9 | ceiling (needs invention #6) | coolant core 30 % |

4. Add `shape` to `KNOBS[...]` for the climb, and keep the main job's 1 % keep-rule. Expected result (this job, seeds 3101/3102):
   - Gen-1 today `rect4`: +9.1 % (one 512-bit step; thermal check +7.9 %);
   - Gen-2 near `hollow_rect4_c20`: +6.6 %;
   - Gen-2 ceiling `hollow_rect4_c20`: +2.7 %.
5. **Report both** "buildable" (rect4) and "needs invention" (hollow) results, labelled.
6. Package site counting (`gpu_v5` / `base_v6`, if they count sites by area): use **footprint mm²** from the table, not 121. T3/T4 have 76–122 sites, so this should not bind at 12–24 towers. Check it anyway.
7. **Second-method check to rerun after the merge:** `parallel-shapes-gen3/sims/t6_side_cooling_check.py`. The allowed-heat ratio should match the bits ratio within one 512-bit step.

**Text fix needed elsewhere (do NOT edit without the OK on the wording):** `lawyer-package/v2/PEAK-CEILING-STUDY.md` row 12 says rectangles win "for edge lanes". In the current models the edge-lane length has **0 % effect** (pitch 99–337 µm vs 69.4 µm minimum). The gain is **side-wall cooling**. The +25 % edge figure is still true geometry; it just isn't what drives the result.

## M2: tower arrangement (MERGE as a constraint, not a speed knob)

*In plain words: let the model use more than ~16 towers around the GPU only if they are placed sunburst-style.*

- When `around > 16` (Gen-3 sets use 16–24), require arrangement = `sunburst` (radial long towers).
- First-ring capacity, from `results/t2_geometry.json` G1:
  - T3: 24 (4:1) / 32 (8:1);
  - T4: 32 (3:1) / 36 (4:1) / 48 (8:1).
- Square or hex grids give a first ring of only about 18–23 (analytic bound).
- No TB/s change at today's `around=12`.

## M3: base endpoint lattice (OPTIONAL MERGE)

*In plain words: an optional hex layout for the endpoint bumps.*

- In `base_v6.py` `endpoint_cap_TBs()`, add a lattice factor: square 1.0, hex 2/√3 = 1.1547 lanes per area at the same pitch.
- **Keep `EP_FLUX_MAX=1.0`.** Hex hits it at 25–35 % I/O area (1.03 W/mm²), which is why the main job's P7 hex rows dropped to 7,643 TB/s. Let the optimiser pick hex + area fraction together.
- Expected: +3.6 % at 30 µm / 50 %; 0 % at the current best (20 µm / 50 %), which is still useful for saving area.

## M4: cooling layout (DO NOT MERGE into the tower model; record as options)

*In plain words: these gains are real but sit outside what the tower model can represent.*

- Oval pins, H-tree / centre-fed manifolds, radial diamond veins and spread hot spots act on things the tower model holds fixed (its R values). Add them as **notes / embodiments**, and as **inputs** to the next cooling-level calibration:
  - Oval pins: about +26–39 % heat at equal pumping in 2-D.
  - That could justify a **lower Rcav (A)** only after a 3-D check.
- **Do not** lower C4/C5 R values on the strength of this job alone.
- Hot-spot spreading (−4.2 to −4.5 °C) can be fed to `spreader_sim.py` (main job) as a floor-plan option.

## M5: Gen-3 / Gen-4 (ADD as a separate, labelled PROJECTION table; never mix with sims)

*In plain words: show the forward concept in its own clearly labelled table.*

- Copy `t5_gen3_gen4.py` sets (Gen-3 low/mid/high, Gen-4 low/high; cooling C6a/C6b/C7) into the main report as a **"projection, not proven"** table.
- Use the fixed-seed stream once it is fixed. This job's seeds were 3201/3202, and they agreed within ±0.6 %.
- Gen-3 sets with `around>16` must use M2 (sunburst).

## M6: cut-down versions (ADD to the tier tables)

*In plain words: extra small and edge versions to sell.*

- `gpu_v5` already has T1 Edge (130 W, 2 towers, 0.6 kW) and T2 Workstation. Add from this job, labelled (A):
  - edge card 350 W / 1.2 kW (Gen-1: 27.6 TB/s; Gen-2-near memory: 96 TB/s);
  - 2-tower partial build (25.3–27.6 TB/s);
  - small device on Gen-2-near memory (9.6 TB/s at 143 W).
- **Flag:** a laptop version on today's Gen-1 memory does not fit 150 W, so it needs a smaller-tower design (fewer dies, < 2,048 bits). The model's family floor is 1,536–2,048 bits.

## M7: design check before drawings (ACTION, not a model merge)

*In plain words: one thing to confirm before any drawing work.*

- Confirm the material and surround of every 45° prism or tap face. **Glass faces with coolant, underfill or oxide behind them give no total internal reflection**, so they need a mirror coating or a silicon/LN face (`results/t2_geometry.json` G6).
- Consider a two-reflection, tilt-proof turn at the base-to-shaft turn: it saves 0.4–1.6 dB at 0.5–1° tilt.

## Not to merge (no gain, claims only)

Honeycomb vs square tower grid, hex dies, hot-spot lattice shape, delay-path shape, enclosure, board and rack outlines, and the chimney rack. Put them in the claims and spec as alternates only (wording in `SHAPES-AND-GEN3-REPORT.md` §Claims).
