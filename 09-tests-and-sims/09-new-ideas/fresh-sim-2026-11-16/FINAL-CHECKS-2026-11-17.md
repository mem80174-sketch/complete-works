# Final checks — 17 Nov 2026, 4:38– (America/Los_Angeles)

PRIVATE. Independent recheck of key math, physics, units, sizes and fits across the report, ladder, drawings and index. Headline numbers were **re-derived from saved JSON**, not copied from prose. Not legal advice. **Nothing was filed, sent or published.** No claims were written. Work-copy `base_v6.py` was not edited.

Backup first:. Checker: `sims/final_checks_2026_11_17.py` → `results/final_checks_2026_11_17.json`.

**Result:** 22 PASS, 0 FAIL, 1 FLAG (decisions-log gap, now recorded without inventing verbatim), 3 INFO. Two documentation fixes were applied (no claim, inventorship, or model change).

---

## 1. Headline rack ×, re-derived

Yardstick: Vera Rubin NVL72 = 1,400 TB/s at 227 kW → **1,400 ÷ 227 = 6.167401 TB/s per kW**, reported as **6.17**. Saved in `cmp_perkw_tables.json` as `VR_per_kW = 6.167400881057269`.

Method (same as published P 16.8×): `pkgs × pkg_TBs / rack_kW × (1 + vent_frac) ÷ (1,400/227)`, rounded to one decimal. Vents from the saved Best-in-slot fraction **0.0133**. DERATE 0.97 is already inside the stored package wall / enclosure fit, not applied a second time to this ×.

| Line | Source row in `cmp_rack_x.json` | pkgs | pkg TB/s | rack kW | vent | Re-derived × | JSON | Prose | Status |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| Gen-2 Best T4 **P** (headline) | Gen-2\|Best\|T4 Hyperscale, Best-in-slot | 7 | 14,597.7 | 1,000 | 0.0133 | **16.8** | 16.8 | 16.8 | PASS |
| Gen-2 Best T4 **M** | same | 9 | 10,617.5 | 1,000 | 0.0133 | **15.7** | 15.7 | 15.7 (ladder §11) | PASS |
| Gen-2 Best T4 **C** | same | 11 | 7,312.4 | 1,000 | 0.0133 | **13.2** | 13.2 | 13.2 (ladder §11) | PASS |
| Gen-2 cheapest T4 P | Best T4, Cheapest/fastest | 6 | 8,887.2 | 1,000 | 0.01 | **8.7** | 8.7 | 8.7 | PASS |
| Gen-2 Best T3 P | Value T3, Best-in-slot | 15 | 1,233.6 | 227 | 0.0133 | **13.4** | 13.4 | 13.4 | PASS |
| Gen-2 Best T1 Edge P | Value T1, Best-in-slot | 1 | 53.6 | 1.8 | 0.0133 | **4.9** | 4.9 | 4.9 | PASS |

Worked example, headline P: 7 × 14,597.7 = 102,183.9 TB/s; ÷ 1,000 kW = 102.184 TB/s per kW; × 1.0133 = 103.543; ÷ (1,400/227) = **16.7887 → 16.8**.

All 36 `cmp_rack_x.json` rows have `P_x_match_published` true (or no published target). Gen-2 T2 at the cited 2.2 kW enclosure still fits **0 packages** (P needs 3.28 kW for one package).

Package TB/s is **C ≤ M ≤ P** on every modelled row (the line order). **INFO:** on two Gen-1 Value T1 Edge version rows, *rack* × inverts (In-between and Best-in-slot: C 1.8× with 2 packages vs M 1.2× / P 1.4× with 1 package) because more Commercial packages fit the 1.8 kW enclosure. That is packing, not a typo. A clarifying sentence was added next to the existing ladder §11 1 MW arithmetic.

---

## 2. Sizes, beams, flow

| Check | Re-derived | Status |
|---|---|---|
| T3 120 × 150 mm | 18,000 mm²; both sides fit today's announced EMIB-T 120 × 180 mm (21,600 mm²) | PASS |
| T4 150 × 180 mm | 27,000 mm²; exceeds 21,600; rotating does not help (150 > 120) | PASS |
| Glass panel 300 × 400 mm | 120,000 mm²; holds T4 (180 ≤ 400, 150 ≤ 300) | PASS |
| In-prism waist | zR = 87 µm, λ = 1.31 µm, n = 1.45 → w0 = sqrt(zR·λ/(π·n)) = **5.002 µm** (EXAMPLE 5.0 µm, FIG. 7 only) | PASS |
| Coupling mode 2.6 µm | Different interface (FIG. 8 only); taken from the saved 0.5 dB offset check, not mixed with 5.0 µm | PASS (as previously rechecked) |
| Coolant flow | Q = 111.36 kW, cp = 4,180 J/kg·K, ΔT = 10 K → 2.664 kg/s ≈ **159.8 L/min** (rounded 160) | PASS |

