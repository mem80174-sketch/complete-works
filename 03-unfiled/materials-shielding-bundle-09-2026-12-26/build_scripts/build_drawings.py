#!/usr/bin/env python3
import os
import math
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors

OUT_PDF = "/workspace/legal/materials-shielding-bundle-09-2026-12-26/03-DRAWINGS-BUNDLE-09.pdf"
W, H = letter  # 612 x 792 pt

# USPTO margins: top >= 2.5cm (72pt), left >= 2.5cm (72pt), right >= 1.5cm (45pt), bottom >= 1.0cm (36pt)
ML, MR, MT, MB = 72, 45, 72, 36
DRAW_L, DRAW_R, DRAW_B, DRAW_T = ML, W - MR, MB + 28, H - MT - 16
DW = DRAW_R - DRAW_L  # 495 pt

def setup_sheet(c, sheet_num, total_sheets, fig_label):
    c.setStrokeColor(colors.black)
    c.setFillColor(colors.black)
    c.setLineWidth(1.0)
    c.setFont("Helvetica", 11)
    c.drawCentredString(W / 2.0, H - 46, f"{sheet_num}/{total_sheets}")
    c.setFont("Helvetica-Bold", 11.5)
    c.drawCentredString((DRAW_L + DRAW_R) / 2.0, MB + 8, fig_label)

def box(c, x, y, w, h, lines=None, num=None, dashed=False, lw=1.2, font_size=8.5, bold_first=True, num_pos="tr"):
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
        line_h = font_size + 2.5
        total_h = len(lines) * line_h
        start_y = y + h / 2.0 + total_h / 2.0 - font_size + 1.0
        for idx, ln in enumerate(lines):
            c.setFont("Helvetica-Bold" if (bold_first and idx == 0) else "Helvetica", font_size)
            c.drawCentredString(x + w / 2.0, start_y - idx * line_h, ln)
    if num:
        c.setFont("Helvetica-Bold", 9)
        if num_pos == "tr":
            c.drawRightString(x + w - 4, y + h - 11, str(num))
        elif num_pos == "tl":
            c.drawString(x + 4, y + h - 11, str(num))
        elif num_pos == "br":
            c.drawRightString(x + w - 4, y + 4, str(num))
        elif num_pos == "out_r":
            c.drawString(x + w + 5, y + h / 2.0 - 3, str(num))
        elif num_pos == "out_l":
            c.drawRightString(x - 5, y + h / 2.0 - 3, str(num))
    c.restoreState()

def arrow(c, x1, y1, x2, y2, lw=1.1, head=6):
    c.saveState()
    c.setStrokeColor(colors.black)
    c.setFillColor(colors.black)
    c.setLineWidth(lw)
    c.line(x1, y1, x2, y2)
    ang = math.atan2(y2 - y1, x2 - x1)
    p = c.beginPath()
    p.moveTo(x2, y2)
    p.lineTo(x2 - head * math.cos(ang - 0.42), y2 - head * math.sin(ang - 0.42))
    p.lineTo(x2 - head * math.cos(ang + 0.42), y2 - head * math.sin(ang + 0.42))
    p.close()
    c.drawPath(p, stroke=0, fill=1)
    c.restoreState()

def lead_label(c, tx, ty, px, py, num, align="left"):
    c.saveState()
    c.setStrokeColor(colors.black)
    c.setFillColor(colors.black)
    c.setLineWidth(0.9)
    c.line(tx, ty, px, py)
    c.circle(px, py, 1.8, stroke=1, fill=1)
    c.setFont("Helvetica-Bold", 9.5)
    if align == "left":
        c.drawString(tx + 3, ty - 3, str(num))
    else:
        c.drawRightString(tx - 3, ty - 3, str(num))
    c.restoreState()

def hatch_rect(c, x, y, w, h, kind="diag", step=8, lw=0.6):
    c.saveState()
    p = c.beginPath()
    p.rect(x, y, w, h)
    c.clipPath(p, stroke=0, fill=0)
    c.setStrokeColor(colors.black)
    c.setLineWidth(lw)
    if kind == "diag":
        d = -h
        while d < w + h:
            c.line(x + d, y, x + d + h, y + h)
            d += step
    elif kind == "cross":
        d = -h
        while d < w + h:
            c.line(x + d, y, x + d + h, y + h)
            c.line(x + d, y + h, x + d + h, y)
            d += step
    elif kind == "horiz":
        yy = y + step / 2.0
        while yy < y + h:
            c.line(x, yy, x + w, yy)
            yy += step
    elif kind == "dots":
        yy = y + step / 2.0
        row = 0
        while yy < y + h:
            xx = x + (step / 2.0 if row % 2 == 0 else step)
            while xx < x + w:
                c.circle(xx, yy, 1.0, stroke=1, fill=1)
                xx += step
            yy += step
            row += 1
    elif kind == "weave":
        yy = y + 6
        while yy < y + h - 3:
            pts = []
            xx = x + 4
            flip = 1
            while xx <= x + w - 4:
                pts.append((xx, yy + flip * 2.5))
                xx += 10
                flip *= -1
            for i in range(len(pts) - 1):
                c.line(pts[i][0], pts[i][1], pts[i+1][0], pts[i+1][1])
            yy += 10
    elif kind == "braid":
        yy = y + 8
        while yy < y + h - 4:
            xx = x + 4
            while xx < x + w - 12:
                c.line(xx, yy - 3, xx + 12, yy + 3)
                c.line(xx, yy + 3, xx + 12, yy - 3)
                xx += 12
            yy += 11
    c.restoreState()
    c.saveState()
    c.setStrokeColor(colors.black)
    c.setLineWidth(1.2)
    c.rect(x, y, w, h, stroke=1, fill=0)
    c.restoreState()

