import sys, math, os, json
sys.path.insert(0, '/workspace/legal/09-new-ideas/released-four-dec10')
from build_common import *
B='/workspace/legal/09-new-ideas/'
def hexpts(cx,cy,r,rot=30):
    return ' '.join(f'{cx+r*math.cos(math.radians(rot+60*i)):.1f},{cy+r*math.sin(math.radians(rot+60*i)):.1f}' for i in range(6))
def hexagon(cx,cy,r,rot=30,sw=1.6): return f'<polygon points="{hexpts(cx,cy,r,rot)}" stroke-width="{sw}"/>'
# ======================= DATA CENTER =======================
def dc_farm():
    s='<line x1="60" y1="420" x2="760" y2="420" stroke-width="2"/>'+T(80,410,'grade',11,'start')+lead(700,420,10314,30,-30)
    for i,x in enumerate(range(190,620,140)):
        s+=f'<rect x="{x}" y="470" width="130" height="150"/>'
        if i==0: s+=lead(x,545,10311,-50,0)
    s+=lead(400,620,10310,0,50)+'<path d="M150,470 L150,640 L670,640 L670,470" stroke-dasharray="6 4"/>'+lead(670,630,10313,40,20)
    s+='<path d="M170,460 L650,460" stroke-width="3"/>'+lead(640,460,10316,60,-10)
    s+='<rect x="170" y="420" width="480" height="40" stroke-dasharray="2 3"/>'+lead(250,440,10320,-90,-60)
    for x in range(180,650,22): s+=f'<line x1="{x}" y1="420" x2="{x}" y2="400"/><circle cx="{x}" cy="397" r="4"/>'
    s+=lead(480,398,10322,40,-50)
    for x in list(range(70,160,22))+list(range(670,760,22)): s+=f'<line x1="{x}" y1="420" x2="{x}" y2="400"/><circle cx="{x}" cy="397" r="4"/>'
    s+=lead(110,398,10323,0,-60)+T(408,720,'farm version 10701: cropland on the cover, level with the fields around it; roots stay above layer 10716',11)
    return s
def dc_nofarm():
    s='<line x1="40" y1="560" x2="780" y2="560" stroke-width="2"/>'+lead(60,560,10314,0,40)
    s+='<path d="M80,560 L200,400 L620,400 L740,560" stroke-width="2"/>'+lead(400,400,10331,0,-80)+lead(680,480,10330,50,-20)
    s+='<line x1="760" y1="400" x2="760" y2="560"/>'+arrow(760,480,760,402)+arrow(760,480,760,558)+lead(760,440,10332,20,-40)
    for x in range(230,600,60): s+=f'<polygon points="{x},400 {x},370 {x+15},355 {x+30},370 {x+30},400"/>'
    s+=lead(275,362,10333,-70,-70)
    s+='<path d="M480,400 L480,360 Q510,330 540,360 L540,400"/>'+lead(540,370,10334,60,-50)
    for i,x in enumerate(range(230,600,120)): s+=f'<rect x="{x}" y="470" width="110" height="140"/>'
    s+=lead(400,610,10310,0,50)
    s+='<path d="M300,402 L300,468" stroke-dasharray="5 4"/>'+arrow(300,420,300,466)+T(310,440,'gravity supply and drain',11,'start')
    s+=T(408,760,'no-farm version 10702: community deck raised above grade over the halls',11)
    return s
def dc_plan():
    s=''; r=55; dx=r*math.sqrt(3)
    for row in range(4):
        for col in range(5):
            cx=200+col*dx+(dx/2 if row%2 else 0); cy=260+row*r*1.5
            s+=hexagon(cx,cy,r)
    s+=lead(200,260,10311,-60,-60)+lead(200+4*dx,260+3*r*1.5,10312,60,60)+T(408,820,'hexagonal hall modules side by side with shared walls under the cover',11)
    return s
