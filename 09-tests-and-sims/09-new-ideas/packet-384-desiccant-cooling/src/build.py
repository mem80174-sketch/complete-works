import sys, json, os, math
sys.path.insert(0, '/workspace/legal/09-new-ideas/released-four-dec10')
from build_common import *
P = '/workspace/legal/09-new-ideas/packet-384-desiccant-cooling'
D = 'JX-PPA-042'
def plate:
    s = '<rect x="250" y="200" width="60" height="560"/><rect x="310" y="200" width="40" height="560"/><rect x="350" y="200" width="60" height="560"/>'
    for y in range(230, 760, 60): s += arrow(160, y, 245, y)
    s += T(150, 190, 'supply air', 11, 'start') + lead(200, 230, 9813, -40, -30)
    s += '<line x1="312" y1="200" x2="312" y2="760" stroke-width="3"/>' + lead(312, 300, 9812, -80, -60)
    s += T(330, 480, 'plate', 10) + lead(330, 500, 9811, 120, 60)
    for y in range(260, 760, 80): s += arrow(380, y+40, 380, y)
    s += lead(400, 240, 9821, 60, -30) + T(470, 380, 'back cooling channel:', 11, 'start') + T(470, 396, 'water cooled by evaporation', 11, 'start')
    for y in range(230, 760, 60): s += arrow(420, y, 520, y-20)
    s += lead(520, 600, 9822, 60, 20) + T(600, 640, 'exhaust air stream', 11, 'start')
    s += '<rect x="250" y="780" width="160" height="30"/>' + T(330, 800, 'solution drain', 10)
    return s
def regen:
    return fig_blocks(dict(layout='grid', cols=2, boxes=[dict(t='recharge heat source',n=9860,s='9861-9865'),dict(t='regenerator',n=9850),dict(t='strong-solution tank',n=9840),dict(t='condenser and water tank',s='9870, 9871, 9872'),dict(t='contactor',n=9810),dict(t='weak-solution tank',n=9841),dict(t='controller and schedule',s='9880, 9882'),dict(t='pump and filter',s='9842, 9843')], links=[[0,2],[1,3],[2,4],[3,5],[4,6],[5,7]]))
def saltmap:
    s = '<line x1="120" y1="700" x2="720" y2="700"/><line x1="120" y1="700" x2="120" y2="200"/>' + T(420, 740, 'recharge heat temperature, C', 12) + T(110, 190, 'salt that can be recharged to saturation (scavenging air 30 C, 50 %)', 11, 'start')
    for t in range(30, 100, 10):
        x = 120 + (t-30)*600/60; s += f'<line x1="{x}" y1="700" x2="{x}" y2="708"/>' + T(x, 724, str(t), 10)
    for i,(name, tmin) in enumerate([('magnesium chloride', 38.05), ('lithium chloride', 59.35), ('lithium bromide', 76.25)]):
        y = 300 + i*130; x = 120 + (tmin-30)*600/60
        s += f'<line x1="{x:.1f}" y1="{y}" x2="720" y2="{y}" stroke-width="4"/>' + f'<line x1="{x:.1f}" y1="{y-12}" x2="{x:.1f}" y2="{y+12}"/>' + T(x, y-20, f'{name}: from {tmin} C', 11)
    s += lead(400, 640, 9880, 40, 20) + T(420, 670, 'controller picks the salt or blend by the heat source', 11)
    return s
def layers:
    s = ''; a = 60; h = a*math.sqrt(3)/2
    for row in range(5):
        for col in range(9):
            x = 150 + col*a/2; y = 220 + row*h
            up = (row + col) % 2 == 0
            pts = f'{x},{y+h} {x+a/2},{y} {x+a},{y+h}' if up else f'{x},{y} {x+a},{y} {x+a/2},{y+h}'
            s += f'<polygon points="{pts}" stroke-width="1.2"/>'
    s += lead(180, 230, 9892, -40, -30)
    for k in range(3):
        y = 680 + k*60; s += f'<rect x="150" y="{y}" width="520" height="30"/>'
        for x in range(170, 660, 70): s += f'<path d="M{x},{y+30} l10,14 l10,-14"/>'
    s += lead(670, 695, 9890, 40, -20) + lead(250, 740, 9891, -60, 20) + T(410, 880, 'layers press together; ribs lock each layer to the next', 11)
    return s
figs = [
 dict(title='The unit', layout='grid', cols=2, boxes=[dict(t='contactor',n=9810,s='salt liquid takes up water'),dict(t='cooler',n=9820,s='removes heat while it absorbs'),dict(t='evaporative stage',n=9830,s='direct 9831 or indirect 9832'),dict(t='tanks',s='strong 9840, weak 9841'),dict(t='regenerator',n=9850),dict(t='recharge heat source',n=9860),dict(t='condenser',n=9870),dict(t='controller',n=9880)], links=[[0,2],[1,0],[3,4],[5,4],[4,6]]),
 dict(title='Internally cooled contactor plate', svg=plate),
 dict(title='Recharge loop with stored strong solution', svg=regen),
 dict(title='Salt chosen by recharge heat temperature', svg=saltmap),
 dict(title='Contactor of interlocking layers', svg=layers),
 dict(title='Uses in the filed families', layout='grid', cols=2, boxes=[dict(t='data-center dry coolers',s='64/204,991'),dict(t='breathable evaporative skin',s='64/206,028'),dict(t='exhaust-lane hosts',s='JX-PPA-039'),dict(t='heat stores',s='64/206,028; 64/204,991'),dict(t='unit',n=9800)], links=[[0,4],[1,4],[2,4],[3,4]]),
 dict(title='Build chain stages from today to the most advanced version', boxes=[dict(t='B0: bought evaporative cooler + bought desiccant unit',n=9801),dict(t='B1: cooled contactor, two-tank overnight recharge',n=9802),dict(t='B2: waste-heat recharge, salt by temperature, water',n=9803),dict(t='B3: interlocking layer contactor, dew-point stage',n=9804),dict(t='B4: built into the filed families and lanes',n=9805)], notes=['each stage stays selectable as a buyer option']),
 dict(title='Making and assembly steps', boxes=[dict(t='mold or print plates or layers'),dict(t='stack or lock; fit headers and distributors'),dict(t='fit tanks, pump, filter, regenerator, condenser'),dict(t='join heat source and cooling water'),dict(t='fit sensors and controller; load salt'),dict(t='test with controller on and off')]),
]
h = build_figs(figs, D, P + '/src/figs')
pdf(h, P + '/PPA-384-drawings.pdf')
n = md_pdf(P + '/src/PPA-384-spec.md', P + '/PPA-384-specification.pdf', 'JX-PPA-042 specification')
s = open(P+'/src/PPA-384-spec.md').read
print('spec pages', n, 'sheets', pages(P + '/PPA-384-drawings.pdf'), 'abstract words', len(s.split('## 8. ABSTRACT')[1].split))
