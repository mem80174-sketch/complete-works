#!/usr/bin/env python3
# JX-PPA-057 drawings, Dec 11, 2026
import sys; sys.path.insert(0, '/workspace/legal/09-new-ideas/packet-057-earth-detector-network/src')
from gap_common import *
P = '/workspace/legal/09-new-ideas/packet-057-earth-detector-network'
def fig1():
    s = R(90, 130, 640, 760, dash=True) + lead(730, 160, 12200, 30, -20)
    s += B(150, 180, 230, 70, 'catcher', 12210) + B(450, 180, 210, 70, 'latch switch', 12211)
    s += L(380, 215, 450, 215)
    s += B(150, 330, 230, 70, 'store', 12220) + arrow(265, 250, 265, 330)
    s += R(150, 480, 510, 220) + T(405, 505, 'sensor set') + lead(660, 500, 12230, 34, -14)
    labels = [('seismometer', 12231), ('pressure', 12232), ('magnetometer', 12233), ('tilt / strain', 12234), ('tree electrodes', 12235)]
    for i, (t, n) in enumerate(labels):
        x = 170 + (i % 3) * 165; y = 530 + (i // 3) * 80
        s += R(x, y, 145, 55) + T(x + 72, y + 25, t, 11) + T(x + 72, y + 43, str(n), 11)
    s += arrow(265, 400, 265, 480)
    s += B(450, 330, 210, 70, 'counter-pulse unit', 12236) + arrow(555, 400, 555, 480)
    s += B(250, 770, 300, 70, 'link', 12240) + arrow(405, 700, 405, 770)
    return s
def beam(x, y, up):
    c = y - 40 if up else y + 40
    return f'<path d="M{x},{y} Q{x+150},{c} {x+300},{y}" stroke-width="2.4"/>' + f'<circle cx="{x+150}" cy="{(y+c)/2}" r="14" fill="black"/>'
def fig2():
    s = T(408, 140, 'snap-through setting: two stable positions', 13)
    s += R(150, 200, 30, 120) + R(640, 200, 30, 120) + beam(180, 260, True) + f'<path d="M180,260 Q330,300 480,260" stroke-dasharray="6 4"/>'.replace('480,260', '630,260')
    s += lead(330, 240, 12210, 60, -40) + R(560, 330, 120, 40) + T(620, 355, 'latch', 11) + lead(680, 350, 12211, 30, 10) + L(620, 330, 640, 320)
    s += T(408, 470, 'linear setting: latch released, single position', 13)
    s += R(150, 530, 30, 120) + R(640, 530, 30, 120) + L(180, 590, 640, 590, sw=2.4) + '<circle cx="410" cy="590" r="14" fill="black"/>' + lead(330, 590, 12212, 40, -40)
    s += R(560, 660, 120, 40) + T(620, 685, 'latch open', 11)
    s += T(408, 800, 'off resonance the snap setting gathers 1.4629 / 2.3607 / 2.4709 times a linear catcher (MODELED)', 11)
    s += T(408, 818, 'at resonance the linear setting gathers more, so the switch picks the setting per band', 11)
    return s
def fig3():
    gy = 300; s = L(40, gy, 560, gy, sw=2) + T(60, gy - 10, 'ground', 11, 'start')
    s += '<path d="M560,300 L600,380 L780,380" stroke-width="2"/>' + T(700, 250, 'sea', 12) + L(560, 300, 780, 300, dash=True)
    s += R(120, 430, 200, 120) + T(220, 495, 'buried hall') + lead(320, 520, 12280, 40, 20)
    for x, y in [(160, 470), (260, 470)]: s += f'<circle cx="{x}" cy="{y}" r="10" fill="black"/>'
    s += lead(160, 470, 12250, -60, 40)
    s += L(420, gy, 420, 620) + L(440, gy, 440, 620) + f'<circle cx="430" cy="600" r="10" fill="black"/>' + T(450, 640, 'well', 11, 'start')
    s += f'<circle cx="350" cy="{gy-12}" r="10" fill="black"/>' + lead(350, gy - 12, 12251, -20, -60)
    s += f'<circle cx="700" cy="370" r="10" fill="black"/>' + lead(700, 370, 12252, 30, 40)
    s += L(500, gy, 500, 200, sw=3) + '<circle cx="500" cy="180" r="35"/>' + L(500, gy, 470, 340) + L(500, gy, 530, 345) + f'<circle cx="500" cy="270" r="8" fill="black"/>' + lead(500, 270, 12253, 40, -60)
    s += B(120, 740, 280, 70, 'hub: timing and location', 12260)
    for x, y in [(220, 550), (430, 620), (350, 288), (700, 380), (500, 278)]: s += L(x, y, 260, 740, dash=True)
    s += T(408, 900, 'inner nodes in halls and wells; outer nodes at the surface, on the sea floor and on trees', 12)
    return s
def fig4():
    s = B(280, 140, 260, 70, 'catcher output') + arrow(410, 210, 410, 290)
    s += B(280, 290, 260, 70, 'surge detector', 12271) + arrow(410, 360, 410, 440)
    s += B(280, 440, 260, 70, 'counter-pulse unit', 12236)
    s += arrow(340, 510, 200, 620) + arrow(480, 510, 620, 620)
    s += B(80, 620, 240, 70, 'reuse loop', 12270) + B(500, 620, 240, 70, 'hold in store', 12220)
    s += T(408, 800, 'share returned or held 0.7 / 0.85 / 0.95 (DERIVED, converter efficiency ASSUMED)', 12)
    s += T(408, 818, 'the same path cancels 50 / 90 / 99 percent of a noise band, leaving 0.707107 / 0.316228 / 0.1 rms', 12)
    return s
def fig5():
    s = L(140, 700, 700, 700, sw=1.6) + L(140, 700, 140, 220, sw=1.6) + T(420, 750, 'stations reporting', 12) + T(100, 450, 'scatter', 12)
    pts = [(4, 1.0), (16, 0.5), (64, 0.25)]
    xy = [(140 + (math.log(n, 4) - 1) * 260 + 30, 700 - v * 420) for n, v in pts]
    for (n, v), (x, y) in zip(pts, xy): s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="black"/>' + T(x, 725, str(n), 12) + T(x + 14, y - 10, str(v), 12, 'start')
    s += '<path d="' + 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in xy) + '"/>'
    s += T(408, 820, 'scatter goes as 1/sqrt(N): 1.0 / 0.5 / 0.25 for 4 / 16 / 64 stations (DERIVED); 4 is the minimum for a 3-D fix', 11)
    return s
figs = [dict(title='Node 12200', svg=fig1()), dict(title='Catcher 12210 with latch switch 12211', svg=fig2()), dict(title='Inner, outer, sea-floor and tree nodes', svg=fig3()),
        dict(title='Counter-pulse and surge path', svg=fig4()), dict(title='Location scatter by station count', svg=fig5()),
        dict(title='Two versions', layout='grid', cols=2, boxes=[dict(t='Version A: works today', s='bought instruments and harvesters'), dict(t="Version B: inventor's units", s='work units place and service nodes'),
             dict(t='same node 12200', s='catcher, store, sensors, link'), dict(t='same hub 12260', s='timing and location')], links=[(0, 2), (1, 3)]),
        dict(title='Build chain, stages C0 to C4', **chain(['C0: bought nodes on mains or solar power', 'C1: leftover-vibration catchers with stores', 'C2: counter-pulse damping and surge to reuse', 'C3: inner and outer network, sea floor and trees', "C4: nodes placed by the work units"], 12290, 12291))]
h = build_figs(figs, 'JX-PPA-057', P + '/src/figs'); pdf(h, P + '/PPA-057-drawings.pdf')
print('sheets', pages(P + '/PPA-057-drawings.pdf'), 'figs', len(figs))
