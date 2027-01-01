import sys, json, os, math, re
sys.path.insert(0, '/workspace/legal/09-new-ideas/released-four-dec10')
from build_common import *
P = '/workspace/legal/09-new-ideas/packet-382-interlocking-layers'
D = 'JX-PPA-043'
s = open(P+'/src/PPA-382-spec.md').read
for i in range(1,6): s = s.replace(f'990{i}-B', f'996{i}')
s = s.replace('- 9961 to 9965: build chain stages B0-B4', '- 9961-9965: build chain stages B0-B4')
open(P+'/src/PPA-382-spec.md','w').write(s)
def lam(n, cx, cy, R, sp=22, w=1.2):
    out = f'<circle cx="{cx}" cy="{cy}" r="{R}" stroke-width="0.8"/>'
    for k in range(n):
        a = math.pi*k/n; ux, uy = math.cos(a), math.sin(a); nx, ny = -uy, ux
        m = int(R/sp)
        for j in range(-m, m+1):
            d = j*sp; half = math.sqrt(max(R*R-d*d, 0))
            x1, y1 = cx+nx*d-ux*half, cy+ny*d-uy*half; x2, y2 = cx+nx*d+ux*half, cy+ny*d+uy*half
            out += f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke-width="{w}"/>'
    return out
def face:
    s = lam(3, 410, 480, 280, 30, 2.2)
    s += lead(410+200, 480-150, 9911, 60, -40) + lead(300, 700, 9912, -60, 40) + lead(600, 620, 9913, 60, 40) + lead(130, 480, 9902, -40, 0) + lead(410, 200, 9900, 40, -50)
    s += T(408, 820, 'three orientation sets at 60 degrees; lamellae 9910 raised from the face', 11)
    return s
def section:
    s = '<rect x="120" y="300" width="580" height="80"/>' + T(410, 345, 'first layer body', 11) + lead(700, 340, 9901)
    for x in range(140, 700, 60): s += f'<polygon points="{x},380 {x+10},420 {x+30},420 {x+40},380"/>'
    s += lead(180, 420, 9910, -40, 40) + lead(170, 405, 9915, -60, -10)
    s += '<path d="M120,440 ' + ' '.join(f'L{x},440 L{x+4},430 L{x+10},470 L{x+30},470 L{x+36},430 L{x+40},440' for x in range(140, 700, 60)) + ' L700,440 L700,520 L120,520 Z"/>' + T(410, 500, 'second layer body', 11)
    s += lead(700, 480, 9920) + lead(390, 470, 9921, 60, 40) + lead(384, 432, 9923, 40, -60)
    s += arrow(410, 600, 410, 530) + T(410, 625, 'press together: tapers seat in the grooves', 11)
    for x in range(140, 700, 60): s += f'<polygon points="{x},520 {x+10},560 {x+30},560 {x+40},520" stroke-width="1"/>'
    s += lead(640, 560, 9922, 50, 30)
    return s
