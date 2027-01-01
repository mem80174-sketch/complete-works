# PN-6 — Steam-riser-preserving heating retrofit: per-riser sub-atmospheric vapor zones fed by a heat-pump vapor generator, staged beside live legacy steam, with leak-up gate and no new return risers or radiators

**PRIVATE. DRAFT. CONTENT ONLY. NOT FILED.** Docket JX-PPA-028 (proposed). Prepared Sat Nov 28, 2026 (Pacific time). Status: DRAFT (new), content ready; drawings and assembly drawings HELD.

## Field
The invention relates to converting an existing steam-heated multi-unit building to a lower-temperature, heat-pump-supplied heating system while keeping the existing steam risers, mains and radiators in place, and to the staged conversion of the building one riser at a time.

## Background
Converting one-pipe or two-pipe steam heating to vapor or vacuum operation, and supplying steam from a heat pump, are each known and are NOT claimed alone. Public sources include vapor-vacuum conversion patents and a public forum post (Nov 2022) that suggested a partial vacuum to lower the steam temperature. This draft describes only a combination: each existing riser is made a separate sub-atmospheric zone with its own isolation valve, a leak-up test gate and vacuum check vents, a vapor generator heated by a heat-pump hot loop feeds the zone, the zone may be switched from the legacy steam main one riser at a time while the other risers stay on the main, and no return riser or radiator is added. Numerical results are from a calculation model with ASSUMED inputs and are illustrative only.

## Definitions
- **Riser**: an existing vertical steam pipe that serves radiators on several floors
- **Vapor zone**: a riser and its radiators when isolated from the steam main and fed with water vapor at a pressure below atmospheric
- **Vapor generator**: a vessel in which a hot-water loop heated by a heat pump evaporates water at the zone pressure
- **Leak-up gate**: a control step that lets a zone be fed only after a pressure-decay test of the zone passes a set rate
- **Swing connection**: a pair of valves with an interlock so that a riser is fed from the steam main or from the vapor generator but never both
- **B1a / B1b**: B1a is the whole-building mode (all risers converted together); B1b is the staged mode (one riser or one apartment stack at a time)
- **E-modes**: energy options for the heat source: E-auto (dispatch by price), E-HP (heat pump only), E-gas (existing boiler only), E-hybrid (both), E-other (district heat, biomass, waste heat); dispatch is public art and not relied on for novelty
- **DHW options**: ASSUMED optional design choices for domestic hot water, labelled as such; a heat-pump water heater add-on is public art (US 11,506,420 B2; US 12,235,019 B2)

## Brief description of the drawings (drawing production HELD until "get all ready to file")
| Item | Figure | Shows | Numerals |
|---|---|---|---|
| DI-6-1 | FIG. 1 (new) | Building section: existing risers and radiators, basement heat-pump vapor plant and existing boiler | 1400, 1402, 1404, 1408, 1410, 1442 |
| DI-6-2 | FIG. 2 (new) | Vapor plant schematic: heat pump, hot loop, generator, vacuum pump, subcooler, receiver and pump | 1404, 1406, 1408, 1412, 1420, 1422, 1410 |
| DI-6-3 | FIG. 3 (new) | Riser interface: isolation valve, swing connection, interlock, zone pressure sensor | 1428, 1424, 1426, 1414, 1400 |
| DI-6-4 | FIG. 4 (new) | Control layer: controller, setpoint table, leak-up gate, pilot-riser record, dispatch module, price and weather input | 1416, 1418, 1430, 1452, 1440, 1444 |
| DI-6-5 | FIG. 5 (new) | Apartment detail: radiator with check vent, metering valve, thermostat and optional booster fan coil | 1402, 1432, 1434, 1436, 1438 |
| DI-6-6 | FIG. 6 (new) | Staging sheet: three stages of the conversion, with risers on the main and risers on the vapor generator | 1424, 1426, 1428, 1442, 1400 |
| DI-6-7 | FIG. 7 (new) | Setpoint table graph: vapor temperature against outdoor temperature for three oversize ratios | 1418, 1416 |
| DI-6-8 | FIG. 8 (new) | Domestic hot water options (optional design choices) | 1446, 1448, 1450, 1420 |
| DI-6-9 | FIG. 9 (new) | Assembly sequence flow sheet, ten steps | 1400, 1402, 1404, 1406, 1408, 1410, 1412, 1414, 1416, 1418, 1420, 1422, 1424, 1426, 1428, 1430, 1432, 1434, 1436, 1438, 1440, 1442, 1444, 1446, 1448, 1450, 1452 |
| DI-6-A1 | Assembly drawing A-PN6-1 (HELD) | Assembly drawing of SA-2 and the plant room | 1404, 1406, 1408, 1410, 1412, 1420, 1422 |
| DI-6-A2 | Assembly drawing A-PN6-2 (HELD) | Assembly drawing of SA-3 on one riser | 1428, 1424, 1426, 1414, 1432 |

