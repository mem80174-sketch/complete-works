#!/usr/bin/env python3
"""Generate USPTO-compliant black-and-white vector line drawings (6 sheets) for MYSTERIUM-BUNDLE-10.
Margins: top=72pt (2.54cm), left=72pt (2.54cm), right=45pt (1.59cm), bottom=36pt (1.27cm).
Strictly black-and-white vector lines, zero overlapping labels, 100% numeral match with spec.
"""
import math, os
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors

os.umask(0o077)
OUT_PDF = "/workspace/legal/bundle-10-tensor-ceramic-overflow-2026-12-27/03-DRAWINGS-BUNDLE-10.pdf"
W, H = letter  # 612 x 792 pt
ML, MR, MT, MB = 72, 45, 72, 36
DL, DR, DB, DT = ML, W - MR, MB + 30, H - MT - 18
DW = DR - DL  # 495 pt

def setup_sheet(c, sheet_num, total_sheets, fig_label):
    c.setStrokeColor(colors.black)
    c.setFillColor(colors.black)
    c.setLineWidth(1.0)
    c.setFont("Helvetica", 11)
    c.drawCentredString(W / 2.0, H - 46, f"Sheet {sheet_num} of {total_sheets}")
    c.setFont("Helvetica-Bold", 11.5)
    c.drawCentredString((DL + DR) / 2.0, MB + 8, fig_label)

def box(c, x, y, w, h, lines=None, num=None, dashed=False, lw=1.2, fs=8.5, bold_first=True, num_pos="tr"):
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
        lh = fs + 2.5
        th = len(lines) * lh
        sy = y + h / 2.0 + th / 2.0 - fs + 1.0
        for i, ln in enumerate(lines):
            c.setFont("Helvetica-Bold" if (bold_first and i == 0) else "Helvetica", fs)
            c.drawCentredString(x + w / 2.0, sy - i * lh, ln)
    if num is not None:
        c.setFont("Helvetica-Bold", 9)
        if num_pos == "tr":
            c.drawRightString(x + w - 4, y + h - 11, str(num))
        elif num_pos == "tl":
            c.drawString(x + 4, y + h - 11, str(num))
        elif num_pos == "br":
            c.drawRightString(x + w - 4, y + 4, str(num))
    c.restoreState()

def arrow(c, x1, y1, x2, y2, lw=1.1, dashed=False, head=6):
    c.saveState()
    c.setStrokeColor(colors.black)
    c.setFillColor(colors.black)
    c.setLineWidth(lw)
    if dashed:
        c.setDash(3, 3)
    c.line(x1, y1, x2, y2)
    c.setDash()
    ang = math.atan2(y2 - y1, x2 - x1)
    p = c.beginPath()
    p.moveTo(x2, y2)
    p.lineTo(x2 - head * math.cos(ang - 0.42), y2 - head * math.sin(ang - 0.42))
    p.lineTo(x2 - head * math.cos(ang + 0.42), y2 - head * math.sin(ang + 0.42))
    p.close()
    c.drawPath(p, stroke=0, fill=1)
    c.restoreState()

def leader(c, px, py, tx, ty, label, sublines=None, side="right"):
    """Draw a leader from (px,py) to (tx,ty), placing label cleanly outside the line."""
    c.saveState()
    c.setStrokeColor(colors.black)
    c.setFillColor(colors.black)
    c.setLineWidth(0.8)
    c.line(px, py, tx, ty)
    c.circle(px, py, 1.8, stroke=1, fill=1)
    c.setFont("Helvetica-Bold", 9)
    if side == "right":
        c.drawString(tx + 4, ty - 3, str(label))
        if sublines:
            c.setFont("Helvetica", 7.6)
            for idx, sl in enumerate(sublines):
                c.drawString(tx + 4, ty - 13 - idx * 9.5, sl)
    else:
        c.drawRightString(tx - 4, ty - 3, str(label))
        if sublines:
            c.setFont("Helvetica", 7.6)
            for idx, sl in enumerate(sublines):
                c.drawRightString(tx - 4, ty - 13 - idx * 9.5, sl)
    c.restoreState()

def draw_fig1(c):
    setup_sheet(c, 1, 18, "FIG. 1")
    box(c, DL + 4, DB + 12, DW - 8, DT - DB - 24, lines=None, num="100", dashed=True, lw=1.0, num_pos="tl")
    c.setFont("Helvetica-Bold", 9.5)
    c.drawCentredString((DL + DR)/2.0, DT - 28, "HOLDGATE + PER-LANE CARRY TENSOR MATH ENGINE")

    box(c, DL + 35, DT - 88, 425, 42, ["COMPATIBILITY-BRIDGING GPU FRONT-DOOR INTERFACE", "(Phased Migration Layer / Workload Dispatch)"], num="102")
    arrow(c, DL + 247, DT - 88, DL + 247, DT - 114)

    box(c, DL + 35, DT - 160, 425, 46, ["DYNAMIC BLOCK SCALE-DOWN GATE", "Scale tile inputs A, B into tight low-bit range (4-bit / 8-bit)"], num="104")

    box(c, DL + 358, DT - 252, 122, 62, ["RECIPROCAL-MULT", "& SIGNED-ADD", "GATE (1/x, -y)"], num="118", fs=7.8)
    arrow(c, DL + 419, DT - 160, DL + 419, DT - 190)

    lane_x = [DL + 22, DL + 132, DL + 242]
    box116_top = DB + 94
    for idx, lx in enumerate(lane_x):
        arrow(c, lx + 46, DT - 160, lx + 46, DT - 192)
        box(c, lx, DT - 260, 92, 68, ["FUSED MAC", f"LANE {idx+1}" if idx < 2 else "LANE N", "Fused (+, *)"], num="106" if idx == 0 else None, fs=7.8)
        arrow(c, lx + 46, DT - 260, lx + 46, DT - 288)
        box(c, lx, DT - 338, 92, 50, ["LOW-BIT", "ACCUMULATOR", "REGISTER"], num="108" if idx == 0 else None, fs=7.8)
        arrow(c, lx + 46, DT - 338, lx + 46, DT - 366)
        box(c, lx, DT - 424, 92, 58, ["PER-LANE T=1", "RESIDUAL-CARRY", "BUCKET"], num="110" if idx == 0 else None, fs=7.8)
        # Quantum feedback loop on right of each lane
        c.setLineWidth(0.9)
        c.line(lx + 92, DT - 395, lx + 101, DT - 395)
        c.line(lx + 101, DT - 395, lx + 101, DT - 313)
        arrow(c, lx + 101, DT - 313, lx + 92, DT - 313, lw=0.9, head=5)
        # Arrow all the way down to top of box 116
        arrow(c, lx + 46, DT - 424, lx + 46, box116_top)

    # Clean callout for 112 in open white space below Lane 1-2 gap
    leader(c, lane_x[0] + 101, DT - 395, lane_x[0] + 101, DT - 455, "112", ["T=1 Quantum", "Feedback Loop"], side="right")

    box(c, DL + 358, DT - 424, 122, 114, ["EARLY-EXIT", "HOLDGATE &", "DYNAMIC RESCALE", "BRANCH", "(d = 16, 32, 48)"], num="114", fs=7.8)
    arrow(c, lane_x[2] + 92, DT - 313, DL + 358, DT - 313)
    arrow(c, DL + 419, DT - 252, DL + 419, DT - 310)
    arrow(c, DL + 419, DT - 424, DL + 419, box116_top)

    box(c, DL + 22, DB + 28, 458, 66, [
        "END HOLDGATE EXACT FLUSH / GRID-FLUSH & DYNAMIC BOOST UNIT",
        "Flushes residual bucket (acc + bucket -> 0.000000 drift vs quant exact) & applies scale boost (sa * sb)"
    ], num="116", fs=8.3)

def draw_fig2(c):
    setup_sheet(c, 2, 18, "FIG. 2")
    c.setFont("Helvetica-Bold", 9.5)
    c.drawCentredString((DL + DR)/2.0, DT - 18, "EARLY-EXIT HOLDGATE RESCALING & CONSERVATION FLOW")

    box(c, DL + 35, DT - 80, 245, 42, ["INPUT MATRIX TILE BLOCK (A, B)", "FP16 / FP32 / BF16 Source Values"], num="200")
    arrow(c, DL + 157, DT - 80, DL + 157, DT - 104)

    box(c, DL + 35, DT - 148, 245, 44, ["BLOCK MAX-ABS SCALE EXTRACTOR", "Compute sa = max|A|, sb = max|B|"], num="202")
    arrow(c, DL + 157, DT - 148, DL + 157, DT - 172)

    box(c, DL + 35, DT - 220, 245, 48, ["SCALED LOW-BIT MAC STREAM", "Stream fused MACs at 4-bit or 8-bit width"], num="204")
    arrow(c, DL + 157, DT - 220, DL + 157, DT - 244)

    box(c, DL + 35, DT - 292, 245, 48, ["INTERMEDIATE REMAINDER EXTRACTOR", "rem = raw - quant(raw); bucket += rem"], num="206")
    arrow(c, DL + 157, DT - 292, DL + 157, DT - 316)

    box(c, DL + 35, DT - 372, 245, 56, ["THRESHOLD COMPARATOR (T = 1)", "If |bucket| >= T*step: release quantum", "to accumulator & subtract from bucket"], num="208")

    # Early-Exit Depth Trigger 210 to the right, cleanly feeding into 212
    box(c, DL + 315, DT - 340, 165, 86, ["EARLY-EXIT DEPTH", "TRIGGER", "Exit at d in {16, 32, 48}", "or Full Depth d = 64"], num="210", fs=8)
    arrow(c, DL + 280, DT - 344, DL + 345, DT - 344)
    c.setLineWidth(1.1)
    c.line(DL + 345, DT - 344, DL + 345, DT - 340)
    arrow(c, DL + 397, DT - 340, DL + 397, DT - 418)

    arrow(c, DL + 157, DT - 372, DL + 157, DT - 418)
    box(c, DL + 35, DT - 468, 445, 50, ["EXACT HOLDGATE RESIDUAL FLUSH (OR LOW-BIT GRID FLUSH)", "out_scaled = acc + bucket  (Exact Conservation: sum(out) = sum(exact_q))"], num="212")
    arrow(c, DL + 257, DT - 468, DL + 257, DT - 496)

    box(c, DL + 35, DT - 546, 445, 50, ["DYNAMIC SCALE-BOOST OUTPUT STAGE", "out = out_scaled * (sa * sb)  -> Restored Full Dynamic Range"], num="214")

    # Clean 18pt gap before 216
    box(c, DL + 35, DB + 16, 445, 48, ["OPTIONAL SECONDARY EMBODIMENTS (RETAINED FOR BREADTH)", "Pooled Cross-Lane Bucket | Rotating Collector Tray | 1->64x->1 Precision Pyramid"], num="216", dashed=True, fs=8)

