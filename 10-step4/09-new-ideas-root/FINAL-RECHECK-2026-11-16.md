# FINAL ALL-ANGLES RECHECK — chip work (16 Nov 2026, private, box only)

Requested by the project at 6:47 PM, with the 7:09 PM addition. This was one sequential pass, and each step was checked a second way before the next. Nothing was uploaded, sent, published or filed, and no money was spent. The inventions and methods are the. Anything I added is labelled an implementation option. Figures come from the sims or are marked (A) for assumption.

**Frozen input snapshot:** sha256 `d8f4f7545ba1403c53e3b23b255dfdcd0cb5a36278795dd6153f8222946a3bf6`. At the end of the pass I compared the research and search files, ceiling-v4, gpu-v5, the lawyer package and the main PDF against this snapshot. All are unchanged apart from new backup tgz files and a `__pycache__` folder.

All reruns were done in scratch copies (`/tmp/recheck/`). The working folders were not touched by any rerun.

---

## 1. What was checked

| Area | What | Second method |
|---|---|---|
| **ceiling-v4** (read-only) | Re-ran `ceiling_v4.py`, `line_max_v4.py` and `rack_v4.py` in scratch, then diffed the output against the saved JSON | Every table number in CEILING-v4.md traced to the results JSON (73 of 78 match; the other 5 are inputs or years: 2028, 800 V, +5.7 %) |
| **gpu-v5** (read-only) | Re-ran `gpu_v5.py` and then `recheck_v5.py` on the saved ceiling chain | GPU-v5.md table numbers traced to the results JSON (26 of 30; the other 4 are literature inputs: 13.5 %, 25.8 %, 1.2 kW) |
| **base-v6** | Re-ran `base_v6.py` (pref), one variant (`latch_rx`), `rack_builds`, `interference`, `system_check`, `check_choices`, `tiers_v6` at glass 0.7, 1.0 and 1.3, `cost_supply_v6` ×3, `doc_tables_v6`, `write_tiers_doc_v6` and `figs_v6` | JSON numeric diff against the frozen outputs. Separately, all 1,422 numbers in BASE-v6.md tables traced to the results JSON. Generated table rows checked to appear verbatim in BASE-v6.md |
| **Math** | Hand recomputation of key figures | Listed in §1.1 |
| **Designs / embodiments** | §7 claim groups G/H/I/J, every embodiment listed (G4 a–c, G5 a–c, G6 a–c, I2 a–c, H1/H1-alt, J2 L1–L3, T1–T4) | Checked against the prior-art pass narrowing for each group |
| **Manufacturing and supply** | BASE-v6 supply map, tariffs, export controls, allied-country table | Checked against `research/MARKET-SUPPLY-2026-11-16.md` (read-only) |
| **Cost and profit** | Three pricing models; glass sensitivity | Recomputed the value-share margins and rack prices by hand |
| **Prior art** | BASE-v6 §6/§7 | Checked against `searches/PRIOR-ART-AND-TM-2026-11-16.md` and `prism-concept/CHECK-2026-11-16.md` (both read-only) |
| **Improve list** | MASTER-IMPROVE-LIST.md, EMBODIMENT-USES.md, top-50 chart; 5:11 PM decisions; 7:09 PM IMPROVE/REINVENT and CPU | Re-ran the chart script on a scratch copy (byte-identical PNG). Counted Path lines (50 in each file, 14 REINVENT in each) |
| **Brand names** | Patent-style text: BASE-v6 §7, EMBODIMENT-USES, lawyer-package claims, main-PDF text | Regex scan for the tentative brand names and common company/product names |
| **"Needs lab proof" list** | 46 lab-only items in `system_check_v6.json` and BASE-v6 | Read for neutral wording; no promotional words found |

