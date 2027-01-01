import sys, math, json
sys.path.insert(0, '/workspace/legal/09-new-ideas/released-four-dec10')
from build_common import *
B='/workspace/legal/09-new-ideas'
def poly(pts, sw=1.6, dash=None):
    d=f' stroke-dasharray="{dash}"' if dash else ''
    return '<polygon points="'+' '.join(f'{x:.1f},{y:.1f}' for x,y in pts)+f'" stroke-width="{sw}"{d}/>'
def pl(pts, sw=1.6):
    return '<polyline points="'+' '.join(f'{x:.1f},{y:.1f}' for x,y in pts)+f'" stroke-width="{sw}"/>'
def circ(cx,cy,r,sw=1.6,dash=None):
    d=f' stroke-dasharray="{dash}"' if dash else ''
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" stroke-width="{sw}"{d}/>'
# ---------------- vessel figs ----------------
def v_fig1():
    s='<line x1="80" y1="420" x2="740" y2="420" stroke-dasharray="10 6"/>'+T(90,410,'waterline',11,'start')
    s+=circ(410,450,260,2.4)+lead(410+260*math.cos(-0.5),450+260*math.sin(-0.5),120,50,-40)
    hexp=[(410+170*math.cos(math.radians(60*i)),450+170*math.sin(math.radians(60*i))) for i in range(6)]
    s+=poly(hexp,2)+lead(hexp[5][0],hexp[5][1],110,90,-60)+lead(hexp[0][0],hexp[0][1],111,90,10)
    for a in range(0,360,45):
        x1=410+190*math.cos(math.radians(a)); y1=450+190*math.sin(math.radians(a)); x2=410+250*math.cos(math.radians(a)); y2=450+250*math.sin(math.radians(a))
        s+=f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke-width="1.2"/>'
    s+=lead(410+220*math.cos(math.radians(135)),450+220*math.sin(math.radians(135)),130,-60,-40)
    s+='<rect x="350" y="540" width="120" height="50"/>'+T(410,570,'low mass',11)+lead(350,565,112,-80,40)
    s+=circ(410,450,5)+T(425,445,'support axis',10,'start')+'<line x1="410" y1="450" x2="410" y2="565" stroke-dasharray="4 4"/>'+lead(410,510,113,-110,-10)
    s+='<rect x="380" y="400" width="60" height="40"/>'+T(410,425,'stack',10)+lead(440,410,150,120,-80)
    s+=circ(410,450,190,0.8,'4 4')+lead(410,260,136,60,-60)+lead(600,560,137,80,60)
    s+=T(408,780,'shell 120 may roll and pitch; inner hull 110 stays near upright on supports 130',11)
    return s
