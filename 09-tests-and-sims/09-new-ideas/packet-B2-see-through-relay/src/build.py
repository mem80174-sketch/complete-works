import sys, math
sys.path.insert(0, '/workspace/legal/09-new-ideas/released-four-dec10')
from build_common import *
P = '/workspace/legal/09-new-ideas/packet-B2-see-through-relay'; D = 'JX-PPA-B2F8'
s = open(P+'/src/PPA-B2F8-spec.md').read
x = open('/workspace/legal/09-new-ideas/packet-382-interlocking-layers/src/PPA-382-spec.md').read
s = s.replace('{{XREF}}', x.split('## 1. CROSS-REFERENCE TO RELATED APPLICATIONS\n')[1].split('\n\nIn particular')[0].strip)
s = s.replace(' The later notes set the tiers and kept the more advanced parts private; this application is limited to the civilian pieces the runs kept open:', ' This application covers the civilian pieces the runs kept open:')
open(P+'/src/PPA-B2F8-spec-built.md','w').write(s)
def pillar:
    o = '<polygon points="370,380 450,380 470,470 350,470" fill="#999"/>' + lead(460,420,10402,90,-20)
    for (xx,yy,fl) in [(300,330,1),(520,330,-1),(320,520,1),(500,520,-1)]:
        o += f'<polygon points="{xx},{yy} {xx+40*fl},{yy} {xx+20*fl},{yy+40}"/>'
    o += lead(300,330,10412,-60,-40) + lead(320,560,10414,-60,40)
    o += '<path d="M250,200 L300,335 L320,525 L330,700" stroke-dasharray="6 4"/><path d="M570,200 L520,335 L500,525 L490,700" stroke-dasharray="6 4"/>'
    o += '<line x1="300" y1="600" x2="520" y2="600" stroke-width="3"/>' + lead(520,600,10420,60,0) + '<line x1="300" y1="610" x2="520" y2="610" stroke-width="1.2" stroke-dasharray="2 2"/>' + lead(300,610,10430,-70,30)
    o += '<circle cx="410" cy="800" r="16"/>' + T(410,840,'viewer',11) + '<rect x="440" y="250" width="30" height="20"/>' + lead(470,260,10440,60,-30)
    o += T(408,180,'scene side',11) + T(408,900,'coatings 10416 per prism surface',11)
    return o
def exitsec:
    o = '<rect x="200" y="400" width="420" height="40"/>' + T(410,425,'exit face 10420',11) + '<rect x="200" y="440" width="420" height="16" stroke-dasharray="3 2"/>'
    for i in range(6): o += f'<line x1="{220+i*70}" y1="440" x2="{220+i*70}" y2="456"/>'
    o += lead(620,448,10430,40,20) + lead(270,456,10432,-60,50) + arrow(300,300,300,395) + T(300,290,'relay light R',11)
    o += arrow(520,456,520,600) + T(520,620,'R + top-up = S',11) + '<rect x="160" y="700" width="200" height="60"/>' + T(260,735,'controller 10450',11)
    o += '<rect x="460" y="700" width="200" height="60"/>' + T(560,735,'fault monitor 10452',11) + '<rect x="200" y="380" width="40" height="18" fill="black"/>' + lead(220,380,10444,-60,-40)
    o += '<line x1="260" y1="700" x2="260" y2="460" stroke-dasharray="5 4"/>' + T(408,820,'camera 10440 gives S; sensor 10444 gives R; layer set to S - R, limited to 0 and Lmax',11)
    return o
def curve:
    o = '<line x1="140" y1="800" x2="700" y2="800"/><line x1="140" y1="800" x2="140" y2="220"/>' + T(420,840,'scene brightness S (nits)',11) + T(130,210,'matched brightness',11,'start')
    sx = lambda v: 140+560*v/10000; sy = lambda v: 800-560*v/10000
    o += f'<line x1="{sx(0)}" y1="{sy(0)}" x2="{sx(10000)}" y2="{sy(10000)}" stroke-dasharray="2 3"/>' + T(sx(9000),sy(9800),'scene',10)
    o += f'<line x1="{sx(0)}" y1="{sy(0)}" x2="{sx(10000)}" y2="{sy(7820)}"/>' + T(sx(9500),sy(7200),'relay only, T 0.782',10,'end')
    o += f'<polyline points="{sx(0)},{sy(0)} {sx(1500)},{sy(1500)} {sx(10000)},{sy(1500)}" stroke-width="1.2"/>' + T(sx(8000),sy(1500)-8,'display only, 1500 nits',10)
    o += f'<polyline points="{sx(0)},{sy(0)} {sx(6880.73)},{sy(6880.73)} {sx(10000)},{sy(7820+1500)}" stroke-width="2.4"/>' + T(sx(5200),sy(7400),'relay + top-up (MODELED)',10)
    o += T(420,880,'match holds to Lmax / (1 - T) = 6880.7339 nits for T 0.782, Lmax 1500',11)
    return o
def eyebox:
    o = '<line x1="410" y1="200" x2="410" y2="760"/>' + '<rect x="380" y="240" width="60" height="30" fill="#999"/>'
    o += '<path d="M410,270 L360,760 M410,270 L460,760" stroke-dasharray="6 4"/>' + '<line x1="360" y1="760" x2="460" y2="760" stroke-width="3"/>' + T(410,790,'eye box 2 D tan a',11)
    o += '<circle cx="560" cy="760" r="14"/>' + T(560,810,'eye outside: layer shows camera view',11)
    o += T(408,880,'MODELED: 0.12 m pillar at 0.7 m: 0.0489 m (2 deg), 0.0979 m (4 deg), 0.1471 m (6 deg)',11)
    return o
