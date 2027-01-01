# Filings that appeared around the filing dates: public-record check 

Run: Thursday, Dec 3, 2026, about 6:07 to (America/Los_Angeles). Requested by project at: "."

This file records facts from public US patent records and compares them with the filed specification text on this box. It does not say whether anything was copied, and it does not say whether anything is a problem. It is not a legal opinion.

Supporting files in this folder:
- `SEARCH-LOG.md`: every query run, with its exact text and result count, plus the list of searches that returned nothing.
- `spec-text/`: text copies extracted from the filed spec PDFs, used for the comparisons. `spec-text/SOURCES.txt` lists which PDF each came from and its SHA-256 prefix. The original PDFs were only read, never changed.
- `raw/`: raw search results (`pass1.json`, `pass2.json`, `pass3.json`, `merged.json`), fetched documents (`docs.json`), and the triage lists.
- `tools/`: the scripts that ran the searches.

---

## 1. The filed list (built from files on disk)

Sources read: `chain-coverage-/FILED-LOG-.md`, `run-file-packets-/FILED-LOG.md` (PN-9A and PN-9B receipt records), the READMEs of `packet-JX-PPA-037-PN-9A` and `packet-JX-PPA-038-PN-9B`, `ppa-16/17/18-packet` READMEs, `10-filing-packet/FILING-PACKET-INDEX.md`, `standing/STANDING-2026-11-26.md`, `big-run-/FILINGS-CROSSCHECK-.md`, and an `rg` sweep for `64/` numbers.

All are US provisional applications, sole inventor the project. The USPTO filing date is the Eastern-time receipt date. Times are shown in PT. Where the log gave ET, the ET time is in brackets.

| # | Short name | Docket | App. no. | Filing date (USPTO, ET date) | Receipt time as logged | Title (from the filed card / spec) |
|---|---|---|---|---|---|---|
| 1 | PPA-1 | JX-PPA-001 | 64/204,907 | Nov 23, 2026 | | Self-propelled long-body service and care vehicle with interlocked deployable work bay |
| 2 | PPA-2 | JX-PPA-002 | 64/204,951 | Nov 23, 2026 | | Floating fibre-reinforced ice module with embedded buoyancy cells and passive thermosyphon cooling, and foam-cored cementitious pontoon |
| 3 | PPA-3 | JX-PPA-003 | 64/204,976 | Nov 23, 2026 | | Lightweight hull structure for large floating structures… |
| 4 | PPA-4 | JX-PPA-004 | 64/204,991 | Nov 23, 2026 (standing) | **time not logged**; receipt missing from the Nov 26 inbox table (crosscheck note) | Co-located power island and modular compute campus… |
| 5 | PPA-5 | JX-PPA-005 | 64/205,008 | Nov 23, 2026 | | Orbital solar compute blocks in a dawn-dusk orbit that offload ground computing load, and rechargeable energy return packs |
| 6 | PPA-6 | JX-PPA-006 | 64/205,021 | Nov 23, 2026 | | Multi-fab industrial park with standard modular fab-shell kit… |
| 7 | PPA-FS-A | JX-PPA-FS-A | 64/205,038 | Nov 23, 2026 | | Optical memory hold-until-change and value-dependent path system |
| 8 | PPA-FS-B | JX-PPA-FS-B | 64/205,050 | Nov 23, 2026 | | Intake cone, inner door, and indexing release |
| 9 | PPA-FS-C | JX-PPA-FS-C | 64/205,061 | Nov 23, 2026 | | Multi-lane path family, loss-map placement, and branching |
| 10 | PPA-FS-D | JX-PPA-FS-D | 64/205,065 | Nov 23, 2026 | | Edge-length store, front buffer, and local recycle |
| 11 | PPA-FS-E | JX-PPA-FS-E | 64/205,075 | Nov 23, 2026 | | Function-placed material regions, sectioned unit, and functional rack frame |
| 12 | PPA-FS-F | JX-PPA-FS-F | 64/205,084 | Nov 23, 2026 | | Control layer coordinating the foregoing apparatus |
| 13 | PPA-FS-G | JX-PPA-FS-G | 64/205,090 | Nov 23, 2026 | | Container and rack enclosures, wall-and-floor racks, housings, and flood / empty / seal |
| 14 | PPA-14 | JX-PPA-014 | 64/205,094 | Nov 23, 2026 | | Compatibility-bridging GPU software platform with a sealed-zone instruction translator… |
| 15 | PPA-15 | JX-PPA-015 | 64/205,101 | Nov 23, 2026 | | Marking, one-way containment, sealed-bubble hand-off, and owner-controlled stopping of malicious software agents and swarms |
| 16 | PPA-16 | JX-PPA-016 | 64/205,358 | Nov 24, 2026 | [6:59:51 AM ET] | Chambered energy and signal cable paths with full-volume carrier packing… |
| 17 | PPA-17 | JX-PPA-017 | 64/206,028 | Nov 24, 2026 | [7:51:45 PM ET] | Light-decoded hybrid processor core, multi-lane three-way signal converter body, and controlled energy-conversion and recapture arrangements |
| 18 | PPA-18 | JX-PPA-018 | 64/206,175 | Nov 25, 2026 (ET date) | [ ET] | Equal-length branching Superlink with shared spare capacity, unit energy accounting, energy-loss follower recapture, and crystal test cores |
| 19 | PPA-20C | JX-PPA-020C | 64/209,170 | Nov 30, 2026 | [7:27:01 PM ET] | Build detail, parts lists, sub-assemblies and proposed assembly order for a hybrid software package with a sealed matching zone, … an equal-length branching superlink |
| 20 | PPA-19 | JX-PPA-019 | 64/209,179 | Nov 30, 2026 | [7:36:21 PM ET] | Modular self-building factory system with road-legal split sections, additive construction of facility structures, multi-size work units, aerial carrier, and coastal protection arrangements |
| 21 | PPA-20A | JX-PPA-020A | 64/209,196 | Nov 30, 2026 | [7:52:32 PM ET] | Build detail, parts lists and assembly order for service and care vehicles, floating modules and hulls, power and compute campuses, orbital compute blocks and multi-fab parks, and optical memory computing packages |
| 22 | PPA-20B | JX-PPA-020B | 64/209,206 | Nov 30, 2026 | [8:01:44 PM ET] | Build detail, parts lists and assembly order for intake and release, path families, edge stores and recycle, function-placed regions and functional rack frames, control layers, and container and rack enclosures |
| 23 | PN-4 | JX-PPA-021 | 64/209,213 | Nov 30, 2026 | [8:09:54 PM ET] | PN-4 (PPA-21): ten improvement families … diodes, dampers, black walls, fin ways, latch ladders, … |
| 24 | PN-3 | JX-PPA-022 | 64/209,221 | Nov 30, 2026 | [8:17:33 PM ET] | Pumped thin-fin liquid cooling block with a selectable pump-head tier, a selectable header … and an optional perforated-wall hybrid mode |
| 25 | PN-6 | JX-PPA-028 | 64/209,228 | Nov 30, 2026 | [8:24:25 PM ET] | Steam-riser-preserving heating retrofit: per-riser sub-atmospheric vapor zones fed by a heat-pump vapor generator … |
| 26 | PPA-20D | typed "JX-PPA-20D" | 64/209,236 | Nov 30, 2026 | [8:30:06 PM ET] | Build detail … for a modular self-building factory system with road-legal split sections, … waste-feedstock loop |
| 27 | PN-7 | JX-PPA-029 | 64/209,246 | Nov 30, 2026 | [8:37:03 PM ET] | Water-side building retrofits: a flood-water heat sink with protective mats for network vaults; an isolated, backflow-safe in-unit heat-pump loop rejecting into a fibre-ice store …; and a managed passive wall loop |
| 28 | PN-8A | JX-PPA-030 | 64/209,401 | Dec 1, 2026 (ET date) | [ ET] | Rack, path, signal and compute chain completions: rack feet, pads and whole-rack wrap; … |
| 29 | PN-8BC | JX-PPA-031 | 64/209,404 | Dec 1, 2026 (ET date) | [ ET] | Energy, building, vehicle, materials and field-platform chain completions … (the log says "short title used"; the exact short title typed is **not recorded** on disk) |
| 30 | PN-8D | JX-PPA-033 | 64/209,407 | Dec 1, 2026 (ET date) | [ ET] | Chain strengthening: specific versions of features named only in general terms in the earlier applications … |
| 31 | PN-8E1 | JX-PPA-034 | 64/209,409 | Dec 1, 2026 (ET date) | [ ET] | Further chain versions and adopted picks … (companion to JX-PPA-030 and JX-PPA-031) |
| 32 | PN-8E2 | JX-PPA-035 | 64/209,410 | Dec 1, 2026 (ET date) | [ ET] | Prism-face spacer against light interference, and further chain versions and adopted picks … |
| 33 | PN-9A | JX-PPA-037 | 64/210,233 | Dec 1, 2026 | [11:07:41 PM ET] | Single-unit stacked processor (crystal unit) and its build-chain ladder: hex and hex-capsule stacked body with hollow coolant core, … and Rubik's-cube light-trap rooms |
| 34 | PN-9B | JX-PPA-038 | 64/210,235 | Dec 1, 2026 | [11:12:19 PM ET] | Plug-in memory stick family for stacked memory towers: a memory-slot stick with an interface bridge, an own-protocol plug-in module, and an on-package path … |

