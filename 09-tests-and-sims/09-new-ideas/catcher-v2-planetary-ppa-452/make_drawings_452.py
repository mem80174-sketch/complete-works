import os, math
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch

OUT_PDF = "/workspace/legal/09-new-ideas/catcher-v2-planetary-ppa-452/DRAWINGS-452-CATCHER-V2.pdf"
W, H = letter  # 612 x 792 pt

# Strict USPTO margins: top >= 1.0", left >= 1.0", right >= 0.625", bottom >= 0.5"
ML = 1.05 * inch
MR = W - 0.70 * inch
MT = H - 1.05 * inch
MB = 0.65 * inch
CW = MR - ML
CH = MT - MB

def header_sheet(c, idx, total=11):
    c.setStrokeColorRGB(0, 0, 0)
    c.setFillColorRGB(0, 0, 0)
    c.setFont("Helvetica", 10)
    c.drawCentredString((ML + MR) / 2.0, H - 0.65 * inch, f"{idx}/{total}")

def fig_caption(c, text, y=MB + 10):
    c.setFont("Helvetica-Bold", 11)
    c.drawCentredString((ML + MR) / 2.0, y, text)

def box(c, x, y, w, h, lines, font_size=8.5, bold_first=True, lw=1.0, dash=None):
    c.saveState()
    c.setLineWidth(lw)
    if dash:
        c.setDash(*dash)
    c.rect(x, y, w, h, stroke=1, fill=0)
    c.restoreState()
    lh = font_size + 2.6
    tot_h = len(lines) * lh
    y0 = y + h / 2.0 + tot_h / 2.0 - font_size
    for i, ln in enumerate(lines):
        c.setFont("Helvetica-Bold" if (bold_first and i == 0) else "Helvetica", font_size)
        c.drawCentredString(x + w / 2.0, y0 - i * lh, ln)

def arrow(c, x1, y1, x2, y2, lw=1.0, head=6):
    c.saveState()
    c.setLineWidth(lw)
    c.line(x1, y1, x2, y2)
    ang = math.atan2(y2 - y1, x2 - x1)
    p = c.beginPath()
    p.moveTo(x2, y2)
    p.lineTo(x2 - head * math.cos(ang - 0.42), y2 - head * math.sin(ang - 0.42))
    p.lineTo(x2 - head * math.cos(ang + 0.42), y2 - head * math.sin(ang + 0.42))
    p.close()
    c.drawPath(p, stroke=1, fill=1)
    c.restoreState()

def callout(c, x_pt, y_pt, x_txt, y_txt, num, label=None, align="left"):
    c.saveState()
    c.setLineWidth(0.75)
    c.line(x_pt, y_pt, x_txt, y_txt)
    c.circle(x_pt, y_pt, 1.8, stroke=1, fill=1)
    c.setFont("Helvetica-Bold", 9)
    txt = f"{num}" if not label else f"{num} ({label})"
    if align == "left":
        c.drawString(x_txt + 3, y_txt - 3, txt)
    elif align == "right":
        c.drawRightString(x_txt - 3, y_txt - 3, txt)
    else:
        c.drawCentredString(x_txt, y_txt + 4, txt)
    c.restoreState()

def draw_sheet_1(c):
    header_sheet(c, 1, 11)
    cx = (ML + MR) / 2.0

    # --- Top half: Elevation View (FIG. 1A) ---
    c.setFont("Helvetica-Bold", 10)
    c.drawString(ML, MT - 8, "FIG. 1A - ELEVATION VIEW (SPLIT OUTWARD-ARCHED CATCHER)")

    gy = MT - 295  # ground line
    c.setLineWidth(1.5)
    c.line(ML + 10, gy, MR - 10, gy)
    # Regolith hatch below ground
    c.setLineWidth(0.5)
    for hx in range(int(ML + 20), int(MR - 15), 14):
        c.line(hx, gy, hx - 8, gy - 10)

    # Optional snap-on ground hexpad (122)
    c.saveState()
    c.setLineWidth(1.0)
    c.setDash(4, 2)
    c.rect(cx - 72, gy - 6, 144, 6, stroke=1, fill=0)
    c.restoreState()

    # Starship caught at 17-20 m above regolith (102)
    ship_w = 46
    ship_bot = gy + 115
    ship_top = gy + 240
    c.setLineWidth(1.4)
    # Body
    c.line(cx - ship_w/2, ship_bot, cx - ship_w/2, ship_top - 32)
    c.line(cx + ship_w/2, ship_bot, cx + ship_w/2, ship_top - 32)
    c.line(cx - ship_w/2, ship_bot, cx + ship_w/2, ship_bot)
    # Ogive nosecone
    p = c.beginPath()
    p.moveTo(cx - ship_w/2, ship_top - 32)
    p.curveTo(cx - ship_w/2, ship_top - 8, cx - 10, ship_top, cx, ship_top + 12)
    p.curveTo(cx + 10, ship_top, cx + ship_w/2, ship_top - 8, cx + ship_w/2, ship_top - 32)
    c.drawPath(p, stroke=1, fill=0)
    # Aft flaps
    c.line(cx - ship_w/2, ship_bot + 5, cx - ship_w/2 - 14, ship_bot + 10)
    c.line(cx - ship_w/2 - 14, ship_bot + 10, cx - ship_w/2 - 14, ship_bot + 36)
    c.line(cx - ship_w/2 - 14, ship_bot + 36, cx - ship_w/2, ship_bot + 44)
    c.line(cx + ship_w/2, ship_bot + 5, cx + ship_w/2 + 14, ship_bot + 10)
    c.line(cx + ship_w/2 + 14, ship_bot + 10, cx + ship_w/2 + 14, ship_bot + 36)
    c.line(cx + ship_w/2 + 14, ship_bot + 36, cx + ship_w/2, ship_bot + 44)
    # Catch pins (104)
    c.setLineWidth(2.2)
    c.line(cx - ship_w/2 - 10, ship_bot + 62, cx - ship_w/2, ship_bot + 62)
    c.line(cx + ship_w/2, ship_bot + 62, cx + ship_w/2 + 10, ship_bot + 62)
    # Exhaust plume dashed lines (124)
    c.saveState()
    c.setLineWidth(0.75)
    c.setDash(3, 3)
    c.line(cx - 12, ship_bot, cx - 42, gy + 2)
    c.line(cx + 12, ship_bot, cx + 42, gy + 2)
    c.line(cx, ship_bot, cx, gy + 2)
    c.restoreState()

    # Split outward-arched mesh/truss catcher shells (100L / 100R, 26 deg outward arch)
    rim_y = ship_bot + 58
    for side in (-1, 1):
        # Outer arched shell curve
        p = c.beginPath()
        p.moveTo(cx + side * 34, rim_y)
        p.curveTo(cx + side * 90, rim_y - 12, cx + side * 128, gy + 65, cx + side * 145, gy)
        c.setLineWidth(1.8)
        c.drawPath(p, stroke=1, fill=0)
        # Inner truss chord
        p2 = c.beginPath()
        p2.moveTo(cx + side * 34, rim_y - 14)
        p2.curveTo(cx + side * 80, rim_y - 26, cx + side * 112, gy + 55, cx + side * 125, gy)
        c.setLineWidth(1.2)
        c.drawPath(p2, stroke=1, fill=0)
        # Mesh-weave cross struts
        c.setLineWidth(0.7)
        for frac in (0.2, 0.4, 0.6, 0.8):
            x_out = cx + side * (34 + frac * 111)
            y_out = rim_y - (frac ** 1.35) * (rim_y - gy)
            x_in  = cx + side * (34 + frac * 91)
            y_in  = (rim_y - 14) - (frac ** 1.35) * (rim_y - 14 - gy)
            c.line(x_out, y_out, x_in, y_in)
        # Passive self-centering catch-lip bumper (106)
        c.setLineWidth(1.5)
        c.rect(cx + side * 32 - (4 if side == 1 else 6), rim_y - 2, 10, 10, stroke=1, fill=0)
        # Zoned Starship hex TPS hot-spot armor (108) on inner upper lip
        c.setLineWidth(2.4)
        c.line(cx + side * 36, rim_y - 14, cx + side * 66, rim_y - 36)
        # Vertical screw-jack support column (114)
        c.setLineWidth(1.3)
        c.rect(cx + side * 82 - 4, gy, 8, rim_y - 38 - gy, stroke=1, fill=0)
        # Angled ~35 deg inward helical regolith auger (116)
        c.setLineWidth(1.4)
        ax1, ay1 = cx + side * 135, gy
        ax2, ay2 = cx + side * 112, gy - 34
        c.line(ax1, ay1, ax2, ay2)
        for k in range(1, 5):
            tx = ax1 + (ax2 - ax1) * (k / 5.0)
            ty = ay1 + (ay2 - ay1) * (k / 5.0)
            c.line(tx - 5, ty + 2, tx + 5, ty - 2)

    # Optional base tension tie-cable (118)
    c.saveState()
    c.setLineWidth(0.9)
    c.setDash(6, 3)
    c.line(cx - 135, gy - 12, cx + 135, gy - 12)
    c.restoreState()

    # Height dimension 17-20 m (120) placed cleanly at left edge
    c.setLineWidth(0.75)
    c.line(ML + 8, gy, ML + 8, rim_y)
    c.line(ML + 4, gy, ML + 12, gy)
    c.line(ML + 4, rim_y, ML + 12, rim_y)
    c.setFont("Helvetica", 7.5)
    c.drawString(ML + 14, gy + 10, "17-20 m")

    # Callouts for FIG. 1A (strictly inside margins, zero overlaps)
    callout(c, cx, ship_top - 10, cx + 52, ship_top + 4, "102", "STARSHIP", "left")
    callout(c, cx + 30, ship_bot + 62, cx + 84, ship_bot + 96, "104", "CATCH PINS", "left")
    callout(c, cx + 36, rim_y + 4, cx + 84, rim_y + 22, "106", "BUMPERS +/-0.4m", "left")
    callout(c, cx + 56, rim_y - 28, cx + 104, rim_y - 10, "108", "HEX TPS ARMOR", "left")
    callout(c, cx + 115, gy + 70, cx + 136, gy + 92, "110", "26 DEG ARCH", "left")
    callout(c, cx + 82, gy + 45, cx + 136, gy + 54, "114", "COLUMN", "left")
    callout(c, cx + 122, gy - 20, cx + 138, gy - 24, "116", "35 DEG AUGER", "left")
    callout(c, cx - 80, gy - 12, cx - 125, gy - 32, "118", "TIE-CABLE", "right")
    callout(c, cx - 22, gy - 4, cx - 125, gy - 12, "122", "OPT. HEXPAD", "right")
    callout(c, cx - 95, gy + 78, cx - 125, gy + 118, "100", "ARCH PODS", "right")
    callout(c, cx - 18, gy + 42, cx - 125, gy + 66, "124", "16-41x DROP", "right")

    # --- Bottom half: Plan Views FIG. 1B (2-Half) & FIG. 1C (3-Third) ---
    py = MB + 145
    c.setFont("Helvetica-Bold", 9.5)
    c.drawString(ML + 8, py + 115, "FIG. 1B - 2-HALF PLAN (2x135 DEG)")
    c.drawString(cx + 22, py + 115, "FIG. 1C - 3-THIRD PLAN (3x90 DEG)")

    def draw_arc_plan(pcx, pcy, arcs):
        r_in, r_out = 28, 72
        # Center ship circle
        c.setLineWidth(1.0)
        c.circle(pcx, pcy, 18, stroke=1, fill=0)
        c.setFont("Helvetica", 7.5)
        c.drawCentredString(pcx, pcy - 3, "102")
        for a1, a2 in arcs:
            c.setLineWidth(1.4)
            # Draw annular sector
            p = c.beginPath()
            steps = 20
            for k in range(steps + 1):
                ang = math.radians(a1 + (a2 - a1) * k / steps)
                x, y = pcx + r_out * math.cos(ang), pcy + r_out * math.sin(ang)
                if k == 0: p.moveTo(x, y)
                else: p.lineTo(x, y)
            for k in range(steps, -1, -1):
                ang = math.radians(a1 + (a2 - a1) * k / steps)
                p.lineTo(pcx + r_in * math.cos(ang), pcy + r_in * math.sin(ang))
            p.close()
            c.drawPath(p, stroke=1, fill=0)
            # Radial truss lines
            c.setLineWidth(0.6)
            for frac in (0.25, 0.5, 0.75):
                ang = math.radians(a1 + (a2 - a1) * frac)
                c.line(pcx + r_in * math.cos(ang), pcy + r_in * math.sin(ang),
                       pcx + r_out * math.cos(ang), pcy + r_out * math.sin(ang))

    draw_arc_plan(ML + 108, py, [(22.5, 157.5), (202.5, 337.5)])
    arrow(c, ML + 18, py, ML + 78, py, lw=0.9)
    c.setFont("Helvetica", 8)
    c.drawCentredString(ML + 108, py - 92, "126: 7.1-10.5 m OPEN CORRIDOR (94.1% DOCK)")

    draw_arc_plan(cx + 125, py, [(15, 105), (135, 225), (255, 345)])
    arrow(c, cx + 198, py + 42, cx + 150, py + 15, lw=0.9)
    c.setFont("Helvetica", 8)
    c.drawCentredString(cx + 125, py - 92, "128: 3x90 DEG CORRIDORS (95.6% DOCK)")

    fig_caption(c, "FIG. 1")
    c.showPage()