def draw_fig1(c):
    setup_sheet(c, 1, 7, "FIG. 1")
    # Outer platform container 100
    c.setLineWidth(1.0)
    c.setDash(5, 3)
    c.rect(DRAW_L + 4, DRAW_B + 10, DW - 8, DRAW_T - DRAW_B - 18, stroke=1, fill=0)
    c.setDash()
    c.setFont("Helvetica-Bold", 10)
    c.drawString(DRAW_L + 12, DRAW_T - 24, "UNIFIED 3-TIER TUNABLE CERAMIC MATERIALS PLATFORM")
    c.drawRightString(DRAW_R - 12, DRAW_T - 24, "100")

    # Top shared feedstock & ion-peening bus 150
    box(c, DRAW_L + 22, DRAW_T - 98, DW - 44, 56, [
        "SHARED CLOSED-LOOP FEEDSTOCK & ION-PEENING MANUFACTURING BUS",
        "Steel-Mill Slag Basalt | Domestic Sand/Coke SiO2-SiC | Spent FCC La2O3/CeO2",
        "Seeded Nanocrystal Growth + Noble-Gas (Ar+/He+) Ion-Peening (98.5-99.4% TD)"
    ], num="150", lw=1.3, font_size=8.5)

    # Four columns for Tiers C, M, M+, P
    cols = [
        ("110", "TIER C (ZERO-W)", [
            "Slag-Basalt Braid",
            "+ La/Ce Ceramic",
            "+ Ion-Peened Skin",
            "------------------",
            "1.62 kg/ft2 | 1,450 HV",
            "750-880 C Air",
            "$6.40-$13.80 / ft2"
        ], ["Structural, Precast,", "Dataplex, Marine"]),
        ("120", "TIER M (ZERO-W)", [
            "Woven SiO2/SiC Mesh",
            "+ Slag-Basalt Backing",
            "+ La/Ce + Ion-Peen",
            "------------------",
            "1.68 kg/ft2 | 1,900 HV",
            "1,050-1,550 C Air",
            "Self-Healing SiO2"
        ], ["Furnaces, Refineries,", "Reentry & Heat"]),
        ("130", "TIER M+ (LIGHT-W)", [
            "Encapsulated 5-15% W",
            "Inside 99% TD Shell",
            "+ SiO2/SiC + Basalt",
            "------------------",
            "2.51 kg/ft2 | 2,100 HV",
            "98-99.9% Ox Block",
            "Extreme Erosion"
        ], ["Slurry, Mining,", "Heavy Wear Liners"]),
        ("140", "TIER P (GRADED-Z)", [
            "L1: H-Rich/B-10/2%Gd",
            "L2: La/Ce SiC Barrier",
            "L3: W/WB4 Gamma",
            "------------------",
            "3.41x-4.34x Atten.",
            "10.7x Lower Brem.",
            "1,200-1,600 C"
        ], ["SMR Nuclear, Med,", "Orbital/Mars Vault"])
    ]
    gap = 10
    col_w = (DW - 44 - 3 * gap) / 4.0
    start_x = DRAW_L + 22
    top_y = DRAW_T - 340
    box_h = 198
    for i, (num, title, lines, app) in enumerate(cols):
        cx = start_x + i * (col_w + gap)
        arrow(c, cx + col_w / 2.0, DRAW_T - 98, cx + col_w / 2.0, top_y + box_h, lw=1.1)
        box(c, cx, top_y, col_w, box_h, [title] + lines, num=num, lw=1.25, font_size=7.6)
        arrow(c, cx + col_w / 2.0, top_y, cx + col_w / 2.0, top_y - 44, lw=1.1)
        box(c, cx, top_y - 104, col_w, 60, app, lw=1.0, font_size=7.8, bold_first=False)

    # Bottom application spectrum bar 160
    box(c, DRAW_L + 22, DRAW_B + 26, DW - 44, 48, [
        "STRICTLY CIVILIAN DEPLOYMENT SPECTRUM (SCALABLE SINGLE-PLANT ARCHITECTURE)",
        "Mass Infrastructure & Steel Replacement  --->  High-Heat Industrial  --->  Civilian Radiation & Space"
    ], num="160", lw=1.2, font_size=8.2)

    # Vertical connectors from app boxes to 160
    for i in range(4):
        cx = start_x + i * (col_w + gap) + col_w / 2.0
        arrow(c, cx, top_y - 104, cx, DRAW_B + 74, lw=1.0)

