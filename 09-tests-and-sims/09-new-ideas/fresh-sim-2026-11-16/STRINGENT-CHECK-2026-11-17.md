# Stringent all-round check — 17 Nov 2026, about 10:04– (America/Los_Angeles)

**Trigger.** project, (verbatim, already in the idea log): “…”

**Scope.** (1) Dependent width ladder starts at a single optical lane (1 to 16,384 bits) as *the* decision; 1,080 / 800 / 300 stay named; 1–64 supported with per-lane TB/s and a use case each; single-lane enablement written; 64–16,384 kept as a narrower fallback. (2) All-round formal, numeric, fee, inventorship, completeness, drawings, export/nuclear, and sim checks before the owner answers the five remaining inventorship problems. Second independent method used wherever it was already available or cheap to add. Existing 4:38 AM `final_checks_2026_11_17.py` results were reused for unchanged model math and then re-run (fixed inputs, no seed change). Work-copy `base_v6.py` was not edited. **Nothing was filed, sent, published, bought, paid, or downloaded.** counsel booking stays paused.

**Verdict: PASS on paper**, with open items that cannot be closed on paper (lab proofs, professional prior-art search, formal 1.84 measurement, the answers to the five inventorship problems, counsel enablement questions already flagged). **No remaining paper FAIL.**

| Roll-up | Count |
|---|---:|
| Check items scored below | **52** |
| PASS | **42** |
| INFO / known residual (documented, not a new error) | **10** |
| FAIL | **0** |
| Paper fixes applied this pass | **11** |

---

## 1. Single-lane width result (the 10:04 AM decision)

**Independent claim 13 stays floorless** (stacked dies, light input, vertical channel, path selector, HoldGate storage — no numeric bus-width floor). That is consistent with a one-lane tower.

**Live dependents:**

| Claim | Text (live) |
|---|---|
| 48 (from 13) | Data width of **at least one optical lane**, or **1 bit to 16,384 bits**, inclusive. |
| 49 (from 48) | **1,080 bits, 800 bits, or 300 bits** (the named examples). |
| 50 (from 48) | **1, 2, 4, 8, 16, 32, or 64 bits.** |
| 51 (from 48) | Commercial 2,000–3,000 family, plus mid named widths (128 / 256 / 512 / 800 / 1,024 / 1,080). |
| 52 (from 13, not 48) | Narrower fallback: **64 bits to 16,384 bits**, or the upper named family (2,048 / 4,096 / 8,192 / 12,288 / 16,384). |

**Single-lane enablement (spec support, not a new physics claim).** One light path — one serial lane, or one-bit parallel width — enters a path selector (prism or other turning element). TwinPath directs a first value onto a shorter-delay path and a second value onto a longer-delay path (extra delay may be folds or bounces, already in claim 30). HoldGate holds the last value; the source is gated so light is emitted or passed only when the bit changes. No additional parallel lanes are required. Claims 1–12 can carry a single lane without a tower.

**Interface arithmetic** (same method as audit check 1: bits × Gb/s ÷ 8 = GB/s; ÷ 1,000 = decimal TB/s). Second method: every row in `results/width_low_ladder.json` was re-derived in a standalone script this pass (23 rows, 0 mismatches).

| Width (bits) | Whose number | 8 Gb/s | 18 Gb/s | 25 Gb/s | 32 Gb/s | Use (planning label, not a proven SKU) |
|---:|---|---:|---:|---:|---:|---|
| 1 | the 10:04 AM decision | 0.001 | 0.00225 | 0.003125 | 0.004 | Single serial or one-bit path; retrofit lane; tiniest IoT / sensor link |
| 2 | implementation-option fill | 0.002 | 0.0045 | 0.00625 | 0.008 | Dual-lane retrofit or 2-bit bus |
| 4 | implementation-option fill | 0.004 | 0.009 | 0.0125 | 0.016 | Nibble-wide / 4-lane small MCU or sensor |
| 8 | implementation-option fill | 0.008 | 0.018 | 0.025 | 0.032 | Byte-wide IoT or narrow interface |
| 16 | implementation-option fill | 0.016 | 0.036 | 0.05 | 0.064 | Small MCU / edge-sensor 16-bit or 16-lane link |
| 32 | implementation-option fill | 0.032 | 0.072 | 0.1 | 0.128 | 32-bit-class small processor or edge link |
| 64 | fallback start + fill | 0.064 | 0.144 | 0.2 | 0.256 | Narrow bus or small retrofit group |

1,080 / 800 / 300 remain named. 1,024 remains the already-modelled small-stack width.

