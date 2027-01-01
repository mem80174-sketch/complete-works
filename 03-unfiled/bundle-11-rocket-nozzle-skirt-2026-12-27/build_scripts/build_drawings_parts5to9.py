#!/usr/bin/env python3
"""Append FIGS. 12-14 (Standalone Parts V-IX) to MYSTERIUM-BUNDLE-11 drawings.
Existing FIGS. 1-11 geometry is kept; only the sheet-count labels n/11 are updated to n/14."""
import os
import pymupdf
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors

os.umask(0o077)
BASE = "/workspace/legal/bundle-11-rocket-nozzle-skirt-2026-12-27"
SRC = f"{BASE}/backups/pre-parts5to9-44sheets/03-DRAWINGS-BUNDLE-11.pdf"
NEW = "/tmp/b11p59/figs12-14.pdf"
OUT = f"{BASE}/03-DRAWINGS-BUNDLE-11.pdf"
os.makedirs("/tmp/b11p59", exist_ok=True)
W, H = letter
TOTAL = 14

def sheet(c, n, fig):
    c.setStrokeColor(colors.black)
    c.setFillColor(colors.black)
    c.setLineWidth(1)
    c.setFont("Helvetica", 11)
    c.drawCentredString(W/2, H-46, f"{n}/{TOTAL}")
    c.setFont("Helvetica-Bold", 12)
    c.drawCentredString(W/2, 42, fig)

def lead(c, x1, y1, x2, y2, num, anchor="left"):
    c.setLineWidth(0.6)
    c.line(x1, y1, x2, y2)
    c.setFont("Helvetica", 9)
    if anchor == "left":
        c.drawString(x2+3, y2-3, str(num))
    elif anchor == "right":
        c.drawRightString(x2-3, y2-3, str(num))
    else:
        c.drawCentredString(x2, y2+3, str(num))

def rect(c, x, y, w, h, lw=1.3):
    c.setLineWidth(lw)
    c.rect(x, y, w, h, stroke=1, fill=0)

def hatch(c, x, y, w, h, step=7, lw=0.4):
    c.saveState()
    c.setLineWidth(lw)
    p = c.beginPath()
    p.rect(x, y, w, h)
    c.clipPath(p, stroke=0, fill=0)
    xx = x - h
    while xx < x + w:
        c.line(xx, y, xx + h, y + h)
        xx += step
    c.restoreState()

def label(c, x, y, text, size=8, bold=False, center=False):
    c.setFont("Helvetica-Bold" if bold else "Helvetica", size)
    if center:
        c.drawCentredString(x, y, text)
    else:
        c.drawString(x, y, text)

c = canvas.Canvas(NEW, pagesize=letter)

# ---------------- FIG. 12 : Part V HelioMesh ----------------
sheet(c, 12, "FIG. 12")
label(c, W/2, 712, "STANDALONE PART V - ORBITAL SOLAR-COMPUTE HOST", 9, True, True)

# platform outline
rect(c, 70, 430, 470, 250, 1.5)
lead(c, 70, 660, 48, 690, 1100, "left")

# compact controller vault
rect(c, 110, 545, 150, 100, 1.4)
rect(c, 128, 560, 114, 70, 1.0)
rect(c, 146, 575, 78, 40, 0.9)
label(c, 185, 590, "CTRL", 8, True, True)
lead(c, 185, 575, 185, 520, 1102, "center")
lead(c, 250, 640, 300, 668, 1104, "left")
# layer ticks on vault wall
lead(c, 128, 612, 92, 640, 1106, "right")
lead(c, 137, 600, 92, 612, 1108, "right")
lead(c, 146, 588, 92, 584, 1110, "right")
lead(c, 118, 575, 92, 552, 1112, "right")

# crew shelter
rect(c, 330, 500, 170, 145, 1.4)
# water wall band on left inner side
rect(c, 342, 512, 22, 121, 0.9)
hatch(c, 342, 512, 22, 121, 5, 0.35)
# ceramic shell behind water wall
rect(c, 368, 512, 16, 121, 1.1)
rect(c, 388, 530, 96, 86, 0.8)
label(c, 436, 568, "CREW", 8, True, True)
lead(c, 480, 640, 515, 668, 1114, "left")
lead(c, 353, 512, 330, 470, 1116, "center")
lead(c, 376, 512, 400, 470, 1118, "center")

# PCM buffer
rect(c, 120, 450, 150, 58, 1.3)
rect(c, 132, 460, 126, 38, 0.8)
hatch(c, 132, 460, 126, 38, 8, 0.3)
lead(c, 195, 479, 300, 455, 1120, "left")
lead(c, 120, 500, 78, 500, 1122, "right")

# reflector film, not covered
c.setLineWidth(0.8)
c.setDash(3, 2)
c.line(330, 455, 500, 455)
c.setDash()
lead(c, 470, 455, 515, 478, 1124, "left")
label(c, 318, 438, "FILM LEFT UNCOVERED", 7)

