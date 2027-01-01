# packet-064-mobile-underwater-tunnels (docket JX-Spec 064, proposed, not applied; not in DOCKET-MAP.md; numerals 13000-13099)

NOT FILED, NOT SIGNED, NOT SENT. Built Friday, Dec 11, 2026 (America/Los_Angeles) from the Dec 11 sim and prior-art run (../GAP-SIMS-AND-BENCHMARKS-DEC11/BARGE-TUNNEL-REPORT.md), after project chose a standalone packet for the tunnel (Dec 11).

**Claims status:** Legacy draft claims moved out of the provisional specification into `private-claims-and-counsel/JX-Spec 064-private-claims.md` on Dec 17, 2026 (0 claims in provisional per Dec 16, 2026 rule).

- Specification PDF: 14 pages; abstract 136 words; 9 placeholder claims
- Drawings PDF: 7 sheets, 7 figures (total 21, under 100: micro fee $65)
- FILING-CARD.md/.pdf, PRIOR-ART-repository-notes/.pdf (each row marked OPENED, INTERNAL or LISTING), RUNS-DEC11.md, LEAK-CHECK.txt, CHECKSUMS.txt (verify with: sha256sum -c CHECKSUMS.txt), PTO-SB-15A-blank-unsigned.pdf (blank, copied from packet-450-airgap-prism-gate; project signs the project)
- src/: spec markdown and HTML, figure SVGs, build scripts (build_064_figs.py, packet-config.json; the shared finish and gap helper scripts were moved out of this public folder on Dec 11, 2026 and are kept in the private vault); helper library ../released-four-dec10/build_common.py is read only
- backups/NOTE.txt: no earlier version existed
- Both versions (works today with normal equipment; with the units) and the full C0 to C4 build chain are in the spec (sections 6.9, 6.10, 6.11) and in FIG. 7.

**Cross-reference note:** the task named the marine and vessel packet "047". In the docket map JX-Spec 047 is the gravity-uses packet (numerals 10400-10499). The vessel family with hex cells, ballast cells and the storm-shelter hull is JX-Spec 051 (packet-B2-vessel-gyro, numerals 11100-11299). The spec cross-references JX-Spec 051 and uses numerals 13000-13099, which collide with none of the existing ranges (checked against all packet README and spec ranges, including 12100, 12200, 12700, 12900).

**Honest prior-art note:** thruster-steered tunnel tube segments are public (KR 101316106 B1, CN 118877178 A, CN 120061351 A, all opened). The Dec 11 report's gap statement was broader than that; the spec and PRIOR-ART-CHECK say so and rest on the combination, not on thrusters alone.

**Leftovers kept (exact gaps, not tossed):** single-seal line-load limit (6.785 MN/m at 300 m, 9 m bore) not found published; hull stress at docking ends and bulkheads; bore-floor ballast placement and deck mass; wave, impact, tether vibration and fatigue; blown-cell wall thickness at nonzero differential pressure; scour and bearing failure; near-miss 5675.8 t of concrete at BWR 1.10 and 300 m is 0.94816 of the cell ring volume.

## Dec 11, 2026 split-path fold-in ((America/Los_Angeles))
- Backup before this change: backups/pre-split-path-fold-20261211-044945/.
- Specification: new section 6.16 long-swell and tsunami counter-wave splitting and golden-ratio anti-resonance timing, cross-referencing PN-8A (64/209,401). Described in words; drawings unchanged.
- Specification rebuilt: 14 pages, drawings 7 sheets (total 21, under 100). Claims unchanged rough placeholders (9).


## Dec 11, 2026 fold-in ((America/Los_Angeles))
- Backup before this change: backups/pre-dec11-foldin-20261211/.
- Specification: new section with the Dec 11 results (Refloatable, self-propelled service of the sections).
- Specification: new section on firmware, embedded control, non-volatile memory and the signed update path.
- Claim wording updated in claims 1 (claim count unchanged).
- 1 wording fixes applied (see the fold-in log)
- PDFs rebuilt: specification 16 pages, drawings 7 sheets (total 23, under 100). Filing card refreshed.


## Dec 17, 2026 Wave 1 assembly fix ((America/Los_Angeles))
- Backup before this change: backups/pre-wave1-assembly-20261217-131701/.
- Specification: new section 6.11A "Making and assembly sequence", a numbered physical making and assembly order, kept separate from the development build chain. It names every one of the 45 parts-list numerals and includes a required tamper-protection step (potting plus a tamper detector that erases the stored key). Drawings unchanged.
- Bi-directional check (drawings vs reference-numeral list vs full text): 45 of 45 matched both ways, 0 gaps. Specification PDF rebuilt (17 pages). CHECKSUMS.txt refreshed.

## Dec 17, 2026 legacy claims cleanup (Thu Dec 17, 2026, America/Los_Angeles)
- Backup before this change: `backups/pre-legacy-cleanup-20261217-133524/`.
- Legacy `7. CLAIMS` section extracted verbatim to `private-claims-and-counsel/JX-Spec 064-private-claims.md` (mode 600) and removed from `src/Spec 064-spec.md`, `src/Spec 064-specification.html`, and `Spec 064-specification.pdf`.
- Abstract renumbered to `7. ABSTRACT`. Verified zero claims text in `Spec 064-specification.pdf` and 100% two-way reference-numeral match (45/45).
- Updated totals: specification 16 pages + drawings 7 sheets = 23 sheets (under 100, micro fee $65.00 with signed PTO/SB/15A). Filing card MD/HTML/PDF and `CHECKSUMS.txt` refreshed.
