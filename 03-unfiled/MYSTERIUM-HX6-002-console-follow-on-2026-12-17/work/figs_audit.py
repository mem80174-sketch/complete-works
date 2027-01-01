from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import cm
import sys, math, textwrap
W,H=letter
L,R,T,B=2.5*cm,1.5*cm,2.5*cm,1.0*cm
DOCKET='MYSTERIUM-HX6-002'
TOTAL=int(sys.argv[2]) if len(sys.argv)>2 else 21
def frame(c,title,sheet):
    c.setFont('Helvetica-Bold',16); c.drawCentredString(W/2,H-T-6,title)
    c.setFont('Helvetica',8); c.drawString(L,B+4,'Docket '+DOCKET); c.drawRightString(W-R,B+4,'SHEET %d OF %d'%(sheet,TOTAL))
def subtitle(c,t,y=None):
    c.setFont('Helvetica',8.5); c.drawCentredString(W/2,(H-T-22) if y is None else y,t)
def wrap(t,w,fs):
    return textwrap.wrap(t,max(8,int(w/(fs*0.5))))
def box(c,x,y,w,h,label,fs=7,lw=1,dash=False,bold=False):
    c.setLineWidth(lw)
    if dash: c.setDash(3,2)
    c.rect(x,y,w,h); c.setDash()
    c.setFont('Helvetica-Bold' if bold else 'Helvetica',fs)
    lines=[]
    for part in label.split('\n'): lines+=wrap(part,w-6,fs) or ['']
    lh=fs+1.5
    y0=y+h/2+(len(lines)-1)*lh/2-fs*0.35
    for i,l in enumerate(lines): c.drawCentredString(x+w/2,y0-i*lh,l)
def arrow(c,x1,y1,x2,y2,head=True):
    c.setLineWidth(0.9); c.line(x1,y1,x2,y2)
    if not head: return
    a=math.atan2(y2-y1,x2-x1); s=5
    p=c.beginPath(); p.moveTo(x2,y2); p.lineTo(x2-s*math.cos(a-0.4),y2-s*math.sin(a-0.4)); p.lineTo(x2-s*math.cos(a+0.4),y2-s*math.sin(a+0.4)); p.close(); c.drawPath(p,fill=1,stroke=0)
def leader(c,x,y,tx,ty):
    c.setLineWidth(0.6); c.line(x,y,tx,ty)
def lab(c,x,y,t,fs=7,bold=False,center=False):
    c.setFont('Helvetica-Bold' if bold else 'Helvetica',fs)
    (c.drawCentredString if center else c.drawString)(x,y,t)
def heading(c,x,y,t):
    lab(c,x,y,t,8.5,True)
def slab(c,cx,y,w,h,dx=16,dy=7):
    p=c.beginPath(); p.moveTo(cx-w/2,y); p.lineTo(cx-w/2+dx,y+dy); p.lineTo(cx+w/2+dx,y+dy); p.lineTo(cx+w/2,y); p.close()
    c.setLineWidth(1); c.drawPath(p,stroke=1,fill=0)
    c.rect(cx-w/2,y-h,w,h)
    q=c.beginPath(); q.moveTo(cx+w/2,y-h); q.lineTo(cx+w/2+dx,y-h+dy); q.lineTo(cx+w/2+dx,y+dy); c.drawPath(q,stroke=1,fill=0)
def num(c,x,y,n):
    c.setFont('Helvetica-Bold',8.5); c.drawString(x,y,n)

# ---------------- sheet 13: exploded console ----------------
def s13(c,sheet):
    frame(c,'FIG. A1',sheet)
    subtitle(c,'EXPLODED ASSEMBLY OF THE DRAWER-FREE CONSOLE, BOTTOM TO TOP')
    cx=W/2+10; w=280
    items=[
     ('FEET 26 (6.0 mm UNDER-BASE AIR GAP)','26'),
     ('BASE WITH FULL-BASE ALUMINUM SPREADER 24','24'),
     ('HOT-CORE HEX BOARD 22, VOLTAGE REGULATOR MODULE 816, CORE MODULE 467','22'),
     ('LOWERED CENTRAL VAPOR CHAMBER 18','18'),
     ('FIN STACK 20','20'),
     ('SEALED STORAGE PLANE 428 (STORAGE ONLY)','428'),
     ('FRONT 92 mm INTAKE FAN 28, DUST FILTER CARTRIDGE 32, CHIN LOUVER 30','28'),
     ('ASSIST FANS 38 AND REAR EXHAUST FANS 36; I/O BAY PANEL 76','36'),
     ('CARTRIDGE BAY 34 (FLAT BAY OR DROP-IN POCKET 400)','34'),
     ('OUTER SHELL 10 WITH INVERTED-BOWL CEILING 12','10'),
     ('140 mm TOP EXHAUST FAN 14 AND TOP LOUVERS 16','14'),
    ]
    y=140; step=48
    ys=[]
    for t,n in items:
        slab(c,cx,y,w,18)
        c.setFont('Helvetica',6.6); c.drawCentredString(cx+8,y-12,t)
        leader(c,cx+w/2+16,y-9,cx+w/2+34,y-9); num(c,cx+w/2+37,y-12,n)
        ys.append(y); y+=step
    c.setDash(4,3); c.setLineWidth(0.7); c.line(cx-w/2-14,ys[0]-28,cx-w/2-14,ys[-1]+14); c.setDash()
    c.setFont('Helvetica',7.5); c.drawCentredString(W/2,ys[0]-44,'ASSEMBLY AXIS: PARTS ARE STACKED UPWARD IN THE ORDER OF ASSEMBLY STEPS 1 TO 10')
    x=L+4
    order=['ASSEMBLY ORDER:  1 FEET 26, SPREADER 24;   2 BOARD 22, 816, 467;   3 VAPOR CHAMBER 18;   4 FIN STACK 20;   5 STORAGE PLANE 428;',
           '6 FAN 28, FILTER 32;   7 FANS 36, 38, I/O PANEL 76;   8 BAY 34, TEST WITH 90 AND 92;   9 SHELL 10, CEILING 12;   10 TOP FAN 14, LOUVERS 16']
    for i,o in enumerate(order):
        c.setFont('Helvetica',6.4); c.drawCentredString(W/2,ys[0]-58-i*10,o)

