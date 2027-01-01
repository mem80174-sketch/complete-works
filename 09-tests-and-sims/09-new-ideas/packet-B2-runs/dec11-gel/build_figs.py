#!/usr/bin/env python3
# Dec 11, 2026: new figure sheets 9-13 for JX-PPA-048 and numeral/footer fix of sheets 1-8 (101xx -> 105xx to match the specification).
import math, re, glob, html, random
F = '/workspace/legal/09-new-ideas/packet-B2-hyperid-gel-medium/src/figs/'
N_SHEETS = 13
def T(x, y, s, size=13, anchor='middle'):
    return '<text x="%.1f" y="%.1f" text-anchor="%s" font-size="%d" fill="black" stroke="none">%s</text>' % (x, y, anchor, size, html.escape(s))
def L(x1,y1,x2,y2,w=1.6,dash=None):
    d = ' stroke-dasharray="%s"' % dash if dash else ''
    return '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke-width="%s"%s/>' % (x1,y1,x2,y2,w,d)
def R(x,y,w,h,sw=1.6,dash=None,fill='none'):
    d = ' stroke-dasharray="%s"' % dash if dash else ''
    return '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" stroke-width="%s" fill="%s"%s/>' % (x,y,w,h,sw,fill,d)
def C(x,y,r,sw=1.6,fill='none',dash=None):
    d = ' stroke-dasharray="%s"' % dash if dash else ''
    return '<circle cx="%.1f" cy="%.1f" r="%.1f" stroke-width="%s" fill="%s"%s/>' % (x,y,r,sw,fill,d)
def PG(pts,sw=1.6,fill='none',dash=None):
    d = ' stroke-dasharray="%s"' % dash if dash else ''
    return '<polygon points="%s" stroke-width="%s" fill="%s"%s/>' % (' '.join('%.1f,%.1f'%p for p in pts),sw,fill,d)
def PL(pts,sw=1.6,dash=None):
    d = ' stroke-dasharray="%s"' % dash if dash else ''
    return '<polyline points="%s" stroke-width="%s" fill="none"%s/>' % (' '.join('%.1f,%.1f'%p for p in pts),sw,d)
def AR(x1,y1,x2,y2):
    a = math.atan2(y2-y1,x2-x1); l=9
    p1=(x2-l*math.cos(a)+4*math.sin(a), y2-l*math.sin(a)-4*math.cos(a)); p2=(x2-l*math.cos(a)-4*math.sin(a), y2-l*math.sin(a)+4*math.cos(a))
    return L(x1,y1,x2,y2) + '<polygon points="%.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="black"/>' % (x2,y2,p1[0],p1[1],p2[0],p2[1])
def LEAD(px,py,tx,ty,num,anchor=None):
    # leader from a point on the part (px,py) to a numeral text placed at (tx,ty)
    anchor = anchor or ('start' if tx>=px else 'end')
    off = 4 if anchor=='start' else -4
    return L(px,py,tx,ty,0.8) + T(tx+off, ty+4, num, 13, anchor)
def hexpts(cx,cy,r,flat=True):
    return [(cx+r*math.cos(math.radians(60*k+(0 if flat else 30))), cy+r*math.sin(math.radians(60*k+(0 if flat else 30)))) for k in range(6)]
def sheet(n, title, body, notes=()):
    s = ('<svg xmlns="http://www.w3.org/2000/svg" width="816" height="1056" viewBox="0 0 816 1056" font-family="Arial" font-size="13" stroke="black" fill="none" stroke-width="1.6">'
         + T(408,70,'FIG. %d'%n,20) + T(408,92,title,12) + body + ''.join(T(408,980+14*k,t,11) for k,t in enumerate(notes))
         + T(736,1040,'JX-PPA-048 Sheet %d of %d'%(n,N_SHEETS),11,'end') + '</svg>')
    open(F+'FIG-%02d.svg'%n,'w').write(s)

# ---------------- FIG 9
b = ''
panels = [(50,'A: thin conformal skin or web','10586a'),(298,'B: foam-gel','10586b'),(546,'C: aerogel web','10586c')]
random.seed(11)
for i,(x0,cap,num) in enumerate(panels):
    b += R(x0,130,220,200)
    cells = [(x0+55+55*c, 175+60*r_) for r_ in range(3) for c in range(3)]
    for (cx,cy) in cells:
        b += C(cx,cy,14)
        if i==0: b += C(cx,cy,19,0.9)
    if i==1:
        for k in range(26):
            bx = x0+15+random.random()*190; by = 145+random.random()*170
            if all((bx-cx)**2+(by-cy)**2>26**2 for cx,cy in cells): b += C(bx,by,4,0.9,dash='2 2')
    if i==2:
        for a_ in range(len(cells)):
            for c_ in (a_+1, a_+3):
                if c_<len(cells) and (c_!=a_+1 or (a_%3)!=2):
                    (ax,ay),(cx2,cy2)=cells[a_],cells[c_]
                    mx,my=(ax+cx2)/2+6,(ay+cy2)/2-6
                    b += PL([(ax,ay),(mx,my),(cx2,cy2)],0.9)
    b += T(x0+110,352,cap,12)
    b += LEAD(x0+110,330,x0+110,372,num,'middle') if False else ''
    b += L(x0+110,358,x0+110,370,0.8) + T(x0+110,384,num,13)
