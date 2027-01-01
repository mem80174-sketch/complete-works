import sys
sys.path.insert(0, "/workspace/tiers-buildchains-work")
from common import *

TAMPER_FIL = "In every hardware embodiment described in this addendum that has control electronics, the control electronics are encased in a potting compound in which a tamper detector is embedded; when opening, drilling, cutting or removal of the potting trips the detector, a key-erase circuit powered by a backup cell erases a stored key. Tamper protection is required in every stage and every tier, and is not optional."

PN3467 = [
 ("h", "ADDENDUM - THREE-STAGE BUILD CHAINS AND PRODUCT AND SCALING TIERS"),
 ("p", "[0186] This addendum sets out a three-stage build chain and product and scaling tiers for each of the four related families described in Parts I to IV. In each build chain, Stage 1 uses off-the-shelf existing equipment, Stage 2 adds intermediate upgrades and retrofits, and Stage 3 is the advanced integrated build. Each stage and each tier stays selectable, and every lower stage and tier remains available. " + TAMPER_FIL),
 ("h", "PART I - PUMPED THIN-FIN LIQUID COOLING BLOCK (RELATED TO APPLICATION NO. 64/209,221)"),
 ("p", "[0187] Three-stage build chain. Stage 1 (off-the-shelf existing equipment): a commercial cold plate or finned heat sink on the device to be cooled, a commercial pump and tubing, and a commercial fan-cooled liquid-to-air radiator. Stage 2 (intermediate upgrades and retrofits): the base plate 1200 and thin-fin field 1202 of Part I fitted into the existing loop in place of the commercial cold plate, with a selectable pump-head setting and a flat, thin or branched inlet header 1206. Stage 3 (advanced integrated build): the integrated block with the flow shroud 1204, matched inlet and outlet headers, the perforated-wall hybrid mode, and tamper-protected pump and control electronics, built as one sealed assembly and repeated across a shared loop."),
 ("p", "[0188] Product and scaling tiers. Entry Tier: one block on one device, with a low pump-head setting and a flat header, for a workstation, bench instrument or small enclosure. Mid Tier: several blocks on a shared pumped loop, with a branched header and a medium pump-head setting, for a rack or a row of power modules. Top Tier: a scaled array of blocks using the perforated-wall hybrid mode, redundant pumps and tamper-protected control electronics, for a high-density rack, power cabinet or industrial skid."),
 ("h", "PART II - IMPROVEMENT FAMILIES FOR POWER, DAMPING, THERMAL, LATCHING, POINTING, ISOLATION, POLARIZATION, RELAY, LEDGER, LIGHT-PATH, CARRIER, STRIP AND PINHOLE SUBSYSTEMS (RELATED TO APPLICATION NO. 64/209,213)"),
 ("p", "[0189] Three-stage build chain. Stage 1 (off-the-shelf existing equipment): the host subsystems as supplied, such as commercial power supplies with ordinary diode OR-ing, rubber or spring dampers, plain metal housings, screw or clip latches, and standard optical isolators, polarizers and connectors. Stage 2 (intermediate upgrades and retrofits): selected improvement families of Part II fitted to the existing host, for example ideal-diode OR-ing controllers, added damping elements, light-absorbing wall finishes, latch ladders, isolators or polarization stacking, without changing the rest of the host. Stage 3 (advanced integrated build): the improvement families designed into the host from the start, with pointing, relay, ledger, light-path, carrier, strip and pinhole features integrated and with tamper-protected control electronics."),
 ("p", "[0190] Product and scaling tiers. Entry Tier: one or two improvement families applied to a single host unit. Mid Tier: several improvement families applied across a rack, chassis or product line, with common parts and common assembly steps. Top Tier: the full set of improvement families integrated into a scaled installation, with tamper-protected control electronics on every controlled subsystem."),
 ("h", "PART III - STEAM-RISER-PRESERVING VAPOR HEATING RETROFIT (RELATED TO APPLICATION NO. 64/209,228)"),
 ("p", "[0191] Three-stage build chain. Stage 1 (off-the-shelf existing equipment): the existing one-pipe or two-pipe steam system with its existing boiler, risers 1400 and radiators 1402, with commercial thermostatic radiator valves and controls. Stage 2 (intermediate upgrades and retrofits): one or more risers converted to per-riser sub-atmospheric vapor zones fed by a heat-pump vapor generator 1404, staged beside the live legacy steam so that the rest of the building keeps operating, with the existing risers and radiators kept. Stage 3 (advanced integrated build): every riser converted to its own vapor zone, with the heat-pump vapor plant, leak-up gating and tamper-protected zone controllers integrated, and no new return risers or radiators."),
 ("p", "[0192] Product and scaling tiers. Entry Tier: one riser or one apartment line converted, for a small building or a pilot retrofit. Mid Tier: several risers of a multi-story building converted zone by zone. Top Tier: a whole building or a group of buildings converted, with a shared heat-pump vapor plant, central monitoring and tamper-protected controllers."),
 ("h", "PART IV - WATER-SIDE BUILDING RETROFITS (RELATED TO APPLICATION NO. 64/209,246)"),
 ("p", "[0193] Three-stage build chain. Stage 1 (off-the-shelf existing equipment): existing building or vault cooling with commercial chillers, dry coolers, sump pumps and flood sensors. Stage 2 (intermediate upgrades and retrofits): one water-side retrofit of Part IV added to the existing plant, such as the flood-water heat sink with protective mats in a network vault 1630, the isolated backflow-safe in-unit heat-pump loop rejecting heat into a fibre-ice store under a remainder cap, or the managed passive wall loop. Stage 3 (advanced integrated build): the water-side retrofits integrated with the building plant, with level and temperature control, interlocks and tamper-protected controllers."),
 ("p", "[0194] Product and scaling tiers. Entry Tier: one vault, one unit or one wall loop retrofitted. Mid Tier: several vaults or units of a building retrofitted on a shared control scheme. Top Tier: a building, campus or underground network with all three water-side retrofits integrated, redundant loops and tamper-protected controllers."),
]

