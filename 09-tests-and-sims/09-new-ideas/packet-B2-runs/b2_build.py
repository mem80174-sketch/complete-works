#!/usr/bin/env python3
import sys, math, json
sys.path.insert(0, '/workspace/legal/09-new-ideas/released-four-dec10')
from build_common import *
B = '/workspace/legal/09-new-ideas/'
which = sys.argv[1]
def ring(cx, cy, r, sw=1.4): return f'<circle cx="{cx}" cy="{cy}" r="{r}" stroke-width="{sw}"/>'
def coil(x0, y0, x1, r, turns, ph=0):
    pts = []; n = 200
    for i in range(n+1):
        t = i/n; x = x0+(x1-x0)*t; y = y0 + r*math.sin(2*math.pi*turns*t+ph)
        pts.append(f'{x:.1f},{y:.1f}')
    return '<polyline points="'+' '.join(pts)+'" stroke-width="1.3"/>'
if which == 'LG':
    P = B+'packet-B2-gel-ring-lightgate'; D = 'JX-PPA-044'; spec = 'PPA-044'
    def f1():
        s = '<rect x="80" y="180" width="660" height="560" rx="20"/>' + lead(80, 220, 10101, -30, -40)
        for i in range(5): s += f'<line x1="20" y1="{420+i*10}" x2="150" y2="{450}" stroke-width="1"/>'
        s += T(60, 400, 'light', 11) + '<polygon points="150,430 200,450 150,470"/>' + lead(175, 430, 10110, -20, -60) + lead(190, 460, 10111, 10, 60)
        for k,(cx,cy,r) in enumerate([(330,300,70),(470,320,60),(340,560,80),(520,560,70),(620,420,50)]):
            s += ring(cx, cy, r) + f'<line x1="200" y1="450" x2="{cx-r*0.7:.1f}" y2="{cy:.1f}" stroke-width="0.8"/>' + ring(cx, cy, r+8, 0.6)
        s += lead(400, 300, '10120a-n', 40, -80) + lead(470, 268, 10130, 60, -40) + lead(200, 450, 10121, 30, 130)
        s += '<polygon points="700,440 740,420 740,480 700,460"/>' + lead(740, 450, 10150, 30, 40) + lead(330, 380, 10160, -90, 40)
        return s
    def f2():
        s = '<polygon points="200,300 520,480 200,660" stroke-width="2"/>' + lead(250, 330, 10111, -80, -40)
        s += '<rect x="460" y="440" width="70" height="80" fill="none" stroke-dasharray="5 3"/>' + lead(530, 440, 10112, 60, -60)
        s += '<line x1="495" y1="520" x2="495" y2="600"/>' + T(495, 620, 'electrodes to controller 10161, signal 10113', 11)
        for k in range(5):
            y = 380+k*40; s += f'<path d="M530,480 Q640,{y} 720,{y-30}" stroke-width="1.2"/>'
        s += lead(560, 470, 10121, 40, 120) + T(408, 760, 'coupling points of all loops converge at the switchable region of the tip', 11)
        s += arrow(80, 480, 200, 480) + T(110, 465, 'light in', 11)
        return s
    def f3():
        s = ''
        for k in range(4): s += coil(140, 300+k*14, 680, 60-k*8, 6+k*1.618, k)
        s += '<circle cx="140" cy="320" r="18" stroke-width="2"/>' + lead(140, 320, 10110, -40, -60) + lead(400, 250, '10120a-n', 40, -60)
        s += T(408, 520, 'helical coils, one per color, intertwined; ends tied at the entry tip', 11) + T(408, 540, 'lengths in golden-ratio or golden quarter-steps', 11)
        return s
    def f4():
        s = ''
        for i in range(8): s += f'<rect x="120" y="{220+i*14}" width="260" height="7" fill="{"black" if i%2 else "none"}"/>'
        s += lead(380, 260, 10130, 40, -30) + T(250, 360, 'single-sided wall at the loop band', 11)
        for i in range(5): s += f'<rect x="440" y="{220+i*12}" width="260" height="6" fill="{"black" if i%2 else "none"}"/>'
        s += '<rect x="440" y="290" width="260" height="40"/>' + T(570, 315, 'conversion layer 10133 / gel feed 10135', 10)
        for i in range(5): s += f'<rect x="440" y="{340+i*12}" width="260" height="6" fill="{"black" if i%2 else "none"}"/>'
        s += lead(700, 230, 10132, 40, -30) + lead(700, 360, 10134, 40, 30) + lead(440, 300, 10131, -40, -60)
        s += arrow(570, 150, 570, 215) + T(570, 140, 'pump colors in from any surface', 11) + T(408, 480, 'loop band reflected by both sides; converted light tops the loop up', 11)
        return s
    figs = [dict(title='Light-holding device: entry tip, splitter, loops, walls, exit', svg=f1()), dict(title='Entry tip in section with the switchable region', svg=f2()),
     dict(title='Coiled intertwined per-color loops tied at the tip', svg=f3()), dict(title='Wall stacks: single-sided, and double-sided with conversion and feed', svg=f4()),
     dict(title='Fill, hold and release', boxes=[dict(t='fill: no signal, all loops coupled at tip'),dict(t='hold: signal on 10112 detunes all loops',n=10113),dict(t='lock: photodiodes 10160, controller 10161'),dict(t='release: signal off, light to exit 10150')]),
     dict(title='Today versions and the owner version', layout='grid', cols=2, boxes=[dict(t='fiber loops + LN modulator',s='today'),dict(t='Si3N4 chip + thin-film LN',s='today'),dict(t='laser-written glass coils',s='today'),dict(t='clear gel mat reverse prism',s='inventor, 64/210,233'),dict(t='crystal regions, cooled zone',s='inventor crystal unit'),dict(t='storage regions 10170, 10171')], links=[[0,2],[1,3],[2,4],[3,5]]),
     dict(title='Build chain stages from today to the most advanced version', boxes=[dict(t='L0: fiber loops, Bragg walls, LN at shared coupler',n=10180),dict(t='L1: Si3N4 chip, thin-film LN tip',n=10181),dict(t='L2: laser-written coils, golden steps',n=10182),dict(t='L3: gel mat reverse prism, double walls, feed',n=10183),dict(t='L4: CaF2 or rare-earth crystal regions',n=10184)], notes=['each stage stays selectable as a buyer option']),
     dict(title='Assembly steps', boxes=[dict(t='choose bands; size loops'),dict(t='make loops meeting at the tip'),dict(t='make wall stacks per band'),dict(t='form splitter and switchable region'),dict(t='fit photodiodes, isolators, exit'),dict(t='seal; test fill, hold, release; lock')])]