# layer stack detail
label(c, 90, 400, "COMPACT TIER P VAULT WALL (DETAIL)", 8, True)
layers = [
    (360, 28, "1106  H-RICH + B-10 MODERATOR"),
    (332, 22, "1108  La/Ce CERAMIC BUFFER"),
    (304, 26, "1110  W / WB4 PHOTON STOPPER"),
    (276, 16, "1112  ION-PEENED CLOSURE SKIN"),
]
for y, h, txt in layers:
    rect(c, 90, y, 250, h, 1.0)
    label(c, 352, y + h/2 - 3, txt, 8)
hatch(c, 90, 304, 250, 26, 6, 0.35)

label(c, 90, 240, "PCM SHELL (DETAIL)", 8, True)
rect(c, 90, 165, 180, 65, 1.3)
rect(c, 104, 177, 152, 41, 0.8)
hatch(c, 104, 177, 152, 41, 7, 0.3)
lead(c, 180, 197, 300, 205, 1120, "left")
lead(c, 90, 220, 60, 236, 1122, "right")
label(c, 300, 180, "CERAMIC SHELL AROUND PCM ONLY", 7)
label(c, 300, 166, "HEAVY SHIELD PHASES NOT USED HERE", 7)

c.showPage()

# ---------------- FIG. 13 : Parts VI and VII ----------------
sheet(c, 13, "FIG. 13")
label(c, W/2, 712, "STANDALONE PART VI - MARINE AND TUNNEL HOSTS", 9, True, True)

# tunnel cross section
c.setLineWidth(1.5)
c.circle(175, 575, 78, stroke=1, fill=0)
c.setLineWidth(1.0)
c.circle(175, 575, 66, stroke=1, fill=0)
c.setLineWidth(0.8)
c.circle(175, 575, 58, stroke=1, fill=0)
# ring stiffeners
for ang in range(0, 360, 45):
    import math
    a = math.radians(ang)
    c.setLineWidth(0.7)
    c.line(175+66*math.cos(a), 575+66*math.sin(a), 175+78*math.cos(a), 575+78*math.sin(a))
lead(c, 175, 653, 175, 688, 1200, "center")
lead(c, 240, 610, 275, 640, 1202, "left")
lead(c, 230, 545, 275, 530, 1204, "left")
lead(c, 222, 530, 275, 505, 1206, "left")
lead(c, 120, 545, 70, 520, 1208, "right")

# joint with compressible gasket preserved
rect(c, 330, 520, 70, 120, 1.2)
rect(c, 430, 520, 70, 120, 1.2)
# gasket bulb between
c.setLineWidth(1.2)
c.ellipse(400, 545, 430, 615, stroke=1, fill=0)
lead(c, 415, 615, 415, 660, 1210, "center")
label(c, 348, 500, "JOINT: GASKET STAYS COMPRESSIBLE", 7)
lead(c, 360, 620, 330, 655, 1200, "right")

# vessel and coastal
c.setLineWidth(1.3)
p = c.beginPath()
p.moveTo(80, 455)
p.lineTo(100, 415)
p.lineTo(250, 415)
p.lineTo(270, 455)
p.close()
c.drawPath(p, stroke=1, fill=0)
c.setLineWidth(0.7)
c.line(92, 430, 258, 430)
lead(c, 175, 415, 175, 392, 1212, "center")

c.setLineWidth(1.3)
p = c.beginPath()
p.moveTo(340, 415)
p.lineTo(370, 470)
p.lineTo(400, 470)
p.lineTo(470, 415)
p.close()
c.drawPath(p, stroke=1, fill=0)
lead(c, 400, 470, 490, 485, 1214, "left")
label(c, 80, 378, "TIER C CERAMIC FACING ON HULL AND COASTAL WORKS; HEAVY PHASES OMITTED", 7)

# divider
c.setLineWidth(0.6)
c.line(60, 360, 552, 360)
label(c, W/2, 342, "STANDALONE PART VII - OIL, REMEDIATION, AND FURNACE HOSTS", 9, True, True)

# buried vault
c.setDash(2, 2)
c.setLineWidth(0.6)
c.line(60, 318, 300, 318)
c.setDash()
label(c, 64, 322, "GRADE", 7)
rect(c, 80, 175, 190, 130, 1.4)
rect(c, 94, 189, 162, 102, 0.9)
rect(c, 150, 200, 50, 36, 0.8)
lead(c, 80, 290, 52, 305, 1300, "right")
lead(c, 94, 250, 60, 250, 1302, "right")
lead(c, 175, 200, 175, 150, 1314, "center")
rect(c, 158, 158, 34, 16, 0.8)

# chamber lining
rect(c, 300, 230, 110, 75, 1.3)
rect(c, 310, 240, 90, 55, 0.8)
lead(c, 355, 305, 355, 325, 1304, "center")
lead(c, 310, 268, 285, 268, 1306, "right")

# furnace
rect(c, 430, 175, 115, 130, 1.4)
rect(c, 444, 189, 87, 102, 1.0)
rect(c, 456, 201, 63, 78, 0.7)
lead(c, 520, 290, 545, 312, 1308, "left")
lead(c, 444, 250, 418, 250, 1310, "right")
lead(c, 456, 230, 418, 215, 1312, "right")
label(c, 430, 158, "TIER M HOT FACE", 7)