**Sell / license count.** The 9:48 AM low-width bucket was 9 names (1-lane, 64, 128, 256, 300, 512, 800, 1,024, 1,080). This pass adds the five 10:04 first-class fills **2 / 4 / 8 / 16 / 32**. Live totals: **178** distinct base offerings (164 + 14); physical 174; 174 × 3 fulfillment = 522; IP 4 × 3 = 12; 8 NDA packages (not ×3); **geo-applied 542**. Filing remains a 3-step sequence, not a product. The 279,450-style cross-product is still not the catalogue.

---

## 2. Check register (PASS / FAIL / INFO)

### A. Claims 1–100 — 112(a) / 112(b) / formal

| # | Item | Status | Notes |
|---|---|---|---|
| A1 | Numbering 1–100, no gaps, no extras | **PASS** | Parsed from `claims/CLAIMS-DRAFT-v1.md`. |
| A2 | Independents 1–14 marked; 86 dependents; 96–100 manufacturing / replacement methods | **PASS** | 96, 99, and 100 are independent-form methods that depend from a product claim for antecedent; fee notes already cost both 14 and 17 independents. |
| A3 | Every dependent refers only to an earlier, existing claim | **PASS** | Automated walk of “of claim N”. |
| A4 | No multiple-dependent claims (no 1.16(j) $185) | **PASS** | A first-pass script flagged claim 100; that hit was the footer phrase “depend from claim 13 or 14,” not claim language. Manual review: no multiple dependent in claims 1–100. |
| A5 | Antecedent basis for key terms (gate, path selector, activity signal, memory tower, light source, storage element, first/second optical path) | **PASS** | Script flags on 61, 75, and 100 were false positives: “the memory towers” is introduced in claims 14 and 58 (“one or more memory towers” / “1 to 48 memory towers”); claim 100’s “activity signal” hit was footnote text. Counsel should still walk every claim (already noted in CLAIMS-NOTES). |
| A6 | Units and term consistency (Gb/s, µm, bits, TB/s not used as a claim unit) | **PASS** | No GHz/Gb/s or um/µm mix in the live claims. |
| A7 | Claim 13 floorless (no numeric bit-width floor) | **PASS** | Consistent with a single-lane tower. |
| A8 | Claims 48–52 match the 10:04 direction | **PASS** | See §1. |
| A9 | 112(a) written description / enablement for the single-lane floor | **PASS** | Enablement paragraph now in `WIDTH-LOW-LADDER.md` and the width JSON. One lane practicing HoldGate, TwinPath, and a prism/path selector is a worked embodiment of methods already in claims 1–14. |
| A10 | 112(a) enablement, claim 35 (40–64 Gb/s) | **INFO** | Already flagged in the claim / notes. Not closable on paper without a lab or a tighter bound. Not silently rewritten. |
| A11 | 112(a) enablement, claim 56 (hollow coolant-carrying core, as written) | **INFO** | Hollow *shape* is the; coolant-in-core is review’s and still needs invention-level enablement. Already flagged. Not silently rewritten. |
| A12 | 112(b) definiteness — known residual ranges and “or both” constructions | **INFO** | No new indefiniteness found. Residual counsel questions (range endpoints, “or both”) stay as previously noted. |
| A13 | Stale “78 total claims” fee typo | **PASS** | Live header states 14 independent / 100 total. Footer “or 78 if a tighter manufacturing set is kept” is an optional recast, not a count of this draft. |
| A14 | Nuclear / reactor subject matter excluded from this draft | **PASS** | Header exclusion present. |

### B. Numbers re-derived from sims / JSON (two methods where possible)

