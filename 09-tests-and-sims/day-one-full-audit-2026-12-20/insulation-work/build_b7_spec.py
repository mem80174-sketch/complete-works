import os
os.umask(0o077)
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import letter
from xml.sax.saxutils import escape

OUT = "b7-spec-new.pdf"
E = escape
title = ParagraphStyle("t", fontName="Helvetica-Bold", fontSize=12.0, leading=15.0, alignment=TA_LEFT)
h1 = ParagraphStyle("h1", fontName="Helvetica-Bold", fontSize=10.5, leading=13.5, spaceBefore=9, spaceAfter=3)
h2 = ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=9.5, leading=12.0, spaceBefore=5, spaceAfter=2)
body = ParagraphStyle("b", fontName="Helvetica", fontSize=9.0, leading=12.0, spaceAfter=4.0, alignment=TA_LEFT)
quote = ParagraphStyle("q", fontName="Helvetica", fontSize=9.0, leading=12.0, leftIndent=10, rightIndent=6, spaceAfter=4.0)
item = ParagraphStyle("i", fontName="Helvetica", fontSize=9.0, leading=12.0, leftIndent=12, spaceAfter=0.5)

story = []
def P(t, st=body): story.append(Paragraph(E(t), st))

P("PEACEFUL NUCLEAR CONTAINMENT AND PASSIVE SAFETY BARRIER", title)
P("ARCHITECTURE", title)

P("1. CROSS-REFERENCE AND STANDALONE MODULAR ORGANIZATION", h1)
P("[0001] A strictly civilian energy-only small modular micro-thermal containment and passive decay-heat rejection architecture is disclosed. A sealed primary thermal core vessel resides inside concentric multi-barrier dry containment shells embedded within an earth-sheltered thermal sink. Passive natural-convection thermosiphon loops reject more than 100 percent of shutdown decay thermal load to the surrounding earth-sheltered sink without external AC power or operator intervention. Redundant multi-path cooling networks, energy-degradation cleaner follower stages, conceptual personnel-isolated shielded antimatter-assisted removal options, fail-safe supervisory control and tamper-resistant safety interlocks, an underground sealed waste vault with extraction to storage or a co-located waste-to-energy factory hub, and a deep-space disposal transfer interface are integrated in standalone modular form. Downstream thermal exchangers couple clean process heat to electrical generation below Carnot limits, earth-sheltered compute facilities, hybrid energy stores, and desalination flex loads. Safety interlock controllers are potted with continuous tamper detection and immediate key erasure.")
P("[0001A] Modular-interface insulation. Separate civilian thermal-management and cooling systems, separate civilian safety-control architectures, and separate civilian launch and propulsion transfer systems are referenced in this disclosure strictly at standardized modular interface ports, so that all separate civilian filings remain completely insulated from this disclosure. Redundant multi-path cooling connects to any separate external civilian heat-rejection or cooling loop strictly through a standardized modular external cooling interface port. Fail-safe supervisory control and tamper-resistant safety interlocks connect to any separate civilian safety-control architecture strictly through a standardized modular safety-interlock and control interface port. Optional deep-space canister transfer connects to any separate civilian launch or propulsion transfer system strictly through a standardized modular flight-canister transfer interface port. No separate civilian cooling recipe, safety-control architecture, or launch or propulsion transfer design is disclosed or incorporated, and this disclosure claims no priority to any such separate civilian filing.")

P("2. BRIEF DESCRIPTION OF THE DRAWINGS", h1)
P("- FIG. 1 is a structural and functional diagram of Small Modular Civilian Energy-Only Micro-Thermal Multi-Barrier Containment and Passive Decay-Heat Rejection Architecture.", item)
P("- FIG. 2 is a structural and functional diagram of Selectable Tier C / M / P Containment, Cooling, Siting, And Thermal Load Architecture.", item)
P("- FIG. 3 is a structural and functional diagram of Multi-Path Decay-Heat Removal, Energy-Degradation Cleaner Stages, Shielded Antimatter Removal Option, Fail-Safe Supervisory Safety Interlocks, Underground Sealed Waste-to-Energy Path, and Deep-Space Disposal Interface Architecture.", item)

