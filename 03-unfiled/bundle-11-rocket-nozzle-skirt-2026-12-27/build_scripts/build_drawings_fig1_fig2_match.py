#!/usr/bin/env python3
"""Match Bundle 11 FIG. 1 and FIG. 2 and seal the hot-gas path.

FIG. 2 is a zoomed cutaway of FIG. 1's aft propulsion section, using the same
outer profile and the same combustor, bulkhead, feed, throat, and bell geometry.
The combustor throats, throat manifold, and inner bell form one continuous
sealed channel to the open aft exit. The outer hull is a closed wall outside
that channel, with wall-thickness hatching between the inner bell and the hull.
"""
import os
import pymupdf
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors

os.umask(0o077)
BASE = "/workspace/legal/bundle-11-rocket-nozzle-skirt-2026-12-27"
SRC = f"{BASE}/backups/pre-fig1-fig2-match-65sheets/03-DRAWINGS-BUNDLE-11.pdf"
P1 = "/tmp/b11-match/fig1.pdf"
P2 = "/tmp/b11-match/fig2.pdf"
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

# Shared aft geometry in FIG. 1 reportlab coordinates.
# Outer left stations, mirrored about cx=300.
CX = 300.0
OUTER = [
    (218.1, 437.5),  # barrel / taper start
    (249.6, 353.5),  # moderate waist
    (255.9, 324.1),  # staged narrow station
    (226.5, 248.5),  # exit
]
BARREL_TOP = 642.2

# Lowered combustors, unchanged stations from the previous correction.
CH_TOP = 373.8
CH_BOT = 344.4
TIP = 331.8
CH_W = 14.7
CH_DX = (-23.15, 0.0, 23.15)
BULK = 385.8
FEED = 379.8

# Sealed inner channel.
# Nozzle exits have a short width so the duct walls join the lips.
EXIT_HALF = 2.6
MAN_Y = 326.0          # throat-manifold
THROAT_Y = 318.5       # shared throat, just below the narrow hull station
THROAT_HALF = 22.0
BELL_EXIT_HALF = 64.0  # inner exit, inset from outer exit half 73.5
EXIT_Y = 248.5

def nozzle_lips(dx):
    cx = CX + dx
    return (cx - EXIT_HALF, TIP), (cx + EXIT_HALF, TIP)

def bell_points(side, n=28):
    """Rao-like parabolic bell from shared throat to inner exit. side=-1 left, +1 right."""
    x0 = CX + side * THROAT_HALF
    y0 = THROAT_Y
    x1 = CX + side * BELL_EXIT_HALF
    y1 = EXIT_Y
    # Control chosen so the wall turns outward quickly, then back toward axial.
    xc = CX + side * (THROAT_HALF + 0.78 * (BELL_EXIT_HALF - THROAT_HALF))
    yc = y0 - 0.28 * (y0 - y1)
    pts = []
    for i in range(n + 1):
        t = i / n
        x = (1-t)**2 * x0 + 2*(1-t)*t * xc + t**2 * x1
        y = (1-t)**2 * y0 + 2*(1-t)*t * yc + t**2 * y1
        pts.append((x, y))
    return pts

def outer_half_at(y):
    """Left outer-hull half-width at reportlab y, along the aft profile."""
    pts = OUTER
    if y >= pts[0][1]:
        return CX - pts[0][0]
    for (x_a, y_a), (x_b, y_b) in zip(pts, pts[1:]):
        if y_b <= y <= y_a:
            t = (y_a - y) / (y_a - y_b)
            x = x_a + t * (x_b - x_a)
            return CX - x
    return CX - pts[-1][0]

class Xform:
    def __init__(self, scale, exit_y):
        self.s = scale
        self.exit_y = exit_y
    def __call__(self, x, y):
        return (CX + (x - CX) * self.s, self.exit_y + (y - EXIT_Y) * self.s)
    def d(self, v):
        return v * self.s