| # | Item | Status | Notes |
|---|---|---|---|
| B1 | Width table 1–16,384 (23 rows) vs bits × Gb/s ÷ 8 ÷ 1,000 | **PASS** | Independent script; 0 mismatches. 1 bit @ 8 Gb/s = 0.001 TB/s; 1,080 @ 8 Gb/s = 1.080 TB/s. |
| B2 | Headline Gen-2 Best T4 × Vera Rubin: P 16.8, M 15.7, C 13.2 | **PASS** | Method 1: re-run of `sims/final_checks_2026_11_17.py`. Method 2: hand formula from `cmp_rack_x.json` — 7 × 14,597.7 / 1,000 × (1+0.0133) ÷ (1,400/227) = 16.7887 → **16.8**. Same for M 15.7 and C 13.2. |
| B3 | Other final-checks math (yardstick 6.17, T3/T4 areas, Rayleigh 5.00 µm, ~160 L/min, package C ≤ M ≤ P, 16.8× count = 28) | **PASS** | Reused and re-run; see §7. |
| B4 | USPTO micro fees: 14/100 = **$4,920**; 17/100 = **$5,280** | **PASS** | Method 1: $400 + 11×$120 + 80×$40 = $4,920; $400 + 14×$120 + 80×$40 = $5,280. Method 2: matches `FINANCIALS.md` §2.1 / P1 and `CLAIMS-NOTES.md` §8, taken from the stored USPTO schedule opened 17 Nov 2026 (“Effective January 19, 2025, Last revised November 1, 2026”). No new download. |
| B5 | Provisional $65; electronic utility $400; 1.16(h) $120; 1.16(i) $40; issue $258; Track One 1.17(c) $903; 1.16(j) $185 unused | **PASS** | Re-read against the stored table in FINANCIALS. |
| B6 | Live catalogue 178 / 542 | **PASS** | 164 + 14 = 178; 178 − 4 = 174; 174 × 3 = 522; 4 × 3 = 12; 522 + 12 + 8 = 542. |
| B7 | `final_checks` catalogue still verifies the original 164 arithmetic | **INFO** | That 4:38 AM checker was not rewritten to 178. The 164 bucket remains correct; the +14 low-width extension lives in ladder / market-map §12. |

### C. Inventorship a / b / c (recheck, no answers invented)

The 9:58 AM full-text pass (`project-WORDS-FULLTEXT-CHECK.txt`, snippet files, idea log, read-only original-6) is still valid for claims 1–100. This pass re-checked that the five remaining problems were not quietly reclassified, and recorded the 10:04 width decision.

| # | Item | Status | Notes |
|---|---|---|---|
| C1 | Claim 20 remains **(a)** (hold-so-the-laser-need-not-keep-firing); problem #1 stays retired | **PASS** | Not reopened. Photocurrent wording is still not in the words. |
| C2 | Claims 26, 30, 89 remain **(a)** | **PASS** | Faster short-path firing; bounce/folds delay; battery or storage device “like on the HBM chips.” |
| C3 | Claim 56: hollow shape **(a)**; coolant-in-core review’s; claim as written **(b)** | **PASS** | Unchanged. |
| C4 | Claims 21, 25, 32, 63 remain **(c)** | **PASS** | One-window-early rule only; SOA/MEMS shutter; polarization path selector; 20–40 µm bounds. Timing alignment on claim 21 is already the. No hints added. |
| C5 | Single-lane / 1-bit floor is now **(a)** as the 10:04 AM decision | **PASS** | Previously a technically justified minimum / implementation option under the 9:48 AM “as low as needed” direction. 2 / 4 / 8 / 16 / 32 remain implementation-option fills under that direction. |
| C6 | Five inventorship problems still for the owner, unanswered | **INFO** | (1) claim 21 one-window-early; (2) claim 25 SOA/MEMS shutter; (3) claim 32 polarization; (4) claim 63 20–40 µm; (5) claim 56 coolant *use* of the hollow only. This check does not answer them. Joint vs sole on (b) is for counsel. |
| C7 | Original-6 read-only: no chip-element conception found | **PASS** | Reused 9:50/9:58 finding. Keyword hits are different inventions. Drafts marked not filed; not edited. Whether any draft was shared remains for the owner and counsel. |

### D. Completeness — standing rules mapped to claims, spec, or market docs

| # | Standing rule | Where it already lived | Gap this pass? | Status |
|---|---|---|---|---|
| D1 | C / M / P, Commercial < Military < Private | Claim 93; PRODUCT-LADDER; package C ≤ M ≤ P check | No | **PASS** |
| D2 | US-only / US+allies / global (sourcing, plants, licence territory, filing, sales) | Ladder / market-map §12; D5; export carve-out | No (counts updated only for width) | **PASS** |
| D3 | Cost-capped and abundant materials | MARKET-MAP materials rows; ladder / s18 | No | **PASS** |
| D4 | Higher, lower, and fallback versions | Claims 51–52, F1–F20 notes, product versions | No | **PASS** |
| D5 | Environments | Claims 81 (vacuum / space), ENV report, market space row | No | **PASS** |
| D6 | Shapes (including hollow) | Claim 56 shape; shapes report | No | **PASS** |
| D7 | Acoustic | Claim 68 (acoustically / ultrasonically assisted two-phase) | No | **PASS** |
| D8 | Vacuum (optical face and enclosure) | Claims 39 and 81 | No | **PASS** |
| D9 | Radiator (latch-driven / sunshade / cover) | Claims 86, 87, 92; market space radiator | No | **PASS** |
| D10 | Factory sell / license and F1–F5 | Bundles 0b; ladder §12; claims 96–100 teaching-level | No | **PASS** |
| D11 | Trade secrets under NDA (8 packages; TS6 US-only) | MARKET-MAP / ladder §12 | No | **PASS** |
| D12 | Nuclear kept separate | Claims header; reactor-and-portfolio pointer; drawings “not in this set” | No | **PASS** |
| D13 | Product ladder + exclusive / non-exclusive menus | PRODUCT-LADDER; MARKET-MAP §11 | No | **PASS** |
| D14 | 1,080 → 1-lane floors | Was incomplete: numeric dependent still started at 64 | **Fixed:** claim 48 is 1–16,384; claim 52 is the 64–16,384 fallback; enablement and 1–64 table written | **PASS** (after fix) |
| D15 | Exclusive / non-exclusive licence menu | MARKET-MAP §11 / decisions §C | No | **PASS** |
| D16 | Laptop / workstation outlets (120 V, 240 V dryer, USB-C / barrel; C then M then P) | Already in PRODUCT-LADDER and T2 screens; **silent in MARKET-MAP** | **Fixed:** pointer added in MARKET-MAP §12. Not silently added as a claim limitation (these are product hook-ups, some still unpicked) | **PASS** (after fix) |