# ---------------- sheet 14: shell options, wall heat, power, keying ----------------
def s14(c,sheet):
    frame(c,'FIG. A2',sheet)
    subtitle(c,'CONSOLE: SHELL SURFACE OPTIONS, WALL HEAT SHED, OUTSIDE POWER, CARTRIDGE KEYING AND SEALS')
    x0=L+6; x1=W-R-6
    top=H-T-40
    heading(c,x0,top,'FIG. A2A  OUTER SHELL SURFACE OPTIONS (SECTIONS THROUGH A FACET)')
    bw=(x1-x0-30)/4; bh=70; yb=top-16-bh
    names=[('PLAIN FACET','10'),('OUTER WAVY RIPPLES 600','600'),('FINE STREAMWISE RIBLETS 602','602'),('RIPPLED BODY 604','604')]
    for i,(t,n) in enumerate(names):
        x=x0+i*(bw+10)
        c.setLineWidth(1); c.rect(x,yb,bw,bh)
        yy=yb+22
        p=c.beginPath(); p.moveTo(x+6,yy)
        if i==0: p.lineTo(x+bw-6,yy)
        elif i==1:
            for k in range(1,61):
                xx=x+6+(bw-12)*k/60; p.lineTo(xx,yy+7*math.sin(k/60*2*math.pi*2))
        elif i==2:
            k=0; xx=x+6
            while xx<x+bw-6:
                p.lineTo(xx,yy+5); p.lineTo(xx+2,yy); xx+=5
        else:
            for k in range(1,61):
                xx=x+6+(bw-12)*k/60; p.lineTo(xx,yy+10*math.sin(k/60*2*math.pi*1.5))
        c.setLineWidth(1.2); c.drawPath(p,stroke=1,fill=0)
        c.setFont('Helvetica',6.3)
        for j,l in enumerate(wrap(t,bw-6,6.3)): c.drawCentredString(x+bw/2,yb+bh-12-j*8,l)
    y=yb-24
    heading(c,x0,y,'FIG. A2B  HEAT SHED THROUGH THE WALLS AND OUTSIDE POWER')
    yb2=y-190
    box(c,x0,yb2,x1-x0,180,'',lw=1.4); lab(c,x0+6,yb2+168,'CONSOLE SHELL 10',7.5,True)
    box(c,x0+14,yb2+110,110,40,'HOT-CORE BOARD 22\nCORE MODULE 467')
    box(c,x0+150,yb2+110,100,40,'VAPOR CHAMBER 18')
    arrow(c,x0+124,yb2+130,x0+150,yb2+130)
    box(c,x0+280,yb2+110,90,40,'HEAT PIPES OR\nVAPOR CHAMBER\nLINKS 802')
    arrow(c,x0+250,yb2+130,x0+280,yb2+130)
    box(c,x0+395,yb2+110,90,40,'THIN METAL\nFACETS 800')
    arrow(c,x0+370,yb2+130,x0+395,yb2+130)
    box(c,x0+14,yb2+50,110,36,'HIDDEN FINS 804 ON\nLOWER FLARE FACETS')
    box(c,x0+150,yb2+50,110,36,'FINS 806 ON UNDERSIDE\nOF BASE (6.0 mm GAP)')
    box(c,x0+290,yb2+50,195,36,'TAMPER-EVIDENT SEAL OR LABEL 461\nOVER SEAMS, LID SCREWS, LATCHES')
    box(c,x0-0+14,yb2+8,0,0,'')
    y=yb2-24
    heading(c,x0,y,'FIG. A2C  OUTSIDE POWER SUPPLY AND DIRECT-CURRENT INLET')
    yb3=y-70
    xs=[x0,x0+120,x0+250,x0+380]
    labs=['OUTSIDE POWER\nSUPPLY 810','OUTSIDE CABLE 814\n(DC, 60 V OR LESS)','DIRECT-CURRENT\nINLET 812 (OR 7600)','VOLTAGE REGULATOR\nMODULE 816 ON BOARD 22']
    ws=[105,115,115,110]
    for x,t,w in zip(xs,labs,ws): box(c,x,yb3,w,44,t)
    for i in range(3): arrow(c,xs[i]+ws[i],yb3+22,xs[i+1],yb3+22)
    y=yb3-24
    heading(c,x0,y,'FIG. A2D  CARTRIDGE KEYING (TOP VIEW OF CARTRIDGE AND SIDE GUIDE)')
    yb4=y-110
    c.setLineWidth(1)
    gx=x0+30
    c.setLineWidth(1); c.rect(gx,yb4+10,230,80)            # bay outline
    c.setLineWidth(1.4); c.rect(gx+30,yb4+25,150,50)       # cartridge
    lab(c,gx+105,yb4+46,'CARTRIDGE 90 / 92',7,center=True)
    # side guide on the right with notch; bulge on cartridge right edge enters notch
    c.setLineWidth(1); c.rect(gx+196,yb4+14,22,72)
    c.setFillColorRGB(1,1,1); c.rect(gx+196,yb4+40,12,20,stroke=0,fill=1); c.setFillColorRGB(0,0,0)
    c.setLineWidth(1); c.line(gx+196,yb4+40,gx+208,yb4+40); c.line(gx+208,yb4+40,gx+208,yb4+60); c.line(gx+208,yb4+60,gx+196,yb4+60)
    c.setLineWidth(1.4); c.rect(gx+180,yb4+42,24,16)
    lab(c,gx+105,yb4-2,'MOUTH OF FLAT BAY / SIDE GUIDE',6.3,center=True)
    leader(c,gx+196,yb4+50,gx+250,yb4+92); num(c,gx+253,yb4+89,'506'); lab(c,gx+273,yb4+89,'KEYING BULGE OF THE CARTRIDGE',6.5)
    leader(c,gx+208,yb4+44,gx+250,yb4+30); num(c,gx+253,yb4+27,'508'); lab(c,gx+273,yb4+27,'KEYING NOTCH OF THE SIDE GUIDE 504',6.5)
    leader(c,gx+207,yb4+80,gx+250,yb4+62); num(c,gx+253,yb4+59,'504'); lab(c,gx+273,yb4+59,'FIXED SIDE GUIDE',6.5)
    lab(c,gx+250,yb4+8,'THE BULGE 506 FITS THE NOTCH 508',6.3)
    lab(c,gx+250,yb4-2,'IN ONE ORIENTATION ONLY',6.3)

