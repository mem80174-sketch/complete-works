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

def draw_fig19(c):
    setup(c, 19, "FIG. 19")
    c.saveState()
    c.setLineWidth(0.9)
    c.setDash(5, 3)
    c.rect(DL + 4, DB + 150, DW - 8, (DT - DB) - 154, stroke=1, fill=0)
    c.setDash()
    c.setFont("Helvetica-Bold", 9)
    c.drawRightString(DR - 12, DT - 18, "1900")
    label(c, DL + 12, DT - 18, "PART VIII: CABLE-FREE LEVITATING CONSOLE + 6-DOF MAGLEV DOCK (SIDE ELEVATION)", 7.8, True)
    c.restoreState()

    cx0, cx1 = DL + 120, DL + 380
    con_b, con_t = DB + 400, DB + 510
    gap_b = DB + 335
    dk_b, dk_t = DB + 205, gap_b

    # floating console 1902
    c.setLineWidth(1.4)
    c.rect(cx0, con_b, cx1 - cx0, con_t - con_b, stroke=1, fill=0)
    label(c, (cx0 + cx1) / 2, con_t - 16, "LEVITATING GAMING / COMPUTE CONSOLE", 8.2, True, True)
    box(c, cx0 + 40, con_b + 50, 150, 30, ["COMPUTE BOARD / SoC + MEMORY"], num="1928", fs=7.0)
    # console transceiver 1920
    c.setLineWidth(1.0)
    c.rect(cx1 - 46, con_b + 52, 38, 24, stroke=1, fill=0)
    label(c, cx1 - 27, con_b + 60, "TX/RX", 6.2, True, True)

    # underside: Halbach ring 1908, WPT receiver 1916, pyrolytic graphite 1932
    hb, ht = con_b + 5, con_b + 25
    c.rect(cx0 + 10, hb, 62, ht - hb, stroke=1, fill=0); hatch(c, cx0 + 10, hb, 62, ht - hb, 5, 1)
    c.rect(cx1 - 72, hb, 62, ht - hb, stroke=1, fill=0); hatch(c, cx1 - 72, hb, 62, ht - hb, 5, 1)
    c.rect(cx0 + 80, hb, 46, ht - hb, stroke=1, fill=0)
    label(c, cx0 + 103, hb + 6, "PG", 6.5, True, True)
    c.rect(cx0 + 134, hb, 54, ht - hb, stroke=1, fill=0)
    for i in range(4):
        c.circle(cx0 + 142 + i * 13, (hb + ht) / 2, 3.0, stroke=1, fill=0)

    # air gap dimension 1910
    gx = cx0 - 16
    c.setLineWidth(0.7)
    c.line(gx, gap_b, gx, con_b)
    c.line(gx - 5, gap_b, gx + 5, gap_b)
    c.line(gx - 5, con_b, gx + 5, con_b)

    # WPT field lines
    c.saveState()
    c.setDash(3, 2)
    c.setLineWidth(0.8)
    for i in range(3):
        x = cx0 + 142 + i * 18
        c.line(x, gap_b + 2, x, con_b - 2)
    c.restoreState()
    label(c, cx0 + 150, (gap_b + con_b) / 2 - 3, "WPT", 6.5, True)

    # mmWave / optical beam
    c.setLineWidth(0.8)
    bx = cx1 - 27
    c.line(bx - 6, gap_b + 2, bx - 6, con_b - 2)
    c.line(bx + 6, gap_b + 2, bx + 6, con_b - 2)

    # 360 cooling airflow
    for x in [cx0 + 40, cx0 + 130, cx0 + 220]:
        wavy_arrow_up(c, x, con_t + 4, con_t + 32)
    for x in [cx0 + 60, cx0 + 215]:
        wavy_arrow_up(c, x, gap_b + 8, con_b - 6)
    arrow(c, cx0 - 46, con_b + 60, cx0 - 6, con_b + 60, lw=0.9, dashed=True)
    arrow(c, cx1 + 46, con_b + 60, cx1 + 6, con_b + 60, lw=0.9, dashed=True)

    # dock 1904
    c.setLineWidth(1.4)
    c.rect(cx0 - 30, dk_b, (cx1 - cx0) + 60, dk_t - dk_b, stroke=1, fill=0)
    label(c, cx0 - 22, dk_t - 14, "6-DOF MAGLEV DOCK", 8.0, True)
    c.setLineWidth(1.0)
    coil_y = dk_t - 46
    for i in range(8):
        x = cx0 - 12 + i * 36
        c.rect(x, coil_y, 28, 22, stroke=1, fill=0)
        c.circle(x + 14, coil_y + 11, 6, stroke=1, fill=0)
        c.circle(x + 14, coil_y + 11, 2.5, stroke=1, fill=0)
    # sensors 1912 on dock top
    for x in [cx0 + 20, cx0 + 236]:
        c.rect(x, dk_t - 11, 16, 9, stroke=1, fill=0)
    # dock WPT transmit coil 1914
    c.rect(cx0 + 132, dk_t - 20, 58, 8, stroke=1, fill=0)
    # landing pads 1924
    for x in [cx0 - 24, cx1 + 8]:
        c.rect(x, dk_t, 16, 8, stroke=1, fill=0)
        hatch(c, x, dk_t, 16, 8, 4, -1)
    # capacitor bank 1922 and controller 1930
    box(c, cx0 - 18, dk_b + 10, 112, 40, ["CAPACITOR /", "SUPERCAP BANK", "(SOFT-LAND RESERVE)"], num="1922", fs=6.6)
    box(c, cx0 + 104, dk_b + 10, 112, 40, ["6-DOF CONTROLLER +", "WPT DRIVER +", "LINK BASE STATION"], num="1930", fs=6.6)
    # dock transceiver
    c.rect(cx1 - 46, dk_t - 22, 38, 20, stroke=1, fill=0)
    label(c, cx1 - 27, dk_t - 15, "TX/RX", 6.2, True, True)
    label(c, cx0 + 222, dk_b + 30, "DISPLAY / NETWORK /", 6.0)
    label(c, cx0 + 222, dk_b + 21, "MAINS END AT DOCK", 6.0)

    c.setLineWidth(1.0)
    c.line(DL + 20, dk_b - 6, DR - 20, dk_b - 6)
    label(c, DL + 22, dk_b - 16, "SUPPORT SURFACE", 6.4)

    # left labels (text ends at LX)
    LX = DL + 62
    leader(c, cx0 + 4, con_t - 6, DL + 30, con_t + 26, "1902", ["Floating", "console"], side="right")
    elbow(c, cx0 + 12, (hb + ht) / 2, cx0 - 40, con_b + 62, LX, con_b + 62, "1908", ["Halbach PM", "ring"], "left")
    elbow(c, gx, (gap_b + con_b) / 2, cx0 - 40, con_b + 30, LX, con_b + 30, "1910", ["Air gap", "15-35 mm"], "left")
    elbow(c, cx0 + 103, hb + 2, cx0 - 30, gap_b + 36, LX, gap_b + 36, "1932", ["Pyrolytic", "graphite", "(optional)"], "left")
    elbow(c, cx0 + 161, hb + 2, cx0 + 118, gap_b + 26, cx0 - 44, gap_b - 2, "1916", ["Console WPT", "receiver coil"], "left")
    leader(c, cx0 + 2, coil_y + 11, LX, coil_y + 11, "1906", ["6-DOF active", "EM coil array"], side="left")
    leader(c, cx0 - 30, dk_b + 40, LX, dk_b + 40, "1904", ["Dock base"], side="left")

    # right labels
    RX = cx1 + 62
    leader(c, cx0 + 130, con_t + 30, RX, con_t + 40, "1926", ["360-degree cooling", "airflow (all faces)"], side="right")
    leader(c, cx1 - 8, con_b + 64, RX, con_b + 64, "1920", ["Console mmWave /", "optical transceiver"], side="right")
    leader(c, bx + 6, (gap_b + con_b) / 2 + 8, RX, (gap_b + con_b) / 2 + 12, "1918", ["Cable-free 60 GHz", "mmWave / FSO link"], side="right")
    leader(c, cx0 + 244, dk_t - 6, RX, dk_t - 2, "1912", ["Hall / optical", "pose sensors"], side="right")
    leader(c, cx1 + 24, dk_t + 4, RX, dk_t - 40, "1924", ["Compliant", "landing pads"], side="right")
    leader(c, cx0 + 190, dk_t - 16, RX, dk_t - 76, "1914", ["Dock WPT", "transmit coil"], side="right")

    # bottom legend
    box(c, DL + 8, DB + 8, DW - 16, 132, None, lw=0.9)
    label(c, DL + 16, DB + 124, "PART VIII MULTI-OPTION TIERS (FIRST-ORDER MODELED; NOT BENCH TESTED)", 7.4, True)
    rows = [
        "TIER C (COMMERCIAL): C1 60 GHz mmWave link; C2 short-reach free-space optical link; C3 mmWave + optical fallback",
        "TIER M (MIDDLE / PRO): M1 dual mmWave + optical; M2 optical with pyrolytic-graphite damping; M3 mmWave bonded links",
        "TIER P (PRIVATE / TOP-END): P1 dual-link + pyrolytic damping + larger supercap bank; P2 optical beam-steered link;",
        "        P3 dual-link + dielectric-fluid / phase-change cooled console with Bundle 09 ceramic-SiC shell",
        "SOFT-LAND ON POWER LOSS: sensors (1912) detect loss -> capacitor bank (1922) powers controller (1930) ->",
        "        controlled descent -> console settles on compliant landing pads (1924). No cable touches the console.",
    ]
    for i, r in enumerate(rows):
        label(c, DL + 16, DB + 108 - i * 16, r, 6.6)