FS_ROWS = [
 ("Part A - optical memory package, rack and cooling system (Application No. 64/205,038)",
  "commercial optical transceiver racks, fibre patch panels and rack fans or liquid loops",
  "optical memory packages and their cooling fitted into existing racks",
  "the integrated optical memory package, rack and cooling system"),
 ("Part B - intake cone, inner door and indexing release (Application No. 64/205,050)",
  "standard rack doors, ducts and manual latches",
  "the intake cone and inner door retrofitted to an existing enclosure",
  "the integrated intake cone, inner door and indexing release"),
 ("Part C - path family, loss-map placement and branching (Application No. 64/205,061)",
  "standard fibre or cable runs routed by length",
  "loss-map placement applied when rerouting existing paths",
  "the integrated branched path family placed by the loss map"),
 ("Part D - edge-length store, front buffer and local recycle (Application No. 64/205,065)",
  "commercial buffer memory and storage trays",
  "the front buffer and local recycle added to an existing store",
  "the integrated edge-length store with front buffer and local recycle"),
 ("Part E - function-placed regions, sectioned unit and functional (Application No. 64/205,075)",
  "general-purpose boards and enclosures",
  "function-placed regions arranged within an existing unit",
  "the integrated sectioned unit with function-placed regions"),
 ("Part F - control layer (Application No. 64/205,084)",
  "commercial controllers and management boards",
  "the control layer retrofitted to existing units",
  "the integrated control layer across the system"),
 ("Part G - container and rack enclosures, housings and flood, empty and seal states (Application No. 64/205,090)",
  "standard containers, racks and housings",
  "flood, empty and seal fittings added to existing enclosures",
  "the integrated container and rack enclosures with wall-and-floor racks"),
 ("Part H - contained safety system for advanced software (Application No. 64/205,101)",
  "commercial servers running software in ordinary processes or virtual machines",
  "containment, staged sealed spaces and monitoring added to existing hosts",
  "the integrated contained safety system on its host hardware"),
 ("Part J - converter, core, energy arrangement and unified cell (Application No. 64/206,028)",
  "commercial power converters, battery cabinets and cells",
  "the converter, core and energy arrangement retrofitted to an existing supply",
  "the integrated converter, core, energy arrangement and unified cell"),
 ("Part K - equal-length branching superlink (Application No. 64/206,175)",
  "standard switches and unequal-length cable or fibre links",
  "equal-length branches fitted into existing link routes",
  "the integrated equal-length branching superlink"),
 ("Part L - deployable factory and site build system (Application No. 64/209,179)",
  "conventional site construction with delivered equipment",
  "factory-built modules retrofitted onto a prepared site",
  "the integrated deployable factory and site build system"),
]