Gaps and notes, as found:
- **No single filed log for PPA-1 to PPA-15 with ET receipt times** was found in the folders named in the brief. Those rows come from `FILINGS-CROSSCHECK-.md`, which says its times are PT, and from `STANDING-2026-11-26.md`.
- **PPA-4 (64/204,991):** no receipt time on disk. The crosscheck says its receipt is not in the Nov 26 inbox-review table, while the standing file and later covers treat it as filed.
- **PN-8BC:** the exact short title typed in Patent Center is not on disk.
- **PPA-20C:** the log has no confirmation number for it.
- **Not on the list because no file shows them as filed:** JX-PPA-036 PN-8H (README: "HELD DRAFT — NOT TO BE FILED"), JX-PPA-039 PN-9C (README: "NOT FILED"), JX-PPA-024A–D PN-5A–5D (packets exist; no filed-log entry found), and JX-PPA-040 (being written now). PN-8H was not searched.
- The spec text used for each comparison is the packet PDF on disk (see `spec-text/SOURCES.txt`). For PPA-17, its SHA-256 (`c5c28429…`) matches the "filed PDFs" hash in FILING-PACKET-INDEX. The other packet copies were not checked against Patent Center, because the brief said not to open the IFW.

The filing dates therefore fall on **Nov 23, Nov 24, Nov 25, Nov 30 and Dec 1, 2026**.

---

## 2. Window, sources, and what each source could and could not do

**Window used:** documents with a US publication or grant date from **Mon Nov 9, 2026 through Thu Dec 3, 2026**. That is 14 days before the first filing date (Nov 23) through today. The brief's outer edge was 14 days after Dec 1, which is Dec 15, but Dec 4–15 has not happened yet, so nothing from those days exists to search. **Re-run on or after Dec 17, 2026 (pubs Dec 10 and Dec 17; grants Dec 8 and Dec 15) to finish the after-side.**

US issue days in the window (weekly totals counted in Patent Public Search):

| Date | Kind | Documents that day |
|---|---|---|
| Tue Nov 10 | grants (USPAT) | 8,979 |
| Thu Nov 12 | pre-grant pubs (US-PGPUB) | 8,777 |
| Tue Nov 17 | grants | 9,096 |
| Thu Nov 19 | pubs | 8,981 |
| Tue Nov 24 | grants | 8,361 |
| Thu Nov 26 | pubs | 9,270 |
| Tue Dec 1 | grants | 8,625 |
| Thu Dec 3 | pubs | 10,579 |

