#!/usr/bin/env python3
"""Append Section 40 (Part-by-Part parts lists, assembly sequences, BOMs, build chains, tier matrices) to MYSTERIUM-BUNDLE-11.
Pages 1-35 stay unchanged. Claims 1-142 unchanged. Drawings unchanged."""
import os
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Table, TableStyle, Spacer
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT
from reportlab.lib import colors
from pypdf import PdfReader, PdfWriter

os.umask(0o077)
BASE = "/workspace/legal/bundle-11-rocket-nozzle-skirt-2026-12-27"
SRC = f"{BASE}/backups/pre-bom-audit-54sheets/04-SPECIFICATION-BUNDLE-11.pdf"
PART = "/tmp/b11bom/bom.pdf"
OUT = f"{BASE}/04-SPECIFICATION-BUNDLE-11.pdf"
os.makedirs("/tmp/b11bom", exist_ok=True)
START = len(PdfReader(SRC).pages)

def header_footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.drawString(0.85*inch, 10.55*inch, "Docket No.: MYSTERIUM-BUNDLE-11")
    canvas.drawRightString(7.7*inch, 10.55*inch, "PROVISIONAL PATENT APPLICATION")
    canvas.drawCentredString(4.25*inch, 0.45*inch, f"Page {doc.page + START}")
    canvas.restoreState()

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="H", fontName="Times-Bold", fontSize=12, leading=14.5, spaceBefore=8, spaceAfter=3))
styles.add(ParagraphStyle(name="S", fontName="Times-Bold", fontSize=11, leading=13.5, spaceBefore=6, spaceAfter=3))
styles.add(ParagraphStyle(name="B", fontName="Times-Roman", fontSize=10.5, leading=13.0, alignment=TA_JUSTIFY, spaceAfter=5))
styles.add(ParagraphStyle(name="T", fontName="Times-Roman", fontSize=8.2, leading=9.8, alignment=TA_LEFT))
styles.add(ParagraphStyle(name="TH", fontName="Times-Bold", fontSize=8.2, leading=9.8, alignment=TA_LEFT))
story = []
def h(t): story.append(Paragraph(t, styles["H"]))
def s(t): story.append(Paragraph(t, styles["S"]))
def p(t): story.append(Paragraph(t, styles["B"]))

WIDTH = 8.5*inch - 0.85*inch - 0.75*inch

def table(header, rows, widths):
    data = [[Paragraph(x, styles["TH"]) for x in header]]
    for r in rows:
        data.append([Paragraph(x, styles["T"]) for x in r])
    t = Table(data, colWidths=[w*WIDTH for w in widths], repeatRows=1)
    t.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.4, colors.black),
        ("BACKGROUND", (0, 0), (-1, 0), colors.Color(0.9, 0.9, 0.9)),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 3),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3),
        ("TOPPADDING", (0, 0), (-1, -1), 2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
    ]))
    story.append(t)
    story.append(Spacer(1, 5))

BOM_HDR = ["Ref.", "Part or sub-assembly", "Material choices", "Exclusions"]
TIER_HDR = ["Tier", "Option", "Configuration", "Materials for this option"]
BW = [0.09, 0.25, 0.40, 0.26]
TW = [0.07, 0.07, 0.44, 0.42]

h("40. PART-BY-PART PARTS LISTS, ASSEMBLY SEQUENCES, BILLS OF MATERIALS, BUILD CHAINS, AND TIER MATERIAL MATRICES (PARTS I-IX)")
p("This section consolidates, for each of Standalone Parts I through IX, a parts list and sub-assemblies keyed to the reference numerals of FIGS. 1-14, an assembly sequence and build chain, a bill of materials (BOM) with concrete material choices and explicit exclusions, and a tier matrix showing Tier C (commercial), Tier M (middle), and Tier P (top-end) with multiple options inside each tier. It is a consolidation of the disclosure already given in Parts I-IX and in the materials family of U.S. Provisional Application No. 64/235,176 (MYSTERIUM-BUNDLE-09). It does not amend, narrow, or replace any of claims 1-142, and it adds no new reference numeral. Where this section states a material rule, the rule is a preferred selection within the broader disclosure. All material performance figures cited elsewhere in this application remain first-order modeled values; the Bundle 09 materials are new and not yet made.")

s("40.1 Material key and portfolio material rules")
p("Material key used in the tables below. TC = Bundle 09 Tier C zero-tungsten structural panel: multi-axis braided steel-mill-slag basalt fiber core in a 1.0 to 3.0 wt% La2O3/CeO2-doped alumina, SiC, or alumina-silicate ceramic matrix, with noble-gas (Ar+ and/or He+) ion-peened skins at 98.5 to 99.4 percent theoretical density, serviceable in air at about 750 to 880 C. TM = Bundle 09 Tier M zero-tungsten high-heat panel: woven high-silica (SiO2) and/or silicon carbide (SiC) fiber mesh hot face over a graded thermal-transition interlayer, backed by braided slag-basalt kept below about 800 C, hot face serviceable at about 1,050 to 1,550 C. TM+ = Bundle 09 Tier M+ hermetically encapsulated light-tungsten wear hybrid, 5 to 15 vol% W/WC inside a seamless ion-peened ceramic barrier shell, used only as a wear liner. TP = Bundle 09 Tier P lead-free graded-Z shield: hydrogen-rich moderator with enriched boron-10 and a piano-key gadolinium trace of about 1.0 to 3.5 wt% Gd2O3, La/Ce-doped ceramic buffer, tungsten or tungsten boride (W/WB4) photon stopper, and noble-gas ion-peened closure skin. HC = Bundle 09 hot-and-cold hybrid: ceramic hot side with a cryogenic-ductile FCC metal liner (304L or 316L stainless steel, copper, or aluminum-lithium) on the cold, fluid-contact side. 304L = cold-worked 304L stainless steel, yield about 345 MPa, the ring material of Section 12.1. Ti64 = Ti-6Al-4V titanium alloy. Al-Li = aluminum-lithium alloy.")
p("Portfolio material rules applied to every Part. (R1) TC and TM are zero-tungsten. (R2) Heat-only middle-tier faces, including skirts, aero-decelerators, engine-bay curtains, furnace hot faces, and fuel-cell hot bays, use TM woven high-silica/SiC mesh, not tungsten. (R3) TP tungsten shielding is localized only: the crew storm-shelter zone of crewed deep-space pods (Part IV), the compact controller or avionics vault (1104) of the orbital solar-compute platform (Part V), and architectural lead-free medical or diagnostic room walls and doors (Part IX). (R4) Tungsten is kept off large orbital areas, including reflector films, collector frames, radiator panels, and tug structures; off buoyant marine tunnel hulls, vessel hulls, trim cells, and floating modules; off interlock rings, landing legs, and crew-egress arches; and off wearable, body-contact, and consumer items. (R5) The compressible elastomeric tunnel joint gasket (1210) is never replaced by a rigid ceramic panel. (R6) Noble-gas ion-peening is applied only to nanofilter housings and seals (1318) and is kept off the active nanofilter layer (1316). (R7) Part IX is lead-free architectural room shielding only. (R8) TM+ encapsulated light-tungsten wear hybrid is a wear liner only, used only in erosive slurry zones of Part VII, and is never a radiation shield and never a heat-only face.")
p("Reference numeral note for the interlock ring. In Part II and FIGS. 7 and 8, numeral 700 is the modular ship and numeral 800 is the push-and-twist interlock ring. In Part III, claims 51 and 60 and the FIG. 9 caption refer to the circumferential interlock and latch ring as (700), and FIG. 9 places numeral 700 on the separation interface between the mothership and the drop pod. Those Part III references identify the separation interface of the modular ship (700), at which the interlock ring (800) of Part II is the joint hardware. The parts lists below list 700 as the modular ship and 800 as the interlock ring. This note does not change the wording of any claim.")

