import os
os.umask(0o077)
import math
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.pdfbase.pdfmetrics import stringWidth

OUT = '/workspace/heliomesh-choices-build/fig22.pdf'
c = canvas.Canvas(OUT, pagesize=letter)
W, H = letter
c.setStrokeColorRGB(0,0,0); c.setFillColorRGB(0,0,0)

def txt(x, y, s, size=7.0, bold=False, center=False, right=False):
    f = 'Helvetica-Bold' if bold else 'Helvetica'
    c.setFont(f, size)
    if center: x -= stringWidth(s, f, size)/2
    if right: x -= stringWidth(s, f, size)
    c.drawString(x, y, s)

def num(x, y, s, tx, ty, size=8.5):
    # numeral baseline at (x,y); leader from numeral toward target (tx,ty)
    txt(x, y, s, size, bold=True)
    w = stringWidth(s, 'Helvetica-Bold', size)
    cx, cy = x + w/2, y + size*0.35
    dx, dy = tx-cx, ty-cy
    L = math.hypot(dx, dy)
    # start leader just outside the numeral text
    gap = max(w/2, size*0.6) + 2
    sx, sy = cx + dx/L*gap*0.9, cy + dy/L*gap*0.7
    c.setLineWidth(0.5); c.line(sx, sy, tx, ty)

def arrow(x1, y1, x2, y2, w=0.8, head=6):
    c.setLineWidth(w); c.line(x1, y1, x2, y2)
    a = math.atan2(y2-y1, x2-x1)
    p = c.beginPath(); p.moveTo(x2, y2)
    p.lineTo(x2 - head*math.cos(a-0.4), y2 - head*math.sin(a-0.4))
    p.lineTo(x2 - head*math.cos(a+0.4), y2 - head*math.sin(a+0.4))
    p.close(); c.drawPath(p, stroke=0, fill=1)

def wavy(x1, y1, x2, y2, amp=2.0, n=14, w=0.7):
    c.setLineWidth(w)
    p = c.beginPath(); p.moveTo(x1, y1)
    dx, dy = x2-x1, y2-y1; L = math.hypot(dx, dy); nx, ny = -dy/L, dx/L
    steps = n*4
    for k in range(1, steps+1):
        t = k/steps; off = amp*math.sin(t*n*2*math.pi)
        p.lineTo(x1+dx*t+nx*off, y1+dy*t+ny*off)
    c.drawPath(p, stroke=1, fill=0)

def box(x, y, w, h, lw=1.0):
    c.setLineWidth(lw); c.rect(x, y, w, h, stroke=1, fill=0)

def circ(x, y, r, lw=1.0):
    c.setLineWidth(lw); c.circle(x, y, r, stroke=1, fill=0)

def blines(x, y, w, h, lines, size=6.5):
    n = len(lines); lead = size + 1.5
    top = y + h/2 + (n*lead)/2 - size + 1
    for k, s in enumerate(lines):
        txt(x + w/2, top - k*lead, s, size, center=True)

txt(W/2, 752, '22/22', 10, center=True)
txt(W/2, 52, 'FIG. 22', 13, center=True)

LX0, LX1, RX0, RX1 = 40, 296, 316, 572
RT, RM, RB = (506, 724), (284, 502), (62, 280)
panels = [((LX0, LX1), RT, '(a) HM-C2  DUAL-WAVELENGTH ATMOSPHERIC COMPENSATION'),
          ((RX0, RX1), RT, '(b) HM-C3  METAMATERIAL GROUND CONCENTRATOR'),
          ((LX0, LX1), RM, '(c) HM-C4  LUNAR CRATER RIM PASSIVE RELAY TOWER'),
          ((RX0, RX1), RM, '(d) HM-C5  MM-WAVE WILDLIFE AND AIRSPACE CURTAIN'),
          ((LX0, LX1), RB, '(e) HM-C6  COUNTER-ROTATING FLYWHEEL BUFFER'),
          ((RX0, RX1), RB, '(f) HM-C7  CRYPTOGRAPHIC POWER-DOCKING LEDGER')]