## Parts list
| Ref. | Part | Where it goes | What it does | Made of |
|---|---|---|---|---|
| 1400 | Existing steam riser | Vertical in the building, existing | To carry vapor from the foot of the riser to the radiators | Existing steel pipe, kept |
| 1402 | Existing radiator | At each apartment, existing | To give heat to the room | Existing cast iron or steel, kept |
| 1404 | Heat-pump unit | In the basement or on the roof | To lift heat from air, ground or waste heat to the hot-water loop | Air-source, water-source or ground-source heat pump |
| 1406 | Hot-water loop | Between the heat pump and the vapor generator | To carry heat into the generator | Insulated pipe with circulator |
| 1408 | Vapor generator | In the basement, at the foot of the risers | To evaporate water at the zone pressure and feed the vapor zone | Steel or stainless vessel with a coil or plate heat exchanger |
| 1410 | Vapor header | In the basement above the generator | To distribute vapor to the feet of several risers (whole-building mode) | Insulated pipe |
| 1412 | Vacuum pump | On the vapor header or a zone | To draw the zone down to the setpoint and remove air | Small rotary or diaphragm pump |
| 1414 | Zone pressure sensor | At the foot of each riser | To measure zone pressure | Absolute pressure transducer |
| 1416 | Vapor-pressure controller | In the basement | To set zone pressure from outdoor temperature and the setpoint table and run the gate | Programmable controller |
| 1418 | Setpoint table | In the controller | To give zone pressure (vapor temperature) for each outdoor temperature and radiator oversize ratio | Data table |
| 1420 | Condensate subcooler | On the condensate return | To cool the returning condensate before it enters the generator loop so the heat pump sees a low return temperature | Plate heat exchanger |
| 1422 | Condensate receiver and pump | At the foot of the risers | To collect condensate from the zone and return it to the generator | Tank with float pump |
| 1424 | Swing connection | At the foot of each riser, between the steam main and the zone | To switch a riser from the steam main to the vapor generator | Two valves on one body or two valves with a linkage |
| 1426 | Feed interlock | On the swing connection | To prevent a riser from being fed by both sources | Mechanical linkage or controller lock |
| 1428 | Riser isolation valve | At the foot of the riser | To separate the zone from the main and from other zones | Gate or ball valve rated for vacuum |
| 1430 | Leak-up gate | In the controller and at the zone | To allow feed only after a pressure-decay test of the zone passes a set rate | Controller step with the zone pressure sensor |
| 1432 | Vacuum check vent | On each radiator, in place of the air vent | To let air out and keep air from coming back | Vacuum-rated check vent |
| 1434 | Apartment metering valve | At the radiator inlet | To meter heat to the apartment and allow an apartment to be shut off | Thermostatic or electronic valve |
| 1436 | Booster fan coil | Beside an under-sized radiator (option) | To add heat output where the lower vapor temperature is too low for the radiator | Fan-coil unit on the radiator or its pipe |
| 1438 | Apartment thermostat | In the apartment | To give room demand to the controller | Wired or wireless thermostat |
| 1440 | Energy dispatch module | In the controller | To choose the heat source by price and outdoor temperature (public art; option) | Software module |
| 1442 | Existing boiler | In the basement, existing | To supply steam to the main for risers not yet converted and as a backup | Existing steam boiler, kept |
| 1444 | Price and weather input | At the controller | To give fuel price, power price and outdoor temperature | Data feed or fixed table |
| 1446 | Heat-pump water heater add-on (optional design choice) | Beside the existing domestic hot water tank | To heat domestic hot water from the heat-pump side (public art) | Add-on heat-pump water heater |
| 1448 | Domestic hot water preheat coil (optional design choice) | In the condensate return path | To preheat domestic water with condensate heat | Coil in the subcooler loop |
| 1450 | Domestic hot water tank | Existing in the building | To store domestic hot water | Existing storage tank, kept |
| 1452 | Pilot-riser test record | In the controller | To store the leak-up and heat-balance results of the first converted riser before the next riser is released | Data record |

