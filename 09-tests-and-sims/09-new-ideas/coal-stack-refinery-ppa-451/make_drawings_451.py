#!/usr/bin/env python3
# Drawing generator for the coal-stack refinery provisional (8 sheets, B&W)
import os, math
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.colors import black, white

OUT = "/workspace/legal/09-new-ideas/coal-stack-refinery-ppa-451/DRAWINGS-451-COAL-STACK-REFINERY.pdf"
W, H = letter
TOTAL = 8
c = canvas.Canvas(OUT, pagesize=letter)
c.setTitle("DRAWINGS - Closed-Loop Coal-Stack and Sub-Furnace Refinery Retrofit")
c.setAuthor("the project")

def header(n, fig):
    c.setStrokeColor(black); c.setFillColor(black)
    c.setFont("Helvetica-Bold", 11); c.drawCentredString(W/2, H-42, f"{n}/{TOTAL}")
    c.setFont("Helvetica-Bold", 12); c.drawCentredString(W/2, 42, fig)

def label(x, y, text, size=7.8, bold=False, align="c"):
    c.saveState(); c.setFillColor(black)
    c.setFont("Helvetica-Bold" if bold else "Helvetica", size)
    {"c": c.drawCentredString, "l": c.drawString, "r": c.drawRightString}[align](x, y, text)
    c.restoreState()

def box(x, y, w, h, lines, num=None, dashed=False, lw=1.2, fs=8.5, npos="tr"):
    c.saveState(); c.setStrokeColor(black); c.setFillColor(white); c.setLineWidth(lw)
    if dashed: c.setDash(4, 3)
    c.rect(x, y, w, h, stroke=1, fill=1); c.setDash()
    c.setFillColor(black); c.setFont("Helvetica-Bold", fs)
    lh = fs + 2.2; sy = y + h/2 + len(lines)*lh/2 - fs + 1
    for i, ln in enumerate(lines):
        c.drawCentredString(x + w/2, sy - i*lh, ln)
    if num is not None:
        c.setFont("Helvetica-Bold", 8.5)
        if npos == "tr": c.drawRightString(x+w-3, y+h+3, str(num))
        elif npos == "tl": c.drawString(x+2, y+h+3, str(num))
        elif npos == "br": c.drawRightString(x+w-3, y-10, str(num))
        elif npos == "bl": c.drawString(x+2, y-10, str(num))
        elif npos == "r": c.drawString(x+w+4, y+h/2-3, str(num))
    c.restoreState()

def line(x1, y1, x2, y2, lw=1.1, dashed=False):
    c.saveState(); c.setStrokeColor(black); c.setLineWidth(lw)
    if dashed: c.setDash(4, 2.5)
    c.line(x1, y1, x2, y2); c.restoreState()

def arrow(x1, y1, x2, y2, lw=1.1, dashed=False):
    c.saveState(); c.setStrokeColor(black); c.setFillColor(black); c.setLineWidth(lw)
    if dashed: c.setDash(4, 2.5)
    c.line(x1, y1, x2, y2); c.setDash()
    a = math.atan2(y2-y1, x2-x1); ah, aw = 6.5, 3.0
    p = c.beginPath(); p.moveTo(x2, y2)
    p.lineTo(x2-ah*math.cos(a)+aw*math.sin(a), y2-ah*math.sin(a)-aw*math.cos(a))
    p.lineTo(x2-ah*math.cos(a)-aw*math.sin(a), y2-ah*math.sin(a)+aw*math.cos(a))
    p.close(); c.drawPath(p, stroke=0, fill=1); c.restoreState()

def poly(pts, lw=1.1, dashed=False):
    for i in range(len(pts)-2):
        line(pts[i][0], pts[i][1], pts[i+1][0], pts[i+1][1], lw, dashed)
    arrow(pts[-2][0], pts[-2][1], pts[-1][0], pts[-1][1], lw, dashed)

def lead(x1, y1, x2, y2):
    line(x1, y1, x2, y2, 0.7)

def refnum(x, y, n, align="c"):
    label(x, y, str(n), 8.5, True, align)

# ======================= SHEET 1/8 : FIG. 1 =======================
header(1, "FIG. 1")
label(W/2, H-64, "CLOSED-LOOP COAL-STACK & SUB-FURNACE REFINERY RETROFIT (100)", 9.5, True)

box(70, 622, 125, 56, ["EXISTING COAL-FIRED", "BOILER / FURNACE"], 102, npos="tl")
box(245, 628, 130, 44, ["AUTOMATIC FAIL-OPEN", "BYPASS DAMPER"], 106)
box(425, 622, 120, 56, ["EXISTING MAIN", "EXHAUST STACK"], 104)
arrow(195, 650, 245, 650); label(220, 657, "FLUE GAS", 7)
arrow(375, 650, 425, 650); label(400, 657, "FAIL-OPEN", 7)

