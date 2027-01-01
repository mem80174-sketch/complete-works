from reportlab.pdfgen import canvas
import math, sys

def T(c, x, y, s, size=7, bold=False, anchor='start'):
    c.setFont('Helvetica-Bold' if bold else 'Helvetica', size)
    if anchor == 'middle': c.drawCentredString(x, y, s)
    elif anchor == 'end': c.drawRightString(x, y, s)
    else: c.drawString(x, y, s)

def NUM(c, x, y, s):
    c.setFont('Helvetica-Bold', 9)
    c.drawCentredString(x, y, s)

def box(c, x0, y0, x1, y1, lw=1.0, dash=None, r=0):
    c.setLineWidth(lw)
    if dash: c.setDash(*dash)
    if r: c.roundRect(x0, y0, x1-x0, y1-y0, r, stroke=1, fill=0)
    else: c.rect(x0, y0, x1-x0, y1-y0, stroke=1, fill=0)
    if dash: c.setDash()

def line(c, x1, y1, x2, y2, lw=0.6, dash=None):
    c.setLineWidth(lw)
    if dash: c.setDash(*dash)
    c.line(x1, y1, x2, y2)
    if dash: c.setDash()

def arrow(c, x1, y1, x2, y2, lw=0.8, head=5, dash=None):
    c.setLineWidth(lw)
    if dash: c.setDash(*dash)
    c.line(x1, y1, x2, y2)
    if dash: c.setDash()
    a = math.atan2(y2-y1, x2-x1)
    p = c.beginPath()
    p.moveTo(x2, y2)
    p.lineTo(x2-head*math.cos(a-0.4), y2-head*math.sin(a-0.4))
    p.lineTo(x2-head*math.cos(a+0.4), y2-head*math.sin(a+0.4))
    p.close()
    c.drawPath(p, stroke=0, fill=1)

def header(c, n):
    c.setFont('Helvetica', 10); c.drawCentredString(306, 742.5, '%d/24' % n)
    c.setFont('Helvetica', 9); c.drawString(407, 742.5, 'Docket: MYSTERIUM-BUNDLE-002')

def leader(c, lx, ly, tx, ty):
    # line from label point to target with small dot at target
    line(c, lx, ly, tx, ty, lw=0.5)
    c.circle(tx, ty, 1.3, stroke=0, fill=1)

def limb(c, pts, w):
    # thick outline polyline: draw two offset lines crudely by using stroke width and white fill not possible; use wide stroke then redraw? simpler: draw polygon
    pass

def capsule(c, x1, y1, x2, y2, w, lw=1.0):
    a = math.atan2(y2-y1, x2-x1)
    nx, ny = -math.sin(a)*w/2, math.cos(a)*w/2
    p = c.beginPath()
    p.moveTo(x1+nx, y1+ny); p.lineTo(x2+nx, y2+ny)
    p.arcTo  # placeholder
    c.setLineWidth(lw)
    # use round caps via thick line? Use polygon with semicircle ends
    p = c.beginPath()
    steps = 12
    pts = []
    # end cap at (x2,y2)
    for i in range(steps+1):
        t = a + math.pi/2 - math.pi*i/steps
        pts.append((x2 + w/2*math.cos(t), y2 + w/2*math.sin(t)))
    for i in range(steps+1):
        t = a - math.pi/2 - math.pi*i/steps
        pts.append((x1 + w/2*math.cos(t), y1 + w/2*math.sin(t)))
    p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    p.close()
    c.drawPath(p, stroke=1, fill=0)

