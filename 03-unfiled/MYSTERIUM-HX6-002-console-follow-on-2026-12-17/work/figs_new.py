
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import cm
import sys
W,H=letter
L,R,T,B=2.5*cm,1.5*cm,2.5*cm,1.0*cm
DOCKET='MYSTERIUM-HX6-002'
def frame(c,title,sheet,total):
    c.setFont('Helvetica-Bold',16); c.drawCentredString(W/2,H-T-6,title)
    c.setFont('Helvetica',8); c.drawString(L,B+4,'Docket '+DOCKET); c.drawRightString(W-R,B+4,'SHEET %d OF %d'%(sheet,total))
def box(c,x,y,w,h,label,fs=7,lw=1,dash=False):
    c.setLineWidth(lw)
    if dash: c.setDash(3,2)
    c.rect(x,y,w,h); c.setDash()
    c.setFont('Helvetica',fs)
    lines=label.split('\n'); 
    for i,l in enumerate(lines):
        c.drawCentredString(x+w/2,y+h/2+ (len(lines)/2-i-0.8)*(fs+1.5),l)
def arrow(c,x1,y1,x2,y2):
    c.setLineWidth(0.9); c.line(x1,y1,x2,y2)
    import math
    a=math.atan2(y2-y1,x2-x1); s=5
    p=c.beginPath(); p.moveTo(x2,y2); p.lineTo(x2-s*math.cos(a-0.4),y2-s*math.sin(a-0.4)); p.lineTo(x2-s*math.cos(a+0.4),y2-s*math.sin(a+0.4)); p.close(); c.drawPath(p,fill=1,stroke=0)
def label(c,x,y,t,fs=7,bold=False):
    c.setFont('Helvetica-Bold' if bold else 'Helvetica',fs); c.drawString(x,y,t)
def f1(c,sheet,total):
    frame(c,'FIG. F1',sheet,total)
    c.setFont('Helvetica',9); c.drawCentredString(W/2,H-T-20,'CONSOLE AND DOCK: DUAL DIRECT-CURRENT INLETS, ACTUATORS, HYPERID BAY')
    x0=L+10; top=H-T-40
    box(c,x0,top-250,W-L-R-20,240,'',lw=1.6); label(c,x0+6,top-22,'CONSOLE HOUSING 10',8,True)
    box(c,x0+10,top-120,80,40,'FIRST DC\nINLET 812'); box(c,W-R-110,top-120,80,40,'SECOND DC\nINLET 7600')
    box(c,x0+100,top-120,70,40,'PROTECTION\n7604'); box(c,W-R-200,top-120,70,40,'PROTECTION\n7604')
    cx=(W)/2-55; box(c,cx,top-125,110,50,'INLET-SHARING\nCONTROLLER 7602\n(IDEAL DIODE OR\nCURRENT SHARING)')
    arrow(c,x0+90,top-100,x0+100,top-100); arrow(c,x0+170,top-100,cx,top-100); arrow(c,W-R-110,top-100,W-R-130,top-100); arrow(c,W-R-200,top-100,cx+110,top-100)
    box(c,cx-20,top-200,150,45,'HOT-CORE BOARD 22\n(DC BUS)'); arrow(c,cx+55,top-125,cx+55,top-155)
    box(c,cx+160,top-215,150,60,'HYPERID BAY 7705\nBAY CONNECTOR 7706\n(POWER, COOLANT, OPTICAL)\nHYPERID MODULE 7700'); arrow(c,cx+130,top-178,cx+160,top-185)
    label(c,x0+12,top-60,'OUTSIDE CONVERTER (LEFT SIDE)',7); arrow(c,x0+50,top-66,x0+50,top-80)
    label(c,W-R-160,top-60,'OUTSIDE CONVERTER (RIGHT SIDE)',7); arrow(c,W-R-70,top-66,W-R-70,top-80)
    y2=top-270
    box(c,x0,y2-230,W-L-R-20,220,'',lw=1.2); label(c,x0+6,y2-22,'ACTUATOR SET 7620 (EACH WITH DRIVER 7631, POSITION SENSOR 7632, MANUAL OVERRIDE 7633)',8,True)
    items=['CARTRIDGE EJECT\n7621','VENT / LOUVER\n7622','KICKSTAND\n7623','STAND FEET\n7624','SCREEN SLIDE\n7625','FORCE FEEDBACK\n7626','HOLSTER LATCH\n7627','DOCK LID / TETHER\n7628','VALVES\n7629','LAYER SPACING\n7630']
    bw=(W-L-R-60)/5
    for i,t in enumerate(items):
        r_,k=divmod(i,5); bx=x0+10+k*(bw+8); by=y2-90-r_*70
        box(c,bx,by,bw,45,t)
    box(c,x0+10,y2-215,120,35,'DRIVER 7631'); box(c,x0+150,y2-215,120,35,'POSITION SENSOR 7632'); box(c,x0+290,y2-215,120,35,'MANUAL OVERRIDE 7633')
    y3=y2-250
    box(c,x0,y3-105,W-L-R-20,95,'',lw=1.2); label(c,x0+6,y3-22,'COMPANION DOCK CASE 80',8,True)
    box(c,x0+20,y3-90,110,45,'FIRST DC INLET\n7606A'); box(c,W-R-150,y3-90,110,45,'SECOND DC INLET\n7606B')
    box(c,(W)/2-60,y3-90,120,45,'INLET-SHARING\nCONTROLLER 7602'); arrow(c,x0+130,y3-68,W/2-60,y3-68); arrow(c,W-R-150,y3-68,W/2+60,y3-68)