def draw_aft_internals(c, xf, lw=1.0):
    """Draw bulkhead, feeds, combustors, and the sealed channel."""
    s = xf.s
    # bulkhead across the hull at this station
    bh_half = outer_half_at(BULK)
    c.setLineWidth(0.9 * max(s, 0.8))
    c.line(*xf(CX - bh_half, BULK), *xf(CX + bh_half, BULK))
    # short feed header and drops
    c.setLineWidth(0.7 * max(s, 0.8))
    c.line(*xf(CX + CH_DX[0], FEED), *xf(CX + CH_DX[2], FEED))
    for dx in CH_DX:
        c.line(*xf(CX + dx, BULK), *xf(CX + dx, CH_TOP))

    # combustors and converging throats, closed down to a short exit width
    for dx in CH_DX:
        x, y = xf(CX + dx - CH_W/2, CH_BOT)
        c.setLineWidth(0.9)
        c.rect(x, y, CH_W * s, (CH_TOP - CH_BOT) * s, stroke=1, fill=0)
        left_lip, right_lip = nozzle_lips(dx)
        poly(c, [
            xf(CX + dx - CH_W/2 + 1.4, CH_BOT),
            xf(*left_lip),
            xf(*right_lip),
            xf(CX + dx + CH_W/2 - 1.4, CH_BOT),
        ], lw=0.9)
        # throttle mark
        c.setLineWidth(0.7)
        c.line(*xf(CX + dx - 4.2, (CH_TOP + CH_BOT) / 2 + 2), *xf(CX + dx + 4.2, (CH_TOP + CH_BOT) / 2 + 2))

    # Continuous sealed duct.
    # A collector plate at the nozzle-exit station joins the nozzle lips, so the
    # only openings are the three throat exits into the manifold. Side walls then
    # converge to the shared throat and continue as the inner bell.
    lips = [nozzle_lips(dx) for dx in CH_DX]
    left_outer_lip = lips[0][0]
    right_outer_lip = lips[2][1]
    c.setLineWidth(0.9)
    # close the gaps between adjacent nozzle exits, and do not cross the exits
    c.line(*xf(*lips[0][1]), *xf(*lips[1][0]))
    c.line(*xf(*lips[1][1]), *xf(*lips[2][0]))

    left_bell = bell_points(-1)
    right_bell = bell_points(1)
    left_duct = [left_outer_lip, (CX - THROAT_HALF, THROAT_Y)] + left_bell[1:]
    right_duct = [right_outer_lip, (CX + THROAT_HALF, THROAT_Y)] + right_bell[1:]
    poly(c, [xf(*p) for p in left_duct], lw=1.05)
    poly(c, [xf(*p) for p in right_duct], lw=1.05)

    # Exit lips close the wall thickness between inner bell and outer hull.
    c.setLineWidth(1.0)
    c.line(*xf(CX - BELL_EXIT_HALF, EXIT_Y), *xf(OUTER[-1][0], EXIT_Y))
    c.line(*xf(CX + BELL_EXIT_HALF, EXIT_Y), *xf(CX + (CX - OUTER[-1][0]), EXIT_Y))
    # open exit plane across the inner bell mouth
    c.setLineWidth(0.8)
    c.line(*xf(CX - BELL_EXIT_HALF, EXIT_Y), *xf(CX + BELL_EXIT_HALF, EXIT_Y))

    # Inner liner just inside the outer hull, from below the bulkhead to the exit,
    # showing the structural wall as a closed double boundary outside the gas path.
    liner_off = 5.2
    liner = []
    samples = []
    y = BULK - 2
    while y >= EXIT_Y - 0.01:
        samples.append(y)
        y -= 4.0
    if samples[-1] != EXIT_Y:
        samples.append(EXIT_Y)
    for yy in samples:
        liner.append((CX - (outer_half_at(yy) - liner_off), yy))
    poly(c, [xf(*p) for p in liner], lw=0.7)
    poly(c, [xf(2*CX - p[0], p[1]) for p in liner], lw=0.7)

    # Hatch the wall thickness between outer hull and inner liner.
    c.setLineWidth(0.35)
    yy = BULK - 8
    while yy > EXIT_Y + 3:
        oh = outer_half_at(yy)
        c.line(*xf(CX - oh + 0.6, yy), *xf(CX - oh + liner_off - 0.5, yy - 3.2))
        c.line(*xf(CX + oh - 0.6, yy), *xf(CX + oh - liner_off + 0.5, yy - 3.2))
        yy -= 7.5

    # staged inflection ticks on the expanding bell, shortly below the throat
    tick_y = THROAT_Y - 16
    # find bell x near tick_y
    def bell_x(side, ytarget):
        pts = bell_points(side)
        for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
            if y2 <= ytarget <= y1:
                t = (y1 - ytarget) / (y1 - y2) if y1 != y2 else 0
                return x1 + t * (x2 - x1)
        return pts[-1][0]
    lx = bell_x(-1, tick_y)
    rx = bell_x(1, tick_y)
    c.setLineWidth(0.8)
    c.line(*xf(lx - 5, tick_y), *xf(lx + 4, tick_y))
    c.line(*xf(rx - 4, tick_y), *xf(rx + 5, tick_y))
    return dict(tick_y=tick_y, lx=lx, rx=rx, bh_half=bh_half)

def draw_exit_arrows(c, xf):
    """Strictly downward exhaust arrows below the open exit."""
    c.setLineWidth(0.9)
    base = EXIT_Y - 8
    tip = EXIT_Y - 28
    for dx in (-16, 0, 16):
        x1, y1 = xf(CX + dx, base)
        x2, y2 = xf(CX + dx, tip)
        c.line(x1, y1, x2, y2)
        ah = 4.2 * xf.s
        c.line(x2, y2, x2 - ah * 0.45, y2 + ah)
        c.line(x2, y2, x2 + ah * 0.45, y2 + ah)

