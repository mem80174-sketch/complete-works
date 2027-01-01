# STEP 4 SMART-COMPLETE RESULTS (physics re-run through  /  knobs)

**Private work product, mode 600. Models / pointers, not proof, not lab measurements.**
Nothing was filed, sent, paid, or published. Inventorship 100% the project. Optional is not a co-inventor.
Prior-patent checks, drawings, prior art, and claims are the next phase and need the explicit OK.

- **This run:** SMART-COMPLETE re-run after honest first-order physics hooks were wired into `ev` (`s4b_his_physics.py`), plus new the knobs HSTORE1, HALSR1, HIPRES1, HCARDS1 (HOBS1 was registered after the engine had already started; it is `needs_sim` / inert on TB/s and was not restarted into this pass). results were not overwritten.
- **Measured start:** | America/Los_Angeles
- **Finished:** | America/Los_Angeles
- **Bandwidth engine wall-clock:** 8,962.2 seconds (~2.49 hours) on 8 cores
- **Mode:** SMART-COMPLETE (provable-bound pruning only). The engine was not restarted after interruptions; it ran to completion from the original process.

## Headline (bandwidth model)

Units are model TB/s (ach). The 2.8 figure is the public Micron HBM4 peak used as a yardstick in this model, not a proof that hardware exists.

**Do not mix grids.** Baseline / the-all / best-subset "all" use the **full** `best_over` grid. The 5,985,325-combo unique-class exhaustive and the minsets use the **SMALL** 72-point grid (same search used in).

| Case | Baseline (full grid) | the-all (full grid) | 5.98M-space best, SMALL unique-class exhaustive | Clears 2.8 in this search? | Clears 5.6? |
|---|---:|---:|---:|---|---|
| worst | 0.403 | 0.425 | **1.067** | **No** (0 of 5,985,325) | No |
| mid | 1.712 | 2.049 | **5.0** | **Yes** — 4,590 unique classes / 33,822 covered combos | **No** (0 hits in minsets size 1–8; unique-class peak is 5.0) |
| best | 4.997 | 10.75 | **20.993** | Yes — baseline already 4.997; all 5,985,325 clear | Yes — baseline 4.997 is under 5.6; size-1 minsets clear it |

Compared with (same SMALL unique-class search, 4,216,550 combos): worst still **1.067** (unchanged, still does not clear 2.8); mid still **5.0** (still clears 2.8, still does not reach 5.6); best **20.993** vs prior **20.833** (a modest model lift from the new hooks, including HD1A/HD1J in the top class). Model only — not proof.

Best-subset on the **full** grid (a different, wider search, not the 5.98M SMALL space): the+public / all mid **4.717**; best **23.81** (store-feed limited). That 23.81 figure is **not** a like-for-like replacement for the SMALL unique-class 20.993, and it is still a model, not a chip.

### Minsets that clear 2.8 (or 5.6)

Minsets searched 37 empirically numeric keys (H1, H3–H7, the physics-quantified the extras, public P*, and sealed S*) up to size 8. 155,290,628 evaluations. Worst beat and worst double each evaluated all 51,738,691 size 1–8 sets.

- **worst beat 2.8:** none (51,738,691 numeric sets size 1–8 evaluated; 0 hits).
- **worst double 5.6:** none (same 51,738,691; 0 hits, as required if 2.8 is never cleared).
- **mid beat 2.8:** 20 sets of size 4 (15 of these were already in ; 5 are new and use HD1A, the second-stack hook, in place of H3 or P12/S1): [H3+H7+P13+P8], [H3+P11+P13+P8], [H3+P11+P13+S2], [H3+P13+P6+P8], [H3+P13+P8+S2], [H7+HD1A+P13+P8], [H7+P12+P13+P8], [H7+P13+P8+S1], [HD1A+P11+P13+P8], [HD1A+P11+P13+S2], [HD1A+P13+P6+P8], [HD1A+P13+P8+S2], [P11+P12+P13+P8], [P11+P12+P13+S2], [P11+P13+P8+S1], [P11+P13+S1+S2], [P12+P13+P6+P8], [P12+P13+P8+S2], [P13+P6+P8+S1], [P13+P8+S1+S2].
- **mid double 5.6:** none (51,738,691 evaluated; 0 hits). Mid model peak in the SMALL unique-class search is 5.0.
- **best beat 2.8:** baseline already clears.
- **best double 5.6:** size-1 sets: [H3], [HD1A], [HD1J], [P12], [S1]. (had H3, P12, S1; HD1A and HD1J are new size-1 clears from the physics hooks.)

Top mid combo in the 5.98M SMALL space (model): H1–H7 + HD1A,P8,P11,P13,S2 → 5.0 TB/s, limiter store feed, the pillars many small square, 32 Gb/s, 8 λ, 14 mm die.
Top best combo example: H1–H7 + HD1A,HD1J,P8,P13,S2 → 20.993 TB/s, limiter link power (same geom/rate/λ/die).