def draw_fig3(c):
    setup_sheet(c, 3, 18, "FIG. 3")
    c.setFont("Helvetica-Bold", 9.5)
    c.drawCentredString((DL + DR)/2.0, DT - 18, "3D COMPUTE CUBE (X x Y x Z) & OPTICAL-SILICON-EDGE CO-DESIGN")

    ox, oy = DL + 125, DT - 270
    dx, dy = 160, 125
    zx, zy = 70, 54

    c.saveState()
    c.setDash(3, 3)
    c.setLineWidth(0.9)
    c.line(ox + zx, oy + zy, ox + zx + dx, oy + zy)
    c.line(ox + zx, oy + zy, ox + zx, oy + zy + dy)
    c.line(ox, oy, ox + zx, oy + zy)
    c.restoreState()

    c.setLineWidth(1.4)
    c.rect(ox, oy, dx, dy, stroke=1, fill=0)
    c.line(ox, oy + dy, ox + zx, oy + dy + zy)
    c.line(ox + dx, oy + dy, ox + dx + zx, oy + dy + zy)
    c.line(ox + zx, oy + dy + zy, ox + dx + zx, oy + dy + zy)
    c.line(ox + dx, oy, ox + dx + zx, oy + zy)
    c.line(ox + dx + zx, oy + zy, ox + dx + zx, oy + dy + zy)

    c.setLineWidth(0.6)
    for i in range(1, 4):
        c.line(ox + i * dx / 4.0, oy, ox + i * dx / 4.0, oy + dy)
        c.line(ox, oy + i * dy / 4.0, ox + dx, oy + i * dy / 4.0)
        c.line(ox + dx + i * zx / 4.0, oy + i * zy / 4.0, ox + dx + i * zx / 4.0, oy + dy + i * zy / 4.0)
        c.line(ox + i * dx / 4.0, oy + dy, ox + i * dx / 4.0 + zx, oy + dy + zy)

    arrow(c, ox, oy - 16, ox + dx, oy - 16, lw=1.1)
    c.setFont("Helvetica-Bold", 8.3)
    c.drawCentredString(ox + dx/2.0, oy - 29, "X-AXIS: PARALLEL STREAMING LANES (302)")

    arrow(c, ox - 18, oy, ox - 18, oy + dy, lw=1.1)
    c.saveState()
    c.translate(ox - 30, oy + dy/2.0)
    c.rotate(90)
    c.drawCentredString(0, 0, "Y-AXIS: FUSED TOLLS (304)")
    c.restoreState()

    arrow(c, ox + dx + 14, oy - 6, ox + dx + zx + 14, oy + zy - 6, lw=1.1)
    c.drawString(ox + dx + 36, oy + 4, "Z-AXIS: PRECISION /")
    c.drawString(ox + dx + 36, oy - 7, "WAVELENGTH (306)")

    leader(c, ox + zx + 20, oy + dy + zy, DL + 86, DT - 62, "300", ["3D Cube", "(16x16x10 /", "14x14x14)"], side="left")
    leader(c, ox + dx + zx/2.0, oy + dy + zy/2.0, DR - 95, DT - 74, "308", ["Distributed Z-Layer", "Cooling Channels"], side="right")

    c.setLineWidth(0.9)
    c.setDash(4, 3)
    c.line(DL + 10, DT - 325, DR - 10, DT - 325)
    c.setDash()
    c.setFont("Helvetica-Bold", 9)
    c.drawCentredString((DL + DR)/2.0, DT - 344, "HYBRID OPTICAL-CRYSTAL + BONDED-SILICON-EDGE CO-DESIGN")

    box(c, DL + 24, DT - 460, 195, 96, ["OPTICAL-CRYSTAL", "CORE ARRAY", "Multi-Wavelength Linear", "Matrix-Vector Routing", "(Prism Reflective Coatings)"], num="310", fs=8)
    arrow(c, DL + 219, DT - 412, DL + 275, DT - 412, lw=1.3)
    c.setFont("Helvetica", 7.5)
    c.drawCentredString(DL + 247, DT - 404, "O-E-O Edge")
    c.drawCentredString(DL + 247, DT - 425, "(22-65 ps)")

    box(c, DL + 275, DT - 460, 196, 96, ["BONDED-SILICON-EDGE", "HOLDGATE & T=1 CARRY", "REGISTER STRIP", "Exact Flush & Scale Boost", "(15-28 ps Silicon Flush)"], num="312", fs=8)

    box314_top = DB + 100
    arrow(c, DL + 373, DT - 460, DL + 373, box314_top)
    arrow(c, DL + 121, DT - 460, DL + 121, box314_top)

    box(c, DL + 24, DB + 32, 447, 68, [
        "DETERMINISTIC HARDWARE-ROUTED IDENTITY & LOW-HEAT SWITCHING FABRIC",
        "Color-Binning / Deterministic Lane Addressing + Distributed Cooling Manifold Tie-In"
    ], num="314", fs=8.5)

def draw_fig4(c):
    setup_sheet(c, 4, 18, "FIG. 4")
    c.setFont("Helvetica-Bold", 9.5)
    c.drawCentredString((DL + DR)/2.0, DT - 18, "CERAMIC-HEX (r = 10 mm) TUBE-FOAM SANDWICH PANEL (CROSS-SECTION)")
    box(c, DL + 6, DB + 24, DW - 12, DT - DB - 54, lines=None, num="400", dashed=True, lw=0.9, num_pos="tl")

    x0, w = DL + 30, 290
    lx_end = x0 + w + 28  # clean right column starts at x0 + w + 32

    y1, h1 = DT - 115, 36
    tile_w = 50
    gap = 7
    cur_x = x0
    while cur_x + tile_w <= x0 + w + 2:
        c.setLineWidth(1.3)
        c.setFillColor(colors.white)
        c.rect(cur_x, y1, tile_w, h1, stroke=1, fill=1)
        c.setLineWidth(0.5)
        for hx in range(int(cur_x) + 8, int(cur_x + tile_w), 10):
            c.line(hx, y1, hx - 6, y1 + h1)
        if cur_x + tile_w + gap <= x0 + w:
            c.setLineWidth(0.8)
            c.rect(cur_x + tile_w, y1 + 4, gap, h1 - 8, stroke=1, fill=0)
        cur_x += tile_w + gap
    leader(c, x0 + w - 25, y1 + h1 - 10, lx_end, y1 + 30, "402", ["10mm-Radius Hex", "Ceramic Tiles (3-4mm)"], side="right")
    leader(c, x0 + 3 * (tile_w + gap) - gap/2.0, y1 + 10, lx_end, y1 - 8, "404", ["Flexible Seam Matrix"], side="right")

    y2, h2 = y1 - 52, 22
    box(c, x0, y2, w, h2, ["PRE-MOUNTED FLEXIBLE BRAIDED CARRIER SHEET"], fs=7.5)
    leader(c, x0 + w, y2 + h2/2.0, lx_end, y2 + h2/2.0, "406", ["Braided Carrier Sheet"], side="right")

    y3, h3 = y2 - 135, 116
    c.setLineWidth(1.2)
    c.rect(x0, y3, w, h3, stroke=1, fill=0)
    r_tube = 14
    for row_i, cy in enumerate([y3 + 27, y3 + 58, y3 + 89]):
        offset = 15 if row_i % 2 == 1 else 0
        cx = x0 + 20 + offset
        while cx + r_tube < x0 + w - 6:
            c.setLineWidth(1.0)
            c.circle(cx, cy, r_tube, stroke=1, fill=0)
            c.setLineWidth(0.5)
            c.circle(cx, cy, r_tube - 3.2, stroke=1, fill=0)
            cx += 33
    c.setLineWidth(0.6)
    for fx in range(int(x0) + 10, int(x0 + w) - 10, 22):
        for fy in [y3 + 8, y3 + 42, y3 + 74, y3 + 108]:
            c.circle(fx, fy, 1.0, stroke=1, fill=1)
    leader(c, x0 + w - 34, y3 + 89, lx_end, y3 + 94, "408", ["Roll-Packed Braided", "Basalt/SiO2 Tubes"], side="right")
    leader(c, x0 + w - 18, y3 + 42, lx_end, y3 + 38, "410", ["Closed-Cell Buoyancy", "Foam & Resin Fill"], side="right")

    y4, h4 = y3 - 42, 22
    box(c, x0, y4, w, h4, ["GALVANIC-ISOLATION RESIN / BASALT BARRIER LAYER"], fs=7.5)
    leader(c, x0 + w, y4 + h4/2.0, lx_end, y4 + h4/2.0, "412", ["Galvanic Barrier"], side="right")

    y5, h5 = y4 - 58, 38
    box(c, x0, y5, w, h5, ["THIN DUCTILE BACKING SHEET", "1.0-1.5mm A36 | 1.5-2.0mm 5083 Al | 4mm E-Glass/VE"], fs=7.4)
    leader(c, x0 + w, y5 + h5/2.0, lx_end, y5 + h5/2.0, "414", ["Ductile Backing", "(Steel / Marine Al)"], side="right")

    y6, h6 = DB + 42, 46
    box(c, x0 + 45, y6, 200, h6, ["OPTIONAL DIAGNOSTIC /", "IDENTITY TIE-IN MODULE", "(GEM / HyperID Sensor Bus)"], num="416", dashed=True, fs=7.6)
    arrow(c, x0 + 145, y6 + h6, x0 + 145, y5, dashed=True)

def draw_hex(c, cx, cy, r):
    p = c.beginPath()
    for i in range(6):
        ang = math.radians(60 * i + 30)
        px = cx + r * math.cos(ang)
        py = cy + r * math.sin(ang)
        if i == 0: p.moveTo(px, py)
        else: p.lineTo(px, py)
    p.close()
    c.drawPath(p, stroke=1, fill=0)

def draw_fig5(c):
    setup_sheet(c, 5, 18, "FIG. 5")
    c.setFont("Helvetica-Bold", 9.5)
    c.drawCentredString((DL + DR)/2.0, DT - 18, "CURVED HULL / ENCLOSURE BENDING KINEMATICS & HEX PLAN VIEW")

    box(c, DL + 18, DT - 275, 459, 235, lines=None, num="500", lw=1.0, num_pos="tl")
    c.setFont("Helvetica-Bold", 8.5)
    c.drawCentredString((DL + DR)/2.0, DT - 58, "PLAN VIEW: PRE-MOUNTED 10 mm-RADIUS HEX CERAMIC CARRIER SHEET")

    r = 20
    dx = r * math.sqrt(3) + 4.5
    dy = 1.5 * r + 4.0
    c.setLineWidth(1.1)
    for row in range(4):
        for col in range(6):
            cx = DL + 118 + col * dx + (dx / 2.0 if row % 2 else 0)
            cy = DT - 105 - row * dy
            if cx + r < DR - 90 and cy - r > DT - 265:
                draw_hex(c, cx, cy, r)

    leader(c, DL + 118, DT - 105, DL + 86, DT - 140, "502", ["20 mm Width", "(r = 10 mm)"], side="left")
    leader(c, DL + 118 + 4 * dx + dx/2.0, DT - 105, DR - 102, DT - 118, "504", ["1.5 mm Compliant", "Elastomeric Seam"], side="right")

    c.setFont("Helvetica-Bold", 8.5)
    c.drawCentredString((DL + DR)/2.0, DT - 300, "CURVED SECTION BENDING KINEMATICS (R_min = 1.29 - 1.83 m)")

    cx_arc, cy_arc = (DL + DR) / 2.0, DB + 55
    R_in, R_mid, R_out = 155, 195, 215
    c.setLineWidth(1.3)
    for rad in [R_in, R_mid]:
        p = c.beginPath()
        for deg in range(50, 131, 2):
            a = math.radians(deg)
            x, y = cx_arc + rad * math.cos(a), cy_arc + rad * math.sin(a)
            if deg == 50: p.moveTo(x, y)
            else: p.lineTo(x, y)
        c.drawPath(p, stroke=1, fill=0)

    for seg in range(7):
        a1 = math.radians(52 + seg * 11.2)
        a2 = math.radians(52 + seg * 11.2 + 9.2)
        p = c.beginPath()
        p.moveTo(cx_arc + R_mid * math.cos(a1), cy_arc + R_mid * math.sin(a1))
        p.lineTo(cx_arc + R_out * math.cos(a1), cy_arc + R_out * math.sin(a1))
        p.lineTo(cx_arc + R_out * math.cos(a2), cy_arc + R_out * math.sin(a2))
        p.lineTo(cx_arc + R_mid * math.cos(a2), cy_arc + R_mid * math.sin(a2))
        p.close()
        c.drawPath(p, stroke=1, fill=0)

    c.setLineWidth(0.9)
    c.setDash(3, 3)
    c.line(cx_arc, cy_arc, cx_arc, cy_arc + R_in)
    c.setDash()
    c.setFont("Helvetica-Bold", 8.2)
    c.drawString(cx_arc + 6, cy_arc + 72, "R_min (Curved Hull / Enclosure)")

    leader(c, cx_arc - 72, cy_arc + 185, DL + 90, DT - 348, "506", ["Curved Panel", "Cross-Section"], side="left")
    leader(c, cx_arc + 32, cy_arc + 208, DR - 100, DT - 338, "508", ["Seam Articulation", "(Zero Tile Fracture)"], side="right")

    arrow(c, cx_arc, cy_arc + R_out + 38, cx_arc, cy_arc + R_out + 4, lw=1.4)
    c.setFont("Helvetica-Bold", 8)
    c.drawCentredString(cx_arc, cy_arc + R_out + 44, "POINT-HIT LOAD")
    leader(c, cx_arc + 55, cy_arc + 145, DR - 95, DB + 125, "510", ["Ductile Backing", "Load Spreading"], side="right")

    box(c, DL + 18, DB + 18, 459, 40, ["CIVILIAN DEPLOYMENT ENVELOPE (BUOYANT: 646 - 874 kg/m^3)", "Curved Marine Hulls | EV Battery Pans | Fire/Impact-Resistant Compute Enclosures"], num="512", fs=8)

