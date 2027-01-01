# CROSS-RUN BATCH 1 - Dec 10, 2026 (America/Los_Angeles)

Prepared, for the review. DRAFT PROPOSALS ONLY. No claim set was edited for these findings. Nothing was filed, sent or signed.

## 0. Scope
- Packets crossed: PN-9C (packet-JX-PPA-039-PN-9C, v4c, 26 claims), #382 (JX-PPA-043, v4, 32 claims), #383 (JX-PPA-041, 12 claims), #384 (JX-PPA-042, 12 claims), #386 (JX-PPA-040, v6 = v5 claims, 80 claims).
- Crossed against each other and against the 34 filed provisionals, using the filed text copies already on the box (fsb-compare-/raw, 34 files: PPA-1 to PPA-6, FS-A to FS-G, PPA-14 to PPA-19, PPA-20A to 20D, PN-3, PN-4, PN-6, PN-7, PN-8A, PN-8BC, PN-8D, PN-8E1, PN-8E2, PN-9A, PN-9B).
- Excluded from every combination: sealed items, held items (HOLD-LIST), space items (PPA-5 in full; orbit and satellite passages elsewhere), military items and passages (PPA-20A, 20B, 20C, 20D, PPA-14 and PPA-19 military mentions), nuclear passages (PPA-20A, 20B, 20C) and trade-secret items. PPA-14 and PPA-15 (software containment) had no technical overlap and were not used.
- Rule kept: every proposed claim depends on one of the own independent claims (the combination). No proposed claim covers a public setting, material or part by itself.
- Run script and outputs: cross-run-batch1-dec10/run_cross1.py and results.json. Everything marked MODELED or ASSUMED below was computed, not built or measured.

## 1. Filed citations checked (no conflict found)
- #383 cites 64/206,028 for the ride-through relation and pocket buffer: found in PPA-17 (64/206,028), "8 to 15 minutes" and "10 to 35 seconds" 2 hits, "pocket buffer" 5 hits.
- #383 cites "a battery or capacitor bank" in 64/209,179 and 64/209,236: found in PPA-19 (1 hit) and PPA-20D (1 hit). "small capacitor or battery" in 64/209,246: found in PN-7 (1 hit).
- #382 and #386 cite the work units and waste-feedstock loop of 64/209,179: PPA-19 has "work unit" or "spider" 110 hits and waste-feedstock or scrap metal 8 hits; the spider service unit of 64/209,246 (#386) is in PN-7 (9 hits).
- #386 phrase "half-pipe lanes" (flagged by the overlap scan because it also sits in the private catalog) is in filed PPA-FS-C, PPA-20B, PPA-16 and PPA-20C, so it is the filed wording, not a trade secret.
- Reference numerals do not collide between packets: PN-9C 9400-9499, #386 9500-9617, #383 9700-9799, #384 9800-9899, #382 9900-9999.

## 2. Runs (six tiers; grades listed Commercial, Military, Private)

### Run R1 - layer lock choice (the #382 lock offered to #383, #384, #386 and PN-9C layers)
MODELED: each set of parallel ribs resists only the motion component at right angles to it, all sets equally stiff; resistance in direction theta = sum of |sin(theta - set angle)|, sets evenly spaced over 180 degrees, scanned every 0.01 degree.

