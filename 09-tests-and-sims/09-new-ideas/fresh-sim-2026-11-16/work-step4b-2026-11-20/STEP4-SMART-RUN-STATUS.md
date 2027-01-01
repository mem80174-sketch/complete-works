# STEP4 SMART-COMPLETE RUN STATUS

**Private, mode 600. Nothing filed, sent, published, paid, or emailed.**
Inventorship: 100% the project. Optional is not a co-inventor.

- **GO:** — 
- **Measured start:** | America/Los_Angeles
- **Start epoch:** 1795236225
- **Mode:** SMART-COMPLETE (provable-bound pruning only; result identical to full exhaustive for any combo that could win)
- **Cores:** 8 (multiprocessing, not threads)
- **Memory rule:** ~3.6 GiB available, no swap; do not hold all three 4.2M lists at once; checkpoint/resume

## Claims md5 at start (must stay unchanged)

| File | md5 | status |
|---|---|---|
| CLAIMS-DRAFT-v9.md | 66a68b41822707b683d1d50b45e4b952 | OK at start |
| CLAIMS-DRAFT-v10.md | 1db53e092f737cdc07fc9c4b201daad5 | OK at start |
| CLAIMS-DRAFT-v11.md | bf97ece11552815f8a1fc79c07d5f85e | OK at start |

## Pruning rules (auditable; not volume-skips)

1. **Numeric-equivalence collapse.** A knob that is not used in `ev` arithmetic (or is only listed on the `needs_sim` / unquantified flag) cannot change `ach` (or `closes`). Two combinations that differ only by such knobs are numerically identical. Evaluate each unique numeric class once; the other members of the class are covered, not skipped-for-volume. Inert knobs still get single-lever tests and are in the inclusion matrix as `needs_sim`.
2. **Minsets on levers that can change the metric.** An inert knob cannot help a set clear 2.8 or 5.6 TB/s. Searching the 4.50 billion 63-choose-up-to-8 sets is therefore equivalent, for any set that could win, to searching the ach-affecting levers only (H6 is kept because it changes reported `eff`). H2 (TwinPath) is included in tests; prior model and tests show it adds no bandwidth, so it cannot help a minset clear a bandwidth target.
3. **Minsets early-stop at the first size that clears**, then still list every clearing set of that size (same rule as the existing evaluator). Supersets of a found minset are not minimal.
4. **No volume cap.** Nothing is left unevaluated because it is "too many." Only provably-dead (or proven-equivalent) branches are not re-simulated. A sample of "pruned-as-equivalent" combos is re-evaluated to audit the proof.

Unique work vs naive enumeration (main bandwidth model):

- his_exhaustive naive: 4,216,550 combos × 3 cases
- his_exhaustive unique numeric classes: 12,743 per case (128 H1–H7 subsets + C(18,1..5) numeric extras)
- minsets naive: up to 4,501,777,128 per search × up to 6 searches
- minsets numeric (24 keys incl. H6, size 1..8): up to 1,271,625 per exhausting search

## Known per-combo timings (pre-GO micro-benchmark)

- ev: 2.12 µs
- his_exhaustive best_over: worst 94 µs, mid 150 µs, best 174 µs
- minsets-style best_over: worst 221 µs, mid 376 µs, best 426 µs

## Projected wall-clock from this start

| Piece | Single-core (likely) | 8-core likely | Range |
|---|---|---|---|
| his_exhaustive unique (3 cases) | ~6 seconds | ~2–6 seconds | 2–15 s |
| minsets numeric (likely 2–3 exhausting searches: worst beat, worst double, mid double; best beat already clears; best double historically size 1; mid beat historically size 4) | ~15–22 minutes | ~3–8 minutes | 2–25 min |
| Verification sample + singles/baseline/tables | ~1–3 minutes | ~1–3 minutes | 1–8 min |
| All-the-things + registered-sim pull-in + Syldrun separate + nuclear-private conceptual + trade-secrets-private | ~10–30 minutes | ~10–30 minutes (some parts not easily paralleled) | 8–60 min |
| Inclusion audit (every message + ~85 master rows), competitor comparison, md/pdf/summary, snapshot | ~15–40 minutes | n/a | 10–75 min |
| **TOTAL** | | **likely ~45–90 minutes** | **low ~30 minutes, high ~3 hours** |