elif which == 'WS':
    P = B+'packet-B2-waste-energy-hubs'; D = 'JX-PPA-045'; spec = 'PPA-045'
    figs = [dict(title='Hub', layout='grid', cols=2, boxes=[dict(t='receiving station',n=10210),dict(t='sorter',n=10220),dict(t='wet line: digester + engine',n=10230),dict(t='dry line: gasifier or combustion',n=10240),dict(t='heat loop',n=10250),dict(t='outputs: power, heat, fuel',n=10280)], links=[[0,2],[1,3],[2,4],[3,5]]),
     dict(title='Mobile conversion unit in a container frame', boxes=[dict(t='feed tank and macerator',n=10261),dict(t='digester',n=10262),dict(t='gas holder',n=10263),dict(t='gas engine generator',n=10264),dict(t='control and grid connection',n=10265)]),
     dict(title='Hubs, mobile units, routes and dispatcher', layout='grid', cols=2, boxes=[dict(t='routes within d*',s='to hub'),dict(t='routes beyond d*',s='to mobile unit'),dict(t='hub',n=10200),dict(t='mobile unit',n=10260),dict(t='dispatcher',n=10270),dict(t='digestate back on return trips',n=10283)], links=[[0,2],[1,3],[2,4],[3,5]]),
     dict(title='Dispatcher rule', boxes=[dict(t='E_h: energy per tonne at hub'),dict(t='E_m: energy per tonne in mobile unit'),dict(t='e: round-trip haul energy per tonne-km'),dict(t='d* = (E_h - E_m) / e'),dict(t='route distance > d*: mobile unit; else hub')]),
     dict(title='Heat loop and optional parts', layout='grid', cols=2, boxes=[dict(t='engine exhaust',n=10252),dict(t='split cells above 400 C',s='JX-PPA-039'),dict(t='digester heating'),dict(t='salt-liquid dryer',s='JX-PPA-042'),dict(t='battery + capacitor store',s='JX-PPA-041'),dict(t='fuel for collection',n=10282)], links=[[0,2],[1,3],[2,4],[3,5]]),
     dict(title='Build chain stages from today to the most advanced version', boxes=[dict(t='W0: existing digester site + dispatcher rule',n=10291),dict(t='W1: hub with sorter, wet and dry lines',n=10292),dict(t='W2: hubs + mobile units by d*',n=10293),dict(t='W3: dryer, split cells, hybrid store',n=10294),dict(t='W4: work units of 64/209,179 collect',n=10295)], notes=['each stage stays selectable as a buyer option']),
     dict(title='Assembly and start-up steps', boxes=[dict(t='map routes; compute d*; place hubs'),dict(t='build receiving station and sorter'),dict(t='install wet and dry lines'),dict(t='connect heat loop; seed digester'),dict(t='place mobile units'),dict(t='measure; update d*; move units')])]