for (x0, x1), (y0, y1), title in panels:
    box(x0, y0, x1-x0, y1-y0, 0.8)
    txt((x0+x1)/2, y1-13, title, 7.0, bold=True, center=True)

# ================= (a) HM-C2 : x 40-296, y 506-724
box(58, 676, 96, 26); blines(58, 676, 96, 26, ['ORBITAL TRANSMITTER', '510'])
box(168, 679, 44, 20); blines(168, 679, 44, 20, ['PROBE'], 6.5)
c.setLineWidth(0.8); c.line(154, 689, 168, 689)
num(226, 684, '2202', 213, 689)
# beams
c.setLineWidth(1.6); c.line(100, 676, 112, 596)        # 1550 nm power beam
wavy(112, 676, 126, 596, 1.8, 11, 0.7)                  # probe
num(146, 648, '2204', 112, 646)
num(48, 636, '2200', 90, 634)
# cloud
c.setLineWidth(0.8)
for cx, cy, r in [(104, 612, 11), (116, 617, 13), (130, 612, 11), (117, 607, 9)]:
    c.circle(cx, cy, r, stroke=1, fill=0)
txt(150, 610, 'CLOUD', 6.5)
# ground line
c.setLineWidth(1.0); c.line(48, 552, 288, 552)
box(84, 526, 70, 26); blines(84, 526, 70, 26, ['GROUND HUB', '800'])
box(158, 526, 40, 26); blines(158, 526, 40, 26, ['PROBE', 'RX'], 6.5)
num(208, 534, '2206', 199, 539)
# switch left, alternate right (above ground line)
box(48, 560, 44, 24); blines(48, 560, 44, 24, ['SWITCH', 'HUB / MW'], 6)
num(48, 594, '2208', 62, 585)
box(206, 560, 82, 24); blines(206, 560, 82, 24, ['ALTERNATE HUB', 'OR MW RECTENNA'], 6)
arrow(92, 572, 202, 572, 0.7)
c.setLineWidth(0.6); c.line(70, 560, 100, 552)
c.line(240, 560, 200, 552)
txt(168, 516, 'PROBE 1064 OR 1310 NM CO-PROPAGATES WITH 1550 NM', 6, center=True)

# ================= (b) HM-C3 : x 316-572, y 506-724
rx0, ry0, rw, rh = 382, 576, 124, 100
box(rx0, ry0, rw, rh, 1.2)
for gx in range(1, 5):
    c.setLineWidth(0.4); c.line(rx0+gx*rw/5, ry0, rx0+gx*rw/5, ry0+rh)
for gy in range(1, 4):
    c.setLineWidth(0.4); c.line(rx0, ry0+gy*rh/4, rx0+rw, ry0+gy*rh/4)
txt(rx0+rw/2, ry0+rh/2-3, 'RECTENNA 802', 7.5, center=True)
ts = 11
for k in range(6):
    yy = ry0 + k*(rh/6) + 2.5
    box(rx0-ts-4, yy, ts, ts, 0.6); box(rx0+rw+4, yy, ts, ts, 0.6)
for k in range(7):
    xx = rx0 + k*(rw/7) + 3
    box(xx, ry0+rh+4, ts, ts, 0.6); box(xx, ry0-ts-4, ts, ts, 0.6)
for (tx, ty) in [(rx0-ts-4, ry0+2.5), (rx0+rw+4, ry0+rh-rh/6+2.5)]:
    pass
# tile diagonals
for k in range(6):
    yy = ry0 + k*(rh/6) + 2.5
    for xx in (rx0-ts-4, rx0+rw+4):
        c.setLineWidth(0.4); c.line(xx+2, yy+2, xx+ts-2, yy+ts-2)
for k in range(7):
    xx = rx0 + k*(rw/7) + 3
    for yy in (ry0+rh+4, ry0-ts-4):
        c.setLineWidth(0.4); c.line(xx+2, yy+2, xx+ts-2, yy+ts-2)