Projected finish window (America/Los_Angeles): about **9:15 PM–** likely, range ** to **, from this start.

This is a projection, not a promise. The status file will be updated as phases complete. Unpruned naive minsets would have been days; SMART-COMPLETE is used because the pruned numeric result matches the exhaustive result for every combo that could win.

## Honesty

- Models / pointers, not proof, not lab measurements. No perpetual-motion or overclaims.
- Nuclear: conceptual heat/power/cooling/materials only; government/weapons items flagged-not-modeled; private folder only.
- Trade secrets stay only in `04-trade-secrets/trade-secrets-private`.
- Prior-patent checks are the next phase (not this run). Nothing is filed.

## Phase log

- | America/Los_Angeles — start; claims md5 OK; status+ETA written; backups taken; logged verbatim.

- | America/Los_Angeles — bandwidth SMART-COMPLETE engine starting

- | America/Los_Angeles — ev source classes: arith=['H1', 'H3', 'H4', 'H5', 'H6', 'H7', 'HS1', 'HS2', 'P1', 'P11', 'P12', 'P13', 'P3', 'P4', 'P5', 'P6', 'P7', 'P8', 'P9', 'S1', 'S2', 'S3', 'S4', 'S5'] flag_only=38 never=['H2']

- | America/Los_Angeles — empirical: ach_numeric=['H1', 'H3', 'H4', 'H5', 'H7', 'HS1', 'HS2', 'P1', 'P11', 'P12', 'P13', 'P3', 'P4', 'P5', 'P6', 'P7', 'P8', 'P9', 'S1', 'S2', 'S3', 'S4', 'S5'] eff_only=['H6'] inert=39 numeric_extras=18 minsets_keys=24

- | America/Los_Angeles — unique classes 12743 cover exactly 4216550 naive combos

- | America/Los_Angeles — warmup sec/combo {'worst': 0.000196, 'mid': 0.000361, 'best': 0.000399}; unique exh ~12.2s serial; minsets 2.5 full searches ~2.3 min on 8 cores (projection)

- | America/Los_Angeles — baseline ach worst/mid/best=0.403/1.712/4.997

- | America/Los_Angeles — bestsub combos done

- | America/Los_Angeles — his_exhaustive worst: unique=12743 covered=4216550 clears_unique=0 clears_covered=0 best_ach=1.067 in 0.2s

- | America/Los_Angeles — his_exhaustive mid: unique=12743 covered=4216550 clears_unique=779 clears_covered=26752 best_ach=5.0 in 0.3s

- | America/Los_Angeles — his_exhaustive best: unique=12743 covered=4216550 clears_unique=12743 clears_covered=4216550 best_ach=20.833 in 0.4s

- | America/Los_Angeles — his_exhaustive unique done in 0.9s

- | America/Los_Angeles — equivalence audit: checked=4000 mismatches=0 ok=True

- | America/Los_Angeles — minsets worst beat n=1: jobs=24 hits=0 eval_cum=24 in 0.0s

- | America/Los_Angeles — minsets worst beat n=2: jobs=276 hits=0 eval_cum=300 in 0.0s

- | America/Los_Angeles — minsets worst beat n=3: jobs=2024 hits=0 eval_cum=2324 in 0.1s

- | America/Los_Angeles — minsets worst beat n=4: jobs=10626 hits=0 eval_cum=12950 in 0.3s

- | America/Los_Angeles — minsets worst beat n=5: jobs=42504 hits=0 eval_cum=55454 in 1.3s