# ---------------- PART I ----------------
s("40.2 Part I: Cluster-fed hull-integrated nozzle and slide-down lampshade reentry skirt (FIGS. 1-6)")
p("Parts list and sub-assemblies. Vehicle body sub-assembly: vehicle (100), nose (102), heat-spreader overhang (104), wide main hull (106), moderate waist (108), staged converging aft section (110), inflection region (112), expanding bell (114), exit plane (116). Combustor cluster sub-assembly: combustor cluster (200), compact combustors (202), individual throats (204), shared expansion region (206), staged inflection (208), shared expansion wall (210), differential throttles (212), vectored exhaust (214). Lampshade skirt sub-assembly: lampshade skirt (300), stow station (302), slide track (304), deployed skirt (306), release or retract mechanism (308). Seam protection sub-assembly: overlapping lip (400), seal (402), purge manifold (404), purge plenum (406), purge outlets (408), track interface (410). Outer shell sub-assembly: outer shell (500), chevron twist layers (502), conical twist layers (504), rounded belly layers (506), free-form layers (508), structural hull (510). Architecture grouping: architecture (600), Tier C (602), Tier M (604), Tier P (606), cooling path (608), material path (610).")
p("Assembly sequence and build chain. Step 1: roll, weld, and proof-test the 304L stainless steel barrel sections of the wide main hull (106) and nose (102). Step 2: form the moderate waist (108), staged converging aft section (110), inflection region (112), and expanding bell (114) as the shared expansion wall (210), with the preferred extended Rao parabolic contour of about 8.5 m to about 10.0 m bell length and about 8 to 10 degree exit angle where selected, and install regenerative cooling channels of the cooling path (608) where the tier calls for them. Step 3: build and hot-fire-accept each compact combustor (202) with its individual throat (204), then mount three to six combustors as the cluster (200) with differential throttles (212) and feed lines. Step 4: fit the slide track (304) and stow station (302) around the widest hull, and fit the release or retract mechanism (308). Step 5: lay up the lampshade skirt (300) and stitch it to its track carriers. Step 6: install the overlapping lip (400), seal (402), and track interface (410), then the purge manifold (404), purge plenum (406), and purge outlets (408), and leak-check the seam under purge pressure. Step 7: apply the twist-layered outer shell (500) over the skirt or hull with successive layers offset. Step 8: integrate the Part II interlock ring (800) at section joints where the ship is modular, then run purge, skirt slide, retract, and throttle-valve functional checks.")
table(BOM_HDR, [
 ["100, 102, 106", "Vehicle, nose, wide main hull", "304L stainless steel barrel and dome sections; 301 or 304 stainless steel optional for cold-worked barrel stock", "No tungsten; no heavy graded-Z phases on the hull"],
 ["104", "Heat-spreader overhang", "304L stainless steel structure with TM woven high-silica/SiC face on the windward side", "No tungsten"],
 ["108, 110, 112, 114, 116, 210", "Moderate waist, aft nozzle sections, expanding bell, shared expansion wall", "304L stainless steel; regenerative cooling channels (608) where cooled; HC hybrid optional on cryogenic-contact zones", "No tungsten on the expansion wall"],
 ["200, 202, 204", "Combustor cluster, compact combustors, throats", "Copper-alloy (Cu-Cr-Zr class) regeneratively cooled chamber liner with nickel-alloy or stainless steel jacket; stainless steel feed lines", "No tungsten"],
 ["212", "Differential throttles", "Stainless steel or nickel-alloy throttle valves with electromechanical actuators", "None specific"],
 ["300, 306", "Lampshade skirt, deployed skirt", "Tier C: flap-type thermal material or TM woven high-silica mesh face. Tier M and Tier P: TM woven SiO2/SiC CMC skin over a lower-density woven insulation blanket, braided slag-basalt backing kept below about 800 C", "Zero-tungsten; no rigid heavy tile stack required"],
 ["302, 304, 308, 410", "Stow station, slide track, release or retract mechanism, track interface", "304L stainless steel rails, rollers, and latches; pyrotechnic or electromechanical release", "No tungsten"],
 ["400", "Overlapping lip", "304L stainless steel lip with TM woven high-silica/SiC facing", "No tungsten"],
 ["402", "Seal", "Ceramic rope seal (alumina-silica fiber rope); woven high-silica rope optional", "No tungsten"],
 ["404, 406, 408", "Purge manifold, plenum, outlets", "304L stainless steel manifold and plenum; purge gas nitrogen (Tier C), helium or carbon dioxide, or boil-off vapor", "No tungsten"],
 ["500-508", "Outer shell and twist-layered plies", "TM woven high-silica/SiC mesh; SiC-rich weave for Tier P free-form layers", "Zero-tungsten"],
 ["510", "Structural hull under shell", "304L stainless steel", "No tungsten"],
 ["608", "Cooling path", "Regenerative methane or other propellant; transpiration helium or nitrogen; fuel-rich film coolant", "None specific"],
 ["610", "Material path", "Bundle 09 TC, TM, and HC materials as cross-applied in Part IV", "TP tungsten shielding not used on Part I hull, skirt, or shell"],
], BW)
table(TIER_HDR, [
 ["Tier C", "C1", "Three compact methalox combustors, fixed moderate waist, single slide-down throw-away lampshade skirt, passive overlapping lip, nitrogen purge", "304L hull and nozzle; throw-away skirt of flap-type thermal material or TM woven high-silica mesh; ceramic rope or fiber seal"],
 ["Tier C", "C2", "Four combustors, staged inflection contour, retractable skirt for reuse, ceramic-rope seal plus purge", "304L hull, track, and retract mechanism; reusable TM woven high-silica face on the skirt"],
 ["Tier C", "C3", "Four combustors with differential-throttle landing, cheap flap-material skirt, chevron twist-layered outer shell, purge while deployed", "304L structure; flap-type skirt; TM woven high-silica chevron layers (502)"],
 ["Tier M", "M1", "Four to six combustors, cooled shared expansion wall using cooling path (608)", "304L expansion wall with regenerative methane channels; optional HC liner on cryogenic side"],
 ["Tier M", "M2", "Deployable rounded heat-spreader overhang, flush on ascent, flared for belly entry", "304L overhang structure with TM woven SiO2/SiC windward face"],
 ["Tier M", "M3", "Twist-layered conical or rounded outer shell over the lampshade, overlapping lip, purge sized for seam-gap growth", "TM woven SiO2/SiC conical (504) or rounded belly (506) layers; 304L lip"],
 ["Tier P", "P1", "Six compact combustors, free-form twist-layered outer shell, rounded belly profile after skirt deployment", "304L structure; TM SiC-rich free-form layers (508)"],
 ["Tier P", "P2", "Skirt jettison or retraction before the landing burn, differential throttle for landing vector", "304L release or retract mechanism (308); TM woven skirt face"],
 ["Tier P", "P3", "Bundle 09 materials as skirt and shell stock, material path (610), cooling channels only where waist heating needs them", "TM woven SiO2/SiC skirt and shell, TC slag-basalt + La/Ce liners behind the skirt; zero-tungsten"],
], TW)