num(530, 690, '2222', 520, 688)
# spill arrows from outside redirected inward onto rectenna
arrow(328, 690, 364, 682, 0.7)
arrow(330, 556, 364, 562, 0.7)
num(322, 694, '2224', 344, 688)
num(322, 518, '2220', 366, 560)
txt(444, 518, 'TILES REDIRECT SIDELOBE SPILL ONTO RECTENNA', 6, center=True)

# ================= (c) HM-C4 : x 40-296, y 284-502
circ(64, 470, 9, 0.9)
for k in range(8):
    a = k*math.pi/4
    c.setLineWidth(0.6); c.line(64+12*math.cos(a), 470+12*math.sin(a), 64+16*math.cos(a), 470+16*math.sin(a))
txt(64, 450, 'SUNLIGHT', 6, center=True)
c.setLineWidth(1.1)
p = c.beginPath(); p.moveTo(48, 330); p.lineTo(92, 330); p.lineTo(106, 392)
p.lineTo(124, 322); p.lineTo(212, 318); p.lineTo(236, 322); p.lineTo(262, 372); p.lineTo(290, 340)
c.drawPath(p, stroke=1, fill=0)
txt(180, 296, 'PERMANENTLY SHADOWED CRATER', 6, center=True)
c.setLineWidth(1.0); c.line(106, 392, 106, 436); c.line(100, 392, 112, 392)
num(116, 404, '2240', 107, 410)
c.setLineWidth(2.0); c.line(94, 442, 118, 432)
num(124, 444, '2242', 117, 437)
box(206, 466, 74, 18, 0.9); blines(206, 466, 74, 18, ['LUNAR HUB 600'], 6.5)
arrow(206, 466, 117, 437, 1.2)
arrow(104, 434, 176, 330, 1.2)
num(150, 384, '2244', 141, 380)
box(166, 322, 30, 10, 0.9)
num(206, 336, '2246', 196, 330)

# ================= (d) HM-C5 : x 316-572, y 284-502
c.setLineWidth(1.0); c.line(324, 318, 564, 318)
box(408, 322, 72, 20, 1.0); blines(408, 322, 72, 20, ['GROUND HUB 800'], 6.5)
c.setLineWidth(0.7); c.line(412, 342, 392, 466); c.line(476, 342, 496, 466)
txt(444, 452, 'BEAM', 6, center=True); txt(444, 443, 'CORRIDOR', 6, center=True)
box(330, 322, 34, 16, 0.9); blines(330, 322, 34, 16, ['RADAR'], 6)
num(324, 352, '2262', 340, 339)
for r in (14, 24, 34):
    c.setLineWidth(0.5); p = c.beginPath(); p.arc(347-r, 338-r, 347+r, 338+r, 20, 140); c.drawPath(p, stroke=1, fill=0)
box(524, 322, 36, 16, 0.9); blines(524, 322, 36, 16, ['THERMAL'], 6)
num(528, 352, '2264', 544, 339)
for r in (14, 24, 34):
    c.setLineWidth(0.5); p = c.beginPath(); p.arc(542-r, 338-r, 542+r, 338+r, 20, 140); c.drawPath(p, stroke=1, fill=0)
c.setLineWidth(0.8); c.setDash(3, 2)
c.line(374, 342, 374, 436); c.line(514, 342, 514, 436)
c.setDash()
num(392, 470, '2260', 375, 437)
# bird
c.setLineWidth(0.8)
p = c.beginPath(); p.moveTo(522, 420); p.curveTo(527, 426, 531, 426, 535, 420); p.curveTo(539, 426, 543, 426, 548, 420); c.drawPath(p, stroke=1, fill=0)
txt(535, 408, 'BIRD', 6, center=True)
arrow(522, 418, 506, 414, 0.6)
# aircraft
box(330, 414, 28, 8, 0.8); c.setLineWidth(0.7); c.line(341, 422, 347, 428); c.line(341, 414, 347, 408)
txt(344, 432, 'AIRCRAFT', 6, center=True)
arrow(358, 418, 370, 414, 0.6)
box(408, 292, 72, 18, 0.9); blines(408, 292, 72, 18, ['DEFOCUS CTRL'], 6.5)
num(488, 296, '2266', 481, 300)
c.setLineWidth(0.6); c.line(347, 322, 347, 301); c.line(347, 301, 408, 301)
c.line(542, 322, 542, 301); c.line(542, 301, 480, 301)