b += R(30,125,756,285,0.8,'3 3')
b += T(408,426,'light-weight carrier forms, modules shown as circles',11)
# bottom: container with loop
hx,hy,hr = 230,660,150
b += PG(hexpts(hx,hy,hr),2.4)
mods = [(hx-70+50*c+(25 if r_%2 else 0), hy-80+50*r_) for r_ in range(4) for c in range(3)]
for (cx,cy) in mods: b += C(cx,cy,12) + C(cx,cy,16,0.8)
b += LEAD(hx-hr/2,hy-hr*0.866,hx-125,490,'10510') 
b += LEAD(mods[1][0]+16,mods[1][1],hx-10,505,'10586') if False else ''
b += LEAD(mods[1][0],mods[1][1]-16,hx+10,490,'10586')
b += LEAD(mods[5][0]+12,mods[5][1],hx+100,520,'10530') if False else ''
b += L(mods[4][0]+5,mods[4][1]-11,hx+95,495,0.8) + T(hx+99,499,'10530',13,'start')
# loop
sy, ry = 600, 720
x_exit = 340
b += L(x_exit,sy,470,sy) + R(470,sy-25,100,50) + T(520,sy+4,'cooler',12) + L(570,sy,705,sy) + L(705,sy,705,625)
b += R(650,625,110,70) + T(705,655,'heat use',12) + T(705,671,'(water, air)',11)
b += L(705,695,705,ry) + L(705,ry,x_exit,ry)
b += C(520,ry,20) + PG([(512,ry-10),(512,ry+10),(532,ry)],1.2,'black') 
b += AR(400,sy,430,sy) + AR(650,ry,620,ry)
b += LEAD(520,sy-25,520,540,'10522','middle') if False else L(520,sy-25,520,556,0.8) + T(520,550,'10522',13)
b += L(520,ry+20,520,780,0.8) + T(520,796,'10521',13)
b += R(400,520,385,265,1.0,'6 4')
b += L(600,520,600,500,0.8) + T(600,494,'10587',13)
b += T(408,830,'heat-reuse and cooling loop 10587: coolant leaves the container warm, is cooled, and the heat is used',11)
b += T(408,846,'container 10510 holds modules 10530 in a light-weight carrier 10586',11)
sheet(9,'Light-weight carrier forms and the heat-reuse and cooling loop', b)

# ---------------- FIG 10
b = ''
st = [('D0: passive carrier gel with bought chips','today equipment, no active medium','10582'),
      ('D1: polymer diode-network gel','p-type and n-type chains crosslinked, kHz to low MHz','10583'),
      ('D2: field-aligned micro-diode fluid or slurry','Janus or oxide diode elements, MHz to GHz','10584'),
      ('D3: cryogenic superconducting diode fabric','superconducting-junction array, tens to hundreds of GHz','10585')]
for i,(t1,t2,n) in enumerate(st):
    y = 140+i*170
    b += R(150,y,480,100) + T(390,y+45,t1,14) + T(390,y+68,t2,12)
    b += L(630,y+50,666,y+36,0.8) + T(670,y+40,n,13,'start')
    if i<3: b += AR(390,y+100,390,y+170)
b += R(150,830,480,70,1.6,'6 4') + T(390,860,'traps 10589 and housing modules 10590 hold orientation',12) + T(390,880,'and contact at every stage',12)
b += L(630,865,666,851,0.8) + T(670,855,'10589',13,'start') + L(630,880,666,894,0.8) + T(670,898,'10590',13,'start')
sheet(10,'Active diode-made media, build chain stages D0 to D3', b, ['each stage stays selectable; lower stages stay available'])

# ---------------- FIG 11
b = ''
def panel(x0,y0,cap):
    return R(x0,y0,336,380,1.0) + T(x0+168,y0+372,cap,12)