def draw_fig6(c):
    setup_sheet(c, 6, 18, "FIG. 6")
    c.setFont("Helvetica-Bold", 9.5)
    c.drawCentredString((DL + DR)/2.0, DT - 18, "POWER-GATED CONGESTION-TRIGGERED OVERFLOW LANE (INTEGRATED)")
    box(c, DL + 6, DB + 22, DW - 12, DT - DB - 52, lines=None, num="600", dashed=True, lw=0.9, num_pos="tl")

    box(c, DL + 38, DT - 115, 437, 56, [
        "INPUT QUEUE BUFFER & HOLDGATE CONGESTION MONITOR",
        "Tracks real-time queue depth Q against hysteresis watermarks"
    ], num="604", fs=8.5)

    box(c, DL + 325, DT - 218, 150, 72, ["HYSTERESIS", "WATERMARK CTRL", "Q >= HI_WM -> WAKE", "Q <= LO_WM -> SLEEP"], num="606", fs=8)
    arrow(c, DL + 400, DT - 115, DL + 400, DT - 146)

    box(c, DL + 325, DT - 310, 150, 62, ["POWER-GATING", "SUPPLY SWITCH", "(Zero Idle Leakage", "When OFF)"], num="608", fs=8)
    arrow(c, DL + 400, DT - 218, DL + 400, DT - 248)

    box(c, DL + 38, DT - 208, 255, 52, ["CONGESTION DIVERTER GATE", "Routes burst overflow to shoulder lanes during jams"], num="612", fs=8)
    arrow(c, DL + 165, DT - 115, DL + 165, DT - 156)
    arrow(c, DL + 325, DT - 182, DL + 293, DT - 182, dashed=True)

    box(c, DL + 38, DT - 438, 130, 185, [
        "ALWAYS-ACTIVE",
        "PRIMARY STRAIGHT",
        "TENSOR LANES",
        "(Base Lanes 1..M)",
        "",
        "Nominal Traffic",
        "100% Duty"
    ], num="602", fs=8)
    arrow(c, DL + 103, DT - 208, DL + 103, DT - 253)

    c.setLineWidth(1.3)
    p = c.beginPath()
    p.moveTo(DL + 190, DT - 253)
    p.lineTo(DL + 265, DT - 253)
    p.lineTo(DL + 296, DT - 305)
    p.lineTo(DL + 296, DT - 390)
    p.lineTo(DL + 265, DT - 438)
    p.lineTo(DL + 190, DT - 438)
    p.close()
    c.setFillColor(colors.white)
    c.drawPath(p, stroke=1, fill=1)
    c.setFillColor(colors.black)
    c.setFont("Helvetica-Bold", 9)
    c.drawString(DL + 196, DT - 266, "610")
    c.setFont("Helvetica-Bold", 8)
    c.drawCentredString(DL + 240, DT - 305, "SEGMENTED")
    c.drawCentredString(DL + 240, DT - 317, "OUTWARD-WIDENING")
    c.drawCentredString(DL + 240, DT - 329, "OVERFLOW")
    c.drawCentredString(DL + 240, DT - 341, "SHOULDER LANES")
    c.setFont("Helvetica", 7.6)
    c.drawCentredString(DL + 240, DT - 360, "(Power-Gated OFF")
    c.drawCentredString(DL + 240, DT - 371, "Except in Jams)")

    arrow(c, DL + 228, DT - 208, DL + 228, DT - 253, dashed=True)
    arrow(c, DL + 325, DT - 280, DL + 285, DT - 280, lw=1.2)
    c.setFont("Helvetica", 7.3)
    c.drawCentredString(DL + 306, DT - 273, "VDD")

    box614_top = DB + 108
    arrow(c, DL + 103, DT - 438, DL + 103, box614_top)
    arrow(c, DL + 228, DT - 438, DL + 228, box614_top, dashed=True)

    box(c, DL + 38, DB + 40, 437, 68, [
        "COMBINED DRAIN OUTPUT TO HOLDGATE FLUSH & BOOST UNIT",
        "0 Dropped Ops Across Worst/Middle/Best Bursts | 11.49% - 27.34% Static Power Saved vs Wide"
    ], num="614", fs=8.3)


def draw_fig7(c):
    setup_sheet(c, 7, 18, "FIG. 7")
    c.setFont("Helvetica-Bold", 9.3)
    c.drawCentredString((DL + DR)/2.0, DT - 18, "SANDWICHED HETEROGENEOUS LANE TRIAD, IN-ROAD SENSOR & INVERSE PATH BALANCING")
    box(c, DL + 6, DB + 22, DW - 12, DT - DB - 52, lines=None, num="700", dashed=True, lw=0.9, num_pos="tl")

    # Input stream
    box(c, DL + 36, DT - 94, 440, 44, [
        "MIXED-SCALE INPUT OPERAND STREAM",
        "Fast Small (1x/2x) | Sub-1 Fractional (< 1, AI Weights/Gradients) | Wide-Bit (512b / 1024b+)"
    ], num="702", fs=8.0)

    # In-Road Inline Sensor + Whole-Lane Switch Fabric (side-by-side)
    box(c, DL + 36, DT - 166, 212, 52, [
        "IN-ROAD INLINE MAGNITUDE /",
        "LEADING-ZERO SENSOR",
        "(Embedded in Wire - Zero Booth Stall)"
    ], num="704", fs=7.8)
    box(c, DL + 264, DT - 166, 212, 52, [
        "WHOLE-LANE DYNAMIC",
        "MODE-SWITCH FABRIC",
        "(1-Cycle Flip: Fast / Sub-1 / Wide)"
    ], num="706", fs=7.8)
    arrow(c, DL + 142, DT - 94, DL + 142, DT - 114)
    arrow(c, DL + 370, DT - 94, DL + 370, DT - 114)
    arrow(c, DL + 248, DT - 140, DL + 264, DT - 140)

    # Y-Split Router + Split-Side HoldGate
    box(c, DL + 36, DT - 234, 286, 48, [
        "LIGHTWEIGHT Y-SPLIT LANE FILTER & ROUTER",
        "Steers Operands to Adjacent Triad Lane (Max 1 Lateral Hop)"
    ], num="708", fs=7.9)
    box(c, DL + 338, DT - 234, 138, 48, [
        "SPLIT-SIDE HOLDGATE",
        "Residual Carry & Scale",
        "Capture at Y-Split"
    ], num="710", fs=7.6)
    arrow(c, DL + 179, DT - 166, DL + 179, DT - 186)
    arrow(c, DL + 370, DT - 166, DL + 370, DT - 186)
    arrow(c, DL + 322, DT - 210, DL + 338, DT - 210)

    # Sandwiched Triad showing Inverse Path Lengths visually!
    # Left: Fast 1x/2x (LONGER routing path, taller serpentine/path box)
    # Center: Sub-1 Fractional (< 1, SANDWICHED, mid path, shift/add/mul only)
    # Right: Wide 512b/1024b+ (SHORTEST routing path, compact direct box)
    y_triad_top = DT - 260
    # Fast 1x/2x lane (longest path: height 210)
    box(c, DL + 36, y_triad_top - 210, 126, 210, [
        "FAST SMALL LANE",
        "(1x / 2x Narrow)",
        "",
        "LONGER PHYSICAL",
        "ROUTING PATH",
        "(L = 9.0 mm)",
        "",
        "Low Capacitance",
        "Aligns Arrival Skew"
    ], num="712", fs=7.6)

    # Sub-1 Fractional lane (sandwiched center: height 175)
    box(c, DL + 192, y_triad_top - 175, 130, 175, [
        "SUB-1 FRACTIONAL",
        "LANE (< 1, Q1.15/23)",
        "",
        "SANDWICHED",
        "(1-Hop to Fast & Wide)",
        "MID PATH (7.5 mm)",
        "",
        "Shift/Add/Mul ONLY",
        "(Zero HW Dividers)"
    ], num="714", fs=7.5)

    # Wide-Bit 512b/1024b+ lane (SHORTEST path: height 115)
    box(c, DL + 352, y_triad_top - 115, 124, 115, [
        "WIDE-BIT LANE",
        "(512b / 1024b+)",
        "",
        "SHORTEST PATH",
        "(L = 2.0 - 3.5 mm)",
        "-80% Wide Wire Energy"
    ], num="716", fs=7.5)

    # Arrows from Y-split into the 3 triad lanes
    arrow(c, DL + 99, DT - 234, DL + 99, y_triad_top)
    arrow(c, DL + 257, DT - 234, DL + 257, y_triad_top)
    arrow(c, DL + 414, DT - 234, DL + 414, y_triad_top)

    # Bidirectional 1-hop lateral arrows between Sub-1 and Fast / Wide (30pt gaps)
    arrow(c, DL + 192, y_triad_top - 60, DL + 162, y_triad_top - 60, head=5)
    arrow(c, DL + 162, y_triad_top - 78, DL + 192, y_triad_top - 78, head=5)
    arrow(c, DL + 322, y_triad_top - 60, DL + 352, y_triad_top - 60, head=5)
    arrow(c, DL + 352, y_triad_top - 78, DL + 322, y_triad_top - 78, head=5)
    c.setFont("Helvetica-Bold", 6.5)
    c.drawCentredString(DL + 177, y_triad_top - 52, "1-HOP")
    c.drawCentredString(DL + 337, y_triad_top - 52, "1-HOP")

    # Arrows down to Doubled Merge HoldGate (wide arrow offset left so note sits cleanly beside it)
    merge_top = DB + 104
    arrow(c, DL + 99, y_triad_top - 210, DL + 99, merge_top)
    arrow(c, DL + 257, y_triad_top - 175, DL + 257, merge_top)
    arrow(c, DL + 372, y_triad_top - 115, DL + 372, merge_top, dashed=True)

    # Clean non-overlapping note beside dashed arrow under Wide lane
    c.setFont("Helvetica", 7.3)
    c.drawString(DL + 382, y_triad_top - 140, "Short direct bus")
    c.drawString(DL + 382, y_triad_top - 151, "minimizes RC delay")
    c.drawString(DL + 382, y_triad_top - 162, "& switching pJ")

    # Doubled Merge-Side HoldGate Reconciler
    box(c, DL + 36, DB + 36, 440, 68, [
        "DOUBLED MERGE-SIDE HOLDGATE RECONCILER & EXACT FLUSH OUTPUT",
        "Reconciles Split + Merge Residuals | 0.000000 Flushed Sum Drift | 16.16 ps Arrival Skew (-94.2%)",
        "Standalone Deployable OR Integrable with Parts I-III & 64/205,094"
    ], num="718", fs=7.8)