# ---------------- PART II ----------------
s("40.3 Part II: Modular quick-drop cylinder sections and push-and-twist interlock (FIGS. 7-8)")
p("Parts list and sub-assemblies. Modular ship sub-assembly: modular ship (700), cylindrical sections (702), quick-drop pod (704), crew or extra-safety pod (706), fuel pod (708), cargo pod (710), construction pod (712), full disk section (714), partial disk section (716). Interior sub-assembly: interior volume (718), partition (720), galley or kitchen (722), living quarters (724), recreation or play quarters (726), robotics bay (728), medical bay (730). Interlock sub-assembly: interlock ring (800), ninety-degree T teeth (802), caret chevron teeth (804), block-bulb lug (806), rounded bulb lug (808), flat bulb lug (810), twist path (812), axial push-in stroke (814), secondary latch (816), latch-only release (818), overlapping seam lip (820), seam seal (822), seam purge (824).")
p("Assembly sequence and build chain. Step 1: roll and weld each cylindrical section (702) from 304L stainless steel, with end rings left as forging stock. Step 2: forge the interlock ring (800) as a ring forging, then machine the selected teeth or lugs (802, 804, 806, 808, 810) and the mating slots. Step 3: where the preferred doubler is selected, leave or forge the local wall thickening of about 20 mm to about 24 mm around the block-bulb or caret chevron mating slots and machine the taper into the nominal about 12 mm shell. Step 4: weld each finished ring to its cylinder end and inspect the weld. Step 5: fit the secondary latch (816) and latch-only release (818). Step 6: fit the overlapping seam lip (820), seam seal (822), and seam purge (824). Step 7: install pressure bulkheads, sealable hatches, and valves, then pressure-test each detachable section. Step 8: install partitions (720) and the mission loadout (722-730). Step 9: mate sections by the axial push-in stroke (814) and twist path (812), lock the secondary latch, and run separation and reattachment cycles.")
table(BOM_HDR, [
 ["700, 702, 714, 716", "Modular ship, cylindrical sections, full and partial disk sections", "304L stainless steel; 301 stainless steel optional for cold-worked barrels", "No tungsten"],
 ["704-712", "Quick-drop, crew or safety, fuel, cargo, construction pods", "304L stainless steel pressure shell; fuel pod with HC hybrid wall optional where ceramic-armored", "No tungsten in pod structure"],
 ["718, 720", "Interior volume, partitions", "Aluminum or composite partition panels; aluminum honeycomb floor panels", "No heavy-metal shielding in interior fittings"],
 ["722-730", "Galley, living, recreation, robotics, medical fits", "Commercial aluminum, composite, and polymer interior equipment", "No tungsten; no heavy-metal shielding in cabin fittings"],
 ["800", "Interlock ring", "Forged 304L stainless steel, nominal shell about 10 mm to about 14 mm, preferably about 12 mm; preferred local forged ring doubler about 20 mm to about 24 mm around mating slots", "No tungsten; no ceramic ring"],
 ["802, 804, 806, 808, 810", "T teeth, caret chevron teeth, block-bulb, rounded and flat bulb lugs", "Machined integrally in the forged 304L ring; block-bulb preferred", "No tungsten"],
 ["816, 818", "Secondary latch, latch-only release", "High-strength stainless steel or nickel-alloy latch pins and electromechanical or hydraulic actuators", "No tungsten"],
 ["820, 822", "Overlapping seam lip, seam seal", "304L stainless steel lip; elastomeric or ceramic rope seam seal", "No tungsten"],
 ["824", "Seam purge", "Nitrogen, helium, or carbon dioxide purge gas in stainless steel lines", "None specific"],
], BW)
table(TIER_HDR, [
 ["Tier C", "C1", "Latch-only quick connection with latch-only release (818)", "304L ring; stainless steel latch"],
 ["Tier C", "C2", "Simple T-tooth or lug ring (802), one full-cylinder pod, single-room interior", "304L ring and sections; aluminum or composite interior"],
 ["Tier C", "C3", "Tier C fuel, cargo, or safety pod on the same ring", "304L pod shell"],
 ["Tier M", "M1", "Caret chevron twist ring (804) plus secondary latch (816)", "Forged 304L ring with optional 20-24 mm doubler around chevron slots"],
 ["Tier M", "M2", "Full or partial disk pod, multi-room interior", "304L sections; aluminum or composite partitions (720)"],
 ["Tier M", "M3", "Overlapping seam lip (820) with seam purge (824)", "304L lip; ceramic rope or elastomeric seal; nitrogen or helium purge"],
 ["Tier P", "P1", "Rounded or flat block-bulb lugs (806, 808, 810) plus redundant latches", "Forged 304L ring with 20-24 mm forged doubler around block-bulb slots"],
 ["Tier P", "P2", "Interchangeable crew or safety, fuel, cargo, and construction pods, full or partial disk", "304L pod shells; HC hybrid optional on fuel pod walls"],
 ["Tier P", "P3", "Multi-room fitted interiors and lip, seal, and purge at the ring seam", "Aluminum or composite fits; 304L lip; ceramic rope seal"],
], TW)

