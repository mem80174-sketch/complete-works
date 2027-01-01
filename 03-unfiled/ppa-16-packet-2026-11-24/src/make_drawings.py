#!/usr/bin/env python3
"""PPA-16 black-and-white patent-style drawings. Private. Not filed."""
import os, html, math
D=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(D,'..','svg'); os.makedirs(OUT,exist_ok=True)
N=34; E=html.escape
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

F={}
# FIG 1 overall system
def f1():
    e=[]
    e+=R(60,430,120,90,'OUTSIDE\nPOWER\nSUPPLY'); e+=REF(120,430,120,395,102)
    e+=R(180,458,230,34); e+=[T(295,545,'outside chamber cable',13)]; e+=REF(300,458,300,420,104)
    for x in (250,350): e+=chamber(x,475,44,56)
    e+=REF(350,503,350,560,110)
    e+=R(470,370,50,210,'',dash=False)
    e+=door(470,475,1.2); e+=L(410,475,416,475); e+=REF(440,440,400,380,106)
    for i,y in enumerate((300,475,650)):
        e+=L(520,475 if i==1 else (420 if i==0 else 530),600,y); e+=chamber(615,y,40,40); e+=L(635,y,660,y); e+=part(705,y,90,56,'PART')
    e+=REF(560,445,560,250,108); e+=REF(705,272,705,230,112)
    e+=R(300,760,220,60,'CONTROL LAYER'); e+=REF(520,790,560,790,114)
    e+=L(410,760,470,580,1,dash=True); e+=L(520,790,615,670,1,dash=True)
    e+=R(160,600,190,70,'store / feed\n(omitted)',13,dash=True); e+=REF(255,670,255,710,186)
    e+=[T(408,900,'outside → energy door → inside chamber cables → parts',14,it=True)]
    save(1,e)
# FIG 2 chain per sketch
def f2():
    e=[]; y=520
    e+=R(40,y-50,100,100,'POWER\nSUPPLY'); e+=REF(90,y-50,90,y-90,102)
    e+=L(140,y,165,y); e+=door(210,y,1.0); e+=REF(185,y-35,185,y-130,106)
    xs=[210,330,450,570]
    for i in range(3):
        e+=R(xs[i]+(0 if i==0 else 35),y-11,(xs[i+1]-35)-(xs[i]+(0 if i==0 else 35)),22)
        e+=chamber(xs[i+1],y)
        for ang in (35,-35,145,-145,90,-90):
            a=math.radians(ang); cx,cy=xs[i+1]+38*math.cos(a)*1.0,y-34*math.sin(a)
            e+=L(cx,cy,cx+22*math.cos(a),cy-22*math.sin(a),1.5,arrow=True)
    e+=R(605,y-11,60,22); e+=part(715,y)
    e+=REF(330,y+30,330,y+130,110); e+=REF(450,y-55,450,y-140,116); e+=REF(270,y+11,270,y+90,108); e+=REF(715,y-30,715,y-90,112)
    e+=[T(408,800,'entry / exit lines (↔) in any direction or shape, e.g. fins',14,it=True)]
    save(2,e)
# FIG 3 cup 4+1
def f3():
    e=[]; r=40; cx,cy=260,420
    for dx,dy in ((-r,-r),(r,-r),(-r,r),(r,r)): e+=C(cx+dx,cy+dy,r)
    e+=C(cx,cy,r,dash=True,sw=2.5); e+=[T(cx,cy+5,'156',14,b=True)]
    e+=REF(cx+r+28,cy+r+28,cx+120,cy+130,154); e+=[T(cx,cy+200,'PLAN',15,b=True)]
    bx,by=560,520
    e+=C(bx-r,by,r); e+=C(bx+r,by,r); e+=C(bx,by-r*math.sqrt(2),r,dash=True,sw=2.5)
    e+=L(bx-120,by+r,bx+120,by+r,1); e+=REF(bx-r,by+r-5,bx-110,by+110,154); e+=REF(bx,by-r*math.sqrt(2)-r,bx,by-200,156)
    e+=L(bx+150,by,bx+150,by-r*math.sqrt(2),1,arrow=True); e+=[T(bx+160,by-30,'≈1.41 r',13,'start')]
    e+=[T(bx,by+100,'SIDE (section through two supports)',15,b=True)]
    save(3,e)