### 1.1 Math second-way spot checks (all pass)
- **Derate.** 13,623.8 × 0.97 = 13,215.1 TB/s and 13,025.3 × 0.97 = 12,634.5 TB/s. Rack TB/s per kW: 95.4 × 0.97 = 92.5 and 104.2 × 0.97 = 101.1.
- **× Vera Rubin NVL72 per kW** (reference 1,400 TB/s / 227 kW = 6.17). 92.5 / 6.17 = 15.0× and 101.1 / 6.17 = 16.4×.
- **Value-share margin.** Gen-2 best-in-slot: parity GM 70.7 % → COGS/price 0.293. At s = 10 %, factor 1 + 0.10 × 14 = 2.4, so GM 87.8 %. At s = 25 % (with GM_REF 74 %), factor 4.5, so GM 94.0 %. These match `cost_supply_v6.json`. The second-method GM deviation is 1.1e-16.
- **"$82–174M for a 1 MW rack".** $7.8–8.8M / 227 kW = $34.4–38.8k/kW, so 1 MW costs $34.4–38.8M. Multiplied by 2.4 → $82.5M and by 4.5 → $174.4M. ✓
- **Glass sensitivity is linear in glass cost, as it should be.** Gen-1 best cost index 47.07 → 65.88 → 84.69 (+18.81 per 0.3 step). Gen-2: 13.46 → 18.73 → 24.01 (+5.27 / +5.28).
- **kW-parity margin range.** The JSON spans 65.3–74.1 %, and the text says "about 65–74 %". ✓

---

## 2. Results of the reruns

| Item | Result |
|---|---|
| base-v6, all scripts and figures | **Exact reproduction: 0 numeric diffs in all 13 result files. `doc_tiers_cost_blocks.md` and all five figB PNGs are byte-identical.** One expected difference: `base_v6.py` alone omits `rack_optimal_build`, which `rack_builds_v6.py` adds afterwards. |
| gpu-v5 | **Exact (0 diffs)** when run as `gpu_v5.py` then `recheck_v5.py`. Running `gpu_v5.py` alone gives 77 diffs, which is expected because `recheck_v5.py` post-processes the file. |
| ceiling-v4 `line_max_v4` | **Exact.** |
| ceiling-v4 `ceiling_v4` / `rack_v4` | **Do NOT reproduce. See finding F1.** |
| Top-50 chart | Byte-identical on rerun; 50 rows, 14 hatched [R] bars. |
| Tiers at glass 1.0 and 1.3 per mm² | **Tier make-up unchanged** (see §3.1). |

---

## 3. Issues found and fixed (this pass; backups made before each edit)

