#!/usr/bin/env python3
# JX-PPA-056 drawings, Dec 11, 2026
import sys; sys.path.insert(0, '/workspace/legal/09-new-ideas/packet-056-heat-spreading-seed/src')
from gap_common import *
P = '/workspace/legal/09-new-ideas/packet-056-heat-spreading-seed'
def fins(x, y, w, n=9, hgt=70):
    s = R(x, y, w, 24)
    for i in range(n): fx = x + 10 + i * (w - 20) / (n - 1); s += L(fx, y + 24, fx, y + 24 + hgt, sw=3)
    return s
def fig1:
    s = '<rect x="150" y="700" width="520" height="90" fill="none"/>' + T(410, 750, 'heat source (chip, power device, lamp)') + lead(670, 745, 12170, 30, 20)
    s += '<rect x="360" y="690" width="100" height="10" fill="black"/>' + lead(360, 695, 12120, -60, 30) + T(250, 735, '', 11)
    s += R(330, 670, 160, 18) + lead(330, 679, 12121, -60, -20)
    s += R(310, 610, 200, 60, sw=2.4) + T(410, 645, 'seed crystal') + lead(510, 630, 12110, 40, -10)
    s += R(290, 460, 240, 150) + T(410, 530, 'converter') + lead(530, 535, 12130, 40, 0)
    s += L(290, 600, 530, 600, dash=True) + lead(300, 600, 12131, -60, 20) + L(290, 470, 530, 470, dash=True) + lead(300, 470, 12132, -60, -20)
    s += fins(260, 340, 300) + lead(560, 360, 12140, 40, -10)
    s += L(530, 500, 640, 500) + L(530, 520, 640, 520) + R(640, 480, 110, 60) + T(695, 515, 'store / load', 11) + lead(695, 540, 12160, 20, 40)
    for x in (360, 410, 460): s += arrow(x, 690, x, 620)
    s += T(408, 870, 'heat flows up from the hot spot through the seed to the converter hot side; cold side to the sink', 12)
    s += T(408, 888, 'the seed makes no energy; it delivers the hot-spot temperature to the converter with less loss', 12)
    return s
def fig2:
    s = T(160, 160, 'plate or disc', 13) + '<ellipse cx="160" cy="260" rx="100" ry="40"/>' + '<path d="M60,260 L60,285 A100,40 0 0 0 260,285 L260,260"/>' + lead(260, 270, 12111, 30, -30)
    s += '<rect x="120" y="330" width="80" height="10" fill="black"/>' + T(160, 360, 'hot spot below', 11)
    s += T(410, 160, 'bar or fin', 13) + R(330, 240, 160, 30) + L(490, 240, 520, 225) + L(490, 270, 520, 255) + L(520, 225, 520, 255) + L(330, 240, 360, 225) + L(360, 225, 520, 225) + lead(420, 270, 12112, 20, 40)
    s += R(500, 290, 80, 60) + T(540, 325, 'converter', 11) + arrow(490, 262, 520, 290)
    s += T(660, 160, 'ring', 13) + '<circle cx="660" cy="270" r="80"/><circle cx="660" cy="270" r="45"/>' + lead(720, 220, 12113, 30, -30) + T(660, 275, 'hot path', 11)
    s += T(408, 470, 'size and shape are chosen first; placement comes last', 13)
    s += R(150, 540, 520, 300, dash=True) + T(410, 570, 'combined on one device', 12)
    s += '<ellipse cx="270" cy="690" rx="70" ry="28"/>' + R(400, 670, 130, 26) + '<circle cx="600" cy="690" r="45"/><circle cx="600" cy="690" r="25"/>'
    s += lead(270, 718, 12111, 0, 50) + lead(465, 696, 12112, 0, 70) + lead(600, 735, 12113, 0, 40)
    return s
