
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import cm
import math, random
TOTAL=12
DOCKET='MYSTERIUM-4MOD-001'
W,H=letter; L,R,T,B=2.5*cm,1.5*cm,2.5*cm,1.0*cm
OUT='/workspace/legal/MYSTERIUM-4MOD-001-four-mode-kv-pool-2026-12-17/MYSTERIUM-4MOD-001_Provisional_Drawings.pdf'
def frame(c,fig,sub,s):
    c.setFont('Helvetica-Bold',16); c.drawCentredString(W/2,H-T-6,fig)
    c.setFont('Helvetica',9); c.drawCentredString(W/2,H-T-22,sub)
    c.setFont('Helvetica',8); c.drawString(L,B+4,'Docket '+DOCKET); c.drawRightString(W-R,B+4,'SHEET %d OF %d'%(s,TOTAL))
def lab(c,x,y,tx,ty,t,side=None):
    c.setLineWidth(0.6); c.line(x,y,tx,ty); c.setFont('Helvetica-Bold',12)
    if side is None: side='r' if tx>=x else 'l'
    if side=='r': c.drawString(tx+2,ty-4,t)
    elif side=='l': c.drawRightString(tx-2,ty-4,t)
    elif side=='t': c.drawCentredString(tx,ty+3,t)
    else: c.drawCentredString(tx,ty-13,t)
def box(c,x,y,w,h,t,fs=7.5,lw=1,bold=False):
    c.setLineWidth(lw); c.rect(x,y,w,h); c.setFont('Helvetica-Bold' if bold else 'Helvetica',fs)
    ls=t.split('\n'); n=len(ls)
    for i,l in enumerate(ls): c.drawCentredString(x+w/2,y+h/2+((n-1)/2-i)*(fs+2)-fs*0.35,l)
def arrow(c,x1,y1,x2,y2,lw=0.9):
    c.setLineWidth(lw); c.line(x1,y1,x2,y2); a=math.atan2(y2-y1,x2-x1); s=5
    p=c.beginPath(); p.moveTo(x2,y2); p.lineTo(x2-s*math.cos(a-0.4),y2-s*math.sin(a-0.4)); p.lineTo(x2-s*math.cos(a+0.4),y2-s*math.sin(a+0.4)); p.close(); c.drawPath(p,fill=1,stroke=0)
def txt(c,x,y,t,fs=7.5,bold=False,center=True):
    c.setFont('Helvetica-Bold' if bold else 'Helvetica',fs)
    (c.drawCentredString if center else c.drawString)(x,y,t)

