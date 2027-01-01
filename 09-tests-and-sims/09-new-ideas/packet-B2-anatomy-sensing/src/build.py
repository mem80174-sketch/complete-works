import sys, math, re
sys.path.insert(0, '/workspace/legal/09-new-ideas/released-four-dec10')
from build_common import *
P = '/workspace/legal/09-new-ideas/packet-B2-anatomy-sensing'; D = 'JX-PPA-B2F7'
s = open(P+'/src/PPA-B2F7-spec.md').read
x = open('/workspace/legal/09-new-ideas/packet-382-interlocking-layers/src/PPA-382-spec.md').read
xref = x.split('## 1. CROSS-REFERENCE TO RELATED APPLICATIONS\n')[1].split('\n\nIn particular')[0].strip
s = s.replace('{{XREF}}', xref)
s = s.replace("Each element has a version from today's parts and one using the units.", "Each has a today version and an advanced version.")
open(P+'/src/PPA-B2F7-spec-built.md','w').write(s)
def lane:
    o = '<path d="M100,330 L400,330 L640,420 L720,420"/><path d="M100,630 L400,630 L640,540 L720,540"/>'
    o += T(250,480,'lane 10110 (flow)',12) + arrow(150,480,350,480) + T(560,470,'converging section 10112',11)
    o += '<path d="M410,336 L630,418 L630,404 L410,316 Z" stroke-width="1"/>'
    for i in range(9):
        xx = 420+i*24; o += f'<circle cx="{xx}" cy="{330+ (xx-400)*0.37 - 8:.1f}" r="3" fill="black"/>'
    o += lead(430,330,10114,-40,-60) + lead(520,350,10120,40,-80) + lead(600,395,10130,60,-60)
    o += '<rect x="300" y="760" width="220" height="60"/>' + T(410,795,'controller 10140',12) + '<line x1="520" y1="380" x2="520" y2="760" stroke-dasharray="5 4"/>'
    o += '<rect x="580" y="760" width="160" height="60"/>' + T(660,795,'lane actuator 10142',11) + arrow(520,790,580,790) + arrow(660,760,680,545)
    o += T(408,900,'slot width follows the lane taper: narrow end b1, wide end b2',11)
    return o
def strip_sec:
    o = '<rect x="150" y="300" width="520" height="40"/>' + T(410,325,'lane wall',11)
    o += '<rect x="300" y="340" width="220" height="10" stroke-width="1"/>' + lead(520,345,10116,50,10)
    o += '<path d="M300,350 Q410,400 520,350" stroke-width="2.2"/>' + lead(410,375,10120,90,60)
    o += '<rect x="280" y="340" width="20" height="120"/><rect x="520" y="340" width="20" height="120"/>' + lead(290,460,10122,-60,40)
    o += '<rect x="300" y="420" width="220" height="80" stroke-dasharray="6 4"/>' + lead(410,500,10124,80,40) + T(410,470,'damping fill 10126 (option)',10)
    for xx in range(320,520,40): o += f'<rect x="{xx}" y="378" width="18" height="6" fill="black"/>'
    o += lead(338,384,10130,-90,90) + T(410,270,'medium in lane 10110 above; pressure passes through seal 10116',11)
    return o
def placemap:
    o = '<line x1="140" y1="800" x2="700" y2="800"/><line x1="140" y1="800" x2="140" y2="250"/>' + T(420,840,'position along strip (narrow end to wide end)',11) + T(120,240,'frequency (log)',11,'start')
    o += '<path d="M150,280 C300,420 480,620 690,780" stroke-width="2"/>'
    o += T(420,880,'MODELED: 25 um PVDF strip, 1 to 16 mm, in water: 7600.2992 Hz to 7.6488 Hz',11)
    o += T(420,900,'DERIVED: Greenwood human map 20677.0743 Hz (base) to 19.848 Hz (apex)',11)
    return o