def dc_pole():
    s='<line x1="60" y1="600" x2="500" y2="600" stroke-width="2"/>'
    s+='<line x1="260" y1="600" x2="260" y2="200" stroke-width="3"/>'+lead(262,400,10371,50,0)
    s+='<circle cx="260" cy="180" r="24"/>'+lead(280,168,10372,50,-30)
    for a in range(-150,-20,25): s+=f'<line x1="{260+24*math.cos(math.radians(a)):.1f}" y1="{180+24*math.sin(math.radians(a)):.1f}" x2="{260+60*math.cos(math.radians(a)):.1f}" y2="{180+60*math.sin(math.radians(a)):.1f}" stroke-dasharray="3 3"/>'
    s+=lead(230,140,10373,-70,-30)
    s+='<path d="M260,600 L260,650 L120,650" stroke-dasharray="6 4"/>'+lead(180,650,10374,0,40)+'<rect x="60" y="630" width="60" height="40"/>'+lead(90,670,10360,0,40)+'<circle cx="150" cy="650" r="10"/>'+lead(150,660,10375,0,60)
    for i in range(3):
        for j in range(4):
            x=560+j*50+(25 if i%2 else 0); y=300+i*43
            s+=f'<circle cx="{x}" cy="{y}" r="5" fill="black"/>'
    s+=T(640,440,'hexagonal layout of poles',11)+T(640,456,'spacing = square root of 3 x reach',11)
    return s
def dc_bin():
    s='<line x1="60" y1="360" x2="760" y2="360" stroke-width="2"/>'
    s+='<rect x="420" y="160" width="100" height="520"/>'+lead(520,500,10382,50,0)
    s+='<rect x="440" y="560" width="60" height="60"/>'+lead(440,590,10383,-50,0)
    s+='<rect x="380" y="140" width="300" height="40"/>'+lead(680,160,10385,40,-20)+lead(600,140,10380,40,-40)
    s+='<path d="M120,330 L420,640" stroke-dasharray="6 4"/>'+arrow(380,600,418,638)+lead(250,465,10384,-60,40)
    s+=arrow(470,540,470,200)+lead(470,160,10381,-90,-60)+'<rect x="540" y="640" width="60" height="30"/>'+lead(600,655,10386,40,20)
    s+='<path d="M600,360 Q680,300 740,360"/>'+T(680,330,'kept earth to cover and deck',11)
    s+=T(408,760,'building: earth from the shaft and pit is kept; operating: waste enters at the bottom by gravity and is lifted',11)
    return s
def dc_net():
    s=''; pts=[]
    for j in range(5):
        for i in range(6):
            pts.append((150+i*100+(50 if j%2 else 0), 220+j*90))
    E=[]
    for a in range(len(pts)):
        for b in range(a+1,len(pts)):
            if abs(math.dist(pts[a],pts[b])-100)<12 or abs(math.dist(pts[a],pts[b])-math.hypot(50,90))<1: E.append((a,b))
    deg=[0]*len(pts)
    for a,b in E:
        if deg[a]<3 and deg[b]<3:
            s+=f'<line x1="{pts[a][0]}" y1="{pts[a][1]}" x2="{pts[b][0]}" y2="{pts[b][1]}" stroke-dasharray="7 4"/>'; deg[a]+=1; deg[b]+=1
    for x,y in pts: s+=f'<circle cx="{x}" cy="{y}" r="12" fill="white"/>'
    s+=lead(pts[7][0]+50,pts[7][1]+45,10390,40,30)+T(408,720,'towns linked by tunnels, at least three links per town; bays 10791, walkway 10792, shelters 10793 in each tunnel',11)
    return s
def dc_nolift():
    s='<line x1="40" y1="380" x2="780" y2="380" stroke-width="2"/>'
    for x,h in [(80,120),(170,200),(260,90),(350,160)]: s+=f'<rect x="{x}" y="{380-h}" width="70" height="{h}"/>'
    s+='<rect x="90" y="470" width="320" height="120"/>'+lead(410,530,10303,50,0)
    s+='<path d="M410,560 L700,560" stroke-dasharray="6 4"/>'+lead(600,560,10390,0,40)
    s+='<rect x="520" y="300" width="90" height="80"/>'+'<line x1="500" y1="380" x2="640" y2="380" stroke-width="3"/>'
    s+='<ellipse cx="565" cy="420" rx="60" ry="22"/>'+lead(625,420,10318,50,10)+arrow(565,410,565,385)+T(565,470,'inflate, lift, then fill',11)
    s+=T(408,700,'left: facility under an existing place that is not raised; right: a section raised by an inflated form in a tunnel',11)
    return s
