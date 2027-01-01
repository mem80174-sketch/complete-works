# PASS NOTES - pass of the full run (internal; t-ids allowed here)

Combine input: all the words through the latest log entry (log re-read at start and before this note: size, mode 600, prefix SHA256 checked). No new entry since.

## What changed from (each correction of the 1:09 PM message)
1. Option tables: ITEM-SIMS-.json, 44 executed item sims (itemsim_<INV>_). Each holds option tables that are the alternatives for that item (every IDEA-RANKS- line about the item, its model re-executed; DIR, NAME, SWEEP lines carried; INV144 deter, INV290 mesh, INV383/384/325 from extras_.py, INV142 the escalation order from). Pass 2 runs the same sims again: P moved in 0 tables. extras_.py was also run twice: identical output.
2. Nov 18: NOV18-WMB-.json. No spread is left open. Paper values classed from their own source text: filing fee, inventorship / coverage statement, another row's value or an optional packet value = record, not spread (24). the values walked from start-here over try-all: 61 km (INV058, INV318) over 0-100 km with US Std Atmosphere 1976; 200 m depth (INV392, INV394) from 200 m to 400 m with hydrostatic pressure and deep-water wave decay (wave motion under 1% from 300 m for a 400 m swell); heights 120-128 m. Item W/M/B taken from each item sim's tables (worst group / median / best group, ties kept).
3. Rule rows: INV041, 044, 045, 089, 090, 109, 120, 124, 357, 372, 373, 397 run as rule / record / statement rows, not marked, own split bucket.
4. INV089 / INV090: -backfill--organizers shown to be a record pointer (no callable, no table, no verdict; models_notexec_.py line 39 names sim_backfill__organizers_, same serves list, executed). Dropped from serving_sims; not counted as executed.
5. PARTIAL: generic family-kernel sims (sim_item_*) are superseded by the item sim where one exists (kept on disk, listed per item). Specific physics PARTIALs kept visible per item; those naming a needs_sim part are flagged (INV382 3, INV390 3, INV391 4, INV392 20, INV394 23, INV395 1, INV396 1, INV398 7). No fix invented.
6. FAIL kept visible and blocking: INV036 and INV119 (HBM stack thermal, worst case without the channels), INV119 also AM/ANE harvest for power, INV186 (224G over long copper at worst), INV318 (space tether with known bulk materials), INV393 (salinity-gradient pair: FAIL as a source at sea unless waste heat already makes the pair).
7. INV398 engines sized from the drawing: hole diameters measured as ratios to the outline (large 0.103-0.159, mid 0.057, small 0.031-0.039; the hand-drawn spread is walked at both ends) x the diameters 6..21 m. One type and one size: small hole at the 3 sets the engine diameter (e.g. 0.086-0.109 m at 6 m, 0.301-0.381 m at 21 m); large and mid holes then hold more than the starting counts; fewest total meeting all the counts = 280 at every diameter; each step up trades more engines (the "more costly") for more fill; Pareto per diameter reported. Anchored instead on the large count (8 and up): small holes reach 3 from 41 per large hole at the small drawn end, not by 60 at the large drawn end. Not all same size: each class sized at the count and up (60 rows per class per case). 5580 rows; nothing locked; 37, 90.7 and 95.0 not used as a single best. Thrust, mass, Isp stay the-OPEN (visible, not a blocker). How the engines move: open, already asked; not invented, not re-asked, not waited on.
8. INV045 name stays an open name choice. INV294 sealed, named only.
9. Rocket: heights 120-128 m only (176/178/179/180 recorded); diameters 6,7,8,9,10,11,12,15,18,21; wall SWEEP from 1 inch; nothing locked.

## Ledger result (GAP-LEDGER-)
- Ceiling-test checks all true on paper: 39 unfiled, not-held items (list in the ledger split).
- Rule / record rows: 12. Sealed: 1 (INV294). Held for lawyer: 8 (run, stay held).
- Open: 7 = FAIL kept visible (INV036, 119, 186, 318, 393) + no alternatives in the words (INV295, INV326).

## Files (new)
step4/ideas-/extras_.py, step4/ideas-/item_sims_.py, step4/nov18_.py, step4/gap_ledger_.py, step4/audit_files_.py;
IDEA-RANKS-EXTRA-.json, ITEM-SIMS-.json, NOV18-WMB-.json, GAP-LEDGER-.json/.md, QUESTIONS-HINT-FREE-.md (no questions), INCLUSION-MATRIX-.csv/.md, SIM-COVERAGE-.md, NO-MISSES-.md, SKIPPED-AND-LOW-RANKED-.md, SAFE-SUMMARY-.md.
The audit script no longer rewrites INCLUSION-PER-MESSAGE-.json (it blanks in memory only).
