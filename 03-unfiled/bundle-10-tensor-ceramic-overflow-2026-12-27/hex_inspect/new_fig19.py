
import math
from reportlab.lib import colors

def poly(c, pts, lw=1.2, dashed=False, fill=False):
    c.saveState()
    c.setLineWidth(lw)
    c.setStrokeColor(colors.black)
    c.setFillColor(colors.white)
    if dashed:
        c.setDash(4, 3)
    p = c.beginPath()
    p.moveTo(*pts[0])
    for q in pts[1:]:
        p.lineTo(*q)
    p.close()
    c.drawPath(p, stroke=1, fill=1 if fill else 0)
    c.restoreState()

def hexflat(cx, cy, R):
    return [(cx + R * math.cos(math.radians(a)), cy + R * math.sin(math.radians(a))) for a in range(0, 360, 60)]

def dot(c, x, y):
    c.circle(x, y, 1.8, stroke=1, fill=1)

def txt(c, x, y, s, size=7.0, bold=False, align="l"):
    c.setFont("Helvetica-Bold" if bold else "Helvetica", size)
    c.setFillColor(colors.black)
    if align == "l":
        c.drawString(x, y, s)
    elif align == "r":
        c.drawRightString(x, y, s)
    else:
        c.drawCentredString(x, y, s)

def lead(c, pts, num, subs, side):
    c.saveState()
    c.setLineWidth(0.8)
    c.setStrokeColor(colors.black)
    c.setFillColor(colors.black)
    for i in range(len(pts) - 1):
        c.line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1])
    dot(c, *pts[0])
    tx, ty = pts[-1]
    if side == "r":
        txt(c, tx + 4, ty - 3, str(num), 9, True)
        for i, s in enumerate(subs):
            txt(c, tx + 4, ty - 13 - i * 9, s, 7.0)
    else:
        txt(c, tx - 4, ty - 3, str(num), 9, True, "r")
        for i, s in enumerate(subs):
            txt(c, tx - 4, ty - 13 - i * 9, s, 7.0, False, "r")
    c.restoreState()

def gamepad(c, x, y, w, h, split=False):
    c.saveState()
    c.setLineWidth(1.0)
    c.setFillColor(colors.white)
    p = c.beginPath()
    p.moveTo(x + 4, y + h)
    p.lineTo(x + w - 4, y + h)
    p.curveTo(x + w, y + h, x + w, y + h - 4, x + w, y + h - 8)
    p.lineTo(x + w - 2, y + 4)
    p.curveTo(x + w - 3, y, x + w - 10, y, x + w - 11, y + 5)
    p.lineTo(x + w - 14, y + h * 0.45)
    p.lineTo(x + 14, y + h * 0.45)
    p.lineTo(x + 11, y + 5)
    p.curveTo(x + 10, y, x + 3, y, x + 2, y + 4)
    p.lineTo(x, y + h - 8)
    p.curveTo(x, y + h - 4, x, y + h, x + 4, y + h)
    p.close()
    c.drawPath(p, stroke=1, fill=1)
    c.circle(x + w * 0.28, y + h * 0.62, 2.4, stroke=1, fill=0)
    c.circle(x + w * 0.70, y + h * 0.40, 2.4, stroke=1, fill=0)
    if split:
        c.setDash(2, 2)
        c.line(x + w / 2, y + h * 0.45, x + w / 2, y + h)
        c.setDash()
    c.restoreState()

def drone(c, cx, cy, s=1.0):
    c.saveState()
    c.setLineWidth(0.9)
    c.setFillColor(colors.white)
    arm = 15 * s
    for dx, dy in ((-1, 1), (1, 1), (-1, -1), (1, -1)):
        ex, ey = cx + dx * arm, cy + dy * arm * 0.7
        c.line(cx, cy, ex, ey)
        c.circle(ex, ey, 6.0 * s, stroke=1, fill=1)
    c.roundRect(cx - 6 * s, cy - 4.5 * s, 12 * s, 9 * s, 2, stroke=1, fill=1)
    c.restoreState()