figs_dc=[dict(title='Farm version, section',svg=dc_farm()),dict(title='No-farm version with raised community deck, section',svg=dc_nofarm()),dict(title='Plan of hexagonal hall modules',svg=dc_plan()),
 dict(title='Water path from coolers to uses',boxes=[dict(t='coolers 10740, exhaust 10741',n=10740),dict(t='condensing zone 10750 in cover or greenhouse',s='sink: cover, water store 10751, night coil 10752',n=10750),dict(t='collection pool 10760',n=10760),dict(t='treatment 10761 and manifold 10762',n=10762),dict(t='uses: coolers, town water, crops, greenhouse, poles, sale',n=10770)]),
 dict(title='Rain pole and pole layout',svg=dc_pole()),dict(title='Elevator bin at the waste factory',svg=dc_bin()),dict(title='Underground network linking towns',svg=dc_net()),dict(title='Version under an existing place, and raising a section',svg=dc_nolift()),
 dict(title='Build chain stages',boxes=[dict(t='S0: half-buried halls, soil cover, gravel-bed condensing, pool',n=10797),dict(t='S1: fully buried under farm or raised deck; greenhouse'),dict(t='S2: sink sized to latent heat; rain poles; elevator bin; cores'),dict(t='S3: tunnels between towns; shelters; no-lift and raised sections'),dict(t='S4: built and run by the work units of 64/209,179',n=10798)],notes=['each stage stays selectable as a buyer option']),
 dict(title='Method steps for building',boxes=[dict(t='survey; choose version, cover depth, raise'),dict(t='dig pit and bin shaft; keep the earth'),dict(t='build halls, coolers, condensing zone, pool'),dict(t='place cores, then kept earth as cover and deck'),dict(t='build deck or farm; factory and bin; poles; tunnels'),dict(t='commission: condensing share set to sink capacity')])]
# ======================= CRYSTAL ARRAY =======================
def unit(x,y,w,h,order,lbl=True):
    s=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" stroke-width="2"/>'
    for i,p in enumerate(order):
        yy=y+i*h/len(order)
        if i: s+=f'<line x1="{x}" y1="{yy:.1f}" x2="{x+w}" y2="{yy:.1f}" stroke-width="0.8"/>'
        if lbl: s+=T(x+w/2,yy+h/len(order)/2+4,p,11)
    return s
def cx_pairs():
    s=unit(120,200,200,160,'VMGC')+unit(120,370,200,160,'VMGC')+T(220,570,'same direction',12)
    s+=unit(480,200,200,160,'VCMG')+unit(480,370,200,160,'GMCV')+T(580,570,'reversed (mirror)',12)
    s+='<line x1="100" y1="365" x2="340" y2="365" stroke-dasharray="4 3"/>'+lead(340,365,10216,40,-20)
    for k in range(4): s+=f'<line x1="{500+k*50}" y1="340" x2="{500+k*50}" y2="390" stroke-width="2.4"/>'
    s+=lead(650,390,10220,50,30)+lead(320,280,10210,50,-30)
    s+=T(408,640,'M memory, G accelerator, C core, V converter (part layers 10612); bridges 10620 join layers across the joint',11)
    return s
def cx_stack():
    s=''
    for i in range(10): s+=f'<rect x="300" y="{160+i*60}" width="200" height="52" stroke-width="1.8"/>'
    s+=lead(500,200,10225,50,-30)+'<line x1="200" y1="150" x2="200" y2="760" stroke-width="2"/>'
    for i in range(10): s+=f'<line x1="200" y1="{186+i*60}" x2="300" y2="{186+i*60}"/>'
    s+=lead(200,400,10226,-50,0)+T(408,820,'each unit fed in parallel by the equal-length manifold',11)
    return s
def cx_hexplan():
    s=''; r=48; dx=r*math.sqrt(3); lab='MGCVGMCVMGCVGMCV'
    k=0
    for row in range(4):
        for col in range(4):
            cx=230+col*dx+(dx/2 if row%2 else 0); cy=280+row*r*1.5
            s+=hexagon(cx,cy,r)+T(cx,cy+5,lab[k],13); k+=1
    s+=lead(230,280,10230,-60,-60)+lead(230+3*dx,280+3*1.5*r,10231,60,60)+T(408,760,'single-function units packed and linked so any process reaches any part',11)
    return s
def cx_coupler():
    s='<rect x="120" y="300" width="250" height="300" stroke-width="2"/><rect x="450" y="300" width="250" height="300" stroke-width="2"/>'
    s+='<rect x="370" y="400" width="20" height="100" fill="black"/>'+'<rect x="430" y="400" width="20" height="100" fill="black"/>'+lead(380,400,10241,-40,-60)
    s+='<rect x="390" y="420" width="40" height="60" stroke-dasharray="3 2"/>'+lead(410,480,10243,0,80)
    s+='<rect x="355" y="390" width="10" height="120"/>'+lead(360,510,10244,-60,60)
    s+='<path d="M120,610 L700,610" stroke-width="4"/>'+lead(600,610,10250,40,30)+T(408,720,'magnetized pads on a replaceable mount, gel seat between; gel 10650 on the units',11)
    return s