def unit(c,x,y,w,h,name,mb,bat,sw,core):
    c.setLineWidth(4); c.rect(x,y,w,h); c.setLineWidth(1)
    label(c,x+6,y+h-14,name,8,True)
    label(c,x+w-140,y+h+4,'PERIMETER HEAT-SINK STRIP 7640',6.5)
    box(c,x+10,y+h-110,w*0.55,85,'MAIN BOARD %s\nSYSTEM-ON-CHIP 7662\nMEMORY 7663\nPOWER MGMT 7664\nWIRELESS 7665'%mb)
    box(c,x+20+w*0.55,y+h-70,w*0.38,45,'SWITCH %s\nREADER 7652\n7653 / 7654 / 7655'%sw)
    box(c,x+20+w*0.55,y+h-115,w*0.38,38,'SMALL HYPERID\nBAY 7707')
    box(c,x+10,y+12,w*0.45,70,'BATTERY PACK %s\nBMS 7672\nTEMP SENSOR 7673\nSWELL GAP 7674'%bat)
    box(c,x+20+w*0.45,y+12,w*0.48,70,'SECURE CORE %s\nPOTTING 7684, TRACE 7685\nDETECTOR 7686, KEY 7687\nCELL 7688, SEAL 7689\nLIGHT SENSOR 7690'%core,fs=6.5,dash=False)
def f2(c,sheet,total):
    frame(c,'FIG. F2',sheet,total)
    c.setFont('Helvetica',9); c.drawCentredString(W/2,H-T-20,'COMPANION SCREEN AND HANDHELD: BOARD, BATTERY, SWITCH, STRIP, TAMPER')
    x0=L+10; ww=W-L-R-20
    unit(c,x0,H-T-260,ww,200,'COMPANION SCREEN 200','7660','7670','7650','7680')
    unit(c,x0,H-T-500,ww,200,'HANDHELD 202','7661','7671','7651','7681')
    box(c,x0,H-T-560,ww*0.3,40,'THERMAL PAD 7641'); box(c,x0+ww*0.35,H-T-560,ww*0.3,40,'FINS 7642'); box(c,x0+ww*0.7,H-T-560,ww*0.3,40,'HEAT LINK 7643\n(SOC TO STRIP)')
    box(c,x0,H-T-630,ww*0.47,50,'EACH CONTROLLER (MORPH HALF 100\nOR TANK): SECURE CORE 7682')
    box(c,x0+ww*0.53,H-T-630,ww*0.47,50,'DOCK CASE 80:\nSECURE CORE 7683')