That is about 72,668 documents in the window. **They were not all read.** They were searched with 137 topic and class queries built from the titles, abstracts and claim 1 text (see `SEARCH-LOG.md`). Each query hit was then screened by title, and about 66 documents were opened and read at abstract and claim 1 level.

**Tight pass (same day / day before / day after one of the dates):** of the issue days above, these fall within one day of a filing date: **Tue Nov 24** (Nov 23, 24, 25), **Thu Nov 26** (Nov 25) and **Tue Dec 1** (Nov 30, Dec 1). Each hit below is marked **[TIGHT]** when it issued on one of those days.

**Filed-near-the-dates pass:** Patent Public Search query `@ad>="20261109"<="20261203"` (application filing date Nov 9 – Dec 3, 2026) returned **0 documents**. `@ad>="20260901"<="20260930"` also returned **0**. `@ad>="20261001"` returned 46 records, and all 46 are old patents (1971–1988) whose filing years are typed wrong in the database (for example "2987" and "9171"). They are not real 2026 filings. The latest real filing dates in the public set are mid-to-late August 2026 (for example US-20260384804-A1, filed Aug 20, 2026, published Dec 3, 2026). **So no public US document filed near the dates exists yet.** Every hit below is a document filed earlier that published or was granted in the window.

Sources tried:

| Source | Result |
|---|---|
| **USPTO Patent Public Search** (ppubs.uspto.gov, its public search API) | Worked. Covers US-PGPUB and USPAT through Dec 3, 2026. All hits below come from here. Some document fetches hit HTTP 429 (rate limit); they were retried slowly and all succeeded. |
| **Google Patents** (patents.google.com query endpoint) | Reachable, but its index **stops at Oct 6, 2026**: `after=publication:20261007` returned 0 for every country. It cannot show anything in the Nov 9 – Dec 3 window, so it was not used for hits. |
| **USPTO Official Gazette** (patentsgazette.uspto.gov) | Reachable. Issues for Nov 10, Nov 17, Nov 24 and Dec 1, 2026 (Vol. 1553 No. 1 is Dec 1) are posted. The OG lists the same granted patents that were searched in Patent Public Search (USPAT), so it was not keyword-searched separately. |
| **USPTO Open Data Portal API** (api.uspto.gov) | Returned HTTP 401 (needs an API key). Not used. |
| **PatentsView** (search.patentsview.org) | Connection failed (curl code 000/35). Not used. |

Sealed and held items: PN-8H was not searched. No military, weapon or nuclear words were used in any query. PPA-4 was searched only on its public filed wording (power island, batteries, grid tie, solid-state transformers, DC bus).

---

## 3. Hits that look like, or are similar in part to, one of the filings

"Kind" for every hit below: **published or granted in the window, filed earlier.** None was filed near the dates (see section 2). The filing date, and any earlier provisional the document itself lists, are given so the order of dates is visible.

Link format: `https://ppubs.uspto.gov/pubwebapp/` (search the document number). Google Patents pages for these numbers may not exist yet, because its index ends Oct 6, 2026.

### 3.1 Compared to PPA-5 (64/205,008, filed Nov 23): orbital solar compute

**A. US 12,790,035 B1, "Artificial intelligence satellite module" (grant Tue Nov 10, 2026)**, and **US 2026/0356504 A1, same title (pub Thu Nov 12, 2026).** Same application, 19/202,902, filed May 8, 2025. Applicant: Google LLC. Inventors: Aguera-Arcas, Blaise; Beals, Travis Roland; Fischbacher, Thomas. Found by query PPA-5 "space / orbit + data center / compute" (pass 2).
- Public text: "a solar panel having a first side that includes multiple solar cells and a second side that includes a power delivery network"; "at least one machine-learning ('ML') hardware accelerator adjacent to the solar panel"; "a heat dissipation layer configured to radiate heat … includes one or more heat pipes". The description mentions "sun-synchronous orbit" once, in a list of orbit types, and has "optical inter-satellite links" and links to "ground stations".
- The PPA-5 claim 1: "a spacecraft in a dawn-dusk sun-synchronous orbit, the spacecraft carrying solar arrays, computing accelerators, a liquid cooling loop and radiators that reject heat to space; an optical communication link transmitting computation results … to a ground station; and a ground scheduler configured to select latency-tolerant workloads from jobs of a ground computing facility …".
- **Similar:** solar-powered ML/computing accelerators carried in orbit, heat rejected to space, optical links, data sent to ground.
- **Not the same:** the Google claim is a layered satellite module (solar cells on one side, power network on the other, accelerator, heat-pipe radiating layer). It does not claim a dawn-dusk orbit choice, a ground scheduler that moves latency-tolerant jobs off a ground facility to cut its electrical load, or the "no electric power is transmitted from the spacecraft to the ground" limit. A text search of its description found 0 hits for "dawn", "dusk", "latency" and "batch". It has no energy return packs.
- Related, same applicant and same filing day (May 8, 2025): **US 2026/0356501 A1**, "Maneuverability & orientation control system for artificial intelligence satellite module" (pub Nov 12). Its claims cover sensors and a predictive model for orientation and maneuvering, not computing load.

**B. US 2026/0379687 A1, "Space-Based Blockchain Mining Platform" (pub Thu Nov 26, 2026) [TIGHT].** Filed May 20, 2025. Applicant/inventor: Moran, Nickolas.
- Public text: "a satellite equipped with high-efficiency solar panels … a mining hardware system including one or more application-specific integrated circuits (ASICs) optimized for a cryptocurrency mining algorithm … a data transmission system".
- **Similar:** solar-powered compute hardware on a satellite, with results sent down as data.
- **Not the same:** the compute is cryptocurrency mining ASICs. No ground-facility load offload scheduler, no dawn-dusk orbit choice, no liquid loop or radiators in claim 1, and no energy return packs.