def v_fig2():
    s=''
    labels=[('131 magnetic, no contact',131),('132 rolling: spokes, sprocket-like rollers',132),('133 screws and reverse screws in grooves',133),('134 non-touching helical guides',134)]
    for i,(t,n) in enumerate(labels):
        cx=220+(i%2)*380; cy=300+(i//2)*360
        s+=circ(cx,cy,120,2)+circ(cx,cy,80,1.6)
        if n==131:
            for a in range(0,360,30):
                x=cx+100*math.cos(math.radians(a)); y=cy+100*math.sin(math.radians(a)); s+=f'<rect x="{x-6:.1f}" y="{y-6:.1f}" width="12" height="12"/>'
        if n==132:
            for a in range(0,360,30): s+=circ(cx+100*math.cos(math.radians(a)),cy+100*math.sin(math.radians(a)),16,1.2)
        if n==133:
            for k in range(-4,5): s+=f'<line x1="{cx+k*18-12}" y1="{cy-118}" x2="{cx+k*18+12}" y2="{cy-82}" stroke-width="1.2"/>'
            s+=f'<line x1="{cx-100}" y1="{cy}" x2="{cx+100}" y2="{cy}" stroke-dasharray="6 4"/>'
        if n==134:
            p1=[(cx-110+i2*5, cy+40*math.sin(i2*0.25)) for i2 in range(45)]; p2=[(cx-110+i2*5, cy+40*math.sin(i2*0.25+math.pi)) for i2 in range(45)]
            s+=pl(p1,1.6)+pl(p2,1.6)+lead(cx+40,cy+40*math.sin(30*0.25),135,60,60)
        s+=T(cx,cy+160,t,11)
    return s
def v_fig3():
    s=''
    shapes=[('140 V',[(-50,0),(50,0),(50,-25),(0,-55),(-50,-25)]),('142 W, sloped crotch roof',[(-50,0),(50,0),(50,-25),(25,-45),(0,-15),(-25,-45),(-50,-25)]),('144 Y',[(-50,0),(50,0),(50,-25),(3,-45),(3,-70),(-3,-70),(-3,-45),(-50,-25)]),
            ('145 multi-face, 4 faces',[(50*math.cos(math.pi*k/4),-45*math.sin(math.pi*k/4)) for k in range(5)]),('145 multi-face, 8 faces',[(50*math.cos(math.pi*k/8),-42*math.sin(math.pi*k/8)) for k in range(9)]),('146 hexagon lower half',[(-50,0),(50,0),(25,-40),(-25,-40)])]
    for i,(t,pts) in enumerate(shapes):
        cx=230+(i%2)*360; cy=230+(i//2)*260
        s+=poly([(cx+x*2.2,cy-y*2.2) for x,y in pts],2)+f'<line x1="{cx-150}" y1="{cy}" x2="{cx+150}" y2="{cy}" stroke-dasharray="8 5"/>'+T(cx,cy+190,t,12)
    s+=T(408,1000-40,'all at equal submerged area and waterline beam (RUNS R1); upright or inverted; keels and ridges 148 optional',11)
    return s
def v_fig5():
    s='<line x1="60" y1="180" x2="760" y2="180" stroke-dasharray="10 6"/>'+T(70,170,'sea surface',11,'start')
    s+='<path d="M60,180 '+' '.join(f'L{60+i*10},{180+18*math.sin(i*0.5)}' for i in range(71))+'" stroke-width="1"/>'
    s+='<line x1="110" y1="180" x2="110" y2="520"/>'+arrow(110,190,110,520)+T(120,360,'z >= 200 m and z >= (g T^2 / 2 pi) ln(1/r) / 2 pi',11,'start')+lead(110,450,161,60,40)
    s+='<rect x="250" y="520" width="380" height="90" rx="45"/>'+lead(630,560,163,40,0)
    for x in range(290,600,60): s+=f'<rect x="{x}" y="540" width="40" height="20"/>'
    s+=lead(330,550,164,-60,-40)+T(440,640,'quick-flood and vent valves; trim tanks 165; propulsion 166',11)
    s+='<line x1="60" y1="900" x2="760" y2="900" stroke-width="2.4"/>'+T(410,930,'sea floor deeper than z + hull height + margin',11)+lead(440,520,160,120,-80)
    return s
def v_fig6():
    s=''; r=40; dx=r*math.sqrt(3); lab=['W','E','D','V']
    for row in range(6):
        for col in range(6):
            cx=170+col*dx+(dx/2 if row%2 else 0); cy=230+row*r*1.5
            s+=poly([(cx+r*math.cos(math.radians(30+60*i)),cy+r*math.sin(math.radians(30+60*i))) for i in range(6)],1.6)+T(cx,cy+5,lab[(row*6+col)%4],12)
    s+=lead(170,230,162,-50,-50)+T(408,780,'W = water fill 167 (ballast, flush, reuse for energy, filter to drink); E = energy-store cell; D = dry; V = void',11)
    s+=T(408,800,'cells formed in quick-assembly interlocking layers; one breach floods one cell',11)
    return s
def v_fig8():
    s='<line x1="60" y1="300" x2="760" y2="300" stroke-dasharray="10 6"/>'
    s+='<path d="M60,300 '+' '.join(f'L{60+i*8},{300+30*math.sin(i*0.35)}' for i in range(40))+'" stroke-width="1.2"/>'
    for i,x in enumerate((360,470,580)):
        s+=f'<rect x="{x}" y="250" width="22" height="160"/>'+'<rect x="%d" y="250" width="22" height="20"/>'%x
    s+=lead(371,410,181,-40,60)+lead(482,330,183,60,-80)+'<line x1="620" y1="300" x2="620" y2="410"/>'+arrow(640,300,640,410)+T(650,360,'draft 182 >= 0.1 L',11,'start')
    s+='<rect x="120" y="210" width="40" height="30"/>'+lead(140,210,185,30,-50)
    s+=T(408,520,'wave travel  -->',12)+poly([(250,620),(560,620),(600,660),(560,700),(250,700)],2)+poly([(600,660),(650,640),(640,660),(650,680)],1.6)+lead(640,660,184,50,30)+T(408,740,'bow form of a vessel with forward splitter 184 (W or V)',11)
    return s
VF=[dict(title='Inner hull inside a free outer shell',svg=v_fig1()),dict(title='Support options between shell and inner hull',svg=v_fig2()),dict(title='Hull sections',svg=v_fig3()),
 dict(title='Stabilization stack and order of engagement',boxes=[dict(t='motion or vibration of the host'),dict(t='dampers take it first',n=151),dict(t='converter stores part of the damper work',n=152),dict(t='rate above gate 154? gyroscope engages',n=153),dict(t='controller with inertial sensors 157',n=155),dict(t='enclosure on shock mounts 158, heat path 159',n=156)]),
 dict(title='Surface-or-submerged sheltering hull and depth rule',svg=v_fig5()),dict(title='Hexagonal cell compartments with fills',svg=v_fig6()),
 dict(title='Sea-salt conversion and storage unit',layout='grid',cols=2,boxes=[dict(t='intake and filter',n=171),dict(t='separation by waste heat',n=172),dict(t='salt dryer',n=173),dict(t='salt heat store',n=174),dict(t='concentration store',n=175),dict(t='seawater cells',n=176),dict(t='controller',n=177),dict(t='fresher water',n=178)],links=[[0,1],[1,3],[3,5],[1,2],[2,4],[0,5],[2,7]]),
 dict(title='Wave-countering rows and forward splitter',svg=v_fig8()),
 dict(title='Build chain from today to the most advanced version',boxes=[dict(t='B0: bought gyro + regenerative dampers',n=201),dict(t='B1: damper-first order, rate gate, recapture',n=202),dict(t='B2: free shell on rolling supports, hex inner hull',n=203),dict(t='B3: magnetic or helical supports, hex cells, salt unit',n=204),dict(t='B4: own-unit panels and work units',n=205)],notes=['each stage stays selectable as a buyer option']),
 dict(title='Making and assembly steps',boxes=[dict(t='pick job, size and hull section'),dict(t='build inner hull and shell'),dict(t='fit supports, seals, cells, fills'),dict(t='fit stack, ballast, salt unit, rows'),dict(t='set gate, depth rule; test in steps')])]
# ---------------- trumpet figs ----------------
def t_fig1():
    s='<rect x="90" y="440" width="40" height="30"/>'+lead(110,440,310,-10,-50)
    s+='<line x1="130" y1="455" x2="260" y2="455" stroke-width="5"/>'+lead(200,455,311,0,50)
    s+=circ(268,455,10)+lead(268,445,320,10,-60)
    s+=pl([(278,450),(420,380),(560,380)],5)+'<rect x="440" y="350" width="80" height="60"/>'+T(480,385,'valves',10)+lead(520,360,331,40,-50)
    s+=pl([(560,380),(640,380)],5)+'<path d="M640,372 C700,372 720,330 740,300 L740,460 C720,430 700,388 640,388 Z" stroke-width="2"/>'+lead(740,300,335,20,-30)+lead(600,380,330,0,-60)
    s+=pl([(278,460),(360,540),(470,540)],2.6)+'<path d="M470,535 C520,535 535,510 550,495 L550,585 C535,570 520,545 470,545 Z" stroke-width="1.8"/>'+lead(550,495,345,30,-20)+lead(410,540,340,0,50)+lead(300,482,341,-60,40)
    s+=T(408,700,'junction 320 at 20 % to 35 % of the air-column length; short branch 340 narrowed at entry 341',11)
    return s
def t_fig2():
    s='<path d="M120,430 L380,430 L560,330 L700,330 M700,370 L560,370 L420,450 L560,530 L700,530 M700,550 L560,550 L380,470 L120,470" stroke-width="2"/>'
    s+=lead(380,430,320,-20,-60)+lead(560,540,341,0,60)+lead(650,330,330,0,-50)+lead(650,550,340,40,50)
    s+='<rect x="600" y="515" width="30" height="50"/>'+lead(615,515,350,-30,-60)
    s+=pl([(700,530),(740,530),(740,600),(700,600)],1.6)+lead(740,570,343,40,0)
    s+=T(408,700,'section of the Y-junction: smooth inner walls; narrowed entry to the short branch',11)
    return s
def t_fig4():
    s='<path d="M200,380 C260,380 300,420 340,450 L600,450 L600,470 L340,470 C300,500 260,540 200,540 Z" stroke-width="2"/>'+lead(220,400,361,-40,-50)
    s+='<rect x="420" y="380" width="80" height="60"/>'+'<line x1="440" y1="410" x2="480" y2="410" stroke-width="3"/>'+lead(500,390,362,60,-50)+'<line x1="460" y1="440" x2="460" y2="452"/>'+lead(460,446,363,-70,-80)
    s+=T(408,640,'cup 361 for the lips and a second vibrating element 362 fed through side port 363,',11)+T(408,658,'tuned to half or twice the lip rate and coupled to one branch',11)
    return s
TF=[dict(title='Two-branch instrument',svg=t_fig1()),dict(title='Junction in section',svg=t_fig2()),
 dict(title='Conversion kit on an existing trumpet',layout='grid',cols=2,boxes=[dict(t='Y-insert at 20-35 %',n=371),dict(t='narrowed side outlet',n=372),dict(t='short tube with slide',n=373),dict(t='second bell',n=374),dict(t='clamps to braces',n=375),dict(t='branch valve',n=376)],links=[[0,1],[1,3],[3,5],[0,2],[2,4]]),
 dict(title='Dual-source mouthpiece',svg=t_fig4()),
 dict(title='Modeled octave-pair counts (of 5 notes) by split point and narrowing',layout='grid',cols=3,boxes=[dict(t='0.30 m, 1.0',s='2'),dict(t='0.30 m, 0.75',s='3'),dict(t='0.30 m, 0.5',s='3'),dict(t='0.49 m, 1.0',s='3'),dict(t='0.49 m, 0.75',s='2'),dict(t='0.49 m, 0.5',s='2'),dict(t='at the bells',s='0 of 4')],notes=['MODELED, ASSUMED dimensions; see RUNS']),
 dict(title='Build chain from today to the most advanced version',boxes=[dict(t='T0: stock trumpet, divider at the bells',n=391),dict(t='T1: kit with early narrowed split',n=392),dict(t='T2: slide and branch valve; length set',n=393),dict(t='T3: new-built with second valve block',n=394),dict(t='T4: dual-source mouthpiece, own layout',n=395)],notes=['each stage stays selectable as a buyer option']),
 dict(title='Making, assembly and tuning steps',boxes=[dict(t='pick split point and narrowing'),dict(t='make the Y with smooth walls'),dict(t='join branches, bells and braces'),dict(t='step short-branch length; check lead harmonics'),dict(t='set slide; check single-bell mode')])]
# ---------------- chaos figs ----------------
def c_fig1():
    s='<rect x="100" y="380" width="620" height="120"/>'
    for i,x in enumerate(range(100,720,124)):
        s+=f'<line x1="{x}" y1="380" x2="{x}" y2="500" stroke-dasharray="4 4"/>'
        for k in range(3):
            y=395+k*35
            s+=(f'<line x1="{x+20}" y1="{y}" x2="{x+60}" y2="{y+25}" stroke-width="2"/>' if i%2==0 else f'<line x1="{x+20}" y1="{y+25}" x2="{x+60}" y2="{y}" stroke-width="2"/>')
    s+=arrow(60,440,100,440)+arrow(720,440,760,440)+lead(162,500,411,0,50)+lead(286,500,412,0,50)+lead(410,500,413,0,50)+lead(180,395,414,-40,-60)
    s+=T(408,640,'consecutive sections 411, 412, 413 turn the flow in crossing directions 415, 416;',11)+T(408,658,'cross displacement per section 417 at least 0.3 of the channel width',11)
    return s
def c_fig2():
    s='<rect x="120" y="640" width="580" height="30"/>'+lead(700,655,423,40,20)
    for layer in range(4):
        y=600-layer*90
        for x in range(150,680,50):
            s+=(f'<line x1="{x}" y1="{y}" x2="{x+30}" y2="{y-60}" stroke-width="2"/>' if layer%2==0 else f'<line x1="{x+30}" y1="{y}" x2="{x}" y2="{y-60}" stroke-width="2"/>')
    s+=lead(180,570,421,-60,0)+lead(210,480,422,-60,0)+T(408,740,'fin layers angled alternately; base plate 423 on the heat source',11)
    return s
def c_fig4():
    s='<rect x="100" y="300" width="40" height="300"/>'+'<line x1="140" y1="450" x2="520" y2="450" stroke-width="4"/>'+'<rect x="520" y="420" width="60" height="60"/>'+lead(550,420,431,30,-60)
    s+='<rect x="620" y="360" width="40" height="40"/>'+'<rect x="620" y="500" width="40" height="40"/>'+lead(660,380,434,50,-30)
    s+='<rect x="700" y="400" width="60" height="100"/>'+T(730,455,'latch',10)+lead(760,430,435,20,-60)
    s+='<rect x="300" y="470" width="80" height="40"/>'+lead(340,510,432,0,50)+'<rect x="300" y="620" width="80" height="40"/>'+T(340,645,'store',10)+lead(380,640,433,40,10)
    s+='<rect x="160" y="620" width="80" height="40"/>'+T(200,645,'sensor',10)+lead(160,640,436,-40,30)+'<rect x="160" y="720" width="160" height="40"/>'+T(240,745,'controller',10)+lead(320,740,437,40,10)
    s+=T(408,850,'linear setting: one rest position; bistable setting: two rest positions with snap-through',11)
    return s
CF=[dict(title='Alternating-turn coolant path',svg=c_fig1()),dict(title='Printed fin field with alternating fin layers',svg=c_fig2()),
 dict(title='Modeled stretching exponent per period against turning strength',layout='grid',cols=4,boxes=[dict(t='0.05',s='0.0148'),dict(t='0.1',s='0.0186'),dict(t='0.2',s='0.0413'),dict(t='0.3',s='0.2274'),dict(t='0.4',s='0.5423'),dict(t='0.6',s='1.4044'),dict(t='0.8',s='1.9205'),dict(t='one-way',s='0')],notes=['MODELED sine-flow map; see RUNS']),
 dict(title='Switchable harvester with hold-until-change latch',svg=c_fig4()),
 dict(title='Band rule 441',boxes=[dict(t='measure vibration spectrum',n=436),dict(t='most power below 0.8 x resonance: bistable'),dict(t='most power 0.8 to 1.2 x resonance: linear'),dict(t='wide band: keep higher measured output'),dict(t='latch 435 holds setting without power',n=435)]),
 dict(title='Waste-to-fuel mixing protocol',boxes=[dict(t='reactor with feed',n=451),dict(t='mix in first direction for a period',n=452),dict(t='mix in crossing direction next period'),dict(t='cross displacement >= 0.3 of width'),dict(t='mixers on work units or fixed',n=454)]),
 dict(title='Build chain from today to the most advanced version',boxes=[dict(t='C0: straight fins, fixed linear harvester',n=461),dict(t='C1: alternating ribs, 0.3 or more',n=462),dict(t='C2: printed alternating fin field',n=463),dict(t='C3: switchable harvester with latch',n=464),dict(t='C4: own units; mixing protocol',n=465)],notes=['each stage stays selectable as a buyer option']),
 dict(title='Making, assembly and test steps',boxes=[dict(t='cut or print sections and fin layers'),dict(t='join and seal'),dict(t='fit harvester parts and latch'),dict(t='program band rule and protocol'),dict(t='test heat, output and mixing vs baseline')])]
PK={'vessel':('packet-B2-vessel-gyro','JX-PPA-B2V','B2-vessel-gyro',VF),'trumpet':('packet-B2-two-note-trumpet','JX-PPA-B2T','B2-trumpet',TF),'chaos':('packet-B2-chaos-uses','JX-PPA-B2C','B2-chaos',CF)}
which=sys.argv[1:] or list(PK)
for k in which:
    d,D,stem,figs=PK[k]; P=B+'/'+d
    h=build_figs(figs,D,P+'/src/figs'); pdf(h,P+f'/{stem}-drawings.pdf')
    n=md_pdf(P+f'/src/{stem}-spec.md',P+f'/{stem}-specification.pdf',f'{D} specification')
    s=open(P+f'/src/{stem}-spec.md').read()
    print(k,'spec pages',n,'sheets',pages(P+f'/{stem}-drawings.pdf'),'abstract words',len(s.split('## 8. ABSTRACT')[1].split()))
