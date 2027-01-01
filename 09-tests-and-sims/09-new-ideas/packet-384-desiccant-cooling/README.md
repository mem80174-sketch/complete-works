# #384 salt-liquid drying + evaporative cooling with stored recharge (JX-Spec 042), draft provisional packet, NOT FILED


| File | Upload? |
|---|---|
| Spec 384-specification.pdf | YES, as "Specification" |
| Spec 384-drawings.pdf | YES, as "Drawings-only black and white line drawings" |
| PTO-SB-15A-blank-unsigned.pdf | YES, after project fills and signs it the project |
| FILING-CARD.md / .pdf | no (copy the boxes) |
| PRIOR-ART-repository-notes / .pdf | no |
| RUNS-DEC10.md | no |
| src/ | no |

## Quote fix 
Per the rule (no verbatim quotes of the informal notes in specifications), every verbatim quote of the notes in the specification was replaced by a plain technical paraphrase with the same meaning. No new matter was added and no claim text changed. Backup before the edit: backups/pre-quotefix-20261210-175750. Quotes of filed applications and of published source titles were kept.

## Support text and exact figures 
Spec-only edit for the cross-run proposals in CROSS-RUN-BATCH1-DEC10.md. No claim or abstract text changed. Backup before the edit: backups/pre-v1b-support-20261210-181054. Exact figures replace the rounded wall figures in 6.6 (13.975352847738897, 6.939514089790033). New in 6.5: heat store charged by an exhaust lane loop, recovered water to flood compartments. New in 6.6: locking by crossing lamellae (with the modeled lock values), width-switched channels. New 6.8.1: Version A, Version B (work units and hive of the filed applications, waste heat to the regenerator) and four steps between them. Spec pages now 11, claims 12 and abstract (124 words) unchanged. Nothing built or measured; modeled values are labelled MODELED, SIM or ASSUMED in the text.

## Dec 11, 2026 sync ((America/Los_Angeles))
- Backup of every file before this sync: backups/pre-dec11-delta-chaos-sync/ (earlier backups untouched).
- Specification: Dec 10-11 run results added (section 6.11) and chaotic-path placements CH1-P03, CH5-P28 (section 6.12); exact labelled numbers, nothing rounded from its source.
- No numeral collision in this packet; numerals unchanged.
- Prior-art file synced with the updated specification (every row labelled OPENED / INTERNAL / LISTING; USPTO links re-retrieved Dec 11).
- PDFs rebuilt: specification 13 pages, drawings 8 sheets (total 21, under 100). Claims unchanged rough placeholders (12). PTO-SB-15A-blank-unsigned.pdf untouched.
- Scripts: ../packet-B2-runs/dec11-sync/ (sync_deltas_chaos.py, renumber.py, prior_art_sync.py, rebuild.py).


## Dec 11, 2026 fold-in ((America/Los_Angeles))
- Backup before this change: backups/pre-dec11-foldin-20261211/.
- Specification: new section on firmware, embedded control, non-volatile memory and the signed update path.
- PDFs rebuilt: specification 14 pages, drawings 8 sheets (total 22, under 100). Filing card refreshed.

## Dec 17, 2026 Wave 2 cleanup (Thu Dec 17, 2026 (America/Los_Angeles))
- Backup before this change: `backups/pre-wave2-cleanup-20261217-140443/`.
- Legacy `CLAIMS` section extracted verbatim to `private-claims-and-counsel/JX-Spec 042-private-claims.md` (mode 600) and stripped from `src/Spec 384-spec.md` and `Spec 384-specification.pdf` (verified zero claims text in PDF via `pdftotext`). Abstract renumbered to `7. ABSTRACT`.
- Required tamper protection added as section `6.14`, final physical assembly step `7`, reference numerals `9895-9898`, and new drawing sheet `FIG. 9` (with supplemental callouts for 100% two-way reference-numeral match).
- Updated sheet totals: specification 14 pages + drawings 9 sheets = 23 sheets (under 100, $65.00 Micro Entity fee with signed PTO/SB/15A). Filing card MD/HTML/PDF and `SHA256SUMS.txt` regenerated and verified.
- Note: prior pre-Dec-16 entries above referring to claims inside the provisional PDF are superseded by this cleanup. Legacy docket `JX-Spec 042` should be assigned a `MYSTERIUM-` docket before Patent Center upload.