**C. US 12,819,774 B2, "Data security in low earth orbit data centers" (grant Tue Dec 1, 2026) [TIGHT].** Filed Mar 15, 2023. Assignee: IBM. Inventors: Sivakumar, Gandhi; Patel, Kushal S.; Patel, Sarvesh S.
- Public claim: "obtaining physical characteristics of … celestial objects … comparing … based on a determination that the one or more celestial objects pose a risk to the LEO data center …" (a data-protection response).
- **Similar:** it assumes a data center in orbit.
- **Not the same:** it is about protecting data from collision risk. A text search found 0 hits for "solar", "cooling", "radiator" and "workload".

**D. Aetherflux, Inc., "Space-based energy system and methodologies":** US 2026/0365332 A1, 0365330 A1, 0367207 A1, 0367208 A1, 0370031 A1, 0370048 A1, 0370064 A1, 0371055 A1 (all pub Thu Nov 19, 2026). Filed Jun 5, 2025, claiming US provisionals from Jun 5, 2024 onward.
- Public text: "utilizing at least a portion of the stored electrical energy to generate a celestial energy beam via a space-based electromagnetic radiation energy source".
- Compared to PPA-5 because both deliver energy from orbit. **Not the same:** the PPA-5 states the opposite design choice, "no electric power is transmitted from the spacecraft to the ground", and the alternative returns energy physically in "rechargeable energy return packs". These documents beam energy.

### 3.2 Compared to PN-9A (64/210,233, filed Dec 1) and PN-9B (64/210,235, filed Dec 1): stacked processor and memory

**E. US 12,800,857 B2, "3D high bandwidth memory and optical connectivity stacking" (grant Tue Nov 17, 2026).** Filed Jul 29, 2022. Assignee: Google LLC.
- Public claim 1: "one or more high-bandwidth memory (HBM) dies; an optical chiplet connected to one or more optical fibers; and a cooling die located between the one or more HBM dies and the optical chiplet, wherein the cooling die contains an inlet for a cooling material, an outlet … one or more channels …". The description mentions "microchannels having a width, for example, on the order of 1 to 100 um".
- The PN-9A claim 1: "a sealed body that holds, as one unit, a processor stack of bonded logic layers, one or more memory stacks, a processor core chiplet, power converters in a base under the processor stack, an optical edge block, and a coolant network; wherein the body is hexagonal or hex-capsule in plan …". The abstract: "A memory-cooling layer separates logic and memory." The PN-9B covers "stacked memory towers".
- **Similar:** stacked memory dies, a cooling layer with fluid channels inside the stack, and an optical connection element in the same package.
- **Not the same:** Google's cooling die sits between the HBM dies and an optical chiplet. The layer sits between logic and memory, inside a sealed hexagonal or hex-capsule body that also holds the logic stack, core chiplet, base power converters and edge optics. Google's description has 0 hits for "hexagon". It has nothing on rack pads, a flexible wrap, a hollow coolant core, a gelled-water buffer or prism edge optics.

**F. US 2026/0363066 A1, "Cooling interface region for a semiconductor die package" (pub Thu Nov 12, 2026).** Filed Jul 20, 2026, as a division of 18/190,540 (Mar 27, 2023), claiming a provisional of Oct 13, 2022. Applicant: TSMC.
- Public text: "a cooling interface region formed in surface of an integrated circuit die … a combination of channel regions and pillar structures … directly exposed to a fluid".
- **Similar:** coolant channels formed in the die itself (compare the "textured interlayer tunnels").
- **Not the same:** single-die surface channels and pillars of two heights. No stacked sealed hexagonal unit, no interlayer tunnels fed by an equal-length manifold, no memory-cooling layer.

**G. US 12,811,697 B2, "Free space configurable optic links for chip stacking" (grant Tue Nov 24, 2026) [TIGHT].** Filed Oct 28, 2024. Assignee: IBM.
- Public claim: optical ICs, each with transmitter and receiver, "a beam steering element … configurable to change a direction of a transmitted optical signal; a structure … providing a light reflective surface".
- **Similar in general:** optical links between chips in a stacked package (the PN-9A has "prism and reverse-prism edge optics").
- **Not the same:** steerable free-space beams bounced off a reflective surface. No coolant, no hexagonal sealed unit, no prism edge block.

**H. US 12,805,403 B2, "Three layer system in package and a method of enabling thereof" (grant Tue Nov 17, 2026).** Filed Nov 30, 2023. Assignee: LightSpeed Photonics Pte Ltd.
- Public claim: a "3-layer opto-electronic engine" with processors and "optoelectronic connectors … arranged to surround the plurality of processors", a second layer with memories on both faces, and a third layer.
- **Similar in general:** processors, memory and optical connectors combined in one layered package.
- **Not the same:** no coolant network, no hexagonal body, no memory-cooling layer.

**I. US 2026/0377337 A1, "Memory module architecture with integrated interface buffer die" (pub Thu Nov 26, 2026) [TIGHT].** Filed Oct 31, 2025, claiming a US provisional of May 23, 2025. Applicant: Qualcomm.
- Public claim 1: "a plurality of memory packages mounted on the substrate; and an interface buffer die integrated with at least one of the plurality of memory packages … buffers communication between the SoC host and the plurality of memory packages; and wherein the memory module conforms to a standardized memory module form factor". The description names "SOCAMM" and mentions "memory dies stacked above" the buffer die.
- The PN-9B claim 1: "a module board having a connector configured to plug into a memory slot or an expansion slot … one or more stacked memory towers … an interface circuit between the memory towers and the connector … wherein the number of memory towers, the height of the memory towers, or both, are chosen so that the combined bandwidth …".
- **Similar:** a plug-in memory module in a standard form factor, with an interface or buffer die between stacked memory and the host.
- **Not the same:** the Qualcomm claim does not size tower count or height to the slot-link bandwidth ceiling, and has no control layer that idles towers. Its description has 0 hits for "HBM" or "high bandwidth memory"; it describes memory packages and stacked memory dies.