def draw_fig2(c):
    setup_sheet(c, 2, 7, "FIG. 2")
    c.setFont("Helvetica-Bold", 10)
    c.drawCentredString((DRAW_L + DRAW_R) / 2.0, DRAW_T - 18, "TIER C: ZERO-TUNGSTEN SLAG-BASALT CERAMIC PANEL (CROSS-SECTION)")

    px = DRAW_L + 50
    pw = DW - 140
    # Top to bottom layers of Tier C Panel 200
    y_top = DRAW_T - 95

    # 210 Outer Ion-Peened Skin
    h1 = 44
    hatch_rect(c, px, y_top - h1, pw, h1, kind="dots", step=7)
    box(c, px + 55, y_top - h1 + 8, pw - 110, h1 - 16, ["NOBLE-GAS (Ar+/He+) ION-PEENED SKIN (98.5-99.4% TD)"], lw=0.8, font_size=8)
    lead_label(c, px + pw + 22, y_top - h1 / 2.0, px + pw, y_top - h1 / 2.0, "210", "left")

    # 220 Upper La/Ce Ceramic Matrix
    y2 = y_top - h1
    h2 = 76
    hatch_rect(c, px, y2 - h2, pw, h2, kind="diag", step=10)
    box(c, px + 40, y2 - h2 + 18, pw - 80, h2 - 36, [
        "La2O3 / CeO2-DOPED (1-3 wt%) Al2O3 / SiC MATRIX",
        "Grain-Boundary Toughened | 1,450 HV Wear Face"
    ], lw=0.8, font_size=8)
    lead_label(c, px + pw + 22, y2 - h2 / 2.0, px + pw, y2 - h2 / 2.0, "220", "left")

    # 230 Multi-Axis Braided Steel-Slag Basalt Fiber Core
    y3 = y2 - h2
    h3 = 148
    hatch_rect(c, px, y3 - h3, pw, h3, kind="braid", step=10)
    box(c, px + 36, y3 - h3 + 48, pw - 72, 52, [
        "MULTI-AXIS BRAIDED STEEL-SLAG BASALT CORE",
        "Crack-Arrest Fiber Bridging (K_Ic ~ 11.8 MPa*m^0.5)",
        "14x-28x Flexural Work-of-Fracture vs Bare Tile"
    ], lw=0.9, font_size=8)
    lead_label(c, px + pw + 22, y3 - h3 / 2.0, px + pw, y3 - h3 / 2.0, "230", "left")

    # Crack-deflection callout 240 on left side
    cx1, cy1 = px + 26, y2 - 12
    c.setLineWidth(1.6)
    p = c.beginPath()
    p.moveTo(cx1, y_top)
    p.lineTo(cx1 + 3, y2 - 30)
    p.lineTo(cx1 - 4, y3 - 10)
    p.lineTo(cx1 + 14, y3 - 26)
    p.lineTo(cx1 + 6, y3 - 40)
    c.drawPath(p, stroke=1, fill=0)
    lead_label(c, px - 16, y3 - 26, cx1 + 8, y3 - 26, "240", "right")
    c.setFont("Helvetica", 7.8)
    c.drawRightString(px - 18, y3 - 38, "CRACK")
    c.drawRightString(px - 18, y3 - 48, "ARREST")

    # 220b Lower La/Ce Matrix
    y4 = y3 - h3
    h4 = 58
    hatch_rect(c, px, y4 - h4, pw, h4, kind="diag", step=10)
    box(c, px + 55, y4 - h4 + 14, pw - 110, h4 - 28, ["LOWER La/Ce-DOPED CERAMIC MATRIX"], lw=0.8, font_size=8)

    # 250 Back Ion-Peened Seal Layer
    y5 = y4 - h4
    h5 = 40
    hatch_rect(c, px, y5 - h5, pw, h5, kind="dots", step=7)
    box(c, px + 65, y5 - h5 + 8, pw - 130, h5 - 16, ["BACK ION-PEENED MOISTURE/SALT SEAL (50-YR)"], lw=0.8, font_size=8)
    lead_label(c, px + pw + 22, y5 - h5 / 2.0, px + pw, y5 - h5 / 2.0, "250", "left")

    # 260 Interlocking Keyway Edge on left bottom
    c.setLineWidth(1.2)
    c.setFillColor(colors.white)
    c.rect(px - 14, y4 - h4 + 10, 14, 38, stroke=1, fill=1)
    lead_label(c, px - 24, y4 - h4 + 29, px - 14, y4 - h4 + 29, "260", "right")

    # Bracket for overall panel 200
    c.setLineWidth(1.0)
    bx = px + pw + 44
    c.line(bx, y_top, bx + 6, y_top)
    c.line(bx + 6, y_top, bx + 6, y5 - h5)
    c.line(bx, y5 - h5, bx + 6, y5 - h5)
    c.setFillColor(colors.black)
    c.setFont("Helvetica-Bold", 10)
    c.drawString(bx + 9, (y_top + y5 - h5) / 2.0 - 4, "200")

    # Bottom summary box
    box(c, DRAW_L + 30, DRAW_B + 32, DW - 60, 74, [
        "TIER C STRUCTURAL & WEAR PERFORMANCE (12 IN x 12 IN x 1/4 IN REFERENCE TILE)",
        "Mass: 1.62 kg (65% lighter than A36 Steel)  |  Wear Life: 11.0x vs A36 Steel  |  Zero Tungsten",
        "Continuous Air Service: 750-880 C  |  Drop-Impact Survival: 42-88 J  |  Salt/Corrosion Life: 50+ yr"
    ], lw=1.0, font_size=8)