def cx_shell():
    cx,cy=408,470; s=f'<circle cx="{cx}" cy="{cy}" r="34"/>'+lead(cx+24,cy-24,10261,60,-60)+f'<line x1="{cx}" y1="{cy+34}" x2="{cx}" y2="{cy+250}" stroke-width="3"/>'+lead(cx,cy+200,10262,40,20)
    for k in range(10):
        a=math.radians(18+36*k); x=cx+260*math.cos(a); y=cy+260*math.sin(a)
        s+=f'<g transform="rotate({math.degrees(a)+90:.1f} {x:.1f} {y:.1f})"><rect x="{x-45:.1f}" y="{y-20:.1f}" width="90" height="40" stroke-width="2"/></g>'
        s+=f'<line x1="{cx+40*math.cos(a):.1f}" y1="{cy+40*math.sin(a):.1f}" x2="{cx+235*math.cos(a):.1f}" y2="{cy+235*math.sin(a):.1f}" stroke-dasharray="3 4" stroke-width="0.8"/>'
    s+=f'<circle cx="{cx}" cy="{cy}" r="290" stroke-dasharray="8 5"/>'+lead(cx+290,cy,10270,30,-20)+lead(cx+260*math.cos(math.radians(18))+40,cy+260*math.sin(math.radians(18)),10272,40,40)
    s+=lead(cx-150,cy-100,10280,-120,-150)+T(408,900,'units at equal radius 10671 face the source; catch elements 10674 on their faces; medium 10680 fills the shell',11)
    return s
def cx_paths():
    s=''; c=(200,300)
    s+=f'<circle cx="{c[0]}" cy="{c[1]}" r="110"/>'
    for a in range(0,360,45): s+=f'<line x1="{c[0]}" y1="{c[1]}" x2="{c[0]+110*math.cos(math.radians(a)):.1f}" y2="{c[1]+110*math.sin(math.radians(a)):.1f}" stroke-width="0.8"/>'
    s+=T(200,450,'shell: all paths equal',11)
    s+='<rect x="490" y="190" width="220" height="220"/>'+'<line x1="600" y1="300" x2="490" y2="190"/><line x1="600" y1="300" x2="600" y2="190"/>'+T(600,450,'cube: corner 1.732051 x face centre',11)
    s+='<line x1="150" y1="640" x2="670" y2="640" stroke-width="3"/><circle cx="410" cy="540" r="6" fill="black"/>'+'<line x1="410" y1="540" x2="410" y2="640"/><line x1="410" y1="540" x2="150" y2="640"/>'+T(410,690,'flat board of width 2 x distance: edge 1.414214 x centre',11)
    return s
def cx_display():
    s='<rect x="150" y="250" width="40" height="500" stroke-width="2"/>'+lead(150,300,10291,-50,-30)
    s+='<rect x="210" y="250" width="16" height="500"/>'+lead(218,250,10293,0,-60)
    s+='<rect x="246" y="250" width="16" height="500"/>'+lead(254,750,10292,0,60)
    s+='<rect x="300" y="380" width="200" height="240" stroke-width="2"/>'+lead(500,400,10294,50,-30)
    s+=unit(330,410,140,180,'MGCV')+lead(470,500,10210,80,0)
    s+='<rect x="282" y="250" width="10" height="500" fill="black"/>'+lead(287,750,10295,40,60)
    s+=arrow(330,440,230,440)+T(408,860,'units in the display body; their prism optics feed the colour-split layer',11)
    return s
figs_cx=[dict(title='Stacked pairs, same direction and reversed',svg=cx_pairs()),dict(title='Tall stack on an equal-length coolant manifold',svg=cx_stack()),dict(title='Single-function units in a hexagonal plan',svg=cx_hexplan()),
 dict(title='Edge couplers and gel seat',svg=cx_coupler()),dict(title='Central light source and units on an equal-radius shell, section',svg=cx_shell()),dict(title='Path lengths: shell, cube and flat board',svg=cx_paths()),
 dict(title='Display built on the units, section',svg=cx_display()),
 dict(title='Build chain stages',boxes=[dict(t='C0: lower-rung units, same-direction pairs, flat board',n=10696),dict(t='C1: reversed pairs, busiest layers at the joint; tall stacks'),dict(t='C2: single-function units; replaceable couplers; gel seats'),dict(t='C3: central source, shell, medium; display on units'),dict(t='C4: full units of 64/210,233, made by the work units',n=10697)],notes=['each stage stays selectable as a buyer option']),
 dict(title='Making and assembly steps',boxes=[dict(t='choose units, direction, layer order, height'),dict(t='fit and test bridges at each joint'),dict(t='fit couplers on mounts; set fixed or movable'),dict(t='fit manifold, or shell faces and ports around the source'),dict(t='fill medium; test light catch, timing, flow, temperatures')])]