box(70, 505, 135, 56, ["SUB-FURNACE ASH", "INTERCEPTION ZONE", "(<900-1,000 C)"], 110, npos="tl")
arrow(132, 622, 132, 561); label(138, 590, "NON-GLASSY", 7, align="l")

box(245, 510, 130, 48, ["ID SIDE-STREAM DUCT", "& BOOSTER FAN"], 108)
arrow(310, 628, 310, 558); label(316, 600, "SIDE-STREAM", 7, align="l")

box(415, 505, 130, 56, ["POLARITY-SWITCHED", "ION-REPULSION", "ASH KNOCKDOWN"], 112)
arrow(375, 534, 415, 534)

box(415, 385, 130, 60, ["STACK SO2 CAPTURE", "& ON-SITE H2SO4", "ACID SYNTHESIS"], 114)
arrow(480, 505, 480, 445); label(486, 474, "CLEANED GAS", 7, align="l")

box(235, 380, 145, 68, ["HYDROCYCLONE / LEACH", "TANK + TOP CENOSPHERE", "SKIMMER + ULTRASOUND"], 116, npos="tl")
arrow(415, 415, 380, 415); label(397, 423, "ACID", 7)
poly([(205, 533), (220, 533), (220, 462), (262, 462), (262, 448)]); label(226, 490, "FRESH ASH", 7, align="l")
poly([(445, 505), (445, 473), (307, 473), (307, 448)]); label(375, 480, "KNOCKED-DOWN ASH", 7)

box(415, 260, 130, 62, ["FLUE WASTE-HEAT", "PARTITION MANIFOLD", "(WHR / ZLD / CO2)"], 126)
arrow(480, 385, 480, 322); label(486, 354, "EXHAUST HEAT", 7, align="l")
poly([(545, 291), (568, 291), (568, 650), (545, 650)])
label(573, 474, "TO", 6.8, align="l"); label(573, 464, "STACK", 6.8, align="l")

box(70, 260, 140, 62, ["CRITICAL-MINERAL", "ELECTRO-WINNING &", "REO POLISHING TRAIN"], 118, npos="tl")
poly([(265, 380), (265, 342), (140, 342), (140, 322)]); label(205, 349, "PREGNANT LEACHATE", 7)

box(235, 260, 145, 62, ["GEOPOLYMER MODULAR", "BLOCK / PANEL CASTING", "& HEAT CURING LINE"], 120, npos="tl")
arrow(307, 380, 307, 322); label(313, 354, "DEPLETED CAKE", 7, align="l")
arrow(415, 291, 380, 291); label(397, 299, "HEAT", 7)

box(70, 135, 155, 60, ["COAL-TO-CARBON LINE", "(GRAPHITE / ACTIVATED", "CARBON / FIBER)"], 122, npos="tl")
# Internal PAC slip node 124 has its own box and connects to the side-stream
# duct 108 through matching dashed connector symbols (A), avoiding line crossings.
box(232, 140, 104, 50, ["INTERNAL PAC", "SLIP METERING", "NODE (2%-3%)"], 124)
arrow(225, 165, 232, 165)
arrow(284, 190, 284, 214, dashed=True)
c.saveState(); c.setLineWidth(1.0); c.setStrokeColor(black); c.circle(284, 222, 8, stroke=1, fill=0); c.restoreState()
label(284, 219, "A", 8, True)
label(298, 219, "2%-3% PAC SLIP", 7, True, "l")
arrow(262, 584, 262, 558, dashed=True)
c.saveState(); c.setLineWidth(1.0); c.setStrokeColor(black); c.circle(262, 593, 8, stroke=1, fill=0); c.restoreState()
label(262, 590, "A", 8, True)
label(274, 590, "PAC SLIP FROM 124", 6.4, True, "l")

box(360, 135, 185, 60, ["MASTER CONSERVATION &", "PROCESS CONTROLLER", "(HEAT / ACID / MASS /", "FAIL-OPEN INTERLOCK)"], 128, dashed=True)
arrow(400, 195, 400, 260, dashed=True)
arrow(480, 195, 480, 260, dashed=True)
c.showPage()

