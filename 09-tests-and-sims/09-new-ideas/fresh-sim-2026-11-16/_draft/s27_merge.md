## 27. Parallel jobs merged: status

**In plain words:** both side jobs are finished and their results are folded in. A few of their suggestions were kept as options only, on purpose.

### 27.1 parallel-env-angles (sound, vacuum, radiator, places, angles, nature shapes)
Source: `parallel-env-angles/MERGE-NOTES.md`. Snapshot:.

| Step | What | Status |
|---|---|---|
| M0 | the 12:10 AM nature-shapes idea appended to the decisions log | **Done** (backup `pre-parallel-M0-*`) |
| M1 | §20 / §21 / §23 / §24 replaced by the merged sections; new §24b | **Done** (my first passes kept in `_draft/s20–s24_*.md` for the record) |
| M2a | Ribbed walls | **Side row only** (§24c, §28; never headline) |
| M2b–d | No model change (prism rule, pins until CFD, places don't change tiers) | **Followed** |
| M3 | Checklist §13–§17 marked superseded; new §21 nature shapes | **Done** (backup `pre-parallel-M3-*`) |
| M4 | LAB-PROOF items 73–79 | **Done** (backup `pre-parallel-M4-*`) |
| M5 | Fallbacks: F1 LN limit + 3-D numbers; F19 louvres; sound / nature fallbacks | **Done** (§25.x) |
| M6 | Sourcing notes; no reliable US-only LN | **Done** (§25.x, §18.4) |
| Do-not-merge | Golden ratio as headline, egg / sphere rack hulls, nautilus septum gains | **Respected** |
| Claims item | LN at 47° fails above underfill n ≈ 1.5 → Si / mirror faces primary | **Flagged** (§24, audit G1) |

### 27.2 parallel-shapes-gen3 (tower shapes, arrangement, Gen-3 / 4, cut-downs)
Source: `parallel-shapes-gen3/MERGE-NOTES.md` (folder read-only; nothing written there).

| Step | What | Status |
|---|---|---|
| M1 | Shape knob in work-merged ceiling-v4 (+ per-cell shape in gpu_v5 / recheck_v5 / base_v6) | **Done** (CORRECTIONS 6, 9). Rerun2 finished 00:40:53 AM. The headline uses the best of RNG-fixed and merged per row (CORRECTIONS 13) |
| M2 | Sunburst required when more than 16 towers sit around the GPU | **Applied as a constraint** in the Gen-3 projections (§22.5); no change at today's 12 around |
| M3 | Hex endpoint lattice | **Not merged** (optional; 0 % at the current 20 µm best). Embodiment |
| M4 | Oval pins, H-tree manifolds, hot-spot spreading | **Options / embodiments only**; R values not lowered |
| M5 | Gen-3 / Gen-4 projection table | **Done** (§22.5, labelled projection) |
| M6 | Cut-downs | **Done** (§22, §18.2) |
| M7 | Glass TIR design check | **Done** (TIR flag §22; design rule §24c) |
| Text fix | PEAK-CEILING-STUDY row 12 (rectangles win from side-wall cooling, not edge lanes) | **Proposal only. NOT applied** (needs the OK on the wording) |

### 27.3 Things the merge turned up
- The merged shape knob **lowers** some Value / cheapest cells, so the headline uses a per-row best (CORRECTIONS 13). The proper fix, a base-aware shape re-check, is pending.
- The near-miss scan of the Gen-2 ceiling found one tradeoff the 2 % rule drops: **25 Gb/s rate gives +1.0 % TB/s but −1.9 % TB/s per kW**. It stays a fallback (F3).
- Seeds:
  - main job: per-call `[23, crc32(key)]`
  - parallel-env-angles: `SEEDS.md` (20261116 and 1116101; two-seed agreement)
  - parallel-shapes-gen3: seeds 3101 / 3102 / 3201 / 3202 (±0.6 %)