def draw_fig3(c):
    setup_sheet(c, 3, 7, "FIG. 3")
    c.setFont("Helvetica-Bold", 10)
    c.drawCentredString((DRAW_L + DRAW_R) / 2.0, DRAW_T - 18, "TIER M: WOVEN HIGH-SILICA (SiO2/SiC) + SLAG-BASALT HIGH-HEAT PANEL")

    # Incident heat flux arrows at top
    px = DRAW_L + 60
    pw = DW - 150
    y_top = DRAW_T - 110
    for i in range(5):
        ax = px + 35 + i * ((pw - 70) / 4.0)
        arrow(c, ax, y_top + 48, ax, y_top + 6, lw=1.1)
    c.setFont("Helvetica-Bold", 8.5)
    c.drawCentredString(px + pw / 2.0, y_top + 54, "HIGH-TEMPERATURE OXIDIZING AIR SERVICE (1,050 - 1,550 C)")

    # 310 Self-Healing SiO2 Glaze
    h1 = 36
    hatch_rect(c, px, y_top - h1, pw, h1, kind="horiz", step=5)
    box(c, px + 45, y_top - h1 + 6, pw - 90, h1 - 12, ["SELF-HEALING SiO2 PASSIVATION GLAZE (ZERO WO3 LOSS)"], lw=0.8, font_size=7.8)
    lead_label(c, px + pw + 20, y_top - h1 / 2.0, px + pw, y_top - h1 / 2.0, "310", "left")

    # 320 Woven SiO2/SiC Mesh Hot-Face Zone
    y2 = y_top - h1
    h2 = 128
    hatch_rect(c, px, y2 - h2, pw, h2, kind="weave", step=10)
    box(c, px + 30, y2 - h2 + 34, pw - 60, 60, [
        "WOVEN HIGH-SILICA (SiO2) / SiC FIBER MESH HOT FACE",
        "Zero Tungsten | Non-Oxidizing in Air to 1,550 C",
        "Ion-Peened 98.5-99.4% TD + 1,900 HV Wear Hardness"
    ], lw=0.9, font_size=8)
    lead_label(c, px + pw + 20, y2 - h2 / 2.0, px + pw, y2 - h2 / 2.0, "320", "left")

    # 330 La/Ce Refractory Matrix + Seeded Growth Callout (right side, below 320)
    lead_label(c, px + pw + 20, y2 - h2 + 20, px + pw - 14, y2 - h2 + 20, "330", "left")

    # 340 Graded Thermal Transition Interlayer
    y3 = y2 - h2
    h3 = 58
    hatch_rect(c, px, y3 - h3, pw, h3, kind="dots", step=7)
    box(c, px + 35, y3 - h3 + 12, pw - 70, h3 - 24, [
        "GRADED THERMAL TRANSITION & CTE STRESS-RELIEF LAYER",
        "Drops Temperature Below Basalt Softening Threshold (<800 C)"
    ], lw=0.8, font_size=7.8)
    lead_label(c, px + pw + 20, y3 - h3 / 2.0, px + pw, y3 - h3 / 2.0, "340", "left")

    # 350 Braided Slag-Basalt Backing Layer
    y4 = y3 - h3
    h4 = 128
    hatch_rect(c, px, y4 - h4, pw, h4, kind="braid", step=10)
    box(c, px + 30, y4 - h4 + 34, pw - 60, 60, [
        "BRAIDED STEEL-SLAG BASALT TOUGH BACKING (<=800 C)",
        "Crack-Arrest Toughness K_Ic ~ 15.2 MPa*m^0.5",
        "Low-Cost Structural Backing | 55-112 J Impact Survival"
    ], lw=0.9, font_size=8)
    lead_label(c, px + pw + 20, y4 - h4 / 2.0, px + pw, y4 - h4 / 2.0, "350", "left")

    # 360 Thermal Gradient Arrow on Left
    gx = px - 30
    arrow(c, gx, y_top - 10, gx, y4 - h4 + 10, lw=1.4, head=7)
    c.saveState()
    c.translate(gx - 8, (y_top + y4 - h4) / 2.0)
    c.rotate(90)
    c.setFont("Helvetica-Bold", 8.5)
    c.drawCentredString(0, 0, "THERMAL GRADIENT (1,550 C -> <800 C)   360")
    c.restoreState()

    # Bracket 300
    bx = px + pw + 44
    c.setLineWidth(1.0)
    c.line(bx, y_top, bx + 6, y_top)
    c.line(bx + 6, y_top, bx + 6, y4 - h4)
    c.line(bx, y4 - h4, bx + 6, y4 - h4)
    c.setFont("Helvetica-Bold", 10)
    c.drawString(bx + 9, (y_top + y4 - h4) / 2.0 - 4, "300")

    box(c, DRAW_L + 30, DRAW_B + 32, DW - 60, 74, [
        "TIER M HIGH-HEAT PERFORMANCE SUMMARY (ZERO TUNGSTEN)",
        "100h Air Oxidation @ 800 C: 0.00 mg/cm2 | @ 1,200 C: 0.01-0.08 mg/cm2 (vs 270-420 for Bare W)",
        "Lowest Cost per 100 C Thermal Headroom (>500 C): $0.94-$3.56 | Thermal-Shock Cycles: 48-200"
    ], lw=1.0, font_size=8)

