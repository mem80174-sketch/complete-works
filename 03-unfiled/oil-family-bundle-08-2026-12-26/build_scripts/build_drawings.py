#!/usr/bin/env python3
import os
import math
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors

OUT_PDF = "/workspace/legal/oil-family-bundle-08-2026-12-26/03-DRAWINGS-BUNDLE-08.pdf"
W, H = letter  # 612 x 792 pt

# USPTO margins: top 1.0" (72), left 1.0" (72), right 0.625" (45), bottom 0.5" (36)
ML, MR, MT, MB = 72, 45, 72, 36
DRAW_L, DRAW_R, DRAW_B, DRAW_T = ML, W - MR, MB + 24, H - MT - 12

def setup_sheet(c, sheet_num, total_sheets, fig_label):
    c.setStrokeColor(colors.black)
    c.setFillColor(colors.black)
    c.setLineWidth(1.0)
    c.setFont("Helvetica", 11)
    c.drawCentredString(W / 2.0, H - 48, f"{sheet_num}/{total_sheets}")
    c.setFont("Helvetica-Bold", 11)
    c.drawCentredString((DRAW_L + DRAW_R) / 2.0, MB + 8, fig_label)

def box(c, x, y, w, h, lines=None, num=None, dashed=False, lw=1.1, font_size=8.5, num_pos="tr"):
    c.saveState()
    c.setLineWidth(lw)
    if dashed:
        c.setDash(4, 3)
    c.setFillColor(colors.white)
    c.setStrokeColor(colors.black)
    c.rect(x, y, w, h, stroke=1, fill=1)
    c.setDash()
    c.setFillColor(colors.black)
    if lines:
        c.setFont("Helvetica", font_size)
        lh = font_size + 2.5
        total_h = len(lines) * lh
        start_y = y + (h + total_h) / 2.0 - font_size
        for i, ln in enumerate(lines):
            c.drawCentredString(x + w / 2.0, start_y - i * lh, ln)
    if num:
        c.setFont("Helvetica-Bold", 9)
        if num_pos == "tr":
            c.drawString(x + w + 4, y + h - 8, str(num))
        elif num_pos == "tl":
            c.drawRightString(x - 4, y + h - 8, str(num))
        elif num_pos == "top":
            c.drawCentredString(x + w / 2.0, y + h + 5, str(num))
        elif num_pos == "bot":
            c.drawCentredString(x + w / 2.0, y - 11, str(num))
        elif num_pos == "in_tr":
            c.drawRightString(x + w - 5, y + h - 11, str(num))
        elif num_pos == "in_tl":
            c.drawString(x + 5, y + h - 11, str(num))
    c.restoreState()

def arrow(c, x1, y1, x2, y2, lw=1.0, dashed=False):
    c.saveState()
    c.setLineWidth(lw)
    c.setStrokeColor(colors.black)
    c.setFillColor(colors.black)
    if dashed:
        c.setDash(4, 3)
    c.line(x1, y1, x2, y2)
    c.setDash()
    ang = math.atan2(y2 - y1, x2 - x1)
    ah = 6.5
    aw = 3.0
    p = c.beginPath()
    p.moveTo(x2, y2)
    p.lineTo(x2 - ah * math.cos(ang) + aw * math.sin(ang), y2 - ah * math.sin(ang) - aw * math.cos(ang))
    p.lineTo(x2 - ah * math.cos(ang) - aw * math.sin(ang), y2 - ah * math.sin(ang) + aw * math.cos(ang))
    p.close()
    c.drawPath(p, stroke=0, fill=1)
    c.restoreState()

def leader(c, x_target, y_target, x_num, y_num, num, align="left"):
    c.saveState()
    c.setLineWidth(0.75)
    c.setStrokeColor(colors.black)
    c.setFillColor(colors.black)
    c.line(x_target, y_target, x_num, y_num)
    c.circle(x_target, y_target, 1.5, stroke=1, fill=1)
    c.setFont("Helvetica-Bold", 8.5)
    if align == "left":
        c.drawString(x_num + 3, y_num - 3, str(num))
    elif align == "right":
        c.drawRightString(x_num - 3, y_num - 3, str(num))
    else:
        c.drawCentredString(x_num, y_num + 3, str(num))
    c.restoreState()

