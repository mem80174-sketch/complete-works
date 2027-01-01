H='<svg xmlns="http://www.w3.org/2000/svg" width="816" height="1056" viewBox="0 0 816 1056" font-family="Arial" font-size="13" stroke="black" fill="none" stroke-width="1.6">\n'
def T(x,y,s,sz=12,a='middle'): return f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="{sz}" fill="black" stroke="none">{s}</text>'
def R(x,y,w,h,sw=1.6,d=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" stroke-width="{sw}" {d}/>'
def L(x1,y1,x2,y2,sw=1.6,d=''): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke-width="{sw}" {d}/>'
def A(x1,y1,x2,y2):
    import math
    a=math.atan2(y2-y1,x2-x1); p=[(x2,y2),(x2-9*math.cos(a)+4*math.sin(a),y2-9*math.sin(a)-4*math.cos(a)),(x2-9*math.cos(a)-4*math.sin(a),y2-9*math.sin(a)+4*math.cos(a))]
    return L(x1,y1,x2,y2)+'<polygon points="'+' '.join(f'{x:.1f},{y:.1f}' for x,y in p)+'" fill="black"/>'
def N(n,x,y,tx,ty): # numeral with leader
    return L(x,y,tx,ty,0.8)+T(tx+(4 if tx>=x else -4),ty+4,n,13,'start' if tx>=x else 'end')
def box(x,y,w,h,txt,n=None,sz=12):
    s=R(x,y,w,h)
    lines=txt.split('|'); y0=y+h/2-(len(lines)-1)*7+4
    for i,l in enumerate(lines): s+=T(x+w/2,y0+i*14,l,sz)
    return s
def fig(n,title,body,cap=''):
    s=H+T(408,70,f'FIG. {n}',20)+T(408,92,title,12)+body
    if cap: s+=T(408,990,cap,11)
    s+=T(736,1016,f'JX-PPA-040 Sheet {n}',11,'end')+'</svg>\n'
    open(f'FIG-{n:02d}.svg','w').write(s)

def bed(x0,y0,w,h,wide_idx, thin_idx):
    pass
# FIG1 plan view: bed with lanes (vertical lanes, travel downward), shaper horizontal bar
b=R(160,140,500,780)+T(410,125,'lane bed 9500')
# lanes: left half wide lanes upstream (above shaper y=520), after shaper thin; right half thin upstream, wide after
sy=520
xs=[200,260,320,380,440,500,560,620]
for i,x in enumerate(xs):
    left=x<410
    # above shaper: left half wide(30 px), right half thin (8px)
    wu=34 if left else 8; wd=8 if left else 34
    b+=R(x-wu/2,160,wu,sy-160-24)+R(x-wd/2,sy+24,wd,900-sy-24)
    b+=L(x,sy-24,x,sy-24)  # noop
# shaper
b+=R(150,sy-14,520,28,2.2)+L(410,sy-14,410,sy+14,1.6)
b+=''.join(L(x,sy-14,x,sy+14,1) for x in range(420,660,12))
b+=A(100,300,100,420)+T(100,290,'travel 9503')
b+=N('9510',670,sy,730,sy)+N('9511',250,sy-14,200,sy-60)+N('9512',560,sy-14,600,sy-60)
b+=N('9501',200,230,120,200)+N('9502',620,230,720,200)+N('9500',160,300,120,340)
b+=T(280,600,'thin after smooth zone',11)+T(540,600,'wide after notched zone',11)
b+=T(280,200,'wide before',11)+T(560,200,'thin before',11)
fig(1,'Lane bed and fixed shaper, plan view; wide and thin lane states',b)

# FIG2 shaper, front view: smooth half + notched half
b=R(120,420,580,60,2.2)+L(410,420,410,480)
for x in range(420,700,28): b+=f'<polygon points="{x},480 {x+14},520 {x+28},480" />'
b+=N('9510',120,450,70,380)+N('9511',260,420,230,360)+N('9512',560,420,600,360)+N('9514',410,420,410,350)+N('9513',476,500,520,570)
b+=T(260,600,'smooth edge (levels ridges)',11)+T(560,600,'notched edge (cuts grooves)',11)
b+=R(300,700,220,30)+T(410,720,'stop 9516',11)+L(410,480,410,700,1,'stroke-dasharray="5,4"')
b+=N('9515',520,690,590,670)+T(590,690,'gap',11,'start')
fig(2,'The fixed shaper: smooth zone and notched zone',b)

# FIG3 section: bed side view, wide groove (deep) with loose carrier pool and sloped walls, thin groove, shaper
b=L(120,600,300,600)+f'<polyline points="300,600 340,700 440,700 480,600" />'+L(480,600,520,600)+f'<polyline points="520,600 530,615 560,615 570,600"/>'+L(570,600,700,600)
b+=L(120,600,120,760)+L(120,760,700,760)+L(700,600,700,760)
b+='<path d="M130,598 Q215,560 300,598" stroke-width="1" stroke-dasharray="4,3"/>'+'<path d="M480,598 Q500,560 520,598" stroke-width="1" stroke-dasharray="4,3"/>'
b+=A(250,570,320,640)+A(500,570,460,640)
b+=N('9501',390,700,390,830)+N('9502',545,615,640,660)+N('9504',320,650,230,680)+N('9521',200,590,150,530)+N('9520',420,690,420,520)
b+=R(600,440,100,40,2.2)+T(650,465,'shaper 9510',11)+L(650,480,650,600,1,'stroke-dasharray="5,4"')
b+=A(300,380,380,380)+T(340,370,'travel 9503',11)
b+=T(410,890,'loose carrier slides into the deep wide lane ahead of the shaper',11)
fig(3,'Section: wide self-filling lane and thin lane ahead of the shaper',b)

# FIG4 coolant mode
b=R(140,300,540,300)+T(410,285,'heat-exchange body 9562')
for i,y in enumerate([340,430,520]):
    h=44 if i!=1 else 14
    b+=R(160,y-h/2+10,420,h)+A(110,y+10,160,y+10)+A(580,y+10,630,y+10)
b+=N('9561',300,357,300,260) if False else ''
b+=N('9561',250,360,250,240)
b+=R(160,630,420,24)+T(370,647,'moving wall strip 9564',11)+A(180,690,540,690)+T(360,708,'moves past fixed shaper 9510',11)
b+=R(600,630,70,24,2.2)+T(635,647,'9510',11)
b+=R(260,730,240,120,1.2,'stroke-dasharray="6,4"')+T(380,790,'heat source 9563',12)
b+=L(380,730,380,600,1)+A(380,730,380,605)
b+=box(110,880,150,50,'controller 9540')+box(300,880,150,50,'temp sensor 9565')+box(490,880,150,50,'flow sensor 9566')
b+=L(375,880,375,860,1)+T(130,365,'wide: more flow',11,'start')+T(130,455,'thin: more heat contact',11,'start')
fig(4,'Coolant mode: channels switching wide and thin',b)

# FIG5 path mode
b=box(120,200,180,60,'host system 9574|(data / light / charge / transport)')
b+=box(120,330,180,60,'buffer 9572')+A(210,330,210,262)
for i,(y,h) in enumerate([(300,40),(380,12),(450,40)]): pass
b+=R(360,300,320,44)+R(360,372,320,12)+R(360,410,320,44)+T(520,290,'lanes 9501 / 9502',11)
b+=A(300,350,358,320)+A(300,360,358,378)+A(300,370,358,430)
b+=R(560,500,110,40,2.2)+T(615,525,'shaper 9510',11)+L(615,500,615,456,1,'stroke-dasharray="5,4"')
b+=R(360,570,320,24)+T(520,587,'moving lane-boundary member 9571',11)+A(380,620,640,620)
b+=box(360,680,320,50,'cooling path 9573 (thin lane coupled close)')+L(520,596,520,680,1,'stroke-dasharray="5,4"')
b+=N('9570',120,200,60,160)+N('9571',360,585,300,600)
fig(5,'Path mode: lanes in a compute, cooling or transport system',b)

# FIG6 controller
b=box(100,300,170,60,'demand sensor 9541')+box(100,420,170,60,'position sensor 9542')
b+=box(320,340,180,100,'controller 9540|(processor, logic|or cam)')+A(270,330,320,370)+A(270,450,320,410)
b+=box(560,300,170,60,'selector 9543|(shift / lift)')+A(500,375,560,340)
b+=box(560,520,170,60,'shaper 9510|zones 9511, 9512')+A(645,360,645,518)
b+=box(325,520,170,60,'drive 9544')+A(410,440,410,518)
b+=box(325,640,170,60,'lane bed 9500')+A(410,580,410,638)+A(495,550,558,550)
b+=T(410,780,'controller can be off: fixed shaper keeps rebuilding the lanes',11)
fig(6,'Controller selecting which lanes meet which zone',b)

# FIG7 flowchart
steps=['S1  move lane bed past fixed shaper','S2  sense demand','S3  select zone for each lane','S4  shape: smooth zone = thin, notched zone = wide','S5  wide lanes fill ahead of shaper from loose carrier','S6  carry working carrier in the lanes']
b=''
for i,s in enumerate(steps):
    y=130+i*115; b+=R(210,y,400,52)+T(410,y+31,s,12)
    if i<len(steps)-1: b+=A(410,y+52,410,y+115)
b+=f'<polyline points="610,{130+5*115+26} 680,{130+5*115+26} 680,156 612,156" />'+f'<polygon points="612,156 622,152 622,160" fill="black"/>'+T(690,420,'S7 repeat',11,'start')
fig(7,'Method flow chart',b)

# FIG8 applications map
b=box(290,170,240,70,'lane bed + fixed shaper|mechanism 9500 / 9510')
nodes=[('material mode 9550|surfaces, powder beds,|heat spreaders',100,380),('coolant mode 9560|cold plates, rack|coolant paths',330,380),('path mode 9570|data, light, charge,|transport lanes',560,380)]
for t,x,y in nodes:
    b+=box(x,y,170,80,t)+A(410,240,x+85,y)
b+=box(330,560,170,60,'controller 9540|(optional)')+L(415,560,415,500,1,'stroke-dasharray="5,4"')
fig(8,'Applications map',b)

# FIG9 two or more shapers: round bed with bar (k=1), cross (k=2), three bars
import math
def circ(cx,cy,r): return f'<circle cx="{cx}" cy="{cy}" r="{r}" />'
def bar(cx,cy,r,ang,w=14):
    a=math.radians(ang); dx,dy=r*math.cos(a),r*math.sin(a)
    return f'<polygon points="{cx-dx-w/2*math.sin(a):.1f},{cy-dy+w/2*math.cos(a):.1f} {cx+dx-w/2*math.sin(a):.1f},{cy+dy+w/2*math.cos(a):.1f} {cx+dx+w/2*math.sin(a):.1f},{cy+dy-w/2*math.cos(a):.1f} {cx-dx+w/2*math.sin(a):.1f},{cy-dy-w/2*math.cos(a):.1f}" stroke-width="1.8"/>'
b=''
for (cx,cy,angs,lab) in ((210,300,[0],'one shaper 9510'),(610,300,[0,90],'two shapers: plus 9581'),(210,640,[0,45],'two shapers: X 9581'),(610,640,[0,60,120],'three shapers 9582')):
    b+=circ(cx,cy,130)
    for a_ in angs: b+=bar(cx,cy,130,a_)
    b+=T(cx,cy+165,lab,11)+A(cx-100,cy-150,cx-60,cy-150) if False else T(cx,cy+165,lab,11)
    b+=L(cx,cy,cx,cy,1)
b+=N('9583',610,300,700,250)+N('9500',80,300,40,240)+N('9510',210+100,300,330,380)
fig(9,'Two or more fixed shapers on one bed: single bar, plus, X, three bars',b)

# FIG10 shaper forms
b=''
b+=T(408,130,'fixed teeth (9512)',12)
for i in range(8): b+=f'<polygon points="{150+i*50},180 {175+i*50},230 {200+i*50},180"/>'
b+=R(150,150,400,30)+N('9513',300,215,300,270)
b+=T(408,320,'adjustable comb pins (9584) set by actuator (9585)',12)
b+=R(150,340,400,30)
for i,h in enumerate([20,45,30,60,25,50,35,55]): b+=R(160+i*50,370,30,h)
b+=N('9584',175,420,120,480)+N('9585',550,355,610,330)
b+=T(408,540,'field zone (9586): electrodes or magnets (9587), no moving parts',12)
b+=R(150,560,400,30)
for i in range(8): b+=f'<circle cx="{175+i*50}" cy="610" r="8"/>'
b+=A(300,640,300,690)+N('9588',300,700,350,730)+N('9587',175,580,120,540)
b+=T(408,780,'diodes on tips (9589) or above the bed (9590)',12)
b+=R(150,800,400,16)+''.join(f'<polygon points="{170+i*80},816 {185+i*80},840 {200+i*80},816" /><circle cx="{185+i*80}" cy="826" r="3" fill="black"/>' for i in range(5))
b+=N('9589',265,830,330,880)
b+=f'<polygon points="540,760 560,760 550,775" fill="black"/>'+N('9590',550,760,620,740)
fig(10,'Shaper forms: fixed teeth, adjustable pins, field zone; diodes',b)

# FIG11 light lanes with prisms
b=R(200,560,420,30)+T(410,620,'lane bed 9500',11)
b+=f'<polyline points="200,560 230,560 245,620 275,620 290,560 330,560 345,620 375,620 390,560 420,560 440,590 450,560" stroke-width="0" />'
b+=R(300,520,200,40,1.2)+T(400,545,'lanes (smooth or set walls 9591)',11)
b+=f'<polygon points="140,380 190,380 165,430" />'+T(165,370,'prism 9593',11)
b+=f'<polygon points="640,380 690,380 665,430" />'+T(665,370,'prism 9593',11)
b+=L(180,420,330,520,1.2)+A(300,495,330,520)+L(650,420,470,520,1.2)+A(500,495,470,520)
b+=N('9595',230,470,150,500)+N('9592',330,520,260,545)
b+=T(408,170,'split by colour and recombine (reverse prism option)',12)
b+=R(100,200,100,40)+T(150,225,'beam',11)+f'<polygon points="260,190 320,190 290,250" />'+T(290,180,'prism',11)
b+=A(200,220,260,220)
for y in (200,220,240): b+=L(320,y if y!=220 else 220,420,y,1)
b+=f'<polygon points="480,190 540,190 510,250" />'+T(510,180,'reverse prism 9594',11)+A(540,220,640,220)+R(640,200,100,40)+T(690,225,'beam out',11)
b+=N('9596',380,200,420,150)
fig(11,'Light lanes with prisms around the field; normal or reverse prism, whichever is best for the unit',b)

# FIG12 half and full arms
def arm(cx,cy,r,ang,L,w=12):
    a=math.radians(ang); dx,dy=r*L*math.cos(a),r*L*math.sin(a); nx,ny=-math.sin(a)*w/2,math.cos(a)*w/2
    return f'<polygon points="{cx+nx:.1f},{cy+ny:.1f} {cx+dx+nx:.1f},{cy+dy+ny:.1f} {cx+dx-nx:.1f},{cy+dy-ny:.1f} {cx-nx:.1f},{cy-ny:.1f}" stroke-width="1.8"/>'
b=''
for cx,cy,lens,lab in ((210,300,[1,1,1,1],'four full-length arms 9601'),(610,300,[.5]*4,'four half-length arms 9600'),(210,660,[1,1,.5,.5],'full and half-length mixed'),(610,660,[1,1,1,1,.5,.5],'full arms plus two half-length arms')):
    b+=circ(cx,cy,130)
    angs=[0,90,180,270] if len(lens)==4 else [0,90,180,270,45,225]
    if lens==[1,1,.5,.5]: angs=[0,180,90,270]
    for a_,L_ in zip(angs,lens): b+=arm(cx,cy,130,a_,L_)
    b+=T(cx,cy+165,lab,11)
b+=N('9583',210,300,300,170)+N('9600',610+40,300,720,230)+N('9601',210+100,300,330,380)
fig(12,'Half-length and full-length arms, alone and mixed',b)

# FIG13 jointed, tilt, stagger
b=T(408,130,'jointed segments 9602 at joint 9603: wider and narrower angle',12)
b+=L(150,300,300,300,3)+L(300,300,380,200,3)+L(500,300,650,300,3)+L(650,300,700,240,3)+f'<circle cx="300" cy="300" r="5"/><circle cx="650" cy="300" r="5"/>'
b+=T(300,340,'wide angle',11)+T(660,340,'narrow angle',11)+N('9602',225,300,200,250)+N('9603',300,300,320,360)+N('9604',650,300,740,350)
b+=T(408,450,'tilt angle 9605 of the shaper to the bed surface (sweep)',12)
b+=L(120,600,700,600,1.6)
for ang,x in ((0,200),(20,350),(40,500),(60,640)):
    a=math.radians(ang); b+=L(x,600,x+60*math.sin(a)+ (0),600-60*math.cos(a),3)
b+=N('9605',350+20,560,420,500)+A(120,570,260,570)+T(190,560,'travel',11)
b+=T(408,720,'staggered shapers 9606: crossings spaced in time',12)
for cx,lab in ((250,'coincident (one bar)'),(560,'staggered (plus)')):
    b+=circ(cx,850,90)
b+=L(160,850,340,850,3)+L(470,850,650,850,3)+L(560,760,560,940,3)
b+=T(250,975,'coincident (one bar)',11)+T(560,975,'staggered (plus)',11)
fig(13,'Jointed segments, tilts and staggering',b)

# FIG14 media and prism selection
b=box(290,150,240,60,'lane bed + fixed shaper|(9500, 9510)')
meds=['liquid|coolant','gas|air','gel|paste','plasma|ion wind','powder or|granular solid','magnetic or|charged','light','sound, radio|pressure waves']
for i,t in enumerate(meds):
    x=70+(i%4)*175; y=300+(i//4)*100
    b+=box(x,y,150,70,t)+A(x+75,y,410,212) if False else box(x,y,150,70,t)+L(x+75,y,410,250,0.8)
b+=L(410,212,410,250,0.8)+T(410,285,'medium 9607',12)
b+=box(100,560,200,70,'use needs full combined|intensity at one point?')
b+=box(100,690,200,60,'normal prism')+box(430,560,230,70,'heat or spread limits the use?')+box(430,690,230,60,'reverse prism (split + recombine)')
b+=A(200,630,200,688)+T(215,665,'yes',11,'start')+A(300,595,428,595)+T(360,585,'no',11)+A(545,630,545,688)+T(560,665,'yes',11,'start')
b+=box(430,790,230,60,'no limit: normal prism')+A(660,595,720,595)+L(720,595,720,820,1)+A(720,820,662,820)+T(740,700,'no',11,'start')
b+=N('9608',300,660,330,740)
fig(14,'Media carried by the lanes; per-unit choice of normal or reverse prism, whichever is best',b)

# FIG15 planforms of arms/segments
b=''
def poly(pts,sw=3): return '<polyline points="'+' '.join(f'{x:.1f},{y:.1f}' for x,y in pts)+f'" stroke-width="{sw}"/>'
rows=[('straight',[(150+i*5,300) for i in range(0,101)]),
('zigzag',[(150+i*25,300+(20 if (i%2) else -20)) for i in range(0,21)]),
('wavy',[(150+i*5,420+30*math.sin(i/100*6*math.pi)) for i in range(0,101)]),
('curved',[(150+i*5,600+60*(i/100)**2) for i in range(0,101)])]
ys=[200,330,460,600]
for (lab,pts),y in zip(rows,ys):
    b+=poly([(x,yy-300+y) if lab in('straight','zigzag') else (x,yy-(420 if lab=='wavy' else 600)+y) for x,yy in pts])+T(660,y+5,lab,11,'start')
b+=circ(150,200,5)+N('9583',150,200,110,150)+N('9609',300,200,330,250)
b+=T(408,700,'arm or segment planform 9609: straight, zigzag, wavy, curved or otherwise shaped',12)
b+=T(408,730,'tunes the timing and distribution of the shaping across the bed',11)
b+=box(250,780,300,60,'material or hybrid of materials 9610|(per part, per medium)')
fig(15,'Arm and segment planforms; shaper material or hybrid',b)

# FIG16 dimples and diodes along the line
import math
b=T(408,140,'straight shaper line with dimples 9611 and diodes 9612',12)
b+=L(80,220,736,220,3)
for i in range(14):
    x=110+i*44
    # dimple (small arc below the line)
    b+=f'<path d="M{x-10},220 Q{x},238 {x+10},220" />'
for i in range(8):
    x=130+i*75
    b+=f'<circle cx="{x}" cy="220" r="4" fill="black"/>'
b+=N('9611',198,238,198,280)+N('9612',280,220,330,180)
b+=T(408,360,'same on a wavy planform (whatever tests show is best)',12)
pts=[(80+i*4, 480+28*math.sin(i/4/656*4*math.pi)) for i in range(165)]
b+='<polyline points="'+' '.join(f'{x:.1f},{y:.1f}' for x,y in pts)+'" stroke-width="3"/>'
for i in range(12):
    t=(i+0.5)/12; x=80+t*656; y=480+28*math.sin(t*4*math.pi)
    b+=f'<path d="M{x-8:.1f},{y:.1f} Q{x:.1f},{y+16:.1f} {x+8:.1f},{y:.1f}" />'
for i in range(6):
    t=(i+0.5)/6; x=80+t*656; y=480+28*math.sin(t*4*math.pi)
    b+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="black"/>'
b+=T(408,620,'together or each alone; on some or all of the line',11)
b+=T(408,650,'for light, and optionally heat, electric, magnetic, acoustic or RF energy',11)
b+=box(200,700,416,70,'help a beam or path, or catch waste')
fig(16,'Dimples and diodes along a shaper line or arm, any best planform',b)
