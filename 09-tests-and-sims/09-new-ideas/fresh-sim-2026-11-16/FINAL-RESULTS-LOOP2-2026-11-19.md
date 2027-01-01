# FINAL RESULTS: LOOP 2 (19 Nov 2026)

Private to the project. Every number is a **model result (A = stand-in assumption)**, not a measurement. Older results (ULTIMATE, SUPER, VSMS, V2) are kept unchanged as history. Claims files untouched. Labels: **the**, **COMMON**. The flagship contains the ideas, common methods, and the five public materials you allowed on card F1 plus the vacuum panel from card V1. optional-engineering ideas stay in the sealed files.

## Plain summary

- **Result: plateau.** Combine round 7 (all registered sims plugged in, all card options open) moved at most 0.46% in any of 216 cells vs the ultimate round 6 (108 cells up). Confirm round r8 (new random seed, seeded from r7): scores identical to r7 in 216 of 216 cells (max change +0.000%, min +0.000%); 59 picks are different tuples with exactly the same score (ties); wall 2,536 s -> **PLATEAU**.
- **Headline, decode-70B, free tier, worst / middle / best: x4.97 / x5.81 / x6.76** (ultimate: x4.96 / x5.80 / x6.76; today's level x4.32 / x4.60 / x5.26). The combine gains over the ultimate are small (0.07-0.35%) and come from the new path options (section 2).
- **Materials:** the five public materials and the vacuum panel lift four items a lot (cover, base plate, cold link, ice-module envelope); the surface film gains about 0.5%; the other items (coolant, heat store, structure, PPA-3, PPA-4, PPA-6) are unchanged. All four size options (A = top of your card option (1.0x), B = 1.25x, C = 1.5x stand-in, D = as far as the room limit lets the score go (grid to 8x)) are computed side by side; size options only matter for the two room-limited items PPA-1 and PPA-2 (checks G2, G6).
- **Cu-diamond base never wins in the combine** (it wins only in the base-plate item). Families, lock and software: unchanged.
- **Sealed:** a cheap sealed-space check finds at most 0.16% more (phoropter search; not an exhaustive sealed combine).
- **Checks:** 16/16 loop checks pass; Syldrun safety 10/10; final audit: tier-cap/double-count 0 bad of 216.
- **No new cards needed.** The open ones (W1, W2 in CARDS-V2-2026-11-19.md) are unchanged; one optional card X1 (size headline) is in CARDS-LOOP2-2026-11-19.md; your enclosure size would settle the PPA-1/PPA-2 size options.

## 1. What ran

| Step | What | Result |
|---|---|---|
| Coverage audit (start) | coverage_audit.py, registry loaded (SIM-REGISTRY.md) | 12 classes listed as gaps in the combine, each with a first-pass sim (9) or an earlier screen (3: superfluids-ionization, reverse-loop-pump, derating-handicap); 49 idea-like messages matched no class (same list as before, for your review) |
| Group 2 (materials, 39 cells) x 4 size options | ultra_g2L.py passes 17-22 until no refinement proposals (pass 22: 0), pass 23 new seed | converged; pass 23 identical to pass 22 in all 156 cells (check G1) |
| Families | ultra_famL.py pass 12 (five materials allowed) | 0 refinement proposals; 387/387 Lane A at truth; identical to pass 11 in every cell compared (check F1); nuclear stays in its separate secure file |
| Lock | not re-run | no input changed; round 4 and its exhaustive truth stand |
| Combine | ultra_loop2.py round 7 (all options, wall 2,618 s); figures vs round 6 | 216/216 Lane A at truth; 108 cells up, 0 over 0.5%; 87 of 216 picks identical to round 6 |
| Confirm | round 8 (new seed, seeded from r7) | Confirm round r8 (new random seed, seeded from r7): scores identical to r7 in 216 of 216 cells (max change +0.000%, min +0.000%); 59 picks are different tuples with exactly the same score (ties); wall 2,536 s -> **PLATEAU** |
| Cross-check | phoropter search (independent method) | reaches >= 99.5% of the combine best in all 216 cells (check C6; worst ratio 0.9982, mean 3,572 evaluations per cell) |
| Audit | final_audit_L.py on r8 | tier cap and double count: 0 bad of 216, monotone worst<=mid<=best: 0 bad; waterfall sums exactly; regret and sensitivity below |

## 2. Combine: headline and what the new options did

| Workload (free tier, speed) | Flagship now (worst / mid / best) | Ultimate r6 | Change | Today's level |
|---|---|---|---|---|
| decode-70B-b256-8k | x4.97 / x5.81 / x6.76 | x4.96 / x5.80 / x6.76 | +0.26% / +0.13% / +0.07% | x4.32 / x4.60 / x5.26 |
| decode-405B-b256-8k | x3.44 / x4.04 / x4.97 | x3.43 / x4.03 / x4.96 | +0.29% / +0.15% / +0.09% | x2.95 / x3.10 / x3.64 |
| decode-MoE671B-b1024-8k | x3.77 / x4.65 / x5.87 | x3.76 / x4.64 / x5.86 | +0.35% / +0.19% / +0.12% | x3.14 / x3.35 / x3.99 |
| train-70B | x2.61 / x2.77 / x3.05 | x2.61 / x2.77 / x3.05 | +0.00% / +0.00% / +0.00% | x2.61 / x2.74 / x2.97 |

- Picks of the new path options across the 216 cells: **A 96, DH 90, DHP 27, C 3** (DH = path D + air-core light path; DHP also adds the pulsed laser; A, C, D are the older message paths). Towers chosen: T0 128; W3-B 23; W1-D 23; W1-B 15; W2-A 12; W1-E 11; W1-C 4. Base chosen: si3n4 163, al2o3 32, sic 18, aln 3.
- All new options add at most about 0.5% anywhere. The decode gain over today still comes from the message path (waterfall: +26.2% for decode-70B middle); that path rests on stand-ins (sensitivity table below, which is for path D alone: +26.0%; the waterfall figure includes DH).

## 3. Materials and items (group 2), middle case, score (change vs the previous flagship)

Only items that changed are listed. Option C (1.5x) is the flagged stand-in. The previous flagship used 1.5x too, so A and B can score below it on the room-limited items (PPA-1, PPA-2).

| Item | Previous flagship | A 1.0x | B 1.25x | C 1.5x | D room-limited | C pick |
|---|---|---|---|---|---|---|
| M3-cover | 162.6 | 355.6 (+118.7%) | 355.6 (+118.7%) | 355.6 (+118.7%) | 355.6 (+118.7%) | ['vip', '320'] |
| M4-surface | 707.6 | 711.3 (+0.5%) | 711.3 (+0.5%) | 711.3 (+0.5%) | 711.3 (+0.5%) | ['radfilm', '70', '0'] |
| M6-baseplate | 0.03421 | 0.1147 (+235.3%) | 0.1147 (+235.3%) | 0.1147 (+235.3%) | 0.1147 (+235.3%) | ['cudia', '5'] |
| M7-superconductor-link | 0.09269 | 0.2123 (+129.0%) | 0.2123 (+129.0%) | 0.2123 (+129.0%) | 0.2123 (+129.0%) | ['fesc', '50', '0.8'] |
| PPA-1 | 154.7 | 116.1 (-25.0%) | 137.7 (-11.0%) | 154.7 (+0.0%) | 184.5 (+19.3%) | ['1325', 'NaIon', 'pir', '90', 'zeolite'] |
| PPA-2 | 13.79 | 21.52 (+56.1%) | 24.03 (+74.3%) | 26 (+88.6%) | 28.2 (+104.5%) | ['nanocellulose', '10', 'vip', '750', 'ammonia'] |
| PPA-5 | 0.1215 | 0.1231 (+1.3%) | 0.1231 (+1.3%) | 0.1231 (+1.3%) | 0.1231 (+1.3%) | ['70', 'radfilm', '0.22', '160', '2', '0'] |

- Option D picks a public solid-state cell chemistry (SSB, from the common cell library) in PPA-1 and a larger store (3,000 kWh in the middle case); the room limit, not the grid, ends the growth (check G7). These need your enclosure size before they mean anything.
- One Lane A (Syldrun) miss was found: option D, PPA-1 middle (Lane A 4.3% below the exhaustive best). The exhaustive search is the truth used; a pair move would fix Lane A.
- The vacuum panel is picked in the middle and best cases of the cover (M3) and PPA-2; in the worst case aerographite is picked (aerogel before). Base plate picks Cu-diamond (M6); link picks Fe-superconductor (M7); surface picks radiating film (M4, PPA-5).

## 4. Stand-in sensitivity (decode-70B middle, path D vs today)

| Case | Gain vs today |
|---|---|
| stand-ins as modelled | +26.0% |
| message share H -25% | +24.8% |
| message share H +25% | +27.2% |
| path-B cut -25% | +22.1% |
| path-C cut -25% | +21.9% |
| both cuts -50% | +11.5% |
| both cuts -75% | +5.4% |
| path power x2 | +26.0% |
| worst of all (H-25, cuts -50, power x2) | +11.0% |

Cross-case regret (pick optimised for one case, scored in another): worst->mid 0.943, worst->best 0.949, best->worst 0.947, mid->best 0.9984.

## 5. Checks

| Id | Check | Result |
|---|---|---|
| C1 | combine f1 r8 >= flag r6 in all 216 cells (superset of options; search never loses a known best) | PASS |
| C2 | provenance and caps: no [REDACTED media A] paste, no optional tower (IFFY), m within the tier cap, path in the allowed list (216 cells) | PASS |
| C3 | re-score identical: every stored best re-evaluates to the stored tps and power | PASS |
| C4 | worst <= middle <= best score in every speed and energy cell (the equal and security-first objectives are ratios to a case-dependent baseline, so they | PASS |
| C5 | Lane A at truth (>=99.5%) in the combine | PASS |
| C6 | phoropter cross-check (independent search, pairs of wheels) reaches >=99.5% of the combine best in all cells | PASS |
| C7 | plug-ins are neutral for old picks: every flag r6 best re-scores identically in the plugged module | PASS |
| G1 | g2 new-seed rerun (pass 23 vs 22) identical in all 156 cells (4 size options x 39) | PASS |
| G2 | size options ordered A <= B <= C <= D in every cell (more room never lowers the best) | PASS |
| G3 | option C (1.5x stand-in) >= previous flagship (flag r16) in every cell | PASS |
| G4 | items not touched by the five materials or the vacuum panel are unchanged vs flag r16 (M1, M2, M5, PPA-3, PPA-4, PPA-6) | PASS |
| G5 | one cover material per pick: no stacking (vacuum panel replaces, never adds to, aerographite or aerogel): single-valued knob | PASS |
| G6 | size options respected: every pick's room-limited knob is at or below the option's ceiling | PASS |
| G7 | option D is interior (its pick is below the 8x grid top: the room limit, not the grid, ends the growth) | PASS |
| F1 | families with the five materials allowed: identical to pass 11 in all 378 cells | PASS |
| F2 | families Lane A at truth in all cells | PASS |

Syldrun safety 10/10 (no network, no subprocess, no writes outside work folders, no sealed or claims files opened; claims v9/v10/v11 md5 unchanged).

## 6. Sealed and flags

- optional-engineering items are unchanged and sealed (SEALED-FINAL-2026-11-19.md, SEALED-VSMS, SEALED-V2). New mappings flagged for the lawyer in SEALED-V2: path DP/DHP, heat-engine pump route, phoropter search as a cross-check.
- Not in the flagship (check C2): [REDACTED media A] pastes and optional towers.
- Nuclear: not touched here; N1 and N2 options are to be added to the nuclear tiers later (separate secure file).
- No tier trees were built (as instructed).

## 7. Files

work-loop2-2026-11-19/ (ultra_loop2.py, ultra_g2L.py, ultra_famL.py, loop2_checks.py, final_audit_L.py, sealed2_phoropter.py, syl_safety_L.py, make_loop2.py, ck/, PROGRESS-LOOP2.txt); FINAL-RESULTS-LOOP2-2026-11-19.md/.pdf; CARDS-LOOP2-2026-11-19.md; SAFE-SUMMARY-2026-11-19.md/.pdf.
