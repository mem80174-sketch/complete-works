# FS-B comparison: filed local spec texts, element by element

Prepared Dec 4, 2026 (America/Los_Angeles). Read-only comparison of local PDF text. No filing, payment, email, Patent Center access, or edit to any PDF was made.

**Baseline.** FS-B means the LOCAL copy of 64/205,050, docket JX-PPA-FS-B, sha256 `6f4b9a68588723d96e9314877fc929ea0c4221cb61a5ca9d93e8c6b5f55a3cb8`, 6 pages, 28 claims (sha prefix 6f4b9a68588723d9 verified by recomputing the file hash). It is the local copy, not the USPTO stored copy.

**How to read the status words.** `TEXT_ON_TOPIC` = the quoted sentence names the same parts or steps as the FS-B element. `RELATED_DIFFERENT_TEXT` = a sentence that shares some words or a neighbouring idea but is a different statement; it is quoted so you can compare it, and it is not called the same. `NO_TEXT_FOUND` = after the search described under each element, no sentence in that spec's extracted text describes the element. These words describe what the text contains. They are not legal conclusions.

**Method.** For each of the 33 other local specs, every page was extracted with pdftotext (raw mode, whitespace normalized; layout mode for tables). Each element was searched by its exact words and by the concept patterns listed under the element; every hit was read. Every quote below was copied from that extracted text and checked as an exact substring of the page text it cites (page = PDF page number in that file). Quotes marked *layout text* come from the layout-mode extraction of a page whose raw order is interleaved. Ledger FILED columns, auto term-match output and row lists were not used as evidence. Drafts and unfiled spec.md files were not used.

## 0. One-page matrix (T = TEXT_ON_TOPIC, r = RELATED_DIFFERENT_TEXT, · = NO_TEXT_FOUND)

| spec | E01 | E02 | E03 | E04 | E05 | E06 | E07 | E08 | E09 | E10 | E11 | E12 | E13 | E14 | E15 | E16 | E17 | E18 | E19 | E20 | E21 | E22 | E23 | E24 | E25 | E26 | E27 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PPA-1 | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · |
| PPA-2 | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · |
| PPA-3 | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · |
| PPA-4 | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · |
| PPA-5 | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · |
| PPA-6 | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · |
| PPA-FS-A | · | · | · | · | · | · | · | · | r | · | · | · | · | · | · | · | · | r | · | T | T | T | T | T | T | · | · |
| PPA-FS-C | · | · | r | · | · | · | r | · | · | · | · | T | r | T | r | · | · | r | · | · | · | · | · | · | · | · | T |
| PPA-FS-D | · | · | · | r | · | · | · | · | · | · | · | · | · | · | · | · | · | r | · | · | · | · | · | · | · | · | · |
| PPA-FS-E | · | · | r | · | · | · | · | · | · | · | · | · | T | · | · | · | · | r | · | · | · | · | T | · | · | · | T |
| PPA-FS-F | · | r | · | · | · | r | · | · | · | r | T | T | T | · | · | r | · | r | · | · | · | · | · | · | · | · | T |
| PPA-FS-G | · | · | r | · | · | · | · | · | · | · | · | · | · | · | r | · | · | r | · | · | · | · | · | · | · | · | · |
| PPA-14 | · | · | · | · | · | · | · | · | · | · | r | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · |
| PPA-15 | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | r | · | · | · | · | · | · | · | · |
| PPA-16 | r | r | r | r | · | · | · | · | · | · | · | · | r | · | · | r | · | · | · | · | · | · | · | · | · | · | · |
| PPA-17 | r | r | · | · | · | · | r | · | r | r | r | · | · | · | · | r | · | r | · | T | · | r | r | T | r | · | · |
| PPA-18 | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · |
| PPA-19 | · | · | · | · | · | · | · | · | · | · | · | r | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · |
| PPA-20A | · | · | · | · | · | · | · | · | r | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · |
| PPA-20B | T | T | T | r | T | T | T | T | · | T | T | T | T | T | T | T | T | T | T | · | · | · | · | · | · | · | · |
| PPA-20C | · | r | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | T | · | · | · | T | · | · | · |
| PPA-20D | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · |
| PN-3 | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · |
| PN-4 | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · |
| PN-6 | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · |
| PN-7 | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · |
| PN-8A | · | · | · | · | · | · | · | · | r | · | · | · | · | · | · | · | · | · | · | r | · | · | · | · | · | · | · |
| PN-8BC | · | · | · | · | · | · | · | · | r | · | · | · | · | · | · | · | · | · | · | · | r | · | · | · | · | · | · |
| PN-8D | · | r | · | · | · | · | · | · | · | · | T | r | r | T | · | · | · | r | · | · | · | T | · | T | T | T | · |
| PN-8E1 | · | · | · | · | · | · | r | · | r | · | · | · | r | · | · | · | T | · | · | · | · | · | · | · | T | · | · |
| PN-8E2 | · | · | · | · | · | r | · | r | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · |
| PN-9A | · | · | · | · | · | · | · | r | r | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · |
| PN-9B | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · |

Element key: E01 Wide intake opening feeding a cone that tapers toward a throat; E02 Inner door or gate at the throat admitting flow to the takeoff; E03 Short takeoff, preferably solid, from the inner door into a path of the package; E04 inner>path>store or inner>store>path; straight to path where no store is needed; E05 Delivery through the door not assumed complete / partial; E06 Index member among load, index and release stations; inner door aligned with load station; load-index-release method; E07 Catch that may be a conveyor; E08 Index member as a pocketed wheel; rotating door as an alternate; E09 holdgate at the inner (door) and "semi" on the end (words only; neither word is in FS-B); E10 Same inner door used by cone intake and indexing apparatus; intake at a tray or rack; system with rack, tray, package; E11 #157 selectable-ratio mechanism (gears of different sizes, chain, main/crank gear, shifter/throttle) coupled to the index member; E12 #160 reconfigurable displacement array of pins or displaceable granular medium (pin-screen / sand-screen); E13 #161 magnetic or diamagnetic levitation support (floating on magnets); E14 #162 central circulation hub (octagon as example), rotation or field-driven circulation, exit onto sized straight pathways; E15 / feeder paths connected; E16 Inner-door regulator or fuse box; E17 Fuse box with buttons not switches (push-button); E18 Converter or meter at the inner door, on the paths, or wherever it helps; E19 Shaped entry spots admitting only a designated type; portion not admitted is converted; E20: combination; E21: station thin pins that conduct or redirect energy to measure and send the right amounts faster; E22:; diodes in all combinations; E23: special foam and/or gel serving the converting; E24: analog needs to go / using less analog / improved or new analog; E25: tiny wall-type switches; filaments anywhere; analog on switches or piano keys and strings; sparkplug and igniter; vehicle mechanics; E26: "include best mats for all"; E27 Fold-in wording: further embodiments only as combinations in this system, public mechanism standing alone not the invention.

## 1. PDFs used (specification PDFs)

| spec | application | docket printed in PDF p1 | docket in Patent Center receipt list | pages | sha256 | how this file was identified | path |
|---|---|---|---|---|---|---|---|
| PPA-FS-B | 64/205,050 | JX-PPA-FS-B | JX-PPA-FS-B | 6 | `6f4b9a68588723d96e9314877fc929ea0c4221cb61a5ca9d93e8c6b5f55a3cb8` | named as upload file in FILING-PACKET-INDEX.md; sha equals SHA256SUMS.txt; also matches the copy comparison | |
| PPA-1 | 64/204,907 | JX-PPA-001 | JX-PPA-001 | 11 | `d85c05c1fb53cee919873fd7764c0ec5c981db669aecb5950dee4f6b06ffe4cf` | named as upload file in 10-filing-packet/FILING-PACKET-INDEX.md; sha256 equals 10-filing-packet/SHA256SUMS.txt | |
| PPA-2 | 64/204,951 | JX-PPA-002 | JX-PPA-2 | 9 | `3873084a7cfef44a6469f6d6d81d0bbc3c5ca62964c99d14936817c5c8f7d5b3` | named as upload file in 10-filing-packet/FILING-PACKET-INDEX.md; sha256 equals 10-filing-packet/SHA256SUMS.txt | |
| PPA-3 | 64/204,976 | JX-PPA-003 | JX-PPA-3 | 10 | `0761fc79b5c748148dadf0f31ac3c115516f2d276970b07a5af3e7b0c566b6c1` | named as upload file in 10-filing-packet/FILING-PACKET-INDEX.md; sha256 equals 10-filing-packet/SHA256SUMS.txt | |
| PPA-4 | 64/204,991 | JX-PPA-004 | JX-PPA-4 | 9 | `85cbbbe56ee5483d6fd13858f758320fa40ee78ab9f9f1a759275d6e697aaf9c` | named as upload file in 10-filing-packet/FILING-PACKET-INDEX.md; sha256 equals 10-filing-packet/SHA256SUMS.txt | |
| PPA-5 | 64/205,008 | JX-PPA-005 | JX-PPA-5 | 7 | `3e062978a225df09a53259ea45e22dc6d0714240a0c54a158b532900b1353b47` | named as upload file in 10-filing-packet/FILING-PACKET-INDEX.md; sha256 equals 10-filing-packet/SHA256SUMS.txt | |
| PPA-6 | 64/205,021 | JX-PPA-006 | JX-PPA-6 | 7 | `713ce1683f5575c3c9fce9e74529074ac966224ce545fc761d386bcae7589d39` | named as upload file in 10-filing-packet/FILING-PACKET-INDEX.md; sha256 equals 10-filing-packet/SHA256SUMS.txt | |
| PPA-FS-A | 64/205,038 | JX-PPA-FS-A | JK-PPA-FS-A | 7 | `953f1ee0d2bf585ffcd86260b28cbc8ac40eed7bce67f365d7ad14a7f6473040` | named as upload file in 10-filing-packet/FILING-PACKET-INDEX.md; sha256 equals 10-filing-packet/SHA256SUMS.txt | |
| PPA-FS-C | 64/205,061 | JX-PPA-FS-C | JX-PPA-FS-C | 12 | `42554dee45b72b070a0b973872307ea3afb7f8b3c7602a9c77e1de7c98e08dc8` | named as upload file in 10-filing-packet/FILING-PACKET-INDEX.md; sha256 equals 10-filing-packet/SHA256SUMS.txt | |
| PPA-FS-D | 64/205,065 | JX-PPA-FS-D | JX-PPA-FS-D | 4 | `42983bcf2214ce08ffe73f9cba5b767aae310bdb845116865f566379281984c1` | named as upload file in 10-filing-packet/FILING-PACKET-INDEX.md; sha256 equals 10-filing-packet/SHA256SUMS.txt | |
| PPA-FS-E | 64/205,075 | JX-PPA-FS-E | JX-PPA-FS-E | 6 | `78539da057ea8e19463a14d449de18ef229025a1429f86e29fe9b562432cd911` | named as upload file in 10-filing-packet/FILING-PACKET-INDEX.md; sha256 equals 10-filing-packet/SHA256SUMS.txt | |
| PPA-FS-F | 64/205,084 | JX-PPA-FS-F | JX-PPA-FS-F | 6 | `4f18aabea24ec735d20a8dc0646327c1f37650c41f5c553d3389de2c01e2c2db` | named as upload file in 10-filing-packet/FILING-PACKET-INDEX.md; sha256 equals 10-filing-packet/SHA256SUMS.txt | |
| PPA-FS-G | 64/205,090 | JX-PPA-FS-G | JX-PPA-FS-G | 6 | `38b15b159b3cedbed0ca5a274eea4b626713afb8a53927bd6772c159f6131024` | named as upload file in 10-filing-packet/FILING-PACKET-INDEX.md; sha256 equals 10-filing-packet/SHA256SUMS.txt | |
| PPA-14 | 64/205,094 | JX-PPA-014 | JX-PPA-14 | 14 | `274e41754d188c245461a2c4dd33c95d365c7e0fd8b2a047fe52ba9ab7b4797f` | named as upload file in 10-filing-packet/FILING-PACKET-INDEX.md; sha256 equals 10-filing-packet/SHA256SUMS.txt | |
| PPA-15 | 64/205,101 | JX-PPA-015 | JX-PPA-15 | 42 | `fb9881e94015a69561b318652eb299edd08f4ff3161dcb349977db2ebcc9f062` | named as upload file in 10-filing-packet/FILING-PACKET-INDEX.md; sha256 equals 10-filing-packet/SHA256SUMS.txt | |
| PPA-16 | 64/205,358 | JX-PPA-016 | JX-PPA-016 | 28 | `b77ff87f598c6f9888c1f29a7f7bb4f27ae9bad532d73520097d4bc27b434e18` | path used by earlier filed-check; folder also holds PPA-16/18-specification.pdf and COMBINED-upload-set.pdf; which one was uploaded is not recorded on disk (quotes also tested in those alternates) | |
| PPA-17 | 64/206,028 | JX-PPA-017 | JX-PPA-017 | 56 | `c5c28429caee972e0d03e645b9878a36e1525c909a8a622dbb9944847c5c4e69` | path used by earlier filed-check (ppa-17 packet folder); page count 56 | |
| PPA-18 | 64/206,175 | JX-PPA-018 | JX-PPA-018 | 16 | `0f4a432de14e2505b491de36b25f8af63be34e29c4588b42b949397e97ed49fe` | path used by earlier filed-check; folder also holds PPA-16/18-specification.pdf and COMBINED-upload-set.pdf; which one was uploaded is not recorded on disk (quotes also tested in those alternates) | |
| PPA-19 | 64/209,179 | JX-PPA-019 | JX-PPA-019 | 43 | `4df3ec53d8e323cad87b4d594cc6e3da3c73c80e6e12afbbf3b100265e4d7604` | path used by earlier filed-check; single spec PDF in its packet folder; no sha recorded at filing | |
| PPA-20A | 64/209,196 | JX-PPA-020A | JX-PPA-020A | 28 | `63fe0d082e67a9052066880c438d09853c3defbe405c020ee76a8f2635a25f0d` | path used by earlier filed-check (v2 file); v1 file of same name also on disk; which was uploaded is not recorded on disk (quotes also tested in v1) | |
| PPA-20B | 64/209,206 | JX-PPA-020B | JX-PPA-020B | 26 | `e3a9818ccc915a91ee4d65a7a43a71164bbfe779f337883abbc762c1f433eb83` | path used by earlier filed-check (v2 file); v1 file of same name also on disk; which was uploaded is not recorded on disk (quotes also tested in v1) | |
| PPA-20C | 64/209,170 | JX-PPA-020C | JX-PPA-020C | 49 | `af8255e6cdd5bc41fa001a047bbabbe76aaa066d71145e42e7491aa644007eb6` | path used by earlier filed-check (v2 file); v1 file of same name also on disk; which was uploaded is not recorded on disk (quotes also tested in v1) | |
| PPA-20D | 64/209,236 | JX-PPA-020D | JX-PPA-20D | 13 | `fae6aa81aa84612ab12df2a1832461574bce897aefd29d1a2b659ba0109dcf63` | path used by earlier filed-check; single spec PDF in its packet folder; no sha recorded at filing | |
| PN-3 | 64/209,221 | JX-PPA-022 | JX-PPA-022 | 7 | `30943233369b7dabe1feb4fd34d1176c3d1b2521d9e911fc1038a33f4bb710b9` | path used by earlier filed-check; single spec PDF in its packet folder; no sha recorded at filing | |
| PN-4 | 64/209,213 | JX-PPA-021 | JX-PPA-021 | 14 | `4aff7e03ea538e1e29ce1bf56a3ad591178de1236543c3b88b48d896bd8eb9e1` | path used by earlier filed-check; single spec PDF in its packet folder; no sha recorded at filing | |
| PN-6 | 64/209,228 | JX-PPA-028 | JX-PPA-028 | 8 | `002dfd4713df89952194b106ba4eb5390378f422731a441d0f3e5aedb1400064` | path used by earlier filed-check; single spec PDF in its packet folder; no sha recorded at filing | |
| PN-7 | 64/209,246 | JX-PPA-029 | JX-PPA-029 | 8 | `c6b4aeac59b8f77c626d20955dfb0d16b440e99a317d6f8a0cb67520571f2fd1` | path used by earlier filed-check; single spec PDF in its packet folder; no sha recorded at filing | |
| PN-8A | 64/209,401 | JX-PPA-030 | JX-PPA-030 | 50 | `39968739701e589913e8351f27042d635516ee77b82739a46e6d95986cf878c4` | path used by earlier filed-check; single spec PDF in its packet folder; no sha recorded at filing | |
| PN-8BC | 64/209,404 | JX-PPA-031 | JX-PPA-031 | 54 | `1e7deadebaadd3f303f680c11701dd6d07922695a06da176e8d64a5cd6e5a1bb` | path used by earlier filed-check; single spec PDF in its packet folder; no sha recorded at filing | |
| PN-8D | 64/209,407 | JX-PPA-033 | JX-PPA-033 | 60 | `34f58d18a2d4d75964be2172bad84f03bdd0b4f5821b8c55d60fbfb572c3701d` | path used by earlier filed-check; single spec PDF in its packet folder; no sha recorded at filing | |
| PN-8E1 | 64/209,409 | JX-PPA-034 | JX-PPA-034 | 64 | `2ad404937a9e49fbcd795b1eb829004cc105501449578f350ad7fa0e83e9ea1c` | path used by earlier filed-check; single spec PDF in its packet folder; no sha recorded at filing | |
| PN-8E2 | 64/209,410 | JX-PPA-035 | JX-PPA-035 | 39 | `dfda4d4b224257c222287f8a2e128cb3f793ac20a08af87e201aea8a6995050b` | path used by earlier filed-check; single spec PDF in its packet folder; no sha recorded at filing | |
| PN-9A | 64/210,233 | JX-PPA-037 | JX-PPA-037 | 18 | `6124b9a2312e3a767e5244cc261b4a1d8113f8a28565ac7a8a7999262adc1cae` | path used by earlier filed-check; single spec PDF in its packet folder; no sha recorded at filing | |
| PN-9B | 64/210,235 | JX-PPA-038 | JX-PPA-038 | 8 | `146f8214d445fe14519f6e9b070ee594836a4ad1a0c57cb92267ebab1910f1f8` | path used by earlier filed-check; single spec PDF in its packet folder; no sha recorded at filing | |