def draw_fig4(c):
    setup_sheet(c, 4, 7, "FIG. 4")
    c.setFont("Helvetica-Bold", 10)
    c.drawCentredString((DRAW_L + DRAW_R) / 2.0, DRAW_T - 18, "TIER M+: HERMETICALLY ENCAPSULATED LIGHT-TUNGSTEN (5-15 VOL%) HYBRID")

    px = DRAW_L + 56
    pw = DW - 140
    y_top = DRAW_T - 100
    total_h = 340

    # Outer Hermetic Shell 410 (full perimeter encapsulation)
    hatch_rect(c, px, y_top - total_h, pw, total_h, kind="dots", step=6)
    lead_label(c, px + pw + 20, y_top - 16, px + pw - 8, y_top - 16, "410", "left")
    c.setFont("Helvetica", 7.5)
    c.drawString(px + pw + 22, y_top - 28, "98.5-99.4% TD")
    c.drawString(px + pw + 22, y_top - 38, "HERMETIC SKIN")

    # Inner cavity (encapsulated core + backing) inside 24pt wall
    m = 24
    ix, iy, iw, ih = px + m, y_top - total_h + m, pw - 2 * m, total_h - 2 * m
    c.setFillColor(colors.white)
    c.setStrokeColor(colors.black)
    c.setLineWidth(1.5)
    c.rect(ix, iy, iw, ih, stroke=1, fill=1)

    # Top of inner cavity: Oxygen-Exclusion Interface 420
    box(c, px + 30, y_top - 21, pw - 60, 16, ["HERMETIC ION-PEENED Al2O3/SiC SHELL (O2 BARRIER)"], lw=0.8, font_size=7.4)
    lead_label(c, px - 16, y_top - m - 2, ix + 8, y_top - m - 2, "420", "right")
    c.setFont("Helvetica", 7.2)
    c.drawRightString(px - 18, y_top - m - 14, "O2 BLOCK")

    # Upper inner zone: 430 Encapsulated Light-W/WC (5-15 vol%) + 440 La/Ce Ceramic & SiO2/SiC sub-mesh
    h_core = 170
    hatch_rect(c, ix, y_top - m - h_core, iw, h_core, kind="cross", step=12)
    # Draw dispersed W/WC phase particles (solid black dots/hexagons) inside core
    for r in range(3):
        for col in range(6):
            dx = ix + 24 + col * ((iw - 48) / 5.0)
            dy = y_top - m - 26 - r * 58
            if not (ix + 35 < dx < ix + iw - 35 and y_top - m - 118 < dy < y_top - m - 52):
                c.setFillColor(colors.black)
                c.circle(dx, dy, 4.5, stroke=1, fill=1)
    box(c, ix + 26, y_top - m - 118, iw - 52, 66, [
        "ENCAPSULATED LIGHT-TUNGSTEN PHASE (5-15 vol% W/WC)",
        "Dispersed in La/Ce-Doped Al2O3/SiC + Woven SiO2/SiC Sub-Mesh",
        "98.1%-99.9% Reduction in >550 C Volatile WO3 Oxidation"
    ], lw=0.9, font_size=7.8)
    lead_label(c, px + pw + 20, y_top - m - 65, ix + iw - 12, y_top - m - 65, "430", "left")
    lead_label(c, px + pw + 20, y_top - m - 135, ix + iw - 20, y_top - m - 135, "440", "left")

    # Lower inner zone: 450 Braided Slag-Basalt Backing
    h_back = ih - h_core
    hatch_rect(c, ix, iy, iw, h_back, kind="braid", step=10)
    box(c, ix + 28, iy + 28, iw - 56, h_back - 56, [
        "BRAIDED STEEL-SLAG BASALT CRACK-ARREST BACKING",
        "K_Ic ~ 16.8 MPa*m^0.5 | 2,100 HV Wear | 19.0x vs A36 Steel"
    ], lw=0.9, font_size=7.8)
    lead_label(c, px + pw + 20, iy + h_back / 2.0, ix + iw - 10, iy + h_back / 2.0, "450", "left")

    # Perimeter Edge Seal 460
    lead_label(c, px - 14, iy + 18, px + 10, iy + 18, "460", "right")
    c.setFont("Helvetica", 7.3)
    c.drawRightString(px - 16, iy + 6, "EDGE SEAL")

    # Overall panel 400
    c.setFont("Helvetica-Bold", 10)
    c.drawCentredString(px + pw / 2.0, y_top - total_h - 18, "PANEL ASSEMBLY 400")

    box(c, DRAW_L + 30, DRAW_B + 32, DW - 60, 74, [
        "TIER M+ EXTREME EROSION & THERMAL-MASS HYBRID SUMMARY",
        "Mass: 2.51 kg/ft2 (46% lighter than steel)  |  Continuous Air Temp: 1,100-1,500 C (when shell intact)",
        "100h Oxidation @ 1,200 C: 0.35-2.80 mg/cm2 (99.3-99.9% cut vs 270-420 mg/cm2 Bare W)"
    ], lw=1.0, font_size=8)