# ---------------- sheet 15: display unit ----------------
def s15(c,sheet):
    frame(c,'FIG. A3',sheet)
    subtitle(c,'ALL-IN-ONE DISPLAY UNIT 1300: SIDE SECTION, SWAPPABLE CORE AND TAMPER PROTECTION')
    x0=L+6
    top=H-T-44
    heading(c,x0,top,'FIG. A3A  SIDE SECTION (NOT TO SCALE)')
    # panel stack vertical
    px=x0+60; ptop=top-20; ph=300
    layers=[('FRONT FACE 1302',10,None),('DISPLAY PANEL 1301',26,'dots'),('BACK FACE 1303',10,None),('BACK PLATE 1304',22,'////')]
    xx=px
    for t,wd,h in layers:
        c.setLineWidth(1)
        if h: 
            c.saveState(); 
            pth=c.beginPath(); pth.rect(xx,ptop-ph,wd,ph); c.clipPath(pth,stroke=0,fill=0)
            c.setLineWidth(0.4)
            if h=='////':
                for k in range(-int(ph),int(wd)+10,6): c.line(xx+k,ptop-ph,xx+k+ph,ptop)
            else:
                for k in range(0,int(ph),6):
                    for j in range(0,int(wd),6): c.circle(xx+j+3,ptop-ph+k+3,0.8,stroke=0,fill=1)
            c.restoreState()
        c.setLineWidth(1); c.rect(xx,ptop-ph,wd,ph)
        xx+=wd
    # bezel
    c.setLineWidth(1.4); c.rect(px-10,ptop-ph-10,xx-px+10,ph+20)
    # core on back
    c.setLineWidth(1.2); c.rect(xx,ptop-200,90,110)
    lab(c,xx+6,ptop-105,'SWAPPABLE',7); lab(c,xx+6,ptop-115,'CORE 1350',7)
    c.rect(xx-8,ptop-165,8,40); 
    # rails
    c.setLineWidth(0.8); c.line(xx,ptop-92,xx+90,ptop-92); c.line(xx,ptop-198,xx+90,ptop-198)
    # chin
    c.setLineWidth(1); c.rect(xx,ptop-ph-10,120,40)
    lab(c,xx+30,ptop-ph+6,'CHIN 1330',7)
    lx=xx+130
    calls=[('BEZEL BORDER 1305',px-10,ptop+8,lx,ptop-5),
           ('FRONT FACE 1302',px+10,ptop-14,lx,ptop-30),
           ('BACK FACE 1303',px+46,ptop-30,lx,ptop-55),
           ('BACK PLATE 1304',px+57,ptop-30,lx,ptop-80),
           ('GUIDE RAILS 1353',xx+45,ptop-92,lx,ptop-110),
           ('BACK CONNECTOR 1351',xx-4,ptop-145,lx,ptop-140),
           ('SWAPPABLE CORE 1350, CORE MODULE 1400 (POTTED)',xx+70,ptop-125,lx,ptop-170),
           ('SPREADER OR VAPOR CHAMBER 1363',xx+30,ptop-185,lx,ptop-200),
           ('RELEASE LATCH 1352',xx+82,ptop-200,lx,ptop-230)]
    for t,ax,ay,tx,ty in calls:
        leader(c,ax,ay,tx-4,ty+3); lab(c,tx,ty,t,7)
    y=ptop-ph-50
    heading(c,x0,y,'FIG. A3B  TAMPER PROTECTION OF THE DISPLAY UNIT CORE MODULE 1400')
    yb=y-130
    box(c,x0,yb,250,115,'',lw=1.4)
    box(c,x0+20,yb+35,90,45,'PROCESSOR UNIT 1310\nOR CORE 1350')
    c.setDash(2,2); c.rect(x0+10,yb+20,230,80); c.setDash()
    lab(c,x0+120,yb+90,'TRACE 1482 IN BACK PLATE COVER',6.3)
    lab(c,x0+14,yb+8,'HEAT WINDOW TO BACK PLATE 1304',6.3)
    box(c,x0+270,yb+70,110,40,'SECURE ELEMENT\n1483')
    box(c,x0+270,yb+10,110,40,'STORED-ENERGY\nSOURCE 1484')
    box(c,x0+395,yb+40,100,40,'SEAL 461 ON\nCORE LATCH')
    arrow(c,x0+240,yb+60,x0+270,yb+85)
    arrow(c,x0+240,yb+50,x0+270,yb+30)
    y=yb-26
    heading(c,x0,y,'FIG. A3C  DISPLAY LINK IN THE POWER CABLE')
    yb2=y-60
    box(c,x0,yb2,150,40,'OUTSIDE CONVERTER 1600')
    box(c,x0+330,yb2,160,40,'DISPLAY UNIT 1300\nENERGY DOOR 1602')
    c.setLineWidth(1.4); c.rect(x0+150,yb2+10,180,20)
    lab(c,x0+240,yb2+36,'CABLE: POWER CONDUCTORS + DISPLAY LINK 1390',6.3,center=True)
    arrow(c,x0+150,yb2+20,x0+150,yb2+20,False)