## Sub-assemblies
- **SA-1 Existing riser and radiator set (kept)**: Existing steam riser 1400, Existing radiator 1402, Existing boiler 1442, Domestic hot water tank 1450
- **SA-2 Heat-pump vapor plant**: Heat-pump unit 1404, Hot-water loop 1406, Vapor generator 1408, Vapor header 1410, Vacuum pump 1412, Condensate subcooler 1420, Condensate receiver and pump 1422
- **SA-3 Riser interface set (per riser)**: Swing connection 1424, Feed interlock 1426, Riser isolation valve 1428, Zone pressure sensor 1414, Vacuum check vent 1432
- **SA-4 Control layer**: Vapor-pressure controller 1416, Setpoint table 1418, Leak-up gate 1430, Energy dispatch module 1440, Price and weather input 1444, Pilot-riser test record 1452
- **SA-5 Apartment set**: Apartment metering valve 1434, Booster fan coil 1436, Apartment thermostat 1438
- **SA-6 Domestic hot water options**: Heat-pump water heater add-on (optional design choice) 1446, Domestic hot water preheat coil (optional design choice) 1448

## Assembly (ordered)
1. Survey the building: count risers, list radiators per riser and rate each radiator against the vapor temperature it needs (model: about 68 C, 77 C or 91 C supply for best, middle and worst oversize), and fill the setpoint table. (parts: 1400, 1402, 1418)
2. Install the heat-pump unit, the hot-water loop, the vapor generator, the vapor header, the vacuum pump and the condensate receiver and pump in the basement; leave the existing boiler in service. (parts: 1404, 1406, 1408, 1410, 1412, 1422, 1442)
3. Fit the condensate subcooler on the return and, as options, the domestic hot water preheat coil and the heat-pump water heater add-on. (parts: 1420, 1448, 1446, 1450)
4. Fit the controller, the setpoint table, the price and weather input and, as an option, the dispatch module. (parts: 1416, 1418, 1444, 1440)
5. Pilot riser: fit the riser isolation valve, the swing connection with its interlock and the zone pressure sensor at the foot of the first riser. (parts: 1428, 1424, 1426, 1414)
6. Replace the air vent on each radiator of the pilot riser by a vacuum check vent; fit apartment metering valves and thermostats. (parts: 1432, 1434, 1438)
7. Run the leak-up gate on the pilot riser; only if it passes feed the riser from the vapor generator at the setpoint; log the result as the pilot-riser record. (parts: 1430, 1416, 1408, 1452)
8. Release the next riser only when the pilot-riser record passes; repeat the riser steps one riser at a time while the other risers stay on the steam main (staged mode); for the whole-building mode, fit all risers and feed them from the vapor header at once. (parts: 1428, 1424, 1426, 1414, 1432, 1430, 1410, 1452)
9. Where a radiator is under-sized for the lower vapor temperature, fit a booster fan coil beside it. (parts: 1436, 1402)
10. Commission: tune the zone pressures by the setpoint table over a heating season, then leave the existing boiler as backup or retire it. (parts: 1416, 1418, 1442)

