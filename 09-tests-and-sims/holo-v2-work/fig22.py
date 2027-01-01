from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter

OUT = '/workspace/holo-v2-work/fig22.pdf'
c = canvas.Canvas(OUT, pagesize=letter)

def T(x, y, s, size=7, bold=False, anchor='start'):
    c.setFont('Helvetica-Bold' if bold else 'Helvetica', size)
    if anchor == 'middle': c.drawCentredString(x, y, s)
    elif anchor == 'end': c.drawRightString(x, y, s)
    else: c.drawString(x, y, s)

def NUM(x, y, s):
    c.setFont('Helvetica-Bold', 9)
    c.drawCentredString(x, y, s)

def box(x0, y0, x1, y1, lw=1.0, dash=None):
    c.setLineWidth(lw)
    if dash: c.setDash(*dash)
    c.rect(x0, y0, x1 - x0, y1 - y0, stroke=1, fill=0)
    if dash: c.setDash()

def arrow(x1, y1, x2, y2, lw=0.7, dash=None, head=5):
    import math
    c.setLineWidth(lw)
    if dash: c.setDash(*dash)
    c.line(x1, y1, x2, y2)
    if dash: c.setDash()
    a = math.atan2(y2 - y1, x2 - x1)
    p = c.beginPath()
    p.moveTo(x2, y2)
    p.lineTo(x2 - head * math.cos(a - 0.4), y2 - head * math.sin(a - 0.4))
    p.lineTo(x2 - head * math.cos(a + 0.4), y2 - head * math.sin(a + 0.4))
    p.close()
    c.setFillColorRGB(0, 0, 0)
    c.drawPath(p, stroke=0, fill=1)

def lead(x1, y1, x2, y2):
    c.setLineWidth(0.5)
    c.line(x1, y1, x2, y2)

# header
c.setFont('Helvetica', 10); c.drawCentredString(306, 792 - 49.5, '22/22')
c.setFont('Helvetica', 9); c.drawString(407, 792 - 49.5, 'Docket: MYSTERIUM-BUNDLE-002')

T(60, 724, 'PART V-B - ENCLOSED CLASS 1 OPTICAL CONTAINMENT, BAFFLED MULTI-ZONE TRAPS,', 9, True)
T(60, 713, 'CLOSED-LOOP ALIGNMENT, AND ACOUSTICALLY DECOUPLED INTERACTIVE 3D TOUCH', 9, True)

# ===== containment chamber 515 =====
box(60, 330, 360, 700, lw=1.6)
NUM(70, 684, '515')
T(88, 685, 'ENCLOSED CLASS 1 OPTICAL CONTAINMENT CHAMBER', 7.5, True)
# interlocked service panel
box(66, 640, 128, 674, lw=0.8)
T(97, 662, 'INTERLOCKED', 6, False, 'middle')
T(97, 654, 'SERVICE', 6, False, 'middle')
T(97, 646, 'PANEL', 6, False, 'middle')
c.setLineWidth(0.8); c.circle(124, 644, 2.5, stroke=1, fill=0); lead(122, 642, 110, 637)
T(97, 632, 'INTERLOCK SWITCH', 5.4, False, 'middle')

# laser filler 508
box(140, 636, 256, 678, lw=0.9)
NUM(146, 666, '508')
T(198, 656, 'SEALED PINPOINT', 6.2, True, 'middle')
T(198, 648, 'LASER FILLER', 6.2, True, 'middle')
T(198, 640, '(SCANNERS + FOCUS)', 5.6, False, 'middle')
# shutter between laser and plasma
box(264, 646, 278, 668, lw=0.9)
T(271, 636, 'SHUTTER', 5.4, True, 'middle')
lead(271, 646, 271, 640)
# beam from laser to plasma
arrow(256, 657, 264, 657, lw=0.8)
arrow(278, 657, 296, 657, lw=0.8)