Open product choices still unpicked (named GPU, fabric keep/shrink/drop as a single pick, G2 < 2,048-bit preferred SKU, 1,440 W-cap 1-tower named SKU, T2 hook-up) were **not** decided.

### E. Drawings — 37 CFR 1.84 and reference numerals

| # | Item | Status | Notes |
|---|---|---|---|
| E1 | Text/number consistency vs spec (`CONSISTENCY-repository-notes`) | **PASS** | Re-confirmed by the final-checks drawings group. |
| E2 | No headlines, recipes, or nuclear on sheet SVGs | **PASS** | Same re-run. |
| E3 | Formal 1.84 on a printed or 100% PDF page | **INFO** | Already residual: a registered draftsperson should still measure numeral cap height (≥ 3.2 mm), margins, and line weight. Not silently redesigned. Pro bono typically waives legal fees, not this drawing bill. |
| E4 | Residual leader / label notes (FIGS. 4, 12, 24, 27) | **INFO** | Documented in `drawings/VISUAL-QA.md`. Not new design choices. FIG. 27 remains the small-stack / width figure pointer for the low-width ladder. |

### F. Export-control and nuclear-separation flags

| # | Item | Status | Notes |
|---|---|---|---|
| F1 | Export-control flag still in live decisions / market / ladder | **PASS** | EAR, possible ITAR, Entity List, China / Russia and other restricted destinations, deemed exports, 37 CFR 5.11. “Global” is not a default grant to restricted parties. Claim breadth itself is fine; sales and licensing abroad still go through counsel. |
| F2 | Nuclear only as a pointer outside `reactor-and-portfolio/` | **PASS** | Re-confirmed by the final-checks nuclear group and the claims header. |

### G. Scripts and sims (fresh run, fixed seeds, diff against stored results)

| # | Item | Status | Notes |
|---|---|---|---|
| G1 | Re-run `sims/final_checks_2026_11_17.py` vs stored JSON | **PASS** | Stored: 22 PASS / 0 FAIL / 1 FLAG / 3 INFO. Re-run: **23 PASS / 0 FAIL / 0 FLAG / 3 INFO**. The only change: the log check for 2:42 / 4:06 / 4:07 AM directions is now PASS because those lines were logged in later morning passes. Headline and model numbers are unchanged. |
| G2 | Other ~48 sim scripts | **INFO** | Not blindly re-run onto live result JSON. Width work is documentation and interface arithmetic, not a model change. Work-copy `base_v6.py` (including `RACK_KW` / `rack`) was not edited. Fixed seeds stand. |
| G3 | Width JSON extended (added 2, 4, 8, 16, 32) | **PASS** | New rows only; existing 1 / 64 / mid / upper rows re-checked. |

---

## 3. Everything fixed this pass