# ---------------- FIG 1 ----------------
def draw_fig1(c):
    setup_sheet(c, 1, 8, "FIG. 1")
    c.setFont("Helvetica-Bold", 10)
    c.drawString(DRAW_L, DRAW_T - 10, "100")

    c.saveState()
    c.setDash(6, 4)
    c.setLineWidth(0.8)
    c.rect(DRAW_L, DRAW_B + 15, DRAW_R - DRAW_L, DRAW_T - DRAW_B - 30, stroke=1, fill=0)
    c.restoreState()

    box(c, 85, 575, 105, 50, ["CRUDE OIL", "FEED LINE"], num="102", num_pos="top")
    box(c, 220, 565, 155, 68, ["FRONT-END BRINE &", "ELECTRIC/CHEM", "PRE-STRIPPER", "(95-99% H2O RECYCLE)"], num="104", num_pos="top")
    arrow(c, 190, 600, 220, 600)

    box(c, 415, 570, 130, 58, ["PARALLEL BROWNFIELD", "TIE-IN & FAIL-OPEN", "DAMPER"], num="134", num_pos="top")
    arrow(c, 375, 600, 415, 600, dashed=True)

    # Main Horizontal Sawtooth Manifold
    c.saveState()
    c.setLineWidth(1.4)
    base_y_l = 350
    base_y_r = 376
    mx_l, mx_r = 105, 525
    tooth_w = (mx_r - mx_l) / 4.0  # 105
    mid_x = mx_l + 2 * tooth_w     # 315

    c.line(mx_l, base_y_l, mx_r, base_y_r)
    c.line(mx_l, base_y_l, mx_l, 450)
    c.line(mx_r, base_y_r, mx_r, 450)
    for i in range(4):
        tx1 = mx_l + i * tooth_w
        tx2 = tx1 + tooth_w
        c.line(tx1, 450, tx2, 490)
        if i < 3:
            c.line(tx2, 490, tx2, 450)
    c.line(mx_r, 490, mx_r, 450)

    # Sealed Y|O Pressure Bulkhead (116)
    c.setLineWidth(2.4)
    by_mid = base_y_l + (base_y_r - base_y_l) * 0.5
    c.line(mid_x, by_mid, mid_x, 490)
    c.restoreState()

    c.setFont("Helvetica-Bold", 8.5)
    c.drawCentredString(mx_l + 0.5 * tooth_w, 425, "CHAMBER B")
    c.setFont("Helvetica", 8)
    c.drawCentredString(mx_l + 0.5 * tooth_w, 413, "112 (350 mmHg)")

    c.setFont("Helvetica-Bold", 8.5)
    c.drawCentredString(mx_l + 1.5 * tooth_w, 425, "CHAMBER Y")
    c.setFont("Helvetica", 8)
    c.drawCentredString(mx_l + 1.5 * tooth_w, 413, "114 (350 mmHg)")

    c.setFont("Helvetica-Bold", 8.5)
    c.drawCentredString(mx_l + 2.5 * tooth_w, 425, "CHAMBER O")
    c.setFont("Helvetica", 8)
    c.drawCentredString(mx_l + 2.5 * tooth_w, 413, "122 (30 mmHg)")

    c.setFont("Helvetica-Bold", 8.5)
    c.drawCentredString(mx_l + 3.5 * tooth_w, 425, "CHAMBER R")
    c.setFont("Helvetica", 8)
    c.drawCentredString(mx_l + 3.5 * tooth_w, 413, "124 (30 mmHg)")

    # Clean Stage A / Stage B headers above vapor arrows
    c.setFont("Helvetica-Bold", 8.5)
    c.drawCentredString(mx_l + 0.9 * tooth_w, 533, "STAGE A: 350 mmHg (110)")
    c.drawCentredString(mx_l + 3.1 * tooth_w, 533, "STAGE B: 30 mmHg (120)")

    # Feed arrow from 104 around left side to sloped entry 106
    c.line(297, 565, 297, 548)
    c.line(297, 548, 90, 548)
    c.line(90, 548, 90, 358)
    arrow(c, 90, 358, 105, 358)

    # Layout C Half-V diagonal inter-tooth pipes
    arrow(c, mx_l + 3.5 * tooth_w, 398, mx_l + 2.6 * tooth_w, 374, lw=1.1, dashed=True)
    arrow(c, mx_l + 1.5 * tooth_w, 398, mx_l + 0.6 * tooth_w, 366, lw=1.1, dashed=True)

    # Clean non-overlapping leaders
    leader(c, 225, 357, 188, 310, "106 (SLOPED ENTRY 5.5 DEG)", align="left")
    leader(c, mid_x, 472, mid_x, 515, "116 (Y|O BULKHEAD)", align="center")
    leader(c, mx_l + 3.1 * tooth_w, 386, 405, 315, "126 (LAYOUT C PIPING)", align="left")

    # Lower boxes
    box(c, 88, 185, 138, 65, ["VACUUM PUMP &", "AMBIENT CONDENSER", "TRAIN"], num="128", num_pos="bot")
    box(c, 252, 185, 148, 65, ["FCC INDIRECT FLUE", "HEATING JACKET", "(150-300 C, 0% O2 MIX)"], num="130", num_pos="bot")
    box(c, 424, 185, 126, 65, ["600 C SINTERED SiC", "+ Al2O3-ZrO2 20 nm", "NANOFILTER"], num="132", num_pos="bot")

    arrow(c, 132, 352, 132, 250)
    arrow(c, 326, 250, 326, 364)
    arrow(c, 400, 218, 424, 218)

    # Short clean overhead vapor arrows
    for i in range(4):
        vx = mx_l + (i + 1) * tooth_w - 8
        arrow(c, vx, 490, vx, 518, lw=0.9)
    c.setFont("Helvetica", 7.8)
    c.drawString(110, 552, "VAPOR CUTS: NAPHTHA / KEROSENE / DIESEL / VGO")