# A trap
x0,y0 = 50,120; b += panel(x0,y0,'A: element 10588 oriented and held by trap 10589')
cx,cy = x0+168,y0+190
b += PL([(cx-70,cy-80),(cx-70,cy+50),(cx+70,cy+50),(cx+70,cy-80)],2.4)
b += R(x0+22,cy-70,12,120,1.6,fill='none') + R(x0+302,cy-70,12,120,1.6)
for yy in (cy-45,cy,cy+30): b += AR(x0+36,yy,x0+300,yy) if False else ''
b += AR(x0+40,cy-100,x0+120,cy-100) + AR(x0+215,cy-100,x0+295,cy-100) + T(cx,cy-96,'field',11)
b += L(cx-35,cy+10,cx-12,cy+10) + PG([(cx-12,cy-12),(cx-12,cy+32),(cx+22,cy+10)],1.6) + L(cx+22,cy-12,cx+22,cy+32) + L(cx+22,cy+10,cx+45,cy+10)
b += L(cx+2,cy-12,cx+18,cy-55,0.8) + T(cx+22,cy-52,'10588',13,'start')
b += L(cx+70,cy+30,x0+250,y0+300,0.8) + T(x0+254,y0+304,'10589',13,'start')
# B hex tiling
x0,y0 = 430,120; b += panel(x0,y0,'B: hexagonal housing modules, interlocked')
cx,cy,rr = x0+168,y0+185,42
cent = [(cx,cy)] + [(cx+math.sqrt(3)*rr*math.cos(math.radians(30+60*k)), cy+math.sqrt(3)*rr*math.sin(math.radians(30+60*k))) for k in range(6)]
for (hx_,hy_) in cent:
    b += PG(hexpts(hx_,hy_,rr),1.6) + C(hx_,hy_,9)
tabx,taby = cx+rr, cy
b += R(tabx-5,taby-5,10,10,1.6,fill='black')
b += LEAD(cent[3][0]-8,cent[3][1]-30,x0+60,y0+50,'10590')
b += LEAD(tabx+4,taby,x0+300,y0+60,'10591')
b += LEAD(cent[0][0],cent[0][1],x0+168,y0+330,'10588','middle') if False else ''
b += L(cent[2][0],cent[2][1]+9,cent[2][0],y0+338,0.8) + T(cent[2][0],y0+352,'10588',13)
# C nested cups
x0,y0 = 50,540; b += panel(x0,y0,'C: nested cup-stacking housing, section')
cx = x0+168
for k in range(3):
    ty = y0+70+k*60
    b += PL([(cx-85,ty),(cx-50,ty+70),(cx+50,ty+70),(cx+85,ty)],2.0)
    b += L(cx-85,ty,cx-100,ty,2.0) + L(cx+85,ty,cx+100,ty,2.0)
    b += C(cx,ty+57,8)
b += LEAD(cx-30,y0+70+60+70,x0+40,y0+330,'10590') if False else ''
b += L(cx-70,y0+130+35,x0+50,y0+300,0.8) + T(x0+50,y0+314,'10590',13,'middle')
b += L(cx+100,y0+190,x0+290,y0+250,0.8) + T(x0+294,y0+254,'10591',13,'start')
b += L(cx,y0+247,cx+60,y0+310,0.8) + T(cx+64,y0+314,'10588',13,'start')
# D polymer network
x0,y0 = 430,540; b += panel(x0,y0,'D: polymer diode-network gel')
cx,cy = x0+168,y0+190
pa = [(x0+30+i*6, cy-40+30*math.sin(i*0.35)) for i in range(0,50)]
pb = [(x0+30+i*6, cy+40-30*math.sin(i*0.35)) for i in range(0,50)]
b += PL(pa,1.6) + PL(pb,1.6)
for i in range(3,50,7):
    b += L(pa[i][0],pa[i][1],pb[i][0],pb[i][1],0.9) + C((pa[i][0]+pb[i][0])/2,(pa[i][1]+pb[i][1])/2,4,1.0,'black')
b += T(x0+20,cy-62,'p',12) + T(x0+20,cy+75,'n',12)
jx = (pa[17][0]+pb[17][0])/2; jy=(pa[17][1]+pb[17][1])/2
b += L(jx,jy,x0+200,y0+90,0.8) + T(x0+204,y0+94,'10596',13,'start')
sheet(11,'Trap, hexagonal housing modules, nested cup-stacking housing, polymer diode-network junction', b)

# ---------------- FIG 12
b = ''
def wave(x1,x2,y,amp,per,n=120):
    return [(x1+(x2-x1)*i/n, y+amp*math.sin(2*math.pi*((x2-x1)*i/n)/per)) for i in range(n+1)]
