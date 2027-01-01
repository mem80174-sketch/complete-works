import io
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
import pypdf

SRC = '/workspace/legal/provisional-packets-new/MYSTERIUM-BUNDLE-002/backups-pre-fix-/02-MYSTERIUM-BUNDLE-002-DRAWINGS.pdf'
OUT = '/workspace/legal/provisional-packets-new/MYSTERIUM-BUNDLE-002/02-MYSTERIUM-BUNDLE-002-DRAWINGS.pdf'

def header_overlay(n, total=20):
    b = io.BytesIO()
    c = canvas.Canvas(b, pagesize=letter)
    # cover old sheet counter (centered near x 306, top ~ 61/1.5 = 40.7 pt from top)
    c.setFillColorRGB(1, 1, 1)
    c.rect(270, 792 - 56, 75, 22, stroke=0, fill=1)
    c.setFillColorRGB(0, 0, 0)
    c.setFont('Helvetica', 10)
    c.drawCentredString(306, 792 - 49.5, '%d/%d' % (n, total))
    c.save(); b.seek(0)
    return pypdf.PdfReader(b).pages[0]

def lead(c, x1, y1, x2, y2, label, lx, ly):
    c.setLineWidth(0.6)
    c.line(x1, y1, x2, y2)
    c.setFont('Helvetica-Bold', 9)
    c.drawString(lx, ly, label)

def base(c, n):
    c.setFont('Helvetica', 10)
    c.drawCentredString(306, 792 - 49.5, '%d/20' % n)
    c.setFont('Helvetica', 9)
    c.drawString(407, 792 - 49.5, 'Docket: MYSTERIUM-BUNDLE-002')