# ---------------- sheet 16: stacked processor ----------------
def s16(c,sheet):
    frame(c,'FIG. A4',sheet)
    subtitle(c,'STACKED PROCESSOR UNIT 1310: LAYERS, COOLANT NETWORK, COOLANT LOOP AND POWER FEED')
    x0=L+6
    top=H-T-44
    heading(c,x0,top,'FIG. A4A  STACKED PROCESSOR UNIT 1310 (SECTION)')
    sx=x0+40; sw=200; yy=top-20
    rows=[('MEMORY-COOLING LAYER 1314','1314'),('BONDED LOGIC LAYER 1311','1311'),('INTERLAYER TUNNEL LAYER 1312','1312'),('BONDED LOGIC LAYER 1311','1311'),('INTERLAYER TUNNEL LAYER 1312','1312'),('BONDED LOGIC LAYER 1311','1311'),('MEMORY-COOLING LAYER 1314','1314')]
    rh=20
    for i,(t,n) in enumerate(rows):
        y=yy-(i+1)*rh
        c.setLineWidth(1); c.rect(sx,y,sw,rh)
        if 'TUNNEL' in t:
            c.setLineWidth(0.5)
            for k in range(int(sx+8),int(sx+sw-4),14): c.rect(k,y+6,8,8)
        lab(c,sx+sw+40,y+6,t,7)
        leader(c,sx+sw,y+rh/2,sx+sw+36,y+rh/2)
    # hollow core
    mid=(yy-len(rows)*rh+yy)/2
    c.setLineWidth(1.2); c.rect(sx+sw/2-12,yy-len(rows)*rh,24,len(rows)*rh)
    lab(c,sx+sw/2,yy-len(rows)*rh-12,'HOLLOW COOLANT CORE 1313',6.5,center=True)
    yb=yy-len(rows)*rh-30
    heading(c,x0,yb,'FIG. A4B  COOLANT NETWORK AND COOLANT LOOP')
    y2=yb-110
    items=['HOLLOW CORE 1313,\nTUNNEL LAYERS 1312,\nSLOT TUNNELS 1408','EQUAL-LENGTH\nBRANCHING\nMANIFOLD 1409','RING ROOT 1410\nDIMPLES 1411\nNON-STICK WALLS 1412','COOLANT LINES 1416\nCOOLANT LOOP 1413','HEAT EXCHANGER\nPLATE 1414\n(TO BACK PLATE 1304)','PUMP 1415']
    bw=76; gap=8
    for i,t in enumerate(items):
        x=x0+i*(bw+gap); box(c,x,y2,bw,70,t,6.3)
        if i<len(items)-1: arrow(c,x+bw,y2+35,x+bw+gap,y2+35)
    # return
    c.setLineWidth(0.9); c.line(x0+5*(bw+gap)+bw/2,y2,x0+5*(bw+gap)+bw/2,y2-14); c.line(x0+5*(bw+gap)+bw/2,y2-14,x0+bw/2,y2-14); arrow(c,x0+bw/2,y2-14,x0+bw/2,y2)
    y3=y2-40
    heading(c,x0,y3,'FIG. A4C  POWER FEED INTO THE STACKED PROCESSOR UNIT')
    y4=y3-130
    box(c,x0+150,y4+30,200,70,'STACKED PROCESSOR UNIT 1310\nEQUAL-LENGTH POWER GRID 1407',7)
    box(c,x0+150,y4-10,200,30,'BASE CONVERTER ZONE 1405',7)
    box(c,x0+10,y4+40,110,45,'MOUNT PADS 7760\nSIDE POWER\nENTRIES',6.5)
    box(c,x0+380,y4+40,110,45,'MOUNT PADS 7760\nSIDE POWER\nENTRIES',6.5)
    arrow(c,x0+120,y4+62,x0+150,y4+62); arrow(c,x0+380,y4+62,x0+350,y4+62); arrow(c,x0+250,y4+20,x0+250,y4+30)
    box(c,x0+10,y4-10,110,34,'FOUR-SIDE FEED\nRING 7761',6.5)
    box(c,x0+380,y4-10,110,34,'POWER MODULES\n7763',6.5)
    lab(c,x0+250,y4+112,'HIGHER-VOLTAGE INPUT 7762 FROM POWER SUPPLY AND CONVERTER SET 1316',6.5,center=True)