P("PART 1: SMALL MODULAR CIVILIAN ENERGY-ONLY MICRO-THERMAL MULTI-BARRIER CONTAINMENT AND PASSIVE DECAY-HEAT REJECTION ARCHITECTURE (FIG. 1)", h1)
P("1.1 Technical Overview and Structural Architecture", h2)
P("[0002] A small modular civilian energy-only micro-thermal architecture emphasizes inherent passive safety and underground containment. Civilian micro-thermal primary vessel (3100) sits inside concentric multi-barrier dry containment (3102) housed within sub-grade seismic isolation vault (3110). During normal operation, closed-loop intermediate heat exchanger (3112) transfers clean thermal energy to secondary clean power and desalination bus (3108), serving hybrid battery/capacitor grid buffer (3114) and desalination and compute waste-heat load (3116) strictly below Carnot thermal efficiency limits. Upon any loss of off-site power or trip of fail-safe passive shutdown interlock (3118), passive natural-convection decay loop (3104) rejects greater than 100 percent of shutdown decay heat continuously into earth-sheltered ultimate thermal sink (3106) with zero moving pumps required.")
P("1.2 Parts and Reference Numerals (FIG. 1)", h2)
for t in ["3100: Civilian Micro-Thermal Primary Vessel",
"3102: Concentric Multi-Barrier Dry Containment",
"3104: Passive Natural-Convection Decay Loop",
"3106: Earth-Sheltered Ultimate Thermal Sink",
"3108: Secondary Clean Power & Desalination Bus",
"3110: Sub-Grade Seismic Isolation Vault",
"3112: Closed-Loop Intermediate Heat Exchanger",
"3114: Hybrid Battery/Capacitor Grid Buffer",
"3116: Desalination & Compute Waste-Heat Load",
"3118: Fail-Safe Passive Shutdown Interlock"]:
    P("- " + t, item)
P("1.3 Step-by-Step Assembly and Manufacturing Sequence", h2)
for t in ["1. Excavate and prepare the sub-grade seismic isolation vault (3110) within the earth-sheltered ultimate thermal sink (3106).",
"2. Build the concentric multi-barrier dry containment shells (3102) inside the vault (3110).",
"3. Fabricate and inspect the civilian micro-thermal primary vessel (3100) and place it inside the innermost containment shell (3102).",
"4. Install the passive natural-convection decay loop (3104) between the primary vessel (3100) and the earth-sheltered ultimate thermal sink (3106), and verify natural circulation without pumps.",
"5. Install the closed-loop intermediate heat exchanger (3112) and connect it to the secondary clean power and desalination bus (3108).",
"6. Connect the hybrid battery/capacitor grid buffer (3114) and the desalination and compute waste-heat load (3116) to the secondary bus (3108).",
"7. Install the fail-safe passive shutdown interlock (3118), and run containment leak, passive decay-heat rejection, shutdown-trip, and heat-delivery acceptance tests."]:
    P(t, item)
P("1.4 Earlier Working Versions Preserved", h2)
P("[0003] Earlier working versions preserved without deletion include civilian energy-only micro-thermal units with pumped decay-heat removal, single-barrier containment, and above-grade siting, alongside the concentric multi-barrier dry containment (3102), passive natural-convection decay loop (3104), earth-sheltered ultimate thermal sink (3106), and sub-grade seismic isolation vault (3110).")