# plasma / trap volume boundary
box(140, 440, 304, 630, lw=0.8, dash=(3, 2))
T(222, 618, 'PLASMA / TRAPPED-CAPSULE VOLUME', 6, True, 'middle')

# beam dump
box(306, 648, 350, 668, lw=0.9)
for k in range(4):
    c.setLineWidth(0.5); c.line(310 + k * 10, 650, 316 + k * 10, 666)
arrow(300, 657, 306, 657, lw=0.8)
T(328, 638, 'BEAM DUMP', 6, True, 'middle')

# zone cells
zones = [(146, 196, '40 kHz'), (200, 250, '80 kHz'), (254, 296, '120 kHz')]
for (x0, x1, f) in zones:
    box(x0, 470, x1, 606, lw=0.7)
    T((x0 + x1) / 2, 592, f, 6.5, True, 'middle')
    T((x0 + x1) / 2, 584, 'SUB-ARRAY', 5.6, False, 'middle')
    # transducer ticks on top of cell
    for k in range(4):
        c.setLineWidth(0.5); c.rect(x0 + 6 + k * ((x1 - x0 - 14) / 3.0), 574, 3, 5, stroke=1, fill=0)
    # capsules
    for (cx, cy) in [((x0 + x1) / 2 - 8, 540), ((x0 + x1) / 2 + 9, 524), ((x0 + x1) / 2 - 4, 506)]:
        c.setLineWidth(0.6); c.circle(cx, cy, 3, stroke=1, fill=0)
    T((x0 + x1) / 2, 478, 'ZONE CELL', 5.4, False, 'middle')
# baffles between cells
for bx in (198, 252):
    c.setLineWidth(2.2); c.line(bx, 466, bx, 610)
NUM(214, 452, '516')
T(228, 453, 'BAFFLED TRAP ZONES', 6, True)
T(148, 443, 'BAFFLES + CHANGE-ONLY SCHEDULER', 5.4)

# alignment camera 517
box(70, 470, 130, 520, lw=0.9)
NUM(100, 505, '517')
T(100, 493, 'ALIGNMENT', 6, True, 'middle')
T(100, 485, 'CAMERA', 6, True, 'middle')
c.setLineWidth(0.6); c.circle(130, 495, 3, stroke=1, fill=0)
arrow(133, 495, 160, 520, lw=0.5, dash=(2, 2))
T(70, 532, 'MARKER-CAPSULE', 5.6)
T(70, 524, 'CLOSED-LOOP CAL.', 5.6)

# projector 506
box(70, 380, 130, 420, lw=0.9)
NUM(100, 405, '506')
T(100, 392, 'MINI PROJECTORS', 5.4, True, 'middle')
T(100, 384, '+ AFTERGLOW SYNC', 5.4, False, 'middle')

# AIRR layer 502 + micro-prisms
box(308, 384, 340, 600, lw=0.9)
for k in range(20):
    yy = 384 + k * 11
    p = c.beginPath(); p.moveTo(310, yy); p.lineTo(316, yy + 5); p.lineTo(322, yy); c.setLineWidth(0.4); c.drawPath(p, stroke=1, fill=0)
    p = c.beginPath(); p.moveTo(326, yy); p.lineTo(332, yy + 5); p.lineTo(338, yy); c.setLineWidth(0.4); c.drawPath(p, stroke=1, fill=0)
lead(318, 384, 262, 362)
NUM(236, 359, '502')
T(250, 360, 'AIRR LAYER', 5.8, True)
NUM(236, 348, '517')
T(250, 349, 'MICRO-PRISMS 0.2-0.4 mm', 5.8, True)

# viewing window on right wall
c.setLineWidth(3.0); c.line(360, 420, 360, 600)
NUM(392, 566, '515')
lead(386, 568, 362, 560)
T(392, 580, 'VIEWING', 5.2, True, 'middle')
T(392, 573, 'WINDOW', 5.2, True, 'middle')
T(66, 343, 'RIGHT WALL = IR-BLOCKING / VISIBLE-PASSING VIEWING WINDOW', 5.4, True)
T(66, 335, '(31-41 dB IR CUT); MICROSECOND SAFETY SHUTTER ON LASER PATH', 5.4, True)