def plates:
    o = '<rect x="120" y="300" width="580" height="300"/>' + T(160,290,'intake channel 10200',11,'start') + arrow(140,450,260,450)
    for i in range(8):
        xx = 280+i*50; o += f'<line x1="{xx}" y1="300" x2="{xx+30}" y2="380" stroke-width="2"/><line x1="{xx}" y1="600" x2="{xx+30}" y2="520" stroke-width="2"/>'
        for k in range(5): o += f'<line x1="{xx+30}" y1="{380+k*2}" x2="{xx+50}" y2="{390+k*6}" stroke-width="0.6"/>'
    o += lead(310,340,10210,-30,-70) + lead(345,395,10214,-60,60) + lead(250,440,10216,-30,90)
    o += '<rect x="120" y="230" width="580" height="50" stroke-dasharray="5 4"/>' + T(410,260,'outlet manifold 10220 (filtered liquid)',11)
    o += '<rect x="700" y="420" width="60" height="60"/>' + lead(760,450,10240,20,-40)
    return o
def wiper:
    o = '<rect x="140" y="380" width="520" height="20"/>' + T(400,370,'fringe face',11)
    o += '<path d="M300,400 Q330,470 360,400" stroke-width="2.2"/>' + lead(330,450,10230,-80,60) + arrow(370,430,520,430)
    o += '<rect x="318" y="440" width="24" height="12" fill="black"/>' + lead(342,446,10234,60,60)
    o += '<rect x="660" y="380" width="70" height="90"/>' + lead(730,400,10240,30,-30)
    o += '<path d="M695,470 L695,560 L620,620 M695,560 L770,620"/>' + lead(695,560,10242,-80,0) + T(600,650,'feed 10244',11) + T(780,650,'reject 10246',11,'end')
    o += '<rect x="250" y="700" width="300" height="60"/>' + T(400,735,'controller 10250, pressure taps 10236',11) + '<line x1="400" y1="700" x2="330" y2="455" stroke-dasharray="5 4"/>'
    o += T(400,820,'wiper drive 10232 moves the wiper toward the trough',11)
    return o
def inlet:
    o = '<rect x="120" y="320" width="580" height="120"/><rect x="120" y="500" width="580" height="120"/>' + T(410,300,'inlet housing 10300',12)
    for y,n in [(380,10302),(560,10304)]:
        o += '<rect x="130" y="'+str(y-40)+'" width="80" height="80" stroke-dasharray="4 3"/>' + T(170,y+5,'10310',10)
        o += '<circle cx="'+str(640)+'" cy="'+str(y)+'" r="30"/>' + T(640,y+5,'10306',10)
        for k in range(6): o += f'<path d="M{260+k*55},{y-45} q20,45 0,90" stroke-width="1"/>'
        o += lead(700,y,n,40,0)
    o += lead(420,330,10320,40,-60) + arrow(250,470,580,470) + arrow(580,480,250,480) + T(410,700,'flow reverses each half-cycle; walls store heat (and water with wick 10324)',11)
    return o
def scroll:
    o = ''; cx,cy = 410,450
    pts = ' '.join(f'{cx+ (8+6*t)*math.cos(t):.1f},{cy+(8+6*t)*math.sin(t):.1f}' for t in [i*0.1 for i in range(0,400)])
    o += f'<polyline points="{pts}" stroke-width="1.6"/>' + lead(cx+200,cy,10320,60,-40) + lead(cx+60,cy-80,10322,90,-120) + lead(cx-150,cy+90,10324,-80,80)
    o += '<rect x="560" y="700" width="160" height="60"/>' + T(640,735,'regenerator',11) + '<path d="M410,690 L410,730 L560,730"/>' + lead(480,730,10332,20,50)
    o += T(410,830,'salt liquid 10326 in the wick; sensors 10328; controller 10330 sets period and strength',11)
    return o
