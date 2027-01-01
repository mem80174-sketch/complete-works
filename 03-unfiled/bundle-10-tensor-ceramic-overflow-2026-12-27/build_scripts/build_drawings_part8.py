#!/usr/bin/env python3
"""Add Standalone Part VIII drawing sheets (FIG. 19, FIG. 20) to MYSTERIUM-BUNDLE-10 drawings.
Reuses the verified build_drawings.py helpers; updates 'Sheet N of 18' -> 'Sheet N of 20' on FIGS. 1-18.
Black-and-white vector line drawings, USPTO margins, ASCII labels only.
"""
import os, sys
os.umask(0o077)
BASE = "/workspace/legal/bundle-10-tensor-ceramic-overflow-2026-12-27"
sys.path.insert(0, BASE + "/build_scripts")
import build_drawings as bd
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors

OUT = BASE + "/03-DRAWINGS-BUNDLE-10.pdf"
DL, DR, DB, DT, DW = bd.DL, bd.DR, bd.DB, bd.DT, bd.DW
box, arrow, leader = bd.box, bd.arrow, bd.leader

def setup(c, n, fig):
    bd.setup_sheet(c, n, 20, fig)

def hatch(c, x, y, w, h, step=6, slope=1):
    c.saveState()
    p = c.beginPath()
    p.rect(x, y, w, h)
    c.clipPath(p, stroke=0, fill=0)
    c.setLineWidth(0.5)
    xx = x - h
    while xx < x + w + h:
        if slope > 0:
            c.line(xx, y, xx + h, y + h)
        else:
            c.line(xx, y + h, xx + h, y)
        xx += step
    c.restoreState()

def wavy_arrow_up(c, x, y0, y1):
    c.saveState()
    c.setLineWidth(0.9)
    c.setDash(2, 2)
    c.line(x, y0, x, y1 - 5)
    c.setDash()
    p = c.beginPath()
    p.moveTo(x, y1); p.lineTo(x - 3.5, y1 - 7); p.lineTo(x + 3.5, y1 - 7); p.close()
    c.drawPath(p, stroke=0, fill=1)
    c.restoreState()

def label(c, x, y, text, size=7.5, bold=False, center=False):
    c.setFont("Helvetica-Bold" if bold else "Helvetica", size)
    if center:
        c.drawCentredString(x, y, text)
    else:
        c.drawString(x, y, text)

def elbow(c, px, py, ex, ey, tx, ty, num, subs, side):
    """Leader with one elbow: dot at (px,py) -> (ex,ey) -> (tx,ty), label beyond (tx,ty)."""
    c.saveState()
    c.setStrokeColor(colors.black)
    c.setFillColor(colors.black)
    c.setLineWidth(0.8)
    c.line(px, py, ex, ey)
    c.line(ex, ey, tx, ty)
    c.circle(px, py, 1.8, stroke=1, fill=1)
    c.setFont("Helvetica-Bold", 9)
    if side == "right":
        c.drawString(tx + 4, ty - 3, str(num))
        c.setFont("Helvetica", 7.2)
        for i, sl in enumerate(subs):
            c.drawString(tx + 4, ty - 13 - i * 9, sl)
    else:
        c.drawRightString(tx - 4, ty - 3, str(num))
        c.setFont("Helvetica", 7.2)
        for i, sl in enumerate(subs):
            c.drawRightString(tx - 4, ty - 13 - i * 9, sl)
    c.restoreState()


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


