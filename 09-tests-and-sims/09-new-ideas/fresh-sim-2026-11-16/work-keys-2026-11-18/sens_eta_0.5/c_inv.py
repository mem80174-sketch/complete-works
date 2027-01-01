# -*- coding: utf-8 -*-
"""PHASE A3 content: ALL inventions, smallest to largest, with the media slots each uses. Chip line = the 32 components K01-K32 of the space pass (imported, unchanged).
CPU package pieces (CONCEPT 26, 28, 29) and the original 6 (PPA-1..6 drafts) are listed from the draft text. No new core, qubit, or mechanism. Nuclear: pointer only, kept separate."""
import sys; sys.path.insert(0,"/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-space-2026-11-18")
import content as SP
CHIP=SP.COMP     # K01..K32 tuples (id, level, name, codes, counts, size, shape, materials, positions, sims, the)
# media slots touched by each chip component (where a medium can improve it)
CHIP_SLOTS={"K11":["TOP-TIM","SIDE-WRAP","BOND-FILL","CAVITY"],"K12":["SIDE-WRAP","CAVITY"],"K13":["CAVITY"],"K14":["TOP-TIM","SIDE-WRAP","BOND-FILL","CAVITY"],"K15":["BOND-FILL","TOP-TIM"],
"K17":["BOND-FILL","TOP-TIM"],"K18":["TOP-TIM","SIDE-WRAP"],"K19":["LOOP","MOVE"],"K20":["LOOP"],"K21":["LOOP","MOVE"],"K22":["STORE","HEATER"],"K23":["COVER"],"K24":["COVER"],"K25":["COVER","SURFACE"],
"K27":["COVER","STORE"],"K28":["LOOP"],"K29":["SURFACE","MOVE","COVER"],"K30":["COVER","SHELL"],"K31":["TOP-TIM"],"K32":["COVER","STORE"]}
CPU_PKG=[   # (level, piece, source in the words or drafts, media slots)
(0,"Single storage element on one optical lane","CONCEPT 28; the 9:48-10:04 AM 17 Nov single-lane words",[]),
(1,"Tested and sorted single tile before bonding","CONCEPT 25 item 1, claim 96",["TOP-TIM"]),
(2,"Handheld or wearable package, 1 tower","CONCEPT 28 form-factor ladder",["COVER","STORE"]),
(3,"Laptop, workstation or edge package, 1/2/4 towers","CONCEPT 28",["TOP-TIM","SIDE-WRAP","COVER","HEATER"]),
(4,"CPU package v2: processor plus towers with the later pieces (one-window-early gate, 1,080/800/300-bit widths, hybrid pump, heat-driven taller loop, flood gate, shielding)","CONCEPT 26; the 2:24 PM 17 Nov 'start a new one too'",["LOOP","MOVE","STORE","COVER"]),
(5,"Fanless all-techniques package: freed fan volume used for pump, heat-to-energy, shutter, cycler, flood gate, insulation","CONCEPT 29; claim 197; the 2:47 PM 17 Nov",["COVER","STORE","MOVE","HEATER"]),
(6,"Tray or rack package, 12 to 24 sites","CONCEPT 28",["LOOP","MOVE"]),
(7,"Campus package and vacuum or orbital enclosure","CONCEPT 28",["LOOP","SURFACE","COVER","STORE"]),
(8,"Quantum-rack control build (classical or optical side only; no qubit, no error correction, no fridge)","CONCEPT 29, 24.1 item 24",["COVER","STORE"]),
]
PPAS={
"PPA-1":dict(name="Starhitch / Lifehaven (self-propelled long-body service and care vehicle)",parts=[
 (0,"Traction battery cell and pack, 400 to 700 kWh","draft [0018] lithium-ion or iron-phosphate",["STORE","LOOP","HEATER","COVER"]),
 (1,"Stabilisers, lift, drive-inhibit latch, interlock channels","draft [0019]-[0025]",[]),
 (2,"Deployable work bay or clean care space with expandable walls, ventilated oxygen and fire compartments","draft [0019], [0032]",["COVER","HEATER","LOOP"]),
 (3,"Body 10 with cab, comms, controller","draft [0018]-[0022]",["COVER"]),
 (4,"Towed body and fleet","draft [0036]-[0038]",[])]),
"PPA-2":dict(name="Cold-Core / Warmcrete (fibre-ice module, thermosyphons, foam-cored cement pontoon)",parts=[
 (0,"Fibre-ice material PX-1: fibre 2 to 14 percent (wood pulp, sawdust, paper, basalt, aramid, nanocellulose) in fresh or sea water","draft [0017]",["SHELL","STORE"]),
 (1,"Closed-cell buoyancy cell (foam glass or polymer foam, 0.5 to 2 m)","draft [0019]",["SHELL","COVER"]),
 (2,"Passive two-phase thermosyphon (ammonia or CO2) with finned condenser","draft [0020]",["MOVE"]),
 (3,"Insulating envelope (about 200 mm PIR or foam glass), wear skin, backup chiller with brine loop","draft [0021]",["COVER","LOOP"]),
 (4,"Module 100 (about 50 x 20 x 6 m) and pontoon 200 (foam core, geopolymer or UHPC shell)","draft [0018], [0024]",["SHELL","COVER"]),
 (5,"Combined platform 300 (breakwater, pier, ice road, base)","draft [0025]",["SHELL"])]),
"PPA-3":dict(name="Lightweight hull (laser-welded sandwich panels, HSLA plate, composite, foam-glass flood limiters)",parts=[
 (0,"Steel face sheets and core, laser welds, HSLA plate","draft [0018]-[0019]",[]),
 (1,"Foam-glass blocks (cullet-made) in a retaining grid in outboard voids","draft [0021]",["COVER","SHELL"]),
 (2,"Sandwich deck or bulkhead panel; steel-cement-steel panel (UHPC core)","draft [0019], [0024]",["SHELL"]),
 (3,"Composite superstructure with fire barrier","draft [0020]",["COVER"]),
 (4,"Module of 500 to 2,000 t, pre-outfitted block","draft [0025]",[]),
 (5,"Shipyard material flow (panel factory, composite shop)","draft [0026]",[])]),
"PPA-4":dict(name="Wellspring (co-located power island and modular compute campus)",parts=[
 (0,"Battery unit (5 MWh), solid-state transformer, 800 V DC bus","draft [0015], [0017]",["STORE","COVER"]),
 (1,"Cold plate on every accelerator, sealed liquid loop at 40 to 45 C supply","draft [0019]",["LOOP"]),
 (2,"Dry cooler and small adiabatic stage; heat pump lifting 50-55 C return to about 86 C","draft [0019]-[0020]",["LOOP","MOVE"]),
 (3,"Thermal store (water tanks or shafts) and heat network","draft [0020]",["STORE"]),
 (4,"Compute block (about 50 MW, 350 racks) with power skid and cooling skid","draft [0021]",["LOOP"]),
 (5,"Power island, tie, controller, campus","draft [0014]-[0018]",[])]),
"PPA-5":dict(name="Sunreach (orbital solar compute blocks, energy return packs)",parts=[
 (0,"Solar array cell (80 to 120 W/kg), cold plate","draft [0016]-[0017]",["TOP-TIM"]),
 (1,"Pumped liquid loop to deployable two-sided radiator held edge-on to the sun","draft [0016]-[0017]",["MOVE","SURFACE","LOOP"]),
 (2,"Compute rack in vacuum","draft [0016]",["COVER","STORE"]),
 (3,"Return pack: battery, heat shield, guided landing","draft [0019]",["COVER","STORE","HEATER"]),
 (4,"Compute block 10 to 1,000 MW; optical space-to-ground link","draft [0016], [0018]",["SURFACE"])]),
"PPA-6":dict(name="Swiftforge (multi-fab park, standard shell kit, gas island, precast yard)",parts=[
 (0,"Precast element, reusable mold; cleanroom ceiling module with fan-filter unit","draft [0014]",["SHELL"]),
 (1,"Sub-fab utility skid (ultrapure water, exhaust, vacuum, chemicals), pre-tested","draft [0014]",["LOOP"]),
 (2,"Gas island: air separation, rare-gas and helium recovery, NF3 or WF6 plant","draft [0015]",["STORE","MOVE"]),
 (3,"Fab building from the standard kit; shared cooling loops and optional thermal storage","draft [0014], [0016]",["LOOP","STORE"]),
 (4,"Park with 4 to 8 pads, power island, tool-staging hall, buffer store","draft [0013], [0016]-[0017]",[])]),
}
NUCLEAR="Nuclear: kept separate (the 4:07 AM 17 Nov pointer; reactor-and-portfolio/). Not redone here. Only the existing pointer note is carried."
# ---- the 9 questions post (P1..P9f) and where this redo touches each (content tags; status stays open for the owner)
PROBLEMS_TOUCH={"1":[],"2":[],"3":[],"3b":[],"4":[],"5":["COVER","STORE","MOVE","HEATER"],"6":["COVER"],"7":[],"8":["COVER","STORE","HEATER"],"9a":["COVER"],"9b":[],"9c":[],"9d":["COVER"],"9e":[],"9f":[]}
# ---- choice candidates (optional-found; stay choices; evidence is filled in after the sims)
CHOICES_NEW=[
("MC1","Media-derived cooling classes: replace the assumed class numbers (top path, side wrap, bond fill, cavity) by values built from named media","CC HC"),
("MC2","Organic media line: plant- or animal-derived pastes, waxes, fats, esters and fibres as a named family (the 'organic' words)","ORG MA"),
("MC3","Natural-ester (plant oil) dielectric as the cavity or immersion coolant","ORG CL"),
("MC4","Liquid-metal cavity coolant moved by magnetohydrodynamic pumping (the magnet use 2), research grade","MG PU"),
("MC5","Phase-change pocket or store sized to the gating bursts (reverse mode store)","ST HR RS"),
("MC6","Regolith burial and regolith-fill cover for Moon modules","CL VOL"),
("MC7","Particle-damping powder cells and viscoelastic gel mounts for shock and seismic","MA SV"),
("MC8","Desiccant-sealed dry case rule for corrosion places","MA CL"),
("MC9","Oil-filled pressure-compensated case for deep sea","CL"),
("MC10","Heat-on-demand cold-start pack (supercooled hydrate or PCM) beside the self-heat path","HR ST"),
("MC11","Place packs (N3) now backed by a medium per place and role","CL"),
("MC12","Gap-place packs: Moon equator, Moon pole, Mars, Venus-not-a-target, corrosion, dust, deep sea, radiation, shock, cold start","CL"),
]
