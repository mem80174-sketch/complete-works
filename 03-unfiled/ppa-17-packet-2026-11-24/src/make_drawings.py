#!/usr/bin/env python3
"""PPA-17 black-and-white patent-style drawings. Private. Not filed."""
import os, html, math
D=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(D,'..','svg'); os.makedirs(OUT,exist_ok=True)
N=61; E=html.escape
def T(x,y,t,fs=14,a='middle',b=False,it=False):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{fs}" text-anchor="{a}"{" font-weight=\"bold\"" if b else ""}{" font-style=\"italic\"" if it else ""}>{E(t)}</text>'
def R(x,y,w,h,lab='',fs=14,dash=False,r=0,sw=2):
    o=[f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="white" stroke="black" stroke-width="{sw}"{" stroke-dasharray=\"7,5\"" if dash else ""}/>']
    L=lab.split('\n') if lab else []; lh=fs+3; y0=y+h/2-(len(L)-1)*lh/2+fs/3
    o+=[T(x+w/2,y0+i*lh,l,fs) for i,l in enumerate(L)]; return o
def C(x,y,r,fill='white',sw=2,dash=False):
    return [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}" stroke="black" stroke-width="{sw}"{" stroke-dasharray=\"5,4\"" if dash else ""}/>']
def L(x1,y1,x2,y2,sw=2,dash=False,arrow=False):
    return [f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="black" stroke-width="{sw}"{" stroke-dasharray=\"7,5\"" if dash else ""}{" marker-end=\"url(#a)\"" if arrow else ""}/>']
def P(d,sw=2,fill='none',dash=False,arrow=False):
    return [f'<path d="{d}" fill="{fill}" stroke="black" stroke-width="{sw}"{" stroke-dasharray=\"7,5\"" if dash else ""}{" marker-end=\"url(#a)\"" if arrow else ""}/>']
def REF(x,y,tx,ty,n):
    # leader line from (tx,ty) label to (x,y) target
    return [f'<line x1="{tx:.1f}" y1="{ty:.1f}" x2="{x:.1f}" y2="{y:.1f}" stroke="black" stroke-width="1"/>',T(tx+(0 if abs(tx-x)<1 else (8 if tx>x else -8)),ty+(5 if abs(tx-x)>=1 else (-6 if ty<y else 18)),str(n),15,'start' if tx>x else ('end' if tx<x else 'middle'),b=True)]
def save(fig,els):
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="8.5in" height="11in" viewBox="0 0 816 1056" font-family="Arial, Helvetica, sans-serif">
<defs><marker id="a" markerWidth="10" markerHeight="8" refX="9" refY="4" orient="auto"><path d="M0,0 L10,4 L0,8 z" fill="black"/></marker></defs>
<rect width="816" height="1056" fill="white"/>{T(408,60,f"{fig}/{N}",16)}
{chr(10).join(els)}
{T(408,1000,f"FIG. {fig}",26,b=True)}</svg>'''
    p=os.path.join(OUT,f'FIG-{fig:02d}.svg'); open(p,'w').write(svg); os.chmod(p,0o600)
def hose(x1,x2,y,h=22,wavy=False,amp=18,n=4):
    if not wavy: return R(x1,y-h/2,x2-x1,h)
    pts=[];o=[]
    for s in (-1,1):
        d=f"M{x1},{y+s*h/2}"
        steps=60
        for i in range(1,steps+1):
            x=x1+(x2-x1)*i/steps; yy=y+amp*math.sin(2*math.pi*n*i/steps)+s*h/2; d+=f" L{x:.1f},{yy:.1f}"
        o+=P(d)
    return o
def door(x,y,s=1.0):
    # cone/funnel energy door opening to the left
    return P(f"M{x},{y-12*s} L{x-45*s},{y-45*s} L{x-45*s},{y+45*s} L{x},{y+12*s} Z",fill='white')
def chamber(x,y,w=70,h=60): return R(x-w/2,y-h/2,w,h,r=6)
def part(x,y,w=90,h=60,lab='PART'): return R(x-w/2,y-h/2,w,h,lab)
def B(x,y,w,h,lab,num=None,fs=13,dash=False,r=4):
    t=lab+(f"\n{num}" if num is not None else ''); return R(x,y,w,h,t,fs,dash,r)
def A(x1,y1,x2,y2,dash=False): return L(x1,y1,x2,y2,2,dash,True)
def flow(items,x=258,y0=130,w=300,h=62,gap=34):
    e=[]; y=y0
    for i,(lab,num) in enumerate(items):
        e+=B(x,y,w,h,lab,num)
        if i<len(items)-1: e+=A(x+w/2,y+h,x+w/2,y+h+gap)
        y+=h+gap
    return e
def hexagon(cx,cy,r,lab=''):
    pts=' '.join(f"{cx+r*math.cos(math.pi/3*k):.1f},{cy+r*math.sin(math.pi/3*k):.1f}" for k in range(6))
    return [f'<polygon points="{pts}" fill="white" stroke="black" stroke-width="2"/>']+([T(cx,cy+5,lab,13)] if lab else [])
def prism(x,y,s=70):
    return P(f"M{x},{y+s} L{x+s/2},{y} L{x+s},{y+s} Z",fill='white')
def detrow(x,y,n,w=24,gap=6,lit=()):
    e=[]
    for i in range(n):
        e+=[f'<rect x="{x+i*(w+gap)}" y="{y}" width="{w}" height="{w}" fill="{"black" if i in lit else "white"}" stroke="black" stroke-width="2"/>']
    return e
def f1():
    e=B(300,120,216,70,'CONTROL LAYER',700)
    e+=B(70,330,200,90,'LIGHT-DECODED\nHYBRID CORE',100)+B(308,330,200,90,'MULTI-LANE\nTHREE-WAY\nCONVERTER BODY',300)+B(546,330,200,90,'ENERGY CONVERSION\nAND RECAPTURE',500)
    for cx in (170,408,646): e+=A(408,190,cx,328)
    e+=A(270,375,306,375)+A(508,375,544,375)
    e+=B(70,520,676,70,'COMPUTING PACKAGE, PATHS, CABLES AND ENCLOSURES (incorporated applications)',20)
    for cx in (170,408,646): e+=L(cx,420,cx,518,2,True)
    e+=[T(408,660,'SYSTEM 10',16,b=True)]; save(1,e)
def f2():
    e=B(70,200,200,80,'INSTRUCTION\nSTORE',102)+B(70,400,200,70,'FREQUENCY\nRANKING',108)+B(560,280,190,90,'DECODE\nSTAGE',110)
    e+=P("M270,220 C380,220 450,260 560,300",arrow=True)+[T(415,215,'SHORTER PATH 104',13)]
    e+=P("M270,265 C330,500 520,520 560,345",arrow=True)+[T(420,520,'LONGER PATH 106',13)]
    e+=A(170,400,170,282)+[T(180,350,'frequent ops → 104',12,'start')]; save(2,e)
def f3():
    e=[]
    for i in range(8): e+=B(80,140+i*70,120,46,f'COLOR {i+1}',None,12)
    e+=[T(140,720,'... M COLOR SOURCES 112',13)]
    e+=B(300,300,170,150,'SELECTOR\nlights k of M',114)
    for i in range(8): e+=L(200,163+i*70,298,375,1)
    e+=A(470,375,600,375)+[T(535,365,'BEAM 116',12)]
    e+=B(600,330,150,90,'k lit colors\n(e.g. 2 of 16)',None)
    e+=[T(408,800,'identifiers = C(M, k)',15)]; save(3,e)
def f4():
    e=A(60,300,190,300)+[T(110,290,'beam 116',12)]+prism(190,250,110)+[T(245,390,'DISPERSIVE ELEMENT 118',12)]
    for k in range(6): e+=L(300,300,520,180+k*48,1,False,True)
    e+=[f'<g transform="rotate(90 545 300)">']+detrow(395,288,8,lit=(2,5))+['</g>']+[T(600,175,'DETECTOR ROW 120',12,'start')]
    e+=flow([('THRESHOLDS',122),('COUNT CHECK: exactly k lit?',124)],x=470,y0=560,w=280,h=56,gap=30)
    e+=B(90,640,250,56,'RE-REQUEST (wrong count)',126)+A(470,670,342,668)
    e+=B(470,790,280,56,'DECODED OPERATION',128)+A(610,732,610,788)+A(560,430,610,558); save(4,e)
def f5():
    e=B(258,110,300,60,'DECODED OPERATION',128)+B(120,230,576,520,'',None,dash=True)+[T(408,255,'EXECUTION UNIT 130',14,b=True)]
    items=[('SPLIT OVERSIZE / GROW UNDERSIZE',132),('ADD  SUBTRACT  MULTIPLY  DIVIDE',134),('DIVIDE BY ZERO → 0 (defined)',136),('THREE-WAY COMPARE → LOWER / EQUAL / HIGHER JUMP',138),('LOAD / STORE',140)]
    for i,(l,n) in enumerate(items): e+=B(160,280+i*90,496,62,l,n,12)
    e+=A(408,170,408,228); save(5,e)
def f6():
    e=A(80,300,230,300)+[T(150,290,'incoming value',12)]+B(230,250,180,100,'COMPARE',144)+B(500,250,200,100,'HOLD-UNTIL-CHANGE\nREGISTER',142)
    e+=A(410,300,498,300)+[T(455,290,'differs?',12)]+A(600,350,600,460)+B(500,460,200,70,'FIRE ON CHANGE',146)
    e+=P("M600,250 C600,180 320,180 320,248",arrow=True)+[T(460,175,'held value',12)]
    e+=[T(408,640,'unchanged value: no update, no write energy',14)]; save(6,e)
def f7():
    e=B(318,358,180,140,'CORE',100)
    for k in range(8):
        a=2*math.pi*k/8; x=408+260*math.cos(a); y=428+260*math.sin(a)
        e+=C(x,y,26)+[T(x,y+5,f'S{k+1}',12)]+A(x-(x-408)*0.12,y-(y-428)*0.12,408+(x-408)*0.42,428+(y-428)*0.42)
    e+=[T(408,130,'TIMED SOURCES 150 (ring)',14)]
    e+=B(120,780,576,110,'SLOT SCHEDULE 152:  S1 | S2 | S3 | ... (different or smaller slots)\nAMOUNT 154 per source (larger or smaller)',None,13); save(7,e)
def f8():
    e=[]
    e+=L(80,250,700,560,2,False,True)+L(80,560,700,250,2,False,True)+C(390,405,22,dash=True)+[T(420,380,'PREDICTED OVERLAP 156',12,'start')]
    e+=[f'<rect x="370" y="440" width="40" height="80" fill="black"/>']+[T(390,545,'OPAQUE 158',12)]
    e+=L(470,300,520,250,4)+[T(530,245,'DEFLECTING 160',12,'start')]
    e+=prism(560,620,90)+[T(605,735,'REVERSE PRISM / LENS 162',12)]; save(8,e)
def f9():
    e=C(408,480,40)+[T(408,485,'170',13,b=True)]
    for k in range(12):
        a=2*math.pi*k/12; x=408+300*math.cos(a); y=480+300*math.sin(a)
        e+=L(408+40*math.cos(a),480+40*math.sin(a),x-18*math.cos(a),y-18*math.sin(a))+R(x-16,y-16,32,32)
    e+=[T(408,130,'MASTER PULSED SOURCE 170, EQUAL-LENGTH SPOKES 172',14),T(408,860,'RECEIVERS 174 with HOLD-UNTIL-CHANGE DESKEW 176; LEARNED OFFSETS 178',13)]; save(9,e)
def f10():
    e=B(328,380,160,120,'PROCESSOR SITE\n(core 100)',20)
    for k in range(10):
        a=2*math.pi*k/10; x=408+230*math.cos(a); y=440+230*math.sin(a); e+=R(x-22,y-30,44,60)
    e+=[T(408,160,'MEMORY TOWERS 32 (radial)',13)]
    e+=B(70,760,160,70,'SHUTTERS /\nCYCLER',180)+B(250,760,160,70,'ONE-WINDOW-\nEARLY GATE',182)+B(430,760,150,70,'SPARE\nLANES',184)+B(600,760,150,70,'FANLESS\nCOOLING',186); save(10,e)
def f11():
    e=[]; L_=[('HYBRID PUMP (heat + electric)',188),('SPIRAL CHANNEL, PUMP, GAUGE, TRAPS',190),('FLOOD-GATE MEDIA (gas/liquid/solid/powder)',192),('REPLACEMENT CHECKS, ONE PER CHANNEL',194),('LOCAL FALLBACK FROM HELD VALUES',196)]
    for i,(l,n) in enumerate(L_): e+=B(150,140+i*130,516,80,l,n)
    save(11,e)
def f12():
    e=B(300,110,216,70,'CONTROL LAYER',700)+B(130,300,556,70,'HYPERVISOR LAYER',200)
    for i in range(4): e+=B(150+i*135,440,115,70,f'GUEST',202)
    for i in range(4): e+=B(150+i*135,580,115,60,'vCORE',204,12,dash=True)
    e+=B(130,720,556,70,'CORE 100 + CONTAINMENT',206)+A(408,180,408,298)
    e+=[T(408,850,'cross-guest access: trapped and denied',14)]; save(12,e)
def f13():
    e=flow([('UNIT IDLE?',212),('DECISION: backfill value vs leakage',210)],y0=140)
    e+=B(80,420,250,70,'LEAVE ON + BACKFILL',None)+B(486,420,250,70,'GATE OFF',None)+B(283,560,250,70,'MIXED ADAPTIVE',None)
    e+=A(408,288,205,418)+A(408,288,611,418)+A(408,288,408,558)+B(80,720,250,70,'BACKFILL QUEUE',214)+A(205,718,205,492); save(13,e)
def f14(): save(14,flow([('RULE DEFINITIONS (core, converter, control)',220),('MACHINE PROOF CHECK',222),('ALL PROOFS PASS?',None),('BUILD GATE',224),('MEASURE PHYSICAL PERFORMANCE',None)]))
def f15():
    e=B(110,220,596,420,'',None,r=30)+[T(408,200,'HOUSING 302',13)]
    labs=['ADC 306','DAC 308','SerDes 310']
    for i in range(9): e+=B(150,250+i*42,516,32,f'LANE 304  —  {labs[i%3]}',None,12)
    e+=A(40,430,108,430)+[T(60,415,'312',13)]+A(708,430,776,430)+[T(750,415,'314',13)]; save(15,e)
def f16():
    e=[]; labs=['A','D','S']; k=0
    for r_ in range(6):
        for c_ in range(6):
            cx=200+c_*78+(39 if r_%2 else 0); cy=250+r_*68; e+=hexagon(cx,cy,42,labs[k%3]); k+=1
    e+=[T(408,760,'A = analog-to-digital 306   D = digital-to-analog 308   S = SerDes 310',13)]; save(16,e)
def f17():
    e=B(60,280,140,70,'INPUT\nSIGNAL',320)+prism(250,260,110)+[T(250,400,'EO CRYSTAL/PRISM 322',12,'end')]+A(200,315,262,315)
    for k in (0,2,4): e+=L(330,315,560,200+k*50,1,False,True)
    e+=[T(450,230,'BEAM 324',12)]+[f'<g transform="rotate(90 590 300)">']+detrow(470,288,8,lit=(3,))+['</g>']+[T(625,200,'DETECTOR ROW 326',12,'start')]
    e+=B(560,560,190,60,'DIGITAL VALUE',328)+B(60,520,180,70,'TIMED PULSES',330)+A(240,555,330,380)+A(655,430,655,558)+A(560,600,522,690)
    e+=B(300,680,220,70,'HOLD-UNTIL-CHANGE',332)+B(560,680,190,70,'LEVEL DOTS',334)+A(655,622,655,678); save(17,e)
def f18():
    e=B(80,200,180,70,'PULSE SOURCE',340)+B(330,360,200,90,'SEMICONDUCTOR\nGATE',342)+A(170,270,380,358)
    e+=A(80,405,328,405)+[T(150,395,'input',12)]+A(530,405,700,405)+B(560,480,180,60,'SAMPLE',344); save(18,e)
def f19():
    e=[]
    for i,a in enumerate((1,2,4,8)): e+=B(80,180+i*110,160,70,f'SOURCE ×{a}',350 if i==0 else None)+A(240,215+i*110,380,400)
    e+=[T(160,640,'AMOUNTS 352',12)]+B(380,360,140,80,'COMBINER',354)+B(560,360,90,80,'DET.',356)+A(520,400,558,400)+A(650,400,740,400)+[T(700,385,'358',13)]; save(19,e)
def f20():
    e=B(80,200,240,80,'CONVERTER BODY',300)+B(480,200,240,80,'OUTPUT MONITOR',360)+A(320,240,478,240)
    e+=B(300,400,216,80,'CONTROL LAYER',700)+A(600,282,450,398)+B(80,600,240,70,'CORRECTION',362)+A(330,480,200,598)
    e+=B(480,600,240,70,'WARM-UP',364)+B(300,760,216,70,'HEAT RECAPTURE',366)+A(200,282,408,758,True); save(20,e)
def f21():
    e=B(60,200,170,80,'SPLITTING\nCONVERTER',370)+B(320,200,170,80,'GATE',372)+B(580,200,170,80,'REINSTATER',374)
    e+=A(230,220,318,220)+A(230,240,318,240)+A(230,260,318,260)+A(490,240,578,240)
    e+=prism(120,500,110)+P("M520,610 L575,500 L630,610 Z",fill='white')+[T(175,640,'PRISM 376',12),T(575,640,'REVERSED PRISM 378',12)]
    for k in range(4): e+=L(230,555,520,520+k*20,1,False,True)
    e+=B(330,700,160,60,'GATE',372); save(21,e)
def f22():
    e=[T(408,140,'BURST / VOLLEY SCHEDULE 380',14)]
    for i in range(6):
        y=220+i*80; e+=L(120,y,700,y,1)+[T(100,y+5,f'lane {i+1}',12,'end')]
        for j in range(4): x=150+((i*37+j*130)%520); e+=[f'<rect x="{x}" y="{y-12}" width="30" height="24" fill="black"/>']
    save(22,e)
def f23():
    e=R(60,380,180,40)+P("M240,380 L520,330 L520,470 L240,420 Z")+[T(380,320,'GRADED-INDEX TAPER 390',12)]
    e+=P("M600,330 Q640,400 600,470 Q560,400 600,330 Z",fill='white')+[T(600,500,'LENS 392',12)]+A(520,400,700,400); save(23,e)
def f24():
    e=B(80,160,280,100,'ANALOG FRONT (reduced)\nsteering + pulses + detectors',396)+A(360,210,460,210)
    e+=B(460,160,280,100,'LANES ADDED →\nLARGER CONVERTER',304)
    e+=B(270,400,280,90,'LANES MATCHED →\nMORE EFFICIENT',None); save(24,e)
def f25():
    e=flow([('HEAT SOURCE (core, converter, rack)',502),('PHASE-CHANGE STORE',504),('THERMOELECTRIC HARVESTER',506),('SINK',508)])
    e+=B(600,300,170,70,'LEDGER',510)+B(600,450,170,70,'CONTROL\nLAYER',700)+A(685,448,685,372); save(25,e)
def f26():
    e=B(120,500,240,120,'BOILING\nCHAMBER',512)+B(120,180,240,100,'CONDENSER',514)+A(200,498,200,282)+A(280,282,280,498,True)
    e+=B(480,330,240,120,'ICE STORE\n(refreeze)',516)+A(362,560,478,420); save(26,e)
def f27():
    e=[T(408,120,'SKY',16)]+[f'<rect x="150" y="360" width="516" height="24" fill="black"/>']+[T(408,410,'RADIATIVE SKIN 520',13)]
    for x in range(200,640,80): e+=A(x,355,x+30,170)
    e+=B(283,520,250,90,'ICE STORE',516)+A(408,388,408,518)+[T(408,700,'night refreeze scheduled by control layer 700',13)]; save(27,e)
def f28():
    e=B(60,360,150,80,'LASER',530)+R(210,385,370,30)+[T(395,375,'CHAMBERED CABLE 532',12)]
    for x in (280,400,520): e+=chamber(x,400,40,50)
    e+=B(590,360,170,80,'PV\nCONVERTER',534)+B(590,520,170,60,'DATA',536)+A(675,442,675,518); save(28,e)
def f29():
    e=A(80,250,250,380)+[T(120,230,'SUNLIGHT 540',12)]+prism(250,330,120)+[T(310,470,'PRISM 542',12)]
    e+=A(370,390,520,300)+A(370,400,520,500)+B(520,260,180,70,'CELL A',544)+B(520,470,180,70,'CELL B',546)
    e+=B(520,660,180,70,'STORE',548)+A(610,542,610,658); save(29,e)
def f30():
    e=B(150,250,516,120,'VEHICLE OR CARRIER',552)+C(260,420,50)+C(560,420,50)+B(300,560,220,80,'MOTOR-\nGENERATOR',550)+A(410,470,410,558)
    e+=B(300,720,220,70,'STORE',548)+A(410,642,410,718); save(30,e)
def f31():
    e=flow([('ELECTROLYSER',560),('HYDROGEN STORE',562),('FUEL CELL',564)],y0=150)
    e+=B(560,520,190,90,'CATALYTIC\nBODY (combustion\nwhere it remains)',566); save(31,e)
def f32():
    e=B(80,360,180,90,'INNER DOOR',570)+R(260,390,300,30)+[T(410,380,'SUPERCONDUCTING SEGMENT 572',12)]
    e+=B(310,520,200,80,'COLD STAGE',574)+A(410,518,410,422)+B(580,360,160,90,'PART',None)+A(560,405,578,405); save(32,e)
def f33():
    rows=['gravity/flow','generator/motor','combustion','battery/fuel cell','laser','photovoltaic','resistive','thermoelectric','heat engine','recapture','conduction','convection','radiative','friction','tension','phase change','magnetic/radio']
    e=[T(408,110,'CONTROL LAYER 700: one loop per route (sensor → action)',14)]
    for i,r_ in enumerate(rows): e+=R(120,135+i*44,576,36)+[T(140,159+i*44,r_,12,'start'),T(420,159+i*44,'sensor → learn → act',12,'start')]
    save(33,e)
def f34():
    e=flow([('STAGE INPUT',None),('USED',None),('UNUSED REMAINDER',580),('RECAPTURE ≤ REMAINDER',None)])
    e+=[T(408,620,'closed loop: output ≤ input; outside input makes up losses',14)]; save(34,e)
def f35():
    labs=['METALS','SEMIS / CRYSTALS / GLASS','POLYMERS / COMPOSITES','SUPERCONDUCTORS','LIQUIDS','GASES','PLASMAS','GELS / FOAMS / AEROGELS','PHASE-CHANGE MEDIA','ORGANIC / BIOLOGICAL']
    e=[]
    for i,l in enumerate(labs): e+=B(110+(i%2)*310,150+(i//2)*130,286,90,l,None)
    save(35,e)
def f36(): save(36,flow([('FETCH (shorter path if frequent)',102),('COLOR IDENTIFIER (k of M)',116),('DISPERSE TO DETECTOR ROW',120),('COUNT CHECK → re-request if wrong',124),('EXECUTE BY RULES',130),('HOLD-UNTIL-CHANGE WRITE',142)],h=58,gap=30))
def f37():
    e=[T(408,110,'OUTSIDE SOURCE 596 (outlet / rack feed / dock / campus tie)',14)]+R(208,130,400,50)
    labs=['CABLE SEGMENT','SUPERUNIT CELL','LIGHT SOURCE','REGISTERS','CONTROL / STOP','CARRIER']
    for i,l in enumerate(labs):
        x=70+i*115
        e+=A(408,180,x+50,300)+R(x,300,100,90,l,11)+R(x+20,410,60,50,'STORE',10)+[T(x+50,480,'592',11)]+A(x+50,410,x+50,390)
    e+=[T(408,560,'each unit: OWN POWER UNIT 590 + PLUG-IN 594 to source 596',14)]
    e+=hose(120,696,700)+[T(408,660,'chambered cable: a store at each segment feeds its emitters and links',13)]
    for k in range(5): e+=R(150+k*120,740,40,30)
    e+=[T(408,800,'segment stores 592',12)]; save(37,e)
def f38(): save(38,flow([('SOURCE AVAILABLE? charge store (and from harvest)',596),('HOLD; LEDGER 598 records stored energy',598),('DIP / PEAK / UNPLUGGED? release to unit',592),('RECAPTURE ≤ UNUSED REMAINDER',None),('DELIVERED = STORED × η (< STORED)',None)],h=60,gap=32))
def f39():
    e=B(318,420,180,90,'SPARK SOURCE',600)+[T(408,400,'flint/steel · pyrophoric alloy · pyrite · piezo · pyro',12)]
    e+=B(60,160,200,70,'LIGHT',604)+B(308,160,200,70,'RECAPTURED HEAT',606)+B(556,160,200,70,'LOCAL STORE\npocket-trigger',592)
    e+=B(308,280,200,60,'THERMAL ACTUATOR',608)+A(408,230,408,280)+A(160,230,360,420)+A(408,340,408,420)+A(656,230,456,420)
    e+=[T(408,145,'TRIGGER 602',14)]
    e+=B(60,620,200,80,'IGNITE FUEL\n(body / reformer)',None)+B(308,620,200,80,'MEASURE\n(prism → detector row)',None)+B(556,620,200,80,'CONVERT\n(to local store)',None)
    e+=A(408,510,160,620)+A(408,510,408,620)+A(408,510,656,620)+[T(408,600,'USES 610',14)]
    e+=B(258,780,300,70,'SPARK LEDGER 612\nout ≤ consumed chem + trigger',None); save(39,e)
def f40():
    e=B(80,300,140,80,'SPARK',600)+A(220,340,330,340)+prism(380,340,80)+[T(380,450,'DISPERSIVE ELEMENT 118',12)]
    e+=A(430,340,520,340)+detrow(520,300,8)+[T(640,420,'DETECTOR ROW 120',12)]
    e+=B(258,560,300,70,'EMISSION SPECTRUM → materials present',None)+A(640,380,408,560)
    e+=B(258,700,300,70,'SPARK LEDGER 612 · replacement count',None)+A(408,630,408,700); save(40,e)
def f41():
    e=[]
    for r in range(3):
        for k in range(4):
            x=120+k*90+(45 if r%2 else 0); y=200+r*80
            e+=[f'<polygon points="{x},{y-38} {x+33},{y-19} {x+33},{y+19} {x},{y+38} {x-33},{y+19} {x-33},{y-19}" fill="none" stroke="black" stroke-width="2"/>',T(x,y+5,'cell',11)]
    e+=[T(300,110,'CELLS 632 IN HONEYCOMB · COOLANT 634 IN CHAMBER WALLS',13),T(300,130,'BATTERY PACK 630',13)]
    e+=B(580,170,180,70,'POCKET BUFFER',636)+A(520,205,580,205)
    e+=B(580,300,180,70,'THERMAL HOLD LOOP',638)+A(520,320,580,335)
    e+=B(100,520,220,70,'LIGHT-READ MONITOR\ncolour lane per cell',640)+A(210,440,210,520)
    e+=A(320,555,400,555)+prism(450,555,70)+A(500,555,560,555)+detrow(560,520,6)+[T(640,610,'118 → 120',12)]
    e+=B(300,700,220,60,'CONTROL LAYER 700',None)+A(640,600,410,700); save(41,e)
def f42():
    e=[]
    names=[('SNAP-THROUGH','bistable'),('BIMETAL / SMA','self-moving'),('FLEXURE','one piece'),('MAGNETIC DETENT',''),('FLOW FLAP','exhaust only'),('RATCHET / PAWL','one-way')]
    for i,(a,b) in enumerate(names):
        x=60+(i%3)*250; y=160+(i//3)*230
        e+=B(x,y,200,90,a+('\n'+b if b else ''),None)
    e+=B(160,640,500,90,'LAYERS: laminate · bimetal/trimetal · composite · graded\nLINING: spreader · light coating · liquid-metal contact',None)
    e+=[T(408,130,'LATCH 660',14)]; save(42,e)
def f43():
    e=B(300,120,220,80,'BISTABLE LATCH',662)+[T(410,105,'moved by heat · light · flow · contact',12)]
    e+=B(40,330,170,80,'POCKET STORE',592)+B(230,330,170,80,'STRIKER → SPARK',664)+B(420,330,170,80,'POLARIZER GATE',666)+B(610,330,170,80,'CONTACT (no drop)',668)
    for x in (125,315,505,695): e+=A(410,200,x,330)
    e+=B(260,520,300,80,'DIODES 670\nelectrical · optical isolator · thermal',None)+A(695,410,410,520)
    e+=B(260,680,300,70,'LEDGER: out ≤ in (no gain)',None)+A(410,600,410,680); save(43,e)
def f44():
    e=[f'<rect x="40" y="260" width="740" height="200" fill="none" stroke="black" stroke-width="3"/>']
    zs=[(40,'SUCTION',680),(200,'VALVE',686),(260,'HARD VACUUM',682),(460,'VALVE',686),(520,'IONIZED AIR',684),(720,'SUCTION',680)]
    for x,t,n in zs:
        w=60 if t=='VALVE' else (160 if x<200 else (200 if t=='HARD VACUUM' else (200 if t=='IONIZED AIR' else 60)))
        e+=B(x,260,w,200,t,n)
    e+=[T(410,230,'CABLE / UNIT CHAMBERS',14)]+A(70,520,70,460)+A(750,520,750,460)+[T(410,560,'suction at several points · hard vacuum for light paths and stores · ion wind at ~1 atm',12)]
    e+=B(300,620,220,70,'RESERVOIR',688)+A(410,620,410,460); save(44,e)
def f45():
    e=B(260,100,300,60,'CONTROL LAYER 700',None)+B(260,200,300,60,'PUMP DOWN RESERVOIR 688',None)+A(410,160,410,200)
    e+=B(260,300,300,60,'POCKET-TRIGGER BURST via VALVES 686',None)+A(410,260,410,300)
    e+=B(260,400,300,80,'ZONE RULES: no HV near breakdown minimum\nno ignition with hydrogen · ozone limit',None)+A(410,360,410,400)
    e+=B(260,530,300,70,'LEDGER: flow work ≤ pump + emitter',None)+A(410,480,410,530)
    e+=B(260,650,300,60,'HEAT → RECAPTURE (capped)',None)+A(410,600,410,650); save(45,e)
def f46():
    e=B(60,140,300,120,'FOAM-CORE PANEL\nin hard-vacuum zone',692)+B(460,140,300,120,'OPEN-CELL METAL FOAM\n+ coolant (suction zone)',694)
    e+=B(60,380,300,140,'FOAMING PUMP\nair + liquid → mesh → bubble cells',696)
    e+=B(460,380,300,140,'BATTERY PACK 630\nsurrounded by foam',690)+A(360,450,460,450)
    e+=B(160,640,500,80,'liquid foam only at ~1 atm · away from ionizers\nclear foam diffuses test light (not signal paths)',None)
    e+=[T(410,110,'FOAMS 690',14)]; save(46,e)
def f47():
    e=[f'<line x1="60" y1="400" x2="760" y2="400" stroke="black" stroke-width="3"/>',T(410,140,'RACK / CABLE FACE WITH POCKETS 720',14)]
    labs=[('EMPTY',0),('FILLED',1),('FILLED + SEALED',2),('SOLID',3),('OUT-POCKET CELL 632',4)]
    for i,(t,k) in enumerate(labs):
        x=120+i*140
        if k<4:
            e.append(f'<path d="M{x-45},400 A45,45 0 0,0 {x+45},400" fill="{"black" if k==3 else "none"}" stroke="black" stroke-width="2"/>')
            if k in (1,2):
                for yy in (412,424,436): e.append(f'<line x1="{x-38}" y1="{yy}" x2="{x+38}" y2="{yy}" stroke="black" stroke-width="1"/>')
            if k==2: e.append(f'<line x1="{x-45}" y1="400" x2="{x+45}" y2="400" stroke="black" stroke-width="6"/>')
        else:
            e.append(f'<path d="M{x-45},400 A45,45 0 0,1 {x+45},400" fill="none" stroke="black" stroke-width="2"/>')
        e.append(T(x,520 if k<4 else 330,t,11))
    e+=B(210,620,400,80,'heat buffer · insulation (vacuum) · battery seat\nhalf sphere = 2× area over footprint',None); save(47,e)
def f48():
    e=[T(410,90,'VORTEX ELEMENTS 730',14)]
    for i,t in enumerate(['SWIRL ELEMENT','SHEDDING METER','CYCLONE','VORTEX TUBE\n(cold / hot → recapture)','VORTEX-RING BURST']):
        e+=B(40+(i%3)*260,120+(i//3)*130,220,90,t,None)
    e+=[T(410,420,'COOLING METHODS FROM ROCKETRY AND HEAT SHIELDS',14)]
    for i,t in enumerate(['REGENERATIVE WALL','TRANSPIRATION / FOAM WALL','HEAT-SHIELD SKIN\nhoneycomb filled cells','SPACE RADIATOR']):
        e+=B(40+(i%2)*400,450+(i//2)*130,340,90,t,None)
    e+=B(210,730,400,50,'no energy gain: vortex moves and separates energy',None); save(48,e)
def f49():
    e=[T(410,90,'STRUCTURES',14)]
    items=[('GRADED SPREADER\nAlN + Cu pillars + BAs skin',740),('PCM IN METAL FOAM',742),('GRADED FOAM WALL',744),('LAMINATED LATCH\nwith lining',None),('METASURFACE → DETECTOR ROW',746),('THERMAL / ACOUSTIC / EM\nMETAMATERIAL SKINS',None)]
    for i,(t,n) in enumerate(items): e+=B(60+(i%2)*380,130+(i//2)*190,320,110,t,n)
    e+=B(210,720,400,50,'effective k between series and parallel bounds',None); save(49,e)
def f50():
    e=[T(410,90,'ACCELERATOR PRINCIPLES (low power)',14)]
    items=[('RESONANT CAVITY\nrelease at pocket trigger',750),('FOCUSING / STEERING LENS\nion-wind flow',752),('BUNCHER\npulses or bursts',754),('SUPERCONDUCTING CAVITY\non cold stage',None)]
    for i,(t,n) in enumerate(items): e+=B(60+(i%2)*380,140+(i//2)*200,320,120,t,n)
    e+=B(160,580,500,80,'outside facilities: ion implantation, beamline testing\nof the structures (making / measuring)',None)
    e+=B(210,710,400,50,'ledger: cavity out ≤ stored; focusing adds no energy',None); save(50,e)
def f51():
    e=[T(410,90,'BAIT LAYER 760 OF CONTROL LAYER 700',14)]
    items=['DECOY CREDENTIALS','DECOY DATA','DECOY SERVICES / TARPITS','DECOY HARDWARE PORTS','DECOY LIGHT LANES','DECOY MEMORY REGIONS','DECOY ENERGY POCKETS','MARKED LIST (legit not flagged)']
    for i,t in enumerate(items): e+=B(60+(i%2)*380,130+(i//2)*150,320,90,t,762 if i<7 else None)
    e+=B(210,740,400,40,'placed across cables, units, racks, stores, core',None); save(51,e)
def f52():
    e=B(260,100,300,60,'BAIT 762 TOUCHED',None)
    steps=['RECORD BEHAVIOR','FINGERPRINT (timing · sequence · spread)','ISOLATE IN ENCLOSURE · STAMP · FOLLOW','EXPOSE TO OWNER','ROTATE / FADE BAITS']
    for i,t in enumerate(steps):
        y=200+i*100; e+=B(220,y,380,60,t,None)+A(410,y-40,410,y)
    e+=B(220,720,380,50,'defensive only: no action outside the system',None); save(52,e)
def f53():
    e=[f'<rect x="330" y="130" width="160" height="560" fill="none" stroke="black" stroke-width="3"/>',T(410,115,'STACK CHANNEL 770',13)]
    e+=A(410,650,410,170)+[T(410,420,'warm air rises',11)]
    e+=B(80,600,200,70,'LOW INLET\nwind side',772)+A(280,635,330,635)
    e+=B(540,140,200,70,'HIGH OUTLET\nlee side',774)+A(490,175,540,175)
    e+=B(540,300,200,70,'VENT FLAPS (self-moving)',776)+B(80,300,200,70,'PRESSURE-RELIEF FLAP',778)
    e+=B(540,460,200,80,'THERMOSIPHON LOOP\nno pump',780)
    e+=B(160,730,500,50,'moves air only from existing differences; fan backup kept',None); save(53,e)
def f54():
    e=[T(410,90,'NOSE-LIKE INLET 790',14)]
    st=[('HAIR ARRAY',792),('CILIA CONVEYOR',794),('STICKY TRAP',796),('SWIRL CHANNEL (warm/humidify)',798),('SENSOR ARRAY',800),('PURGE BURST',802)]
    for i,(t,n) in enumerate(st):
        x=60+i*120; e+=B(x,180,110,120,t,n)
        if i<5: e+=A(x+110,240,x+120,240)
    e+=A(30,240,60,240)+[T(40,225,'air in',11)]
    e+=A(495,300,410,450)+B(260,450,300,80,'CONTROL LAYER 700',None)
    e+=B(80,620,660,80,'workload placement · safety alarms · bait layer 760',None)+A(410,530,410,620); save(54,e)
def f55():
    e=B(40,120,200,80,'OUTSIDE SOURCE',816)
    e+=[f'<rect x="300" y="260" width="460" height="300" fill="none" stroke="black" stroke-width="3"/>',T(530,250,'CHAMBER / CABLE / BOARD WALL',12)]
    e+=B(260,140,140,60,'TX',810)+A(240,160,260,170)
    e+=A(330,200,330,300)+[T(345,250,'link 814 (short gap)',11)]
    e+=B(320,300,140,60,'RX',812)+B(520,300,200,60,'LOCAL STORE',None)+A(460,330,520,330)
    e+=B(320,440,140,60,'TX',810)+B(560,440,140,60,'RX',812)+A(460,470,560,470)
    e+=B(160,640,500,60,'CONTROL LAYER 700: power caps · loss heat reuse',None); save(55,e)
def hexa(cx,cy,r):
    import math
    pts=' '.join(f'{cx+r*math.cos(math.radians(60*k+30)):.0f},{cy+r*math.sin(math.radians(60*k+30)):.0f}' for k in range(6))
    return f'<polygon points="{pts}" fill="none" stroke="black" stroke-width="3"/>'
def f56():
    e=[T(410,80,'UNIFIED CELL 820',14),hexa(200,260,130)]
    for i,t in enumerate(['core/converter lanes','chamber + store','vents · zones','foam · pockets · swirl','nose inlet · power link','bait · agent']): e.append(T(200,195+i*26,t,11))
    for (x,y) in [(520,200),(580,235),(520,270),(580,305),(640,270),(640,200)]: e.append(hexa(x,y,36))
    e+=[T(580,140,'tiled: board / rack / room',12)]+A(340,260,470,250)
    e.append(hexa(560,440,16)); e+=[T(560,480,'shrunk: chip / board',12)]+A(320,360,540,430)
    e+=B(120,560,580,90,'SCALING RULES 822: S/V and R ∝ 1/L · stack ∝ h · shedding ∝ 1/D · gap ∝ size',None)
    e+=B(160,700,500,50,'folded back into each arrangement at chosen size and shape',None); save(56,e)
def f57():
    e=[f'<rect x="60" y="130" width="300" height="200" fill="none" stroke="black" stroke-width="3"/>',T(210,120,'PRESSURIZED CHAMBER / CAPSULE',12)]
    e+=B(90,170,240,120,'FIELD COMPRESSION STORE',830)
    e+=B(440,170,220,120,'PULSE COMPRESSOR',832)+A(360,230,440,230)
    e+=B(440,400,220,90,'LOW-LOSS PATH',834)+A(550,290,550,400)
    e+=B(90,400,240,90,'POLARITY REVERSER (+ / −)',836)+A(440,445,330,445)
    e+=B(110,600,600,60,'energy out ≤ energy in · losses recovered as heat',None); save(57,e)
def f58():
    e=[T(410,90,'BREATHABLE SKIN 840',14)]
    lay=[('HYDROGEL LAYER',848),('VAPOR-PERMEABLE LIQUID-PROOF LAYER',844),('WICKING LAYER',842)]
    for i,(t,n) in enumerate(lay): e+=B(120,160+i*110,580,90,t,n)
    for x in (180,640): e+=B(x-50,500,100,60,'PORE',846)+A(x,500,x,250)
    e+=B(120,620,580,60,'UNIT / CABLE / RACK / BATTERY FACE',None)
    e+=[T(410,730,'vapor out · liquid kept out · pores open when hot',12)]; save(58,e)
def f59():
    st=['FORM TILE BODY','LAMINATE / CUT FLAPS','EMBED CHAMBERS · STORES · CELLS · FILL','POCKETS · FOAM','BREATHABLE / HYDROGEL LAYERS','HAIR · CILIA · SENSOR ARRAY','COILS / ANTENNAS','STACK / VENT PATHS','BAITS · CONTROL AGENT','SIZE BY SCALING RULES','SELF-TEST, THEN TILE']
    e=[T(410,790,'METHOD OF MAKING',14)]
    for i,t in enumerate(st):
        y=80+i*62; e+=B(200,y,420,46,t,None)
        if i: e+=A(410,y-16,410,y)
    save(59,e)
def f60():
    e=B(40,110,220,70,'SHARED ENTRY',858)+[T(150,95,'outside power + comm lines',11)]
    e+=[f'<rect x="300" y="100" width="480" height="560" fill="none" stroke="black" stroke-width="3"/>',T(540,90,'BUILDING',12)]
    e+=A(260,145,330,145)
    xs=[330,470,610]
    for i,x in enumerate(xs):
        e+=B(x,130,120,60,'RELAY',854)
        if i: e+=A(x-20,160,x,160)
    e+=B(610,250,140,60,'HOTSPOT',856)+A(670,190,670,250)
    e+=B(330,300,180,70,'RECEIVER',852)+A(390,190,390,300)
    e+=B(330,420,180,60,'SPLITTER',850)+A(420,370,420,420)
    e+=B(320,540,110,60,'DATA',None)+B(450,540,110,60,'STORE',None)+A(380,480,375,540)+A(460,480,505,540)
    e+=B(610,420,140,70,'RF HARVESTER',860)+B(610,540,140,60,'SENSORS',None)+A(680,490,680,540)
    e+=B(120,700,580,50,'harvested + data ≤ received · exposure caps',None); save(60,e)
def f61():
    e=[T(410,80,'EYE-LIKE SENSING',14)]
    for r in range(3):
        for k in range(4): e.append(hexa(90+k*44+(r%2)*22,150+r*38,22))
    e+=[T(155,280,'COMPOUND ARRAY 870',11)]
    e+=B(320,120,120,60,'IRIS',872)+B(470,120,120,60,'LENS',874)+A(440,150,470,150)
    e+=B(620,110,150,90,'LAYERED DETECTOR',876)+A(590,150,620,150)
    e+=B(620,230,150,60,'BACK REFLECTOR',878)+A(695,200,695,230)
    e+=B(60,360,300,70,'POLARIZATION + MULTI-BAND',880)+B(440,360,300,70,'INFRARED PIT',882)
    e+=B(60,490,300,70,'EYELID WIPER',884)+B(440,490,300,70,'FLUID FILM',886)+A(360,525,440,525)
    e+=B(100,640,620,60,'light lanes · core · inlets · racks · inspection in making',None); save(61,e)
for i in range(1,N+1): globals()[f'f{i}']()
open(os.path.join(D,'drawings.html'),'w').write('<!doctype html><html><head><style>@page{size:8.5in 11in;margin:0}body{margin:0}img{width:8.5in;height:11in;display:block;page-break-after:always}</style></head><body>'+''.join(f'<img src="../svg/FIG-{i:02d}.svg">' for i in range(1,N+1))+'</body></html>')
print('ok',N)