H2 (TwinPath) still adds no bandwidth (by design in this model). H6 changes reported eff only. Architecture/process knobs HALSR1, HIPRES1, HCARDS1, and HOBS1 stay `needs_sim` and do not change TB/s. Remaining unquantified the knobs also stayed `needs_sim` — no invented numbers.

## Store-feed (IMP5) and HS2/P1 follow-up

**Worst case still does not clear 2.8 TB/s.** The unique-class peak stays 1.067, link-power limited. Even when the store-feed number itself is read out, worst feed remains short of 2.8 (H3+P12+P13 worst feed 1.875; with HD1A+HD1J, energy-side overhead can lower feed to 1.736). HSTORE1 / HPWR1 / HD1F / HD1G share one energy-balance and do **not** raise sustained worst feed or ach: a store can only give back what was put in minus losses; they are not a new energy source and they do not lift the heat-gated sustained cap. Details: `smart-complete--/STORE-FEED-IMP5-.md`.

**HS2 / P1 equivalence follow-up:** the 4,000-combo audit reported 10 mismatches (`ok=False`). Inspected causes: (1) honesty gate **HS2** was classed inert but blocks sealed **S2** when both are on; (2) public **P1** was classed inert but can lower mid ach in some S2/S4 backgrounds (reproduced: 2.284 → 1.870). A follow-up of 60 random numeric backgrounds × 3 cases (180 checks each) found **HS2 raised ach 0 times** (lowered 33, same 147) and **P1 raised ach 0 times** (lowered 21, same 159). So the numeric projection is optimistic versus the full combo; it does **not** invent a higher headline. Unique-class *coverage counts* can over-count members that also include HS2 or P1. Minsets were searched without HS2/P1, which is the correct "can this numeric set clear when those gates/options are off" question. No solving card is required for this audit note.

## Pruning (auditable)

Rules used (not volume-skips):

1. Numeric-equivalence collapse: knobs that do not change `ach`/`eff`/`closes` in `ev` are evaluated once per numeric class. A 3,785-combo audit found **10 mismatches** (HS2 and P1, see above). Headlines were not invented upward.
2. Minsets only search levers that empirically change ach or eff (37 keys, including H6). Inert knobs cannot help a set clear 2.8 or 5.6.
3. Minsets stop at the first size that clears, and still list every clearing set of that size.
4. No volume cap. Nothing was left out because it was "too many." Worst-case size-8 beat and double were run in full.

| Search | Naive evaluations | Actually evaluated | Proven-equivalent or early-stopped (not re-simulated) |
|---|---:|---:|---:|
| his_exhaustive × 3 cases | 17,955,975 (5,985,325 × 3) | 619,485 unique classes (206,495 × 3; coverage of all 5,985,325 per case) | 17,336,490 |
| minsets (up to 6 searches × 7.50B unpruned) | 45,013,678,650 | 155,290,628 | 44,858,388,022 |

Skipped-for-volume combos: **0**. Low-ranked / failing numeric sets (worst never clears 2.8; mid never clears 5.6) stay listed by their scores, not hidden.

The naive exhaustive space grew from 4,216,550 to 5,985,325 because the grew (HSTORE1, HALSR1, HIPRES1, HCARDS1). Unique classes grew from 12,743 to 206,495 because 16 previously `needs_sim` the knobs now have first-order hooks and are no longer inert.

## Physics hooks (honest scope)

Quantified in `s4b_his_physics.py` (model only, worst/mid/best; not proof): HPC1, HC5, HD1A, HD1J, HD1H, HD1M, HD1I, HMP1, HPL1, HDF1, HPEND1, HSTORE1, HPWR1, HD1F, HD1G, HD1C. Some of these can help, cost, or be inert depending on case and limiter (HDF1 grating IL can hurt worst; focus hooks can be a net loss in tight worst budgets; store family is burst/timing only).

Still `needs_sim` (no defensible peak TB/s, or architecture/process only): HS1, HS2, HD1B, HD1D, HD1E, HD1K, HD1L, HC2A–D, HC3, HC4A–F, HD7, HAB, HOW1, HLS1, HS5, HSEED1, HACDC1, HALSR1, HIPRES1, HCARDS1, HOBS1.

`python3 s4b_ready_to_max.py --check` printed **CHECK OK** after this run (HOBS1 included). Claims drafts were not touched.

## Other tracks in the one main combine