def draw_fig19(c):
    setup(c, 19, "FIG. 19")
    c.saveState()
    c.setLineWidth(0.9)
    c.setDash(5, 3)
    c.rect(DL + 4, DB + 150, DW - 8, (DT - DB) - 154, stroke=1, fill=0)
    c.setDash()
    txt(c, DR - 12, DT - 18, "1900", 9, True, "r")
    txt(c, DL + 12, DT - 18, "PART VIII: CABLE-FREE LEVITATING HEX-SHAPED CONSOLE + 6-DOF MAGLEV DOCK", 7.8, True)
    c.restoreState()

    # ---------------- PLAN VIEW ----------------
    txt(c, DL + 14, 668, "PLAN VIEW (TOP): HEX-SHAPED CONSOLE (1902) WITH ECOSYSTEM", 7.4, True)
    hx, hy, R = 300, 580, 46
    poly(c, hexflat(hx, hy, R), lw=1.5)
    c.saveState(); c.setLineWidth(0.5)
    inner = hexflat(hx, hy, 22)
    p = c.beginPath(); p.moveTo(*inner[0])
    for q in inner[1:]:
        p.lineTo(*q)
    p.close(); c.drawPath(p, stroke=1, fill=0)
    c.restoreState()
    txt(c, hx, hy + 4, "HEX-SHAPED", 6.8, True, "c")
    txt(c, hx, hy - 6, "CONSOLE (1902)", 6.6, False, "c")
    c.circle(hx, hy + 17, 5.5, stroke=1, fill=0)
    top_y = hy + R * math.sin(math.radians(60))   # 619.8
    bot_y = hy - R * math.sin(math.radians(60))   # 540.2
    # flip screen
    c.saveState(); c.setLineWidth(1.1); c.setFillColor(colors.white)
    c.rect(hx - 38, top_y + 5, 76, 24, stroke=1, fill=1)
    c.rect(hx - 33, top_y + 9, 66, 16, stroke=1, fill=0)
    c.restoreState()
    c.setLineWidth(1.6)
    c.line(hx - 42, top_y + 2.5, hx + 42, top_y + 2.5)
    txt(c, hx, top_y + 13.5, "FLIP / FOLD-OUT SCREEN", 6.0, True, "c")
    # controllers
    gamepad(c, 196, hy - 13, 48, 27, split=True)
    gamepad(c, 356, hy - 13, 48, 27, split=True)
    c.setLineWidth(1.0)
    c.line(hx - R - 6, hy - 11, hx - R - 6, hy + 11)
    c.line(hx + R + 6, hy - 11, hx + R + 6, hy + 11)
    # drone perch
    px, py = hx, 512
    c.saveState(); c.setLineWidth(1.0); c.setDash(3, 2)
    c.rect(px - 28, py - 15, 56, 30, stroke=1, fill=0)
    c.setDash(); c.restoreState()
    drone(c, px, py, 0.8)

    lead(c, [(hx - 30, hy + 24), (236, 652), (196, 652)], "1902", ["Hex-shaped floating console"], "l")
    lead(c, [(px - 17, py + 8), (262, 524), (196, 524)], "1936", ["Deployable mini drone"], "l")
    lead(c, [(hx + 30, top_y + 29), (372, 652), (404, 652)], "1940", ["Flip / fold-out display screen"], "r")
    lead(c, [(380, hy + 6), (404, hy + 6)], "1934", ["Detachable controllers", "(docked on hex facets)"], "r")
    lead(c, [(px + 28, py - 6), (372, py - 4), (404, py - 4)], "1938", ["Drone bay / perch (charging pad)"], "r")
    lead(c, [(hx + 42, top_y + 2.5), (404, top_y + 8)], "1942", ["Screen hinge"], "r")

    # divider
    c.saveState(); c.setLineWidth(0.6); c.setDash(2, 3)
    c.line(DL + 10, 484, DR - 10, 484)
    c.restoreState()

    # ---------------- SIDE ELEVATION ----------------
    txt(c, DL + 14, 471, "SIDE ELEVATION: HEX-DIAMOND CONSOLE LEVITATING ABOVE HEX / RING MAGLEV DOCK", 7.4, True)
    cx = 312
    tb, wb, bb = 424, 398, 366
    tl, wl, bl = 40, 84, 58
    prof = [(cx - tl, tb), (cx + tl, tb), (cx + wl, wb), (cx + bl, bb), (cx - bl, bb), (cx - wl, wb)]
    poly(c, prof, lw=1.5, fill=True)
    c.saveState(); c.setLineWidth(0.5)
    c.line(cx - wl, wb, cx + wl, wb)
    c.restoreState()
    txt(c, cx, wb + 11, "HEX-SHAPED CONSOLE", 6.8, True, "c")
    c.setLineWidth(0.9)
    c.rect(cx - 50, wb - 18, 70, 14, stroke=1, fill=0)
    txt(c, cx - 15, wb - 14, "COMPUTE BOARD", 5.6, False, "c")
    txt(c, cx - 15, wb - 5.5, "1928", 6.6, True, "c")
    c.rect(cx + 26, wb - 18, 24, 14, stroke=1, fill=0)
    txt(c, cx + 38, wb - 14, "TX/RX", 5.2, True, "c")
    ub, ut = bb + 3, bb + 13
    c.rect(cx - 54, ub, 26, ut - ub, stroke=1, fill=0); hatch(c, cx - 54, ub, 26, ut - ub, 4, 1)
    c.rect(cx + 28, ub, 26, ut - ub, stroke=1, fill=0); hatch(c, cx + 28, ub, 26, ut - ub, 4, 1)
    c.rect(cx - 26, ub, 18, ut - ub, stroke=1, fill=0)
    txt(c, cx - 17, ub + 2.5, "PG", 5.6, True, "c")
    c.rect(cx - 6, ub, 32, ut - ub, stroke=1, fill=0)
    for i in range(3):
        c.circle(cx + 1 + i * 9, (ub + ut) / 2, 2.4, stroke=1, fill=0)
    # flip screen tilted open
    c.saveState(); c.setLineWidth(1.1); c.setFillColor(colors.white)
    p = c.beginPath()
    p.moveTo(cx - 28, tb + 2); p.lineTo(cx + 18, tb + 32); p.lineTo(cx + 23, tb + 26); p.lineTo(cx - 23, tb - 2)
    p.close(); c.drawPath(p, stroke=1, fill=1)
    c.restoreState()
    c.setLineWidth(1.6); c.line(cx - 32, tb, cx - 21, tb)
    # controllers docked at side facets
    gamepad(c, cx - wl - 46, wb - 12, 38, 23, split=True)
    gamepad(c, cx + wl + 8, wb - 12, 38, 23, split=True)

    dk_t, dk_b = 330, 262
    gap_mid = (bb + dk_t) / 2
    gx = cx - bl - 18
    c.setLineWidth(0.7)
    c.line(gx, dk_t, gx, bb)
    c.line(gx - 5, dk_t, gx + 5, dk_t)
    c.line(gx - 5, bb, gx + 5, bb)
    c.saveState(); c.setDash(3, 2); c.setLineWidth(0.8)
    for i in range(3):
        c.line(cx + 1 + i * 9, dk_t + 2, cx + 1 + i * 9, bb - 2)
    c.restoreState()
    txt(c, cx + 31, gap_mid - 3, "WPT", 6.0, True)
    c.setLineWidth(0.8)
    c.line(cx + 40, dk_t + 2, cx + 40, bb - 2)
    c.line(cx + 46, dk_t + 2, cx + 46, bb - 2)
    # cooling arrows
    wavy_arrow_up(c, cx - 14, tb + 4, tb + 22)
    wavy_arrow_up(c, cx + 118, tb + 30, tb + 46)
    wavy_arrow_up(c, cx - 36, dk_t + 6, bb - 5)
    wavy_arrow_up(c, cx + 62, dk_t + 6, bb - 5)
    arrow(c, cx - wl - 60, wb + 18, cx - wl - 10, wb + 18, lw=0.9, dashed=True)
    arrow(c, cx + wl + 60, wb + 18, cx + wl + 10, wb + 18, lw=0.9, dashed=True)

    dl0, dl1 = cx - 140, cx + 140
    ch = 12
    poly(c, [(dl0 + ch, dk_t), (dl1 - ch, dk_t), (dl1, dk_t - ch), (dl1, dk_b + ch), (dl1 - ch, dk_b),
             (dl0 + ch, dk_b), (dl0, dk_b + ch), (dl0, dk_t - ch)], lw=1.5, fill=True)
    txt(c, dl0 + 10, dk_t - 11, "HEX / RING 6-DOF MAGLEV DOCK", 7.0, True)
    coil_y = dk_t - 34
    for i in range(8):
        x = cx - 128 + i * 32
        c.setLineWidth(0.9)
        c.rect(x, coil_y, 24, 16, stroke=1, fill=0)
        c.circle(x + 12, coil_y + 8, 4.6, stroke=1, fill=0)
        c.circle(x + 12, coil_y + 8, 1.8, stroke=1, fill=0)
    for x in (cx - 72, cx + 64):
        c.rect(x, dk_t - 8, 12, 7, stroke=1, fill=0)
    c.rect(cx - 8, dk_t - 13, 36, 6, stroke=1, fill=0)
    c.rect(cx + 34, dk_t - 16, 22, 13, stroke=1, fill=0)
    txt(c, cx + 45, dk_t - 12, "TX/RX", 5.0, True, "c")
    for x in (dl0 + 3, dl1 - 15):
        c.rect(x, dk_t, 12, 6, stroke=1, fill=0)
        hatch(c, x, dk_t, 12, 6, 3, -1)
    box(c, dl0 + 10, dk_b + 6, 100, 22, ["CAPACITOR BANK", "(SOFT-LAND)"], fs=5.6)
    txt(c, dl0 + 14, dk_b + 21, "1922", 7.0, True)
    box(c, dl0 + 116, dk_b + 6, 100, 22, ["6-DOF CTRL +", "WPT + LINK"], fs=5.6)
    txt(c, dl0 + 120, dk_b + 21, "1930", 7.0, True)
    txt(c, dl0 + 222, dk_b + 17, "CABLES END", 5.4)
    txt(c, dl0 + 222, dk_b + 9, "AT DOCK", 5.4)
    # drone perch on right dock end, drone beside dock
    c.saveState(); c.setDash(3, 2); c.setLineWidth(1.0)
    c.rect(dl1 + 8, dk_t - 30, 44, 5, stroke=1, fill=0)
    c.setDash(); c.restoreState()
    drone(c, dl1 + 30, dk_t - 12, 0.62)

    c.setLineWidth(1.0)
    c.line(DL + 20, 252, DR - 20, 252)
    txt(c, DL + 22, 243, "SUPPORT SURFACE", 6.2)
    txt(c, dl1 - 60, 243, "NO CABLE TOUCHES THE CONSOLE", 6.2)

    # side-elevation labels: numerals placed in clear space with short leaders
    def num_at(px, py, tx, ty, num, anchor="l", elbow=None):
        c.saveState()
        c.setLineWidth(0.8)
        c.setStrokeColor(colors.black)
        c.setFillColor(colors.black)
        if elbow:
            c.line(px, py, elbow[0], elbow[1]); c.line(elbow[0], elbow[1], tx, ty)
        else:
            c.line(px, py, tx, ty)
        dot(c, px, py)
        c.setFillColor(colors.white)
        w = c.stringWidth(str(num), "Helvetica-Bold", 8.5)
        if anchor == "l":
            c.rect(tx + 2, ty - 3, w + 3, 10, stroke=0, fill=1)
            txt(c, tx + 3, ty - 1, str(num), 8.5, True)
        elif anchor == "r":
            c.rect(tx - w - 5, ty - 3, w + 3, 10, stroke=0, fill=1)
            txt(c, tx - 3, ty - 1, str(num), 8.5, True, "r")
        else:
            c.rect(tx - w / 2 - 2, ty - 3, w + 4, 10, stroke=0, fill=1)
            txt(c, tx, ty - 1, str(num), 8.5, True, "c")
        c.restoreState()

    # left side
    num_at(cx - 25, tb + 15, 196, 446, "1940", "r")
    num_at(cx - wl - 27, wb + 12, 160, wb + 20, "1934", "r")
    num_at(cx - 30, tb - 1, cx - 62, tb + 12, "1902", "r")
    num_at(cx - 41, (ub + ut) / 2, 150, 372, "1908", "r", elbow=(200, (ub + ut) / 2))
    num_at(gx, gap_mid, 196, gap_mid, "1910", "r")
    num_at(cx - 17, ub + 1, 160, 340, "1932", "r", elbow=(200, 340))
    num_at(cx + 1, ub, cx - 14, gap_mid - 12, "1916", "c")
    num_at(dl0 + 1, coil_y + 8, 160, coil_y + 8, "1906", "r")
    num_at(dl0 + 2, dk_b + 16, 160, dk_b + 16, "1904", "r")
    # right side
    num_at(cx + 118, tb + 44, cx + 140, tb + 44, "1926", "l")
    num_at(cx + wl + 27, wb + 12, 470, wb + 20, "1934", "l")
    num_at(cx + 50, wb - 11, cx + wl + 30, wb - 30, "1920", "l", elbow=(cx + wl + 16, wb - 27))
    num_at(cx + 40, gap_mid, cx + 22, gap_mid - 3, "1918", "r")
    num_at(dl1 + 30, dk_t - 6, dl1 + 44, dk_t + 4, "1936", "l")
    num_at(dl1 + 50, dk_t - 27, dl1 + 56, dk_t - 29, "1938", "l")
    num_at(cx + 76, dk_t - 4, cx + 96, dk_t - 7, "1912", "l")
    num_at(dl1 - 9, dk_t + 6, dl1 - 22, dk_t + 12, "1924", "r")
    num_at(cx + 10, dk_t - 10, cx + 4, dk_t - 24, "1914", "c")

    # bottom legend
    box(c, DL + 8, DB + 8, DW - 16, 132, None, lw=0.9)
    txt(c, DL + 16, DB + 124, "PART VIII MULTI-OPTION TIERS (FIRST-ORDER MODELED; NOT BENCH TESTED)", 7.4, True)
    rows = [
        "TIER C (COMMERCIAL): C1 60 GHz mmWave link; C2 short-reach free-space optical link; C3 mmWave + optical fallback",
        "TIER M (MIDDLE / PRO): M1 dual mmWave + optical; M2 optical with pyrolytic-graphite damping; M3 mmWave bonded links",
        "TIER P (PRIVATE / TOP-END): P1 dual-link + pyrolytic damping + larger supercap bank; P2 optical beam-steered link;",
        "        P3 dual-link + dielectric-fluid / phase-change cooled console with Bundle 09 ceramic-SiC shell",
        "HEX ECOSYSTEM: hex-shaped console (1902); detachable controllers (1934); mini drone (1936) on drone bay / perch (1938);",
        "        flip / fold-out display screen (1940) on hinge (1942). Console shell is zero-tungsten (see FIG. 20).",
        "SOFT-LAND ON POWER LOSS: sensors (1912) -> capacitor bank (1922) powers controller (1930) -> controlled descent onto",
        "        compliant landing pads (1924). No cable touches the console.",
    ]
    for i, r in enumerate(rows):
        txt(c, DL + 16, DB + 110 - i * 13, r, 6.4)