# ---------------- sheet 17: sealed modules, medium ----------------
def s17(c,sheet):
    frame(c,'FIG. A5',sheet)
    subtitle(c,'SEALED MODULES IN THE MEDIUM, OPTICAL EDGE BLOCK, SPARE UNITS AND HOLD LAYERS')
    x0=L+6; x1=W-R-6
    top=H-T-44
    heading(c,x0,top,'FIG. A5A  SEALED MODULE 1373 IN THE MEDIUM 1372')
    yb=top-150
    c.setLineWidth(1.4); c.rect(x0,yb,230,135)
    lab(c,x0+6,yb+123,'CONTAINER 1371',7,True)
    
    c.setDash(3,2); c.rect(x0+4,yb+4,222,127); c.setDash()
    lab(c,x0+120,yb+123,'TRACE 1486',6.3)
    # module
    c.setLineWidth(1); c.rect(x0+60,yb+30,110,70)
    c.circle(x0+115,yb+75,18)
    lab(c,x0+115,yb+72,'1401',7,center=True)
    c.rect(x0+85,yb+36,60,16); lab(c,x0+115,yb+40,'1404',6.5,center=True)
    lab(c,x0+70,yb+58,'1403',6.5)
    lab(c,x0+115,yb+18,'WRAP 1402',6,center=True)
    lab(c,x0+40,yb+8,'MEDIUM 1372; GEL HOST 1531',6)
    lx=x0+250
    lines=['1373 SEALED MODULE','1400 SEALED BODY OR POTTED CORE MODULE','1401 DOMED CAP','1402 FLEXIBLE WRAP','1403 PROCESSOR CORE CHIPLET','1404 BASE OF THE CHIPLET','1531 GEL HOST OR POTTING','1374 HEAT-REUSE AND COOLING LOOP','1477 LEAK SENSOR','1478 PRESSURE RELIEF']
    for i,t in enumerate(lines): lab(c,lx,top-20-i*12,t,6.8)
    # loop box
    box(c,x0,yb-60,230,40,'HEAT-REUSE AND COOLING LOOP 1374\n(PUMP, COOLER, HEAT CONSUMER)\nLEAK SENSOR 1477, PRESSURE RELIEF 1478',6.3)
    arrow(c,x0+115,yb,x0+115,yb-20)
    y=yb-90
    heading(c,x0,y,'FIG. A5B  OPTICAL EDGE BLOCK 1417')
    y2=y-80
    seq=[('INPUT','1417'),('PRISM','1418'),('REVERSE\nPRISM','1419'),('PIN\nPHOTODIODE','1420'),('MONITOR PIN\nDIODES','1421'),('REGISTERED-\nLIGHT OUTPUT','1432')]
    bw=72
    for i,(t,n) in enumerate(seq):
        x=x0+i*(bw+10); box(c,x,y2,bw,44,t+'\n'+n,6.5)
        if i<len(seq)-1: arrow(c,x+bw,y2+22,x+bw+10,y2+22)
    y=y2-26
    heading(c,x0,y,'FIG. A5C  SUB-STACKS, SPARE UNITS, HOLD LAYERS AND EVENT RECORDER')
    y3=y-120
    box(c,x0,y3,150,100,'PRE-TESTED\nSUB-STACKS 1424\nLIGHTLY GELLED\nWATER BODY 1422',6.5)
    box(c,x0+170,y3,150,100,'SPARE UNIT 1425\nCONTROLLER OF THE\nSPARE UNITS 1426\nMAP-OUT AND REROUTE 1427\nBURST CONTROLLER 1423',6.5)
    box(c,x0+340,y3,150,100,'ALTERMAGNETIC HOLD\nLAYER 1428\nHYBRID HOLD LAYER 1429\nALTERMAGNETIC\nSENSORS 1431\nEVENT RECORDER 1430\nLEDGER 1481',6.5)
    arrow(c,x0+150,y3+50,x0+170,y3+50); arrow(c,x0+320,y3+50,x0+340,y3+50)

# ---------------- sheet 18: rooms and medium handling ----------------
def s18(c,sheet):
    frame(c,'FIG. A6',sheet)
    subtitle(c,'ROOM STRUCTURE, LIGHT AND MEDIUM HANDLING OF THE MEDIUM ALL-IN-ONE')
    x0=L+6
    top=H-T-44
    heading(c,x0,top,'FIG. A6A  ROOM STRUCTURE 1315 WITH ROOMS')
    yb=top-170
    c.setLineWidth(1.4); c.rect(x0,yb,300,155)
    for i in range(3):
        for j in range(2):
            x=x0+15+i*95; y=yb+15+j*70
            c.setLineWidth(0.9); c.rect(x,y,80,55)
            c.circle(x+40,y+27,8)
    lab(c,x0+6,yb+143,'ROOM STRUCTURE 1315',6.5,True)
    lx=x0+315
    lines=['1435 CLEAR WALL PORTION','1436 OPAQUE WALL PORTION','1437 LIGHT REFLECTOR','1438 CHANNEL OF A ROOM','1439 CATCH ELEMENTS','1440 ROOM SETUP','1441 ROOM STRUCTURE AT THE EDGE BLOCK','1433 SLIDE DIRECTION','1434 SPIN DIRECTION','1450 LIGHT EMITTERS','1451 CENTRAL LIGHT SOURCE']
    for i,t in enumerate(lines): lab(c,lx,top-18-i*12,t,6.8)
    # direction arrows
    arrow(c,x0+20,yb-12,x0+80,yb-12); lab(c,x0+86,yb-15,'SLIDE DIRECTION 1433',6.3)
    c.setLineWidth(0.9); p=c.beginPath(); p.arc(x0+220,yb-22,x0+250,yb-2,20,300); c.drawPath(p)
    lab(c,x0+256,yb-15,'SPIN DIRECTION 1434',6.3)
    y=yb-40
    heading(c,x0,y,'FIG. A6B  LIGHT, SPIN AND FLOW PARTS')
    y2=y-90
    items=['LIGHT EMITTERS 1450\nCENTRAL LIGHT\nSOURCE 1451','SPIN DRIVE 1452\nINNER ROTOR 1453\nCOUNTER-ROTATING\nRINGS 1454','BAFFLES 1455\nHEATER OR SHEAR\nELEMENT 1456','SOFT CORE 1457\nHARDENED SKIN 1458','PORTS 1459\nINLET PORT 1460\nOUTLET PORT 1461','PUMP 1462\nCOOLER 1463\nHEAT CONSUMER 1464']
    bw=76; gap=8
    for i,t in enumerate(items):
        box(c,x0+i*(bw+gap),y2,bw,70,t,6.2)
    y=y2-26
    heading(c,x0,y,'FIG. A6C  CONTAINERS, CARRIERS AND HOUSING')
    y3=y-100
    items=['VERTICAL HEAT\nCHANNELS 1465','FLAT CONTAINER 1466','SIZING STACK 1467\nPERFORATED\nLAYERS 1468','LIGHT-WEIGHT\nCARRIER 1469\n(STAGE M2b 1385)','TRAP 1471','NESTED CUP-\nSTACKING HOUSING\nMODULES 1472']
    for i,t in enumerate(items):
        box(c,x0+i*(bw+gap),y3,bw,75,t,6.2)
    lab(c,x0,y3-18,'STAGE D1 1470: DIODE-NETWORK GEL MEDIUM.   FOLLOWER STAGE 1480: ENERGY-LOSS FOLLOWER AND RECAPTURE.',6.5)