def draw_fig5(c):
    setup_sheet(c, 5, 7, "FIG. 5")
    c.setFont("Helvetica-Bold", 10)
    c.drawCentredString((DRAW_L + DRAW_R) / 2.0, DRAW_T - 18, "TIER P: FULL GRADED-Z RADIATION & EXTREME-HEAT SHIELD (20 g/cm2 STACK)")

    px = DRAW_L + 58
    pw = DW - 148
    y_top = DRAW_T - 108

    # 505 Incident mixed radiation & heat arrows
    for i in range(5):
        ax = px + 32 + i * ((pw - 64) / 4.0)
        arrow(c, ax, y_top + 48, ax, y_top + 6, lw=1.2)
    c.setFont("Helvetica-Bold", 8.5)
    c.drawCentredString(px + pw / 2.0, y_top + 54, "INCIDENT MIXED FIELD: GAMMA + FAST/THERMAL NEUTRONS + BETA + HEAT (505)")

    # 510 Layer 1: Low-Z H-Rich + Enriched B-10 + ~2.0% Piano-Key Gd
    h1 = 96
    hatch_rect(c, px, y_top - h1, pw, h1, kind="diag", step=9)
    box(c, px + 20, y_top - h1 + 16, pw - 40, h1 - 32, [
        "LAYER 1 (LOW-Z FRONT): H-RICH + ENRICHED B-10 + ~2.0% PIANO-KEY Gd",
        "10.71x Lower Front Bremsstrahlung (1.36% vs 14.53% W-Outside)",
        "Thermalizes Fast Neutrons & Avoids 5% Gd 7.94 MeV Capture-Gamma Penalty"
    ], lw=0.9, font_size=7.7)
    lead_label(c, px + pw + 18, y_top - h1 / 2.0, px + pw, y_top - h1 / 2.0, "510", "left")

    # 520 Layer 2: Intermediate-Z La/Ce Ceramic Transition
    y2 = y_top - h1
    h2 = 72
    hatch_rect(c, px, y2 - h2, pw, h2, kind="weave", step=10)
    box(c, px + 24, y2 - h2 + 12, pw - 48, h2 - 24, [
        "LAYER 2 (INTERMEDIATE-Z): La2O3/CeO2-DOPED SiC / Al2O3 BARRIER",
        "Thermal-Shock Toughened (3.2x-8.0x Cycles) | Mechanical & CTE Buffer"
    ], lw=0.9, font_size=7.7)
    lead_label(c, px + pw + 18, y2 - h2 / 2.0, px + pw, y2 - h2 / 2.0, "520", "left")

    # 530 Layer 3: High-Z W/WB4 Gamma & Capture-Gamma Stopper
    y3 = y2 - h2
    h3 = 96
    hatch_rect(c, px, y3 - h3, pw, h3, kind="cross", step=9)
    box(c, px + 10, y3 - h3 + 16, pw - 20, h3 - 32, [
        "LAYER 3 (HIGH-Z BACK): W / WB4 PHOTON & CAPTURE-GAMMA STOPPER",
        "Blocks 46.4%-63.8% of Layer-1/2 Capture Gammas + Primary Photons",
        "Refractory Stability 1,200-1,600 C (vs 327 C Lead Melting)"
    ], lw=0.9, font_size=7.4)
    lead_label(c, px + pw + 18, y3 - h3 / 2.0, px + pw, y3 - h3 / 2.0, "530", "left")

    # 540 Layer 4: Ion-Peened Structural/Thermal Skin
    y4 = y3 - h3
    h4 = 52
    hatch_rect(c, px, y4 - h4, pw, h4, kind="dots", step=6)
    box(c, px + 28, y4 - h4 + 8, pw - 56, h4 - 16, [
        "LAYER 4: NOBLE-GAS ION-PEENED SKIN (98.5-99.4% TD)",
        "Cuts Pinhole Streaming 11.14% -> 0.85% (+9.3% Zero-Mass Gain)"
    ], lw=0.9, font_size=7.7)
    lead_label(c, px + pw + 18, y4 - h4 / 2.0, px + pw, y4 - h4 / 2.0, "540", "left")

    # Graded-Z arrow on left
    gx = px - 28
    arrow(c, gx, y_top - 10, gx, y4 - h4 + 10, lw=1.4, head=7)
    c.saveState()
    c.translate(gx - 8, (y_top + y4 - h4) / 2.0)
    c.rotate(90)
    c.setFont("Helvetica-Bold", 8.5)
    c.drawCentredString(0, 0, "GRADED-Z ORDER: LOW-Z ---> MID-Z ---> HIGH-Z")
    c.restoreState()

    # Bracket 500
    bx = px + pw + 52
    c.setLineWidth(1.0)
    c.line(bx, y_top, bx + 8, y_top)
    c.line(bx + 8, y_top, bx + 8, y4 - h4)
    c.line(bx, y4 - h4, bx + 8, y4 - h4)
    c.setFont("Helvetica-Bold", 10)
    c.drawString(bx + 12, (y_top + y4 - h4) / 2.0 - 4, "500")

    # Protected side 550
    arrow(c, px + pw / 2.0, y4 - h4, px + pw / 2.0, y4 - h4 - 30, lw=1.2)
    box(c, DRAW_L + 30, DRAW_B + 30, DW - 60, 74, [
        "PROTECTED CIVILIAN ZONE (SMR / MEDICAL / ORBITAL COMPUTE / CREW VAULT)  -  550",
        "Mixed-Field Attenuation: 3.41x / 3.92x / 4.34x (vs 3.09x Reversed, 1.79x Pb, 1.99x Al)",
        "Mass Saved vs Lead: 52.5%-60.3%  |  Mass Saved vs Aluminum: 43.7%-53.0%  |  100% Lead-Free"
    ], lw=1.0, font_size=7.9)

