# FILED-CHECK--PARENT: the 34 filed provisionals, read against the words

Written Thursday, Dec 3, 2026 (America/Los_Angeles, PT). Draft for the parent to check on disk before anything goes to project. Nothing was filed, unheld, sent or opened in Patent Center for this. No filed PDF was moved, rewritten or chmodded. The earlier FILED-CHECK-.md and.csv are unchanged.

## How to read this

- **Local filed PDF only.** Every spec finding below comes from the local spec PDF named in the CSV (pdftotext of that file, page = PDF page). The parent checked that the sha256 and page counts match the 34 local spec PDFs. The USPTO-stored copies (IFW) were not opened, so a finding here is about the local filed PDF, not a confirmed reading of the USPTO copy.
- **Receipt list.** The parent checked that Patent Center Receipt History shows exactly these 34 application numbers. PN-8H, PN-9C and JX-PPA-040 are not on it.
- **Each filing stands on its own date.** Under 37 CFR 1.53(c), a provisional application cannot be amended after filing except to comply with the statute and regulations. A later provisional is a new application with its own filing date and does not change the earlier PDFs. Where an item first appears in a later filing, this file names that filing and its date only. It does not treat the later filing as changing the earlier one.
- **Max records.** "At its limit", "max improve", "full combine", "step 4" and "max to ceiling" are treated as one thing here. For each filing or group, the record on disk before filing is quoted with its file and date, and its kind is stated. Real-world measurement is not required for maxed. An ASSUMED paper input is still listed as a gap.
- **Numbers.** A number is listed as ASSUMED only where the local spec or its run record labels it assumed and the words search found no source for it in the words, the drawing notes or the packet approved. A string trace of every number-with-unit in each spec against the words and saved project-tooling shares is in parent-pass/numtrace.tsv. A string match there does not prove the source, and a miss does not make a number assumed. None of those misses is called ASSUMED here.
- **Hand reads.** Every not_found_rows item and the worker-flagged items are in parent-pass/items-notes.tsv (filing, item, the words, message id and date, in this spec, not in this spec, in a later filed spec, how it was read). On disk there is no single list titled "28 worker-flagged items". This pass used the earlier pass's hand_items, its words-after-filing items (PPA-5 #354 and #370, PPA-15 #302 and #336, PPA-17 #347) and its rows moved to held PN-8H before filing (PN-8A #58 and #341, PN-8BC #322, #323, #365, #369 and #375, PN-8D #36, #318, #354 and #370). With PN-8BC #366, PN-9A #380/#381/wafer and PN-9B #378, that is about 28.
- **Labels.** Searched in every local spec: UNFILED DRAFT, optional design choice, optional PROPOSAL, ASSUMPTION FLAG, PROPOSED, NOT FILED, DRAFT, TODO/TBD, "not stated in filed text". They are listed with pages, as they appear in the local PDFs.
- **Upload-file uncertainty.** PPA-16 and PPA-18 folders also hold a COMBINED-upload-set.pdf. For PPA-20C, v1 and v2 are both on disk and no record says which was uploaded. This file names the spec PDF the CSV used and does not call any one of them the filed file.
- **Quotes.** Text in quotes after a message id is the, verbatim from WORDS-MASTER.txt or the saved share. Text marked "record's words" is from a run record, not already on record and not a finding of this check.

## PPA-5: the fact about power to Earth

The local PPA-5 spec (64/205,008, filed) says no electric power is beamed: p.2 [0006] and claim 1 (p.5) "wherein no electric power is transmitted from the spacecraft to the ground"; p.4 [0018] "Only data crosses the atmosphere; no electric power is beamed from the compute block 100 to the ground"; the abstract (p.6) says the same. Energy reaches the ground only in return packs ([0007], [0019], claims 7-16). The words HelioMesh, Sunreach, Texas, hub, rectenna and receiver are not in it.

The words say HelioMesh and Sunreach beam power to Earth and a Texas hub catches it: ; ; "...Sunreach was the new name for HelioMesh...." Before the filing written #0085 "." The Aug 18, 2026 project-tooling share "HelioMesh: Texas Beam Constellation Utility" (saved on the box Nov 27) has in the turn "Start with one beam into Texas" and "One receiver in West Texas".

No filed spec has HelioMesh or Texas. PN-8E1 p.39 part 5923 (receiver strips at solar farms) and PN-8E2 p.25 part 6143 (beacon-locked beams) are generic parts with their own date (USPTO Dec 1). The HelioMesh rows were moved to held PN-8H, which was not filed. That is a different kind of thing from the leftover labels in the Nov 30 specs, and it is reported separately.

## PN-9A and PN-9B

PN-9A was filed as 64/210,233  and PN-9B as 64/210,235 , as recorded tonight. PN-9C (JX-PPA-039, held for counsel), PN-8H (JX-PPA-036, held), JX-PPA-040, PN-5A-5D, #385 and NP-1 to NP-6 were not filed.

## Records before filing, by group

**Group A: the 15 Nov 23 filings.** Records before the Nov 23 filings, shared by all 15: (1) fresh-sim-2026-11-16/work-step4b-2026-11-20/STEP4-READY-TO-MAX-2026-11-20.md, "As of 20 Nov 2026, ": "Status: READY-TO-MAX. The full max has not been run." (2) full-max-/STEP4-FULL-MAX--2026-11-20.md, "Full max step 4 (GO)", Nov 20: one main-combine bandwidth model; "the quantified stack alone still does not clear mid 2.8"; the unquantified knobs "still need a proper architecture sim before any new number". (3) STEP4-SUPER-COMBINE--2026-11-22.md, "Written: ": 260/260 rows, 3828 pairwise tests, 0 moved the headline; "New quantified ev sims this run: 0"; "Headlines unchanged"; CARD1, CARD2, SYL-S1, SYL-S2 "Still needs a real measured close". What these records are: a ready-to-max status note saying the max was not run, then one full-max run in one bandwidth model, then a combine pass with no new quantified sims. No line in them says P was improved until it would go no further, or that the content was at its limit.

**Group A extra for PPA-1 to PPA-6.** Extra records for PPA-1 to PPA-6: REDO-ALL-INVENTIONS-2026-11-18.md : "the original six (PPA-1 to 6) are all here"; C3-BEST-VERSIONS-2026-11-19.md, titled "C3: Max improvements pass and best versions — 19 Nov 2026": "Both lanes, worst / middle / best, exhaustive ground truth", best-version gain per invention in that model, maturity "M2 modelled + application text on file"; FINAL-RESULTS-2026-11-19: "model results [A] (stand-in values)". What this is: an exhaustive best-version search inside a model run on stand-in [A] inputs. The record does not say P would go no further.