# FIG 4 n supports
def f4():
    e=[]; r=22
    specs=[(3,'n = 3: raised cup'),(4,'n = 4: raised cup'),(5,'n = 5: shallow cup'),(6,'n = 6: flat'),(7,'n ≥ 7: falls through')]
    for i,(n,lab) in enumerate(specs):
        cx=150+(i%3)*260; cy=250+(i//3)*330
        R0=r/math.sin(math.pi/n)
        for k in range(n):
            a=2*math.pi*k/n; e+=C(cx+R0*math.cos(a),cy+R0*math.sin(a),r)
        e+=C(cx,cy,r,dash=True,sw=2.5); e+=[T(cx,cy+R0+r+40,lab,14)]
    e+=REF(150+22/math.sin(math.pi/3),250,150+90,250-110,154)
    save(4,e)
# FIG 5 formations
def f5():
    e=[]; r=20
    ox,oy=110,250
    for i in range(5):
        for j in range(5): e+=C(ox+i*2*r,oy+j*2*r,r)
    for i in range(4):
        for j in range(4): e+=C(ox+r+i*2*r,oy+r+j*2*r,r,dash=True)
    e+=[T(ox+80,oy+250,'square-cup layers (face-centered cubic)',14)]
    ox,oy=470,250
    for j in range(5):
        for i in range(5): e+=C(ox+i*2*r+(r if j%2 else 0),oy+j*r*math.sqrt(3),r)
    for j in range(4):
        for i in range(4): e+=C(ox+r+i*2*r+(r if j%2 else 0),oy+r/math.sqrt(3)+j*r*math.sqrt(3),r,dash=True)
    e+=[T(ox+100,oy+250,'hexagonal layers (close packed)',14)]
    e+=REF(110,250,80,180,154); e+=REF(110+r,250+r,60,360,156)
    e+=[T(408,700,'solid = lower layer, dashed = next layer up',13,it=True)]
    save(5,e)
# FIG 6 pyramids
def f6():
    e=[]; r=20
    base=[4,3,2,1]; ox,oy=120,560
    for lv,n in enumerate(base):
        for i in range(n): e+=C(ox+lv*r+i*2*r+r,oy-lv*r*math.sqrt(2),r)
    e+=[T(ox+80,oy+70,'square pyramid (side)',14)]
    base=[4,3,2,1]; ox,oy=470,560
    for lv,n in enumerate(base):
        for i in range(n): e+=C(ox+lv*r+i*2*r+r,oy-lv*r*math.sqrt(3),r)
    e+=[T(ox+80,oy+70,'triangular pyramid (side)',14)]
    e+=L(80,oy+r,360,oy+r,1); e+=L(430,oy+r,710,oy+r,1)
    save(6,e)
# FIG 7 fill
def f7():
    e=[]; r=14
    x0,y0,W,H=90,260,280,280
    e+=P(f"M{x0},{y0} L{x0},{y0+H} L{x0+W},{y0+H} L{x0+W},{y0}",sw=3)
    for i in range(4): e+=C(x0+40+i*2*r+ (0),y0+H-r,r)
    e+=C(x0+40+r,y0+H-r-r*1.41,r,dash=True)
    e+=[T(x0+W/2,y0+H+40,'trough-only fill',14)]
    x0=450
    e+=P(f"M{x0},{y0} L{x0},{y0+H} L{x0+W},{y0+H} L{x0+W},{y0}",sw=3); e+=L(x0,y0,x0+W,y0,2,dash=True)
    rows=int(H/(r*1.41))
    for j in range(rows):
        off=r if j%2 else 0
        for i in range(int((W-2*r-off)/(2*r))+1):
            x=x0+r+off+i*2*r
            if x+r<=x0+W and y0+H-r-j*r*1.41-r>=y0-1: e+=C(x,y0+H-r-j*r*1.41,r)
    e+=[T(x0+W/2,y0+H+40,'full fill: rows × columns × height',14)]
    e+=REF(x0,y0+100,x0-30,y0+60,158); e+=REF(x0+W/2,y0,x0+W/2,y0-40,160); e+=REF(x0+r,y0+H-r,x0-30,y0+H+70,152)
    e+=[T(408,700,'W (width) × H (height) per section; L (length) into page',13,it=True)]
    save(7,e)
# FIG 8 ports
def f8():
    e=[]; r=12
    for k,(y,lp,lab) in enumerate(((300,90,'conventional port zones'),(600,20,'optical entry / exit on both sides'))):
        x0,x1=90,640
        e+=L(x0,y-40,x1,y-40,3); e+=L(x0,y+40,x1,y+40,3)
        e+=R(x0,y-40,lp,80,'',dash=(k==0)); e+=R(x1-lp,y-40,lp,80,'',dash=(k==0))
        xa=x0+lp+r; 
        while xa+r<=x1-lp:
            for yy in (y-26,y,y+26): e+=C(xa,yy,r)
            xa+=2*r
        e+=[T(408,y+75,lab,14)]
        if k==1:
            e+=L(x1,y,x1+70,y,2,arrow=True); e+=R(x1+70,y-30,60,60,'next\npoint',12)
            e+=REF(x1-10,y-40,x1-10,y-90,164); e+=REF(x1+130,y,x1+150,y+60,166)
        else:
            e+=REF(x0+45,y-40,x0+45,y-90,162)
    save(8,e)
# FIG 9 port face
def f9():
    e=[]; e+=R(200,250,420,420,''); 
    sizes=[(30,[(290,340),(410,340),(530,340)]),(20,[(280,470),(350,470),(420,470),(490,470),(560,470)]),(12,[(270+i*40,590) for i in range(8)])]
    for rr,pts in sizes:
        for x,y in pts: e+=C(x,y,rr)
    e+=REF(530,340,660,300,168); e+=REF(560,470,660,470,168); e+=REF(550,590,660,620,168); e+=REF(200,600,150,640,116)
    e+=[T(410,730,'one aperture family per carrier size (port face)',14,it=True)]
    save(9,e)
# FIG 10 stripped
def f10():
    e=[]; y=470
    e+=R(50,y-45,90,90,'SUPPLY',13); e+=door(190,y,1.0); e+=L(140,y,145,y)
    x=190
    segs=[(190,330),(400,540)]
    for a,b in segs: e+=R(a,y-30,b-a,60)
    e+=R(330,y-50,70,100,r=30)  # lying can
    e+=R(540,y-50,70,100,r=30)
    e+=R(610,y-30,40,60); e+=part(700,y)
    e+=REF(365,y+50,365,y+130,170); e+=REF(260,y-30,260,y-110,150); e+=REF(170,y-35,170,y-130,106); e+=REF(700,y-30,700,y-110,112)
    e+=R(260,640,240,60,'store / feed omitted',13,dash=True); e+=REF(380,700,380,740,186)
    save(10,e)
# FIG 11 modes
def f11():
    e=[]; r=12
    labs=['light only','carriers only','both']
    for i,lab in enumerate(labs):
        cx=160+i*250; cy=450; e+=C(cx,cy,90,sw=3)
        if i in (0,2):
            for dx in ((0,) if i==0 else (-45,)): e+=C(cx+dx,cy,26 if i==0 else 22,fill='#ddd' if False else 'white'); e+=C(cx+dx,cy,6,fill='black')
        if i in (1,2):
            for j in range(-3,4):
                for k in range(-3,4):
                    x=cx+j*2*r+(r if k%2 else 0); yy=cy+k*r*1.73
                    if (x-cx)**2+(yy-cy)**2<(90-r)**2 and not (i==2 and x<cx-10): e+=C(x,yy,r)
        e+=[T(cx,cy+130,lab,15)]
    e+=REF(160,450,120,330,138); e+=REF(410+24,450,450,320,152); e+=REF(160+90,450,250,600,148)
    save(11,e)
# FIG 12 can shapes
def f12():
    e=[]; pos=[(170,260),(408,260),(646,260),(170,560),(408,560),(646,560),(408,800)]
    labs=['lying cylinder','upright cylinder','sphere','box','funnel / hourglass','torus / elbow','hexagonal']
    for (x,y),lab in zip(pos,labs):
        if lab=='lying cylinder': e+=R(x-70,y-40,140,80,r=38)
        elif lab=='upright cylinder': e+=R(x-40,y-70,80,140,r=20); e+=P(f"M{x-40},{y-55} Q{x},{y-35} {x+40},{y-55}",1)
        elif lab=='sphere': e+=C(x,y,65)
        elif lab=='box': e+=R(x-65,y-55,130,110)
        elif lab.startswith('funnel'): e+=P(f"M{x-80},{y-50} L{x-10},{y-15} L{x+10},{y-15} L{x+80},{y-50} L{x+80},{y+50} L{x+10},{y+15} L{x-10},{y+15} L{x-80},{y+50} Z",fill='white')
        elif lab.startswith('torus'): e+=P(f"M{x-70},{y+50} L{x-70},{y-10} Q{x-70},{y-60} {x-20},{y-60} L{x+70},{y-60}",sw=26); e+=P(f"M{x-70},{y+50} L{x-70},{y-10} Q{x-70},{y-60} {x-20},{y-60} L{x+70},{y-60}",sw=22).__class__([P(f"M{x-70},{y+50} L{x-70},{y-10} Q{x-70},{y-60} {x-20},{y-60} L{x+70},{y-60}",sw=22)[0].replace('stroke="black"','stroke="white"')])
        else: e+=P(" ".join(("M" if k==0 else "L")+f"{x+60*math.cos(math.pi/3*k):.1f},{y+60*math.sin(math.pi/3*k):.1f}" for k in range(6))+" Z",fill='white')
        e+=[T(x,y+100,lab,14)]
    e+=REF(170,220,120,180,170)
    save(12,e)
# FIG 13 arm bracer
def f13():
    e=[]; y=470
    e+=R(100,y-25,240,50); e+=R(476,y-25,240,50)
    e+=R(300,y-55,216,110,r=10); e+=R(320,y-35,176,70,'',dash=True)
    e+=L(340,y,476,y,1,dash=True)
    e+=REF(408,y-55,408,y-140,172); e+=REF(160,y-25,160,y-100,108); e+=REF(600,y+25,600,y+100,108)
    e+=[T(408,y+180,'coupling ID ≥ cable OD; sections plug in at each end',14,it=True)]
    save(13,e)
# FIG 14 taut flex
def f14():
    e=[]
    e+=hose(120,700,330); e+=REF(400,319,400,260,174); e+=[T(408,400,'taut mode',15)]
    e+=hose(120,700,640,wavy=True,amp=40,n=3); e+=REF(250,600,250,520,176); e+=[T(408,760,'flexible mode',15)]
    for x,y in ((120,330),(700,330),(120,640),(700,640)): e+=chamber(x,y,40,44)
    e+=REF(700,308,740,250,110)
    save(14,e)
# FIG 15 inflate
def f15():
    e=[]
    e+=R(130,440,260,26,r=10); e+=L(130,500,390,500,1); e+=[T(260,520,'W',15,b=True)]; e+=[T(260,560,'lay-flat (deflated)',14)]
    e+=C(590,453,83); e+=L(507,453,673,453,1,dash=True); e+=[T(590,445,'D ≈ 2W/π',14)]; e+=[T(590,580,'inflated',14)]
    e+=REF(590,370,640,320,178); e+=REF(390,453,430,400,178)
    save(15,e)
# FIG 16 constriction
def f16():
    e=[]; y=470; r=16
    top=f"M80,{y-50}"; bot=f"M80,{y+50}"
    for i in range(1,121):
        x=80+i*5; t=(x-380)/50; nar=34*math.exp(-t*t)
        top+=f" L{x},{y-50+nar:.1f}"; bot+=f" L{x},{y+50-nar:.1f}"
    e+=P(top,3); e+=P(bot,3)
    for x in (470,510,550,590,630): e+=C(x,y,r)
    for x in (140,180,220): e+=C(x,y,r)
    e+=L(330,y-110,450,y-110,2,arrow=True); e+=[T(390,y-125,'wave travels',13)]
    e+=REF(380,y-16,380,y-170,180); e+=REF(550,y+16,550,y+120,152)
    save(16,e)
# FIG 17 fins
def f17():
    e=[]; cx,cy=408,470
    e+=R(cx-110,cy-90,220,180,r=10)
    e+=R(80,cy-18,cx-110-80,36); e+=R(cx+110,cy-18,736-(cx+110),36)
    for ang in (0,30,60,120,150,180,210,240,300,330):
        a=math.radians(ang); x1=cx+120*math.cos(a)*0.95; y1=cy-100*math.sin(a)*0.95
        x2=x1+55*math.cos(a); y2=y1-55*math.sin(a)
        if ang in (0,180): continue
        w=math.radians(ang+90); dx,dy=7*math.cos(w),-7*math.sin(w)
        e+=P(f"M{x1+dx:.1f},{y1+dy:.1f} L{x2:.1f},{y2:.1f} L{x1-dx:.1f},{y1-dy:.1f}",fill='white')
    e+=REF(cx+120*math.cos(math.radians(30))+30,cy-100*math.sin(math.radians(30))-20,650,300,118)
    e+=REF(cx,cy+90,cx,cy+170,110); e+=REF(160,cy-18,160,cy-90,108)
    save(17,e)
# FIG 18 linings
def f18():
    e=[]
    cx,cy=230,450; e+=C(cx,cy,110,sw=10); e+=C(cx,cy,110,fill='none',sw=2); e+=C(cx,cy,100); e+=[T(cx,cy+170,'circumference lining',14)]
    e+=REF(cx+78,cy-78,cx+150,cy-160,120)
    cx=590; e+=C(cx,cy,110); e+=R(cx-110,cy-7,220,14,'',sw=2); e+=[T(cx,cy+170,'diameter lining',14)]
    e+=REF(cx+60,cy,cx+150,cy-160,122)
    e+=[T(408,760,'section through a chamber point of the cable',13,it=True)]
    save(18,e)
# FIG 19 mag strips zones
def f19():
    e=[]; y=450; r=13
    e+=L(80,y-45,736,y-45,3); e+=L(80,y+45,736,y+45,3)
    zones=[(80,290),(290,500),(500,736)]
    for i,(a,b) in enumerate(zones):
        e+=R(a+8,y+48,b-a-16,10,''); e+=R(a+8,y-58,b-a-16,10,'')
        e+=[T((a+b)/2,y+90,f'zone {i+1}',14)]
        if i<2: e+=L(b,y-80,b,y+80,1,dash=True)
        e+=L((a+b)/2-30,y-100,(a+b)/2+30+(15 if i==0 else (-15 if i==2 else 0)),y-100,2,arrow=True)
    for x in range(100,720,32): e+=C(x,y,r)
    e+=R(300,640,220,60,'CONTROL LAYER'); e+=REF(520,670,560,670,114)
    for a,b in zones: e+=L(410,640,(a+b)/2,y+100,1,dash=True)
    e+=REF(180,y+58,180,y+140,124); e+=REF(395,y+90,440,y+140,126)
    e+=[T(408,y-120,'speed up / slow whole flow or each zone',13,it=True)]
    save(19,e)
# FIG 20 chamber heat/fill
def f20():
    e=[]; cx,cy=408,470
    e+=R(cx-180,cy-130,360,260,r=14); e+=R(cx-150,cy-100,300,200,r=10)
    e+=[f'<rect x="{cx-150}" y="{cy-100}" width="300" height="200" rx="10" fill="url(#h)" stroke="black" stroke-width="2"/>']
    e.insert(0,'<defs><pattern id="h" width="10" height="10" patternUnits="userSpaceOnUse"><path d="M0,10 L10,0" stroke="black" stroke-width="1"/></pattern></defs>')
    e+=R(80,cy-20,cx-180-80,40); e+=R(cx+180,cy-20,736-cx-180,40)
    e+=L(cx-120,cy-130,cx-120,cy-200,2,arrow=False); e+=L(cx+120,cy-200,cx+120,cy-130,2,arrow=True)
    e+=[T(cx-120,cy-210,'out',13),T(cx+120,cy-210,'in',13)]
    e+=REF(cx-165,cy+115,cx-230,cy+190,130); e+=REF(cx+60,cy+40,cx+240,cy+190,128); e+=REF(cx,cy-130,cx,cy-250,110)
    e+=[T(408,800,'jacket for heat use or cooling; fill of fluid, gel or paste',13,it=True)]
    save(20,e)
# FIG 21 splice + SC
def f21():
    e=[]; y=300
    e+=R(100,y-15,250,30); e+=R(350,y-15,250,30); e+=R(330,y-35,40,70,r=6)
    e+=P(f"M345,{y-15} Q350,{y} 345,{y+15}",1); e+=REF(350,y-35,350,y-100,132); e+=[T(350,y+80,'fusion-spliced middle joint',14)]
    e+=R(620,y-25,60,50,'',dash=True); e+=REF(650,y+25,690,y+70,192); e+=[T(650,y-40,'(alt.)',12)]
    y=620
    e+=R(100,y-20,260,40,'superconducting',13); e+=R(460,y-20,260,40,'semiconducting / ordinary',13)
    e+=L(360,y,460,y,2)
    e+=R(520,y+70,140,50,'leftover heat',13); e+=L(590,y+70,590,y+22,2,arrow=True)
    e+=L(230,y+70,230,y+28,2,dash=True); e+=L(200,y+40,260,y+100,3); e+=L(260,y+40,200,y+100,3)
    e+=REF(230,y-20,230,y-80,134); e+=REF(590,y-20,590,y-80,136)
    save(21,e)
# FIG 22 outside vs inside
def f22():
    e=[]
    cx,cy=230,430; e+=C(cx,cy,150,sw=3)
    for dx,dy in ((-60,-50),(60,-50),(0,60)): e+=C(cx+dx,cy+dy,45)
    e+=[T(cx,cy+210,'OUTSIDE chamber cable',14,b=True),T(cx,cy+232,'larger chambers, fewer joints',13)]
    e+=REF(cx+106,cy-106,cx+170,cy-190,104)
    cx=600; e+=C(cx,cy,80,sw=3)
    for dx,dy,rr in ((-30,-25,18),(30,-25,18),(0,35,22)): e+=C(cx+dx,cy+dy,rr)
    e+=C(cx-30,cy-25,4,fill='black')
    e+=[T(cx,cy+210,'INSIDE chamber cable',14,b=True),T(cx,cy+232,'smaller, multi-function',13)]
    e+=REF(cx+57,cy-57,cx+120,cy-160,108)
    e+=[T(408,800,'not to scale; best combinations may differ',13,it=True)]
    save(22,e)
# FIG 23 combined cross-section
def f23():
    e=[]; cx,cy=408,460
    e+=C(cx,cy,220,sw=3); e+=C(cx,cy,205,sw=1.5)
    e+=C(cx-90,cy-80,55); e+=[T(cx-90,cy-75,'SC',14,b=True)]
    e+=C(cx+90,cy-80,55); e+=[T(cx+90,cy-75,'SEMI',14,b=True)]
    e+=C(cx-100,cy+80,35); e+=C(cx-100,cy+80,6,fill='black')
    e+=C(cx,cy+110,30); e+=[T(cx,cy+115,'RF',12,b=True)]
    e+=R(cx+50,cy+40,110,70,'SerDes\nDAC / ADC',12)
    for k in range(8):
        a=2*math.pi*k/8; e+=R(cx+195*math.cos(a)-6,cy+195*math.sin(a)-6,12,12,'')
    e+=REF(cx-90,cy-135,cx-200,cy-270,134); e+=REF(cx+90,cy-135,cx+200,cy-270,136)
    e+=REF(cx-135,cy+80,cx-300,cy+120,138); e+=REF(cx,cy+140,cx-60,cy+300,140)
    e+=REF(cx+160,cy+75,cx+300,cy+120,142); e+=REF(cx+195,cy,cx+300,cy-30,124); e+=REF(cx+150,cy+150,cx+260,cy+280,148)
    e+=[T(408,820,'all, most, or some functions in one cable',13,it=True)]
    save(23,e)
# FIG 24 bidirectional
def f24():
    e=[]; y=470
    e+=R(100,y-80,616,160,r=40)
    e+=L(160,y-35,640,y-35,3,arrow=True); e+=L(656,y+35,176,y+35,3,arrow=True)
    e+=[T(408,y-50,'incoming',14),T(408,y+65,'outgoing',14)]
    e+=REF(300,y-35,300,y-150,144); e+=REF(500,y+35,500,y+150,146)
    save(24,e)
# FIG 25 flowchart
def f25():
    e=[]; steps=['Regulate entry at energy door','Keep carriers packed (just enough space) and steady','Set whole-flow / zone speed via magnetic strips','Time hops, ricochets, drop-off, drop-in refill','Time inflate / deflate / constriction','Sweep chamber and cable sizes (smallest → largest)']
    for i,s in enumerate(steps):
        y=150+i*130; e+=R(178,y,460,80,s,14)
        if i: e+=L(408,y-50,408,y,2,arrow=True)
        e+=[T(660,y+45,str(300+2*i),15,'start',b=True)]
    save(25,e)
# FIG 26 scale
def f26():
    e=[]; labs=['chip /\npackage','board /\nhandheld','rack /\nroom','container /\nbuilding','campus /\noutdoor run','orbital /\nspace']
    for i,l in enumerate(labs):
        s=30+i*14; x=95+i*125; e+=R(x-s/2,470-s/2,s,s,''); e+=[T(x,560+(i%2)*0,l.split('\n')[0],13),T(x,577,l.split('\n')[1],13)]
    e+=L(80,650,736,650,2,arrow=True); e+=[T(408,680,'smallest that still works → largest',14,it=True)]
    save(26,e)
# FIG 27 configs
def f27():
    e=[]
    e+=R(110,200,596,150,'PRIVATE\nfull combination: packed path in thick cable, chambers,\nlinings, magnetic strips, taut/flex, fused joints, energy door',14)
    e+=R(160,430,496,130,'GOVERNMENT / FIELDABLE\nrugged path and energy-door package',14)
    e+=R(210,640,396,130,'COMMERCIAL\nlight-only cable with chambers and\nenergy door; individual features',14)
    save(27,e)

def ring_sector(cx,cy,r1,r2,a1,a2,sw=2,fill='white'):
    import math as m
    p=lambda r,a:(cx+r*m.cos(a),cy+r*m.sin(a))
    x1,y1=p(r1,a1);x2,y2=p(r2,a1);x3,y3=p(r2,a2);x4,y4=p(r1,a2)
    return P(f"M{x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f} A{r2},{r2} 0 0 1 {x3:.1f},{y3:.1f} L{x4:.1f},{y4:.1f} A{r1},{r1} 0 0 0 {x1:.1f},{y1:.1f} Z",sw=sw,fill=fill)
def hexagon(cx,cy,r,sw=2):
    pts=' '.join(f"{cx+r*math.cos(math.pi/3*k):.1f},{cy+r*math.sin(math.pi/3*k):.1f}" for k in range(6))
    return [f'<polygon points="{pts}" fill="white" stroke="black" stroke-width="{sw}"/>']
def capsule(cx,cy,w,h,sw=2):
    return R(cx-w/2,cy-h/2,w,h,r=min(w,h)/2,sw=sw)
# FIG 28 superunit cross-section: board pieces wrapped around the super cable
def f28():
    e=[]; cx,cy=408,500
    for k,(r1,r2) in enumerate(((150,215),(225,290),(300,365))):
        n=8+4*k; off=(math.pi/n if k%2 else 0)
        for i in range(n):
            a1=2*math.pi*i/n+off+0.035; a2=2*math.pi*(i+1)/n+off-0.035
            e+=ring_sector(cx,cy,r1,r2,a1,a2)
    e+=C(cx,cy,120); 
    for i in range(6):
        a=math.pi/3*i; e+=C(cx+70*math.cos(a),cy+70*math.sin(a),24)
    e+=C(cx,cy,26)
    for a in (0.2,1.9,3.6,5.1):
        e+=L(cx+122*math.cos(a),cy+122*math.sin(a),cx+330*math.cos(a),cy+330*math.sin(a),2,arrow=True)
    e+=REF(cx,cy-26,560,175,104); e+=REF(cx+70*math.cos(4.2),cy+70*math.sin(4.2),150,170,110)
    e+=REF(cx+182*math.cos(2.6),cy+182*math.sin(2.6),95,420,200); e+=REF(cx+330*math.cos(1.25),cy+330*math.sin(1.25),560,890,204)
    e+=REF(cx+250*math.cos(0.2),cy+250*math.sin(0.2),760,600,206)
    a=2*math.pi/12*3+math.pi/12; e+=REF(cx+258*math.cos(a),cy+258*math.sin(a),180,880,208)
    e+=REF(cx+332*math.cos(5.6),cy+332*math.sin(5.6),740,230,112); e+=[T(408,955,'superunit 202',15,b=True)]
    save(28,e)
# FIG 29 chamber shape menu in a cable cross-section
def f29():
    e=[]; cs=[(230,330),(586,330),(230,690),(586,690)]; R0=135
    for (cx,cy) in cs: e+=C(cx,cy,R0+8,sw=3)
    cx,cy=cs[0]; hr=30
    for i in range(-3,4):
        for j in range(-3,4):
            x=cx+i*1.5*hr; y=cy+j*math.sqrt(3)*hr+(i%2)*math.sqrt(3)*hr/2
            if math.hypot(x-cx,y-cy)+hr<=R0: e+=hexagon(x,y,hr-2)
    cx,cy=cs[1]
    for i in range(-4,5):
        for j in range(-3,4):
            x=cx+i*33; y=cy+j*66+(33 if i%2 else 0)
            if all(math.hypot(x+dx-cx,y+dy-cy)<=R0-3 for dx in (-14,14) for dy in (-30,30)): e+=capsule(x,y,28,60)
    cx,cy=cs[2]; b=40
    for i in range(-4,4):
        for j in range(-4,4):
            x=cx+i*b; y=cy+j*b
            if max(math.hypot(x-cx,y-cy),math.hypot(x+b-cx,y-cy),math.hypot(x-cx,y+b-cy),math.hypot(x+b-cx,y+b-cy))<=R0: e+=R(x+2,y+2,b-4,b-4)
    cx,cy=cs[3]; e+=C(cx,cy,40)
    for k,(r1,r2) in enumerate(((44,88),(92,135))):
        n=6+6*k
        for i in range(n): e+=ring_sector(cx,cy,r1,r2,2*math.pi*i/n+0.03,2*math.pi*(i+1)/n-0.03)
    e+=REF(230-15,330+30,90,170,210); e+=REF(586,330,740,170,212); e+=REF(230,690,90,870,214); e+=REF(586+110,690,750,870,216)
    labs=['hexagon chambers','capsule chambers','box chambers','wrap-around ring sectors']
    for (cx,cy),l in zip(cs,labs): e+=[T(cx,cy+R0+40,l,14)]
    e+=[T(408,130,'best-fit chamber shape for the cable and the room or enclosure',15)]
    save(29,e)
# FIG 30 enclosures replacing racks
def f30():
    e=[]
    e+=R(80,140,656,190,''); e+=[T(408,125,'rectangular container 218',14)]
    for i in range(13):
        for j in range(4): e+=R(92+i*49,152+j*43,45,39,'',sw=1)
    e+=REF(92+22,152+20,60,360,202)
    cx,cy=200,520; e+=hexagon(cx,cy,110,sw=3)
    for x,y in [(0,0),(45,26),(45,-26),(-45,26),(-45,-26),(0,52),(0,-52)]: e+=hexagon(cx+x,cy+y,28,sw=1)
    e+=REF(cx+110,cy,330,430,220); e+=[T(cx,cy+140,'hexagonal case',14)]
    cx,cy=600,520; e+=C(cx,cy,110,sw=3); e+=C(cx,cy,30)
    for k,(r1,r2) in enumerate(((34,70),(74,108))):
        n=6+6*k
        for i in range(n): e+=ring_sector(cx,cy,r1,r2,2*math.pi*i/n+0.04,2*math.pi*(i+1)/n-0.04,sw=1)
    e+=REF(cx+110,cy,720,430,220); e+=[T(cx,cy+140,'round case',14)]
    e+=R(80,720,250,170,''); 
    for i in range(4):
        for j in range(3): e+=R(95+i*58,735+j*50,50,42,'',sw=1)
    e+=REF(80,800,60,700,222); e+=[T(205,915,'open room',14)]
    e+=R(370,700,60,200,''); 
    for j in range(5): e+=R(378,708+j*38,44,34,'',sw=1)
    e+=REF(430,720,470,690,224); e+=[T(400,925,'wall unit',14)]
    e+=R(500,720,240,170,'',dash=True)
    for i in range(5):
        for j in range(2): e+=capsule(530+i*44,765+j*80,34,70,sw=1)
    e+=REF(740,750,770,700,226); e+=[T(620,915,'flood / gel enclosure',14)]
    save(30,e)
# FIG 31 hop comparison: rack row with tray versus wrap-around
def f31():
    e=[]
    e+=[T(408,130,'(a) separate racks with overhead tray',15)]
    e+=R(80,170,656,18,''); e+=REF(120,170,120,150,228)
    for i in range(6):
        x=100+i*105; e+=R(x,240,70,260,'',sw=2)
        for j in range(8): e+=R(x+6,250+j*31,58,26,'',sw=1)
        e+=L(x+35,188,x+35,240,1,dash=True)
    e+=P("M120,188 L120,230 L105,230 L105,476",sw=2,arrow=True); e+=REF(105,476,60,540,230)
    e+=[T(408,545,'(b) superunit: boards wrapped around the cable',15)]
    cx,cy=408,770; e+=C(cx,cy,40)
    for k,(r1,r2) in enumerate(((46,96),(100,150),(154,204))):
        n=8+4*k; off=(math.pi/n if k%2 else 0)
        for i in range(n): e+=ring_sector(cx,cy,r1,r2,2*math.pi*i/n+off+0.04,2*math.pi*(i+1)/n+off-0.04,sw=1)
    for a in (0.5,2.0,3.5,5.0): e+=L(cx+40*math.cos(a),cy+40*math.sin(a),cx+190*math.cos(a),cy+190*math.sin(a),2,arrow=True)
    e+=REF(cx+190*math.cos(0.5),cy+190*math.sin(0.5),700,880,206)
    save(31,e)

def zig(x1,y1,x2,y2,n=7,amp=7):
    d=f"M{x1:.1f},{y1:.1f}"; L_=math.hypot(x2-x1,y2-y1); ux,uy=(x2-x1)/L_,(y2-y1)/L_; px,py=-uy,ux
    for i in range(1,n*2):
        t=i/(n*2); s_=amp*(1 if i%2 else -1); d+=f" L{x1+ux*L_*t+px*s_:.1f},{y1+uy*L_*t+py*s_:.1f}"
    d+=f" L{x2:.1f},{y2:.1f}"; return P(d,sw=2,arrow=True)
# FIG 32 short light and radio links rack board -> parts
def f32():
    e=[]
    e+=R(120,430,200,200,'RACK BOARD\n(base / interposer,\nboard, equipment,\nrack)',14); e+=REF(120,470,80,400,200)
    parts=[(640,190),(640,420),(640,650),(640,860)]
    for (x,y) in parts: e+=part(x,y,120,70,'PART')
    e+=REF(700,155,740,120,112)
    # light link through clear housing with prism at end
    e+=R(470,262,26,80,'',dash=True); e+=REF(496,280,540,250,236)
    e+=[f'<polygon points="322,450 345,436 345,464" fill="white" stroke="black" stroke-width="2"/>']; e+=REF(334,450,300,390,244)
    e+=L(345,450,578,195,2,dash=False,arrow=True); e+=REF(420,370,400,300,234)
    # radio links
    e+=zig(320,520,578,420); e+=zig(320,580,578,650); e+=REF(450,470,470,520,238)
    # radio priming pin
    e+=R(320,545,30,10,''); e+=REF(350,550,380,560,242)
    # solid connection to bottom part
    e+=R(320,610,40,14,''); e+=P("M360,617 L520,617 L520,860 L580,860",sw=4,arrow=True); e+=REF(520,760,470,760,246)
    # pin and tunnel connection
    e+=R(180,700,80,60,''); 
    for i in range(4): e+=L(195+i*16,700,195+i*16,760,2)
    e+=REF(220,760,220,800,240); e+=[T(220,830,'pin / tunnel (replaced or joined)',13)]
    save(32,e)
# FIG 33 constricting vs non-constricting sections
def f33():
    e=[]; y=470
    segs=[('carrier chamber',True),('glass fibre core',False),('cooling channel',True),('link end',False),('self-healing',True),('superconducting',False)]
    x=70; w=112
    for lab,pinch in segs:
        if pinch:
            e+=P(f"M{x},{y-40} C{x+w*0.35},{y-40} {x+w*0.35},{y-14} {x+w/2},{y-14} C{x+w*0.65},{y-14} {x+w*0.65},{y-40} {x+w},{y-40}")
            e+=P(f"M{x},{y+40} C{x+w*0.35},{y+40} {x+w*0.35},{y+14} {x+w/2},{y+14} C{x+w*0.65},{y+14} {x+w*0.65},{y+40} {x+w},{y+40}")
        else:
            e+=L(x,y-40,x+w,y-40); e+=L(x,y+40,x+w,y+40)
        e+=L(x,y-48,x,y+48,1,dash=True)
        l1,_,l2=lab.partition(' / ') if ' / ' in lab else (lab,'','')
        e+=[T(x+w/2,y+80,lab.split(' ')[0],13),T(x+w/2,y+97,' '.join(lab.split(' ')[1:]),13)]
        x+=w
    e+=L(x,y-48,x,y+48,1,dash=True)
    e+=REF(70+w/2,y-14,70+w/2,y-130,248); e+=REF(70+w*1.5,y-40,70+w*1.5,y-130,250)
    e+=R(300,640,220,60,'CONTROL LAYER'); e+=L(410,640,410,y+110,1,dash=True)
    save(33,e)

# FIG 34 example equipment-volume ratio superunit / standard racks per space
def f34():
    import json
    d=json.load(open('/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20/COUNTS--2026-11-24.json'))['results']
    keys=[('20ft','20 ft'),('40ft','40 ft HC'),('hexagonal case','hex case'),('round','round case'),('open room','open room'),('wall unit','wall unit'),('flood','flood/gel'),('42U','one 42U')]
    x0,y0,H,ymax=130,780,560,6.0
    e=[f'<defs><pattern id="h" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="8" stroke="black" stroke-width="2"/></pattern></defs>']
    e+=L(x0,y0,x0,y0-H); e+=L(x0,y0,760,y0)
    for v in range(0,7):
        y=y0-H*v/ymax; e+=L(x0-6,y,x0,y,1); e+=[T(x0-12,y+5,str(v),13,'end')]
    y1=y0-H*1/ymax; e+=L(x0,y1,760,y1,1,dash=True); e+=[T(765,y1+4,'= racks',12,'start')]
    e+=[T(60,y0-H/2,'superunit ÷ racks',14,'middle').replace('<text','<text transform="rotate(-90 60 %.1f)"'%(y0-H/2))]
    fills=['white','url(#h)','black']
    for i,(k,lab) in enumerate(keys):
        R_=d[[x for x in d if k in x][0]]; gx=x0+18+i*78
        for j,c in enumerate(('worst','mid','best')):
            r=R_[c]; bx=gx+j*20
            if not r['normal_gear_m3']:
                e+=[T(bx+9,y0-10,'*',16)]; continue
            v=r['his_m3']/r['normal_gear_m3']; h=H*min(v,ymax)/ymax
            e+=[f'<rect x="{bx}" y="{y0-h:.1f}" width="18" height="{h:.1f}" fill="{fills[j]}" stroke="black" stroke-width="1.5"/>']
        e+=[T(gx+29,y0+22,lab,12)]
    for j,(lab) in enumerate(('worst','middle','best')):
        e+=[f'<rect x="{240+j*130}" y="860" width="22" height="16" fill="{fills[j]}" stroke="black" stroke-width="1.5"/>',T(270+j*130,873,lab,13,'start')]
    e+=[T(408,905,'* racks do not fit in the worst example; example sizes, not measured',12)]
    save(34,e)
for i in range(1,N+1): globals()[f'f{i}']()
open(os.path.join(D,'..','src','drawings.html'),'w').write('<!doctype html><html><head><style>@page{size:8.5in 11in;margin:0}body{margin:0}img{width:8.5in;height:11in;display:block;page-break-after:always}</style></head><body>'+''.join(f'<img src="../svg/FIG-{i:02d}.svg">' for i in range(1,N+1))+'</body></html>')
print('ok',N)