# nanofilter note
rect(c, 300, 150, 110, 60, 1.1)
c.setLineWidth(0.6)
for i in range(6):
    c.line(312, 160+i*7, 398, 160+i*7)
lead(c, 355, 150, 355, 128, 1316, "center")
lead(c, 300, 180, 278, 168, 1318, "right")
label(c, 300, 112, "ACTIVE FILTER LAYER NOT ION-PEENED", 7)
label(c, 64, 100, "PEENING ONLY ON HOUSINGS AND SEALS", 7)

c.showPage()

# ---------------- FIG. 14 : Parts VIII and IX ----------------
sheet(c, 14, "FIG. 14")
label(c, W/2, 712, "STANDALONE PART VIII - ENERGY AND CIVIL INFRASTRUCTURE", 9, True, True)

# Hexformer vault
rect(c, 70, 500, 200, 170, 1.5)
rect(c, 86, 516, 168, 138, 1.0)
# transformer symbol
rect(c, 120, 545, 100, 80, 0.9)
c.setLineWidth(0.8)
c.circle(150, 585, 16, stroke=1, fill=0)
c.circle(190, 585, 16, stroke=1, fill=0)
lead(c, 70, 650, 48, 680, 1400, "left")
lead(c, 86, 600, 52, 600, 1402, "right")
# PCM jacket
rect(c, 98, 528, 144, 12, 0.7)
hatch(c, 98, 528, 144, 12, 5, 0.3)
lead(c, 170, 528, 170, 478, 1404, "center")
lead(c, 170, 545, 250, 470, 1406, "left")

# SOFC hot bay
rect(c, 320, 500, 210, 170, 1.5)
rect(c, 338, 518, 174, 134, 1.1)
rect(c, 360, 545, 130, 80, 0.8)
for i in range(4):
    c.setLineWidth(0.6)
    c.rect(372+i*28, 558, 18, 54, stroke=1, fill=0)
lead(c, 500, 650, 530, 678, 1408, "left")
lead(c, 338, 585, 300, 585, 1410, "right")
label(c, 360, 525, "TIER M SURROUND", 7)

# precast wall
rect(c, 90, 400, 420, 55, 1.4)
# braided rebar grid
c.setLineWidth(0.6)
for x in range(110, 500, 28):
    c.line(x, 408, x, 447)
for y in (414, 428, 440):
    c.line(100, y, 500, y)
lead(c, 90, 440, 55, 455, 1412, "right")
lead(c, 250, 428, 250, 378, 1414, "center")
label(c, 300, 378, "SLAG-BASALT BRAIDED REBAR GRID", 7)

c.setLineWidth(0.6)
c.line(60, 355, 552, 355)
label(c, W/2, 336, "STANDALONE PART IX - LEAD-FREE MEDICAL ROOM SHIELDING", 9, True, True)

# room plan
rect(c, 120, 120, 300, 190, 1.6)
rect(c, 142, 142, 256, 146, 1.0)
# door in bottom wall
c.setLineWidth(1.2)
c.line(230, 120, 230, 142)
c.line(300, 120, 300, 142)
c.line(230, 142, 300, 120)
lead(c, 265, 120, 265, 88, 1512, "center")
lead(c, 120, 290, 90, 312, 1500, "right")
lead(c, 142, 250, 90, 250, 1502, "right")
# equipment
rect(c, 220, 190, 90, 50, 0.8)
label(c, 265, 210, "IMAGING", 7, True, True)

# wall stack detail
label(c, 440, 300, "WALL STACK", 8, True)
stacks = [
    (262, 24, "1504"),
    (236, 20, "1506"),
    (210, 22, "1508"),
    (186, 16, "1510"),
]
for y, h, num in stacks:
    rect(c, 445, y, 70, h, 1.0)
    lead(c, 515, y+h/2, 540, y+h/2, num, "left")
hatch(c, 445, 210, 70, 22, 6, 0.35)
label(c, 430, 160, "FACILITY WALLS AND DOORS ONLY", 7)
label(c, 430, 148, "NO WEARABLE OR CONSUMER CONTACT", 7)

c.showPage()
c.save()

# merge: update sheet labels on existing 11 sheets, append new 3
src = pymupdf.open(SRC)
assert src.page_count == 11
for i, page in enumerate(src):
    hits = page.search_for(f"{i+1}/11")
    assert len(hits) == 1, (i, hits)
    r = hits[0]
    page.add_redact_annot(pymupdf.Rect(r.x0-1, r.y0-1, r.x1+1, r.y1+1), fill=(1, 1, 1))
    page.apply_redactions(images=0)
    label_txt = f"{i+1}/{TOTAL}"
    tw = pymupdf.get_text_length(label_txt, fontname="helv", fontsize=11)
    page.insert_text((W/2 - tw/2, 46.0), label_txt, fontname="helv", fontsize=11, color=(0, 0, 0))

new = pymupdf.open(NEW)
src.insert_pdf(new)
src.save(OUT, garbage=3, deflate=True)
os.chmod(OUT, 0o600)
print("drawings", pymupdf.open(OUT).page_count)