**J. US 2026/0378468 A1, "Flash memory stick, motherboard, and storage device" (pub Thu Nov 26, 2026) [TIGHT].** Filed Sep 7, 2023. Applicant: Huawei.
- Public text: "a flash memory stick … does not include a flash memory main control chip"; the controller sits on the motherboard.
- **Similar in general:** a plug-in "memory stick" with the control circuit placed off the stick (compare the "memory-slot stick with an interface bridge").
- **Not the same:** flash storage with no controller on the stick. No stacked memory towers and no bandwidth-to-slot sizing.

**K. Also in the window, same general field as PN-9B:** US 12,795,828 B2, Intel, "Foldable compression attached memory module (fCAMM)" (grant Nov 10; filed Oct 21, 2022). US 2026/0359255 A1, UnifabriX, "Scale-up memory switch with integrated multi-tier caching…" (pub Nov 12; CXL switch die). Both are memory-module or memory-pooling hardware. Neither describes stacked memory towers sized to a slot link.

### 3.3 Compared to PPA-FS-A (64/205,038, filed Nov 23): optical memory

**L. US 2026/0388657 A1, "Optical Memory Systems and Integrated Photonic Computational Memory Architectures" (pub Thu Dec 3, 2026).** Filed Jul 14, 2026, claiming US provisional 63/989,631 filed **Feb 24, 2026**. Applicant/inventor: Hristov, Martin Valentinov.
- Public text: "A waveguide-integrated phase-change memory device comprises a crossbar array with a write buffer that returns immediate acknowledgment … employing write-back policy with dirty bit tracking to hide thermal write latency". Its definition: "'Dirty bit' means a flag … indicating whether the data has been modified."
- The FS-A claim 1: "a storage element configured to hold a data value until the data value is changed; a detector optically coupled to a light path …; and a controller configured to compare the incoming bit with the held data value, to update the held data value when the incoming bit differs from the held data value, and to leave the held data value unchanged when the incoming bit does not differ …".
- **Similar:** optical memory where writes are managed to avoid unneeded writes ("dirty bit" tracks modified data).
- **Not the same:** Hristov's mechanism is a write buffer with write-back to phase-change cells and dirty-bit flags on buffered blocks. The FS-A compares each incoming optical bit with the held value and writes only if it differs. A text search of Hristov's description found 0 hits for "compare" and "unchanged".
- This document's earliest date that it lists itself is Feb 24, 2026, before the Nov 23, 2026 date.

**M. US 2026/0363149 A1, "Data storage device with light emitted memory" (pub Thu Nov 12, 2026).** Filed Jul 21, 2026, as a continuation of 18/775,315 (Jul 17, 2024), now US 12,708,052. Applicant: Micron.
- Public claim: "electrical-based storage memory and a set of light emitting memory (LEM) devices … comprising light emitting diodes (LEDs)", commanded "via one or more optical waveguides".
- **Similar in general:** memory commanded over optical paths.
- **Not the same:** no hold-until-change comparison.

### 3.4 Compared to PPA-17 (64/206,028, filed Nov 24): light-decoded processor core

Photonic computing documents in the window, all from other applicants:
- **US 12,792,079 B2**, AMD, "Method of optical modulation for photonic computing" (grant Nov 10; filed Jun 5, 2024).
- **US 12,809,416 B2**, Lightmatter, "Optical computing system with disaggregated memory" (grant **Nov 24 [TIGHT]**; filed Aug 3, 2023; provisional Aug 4, 2022).
- **US 12,819,785 B2**, Lightmatter, "Photonic processing systems and methods" (grant **Dec 1 [TIGHT]**; continuation chain back to 2021).
- **US 2026/0367664 A1**, Neurophos, optical vector-matrix multiplication with bit encoding (pub Nov 19; provisional May 5, 2025).
- **US 2026/0376930 A1**, Neurophos, metasurface-based optical vector-matrix multiplier (pub Nov 26 [TIGHT]; provisional Jan 12, 2024).
- **US 2026/0386553 A1**, Microsoft, "Projection optics for optical computing" (pub Dec 3; continuation of 2023 case).
- **US 2026/0387589 A1**, MERL, "Photonic neural network" (pub Dec 3).
- **US 2026/0379564 A1**, "Multi-chip electro-photonic network" (pub Nov 26 [TIGHT]; continuation of a 2022 case).
- **US 2026/0367662 A1**, Washburn, Jonathan, "Balanced-interference photonic processor with eight-tick recognition ledger enforcement" (pub Nov 19; provisional May 14, 2025).
- **US 12,800,834 B2**, Optalysys (grant Nov 17).
- Fujikura optical computing grants **US 12,800,951**, **12,800,955**, **12,800,978** (Nov 17) and **12,809,228** (Nov 24).

- The PPA-17: "Each instruction identifier is a set of exactly k lit colors out of M. A prism or other dispersive element sends each color to its own detector, and a count check re-requests any reading with the wrong number of lit colors."
- **Similar:** the AMD grant uses "a plurality of wavelength channel signals" split onto paths with "spectral filter banks" and detectors. That is wavelength-channel computing with detectors.
- **Not the same:** AMD and the others encode numbers for matrix or vector math (multiply-accumulate). None found encodes instruction identifiers as a fixed count of lit colors with a count check. The AMD full text has 0 hits for "prism"; its 5 hits for "instruction" refer to software instructions stored on a medium. The Washburn cell takes an "eight-channel optical word" and isolates a "balance witness component". That is a fixed-width optical word, but it is not a k-of-M color instruction code.

### 3.5 Compared to PPA-4 (64/204,991, filed Nov 23): power island and compute campus