def draw_sheet_2(c):
    header_sheet(c, 2, 11)
    cx = (ML + MR) / 2.0

    # --- FIG. 2A: Integrated Arch Cable-Hoist / Rail Elevator ---
    c.setFont("Helvetica-Bold", 10)
    c.drawString(ML, MT - 8, "FIG. 2A - INTEGRATED ARCH CABLE-HOIST / RAIL ELEVATOR")

    gy1 = MT - 265
    c.setLineWidth(1.4)
    c.line(ML + 10, gy1, MR - 10, gy1)
    # Left & Right split arch pillars forming open 7.1-10.5 m corridor
    c.rect(ML + 40, gy1, 34, 190, stroke=1, fill=0)
    c.rect(MR - 74, gy1, 34, 190, stroke=1, fill=0)
    # Upper catch ring & hoist gantry beam (202)
    c.rect(ML + 40, gy1 + 190, CW - 80, 18, stroke=1, fill=0)
    # Electric winch drum (204)
    c.circle(cx, gy1 + 199, 12, stroke=1, fill=0)
    # Dual braided hoist cables (206)
    c.setLineWidth(1.0)
    c.line(cx - 28, gy1 + 190, cx - 28, gy1 + 92)
    c.line(cx + 28, gy1 + 190, cx + 28, gy1 + 92)
    # Cargo elevator platform (208) carrying rover/Optimus (210)
    c.setLineWidth(1.6)
    c.rect(cx - 44, gy1 + 82, 88, 10, stroke=1, fill=0)
    box(c, cx - 42, gy1 + 92, 84, 34, ["210 ROVER /", "OPTIMUS / PALLET"], font_size=7.2, bold_first=False)
    arrow(c, cx, gy1 + 78, cx, gy1 + 14, lw=1.2)
    c.setFont("Helvetica", 8)
    c.drawCentredString(cx, gy1 + 2, "OPEN 7.1-10.5 m DRIVE-OUT CORRIDOR (10-20 t, 4.9-7.4 min CYCLE)")

    callout(c, ML + 57, gy1 + 199, ML + 120, gy1 + 224, "202", "UPPER CATCH RING", "left")
    callout(c, cx + 10, gy1 + 204, cx + 80, gy1 + 224, "204", "ELECTRIC WINCH (320-600 kg)", "left")
    callout(c, cx + 28, gy1 + 145, cx + 56, gy1 + 152, "206", "CABLES", "left")
    callout(c, cx + 44, gy1 + 87, cx + 56, gy1 + 82, "208", "PLATFORM", "left")

    # --- FIG. 2B: Geared Telescoping Self-Locking ACME Screw-Jack Ship Lowering ---
    c.setFont("Helvetica-Bold", 10)
    c.drawString(ML, gy1 - 38, "FIG. 2B - 6-POD SELF-LOCKING ACME SCREW-JACK SHIP LOWERING (10-12 m)")

    gy2 = MB + 76
    c.setLineWidth(1.4)
    c.line(ML + 10, gy2, MR - 10, gy2)

    # Left: Caught Position (17-20 m)
    lx = ML + 115
    c.setFont("Helvetica-Bold", 8.5)
    c.drawCentredString(lx, gy2 + 235, "CAUGHT HEIGHT (17-20 m)")
    c.setLineWidth(1.2)
    c.rect(lx - 20, gy2 + 115, 40, 105, stroke=1, fill=0)
    c.drawCentredString(lx, gy2 + 165, "102")
    # Extended telescoping screw-jack columns (220)
    for s in (-1, 1):
        c.rect(lx + s * 42 - 5, gy2, 10, 150, stroke=1, fill=0)
        c.line(lx + s * 42, gy2 + 150, lx + s * 20, gy2 + 150)
        # Screw threads
        for ty in range(int(gy2 + 10), int(gy2 + 145), 10):
            c.line(lx + s * 42 - 4, ty, lx + s * 42 + 4, ty + 4)

    # Transition arrow
    arrow(c, lx + 72, gy2 + 145, lx + 148, gy2 + 145, lw=1.4)
    c.setFont("Helvetica", 7.8)
    c.drawCentredString(lx + 110, gy2 + 156, "LOWER 10-12 m")
    c.drawCentredString(lx + 110, gy2 + 130, "3.3-10.0 min")
    c.drawCentredString(lx + 110, gy2 + 118, "0.38g MARS / 0.165g MOON")

    # Right: Lowered Position (5-8 m)
    rx = MR - 115
    c.setFont("Helvetica-Bold", 8.5)
    c.drawCentredString(rx, gy2 + 235, "LOWERED FOR UNLOAD (JACK UP TO LAUNCH)")
    c.setLineWidth(1.2)
    c.rect(rx - 20, gy2 + 38, 40, 105, stroke=1, fill=0)
    c.drawCentredString(rx, gy2 + 88, "102")
    for s in (-1, 1):
        c.rect(rx + s * 42 - 6, gy2, 12, 74, stroke=1, fill=0)
        c.line(rx + s * 42, gy2 + 74, rx + s * 20, gy2 + 74)
        # Geared motor base (224)
        c.rect(rx + s * 42 - 11, gy2, 22, 16, stroke=1, fill=0)

    callout(c, lx + 47, gy2 + 95, lx + 82, gy2 + 78, "220", "ACME SCREW-JACK", "left")
    callout(c, rx + 53, gy2 + 8, rx + 25, gy2 - 20, "224", "6-POD GEARMOTOR (18-51 kW)", "right")
    c.setFont("Helvetica", 7.8)
    c.drawCentredString(cx, gy2 - 42, "MARS MID: 66.4 t-force SHIP (13.8 t-force/POD) | BUCKLING SF 15.6-125.8 | TIPPING SF 7.3-14.8")

    fig_caption(c, "FIG. 2")
    c.showPage()

def draw_sheet_3(c):
    header_sheet(c, 3, 11)
    cx = (ML + MR) / 2.0

    c.setFont("Helvetica-Bold", 10)
    c.drawString(ML, MT - 8, "FIG. 3A - MARS SINGLE-STARSHIP ORBITAL SELF-DEPLOY + 2-SHIP MOR RETURN")

    # 5-step flow across top half (Mars)
    y_m = MT - 135
    bw, bh = 82, 86
    gap = 12
    x0 = ML + 4
    steps_m = [
        ("302 AEROCAPTURE", ["STARSHIP ENTERS", "MARS ORBIT", "(19.5-29.7 t PODS", "= 26-34% BAY)"]),
        ("304 POD RELEASE", ["6 HIAD + CHUTE", "+ RETRO PODS", "ORBITAL RELAY", "+ VISION TRN"]),
        ("306 AUTO-DOCK", ["PODS CONVERGE", "LOCK 2-HALF /", "3-THIRD ARCH", "+ 35 DEG AUGERS"]),
        ("308 CATCH SHIP", ["SAME STARSHIP", "DEORBITS INTO", "CATCHER v2", "AT 17-20 m"]),
        ("310 MOR RETURN", ["UNLOAD BUILDERS", "LAUNCH TO LMO", "REFUEL AT ZBO", "TANKER -> EARTH"]),
    ]
    for i, (hdr, lns) in enumerate(steps_m):
        bx = x0 + i * (bw + gap)
        box(c, bx, y_m, bw, bh, [hdr] + lns, font_size=7.0)
        if i < 4:
            arrow(c, bx + bw, y_m + bh/2, bx + bw + gap, y_m + bh/2, lw=1.1, head=5)

    # Mars orbital arc diagram below steps
    c.setLineWidth(1.0)
    c.saveState()
    c.setDash(4, 3)
    c.arc(ML + 30, MT - 295, MR - 30, MT - 165, 15, 150)
    c.restoreState()
    c.setLineWidth(1.4)
    c.line(ML + 20, MT - 285, MR - 20, MT - 285)
    c.setFont("Helvetica", 8)
    c.drawCentredString(cx, MT - 252, "312: MARS ORBITAL RELAY & SOLAR ZBO DEPOT (0% BOIL-OFF, ZERO MARS SURFACE FUEL PLANT ON TRIP 1)")
    c.drawCentredString(cx, MT - 298, "MARS SURFACE: CATCHER v2 READY IN 1-2 SOLS -> SAME STARSHIP LANDS & UNLOADS 53.9-62.0 t SPARE BAY")

    # --- Bottom half: FIG. 3B - MOON SOLO TRIP-1 ROUND-TRIP ---
    y_l = MB + 125
    c.setFont("Helvetica-Bold", 10)
    c.drawString(ML, y_l + 115, "FIG. 3B - MOON SOLO SINGLE-STARSHIP TRIP-1 ROUND-TRIP")

    steps_l = [
        ("320 LLO ARRIVAL", ["REFUELED LUNAR", "STARSHIP IN LLO", "(15.0-22.8 t", "6 RETRO PODS)"]),
        ("322 RETRO DROP", ["PURE-RETRO", "PRECISION DROP", "NO HIAD/CHUTE", "VISION TRN"]),
        ("324 ANCHOR ARCH", ["2-HALF / 3-THIRD", "ARCH LOCKED", "AUGERS SF", "5.24-26.12"]),
        ("326 CATCH & UNLD", ["27-44x BLAST", "DROP -> RAW DIRT", "OK ON TRIP 1", "HOIST/JACKS"]),
        ("328 SOLO RETURN", ["LAUNCH OFF ARCH", "BACK TO LLO", "USES ONLY", "14-27% TANK"]),
    ]
    for i, (hdr, lns) in enumerate(steps_l):
        bx = x0 + i * (bw + gap)
        box(c, bx, y_l, bw, bh, [hdr] + lns, font_size=7.0)
        if i < 4:
            arrow(c, bx + bw, y_l + bh/2, bx + bw + gap, y_l + bh/2, lw=1.1, head=5)

    box(c, ML + 20, MB + 42, CW - 40, 56, [
        "330 FLEET MASS BREAKEVEN VS LANDING LEGS (3.5-6.0 t/SHIP)",
        "MOON BREAKEVEN: 4.1 SHIPS | MARS BREAKEVEN: 5.4 SHIPS | 100-SHIP NET SAVINGS: +426 to +431 t",
        "OPTIONAL SNAP-ON CERAMIC/BASALT HEXPAD KIT ADDED ONLY FOR 5+ LUNAR FLIGHTS OR MARS RETURN HUBS"
    ], font_size=7.8)

    fig_caption(c, "FIG. 3")
    c.showPage()