# ---------------- FIG 2 ----------------
def draw_fig2(c):
    setup_sheet(c, 2, 8, "FIG. 2")
    c.setFont("Helvetica-Bold", 10)
    c.drawString(DRAW_L, DRAW_T - 10, "200")

    xl, xr = 120, 500
    yl_b, yr_b = 270, 315
    yt_l, yt_r = 465, 565

    c.saveState()
    c.setLineWidth(1.6)
    c.line(xl, yl_b, xl, yt_l)
    c.line(xr, yr_b, xr, yt_r)
    c.line(xl, yt_l, xr, yt_r)
    c.line(xl, yl_b, xr, yr_b)
    c.setDash(3, 3)
    c.setLineWidth(0.8)
    ymid = (yl_b + yr_b) / 2.0
    c.line(xl, ymid, xr, ymid)
    c.restoreState()

    # Overhead Vapor Outlet Nozzle (204)
    c.setLineWidth(1.3)
    c.rect(xr - 48, yt_r - 5, 28, 42, stroke=1, fill=0)
    arrow(c, xr - 34, yt_r + 8, xr - 34, yt_r + 60)
    leader(c, xr - 20, yt_r + 22, xr + 8, yt_r + 32, "204", align="left")

    # Pipe Drip Corner Sump (208)
    c.rect(xl - 2, yl_b - 46, 36, 46, stroke=1, fill=0)
    arrow(c, xl + 16, yl_b - 46, xl + 16, yl_b - 125)
    leader(c, xl + 16, yl_b - 28, xl - 24, yl_b - 38, "208", align="right")

    # Tapered Cup / Frustum Base (210)
    p = c.beginPath()
    p.moveTo(220, yl_b + 12)
    p.lineTo(310, yl_b + 23)
    p.lineTo(290, yl_b - 32)
    p.lineTo(240, yl_b - 32)
    p.close()
    c.drawPath(p, stroke=1, fill=0)
    leader(c, 298, yl_b - 15, 345, yl_b - 22, "210 (CUP BASE)", align="left")

    # Sloped Bottom Crude Entry Duct (212)
    c.setLineWidth(1.2)
    c.line(105, 195, 495, 235)
    c.line(105, 168, 495, 208)
    c.line(105, 168, 105, 195)
    c.line(495, 208, 495, 235)
    arrow(c, 155, 184, 270, 196)
    arrow(c, 315, 201, 460, 216)
    leader(c, 300, 190, 250, 162, "212 (SLOPED ENTRY)", align="right")

    # Spark-Free Dielectric-Insulated Electrostatic Rods (214)
    for rx in [200, 255, 310, 365]:
        c.rect(rx - 4, 355, 8, 102, stroke=1, fill=0)
        c.line(rx, 360, rx, 452)
    leader(c, 255, 422, 165, 535, "214 (SPARK-FREE RODS)", align="right")

    # External AC Induction Thermal Trim Coils (216)
    for cy in range(350, 446, 16):
        c.circle(xr + 12, cy, 5, stroke=1, fill=0)
    leader(c, xr + 17, 398, xr + 30, 420, "216", align="left")

    box(c, 385, 82, 150, 46, ["HOT FCC HEAT ZONE", "(EXTRA VAPOR HEADROOM)"], num="218", num_pos="bot", dashed=True)
    arrow(c, 460, 128, 460, 204)
    box(c, 85, 82, 155, 46, ["COOLER LEFT-LOW", "SEDIMENT DRAIN SUMP"], num="220", num_pos="bot", dashed=True)

    leader(c, 260, 502, 220, 565, "202 (SAWTOOTH ROOF)", align="right")
    leader(c, 345, 297, 380, 332, "206 (5.5 DEG FLOOR)", align="left")
    c.setFont("Helvetica", 8)
    c.drawString(135, ymid + 4, "MIDSPAN PIVOT (VOL RATIO = 1.000)")
    c.drawString(135, 325, "LIQUID DRAINAGE -> LEFT-LOW")
    c.drawString(315, 478, "VAPOR RISE -> RIGHT-HIGH")