def draw_fig8(c):
    setup_sheet(c, 8, 18, "FIG. 8")
    c.setFont("Helvetica-Bold", 9.3)
    c.drawCentredString((DL + DR)/2.0, DT - 18, "COLLATZ-GUIDED CHUNKED PREFIX TABLE SCALE-FOLDER & EXACT RECOVERY PIPELINE")
    box(c, DL + 6, DB + 22, DW - 12, DT - DB - 52, lines=None, num="800", dashed=True, lw=0.9, num_pos="tl")

    # Input wide/sub-1 word
    box(c, DL + 36, DT - 96, 440, 46, [
        "WIDE-BIT (512b / 1024b+) OR SHIFT-BOOSTED SUB-1 INPUT WORD",
        "Sub-1 Fractions Boosted via Left-Shift (<< k, Zero Hardware Division)"
    ], num="802", fs=8.0)

    # Chunk Splitter
    box(c, DL + 36, DT - 168, 200, 50, [
        "CHUNK SPLITTER",
        "n = q * 2^k + r",
        "(k = 8-bit or 16-bit LSB Chunk)"
    ], num="804", fs=7.9)
    arrow(c, DL + 136, DT - 96, DL + 136, DT - 118)

    # Chunked Prefix Lookup Table SRAM
    box(c, DL + 266, DT - 168, 210, 50, [
        "CHUNKED PREFIX LUT SRAM",
        "8-bit: 256 Entries (~1.5 KB)",
        "16-bit: 65,536 Entries (~384 KB)"
    ], num="806", fs=7.9)
    arrow(c, DL + 236, DT - 143, DL + 266, DT - 143)
    c.setFont("Helvetica", 7.2)
    c.drawCentredString(DL + 251, DT - 135, "r")

    # Shift-Add / Multiply-Only Affine Fold Engine
    box(c, DL + 36, DT - 258, 440, 62, [
        "SHIFT-ADD / MULTIPLY-ONLY COLLATZ AFFINE FOLD ENGINE",
        "Executes k Compressed Steps per Lookup: T^k(n) = (3^c_odd * q) + b_r",
        "Folds 512b -> <=64b Regime in ~127 Chunks (16-bit LUT) | Zero Dividers"
    ], num="808", fs=8.0)
    arrow(c, DL + 136, DT - 168, DL + 136, DT - 196)
    arrow(c, DL + 371, DT - 168, DL + 371, DT - 196)
    c.setFont("Helvetica", 7.2)
    c.drawString(DL + 141, DT - 185, "q")
    c.drawString(DL + 376, DT - 185, "(c_odd, b_r, trace)")

    # Side-by-side lossless recovery channels: Parity Trace Buffer & HoldGate Side-Channel
    box(c, DL + 36, DT - 348, 210, 62, [
        "COMPACT 1-BIT-PER-STEP",
        "PARITY / BRANCH TRACE BUFFER",
        "0 = Even (n>>1) | 1 = Odd ((3n+1)>>1)",
        "Eliminates Many-to-One Lossiness"
    ], num="810", fs=7.6)

    box(c, DL + 266, DT - 348, 210, 62, [
        "HOLDGATE RESIDUAL & EXACT",
        "VALUE SIDE-CHANNEL",
        "Preserves Sub-1 Rounding Leftovers",
        "& Exact Scale-Jump Context"
    ], num="812", fs=7.6)

    arrow(c, DL + 141, DT - 258, DL + 141, DT - 286)
    arrow(c, DL + 371, DT - 258, DL + 371, DT - 286)

    # Exact Bidirectional Unfold / Inverse Reconstructor
    box(c, DL + 36, DT - 442, 440, 64, [
        "EXACT BIDIRECTIONAL UNFOLD / INVERSE RECONSTRUCTOR",
        "Replays Parity Trace in Reverse: bit 0 -> (n << 1) | bit 1 -> ((2n - 1) / 3 exact)",
        "Verified 0.000000 Error on 73/73 Integers (up to 1024b) & 200/200 Sub-1 Fractions"
    ], num="814", fs=7.9)
    arrow(c, DL + 141, DT - 348, DL + 141, DT - 378)
    arrow(c, DL + 371, DT - 348, DL + 371, DT - 378)

    # Multi-Option Tier C / M / P Deployment Envelope
    box(c, DL + 36, DB + 36, 440, 74, [
        "MULTI-OPTION CIVILIAN TIER C / TIER M / TIER P DEPLOYMENT ENVELOPE",
        "Tier C (Commercial): 8-bit LUT (256-entry) | Edge/GPU Triad (512b) | Fixed-Ratio Inverse Paths",
        "Tier M (Industrial/Mid): 16-bit LUT (65k-entry) | 1024b+ Triad | In-Road Sensor + Overflow Shoulder",
        "Tier P (Private/Top-End): Multi-Bank Chained LUT + 3D Cube Integration + Optical-Edge HoldGate"
    ], num="816", fs=7.5)
    arrow(c, DL + 256, DT - 442, DL + 256, DB + 110)


def draw_fig9(c):
    setup_sheet(c, 9, 18, "FIG. 9")
    c.setFont("Helvetica-Bold", 9.3)
    c.drawCentredString((DL + DR)/2.0, DT - 18, "EVERY-LANE INTERLEAVED SUB-1 ROUNDING FABRIC & PRIME-STRIDE CLUSTER PACKING")
    box(c, DL + 6, DB + 22, DW - 12, DT - DB - 52, lines=None, num="900", dashed=True, lw=0.9, num_pos="tl")

    # Row of lanes: F S W S F S W S  (sub-1 after every primary)
    labels = [("F", "FAST", "1x/2x"), ("S", "SUB-1", "ROUND"), ("W", "WIDE", "512b+"), ("S", "SUB-1", "ROUND"),
              ("F", "FAST", "1x/2x"), ("S", "SUB-1", "ROUND"), ("W", "WIDE", "512b+"), ("S", "SUB-1", "ROUND")]
    x0 = DL + 30
    lw_ = 50
    gap = 6
    top = DT - 120
    bh = 120
    centers = []
    for i, (k, a, b) in enumerate(labels):
        x = x0 + i * (lw_ + gap)
        dashed = (k == "S")
        box(c, x, top - bh, lw_, bh, [a, b, "", "Y-SPLIT" if k == "S" else "LANE"], dashed=dashed, fs=7.2)
        centers.append(x + lw_ / 2.0)
    c.setFont("Helvetica-Bold", 9)
    c.drawString(DL + 12, top + 8, "902")
    c.setFont("Helvetica", 7.6)
    c.drawCentredString((DL + DR) / 2.0, top + 8, "EVERY-LANE INTERLEAVED LAYOUT:  ... | [LANE] | [SUB-1 Y-SPLIT] | [LANE] | [SUB-1 Y-SPLIT] | ...")

    # Y-split markers between lanes: small arrows from each primary to adjacent sub-1
    ay = top - bh - 16
    for i, (k, _, _) in enumerate(labels):
        if k != "S":
            for j in (i - 1, i + 1):
                if 0 <= j < len(labels) and labels[j][0] == "S":
                    arrow(c, centers[i], ay, centers[j], ay, head=4, lw=0.9)
    c.setFont("Helvetica-Bold", 9)
    c.drawString(DL + 12, ay - 20, "904")
    c.setFont("Helvetica", 7.4)
    c.drawCentredString((DL + DR) / 2.0, ay - 20, "Y-SPLIT ROUTING OF SUB-1 OPERANDS AND ROUNDING LEFTOVERS TO ADJACENT SUB-1 LANE")

    # Comparison note
    box(c, DL + 30, ay - 92, 435, 48, [
        "TRIAD OPTION (FIG. 7): [FAST] | [SUB-1] | [WIDE]  - 1 SUB-1 PER 2 PRIMARY LANES",
        "EVERY-LANE OPTION (902): 1 SUB-1 PER PRIMARY LANE (+33% LANES, LOWER SUB-1 QUEUE WAIT)",
        "SELECTABLE PER TIER; BOTH KEEP HOLDGATE EXACT RELEASE"
    ], num="906", fs=7.5)

    # Pipeline: Collatz compress -> cluster pack -> prime-stride banks -> HoldGate exact release
    py = ay - 176
    box(c, DL + 30, py, 100, 60, ["COLLATZ", "COMPRESS", "(CHUNKED", "PREFIX LUT)"], num="908", fs=7.4)
    box(c, DL + 146, py, 100, 60, ["CLUSTER", "PACKER", "(GROUPS FOLDED", "WORDS + TRACE)"], num="910", fs=7.4)
    box(c, DL + 262, py, 104, 60, ["PRIME-STRIDE", "BANK ARRAY", "(17 / 31 / 61", "BANKS)"], num="912", fs=7.4)
    box(c, DL + 382, py, 84, 60, ["HOLDGATE", "EXACT", "RELEASE", "(0 ERROR)"], num="914", fs=7.4)
    arrow(c, DL + 130, py + 30, DL + 146, py + 30)
    arrow(c, DL + 246, py + 30, DL + 262, py + 30)
    arrow(c, DL + 366, py + 30, DL + 382, py + 30)

    # Alignment / scheduling options
    oy = py - 104
    box(c, DL + 30, oy, 210, 70, [
        "MULTIPLE-OF-4 ALIGNMENT",
        "(MOBIUS mu = 0 SUBSET)",
        "Optional <<2 pre-pad or round-up;",
        "pad bits stored for exact undo"
    ], num="916", fs=7.4)
    box(c, DL + 256, oy, 210, 70, [
        "CHUNK WINDOW SCHEDULER",
        "Fixed 8/16-bit (default) or",
        "Fibonacci 8/13/21 windows",
        "(optional; table-size tradeoff)"
    ], num="918", fs=7.4)
    # 916 -> 908 elbow (left margin, no crossing)
    c.setDash(3, 3); c.setLineWidth(0.9)
    c.line(DL + 30, oy + 35, DL + 18, oy + 35)
    c.line(DL + 18, oy + 35, DL + 18, py + 30)
    c.setDash()
    arrow(c, DL + 18, py + 30, DL + 30, py + 30, dashed=True, lw=0.9)
    # 918 -> 910 elbow through the gap between 916 and 918
    c.setDash(3, 3)
    c.line(DL + 256, oy + 35, DL + 248, oy + 35)
    c.line(DL + 248, oy + 35, DL + 248, py - 14)
    c.line(DL + 248, py - 14, DL + 196, py - 14)
    c.setDash()
    arrow(c, DL + 196, py - 14, DL + 196, py, dashed=True, lw=0.9)

    box(c, DL + 30, DB + 36, 436, 56, [
        "STANDALONE PART IV OR INTEGRATED WITH PARTS I-III AND 64/205,094",
        "Tier C / Tier M / Tier P options select triad or every-lane layout,",
        "power-of-2 or prime bank counts, and fixed or Fibonacci chunk windows"
    ], num="920", fs=7.6)
    c.setLineWidth(1.1)
    c.line(DL + 466, py + 30, DL + 480, py + 30)
    c.line(DL + 480, py + 30, DL + 480, DB + 64)
    arrow(c, DL + 480, DB + 64, DL + 466, DB + 64)