def sets:
    s = ''
    for i,(n,v) in enumerate([(1,'0'),(2,'0.7071'),(3,'0.866'),(4,'0.9239')]):
        cx = 220 + (i%2)*380; cy = 300 + (i//2)*380
        s += lam(n, cx, cy, 130, 26, 1.2) + T(cx, cy+165, f'{n} set(s): worst / best sliding resistance {v}', 11)
    return s
def cells:
    s = ''; r = 40; dx = r*math.sqrt(3)
    labels = ['W','B','C','S','K']
    for row in range(5):
        for col in range(6):
            cx = 180 + col*dx + (dx/2 if row%2 else 0); cy = 250 + row*r*1.5
            pts = ' '.join(f'{cx+r*math.cos(math.radians(30+60*i)):.1f},{cy+r*math.sin(math.radians(30+60*i)):.1f}' for i in range(6))
            s += f'<polygon points="{pts}"/>' + T(cx, cy+5, labels[(row*6+col) % 5], 12)
    s += lead(180, 250, 9932, -40, -50) + lead(180+5*dx, 250, 9933, 40, -50) + lead(180+5*dx+dx/2, 250+r*6, 9930, 40, 30)
    s += T(408, 720, 'W = water or ballast 9941, B = battery cell and C = capacitor cell 9942,', 11) + T(408, 738, 'S = salt liquid 9943, K = coolant 9944; fill 9940; lids 9934 not shown', 11)
    return s

def grain_plates:
    import math
    cx, cy, R = 410, 450, 270
    pts = ' '.join(f'{cx+R*math.cos(math.radians(60*i+30)):.1f},{cy+R*math.sin(math.radians(60*i+30)):.1f}' for i in range(6))
    s = f'<defs><clipPath id="g"><polygon points="{pts}"/></clipPath></defs><polygon points="{pts}" stroke-width="2.2"/>'
    s += '<g clip-path="url(#g)">'
    for ang, sp, w, dash in [(0, 52, 4.0, '120 26'), (60, 46, 3.0, '90 22'), (120, 40, 2.0, '70 30')]:
        a = math.radians(ang); ux, uy = math.cos(a), math.sin(a); nx, ny = -uy, ux
        for j in range(-14, 15):
            d = j*sp; off = (j*37) % 100
            x1, y1 = cx+nx*d-ux*400, cy+ny*d-uy*400; x2, y2 = cx+nx*d+ux*400, cy+ny*d+uy*400
            s += f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke-width="{w}" stroke-dasharray="{dash}" stroke-dashoffset="{off}"/>'
    s += '</g>'
    s += lead(cx+R*math.cos(math.radians(30)), cy+R*math.sin(math.radians(30)), 9971, 60, 30)
    s += lead(cx-52*2-60, cy-5, 9973, -170, -40) + lead(cx+120, cy+52*0+30, 9974, 150, 90) + lead(cx-100, cy+60, 9975, -150, 100)
    s += lead(cx+10, cy-130, 9972, 150, -90) + lead(cx+26, cy-52, 9976, 170, -40)
    s += T(408, 790, 'plates 9972 of a first phase in a matrix 9976 of a second phase, in three crossing sets 9973, 9974, 9975 (a fourth set 9979 where used)', 11)
    s += T(408, 808, 'inside one parent grain 9971 of the alloy body 9970', 11)
    s += '<line x1="300" y1="900" x2="520" y2="900" stroke-width="4"/><line x1="300" y1="950" x2="520" y2="950" stroke-width="4"/>' + arrow(410, 905, 410, 945) + arrow(410, 945, 410, 905) + T(560, 928, 'plate spacing 9977, read on an etched section', 11, 'start')
    return s
def route_chart:
    s = '<line x1="130" y1="880" x2="130" y2="190"/><line x1="130" y1="880" x2="720" y2="880"/>' + T(130, 178, 'temperature', 11) + T(690, 905, 'time', 11)
    s += '<path d="M130,860 L250,300 L420,300" stroke-width="2"/>' + T(190, 590, 'heating 9980', 11, 'end') + T(335, 285, 'hold 9981 at parent-phase temperature', 11)
    s += '<path d="M420,300 C520,330 600,520 700,640" stroke-width="2"/>' + '<path d="M420,300 C470,380 520,600 560,860" stroke-width="2"/>' + '<path d="M420,300 L430,860" stroke-width="1.2" stroke-dasharray="6 5"/>'
    s += lead(690, 630, 9982, 10, -40) + T(580, 560, 'controlled cooling:', 11) + T(580, 576, 'plates grow', 11)
    s += lead(540, 800, 9982, 40, 30) + T(520, 840, 'faster: finer plates', 11, 'end')
    s += lead(433, 720, 9984, -40, 40) + T(290, 700, 'too fast: martensite, not used', 11, 'start')
    s += '<path d="M700,640 L720,640" stroke-width="2"/>' + lead(715, 640, 9983, 0, 60) + T(715, 725, 'optional age or anneal', 11)
    notes = ['PUBLIC, Ti-6Al-4V, S9: about 100, 10 and 0.1 degrees C per second = martensite, basket-weave, parallel plate', 'PUBLIC, Ti-6Al-4V, S8: above 410 degrees C per second fully martensitic; 410 to 20 massive; Widmanstatten with decreasing rate (525 to 1.5 tested)', 'PUBLIC, iron-nickel, S1: plates form at 450 to 700 degrees C, about 100 to 10,000 degrees C per million years']
    return s, notes
def combined:
    import math
    s = '<defs><clipPath id="b1"><rect x="120" y="300" width="580" height="80"/></clipPath><clipPath id="b2"><rect x="120" y="440" width="580" height="80"/></clipPath></defs>'
    s += '<rect x="120" y="300" width="580" height="80"/>' + '<g clip-path="url(#b1)">'
    for ang in (0, 60, 120):
        a = math.radians(ang); ux, uy = math.cos(a), math.sin(a); nx, ny = -uy, ux
        for j in range(-30, 31):
            d = j*14; s += f'<line x1="{410+nx*d-ux*400:.1f}" y1="{340+ny*d-uy*400:.1f}" x2="{410+nx*d+ux*400:.1f}" y2="{340+ny*d+uy*400:.1f}" stroke-width="0.7"/>'
    s += '</g>' + lead(700, 340, 9986, 40, -30) + lead(130, 300, 9985, -60, -40)
    for x in range(140, 700, 60):
        s += f'<polygon points="{x},380 {x+10},420 {x+30},420 {x+40},380"/>'
        s += f'<line x1="{x+8}" y1="388" x2="{x+32}" y2="412" stroke-width="0.6"/><line x1="{x+32}" y1="388" x2="{x+8}" y2="412" stroke-width="0.6"/>'
    s += lead(180, 412, 9987, -50, 60)
    s += '<path d="M120,440 ' + ' '.join(f'L{x},440 L{x+4},430 L{x+10},470 L{x+30},470 L{x+36},430 L{x+40},440' for x in range(140, 700, 60)) + ' L700,440 L700,520 L120,520 Z"/>'
    s += lead(700, 480, 9920, 40, 0)
    s += arrow(410, 600, 410, 535) + T(410, 625, 'press together: lamellae 9910 seat in grooves 9921', 11)
    s += '<line x1="300" y1="300" x2="300" y2="420" stroke-width="0.8" stroke-dasharray="5 4"/>' + lead(300, 300, 9988, 40, -45)
    s += T(408, 700, 'plates 9986 in the body and finer plates 9987 in the lamellae (zones 9988): the pattern repeats', 11) + T(408, 718, 'at the scale of plates and at the scale of lamellae and grooves', 11)
    return s

rc, rcn = route_chart
figs = [
 dict(title='Layer face with lamellae in three orientation sets', svg=face),
 dict(title='Section of two layers locked together', svg=section),
 dict(title='One, two, three and four orientation sets', svg=sets),
 dict(title='Layer with cells holding functional fill', svg=cells),
 dict(title='Uses', layout='grid', cols=2, boxes=[dict(t='frames',s='no fasteners between layers'),dict(t='engine and machine housings'),dict(t='hull flood compartments'),dict(t='energy stores',s='64/206,028; JX-PPA-041'),dict(t='cooling contactors',s='JX-PPA-042'),dict(t='stack of layers in an edge frame',n=9950)], links=[[0,2],[2,4],[1,3],[3,5]]),
 dict(title='Build chain stages from today to the most advanced version', boxes=[dict(t='B0: bought honeycomb + standard tongue-and-groove',n=9961),dict(t='B1: three-set 60 degree lamella faces, pressed',n=9962),dict(t='B2: printed four-set patterns, mixed materials',n=9963),dict(t='B3: layers with cells holding fill',n=9964),dict(t='B4: built into the families',n=9965)], notes=['each stage stays selectable as a buyer option']),
 dict(title='Making and assembly steps', boxes=[dict(t='pick sets, angles, lamella size and taper'),dict(t='make lamella face and mating grooves'),dict(t='make cells; fit fill, lids, ports'),dict(t='align and press layers; fit edge frame'),dict(t='test sliding in 12 directions, stiffness, leaks')]),
 dict(title='Plates in three orientation sets inside a parent grain', svg=grain_plates),
 dict(title='Heating, hold and cooling routes for the plate microstructure', svg=rc, notes=rcn),
 dict(title='Two layers that carry the plate microstructure and also interlock', svg=combined),
 dict(title='Build chain stages for the material and combined versions', boxes=[dict(t='M0: bought alloy plate, furnace cycle, plain grooved layers',n=9990),dict(t='M1: three or four set lamella faces on heat-treated plate',n=9991),dict(t='M2: additive layers, preheat and scan strategy, no furnace',n=9992),dict(t='M3: patterned zones and layers with cells holding fill',n=9993),dict(t='M4: made by the work units of 64/209,179',n=9994)], notes=['each stage stays selectable as a buyer option']),
]
h = build_figs(figs, D, P + '/src/figs')
pdf(h, P + '/PPA-382-drawings.pdf')
n = md_pdf(P + '/src/PPA-382-spec.md', P + '/PPA-382-specification.pdf', 'JX-PPA-043 specification')
print('spec pages', n, 'sheets', pages(P + '/PPA-382-drawings.pdf'), 'abstract words', len(s.split('## 8. ABSTRACT')[1].split))
