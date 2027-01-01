#!/usr/bin/env python3
"""USPTO black-and-white vector drawings for MYSTERIUM-BUNDLE-11."""
import os
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors

os.umask(0o077)
OUT = "/workspace/legal/bundle-11-rocket-nozzle-skirt-2026-12-27/03-DRAWINGS-BUNDLE-11.pdf"
W, H = letter
TOTAL = 8

def sheet(c, n, fig):
    c.setStrokeColor(colors.black)
    c.setFillColor(colors.black)
    c.setLineWidth(1)
    c.setFont("Helvetica", 11)
    c.drawCentredString(W/2, H-46, f"{n}/{TOTAL}")
    c.setFont("Helvetica-Bold", 12)
    c.drawCentredString(W/2, 42, fig)

def lead(c, x1, y1, x2, y2, num, dx=0, dy=0):
    c.setLineWidth(0.7)
    c.line(x1, y1, x2, y2)
    c.setFont("Helvetica", 9)
    c.drawString(x2+3+dx, y2-3+dy, str(num))

def poly(c, pts, lw=1.4):
    c.setLineWidth(lw)
    p = c.beginPath()
    p.moveTo(*pts[0])
    for pt in pts[1:]:
        p.lineTo(*pt)
    c.drawPath(p, stroke=1, fill=0)

def vehicle(c, cx, top, scale=1.0, skirt=None):
    """Side elevation. skirt: None, 'stowed', 'deployed'. Returns key y positions."""
    s = scale
    # nose
    nose_y = top
    shoulder = top - 55*s
    wide_bot = top - 250*s
    waist = top - 330*s
    exit_y = top - 430*s
    half = 78*s
    waist_h = 48*s
    exit_h = 70*s
    # overhang lip
    lip = 18*s
    left = [
        (cx, nose_y),
        (cx-half-lip, shoulder+8*s),
        (cx-half, shoulder),
        (cx-half, wide_bot),
        (cx-waist_h, waist),
        (cx-waist_h+6*s, waist-28*s),
        (cx-exit_h, exit_y),
    ]
    right = [(2*cx-x, y) for x, y in left]
    poly(c, left)
    poly(c, right)
    c.setLineWidth(1.2)
    c.line(cx-exit_h, exit_y, cx+exit_h, exit_y)
    # internal cluster hint
    c.setLineWidth(0.8)
    for i, dx in enumerate((-22*s, 0, 22*s)):
        c.rect(cx+dx-7*s, waist+18*s, 14*s, 28*s, stroke=1, fill=0)
        c.line(cx+dx-5*s, waist+18*s, cx+dx, waist+6*s)
        c.line(cx+dx+5*s, waist+18*s, cx+dx, waist+6*s)
    if skirt == "stowed":
        c.setLineWidth(1.6)
        c.line(cx-half-6*s, wide_bot+36*s, cx-half-6*s, wide_bot-8*s)
        c.line(cx+half+6*s, wide_bot+36*s, cx+half+6*s, wide_bot-8*s)
    elif skirt == "deployed":
        c.setLineWidth(1.6)
        poly(c, [(cx-half-4*s, wide_bot+10*s), (cx-exit_h-10*s, waist-10*s), (cx-exit_h-6*s, exit_y+18*s)], lw=1.6)
        poly(c, [(cx+half+4*s, wide_bot+10*s), (cx+exit_h+10*s, waist-10*s), (cx+exit_h+6*s, exit_y+18*s)], lw=1.6)
    return dict(nose=nose_y, shoulder=shoulder, wide_bot=wide_bot, waist=waist, exit=exit_y, half=half, cx=cx)

c = canvas.Canvas(OUT, pagesize=letter)

# FIG 1
sheet(c, 1, "FIG. 1")
g = vehicle(c, 300, 700, 1.05)
cx = g["cx"]
lead(c, cx, g["nose"], 430, 690, 102)
lead(c, cx+g["half"]+16, g["shoulder"]+6, 455, 640, 104)
lead(c, cx+g["half"], g["shoulder"]-70, 455, 560, 106)
lead(c, cx+52, g["waist"], 455, 430, 108)
lead(c, cx+50, g["waist"]-30, 455, 390, 110)
lead(c, cx+46, g["waist"]-55, 455, 350, 112)
lead(c, cx+62, g["exit"]+28, 455, 310, 114)
lead(c, cx+70, g["exit"], 455, 270, 116)
lead(c, cx-78, g["shoulder"]-40, 150, 560, 100, dx=-18)
lead(c, cx, g["waist"]+32, 150, 400, 200, dx=-22)
c.setFont("Helvetica", 8)
c.drawString(150, 250, "100  vehicle")
c.drawString(150, 238, "200  combustor cluster")
c.showPage()

