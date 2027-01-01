# Filings vs. the words — read of every filed spec and the upcoming packets

Written (America/Los_Angeles). Read-only on every filed packet, held packet and words file. Nothing was filed, edited, unheld or sent. This file states what each spec says, what project said it was meant to carry, and the general USPTO rules. It does not grade any filing.

Working copies (text pulled from the PDFs for this read): `work/txt/*.txt`, `work/PN-8H.txt`, `work/PN-9C.txt`, `work/040.txt`, map of app no. → PDF in `work/map.tsv`.

---

## 1. PPA-5 (64/205,008, filed Nov 23, 2026) vs. HelioMesh / Sunreach / Texas hub / power to Earth

**PDF read:** (7 pages, SHA-256 3e062978…1b47). The packet index names this folder as the upload set, and the SHA matches `10-filing-packet/SHA256SUMS.txt`. The pulled text matches the filed-text extract (`chain-coverage-/work/filed-text/PPA-5.txt`) word for word. The older copy at `patents-only/pdf/PPA-5-specification.pdf` (SHA 87b92e2d…) has a different layout, but its beaming sentences are the same.

**Title as filed:** "ORBITAL SOLAR COMPUTE BLOCKS IN A DAWN-DUSK ORBIT THAT OFFLOAD GROUND COMPUTING LOAD, AND RECHARGEABLE ENERGY RETURN PACKS"

**What the filed text says about power to the ground (exact):**
- p.1 [0004]: "Space-based solar power that beams energy to the ground has also been proposed, but beaming power through the atmosphere raises efficiency, safety and regulatory problems." (background, describing what others proposed)
- p.2 [0005]: "There is a need for orbital compute … that sends only data through the atmosphere, and for alternative ways to deliver energy charged in space to where it is needed."
- p.2 [0006]: "… wherein no electric power is transmitted from the spacecraft to the ground."
- p.4 [0018]: "Only data crosses the atmosphere; no electric power is beamed from the compute block 100 to the ground."
- p.5 claim 1 ends: "wherein no electric power is transmitted from the spacecraft to the ground."
- p.6 Abstract: "Only data crosses the atmosphere, over optical links with satellite-internet backup; no electric power is beamed to the ground. In an alternative, rechargeable battery packs are launched, charged from sunlight in orbit, returned behind a heat shield with a guided landing system and discharged into a grid connection …"
- Energy reaches the ground in PPA-5 only through the return packs: [0007], [0019] (launch, charge, re-enter behind heat shield 210, land, discharge into grid connection 230), claims 7–16.
- The words HelioMesh, Sunreach, Texas, hub, relay chain, rectenna and receiver do not appear anywhere in the filed PPA-5 text. There is no ground station that receives power. Ground station 160 receives data only.

**The words on what it was meant to be:**
-: 
-: 
-: "… ?"
- #0060 : "."
- #0080 : "… ."
- #0085 : "."
- (Nov 26): "… "
- (Nov 29): "… "
- (Dec 2): "I loved my HelioMesh name … "
- – (Dec 2): " … "
- Aug 18, 2026 project-tooling share (logged at , msg 13): "Combine with satellites to make work for optimal non stop sunlight to power the satellites and Texas hub to market energy."