## Alternative embodiments (each is an option that may be accepted or dropped)
- B1a whole-building mode and B1b staged mode (one riser, one apartment stack or one apartment at a time) are both described; B1b is the lead.
- Energy options E-auto, E-HP, E-gas, E-hybrid and E-other (public dispatch art; dependent only).
- Standalone configurations from the earlier energy memo (heat pump only, gas boiler only, hybrid, district heat, waste heat) are kept as modes.
- Domestic hot water options (optional design choices): heat-pump water heater add-on, preheat coil in the condensate return, existing tank only.
- Vapor generator as one vessel, as a cascade of vessels, or as a plate evaporator.
- Heat pump air-source, water-source or ground-source; hot-loop temperature set by the oversize ratio (model: about 68 C, 77 C or 91 C).
- Swing connection as two valves on one body, or as two valves with a linkage or a controller lock.
- Radiator booster as fan coil or as a larger radiator valve set; no radiator added in the main claims.
- Pilot riser chosen as the riser with the best-sealed and least over-sized radiators.
- Connection to the hypocaust or other low-temperature heat uses (C2+C3 and PICK-SC5; kept as modes, not in these claims).

## Illustrative model results (NOT claimed performance; ASSUMED inputs; B1 pilot test needed)

| Radiator oversize | Needed supply temp | Vapor pressure (abs) |
|---|---|---|
| best | 68.1 C | 0.29 bar |
| middle | 77.1 C | 0.42 bar |
| worst | 91.3 C | 0.74 bar |

- Radiators need ~91.3/77.1/68.1 C supply (worst/mid/best oversize) - hot for a heat pump, so COP is modest; savings range 0 (gas cheaper) to ~0.521. All configs kept: B1a whole-building, B1b staged, E-auto, E-HP, E-gas, E-hybrid, E-other.

- Heat-pump savings against gas in the model range from 0 percent (worst oversize, gas cheaper) to about 52 percent (best oversize); a hot supply lowers the heat-pump COP, so the honest case is that the retrofit pays only where the radiators are generously sized or power is cheap.

- All model inputs (COP curve, prices, radiator exponent 1.3, leak rate limits) are ASSUMED.

## Claim-by-claim free web screen (NOT a freedom-to-operate opinion or a status check)

**Overall: NEAR.** The heat-pump plus partial-vacuum concept is publicly disclosed, and vapor-vacuum conversion, per-riser control, heat-pump steam and energy dispatch are each in print. The plausibly open ground is the combination in claim 1 and claim 15 (isolated per-riser sub-atmospheric zones; heat-pump vapor generator; leak-up gate; staged beside live legacy steam by a swing connection with interlock and a pilot-riser record; no added return riser or radiator). **Obviousness risk is high; a professional search is needed before any non-provisional.**

| Claim | Verdict | Closest named art |
|---|---|---|
| 1 (B1b apparatus lead) | NEAR | US 2011/0198406 A1; US 11,131,465 B2; US 2007/0000267 A1; forum Nov 2022 |
| 2 swing connection and interlock | OPEN-ish (not found) | US 2,263,422 (zone control only) |
| 3 vacuum check vent | CROWDED | US 2011/0198406 A1; US 9,046,896 |
| 4 subcooler and receiver | NEAR | US 4,087,974; EP 2 150 750 B1 |
| 5 pressure range | CROWDED | US 11,131,465 B2 |
| 9 pilot-riser gate | OPEN-ish (not found) | none found |
| 10-12 E-modes, DHW | CROWDED | dispatch patents; US 11,506,420 B2; US 12,235,019 B2 |
| 13 B1a whole building | NEAR | US 2011/0198406 A1; US 8,702,013 B2; US 2021/0333007 A1 |
| 15 B1b method | NEAR/OPEN-ish | no found method that stages risers by a leak-up gate beside live steam |
| 20 means; 21 kit | follows 1 | as claim 1 |

**Named art (patents unless marked):**