| # | Where | Issue | Fix |
|---|---|---|---|
| 1 | base-v6 `tiers_v6.py` | The tie-break chose the rx latch over the hub latch on rounding noise | Coarser rounding and hub preference on ties. Added a 1-point droop guard band above the cheapest tier, which only the hub passes (1.5 % vs 3.0 %). Labelled an implementation option. |
| 2 | base-v6 `tiers_v6.py` | The second-method rack check compared floored values (floor artefact) | Compares unfloored values now. Max deviation 0.42 %; package 9.9e-6. |
| 3 | base-v6 figB5 | Stale chart with missing categories | Regenerated after the final tiers run, with order-fail, low-yield and droop-at-limit categories. |
| 4 | base-v6 doc generator | `|` characters inside table cells | Replaced. |
| 5 | BASE-v6.md §6 | "EcoLaser … not verified this pass" was out of date | Now cites EcoLaser (ISLPED 2014, doi 10.1145/2627369.2627620) from the searches file. Added US4497068A, US4236256A and US7787719B1. |
| 6 | BASE-v6.md §6/§7 | Prior-art narrowing was not folded in | Added the five not-found combinations (§6) and a counsel note on narrowing (§7), including the "light off while the latch holds an unchanged value" wording that separates G3 from the transition-only art. |
| 7 | BASE-v6.md tariffs | The China Section 301 rate was marked "not re-verified" | Now 50 % from 1 Jan 2025 (secondary legal summaries; counsel to confirm), plus the stacked 90 FR 60848 action at 0 %, rising on 23 Jun 2027 to an unannounced rate. Also notes that `cost_supply_v6.py` has no duty term and nothing is made in China. |
| 8 | BASE-v6.md allied table | The research file lists Singapore as friendly, which conflicts with the 16 Nov 2026 BIS IFR | Conflict note added. BASE-v6 treats Singapore as licence-required. The research file was not edited. |
| 9 | BASE-v6.md summary table | 13.6–16.9× (no derate) could be confused with the tier figures 3.2–15.0× (derated) | Clarifying note added. |
| 10 | MASTER-IMPROVE-LIST.md use 4 | "3.2–16.4× across the base-v6 tiers" was wrong: the tiers span 3.2–15.0×, and 16.4× is the 12-site rack-best build | Corrected. An earlier "2.6×" figure with no source had already been corrected. |
| 11 | EMBODIMENT-USES.md filing index | Use 20 had dropped out of the plant list | Restored as "optional dependent only". |
| 12 | top-50 chart | Labels were clipped | Fixed with `subplots_adjust(left=0.52)`; checked by cropping the image. |
| 13 | Improve list | 5:11 PM decisions not yet applied | Applied as follows: use 32 general military (rugged, vehicle, shipboard, airborne, unmanned; no named platforms or weapons); use 50 short orbital version; consumer uses 29, 38, 39 and C1–C4 in the chip filing; use 7 split, with the reactor material in its own filing. |
| 14 | Improve list (7:09 PM) | IMPROVE / REINVENT path missing | Each of the 50 uses and the below-the-cut rows now has a path and a reason. **REINVENT (14):** 2, 3, 4, 8, 22, 24, 35, 36, 37, 42, 43, 44, 47, 50. The CPU (use 8) was upgraded to a REINVENT candidate rather than duplicated. A generic CPU paragraph was added to EMBODIMENT-USES, and the chart marks REINVENT bars [R]. |

### 3.1 The 6:46 PM answers applied to BASE-v6.md
- **Cheapest tier offers BOTH latch versions.**
  - Gen-1: rx 255.6 TB/s package, 21.02 rack TB/s per kW, cost index 56.38; hub 56.94, yield 85.6 %.
  - Gen-2: rx 803.6, 45.44; hub 45.39, cost 18.12.
- **Three pricing models are planned, with one picked per buyer:** (1) kW parity, about 65–74 % GM; (2) value share with s = 10–25 % (A), about 77–94 % GM, treated as a ceiling; (3) licence only at a 2–5 % royalty (A).
- **Glass at 1.0 and 1.3 per mm² (vs 0.7): the tiers do not change.**
  - Cheapest: B0opt / lane+tile / rx (hub also offered) / shelf / package-only / L1, 18 months.
  - In-between: B0opt / lane+tile / hub / tray+backup / fibre / L3, 21 months.
  - Best: B2 / lane+tile / hub / tray+backup / fibre / L3, 30 months.
  - Ranking uses TB/s, TB/s per kW and months, with cost only as a tie-break.
  - What does change: best-in-slot loses its cost-per-TB/s lead at glass ≥ 1.0 (Gen-1 +14 %, Gen-2 +2 % vs in-between; +47 % / +31 % at 1.3). It is still the lowest COGS per TB/s in Gen-2 T4 Best racks: $109–114 at 0.7, $119–124 at 1.0, $128–134 at 1.3.
  - Gen-2 T4 Best kW-parity margin: 70.7–72.8 % at 0.7, 68.1–70.4 % at 1.0, 65.5–67.9 % at 1.3.

---

## 4. Findings in files I was told not to edit (listed only, NOT changed)