# FIG 1 container-as-rack perspective cutaway
def fig1(c):
    frame(c,'FIG. 1','PERSPECTIVE CUTAWAY OF A 40 FT CONTAINER-AS-RACK ENCLOSURE 200',1)
    x0,y0,w,h,dx,dy=95,330,350,160,75,55
    c.setLineWidth(1.6)
    c.lines([(x0,y0+h,x0+dx,y0+h+dy),(x0+dx,y0+h+dy,x0+w+dx,y0+h+dy),(x0+w+dx,y0+h+dy,x0+w,y0+h),
             (x0+w,y0,x0+w+dx,y0+dy),(x0+w+dx,y0+dy,x0+w+dx,y0+h+dy),(x0+w,y0,x0+w,y0+h),(x0,y0,x0+w,y0)])
    c.setLineWidth(1); c.setDash(4,3); c.line(x0,y0,x0,y0+h); c.line(x0,y0+h,x0+w,y0+h); c.setDash()
    bx,by=x0+dx,y0+dy
    c.setLineWidth(0.8); c.lines([(x0,y0,bx,by),(bx,by,bx,by+h),(bx,by,bx+w-20,by)])
    # back wall board
    gx,gy,gw,gh=bx+12,by+28,w-70,h-58
    c.setLineWidth(1.1); c.rect(gx,gy,gw,gh)
    cols,rows=12,4; sw,sh=14,14
    for i in range(cols):
        for j in range(rows):
            px=gx+8+i*((gw-16-sw)/(cols-1)); py=gy+8+j*((gh-16-sh)/(rows-1)); c.rect(px,py,sw,sh)
    # bus along top
    c.setLineWidth(2.4); c.line(gx,gy+gh+9,gx+gw,gy+gh+9); c.setLineWidth(0.6)
    for i in range(cols):
        px=gx+8+i*((gw-16-sw)/(cols-1))+sw/2; c.line(px,gy+gh+9,px,gy+gh)
    # cooling channel along bottom
    c.setLineWidth(0.9); c.line(gx,gy-9,gx+gw,gy-9); c.line(gx,gy-14,gx+gw,gy-14)
    # wall loop dashed
    c.setDash(1,2); c.rect(bx+4,by+4,w-28,h-8); c.setDash()
    # manager controller
    mx,my=gx+gw+8,gy+20; c.rect(mx,my,22,30); c.line(mx+4,my+22,mx+18,my+22)
    # floor rack board in perspective
    fx0,fy0=x0+40,y0+8
    c.setLineWidth(1); c.lines([(fx0,fy0,fx0+220,fy0),(fx0+220,fy0,fx0+220+24,fy0+18),(fx0+220+24,fy0+18,fx0+24,fy0+18),(fx0+24,fy0+18,fx0,fy0)])
    for i in range(8):
        sx=fx0+10+i*26; c.lines([(sx,fy0+3,sx+14,fy0+3),(sx+14,fy0+3,sx+20,fy0+13),(sx+20,fy0+13,sx+6,fy0+13),(sx+6,fy0+13,sx,fy0+3)])
    # door on right end face
    c.setLineWidth(1); ex=x0+w; c.lines([(ex+14,y0+16,ex+60,y0+50),(ex+60,y0+50,ex+60,y0+h+30),(ex+60,y0+h+30,ex+14,y0+h-4),(ex+14,y0+h-4,ex+14,y0+16)])
    c.line(ex+37,y0+33,ex+37,y0+h+13)
    # labels
    lab(c,x0+dx+150,y0+h+dy,x0+dx+150,y0+h+dy+60,'200','t')
    lab(c,gx+gw*0.3,gy+gh+9,gx+gw*0.3-40,y0+h+dy+40,'206','t')
    lab(c,gx,gy+gh-18,L+10,gy+gh-18,'202','l')
    lab(c,bx+40,by+h-4,bx-10,y0+h+dy+45,'212','t')
    lab(c,gx+8+7,gy+8+7,L+10,gy+8,'204','l')
    lab(c,gx+gw*0.55,gy-14,gx+gw*0.55,y0-60,'208','b')
    lab(c,fx0+100,fy0+3,fx0+60,y0-60,'216','b')
    lab(c,mx+22,my+15,W-R-40,my+80,'214','r')
    lab(c,ex+50,y0+70,W-R-40,y0+40,'210','r')
    txt(c,W/2,y0-110,'FRONT WALL SHOWN CUT AWAY (DASHED); UNIT POSITIONS SHOWN ON THE FAR WALL ONLY',7)

def grid(c,x,y,w,h,cols,rows,cell=8):
    for i in range(cols):
        for j in range(rows):
            px=x+4+i*((w-8-cell)/max(cols-1,1)); py=y+4+j*((h-8-cell)/max(rows-1,1)); c.rect(px,py,cell,cell)
def fig2(c):
    frame(c,'FIG. 2','FRONT VIEWS OF THE SCALES OF THE SAME LAYOUT',2)
    # 2A
    c.setLineWidth(1.4); c.rect(L+10,610,210,28); grid(c,L+10,610,210,28,14,2,8)
    txt(c,L+115,585,'FIG. 2A',9,True); lab(c,L+220,624,L+245,650,'220','r')
    lab(c,L+14+4,614+4,L+30,660,'204','t')
    # 2B
    c.setLineWidth(1.4); c.rect(L+290,590,190,56); grid(c,L+290,590,190,56,12,4,8)
    txt(c,L+385,565,'FIG. 2B',9,True); lab(c,L+480,630,L+492,660,'222','t')
    # 2C 42U
    cx,cy=L+40,180; c.setLineWidth(1.4); c.rect(cx,cy,100,320); grid(c,cx,cy,100,320,6,20,8)
    txt(c,cx+50,155,'FIG. 2C',9,True); lab(c,cx+100,cy+300,cx+130,cy+340,'224','r')
    # 2D wrap
    dx_,dy_=L+230,180; c.setLineWidth(1.4); c.rect(dx_,dy_,100,320); grid(c,dx_,dy_,100,320,6,20,8)
    c.setLineWidth(1); c.rect(dx_-16,dy_,12,320); c.rect(dx_+104,dy_,12,320)
    for k in range(0,320,20): c.line(dx_-16,dy_+k,dx_-4,dy_+k+10); c.line(dx_+104,dy_+k,dx_+116,dy_+k+10)
    txt(c,dx_+50,155,'FIG. 2D',9,True); lab(c,dx_+116,dy_+200,dx_+150,dy_+240,'226','r')
    # 2E 20 ft container
    ex,ey=L+385,300; c.setLineWidth(1.4); c.rect(ex,ey,110,70); c.setLineWidth(1); c.rect(ex+6,ey+8,98,54); grid(c,ex+6,ey+8,98,54,7,4,7)
    txt(c,ex+55,ey-80,'FIG. 2E',9,True); lab(c,ex+80,ey+70,ex+90,ey+110,'228','t'); lab(c,ex+30,ey+8,ex+30,ey-40,'202','b')

