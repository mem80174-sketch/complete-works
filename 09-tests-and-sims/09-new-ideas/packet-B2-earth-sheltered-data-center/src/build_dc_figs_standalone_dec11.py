#!/usr/bin/env python3
# JX-PPA-050 standalone-bin update, Dec 11, 2026 (adds FIG. 18; copy of build_dc_figs_dec11.py). Rebuilds only this packet. Reads build_common from released-four-dec10 (read only).
import sys, math, re, os, json
sys.path.insert(0, '/workspace/legal/09-new-ideas/released-four-dec10')
from build_common import *
P = '/workspace/legal/09-new-ideas/packet-B2-earth-sheltered-data-center'
BACK = P + '/backups/pre-dec11-update'
# ---------- old figures 1-10 from the Dec 10 build script, numerals moved from 103xx to the 107xx set used in the spec ----------
src = open('/workspace/legal/09-new-ideas/b2-work/prev-dec11/build_b2.py.bak').read()
a = src.index('def hexpts'); b = src.index('# ======================= CRYSTAL ARRAY')
code = re.sub(r'\b103(\d\d)\b', r'107\1', src[a:b])
ns = dict(globals()); exec(code, ns)
figs = list(ns['figs_dc']); hexagon = ns['hexagon']
# ---------- new figures ----------
def rectp(x, y, w, h, dash=False, sw=None):
    d = ' stroke-dasharray="6 4"' if dash else ''
    w2 = f' stroke-width="{sw}"' if sw else ''
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}"{d}{w2}/>'
def halls(ox, y, n=2, w=75, h=55, gap=10):
    return ''.join(rectp(ox + i * (w + gap), y, w, h) for i in range(n))
def terrain_panel(ox, oy, kind):
    gy = oy + 190; s = ''
    s += halls(ox + 85, oy + 240)
    s += lead(ox + 122, oy + 295, 10710, 0, 30)
    if kind == 'mountain':
        s += f'<path d="M{ox},{gy} L{ox+30},{gy} L{ox+170},{oy+30} L{ox+310},{gy} L{ox+340},{gy}" stroke-width="2"/>'
        s += lead(ox + 170, oy + 120, 10724, 60, -10) + lead(ox + 170, oy + 30, 10704, 50, 0)
        s += f'<path d="M{ox+75},{gy} L{ox+75},{oy+300} L{ox+270},{oy+300} L{ox+270},{gy}" stroke-dasharray="6 4"/>'
        s += T(ox + 170, oy + 345, 'mountain version 10704: halls in a rock chamber', 11)
    elif kind == 'desert':
        s += f'<path d="M{ox},{gy} Q{ox+60},{gy-28} {ox+120},{gy} T{ox+240},{gy} T{ox+340},{gy}" stroke-width="2"/>'
        s += rectp(ox + 250, gy - 48, 56, 42) + lead(ox + 306, gy - 30, 10726, 20, -30)
        s += f'<path d="M{ox+278},{gy} L{ox+278},{oy+265} L{ox+245},{oy+265}" stroke-dasharray="6 4"/>'
        s += lead(ox + 60, gy - 14, 10705, 0, -50)
        s += lead(ox + 150, gy + 30, 10720, 40, -10)
        s += T(ox + 170, oy + 345, 'desert version 10705: dry-air stage 10726 ahead of the cover', 11)
    elif kind == 'water':
        wy = gy - 90
        s += f'<path d="M{ox},{wy} Q{ox+40},{wy-10} {ox+80},{wy} T{ox+160},{wy} T{ox+240},{wy} T{ox+320},{wy} T{ox+340},{wy}"/>'
        for x in range(ox + 20, ox + 330, 40): s += f'<line x1="{x}" y1="{wy+14}" x2="{x}" y2="{wy+24}" stroke-dasharray="2 4"/>'
        s += f'<path d="M{ox},{gy} L{ox+340},{gy}" stroke-width="2"/>'
        s += lead(ox + 250, wy + 40, 10725, 50, -30) + lead(ox + 20, gy, 10706, 0, 40)
        s += T(ox + 170, oy + 345, 'water-covered version 10706: halls in the bed', 11)
    else:
        s += f'<path d="M{ox},{gy} L{ox+50},{gy} Q{ox+170},{gy-60} {ox+290},{gy} L{ox+340},{gy}" stroke-width="2"/>'
        s += lead(ox + 170, gy - 38, 10719, 60, -30) + lead(ox + 25, gy, 10707, 0, -50)
        s += f'<path d="M{ox+75},{oy+232} L{ox+75},{oy+300} L{ox+270},{oy+300} L{ox+270},{oy+232}" stroke-dasharray="6 4"/>' + lead(ox + 270, oy + 270, 10716, 40, 10)
        s += T(ox + 170, oy + 345, 'plain buried version 10707: earth cover only', 11)
    return s