# FIG 2
sheet(c, 2, "FIG. 2")
cx = 300
# outer hull section
poly(c, [(cx-110, 680), (cx-110, 470), (cx-62, 360), (cx-58, 300), (cx-95, 210)])
poly(c, [(cx+110, 680), (cx+110, 470), (cx+62, 360), (cx+58, 300), (cx+95, 210)])
c.line(cx-95, 210, cx+95, 210)
# combustors
for dx in (-48, 0, 48):
    c.setLineWidth(1.1)
    c.rect(cx+dx-16, 500, 32, 70, stroke=1, fill=0)
    # throat
    poly(c, [(cx+dx-10, 500), (cx+dx-4, 478), (cx+dx+4, 478), (cx+dx+10, 500)], lw=1.0)
    # throttle mark
    c.line(cx+dx-12, 545, cx+dx+12, 545)
# shared expansion
poly(c, [(cx-40, 470), (cx-28, 400), (cx-50, 330), (cx-88, 220)], lw=1.0)
poly(c, [(cx+40, 470), (cx+28, 400), (cx+50, 330), (cx+88, 220)], lw=1.0)
# inflection ticks
c.line(cx-34, 400, cx-22, 400)
c.line(cx+22, 400, cx+34, 400)
# vector arrows
c.setLineWidth(0.9)
c.line(cx-20, 190, cx-36, 160)
c.line(cx+20, 190, cx+36, 160)
c.line(cx, 190, cx, 155)
lead(c, cx, 535, 470, 620, 200)
lead(c, cx-48, 540, 140, 620, 202, dx=-20)
lead(c, cx+48, 486, 470, 500, 204)
lead(c, cx, 430, 470, 430, 206)
lead(c, cx-30, 400, 140, 400, 208, dx=-20)
lead(c, cx+70, 280, 470, 280, 210)
lead(c, cx, 545, 140, 540, 212, dx=-20)
lead(c, cx+36, 160, 470, 160, 214)
lead(c, cx-62, 360, 140, 330, 108, dx=-20)
c.showPage()

# FIG 3 three states
sheet(c, 3, "FIG. 3")

def state_vehicle(c, cx, top, mode):
    s = 0.70
    nose_y = top
    shoulder = top - 55*s
    wide_bot = top - 250*s
    waist = top - 330*s
    exit_y = top - 430*s
    half = 78*s
    waist_h = 48*s
    exit_h = 70*s
    lip = 18*s
    left = [
        (cx, nose_y),
        (cx-half-lip, shoulder+8*s),
        (cx-half, shoulder),
        (cx-half, wide_bot),
        (cx-waist_h, waist),
        (cx-waist_h+6*s, waist-28*s),
        (cx-exit_h, exit_y),
    ]
    right = [(2*cx-x, y) for x, y in left]
    poly(c, left)
    poly(c, right)
    c.setLineWidth(1.2)
    c.line(cx-exit_h, exit_y, cx+exit_h, exit_y)
    c.setLineWidth(2.2)
    if mode == "stowed":
        c.line(cx-half-8, wide_bot+28, cx-half-8, wide_bot-18)
        c.line(cx+half+8, wide_bot+28, cx+half+8, wide_bot-18)
        return {"skirt_l": (cx-half-8, wide_bot+4), "stow": (cx+half+8, wide_bot+16), "hull": (cx+half, shoulder-40)}
    if mode == "deployed":
        poly(c, [(cx-half-6, wide_bot+8), (cx-exit_h-16, waist-6), (cx-exit_h-12, exit_y+10)], lw=2.2)
        poly(c, [(cx+half+6, wide_bot+8), (cx+exit_h+16, waist-6), (cx+exit_h+12, exit_y+10)], lw=2.2)
        # slide track marks
        c.setLineWidth(1.0)
        c.line(cx-half-2, wide_bot+18, cx-half-2, wide_bot-6)
        return {"skirt": (cx-exit_h-14, waist-20), "track": (cx-half-2, wide_bot+8), "hull": (cx+half, shoulder-40)}
    # landing cleared: small released panel drawn apart
    c.setLineWidth(1.4)
    c.rect(cx+half+18, wide_bot-10, 16, 46, stroke=1, fill=0)
    return {"release": (cx+half+26, wide_bot+12), "hull": (cx-half, shoulder-50)}