# ======================= SHEET 2/8 : FIG. 2 =======================
header(2, "FIG. 2")
label(W/2, H-64, "STRICT 4-TIER FLUE WASTE-HEAT PARTITION & AUXILIARY POWER (200)", 9.5, True)
box(140, 620, 330, 56, ["POST-ECONOMIZER FLUE-GAS HEAT EXCHANGER", "(49.37 MW_th MID @ 500 MW; ZERO TURBINE STEAM)"], 202)
box(185, 520, 240, 46, ["HEAT-PARTITION VALVE &", "SUPERVISORY THERMAL CONTROLLER"], 216, dashed=True)
arrow(305, 620, 305, 566)
bx = [64, 192, 320, 448]; bw = 110; by = 370; bh = 82
box(bx[0], by, bw, bh, ["PRIORITY 1:", "LEACH BIN &", "GEOPOLYMER", "CURING", "(5.77 MW_th)"], 204, npos="tl", fs=7.0)
box(bx[1], by, bw, bh, ["PRIORITY 2:", "WHR POWER", "CYCLE", "(29.51 MW_th ->", "3.25 MW_e)"], 206, npos="tl", fs=8)
box(bx[2], by, bw, bh, ["PRIORITY 3:", "ZLD WASH-WATER", "EVAPORATOR", "(1.20 MW_th", "97% RECYCLE)"], 208, npos="tl", fs=7.8)
box(bx[3], by, bw, bh, ["PRIORITY 4:", "LOW-TEMP CO2", "REGENERATOR", "(12.89 MW_th;", "101.6 kt/yr CO2)"], 210, fs=7.8)
line(305, 520, 305, 488, 1.2); line(bx[0]+bw/2, 488, bx[3]+bw/2, 488, 1.2)
for x0 in bx: arrow(x0+bw/2, 488, x0+bw/2, by+bh)
box(88, 225, 228, 64, ["AUXILIARY ELECTRICAL LOAD BUS", "(ID FAN + ZLD + POLISHING +", "GYPSUM + CO2 COMPRESSION = 3.09 MW_e)"], 212, npos="tl", fs=7.8)
poly([(bx[1]+bw/2, by), (bx[1]+bw/2, 325), (202, 325), (202, 289)])
label(bx[1]+bw/2+6, 336, "3.25 MW_e WHR OUTPUT", 7.4, True, "l")
box(118, 110, 168, 58, ["NET-POSITIVE AUXILIARY", "POWER OUTPUT NODE", "(+0.16 MW_e MID)"], 214, npos="bl", fs=8.2)
arrow(202, 225, 202, 168); label(210, 195, "NET SURPLUS", 7.4, align="l")
box(350, 225, 185, 64, ["CLOSED-LOOP RECYCLED", "PROCESS WATER HEADER", "(95%-99% WASH RECYCLE)"], 218, npos="tl", fs=8)
poly([(bx[2]+bw/2, by), (bx[2]+bw/2, 325), (442, 325), (442, 289)]); label(448, 336, "DISTILLATE", 7.4, align="l")
box(350, 110, 185, 58, ["CAPTURED CO2 HEADER", "(MINERALIZATION /", "INDUSTRIAL USE)"], None, dashed=True, fs=8)
poly([(bx[3]+bw/2, by), (bx[3]+bw/2, 345), (566, 345), (566, 139), (535, 139)]); label(562, 352, "CO2", 7.4, align="r")
c.showPage()

# ======================= SHEET 3/8 : FIG. 3 =======================
header(3, "FIG. 3")
label(W/2, H-64, "ON-SITE SO2 ACID PARTITION, CENOSPHERES & MINERAL POLISHING (300)", 9.5, True)
box(145, 625, 320, 52, ["FLUE-GAS SO2 SCRUBBER & ON-SITE ACID GENERATOR", "(65,818 t/yr H2SO4 MID @ 500 MW; ZERO PURCHASED ACID)"], 302, fs=8.2)
box(170, 530, 270, 44, ["STRICT 3-STAGE ACID-ALLOCATION MANIFOLD", "& MASS-BALANCE CONTROLLER"], 304, dashed=True, fs=8.2)
arrow(305, 625, 305, 574)
line(305, 530, 305, 502, 1.2); line(145, 502, 480, 502, 1.2)
box(68, 385, 152, 72, ["HYDROCYCLONE / PRIMARY", "ACID-LEACH TANK", "(PRIORITY 1a: 23,666 t/yr)", "ASH + REE/Ga/Ge/Sc/Li"], 306, npos="tl", fs=7.8)
arrow(144, 502, 144, 457)
box(68, 258, 152, 62, ["TOP-SURFACE FLOATING", "CENOSPHERE SKIMMER", "& BAGGING (1,183 t/yr)"], 308, npos="bl", fs=7.8)
arrow(144, 385, 144, 320); label(150, 352, "FLOAT FRACTION", 7, align="l")
box(242, 385, 142, 72, ["SECONDARY ALUMINA", "(Al2O3) LEACH STAGE", "(PRIORITY 1b: 25,042 t/yr)", "-> 7,231 t/yr Al2O3"], 310, npos="tl", fs=7.8)
arrow(313, 502, 313, 457); arrow(220, 421, 242, 421)
box(410, 385, 144, 72, ["SURPLUS ACID CONVERSION", "(PRIORITY 2: 17,111 t/yr)", "30,036 t/yr FGD GYPSUM", "OR ALT. AMMONIUM SULFATE"], 316, fs=7.6)
arrow(480, 502, 480, 457)
box(240, 255, 148, 68, ["MULTI-METAL SELECTIVE", "PRECIPITATION &", "ELECTRO-WINNING", "(Ga, Ge, Sc, Li, MIXED REO)"], 312, npos="tl", fs=7.6)
poly([(220, 398), (230, 398), (230, 289), (240, 289)]); arrow(313, 385, 313, 323)
box(240, 125, 148, 72, ["ION-EXCHANGE / MEMBRANE", "MAGNET-REO POLISHING", "(Nd, Pr, Dy, Tb)", "36,635 kg/yr SEPARATED"], 314, npos="br", fs=7.6)
arrow(314, 255, 314, 197); label(320, 224, "MIXED REO FEED", 7, align="l")
box(422, 125, 132, 72, ["MINERAL-DEPLETED", "ALUMINOSILICATE CAKE", "TO GEOPOLYMER", "LINE (120)"], 318, fs=7.8)
poly([(384, 400), (402, 400), (402, 225), (488, 225), (488, 197)]); label(450, 232, "RESIDUAL SOLIDS", 7)
c.showPage()