def compact_rows(rows, first_para):
    out = []
    n = first_para
    for title, s1, s2, s3 in rows:
        out.append(("p", "[%04d] %s. Stage 1 (off-the-shelf existing equipment): %s. Stage 2 (intermediate upgrades and retrofits): %s. Stage 3 (advanced integrated build): %s." % (n, title, s1, s2, s3)))
        n += 1
    return out, n

FS1519 = [
 ("h", "ADDENDUM - THREE-STAGE BUILD CHAINS AND PRODUCT AND SCALING TIERS"),
 ("p", "[0291] This addendum sets out a three-stage build chain for each of Parts A to H and J to L, which relate to Application Nos. 64/205,038, 64/205,050, 64/205,061, 64/205,065, 64/205,075, 64/205,084, 64/205,090, 64/205,101, 64/206,028, 64/206,175 and 64/209,179. In each chain, Stage 1 uses off-the-shelf existing equipment, Stage 2 adds intermediate upgrades and retrofits, and Stage 3 is the advanced integrated build. Each stage and each tier stays selectable, and every lower stage and tier remains available. " + TAMPER_FIL),
]
rows, nxt = compact_rows(FS_ROWS, 292)
FS1519 += rows
FS1519 += [
 ("p", "[%04d] Product and scaling tiers. Entry Tier: a single unit, package or enclosure of any part above, built at Stage 1 or Stage 2. Mid Tier: a rack, container or site group of such units with the Stage 2 retrofits and shared control-layer links. Top Tier: the Stage 3 integrated build scaled across racks, containers or sites, up to the deployable factory, with tamper protection fitted and tested on every control unit." % nxt),
]