def fig_terrain():
    s = terrain_panel(40, 120, 'mountain') + terrain_panel(430, 120, 'desert') + terrain_panel(40, 520, 'water') + terrain_panel(430, 520, 'plain')
    s += T(408, 940, 'damping depth 1.736 to 3.1694 m; 90 percent of the yearly swing gone at 3.9972 to 7.2978 m (DERIVED, alpha ASSUMED)', 11)
    s += T(408, 958, 'cover passes 4 to 50 W per square metre; fill from own dig 0.3646 fully buried, 0.1571 half buried (DERIVED)', 11)
    s += T(408, 976, 'farm 10701, community deck 10702 and existing place 10703 are in FIG. 1, FIG. 2 and FIG. 8', 11)
    return s
def fig_shelter():
    s = '<line x1="60" y1="300" x2="760" y2="300" stroke-width="2"/>' + lead(60, 300, 10714, 0, -20)
    for x in (300, 400, 500): s += f'<line x1="{x}" y1="170" x2="{x}" y2="285" stroke-dasharray="6 5"/>' + f'<polygon points="{x},290 {x-5},278 {x+5},278" fill="black"/>'
    s += T(400, 150, 'storm, debris, flood, fallout', 11)
    s += rectp(150, 300, 520, 230, dash=True) + lead(670, 400, 10720, 40, -20)
    s += arrow(710, 302, 710, 528) + lead(710, 420, 10721, 30, 30)
    s += halls(180, 545, 2, 130, 100, 20) + lead(245, 645, 10710, 0, 30)
    s += rectp(500, 545, 80, 100) + rectp(600, 545, 80, 100) + lead(680, 560, 10793, 30, -20)
    s += rectp(525, 605, 30, 30) + lead(555, 620, 10729, -90, 30)
    s += '<rect x="490" y="570" width="10" height="40" fill="black"/>' + lead(490, 590, 10727, -60, 40)
    s += '<line x1="100" y1="300" x2="100" y2="695"/><line x1="125" y1="300" x2="125" y2="695"/>' + '<rect x="98" y="470" width="29" height="10" fill="black"/>' + lead(127, 475, 10727, 40, -30)
    s += '<line x1="100" y1="695" x2="700" y2="695"/><line x1="125" y1="670" x2="700" y2="670"/>' + lead(400, 695, 10790, 0, 40)
    s += '<line x1="540" y1="300" x2="540" y2="545"/>' + rectp(520, 235, 40, 30) + '<line x1="540" y1="265" x2="540" y2="300"/>' + lead(560, 250, 10728, 50, -20)
    s += lead(400, 400, 10708, 0, 0) if False else lead(300, 420, 10708, -20, 0)
    s += T(408, 790, 'sealed all-underground: shelter rooms, air, water and power stay below the cover; the surface may carry any use or none', 11)
    s += T(408, 808, 'access by tunnel through sealed doors; air drawn through a filter and kept above outside pressure', 11)
    return s