| Id | What | Link | Verdict |
|---|---|---|---|
| US 2011/0198406 A1 | vapor-vacuum conversion of existing steam heating | https://patents.justia.com/patent/20110198406 | NEAR |
| US 8,702,013 B2 | vapor-vacuum heating with a condensing boiler | https://www.freepatentsonline.com/8702013.html | NEAR |
| US 11,131,465 B2 | vacuum steam heating, water temperature set by vacuum depth | https://exa.ai/library/legal/patent/087gd9rpg8w | NEAR |
| US 2019/0154274 A1 | vacuum steam heating system | https://patents.google.com/patent/US20190154274A1/en | NEAR |
| US 2,263,422 | per-riser zone control (Honeywell) | https://www.freepatentsonline.com/2263422.html | CROWDED |
| US 3,963,177 | thermostatic valve for one-pipe steam | https://exa.ai/library/legal/patent/6b2t99krm0b | CROWDED |
| US 9,046,896 | electromechanical radiator air venting | https://patents.justia.com/patent/9046896 | CROWDED |
| US 2021/0333007 A1 | multi-unit riser-stack heat exchangers | https://trea.com/information/hvac-system/patentapplication/f113f985-0aa2-4069-b6e2-ce7237452e8b | NEAR |
| US 2007/0000267 A1 | water-vapor heat pump that supplies steam | https://patents.justia.com/patent/20070000267 | NEAR |
| EP 2 150 750 B1 | heat pump with steam generator | https://exa.ai/library/legal/patent/jh30ny8wqjy | NEAR |
| US 4,087,974 | heat pump feeding an unfired steam boiler | https://exa.ai/library/legal/patent/2fczf46kqqc | NEAR |
| US 2008/0173723 A1 | steam-based HVAC system | https://www.patents-review.com/a/20080173723-steam-based-hvac-system.html | CROWDED |
| US 11,994,308 B2; US 4,971,136; US 2012/0248212 A1; US 2012/0029725 A1; US 11,193,691 B2 | energy dispatch by price (E-auto) | (from the  energy memo; links not re-opened this run) | CROWDED |
| US 11,506,420 B2; US 12,235,019 B2 | heat-pump water heater add-on (DHW option) | https://exa.ai/library/legal/patent/6t0d54b0mxl ; https://exa.ai/library/legal/patent/wjky2bw824j | CROWDED |
| Forum post, HeatingHelp, Nov 2022 (not a patent) | public suggestion: partial vacuum to lower steam temperature with a heat pump | https://forum.heatinghelp.com/discussion/189900/electrifying-steam-heat | PUBLIC DISCLOSURE (concept) |
| WO 2012/093310 A2; US 2020/0025394 A1; US 1,727,965 | named in the earlier claim-open screen  | not re-opened this run | CARRIED OVER, not re-verified |