# ---------------- FIG 3 ----------------
def draw_fig3(c):
    setup_sheet(c, 3, 8, "FIG. 3")
    c.setFont("Helvetica-Bold", 10)
    c.drawString(DRAW_L, DRAW_T - 10, "300")

    box(c, 85, 595, 145, 50, ["CRUDE LINE + BRINE", "PRE-FILTER"], num="302", num_pos="top")
    box(c, 385, 595, 155, 50, ["DUAL SWING-OUT", "SELF-CLEANING MESH", "CARTRIDGES"], num="316", num_pos="top")

    # Underground thermal-stabilization soil envelope (322) - widened cleanly
    c.saveState()
    c.setDash(5, 4)
    c.setLineWidth(0.9)
    c.rect(82, 205, 472, 372, stroke=1, fill=0)
    c.restoreState()

    # Downhill Angled Vacuum Cascade Trunk Pipe (304)
    c.saveState()
    c.setLineWidth(1.6)
    c.line(118, 540, 415, 245)
    c.line(178, 565, 475, 270)
    c.line(118, 540, 178, 565)
    c.line(415, 245, 475, 270)
    c.restoreState()

    arrow(c, 150, 595, 150, 555)

    mesh_labels = ["MESH 1 (NAPHTHA)", "MESH 2 (KERO)", "MESH 3 (DIESEL)", "MESH 4 (VGO)", "MESH 5 (RESID)"]
    for i in range(5):
        t = 0.14 + i * 0.18
        x1 = 118 + t * (415 - 118)
        y1 = 540 + t * (245 - 540)
        x2 = 178 + t * (475 - 178)
        y2 = 565 + t * (270 - 565)
        c.saveState()
        c.setLineWidth(2.0)
        c.setDash(2, 1.5)
        c.line(x1, y1, x2, y2)
        c.restoreState()
        arrow(c, x2, y2, x2 + 22, y2 + 18, lw=0.9)
        c.setFont("Helvetica", 7.3)
        c.drawString(x2 + 25, y2 + 16, mesh_labels[i])

    # Non-overlapping leaders
    leader(c, 160, 498, 114, 498, "306", align="right")
    leader(c, 265, 395, 128, 395, "308", align="right")
    leader(c, 372, 288, 225, 288, "310", align="right")
    leader(c, 220, 440, 128, 445, "304 (PIPE)", align="right")
    leader(c, 315, 430, 445, 552, "318 (VAPOR DUMPS)", align="center")
    leader(c, 554, 520, 554, 520, "322", align="left")
    c.setFont("Helvetica", 7.8)
    c.drawString(90, 213, "322: UNDERGROUND THERMAL ENVELOPE (OR ELEVATED SUPPORT)")

    box(c, 85, 108, 130, 58, ["LOW-V RESISTIVE /", "INDUCTIVE HEATING", "LOOP (DECOUPLED)"], num="312", num_pos="bot")
    box(c, 235, 108, 135, 58, ["CURRENT-LIMITED HVDC", "STRIPPING LOOP", "(<30% BREAKDOWN)"], num="314", num_pos="bot")
    box(c, 390, 108, 155, 58, ["NO-ARC JOULE / INDUCTIVE", "BOTTOM CAKE FINISHER", "(480-505 C, ZERO ARC)"], num="320", num_pos="bot")

    arrow(c, 150, 166, 200, 458, dashed=True)
    arrow(c, 300, 166, 300, 360, dashed=True)
    arrow(c, 448, 255, 448, 166)
    arrow(c, 385, 616, 330, 455, dashed=True)