P("PART 2: MULTI-PATH DECAY-HEAT REMOVAL, CLEANER STAGES, SHIELDED ANTIMATTER OPTION, FAILSAFE INTERLOCKS, UNDERGROUND SEALED WASTE-TO-ENERGY PATH, AND DEEP-SPACE DISPOSAL OPTION (FIG. 3)", h1)
P("2.1 Technical Overview and Integrated Multi-Path Architecture", h2)
P("[0004] As illustrated in FIG. 3, multi-path decay-heat and waste-management integration architecture (3300) implements the December 20, 2026 multi-layered solution for decay-heat removal if any single cooling path fails, combining complementary civilian safety functions in standalone modular form while remaining strictly civilian and conceptual. Primary energy-degradation cleaner follower stage (3302) sits along primary thermal and energy-loss paths to capture and remove waste heat and energy-degradation byproducts before they accumulate. Redundant multi-path cooling network (3304) provides more than one independent cooling path by combining the passive natural-convection thermosiphon path (3104) with per-component sphere or best-fit housings submerged in a shared conductive cooling medium and additional independent conductive and vapor cooling paths, and connects to any separate external civilian heat-rejection or cooling loop strictly through a standardized modular external cooling interface port. Phase-change thermal buffer and flood-empty-seal isolation manifold (3306) provides melt-refreeze thermal buffering and self-contained flood, empty, and seal plumbing that isolates any faulted cooling branch automatically while absorbing transient heat spikes.")
P("[0005] As a strictly civilian and conceptual supplementary removal option, shielded antimatter-assisted removal chamber (3308), based on civilian shielded waste-neutralization and containment, is fully enclosed inside multi-layer gamma and radiation shield assembly (3310) incorporating water radiation shield layers, including corner-tank water shielding and dual-use shield-water storage, so that gamma radiation is strictly isolated from personnel and occupied zones. Supervisory safety-interlock and redundant fail-safe interlock controller (3312) provides fail-safe supervisory control and tamper-resistant safety interlocks, including vault-shutter mechanical and control interlocks, pre-operation valve integrity checks, and monitoring markers, and supervises all cooling loops, thermal timing, tamper protection, and automatic fail-safe isolation so no single fault can interrupt decay-heat rejection. The controller (3312) connects to any separate civilian safety-control architecture strictly through a standardized modular safety-interlock and control interface port.")
P("[0006] When thermal or spent material can be flushed out, self-contained flush-out conduit and isolation valve train (3314) routes flushed material downward into sub-grade sealed underground waste vault (3316) using earth-sheltered underground containment. Sealed extraction hoist and dual-route transfer gate (3318) brings sealed canisters up from vault (3316) and routes them either to long-term sealed storage or for beneficial energy reuse inside the co-located waste-to-energy factory hub, which may include alternating-mixer waste handling and automated waste-fraction sorting. If off-planet disposal is required, deep-space disposal transfer interface (3320) couples sealed, flight-qualified waste canisters to separately provided space-launch and orbital-transfer vehicle systems strictly through a standardized modular flight-canister transfer interface port, without disclosing or incorporating any separate launch, feed, nozzle, tug, heavy-lift, destination-selection, or orbital-transfer design.")
P("2.2 Parts and Reference Numerals (FIG. 3)", h2)
for t in ["3300: Multi-Path Decay-Heat and Waste-Management Integration Architecture",
"3302: Primary Energy-Degradation Cleaner Follower Stage",
"3304: Redundant Multi-Path Cooling Network (Thermosiphon + Sphere Conductive Medium + Modular External Cooling Interface Port)",
"3306: Phase-Change Thermal Buffer and Flood-Empty-Seal Isolation Manifold",
"3308: Conceptual Shielded Antimatter-Assisted Removal Chamber (Civilian/Conceptual Only)",
"3310: Multi-Layer Gamma and Radiation Shield Assembly with Water Shield Layers (Personnel-Isolated)",
"3312: Supervisory Safety-Interlock and Redundant Fail-Safe Interlock Controller",
"3314: Self-Contained Flush-Out Conduit and Isolation Valve Train",
"3316: Sub-Grade Sealed Underground Waste Vault",
"3318: Sealed Extraction Hoist and Dual-Route Transfer Gate (Sealed Storage or Co-Located Waste-to-Energy Factory Hub)",
"3320: Deep-Space Disposal Transfer Interface (Modular Flight-Canister Transfer Interface Port)"]:
    P("- " + t, item)
P("2.3 Step-by-Step Assembly and Operating Sequence (FIG. 3)", h2)
for t in ["1. Mount primary energy-degradation cleaner follower stage (3302) along the primary thermal and energy-loss paths of integration architecture (3300) coupled to primary vessel (3100).",
"2. Install redundant multi-path cooling network (3304) in parallel with passive natural-convection decay loop (3104), connecting sphere-housing conductive cooling paths and additional independent cooling paths through phase-change thermal buffer and flood-empty-seal isolation manifold (3306), and provide the standardized modular external cooling interface port for any separate external civilian cooling loop.",
"3. Where the conceptual antimatter-assisted removal option is selected, enclose shielded antimatter-assisted removal chamber (3308) completely inside multi-layer gamma and radiation shield assembly (3310) with water radiation shield layers verified for zero personnel gamma exposure.",
"4. Wire supervisory safety-interlock and redundant fail-safe interlock controller (3312) to all cooling branches (3304), manifold (3306), cleaner stage (3302), and shutdown interlock (3118), provide the standardized modular safety-interlock and control interface port, and verify independent mechanical and control fail-safe actuation on simulated single-path failure.",
"5. Excavate and seal sub-grade underground waste vault (3316) beneath the containment footprint and connect self-contained flush-out conduit and isolation valve train (3314) between the primary thermal zone and vault (3316).",
"6. Install sealed extraction hoist and dual-route transfer gate (3318) above vault (3316) to route sealed canisters either to long-term sealed storage or to the co-located waste-to-energy factory hub.",
"7. Install deep-space disposal transfer interface (3320) downstream of transfer gate (3318), with its standardized modular flight-canister transfer interface port, to mate sealed canisters with separately provided space-launch and orbital-transfer vehicles when deep-space disposal is elected, and execute end-to-end leak, interlock, and transfer verification tests."]:
    P(t, item)
P("2.4 Earlier Working Versions Preserved", h2)
P("[0007] Earlier working versions preserved without deletion include single-path passive decay-heat rejection (Part 1 alone), multi-path cooling without the conceptual antimatter option (3308), and underground sealed vault storage (3316) without the waste-to-energy reuse gate (3318) or deep-space transfer interface (3320).")