## Claims (narrowed after the prior-art screen; broader reserve wording is kept in the notes, not in the claim set)
1. A heating retrofit for a building having a steam main, a first existing riser (1400) and a second existing riser, and existing radiators (1402) on the first riser, the retrofit comprising: a riser isolation valve (1428) at the foot of the first riser configured to separate the first riser from the steam main while the second riser remains on the steam main; a vapor generator (1408) heated by a hot-water loop (1406) from a heat-pump unit (1404) and connected to the first riser downstream of the riser isolation valve, configured to feed the first riser with water vapor at a pressure below atmospheric; a zone pressure sensor (1414) at the foot of the first riser; a vapor-pressure controller (1416) configured to set the pressure from an outdoor temperature using a setpoint table (1418); and a leak-up gate (1430) configured to permit the feed of the first riser from the vapor generator only after a pressure-decay test of the first riser passes a set rate; wherein the existing radiators remain in use on the first riser and no return riser and no additional radiator is added.
2. The heating retrofit of claim 1, further comprising a swing connection (1424) at the foot of the first riser with a feed interlock (1426) that prevents the first riser from being fed from the steam main and from the vapor generator at the same time.
3. The heating retrofit of claim 1, further comprising a vacuum check vent (1432) on each of the existing radiators of the first riser in place of an air vent.
4. The heating retrofit of claim 1, further comprising a condensate subcooler (1420) on a condensate return of the first riser and a condensate receiver and pump (1422), the subcooler cooling the condensate before it enters the hot-water loop.
5. The heating retrofit of claim 1, wherein the pressure is set between about 0.25 bar and about 0.75 bar absolute, corresponding to a vapor temperature of about 65 C to about 92 C (ASSUMED model range).
6. The heating retrofit of claim 1, further comprising a vacuum pump (1412) connected to the first riser and configured to draw the first riser down to the pressure set by the vapor-pressure controller.
7. The heating retrofit of claim 1, further comprising, for each apartment served by the first riser, an apartment metering valve (1434) at a radiator inlet and an apartment thermostat (1438) in communication with the vapor-pressure controller.
8. The heating retrofit of claim 1, further comprising a booster fan coil (1436) beside one of the existing radiators.
9. The heating retrofit of claim 1, further comprising an existing boiler (1442) feeding the steam main, wherein the vapor-pressure controller releases a further riser from the steam main only after a pilot-riser record (1452) of the first riser shows a passed leak-up test.
10. The heating retrofit of claim 1, further comprising an energy dispatch module (1440) and a price and weather input (1444) that choose between the heat-pump unit and the existing boiler (1442) (energy option E-auto; dispatch itself is public art and is claimed only in combination).
11. The heating retrofit of claim 1, wherein the heat source is a heat-pump unit only, an existing boiler only, a heat pump with an existing boiler, or a district-heat, biomass or waste-heat source (energy options E-HP, E-gas, E-hybrid, E-other).
12. The heating retrofit of claim 1, further comprising a domestic hot water tank (1450) and a heat-pump water heater add-on (1446) or a preheat coil (1448) in the condensate return (domestic hot water options, ASSUMED optional design choices; the heat-pump water heater add-on is public art).
13. A whole-building heating retrofit for a building having a plurality of existing risers (1400) with existing radiators (1402), the retrofit comprising: a vapor header (1410) joined to the foot of each of the risers through a riser isolation valve (1428); a vapor generator (1408) heated by a hot-water loop (1406) from a heat-pump unit (1404) and feeding the vapor header with water vapor at a pressure below atmospheric; a condensate subcooler (1420) on a condensate return, cooling the condensate before it enters the hot-water loop; a vapor-pressure controller (1416) configured to set the pressure from an outdoor temperature using a setpoint table (1418) and to run a leak-up gate (1430) on each of the risers; wherein the existing radiators remain in use and no return riser and no additional radiator is added.
14. The whole-building heating retrofit of claim 13, wherein the vapor generator comprises a plurality of vessels in cascade.
15. A method of converting a steam-heated building having a steam main fed by an existing boiler (1442) and a plurality of existing risers (1400) with existing radiators (1402), comprising: fitting a heat-pump unit (1404), a hot-water loop (1406) and a vapor generator (1408); fitting at the foot of a first riser a riser isolation valve (1428) and a swing connection (1424) with a feed interlock (1426); running a leak-up gate (1430) on the first riser and, if it passes, feeding the first riser from the vapor generator at a pressure below atmospheric set from an outdoor temperature while the other risers remain on the steam main; recording the result in a pilot-riser record (1452); and releasing a next riser only when the record passes; wherein the existing risers and radiators are kept and no return riser and no additional radiator is added.
16. The method of claim 15, further comprising replacing an air vent on each radiator of the first riser by a vacuum check vent (1432) before running the leak-up gate.
17. The method of claim 15, wherein the risers are converted one apartment stack at a time, an apartment metering valve (1434) and a thermostat (1438) being fitted in each apartment of the stack.
18. The method of claim 15, further comprising fitting a condensate subcooler (1420) and, for under-sized radiators, a booster fan coil (1436).
19. The method of claim 15, wherein, after the last riser has been converted, the existing boiler is kept as a backup or retired.
20. A heating retrofit, comprising: means for separating an existing steam riser from a steam main (1428, 1424, 1426); means for evaporating water at a pressure below atmospheric by heat from a heat pump (1408, 1406, 1404); means for setting the pressure from an outdoor temperature (1416, 1418); means for testing the riser for leaks before it is fed (1430, 1414); and means for letting air out of radiators without letting it back (1432).
21. A retrofit kit for a steam riser, comprising: a riser isolation valve (1428); a swing connection (1424) with a feed interlock (1426); a zone pressure sensor (1414); a set of vacuum check vents (1432); a vapor-pressure controller (1416) holding a setpoint table (1418) and a leak-up gate (1430); and a connection to a vapor generator (1408).

