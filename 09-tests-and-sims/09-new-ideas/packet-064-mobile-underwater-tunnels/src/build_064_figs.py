#!/usr/bin/env python3
# JX-PPA-064 drawings, Dec 11, 2026
import sys, math; sys.path.insert(0, '/workspace/legal/09-new-ideas/packet-064-mobile-underwater-tunnels/src')
from gap_common import *
P = '/workspace/legal/09-new-ideas/packet-064-mobile-underwater-tunnels'
HATCH = '<defs><pattern id="h" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="7" stroke="black" stroke-width="1"/></pattern><pattern id="w" width="9" height="9" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="0.9" fill="black" stroke="none"/></pattern></defs>'
def hexp(cx, cy, r, rot):
    pts = ' '.join('%.1f,%.1f' % (cx + r * math.cos(math.radians(rot + 60 * k)), cy + r * math.sin(math.radians(rot + 60 * k))) for k in range(6))
    return '<polygon points="%s"/>' % pts
def waves(y, x0, x1):
    d = 'M%d,%d' % (x0, y)
    x = x0
    while x < x1:
        d += ' q15,-9 30,0 t30,0'; x += 60
    return '<path d="%s"/>' % d
def section_h(x, y, w, h, tilt=0, cells=True):
    # side view of a section: hull rectangle with cell ring bands above and below
    s = '<g transform="rotate(%s %.1f %.1f)">' % (tilt, x + w / 2, y + h / 2)
    s += R(x, y, w, h, sw=2.6)
    if cells:
        c = h * 0.2
        s += R(x, y - c, w, c) + R(x, y + h, w, c)
        n = int(w // 18)
        for i in range(1, n): s += L(x + i * w / n, y - c, x + i * w / n, y) + L(x + i * w / n, y + h, x + i * w / n, y + h + c)
    s += '</g>'
    return s
def fig1():
    s = HATCH
    s += waves(250, 40, 780) + lead(740, 250, 13091, 20, -30)
    s += '<path d="M40,320 L190,320 L300,500 L420,565 L640,575 L690,490 L776,490 L776,780 L40,780 Z" fill="url(#w)" stroke-width="2.4"/>' + lead(540, 575, 13090, 30, 60) + lead(245, 410, 13092, -90, 20)
    s += R(40, 250, 150, 70, sw=2.4) + T(115, 290, 'shore', 12)
    s += R(190, 290, 32, 64, sw=3) + lead(206, 290, 13041, -60, -50)
    x, y = 222.0, 322.0
    L0 = 95.0
    cuts = []
    for ang in (0, 38, 38, 8, 0):
        s += '<g transform="rotate(%d %.1f %.1f)">' % (ang, x, y) + R(x, y - 15, L0, 30, sw=2.6) + R(x, y - 21, L0, 6) + R(x, y + 15, L0, 6)
        for i in range(1, 5): s += L(x + i * L0 / 5, y - 21, x + i * L0 / 5, y - 15) + L(x + i * L0 / 5, y + 15, x + i * L0 / 5, y + 21)
        s += '</g>'
        a = math.radians(ang)
        cuts.append((x, y, ang))
        x += L0 * math.cos(a); y += L0 * math.sin(a)
        s += '<rect x="%.1f" y="%.1f" width="5" height="36" fill="black" transform="rotate(%d %.1f %.1f)"/>' % (x - 2.5, y - 18, ang, x, y)
    # x,y is end of last section; bay face there
    s += R(x, y - 40, 100, 90, sw=3) + lead(x + 70, y - 40, 13040, 10, -40)
    s += lead(cuts[0][0] + 50, 343, 13010, -20, 45)
    # thrusters on 2nd and 4th section (underside)
    s += R(cuts[3][0] + 60, cuts[3][1] + 27, 20, 10, sw=2) + lead(cuts[3][0] + 80, cuts[3][1] + 36, 13070, 30, 40)
    # tethers and anchors from 3rd and 4th sections
    ax1, ax2 = 440, 540
    s += L(cuts[2][0] + 40, cuts[2][1] + 50, ax1, 562, sw=1.3) + L(cuts[3][0] + 40, cuts[3][1] + 30, ax2, 571, sw=1.3)
    s += R(ax1 - 10, 562, 20, 10, sw=2) + R(ax2 - 10, 569, 20, 10, sw=2) + lead(ax1, 572, 13063, -40, 40) + lead(437, 520, 13062, -50, 0)
    s += '<path d="M222,200 L%.1f,200" stroke-dasharray="8 5" stroke-width="1"/>' % x + L(222, 192, 222, 208, sw=1) + L(x, 192, x, 208, sw=1) + T((222 + x) / 2, 188, 'barge-road run 13000 (shore bay to subsea bay)', 12)
    s += T(408, 840, 'sections 13010 joined end to end, dry bores, held by ballast or tethers', 12) + T(408, 858, 'thrusters 13070 move and align; sections can be released and re-docked', 12)
    return s
def fig2():
    cx, cy = 408, 500
    R1, R0 = 150, 140
    s = HATCH
    # trim cell ring
    n = 31; rc = 175; r = 20.1
    for k in range(n):
        a = 360.0 * k / n
        x = cx + rc * math.cos(math.radians(a)); y = cy + rc * math.sin(math.radians(a))
        s += hexp(x, y, r, a)
    s += '<circle cx="%d" cy="%d" r="%d" stroke-width="3.2"/>' % (cx, cy, R1) + '<circle cx="%d" cy="%d" r="%d" stroke-width="1.4"/>' % (cx, cy, R0)
    s += '<circle cx="%d" cy="%d" r="%d" stroke-dasharray="6 4" stroke-width="1.2"/>' % (cx, cy, 128)
    # road deck
    s += R(cx - 106, cy + 28, 212, 9, sw=2) + L(cx - 100, cy + 25, cx + 100, cy + 25, dash=True, sw=1) + T(cx, cy + 15, 'two lanes', 11)
    s += L(cx - 70, cy + 37, cx - 70, cy + 70, sw=1.4) + L(cx + 70, cy + 37, cx + 70, cy + 70, sw=1.4)
    # bore floor ballast segment
    d = 80; hx = math.sqrt(R0 ** 2 - d ** 2)
    s += '<path d="M%.1f,%.1f L%.1f,%.1f A%d,%d 0 0 1 %.1f,%.1f Z" fill="url(#h)" stroke-width="1.6"/>' % (cx - hx, cy + d, cx + hx, cy + d, R0, R0, cx - hx, cy + d)
    # bore label
    s += T(cx, cy - 50, 'dry bore', 14) + T(cx, cy - 32, '9 m (ASSUMED)', 11)
    s += arrow(cx - R0 + 3, cy - 85, cx + R0 - 3, cy - 85) + arrow(cx + R0 - 3, cy - 85, cx - R0 + 3, cy - 85)
    # leaders
    s += lead(cx + R1 * 0.707, cy - R1 * 0.707, 13012, 70, -70)
    s += lead(cx - 126, cy - 22, 13013, -90, -40)
    s += lead(cx - 50, cy + 32, 13011, -140, 40)
    s += lead(cx + 30, cy + 110, 13061, 150, 90)
    s += lead(cx + rc * math.cos(math.radians(-100)) , cy + rc * math.sin(math.radians(-100)), 13021, 40, -90)
    s += lead(cx + rc + 0, cy, 13020, 80, 0) if False else ''
    s += lead(cx + rc + 20, cy + 6, 13020, 60, 0)
    s += '<circle cx="%.1f" cy="%.1f" r="6" fill="black"/>' % (cx - rc * math.cos(math.radians(30)), cy + rc * math.sin(math.radians(30))) + lead(cx - rc * math.cos(math.radians(30)), cy + rc * math.sin(math.radians(30)) + 4, 13022, -80, 50)
    s += '<circle cx="%d" cy="%d" r="5"/>' % (cx - 30, cy - 125) + L(cx - 30, cy - 120, cx - 30, cy - 105, sw=1.4) + lead(cx - 30, cy - 130, 13023, -70, -70) if False else ''
    s += L(cx - 80, cy - 112, cx - 30, cy - 112, sw=4) + lead(cx - 80, cy - 112, 13023, -110, -30)
    s += lead(cx - rc * 0.8, cy + 120, 13064, -90, 90) if False else ''
    s += T(408, 820, 'circular hull 13012 carries the sea pressure; hex cells 13021 only trim', 12)
    s += T(408, 840, 'flat hex wall would need 7.2334 to 22.094 times the shell thickness (DERIVED)', 12)
    s += T(408, 860, 'bore-floor ballast 13061 below the road deck 13011', 12)
    return s
def fig3():
    s = HATCH
    # bay at left
    s += R(60, 270, 250, 330, sw=3) + T(185, 630, 'docking bay 13040 / 13041', 12)
    s += '<path d="M310,320 L350,285 M310,550 L350,585" stroke-width="2.4"/>' + lead(330, 303, 13033, -25, -45)
    s += R(300, 330, 12, 210, sw=2.4) + lead(300, 440, 13042, -60, 70)
    # jack
    s += R(120, 395, 150, 26, sw=2) + L(270, 408, 420, 408, sw=3) + '<polygon points="420,401 436,408 420,415" fill="black"/>' + lead(180, 395, 13034, -30, -50)
    # clamp
    s += R(200, 290, 30, 24, sw=2) + lead(215, 290, 13036, -10, -40)
    # section at right
    s += L(430, 330, 770, 330, sw=3) + L(430, 540, 770, 540, sw=3)
    s += R(430, 290, 340, 40) + R(430, 540, 340, 40) + L(560, 290, 560, 330) + L(690, 290, 690, 330) + L(560, 540, 560, 580) + L(690, 540, 690, 580)
    s += lead(600, 290, 13020, 20, -40) + lead(600, 580, 13012, 30, 40) if False else ''
    s += lead(640, 290, 13020, 40, -40) + lead(660, 330, 13012, 50, 30)
    s += R(428, 330, 10, 210, sw=2.4) + lead(433, 520, 13014, 25, 55)
    # gasket on end face
    s += '<circle cx="424" cy="338" r="7" fill="black"/><circle cx="424" cy="532" r="7" fill="black"/>' + lead(424, 345, 13031, -30, 50)
    s += lead(430, 440, 13030, 0, 0) if False else ''
    # joint chamber
    s += '<rect x="312" y="330" width="116" height="210" stroke-dasharray="5 4" stroke-width="1.4" fill="url(#w)"/>' + lead(370, 560, 13032, 20, 50)
    # pump
    s += R(330, 150, 110, 50, sw=2) + T(385, 180, 'pump', 12) + L(385, 200, 385, 330, sw=1.6) + lead(440, 175, 13043, 40, -10) + lead(385, 260, 13044, 70, 5)
    s += L(330, 175, 220, 175, sw=1.4, dash=True) + T(215, 170, 'to sea', 11, 'end')
    s += T(540, 435, 'dry bore 13015', 13) + T(540, 455, 'road deck 13011', 11)
    s += lead(430, 440, 13030, 0, 0) if False else ''
    s += T(408, 780, 'joint chamber 13032 pumped dry; water pressure then compresses the gasket', 12)
    s += T(408, 800, '9 m seal at 100 m depth: closing force 63.947 MN, 0.42631 of the 150 MN published limit', 11)
    s += T(408, 818, '9 m face tolerates 0.63659 deg tilt before a 100 mm gap opens (DERIVED)', 11)
    s += lead(433, 310, 13030, 10, -70)
    return s
def fig4():
    s = HATCH
    cx, cy = 408, 270; Rr = 70
    s += T(408, 125, 'A: on flat seabed, ballast or tethers', 12)
    s += '<circle cx="%d" cy="%d" r="%d" stroke-width="3"/>' % (cx, cy, Rr)
    for k in range(18):
        a = 20.0 * k
        h = hexp(cx + 86 * math.cos(math.radians(a)), cy + 86 * math.sin(math.radians(a)), 10.7, a)
        if 60 <= a <= 120: h = h.replace('<polygon', '<polygon fill="url(#h)"')
        s += h
    s += lead(cx + 29, cy + 77, 13060, 62, -30)
    d = 38; hx = math.sqrt(Rr ** 2 - d ** 2)
    s += '<path d="M%.1f,%.1f L%.1f,%.1f A%d,%d 0 0 1 %.1f,%.1f Z" fill="url(#h)"/>' % (cx - hx, cy + d, cx + hx, cy + d, Rr, Rr, cx - hx, cy + d) + lead(cx + 20, cy + 45, 13061, -6, -30)
    s += L(60, 370, 776, 370, sw=2.4) + '<path d="M60,370 L776,370 L776,400 L60,400 Z" fill="url(#w)" stroke="none"/>' + lead(700, 380, 13090, 0, 40)
    s += L(cx - 70, cy - 20, 250, 360, sw=1.4) + L(cx + 70, cy - 20, 566, 360, sw=1.4) + R(240, 360, 22, 12, sw=2) + R(555, 360, 22, 12, sw=2)
    s += lead(250, 360, 13063, -20, -40) + lead(330, 320, 13062, -50, -30) + lead(cx - 70, cy - 20, 13064, -40, -50)
    s += lead(cx + 70, cy - 70, 13010, 60, -30)
    s += T(408, 470, 'B: on a steep slope, in a current', 12)
    # slope at 30 degrees: y = 520 + 0.57735 (x - 200)
    s += '<path d="M60,520 L200,520 L720,820 L776,820 L776,900 L60,900 Z" fill="url(#w)" stroke-width="2.4"/>' + lead(560, 744, 13092, 60, -50)
    gx, gy = 430, 520 + 0.57735 * 230
    def tp(lx, ly):
        a = math.radians(30)
        return (gx + lx * math.cos(a) - ly * math.sin(a), gy + lx * math.sin(a) + ly * math.cos(a))
    s += '<g transform="translate(%.1f %.1f) rotate(30)">' % (gx, gy) + R(-110, -64, 220, 34, sw=2.6) + R(-110, -72, 220, 8) + R(-110, -30, 220, 8)
    for lx in (-60, 60):
        s += L(lx, -22, lx, -3, sw=2) + R(lx - 12, -4, 24, 4, sw=1.6)
    s += R(-190, -10, 24, 10, sw=2) + L(-166, -5, -110, -52, sw=1.4) + '</g>'
    p = tp(-60, -18); s += lead(p[0], p[1], 13071, -60, 40)
    p = tp(0, -72); s += lead(p[0], p[1], 13010, 20, -50)
    p = tp(-178, -10); s += lead(p[0], p[1], 13063, -30, -40)
    s += arrow(700, 560, 620, 560) + arrow(700, 590, 620, 590) + arrow(700, 620, 620, 620) + T(660, 545, 'current 13093', 12)
    s += T(408, 940, 'slope 30 deg, friction 0.5: needs 0.57735, so the section slides without an anchor (DERIVED, MODELED)', 11)
    s += T(408, 958, 'fixed heavy-concrete ballast 13060 fills cells and bore floor: 5771.7 to 7037.4 t per 100 m at BWR 1.00', 11)
    return s
def fig5():
    s = HATCH
    # helicopter
    s += '<ellipse cx="300" cy="190" rx="60" ry="26"/>' + L(360, 186, 470, 176, sw=3) + L(470, 160, 470, 196, sw=2) + L(230, 150, 370, 150, sw=3) + L(300, 150, 300, 164, sw=2) + L(240, 218, 350, 218, sw=2) + L(262, 214, 262, 218, sw=2)
    s += lead(300, 214, 13082, -60, 30)
    s += L(280, 216, 250, 330, sw=1.2) + L(320, 216, 350, 330, sw=1.2)
    # slung section (cylinder)
    s += R(230, 330, 140, 52, sw=2.6) + '<ellipse cx="230" cy="356" rx="8" ry="26"/><ellipse cx="370" cy="356" rx="8" ry="26"/>'
    s += R(240, 318, 10, 12) + R(350, 318, 10, 12) + lead(245, 318, 13081, -40, -20)
    s += lead(300, 382, 13080, 20, 36)
    s += T(300, 440, 'bore 2.4 m, 200 m rating', 11) + T(300, 456, '8.619 m long, 20,000 kg sling (MODELED)', 11)
    # water line
    s += waves(520, 40, 780) + T(660, 505, 'sea surface', 11)
    # cargo aircraft side view (right top)
    s += '<path d="M470,330 Q470,300 520,300 L740,300 L776,260 L776,330 L740,350 L520,350 Q470,350 470,330 Z"/>' + L(520, 300, 520, 350, sw=1)
    s += lead(620, 300, 13083, 30, -40)
    s += R(540, 318, 80, 22, sw=2) + R(630, 318, 80, 22, sw=2) + T(625, 372, 'segments in the hold', 11)
    s += T(625, 396, '35.302 m long, 77,519 kg cargo (MODELED)', 11)
    # joined run underwater
    s += '<path d="M40,640 L776,640 L776,760 L40,760 Z" fill="url(#w)" stroke="none"/>' + L(40, 640, 776, 640, sw=2.4)
    s += R(80, 600, 150, 40, sw=2.6) + R(240, 600, 150, 40, sw=2.6) + R(400, 600, 150, 40, sw=2.6)
    s += R(231, 606, 8, 28, sw=1.6) + R(391, 606, 8, 28, sw=1.6)
    s += lead(235, 606, 13085, 10, -50) + lead(150, 600, 13080, -10, -40)
    s += R(95, 640, 40, 12, sw=2) + R(255, 640, 40, 12, sw=2) + R(415, 640, 40, 12, sw=2) + lead(275, 652, 13084, 20, 40)
    s += '<path d="M550,610 L600,610 L640,560 L700,560" stroke-width="1.5"/>' if False else ''
    s += arrow(300, 400, 300, 585) if False else ''
    s += T(408, 800, 'a dry flown-in section is still buoyant (20.79 t uplift for the sling section), so hold-down is added on site', 11)
    s += T(408, 820, 'joined into long runs by the sealed joints of FIG. 3', 11)
    return s
def fig6():
    s = HATCH
    # long section of one section: bore with end bulkheads, manifold, pump, outlet; cell rows above/below
    s += R(120, 360, 560, 160, sw=3) + T(400, 420, 'section 13010, long section', 11)
    s += R(100, 360, 20, 160, sw=2.4) + R(680, 360, 20, 160, sw=2.4) + lead(110, 360, 13014, -20, -40) + lead(690, 360, 13014, 20, -40)
    s += R(120, 300, 560, 60) + R(120, 520, 560, 60)
    for i in range(1, 8): s += L(120 + i * 70, 300, 120 + i * 70, 360) + L(120 + i * 70, 520, 120 + i * 70, 580)
    s += lead(190, 300, 13020, -20, -40)
    s += T(330, 455, 'dry bore 13015', 13)
    # flush manifold along floor
    s += L(150, 495, 520, 495, sw=3.5) + lead(250, 495, 13050, 0, 40) + R(520, 478, 60, 34, sw=2.2) + T(550, 500, 'pump', 11) + lead(580, 485, 13051, 30, -40)
    s += L(580, 495, 640, 495, sw=3) + L(640, 495, 640, 560, sw=3) + L(640, 560, 640, 600, sw=3) + '<polygon points="628,540 652,540 640,556" fill="black"/>' + lead(652, 545, 13052, 40, 0)
    s += arrow(640, 600, 640, 650) + T(640, 668, 'to sea', 11)
    # blow system
    s += R(190, 150, 120, 50, sw=2.2) + T(250, 180, 'air tank', 12) + lead(190, 160, 13024, -40, -10)
    s += L(250, 200, 250, 250, sw=3) + L(250, 250, 520, 250, sw=3) + lead(400, 250, 13023, 0, -34)
    for x in (190, 330, 470):
        s += L(x, 250, x, 300, sw=2) + '<circle cx="%d" cy="300" r="5" fill="black"/>' % x
    s += lead(330, 300, 13022, 30, -30) if False else ''
    s += lead(470, 296, 13022, 50, -36)
    s += T(408, 760, 'flush the bore at the surface: 0.18271 GJ per 100 m (MODELED); at 100 m depth 9.1353 GJ', 12)
    s += T(408, 780, 'cell blowdown at 100 m: 3.1993 GJ by pump or 5.8935 GJ by ideal isothermal air (MODELED)', 12)
    s += T(408, 800, 'the bore stays dry for life; only the cell ring is trimmed', 12)
    return s
figs = [dict(title='Barge-road run across a steep shelf', svg=fig1()), dict(title='Section: circular hull, outer trim cells, deck, ballast', svg=fig2()), dict(title='Docking joint: gasket, funnel, jack, joint chamber, pump', svg=fig3()),
        dict(title='Hold-down: ballast, tethers, anchors, crawler legs', svg=fig4()), dict(title='Flight-portable 2.4 m bore sections', svg=fig5()), dict(title='Flush manifold and trim-cell blow system', svg=fig6()),
        dict(title='Build chain, stages C0 to C4', **chain(['C0: tug-towed dry sections, Gina-type gaskets, fixed ballast or tethers, bays', 'C1: hold-down tethers and anchors, seal lines, shore bays', 'C2: circular hull with outer hex trim cells, flush manifold', 'C3: thrusters, crawler legs, subsea docking bays', "C4: flight-portable 2.4 m sections, autonomous bays, inventor's units, networks"], 13095, 13099))]
h = build_figs(figs, 'JX-PPA-064', P + '/src/figs'); pdf(h, P + '/PPA-064-drawings.pdf')
print('sheets', pages(P + '/PPA-064-drawings.pdf'), 'figs', len(figs))