def draw_fig10(c):
    setup_sheet(c, 10, 18, "FIG. 10")
    c.setFont("Helvetica-Bold", 9.2)
    c.drawCentredString((DL + DR)/2.0, DT - 18, "3D CONICAL SPREAD-ENTRY, SCALED 3D INTERSECTING-X HUB & W-OVERLAY")
    box(c, DL + 6, DB + 22, DW - 12, DT - DB - 52, lines=None, num="1000", dashed=True, lw=0.9, num_pos="tl")

    box(c, DL + 110, DT - 78, 275, 38, [
        "LOGICAL SOFTWARE FRONT DOOR",
        "(Universal Chip Translator Entry)"
    ], num="1002", fs=8.0)

    c.setLineWidth(1.3)
    p = c.beginPath()
    p.moveTo(DL + 185, DT - 78)
    p.lineTo(DL + 310, DT - 78)
    p.lineTo(DL + 448, DT - 154)
    p.lineTo(DL + 48, DT - 154)
    p.close()
    c.drawPath(p, stroke=1, fill=0)
    c.setFont("Helvetica-Bold", 7.6)
    c.drawCentredString((DL + DR)/2.0, DT - 130, "OUTWARD-AND-FORWARD 3D CONICAL SPREAD-ENTRY")
    c.setFont("Helvetica", 7.2)
    c.drawCentredString((DL + DR)/2.0, DT - 143, "Replaces Flat 90-deg T-Bus | Balanced Radial Entry into 3D Clusters")
    leader(c, DL + 402, DT - 124, DR - 56, DT - 104, "1004", ["3D Cone", "Spread"], side="right")

    cx, cy = (DL + DR)/2.0, DT - 236
    box(c, cx - 105, cy - 38, 210, 76, [
        "LEVEL-1 3D INTERSECTING-X HUB",
        "Flat 45-deg X + Upright 90-deg X",
        "8 Top Spokes (Cut from 128)",
        "2-Plane (8-Dir) / 3-Plane (12-Dir)"
    ], num="1006", fs=7.3)
    c.setLineWidth(1.1)
    c.line(DL + 55, cy - 26, DL + 115, cy + 26)
    c.line(DL + 55, cy + 26, DL + 115, cy - 26)
    c.setDash(3, 2)
    c.line(DL + 85, cy - 34, DL + 85, cy + 34)
    c.line(DL + 65, cy - 16, DL + 105, cy + 16)
    c.setDash()
    leader(c, DL + 85, cy + 28, DL + 56, cy + 40, "1010", ["Upright", "X-Plane"], side="left")

    arrow(c, cx, DT - 154, cx, cy + 38, lw=1.3)

    l2_y = DT - 356
    xs = [DL + 24, DL + 142, DL + 260, DL + 378]
    for idx, bx in enumerate(xs):
        bnum = "1008" if idx == 0 else None
        box(c, bx, l2_y, 104, 52, [
            f"L2 X-HUB #{idx+1}",
            "45-deg Balanced",
            "0.0 ps Local Skew"
        ], num=bnum, fs=7.1)
        arrow(c, cx + (idx - 1.5)*50, cy - 38, bx + 52, l2_y + 52, lw=1.1)

    vy = DT - 434
    for idx, bx in enumerate(xs):
        bnum = "1012" if idx == 3 else None
        box(c, bx, vy, 104, 52, [
            "ENDPOINT-COL",
            "VIA LANDINGS",
            "(No Hub Overflow)"
        ], num=bnum, fs=6.8)
        arrow(c, bx + 52, l2_y, bx + 52, vy + 52, lw=1.1)

    ly = DT - 492
    box(c, DL + 24, ly, 458, 34, [
        "DIAGONAL-CAPABLE INTERPOSER / PACKAGE METAL ROUTING LAYER (45-deg)"
    ], num="1018", fs=7.4)
    for bx in xs:
        arrow(c, bx + 52, vy, bx + 52, ly + 34, lw=1.0)

    wy = DB + 40
    box(c, DL + 24, wy, 220, 74, [
        "GLOBAL W-OVERLAY SYNC",
        "Serpentine Delay Matcher",
        "0.0 ps Global Skew | -28.7% to -29.8%",
        "Modeled Wire Energy vs Full H-Tree"
    ], num="1014", fs=7.2)
    box(c, DL + 262, wy, 220, 74, [
        "2-ZONE W-OVERLAY SYNC",
        "Two Staggered Sync Waves (0.0 ps/Zone)",
        "-42.5% to -44.2% Modeled Energy",
        "vs Full Balanced H-Tree"
    ], num="1016", fs=7.2)
    arrow(c, DL + 134, ly, DL + 134, wy + 74, lw=1.2)
    arrow(c, DL + 372, ly, DL + 372, wy + 74, lw=1.2)

def draw_fig11(c):
    setup_sheet(c, 11, 18, "FIG. 11")
    c.setFont("Helvetica-Bold", 9.2)
    c.drawCentredString((DL + DR)/2.0, DT - 18, "MODULAR GEOMETRIC ROUTING LIBRARY & POWER-GATED D/P FAULT-BYPASS LOOPS")
    box(c, DL + 6, DB + 22, DW - 12, DT - DB - 52, lines=None, num="1100", dashed=True, lw=0.9, num_pos="tl")

    r1_y = DT - 156
    box(c, DL + 24, r1_y, 144, 96, [
        "X / MINI-H ZERO-SKEW",
        "HUB CELL",
        "45-deg X cuts wire ~29%",
        "vs H at 0.0 ps skew"
    ], num="1102", fs=7.4)
    box(c, DL + 180, r1_y, 144, 96, [
        "V-SLICE FORWARD",
        "CONICAL BRANCH",
        "Shortest direct path",
        "(1.08 mm; lowest energy)"
    ], num="1104", fs=7.4)
    box(c, DL + 336, r1_y, 144, 96, [
        "K-TAP STRAIGHT TRUNK",
        "+ ANGLED SIDE TAPS",
        "Fast lane untouched;",
        "taps Sub-1 & Wide 512b+"
    ], num="1106", fs=7.4)

    r2_y = DT - 274
    box(c, DL + 24, r2_y, 218, 92, [
        "Y-SPLIT 120-DEGREE HEX BRANCH",
        "Matches Hex Clusters (0.0 ps Skew)",
        "Low Signal Reflection vs 90-deg Bends",
        "Splits Sub-1 Rounding & Wide 512b+ Lanes"
    ], num="1108", fs=7.4)
    box(c, DL + 262, r2_y, 218, 92, [
        "F / E MULTI-TAP PARALLEL COMB",
        "Stacks Fast + Sub-1 + Wide Parallel Lanes",
        "Paired with W-Meander or HoldGate Fence",
        "to Align Down-Spine Tap Arrival"
    ], num="1110", fs=7.4)

    c.setFont("Helvetica-Bold", 8.6)
    c.drawCentredString((DL + DR)/2.0, DT - 310, "POWER-GATED D / P FAULT-BYPASS & THERMAL-AVOIDANCE RETRY ARCHITECTURE")

    box(c, DL + 32, DT - 392, 440, 56, [
        "DIRECT NORMAL-TRAFFIC FAST PATH (DEFAULT ACTIVE)",
        "D/P Loops Power-Gated OFF in Normal Traffic (+0.5% Delay, ~1% Energy Overhead)"
    ], num="1118", fs=7.7)

    box(c, DL + 154, DT - 486, 196, 62, [
        "FAULT / THERMAL HOTSPOT /",
        "STALL DETECTOR & SLEEP-GATE",
        "Wakes D or P Loop Only on Event"
    ], num="1116", fs=7.4)
    arrow(c, DL + 252, DT - 392, DL + 252, DT - 424, lw=1.2)

    by = DB + 46
    box(c, DL + 28, by, 214, 96, [
        "POWER-GATED D-LOOP",
        "(Dual-Path Fault-Bypass Ring)",
        "~1 Cycle Faster than P-Loop",
        "Delivery: 96.84-98.64% -> 99.99-100%",
        "Hotspot Wait: 27.65 -> 4.15 Cycles"
    ], num="1112", fs=7.2)
    box(c, DL + 262, by, 214, 96, [
        "POWER-GATED P-LOOP",
        "(Stem + HoldGate Retry Return Loop)",
        "Re-injects Stalled/Errored Packets",
        "Through Synchronized HoldGate Fence",
        "Zero Static Burn When Healthy"
    ], num="1114", fs=7.2)
    arrow(c, DL + 190, DT - 486, DL + 135, by + 96, lw=1.2)
    arrow(c, DL + 314, DT - 486, DL + 369, by + 96, lw=1.2)