def panel:
    o = '<rect x="150" y="280" width="520" height="420"/>' + lead(670,300,10510,40,-20)
    for xx in (323,497): o += f'<rect x="{xx-8}" y="280" width="16" height="420" fill="#999"/>'
    o += lead(497,500,10512,90,40) + T(410,740,'each frame member carries a small relay 10410 with top-up 10430',11)
    for yy in range(300,700,60): o += f'<rect x="138" y="{yy}" width="12" height="20" fill="black"/><rect x="670" y="{yy}" width="12" height="20"/>'
    o += lead(138,310,10502,-40,-30) + lead(682,610,10504,40,30) + '<path d="M150,330 L240,700 L330,280 L420,700 L510,280 L600,700 L670,420" stroke-width="0.7"/>'
    o += '<path d="M420,450 l30,20 l-10,25" stroke-width="2.5"/>' + T(470,460,'crack scatters guided light',10,'start') + T(408,800,'health check 10500; optional interlocking clear layers 10514',11)
    return o
def craft:
    o = '<ellipse cx="410" cy="450" rx="200" ry="120"/>' + lead(600,420,10522,60,-40) + '<rect x="380" y="410" width="60" height="80" fill="#999"/>' + lead(440,450,10524,60,60)
    for dx in (-1,1):
        o += f'<line x1="{410+dx*200}" y1="450" x2="{410+dx*300}" y2="400"/><ellipse cx="{410+dx*300}" cy="395" rx="60" ry="10"/>'
    o += lead(670,420,10526,30,60) + '<rect x="400" y="560" width="20" height="16"/>' + lead(420,570,10528,50,40)
    for k in range(8):
        a = 2*math.pi*k/8; o += f'<rect x="{410+200*math.cos(a)-4:.1f}" y="{450+120*math.sin(a)-4:.1f}" width="8" height="8" fill="black"/>'
    o += T(410,700,'small civilian craft 10520: shell is the light guide of check 10500',11)
    return o
def corner:
    o = '<path d="M200,300 L420,300 L420,700" stroke-width="5"/>' + T(300,290,'building corner 10402',11)
    o += '<rect x="420" y="300" width="40" height="160"/>' + lead(460,330,10600,60,-40) + '<rect x="380" y="320" width="40" height="60" stroke-dasharray="3 2"/>'
    o += '<path d="M250,780 L700,780" stroke-dasharray="8 6"/>' + T(480,810,'stored viewer zones 10602 along a walkway or lane',11)
    for xx in (300,450,600): o += f'<circle cx="{xx}" cy="760" r="10"/>'
    o += '<rect x="200" y="320" width="20" height="16"/>' + lead(200,328,10440,-40,-40) + T(408,900,'parallax error atan(d B / (D (D + B)))',11)
    return o
figs = [
 dict(title='Vehicle pillar with coated prism relay, exit face and emissive layer (plan view)', svg=pillar),
 dict(title='Exit face section: relay light, emissive layer, camera and controller', svg=exitsec),
 dict(title='Matched brightness versus scene brightness', svg=curve),
 dict(title='Relay eye box and the region filled by the layer', svg=eyebox),
 dict(title='Clear floor or canopy panel with relays on frame members and guided-light check', svg=panel),
 dict(title='Small civilian craft with a clear shell used as a light guide', svg=craft),
 dict(title='Fixed-viewer corner unit', svg=corner),
 dict(title='Control flow with fail-safe', boxes=[dict(t='read camera S, viewer position, relay light R'),dict(t='inside eye box: set region to S - R'),dict(t='outside: camera view where relay does not fill'),dict(t='limit at 0 and Lmax'),dict(t='fault or power loss: layer off, relay view stays'),dict(t='panel check: read detectors, log, locate, warn')]),
 dict(title='Build chain stages from today to the most advanced version', boxes=[dict(t='V0: bought periscope or camera-display kit',n=10690),dict(t='V1: 4-prism coated relay + transparent OLED top-up',n=10691),dict(t='V2: 8-12 surfaces, viewer tracking, frame relays',n=10692),dict(t='V3: the coatings, layers, control layer (level M)',n=10693),dict(t='V4: the prism parts, made by the work units (level P)',n=10694)], notes=['each stage stays selectable as a buyer option']),
 dict(title='Making and assembly steps', boxes=[dict(t='measure member and viewer zone; pick relay'),dict(t='cut, polish, coat and mount prisms'),dict(t='laminate layer; fit camera and sensors'),dict(t='calibrate T per region'),dict(t='panels: bond edge sources and detectors'),dict(t='test: night to day, eye box, fault, crack')]),
]
h = build_figs(figs, D, P+'/src/figs'); pdf(h, P+'/PPA-B2F8-drawings.pdf')
n = md_pdf(P+'/src/PPA-B2F8-spec-built.md', P+'/PPA-B2F8-specification.pdf', 'JX-PPA-B2F8 specification')
print('spec pages', n, 'sheets', pages(P+'/PPA-B2F8-drawings.pdf'), 'abstract words', len(s.split('## 8. ABSTRACT')[1].split))