# ---------------- FIG 4 ----------------
def draw_fig4(c):
    setup_sheet(c, 4, 8, "FIG. 4")
    c.setFont("Helvetica-Bold", 10)
    c.drawString(DRAW_L, DRAW_T - 10, "400")

    box(c, 85, 555, 130, 68, ["CHARGED-MESH", "POLAR PRE-STRIPPER", "SECTION"], num="402", num_pos="top")
    box(c, 245, 555, 145, 68, ["V3 HORIZONTAL", "STAGED-VACUUM", "SAWTOOTH SECTION"], num="404", num_pos="top")
    box(c, 420, 555, 130, 68, ["CATALYTIC POLISHER", "(10 ppm ULSD", "FINISH)"], num="420", num_pos="top")
    arrow(c, 215, 589, 245, 589)
    arrow(c, 390, 589, 420, 589)

    box(c, 85, 380, 135, 68, ["FIRST-STAGE COOL", "MESH SOUR-WATER", "DRAW"], num="406", num_pos="bot")
    box(c, 250, 380, 145, 68, ["HEAT-AND-EXPAND /", "DC ELECTRO-STRIPPER", "(95-97% RECYCLE)"], num="408", num_pos="in_tr")
    box(c, 425, 380, 125, 68, ["RECYCLED WASH &", "COOLING WATER", "RETURN"], num="410", num_pos="bot")

    arrow(c, 150, 555, 150, 448)
    arrow(c, 220, 414, 250, 414)
    arrow(c, 395, 414, 425, 414)

    c.saveState()
    c.setDash(4, 3)
    c.line(488, 448, 488, 510)
    c.line(488, 510, 110, 510)
    arrow(c, 110, 510, 110, 555, dashed=True)
    c.restoreState()

    box(c, 85, 200, 125, 65, ["CAPTURED H2S &", "NH3 ACID-GAS", "HEADER"], num="412", num_pos="bot")
    box(c, 235, 200, 145, 65, ["WET H2SO4 CONVERTER", "& AMMONIUM SULFATE", "UNIT"], num="414", num_pos="bot")
    box(c, 405, 200, 145, 65, ["ON-SITE H2SO4 TO", "V/Ni & La/Ce LEACH", "(0.0 t/yr EXT ACID)"], num="416", num_pos="bot")

    arrow(c, 322, 380, 322, 310)
    c.line(322, 310, 148, 310)
    arrow(c, 148, 310, 148, 265)
    arrow(c, 210, 232, 235, 232)
    arrow(c, 380, 232, 405, 232)

    box(c, 175, 95, 265, 55, ["CLEAN C1-C4 LIGHT GAS -> SOFC / GENERATOR", "SELF-POWER UNIT (12.7-45.7 MWe)"], num="418", num_pos="bot")
    arrow(c, 322, 555, 322, 490, dashed=True)
    c.line(322, 490, 558, 490)
    c.line(558, 490, 558, 122)
    arrow(c, 558, 122, 440, 122)
    c.line(175, 122, 76, 122)
    c.line(76, 122, 76, 589)
    arrow(c, 76, 589, 85, 589, dashed=True)