def draw_fig6(c):
    setup_sheet(c, 6, 7, "FIG. 6")
    c.setFont("Helvetica-Bold", 10)
    c.drawCentredString((DRAW_L + DRAW_R) / 2.0, DRAW_T - 18, "CLOSED-LOOP DOMESTIC FEEDSTOCK & ION-PEENED MANUFACTURING FLOW")

    # Row 1: 4 Feedstock Sources (610, 620, 630, 640)
    gap = 10
    bw = (DW - 20 - 3 * gap) / 4.0
    sx = DRAW_L + 10
    y1 = DRAW_T - 148
    h1 = 108
    feeds = [
        ("610", "STEEL-MILL SLAG", ["Molten Slag Draw", "-> Basalt Fiber", "-> Multi-Axis Braid", "(Tier C/M/M+)"]),
        ("620", "SAND + COKE", ["Domestic Silica", "+ Refinery Carbon", "-> Woven SiO2/SiC", "(Tier M/M+/P)"]),
        ("630", "SPENT FCC CAT.", ["Refinery Byproduct", "-> 1-3 wt% La/Ce", "Oxide + Pozzolan", "(All Tiers)"]),
        ("640", "OPTIONAL SHIELD", ["Tier M+: 5-15% W", "Tier P: W/WB4,", "B-10 + ~2% Gd", "(Civilian Only)"]),
    ]
    for i, (num, title, lines) in enumerate(feeds):
        bx = sx + i * (bw + gap)
        box(c, bx, y1, bw, h1, [title] + lines, num=num, lw=1.2, font_size=7.6)
        arrow(c, bx + bw / 2.0, y1, bx + bw / 2.0, y1 - 42, lw=1.1)

    # Row 2: 650 Matrix Infiltration & Seeded Growth
    y2 = y1 - 134
    box(c, DRAW_L + 28, y2, DW - 56, 92, [
        "SLURRY INFILTRATION, LAYER ASSEMBLY & SEEDED CRYSTAL GROWTH TEMPLATING",
        "1-5 wt% Pre-Synthesized Nanocrystal Templates (Al2O3 / SiC / B4C / WB4)",
        "Selectable Architecture: Tier C (Slag-Basalt) | Tier M (SiO2/SiC+Basalt) | Tier M+ | Tier P (Graded-Z)",
        "(Exact shop-floor batching sequences & proprietary ramp schedules retained as in-house know-how)"
    ], num="650", lw=1.3, font_size=8.0)

    arrow(c, (DRAW_L + DRAW_R) / 2.0, y2, (DRAW_L + DRAW_R) / 2.0, y2 - 42, lw=1.3)

    # Row 3: 660 Noble-Gas Ion-Peening & Reduced-Temp Kiln Sintering
    y3 = y2 - 138
    box(c, DRAW_L + 28, y3, DW - 56, 96, [
        "NOBLE-GAS (Ar+ / He+) ION-PEENING & REDUCED-TEMPERATURE KILN SINTERING",
        "Closes Surface & Interconnected Micro-Pores -> 98.5%-99.4% Theoretical Density",
        "Drops Kiln Sintering Temp -150 C to -250 C (7.1%-17.5% Net Energy Saved After Ion-Beam Power)",
        "Cuts Radiation Pinhole Streaming 11.14% -> 0.85% & Hermetically Seals Encapsulated Phases"
    ], num="660", lw=1.3, font_size=8.0)

    arrow(c, (DRAW_L + DRAW_R) / 2.0, y3, (DRAW_L + DRAW_R) / 2.0, y3 - 42, lw=1.3)

    # Row 4: 670 QC Verification & Output Panels
    y4 = y3 - 132
    box(c, DRAW_L + 28, y4, DW - 56, 90, [
        "NON-DESTRUCTIVE QC VERIFICATION & FINISHED MODULAR PANEL OUTPUT",
        "Density / Hermeticity / Hardness / Thermal-Shock Verification (Zero Toxic Lead)",
        "Outputs: Tier C Structural/Precast | Tier M High-Heat | Tier M+ Wear | Tier P Graded-Z Shield"
    ], num="670", lw=1.3, font_size=8.0)