def draw_sheet_4(c):
    header_sheet(c, 4, 11)
    cx = (ML + MR) / 2.0

    c.setFont("Helvetica-Bold", 10)
    c.drawString(ML, MT - 8, "FIG. 4 - SOLAR ZBO ORBITAL TANKER / REFINERY 400 + FEEDSTOCK MINI-LANDER")

    # Orbital Tanker Assembly (top half)
    ty = MT - 170
    # Solar / HelioMesh #025 wings (402)
    c.setLineWidth(1.2)
    c.rect(ML + 12, ty + 20, 128, 52, stroke=1, fill=0)
    c.rect(MR - 140, ty + 20, 128, 52, stroke=1, fill=0)
    # Solar grid lines
    c.setLineWidth(0.5)
    for gx in range(24, 128, 20):
        c.line(ML + 12 + gx, ty + 20, ML + 12 + gx, ty + 72)
        c.line(MR - 140 + gx, ty + 20, MR - 140 + gx, ty + 72)
    c.line(ML + 12, ty + 46, ML + 140, ty + 46)
    c.line(MR - 140, ty + 46, MR - 12, ty + 46)

    # Central ZBO Tanker Hull (400)
    c.setLineWidth(1.6)
    c.rect(cx - 88, ty - 15, 176, 122, stroke=1, fill=0)
    # MLI Sunshield (404)
    c.saveState()
    c.setLineWidth(1.2)
    c.setDash(5, 2)
    c.rect(cx - 96, ty - 22, 192, 136, stroke=1, fill=0)
    c.restoreState()

    # Sub-blocks inside tanker
    box(c, cx - 78, ty + 62, 156, 36, ["406 ACTIVE CRYOCOOLERS", "12-32 kW -> 0% BOIL-OFF (6-24+ mo)"], font_size=7.4)
    box(c, cx - 78, ty + 18, 156, 36, ["408 ELECTROLYSIS / SABATIER", "14-45 t/yr (80-220 t/yr WITH HELIOMESH)"], font_size=7.2)
    box(c, cx - 78, ty - 10, 74, 22, ["410 ION/HALL SK", "10-20 yr LIFE"], font_size=6.8)
    box(c, cx + 4, ty - 10, 74, 22, ["412 DOCK PORT", "MOR REFUEL"], font_size=6.8)

    callout(c, ML + 65, ty + 72, ML + 10, ty + 112, "402", ">=300 m^2 SOLAR", "left")
    callout(c, cx + 96, ty + 100, cx + 150, ty + 118, "404", "MLI SUNSHIELD", "left")

    # Docked Reusable Feedstock-Harvester Mini-Lander Shuttle (420)
    my = MT - 330
    box(c, cx - 95, my, 190, 62, [
        "420 REUSABLE MINI-LANDER SHUTTLE",
        "HARVESTS H2O ICE / CO2 FEEDSTOCK ->",
        "RETURNS TO ZBO ORBITAL REFINERY"
    ], font_size=8.0)
    arrow(c, cx - 22, ty - 22, cx - 22, my + 62, lw=1.2)
    arrow(c, cx + 22, my + 62, cx + 22, ty - 22, lw=1.2)

    # Three Planetary Loops (Bottom half)
    by = MB + 55
    bw3 = 142
    gap3 = (CW - 3 * bw3) / 2.0
    box(c, ML, by, bw3, 145, [
        "430 LUNAR POLE LOOP",
        "HYDROLOX (>=450 s)",
        "NET SURPLUS:",
        "+3.73 to +8.95 t / CYCLE",
        "(+29-46 t w/ SURFACE",
        "ELECTROLYZER)",
        "METHALOX ALONE: NEG."
    ], font_size=7.4)
    box(c, ML + bw3 + gap3, by, bw3, 145, [
        "432 PHOBOS / DEIMOS",
        "CO-ORBITING DEPOT",
        "LOW-g HOPPER (<20 m/s)",
        "NET FEEDSTOCK RETURN:",
        "+17.9 to +29.4 t / TRIP",
        "90-98% MASS RETURN",
        "BYPASSES MARS WELL"
    ], font_size=7.4)
    box(c, ML + 2 * (bw3 + gap3), by, bw3, 145, [
        "434 MARS SURFACE",
        "ISRU BASE SHUTTLE",
        "REFUELS AT CATCHER v2",
        "DELIVERS TO LMO:",
        "+13.7 to +21.4 t / TRIP",
        "(DRY SURFACE HAUL",
        "IS NET-NEGATIVE)"
    ], font_size=7.4)

    arrow(c, cx - 60, my, ML + bw3/2, by + 145, lw=1.0)
    arrow(c, cx, my, ML + bw3 + gap3 + bw3/2, by + 145, lw=1.0)
    arrow(c, cx + 60, my, ML + 2*(bw3 + gap3) + bw3/2, by + 145, lw=1.0)

    fig_caption(c, "FIG. 4")
    c.showPage()

def draw_sheet_5(c):
    header_sheet(c, 5, 11)
    cx = (ML + MR) / 2.0

    # --- Top half: FIG. 5A - Shift-Rotating Builder Control Loop ---
    c.setFont("Helvetica-Bold", 10)
    c.drawString(ML, MT - 8, "FIG. 5A - AUTONOMOUS 50/50 SHIFT-ROTATING BUILDER CREWS")

    sy = MT - 130
    box(c, ML + 8, sy + 20, 118, 72, [
        "502 FULL-FLEET BOOT",
        "100% BOTS POWER ON",
        "15-30 min HEALTH CHECK",
        "VERIFY ACTUATORS/COMMS"
    ], font_size=7.4)
    box(c, ML + 162, sy + 44, 142, 54, [
        "504 GROUP A (50% BOTS)",
        "ACTIVE BUILD / COMPACT /",
        "SINTER (50% THERMAL DUTY)"
    ], font_size=7.4)
    box(c, ML + 162, sy - 22, 142, 54, [
        "506 GROUP B (50% BOTS)",
        "HIBERNATE / COOL / CHARGE",
        "(47.5% PEAK POWER CUT)"
    ], font_size=7.4)
    box(c, MR - 132, sy + 12, 124, 80, [
        "508 SHIFT HANDOFF",
        "ON SUNSET OR LOW SoC:",
        "SWAP A <-> B",
        "BATTERY LIFE: 2.23-2.91x",
        "AVAIL: 99.90-100.0%"
    ], font_size=7.3)

    arrow(c, ML + 126, sy + 64, ML + 162, sy + 70, lw=1.1)
    arrow(c, ML + 126, sy + 44, ML + 162, sy + 12, lw=1.1)
    arrow(c, ML + 304, sy + 70, MR - 132, sy + 62, lw=1.1)
    arrow(c, MR - 132, sy + 32, ML + 304, sy + 8, lw=1.1)
    # Swap arrows between A and B
    arrow(c, ML + 225, sy + 44, ML + 225, sy + 32, lw=0.9, head=4)
    arrow(c, ML + 242, sy + 32, ML + 242, sy + 44, lw=0.9, head=4)

    # --- Bottom half: FIG. 5B - Compacted-Fill + 3-5 cm Sintered-Crust Habitat ---
    c.setFont("Helvetica-Bold", 10)
    c.drawString(ML, MT - 205, "FIG. 5B - SOIL-PROBED COMPACTED-FILL / 3-5 cm SINTERED-CRUST HABITAT")

    hy = MB + 120
    c.setLineWidth(1.5)
    c.line(ML + 10, hy, MR - 10, hy)

    # Outer sintered crust arc (526)
    c.setLineWidth(3.0)
    c.arc(cx - 120, hy - 120, cx + 120, hy + 120, 0, 180)
    # Compacted regolith fill zone (524) with 15-20 cm horizontal lift lines
    c.setLineWidth(1.0)
    c.arc(cx - 108, hy - 108, cx + 108, hy + 108, 0, 180)
    c.setLineWidth(0.5)
    for ly in range(int(hy + 14), int(hy + 104), 14):
        dy = ly - hy
        dx_out = math.sqrt(max(0, 108**2 - dy**2))
        dx_in = math.sqrt(max(0, 74**2 - dy**2)) if dy < 74 else 0
        if dx_in > 0:
            c.line(cx - dx_out, ly, cx - dx_in, ly)
            c.line(cx + dx_in, ly, cx + dx_out, ly)
        else:
            c.line(cx - dx_out, ly, cx + dx_out, ly)

    # Collapsible/inflatable inner habitat frame (520)
    c.setLineWidth(1.8)
    c.arc(cx - 74, hy - 74, cx + 74, hy + 74, 0, 180)
    c.setFont("Helvetica-Bold", 8.5)
    c.drawCentredString(cx, hy + 28, "520 INNER HABITAT")
    c.setFont("Helvetica", 7.8)
    c.drawCentredString(cx, hy + 16, "FRAME (1.8-3.2 t)")

    # Builder bots on left (P-Now 530) and right (P-Full spiders 532)
    box(c, ML + 6, hy + 6, 92, 46, ["530 TIER P-NOW", "OPTIMUS / ROVERS", "+ GANTRY HEAD"], font_size=7.0)
    box(c, MR - 98, hy + 6, 92, 46, ["532 TIER P-FULL", "SPIDER / CLIMBER", "BUILDER BOTS"], font_size=7.0)

    # Callouts on dome
    callout(c, cx - 85, hy + 84, ML + 102, hy + 144, "526", "3-5 cm SINTERED CRUST (92-95% LESS MELT)", "left")
    callout(c, cx + 88, hy + 46, cx + 112, hy + 96, "524", "15-20 cm LIFTS", "left")
    callout(c, cx - 102, hy + 24, ML + 10, hy + 98, "522", "SOIL PROBE (86-92%)", "left")

    # Summary power/schedule box at bottom
    box(c, ML + 12, MB + 38, CW - 24, 62, [
        "534 COMPACTED-FILL, TRIP-1 SOLAR & LUNAR-NIGHT STORAGE: VERIFIED SCHEDULE (90.3-93.5% ENERGY CUT)",
        "50-75 kW TRIP-1 ROLL-OUT SOLAR (3.2-3.8 t) + 240-600 kWh LUNAR-NIGHT STORAGE (1.8-3.0 t)",
        "MARS: 677/108/12 SOLS (P-NOW) | 546/93/11 SOLS (P-FULL) -> ALL PASS 760-SOL WINDOW | MOON: 6-343 DAYS"
    ], font_size=7.5)

    fig_caption(c, "FIG. 5")
    c.showPage()

