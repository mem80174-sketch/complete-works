import sys, json, os, math
sys.path.insert(0, '/workspace/legal/09-new-ideas/released-four-dec10')
from build_common import *
P = '/workspace/legal/09-new-ideas/packet-383-hybrid-store'
D = 'JX-PPA-041'
s = open(P+'/src/PPA-383-spec.md').read.replace('as described in application JX-PPA-039 filed on or near the same day', 'as described in provisional application with docket JX-PPA-039')
open(P+'/src/PPA-383-spec.md','w').write(s)
R = json.load(open('/workspace/legal/09-new-ideas/released-four-dec10/RUNS-RESULTS.json'))
def wave:
    s = '<line x1="100" y1="300" x2="720" y2="300"/>' + T(410, 325, 'time', 11)
    pts = []; x = 100
    for k in range(5):
        pts += [(x,260),(x+80,260),(x+80,160),(x+100,160),(x+100,260)]; x += 120
    s += '<polyline points="' + ' '.join(f'{a},{b}' for a,b in pts) + '"/>' + T(90, 165, 'load', 11, 'end') + lead(180, 160, 9751, 30, -30)
    s += '<line x1="100" y1="470" x2="720" y2="470"/><line x1="100" y1="420" x2="700" y2="420" stroke-width="2.4"/>' + T(410, 495, 'high-energy store: nearly flat at the average', 11) + lead(700, 420, 9771, 20, -20)
    pts = []; x = 100
    for k in range(5):
        pts += [(x,640),(x+80,640),(x+80,560),(x+100,560),(x+100,660),(x+115,660),(x+115,640)]; x += 120
    s += '<line x1="100" y1="640" x2="720" y2="640" stroke-width="0.6" stroke-dasharray="3,3"/><polyline points="' + ' '.join(f'{a},{b}' for a,b in pts) + '"/>'
    s += T(410, 700, 'fast store: carries the pulses, refilled between them', 11) + lead(180, 560, 9772, 30, -30) + lead(215, 660, 9773, 30, 30)
    return s
def modemap:
    rs = [1,2,3,5,10,20,50,100]; ts = [0.1,1,10,60,600]
    rows = {(r['peak_to_avg'], r['pulse_s']): r['lightest'] for r in R['#383']['results']['mid']['rows']}
    s = ''; x0, y0, cw, ch = 200, 200, 60, 70
    for j,t in enumerate(ts):
        s += T(x0-20, y0+j*ch+40, f'{t} s', 11, 'end')
        for i,r in enumerate(rs):
            v = rows[(r,t)]; lab = {'battery':'B','hybrid':'P','capacitor':'F'}[v]
            s += f'<rect x="{x0+i*cw}" y="{y0+j*ch}" width="{cw}" height="{ch}" stroke-width="0.8"/>' + T(x0+i*cw+cw/2, y0+j*ch+40, lab, 14)
    for i,r in enumerate(rs): s += T(x0+i*cw+cw/2, y0+5*ch+25, str(r), 11)
    s += T(x0+4*cw, y0+5*ch+50, 'peak-to-average ratio', 12) + T(x0-60, y0-20, 'pulse length', 12, 'start')
    s += T(408, 720, 'B = battery-only mode 9781, P = pair mode 9782, F = fast-store-led mode 9783 (mid case)', 11)
    s += lead(x0+8*cw, y0+100, 9744, 30, -20)
    return s