- **US 2026/0379226 A1**, GE Energy Power Conversion Technology Ltd, "Power supply system of data center from grid to IT racks" (pub Thu Nov 26, 2026 [TIGHT]). Filed Jul 24, 2025; provisional May 23, 2025.
  - Public text: "A solid-state transformer (SST) topology that converts MVAC to LVDC"; claim 1 has "an energy storage source coupled to the low voltage bus".
  - The PPA-4: "Solid-state transformers on the tie may feed a DC bus that supplies computing racks directly."
  - **Similar:** a solid-state transformer from medium-voltage AC to a DC bus feeding racks, with storage on the bus.
  - **Not the same:** GE's claim 1 does not include an oversized on-site generation island, a single MV tie, or the grid-stress controller (stop import, run on batteries and on-site generation, export).
- **US 12,811,401 B2**, Microsoft, "Systems and methods for discretely refuelable energy source in a datacenter" (grant Tue Nov 24, 2026 [TIGHT]). Filed May 30, 2023; provisional Mar 31, 2023.
  - Public claim: "a grid connection … a grid information source … a discretely refuellable energy source … includes a plurality of replaceable fuel elements; and an energy controller".
  - **Similar:** a data center with on-site energy plus a controller acting on grid information.
  - **Not the same:** the claimed source is a refuelable source with replaceable fuel elements, not the firm generators + solar + batteries island sized above the campus load with a single MV tie.
- **US 12,794,263 B2**, US Data Mining Group, flexible data center doing grid primary frequency response (grant Nov 10; provisional Dec 6, 2022).
  - Public text: a "front-of-the-meter … flexible data center" that "dynamically modulate[s] power consumption" on ISO signals.
  - **Similar:** a data center acting on grid signals.
  - **Not the same:** it changes its own consumption. Its claim 1 has no on-site island that keeps exporting.
- **US 2026/0387960 A1**, Lancium, "Modifying computing system operations based on cost and power conditions" (pub Dec 3; continuation chain from 2022). Behind-the-meter flexible data center. **Similar in general**, with a different mechanism (weighted analysis of BTM power availability).

### 3.6 Compared to PPA-15 (64/205,101, filed Nov 23): containment of malicious software agents

- **US 2026/0359243 A1**, Dasher, Charles, "Secure computing system with unidirectional data flow" (pub Nov 12; filed May 8, 2025).
  - Public text: "A data-diode circuit disposed on the interconnect … forwards only those transaction-layer packets whose requester identifier corresponds to the untrusted module".
  - The PPA-15: "Items marked bad are taken through one-way entry-only gates into an endless core …".
  - **Similar:** a one-way gate between environments.
  - **Not the same:** a hardware PCIe-style data diode between a trusted and an untrusted module. No marking at entry, no decoy-filled containment core, no bubble-to-bubble hand-off, no owner-only stop.
- **US 2026/0387361 A1**, Microsoft, "Software engine for abstracting security controls in one-way transfer systems" (pub Dec 3; continuation of a 2023 case). One-way transfer with policies keyed to a dataflow identifier. **Similar in general** (one-way transfer plus labels on data flows). Different purpose: cross-domain file transfer.
- **US 12,818,229 B1**, Citibank, "Artificial intelligence agent generation using incubation chambers" (grant Dec 1 [TIGHT]; filed Oct 31, 2025).
  - Public text: "An AI agent may be assigned to a first incubation chamber with network settings that isolate the agent and block communication", with training on "synthetic datasets generated through statistical mirroring".
  - **Similar:** isolating an AI agent in a sealed space with synthetic data (compare the "temporary clouds" and the decoy-filled cores).
  - **Not the same:** the purpose is staged training and promotion of agents, not trapping bad-marked items.
- **US 2026/0368346 A1**, Citibank, "Monitoring and control of autonomous AI agents" (pub Nov 19; continuation chain from Sep 25, 2025). Also **US 2026/0377530 A1**, Citibank, kernel-level monitoring for encrypted autonomous agent verification (pub Nov 26 [TIGHT]).
  - Public text: "a programmable kernel extension that attaches to kernel hook points and intercepts kernel-level operations initiated by autonomous agent processes".
  - **Similar:** a control layer that watches and limits AI agents.
  - **Not the same:** kernel-hook policy enforcement. No endless decoy core and no owner-only stop as claimed.
- Others in the same general area: **US 12,792,391 B1**, Onesource, "Governance control plane for artificial intelligence agent execution in regulated environments" (grant Nov 10). **US 2026/0359488 A1**, Cantow, "Policy-governed agentic action control" (pub Nov 12). **US 2026/0386805 A1**, monday.com, sandboxed skill acquisition for AI agents (pub Dec 3). **US 2026/0379685 A1**, Bickerstaff, hardware-rooted know-your-agent registry (pub Nov 26 [TIGHT]). **US 2026/0367886 A1** and **US 2026/0386775 A1**, OpenAI, isolated containers for agentic software development (pub Nov 19 / Dec 3). **US 2026/0387315 A1**, Perkins, external governance middleware (pub Dec 3). All are policy, permission, identity or sandbox controls on AI agents. None found claims the combination of entry marking, one-way entry-only gates into endless decoy-filled cores, sealed-bubble hand-off and an owner-controlled stop.

### 3.7 Compared to PPA-FS-G (64/205,090) and PN-8A (64/209,401): enclosures, racks, rack feet

- **US 2026/0380728 A1**, AEON Lighting Technology Inc., "Shock-absorbing structure for server rack and containerized data center having the same" (pub Thu Nov 26, 2026 [TIGHT]). Filed Dec 8, 2025.
  - Public claim: "a shock-absorbing structure … coupled between a bottom side of the server rack and a base … an elastic piece comprising a fixing section, a supporting section, and a bending section".
  - The PN-8A title: "rack feet, pads and whole-rack wrap".
  - **Similar:** something placed under a server rack in a containerized data center.
  - **Not the same:** a bent elastic spring piece with a positioning assembly. No wrap over feet, pads and the whole rack.