def draw_sheet_6(c):
    header_sheet(c, 6, 11)
    cx = (ML + MR) / 2.0

    c.setFont("Helvetica-Bold", 10)
    c.drawString(ML, MT - 8, "FIG. 6 - THREE-TIER CUSTOMER MATRIX & CROSS-SYSTEM TIE-INS")

    # Top hub box (600)
    box(c, ML + 20, MT - 96, CW - 40, 68, [
        "600 CATCHER v2 CORE ARCHITECTURE - FITS IN ONE CARGO STARSHIP",
        "SPLIT ARCH (2-HALF / 3-THIRD) + COMPLETE SPLIT-ARCH SUITE + DUAL UNLOADING + SHIFT BUILDERS",
        "ALL 4 MANIFESTS LEAVE 51.6-63.0 t SPARE OF 100 t FLOOR (MARS & MOON)"
    ], font_size=8.0)

    # 4 Customer Tier Boxes (2x2 grid)
    tw = (CW - 20) / 2.0
    th = 132
    y_row1 = MT - 262
    y_row2 = MT - 418

    box(c, ML, y_row1, tw, th, [
        "610 TIER C - NASA (CIVIL BASELINE)",
        "MARS TRIP-1: 40.26 t (59.74 t SPARE)",
        "MOON TRIP-1: 36.96 t (63.04 t SPARE)",
        "- 2-HALF / 3-THIRD ARCH + 35 DEG AUGERS",
        "- +/-0.4 m BUMPERS + ARCH CABLE HOIST",
        "- 8-12 BOTS + LOADOUTS + 1-3 MEDICS",
        "- SHIFT-ROTATING COMPACTED-CRUST HAB"
    ], font_size=7.4)

    box(c, ML + tw + 20, y_row1, tw, th, [
        "620 TIER H - HEAVY COMMERCIAL HUB",
        "MARS TRIP-1: 48.36 t (51.64 t SPARE)",
        "MOON TRIP-1: 44.76 t (55.24 t SPARE)",
        "- HIGH-CYCLE RETURN-LAUNCH MOUNT",
        "- TRIP-1 SNAP-ON CERAMIC/BASALT HEXPAD",
        "- DUAL UNLOADING (HOIST + 6-POD JACKS)",
        "- SOLAR ZBO DEPOT + MOR + SHUTTLE"
    ], font_size=7.4)

    box(c, ML, y_row2, tw, th, [
        "630 TIER P-NOW - SPACEX (TODAY'S BOTS)",
        "MARS TRIP-1: 42.76 t (57.24 t SPARE)",
        "MOON TRIP-1: 39.46 t (60.54 t SPARE)",
        "- COMPLETE SPLIT-ARCH + DUAL UNLOADING",
        "- 8-12 EXISTING BOTS + 1-3 MEDICS + LOADOUTS",
        "- HELIOMESH ZBO REFINERY (80-220 t/yr)",
        "- HYDROLOX LUNAR + PHOBOS HOPPER"
    ], font_size=7.4)

    box(c, ML + tw + 20, y_row2, tw, th, [
        "640 TIER P-FULL - SPACEX (SPIDERS)",
        "MARS TRIP-1: 41.78 t (58.22 t SPARE)",
        "MOON TRIP-1: 38.48 t (61.52 t SPARE)",
        "- FULL TOP-END SPACEX ARCHITECTURE",
        "- 8-12 SPIDER BOTS + 1-3 SPIDER MEDICS",
        "  IN 50/50 SHIFT ROTATION",
        "- FULL CROSS-SYSTEM TIE-INS"
    ], font_size=7.4)

    # Connectors from 600 to tiers
    arrow(c, ML + tw/2, MT - 96, ML + tw/2, y_row1 + th, lw=1.0)
    arrow(c, ML + tw + 20 + tw/2, MT - 96, ML + tw + 20 + tw/2, y_row1 + th, lw=1.0)
    arrow(c, ML + tw/2, y_row1, ML + tw/2, y_row2 + th, lw=0.9)
    arrow(c, ML + tw + 20 + tw/2, y_row1, ML + tw + 20 + tw/2, y_row2 + th, lw=0.9)

    # Bottom Cross-Portfolio Tie-Ins Bar (650)
    box(c, ML, MB + 44, CW, 118, [
        "650 CROSS-SYSTEM TIE-INS",
        "- ADAPTIVE LOW-HEAT SKINS & PLUME THERMAL SHIELDING",
        "- VOLUMETRIC BAY PACKING & CONTAINER-AS-RACK PODS",
        "- STORM-SHELTER HULLING & MULTI-STORE ENERGY CONVERSION",
        "- FIXED-SHAPER SELF-RESHAPING REGOLITH / FLUID CONDUITS",
        "- COMPOUND EYE-LIKE WIDE-VIEW SENSING FOR AUTONOMOUS TRN & DOCKING",
        "- HELIOMESH SOLAR ARRAY FOR ORBITAL ZBO REFINERY | SPIDER / CLIMBER BUILDERS"
    ], font_size=7.4)

    arrow(c, ML + tw/2, y_row2, ML + tw/2, MB + 162, lw=1.0)
    arrow(c, ML + tw + 20 + tw/2, y_row2, ML + tw + 20 + tw/2, MB + 162, lw=1.0)

    fig_caption(c, "FIG. 6")
    c.showPage()


def draw_sheet_7(c):
    header_sheet(c, 7, 11)
    cx = (ML + MR) / 2.0

    # --- Top half: FIG. 7A - 1-3 Dedicated Multi-Arm Medic / Repair Bots ---
    c.setFont("Helvetica-Bold", 10)
    c.drawString(ML, MT - 8, "FIG. 7A - DEDICATED MULTI-ARM MEDIC / REPAIR FLEET 700 (1-3 UNITS) & MUTUAL REPAIR")

    # Left: Existing-bot medic (702) & Spider/climber medic (704)
    y_top = MT - 134
    box(c, ML + 4, y_top + 48, 178, 66, [
        "702 EXISTING-BOT MEDIC (C / H / P-NOW)",
        "DUAL-ARM HUMANOID OR TRACKED ROVER",
        "706: 2-3 ARTICULATED REPAIR ARMS",
        "708: 40-120 kg TOOL & SPARES BAY",
        "SYS MASS: 0.86-2.09 t (MID 1.45 t)"
    ], font_size=7.0)
    box(c, ML + 4, y_top - 26, 178, 66, [
        "704 SPIDER / CLIMBER MEDIC (P-FULL)",
        "MULTI-LEGGED ARCH / REGOLITH CLIMBER",
        "706: 2-4 ARMS (LIFT + PRECISION)",
        "708: DORSAL/VENTRAL TOOL & SPARES BAY",
        "SYS MASS: 0.82-1.98 t (MID 1.37 t)"
    ], font_size=7.0)

    # Center: Central Spares Pallet (710) & Mutual Medic-to-Medic Loop (714)
    box(c, ML + 200, y_top + 48, 134, 66, [
        "710 CENTRAL SPARES PALLET",
        "0.60-1.20 t MODULAR SPARES:",
        "- ACTUATORS / BEARINGS / SEALS",
        "- SWAPPABLE BATTERY PACKS",
        "- TORQUE / DUST / PATCH TOOLS"
    ], font_size=6.9)
    box(c, ML + 200, y_top - 26, 134, 66, [
        "714 MUTUAL MEDIC REPAIR",
        "ACTIVE WHEN >= 2 MEDICS",
        "ELIMINATES SINGLE-POINT FAIL",
        "300-SOL BUILDER UPTIME:",
        "41.2% -> 96.8% (MID) | 99.0% (BEST)"
    ], font_size=6.9)

    # Right: Off-shift servicing of 50/50 builders (712)
    box(c, MR - 134, y_top - 26, 130, 140, [
        "712 OFF-SHIFT SERVICING",
        "SERVICES 8-12 BUILDERS",
        "DURING 50/50 HIBERNATION",
        "& CHARGING WINDOW:",
        "- ZERO ACTIVE DOWNTIME",
        "- FIELD RECOVERY",
        "- DUST / SEAL / PACK SWAP",
        "- POWER: 0.95-1.35 kW",
        "  (1.8-2.2% TRIP-1 SOLAR)",
        "- MTTR: 1.5-4.5 HOURS"
    ], font_size=6.9)

    # Arrows for FIG. 7A
    arrow(c, ML + 182, y_top + 81, ML + 200, y_top + 81, lw=1.0)
    arrow(c, ML + 182, y_top + 7, ML + 200, y_top + 7, lw=1.0)
    arrow(c, ML + 334, y_top + 81, MR - 134, y_top + 81, lw=1.0)
    arrow(c, ML + 334, y_top + 7, MR - 134, y_top + 7, lw=1.0)
    # Mutual loop arrows between 710/714
    arrow(c, ML + 260, y_top + 48, ML + 260, y_top + 40, lw=0.9, head=4)
    arrow(c, ML + 274, y_top + 40, ML + 274, y_top + 48, lw=0.9, head=4)

    # --- Bottom half: FIG. 7B - Modular Builder Loadouts & Shared Quick-Change Couplers ---
    c.setFont("Helvetica-Bold", 10)
    c.drawString(ML, MT - 208, "FIG. 7B - MODULAR BUILDER LOADOUTS (8-12 BOTS) & SHARED QUICK-CHANGE COUPLERS")

    # Top bar: Shared Standardized Interface (732)
    box(c, ML + 10, MT - 270, CW - 20, 46, [
        "732 SHARED STANDARDIZED QUICK-CHANGE TOOL / ACTUATOR COUPLERS & DUST-SEALED BATTERY INTERFACE",
        "IDENTICAL MECHANICAL / POWER / DATA COUPLER ACROSS ALL 8-12 BUILDERS AND 1-3 MEDIC BOTS (8-14 kg/BOT)"
    ], font_size=7.3)

    # 2x3 grid of modular loadout elements (720)
    bw = (CW - 32) / 3.0
    bh = 82
    y_r1 = MT - 374
    y_r2 = MT - 472

    box(c, ML + 6, y_r1, bw, bh, [
        "722 REGOLITH SCOOP",
        "& ONBOARD HOPPER",
        "MASS: 35-55 kg / BOT",
        "POWER: 0.35-0.55 kW",
        "FILL & BAG TRANSPORT"
    ], font_size=7.0)
    box(c, ML + 16 + bw, y_r1, bw, bh, [
        "724 SOIL PROBE &",
        "PLATE COMPACTOR",
        "MASS: 22-35 kg / BOT",
        "POWER: 0.40-0.65 kW",
        "15-20 cm LIFTS (86-92%)"
    ], font_size=7.0)
    box(c, ML + 26 + 2*bw, y_r1, bw, bh, [
        "726 3-5 cm CRUST",
        "SINTERING HEAD",
        "MASS: 28-45 kg / BOT",
        "POWER: 1.25-2.20 kW",
        "MW / LASER / SOLAR"
    ], font_size=7.0)

    box(c, ML + 6, y_r2, bw, bh, [
        "728 AUGER / DRIVER",
        "& GRADING LiDAR",
        "MASS: 14-24 kg / BOT",
        "POWER: 0.20-0.35 kW",
        "FRAME & ARCH ANCHORS"
    ], font_size=7.0)
    box(c, ML + 16 + bw, y_r2, bw, bh, [
        "730 DUST-SEALED",
        "SWAPPABLE BATTERY",
        "MASS: 24-38 kg / BOT",
        "ENERGY: 4.2-6.0 kWh",
        "2.6-5.7 h MECH RUNTIME"
    ], font_size=7.0)
    box(c, ML + 26 + 2*bw, y_r2, bw, bh, [
        "720 LOADOUT SUMMARY",
        "PER BOT: 131-211 kg",
        "CHASSIS UTIL: 52-80%",
        "FLEET + 25% RESERVE:",
        "1.97-2.11 t (PASSES)"
    ], font_size=7.0)

    # Arrows from 732 down into grid
    for col in range(3):
        xc = ML + 6 + col * (bw + 10) + bw / 2.0
        arrow(c, xc, MT - 270, xc, y_r1 + bh, lw=0.9)
        arrow(c, xc, y_r1, xc, y_r2 + bh, lw=0.8)

    # Bottom summary banner
    box(c, ML + 10, MB + 42, CW - 20, 48, [
        "ALL 4 TRIP-1 CUSTOMER MANIFESTS (INCL. CATCHER V2 + LOADOUTS + 1-3 MEDICS + SPARES) FIT ONE 100 t STARSHIP:",
        "NASA C: 40.26/36.96 t | HEAVY H: 48.36/44.76 t | SPACEX P-NOW: 42.76/39.46 t | SPACEX P-FULL: 41.78/38.48 t (MARS/MOON)"
    ], font_size=7.2)

    fig_caption(c, "FIG. 7")
    c.showPage()