a = state_vehicle(c, 150, 650, "stowed")
b = state_vehicle(c, 310, 650, "deployed")
d = state_vehicle(c, 470, 650, "landing")
c.setFont("Helvetica-Bold", 9)
c.drawCentredString(150, 175, "ASCENT")
c.drawCentredString(310, 175, "REENTRY")
c.drawCentredString(470, 175, "LANDING")
c.setFont("Helvetica", 8)
c.drawCentredString(306, 150, "Skirt stowed on ascent, deployed over the waist for reentry, cleared before landing.")

lead(c, a["skirt_l"][0], a["skirt_l"][1], 78, 250, 300, dx=-6)
lead(c, a["stow"][0], a["stow"][1], 150, 700, 302)
lead(c, b["skirt"][0], b["skirt"][1], 250, 250, 306)
lead(c, b["track"][0], b["track"][1], 310, 700, 304)
lead(c, d["release"][0], d["release"][1], 545, 700, 308)
lead(c, d["hull"][0], d["hull"][1], 545, 250, 106)
c.showPage()

# FIG 4 seal close-up
sheet(c, 4, "FIG. 4")
# hull wall
c.setLineWidth(1.6)
c.line(180, 680, 180, 220)
c.line(196, 680, 196, 220)
# skirt outside
c.setLineWidth(1.4)
c.line(250, 640, 250, 200)
c.line(266, 640, 266, 200)
# overlap lip from hull
poly(c, [(196, 600), (236, 600), (236, 560), (250, 560)], lw=1.3)
# track
c.rect(206, 470, 34, 70, stroke=1, fill=0)
c.line(206, 505, 240, 505)
# seal rope
c.circle(223, 430, 10, stroke=1, fill=0)
# purge manifold
c.rect(300, 500, 90, 46, stroke=1, fill=0)
c.rect(300, 400, 90, 40, stroke=1, fill=0)
c.line(300, 420, 250, 420)
c.line(250, 420, 236, 450)
# outlet arrows
c.line(236, 450, 220, 470)
lead(c, 188, 650, 90, 700, 106, dx=-16)
lead(c, 258, 620, 430, 680, 300)
lead(c, 220, 585, 430, 620, 400)
lead(c, 223, 430, 90, 400, 402, dx=-18)
lead(c, 223, 505, 90, 540, 304, dx=-18)
lead(c, 345, 523, 470, 540, 404)
lead(c, 360, 420, 470, 400, 406)
lead(c, 228, 455, 470, 330, 408)
lead(c, 214, 520, 90, 300, 410, dx=-18)
c.setFont("Helvetica", 8)
c.drawString(90, 180, "Overlapping lip, slide track, seal, and positive-pressure purge.")
c.showPage()

# FIG 5 twist variants
sheet(c, 5, "FIG. 5")
panels = [
    (120, 500, "CHEVRON", "chev"),
    (340, 500, "CONICAL", "cone"),
    (120, 230, "ROUNDED", "round"),
    (340, 230, "FREE-FORM", "free"),
]
for x, y, title, kind in panels:
    c.setLineWidth(1.2)
    c.rect(x, y, 150, 150, stroke=1, fill=0)
    c.setFont("Helvetica-Bold", 8)
    c.drawCentredString(x+75, y-14, title)
    c.setLineWidth(0.8)
    if kind == "chev":
        for i in range(5):
            yy = y+20+i*24
            poly(c, [(x+15, yy), (x+45, yy+16), (x+75, yy), (x+105, yy+16), (x+135, yy)], lw=0.8)
    elif kind == "cone":
        for i in range(4):
            c.line(x+20+i*8, y+20, x+75, y+130-i*8)
            c.line(x+130-i*8, y+20, x+75, y+130-i*8)
    elif kind == "round":
        for i in range(4):
            c.arc(x+20+i*8, y+20+i*6, x+130-i*8, y+140-i*4, 200, 140)
    else:
        p = c.beginPath()
        p.moveTo(x+18, y+30)
        p.curveTo(x+40, y+120, x+80, y+20, x+130, y+110)
        c.drawPath(p, stroke=1, fill=0)
        p = c.beginPath()
        p.moveTo(x+22, y+50)
        p.curveTo(x+50, y+130, x+90, y+40, x+128, y+90)
        c.drawPath(p, stroke=1, fill=0)