def fig3:
    s = R(120, 400, 580, 40, sw=2) + T(410, 425, 'seed plate, thickness t, conductivity k') + lead(700, 420, 12111, 30, -30)
    s += '<rect x="390" y="440" width="40" height="12" fill="black"/>' + lead(430, 450, 12120, 30, 30)
    s += L(410, 470, 410, 560, dash=True)
    for i, lab in enumerate(['L', '2L', '3L']):
        x = 410 + (i + 1) * 90; s += L(x, 455, x, 560, dash=True) + T(x, 580, lab, 12)
    s += arrow(410, 520, 680, 520) + T(545, 510, 'useful half-width about 3L', 12)
    s += '<path d="M410,300 Q470,320 500,345 Q560,375 680,385" />' + T(560, 300, 'temperature above the sink', 11)
    s += T(408, 680, 'L = sqrt(k t / h); past about 3L more width adds under 1 percent', 13)
    s += T(408, 700, '3L = 2.84605 mm (k 900, t 0.1 mm, h 1e5) to 108.166538 mm (k 1300, t 1 mm, h 1e3) (DERIVED, inputs ASSUMED)', 11)
    s += T(408, 718, 'grown crystals about 4 x 2 x 1 mm (PUBLISHED), so growth sets the size first', 11)
    return s
def fig4:
    s = R(360, 820, 100, 50, sw=2.4) + T(410, 850, 'seed') + lead(460, 845, 12110, 40, 10)
    s += L(410, 820, 410, 640, sw=6) + lead(410, 730, 12151, -60, 0)
    pts = []
    def branch(x, y, ang, ln, wdt, depth):
        if depth == 0: pts.append((x, y)); return ''
        out = ''
        for da in (-0.5, 0.5):
            a = ang + da; x2 = x + ln * math.sin(a); y2 = y - ln * math.cos(a)
            out += L(round(x, 1), round(y, 1), round(x2, 1), round(y2, 1), sw=wdt) + branch(x2, y2, a, ln * 0.7, wdt * 0.79, depth - 1)
        return out
    s += branch(410, 640, 0, 170, 4.8, 3)
    for i, (x, y) in enumerate(pts): s += R(x - 18, y - 30, 36, 24) + T(x, y - 13, str(i + 1), 11)
    s += lead(pts[0][0] - 18, pts[0][1] - 18, 12130, -30, 20)
    s += lead(260, 520, 12152, -50, 0)
    x, y = pts[5]; s += R(x - 22, y - 34, 44, 32, sw=3) + lead(x + 22, y - 18, 12153, 40, -20)
    s += T(408, 920, 'branch radii by Murray rule; one weighted branch sends a larger share to a chosen spot', 12)
    s += T(408, 938, 'resistance 0.320117 / 0.14048 / 0.037321 of straight channels; 2x / 4x / 8x branch gives 0.222222 / 0.363636 / 0.533333 of the flow (DERIVED)', 10)
    return s
def fig5:
    s = R(110, 160, 600, 600) + lead(710, 200, 12170, 30, -20) + T(410, 790, 'device with several hot spots, plan view', 12)
    k = 0
    for cx, cy in [(220, 280), (520, 300), (330, 520), (600, 600), (200, 660)]:
        s += R(cx - 40, cy - 25, 80, 50, sw=2.2) + R(cx + 50, cy - 20, 50, 40) + L(cx + 40, cy, cx + 50, cy)
        if k == 0: s += lead(cx - 40, cy, 12110, -20, -40) + lead(cx + 100, cy - 10, 12130, 30, -30)
        k += 1
    s += T(408, 860, 'larger areas use several seeds side by side, each with its own converter', 12)
    return s
figs = [dict(title='Seed assembly 12100, section', svg=fig1), dict(title='Seed shapes chosen by use', svg=fig2), dict(title='Useful spreading half-width', svg=fig3),
        dict(title='Tree-vein feed 12150, plan', svg=fig4), dict(title='Array of seeds on one device', svg=fig5),
        dict(title='Two versions', layout='grid', cols=2, boxes=[dict(t='Version A: works today', s='bought seed or stand-in, bought module'), dict(t="Version B: inventor's units", s='seeds at hot spots of the units'),
             dict(t='same seed assembly 12100', s='shape first, placement last'), dict(t='same converter and sink', s='12130, 12140')], links=[(0, 2), (1, 3)]),
        dict(title='Build chain, stages C0 to C4', **chain(['C0: copper or diamond stand-in and a bought module', 'C1: bought boron arsenide seed plate', 'C2: shaped seeds, arrays, tree-vein feed', 'C3: seeds in the package; hotter converters; shared store', "C4: seeds at hot spots of the units"], 12190, 12191))]
h = build_figs(figs, 'JX-PPA-056', P + '/src/figs'); pdf(h, P + '/PPA-056-drawings.pdf')
print('sheets', pages(P + '/PPA-056-drawings.pdf'), 'figs', len(figs))