def draw_sheet_8(c):
    header_sheet(c, 8, 11)
    cx = (ML + MR) / 2.0

    # --- Top half: FIG. 8A - Reusable Feedstock-Harvester Mini-Lander Shuttle (Parts & Sub-Assemblies) ---
    c.setFont("Helvetica-Bold", 9.6)
    c.drawString(ML, MT - 8, "FIG. 8A - REUSABLE FEEDSTOCK-HARVESTER MINI-LANDER SHUTTLE (PARTS & SUB-ASSEMBLIES)")

    gy = MT - 308
    c.saveState()
    c.setLineWidth(1.2)
    c.line(ML + 40, gy, MR - 40, gy)
    c.setLineWidth(0.5)
    for hx in range(int(ML + 46), int(MR - 44), 14):
        c.line(hx, gy, hx - 6, gy - 7)
    c.restoreState()

    hull_w, hull_h = 112, 118
    hull_x = cx - hull_w / 2.0
    hull_y = gy + 66
    c.saveState()
    c.setLineWidth(1.5)
    c.roundRect(hull_x, hull_y, hull_w, hull_h, 6, stroke=1, fill=0)

    # Internal MLI-insulated LH2/LOX cryo tanks (806)
    c.setLineWidth(1.0)
    c.setDash(3, 2)
    c.roundRect(hull_x + 10, hull_y + 58, 42, 48, 8, stroke=1, fill=0)
    c.roundRect(hull_x + 60, hull_y + 58, 42, 48, 8, stroke=1, fill=0)
    c.setDash()
    c.setFont("Helvetica", 6.8)
    c.drawCentredString(hull_x + 31, hull_y + 80, "LH2")
    c.drawCentredString(hull_x + 81, hull_y + 80, "LOX")

    # Sealed modular ice/regolith feedstock canisters (810) in lower bay
    c.setLineWidth(1.1)
    c.rect(hull_x + 14, hull_y + 10, 38, 38, stroke=1, fill=0)
    c.rect(hull_x + 60, hull_y + 10, 38, 38, stroke=1, fill=0)
    c.setFont("Helvetica", 6.4)
    c.drawCentredString(hull_x + 33, hull_y + 27, "ICE/REG")
    c.drawCentredString(hull_x + 79, hull_y + 27, "CANISTER")

    # Top axial active docking collar & dual propellant/feedstock umbilical (816)
    c.setLineWidth(1.3)
    c.rect(cx - 24, hull_y + hull_h, 48, 18, stroke=1, fill=0)
    c.rect(cx - 14, hull_y + hull_h + 18, 28, 10, stroke=1, fill=0)
    c.line(cx, hull_y + hull_h + 28, cx, hull_y + hull_h + 40)

    # Autonomous TRN optical/LiDAR sensor ring & avionics (812)
    c.setLineWidth(1.1)
    c.rect(hull_x + 6, hull_y + hull_h - 14, hull_w - 12, 12, stroke=1, fill=0)
    c.circle(hull_x + 22, hull_y + hull_h - 8, 3, stroke=1, fill=1)
    c.circle(hull_x + hull_w - 22, hull_y + hull_h - 8, 3, stroke=1, fill=1)

    # Deployable solar wings (814) left & right
    c.setLineWidth(1.1)
    c.rect(hull_x - 86, hull_y + 72, 82, 24, stroke=1, fill=0)
    c.rect(hull_x + hull_w + 4, hull_y + 72, 82, 24, stroke=1, fill=0)
    for sx in range(1, 4):
        c.line(hull_x - 86 + sx * 20.5, hull_y + 72, hull_x - 86 + sx * 20.5, hull_y + 96)
        c.line(hull_x + hull_w + 4 + sx * 20.5, hull_y + 72, hull_x + hull_w + 4 + sx * 20.5, hull_y + 96)
    c.line(hull_x - 86, hull_y + 84, hull_x - 4, hull_y + 84)
    c.line(hull_x + hull_w + 4, hull_y + 84, hull_x + hull_w + 86, hull_y + 84)

    # Deep-throttling hydrolox main engine nozzle + RCS pods (804)
    p = c.beginPath()
    p.moveTo(cx - 12, hull_y)
    p.lineTo(cx - 22, hull_y - 30)
    p.lineTo(cx + 22, hull_y - 30)
    p.lineTo(cx + 12, hull_y)
    p.close()
    c.setLineWidth(1.3)
    c.drawPath(p, stroke=1, fill=0)
    c.rect(hull_x - 7, hull_y + 44, 7, 12, stroke=1, fill=0)
    c.rect(hull_x + hull_w, hull_y + 44, 7, 12, stroke=1, fill=0)

    # Heated rotary auger/corer & vibratory scoop (808)
    c.setLineWidth(1.2)
    c.rect(cx + 28, gy - 16, 10, hull_y - gy + 26, stroke=1, fill=0)
    for ay in range(int(gy - 12), int(gy + 34), 7):
        c.line(cx + 25, ay, cx + 41, ay + 4)
    c.line(hull_x + 22, hull_y + 8, cx - 34, gy + 12)
    c.rect(cx - 46, gy + 2, 18, 12, stroke=1, fill=0)

    # Foldable 4-leg shock-absorbing landing gear + wide footpads / Phobos harpoons (802)
    c.setLineWidth(1.6)
    c.line(hull_x + 4, hull_y + 30, hull_x - 56, gy + 4)
    c.line(hull_x + 16, hull_y + 8, hull_x - 36, gy + 24)
    c.line(hull_x + hull_w - 4, hull_y + 30, hull_x + hull_w + 56, gy + 4)
    c.line(hull_x + hull_w - 16, hull_y + 8, hull_x + hull_w + 36, gy + 24)
    c.rect(hull_x - 72, gy, 30, 5, stroke=1, fill=0)
    c.rect(hull_x + hull_w + 42, gy, 30, 5, stroke=1, fill=0)
    c.setLineWidth(1.0)
    c.line(hull_x - 57, gy, hull_x - 57, gy - 14)
    c.line(hull_x + hull_w + 57, gy, hull_x + hull_w + 57, gy - 14)
    c.restoreState()

    # Crisp non-overlapping callouts for FIG. 8A
    callout(c, cx + 10, hull_y + hull_h + 24, cx + 82, hull_y + hull_h + 36, "816", "AXIAL DOCK & UMBILICAL", "left")
    callout(c, hull_x + hull_w - 12, hull_y + hull_h - 8, cx + 82, hull_y + hull_h + 14, "812", "TRN OPTICAL / LiDAR", "left")
    callout(c, hull_x + hull_w + 55, hull_y + 84, cx + 124, hull_y + 104, "814", "DEPLOYABLE SOLAR", "left")
    callout(c, hull_x + 92, hull_y + 80, cx + 92, hull_y + 52, "806", "MLI LH2/LOX TANKS", "left")
    callout(c, hull_x + 96, hull_y + 24, cx + 92, hull_y + 24, "810", "SEALED CANISTERS", "left")
    callout(c, cx + 36, gy + 16, cx + 92, gy + 36, "808", "AUGER & SCOOP", "left")
    callout(c, hull_x + hull_w + 56, gy + 2, cx + 106, gy - 18, "802", "4-LEG GEAR / ANCHOR", "left")

    callout(c, hull_x + 6, hull_y + 108, cx - 82, hull_y + hull_h + 26, "800", "MINI-LANDER HULL", "right")
    callout(c, cx - 18, hull_y - 18, cx - 82, hull_y - 16, "804", "HYDROLOX >=450s + RCS", "right")

    box(c, ML + 4, gy - 62, CW - 8, 34, [
        "KEY SPECS: HYDROLOX Isp >= 450 s | LUNAR POLAR-ICE NET: +3.73 TO +8.95 t/CYCLE (+29-46 t W/ SURF. ELECTROLYZER)",
        "PHOBOS/DEIMOS HOPPER NET: +17.9 TO +29.4 t/TRIP (90-98% RETURN) | MARS ISRU SHUTTLE: +13.7 TO +21.4 t/TRIP"
    ], font_size=6.8)

    # --- Bottom half: FIG. 8B - Stowed-to-Deployed Assembly & Closed-Loop Shuttle Sequence ---
    y8b = MB + 240
    c.setFont("Helvetica-Bold", 9.6)
    c.drawString(ML, y8b + 12, "FIG. 8B - STOWED-TO-DEPLOYED ASSEMBLY & CLOSED-LOOP ZBO SHUTTLE SEQUENCE")

    bw = (CW - 40) / 5.0
    bh = 112
    yb = MB + 116
    steps8 = [
        ("820 STOWED", ["FOLDED IN TRIP-1", "STARSHIP BAY:", "LEGS, WINGS &", "AUGER TUCKED", "IN VOLUMETRIC", "RACK ENVELOPE"]),
        ("822 DEPLOY", ["ORBITAL RELEASE", "FROM SHIP BAY:", "UNFOLD 4 LEGS,", "SOLAR WINGS &", "LOCK TRN RING", "SELF-CHECK OK"]),
        ("824 ZBO DOCK", ["MATE COLLAR 816", "TO ZBO TANKER:", "QUICK-DISCONNECT", "LH2/LOX REFILL", "& EMPTY CANISTER", "LATCH CHECK"]),
        ("826 HARVEST", ["TRN DESCENT TO", "POLE OR PHOBOS:", "ANCHOR PADS 802,", "HEATED AUGER 808", "FILLS SEALED", "CANISTERS 810"]),
        ("828 TRANSFER", ["ASCENT TO ORBIT", "& DOCK AT 412:", "TRANSFER ICE/CO2", "TO PROCESSOR 408,", "REFILL CRYOGEN,", "REPEAT CYCLE"]),
    ]
    for i, (hdr, lines) in enumerate(steps8):
        bx = ML + i * (bw + 10)
        box(c, bx, yb, bw, bh, [hdr] + lines, font_size=6.4)
        if i < 4:
            arrow(c, bx + bw, yb + bh / 2.0, bx + bw + 10, yb + bh / 2.0, lw=1.0, head=4)

    c.saveState()
    c.setLineWidth(1.0)
    x_end = ML + 4 * (bw + 10) + bw / 2.0
    x_loop = ML + 2 * (bw + 10) + bw / 2.0
    c.line(x_end, yb, x_end, yb - 24)
    c.line(x_end, yb - 24, x_loop, yb - 24)
    arrow(c, x_loop, yb - 24, x_loop, yb, lw=1.0, head=5)
    c.setFont("Helvetica-Bold", 7.2)
    c.drawCentredString((x_end + x_loop) / 2.0, yb - 36, "CONTINUOUS CLOSED-LOOP REUSABLE SHUTTLE CYCLE (10-20 YR DEPOT LIFE)")
    c.restoreState()

    fig_caption(c, "FIG. 8")
    c.showPage()


