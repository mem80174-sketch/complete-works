# ALL FILINGS PARTS / ASSEMBLY / FIRMWARE AUDIT - 2026-12-12

Prepared Saturday Dec 12, 2026 (America/Los_Angeles) for the project. Read-only audit. Nothing filed, sent or changed. WORDS-MASTER.txt (and its backups) were not opened.

## 1. Count of filed applications on record

- 35 filed USPTO provisional applications: 34 from the Patent Center receipt history (receipts 11/23/2026 to 12/01/2026) plus 64/218,343 (ET = , docket JG-2026-12-11, Patent Center 86051338, fee 65.00 USD).
- Sources: 09-new-ideas/filed-check-/PATENT-CENTER-RECEIPT-HISTORY-.csv (34 rows), IFW-RECEIPT-PREVIEW-.csv (34 rows, all PREVIEW_NOT_OPENED), FILED-CHECK-.csv (34 rows), DAY1-FULL-AUDIT-DEC11/FILED-APPS-INVENTORY.csv (34 rows), receipts/REDACTED_64218343_12-11-2026_N417.PDF and.PYMT.PDF (35th filing), receipts/USPTO-receipt-record-PN-9A and PN-9B.
- The 34 are: PPA-1 to PPA-6, PPA-FS-A to FS-G (7), PPA-14 to PPA-18 (5) = the original 18; then PPA-19, PPA-20A, PPA-20B, PPA-20C, PPA-20D, PN-3, PN-4 (PPA-21), PN-6, PN-7, PN-8A, PN-8BC, PN-8D, PN-8E1, PN-8E2, PN-9A, PN-9B = 16 more.
- Not in the earlier shorthand list but filed: PPA-20C (64/209,170), PPA-20D (64/209,236), PN-3 (64/209,221), PN-4 (64/209,213), PN-6 (64/209,228), PN-7 (64/209,246), PN-8BC, PN-8D, PN-8E1, PN-8E2.
- Not filed: JX-PPA-036 (PN-8H, held), PN-5A to PN-5D, and JX-PPA-039 to JX-PPA-064 (the 20 public packets in PHASE2-PUBLIC-REBUILD-DEC11/packets are NOT separate filings; they are summarized inside 64/218,343).
- The "40 Submissions" seen in Patent Center on Dec 4 is the 34 applications plus 6 AIA/122 customer-number submissions, not 6 new applications. Number 64/210,285 seen once is an OCR misread of 64/210,235 (per DAY1-AUDIT-SUMMARY.md).
- No newer filing ledger or receipt than the Dec 11 receipts was found in (newest receipt files dated).

## 2. What Dec 11 64/218,343 actually filed

Receipt: 3 documents. generatedADS86051338.pdf (5 pp, Application Data Sheet), COMBINED-FOLLOWON-PROVISIONAL-SPEC.pdf (23 pp), COMBINED-PROVISIONAL-DRAWINGS.pdf (6 pp). SHA-512 of the two PDFs on disk match the receipt digests (first 40 hex chars compared: spec 30f4776d..., drawings c951fe1e...), so the on-disk spec text is the filed text. The ADS PDF is not on disk (source text not found on disk; it holds no technical text).

Title: staged one-way optical gate, cargo-hull drag and stability stack, staged canal-lock ballast, duty-assigned wall textures, skyhook eddy-current and pad mounts, and keyed multi-channel sensor admission. Cover sheet data says "Related applications to name: None (standalone provisional)"; FULL-AUDIT-REPORT check 16 confirms no cross-reference section in the spec. Text scan found no application number of any earlier filing in the spec.