PN8_ROWS = [
 ("Part A - racks, paths and host items (Application No. 64/209,401)",
  "commercial racks, tow or service vehicles and standard cable or fibre paths",
  "section parts of Part A fitted into existing racks and hosts",
  "the integrated rack, path and host arrangement of Part A"),
 ("Part B - cold-core ice modules, hulls and optical stores (Application No. 64/209,404)",
  "commercial refrigeration, insulated holds and storage enclosures",
  "cold-core modules or hull fittings retrofitted to existing structures",
  "the integrated cold-core module, hull and optical store"),
 ("Part C - cooling using space, under-ocean and deep water-filled volumes (Application No. 64/209,407)",
  "commercial chillers, cooling towers and dry coolers",
  "heat rejection to available deep or cold water added to an existing cooling plant",
  "the integrated cooling system using space, under-ocean or deep water-filled volumes"),
 ("Part D - underwater building, repair and cleanup equipment (Application No. 64/209,409)",
  "commercial work boats, pumps and remotely operated vehicles",
  "Part D equipment fitted to existing vessels and platforms",
  "the integrated underwater building, repair and cleanup system"),
 ("Part E - materials, decontamination and water-conveyance options (Application No. 64/209,410)",
  "standard construction materials, treatment plants and pipelines",
  "selected material or decontamination options applied to existing works",
  "the integrated materials, decontamination and conveyance system"),
 ("Part F, FIG. 1 family - one-way optical gate (Application No. 64/218,343)",
  "commercial optical isolators and shuttered fibre couplings",
  "the optical diode gate and lock chambers fitted to an existing link",
  "the integrated one-way optical gate with absorber well"),
 ("Part F, FIG. 2 family - cargo hull stack (Application No. 64/218,343)",
  "standard cargo hulls and barges",
  "stacking fittings added to existing hulls",
  "the integrated cargo hull stack"),
 ("Part F, FIG. 3 family - staged canal-lock ballast (Application No. 64/218,343)",
  "conventional ballast tanks and pumps",
  "staged ballast control retrofitted to existing tanks",
  "the integrated staged canal-lock ballast system"),
 ("Part F, FIG. 4 family - three-way surface rule (Application No. 64/218,343)",
  "plain single-finish surfaces",
  "the three-way surface treatment applied to existing surfaces",
  "the integrated three-way surface"),
 ("Part F, FIG. 5 family - skyhook, eddy-current and pad mount (Application No. 64/218,343)",
  "standard mechanical mounts, pads and brackets",
  "eddy-current or pad elements added to existing mounts",
  "the integrated skyhook, eddy-current and pad mount"),
 ("Part F, FIG. 6 family - keyed five-channel gating (Application No. 64/218,343)",
  "commercial controllers with password or key access",
  "keyed channel gating retrofitted to an existing controller",
  "the integrated keyed five-channel gating with tamper-protected key store"),
]
PN8 = [
 ("h", "ADDENDUM - THREE-STAGE BUILD CHAINS AND PRODUCT AND SCALING TIERS"),
 ("p", "[0200] This addendum sets out a three-stage build chain for each of Parts A to E and for the six figure families of Part F, which relate to Application Nos. 64/209,401, 64/209,404, 64/209,407, 64/209,409, 64/209,410 and 64/218,343. In each chain, Stage 1 uses off-the-shelf existing equipment, Stage 2 adds intermediate upgrades and retrofits, and Stage 3 is the advanced integrated build. Each stage and each tier stays selectable, and every lower stage and tier remains available. " + TAMPER_FIL),
]
rows, nxt = compact_rows(PN8_ROWS, 201)
PN8 += rows
PN8 += [
 ("p", "[%04d] Product and scaling tiers. Entry Tier: a single section, module, hull or gate of any part above, built at Stage 1 or Stage 2, at the lowest capacity tier that passes the stated tests. Mid Tier: a rack, vessel or site group of such units with the Stage 2 retrofits and a middle capacity tier. Top Tier: the Stage 3 integrated build at the highest capacity tier that passes the stated tests, scaled across racks, vessels or sites, with tamper protection fitted and tested on every control unit." % nxt),
]