| Sets | Worst direction | Best direction | Mean | Worst over best | Worst per set |
|---|---|---|---|---|---|
| 1 (plain tabs or ribs one way) | 0.0 | 1.0 | 0.6366197707515358 | 0.0 | 0.0 |
| 2 at 90 degrees | 1.0 | 1.414213562373095 | 1.2732395415030715 | 0.7071067811865476 | 0.5 |
| 3 at 60 degrees (claim 2 of #382) | 1.7320508075688772 | 2.0 | 1.9098593122546073 | 0.8660254037844386 | 0.5773502691896257 |
| 4 at 45 degrees (claim 3 of #382) | 2.414213562373095 | 2.613125929752753 | 2.546479083006143 | 0.9238795325112866 | 0.6035533905932737 |

Tier scores (ASSUMED inputs): performance = worst-direction value; made parts = number of sets (one cut pass per set); bought parts = 1 (plate); cost index = made x weight + bought, with the made-part weight 3 / 2 / 1 for worst / mid / best duty (the #386 convention); speed index = made parts; tiers 4-6 = tiers 1-3 divided by 1 plus the highest U.S. net import reliance (USGS MCS 2026 as used in #386: carbon steel 13 percent, aluminum 60, titanium sponge 100; UHMW-PE no USGS figure, set to 0, ASSUMED). Grade floors (ASSUMED): Commercial any lock that resists in every direction; Military worst-direction value at least 0.5 of the best lock (general grade only, no specifics); Private at least 0.9 of the best lock.

| Tier | Commercial | Military | Private |
|---|---|---|---|
| 1 cheapest-best | 4 sets, carbon steel (0.26824595137478835) | 4 sets, carbon steel (0.26824595137478835) | 4 sets, carbon steel (0.26824595137478835) |
| 2 cheapest-fastest | 2 sets, carbon steel (0.1) | 3 sets, carbon steel (0.047619047619047616) | 4 sets, carbon steel (0.027777777777777776) |
| 3 cheapest-fastest-best | 2 sets, carbon steel (0.1) | 3 sets, carbon steel (0.08247860988423225) | 4 sets, carbon steel (0.06706148784369709) |
| 4 cheapest-best, U.S. supply | 4 sets, UHMW-PE (0.26824595137478835) | 4 sets, UHMW-PE (0.26824595137478835) | 4 sets, UHMW-PE (0.26824595137478835) |
| 5 cheapest-fastest, U.S. supply | 2 sets, UHMW-PE (0.1) | 3 sets, UHMW-PE (0.047619047619047616) | 4 sets, UHMW-PE (0.027777777777777776) |
| 6 cheapest-fastest-best, U.S. supply | 2 sets, UHMW-PE (0.1) | 3 sets, UHMW-PE (0.08247860988423225) | 4 sets, UHMW-PE (0.06706148784369709) |

Values are for mid duty; worst and best duty gave the same picks in all 36 cells. Carbon steel and UHMW-PE tie in tiers 4-6 because UHMW-PE was set to 0 import reliance (ASSUMED); with steel at 13 percent UHMW-PE leads. Reading: the 2-set lock wins the Commercial fast tiers, but #382 claim 1 needs at least 3 sets, so the 2-set lower version is covered only by the plain "interlocking ribs or tabs" claims (PN-9C 22, #383 6, #384 7). Keep it selectable (design rule on lesser versions).

### Run R2 - fast store sized for the split-cell exhaust apparatus (PN-9C claim 21 with #383 claims 1, 2 and 4)
MODELED: average load 1 kW; fast-store energy = (peak - average) x pulse length / usable share; usable share 0.75 from swinging a capacitor from full to half voltage (energy goes as voltage squared); capacitor 2.7778 / 6.25 / 9.7222 Wh/kg (#383). Ratio threshold of #383 claim 2 for a 1 hour mission at C-rate 1 / 2 / 4 per hour (ASSUMED): 1.0 / 2.0 / 4.0.

| Peak-to-average | Pulse s | Fast-store Wh | Capacitor kg (2.7778 / 6.25 / 9.7222 Wh/kg) |
|---|---|---|---|
| 2 | 1 | 0.37037037037037035 | 0.13333226667519993 / 0.059259259259259255 / 0.03809532517026705 |
| 2 | 10 | 3.7037037037037037 | 1.3333226667519993 / 0.5925925925925926 / 0.3809532517026705 |
| 2 | 60 | 22.22222222222222 | 7.999936000511996 / 3.5555555555555554 / 2.285719510216023 |
| 5 | 1 | 1.4814814814814814 | 0.5333290667007997 / 0.23703703703703702 / 0.1523813006810682 |
| 5 | 10 | 14.814814814814815 | 5.333290667007997 / 2.3703703703703702 / 1.523813006810682 |
| 5 | 60 | 88.88888888888889 | 31.999744002047983 / 14.222222222222221 / 9.142878040864092 |
| 10 | 1 | 3.3333333333333335 | 1.1999904000767994 / 0.5333333333333333 / 0.3428579265324035 |
| 10 | 10 | 33.333333333333336 | 11.999904000767994 / 5.333333333333334 / 3.428579265324035 |
| 10 | 60 | 200.0 | 71.99942400460796 / 32.0 / 20.571475591944207 |
| 100 | 1 | 36.666666666666664 | 13.199894400844792 / 5.866666666666666 / 3.771437191856438 |
| 100 | 10 | 366.6666666666667 | 131.99894400844795 / 58.66666666666667 / 37.71437191856438 |
| 100 | 60 | 2200.0 | 791.9936640506876 / 352.0 / 226.2862315113863 |

Six tiers: the parts list does not change between these rows (one capacitor bank, one selector), so tiers 1-3 pick the lightest bank that covers the pulse, the best-case capacitor (9.7222 Wh/kg), in all three grades; tiers 4-6 have no USGS figure for capacitor materials on file, so they were not ranked (leftover L5).

### Run R3 - switching channel width with the #386 shaper inside #383 and #384
Public first-order physics, as in #386 W8: flow at the same pressure goes as the gap ratio cubed; heat-transfer coefficient goes as 1 over the gap ratio; wetted area per volume goes as 1 over the gap.

| Gap ratio wide over thin | Flow ratio | h wide over thin | Area per volume thin over wide |
|---|---|---|---|
| 1.25 | 1.953125 | 0.8 | 1.25 |
| 2 | 8 | 0.5 | 2 |
| 3 | 27 | 0.3333333333333333 | 3 |
| 4 | 64 | 0.25 | 4 |
| 5 | 125 | 0.2 | 5 |

Six tiers for the shaper itself are those already run for #386 (T2 in its RUNS-DEC10.md, worst / mid / best duty): carbon steel leads worst-case tiers 1-3, UHMW-PE leads the rest; the same shaper is used here, so no new ranking was made. Grades: Commercial 1 bar fixed teeth; Military 2 bars (general grade, spare crossing, no specifics); Private 4 bars, matching the #386 table picks for worst / mid / best.

### Run R4 - water recovered from the desiccant regenerator for the #382 hull cells (#384 claim 5 with #382 claim 8)
From #384 and PN-9C (same SIM numbers in both): 40 kW host, water driven out 14.506 / 26.4665 / 35.9032 kg per hour. Per day 348.144 / 635.196 / 861.6768 kg. Per kW of host heat 0.36265 / 0.6616625 / 0.89758 kg per hour. Density of 1 kg per litre ASSUMED for litres.

### Run R5 - exact cell-wall geometry (check of figures already in the packets)
Triangular cells have 13.975352847738897 percent more wall than square cells; hexagonal cells 6.939514089790033 percent less; round cells on a hexagonal grid fill 0.9068996821171089 against 0.7853981633974483 on a square grid, 15.470053837925146 percent more. #382 and #384 print 13.975 and 6.94, and #382 and #383 print 0.9069 and 0.7854: these are rounded (see conflict C6).

## 3. Proposed new or changed claims (NOT entered in any claim set)
Each needs a supporting sentence in its own specification before use; where the support is missing it is noted.

### PN-9C (claims 1-26 now)
- **PN9C-P1 (new, after 26).** The apparatus of claim 22, wherein the ribs or tabs are raised lamellae in at least three orientation sets that cross one another at set angles, received in matching grooves of the adjacent layer, so that the layers resist sliding relative to each other in every in-plane direction.
  - From #382 claim 1. Support to add: one sentence in PN-9C citing the lamella lock of JX-PPA-043. Run R1.
- **PN9C-P2 (new).** The apparatus of claim 21, wherein the mode selector also finds a peak-to-average ratio of the load and sends the load above the average to the capacitor bank when the pulse length is below a pulse threshold and the peak-to-average ratio times the mission length in hours exceeds an allowed C-rate of the split cells.
  - From #383 claims 1 and 2. Support to add in PN-9C. Run R2.
- **PN9C-P3 (new).** The apparatus of claim 10, further comprising a condenser that condenses the water driven out of the desiccant and a tank that collects it for reuse.
  - From #384 claim 5. Support: PN-9C 6.x already gives the water driven out (14.506 / 26.4665 / 35.9032 kg per hour); add the condenser sentence. Run R4.
- **PN9C-C1 (changed claim 23, to match #386).** The apparatus of claim 9, wherein the warm-side loop comprises lanes whose channel width is set wide or thin by a shaper having a smooth zone and a notched zone, the shaper and a wall of the lanes moving relative to each other, according to a measured temperature or flow.
  - Reason: conflict C1 below. Keeps the present "movable shaper" case and adds the fixed-shaper case of #386.
- Two-version rule and build chain: present in claims (claim 17 today's hosts, claims 25-26 spider units and air crane, claim 12 tiers with lower tiers selectable). No gap.

### #382 (claims 1-32 now)
- **382-P1 (new, after 32).** The assembly of claim 9, further comprising a controller that measures the length of load pulses and sends pulses shorter than a pulse threshold to the capacitor cells and the average load to the battery cells.
  - From #383 claims 1 and 12. Support to add in 6.4. Run R2.
- **382-P2 (new).** The assembly of claim 10, wherein each layer has on its back face a cooling channel carrying water cooled by evaporation into an exhaust air stream, so that the salt liquid is cooled while it takes up water.
  - From #384 claim 11. Support to add in 6.4.
- **382-P3 (new).** The assembly of claim 8, further comprising a drying and cooling unit whose regenerator drives water out of a salt liquid and a condenser whose water is collected in the flood compartments through the filter ports.
  - From #384 claims 1 and 5. Support to add in 6.4. Run R4.
- **382-P4 (new).** The frame or housing of claim 11, being a jacket or a housing on an exhaust path of a heat-making host, the jacket collecting the host's waste heat.
  - From PN-9C claims 1 and 22, worded without the cell chemistry. Support: 6.5 uses; add one sentence.
- **382-P5 (new, Version A).** The method of claim 12, wherein the lamellae and the grooves are cut by CNC or water-jet machines in bought plate and the layers are pressed together with ordinary equipment.
  - Support: 6.10 Version A (present).
- **382-P6 (new, Version B).** The method of claim 12, wherein the forming and the pressing are done at a site by work units that carry additive heads and construction tools, the work units also assembling the layers into a stack.
  - Support: 6.10 Version B (present), work units of filed 64/209,179.
- **382-P7 (new, Version B for the material version).** The method of claim 21, wherein the additive manufacturing is done at a site by a work unit having a directed-energy metal head, and the alloy is from scrap metal collected and kept as metal by a waste-feedstock loop.
  - Support: 6.10 Version B (present). Chains to claim 19 (press-to-lock).
- **382-P8 (new, build chain).** The method of claim 19, carried out at a stage selected from: a furnace cycle on bought plate with grooved layers machined afterwards; lamellae in three or four sets machined from heat-treated plate; additive layers with preheat and scan strategy and no furnace step; microstructure-patterned zones with cells holding fill; and layers made, assembled and serviced by work units, each lower stage remaining selectable.
  - Support: 6.10 stages M0 to M4 (present).

### #383 (claims 1-12 now)
- **383-P1 (new, after 12).** The store of claim 6, wherein the interlocking tabs are raised lamellae in at least three orientation sets that cross one another at set angles, seated in matching grooves of the adjacent layer, so that the layers resist sliding in every in-plane direction.
  - From #382 claim 1. Support to add in 6.6. Run R1.
- **383-P2 (new).** The store of claim 7, wherein a wall of the coolant channels moves past a shaper having a smooth zone and a notched zone so that each channel is set wide or thin, and the controller sets more channels wide while the pair mode is selected.
  - From #386 claim 9. Support to add in 6.6. Run R3.
- **383-P3 (new).** The store of claim 7, wherein the air or coolant for the channels is cooled by a drying and evaporative cooling unit whose salt liquid is regenerated by a warm-side loop on an exhaust of a heat-making host.
  - From #384 claims 1 and 4 and PN-9C claim 10. Support to add.
- **383-P4 (new, Version A).** The store of claim 1, wherein the high-energy store is lithium-ion cells, the fast store is supercapacitors and the converter is a DC-DC converter, each of a kind available today.
  - Support: 3 and 6.3 use lithium-ion and supercapacitor figures; add a Version A sentence.
- **383-P5 (new, Version B).** The store of claim 1, carried on or serving a work unit, a hive unit or a spider service unit of the filed applications, the controller selecting the pair mode for the unit's load pulses.
  - Support MISSING: #383 has no Version B paragraph; add one from design rule that every filing has a spider-unit version (Dec 9, 2026).
- **383-P6 (new, build chain).** The store of claim 8, wherein the passive parallel, one-converter and two-converter connections are stages of a build chain, each lower stage remaining selectable.
  - Support MISSING as a build chain; add a staged paragraph.

### #384 (claims 1-12 now)
- **384-P1 (new, after 12).** The apparatus of claim 7, wherein the ribs are raised lamellae in at least three orientation sets that cross one another at set angles, seated in matching grooves of the adjacent layer, so that the layers resist sliding in every in-plane direction.
  - From #382 claim 1. Support to add in 6.6. Run R1.
- **384-P2 (new).** The apparatus of claim 7, wherein a wall of the channels moves past a shaper having a smooth zone and a notched zone so that each channel is set to a wide state for flow or a thin state for contact, and the controller sets a larger share of thin channels when the supply air is more humid.
  - From #386 claims 7 and 9. Support to add. Run R3 (thin over wide area per volume 1.25 / 2 / 3 / 4 / 5).
- **384-P3 (new).** The apparatus of claim 10, wherein the heat store is on the warm side of an exhaust lane whose split cells are kept in their conducting range by waste heat of the host.
  - From PN-9C claims 5 and 9. Support: 6.5 (exhaust lanes of JX-PPA-039) present; add the heat-store sentence.
- **384-P4 (new).** The apparatus of claim 5, wherein the tank feeds flood compartments of interlocking layers having drain and filter ports, and the water is filtered for drinking.
  - From #382 claim 8. Support: 6.5 and 6.6 present in part. Run R4.
- **384-P5 (new, Version A).** The apparatus of claim 1, wherein the salt liquid is a lithium chloride, lithium bromide, calcium chloride or magnesium chloride solution and the contactor, stores, regenerator and evaporative stage are made with equipment available today.
  - Support: 3 names those salts; add a Version A sentence.
- **384-P6 (new, Version B).** The apparatus of claim 1, carried on or serving a work unit, a hive unit or a spider service unit of the filed applications, the regenerator being heated by the unit's exhaust or stored heat.
  - Support MISSING: add a Version B paragraph.
- **384-P7 (new, build chain).** The apparatus of claim 1, built at a stage selected from: drying and evaporative cooling with a bought contactor; an internally cooled contactor; a salt chosen by the recharge-heat temperature with stored recharge; recharge by the warm-side loop of an exhaust lane with water recovery; and interlocking-layer contactors made and serviced by work units, each lower stage remaining selectable.
  - Support MISSING as a staged chain; add a staged paragraph.

### #386 (claims 1-80 now)
- **386-P1 (new, after 80).** The lane apparatus of claim 1, wherein the lane bed is made of stacked layers that lock together by raised lamellae in at least three orientation sets crossing one another at set angles, received in matching grooves, so that the layers resist sliding in every in-plane direction.
  - From #382 claim 1. Support to add in 6.9. Run R1.
- **386-P2 (new).** The cooling apparatus of claim 9, wherein the coolant channels are a warm-side loop on the cool face of a thermoelectric skin on an exhaust of a heat-making host, and the loop heats a regenerator of a salt-liquid desiccant.
  - From PN-9C claims 9 and 10 and #384 claim 4. Support to add in 6.10 or 6.11.
- **386-P3 (new).** The cooling apparatus of claim 12, wherein the computing system has a local store of battery cells and capacitor cells, and the controller sets more channels wide while the capacitor cells carry load pulses.
  - From #383 claims 1 and 11. Support to add.
- **386-P4 (new, Version A).** The lane apparatus of claim 1, wherein the frame, lane bed, drive and shaper are made and assembled with ordinary shop equipment by a normal crew.
  - Support: 6.9 and 6.12 Version A (present).
- **386-P5 (new, Version B).** The lane apparatus of claim 1, wherein the frame, the lane bed or the shaper is built, supplied, inspected or serviced at a site by work units of a size family, a hive unit or a spider service unit.
  - Support: 6.12 Version B and step 4 (present).
- **386-P6 (new, build chain).** The method of claim 17, wherein the lane apparatus is built at a step selected from a normal crew with normal parts, normal parts with added options, a mixed crew of people and work units, and work units alone, each lower step remaining selectable.
  - Support: 6.12 steps 1 to 4 (present).

## 4. Conflicts and duplicate coverage
- **C1 (wording conflict).** PN-9C claim 23 says the lane width is set "by a movable shaper"; #386 claims 1, 9 and 13 use a shaper fixed to a frame with the lanes or wall moving. Not a legal conflict, but the two specs describe opposite motions. Fix proposed: PN9C-C1.
- **C2 (duplicate).** PN-9C claims 10 and 20 (warm-side loop regenerates a salt-liquid desiccant; salt chosen by heat temperature) overlap #384 claims 4 and 2.
- **C3 (duplicate).** PN-9C claim 21 (capacitor bank and pulse-length mode selector) and claims 4 and 11 overlap #383 claims 1, 5 and 12.
- **C4 (duplicate).** PN-9C claim 22, #383 claim 6 and #384 claim 7 (layers locked by interlocking ribs or tabs) overlap #382 claims 1 and 11; #382 claim 9 overlaps #383 claim 6; #382 claim 10 overlaps #384 claim 7.
- **C5 (duplicate with filed).** #384 claim 8 (dried air to a breathable evaporative skin on computing equipment) sits beside filed PPA-17 (64/206,028), which discloses breathable expanded-polymer membranes and a hydrogel evaporative cooling layer. the earlier filing; #384 adds the dried-air supply.
- Duplicates between the provisionals are allowed now. For counsel at the non-provisional stage: either combine the families in one non-provisional claiming all the provisionals, or expect terminal disclaimers for double patenting. No claim was changed for this.
- **C6 (rounded figures).** #382 and #384 print 13.975 and 6.94 percent; #382 and #383 print 0.9069 and 0.7854. Exact values are in Run R5. A spec-only fix to the exact figures is proposed; no claim is affected.
- No conflict was found between the packets and the filed texts on facts cited (section 1), and no numeral collisions.

## 5. Two-version rule and build chain gaps
| Packet | Version A in spec | Version B (spider units) in spec | Build chain in spec | In claims |
|---|---|---|---|---|
| PN-9C | yes (today's hosts) | yes (25-26) | yes (tiers, claim 12) | yes, no gap |
| #382 | yes (6.10) | yes (6.10) | yes (M0-M4) | NO: proposed 382-P5 to P8 |
| #383 | partial (lithium-ion and supercapacitor figures) | NO | NO | NO: proposed 383-P4 to P6, spec text needed |
| #384 | partial (salts named) | NO | NO | NO: proposed 384-P5 to P7, spec text needed |
| #386 | yes (6.9, 6.12) | yes (6.12) | yes (steps 1-4) | NO: proposed 386-P4 to P6 |

## 6. Leftovers to watch (exact gaps)
- L1: Run R1 uses equal stiffness per set and perpendicular-only resistance (MODELED); no friction, no tooth shear, no layer bending. Real lock strength not computed.
- L2: R1 cost and speed weights (one cut pass per set; made weight 3 / 2 / 1) and the grade floors 0.5 and 0.9 are ASSUMED.
- L3: UHMW-PE import reliance set to 0 (ASSUMED; no USGS figure), so steel and UHMW-PE tie in R1 tiers 4-6.
- L4: R2 usable share 0.75 assumes a full-to-half voltage swing; split-cell energy per kilogram not on file, so the high-energy side of PN-9C claim 21 was not sized.
- L5: no USGS figure on file for capacitor materials; R2 tiers 4-6 not ranked.
- L6: R3 is first-order laminar physics; no turbulence, no entrance effects, no shaper wear on soft cell walls.
- L7: battery waste heat (about 35-45 degrees C) was not shown to be hot enough to regenerate a desiccant; 383-P3 therefore uses the host warm-side loop, not battery heat. Near-miss kept.
- L8: 382-P3 and 384-P4 water reuse needs a drinking-water treatment step that is named but not specified.
- L9: #383 and #384 have no Version B and no staged build chain in the spec; the proposed claims need new spec paragraphs from the words before they can be used.
- L10: the #382 material-version plates as a wear surface for the #386 shaper were considered and NOT proposed: no published figure on file ties plate microstructure to wear in this use (test direction only).
- L11: the private catalog files repeat filed wording (for example half-pipe lanes); the overlap scan counts those as hits. Keep reading such hits by hand.


## 8. Support status after the spec edits 
Spec-only edits were made (backups listed in each packet's README); no claim set was changed. Hashes are in each packet's SHA256SUMS. This section replaces the "support to add" notes in section 3 where it differs.

### 8.1 Correction to section 5
#383 and #384 already had a staged build chain (6.8, stages B0 to B4) and a Version A (stage B0, bought parts). Section 5 wrongly said NO for them. The real gap was Version B (spider units) and the steps between the versions. New section 6.8.1 in both specs gives Version A, Version B and four steps between them. PN-9C, #382 and #386 had both versions already; #382 6.10 (stages M0 to M4) and #386 6.12 (steps 1 to 4) were checked and left as they are.

### 8.2 Where each proposal is now supported
| Proposal | Support now in | Status |
|---|---|---|
| PN9C-P1 lamella lock | PN-9C 6.13 tie 3 | supported (MODELED lock values added) |
| PN9C-P2 pulse selector | PN-9C 6.13 tie 1 | supported with the ratio threshold only; the C-rate clause is NOT supported (see 8.4), claim text revised below |
| PN9C-P3 condenser and tank | PN-9C 6.13 tie 2 | supported |
| PN9C-C1 shaper wording | PN-9C 6.13 tie 4 | supported |
| 382-P1 pulse sharing | #382 6.4 | supported |
| 382-P2 cooled contactor layers | #382 6.4 | supported |
| 382-P3 recovered water in flood compartments | #382 6.4 | supported |
| 382-P4 exhaust jacket | #382 6.5 | supported |
| 382-P5 to P8 | #382 6.6, 6.10 (unchanged) | already supported |
| 383-P1 lamella lock | #383 6.6 | supported |
| 383-P2 width-switched channels | #383 6.6 | supported without the pair-mode clause; revised below |
| 383-P3 dried-air cooling | #383 6.6 | supported |
| 383-P4 Version A | #383 6.8 stage B0 and 6.8.1 | supported |
| 383-P5 Version B | #383 6.8.1 | supported as a short-range store and peak buffer of a work unit, hive unit or carrier; the spider service unit only at the vault; revised below |
| 383-P6 build chain | #383 6.4, 6.8 and 6.8.1 (B0 passive parallel, B1 one converter, B2 selector and two converters) | supported |
| 384-P1 lamella lock | #384 6.6 | supported |
| 384-P2 width-switched channels | #384 6.6 | supported without the humidity direction; revised below |
| 384-P3 heat store on an exhaust lane loop | #384 6.5 | supported |
| 384-P4 water to flood compartments | #384 6.5 | supported |
| 384-P5 Version A | #384 6.1, 6.8 stage B0 and 6.8.1 | supported |
| 384-P6 Version B | #384 6.8.1 | supported as waste heat of a factory, hive or carrier to the regenerator, and as units that print the layers; the "carried on" and spider service unit parts are NOT supported (see 8.4); revised below |
| 384-P7 build chain | #384 6.8 and 6.8.1 | supported once reworded to the stage order; revised below |
| 386-P1 layered lane bed | #386 v7 end of 6.9 | supported |
| 386-P2 exhaust loop with desiccant regenerator | #386 v7 end of 6.8 | supported |
| 386-P3 rack local store | #386 v7 end of 6.8 | supported without the channel clause; revised below |
| 386-P4 to P6 | #386 6.9, 6.12 (unchanged) | already supported |

### 8.3 Revised proposal text (replaces the earlier text of the same label; NOT entered in any claim set)
- **PN9C-P2 (revised).** The apparatus of claim 21, wherein the mode selector also finds a peak-to-average ratio of the load and sends the load above the average to the capacitor bank when the pulse length is below a pulse threshold and the peak-to-average ratio is above a ratio threshold, the split cells otherwise running alone.
- **383-P2 (revised).** The store of claim 7, wherein a wall of the coolant channels moves past a shaper having a smooth zone and a notched zone so that each channel is set wide or thin, and the controller sets the share of wide and thin channels from a sensed temperature or coolant flow.
- **383-P5 (revised).** The store of claim 1, wherein the high-energy store and the fast store are the short-range store and the peak buffer of an energy system of a work unit, a hive unit or a carrier of the filed applications, the controller selecting the pair mode for peaks of the load of that unit.
- **383-P5b (new).** The store of claim 10, wherein the hydro power store is serviced at the vault by a walking multi-leg spider service unit.
- **384-P2 (revised).** The apparatus of claim 7, wherein a wall of the channels moves past a shaper having a smooth zone and a notched zone so that each channel is set to a wide state for flow or a thin state for contact, and the controller sets the share of wide and thin channels from readings of a temperature sensor and a humidity sensor.
- **384-P6 (revised).** The apparatus of claim 1, wherein the regenerator is heated by waste heat of a factory, a hive unit or a carrier of the filed applications, the waste heat being routed to the regenerator by a control layer.
- **384-P6b (new).** The apparatus of claim 7, wherein the layers are printed or assembled at a site by work units having additive heads and construction tools.
- **384-P7 (revised).** The apparatus of claim 1, built at a stage selected from: a bought desiccant unit with a bought direct evaporative cooler; an internally cooled contactor with a two-tank stored recharge; recharge by waste heat with the salt chosen by the temperature of the source and a condenser for water recovery; a contactor of interlocking layers with an indirect dew-point stage; and a unit built into the filed systems, each lower stage remaining selectable.
- **386-P3 (revised).** The cooling apparatus of claim 12, wherein the computing system has a local energy store of battery cells and capacitor cells, short dips in the load being carried by the capacitor cells and longer ride-through by the battery cells.

### 8.4 Could not be supported (listed, not added)
- U1: any load profile (peak-to-average ratio, pulse length) of a work unit, hive unit or carrier: the filed text says only that a battery or similar buffer takes peaks and restarts, so no number is given for the pair on a unit (383-P5 kept general).
- U2: a spider service unit for anything but the vault role of 64/209,246 (PN-7): the filed text describes no other role, so no claim ties it to the desiccant unit or to the hybrid store elsewhere.
- U3: a desiccant cooling unit carried on a work unit, and the cooling load of a unit: not in the filings.
- U4: how much waste heat a hive, carrier or factory can supply to a regenerator: no figure in the filings; the 40 kW host figures are SIM inputs for exhaust-lane hosts only.
- U5: that more channels should be wide in pair mode (#383) or thin in humid air (#384): no basis in the words or filings; it remains a test direction and is out of the proposals.
- U6: an allowed C-rate for split cells (PN9C-P2 as first drafted): none on file.
- U7: battery waste heat for regenerating a desiccant (L7 above): not shown hot enough; not written into any spec.
- U8: real lock strength: the lock values are MODELED only.

### 8.5 Other notes
- The run logs RUNS-DEC10.md of #382, #383 and #384 still hold rounded figures and short quotes of the notes in their run tables. They are internal logs, not upload files, and were left as they are; say if they should be cleaned too.
- The review file CLAIM-REVIEW.pdf of #386 (not an upload) holds 4 long dashes, which shows in the combined review copy only; the specification, drawings and filing files have 0.