- Parts: YES for the 6 figure families. Paragraphs 0016, 0019, 0022, 0025, 0028, 0031 each say "the parts are:" with numbered parts (FIG. 1 to FIG. 6). There is NO bill of materials or parts-list table. The 20 JX-PPA-039 to 064 family summaries (paragraphs 0034 to 0073) carry only a 3-stage build chain each (Stage 1 today / Stage 2 upgrades / Stage 3 advanced); their BOMs exist only in the unfiled packets on disk.
- Assembly: NO. The words "assembly order", "assembly steps" or an assembly drawing do not appear. The only hit for "assembl" is "calibration at assembly" inside paragraph 0074. So the earlier statement that this filing has an assembly section is not supported by the filed text; it has per-family 3-stage build chains instead.
- Firmware/electronics block: YES, one paragraph, 0074 "ELECTRONICS AND SAFETY": firmware with a signed image and fixed boot order; calibration at assembly and on a schedule against a reference standard; single-point ground, shielded sensor leads and bleed path to earth for EMI control; a safe state for failed admission check, out-of-range reading or lost heartbeat; diagnostics logging each check with self-test at power-up; keyed, latched connectors on vibration-rated mounts. It applies to "every powered embodiment" described in that same spec only.
- Backfill of earlier applications: NONE. It names no earlier application, claims no relationship, and none of the 34 earlier specs mention 64/218,343 (they were filed before it). It adds this block only to its own subject matter.
- Game console: the words game console, gaming console, video game or game cartridge do not appear in the Dec 11 spec or in any other filed spec text (the console work is not in any filed application on record).

## 3. Method and limits

- Scanned the on-disk spec text (pdftotext) of all 35 filed specs for: parts list / bill of materials / "the parts are" / "where it goes" tables; assembly order, assembly steps, sub-assemblies, exploded or assembly drawings; firmware, boot order, calibration, EMI, grounding, safe state / fail-safe, self-test / power-up / diagnostics, keyed or latched connectors. Read context for borderline hits.
- Cross-checked the 18 originals against 09-new-ideas/run-pick5-/PARTS-ASSEMBLY-GAP-LIST-.md (all 18: parts list in filed text = NO).
- Drawings-only PDFs were not text-scanned; "assembly drawing" claims below come from the spec text that lists them.
- Filed-file identity: byte-verified only for 64/218,343 (SHA-512 vs receipt) and PPA-17 (SHA in the filing index). For PPA-16, PPA-18, PPA-19, PPA-20A, PPA-20B, PPA-20C, PPA-20D, PN-3, PN-4, PN-6, PN-7, PN-8x, PN-9A the on-disk spec is the packet copy that the filing log points to, but the log does not record a SHA, so which exact file was uploaded is inferred, not recorded (PPA-20C v1 vs v2 is the least certain). The official Patent Center submission-receipt PDFs for the 34 earlier filings are not on disk (previews never opened); only the CSV rows exist.
- Build-detail filings 20A/20B/20C/20D label their assembly orders and groupings as PROPOSED / optional design choice where the earlier filed text did not state an order.

## 4. Per-application table (34 earlier filings)

Key: P = parts list / BOM; A = assembly order or steps; F = firmware / boot order / calibration / EMI-grounding / safe state / power-up diagnostics / keyed connectors block.
"own" = in the filing's own text. "via X" = supplied by a later filed build-detail application that names this one and incorporates it by reference.