# ---------------- PART III ----------------
s("40.4 Part III and Part III-B: Self-landing drop pods, mini landing legs, and third crew-egress arch (FIGS. 9-11)")
p("Parts list and sub-assemblies. Drop pod sub-assembly: self-landing cylindrical drop pod (900), deployable entry heat shield or aero-decelerator (902), terminal retro-propulsion thruster cluster (904), mission-swappable survival and base-prep loadout bay (916), food and water rack (924), EVA and medical rack (926), repair and communications rack (928), mining, ISRU, or power rack (930). Landing gear sub-assembly: mini rim-stowed self-leveling landing legs (906), lower pod rim stowage bay (908), telescoping or articulated actuator strut (910), crush or damping shock absorber (912), pivoting terrain footpad (914), differential leveling stroke (918), terrain (920), terrain-sensing and active-leveling controller (922). Separation interface: modular ship (700) with interlock ring (800), as noted in Section 40.1. Catch and egress sub-assembly: dedicated lighter third crew-egress and service arch (950), primary opposing load-bearing catch arches (952), spacecraft crew airlock (954), crew jetway (956), elevator or stairway egress path (958), propellant and power umbilical service trunk (960).")
p("Assembly sequence and build chain. Step 1: build the pressure-sealed cylindrical drop pod (900) from 304L stainless steel barrel sections with end bulkheads, and weld its half of the interlock ring (800) to the separation end. Step 2: install the terminal retro-propulsion thruster cluster (904) around the pod shoulder or aft ring, with the landing propellant tank, preferably about 15.5 t to about 16.37 t where the dispersion-margin tank is selected. Step 3: fit the deployable entry heat shield or aero-decelerator (902), preferably the flared lampshade aero-decelerator of about 13.0 m deployed diameter, with its deployment ribs and TM woven face. Step 4: build each mini landing leg (906) from Ti-6Al-4V strut tubes, actuator, crush or damping absorber (912), and footpad (914), then install the legs in the lower pod rim stowage bay (908) with deployment latches. Step 5: install the active-leveling controller (922) and its terrain sensors, and run leg deployment and leveling tests. Step 6: install the loadout bay (916) and mission racks (924-930), then close and leak-check the pod. Step 7: for Part III-B, fabricate the primary catch arches (952) and set their TC slag-basalt + La/Ce footings; fabricate the braced tubular twin-chord third arch (950) from Al-Li or composite tubes with bracing; then install the crew jetway (956), elevator or stairway (958), and umbilical trunk (960), and proof-load the arches.")
table(BOM_HDR, [
 ["900", "Self-landing cylindrical drop pod", "304L stainless steel pressure shell; TC slag-basalt + La/Ce crack-arrest backing optional; crew pods may add the Part IV layered radiation wall", "No tungsten in the pod shell; TP tungsten only in a localized crew storm-shelter zone"],
 ["902", "Entry heat shield / flared lampshade aero-decelerator", "TM woven high-silica/SiC face over woven insulation; deployment ribs of composite or Ti-6Al-4V; rigid curved aeroshell option of composite with TM face", "Zero-tungsten"],
 ["904", "Terminal retro-propulsion thruster cluster", "Copper-alloy cooled chambers with stainless steel or nickel-alloy jackets; stainless steel propellant lines and tank", "No tungsten"],
 ["906, 910", "Mini landing legs, actuator struts", "Ti-6Al-4V telescoping or articulated struts; Al-Li alternate strut option", "No tungsten; no steel struts required"],
 ["908", "Lower pod rim stowage bay", "304L stainless steel bay structure", "No tungsten"],
 ["912", "Crush or damping shock absorber", "Aluminum honeycomb crush core (Tier C) or hydraulic-damping cartridge with stainless steel body", "None specific"],
 ["914", "Pivoting terrain footpad", "Ti-6Al-4V or aluminum footpad with TC slag-basalt ceramic wear face optional", "No tungsten"],
 ["916, 924-930", "Loadout bay and survival, medical, repair, ISRU racks", "Aluminum rack frames; commercial survival, medical, and communications equipment", "No heavy-metal shielding in racks"],
 ["922", "Terrain-sensing and active-leveling controller", "Commercial avionics enclosure; localized radiation vault only if a Part IV or Part V crew or avionics option is selected", "No whole-pod heavy shell"],
 ["950", "Dedicated lighter third crew-egress and service arch", "Braced Al-Li or composite tubular twin-chord frame; TC slag-basalt + La/Ce footings and thermal barriers", "No tungsten; not a catch-load structure"],
 ["952", "Primary load-bearing catch arches", "Structural steel primary arches with TC slag-basalt + La/Ce footings", "No tungsten"],
 ["956, 958, 960", "Crew jetway, elevator or stairway, umbilical trunk", "Aluminum or composite jetway and stair enclosures; stainless steel propellant lines; copper power conductors", "No tungsten"],
], BW)
table(TIER_HDR, [
 ["Tier C", "C1", "4-leg rim-stowed mini landing gear with passive honeycomb crush cores, fixed rigid curved aeroshell, single-room cargo or supply pod", "Ti-6Al-4V legs; aluminum honeycomb crush cores; composite aeroshell with TM woven face; 304L pod"],
 ["Tier C", "C2", "Latch-only orbital release ring with cold-gas or hypergolic terminal retro-thrusters for uncrewed supply drops", "304L ring (800) with latch-only release (818); stainless steel thrusters"],
 ["Tier C", "C3", "Unpressurized lightweight third service or umbilical arch with ladder and hoist egress", "Al-Li or composite truss; TC footings"],
 ["Tier M", "M1", "6-leg rim-stowed telescoping self-leveling gear, deployable or inflatable aerodynamic decelerator, methalox retro-thruster cluster", "Ti-6Al-4V legs; TM woven SiO2/SiC decelerator face"],
 ["Tier M", "M2", "Caret-chevron twist-interlock ring with secondary latches, pressure-sealed multi-room pod with swappable mining, ISRU, power, or survival kits", "Forged 304L ring with optional doubler; 304L pod; aluminum racks"],
 ["Tier M", "M3", "Braced Al-Li or composite third crew-egress arch at about 32 m with enclosed elevator or stairway and dual umbilical trunk", "Al-Li or composite braced twin-chord frame; TC footings"],
 ["Tier P", "P1", "8-leg actively leveled rim-stowed gear with redundant actuators and terrain lidar, reusable overlapping-lip entry heat shield, deep-throttling methalox retro cluster", "Ti-6Al-4V legs; TM SiC-rich reusable shield face"],
 ["Tier P", "P2", "Rounded or flat block-bulb twist-interlock ring with redundant latches, hermetically sealed multi-room escape, habitat, tanker, and mining pods", "Forged 304L ring with 20-24 mm doubler; 304L pods; localized TP storm-shelter wall only in crewed pods"],
 ["Tier P", "P3", "Pressurized shirtsleeve crew jetway with redundant elevator or stairway and automated quick-disconnect umbilical third arch, integrated with two primary catch arches", "Al-Li or composite third arch; structural steel primary arches; TC footings"],
], TW)

