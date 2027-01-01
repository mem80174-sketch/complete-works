# Portfolio Gap Audit - Filed, Unfiled and Private (public summary)

Task ACIS-145. Prepared (America/Los_Angeles).

Strictly read-only. No filed record, packet, drawing, filing card or private file was edited, moved or re-permissioned. Nothing was filed, signed, paid, sent or posted. The master words file was not opened. Only this report and one private companion report were written.

Snapshot note: worker ACIS-144 is updating the 20 public packets and private folder permissions at the same time. Every packet number below was read from the spec and drawings PDFs on disk at (packet spec PDFs dated 3:50 to today). Each item is tagged:
- [NEW] found by this audit
- [DAY-1 OPEN] already listed in DAY1-FULL-AUDIT-DEC11 and still open on disk
- [ACIS-144] inside the scope of the fold-in now running; recheck after it lands

Method: pdftotext of all 34 filed spec PDFs (SHA-256 checked against filed-check-/SHA256-FILED-PDFS-READ.txt: 34 of 34 match) and the 20 active packet spec and drawings PDFs, plus direct reads of the Day-1 inventory, the NP drafts and the receipt folders. Technical gaps are a keyword screen (word absent from the whole spec), not a line-by-line engineering read, so each one is a "look here first" flag.

## Counts by tier

| Area | Tier 1 Crucial | Tier 2 Medium | Tier 3 Minor | Of these NEW |
|---|---|---|---|---|
| Filed provisionals (34) | 6 | 8 | 5 | 14 |
| Unfiled public packets (20) | 6 | 9 | 8 | 10 |
| Private / sealed (pointer only) | 4 | 6 | 4 | 10 |
| Total | 16 | 23 | 17 | 34 |

The 20 active packets are JX-PPA-039 to 051, 053, 054, 055, 057, 062, 063 and 064. JX-PPA-052 and JX-PPA-056 are vault-only and are excluded (the 056 public marker reads only that it was moved to the vault).

## Top actionable findings

1. Earliest hard dates: Nov 23, 2027 for 15 provisionals (347 days away), then Nov 24 (3), Nov 30 (9) and Dec 1, 2027 (7). One date comes earlier: Nov 7, 2027, the U.S. one-year grace date for the vehicle web page that was public by Nov 7, 2026, for any vehicle feature not already in the Nov 23 provisional.
2. Micro-entity five-application cap meets a 34-plus-20 portfolio: the NP notes on disk already say micro fees usually apply to only five nonprovisionals (gross-income basis), but no conversion map exists that groups the 34 provisionals (and any of the 20 packets) into a small number of nonprovisionals. The NP-1 to NP-7 drafts date from Nov 12 to 16, carry 0 application numbers and state they claim no benefit, so they predate every provisional. [NEW]
3. Official USPTO paper trail is thin on disk: no official Filing Receipt for any of the 34, no signed SB/15A copy for any filed application, and 34 of 34 IFW previews are listed as not opened. JX-PPA-FS-B (64/205,050) still has no payment receipt and no AIA/122 submission, and the customer number REDACTED_CUSTOMER_NUMBER association is not yet seen in Patent Center. [NEW for receipts and SB/15A; DAY-1 OPEN for FS-B and the customer number]
4. A follow-on provisional (micro fee $65) for the filed families would lock an earlier date for the electronics and safety blocks the filed specs lack: firmware wording is absent in 31 of 34, calibration or tolerance in 28, EMI or grounding in 26, fault or safe-state in 14, diagnostics or telemetry in 12. Matter added only at the nonprovisional stage gets the nonprovisional date, not the provisional date. [NEW]
5. 14 of 34 filed specs quote working-chat turn ids (1,924 occurrences) and verbatim chat lines. A provisional's text becomes viewable once a nonprovisional that claims its benefit publishes, so counsel should pick the benefit chain and clean the nonprovisional text with that in mind. [NEW]
6. Unfiled packets: beyond firmware (absent in 19 of 19 packets with electronics, ACIS-144), the most common missing blocks are EMI or grounding (18), calibration or tolerance (15), fault or safe-state (15), maintenance (15), diagnostics (14) and mounting or interfaces (14). JX-PPA-057, 062 and 063 have the thinnest numeric build detail (7, 4 and 6 sized values in the whole spec). [NEW]
7. JX-PPA-040 upload risk is still on disk: filing card names the v5 spec, unversioned PDFs differ from v8 and v5, and there is no blank SB/15A in the folder. [DAY-1 OPEN]

## Bucket 1 - Filed provisionals (34)