| Filing | App no. | P | A | F |
|---|---|---|---|---|
| PPA-1 | 64/204,907 | none own; via PPA-20A sec 2 | none own; via PPA-20A (8 steps) | none |
| PPA-2 | 64/204,951 | none own; via PPA-20A sec 3 | own flow S1-S7 (making order); plus 20A | none |
| PPA-3 | 64/204,976 | none own; via PPA-20A sec 4 | own flow S1-S7 (making and assembling); plus 20A | none |
| PPA-4 | 64/204,991 | none own; via PPA-20A sec 5 | none own; via PPA-20A (6 steps) | none |
| PPA-5 | 64/205,008 | none own; via PPA-20A sec 6 | one sentence own; via PPA-20A (6 steps) | none |
| PPA-6 | 64/205,021 | none own; via PPA-20A sec 7 | claim 11 own; via PPA-20A (S1-S6) | none |
| PPA-FS-A | 64/205,038 | none own; via PPA-20A sec 8 | none own; via PPA-20A (11 steps) | none |
| PPA-FS-B | 64/205,050 | none own; via PPA-20B sec 2 | none own; via PPA-20B | none |
| PPA-FS-C | 64/205,061 | none own; via PPA-20B sec 3 | none own; via PPA-20B | none |
| PPA-FS-D | 64/205,065 | none own; via PPA-20B sec 4 | none own; via PPA-20B | none |
| PPA-FS-E | 64/205,075 | none own; via PPA-20B sec 5 | one sentence plus claim 19 own; via PPA-20B | none |
| PPA-FS-F | 64/205,084 | none own; via PPA-20B sec 6 (thin: about 9 part rows, no table) | none own; via PPA-20B | none |
| PPA-FS-G | 64/205,090 | none own; via PPA-20B sec 7 | none own; via PPA-20B | none |
| PPA-14 | 64/205,094 | none own; via PPA-20C sec 14 | none own; via PPA-20C (proposed order) | scattered only: "failsafes", "self-diagnostics" in one sentence |
| PPA-15 | 64/205,101 | none own; via PPA-20C sec 15 | none own; via PPA-20C (proposed order) | scattered only: fail-safe dead-man lock, self-diagnostics (safety software, not hardware boot/EMI/connectors) |
| PPA-16 | 64/205,358 | none own; via PPA-20C sec 16 | none own; via PPA-20C | none |
| PPA-17 | 64/206,028 | none own; via PPA-20C sec 17 | FIG. 59 make-and-test method own; plus 20C | scattered only: lane calibration, self-test before tiling |
| PPA-18 | 64/206,175 | none own; via PPA-20C sec 18 | none own; via PPA-20C | none |
| PPA-19 | 64/209,179 | own tables (12 hits); plus PPA-20D | own site build order (steps 1 to 9 in text); plus PPA-20D | scattered only: control layer "firmware" as an implementation option, fail-safe harness, calibrate bought tools |
| PPA-20A | 64/209,196 | own (24 hits, about 48+25+32+31+26+29+170 part rows across sec 2-8) | own (85 hits, ordered steps per section) | scattered only: EMI shielding in one table row, latch self-test |
| PPA-20B | 64/209,206 | own (15 hits, sec 2-7) | own (68 hits) | scattered only: latch built-in self-test |
| PPA-20C | 64/209,170 | own (12 hits, sec 14-18) | own (275 hits, "Assembly order (proposed)") | none found |
| PPA-20D | 64/209,236 | own (parts list sec 2) | own (proposed assembly orders A to G, for PPA-19 subject only) | scattered only: control-layer "firmware" option, calibrate step, self-diagnostic harness |
| PN-3 | 64/209,221 | own (parts list, exploded view FIG. 1) | own (assembly sequence flow sheet FIG. 8, ten steps; assembly drawings A1, A2) | none |
| PN-4 (PPA-21) | 64/209,213 | own (parts list, 58 parts, 16 families) | own (ordered assembly per family, 16 steps, 16 sub-assemblies) | none |
| PN-6 | 64/209,228 | own (parts list) | own (assembly sequence FIG. 9, ten steps; assembly drawings) | scattered only: diagnostics (2 hits) |
| PN-7 | 64/209,246 | own (parts list) | own (assembly drawings; sequence) | none |
| PN-8A | 64/209,401 | partial: numbered parts inline with placement ("placed under each rack corner"); no BOM table; refers to parts lists of incorporated earlier applications | partial: generic 6-step "Assembly" section and FIG. 45 order common to all sections; no per-section order | scattered only: "firmware tables" for burst timers |
| PN-8BC | 64/209,404 | partial (same pattern) | partial (generic steps, FIG. 33) | none |
| PN-8D | 64/209,407 | partial (same pattern) | partial (generic steps, FIG. 57) | none |
| PN-8E1 | 64/209,409 | partial (same pattern) | partial (generic steps, FIG. 21) | none |
| PN-8E2 | 64/209,410 | partial (same pattern) | partial (generic steps, FIG. 13) | none |
| PN-9A | 64/210,233 | own: numbered "Parts of the unit, top to bottom" list plus materials table; no BOM table | own: 10-step assembly method, FIG. 14 | none |
| PN-9B | 64/210,235 | own: "Parts." list for path A and path B, parts item 9362, subassemblies | own: module assembly in order (6 steps), test (5 steps) | none |