P("SELECTABLE TIERS AND OPTIONS", h1)
P("[0008] Tier convention. Consistent with the instruction that all options stay in the filings (\"Yes this way all options are in my filings\", Dec 3, 2026) and the request that tiers and options cover as many choices as possible for each item (Dec 20, 2026), the unit may be built in Tier C (commercial, floor), Tier M (middle / military), or Tier P (private / top-end best), and every lesser tier and earlier version stays a selectable option. Per the Sunday choice of Dec 20, 2026, Tier C (commercial), Tier M (middle / military), and Tier P (private / top-end best) are kept equal for now, and a lead tier will be selected later. Each of the three tiers holds multiple options within it wherever options exist, and every option inside each tier stays selectable. Options include single or concentric multi-barrier containment, pumped or passive natural-convection decay-heat removal, redundant multi-path cooling with cleaner follower stages (3302)-(3306), optional conceptual shielded antimatter-assisted removal inside water/gamma shielding (3308)-(3310), fail-safe supervisory safety interlocks (3312), flush-out to underground sealed vault with extraction to storage or co-located waste-to-energy factory (3314)-(3318), optional deep-space disposal transfer interface (3320), above-grade or sub-grade siting, and delivery of clean heat to power generation, desalination, compute, or hybrid energy stores, alone or combined. This draft stays separate from the other drafts.")
P("Selectable Tiers Figure Reference and Parts List (FIG. 2)", h2)
P("As illustrated in FIG. 2, master tier and option selector architecture (3200) exposes Tier C commercial floor (3202), Tier M middle upgrade (3204), and Tier P best combination (3206) across per-part option manifolds (3208), (3210), (3212), while preserving all earlier working versions and lesser tiers on compatibility retention bus (3214). Only options recorded from the material are illustrated.")
for t in ["3200: Master tier and option selector architecture.",
"3202: Tier C commercial-floor civilian micro-thermal configuration.",
"3204: Tier M middle-upgrade civilian micro-thermal configuration.",
"3206: Tier P best-combination civilian micro-thermal configuration.",
"3208: Selectable containment barrier option manifold (single dry barrier vs concentric multi-barrier dry containment).",
"3210: Selectable decay-heat removal and siting option manifold (pumped vs passive natural-convection decay loop; above-grade vs sub-grade seismic vault; optional Part 2 multi-path cooling, cleaner stages, and underground waste path).",
"3212: Selectable clean thermal load bus option manifold (power generation, desalination, compute, and hybrid energy stores, alone or combined).",
"3214: Earlier working versions and separate-track compatibility retention bus."]:
    P("- " + t, item)
P("Step-by-Step Tier Selection and Assembly Sequence (FIG. 2)", h2)
for t in ["1. Select Tier C (3202), Tier M (3204), or Tier P (3206) on master tier selector architecture (3200).",
"2. Configure single or concentric multi-barrier dry containment on manifold (3208).",
"3. Configure pumped or passive natural-convection decay-heat removal, above-grade or sub-grade seismic vault siting, and Part 2 multi-path cooling/waste-handling options on manifold (3210).",
"4. Couple clean intermediate thermal output to power generation, desalination, compute, or hybrid energy stores on load bus (3212), retaining compatibility across lesser tiers on bus (3214)."]:
    P(t, item)

P("ABSTRACT", h1)
P("[0009] A small modular civilian energy-only micro-thermal containment and passive safety architecture is disclosed. A primary thermal vessel sits inside concentric multi-barrier dry containment housed in a sub-grade seismic isolation vault within an earth-sheltered thermal sink. During normal operation an intermediate heat exchanger delivers clean thermal energy to power generation, desalination, compute, and hybrid energy-store loads. On loss of off-site power or a shutdown trip, a passive natural-convection decay loop works alongside redundant multi-path cooling networks, energy-degradation cleaner follower stages, phase-change and flood-empty-seal isolation manifolds, fail-safe supervisory safety interlocks, an optional personnel-isolated shielded antimatter removal chamber, a sub-grade sealed underground waste vault with sealed extraction to storage or a co-located waste-to-energy factory hub, and an optional deep-space disposal transfer interface.")

P("INVENTOR'S OWN ANSWER ON DECAY-HEAT REMOVAL IF ONE COOLING PATH FAILS", h1)
P("[0010] The owner, the project, gave the answer on  to the question of how the separate nuclear system keeps removing decay heat if one cooling path fails. The words are recorded verbatim below and on record:")
P("\".", quote)
P(".\"", quote)
P("[0011] Every component of the answer is integrated into Part 2 and FIG. 3 above using reference numerals (3300) through (3320), with complete parts lists, bi-directionally matched drawing numerals, and step-by-step assembly and operating sequences.")

doc = SimpleDocTemplate(OUT, pagesize=letter, leftMargin=67.2, rightMargin=67.2, topMargin=58, bottomMargin=54,
                        title="", author="", subject="", creator="")
doc.build(story)
print("built", OUT)