def fig19(path):
    c = canvas.Canvas(path, pagesize=letter)
    base(c, 19)
    # ---- side profile
    c.setFont('Helvetica-Bold', 9); c.drawString(60, 690, 'SIDE PROFILE')
    baseY = 520   # keel
    deckY = 600
    wl = 560
    x0, x1 = 110, 500
    # hull outline: keel, bow at right (sleek), stern left
    p = c.beginPath()
    p.moveTo(x0, deckY)
    p.lineTo(x0, baseY + 20)
    p.lineTo(x0 + 20, baseY)
    p.lineTo(x1 - 70, baseY)
    p.curveTo(x1 - 30, baseY + 5, x1 - 8, baseY + 40, x1, deckY)  # sleek bow
    p.close()
    c.setLineWidth(1.2); c.drawPath(p, stroke=1, fill=0)
    # waterline
    c.setDash(4, 3); c.setLineWidth(0.7); c.line(70, wl, 540, wl); c.setDash()
    c.setFont('Helvetica', 7); c.drawString(72, wl + 3, 'WL')
    # deckhouse aft
    c.rect(125, deckY, 45, 40, stroke=1, fill=0)
    # container stacks: baseline tiers solid, extra tiers dashed
    cw, ch = 30, 11
    xs = 185
    cols = 9
    base_tiers = 4
    extra = 3
    for k in range(cols):
        for t in range(base_tiers):
            c.setLineWidth(0.7)
            c.rect(xs + k * cw, deckY + t * ch, cw, ch, stroke=1, fill=0)
        for t in range(extra):
            c.setDash(2, 2); c.setLineWidth(0.7)
            c.rect(xs + k * cw, deckY + (base_tiers + t) * ch, cw, ch, stroke=1, fill=0)
            c.setDash()
    top_base = deckY + base_tiers * ch
    top_extra = deckY + (base_tiers + extra) * ch
    # stack envelope bracket
    c.setLineWidth(0.8)
    bx = xs + cols * cw + 8
    c.line(bx, deckY, bx, top_extra); c.line(bx - 4, deckY, bx + 4, deckY); c.line(bx - 4, top_extra, bx + 4, top_extra)
    lead(c, bx, (deckY + top_extra) / 2, 545, 655, '1006', 547, 652)
    # air draft clearance line
    cl = top_extra + 28
    c.setDash([8, 3, 2, 3]); c.setLineWidth(1.0); c.line(70, cl, 540, cl); c.setDash()
    c.setFont('Helvetica', 7); c.drawString(72, cl + 3, 'AIR-DRAFT CLEARANCE LINE')
    # air draft dimension from WL to top extra
    dx = 92
    c.setLineWidth(0.6); c.line(dx, wl, dx, top_extra)
    c.line(dx - 3, wl, dx + 3, wl); c.line(dx - 3, top_extra, dx + 3, top_extra)
    c.saveState(); c.translate(dx - 4, (wl + top_extra) / 2 - 20); c.rotate(90); c.setFont('Helvetica', 7); c.drawString(0, 0, 'AIR DRAFT'); c.restoreState()
    # air-draft sensor on deckhouse top
    c.rect(140, deckY + 40, 10, 8, stroke=1, fill=0)
    lead(c, 145, deckY + 48, 120, 675, '1007', 104, 672)
    # bow numeral
    lead(c, x1 - 12, baseY + 45, 530, 480, '1001', 532, 477)
    # riblet zone: hatched band on underwater hull side
    c.setLineWidth(0.4)
    for xx in range(150, 420, 6):
        c.line(xx, baseY + 4, xx + 4, baseY + 12)
    lead(c, 280, baseY + 6, 280, 470, '1002', 272, 460)
    # collar at waterline
    c.setLineWidth(1.0)
    c.rect(x0 - 6, wl - 6, 10, 12, stroke=1, fill=0)
    c.rect(x1 - 4, wl - 6, 10, 12, stroke=1, fill=0)
    lead(c, x0 - 1, wl - 6, 75, 490, '1004', 62, 486)
    # sensor
    c.circle(330, baseY + 2, 3, stroke=1, fill=0)
    lead(c, 326, baseY + 1, 352, 496, '1005', 354, 493)
    # hull numeral
    lead(c, x0 + 10, baseY + 40, 70, 540, '1000', 56, 537)
    # stretch marker
    c.setDash(3, 2); c.line(x1 - 70, baseY - 12, x1 - 70, baseY + 2); c.setDash()
    c.setFont('Helvetica', 7); c.drawString(x1 - 118, baseY - 50, 'STRETCHED / ENLARGED LENGTH')
    c.line(x1 - 70, baseY - 18, x1 - 20, baseY - 18)
    c.setDash(3, 2); c.line(x1 - 20, baseY - 12, x1 - 20, baseY + 2); c.setDash()

    # ---- midship cross-section
    c.setFont('Helvetica-Bold', 9); c.drawString(60, 420, 'MIDSHIP CROSS-SECTION')
    mx0, mx1 = 170, 440
    kb, kd = 230, 330
    c.setLineWidth(1.2)
    p = c.beginPath(); p.moveTo(mx0, kd); p.lineTo(mx0, kb + 15); p.lineTo(mx0 + 20, kb); p.lineTo(mx1 - 20, kb); p.lineTo(mx1, kb + 15); p.lineTo(mx1, kd); p.close()
    c.drawPath(p, stroke=1, fill=0)
    c.setDash(4, 3); c.setLineWidth(0.7); c.line(120, kb + 65, 500, kb + 65); c.setDash()
    c.setFont('Helvetica', 7); c.drawString(122, kb + 68, 'WL')
    # double bottom and ballast tanks
    c.setLineWidth(0.7); c.line(mx0 + 5, kb + 14, mx1 - 5, kb + 14)
    c.rect(mx0 + 25, kb + 2, 70, 11, stroke=1, fill=0)
    c.rect(mx1 - 95, kb + 2, 70, 11, stroke=1, fill=0)
    c.setFont('Helvetica', 7); c.drawCentredString(mx0 + 60, kb + 5, 'BALLAST'); c.drawCentredString(mx1 - 60, kb + 5, 'BALLAST')
    # hexcomb deck / hatch
    for xx in range(mx0 + 30, mx1 - 30, 8):
        c.setLineWidth(0.5); c.rect(xx, kd - 6, 6, 6, stroke=1, fill=0)
    lead(c, mx0 + 60, kd, 110, 380, '1003', 90, 377)
    # hold containers
    for r_ in range(3):
        for k in range(7):
            c.setLineWidth(0.5); c.rect(mx0 + 35 + k * 28, kb + 15 + r_ * 22, 28, 22, stroke=1, fill=0)
    # deck containers incl extra tier dashed
    for t in range(3):
        for k in range(8):
            c.setLineWidth(0.5); c.rect(mx0 + 20 + k * 29, kd + t * 18, 29, 18, stroke=1, fill=0)
    for k in range(8):
        c.setDash(2, 2); c.rect(mx0 + 20 + k * 29, kd + 3 * 18, 29, 18, stroke=1, fill=0); c.setDash()
    c.setFont('Helvetica', 7); c.drawString(mx1 + 8, kd + 3 * 18 + 5, 'EXTRA TIER')
    # riblet hatch on outer bottom
    for xx in range(mx0 + 30, mx1 - 30, 6):
        c.setLineWidth(0.4); c.line(xx, kb - 1, xx, kb - 5)
    lead(c, 300, kb - 4, 300, 200, '1002', 292, 190)
    # collar
    c.setLineWidth(1); c.rect(mx0 - 8, kb + 60, 8, 10, stroke=1, fill=0); c.rect(mx1, kb + 60, 8, 10, stroke=1, fill=0)
    lead(c, mx1 + 8, kb + 65, 490, 300, '1004', 492, 297)
    lead(c, mx0, kd - 30, 120, 290, '1000', 100, 287)
    # legend
    c.setFont('Helvetica', 7)
    c.drawString(60, 170, 'SOLID STACKS: BASELINE DECK TIERS.   DASHED STACKS: EXTRA DECK TIERS WITHIN ENVELOPE 1006.')
    c.drawString(60, 158, 'AIR-DRAFT SENSOR 1007 CHECKS AIR DRAFT AGAINST THE CLEARANCE LINE FOR EACH ROUTE.')
    c.setFont('Helvetica-Bold', 10.5)
    c.drawCentredString(306, 75, 'FIG. 19 - STRETCHED/ENLARGED HULL PROFILE, EXTRA-TIER STACK')
    c.drawCentredString(306, 62, 'ENVELOPE, AIR-DRAFT CLEARANCE LINE, AND RIBLET/HEXCOMB ZONES')
    c.save()