# ---------------- FIG 1 ----------------
c = canvas.Canvas(P1, pagesize=letter)
sheet(c, 1, "FIG. 1")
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
    (CX, nose_y),
    (CX-half-lip, shoulder+8*s),
    (CX-half, shoulder),
    (CX-half, wide_bot),
    (CX-waist_h, waist),
    (CX-waist_h+6*s, waist-28*s),
    (CX-exit_h, exit_y),
]
right = [(2*CX-x, y) for x, y in left]
poly(c, left)
poly(c, right)
# exit plane is redrawn by the sealed-channel lips and mouth

xf1 = Xform(1.0, EXIT_Y)
info1 = draw_aft_internals(c, xf1)

lead(c, CX, nose_y, 430, 690, 102)
lead(c, CX+half+16, shoulder+6, 455, 640, 104)
lead(c, CX+half, shoulder-70, 455, 560, 106)
lead(c, CX+52, waist, 455, 430, 108)
lead(c, CX+50, waist-30, 455, 390, 110)
lead(c, CX+46, waist-55, 455, 350, 112)
lead(c, CX+62, exit_y+28, 455, 310, 114)
lead(c, CX+70, exit_y, 455, 270, 116)
lead(c, CX-78, shoulder-40, 150, 560, 100, dx=-18)
lead(c, CX-22*s-7*s, (CH_BOT+CH_TOP)/2, 150, 400, 200, dx=-22)
c.setFont("Helvetica", 8)
c.drawString(150, 250, "100  vehicle")
c.drawString(150, 238, "200  combustor cluster")
c.showPage()
c.save()

# ---------------- FIG 2 ----------------
# Zoom of the same aft section. Scale maps FIG. 1 barrel half-width onto 110 pt.
SCALE = 110.0 / (CX - OUTER[0][0])
EXIT2 = 198.0
xf2 = Xform(SCALE, EXIT2)

c = canvas.Canvas(P2, pagesize=letter)
sheet(c, 2, "FIG. 2")

# outer cutaway: barrel from above the bulkhead down through the same aft profile
top_y = 690.0
barrel_half = CX - OUTER[0][0]
left_outer = [(CX - barrel_half * SCALE, top_y)]
# map shared outer stations
for x, y in OUTER:
    left_outer.append(xf2(x, y))
# the first mapped station is the taper start; connect barrel
poly(c, left_outer, lw=1.4)
poly(c, [(2*CX - x, y) for x, y in left_outer], lw=1.4)

info2 = draw_aft_internals(c, xf2)
draw_exit_arrows(c, xf2)

# leaders, numeral text positions kept in the same general places
# 200 cluster -> right combustor outer side
rx = xf2(CX + CH_DX[2] + CH_W/2, (CH_TOP + CH_BOT) / 2)
lead(c, rx[0], rx[1], 470, 620, 200)
# 202 compact combustor -> left combustor outer side
lx = xf2(CX + CH_DX[0] - CH_W/2, (CH_TOP + CH_BOT) / 2)
lead(c, lx[0], lx[1], 140, 620, 202, dx=-20)
# 212 differential throttle -> left throttle mark
lt = xf2(CX + CH_DX[0] - 4.2, (CH_TOP + CH_BOT) / 2 + 2)
lead(c, lt[0], lt[1], 140, 540, 212, dx=-20)
# 204 individual throat -> right nozzle
rt = xf2(CX + CH_DX[2] + EXIT_HALF, TIP)
lead(c, rt[0], rt[1], 470, 500, 204)
# 206 shared expansion -> center of manifold/bell entrance
se = xf2(CX, THROAT_Y - 8)
lead(c, se[0], se[1], 470, 430, 206)
# 208 staged inflection -> left tick
inf = xf2(info2["lx"] - 5, info2["tick_y"])
lead(c, inf[0], inf[1], 140, 400, 208, dx=-20)
# 210 shared expansion wall -> right outer bell wall
wall_y = EXIT_Y + 36
wall_x = CX + outer_half_at(wall_y)
wp = xf2(wall_x, wall_y)
lead(c, wp[0], wp[1], 470, 280, 210)
# 214 vectored exhaust -> right downward arrow
ar = xf2(CX + 16, EXIT_Y - 20)
lead(c, ar[0], ar[1], 470, 160, 214)
# 108 moderate waist
wz = xf2(OUTER[1][0], OUTER[1][1])
lead(c, wz[0], wz[1], 140, 330, 108, dx=-20)

c.showPage()
c.save()

src = pymupdf.open(SRC)
assert src.page_count == 14
f1 = pymupdf.open(P1)
f2 = pymupdf.open(P2)
src.delete_page(1)
src.insert_pdf(f2, start_at=1)
src.delete_page(0)
src.insert_pdf(f1, start_at=0)
src.save(OUT, garbage=3, deflate=True)
os.chmod(OUT, 0o600)
print("wrote", OUT, "pages", pymupdf.open(OUT).page_count, "scale", round(SCALE, 4))