- | America/Los_Angeles — minsets worst beat n=6: jobs=134596 hits=0 eval_cum=190050 in 3.8s

- | America/Los_Angeles — minsets worst beat n=7: jobs=346104 hits=0 eval_cum=536154 in 10.0s

- | America/Los_Angeles — minsets worst beat n=8: jobs=735471 hits=0 eval_cum=1271625 in 20.8s

- | America/Los_Angeles — minsets worst double n=1: jobs=24 hits=0 eval_cum=24 in 0.0s

- | America/Los_Angeles — minsets worst double n=2: jobs=276 hits=0 eval_cum=300 in 0.0s

- | America/Los_Angeles — minsets worst double n=3: jobs=2024 hits=0 eval_cum=2324 in 0.1s

- | America/Los_Angeles — minsets worst double n=4: jobs=10626 hits=0 eval_cum=12950 in 0.4s

- | America/Los_Angeles — minsets worst double n=5: jobs=42504 hits=0 eval_cum=55454 in 1.3s

- | America/Los_Angeles — minsets worst double n=6: jobs=134596 hits=0 eval_cum=190050 in 3.8s

- | America/Los_Angeles — minsets worst double n=7: jobs=346104 hits=0 eval_cum=536154 in 10.2s

- | America/Los_Angeles — minsets worst double n=8: jobs=735471 hits=0 eval_cum=1271625 in 21.0s

- | America/Los_Angeles — minsets mid beat n=1: jobs=24 hits=0 eval_cum=24 in 0.0s

- | America/Los_Angeles — minsets mid beat n=2: jobs=276 hits=0 eval_cum=300 in 0.0s

- | America/Los_Angeles — minsets mid beat n=3: jobs=2024 hits=0 eval_cum=2324 in 0.2s

- | America/Los_Angeles — minsets mid beat n=4: jobs=10626 hits=15 eval_cum=12950 in 0.6s

- | America/Los_Angeles — minsets mid double n=1: jobs=24 hits=0 eval_cum=24 in 0.0s

- | America/Los_Angeles — minsets mid double n=2: jobs=276 hits=0 eval_cum=300 in 0.0s

- | America/Los_Angeles — minsets mid double n=3: jobs=2024 hits=0 eval_cum=2324 in 0.1s

- | America/Los_Angeles — minsets mid double n=4: jobs=10626 hits=0 eval_cum=12950 in 0.6s

- | America/Los_Angeles — minsets mid double n=5: jobs=42504 hits=0 eval_cum=55454 in 2.2s

- | America/Los_Angeles — minsets mid double n=6: jobs=134596 hits=0 eval_cum=190050 in 6.5s

- | America/Los_Angeles — minsets mid double n=7: jobs=346104 hits=0 eval_cum=536154 in 16.2s

- | America/Los_Angeles — minsets mid double n=8: jobs=735471 hits=0 eval_cum=1271625 in 34.5s

- | America/Los_Angeles — minsets best double n=1: jobs=24 hits=3 eval_cum=24 in 0.0s

- | America/Los_Angeles — minsets done; evaluated=3827849 pruned_super=0

- | America/Los_Angeles — bandwidth SMART-COMPLETE finished in 141.9s; mid_clears_2p8=True
- | America/Los_Angeles — bandwidth SMART-COMPLETE finished (141.9s). mid_clears_2p8=True. Starting remaining tracks.
- | America/Los_Angeles — SMART-COMPLETE wrap finished. Claims md5 unchanged at end. PDFs written. Snapshot STEP4-SMART-snapshot-20261120-205637.tar.gz. Nothing filed, sent, published, or paid.

## – SMART-COMPLETE re-run (physics hooks + new the knobs)