# ---------------- PART IV ----------------
s("40.5 Standalone Part IV: Bundle 09 materials and non-solid substances on the rocket architecture (FIGS. 1-11)")
p("Parts list and sub-assemblies. Part IV uses the existing numerals of FIGS. 1-11. Thermal-face sub-assembly: TM woven mesh on the deployed lampshade skirt (306), on the flared lampshade aero-decelerator (902), as engine-bay thermal curtains around the shared expansion wall (210) and exit plane (116), as the twist-layered outer shell (500), and as windward drop-pod blankets (704, 900). Structural ceramic sub-assembly: TC slag-basalt + La/Ce pad courses, arch footings and thermal barriers (950, 952), radiative shield liners behind the skirt (306) and around the hull nozzle (210), and crack-arrest pod-wall backing. Crew radiation sub-assembly: layered radiation wall of crewed pods (706, 900). Non-solid sub-assembly: purge gases at the purge manifold (404), plenum (406), outlets (408), and seam purge (824); transpiration gas through porous woven zones; film coolant; regenerative cooling fluid in the cooling path (608); and phase-change thermal buffers. Interlock ring (800), including the forged doubler, and mini landing legs (906) keep their Part II and Part III metals.")
p("Assembly sequence and build chain. Step 1: weave the high-silica and SiC fiber mesh and braid the slag-basalt preforms from Bundle 09 feedstocks. Step 2: infiltrate or coat the mesh with the La/Ce-doped ceramic matrix where a CMC skin is required, sinter, and apply noble-gas ion-peening to closure skins. Step 3: laminate each thermal face as TM woven hot face, lower-density woven insulation blanket, graded interlayer, and braided slag-basalt backing, and leave porous zones at the skirt lip, aero-decelerator shoulder, and nozzle lip where transpiration is used. Step 4: attach the skirt face to the skirt (300) carriers, the aero-decelerator face to its ribs (902), the curtains to engine-bay standoffs, and the blankets to pod walls with standoffs and retainers. Step 5: precast TC pad courses and arch footings, or form them in place from local regolith or slag-derived feedstock using shipped starter courses and forms. Step 6: for crewed pods, install the layered radiation wall on the cylindrical pod wall, concentrating TP areal mass at the crew storm-shelter zone. Step 7: install purge, transpiration, film-cooling, and regenerative lines and the phase-change buffers behind cabin-side insulation and in the engine bay, then leak-check.")
table(BOM_HDR, [
 ["306", "Lampshade skirt thermal face", "TM woven high-silica mesh (Tier C throw-away) or TM woven SiO2/SiC CMC skin over woven insulation (reusable)", "Zero-tungsten"],
 ["902", "Flared lampshade aero-decelerator face", "TM woven SiO2/SiC face; transpiration shoulder optional", "Zero-tungsten"],
 ["210, 116", "Engine-bay thermal curtains", "TM woven SiO2/SiC curtain with local transpiration or film assist, because the modeled margin is only about 75 K at 45 W/cm2", "Zero-tungsten"],
 ["500", "Twist-layered outer shell", "TM woven high-silica/SiC; SiC-rich weave for Tier P", "Zero-tungsten"],
 ["704, 900", "Drop-pod windward blankets", "TM woven SiO2/SiC blankets", "Zero-tungsten"],
 ["950, 952", "Pad courses, arch footings, thermal barriers", "TC slag-basalt braided reinforcement in La/Ce-doped ceramic; braided slag-basalt rebar grid; local regolith or slag feedstock", "Zero-tungsten"],
 ["306, 210", "Radiative shield liners", "TC slag-basalt + La/Ce ceramic liners", "Zero-tungsten"],
 ["706, 900", "Crewed pod layered radiation wall", "Tier C and Tier M crew walls: hydrogen-rich moderator with boron, TC slag-basalt/La-Ce panel or La/Ce SiC/Al2O3 layer, ion-peened skin. Tier P storm-shelter zone: full TP graded-Z stack including W/WB4", "Tungsten only in the localized Tier P storm-shelter zone"],
 ["800", "Interlock ring and doubler", "Forged 304L stainless steel as in Part II", "No tungsten; no ceramic ring"],
 ["906", "Mini landing legs", "Ti-6Al-4V as in Part III", "No tungsten"],
 ["404-408, 824, 608", "Non-solid substances", "Nitrogen, helium, carbon dioxide, or boil-off purge; helium or nitrogen transpiration; fuel-rich film coolant; methane regenerative coolant; paraffin-class, inorganic, or metallic Al-Si phase-change buffers", "None specific"],
 ["tank walls", "Hot-and-cold hybrid cryogenic tank wall", "HC: ceramic hot side with 304L, 316L, copper, or Al-Li liner", "No tungsten"],
], BW)
p("Tier clarification. Section 26 lists, as Tier M option M5, a crew wall with a thin W/WB4 layer. Under rule R3, a tungsten photon-stopper layer is a localized Tier P storm-shelter feature. Accordingly, the preferred Tier M crew wall is zero-tungsten (hydrogen-rich and boron layer, La/Ce SiC/Al2O3 layer, and ion-peened skin), and the crew wall with the thin W/WB4 layer is a localized Tier P storm-shelter option. Claim 97 is unchanged.")
table(TIER_HDR, [
 ["Tier C", "C1", "Woven high-silica mesh face on a throw-away lampshade skirt with inert nitrogen or carbon dioxide seam purge", "TM woven high-silica mesh; zero-tungsten"],
 ["Tier C", "C2", "Woven SiO2 drop-pod blankets with paraffin-class PCM buffer on the cabin side", "TM woven SiO2; paraffin-class PCM"],
 ["Tier C", "C3", "Precast slag-basalt + La/Ce pad starter courses and arch footings", "TC composite; slag-basalt braided rebar"],
 ["Tier C", "C4", "Crew wall of hydrogen-rich moderator, slag-basalt/La-Ce panel, and ion-peened skin", "Hydrogen-rich moderator; TC panel; ion-peened skin; zero-tungsten"],
 ["Tier M", "M1", "Woven SiO2/SiC CMC skin over woven insulation blanket on a reusable retractable lampshade skirt", "TM; zero-tungsten"],
 ["Tier M", "M2", "Engine-bay thermal curtains with helium or nitrogen transpiration at the nozzle lip", "TM curtain; zero-tungsten"],
 ["Tier M", "M3", "Woven SiO2/SiC face on the 13.0 m flared aero-decelerator with inorganic PCM buffer", "TM; inorganic PCM; zero-tungsten"],
 ["Tier M", "M4", "Slag-basalt + La/Ce radiative liners behind the skirt and around the hull nozzle", "TC; zero-tungsten"],
 ["Tier M", "M5", "Crew wall with hydrogen-rich and boron layer, La/Ce ceramic layer, and ion-peened skin (preferred zero-tungsten form; see tier clarification above)", "Hydrogen-rich + boron; La/Ce SiC/Al2O3; ion-peened skin; zero-tungsten"],
 ["Tier P", "P1", "Woven SiC-rich free-form twist-layered shell over the skirt with fuel-rich film cooling and regenerative methane cooling of the extended Rao bell", "TM SiC-rich weave; 304L cooled wall"],
 ["Tier P", "P2", "Reusable flared aero-decelerator with woven SiC face, transpiration shoulder, and metallic PCM buffer", "TM SiC face; metallic Al-Si PCM"],
 ["Tier P", "P3", "Full graded-Z ion-peened storm-shelter wall in crewed escape and self-landing pods, localized to the crew storm-shelter zone", "TP stack including W/WB4, localized only"],
 ["Tier P", "P4", "In-situ slag-basalt + La/Ce pad and arch-footing courses bonded to local regolith", "TC; local feedstock"],
 ["Tier P", "P5", "Hot-and-cold hybrid with ceramic hot side and FCC metal liner on cryogenic tank walls", "HC; zero-tungsten"],
], TW)

