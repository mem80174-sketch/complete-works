# FILING SUMMARY - Standalone Catch-Up Provisional (Parts, Assembly, Firmware)

Prepared Saturday Dec 12, 2026 (PT) for the project (sole inventor). Nothing has been filed, paid, or sent.

- Attorney Docket Number: JX-PPA-065-CATCHUP (also printed in the specification cover block)
- Related applications: None (standalone). No earlier application is incorporated by reference, and no application numbers appear in the text.
- Entity: Micro Entity (set in Patent Center at upload).

## Files
- STANDALONE-CATCHUP-SPEC.pdf - specification, 94 pages, Letter, 1-inch margins, DejaVu fonts embedded, running "Page X of 94", paragraphs [0001]-[0241], abstract 143 words, no claims section.
- STANDALONE-CATCHUP-DRAWINGS.pdf - 5 sheets, FIG. 1-5, black and white line drawings, sheet numbers 1/5-5/5.
- STANDALONE-CATCHUP-SPEC.md - Markdown source of the specification.
- CHECKSUMS.txt (SHA-512), HYGIENE-VERIFY-RESULT.json (automated check output).
- Total sheets uploaded (spec + drawings) = 94 + 5 = 99, which is under the 100-sheet application size fee limit.

## Sections
1. Section 1 - firmware, electronics and safety architecture: signed boot, calibration, EMI/grounding, hardware safe state, POST and logging, keyed connectors, an interface matrix for 6 hardware classes, plus FIG. 3/4/5 descriptions.
2. Section 2 - all 20 public families (JX-PPA-039 to 064, without 056, which is vaulted): 92 BOM rows, 20 assembly sequences (70 source steps plus verification), 20 build chains; also 6 figure families, each with a parts table and an assembly sequence (numbered 1100-1634).
3. Section 3 - PN-8A (35 sections, 109 parts rows, 8 chain versions), PN-8BC (24 / 72 / 82), PN-8D (48 / 144 / 0), PN-8E1 (188 chain versions in 7 hardware subsystem groups G1-G7: thermal and fluidic 22, electrical and power 22, mechanical, enclosure and mobility 41, optical and sensing 24, compute, memory and control 40, materials and fabrication 14, site, water and infrastructure deployment 25; each group with a parts table, a numbered assembly sequence and verification steps), PN-8E2 (1 / 6 / 112), and PPA-FS-F (23-part table, 6-step assembly, 3-step verification).

## Hygiene
- Checked by script on the MD and on pdftotext output of both PDFs. Results: 0 non-ASCII characters, 0 em dashes, 0 en dashes, 0 banned verdict words, 0 sealed or sensitive terms, 0 claims headings, 0 application numbers, 0 phone numbers or street addresses, and no AI-tool attributions.
- Content withheld from the source as sealed, sensitive or internal: PN-8A 8 sections, 24 parts rows and 4 chain versions; PN-8BC 12 chain versions; PN-8D 8 sections and 24 parts rows; PN-8E1 38 chain versions; PN-8E2 14 chain versions.
- Every packet BOM cell, every assembly step and every decimal value was matched word for word against the source.

## Upload notes
Upload the spec PDF as "Specification" and the drawings PDF as "Drawings-only black and white line drawings". Set Micro Entity and enter the docket number. Save the acknowledgement receipt before payment and the payment receipt after.

## Final edits applied (Dec 12, 2026, PT)
- Safety scrubs: S1 (row 5897 deleted), S2 (trade-secret material code labels stripped, including the PN-8E2 H5 heading), S3 (row 5903 deleted).
- Rough-wording polish: internal pick tags, solving-card labels, chat turn tags, internal # row references, stray conversational words, the "only core" phrase, brand name and network-zone phrasing replaced; chain lines that were cut mid-word in the source were trimmed back to the last whole word.
- PN-8E1 regrouped into 7 hardware subsystem groups with parts tables, assembly sequences and verification steps.
- Docket JX-PPA-065-CATCHUP set.

## Second scrub (Dec 12, 2026, PT)
- Rows 5904, 5944 and 5946 deleted from the PN-8E1 group tables and from every numeral list. PN-8E1 now has 188 chain versions (group G6 materials and fabrication: 14).
- The internal tag "(named only)" was also removed from row 6080, which stays in the PN-8E2 table. Row 5995 still reads "deep-sea named only if sensitive" (not approved for change).
- Spec stays at 94 pages; 94 + 5 drawings = 99 sheets.

## Row 5995 trim (Dec 12, 2026, PT)
- Row 5995 (PN-8E1) now reads "mining surface underground quarry"; "; deep-sea named only if sensitive" removed. "named only" and "if sensitive" now count 0 in the Markdown and both PDFs.
- Spec stays at 94 pages; 94 + 5 drawings = 99 sheets.

## Row 5995 wording (Dec 12, 2026, PT)
- Row 5995 (PN-8E1) now reads "mining surface, underground, quarry, and deep-sea", as chosen. "named only" and "sensitive" count 0 in the Markdown and both PDFs.
- Spec stays at 94 pages; 94 + 5 drawings = 99 sheets.