elif which == 'PP':
    P = B+'packet-B2-pipe-protection-sensing'; D = 'JX-PPA-046'; spec = 'PPA-046'
    def f1():
        s = '<rect x="100" y="300" width="620" height="200" stroke-width="2"/>' + '<rect x="100" y="320" width="620" height="160" stroke-width="0.8"/>' + lead(100, 300, 10300, -30, -40)
        for x in range(150, 720, 80):
            for y in (300, 480):
                s += f'<rect x="{x}" y="{y}" width="10" height="20" fill="black"/>'
        s += lead(160, 320, 10311, 40, 40) + lead(150, 300, 10316, -10, -60) + T(410, 405, 'water 10301 (electrolyte)', 12) + T(410, 560, 'pins in rings around the pipe and rows along it: grid 10310', 11)
        s += ring(410, 760, 100, 2) + ring(410, 760, 88, 0.8)
        for k in range(8):
            a = 2*math.pi*k/8; s += f'<line x1="{410+88*math.cos(a):.1f}" y1="{760+88*math.sin(a):.1f}" x2="{410+70*math.cos(a):.1f}" y2="{760+70*math.sin(a):.1f}" stroke-width="5"/>'
        s += T(410, 890, 'section: one ring of pins', 11)
        return s
    def f2():
        s = '<rect x="150" y="380" width="520" height="40"/>' + T(410, 370, 'pipe wall', 11) + '<rect x="390" y="330" width="40" height="160"/>' + lead(430, 340, 10312, 50, -40)
        s += '<rect x="400" y="420" width="20" height="120" fill="black"/>' + lead(410, 540, 10311, 50, 30) + '<rect x="386" y="410" width="48" height="10"/>' + lead(386, 415, 10313, -60, 30)
        s += '<path d="M410,330 L410,260 L600,260 L600,380"/>' + '<rect x="480" y="248" width="40" height="24"/>' + lead(500, 248, 10315, 30, -40) + lead(600, 300, 10314, 40, 0) + T(410, 600, 'inner end wetted by the water', 11)
        return s
    def f3():
        s = '<rect x="120" y="300" width="580" height="60"/>' + T(410, 290, 'pipe wall', 11) + '<rect x="120" y="360" width="580" height="16" fill="black"/>' + lead(700, 368, 10321, 40, 0)
        for x in range(130, 700, 12): s += f'<circle cx="{x}" cy="388" r="4"/>'
        s += lead(700, 388, 10322, 40, 30) + '<polygon points="260,330 280,320 280,340"/><line x1="282" y1="320" x2="282" y2="340"/>' + lead(270, 320, 10323, -40, -50) + T(410, 460, 'water reaches the anode layer through the porous layer', 11)
        return s
    def f4():
        s = '<rect x="100" y="250" width="620" height="140" stroke-width="2"/>' + '<rect x="200" y="300" width="420" height="40" rx="20" stroke-dasharray="6 4"/>' + T(410, 420, 'before: tube 10331 pulled or blown in', 11)
        s += '<rect x="100" y="540" width="620" height="140" stroke-width="2"/>' + '<rect x="104" y="544" width="612" height="132" rx="10" stroke-width="3"/>' + lead(716, 560, 10332, 40, -30) + lead(300, 544, 10334, -30, -50) + lead(500, 676, 10333, 40, 40)
        s += T(410, 720, 'after: inflated, stuck to the wall; breaks down and flushes out when spent', 11)
        return s
    def f5():
        s = '<rect x="100" y="400" width="400" height="80" stroke-width="2"/>' + T(300, 445, 'pipe 10300', 12) + '<rect x="600" y="380" width="120" height="120"/>' + T(660, 445, 'stray source', 11) + lead(720, 400, 10318, 30, -40)
        s += '<rect x="545" y="410" width="12" height="60" fill="black"/>' + lead(551, 470, 10317, 20, 60) + '<path d="M551,410 L551,330 L300,330 L300,400"/>' + '<polygon points="420,322 440,330 420,338"/><line x1="442" y1="322" x2="442" y2="338"/>' + lead(430, 322, 10319, 0, -50)
        return s
    def f6():
        s = '<rect x="100" y="320" width="620" height="120" stroke-width="2"/>' + '<circle cx="250" cy="320" r="6" fill="black"/><circle cx="450" cy="320" r="6" fill="black"/>' + lead(250, 320, 10340, -30, -60) + T(350, 300, 'lead spacing s', 11)
        s += '<ellipse cx="580" cy="380" rx="24" ry="80"/>' + lead(600, 300, 10350, 40, -40) + '<rect x="160" y="600" width="500" height="100"/>' + T(410, 650, 'controller 10360: I from coil, V from leads, R = V/(I s), wall loss', 11)
        s += '<line x1="250" y1="314" x2="250" y2="600" stroke-dasharray="4 3"/><line x1="450" y1="314" x2="450" y2="600" stroke-dasharray="4 3"/><line x1="580" y1="460" x2="580" y2="600" stroke-dasharray="4 3"/>'
        s += '<rect x="100" y="800" width="620" height="100"/>' + '<rect x="330" y="800" width="160" height="100" fill="none" stroke-width="3"/>' + lead(490, 810, 10335, 40, -30) + lead(410, 900, 10351, 40, 40) + T(410, 940, 'flow section in the insulating liner: U = B v D', 11)
        return s
    figs = [dict(title='Pipe with a grid of anode pins', svg=f1()), dict(title='One pin in its fitting', svg=f2()), dict(title='Anode or diode lining under a porous protective layer', svg=f3()),
     dict(title='Inflatable disposable sacrificial liner', svg=f4()), dict(title='Barrier mode', svg=f5()), dict(title='Paired leads and coil; flow section', svg=f6()),
     dict(title='Controller steps', boxes=[dict(t='read I from coil 10350'),dict(t='read V from leads 10340'),dict(t='R per length = V / (I s)'),dict(t='compare with start value: wall loss'),dict(t='raise pin or rod current; flag spent pins'),dict(t='flow across insulating section; leak check')]),
     dict(title='Build chain stages from today to the most advanced version', boxes=[dict(t='P0: rods via hot-tap, leads, clamp-on coil',n=10370),dict(t='P1: pin grid with controller',n=10371),dict(t='P2: lining or liner, flow section, barrier pins',n=10372),dict(t='P3: inspection and work units place and read',n=10373),dict(t='P4: city pipe networks with gravity loops',n=10374)], notes=['each stage stays selectable as a buyer option'])]