# ---------------- FIG 5 ----------------
def draw_fig5(c):
    setup_sheet(c, 5, 8, "FIG. 5")
    c.setFont("Helvetica-Bold", 10)
    c.drawString(DRAW_L, DRAW_T - 10, "500")

    # Shifted housing slightly right so left leaders sit cleanly in whitespace
    hx, hy, hw, hh = 185, 215, 305, 350
    c.setLineWidth(1.6)
    c.rect(hx, hy, hw, hh, stroke=1, fill=0)
    c.setLineWidth(1.0)
    c.rect(hx + 14, hy + 14, hw - 28, hh - 28, stroke=1, fill=0)

    for fx in [245, 337, 430]:
        c.saveState()
        c.setLineWidth(1.4)
        c.rect(fx - 24, 272, 48, 228, stroke=1, fill=0)
        c.setLineWidth(0.9)
        c.rect(fx - 16, 280, 32, 212, stroke=1, fill=0)
        for hy2 in range(286, 486, 14):
            c.line(fx - 16, hy2, fx - 8, hy2 + 8)
            c.line(fx + 8, hy2, fx + 16, hy2 + 8)
        c.rect(fx - 8, 280, 16, 212, stroke=1, fill=0)
        c.setFillColor(colors.black)
        c.rect(fx - 26, 500, 52, 8, stroke=1, fill=1)
        c.restoreState()

    # Clean non-overlapping left & right leaders
    leader(c, hx, 535, 160, 545, "502 (HOUSING)", align="right")
    leader(c, 221, 455, 160, 465, "506 (Al2O3-ZrO2)", align="right")
    leader(c, 261, 385, 160, 385, "504 (SiC CORE)", align="right")
    leader(c, 456, 504, 505, 525, "508", align="left")
    c.setFont("Helvetica", 7.8)
    c.drawString(505, 512, "(600 C SEAL)")

    box(c, 85, 605, 195, 48, ["INDIRECT FLUE-GAS INLET", "(150-300 C, 0% O2-OIL MIX)"], num="510", num_pos="top")
    arrow(c, 220, 605, 220, 565)

    box(c, 355, 605, 190, 48, ["CLEAN GAS OUTLET", "(93% SOx / 86% CO2 TRAIN)"], num="512", num_pos="top")
    arrow(c, 435, 565, 435, 605)

    box(c, 80, 102, 145, 55, ["ACID/ALKALI LEACH", "SLURRY INLET", "(<=2.4% ALKALI LOSS)"], num="514", num_pos="bot")
    arrow(c, 200, 157, 200, 215)

    box(c, 240, 102, 145, 55, ["CLARIFIED PREGNANT", "LEACH OUTLET", "(V / Ni / La / Ce)"], num="516", num_pos="bot")
    arrow(c, 337, 215, 337, 157)

    box(c, 400, 102, 145, 55, ["BACK-PULSE CLEAN &", "ASH / POZZOLAN", "CAKE DISCHARGE"], num="518", num_pos="bot")
    arrow(c, 460, 215, 460, 157)