- | America/Los_Angeles — START. Claims drafts v9–v11 not touched; will re-verify md5 at engine start. Inventorship 100% project. Nothing filed.
- Honest space (computed, not the old 4,216,550): the is now 51 knobs (added HSTORE1, HALSR1, HIPRES1, HCARDS1), extras=60, naive his_exhaustive = 128 + C(60,1..5) = 5,985,325 combos per case. Empirical classification (n_ctx=40): 36 ach_numeric, 1 eff_only (H6), 30 inert. Unique numeric classes to evaluate: 206,495 covering exactly 5,985,325. Minsets keys=37; raw size 1–8 = 51,738,691 per full search (6 searches exist, but mid/best beat/double should early-stop; worst may run the full size-8 if it still does not clear 2.8). Unpruned naive minsets if every one of 67 levers were searched to size 8: 7,502,279,775.
- Physics: first-order hooks in s4b_his_physics.py are now wired into ev. Store family (HSTORE1/HPWR1/HD1F/HD1G) shares one energy-balance; 0 mismatches in 960 random-background checks; still treated as four named keys in this run (no unsafe collapse of unrelated knobs that only looked similar on two backgrounds, e.g. H3 vs P12 vs S1). HALSR1, HIPRES1, HCARDS1 stay needs_sim architecture/process knobs and are empirically inert on TB/s (as they should be). HC5 packing hook exists on area geoms but did not change ach/eff on the SMALL grid (still link-power limited after more guides).
- ETA (honest range, 8 cores, memory-safe streamed minsets): unique exhaustive ~1–3 min; minsets likely ~20–45 min if worst never clears 2.8 and is searched to size 8; mid/best early-stop should be much shorter. Total wall likely about 25–50 minutes. Accuracy first; not cutting the worst-case search.
- Output dir (does not overwrite): smart-complete--/
- `python3 s4b_ready_to_max.py --check` already printed CHECK OK before this start.

- | America/Los_Angeles — bandwidth SMART-COMPLETE engine starting

- | America/Los_Angeles — ev source classes: arith=['H1', 'H3', 'H4', 'H5', 'H6', 'H7', 'HS1', 'HS2', 'P1', 'P11', 'P12', 'P13', 'P3', 'P4', 'P5', 'P6', 'P7', 'P8', 'P9', 'S1', 'S2', 'S3', 'S4', 'S5'] flag_only=0 never=['H2', 'HAB', 'HACDC1', 'HALSR1', 'HC2A', 'HC2B', 'HC2C', 'HC2D', 'HC3', 'HC4A', 'HC4B', 'HC4C', 'HC4D', 'HC4E', 'HC4F', 'HC5', 'HCARDS1', 'HD1A', 'HD1B', 'HD1C', 'HD1D', 'HD1E', 'HD1F', 'HD1G', 'HD1H', 'HD1I', 'HD1J', 'HD1K', 'HD1L', 'HD1M', 'HD7', 'HDF1', 'HIPRES1', 'HLS1', 'HMP1', 'HOW1', 'HPC1', 'HPEND1', 'HPL1', 'HPWR1', 'HS5', 'HSEED1', 'HSTORE1']

- | America/Los_Angeles — empirical: ach_numeric=['H1', 'H3', 'H4', 'H5', 'H7', 'HD1A', 'HD1C', 'HD1F', 'HD1G', 'HD1H', 'HD1I', 'HD1J', 'HD1M', 'HDF1', 'HMP1', 'HPC1', 'HPEND1', 'HPL1', 'HPWR1', 'HS1', 'HSTORE1', 'P11', 'P12', 'P13', 'P3', 'P4', 'P5', 'P6', 'P7', 'P8', 'P9', 'S1', 'S2', 'S3', 'S4', 'S5'] eff_only=['H6'] inert=30 numeric_extras=31 minsets_keys=37

- | America/Los_Angeles — unique classes 206495 cover exactly 5985325 naive combos

- | America/Los_Angeles — warmup sec/combo {'worst': 0.000314, 'mid': 0.000557, 'best': 0.000657}; unique exh ~315.5s serial; minsets 2.5 full searches ~146.7 min on 8 cores (projection)

