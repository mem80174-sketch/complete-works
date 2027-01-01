# OLDER-ROWS-AUDIT-DEC10: older catalog rows vs the 34 filed provisionals

Private. Read-only audit, written Dec 10, 2026 (PT). Nothing was filed, sent or edited; no packet was touched. Plain hyphens only.

## Scope and method
- Rows audited: all 73 rows of GAP-LEDGER--fin33.md (67 numbered rows INV036 to INV405, and 6 unnumbered rows: CRYSTAL-HYPERLINK, CRYSTAL-MONITOR, WASTE-TO-ENERGY, PROTECTIVE-FIELD-DRESS, HYPERIDS, GRAVITY). Every GAP-LEDGER- variant in full-run- carries the same 67 numbered rows (the 6 named rows were added in the versions), so no other ledger adds rows.
- Filed text used: the 34 pdftotext copies in filed-check-/work/txt (identical to filings-vs-the-words-/work/txt). They are the local filed spec PDFs, claims included. Drawing images are not text-searched.
- Row meaning came from the master row text (INVENTIONS-MASTER.md, line ids below) and the ledger. Each row was searched by meaning and synonyms (term sets are listed for every UNFILED row), and every hit was read in context. A bare mention as a "Fits into: item #N" host label was not counted as disclosure.
- Classes: FILED = the subject is described in a filed spec (where). PARTLY FILED = some of it is, with what is missing. UNFILED = no filed text covers it. SEALED or HELD = listed by id and short name only.
- "THIN" on a FILED row means the filed text states the concept in one generic entry with no design detail. Counsel should judge whether that supports claims.
- Source ids: "master Lnnn" is the line in INVENTIONS-MASTER.md; "tNNNNu" are the message ids cited in that row; "line" is the line number the row cites. For the six unnumbered rows the ids come from UNFILED-INVENTORY-2026-12-09.md.

## Counts
| Class | Rows |
|---|---|
| FILED | 8 |
| PARTLY FILED | 19 |
| UNFILED | 15 |
| SEALED or HELD (names only) | 31 |
| Total | 73 |

Four more older rows named in the ledger as already filed were re-checked and confirmed: INV366 (PN-8BC sec 8.20), INV378 (PN-9B secs 6.1 to 6.4), INV380 (PN-9A sec 6.14), INV381 (PN-9A sec 6.9). They are not in the 73 above.

Duplicate flags: batch-1 rows are INV379 (PN-9C), INV382, INV383, INV384, INV386. Rows that match an item in UNFILED-INVENTORY-2026-12-09.md carry its number in the Flags column.

## FILED (8)
| Row | Short name | Where filed | Source ids |
|---|---|---|---|
| INV119 | Recapture rule: gather and stack small unused returns | PPA-17 title and sec 10.1 (small returns gathered and stacked, losses count), sec 9.6; PPA-18 sec 6.3 follower | master L149;, |
| INV186 | Better SerDes / DAC / ADC (need and direction) | PPA-17 sec 1 and its multi-lane converter body (serialize, deserialize, D-to-A, A-to-D); PN-8D sec 8.36 | master L216;, |
| INV193 | New fiber / cable paths (need and direction) | PPA-16 (whole spec: chambered energy and signal cable paths); PN-8D sec 8.38; PN-8A sec 8.35 (spectrum analyzer on a fiber or cable path) | master L223;, |
| INV195 | ADC analog weak link: better analog or ADC minus analog | PN-8D secs 8.40, 8.42, 8.44; PPA-17 converter body | master L225;, |
| INV290 | Surroundings mesh with opt-in outside help (civilian side) | PPA-18 sec 6.6 (also 6.7, 6.8). The sealed defense and offensive sides are not in the spec, by design | master L2521;, |
| INV295 | Food security and self-sufficient farms | THIN: PN-8A sec 9 entry 4810 (the concept words as an adopted pick); PN-8BC sec 9 entry 5801 and the food/heat farm plus digester greenhouse combo (PN-8BC and PN-8E1 sec 9); PPA-19 food-security rider on the factory and agriculture work heads (sec 4) | master L2531;, |
| INV390 | Gyro stabilization, general | THIN: PN-8BC sec 9 entry 5869 (gyroscope, stays upright or helps wobble, any host). No gyro design is described | master L2643;, |
| INV396 | The fuels, batteries and energy conversion (index row) | PPA-19 sec 10 (fuel and power assignment, fuel-cell and turbine hybrid); PPA-17 sec 10.11; PN-8D sec 8.52 (denser batteries and fuel cells) | master L2649;, |