b += T(100,130,'A: silicon nanomembrane 10592 in silicone host 10593',12,'start')
b += R(100,145,400,60) + PL(wave(105,495,175,10,50),2.0) + T(520,180,'at rest',12,'start')
b += R(100,235,560,60) + PL(wave(105,655,265,3.5,70),2.0) + T(680,270,'stretched',12,'start')
b += AR(100,320,60,320) + AR(660,320,700,320)
b += L(300,145,300,118,0.8)+T(300,114,'10593',13) if False else ''
b += LEAD(500,160,570,135,'10593') + LEAD(425,175+10*math.sin(2*math.pi*(425-105)/50),570,205,'10592') if False else ''
b += L(430,145,470,122,0.8) + T(474,126,'10593',13,'start')
b += L(180,175+10*math.sin(2*math.pi*75/50),240,226,0.8) + T(244,230,'10592',13,'start')
b += T(408,345,'B: semiconductor options for the micro-diode element 10588',12)
b += R(100,360,600,200)
lines = ['Si (soft form: nanomembrane or nanowire)','GaN, SiC: heat, voltage, speed','GaAs, InP: fast optical and RF micro-diodes','MoS2, WSe2, IGZO: atom-thin flexible layers','conjugated organic polymers: soft diode gel','quantum-dot and perovskite colloids: in liquid']
for i,t in enumerate(lines): b += T(130,392+i*30,t,13,'start')
b += L(700,460,730,440,0.8) + T(734,444,'10588',13,'start')
b += T(100,610,'C: cold-stage junction array',12,'start')
b += R(150,630,300,200,2.0) + T(300,650,'cold stage',12)
for r_ in range(3):
    for c_ in range(5):
        x_=180+c_*50; y_=670+r_*48
        b += R(x_,y_,32,32,1.2) + L(x_,y_,x_+32,y_+32,1.0) + L(x_+32,y_,x_,y_+32,1.0)
b += L(450,730,500,700,0.8) + T(504,704,'10594',13,'start')
b += L(430,718,500,760,0.8) + T(504,764,'10595',13,'start')
sheet(12,'Soft silicon in a silicone host, semiconductor options, cold-stage junction array', b)

# ---------------- FIG 13
b = ''
b += AR(60,340,140,340) + T(60,326,'in',12,'start')
b += C(150,340,10,1.6,'black')
b += PL([(150,340),(150,200),(700,200),(700,310)],1.6) + AR(700,290,700,310)
b += L(160,340,640,340) + AR(620,340,640,340)
b += R(640,310,120,60) + T(700,345,'readout',13)
b += L(145,350,110,400,0.8) + T(106,414,'10599',13,'end')
b += L(400,200,400,170,0.8) + T(400,164,'10597',13)
b += L(300,340,300,395,0.8) + T(300,409,'10598',13)
b += R(300,455,200,50) + T(400,485,'controller 10570',13)
b += L(300,480,150,480,1.2,'6 4') + L(150,480,150,352,1.2,'6 4')
b += L(500,480,700,480,1.2,'6 4') + L(700,480,700,372,1.2,'6 4')
b += T(408,160,'',1)
b += T(408,540,'long branch 10597 and short branch 10598 meet at the readout; delay and pulse timing set by 10570',11)
# timeline
b += T(100,590,'pulse trains on neighbouring routes',12,'start')
rows = [('route 1: period 1',1.0,640),('route 2: period 1.6180339887 (golden ratio)',1.6180339887,720),('route 2: period 2 (rational, repeats)',2.0,800)]
u = 40
for name,p,y in rows:
    b += T(100,y-16,name,11,'start') + L(100,y+14,100+u*15,y+14,0.8)
    k=0
    while 100+k*p*u <= 100+u*15:
        b += L(100+k*p*u,y-8,100+k*p*u,y+14,1.4); k+=1
# coincidence circles on rational row and golden row
k=0
while k*2.0*u <= u*15:
    b += C(100+k*2.0*u,806,5,1.0) if False else ''
    k+=1
b += T(100,860,'rational spacing lines pulses up again and again (every second pulse of route 1 coincides);',11,'start')
b += T(100,876,'the golden-ratio spacing never repeats exactly and keeps the best worst-case gap',11,'start')
sheet(13,'Long-path and short-path split with golden-ratio timing and reference-branch readout', b)

# ---------------- sheets 1-8: numerals and footer
mp = lambda m: '>%s<' % ('105'+m.group(1))
for f in sorted(glob.glob(F+'FIG-0[1-8].svg')):
    s = open(f).read()
    s = re.sub(r'>101(\d\d)<', lambda m: '>105%s<' % m.group(1), s)
    s = re.sub(r'Sheet (\d) of \d+', lambda m: 'Sheet %s of %d' % (m.group(1), N_SHEETS), s)
    open(f,'w').write(s)
# drawings.html
svgs = [open(f).read() for f in sorted(glob.glob(F+'FIG-*.svg'))]
WRAP='<html><head><meta charset="utf-8"><style>@page{size:8.5in 11in;margin:0}body{margin:0}div{page-break-after:always;width:8.5in;height:11in;overflow:hidden}</style></head><body>%s</body></html>'
open(F+'drawings.html','w').write(WRAP % ''.join('<div>%s</div>'%s for s in svgs))
print(len(svgs),'sheets')