def draw_fig7(c):
    setup_sheet(c, 7, 7, "FIG. 7")
    c.setFont("Helvetica-Bold", 10)
    c.drawCentredString((DRAW_L + DRAW_R) / 2.0, DRAW_T - 18, "TERRESTRIAL QUICK-FAB PRECAST WALL (700A) & SPACE/PLANETARY VAULT (700B)")

    # --- TOP HALF: 700A Quick-Fab Precast Concrete / Dataplex / Rapid Shelter Wall ---
    yA_top = DRAW_T - 48
    hA = 258
    c.setLineWidth(1.0)
    c.setDash(4, 3)
    c.rect(DRAW_L + 10, yA_top - hA, DW - 20, hA, stroke=1, fill=0)
    c.setDash()
    c.setFont("Helvetica-Bold", 9.5)
    c.drawString(DRAW_L + 18, yA_top - 16, "700A: QUICK-FAB PRECAST CONCRETE / DATAPLEX / SHELTER WALL ASSEMBLY")

    wx = DRAW_L + 64
    wy = yA_top - hA + 34
    ww = DW - 170
    wh = 186

    # Left outer ceramic sheet 710
    hatch_rect(c, wx, wy, 40, wh, kind="weave", step=8)
    lead_label(c, wx - 10, wy + wh - 24, wx + 10, wy + wh - 24, "710", "right")
    c.setFont("Helvetica", 7.2)
    c.drawRightString(wx - 12, wy + wh - 36, "TIER C/M")
    c.drawRightString(wx - 12, wy + wh - 46, "SHELL")

    # Center fast-fill concrete core 720
    cx = wx + 40
    cw = ww - 80
    hatch_rect(c, cx, wy, cw, wh, kind="dots", step=11)
    # Braided basalt rebar grid 730 inside core
    c.setLineWidth(1.6)
    for rx in [cx + 42, cx + cw / 2.0, cx + cw - 42]:
        c.line(rx, wy + 12, rx, wy + wh - 12)
    for ry in [wy + 38, wy + wh / 2.0, wy + wh - 38]:
        c.line(cx + 16, ry, cx + cw - 16, ry)
    box(c, cx + 22, wy + 54, cw - 44, 78, [
        "FAST-FILL CARBONATED",
        "DRY-MIX CONCRETE CORE (720)",
        "+ BRAIDED SLAG-BASALT",
        "REBAR GRID (730)"
    ], lw=0.9, font_size=7.8)

    # Right inner ceramic sheet 710b
    rx2 = cx + cw
    hatch_rect(c, rx2, wy, 40, wh, kind="weave", step=8)
    # Interlocking tongue-and-groove joint 740 on top right
    c.setFillColor(colors.white)
    c.setLineWidth(1.2)
    c.rect(rx2 + 40, wy + wh / 2.0 - 22, 16, 44, stroke=1, fill=1)
    lead_label(c, rx2 + 72, wy + wh / 2.0, rx2 + 56, wy + wh / 2.0, "740", "left")
    c.setFont("Helvetica", 7.2)
    c.drawString(rx2 + 64, wy + wh / 2.0 - 14, "INTERLOCK")
    c.drawString(rx2 + 64, wy + wh / 2.0 - 24, "JOINT")
    lead_label(c, rx2 + 72, wy + wh - 24, rx2 + 28, wy + wh - 24, "710", "left")

    c.setFillColor(colors.black)
    c.setFont("Helvetica", 8)
    c.drawCentredString((DRAW_L + DRAW_R) / 2.0, yA_top - hA + 12, "Rapid 5-10 Day Pre-Mold Field Assembly | Fireproof, Rustproof, 50-60 yr Life")

    # --- BOTTOM HALF: 700B Orbital / Lunar / Mars Regolith-Basalt & Graded-Z Vault ---
    yB_top = yA_top - hA - 18
    hB = yB_top - DRAW_B - 14
    c.setLineWidth(1.0)
    c.setDash(4, 3)
    c.setStrokeColor(colors.black)
    c.rect(DRAW_L + 10, DRAW_B + 14, DW - 20, hB, stroke=1, fill=0)
    c.setDash()
    c.setFillColor(colors.black)
    c.setFont("Helvetica-Bold", 9.2)
    c.drawString(DRAW_L + 18, yB_top - 16, "700B: ORBITAL COMPUTE / LUNAR / MARS REGOLITH-BASALT & GRADED-Z VAULT")

    # Concentric rectangular/vault cross-section
    vx = DRAW_L + 36
    vy = DRAW_B + 44
    vw = DW - 178
    vh = hB - 76

    # 750 Outer Local Lunar/Mars Regolith-Basalt Shell
    hatch_rect(c, vx, vy, vw, vh, kind="braid", step=10)
    lead_label(c, vx + vw + 18, vy + vh - 16, vx + vw - 8, vy + vh - 16, "750", "left")
    c.setFont("Helvetica", 7.3)
    c.drawString(vx + vw + 18, vy + vh - 28, "REGOLITH-BASALT")
    c.drawString(vx + vw + 18, vy + vh - 38, "OUTER SHELL")

    # 760 Tier M SiO2/SiC Thermal / Reentry Skin
    m1 = 24
    hatch_rect(c, vx + m1, vy + m1, vw - 2 * m1, vh - 2 * m1, kind="weave", step=9)
    lead_label(c, vx + vw + 18, vy + vh - 58, vx + vw - m1 - 6, vy + vh - 58, "760", "left")
    c.setFont("Helvetica", 7.3)
    c.drawString(vx + vw + 18, vy + vh - 70, "TIER M SiO2/SiC")
    c.drawString(vx + vw + 18, vy + vh - 80, "THERMAL SKIN")

    # 770 Tier P Graded-Z Radiation Vault
    m2 = 48
    hatch_rect(c, vx + m2, vy + m2, vw - 2 * m2, vh - 2 * m2, kind="cross", step=9)
    lead_label(c, vx + vw + 18, vy + vh - 102, vx + vw - m2 - 6, vy + vh - 102, "770", "left")
    c.setFont("Helvetica", 7.3)
    c.drawString(vx + vw + 18, vy + vh - 114, "TIER P GRADED-Z")
    c.drawString(vx + vw + 18, vy + vh - 124, "STORM VAULT")

    # 780 Protected Interior Habitat / Orbital Compute Core
    m3 = 72
    box(c, vx + m3, vy + m3, vw - 2 * m3, vh - 2 * m3, [
        "PROTECTED INTERIOR",
        "HABITAT / ORBITAL COMPUTE",
        "CORE (780)",
        "44-60% Mass Saved vs Al/Pb"
    ], lw=1.3, font_size=7.8)

    c.setFont("Helvetica", 8)
    c.drawCentredString((DRAW_L + DRAW_R) / 2.0, DRAW_B + 26, "In-Situ Basalt-Regolith Compatibility (Moon/Mars) + 10.7x Lower Bremsstrahlung Crew Protection")

def main():
    os.makedirs(os.path.dirname(OUT_PDF), exist_ok=True)
    c = canvas.Canvas(OUT_PDF, pagesize=letter)
    c.setTitle("MYSTERIUM-BUNDLE-09 Formal USPTO Drawings")
    for fn in [draw_fig1, draw_fig2, draw_fig3, draw_fig4, draw_fig5, draw_fig6, draw_fig7]:
        fn(c)
        c.showPage()
    c.save()
    print("Generated:", OUT_PDF)

if __name__ == "__main__":
    main()