def draw_fig20(c):
    setup(c, 20, "FIG. 20")
    c.saveState()
    c.setLineWidth(0.9)
    c.setDash(5, 3)
    c.rect(DL + 4, DB + 4, DW - 8, (DT - DB) - 8, stroke=1, fill=0)
    c.setDash()
    c.setFont("Helvetica-Bold", 9)
    c.drawRightString(DR - 12, DT - 18, "2000")
    label(c, DL + 12, DT - 18, "PART VIII: BUNDLE 09 MATERIALS + NON-SOLID SUBSTANCES IN CONSOLE / COMPUTE STACK", 7.4, True)
    c.restoreState()

    x0, x1 = DL + 120, DL + 400
    layers = [
        ("2012", ["NOBLE-GAS (Ar+/He+) ION-PEENED OUTER SKIN", "98.5-99.4% TD, CLOSED PORES"], 30, 1),
        ("2002", ["La/Ce-DOPED Al2O3/SiC CERAMIC THERMAL SHELL", "1-3 wt% La2O3/CeO2"], 34, -1),
        ("2004", ["WOVEN HIGH-SILICA (96-99% SiO2) / SiC MESH", "EMI / STRUCTURAL FRAME"], 34, 1),
        ("2006", ["BRAIDED SLAG-BASALT REINFORCEMENT BACKING"], 26, -1),
        ("2016", ["NON-SOLID SUBSTANCE ZONE: DIELECTRIC COOLING", "FLUID / INERT GAS (N2, Ar, He) / PHASE-CHANGE BUFFER"], 40, 0),
        ("2018", ["INTERNAL HEAT SPREADER + COMPUTE DIE / MEMORY"], 32, 1),
        ("2008", ["OPTIONAL CIVILIAN HIGH-RELIABILITY LAYERED SHIELD:", "H-RICH + B-10 + PIANO-KEY LANTHANIDE / La-Ce BUFFER /", "W-BORIDE STOPPER / ION-PEENED SKIN"], 46, -1),
        ("1910", ["AIR GAP 15-35 mm (360-DEGREE COOLING UNDERSIDE)"], 30, 0),
        ("1908", ["CONSOLE HALBACH PERMANENT-MAGNET RING"], 26, 1),
    ]
    y = DT - 40
    centers = {}
    for num, lines, h, sl in layers:
        y -= h
        c.setLineWidth(1.0)
        c.rect(x0, y, x1 - x0, h, stroke=1, fill=0)
        if sl != 0:
            hatch(c, x0, y, x1 - x0, h, 9, sl)
        if num == "2016":
            # stipple dots for non-solid substance
            for i in range(6):
                for j in range(2):
                    c.circle(x0 + 10 + i * 8, y + 10 + j * 16, 1.0, stroke=1, fill=1)
                    c.circle(x1 - 10 - i * 8, y + 10 + j * 16, 1.0, stroke=1, fill=1)
        c.setFillColor(colors.white)
        th = len(lines) * 9.5
        yy = y + h / 2 + th / 2 - 8
        for ln in lines:
            w = c.stringWidth(ln, "Helvetica", 6.8)
            c.rect((x0 + x1) / 2 - w / 2 - 3, yy - 2, w + 6, 9.5, stroke=0, fill=1)
            c.setFillColor(colors.black)
            label(c, (x0 + x1) / 2, yy, ln, 6.8, False, True)
            c.setFillColor(colors.white)
            yy -= 9.5
        c.setFillColor(colors.black)
        centers[num] = y + h / 2
        y -= 4

    # left side bracket: console body 1902
    c.saveState()
    c.setLineWidth(0.9)
    top_y = DT - 40
    bot_y = centers["1908"] - 13
    bx = x0 - 18
    c.line(bx, top_y, bx, bot_y)
    c.line(bx, top_y, bx + 8, top_y)
    c.line(bx, bot_y, bx + 8, bot_y)
    c.restoreState()
    leader(c, bx, (top_y + bot_y) / 2 + 40, DL + 14, (top_y + bot_y) / 2 + 40, "1902", ["Console", "body"], side="right")

    right_labels = {
        "2012": ["Ion-peened", "outer skin"],
        "2002": ["La/Ce ceramic", "thermal shell"],
        "2004": ["Woven SiO2/SiC", "mesh frame"],
        "2006": ["Slag-basalt", "braided backing"],
        "2016": ["Non-solid", "substance zone"],
        "2018": ["Spreader +", "compute die"],
        "2008": ["Layered shield", "(optional)"],
        "1910": ["Air gap"],
        "1908": ["Halbach ring"],
    }
    for num, cy in centers.items():
        leader(c, x1 - 4, cy, x1 + 22, cy, num, right_labels[num], side="right")

    # bottom: cross-application targets 2020 and tier mapping
    box(c, DL + 14, DB + 14, DW - 28, 118, None, num="2020", lw=0.9)
    label(c, DL + 22, DB + 116, "CROSS-APPLICATION TARGETS (2020): COMPUTE, CHIP, THERMAL-SPREAD, AND CONSOLE HARDWARE", 7.0, True)
    lines = [
        "PART I / III 3D COMPUTE CUBE AND OVERFLOW-LANE ENCLOSURES: La/Ce ceramic shell + ion-peened skin",
        "PART IV / V CHIPLET, 3D CONICAL X-HUB AND HOLLOW-HEX STACKS: woven SiO2/SiC EMI/structural frame",
        "PART VI GEM-SILICON / ADAPTIVE-STIFFNESS PACKAGES: braided slag-basalt backing + ceramic CTE buffer",
        "THERMAL-SPREAD LAYERS: dielectric fluid loop, inert-gas loop, or phase-change thermal buffer (2016)",
        "TIER C: slag-basalt + La/Ce shell | TIER M: woven high-silica/SiC frame | TIER P: layered shield option",
        "Civilian deep-space and high-reliability radiation-hardening framing only. First-order modeled.",
    ]
    for i, ln in enumerate(lines):
        label(c, DL + 22, DB + 100 - i * 14.5, ln, 6.5)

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
