# RESULTS —: picks PICK--1..5 registered; numeral sentences; eye check; bench plan; manifold models; real flow lengths with options; offering matrix; sealed review (counts only); provisional-now check; full run

Sat Nov 28, 2026 (America/Los_Angeles). **Nothing was filed, sent, paid or contacted.** PPA-21 stays HELD. All performance numbers are model-only with ASSUMED inputs (fin multipliers, pump classes C 2 / M 10 / P 50 kPa, header loss coefficients, 5 mm header floor, CV spreads).

## 0. What happened
-ged verbatim (backed up first; the placeholder untouched). Picks 1 to 5 registered (pick 2 held). Steps done in this order: eye check first (the numeral sentences need correct numerals), then 1, 3, 4, 2, 5, sealed review, provisional-now check, then the full run.
- Full run: **2,361 items, 5,571,960 ordered pairs both ways, 0 skipped, 0 missing**, 2,683 messages checked (mean coverage 0.982, 36 older flagged), new knobs 472, needs_sim **0**. Registry 651 sims (+13); tests **256/256** (244 + 12 new in); checksums 54/54 and 132/132 at start and end.

## 1. The picks, registered
| Pick | The words | Result |
|---|---|---|
| PICK--1 | "1 yes" | 123 numeral sentences (PPA-20C-N-SPEC-NUMERAL-SENTENCES) |
| PICK--2 |  | assembly drawings A-1..A-4 **HELD** until "get all ready to file" |
| PICK--3 | "3 yes and good idea" | bench plan with sample counts |
| PICK--4 | "4 yes" | manifold models for hybrid and all standard fins |
| PICK--5 | "5 yes please this seems cool" | one-page offering matrix PDF |

## 2. Eye check of the FS-A..G sheets (EYE-CHECK-LOG-, ERRATA-)
154 pages hash to 83 unique; two OCR passes plus 566 crops viewed by eye. Numerals corrected: FS-A 195 to 218, FS-B 12 to 13, FS-E 13 to 15, FS-G 25 to 28 (FS-F 236 to 260, mostly repeated sheets). G-04 9421 is 942. **FS-F repeats FS-A and other filings' sheets; only FIG 78 is its own.** PPA-20 rows seen on the sheets: 191 of 214 before, 206 after; still not on any sheet: FS-A 48, 55, 58, 60, 150, 180, 702 and FS-F 956.

## 3. Numeral sentences (pick 1)
123 FIG sentences (FS-A 62, B 3, C 10, D 3, E 4, F 1, G 6, PPA-15 34). **99 FS numerals still say "[name to confirm]"** (no table names them; most are FS-A FIG 26 to 56, numerals 500 to 828). Nothing invented.

## 4. Bench plan (pick 3, BENCH-TEST-PLAN-, no purchase)
15 tests (B1 to B12 kept, B13 matched product, B14 real flow length, B15 tier ladder). Sample counts by n = (z(0.975) + z(0.80))^2 CV^2 / window^2: window 10 %: n = 8 / 3 / 2 at CV 10 / 6 / 3 %; window 5 %: 32 / 12 / 3; window 20 %: 2. Units to build: **870 / 380 / 217** (worst / mid / best CV). Ready for a buyer or a free, trustworthy, secure tester; tester checklist and data sheet included; file the fin provisional (or sign an NDA) before anyone sees designs.

![bench](bench/chart-bench-units.png)

## 5. Manifold models (pick 4, manifold/MANIFOLD-MODELS-)
Header of full fin height, width 5 to 80 mm, U or Z, replacing the ASSUMED 0 / 10 / 20 % overhead. **720 standard modes:** q with header / ideal q (min / mean / max): C 0.790 / 0.870 / 0.904; M 0.801 / 0.877 / 0.906; P 0.709 / 0.858 / 0.908. Counting the header footprint too: mean 0.79 / 0.79 / 0.77. Optimum is at the 5 mm ASSUMED floor in 646 of 720 modes (10 mm in 74); U in 597, Z in 123. Worst-channel / mean flow at least 0.964. Wider blocks lose more (0.3 m water M falls from 1.92 to 1.41 MW/m2).
**Hybrid:** 0.554 / 0.704 / 0.894 of its own ideal at tier C. Against the best plain fin with the same header it is **0.84 (water), 0.88 (dielectric), 0.89 (oil) at 2 kPa, 100 mm**; gain only at about 0.5 to 1 kPa (water 1.11 at 0.5 kPa). **The hybrid gain at 2 kPa is withdrawn**; the hybrid stays an option mode, flagged.

![hist](manifold/chart-ratio-hist.png)
![hybrid](manifold/chart-hybrid-vs-head.png)