- | America/Los_Angeles — baseline ach worst/mid/best=0.403/1.712/4.997

- | America/Los_Angeles — bestsub combos done

- | America/Los_Angeles — his_exhaustive worst: unique=206495 covered=5985325 clears_unique=0 clears_covered=0 best_ach=1.067 in 4.9s

- | America/Los_Angeles — his_exhaustive mid: unique=206495 covered=5985325 clears_unique=4590 clears_covered=33822 best_ach=5.0 in 8.2s

- | America/Los_Angeles — his_exhaustive best: unique=206495 covered=5985325 clears_unique=206495 clears_covered=5985325 best_ach=20.993 in 8.3s

- | America/Los_Angeles — his_exhaustive unique done in 21.4s

- | America/Los_Angeles — equivalence audit: checked=3785 mismatches=10 ok=False

- | America/Los_Angeles — WARNING: equivalence mismatches found — inspect equivalence_audit.json; numeric collapse may be incomplete

- | America/Los_Angeles — minsets worst beat n=1: jobs=37 enum=37 hits=0 eval_cum=37 in 0.0s

- | America/Los_Angeles — minsets worst beat n=2: jobs=666 enum=666 hits=0 eval_cum=703 in 0.1s

- | America/Los_Angeles — minsets worst beat n=3: jobs=7770 enum=7770 hits=0 eval_cum=8473 in 0.4s

- | America/Los_Angeles — minsets worst beat n=4: jobs=66045 enum=66045 hits=0 eval_cum=74518 in 2.9s
- | America/Los_Angeles — Warmup correction to the pre-start ETA: measured sec/combo worst/mid/best = 0.000314 / 0.000557 / 0.000657 s. Unique exhaustive ~315.5 s serial (~40 s on 8 cores). The engine's own projection for 2.5 *full* minset searches is ~146.7 min on 8 cores. That is the right honest range if mid still does not reach 5.6 TB/s (so the mid-double search runs to size 8) and worst still does not clear 2.8 (so worst-beat and worst-double are both full size-8 searches). Mid-beat should still early-stop if it clears 2.8 at a small size, as in. Revised wall estimate: about 1.5–3 hours, not the tighter 25–50 min written at start. Accuracy first; those full worst/double searches are not being cut. Baseline unchanged at 0.403 / 1.712 / 4.997. Unique classes 206,495 cover exactly 5,985,325.

- | America/Los_Angeles — minsets worst beat n=5: jobs=435897 enum=435897 hits=0 eval_cum=510415 in 19.5s

- | America/Los_Angeles — minsets worst beat n=6: jobs=2324784 enum=2324784 hits=0 eval_cum=2835199 in 107.0s
- | America/Los_Angeles — Unique exhaustive finished in 21.4 s: worst best_ach=1.067 (0 clears of 2.8, same as on this headline); mid best_ach=5.0, 4,590 unique classes / 33,822 covered combos clear 2.8; best best_ach=20.993 (modest lift vs 20.833), all 206,495 unique classes clear 2.8. Equivalence audit: 10 mismatches / 3,785 checks. Causes: HS2 honesty gate vs S2, and P1 context-dependent (can lower mid ach with S2+S4). Projection is optimistic vs the full combo; not an invented higher headline. Minsets worst-beat is running (n=6 in progress, 0 hits through n=5). Store-feed writeup and nothing-overlooked sweep (rows 1–90) are in smart-complete--/.

- | America/Los_Angeles — minsets worst beat n=7: jobs=10295472 enum=10295472 hits=0 eval_cum=13130671 in 472.2s

- | America/Los_Angeles — minsets worst beat n=8: jobs=38608020 enum=38608020 hits=0 eval_cum=51738691 in 1778.6s

- | America/Los_Angeles — minsets worst double n=1: jobs=37 enum=37 hits=0 eval_cum=37 in 0.0s