- All the knobs present at engine start (51) + public P* + sealed S* were in the search as real knobs. HOBS1  was registered afterward as a 52nd the knob; it is architecture/process and inert on TB/s, so this run's headlines would not have changed. The engine was not restarted.
- All-the-things Section D was updated in source for HALSR1, HIPRES1, HCARDS1, and HOBS1 as design/process rows. `s4b_allthings.py` `__main__` was not run, so historical `ck/allthings_main.json` was not overwritten. Prior loaded Section D sustained figures remain the last executed all-things values, not a new invented world-best claim.
- Syldrun is in the main combine (section D). Private implementation details stay private.
- Learning component HSEED1: repeated passes remain flat (`needs_sim`). No invented learning gain.

## Syldrun (including –)

Syldrun is the AI safety / containment software idea. New architecture/process items registered this pass, all `needs_sim`, no invented numbers, nothing filed:

- HALSR1 : ARCHIVE, LIBRARY, and STORAGE ROOMS inside the AI's self-contained areas — isolated I/O staging/quarantine.
- HIPRES1 (extended): standing inventorship-preservation command (route + log every AI-generated/improved output to project; no silent auto-adopt) plus secure, provenance-stamped hand-off and integrity-checked, access-controlled backups/saves/logs in those rooms. Also relevant to ref-item; ties to the counsel-list AI-inventorship question.
- HCARDS1 : cards-and-solve pattern — hint-free numbered cards/options, not finished inventions; project solves/decides.
- HOBS1 (/ pt1862u, in the words): view-only observers that cannot be touched or tampered with; temporary secure connections to the contained "brains" while those brains sit secure in temporary isolated spaces, to update them; one observer or as many as  already-handled "bad things," but can cover that path too if needed.

Honest answer to "best of best / best in the world?": **this run cannot certify that.** Models are pointers, not a world-ranking proof.

## Nuclear and trade secrets (both ways, separate)

No new nuclear or trade-secret modeling was run in this pass. Prior private tracks remain only in `06-nuclear/nuclear-private` and `04-trade-secrets/trade-secrets-private`. Heat / power / cooling / materials only on the nuclear side. Government/weapons items stay flagged for the lawyer, not modeled. The BAs making method and the reserved media ([REDACTED media A], [REDACTED media B]) stay private.

## Competitor comparison (still models / pointers, not proof)

Public figures used earlier (no claim text in the search) are unchanged: Microsoft Maia 300, 8× HBM4, 288 GB, **18 TB/s**, production path 2027; NVIDIA Vera Rubin production **288 GB / 19.2 TB/s**. Neither announced on-package photonic memory.

Honest call is the same shape as, with the new best unique-class model at 20.993 instead of 20.833:

- Mid 5.0 and worst 1.067 models are still **behind** announced electrical HBM4 peaks (18–19.2 TB/s).
- Best 20.993 (SMALL unique-class) and 23.81 (full-grid best-subset) are in the same ballpark as those announced peaks — **not proof the owner beats them.** They are optimistic first-order models, not a chip.
- They remain ahead on process, 288 GB capacity as a product metric, and a published deployment path.
- The distinctive edge remains **on-package optical / photonic memory**, which they did not announce. That is an invention/architecture claim supported by models, not a measured 20.993 or 23.81 TB/s product.

## Verbatim inclusion / coverage wrap

The full 1,730-message / 85-row inclusion audit still stands (0 wording fixes required at that time). This pass adds inventions-master rows 86–91 and the corresponding knobs. See `smart-complete--/NOTHING-OVERLOOKED-SWEEP-.md` (updated through row 91 / HOBS1) and `INCLUSION-WRAP--.csv`, `SIM-COVERAGE--.csv`.

- Rows 86–91 are registered (HSTORE1, HALSR1, HIPRES1, HCARDS1, HOBS1).
- / pt1862u is logged **verbatim in the words** (not a RELAYED stand-in), because the exact main-chat wording was available: 
-, remain on the words master as clearly tagged [RELAYED] entries (exact main-chat wording was not on this executor at the time and was not invented).
- gaps, not invented:, –, –,.

## Claims md5

Checked at engine start and again at finish (unchanged):

- v9 `66a68b41822707b683d1d50b45e4b952`
- v10 `1db53e092f737cdc07fc9c4b201daad5`
- v11 `bf97ece11552815f8a1fc79c07d5f85e`

`python3 s4b_ready_to_max.py --check` = **CHECK OK**.

## Solving cards 

**None.** The final numbers do not require a decision only the owner can make. Per, step 4 super-max is effectively this run. A duplicate max is not being launched. Previously open counsel / demo / provisional questions from earlier turns remain the later, and are not re-opened as solving cards of this combine.

## What this is not

Nothing was filed, sent, paid, or published. This is not a data-rate proof, not a lab measurement, and not permission to market a 20.993 or 23.81 TB/s part. Stores are not a new energy source and not free energy. Prior-patent checks come next.

Written | America/Los_Angeles.