def draw_fig12(c):
    setup_sheet(c, 12, 18, "FIG. 12")
    c.setFont("Helvetica-Bold", 9.2)
    c.drawCentredString((DL + DR)/2.0, DT - 18, "ZERO-CYCLE LOOKAHEAD MORPHING UNIVERSAL HUB EXITS")
    box(c, DL + 6, DB + 22, DW - 12, DT - DB - 52, lines=None, num="1200", dashed=True, lw=0.9, num_pos="tl")

    box(c, DL + 30, DT - 120, 212, 66, [
        "UPSTREAM PACKET HEADER /",
        "HOLDGATE WIDTH-TAG EXTRACTOR",
        "(1-Cycle-Ahead Lookahead Signal)"
    ], num="1202", fs=7.5)
    box(c, DL + 264, DT - 120, 212, 66, [
        "ZERO-CYCLE LOOKAHEAD",
        "PRE-SWITCH CONTROLLER",
        "(Prevents 1-Cycle Stall Collapse",
        "from 98.47% Down to 68.91%)"
    ], num="1204", fs=7.3)
    arrow(c, DL + 242, DT - 87, DL + 264, DT - 87, lw=1.3)

    box(c, DL + 30, DT - 222, 446, 62, [
        "LOCAL PASS-GATE GANGING SWITCH FABRIC (3 ps Mux Overhead, 2% Switch Energy)",
        "Pre-configures Micro-Slice Connectivity 1 Cycle Before Packet Arrival"
    ], num="1208", fs=7.6)
    arrow(c, DL + 370, DT - 120, DL + 370, DT - 160, lw=1.3)

    sy = DT - 344
    box(c, DL + 30, sy, 446, 86, lines=None, num="1206", lw=1.1, num_pos="tr")
    c.setFont("Helvetica-Bold", 7.8)
    c.drawString(DL + 40, sy + 70, "FINE-GRAINED NARROW MICRO-SLICE BANK (8 x 64-BIT SLICES AT EACH HUB EXIT)")
    for i in range(8):
        sx = DL + 42 + i * 52
        c.setLineWidth(1.0)
        c.rect(sx, sy + 12, 44, 48, stroke=1, fill=0)
        c.setFont("Helvetica-Bold", 7.0)
        c.drawCentredString(sx + 22, sy + 38, f"S{i}")
        c.setFont("Helvetica", 6.5)
        c.drawCentredString(sx + 22, sy + 24, "64b")
    arrow(c, (DL + DR)/2.0, DT - 222, (DL + DR)/2.0, sy + 86, lw=1.3)

    my = DT - 494
    box(c, DL + 26, my, 142, 106, [
        "SUB-1 FRACTIONAL",
        "ACTIVE MODE",
        "1 Narrow Slice Lit",
        "(S0 Only; S1-S7",
        "Power-Gated OFF)"
    ], num="1210", fs=7.2)
    box(c, DL + 181, my, 142, 106, [
        "STANDARD 1x / 2x",
        "ACTIVE MODE",
        "Medium Ganged",
        "Group (e.g., S0-S3",
        "= 256-bit Exit)"
    ], num="1212", fs=7.2)
    box(c, DL + 336, my, 142, 106, [
        "WIDE 512b+ BURST",
        "ACTIVE MODE",
        "Full Bank Ganged",
        "(S0-S7 = 512b+",
        "Universal Wide)"
    ], num="1214", fs=7.2)
    arrow(c, DL + 97, sy, DL + 97, my + 106, lw=1.1)
    arrow(c, DL + 252, sy, DL + 252, my + 106, lw=1.1)
    arrow(c, DL + 407, sy, DL + 407, my + 106, lw=1.1)

    box(c, DL + 30, DB + 46, 446, 68, [
        "DOWNSTREAM UNIVERSAL ADAPTIVE LANE INTERFACE",
        "Modeled Gain vs Fixed 256b Exits: 98.47% vs 97.60% Bits Delivered |",
        "-34.5% Mean Wait (49.0 vs 74.9 Cycles) | -19.0% Powered Slice-Cycles (0.810x)"
    ], num="1216", fs=7.4)
    arrow(c, DL + 97, my, DL + 97, DB + 114, lw=1.1)
    arrow(c, DL + 252, my, DL + 252, DB + 114, lw=1.1)
    arrow(c, DL + 407, my, DL + 407, DB + 114, lw=1.1)

def draw_fig13(c):
    setup_sheet(c, 13, 18, "FIG. 13")
    c.setFont("Helvetica-Bold", 9.0)
    c.drawCentredString((DL + DR)/2.0, DT - 18, "HOLLOW-HEX 3D STACK, CERAMIC EDGE FRAME & 8-DOOR HOLDGATE EXIT BAY")
    box(c, DL + 6, DB + 22, DW - 12, DT - DB - 52, lines=None, num="1300", dashed=True, lw=0.9, num_pos="tl")

    cx, cy = DL + 158, DT - 178
    c.setLineWidth(2.0)
    draw_hex(c, cx, cy, 106)
    c.setLineWidth(1.0)
    draw_hex(c, cx, cy, 94)
    leader(c, cx + 90, cy + 52, DL + 308, DT - 96, "1310", ["Thin Ceramic Edge Frame", "(AlN / SiC / Si3N4)"], side="right")
    leader(c, cx + 96, cy, DL + 308, DT - 154, "1312", ["Lateral Heat-Spreading", "& CTE-Matching Contact"], side="right")

    ring_r = 60
    for i in range(6):
        ang = math.radians(30 + i * 60)
        hx = cx + ring_r * math.cos(ang)
        hy = cy + ring_r * math.sin(ang)
        c.setLineWidth(1.1)
        draw_hex(c, hx, hy, 21)
        c.setFont("Helvetica-Bold", 6.8)
        c.drawCentredString(hx, hy - 2.5, f"L{i+1}")
    c.setDash(3, 2)
    draw_hex(c, cx, cy, 27)
    c.setDash()
    c.setFont("Helvetica-Bold", 6.5)
    c.drawCentredString(cx, cy + 2, "HOLLOW")
    c.drawCentredString(cx, cy - 7, "CORE")

    leader(c, cx - 54, cy + 56, DL + 72, DT - 66, "1302", ["Hollow-Hex", "Cluster"], side="left")
    leader(c, cx + 18, cy + 2, DL + 308, DT - 214, "1304", ["Central Hollow Core", "(Cooling / Optical / Solid Opt)"], side="right")
    leader(c, cx + 52, cy - 38, DL + 308, DT - 270, "1306", ["Door-to-Door Pairings", "(Cache / Reg / Optical)"], side="right")

    box(c, DL + 26, DT - 376, 446, 56, [
        "PURE SILICON STACKED LOGIC DIES (HBM-STYLE SOLID STACK) OR",
        "OPTICAL-CRYSTAL ALL-IN-ONE CORE WITH BONDED SILICON EDGE"
    ], num="1308", fs=7.6)
    arrow(c, cx, cy - 106, cx, DT - 320, lw=1.2)

    ey = DT - 510
    box(c, DL + 26, ey, 446, 102, lines=None, num="1314", lw=1.2, num_pos="tr")
    c.setFont("Helvetica-Bold", 8.0)
    c.drawString(DL + 38, ey + 84, "8-DOOR HOLDGATE RAPID-FIRE EXIT BAY (8 PARALLEL DOORS OR UNIFIED WIDE DOOR)")
    box(c, DL + 38, ey + 52, 422, 24, [
        "SYNCHRONIZED HOLDGATE EXIT FENCE (RAPID-FIRE BURST RELEASE)"
    ], num="1316", fs=7.3)
    for d in range(8):
        dx = DL + 40 + d * 52
        c.setLineWidth(1.0)
        c.rect(dx, ey + 10, 44, 34, stroke=1, fill=0)
        c.setFont("Helvetica-Bold", 6.8)
        c.drawCentredString(dx + 22, ey + 28, f"D{d+1}")
        c.setFont("Helvetica", 6.2)
        c.drawCentredString(dx + 22, ey + 16, "EXIT")
    arrow(c, (DL + DR)/2.0, DT - 376, (DL + DR)/2.0, ey + 102, lw=1.3)

    box(c, DL + 26, DB + 42, 446, 56, [
        "HIGH-THROUGHPUT BURST OUTPUT BUS / INTERCONNECT BRIDGE",
        "Standalone Part V or Integrated with Parts I-IV & 64/205,094 Compatibility Platform"
    ], num="1318", fs=7.6)
    arrow(c, (DL + DR)/2.0, ey, (DL + DR)/2.0, DB + 98, lw=1.3)


def draw_fig14(c):
    setup_sheet(c, 14, 18, "FIG. 14")
    # Outer security system boundary 1400
    box(c, DL, DB + 24, DW, DT - DB - 28, lines=None, num="1400", dashed=True, lw=1.0, num_pos="tl")
    c.setFont("Helvetica-Bold", 8.2)
    c.drawCentredString((DL + DR) / 2.0, DT - 18, "FULL-SPECTRUM HARDWARE/SOFTWARE SECURITY & HOLDGATE QUARANTINE ARCHITECTURE")

    # Top row: Inbound/Outbound Entry & Exit Integrity Markers 1402 + Upstream-Heavy Trace 1404
    box(c, DL + 18, DT - 90, 220, 56, [
        "HIGH-SALIENCE ENTRY / EXIT",
        "INTEGRITY & TRAP MARKERS",
        "(Inbound + Outbound Stamping)"
    ], num="1402", fs=7.5)
    box(c, DL + 256, DT - 90, 221, 56, [
        "UPSTREAM-HEAVY TRACE ENGINE",
        "Dense Sampling Near Source Hops,",
        "Lighter Downstream to Cap Overhead"
    ], num="1404", fs=7.5)
    arrow(c, DL + 238, DT - 62, DL + 256, DT - 62, lw=1.2)

    # Row 2: Decoy/Canary Doors 1406 | Collatz Remainder-Switched Gate 1408 | O(1) Moving-Target Remapper 1410
    box(c, DL + 18, DT - 184, 146, 72, [
        "DECOY / CANARY DOORS,",
        "CANARY LANES & TARPITS",
        "(Zero Legit Traffic;",
        "Rotate & Fade; Allow-List)"
    ], num="1406", fs=7.1)
    box(c, DL + 174, DT - 184, 147, 72, [
        "COLLATZ REMAINDER-",
        "SWITCHED STATE GATE",
        "(Challenge-Response &",
        "Tamper State-Trap)"
    ], num="1408", fs=7.1)
    box(c, DL + 331, DT - 184, 146, 72, [
        "O(1) MOVING-TARGET",
        "SLOT / LANE REMAPPER",
        "(Keyed Epoch Indirection;",
        "Finite Anti-Exhaustion Cap)"
    ], num="1410", fs=7.1)
    arrow(c, DL + 91, DT - 90, DL + 91, DT - 112, lw=1.1)
    arrow(c, DL + 247, DT - 90, DL + 247, DT - 112, lw=1.1)
    arrow(c, DL + 404, DT - 90, DL + 404, DT - 112, lw=1.1)

    # Row 3: Zero-Cycle Lookahead Morphing-Exit Permission Enforcer 1412
    box(c, DL + 18, DT - 266, 459, 58, [
        "ZERO-CYCLE LOOKAHEAD MORPHING-EXIT PERMISSION & WIDTH ENFORCER",
        "1-Cycle-Ahead Header/HoldGate Tag Gates Slice Width, Legitimate Allow-List,",
        "and Per-Domain Isolation Before Packet Reaches Exit Micro-Slices"
    ], num="1412", fs=7.5)
    arrow(c, DL + 91, DT - 184, DL + 91, DT - 208, lw=1.1)
    arrow(c, DL + 247, DT - 184, DL + 247, DT - 208, lw=1.1)
    arrow(c, DL + 404, DT - 184, DL + 404, DT - 208, lw=1.1)

    # Row 4: Split into Normal Verified Compute Path 1414 vs HoldGate D/P Quarantine Loop 1416
    box(c, DL + 18, DT - 374, 218, 82, [
        "VERIFIED COMPUTE FABRIC",
        "(Parts I-V HoldGate Tensor Lanes,",
        "3D Conical Spread-Entry &",
        "Scaled Intersecting-X Hub)",
        "Modeled Normal Overhead: +2.9% Lat"
    ], num="1414", fs=7.3)
    box(c, DL + 258, DT - 374, 219, 82, [
        "HOLDGATE D/P QUARANTINE",
        "& ISOLATED INTAKE LOOP",
        "(Power-Gated Bypass / Containment",
        "on Probe, Fault, or State-Trap;",
        "99.48% Probe / 98.94% Tamper Det.)"
    ], num="1416", fs=7.3)
    arrow(c, DL + 127, DT - 266, DL + 127, DT - 292, lw=1.2)
    arrow(c, DL + 367, DT - 266, DL + 367, DT - 292, lw=1.2, dashed=True)

    # Row 5: Unneeded-Bit Bounce-Back & Zero-Leakage Register Scrubber 1418
    box(c, DL + 18, DB + 42, 459, 64, [
        "UNNEEDED-BIT BOUNCE-BACK, DIVERSION & ZERO-LEAKAGE REGISTER SCRUBBER",
        "Returns/Diverts Leftover Non-Sensitive Bits for Reuse While Deterministically Zeroing",
        "Quarantined or Cross-Domain Registers on Cutover or Anomaly Exit"
    ], num="1418", fs=7.4)
    arrow(c, DL + 127, DT - 374, DL + 127, DB + 106, lw=1.2)
    arrow(c, DL + 367, DT - 374, DL + 367, DB + 106, lw=1.2)

