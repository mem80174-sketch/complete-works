#!/usr/bin/env python3
# MYSTERIUM-VIS-001 (#385) drawings, Dec 11, 2026
import sys; sys.path.insert(0, '/workspace/legal/09-new-ideas/packet-385-ai-vision/src')
from gap_common import *
P = '/workspace/legal/09-new-ideas/packet-385-ai-vision'
def fig1():
    s = ''; ys = [140, 250, 360, 470, 640, 760]; x, w, h = 170, 360, 70
    s += B(x, ys[0], w, h, 'visual input', 12710)
    s += B(x, ys[1], w, h, 'change-detection stage', 12720)
    s += B(x, ys[2], w, h, 'frame-selection stage', 12730)
    s += R(x - 20, ys[3] - 20, w + 40, 130, dash=True) + lead(x + w + 20, ys[3] + 105, 12760, 30, 15)
    s += B(x, ys[3], w, h, 'perception model', 12740)
    s += B(x, ys[4], w, h, 'safeguard stage', 12770)
    s += B(x, ys[5], w, h, 'control layer', 12750)
    for a, b in zip(ys[:3], ys[1:4]): s += arrow(x + w / 2, a + h, x + w / 2, b)
    s += arrow(x + w / 2, ys[3] + h, x + w / 2, ys[4] - 0) + arrow(x + w / 2, ys[4] + h, x + w / 2, ys[5])
    s += L(x - 20, ys[5] + 35, 90, ys[5] + 35) + L(90, ys[5] + 35, 90, ys[3] + 45) + arrow(90, ys[3] + 45, x - 20, ys[3] + 45)
    s += L(x - 20, ys[3] + 85, 125, ys[3] + 85) + arrow(125, ys[3] + 85, 125, ys[5] + 15) + L(125, ys[5] + 15, x, ys[5] + 15) + T(135, ys[4] + 95, 'scene', 11, 'start') + T(135, ys[4] + 109, 'representation', 11, 'start')
    s += T(80, ys[4] + 30, 'request', 11, 'end') + lead(90, ys[4] + 50, 12761, -30, 30)
    s += T(408, 900, 'plug-in form: the control layer calls the perception module when it needs to see', 12)
    return s
def fig2():
    s = R(110, 130, 600, 800, sw=2.2) + T(410, 158, 'control layer 12750 (built-in form, system 12701)', 13)
    ys = [190, 300, 410, 520, 630, 760]; x, w, h = 200, 360, 70
    labels = [('visual input', 12710), ('change-detection stage', 12720), ('frame-selection stage', 12730), ('perception model', 12740), ('safeguard stage', 12770), ('reasoning and action part', 12752)]
    for (t, n), y in zip(labels, ys): s += R(x, y, w, h) + T(x + w / 2, y + h / 2 + 4, t) + T(x + w + 8, y + h / 2 + 4, str(n), 13, 'start')
    for a, b in zip(ys, ys[1:]): s += arrow(x + w / 2, a + h, x + w / 2, b)
    s += R(150, 520, 30, 310, dash=True) + T(165, 860, '12751', 13) + T(165, 878, 'shared memory', 11)
    s += L(180, 555, x, 555, dash=True) + L(180, 795, x, 795, dash=True)
    s += T(410, 960, 'the safeguard stage sits inside the control layer processing path, ahead of reasoning and action', 12)
    return s
def fig3():
    s = B(90, 160, 220, 70, 'incoming frames') + B(500, 160, 220, 70, 'retained reference', None) + lead(720, 195, 12721, 30, -20)
    s += B(270, 310, 280, 80, 'change-detection stage', 12720)
    s += arrow(200, 230, 330, 310) + arrow(610, 230, 490, 310)
    s += arrow(410, 390, 410, 500) + lead(410, 445, 12722, 40, 0) + T(400, 450, 'change measure', 11, 'end')
    s += B(270, 500, 280, 80, 'frame-selection stage', 12730)
    s += B(40, 380, 180, 60, 'refresh timer', None) + lead(130, 440, 12731, 20, 30) + arrow(220, 420, 270, 520)
    s += B(600, 380, 180, 60, 'criterion from', None, 'control layer') + lead(690, 440, 12732, 30, 30) + arrow(600, 420, 550, 520)
    s += arrow(330, 580, 200, 700) + arrow(490, 580, 620, 700)
    s += B(60, 700, 290, 80, 'below criterion:', None, 'hold scene representation') + B(470, 700, 290, 80, 'meets criterion: forward', None, 'changed frames or regions')
    s += T(408, 860, 'unchanged regions are carried forward from the held representation', 12)
    return s