# crystal clock 512
box(140, 380, 290, 420, lw=0.8)
NUM(146, 406, '512')
T(218, 407, 'SHARED CRYSTAL CLOCK', 6, True, 'middle')
T(218, 397, 'LAYER SKEW <= 73 us', 5.8, False, 'middle')
T(218, 388, 'BEAM-SPLITTER TILT <= 91 urad', 5.8, False, 'middle')

# ===== floating aerial image outside =====
box(410, 440, 540, 630, lw=0.8, dash=(4, 3))
T(475, 616, 'FLOATING 3D AERIAL IMAGE', 6.5, True, 'middle')
T(475, 607, '(AIRR COPY OUTSIDE GLASS)', 5.8, False, 'middle')
# a cube-like 3D object
c.setLineWidth(0.7)
c.rect(440, 520, 50, 50, stroke=1, fill=0)
c.rect(455, 535, 50, 50, stroke=1, fill=0)
for (a, b, d, e) in [(440, 570, 455, 585), (490, 570, 505, 585), (440, 520, 455, 535), (490, 520, 505, 535)]:
    c.line(a, b, d, e)
# optical path from window to aerial image
arrow(362, 520, 408, 520, lw=0.7, dash=(3, 2))
T(385, 526, 'AIRR', 5.5, False, 'middle')

# hand
c.setLineWidth(0.8)
p = c.beginPath()
p.moveTo(520, 450); p.curveTo(505, 455, 500, 470, 503, 486)
p.curveTo(505, 494, 512, 494, 513, 486)
p.lineTo(514, 500); p.curveTo(515, 508, 522, 508, 523, 500)
p.lineTo(525, 470)
p.curveTo(530, 470, 536, 462, 540, 456)
c.drawPath(p, stroke=1, fill=0)
T(440, 452, 'USER HAND / FINGERS', 5.6)

# tracking sensors 518
for (sx, sy) in [(400, 660), (548, 660)]:
    box(sx - 12, sy - 8, sx + 12, sy + 8, lw=0.8)
    c.circle(sx, sy, 3.5, stroke=1, fill=0)
    arrow(sx + (10 if sx < 470 else -10), sy - 8, 450 if sx < 470 else 500, 632, lw=0.5, dash=(2, 2))
NUM(430, 656, '518')
T(444, 657, '3D HAND/FINGER', 5.8, True)
T(444, 649, 'TRACKING SENSORS', 5.8, True)

# haptic array 519
box(410, 372, 540, 412, lw=1.0)
for k in range(10):
    c.setLineWidth(0.5); c.circle(420 + k * 12.5, 392, 3, stroke=1, fill=0)
NUM(414, 360, '519')
T(428, 361, 'EXTERNAL 40 kHz MIDAIR HAPTIC ARRAY', 5.8, True)
T(414, 352, '(OUTSIDE GLASS; FREQUENCY / PHYSICALLY', 5.4)
T(414, 345, 'ISOLATED FROM INTERNAL 80/120 kHz TRAPS)', 5.4)
# haptic focal pulses to fingertip
for dx in (-8, 0, 8):
    arrow(475 + dx, 412, 510 + dx / 2, 448, lw=0.5, dash=(1.5, 1.5), head=3.5)
T(470, 424, 'TACTILE FOCUS', 5.4, False, 'end')

# wall isolation note

# ===== control core =====
box(60, 100, 540, 292, lw=1.4, dash=(6, 2))
NUM(70, 278, '514')
T(88, 279, 'POTTED TAMPER-PROTECTED HOLO SAFETY AND CONTROL CORE (OPAQUE POTTING + KEY-ERASE TAMPER MESH)', 7, True)