# ======================= SHEET 4/8 : FIG. 4 =======================
header(4, "FIG. 4")
label(W/2, H-64, "SUB-FURNACE SIFTER, ION KNOCKDOWN & FLASH-JOULE POND CRACKER (400)", 9.2, True)
box(68, 575, 195, 76, ["SUB-FURNACE RADIANT /", "CONVECTIVE QUENCH &", "NON-VITRIFYING ASH SIFTER", "(<900-1,000 C; AMORPHOUS)"], 402, npos="tl", fs=8)
box(68, 445, 195, 76, ["POLARITY-SWITCHED", "ION-REPULSION DOWNWARD", "KNOCKDOWN CHAMBER", "(99.5%-99.95% PM CAPTURE)"], 404, npos="tl", fs=7.8)
arrow(165, 575, 165, 521); label(172, 548, "FRESH FLY ASH", 7.2, align="l")
box(68, 330, 195, 56, ["HIGH-VOLTAGE PERIODIC", "POLARITY-REVERSAL PULSED", "POWER SUPPLY"], 406, npos="bl", fs=8)
arrow(165, 386, 165, 445); label(172, 412, "HV PULSE", 7.2, align="l")
box(345, 575, 200, 76, ["LEGACY COAL-ASH POND", "DREDGE & DEWATERING", "FEEDER (100 kt/yr MODULE)"], 410, fs=8)
box(345, 445, 200, 76, ["ULTRAFAST FLASH-JOULE", "HEATING (FJH) VITREOUS", "GLASS CRACKING CHAMBER"], 414, fs=8)
arrow(445, 575, 445, 521); label(452, 548, "VITRIFIED ASH", 7.2, align="l")
box(345, 330, 200, 56, ["OFF-PEAK GRID / WHR CHARGED", "SUPERCAPACITOR BANK"], 412, npos="br", fs=8)
arrow(445, 386, 445, 445); label(452, 412, "PULSE JOLT", 7.2, align="l")
box(345, 195, 200, 66, ["CRACKED POND-ASH HOPPER", "TO SHARED LEACH TANK (306)", "& ACID-THROTTLE LINK"], 416, npos="br", fs=7.8)
poly([(545, 483), (562, 483), (562, 228), (545, 228)])
box(68, 195, 215, 66, ["ULTRASONIC TRANSDUCER ARRAY", "ON ACID-LEACH TANK", "(ENHANCED DIFFUSION LEACHING)"], 408, npos="bl", fs=7.8)
poly([(68, 483), (54, 483), (54, 228), (68, 228)])
arrow(345, 228, 283, 228); label(314, 236, "SHARED LEACH", 7)
box(115, 95, 380, 48, ["CONSERVATION INTERLOCK: POND ADD-ON CONSUMES SURPLUS SO2 ACID;", "ALUMINA / GYPSUM AUTO-THROTTLED -> ZERO PURCHASED ACID"], None, dashed=True, fs=7.8)
arrow(445, 195, 445, 143, dashed=True); arrow(175, 195, 175, 143, dashed=True)
c.showPage()

