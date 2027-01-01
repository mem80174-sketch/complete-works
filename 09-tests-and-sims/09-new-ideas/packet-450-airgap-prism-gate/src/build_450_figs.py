#!/usr/bin/env python3
# JX-PPA-063 (row 450) drawings, Dec 11, 2026
import sys; sys.path.insert(0, '/workspace/legal/09-new-ideas/packet-450-airgap-prism-gate/src')
from gap_common import *
P = '/workspace/legal/09-new-ideas/packet-450-airgap-prism-gate'
def fig1:
    s = R(250, 180, 480, 600, sw=5) + lead(730, 220, 12900, 30, -20) + lead(250, 700, 12950, -40, 30)
    s += B(440, 420, 220, 120, 'computing unit', 12910, 'no radio, no data cable')
    s += R(40, 450, 120, 60) + T(100, 485, 'emitter', 12) + lead(100, 510, 12930, 0, 50)
    s += arrow(160, 480, 250, 480) + R(245, 450, 15, 60, sw=1) + lead(252, 450, 12920, -20, -50)
    s += '<polygon points="280,505 340,455 340,505"/>' + lead(310, 505, 12921, -10, 50)
    s += R(355, 465, 30, 30) + lead(370, 465, 12922, 10, -50) + arrow(340, 480, 355, 480)
    s += '<polygon points="400,470 420,480 400,490" fill="black"/>' + L(385, 480, 400, 480) + lead(410, 490, 12923, 0, 60) + L(420, 480, 440, 480)
    s += R(560, 720, 120, 40) + T(620, 745, 'power filter', 11) + lead(680, 740, 12960, 30, 10) + L(620, 760, 620, 820)
    s += T(490, 860, 'light enters at 12920 and does not escape; no other path leaves the enclosure', 12)
    return s
def fig2:
    s = '<path d="M120,300 L520,300 L520,620 L120,620" stroke-width="2"/>' + T(320, 280, 'entry 12920 (section)', 12)
    s += '<path d="M150,330 L490,330 L490,590 L150,590" stroke-width="7" stroke-dasharray="3 3"/>' + lead(490, 450, 12940, 60, 0)
    s += arrow(40, 360, 200, 360) + T(40, 345, 'light in', 11, 'start')
    s += '<polygon points="200,400 260,340 260,400"/>' + lead(230, 400, 12921, -40, 50)
    s += arrow(260, 360, 420, 360) + L(420, 360, 440, 380) + L(440, 380, 440, 520) + arrow(440, 520, 300, 540)
    s += R(250, 520, 40, 40) + lead(270, 560, 12922, 0, 50)
    s += '<polygon points="200,530 230,540 200,550" fill="black"/>' + L(250, 540, 230, 540) + lead(205, 540, 12923, 40, -70)
    s += '<path d="M430,360 Q470,440 430,530" stroke-dasharray="4 4"/>' + lead(460, 445, 12941, 80, 60)
    s += T(408, 760, 'C-shaped path; any light scattered back is absorbed by the lining at each bounce', 12)
    s += T(408, 778, 'three bounces at R 0.05 / 0.02 / 0.01 leave 0.000125 / 8e-06 / 1e-06 (DERIVED, R ASSUMED)', 11)
    return s
def fig3:
    s = R(80, 200, 280, 380, dash=True) + T(220, 230, 'outside', 13) + R(460, 200, 280, 380, dash=True) + T(600, 230, 'inside', 13)
    s += B(120, 300, 200, 80, 'emitter only', 12930) + B(120, 450, 200, 80, 'no detector facing', None, 'the entry')
    s += B(500, 300, 200, 80, 'detector only', 12923) + B(500, 450, 200, 80, 'no emitter facing', None, 'the entry')
    s += arrow(320, 340, 500, 340) + T(410, 325, 'light', 11) + L(500, 490, 320, 490, dash=True) + T(410, 480, 'no path', 11)
    s += T(408, 680, 'the rule holds in hardware, not in software', 13)
    return s
def fig4:
    s = R(360, 140, 60, 760, sw=2) + T(390, 930, 'wall 12950', 12) + lead(420, 180, 12950, 40, -20)
    s += R(340, 260, 100, 40) + L(250, 280, 340, 280, dash=True) + L(440, 280, 530, 280, dash=True) + T(390, 250, 'vent tube, length 3 to 5 diameters', 11) + lead(440, 300, 12961, 50, 30)
    s += T(390, 340, 'about 31.992966 dB per diameter below cutoff (DERIVED)', 11)
    s += R(440, 470, 120, 60) + T(500, 505, 'filter', 12) + L(250, 500, 360, 500) + L(560, 500, 640, 500) + lead(560, 470, 12960, 40, -30) + T(250, 490, 'power', 11, 'start')
    s += R(480, 680, 140, 80) + R(470, 670, 160, 100, dash=True) + T(550, 725, 'indicator', 11) + lead(630, 680, 12951, 30, -20) + T(550, 800, 'under a light-tight cover', 11)
    return s
def fig5:
    s = '<path d="M120,250 Q360,500 120,750" stroke-width="2.4"/>' + lead(150, 330, 12942, -60, -40)
    for y in (300, 420, 540, 660): s += arrow(40, y, 180, y if y < 500 else y) if False else L(40, y, 200, y, dash=True)
    s += arrow(200, 500, 330, 500) + '<polygon points="330,540 390,480 390,540"/>' + lead(360, 540, 12921, -20, 50)
    s += '<path d="M420,500 L470,500" stroke-width="7" stroke-dasharray="3 3"/>' + lead(445, 500, 12943, 0, -60)
    s += '<path d="M470,500 C520,380 640,420 620,500 C600,600 700,620 680,520 C660,450 560,560 520,520 Z"/>' + lead(640, 430, 12944, 50, -40)
    s += arrow(560, 560, 600, 680) + '<polygon points="590,690 610,700 590,710" fill="black"/>' + lead(600, 710, 12923, 30, 30)
    s += T(408, 820, 'parabolic gatherer, diode lining and deformed loop store that releases inward only (stage C3)', 12)
    return s
figs = [dict(title='Enclosure 12900 with one-way light entry, section', svg=fig1), dict(title='Light entry detail', svg=fig2), dict(title='One-way rule', svg=fig3),
        dict(title='Enclosure wall: vent, power, indicators', svg=fig4), dict(title='Parabolic gatherer and deformed loop store', svg=fig5),
        dict(title='Two versions', layout='grid', cols=2, boxes=[dict(t='Version A: works today', s='one-way fiber link, isolator, cabinet'), dict(t="Version B: inventor's parts", s='the reverse prism, gate, units'),
             dict(t='same enclosure 12900', s='light-tight, shielded'), dict(t='same one-way rule', s='emitter out, detector in')], links=[(0, 2), (1, 3)]),
        dict(title='Build chain, stages C0 to C4', **chain(['C0: radio-free computer, bought one-way fiber link', 'C1: prism, isolator, C-path, light trap, vent tubes', 'C2: reverse prism and gate of 64/210,233', 'C3: LightGate of JX-PPA-044 with loop store', "C4: the units inside"], 12990, 12991))]
h = build_figs(figs, 'JX-PPA-063', P + '/src/figs'); pdf(h, P + '/PPA-450-drawings.pdf')
print('sheets', pages(P + '/PPA-450-drawings.pdf'), 'figs', len(figs))