Firmware/electronics block (all seven items together) appears in NONE of the 34 earlier filings. Searches for "boot order", "signed image", "safe state", "single-point ground", "keyed, latched" found them only in 64/218,343 and its unfiled packet files.

## 5. Answers grouped as requested

### A. Already complete on parts, assembly AND firmware/electronics
- None of the 35. 64/218,343 has the firmware block and figure part lists but no assembly order. No earlier filing has the firmware block, and no filed follow-on backfills it.

### B. Has parts and assembly (own or via a filed follow-on), missing the firmware/electronics block
B1. Parts and assembly in full (own or via filed build-detail, 29 filings): PPA-1, PPA-2, PPA-3, PPA-4, PPA-5, PPA-6, PPA-FS-A (via PPA-20A); PPA-FS-B, FS-C, FS-D, FS-E, FS-F, FS-G (via PPA-20B; FS-F is thin, see C); PPA-14, PPA-15, PPA-16, PPA-17, PPA-18 (via PPA-20C); PPA-19 (own plus PPA-20D); PPA-20A, PPA-20B, PPA-20C, PPA-20D; PN-3, PN-4, PN-6, PN-7; PN-9A, PN-9B. (13 originals via 20A/20B + 5 via 20C + PPA-19 + 20A to 20D + PN-3, 4, 6, 7 + PN-9A, 9B = 29.)
B2. Partial parts and assembly (generic assembly order, inline numbered parts, no BOM table), missing firmware block (5 filings): PN-8A, PN-8BC, PN-8D, PN-8E1, PN-8E2. They incorporate the 18 originals and 20A to 20D by reference.
Backfills that DID happen (parts and assembly only): PPA-20A (for PPA-1 to 6 and FS-A), PPA-20B (for FS-B to FS-G), PPA-20C (for PPA-14 to 18), PPA-20D (for PPA-19). PN-8A is not a parts or assembly backfill of the originals; it adds a generic assembly section only. 64/218,343 backfills nothing.
Caveat: these backfills are separate provisionals that name and incorporate the originals by reference; the originals' own filed text is unchanged. Whether the combined set is read together is a matter for the later non-provisional; counsel should confirm.

### C. Still missing something that no filed application backfills
- Firmware/electronics block (firmware, boot order, calibration, EMI-grounding, fault safe state, power-up diagnostics, keyed connectors): missing from all 34 earlier filings. Scattered partial mentions exist (see table) but no dedicated block.
- Assembly order for 64/218,343's own subject matter (6 figure families and 20 summarized families): not filed anywhere.
- BOM or parts-list table for the 20 summarized families in 64/218,343 (JX-PPA-039 to 064): only in unfiled packets on disk; filed text has 3-stage build chains only.
- Per-section parts list or per-section assembly order for PN-8A, PN-8BC, PN-8D, PN-8E1, PN-8E2: generic only.
- PPA-FS-F: build-detail backfill in PPA-20B sec 6 is thin (about 9 part rows, no parts table).
- Console: the American console and its controllers, screen, keyboard, cooling and 150.0 mm Hex Cupola are not in any filed application text found.

### D. Source text not on disk
- Official Patent Center submission receipts / filed PDFs for the 34 earlier filings: not found on disk (only CSV rows, and one-page records for PN-9A and PN-9B). Spec text used is the local packet copy.
- Exact uploaded-file identity not recorded (no SHA in the filing log): PPA-16, PPA-18, PPA-19, PPA-20A, PPA-20B, PPA-20C (v1 vs v2 unclear), PPA-20D, PN-3, PN-4, PN-6, PN-7, PN-8A, PN-8BC, PN-8D, PN-8E1, PN-8E2, PN-9A. Byte-verified: 64/218,343, and PPA-17 (SHA in index).
- Dec 11 Application Data Sheet PDF (generatedADS86051338.pdf): not on disk.
- No application is missing its spec text on disk: all 35 specs were read.