# ======================= SHEET 5/8 : FIG. 5 =======================
header(5, "FIG. 5")
label(W/2, H-64, "LEAN 5% STARTER POD, GEOPOLYMER CASTING & SITE INTEGRATION (500)", 9.2, True)
box(68, 520, 480, 150, [""], 502, dashed=True, lw=1.4, npos="tl")
label(308, 654, "LEAN 5% CONTAINERIZED SLIP-STREAM STARTER POD (~25 MW_e; ISO CONTAINER SKID)", 8.3, True)
box(84, 540, 100, 88, ["FAIL-OPEN", "DAMPER (106)", "& COMPACT", "SO2 ACID"], 504, npos="bl", fs=7.8)
box(200, 540, 105, 88, ["CENOSPHERE", "SKIMMER &", "MIXED-REO", "LEACH"], fs=7.8)
box(321, 540, 105, 88, ["MODULAR", "GEOPOLYMER", "BLOCK PRESS"], fs=7.8)
box(442, 540, 92, 88, ["ASH-ONLY CORE:", "NO CARBON LINE,", "NO CO2 REGEN,", "NO POLISHING"], None, dashed=True, fs=7.5)
arrow(184, 584, 200, 584); arrow(305, 584, 321, 584)
box(68, 345, 145, 76, ["GEOPOLYMER BATCH", "MIXER (CAKE +", "ALKALINE ACTIVATOR", "+ CO2 INJECTION)"], 506, npos="tl", fs=7.8)
box(238, 345, 145, 76, ["MODULAR INTERLOCKING", "BLOCK & PANEL PRESS", "(7.90M-8.89M", "20-kg BLOCKS/yr)"], 508, npos="tl", fs=7.8)
box(408, 345, 140, 76, ["WASTE-HEAT CURING", "TUNNEL & CO2", "MINERALIZATION", "(4.6-16.2 kt/yr CO2)"], 510, fs=7.8)
arrow(213, 383, 238, 383); arrow(383, 383, 408, 383)
label(308, 440, "FULL-SCALE GEOPOLYMER & CO2 MINERALIZATION LINE", 8.3, True)
box(68, 145, 225, 92, ["CLOSED-LOOP DESICCANT /", "HYBRID DRY COOLING MODULE", "(MICRO-CHANNEL", "MODULAR COOLING LOOP)", "(0.42B-0.99B gal/yr WATER SAVED)"], 512, npos="bl", fs=8)
box(323, 145, 225, 92, ["BROWNFIELD SUBSTATION", "GRID-BUFFER & BATTERY", "FEEDER PACK", "(EXISTING SUBSTATION", "INTERCONNECTION)"], 514, npos="br", fs=8)
arrow(180, 345, 180, 237, dashed=True); label(186, 290, "THERMAL LOOP", 7.2, align="l")
arrow(435, 345, 435, 237, dashed=True); label(441, 290, "SITE POWER", 7.2, align="l")
c.showPage()

# ======================= SHEET 6/8 : FIG. 6 =======================
header(6, "FIG. 6")
label(W/2, H-64, "SELF-SUPPLIED 4-POLLUTANT SHIELD & TIER C / M / P SCALING (600)", 9.2, True)
box(68, 560, 150, 76, ["COAL-TO-CARBON", "OUTPUT SPLITTER", "(97%-98% SALES /", "2%-3% PAC SLIP)"], 602, npos="tl", fs=7.8)
box(248, 560, 140, 76, ["METERED PAC", "INJECTION LANCE", "(UPSTREAM OF ION", "KNOCKDOWN: Hg/As/Se)"], 604, npos="tl", fs=7.6)
box(418, 560, 130, 76, ["WET OXIDIZING", "SCRUBBER", "(SO2 + NOx ->", "4-POLLUTANT SHIELD)"], 606, fs=7.6)
arrow(218, 598, 248, 598); label(233, 608, "PAC", 7)
arrow(388, 598, 418, 598); label(403, 608, "GAS", 7)
label(308, 520, "MODULAR THREE-TIER COMMERCIAL / INDUSTRIAL / PRIVATE DEPLOYMENT", 8.5, True)
box(68, 385, 480, 96, ["TIER C (COMMERCIAL ENTRY - MULTIPLE OPTIONS)",
    "C1: 500 MW Ash-Only + ZLD + REO Polishing + Cenosphere Skimming",
    "C2: Brownfield Substation Grid-Buffer & Dry-Cooling Pack",
    "C3: Lean 5% Containerized 25 MW_e Starter Pod (Proof-of-Yield Trial)"], 608, npos="tl", fs=8.0)
box(68, 250, 480, 96, ["TIER M (MIDDLE / RUGGED INDUSTRIAL - MULTIPLE OPTIONS)",
    "M1: 500 MW Full 4-Angle Zero-Waste Refinery Hub",
    "M2: 500 MW Hub + 100 kt/yr Legacy Pond Flash-Joule Add-On",
    "M3: 1,000 MW Dual-Train Full Refinery Hub"], 610, npos="tl", fs=8.0)