## PARTLY FILED (19)
| Row | Short name | Filed so far | Missing | Flags | Source ids |
|---|---|---|---|---|---|
| CRYSTAL-HYPERLINK | Crystal hyperlink (crystal unit in the wrap-rack) | PN-9A (single crystal unit, secs 6.1 to 6.4, 6.8, superunit of crystals FIG. 12); PN-8A sec 8.2 (whole-rack wrap); PPA-16 | Stacked or reversed crystals bridged piece to piece, magnetized crystal edges for movement, one big crystal, crystals per part (HBM, GPU, CPU) in the wrap-rack, gel cooling on the stacks, and the light orb inside | inventory #3 and #5; the filing title rule: the name is not for a title | (names it), -,; inventory #3 and #5 |
| GRAVITY | Gravity for maneuvering, bouncing and power | PN-8D sec 8.32 (gravity / aqueduct / water-wheel circulation for plumbing and self-heal loops) | Gravity for maneuvering, bouncing and power across the other items | inventory #20 | inventory #20 |
| INV036 | CPU plus core, and qubits | PPA-17 sec 1 (light-decoded hybrid processor core) and sec 8.10 (hypervisor, virtual cores); PN-8D sec 8.39 (core used in SerDes, DAC, ADC) | Qubit side: no qubit design is named in any filed spec. The earlier parent pass lists this row inside held PN-8H | also in held PN-8H bundle | master L66;, |
| INV044 | Tiers for selling, renting, licensing, contracting | PPA-14 (packages may be sold, rented or licensed; swap payment); PN-8BC sec 9 entry 5834 (C M P tiers and license options); PN-4 license-chain modes addendum; C/M/P tiers throughout PN-8x and PN-9A | The full commercial ladder from components to full equipment (selling, renting, contracting terms). This is commercial and kept out of provisionals by design rule | | master L74;, |
| INV049 | Tiny BA seed that uses heat for power and speed | PN-8BC sec 9 entry 5823 carries the words as a light-source option (besides laser: gas or other emitter) | The BA-seed-funds-power idea itself has no design text (the row says it is not adopted as a result) | | master L79;, |
| INV122 | Redesign the materials themselves (soft or hard, conductive or not, heat-resistant) | PN-8D sec 8.27 names it as parent of the stretch/breathe addition; PPA-16 sec 8.10 (materials floor to ceiling) | Its own section: the property sweep (softer/harder, conductive/anti-conductive, heat-resistant, power-efficient, graded or switchable) | | master L152;, |
| INV124 | Apply-all rule for materials redesign and stretch/breathe | PN-8D sec 8.27 (stretch/breathe applied as materials and, with #124, as design methods) | The apply-all rule across all tracks as its own text | | master L154;, |
| INV181 | Use the stuff to make electronics last longer, less fragile, faster | Carried in practice by PPA-17 and PN-8D secs 8.36 to 8.42 | No section states the longevity / less-fragile / throughput combine-and-apply goal as such (direction row, not a mechanism) | | master L211;, |
| INV317 | See-through, low-heat craft and adaptive skins (civilian side) | Flameless propulsion pieces: PPA-19 sec 10 and sec 16 (small flying work units), PPA-17 fuel-cell/turbine | See-through panels, canopies, floors, small see-through drones; camera-plus-display adaptive skins; prism or periscope blind-spot routing. The military masking side is sealed and excluded | military masking side sealed (name only) | master L2553;, |
| INV357 | Backward-compatible tiers above C, both ways | 'Every lesser tier stays a selectable option' appears throughout PN-8x and PN-9A; PN-8BC sec 9 entry 5834 | Step-up from C or M to higher tiers and the discount-both-ways catalog rule (commercial) | | master L2610; line 10035 |
| INV373 | Combo of old and new, fewer parts, quick setups (Roman heating) | PN-7 (hypocaust wall loop, warm rises, cool sinks; claims 21 to 28 area) | The stated difference (nobody combines old and new; fewer moving parts; quick setups). It is a novelty argument, not a spec subject | | master L2626; line 10241 |
| INV379 | Heat-activated split cells | PPA-17 sec 10.1 waste-heat cascade (thermoelectric harvest named as known) | Waste heat switching a material on to make or release energy, split cells on the exhaust of heat-making hosts, thermoelectric skin, reverse direction | BATCH-1 PN-9C (JX-PPA-039); inventory #12; whole packet held for counsel by the words | master L2632;, |
| INV383 | Battery plus capacitor hybrid store | PPA-19 sec 10 (battery or capacitor bank as store options); PPA-17 sec 10.11 (battery vs supercapacitor ride-through); PPA-20D | The paired hybrid store itself (side by side or blended in one cell, tested per role) | BATCH-1 #383; inventory #15 | master L2636;, |
| INV386 | Self-refilling, self-reshaping wide-and-thin lanes (fixed shaper) | PN-8A sec 8.21 (reversed lane width, wide before gate and thin fast after, lane counts and widths); PPA-FS-C (lanes sized narrow, mid, wide) | Fixed shaper that switches channel width; self-refilling and self-leveling lanes; the sand or granular test medium; the rest of JX-PPA-040 | BATCH-1 #386 (JX-PPA-040); inventory #13 | master L2639;, |
| INV388 | Mouths and feeding parts, whale tongue and mouth braille | All-species tongue rule: PN-8E1 sec 9 entry 5968 | Mouths and feeding structures, microorganisms, whale tongue and mouth braille | all-species rule family with 387 and 389 | master L2641;, |
| INV389 | All anatomy of all things (every part, all species) | PN-8A sec 8.16 (hearts, bladder, intestines, eyes, animals and insects); PN-8E1 sec 9 entry 5968 (tongue) | Every other part and species named: ears and hearing, nose, fingers, hands, skin, mouths, the rest | all-species rule family with 387 and 388 | master L2642;, |
| INV391 | Sea-wave counter, split, weaken for ships and boats | Shore and tsunami side: PN-8D sec 8.50, PN-8E1 sec 9 entry 4912 (counter wave), PPA-19 secs 11 and 12 (drag array, surge gates) | Vessel-borne wave handling (ship or boat counters, splits or weakens waves; hull shapes) | inventory #21 ship family | master L2644;, |
| INV392 | Inner-gyro shape within a scalable ship | Gyro as a generic mode only (PN-8BC sec 9 entry 5869); PPA-3 covers floating-structure hulls, not ships | Shape-within-ship design, scaling for boats, pairing with mags, fields, ion, polar, coatings | inventory #21 ship family | master L2645;, |
| WASTE-TO-ENERGY | Waste-to-energy all-in-one, hubs and mobile units | PPA-19 sec 14 (waste-feedstock loop: refuse collection, digester module, fuel synthesis); PN-8BC sec 8.15 (spider cleanup to biodiesel, fertilizer, compounds); PN-8E2 sec 9 entry 6047 (tires: collection, shred, pyrolysis) | Toilet waste and trash to power or fuel at stationary hubs and mobile conversion units as an all-in-one | inventory #14 |,; inventory #14 |

## UNFILED (15)
| Row | Short name | Terms tried | Note | Flags | Source ids |
|---|---|---|---|---|---|
| CRYSTAL-MONITOR | Crystal monitor / screen for the PC form | crystal screen, monitor, display (only a generic better-screens entry in PN-8A sec 8.40) | | inventory #4 | inventory #4 |
| HYPERIDS | Hyperids (reconfigurable compute substance in a shaped container) | hyperid, compute fluid, computing gel, helix/helical, shaped container (0 relevant; only the generic new-superfluid entry PN-8BC sec 8.2) | | inventory #1; GEM (inventory #2) is not a ledger row | -, -, -; inventory #1 |
| INV045 | Company and product names | wardlyte, aarkion (0 files) | Business record. Names are kept out of specs by design | | master L75; |
| INV120 | Standing ingest rule (log everything into step 4) | n/a | Process rule, not an invention. Nothing to file | | master L150;, |
| INV325 | In-situ hunger model (interactive 3D) | hunger model, 3D model, interactive 3D (no match beyond one unrelated splitbay note) | Policy model. Ledger notes patent eligibility doubtful (counsel) and the public share dates from Aug 26 2026 | | master L2561; |
| INV326 | Solvency, national debt solver model (interactive 3D) | national debt, solvency, debt solver (0 files) | Policy model. Same eligibility and public-share notes as 325 | | master L2562; |
| INV382 | Meteorite-style interlocking microstructure | meteorit, widmanst, kamacite, taenite, interlocking plate/band/microstructure (0 relevant; 'interlock' hits are vehicle and lock parts) | | BATCH-1 #382 (packet-382-interlocking-layers); inventory #19 | master L2635;, |
| INV384 | Liquid-salt drying plus evaporative cooling, overnight recharge | desiccant, liquid salt, dehumidif, lithium chloride, re-concentrate, moisture/humid (only background mentions of evaporative cooling as known art) | | BATCH-1 #384 (packet-384-desiccant-cooling); inventory #16 | master L2637;, |
| INV385 | AI that directly sees and watches video | video, visual perception, multimodal, vision model (only night-vision goggle solar cells, unrelated) | | inventory #28; selected to wait for a lawyer (draft ppa-385-vision-draft) | master L2638;, |
| INV387 | Ears and hearing, all species | ear, ears, hearing, cochlea, eardrum, acoustic, sonar, echolocation (no ear or hearing subject; the sonar/radar hits are PPA-18 mapping) | | all-species rule family with 388 and 389 | master L2640;, |
| INV393 | Sea-salt conversion and storage device for ships and boats | sea salt (0 files), salt battery/store (only sodium-ion store chemistry), brine (desal outfalls only) | | inventory #21 ship family | master L2646;, |
| INV394 | Submarine-ship hybrid to shelter the storm | submarine, submersible, subsurface, rogue wave, shelter the storm (hits are vault transformers and tsunami barrier, not a vessel) | | inventory #21 ship family | master L2647;, |
| INV395 | Outside and inside shape tests (engine shapes) | engine, nozzle, bell, hex shaft, combustion chamber, thrust (0 design hits) | | inventory #22; rocket host, so counsel export review is likely (the held PN-8H bundle lists the rocket row 058) | master L2648;, |
| INV397 | Standing rules for every later run | n/a | Process rules, not an invention. Nothing to file | | master L2650;, |
| INV398 | The engine as one entry (whole unit, bell included) | engine, bell, nozzle, hex shaft (0 design hits; 'engine' hits are vehicle or fuel text) | | inventory #22; same export-review note as 395 | master L2651;, |

## SEALED or HELD (31): id and short name only
The last column is only a pointer to where a filed spec already mentions the name, with no content. "None found" means no filed text matched.
| Row | Short name | Filed-text pointer | Master line |
|---|---|---|---|
| INV041 | Syldrun: name record | none | L71 |
| INV058 | Rocket-engine / nozzle concept (rocket host) | cone intake only (PPA-FS-B); in held PN-8H bundle | L88 |
| INV089 | Syldrun: AI hand-off record | PPA-15 sec 5.29 | L119 |
| INV090 | Syldrun: cards-and-solve pattern | PN-8BC sec 9 entry 5824; PPA-15 | L120 |
| INV109 | Syldrun: purpose record | PPA-14; PN-8E1 sec 9 | L139 |
| INV128 | Syldrun: marked list | PPA-15 sec 5.34 | L158 |
| INV129 | Syldrun: decompose and rebuild | PPA-15 sec 5.34 | L159 |
| INV133 | Syldrun: false-world layer | PPA-15 sec 5.36 | L163 |
| INV134 | Syldrun: stamp layer | PPA-15 sec 5.37 | L164 |
| INV141 | Syldrun: retrieval bubbles | PPA-15 sec 5.38 | L171 |
| INV142 | Syldrun: re-entry link | PPA-15 sec 5.38 | L172 |
| INV143 | Syldrun: clone bubbles | PPA-15 sec 5.38 | L173 |
| INV144 | Syldrun: deterrence layer | PPA-15 secs 5.38, 5.41 | L174 |
| INV255 | Syldrun: owner-only stop | PPA-15 sec 5.42 | L285 |
| INV294 | Fusion energy and plasma propulsion (nuclear, sealed) | none found | L2525 |
| INV318 | Spider space version (space host) | none found; in held PN-8H bundle | L2554 |
| INV320 | Cat 5 hurricane stoppers (missile and space delivery) | related storm-hardening picks in PN-8E1 4916 and PN-8E2 6107 only | L2556 |
| INV322 | HelioMesh | none found; in held PN-8H bundle | L2558 |
| INV323 | HelioMesh far-future tier | none found; in held PN-8H bundle | L2559 |
| INV327 | Syldrun: baits | PPA-17 control layer; PPA-15 sec 5.15 | L2563 |
| INV328 | Syldrun: space-unit options | none found | L2581 |
| INV329 | Creature-form combos with fast deployment (weapons-style) | none found | L2582 |
| INV341 | Trapped-ion row (ion trapping) | none found | L2594 |
| INV354 | Factory-built unit launched, deploy and return (space host) | none found; in held PN-8H bundle | L2607 |
| INV365 | Space spider units remain on orbit | none found; in held PN-8H bundle | L2618 |
| INV369 | Ground hub for HelioMesh power | none found; in held PN-8H bundle | L2622 |
| INV370 | Ground site plus space parts completed in orbit | none found; in held PN-8H bundle | L2623 |
| INV372 | Stated difference for the ground hub | none found | L2625 |
| INV375 | HelioMesh on-board communications | none found; in held PN-8H bundle | L2628 |
| INV405 | Civilian twins set PN-5A to PN-5D (counsel export check first) | none (unfiled drafts); inventory #32 | L2658 |
| PROTECTIVE-FIELD-DRESS | Protective field dress (blast and fragment side) | armor mentions only; inventory #30 | see inventory |

## Suggested filing families (UNFILED and PARTLY FILED rows only)
- **F1 Crystal and fluid compute extension (builds on filed PN-9A)**: CRYSTAL-HYPERLINK, CRYSTAL-MONITOR, HYPERIDS (GEM and the light orb sit in the inventory, not in the ledger). Biggest value, one family. Hyperids and GEM need the open inputs first. GEM's stun side stays sealed.
- **F2 Heat, energy and cooling stores**: INV379 (PN-9C, held for counsel), INV383, INV384, WASTE-TO-ENERGY, GRAVITY, INV049. INV379, 383, 384 are batch-1. WASTE-TO-ENERGY extends filed PPA-19 sec 14.
- **F3 Materials**: INV382, INV122, INV124. INV382 is batch-1. 122 and 124 only need their own text; PN-8D sec 8.27 already points at them.
- **F4 Lanes and channels**: INV386. Batch-1 (JX-PPA-040). PN-8A sec 8.21 is the only filed hook.
- **F5 Ship and boat family**: INV391, INV392, INV393, INV394 (INV390 gyro is already a thin filed entry). One family. Hull and gyro hooks exist in PPA-3 and PN-8BC; the vessel designs are new.
- **F6 Rocket engine shapes**: INV395, INV398. Rocket host, so likely export review. The held PN-8H bundle already lists the rocket row INV058. Ask counsel before building.
- **F7 All-species sensing and anatomy**: INV387, INV388, INV389. Small family. PN-8A sec 8.16 and PN-8E1 entry 5968 are the filed hooks.
- **F8 Civilian transparent craft and adaptive skins**: INV317. Propulsion half is filed in PPA-19. Military masking is sealed and stays out.
- **F9 Software: AI vision**: INV385. Draft exists; selected to wait for a lawyer.
- **F10 Electronics qubit side**: INV036 (qubit part), INV181. Qubit side sits in held PN-8H. INV181 needs no filing if PN-8D secs 8.36 to 8.42 are judged enough.
- **No filing, by the rules or by nature**: INV044, INV357 (commercial tiers and licensing), INV045 (names), INV120 and INV397 (process rules), INV373 (novelty argument for filed PN-7), INV325 and INV326 (policy models, eligibility doubtful). Keep in licensing or business files, not provisionals.

## Things worth knowing
- Many Syldrun-named rows are already described in filed PPA-15 (secs 5.29 to 5.43), and some Syldrun mentions appear in PN-8A, PN-8D, PN-8E1 and PN-8E2. They are listed above by name only.
- INV058 and INV036 appear in the earlier parent-pass bundle list for held PN-8H, so their unfiled parts are not file-ready until counsel's review.
- The filed PN-8x and PN-9A texts quote the informal notes word for word. That cannot be amended in a filed provisional (37 CFR 1.53(c)), but later filings should paraphrase.
- This audit reads text only. "UNFILED" means none of the terms and synonyms listed matched in the 34 specs; counsel should confirm borderline rows.