Identification notes (facts only):
- PPA-1 through PPA-15 (10-filing-packet): the file is the one the packet index names as the upload file and its sha256 equals SHA256SUMS.txt. The box file mtime is a box-restore time, so it does not show the file predates filing; byte identity with the USPTO copy is not proven on disk.
- PPA-16 and PPA-18: the packet folders hold more than one spec PDF (specification, specification-and-claims, COMBINED-upload-set). The record on disk does not say which was uploaded. Every quote taken from PPA-16/PPA-18 was also tested against the alternate files; results are in the CSV column `alt_file_check`. The alternates PPA-16-specification.pdf (21 pages) and PPA-18-specification.pdf (11 pages) contain no claim text (zero occurrences of “The system of claim”), so the PPA-16 claim quotes (claims 2 and 16) are present only in specification-and-claims and in the COMBINED-upload-set file.
- PPA-20A, PPA-20B, PPA-20C: a v1 and a v2 spec PDF are on disk; no record on disk says which was uploaded. The v2 file was read; every quote was also tested against v1 (CSV column `alt_file_check`).
- PPA-19, PPA-17, PN-3, PN-4, PN-6, PN-7, PPA-20D, PN-8A/8BC/8D/8E1/8E2, PN-9A/9B: one spec PDF per packet folder; page count equals the page count in the earlier filed-check record; no sha256 recorded at filing. These are identified by path and page count, not by sha.
- Docket strings differ between the PDF and the Patent Center receipt list for several files (for example PPA-FS-A: PDF `JX-PPA-FS-A`, receipt list `JK-PPA-FS-A`; PPA-2 to PPA-6, PPA-14, PPA-15, PPA-20D use zero-padded numbers in the PDF and unpadded in the list). Both are shown above; no conclusion is drawn.

- PN-8A, PN-8BC, PN-8D, PN-8E1 and PN-8E2 print their docket on p1 as “Attorney docket number: JX-PPA-030 (proposed)” (and -031, -033, -034, -035 with the same “(proposed)”).

Drawings PDFs referenced below are listed with sha256 in section 8 and section 10.

## 2. FS-B text facts checked against the PDF

- FS-B p1 states the arrangement: “A wide intake opening feeds a cone that tapers toward a throat. An inner door or gate at the throat admits the flow to a short takeoff, preferably a solid takeoff”. (JX-PPA-FS-B, p1)
- FS-B p1: “Delivery through the door is not assumed to be complete.”
- FS-B p5 generic-components sentence: “Generic components named below (for example hoses, ramps, prisms, lenses, diodes, switches, coatings, meters, connectors, wireless links) are known standing alone;”. So the words prisms, lenses, diodes, switches and meters do appear in FS-B, only in that list sentence, and no sentence in FS-B describes a prism converter, a lens converter, diode lining, or tiny wall-type switches as an arrangement.
- FS-B p5 [S02]: “[S02] Measuring and sorting at the door. A converter or a meter may be placed at the inner door, on the paths, or wherever it helps. Shaped entry spots may admit only a designated type (bit, wave, and so on), filtering the flow, and the parts that did not enter may be converted into the right form.”
- FS-B p2 exclusion sentence: “Public bicycle drivetrains, pin-impression or sand-drawing toys, magnetic levitation, rotary distributors, traffic roundabouts, and conveyor belts standing alone are not the invention.” (the word bicycle appears here and in claim 19, p3).
- Words searched in the full FS-B text with zero hits: holdgate, hold-gate, semi, spoke(s), mat(s), thin pins, foam, gel, analog, piano, spark, igniter, vehicle, filament, wall, photodiode, light, funnel, store. (The word “light” has zero hits in FS-B; “wave” has one hit, in the [S02] sentence above.)

## 3. The words (exact text from read only)

**** — 

[Chat quote omitted]

**** — 

[Chat quote omitted]

**** — 

[Chat quote omitted]

**** — 

[Chat quote omitted]

**** — 

[Chat quote omitted]

**** — 

[Chat quote omitted]

**** — 

[Chat quote omitted]

**** — 

[Chat quote omitted]

**** — 

[Chat quote omitted]

**** — 

[Chat quote omitted]

**** — 

[Chat quote omitted]

**** — 

[Chat quote omitted]

**** — 

[Chat quote omitted]

**** — 

[Chat quote omitted]

Item 13 (figure numbers FIG. 57, FIG. 59, FIG. 73, FIG. 1–56) is a drawing fact, not a words line; it is in section 8.

## 4. Elements, one by one

### E01 — Wide intake opening feeding a cone that tapers toward a throat

FS-B claims touching this element: 1, 2.

**The words:** — full text in section 3.

**FS-B text** (JX-PPA-FS-B, 64/205,050, local copy, sha256 `6f4b9a68588723d96e9314877fc929ea0c4221cb61a5ca9d93e8c6b5f55a3cb8`):
- p1: “A wide intake opening feeds a cone that tapers toward a throat. An inner door or gate at the throat admits the flow to a short takeoff, preferably a solid takeoff, that joins a path of the package. Delivery through the door is not assumed to be complete.”
- p2: “1. (Independent — apparatus.) An intake apparatus for a computing package, comprising: an intake opening; a cone coupled to the intake opening and tapering toward a throat; an inner door at the throat; and a short takeoff downstream of the inner door and coupled to a path of the computing package.”
- p2: “2. (Independent — method.) A method of delivering into a computing package, the method comprising: receiving a flow at an intake opening; concentrating the flow through a cone toward a throat; admitting the flow through an inner door at the throat; and conducting the admitted flow along a short takeoff into a path of the computing package.”

**Other filed specs with text on this element:**

- **PPA-16 · 64/205,358 · JX-PPA-016** — RELATED_DIFFERENT_TEXT
  - p12 (related, different sentence): “The energy door may be cone- or funnel-shaped to take in more from outside, as in incorporated application 64/205,050.”
  - p22 (related, different sentence): “16. The system of claim 1, wherein the energy door is cone- or funnel-shaped.”
  - p2 (related, different sentence): “[0003] The paths, lanes, half-pipe lanes, capsules, dots, stacked-cup packing, hops, drop-in refill, store and feed, inner door and intake cone, material regions, and control layer described in those applications may be used with, and are part of the context of, the embodiments described below.”
- **PPA-17 · 64/206,028 · JX-PPA-017** — RELATED_DIFFERENT_TEXT
  - p17 (related, different sentence): “At ends and joints, light is gathered and guided by graded-index tapers 390 (FIG. 23), higher-index guiding regions, lenses 392, and funnels such as the rifled and split-port joints of incorporated application 64/205,061.”
- **PPA-20B · 64/209,206 · JX-PPA-020B** — TEXT_ON_TOPIC
  - p4 (names the same parts/steps) [page carries the label optional design choice]: “840 Intake opening Outer end of the intake (050 FIG. 57) Wide opening that receives flow or signal; may be one large door or a fully open side fed by many straight feeder paths Opening or door 842 Cone Between opening 840 and throat Concentrates the flow toward the throat Tapered cone 844 Inner door At the throat Admits the flow to takeoff 846; delivery through the door is not assumed complete; shared with wheel 860 Door or gate; may carry a regulator or a button fuse box, and a converter or meter 846 Short takeoff From door 844 into a path of package 20 Short run into the package path Preferably a solid takeoff”
  - p26 (names the same parts/steps): “1. A method of building an intake for a computing package, comprising: mounting a cone behind a wide intake opening; fitting an inner door and a gate at a throat of the cone; joining a short solid takeoff from the inner door to a path of the package; placing an index member having a load station aligned with the inner door, an index station and a release station; and placing a catch to receive releases from the release station.”

Note: PPA-16 text says the energy door may be cone- or funnel-shaped; it does not describe an inner door, throat, or a wide opening as in FS-B. PPA-17 sentence is about light at joints, not an intake cone.

**Other filed specs with NO_TEXT_FOUND (30):** PPA-1 (64/204,907), PPA-2 (64/204,951), PPA-3 (64/204,976), PPA-4 (64/204,991), PPA-5 (64/205,008), PPA-6 (64/205,021), PPA-FS-A (64/205,038), PPA-FS-C (64/205,061), PPA-FS-D (64/205,065), PPA-FS-E (64/205,075), PPA-FS-F (64/205,084), PPA-FS-G (64/205,090), PPA-14 (64/205,094), PPA-15 (64/205,101), PPA-18 (64/206,175), PPA-19 (64/209,179), PPA-20A (64/209,196), PPA-20C (64/209,170), PPA-20D (64/209,236), PN-3 (64/209,221), PN-4 (64/209,213), PN-6 (64/209,228), PN-7 (64/209,246), PN-8A (64/209,401), PN-8BC (64/209,404), PN-8D (64/209,407), PN-8E1 (64/209,409), PN-8E2 (64/209,410), PN-9A (64/210,233), PN-9B (64/210,235).

**Search method:** Searched: the full extracted text of every page of the spec (pdftotext -raw, whitespace-normalized) for the exact words, then for the concept with the patterns listed; every hit was read. Patterns for this element: cone, funnel, taper, tapers, throat, wide intake/opening, converge, nozzle, hopper, intake opening.

### E02 — Inner door or gate at the throat admitting flow to the takeoff

FS-B claims touching this element: 1, 2, 6.

**The words:** — full text in section 3.

**FS-B text** (JX-PPA-FS-B, 64/205,050, local copy, sha256 `6f4b9a68588723d96e9314877fc929ea0c4221cb61a5ca9d93e8c6b5f55a3cb8`):
- p1: “An inner door or gate at the throat admits the flow to a short takeoff, preferably a solid takeoff, that joins a path of the package.”
- p3: “6. The apparatus of claim 1, wherein the inner door includes a gate.”

**Other filed specs with text on this element:**

- **PPA-FS-F · 64/205,084 · JX-PPA-FS-F** — RELATED_DIFFERENT_TEXT
  - p1 (related, different sentence): “It may assign a more frequent value to a shorter path, command a load-index-release sequence at an inner door, command a recycle unit to recover not more than the unused remainder, withhold a light-source firing when a held value has not changed, or command power, heat, or short-path use of a rack frame.”
- **PPA-16 · 64/205,358 · JX-PPA-016** — RELATED_DIFFERENT_TEXT
  - p7 (related, different sentence): “[0017] Energy door means the doorway at which power from a supply enters the system and is handed into its paths and parts, including the inner door and intake described in the incorporated applications.”
- **PPA-17 · 64/206,028 · JX-PPA-017** — RELATED_DIFFERENT_TEXT
  - p20 (related, different sentence): “[0069] Superconducting segments 572 (FIG. 32) may be placed at the inner door 570 and at other high-current points, with a cold stage 574.”
  - p17 (related, different sentence): “A splitting converter 370 (FIG. 21) placed right before a heat- or rate-limited gate 372 breaks bits or energy into smaller pieces. This lowers the heat or energy per piece so that more pieces funnel through the gate. A reinstater 374 after the gate puts the pieces back to normal.”
- **PPA-20B · 64/209,206 · JX-PPA-020B** — TEXT_ON_TOPIC
  - p4 (names the same parts/steps) [page carries the label optional design choice]: “844 Inner door At the throat Admits the flow to takeoff 846; delivery through the door is not assumed complete; shared with wheel 860 Door or gate; may carry a regulator or a button fuse box, and a converter or meter”
  - p26 (names the same parts/steps): “1. A method of building an intake for a computing package, comprising: mounting a cone behind a wide intake opening; fitting an inner door and a gate at a throat of the cone; joining a short solid takeoff from the inner door to a path of the package; placing an index member having a load station aligned with the inner door, an index station and a release station; and placing a catch to receive releases from the release station.”
- **PPA-20C · 64/209,170 · JX-PPA-020C** — RELATED_DIFFERENT_TEXT
  - p37 (related, different sentence): “Superconducting segments 572 (FIG. 32) may be placed at the inner door 570 and at other high-current points, with a cold stage 574.”