# ---------------- sheet 19: layered stack ----------------
def s19(c,sheet):
    frame(c,'FIG. A7',sheet)
    subtitle(c,'LAYERED DISPLAY STACK OF THE ALL-IN-ONE DISPLAY UNIT (SECTION, NOT TO SCALE)')
    x0=L+6
    top=H-T-44
    heading(c,x0,top,'FIG. A7A  LAYER ORDER, FRONT TO BACK')
    layers=[('1500','FRONT VISUAL LAYER'),('1501','FRONT INSULATING LAYER'),('1502','FRONT COOLING LAYER WITH INVERTED VEIN NETWORK 1503'),('1504','THICK CORE LAYER'),('1551','THIN COMPONENT LAYER'),('1550','CENTER COOLING LAYER'),('1505','BACK COOLING LAYER WITH NORMAL VEIN NETWORK 1506'),('1507','BACK PLATE OF THE LAYERED STACK'),('1509','BACK INSULATING LAYER'),('1508','BACK VISUAL LAYER')]
    sx=x0+30; sw=210; rh=26; yy=top-16
    for i,(n,t) in enumerate(layers):
        y=yy-(i+1)*rh
        c.setLineWidth(1); c.rect(sx,y,sw,rh-3)
        if n in ('1502','1505','1550'):
            c.setLineWidth(0.5)
            for k in range(int(sx+10),int(sx+sw-10),16): c.line(k,y+4,k+8,y+rh-8)
        c.setFont('Helvetica-Bold',8); c.drawCentredString(sx+sw/2,y+7,n)
        leader(c,sx+sw,y+(rh-3)/2,sx+sw+20,y+(rh-3)/2)
        lab(c,sx+sw+24,y+6,t,7)
    # perimeter band
    c.setLineWidth(1.6); c.rect(sx-16,yy-len(layers)*rh-4,sw+32,len(layers)*rh+8)
    yb0=yy-len(layers)*rh
    lab(c,sx-16,yb0-16,'PERIMETER BAND 1552 (OUTER FRAME) WITH EDGE CHANNELS 1554; OUTER COOLING LAYER 1553',6.8)
    leader(c,sx-16,yb0-4,sx-16,yb0-10)
    y=yy-len(layers)*rh-46
    heading(c,x0,y,'FIG. A7B  INSULATING LAYER OPTIONS AND VEIN NETWORK PATTERNS')
    y2=y-90
    opts=[('VACUUM OR LOW-\nPRESSURE DOUBLE\nGLASS 1520'),('CLEAR SILICA\nAEROGEL 1521'),('LOW-e OR INFRARED-\nREFLECTING\nCOATING 1522'),('OPAQUE METAL\nFOIL 1523'),('WINDOW IN THE\nINSULATING\nLAYER 1524'),('CLEAR COOLING\nLAYER 1540')]
    bw=76; gap=7
    for i,t in enumerate(opts): box(c,x0+i*(bw+gap),y2,bw,62,t,6.2)
    y=y2-24
    heading(c,x0,y,'FIG. A7C  CHANNEL PATTERNS OF THE COOLING LAYERS')
    y3=y-80
    pats=['EQUAL-PATH VEIN TREE 1510','HEXAGONAL-SECTION CHANNELS 1511','HONEYCOMB NETWORK 1512','STRAIGHT PARALLEL CHANNELS 1513']
    bw=118
    for i,t in enumerate(pats):
        x=x0+i*(bw+8); c.setLineWidth(1); c.rect(x,y3,bw,58)
        c.setLineWidth(0.6)
        if i==0:
            c.line(x+10,y3+29,x+50,y3+29)
            for k in range(4): c.line(x+50,y3+29,x+100,y3+10+k*12)
        elif i==1:
            for k in range(5):
                cxp=x+18+k*20
                p=c.beginPath()
                for j in range(6):
                    a=math.pi/3*j; px_,py_=cxp+7*math.cos(a),y3+29+7*math.sin(a)
                    (p.moveTo if j==0 else p.lineTo)(px_,py_)
                p.close(); c.drawPath(p)
        elif i==2:
            for r_ in range(2):
                for k in range(4):
                    cxp=x+18+k*24+(12 if r_ else 0); cyp=y3+18+r_*20
                    p=c.beginPath()
                    for j in range(6):
                        a=math.pi/3*j+math.pi/6; px_,py_=cxp+9*math.cos(a),cyp+9*math.sin(a)
                        (p.moveTo if j==0 else p.lineTo)(px_,py_)
                    p.close(); c.drawPath(p)
        else:
            for k in range(5): c.line(x+10,y3+10+k*9,x+bw-10,y3+10+k*9)
        lab(c,x+bw/2,y3-10,t,6,center=True)