def pad:
    o = '<ellipse cx="410" cy="450" rx="220" ry="300"/>' + '<defs><clipPath id="p"><ellipse cx="410" cy="450" rx="220" ry="300"/></clipPath></defs><g clip-path="url(#p)">'
    for band,(y0,y1) in enumerate([(150,330),(370,530),(570,750)]):
        for ang in (30,150):
            a = math.radians(ang); ux,uy = math.cos(a), math.sin(a); nx,ny = -uy,ux; sp = 8+band*7
            for j in range(-40,41):
                d=j*sp; xa,ya = 410+nx*d-ux*400, (y0+y1)/2+ny*d-uy*400; xb,yb = 410+nx*d+ux*400, (y0+y1)/2+ny*d+uy*400
                o += f'<line x1="{xa:.1f}" y1="{ya:.1f}" x2="{xb:.1f}" y2="{yb:.1f}" stroke-width="0.6" clip-path="url(#b{band})"/>'
    o += '</g>'
    o = o.replace('<g clip-path="url(#p)">', '<defs>'+''.join(f'<clipPath id="b{i}"><rect x="150" y="{y0}" width="520" height="{y1-y0}"/></clipPath>' for i,(y0,y1) in enumerate([(150,330),(370,530),(570,750)]))+'</defs><g clip-path="url(#p)">')
    for y in (350,550): o += f'<rect x="190" y="{y-12}" width="440" height="24" fill="#bbb" stroke-width="0.8"/>'
    o += lead(630,250,10364,60,-40) + lead(620,350,10368,70,0) + lead(600,660,10366,80,60) + lead(410,150,10360,60,-60)
    o += T(410,800,'ridges in two crossing sets; pitch grows band to band; adhesive zones between bands',11)
    return o
def padsec:
    o = '<path d="M150,300 L670,300 L670,360 L150,360 Z"/>' + lead(670,330,10360,40,-20)
    for xx in range(160,670,24): o += f'<rect x="{xx}" y="360" width="10" height="10" fill="black"/>'
    o += lead(200,370,10364,-50,50) + '<line x1="150" y1="290" x2="670" y2="290" stroke-width="3"/>' + lead(600,290,10362,60,-40)
    o += '<line x1="170" y1="320" x2="650" y2="320" stroke-dasharray="3 3"/>' + lead(250,320,10370,-80,-40) + '<line x1="170" y1="338" x2="650" y2="338" stroke-dasharray="8 3"/>' + lead(450,338,10372,-30,-90)
    o += '<circle cx="410" cy="310" r="8"/>' + lead(418,310,10374,80,-70)
    o += '<rect x="250" y="520" width="50" height="220"/><rect x="520" y="520" width="50" height="220"/><rect x="250" y="740" width="320" height="60"/>'
    o += lead(275,520,10352,-60,-30) + lead(545,520,10354,60,-30) + lead(410,800,10350,40,40) + T(410,860,'stretch sensor 10376 at the joint; controller 10380 sets speed and force',11)
    return o
figs = [
 dict(title='Lane with a converging section and a tapered slot carrying a sensing strip', svg=lane),
 dict(title='Section through strip, pickups and lane wall', svg=strip_sec),
 dict(title='Strip place map and control to the lane', svg=placemap),
 dict(title='Plate rows and fringe mats along an intake channel', svg=plates),
 dict(title='Tongue-type wiper, trough, sensor and routing', svg=wiper),
 dict(title='Reversing turbinate-type inlet with two passages', svg=inlet),
 dict(title='Scroll insert with wick and salt liquid, and regeneration', svg=scroll),
 dict(title='Finger pad with crossing ridge sets, graded pitch and adhesive zones', svg=pad),
 dict(title='Pad section with layered sensors, and a two-finger hand', svg=padsec),
 dict(title='Build chain stages from today to the most advanced version', boxes=[dict(t='K0: bought strip, wedge-wire, ventilator, gripper',n=10390),dict(t='K1: tapered strip, fringe, salt wick, crossing ridges',n=10391),dict(t='K2: paired strips, routed trough, regeneration, speed control',n=10392),dict(t='K3: the filed materials and control layer (level M)',n=10393),dict(t='K4: in the families, made by the work units (level P)',n=10394)], notes=['each stage stays selectable as a buyer option']),
 dict(title='Making and assembly steps', boxes=[dict(t='pick band, cutoff, gap, pitch from the runs'),dict(t='make strip, plates, scroll, pad'),dict(t='fit pickups, sensors, drives, seals'),dict(t='install in lane, inlet or hand'),dict(t='test: tones, slurry, climate box, gratings')]),
]
h = build_figs(figs, D, P+'/src/figs'); pdf(h, P+'/PPA-B2F7-drawings.pdf')
n = md_pdf(P+'/src/PPA-B2F7-spec-built.md', P+'/PPA-B2F7-specification.pdf', 'JX-PPA-B2F7 specification')
print('spec pages', n, 'sheets', pages(P+'/PPA-B2F7-drawings.pdf'), 'abstract words', len(s.split('## 8. ABSTRACT')[1].split))