**Facts on how the item was recorded on disk (not the words):**
- Chain ledger row 4 reads "Orbital solar compute blocks and rechargeable energy-return packs (working name: Sunreach)". It cites the #0080 pack words and maps the row to PPA-5.
- The Nov 12 Wellspring page is optional-written page text, not the words. It lists "Idea 1 … small rechargeable packs" and "Idea 2: W8 Sunreach, orbital compute relief (not a world power source)". It describes Sunreach as: "send only data down by laser link and Starlink. No energy crosses the atmosphere." The PPA-5 text follows that write-up.
- The HelioMesh rows (#322, #323, #365, #369, #375) are logged from Nov 26 onward (and after). That is after the Nov 23 PPA-5 filing date.

**Does any OTHER filed spec carry the beam-to-Earth / Texas hub / HelioMesh chain?** All 34 filed texts were searched for: HelioMesh, Sunreach, Texas, hub, rectenna, beam/beaming/beamed power, wireless/microwave power, space solar, to the ground/Earth, relay, orbit, 1550 nm, InGaAs and hm2_.
- "HelioMesh": 0 hits in any filed spec. "Texas": 0 hits. "Sunreach": 1 hit, in PN-8E1 part 5957 (a sea-life guard pick). It reads "Fits into: item #4 (Sunreach orbital compute and return packs (PPA-5))", which is a host label only.
- PPA-20A (64/209,196, Nov 30), PDF p.12, repeats PPA-5's line: "Only data crosses the atmosphere from block 100; no electric power is beamed to the ground."
- **PN-8E1 (64/209,409, filed Dec 1 ET), PDF p.39, part 5923:** "1550 nm InGaAs receiver strips co-located at existing solar farms (shared land, grid tie, inverters; ~2.8 km2/GW), since silicon barely absorbs 1550 nm and ~1 u [PICK152; adopted pick] … Fits into: any host apparatus of the incorporated applications … The words: "That gave me an idea." (…) Chosen by: sims: LIB-hm2_receivers_308". The printed entry is cut off mid-line. It does not say space, HelioMesh or Texas. Its source sim is the HelioMesh Prime v2 run (`heliomesh-prime-v2-`, ground receiver row #152).
- **PN-8E2 (64/209,410, filed Dec 1 ET), PDF p.25, part 6143:** "Beacon-locked beams: the beam forms only on a valid receiver beacon (retro-directive), tracked by the eye-like sensing (#285), auto-off on loss; hops never long [PICK151; adopted pick] … Chosen by: sims: LIB-hm2_pointing_308". Also cut off. It does not name space-to-Earth, HelioMesh or Texas. Its source is the HelioMesh v2 pointing row #151.
- PN-8E1 part 6008 (hm2_rescue_308) and PN-8E2 part 6131 (hm2_water_308) also cite HelioMesh v2 sims. They are about water tanks and turbines, not beaming.
- PPA-17 has laser power over the chambered cable and short-range wireless power links inside buildings (section 10.4; claim 149 caps transmitted power). PPA-18 has deep-space relay nodes for "sensing and relay only" (claim 31). PN-4 claims 52/62 cover an apparatus "installed in an orbital solar compute block". None of these describe power sent from space to Earth.
- **Result:** no filed spec describes satellites beaming solar power down to Earth, a relay chain to an Earth collector, or a ground or Texas hub catching it. Two filed parts (PN-8E1 5923 receiver strips, PN-8E2 6143 beacon-locked beams) came from the HelioMesh v2 run. Their filed wording is generic and dated Dec 1, 2026.

**Held PN-8H (JX-PPA-036), not filed:** `chain-coverage-/packets/JX-PPA-036-PN-8H/` (spec 39 pp, SHA 86c00424…0552, 20 drawing sheets). Its folder has `HELD-DO-NOT-FILE.txt`: "Do not file, upload or send. Counsel export / secrecy-order review first (project)."
- Title (p.1): "PN-8H — Held for counsel review: space solar power relay chain and ground hub, space platforms and launch/return, trapped-ion and qubit versions …"
- Field: "space solar power relay chains and ground receiving hubs …"
- 8.3 HELIOMESH + HELIOMESH PRIME [#322] (p.5) quotes "beam power down … to power things like cities".
- 8.6 (p.7) "Main or extra ground hub on Earth that catches power beamed from HelioMesh; can be wherever (Texas was only because Elon's facilities are there) [#369]" quotes.
- 8.4 Sun ring [#323]; 8.5 space spider units with HelioMesh [#365]; 8.7 HelioMesh on-board communications [#375]. Chain parts 8859 (p.26) "sats relay power hop by hop back to father hubs, beam down to cities" and 8868 (p.28) "relay to a large Earth-orbit collector to beam power down to cities". Also 8844 "v2 receivers".
- Optional claim 1 (p.39): "A space power relay system comprising: deployable satellites that go to locations near the sun, store solar  in a chain; a larger satellite orbiting the Earth that receives the chained energy; and a ground hub on Earth that catches the power beamed from the chain."
- The word "Sunreach" does not appear in PN-8H.
- The 8H README records that the HelioMesh items were moved out of PN-8BC and PN-8E1 into 8H on, before the PN-8 filings, for the export / secrecy review. It also flags "water-plan v1 versions (same Sep 29, 2027 US bar date)".
- Status: held, not filed. This read did not unhold it or change it.

---

## 2. Every filed provisional (34), from the logs, with the PDF read

Sources:
- PPA-1–18 dates and app numbers: `standing/STANDING-2026-11-26.md` and `run-pick5-/filed18/FILED-18-RECHECK-.csv`.
- Nov 30 filings: `run-file-packets-/FILED-LOG.md`.
- PN-8 series: `chain-coverage-/FILED-LOG-.md`.
- PN-9A/9B: packet README FILED sections plus `receipts/USPTO-receipt-record-PN-9*.pdf`.

The filing date is the USPTO (Eastern) receipt date. For the 27 filings with a filed-text extract, the PDF text matched the extract exactly (normalized). PN-8A–8E2 and PN-9A/9B have no separate extract; their packet PDFs were read directly. Every PN-8 spec PDF was last modified at 8:18– Nov 30, which is before the 9:06– filings.

"Checked" below means: title, abstract, first independent claim, and a full-text search for the terms named. Line-by-line comparison against the words was done only for PPA-5, the PN-8BC #366 carrier, and PPA-1's split body.

| # | Item | App no. | Filed (ET date) | Title / what claim 1 + abstract cover | The stated intent vs. text (fact) |
|---|---|---|---|---|---|
| 1 | PPA-1 | 64/204,907 | Nov 23 2026 | Self-propelled long-body service and care vehicle with interlocked deployable work bay; claim 1 = vehicle with lift interlocks | Split-down-the-middle body: 0 hits in PPA-1. It is in PPA-20A (p. text "The body splits in two down the middle"), filed Nov 30. |
| 2 | PPA-2 | 64/204,951 | Nov 23 | Floating fibre-reinforced ice module, buoyancy cells, thermosyphons; foam-cored pontoon | Matches the #0082 pykrete ask in subject. Not compared line by line. |
| 3 | PPA-3 | 64/204,976 | Nov 23 | Lightweight hull: laser-welded sandwich panels, HSLA plating, composite superstructure, foam-glass voids | Not compared line by line. |
| 4 | PPA-4 | 64/204,991 | Nov 23 | Co-located power island and modular compute campus with curtailable export tie | Subject matches the #0060 power-for-data-centers ask. The packet index says nuclear/SMR wording was left out of the filed copy only; 0 nuclear hits in the filed text. |
| 5 | PPA-5 | 64/205,008 | Nov 23 | Orbital compute blocks; no power to ground; return packs | See section 1. Power-to-Earth / HelioMesh / Texas hub are not in the text; the text states the opposite for its own system. |
| 6 | PPA-6 | 64/205,021 | Nov 23 | Multi-fab industrial park, modular fab-shell kit, shared gas island | Subject matches the #0062 fast-factories ask. Not compared line by line. |
| 7 | PPA-FS-A | 64/205,038 | Nov 23 | Optical memory hold-until-change and value-dependent path | Checked (terms). The hold list notes a docket typo "JK-" vs "JX-PPA-FS-A" at filing; the spec text has no "JK-PPA". |
| 8 | PPA-FS-B | 64/205,050 | Nov 23 | Intake cone, inner door, indexing release | Checked (terms). |
| 9 | PPA-FS-C | 64/205,061 | Nov 23 | Multi-lane path family, loss-map placement, branching (59 claims) | Checked (terms). |
| 10 | PPA-FS-D | 64/205,065 | Nov 23 | Edge-length store, front buffer, local recycle | Checked (terms). |
| 11 | PPA-FS-E | 64/205,075 | Nov 23 | Function-placed material regions, sectioned unit, rack frame | Checked (terms). |
| 12 | PPA-FS-F | 64/205,084 | Nov 23 | Control layer coordinating the foregoing apparatus | Checked (terms). |
| 13 | PPA-FS-G | 64/205,090 | Nov 23 | Container and rack enclosures, flood / empty / seal | Checked (terms). |
| 14 | PPA-14 | 64/205,094 | Nov 23 | Compatibility-bridging GPU software platform (sealed-zone translator) | Checked (terms). |
| 15 | PPA-15 | 64/205,101 | Nov 23 | Marking, one-way containment, owner-controlled stopping of malicious agents | Checked (terms). |
| 16 | PPA-16 | 64/205,358 | Nov 24 | Chambered energy and signal cable paths, full-volume carrier packing | Checked (terms). |
| 17 | PPA-17 | 64/206,028 | Nov 24 | Light-decoded hybrid processor core, three-way converter, energy conversion (175 claims, 117 sheets) | Checked (terms). Log: only fee 3005 was paid; the 3085 size fee ($90) was not; watch for a USPTO notice. |
| 18 | PPA-18 | 64/206,175 | Nov 25 (receipt 12:18 AM ET) | Equal-length branching superlink, shared spare | Checked (terms). Packet README still says "DRAFT, NOT FILED"; the standing table and recheck say filed. |
| 19 | PPA-19 | 64/209,179 | Nov 30 | Modular self-building factory system | Checked (terms). Packet README says NOT FILED; FILED-LOG says filed 7:36 PM ET. |
| 20 | PPA-20A | 64/209,196 | Nov 30 | Build detail A (v2, 28 pp) for PPA-1–6 | Checked (terms). Contains the PPA-1 split body and repeats PPA-5's "no electric power is beamed to the ground". Header line in the filed text reads "(UNFILED DRAFT)"; it also carries 33 "optional design choice" marks. |
| 21 | PPA-20B | 64/209,206 | Nov 30 | Build detail B (v2, 26 pp) for FS-A–G | Checked (terms). Same "(UNFILED DRAFT)" header line; 71 "optional design choice" marks. |
| 22 | PPA-20C | 64/209,170 | Nov 30 | Build detail C (v2 spec 49 pp matches filed extract) for PPA-14–18 | Checked (terms). FILED-LOG: size fee 3085 "not offered in Patent Center", unpaid. |
| 23 | PPA-20D | 64/209,236 | Nov 30 | Build detail D (factory) for PPA-19 | Checked (terms). Docket typed "JX-PPA-20D". |
| 24 | PN-4 | 64/209,213 | Nov 30 | Ten improvement families applied to earlier filings | Checked (terms). |
| 25 | PN-3 | 64/209,221 | Nov 30 | Pumped thin-fin liquid cooling block | Checked (terms). |
| 26 | PN-6 | 64/209,228 | Nov 30 | Steam-riser-preserving heating retrofit | Checked (terms). |
| 27 | PN-7 | 64/209,246 | Nov 30 | Water-side building retrofits | Checked (terms). |
| 28 | PN-8A | 64/209,401 | Dec 1 (12:06 AM ET) | Chain versions; claim 1 = rack feet, pads, wrap | Checked (terms). Packet README still says "Nothing filed". |
| 29 | PN-8BC | 64/209,404 | Dec 1 | Chain versions; claim 1 = steam-riser energy credit; 13 optional claims | #366 carrier verified (below). |
| 30 | PN-8D | 64/209,407 | Dec 1 | Specific versions of general features | Checked (terms). |
| 31 | PN-8E1 | 64/209,409 | Dec 1 | Further chain versions and picks | Contains HelioMesh-v2-sourced part 5923 (see §1). |
| 32 | PN-8E2 | 64/209,410 | Dec 1 | Further chain versions and picks | Contains HelioMesh-v2-sourced part 6143 (see §1). |
| 33 | PN-9A | 64/210,233 | Dec 1 | Single-unit stacked processor ("crystal unit") | Checked (terms). README header "NOT FILED", later FILED section. Receipt record on disk. |
| 34 | PN-9B | 64/210,235 | Dec 1 | Plug-in memory stick family for stacked memory towers | Checked (terms). Same README pattern. Receipt record on disk. |

**#366 carrier, verified in filed PN-8BC (PDF p.17):** Section heading 8.20 reads "The carrier flies a deployable pack out using the new engines or batteries, the short-distance ones, like 1200 km or 1260 or whatever it was, to get to destinations [#366]". It quotes: "." Parts 5200 (carrier flying a deployable pack), 5201 (mode selector) and 5202 (control-layer link) are shown in FIG. 20 of the filed drawings. FIG. 33 is the common assembly order. None of the 13 optional claims uses "carrier", "deployable pack" or #366; claim 12 is an airship delivering a spider/hive unit. Zero hits for "#366" or "deployable pack" in PPA-20A–D, PN-8D, PN-8E1, PN-8E2, PN-9A, PN-9B, PN-9C or PN-8H.

---

## 3. Upcoming / unfiled

| Packet | Status on record | What it contains | vs. power-to-Earth / the words |
|---|---|---|---|
| JX-PPA-040 (#386 lanes) | Not filed; the owner files the owner | "Self-refilling, self-reshaping wide-and-thin lanes using a fixed shaper that switches channel width …". Spec SHA 57b5cd61…c1ea, 17 pp, 66 claims. Claim 66 verbatim: "The lane apparatus of claim 50, wherein the powder or granular solid may be sand, sand being an optional test medium and not a required medium of the apparatus." Drawings SHA 77a9cf97…909a. | No HelioMesh, Sunreach, Texas, Earth or orbit. Its "beam" hits are light beams aimed at lane points. |
| PN-8H (JX-PPA-036) | HELD, not filed (counsel export / secrecy review) | See §1 | Carries HelioMesh, the relay chain and the ground hub (Texas), with / words. |
| PN-9C (JX-PPA-039) | Whole packet held for counsel ("") | Heat-activated split cells on exhaust of heat-making hosts; thermoelectric skin; warm-side cascade; 9 pp, 12 claims | 0 HelioMesh/beam hits. Its HELD-FOR-COUNSEL note lists "HelioMesh (#322): sealed" as kept out. |
| PN-5A–D (JX-PPA-024A–D) | Unfiled (`work/PN-5?-UNFILED.txt`), counsel export check first | Civilian twins: A water/waste/protective works; B remote power and fuel; C space services; D logistics/vehicles | PN-5B has TW-19 "Beamed power to remote field sites" and TW-21 "Portable beamed-power receivers". Neither says the source is in space. |
| #385 vision draft | Not filed; selected to wait for a lawyer  | Change-driven visual perception for an AI system with required safeguards | 0 HelioMesh/beam hits. |
| HOLD-LIST cards | Held extras (P20 held; others closed or held) | Not packets | — |
| NP-1 to NP-6 nonprovisional drafts (Nov 12) | Not filed | NP-5 is titled "Sunreach and return packs" | NP-5 has the same "no electric power is beamed to the ground" lines as PPA-5. |

---

## 4. USPTO rules in plain words, tied to these facts

1. A provisional covers what is actually written and drawn in it on its filing date. Nothing can be added to a filed provisional. PPA-5's Nov 23, 2026 date covers what PPA-5 says: orbital compute with data-only links, and return packs. In PPA-5, power beaming to the ground appears only as background ("has also been proposed") and as the opposite of its own system.
2. A provisional cannot claim the benefit of another provisional (35 U.S.C. 111(b)(7)). Every later provisional here states that. A nonprovisional or PCT can claim several provisionals, within 12 months of each one (35 U.S.C. 119(e)). Each claimed subject gets the earlier date only if that earlier provisional describes it well enough to support it.
3. New disclosure in a later application gets that later application's own date. Examples on file:
   - PPA-1's split body first appears in PPA-20A (Nov 30, 2026).
   - The HelioMesh-v2 receiver strips and beacon-locked beams appear in PN-8E1/8E2 (Dec 1, 2026), in generic wording.
   - The HelioMesh relay chain and the Earth/Texas ground hub are on disk in held PN-8H and in the words. No filed text has them. If they are filed, their date will be the date of the filing that contains them.
4. 12-month dates:
   - PPA-1 to PPA-15: Nov 23, 2027.
   - PPA-16 and PPA-17: Nov 24, 2027.
   - PPA-18: Nov 25, 2027 (that day is Thanksgiving; the standing file says plan on Nov 23).
   - PPA-19, 20A–D and PN-3/4/6/7: Nov 30, 2027.
   - PN-8A–8E2 and PN-9A/9B: Dec 1, 2027.
5. An inventor's own public disclosure starts a one-year US grace period (35 U.S.C. 102(b)(1)). Most other countries give none. records the Sep 26, 2026 X post naming HelioMesh, and HelioMesh project-tooling shares marked "isPublic true". The share record shows "created Aug 18, 2026"; the date they became public is not in what was read here. The existing note uses Sep 29, 2026, giving about Sep 29, 2027.
6. Fees, as facts from the logs: PPA-17 (117 sheets) and PPA-20C (106 sheets) are over 100 sheets. The logs say the 37 CFR 1.16(s) size fee was not paid for either and to watch for a USPTO notice.

---

## 5. Logged-as-filed vs. PDF on disk

- All 34 filed spec PDFs and all 34 drawing PDFs named in section 2 are present.
- The 30 files in `10-filing-packet/` match their recorded SHA-256 sums.
- The only USPTO receipt files on disk are the two PN-9A/9B filing records. They were built from the USPTO email and the screenshots. The other 32 filings are recorded in logs and READMEs only. Official receipts are in Patent Center, which was not opened.
- No filing was found that is logged as filed but has no matching PDF on disk.
- This is not a deletion audit. Finding files present says nothing about whether other files were removed.
