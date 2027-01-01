# INDEPENDENT CROSS-AUDIT - STANDALONE CATCH-UP PROVISIONAL - 2026-12-12

Prepared Saturday Dec 12, 2026 (America/Los_Angeles). Read-only audit of:
- STANDALONE-CATCHUP-SPEC.pdf (93 pages, Letter, 280,033 bytes)
- STANDALONE-CATCHUP-DRAWINGS.pdf (5 sheets, Letter, 52,904 bytes)
- STANDALONE-CATCHUP-SPEC.md (line-level traceability only)

Nothing was filed, sent, edited or deleted. WORDS-MASTER.txt and its backups were not opened. Sealed content is referred to by paragraph, row numeral and category only; no sealed mechanism is restated here.

## 0. Method

1. Text extracted from both PDFs with pdftotext (raw and -layout). All checks below run on the PDF text; the .md was used only to read table rows and headings.
2. Filed corpus: pdftotext of all 35 filed specs (paths from filed-check-/FILED-CHECK-.csv for the 34, plus PHASE2-PUBLIC-REBUILD-DEC11/COMBINED-FOLLOWON-PROVISIONAL/COMBINED-FOLLOWON-PROVISIONAL-SPEC.pdf for 64/218,343). All 35 extracted with text.
3. Verbatim-leak test: every 6-word shingle of the catch-up text (27,964) was compared with the filed corpus and the 20 public packets (PHASE2 packets/*.md). The 16,617 shingles found in neither (new wording, mostly Section 1 and the new BOM / assembly tables) were then intersected with: 2,336 sealed / private / nuclear files (trade-secrets-private, nuclear-private, every 09-new-ideas path named sealed, vault, held, private or syldrun) and 189 unfiled files (private-concepts console tree, packet-385-ai-vision, ppa-386-lanes-draft, PN-8H, PN-5, and every other unfiled specification PDF under 09-new-ideas).
4. Term test: case-insensitive regex (substring and word-boundary) for the full term lists in the brief, each hit mapped to its paragraph number and tagged as already present in filed text or not.
5. Vaulted 056 test: words and 3-word sequences unique to the vaulted 056 specification (not in any filed spec or public packet) compared with the catch-up text.
6. Traceability: every Section 2 and Section 3 heading compared with the filed text of its own family.

## 1. Sealed / private / nuclear leak check

Verbatim leak: 0. After the filed-text check, the only new-wording shingles shared with a sealed-tree file are the family label list "PN-8A, PN-8BC, PN-8D, PN-8E1, PN-8E2" (5 shingles, labels only, also in a counsel cleanup note). No sentence of new wording was copied from any sealed, private or nuclear file.

Vaulted family 056: 0 hits. "JX-PPA-056" does not appear; the only "056" string is the paragraph marker [0056]. 0 of 39 words unique to the 056 spec appear; the 11 shared 3-word sequences are generic ("using today s equipment", "is a diagram", "or cold plate").

Term hits (nuclear, weapons, religious, Syldrun, HoldGate, capsule, crystal, top-tier, tier-A, tier-S, classified, secret, vault): 0 real hits. Word "sealed" hits only "sealed storage cells" / "sealed steel cells" (paras 0024-0026, 0046, hardware wording). "tiers" hits only the build-chain tiers. "trap" hits paras 0040-0042 are an optical reject-port trap / absorber (plain trapping, allowed). "arms" hits are robot arms / "arms/tools storage" (already in filed PN-8BC). "jammed" is a jammed road of bits.

Judgment items (already present in filed PN-8 text, so not new disclosure, but each re-states a label or name that sits in the sealed tree; recommend removing from this catch-up since nothing is lost):
- S1. Para 0160, row 5897: a one-line chain-version placeholder naming the seed concept behind the vaulted family 056. Present word-for-word in filed PN-8BC. No added detail. Recommend delete row 5897.
- S2. Paras 0160 (row 5886 area, "TS-M01..M10"), 0216 (row 5916, "TS-M06"), 0221 (PN-8E2 section H5 heading, "(TS-M02)"): trade-secret material codes. Codes only, no recipe. In filed PN-8BC / PN-8E1 / PN-8E2. Recommend strip the "TS-Mxx" labels (heading can read "Prism-face spacer against light interference").
- S3. Para 0216, row 5903: names a making method whose name appears in 24 trade-secret files ("named only" in the row). In filed PN-8BC. Recommend delete row 5903 (and optionally neighbor row 5904).
- S4. Paras 0011 and FIG. 1: "immutable boot ROM serving as hardware root of trust" plus OTP key-hash store. This is standard public secure-boot practice and was the basis of filed 64/218,343 para 0074. The private lifecycle / root-of-trust file in trade-secrets-private has zero verbatim overlap, and its private items (attestation, measured boot, key hierarchy, split custody, zeroization, tamper, decommissioning) have 0 hits. Leave as is; counsel may glance.

Exact count: 0 sealed / nuclear leaks of new text; 4 judgment items (S1-S4), 3 of them recommended scrubs (S1, S2, S3), all already in filed PN-8 text.

## 2. Unfiled concepts leak check (console, #385, #386, others)

Console: 0 hits. 0 shingle overlap with the 28 private-concepts console files. Terms console, cupola, hex cupola, morph, tank controller, companion screen, split keyboard, OCuLink, Valve, Pick Your Play, HDMI, DisplayPort, kickstand, handheld, 8-button, joystick: 0 hits in spec and drawings. Two false positives: "cartridge" (para 0216, row 4950, a replaceable emitter cartridge in a vacuum module, filed PN-8E1 chain row) and "games" (para 0173, "DOS games" in the filed PN-8D section 38 heading).

#385 AI vision: 0 leaks. Para 0075 heads family JX-PPA-062 "AI vision change-gate ...", whose title is verbatim in filed 64/218,343; its BOM comes from the public 062 packet. Only shared shingle with packet-385: "returns to the last image that passed" (para 0013, generic firmware rollback wording that also appears in 19 other packets).

#386 sand lanes: 0 leaks. "sand", "sand lane", "386": 0 hits. Only overlap is the same generic rollback phrase.

PN-8H (JX-PPA-036, held, unfiled) and PN-5A-5D: 0 leaks. PN-8H overlaps are the family label list and "control layer selects the C, M or P", which is also in filed PN-8A / 8BC / 8D.

Exact count: 0.

## 3. 35-filing gap check and standalone check

Standalone: confirmed. Cover text and para 0002 state "Related applications: None (standalone)" and that no other application is incorporated by reference. Prior application numbers (64/..., 63/...): 0. "incorporat" hits are only those two disclaimers plus one filed chain row ("would incorporate the making", para 0223). "priority" hits are technical (priority burst timer, priority carrier). Family labels (JX-PPA-0xx, PN-8x, PPA-FS-F) remain as internal identifiers, disclaimed in para 0002 as not citations.

Gaps from ALL-FILINGS-PARTS-ASSEMBLY-FIRMWARE-AUDIT-2026-12-12.md, as addressed in the PDF text:
1. Firmware / electronics / safety block for powered hardware classes: ADDRESSED. Section 1, subsections 1.1-1.7 all present in the PDF (signed image and fixed boot order; calibration; EMI and grounding; safe state; power-up self-test and logging; keyed latched connectors; hardware-class interface matrix), plus 1.8-1.10 (master sequence, build-chain interface, mounting stackup) and FIG. 1-5 (61 drawing numerals, all found in Section 1 text). Nuance: being standalone, it names no earlier application, so it is a new self-contained disclosure dated today; it does not amend the 34 earlier texts. Linking is for counsel at the non-provisional stage.
2. Assembly + full BOM for the 20 clean families of 64/218,343: ADDRESSED. 20 families (039-055, 057, 062, 063, 064), 92 BOM rows, 20 assembly sequences, 20 three-stage build chains. All 20 titles verbatim in filed 64/218,343. Family 056: EXCLUDED (confirmed).
3. Assembly + parts tables for the 6 figure families: ADDRESSED. A-F with 15, 17, 16, 12, 14, 18 parts rows and one assembly sequence each.
4. PN-8 per-section BOM + assembly:
   - PN-8A: 35 sections, 109 BOM rows, per-section assembly, plus 8 chain-version rows. ADDRESSED.
   - PN-8BC: 24 sections, 72 BOM rows, plus 83 chain-version rows. ADDRESSED.
   - PN-8D: 48 sections, 144 BOM rows. ADDRESSED.
   - PN-8E1: 0 sections, 0 BOM rows, 192 chain-version rows, only generic assembly wording (3 mentions). PARTIAL. Filed PN-8E1 itself is a list of chain versions (about 214 numeral rows), so there were no sections to table; the catch-up lists the versions but gives no per-version BOM or assembly order.
   - PN-8E2: 1 section (H5) with 6 BOM rows, plus 112 chain-version rows. PARTIAL in the same way for the chain versions.
   - All 108 section headings trace to the filed text of their own family.
5. PPA-FS-F expanded parts table and assembly: ADDRESSED. 23-row parts table (numerals 960-984), 6 assembly steps, 3 verification steps.

Count: 6 of 7 gap items addressed in full; 1 partial (PN-8E1 / PN-8E2 chain versions have lists but no per-version BOM or assembly). About 16 PN-8 sections and their 48 rows and 72 versions were left out on purpose as sensitive; this audit did not re-derive that omitted list, it only confirmed that what remains has no sealed or nuclear content.

Still open (not in this packet, not fixable here): official Patent Center receipts for the 34 earlier filings are not on disk; exact uploaded-file identity is unrecorded for most of them (carried over from the 35-filing audit).

## 4. Formatting and USPTO check

- Sheets: 93 spec + 5 drawings = 98 (<= 100).
- Paragraphs [0001]-[0230], sequential, no gaps or duplicates. Abstract 143 words (<= 150).
- Non-ASCII characters: 0 (PDF text of both files and the .md). Em dashes 0, en dashes 0.
- Claims section: 0 ("What is claimed" / "Claims" heading absent).
- Fonts embedded (DejaVu Serif / Sans subsets). PDF metadata: Author the project; Creator and Producer blank; no tool or AI names.
- PII: 0 street address, phone, email, birth date, 1985, July 18, CalFresh, SSA, ORCID, customer number. Only "California" (inventor city of residence on the cover line, normal for a provisional). The one "41" hit is "Page 41 of 93". The address-pattern hits are part numbers ("1418 hydraulic-ram drive pipe", "4034 closed circle tunnel", "5070 independent drive shaft", "5926 Split drive").
- AI / chat artifacts: project-tooling, review, project-tooling, ChatGPT, Claude, OpenAI, HELD, LAWYER-HELD, "not filed", tNNNNu, ref-item-, first-person I / my / me, "the": 0 hits. Verdict words: 0.

Rough wording to scrub (all inherited from filed PN-8 text; not legal blockers for a provisional, but they read as notes):
- R1. "(picked; adopted pick]" bracket tags: 5 rows, paras 0216, 0223.
- R2. "it is the only shared processor core": para 0199 (PN-8D section 214 heading).
- R3. "Card 1" / "Card 2" internal labels: 10 hits, paras 0118, 0129, 0189, 0191, 0192, 0216.
- R4. "whatever" 10 hits (paras 0154, 0160, 0177, 0191, 0200, 0216, 0223); "maybe" 6 (0114, 0160, 0203, 0208, 0216); stray "u" fragments 2 (0129, 0216); "this is to be checked" (0160, 0190); "lighting sprites read as lightning sprites" (0107); internal "#NN" row references (e.g. #30, #50, #285) and "HPC1".
- R5. About 85 chain-version table cells are cut mid-word near 150 characters (examples: row 4941 "join on si", row 4800 "convex lens - u"); same cut exists in the filed source text.
- R6. "bypassing the DMZ" in the PN-8D section 38 heading (para 0173): security-evasion phrasing; consider neutral wording.
- R7. Brand: "Carvana-style" (paras 0116, 0129), from filed PN-8A.

## 5. Bottom line

- Sealed / private / nuclear: 0 leaks of new text. 3 recommended scrubs of already-filed labels (S1 row 5897 para 0160; S2 TS-Mxx codes paras 0160, 0216, 0221; S3 row 5903 para 0216), 1 note (S4 root of trust, generic).
- Unfiled (console, #385, #386, PN-8H, PN-5): 0 leaks.
- Standalone: confirmed. Gaps: 6 of 7 addressed in full, 1 partial (PN-8E1 / PN-8E2 chain versions listed without per-version BOM or assembly).
- Formatting: 98 sheets, pure ASCII, 0 dashes, 0 claims, 0 PII, 0 AI / chat names; rough-note wording R1-R7 listed above.

Working files (not part of the packet): (s1.py-s5.py, extracted text, overlap JSON).