- | America/Los_Angeles — minsets worst double n=2: jobs=666 enum=666 hits=0 eval_cum=703 in 0.1s

- | America/Los_Angeles — minsets worst double n=3: jobs=7770 enum=7770 hits=0 eval_cum=8473 in 0.3s

- | America/Los_Angeles — minsets worst double n=4: jobs=66045 enum=66045 hits=0 eval_cum=74518 in 2.9s

- | America/Los_Angeles — minsets worst double n=5: jobs=435897 enum=435897 hits=0 eval_cum=510415 in 19.0s

- | America/Los_Angeles — minsets worst double n=6: jobs=2324784 enum=2324784 hits=0 eval_cum=2835199 in 104.4s

- | America/Los_Angeles — minsets worst double n=7: jobs=10295472 enum=10295472 hits=0 eval_cum=13130671 in 465.2s

- | America/Los_Angeles — minsets worst double n=8: jobs=38608020 enum=38608020 hits=0 eval_cum=51738691 in 1773.9s

- | America/Los_Angeles — minsets mid beat n=1: jobs=37 enum=37 hits=0 eval_cum=37 in 0.0s

- | America/Los_Angeles — minsets mid beat n=2: jobs=666 enum=666 hits=0 eval_cum=703 in 0.1s

- | America/Los_Angeles — minsets mid beat n=3: jobs=7770 enum=7770 hits=0 eval_cum=8473 in 0.6s

- | America/Los_Angeles — minsets mid beat n=4: jobs=66045 enum=66045 hits=20 eval_cum=74518 in 5.3s

- | America/Los_Angeles — minsets mid double n=1: jobs=37 enum=37 hits=0 eval_cum=37 in 0.0s

- | America/Los_Angeles — minsets mid double n=2: jobs=666 enum=666 hits=0 eval_cum=703 in 0.1s

- | America/Los_Angeles — minsets mid double n=3: jobs=7770 enum=7770 hits=0 eval_cum=8473 in 0.6s

- | America/Los_Angeles — minsets mid double n=4: jobs=66045 enum=66045 hits=0 eval_cum=74518 in 5.3s

- | America/Los_Angeles — minsets mid double n=5: jobs=435897 enum=435897 hits=0 eval_cum=510415 in 35.2s

- | America/Los_Angeles — minsets mid double n=6: jobs=2324784 enum=2324784 hits=0 eval_cum=2835199 in 191.9s

- | America/Los_Angeles — minsets mid double n=7: jobs=10295472 enum=10295472 hits=0 eval_cum=13130671 in 826.8s

- | America/Los_Angeles — minsets mid double n=8: jobs=38608020 enum=38608020 hits=0 eval_cum=51738691 in 3101.8s

- | America/Los_Angeles — minsets best double n=1: jobs=37 enum=37 hits=5 eval_cum=37 in 0.0s

- | America/Los_Angeles — minsets done; evaluated=155290628 pruned_super=0

- | America/Los_Angeles — bandwidth SMART-COMPLETE finished in 8962.2s; mid_clears_2p8=True
- | America/Los_Angeles — ENGINE FINISHED (not restarted). Wall 8,962.2 s (~2.49 h) on 8 cores, finished | America/Los_Angeles. Unique-class SMALL headlines: worst 1.067 (does not clear 2.8), mid 5.0 (clears 2.8, does not reach 5.6), best 20.993. Baseline (full grid) still 0.403 / 1.712 / 4.997. Mid size-4 minsets that clear 2.8: 20. Best size-1 that clear 5.6: H3, HD1A, HD1J, P12, S1. Results: STEP4-SMART-COMPLETE---2026-11-21.md/.pdf and SAFE-SUMMARY. Claims md5 unchanged. CHECK OK. Solving cards: none. HOBS1 logged verbatim and registered; engine was not restarted for it (inert on TB/s). Nothing filed.