def unit(c,x,y,s=78):
    c.setLineWidth(1.4); c.rect(x,y,s,s); c.setLineWidth(1); c.rect(x+6,y+s-10,12,10)
def fig3(c):
    frame(c,'FIG. 3','UNIT TYPES ON THE UNIVERSAL UNIT BODY 230 (TOP VIEWS), WITH COUPLER AND BRIDGE',3)
    s=78; xs=[L+40,L+160,L+280,L+400]; ys=[540,390]
    items=['234','236','238','240','242','244','246','248']
    for k,num in enumerate(items):
        x=xs[k%4]; y=ys[k//4]
        if num=='246':
            c.setLineWidth(1.4); c.rect(x,y,s,s); c.setLineWidth(1); c.rect(x+6,y+s-10,12,10)
            for t in range(3):
                for q in range(5): c.rect(x+12+t*20,y+8+q*11,14,9)
        elif num=='248':
            unit(c,x,y,s); c.rect(x+12,y+14,54,40); c.rect(x+28,y+56,22,8)
        else:
            unit(c,x,y,s)
            if num=='234':
                for q in range(5): c.line(x+8,y+12+q*11,x+s-8,y+12+q*11)
            if num=='236':
                for i in range(5):
                    for j in range(5): c.circle(x+16+i*11,y+14+j*11,2,fill=1)
            if num=='238':
                for q in range(0,60,10): c.line(x+10+q,y+8,x+10,y+8+q); c.line(x+s-10-q,y+s-16,x+s-10,y+s-16-q)
            if num=='240': c.rect(x+24,y+18,30,30); c.rect(x+30,y+24,18,18)
            if num=='242':
                p=c.beginPath(); p.moveTo(x+10,y+35)
                for q in range(1,8): p.lineTo(x+10+q*8,y+35+(10 if q%2 else -10))
                c.drawPath(p,stroke=1,fill=0)
            if num=='244':
                for rr in (8,16,24,32): c.circle(x+s/2,y+s/2-4,rr)
        txt(c,x+s/2,y-20,num,12,True)
    lab(c,xs[0]+s,ys[0]+s/2,xs[0]+s+18,ys[0]+s+40,'230','t')
    lab(c,xs[0]+12,ys[0]+s,xs[0]-6,ys[0]+s+40,'232','t')
    # coupler and bridge row
    y=200; x1=L+60
    c.setLineWidth(1.4); c.rect(x1,y,s,s); c.rect(x1+s,y,s,s); c.rect(x1+2*s+90,y,s,s)
    c.setLineWidth(1); c.rect(x1+s-6,y+s/2-12,12,24,fill=0)
    c.arc(x1+2*s-10,y+s-30,x1+2*s+100,y+s+40,0,180)
    lab(c,x1+s+6,y+s/2,x1+s+40,y-30,'250','b')
    lab(c,x1+2*s+45,y+s+40,x1+2*s+45,y+s+70,'252','t')
    txt(c,W/2,y-70,'250 JOINS FACING EDGES; 252 SPANS A GAP BETWEEN UNITS',7)

def fig4(c):
    frame(c,'FIG. 4','EXPLODED ASSEMBLY OF A 4U CHASSIS 222 (BUILT FROM BOTTOM TO TOP)',4)
    x0,wd=L+30,360
    # chassis tray
    y=150; c.setLineWidth(1.6); c.lines([(x0,y+40,x0,y),(x0,y,x0+wd,y),(x0+wd,y,x0+wd,y+40)])
    lab(c,x0+wd,y+20,x0+wd+40,y+20,'222')
    # cooling manifold
    y=240; c.setLineWidth(1.2); c.rect(x0+20,y,wd-40,14)
    for i in range(8): c.rect(x0+40+i*40,y+14,8,8)
    lab(c,x0+wd-20,y+7,x0+wd+40,y+7,'256')
    # power feed + backplane + positions + bus
    y=320; c.setLineWidth(1.4); c.rect(x0,y,wd,26)
    for i in range(8):
        px=x0+28+i*40; c.rect(px,y+26,26,10); c.rect(px+4,y+30,6,6)
    c.setLineWidth(2.2); c.line(x0+8,y+12,x0+wd-8,y+12); c.setLineWidth(1)
    c.rect(x0-40,y,30,26); c.line(x0-10,y+13,x0,y+13)
    lab(c,x0+wd,y+6,x0+wd+40,y-10,'254')
    lab(c,x0+wd-60,y+12,x0+wd+40,y+16,'206')
    lab(c,x0+28+7*40+26,y+33,x0+wd+40,y+42,'204')
    lab(c,x0-25,y+26,x0-25,y+60,'258','t')
    # edge couplers
    y=430
    for i in range(7): c.rect(x0+28+i*40+24,y,10,18)
    lab(c,x0+28+6*40+34,y+9,x0+wd+40,y+9,'250')
    # units
    y=500
    for i in range(8):
        px=x0+24+i*40; c.setLineWidth(1.3); c.rect(px,y,34,50); c.setLineWidth(1); c.rect(px+3,y+40,8,10)
    lab(c,x0+24+7*40+34,y+25,x0+wd+40,y+25,'230')
    lab(c,x0+24+7*40+11,y+45,x0+wd+40,y+70,'232')
    # assembly axes
    c.setDash(3,3); c.setLineWidth(0.6)
    for i in (0,7):
        ax=x0+28+i*40+13; c.line(ax,y,ax,y-130)
    c.setDash()
    for i in (0,7): arrow(c,x0+24+i*40+17,y-4,x0+24+i*40+17,y-40)
    txt(c,x0+wd/2,600,'UNITS, THEN COUPLERS, THEN BACKPLANE AND BUS, THEN MANIFOLD, THEN CHASSIS',7)

def cellgrid(c,x,y,pattern,cw=30,ch=22):
    rows=len(pattern)
    for j,row in enumerate(pattern):
        for i,ch_ in enumerate(row):
            px=x+i*cw; py=y+(rows-1-j)*ch; c.setLineWidth(0.9); c.rect(px,py,cw,ch); txt(c,px+cw/2,py+ch/2-3,ch_,8,True)
def fig5(c):
    frame(c,'FIG. 5','THE FOUR SELECTABLE MODES IN THE SAME BODY (UNIT POSITION MAPS)',5)
    P={'A':['MMOOMM','MMOODD','MMOODD','MMTTDD'],'B':['IIAAII','IIAACC','IIAACC','IIVVCC'],'C':['MMIIAA','MMIIAA','OOIICC','DDTTVV'],'D':['HHMMMM','HHMMMM','HHMMOO','HHTTDD']}
    pos={'A':(L+20,470),'B':(L+270,470),'C':(L+20,200),'D':(L+270,200)}
    cap={'A':'FIG. 5A  MODE A  STORAGE-ONLY','B':'FIG. 5B  MODE B  COMPUTE-ONLY','C':'FIG. 5C  MODE C  MIXED','D':'FIG. 5D  MODE D  SHARED KV-CACHE POOL'}
    ctl={'A':['260','262'],'B':['264','258','256'],'C':['266','268','270'],'D':['288','284']}
    for k in 'ABCD':
        x,y=pos[k]; cellgrid(c,x,y,P[k]); txt(c,x+90,y+100,cap[k],8,True)
        bx=x
        for n in ctl[k]:
            box(c,bx,y-48,46,20,n,8.5,1,True); c.setLineWidth(0.6); c.line(bx+23,y-28,bx+23,y); bx+=62
    leg=['LEGEND:  I = ALL-IN-ONE UNIT 234   M = MEMORY-ONLY UNIT 236   A = ACCELERATOR-ONLY UNIT 238   C = CORE-ONLY UNIT 240',
         'V = CONVERTER-ONLY UNIT 242   O = OPTICAL STORE UNIT 244   T = TOWER MODULE 246   D = DRIVE BAY CARRIER 248   H = HOST 280',
         'EACH SQUARE IS A UNIT POSITION 204; THE MIX IS CHANGED BY RESEATING UNITS, NOT BY REDESIGNING THE BODY']
    for i,l in enumerate(leg): txt(c,W/2,110-i*12,l,7)

def fig6(c):
    frame(c,'FIG. 6','BLOCK DIAGRAM OF THE SHARED KV-CACHE POOL (MODE D)',6)
    hx=[L+20,L+140,L+260,L+380]
    for x in hx:
        box(c,x,640,100,30,'HOST\n280',8); box(c,x+30,605,40,18,'282',7.5); c.setLineWidth(0.8); c.line(x+50,640,x+50,623); arrow(c,x+50,605,x+50,572)
    box(c,L+10,500,480,70,'',8); txt(c,L+60,555,'POOL FABRIC 284',8,True)
    box(c,L+150,508,320,44,'',8); txt(c,L+200,540,'FABRIC ARBITER 286',7.5,True)
    for i in range(3): box(c,L+260+i*36,512,30,22,'326',7)
    box(c,L+380,512,80,22,'328',7)
    arrow(c,L+250,500,L+250,472)
    box(c,L+10,300,480,170,'',8); txt(c,L+70,455,'POOL CONTROLLER 288',8,True)
    box(c,L+30,370,140,60,'KV BLOCK\nDIRECTORY 290',8); box(c,L+190,370,140,60,'LOCK AND\nSEMAPHORE\nTABLE 292',8); box(c,L+350,370,120,60,'COHERENCE\nENGINE 294',8)
    box(c,L+30,312,440,44,'TIERING ENGINE 306',8)
    c.setLineWidth(0.8)
    for x in (L+60,L+180,L+300,L+420): arrow(c,x,300,x,262)
    names=[('HOT TIER\n298',L+10),('HOLD-UNTIL-\nCHANGE TIER\n300',L+132),('OPTICAL\nTIER\n302',L+254),('SOLID-STATE\nTIER\n304',L+376)]
    for t_,x in names:
        box(c,x,150,112,110,'',8); ls=t_.split('\n')
        for i,l in enumerate(ls): txt(c,x+56,240-i*10,l,7.5,True)
        for i in range(4):
            for j in range(2): c.rect(x+14+i*22,160+j*22,16,16)
    lab(c,L+10+14+8,160+8,L+10+14+8-30,120,'296','b')
    txt(c,W/2,96,'INVALIDATIONS FROM 294 RETURN TO EACH HOST 280 OVER THE POOL FABRIC 284',7)

def fig7(c):
    frame(c,'FIG. 7','DIRECTORY ENTRY 308 AND THE LOCK STATES OF THE LOCK STATE FIELD 314',7)
    f=[('310','BLOCK ID'),('312','OWNER'),('314','LOCK STATE'),('316','VERSION'),('318','SHARERS'),('320','TIER'),('322','LEASE'),('324','ACCESSES')]
    x0,y0,cw=L+5,600,61
    for i,(n,t_) in enumerate(f):
        c.setLineWidth(1.2); c.rect(x0+i*cw,y0,cw,40); txt(c,x0+i*cw+cw/2,y0+24,n,9,True); txt(c,x0+i*cw+cw/2,y0+9,t_,6.5)
    lab(c,x0,y0+40,x0+20,y0+70,'308','r')
    S={'FREE':(W/2,470),'SHARED':(L+90,330),'EXCLUSIVE':(W-R-110,330),'INVALIDATING':(W/2,190)}
    for k,(x,y) in S.items(): c.setLineWidth(1.3); c.roundRect(x-60,y-18,120,36,8); txt(c,x,y-3,k,8,True)
    def ar(a,b,t_,dx=0,dy=0,off=(0,0)):
        (x1,y1),(x2,y2)=S[a],S[b]; x1+=off[0]; x2+=off[0]; y1+=off[1]; y2+=off[1]
        arrow(c,x1+(x2-x1)*0.22,y1+(y2-y1)*0.22,x1+(x2-x1)*0.78,y1+(y2-y1)*0.78)
        mx,my=(x1+x2)/2+dx,(y1+y2)/2+dy; txt(c,mx,my,t_,6.8)
    ar('FREE','SHARED','READ LOCK',-55,8,(-14,0))
    ar('SHARED','FREE','',0,0,(14,0)); txt(c,262,372,'LAST RELEASE',6.8)
    ar('FREE','EXCLUSIVE','WRITE LOCK',55,8,(14,0))
    ar('EXCLUSIVE','INVALIDATING','COMMIT',52,-4)
    ar('INVALIDATING','FREE','',0,0,(0,0)); txt(c,W/2+28,260,'ALL ACKS',6.8)
    ar('SHARED','INVALIDATING','UPGRADE',-52,-4)
    ar('EXCLUSIVE','FREE','',0,0,(-14,0)); txt(c,352,372,'LEASE EXPIRY',6.8)
    txt(c,W/2,120,'A WRITE IS VISIBLE TO OTHER HOSTS ONLY AFTER ALL SHARERS IN 318 ACKNOWLEDGE THE INVALIDATION',7)

def flow(c,steps,x,ytop,w,hh=30,gap=16,fs=7.2):
    ys=[]
    for i,s_ in enumerate(steps):
        y=ytop-i*(hh+gap); box(c,x,y,w,hh,s_,fs); ys.append(y)
        if i: arrow(c,x+w/2,ys[i-1],x+w/2,y+hh)
    return ys
def fig8(c):
    frame(c,'FIG. 8','FLOW OF A HOST ACCESS TO A KV BLOCK 296 (STEPS K1 TO K10)',8)
    st=['K1  HOST 280 SENDS A READ OR WRITE REQUEST\nTHROUGH HOST PORT 282','K2  ARBITER 286 PLACES IT IN LATENCY CLASS QUEUE 326\nAND CHARGES CREDIT COUNTER 328',
        'K3  POOL CONTROLLER 288 LOOKS UP DIRECTORY ENTRY 308\nIN KV BLOCK DIRECTORY 290','K4  LOCK AND SEMAPHORE TABLE 292 GRANTS A SHARED\nOR EXCLUSIVE LOCK WITH A LEASE IN 322',
        'K5  IF NOT GRANTED, REQUEST WAITS IN ITS QUEUE;\nA WAITER COUNT LIMITS STARVATION','K6  READ: DATA RETURNED FROM TIER IN 320;\nHOST ADDED TO SHARER SET 318',
        'K7  WRITE: DATA PLACED IN HOT TIER 298;\nVERSION 316 RAISED ON COMMIT','K8  COHERENCE ENGINE 294 INVALIDATES EVERY\nOTHER SHARER AND COLLECTS ACKNOWLEDGEMENTS',
        'K9  LOCK RELEASED; OWNER 312 RESET TO NONE;\nACCESS COUNTER 324 UPDATED','K10  TIERING ENGINE 306 RE-RANKS THE BLOCK\nFOR PROMOTION OR DEMOTION']
    flow(c,st,L+60,636,370,32,15)

def fig9(c):
    frame(c,'FIG. 9','EVICTION AND TIERING OF KV BLOCKS 296 (STEPS E1 TO E8)',9)
    st=['E1  READ ACCESS COUNTER 324\nAND LEASE 322 OF EACH ENTRY','E2  SCORE HEAT FROM REUSE,\nAGE AND SHARER COUNT','E3  KEEP HOT BLOCKS IN\nHOT TIER 298',
        'E4  UNCHANGED BLOCKS GO TO\nHOLD-UNTIL-CHANGE TIER 300','E5  WARM BLOCKS DEMOTED TO\nOPTICAL TIER 302','E6  COLD BLOCKS DEMOTED TO\nSOLID-STATE TIER 304',
        'E7  PROMOTE ON REUSE BEFORE\nTHE HOST NEEDS THE BLOCK','E8  UPDATE TIER LOCATION 320;\nNEVER MOVE A LOCKED BLOCK']
    flow(c,st,L+10,630,220,34,18)
    tx=L+330; names=[('298',560),('300',460),('302',360),('304',260)]
    for n,y in names: box(c,tx,y,110,50,n,10,1.2,True)
    for i in range(3):
        y1=names[i][1]; y2=names[i+1][1]+50
        arrow(c,tx+30,y1,tx+30,y2); arrow(c,tx+80,y2,tx+80,y1)
    txt(c,tx+15,652,'DEMOTE',7,True,False); txt(c,tx+62,652,'PROMOTE',7,True,False)
    c.setLineWidth(0.6); arrow(c,tx+30,644,tx+30,618); arrow(c,tx+80,618,tx+80,644)

def fig10(c):
    frame(c,'FIG. 10','SECTION OF A POTTED UNIT 330 (TAMPER PROTECTION REQUIRED ON EVERY UNIT OF EVERY MODE)',10)
    x0,y0,w,h=L+60,250,360,300
    c.setLineWidth(3); c.rect(x0,y0,w,h); c.setLineWidth(1)
    fx,fy,fw,fh=x0+60,y0+50,w-120,170
    c.setLineWidth(2); c.rect(fx,fy,fw,fh); c.setLineWidth(1)
    random.seed(5)
    for i in range(180):
        px=fx+4+random.random()*(fw-8); py=fy+4+random.random()*(fh-8)
        if fx+fw/2-50<px<fx+fw/2+50 and py>fy+fh-40: continue
        if fx+fw/2-58<px<fx+fw/2+58 and fy+18<py<fy+110: continue
        c.circle(px,py,0.9 if i%2 else 1.5,fill=1 if i%2 else 0)
    cx,cy,cw,ch=fx+fw/2-45,fy+30,90,55; c.rect(cx,cy,cw,ch)
    c.rect(cx+8,cy+8,34,20); c.rect(cx+52,cy+8,28,20)
    for k in range(2):
        c.setDash(1,1+k); c.rect(cx-8-k*7,cy-8-k*5,cw+16+k*14,ch+16+k*10); c.setDash()
    c.rect(fx+fw/2-50,fy+fh-36,100,36)
    c.circle(fx+30,fy+20,10)
    c.rect(x0+20,y0,w-40,10)
    c.line(x0,y0+h-30,x0+w,y0+h-30); c.rect(x0+w-70,y0+h-34,40,8)
    c.rect(x0+w-24,y0+h-42,14,20)
    lab(c,x0,y0+h-10,x0-30,y0+h+40,'330','t')
    lab(c,x0+w,y0+30,x0+w+40,y0+30,'354')
    lab(c,fx,fy+fh-60,x0-30,fy+fh-60,'348','l')
    lab(c,fx+20,fy+fh-30,x0-30,fy+fh-10,'334','l')
    lab(c,fx+12,fy+150,x0-30,fy+fh+30,'358','l')
    lab(c,cx+cw,cy+ch-6,x0+w+40,cy+ch+30,'332')
    lab(c,cx+8+34,cy+18,x0+w+40,cy+10,'338')
    lab(c,cx+52+28,cy+12,x0+w+40,cy-20,'342')
    lab(c,cx-15,cy-13,x0-30,cy-30,'336','l')
    lab(c,fx+30-10,fy+20,x0-30,fy-45,'344','l')
    lab(c,fx+fw/2,fy+fh,fx+fw/2+40,y0+h+40,'346','t')
    lab(c,x0+40,y0+5,x0+40,y0-40,'356','b')
    lab(c,x0+w-50,y0+h-30,x0+w-80,y0+h+40,'360','t')
    lab(c,x0+w-17,y0+h-42,x0+w+40,y0+h-110,'350')

def fig11(c):
    frame(c,'FIG. 11','EXPLODED ASSEMBLY OF THE POTTED UNIT 330 AND ITS ERASE PATH',11)
    x0,wd=L+80,300
    layers=[(170,'354','BOTTOM SHELL WITH CONNECTOR AREA'),(230,'344','STORED-ENERGY SOURCE ON BOARD'),(290,'336','FIRST TRACE LAYER'),
            (350,'332','CORE WITH SECURE ELEMENT AND KEY STORE'),(410,'336','SECOND TRACE LAYER, HALF-PITCH OFFSET'),(470,'348','FRAME WITH HEAT WINDOW, POTTED'),
            (530,'354','TOP SHELL'),(590,'360','SEAL OVER LID SEAM')]
    for y,n,t_ in layers:
        c.setLineWidth(1.2)
        if n=='336': c.setDash(2,2)
        c.rect(x0,y,wd,26); c.setDash(); txt(c,x0+wd/2,y+9,t_,7)
        lab(c,x0+wd,y+13,x0+wd+30,y+13,n)
    c.setDash(3,3); c.setLineWidth(0.6); c.line(x0-20,170,x0-20,616); c.setDash()
    for y,_,_2 in layers[1:]: arrow(c,x0-20,y,x0-20,y-28)
    txt(c,x0-20,625,'A1 TO A8',7,True)
    # erase path block diagram
    yb=70
    box(c,L+10,yb,90,30,'TRACE 336\nSENSOR 350',7); box(c,L+130,yb,100,30,'SECURE\nELEMENT 338',7)
    box(c,L+260,yb,110,30,'KEY STORE 342\nSTORED KEY 340',7); box(c,L+400,yb,90,30,'EVENT LOG\n352',7)
    arrow(c,L+100,yb+15,L+130,yb+15); arrow(c,L+230,yb+15,L+260,yb+15); arrow(c,L+370,yb+15,L+400,yb+15)
    txt(c,W/2,yb+42,'ERASE PATH: A BREAK IN 336 OR A REPORT FROM 350 ERASES 340 IN 342 AND LATCHES 352',7)

def fig12(c):
    frame(c,'FIG. 12','APPLICABLE HARDWARE FAMILIES 401 TO 413 IN THE FOUR MODES',12)
    rows=[('401','Container-as-rack, wrap rack','storage units in|every position','compute units,|power-limited','any ratio,|same body','pool and hosts|in one enclosure'),
     ('402','All-in-one stacked units','memory-loaded|units','full compute|units','memory and compute|in one unit','KV in memory|layers, shared'),
     ('403','Single-function unit arrays','memory-only|units 236','accelerator and|core-only units','single-function|plus all-in-one','memory-only units|as pool memory'),
     ('404','Light-linked module medium','memory modules|in medium','processing|modules','mixed-function|modules','pool reached|by light links'),
     ('405','Gel-carried computing medium','memory modules|in gel','compute modules|in gel','memory and|compute modules','gel pool with|pool controller'),
     ('406','Optical towers, hold-until-change','optical store|towers','towers feed|compute units','towers beside|processors','hold-until-change|KV tier'),
     ('407','Plug-in memory sticks, modules','sticks, modules,|cards','host compute|with stick slots','sticks plus|package towers','multi-host|module pool'),
     ('408','Edge-length store','store to|rack edge','edge buffer|feeds compute','beside rack|compute','cold KV tier with|front buffer'),
     ('409','Rack, path, compute chain','super path|to storage','rack feet, pads,|whole-rack wrap','wrap holds|mixed units','pool fabric|along chain'),
     ('410','Equal-length branching superlink','links storage|units','shares spare|capacity','links both|kinds','pool fabric with|coherence'),
     ('411','Power and compute campus','pooled memory|blocks','compute|blocks','tiered memory|with compute','campus|KV pool'),
     ('412','Game system, dock, screens','storage|cartridges','main unit, hand-|held, screens','internal storage|and cartridges','dock-held|local KV pool'),
     ('413','Tamper-protected equipment','every storage|unit potted','every compute|unit potted','every unit|potted','every pool|unit potted')]
    x0=L-5; cws=[34,140,82,82,82,84]; y=630; rh=37
    hd=['REF.','FAMILY','MODE A|STORAGE-ONLY','MODE B|COMPUTE-ONLY','MODE C|MIXED','MODE D|KV-CACHE POOL']
    def rowdraw(vals,y,bold=False,fs=6.6):
        x=x0
        for i,v in enumerate(vals):
            c.setLineWidth(0.8); c.rect(x,y,cws[i],rh); ls=v.split('|')
            for k,l in enumerate(ls): txt(c,x+cws[i]/2,y+rh/2+((len(ls)-1)/2-k)*9-2.5,l,7.5 if (i==0) else fs,bold or i==0)
            x+=cws[i]
    rowdraw(hd,y,True,6.6)
    for j,rw in enumerate(rows): rowdraw(list(rw),y-(j+1)*rh)

c=canvas.Canvas(OUT,pagesize=letter)
c.setTitle('MYSTERIUM-4MOD-001 Provisional Drawings'); c.setAuthor('the project')
for f in (fig1,fig2,fig3,fig4,fig5,fig6,fig7,fig8,fig9,fig10,fig11,fig12):
    f(c); c.showPage()
c.save(); print('saved')