## Abstract
A steam-heated building is converted one riser at a time to heat-pump vapor heating. Each riser is isolated by a valve at its foot and fed with water vapor below atmospheric pressure from a vapor generator heated by a heat-pump loop, after a leak-up test. A swing connection with an interlock keeps other risers on the steam main until their turn. The existing risers and radiators stay and none is added.

## Coverage check (machine-made)
Parts 27; sub-assemblies 6; steps 10; drawing items 11; claims 21 (independent 5; kinds: apparatus, means, method; means-plus-function backups 1); claim elements 70, each tied to at least one numeral; parts used in a claim 27 of 27; problems found: **0**.

## Notes and open items
- PLACEMENT: a new standalone provisional (PN-6) rather than a part of PN-4, because PN-4 already carries ten independent families (restriction risk), the field is different, and one more provisional costs $65 micro. The earlier claim-open prep suggested PPA-21; this draft deviates and says why.
- B1 (steam-riser-preserving retrofit) is the PICK ("Ok I'll pick it now"). The design, the part names, the claim wording and the 4th distinguishing parts (swing connection with interlock 1424/1426, leak-up gate 1430, pilot-riser record 1452) are optional proposals, not restated by the owner one by one; counsel decides inventorship.
- The domestic hot water options and all E-modes are optional design choices the owner may select or drop; there is no standalone water heater in the files.
- Safety: low-pressure vapor and vacuum heating still needs a licensed engineer, local boiler and pressure-vessel code review and refrigerant handling by licensed staff before any real building is touched; this draft is not engineering advice.
- US only; drawings and assembly drawings HELD; nothing filed.
- RELATED FILED APPLICATIONS (cross-reference only; NO benefit is claimed, because a provisional cannot claim benefit of another provisional): 64/204,951 (PPA-2), 64/204,991 (PPA-4), 64/205,008 (PPA-5), 64/206,028 (PPA-17) are the filed texts that share the most topic words with this draft (keyword check). Most parts and all independent claims here are new matter compared with them (see filed18/FILED-18-RECHECK-). A later non-provisional or PCT filing can claim benefit of each filed provisional and of this one, within 12 months of each filing date, only for what each text describes.
- LATER WORDS: on the 55-row parts and problems sheet noted . Every distinguishing part, design choice and fourth part listed on that sheet is therefore ACCEPTED, and each remains an optional design choice, accepted by project (not reworded as the idea). INVENTORSHIP FLAG STAYS: accepting optional proposals is not the same as conceiving them; counsel decides inventorship (USPTO revised guidance of Nov 28, 2025, Fed. Reg. 2025-21457: AI is a tool; only a natural person who conceives the complete invention is an inventor).
- LATER WORDS: accepted the corrected tier ladder ("1 ok"): C < M holds in 264 of 264 modes; M < P in 239 of 264 (a size order by definition, not guaranteed performance). On the header width noted "Do what you think is best here" (decision recorded in header/HEADER-DECISION-.md). On the parts and 4th distinguishing parts requested what "restated" meant; a problem-style sheet was made (sheet/), the owner answered it on (yes to all 55 rows; see the note above).
- DECISIONS : the owner reviewed the claim-scope list (CLAIM-SCOPE-DECISIONS) and said all 19 items looked good; applied as written. Item 19 (micro-entity status) stays the certification on the PTO form. Parts lists: noted "the parts seem ok"  = a general OK.
- INVENTORSHIP FLAG FOR COUNSEL: the part names, the fourth distinguishing parts and the limitations in this draft are optional proposals. The general OK of the parts is logged, but on record not restated each one individually, and they are NOT written up as the ideas. Under the USPTO revised guidance of Nov 28, 2025 (Federal Register 2025-21457) AI is a tool and only a natural person who conceives the complete invention can be an inventor; counsel decides inventorship before any filing.
- Prior-art screen is a free web search (not an FTO opinion, not a status check; cannot see unpublished applications). Re-run it TWO DAYS before the claims are filed or finalized (instruction).