def hexlayer:
    s = ''; r = 34; dx = r*math.sqrt(3); k = 0
    for row in range(6):
        for col in range(7):
            cx = 160 + col*dx + (dx/2 if row%2 else 0); cy = 220 + row*r*1.5
            pts = ' '.join(f'{cx+r*math.cos(math.radians(30+60*i)):.1f},{cy+r*math.sin(math.radians(30+60*i)):.1f}' for i in range(6))
            s += f'<polygon points="{pts}" stroke-width="1"/>'
            bat = (row + col) % 2 == 0
            s += f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="22"/>' + (T(cx, cy+5, 'B', 12) if bat else T(cx, cy+5, 'C', 12))
    s += lead(160, 220, 9711, -40, -40) + lead(160+dx, 220, 9721, 0, -60) + lead(160+6*dx+dx/2, 220+r*1.5, 9765, 40, -20)
    for x in (200, 330, 460, 590):
        s += f'<path d="M{x},760 l0,-20 l12,-8 l12,8 l0,20" />'
    s += '<rect x="150" y="760" width="520" height="24"/>' + lead(590, 740, 9766, 50, -20) + T(410, 810, 'layer edge: interlocking tabs lock the next layer', 11)
    s += T(408, 860, 'B = battery cell, C = capacitor cell; walls carry coolant channels 9761', 11)
    return s
figs = [
 dict(title='The hybrid store', layout='grid', cols=2, boxes=[dict(t='high-energy store',n=9710,s='battery or split cell'),dict(t='fast store',n=9720,s='capacitor'),dict(t='converter',n=9730),dict(t='controller',n=9740,s='sensors 9741, 9742; timer 9743'),dict(t='DC bus',n=9750),dict(t='mode selector',n=9744),dict(t='load',n=9751),dict(t='charger or source',n=9752)], links=[[0,2],[1,3],[2,4],[3,5],[4,6],[5,7]]),
 dict(title='Power split for a pulsed load', svg=wave),
 dict(title='Mode map from the run', svg=modemap),
 dict(title='Connection options (all selectable)', boxes=[dict(t='passive parallel',n=9791,s='both stores on the bus'),dict(t='one converter on the fast store',n=9792),dict(t='two converters',n=9793,s='9731 and 9732')], chain=False),
 dict(title='Split cell plus fast store', layout='grid', cols=2, boxes=[dict(t='host exhaust jacket',n=9713),dict(t='fast store',n=9720),dict(t='sealed split cell stack',n=9712,s='sized to the average'),dict(t='converter',n=9731),dict(t='DC bus',n=9750),dict(t='load',n=9751)], links=[[0,2],[1,3],[2,4],[3,5]]),
 dict(title='Interlocking hexagonal layer with alternating cells', svg=hexlayer),
 dict(title='Uses in the filed families', layout='grid', cols=2, boxes=[dict(t='short-range assignment',s='64/209,179; 64/209,236'),dict(t='hydro power store for lights',s='64/209,246'),dict(t='rack local store and pocket buffer',s='64/206,028; 64/204,991'),dict(t='exhaust-heat hosts',s='JX-PPA-039'),dict(t='hybrid store',n=9700)], links=[[0,4],[1,4],[2,4],[3,4]]),
 dict(title='Build chain stages from today to the most advanced version', boxes=[dict(t='B0: bought pack + bought capacitor module, passive',n=9701),dict(t='B1: one converter on the capacitor',n=9702),dict(t='B2: mode selector, two converters',n=9703),dict(t='B3: alternating cells in interlocking hex layers',n=9704),dict(t='B4: split cell high-energy side in the families',n=9705)], notes=['each stage stays selectable as a buyer option']),
 dict(title='Making and assembly steps', boxes=[dict(t='choose cells; size the fast store'),dict(t='mold or print hex layer frames with tabs'),dict(t='seat cells alternately; bus bars'),dict(t='press layers until tabs lock'),dict(t='fit sensors, converters, controller'),dict(t='test with selector on and off')]),
]
h = build_figs(figs, D, P + '/src/figs')
pdf(h, P + '/PPA-383-drawings.pdf')
n = md_pdf(P + '/src/PPA-383-spec.md', P + '/PPA-383-specification.pdf', 'JX-PPA-041 specification')
print('spec pages', n, 'sheets', pages(P + '/PPA-383-drawings.pdf'), 'abstract words', len(s.split('## 8. ABSTRACT')[1].split))
