#!/usr/bin/env python3
"""PPA-18 black-and-white patent-style drawings. Private. Not filed."""
import os, html, math
D=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(D,'..','svg'); os.makedirs(OUT,exist_ok=True)
N=10; E=html.escape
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
def hexa(cx,cy,r):
    import math
    pts=' '.join(f'{cx+r*math.cos(math.radians(60*k+30)):.0f},{cy+r*math.sin(math.radians(60*k+30)):.0f}' for k in range(6))
    return f'<polygon points="{pts}" fill="none" stroke="black" stroke-width="3"/>'
LEAVES=[]
def f1():
    e=[T(408,95,'EQUAL-LENGTH BRANCHING SUPERLINK 100',14,b=True)]
    e+=B(330,120,156,46,'POWER SOURCE',110)+A(408,166,408,196)
    e+=B(370,196,76,34,'ROOT',112,fs=11)
    # H-tree, 3 levels
    def h(x,y,L,lvl,horiz):
        o=[]
        if lvl==0: LEAVES.append((x,y)); o+=C(x,y,6,'black'); return o
        if horiz: o+=L_(x-L,y,x+L,y); kids=[(x-L,y),(x+L,y)]
        else: o+=L_(x,y-L,x,y+L); kids=[(x,y-L),(x,y+L)]
        for kx,ky in kids: o+=h(kx,ky,L/1.414,lvl-1,not horiz)
        return o
    global L_; L_=lambda a,b,c,d: L(a,b,c,d,3)
    e+=L(408,230,408,420,3)+h(408,420,190,5,True)
    e+=REF(408,420,520,250,114)+REF(218,420,140,300,116)
    e+=REF(LEAVES[0][0],LEAVES[0][1],60,600,118)
    e+=[T(408,660,'chain carried by the superlink (levels):',13)]
    xs=[(60,'CHAMBERED CABLES +\nSUPER CABLE',120),(250,'MEMORY\nTOWERS',122),(440,'RACK\nWRAPS',124),(620,'PULL-OUT\nBOARD RACKS',126)]
    for i,(x,lab,n) in enumerate(xs):
        e+=B(x,690,150,80,lab,n,fs=12)
        if i: e+=A(x-40,730,x,730)
    e+=[T(408,830,'every end point at the same path length from the root',13,it=True)]
    save(1,e)
def f2():
    e=B(250,100,316,60,'CONTROL LAYER',130)
    xs=[60,250,440]
    for i,x in enumerate(xs):
        e+=B(x,260,150,70,f'UNIT GROUP {i+1}',None)+L(408,160,x+75,260,2,True)
    e+=[T(135,355,'spare out',12),T(325,355,'spare in',12)]+A(210,295,250,295)
    e+=B(640,250,140,90,'OPTED-OUT\nBRANCH',132,fs=12)+B(600,270,30,50,'',None)+REF(615,295,600,380,134)
    e+=[T(408,470,'MAIN BRANCH',13)]+L(120,500,700,500,4)
    e+=[f'<line x1="380" y1="490" x2="420" y2="510" stroke="black" stroke-width="3"/>',f'<line x1="420" y1="490" x2="380" y2="510" stroke="black" stroke-width="3"/>']+REF(400,500,460,560,138)
    e+=P('M220,500 L220,640 L600,640 L600,500',3,dash=True)+REF(410,640,480,700,136)
    e+=[T(408,760,'separated alternate branch feeds around a broken or attacked link',13,it=True)]
    save(2,e)
