#!/usr/bin/env python3
"""Lower the FIG. 2 cluster-fed combustion chambers in MYSTERIUM-BUNDLE-11 drawings.

The chambers move down from the upper barrel to the aft engine-bay bulkhead /
throat-manifold entrance immediately above the hull-integrated nozzle throat.
Short feed lines and a short convergence into the hull throat are drawn.
All reference numerals are preserved. FIGS. 3-14 are left unchanged.
"""
import os
import pymupdf
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors

os.umask(0o077)
BASE = "/workspace/legal/bundle-11-rocket-nozzle-skirt-2026-12-27"
SRC = f"{BASE}/backups/pre-lower-combustions-65sheets/03-DRAWINGS-BUNDLE-11.pdf"
PAGE2 = "/tmp/b11-combust/fig2-lowered.pdf"
OUT = f"{BASE}/03-DRAWINGS-BUNDLE-11.pdf"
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

c = canvas.Canvas(PAGE2, pagesize=letter)
sheet(c, 2, "FIG. 2")
cx = 300
# outer hull section (unchanged)
poly(c, [(cx-110, 680), (cx-110, 470), (cx-62, 360), (cx-58, 300), (cx-95, 210)])
poly(c, [(cx+110, 680), (cx+110, 470), (cx+62, 360), (cx+58, 300), (cx+95, 210)])
c.setLineWidth(1.4)
c.line(cx-95, 210, cx+95, 210)

# aft engine-bay bulkhead, just above the lowered cluster
c.setLineWidth(1.0)
c.line(cx-110, 478, cx+110, 478)

# short, direct propellant feed plumbing from the bulkhead into each chamber top
c.setLineWidth(0.8)
c.line(cx-48, 470, cx+48, 470)
for dx in (-48, 0, 48):
    c.line(cx+dx, 478, cx+dx, 462)

# lowered combustors: chamber tops just under the bulkhead,
# individual throat exits immediately above the hull-integrated nozzle throat
for dx in (-48, 0, 48):
    c.setLineWidth(1.1)
    c.rect(cx+dx-16, 392, 32, 70, stroke=1, fill=0)
    poly(c, [(cx+dx-10, 392), (cx+dx-4, 370), (cx+dx+4, 370), (cx+dx+10, 392)], lw=1.0)
    c.setLineWidth(1.0)
    c.line(cx+dx-12, 437, cx+dx+12, 437)

# short convergence from the individual throats into the throat manifold,
# then clean expansion into the hull-integrated bell
c.setLineWidth(0.9)
c.line(cx-48, 370, cx-30, 348)
c.line(cx, 370, cx, 350)
c.line(cx+48, 370, cx+30, 348)
poly(c, [(cx-62, 366), (cx-32, 346), (cx-50, 316), (cx-88, 220)], lw=1.0)
poly(c, [(cx+62, 366), (cx+32, 346), (cx+50, 316), (cx+88, 220)], lw=1.0)
# staged inflection ticks at the throat-manifold turn
c.setLineWidth(1.0)
c.line(cx-40, 346, cx-26, 346)
c.line(cx+26, 346, cx+40, 346)

# vector arrows (unchanged)
c.setLineWidth(0.9)
c.line(cx-20, 190, cx-36, 160)
c.line(cx+20, 190, cx+36, 160)
c.line(cx, 190, cx, 155)

# leaders retargeted to the moved features; numeral text positions unchanged
lead(c, cx+64, 427, 470, 620, 200)
lead(c, cx-64, 427, 140, 620, 202, dx=-20)
lead(c, cx+52, 381, 470, 500, 204)
lead(c, cx, 328, 470, 430, 206)
lead(c, cx-40, 346, 140, 400, 208, dx=-20)
lead(c, cx+68, 280, 470, 280, 210)
lead(c, cx-60, 437, 140, 540, 212, dx=-20)
lead(c, cx+36, 160, 470, 160, 214)
lead(c, cx-62, 360, 140, 330, 108, dx=-20)
c.showPage()
c.save()

# FIG. 1: lower the internal combustor cluster so the throat tips sit just above
# the narrowest hull-throat station, with a short bulkhead and short feed lines.
PAGE1 = "/tmp/b11-combust/fig1-lowered.pdf"
c1 = canvas.Canvas(PAGE1, pagesize=letter)
sheet(c1, 1, "FIG. 1")
cx = 300
s = 1.05
top = 700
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
poly(c1, left)
poly(c1, right)
c1.setLineWidth(1.2)
c1.line(cx-exit_h, exit_y, cx+exit_h, exit_y)

# lowered cluster: original bottoms were waist+18*s; drop by 28 pt
drop = 28
chamber_bottom = waist + 18*s - drop
chamber_top = chamber_bottom + 28*s
tip_y = waist + 6*s - drop
# bulkhead just above the lowered chamber tops, spanning the local hull
bh_y = chamber_top + 12
# local hull half-width at bulkhead, interpolated on the taper
# taper from wide_bot (half) to waist (waist_h)
if bh_y >= waist:
    frac = (wide_bot - bh_y) / (wide_bot - waist)
    bh_half = half - frac * (half - waist_h)
else:
    bh_half = waist_h
c1.setLineWidth(0.9)
c1.line(cx - bh_half, bh_y, cx + bh_half, bh_y)
c1.setLineWidth(0.7)
feed_y = chamber_top + 6
c1.line(cx - 22*s, feed_y, cx + 22*s, feed_y)
c1.setLineWidth(0.8)
for dx in (-22*s, 0, 22*s):
    c1.rect(cx+dx-7*s, chamber_bottom, 14*s, 28*s, stroke=1, fill=0)
    c1.line(cx+dx-5*s, chamber_bottom, cx+dx, tip_y)
    c1.line(cx+dx+5*s, chamber_bottom, cx+dx, tip_y)
    c1.line(cx+dx, bh_y, cx+dx, chamber_top)

lead(c1, cx, nose_y, 430, 690, 102)
lead(c1, cx+half+16, shoulder+6, 455, 640, 104)
lead(c1, cx+half, shoulder-70, 455, 560, 106)
lead(c1, cx+52, waist, 455, 430, 108)
lead(c1, cx+50, waist-30, 455, 390, 110)
lead(c1, cx+46, waist-55, 455, 350, 112)
lead(c1, cx+62, exit_y+28, 455, 310, 114)
lead(c1, cx+70, exit_y, 455, 270, 116)
lead(c1, cx-78, shoulder-40, 150, 560, 100, dx=-18)
# point 200 at the left edge of the lowered left combustor
lead(c1, cx-22*s-7*s, (chamber_bottom+chamber_top)/2, 150, 400, 200, dx=-22)
c1.setFont("Helvetica", 8)
c1.drawString(150, 250, "100  vehicle")
c1.drawString(150, 238, "200  combustor cluster")
c1.showPage()
c1.save()

src = pymupdf.open(SRC)
assert src.page_count == 14
new = pymupdf.open(PAGE2)
assert new.page_count == 1
src.delete_page(1)
src.insert_pdf(new, start_at=1)
fig1 = pymupdf.open(PAGE1)
assert fig1.page_count == 1
src.delete_page(0)
src.insert_pdf(fig1, start_at=0)
src.save(OUT, garbage=3, deflate=True)
os.chmod(OUT, 0o600)
print("wrote", OUT, "pages", pymupdf.open(OUT).page_count)