def f3(c,sheet,total):
    frame(c,'FIG. F3',sheet,total)
    c.setFont('Helvetica',9); c.drawCentredString(W/2,H-T-20,'MEDIA, FLOOD/EMPTY/SEAL, MOUNT PADS, EDGE OPTICS, GOLDEN-RATIO TIMING')
    x0=L+10; top=H-T-35
    # (a) hyperid container
    box(c,x0,top-150,200,120,'',lw=1.5); label(c,x0+4,top-44,'CONTAINER 7701 / 1371',7,True); label(c,x0+4,top-54,'COMPUTING MEDIUM 7702',6.5)
    import math
    for i in range(9):
        cx=x0+40+(i%3)*55; cy=top-72-(i//3)*20; c.circle(cx,cy,6)
    label(c,x0+120,top-142,'MODULES 7703',6.5); label(c,x0+4,top-142,'EMITTERS 7704',6.5)
    for k in range(4): c.rect(x0+4+k*14,top-128,8,5,fill=1)
    box(c,x0+215,top-150,W-R-x0-225,120,'MEDIUM OPTIONS (EACH SELECTABLE):\nDENSITY-MATCHED LIQUID 7720\nPASTE 7721\nGAS 7722 (WITH CHANNELS 1530)\nBALLAST 7723, DENSITY SENSOR 7724')
    # (b) port system
    y=top-170
    label(c,x0,y,'PORT SYSTEM 7740 (FLOOD / SEAL / EMPTY)',7.5,True)
    box(c,x0,y-70,58,40,'RESERVOIR\n7745'); box(c,x0+70,y-70,50,40,'PUMP\n7746'); box(c,x0+132,y-70,58,40,'FILL VALVE\n7741')
    box(c,x0+202,y-90,104,80,'UNIT 1371 / 7701\nLEVEL SENSOR 7744'); box(c,x0+229,y-25,50,18,'VENT 7743',fs=6)
    box(c,x0+318,y-70,62,40,'DRAIN VALVE\n7742'); box(c,x0+392,y-70,W-R-x0-402,40,'MANIFOLD 7747\nTILE CHANNELS 7748')
    arrow(c,x0+58,y-50,x0+70,y-50); arrow(c,x0+120,y-50,x0+132,y-50); arrow(c,x0+190,y-50,x0+202,y-50); arrow(c,x0+306,y-50,x0+318,y-50); arrow(c,x0+380,y-50,x0+392,y-50)
    # (c) mount pads
    y=top-290
    label(c,x0,y,'MOUNT PADS AND POWER FEED',7.5,True)
    box(c,x0+120,y-85,160,55,'STACKED PROCESSOR UNIT 1310\nBASE CONVERTER ZONE 1405\nEQUAL-LENGTH GRID 1407')
    for k in range(4): box(c,x0+125+k*40,y-102,30,12,'7760',fs=5.5)
    box(c,x0+60,y-75,55,30,'SIDE ENTRY\n1406',fs=6); box(c,x0+285,y-75,55,30,'SIDE ENTRY\n1406',fs=6)
    box(c,x0+350,y-80,W-R-x0-360,50,'FEED RING 7761\nHIGHER-V INPUT 7762\n1,000 A MODULES 7763')
    # (d) edge optics
    y=top-420
    label(c,x0,y,'EDGE OPTICS IN EDGE ZONE 9176',7.5,True)
    box(c,x0,y-60,60,30,'INPUT\n9170',fs=6.5); box(c,x0+80,y-60,60,30,'PRISM\n9171',fs=6.5); box(c,x0+160,y-60,70,30,'CATCH PTS\n9174',fs=6.5); box(c,x0+250,y-60,70,30,'REV. PRISM\n9172',fs=6.5); box(c,x0+340,y-60,60,30,'OUTPUT\n9173',fs=6.5); box(c,x0+420,y-60,W-R-x0-430,30,'MONITOR\nDIODES 9175',fs=6.5)
    for a in (60,140,230,320,400): arrow(c,x0+a,y-45,x0+a+20,y-45)
    c.setDash(3,2); c.rect(x0-4,y-66,W-R-x0-2,46); c.setDash()
    # (e) golden ratio
    y=top-510
    label(c,x0,y,'GOLDEN-RATIO BRANCH TIMING',7.5,True)
    box(c,x0,y-70,70,30,'SPLITTER\n1473',fs=6.5)
    box(c,x0+110,y-40,200,22,'LONG BRANCH 1474, DELAY 7780 = PHI x T',fs=6.5)
    box(c,x0+110,y-95,200,22,'SHORT BRANCH 1475, DELAY 7780 = T',fs=6.5)
    box(c,x0+350,y-70,80,30,'READOUT\n7781',fs=6.5)
    arrow(c,x0+70,y-55,x0+110,y-30); arrow(c,x0+70,y-55,x0+110,y-85); arrow(c,x0+310,y-30,x0+350,y-50); arrow(c,x0+310,y-85,x0+350,y-60)
if __name__=='__main__':
    out=sys.argv[1]; start=int(sys.argv[2]); total=int(sys.argv[3])
    c=canvas.Canvas(out,pagesize=letter)
    for i,f in enumerate((f1,f2,f3)): f(c,start+i,total); c.showPage()
    c.save()