def fig23(out):
    c = canvas.Canvas(out, pagesize=(612, 792))
    header(c, 23)
    T(c, 306, 716, 'FIG. 23 - PART XI: ELDER FREEDOM WATERPROOF ULTRALIGHT WEARABLE', 10, True, 'middle')
    T(c, 306, 704, 'BODY-ATTACHMENT AND LAYERED FALL-SAFETY ASSIST SUIT (1100)', 10, True, 'middle')

    # ---------- FRONT VIEW ----------
    T(c, 175, 684, 'FRONT VIEW', 8, True, 'middle')
    cx = 175
    # head
    c.setLineWidth(1.0); c.circle(cx, 640, 17, stroke=1, fill=0)
    # collar airbag
    c.setLineWidth(0.8); c.setDash(2,2); c.roundRect(cx-20, 608, 40, 14, 5, stroke=1, fill=0); c.setDash()
    # torso
    c.setLineWidth(1.1)
    p = c.beginPath(); p.moveTo(cx-34, 606); p.lineTo(cx+34, 606); p.lineTo(cx+28, 520); p.lineTo(cx-28, 520); p.close(); c.drawPath(p, stroke=1, fill=0)
    # liner hatching inside torso (dashed inner outline)
    c.setLineWidth(0.5); c.setDash(1,2); p = c.beginPath(); p.moveTo(cx-29, 601); p.lineTo(cx+29, 601); p.lineTo(cx+24, 525); p.lineTo(cx-24, 525); p.close(); c.drawPath(p, stroke=1, fill=0); c.setDash()
    # arms
    capsule(c, cx-40, 598, cx-56, 540, 14)
    capsule(c, cx-56, 540, cx-62, 484, 12)
    capsule(c, cx+40, 598, cx+56, 540, 14)
    capsule(c, cx+56, 540, cx+62, 484, 12)
    # pelvis
    c.setLineWidth(1.1); c.roundRect(cx-30, 486, 60, 34, 6, stroke=1, fill=0)
    # hip airbag pads (dashed)
    c.setLineWidth(0.8); c.setDash(2,2)
    c.roundRect(cx-46, 484, 18, 34, 5, stroke=1, fill=0); c.roundRect(cx+28, 484, 18, 34, 5, stroke=1, fill=0)
    c.setDash()
    # legs
    for s in (-1, 1):
        capsule(c, cx+s*15, 484, cx+s*17, 410, 20)
        capsule(c, cx+s*17, 410, cx+s*18, 340, 15)
        # foot
        c.setLineWidth(1.0); c.roundRect(cx+s*18-10, 326, 26 if s>0 else 26, 14, 3, stroke=1, fill=0)
    # joints
    for (jx, jy) in [(cx-40,598),(cx+40,598),(cx-56,540),(cx+56,540),(cx-15,484),(cx+15,484),(cx-17,410),(cx+17,410)]:
        c.setLineWidth(0.9); c.circle(jx, jy, 6.5, stroke=1, fill=0); c.circle(jx, jy, 3.2, stroke=1, fill=0)
    # splines along legs and torso sides
    line(c, cx-31, 600, cx-25, 524, lw=2.0); line(c, cx+31, 600, cx+25, 524, lw=2.0)
    line(c, cx-24, 478, cx-26, 416, lw=2.0); line(c, cx+24, 478, cx+26, 416, lw=2.0)
    line(c, cx-25, 404, cx-26, 344, lw=2.0); line(c, cx+25, 404, cx+26, 344, lw=2.0)
    # tendons dashed along legs
    line(c, cx-8, 480, cx-9, 414, lw=0.7, dash=(3,2)); line(c, cx+8, 480, cx+9, 414, lw=0.7, dash=(3,2))
    line(c, cx-9, 406, cx-10, 344, lw=0.7, dash=(3,2)); line(c, cx+9, 406, cx+10, 344, lw=0.7, dash=(3,2))
    # waist belt / harness bus
    c.setLineWidth(1.2); c.rect(cx-31, 516, 62, 9, stroke=1, fill=0)
    # IMU markers (small squares)
    for (mx,my) in [(cx, 580),(cx, 505),(cx-15, 445),(cx+15,445),(cx-17,372),(cx+17,372)]:
        c.setLineWidth(0.7); c.rect(mx-2.5, my-2.5, 5, 5, stroke=1, fill=0)
    # quick release latches (small triangles) on shoulders/waist
    for (qx,qy) in [(cx-22, 604),(cx+22,604)]:
        p=c.beginPath(); p.moveTo(qx-3,qy-3); p.lineTo(qx+3,qy-3); p.lineTo(qx,qy+3); p.close(); c.setLineWidth(0.6); c.drawPath(p, stroke=1, fill=0)
    # hard stops marks near knees
    for s in (-1,1):
        line(c, cx+s*17-8, 402, cx+s*17+8, 402, lw=1.4)
    # charging coupling at waist side
    c.setLineWidth(0.9); c.circle(cx+27, 520, 4.5, stroke=1, fill=0)
    # posture sensing on chest
    c.setLineWidth(0.7); c.circle(cx, 560, 4, stroke=1, fill=0)

    # ---------- SIDE VIEW ----------
    sx = 330
    T(c, sx, 684, 'SIDE VIEW', 8, True, 'middle')
    c.setLineWidth(1.0); c.circle(sx, 640, 17, stroke=1, fill=0)
    c.setLineWidth(0.8); c.setDash(2,2); c.roundRect(sx-14, 608, 34, 14, 5, stroke=1, fill=0); c.setDash()
    c.setLineWidth(1.1)
    p = c.beginPath(); p.moveTo(sx-16, 606); p.lineTo(sx+14, 606); p.lineTo(sx+16, 520); p.lineTo(sx-18, 520); p.close(); c.drawPath(p, stroke=1, fill=0)
    # back controller housing
    c.setLineWidth(1.0); c.roundRect(sx-30, 552, 14, 36, 3, stroke=1, fill=0)
    # arm
    capsule(c, sx-2, 598, sx+2, 540, 13); capsule(c, sx+2, 540, sx+6, 486, 11)
    # pelvis
    c.setLineWidth(1.1); c.roundRect(sx-20, 486, 40, 34, 6, stroke=1, fill=0)
    # tailbone pad
    c.setLineWidth(0.8); c.setDash(2,2); c.roundRect(sx-32, 488, 12, 26, 4, stroke=1, fill=0); c.setDash()
    # leg
    capsule(c, sx-2, 484, sx, 410, 20); capsule(c, sx, 410, sx+1, 340, 15)
    c.setLineWidth(1.0); p=c.beginPath(); p.moveTo(sx-9, 340); p.lineTo(sx+22, 340); p.lineTo(sx+22, 327); p.lineTo(sx-9, 327); p.close(); c.drawPath(p, stroke=1, fill=0)
    # insole line
    line(c, sx-8, 331, sx+21, 331, lw=0.6, dash=(2,1.5))
    for (jx, jy) in [(sx-2,598),(sx+2,540),(sx-2,484),(sx,410)]:
        c.setLineWidth(0.9); c.circle(jx, jy, 6.5, stroke=1, fill=0); c.circle(jx, jy, 3.2, stroke=1, fill=0)
    line(c, sx-12, 600, sx-14, 524, lw=2.0)
    line(c, sx-11, 478, sx-9, 416, lw=2.0); line(c, sx-8, 404, sx-7, 344, lw=2.0)
    line(c, sx+8, 480, sx+8, 414, lw=0.7, dash=(3,2))
    c.setLineWidth(1.2); c.rect(sx-20, 516, 38, 9, stroke=1, fill=0)
    for (mx,my) in [(sx-2, 575),(sx, 505),(sx-1,445),(sx,372)]:
        c.setLineWidth(0.7); c.rect(mx-2.5, my-2.5, 5, 5, stroke=1, fill=0)
    # alert antenna mark
    line(c, sx-23, 588, sx-23, 598, lw=0.8); c.setLineWidth(0.6); c.arc(sx-29, 592, sx-17, 604, 20, 140)

    def callout(num, lx, ly, tx, ty, side):
        NUM(c, lx, ly, num)
        w = c.stringWidth(num, 'Helvetica-Bold', 9)
        if side == 'L': leader(c, lx + w/2 + 2, ly + 3, tx, ty)
        else: leader(c, lx - w/2 - 2, ly + 3, tx, ty)
    # left of front view
    callout('1112', 92, 664, cx-14, 619, 'L')
    callout('1121', 104, 626, cx-22, 605, 'L')
    callout('1104', 92, 600, cx-44, 600, 'L')
    callout('1103', 104, 578, cx-28, 584, 'L')
    callout('1101', 104, 556, cx-29, 562, 'L')
    callout('1109', 88, 540, cx-4, 560, 'L')
    callout('1122', 104, 512, cx-31, 520, 'L')
    callout('1112', 92, 490, cx-42, 500, 'L')
    callout('1111', 104, 466, cx-19, 484, 'L')
    callout('1102', 110, 440, cx-9, 446, 'L')
    callout('1120', 104, 404, cx-23, 402, 'L')
    # between views
    callout('1113', 262, 486, cx+42, 498, 'R')
    callout('1114', 262, 462, cx+44, 492, 'R')
    callout('1107', 262, 560, cx+2, 578, 'R')
    callout('1105', 266, 522, cx+31, 520, 'R')
    callout('1108', 262, 330, cx+22, 333, 'R')
    # right of side view
    callout('1100', 392, 668, sx+15, 648, 'R')
    callout('1116', 392, 640, sx-23, 600, 'R')
    callout('1117', 392, 612, sx-17, 580, 'R')
    callout('1118', 392, 586, sx-24, 558, 'R')
    callout('1106', 392, 546, sx+7, 540, 'R')
    callout('1110', 392, 520, sx-24, 566, 'R')
    callout('1115', 392, 470, sx-2, 484, 'R')

    # legend
    leg = [
        ('1100','Elder Freedom waterproof assist-suit assembly'),
        ('1101','Composite / lattice load-bearing splines'),
        ('1102','Passive energy-return tendons / cables'),
        ('1103','Hydrophobic quick-dry antimicrobial liner'),
        ('1104','Waterproof rotary seals at joints'),
        ('1105','Waterproof inductive / magnetic charging coupling'),
        ('1106','Sealed low-profile assist actuator modules'),
        ('1107','Distributed 6/9-axis IMU array'),
        ('1108','Plantar pressure-sensing insoles'),
        ('1109','Optical posture micro-sensing layer'),
        ('1110','Crystal-timed gait-phase slip/stumble detector'),
        ('1111','Backdrivable clutch/brake fall-catch module'),
        ('1112','Waterproof quick-inflate micro-airbag modules'),
        ('1113','Harden-on-command gel pad zones'),
        ('1114','Graded-stiffness cushion backing zones'),
        ('1115','Lift-assist torque mode (sit/floor to stand)'),
        ('1116','Fall-event alert and check-in link'),
        ('1117','Potted local gait / fall controller'),
        ('1118','Per-person adaptive profile store / cueing'),
        ('1120','Torque / range-of-motion hard stops'),
        ('1121','Manual quick-release latch set'),
        ('1122','Field-upgradeable mounting rails / harness bus'),
    ]
    box(c, 50, 118, 562, 288, lw=0.8)
    T(c, 306, 276, 'REFERENCE NUMERALS - PART XI (SEE BILL OF PARTS)', 7.5, True, 'middle')
    for i,(n,t) in enumerate(leg):
        col = i // 8; row = i % 8
        x = 58 + col*170; y = 260 - row*17
        NUM(c, x+10, y, n); T(c, x+24, y, t, 5.8)

    T(c, 306, 104, 'DASHED POCKETS = QUICK-INFLATE AIRBAG MODULES (1112);  SQUARES = IMU ARRAY (1107)', 6.5, False, 'middle')
    T(c, 306, 60, 'FIG. 23', 12, True, 'middle')
    c.showPage(); c.save()