- **US 12,812,812 B2**, ZellaBox Pty Ltd, "Interconnectable micro data center module" (grant Nov 24 [TIGHT]; filed Aug 23, 2021). Modules with walls that hold servers, joined to a cooling module with power and data pass-through. **Similar in general** to the container and rack enclosures (FS-G). No flood / empty / seal sequence in claim 1.
- Immersion cooling in the window (same general field as FS-G "flood / empty / seal"), none read as claiming the open-shape enclosure family or a flood/empty/seal sequence. Each was screened by title, abstract or class:
  - Delta Electronics US 12,795,863 (Nov 10); d-Matrix US 12,795,867 (Nov 10); Submer US 12,795,850, robotic node interchange (Nov 10); Midas Green US 2026/0362634 (Nov 12) and US 12,820,820 (Dec 1); Carte US 2026/0362656 (Nov 12).
  - ETI US 12,804,850 (Nov 17); Cooler Master US 2026/0371520 (Nov 19).
  - HPE US 2026/0380759 (Nov 26); SK Innovation US 2026/0380743 (Nov 26); TSMC US 2026/0381432 (Nov 26); ZYRQ US 2026/0380738 (Nov 26); Wieland US 2026/0380744 (Nov 26); Iceotope US 2026/0380740, modular liquid-cooled rack with hot-swap (Nov 26); Inventec US 2026/0380756 (Nov 26).
  - Fulian US 12,815,481 (Dec 1); Wiwynn US 12,820,826 (Dec 1).

### 3.8 Compared to PN-3 (64/209,221, filed Nov 30): pumped thin-fin cooling block

- **US 2026/0380735 A1**, Vertiv, "Cold plates" (pub Nov 26 [TIGHT]; provisional May 22, 2025). Claim 1: "a cold plate …; a pump configured to circulate a cooling fluid through the cold plate …; and a heat exchanger …; wherein the cold plate includes a plurality of channels".
- **US 2026/0380736 A1**, II-VI Delaware, "High thermal conductivity cold plate with fins…" (pub Nov 26 [TIGHT]). "fins that protrude from the top side of the base plate … thermal conductivity greater than about 450 W/m-K".
- **US 2026/0391201 A1**, Vertiv, two-phase cold plate (pub Dec 3).
- **US 2026/0362635 A1**, Ford, micro-channel cold plate (pub Nov 12).
- **US 12,804,798 B2**, Tesla, cold plate with openings (grant Nov 17).
- The PN-3 itself says: "Liquid cold plates with fin fields are known. This draft does not claim the plain idea of a fin cold plate. It describes a standard block whose …" pump-head tier and header type are selectable, with an optional perforated wall.
- **Similar:** pumped finned cold plates.
- **Not the same:** none found claims a selectable pump-head tier, a selectable flat, thin or branched header, or a perforated-wall low-head mode.

### 3.9 Compared to PPA-19 (64/209,179) and PPA-20D (64/209,236): self-building factory

- **US 2026/0374003 A1**, IBM, "Locomotive 3D printing system on hollow structure" (pub Nov 26 [TIGHT]; filed May 22, 2025).
  - Public claim: "an autonomous robotic three-dimensional (3D) printing vehicle … coordinating … with other autonomous robotic 3D printing vehicles to operate as a locomotive 3D printing system with synchronized printing".
  - The PPA-19: "self-propelled work units" that "additively construct facility structures".
  - **Similar:** several self-propelled robotic vehicles that additively build a structure together.
  - **Not the same:** they print a hollow contour structure while moving over it. No road-legal split sections that rejoin when parked and level, no aerial carrier, no size family with a shared coupler.
- **US 2026/0365419 A1**, Tesseract Ventures, "Modular container system for vehicles" (pub Nov 19; provisional May 19, 2025).
  - Public claim: "An assembly container … a robot component; a smart wall; a plurality of smart bins …".
  - **Similar:** portable containers with robots that build things on site (compare the "Units unpack container-sized modules").
  - **Not the same:** it builds vehicles inside containers. It does not construct facility shells.
- **US 2026/0366313 A1**, VeruStruct, construction 3D printer without a gantry (pub Nov 19). **US 2026/0375514 A1**, Mackovic, modular buildings from shipping containers (pub Nov 26 [TIGHT]). **US 2026/0385099 A1**, MIT, 3D-printed earth formwork (pub Dec 3). Perennial Autonomy lighter-than-air aircraft documents **US 2026/0379537**, **0374455**, **0374440**, **0374439** (pub Nov 26 [TIGHT]). The airship documents claim communications, altitude control and gas filling, not carrying work units or kit modules. All are same general field only.

### 3.10 Compared to PPA-16 (64/205,358): chambered energy and signal cable

- **US 2026/0391185 A1**, CommScope, "Power and fiber rack mount interface with power adaptation" (pub Dec 3). Network cabling with "at least one optical fiber … and electrical conductors to carry high voltage pulses". **US 2026/0369447 A1**, GLOTECH, enclosure for optical-power composite (OPC) cable (pub Nov 19).
- **Similar in general:** one cable that carries both light and power.
- **Not the same:** the PPA-16 describes "chambered cables running to parts, with no separate store or feed", carriers "packed in cup groups", polarization linings and magnetic strips. None of that was found in these documents.

### 3.11 Compared to PN-7 (64/209,246) and PN-8BC (64/209,404): building energy

- **US 2026/0362652 A1**, Advanced Liquid Cooling Technologies, "System for the reuse of heat in a data center" (pub Nov 12; continuation of 2024 case): "a thermal storage tank … a data center cooling loop … a heat pump thermally coupled to the thermal storage tank". **Same general field** (heat pump plus storage). Not an in-unit apartment loop rejecting into a fibre-ice store.
- **US 2026/0389468 A1**, King Fahd University, grid-connected PV/CHP/battery system for a multi-residential building (pub Dec 3; provisional Apr 15, 2024). **Same general field** as PN-8BC building energy. No tenant or owner credit from a disconnected steam riser in claim 1.