- **PN-8D · 64/209,407 · JX-PPA-033** — RELATED_DIFFERENT_TEXT
  - p19 (related, different sentence): “8.22 Gate geometry / multi-gate lever: make the gate (bottleneck) larger, smaller, or a different shape, and also try many gates of different sizes (parallel gates), to see [#99]”

Note: Specs quoted under REL name an inner door or a gate for a different purpose (superconducting segments at the inner door; converter before a gate; control-layer command; gate size lever). They do not describe the FS-B door-at-throat arrangement.

**Other filed specs with NO_TEXT_FOUND (27):** PPA-1 (64/204,907), PPA-2 (64/204,951), PPA-3 (64/204,976), PPA-4 (64/204,991), PPA-5 (64/205,008), PPA-6 (64/205,021), PPA-FS-A (64/205,038), PPA-FS-C (64/205,061), PPA-FS-D (64/205,065), PPA-FS-E (64/205,075), PPA-FS-G (64/205,090), PPA-14 (64/205,094), PPA-15 (64/205,101), PPA-18 (64/206,175), PPA-19 (64/209,179), PPA-20A (64/209,196), PPA-20D (64/209,236), PN-3 (64/209,221), PN-4 (64/209,213), PN-6 (64/209,228), PN-7 (64/209,246), PN-8A (64/209,401), PN-8BC (64/209,404), PN-8E1 (64/209,409), PN-8E2 (64/209,410), PN-9A (64/210,233), PN-9B (64/210,235).

**Search method:** Searched: the full extracted text of every page of the spec (pdftotext -raw, whitespace-normalized) for the exact words, then for the concept with the patterns listed; every hit was read. Patterns for this element: inner door, door, gate (as door/gate at an intake/throat), airlock, shutter, valve at intake.

### E03 — Short takeoff, preferably solid, from the inner door into a path of the package

FS-B claims touching this element: 1, 2, 5, 7.

**The words:** — full text in section 3.

**FS-B text** (JX-PPA-FS-B, 64/205,050, local copy, sha256 `6f4b9a68588723d96e9314877fc929ea0c4221cb61a5ca9d93e8c6b5f55a3cb8`):
- p1: “to a short takeoff, preferably a solid takeoff, that joins a path of the package.”
- p3: “5. The apparatus of claim 1, wherein the short takeoff is a solid takeoff.”
- p3: “7. The apparatus of claim 1, in combination with the computing package, the path being a short path of the package.”

**Other filed specs with text on this element:**

- **PPA-FS-C · 64/205,061 · JX-PPA-FS-C** — RELATED_DIFFERENT_TEXT
  - p6 (related, different sentence): “Clear or hollow pipes may serve as the solid short paths and carry laser links and/or wires, including straight pipes with cables through them as multi-power incoming options.”
- **PPA-FS-E · 64/205,075 · JX-PPA-FS-E** — RELATED_DIFFERENT_TEXT
  - p5 (related, different sentence): “A semiconductor core that can ionize may be combined with a noiseweakening material and shielding, a solid straight-through run to the rack, an element that uses the heat generated to convert, and optionally radio waves. Silicon may be used on the store feed, the core, or the converter. A special foam or gel, or a tiny additive or coating, may assist conversion.”
- **PPA-FS-G · 64/205,090 · JX-PPA-FS-G** — RELATED_DIFFERENT_TEXT
  - p6 (related, different sentence): “[S01] Straight-through connection. A path may connect straight through to the rack, so that the feed reaches the rack structure directly (FIG. 79).”
- **PPA-16 · 64/205,358 · JX-PPA-016** — RELATED_DIFFERENT_TEXT
  - p7 (related, different sentence): “32 shows short light and radio links from a rack board to parts in a superunit, alongside solid connections.”
  - p17 (related, different sentence): “a part can often be reached by a short, straight path 206 from the cable.”
- **PPA-20B · 64/209,206 · JX-PPA-020B** — TEXT_ON_TOPIC
  - p4 (names the same parts/steps) [page carries the label optional design choice]: “846 Short takeoff From door 844 into a path of package 20 Short run into the package path Preferably a solid takeoff”
  - p26 (names the same parts/steps): “1. A method of building an intake for a computing package, comprising: mounting a cone behind a wide intake opening; fitting an inner door and a gate at a throat of the cone; joining a short solid takeoff from the inner door to a path of the package; placing an index member having a load station aligned with the inner door, an index station and a release station; and placing a catch to receive releases from the release station.”

Note: REL quotes concern solid or short paths elsewhere in the system (pipes, straight-through run to the rack, short links); none says a short solid takeoff from an inner door.

**Other filed specs with NO_TEXT_FOUND (28):** PPA-1 (64/204,907), PPA-2 (64/204,951), PPA-3 (64/204,976), PPA-4 (64/204,991), PPA-5 (64/205,008), PPA-6 (64/205,021), PPA-FS-A (64/205,038), PPA-FS-D (64/205,065), PPA-FS-F (64/205,084), PPA-14 (64/205,094), PPA-15 (64/205,101), PPA-17 (64/206,028), PPA-18 (64/206,175), PPA-19 (64/209,179), PPA-20A (64/209,196), PPA-20C (64/209,170), PPA-20D (64/209,236), PN-3 (64/209,221), PN-4 (64/209,213), PN-6 (64/209,228), PN-7 (64/209,246), PN-8A (64/209,401), PN-8BC (64/209,404), PN-8D (64/209,407), PN-8E1 (64/209,409), PN-8E2 (64/209,410), PN-9A (64/210,233), PN-9B (64/210,235).

**Search method:** Searched: the full extracted text of every page of the spec (pdftotext -raw, whitespace-normalized) for the exact words, then for the concept with the patterns listed; every hit was read. Patterns for this element: takeoff, take-off, solid takeoff, short run/stub/straight-through run from a door to a path.

### E04 — inner>path>store or inner>store>path; straight to path where no store is needed

FS-B claims touching this element: none (no FS-B claim or sentence uses a store at the door).

**The words:** — full text in section 3.

**FS-B text** (JX-PPA-FS-B, 64/205,050, local copy, sha256 `6f4b9a68588723d96e9314877fc929ea0c4221cb61a5ca9d93e8c6b5f55a3cb8`):
- No sentence in FS-B describes this element (see search words under the element; zero hits unless stated).

**Other filed specs with text on this element:**

- **PPA-FS-D · 64/205,065 · JX-PPA-FS-D** — RELATED_DIFFERENT_TEXT
  - p1 (related, different sentence): “A front buffer may be coupled between a tray or door and the store.”
  - p2 (related, different sentence): “5. The apparatus of claim 1, further comprising a front buffer between a path or door and the store.”
- **PPA-16 · 64/205,358 · JX-PPA-016** — RELATED_DIFFERENT_TEXT
  - p21 (related, different sentence): “2. The system of claim 1, wherein no separate store stage and no separate feed stage is provided between the energy door and the at least one part.”
- **PPA-20B · 64/209,206 · JX-PPA-020B** — RELATED_DIFFERENT_TEXT
  - p6 (related, different sentence) [page carries the label optional design choice]: “886 Front buffer Between a path or door and store 880 Buffers ahead of the store”

Note: FS-B spec text has no sentence about a store or the order of inner door, path and store.

**Other filed specs with NO_TEXT_FOUND (30):** PPA-1 (64/204,907), PPA-2 (64/204,951), PPA-3 (64/204,976), PPA-4 (64/204,991), PPA-5 (64/205,008), PPA-6 (64/205,021), PPA-FS-A (64/205,038), PPA-FS-C (64/205,061), PPA-FS-E (64/205,075), PPA-FS-F (64/205,084), PPA-FS-G (64/205,090), PPA-14 (64/205,094), PPA-15 (64/205,101), PPA-17 (64/206,028), PPA-18 (64/206,175), PPA-19 (64/209,179), PPA-20A (64/209,196), PPA-20C (64/209,170), PPA-20D (64/209,236), PN-3 (64/209,221), PN-4 (64/209,213), PN-6 (64/209,228), PN-7 (64/209,246), PN-8A (64/209,401), PN-8BC (64/209,404), PN-8D (64/209,407), PN-8E1 (64/209,409), PN-8E2 (64/209,410), PN-9A (64/210,233), PN-9B (64/210,235).

**Search method:** Searched: the full extracted text of every page of the spec (pdftotext -raw, whitespace-normalized) for the exact words, then for the concept with the patterns listed; every hit was read. Patterns for this element: store/buffer/cache at or after the inner door, "straight to the path", buffer at the beginning, source>door>path ordering.

### E05 — Delivery through the door not assumed complete / partial

FS-B claims touching this element: 13.

**The words:** — full text in section 3.

**FS-B text** (JX-PPA-FS-B, 64/205,050, local copy, sha256 `6f4b9a68588723d96e9314877fc929ea0c4221cb61a5ca9d93e8c6b5f55a3cb8`):
- p1: “Delivery through the door is not assumed to be complete.”
- p3: “13. The method of claim 2, wherein delivery through the inner door is partial rather than complete.”

**Other filed specs with text on this element:**

- **PPA-20B · 64/209,206 · JX-PPA-020B** — TEXT_ON_TOPIC
  - p4 (names the same parts/steps) [page carries the label optional design choice]: “844 Inner door At the throat Admits the flow to takeoff 846; delivery through the door is not assumed complete; shared with wheel 860 Door or gate; may carry a regulator or a button fuse box, and a converter or meter”

**Other filed specs with NO_TEXT_FOUND (32):** PPA-1 (64/204,907), PPA-2 (64/204,951), PPA-3 (64/204,976), PPA-4 (64/204,991), PPA-5 (64/205,008), PPA-6 (64/205,021), PPA-FS-A (64/205,038), PPA-FS-C (64/205,061), PPA-FS-D (64/205,065), PPA-FS-E (64/205,075), PPA-FS-F (64/205,084), PPA-FS-G (64/205,090), PPA-14 (64/205,094), PPA-15 (64/205,101), PPA-16 (64/205,358), PPA-17 (64/206,028), PPA-18 (64/206,175), PPA-19 (64/209,179), PPA-20A (64/209,196), PPA-20C (64/209,170), PPA-20D (64/209,236), PN-3 (64/209,221), PN-4 (64/209,213), PN-6 (64/209,228), PN-7 (64/209,246), PN-8A (64/209,401), PN-8BC (64/209,404), PN-8D (64/209,407), PN-8E1 (64/209,409), PN-8E2 (64/209,410), PN-9A (64/210,233), PN-9B (64/210,235).

**Search method:** Searched: the full extracted text of every page of the spec (pdftotext -raw, whitespace-normalized) for the exact words, then for the concept with the patterns listed; every hit was read. Patterns for this element: not assumed complete, partial delivery, incomplete delivery through a door, delivery through the door.

### E06 — Index member among load, index and release stations; inner door aligned with load station; load-index-release method

FS-B claims touching this element: 3, 4, 11, 15, 17.

**The words:** — full text in section 3.

**FS-B text** (JX-PPA-FS-B, 64/205,050, local copy, sha256 `6f4b9a68588723d96e9314877fc929ea0c4221cb61a5ca9d93e8c6b5f55a3cb8`):
- p1: “an index member is rotatable or indexable among stations, including a load station aligned with the inner door, an index station, and a release station that delivers to a catch, which may be a conveyor.”
- p2: “3. (Independent — apparatus.) An indexing release apparatus for a computing package, comprising: an index member rotatable or indexable among a plurality of stations including a load station, an index station, and a release station; an inner door aligned with the load station; and a catch disposed to receive a release from the release station.”
- p2-3: “4. (Independent — method.) A method of sequenced intake into a computing package, the method comprising: loading at a load station through an inner door; indexing an index member to a next station; and releasing at a release station to a catch.”
- p3: “15. The apparatus of claim 3, wherein the stations further include a catch station aligned with the catch.”

**Other filed specs with text on this element:**

- **PPA-FS-F · 64/205,084 · JX-PPA-FS-F** — RELATED_DIFFERENT_TEXT
  - p1 (related, different sentence): “It may assign a more frequent value to a shorter path, command a load-index-release sequence at an inner door, command a recycle unit to recover not more than the unused remainder, withhold a light-source firing when a held value has not changed, or command power, heat, or short-path use of a rack frame.”
  - p2 (related, different sentence): “5. The system of claim 1, wherein the control layer is further configured to command a load, index, and release sequence at an inner door.”
  - p2 (related, different sentence): “coordinate an inner-door or indexing release;”
- **PPA-20B · 64/209,206 · JX-PPA-020B** — TEXT_ON_TOPIC
  - p4 (names the same parts/steps) [page carries the label optional design choice]: “860 Index member Beside door 844 (050 FIG. 59) Rotates or indexes among stations Pocketed wheel; rotating door 870 as an alternate 862 Load station Aligned with door 844 Receives a load from the door Station on 860 864 Index station Next station on 860 Holds while the member advances Station on 860 866 Release station After 864 Releases to catch 868 Station on 860 868 Catch Below or after 866 Receives the release Conveyor or other catch 870 Rotating door”
  - p26 (names the same parts/steps): “1. A method of building an intake for a computing package, comprising: mounting a cone behind a wide intake opening; fitting an inner door and a gate at a throat of the cone; joining a short solid takeoff from the inner door to a path of the package; placing an index member having a load station aligned with the inner door, an index station and a release station; and placing a catch to receive releases from the release station.”
- **PN-8E2 · 64/209,410 · JX-PPA-035** — RELATED_DIFFERENT_TEXT
  - p30 (related, different sentence): “6165 — Carousel tool caddy on the shell (mechanism detail for the "stock the old and swap new"): indexed slots, ~4/8/12 per unit, adds ~5-10% mass.”

Note: PPA-FS-F quotes are about a control layer commanding the sequence at an inner door; they do not describe an index member, stations or a catch.

**Other filed specs with NO_TEXT_FOUND (30):** PPA-1 (64/204,907), PPA-2 (64/204,951), PPA-3 (64/204,976), PPA-4 (64/204,991), PPA-5 (64/205,008), PPA-6 (64/205,021), PPA-FS-A (64/205,038), PPA-FS-C (64/205,061), PPA-FS-D (64/205,065), PPA-FS-E (64/205,075), PPA-FS-G (64/205,090), PPA-14 (64/205,094), PPA-15 (64/205,101), PPA-16 (64/205,358), PPA-17 (64/206,028), PPA-18 (64/206,175), PPA-19 (64/209,179), PPA-20A (64/209,196), PPA-20C (64/209,170), PPA-20D (64/209,236), PN-3 (64/209,221), PN-4 (64/209,213), PN-6 (64/209,228), PN-7 (64/209,246), PN-8A (64/209,401), PN-8BC (64/209,404), PN-8D (64/209,407), PN-8E1 (64/209,409), PN-9A (64/210,233), PN-9B (64/210,235).

**Search method:** Searched: the full extracted text of every page of the spec (pdftotext -raw, whitespace-normalized) for the exact words, then for the concept with the patterns listed; every hit was read. Patterns for this element: index/indexing member, load station, release station, load-index-release, indexable, carousel, turret, revolver, stations.

### E07 — Catch that may be a conveyor

FS-B claims touching this element: 3, 8, 12.

**The words:** — full text in section 3.

**FS-B text** (JX-PPA-FS-B, 64/205,050, local copy, sha256 `6f4b9a68588723d96e9314877fc929ea0c4221cb61a5ca9d93e8c6b5f55a3cb8`):
- p1: “a release station that delivers to a catch, which may be a conveyor.”
- p3: “8. The apparatus of claim 3, wherein the catch is a conveyor.”
- p3: “12. The method of claim 4, further comprising catching the release on a conveyor.”

**Other filed specs with text on this element:**

- **PPA-FS-C · 64/205,061 · JX-PPA-FS-C** — RELATED_DIFFERENT_TEXT
  - p2 (related, different sentence): “Public parallelism, packing, pin-impression or sand-drawing toys, rotary distributors, traffic roundabouts, star couplers, and conveyor belts standing alone are not the invention.”
- **PPA-17 · 64/206,028 · JX-PPA-017** — RELATED_DIFFERENT_TEXT
  - p31 (related, different sentence): “a cilia conveyor 794 of beating elements that moves caught particles toward a purge;”
- **PPA-20B · 64/209,206 · JX-PPA-020B** — TEXT_ON_TOPIC
  - p4 (names the same parts/steps) [page carries the label optional design choice]: “868 Catch Below or after 866 Receives the release Conveyor or other catch”
- **PN-8E1 · 64/209,409 · JX-PPA-034** — RELATED_DIFFERENT_TEXT
  - p19 (related, different sentence): “4884 — the PL1 reframe (–): instead of conveyor and trays, a rifle-volleys + artillery model”

**Other filed specs with NO_TEXT_FOUND (29):** PPA-1 (64/204,907), PPA-2 (64/204,951), PPA-3 (64/204,976), PPA-4 (64/204,991), PPA-5 (64/205,008), PPA-6 (64/205,021), PPA-FS-A (64/205,038), PPA-FS-D (64/205,065), PPA-FS-E (64/205,075), PPA-FS-F (64/205,084), PPA-FS-G (64/205,090), PPA-14 (64/205,094), PPA-15 (64/205,101), PPA-16 (64/205,358), PPA-18 (64/206,175), PPA-19 (64/209,179), PPA-20A (64/209,196), PPA-20C (64/209,170), PPA-20D (64/209,236), PN-3 (64/209,221), PN-4 (64/209,213), PN-6 (64/209,228), PN-7 (64/209,246), PN-8A (64/209,401), PN-8BC (64/209,404), PN-8D (64/209,407), PN-8E2 (64/209,410), PN-9A (64/210,233), PN-9B (64/210,235).

**Search method:** Searched: the full extracted text of every page of the spec (pdftotext -raw, whitespace-normalized) for the exact words, then for the concept with the patterns listed; every hit was read. Patterns for this element: catch, catches, conveyor, conveyer, belt that receives a release.

### E08 — Index member as a pocketed wheel; rotating door as an alternate

FS-B claims touching this element: 9, 10, 18.

**The words:** — full text in section 3.

**FS-B text** (JX-PPA-FS-B, 64/205,050, local copy, sha256 `6f4b9a68588723d96e9314877fc929ea0c4221cb61a5ca9d93e8c6b5f55a3cb8`):
- p1: “A rotating door is an alternate to a pocketed wheel.”
- p3: “9. The apparatus of claim 3, wherein the index member is a wheel having pockets at the stations.”
- p3: “10. The apparatus of claim 3, wherein the index member is a rotating door.”
- p3: “18. The apparatus of claim 10, wherein the rotating door is an alternate to a pocketed wheel.”

**Other filed specs with text on this element:**

- **PPA-20B · 64/209,206 · JX-PPA-020B** — TEXT_ON_TOPIC
  - p4 (names the same parts/steps) [page carries the label optional design choice]: “860 Index member Beside door 844 (050 FIG. 59) Rotates or indexes among stations Pocketed wheel; rotating door 870 as an alternate 862 Load station Aligned with door 844 Receives a load from the door Station on 860 864 Index station Next station on 860 Holds while the member advances Station on 860 866 Release station After 864 Releases to catch 868 Station on 860 868 Catch Below or after 866 Receives the release Conveyor or other catch 870 Rotating door”
- **PN-8E2 · 64/209,410 · JX-PPA-035** — RELATED_DIFFERENT_TEXT
  - p30 (related, different sentence): “6165 — Carousel tool caddy on the shell (mechanism detail for the "stock the old and swap new"): indexed slots, ~4/8/12 per unit, adds ~5-10% mass.”
- **PN-9A · 64/210,233 · JX-PPA-037** — RELATED_DIFFERENT_TEXT
  - p3 (related, different sentence): “Rooms with doors, each holding prisms, holdgates or PIN diodes, trap and register stray light, and may slide, spin and take several shapes (section 6.14)”

**Other filed specs with NO_TEXT_FOUND (30):** PPA-1 (64/204,907), PPA-2 (64/204,951), PPA-3 (64/204,976), PPA-4 (64/204,991), PPA-5 (64/205,008), PPA-6 (64/205,021), PPA-FS-A (64/205,038), PPA-FS-C (64/205,061), PPA-FS-D (64/205,065), PPA-FS-E (64/205,075), PPA-FS-F (64/205,084), PPA-FS-G (64/205,090), PPA-14 (64/205,094), PPA-15 (64/205,101), PPA-16 (64/205,358), PPA-17 (64/206,028), PPA-18 (64/206,175), PPA-19 (64/209,179), PPA-20A (64/209,196), PPA-20C (64/209,170), PPA-20D (64/209,236), PN-3 (64/209,221), PN-4 (64/209,213), PN-6 (64/209,228), PN-7 (64/209,246), PN-8A (64/209,401), PN-8BC (64/209,404), PN-8D (64/209,407), PN-8E1 (64/209,409), PN-9B (64/210,235).

**Search method:** Searched: the full extracted text of every page of the spec (pdftotext -raw, whitespace-normalized) for the exact words, then for the concept with the patterns listed; every hit was read. Patterns for this element: pocketed wheel, wheel with pockets, rotating door, rotary door, revolving door, spin/rotate wheel.

### E09 — holdgate at the inner (door) and "semi" on the end (words only; neither word is in FS-B)

FS-B claims touching this element: none.

**The words:** — full text in section 3.

**FS-B text** (JX-PPA-FS-B, 64/205,050, local copy, sha256 `6f4b9a68588723d96e9314877fc929ea0c4221cb61a5ca9d93e8c6b5f55a3cb8`):
- No sentence in FS-B describes this element (see search words under the element; zero hits unless stated).

**Other filed specs with text on this element:**

- **PPA-FS-A · 64/205,038 · JX-PPA-FS-A** — RELATED_DIFFERENT_TEXT
  - p1 (related, different sentence): “First, a storage element holds a data value until an incoming bit differs from that value. When the incoming bit matches the held value, the held value is left unchanged and a light source used to write or refresh need not be fired.”
- **PPA-17 · 64/206,028 · JX-PPA-017** — RELATED_DIFFERENT_TEXT
  - p10 (related, different sentence): “[0018] Hold-until-change element (also called a HoldGate) means a storage element that holds a value until a different value arrives and fires (updates and signals) only on a change. It is described in incorporated application 64/205,038.”
- **PPA-20A · 64/209,196 · JX-PPA-020A** — RELATED_DIFFERENT_TEXT
  - p21 (related, different sentence): “630 computing package base (HoldGate, TwinPath and gating) Filed FS-A FIG. 43 Shown on filed FS-A FIG. 43. No function is added here beyond the sheet.”
- **PN-8A · 64/209,401 · JX-PPA-030** — RELATED_DIFFERENT_TEXT
  - p27 (related, different sentence): “The words: "" … ”
  - p33 (related, different sentence): “HoldGate latch placement version 1: receiving end only of each lane (base-v6 "Latch: all three placements as versions", 2026-11-16) [HLATHGRX1; the chain version]”
- **PN-8BC · 64/209,404 · JX-PPA-031** — RELATED_DIFFERENT_TEXT
  - p38 (related, different sentence): “5871 — all the latch forms together, every mode selectable: material latch-levers , HoldGate placements”
- **PN-8E1 · 64/209,409 · JX-PPA-034** — RELATED_DIFFERENT_TEXT
  - p17 (related, different sentence): “4872 — HoldGate activity predicts power/cooling needs”
  - p34 (related, different sentence): “per-bit HoldGate at the receiving end plus bistable latch flipping a polarizer on the core light lanes”
- **PN-9A · 64/210,233 · JX-PPA-037** — RELATED_DIFFERENT_TEXT
  - p11 (related, different sentence): “a holdgate 9276 (the hold-then-release gate of the incorporated applications) and a PIN photodiode at the room catch point 9277 (FIG. 18).”
  - p17 (related, different sentence): “A light-trap room structure comprising: a plurality of rooms, each room having walls and a door; and, in each room, at least one catch element selected from a prism, a reverse prism, a holdgate and a PIN photodiode, positioned to catch and register light that was separated by a prism and not delivered to its output, so that the leftover light is contained within the room; wherein the door of each room is openable to pass data between that room and a neighbouring room.”

Note: The word holdgate (any case) is in PPA-17, PN-8A, PN-8BC, PN-8E1, PN-9A text, and PPA-20A p21 as a table label. None of the quoted sentences places a holdgate at an inner door. "Semi" (as in) is in no other spec: the only hit for the string is "semi-enclosed" in PN-8A p2 (cable tray).

**Other filed specs with NO_TEXT_FOUND (26):** PPA-1 (64/204,907), PPA-2 (64/204,951), PPA-3 (64/204,976), PPA-4 (64/204,991), PPA-5 (64/205,008), PPA-6 (64/205,021), PPA-FS-C (64/205,061), PPA-FS-D (64/205,065), PPA-FS-E (64/205,075), PPA-FS-F (64/205,084), PPA-FS-G (64/205,090), PPA-14 (64/205,094), PPA-15 (64/205,101), PPA-16 (64/205,358), PPA-18 (64/206,175), PPA-19 (64/209,179), PPA-20B (64/209,206), PPA-20C (64/209,170), PPA-20D (64/209,236), PN-3 (64/209,221), PN-4 (64/209,213), PN-6 (64/209,228), PN-7 (64/209,246), PN-8D (64/209,407), PN-8E2 (64/209,410), PN-9B (64/210,235).

**Search method:** Searched: the full extracted text of every page of the spec (pdftotext -raw, whitespace-normalized) for the exact words, then for the concept with the patterns listed; every hit was read. Patterns for this element: holdgate, hold-gate, hold gate, hold-until-change, "semi" (whole word and substring), latch at an inner door.

### E10 — Same inner door used by cone intake and indexing apparatus; intake at a tray or rack; system with rack, tray, package

FS-B claims touching this element: 11, 14, 16, 17.

**The words:** no separate the-words line found; spec text is:

**FS-B text** (JX-PPA-FS-B, 64/205,050, local copy, sha256 `6f4b9a68588723d96e9314877fc929ea0c4221cb61a5ca9d93e8c6b5f55a3cb8`):
- p1: “The same inner door may serve both the cone intake and the indexing apparatus. The arrangement may be used at a tray or rack that holds the package.”
- p3: “14. The apparatus of claim 1, wherein the cone, the inner door, and the short takeoff are disposed at an intake of a tray or rack that holds the computing package.”
- p3: “16. A computing system comprising a rack, a tray in the rack, a computing package on the tray, the intake apparatus of claim 1, and the indexing release apparatus of claim 3.”

**Other filed specs with text on this element:**

- **PPA-FS-F · 64/205,084 · JX-PPA-FS-F** — RELATED_DIFFERENT_TEXT
  - p1 (related, different sentence): “It may assign a more frequent value to a shorter path, command a load-index-release sequence at an inner door, command a recycle unit to recover not more than the unused remainder, withhold a light-source firing when a held value has not changed, or command power, heat, or short-path use of a rack frame.”
- **PPA-17 · 64/206,028 · JX-PPA-017** — RELATED_DIFFERENT_TEXT
  - p2 (related, different sentence): “The computing package, trays, towers, light paths, hold-until-change storage, unequal-delay paths, prism converter, reverse prism, intake and inner door, path families, material regions, control layer, enclosures, instruction translator, containment layer, and chambered cables described in those applications may be used with the embodiments below.”
- **PPA-20B · 64/209,206 · JX-PPA-020B** — TEXT_ON_TOPIC
  - p4 (names the same parts/steps) [page carries the label optional design choice]: “Mount cone 842 behind opening 840; fit door 844 and gate 848 at the throat; join takeoff 846 from door 844 to the package path; place member 860 with load station 862 aligned to door 844; fit stations 864 and 866 and catch 868; add the optional ratio mechanism, pin or granular array, levitation support, hub and meter. Sequence of use: load at door 844, index, release, catch.”

**Other filed specs with NO_TEXT_FOUND (30):** PPA-1 (64/204,907), PPA-2 (64/204,951), PPA-3 (64/204,976), PPA-4 (64/204,991), PPA-5 (64/205,008), PPA-6 (64/205,021), PPA-FS-A (64/205,038), PPA-FS-C (64/205,061), PPA-FS-D (64/205,065), PPA-FS-E (64/205,075), PPA-FS-G (64/205,090), PPA-14 (64/205,094), PPA-15 (64/205,101), PPA-16 (64/205,358), PPA-18 (64/206,175), PPA-19 (64/209,179), PPA-20A (64/209,196), PPA-20C (64/209,170), PPA-20D (64/209,236), PN-3 (64/209,221), PN-4 (64/209,213), PN-6 (64/209,228), PN-7 (64/209,246), PN-8A (64/209,401), PN-8BC (64/209,404), PN-8D (64/209,407), PN-8E1 (64/209,409), PN-8E2 (64/209,410), PN-9A (64/210,233), PN-9B (64/210,235).

**Search method:** Searched: the full extracted text of every page of the spec (pdftotext -raw, whitespace-normalized) for the exact words, then for the concept with the patterns listed; every hit was read. Patterns for this element: same inner door, tray or rack intake, rack + tray + package system, intake and indexing together.

### E11 — #157 selectable-ratio mechanism (gears of different sizes, chain, main/crank gear, shifter/throttle) coupled to the index member

FS-B claims touching this element: 19, 20, 24.

**The words:**, — full text in section 3.

**FS-B text** (JX-PPA-FS-B, 64/205,050, local copy, sha256 `6f4b9a68588723d96e9314877fc929ea0c4221cb61a5ca9d93e8c6b5f55a3cb8`):
- p1: “a selectable-ratio mechanism (gears of different sizes, a chain or other coupling, a main or crank gear, and a shifter or throttle) coupled to the index member;”
- p3: “19. The apparatus of claim 3, further comprising a selectable-ratio mechanism coupled to the index member, the mechanism including a plurality of gears of different sizes, at least one chain or coupling, a main or crank gear, and a shifter or throttle, without claiming a public bicycle drivetrain standing alone and without claiming a measured efficiency result.”
- p3: “20. The method of claim 4, further comprising selecting a ratio of a selectable-ratio mechanism coupled to the index member to match a load, without claiming a measured efficiency result.”

**Other filed specs with text on this element:**

- **PPA-FS-F · 64/205,084 · JX-PPA-FS-F** — TEXT_ON_TOPIC
  - p1 (names the same parts/steps): “It may also command, as combinations in this system only: a selectable-ratio shifter or throttle; a controlled shunt or bypass that is not an uncontrolled short, used to pause or regulate a flow and not to boost useful output above a source; a regulator that throttles, pauses, or regulates flow;”
  - p3 (names the same parts/steps): “18. The system of claim 1, further comprising a selectable-ratio mechanism including a plurality of gears of different sizes, at least one chain or coupling, a main or crank gear, and a shifter or throttle, the control layer being configured to command the shifter or throttle, without claiming a public bicycle drivetrain standing alone.”
  - p3 (names the same parts/steps): “20. The controller of claim 3, further configured to command at least one of a selectable-ratio shifter or throttle, a controlled shunt or bypass that is not an uncontrolled short, and a regulator that throttles, pauses, or regulates flow, without claiming a boost of useful output above a source and without claiming a public regulator standing alone.”
  - p2 (names the same parts/steps): “Public schedulers, bicycle drivetrains, shunt or series regulators, magnetic levitation, and pinimpression or sand-drawing toys standing alone are not the invention.”
- **PPA-14 · 64/205,094 · JX-PPA-014** — RELATED_DIFFERENT_TEXT
  - p6 (related, different sentence): “clock-and-gear arrangements may be used,”
- **PPA-17 · 64/206,028 · JX-PPA-017** — RELATED_DIFFERENT_TEXT
  - p5 (related, different sentence): “A master pulsed source feeds equal-length radial spokes ("sun gear") for the clock.”
- **PPA-20B · 64/209,206 · JX-PPA-020B** — TEXT_ON_TOPIC
  - p4 (names the same parts/steps) [page carries the label optional design choice]: “Further parts, unnumbered: a selectable-ratio mechanism coupled to member 860 (gears of different sizes, a chain or other coupling, a main or crank gear, and a shifter or throttle);”
  - p7 (names the same parts/steps) [page carries the label optional design choice]: “Further commanded parts, unnumbered (084 FIG. 78): a selectable-ratio shifter or throttle; a controlled shunt or bypass that pauses or regulates flow; a regulator;”
- **PN-8D · 64/209,407 · JX-PPA-033** — TEXT_ON_TOPIC
  - p27 (names the same parts/steps): “8.33 Bicycle-drivetrain-inspired selectable-ratio mechanism: spokes, multiple lined-up gears of different sizes, chain(s), a main/crank gear, and a gear-shifter/throttle [#157]”
  - p27 (names the same parts/steps): “Bicycle-drivetrain-inspired selectable-ratio mechanism: spokes, multiple lined-up gears of different sizes, chain(s), a main/crank gear, and a gear-shifter/throttle. Reference numerals 7330–7332 are shown in FIG. 33.”

Note: PPA-14 and PPA-17 sentences are about key arrangements and clock spokes, not a bicycle-style gear/chain/shifter mechanism.

**Other filed specs with NO_TEXT_FOUND (28):** PPA-1 (64/204,907), PPA-2 (64/204,951), PPA-3 (64/204,976), PPA-4 (64/204,991), PPA-5 (64/205,008), PPA-6 (64/205,021), PPA-FS-A (64/205,038), PPA-FS-C (64/205,061), PPA-FS-D (64/205,065), PPA-FS-E (64/205,075), PPA-FS-G (64/205,090), PPA-15 (64/205,101), PPA-16 (64/205,358), PPA-18 (64/206,175), PPA-19 (64/209,179), PPA-20A (64/209,196), PPA-20C (64/209,170), PPA-20D (64/209,236), PN-3 (64/209,221), PN-4 (64/209,213), PN-6 (64/209,228), PN-7 (64/209,246), PN-8A (64/209,401), PN-8BC (64/209,404), PN-8E1 (64/209,409), PN-8E2 (64/209,410), PN-9A (64/210,233), PN-9B (64/210,235).

**Search method:** Searched: the full extracted text of every page of the spec (pdftotext -raw, whitespace-normalized) for the exact words, then for the concept with the patterns listed; every hit was read. Patterns for this element: selectable-ratio, gear, gears, chain, crank, shifter, throttle, bicycle, drivetrain, spokes, sprocket, gearbox.

### E12 — #160 reconfigurable displacement array of pins or displaceable granular medium (pin-screen / sand-screen)

FS-B claims touching this element: 21, 24.

**The words:** — full text in section 3.

**FS-B text** (JX-PPA-FS-B, 64/205,050, local copy, sha256 `6f4b9a68588723d96e9314877fc929ea0c4221cb61a5ca9d93e8c6b5f55a3cb8`):
- p1: “a reconfigurable displacement array of pins or a displaceable granular medium to change a local arrangement, a local push, or which stations are used;”
- p3: “21. The apparatus of claim 3, further comprising a reconfigurable displacement array of pins or a displaceable granular medium, configured to change a local arrangement, a local push, or which of the stations is used, without claiming a public pin-impression toy or sand-drawing screen standing alone.”

**Other filed specs with text on this element:**

- **PPA-FS-C · 64/205,061 · JX-PPA-FS-C** — TEXT_ON_TOPIC
  - p1-2 (names the same parts/steps): “a reconfigurable displacement array of pins or a displaceable granular medium to change which lanes or nodes are used;”
  - p2 (names the same parts/steps): “Public parallelism, packing, pin-impression or sand-drawing toys, rotary distributors, traffic roundabouts, star couplers, and conveyor belts standing alone are not the invention.”
  - p4 (names the same parts/steps): “24. The path system of claim 2, further comprising a reconfigurable displacement array of pins or a displaceable granular medium along the path, configured to change which lanes or nodes are used, without claiming a public pin-impression toy or sand-drawing screen standing alone.”
- **PPA-FS-F · 64/205,084 · JX-PPA-FS-F** — TEXT_ON_TOPIC
  - p1 (names the same parts/steps): “a reconfigurable displacement array of pins or a displaceable granular medium that changes what is used.”
  - p4 (names the same parts/steps): “22. The system of claim 1, further comprising a reconfigurable displacement array of pins or a displaceable granular medium, the control layer being configured to command which elements of the array are used, without claiming a public pin-impression toy or sand-drawing screen standing alone.”
- **PPA-19 · 64/209,179 · JX-PPA-019** — RELATED_DIFFERENT_TEXT
  - p12 (related, different sentence): “[0065] Hands and end effectors 188 include: a granular jamming gripper for light or irregular items;”
- **PPA-20B · 64/209,206 · JX-PPA-020B** — TEXT_ON_TOPIC
  - p4 (names the same parts/steps) [page carries the label optional design choice]: “a reconfigurable displacement array of pins or a displaceable granular medium that changes the local arrangement or which stations are used;”
- **PN-8D · 64/209,407 · JX-PPA-033** — RELATED_DIFFERENT_TEXT
  - p43 (related, different sentence): “.”

Note: PPA-19 (gripper) and PN-8D (vibration composite) mention granular or sand material for different uses.

**Other filed specs with NO_TEXT_FOUND (28):** PPA-1 (64/204,907), PPA-2 (64/204,951), PPA-3 (64/204,976), PPA-4 (64/204,991), PPA-5 (64/205,008), PPA-6 (64/205,021), PPA-FS-A (64/205,038), PPA-FS-D (64/205,065), PPA-FS-E (64/205,075), PPA-FS-G (64/205,090), PPA-14 (64/205,094), PPA-15 (64/205,101), PPA-16 (64/205,358), PPA-17 (64/206,028), PPA-18 (64/206,175), PPA-20A (64/209,196), PPA-20C (64/209,170), PPA-20D (64/209,236), PN-3 (64/209,221), PN-4 (64/209,213), PN-6 (64/209,228), PN-7 (64/209,246), PN-8A (64/209,401), PN-8BC (64/209,404), PN-8E1 (64/209,409), PN-8E2 (64/209,410), PN-9A (64/210,233), PN-9B (64/210,235).

**Search method:** Searched: the full extracted text of every page of the spec (pdftotext -raw, whitespace-normalized) for the exact words, then for the concept with the patterns listed; every hit was read. Patterns for this element: pin array, pins, pin-impression, sand, granular, displacement array, pin-screen, sand-screen, jamming.

### E13 — #161 magnetic or diamagnetic levitation support (floating on magnets)

FS-B claims touching this element: 22, 24.

**The words:** — full text in section 3.

**FS-B text** (JX-PPA-FS-B, 64/205,050, local copy, sha256 `6f4b9a68588723d96e9314877fc929ea0c4221cb61a5ca9d93e8c6b5f55a3cb8`):
- p1: “a magnetic or diamagnetic levitation support for the index member or the catch to reduce contact loss, which is not a lossless or free-energy support;”
- p3-4: “22. The apparatus of claim 3, further comprising a magnetic or diamagnetic levitation support for the index member or the catch, configured to reduce contact loss, without claiming public magnetic levitation standing alone and without claiming a lossless or over-unity result.”

**Other filed specs with text on this element:**

- **PPA-FS-C · 64/205,061 · JX-PPA-FS-C** — RELATED_DIFFERENT_TEXT
  - p8 (related, different sentence): “Like-charge repulsion, magnetic levitation, and packed vehicles standing alone are not claimed standing alone (FIG. 81).”
- **PPA-FS-E · 64/205,075 · JX-PPA-FS-E** — TEXT_ON_TOPIC
  - p1-2 (names the same parts/steps): “and a magnetic or diamagnetic levitation support for a tray, package, or placed element, configured to reduce contact loss, which is not a lossless or free-energy support.”
  - p3 (names the same parts/steps): “23. The computing rack of claim 4, further comprising a magnetic or diamagnetic levitation support for a tray or package held by the rack, configured to reduce contact loss, without claiming public magnetic levitation standing alone and without claiming a lossless or over-unity result.”
  - p4 (names the same parts/steps): “24. The computing package of claim 2, further comprising a magnetic or diamagnetic levitation support for a placed element, configured to reduce contact loss, without claiming public magnetic levitation standing alone and without claiming a lossless or over-unity result.”
- **PPA-FS-F · 64/205,084 · JX-PPA-FS-F** — TEXT_ON_TOPIC
  - p1 (names the same parts/steps): “a magnetic or diamagnetic levitation support; and a reconfigurable displacement array of pins or a displaceable granular medium that changes what is used.”
  - p3 (names the same parts/steps): “21. The system of claim 1, further comprising a magnetic or diamagnetic levitation support, the control layer being configured to command or permit that support, without claiming public”
- **PPA-16 · 64/205,358 · JX-PPA-016** — RELATED_DIFFERENT_TEXT
  - p10 (related, different sentence): “Passive charge or magnetic lift alone is not laterally stable, so the cup geometry and walls remain the hold and the charge assist is optional.”
- **PPA-20B · 64/209,206 · JX-PPA-020B** — TEXT_ON_TOPIC
  - p4 (names the same parts/steps) [page carries the label optional design choice]: “a magnetic or diamagnetic levitation support for member 860 or catch 868 to reduce contact loss;”
  - p6 (names the same parts/steps) [page carries the label optional design choice]: “A magnetic or diamagnetic levitation support may carry a tray, package or placed element.”
  - p7 (names the same parts/steps) [page carries the label optional design choice]: “Further commanded parts, unnumbered (084 FIG. 78): a selectable-ratio shifter or throttle; a controlled shunt or bypass that pauses or regulates flow; a regulator; a levitation support;”
- **PN-8D · 64/209,407 · JX-PPA-033** — RELATED_DIFFERENT_TEXT
  - p39 (related, different sentence): “The words: "."”
- **PN-8E1 · 64/209,409 · JX-PPA-034** — RELATED_DIFFERENT_TEXT
  - p29 (related, different sentence): “4939 — Degauss-style decaying-field reset for the magnetic latches, magnet-float steering and magnet-based parts (C4).”

Note: REL quotes: FS-C names magnetic levitation as an exclusion; PPA-16 describes charge or magnetic lift as an optional assist on a carrier; PN-8D quotes the words about cars floating on a path; PN-8E1 mentions magnet-float steering. None of those is a levitation support for an index member or catch.

**Other filed specs with NO_TEXT_FOUND (26):** PPA-1 (64/204,907), PPA-2 (64/204,951), PPA-3 (64/204,976), PPA-4 (64/204,991), PPA-5 (64/205,008), PPA-6 (64/205,021), PPA-FS-A (64/205,038), PPA-FS-D (64/205,065), PPA-FS-G (64/205,090), PPA-14 (64/205,094), PPA-15 (64/205,101), PPA-17 (64/206,028), PPA-18 (64/206,175), PPA-19 (64/209,179), PPA-20A (64/209,196), PPA-20C (64/209,170), PPA-20D (64/209,236), PN-3 (64/209,221), PN-4 (64/209,213), PN-6 (64/209,228), PN-7 (64/209,246), PN-8A (64/209,401), PN-8BC (64/209,404), PN-8E2 (64/209,410), PN-9A (64/210,233), PN-9B (64/210,235).

**Search method:** Searched: the full extracted text of every page of the spec (pdftotext -raw, whitespace-normalized) for the exact words, then for the concept with the patterns listed; every hit was read. Patterns for this element: levitation, levitate, maglev, meglev, diamagnetic, magnet float, floating on magnets, magnetic lift.

### E14 — #162 central circulation hub (octagon as example), rotation or field-driven circulation, exit onto sized straight pathways

FS-B claims touching this element: 23, 24.

**The words:** — full text in section 3.

**FS-B text** (JX-PPA-FS-B, 64/205,050, local copy, sha256 `6f4b9a68588723d96e9314877fc929ea0c4221cb61a5ca9d93e8c6b5f55a3cb8`):
- p1-2: “a central circulation hub of a selected shape, including an octagon as an example and not a required shape, that receives incoming flow, circulates it internally by rotation or by a field-driven circulation that does not require a physically spinning body, and exits onto sized straight pathways toward the short takeoff.”
- p2: “Field-driven circulation applies energy or fields to move traffic; it does not create energy.”
- p4: “23. The apparatus of claim 1, further comprising a central circulation hub of a selected shape, the selected shape including an octagon as an example and not as a required shape, the hub being configured to receive incoming flow, circulate the flow internally by rotation or by a field-driven circulation that does not require a physically spinning body, and exit the flow onto sized straight pathways toward the short takeoff, without claiming a public rotary distributor, traffic roundabout, or conveyor belt standing alone, and without claiming that the circulation creates energy.”

**Other filed specs with text on this element:**

- **PPA-FS-C · 64/205,061 · JX-PPA-FS-C** — TEXT_ON_TOPIC
  - p2 (names the same parts/steps): “and a central circulation hub of a selected shape, including an octagon as an example and not a required shape, that receives incoming traffic, circulates it internally by rotation or by a field-driven circulation that does not require a physically spinning body, and exits onto sized straight pathways to the branches or the depot. Circulation does not create energy.”
  - p4 (names the same parts/steps): “25. The branching path system of claim 3, further comprising a central circulation hub of a selected shape, the selected shape including an octagon as an example and not as a required shape, the hub being configured to receive incoming traffic, circulate the traffic internally by rotation or by a field-driven circulation that does not require a physically spinning body, and exit the traffic onto sized straight pathways to the branches or the depot, without claiming a public rotary distributor, traffic roundabout, star coupler, or conveyor belt standing alone, and without claiming that the circulation creates energy.”
  - p4 (names the same parts/steps): “26. The method of claim 4, further comprising circulating incoming traffic through a central hub of a selected shape and exiting onto sized straight pathways, without claiming that the circulation creates energy.”
- **PPA-20B · 64/209,206 · JX-PPA-020B** — TEXT_ON_TOPIC
  - p4 (names the same parts/steps) [page carries the label optional design choice]: “a central circulation hub of a selected shape (an octagon is an example) that circulates incoming flow by rotation or by a field-driven circulation and exits onto sized straight pathways toward takeoff 846;”
- **PN-8D · 64/209,407 · JX-PPA-033** — TEXT_ON_TOPIC
  - p25 (names the same parts/steps): “#162 Central circulate-and-exit pathway hub: an octagon or whatever size or shape is (filed: PPA-FS-B)”

Note: PN-8D p25 is a one-line label naming #162 and "filed: PPA-FS-B"; the hub is not described there.

**Other filed specs with NO_TEXT_FOUND (30):** PPA-1 (64/204,907), PPA-2 (64/204,951), PPA-3 (64/204,976), PPA-4 (64/204,991), PPA-5 (64/205,008), PPA-6 (64/205,021), PPA-FS-A (64/205,038), PPA-FS-D (64/205,065), PPA-FS-E (64/205,075), PPA-FS-F (64/205,084), PPA-FS-G (64/205,090), PPA-14 (64/205,094), PPA-15 (64/205,101), PPA-16 (64/205,358), PPA-17 (64/206,028), PPA-18 (64/206,175), PPA-19 (64/209,179), PPA-20A (64/209,196), PPA-20C (64/209,170), PPA-20D (64/209,236), PN-3 (64/209,221), PN-4 (64/209,213), PN-6 (64/209,228), PN-7 (64/209,246), PN-8A (64/209,401), PN-8BC (64/209,404), PN-8E1 (64/209,409), PN-8E2 (64/209,410), PN-9A (64/210,233), PN-9B (64/210,235).

**Search method:** Searched: the full extracted text of every page of the spec (pdftotext -raw, whitespace-normalized) for the exact words, then for the concept with the patterns listed; every hit was read. Patterns for this element: octagon, hub, central hub, circulation, circulate, roundabout, rotary distributor, field-driven, star coupler.

### E15 —  / feeder paths connected

FS-B claims touching this element: 25.

**The words:** — full text in section 3.

**FS-B text** (JX-PPA-FS-B, 64/205,050, local copy, sha256 `6f4b9a68588723d96e9314877fc929ea0c4221cb61a5ca9d93e8c6b5f55a3cb8`):
- p5: “[S01] Open side and regulator. The intake may be one giant door, or a completely open side, with many straight feeder roads connected and/or a feeder, together with an inner-door regulator or fuse box. The fuse box may use buttons instead of switches (FIG. 73).”
- p5: “FIG. 73 shows a fully open intake side fed by many straight feeder paths, an inner-door regulator or push-button fuse box, a converter or meter at the inner door, and shaped type-entry spots.”
- p5: “25. The apparatus of claim 1, wherein the intake opening is a fully open side fed by a plurality of straight feeder paths, and an inner-door regulator or fuse box regulates admission.”

**Other filed specs with text on this element:**

- **PPA-FS-C · 64/205,061 · JX-PPA-FS-C** — RELATED_DIFFERENT_TEXT
  - p6 (related, different sentence): “A straight road of several big and small lanes may have shoulder lanes, or parts of shoulder lanes, that widen outward and are used only in jams.”
  - p1 (related, different sentence): “a wider or open lane, a stacked or tall lane, and branching from a trunk”
- **PPA-FS-G · 64/205,090 · JX-PPA-FS-G** — RELATED_DIFFERENT_TEXT
  - p6 (related, different sentence): “[S01] Straight-through connection. A path may connect straight through to the rack, so that the feed reaches the rack structure directly (FIG. 79).”
- **PPA-20B · 64/209,206 · JX-PPA-020B** — TEXT_ON_TOPIC
  - p4 (names the same parts/steps) [page carries the label optional design choice]: “840 Intake opening Outer end of the intake (050 FIG. 57) Wide opening that receives flow or signal; may be one large door or a fully open side fed by many straight feeder paths Opening or door”

**Other filed specs with NO_TEXT_FOUND (30):** PPA-1 (64/204,907), PPA-2 (64/204,951), PPA-3 (64/204,976), PPA-4 (64/204,991), PPA-5 (64/205,008), PPA-6 (64/205,021), PPA-FS-A (64/205,038), PPA-FS-D (64/205,065), PPA-FS-E (64/205,075), PPA-FS-F (64/205,084), PPA-14 (64/205,094), PPA-15 (64/205,101), PPA-16 (64/205,358), PPA-17 (64/206,028), PPA-18 (64/206,175), PPA-19 (64/209,179), PPA-20A (64/209,196), PPA-20C (64/209,170), PPA-20D (64/209,236), PN-3 (64/209,221), PN-4 (64/209,213), PN-6 (64/209,228), PN-7 (64/209,246), PN-8A (64/209,401), PN-8BC (64/209,404), PN-8D (64/209,407), PN-8E1 (64/209,409), PN-8E2 (64/209,410), PN-9A (64/210,233), PN-9B (64/210,235).

**Search method:** Searched: the full extracted text of every page of the spec (pdftotext -raw, whitespace-normalized) for the exact words, then for the concept with the patterns listed; every hit was read. Patterns for this element: giant door, completely open side, open side, open intake, feeder, many straight roads/paths connected.

### E16 — Inner-door regulator or fuse box

FS-B claims touching this element: 25.

**The words:** — full text in section 3.

**FS-B text** (JX-PPA-FS-B, 64/205,050, local copy, sha256 `6f4b9a68588723d96e9314877fc929ea0c4221cb61a5ca9d93e8c6b5f55a3cb8`):
- p5: “[S01] Open side and regulator. The intake may be one giant door, or a completely open side, with many straight feeder roads connected and/or a feeder, together with an inner-door regulator or fuse box. The fuse box may use buttons instead of switches (FIG. 73).”
- p5: “25. The apparatus of claim 1, wherein the intake opening is a fully open side fed by a plurality of straight feeder paths, and an inner-door regulator or fuse box regulates admission.”

**Other filed specs with text on this element:**

- **PPA-FS-F · 64/205,084 · JX-PPA-FS-F** — RELATED_DIFFERENT_TEXT
  - p1 (related, different sentence): “It may also command, as combinations in this system only: a selectable-ratio shifter or throttle; a controlled shunt or bypass that is not an uncontrolled short, used to pause or regulate a flow and not to boost useful output above a source; a regulator that throttles, pauses, or regulates flow;”
  - p3 (related, different sentence): “20. The controller of claim 3, further configured to command at least one of a selectable-ratio shifter or throttle, a controlled shunt or bypass that is not an uncontrolled short, and a regulator that throttles, pauses, or regulates flow, without claiming a boost of useful output above a source and without claiming a public regulator standing alone.”
- **PPA-16 · 64/205,358 · JX-PPA-016** — RELATED_DIFFERENT_TEXT
  - p14 (related, different sentence): “The control layer may (FIG. 25): regulate what enters through the energy door (300); keep carriers densely packed with just enough space, and keep them steady (302);”
- **PPA-17 · 64/206,028 · JX-PPA-017** — RELATED_DIFFERENT_TEXT
  - p22 (related, different sentence): “Pocket boosts and regulators along the path shape the release, and short-lived boosts that fade on their own extend a release briefly.”
- **PPA-20B · 64/209,206 · JX-PPA-020B** — TEXT_ON_TOPIC
  - p4 (names the same parts/steps) [page carries the label optional design choice]: “844 Inner door At the throat Admits the flow to takeoff 846; delivery through the door is not assumed complete; shared with wheel 860 Door or gate; may carry a regulator or a button fuse box, and a converter or meter”

**Other filed specs with NO_TEXT_FOUND (29):** PPA-1 (64/204,907), PPA-2 (64/204,951), PPA-3 (64/204,976), PPA-4 (64/204,991), PPA-5 (64/205,008), PPA-6 (64/205,021), PPA-FS-A (64/205,038), PPA-FS-C (64/205,061), PPA-FS-D (64/205,065), PPA-FS-E (64/205,075), PPA-FS-G (64/205,090), PPA-14 (64/205,094), PPA-15 (64/205,101), PPA-18 (64/206,175), PPA-19 (64/209,179), PPA-20A (64/209,196), PPA-20C (64/209,170), PPA-20D (64/209,236), PN-3 (64/209,221), PN-4 (64/209,213), PN-6 (64/209,228), PN-7 (64/209,246), PN-8A (64/209,401), PN-8BC (64/209,404), PN-8D (64/209,407), PN-8E1 (64/209,409), PN-8E2 (64/209,410), PN-9A (64/210,233), PN-9B (64/210,235).

**Search method:** Searched: the full extracted text of every page of the spec (pdftotext -raw, whitespace-normalized) for the exact words, then for the concept with the patterns listed; every hit was read. Patterns for this element: regulator, fuse box, fuse, breaker box, inner-door regulator, admission regulator.

### E17 — Fuse box with buttons not switches (push-button)

FS-B claims touching this element: 26.

**The words:** — full text in section 3.

**FS-B text** (JX-PPA-FS-B, 64/205,050, local copy, sha256 `6f4b9a68588723d96e9314877fc929ea0c4221cb61a5ca9d93e8c6b5f55a3cb8`):
- p5: “The fuse box may use buttons instead of switches (FIG. 73).”
- p5: “26. The apparatus of claim 25, wherein the fuse box uses push buttons rather than switches.”

**Other filed specs with text on this element:**

- **PPA-20B · 64/209,206 · JX-PPA-020B** — TEXT_ON_TOPIC
  - p4 (names the same parts/steps) [page carries the label optional design choice]: “844 Inner door At the throat Admits the flow to takeoff 846; delivery through the door is not assumed complete; shared with wheel 860 Door or gate; may carry a regulator or a button fuse box, and a converter or meter”
- **PN-8E1 · 64/209,409 · JX-PPA-034** — TEXT_ON_TOPIC
  - p10 (names the same parts/steps): “The words: ”

Note: PN-8E1 p10 quotes words; it does not describe a push-button fuse box at an inner door.

**Other filed specs with NO_TEXT_FOUND (31):** PPA-1 (64/204,907), PPA-2 (64/204,951), PPA-3 (64/204,976), PPA-4 (64/204,991), PPA-5 (64/205,008), PPA-6 (64/205,021), PPA-FS-A (64/205,038), PPA-FS-C (64/205,061), PPA-FS-D (64/205,065), PPA-FS-E (64/205,075), PPA-FS-F (64/205,084), PPA-FS-G (64/205,090), PPA-14 (64/205,094), PPA-15 (64/205,101), PPA-16 (64/205,358), PPA-17 (64/206,028), PPA-18 (64/206,175), PPA-19 (64/209,179), PPA-20A (64/209,196), PPA-20C (64/209,170), PPA-20D (64/209,236), PN-3 (64/209,221), PN-4 (64/209,213), PN-6 (64/209,228), PN-7 (64/209,246), PN-8A (64/209,401), PN-8BC (64/209,404), PN-8D (64/209,407), PN-8E2 (64/209,410), PN-9A (64/210,233), PN-9B (64/210,235).

**Search method:** Searched: the full extracted text of every page of the spec (pdftotext -raw, whitespace-normalized) for the exact words, then for the concept with the patterns listed; every hit was read. Patterns for this element: push button(s), push-button, buttons not switches, fuse box with buttons.

### E18 — Converter or meter at the inner door, on the paths, or wherever it helps

FS-B claims touching this element: 27.

**The words:** — full text in section 3.

**FS-B text** (JX-PPA-FS-B, 64/205,050, local copy, sha256 `6f4b9a68588723d96e9314877fc929ea0c4221cb61a5ca9d93e8c6b5f55a3cb8`):
- p5: “[S02] Measuring and sorting at the door. A converter or a meter may be placed at the inner door, on the paths, or wherever it helps. Shaped entry spots may admit only a designated type (bit, wave, and so on), filtering the flow, and the parts that did not enter may be converted into the right form.”
- p5: “27. The apparatus of claim 1, further comprising a converter or a meter at the inner door.”

**Other filed specs with text on this element:**

- **PPA-FS-A · 64/205,038 · JX-PPA-FS-A** — RELATED_DIFFERENT_TEXT
  - p5 (related, different sentence): “Generic components named below (for example hoses, ramps, prisms, lenses, diodes, switches, coatings, meters, connectors, wireless links) are known standing alone;”
- **PPA-FS-C · 64/205,061 · JX-PPA-FS-C** — RELATED_DIFFERENT_TEXT
  - p5 (related, different sentence): “Generic components named below (for example hoses, ramps, prisms, lenses, diodes, switches, coatings, meters, connectors, wireless links) are known standing alone;”
- **PPA-FS-D · 64/205,065 · JX-PPA-FS-D** — RELATED_DIFFERENT_TEXT
  - p4 (related, different sentence): “Generic components named below (for example hoses, ramps, prisms, lenses, diodes, switches, coatings, meters, connectors, wireless links) are known standing alone;”
- **PPA-FS-E · 64/205,075 · JX-PPA-FS-E** — RELATED_DIFFERENT_TEXT
  - p5 (related, different sentence): “Generic components named below (for example hoses, ramps, prisms, lenses, diodes, switches, coatings, meters, connectors, wireless links) are known standing alone;”
- **PPA-FS-F · 64/205,084 · JX-PPA-FS-F** — RELATED_DIFFERENT_TEXT
  - p5 (related, different sentence): “Generic components named below (for example hoses, ramps, prisms, lenses, diodes, switches, coatings, meters, connectors, wireless links) are known standing alone;”
  - p5 (related, different sentence): “[S02] Serializer and converter control. A serializer or deserializer may combine the control layer, for precision at that end, with a stage that orders and reorders, like a slot machine, a vending machine, or a register. The control layer may also be applied to converter digital codes, resolution, effective number of bits, and jitter.”
- **PPA-FS-G · 64/205,090 · JX-PPA-FS-G** — RELATED_DIFFERENT_TEXT
  - p6 (related, different sentence): “Generic components named below (for example hoses, ramps, prisms, lenses, diodes, switches, coatings, meters, connectors, wireless links) are known standing alone;”
- **PPA-17 · 64/206,028 · JX-PPA-017** — RELATED_DIFFERENT_TEXT
  - p17 (related, different sentence): “A splitting converter 370 (FIG. 21) placed right before a heat- or rate-limited gate 372 breaks bits or energy into smaller pieces. This lowers the heat or energy per piece so that more pieces funnel through the gate. A reinstater 374 after the gate puts the pieces back to normal.”
- **PPA-20B · 64/209,206 · JX-PPA-020B** — TEXT_ON_TOPIC
  - p4 (names the same parts/steps) [page carries the label optional design choice]: “844 Inner door At the throat Admits the flow to takeoff 846; delivery through the door is not assumed complete; shared with wheel 860 Door or gate; may carry a regulator or a button fuse box, and a converter or meter”
  - p4 (names the same parts/steps) [page carries the label optional design choice]: “add the optional ratio mechanism, pin or granular array, levitation support, hub and meter.”
- **PN-8D · 64/209,407 · JX-PPA-033** — RELATED_DIFFERENT_TEXT
  - p17 (related, different sentence): “The words: "."”

Note: The FS-A, C, D, E, F, G quotes are the supplement preamble that lists meters among generic components; they do not describe a meter at an inner door.

**Other filed specs with NO_TEXT_FOUND (24):** PPA-1 (64/204,907), PPA-2 (64/204,951), PPA-3 (64/204,976), PPA-4 (64/204,991), PPA-5 (64/205,008), PPA-6 (64/205,021), PPA-14 (64/205,094), PPA-15 (64/205,101), PPA-16 (64/205,358), PPA-18 (64/206,175), PPA-19 (64/209,179), PPA-20A (64/209,196), PPA-20C (64/209,170), PPA-20D (64/209,236), PN-3 (64/209,221), PN-4 (64/209,213), PN-6 (64/209,228), PN-7 (64/209,246), PN-8A (64/209,401), PN-8BC (64/209,404), PN-8E1 (64/209,409), PN-8E2 (64/209,410), PN-9A (64/210,233), PN-9B (64/210,235).

**Search method:** Searched: the full extracted text of every page of the spec (pdftotext -raw, whitespace-normalized) for the exact words, then for the concept with the patterns listed; every hit was read. Patterns for this element: converter, meter, metering, measuring at the door/paths, "wherever it helps".

### E19 — Shaped entry spots admitting only a designated type; portion not admitted is converted

FS-B claims touching this element: 28.

**The words:** — full text in section 3.

**FS-B text** (JX-PPA-FS-B, 64/205,050, local copy, sha256 `6f4b9a68588723d96e9314877fc929ea0c4221cb61a5ca9d93e8c6b5f55a3cb8`):
- p5: “Shaped entry spots may admit only a designated type (bit, wave, and so on), filtering the flow, and the parts that did not enter may be converted into the right form.”
- p6: “28. The apparatus of claim 1, further comprising shaped entry spots at the throat each admitting only a designated signal type, wherein a portion not admitted is converted.”

**Other filed specs with text on this element:**

- **PPA-15 · 64/205,101 · JX-PPA-015** — RELATED_DIFFERENT_TEXT
  - p5 (related, different sentence): “FIG. 5 — One-way black-hole entry-only gates that admit only bad-marked items and pull them into the endless core / void, from wherever and whenever the bad appears.”
- **PPA-20B · 64/209,206 · JX-PPA-020B** — TEXT_ON_TOPIC
  - p4 (names the same parts/steps) [page carries the label optional design choice]: “and shaped entry spots at door 844 that admit only a designated type.”

Note: PPA-15 sentence concerns security gates that admit only bad-marked items (software containment).

**Other filed specs with NO_TEXT_FOUND (31):** PPA-1 (64/204,907), PPA-2 (64/204,951), PPA-3 (64/204,976), PPA-4 (64/204,991), PPA-5 (64/205,008), PPA-6 (64/205,021), PPA-FS-A (64/205,038), PPA-FS-C (64/205,061), PPA-FS-D (64/205,065), PPA-FS-E (64/205,075), PPA-FS-F (64/205,084), PPA-FS-G (64/205,090), PPA-14 (64/205,094), PPA-16 (64/205,358), PPA-17 (64/206,028), PPA-18 (64/206,175), PPA-19 (64/209,179), PPA-20A (64/209,196), PPA-20C (64/209,170), PPA-20D (64/209,236), PN-3 (64/209,221), PN-4 (64/209,213), PN-6 (64/209,228), PN-7 (64/209,246), PN-8A (64/209,401), PN-8BC (64/209,404), PN-8D (64/209,407), PN-8E1 (64/209,409), PN-8E2 (64/209,410), PN-9A (64/210,233), PN-9B (64/210,235).

**Search method:** Searched: the full extracted text of every page of the spec (pdftotext -raw, whitespace-normalized) for the exact words, then for the concept with the patterns listed; every hit was read. Patterns for this element: entry spot(s), designated type, admit only, bit/wave/other type filter at an entry, not admitted converted.

### E20 —: combination

FS-B claims touching this element: none (FS-B supplement preamble lists prisms and lenses as generic components; no prism converter sentence).

**The words:** — full text in section 3.

**FS-B text** (JX-PPA-FS-B, 64/205,050, local copy, sha256 `6f4b9a68588723d96e9314877fc929ea0c4221cb61a5ca9d93e8c6b5f55a3cb8`):
- p5: “Generic components named below (for example hoses, ramps, prisms, lenses, diodes, switches, coatings, meters, connectors, wireless links) are known standing alone;”

**Other filed specs with text on this element:**

- **PPA-FS-A · 64/205,038 · JX-PPA-FS-A** — TEXT_ON_TOPIC
  - p6 (names the same parts/steps): “conversion. A prism converter, an optics-and-lenses converter, or a combination, and lens-like or eyeglass-like refocusing at a converter input, are further alternatives.”
- **PPA-17 · 64/206,028 · JX-PPA-017** — TEXT_ON_TOPIC
  - p17 (names the same parts/steps): “In an optical form, a prism converter 376 takes in larger, higher-heat bits and releases them as smaller colors. A reversed prism 378 after the gate takes them back in and sends out the normal recombined beam.”
- **PPA-20C · 64/209,170 · JX-PPA-020C** — TEXT_ON_TOPIC
  - p35 (names the same parts/steps): “In an optical form, a prism converter 376 takes in larger, higher-heat bits and releases them as smaller colors.”
- **PN-8A · 64/209,401 · JX-PPA-030** — RELATED_DIFFERENT_TEXT
  - p28 (related, different sentence): “Solar cells in night-vision goggles, cams, or systems, with a prism or reverse-prism converter to recreate daylight vision [#334] The words: ". 2026, after) 🤔 👍" (Nov 27, Solar cells in night-vision goggles, cams, or systems, with a prism or reverse-prism converter to recreate daylight vision.”

Note: PN-8A quote is a prism converter used with solar cells in night-vision goggles.

**Other filed specs with NO_TEXT_FOUND (29):** PPA-1 (64/204,907), PPA-2 (64/204,951), PPA-3 (64/204,976), PPA-4 (64/204,991), PPA-5 (64/205,008), PPA-6 (64/205,021), PPA-FS-C (64/205,061), PPA-FS-D (64/205,065), PPA-FS-E (64/205,075), PPA-FS-F (64/205,084), PPA-FS-G (64/205,090), PPA-14 (64/205,094), PPA-15 (64/205,101), PPA-16 (64/205,358), PPA-18 (64/206,175), PPA-19 (64/209,179), PPA-20A (64/209,196), PPA-20B (64/209,206), PPA-20D (64/209,236), PN-3 (64/209,221), PN-4 (64/209,213), PN-6 (64/209,228), PN-7 (64/209,246), PN-8BC (64/209,404), PN-8D (64/209,407), PN-8E1 (64/209,409), PN-8E2 (64/209,410), PN-9A (64/210,233), PN-9B (64/210,235).

**Search method:** Searched: the full extracted text of every page of the spec (pdftotext -raw, whitespace-normalized) for the exact words, then for the concept with the patterns listed; every hit was read. Patterns for this element: prism converter, prism, lens, lenses, optics-and-lenses converter, any combination of converters.

### E21 —: station thin pins that conduct or redirect energy to measure and send the right amounts faster

FS-B claims touching this element: none.

**The words:** — full text in section 3.

**FS-B text** (JX-PPA-FS-B, 64/205,050, local copy, sha256 `6f4b9a68588723d96e9314877fc929ea0c4221cb61a5ca9d93e8c6b5f55a3cb8`):
- No sentence in FS-B describes this element (see search words under the element; zero hits unless stated).

**Other filed specs with text on this element:**

- **PPA-FS-A · 64/205,038 · JX-PPA-FS-A** — TEXT_ON_TOPIC
  - p6 (names the same parts/steps): “Stationed thin pins of conducting or energy-redirecting material may .”
- **PN-8BC · 64/209,404 · JX-PPA-031** — RELATED_DIFFERENT_TEXT
  - p35 (related, different sentence): “."”

Note: PN-8BC quote is words about pins in certain spots with dampeners.

**Other filed specs with NO_TEXT_FOUND (31):** PPA-1 (64/204,907), PPA-2 (64/204,951), PPA-3 (64/204,976), PPA-4 (64/204,991), PPA-5 (64/205,008), PPA-6 (64/205,021), PPA-FS-C (64/205,061), PPA-FS-D (64/205,065), PPA-FS-E (64/205,075), PPA-FS-F (64/205,084), PPA-FS-G (64/205,090), PPA-14 (64/205,094), PPA-15 (64/205,101), PPA-16 (64/205,358), PPA-17 (64/206,028), PPA-18 (64/206,175), PPA-19 (64/209,179), PPA-20A (64/209,196), PPA-20B (64/209,206), PPA-20C (64/209,170), PPA-20D (64/209,236), PN-3 (64/209,221), PN-4 (64/209,213), PN-6 (64/209,228), PN-7 (64/209,246), PN-8A (64/209,401), PN-8D (64/209,407), PN-8E1 (64/209,409), PN-8E2 (64/209,410), PN-9A (64/210,233), PN-9B (64/210,235).

**Search method:** Searched: the full extracted text of every page of the spec (pdftotext -raw, whitespace-normalized) for the exact words, then for the concept with the patterns listed; every hit was read. Patterns for this element: thin pins, pins at a station, conduct or redirect energy, measure and send right amounts.

### E22 —:; diodes in all combinations

FS-B claims touching this element: none (FS-B preamble lists diodes as generic components).

**The words:**, — full text in section 3.

**FS-B text** (JX-PPA-FS-B, 64/205,050, local copy, sha256 `6f4b9a68588723d96e9314877fc929ea0c4221cb61a5ca9d93e8c6b5f55a3cb8`):
- p5: “Generic components named below (for example hoses, ramps, prisms, lenses, diodes, switches, coatings, meters, connectors, wireless links) are known standing alone;”

**Other filed specs with text on this element:**

- **PPA-FS-A · 64/205,038 · JX-PPA-FS-A** — TEXT_ON_TOPIC
  - p6 (names the same parts/steps): “[S06] Endpoint stages. Inputs may receive bits traveling as light or waves on photodiodes, and diodes may be included in every combination. Outputs may take what arrived and re-form it to the proper outgoing energy, bits again, or ordinary energy. A simple C-shaped in/out path with no moving parts may replace mechanical elements and may be lined with diodes. Stationed thin pins of conducting or energy-redirecting material may .”
  - p7 (names the same parts/steps): “34. The computing package of claim 4, further comprising a C-shaped in/out guide having no moving parts and lined with diodes.”
- **PPA-17 · 64/206,028 · JX-PPA-017** — RELATED_DIFFERENT_TEXT
  - p10 (related, different sentence): “[0019] Detector includes photodiodes, avalanche photodiodes, phototransistors, and other lightto-electric converters.”
- **PN-8D · 64/209,407 · JX-PPA-033** — TEXT_ON_TOPIC
  - p34 (names the same parts/steps): “8.41 Inputs ; and a standing apply-all rule:  [#218] The words: "." … ”
  - p35 (names the same parts/steps): “8.43 A C-shape lined with diodes, and diode lining in other places too maybe [#225] The words: ”

Note: PPA-17 quote is a definition of detector.

**Other filed specs with NO_TEXT_FOUND (30):** PPA-1 (64/204,907), PPA-2 (64/204,951), PPA-3 (64/204,976), PPA-4 (64/204,991), PPA-5 (64/205,008), PPA-6 (64/205,021), PPA-FS-C (64/205,061), PPA-FS-D (64/205,065), PPA-FS-E (64/205,075), PPA-FS-F (64/205,084), PPA-FS-G (64/205,090), PPA-14 (64/205,094), PPA-15 (64/205,101), PPA-16 (64/205,358), PPA-18 (64/206,175), PPA-19 (64/209,179), PPA-20A (64/209,196), PPA-20B (64/209,206), PPA-20C (64/209,170), PPA-20D (64/209,236), PN-3 (64/209,221), PN-4 (64/209,213), PN-6 (64/209,228), PN-7 (64/209,246), PN-8A (64/209,401), PN-8BC (64/209,404), PN-8E1 (64/209,409), PN-8E2 (64/209,410), PN-9A (64/210,233), PN-9B (64/210,235).

**Search method:** Searched: the full extracted text of every page of the spec (pdftotext -raw, whitespace-normalized) for the exact words, then for the concept with the patterns listed; every hit was read. Patterns for this element: photodiode, photodiodes, diode, diodes in combination, bits as light or wave, C-shape lined with diodes.

### E23 —: special foam and/or gel serving the converting

FS-B claims touching this element: none.

**The words:** — full text in section 3.

**FS-B text** (JX-PPA-FS-B, 64/205,050, local copy, sha256 `6f4b9a68588723d96e9314877fc929ea0c4221cb61a5ca9d93e8c6b5f55a3cb8`):
- No sentence in FS-B describes this element (see search words under the element; zero hits unless stated).

**Other filed specs with text on this element:**

- **PPA-FS-A · 64/205,038 · JX-PPA-FS-A** — TEXT_ON_TOPIC
  - p6 (names the same parts/steps): “As further alternatives in the conversion stage: switches, including tiny wall-switch-like switches; piano-key-and-string principles for a faster, more robust analog stage; a spark-plugand-igniter principle; vehicle-mechanics principles; filaments; a special foam or gel;”
- **PPA-FS-E · 64/205,075 · JX-PPA-FS-E** — TEXT_ON_TOPIC
  - p5 (names the same parts/steps): “A special foam or gel, or a tiny additive or coating, may assist conversion.”
- **PPA-17 · 64/206,028 · JX-PPA-017** — RELATED_DIFFERENT_TEXT
  - p18 (related, different sentence): “Foams, gels, and coupling media may cushion, cool, couple, or hold lanes and parts. They do not by themselves change the form of a signal.”

Note: PPA-17 states that foams, gels and coupling media do not by themselves change the form of a signal.

**Other filed specs with NO_TEXT_FOUND (30):** PPA-1 (64/204,907), PPA-2 (64/204,951), PPA-3 (64/204,976), PPA-4 (64/204,991), PPA-5 (64/205,008), PPA-6 (64/205,021), PPA-FS-C (64/205,061), PPA-FS-D (64/205,065), PPA-FS-F (64/205,084), PPA-FS-G (64/205,090), PPA-14 (64/205,094), PPA-15 (64/205,101), PPA-16 (64/205,358), PPA-18 (64/206,175), PPA-19 (64/209,179), PPA-20A (64/209,196), PPA-20B (64/209,206), PPA-20C (64/209,170), PPA-20D (64/209,236), PN-3 (64/209,221), PN-4 (64/209,213), PN-6 (64/209,228), PN-7 (64/209,246), PN-8A (64/209,401), PN-8BC (64/209,404), PN-8D (64/209,407), PN-8E1 (64/209,409), PN-8E2 (64/209,410), PN-9A (64/210,233), PN-9B (64/210,235).

**Search method:** Searched: the full extracted text of every page of the spec (pdftotext -raw, whitespace-normalized) for the exact words, then for the concept with the patterns listed; every hit was read. Patterns for this element: foam, gel, gelled, special foam/gel for conversion.

### E24 —: analog needs to go / using less analog / improved or new analog

FS-B claims touching this element: none.

**The words:** — full text in section 3.

**FS-B text** (JX-PPA-FS-B, 64/205,050, local copy, sha256 `6f4b9a68588723d96e9314877fc929ea0c4221cb61a5ca9d93e8c6b5f55a3cb8`):
- No sentence in FS-B describes this element (see search words under the element; zero hits unless stated).

**Other filed specs with text on this element:**

- **PPA-FS-A · 64/205,038 · JX-PPA-FS-A** — TEXT_ON_TOPIC
  - p6 (names the same parts/steps): “piano-key-and-string principles for a faster, more robust analog stage;”
- **PPA-17 · 64/206,028 · JX-PPA-017** — TEXT_ON_TOPIC
  - p4 (names the same parts/steps): “reduce, rather than claim to eliminate, the analog front of a converter; use, store, or reject heat and other unused returns within the limits of energy conservation and the second law of thermodynamics.”
  - p18 (names the same parts/steps): “The analog front 396 is kept as small as possible: an electro-optic steering element, timed pulses, and detectors, with a minimal electronic stage. It is not described as eliminated.”
- **PPA-20C · 64/209,170 · JX-PPA-020C** — TEXT_ON_TOPIC
  - p35 (names the same parts/steps): “analog front 396 is kept as small as possible: an electro-optic steering element, timed pulses, and detectors, with a minimal electronic stage.”
- **PN-8D · 64/209,407 · JX-PPA-033** — TEXT_ON_TOPIC
  - p34 (names the same parts/steps): “8.42 After seeing that analog cannot simply be removed, using less analog might be possible and should make things better, so the owner needs improved analog or a new invention; the owner [#222] The words: "." … ”

**Other filed specs with NO_TEXT_FOUND (29):** PPA-1 (64/204,907), PPA-2 (64/204,951), PPA-3 (64/204,976), PPA-4 (64/204,991), PPA-5 (64/205,008), PPA-6 (64/205,021), PPA-FS-C (64/205,061), PPA-FS-D (64/205,065), PPA-FS-E (64/205,075), PPA-FS-F (64/205,084), PPA-FS-G (64/205,090), PPA-14 (64/205,094), PPA-15 (64/205,101), PPA-16 (64/205,358), PPA-18 (64/206,175), PPA-19 (64/209,179), PPA-20A (64/209,196), PPA-20B (64/209,206), PPA-20D (64/209,236), PN-3 (64/209,221), PN-4 (64/209,213), PN-6 (64/209,228), PN-7 (64/209,246), PN-8A (64/209,401), PN-8BC (64/209,404), PN-8E1 (64/209,409), PN-8E2 (64/209,410), PN-9A (64/210,233), PN-9B (64/210,235).

**Search method:** Searched: the full extracted text of every page of the spec (pdftotext -raw, whitespace-normalized) for the exact words, then for the concept with the patterns listed; every hit was read. Patterns for this element: analog (reduce/eliminate/improve/new analog), analog front, analog stage, minimal electronic stage.

### E25 —: tiny wall-type switches; filaments anywhere; analog on switches or piano keys and strings; sparkplug and igniter; vehicle mechanics

FS-B claims touching this element: none (FS-B preamble lists switches as generic components; no other  sentence).

**The words:** — full text in section 3.

**FS-B text** (JX-PPA-FS-B, 64/205,050, local copy, sha256 `6f4b9a68588723d96e9314877fc929ea0c4221cb61a5ca9d93e8c6b5f55a3cb8`):
- p5: “Generic components named below (for example hoses, ramps, prisms, lenses, diodes, switches, coatings, meters, connectors, wireless links) are known standing alone;”

**Other filed specs with text on this element:**

- **PPA-FS-A · 64/205,038 · JX-PPA-FS-A** — TEXT_ON_TOPIC
  - p6 (names the same parts/steps): “As further alternatives in the conversion stage: switches, including tiny wall-switch-like switches; piano-key-and-string principles for a faster, more robust analog stage; a spark-plugand-igniter principle; vehicle-mechanics principles; filaments;”
- **PPA-17 · 64/206,028 · JX-PPA-017** — RELATED_DIFFERENT_TEXT
  - p3 (related, different sentence): “piezoelectric and ferrocerium igniters, pyroelectric harvesters, and spark-emission spectroscopy;”
- **PN-8D · 64/209,407 · JX-PPA-033** — TEXT_ON_TOPIC
  - p36 (names the same parts/steps): “8.44 Better, faster, more robust analog built on switches, or on piano or piano keys and the strings attached, using those principles and concepts [#228] The words: ”
  - p37 (names the same parts/steps): “8.45 Vehicle mechanics, concepts, and principles applied across everything [#231] The words: ”
  - p9 (names the same parts/steps): “8.7 Ionization, electrolysis, filaments, adding to or splitting molecules related, America/Los_Angeles: filaments used anywhere, in [#32] The words: ”
- **PN-8E1 · 64/209,409 · JX-PPA-034** — TEXT_ON_TOPIC
  - p10 (names the same parts/steps): “4837 — Analog on switches / piano keys and strings (#228) [CC-PIANO; the chain version]”
  - p10 (names the same parts/steps): “4838 — Spark plug and igniter [CC-SPARK; the chain version]”

Note: PPA-17 quote lists igniters in a survey of known devices.

**Other filed specs with NO_TEXT_FOUND (29):** PPA-1 (64/204,907), PPA-2 (64/204,951), PPA-3 (64/204,976), PPA-4 (64/204,991), PPA-5 (64/205,008), PPA-6 (64/205,021), PPA-FS-C (64/205,061), PPA-FS-D (64/205,065), PPA-FS-E (64/205,075), PPA-FS-F (64/205,084), PPA-FS-G (64/205,090), PPA-14 (64/205,094), PPA-15 (64/205,101), PPA-16 (64/205,358), PPA-18 (64/206,175), PPA-19 (64/209,179), PPA-20A (64/209,196), PPA-20B (64/209,206), PPA-20C (64/209,170), PPA-20D (64/209,236), PN-3 (64/209,221), PN-4 (64/209,213), PN-6 (64/209,228), PN-7 (64/209,246), PN-8A (64/209,401), PN-8BC (64/209,404), PN-8E2 (64/209,410), PN-9A (64/210,233), PN-9B (64/210,235).

**Search method:** Searched: the full extracted text of every page of the spec (pdftotext -raw, whitespace-normalized) for the exact words, then for the concept with the patterns listed; every hit was read. Patterns for this element: wall switch, tiny switches, filament(s), piano key(s), strings, spark plug, sparkplug, igniter, vehicle mechanics.

### E26 —: "include best mats for all"

FS-B claims touching this element: none.

**The words:** — full text in section 3.

**FS-B text** (JX-PPA-FS-B, 64/205,050, local copy, sha256 `6f4b9a68588723d96e9314877fc929ea0c4221cb61a5ca9d93e8c6b5f55a3cb8`):
- No sentence in FS-B describes this element (see search words under the element; zero hits unless stated).

**Other filed specs with text on this element:**

- **PN-8D · 64/209,407 · JX-PPA-033** — TEXT_ON_TOPIC
  - p27 (names the same parts/steps): “The words: "" / ”

Note: Other specs use the word mat(s) for other things (PN-7 protective mat set in a vault; PN-8A hard outer mats; PN-8BC "better mats for the spider family" and others); none is a mat for the gear mechanism.

**Other filed specs with NO_TEXT_FOUND (32):** PPA-1 (64/204,907), PPA-2 (64/204,951), PPA-3 (64/204,976), PPA-4 (64/204,991), PPA-5 (64/205,008), PPA-6 (64/205,021), PPA-FS-A (64/205,038), PPA-FS-C (64/205,061), PPA-FS-D (64/205,065), PPA-FS-E (64/205,075), PPA-FS-F (64/205,084), PPA-FS-G (64/205,090), PPA-14 (64/205,094), PPA-15 (64/205,101), PPA-16 (64/205,358), PPA-17 (64/206,028), PPA-18 (64/206,175), PPA-19 (64/209,179), PPA-20A (64/209,196), PPA-20B (64/209,206), PPA-20C (64/209,170), PPA-20D (64/209,236), PN-3 (64/209,221), PN-4 (64/209,213), PN-6 (64/209,228), PN-7 (64/209,246), PN-8A (64/209,401), PN-8BC (64/209,404), PN-8E1 (64/209,409), PN-8E2 (64/209,410), PN-9A (64/210,233), PN-9B (64/210,235).

**Search method:** Searched: the full extracted text of every page of the spec (pdftotext -raw, whitespace-normalized) for the exact words, then for the concept with the patterns listed; every hit was read. Patterns for this element: mat, mats, "best mats", mats for all.

### E27 — Fold-in wording: further embodiments only as combinations in this system, public mechanism standing alone not the invention

FS-B claims touching this element: 24.

**The words:** — full text in section 3.

**FS-B text** (JX-PPA-FS-B, 64/205,050, local copy, sha256 `6f4b9a68588723d96e9314877fc929ea0c4221cb61a5ca9d93e8c6b5f55a3cb8`):
- p1: “Further embodiments The intake and indexing apparatus may further include, as combinations in this system only”
- p4: “24. The system of claim 16, further comprising a selectable-ratio mechanism, a reconfigurable displacement array, a magnetic or diamagnetic levitation support, or a central circulation hub, each only as a combination in this intake and indexing system and not as a public mechanism standing alone.”

**Other filed specs with text on this element:**

- **PPA-FS-C · 64/205,061 · JX-PPA-FS-C** — TEXT_ON_TOPIC
  - p1 (names the same parts/steps): “The path system may further include, as combinations in this system only, a composed capacityincrease arrangement using already-described path elements — additional path pairs, a wider or open lane, a stacked or tall lane, and branching from a trunk — without a measured path-capacity result;”
- **PPA-FS-E · 64/205,075 · JX-PPA-FS-E** — TEXT_ON_TOPIC
  - p1 (names the same parts/steps): “The function-placed package and the functional rack frame may further include, as combinations in this system only, a composed capacity-increase arrangement such as additional packing of function-specific regions or an additional power, heat, or short path in the frame, without a measured capacity result;”
- **PPA-FS-F · 64/205,084 · JX-PPA-FS-F** — TEXT_ON_TOPIC
  - p1 (names the same parts/steps): “It may also command, as combinations in this system only: a selectable-ratio shifter or throttle; a controlled shunt or bypass that is not an uncontrolled short, used to pause or regulate a flow and not to boost useful output above a source; a regulator that throttles, pauses, or regulates flow;”

**Other filed specs with NO_TEXT_FOUND (30):** PPA-1 (64/204,907), PPA-2 (64/204,951), PPA-3 (64/204,976), PPA-4 (64/204,991), PPA-5 (64/205,008), PPA-6 (64/205,021), PPA-FS-A (64/205,038), PPA-FS-D (64/205,065), PPA-FS-G (64/205,090), PPA-14 (64/205,094), PPA-15 (64/205,101), PPA-16 (64/205,358), PPA-17 (64/206,028), PPA-18 (64/206,175), PPA-19 (64/209,179), PPA-20A (64/209,196), PPA-20B (64/209,206), PPA-20C (64/209,170), PPA-20D (64/209,236), PN-3 (64/209,221), PN-4 (64/209,213), PN-6 (64/209,228), PN-7 (64/209,246), PN-8A (64/209,401), PN-8BC (64/209,404), PN-8D (64/209,407), PN-8E1 (64/209,409), PN-8E2 (64/209,410), PN-9A (64/210,233), PN-9B (64/210,235).

**Search method:** Searched: the full extracted text of every page of the spec (pdftotext -raw, whitespace-normalized) for the exact words, then for the concept with the patterns listed; every hit was read. Patterns for this element: "as combinations in this system only", "standing alone is not the invention", fold-in wording.

## 5. FS-B claims 1–28 mapped to the elements above

| claim | elements | claim text (start, FS-B local copy) |
|---|---|---|
| 1 | E01, E02, E03 | 1. (Independent — apparatus.) An intake apparatus for a computing package, comprising: an intake opening; a cone coupled to the intake opening and tapering toward a throa… |
| 2 | E01, E02, E03 | 2. (Independent — method.) A method of delivering into a computing package, the method comprising: receiving a flow at an intake opening; concentrating the flow through a… |
| 3 | E06, E07 | 3. (Independent — apparatus.) An indexing release apparatus for a computing package, comprising: an index member rotatable or indexable among a plurality of stations incl… |
| 4 | E06 | 4. (Independent — method.) A method of sequenced intake into a computing package, the method comprising: loading at a load station through an inner door; indexing an inde… |
| 5 | E03 | 5. The apparatus of claim 1, wherein the short takeoff is a solid takeoff.… |
| 6 | E02 | 6. The apparatus of claim 1, wherein the inner door includes a gate.… |
| 7 | E03 | 7. The apparatus of claim 1, in combination with the computing package, the path being a short path of the package.… |
| 8 | E07 | 8. The apparatus of claim 3, wherein the catch is a conveyor.… |
| 9 | E08 | 9. The apparatus of claim 3, wherein the index member is a wheel having pockets at the stations.… |
| 10 | E08 | 10. The apparatus of claim 3, wherein the index member is a rotating door.… |
| 11 | E06, E10 | 11. The apparatus of claim 3, further comprising the intake apparatus of claim 1, the inner door being the same inner door.… |
| 12 | E07 | 12. The method of claim 4, further comprising catching the release on a conveyor.… |
| 13 | E05 | 13. The method of claim 2, wherein delivery through the inner door is partial rather than complete.… |
| 14 | E10 | 14. The apparatus of claim 1, wherein the cone, the inner door, and the short takeoff are disposed at an intake of a tray or rack that holds the computing package.… |
| 15 | E06 | 15. The apparatus of claim 3, wherein the stations further include a catch station aligned with the catch.… |
| 16 | E10 | 16. A computing system comprising a rack, a tray in the rack, a computing package on the tray, the intake apparatus of claim 1, and the indexing release apparatus of clai… |
| 17 | E06, E10 | 17. The method of claim 4, performed at an inner door of the intake apparatus of claim 1.… |
| 18 | E08 | 18. The apparatus of claim 10, wherein the rotating door is an alternate to a pocketed wheel.… |
| 19 | E11 | 19. The apparatus of claim 3, further comprising a selectable-ratio mechanism coupled to the index member, the mechanism including a plurality of gears of different sizes… |
| 20 | E11 | 20. The method of claim 4, further comprising selecting a ratio of a selectable-ratio mechanism coupled to the index member to match a load, without claiming a measured e… |
| 21 | E12 | 21. The apparatus of claim 3, further comprising a reconfigurable displacement array of pins or a displaceable granular medium, configured to change a local arrangement, … |
| 22 | E13 | 22. The apparatus of claim 3, further comprising a magnetic or diamagnetic levitation support for the index member or the catch, configured to reduce contact loss, withou… |
| 23 | E14 | 23. The apparatus of claim 1, further comprising a central circulation hub of a selected shape, the selected shape including an octagon as an example and not as a require… |
| 24 | E11, E12, E13, E14, E27 | 24. The system of claim 16, further comprising a selectable-ratio mechanism, a reconfigurable displacement array, a magnetic or diamagnetic levitation support, or a centr… |
| 25 | E15, E16 | 25. The apparatus of claim 1, wherein the intake opening is a fully open side fed by a plurality of straight feeder paths, and an inner-door regulator or fuse box regulat… |
| 26 | E17 | 26. The apparatus of claim 25, wherein the fuse box uses push buttons rather than switches.… |
| 27 | E18 | 27. The apparatus of claim 1, further comprising a converter or a meter at the inner door.… |
| 28 | E19 | 28. The apparatus of claim 1, further comprising shaped entry spots at the throat each admitting only a designated signal type, wherein a portion not admitted is converte… |

## 6. Specs that name 64/205,050 or FS-B (title or list entry only)

These sentences name the application. They do not describe any element above; they are listed so the reader can see which texts refer to FS-B by name.

- PPA-16 · 64/205,358 · JX-PPA-016, p1: “64/205,050 Intake cone, inner door, and indexing release”
- PPA-17 · 64/206,028 · JX-PPA-017, p1: “64/205,050 Intake cone, inner door, and indexing release”
- PPA-18 · 64/206,175 · JX-PPA-018, p1: “64/205,050 Intake cone, inner door, and indexing release”
- PPA-19 · 64/209,179 · JX-PPA-019, p1: “64/205,050 Intake cone, inner door, and indexing release”
- PPA-20A · 64/209,196 · JX-PPA-020A, p1: “64/205,050 Intake cone, inner door, and indexing release”
- PPA-20B · 64/209,206 · JX-PPA-020B, p1: “64/205,050 Intake cone, inner door, and indexing release”
- PN-8A · 64/209,401 · JX-PPA-030, p1: “64/205,050 Intake cone, inner door, and indexing release (PPA-FS-B)”
- PN-8BC · 64/209,404 · JX-PPA-031, p1: “64/205,050 Intake cone, inner door, and indexing release (PPA-FS-B)”
- PN-8D · 64/209,407 · JX-PPA-033, p1: “64/205,050 Intake cone, inner door, and indexing release (PPA-FS-B)”
- PN-8E1 · 64/209,409 · JX-PPA-034, p1: “64/205,050 Intake cone, inner door, and indexing release (PPA-FS-B)”
- PN-8E2 · 64/209,410 · JX-PPA-035, p1: “64/205,050 Intake cone, inner door, and indexing release (PPA-FS-B)”
- PN-9A · 64/210,233 · JX-PPA-037, p1: “PPA-FS-B: U.S. Provisional Application No. 64/205,050”
- PN-9B · 64/210,235 · JX-PPA-038, p1: “PPA-FS-B: U.S. Provisional Application No. 64/205,050”
- PN-4 64/209,213 JX-PPA-021, p1 (table rows): “Dampers (eddy and viscoelastic hybrid): parts and arrangement; applications to PPA-1, FS-B, FS-C, FS-D, FS-E, PPA-16, PPA-17, PPA-18” and “Latch ladder for flood, seal and release gates: parts and arrangement; applications to PPA-4, FS-B, FS-D, FS-F, FS-G, PPA-15, PPA-16, PPA-17”.
- PPA-20B 64/209,206 JX-PPA-020B, p1: “In this application, a reference such as "050 FIG. 57, part 842" means part 842 shown in FIG. 57 of application 64/205,050.”
- PPA-FS-F 64/205,084 JX-PPA-FS-F, p1: “a computing package or rack of the kind described in PPA-FS-A through PPA-FS-E and PPA-FS-G.”

## 7. Labels printed in some of the quoted texts (text facts only)

- PPA-20B 64/209,206 p1 heading reads: “PPA-20B SPECIFICATION BODY — dated revision (UNFILED DRAFT)”. PPA-20A 64/209,196 p1 reads: “PPA-20A SPECIFICATION BODY — dated revision (UNFILED DRAFT)”.
- PPA-20B p3: “Labels used in this dated revision: optional design choice marks wording, a numeral, a grouping or an assembly sequence that is not the words. The owner may accept or reject each one.”
- PPA-20B p4, FS-B sub-assembly section: “Assembly order. [PROPOSED / optional design choice — assembly or grouping not stated in the filed text; accept or reject. Not rewritten as the words.] The filed specification text of this section states no assembly order. Mount cone 842 behind opening 840;”
- Pages carrying the label optional design choice or optional PROPOSAL (any spec): PPA-20A (15 hits, from p1), PPA-20B (12 hits, from p3), PPA-20C (14 hits, from p1), PN-6 (4 hits), PN-7 (3 hits). Quotes from those specs in section 4 carry a bracket flag when their page carries the label.
- PPA-20B p1 cross-reference paragraph: “The entire contents of each are incorporated herein by reference, including their drawings and the reference numerals used in those drawings:” followed by a title table that includes 64/205,050. This report draws no legal conclusion from that sentence.

## 8. Drawings: FIG. 57, FIG. 59, FIG. 73, FIG. 1–56

**FS-B drawings PDF** (JX-PPA-FS-B, 64/205,050, local copy): sha256 `a5f5f1a637aadc78001c7b0e9e8e33f28016e880ad60a1b76ceb37f41cebd9ad`, 3 pages. All 3 pages were read.

| page | sheet label | figure on the page | what is on it | how read |
|---|---|---|---|---|
| 1 | 57/70 | FIG. 57 | INTAKE box 840, CONE 842 (example), INNER DOOR 844 (hatched), TAKEOFF 846 (SHORT EXAMPLE), gate numeral 848, package 102 / 20; lines “PRIMARY / EXAMPLE”, “NOT TO SCALE” | image-only page; read from a render of the page |
| 2 | 59/70 | FIG. 59 | LOAD at inner door 844, index member 860 with pockets (LOAD 862, INDEX 864, RELEASE 866, CATCH), CONVEYOR 868, CYCLE box (LOAD, INDEX, RELEASE, CATCH), ALTERNATE rotating door 870; “PRIMARY”, “NOT TO SCALE” | image-only page; read from a render of the page |
| 3 | Suppl. 1/1 | FIG. 73 | text on the page: “straight feeder paths”, “Inner-door open regulator / side push-button fuse box”, “Converter / meter”, “bit-only wave-only other-only”, “entry spot” ×3, “Not admitted → converted” | extractable text (pdftotext) |

Fact: the 3-page FS-B drawings PDF carries FIG. 57 (page 1), FIG. 59 (page 2) and FIG. 73 (page 3). No page of it carries any of FIG. 1 through FIG. 56. The sheet labels 57/70 and 59/70 are printed on pages 1 and 2.

**Other filed drawings PDFs: figure captions found per file.** Method: pages with extractable text were read from that text (caption = the FIG. label at the end of the page text). Image-only pages (no extractable text) were read by eye from a render of the bottom strip of the page, where the bold FIG. caption is printed; pages whose embedded page image has the same sha256 as another file's page share that reading (91 distinct page images were read). Sheets with two captions side by side (PN-8D) list both.

| drawings file | pages | sha256 | captions found | 57 | 59 | 73 | FIG 1–56 captions found | unread pages |
|---|---|---|---|---|---|---|---|---|
| PPA-1 PPA-1-drawings.pdf | 6 | `f7a45ee8923c8642…` | 1-6 | no | no | no | 6 | none |
| PPA-2 PPA-2-drawings.pdf | 6 | `b69cb268e6e3476a…` | 1-6 | no | no | no | 6 | none |
| PPA-3 PPA-3-drawings.pdf | 7 | `924417d618858847…` | 1-7 | no | no | no | 7 | none |
| PPA-4 PPA-4-drawings.pdf | 5 | `8b5f6a71a877c638…` | 1-5 | no | no | no | 5 | none |
| PPA-5 PPA-5-drawings.pdf | 5 | `3192f59dd5211c4c…` | 1-5 | no | no | no | 5 | none |
| PPA-6 PPA-6-drawings.pdf | 5 | `6b827a7f7e030178…` | 1-5 | no | no | no | 5 | none |
| PPA-FS-A PPA-FS-A-drawings.pdf | 60 | `740ec1e7504c28aa…` | 1-56,58,60,71-72 | no | no | no | 56 | none |
| PPA-FS-B PPA-FS-B-drawings.pdf | 3 | `a5f5f1a637aadc78…` | 57,59,73 | yes | yes | yes | 0 | none |
| PPA-FS-C PPA-FS-C-drawings.pdf | 10 | `a1e1c618358d0b16…` | 58,60,62-63,74-75,80-83 | no | no | no | 0 | none |
| PPA-FS-D PPA-FS-D-drawings.pdf | 3 | `197c005780b090ec…` | 61,64,76 | no | no | no | 0 | none |
| PPA-FS-E PPA-FS-E-drawings.pdf | 4 | `2ca0d926432f902f…` | 65-67,77 | no | no | no | 0 | none |
| PPA-FS-F PPA-FS-F-drawings.pdf | 68 | `38f5dd741d2b53ff…` | 1-67,78 | yes | yes | no | 56 | none |
| PPA-FS-G PPA-FS-G-drawings.pdf | 6 | `1f22f08422f15a94…` | 66-70,79 | no | no | no | 0 | none |
| PPA-14 PPA-14-drawings.pdf | 13 | `33c9987a0f69f612…` | 1-13 | no | no | no | 13 | none |
| PPA-15 PPA-15-drawings.pdf | 34 | `9de0c78bd45f313f…` | 1-34 | no | no | no | 34 | none |
| PPA-16 PPA-16-drawings.pdf | 34 | `42335b01817dfb4b…` | 1-34 | no | no | no | 34 | none |
| PPA-17 PPA-17-drawings.pdf | 61 | `5e247003bfbeb159…` | 1-61 | yes | yes | no | 56 | none |
| PPA-18 PPA-18-drawings.pdf | 10 | `f95dc94b895434fe…` | 1-10 | no | no | no | 10 | none |
| PPA-20C PPA-20C-drawings-v2.pdf | 57 | `e20e7bc7acac99fc…` | 1-57 | yes | no | no | 56 | none |
| PPA-19 PPA-19-drawings.pdf | 21 | `f51baa537ede5d95…` | 1-21 | no | no | no | 21 | none |
| PPA-20A PPA-20A-drawings-v2.pdf | 53 | `358b0f57c3dd51ba…` | 1-53 | no | no | no | 53 | none |
| PPA-20B PPA-20B-drawings-v2.pdf | 35 | `b4b1ad6a105540f4…` | 1-35 | no | no | no | 35 | none |
| PN-4 PN-4-drawings.pdf | 7 | `eb0009d5f7203666…` | 1-7 | no | no | no | 7 | none |
| PN-3 PN-3-drawings.pdf | 7 | `79cb14dcfa122de0…` | 1-7 | no | no | no | 7 | none |
| PN-6 PN-6-drawings.pdf | 7 | `274dc0bd9796f824…` | 1-7 | no | no | no | 7 | none |
| PPA-20D PPA-20D-drawings.pdf | 31 | `6290a243bd95ae77…` | 1-31 | no | no | no | 31 | none |
| PN-7 PN-7-drawings.pdf | 7 | `274dc0bd9796f824…` | 1-7 | no | no | no | 7 | none |
| PN-8A PN-8A-drawings.pdf | 45 | `86da549f6b4bc074…` | 1-45 | no | no | no | 45 | none |
| PN-8BC PN-8BC-drawings.pdf | 33 | `4c63974f9ac543f5…` | 1-33 | no | no | no | 33 | none |
| PN-8D PN-8D-drawings.pdf | 29 | `d39f7e3802f9af78…` | 1-57 | yes | no | no | 56 | none |
| PN-8E1 PN-8E1-drawings.pdf | 21 | `f94f913853757be3…` | 1-21 | no | no | no | 21 | none |
| PN-8E2 PN-8E2-drawings.pdf | 13 | `78cab0f113fe69d2…` | 1-13 | no | no | no | 13 | none |
| PN-9A PN-9A-drawings.pdf | 18 | `a2da9f2f14c36144…` | 1-18 | no | no | no | 18 | none |
| PN-9B PN-9B-drawings.pdf | 8 | `e736d6a886237062…` | 1-8 | no | no | no | 8 | none |

Pages whose caption is FIG. 57, FIG. 59 or FIG. 73 in a drawings file other than FS-B's:

- PPA-FS-F drawings p57: FIG. 57, caption read from a render of the page; the embedded page image is identical to FS-B drawings p1 (see below).
- PPA-FS-F drawings p59: FIG. 59, caption read from a render of the page; the embedded page image is identical to FS-B drawings p2 (see below).
- PPA-17 drawings p57: FIG. 57 (read from text) — beginning of the page text: “57/61 PRESSURIZED CHAMBER / CAPSULE FIELD COMPRESSION STORE PULSE COMPRESSOR 830 832 POLARITY REVERSER (+ / −) LOW-LOSS PATH 836 834 energy out ≤ energy in · l”
- PPA-17 drawings p59: FIG. 59 (read from text) — beginning of the page text: “59/61 FORM TILE BODY LAMINATE / CUT FLAPS EMBED CHAMBERS · STORES · CELLS · FILL POCKETS · FOAM BREATHABLE / HYDROGEL LAYERS HAIR · CILIA · SENSOR ARRAY COILS”
- PPA-20C drawings p57: FIG. 57 (read from text) — beginning of the page text: “A-4 Proposed interconnection map — PPA-18 64/206,175 SA-1 Superlink: source, root and equal-length branches SA-2 Control layer, opt-out valves and alternate br”
- PN-8D drawings p29: FIG. 57 (read from text) — beginning of the page text: “1. choose host apparatus 2. choose C / M / P mode 3. fit primary element 4. connect control-layer link 5. run tests / models to size 6. keep every lesser mode”

**Byte-identical sheet images.** The page image embedded in FS-B drawings p1 (sha256 `86fbff40fd45ff135e394d27b09349a7640c8ad3bac44da4f64a6b0955d0c7a8`) is identical to the page image embedded in PPA-FS-F drawings p57. The page image in FS-B drawings p2 (sha256 `19077e94e6591a5da46f53ef9a08451750d139069caf7c0f5cb07ec43ada1502`) is identical to the one in PPA-FS-F drawings p59. No other drawings file holds a page image identical to either. FIG. 73 (FS-B p3) is a text page, not an image page; no other drawings file contains the words “feeder paths”, “push-button fuse box” or “entry spot”.

PPA-FS-F drawings (68 pages, 67 image pages plus the FIG. 78 text page) page-image identity with other files: p55=FS-A p55; p56=FS-A p56; p57=FS-B p1; p58=FS-A p57/FS-C p1; p59=FS-B p2; p60=FS-A p58/FS-C p2; p61=FS-D p1; p62=FS-C p3; p63=FS-C p4; p64=FS-D p2; p65=FS-E p1; p66=FS-E p2/FS-G p1; p67=FS-E p3/FS-G p2; pages 1–56 each equal the same-numbered page of PPA-FS-A drawings (56 of 56 confirmed).

PPA-20B p7 says in its own words: “The filed FS-F drawing file (64/205,084) repeats the sheets of the other FS filings: FIG. 1–56 match FS-A, and FIG. 57–67 match the corresponding FS-B to FS-G figures (compared from the  figure-numeral index; the  named-sentences note also records that 58 of 68 FS-F sheets are byte-identical to FS-A sheets)”. The image-hash result above is consistent with the first part for the FS-B sheets (FIG. 57, FIG. 59).

## 9. What could not be read or is limited

- Drawings: 169 drawing pages across all the drawings files read (including FS-B's two image pages) are image-only; 169 have a caption read from a render and 0 are unread. Only the bottom caption strip of each image-only page was read, not the whole drawing; drawing content other than the caption was not searched for the element words (except for FS-B's own three pages, which were read in full).
- FS-B drawings pages 1 and 2 have no extractable text; they were read from renders, so the figure captions and numerals for FIG. 57 and FIG. 59 above come from a render, not from PDF text.
- The PN-6 and PN-7 drawings PDFs are the same file by hash (7 sheets, captions FIG. 1–7): PN-6 drawings sha256 `274dc0bd9796f82480b78bb4617f2debc64fb0dc4647aa76460bea2bc1674ad9` equals PN-7 drawings sha256 `274dc0bd9796f82480b78bb4617f2debc64fb0dc4647aa76460bea2bc1674ad9`.
- PN-8E1 p10 raw text is interleaved (an emoji from the message sits mid-sentence); that quote was taken from the layout-mode text and keeps the emoji in its place.
- PPA-20B parts-table quotes read in the order the extraction returns the cells: Ref, Part, Where it goes, What it does, Made of.
- Each NO_TEXT_FOUND entry means no matching sentence was found in the extracted text by the search listed. Text inside image-only drawing pages was not searched for the element words; only the caption strip was read for figure numbers.
- Filed identity: see section 1. For PPA-16, PPA-18, PPA-20A/B/C the uploaded file among several on disk is not recorded.

## 10. sha256 of every PDF quoted or read

Specification PDFs:

- PPA-FS-B `6f4b9a68588723d96e9314877fc929ea0c4221cb61a5ca9d93e8c6b5f55a3cb8`
- PPA-1 `d85c05c1fb53cee919873fd7764c0ec5c981db669aecb5950dee4f6b06ffe4cf`
- PPA-2 `3873084a7cfef44a6469f6d6d81d0bbc3c5ca62964c99d14936817c5c8f7d5b3`
- PPA-3 `0761fc79b5c748148dadf0f31ac3c115516f2d276970b07a5af3e7b0c566b6c1`
- PPA-4 `85cbbbe56ee5483d6fd13858f758320fa40ee78ab9f9f1a759275d6e697aaf9c`
- PPA-5 `3e062978a225df09a53259ea45e22dc6d0714240a0c54a158b532900b1353b47`
- PPA-6 `713ce1683f5575c3c9fce9e74529074ac966224ce545fc761d386bcae7589d39`
- PPA-FS-A `953f1ee0d2bf585ffcd86260b28cbc8ac40eed7bce67f365d7ad14a7f6473040`
- PPA-FS-C `42554dee45b72b070a0b973872307ea3afb7f8b3c7602a9c77e1de7c98e08dc8`
- PPA-FS-D `42983bcf2214ce08ffe73f9cba5b767aae310bdb845116865f566379281984c1`
- PPA-FS-E `78539da057ea8e19463a14d449de18ef229025a1429f86e29fe9b562432cd911`
- PPA-FS-F `4f18aabea24ec735d20a8dc0646327c1f37650c41f5c553d3389de2c01e2c2db`
- PPA-FS-G `38b15b159b3cedbed0ca5a274eea4b626713afb8a53927bd6772c159f6131024`
- PPA-14 `274e41754d188c245461a2c4dd33c95d365c7e0fd8b2a047fe52ba9ab7b4797f`
- PPA-15 `fb9881e94015a69561b318652eb299edd08f4ff3161dcb349977db2ebcc9f062`
- PPA-16 `b77ff87f598c6f9888c1f29a7f7bb4f27ae9bad532d73520097d4bc27b434e18`
- PPA-17 `c5c28429caee972e0d03e645b9878a36e1525c909a8a622dbb9944847c5c4e69`
- PPA-18 `0f4a432de14e2505b491de36b25f8af63be34e29c4588b42b949397e97ed49fe`
- PPA-19 `4df3ec53d8e323cad87b4d594cc6e3da3c73c80e6e12afbbf3b100265e4d7604`
- PPA-20A `63fe0d082e67a9052066880c438d09853c3defbe405c020ee76a8f2635a25f0d`
- PPA-20B `e3a9818ccc915a91ee4d65a7a43a71164bbfe779f337883abbc762c1f433eb83`
- PPA-20C `af8255e6cdd5bc41fa001a047bbabbe76aaa066d71145e42e7491aa644007eb6`
- PPA-20D `fae6aa81aa84612ab12df2a1832461574bce897aefd29d1a2b659ba0109dcf63`
- PN-3 `30943233369b7dabe1feb4fd34d1176c3d1b2521d9e911fc1038a33f4bb710b9`
- PN-4 `4aff7e03ea538e1e29ce1bf56a3ad591178de1236543c3b88b48d896bd8eb9e1`
- PN-6 `002dfd4713df89952194b106ba4eb5390378f422731a441d0f3e5aedb1400064`
- PN-7 `c6b4aeac59b8f77c626d20955dfb0d16b440e99a317d6f8a0cb67520571f2fd1`
- PN-8A `39968739701e589913e8351f27042d635516ee77b82739a46e6d95986cf878c4`
- PN-8BC `1e7deadebaadd3f303f680c11701dd6d07922695a06da176e8d64a5cd6e5a1bb`
- PN-8D `34f58d18a2d4d75964be2172bad84f03bdd0b4f5821b8c55d60fbfb572c3701d`
- PN-8E1 `2ad404937a9e49fbcd795b1eb829004cc105501449578f350ad7fa0e83e9ea1c`
- PN-8E2 `dfda4d4b224257c222287f8a2e128cb3f793ac20a08af87e201aea8a6995050b`
- PN-9A `6124b9a2312e3a767e5244cc261b4a1d8113f8a28565ac7a8a7999262adc1cae`
- PN-9B `146f8214d445fe14519f6e9b070ee594836a4ad1a0c57cb92267ebab1910f1f8`

Alternate spec files tested (quotes only checked for presence):

- PPA-16 PPA-16-specification.pdf (21p): extracted text in 09-tests-and-sims/09-new-ideas/fsb-compare/alt/PPA-16-spec.txt
- PPA-16 PPA-16-COMBINED-upload-set.pdf (62p): extracted text in 09-tests-and-sims/09-new-ideas/fsb-compare/alt/PPA-16-combined.txt
- PPA-18 PPA-18-specification.pdf (11p): extracted text in 09-tests-and-sims/09-new-ideas/fsb-compare/alt/PPA-18-spec.txt
- PPA-18 PPA-18-COMBINED-upload-set.pdf (26p): extracted text in 09-tests-and-sims/09-new-ideas/fsb-compare/alt/PPA-18-combined.txt
- PPA-20C PPA-20C-specification.pdf v1 (47p): extracted text in 09-tests-and-sims/09-new-ideas/fsb-compare/alt/PPA-20C-v1.txt
- PPA-20A PPA-20A-specification.pdf v1 (26p): extracted text in 09-tests-and-sims/09-new-ideas/fsb-compare/alt/PPA-20A-v1.txt
- PPA-20B PPA-20B-specification.pdf v1 (24p): extracted text in 09-tests-and-sims/09-new-ideas/fsb-compare/alt/PPA-20B-v1.txt

Drawings PDFs read:

- PPA-1 `f7a45ee8923c86426a88d2879cab51abdd94f687ee5065bd672544be3bf96601`
- PPA-2 `b69cb268e6e3476a348782bffc8a5e1719837176ab65e1c3e96b8df21f42bfbf`
- PPA-3 `924417d618858847a583805596a483628bfda79de51663eb7b4dd812cbf0a8f9`
- PPA-4 `8b5f6a71a877c6382662a77cd241292e37f4758a30f73778a7df8149e072353d`
- PPA-5 `3192f59dd5211c4caf183d8c4f12a48ca7ff64d0b7d1728869097e5812dee828`
- PPA-6 `6b827a7f7e030178e4c067187925723f62acc7ca284f51d99abef300d0929ba0`
- PPA-FS-A `740ec1e7504c28aa8ea348230a08ad191c5b33ac974049039165bd988d546c44`
- PPA-FS-B `a5f5f1a637aadc78001c7b0e9e8e33f28016e880ad60a1b76ceb37f41cebd9ad`
- PPA-FS-C `a1e1c618358d0b169a69f30fd0a8af0e6854ec4a17146b84484f980994e4d7b9`
- PPA-FS-D `197c005780b090ec7d5e00ffd5270bd5218f3023b9cd9ecfffb9db714ad24caa`
- PPA-FS-E `2ca0d926432f902f7b943129f06d599668e55f032a3217e53ff51a71e2ca7b5e`
- PPA-FS-F `38f5dd741d2b53ffa823f2740059fdea5f7d52fca1f2757e65a974d23343a896`
- PPA-FS-G `1f22f08422f15a94d14472e2e106db0d8eb4873517c055bc5a2a8be56914edbe`
- PPA-14 `33c9987a0f69f61208146ab6e6e7c353dd4f86c085ad6da5e861b7cd1c6c1278`
- PPA-15 `9de0c78bd45f313f2108ae158d1e2e70660e8e9849d66e7124143725312dfa4d`
- PPA-16 `42335b01817dfb4b6695b27ad712fc3d4330bd8f440e7c41c367e8d2b448892b`
- PPA-17 `5e247003bfbeb159db7adf329785c465bf491aff71fe33620b57072062995b6b`
- PPA-18 `f95dc94b895434fe4340b6b48acd7f190e096596bc870d77a8e67a274e6e9497`
- PPA-20C `e20e7bc7acac99fc19c4eaaa82f58a0fd768212ed328eab459d2b172608a272a`
- PPA-19 `f51baa537ede5d952e3711894dd4ee06ce90e0f17f3194bc7532516e15627cbc`
- PPA-20A `358b0f57c3dd51ba60fd9ea14228d84bd54cdb216c4e1c612ec42976ba2d92c9`
- PPA-20B `b4b1ad6a105540f4db38ee008c8b856c15921b30d1127f359ce100a5b1ad7a6e`
- PN-4 `eb0009d5f7203666f72bed5b1dfa0b071786a9283f1d13f3789ca23ba8d28914`
- PN-3 `79cb14dcfa122de050ba6b53f6e7176fe8602ceb27cbac3090f3861391e41db5`
- PN-6 `274dc0bd9796f82480b78bb4617f2debc64fb0dc4647aa76460bea2bc1674ad9`
- PPA-20D `6290a243bd95ae77b23aa859e11596040c4b628d4edbc85aa3d8262e961ffefc`
- PN-7 `274dc0bd9796f82480b78bb4617f2debc64fb0dc4647aa76460bea2bc1674ad9`
- PN-8A `86da549f6b4bc074a0fa319c67c8356ba0a0c4a6dc65532028abefcec7319643`
- PN-8BC `4c63974f9ac543f57f84670d19439cda098af653510e0b2d752e5969144bbb51`
- PN-8D `d39f7e3802f9af7844becc1ece20a6620cd674e352d855d4007c0fcdc6fd1d4d`
- PN-8E1 `f94f913853757be38b82025c8f1d273da566cd294f38764e6b29c5fb918b50b1`
- PN-8E2 `78cab0f113fe69d2688b41b843cecbcbf4ca4f4af3a0c324174caa938d093a84`
- PN-9A `a2da9f2f14c36144078c477a38a9230f6c3f96d1bd0d9889842c3ff0ead54219`
- PN-9B `e736d6a886237062c9af8717510fb6ebb7da28ff5ad442170e4f6514007df3d6`