lead(c, 190, 650, 300, 720, 500)
lead(c, 160, 560, 70, 680, 502, dx=-16)
lead(c, 400, 560, 520, 680, 504)
lead(c, 160, 300, 70, 200, 506, dx=-16)
lead(c, 400, 300, 520, 200, 508)
lead(c, 270, 575, 300, 430, 510)
c.showPage()

# FIG 6 tiers
sheet(c, 6, "FIG. 6")
c.setLineWidth(1.3)
c.rect(196, 640, 220, 40, stroke=1, fill=0)
c.setFont("Helvetica", 10)
c.drawCentredString(306, 655, "Vehicle architecture")
boxes = [
    (80, 430, "TIER C", "C1-C3"),
    (236, 430, "TIER M", "M1-M3"),
    (392, 430, "TIER P", "P1-P3"),
]
for x, y, a, b in boxes:
    c.rect(x, y, 140, 70, stroke=1, fill=0)
    c.setFont("Helvetica-Bold", 10)
    c.drawCentredString(x+70, y+40, a)
    c.setFont("Helvetica", 9)
    c.drawCentredString(x+70, y+22, b)
    c.line(306, 640, x+70, y+70)
c.rect(120, 250, 160, 70, stroke=1, fill=0)
c.rect(330, 250, 160, 70, stroke=1, fill=0)
c.setFont("Helvetica", 9)
c.drawCentredString(200, 285, "Cooling path")
c.drawCentredString(410, 285, "Material path")
c.line(200, 430, 200, 320)
c.line(410, 430, 410, 320)
lead(c, 416, 660, 500, 700, 600)
lead(c, 90, 465, 70, 560, 602, dx=-8)
lead(c, 250, 465, 230, 560, 604)
lead(c, 520, 465, 545, 560, 606)
lead(c, 130, 285, 70, 220, 608, dx=-8)
lead(c, 480, 285, 520, 220, 610)
c.setFont("Helvetica", 8)
c.drawString(90, 160, "First-order modeled trade study. Not wind-tunnel or hot-fire tested.")
c.drawString(90, 148, "Cooling and material paths are optional ship and engine upgrades only.")
c.showPage()

# FIG 7 modular pods
sheet(c, 7, "FIG. 7")
cx = 250
# stacked cylinders
c.setLineWidth(1.5)
# nose
poly(c, [(cx, 710), (cx-55, 660), (cx+55, 660), (cx, 710)])
sections = [
    (600, 660, "706"),
    (530, 600, "708"),
    (460, 530, "710"),
    (390, 460, "712"),
]
c.line(cx-55, 660, cx-55, 390)
c.line(cx+55, 660, cx+55, 390)
for y0, y1, num in sections:
    c.line(cx-55, y0, cx+55, y0)
# aft nozzle hint
poly(c, [(cx-55, 390), (cx-32, 340), (cx-48, 300)])
poly(c, [(cx+55, 390), (cx+32, 340), (cx+48, 300)])
c.line(cx-48, 300, cx+48, 300)
lead(c, cx+20, 695, 360, 710, 700)
lead(c, cx+55, 630, 360, 640, 702)
lead(c, cx-55, 630, 120, 680, 704, dx=-18)
lead(c, cx, 630, 360, 610, 706)
lead(c, cx, 565, 360, 560, 708)
lead(c, cx, 495, 360, 500, 710)
lead(c, cx, 425, 360, 430, 712)
# full disk
c.setLineWidth(1.2)
c.circle(150, 250, 42, stroke=1, fill=0)
c.circle(150, 250, 8, stroke=1, fill=0)
lead(c, 150, 292, 90, 320, 714, dx=-8)
c.setFont("Helvetica", 8)
c.drawCentredString(150, 190, "FULL DISK")
# partial disk
c.circle(280, 250, 42, stroke=1, fill=0)
c.line(280, 250, 322, 250)
c.line(280, 250, 280, 292)
p = c.beginPath()
p.moveTo(280, 250)
p.lineTo(322, 250)
p.arcTo(238, 208, 322, 292, 0, 90)
c.drawPath(p, stroke=1, fill=0)
lead(c, 300, 270, 330, 330, 716)
c.drawCentredString(280, 190, "PARTIAL DISK")
# interior one room / multi room
c.rect(400, 210, 70, 90, stroke=1, fill=0)
lead(c, 435, 300, 400, 330, 718)
c.drawCentredString(435, 190, "ONE ROOM")
c.rect(490, 210, 80, 90, stroke=1, fill=0)
c.line(490, 255, 570, 255)
c.line(530, 210, 530, 300)
lead(c, 568, 298, 575, 330, 720)
c.setFont("Helvetica", 7)
c.drawString(494, 272, "722")
c.drawString(536, 272, "724")
c.drawString(494, 226, "726")
c.drawString(536, 226, "728")
c.setFont("Helvetica", 8)
c.drawCentredString(530, 190, "MORE ROOMS")
lead(c, 548, 230, 575, 200, 730)
c.setFont("Helvetica", 8)
c.drawString(90, 150, "Modular cylinder sections as interchangeable quick-drop pods.")
c.drawString(90, 138, "Interiors use the whole volume as one room or more than one room.")
c.showPage()