# ---------------- FIG 6 ----------------
def draw_fig6(c):
    setup_sheet(c, 6, 8, "FIG. 6")
    c.setFont("Helvetica-Bold", 10)
    c.drawString(DRAW_L, DRAW_T - 10, "600")

    box(c, 165, 600, 290, 52, ["AROMATIC FCC DECANT-OIL PRECURSOR POOL", "DISJOINT PARTITION: 80% / 8% / 12% (SUM = 100%)"], num="602", num_pos="top")

    box(c, 80, 465, 155, 65, ["MODULE 1A (80% POOL)", "TIER P1a NEEDLE-COKE", "STOP-POINT"], num="604", num_pos="in_tr")
    box(c, 80, 345, 155, 65, ["MODULE 1B (OPTIONAL)", "FCC-POWERED ELECTRIC", "EV GRAPHITE (>99.95% C)"], num="606", num_pos="bot")
    arrow(c, 220, 600, 157, 530)
    arrow(c, 157, 465, 157, 410)

    box(c, 255, 465, 145, 65, ["MODULE 2 (8% POOL)", "MESOPHASE PITCH", "HM/UHM CARBON FIBER"], num="608", num_pos="bot")
    arrow(c, 310, 600, 327, 530)

    box(c, 420, 465, 130, 65, ["REFINERY BUFFER", "(12% POOL) & FUEL /", "ASPHALT RETURN"], num="610", num_pos="bot")
    arrow(c, 410, 600, 485, 530)
    arrow(c, 400, 498, 420, 498, dashed=True)
    c.setFont("Helvetica-Bold", 8)
    c.drawString(403, 505, "609")

    box(c, 255, 345, 295, 55, ["SHARED ON-SITE H2SO4 LEACH MANIFOLD", "(100% FROM CAPTURED H2S; 0.0 t/yr EXT ACID)"], num="616", num_pos="top")

    box(c, 80, 200, 210, 68, ["MODULE 3: DUAL-DOOR V/Ni", "(FRONT BRINE/MESH + BACK ASH)", "-> 99.5% V2O5 & NiSO4.6H2O"], num="612", num_pos="in_tr")
    box(c, 320, 200, 230, 68, ["MODULE 4: SPENT FCC E-CAT", "RARE-EARTH LEACHING", "-> La2O3 & CeO2 OXIDES"], num="614", num_pos="in_tr")

    arrow(c, 330, 345, 200, 268)
    arrow(c, 435, 345, 435, 268)

    box(c, 135, 95, 355, 55, ["600 C CERAMIC NANOFILTER CLARIFICATION &", "CLEAN SCM POZZOLAN RECOVERY (ZERO LANDFILL)"], num="618", num_pos="bot")
    arrow(c, 185, 200, 240, 150)
    arrow(c, 435, 200, 390, 150)

# ---------------- FIG 7 ----------------
def draw_fig7(c):
    setup_sheet(c, 7, 8, "FIG. 7")
    c.setFont("Helvetica-Bold", 10)
    c.drawString(DRAW_L, DRAW_T - 10, "700")

    box(c, 85, 585, 195, 58, ["EXISTING BROWNFIELD", "REFINERY CRUDE / FCC", "UNIT"], num="702", num_pos="top")
    box(c, 325, 585, 220, 58, ["FAIL-OPEN DAMPER &", "3-DAY LIVE PARALLEL", "TIE-IN MANIFOLD"], num="704", num_pos="top")
    arrow(c, 280, 614, 325, 614)

    box(c, 85, 455, 460, 72, [
        "TIER C (COMMERCIAL ENTRY MODULAR PODS)",
        "OPTION C1: Passive 10k bpd Zero-Moving-Parts Slip-Stream Pod (Direct or Half-V)",
        "OPTION C2: Staged-Vac + Layout C + 600 C SiC Nanofilter + Brine Pre-Stripper"
    ], num="710", num_pos="in_tr")
    arrow(c, 435, 585, 435, 527)

    box(c, 85, 335, 460, 75, [
        "TIER M (MIDDLE / INDUSTRIAL SCALE BLOCKS)",
        "OPTION M1: 150k bpd Staged-Vac Horizontal Block + Layout C + FCC WHR Power",
        "OPTION M2: M1 + Brine Pre-Stripper + Twin Sealed FCC Trays + 600 C Filter + HVDC"
    ], num="720", num_pos="in_tr")
    arrow(c, 315, 455, 315, 410)

    box(c, 85, 210, 460, 80, [
        "TIER P (PRIVATE / TOP-END ZERO-WASTE HUBS)",
        "OPTION P1a: M2 + Modular Calcined Needle-Coke Stop-Point (Lower CapEx)",
        "OPTION P1b: P1a + FCC-Powered EV Graphite Skid + Disjoint Pitch Carbon Fiber",
        "OPTION P2: Full Zero-Waste Hub (+ Dual-Door V/Ni + E-Cat La/Ce + SCM Pozzolan)"
    ], num="730", num_pos="in_tr")
    arrow(c, 315, 335, 315, 290)

    box(c, 85, 100, 460, 62, [
        "STANDALONE ALL-ELECTRIC CASCADE & HYBRID COMBO VARIANT",
        "Furnace-Free Charged-Mesh Cascade Pipe (Elevated or Buried) / Combo Drop-In"
    ], num="740", num_pos="bot", dashed=True)
    arrow(c, 315, 210, 315, 162, dashed=True)