# ---------------- sheet 20: stand, ports, power ----------------
def s20(c,sheet):
    frame(c,'FIG. A8',sheet)
    subtitle(c,'STAND AND MOUNTS, PORT BLOCK, AND POWER INLETS OF THE DISPLAY UNIT')
    x0=L+6
    top=H-T-44
    heading(c,x0,top,'FIG. A8A  STAND OF STRIPS 4000 (SIDE VIEW)')
    yb=top-150
    # screen
    c.setLineWidth(1.4); c.rect(x0+150,yb+40,14,105)
    lab(c,x0+170,yb+130,'DISPLAY UNIT 1300',6.5)
    # strips
    c.setLineWidth(1)
    p=c.beginPath(); p.moveTo(x0+157,yb+45); p.curveTo(x0+120,yb+10,x0+60,yb+8,x0+20,yb+6); c.drawPath(p)
    p=c.beginPath(); p.moveTo(x0+157,yb+50); p.curveTo(x0+230,yb+12,x0+290,yb+8,x0+330,yb+6); c.drawPath(p)
    c.line(x0+10,yb+4,x0+340,yb+4)
    lab(c,x0+10,yb-10,'STRIPS 4001, LAMINATE 4003, STAGGERED STRIPS 4004',6.3)
    lab(c,x0+290,yb+12,'FOOT 4002',6.3)
    lx=x0+345
    lines=['4005 FRAME-WRAP RAIL','4006 STRIP CONNECTION','4007 HINGES','4008 BASE','4009 CEILING MOUNT','4010 SWIVEL BASE','4011 POLE BASE','4015 THERMAL BREAK','4016 VENTING']
    for i,t in enumerate(lines): lab(c,lx,top-16-i*12,t,6.6)
    y=yb-20
    y=yb-34
    heading(c,x0,y,'FIG. A8B  STAND OPTIONS AND STAND PARTS')
    y2=y-120
    items=['MIRRORED DOUBLE-\nCONCAVE VERSION 4012\nCOMMON CORE 4013','EXTERNAL DC\nCONVERTER 4014\nWEDGE REGION 4018\nWEDGE BALLAST 4020','FINNED HEAT\nEXCHANGER 4019\nCOVER 4021','SWITCHABLE DIFFUSER\nLAYER 4022\nDIFFUSER 4030\nMOVING DIFFUSER 4029','SHORT-THROW\nPROJECTORS 4023\nCONTROLLER 4024\nPRESENCE SENSOR 4025','BACKPLATE 4032\nOPAQUE REAR\nBACKPLATE 4033\nCOOLING FINS 4034']
    bw=76; gap=8
    for i,t in enumerate(items): box(c,x0+i*(bw+gap),y2,bw,95,t,6.1)
    lab(c,x0,y2-14,'ARC ENDS 4026; ADJUSTABLE CURVE 4031; POTTING COMPOUND 4027 AND TAMPER DETECTOR 4028 OF THE STAND.',6.5)
    y=y2-38
    heading(c,x0,y,'FIG. A8C  PORT BLOCK 1801')
    y3=y-70
    items=['DIGITAL AUDIO-\nVIDEO INPUT 1802','SERIAL-BUS\nPORT 1803','HEADPHONE\nJACK 1804','STEREO\nSPEAKERS 1805','SPEAKER\nGRILLES 1806','VOLUME\nCONTROL 1807']
    for i,t in enumerate(items): box(c,x0+i*(bw+gap),y3,bw,48,t,6.3)
    y=y3-26
    heading(c,x0,y,'FIG. A8D  DIRECT-CURRENT INLETS OF THE TWO-SIDED DISPLAY UNIT')
    y4=y-70
    box(c,x0,y4,120,46,'OUTSIDE\nCONVERTER 1600')
    box(c,x0+150,y4+0,110,46,'FIRST DC INLET\n1601A (FIRST FACE)')
    box(c,x0+290,y4,110,46,'SECOND DC INLET\n1601B (SECOND FACE)')
    box(c,x0+425,y4,70,46,'ENERGY\nDOOR 1602')
    arrow(c,x0+120,y4+23,x0+150,y4+23); arrow(c,x0+260,y4+23,x0+290,y4+23); arrow(c,x0+400,y4+23,x0+425,y4+23)
    lab(c,x0,y4-14,'DIRECT-CURRENT INLET OF THE DISPLAY UNIT 1601: ONE INLET, OR 1601A AND 1601B ON THE TWO FACES.',6.5)

# ---------------- sheet 21: links and drone ----------------
def s21(c,sheet):
    frame(c,'FIG. A9',sheet)
    subtitle(c,'SATELLITE PEER LINK, GROUND DEVICE MESH AND OPTIONAL DRONE RELAY')
    x0=L+6
    top=H-T-44
    heading(c,x0,top,'FIG. A9A  LINKS')
    yb=top-130
    box(c,x0,yb+70,150,45,'LOW-EARTH-ORBIT\nSATELLITE LINK 5500\nOPTICAL LINKS 5511')
    box(c,x0+175,yb+70,150,45,'SATELLITE LINK\nINTERFACE 5501')
    box(c,x0+350,yb+70,140,45,'DEVICE WITH A CLEAR\nVIEW OF THE SKY 5514')
    arrow(c,x0+150,yb+92,x0+175,yb+92); arrow(c,x0+325,yb+92,x0+350,yb+92)
    box(c,x0,yb,150,45,'DIRECT PEER\nSESSION 5502\nRENDEZVOUS SERVICE 5503')
    box(c,x0+175,yb,150,45,'PATH PROBE 5504\nPATH SELECTOR 5505')
    box(c,x0+350,yb,140,45,'GATEWAY DEVICE 5513\nGROUND MESH 5512')
    arrow(c,x0+250,yb+70,x0+250,yb+45)
    y=yb-26
    heading(c,x0,y,'FIG. A9B  GROUND MESH, MAPPING AND LINK MODULE PROTECTION')
    y2=y-100
    items=['LOCAL MESH\nRADIO 5506','COMBINER 5515','MESH\nAUTHENTICATOR 5516','MAPPING\nMODULE 5517','AGGREGATION\nSERVICE 5518','RANGING\nUNIT 5520']
    bw=76; gap=8
    for i,t in enumerate(items): box(c,x0+i*(bw+gap),y2+40,bw,44,t,6.3)
    box(c,x0,y2-20,490,42,'LINK MODULE: SECURE ELEMENT 5507, POTTING COMPOUND 5508, TAMPER TRACE 5509, STORED-ENERGY SOURCE 5510',6.5)
    y=y2-46
    heading(c,x0,y,'FIG. A9C  OPTIONAL SMALL DRONE RELAY 5521')
    y3=y-150
    # drone sketch
    cx=x0+110; cy=y3+80
    c.setLineWidth(1.2); c.rect(cx-30,cy-14,60,28)
    for dx,dy in ((-55,30),(55,30),(-55,-30),(55,-30)):
        c.line(cx+(dx/abs(dx))*25,cy+(dy/abs(dy))*10,cx+dx,cy+dy); c.ellipse(cx+dx-18,cy+dy-5,cx+dx+18,cy+dy+5)
    lab(c,cx,y3+10,'DRONE RELAY 5521',7,True,center=True)
    c.setLineWidth(0.8); c.setDash(3,2); c.line(cx,cy-14,cx,y3+30); c.setDash()
    c.rect(cx-40,y3+24,80,8); lab(c,cx+48,y3+24,'TETHER 5527',6.3)
    lx=x0+250
    lines=['5522 RELAY RADIO','5523 POSITIONING RECEIVER','5524 FLIGHT CONTROLLER','5525 BATTERY','5526 DOCKING PAD','5527 TETHER','5528 GROUND POWER STATION','5529 GROUND BEAM TRANSMITTER','5530 MULTI-DRONE UPPER MESH LAYER','5531 SENSITIVE CORE OF THE DRONE','5532 POTTING COMPOUND OF THE DRONE','5533 TAMPER TRACE OF THE DRONE','5534 STORED-ENERGY SOURCE OF THE DRONE']
    for i,t in enumerate(lines): lab(c,lx,y-18-i*11.5,t,6.8)