else:
    P = B+'packet-B2-gravity-uses'; D = 'JX-PPA-047'; spec = 'PPA-047'
    def f1():
        s = '<rect x="250" y="250" width="320" height="300" rx="30" stroke-width="2"/>' + lead(570, 280, 10401, 40, -40) + '<line x1="290" y1="400" x2="530" y2="400" stroke-width="3"/>' + lead(290, 400, 10411, -60, -20)
        s += '<rect x="440" y="380" width="50" height="40" fill="black"/>' + lead(490, 380, 10410, 50, -40) + '<rect x="270" y="385" width="20" height="30"/>' + lead(270, 415, 10412, -60, 30)
        s += '<path d="M410,550 l-20,20 l40,20 l-40,20 l40,20 l-20,20" stroke-width="2"/>' + lead(430, 590, 10420, 60, 0) + '<rect x="330" y="640" width="160" height="20" fill="black"/>' + lead(490, 650, 10402, 40, 20)
        s += '<rect x="300" y="460" width="80" height="50"/>' + T(340, 490, 'machine', 10) + lead(300, 485, 10430, -60, 20) + '<rect x="440" y="460" width="80" height="50"/>' + T(480, 490, 'store', 10) + lead(520, 485, 10431, 50, 20)
        return s
    def f2():
        s = ''
        for k,(dx,lab) in enumerate([(-60,'ballast left: tilt and steer left'),(0,'centered'),(60,'ballast right: tilt and steer right')]):
            cx = 160+k*250; s += f'<rect x="{cx-70}" y="350" width="140" height="120" rx="14" transform="rotate({dx/12} {cx} 410)"/>' + f'<rect x="{cx+dx-15}" y="400" width="30" height="30" fill="black"/>' + T(cx, 520, lab, 10)
        return s
    def f3():
        pts = [(100,250),(250,350),(400,450),(550,550),(700,650)]
        s = '<path d="M80,300 L270,300 L270,400 L420,400 L420,500 L570,500 L570,600 L740,600" stroke-width="2"/>'
        for (x0,y0),(x1,y1) in zip(pts, pts[1:]): s += f'<path d="M{x0+40},{y0+40} Q{(x0+x1)/2+40},{y0-30} {x1+40},{y1+40}" stroke-dasharray="5 4"/>'
        s += T(410, 720, 'descending path: harvest at each landing; level or rising: add 1 - e^2 of hop energy', 11)
        return s
    def f4():
        s = '<rect x="100" y="180" width="200" height="80"/>' + T(200, 225, 'high receiving point', 11) + lead(300, 200, 10451, 40, -30)
        s += '<path d="M200,260 L200,700 L600,700" stroke-width="6"/>' + '<circle cx="200" cy="480" r="30"/>' + lead(230, 480, 10453, 50, 0) + '<rect x="185" y="560" width="30" height="60" stroke-width="3"/>' + lead(215, 590, 10454, 50, 0)
        s += '<rect x="600" y="660" width="140" height="80"/>' + T(670, 705, 'lower point', 11) + lead(740, 680, 10452, 30, -40) + '<rect x="420" y="400" width="220" height="80"/>' + T(530, 445, 'controller 10460', 11) + '<line x1="230" y1="480" x2="420" y2="440" stroke-dasharray="4 3"/>'
        return s
    figs = [dict(title='Mover in section', svg=f1()), dict(title='Steering and tilt by moving the ballast', svg=f2()), dict(title='Rebounds down a descending path', svg=f3()), dict(title='Drop line', svg=f4()),
     dict(title='Height-cycle ledger', boxes=[dict(t='mass m measured by flow section'),dict(t='height h fallen; source of height'),dict(t='energy recovered E_r; lift energy E_l'),dict(t='flag E_r > m g h as a fault'),dict(t='net energy only for outside-sourced height')]),
     dict(title='Build chain stages from today to the most advanced version', boxes=[dict(t='G0: drop line with bought turbine and flowmeter',n=10470),dict(t='G1: cart or ball robot, ballast, spring leg',n=10471),dict(t='G2: rebound harvest and make-up',n=10472),dict(t='G3: in carriers and work units',n=10473),dict(t='G4: drop lines across hubs and pipes',n=10474)], notes=['each stage stays selectable as a buyer option']),
     dict(title='Assembly steps', boxes=[dict(t='fit rail, ballast, rebound element, machine'),dict(t='wire sensors and controller'),dict(t='fit turbine and flow section on drop line'),dict(t='calibrate with known masses'),dict(t='run, record, report')])]
h = build_figs(figs, D, P + '/src/figs')
pdf(h, P + f'/{spec}-drawings.pdf')
n = md_pdf(P + f'/src/{spec}-spec.md', P + f'/{spec}-specification.pdf', f'{D} specification')
s = open(P + f'/src/{spec}-spec.md').read()
print(json.dumps(dict(spec_pages=n, sheets=pages(P + f'/{spec}-drawings.pdf'), abstract_words=len(s.split('## 8. ABSTRACT')[1].split()), claims=len(re.findall(r'^\d+\. ', s.split('## 7. CLAIMS')[1].split('## 8.')[0], re.M)))))