def f3():
    e=[f'<rect x="80" y="100" width="656" height="760" fill="none" stroke="black" stroke-width="3"/>',T(408,90,'UNIT 300',13)]
    e+=REF(80,300,40,300,300)
    e+=B(120,140,180,90,'BASELINE\nENERGY\n(before loads)',310,fs=12)+B(318,140,180,90,'EFFECTIVE\nENERGY\n(environment)',320,fs=12)+B(516,140,180,90,'MOLAR HEAT\nCONTENT\n(per substance)',330,fs=12)
    e+=B(120,330,180,70,'MEASURED\nENERGY',340,fs=12)
    e+=B(318,320,378,100,'LEDGER\nmeasured − baseline = load + losses',350,fs=12)
    for x in (210,408,606): e+=A(x,230,min(max(x,360),650),320)
    e+=A(300,365,318,365)
    e+=B(258,500,300,70,'CONTROL LAYER',360)+A(507,420,408,500)
    for i,t in enumerate(['schedule work','route power / coolant','size stores · pick phase change','place recapture · flag fault']):
        e+=B(120+(i%2)*300,620+(i//2)*100,276,64,t,None,fs=12)
    e+=A(408,570,258,620)+A(408,570,558,620)
    save(3,e)
def f4():
    e=[T(408,95,'ENERGY-LOSS PATH 400',14,b=True)]+L(80,130,736,130,4)
    forms=[('HEAT',402),('VIBRATION',404),('STRAY LIGHT',406),('STRAY RADIO',408),('LEFTOVER\nCHARGE',410),('WARM\nEXHAUST',412)]
    for i,(t,n) in enumerate(forms): e+=B(70+i*115,160,104,70,t,n,fs=11)
    e+=B(120,290,576,100,'',None)+[T(408,312,'FOLLOWER STAGE (tracks the loss path) 420',13)]
    e+=B(240,330,336,46,'CAPTURE ELEMENTS',422,fs=11)
    for i in range(6): e+=A(122+i*115,230,min(max(122+i*115,140),680),290)
    e+=B(300,440,216,60,'ROUTER',430)+A(408,390,408,440)
    outs=[('STORES',432),('RECAPTURE\nLOOPS',434),('COOLING',436),('PREHEAT /\nDRY / DEFROST',438),('SENSING',440)]
    for i,(t,n) in enumerate(outs): e+=B(50+i*146,570,132,80,t,n,fs=11)+A(408,500,116+i*146,570)
    e+=B(160,720,496,70,'LEDGER: captured ≤ given off; losses counted',450,fs=12)
    save(4,e)
def f5():
    e=B(258,100,300,60,'CONTROL LAYER',500)
    e+=[f'<rect x="60" y="210" width="696" height="420" fill="none" stroke="black" stroke-width="2" stroke-dasharray="7,5"/>',T(408,240,'TEST CORES 510',13)]
    e+=A(408,160,408,210)
    for i,(t,n) in enumerate([('PHYSICAL\nCORE',512),('SIMULATED\nCORE',514),('HYBRID\nCORE',516)]):
        x=100+i*215; e+=B(x,270,190,110,t,n,fs=12)
        for k in range(3): e.append(hexa(x+50+k*45,450,18))
    e+=REF(150,450,150,560,520)
    e+=[T(408,600,'crystal elements: resonators · photonic · scintillating · memory · driven many-body',12)]
    e+=P('M700,420 C800,420 800,130 560,130',2,arrow=True)+[T(720,700,'results applied to other units, tests repeated',12,'end',it=True)]
    save(5,e)
def f6():
    e=[]
    for i in range(3): e+=B(80+i*240,130,180,80,f'LINKED UNIT {i+1}',None)+B(120+i*240,230,100,50,'G-SENSOR',None,fs=11)
    e+=REF(170,280,90,330,600)+L(260,170,320,170,3)+L(500,170,560,170,3)
    e+=B(258,380,300,70,'READINGS (shared over superlink)',610,fs=12)
    for i in range(3): e+=A(170+i*240,280,408,380)
    for i,(t,n) in enumerate([('NAVIGATION\nBACKUP',620),('SITE\nMAPPING',630),('DENSE MATERIAL /\nVOID FINDING',640)]):
        e+=B(60+i*245,560,200,90,t,n,fs=12)+A(408,450,160+i*245,560)
    save(6,e)
def f7():
    e=B(300,90,216,54,'CONTROL LAYER',710)
    e+=[f'<rect x="60" y="180" width="696" height="300" fill="none" stroke="black" stroke-width="2"/>',T(408,205,'INSTALLED-UNIT MESH 700 (equipment / vehicles / buildings)',12)]
    e+=A(408,144,408,180)
    import math
    nodes=[(160,300),(320,260),(480,320),(620,270),(260,410),(540,420)]
    for i,(x,y) in enumerate(nodes):
        e+=C(x,y,16)
        for j,(x2,y2) in enumerate(nodes):
            if j>i and abs(x-x2)+abs(y-y2)<260: e+=L(x,y,x2,y2,1)
    outs=[('VEHICLE',720),('OTHER BLDG LIGHTS',722),('TELECOM LINK',724),('SATELLITE LINK',726)]
    for i,(t,n) in enumerate(outs): e+=B(40+i*190,540,170,80,t,n,fs=11)
    e+=B(120,700,280,56,'AUTHORIZATION GATE (owner consent)',730,fs=11)
    e+=B(430,700,290,56,'METER + AGREEMENT RECORD (license)',740,fs=11)
    for i in range(4): e+=P(f'M{125+i*190},540 L{200+i*45},480',2,dash=True,arrow=True)
    e+=[T(408,800,'no consent = no connection, no control of the outside system',12,it=True)]
    save(7,e)
def f8():
    e=B(60,110,180,60,'CONTROL LAYER',810,fs=12)
    e+=B(60,230,180,70,'INSTALLED-UNIT\nMESH (Earth)',None,fs=11)+A(150,170,150,230)
    import math
    nodes=[(300,250),(440,200),(560,300),(680,230),(740,420)]
    px,py=240,265
    for i,(x,y) in enumerate(nodes):
        e+=C(x,y,16)+REF(x,y,x,y-30,800) if i==0 else C(x,y,16)
        e+=L(px,py,x,y,2,arrow=True); px,py=x,y
    e+=[T(500,120,'DEEP-SPACE RELAY NODES 800 (mapping + early warning)',12)]
    e+=P('M700,430 C500,520 300,430 250,290',2,dash=True,arrow=True)+[T(470,500,'marked path traced forward out, traced back home',12,'middle',it=True)]
    e+=B(120,640,576,56,'hold-and-forward when a link is unavailable; reach / latency / link budget OPEN',None,fs=12)
    save(8,e)
def f9():
    e=B(300,90,216,54,'CONTROL LAYER',900,fs=12)
    e+=[T(408,150,'through-pass + radar-like pulses',11)]
    e+=B(60,210,170,60,'OBJECT',920,fs=11)+B(320,210,170,60,'PLANET / BODY',922,fs=11)+B(580,210,176,60,'SPACE EQUIPMENT',924,fs=11)
    for x in (145,405,668): e+=P(f'M408,144 Q{x},180 {x},210',1,arrow=True)+P(f'M{x},270 Q{x-20},320 408,360',1,dash=True,arrow=True)
    e+=B(260,360,296,54,'MAP + MEASURE',910,fs=12)
    e+=B(120,470,260,56,'HEALTH CHECK (faults?)',930,fs=11)+B(436,470,280,56,'WARNING (out of range / hazard)',940,fs=11)
    e+=A(300,414,250,470)+A(500,414,560,470)+A(380,498,436,498)
    e+=B(260,590,296,56,'PLANNING: evacuate / pre-stage supplies',950,fs=11)+A(576,526,470,590)
    e+=B(140,700,536,50,'sensing / mapping / warning only; resolution, range, accuracy OPEN',None,fs=12)
    save(9,e)
def f10():
    e=B(300,90,216,54,'CONTROL LAYER',None,fs=12)
    e+=[T(408,78,'',10)]
    e+=B(300,210,216,80,'TRANSDUCER ELEMENT\n(piezo / EM / magneto)',1000,fs=11)+A(408,144,408,210)
    # harvest direction left
    e+=B(60,360,220,70,'HARVEST: hum / noise /\nvibration -> power',1010,fs=11)
    e+=P('M300,250 Q160,300 170,360',2,arrow=True)
    e+=B(60,480,220,56,'STORES / RECAPTURE / #288 cleaner',None,fs=11)+A(170,430,170,480)
    # drive direction right
    e+=B(536,360,220,90,'DRIVE: controlled sound /\nvibration -> sensing,\nsignaling, cooling, defense',1020,fs=11)
    e+=P('M516,250 Q640,300 646,360',2,arrow=True)
    e+=B(300,480,216,56,'ACTIVE NOISE DAMPING',1030,fs=11)+A(408,290,408,480)
    e+=B(536,480,220,56,'AMPLIFY: boost signal /\npower / sound / vibration',1040,fs=11)+A(626,450,626,480)
    e+=B(120,620,576,50,'harvest / drive / damp / amplify; gain comes from input energy only; OPEN',None,fs=12)
    save(10,e)
for i in range(1,N+1): globals()[f'f{i}']()
open(os.path.join(D,'drawings.html'),'w').write('<!doctype html><html><head><style>@page{size:8.5in 11in;margin:0}body{margin:0}img{width:8.5in;height:11in;display:block;page-break-after:always}</style></head><body>'+''.join(f'<img src="../svg/FIG-{i:02d}.svg">' for i in range(1,N+1))+'</body></html>')
print('ok',N)
