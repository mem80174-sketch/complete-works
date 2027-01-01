# step-4 log — open-card tests, HPWR1+cooling pairing, combo-size increase

20 Nov 2026, America/Los_Angeles. Mode 600.

**This configures the NEXT step-4 run only. The full sim was not run.** Nothing was filed, sent, published, or paid. Optional is not a co-inventor. No result numbers are invented or claimed. Open-card tests are not answers and are not auto-applied or adopted as results.

Verbatim : ""

## 1. Combo-size parameters (old → new)

Recorded in `s4b_bwlevers.py` and `combine/READY-TO-MAX-CONFIG.json` / `STEP4-READY-TO-MAX-KNOBS.json`.

| Parameter | Old | New |
|---|---|---|
| `MAX_COMBO_SIZE` | **7** (all subsets of quantified H1–H7) | **12** (7 quantified H1–H7 + up to 5 extras in one combination) |
| `his_exhaustive` candidate set | H1–H7 only (7 knobs) | all the (47, including HPWR1) + public P1,P3–P9,P11–P13 (11) + sealed S1–S5 (5, **search only, not adopted**) = **63** unique; extras beyond H1–H7 = **56** |
| enumerated combo count | **128** (`2^7` all subsets) | **128** (old H1–H7 subsets kept) **+** all combinations of 56 extras of size 1..5 attached to the full H1–H7 set = **4,216,550** |
| `MINSETS_MAXN` | **6** | **8** |
| `MINSETS_EXCLUDE` (dismissed from minset search) | **H2, H6** | **empty** (H2 and H6 re-included) |

Enumeration policy for the next run: keep all 128 subsets of H1–H7, and also try the full H1–H7 set combined with every extras combination of size 1 through 5, so more levers can be tried together up to size 12. `run` in `s4b_bwlevers.py` now follows this policy (the previous `range(len+1)` loop would have been an unbounded `2^47` as the grew). `--check` does not call `run`.

## 2. Dismissed / excluded levers re-included in the combine **search** (not in the default apply set)

Count re-included in search: **18**.

- **2** previously dismissed from minsets: H2 (TwinPath), H6 (scheduling). They stay in H1–H7 as before; they are no longer skipped by minsets.
- **11** public / engineering levers put into the search candidate set (still **not** in `FUTURE_MAX_DEFAULT`, still not auto-applied): P1, P3, P4, P5, P6, P7, P8, P9, P11, P12, P13.
- **5** sealed optional-engineering options put into the search candidate set so they get tried again (still **not** in `FUTURE_MAX_DEFAULT`, still **not adopted** as the choices; the owner already answered S1/S2/S5 with the HS1/HS2/HS5): S1, S2, S3, S4, S5.

`FUTURE_MAX_DEFAULT` remains the only (47 knobs, including HPWR1). Public and sealed levers are search tests only.

## 3. HPWR1 + cooling pairing ("Yes pair")

Flagged pairing to try together on the next run:

- **id:** `HPWR1_H4`
- **knobs:** HPWR1 (portable/pocket chargers + shared-storage power buffer) **+** H4 (the cooling family)
- **also try with:** OPEN-C6 (coolant temperature, still open), OPEN-D5 (cooling headroom vs more link power), P11 (public higher link-power test only, not auto-applied)
- **Honesty:** cooling / heat removal is the gate. Chargers can supply more watts, but extra power still has to be removed as heat. The shared-storage buffer mainly helps delivery, timing, and peak-shaping, not heat. No invented numbers. This is a pairing flag, not a result.

## 4. All open cards represented as needs_sim tests

These remain **OPEN decisions**. Registering them as tests does not pick an answer and does not auto-apply a result. No invented numbers. Public techniques are labeled PUBLIC.

| Card | Test id | Related levers already in the model | Origin |
|---|---|---|---|
| D2 | OPEN-D2 | HPWR1 (the, already registered), P11 (public), H4 (cooling pair) | OPEN / the HPWR1 + public P11 |
| D3 | OPEN-D3 | P1 | PUBLIC |
| D4 | OPEN-D4 | P12, P13 | PUBLIC / generic store levers |
| D5 | OPEN-D5 | P11, H4, HPWR1 | OPEN (pairs with HPWR1+cooling) |
| D6 | OPEN-D6 | H6 | OPEN (the H6 already exists) |
| D8 | OPEN-D8 | POCKET-BURST | OPEN (already-logged track; no numeric effect) |
| D9 | OPEN-D9 | — (reporting choice, not a physics lever) | OPEN |
| D10 | OPEN-D10 | — (scope choice) | OPEN |
| C1 | OPEN-C1 | HDF1 (evidence already on file) | OPEN; formal pick still the; hint-free |
| C6 | OPEN-C6 | H4 | OPEN; public facility coolant classes only; no temperature chosen |
| PL2 | OPEN-PL2 | P1 | PUBLIC |
| PL3 | OPEN-PL3 | P3 | PUBLIC |
| PL4 | OPEN-PL4 | P4 | PUBLIC |
| PL5 | OPEN-PL5 | P5 | PUBLIC |
| PL6 | OPEN-PL6 | P6 | PUBLIC |
| PL7 | OPEN-PL7 | P7 | PUBLIC |
| PL8 | OPEN-PL8 | P9 | PUBLIC |
| PL9 | OPEN-PL9 | P12 | PUBLIC / generic |
| PL10 | OPEN-PL10 | P13 | PUBLIC / generic |

Private cards **TC1, TC2, and X2** are represented only in (needs_sim tests, still open, not auto-applied). They do not appear as named tests in this open log. X3–X5 remain the to decide.

Default the bandwidth knobs (auto-applied set for a future-max default) stay at **47**. Open-card tests are a separate registry (19 open public/family tests + 3 private).

## 5. What was not done

- The full step-4 sim was **not** run.
- Claims drafts v9–v11 were not touched.
- `combine/state.json` was not overwritten.
- Public and sealed levers were not added to `FUTURE_MAX_DEFAULT`.
- No new TB/s, watt, or temperature figures were assigned.