def draw_sheet_9(c):
    header_sheet(c, 9, 11)
    cx = (ML + MR) / 2.0

    # --- Top half: FIG. 9A - Modular Regolith Builder Robot (Parts & Loadout Sub-Assembly) ---
    c.setFont("Helvetica-Bold", 9.6)
    c.drawString(ML, MT - 8, "FIG. 9A - MODULAR REGOLITH BUILDER ROBOT (DUAL TRACK PARTS & LOADOUT SUB-ASSEMBLY)")

    gy = MT - 285
    c.saveState()
    c.setLineWidth(1.1)
    c.line(ML + 8, gy, MR - 8, gy)

    lx = ML + 128
    c.setFont("Helvetica-Bold", 8.0)
    c.drawCentredString(lx, MT - 28, "TRACK A: EXISTING ROVER / HUMANOID BUILDER (902)")
    c.setLineWidth(1.4)
    c.roundRect(lx - 58, gy + 4, 116, 22, 9, stroke=1, fill=0)
    for wx in (-42, -14, 14, 42):
        c.circle(lx + wx, gy + 15, 7, stroke=1, fill=0)
    c.rect(lx - 46, gy + 26, 92, 54, stroke=1, fill=0)
    c.setLineWidth(1.0)
    c.rect(lx - 40, gy + 34, 34, 32, stroke=1, fill=0)
    c.setFont("Helvetica", 6.2)
    c.drawCentredString(lx - 23, gy + 48, "4.2-6kWh")
    c.rect(lx + 2, gy + 42, 38, 34, stroke=1, fill=0)
    c.drawCentredString(lx + 21, gy + 57, "HOPPER")
    c.setLineWidth(1.2)
    c.line(lx - 24, gy + 80, lx - 24, gy + 124)
    c.rect(lx - 38, gy + 124, 28, 12, stroke=1, fill=0)
    c.line(lx + 46, gy + 64, lx + 82, gy + 92)
    c.circle(lx + 82, gy + 92, 5, stroke=1, fill=1)
    c.line(lx + 82, gy + 92, lx + 102, gy + 54)
    c.rect(lx + 96, gy + 44, 12, 10, stroke=1, fill=1)
    p = c.beginPath()
    p.moveTo(lx + 102, gy + 44)
    p.lineTo(lx + 120, gy + 26)
    p.lineTo(lx + 106, gy + 14)
    p.lineTo(lx + 94, gy + 30)
    p.close()
    c.drawPath(p, stroke=1, fill=0)
    c.line(lx - 46, gy + 34, lx - 78, gy + 16)
    c.rect(lx - 96, gy + 4, 28, 10, stroke=1, fill=0)
    c.line(lx - 82, gy + 4, lx - 82, gy - 12)

    rx = MR - 126
    c.setFont("Helvetica-Bold", 8.0)
    c.drawCentredString(rx, MT - 28, "TRACK B: SPIDER / CLIMBER BUILDER (904)")
    c.setLineWidth(1.4)
    c.roundRect(rx - 38, gy + 54, 76, 40, 8, stroke=1, fill=0)
    c.setFont("Helvetica", 6.5)
    c.drawCentredString(rx, gy + 72, "SPIDER CHASSIS")
    for side in (-1, 1):
        for off_x, knee_x, foot_x in [(18, 48, 66), (30, 68, 86), (8, 34, 46)]:
            c.setLineWidth(1.2)
            c.line(rx + side * off_x, gy + 60, rx + side * knee_x, gy + 80)
            c.circle(rx + side * knee_x, gy + 80, 3.2, stroke=1, fill=1)
            c.line(rx + side * knee_x, gy + 80, rx + side * foot_x, gy + 2)
    c.rect(rx - 22, gy + 94, 44, 14, stroke=1, fill=0)
    c.line(rx + 28, gy + 94, rx + 28, gy + 124)
    c.rect(rx + 16, gy + 124, 24, 10, stroke=1, fill=0)
    c.rect(rx - 8, gy + 44, 16, 10, stroke=1, fill=1)
    c.setLineWidth(1.2)
    c.rect(rx - 22, gy + 22, 44, 22, stroke=1, fill=0)
    c.setFont("Helvetica", 6.2)
    c.drawCentredString(rx, gy + 31, "SINTER HEAD")
    c.setDash(2, 2)
    c.line(rx - 12, gy + 22, rx - 20, gy + 2)
    c.line(rx, gy + 22, rx, gy + 2)
    c.line(rx + 12, gy + 22, rx + 20, gy + 2)
    c.setDash()
    c.restoreState()

    callout(c, lx - 24, gy + 130, lx - 44, gy + 152, "918", "LiDAR / AUGER", "right")
    callout(c, lx - 36, gy + 50, lx - 58, gy + 106, "910", "SWAP BATT", "right")
    callout(c, lx - 84, gy + 8, ML + 12, gy - 26, "914", "PROBE & COMPACTOR", "left")
    callout(c, lx + 16, gy + 26, lx + 20, gy - 26, "900", "CHASSIS", "left")
    callout(c, lx + 82, gy + 92, lx + 26, gy + 152, "906", "SEALED ACTUATORS", "left")
    callout(c, lx + 102, gy + 49, lx + 78, gy + 122, "908", "QUICK COUPLER", "left")
    callout(c, lx + 112, gy + 24, lx + 96, gy - 26, "912", "SCOOP & HOPPER", "left")

    callout(c, rx + 48, gy + 80, rx + 76, gy + 152, "906", "HARMONIC JOINTS", "right")
    callout(c, rx, gy + 32, rx - 10, gy - 26, "916", "3-5 cm SINTER HEAD", "left")

    box(c, ML + 4, gy - 84, CW - 8, 42, [
        "BUILDER LOADOUT (8-12 BOTS, 131-211 kg/BOT, 1.97-2.11 t FLEET + 25% RESERVE, 52.4-79.6% PAYLOAD UTIL):",
        "912 SCOOP/HOPPER 35-55 kg | 914 PROBE/COMPACTOR 22-35 kg | 916 SINTER HEAD 28-45 kg | 918 AUGER/LiDAR 14-24 kg",
        "910 SWAP BATTERY 24-38 kg (4.2-6.0 kWh, 2.6-5.7 h) | 908 SHARED QUICK-CHANGE COUPLER 8-14 kg (IDENTICAL TO MEDICS)"
    ], font_size=6.5)

    # --- Bottom half: FIG. 9B - Stowed-to-Deployed Assembly & Quick-Change Loadout Sequence ---
    y9b = MB + 216
    c.setFont("Helvetica-Bold", 9.6)
    c.drawString(ML, y9b + 12, "FIG. 9B - BUILDER STOWED-TO-DEPLOYED ASSEMBLY & QUICK-CHANGE LOADOUT SEQUENCE")

    bw = (CW - 40) / 5.0
    bh = 108
    yb = MB + 94
    steps9 = [
        ("920 STOWED", ["8-12 BOTS + 25%", "RESERVE LOADOUT", "KITS PACKED IN", "SPARE TRIP-1", "STARSHIP BAY", "(1.97-2.11 t)"]),
        ("922 UNLOAD", ["LOWERED DOWN", "OPEN CORRIDOR", "VIA ARCH HOIST", "204 OR 6-POD", "SCREW-JACKS 220", "(ZERO RAMP)"]),
        ("924 CHECK", ["100% FLEET", "STARTUP CHECK", "(15-30 MIN):", "ACTUATORS 906,", "LiDAR 918 &", "COMMS VERIFIED"]),
        ("926 ATTACH", ["LATCH MODULAR", "TOOLS AT 908:", "GROUP A ACTIVE", "EXCAVATE/COMPACT", "/SINTER 3-5 cm", "(50/50 SHIFT)"]),
        ("928 ROTATE", ["GROUP B COOLS,", "RECHARGES 910", "& SWAPS TOOLS;", "-47.5% PEAK kW,", "2.2-2.9x BATT", "CYCLE LIFE"]),
    ]
    for i, (hdr, lines) in enumerate(steps9):
        bx = ML + i * (bw + 10)
        box(c, bx, yb, bw, bh, [hdr] + lines, font_size=6.4)
        if i < 4:
            arrow(c, bx + bw, yb + bh / 2.0, bx + bw + 10, yb + bh / 2.0, lw=1.0, head=4)

    fig_caption(c, "FIG. 9")
    c.showPage()