1. Claims 48–52 rewritten for a 1–16,384 dependent floor, named 1–64, named 1,080 / 800 / 300, and a 64–16,384 fallback.
2. Claims-draft header stamped for the 10:04 AM decision (the 9:50 AM sentence no longer carries the later text anonymously).
3. `WIDTH-LOW-LADDER.md` and `results/width_low_ladder.json`: 1-lane is the decision; 1–64 table with TB/s and use cases; single-lane enablement paragraph; stale “64 to 16,384” live-dependent sentence corrected.
4. `claims/CLAIMS-NOTES.md` G2 mapping, G2 row, and Q1 synced.
5. `DECISIONS-ROUND-2026-11-17.md` §D2 claims paragraph and heading synced; export-control note left in place.
6. `PRODUCT-LADDER.md` §12: low-width bucket 9 → 14; catalogue **173 → 178**, geo-applied **527 → 542**.
7. `MARKET-MAP.md` §12: same count update; leftover “527 × 6” phrase corrected; **outlet pointer** added (120 V, 240 V dryer, USB-C / barrel).
8. `RECHECK-2026-11-17.md`: 10:04 AM addendum (historical 9:48 findings left as a record).
9. Final-checks log FLAG resolved on re-run (no model edit).
10. Claims-audit false positives documented so they are not treated as 1.16(j) or antecedent FAILs.
11. This file written.

---

## 4. Not fixable on paper (still open)

- Lab proofs (`LAB-PROOF-LIST.md` items 1–92) and any prototype or demo quote.
- A professional prior-art search.
- Formal 37 CFR 1.84 measurement by a draftsperson on a printed or 100% PDF page; residual leader notes on FIGS. 4, 12, 24, 27.
- The answers to the five remaining inventorship problems, and counsel’s joint-vs-sole call on (b) items.
- Claim 35 (40–64 Gb/s) and claim 56 (coolant-in-core as written) enablement questions.
- Micro-entity eligibility facts under 37 CFR 1.29 (counsel confirms before any fee is paid).
- Whether any original-6 draft was shared off the box.
- Open product choices listed above, and the D1 / D4 fee and manufacturing options (not chosen).
- Disability-claim flag in the private licensing notes (ask David Shore, and SSA if needed, before any sale or exclusive-licence money) — a flag only, not benefits advice.

---

## 5. Root causes and prevention

| Root cause | What it led to | Prevention |
|---|---|---|
| “As low as needed” (9:48 AM) was applied as a *recitation* of “at least one optical lane” while the *numeric* dependent range still started at 64 | The 10:04 AM “not just 64” direction was needed to make 1–16,384 the live numeric range | When the owner sets a floor, write the numeric range from the same minimum the same day; grep stale “64 to 16,384” (and old catalogue totals) after the change |
| Low-width catalogue listed 9 names and omitted the 2 / 4 / 8 / 16 / 32 fills once 1–64 became a first-class family | 173 / 527 would have been short | Recount the named-width bucket whenever the dependent list grows; keep the 164 checker as a historical bucket and state the live total beside it |
| Idea-log-only inventorship (fixed at 9:36 / 9:58) | Earlier (c) misclass of claim 20 | Keep using chat extracts + full text + read-only original-6; do not reclassify (c) items without the words |
| Automated antecedent / multiple-dependent scans hitting footnotes | False FAIL on claim 100 | Parse claim body only, then a manual pass on any FAIL; do not “fix” claim text for a footnote hit |

---

## 6. Inventorship changes this pass

**None to the five remaining problems, and no change to claims 20 / 26 / 30 / 56 / 89.** The only addition: the **single-light-lane / 1-bit dependent floor is now (a)**, because the owner directed it. 2 / 4 / 8 / 16 / 32 stay implementation-option fills.

---

## 7. Sim re-run detail

Stored `results/final_checks_2026_11_17.json` (copied to `/tmp/final_checks_2026_11_17.json.stored` before the run) was 22 PASS / 0 FAIL / 1 FLAG / 3 INFO. Fresh run, same script, same JSON inputs: 23 PASS / 0 FAIL / 0 FLAG / 3 INFO. Live results file now holds the re-run (status-only change on the already-logged 2:42 / 4:06 / 4:07 check). No other result JSON was overwritten.

---

## 8. Files and snapshot

Pre-backup stamp (before this pass’s edits): `20261117-100501`.

Files written or updated: this file; `WIDTH-LOW-LADDER.md`; `results/width_low_ladder.json`; `results/stringent_claims_audit.json`; `results/final_checks_2026_11_17.json` (re-run); `claims/CLAIMS-DRAFT-v1.md`; `claims/CLAIMS-NOTES.md`; `DECISIONS-ROUND-2026-11-17.md`; `PRODUCT-LADDER.md`; `MARKET-MAP.md`; `RECHECK-2026-11-17.md`; `CORRECTIONS-LOG.md` row 33; `BULLETPROOF-AUDIT.md` row 81.

Post-pass snapshot: `FRESH-SIM-stringent-20261117-101101.tgz`, with sidecar `FRESH-SIM-stringent-20261117-101101.tgz.sha256` (canonical hash of the tarball). Pre-backup: `*pre-stringent-20261117-100501`.

Nothing filed, sent, or paid.