def fig4():
    s = B(250, 130, 320, 70, 'perception model', 12740)
    xs = [40, 230, 420, 610]; names = [('privacy by design', 12771), ('no military use', 12772), ('deepfake safeguards', 12773), ('limited surveillance', 12774)]
    for x, (t, n) in zip(xs, names):
        s += R(x, 330, 170, 90) + T(x + 85, 370, t, 12) + T(x + 85, 395, str(n), 13)
        s += arrow(410, 200, x + 85, 330) + arrow(x + 85, 420, 410, 520)
    s += '<path d="M350,520 L410,520 A60,45 0 0 1 410,610 L350,610 Z"/>' + T(400, 570, 'AND', 13) + lead(470, 565, 12775, 40, -10) + T(514, 580, 'all active', 11, 'start')
    s += L(410, 610, 410, 680) + R(340, 680, 140, 60) + T(410, 715, 'gate') + lead(480, 710, 12776, 34, -14)
    s += arrow(410, 740, 410, 820) + B(250, 820, 320, 70, 'control layer', 12750)
    s += T(408, 950, 'output is withheld unless all four safeguards are active', 12)
    return s
def fig5():
    s = ''; x, w, h = 250, 320, 52
    s += B(x, 120, w, h, 'S1 receive visual input') + arrow(410, 172, 410, 200)
    s += B(x, 200, w, h, 'S2 compute change measure') + arrow(410, 252, 410, 280)
    s += DIA(410, 330, 260, 100, 'below criterion?') + T(560, 325, 'yes', 12, 'start')
    s += L(540, 330, 680, 330) + arrow(680, 330, 680, 400) + B(600, 400, 180, h, 'S3 hold') + L(690, 400, 690, 146) if False else ''
    s += L(540, 330, 690, 330) + B(600, 380, 180, h, 'S3 hold') + arrow(690, 330, 690, 380) + L(690, 432, 690, 460) + L(690, 460, 760, 460) + L(760, 460, 760, 146) + arrow(760, 146, 570, 146)
    s += T(420, 400, 'no', 12, 'start') + arrow(410, 380, 410, 420)
    ys = [420, 500, 580, 660, 740]; tx = ['S4 select changed frames or regions', 'S5 apply four safeguards', 'S6 update scene representation', 'S7 provide to control layer', 'S8 control layer acts']
    for y, t in zip(ys, tx): s += B(150, y, 520, h, t)
    for a, b in zip(ys, ys[1:]): s += arrow(410, a + h, 410, b)
    s += L(150, 766, 90, 766) + L(90, 766, 90, 146) + arrow(90, 146, 250, 146)
    s += T(408, 880, 'the process repeats; S5 and S6 may be ordered either way', 12)
    return s
def fig6():
    s = R(60, 140, 420, 700, dash=True) + T(270, 170, 'under the user control', 13)
    s += B(110, 220, 300, 80, 'user device', 12780) + B(110, 380, 300, 80, 'local computer', 12781) + B(110, 560, 300, 90, 'safeguard stage', None, 'redact before anything leaves') + lead(160, 650, 12770, -20, 40)
    s += arrow(260, 300, 260, 380) + arrow(260, 460, 260, 560)
    s += B(560, 560, 200, 90, 'remote', None, 'computing resources') + lead(660, 650, 12782, 20, 40)
    s += arrow(410, 605, 560, 605) + T(485, 590, 'redacted selected', 11) + T(485, 625, 'frames only', 11) + lead(485, 640, 12783, 30, 50)
    s += T(408, 930, 'stages may run on the device, on a local computer, remotely after local safeguards, or split', 12)
    return s
figs = [dict(title='Plug-in system 12700', svg=fig1()), dict(title='Built-in system 12701', svg=fig2()), dict(title='Change detection and frame selection', svg=fig3()),
        dict(title='Safeguard stage 12770', svg=fig4()), dict(title='Method, steps S1 to S8', svg=fig5()), dict(title='Deployment options', svg=fig6()),
        dict(title='Build chain, stages C0 to C4', **chain(['C0: plug-in on an ordinary computer; whole-frame difference', 'C1: per-region selection; criterion set per task', 'C2: model on the user device with an accelerator', 'C3: built-in form; shared memory; audio safeguards', "C4: on the units (Version B)"], 12790, 12791))]
h = build_figs(figs, 'MYSTERIUM-VIS-001', P + '/src/figs'); pdf(h, P + '/PPA-385-drawings.pdf')
print('sheets', pages(P + '/PPA-385-drawings.pdf'), 'figs', len(figs))