FIGS=[s13,s14,s15,s16,s17,s18,s19,s20,s21]
# ---------------- sheet 22: exploded companion screen and handheld ----------------
def stack(c,cx,top,items,w=190,step=50,h=18,ax=8):
    ys=[]
    y=top
    for t,n in items:
        slab(c,cx,y,w,h)
        c.setFont('Helvetica',6.2)
        lines=[]
        for part in t.split('\n'): lines+=wrap(part,w-30,6.2)
        for i,l in enumerate(lines): c.drawCentredString(cx+8,y-h/2-3+(len(lines)-1)*3.8-i*7.6,l)
        if n:
            leader(c,cx+w/2+16,y-9,cx+w/2+30,y-9); num(c,cx+w/2+33,y-12,n)
        ys.append(y); y-=step
    c.setDash(4,3); c.setLineWidth(0.7); c.line(cx+ax,ys[0]+12,cx+ax,ys[-1]-h-12); c.setDash()
    return ys
def s22(c,sheet):
    frame(c,'FIG. A10',sheet)
    subtitle(c,'EXPLODED ASSEMBLY OF THE COMPANION SCREEN 200 AND THE HANDHELD 202')
    top=H-T-70
    lab(c,W/2-150,top+22,'FIG. A10A  COMPANION SCREEN 200',8.5,True,center=True)
    lab(c,W/2+135,top+22,'FIG. A10B  HANDHELD 202',8.5,True,center=True)
    a=[('BACK COVER, SECURE CORE 7680\nPOTTING 7684, TRACE 7685','7680'),
       ('BATTERY 7670, BMS 7672\nSENSOR 7673, SWELL GAP 7674','7670'),
       ('MAIN BOARD 7660: SOC 7662, MEMORY 7663, POWER 7664, WIRELESS 7665','7660'),
       ('THREE-POSITION MODE SWITCH 7650, READER 7652','7650'),
       ('SMALL HYPERID BAY 7707','7707'),
       ('DISPLAY PANEL','200'),
       ('FRONT GLASS, BEZEL; HEAT-SINK STRIP 7640, PAD 7641, FINS 7642','7640')]
    b=[('BACK COVER, SECURE CORE 7681\nPOTTING 7684, TRACE 7685','7681'),
       ('BATTERY 7671, BMS 7672\nSENSOR 7673, SWELL GAP 7674','7671'),
       ('MAIN BOARD 7661: SOC 7662, MEMORY 7663, POWER 7664, WIRELESS 7665','7661'),
       ('THREE-POSITION MODE SWITCH 7651, READER 7652','7651'),
       ('SMALL HYPERID BAY 7707','7707'),
       ('DISPLAY PANEL; SIDE RAILS 246 FOR CONTROLLER HALVES','202'),
       ('FRONT GLASS, BEZEL; HEAT-SINK STRIP 7640, PAD 7641, FINS 7642','7640')]
    stack(c,W/2-175,top,a,w=200,step=78,h=26,ax=-100)
    stack(c,W/2+110,top,b,w=200,step=78,h=26,ax=-100)
    yb=top-6*78-40
    c.setFont('Helvetica',6.6)
    notes=['ASSEMBLY ORDER, EACH UNIT (TOP OF THE VIEW IS THE BACK COVER): 1 BACK COVER AND SECURE CORE 7680 OR 7681 (STEPS F6);',
           '2 BATTERY PACK 7670 OR 7671 WITH 7672, 7673 AND SWELL GAP 7674 (STEP F5); 3 MAIN BOARD 7660 OR 7661 (STEP F5);',
           '4 MODE SWITCH 7650 OR 7651 AND READER 7652 (STEP F4); 5 SMALL HYPERID BAY 7707; 6 DISPLAY PANEL;',
           '7 FRONT GLASS AND BEZEL, THEN BOND PERIMETER HEAT-SINK STRIP 7640 (STEP F3); 8 TEST EACH SWITCH POSITION AND DROP-TEST (STEP F7).',
           'EACH CONTROLLER (SECURE CORE 7682) AND THE DOCK CASE 80 (SECURE CORE 7683) GET THE SAME SECURE-CORE SET.']
    for i,t in enumerate(notes): c.drawCentredString(W/2,yb-i*10,t)

FIGS=FIGS+[s22]
if __name__=='__main__':
    out=sys.argv[1]; first=int(sys.argv[3]) if len(sys.argv)>3 else 13
    c=canvas.Canvas(out,pagesize=letter)
    for i,f in enumerate(FIGS):
        f(c,first+i); c.showPage()
    c.save(); print('ok',len(FIGS))