def fig_lift():
    s = ''
    labels = ['stage a: service tunnel under the section, forms placed flat', 'stage b: raised in small increments, level held by monitors', 'stage c: fill placed under the raised section']
    for k, (gy, r) in enumerate([(215, 0), (490, 24), (765, 48)]):
        F = gy + 74; bot = F - (14 + r); top = gy - r
        s += f'<line x1="60" y1="{gy}" x2="140" y2="{gy}" stroke-width="2"/><line x1="660" y1="{gy}" x2="760" y2="{gy}" stroke-width="2"/>'
        if r: s += f'<line x1="140" y1="{gy}" x2="660" y2="{gy}" stroke-dasharray="3 4"/>'
        s += rectp(140, top, 520, bot - top)
        for x, h in [(180, 50), (300, 70), (470, 40)]: s += rectp(x, top - h, 70, h)
        s += f'<line x1="140" y1="{F}" x2="660" y2="{F}" stroke-width="2"/><line x1="140" y1="{bot}" x2="140" y2="{F}"/><line x1="660" y1="{bot}" x2="660" y2="{F}"/>'
        if k < 2:
            for i in range(4): s += rectp(185 + i * 120, F - (14 + r), 60, 14 + r)
        else:
            for x in range(150, 660, 18): s += f'<line x1="{x}" y1="{F}" x2="{x+14}" y2="{bot}" stroke-width="0.8"/>'
        s += T(408, F + 28, labels[k], 11)
        if k == 0: s += lead(660, F - 20, 10742, 40, 20) + lead(240, F - 8, 10718, 0, 40)
        if k == 1:
            s += rectp(150, F - 14 - r, 14, 14 + r, sw=3) + rectp(630, F - 14 - r, 14, 14 + r, sw=3) + lead(644, F - 20, 10743, 40, 20)
            s += arrow(710, gy - 5, 710, gy - r - 30) + lead(710, gy - 20, 10744, 30, 0) + f'<circle cx="140" cy="{top+20}" r="6"/>' + lead(134, top + 20, 10745, -40, -10)
        if k == 2:
            s += lead(400, bot + 28, 10746, 0, 0) if False else lead(660, F - 30, 10746, 40, 0)
            s += f'<rect x="128" y="{gy-4}" width="12" height="8" fill="black"/>' + lead(128, gy, 10747, -40, -26)
    return s
def drone(x, y):
    s = f'<rect x="{x-20}" y="{y}" width="40" height="12"/>'
    for dx in (-28, 28): s += f'<line x1="{x+dx-10}" y1="{y-4}" x2="{x+dx+10}" y2="{y-4}"/><line x1="{x+dx}" y1="{y-4}" x2="{x+dx*0.7:.0f}" y2="{y+6}"/>'
    return s
def fig_forms():
    s = '<line x1="60" y1="790" x2="760" y2="790" stroke-width="2"/>'
    s += '<line x1="110" y1="790" x2="110" y2="240" stroke-width="3"/><line x1="700" y1="790" x2="700" y2="240" stroke-width="3"/><line x1="110" y1="250" x2="700" y2="250" stroke-width="2"/>' + lead(110, 330, 10749, -10, -40) if False else ''
    s += '<line x1="110" y1="790" x2="110" y2="240" stroke-width="3"/><line x1="700" y1="790" x2="700" y2="240" stroke-width="3"/><line x1="110" y1="250" x2="700" y2="250" stroke-width="2"/>'
    s += lead(700, 330, 10749, 30, -20)
    s += '<path d="M170,250 L170,380 Q200,400 235,380 ,380 L300,250 Z"/>' + lead(170, 320, 10748, -20, 40)
    s += '<line x1="360" y1="250" x2="360" y2="330"/><line x1="430" y1="250" x2="430" y2="330"/>' + rectp(350, 330, 90, 45, dash=True) + lead(440, 355, 10748, 30, 20)
    pts = [(250, 790), (250, 560), (300, 520), (350, 560), (400, 520), (450, 560), (500, 520), (550, 560), (550, 790)]
    s += '<polyline points="' + ' '.join(f'{x},{y}' for x, y in pts) + '" stroke-width="2.4"/>'
    for x, y in [(300, 520), (400, 520), (500, 520)]: s += f'<line x1="{x}" y1="{y}" x2="{x}" y2="700" stroke-dasharray="3 4" stroke-width="0.8"/>'
    s += lead(250, 650, 10759, -60, -20)
    s += '<ellipse cx="400" cy="700" rx="110" ry="60" stroke-dasharray="8 4"/>' + lead(400, 760, 10757, 0, 0) if False else '<ellipse cx="400" cy="700" rx="110" ry="60" stroke-dasharray="8 4"/>' + lead(510, 720, 10757, 40, 40)
    s += '<polyline points="' + ' '.join(f'{x},{y-12}' for x, y in pts[1:8]) + '" stroke-width="4"/>' + lead(250, 548, 10779, -60, -20)
    s += drone(600, 420) + lead(620, 420, 10769, 40, -10)
    s += '<line x1="598" y1="432" x2="520" y2="528" stroke-dasharray="5 3"/><line x1="604" y1="432" x2="560" y2="548" stroke-dasharray="5 3"/>'
    for x, y in [(540, 500), (560, 490), (575, 515), (525, 515)]: s += f'<circle cx="{x}" cy="{y}" r="3"/>'
    s += lead(575, 515, 10778, 45, 20)
    s += drone(300, 450) + '<line x1="300" y1="462" x2="330" y2="545" stroke-dasharray="2 3" stroke-width="2.4"/>' + lead(290, 460, 10776, -50, 20)
    cells = 6; x0, y0, c = 592, 600, 16
    for i in range(cells):
        for j in range(cells):
            n = (i * cells + j) * 7 % 36 + 1
            s += rectp(x0 + j * c, y0 + i * c, c, c, sw=0.8) + T(x0 + j * c + c / 2, y0 + i * c + 11, str(n), 8)
    s += lead(x0, y0 + 8, 10777, -22, -14) + T(x0 + 48, y0 + 112, 'one pass, no repeats', 9)
    s += T(408, 850, 'hung tarps, hung forms and overhead gear 10748 and 10749; forms 10759 with inflatable molds 10757', 11)
    s += T(408, 868, 'wet layer p = rho g h: 5.88399 / 11.76798 / 23.53596 kPa under 0.25 / 0.5 / 1 m (DERIVED)', 11)
    return s
