# STEP4 — free prior-patent / patentability search log and first review pass

**As of:** Saturday, Nov 21, 2026, America/Los_Angeles.  
**Status:** Started and partly completed for public, non-secret invention families. Nothing filed, paid, or sent.  
**This is not a legal opinion.** It is a free, preliminary knockout / landscape pass only. A later professional search can still find closer art.

## How this pass was limited

- Queries used **generic technical / public-physics terms only**.
- **No claim text**, no unique coined method names as query terms, no product brand names as prior-art query terms, **no secret recipes**, and **no nuclear details** were put into any public search.
- Trade secrets and nuclear: **private-only conceptual pointer check. Zero public queries.** Private pointer file remains `04-trade-secrets/trade-secrets-private/STEP4-MASTER-INGEST-PRIVATE-POINTERS-2026-11-21.json` (14 section headings; nuclear is conceptual-and-private-pointer-only). No recipes were opened into this log.
- USPTO Patent Public Search (https://ppubs.uspto.gov/pubwebapp/) is an interactive app and was **not fully queried** this pass, same limit as the 16 Nov 2026 search. Google Patents was the working public database. Counsel or a later paid add-on should still run the same generic queries in PPUBS.
- Overlap flags mean "this public reference is close enough that it must be reviewed before claiming that element standing alone." They are **not** a finding of invalidity, infringement, or "do not file."
- Risk words: **High** = the element, standing alone, is crowded or has very close structural art. **Medium** = nearby art exists but may be distinguishable on the facts opened here. **Lower** = this pass did not find a reference that teaches the the combination as such. "Lower" does not mean "clear."

## Carry-forward from 16 Nov 2026 (not re-decided)

Source: `09-tests-and-sims/09-new-ideas/searches/PRIOR-ART-AND-TM-2026-11-16.md` (claim-group landscape for the optical package / latch / path family; queries were already generic).

Closest public overlaps already flagged there (still in force tonight):

| Public element (standalone) | Closest refs opened 16 Nov 2026 | Risk (standalone) |
|---|---|---|
| Glass interposer / glass-core optical substrate / photonic tiles on glass | US20240353614A1 (Lightmatter); US20240176070A1 (Intel); US12237871B2 (Lightmatter); US12671504B2 (Lightmatter); US11835777B2 / US20230296854A1 (Celestial AI OMIB) | **High** |
| Unequal short and long optical paths used for timing / pulse recombination | US8068743B2 (LightTime; expired, still prior art) | **High** for "two different path lengths" standing alone |
| Optical data latch as a device | US7787719B1 (Sandia; active on the record then opened) | **High** for a latch standing alone |
| Transition-only / change-triggered optical transmission | US4497068A (Eaton; expired) | **Medium** for "fire only on a transition" standing alone |
| Optically encoded signals | US5900956A (BT; expired-lifetime on that record) | Nearby; review |
| Time-bin / delay-path encoding (quantum; spec not fully opened 16 Nov) | US12019354B2 | Nearby; still not confirmed as the classical frequent-value-on-short-path |

**What that 16 Nov pass did not find (still the most important "Lower on this pass" note, not a clearance):** encoding a classical 0/1 by sending the more frequent value on the shorter, lower-loss path, especially on a processor-to-memory package lane, combined with a hold latch that gates the lane light off until the value changes, and using a latch-change count as an activity signal for power or cooling. That combination remains the main distinguish target for later claims and for the new formal figures. It is not a measured close of the leftover cards.

## New generic queries run tonight 

Each query is listed as run, with early hits and a family-level overlap flag. Links are Google Patents or the public page opened by the search.

### Q1. Optical split path / splitter-router (rows #8, #47; TwinPath family)

**Query (generic):** optical split path common symbol shorter waveguide routing; splitter/router.

**Early hits:**
- US6163637, "Chirped waveguide grating router as a splitter/router," Lucent / Zirngibl, granted 19 Dec 2000. https://www.freepatentsonline.com/6163637.html
- US8923672, "Wavelength router for a passive optical network," Alcatel Lucent. https://www.freepatentsonline.com/8923672.html
- US4575180A, "Intrawaveguide fiber optic beamsplitter/coupler." https://patents.google.com/patent/US4575180A

**Overlap flag:** **High** for public splitters, routers, and unequal-arm path lengths standing alone. **Does not, on these abstracts, teach** assigning the more frequent data value to the shorter, lower-loss path as a package data-lane encoding. Carry forward the 16 Nov distinguish on the TwinPath. Review needed before any claim to "split paths" standing alone.

### Q2. Solid on-package waveguide vs fiber for short reach (HSOLIDWG1,  / ; rows #11, short links)

**Query (generic):** optical waveguide vs fiber on-package short reach interconnect; co-packaged optics.

**Early hits:**
- WO2026069029A1, "Organic substrate for co-packaged optics" (polymer optical waveguide under a silicon chip). https://patents.google.com/patent/WO2026069029A1/en
- US20250244533, "On-board optical connection device" (waveguide between processors, no fiber cable). Public application page opened this pass.
- US20240319458, integrated circuit packages with electrical and optical connectivity; waveguides embedded in glass. Public application page opened this pass.
- EP3991204B1, "Chip-scale optical interconnect using microleds." https://patents.google.com/patent/EP3991204B1/en

**Overlap flag:** **High** for "use a solid waveguide for short / on-package reach, and fiber or another medium for longer reach" standing alone. the cookie packing, lane assignment, and clear-vs-conducting solid roles (optical waveguide vs electrical conductor) still need combination-level review. This does not move leftover path cap 1.167.

### Q3. Immersion / microchannel / hex-related rack cooling (rows #6, #12, #13, #152–#154)

**Query (generic):** immersion cooling hexagon channel cold plate rack.

**Early hits:**
- US10939581, immersion liquid cooling rack with slide-out tanks.
- US8619425B2, "Multi-fluid, two-phase immersion-cooling of electronic component(s)." https://patents.google.com/patent/US8619425B2/en (perforated plates with hexagonal openings appear in a related heat-exchanger description on the record opened).
- US7724524B1, hybrid immersion plus spot cold-plate cooling. https://patents.google.com/patent/US7724524B1/en
- CN118973218A, manifold microchannel cold plate plus an immersion tank. Public record opened this pass.

**Overlap flag:** **High** for immersion cooling, hybrid immersion, and microchannel cold plates standing alone. the gravity/aqueduct plumbing, sphere housings in a shared medium, and hex-box / container-as-rack combinations still need combination-level review.

### Q4. Store / buffer adjacent to an optical interconnect (rows #9, #147, HSTOADJ1, HMINISTO1)

**Query (generic):** near-memory buffer store adjacent optical interconnect.

**Early hits:**
- US20250094093A1, "Optics-Based Distributed Unified Memory System." https://patents.google.com/patent/US20250094093A1/en — memory packages with optical interfaces, a cache next to memory controllers, and (on the record opened) a fabric characteristic of a shorter route for one network than another.
- US10917321B2, disaggregated near / far memory. https://patents.google.com/patent/US10917321B2/en
- WO2026148119A1, optical switch with high-bandwidth optical memory used as a buffer (Xscape Photonics; publication date on the record opened: 9 July 2026). Public record opened this pass.
- US11398453B2, HBM silicon-photonic TSV architecture. https://patents.google.com/patent/US11398453B2/en

**Overlap flag:** **High-Medium** for "put a store or cache next to an optical interconnect" and for "one network takes a shorter route" standing alone. US20250094093A1 is a priority review item because it sits near both store-adjacent and shorter-route ideas. This pass did **not** confirm that it teaches the store-next-to-path plus door/feed plus mini-stores plus frequent-value-on-short-path combination. It does not close store-feed 1.198 / 1.258.

### Q5. Optical memory with photodiode / optical readout (rows #7, #46;  photodiode/telecom mix)

**Query (generic):** optical memory light based storage photodiode readout stack.

**Early hits:**
- US11367711, "Optically interfaced stacked memories" — stacked memory layers plus a bonded optical die with transceiver / photodetector / controller.
- US5262980, "Opto-electronic memory system," Philips, photodiode-array readout (1993). https://www.freepatentsonline.com/5262980.html
- US5379266, "Optical random access memory" (1995). https://www.freepatentsonline.com/5379266.html
- US3949235, holographic memory with photodiode arrays (1976). https://www.freepatentsonline.com/3949235.html

**Overlap flag:** **High** for "optical or holographic memory read out with photodiodes" standing alone. the prism-stack memory plus the specific smart readout / routing (#7, #46) still needs combination-level review. "New diodes / new telecoms" (HNEWPD1) remains a patentable-candidate only, not a device this pass invented or cleared.

### Q6. Superconducting / cryogenic package I/O (/  "super for the intakes"; row #24)

**Query (generic):** superconducting interconnect package input output cryogenic.

**Early hits:**
- US10381541B2, "Cryogenic electronic packages and methods for fabricating cryogenic electronic packages." https://patents.google.com/patent/US10381541B2/en
- US20190273197A1, "Superconducting qubit device packages." https://patents.google.com/patent/US20190273197A1/en
- US9762200, "Input/output systems and devices for use with superconducting devices."

**Overlap flag:** **High** for superconducting / cryogenic package I/O standing alone. the function-placed material rule (semiconductor at points that need speed and less heat; superconductor on intakes; lasers/angles for the rest) is a combination-level idea and still needs review. Cryogenic cooling power still counts; this does not invent watts or close the energy door.

### Q7. Rack / cabinet power feed from a wall, rear bus, or busway (HWALLFD1, row #12, #149)

**Query (generic):** rack power feed busbar from wall or rear cabinet.

**Early hits:**
- US8797718B2, "Cabinet for a power distribution system." https://patents.google.com/patent/US8797718
- US9972468B2, "Information technology racks having integrated bus plugs and related systems and busways." https://patents.google.com/patent/US9972468B2/en
- Public (non-patent) practice: OCP Open Rack vertical rear busbars.

**Overlap flag:** **High** for rear / wall busbar rack power standing alone. the door / distribution / feed-door arrangements still need combination-level review. This does not close the energy-door leftover.

### Q8. Ice-composite / pykrete-like structures (row #2, PPA-2 / NP-2)

**Query (generic):** pykrete ice composite structural module.

**Early hits:**
- US6712558, "Ice composite body and process for the construction thereof" (modular ice-composite body with insulation and refrigeration). https://www.freepatentsonline.com/6712558.html
- RU2599522C1, ice-structure erection method. https://patents.google.com/patent/RU2599522C1/en
- US8511042B2, "Methods for constructing ice structures." https://patents.google.com/patent/US8511042B2/en
- US20190318836, system for generating and maintaining a solid (pykrete-type) structure. Public application page opened this pass.

**Overlap flag:** **High-Medium** for ice / pykrete structures generally. Existing NP-2 / PPA-2 figures should be reviewed against US6712558 in particular before any later nonprovisional move on that family. Not a finding that the module drawings are unusable.

### Q9. Mixed free-space optical / radio / IR / UV links for distance (, HSPECMIX1, rows #18, #155, #156)

**Query (generic):** free space optical infrared radio ultraviolet mixed band interconnect.

**Early hits:**
- US7039265, "Open air optical channel," Intel — transmitters/receivers using laser, radio, microwave, infrared, or ultraviolet across air gaps. https://www.freepatentsonline.com/7039265.html
- US7110678, "Hybrid wireless optical and radio frequency communication link," LightPointe. https://www.freepatentsonline.com/7110678.html
- US8942562, integrated commercial RF plus free-space optical network. https://www.freepatentsonline.com/8942562.html
- US20100296820A1, "Free space optical interconnect." https://patents.google.com/patent/US20100296820A1/en
- CN113098600A, 6G "floodlight" architecture covering infrared, ultraviolet, visible, and terahertz. https://patents.google.com/patent/CN113098600A/en

**Overlap flag:** **High** for "use radio / IR / UV / free-space optical for longer distance, and a guided or wired medium for shorter distance" standing alone. That is public physics and crowded art. Mixing those bands into the cookie / lanes / new-device candidates is combination-level only and does **not** close the 3 leftover cards (same honest answer as).

### Q10. Pinhole / common-aperture laser transceiver (row #155)

**Query (generic):** pinhole aperture laser optical transceiver low energy.

**Early hits:**
- CN108574533B, common-aperture laser-communication optical transceiver based on an optical phased array. https://patents.google.com/patent/CN108574533B/en
- Nearby low-power / single-fiber bidirectional transceiver art (shield plate with a run-through hole; common-aperture Tx/Rx). Public pages opened this pass; some application numbers were not fully confirmed and are marked **not verified** pending a direct Google Patents open.

**Overlap flag:** **Medium** for common-aperture / small-aperture laser transceivers standing alone. the "pinhole lasers anywhere, least joules, maximize watt-to-bit" still needs combination-level review. Unverified application numbers will not be treated as confirmed hits.

### Q11. Towable / mobile service workshop vehicles (row #1, PPA-1 / NP-1)

**Query (generic):** tow hitch service vehicle modular workshop.

**Early hits:**
- US4516308, "Portable workshop," Urban (1985). https://www.freepatentsonline.com/4516308.html
- US4981318, "Mobile service apparatus" (1991). https://patents.justia.com/patent/4981318
- US12065005, vehicle service cart with external tow features.
- US7588278, "Trailer workshop." https://www.freepatentsonline.com/7588278.html

**Overlap flag:** **High-Medium** for towable workshops / mobile service bodies standing alone (a crowded field). Existing NP-1 / PPA-1 figures (deployable work bay, care space, interlocks, towed test body) should be reviewed against these before any later nonprovisional move on that family.

### Q12. Gravity-assisted cooling loops (row #151, HGRAVFL1)

**Query (generic):** gravity driven liquid cooling loop data center aqueduct.

**Early hits:**
- US20170049005, "Gravity assisted cooling systems for data centers," Chen. https://www.freepatentsonline.com/y2017/0049005.html
- US20130097862, IBM "Dry-cooling unit with gravity-assisted coolant flow."
- US8853872B2, "Water-based data center." https://patents.google.com/patent/US8853872B2/en
- US12219741, server rack using a passive internal return loop for two-phase fluid cooling.

**Overlap flag:** **High-Medium** for gravity-assisted or passive-return coolant loops standing alone. the aqueduct / water-wheel plus #146 plumbing plus self-contained flood/empty/seal still needs combination-level review.

### Q13. Hex / honeycomb packing of electronics (rows #152–#154)

**Query (generic):** hexagonal honeycomb electronics rack container packing.

**Early hits:**
- US2577120A, "Honeycomb structure" for arrays of electrical-device cans. https://patents.google.com/patent/US2577120A/en
- Public (non-patent) ESD honeycomb inserts for electronics containers.

**Overlap flag:** **Medium** for honeycomb / hexagonal packing standing alone. the hex-box + container-as-rack + per-component sphere housings in a shared conductive medium is a combination-level idea for review.

### Q14. Optical latch / change-only / pulsed set-reset (rows #9, #10; HoldGate / pulsed change-only laser)

**Query (generic):** optical latch hold gate pulsed change only laser memory.

**Early hits (in addition to the 16 Nov Sandia / Eaton refs):**
- US7953307, optical waveguide with bistable transmission states. 
- US8363990, optical set-reset latch.
- US7848601, "Integrated optical latch," BAE. https://www.freepatentsonline.com/7848601.html
- US4964687, "Optical latch and method of latching data using same."

**Overlap flag:** **High** for an optical latch standing alone (confirms the 16 Nov High rating). The 16 Nov "Lower on this pass" note on the hold-until-change plus frequent-value-on-short-path plus change-count-as-activity-signal combination is **not withdrawn**. It is also **not** a clearance.

## Private / nuclear track (no public queries)

- No public search terms were derived from secret recipes or from nuclear details.
- Private pointer file: `04-trade-secrets/trade-secrets-private/STEP4-MASTER-INGEST-PRIVATE-POINTERS-2026-11-21.json`.
- Nuclear (invention row #43) stays a conceptual and private pointer only. No public drawings and no public queries for that track.
- A later private-only conceptual check (same-folder, no public web) can compare those pointers against already-known public physics at a heading level. That check is not started as a public search, and it is not a filing.

## First-review summary (early, not a verdict)

1. Many **standalone** public devices in the field are crowded: glass interposers, solid on-package waveguides, immersion and microchannel cooling, rear/wall busbars, optical latches, photodiode readout of optical memory, superconducting package I/O, mixed FSO/RF/IR/UV links, ice-composite structures, towable workshops, and gravity-assisted coolant loops. Those elements, standing alone, should not be claimed as if they were new.
2. The most important **combination-level** distinguish target from the 16 Nov 2026 pass still stands after tonight's new queries: frequent-value-on-the-shorter-path plus hold-until-change lane gating (and, if kept, change-count as an activity signal). Tonight did not find a confirmed teaching of that full combination. US20250094093A1 (optics-based distributed unified memory, including a shorter-route network characteristic on the record opened) is the new closest "must-review" item next to that family and to store-adjacent memory.
3. / (photodiodes, telecom, UV/radio/IR, function-placed materials, sectioned cookie, solids for short runs) **point a direction** and **do not close** energy door 1.875 vs 2.8, path cap 1.167, or store-feed 1.198 / 1.258. Public mixed-band and waveguide art is crowded at the standalone level.
4. Existing PPA/NP drawing families (vehicle, ice module, hull, campus, orbital, fab, portable charging enclosure) already have figures. The next formal-figure work should prioritize the optical / compute / cookie combinations that this search did not find already crowded as combinations, and should avoid illustrating only public standalone structures.
5. Work still incomplete on this free pass: USPTO PPUBS interactive search; deeper read (beyond abstracts) of US20250094093A1, US6712558, US7039265, US6163637, and the 16 Nov Lightmatter/Intel/Celestial/Sandia set; public scholarly literature beyond patents; and any counsel-level claim chart. Those are the natural target of a later paid add-on, if the owner gives an explicit go after seeing this package.

## Confirmations

Nothing filed. Nothing paid. No add-on purchased. No claim text, secret recipes, or nuclear details were used as public search terms. Headlines unchanged.