def layer_band(c, x0, x1, y, h, lines, sl, num, fs=6.4):
    c.setLineWidth(1.0)
    c.setFillColor(colors.white)
    c.rect(x0, y, x1 - x0, h, stroke=1, fill=1)
    if sl != 0:
        hatch(c, x0, y, x1 - x0, h, 8, sl)
    if num == "2016":
        for i in range(5):
            for j in range(2):
                c.circle(x0 + 8 + i * 7, y + 7 + j * 12, 0.9, stroke=1, fill=1)
                c.circle(x1 - 8 - i * 7, y + 7 + j * 12, 0.9, stroke=1, fill=1)
    c.setFillColor(colors.white)
    th = len(lines) * 8.6
    yy = y + h / 2 + th / 2 - 7
    for ln in lines:
        w = c.stringWidth(ln, "Helvetica", fs)
        c.rect((x0 + x1) / 2 - w / 2 - 3, yy - 2, w + 6, 8.6, stroke=0, fill=1)
        txt(c, (x0 + x1) / 2, yy, ln, fs, False, "c")
        c.setFillColor(colors.white)
        yy -= 8.6
    c.setFillColor(colors.black)

def draw_fig20(c):
    setup(c, 20, "FIG. 20")
    c.saveState()
    c.setLineWidth(0.9)
    c.setDash(5, 3)
    c.rect(DL + 4, DB + 4, DW - 8, (DT - DB) - 8, stroke=1, fill=0)
    c.setDash()
    txt(c, DR - 12, DT - 18, "2000", 9, True, "r")
    txt(c, DL + 12, DT - 18, "PART VIII: BUNDLE 09 MATERIALS + NON-SOLID SUBSTANCES: HEX CONSOLE vs COMPUTE VAULT", 7.2, True)
    c.restoreState()

    # ---------- LEFT: hex-shaped floating console (zero-tungsten) ----------
    lx0, lx1 = DL + 22, DL + 232
    lcx = (lx0 + lx1) / 2
    txt(c, lcx, DT - 40, "HEX-SHAPED FLOATING CONSOLE (1902)", 7.6, True, "c")
    txt(c, lcx, DT - 51, "ZERO-TUNGSTEN IN EVERY TIER", 7.0, True, "c")
    # hex outline behind stack
    htop = DT - 60
    hbot = DT - 392
    inset = 26
    hexpts = [(lcx - 105, htop - inset), (lcx + 105, htop - inset), (lx1 + 8, (htop + hbot) / 2),
              (lcx + 105, hbot + inset), (lcx - 105, hbot + inset), (lx0 - 8, (htop + hbot) / 2)]
    c.saveState(); c.setLineWidth(1.6)
    p = c.beginPath(); p.moveTo(*hexpts[0])
    for q in hexpts[1:]:
        p.lineTo(*q)
    p.close(); c.drawPath(p, stroke=1, fill=0)
    c.restoreState()

    left_layers = [
        ("2012", ["NOBLE-GAS (Ar+/He+) ION-PEENED", "OUTER SKIN, 98.5-99.4% TD"], 34, 1),
        ("2002", ["La/Ce-DOPED Al2O3/SiC CERAMIC", "THERMAL SHELL, 1-3 wt% La2O3/CeO2"], 36, -1),
        ("2004", ["WOVEN HIGH-SILICA (96-99% SiO2) / SiC", "MESH EMI / STRUCTURAL FRAME"], 36, 1),
        ("2006", ["BRAIDED SLAG-BASALT", "REINFORCEMENT BACKING"], 32, -1),
        ("2016", ["NON-SOLID SUBSTANCE ZONE:", "DIELECTRIC FLUID / INERT GAS /", "PHASE-CHANGE BUFFER"], 42, 0),
        ("2018", ["INTERNAL HEAT SPREADER +", "COMPUTE DIE / MEMORY"], 34, 1),
        ("1908", ["CONSOLE HALBACH", "PERMANENT-MAGNET RING"], 32, 1),
    ]
    y = htop - 14
    lc = {}
    for num, lines, h, sl in left_layers:
        y -= h
        layer_band(c, lx0 + 8, lx1 - 8, y, h, lines, sl, num)
        lc[num] = (y, h)
        y -= 5
    # air gap under console, outside hex bottom
    ag_t = hbot - 8
    ag_b = ag_t - 26
    c.saveState(); c.setLineWidth(0.9); c.setDash(4, 3)
    c.rect(lx0 + 8, ag_b, (lx1 - 8) - (lx0 + 8), ag_t - ag_b, stroke=1, fill=0)
    c.setDash(); c.restoreState()
    txt(c, lcx, (ag_t + ag_b) / 2 - 3, "AIR GAP 15-35 mm (360-DEGREE COOLING)", 6.2, False, "c")
    # dock strip
    c.setLineWidth(1.2)
    c.rect(lx0 + 8, ag_b - 22, (lx1 - 8) - (lx0 + 8), 18, stroke=1, fill=0)
    txt(c, lcx, ag_b - 16, "HEX / RING MAGLEV DOCK (1904)", 6.4, True, "c")
    # numerals under left panel
    ny = ag_b - 40
    txt(c, lx0, ny, "Numerals: 2012 ion-peened skin; 2002 La/Ce shell;", 6.2)
    txt(c, lx0, ny - 10, "2004 woven SiO2/SiC frame; 2006 slag-basalt backing;", 6.2)
    txt(c, lx0, ny - 20, "2016 non-solid zone; 2018 spreader + die; 1908 Halbach ring;", 6.2)
    txt(c, lx0, ny - 30, "1910 air gap. No tungsten, WC, or W-boride.", 6.2, True)
    # 1910 leader to air gap
    lead(c, [(lx1 - 12, (ag_t + ag_b) / 2), (lx1 + 2, (ag_t + ag_b) / 2)], "1910", [], "r")

    # ---------- RIGHT: localized compute vault ----------
    rx0, rx1 = DL + 262, DR - 16
    rcx = (rx0 + rx1) / 2
    txt(c, rcx, DT - 40, "LOCALIZED HIGH-RELIABILITY /", 7.6, True, "c")
    txt(c, rcx, DT - 51, "ORBITAL COMPUTE VAULT (NON-LEVITATED)", 7.2, True, "c")
    vtop = DT - 62
    right_layers = [
        ("2012", ["ION-PEENED OUTER SKIN"], 30, 1),
        ("2002", ["La/Ce-DOPED CERAMIC", "THERMAL SHELL"], 34, -1),
        ("2004", ["WOVEN HIGH-SILICA / SiC", "MESH FRAME"], 34, 1),
        ("2006", ["BRAIDED SLAG-BASALT BACKING"], 28, -1),
        ("2016", ["NON-SOLID SUBSTANCE ZONE"], 32, 0),
        ("2018", ["HEAT SPREADER + COMPUTE DIE"], 30, 1),
    ]
    y = vtop
    rc = {}
    for num, lines, h, sl in right_layers:
        y -= h
        layer_band(c, rx0 + 10, rx1 - 10, y, h, lines, sl, num)
        rc[num] = (y, h)
        y -= 5
    # 2008 shield, dashed, emphasized
    h = 62
    y -= h
    c.saveState(); c.setLineWidth(1.6); c.setDash(6, 3)
    c.rect(rx0 + 10, y, (rx1 - 10) - (rx0 + 10), h, stroke=1, fill=0)
    c.setDash(); c.restoreState()
    hatch(c, rx0 + 10, y, (rx1 - 10) - (rx0 + 10), h, 7, -1)
    lines = ["OPTIONAL LAYERED SHIELD (2008):", "H-RICH + B-10 + PIANO-KEY LANTHANIDE /", "La-Ce BUFFER / W-BORIDE STOPPER /", "ION-PEENED SKIN"]
    c.setFillColor(colors.white)
    yy = y + h - 14
    for ln in lines:
        w = c.stringWidth(ln, "Helvetica-Bold" if ln.startswith("OPT") else "Helvetica", 6.3)
        c.rect(rcx - w / 2 - 3, yy - 2, w + 6, 8.6, stroke=0, fill=1)
        txt(c, rcx, yy, ln, 6.3, ln.startswith("OPT"), "c")
        c.setFillColor(colors.white)
        yy -= 10
    c.setFillColor(colors.black)
    sh_c = y + h / 2
    y -= 8
    # exclusion label box
    eb_t = y
    eb_b = y - 44
    c.saveState(); c.setLineWidth(1.4)
    c.rect(rx0 + 10, eb_b, (rx1 - 10) - (rx0 + 10), eb_t - eb_b, stroke=1, fill=0)
    c.restoreState()
    txt(c, rcx, eb_t - 14, "2008: COMPUTE VAULT ONLY", 7.4, True, "c")
    txt(c, rcx, eb_t - 26, "(EXCLUDED FROM FLOATING CONSOLE)", 7.0, True, "c")
    txt(c, rcx, eb_t - 38, "Too heavy for levitation mass range", 6.2, False, "c")
    # vault outline
    c.saveState(); c.setLineWidth(1.6)
    c.rect(rx0, eb_b - 10, rx1 - rx0, vtop - (eb_b - 10), stroke=1, fill=0)
    c.restoreState()
    txt(c, rx0, eb_b - 26, "Numerals: 2008 optional layered shield", 6.2)
    txt(c, rx0, eb_b - 36, "(localized vault only); vault uses the same", 6.2)
    txt(c, rx0, eb_b - 46, "2012 / 2002 / 2004 / 2006 / 2016 / 2018 layers.", 6.2)

    # separation marker between panels
    c.saveState(); c.setLineWidth(0.8); c.setDash(2, 3)
    c.line(DL + 247, DT - 60, DL + 247, eb_b - 10)
    c.restoreState()

    # bottom: cross-application targets 2020
    box(c, DL + 14, DB + 14, DW - 28, 118, None, num="2020", lw=0.9)
    txt(c, DL + 22, DB + 116, "CROSS-APPLICATION TARGETS (2020): COMPUTE, CHIP, THERMAL-SPREAD, AND CONSOLE HARDWARE", 7.0, True)
    lines = [
        "PART I / III 3D COMPUTE CUBE AND OVERFLOW-LANE ENCLOSURES: La/Ce ceramic shell + ion-peened skin",
        "PART IV / V CHIPLET, 3D CONICAL X-HUB AND HOLLOW-HEX STACKS: woven SiO2/SiC EMI/structural frame",
        "PART VI GEM-SILICON / ADAPTIVE-STIFFNESS PACKAGES: braided slag-basalt backing + ceramic CTE buffer",
        "THERMAL-SPREAD LAYERS: dielectric fluid loop, inert-gas loop, or phase-change thermal buffer (2016)",
        "HEX CONSOLE (1902): zero-tungsten La/Ce shell + woven SiO2/SiC frame + non-solid thermal path (2016)",
        "LAYERED SHIELD (2008): COMPUTE VAULT ONLY (EXCLUDED FROM FLOATING CONSOLE). First-order modeled.",
    ]
    for i, ln in enumerate(lines):
        txt(c, DL + 22, DB + 100 - i * 14.5, ln, 6.5)

def main():
    src = BASE + "/build_scripts/build_drawings.py"
    s = open(src).read()
    s = s.replace(", 18, " + chr(34) + "FIG.", ", 20, " + chr(34) + "FIG.")
    anchor = "    draw_fig18(c); c.showPage()" + chr(10)
    assert anchor in s
    s = s.replace(anchor, anchor + "    draw_fig19(c); c.showPage()" + chr(10) + "    draw_fig20(c); c.showPage()" + chr(10))
    s = s.replace('OUT_PDF = "' + OUT + '"', 'OUT_PDF = "' + OUT + '"')
    ns = {"draw_fig19": draw_fig19, "draw_fig20": draw_fig20, "__name__": "__main__"}
    exec(compile(s, src, "exec"), ns)
    os.chmod(OUT, 0o600)

if __name__ == "__main__":
    main()