box(68, 115, 480, 96, ["TIER P (PRIVATE / TOP-END CAMPUS - MULTIPLE OPTIONS)",
    "P1: Site-Cast Geopolymer Modular Compute & Power Campus Co-Location",
    "P2: Oxy-Fuel / Syngas Zero-Vent Closed-Loop Upgrade (High-Purity CO2 Stream)"], 612, npos="bl", fs=8.0)
arrow(308, 385, 308, 346); arrow(308, 250, 308, 211)
c.showPage()

# ======================= SHEET 7/8 : FIG. 7 =======================
header(7, "FIG. 7")
label(W/2, H-64, "MECHANICAL CROSS-SECTION: TIE-IN DAMPER, ASH CAPTURE & LEACH TANK (700)", 9.0, True)

# (a) breeching with tie-in spool and fail-open louver damper
label(72, 690, "(a) BOLTED SIDE-STREAM TIE-IN SPOOL & FAIL-OPEN LOUVER DAMPER", 8.2, True, "l")
# boiler breeching duct (horizontal) y 600-660
line(80, 660, 470, 660, 1.4); line(80, 600, 470, 600, 1.4)
# boiler end marker
line(80, 590, 80, 670, 1.4); label(80, 676, "FROM BOILER (102)", 7.2, True)
# stack end
line(470, 590, 470, 670, 1.4); label(470, 676, "TO MAIN STACK (104)", 7.2, True)
arrow(95, 630, 140, 630); label(118, 636, "FLUE GAS", 6.8)
# flange pairs of tie-in spool
for fx in (190, 200, 330, 340):
    line(fx, 594, fx, 666, 1.2)
refnum(265, 672, 702)
# louvers inside spool (open position drawn angled)
for k in range(4):
    lx = 222 + k*26
    line(lx, 608, lx+16, 652, 1.0)
# actuator + spring outside top
c.saveState(); c.setStrokeColor(black); c.setLineWidth(1.0)
c.rect(232, 612-0, 0, 0)
c.restoreState()
box(214, 552, 100, 30, ["FAIL-OPEN", "ACTUATOR / SPRING"], None, fs=7.2)
line(264, 582, 264, 600, 1.0)
refnum(318, 556, 704, "l")
# interlock switches
box(360, 552, 110, 30, ["DUAL-REDUNDANT", "INTERLOCK SWITCHES"], None, fs=7.0)
lead(415, 582, 415, 600)
refnum(474, 562, 706, "l")
# side-stream duct down from spool
line(225, 600, 225, 520, 1.3); line(305, 600, 305, 520, 1.3)
arrow(265, 590, 265, 530)
label(312, 540, "TO SIDE-STREAM", 7.0, align="l"); label(312, 530, "DUCT (108)", 7.0, align="l")

# (b) sub-furnace hopper and ion electrode plates
label(72, 492, "(b) SUB-FURNACE ASH HOPPER &", 8.0, True, "l")
label(72, 481, "ION-REPULSION ELECTRODE PLATES", 8.0, True, "l")
# hopper: trapezoid
c.saveState(); c.setStrokeColor(black); c.setLineWidth(1.3)
p = c.beginPath(); p.moveTo(80, 470); p.lineTo(250, 470); p.lineTo(190, 395); p.lineTo(140, 395); p.close()
c.drawPath(p, stroke=1, fill=0); c.restoreState()
refnum(254, 462, 708, "l")
label(165, 440, "SUB-FURNACE", 7.2, True); label(165, 430, "ASH HOPPER", 7.2, True)
# electrode chamber below hopper
line(120, 385, 120, 290, 1.3); line(210, 385, 210, 290, 1.3)
line(140, 395, 120, 385, 1.0); line(190, 395, 210, 385, 1.0)
# plates
for px in (140, 160, 180, 200):
    line(px, 300, px, 375, 1.6)
# standoff insulators at plate tops
for px in (140, 160, 180, 200):
    c.saveState(); c.setLineWidth(0.8); c.rect(px-3, 375, 6, 6, stroke=1, fill=0); c.restoreState()
refnum(214, 350, 710, "l")
lead(214, 378, 203, 378)
refnum(112, 378, 712, "r")
lead(116, 380, 137, 378)
# downward chute
p = c.beginPath()
line(120, 290, 150, 262, 1.2); line(210, 290, 180, 262, 1.2)
line(150, 262, 150, 244, 1.2); line(180, 262, 180, 244, 1.2)
arrow(165, 285, 165, 250)
refnum(214, 262, 713, "l")
label(165, 232, "ASH TO LEACH TANK", 7.0)