box(80, 134, 380, 270, lw=1.0)
NUM(90, 256, '520')
T(108, 257, 'REAL-TIME INTERACTIVE TOUCH-TO-VOXEL CONTROL LOOP', 7, True)

blocks = [
    (90, 200, 180, 243, ['3D FINGER', 'COORDINATES', '+ GESTURE', 'CLASSIFIER']),
    (195, 200, 285, 243, ['GESTURE MAP:', 'TOUCH / PRESS /', 'GRAB / PINCH /', 'ROTATE / DRAW']),
    (300, 200, 372, 243, ['LIVE VOXEL', 'SCENE', 'UPDATE']),
]
for (x0, y0, x1, y1, lines) in blocks:
    box(x0, y0, x1, y1, lw=0.7)
    for k, s in enumerate(lines):
        T((x0 + x1) / 2, y1 - 11 - k * 9, s, 5.8, k == 0, 'middle')
arrow(180, 221, 195, 221, lw=0.7)
arrow(285, 221, 300, 221, lw=0.7)
box(195, 144, 372, 186, lw=0.7)
T(283, 172, 'SYNCHRONIZED FINGERTIP', 5.8, True, 'middle')
T(283, 163, 'HAPTIC PULSE GENERATOR', 5.8, True, 'middle')
T(283, 152, '(TIMED TO VOXEL UPDATE)', 5.4, False, 'middle')
arrow(240, 200, 240, 186, lw=0.7)

# safety logic
box(395, 202, 530, 270, lw=0.8)
T(462, 258, 'SAFETY INTERLOCK LOGIC', 6.2, True, 'middle')
T(462, 248, 'PANEL OPEN -> BEAM CUT', 5.6, False, 'middle')
T(462, 239, 'FAULT -> SHUTTER CLOSE', 5.6, False, 'middle')
T(462, 230, 'HAND IN CAVITY -> BLANK', 5.6, False, 'middle')
T(462, 221, 'SENSOR DISAGREE -> BLANK', 5.6, False, 'middle')
T(462, 210, 'CLASS 1 ENCLOSED DESIGN', 5.6, True, 'middle')

box(395, 134, 530, 190, lw=0.8)
T(462, 177, 'OWNER SERVICE-PORT', 6, True, 'middle')
T(462, 168, 'RE-KEY INTERFACE', 6, True, 'middle')
T(462, 156, 'TAMPER -> KEY ERASE', 5.6, False, 'middle')
T(462, 146, 'OWNER RE-KEY ONLY', 5.6, False, 'middle')

# connections between core and top
c.setLineWidth(0.7)
# 518 -> loop 520 (right side, outer route)
c.line(560, 652, 566, 652); c.line(566, 652, 566, 304); c.line(566, 304, 135, 304)
arrow(135, 304, 135, 270, lw=0.7)
T(350, 306.5, 'TRACKED 3D FINGER POSITIONS + GESTURES FROM 518', 5.6, True, 'middle')
# voxel update -> zones (rises just right of loop box)
c.line(336, 243, 336, 314); c.line(336, 314, 236, 314)
c.setLineWidth(0.7)
c.line(236, 314, 64, 314); c.line(64, 314, 64, 452); arrow(64, 452, 140, 452, lw=0.7)
T(240, 317, 'LIVE VOXEL SCENE UPDATE TO 516 / 506 / 508', 5.4, True)
# haptic pulses -> 519
c.line(372, 165, 388, 165); c.line(388, 165, 388, 296); c.line(388, 296, 530, 296); c.line(530, 296, 530, 392);
arrow(530, 392, 540, 392, lw=0.7)
T(526, 299, 'HAPTIC PULSES TO 519', 5.4, True, 'end')

c.setFont('Helvetica-Bold', 11)
c.drawCentredString(306, 60, 'FIG. 22')
c.save()
print('fig22 written')