def draw_fig15(c):
    setup_sheet(c, 15, 18, "FIG. 15")
    box(c, DL, DB + 24, DW, DT - DB - 28, lines=None, num="1500", dashed=True, lw=1.0, num_pos="tl")
    c.setFont("Helvetica-Bold", 8.0)
    c.drawCentredString((DL + DR) / 2.0, DT - 18, "UNIFIED NATIVE/HYBRID CUDA BRIDGE & SCALABLE N-PLANE CUT-OFF FALLBACK")

    # Top: Dual-Path Ingress (Native CUDA 1502 + Translated CUDA-to-TPU/GPU/XPU 1504)
    box(c, DL + 18, DT - 94, 218, 60, [
        "DIRECT NATIVE CUDA",
        "KERNEL EXECUTION PATH",
        "(Native Warp/Thread Dispatch)"
    ], num="1502", fs=7.5)
    box(c, DL + 258, DT - 94, 219, 60, [
        "CUDA-TO-TPU/GPU/XPU",
        "HYBRID TRANSLATOR PATH",
        "(PTX/IR Retargeting Bridge, 64/205,094)"
    ], num="1504", fs=7.5)

    # Middle-Top: Unified Security & HoldGate Scheduler Bridge 1506
    box(c, DL + 18, DT - 178, 459, 58, [
        "UNIFIED RUNTIME DISPATCH & SECURITY INTEGRITY BRIDGE",
        "Maps Native & Translated Kernels into Sandwiched Sub-1/Wide Lanes, 3D Conical Entry,",
        "Scaled X-Hub & Zero-Cycle Morphing Exits with Collatz/Marker Verification"
    ], num="1506", fs=7.4)
    arrow(c, DL + 127, DT - 94, DL + 127, DT - 120, lw=1.2)
    arrow(c, DL + 367, DT - 94, DL + 367, DT - 120, lw=1.2)

    # Physical/Logical HoldGate Cut-Off Isolation Bar 1508
    box(c, DL + 18, DT - 226, 459, 28, [
        "HARDWARE HOLDGATE CUT-OFF ISOLATION BAR (PHYSICAL/LOGICAL SEVERANCE)"
    ], num="1508", fs=7.5, lw=1.5)
    arrow(c, (DL + DR) / 2.0, DT - 178, (DL + DR) / 2.0, DT - 198, lw=1.3)

    # N-Plane Independent Cut-Off Fallback Array 1510 containing Planes 1512, 1514, 1516
    box(c, DL + 18, DT - 392, 459, 144, lines=None, num="1510", lw=1.2, num_pos="tr")
    c.setFont("Helvetica-Bold", 7.8)
    c.drawString(DL + 28, DT - 264, "SCALABLE N-PLANE INDEPENDENT CUT-OFF RUNTIME FALLBACK DOMAINS (N = 2..6+)")
    box(c, DL + 28, DT - 356, 136, 80, [
        "FALLBACK PLANE 1",
        "(Severed from Host",
        "Vendor & Primary",
        "Translated Runtime)"
    ], num="1512", fs=7.0)
    box(c, DL + 178, DT - 356, 136, 80, [
        "FALLBACK PLANE 2",
        "(Independent Power-",
        "Gated Standby;",
        "Zero Shared State)"
    ], num="1514", fs=7.0)
    box(c, DL + 328, DT - 356, 138, 80, [
        "FALLBACK PLANE N",
        "(Scalable N=3-4 Sweet",
        "Spot: 99.85%-99.92%",
        "Modeled Survival)"
    ], num="1516", fs=7.0)
    c.setFont("Helvetica", 7.1)
    c.drawCentredString((DL + DR) / 2.0, DT - 380, "Mutual Hardware Cut-Off Between All Sibling Planes | O(log N) HoldGate Failover (3-5 Cycles)")
    arrow(c, (DL + DR) / 2.0, DT - 226, (DL + DR) / 2.0, DT - 248, lw=1.3)
    c.setLineWidth(1.0)
    c.line(DL + 96, DT - 269, DL + 397, DT - 269)
    arrow(c, DL + 96, DT - 269, DL + 96, DT - 276, lw=1.0, head=4)
    arrow(c, DL + 246, DT - 269, DL + 246, DT - 276, lw=1.0, head=4)
    arrow(c, DL + 397, DT - 269, DL + 397, DT - 276, lw=1.0, head=4)

    # Bottom: Target 3D Conical X-Hub & HoldGate Tensor Compute Stack 1518
    box(c, DL + 18, DB + 42, 459, 64, [
        "TARGET 3D CONICAL X-HUB, MORPHING-EXIT & HOLDGATE TENSOR STACK",
        "Continuous Uncompromised Execution for Critical & Security Workloads",
        "Upon Host CUDA or Primary Translator Fault, Stall, or Intrusion Detection"
    ], num="1518", fs=7.4)
    arrow(c, DL + 96, DT - 392, DL + 96, DB + 106, lw=1.2)
    arrow(c, DL + 246, DT - 392, DL + 246, DB + 106, lw=1.2)
    arrow(c, DL + 397, DT - 392, DL + 397, DB + 106, lw=1.2)

def draw_fig16(c):
    setup_sheet(c, 16, 18, "FIG. 16")
    box(c, DL, DB + 24, DW, DT - DB - 28, lines=None, num="1600", dashed=True, lw=1.0, num_pos="tl")
    c.setFont("Helvetica-Bold", 8.0)
    c.drawCentredString((DL + DR) / 2.0, DT - 18, "GEM-SILICON HYBRID SUBSTRATE STACK & ADAPTIVE-STIFFNESS CHIPLET PACKAGE")

    # Upper Panel: Gem-Silicon Hybrid Stack (1602)
    box(c, DL + 18, DT - 266, 459, 232, lines=None, num="1602", lw=1.2, num_pos="tr")
    c.setFont("Helvetica-Bold", 7.8)
    c.drawString(DL + 28, DT - 48, "A. GEM-SILICON HYBRID COMPUTE SUBSTRATE (CROSS-SECTION)")

    # Thinned active CMOS chiplets 1604
    box(c, DL + 34, DT - 102, 198, 42, [
        "THINNED ACTIVE CMOS / SiC / GaN",
        "TENSOR CHIPLETS (20-50 um)"
    ], num="1604", fs=7.2)
    box(c, DL + 258, DT - 102, 198, 42, [
        "SIDE / TOP COLD-PLATE &",
        "CERAMIC EDGE FRAME SPREADER"
    ], num="1606", fs=7.2)

    # CTE-matched reactive/nanolayer bond 1608
    box(c, DL + 34, DT - 138, 422, 26, [
        "CTE-MATCHED BUFFER & LOW-R_INT BONDING INTERFACE LAYER"
    ], num="1608", fs=7.2)

    # Passive Gem / Crystal Core 1610
    box(c, DL + 34, DT - 252, 422, 102, [
        "PASSIVE GEM / CRYSTAL SUBSTRATE & HEAT-SPREADING INTERPOSER CORE",
        "Tier Options: (1) Synthetic Diamond-on-Si / Diamond-Core (k ~ 1,800 W/mK, dT=3.26 K);",
        "(2) 4H-SiC Hybrid (k ~ 420 W/mK, 3 MV/cm, dT=3.64 K);",
        "(3) Sapphire / SOS (Low Parasitic Cap, RF/Rad Isolation);",
        "(4) Optical-Crystal / Quartz Core + Bonded Silicon Logic Edge (Side/Top Cooled)"
    ], num="1610", fs=7.1)
    arrow(c, DL + 133, DT - 102, DL + 133, DT - 112, lw=1.1)
    arrow(c, DL + 357, DT - 102, DL + 357, DT - 112, lw=1.1)

    # Lower Panel: Adaptive-Stiffness Harden-or-Soften Chiplet Substrate (1612)
    box(c, DL + 18, DB + 38, 459, 240, lines=None, num="1612", lw=1.2, num_pos="tr")
    c.setFont("Helvetica-Bold", 7.8)
    c.drawString(DL + 28, DB + 260, "B. ADAPTIVE-STIFFNESS (HARDEN / SOFTEN) FLEXIBLE-TO-RIGID PACKAGE")

    # Rigid thinned chiplet islands 1614 connected by serpentine/W-overlay traces 1616
    box(c, DL + 34, DB + 186, 124, 54, [
        "RIGID CHIPLET",
        "ISLAND A (25 um)",
        "Si / Gem-Si"
    ], num="1614", fs=7.1)
    box(c, DL + 180, DB + 190, 134, 46, [
        "SERPENTINE /",
        "W-OVERLAY",
        "FLEXIBLE TRACES"
    ], num="1616", fs=6.8, num_pos="tr")
    box(c, DL + 336, DB + 186, 120, 54, [
        "RIGID CHIPLET",
        "ISLAND B (25 um)",
        "Si / Gem-Si"
    ], fs=7.1)
    # Draw wavy serpentine connection lines between islands
    c.setLineWidth(1.1)
    c.line(DL + 158, DB + 213, DL + 180, DB + 213)
    c.line(DL + 314, DB + 213, DL + 336, DB + 213)

    # Switchable-Modulus Matrix / Ribs 1618
    box(c, DL + 34, DB + 52, 422, 112, [
        "SWITCHABLE-MODULUS VARIABLE-STIFFNESS INTERPOSER FRAME / RIBS",
        "Soft State (E ~ 2-18 MPa, Safe Macro Bend R ~ 6-9 mm) <-> Hard Locked State (E ~ 2.4-9.2 GPa)",
        "Option 1: Shape-Memory Polymer (SMP, 200x switch, T_trig ~ 65 C)",
        "Option 2: Dynamic-Covalent Vitrimer (178x switch, self-healing > 110 C)",
        "Option 3: TPE + LMPA Field's Metal (2,044x, 62 C) or Ga-In Microchannels (2,400x, 29.8 C)"
    ], num="1618", fs=7.1)
    arrow(c, DL + 96, DB + 186, DL + 96, DB + 164, lw=1.1)
    arrow(c, DL + 396, DB + 186, DL + 396, DB + 164, lw=1.1)