**Group B: the nine Nov 30 filings (4:27-).** The go (Nov 29): "." Record: 09-new-ideas/run-full-phase1-/RESULTS-.md, , "Phase 1 full step-4 super-combine": 2,536 items, 6,428,760 pairs scored once; "Combine scores are a tag model, not measured performance. Sim numbers are first-order, with assumed inputs"; "This job did not run a deep screen"; section "What can still be improved, and what remains open": "Still improvable in a later improve pass (not done now):...". Later the same night: Phase 2 prior art, Phase 3 drawings, Phase 4 claims, Phase 5 check (and after): "Result: NOT file ready." (record's words). run-file-packets-/MASTER-SUMMARY-.md (Nov 30): "They are not a claim that the 10-line file-ready checklist is fully checked. Counsel has not reviewed." No improve pass between Phase 1 and the 4:27- filings is on disk (run folders -: full-phase1, prior-art-phase2, drawings-phase3, claims-phase4, file-ready-phase5, audit-, file-packets-, ppa20d-). What this is: one full combine pass, which itself lists improvements "not done now". It does not say P would go no further.

**Group C: the five PN-8 filings (Nov 30, 9:06-; USPTO date Dec 1).** Record: chain-coverage- (Nov 30, from; filings 9:06-). A catalog/ledger coverage pass of 2,474 entries. Its "Chosen by" column cites the combine (Nov 29) and registered sims. README-.md calls them "file-ready provisional packets" (record's words). The record it rests on has "Still improvable in a later improve pass (not done now)". No improve-to-P run is on disk between 7:05 PM and the filings. What this is: a coverage pass resting on one combine pass.

PPA-16, PPA-17, PPA-18, PN-9A and PN-9B each have their own record, given under the filing.

## Per filing

Each filing lists: (a) what noted that is in the local spec; (b) what noted that is not in it, and where it was filed, if anywhere; (c) the record before filing; (d) assumed inputs still not from the design after the words search; (e) labels with pages; (f) held-out items; (g) questions (see QUESTIONS-HINT-FREE-.md).


### PPA-1: 64/204,907, filed (receipt text 11/23/2026 3:53:22 PM; zone not printed, inbox arrival)

Local spec PDF: (11 pages). Upload file: Named as the upload file in 10-filing-packet/FILING-PACKET-INDEX.md; SHA matches 10-filing-packet/SHA256SUMS.txt. File mtime (Nov 26 13:26-13:27 PT) is the box-restore time, so mtime cannot show it predates filing. Byte-for-byte identity with the USPTO copy is not proven on disk.

- **(a)** Row #1 (src/starhitch.txt): "..." -> service and care vehicle with interlocked work bay and robot arm 54 (pp.3, 6-8, 10-11).
- **(b)** Split body. The SPLITBAY project-tooling share, msg 1 (chat dated Nov 6, 2026; relayed, Nov 27): "Make the trailers split in two revealing a hydraulic ramp..."; (Nov 27): "?". Not in the PPA-1 local text. It is in PPA-20A p.6 and p.28 (filed Nov 30, 2026, own date).
- **(c)** Group A plus the PPA-1 to PPA-6 extra (above).
- **(d)** No ASSUMED-labelled value in the local text.
- **(e)** none found in local text (searched UNFILED DRAFT, optional design choice/PROPOSAL, ASSUMPTION FLAG, PROPOSED, NOT FILED, DRAFT, TODO/TBD)
- **(f)** 10-filing-packet/FILING-PACKET-INDEX.md notes 3-6: PPA-4 nuclear/SMR wording held out of the packet PDF; PPA-3 'nuclear-plant walls' written as 'heavy protective walls'; no trade-secret recipes or sealed-card content in any packet file (PPA-14 and PPA-15 trade-secret settings, codes, timings held).
- **(g)** none survived the words search

### PPA-2: 64/204,951, filed (receipt text 4:26:07 PM)

Local spec PDF: (9 pages). Upload file: Named as the upload file in 10-filing-packet/FILING-PACKET-INDEX.md; SHA matches 10-filing-packet/SHA256SUMS.txt. File mtime (Nov 26 13:26-13:27 PT) is the box-restore time, so mtime cannot show it predates filing. Byte-for-byte identity with the USPTO copy is not proven on disk.

- **(a)** #0082 : "... unsinkable" -> fibre-ice composite, wood pulp/sawdust band 2-14% (p.1, p.3).
- **(b)**: "...." Not in PPA-2. Melting to add water is in no filed spec. PN-7 p.2 (Nov 30, own date) has a fibre-ice store that absorbs rejected heat by melting.
- **(c)** Group A plus the PPA-1 to PPA-6 extra (above).
- **(d)** No ASSUMED-labelled value in the local text.
- **(e)** none found in local text (searched UNFILED DRAFT, optional design choice/PROPOSAL, ASSUMPTION FLAG, PROPOSED, NOT FILED, DRAFT, TODO/TBD)
- **(f)** 10-filing-packet/FILING-PACKET-INDEX.md notes 3-6: PPA-4 nuclear/SMR wording held out of the packet PDF; PPA-3 'nuclear-plant walls' written as 'heavy protective walls'; no trade-secret recipes or sealed-card content in any packet file (PPA-14 and PPA-15 trade-secret settings, codes, timings held).
- **(g)** none survived the words search

### PPA-3: 64/204,976, filed (receipt text 4:40:00 PM)

Local spec PDF: (10 pages). Upload file: Named as the upload file in 10-filing-packet/FILING-PACKET-INDEX.md; SHA matches 10-filing-packet/SHA256SUMS.txt. File mtime (Nov 26 13:26-13:27 PT) is the box-restore time, so mtime cannot show it predates filing. Byte-for-byte identity with the USPTO copy is not proven on disk.

- **(a)** Row #2 pykrete hull words (Nov 9) -> lightweight hull. Item #20: A (domestic) and B (allied) supply sets at p.2 [0009] and p.5.
- **(b)** #20 world/global supply (#0697, ; #0798): not in PPA-3 and not in any filed spec.
- **(c)** Group A plus the PPA-1 to PPA-6 extra (above).
- **(d)** No ASSUMED-labelled value in the local text.
- **(e)** none found in local text (searched UNFILED DRAFT, optional design choice/PROPOSAL, ASSUMPTION FLAG, PROPOSED, NOT FILED, DRAFT, TODO/TBD)
- **(f)** 10-filing-packet/FILING-PACKET-INDEX.md notes 3-6: PPA-4 nuclear/SMR wording held out of the packet PDF; PPA-3 'nuclear-plant walls' written as 'heavy protective walls'; no trade-secret recipes or sealed-card content in any packet file (PPA-14 and PPA-15 trade-secret settings, codes, timings held).
- **(g)** none survived the words search

### PPA-4: 64/204,991, filed Nov 23, 2026; time of day not on disk (no receipt email in INBOX-REVIEW-2026-11-26; Patent Center list shows receipt date 11/23/2026)

Local spec PDF: (9 pages). Upload file: Named as the upload file in 10-filing-packet/FILING-PACKET-INDEX.md; SHA matches 10-filing-packet/SHA256SUMS.txt. File mtime (Nov 26 13:26-13:27 PT) is the box-restore time, so mtime cannot show it predates filing. Byte-for-byte identity with the USPTO copy is not proven on disk.

- **(a)** #0060 : "." -> power and compute campus (p.2-4). #17: closed loop and dry coolers at p.4 [0019].
- **(b)** #17 radiator with the methods: the word radiator is not in PPA-4. PN-4 FIG. 3/4 (Nov 30, own date) list PPA-4 among host applications. Nuclear/SMR wording was held out of this packet PDF (packet index).
- **(c)** Group A plus the PPA-1 to PPA-6 extra (above).
- **(d)** No ASSUMED-labelled value in the local text.
- **(e)** none found in local text (searched UNFILED DRAFT, optional design choice/PROPOSAL, ASSUMPTION FLAG, PROPOSED, NOT FILED, DRAFT, TODO/TBD)
- **(f)** 10-filing-packet/FILING-PACKET-INDEX.md notes 3-6: PPA-4 nuclear/SMR wording held out of the packet PDF; PPA-3 'nuclear-plant walls' written as 'heavy protective walls'; no trade-secret recipes or sealed-card content in any packet file (PPA-14 and PPA-15 trade-secret settings, codes, timings held).
- **(g)** none survived the words search

### PPA-5: 64/205,008, filed (receipt text 5:11:26 PM)

Local spec PDF: (7 pages). Upload file: Named as the upload file in 10-filing-packet/FILING-PACKET-INDEX.md; SHA matches 10-filing-packet/SHA256SUMS.txt. File mtime (Nov 26 13:26-13:27 PT) is the box-restore time, so mtime cannot show it predates filing. Byte-for-byte identity with the USPTO copy is not proven on disk.

- **(a)** #0080 : "......" -> return packs: p.2 [0007], p.4 [0019], claims 7-16 (parachute or propulsive landing, claim 12 p.6). Orbital solar compute blocks, 100 MW block (p.3).
- **(b)** Power beamed to Earth. Local spec text: p.2 [0006] and claim 1 (p.5) "wherein no electric power is transmitted from the spacecraft to the ground"; p.4 [0018] "Only data crosses the atmosphere; no electric power is beamed from the compute block 100 to the ground"; abstract p.6 the same. The words HelioMesh, Sunreach, Texas, hub, rectenna and receiver are not in it. The words: #0085 "."; ; ; "...Sunreach was the new name for HelioMesh...." Earlier record of the beam idea: the Aug 18, 2026 project-tooling share "HelioMesh: Texas Beam Constellation Utility" (saved on the box Nov 27 at private-log/project-tooling-share-heliomesh-texas-nov11/), human turn: "Start with one beam into Texas"... "One receiver in West Texas"... "make the first option a workable utility not just a demo". Where filed: no filed spec has HelioMesh, Sunreach-as-beam or Texas. PN-8E1 p.39 part 5923 (1550 nm receiver strips at solar farms) and PN-8E2 p.25 part 6143 (beacon-locked beams) are generic parts (USPTO date Dec 1, own date). PN-8E1 p.48 names "item #4 (Sunreach orbital compute and return packs (PPA-5))" as a host name only. The HelioMesh rows #322, #323, #365, #369, #375 were moved to held PN-8H (not filed). Words after filing: #354 (Nov 29) hitch a ride / return on its own: not in any filed spec; #370 (/) built on Earth, completed in space: not in any filed spec.
- **(c)** Group A plus the PPA-1 to PPA-6 extra (above).
- **(d)** No ASSUMED-labelled value in the local text.
- **(e)** none found in local text (searched UNFILED DRAFT, optional design choice/PROPOSAL, ASSUMPTION FLAG, PROPOSED, NOT FILED, DRAFT, TODO/TBD)
- **(f)** 10-filing-packet/FILING-PACKET-INDEX.md notes 3-6: PPA-4 nuclear/SMR wording held out of the packet PDF; PPA-3 'nuclear-plant walls' written as 'heavy protective walls'; no trade-secret recipes or sealed-card content in any packet file (PPA-14 and PPA-15 trade-secret settings, codes, timings held).
- **(g)** none survived the words search

### PPA-6: 64/205,021, filed (receipt text 5:23:18 PM)

Local spec PDF: (7 pages). Upload file: Named as the upload file in 10-filing-packet/FILING-PACKET-INDEX.md; SHA matches 10-filing-packet/SHA256SUMS.txt. File mtime (Nov 26 13:26-13:27 PT) is the box-restore time, so mtime cannot show it predates filing. Byte-for-byte identity with the USPTO copy is not proven on disk.

- **(a)** Row #5 (Nov 9, src/swiftforge.txt): "" -> fab park. #22 foil and volcanic glass covers at p.7.
- **(b)** #22 reverse-mode heating: PN-7 p.4 (Nov 30) and PN-8D p.6 §8.2 (USPTO Dec 1), both own dates.
- **(c)** Group A plus the PPA-1 to PPA-6 extra (above).
- **(d)** No ASSUMED-labelled value in the local text.
- **(e)** none found in local text (searched UNFILED DRAFT, optional design choice/PROPOSAL, ASSUMPTION FLAG, PROPOSED, NOT FILED, DRAFT, TODO/TBD)
- **(f)** 10-filing-packet/FILING-PACKET-INDEX.md notes 3-6: PPA-4 nuclear/SMR wording held out of the packet PDF; PPA-3 'nuclear-plant walls' written as 'heavy protective walls'; no trade-secret recipes or sealed-card content in any packet file (PPA-14 and PPA-15 trade-secret settings, codes, timings held).
- **(g)** none survived the words search

### PPA-FS-A: 64/205,038, filed (receipt text 5:38:38 PM)

Local spec PDF: (7 pages). Upload file: Named as the upload file in 10-filing-packet/FILING-PACKET-INDEX.md; SHA matches 10-filing-packet/SHA256SUMS.txt. File mtime (Nov 26 13:26-13:27 PT) is the box-restore time, so mtime cannot show it predates filing. Byte-for-byte identity with the USPTO copy is not proven on disk.

- **(a)** #224 pill-capsule fade layer at p.6 [S05] ; #227 filaments only as a conversion-stage alternative p.6 [S06] ; #206 lens-like refocus p.6 [S03]; #213 C-shape path p.6 [S06], claim 34 p.7 ; #225 C-shape with diodes p.5-7 .
- **(b)** #227 filaments anywhere: only as conversion-stage alternative here and in FS-C p.7, PN-8D p.9.
- **(c)** Group A (above).
- **(d)** No ASSUMED-labelled value in the local text.
- **(e)** none found in local text (searched UNFILED DRAFT, optional design choice/PROPOSAL, ASSUMPTION FLAG, PROPOSED, NOT FILED, DRAFT, TODO/TBD)
- **(f)** 10-filing-packet/FILING-PACKET-INDEX.md notes 3-6: PPA-4 nuclear/SMR wording held out of the packet PDF; PPA-3 'nuclear-plant walls' written as 'heavy protective walls'; no trade-secret recipes or sealed-card content in any packet file (PPA-14 and PPA-15 trade-secret settings, codes, timings held).
- **(g)** none survived the words search

### PPA-FS-B: 64/205,050, filed (receipt text 5:46:22 PM)

Local spec PDF: (6 pages). Upload file: Named as the upload file in 10-filing-packet/FILING-PACKET-INDEX.md; SHA matches 10-filing-packet/SHA256SUMS.txt. File mtime (Nov 26 13:26-13:27 PT) is the box-restore time, so mtime cannot show it predates filing. Byte-for-byte identity with the USPTO copy is not proven on disk.

- **(a)** #221 shaped entry spots by type p.5 [S02] ; #149 feed door p.5 [S01].
- **(b)** #149 'as many as possible', outside distribution and exit roads : not found in any filed spec.
- **(c)** Group A (above).
- **(d)** No ASSUMED-labelled value in the local text.
- **(e)** none found in local text (searched UNFILED DRAFT, optional design choice/PROPOSAL, ASSUMPTION FLAG, PROPOSED, NOT FILED, DRAFT, TODO/TBD)
- **(f)** 10-filing-packet/FILING-PACKET-INDEX.md notes 3-6: PPA-4 nuclear/SMR wording held out of the packet PDF; PPA-3 'nuclear-plant walls' written as 'heavy protective walls'; no trade-secret recipes or sealed-card content in any packet file (PPA-14 and PPA-15 trade-secret settings, codes, timings held).
- **(g)** none survived the words search

### PPA-FS-C: 64/205,061, filed (receipt text 5:54:01 PM)

Local spec PDF: (12 pages). Upload file: Named as the upload file in 10-filing-packet/FILING-PACKET-INDEX.md; SHA matches 10-filing-packet/SHA256SUMS.txt. File mtime (Nov 26 13:26-13:27 PT) is the box-restore time, so mtime cannot show it predates filing. Byte-for-byte identity with the USPTO copy is not proven on disk.

- **(a)** #108 road system in part p.5-6 ; #148 fuel reserve p.6, p.8 and break/reassemble [S04]; #183 small circles at road sides p.6 [S02] ; #209 ports p.6; #213 p.7 and claim 39 p.10.
- **(b)** #108 cul-de-sacs, autobahn styling, V stacks: only PN-8D p.21 §8.25 and PN-8E1 p.6 (USPTO Dec 1). #148 split-rejoin, front/behind, pit stops: only PN-8D p.25 §8.30.
- **(c)** Group A (above).
- **(d)** No ASSUMED-labelled value in the local text.
- **(e)** none found in local text (searched UNFILED DRAFT, optional design choice/PROPOSAL, ASSUMPTION FLAG, PROPOSED, NOT FILED, DRAFT, TODO/TBD)
- **(f)** 10-filing-packet/FILING-PACKET-INDEX.md notes 3-6: PPA-4 nuclear/SMR wording held out of the packet PDF; PPA-3 'nuclear-plant walls' written as 'heavy protective walls'; no trade-secret recipes or sealed-card content in any packet file (PPA-14 and PPA-15 trade-secret settings, codes, timings held).
- **(g)** none survived the words search

### PPA-FS-D: 64/205,065, filed (receipt text 6:00:12 PM)

Local spec PDF: (4 pages). Upload file: Named as the upload file in 10-filing-packet/FILING-PACKET-INDEX.md; SHA matches 10-filing-packet/SHA256SUMS.txt. File mtime (Nov 26 13:26-13:27 PT) is the box-restore time, so mtime cannot show it predates filing. Byte-for-byte identity with the USPTO copy is not proven on disk.

- **(a)** #117 bounce back / divert at p.1 and p.4 ; #209 heat-assisted conversion p.4.
- **(b)** #117 'stored for other uses': only PN-8D p.8 and PN-8E1 p.21 (USPTO Dec 1).
- **(c)** Group A (above).
- **(d)** No ASSUMED-labelled value in the local text.
- **(e)** none found in local text (searched UNFILED DRAFT, optional design choice/PROPOSAL, ASSUMPTION FLAG, PROPOSED, NOT FILED, DRAFT, TODO/TBD)
- **(f)** 10-filing-packet/FILING-PACKET-INDEX.md notes 3-6: PPA-4 nuclear/SMR wording held out of the packet PDF; PPA-3 'nuclear-plant walls' written as 'heavy protective walls'; no trade-secret recipes or sealed-card content in any packet file (PPA-14 and PPA-15 trade-secret settings, codes, timings held).
- **(g)** none survived the words search

### PPA-FS-E: 64/205,075, filed (receipt text 6:07:55 PM)

Local spec PDF: (6 pages). Upload file: Named as the upload file in 10-filing-packet/FILING-PACKET-INDEX.md; SHA matches 10-filing-packet/SHA256SUMS.txt. File mtime (Nov 26 13:26-13:27 PT) is the box-restore time, so mtime cannot show it predates filing. Byte-for-byte identity with the USPTO copy is not proven on disk.

- **(a)** #247 silicon feed at p.5 [S02] .
- **(b)** #247 storecell concept itself and 360-degree periscope: not found in any filed spec; pin-periscope is in FS-C p.5.
- **(c)** Group A (above).
- **(d)** No ASSUMED-labelled value in the local text.
- **(e)** none found in local text (searched UNFILED DRAFT, optional design choice/PROPOSAL, ASSUMPTION FLAG, PROPOSED, NOT FILED, DRAFT, TODO/TBD)
- **(f)** 10-filing-packet/FILING-PACKET-INDEX.md notes 3-6: PPA-4 nuclear/SMR wording held out of the packet PDF; PPA-3 'nuclear-plant walls' written as 'heavy protective walls'; no trade-secret recipes or sealed-card content in any packet file (PPA-14 and PPA-15 trade-secret settings, codes, timings held).
- **(g)** none survived the words search

### PPA-FS-F: 64/205,084, filed (receipt text 6:13:58 PM)

Local spec PDF: (6 pages). Upload file: Named as the upload file in 10-filing-packet/FILING-PACKET-INDEX.md; SHA matches 10-filing-packet/SHA256SUMS.txt. File mtime (Nov 26 13:26-13:27 PT) is the box-restore time, so mtime cannot show it predates filing. Byte-for-byte identity with the USPTO copy is not proven on disk.

- **(a)** #209 codes and jitter p.5-6 .
- **(b)** -
- **(c)** Group A (above).
- **(d)** No ASSUMED-labelled value in the local text.
- **(e)** none found in local text (searched UNFILED DRAFT, optional design choice/PROPOSAL, ASSUMPTION FLAG, PROPOSED, NOT FILED, DRAFT, TODO/TBD)
- **(f)** 10-filing-packet/FILING-PACKET-INDEX.md notes 3-6: PPA-4 nuclear/SMR wording held out of the packet PDF; PPA-3 'nuclear-plant walls' written as 'heavy protective walls'; no trade-secret recipes or sealed-card content in any packet file (PPA-14 and PPA-15 trade-secret settings, codes, timings held).
- **(g)** none survived the words search

### PPA-FS-G: 64/205,090, filed (receipt text 6:20:25 PM)

Local spec PDF: (6 pages). Upload file: Named as the upload file in 10-filing-packet/FILING-PACKET-INDEX.md; SHA matches 10-filing-packet/SHA256SUMS.txt. File mtime (Nov 26 13:26-13:27 PT) is the box-restore time, so mtime cannot show it predates filing. Byte-for-byte identity with the USPTO copy is not proven on disk.

- **(a)** Container and rack enclosures, flood/empty/seal (packet index).
- **(b)**: . The local text has no test result and no number with a unit; p.1 uses 'test' only as 'test shape'.
- **(c)** Group A (above).
- **(d)** No ASSUMED-labelled value in the local text.
- **(e)** none found in local text (searched UNFILED DRAFT, optional design choice/PROPOSAL, ASSUMPTION FLAG, PROPOSED, NOT FILED, DRAFT, TODO/TBD)
- **(f)** 10-filing-packet/FILING-PACKET-INDEX.md notes 3-6: PPA-4 nuclear/SMR wording held out of the packet PDF; PPA-3 'nuclear-plant walls' written as 'heavy protective walls'; no trade-secret recipes or sealed-card content in any packet file (PPA-14 and PPA-15 trade-secret settings, codes, timings held).
- **(g)** none survived the words search

### PPA-14: 64/205,094, filed (receipt text 6:26:51 PM)

Local spec PDF: (14 pages). Upload file: Named as the upload file in 10-filing-packet/FILING-PACKET-INDEX.md; SHA matches 10-filing-packet/SHA256SUMS.txt. File mtime (Nov 26 13:26-13:27 PT) is the box-restore time, so mtime cannot show it predates filing. Byte-for-byte identity with the USPTO copy is not proven on disk.

- **(a)** The CUDA-replacement side (packet index). #44 tiers, contracts, sold/rented/licensed at p.4-5 [0027].
- **(b)** #44 component-to-full-equipment tiers (#0744, #1221, #1246): not in PPA-14.
- **(c)** Group A (above). Extra: translator-provisional- (Nov 22); the spec itself says p.10 "Model parameters were assumptions, the vendor side was simulated, and the cryptography used in the model was a stand-in."
- **(d)** p.10 model parameters were assumptions (no values stated in the text). No source in the words found.
- **(e)** none found in local text (searched UNFILED DRAFT, optional design choice/PROPOSAL, ASSUMPTION FLAG, PROPOSED, NOT FILED, DRAFT, TODO/TBD)
- **(f)** 10-filing-packet/FILING-PACKET-INDEX.md notes 3-6: PPA-4 nuclear/SMR wording held out of the packet PDF; PPA-3 'nuclear-plant walls' written as 'heavy protective walls'; no trade-secret recipes or sealed-card content in any packet file (PPA-14 and PPA-15 trade-secret settings, codes, timings held).
- **(g)** none survived the words search

### PPA-15: 64/205,101, filed (receipt text 6:34:19 PM)

Local spec PDF: (42 pages). Upload file: Named as the upload file in 10-filing-packet/FILING-PACKET-INDEX.md; SHA matches 10-filing-packet/SHA256SUMS.txt. File mtime (Nov 26 13:26-13:27 PT) is the box-restore time, so mtime cannot show it predates filing. Byte-for-byte identity with the USPTO copy is not proven on disk.

- **(a)** Marking, one-way containment, sealed-bubble hand-off, owner stopping (packet index). #131 per-device correct-behavior list at p.32 [0117] and claim 14 p.39 . Observer brains that observe only to learn, p.2 and p.5.
- **(b)** Words after filing: #302 (Nov 26) ask-first, all-undoable observer: not in PPA-15; in PPA-19 p.4 [0012] and p.7 FIG. 9, PPA-20D p.1/p.3 (Nov 30) and PN-8E1 p.19 part 4880 (USPTO Dec 1). #336 (Nov 27) noise-dampening in reverse: not in PPA-15 (ledger quote is an auto term-match); in PN-8D p.4 FIG. 51 and p.41 §8.51.
- **(c)** Group A (above). Extra: STEP4-QUICKTEST-.json, a Boolean check.
- **(d)** No ASSUMED-labelled value in the local text.
- **(e)** none found in local text (searched UNFILED DRAFT, optional design choice/PROPOSAL, ASSUMPTION FLAG, PROPOSED, NOT FILED, DRAFT, TODO/TBD)
- **(f)** 10-filing-packet/FILING-PACKET-INDEX.md notes 3-6: PPA-4 nuclear/SMR wording held out of the packet PDF; PPA-3 'nuclear-plant walls' written as 'heavy protective walls'; no trade-secret recipes or sealed-card content in any packet file (PPA-14 and PPA-15 trade-secret settings, codes, timings held).
- **(g)** none survived the words search

### PPA-16: 64/205,358, filed (receipt 6:59:51 AM ET)

Local spec PDF: (28 pages). Upload file: Folder also has PPA-16-COMBINED-upload-set.pdf, PPA-16-specification.pdf and PPA-16-specification-and-claims.pdf; which file was uploaded is not recorded. Uncertain.

- **(a)** and ; chambered cable paths, full-volume packing, superunit. #266 RACKLINK at p.5 [0011].
- **(b)**: "?" Not answered by this check beyond the items listed.
- **(c)** Records before the filing: STEP4-LOSSCUT- (12:07 AM) "Official leftover numbers did not move."; STEP4-HOSESNAKE- (12:22 AM) ev stays 1.609, needs_sim True; BEST-TIERS- (1:15 AM) "Official leftovers sit below their own bars. Energy door 1.875 is still below the 2.8 pass bar"; RACKLINK- (2:31 AM) "Official leftovers not moved."; STEP4-SUPER-COMBINE-- keeps the official leftover headlines. The words: "......" and (2:52 AM) "...,..." (the quotes). What these are: scoped single runs that did not move the headlines. No line says P would go no further.
- **(d)** p.7, p.17-18: worst/mid/best "example assumptions" for rack aisles, depths, channel and access space (geometry from example sizes).:  (the quote). The example sizes are not from the words; they remain assumed paper inputs.
- **(e)** none found in local text (searched UNFILED DRAFT, optional design choice/PROPOSAL, ASSUMPTION FLAG, PROPOSED, NOT FILED, DRAFT, TODO/TBD)
- **(f)** Private notes marked DO NOT UPLOAD; no separate held list in README.
- **(g)** none survived the words search

### PPA-17: 64/206,028, filed (receipt 7:51:45 PM ET)

Local spec PDF: (56 pages). Upload file: FILING-PACKET-INDEX line 292 records the filed spec+claims SHA c5c28429... and says spec+claims 56 pp + drawings 61 were filed. Local SHA matches.

- **(a)** Sections traced in ppa-17-packet private notes (and others). #54 short-lived temps p.22 ; #64 three modes p.22 ; #93 coolants p.10, p.14, p.19 in part ; #103 gate p.6, p.18-19 in part ; #209 converter p.1, p.15-16 ; #92 converter pair p.6, p.8, p.17 [0055] ; #119 small returns p.18 and p.21 ; #279 unified cell p.32 §10.23; bait layer p.30 [0109]-[0112].
- **(b)** #64 'try storing' mode: not in any filed spec. #93 'supers' and heat-stretch: only PN-8A p.16, PN-8BC p.44, PN-8D p.18. #103 gate encased in pykrete: not in any filed spec. #327 inflated baits (/, Nov 27, after filing): not in any filed spec; PN-8E1 p.5 has only the tag HBAITMARK. Words after filing #347 (Nov 29) dimples and diodes along a beam: not in PPA-17; in PN-8D p.5 FIG. 54 and p.43 §8.54.
- **(c)** Records before the filing (from the earlier pass, not reopened here): eight scoped step-4 runs that day (-), e.g. energyconv "laser wall-plug OPEN". Spec p.18: numbers are "public physics limits computed from published constants. They are not measured values". No line says P would go no further.
- **(d)** No ASSUMED-labelled value in the local text.
- **(e)** none found in local text (searched UNFILED DRAFT, optional design choice/PROPOSAL, ASSUMPTION FLAG, PROPOSED, NOT FILED, DRAFT, TODO/TBD)
- **(f)** No separate held list in README. Size fee 3085 ($90) not paid per log (117 sheets).
- **(g)** none survived the words search

### PPA-18: 64/206,175, filed (receipt text 11/25/2026 12:18:24 AM, zone not printed, inbox arrival Nov 24; Patent Center list shows receipt date 11/24/2026; counsel to confirm official date)

Local spec PDF: (16 pages). Upload file: Folder also has PPA-18-COMBINED-upload-set.pdf, PPA-18-specification.pdf and PPA-18-specification-and-claims.pdf; which file was uploaded is not recorded. Uncertain.

- **(a)** #286-#289 (-). #245 time crystals p.6 (is a question); #288 energy-degradation cleaner p.5-6 §6.3 and the p.12 claim .
- **(b)** Trace notes say the exact - texts were not relayed; wording built.
- **(c)** Record before the filing (from the earlier pass): ref-item14-run/ref-item14-RESULTS.md: "Sims are first-order pointers, not proof. Unknowns OPEN"; #287 and #288 OPEN. No line says P would go no further.
- **(d)** No ASSUMED-labelled value in the local text.
- **(e)** none found in local text (searched UNFILED DRAFT, optional design choice/PROPOSAL, ASSUMPTION FLAG, PROPOSED, NOT FILED, DRAFT, TODO/TBD)
- **(f)** README: 'NOT in this packet: 09-tests-and-sims/09-new-ideas/ref-item14-run/sealed'.
- **(g)** none survived the words search

### PPA-20C: 64/209,170, filed

Local spec PDF: (49 pages). Upload file: v1 (PPA-20C-specification.pdf, 9:04 AM) and v2 (PPA-20C-specification-v2.pdf, 9:19 AM) both in the folder; FILED-LOG does not say which was uploaded. Uncertain.

- **(a)** Parts/assembly words (-);: 20C ready to file that day. #279 unified one-or-few cell p.1-3.
- **(b)** -
- **(c)** Group B (above).
- **(d)** No ASSUMED-labelled value; 'not stated in filed text' notes on many pages.
- **(e)** "optional design choice" (with "PROPOSED") p.1, 4, 8, 9, 10, 24, 25, 29, 30, 31, 42, 43, 47, 49; "not stated in filed text" p.6, 26-29, 31-42, 44-47.
- **(f)** MASTER-SUMMARY- 'What is excluded': card P20 (held); sewage ride-through + solar trickle + spider dock ('not sure'); military sealed B-series (53) and C-series (3); five sealed Syldrun options; nuclear specifics; owner-stop keys/codes/timings; ref-item sealed lanes; trade-secret rows #296-#299, sealed #303/#304; PN-5A-D held for export check.
- **(g)** none survived the words search

### PPA-19: 64/209,179, filed

Local spec PDF: (43 pages). Upload file: Only spec PDF in the packet folder; mtime before filing; FILED-LOG does not name the file or record a SHA. Inferred, not recorded. Same SHA as ppa-19-packet-2026-11-27/PPA-19-specification.pdf.

- **(a)** Authority /; rows #295, #300-#302, #305. #295 food-security rider p.5 [0018]; #302 learning observer p.4 [0012], p.7 FIG. 9.
- **(b)** #295 self-sufficient farms : only PN-8A p.35 part 4810. #345 shock dampening / vibration use (Nov 29): not in PPA-19; in PN-8D p.43 (PPA-18 p.6 vibration harvesters are older).
- **(c)** Group B (above).
- **(d)** No ASSUMED-labelled value in the local text.
- **(e)** none found in local text (searched UNFILED DRAFT, optional design choice/PROPOSAL, ASSUMPTION FLAG, PROPOSED, NOT FILED, DRAFT, TODO/TBD)
- **(f)** MASTER-SUMMARY- 'What is excluded': card P20 (held); sewage ride-through + solar trickle + spider dock ('not sure'); military sealed B-series (53) and C-series (3); five sealed Syldrun options; nuclear specifics; owner-stop keys/codes/timings; ref-item sealed lanes; trade-secret rows #296-#299, sealed #303/#304; PN-5A-D held for export check.
- **(g)** none survived the words search

### PPA-20A: 64/209,196, filed

Local spec PDF: (28 pages). Upload file: FILED-LOG says "v2 spec 28pp + drawings 53"; local v2 spec is 28 pp. v1 spec also in folder (not filed per log). No SHA in log.

- **(a)** Parts, sub-assemblies and order for PPA-1-6 and FS-A. Split body p.6 and p.28 (SPLITBAY share).
- **(b)** Qubit: p.23 and p.26 say no qubit, core or setting is in filed text.
- **(c)** Group B (above).
- **(d)** No ASSUMED-labelled value in the local text.
- **(e)** "optional design choice" p.1, 4, 5, 7-13, 16, 19, 24, 26, 27; "PROPOSED" p.4, 7-13, 19; "UNFILED DRAFT" p.1.
- **(f)** MASTER-SUMMARY- 'What is excluded': card P20 (held); sewage ride-through + solar trickle + spider dock ('not sure'); military sealed B-series (53) and C-series (3); five sealed Syldrun options; nuclear specifics; owner-stop keys/codes/timings; ref-item sealed lanes; trade-secret rows #296-#299, sealed #303/#304; PN-5A-D held for export check.
- **(g)** none survived the words search

### PPA-20B: 64/209,206, filed

Local spec PDF: (26 pages). Upload file: FILED-LOG says "v2 spec 26pp + drawings 35"; local v2 spec is 26 pp. v1 also in folder. No SHA in log.

- **(a)** #149 feed door p.4.
- **(b)** #149 'as many as possible', outside distribution, exit roads: not found in any filed spec.
- **(c)** Group B (above).
- **(d)** No ASSUMED-labelled value in the local text.
- **(e)** "optional design choice" p.3-7, 19-25; "PROPOSED" p.4-7, 21, 22; "UNFILED DRAFT" p.1.
- **(f)** MASTER-SUMMARY- 'What is excluded': card P20 (held); sewage ride-through + solar trickle + spider dock ('not sure'); military sealed B-series (53) and C-series (3); five sealed Syldrun options; nuclear specifics; owner-stop keys/codes/timings; ref-item sealed lanes; trade-secret rows #296-#299, sealed #303/#304; PN-5A-D held for export check.
- **(g)** none survived the words search

### PN-4: 64/209,213, filed

Local spec PDF: (14 pages). Upload file: Only spec PDF in the packet folder; mtime before filing; FILED-LOG does not name the file or record a SHA. Inferred, not recorded.

- **(a)** Improvements across the 18 filed; license-chain modes. #362 F12 dot ledger p.2-4.
- **(b)** Not in PN-4: #92 (in PPA-17 p.6/p.8/p.17, PPA-20C p.35, PN-8D p.17); #155 pinhole lasers (PN-4 pinholes are air/fluid only p.3, claim 96 p.12; in no filed spec); #206 (FS-A p.6 [S03], PN-8D p.31); #213 (FS-A p.6, FS-C p.7, PN-8D p.32-33); #225 (FS-A p.5-7, PN-8D p.35); #349 heat by ions/polarization (PN-8D p.44 §8.55, PN-8E1 p.7/p.56); #362 Syldrun counting, guessing the next item, HoldGate: not found. Card P57 'level enough': the word level is not in PN-4.
- **(c)** Group B (above).
- **(d)** p.1 and p.6: model numbers from ASSUMED inputs.
- **(e)** "ASSUMPTION FLAG" p.13: the label says the part names, where-it-goes and what-it-does entries are the optional proposals and that each needs the sign-off before filing; "PROPOSED" p.13.
- **(f)** MASTER-SUMMARY- 'What is excluded': card P20 (held); sewage ride-through + solar trickle + spider dock ('not sure'); military sealed B-series (53) and C-series (3); five sealed Syldrun options; nuclear specifics; owner-stop keys/codes/timings; ref-item sealed lanes; trade-secret rows #296-#299, sealed #303/#304; PN-5A-D held for export check.
- **(g)** Q9

### PN-3: 64/209,221, filed

Local spec PDF: (7 pages). Upload file: Only spec PDF in the packet folder; mtime before filing; FILED-LOG does not name the file or record a SHA. Inferred, not recorded.

- **(a)** Pumped thin-fin cooling block;  (the quote; 1.5 mm is in the spec).
- **(b)** -
- **(c)** Group B (above). Extra for PN-3: run-pick5- RESULTS- (Nov 28), a fin/pump mode sweep on ASSUMED inputs.
- **(d)** p.1, 3, 4, 6: pump classes about 2/10/50 kPa, loss coefficients, copper +1/4 to 1/3, sizes (chip 63 mm, tray 190 x 235 mm, rack 450 mm, campus 1 m), default shapes per liquid: ASSUMED. Claims 2-3 and 13 rest on ASSUMED values that the spec flags for the sign-off. RESULTS- line 3: "All performance numbers are model-only with ASSUMED inputs (pump classes C 2 / M 10 / P 50 kPa, loss coefficients K, fin multipliers)". Not found in the words (searched kPa, pump head/pressure, 63 mm, copper, pump class). "." (the quote; which 19 is not recorded).
- **(e)** "ASSUMPTION FLAG" p.6 (same wording as PN-4 p.13).
- **(f)** MASTER-SUMMARY- 'What is excluded': card P20 (held); sewage ride-through + solar trickle + spider dock ('not sure'); military sealed B-series (53) and C-series (3); five sealed Syldrun options; nuclear specifics; owner-stop keys/codes/timings; ref-item sealed lanes; trade-secret rows #296-#299, sealed #303/#304; PN-5A-D held for export check.
- **(g)** Q1

### PN-6: 64/209,228, filed

Local spec PDF: (8 pages). Upload file: Only spec PDF in the packet folder; mtime before filing; FILED-LOG does not name the file or record a SHA. Inferred, not recorded.

- **(a)** Steam-riser-preserving heating retrofit; "......".
- **(b)** Domestic hot water: no words of the found (searched hot water, DHW).
- **(c)** Group B (above).
- **(d)** p.1, 4, 6, 7: COP curve, prices, radiator exponent 1.3, leak-rate limits, 0.25-0.75 bar range, DHW options: ASSUMED / optional design choices. Prices: the #1245  "." Other values not found in the words.
- **(e)** "optional design choice" p.1, 3, 4, 8 (p.1: "DHW options: ASSUMED optional design choices").
- **(f)** MASTER-SUMMARY- 'What is excluded': card P20 (held); sewage ride-through + solar trickle + spider dock ('not sure'); military sealed B-series (53) and C-series (3); five sealed Syldrun options; nuclear specifics; owner-stop keys/codes/timings; ref-item sealed lanes; trade-secret rows #296-#299, sealed #303/#304; PN-5A-D held for export check.
- **(g)** Q2, Q3

### PPA-20D: 64/209,236, filed

Local spec PDF: (13 pages). Upload file: Only spec PDF in the packet folder; mtime before filing; FILED-LOG does not name the file or record a SHA. Inferred, not recorded.

- **(a)** Build detail for the self-building factory (title p.1).
- **(b)** Not in PPA-20D: #22 (PPA-6 p.7, PN-7 p.4, PN-8D p.6 §8.2; #0715); #119 (PPA-17 p.18, p.21); #148 (FS-C p.6, p.8 [S04]; split-rejoin, pit stops only PN-8D p.25 §8.30); #183 (FS-C p.6 [S02], PN-8D p.29); #340 denser batteries (PN-8D p.42, PN-8E1 p.60, PN-8BC p.23).
- **(c)** Group B (above).
- **(d)** No ASSUMED-labelled value in the local text.
- **(e)** "PROPOSED" p.1, 3, 9, 12 (sub-assembly grouping and assembly order).
- **(f)** MASTER-SUMMARY- 'What is excluded': card P20 (held); sewage ride-through + solar trickle + spider dock ('not sure'); military sealed B-series (53) and C-series (3); five sealed Syldrun options; nuclear specifics; owner-stop keys/codes/timings; ref-item sealed lanes; trade-secret rows #296-#299, sealed #303/#304; PN-5A-D held for export check.
- **(g)** none survived the words search

### PN-7: 64/209,246, filed

Local spec PDF: (8 pages). Upload file: Only spec PDF in the packet folder; mtime before filing; FILED-LOG does not name the file or record a SHA. Inferred, not recorded.

- **(a)**: "The ice stores should always be above..." -> p.2 'Always above '. #22 reverse mode p.4.
- **(b)** Sewage ride-through combination held out ('not sure').
- **(c)** Group B (above).
- **(d)** p.1, 4, 7: store about 4/16/60 h, vault 1/3/10 kW, ice store 0.5/1/..., hydro wheel 0/40/120 W: ASSUMED. Not found in the words.  (the quote). Claim 26 p.7 says the size is "test-chosen"; itself says .
- **(e)** "optional design choice" p.3, 4; "optional PROPOSAL" p.7 ("the earlier assumed cubic-metre figures are not claimed").
- **(f)** MASTER-SUMMARY- 'What is excluded': card P20 (held); sewage ride-through + solar trickle + spider dock ('not sure'); military sealed B-series (53) and C-series (3); five sealed Syldrun options; nuclear specifics; owner-stop keys/codes/timings; ref-item sealed lanes; trade-secret rows #296-#299, sealed #303/#304; PN-5A-D held for export check.
- **(g)** Q4

### PN-8A: 64/209,401, filed (ET; USPTO date Dec 1)

Local spec PDF: (50 pages). Upload file: Only spec PDF in the packet folder; mtime Nov 30 8:18-, before filing; FILED-LOG- does not name the file or record a SHA. Inferred, not recorded.

- **(a)**: "Go thru catalogs and log everything... Then figure out what isn't covered.";: . Many items quoted inline as '[#N] The words'. #295 farms p.35 part 4810; #93 supers p.16.
- **(b)** Moved to held PN-8H before filing: #58 rocket-engine/nozzle : not found in any filed spec; #341 trapped ion : not found in any filed spec.
- **(c)** Group C (above).
- **(d)** No ASSUMED-labelled value found in the local text.
- **(e)** none found in local text (searched UNFILED DRAFT, optional design choice/PROPOSAL, ASSUMPTION FLAG, PROPOSED, NOT FILED, DRAFT, TODO/TBD)
- **(f)** Packet READMEs: #320 hurricane stoppers on HOLD; sealed, military, nuclear and PN-5 not in packet; export/secrecy screen moved space power beaming, space platforms, launch and return, qubit/trapped-ion, rocket/propulsion and shield-type entries to held PN-8H (JX-PPA-036), including HelioMesh.: .
- **(g)** none survived the words search

### PN-8BC: 64/209,404, filed (ET; short title used)

Local spec PDF: (54 pages). Upload file: Only spec PDF in the packet folder; mtime Nov 30 8:18-, before filing; FILED-LOG- does not name the file or record a SHA. Inferred, not recorded.

- **(a)** #366 carrier described p.4 FIG. 20 and p.17 §8.20 ; #340 p.23; #93 p.44.
- **(b)** #366 is not in the optional claims 1-13 (p.53-55).: "...: "." Moved to held PN-8H before filing: #322, #323, #365, #369, #375 (HelioMesh rows): HelioMesh, sun ring, ground hub and on-board comms are in no filed spec; PN-8E1 p.50 names 'item #365' only as a combine source.
- **(c)** Group C (above).
- **(d)** No ASSUMED-labelled value found in the local text.
- **(e)** none found in local text (searched UNFILED DRAFT, optional design choice/PROPOSAL, ASSUMPTION FLAG, PROPOSED, NOT FILED, DRAFT, TODO/TBD)
- **(f)** Packet READMEs: #320 hurricane stoppers on HOLD; sealed, military, nuclear and PN-5 not in packet; export/secrecy screen moved space power beaming, space platforms, launch and return, qubit/trapped-ion, rocket/propulsion and shield-type entries to held PN-8H (JX-PPA-036), including HelioMesh.: .
- **(g)** none survived the words search

### PN-8D: 64/209,407, filed (ET)

Local spec PDF: (60 pages). Upload file: Only spec PDF in the packet folder; mtime Nov 30 8:18-, before filing; FILED-LOG- does not name the file or record a SHA. Inferred, not recorded.

- **(a)** Many items quoted inline, e.g. #108 p.21 §8.25, #148 p.25 §8.30, #336 p.41 §8.51, #340 p.42, #345 p.43, #347 p.43 §8.54, #349 p.44 §8.55.
- **(b)** Moved to held PN-8H before filing: #36 CPU core and qubits (PPA-17 core only; PPA-20A p.23/p.26 say no qubit in filed text); #318 space version (PPA-19 p.2-3 and PPA-20D p.1-2 name a space-capable cluster; shapes sweep not found); #354 and #370: not found in any filed spec.
- **(c)** Group C (above).
- **(d)** No ASSUMED-labelled value found in the local text.
- **(e)** none found in local text (searched UNFILED DRAFT, optional design choice/PROPOSAL, ASSUMPTION FLAG, PROPOSED, NOT FILED, DRAFT, TODO/TBD)
- **(f)** Packet READMEs: #320 hurricane stoppers on HOLD; sealed, military, nuclear and PN-5 not in packet; export/secrecy screen moved space power beaming, space platforms, launch and return, qubit/trapped-ion, rocket/propulsion and shield-type entries to held PN-8H (JX-PPA-036), including HelioMesh.: .
- **(g)** none survived the words search

### PN-8E1: 64/209,409, filed (ET)

Local spec PDF: (64 pages). Upload file: Only spec PDF in the packet folder; mtime Nov 30 8:18-, before filing; FILED-LOG- does not name the file or record a SHA. Inferred, not recorded.

- **(a)** 752 version gaps placed (GAP-LIST-); #117 p.21; #302 part 4880 p.19; #349 p.7/p.56; part 5923 p.39 receiver strips.
- **(b)** HelioMesh name: not in it. 'DRAFT' on p.56 is inside the quoted words ("...PPA-19 DRAFT (v3)").
- **(c)** Group C (above).
- **(d)** No ASSUMED-labelled value found in the local text.
- **(e)** "DRAFT" p.56 only inside the quote 
- **(f)** Packet READMEs: #320 hurricane stoppers on HOLD; sealed, military, nuclear and PN-5 not in packet; export/secrecy screen moved space power beaming, space platforms, launch and return, qubit/trapped-ion, rocket/propulsion and shield-type entries to held PN-8H (JX-PPA-036), including HelioMesh.: .
- **(g)** none survived the words search

### PN-8E2: 64/209,410, filed (ET; includes H5 spacer)

Local spec PDF: (39 pages). Upload file: Only spec PDF in the packet folder; mtime Nov 30 8:18-, before filing; FILED-LOG- does not name the file or record a SHA. Inferred, not recorded.

- **(a)** Part 6143 p.25 beacon-locked beams; p.27 the words on ask-first.
- **(b)** HelioMesh name: not in it. 'DRAFT' on p.26 is inside the quoted words .
- **(c)** Group C (above).
- **(d)** No ASSUMED-labelled value found in the local text.
- **(e)** "DRAFT" p.26 only inside the quote 
- **(f)** Packet READMEs: #320 hurricane stoppers on HOLD; sealed, military, nuclear and PN-5 not in packet; export/secrecy screen moved space power beaming, space platforms, launch and return, qubit/trapped-ion, rocket/propulsion and shield-type entries to held PN-8H (JX-PPA-036), including HelioMesh.: .
- **(g)** none survived the words search

### PN-9A: 64/210,233, filed

Local spec PDF: (18 pages). Upload file: Only spec PDF in folder; mtime before filing; README FILED section does not record a SHA.

- **(a)**: "I approve pn9a claims." #380 Rubik's-cube rooms p.1, p.3 FIG. 17, p.10 §6.14 ("Sliding cubes, spinning, doors opening..."); #381 altermagnetic layers p.1, p.3, p.6 §6.9.
- **(b)** Wafer-scale crystal P-max (about 43-47 kW, 328/538/1,000 PF), altermagnet next to qubits, altermagnet cache for CUDA W2, military variants, recipes and tier-to-chip map: held in packet HELD-FOR-COUNSEL.md, not filed.
- **(c)** Record: maxed-audit-/MAXED-AUDIT-.md (Dec 1): "is each of the 381 items at its limit, improvable, or waiting on real testing"; "Only 33 rows are at a limit and 278 are waiting on real tests"; for PN-9A its numbers were "re-run in the Dec 1 full run and reproduced exactly" and the claims approvals are quoted. What this is: reproduced numbers plus approved claims; it does not say PN-9A content was improved until P would go no further.
- **(d)** p.3 and p.11: first-order model estimates "with assumed inputs"; p.12 a mechanical room turn or slide is assumed at 10-100 ms. No time in the words (give shapes and moves, no time).
- **(e)** none found in local text (searched UNFILED DRAFT, optional design choice/PROPOSAL, ASSUMPTION FLAG, PROPOSED, NOT FILED, DRAFT, TODO/TBD)
- **(f)** HELD-FOR-COUNSEL.md (see b).
- **(g)** Q5

### PN-9B: 64/210,235, filed

Local spec PDF: (8 pages). Upload file: Only spec PDF in folder; mtime before filing; README FILED section does not record a SHA.

- **(a)** card answer: ; A/B/C answer: "Test all three in the full run and keep them as tiers";: "." -> plug-in memory stick family (#378), whole spec.
- **(b)** Tower height: p.4 "Tower height in this application is a design choice. It is not yet modelled and is set by test." Capacity per stick: not modelled. Bridge/controller choices, board stack-up (OI-M5-M7, OI--1-3), tower recipes, tier-to-chip map, military/rad-tolerant variants: held in HELD-FOR-COUNSEL.md, not filed.
- **(c)** Record: file-ready-/scripts/s1_maximprove.py, one closed-form sim; output line "Bandwidth: AT LIMIT - each path is capped by its slot link" (record's words).: "..." and go  (the quotes, packet claim-review line 128). What this is: one sim with ASSUMED duty, capped by public slot links.
- **(d)** p.4 "Duty values are assumed" (Syldrun 0.7 / 0.5; s1_maximprove.py line 10 '# ASSUMED duty'). Not found in the words (searched duty and Syldrun near -). The "inventor's tower energy of about 3.47 pJ/bit" is derived from an earlier sim (128 W / 4.61 TB/s, PRODUCT-LADDER s19; improve-sizing-) with "Assumes tower power scales with bandwidth (ASSUMED)"; 128 W and 4.61 TB/s are not in the words. 31.25 mm / 30 mm module heights and 4.4/11.6/27.7 pJ/bit are public figures.
- **(e)** none found in local text (searched UNFILED DRAFT, optional design choice/PROPOSAL, ASSUMPTION FLAG, PROPOSED, NOT FILED, DRAFT, TODO/TBD)
- **(f)** HELD-FOR-COUNSEL.md (see b).
- **(g)** Q6, Q7, Q8