if __name__ == '__main__':
    fig23(sys.argv[1])

def wrap_center(c, cx, y, lines, size=6.2, bold=False, lead=8):
    for i, s in enumerate(lines):
        T(c, cx, y - i*lead, s, size, bold, 'middle')

def fig24(out):
    c = canvas.Canvas(out, pagesize=(612, 792))
    header(c, 24)
    T(c, 306, 716, 'FIG. 24 - PART XI: LAYERED FALL-SAFETY ARCHITECTURE AND', 10, True, 'middle')
    T(c, 306, 704, 'TIER-BY-TIER BUILD CHAIN WITH CROSS-SYSTEM TIE-INS', 10, True, 'middle')

    # ---- layers column
    T(c, 196, 684, 'LAYERED FALL-SAFETY ARCHITECTURE', 8, True, 'middle')
    layers = [
        (612, 668, 'LAYER 1 - PRE-FALL DETECTION AND GAIT STABILIZATION',
         ['IMU array 1107 + plantar insoles 1108 + optical posture sensing 1109',
          'crystal-timed gait-phase slip/stumble detector 1110 -> balance recovery']),
        (540, 596, 'LAYER 2 - MID-FALL JOINT STIFFENING AND CONTROLLED LOWERING',
         ['backdrivable clutch/brake fall-catch modules 1111 (hip, knee, ankle)',
          'graded stiffening within torque / range hard stops 1120']),
        (468, 524, 'LAYER 3 - PASSIVE + ACTIVE IMPACT ENERGY ABSORPTION',
         ['waterproof quick-inflate airbags 1112 (hip, pelvis, tailbone, rib, collar)',
          'harden-on-command gel pads 1113 + graded backing 1114']),
        (396, 452, 'LAYER 4 - POST-FALL RECOVERY AND EMERGENCY TIE-IN',
         ['lift-assist torque mode 1115 (sit / floor to stand)',
          'fall alert and check-in link 1116 -> caregivers / Part IV robot']),
    ]
    for (y0, y1, title, lines) in layers:
        box(c, 50, y0, 342, y1, lw=1.2)
        T(c, 196, y1-12, title, 6.8, True, 'middle')
        wrap_center(c, 196, y1-25, lines, 6.0, False, 9)
    for (a, b) in [(612, 596), (540, 524), (468, 452)]:
        arrow(c, 196, a, 196, b+1, lw=0.9)

    # Part VII tie-in box feeding layer 3
    box(c, 50, 330, 342, 380, lw=0.9, dash=(3,2))
    T(c, 196, 368, 'PART VII TIE-IN (NON-LETHAL IMPACT STACK)', 6.6, True, 'middle')
    wrap_center(c, 196, 356, ['harden-on-command gel/GEM 704, graded backing 706,', 'fast-wave / IMU sensing 708, capacitor mesh 710, fall cushions 712'], 6.0, False, 9)
    arrow(c, 196, 380, 196, 395, lw=0.9)

    # controller box
    box(c, 50, 262, 342, 314, lw=1.2)
    T(c, 196, 302, 'POTTED LOCAL GAIT, ASSIST, AND FALL CONTROLLER 1117', 6.6, True, 'middle')
    wrap_center(c, 196, 290, ['opaque potting + active key-erasing tamper mesh + owner re-key port', 'per-person adaptive profile store 1118; <= 60 V DC isolated bus;'], 6.0, False, 9)
    T(c, 196, 268, 'manual quick-release 1121; safety layer 906', 6.0, False, 'middle')

    # tie-in boxes
    ties = [
        (50, 128, 'PART II', ['super cable', '200-214 via', 'coupling 1105']),
        (128, 206, 'PART III', ['elder-base', 'utility bay', '300, 310']),
        (206, 284, 'PART IV', ['medical scanner', 'robot check-in', '400, 900']),
        (284, 362, 'CRATER SEA', ['warm swim-lake', 'waterproof use', 'BUNDLE-001']),
    ]
    T(c, 206, 170, 'CROSS-SYSTEM TIE-INS (ARROWS: DATA, POWER, ALERT LINKS TO CONTROLLER 1117)', 6.4, True, 'middle')
    for (x0, x1, t, lines) in ties:
        box(c, x0, 184, x1, 236, lw=0.9)
        T(c, (x0+x1)/2, 224, t, 6.6, True, 'middle')
        wrap_center(c, (x0+x1)/2, 213, lines, 5.8, False, 8)
        arrow(c, (x0+x1)/2, 236, (x0+x1)/2, 261, lw=0.7)

    # ---- build chain column
    T(c, 470, 684, 'TIER BUILD CHAIN', 8, True, 'middle')
    tiers = [
        (604, 668, 'TIER 1 - ENTRY', ['PASSIVE ULTRALIGHT', 'WATERPROOF BRACE'],
         ['splines 1101, tendons 1102', 'liner 1103, seals 1104', 'gel pads 1113 (passive)', 'upgrade rails/bus 1122']),
        (514, 584, 'TIER 2 - MID', ['WATERPROOF SOFT', 'POWERED ASSIST SUIT'],
         ['+ sealed actuators 1106', '+ IMU 1107, insoles 1108', '+ detector 1110', '+ charging coupling 1105', '+ profile tuning 1118']),
        (414, 494, 'TIER 3 - TOP', ['FULLY ADAPTIVE FALL-CATCH', 'AND IMPACT-SHIELD SUIT'],
         ['+ fall-catch 1111', '+ airbags 1112, gel 1113,', '  backing 1114 (Part VII)', '+ lift assist 1115', '+ alert link 1116 (Part IV)']),
        (324, 394, 'TIER 4 - OEM / RETROFIT', ['FACILITY FLEET'],
         ['white-label actuator pods', 'retrofit kits: walkers,', 'wheelchairs, braces', 'fleet station 1123']),
    ]
    for (y0, y1, t, sub, lines) in tiers:
        box(c, 372, y0, 568, y1, lw=1.2)
        T(c, 470, y1-11, t, 7.2, True, 'middle')
        wrap_center(c, 470, y1-21, sub, 6.2, True, 8)
        yy = y1 - 21 - 8*len(sub) - 3
        wrap_center(c, 470, yy, lines, 5.9, False, 8)
    ups = [(604, 584, 'UPGRADE: SNAP-ON ACTUATORS'), (514, 494, 'UPGRADE: FALL-CATCH + AIRBAGS'), (414, 394, 'OEM / RETROFIT SUPPLY')]
    for (a, b, lab) in ups:
        arrow(c, 540, a, 540, b+1, lw=0.9)
        T(c, 452, (a+b)/2 - 2, lab, 5.0, False, 'end')

    # note
    box(c, 372, 184, 568, 300, lw=0.8, dash=(3,2))
    T(c, 470, 288, 'BUILD-CHAIN RULES', 6.8, True, 'middle')
    notes = ['Each tier keeps all lower-tier', 'parts and adds modules on the', 'shared mounting rails and', 'harness bus 1122.', '', 'Every tier keeps opaque potting,', 'key-erasing tamper detection,', 'owner re-keying, hard stops 1120,', 'and quick release 1121.', '', 'Civilian personal, home, senior-', 'community, and care use only.']
    wrap_center(c, 470, 276, notes, 5.9, False, 8)

    T(c, 306, 60, 'FIG. 24', 12, True, 'middle')
    c.showPage(); c.save()

def both(a, b):
    fig23(a); fig24(b)