# ======================= HYPERID / GEL =======================
import random
def hy_container():
    random.seed(7); s=f'<polygon points="{hexpts(408,480,300,0)}" stroke-width="2.4"/>'+lead(708,480,10110,40,-20)
    shapes=['c','s','t','d']
    for i in range(70):
        while True:
            x=random.uniform(150,660); y=random.uniform(240,720)
            if math.hypot(x-408,y-480)<240: break
        k=shapes[i%4]
        if k=='c': s+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="9"/>'
        elif k=='s': s+=f'<rect x="{x-8:.0f}" y="{y-8:.0f}" width="16" height="16"/>'
        elif k=='t': s+=f'<polygon points="{x:.0f},{y-10:.0f} {x-9:.0f},{y+7:.0f} {x+9:.0f},{y+7:.0f}"/>'
        else: s+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="5" fill="black"/>'
    for a in [0,60,120,180,240,300]:
        x=408+330*math.cos(math.radians(a)); y=480+330*math.sin(math.radians(a))
        s+=arrow(x,y,408+290*math.cos(math.radians(a)),480+290*math.sin(math.radians(a)))
    s+=lead(408+330,480,10113,30,40)+lead(300,400,10130,-150,-180)+lead(500,600,10120,160,200)
    s+=T(408,880,'circle memory, square processing, triangle converter, dot sensor; light 10513 enters through wall 10511',11)
    return s
def hy_module():
    s='<circle cx="408" cy="460" r="200" stroke-width="2.4"/>'+lead(570,340,10135,60,-60)
    s+='<rect x="328" y="400" width="160" height="120" stroke-width="2"/>'+lead(488,460,10134,120,0)
    s+='<rect x="340" y="280" width="136" height="30" fill="none"/>'+lead(476,295,10131,110,-40)
    s+='<circle cx="300" cy="460" r="20"/>'+lead(280,460,10132,-90,-20)
    s+='<rect x="360" y="560" width="96" height="40" fill="black"/>'+lead(408,600,10133,0,80)
    return s
def hy_spin():
    s=''
    for r,lab in [(80,'V'),(160,'C'),(240,'M')]:
        s+=f'<circle cx="408" cy="470" r="{r}" stroke-dasharray="{"none" if r==240 else "6 4"}"/>'
        for k in range(10):
            a=math.radians(36*k+r/4); x=408+(r-40)*math.cos(a); y=470+(r-40)*math.sin(a); s+=T(x,y+4,lab,11)
    s+=f'<circle cx="408" cy="470" r="290" stroke-width="2.4"/>'+lead(698,470,10142,30,-30)+'<circle cx="408" cy="470" r="22" fill="black"/>'+lead(420,460,10141,60,-160)
    s+='<path d="M560,190 A320,320 0 0 1 690,320" />'+arrow(680,305,690,320)+'<path d="M300,610 A160,160 0 0 1 250,520" />'+arrow(252,530,250,520)
    s+=T(408,820,'outer and inner layers turn in opposite directions; classes settle into rings by built-in density',11)
    return s
def hy_gel():
    s=f'<polygon points="{hexpts(408,470,280,0)}" stroke-width="7"/>'+lead(688,470,10152,40,-30)
    s+=f'<polygon points="{hexpts(408,470,250,0)}" stroke-dasharray="4 4"/>'+lead(408,300,10151,120,-120)
    random.seed(3)
    for i in range(40):
        a=random.uniform(0,2*math.pi); rr=random.uniform(0,200); s+=f'<circle cx="{408+rr*math.cos(a):.0f}" cy="{470+rr*math.sin(a):.0f}" r="7"/>'
    s+='<path d="M230,620 L590,620" stroke-width="2" stroke-dasharray="10 5"/>'+lead(590,620,10153,60,40)
    s+='<rect x="120" y="455" width="30" height="30" fill="black"/>'+lead(120,470,10154,-40,-40)
    s+=T(408,820,'modules held while yield stress exceeds (2/3)(0.143) R delta-rho g; warming or shear releases them',11)
    return s
