# WHICH "B" IS WHICH, AND WHICH B ITEMS ARE IN WHICH DRAFT FILES 

**PRIVATE. Nothing is filed.** The question : "?" The letter B is used for four different things. The short answer is: **only PN-6 (the steam-riser retrofit, B1) is a B item that is filed as its own draft; the 53 category-B items are not in any draft; the bench tests are checks, not filings.**

## Summary table

| Which B | What it is | In a draft to be filed? | Where |
|---|---|---|---|
| (a) **B1 to B15 bench tests** | 15 physical tests of the fin block | **No: checks, not filings.** Three are quoted as "test required" in PN-3 text | PN-3 text mentions B1, B2, B11, B15; list in `run-pick5-/bench/BENCH-CHECKLIST-B1-B15-.pdf`; recorder in `bench/` |
| (b) **Category B, 53 sealed items** | sealed military and other items for the lawyer | **No, on purpose.** Sealed, named only, in no draft | `sealed/` (counts only); counsel first |
| (c) **CHOICE B1** (steam-riser retrofit) | world-scour List B seed 1; selected it | **Yes: new PN-6** | `b1/PN-6-STEAM-RISER-RETROFIT-PROVISIONAL-DRAFT-.pdf` |
| (c) **CHOICE B2** (recovered wind-blade fiber grading) | world-scour List B seed 2 | **No. Parked; do not file now.** | see section 3 |
| (d) **PPA-20B** | the second build-detail application (4 claims) | **Yes, already in the PN-2 combined set** | `ppa-20b-build-detail-draft/`; PN-2 set |
| (d) **PN-5B** | draft 5B, remote power and fuel (group B of the split) | **Yes, own draft** | `split/PN-5B-....pdf` |
| (d) **B1a / B1b** | whole-building and staged modes of B1 | **Yes, inside PN-6** | PN-6 claims 13 (B1a) and 1, 15 (B1b) |
| (d) **Option B (both)** in the B2 mats memo | S = feedstock, M = mats, B = both (a mode label) | No (B2 is parked) | `big-run-/B2-STANDALONE-MATS-.md` |

## 1. Bench tests B1 to B15: where each is referenced

| ID | Test | Referenced in these draft files | Filed? |
|---|---|---|---|
| B1 | Pressure drop vs flow, every shape and gap | PN-3 | no, a check |
| B2 | Heat removed at 20 K base-to-inlet | PN-3 | no, a check |
| B3 | Fluid temperature rise along flow length | in no draft (checklist, recorder and sims only) | no, a check |
| B4 | Elliptical-pin multipliers | in no draft (checklist, recorder and sims only) | no, a check |
| B5 | Gyroid and foam | in no draft (checklist, recorder and sims only) | no, a check |
| B6 | Clogging, strainer, fouling | in no draft (checklist, recorder and sims only) | no, a check |
| B7 | Corrosion and erosion of 0.2 mm walls | in no draft (checklist, recorder and sims only) | no, a check |
| B8 | Pump power vs model | in no draft (checklist, recorder and sims only) | no, a check |
| B9 | Orientation and air bubbles | in no draft (checklist, recorder and sims only) | no, a check |
| B10 | Al vs Cu fin efficiency | in no draft (checklist, recorder and sims only) | no, a check |
| B11 | Header and manifold split; hybrid wall | PN-3 | no, a check |
| B12 | Repeat defaults after 1,000 h | in no draft (checklist, recorder and sims only) | no, a check |
| B13 | Equal-terms test vs a named product | in no draft (checklist, recorder and sims only) | no, a check |
| B14 | Real flow lengths | in no draft (checklist, recorder and sims only) | no, a check |
| B15 | Tier ladder C < M < P | PN-3 | no, a check |

Reading: a bench test is something to **run**, not something to file. Results may be added to a later filing (for example a non-provisional that claims measured values). The recorder `STEP4-SIM-LIBRARY/bench_recorder.py` and the one-page sheet in `bench/` take the measured values and re-run the sweeps.

**Correction made this run (honest):** the tier ladder statement "C < M < P holds" was too strong. Paired per mode, C < M holds in 264 of 264 mode triples, but M < P holds in 239 of 264 (the lowest P/M ratio is 0.883) (237 in the recorder's flat-header baseline run) because the model heat flux saturates at high head. A P-class pump can be throttled to the M head, so the effective ladder holds. Test B15 decides. PN-3 text now says the classes are ordered by head, not by guaranteed heat flux.

## 2. Category B: 53 sealed items
**Not in any draft** (PN-1, PN-2, PN-3, PN-4, PN-5A-D, PN-6 contain none; a search of the draft files found no category-B item, and the PN-5 notes state the sealed items are kept out of the filing). They stay sealed, named only, for the lawyer. Export and military handling is a counsel question.

## 3. CHOICE B1 and B2

**B1 (steam-riser retrofit): PICKED and drafted** as PN-6 (21 claims, 5 independent, 27 parts). Filing: US only, $65 micro (the certification), drawings HELD.

**B2 (recovered wind-blade fiber): PARKED. Recommendation: do not file.** The earlier screen found that a sellable graded mat made from recovered blade fiber is not claim-open (incumbents make and sell such mats and named patents cover recycled-fiber mats). The only remainder was a provenance and strength-grade method, which needs a professional search first. B2 is not selected. It stays selectable in modes (feedstock, mats, both). If selection open it later, it gets add, combine, sims, a deep screen and a draft in the same order.

## 4. Other B-labelled items

- **List B** (world-scour) is the same two seeds as B1 and B2 above.
- **PPA-20B**, **PN-5B** and **B1a/B1b** are file names or mode names, not extra ideas; all are in files already.
- No other B-labelled item was found in the draft files (searched for bench-test, B-category and choice labels).