# FIG 8 interlock
sheet(c, 8, "FIG. 8")
# ring
c.setLineWidth(1.6)
c.circle(300, 560, 110, stroke=1, fill=0)
c.circle(300, 560, 86, stroke=1, fill=0)
lead(c, 300, 670, 430, 710, 800)
# teeth around ring: mix marks
import math
for i in range(12):
    a = math.radians(i*30)
    x = 300 + 98*math.cos(a)
    y = 560 + 98*math.sin(a)
    c.rect(x-5, y-5, 10, 10, stroke=1, fill=0)
# T teeth panel
c.setLineWidth(1.2)
c.rect(70, 300, 140, 120, stroke=1, fill=0)
poly(c, [(95, 330), (95, 380), (120, 380), (120, 395), (160, 395), (160, 380), (185, 380), (185, 330)], lw=1.2)
c.setFont("Helvetica-Bold", 8)
c.drawCentredString(140, 286, "T 90-DEGREE TEETH")
lead(c, 140, 395, 70, 440, 802, dx=-8)
# chevron
c.rect(235, 300, 140, 120, stroke=1, fill=0)
poly(c, [(255, 330), (305, 400), (355, 330)], lw=1.3)
c.drawCentredString(305, 286, "CARET CHEVRON")
lead(c, 275, 370, 175, 455, 804, dx=-18)
# bulbs
c.rect(400, 300, 150, 120, stroke=1, fill=0)
c.circle(445, 360, 16, stroke=1, fill=0)
c.rect(437, 328, 16, 20, stroke=1, fill=0)
poly(c, [(490, 340), (530, 340), (530, 372), (510, 388), (490, 372)], lw=1.2)
c.drawCentredString(475, 286, "BULB LUGS")
lead(c, 500, 365, 560, 440, 806)
lead(c, 445, 376, 430, 450, 808)
lead(c, 520, 350, 560, 320, 810)
# twist and stroke
c.line(180, 200, 430, 200)
c.line(180, 180, 430, 180)
# arrow twist
c.line(200, 230, 280, 230)
c.line(280, 230, 268, 236)
c.line(280, 230, 268, 224)
lead(c, 240, 230, 120, 240, 812, dx=-16)
# axial stroke
c.line(470, 250, 470, 190)
c.line(470, 190, 464, 202)
c.line(470, 190, 476, 202)
lead(c, 470, 220, 520, 240, 814)
# latch
c.rect(250, 120, 50, 28, stroke=1, fill=0)
lead(c, 275, 134, 200, 110, 816, dx=-16)
c.rect(330, 120, 50, 28, stroke=1, fill=0)
lead(c, 355, 134, 420, 110, 818)
# seam
c.line(120, 160, 120, 90)
c.line(132, 160, 132, 90)
poly(c, [(132, 140), (150, 140), (150, 124), (160, 124)], lw=1.0)
c.circle(146, 108, 6, stroke=1, fill=0)
lead(c, 150, 140, 70, 150, 820, dx=-16)
lead(c, 146, 108, 70, 90, 822, dx=-16)
lead(c, 160, 124, 190, 80, 824)
c.setFont("Helvetica", 8)
c.drawString(250, 78, "Push-and-twist ring: T teeth, caret chevron, and rounded or flat block-bulb lugs,")
c.drawString(250, 66, "with secondary latch, latch-only release, overlapping seam lip, seal, and purge.")
c.showPage()

c.save()
os.chmod(OUT, 0o600)
print("wrote", OUT)