---

## 4. Close-in-time hits that are NOT similar (brief)

These came up in the topic queries but, read at title, abstract or claim level, are about something else:

- **PPA-1 (service vehicle):** installers van (US 12,789,694, Nov 10); RV lifts (Lippert, US 12,789,695, Nov 10); RV slide-out protector (US 2026/0365098); Ford tailgate workstation (US 12,798,467); two-story lifting caravan (US 2026/0383777, Dec 3). None has a lift interlock chain (drive-inhibit, stabilisers, level, people-clear, load-retention).
- **PPA-2 / PPA-3 (floating ice module, hull):** class B63B and text hits were pontoon boats, mooring, floating wind platforms and wave energy. Boeing "Hierarchical buoyant materials" (US 12,807,778, Nov 24) uses hollow microspheres, not fibre-reinforced ice or foam-glass blocks.
- **PPA-6 (multi-fab park):** JGC "Plant and method of fabricating plant" (US 2026/0357561, Nov 12) is a modular process-plant site layout. Cytiva "Cleanroom facility" (US 2026/0357606, Nov 12) is a biopharma cleanroom pass-through. Rare-gas hits were unrelated chemistry.
- **PPA-14 (GPU compatibility translator):** Intel "extending instructions supported by a processor" (US 12,801,389, Nov 17); Xilinx accelerator address translation (US 12,801,528); HPE accelerator sidecar (US 2026/0359122). None translates one accelerator platform's programs inside a sealed zone or uses tiered unlock.
- **Subsea data center:** "Control plane for subsea data center" (US 2026/0388834, Dec 3; Haase) is a sea-based mobile data center whose claims center on its own on-board power source and navigation. Not compared further. It is not like the PPA-2 ice module text.
- **Sorting noise:** many hits were unrelated colorants, polymers, medical devices and containers that matched words like "constant", "contain" or "agent". They are kept in `raw/merged.json` and were not read further.

---

## 5. Searches that returned nothing (window Nov 9 – Dec 3, 2026)

All 48 are listed with their exact query text in `SEARCH-LOG.md`. By filing:
- **PPA-1:** deployable work bay with lift interlock.
- **PPA-2:** thermosyphon in ice; ice + fibre + floating; foam-cored or concrete pontoon.
- **PPA-3:** steel sandwich panel + foam-glass hull; lightweight large-ship hull.
- **PPA-4:** data center islanding on grid stress (narrow form); data center demand response with export (narrow form).
- **PPA-5:** energy return packs from orbit.
- **PPA-6:** modular semiconductor fab; neon/xenon recovery at fabs.
- **FS-C:** multi-lane stacked bridge paths in a package.
- **FS-D:** rack-edge store and remainder recycle.
- **FS-F:** control layer dispatching to a switchable path or cooling actuator.
- **PPA-14:** vendor/native path with license unlock tiers.
- **PPA-16:** cable with magnetic strips or polarization lining.
- **PPA-18:** equal-length branching tree distribution (narrow form); sharing spare power or cooling between racks.
- **PPA-19:** airship carrying robots or modules (text form); coastal protection barrier.
- **PN-4:** ideal-diode two-way transfer; latch with release-inhibit relay.
- **PN-6:** steam-riser heat-pump retrofit; sub-atmospheric vapor heating; class F24D + steam.
- **PN-7:** flood-water heat sink in network vaults; ice store + heat pump; in-unit backflow-safe heat-pump loop; passive wall loop.
- **PN-8A:** vented stacked pipe.
- **PN-8BC:** steam-riser power with tenant credit; water tunnel with lock doors; double-connected grid backup; non-conducting apartment dividers.
- **PN-9A:** hexagonal stacked processor with coolant core; hexagonal chip + coolant; gelled-water burst buffer; sealed processor + memory + optics + coolant unit; class H01L23/473. The class query returning 0 may reflect a class-code form that the search did not match; the text queries for the same idea were run.

Also zero:
- **Public US documents filed Nov 9 – Dec 3, 2026:** 0.
- **Public US documents filed Sep 1 – Sep 30, 2026:** 0.

Searched with hits, but none read as similar beyond the general field: FS-B (intake cone / inner door), FS-E (function-placed material regions), PN-8D, PN-8E1, PN-8E2 (prism spacer: one hit, OptoFidelity "A light manipulating device", US 2026/0367388, Nov 19; screened by title only, not read). PN-4's "energy ledger" hits were blockchain and energy-accounting software.

---

## 6. Hard limit on what this search can show

- A US provisional application is **not published**. Other people's provisionals filed around Nov 23 – Dec 1, 2026 cannot appear in any public search, now or later, unless a later application that claims them publishes.
- A US nonprovisional or PCT application generally publishes **about 18 months after its earliest claimed date**, unless the applicant asked for earlier publication or for nonpublication. A nonpublication request applies to US-only filings. A filing made near the dates by someone else would normally not publish until about May–June 2028.
- So everything that "appeared" in public records around the dates (sections 3 and 4) is of one kind: **published or granted in the window, filed earlier** (filing dates here run from 2021 to Aug 2026). The second kind, "filed near the dates and already public", had **zero** documents in Patent Public Search.
- Patent Public Search covers US publications and grants only. Foreign and PCT publications in the window were not searched here (Google Patents, which carries them, ends Oct 6, 2026). Non-patent publications were not searched.
- Topic queries can miss documents that use different words. About 72,668 US documents issued in the window; only query hits were screened, and about 66 were read at abstract and claim level.

This file states which documents appeared and how their text compares with the filed text. It makes no finding about copying, and no finding about whether any document matters for the applications.
