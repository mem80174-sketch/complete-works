import math, os
W,H=1000,760
def svg(body,fig):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 {W} {H}" font-family="Arial, Helvetica, sans-serif">
<rect x="0" y="0" width="{W}" height="{H}" fill="white"/>
<g stroke="black" fill="none" stroke-width="2">{body}</g>
<text x="{W/2}" y="{H-20}" text-anchor="middle" font-size="30" font-weight="bold">{fig}</text>
</svg>'''
def t(x,y,s,size=18,anchor="start"): return f'<text x="{x}" y="{y}" font-size="{size}" stroke="none" fill="black" text-anchor="{anchor}">{s}</text>'
def lead(x1,y1,x2,y2,n):
    anc="start" if x2>=x1 else "end"; dx=5 if x2>=x1 else -5
    return f'<path d="M{x1},{y1} Q{(x1+x2)/2+15},{(y1+y2)/2-15} {x2},{y2}" stroke-width="1.2"/>'+t(x2+dx,y2+6,n,20,anc)
def box(x,y,w,h,label,n=None,rx=0):
    s=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}"/>'
    lines=label.split("|")
    for i,l in enumerate(lines): s+=t(x+w/2,y+h/2+6+(i-(len(lines)-1)/2)*20,l,19,"middle")
    if n: s+=t(x+w-5,y-6,n,20,"end")
    return s
def arrow(x1,y1,x2,y2,label=""):
    a=math.atan2(y2-y1,x2-x1); L=13
    p1=(x2-L*math.cos(a-0.4),y2-L*math.sin(a-0.4)); p2=(x2-L*math.cos(a+0.4),y2-L*math.sin(a+0.4))
    s=f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"/><polygon points="{x2},{y2} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="black"/>'
    if label: s+=t((x1+x2)/2+6,(y1+y2)/2-8,label,19)
    return s
def flow(steps,y=120,h=70):
    b=""
    for i,s in enumerate(steps):
        yy=y+i*(h+30); b+=box(300,yy,400,h,s,None,10)
        if i<len(steps)-1: b+=arrow(500,yy+h,500,yy+h+30)
    return b
F={}
# ---------- NP-1
b='<path d="M60,430 L60,260 L180,200 L880,200 L940,260 L940,430 Z"/><circle cx="190" cy="450" r="40"/><circle cx="800" cy="450" r="40"/>'
b+='<rect x="360" y="225" width="520" height="190" stroke-dasharray="10 6"/>'  # bay 20
b+='<rect x="520" y="345" width="220" height="18"/><path d="M540,363 L720,410 M720,363 L540,410"/>' # lift 28
b+='<rect x="380" y="245" width="90" height="60"/><rect x="780" y="245" width="80" height="60"/>' # bins 22
b+='<path d="M880,430 L985,470" stroke-width="5"/>' # ramp 24
b+='<path d="M360,225 L360,180 L700,180 L700,225"/>' # wall 26 raised outline
b+='<line x1="330" y1="430" x2="330" y2="500"/><line x1="910" y1="430" x2="910" y2="500"/><rect x="310" y="500" width="40" height="8"/><rect x="890" y="500" width="40" height="8"/>' #44
b+='<rect x="90" y="340" width="170" height="60"/><rect x="90" y="270" width="90" height="50"/><rect x="200" y="270" width="60" height="50"/>' #14,16,12
b+='<circle cx="900" cy="235" r="9"/><circle cx="75" cy="300" r="9"/><rect x="560" y="160" width="40" height="20"/>' #30,32
b+='<rect x="400" y="320" width="20" height="90"/>' #54 robot arm
b+=lead(60,330,25,140,"10")+lead(230,300,250,120,"12")+lead(175,375,120,580,"14")+lead(130,290,90,160,"16")+lead(620,230,640,110,"20")+lead(425,250,330,130,"22")+lead(950,455,975,560,"24")+lead(520,180,480,90,"26")+lead(700,357,760,560,"28")+lead(900,235,960,150,"30")+lead(75,300,30,230,"30")+lead(580,160,600,80,"32")+lead(910,505,880,620,"44")+lead(330,505,260,620,"44")+lead(410,380,380,600,"54")
F['NP-1-fig1']=svg(b,"FIG. 1")
b=box(370,70,260,80,"Deployment|controller","40")
items=[("Drive-|inhibit","42"),("Stabiliser|load","44"),("Level|sensor","45"),("People-|clear zone","46"),("Operator|ack. input","47"),("Load|retention","48"),("Stowage|latches","52")]
for i,(l,n) in enumerate(items):
    x=20+i*140; b+=box(x,260,120,80,l,n)+arrow(x+60,260,500,150)
b+=box(370,460,260,80,"Bay and lift|actuators","58")+arrow(500,150,500,460)
b+=box(720,460,240,80,"Emergency|stop","50")+arrow(720,500,630,500)
b+=box(40,460,240,80,"Advisory|computing system","56")+'<line x1="280" y1="500" x2="370" y2="500" stroke-dasharray="6 5"/>'
b+=box(370,600,260,60,"Robot arm","54")+arrow(500,540,500,600)
F['NP-1-fig2']=svg(b,"FIG. 2")
states=["S0","S1","S2","S3","S4","S5","S6"]
b=""
for i,s in enumerate(states):
    x=30+i*137; b+=f'<rect x="{x}" y="280" width="105" height="80" rx="18"/>'+t(x+52,328,s,22,"middle")
    if i<6: b+=arrow(x+105,320,x+137,320)
conds=["park","42","44, 45","46, 47","48","work"]
for i,c in enumerate(conds): b+=t(30+i*137+121,262,c,19,"middle")
b+='<path d="M905,360 C905,520 85,520 85,362"/>'+arrow(88,380,85,362)+t(500,500,"reverse; release 42 only when 52 secured",19,"middle")
F['NP-1-fig3']=svg(b,"FIG. 3")
b='<rect x="80" y="170" width="840" height="320"/><rect x="300" y="90" width="500" height="80" stroke-dasharray="10 6"/>'
b+='<rect x="100" y="190" width="160" height="280"/>'
b+='<line x1="280" y1="330" x2="900" y2="330" stroke-dasharray="14 8"/><rect x="430" y="300" width="220" height="60"/>'
b+='<rect x="900" y="280" width="20" height="100" stroke-width="5"/><rect x="560" y="470" width="110" height="20" stroke-width="5"/>'
b+='<rect x="300" y="390" width="70" height="80"/><rect x="380" y="390" width="70" height="80"/><rect x="460" y="390" width="70" height="80"/>'
b+='<rect x="700" y="200" width="160" height="70"/>'
b+=lead(800,410,840,600,"60")+lead(600,330,620,250,"62")+lead(910,330,960,600,"64")+lead(615,480,640,640,"66")+lead(550,130,600,50,"26")+lead(780,235,880,130,"68")+lead(415,430,330,620,"70")+lead(180,330,120,600,"16")
F['NP-1-fig4']=svg(b,"FIG. 4")
b='<rect x="60" y="180" width="880" height="320"/><rect x="80" y="200" width="140" height="280"/>'
b+='<rect x="240" y="200" width="380" height="280" stroke-dasharray="10 6"/><rect x="640" y="200" width="280" height="280" stroke-dasharray="4 4"/>'
b+='<rect x="340" y="300" width="200" height="90"/><line x1="260" y1="230" x2="600" y2="230" stroke-width="4"/><rect x="420" y="222" width="30" height="40"/>'
b+='<line x1="660" y1="340" x2="900" y2="340" stroke-dasharray="14 8"/><rect x="920" y="300" width="18" height="80" stroke-width="5"/>'
b+='<rect x="100" y="380" width="100" height="60"/>'
b+=lead(240,480,200,620,"20")+lead(440,345,420,620,"28")+lead(435,262,470,120,"54")+lead(300,230,280,120,"55")+lead(780,470,800,620,"60")+lead(760,340,760,140,"62")+lead(930,340,980,140,"64")+lead(150,410,110,620,"40")+lead(60,240,25,120,"10")
F['NP-1-fig5']=svg(b,"FIG. 5")
b='<rect x="60" y="300" width="220" height="130"/><circle cx="110" cy="450" r="30"/><circle cx="230" cy="450" r="30"/>'
b+='<line x1="280" y1="400" x2="380" y2="400" stroke-width="4"/><circle cx="380" cy="400" r="8"/>'
b+='<rect x="380" y="240" width="540" height="190"/><rect x="430" y="260" width="440" height="150" stroke-dasharray="10 6"/><circle cx="700" cy="450" r="30"/><circle cx="780" cy="450" r="30"/>'
b+='<line x1="420" y1="430" x2="420" y2="500"/><rect x="400" y="500" width="40" height="8"/><line x1="900" y1="430" x2="900" y2="500"/><rect x="880" y="500" width="40" height="8"/>'
b+=lead(150,330,120,180,"84")+lead(330,400,330,560,"82")+lead(650,245,680,140,"80")+lead(600,300,560,180,"20")+lead(900,505,940,620,"44")
F['NP-1-fig6']=svg(b,"FIG. 6")
# ---------- NP-2
b='<path d="M100,320 L700,320 L900,230 L300,230 Z"/><path d="M100,320 L100,520 L700,520 L700,320"/><path d="M700,520 L900,430 L900,230"/>'
for r in range(3):
    for c in range(6):
        x=140+c*90; y=350+r*55; b+=f'<rect x="{x}" y="{y}" width="50" height="32"/>'
b+=lead(400,280,420,130,"102")+lead(165,365,60,620,"104")+lead(100,320,40,250,"100")
F['NP-2-fig1']=svg(b,"FIG. 1")
b='<rect x="100" y="200" width="800" height="300"/><rect x="80" y="180" width="840" height="340" stroke-dasharray="10 6"/><rect x="100" y="190" width="800" height="10"/>'
b+='<line x1="50" y1="430" x2="950" y2="430" stroke-width="1" stroke-dasharray="20 6 4 6"/>'
for i in range(6):
    x=200+i*120; b+=f'<line x1="{x}" y1="480" x2="{x}" y2="110" stroke-width="5"/><rect x="{x-25}" y="88" width="50" height="22"/>'+''.join(f'<line x1="{x-25}" y1="{91+k*6}" x2="{x+25}" y2="{91+k*6}" stroke-width="1"/>' for k in range(4))
b+='<rect x="760" y="560" width="140" height="60"/><path d="M830,560 L830,490 L300,490"/>'
b+=lead(200,465,140,620,"112")+lead(320,150,380,60,"114")+lead(445,95,520,40,"116")+lead(90,320,30,140,"120")+lead(900,590,950,650,"122")+lead(600,490,640,560,"124")+lead(560,195,650,160,"126")+lead(680,300,760,330,"110")+lead(400,350,420,400,"102")
F['NP-2-fig2']=svg(b,"FIG. 2")
F['NP-2-fig3']=svg(flow(["S1  Lay out cell grid 104 and|thermosyphon frame on base","S2  Apply fibre-slurry layer|(50 mm to 150 mm)","S3  Freeze layer; repeat S2-S3","S4  Apply insulation 120|and wear skin 126","S5  Connect backup chiller 122","S6  Cold-cure body 102","S7  Flood basin; float out"],40,62),"FIG. 3")
b=box(80,150,240,90,"Temperature|sensors","130")+box(80,380,240,90,"Strain|gauges","132")+box(400,260,200,90,"Controller","134")+box(700,150,240,90,"Backup|chiller","122")+box(700,380,240,90,"Alarm and|repair log")
b+=arrow(320,195,400,290)+arrow(320,425,400,320)+arrow(600,290,700,195)+arrow(600,320,700,425)
F['NP-2-fig4']=svg(b,"FIG. 4")
b='<rect x="120" y="180" width="760" height="320" rx="30" stroke-width="6"/><rect x="150" y="210" width="700" height="260" rx="10"/>'
for r in range(2):
    for c in range(5): b+=f'<rect x="{190+c*130}" y="{240+r*110}" width="100" height="80" stroke-dasharray="6 4"/>'
b+='<path d="M120,160 L880,160" stroke-width="3" stroke-dasharray="3 5"/>'
b+=lead(500,180,560,80,"206")+lead(240,280,170,620,"204")+lead(800,440,860,620,"202")+lead(300,160,260,80,"208")+lead(120,340,50,260,"200")
F['NP-2-fig5']=svg(b,"FIG. 5")
b=''
for i in range(3): b+=f'<rect x="{80+i*190}" y="200" width="170" height="320"/>'
for i in range(2): b+=f'<rect x="{680+i*150}" y="200" width="130" height="320" rx="20" stroke-width="5"/>'
for x in (250,440,630,810): b+=f'<rect x="{x}" y="320" width="20" height="80" fill="black"/>'
b+='<rect x="60" y="180" width="910" height="360" stroke-dasharray="12 8"/>'
b+=lead(160,360,140,640,"100")+lead(740,360,740,640,"200")+lead(640,360,600,120,"302")+lead(60,300,25,120,"300")
F['NP-2-fig6']=svg(b,"FIG. 6")
# ---------- NP-3
b='<path d="M120,180 L120,560 Q120,620 180,620 L820,620 Q880,620 880,560 L880,180" stroke-width="6"/>'
b+='<path d="M120,560 Q120,620 180,620 L820,620 Q880,620 880,560" stroke-width="10"/>'
b+='<line x1="200" y1="180" x2="200" y2="580"/><line x1="800" y1="180" x2="800" y2="580"/><line x1="200" y1="580" x2="800" y2="580"/>'
for y in (180,300,420): b+=f'<line x1="120" y1="{y}" x2="880" y2="{y}" stroke-width="3"/><line x1="120" y1="{y+10}" x2="880" y2="{y+10}" stroke-width="1"/>'
b+='<line x1="500" y1="190" x2="500" y2="580" stroke-width="3"/><line x1="510" y1="190" x2="510" y2="580" stroke-width="1"/>'
b+='<path d="M640,180 L640,60 L780,60 L800,180"/>'
for yy in range(320,560,40):
    for xx in (125,160): b+=f'<rect x="{xx}" y="{yy}" width="32" height="34"/>'
b+=lead(880,450,950,450,"100")+lead(500,620,520,700,"102")+lead(300,305,330,250,"120")+lead(505,450,560,480,"130")+lead(700,60,760,30,"140")+lead(140,400,40,360,"210")+lead(180,520,40,560,"214")+lead(600,520,640,540,"220")
F['NP-3-fig1']=svg(b,"FIG. 1")
b='<rect x="80" y="160" width="400" height="14"/><rect x="80" y="286" width="400" height="14"/>'
for i in range(5): x=100+i*80; b+=f'<path d="M{x},174 L{x+40},286 L{x+80},174" />'
b+='<rect x="170" y="182" width="0" height="0"/><circle cx="140" cy="176" r="6" fill="black"/><circle cx="220" cy="176" r="6" fill="black"/><path d="M340,180 L380,280 L420,180 Z" stroke-dasharray="3 3"/>'
b+='<rect x="560" y="160" width="380" height="14"/>'
for i in range(5): x=590+i*80; b+=f'<rect x="{x}" y="174" width="10" height="110"/><rect x="{x-20}" y="284" width="50" height="10"/>'
b+=lead(250,160,280,90,"202")+lead(250,300,280,380,"204")+lead(160,230,120,380,"206")+lead(140,176,90,90,"208")+lead(380,230,420,380,"209")+lead(80,230,30,230,"200")+lead(760,230,800,380,"250")
F['NP-3-fig2']=svg(b,"FIG. 2")
b='<rect x="100" y="200" width="800" height="24"/><rect x="100" y="360" width="800" height="24"/>'
for i in range(12): x=140+i*65; b+=f'<line x1="{x}" y1="224" x2="{x}" y2="360" stroke-width="4"/>'
for i in range(60):
    import random; random.seed(i); b+=f'<circle cx="{110+random.random()*780:.0f}" cy="{235+random.random()*115:.0f}" r="3" stroke-width="1"/>'
b+=lead(500,212,560,110,"302")+lead(300,372,240,480,"304")+lead(205,300,150,120,"306")+lead(700,300,760,480,"308")+lead(100,200,50,160,"300")
F['NP-3-fig3']=svg(b,"FIG. 3")
b='<rect x="80" y="150" width="380" height="400"/><rect x="540" y="150" width="380" height="400"/>'
for k in range(10): b+=f'<line x1="80" y1="{250+k*30}" x2="460" y2="{250+k*30}" stroke-width="1"/>'
for r in range(6):
    for c in range(3): b+=f'<rect x="{555+c*120}" y="{165+r*63}" width="110" height="55"/>'
for x in (545+120,545+240): b+=f'<line x1="{x}" y1="150" x2="{x}" y2="550" stroke-dasharray="2 4"/>'
b+='<path d="M80,330 l-35,-16 l0,32 z" fill="black"/><path d="M540,330 l-35,-16 l0,32 z" fill="black"/>'
b+=lead(300,200,340,100,"210")+lead(760,200,800,100,"210")+lead(610,190,600,640,"214")+lead(667,300,700,640,"216")+lead(785,400,850,640,"218")
F['NP-3-fig4']=svg(b,"FIG. 4")
F['NP-3-fig5']=svg(flow(["S1  Produce laser-welded sandwich|panels 200 on automated line","S2  Assemble decks 120 and|bulkheads 130 into modules","S3  Install foam-glass blocks 214|with grid 218 in outboard voids 210","S4  Outfit modules under cover","S5  Lift and join blocks in dock","S6  Erect and close hull","S7  Flood dock; float out"],40,62),"FIG. 5")
b=box(40,80,200,110,"Material|yard","402")+box(300,60,260,90,"Laser panel|line","404")+box(300,190,260,90,"SCS panel|line","406")+box(620,60,200,90,"Composite|shop","408")
b+=box(300,340,520,110,"Covered block halls","410")
b+='<rect x="120" y="500" width="760" height="150" stroke-width="4"/>'+t(500,585,"Graving dock",19,"middle")+t(870,492,"414",20,"end")
b+='<line x1="100" y1="480" x2="900" y2="480" stroke-width="3"/><line x1="100" y1="665" x2="900" y2="665" stroke-width="3"/>'+t(905,475,"412",20,"start")
b+='<rect x="880" y="540" width="14" height="70" fill="black"/>'+lead(894,575,940,520,"416")
b+='<rect x="910" y="620" width="70" height="40"/>'+lead(945,660,960,700,"418")
b+=arrow(240,135,300,105)+arrow(240,150,300,235)+arrow(430,150,430,190)+arrow(430,280,430,340)+arrow(720,150,720,340)+arrow(560,450,560,500)
b+=lead(60,190,50,250,"400")
F['NP-3-fig7']=svg(b,"FIG. 7")
b='<path d="M120,180 L120,560 Q120,620 180,620 L820,620 Q880,620 880,560 L880,180" stroke-width="3"/><path d="M150,180 L150,560 Q150,590 180,590 L820,590 Q850,590 850,560 L850,180" stroke-width="3"/>'
for i in range(30):
    import random; random.seed(100+i); b+=f'<circle cx="{124+random.random()*22:.0f}" cy="{190+random.random()*360:.0f}" r="2" stroke-width="1"/>'
for y in (180,300,420): b+=f'<line x1="150" y1="{y}" x2="850" y2="{y}" stroke-width="3"/><line x1="150" y1="{y+10}" x2="850" y2="{y+10}" stroke-width="1"/>'
b+='<line x1="500" y1="190" x2="500" y2="590" stroke-width="3"/><path d="M640,180 L640,60 L780,60 L800,180"/>'
for yy in range(320,560,40): b+=f'<rect x="160" y="{yy}" width="34" height="34"/>'
b+=lead(120,400,40,400,"300")+lead(300,305,330,250,"120")+lead(500,500,560,520,"130")+lead(700,60,760,30,"140")+lead(177,480,260,660,"214")
F['NP-3-fig6']=svg(b,"FIG. 6")
# ---------- NP-4
b=box(40,120,300,240,"","10")+box(60,150,120,60,"Firm","12")+box(200,150,120,60,"Batteries","14")+box(60,260,120,60,"Solar","16")
b+=box(420,120,180,240,"MV tie","20")+box(440,250,140,50,"SST","22")
b+=box(700,120,260,240,"Campus","30")+box(720,250,220,40,"DC bus","24")+box(720,300,100,45,"Racks","34")
b+=box(420,500,180,90,"Public grid","40")+box(40,500,300,90,"Controller","50")+box(700,500,260,90,"Spare transformer|pool","26")
b+=arrow(340,240,420,240)+arrow(600,240,700,240)+arrow(510,360,510,500)+arrow(510,500,510,360)+'<line x1="340" y1="545" x2="420" y2="545" stroke-dasharray="6 5"/>'+'<line x1="190" y1="500" x2="190" y2="360" stroke-dasharray="6 5"/>'
F['NP-4-fig1']=svg(b,"FIG. 1")
F['NP-4-fig2']=svg(flow(["S1  Supply campus 30 from island 10;|export surplus to grid 40","S2  Receive grid-stress signal","S3  Stop grid import to campus 30","S4  Carry campus on batteries 14 and|island; continue or increase export","S5  Resume normal operation"],80,80),"FIG. 2")
b=box(60,140,240,110,"Racks 34|cold plates","68")+box(380,140,240,110,"Dry coolers","62")+box(700,140,240,110,"Adiabatic stage","63")
b+=box(380,380,240,110,"Heat pumps","64")+box(700,380,240,110,"Heat network","70")+box(60,380,240,110,"Thermal store","66")
b+=arrow(300,195,380,195,"60")+arrow(620,195,700,195)+arrow(500,250,500,380)+arrow(620,435,700,435)+arrow(180,250,180,380)+arrow(300,435,380,250)
F['NP-4-fig3']=svg(b,"FIG. 3")
b=box(80,100,840,400,"","32")
for r in range(3):
    for c in range(8): b+=f'<rect x="{120+c*70}" y="{140+r*80}" width="50" height="60"/>'
b+=box(700,140,190,90,"Power skid","36")+box(700,270,190,90,"Cooling skid","38")+box(120,400,520,60,"Optical fabric","37")
b+=lead(145,170,60,600,"34")
F['NP-4-fig4']=svg(b,"FIG. 4")
b=box(360,100,280,120,"Power island","10")+box(360,330,280,90,"Tie","20")+box(80,520,300,110,"Campus","30")+box(620,520,300,110,"Fab facility","80")
b+=arrow(500,220,500,330)+arrow(450,420,230,520)+arrow(550,420,770,520)
F['NP-4-fig5']=svg(b,"FIG. 5")
# ---------- NP-5
b='<rect x="400" y="260" width="200" height="180"/>'
for i in range(4): b+=f'<rect x="{420+i*45}" y="290" width="30" height="120"/>'
b+='<rect x="60" y="300" width="300" height="100"/><rect x="640" y="300" width="300" height="100"/>'
for x in range(60,360,50): b+=f'<line x1="{x}" y1="300" x2="{x}" y2="400" stroke-width="1"/>'
for x in range(640,940,50): b+=f'<line x1="{x}" y1="300" x2="{x}" y2="400" stroke-width="1"/>'
b+='<line x1="360" y1="350" x2="400" y2="350"/><line x1="600" y1="350" x2="640" y2="350"/>'
b+='<rect x="440" y="80" width="120" height="180"/><rect x="440" y="440" width="120" height="180"/>'
b+=lead(200,300,180,200,"110")+lead(435,350,330,520,"120")+lead(500,130,600,120,"130")+lead(400,270,330,240,"100")
F['NP-5-fig1']=svg(b,"FIG. 1")
b=box(80,260,200,110,"Accelerators","120")+box(360,260,200,110,"Cold plates","122")+box(640,260,240,110,"Pumped loop","124")+box(640,480,240,110,"Radiators","130")
b+=arrow(280,315,360,315)+arrow(560,315,640,315)+arrow(760,370,760,480)+arrow(880,535,960,535)+t(960,520,"to space",19,"end")
F['NP-5-fig2']=svg(b,"FIG. 2")
b=box(60,500,240,100,"Ground|scheduler","170")+box(360,500,260,100,"Ground station","160")+box(680,500,260,100,"Ground computing|facility","180")
b+=box(300,110,200,100,"Block","100")+box(640,110,200,100,"Block","100")
b+=arrow(420,210,470,500,"140")+arrow(180,500,360,210)+arrow(500,160,640,160,"145")+'<path d="M740,210 L740,320 L560,320 L540,500" stroke-dasharray="8 6"/>'+t(750,300,"150",18)
b+='<line x1="300" y1="550" x2="360" y2="550"/><line x1="620" y1="550" x2="680" y2="550"/>'
F['NP-5-fig3']=svg(b,"FIG. 3")
F['NP-5-fig4']=svg(flow(["S1  Launch pack 200 to orbit","S2  Charge pack from sunlight","S3  Re-enter behind heat shield 210","S4  Land with guided landing system 220","S5  Discharge into grid connection 230"],80,80),"FIG. 4")
b=box(300,120,400,180,"Compute block","100")+box(330,200,140,60,"Arrays","110")+box(520,200,150,60,"Port","240")
b+=box(200,440,160,120,"Pack","200")+box(420,440,160,120,"Pack","200")+box(640,440,160,120,"Pack","200")
b+='<path d="M200,560 L360,560 L340,600 L220,600 Z"/>'+lead(280,600,240,690,"210")+'<path d="M480,440 L500,400 L520,440" />'+lead(500,400,600,380,"220")
b+=arrow(595,260,500,440)+arrow(595,260,720,440)+arrow(595,260,280,440)
b+=box(820,600,160,70,"Grid","230")
F['NP-5-fig5']=svg(b,"FIG. 5")
# ---------- NP-6
b='<rect x="40" y="60" width="920" height="600" stroke-dasharray="14 8"/>'
for i in range(4): b+=box(80+i*220,100,180,160,"Fab pad","12")
b+='<rect x="60" y="300" width="880" height="40"/>'+lead(500,320,520,380,"14")
b+=box(80,400,190,140,"Precast|yard","30")+box(300,400,190,140,"Gas|island","40")+box(520,400,190,140,"Power|island","50")+box(740,400,180,140,"Tool hall","60")
b+=box(80,570,190,70,"Buffer store","70")+box(740,570,180,70,"Campus","90")+lead(40,200,20,40,"10")
F['NP-6-fig1']=svg(b,"FIG. 1")
b=box(40,120,200,110,"Bays","22")+box(280,120,200,110,"Precast|elements","24")+box(520,120,200,110,"Cleanroom|modules","26")+box(760,120,200,110,"Sub-fab|skids","28")
b+=box(300,430,400,140,"Fab building","20A")+t(500,350,"Kit 20",22,"middle")
for x in (140,380,620,860): b+=arrow(x,230,500,430)
F['NP-6-fig2']=svg(b,"FIG. 2")
b=box(60,100,260,120,"Air separation|(nitrogen)","41")+box(60,280,260,120,"Ne, Kr, Xe|columns","42")+box(60,460,260,120,"Helium|recovery","44")+box(380,280,240,120,"NF3 / WF6|plant","46")
b+=box(700,100,240,480,"Piping to each fab|and outside customers","48")
b+=arrow(320,160,700,160)+arrow(320,340,380,340)+arrow(620,340,700,340)+arrow(320,520,700,520)+arrow(190,220,190,280)
F['NP-6-fig3']=svg(b,"FIG. 3")
b=box(360,80,280,110,"Power island","50")
for i,l in enumerate(["T1","T2","T3"]): b+=box(120+i*300,280,160,80,l,"52")
for i,l in enumerate(["Fab A","Fab B","Fab C"]): b+=box(100+i*300,470,200,90,l)
for i in range(3): b+=arrow(500,190,200+i*300,280)+arrow(200+i*300,360,200+i*300,470)
F['NP-6-fig4']=svg(b,"FIG. 4")
F['NP-6-fig5']=svg(flow(["S1  Pre-grade pads 12 and corridors 14","S2  Cast precast elements 24 in|reusable molds at yard 30","S3  Erect structural bays 22","S4  Install cleanroom modules 26","S5  Crane in tested sub-fab skids 28","S6  Connect to gas island 40|and power island 50"],50,70),"FIG. 5")
for k,v in F.items():
    n=k.split('-')[1]; d=f'../NP-{n}/drawings'; os.makedirs(d,exist_ok=True); open(f'{d}/{k}.svg','w').write(v)
print(len(F))