def draw_fig17(c):
    setup_sheet(c, 17, 18, "FIG. 17")
    # Outer boundary 1700
    c.saveState()
    c.setStrokeColor(colors.black)
    c.setLineWidth(0.9)
    c.setDash(5, 3)
    c.rect(DL + 4, DB + 4, DW - 8, (DT - DB) - 8, stroke=1, fill=0)
    c.setDash()
    c.setFont("Helvetica-Bold", 9)
    c.drawRightString(DL + DW - 10, DB + (DT - DB) - 16, "1700")
    c.setFont("Helvetica-Bold", 8.0)
    c.drawString(DL + 12, DB + (DT - DB) - 16, "PART VII: SYLDRUN MULTI-CUDA N-PLANE INDEPENDENT CUT-OFF FALLBACK & CONTROL LAYER")
    c.restoreState()

    # Top block: Syldrun Control-Layer Orchestrator 1702
    box(c, DL + 24, DB + 536, 442, 70, [
        "SYLDRUN CONTROL-LAYER ORCHESTRATOR (NON-SECRET ARCHITECTURE)",
        "Thermal/Cooling Scheduler  |  Fault/Stall Quarantine  |  Power-Gated Lane Morphing",
        "HoldGate Sync  |  Dual Native/Hybrid Dispatch  |  Fail-Closed Fallback Supervisor"
    ], num="1702", fs=7.5)

    # Row 2: Dual primary paths 1704 (Direct Native CUDA) and 1706 (Hybrid Translator)
    box(c, DL + 24, DB + 448, 206, 62, [
        "DIRECT NATIVE CUDA",
        "DISPATCH PLANE",
        "(Native Warp / Kernel Path;",
        "Zero Translation Overhead)"
    ], num="1704", fs=7.2)

    box(c, DL + 260, DB + 448, 206, 62, [
        "CUDA-TO-TPU / GPU / XPU",
        "HYBRID TRANSLATOR PLANE",
        "(PTX / IR Retargeting Path;",
        "Compatible w/ 64/205,094)"
    ], num="1706", fs=7.2)

    arrow(c, DL + 127, DB + 536, DL + 127, DB + 510, lw=1.1)
    arrow(c, DL + 363, DB + 536, DL + 363, DB + 510, lw=1.1)

    # Row 3: Hardware HoldGate Physical & Logical Cut-Off Isolation Bar 1708
    box(c, DL + 24, DB + 374, 442, 46, [
        "HARDWARE HOLDGATE PHYSICAL & LOGICAL CUT-OFF ISOLATION BAR",
        "Severs Fallback Planes from Host Vendor CUDA & Primary Replacement CUDA (Zero Shared State)"
    ], num="1708", fs=7.3)

    arrow(c, DL + 127, DB + 448, DL + 127, DB + 420, lw=1.1)
    arrow(c, DL + 363, DB + 448, DL + 363, DB + 420, lw=1.1)

    # Row 4: Scalable N-Plane Independent Cut-Off Multi-CUDA Fallback Fabric 1710
    c.saveState()
    c.setStrokeColor(colors.black)
    c.setLineWidth(1.0)
    c.rect(DL + 24, DB + 226, 442, 122, stroke=1, fill=0)
    c.setFont("Helvetica-Bold", 7.6)
    c.drawString(DL + 32, DB + 334, "SCALABLE N-PLANE INDEPENDENT CUT-OFF MULTI-CUDA FALLBACK FABRIC (N = 2..6+)")
    c.setFont("Helvetica-Bold", 9)
    c.drawRightString(DL + 460, DB + 334, "1710")
    c.restoreState()

    box(c, DL + 38, DB + 240, 194, 84, [
        "INDEPENDENT CUT-OFF",
        "CUDA PLANE #1",
        "(Physically Isolated Standby;",
        "Zero Shared Mutable Memory;",
        "Severed from Host & Primary)"
    ], num="1712", fs=7.0)

    box(c, DL + 258, DB + 240, 194, 84, [
        "INDEPENDENT CUT-OFF",
        "CUDA PLANES #2 .. #N",
        "(Mutually Severed Sibling Planes;",
        "Modeled Sweet Spots: N=3 C/M",
        "99.845% | N=4 M/P 99.921%)"
    ], num="1714", fs=7.0)

    # Vertical dashed severance line between 1712 and 1714
    c.saveState()
    c.setDash(3, 3)
    c.setLineWidth(1.0)
    c.line(DL + 245, DB + 236, DL + 245, DB + 326)
    c.restoreState()

    arrow(c, DL + 135, DB + 374, DL + 135, DB + 348, lw=1.1)
    arrow(c, DL + 355, DB + 374, DL + 355, DB + 348, lw=1.1)

    # Row 5: O(log N) HoldGate Failover Mux & Attestation Switch 1716
    box(c, DL + 24, DB + 144, 442, 54, [
        "O(log N) HOLDGATE FAILOVER MUX & ATTESTATION SWITCH",
        "Deterministic 3-5 Cycle Cutover on Primary Fault or Compromise  |  Fail-Closed Arbiter"
    ], num="1716", fs=7.3)

    arrow(c, DL + 135, DB + 240, DL + 135, DB + 198, lw=1.1)
    arrow(c, DL + 355, DB + 240, DL + 355, DB + 198, lw=1.1)

    # Row 6: Cross-Stack Target Interface to Parts I-VI Fabric 1718
    box(c, DL + 24, DB + 32, 442, 82, [
        "CROSS-STACK TARGET INTERFACE TO PARTS I-VI COMPUTE & SUBSTRATE FABRIC",
        "HoldGate Per-Lane Carry Engine (100)  |  Sandwiched & Sub-Level Rounding Underlanes (700)",
        "3D Conical Entry & Scaled Intersecting-X Hub (1000)  |  Zero-Cycle Morphing Exits (1200)",
        "Hollow-Hex Ceramic Stack (1300)  |  Gem-Silicon & Adaptive-Stiffness Substrates (1600)"
    ], num="1718", fs=7.1)

    arrow(c, DL + 245, DB + 144, DL + 245, DB + 114, lw=1.2)


def draw_fig18(c):
    setup_sheet(c, 18, 18, "FIG. 18")
    # Outer boundary 1800
    c.saveState()
    c.setStrokeColor(colors.black)
    c.setLineWidth(0.9)
    c.setDash(5, 3)
    c.rect(DL + 4, DB + 4, DW - 8, (DT - DB) - 8, stroke=1, fill=0)
    c.setDash()
    c.setFont("Helvetica-Bold", 9)
    c.drawRightString(DL + DW - 10, DB + (DT - DB) - 16, "1800")
    c.setFont("Helvetica-Bold", 7.8)
    c.drawString(DL + 12, DB + (DT - DB) - 16, "PART VII: SYLDRUN NON-SECRET SAFETY, DECEPTION, FORMAL POLICY & QUARANTINE")
    c.restoreState()

    # Row 1: Entry/Exit Integrity Trap Markers 1802 & Upstream-Heavy Trace Density 1804
    box(c, DL + 22, DB + 532, 212, 72, [
        "HIGH-SALIENCE ENTRY / EXIT",
        "INTEGRITY TRAP MARKERS",
        "(Inbound & Outbound Kernel /",
        "Packet Boundary Stamping)"
    ], num="1802", fs=7.1)

    box(c, DL + 256, DB + 532, 212, 72, [
        "BIDIRECTIONAL UPSTREAM &",
        "DOWNSTREAM ADAPTIVE TRACE",
        "DENSITY SAMPLER",
        "(Ingress + Egress Hops Logged)"
    ], num="1804", fs=6.8)

    arrow(c, DL + 234, DB + 568, DL + 256, DB + 568, lw=1.0)

    # Row 2: Zero-Legit-Use Decoy Doors 1806 & Collatz State Verifier 1808
    box(c, DL + 22, DB + 430, 212, 76, [
        "ZERO-LEGITIMATE-USE DECOY",
        "DOORS, CANARY LANES & TARPITS",
        "+ OWNER-PERIMETER CLONES,",
        "SHADOWS, SENTINEL BOTS & REPLICAS"
    ], num="1806", fs=6.6)

    box(c, DL + 256, DB + 430, 212, 76, [
        "REMAINDER-SWITCHED",
        "GENERALIZED COLLATZ",
        "STATE-TRANSITION VERIFIER",
        "(Deterministic Integrity Gate)"
    ], num="1808", fs=7.0)

    arrow(c, DL + 128, DB + 532, DL + 128, DB + 506, lw=1.1)
    arrow(c, DL + 362, DB + 532, DL + 362, DB + 506, lw=1.1)

    # Row 3: Hilbert's Hotel MTD 1810 & Formally Verified Fail-Closed Policy Enforcer 1812
    box(c, DL + 22, DB + 324, 212, 80, [
        "HILBERT'S HOTEL DYNAMIC",
        "O(1) SLOT-REMAPPING",
        "MOVING-TARGET DEFENSE",
        "(Per-Epoch Address/Slot Shift)"
    ], num="1810", fs=7.0)

    box(c, DL + 256, DB + 324, 212, 80, [
        "FORMALLY VERIFIED FAIL-CLOSED",
        "SAFETY POLICY ENFORCER",
        "(Machine-Checked Lean Invariants;",
        "Owner-Authorized Control Link;",
        "No Self-Propagation)"
    ], num="1812", fs=6.9)

    arrow(c, DL + 128, DB + 430, DL + 128, DB + 404, lw=1.1)
    arrow(c, DL + 362, DB + 430, DL + 362, DB + 404, lw=1.1)
    arrow(c, DL + 234, DB + 364, DL + 256, DB + 364, lw=1.0)

    # Row 4: Unneeded-Bit Bounce-Back & Zero-Leakage Scrubber 1814 & One-Way Quarantine Loop 1816
    box(c, DL + 22, DB + 218, 212, 80, [
        "UNNEEDED-BIT BOUNCE-BACK,",
        "DIVERSION & ZERO-LEAKAGE",
        "REGISTER SCRUBBER",
        "(Immediate Residue Zeroization)"
    ], num="1814", fs=7.0)

    box(c, DL + 256, DB + 218, 212, 80, [
        "ONE-WAY HARDWARE HOLDGATE",
        "QUARANTINE & POWER-GATED",
        "D/P BYPASS ISOLATION LOOP",
        "(Containment w/o Normal Stall)"
    ], num="1816", fs=7.0)

    arrow(c, DL + 128, DB + 324, DL + 128, DB + 298, lw=1.1)
    arrow(c, DL + 362, DB + 324, DL + 362, DB + 298, lw=1.1)
    arrow(c, DL + 234, DB + 258, DL + 256, DB + 258, lw=1.0)

    # Row 5: Protected 3D Conical / Intersecting-X Hub / Hollow-Hex Compute & Thermal Envelope 1818
    box(c, DL + 22, DB + 40, 446, 144, [
        "SYLDRUN PROTECTED 3D CONICAL / INTERSECTING-X HUB / HOLLOW-HEX ENVELOPE",
        "Healthy Allow-Listed Lanes Proceed at Full Speed via Direct Paths & Sub-Level Underlanes",
        "Anomalous Probes/Tampers Diverted One-Way into Quarantine (1816) + Zero-Leakage Scrub (1814)",
        "Modeled Stack Telemetry (First-Order): 99.48% Probe Det. | 98.94% Tamper Det. | 98.85% Containment",
        "0.00% Allow-Listed False Positives | +2.9% Latency / +3.8% Energy Overhead | Fail-Closed Recovery"
    ], num="1818", fs=7.1)

    arrow(c, DL + 128, DB + 218, DL + 128, DB + 184, lw=1.1)
    arrow(c, DL + 362, DB + 218, DL + 362, DB + 184, lw=1.1)

def main():
    c = canvas.Canvas(OUT_PDF, pagesize=letter)
    c.setTitle("MYSTERIUM-BUNDLE-10 USPTO Formal Line Drawings")
    draw_fig1(c); c.showPage()
    draw_fig2(c); c.showPage()
    draw_fig3(c); c.showPage()
    draw_fig4(c); c.showPage()
    draw_fig5(c); c.showPage()
    draw_fig6(c); c.showPage()
    draw_fig7(c); c.showPage()
    draw_fig8(c); c.showPage()
    draw_fig9(c); c.showPage()
    draw_fig10(c); c.showPage()
    draw_fig11(c); c.showPage()
    draw_fig12(c); c.showPage()
    draw_fig13(c); c.showPage()
    draw_fig14(c); c.showPage()
    draw_fig15(c); c.showPage()
    draw_fig16(c); c.showPage()
    draw_fig17(c); c.showPage()
    draw_fig18(c); c.showPage()
    c.save()
    os.chmod(OUT_PDF, 0o600)
    print("Regenerated clean 18-sheet drawings PDF:", OUT_PDF)

if __name__ == "__main__":
    main()
