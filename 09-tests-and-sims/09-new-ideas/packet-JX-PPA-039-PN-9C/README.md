# PN-9C (JX-Spec 039) version 4, draft provisional packet, NOT FILED

Thursday, Dec 10, 2026 (America/Los_Angeles).. project approved claims 1-24 of v3 as written on, and said the air crane and aerial items are included, with only space (and military) staying held. Version 1 is in superseded-v1/, version 2 in superseded-v2/, version 3 in superseded-v3/, and a full copy of the folder before the v4 edits is in backups/pre-v4-20261210-1740/.

| File | Upload? |
|---|---|
| PN-9C-specification-v5-dec11.pdf (24 pages, 26 claims) | YES, as "Specification" |
| PN-9C-drawings-v4-dec10.pdf (12 sheets) | YES, as "Drawings-only black and white line drawings" |
| PTO-SB-15A-blank-unsigned.pdf | YES, after project fills and signs it the project |
| PN-9C-filing-card.md / .pdf | no (copy the boxes) |
| PN-9C-prior-art-check.md / .pdf | no |
| RUNS-DEC10.md, HELD-FOR-COUNSEL.md, src/ | no |

What changed from v3: new section 6.16, group (d): the spider units, work units, hive or core units, spider service unit, air crane, aerial carrier and small flying work units as hosts or carriers, in civilian wording, with a host table and a staged build chain (today's equipment version through the inventions version); new numerals 9475, 9477-9479, 9489, 9495-9497; FIG. 11 gains a group (d) box; claims 25-26 added (claims 1-24 unchanged). Space and military hosts and the other items in HELD-FOR-COUNSEL.md are NOT in the packet.

## Support text 
Spec-only edit to section 6.13 (ties 1 to 4) for the cross-run proposals: peak-to-average ratio and pulse-threshold selector, condenser and tank for the driven-out water, crossing-lamella locking of the interlocking layers (MODELED lock values), and the shaper with smooth and notched zones moving relative to the lane wall. Claims 1-26 and the abstract (150 words) are unchanged; the specification is still 24 pages, 12 drawing sheets, 36 in total, $65. Backup before the edit: backups/pre-v4d-support-20261210-181054/.

## Dec 11, 2026 sync ((America/Los_Angeles))
- Backup of every file before this sync: backups/pre-dec11-delta-chaos-sync/ (earlier backups untouched).
- Specification: Dec 10-11 run results added (section 6.17) and chaotic-path placements CH1-P01 (section 6.18); exact labelled numbers, nothing rounded from its source.
- No numeral collision in this packet; numerals unchanged.
- Prior-art file synced with the updated specification (every row labelled OPENED / INTERNAL / LISTING; USPTO links re-retrieved Dec 11).
- PDFs rebuilt: specification 25 pages, drawings 12 sheets (total 37, under 100). Claims unchanged rough placeholders (26). PTO-SB-15A-blank-unsigned.pdf untouched.
- Scripts: ../packet-B2-runs/dec11-sync/ (sync_deltas_chaos.py, renumber.py, prior_art_sync.py, rebuild.py).


## Dec 11, 2026 fold-in ((America/Los_Angeles))
- Backup before this change: backups/pre-dec11-foldin-20261211/.
- Specification: new section on firmware, embedded control, non-volatile memory and the signed update path.
- Claim wording updated in claims 1 (claim count unchanged).
- PDFs rebuilt: specification 27 pages, drawings 12 sheets (total 39, under 100). Filing card refreshed.


## Dec 17, 2026 Wave 1 numeral fix ((America/Los_Angeles))
- Backup before this change: backups/pre-wave1-numeral-fix-20261217-131417/.
- Numeral 9468 (FIG. 11, host-fit table) was on the drawing but not in the specification: added "9468: host-fit table" to 6.15 Reference numerals and a sentence naming the host-fit table 9468 at the start of 6.11.
- Drawing callouts added for parts-list numerals that had none: FIG. 2 (9410 host exhaust path arrow, 9400 bracket for the whole exhaust lane); FIG. 11 (members of group (d) 9475: 9489, 9477, 9478, 9479, 9495, 9496, 9497). FIG. 11 group (d) title split onto two lines so it no longer runs into the 9475 callout.
- Bi-directional check (drawings vs 6.15 list vs full text): 76 of 76 numerals matched both ways, 0 gaps. Specification PDF rebuilt (27 pages), drawings PDF rebuilt (12 sheets), total 39 sheets. SHA256SUMS.txt refreshed.

## Dec 17, 2026 legacy claims and tamper-protection cleanup (Thu Dec 17, 2026, America/Los_Angeles)
- Backup before this change: `backups/pre-legacy-cleanup-20261217-134018/`.
- Legacy `7. CLAIMS` extracted verbatim to `private-claims-and-counsel/JX-Spec 039-private-claims.md` (mode 600) and stripped from the provisional specification; Abstract renumbered to `7. ABSTRACT`.
- Added required tamper protection (section 6.20, assembly step 7 in section 6.8, parts-list numerals 9404-9407 in section 6.15, and formal drawing sheet FIG. 13 in `src/figs-v4/FIG-13.svg`).
- Bi-directional reference-numeral check: 80/80 matched both ways (0 gaps). Verified zero claims text in `PN-9C-specification-v5-dec11.pdf`.
- Updated totals: specification 24 pages + drawings 13 sheets = 37 sheets (under 100, micro fee $65.00 with signed PTO/SB/15A). Filing card MD/HTML and `SHA256SUMS.txt` refreshed.


## Dec 17, 2026 Scrub (Thu Dec 17, 2026 (America/Los_Angeles))
- Moved superseded-v1 to superseded-v4 (old drafts with legacy claims and internal chat tags) out of the packet root into `backups/pre-scrub-20261217-141920-superseded-archive/` so they cannot be uploaded by mistake. Stale private-docket parenthetical removed from filing card MD/PDF. Upload files: `PN-9C-specification-v5-dec11.pdf` and `PN-9C-drawings-v4-dec10.pdf`.