**F1. ceiling-v4 saved results predate the 15:31 Monte-Carlo step-down fix.**
- `results/ceiling_v4.json` was written at 15:28. The current `ceiling_v4.py`, with the 15:31 fix, reproduces Gen-1 exactly but gives different Gen-2 results.
- Gen-2 ceiling:
  - C 7,810.0 → 8,611.8 TB/s; M 10,137.6 → 11,174.4; P 13,025.3 → 14,352.4.
  - Knobs change: λ 64 → 128, rows 4 → 3, margin 0.15 → 0.10.
- Gen-2 near-term P: 5,107.2 → 6,412.8.
- `rack_v4.json` differs by up to 4.6 % (84 cells). The saved file is pre-fix code plus the `fix_rack_none` patch for None cells.
- `line_max_v4.json` reproduces exactly. I found no randomness in the code.
- **Effect:** the saved numbers are the more conservative set. gpu-v5 and base-v6 are built on that saved chain and reproduce exactly from it, so nothing downstream is internally inconsistent. But CEILING-v4.md (for example the Gen-2 Commercial 7,810 and Military 10,138) and everything downstream would move if ceiling-v4 were re-run.
- **Recommendation:** in the fresh sim pass, re-run ceiling-v4 → gpu-v5 → base-v6 as one chain with the current code. project decides (§6).

**F2. Different reference racks.**
- ceiling-v4 / gpu-v5 compare against the earlier NVL72 (576 TB/s at 132 kW).
- base-v6 compares against Vera Rubin NVL72 (1,400 TB/s HBM4, 227 kW).
- Each "× NVL72" figure must be quoted with its reference. The improve list quotes base-v6 (Vera Rubin) figures.

**F3. The main PDF (CONCEPT-PRISM-OPTICAL-STACK.pdf, 14:43) predates ceiling-v4, gpu-v5 and base-v6.**
- Its numbers are superseded by the later files, and it does not yet carry the prior-art narrowing in BASE-v6 §7.
- No tentative brand names were found in its text.
- Not re-audited line by line this pass.

**F4. research/MARKET-SUPPLY-2026-11-16.md** lists Singapore as friendly assembly, which conflicts with the 16 Nov 2026 BIS IFR. Its 50 % Section 301 figure is from secondary summaries. This is for the research owner to update.

**F5. searches/PRIOR-ART** cites US4497068A (Eaton) as G-7. `CHECK-2026-11-16.md` and the lawyer package also cite US4236256A (Bell Labs). Both are transition-based. Counsel should see both. MEMSYS 2019 (Werner et al.) has still been read only as an abstract and intro. US12019354B2 has not been opened.

**F6. Older charts.** `improve-list/top10-money-potential.png` (16:55) and `top20-money-potential.png` (17:07) predate the 5:11 PM decisions and the REINVENT marks. `top50-money-potential.png` is the current chart. The older ones were kept, not deleted.

**F7. Brand names in non-patent text.** Company and product names (for example as prior-art references, reference racks or suppliers) appear in BASE-v6 §1.2, §6 and the supply sections, in the lawyer-package prior-art maps and in GPU-v5.md. That is normal for prior-art and market text. **BASE-v6 §7 claim text, EMBODIMENT-USES and the lawyer-package claim files contain none.** In BASE-v6.md, the tentative product and company brand names appear only in its two "reference only, never in patent text" notes.

---