---

## 3. Catalogue count and projections

Sell/license offerings: 4 + 15 + 3 + 9 + 108 + 3 + 7 + 7 + 8 = **164**. Commercial packages 2 × 3 × 6 × 3 = 108. PASS.

Gen-2.5 P square is in `gen25_projection.json`: **15,814.7 TB/s**, rack estimate **21.4×**. PASS. It remains a projection, not a dated SKU.

---

## 4. Drawings vs spec

Every on-sheet EXAMPLE or RANGE in `drawings/CONSISTENCY-repository-notes` still has a specification source (120 × 150, 150 × 180, 300 × 400, 5.0 µm, 2.6 µm, 55 mm, 20–40 µm, 12–24). Consistency status **PASS**, 0 issues. Visual geometry is in `VISUAL-QA.md` (separate pass, 4:20–4:35 AM).

SVG text on FIG. 1–30 was scanned for 16.8×, recipes, bin maps, tooling secrets, and nuclear: **clean**. Limitation notes stay in the index/spec only, as required by the visual-QA pass.

---

## 5. Attribution and nuclear

Open product choices remain unpicked (named GPU; a single fabric keep/shrink/drop; a preferred width under 2,048 bits; a 1,440 W-cap 1-tower named SKU). the methods stay the; implementation options stay labelled as such in the index and this check.

Nuclear appears in the chip folder only as “not in this set / not drawn” or as a pointer to `reactor-and-portfolio/`. No reactor design is in the drawings or the 164 catalogue. PASS, consistent with the 2:35 AM direction and the 4:07 AM substance recorded today.

Trade-secret items (exact recipes, tool set-points, test-sorting thresholds, supplier setups, production tooling mm, field maps) are not on the sheets or in the drawn EXAMPLE dimensions. PASS, consistent with `TRADE-SECRET-vs-PATENT.md`.

---

## 6. Decisions log — FLAG, then recorded

The 4:38 AM task cited the set order as logged at 2:42 AM, and 4:06 AM / 4:07 AM directions on NDA-only trade secrets and a nuclear pointer. Those timestamps were **not in** `IDEA-PRISM-OPTICAL-STACK.md` when this check ran. **Verbatim quotes were not invented.** Substance-only entries were appended to the log (clearly marked as recorded at 4:38 AM from the continuation task). If the original wording is later recovered, it should replace those substance notes.

**INFO (not a fix):** audit row 67 is a dated 2:32/2:35 AM snapshot that still says T1/T2 were unmodelled. Rows 68+ and `cmp_rack_x.json` later filled T1 (1.8 kW) and T2 (2.2 kW). The historical row was left unchanged.

---

## 7. Fixes applied (no legal / claim / inventorship impact)

1. **`PRODUCT-LADDER.md` §32 example table** still said C and M rack × were “not modelled.” §11 and `cmp_rack_x.json` already had **13.2×** and **15.7×**. The example table now matches §11 (11 pkgs / 81.5 TB/s per kW, and 9 pkgs / 96.8). Model numbers were not changed.
2. **Ladder §3 small-device row** listed only the 143 W cap, while the summary, wins list and §12 count already included the **24.0 TB/s at 301 W** (300 W cap) variant. The detail row now shows both quoted figures (still “not rerun”).
3. **Packing-inversion sentence** added next to the existing §11 1 MW arithmetic.
4. **Decisions log:** substance of the 2:42 / 4:06 / 4:07 citations recorded without invented verbatim.

No model JSON, no claim file, and no work-copy `base_v6.py` were edited. G1–G16 remain flagged.

---

## 8. What this check does not close

- Formal 37 CFR 1.84 polish by a registered draftsperson (accepted as filing-prep; residuals in `VISUAL-QA.md`).
- Lawyer review of trade-secret vs patent gray items, and of G1–G16.
- T2-at-2.2 kW still fits 0 packages; hook-up screens exist and are not a picked SKU.
- Gen-3/4 mid/high C/M (except the already-filled projection rows) and site-level civil / launch costs remain not modelled.
- Open product questions listed in §5.