# (c) leach tank cross section, placed right half
label(330, 492, "(c) ACID-LINED HYDROCYCLONE / LEACH TANK", 8.0, True, "l")
# hydrocyclone cone on top
c.saveState(); c.setLineWidth(1.2)
p = c.beginPath(); p.moveTo(395, 470); p.lineTo(455, 470); p.lineTo(432, 440); p.lineTo(418, 440); p.close()
c.drawPath(p, stroke=1, fill=0); c.restoreState()
label(425, 452, "CYCLONE", 5.6, True); 
arrow(370, 462, 395, 462); label(368, 466, "SLURRY", 6.4, align="r")
# tank body
c.saveState(); c.setLineWidth(1.4)
c.rect(330, 280, 190, 160, stroke=1, fill=0)
# inner lining
c.setLineWidth(0.6); c.setDash(2, 2)
c.rect(336, 286, 178, 148, stroke=1, fill=0)
c.restoreState()
refnum(524, 432, 714, "l")
# liquid level
c.saveState(); c.setDash(6, 3); c.setLineWidth(0.8); c.line(336, 405, 514, 405); c.restoreState()
label(344, 409, "LIQUID LEVEL", 6.2, align="l")
# overflow weir on right side near top
line(470, 405, 470, 425, 1.2); line(470, 425, 500, 425, 1.2)
c.saveState(); c.setLineWidth(1.0); c.rect(500, 380, 30, 45, stroke=1, fill=0); c.restoreState()
arrow(485, 420, 510, 400)
refnum(534, 404, 716, "l")
label(515, 368, "CENOSPHERE", 6.2, True); label(515, 360, "OVERFLOW", 6.2, True)
# agitator
line(425, 440, 425, 315, 1.1)
line(405, 315, 445, 315, 1.6); line(405, 322, 445, 322, 1.6)
refnum(440, 474, 722, "l")
# transducers on bottom
for tx in (360, 385, 465, 490):
    c.saveState(); c.setLineWidth(1.0); c.rect(tx-8, 268, 16, 12, stroke=1, fill=0); c.restoreState()
refnum(530, 272, 718, "l")
label(524, 256, "ULTRASONIC", 6.4, align="l")
label(524, 247, "TRANSDUCERS", 6.4, align="l")
label(524, 238, "(20-40 kHz)", 6.4, align="l")
# flanged ports left side
for py in (370, 330):
    line(318, py-6, 318, py+6, 1.4); line(330, py-6, 330, py+6, 1.4); line(318, py, 330, py, 1.0)
refnum(312, 348, 720, "r")
label(312, 318, "ACID / SLURRY", 6.2, align="r"); label(312, 310, "PORTS", 6.2, align="r")
# bottom discharge
line(415, 280, 415, 262, 1.0); line(435, 280, 435, 262, 1.0)
arrow(425, 262, 425, 236)
label(330, 214, "LEACHED SOLIDS TO GEOPOLYMER LINE", 6.6, align="l")

# notes block
box(72, 100, 470, 100, [
    "MATERIALS (EXEMPLARY): REFRACTORY-LINED CARBON-STEEL TIE-IN FLANGES WITH",
    "BRAIDED GRAPHITE GASKETS; STAINLESS OR TITANIUM ELECTRODE PLATES ON ALUMINA",
    "STANDOFFS; 316L / 2205 DUPLEX / HASTELLOY C-276 OR PTFE-LINED TANK;",
    "BOLTED FLANGED CONNECTIONS THROUGHOUT FOR ZERO-OUTAGE MODULAR TIE-IN"], None, dashed=True, fs=7.4)
c.showPage()

# ======================= SHEET 8/8 : FIG. 8 =======================
header(8, "FIG. 8")
label(W/2, H-64, "LEAN 5% CONTAINERIZED STARTER POD: PLAN & ELEVATION ASSEMBLY (800)", 9.0, True)

# PLAN view
label(72, 694, "PLAN VIEW", 8.5, True, "l")
# pad
c.saveState(); c.setLineWidth(1.4); c.rect(80, 470, 460, 210, stroke=1, fill=0); c.restoreState()
refnum(540, 676, 804, "r")
# sump curb
c.saveState(); c.setLineWidth(0.9); c.setDash(5, 3); c.rect(92, 482, 436, 186, stroke=1, fill=0); c.restoreState()
refnum(100, 486, 808, "l")
# two ISO frames
c.saveState(); c.setLineWidth(1.6); c.rect(110, 500, 400, 150, stroke=1, fill=0); c.restoreState()
line(310, 500, 310, 650, 1.0)
refnum(510, 654, 802, "r")
# corner castings / tie-down lugs
for (lx, ly) in ((110, 500), (110, 650), (310, 500), (310, 650), (510, 500), (510, 650)):
    c.saveState(); c.setLineWidth(1.0); c.rect(lx-5, ly-5, 10, 10, stroke=1, fill=0); c.restoreState()
