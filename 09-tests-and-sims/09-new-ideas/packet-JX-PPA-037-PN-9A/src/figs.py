"""PN-9A drawings: black-and-white line drawings, letter size, numerals 9100-9599. Text labels kept short."""
import math
W,H=816,1056   # 8.5x11 in at 96 dpi
def page(fig,title,body):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Arial" font-size="13" stroke="black" fill="none" stroke-width="1.6">
<text x="{W/2}" y="70" text-anchor="middle" font-size="20" fill="black" stroke="none">FIG. {fig}</text>
<text x="{W/2}" y="92" text-anchor="middle" font-size="12" fill="black" stroke="none">{title}</text>
{body}
<text x="{W-80}" y="{H-40}" text-anchor="end" font-size="11" fill="black" stroke="none">JX-PPA-037 Sheet {fig}</text>
</svg>'''
def T(x,y,s,a='start',sz=12): return f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="{sz}" fill="black" stroke="none">{s}</text>'
def L(x1,y1,x2,y2,d=''): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" {d}/>'
def R(x,y,w,h,d=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" {d}/>'
def C(x,y,r,d=''): return f'<circle cx="{x}" cy="{y}" r="{r}" {d}/>'
def P(pts,d=''): return '<polygon points="'+' '.join(f'{a:.1f},{b:.1f}' for a,b in pts)+f'" {d}/>'
def lead(x,y,tx,ty,n):  # leader line + numeral
    return L(x,y,tx,ty,'stroke-width="0.8"')+T(tx+(4 if tx>=x else -4),ty+4,str(n),'start' if tx>=x else 'end',13)
def hexpts(cx,cy,r,rot=0): return [(cx+r*math.cos(math.radians(60*i+rot)),cy+r*math.sin(math.radians(60*i+rot))) for i in range(6)]
DASH='stroke-dasharray="6,4"'
figs=[]
# FIG 1 ladder
b=''; rungs=[('9101','Step 0: partial around today\'s GPU'),('9102','C: own GPU, 2.5D base'),('9103','M: hybrid, bonded logic on base die'),('9104','P: 4-8 logic layers, cube layout'),('9105','Improved (all on/off options)'),('9106','Crystal single unit C / M / P'),('9107','Crystal improved C / M / P'),('9108','P run harder (designed power feed)'),('9109','Larger crystal sizes'),('9110','Superunit of crystals on the rack')]
for i,(n,s) in enumerate(rungs):
    y=900-i*78; b+=R(170,y,420,52)+T(380,y+31,s,'middle',13)+lead(590,y+26,640,y+26,n)
    if i: b+=L(380,y+52,380,y+78-0)+P([(374,y+60),(386,y+60),(380,y+52)],'fill="black"')
b+=lead(170,930,120,980,'9111')+T(120,1000,'each lower rung stays a buyer option','start',11)
figs.append(page(1,'Build-chain ladder, lowest to highest',b))
# FIG 2 unit section
b=''; x0,w=200,416
b+=R(x0-30,250,w+60,560,'rx="40" '+DASH)      # wrap 9120
b+=f'<path d="M{x0},330 Q{x0+w/2},230 {x0+w},330"/>'+L(x0,330,x0+w,330)   # top dome cap 9112
b+=R(x0+w/2-40,280,80,40,'stroke-dasharray="2,2"')   # gel cube in cap 9113
for k in range(4):  # logic layers + tunnel layers
    y=340+k*60; b+=R(x0,y,w,34)+R(x0,y+34,w,18,DASH)
b+=R(x0,580,w,22,'stroke-dasharray="1,3"')   # memory cooling layer 9116
b+=R(x0+20,602,110,90)+R(x0+w-130,602,110,90)   # memory stacks 9117
b+=R(x0+150,602,116,90)                         # CPU core chiplet 9118
b+=R(x0-10,692,w+20,60)                         # base with converters 9119
for k in range(6): b+=R(x0+10+k*68,705,50,32,'stroke-dasharray="3,2"')
b+=R(x0+w/2-25,340,50,240,'stroke-dasharray="8,3"')   # hollow core 9115
b+=R(x0-60,380,30,120)+R(x0+w+30,380,30,120)    # edge optics blocks 9121
for xx in (x0+20,x0+w-80): b+=R(xx,752,60,26,'rx="8"')   # rack pads 9122
b+=lead(x0+w/2,250,x0+w/2+150,215,9112)+lead(x0+w/2+40,300,x0+w+90,290,9113)+lead(x0+w,357,x0+w+90,345,9114)+lead(x0+w-10,383,x0+w+90,405,9123)
b+=lead(x0+w/2,460,x0+w+90,470,9115)+lead(x0+w,591,x0+w+90,585,9116)+lead(x0+w-75,650,x0+w+90,650,9117)+lead(x0+208,690,x0+208,850,9118)
b+=lead(x0+w+10,720,x0+w+90,725,9119)+lead(x0-60,440,x0-110,430,9121)+lead(x0+50,778,x0+20,860,9122)+lead(x0-30,600,x0-110,620,9120)+lead(x0+40,720,x0-110,740,9124)
b+=T(408,950,'section view (not to scale)','middle',11)
figs.append(page(2,'Crystal single unit, section',b))
# FIG 3 hex top view, hollow core, H-tree manifold
b=''; cx,cy=408,520
b+=P(hexpts(cx,cy,300,30))+P(hexpts(cx,cy,68,30),DASH)+C(cx,cy,90)
def htree(x,y,l,d,lv):
    s=''
    if lv==0: return s
    if d=='h': s+=L(x-l,y,x+l,y); s+=htree(x-l,y,l*0.7,'v',lv-1)+htree(x+l,y,l*0.7,'v',lv-1)
    else: s+=L(x,y-l,x,y+l); s+=htree(x,y-l,l*0.7,'h',lv-1)+htree(x,y+l,l*0.7,'h',lv-1)
    return s
b+=htree(cx,cy,150,'h',4).replace('<line','<line stroke-width="1"')
b+=lead(cx+250,cy-150,cx+320,cy-230,9130)+lead(cx+40,cy,cx+40,cy+330-0,9131)+lead(cx+90,cy,cx+340,cy+40,9132)+lead(cx-150,cy,cx-320,cy+140,9133)
figs.append(page(3,'Hex body, top view: hollow core, ring root and equal-length manifold',b))
# FIG 4 hex-capsule outline + variants
b=''
b+=R(300,260,216,360)+f'<path d="M300,260 Q408,170 516,260"/><path d="M300,620 Q408,710 516,620"/>'+L(372,260,372,620,DASH)+L(444,260,444,620,DASH)
b+=lead(516,440,600,440,9140)+lead(408,200,600,200,9141)+lead(408,690,600,700,9141)
for i,(nm,n) in enumerate([('hex',9142),('capsule',9143),('square',9144),('hex hollow',9145)]):
    x=150+i*170; y=840
    if nm=='hex': b+=P(hexpts(x,y,50,30))
    elif nm=='capsule': b+=R(x-60,y-35,120,70,'rx="35"')
    elif nm=='square': b+=R(x-44,y-44,88,88)
    else: b+=P(hexpts(x,y,50,30))+P(hexpts(x,y,16,30),DASH)
    b+=lead(x,y+50,x+30,y+85,n)
figs.append(page(4,'Hex-capsule body (side) and kept body shapes (plan)',b))
# FIG 5 textures
b=''; labels=[('dimples',9150),('pimples (protrusions)',9151),('dimples + pimples',9152),('grooves',9153),('rifling (feed tube)',9154),('louvered / wavy plate',9155)]
for i,(nm,n) in enumerate(labels):
    y=170+i*135; b+=L(150,y+40,560,y+40)+T(150,y+10,nm,'start',12)
    for k in range(7):
        x=180+k*55
        if 'dimples' in nm and 'pimples' not in nm: b+=f'<path d="M{x},{y+40} A18,14 0 0 0 {x+36},{y+40}"/>'
        elif nm.startswith('pimples'): b+=f'<path d="M{x},{y+40} A18,14 0 0 1 {x+36},{y+40}"/>'
        elif '+' in nm: b+=f'<path d="M{x},{y+40} A18,14 0 0 0 {x+36},{y+40}"/>'+C(x+18,y+44,4)
        elif nm=='grooves': b+=P([(x,y+40),(x+12,y+60),(x+24,y+40)])
        elif nm.startswith('rifling'): b+=L(x,y+20,x+40,y+60)
        else: b+=f'<path d="M{x},{y+40} Q{x+14},{y+15} {x+27},{y+40} T{x+55},{y+40}"/>'
    b+=lead(560,y+40,620,y+40,n)
figs.append(page(5,'Channel-wall surfaces (sections)',b))
# FIG 6 ducts
b=''
b+=C(200,300,60)+T(200,400,'round tube (feeds)','middle')+lead(260,300,300,250,9160)
b+=R(330,280,200,40)+T(430,400,'slot tunnel (between layers)','middle')+lead(530,300,570,250,9161)
b+=R(600,220,40,160)+T(620,400,'deep channel 8:1','middle')+lead(640,300,690,300,9162)
b+=R(150,520,516,300)+''.join(R(170+k*62,560,40,220) for k in range(8))+lead(666,670,700,700,9163)+T(408,860,'interlayer tunnel layer, plan','middle',11)
figs.append(page(6,'Ducts: tubes, slot tunnels and deep channels',b))
# FIG 7 prism modes
b=''
b+=L(100,300,250,300)+P([(250,250),(330,350),(250,350)])+''.join(L(330,330-k*6,520,260+k*25) for k in range(4))
b+=P([(520,240),(600,240),(560,360)])+L(600,300,720,300)
b+=lead(175,300,175,230,9170)+lead(290,350,290,410,9171)+lead(560,360,560,420,9172)+lead(700,300,700,240,9173)
for k in range(4): b+=R(470+0,600+k*50,30,30)+L(380,560+k*20,470,615+k*50)
b+=P([(300,540),(380,640),(300,640)])+lead(500,615,560,600,9174)+R(600,600,120,180,DASH)+lead(720,690,750,690,9175)
b+=R(200,860,400,60,DASH)+T(400,895,'package edge / long hops only (beyond copper crossover)','middle',11)+lead(600,890,650,890,9176)
figs.append(page(7,'Prism out, reverse prism in, both; catch points with PIN photodiodes',b))
# FIG 8 water cube placements
b=''
b+=R(250,300,316,380)+f'<path d="M250,300 Q408,220 566,300"/>'+R(368,255,80,40,'stroke-dasharray="2,2"')+lead(448,275,620,240,9180)
b+=R(260,640,90,30,'stroke-dasharray="2,2"')+lead(305,670,200,740,9181)
b+=R(250,700,80,26,'rx="8"')+R(486,700,80,26,'rx="8"')+R(500,704,50,18,'stroke-dasharray="2,2"')+lead(550,726,640,780,9182)
b+=R(600,420,60,120,'stroke-dasharray="2,2"')+L(566,480,600,480)+lead(660,480,710,480,9183)
b+=lead(408,500,408,850,9184)+T(408,880,'controller sizes each burst to the cube','middle',11)
figs.append(page(8,'Lightly gelled water cube: cap, base pocket, pad and clip-on placements',b))
# FIG 9 power feed
b=''; b+=P(hexpts(408,480,230,30))+P(hexpts(408,480,150,30),DASH)
for a in range(0,360,60):
    x=408+290*math.cos(math.radians(a)); y=480+290*math.sin(math.radians(a)); b+=R(x-25,y-15,50,30,'rx="6"')+L(408+230*math.cos(math.radians(a)),480+230*math.sin(math.radians(a)),x,y)
b+=lead(408+290,480,740,420,9190)+lead(408+75,480,560,480-0,9191)+b.count('')*''
b+=htree(408,480,90,'h',3).replace('<line','<line stroke-width="0.8"')+lead(408-90,480,250,560,9192)
b+=R(330,840,156,50)+T(408,870,'higher-voltage input','middle',11)+L(408,840,408,780)+lead(486,865,540,865,9193)
b+=lead(408+200,480-120,690,250,9194)
figs.append(page(9,'Power feed: base converters, side entry through rack pads, equal-length power grid',b))
# FIG 10 memory cooling layer
b=''; b+=R(200,300,416,120)+T(408,365,'logic stack','middle')+R(200,420,416,40,DASH)+''.join(C(230+k*40,440,8) for k in range(10))+R(230,460,150,220)+R(436,460,150,220)
b+=lead(616,360,660,360,9200)+lead(616,440,660,440,9201)+lead(586,570,660,570,9202)+lead(470,440,470,520-0,9203)
b+=L(150,360,190,360)+P([(190,354),(190,366),(200,360)],'fill="black"')+T(140,340,'heat path','end',11)
figs.append(page(10,'Memory-cooling layer with tunnels between logic and memory',b))
# FIG 11 spares
b=''
for i in range(21):
    x=150+(i%7)*80; y=260+(i//7)*90; sp=i>=19
    b+=R(x,y,60,60,DASH if sp else '')
b+=lead(210,320,120,420,9210)+lead(670,480,720,480,9211)+R(250,620,316,80)+T(408,665,'controller map-out / reroute','middle',11)+lead(566,660,640,660,9212)
b+=L(408,500,408,620)+R(250,780,316,60)+T(408,815,'pre-tested sub-stacks','middle',11)+lead(566,810,640,810,9213)+lead(250,810,180,860,9214)
figs.append(page(11,'Sub-stacks, spare units and reroute',b))
# FIG 12 package sizes
b=''; b+=R(150,220,180,150)+T(240,400,'single crystal','middle',11)+R(380,200,260,190)+T(510,420,'larger reticle-class crystal','middle',11)
for i in range(3):
    for j in range(2): b+=P(hexpts(250+i*150,620+j*130,60,30))
b+=L(250,620,550,620)+L(250,750,550,750)+L(250,620,250,750)+L(400,620,400,750)+L(550,620,550,750)
b+=lead(330,295,370,180,9220)+lead(640,295,690,295,9221)+lead(310,640,120,560,9222)+lead(550,690,700,690,9223)
figs.append(page(12,'Package-size options and a superunit of crystals',b))
# FIG 13 altermagnet
b=''; b+=R(200,250,416,60)+R(200,310,416,24,'stroke-dasharray="1,2"')+R(200,334,416,60)+R(200,394,416,24,'stroke-dasharray="1,2"')
b+=R(220,520,160,90)+R(220,610,160,24,'stroke-dasharray="1,2"')+R(220,634,160,40)+R(440,520,160,150,DASH)+''.join(C(260+k*80,760,14) for k in range(4))
b+=lead(616,322,670,322,9230)+lead(616,406,670,406,9231)+lead(380,622,420,720-0,9232)+lead(600,595,660,595,9233)+lead(554,760,640,820,9234)
figs.append(page(13,'Altermagnetic hold layers, hybrid hold layer, recorder and sensors',b))
# FIG 14 assembly flow
b=''; steps=['Pre-test sub-stacks','Bond logic layers with tunnel layers','Bond memory-cooling layer + memory','Mount on base (converters, core chiplet)','Attach edge optics block','Fit domed caps with gel cubes','Connect manifold and non-stick feeds','Fit rack pads and wrap','Burn-in; map spares','Insert in rack (superlink)']
for i,s in enumerate(steps):
    y=140+i*84; b+=R(230,y,356,50)+T(408,y+30,s,'middle',12)+lead(586,y+25,630,y+25,9240+i)
    if i<9: b+=L(408,y+50,408,y+84)+P([(402,y+76),(414,y+76),(408,y+84)],'fill="black"')
figs.append(page(14,'Assembly method',b))
# FIG 15 chip-to-chip
b=''; b+=R(150,250,220,160)+R(446,250,220,160)+L(370,330,446,330,DASH)+T(408,320,'board hop','middle',11)
b+=P(hexpts(408,650,170,30))+R(320,600,70,100)+R(426,600,70,100)+L(390,650,426,650)
b+=lead(260,410,260,470,9250)+lead(410,330,560,450,9251)+lead(578,650,660,650,9252)+lead(410,650,410,860,9253)
figs.append(page(15,'Board-level processors vs one unit with in-unit chip-to-chip links',b))
# FIG 16 W2/W7
b=''; b+=R(120,300,120,80)+T(180,345,'source','middle')+R(576,300,120,80)+T(636,345,'processor','middle')
b+=R(300,240,90,50)+R(426,240,90,50)+T(345,270,'store','middle',11)+T(471,270,'feed','middle',11)+L(240,320,300,265,DASH)+L(390,265,426,265,DASH)+L(516,265,576,320,DASH)
b+=L(240,360,576,360,'stroke-width="3"')+lead(408,360,408,440,9260)+lead(345,240,345,200,9261)
b+=L(240,600,576,600)+P([(400,585),(400,615),(425,600)])+L(425,585,425,615)+lead(412,615,412,680,9262)+T(408,560,'necessary wire','middle',11)
figs.append(page(16,'Light path that removes store-and-feed stages; diode on any necessary wire',b))
# FIG 17 Rubik's-cube rooms ()
b=''
for i in range(3):
    for j in range(3):
        x=120+i*130; y=200+j*130
        b+=R(x,y,120,120)
# tailored rooms: each cell its own setup
b+=C(180,260,22)+L(150,260,210,260)                      # cell 0,0
b+=P([(280,225),(340,225),(310,290)])                    # cell 1,0
b+=R(415,235,50,50)+L(415,260,465,260)                   # cell 2,0
b+=L(135,330,225,390)+L(135,390,225,330)                 # cell 0,1
b+=C(310,390,30)+C(310,390,12)                           # cell 1,1 (spins)
b+=P(hexpts(440,390,32,0))                               # cell 2,1
b+=R(140,480,80,40)+L(140,500,220,500)                   # cell 0,2
b+=P([(280,550),(310,480),(340,550)])+L(280,550,340,550)  # cell 1,2
b+=C(440,520,28)+L(412,520,468,520)                      # cell 2,2
# doors: gaps bridged by dashed boxes
b+=R(240,240,20,40,DASH)+R(370,240,20,40,DASH)+R(240,370,20,40,DASH)+R(370,370,20,40,DASH)+R(310,320,40,20,DASH)+R(430,450,40,20,DASH)
# slide arrow above top row
b+=L(120,170,500,170)+P([(500,163),(500,177),(512,170)],'fill="black"')+P([(120,163),(120,177),(108,170)],'fill="black"')
# spin arrow around cell 1,1
b+='<path d="M 278,352 A 50 50 0 1 1 278,428"/>'+P([(270,418),(286,436),(290,418)],'fill="black"')
b+=lead(120,240,70,200,9271)+lead(250,260,240,215-0,9273)+lead(500,170,560,150,9278)+lead(278,428,70,470,9279)
b+=lead(120,320,60,640-0,9270) if False else ''
b+=R(100,180,420,420,'stroke-width="0.8" '+DASH)+lead(100,600,60,640,9270)
b+=lead(150,300,60,330,9292)
# same-setup room set
b+=T(250,640,'same setup in every room','middle',11)
for i in range(3):
    x=150+i*110; b+=R(x,660,90,90)+C(x+45,705,18)+L(x+15,705,x+75,705)
b+=lead(150,705,100,770,9293)+L(105,640,105,640)
# rooms at the unit edge optics block
b+=T(640,800,'unit edge','middle',11)+P(hexpts(640,860,60,0))
for k in range(4): b+=R(600+k*22,925,20,20)
b+=lead(644,935,700,985,9294)
figs.append(page(17,"Rubik's-cube rooms: doors, sliding, spinning, tailored rooms and same-setup rooms",b))
# FIG 18 one room, parts, shapes
b=''
b+=R(260,260,300,300,'stroke-width="3"')+R(300,300,220,220,DASH)
b+=L(260,380,260,440,'stroke="white" stroke-width="5"')+R(240,380,20,60,DASH)+lead(240,410,150,380,9273)
b+=L(120,410,240,410)+P([(222,404),(222,416),(240,410)],'fill="black"')+T(120,400,'light in','start',11)
b+=P([(330,395),(330,425),(365,410)])+lead(335,395,250,330-0,9274)
b+=L(365,410,420,370)+L(365,410,425,410)+L(365,410,420,450)
b+=P([(425,350),(425,470),(400,410)])+lead(425,350,600,300,9275)
b+=R(445,325,26,22)+L(445,336,471,336)+lead(471,330,610,330-0+30,9276)
b+=C(500,410,12)+T(500,414,'P','middle',10)+lead(512,410,610,400,9277)
b+=L(512,410,560,410)+L(560,410,640,500)+R(640,500,110,50)+T(695,530,'register','middle',11)+lead(750,525,780,580,9285)
b+=''.join(L(440+k*14,500-(k%3)*9,455+k*14,490-(k%3)*9,'stroke-dasharray="2,3"') for k in range(5))+lead(520,505,620,620,9284)
b+=L(260,300,300,300,'stroke-width="6"')+L(260,260,260,300,'stroke-width="6"')+L(520,520,560,520,'stroke-width="6"')+lead(280,300,150,260,9281)
b+=R(260,500,40,60,'stroke="black" fill="#888"')+lead(280,530,150,540,9283)
b+=L(300,260,520,260,'stroke-width="1" stroke-dasharray="1,5"')+lead(410,260,420,215,9282)
b+=L(300,540,520,540)+L(300,555,520,555)+lead(410,555,420,605,9280)
b+=lead(310,320,200,200-0,9286)+lead(560,300,700,240,9272)+lead(380,300,380,200+0,9271)
# shape plans
b+=T(408,690,'room plans kept as options','middle',12)
b+=R(90,720,100,100)+lead(140,820,140,880,9287)
b+=P(hexpts(290,770,55,0))+lead(290,825,290,880,9288)
b+=''.join(P(hexpts(430+dx,770+dy,32,0)) for dx,dy in [(0,0),(55,32),(0,64),(-55,32)])+lead(430,830,430,880,9289)
b+='<rect x="530" y="725" width="100" height="90" rx="40"/>'+lead(580,815,580,880,9290)
b+=P(hexpts(710,770,55,0),'')+'<circle cx="710" cy="770" r="30" stroke-dasharray="3,3"/>'+lead(710,825,710,880,9291)
figs.append(page(18,'One light-trap room: prisms, holdgate, PIN catch point, reflectors, walls, channel and room plans',b))
NUM={9101:'step-0 partial version',9102:'C version',9103:'M version',9104:'P version',9105:'improved version (options)',9106:'crystal single unit version',9107:'crystal improved version',9108:'run-harder version',9109:'larger crystal version',9110:'superunit of crystals',9111:'buyer-option rule',
9112:'domed cap',9113:'water cube in cap',9114:'logic layer',9115:'hollow coolant core',9116:'memory-cooling layer',9117:'memory stack',9118:'processor core chiplet',9119:'base',9120:'flexible wrap',9121:'edge optics block',9122:'rack pad',9123:'interlayer tunnel layer',9124:'power converter in base',
9130:'hex body',9131:'hollow core',9132:'ring root of manifold',9133:'equal-length (H-tree) coolant manifold',9140:'hex-capsule column',9141:'domed coolant cap',9142:'hex plan',9143:'capsule plan',9144:'square plan',9145:'hollow hex plan',
9150:'dimples',9151:'protrusions (pimples)',9152:'dimple plus protrusion',9153:'grooves',9154:'rifling',9155:'louvered or wavy plate',9160:'round feed tube',9161:'slot tunnel',9162:'deep channel',9163:'tunnel layer',
9170:'input light path',9171:'prism (colour split)',9172:'reverse prism (catch and recombine)',9173:'output path',9174:'PIN photodiode at catch point',9175:'monitor PIN diodes',9176:'edge or long-hop placement zone',
9180:'water cube in cap',9181:'water cube in base pocket',9182:'water cube in rack pad',9183:'clip-on water cube module',9184:'burst controller',
9190:'side power entry through rack pad',9191:'base converter zone',9192:'equal-length power grid',9193:'higher-voltage input',9194:'four-side feed ring',
9200:'logic stack',9201:'memory-cooling layer',9202:'memory stack',9203:'coolant tunnels',9210:'unit',9211:'spare unit',9212:'controller map-out and reroute',9213:'pre-tested sub-stack',9214:'spare core in field',
9220:'single crystal package',9221:'larger reticle-class crystal',9222:'crystal in superunit',9223:'rack link between crystals',
9230:'altermagnetic hold layer (logic)',9231:'altermagnetic hold layer (stack)',9232:'hybrid hold layer (altermagnet reference, ferromagnetic free layer)',9233:'event recorder',9234:'altermagnetic sensors',
**{9240+i:'assembly step: '+s.lower() for i,s in enumerate(steps)},
9250:'separate processor package',9251:'board hop',9252:'one-unit body',9253:'in-unit chip-to-chip link',9260:'light path without store-and-feed stages',9261:'bypassed store and feed',9262:'diode on necessary wire',
9270:'room structure',9271:'room',9272:'room wall',9273:'room door',9274:'catch prism in room',9275:'catch reverse prism in room',9276:'holdgate in room',9277:'PIN photodiode at room catch point',9278:'slide direction of rooms',9279:'spin direction of a room',9280:'channel or tunnel through room',9281:'light reflector at a chosen point',9282:'clear wall portion',9283:'opaque wall portion',9284:'leftover (stray) light contained in room',9285:'registered-light output',9286:'hollow core of room',9287:'cube room plan',9288:'hex room plan',9289:'honeycomb room plan',9290:'capsule room plan',9291:'hex-capsule room plan',9292:'room with its own setup (tailored)',9293:'rooms with the same setup',9294:'room structure at the unit edge optics block'}
if __name__=='__main__':
    import os
    for i,s in enumerate(figs,1): open(f'FIG-{i:02d}.svg','w').write(s)
    html='<html><head><style>@page{size:8.5in 11in;margin:0}body{margin:0}div{page-break-after:always;width:8.5in;height:11in}</style></head><body>'+''.join(f'<div>{s}</div>' for s in figs)+'</body></html>'
    open('PN-9A-drawings.html','w').write(html); print(len(figs),'figs',len(NUM),'numerals')
