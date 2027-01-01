#!/usr/bin/env python3
import os
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
)
from reportlab.lib import colors

OUT_PDF = "/workspace/legal/oil-family-bundle-08-2026-12-26/04-SPECIFICATION-BUNDLE-08.pdf"

TITLE = (
    "MODULAR HORIZONTAL STAGED-VACUUM SAWTOOTH AND CHARGED-MESH CASCADE "
    "CRUDE OIL REFINING, HIGH-TEMPERATURE CERAMIC NANOFILTRATION, AND "
    "INTEGRATED ZERO-WASTE BYPRODUCT RECOVERY SYSTEMS"
)
DOCKET = "MYSTERIUM-BUNDLE-08"

def header_footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Times-Roman", 9)
    canvas.drawString(1.0 * inch, 10.5 * inch, f"Docket No.: {DOCKET}")
    canvas.drawRightString(7.5 * inch, 10.5 * inch, "PROVISIONAL PATENT APPLICATION")
    canvas.line(1.0 * inch, 10.42 * inch, 7.5 * inch, 10.42 * inch)
    canvas.drawCentredString(4.25 * inch, 0.55 * inch, f"- {doc.page} -")
    canvas.restoreState()

def build_pdf():
    doc = SimpleDocTemplate(
        OUT_PDF,
        pagesize=letter,
        leftMargin=1.0 * inch,
        rightMargin=1.0 * inch,
        topMargin=1.0 * inch,
        bottomMargin=0.9 * inch,
        title=TITLE,
        author="the project",
    )

    styles = getSampleStyleSheet()
    s_title = ParagraphStyle(
        "SpecTitle", parent=styles["Normal"], fontName="Times-Bold",
        fontSize=13, leading=17, alignment=TA_CENTER, spaceAfter=14
    )
    s_meta = ParagraphStyle(
        "SpecMeta", parent=styles["Normal"], fontName="Times-Roman",
        fontSize=10.5, leading=14, alignment=TA_CENTER, spaceAfter=14
    )
    s_h1 = ParagraphStyle(
        "SpecH1", parent=styles["Normal"], fontName="Times-Bold",
        fontSize=11.5, leading=15, alignment=TA_LEFT, spaceBefore=14, spaceAfter=6,
        keepWithNext=True
    )
    s_h2 = ParagraphStyle(
        "SpecH2", parent=styles["Normal"], fontName="Times-Bold",
        fontSize=10.5, leading=14, alignment=TA_LEFT, spaceBefore=10, spaceAfter=4,
        keepWithNext=True
    )
    s_body = ParagraphStyle(
        "SpecBody", parent=styles["Normal"], fontName="Times-Roman",
        fontSize=10.5, leading=15.5, alignment=TA_JUSTIFY, spaceAfter=7
    )
    s_claim = ParagraphStyle(
        "SpecClaim", parent=styles["Normal"], fontName="Times-Roman",
        fontSize=10.5, leading=15, alignment=TA_JUSTIFY, leftIndent=18, firstLineIndent=-18, spaceAfter=7
    )
    s_tbl = ParagraphStyle(
        "SpecTbl", parent=styles["Normal"], fontName="Times-Roman",
        fontSize=8.5, leading=11, alignment=TA_LEFT
    )

    story = []
    pnum = [0]

    def para(text):
        pnum[0] += 1
        story.append(Paragraph(f"<b>[{pnum[0]:04d}]</b> {text}", s_body))

    def h1(text):
        story.append(Paragraph(text, s_h1))

    def h2(text):
        story.append(Paragraph(text, s_h2))

    def add_table(headers, rows, col_widths=None):
        data = [[Paragraph(f"<b>{h}</b>", s_tbl) for h in headers]]
        for r in rows:
            data.append([Paragraph(str(cell), s_tbl) for cell in r])
        t = Table(data, colWidths=col_widths, repeatRows=1)
        t.setStyle(TableStyle([
            ("GRID", (0, 0), (-1, -1), 0.5, colors.black),
            ("BACKGROUND", (0, 0), (-1, 0), colors.whitesmoke),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("TOPPADDING", (0, 0), (-1, -1), 4),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
            ("LEFTPADDING", (0, 0), (-1, -1), 5),
            ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ]))
        story.append(t)
        story.append(Spacer(1, 10))

    # Title Block
    story.append(Paragraph(TITLE, s_title))
    story.append(Paragraph(
        f"<b>Inventor:</b> the project (California, US)<br/>"
        f"<b>Docket Number:</b> {DOCKET} | <b>Application Type:</b> U.S. Provisional Patent Application (35 U.S.C. 111(b))<br/>"
        f"<b>Field Classification:</b> Strictly Civilian Industrial Petroleum Refining, High-Temperature Ceramic Filtration, and Mineral Recovery",
        s_meta
    ))

    # SECTION 1: FIELD OF THE INVENTION
    h1("1. TECHNICAL FIELD")
    para(
        "The present disclosure relates generally to civilian industrial petroleum refining, low-profile staged-vacuum "
        "hydrocarbon fractionation, electrically energized crude oil separation, high-temperature ceramic nanofiltration, "
        "and zero-waste chemical and critical-mineral byproduct recovery. More specifically, the disclosure provides an "
        "integrated five-part refining architecture comprising: (1) a horizontal staged-vacuum sawtooth-chamber crude oil "
        "refinery having midspan-tilted 5.5-degree sloped base floors, pipe drip corners, a sloped bottom crude entry, "
        "Layout C hybrid naphtha reflux piping, front-end brine and electric/chemical pre-stripping, and spark-free "
        "electrostatic rods with external induction trim; (2) a standalone or hybrid-combo furnace-free all-electric "
        "charged-mesh vacuum cascade pipe refinery with a strictly non-arc resistive or inductive bottom cake finisher "
        "and closed-loop sour-water, sulfuric-acid, and C1-C4 self-power utilities; (3) a domestic 600 C sintered silicon "
        "carbide (SiC) and alumina-zirconia (Al2O3-ZrO2) dual-layer 20 nm ceramic nanofilter for both indirect flue-gas "
        "jackets and aggressive acid/alkali mineral leach streams; and (4) a mass-conserved and acid-conserved four-module "
        "zero-waste byproduct recovery hub producing calcined needle coke, electric-vehicle (EV) synthetic graphite, "
        "high-modulus/ultra-high-modulus (HM/UHM) mesophase pitch carbon fiber, vanadium pentoxide (V2O5), nickel sulfate "
        "hexahydrate (NiSO4.6H2O), lanthanum oxide (La2O3), cerium oxide (CeO2), and clean supplementary cementitious "
        "material (SCM) pozzolan."
    )

    # SECTION 2: BACKGROUND
    h1("2. BACKGROUND OF THE INVENTION")
    para(
        "Conventional petroleum refineries separate crude oil using massive vertical atmospheric distillation towers "
        "and vertical vacuum distillation columns that frequently reach 150 to 180 feet in height, fed by open-flame "
        "fired crude furnaces. Because conventional towers operate under high thermal load and steep hydrostatic heads, "
        "heavy hydrocarbon fractions experience localized film overheating above 380 C, triggering rapid thermal cracking, "
        "asphaltene precipitation, and wall coking. Fouling inside furnace tubes and flat-bottom distillation chambers "
        "creates stagnant dead puddles that require continuous re-boiling, driving up fuel consumption, accelerating "
        "corrosion from residual chlorides and polar sulfur/nitrogen species, and forcing costly multi-week refinery "
        "turnarounds."
    )
    para(
        "At the same time, conventional crude desalters operate as isolated single-stage water-wash units that discard "
        "saline brine and fail to harvest dissolved industrial minerals or strip accessible front-end vanadium and nickel "
        "complexes prior to fluid catalytic cracking (FCC). Unstripped metals poison FCC zeolite catalysts, driving up "
        "catalyst replacement costs and generating thousands of metric tons per year of spent FCC equilibrium catalyst "
        "(E-cat) typically disposed of in industrial landfills despite containing valuable rare-earth oxides (La2O3 and CeO2)."
    )
    para(
        "Furthermore, decarbonization pressures and strict regional air-quality rules increasingly restrict open-flame "
        "fired heaters in urban, coastal, and carbon-priced jurisdictions. Prior electrified hydrocarbon heaters have "
        "focused primarily on high-temperature (~850 C) olefin steam-cracking coils rather than continuous vacuum crude "
        "fractionation. Meanwhile, conventional high-temperature fibrous polymer filters such as wet-electrospun "
        "polynaphthoylenebenzimidazole (PNBI) membranes rated near 443 C lose roughly 44% of structural durability under "
        "alkaline exposure and degrade in 500 to 600 C oxidizing flue gas or concentrated sulfuric-acid mineral-leach "
        "circuits. Similarly, prior downstream carbon and metal recovery units operate as disconnected off-site plants "
        "that purchase external grid power, market needle coke, and external sulfuric acid, causing severe capital and "
        "operating cost penalties."
    )
    para(
        "There therefore exists a compelling industrial need for a modular, low-profile, strictly civilian petroleum "
        "refining family that drastically lowers coking and thermal duty under staged vacuum, offers both a gas/FCC-hybrid "
        "sawtooth winner and a furnace-free all-electric charged-mesh cascade variant within one unified engineering "
        "platform, replaces fragile polymer filters with a 600 C acid- and alkali-resistant ceramic nanofilter, and "
        "closes the mass, water, sulfur/acid, and critical-mineral loops with zero external acid procurement and zero "
        "landfill waste."
    )

    # SECTION 3: SUMMARY OF THE INVENTION
    h1("3. SUMMARY OF THE INVENTION")
    para(
        "The present invention addresses these technical limitations through five interoperable civilian industrial "
        "subsystems that can be deployed individually in modular brownfield pods or integrated into a full zero-waste "
        "refining hub."
    )
    para(
        "In a first aspect, the disclosure provides a horizontal staged-vacuum sawtooth-chamber crude oil refinery "
        "system (100) having a low vertical profile of approximately 28 feet (an 84.4% height reduction relative to a "
        "conventional 180-foot tower) and a 42% footprint reduction. The horizontal manifold is partitioned into two "
        "distinct vacuum pressure zones separated by a sealed pressure bulkhead (116, Y|O): Stage A (110) operating at "
        "approximately 350 mmHg across chambers B (112) and Y (114) for ambient-temperature condensation (~100 C), and "
        "Stage B (120) operating at approximately 30 mmHg across chambers O (122) and R (124) for deep vacuum gas oil "
        "(VGO) flashing near 281 C (approximately 81 C below the 380 C thermal coking threshold). Each sawtooth chamber "
        "(200) pairs an angled upward-guiding sawtooth roof (202) with a midspan-tilted internal base floor (206) sloped "
        "at approximately 3.0 to 8.0 degrees, optimally 5.5 degrees, oriented Left-Low to Right-High while maintaining "
        "an identical internal chamber volume (volume ratio 1.000). The cooler left-low corner forms a dedicated pipe "
        "drip corner sump (208) for rapid counter-current drainage and sediment removal, while the elevated right-high "
        "side sits over the hot FCC heat zone (218) to provide enlarged vapor disengagement headroom and suppress hot-wall "
        "coking. A sloped bottom crude entry duct (106, 212) matched to the 5.5-degree Left-Low to Right-High orientation "
        "delivers low-turbulence crude feed with gravity-assisted sediment knock-out."
    )
    para(
        "In a related aspect, the horizontal manifold incorporates Layout C hybrid naphtha piping (126), injecting an "
        "8% to 12% metered flash-strip naphtha slip into hot deep-vacuum chamber R (124) together with single-diagonal "
        "half-V inter-tooth reflux conduits between same-pressure chamber pairs (R to O at 30 mmHg and Y to B at "
        "350 mmHg) while preserving the sealed Y|O bulkhead (116) and main cool liquid reflux on B to Y. This eliminates "
        "the 4.8x vacuum-pump expansion penalty observed in full R-first diagonal piping, cuts startup time by half "
        "(42.0 minutes to 21.0 minutes), cuts sour water by 44% to 65%, and saves approximately 38.6 MWth of reflux duty. "
        "Upstream, a front-end brine and electric/chemical pre-stripper (104) recycles 95.0% to 98.8% of wash water, "
        "removes 99.0% to 99.8% of salts and chlorides, recovers NaCl/Mg/Br minerals, and executes front-door removal of "
        "15% to 35% of accessible vanadium and nickel. Inside the chambers, spark-free dielectric-insulated electrostatic "
        "rods (214) operating at 3 to 7 kV/cm (<30% dielectric breakdown, Class I Division 1 compliant) knock down polar "
        "sulfur, nitrogen, asphaltenes, and mist, while external AC induction coils (216) provide +/- 2.0 C thermal trim."
    )
    para(
        "In a second aspect, the disclosure provides a standalone, furnace-free all-electric charged-mesh vacuum cascade "
        "pipe refinery (300). Pre-filtered crude oil (302) flows continuously by gravity down an angled trunk pipe (304), "
        "which may be elevated on structural supports or buried underground inside a thermally stabilized soil envelope "
        "(322). Along the pipe length, crude passes sequentially through graded coarse-to-fine porous conductive ceramic "
        "or silicon carbide meshes (306, 308, 310) corresponding to naphtha, kerosene, diesel, heavy VGO, and residuum "
        "vacuum flash temperatures. Each mesh is energized by two strictly decoupled electrical circuits: a low-voltage "
        "resistive or inductive heating loop (312) that flashes neutral hydrocarbon cuts directly in the thin flowing "
        "film, and a current-limited, dielectric-insulated HVDC electrostatic loop (314, <30% breakdown) that strips "
        "polar sulfur/nitrogen gums, residual salts, and metal complexes. Flashed vapors exit through side sawtooth "
        "vapor dumps (318), dual swing-out cartridges (316) allow continuous online self-cleaning, and heavy bottoms "
        "enter a strictly non-arc resistive Joule or inductive bottom cake finisher (320) operating at 480 to 505 C "
        "with zero open electrical arc and zero fired furnace combustion CO2."
    )
    para(
        "In a third aspect, the disclosure provides a hybrid combo architecture (400) uniting a front-end charged-mesh "
        "polar pre-stripper (402) with the V3 horizontal staged-vacuum sawtooth manifold (404), a small catalytic "
        "hydrotreater polisher (420) for 10 ppm ultra-low-sulfur diesel (ULSD) compliance, and a closed-loop utility "
        "block comprising a first-stage cool mesh sour-water draw (406), a reinforced heat-and-expand flash chamber "
        "and/or DC electro-stripper (408) returning 95% to 97% recycled wash/cooling water (410), a wet sulfuric acid "
        "(H2SO4) and ammonium sulfate converter (414) converting captured H2S and NH3 (412) into on-site leach acid (416), "
        "and a clean C1-C4 light-gas solid-oxide fuel cell (SOFC) or generator self-power unit (418)."
    )
    para(
        "In a fourth aspect, the disclosure provides a domestic high-temperature dual-layer ceramic nanofilter module "
        "(500) rated to 600 C. Each tubular or flat-sheet element bonds an outer 20 nm active alumina-zirconia "
        "(Al2O3-ZrO2) ceramic nanofiber separation layer (506) onto a porous sintered silicon carbide (SiC) structural "
        "backbone (504) sealed with 600 C metallic/vermiculite gaskets (508) inside a jacketed housing (502). The "
        "module exhibits <=1.2% acid durability loss and <=2.4% alkali durability loss (an 18.3x improvement over 443 C "
        "polymer PNBI membranes), allowing dual duty on both strictly indirect 150 to 300 C FCC flue-gas heating "
        "jackets (510, 512; 0% O2-oil mixing; 93% SOx and 86% CO2 capture) and corrosive sulfuric-acid or alkaline "
        "critical-mineral leach slurries (514, 516, 518)."
    )
    para(
        "In a fifth aspect, the disclosure provides an integrated four-module zero-waste refinery byproducts hub (600) "
        "enforcing strict carbon and sulfur mass conservation with zero double-counting. The refinery aromatic FCC "
        "decant-oil precursor pool (602) is disjointly partitioned into 80% for Route A, 8% for Route B, and 12% for "
        "an unallocated refinery fuel/asphalt buffer (610). Route A provides a modular Tier P1a calcined needle-coke "
        "stop-point (604) coupled to an optional Tier P1b/P2 electric graphitization skid (606) powered entirely within "
        "the refinery's FCC waste-heat-recovery and expander electric power budget to yield >99.95% C EV synthetic "
        "graphite. Route B (608) converts the disjoint 8% decant-oil pool into HM/UHM mesophase pitch carbon fiber "
        "(420 to 750 GPa modulus, 500 to 900 W/m-K thermal conductivity) while returning non-mesophase pitch (609) to "
        "the asphalt/fuel pool. Module 3 (612) executes dual-door V2O5 (99.5%) and NiSO4.6H2O recovery from front-end "
        "brine/mesh captures and back-end resid/coke ash, while Module 4 (614) leaches spent FCC equilibrium catalyst "
        "(E-cat) for La2O3 and CeO2 on a shared on-site H2SO4 leach manifold (616) supplied 100% by captured refinery "
        "H2S (0.0 t/yr external acid purchase), with 600 C ceramic nanofilter clarification (618) recovering clean "
        "aluminosilicate SCM pozzolan for zero landfill waste."
    )

    # SECTION 4: BRIEF DESCRIPTION OF THE DRAWINGS
    h1("4. BRIEF DESCRIPTION OF THE DRAWINGS")
    para(
        "The accompanying black-and-white drawings, which are incorporated herein and constitute a part of this "
        "specification, illustrate strictly civilian industrial embodiments of the invention:"
    )
    para(
        "<b>FIG. 1</b> is a schematic system overview of the V3 horizontal staged-vacuum sawtooth-chamber crude oil "
        "refinery system (100), showing incoming crude feed (102), front-end brine/electric pre-stripper (104), "
        "parallel brownfield tie-in with fail-open damper (134), 5.5-degree sloped crude entry (106), Stage A 350 mmHg "
        "chambers B (112) and Y (114), sealed pressure bulkhead Y|O (116), Stage B 30 mmHg chambers O (122) and R (124), "
        "Layout C hybrid naphtha piping (126), vacuum pump/condenser train (128), indirect FCC flue heating jacket "
        "(130), and domestic 600 C ceramic nanofilter (132)."
    )
    para(
        "<b>FIG. 2</b> is a cross-sectional view of a single sawtooth flash chamber (200) illustrating the angled "
        "sawtooth roof (202), overhead vapor cut outlet nozzle (204), midspan-tilted 5.5-degree Left-Low to Right-High "
        "sloped internal base floor (206) maintaining constant internal volume (1.000x), low-corner pipe drip sump (208), "
        "tapered cup frustum base (210), sloped bottom crude entry duct (212), spark-free dielectric-insulated "
        "electrostatic rods (214), external AC induction trim coils (216), right-high hot FCC vapor headroom zone "
        "(218), and cooler left-low sediment drain sump (220)."
    )
    para(
        "<b>FIG. 3</b> is a schematic elevation view of the standalone all-electric charged-mesh vacuum cascade pipe "
        "refinery (300), depicting the crude line and brine pre-filter (302), downhill angled or underground buried "
        "cascade trunk pipe (304) within thermal envelope (322), graded conductive ceramic/SiC meshes (306, 308, 310), "
        "decoupled low-voltage resistive/inductive heating loop (312), decoupled current-limited HVDC stripping loop "
        "(314), dual swing-out self-cleaning cartridges (316), side sawtooth vapor dumps (318), and no-arc resistive "
        "Joule or inductive bottom cake finisher (320)."
    )
    para(
        "<b>FIG. 4</b> is a process flow block diagram of the hybrid combo architecture (400) combining a front-end "
        "charged-mesh polar pre-stripper (402), V3 horizontal staged-vacuum sawtooth section (404), catalytic polisher "
        "(420), first-stage cool mesh sour-water draw (406), heat-and-expand chamber / DC electro-stripper (408), "
        "recycled wash/cooling water return (410), captured H2S/NH3 acid-gas header (412), wet H2SO4 and ammonium "
        "sulfate converter (414), on-site H2SO4 leach supply (416), and clean C1-C4 SOFC/generator self-power unit (418)."
    )
    para(
        "<b>FIG. 5</b> is a cross-sectional structural diagram of the domestic 600 C sintered SiC + Al2O3-ZrO2 "
        "dual-layer 20 nm ceramic nanofilter assembly (500), illustrating pressure-rated jacketed housing (502), "
        "sintered SiC porous structural core (504), outer Al2O3-ZrO2 20 nm active nanofiber layer (506), 600 C seal "
        "gaskets (508), indirect flue-gas inlet (510) and clean gas outlet (512), acid/alkali leach slurry inlet (514), "
        "clarified pregnant leach solution outlet (516), and back-pulse ash/pozzolan cake discharge (518)."
    )
    para(
        "<b>FIG. 6</b> is a mass-conserved block diagram of the four-module zero-waste refinery byproducts hub (600), "
        "showing the disjoint 80%/8%/12% aromatic FCC decant-oil splitter (602), Module 1A Tier P1a calcined needle-coke "
        "stop-point (604), Module 1B optional FCC-powered electric EV graphite skid (606), Module 2 disjoint mesophase "
        "pitch carbon fiber line (608) with non-mesophase return (609), refinery buffer (610), shared on-site H2SO4 "
        "leach manifold (616), Module 3 dual-door V2O5/NiSO4 train (612), Module 4 spent FCC E-cat La2O3/CeO2 train "
        "(614), and 600 C ceramic nanofilter clarification with clean SCM pozzolan recovery (618)."
    )
    para(
        "<b>FIG. 7</b> is a phased modular deployment diagram (700) illustrating brownfield crude/FCC unit tie-in (702) "
        "via fail-open bypass damper (704) into Tier C commercial pods (710: Options C1, C2), Tier M middle/industrial "
        "blocks (720: Options M1, M2), Tier P private/top-end zero-waste hubs (730: Options P1a, P1b, P2), and the "
        "standalone all-electric cascade / hybrid combo drop-in variant (740)."
    )
    para(
        "<b>FIG. 8</b> is a strictly civilian industrial PLC/DCS process control and safety interlock diagram (800), "
        "connecting vacuum pressure-boundary sensors (802), Class I Division 1 HVDC current-limiter and breakdown "
        "monitor (804), decoupled thermal and external induction trim controller (806), zero-arc bottom cake finisher "
        "interlock (808), indirect flue-gas O2/hydrocarbon isolation monitor (810), twin N2 lock-chamber and "
        "swing-cartridge swap sequencer (812), and fail-open bypass damper / emergency N2 purge actuator (814)."
    )

    # SECTION 5: DETAILED DESCRIPTION OF THE INVENTION
    h1("5. DETAILED DESCRIPTION OF PREFERRED EMBODIMENTS")

    h2("5.1 Part 1: Horizontal Staged-Vacuum Sawtooth Refinery with 5.5-Degree Sloped Floors & Layout C Piping (FIGS. 1-2)")
    para(
        "Referring to FIG. 1, the horizontal staged-vacuum sawtooth-chamber refinery system (100) receives raw crude oil "
        "via feed line (102) at a reference commercial throughput of 150,000 barrels per day (bpd), equivalent to "
        "approximately 244.8 kg/s, though modular pods may be scaled down to 10,000 bpd or scaled upward via parallel "
        "trains. Prior to entering the vacuum chambers, raw crude passes through front-end brine and electric/chemical "
        "pre-stripper (104). Applying closed-loop brine separation upstream of thermal flashing recycles 95.0% to 98.8% "
        "of wash water, eliminates external brine disposal fees, strips 99.0% to 99.8% of chlorides, salts, and suspended "
        "sediment (preventing hydrochloric acid overhead corrosion in light chambers), harvests commercial NaCl, Mg, and "
        "Br salts (with optional lithium extraction only where geological brine concentrations warrant), and captures "
        "15% to 35% of accessible front-door vanadium and nickel complexes before the crude reaches downstream FCC "
        "catalysts."
    )
    para(
        "Pre-stripped crude enters the horizontal vacuum distillation manifold through sloped bottom crude entry "
        "manifold (106, 212). To avoid the enormous structural height (~180 ft) and hydrostatic bottoms pressure of "
        "conventional vertical columns, the manifold is arranged horizontally at a total elevation of approximately "
        "28 feet (-84.4% height, -42% plot footprint) and split into two pressure-isolated vacuum zones by sealed "
        "pressure bulkhead (116, Y|O). Stage A (110) comprises Chamber B (112, light naphtha/overhead cut) and Chamber Y "
        "(114, kerosene/light diesel cut) operating at a moderate vacuum of approximately 350 mmHg, allowing overhead "
        "condensation near ambient cooling temperatures (~100 C) without refrigeration. Stage B (120) comprises Chamber O "
        "(122, heavy diesel/light VGO) and Chamber R (124, heavy VGO/vacuum residuum) operating at a deep vacuum of "
        "approximately 30 mmHg, enabling rapid VGO flashing near 281 C, which stays roughly 81 C below the 380 C thermal "
        "coking onset. Staging vacuum across bulkhead (116) cuts overall furnace thermal duty by 30.8% relative to "
        "atmospheric distillation and reduces vacuum pump electrical load from 15.78 MW (single deep-vacuum train) down "
        "to approximately 2.90 to 3.35 MW in vacuum pump and ambient condenser train (128)."
    )
    para(
        "Inter-chamber reflux and heat integration are governed by Layout C hybrid naphtha piping (126). In Layout C, "
        "an 8% to 12% metered flash-strip naphtha slip is injected into hot Chamber R (124), paired with single-diagonal "
        "half-V inter-tooth liquid/vapor transfer pipes connecting only same-pressure chamber pairs (R to O across "
        "30 mmHg, and Y to B across 350 mmHg), while sealed pressure bulkhead (116) strictly prevents 350 mmHg vapor "
        "expansion into the 30 mmHg Stage B pumps and main cool liquid reflux continues across B to Y. First-order "
        "engineering comparisons against Layout A (direct metered B->Y->O->R) and Layout B (100% R-first full diagonal, "
        "which triggers a 4.8x vacuum-pump expansion penalty to 13.92 MW) confirm that Layout C cuts startup time from "
        "42.0 minutes to 21.0 minutes, reduces sour-water generation by 44.0% to 64.9%, boosts reflux heat recovery to "
        "approximately 38.6 MWth, and incurs only +0.45 MW incremental vacuum-pump draw. Both direct metered piping and "
        "half-V diagonal piping remain selectable configuration options depending on crude slate."
    )
    para(
        "Referring now to FIG. 2, each individual sawtooth flash chamber (200) combines an angled sawtooth roof (202) "
        "rising toward overhead vapor outlet nozzle (204) with a midspan-tilted internal base floor (206) inclined at "
        "3.0 to 8.0 degrees, and optimally 5.5 degrees, oriented Left-Low to Right-High. Because floor (206) is pivoted "
        "about its horizontal midspan, the total internal chamber volume remains strictly conserved (volume ratio = "
        "1.000) with zero increase in vessel height or shell steel mass. At the optimal 5.5-degree tilt, liquid drainage "
        "time drops by 71.1%, stagnant dead-puddle volume drops by 70.5%, liquid holdup drops by 35.2%, floor coking "
        "drops by 78.4%, and vapor pressure drop decreases by 8.8%, while the shallow right-hand end retains roughly "
        "half of nominal liquid pool depth to prevent vapor short-circuiting. Steeper tilts (e.g., 8.0 degrees) drain "
        "marginally faster but reduce high-side pool depth by ~70%, increasing vapor-bypass risk."
    )
    para(
        "Crucially, the Left-Low to Right-High orientation (Direction A, composite engineering score 0.841 vs. 0.608 "
        "for reversed Direction B) positions the elevated right-high side directly above the hot FCC indirect heat-"
        "transfer zone (218), providing expanded vapor disengagement headroom where flash velocity peaks, while "
        "directing heavy tar, coke precursors, and mineral sediment downhill away from hot metal into low-corner pipe "
        "drip sump (208) and cooler left-low sediment drain sump (220). An alternate Direction B (Left-High to "
        "Right-Low) is disclosed solely for gravity-fed installations requiring unpumped bottoms suction directly into "
        "a lower right-side FCC riser where roof geometry already provides excess vapor headroom. Beneath the chamber, "
        "tapered cup frustum base (210) provides a 3.2x frustum steam-stripping velocity boost, holding metal film "
        "temperatures near 323 C (-99.7% coking, ~7.3-year projected run length). Sloped bottom crude entry duct (212), "
        "matched to the same 5.5-degree Left-Low to Right-High incline, adds 18% to 38% sediment/asphaltene knock-out "
        "and cuts inlet turbulence by 12% to 28%. Under strict energy conservation, lower fouling thermal resistance "
        "(~1.87 MWth middle case) and reduced dead-puddle re-boiling (~1.50 MWth middle case) save 2.06 to 4.68 MWth "
        "(2.2% to 5.0% of 93.53 MWth staged duty), which may be taken as a single non-double-counted credit: reduced "
        "furnace fuel firing, 1.98 to 4.58 MWe avoided electric-rod import, or 0.37 to 1.22 MWe net organic Rankine "
        "cycle (ORC) power export."
    )
    para(
        "Suspended within chamber (200) are spark-free dielectric-insulated electrostatic rods (214) energized at 3 to "
        "7 kV/cm (<30% dielectric breakdown voltage, strictly current-limited for Class I Division 1 hazardous locations, "
        "drawing ~0.34 MW at 150k bpd). Rods (214) strip 28% to 58% (middle 44%) of polar sulfur, nitrogen, and "
        "asphaltene compounds and capture ~86% of entrained water/mist droplets without generating any electrical arc. "
        "Mounted externally along the vessel wall are non-intrusive AC induction thermal trim coils (216) providing "
        "+/- 2.0 C cut-point temperature stability. FCC regenerator exhaust (650 to 730 C) feeds indirect flue-gas "
        "heating jacket (130) at 150 to 300 C with strict metallic wall separation (0% O2-oil mixing), supplying up to "
        "72% of oven thermal duty and generating 9.5 to 22.4 MW (middle 15.5 MW) of net on-site electricity via "
        "waste-heat recovery and expander turbines. Heavy solids are discharged through twin nitrogen-purged sealed "
        "lock-chamber trays (~99.2% uptime), and parallel brownfield tie-in (134) incorporates a fail-open bypass "
        "damper allowing a 3-day live refinery tie-in without shutting down an operating crude unit."
    )

    h2("5.2 Part 2: Standalone All-Electric Charged-Mesh Vacuum Cascade Pipe Refinery (FIG. 3)")
    para(
        "Referring to FIG. 3, where low-cost electricity, zero-emission permitting, or tight urban/brownfield "
        "footprints preclude fired furnaces, the disclosure provides standalone all-electric charged-mesh vacuum "
        "cascade pipe refinery (300). Incoming crude passes through crude line and brine pre-filter (302) and enters "
        "downhill angled vacuum cascade trunk pipe (304). Pipe (304) may be mounted on an elevated downhill rack or "
        "buried underground inside thermally stabilized soil envelope (322), which minimizes ambient heat loss, "
        "eliminates skyline visual impact, and provides passive secondary containment."
    )
    para(
        "Inside trunk pipe (304), crude oil flows continuously by gravity through a series of graded porous conductive "
        "ceramic or silicon carbide meshes: coarse Stage 1 mesh (306, naphtha flash ~99.8 C), intermediate Stage 2-4 "
        "meshes (308: kerosene ~185.0 C, diesel ~182.8 C under deeper vacuum transition, heavy VGO ~280.7 C), and fine "
        "Stage 5 mesh (310, vacuum residuum ~378.2 C). Vacuum operation cuts total separation thermal duty by 24.1% to "
        "35.8% (middle 30.8%, matching V3 staged duty of 93.53 MWth at 150k bpd) with zero fired furnace (0 MW fired "
        "duty, 0 t/yr furnace combustion CO2, wiping out ~86,215 t/yr of heater CO2). Each mesh stage is served by two "
        "physically and electrically decoupled loops: low-voltage resistive or inductive heating loop (312) supplying "
        "exact boiling-point thermal energy directly into the thin liquid film, and current-limited, dielectric-"
        "insulated HVDC stripping loop (314) operating at 3.0 to 7.0 kV/cm (breakdown ratio 0.12 to 0.28, strictly "
        "<30%). Neutral fuel molecules flash cleanly by boiling point and exit through side sawtooth vapor dump outlets "
        "(318), while sequential electrostatic exposure strips 50.2% to 73.1% (middle 63.0%) of polar sulfur, nitrogen, "
        "gums, and metal complexes. To prevent asphaltene plugging, each mesh stage incorporates dual swing-out "
        "self-cleaning cartridges (316) with automated polarity reversal and hot-solvent flush, achieving 97.2% to "
        "99.3% online availability."
    )
    para(
        "Heavy vacuum residuum reaching the bottom of trunk pipe (304) enters strictly non-arc electric bottom cake "
        "finisher (320). Finisher (320) uses direct resistive Joule heating or electromagnetic induction baking at "
        "480 to 505 C (drawing 14.68 to 16.24 MWe at 150k bpd) to convert residuum (~34.28 kg/s) at 20% to 28% coke "
        "yield into 216,186 to 302,660 t/yr of finished needle coke and anode coke with zero open arc flash and zero "
        "fired coker furnace. Including the cake finisher, total electric demand at 150k bpd is 59.40 to 89.96 MWe "
        "(buried, middle 70.57 MWe) or 59.92 to 91.33 MWe (elevated, middle 71.32 MWe). Head-to-head energy benchmarks "
        "at $4/MMBtu natural gas confirm that V3 Hybrid Sawtooth achieves the lowest operating energy cost at standard "
        "grid power prices ($20 to $75/MWh), while the All-Electric Cascade wins on raw energy cost below ~$11.5/MWh "
        "(or ~$15.0/MWh excluding electric cake finishing, e.g., stranded hydro, nuclear, or curtailed renewables) and "
        "dominates zero-emission and carbon-taxed markets."
    )

    h2("5.3 Part 3: Hybrid Combo Architecture & Closed-Loop Water/Acid/Self-Power Utilities (FIG. 4)")
    para(
        "Referring to FIG. 4, hybrid combo system (400) couples front-end charged-mesh polar pre-stripper section (402) "
        "ahead of V3 horizontal staged-vacuum sawtooth section (404). This configuration delivers superior raw-cut "
        "cleanliness for heavy sour crudes without paying full electric heating costs across the entire crude slate. "
        "Because certain thiophenic sulfur atoms are covalently bound inside neutral diesel hydrocarbons rather than "
        "existing as free polar species, a compact downstream catalytic hydrotreater polisher (420) finishes middle "
        "distillate to 10 ppm ultra-low-sulfur diesel (ULSD) with substantially reduced hydrogen consumption and "
        "extended catalyst life."
    )
    para(
        "Closed-loop water and acid-gas utilities operate identically across the All-Electric Cascade and Hybrid Combo "
        "embodiments. Trace wash water and brine flash immediately at the coolest first mesh stage as sour water (406) "
        "carrying dissolved H2S and NH3. Sour water (406) is processed in reinforced heat-and-expand flash chamber "
        "and/or DC electro-stripper (408), returning 95.0% to 97.0% recycled wash and cooling water (410; 951.5 to "
        "1,503.6 m3/day recycled, requiring only 46.5 to 50.6 m3/day fresh makeup). Stripped H2S (3,088 to 9,265 t/yr) "
        "and NH3 (309 to 1,158 t/yr) travel via acid-gas header (412) to wet sulfuric acid converter and ammonium "
        "sulfate unit (414), strictly conserving sulfur atoms to produce 8,888 to 26,664 t/yr of commercial H2SO4 "
        "(1,778 to 7,999 t/yr routed directly to on-site metal leaching via header (416), with the balance sold or "
        "combined with NH3 to yield 1,198 to 4,493 t/yr of agricultural ammonium sulfate fertilizer). Clean light "
        "C1-C4 off-gas (28.16 to 78.83 MWth) feeds SOFC or generator self-power unit (418) to generate 12.67 to "
        "45.72 MWe of on-site power (covering 14.1% to 77.0% of electric mesh load when grid power exceeds ~$45/MWh, "
        "or exported as fuel gas when grid power is cheaper, e.g., $20/MWh)."
    )

    h2("5.4 Part 4: Domestic 600 C Sintered SiC + Al2O3-ZrO2 Dual-Layer 20 nm Ceramic Nanofilter (FIG. 5)")
    para(
        "Referring to FIG. 5, high-temperature ceramic nanofilter module (500) replaces organic high-temperature polymer "
        "membranes (such as 443 C wet-electrospun PNBI filters, which suffer ~44% alkali durability degradation) with "
        "an all-inorganic U.S.-manufacturable dual-layer ceramic architecture rated for continuous service up to 600 C. "
        "Within pressure-rated jacketed housing (502), tubular or multichannel elements comprise a porous sintered "
        "silicon carbide (SiC) structural backbone (504) providing thermal-shock resistance and high flux, bonded to "
        "an outer 20 nm active separation layer (506) of electrospun or sol-gel coated alumina-zirconia (Al2O3-ZrO2) "
        "ceramic nanofibers. Elements are mounted using 600 C-rated metallic/vermiculite compression seals (508)."
    )
    para(
        "In gas-phase refinery service, indirect FCC flue gas enters inlet (510) at 150 to 300 C (strictly isolated "
        "from hydrocarbon vapors for 0% O2-oil mixing), capturing ultrafine catalyst fines and feeding downstream "
        "gas-cleaning outlet (512) achieving ~93% SOx capture and ~86% CO2 capture readiness. In liquid-phase "
        "hydrometallurgical service, corrosive hot sulfuric-acid or alkaline leach slurries enter inlet (514), where "
        "the SiC + Al2O3-ZrO2 membrane exhibits <=1.2% acid durability loss and <=2.4% alkali durability loss (18.3x "
        "more alkali-durable than PNBI), delivering crystal-clear pregnant leach solution (516) carrying dissolved "
        "V, Ni, La, and Ce while automated back-pulse cleaning discharges dewatered ash or clean pozzolan cake (518)."
    )

    h2("5.5 Part 5: Four-Module Zero-Waste Refinery Byproducts Recovery Hub (FIG. 6)")
    para(
        "Referring to FIG. 6, zero-waste byproducts hub (600) enforces strict mass, carbon, and sulfuric-acid "
        "conservation across four modular recovery lines with zero double-counting against base fuel refining. "
        "Aromatic low-sulfur FCC decant oil (72,000 to 118,000 t/yr at 150k bpd, middle 95,000 t/yr) enters disjoint "
        "splitter (602) which partitions exactly 80% to Route A, 8% to Route B, and 12% to unallocated refinery "
        "fuel/asphalt buffer (610) (sum = 100.0%)."
    )
    para(
        "In Route A, Module 1A (604) provides a standalone modular Tier P1a calcined needle-coke stop-point yielding "
        "19,584 to 39,648 t/yr (middle 28,880 t/yr) of premium needle coke ($1,600 to $2,600/t), allowing operators "
        "to monetize carbon upgrades at lower initial CapEx. Optionally, Module 1B (606) diverts 50% of calcined "
        "needle coke (9,792 to 19,824 t/yr, charging full forgone needle-coke revenue to eliminate double-counting) "
        "into an on-site electric graphitization skid drawing 5.45 to 8.83 MWe (5.5 to 8.5 kWh/kg), entirely within "
        "the refinery's FCC waste-heat-recovery electric budget (8.83 to 23.74 MWe), to produce 5,386 to 13,480 t/yr "
        "of >99.95% C battery-grade EV synthetic graphite."
    )
    para(
        "In Route B, Module 2 (608) processes the disjoint 8% decant-oil stream (5,760 to 9,440 t/yr) via thermal "
        "soaking and melt spinning into 1,613 to 3,398 t/yr of spinnable mesophase pitch and 887 to 2,311 t/yr of "
        "high-modulus/ultra-high-modulus (420 to 750 GPa) and high-thermal-conductivity (500 to 900 W/m-K) pitch-based "
        "carbon fiber (drawing 4.01 to 6.60 MWe), while returning non-mesophase heavy pitch (609) directly to refinery "
        "fuel/asphalt pool (610)."
    )
    para(
        "For critical-mineral recovery, shared on-site H2SO4 leach manifold (616) receives 1,778 to 7,999 t/yr of "
        "on-site sulfuric acid synthesized from captured refinery H2S. Module 3 (612) executes dual-door metal capture "
        "from crudes containing 40 to 210 ppm V and 18 to 85 ppm Ni: 18% to 30% front-door capture at the brine/mesh "
        "pre-stripper plus 53.3% to 57.4% back-door capture from resid/coke ash leached with 918 to 4,199 t/yr of "
        "on-site H2SO4, yielding 294.0 to 2,207.2 t/yr of 99.5% V2O5 and 331.9 to 2,241.1 t/yr of battery-grade "
        "NiSO4.6H2O. Module 4 (614) leaches 1,200 to 2,400 t/yr of spent FCC equilibrium catalyst (1.5% to 3.0% REO) "
        "using 420 to 600 t/yr of shared on-site H2SO4 to yield 9.7 to 46.7 t/yr of La2O3 and 3.8 to 18.1 t/yr of CeO2. "
        "Combined acid demand (1,338 to 4,799 t/yr) stays strictly below on-site acid supply in all cases, resulting "
        "in 0.0 t/yr external sulfuric acid purchased. Downstream, 600 C ceramic nanofilter clarification unit (618) "
        "separates pregnant rare-earth and V/Ni liquors from 1,186 to 2,335 t/yr of detoxified aluminosilicate residue "
        "recovered as commercial SCM pozzolan for cement blending, achieving zero hazardous catalyst landfilling."
    )

    h2("5.6 Modular Build Tiers (Tier C, Tier M, Tier P) & Strictly Civilian Safety Controls (FIGS. 7-8)")
    para(
        "Referring to FIG. 7, phased deployment architecture (700) connects an existing brownfield refinery crude/FCC "
        "unit (702) via fail-open bypass damper and 3-day live parallel tie-in manifold (704) into three scalable "
        "commercial build tiers, each containing multiple selectable engineering options:"
    )
    para(
        "<b>Tier C (Commercial Entry Modular Pods, 710):</b> Option C1 provides a passive, zero-moving-parts 10,000 bpd "
        "horizontal slip-stream pod selectable with either direct metered or half-V diagonal piping. Option C2 upgrades "
        "to staged vacuum, Layout C hybrid piping, the domestic 600 C SiC-Al2O3-ZrO2 nanofilter, and the front-end "
        "brine pre-stripper."
    )
    para(
        "<b>Tier M (Middle / Industrial Scale Blocks, 720):</b> Option M1 deploys a full 150,000 bpd horizontal "
        "staged-vacuum sawtooth block with 5.5-degree sloped floors, Layout C piping, internal heating rods, and FCC "
        "waste-heat-to-power integration. Option M2 adds the front-end brine/electric pre-stripper, twin N2-purged "
        "sealed FCC lock-chamber trays, 600 C ceramic nanofilter, and spark-free electrostatic rods with external "
        "induction trim."
    )
    para(
        "<b>Tier P (Private / Top-End Zero-Waste Hubs, 730):</b> Option P1a adds the modular calcined needle-coke "
        "stop-point (Module 1A) at lower capital outlay. Option P1b adds the FCC-powered electric graphitization skid "
        "for EV synthetic graphite (Module 1B) and the disjoint 8% mesophase pitch carbon fiber line (Module 2). "
        "Option P2 completes the full zero-waste critical-mineral hub by adding Dual-Door V2O5/NiSO4 recovery "
        "(Module 3), spent FCC E-cat La2O3/CeO2 recovery with clean SCM pozzolan (Module 4), and 45Q-ready CO2 capture. "
        "Any tier may optionally incorporate standalone all-electric charged-mesh cascade or hybrid combo drop-in "
        "variant (740) for zero-emission or heavy-sour-crude sites."
    )
    para(
        "Referring to FIG. 8, all operations are governed by a strictly civilian industrial programmable logic "
        "controller / distributed control system (PLC/DCS) safety and interlock architecture (800). Pressure-boundary "
        "sensors (802) continuously monitor Stage A (350 mmHg), Stage B (30 mmHg), and differential pressure across "
        "sealed bulkhead Y|O (116). HVDC current-limiter and dielectric breakdown monitor (804) enforces strict <30% "
        "breakdown limits and instant microsecond trip protection for Class I Division 1 compliance. Thermal controller "
        "(806) decouples low-voltage resistive/inductive heating from HVDC stripping and regulates external induction "
        "trim within +/- 2.0 C. Zero-arc interlock (808) monitors current and bed temperature in bottom cake finisher "
        "(320) to preclude electrical arcing. Flue-gas O2/hydrocarbon monitor (810) verifies 0% O2-oil mixing across "
        "indirect jackets (130, 502). Automated sequencer (812) cycles twin N2-purged lock-chamber trays and dual "
        "swing-out mesh cartridges without breaking vacuum, while fail-open bypass damper and emergency N2 purge "
        "actuator (814) guarantees safe depressurization and uninterrupted brownfield refinery operation during any "
        "fault condition."
    )

    h2("5.7 Reference Parts List, Materials of Construction (BOM), and Modular Assembly Sequence")
    para(
        "To enable industrial fabrication and safe brownfield deployment across all commercial, middle, and top-end "
        "build tiers (FIGS. 1-8), Table 5.7 summarizes representative reference numerals, materials of construction "
        "(bill of materials), and dimensional/metallurgical ranges. Standard ASME Section VIII Division 1 vacuum-vessel "
        "and API 560/650 design margins apply, and alternative corrosion-resistant alloys or refractory ceramics having "
        "equivalent thermal and chemical ratings may be substituted without departing from the scope of the invention."
    )
    add_table(
        ["Subsystem / Parts", "Ref. Numerals", "Materials of Construction (BOM)", "Key Design / Fabrication Range"],
        [
            ["Sawtooth Manifold, Bulkhead & Sloped Floors", "100, 110-124, 200-210", "SA-387 Gr. 11/22 Cr-Mo steel shell w/ 410S or 316L clad; welded Y|O bulkhead", "5.5 deg (3-8 deg) floor tilt; 350 / 30 mmHg full-vacuum stiffener rings"],
            ["Sloped Crude Entry & Layout C Piping", "102, 106, 126, 212", "ASTM A335 P11/P22 Cr-Mo pipe; spiral-wound graphite/316L flanges", "5.5 deg entry incline; 8-12% metered R-first slip; half-V same-stage piping"],
            ["Spark-Free HVDC Rods & Induction Trim", "214, 216, 804, 806", "316L/Inconel 600 core rods in high-purity Al2O3 or fused-quartz sleeves; Litz Cu coils", "3-7 kV/cm (<30% V_bd), Class I Div 1; +/-2.0 C external AC induction trim"],
            ["All-Electric Cascade Trunk & Graded Meshes", "300, 304-316, 320, 322", "Vacuum-rated Cr-Mo/316L trunk; sintered conductive SiC/ceramic swing meshes; Joule/inductive finisher", "Coarse ~1.5-3.0 mm (naphtha) to fine ~50-200 um (resid); 480-505 C zero-arc"],
            ["Brine Pre-Stripper, Sour-Water & H2SO4 Loop", "104, 406-416, 616", "Alloy 625 / Hastelloy C-276 / PTFE-lined CS wetted parts; Ti Gr. 2/7 electro-stripper plates", "95-99% water recycle; 99%+ salt strip; 100% on-site H2SO4 (0.0 t/yr ext.)"],
            ["600 C Dual-Layer Ceramic Nanofilter", "132, 500-518, 618", "316L/Inconel 625 housing; porous sintered SiC core + 20 nm Al2O3-ZrO2 washcoat; exfoliated graphite/mica seals", "600 C continuous; <=1.2% acid & <=2.4% alkali loss; pulse-jet backflush"],
            ["4-Module Byproducts & Safety Interlocks", "600-614, 700-740, 800-814", "Refractory-lined coker/calciner; inductive graphitizer; Alloy 20/C-276 leach tanks; SIL-2/3 PLC/DCS", "80/8/12 disjoint decant split; fail-open damper; twin N2 lock-chamber trays"],
        ],
        col_widths=[1.45 * inch, 0.95 * inch, 2.25 * inch, 1.85 * inch]
    )
    para(
        "<b>Modular Fabrication and Parallel Brownfield Assembly Sequence:</b> (1) Shop-fabricate horizontal sawtooth "
        "chambers (112, 114, 122, 124), sealed Y|O bulkhead (116), 5.5-degree midspan-tilted internal base floors (206), "
        "and tapered cup frustum bases (210) on transportable structural steel skids, completing 100% radiographic weld "
        "inspection and ASME Sec. VIII Div. 1 vacuum/hydrostatic testing prior to shipment. (2) Install dielectric-sleeved "
        "electrostatic rods (214), external AC induction trim coils (216), and dual swing-out conductive SiC mesh cartridges "
        "(316) (for standalone cascade or hybrid combo builds), verifying Class I Div. 1 insulation resistance and current-limiter "
        "interlocks (804, 808). (3) Pre-set parallel brownfield foundations, indirect FCC flue-gas heating jackets (130), and "
        "the 600 C ceramic nanofilter skid (500) alongside the operating refinery without shutting down existing units. "
        "(4) Execute a rapid 3-day live parallel tie-in via fail-open bypass damper manifold (134, 704) connecting crude feed "
        "(102), brine pre-stripper (104), and Layout C vapor/reflux headers (126). (5) Perform nitrogen purge (812), full-vacuum "
        "leak check (350 mmHg / 30 mmHg), and O2-hydrocarbon isolation verification (810, 0% O2-oil mixing). (6) Ramp indirect "
        "thermal jackets and decoupled electric heating loops (312, 806) to operating temperatures while commissioning the "
        "closed-loop water/H2SO4 utility bus (406-418) and modular byproduct skids (604-618)."
    )

    h2("5.8 Subterranean and Buried Modular Vault Deployment")
    para(
        "Burial is not limited to the all-electric charged-mesh vacuum cascade pipe (300, 304) inside its "
        "thermally stabilized soil envelope (322). The horizontal staged-vacuum sawtooth refinery manifold (100), "
        "the 600 C ceramic nanofilter (500, 618), and the modular byproduct recovery skids (604-618) may likewise "
        "be installed underground, alone or together with the cascade pipe, inside one or more buried "
        "corrosion-resistant concrete, precast, or ceramic-lined subterranean vaults. A vault may be a standalone "
        "underground installation, or it may be co-located beneath an industrial or data-center surface footprint "
        "so that the surface land remains available for other use. Each vault includes top-access maintenance "
        "hatches for inspection and equipment removal, leak-containment sumps that retain released liquids inside "
        "the vault, and vapor or vent risers that carry displaced vapor and ventilation air to a safe surface "
        "discharge. The vault walls and lining isolate the buried equipment from wet soil and groundwater, while "
        "the shop-fabricated skid construction used for surface installation is retained so that chambers, filters, "
        "and recovery skids can be lowered through the hatches and connected through the parallel brownfield "
        "tie-in manifold (134, 704)."
    )

    # SECTION 6: EXAMPLE OPERATING & MASS-BALANCE PARAMETERS
    h1("6. EXAMPLE OPERATING, ENERGY & MASS-BALANCE PARAMETERS")
    para(
        "The following first-order engineering tables summarize directional operating, energy, mass-balance, and "
        "economics pointers for a 150,000 bpd (244.8 kg/s crude) reference unit under strict conservation of mass, "
        "energy, carbon, and sulfur (Worst / Middle / Best sensitivity cases; no over-unity claims; all figures are "
        "engineering design illustrations rather than limiting boundaries of the claims)."
    )

    add_table(
        ["Subsystem / Metric (150k bpd Ref.)", "Worst Case", "Middle Case", "Best Case"],
        [
            ["Staged Vacuum Separation Duty (MWth)", "102.61 MWth (-24.1%)", "93.53 MWth (-30.8%)", "86.81 MWth (-35.8%)"],
            ["5.5-deg Sloped Floor Performance (Vol Ratio 1.000)", "Drain -71.1% / Puddle -70.5%", "Floor Coking -78.4% / dP -8.8%", "Dir. A Score 0.841 vs 0.608"],
            ["Sloped Floor Furnace Heat Saved (Single Pool)", "2.06 MWth (2.2%)", "3.37 MWth (3.6%)", "4.68 MWth (5.0%)"],
            ["Front-End Brine Water Recycle / Salt Strip", "95.0% / 99.0%", "97.2% / 99.5%", "98.8% / 99.8%"],
            ["All-Electric Cascade Load (Buried, incl. Cake)", "89.96 MWe (0 t/yr CO2)", "70.57 MWe (0 t/yr CO2)", "59.40 MWe (0 t/yr CO2)"],
            ["Charged-Mesh Polar S/N/Gum/Metal Knockdown", "50.2% (3.0 kV/cm)", "63.0% (5.0 kV/cm)", "73.1% (7.0 kV/cm)"],
            ["Closed-Loop Water Recycle / On-Site H2SO4", "95.0% / 8,888 t/yr", "96.0% / 17,776 t/yr", "97.0% / 26,664 t/yr"],
            ["Clean C1-C4 SOFC Self-Power Output", "12.67 MWe (14.1%)", "26.35 MWe (37.3%)", "45.72 MWe (77.0%)"],
            ["600 C SiC+Al2O3-ZrO2 Nanofilter Loss", "Acid <=1.2% / Alkali <=2.4%", "18.3x vs 443 C PNBI (44%)", "93% SOx / 86% CO2 Ready"],
            ["Route A (80% Pool): Needle Coke / EV Graphite", "19.6k / 5.4k t/yr", "28.9k / 9.0k t/yr", "39.6k / 13.5k t/yr"],
            ["Route B (8% Pool): HM/UHM Pitch Carbon Fiber", "887 t/yr (420 GPa)", "1,508 t/yr (580 GPa)", "2,311 t/yr (750 GPa)"],
            ["Module 3: Dual-Door V2O5 / NiSO4.6H2O", "294 / 332 t/yr", "995 / 1,021 t/yr", "2,207 / 2,241 t/yr"],
            ["Module 4: E-Cat La2O3+CeO2 / Clean SCM Pozzolan", "13.5 / 1,186 t/yr", "33.3 / 1,767 t/yr", "64.8 / 2,335 t/yr"],
            ["External Sulfuric Acid Purchased (Modules 3+4)", "0.0 t/yr (100% On-Site)", "0.0 t/yr (100% On-Site)", "0.0 t/yr (100% On-Site)"],
        ],
        col_widths=[2.45 * inch, 1.35 * inch, 1.35 * inch, 1.35 * inch]
    )

    add_table(
        ["Build Tier (V3 Hybrid Sawtooth Hub, 150k bpd)", "CapEx W/M/B ($M)", "EBITDA W/M/B ($M/yr)", "Payback W/M/B (yr)"],
        [
            ["C1: Passive 10k bpd Slip-Stream Pod", "24.20 / 20.16 / 17.13", "6.61 / 9.39 / 12.89", "3.66 / 2.15 / 1.33"],
            ["C2: Staged-Vac + Layout C + 600 C Filter + Brine", "34.20 / 29.16 / 25.13", "9.51 / 13.99 / 18.89", "3.60 / 2.08 / 1.33"],
            ["M1: 150k bpd Horizontal Block + FCC WHR Power", "211.00 / 177.40 / 150.00", "66.65 / 101.87 / 144.31", "3.17 / 1.74 / 1.04"],
            ["M2: M1 + Brine + Twin Trays + 600 C Filter + HVDC", "275.00 / 232.40 / 198.00", "96.65 / 148.87 / 212.31", "2.85 / 1.56 / 0.93"],
            ["P1a: M2 + Modular Needle-Coke Stop-Point", "323.00 / 274.40 / 234.00", "111.93 / 187.86 / 288.43", "2.89 / 1.46 / 0.81"],
            ["P1b: P1a + EV Graphite + Pitch Carbon Fiber", "401.00 / 339.40 / 288.00", "124.38 / 235.88 / 417.24", "3.22 / 1.44 / 0.69"],
            ["P2: Full Zero-Waste Hub (V3 Hybrid / Elec. Mesh)", "457.8 / 387.6 / 328.8", "143.7 / 276.1 / 501.6", "3.19 / 1.40 / 0.66"],
        ],
        col_widths=[2.6 * inch, 1.35 * inch, 1.35 * inch, 1.2 * inch]
    )

    # SECTION 7: PROVISIONAL CLAIMS
    story.append(PageBreak())
    h1("7. PROVISIONAL CLAIMS")
    para("What is claimed is:")

    claims = [
        "1. A horizontal staged-vacuum crude oil refining system (100) comprising: a horizontal distillation manifold partitioned by a sealed pressure bulkhead (116) into a first vacuum stage (110) operating at a first reduced pressure and a second vacuum stage (120) operating at a deeper second reduced pressure; a plurality of sawtooth flash chambers (112, 114, 122, 124, 200) disposed sequentially along said horizontal manifold, each sawtooth flash chamber comprising an angled roof (202) directing flashed hydrocarbon vapor upward toward an overhead vapor outlet (204) and an internal base floor (206) tilted about a horizontal midspan at an incline angle between 3.0 degrees and 8.0 degrees while conserving internal chamber volume; a low-corner pipe drip sump (208) positioned at a lower end of each tilted internal base floor for counter-current liquid drainage and sediment removal; and a sloped bottom crude entry duct (106, 212) inclined to deliver incoming crude oil into said horizontal manifold.",
        "2. The horizontal staged-vacuum crude oil refining system of claim 1, wherein the first reduced pressure is approximately 350 mmHg for ambient condensation and the second reduced pressure is approximately 30 mmHg for deep vacuum gas oil flashing below a 380 C thermal coking threshold.",
        "3. The horizontal staged-vacuum crude oil refining system of claim 1, wherein the internal base floor (206) and sloped bottom crude entry duct (212) are tilted at approximately 5.5 degrees in a Left-Low to Right-High orientation such that a higher right side sits over a hot fluid catalytic cracking (FCC) heat-transfer zone (218) to enlarge vapor disengagement headroom while heavy sediment drains downhill toward a cooler left-low sump (220).",
        "4. The horizontal staged-vacuum crude oil refining system of claim 1, further comprising Layout C hybrid naphtha piping (126) configured to inject an 8% to 12% metered flash-strip naphtha slip into a hottest deep-vacuum chamber (124) and route single-diagonal half-V inter-tooth conduits exclusively between same-pressure chamber pairs while maintaining pressure isolation across the sealed pressure bulkhead (116).",
        "5. The horizontal staged-vacuum crude oil refining system of claim 1, further comprising a front-end brine and electric/chemical pre-stripper (104) upstream of the horizontal manifold, configured to recycle at least 95% of wash water, remove at least 99% of salts and chlorides, harvest brine minerals, and remove 15% to 35% of front-door accessible vanadium and nickel prior to vacuum distillation.",
        "6. The horizontal staged-vacuum crude oil refining system of claim 1, further comprising spark-free dielectric-insulated electrostatic rods (214) disposed inside at least one sawtooth flash chamber, energized at 3 to 7 kV/cm below 30% dielectric breakdown voltage to knock down polar sulfur, nitrogen, asphaltene, and mist species, and external AC induction coils (216) providing +/- 2.0 C thermal trim.",
        "7. The horizontal staged-vacuum crude oil refining system of claim 1, further comprising a tapered cup frustum base (210) configured to boost steam-stripping velocity, an indirect FCC flue-gas heating jacket (130) maintaining 0% oxygen-oil mixing at 150 to 300 C, twin nitrogen-purged sealed lock-chamber trays, and a parallel brownfield tie-in manifold (134, 704) having a fail-open bypass damper.",
        "8. An all-electric, furnace-free charged-mesh vacuum cascade pipe refinery system (300) comprising: a vacuum-rated trunk pipe (304) oriented downhill from an elevated or buried inlet (302) to a heavy bottoms outlet; a plurality of graded coarse-to-fine porous conductive ceramic or silicon carbide meshes (306, 308, 310) arranged sequentially across an interior flow cross-section of the trunk pipe; a low-voltage resistive or inductive heating loop (312) coupled to the conductive meshes to heat flowing crude oil films to staged vacuum boiling points without a fired furnace; a decoupled, current-limited, dielectric-insulated high-voltage direct-current (HVDC) electrostatic loop (314) operating below 30% dielectric breakdown to strip polar sulfur, nitrogen, gum, salt, and metal species at each mesh stage; a plurality of side sawtooth vapor dump outlets (318) withdrawing flashed hydrocarbon cuts along the trunk pipe; and a strictly non-arc resistive Joule or inductive bottom cake finisher (320) converting heavy bottoms into needle or anode coke at 480 to 505 C with zero open electrical arc.",
        "9. The all-electric charged-mesh vacuum cascade pipe refinery system of claim 8, wherein the trunk pipe (304) is buried underground inside a thermally stabilized soil envelope (322) to reduce ambient thermal loss and surface footprint.",
        "10. The all-electric charged-mesh vacuum cascade pipe refinery system of claim 8, further comprising dual swing-out self-cleaning mesh cartridges (316) configured for alternating online polarity reversal and flush cleaning without interrupting continuous crude flow.",
        "11. The all-electric charged-mesh vacuum cascade pipe refinery system of claim 8, further comprising a closed-loop water and acid-gas utility train comprising: a first-stage cool mesh sour-water draw (406); a reinforced heat-and-expand flash chamber or DC electro-stripper (408) returning 95% to 97% recycled wash and cooling water (410); a wet sulfuric acid and ammonium sulfate converter (414) converting captured H2S and NH3 into on-site H2SO4 (416) and ammonium sulfate; and a C1-C4 light-gas solid-oxide fuel cell or generator self-power unit (418).",
        "12. A hybrid combo crude oil refining system (400) comprising: a front-end charged-mesh polar pre-stripper section (402) having decoupled low-voltage heating and current-limited HVDC stripping; a downstream horizontal staged-vacuum sawtooth distillation manifold (404) having two-pressure vacuum staging and 5.5-degree sloped internal base floors; a downstream catalytic hydrotreater polisher (420) finishing middle distillate to 10 ppm ultra-low-sulfur diesel; and a closed-loop sour-water, on-site H2SO4, and C1-C4 self-power utility block (406-418).",
        "13. A high-temperature dual-layer ceramic nanofilter module (500) for petroleum refining and hydrometallurgical service, comprising: a pressure-rated housing (502) rated to 600 C; a porous sintered silicon carbide (SiC) structural backbone (504); an active 20 nm alumina-zirconia (Al2O3-ZrO2) ceramic nanofiber separation layer (506) bonded to said SiC backbone; and 600 C-rated metallic or vermiculite seals (508); wherein the dual-layer ceramic nanofilter exhibits <=1.2% acid durability loss and <=2.4% alkali durability loss under continuous service.",
        "14. The high-temperature dual-layer ceramic nanofilter module of claim 13, configured to filter indirect refinery flue gas at 150 to 300 C with 0% oxygen-oil mixing upstream of a 93% SOx and 86% CO2 capture train, and further configured to clarify hot sulfuric-acid or alkaline vanadium, nickel, lanthanum, and cerium mineral-leach slurries.",
        "15. An integrated zero-waste refinery byproducts recovery system (600) comprising: a disjoint aromatic FCC decant-oil splitter (602) partitioning a refinery decant-oil precursor pool into 80% Route A feed, 8% Route B feed, and 12% unallocated refinery fuel/asphalt buffer (610); a Route A modular calcined needle-coke stop-point (604) coupled to an optional electric graphitization skid (606) powered within an on-site FCC waste-heat-recovery electric budget to produce >99.95% C synthetic graphite; a Route B mesophase pitch carbon fiber line (608) converting the disjoint 8% decant-oil feed into HM/UHM pitch carbon fiber while returning non-mesophase pitch (609) to the refinery buffer; a shared on-site H2SO4 leach manifold (616) supplied 100% from captured refinery H2S with 0.0 t/yr external acid purchase; a dual-door vanadium and nickel recovery module (612) recovering V2O5 and NiSO4.6H2O from front-end crude pre-stripping and back-end resid/coke ash leaching; and a spent FCC equilibrium catalyst leaching module (614) recovering La2O3, CeO2, and clean supplementary cementitious material (SCM) pozzolan via a 600 C ceramic nanofilter (618).",
        "16. The integrated zero-waste refinery byproducts recovery system of claim 15, wherein every ton of calcined needle coke diverted from the modular stop-point (604) to the electric graphitization skid (606) is mass-conserved without overlap with the disjoint 8% pitch carbon fiber feed.",
        "17. A modular phased deployment architecture (700) for brownfield petroleum refineries comprising: a fail-open bypass damper and live parallel tie-in manifold (704) connecting an existing crude or FCC unit (702) to selectable modular build tiers comprising Tier C commercial slip-stream pods (710), Tier M industrial-scale horizontal staged-vacuum blocks (720), Tier P zero-waste needle-coke, synthetic graphite, pitch carbon fiber, and critical-mineral hubs (730), and an optional furnace-free all-electric charged-mesh cascade or hybrid combo drop-in module (740).",
        "18. A strictly civilian industrial control and safety interlock system (800) for a staged-vacuum or charged-mesh crude oil refinery, comprising: a PLC/DCS controller coupled to vacuum pressure-boundary and bulkhead differential sensors (802), a Class I Division 1 HVDC current-limiter and <30% breakdown monitor (804), a decoupled heating and +/- 2.0 C external induction trim controller (806), a zero-arc bottom cake finisher current/temperature interlock (808), an indirect flue-gas O2/hydrocarbon isolation monitor (810), a twin N2 lock-chamber and swing-cartridge swap sequencer (812), and a fail-open bypass damper and emergency N2 purge actuator (814).",
        "19. A method of refining crude oil with reduced coking and zero external sulfuric acid procurement, comprising: pre-stripping incoming crude oil in a front-end brine and electric/chemical separator (104) to recycle >=95% wash water and remove >=99% chlorides and 15% to 35% front-door V/Ni; fractionating the pre-stripped crude under staged vacuum (350 mmHg and 30 mmHg) across horizontal sawtooth chambers having 5.5-degree Left-Low to Right-High sloped base floors (206) and pipe drip corners (208), or through a downhill furnace-free charged-mesh vacuum cascade pipe (304) with decoupled heating and <30% breakdown HVDC stripping; converting captured H2S into on-site H2SO4; disjointly partitioning FCC decant oil into 80% needle coke/EV graphite, 8% pitch carbon fiber, and 12% buffer; and leaching back-end V/Ni ash and spent FCC equilibrium catalyst using 100% on-site H2SO4 clarified through a 600 C SiC + Al2O3-ZrO2 20 nm ceramic nanofilter to yield V2O5, NiSO4.6H2O, La2O3, CeO2, and clean SCM pozzolan.",
        "20. The method of claim 19, further comprising finishing heavy vacuum bottoms into needle or anode coke in a strictly non-arc resistive Joule or inductive bottom cake finisher (320) at 480 to 505 C with zero fired furnace combustion CO2.",
        "21. The modular phased deployment architecture of claim 17, wherein, in addition to the all-electric charged-mesh vacuum cascade pipe (300), the horizontal staged-vacuum sawtooth refinery manifold (100), the ceramic nanofilter (500, 618), and the modular byproduct recovery skids (604-618) are installed underground in one or more buried corrosion-resistant concrete, precast, or ceramic-lined subterranean vaults, the vaults being standalone underground installations or co-located beneath an industrial or data-center surface footprint, and each vault comprising top-access maintenance hatches, leak-containment sumps, and vapor or vent risers."
    ]
    for cl in claims:
        story.append(Paragraph(cl, s_claim))

    # SECTION 8: ABSTRACT
    story.append(PageBreak())
    h1("8. ABSTRACT OF THE DISCLOSURE")
    story.append(Paragraph(
        "A strictly civilian, modular petroleum refining and zero-waste byproduct recovery family unites five "
        "interoperable subsystems. A horizontal staged-vacuum sawtooth-chamber refinery (100) operates across a sealed "
        "bulkhead (116) at 350 mmHg and 30 mmHg with midspan-tilted 5.5-degree Left-Low to Right-High sloped base "
        "floors (206), pipe drip corners (208), sloped crude entry (212), Layout C hybrid naphtha piping (126), "
        "front-end brine/electric pre-stripping (104), and spark-free electrostatic rods (214). A standalone or "
        "hybrid-combo furnace-free all-electric charged-mesh vacuum cascade pipe (300) pairs decoupled low-voltage "
        "heating (312) and <30% breakdown HVDC stripping (314) with a non-arc Joule/inductive bottom cake finisher "
        "(320) and closed-loop sour-water/H2SO4/C1-C4 self-power utilities (406-418). A 600 C sintered SiC + "
        "Al2O3-ZrO2 20 nm ceramic nanofilter (500) serves indirect flue jackets and mineral leach circuits. A "
        "mass- and acid-conserved four-module hub (600) yields needle coke, EV synthetic graphite, pitch carbon "
        "fiber, V2O5, NiSO4.6H2O, La2O3, CeO2, and clean SCM pozzolan with zero external sulfuric acid.",
        s_body
    ))

    doc.build(story, onFirstPage=header_footer, onLaterPages=header_footer)
    print("Generated specification PDF:", OUT_PDF)

if __name__ == "__main__":
    build_pdf()
