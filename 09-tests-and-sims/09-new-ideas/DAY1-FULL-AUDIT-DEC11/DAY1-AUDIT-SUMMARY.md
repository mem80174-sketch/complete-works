# Day-1 Full Audit - Friday, Dec 11, 2026 (America/Los_Angeles)

Phase 4 of the Dec 11 overnight pipeline. Strictly read-only: no packet, spec, drawing, filing card, filed record or private file was edited, moved or re-permissioned. Nothing was filed, signed, emailed, posted, uploaded or paid. The master words file was not opened. Every count below was read from disk this morning (pdfinfo, pdftotext, sha256sum -c, direct text scans).

## Bucket 1 - The 21 unfiled public packets

Packets: JX-PPA-039 to 051 (040 is #386), 053 to 057, 062 (#385), 063 (#450), 064. Full per-packet table: UNFILED-21-AUDIT.csv.

**What was checked directly on disk**
- Spec PDF and drawings PDF: 21 of 21 exist and open in pdfinfo and pdftotext.
- Pages: 510 pages across all 21 (spec plus drawings). Smallest JX-PPA-056 and JX-PPA-063 at 14; largest JX-PPA-040 and JX-PPA-050 at 45. All 21 are under 100 pages, so no size fee applies.
- Claims: the claim count in each rebuilt spec PDF equals PACKET-BUILD-SUMMARY.csv and the spec source in 21 of 21 (481 claims in total, 59 independent). Spec pages, drawing pages and the spec PDF SHA-256 also equal the summary in 21 of 21.
- Long dashes: 0 em or en dashes in all 21 spec sources, all 21 spec PDFs and all 21 drawings PDFs.
- Checksums: the current manifest passes sha256sum -c in 21 of 21. JX-PPA-040: SHA256SUMS-DEC11-v8.txt passes 183 of 183; its legacy SHA256SUMS.txt still fails on FILING-CARD.pdf, FILING-CARD.md and README.md, and its 6 older Dec 10 manifests also fail on FILING-CARD.pdf (plus RUNS-DEC10.md and PRIOR-ART-CHECK-JX-PPA-040.md in SHA256SUMS-DEC10.txt).
- Backups: backups/pre-phase3-claims-20261211/ exists in 21 of 21 (4 or 5 files each).
- Upload files (spec PDF plus drawings PDF) scanned for sealed or private terms and personal data: 0 in 20 of 21, and 0 personal data in all 21. JX-PPA-050 is the one exception, and it is public text (see decision 1).
- Private files copied into public folders: 0. None of the 2595 public files in the 21 packets and the 3 Phase 1 to 3 report folders is byte-identical to any of the 1937 private files, and no public file name carries a sealed word.
- Filed-number cross-check: every packet lists all 34 filed applications. 1042 filed-number mentions in the 21 spec sources; 0 point to a number outside the 34-application inventory; 835 name-to-number pairs (for example "PN-8A: U.S. Provisional Application No. 64/209,401") checked, 0 mismatched. The only odd number seen anywhere, 64/210,285, is an OCR misreading of 64/210,235 inside a screenshot text file in aia122-/look-; it is in no packet.

**USPTO fee if all are filed as micro entity provisionals ($65 each, no size fees):**
- 21 x $65 = **$1,365**
- 20 x $65 = **$1,300** if 047 merges into 045

**Decisions waiting for project (nothing was changed)**
1. JX-PPA-050 civil-defense shelter text. Phase 3 called it 3 lines. The disk shows more: 9 lines of the spec source (14 lines in the spec PDF, 1 label in drawing FIG-12) carry this public shelter material: the Kearny ORNL-5037 citation and its halving-thickness figures, the FEMA TR-87 citation and its protection-factor figures, the second-use shelter sentence, and the matching background and summary sentences. It is public civil-defense science, not sealed work. Keep it, or reword it.
2. Merge JX-PPA-047 into JX-PPA-045, or keep both ($65 difference).
3. JX-PPA-064 width: the spec table says about 37.95 m (source row marked LISTING, not opened); the Phase 2 Engineering page shows 38 m. Cite the source or change to about 38 m.
4. JX-PPA-050 thin stand-alone independents: claim 32 (building a city upward with existing buildings as struts) and claim 35 (stand-alone elevator-bin waste-to-fuel factory). Counsel to weigh.
5. Claims that name filed applications by number (fine in a provisional; counsel may turn them into structural wording later): JX-PPA-044 c20(64/210,233); JX-PPA-045 c11(64/209,179) c16(64/209,179); JX-PPA-046 c11(64/209,179+64/209,410); JX-PPA-047 c5(64/205,061) c6(64/209,179) c11(64/209,407) c14(64/205,061+64/209,179); JX-PPA-051 c14(64/204,976+64/209,179) c28(64/209,213) c30(64/204,976+64/209,179); JX-PPA-053 c3(64/209,221) c4(64/204,991+64/206,028) c9(64/206,028) c10(64/205,038) c11(64/209,179) c12(64/206,028+64/209,221). JX-PPA-062 claim 22 refers to "the incorporated applications" without a number.

**Polish items found (not changed)**
6. Stale filing cards: 16 of 21 filing cards still show pre-Phase-3 numbers (JX-PPA-039 card 25 pages / 26 claims vs now 26 pages / 30 claims, JX-PPA-040 card 25 pages / 80 claims vs now 27 pages / 85 claims, JX-PPA-041 card 12 pages / 12 claims vs now 13 pages / 14 claims, JX-PPA-042 card 13 pages / 12 claims vs now 13 pages / 14 claims, JX-PPA-043 card 20 pages / 32 claims vs now 21 pages / 35 claims, JX-PPA-044 card 12 pages / 23 claims vs now 12 pages / 24 claims, JX-PPA-045 card 10 pages / 17 claims vs now 10 pages / 18 claims, JX-PPA-046 card 11 pages / 17 claims vs now 11 pages / 19 claims, JX-PPA-047 card 8 pages / 14 claims vs now 9 pages / 15 claims, JX-PPA-048 card 18 pages / 19 claims vs now 19 pages / 28 claims, JX-PPA-051 card 16 pages / 30 claims vs now 17 pages / 37 claims, JX-PPA-053 card 21 pages / 12 claims vs now 21 pages / 13 claims, JX-PPA-054 card 13 pages / 16 claims vs now 13 pages / 18 claims, JX-PPA-057 card 7 pages / 7 claims vs now 8 pages / 10 claims, JX-PPA-062 card 11 pages / 22 claims vs now 11 pages / 24 claims, JX-PPA-063 card 7 pages / 6 claims vs now 7 pages / 9 claims). Only JX-PPA-049, JX-PPA-050, JX-PPA-055, JX-PPA-056, JX-PPA-064 match today. READMEs still describe claims as "rough placeholders".
7. JX-PPA-040 upload risk: FILING-CARD.md "Upload 1" still names JX-PPA-040-specification-v5-dec10.pdf (25 pages, 80 claims); the current spec is v8 (27 pages, 85 claims) and the drawings are v5. The folder also holds an unversioned JX-PPA-040-specification.pdf and JX-PPA-040-drawings.pdf whose SHA-256 differ from v8 and v5, specs v2 to v7, 8 REVIEW-COMBINED PDFs and CLAIM-REVIEW.pdf. The folder has no blank PTO-SB-15A (the other 20 have one).
8. Stale "placeholder" wording: JX-PPA-048 section 6.15.7 heading and one sentence still say the claims are placeholders (2 mentions). JX-PPA-043: the only "placeholder" line on disk is about ASSUMED load inputs in a margin template, not the claims (the Phase 3 binder note on 043 does not match the disk).
9. Non-upload support files inside packet folders carry sealed term lists or a sealed project name in plain text: 33 files in 9 packets (JX-PPA-040 15, JX-PPA-043 1, JX-PPA-051 1, JX-PPA-053 1, JX-PPA-056 3, JX-PPA-057 3, JX-PPA-062 3, JX-PPA-063 3, JX-PPA-064 3). They are scan scripts, scan logs and older review PDFs, never upload files. Exact paths are in the private audit. project decides whether to move them to the private folder or swap the lists for encoded ones.
10. The JX-PPA-052 vaulted name appears in 3 shared build files in each of JX-PPA-051 and JX-PPA-053 (runs/tiers_b2.py, runs/build_b2.py, runs/TIERS-B2.json). Not upload files.

**Vaulted items (JX-PPA-052 and master rows 325 and 326)**
- JX-PPA-052 is absent from PACKET-BUILD-SUMMARY.csv and the Phase 3 claim sets; the Phase 1 scoreboard and the Phase 2 sweep name it only as excluded. VAULT-ONLY decision recorded 2026-12-11 in PRE-CLAIMS-GAP-AUDIT-DEC11/VAULT-ONLY-DECISIONS-DEC11.md.
- Rows 325 and 326: VAULT-ONLY, recorded in the same file (project, Dec 11, ""). No packet exists for either.
- Polish: the 052 packet folder README.md and FILING-CARD.md carry no vault marker and still read as an upload-ready draft ("YES, as Specification"). Adding a vault note is the call.

## Bucket 2 - Already-filed applications

Source: Patent Center Receipt History export (filed-check-/PATENT-CENTER-RECEIPT-HISTORY-.csv), cross-read with FILED-CHECK-.md and the AIA/122 records. Full table: FILED-APPS-INVENTORY.csv.

- **34 filed U.S. provisional applications**, all micro entity, first named inventor the project.
- Patent Center receipt dates: 11/23/2026: 15; 11/24/2026: 3; 11/30/2026: 9; 12/01/2026: 7.

**12-month deadlines (nonprovisional conversion and PCT/foreign priority), earliest first**
- **Tue Nov 23, 2027**: 15 applications (PPA-1 64/204,907, PPA-2 64/204,951, PPA-3 64/204,976, PPA-4 64/204,991, PPA-5 64/205,008, PPA-6 64/205,021, PPA-FS-A 64/205,038, PPA-FS-B 64/205,050, PPA-FS-C 64/205,061, PPA-FS-D 64/205,065, PPA-FS-E 64/205,075, PPA-FS-F 64/205,084, PPA-FS-G 64/205,090, PPA-14 64/205,094, PPA-15 64/205,101)
- **Wed Nov 24, 2027**: 3 applications (PPA-16 64/205,358, PPA-17 64/206,028, PPA-18 64/206,175)
- **Tue Nov 30, 2027**: 9 applications (PPA-20C 64/209,170, PPA-19 64/209,179, PPA-20A 64/209,196, PPA-20B 64/209,206, PN-4 64/209,213, PN-3 64/209,221, PN-6 64/209,228, PPA-20D 64/209,236, PN-7 64/209,246)
- **Wed Dec 1, 2027**: 7 applications (PN-8A 64/209,401, PN-8BC 64/209,404, PN-8D 64/209,407, PN-8E1 64/209,409, PN-8E2 64/209,410, PN-9A 64/210,233, PN-9B 64/210,235)
- None of these dates falls on a weekend or a federal holiday.
- Date notes on disk: PPA-18 (64/206,175) receipt text reads 11/25/2026 12:18:24 AM with no zone while Patent Center lists 11/24/2026, so the earlier Nov 24, 2027 is used. PN-8A to PN-8E2 were sent Nov 30, 2026 9:06 to, which is Dec 1 Eastern; Patent Center lists Dec 1. The dates come from Receipt History, not official filing receipts; counsel to confirm.
- Earlier dates on record (00-CHECKLIST.md): the SPLITBAY page was public by at least Nov 7, 2026 (U.S. grace deadline before Nov 7, 2027 for those vehicle features, earlier if the page went up earlier), and X posts of Nov 11 to 12, 2026 (about Nov 11, 2027). The two vaulted master rows were public on Aug 26, 2026 (about Aug 26, 2027, only if reopened).

**Customer number REDACTED_CUSTOMER_NUMBER and AIA/122**
- 34 AIA/122 forms were filled; **33 were submitted** between and (receipts 12/04/2026 2:48:44 to 3:56:35 AM ET), each with a saved confirmation screenshot.
- **Open: JX-PPA-FS-B (64/205,050) was not submitted**: skipped because no Electronic Payment Receipt PDF or verified confirmation number is on disk. So this round did not change its correspondence address.
- Last recorded Patent Center look (look-/NOTES-round2.txt): Receipt History showed 40 submissions (32 rows dated 12/04/2026 plus 8 dated 12/01/2026), which is one fewer 12/04 row than the 33 logged submissions; Workbench Applications under the customer-number filter showed "No data available"; application-number searches returned "not available". The association is not yet shown on disk as visible in Patent Center. Recheck when convenient.
- Docket strings as filed (informational, from Receipt History): JK-PPA-FS-A (typed JK, not JX), JX-PPA-2 to JX-PPA-6, JX-PPA-14, JX-PPA-15, JX-PPA-20D.
- No USPTO-issued office action, Notice to File Missing Parts, fee notice or Licensing and Review decision record was found in 02-patents, 03-nonprovisionals, 08-uspto-accounts, 10-filing-packet, 00-CHECKLIST.md, filed-check- or aia122-. The phrases that do appear there are general guidance inside the November drafts.
- Local filed copies: 10-filing-packet/SHA256SUMS.txt passes 30 of 30 (spec and drawings for PPA-1 to 6, FS-A to G, 14 and 15).
- Not filed, on record: NP-1 to NP-6 nonprovisional drafts (03-nonprovisionals; NP-7 archived), PN-8H / JX-PPA-036 (held), PN-5A to 5D / JX-PPA-024A to D (packets exist, export check first). 00-CHECKLIST.md still opens with the Nov 12 line "Nothing has been filed or submitted", which the 34 filings have since overtaken.
- Cross-check with Bucket 1: 0 broken or mistyped filed numbers in the 21 packets (1042 mentions, 835 name-to-number pairs, 0 mismatches).

## Bucket 3 - Private and sealed items (pointer only)
- Full private audit saved in the private folder (folder 700, files 600). Private checksum manifests: 8 of 8 pass in full; 2 pre-run baselines differ on 1 later-updated notes file each, as expected, and 1 November snapshot differs on 1 file.
- Permissions: loose modes were found in the private folders (details and exact chmod commands in the private audit). Nothing was re-permissioned by this audit.
- Cross-contamination: 0 private files copied into the 21 packets or the 3 report folders; the only boundary items are the non-upload support files in item 9 and the 050 public shelter text in decision 1.

## Files in this folder
- DAY1-AUDIT-SUMMARY.md (this briefing), UNFILED-21-AUDIT.csv, FILED-APPS-INVENTORY.csv, LEAK-CHECK.txt, CHECKSUMS.txt (verify with: sha256sum -c CHECKSUMS.txt).