# ================= (e) HM-C6 : x 40-296, y 62-280
box(76, 118, 128, 118, 1.0)
for cy, lab in [(196, 'CW'), (160, 'CCW')]:
    c.setLineWidth(1.2); c.ellipse(100, cy-14, 180, cy+14, stroke=1, fill=0)
    c.setLineWidth(0.8); c.line(140, cy-14, 140, cy+14)
    txt(184, cy-3, lab, 5.5)
# shaft
c.setLineWidth(0.8); c.line(94, 178, 186, 178)
for bx in (86, 184):
    box(bx, 144, 10, 66, 0.8)
    c.setLineWidth(0.4)
    for yy in range(148, 208, 6): c.line(bx+2, yy, bx+8, yy+3)
num(46, 222, '2280', 76, 214)
num(140, 244, '2282', 140, 211)
num(86, 100, '2284', 91, 143)
box(222, 146, 66, 40, 1.0); blines(222, 146, 66, 40, ['SYLDRUN', 'INTERFACE'], 6.5)
num(232, 122, '2286', 250, 145)
c.setLineWidth(0.8); c.line(204, 166, 222, 166)
box(222, 204, 66, 24, 0.9); blines(222, 204, 66, 24, ['BUFFER 506', 'OR STORE 2020'], 6)
c.setLineWidth(0.8); c.line(255, 186, 255, 204)
txt(168, 74, '0.5-10 MINUTE HAND-OFF BUFFER', 6, center=True)

# ================= (f) HM-C7 : x 316-572, y 62-280
box(326, 214, 62, 36, 1.0); blines(326, 214, 62, 36, ['PROVIDER', 'SPACECRAFT'], 6.5)
box(500, 214, 62, 36, 1.0); blines(500, 214, 62, 36, ['THIRD-PARTY', 'SPACECRAFT 118'], 6)
c.setLineWidth(0.7)
c.rect(318, 224, 8, 16, stroke=1, fill=0); c.rect(388, 224, 8, 16, stroke=1, fill=0)
c.rect(492, 224, 8, 16, stroke=1, fill=0); c.rect(562, 224, 8, 16, stroke=1, fill=0)
box(414, 218, 60, 28, 1.2); blines(414, 218, 60, 28, ['DOCKING', 'INTERFACE'], 6.5)
num(424, 254, '2304', 440, 247)
arrow(396, 232, 412, 232, 0.9); arrow(476, 232, 490, 232, 0.9)
txt(444, 204, 'POWER TRANSFER (DOCKED OR BEAMED)', 5.8, center=True)
box(328, 158, 80, 30, 0.9); blines(328, 158, 80, 30, ['SIGNED WATT-HOUR', 'RECEIPT'], 6)
box(480, 158, 80, 30, 0.9); blines(480, 158, 80, 30, ['SIGNED WATT-HOUR', 'RECEIPT'], 6)
num(424, 170, '2302', 409, 173)
c.setLineWidth(0.6); c.line(357, 214, 364, 188); c.line(531, 214, 524, 188)
box(376, 100, 136, 36, 1.2); txt(444, 124, 'BILLING LEDGER', 7, center=True)
for k in range(3):
    c.setLineWidth(0.5); c.line(386, 118-k*6, 502, 118-k*6)
num(520, 112, '2300', 513, 118)
arrow(368, 158, 400, 136, 0.7); arrow(520, 158, 488, 136, 0.7)
txt(444, 74, 'RECEIPTS SIGNED BY TAMPER-PROTECTED VAULTS 306', 5.8, center=True)

c.showPage(); c.save()
print('wrote', OUT)