def fig_upward():
    s = '<line x1="40" y1="800" x2="780" y2="800" stroke-width="2"/>'
    for x, w, top in [(120, 90, 440), (330, 100, 380), (560, 100, 460)]: s += rectp(x, top, w, 800 - top)
    s += '<rect x="60" y="520" width="700" height="16" fill="white" stroke-width="2.4"/>' + lead(760, 528, 10753, 0, -40)
    s += lead(380, 380, 10754, 40, -30)
    for (x0, x1) in [(212, 328), (432, 558)]:
        n = int((x1 - x0) // 32)
        for row in range(2):
            for i in range(n):
                cx = x0 + 17 + i * 32 + (16 if row else 0); cy = 556 + row * 27
                if cx + 17 <= x1 + 6: s += hexagon(cx, cy, 17, rot=30, sw=1.2)
    s += lead(270, 575, 10755, 60, 40)
    s += '<rect x="548" y="430" width="124" height="364" rx="14" stroke-dasharray="6 4"/>' + lead(672, 700, 10756, 40, 10)
    s += '<line x1="70" y1="518" x2="750" y2="518" stroke-dasharray="14 6"/>' + lead(150, 518, 10767, 0, -40)
    s += '<line x1="70" y1="508" x2="750" y2="508" stroke-width="0.8"/>' + lead(250, 508, 10766, 0, -60) if False else '<line x1="70" y1="508" x2="750" y2="508" stroke-width="0.8"/>' + lead(250, 508, 10766, 0, -60)
    s += lead(500, 518, 10764, 0, -90)
    s += T(408, 850, 'upper level 10753 carried by existing buildings 10754, tied by an interlocking hex frame 10755', 11)
    s += T(408, 868, 'each building in its own pocket wrap 10756 so loads spread and the whole city still flexes', 11)
    return s
def fig_mound():
    prof = [(60, 780), (170, 780), (170, 700), (240, 700), (240, 620), (330, 620), (330, 540), (500, 540), (500, 620), (570, 620), (570, 700), (640, 700), (640, 780), (760, 780)]
    s = '<polyline points="' + ' '.join(f'{x},{y}' for x, y in prof) + '" stroke-width="2.4"/>'
    s += lead(250, 625, 10737, -40, -50) + lead(410, 600, 10736, 0, 0) if False else lead(240, 625, 10737, -30, -60) + lead(420, 600, 10736, 0, 40) if False else lead(240, 620, 10737, -30, -60)
    s += lead(415, 600, 10736, 30, 30) if False else T(415, 600, '10736', 13)
    s += halls(340, 640, 2, 70, 60, 10) + lead(410, 700, 10710, 0, 0) if False else halls(340, 640, 2, 70, 60, 10) + lead(480, 700, 10710, 30, 20)
    s += '<line x1="60" y1="755" x2="760" y2="755"/><line x1="60" y1="770" x2="760" y2="770"/>' + lead(120, 755, 10790, 0, -30)
    s += '<line x1="330" y1="538" x2="500" y2="538" stroke-width="5"/>' + lead(340, 538, 10738, -30, -30)
    s += '<line x1="330" y1="500" x2="500" y2="500" stroke-width="1.4"/>' + ''.join(f'<line x1="{x}" y1="500" x2="{x}" y2="540" stroke-width="0.8"/>' for x in range(340, 500, 40)) + lead(420, 500, 10739, 0, -40)
    s += '<line x1="500" y1="538" x2="700" y2="538" stroke-width="5"/><line x1="500" y1="522" x2="700" y2="522" stroke-width="1.2"/>' + lead(600, 530, 10764, 0, -50)
    s += rectp(700, 538, 60, 242) + '<line x1="600" y1="540" x2="600" y2="700"/><line x1="668" y1="540" x2="668" y2="780"/>'
    s += f'<path d="M640,780 L640,735 Q654,712 668,735 L668,780"/>' + '<path d="M700,780 L700,735 Q684,712 668,735"/>' if False else '<path d="M640,780 L640,735 Q654,712 668,735"/><path d="M668,735 Q684,712 700,735 L700,780"/>'
    s += lead(654, 745, 10765, 10, 30) + arrow(630, 770, 700, 770) if False else lead(654, 745, 10765, 10, 30)
    s += '<line x1="80" y1="779" x2="170" y2="705" stroke-width="3"/>' + lead(110, 750, 10768, -10, -40)
    s += T(408, 850, 'stepped mound of kept earth on higher ground over buried halls; deck road, raised walkway and wide bridge roadway', 11)
    s += T(408, 868, 'recesses under the roadway give animals a way through; towns sit higher against floods and storm surge', 11)
    return s
figs += [dict(title='Placement by site: mountain, desert, water-covered, plain buried', svg=fig_terrain()),
 dict(title='Sealed all-underground public shelter use, section', svg=fig_shelter()),
 dict(title='Lifting an existing section in stages', svg=fig_lift()),
 dict(title='Forms, hanging tarps, drone-sprayed concrete and pulsed drying', svg=fig_forms()),
 dict(title='Upward makeover: upper level on existing buildings', svg=fig_upward()),
 dict(title='Mound on higher ground with roads, walkways and a bridge roadway', svg=fig_mound()),
 dict(title='Build chain stages for lifting and upward building',
      boxes=[dict(t='C0: one section or building lifted with tunnels, jacks, inflatable bags', n=10787),
             dict(t='C1: district lift in stages; hung tarps and inflatable molds; foam forms'),
             dict(t='C2: drone-sprayed concrete and mist; pulsed quick drying; upper level; mounds'),
             dict(t='C3: interlocking hex frame, pocket wraps, bridge roadways, sealed shelter network'),
             dict(t='C4: done by the work units of 64/209,179', n=10788)], notes=['each stage stays selectable as a buyer option'])]

def fig_standalone():
    s = ''
    # panel A: coupled
    s += T(60, 125, 'A. coupled to an earth-sheltered facility (10701, 10702 or 10703)', 12, 'start')
    s += '<line x1="60" y1="190" x2="760" y2="190" stroke-width="2"/>'
    s += rectp(80, 190, 190, 120, dash=True) + lead(80, 250, 10720, -10, 0) if False else rectp(80, 190, 190, 120, dash=True) + lead(270, 215, 10720, 30, -25)
    s += halls(100, 235, 2, 70, 55, 10) + lead(175, 290, 10710, 20, 30)
    s += rectp(520, 190, 80, 160) + lead(600, 300, 10782, 30, -10)
    s += rectp(500, 140, 120, 50) + lead(620, 150, 10785, 30, -20)
    s += T(560, 170, 'factory 10780', 11)
    s += rectp(545, 235, 30, 34) + lead(575, 250, 10783, 40, 10)
    s += rectp(530, 150, 22, 16) + lead(530, 155, 10786, -40, -20)
    s += '<line x1="270" y1="335" x2="520" y2="335"/><line x1="270" y1="347" x2="520" y2="347"/>' + lead(380, 335, 10790, 0, -30)
    s += arrow(500, 341, 521, 341) + lead(521, 341, 10784, 50, 20)
    s += T(330, 392, 'bin 10781: shaft 10782, car 10783, inlet 10784, floor 10785, drive 10786', 11)
    # panel B: standalone
    s += T(60, 430, 'B. standalone unit 10789 placed anywhere it fits, no halls', 12, 'start')
    s += '<polyline points="60,540 300,540 420,490 760,490" stroke-width="2"/>'
    s += '<polygon points="330,525 390,478 450,478 500,490 500,490 330,540" stroke-width="1.4"/>' if False else '<polyline points="360,505 410,462 470,462 505,490" stroke-width="1.6"/>'
    s += lead(385, 483, 10794, -60, -10)
    s += rectp(520, 490, 80, 150) + lead(600, 610, 10782, 30, 10)
    s += rectp(500, 440, 120, 50) + lead(620, 450, 10785, 30, -20) + T(560, 470, 'factory 10780', 11)
    s += rectp(545, 540, 30, 34) + lead(575, 555, 10783, 40, 10)
    s += rectp(530, 450, 22, 16) + lead(530, 455, 10786, -40, -20)
    s += '<line x1="260" y1="540" x2="520" y2="620" stroke-width="2"/><line x1="260" y1="550" x2="520" y2="630" stroke-width="2"/>' + arrow(500, 614, 521, 622) + lead(521, 622, 10784, 50, 20)
    s += T(200, 585, 'chute from collection points', 11)
    s += '<line x1="600" y1="625" x2="720" y2="625" stroke-dasharray="6 4"/><line x1="600" y1="635" x2="720" y2="635" stroke-dasharray="6 4"/>' + lead(700, 625, 10790, 20, -30)
    s += T(560, 668, 'berm 10794 is built from the earth dug for the shaft', 11)
    # panel C: paired with hub
    s += T(60, 710, 'C. paired with a waste-to-energy hub of JX-PPA-045', 12, 'start')
    s += '<line x1="60" y1="790" x2="760" y2="790" stroke-width="2"/>'
    s += rectp(90, 735, 200, 55) + T(190, 768, 'hub receiving floor', 12) + lead(290, 750, 10799, 30, -25)
    s += rectp(500, 740, 120, 50) + T(560, 770, 'factory 10780', 11)
    s += rectp(520, 790, 80, 150) + lead(600, 905, 10782, 30, 10)
    s += rectp(545, 840, 30, 34) + lead(575, 855, 10783, 40, 10)
    s += '<line x1="290" y1="775" x2="400" y2="775"/><line x1="400" y1="775" x2="400" y2="920"/><line x1="400" y1="920" x2="520" y2="920"/>'
    s += arrow(500, 920, 521, 920) + lead(521, 920, 10784, 50, 20)
    s += T(408, 975, 'same bin 10781 with or without halls; stages C0 10787 to C4 10788 as in FIG. 17', 11)
    s += T(408, 993, 'spoil from the shaft is kept for the berm, cover or grade fill of the site; link to utility tunnels is optional', 11)
    return s
figs.append(dict(title='Waste-factory elevator bin: coupled, standalone anywhere it fits, and paired with a hub', svg=fig_standalone()))
h = build_figs(figs, 'JX-PPA-050', P + '/src/figs'); pdf(h, P + '/PPA-B2-DC-drawings.pdf')
nsheets = pages(P + '/PPA-B2-DC-drawings.pdf'); print('sheets', nsheets, 'figs', len(figs))