def draw_sheet_10(c):
    header_sheet(c, 10, 11)
    cx = (ML + MR) / 2.0

    # --- Top half: FIG. 10A - Dedicated Multi-Arm Medic / Repair Robot (Parts & Onboard Bay Sub-Assembly) ---
    c.setFont("Helvetica-Bold", 9.6)
    c.drawString(ML, MT - 8, "FIG. 10A - MULTI-ARM MEDIC / REPAIR ROBOT (PARTS & ONBOARD TOOL / SPARES BAY)")

    gy = MT - 285
    c.saveState()
    c.setLineWidth(1.1)
    c.line(ML + 8, gy, MR - 8, gy)

    lx = ML + 128
    c.setFont("Helvetica-Bold", 8.0)
    c.drawCentredString(lx, MT - 28, "TRACK A: SERVICE ROVER / HUMANOID MEDIC (1002)")
    c.setLineWidth(1.4)
    c.roundRect(lx - 54, gy + 4, 108, 20, 8, stroke=1, fill=0)
    c.rect(lx - 44, gy + 24, 88, 56, stroke=1, fill=0)
    c.setLineWidth(1.1)
    c.rect(lx - 38, gy + 80, 76, 30, stroke=1, fill=0)
    c.setFont("Helvetica", 6.3)
    c.drawCentredString(lx, gy + 96, "40-120 kg TOOL &")
    c.drawCentredString(lx, gy + 87, "SPARES BAY (1014)")
    c.rect(lx - 26, gy + 32, 52, 24, stroke=1, fill=0)
    c.drawCentredString(lx, gy + 42, "SWAP CRADLE")
    c.setLineWidth(1.8)
    c.line(lx - 44, gy + 66, lx - 84, gy + 94)
    c.line(lx - 84, gy + 94, lx - 100, gy + 46)
    c.circle(lx - 84, gy + 94, 4, stroke=1, fill=1)
    c.setLineWidth(1.2)
    c.line(lx + 44, gy + 70, lx + 82, gy + 96)
    c.line(lx + 82, gy + 96, lx + 104, gy + 78)
    c.rect(lx + 104, gy + 74, 12, 8, stroke=1, fill=0)
    c.line(lx + 44, gy + 46, lx + 84, gy + 50)
    c.line(lx + 84, gy + 50, lx + 104, gy + 32)
    c.circle(lx + 108, gy + 30, 5, stroke=1, fill=0)

    rx = MR - 134
    c.setFont("Helvetica-Bold", 8.0)
    c.drawCentredString(rx, MT - 28, "TRACK B: SPIDER MEDIC (1004) & PALLET (1018)")
    c.setLineWidth(1.4)
    c.roundRect(rx - 52, gy + 58, 72, 36, 8, stroke=1, fill=0)
    c.setFont("Helvetica", 6.3)
    c.drawCentredString(rx - 16, gy + 74, "SPIDER MEDIC")
    for sx, kx, fx in [(-46, -68, -78), (-34, -52, -60), (14, 34, 44), (2, 22, 30)]:
        c.setLineWidth(1.1)
        c.line(rx + sx, gy + 62, rx + kx, gy + 82)
        c.line(rx + kx, gy + 82, rx + fx, gy + 2)
    c.rect(rx - 44, gy + 94, 56, 20, stroke=1, fill=0)
    c.setFont("Helvetica", 6.0)
    c.drawCentredString(rx - 16, gy + 102, "TOOL/SPARES")
    c.setLineWidth(1.2)
    c.line(rx - 52, gy + 68, rx - 82, gy + 44)
    c.line(rx - 82, gy + 44, rx - 72, gy + 22)
    c.rect(rx - 78, gy + 14, 12, 8, stroke=1, fill=1)
    c.setLineWidth(1.3)
    c.rect(MR - 74, gy + 4, 64, 52, stroke=1, fill=0)
    c.line(MR - 74, gy + 22, MR - 10, gy + 22)
    c.line(MR - 74, gy + 38, MR - 10, gy + 38)
    c.setFont("Helvetica-Bold", 6.3)
    c.drawCentredString(MR - 42, gy + 44, "1018 PALLET")
    c.setFont("Helvetica", 6.0)
    c.drawCentredString(MR - 42, gy + 28, "0.60-1.20 t")
    c.drawCentredString(MR - 42, gy + 11, "SPARES KIT")
    c.restoreState()

    callout(c, lx - 92, gy + 70, ML + 12, gy + 148, "1006", "HEAVY LIFT ARM", "left")
    callout(c, lx, gy + 110, lx + 26, gy + 148, "1014", "40-120 kg BAY", "left")
    callout(c, lx + 110, gy + 78, lx + 82, gy + 124, "1008", "TORQUE DRIVER ARM", "left")
    callout(c, lx + 108, gy + 30, lx + 112, gy + 58, "1010", "DUST/SEAL", "right")
    callout(c, lx - 10, gy + 32, ML + 12, gy - 24, "1016", "SHARED COUPLER", "left")
    callout(c, lx + 28, gy + 16, lx + 30, gy - 24, "1000", "MEDIC PLATFORM", "left")
    callout(c, rx - 76, gy + 18, rx - 58, gy - 24, "1012", "UMBILICAL / WELD ARM", "left")

    box(c, ML + 4, gy - 80, CW - 8, 38, [
        "MEDIC SYSTEM SPECS (1-3 UNITS, 2-4 ARMS/BOT, 40-120 kg CARRIED BAY, 0.60-1.20 t CENTRAL PALLET 1018):",
        "EXISTING TRACK 1002: 0.86-2.09 t (MID 1.45 t) | SPIDER TRACK 1004: 0.82-1.98 t (MID 1.37 t) | OFF-SHIFT POWER: 0.95-1.35 kW"
    ], font_size=6.6)

    # --- Bottom half: FIG. 10B - Off-Shift Servicing, Field Recovery & Mutual Medic-to-Medic Repair ---
    y10b = MB + 216
    c.setFont("Helvetica-Bold", 9.6)
    c.drawString(ML, y10b + 12, "FIG. 10B - OFF-SHIFT SERVICING, FIELD RECOVERY & MUTUAL MEDIC-TO-MEDIC REPAIR")

    bw = (CW - 30) / 4.0
    bh = 112
    yb = MB + 90
    steps10 = [
        ("1020 DEPLOY", ["1-3 MEDICS +", "PALLET 1018", "UNLOADED WITH", "8-12 BUILDERS", "FROM TRIP-1", "STARSHIP BAY"]),
        ("1022 OFF-SHIFT", ["SERVICES RESTING", "BUILDER GROUP", "DURING 50/50", "HIBERNATION:", "ZERO ACTIVE", "SHIFT DOWNTIME"]),
        ("1024 RECOVERY", ["CLIMBS ARCH OR", "REGOLITH SLOPE;", "SWAPS ACTUATOR,", "SEAL, BATTERY", "VIA IDENTICAL", "COUPLER 1016"]),
        ("1026 MUTUAL", ["WHEN >= 2 MEDICS,", "PEERS REPAIR", "EACH OTHER:", "300-SOL UPTIME", "41.2% -> 96.8%", "(99.0% W/ 3)"]),
    ]
    for i, (hdr, lines) in enumerate(steps10):
        bx = ML + i * (bw + 10)
        box(c, bx, yb, bw, bh, [hdr] + lines, font_size=6.7)
        if i < 3:
            arrow(c, bx + bw, yb + bh / 2.0, bx + bw + 10, yb + bh / 2.0, lw=1.0, head=5)

    c.saveState()
    c.setLineWidth(1.0)
    x_r = ML + 3 * (bw + 10) + bw / 2.0
    x_l = ML + 1 * (bw + 10) + bw / 2.0
    c.line(x_r, yb, x_r, yb - 20)
    c.line(x_r, yb - 20, x_l, yb - 20)
    arrow(c, x_l, yb - 20, x_l, yb, lw=1.0, head=5)
    c.setFont("Helvetica-Bold", 7.1)
    c.drawCentredString((x_r + x_l) / 2.0, yb - 32, "MUTUAL PEER REPAIR ELIMINATES SINGLE-POINT FAILURE (+0.19 TO +1.02 t SPARES MARGIN AT 300 SOLS)")
    c.restoreState()

    fig_caption(c, "FIG. 10")
    c.showPage()