TAMP_TAMPER = "In every tier the sensitive core is encased in potting compound and a tamper detector is embedded in or wired through that potting and connected to erase a stored key when opening, drilling, cutting or removal is detected; this potting and key-erase protection is required in every tier and is not optional."
TAMP = [
 ("h", "PRODUCT AND SCALING TIERS AND THREE-STAGE BUILD CHAIN"),
 ("p", "[0058] Three-stage build chain. Stage 1 (off-the-shelf existing equipment): the version that works today with normal existing equipment, namely a commercial two-part potting compound poured around a processor module or controller region, a commercial secure element with tamper-detect pins wired to a printed serpentine trace, a coin cell, a commercial tamper-evident label over the seams, and a commercial board-level light sensor and seam switch. Stage 2 (intermediate upgrades and retrofits): the intermediate version, with an X-ray-attenuating filler and a woven mesh or layered foil in the compound, the active driven trace, the pressure, temperature and voltage and clock sensors, a supercapacitor kept charged by the unit, cryptographic erase of the unit data, and a heat window in a frame, retrofitted to equipment already in service. Stage 3 (advanced integrated build): the advanced version, in which each module of a stacked processor, crystal unit or gel-carried computing medium is protected by its own potted core module with the traces and sensors above. Each stage stays selectable, and every lower stage remains available."),
 ("p", "[0059] Product and scaling tiers. " + TAMP_TAMPER),
 ("p", "[0060] Entry Tier: a single-module potted key-erase unit, in which one protected core 102 is enclosed in potting compound 104 carrying the tamper trace 114, with the secure element 116, the key store 122 holding the stored key 120 and the stored-energy source 124, fitted to one board, module or cable end."),
 ("p", "[0061] Mid Tier: a multi-zone commercial chassis tamper mesh, in which several protected cores in one chassis or enclosure each have their own potted core, the shell-wall loop 146 and shell 144 extend the mesh across the seams and lid joints of the chassis, and a trip in any zone erases the stored key of the affected core and is written to the event log 138."),
 ("p", "[0062] Top Tier: a full hardened enterprise or critical-infrastructure tamper-protected enclosure, in which every protected core of the computing, power, optical, cable, vehicle, floating, factory or building equipment is a potted core module, the enclosure adds the X-ray-attenuating filler 108, the layered mesh or foil, the light, pressure, seal-break, temperature and voltage and clock sensors, and redundant key-erase interlocks, so that a trip detected by any interlock erases the stored keys and the unit refuses authenticated commands until re-keyed through an authorized service step."),
 ("p", "[0063] The tiers may be combined with any stage of the build chain of [0058], and a lower tier or stage remains available as a selectable option. Scaling from the Entry Tier to the Top Tier adds protected cores, zones, sensors and redundant interlocks, and does not remove the potting or the key-erase detector from any protected core."),
]

V385 = [
 ("h", "6.17 Product and scaling tiers"),
 ("p", "[0054] The system may be supplied in product and scaling tiers. Each tier keeps the change-detection stage 12720, the frame-selection stage 12730, the perception model 12740 and the safeguard stage 12770, and in each tier the scene representation is withheld from the control layer unless all four required safeguards (privacy by design, no military use, deepfake and limited surveillance) are active. Each tier stays selectable, and every lower tier remains available."),
 ("p", "[0055] Entry Tier: a single-camera local change-gated edge unit. One camera or other source of visual input 12710 feeds a user's device 12780 or a small local computer, which runs whole-frame or per-region change detection with the refresh timer, processes only changed frames or regions locally, and applies the safeguard stage before any scene representation reaches the control layer."),
 ("p", "[0056] Mid Tier: a multi-camera local or hybrid tiled scene-store workstation. Several cameras or screen sources feed a local computer 12781 under the user's control; changed tiles are selected per region and written to the scene-representation store and the shared scene log, and remote computing resources 12782 may be used only for redacted selected frames or regions 12783 after the safeguard stage has run locally."),
 ("p", "[0057] Top Tier: a distributed multi-sensor enterprise perception cluster. Many cameras and sensors, including the radial shell and inner eyes of 6.15, feed a cluster of perception nodes that share a scene-representation store; a hardware gate, such as a controllable iris or shutter on each camera or a hardware enable on each sensor path, is held closed until the change-detection stage or the control layer wakes that sensor, and the outputs of all nodes pass through the safeguard stage and its all-active check 12775 and gate 12776 with full compliance with all four required safeguards."),
 ("p", "[0058] Three-stage build chain for the tiers. Stage 1 (off-the-shelf existing equipment): the Entry Tier built from an ordinary camera, computer or edge board and software stages, corresponding to Version A and stages C0 and C1 of 6.10 and 6.11. Stage 2 (intermediate upgrades and retrofits): the Mid Tier, adding cameras, an accelerator and the tiled scene-representation store to equipment already in use, corresponding to stages C2 and C3. Stage 3 (advanced integrated build): the Top Tier cluster with hardware sensor gating, signed firmware updates of 6.16 and, when built, the computing units of Version B and stage C4. Each stage stays selectable, and every lower stage remains available."),
]