def box(c, x, y, w, h, lines, num=None, dashed=False):
    c.setLineWidth(1)
    if dashed: c.setDash(3, 2)
    c.rect(x, y, w, h, stroke=1, fill=0)
    c.setDash()
    c.setFont('Helvetica-Bold', 7.5)
    n = len(lines)
    for i, t in enumerate(lines):
        c.drawCentredString(x + w / 2, y + h / 2 + (n - 1) * 5 - i * 10 - 3, t)
    if num:
        c.setFont('Helvetica-Bold', 9)
        c.drawString(x + w - 26, y + 4, num)

def arrow(c, x1, y1, x2, y2):
    import math
    c.setLineWidth(0.8); c.line(x1, y1, x2, y2)
    a = math.atan2(y2 - y1, x2 - x1)
    L = 6
    c.line(x2, y2, x2 - L * math.cos(a - 0.4), y2 - L * math.sin(a - 0.4))
    c.line(x2, y2, x2 - L * math.cos(a + 0.4), y2 - L * math.sin(a + 0.4))

def fig20(path):
    c = canvas.Canvas(path, pagesize=letter)
    base(c, 20)
    # inputs left column
    box(c, 60, 610, 150, 46, ['FOULING AND WAVE', 'SENSOR SET'], '1005')
    box(c, 60, 540, 150, 46, ['AIR-DRAFT SENSOR AND', 'ROUTE CLEARANCE', 'MONITOR'], '1007')
    box(c, 60, 470, 150, 46, ['HEEL, ROLL AND', 'WIND SENSORS'])
    box(c, 60, 400, 150, 46, ['LOADING PLAN AND', 'CONTAINER WEIGHTS'])
    box(c, 60, 330, 150, 46, ['DRAFT GAUGES AND', 'TANK LEVEL GAUGES'])
    # computer
    box(c, 250, 470, 150, 90, ['LOADING AND', 'STABILITY COMPUTER', 'GM, WIND HEEL,', 'DECK-EDGE ANGLE'], '1008')
    for yy in (633, 563, 493, 423, 353):
        arrow(c, 210, yy, 250, 515 if yy > 515 else 500)
    # controller
    box(c, 250, 330, 150, 90, ['ACTIVE STABILITY,', 'BALLAST, AND', 'AIR-DRAFT', 'CONTROLLER'], '1011')
    arrow(c, 325, 470, 325, 420)
    # outputs right
    box(c, 440, 560, 125, 60, ['BALLAST AND TRIM', 'CONTROL UNIT'], '1010')
    box(c, 440, 470, 125, 60, ['BALLAST TANKS', '(DOUBLE BOTTOM,', 'WING TANKS)'], '1009')
    box(c, 440, 380, 125, 60, ['EXTRA-TIER STACK', 'ENVELOPE LIMIT:', 'MAX TIERS AND', 'STACK HEIGHT'], '1006')
    box(c, 440, 300, 125, 50, ['BRIDGE DISPLAY AND', 'ROUTE CLEARANCE', 'RECORD'])
    arrow(c, 400, 395, 440, 585)
    arrow(c, 502, 560, 502, 530)
    arrow(c, 400, 380, 440, 410)
    arrow(c, 400, 350, 440, 325)
    # feedback from tanks
    c.setDash(3, 2); c.line(565, 500, 580, 500); c.line(580, 500, 580, 250); c.line(580, 250, 135, 250); c.line(135, 250, 135, 330); c.setDash()
    arrow(c, 135, 320, 135, 330)
    c.setFont('Helvetica', 7); c.drawString(250, 254, 'TANK LEVEL AND HEEL FEEDBACK')
    # tamper protection enclosure around controller and computer
    c.setDash(6, 3); c.setLineWidth(1.2)
    c.rect(235, 315, 180, 260, stroke=1, fill=0)
    c.setDash()
    c.setFont('Helvetica-Bold', 8); c.drawString(246, 578, 'OPAQUE POTTING ENCLOSURE')
    box(c, 235, 190, 180, 34, ['OPAQUE TAMPER-PROTECTIVE POTTING'], '1012')
    box(c, 235, 145, 180, 34, ['KEY-ERASE TAMPER-DETECTION MESH'], '1013')
    box(c, 235, 100, 180, 34, ['AUTHORIZED OWNER RE-KEY INTERFACE'], '1014')
    c.setLineWidth(0.6); c.line(325, 224, 325, 315)
    c.setFont('Helvetica', 7)
    c.drawString(60, 120, 'TAMPER: DRILLING, OPENING OR')
    c.drawString(60, 110, 'PROBING ERASES STORED KEYS;')
    c.drawString(60, 100, 'OWNER RE-KEYS VIA SERVICE PORT.')
    c.setFont('Helvetica-Bold', 10.5)
    c.drawCentredString(306, 75, 'FIG. 20 - ACTIVE STABILITY, BALLAST-TRIM, WIND-HEEL,')
    c.drawCentredString(306, 62, 'AND TAMPER-PROTECTED CONTROLLER BLOCK DIAGRAM')
    c.save()

fig19('/workspace/cargo-extratier-/fig19.pdf')
fig20('/workspace/cargo-extratier-/fig20.pdf')

w = pypdf.PdfWriter(clone_from=SRC)
for f in ('fig19.pdf', 'fig20.pdf'):
    w.add_page(pypdf.PdfReader('/workspace/cargo-extratier-/' + f).pages[0])
with open(OUT, 'wb') as fh:
    w.write(fh)
print('pages', len(w.pages))