# ---------------- PART V ----------------
s("40.6 Standalone Part V: Orbital solar-compute materials architecture (FIG. 12)")
p("Parts list and sub-assemblies. Platform: orbital solar-compute platform (1100), controller or avionics pod (1102). Compact vault sub-assembly: compact Tier P graded-Z radiation vault (1104), hydrogen-rich moderator with boron-10 (1106), La/Ce-doped ceramic buffer (1108), tungsten or tungsten boride photon stopper (1110), noble-gas ion-peened closure skin (1112). Crew shelter sub-assembly: crew safe-haven or space-aid shelter (1114), corner water-wall shield (1116), ceramic crew-shelter shell (1118). Thermal sub-assembly: phase-change heat buffer (1120), ion-peened slag-basalt or SiC ceramic shell (1122). Reflector: ultra-light reflector film (1124), left uncovered.")
p("Assembly sequence and build chain. Step 1: build the platform structure (1100), controller or avionics pod (1102), collector frames, and radiator panels from aluminum or composite, with reflector films (1124) left bare. Step 2: lay up the compact vault (1104) as moderator (1106), buffer (1108), photon stopper (1110), and ion-peened closure (1112), sized to about 0.25 m2 to about 1 m2, and mount it locally around the controller or avionics pod. Step 3: install the corner water-wall shield (1116) in the crew shelter (1114), then place the ceramic crew-shelter shell (1118) behind the water wall. Step 4: fill the phase-change heat buffer (1120) and encapsulate it in the ceramic shell (1122), without heavy shield phases. Step 5: inspect that no ceramic panel or heavy phase lies on a reflector film or large orbital area, then close out.")
table(BOM_HDR, [
 ["1100", "Orbital solar-compute platform structure", "Aluminum or composite frames; aluminum radiator panels; ceramic only as debris-armor strips", "No heavy tungsten phases on large orbital areas"],
 ["1102", "Controller or avionics pod", "Aluminum enclosure inside the localized vault", "No whole-platform heavy shell"],
 ["1104-1112", "Compact Tier P radiation vault and its layers", "TP graded-Z stack: H-rich + B-10 with piano-key Gd trace, La/Ce ceramic buffer, W/WB4 photon stopper, ion-peened closure", "Localized vault only (rule R3)"],
 ["1114, 1116", "Crew shelter, corner water-wall shield", "Water or hydrogen-rich water-wall shield in a polymer or aluminum bladder within the shelter structure", "No tungsten"],
 ["1118", "Ceramic crew-shelter shell behind water wall", "Regolith-basalt vault material, TC slag-basalt + La/Ce ceramic, or TM woven high-silica/SiC ceramic", "Zero-tungsten"],
 ["1120, 1122", "Phase-change heat buffer and ceramic shell", "Paraffin, salt hydrate, or metallic PCM; ion-peened slag-basalt or SiC ceramic shell", "No heavy shield phases in the PCM shell"],
 ["1124", "Ultra-light reflector film", "Reflector film, at most a thin clear protective coat", "No ceramic panel, no shield, no tungsten"],
], BW)
table(TIER_HDR, [
 ["Tier C", "C1", "Slag-basalt ceramic shell panels for ground receiver hubs and desalination housings", "TC; zero-tungsten"],
 ["Tier C", "C2", "Commercial paraffin in a ceramic shell for eclipse buffering", "Paraffin PCM; TC or SiC shell"],
 ["Tier C", "C3", "Off-the-shelf aluminum radiator with ceramic only as debris-armor strips", "Aluminum; TC strips"],
 ["Tier M", "M1", "Woven SiO2/SiC radiator face with high-emissivity coating", "TM; zero-tungsten"],
 ["Tier M", "M2", "Tier M sintering-hood lining", "TM; zero-tungsten"],
 ["Tier M", "M3", "Localized vault of about 0.25 m2 to about 1 m2 around controllers", "Preferred Tier M vault wall: hydrogen-rich + boron moderator and ceramic shell, zero-tungsten; the TP tungsten stack is the Tier P vault"],
 ["Tier P", "P1", "Regolith-basalt habitat vault and storm shelter behind the water wall", "Regolith-basalt or TC/TM ceramic shell; zero-tungsten shell"],
 ["Tier P", "P2", "Hot-and-cold hybrid cryogenic tank wall with 304L or aluminum-lithium liner", "HC; zero-tungsten"],
 ["Tier P", "P3", "Rescue-craft crew-haven vault liner only, and compact TP controller vault (1104)", "Vault liner only; TP tungsten localized to the compact vault"],
], TW)