### Tier 1 - Crucial (6)
- F1-1 [DAY-1 OPEN, restated] Nonprovisional and PCT/Paris deadlines: Tue Nov 23, 2027 (15), Wed Nov 24, 2027 (3), Tue Nov 30, 2027 (9), Wed Dec 1, 2027 (7). The 2-month restoration petition (to 14 months) is a fee-and-petition fallback only. Earlier grace dates on record: about Nov 7, 2027 (vehicle web page) and about Nov 11, 2027 (Nov 11 to 12, 2026 X posts). Calendar Nov 7, 2027 as the first hard date.
- F1-2 [NEW] No conversion map. Five-application micro cap (37 CFR 1.29(a)(2); provisionals do not count, nonprovisionals do) means the 6th nonprovisional onward is likely small-entity fees. Needed: a table that assigns each of the 34 provisionals (and any packets filed later) to a planned nonprovisional, so that each nonprovisional claims benefit of several provisionals in one family. NP-1 to NP-7 drafts need a rebuild with benefit claims (each carries 0 application numbers and the line "does not claim the benefit of any prior-filed provisional").
- F1-3 [NEW] No official USPTO Filing Receipts on disk (only the Patent Center receipt-history export and 2 receipt records for PN-9A and PN-9B in). The official receipt confirms filing date, title, inventor, entity status and the foreign filing license line; errors are fixed by a request for a corrected filing receipt. Download all 34 from Patent Center documents.
- F1-4 [NEW] No signed SB/15A copy for any filed application is on disk, and the IFW preview list shows 34 of 34 "PREVIEW_NOT_OPENED". Confirm in each file wrapper that the micro-entity certification is recorded (a missing certification can lead to a fee-deficiency notice).
- F1-5 [DAY-1 OPEN] JX-PPA-FS-B (64/205,050): no Electronic Payment Receipt PDF, no AIA/122 submitted, so it still uses the old correspondence address. Also, the REDACTED_CUSTOMER_NUMBER association is not yet seen in Patent Center (Workbench showed "No data available" at the last look).
- F1-6 [NEW] 14 filed specs (PPA-20A, 20B, 20C, PN-3, PN-4, PN-6, PN-7, PN-8A, PN-8BC, PN-8D, PN-8E1, PN-8E2, PN-9A, PN-9B) hold 1,924 working-chat turn ids and verbatim chat quotes, and several carry internal working names. Nothing can change in a filed provisional, but its text becomes viewable when a nonprovisional claiming its benefit publishes. Counsel to choose the benefit chain and write the nonprovisional text clean. Private details in the private report.