# ---------------- FIG 8 ----------------
def draw_fig8(c):
    setup_sheet(c, 8, 8, "FIG. 8")
    c.setFont("Helvetica-Bold", 10)
    c.drawString(DRAW_L, DRAW_T - 10, "800")

    box(c, 210, 355, 200, 85, [
        "STRICTLY CIVILIAN INDUSTRIAL",
        "PLC / DCS PROCESS CONTROL &",
        "SAFETY INTERLOCK CONTROLLER"
    ], num="800", num_pos="in_tr", lw=1.6)

    box(c, 80, 535, 180, 58, ["VACUUM PRESSURE-BOUNDARY", "SENSORS (350 / 30 mmHg", "& Y|O BULKHEAD DIFF)"], num="802", num_pos="top")
    box(c, 80, 225, 180, 62, ["HVDC CURRENT-LIMITER &", "BREAKDOWN MONITOR", "(<30%, CLASS I DIV 1)"], num="804", num_pos="bot")
    box(c, 80, 105, 180, 60, ["INDIRECT FLUE-GAS O2 /", "HYDROCARBON MONITOR", "(0% O2-OIL MIXING)"], num="810", num_pos="bot")

    box(c, 365, 535, 185, 58, ["DECOUPLED HEATING LOOP &", "EXTERNAL INDUCTION TRIM", "(+/- 2.0 C CONTROL)"], num="806", num_pos="top")
    box(c, 365, 225, 185, 62, ["NO-ARC BOTTOM CAKE", "FINISHER CURRENT / TEMP", "INTERLOCK (ZERO ARC)"], num="808", num_pos="bot")
    box(c, 365, 105, 185, 60, ["TWIN N2 LOCK-CHAMBER &", "SWING-CARTRIDGE SWAP", "SEQUENCER"], num="812", num_pos="bot")

    box(c, 210, 620, 200, 48, ["FAIL-OPEN BYPASS DAMPER &", "EMERGENCY N2 PURGE ACTUATOR"], num="814", num_pos="top")

    # Clean non-crossing orthogonal / direct routing
    arrow(c, 170, 535, 250, 440)
    arrow(c, 170, 287, 250, 355)
    # 810 -> 800 via clean central channel (x=285)
    c.line(260, 135, 285, 135)
    arrow(c, 285, 135, 285, 355)

    arrow(c, 370, 440, 455, 535)
    arrow(c, 370, 355, 455, 287)
    # 800 -> 812 via clean central channel (x=335)
    c.line(335, 355, 335, 135)
    arrow(c, 335, 135, 365, 135)

    arrow(c, 310, 440, 310, 620)

def main():
    os.makedirs(os.path.dirname(OUT_PDF), exist_ok=True)
    c = canvas.Canvas(OUT_PDF, pagesize=letter)
    c.setTitle("MYSTERIUM-BUNDLE-08 USPTO Patent Drawings (Sheets 1/8 - 8/8)")
    c.setAuthor("the project")
    for fn in [draw_fig1, draw_fig2, draw_fig3, draw_fig4, draw_fig5, draw_fig6, draw_fig7, draw_fig8]:
        fn(c)
        c.showPage()
    c.save()
    print("Regenerated clean drawings:", OUT_PDF)

if __name__ == "__main__":
    main()