## 6. Real flow lengths with options (flowlen/FLOW-LENGTH-REPORT-, FLOW-LENGTH-BUILDS-.csv)
Four builds with real or option sizes: chip (63 mm CoolIT reference plate), tray (235 x 190 x 30 mm ToneCooling envelope), rack (450 mm 19 in opening), campus (ASSUMED). **576 option cells** (192 per tier), each with best shape, default shape, header width and arrangement. Heat per footprint falls with L (q longest / shortest at tier M: chip 0.64, tray 0.64, rack 0.64, campus 0.50). C < M < P kept in every cell.

![L](flowlen/chart-q-vs-L.png)

## 7. Where lower tiers equal or beat today's named products (ideal model, direction only)
Conductance per footprint, model / product: **tier C beats** the CoolIT reference plate (7.2x), Lytron CP20 (1.65x) and the tubed CP12G01 (6.8x); tier C is below the Lytron CP25 (0.71x) but M and P pass it (1.33x, 2.32x); all three tiers are below the Tuckerman and Pease 1981 sink (0.35 / 0.52 / 0.75) because it used 214 kPa. The size of the gap is **not** trusted (no spreader, interface, fouling); bench test B13 on equal terms first. Sources are in the flow-length report; no figure invented.

![comm](flowlen/chart-commercial.png)

## 8. Offering matrix (pick 5, matrix/OFFERING-MATRIX-.pdf, one page)
792 modes x 3 licences (sell / license / rent) = **2,376 offerings**; x 3 territories = 7,128 variants (territory is a variant); each matrix cell is 44 modes; plus 576 build option cells; no prices.

## 9. Sealed review (counts only; detail only in the sealed folder)
84 military and nuclear items reviewed internally. **A (public-equivalent twin can move out for filing): 28; B (keep sealed): 53; C (civilian nuclear, counsel first): 3.** Nuclear-flagged 12: A 1, B 8, C 3. Trade-secret pointers (34) stay secret, not classified. Possible 42 USC 2181(c) 180-day clock for the civilian site-level nuclear items (about May 16 to 18, 2027 if dated Nov 17 to 19, 2026; ASSUMED). Partner-for-each-secret idea logged as a strategy question for counsel.

![counts](chart-counts-only.png)

## 10. Provisional-now check (provisional/PROVISIONAL-NOW-CHECK-, recommendation only)
Ranked: **PN-1 PPA-19 v2** and **PN-2 PPA-20 build detail as one combined set** (20A 25 pp + 20B 10 pp + 20C 28 pp + addendum + sentences, about 72 sheets) are drafts ready for the review; **PN-3 fin block** and **PN-4 improvements to the filed 18** need the release from the PPA-21 hold (file PN-3 before any tester or buyer sees a design); PN-5 civilian twins not yet drafted; PN-6 civilian nuclear and PN-7 sealed and trade secrets wait for the lawyer. Fees: micro $65, small $130, undiscounted $325 each; no size fee under 100 sheets. Option sets to bolster claims: CLAIM-BOLSTERING-OPTION-SETS- (792 modes, 576 cells, 12 header variants, 15 tests; "first 18" covered by 20A + 20B + 20C).

## 11. Prior-art claim screen (free, claim by claim): PRIOR-ART-CLAIM-SCREEN-.md
New flags: US 8,474,516 (Mikros, header plus interdigitated channels, shown active to 2031), US 2024/0130077 A1 (3M, interleaved inlets and outlets), EP 3907584 A1 (Asetek, slots over fins chosen by simulation). The header idea is old art; the value is the option ladder.

## 12. Filing-update candidates: FILING-UPDATE-CANDIDATES-.md. Counsel list: counsel/COUNSEL-DEC7-QUESTIONS.md (section appended, backed up first).

## 13. New sealed choices (numbered; not the until picked): sealed/SEALED-.md (5; text not shown here)

## 14. What can still improve, and what is open
- Name the 99 unnamed FS numerals; the 8 numerals not on any sheet; FS-F's duplicate sheets (counsel).
- Bench tests B1 to B15 (a buyer or free secure tester); header K values and the 5 mm floor are ASSUMED (a branched manifold could remove the floor loss, choice 5).
- Product comparisons are ideal-model only; no claim until B13.
- Assembly drawings A-1..A-4 HELD; PPA-21 HELD; nothing filed. The decision on PN-1 and PN-2 (the entity certification and payment).
- Possible AEA 180-day clock for civilian nuclear items; counsel first.
- wording still missing from the log.

## 15. Counts and checksums
Items 2,361; pairs 5,571,960 (0 skipped); registry 651 sims (+13); tests 256/256; needs_sim 0; new keys 472, unserved 0; checksums 54/54 and 132/132 (start and end).