refnum(76, 662, 816, "r")
# equipment inside frames
box(125, 520, 80, 110, ["MODULAR", "SO2", "SCRUBBER", "TOWER"], 810, fs=7.4)
box(218, 520, 80, 110, ["LEACH /", "SKIMMER /", "MIXED-REO", "SKID"], 812, fs=7.4)
box(322, 520, 80, 110, ["GEOPOLYMER", "BLOCK PRESS", "& CURING", "BAY"], 814, fs=7.4)
box(414, 520, 84, 110, ["BOOSTER FAN", "(VIBRATION-", "ISOLATED)", "& CONTROLS"], 818, fs=7.2)
# manifold header
line(125, 508, 498, 508, 2.2)
for mx in (165, 258, 362, 456):
    line(mx, 508, mx, 520, 1.2)
    c.saveState(); c.setLineWidth(0.9); c.rect(mx-4, 504, 8, 8, stroke=1, fill=0); c.restoreState()
label(310, 486, "BOLTED FLANGED MANIFOLD INTERCONNECT HEADER (806)", 6.8, True)
# quick disconnect flanges on right edge
for qy in (560, 600):
    line(510, qy, 530, qy, 1.2); line(530, qy-5, 530, qy+5, 1.4)
refnum(534, 578, 820, "l")

# ELEVATION view
label(72, 440, "ELEVATION VIEW", 8.5, True, "l")
# pad
c.saveState(); c.setLineWidth(1.4); c.rect(80, 250, 460, 22, stroke=1, fill=0); c.restoreState()
label(310, 257, "REINFORCED CONCRETE EQUIPMENT PAD (804)", 6.8, True)
# curb walls
c.saveState(); c.setLineWidth(1.0); c.rect(92, 272, 10, 14, stroke=1, fill=0); c.rect(518, 272, 10, 14, stroke=1, fill=0); c.restoreState()
label(96, 236, "SUMP CURB (808)", 6.4, align="l")
# ISO frame elevation
c.saveState(); c.setLineWidth(1.6); c.rect(110, 272, 400, 140, stroke=1, fill=0); c.restoreState()
for (lx, ly) in ((110, 272), (110, 412), (510, 272), (510, 412)):
    c.saveState(); c.setLineWidth(1.0); c.rect(lx-5, ly-5, 10, 10, stroke=1, fill=0); c.restoreState()
label(310, 418, "40-ft ISO STRUCTURAL STEEL SKID FRAME (802)", 7.2, True)
# scrubber tower tall
c.saveState(); c.setLineWidth(1.1); c.rect(130, 282, 60, 120, stroke=1, fill=0); c.restoreState()
line(140, 402, 150, 412, 1.0); line(180, 402, 170, 412, 1.0); line(150, 412, 170, 412, 1.0)
label(160, 340, "SO2", 7.2, True); label(160, 330, "SCRUBBER", 7.2, True); label(160, 320, "(810)", 7.2, True)
# leach tank with cone
c.saveState(); c.setLineWidth(1.1); c.rect(215, 282, 80, 80, stroke=1, fill=0)
p = c.beginPath(); p.moveTo(225, 392); p.lineTo(285, 392); p.lineTo(262, 362); p.lineTo(248, 362); p.close(); c.drawPath(p, stroke=1, fill=0)
c.restoreState()
label(255, 322, "LEACH / SKIMMER", 6.8, True); label(255, 312, "/ MIXED-REO (812)", 6.8, True)
# press
c.saveState(); c.setLineWidth(1.1); c.rect(320, 282, 80, 70, stroke=1, fill=0); c.rect(345, 352, 30, 30, stroke=1, fill=0); c.restoreState()
label(360, 316, "BLOCK PRESS", 6.8, True); label(360, 306, "& CURING (814)", 6.8, True)
# fan
c.saveState(); c.setLineWidth(1.1); c.circle(455, 320, 26, stroke=1, fill=0); c.circle(455, 320, 8, stroke=1, fill=0); c.restoreState()
line(430, 282, 430, 294, 1.0); line(480, 282, 480, 294, 1.0)
label(455, 356, "FAN (818)", 6.8, True)
# tie-down anchors into pad
for ax in (110, 310, 510):
    line(ax, 267, ax, 250, 0.9)

box(72, 110, 470, 100, [
    "POD SCOPE: FAIL-OPEN DAMPER TIE-IN, COMPACT ON-SITE SO2 ACID, CENOSPHERE",
    "SKIMMER, MIXED-REO LEACH, AND MODULAR GEOPOLYMER BLOCK PRESS.",
    "QUICK-DISCONNECT TIE-IN FLANGES (820) ALLOW ADDITIONAL IDENTICAL MODULES",
    "TO BE CONNECTED IN STAGES UP TO FULL-HUB CAPACITY."], None, dashed=True, fs=7.4)
c.showPage()
c.save()
os.chmod(OUT, 0o600)
print("wrote", OUT)