## 5. Open items
1. ceiling-v4 chain re-run with the current code (F1), and then gpu-v5 and base-v6 re-run on top of it.
2. The large silicon interposer (B1) yield is still open (about 13 % raw, estimate). It stays claim breadth only.
3. 46 lab-only items (`system_check_v6.json`): ring and comb drift, droop on activity steps, coupling coefficients, path-select extinction, demux isolation, tray-laser isolator, and others. Bench steps 1–3 from gpu-v5 come first.
4. **CPU (use 8, REINVENT).** The gain of about 9–28 % less energy for the same work is an estimate from published data-movement shares and is not simulated. It needs its own sim.
5. The Section 301 50 % rate and the 2027 rate need confirmation from the FR/HTSUS. Export-control questions for counsel: License Exception HBM eligibility, deemed export before any licensing talk, and licensing for Singapore and Malaysia.
6. Searches still needed: a professional prior-art search, full MEMSYS 2019, US12019354B2, and generic data-centre storage and grid art for J2 level L2.
7. The value-share upper end ($82–174M per 1 MW rack) is untested buyer behaviour.
8. Assumptions: subsystem share 20 % of rack COGS; capacity allocation of glass 5–10 % of 12,000 m²/yr and packaging 1–3 % of 130k wafers/month; ramp 6–12 months; royalty 2–5 %.

---

## 6. Needs the decision
1. Whether to re-run the ceiling-v4 chain with the current code (F1). The numbers would move: Gen-2 ceiling about +10 % (C +10.3 %, M +10.2 %, P +10.2 %), Gen-2 near-term P +25.6 % (5,107.2 → 6,412.8), and rack cells up to 4.6 %. The alternative is to keep the saved, conservative chain and note it.
2. Confirm the pricing model per buyer type (kW parity / value share / licence only), and the assumed 20 % subsystem share and capacity allocations.
3. Return packs are left out of the short NP-5 (orbital, use 50) version; they stay in the NP-5 draft text. Please confirm.
4. Top-50 ordering. Within the same money band, rank order does not strictly follow the composite score (for example rank 8 = use 36 comes after ranks 5–7 = use 24). Keep the current order, or re-sort?
5. Confirm the 14 REINVENT picks (most solo-feasible: 24, 4, 3) and the CPU as a chip-provisional embodiment.
6. Approve or skip a CPU sim before the drawings.
7. For counsel when project chooses (nothing sent): the narrowing note in BASE-v6 §7, the transition-art distinction, export-control items and the separate reactor filing.

---

## 7. Readiness
- **Fresh sim pass: READY.**
  - base-v6 and gpu-v5 reproduce exactly from their inputs.
  - All BASE-v6 table numbers trace to results.
  - Recommended order: (1) re-run ceiling-v4 with the current code, if project agrees; (2) gpu_v5 then recheck_v5; (3) base_v6 pref plus all variants, then rack_builds → interference → system_check → check_choices → tiers (glass 0.7/1.0/1.3) → cost ×3 → doc_tables → write_tiers_doc → figs; (4) JSON-diff against this snapshot and update the docs from the generated blocks.
  - Optional: a CPU sim.
- **Drawings: READY to start from base-v6.**
  - Every embodiment is listed in §7: G4 a–c, G5 a–c, G6 a–c, H1/H1-alt, I2 a–c, J2 L1–L3, T1–T4, the 16- and 12-site builds, the organic substrate with glass strips, and the military variants (general only).
  - Plus improve-list C1–C4 and the CPU paragraph.
  - Use only descriptive labels in drawings, with no brand names.
  - If ceiling-v4 is re-run, drawing numbers that cite Gen-2 ceiling and rack figures should wait for that run.

## 8. Files changed this pass (backups first)
- `prism-concept/base-v6/BASE-v6.md`. Backups in `base-v6/_backups/`: pre-646answers, pre-recheckfold-20261116-192957, pre-derate-note.
- `prism-concept/base-v6/sims/tiers_v6.py`, `cost_supply_v6.py`, `write_tiers_doc_v6.py`, `figs_v6.py`; `results/*`; `figs/figB5`.
- `improve-list/MASTER-IMPROVE-LIST.md`, `EMBODIMENT-USES.md`, `top50-money-potential.png`, `make_top50_chart.py` (new). Backups in `improve-list/backups/`: pre-recheck, pre-reinvent, pre-finalcheck.
- This file.
- Not changed: main PDF, ceiling-v4, gpu-v5, lawyer-package, research/, searches/.