# ---------------- PART VI ----------------
s("40.7 Standalone Part VI: Marine and underwater tunnel materials architecture (FIG. 13)")
p("Parts list and sub-assemblies. Tunnel sub-assembly: mobile submerged dry tunnel section (1200), ring-stiffened circular pressure hull (1202), corrosion-proof Tier C liner or skin (1204), ion-peened closed-pore face (1206), ductile steel or composite pressure liner (1208), compressible Gina-type joint gasket (1210). Other hosts: vessel hull (1212), coastal breakwater, pile belt, or surge barrier (1214).")
p("Assembly sequence and build chain. Step 1: fabricate the ring-stiffened pressure hull (1202) and its ductile steel or composite pressure liner (1208). Step 2: braid slag-basalt reinforcement, infiltrate with La/Ce-doped ceramic matrix, cure or sinter, and ion-peen the closed-pore face (1206). Step 3: bond or mechanically anchor the TC liner or skin (1204) to the hull exterior, leaving the end-joint faces clear. Step 4: fit the compressible Gina-type gasket (1210) at each end joint, with an optional woven high-silica fabric ply inside the elastomer only. Step 5: apply the same TC facing to vessel hulls (1212) and coastal works (1214). Step 6: join tunnel sections and compress the gaskets, then leak-check the joints.")
table(BOM_HDR, [
 ["1200, 1202", "Tunnel section, ring-stiffened pressure hull", "Structural steel or reinforced concrete hull with ring stiffeners", "No tungsten; no heavy graded-Z phases"],
 ["1204, 1206", "Tier C liner or skin, ion-peened face", "TC slag-basalt braided reinforcement in La/Ce-doped ceramic, ion-peened closed-pore face", "Zero-tungsten"],
 ["1208", "Ductile pressure liner", "Ductile steel or composite pressure liner", "No tungsten"],
 ["1210", "Compressible joint gasket", "Compressible elastomer Gina-type gasket; optional woven high-silica fabric reinforcement ply inside the elastomer", "Rigid ceramic panels never replace the gasket (rule R5)"],
 ["1212", "Vessel hull", "Steel, aluminum, or composite hull with TC facing", "No heavy phases (buoyancy)"],
 ["1214", "Coastal breakwater, pile belt, surge barrier", "Concrete or steel with TC facing", "No tungsten"],
 ["trim cells", "Trim-cell walls", "Ceramic lining only where trim margin allows; tuned water and air trim mix", "No heavy phases"],
], BW)
table(TIER_HDR, [
 ["Tier C", "C1", "Ceramic facing tiles on the tunnel exterior and coastal walls", "TC tiles; zero-tungsten"],
 ["Tier C", "C2", "Ion-peened skin for salt-water ingress closure", "TC with ion-peened face (1206)"],
 ["Tier M", "M1", "Braided slag-basalt ceramic composite liner segments with ductile pressure liner", "TC/TM ceramic composite; ductile steel or composite liner (1208)"],
 ["Tier M", "M2", "Woven high-silica fabric ply in joint gaskets or a baleen-type screen fabric", "Woven high-silica fabric; elastomer gasket preserved"],
 ["Tier P", "P1", "Full ceramic-composite shell segments with interlocking keyways and mortarless assembly", "TC/TM ceramic composite; zero-tungsten"],
 ["Tier P", "P2", "Trim-cell ceramic lining plus tuned water and air trim mix", "TC lining where trim margin allows"],
], TW)

# ---------------- PART VII ----------------
s("40.8 Standalone Part VII: Oil, hydrocarbon, and furnace materials architecture (FIG. 13)")
p("Parts list and sub-assemblies. Buried vault sub-assembly: buried corrosion-resistant vault (1300), ceramic lining (1302), leak sump (1314). Chamber sub-assembly: staged-vacuum chamber (1304), ceramic sour-corrosion lining (1306). Furnace sub-assembly: furnace (1308), Tier M woven hot face (1310), slag-basalt backing (1312). Filter sub-assembly: dual-layer ceramic nanofilter (1316), housing or seal (1318).")
p("Assembly sequence and build chain. Step 1: excavate and place the buried vault (1300) structure, with precast walls reinforced by a slag-basalt braided rebar grid where selected, and form the leak sump (1314). Step 2: apply the TC ceramic lining (1302) to vault walls and ion-peen the exposed skin. Step 3: line the staged-vacuum chamber (1304) walls or floors with the ceramic sour-corrosion lining (1306). Step 4: line furnace (1308) hot zones with the TM woven hot face (1310) over the slag-basalt backing (1312), keeping the backing below about 800 C. Step 5: install the dual-layer ceramic nanofilter (1316) in its housing, ion-peening only the housing and seals (1318). Step 6: where erosive slurry zones exist, install the encapsulated wear hybrid liner there only. Step 7: backfill, then leak-test the vault and sump.")
table(BOM_HDR, [
 ["1300", "Buried corrosion-resistant vault", "Precast or concrete walls with slag-basalt braided rebar grid", "No tungsten"],
 ["1302", "Ceramic lining for wet-soil service", "TC slag-basalt + La/Ce ceramic with ion-peened skin", "Zero-tungsten"],
 ["1304, 1306", "Staged-vacuum chamber, sour-corrosion lining", "Steel or concrete chamber; TC ceramic lining", "Zero-tungsten"],
 ["1308, 1310, 1312", "Furnace, hot face, backing", "TM woven high-silica/SiC hot face; braided slag-basalt backing kept below about 800 C", "Zero-tungsten heat-only face (rule R2)"],
 ["1314", "Leak sump", "TC-lined concrete or precast sump", "No tungsten"],
 ["1316", "Dual-layer ceramic nanofilter active layer", "Porous ceramic nanofilter layers", "Not ion-peened (rule R6); no tungsten"],
 ["1318", "Nanofilter housing or seal", "TC ceramic or stainless steel housing; ion-peened ceramic seal faces", "Ion-peening allowed here only"],
 ["slurry zones", "Encapsulated wear hybrid liner", "TM+ hermetically encapsulated light-tungsten wear hybrid", "Erosive slurry zones only; never a shield, never a hot face, never on the active filter layer (rule R8)"],
], BW)
table(TIER_HDR, [
 ["Tier C", "C1", "Lining tiles for buried vaults and chamber walls", "TC; zero-tungsten"],
 ["Tier C", "C2", "Woven mesh screen for ash dewatering", "Woven high-silica or slag-basalt mesh screen"],
 ["Tier M", "M1", "Hot-face lining for furnace zones above about 880 C", "TM woven high-silica/SiC; slag-basalt backing; zero-tungsten"],
 ["Tier M", "M2", "Ceramic-lined leach vessels", "TC or TM ceramic lining"],
 ["Tier P", "P1", "Integrated buried vault of precast wall, slag-basalt rebar grid, ceramic lining, and leak sumps", "Precast + slag-basalt rebar + TC lining"],
 ["Tier P", "P2", "Encapsulated wear hybrid only in erosive slurry zones", "TM+ wear liner, localized to slurry zones"],
], TW)

