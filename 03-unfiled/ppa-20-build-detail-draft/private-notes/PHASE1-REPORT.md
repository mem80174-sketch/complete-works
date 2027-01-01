# PPA-20 build breakdowns — PHASE 1 report (Fri Nov 27 2026, America/Los_Angeles). PRIVATE.
Authority: card answer. 100% the project. Nothing filed, sent, paid or uploaded. Filed packets and the PPA-19 packet were not touched (checksums start/end match).

## What phase 1 mined (unfiled sources vs ALL filed text, 4-gram overlap)
| Source | Blocks | Already in filed text | Unfiled with build signal (materials/assembly/sizes) |
|---|---|---|---|
| NP-1..NP-6 drafts | 281 ¶ | 275 (all but the cross-ref ¶) | 0 — NP drafts = filed PPA-1..6 text |
| NP-7 | — | — | EXCLUDED: archived, "not the" (Nov 12) |
| The words (WORDS-MASTER) | 2,663 | 4 | 25, but mostly concept/function; part-level detail is rare. Spot-checked hits (#200, #211) turned out already filed in FS-C. One hit (making things very thin) touches sealed thinning methods — left out. |
| CLAIMS-DRAFT-v11 | 391 | 13 | 5 (claims are ~94% unfiled text, but mostly functional) |
| FS drawings index (fresh-sim) | 43 | 0 | 4; PLUS generator scripts hold the global numeral keys for FS FIG. 1–79 (~400 definitions, e.g. 20 package, 30 GPU, 32 tower, 100 TwinPath, 132 endpoint, 134 base lane, 136 glass core) — the phase-2 key |
| Prism concept doc (open/redacted copy) | 839 | 1 | 195 |
| Prism lawyer package (incl. 06-MANUFACTURING, DRAWINGS-KEY, v3) | 115 | 0 | 32 |
| FRESH-SIM-REPORT + SPEC-SHEETS | 445 | 0 | 115 |
Index per row: ../work/PHASE1-MINE.json (77 rows have unfiled build-detail candidates; matching is TF-IDF, a pointer only).
Caution: the master and claims drafts were NOT redacted; any lift from them must pass check.py (trade-secret real names screened at runtime).

## Drafted
PPA-20 v0.1: §1 conventions; §2–§7 parts lists (ref / where / does / made of) + making/assembly order for PPA-1..6 families (rows #1–#5); §8 combinations; 6 optional method claims; abstract 120 words. 15 pages (13 spec + 2 claims), 0 drawing sheets. check.py ALL CLEAN.

## Row status after phase 1 (ROW-STATUS-PPA20.json)
FULL 3 → 5 (+#2 PPA-2/PPA-3, +#5 PPA-6). #1, #3, #4 still PARTIAL until selection open sealed #196 / #197 / #198. Totals: FULL 5, PARTIAL 183, MISSING 110, N/A 26.
Re-check of the 110 MISSING rows vs all filed text (heuristic, work/MISSING-RECHECK.json): 27 likely already described at function level somewhere (e.g. #200/#211 in FS-C), 36 maybe, 45 not found.

## Provisionals needed for filed-row detail
Estimate ~110 spec pages + ~50 new sheets ≈ 160 sheets → 2 provisionals ≤95 sheets each (PPA-20A, PPA-20B); a 3rd only if FS numeral key sheets run long. The 51 rows in no filing (not PPA-19) need their own destination (phase 4; audit est. ~45 pp + ~22 sheets).

## Open sealed choices (not in drafts)
#196 PPA-1 body build order/materials; #197 PPA-4 site build + commissioning; #198 PPA-5 orbital integration + return-pack build; #199 C/M/P labels for filed embodiments of rows #1–#5. (#191–#195 were logged as PICKED by the PPA-19 worker, .)

## Next
Phase 2: FS-A..G numeral key from the drawing generators + DRAWINGS-INDEX, written as parts lists per FS figure, with where/does from FRESH-SIM-REPORT / prism docs (screened); FS-A first. Then phase 3 PPA-15; phase 4 the rest. PPA-19 v4: waiting for PPA19-V3-DONE.txt (not present at end of phase 1).