def hy_stack():
    s=''; cx,cy=408,420
    for L,th in enumerate([0,5,10,15]):
        a=math.radians(th); g=''
        for i in range(-6,7):
            for j in range(-6,7):
                x=i*30; y=j*30
                xr=x*math.cos(a)-y*math.sin(a); yr=x*math.sin(a)+y*math.cos(a)
                if math.hypot(xr,yr)<200: g+=f'<rect x="{cx+xr-10:.1f}" y="{cy+yr-10:.1f}" width="20" height="20" transform="rotate({th} {cx+xr:.1f} {cy+yr:.1f})" stroke-width="{1.4-0.3*L:.1f}"/>'
        s+=g
    s+=f'<circle cx="{cx}" cy="{cy}" r="205"/>'+lead(cx+205,cy,10161,40,-30)+lead(cx,cy,10163,-260,-190)
    rows=[('layers','1.1 deg','5 deg'),('2','0.28838','0.24865'),('5','0.02987','0.02403'),('10','0.00574','0.0009')]
    for k,(a1,b1,c1) in enumerate(rows):
        y=720+k*26; s+=T(260,y,a1,12)+T(408,y,b1,12)+T(556,y,c1,12)
    s+=T(408,850,'MODELED open share after N layers, square holes, starting open share 0.5; twist angle 10562',11)
    return s
def hy_light():
    s=f'<polygon points="{hexpts(408,470,280,0)}" stroke-width="2.4"/>'+'<circle cx="408" cy="470" r="26" fill="black"/>'+lead(420,450,10113,120,-180)
    for a in range(0,360,30):
        s+=arrow(408+30*math.cos(math.radians(a)),470+30*math.sin(math.radians(a)),408+120*math.cos(math.radians(a)),470+120*math.sin(math.radians(a)))
    for a in [0,180]:
        x=408+330*math.cos(math.radians(a)); s+=arrow(x,470,408+250*math.cos(math.radians(a)),470)
    s+=T(408,830,'light through the wall and from a central source; share reaching 0.15 m: 0.98511, 0.86071, 0.22313 at 0.1, 1, 10 per metre',11)
    return s
figs_hy=[dict(title='Container, medium and mixed modules, section',svg=hy_container()),dict(title='Sealed module',svg=hy_module()),dict(title='Counter-rotating spin layers sort modules by class',svg=hy_spin()),
 dict(title='Gel version: soft core and hardened skin',svg=hy_gel()),dict(title='Helically twisted perforated stack',svg=hy_stack()),dict(title='Light paths into the medium',svg=hy_light()),
 dict(title='Build chain stages',boxes=[dict(t='H0: bought chiplets in coats, clear liquid, lit through the wall',n=10580),dict(t='H1: ballast classes and counter-rotating spin sorting'),dict(t='H2: gel above the hold stress; soft core, hardened skin'),dict(t='H3: modules sized by the twisted stack; central source'),dict(t='H4: small units of 64/210,233 made by the work units',n=10581)],notes=['each stage stays selectable as a buyer option']),
 dict(title='Making and assembly steps',boxes=[dict(t='seal cores with cell, transceiver and ballast'),dict(t='size modules through the twisted stack'),dict(t='fill container; add modules by class'),dict(t='spin to sort into layers'),dict(t='set gel and harden skin where used'),dict(t='connect light, cooling, power; map and test')])]
out={}
for slug,doc,tag,figs,specname in [('packet-B2-earth-sheltered-data-center','JX-PPA-050','DC',figs_dc,'PPA-B2-DC'),('packet-B2-unit-arrays-light-source','JX-PPA-049','CX',figs_cx,'PPA-B2-CX'),('packet-B2-hyperid-gel-medium','JX-PPA-048','HY',figs_hy,'PPA-B2-HY')]:
    P=B+slug
    h=build_figs(figs,doc,P+'/src/figs'); pdf(h,P+f'/{specname}-drawings.pdf')
    n=md_pdf(P+f'/src/{specname}-spec.md',P+f'/{specname}-specification.pdf',f'{doc} specification')
    s=open(P+f'/src/{specname}-spec.md').read()
    import re
    nclaims=len(re.findall(r'^\d+\. ', s.split('## 7. CLAIMS')[1].split('## 8.')[0], re.M))
    out[slug]=dict(spec_pages=n,sheets=pages(P+f'/{specname}-drawings.pdf'),claims=nclaims,abstract_words=len(s.split('## 8. ABSTRACT')[1].split()))
print(json.dumps(out,indent=1))