### Tier 2 - Medium, add at nonprovisional or by follow-on provisional (8)
Keyword screen across the 34 filed specs (count = specs where the block is absent):
- F2-1 Firmware, microcode, bootloader or signed update: absent in 31 of 34 (present in PPA-19, PPA-20D, PN-8A). [NEW count; was 1 in the earlier check because only PPA-19 used the exact word in its claims-facing text]
- F2-2 Calibration or tolerance: absent in 28 of 34.
- F2-3 EMI, shielding or grounding: absent in 26 of 34.
- F2-4 Build-chain wording (off-the-shelf, today's equipment, staged versions): absent in 18 of 34. The PPA-20A to 20D build-detail filings and the PN-8 chain filings carry build chains for many earlier families, so map which family is still without one.
- F2-5 Fault, failover or safe-state mode: absent in 14 of 34.
- F2-6 Diagnostics, telemetry or logging: absent in 12 of 34.
- F2-7 Connectors, interfaces or mounting: absent in 9 of 34.
- F2-8 Foreign filing: 0 mentions of a foreign filing license anywhere on disk, and no PCT decision record. The official filing receipts (F1-3) show the license line; decide PCT or direct foreign filing before Nov 23, 2027, keeping in mind that the earlier public web page and posts limit absolute-novelty countries for those features. The export-control note in 07-export-control applies before any foreign filing of space or hull families.

Timing rule for Tier 2: anything that matters for licensing value should go into one combined follow-on provisional soon, so it gets a 2026 or early-2027 date rather than the nonprovisional date.

### Tier 3 - Minor / housekeeping (5)
- F3-1 31 of 34 filed specs contain long dashes (fine as filed; strip them when the nonprovisional text is written, per the standing rule).
- F3-2 00-CHECKLIST.md still opens with "Nothing has been filed or submitted" (Nov 12 line), overtaken by 34 filings.
- F3-3 Docket typed as JK-PPA-FS-A at filing (others JX); note it on the docket sheet so searches find it.
- F3-4 Local filed copies have one manifest only for the first 15 (10-filing-packet/SHA256SUMS.txt, 30 files). The other 19 filed spec PDFs sit across run folders (ppa-16/17/18 packets, run-file-packets-, chain-coverage-, packet-JX-PPA-037/038). One FILED-COPIES index and manifest would help counsel.
- F3-5 PPA-18 date reads 11/25/2026 12:18 AM (no zone) in the receipt text versus 11/24/2026 in Patent Center; confirm on the official filing receipt.

### Filed gap codes per application
Codes: FW firmware, CAL calibration/tolerance, FAULT fault/safe-state, DIAG diagnostics, EMI shielding/grounding, IFACE connectors/mounting, BC build-chain wording. A dash means no code fired.

| Filing | App no. | 12-month date | Spec pages | Missing blocks (screen) |
|---|---|---|---|---|
| PPA-1 | 64/204,907 | 2027-11-23 | 11 | FW, EMI, IFACE, BC |
| PPA-2 | 64/204,951 | 2027-11-23 | 9 | FW, CAL, EMI, BC |
| PPA-3 | 64/204,976 | 2027-11-23 | 10 | FW, CAL, FAULT, DIAG, EMI, BC |
| PPA-4 | 64/204,991 | 2027-11-23 | 9 | FW, CAL, DIAG, EMI, BC |
| PPA-5 | 64/205,008 | 2027-11-23 | 7 | FW, CAL, FAULT, DIAG, EMI, IFACE, BC |
| PPA-6 | 64/205,021 | 2027-11-23 | 7 | FW, CAL, FAULT, DIAG, EMI, IFACE, BC |
| PPA-FS-A | 64/205,038 | 2027-11-23 | 7 | FW, CAL, FAULT, DIAG, EMI, BC |
| PPA-FS-B | 64/205,050 | 2027-11-23 | 6 | FW, CAL, FAULT, DIAG, EMI, BC |
| PPA-FS-C | 64/205,061 | 2027-11-23 | 12 | FW, CAL, DIAG |
| PPA-FS-D | 64/205,065 | 2027-11-23 | 4 | FW, CAL, FAULT, DIAG, EMI, BC |
| PPA-FS-E | 64/205,075 | 2027-11-23 | 6 | FW, CAL, FAULT, DIAG, BC |
| PPA-FS-F | 64/205,084 | 2027-11-23 | 6 | FW, CAL, FAULT, DIAG, EMI, BC |
| PPA-FS-G | 64/205,090 | 2027-11-23 | 6 | FW, CAL, FAULT, DIAG, EMI |
| PPA-14 | 64/205,094 | 2027-11-23 | 14 | FW, CAL, IFACE |
| PPA-15 | 64/205,101 | 2027-11-23 | 42 | FW, CAL, EMI, BC |
| PPA-16 | 64/205,358 | 2027-11-24 | 28 | FW, CAL, FAULT, DIAG, EMI |
| PPA-17 | 64/206,028 | 2027-11-24 | 56 | FW, EMI |
| PPA-18 | 64/206,175 | 2027-11-24 | 16 | FW, CAL, EMI, IFACE |
| PPA-20C | 64/209,170 | 2027-11-30 | 49 | FW, CAL, BC |
| PPA-19 | 64/209,179 | 2027-11-30 | 43 | - |
| PPA-20A | 64/209,196 | 2027-11-30 | 28 | FW |
| PPA-20B | 64/209,206 | 2027-11-30 | 26 | FW, CAL |
| PN-4 | 64/209,213 | 2027-11-30 | 14 | FW, CAL, FAULT, EMI, BC |
| PN-3 | 64/209,221 | 2027-11-30 | 7 | FW, CAL, EMI, BC |
| PN-6 | 64/209,228 | 2027-11-30 | 8 | FW, CAL, FAULT, EMI, BC |
| PPA-20D | 64/209,236 | 2027-11-30 | 13 | EMI, BC |
| PN-7 | 64/209,246 | 2027-11-30 | 8 | FW, CAL, FAULT, EMI, IFACE, BC |
| PN-8A | 64/209,401 | 2027-12-01 | 50 | CAL, EMI |
| PN-8BC | 64/209,404 | 2027-12-01 | 54 | FW, CAL, EMI, IFACE |
| PN-8D | 64/209,407 | 2027-12-01 | 60 | FW, CAL, IFACE |
| PN-8E1 | 64/209,409 | 2027-12-01 | 64 | FW, CAL, EMI |
| PN-8E2 | 64/209,410 | 2027-12-01 | 39 | FW, CAL, EMI, IFACE |
| PN-9A | 64/210,233 | 2027-12-01 | 18 | FW, EMI |
| PN-9B | 64/210,235 | 2027-12-01 | 8 | FW, CAL, FAULT, EMI |

## Bucket 2 - Unfiled public packets (20)

Pages: all 20 are under 100 pages (14 to 45 pages each, spec plus drawings). Inventor name the project appears in 20 of 20 specs. Blank SB/15A present in 19 of 20 (missing in JX-PPA-040). FIG numbers in spec and drawings agree in 20 of 20 except one quoted figure in 039 (Tier 3). Long dashes 0, verdict words 0, placeholder markers 3 lines in 2 packets, personal data 0 (4 pattern hits were publication years inside literature citations), sealed-term hits 0 in 19 of 20 upload specs (050 is the public civil-defense citation text, decision U1-3).

Micro fee if all filed as provisionals: 20 x $65 = $1,300 (19 x $65 = $1,235 if 047 merges into 045).

### Tier 1 - Crucial (6)
- U1-1 [DAY-1 OPEN] JX-PPA-040: FILING-CARD.md "Upload 1" names the v5 spec (25 pages, 80 claims); current is v8 (27 pages, 85 claims) with v5 drawings. Unversioned spec and drawings PDFs in the folder differ from v8 and v5. No blank SB/15A. Risk: wrong file uploaded.
- U1-2 [ACIS-144] Firmware, embedded controller, non-volatile memory and signed-update wording: absent in 19 of the 19 packets that describe controllers, processors or power electronics (064 has none). Being added now.
- U1-3 [ACIS-144] JX-PPA-062 spec PDF  predates today's Vision full combine: 0 mentions of zoom lenses, outbound projection, the diamond ring layout, golden-ratio sizing or monochrome eyes (its only "recording" lines are about a user-supplied input recording). Fold-in now running; recheck the claims count, pages and checksums afterward.
- U1-4 [DAY-1 OPEN] JX-PPA-050 public civil-defense citation text (9 spec-source lines, 1 drawing label): keep or reword, the call.
- U1-5 [DAY-1 OPEN] Merge JX-PPA-047 into JX-PPA-045 or keep both (20 vs 19 filings, $65).
- U1-6 [NEW] Thin numeric build detail: JX-PPA-062 has 4 sized values (dimensions, powers, frequencies) in the whole spec, JX-PPA-063 has 6, JX-PPA-057 has 7, against 11 to 163 in the other packets. Add part sizes, operating ranges and example values for each claimed element before filing so the claims stay enabled; the Vision sweep numbers are a ready source for 062.

### Tier 2 - Medium, before filing or at nonprovisional (9)
Packets where the block is absent from the whole spec (screen). [NEW unless marked]
- U2-1 EMI, shielding or grounding: 18 of 19 electronics packets (present only in 050).
- U2-2 Calibration or tolerance: 15 of 20.
- U2-3 Fault, failover or safe-state mode: 15 of 20.
- U2-4 Maintenance, inspection or replacement: 15 of 20.
- U2-5 Diagnostics, telemetry or logging: 14 of 20.
- U2-6 Connectors, interfaces or mounting: 14 of 20.
- U2-7 Thermal handling in an electronics packet: 5 of 19 (046, 047, 051, 055, 062).
- U2-8 [DAY-1 OPEN] Claims that name filed applications by number in 6 packets (044, 045, 046, 047, 051, 053) and 062 claim 22 "the incorporated applications" without a number. Fine in a provisional; counsel may turn them into structural wording.
- U2-9 [DAY-1 OPEN] JX-PPA-050 thin stand-alone independents (claims 32 and 35) for counsel.

Build chain: all 20 packets carry staged build-chain wording (7 to 93 mentions each), so the today-to-advanced chain rule is present; 040 is the lightest (7).

### Tier 3 - Minor / housekeeping (8)
- U3-1 [DAY-1 OPEN, ACIS-144] 16 of 20 filing cards show pre-Phase-3 pages and claims; READMEs still call claims "rough placeholders". Refresh after the fold-in.
- U3-2 [DAY-1 OPEN] Placeholder lines: 048 section 6.15.7 (2 lines saying the claims are placeholders); 043 one margin line about assumed load inputs.
- U3-3 [NEW] JX-PPA-039 spec cites "FIG. 15" inside a quote from 64/209,179, while 039's own drawings stop at FIG. 12. Write it as "FIG. 15 of Application 64/209,179" so it is not read as a missing drawing.
- U3-4 [NEW] JX-PPA-055 drawing label carries the value 6880.7339 nits, which is not stated in the spec text. Add the value and its formula to the spec so the drawing and text match.
- U3-5 [DAY-1 OPEN] 33 non-upload support files in 9 packets carry restricted word lists (scan scripts, logs, older review PDFs). Includes 7 helper scripts in the src folders of 057, 062, 063 and 064 that are byte-identical to private copies. Not upload files; move or encode before any packet folder is shared.
- U3-6 [DAY-1 OPEN] The JX-PPA-052 folder (packet-B2-two-note-trumpet) README.md and FILING-CARD.md carry no vault marker and still read as an upload draft.
- U3-7 [DAY-1 OPEN] JX-PPA-040 legacy SHA256SUMS.txt and 6 older Dec 10 manifests fail; only SHA256SUMS-DEC11-v8.txt passes. Mark the old ones superseded.
- U3-8 [DAY-1 OPEN] JX-PPA-064 width 37.95 m (spec, source not opened) vs 38 m (Phase 2 page): cite or round to "about 38 m".

### Unfiled gap codes per packet
Codes as above plus MAINT maintenance and THERM thermal. "Sized values" counts numbers with units in the spec.

| Packet | Pages (spec+drawings) | Electronics | Sized values | Missing blocks (screen) |
|---|---|---|---|---|
| JX-PPA-039 | 38 | yes | 32 | FW, CAL, EMI |
| JX-PPA-040 | 45 | yes | 14 | FW, CAL, DIAG, EMI |
| JX-PPA-041 | 22 | yes | 19 | FW, CAL, FAULT, DIAG, EMI, MAINT |
| JX-PPA-042 | 21 | yes | 84 | FW, CAL, FAULT, DIAG, EMI, IFACE, MAINT |
| JX-PPA-043 | 32 | yes | 52 | FW, FAULT, DIAG, EMI, MAINT |
| JX-PPA-044 | 20 | yes | 19 | FW, CAL, FAULT, EMI, IFACE, MAINT |
| JX-PPA-045 | 17 | yes | 17 | FW, CAL, FAULT, DIAG, EMI, IFACE, MAINT |
| JX-PPA-046 | 19 | yes | 57 | FW, CAL, FAULT, DIAG, EMI, IFACE, THERM |
| JX-PPA-047 | 16 | yes | 11 | FW, DIAG, EMI, IFACE, MAINT, THERM |
| JX-PPA-048 | 32 | yes | 78 | FW, CAL, FAULT, DIAG, EMI, IFACE, MAINT |
| JX-PPA-049 | 22 | yes | 37 | FW, CAL, FAULT, DIAG, EMI, IFACE |
| JX-PPA-050 | 45 | yes | 59 | FW, CAL, FAULT, IFACE, MAINT |
| JX-PPA-051 | 27 | yes | 86 | FW, FAULT, DIAG, EMI, IFACE, MAINT, THERM |
| JX-PPA-053 | 29 | yes | 19 | FW, CAL, FAULT, DIAG, EMI, IFACE, MAINT |
| JX-PPA-054 | 24 | yes | 61 | FW, CAL, FAULT, EMI, IFACE |
| JX-PPA-055 | 19 | yes | 34 | FW, EMI, IFACE, MAINT, THERM |
| JX-PPA-057 | 15 | yes | 7 | FW, CAL, FAULT, DIAG, EMI, IFACE, MAINT |
| JX-PPA-062 | 18 | yes | 4 | FW, CAL, EMI, MAINT, THERM |
| JX-PPA-063 | 14 | yes | 6 | FW, CAL, FAULT, DIAG, EMI, IFACE, MAINT |
| JX-PPA-064 | 21 | no | 163 | FAULT, DIAG, MAINT |

## Bucket 3 - Private and sealed (pointer only)

Counts: Tier 1 4, Tier 2 6, Tier 3 4. Details stay in the private report in the trade-secret folder. Public-side facts only: 0 private files copied into the 20 packets apart from 51 blank SB/15A forms and the 7 helper scripts in U3-5; the 056 public marker is one neutral sentence.

## What is already being folded in (ACIS-144) vs new here
- Being folded in: firmware wording (U1-2), today's Vision results (U1-3), 6 claim-wording guardrails, Day-1 cleanups including filing-card refresh (U3-1), private permission lockdown.
- New here: conversion map and micro-cap plan (F1-2), official filing receipts and SB/15A records (F1-3, F1-4), chat-id exposure planning (F1-6), follow-on provisional for filed-family electronics and safety blocks (F2-1 to F2-7), foreign filing license and PCT decision (F2-8), thin numeric detail in 057, 062, 063 (U1-6), the Tier 2 engineering blocks in the packets (U2-1 to U2-7), and the 039 and 055 cross-reference fixes (U3-3, U3-4).

Work files: (per-document counts).