# ---------------- PART VIII ----------------
s("40.9 Standalone Part VIII: Energy, power, and civil infrastructure materials architecture (FIG. 14)")
p("Parts list and sub-assemblies. Transformer vault sub-assembly: hardened grid transformer vault (1400), non-magnetic Tier C ceramic or precast wall (1402), salt-thermal or phase-change jacket (1404), transformer (1406). Fuel-cell sub-assembly: solid-oxide fuel-cell hot bay (1408), Tier M woven surround (1410). Wall sub-assembly: precast wall (1412), slag-basalt braided rebar grid (1414).")
p("Assembly sequence and build chain. Step 1: precast the non-magnetic vault walls (1402) and precast walls (1412) with the slag-basalt braided rebar grid (1414) in place of steel rebar where a non-magnetic wall is needed. Step 2: set the vault walls, seal the joints, and apply TC facing. Step 3: install the transformer (1406) and fit the salt-thermal or phase-change jacket (1404) in ceramic containment. Step 4: line the fuel-cell hot bay (1408) with the TM woven surround (1410) and install the stack. Step 5: apply the same non-magnetic TC wall to buried cable coverings and buried energy-storage vaults, and TC facing to earth-sheltered and water-side structures. Step 6: inspect and commission.")
table(BOM_HDR, [
 ["1400, 1402", "Transformer vault, non-magnetic wall", "TC slag-basalt + La/Ce ceramic or precast wall with slag-basalt braided rebar", "No steel rebar where non-magnetic; no tungsten"],
 ["1404", "Salt-thermal or phase-change jacket", "Molten salt or salt-hydrate PCM in ceramic containment", "No tungsten"],
 ["1406", "Transformer", "Commercial grid transformer", "None specific"],
 ["1408, 1410", "Fuel-cell hot bay, woven surround", "TM woven high-silica/SiC surround", "Zero-tungsten heat-only face (rule R2)"],
 ["1412, 1414", "Precast wall, braided rebar grid", "Precast concrete or ceramic wall; slag-basalt braided rebar grid", "No tungsten"],
], BW)
table(TIER_HDR, [
 ["Tier C", "C1", "Precast wall with slag-basalt rebar grid", "Precast + slag-basalt braided rebar"],
 ["Tier C", "C2", "Tier C facing for buried vaults", "TC; zero-tungsten"],
 ["Tier M", "M1", "Fire-rated hot-face panels for fuel-cell or furnace bays", "TM woven high-silica/SiC; zero-tungsten"],
 ["Tier M", "M2", "Phase-change or salt-thermal jacket in ceramic containment", "PCM or molten salt; TC containment"],
 ["Tier P", "P1", "Hardened transformer vault combining ceramic, precast, and a salt-thermal jacket", "TC + precast + slag-basalt rebar + salt jacket"],
 ["Tier P", "P2", "Buried energy-storage vaults", "Non-magnetic TC or precast wall"],
], TW)

# ---------------- PART IX ----------------
s("40.10 Standalone Part IX: Lead-free medical and diagnostic room shielding (FIG. 14)")
p("Parts list and sub-assemblies. Room: medical radiotherapy, diagnostic, or nondestructive-testing room (1500). Wall sub-assembly: architectural walls (1502), hydrogen-rich layer with boron (1504), lanthanide or piano-key gadolinium layer (1506), La/Ce ceramic buffer (1508), noble-gas ion-peened skin (1510). Door sub-assembly: door assembly (1512) carrying the same layered shield.")
p("Assembly sequence and build chain. Step 1: survey the room (1500) and lay out wall and door openings. Step 2: frame the architectural walls (1502) with steel or timber studs or masonry backup. Step 3: fabricate lead-free layered panels in the order hydrogen-rich layer with boron (1504), lanthanide or piano-key gadolinium layer (1506), La/Ce ceramic buffer (1508), optional tungsten or tungsten boride layer for higher-energy rooms, and ion-peened skin (1510). Step 4: mount panels to the framing with staggered joints and lap strips so no straight seam passes through the shield. Step 5: build the door assembly (1512) with the same stack and overlapping shielded edges, and hang it on rated hardware. Step 6: finish with a cleanable surface and survey the room for shielding acceptance.")
table(BOM_HDR, [
 ["1500", "Medical or diagnostic room", "Conventional building structure", "Lead-free; facility rooms only"],
 ["1502", "Architectural walls", "Steel or timber stud framing or masonry backup with lead-free shield panels", "No lead"],
 ["1504", "Hydrogen-rich layer with boron", "Hydrogen-rich moderator with boron or enriched boron-10", "No lead"],
 ["1506", "Lanthanide or piano-key gadolinium layer", "Piano-key gadolinium trace, about 1.0 to 3.5 wt% Gd2O3", "Excluded from wearable and consumer items"],
 ["1508", "La/Ce ceramic buffer", "La/Ce-doped SiC/Al2O3 ceramic", "No lead"],
 ["1510", "Noble-gas ion-peened skin", "Ar+, He+, or mixed ion-peened ceramic skin, 98.5 to 99.4 percent theoretical density", "No lead"],
 ["wall stack", "Optional photon-stopper layer", "Tungsten or tungsten boride layer in the facility wall where higher photon energy requires it", "Architectural facility walls and doors only (rule R7)"],
 ["1512", "Door assembly", "Same lead-free layered stack in a steel door shell with overlapping edges", "No lead; no wearable use"],
], BW)
table(TIER_HDR, [
 ["Tier C", "C1", "Cleanable shell panels on equipment housings that are not worn", "TC ceramic shell panels; zero-tungsten"],
 ["Tier C", "C2", "Lead-free room panels", "Hydrogen-rich + boron, lanthanide, La/Ce ceramic, ion-peened skin; no lead"],
 ["Tier M", "M1", "Lead-free graded-Z room panels with ion-peened skin at standard wall thickness", "Layered lead-free stack; tungsten optional only where photon energy requires it"],
 ["Tier M", "M2", "Lead-free door panels matched to the Tier M wall stack", "Same stack as M1 in door shell"],
 ["Tier P", "P1", "Full graded-Z room and door assemblies with optimized piano-key gadolinium and boron-10 balance", "TP stack including tungsten or tungsten boride where required; facility walls and doors only"],
 ["Tier P", "P2", "Full graded-Z assembly with cleanable ion-peened finish and surveyed acceptance", "TP stack; lead-free"],
], TW)

s("40.11 Cross-Part consistency summary")
p("Across Parts I-IX the structural metals are consistent: 304L stainless steel for hulls, nozzle walls, cylinder sections, and the forged interlock ring with its 20 mm to 24 mm doubler; Ti-6Al-4V for mini landing legs; and Al-Li or composite for the braced third crew-egress arch. Heat-only faces use zero-tungsten TM woven high-silica/SiC mesh, and structural and corrosion facings use zero-tungsten TC slag-basalt + La/Ce ceramic. Tungsten shielding appears only in the localized Tier P crew storm-shelter zone of crewed pods, the compact orbital controller vault (1104), and lead-free architectural medical room walls and doors, and the TM+ wear hybrid appears only in Part VII erosive slurry zones. The compressible tunnel gasket, the active nanofilter layer, reflector films, buoyant marine hulls, and wearable or consumer items keep their stated exclusions. Each Part lists multiple options in each of Tier C, Tier M, and Tier P.")

doc = SimpleDocTemplate(PART, pagesize=letter, leftMargin=0.85*inch, rightMargin=0.75*inch, topMargin=0.85*inch, bottomMargin=0.7*inch, title="MYSTERIUM-BUNDLE-11 Section 40", author="the project")
doc.build(story, onFirstPage=header_footer, onLaterPages=header_footer)

w = PdfWriter()
for pg in PdfReader(SRC).pages:
    w.add_page(pg)
for pg in PdfReader(PART).pages:
    w.add_page(pg)
with open(OUT, "wb") as f:
    w.write(f)
os.chmod(OUT, 0o600)
print("spec pages", len(w.pages), "added", len(PdfReader(PART).pages), "start", START)