def draw_sheet_11(c):
    header_sheet(c, 11, 11)
    cx = (ML + MR) / 2.0

    # --- Top half: FIG. 11A - Arch Pod Landing, Unfolding, Self-Positioning & Anchoring Sequence ---
    c.setFont("Helvetica-Bold", 9.6)
    c.drawString(ML, MT - 8, "FIG. 11A - ARCH POD LANDING, UNFOLDING, SELF-POSITIONING & AUGER ANCHORING")

    # 5-stage illustrated schematic row (boxes with crisp mini-icons inside top half of each panel)
    bw = (CW - 32) / 5.0
    bh = 212
    yb = MT - 238
    stages = [
        ("1100 ENTRY", ["ORBITAL DROP", "HIAD + CHUTE +", "RETRO (MARS)", "OR PURE RETRO", "(MOON), TRN", "~12 m ACCURACY"]),
        ("1102 LANDING", ["CUSHIONED", "TOUCHDOWN ON", "DEPLOYABLE", "SELF-LEVELING", "FEET ON RAW", "REGOLITH"]),
        ("1104 UNFOLD", ["LATTICE ARCH", "RIBS UNLATCH", "& OPEN TO", "17-20 m RIM,", "+/-0.4m BUMPER", "& HEX TPS"]),
        ("1106 POSITION", ["RETRACTABLE", "WHEEL/TRACK OR", "STEPPER DRIVE", "INTO 2-HALF OR", "3-THIRD RING", "(7.1-10.5m GAP)"]),
        ("1108 ANCHOR", ["DRIVE ANGLED", "~35 DEG HELICAL", "REGOLITH AUGERS", "PER SECTION;", "GREEN-LIGHT", "TELEMETRY OK"]),
    ]

    for i, (hdr, lines) in enumerate(stages):
        bx = ML + i * (bw + 8)
        c.saveState()
        c.setLineWidth(1.1)
        c.rect(bx, yb, bw, bh, stroke=1, fill=0)
        # Header band
        c.line(bx, yb + bh - 18, bx + bw, yb + bh - 18)
        c.setFont("Helvetica-Bold", 7.3)
        c.drawCentredString(bx + bw / 2.0, yb + bh - 13, hdr)
        # Divider between icon zone and text zone
        iy_bot = yb + 92
        c.setLineWidth(0.6)
        c.setDash(2, 2)
        c.line(bx + 4, iy_bot, bx + bw - 4, iy_bot)
        c.setDash()

        # Mini mechanical vector icons in upper icon zone (iy_bot .. yb + bh - 20)
        icx = bx + bw / 2.0
        igy = iy_bot + 16
        c.setLineWidth(1.1)
        if i == 0:
            # Chute + HIAD + retro pod descending
            c.arc(icx - 20, igy + 52, icx + 20, igy + 82, 0, 180)
            c.line(icx - 20, igy + 67, icx - 8, igy + 42)
            c.line(icx + 20, igy + 67, icx + 8, igy + 42)
            c.rect(icx - 14, igy + 26, 28, 16, stroke=1, fill=0)
            # Retro plume
            c.line(icx - 6, igy + 26, icx - 12, igy + 8)
            c.line(icx + 6, igy + 26, icx + 12, igy + 8)
            c.line(bx + 10, igy, bx + bw - 10, igy)
        elif i == 1:
            # Folded pod on leveling feet
            c.line(bx + 8, igy, bx + bw - 8, igy)
            c.rect(icx - 18, igy + 16, 36, 22, stroke=1, fill=0)
            c.line(icx - 14, igy + 16, icx - 24, igy)
            c.line(icx + 14, igy + 16, icx + 24, igy)
            c.rect(icx - 28, igy, 8, 3, stroke=1, fill=1)
            c.rect(icx + 20, igy, 8, 3, stroke=1, fill=1)
        elif i == 2:
            # Unfolding outward-arched lattice ribs
            c.line(bx + 8, igy, bx + bw - 8, igy)
            c.line(icx - 24, igy, icx - 10, igy + 64)
            c.line(icx + 24, igy, icx + 10, igy + 64)
            c.line(icx - 10, igy + 64, icx + 10, igy + 64)
            # Open arrows
            arrow(c, icx - 20, igy + 44, icx - 28, igy + 56, lw=0.8, head=3.5)
            arrow(c, icx + 20, igy + 44, icx + 28, igy + 56, lw=0.8, head=3.5)
        elif i == 3:
            # Top-down translation into 2-half / 3-third formation
            c.circle(icx, igy + 38, 12, stroke=1, fill=0)
            c.arc(icx - 28, igy + 10, icx + 28, igy + 66, 20, 140)
            c.arc(icx - 28, igy + 10, icx + 28, igy + 66, 200, 140)
            arrow(c, icx - 32, igy + 38, icx - 22, igy + 38, lw=0.9, head=3.5)
            arrow(c, icx + 32, igy + 38, icx + 22, igy + 38, lw=0.9, head=3.5)
        elif i == 4:
            # 35 deg angled helical augers driven into regolith
            c.line(bx + 8, igy + 18, bx + bw - 8, igy + 18)
            c.line(icx - 22, igy + 18, icx - 10, igy + 68)
            c.line(icx + 22, igy + 18, icx + 10, igy + 68)
            c.line(icx - 10, igy + 68, icx + 10, igy + 68)
            # Angled augers
            c.setLineWidth(1.5)
            c.line(icx - 22, igy + 18, icx - 10, igy - 2)
            c.line(icx + 22, igy + 18, icx + 10, igy - 2)

        # Text lines in lower zone
        c.setFont("Helvetica", 6.4)
        ty = iy_bot - 12
        for ln in lines:
            c.drawCentredString(bx + bw / 2.0, ty, ln)
            ty -= 12.5
        c.restoreState()
        if i < 4:
            arrow(c, bx + bw, yb + bh / 2.0, bx + bw + 8, yb + bh / 2.0, lw=1.0, head=4)

    # --- Bottom half: FIG. 11B - Mode A (Independent Unconnected Self-Supporting) vs Mode B (Optional Inter-Pod Lock) ---
    y11b = MB + 306
    c.setFont("Helvetica-Bold", 9.6)
    c.drawString(ML, y11b + 12, "FIG. 11B - INDEPENDENT UNCONNECTED SELF-SUPPORTING MODE (1110) VS OPTIONAL LOCK MODE (1116)")

    half_w = (CW - 18) / 2.0
    panel_h = 250
    yp = MB + 48

    # Left Panel: Mode A (1110) - Independent Unconnected Self-Supporting Sections (Primary / Fault-Tolerant)
    c.saveState()
    c.setLineWidth(1.3)
    c.rect(ML, yp, half_w, panel_h, stroke=1, fill=0)
    c.line(ML, yp + panel_h - 22, ML + half_w, yp + panel_h - 22)
    c.setFont("Helvetica-Bold", 7.1)
    c.drawCentredString(ML + half_w / 2.0, yp + panel_h - 15, "MODE A (1110): INDEPENDENT SELF-SUPPORTING (PRIMARY)")

    # Draw two independent arch sections with clear intentional zero-latch gap (1114) and direct load arrows (1112)
    lcx = ML + half_w / 2.0
    lgy = yp + 114
    c.setLineWidth(1.1)
    c.line(ML + 14, lgy, ML + half_w - 14, lgy)
    # Left independent section
    c.setLineWidth(1.5)
    c.line(lcx - 86, lgy, lcx - 32, lgy + 74)
    c.line(lcx - 32, lgy + 74, lcx - 12, lgy + 74)
    c.line(lcx - 12, lgy + 74, lcx - 34, lgy)
    # Right independent section
    c.line(lcx + 86, lgy, lcx + 32, lgy + 74)
    c.line(lcx + 32, lgy + 74, lcx + 12, lgy + 74)
    c.line(lcx + 12, lgy + 74, lcx + 34, lgy)
    # Individual 35 deg augers
    c.setLineWidth(1.8)
    c.line(lcx - 86, lgy, lcx - 70, lgy - 18)
    c.line(lcx - 34, lgy, lcx - 46, lgy - 18)
    c.line(lcx + 86, lgy, lcx + 70, lgy - 18)
    c.line(lcx + 34, lgy, lcx + 46, lgy - 18)
    # Direct downward/outward load path arrows (1112)
    arrow(c, lcx - 22, lgy + 92, lcx - 22, lgy + 76, lw=1.1, head=4)
    arrow(c, lcx + 22, lgy + 92, lcx + 22, lgy + 76, lw=1.1, head=4)
    # Gap label (1114)
    c.setDash(2, 2)
    c.setLineWidth(0.8)
    c.line(lcx, lgy + 54, lcx, lgy + 94)
    c.setDash()
    c.setFont("Helvetica-Bold", 6.6)
    c.drawCentredString(lcx, lgy + 97, "1114 FREE GAP (NO LATCH)")
    c.drawString(ML + 14, lgy + 82, "1112 DIRECT")
    c.drawString(ML + 14, lgy + 72, "LOAD PATH")

    # Mode A bullet summary
    c.setFont("Helvetica", 6.9)
    ma_lines = [
        "- EACH SECTION BEARS FULL VERTICAL & LATERAL LOAD",
        "  DIRECTLY INTO ITS OWN ~35 DEG HELICAL AUGERS",
        "- ZERO INTER-POD LATCH JAM RISK / FEWER FAILURE MODES",
        "- FREE THERMAL EXPANSION & FASTER TRIP-1 DEPLOYMENT",
        "- PASSIVE +/-0.4 m BUMPERS ABSORB SECTION TOLERANCE"
    ]
    ty = yp + 82
    for ln in ma_lines:
        c.drawString(ML + 10, ty, ln)
        ty -= 14
    c.restoreState()

    # Right Panel: Mode B (1116) - Optional Inter-Pod Tapered-Pin / Shear-Latch Connection
    rx0 = ML + half_w + 18
    c.saveState()
    c.setLineWidth(1.3)
    c.rect(rx0, yp, half_w, panel_h, stroke=1, fill=0)
    c.line(rx0, yp + panel_h - 22, rx0 + half_w, yp + panel_h - 22)
    c.setFont("Helvetica-Bold", 7.1)
    c.drawCentredString(rx0 + half_w / 2.0, yp + panel_h - 15, "MODE B (1116): OPTIONAL INTER-POD LOCK (FALLBACK->A)")

    rcx = rx0 + half_w / 2.0
    rgy = yp + 114
    c.setLineWidth(1.1)
    c.line(rx0 + 14, rgy, rx0 + half_w - 14, rgy)
    # Two sections with optional tapered-pin shear latch bridge (1118)
    c.setLineWidth(1.5)
    c.line(rcx - 86, rgy, rcx - 32, rgy + 74)
    c.line(rcx - 32, rgy + 74, rcx - 10, rgy + 74)
    c.line(rcx - 10, rgy + 74, rcx - 34, rgy)
    c.line(rcx + 86, rgy, rcx + 32, rgy + 74)
    c.line(rcx + 32, rgy + 74, rcx + 10, rgy + 74)
    c.line(rcx + 10, rgy + 74, rcx + 34, rgy)
    # Tapered-pin shear latch (1118)
    c.setLineWidth(1.4)
    c.rect(rcx - 12, rgy + 69, 24, 10, stroke=1, fill=1)
    c.setLineWidth(1.8)
    c.line(rcx - 86, rgy, rcx - 70, rgy - 18)
    c.line(rcx - 34, rgy, rcx - 46, rgy - 18)
    c.line(rcx + 86, rgy, rcx + 70, rgy - 18)
    c.line(rcx + 34, rgy, rcx + 46, rgy - 18)
    c.setFont("Helvetica-Bold", 6.6)
    c.drawCentredString(rcx, rgy + 88, "1118 OPT. TAPERED-PIN / SHEAR LATCH")

    mb_lines = [
        "- OPTIONAL DUST-TOLERANT TAPERED ALIGNMENT PINS",
        "  & SHEAR LATCHES SHARE CIRCUMFERENTIAL LOADS",
        "- RETAINS OPEN 7.1-10.5 m DRIVE-OUT CORRIDORS",
        "- GRACEFUL DEGRADATION: IF ANY LATCH FAILS OR",
        "  IS OMITTED, SECTION OPERATES SAFELY IN MODE A"
    ]
    ty = yp + 82
    for ln in mb_lines:
        c.drawString(rx0 + 10, ty, ln)
        ty -= 14
    c.restoreState()

    fig_caption(c, "FIG. 11")
    c.showPage()

c = canvas.Canvas(OUT_PDF, pagesize=letter)
c.setTitle("DRAWINGS - Catcher v2 Planetary Architecture")
c.setAuthor("the project")
draw_sheet_1(c)
draw_sheet_2(c)
draw_sheet_3(c)
draw_sheet_4(c)
draw_sheet_5(c)
draw_sheet_6(c)
draw_sheet_7(c)
draw_sheet_8(c)
draw_sheet_9(c)
draw_sheet_10(c)
draw_sheet_11(c)
c.save()
os.chmod(OUT_PDF, 0o600)
print("Generated:", OUT_PDF)
