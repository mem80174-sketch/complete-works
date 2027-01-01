
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import math
pdfmetrics.registerFont(TTFont('S','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
pdfmetrics.registerFont(TTFont('SB','/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'))
O='/workspace/legal/09-new-ideas/STANDALONE-CATCHUP-PARTS-ASSEMBLY-FIRMWARE-2026-12-12'
c=canvas.Canvas(O+'/STANDALONE-CATCHUP-DRAWINGS.pdf',pagesize=letter,initialFontName='S')
c.setTitle('Standalone provisional drawings FIG. 1 to FIG. 5'); c.setAuthor('the project'); c.setCreator(''); c.setProducer('')
c.setStrokeColorRGB(0,0,0); c.setFillColorRGB(0,0,0)
def page_start(n):
    c.setLineWidth(1); c.setFont('S',10); c.drawCentredString(306,700,'%d/5'%n)
def fig_label(n,y=90):
    c.setFont('SB',16); c.drawCentredString(306,y,'FIG. %d'%n)
def box(x,y,w,h,num,lines,fs=8.2,dash=False,lw=1.1):
    c.setLineWidth(lw)
    if dash: c.setDash(5,3)
    c.rect(x,y,w,h); c.setDash()
    tot=1+len(lines); lh=fs+2.2
    top=y+h/2+(tot*lh)/2-fs
    c.setFont('SB',fs+0.8); c.drawCentredString(x+w/2,top,num)
    c.setFont('S',fs)
    for i,l in enumerate(lines): c.drawCentredString(x+w/2,top-(i+1)*lh,l)
def arrow(x1,y1,x2,y2,lw=1.0,head=6):
    c.setLineWidth(lw); c.line(x1,y1,x2,y2)
    a=math.atan2(y2-y1,x2-x1)
    p=c.beginPath(); p.moveTo(x2,y2)
    p.lineTo(x2-head*math.cos(a-0.4),y2-head*math.sin(a-0.4)); p.lineTo(x2-head*math.cos(a+0.4),y2-head*math.sin(a+0.4)); p.close()
    c.drawPath(p,fill=1,stroke=0)
def poly(pts,lw=1.0,arrowend=False):
    c.setLineWidth(lw)
    for i in range(len(pts)-2): c.line(pts[i][0],pts[i][1],pts[i+1][0],pts[i+1][1])
    if arrowend: arrow(pts[-2][0],pts[-2][1],pts[-1][0],pts[-1][1],lw)
    else: c.line(pts[-2][0],pts[-2][1],pts[-1][0],pts[-1][1])
def label(x,y,num,tx,ty,fs=10):
    c.setLineWidth(0.7); c.line(x,y,tx,ty)
    c.setFont('SB',fs); c.drawCentredString(x,y+(3 if ty<y else -fs),num) if False else None
def lead(num,lx,ly,px,py,align='c',fs=10):
    # numeral text at (lx,ly) baseline, leader from text edge to point (px,py)
    c.setFont('SB',fs); w=pdfmetrics.stringWidth(num,'SB',fs)
    if align=='l':
        c.drawString(lx,ly,num); sy=ly+fs*0.35
        sx=(lx-2) if px<lx else (lx+w+2)
    elif align=='r': c.drawRightString(lx,ly,num); sx=lx-w-2; sy=ly+fs*0.35
    else: c.drawCentredString(lx,ly,num); sx=lx; sy=ly-2 if py<ly else ly+fs
    c.setLineWidth(0.7); c.line(sx,sy,px,py)
def ground(x,y):
    c.setLineWidth(1.1); c.line(x-12,y,x+12,y); c.line(x-8,y-4,x+8,y-4); c.line(x-4,y-8,x+4,y-8)

# ---------------- FIG 1
page_start(1)
c.setLineWidth(1.3); c.setDash(6,3); c.rect(92,150,408,530); c.setDash()
lead('100',520,690,500,675,'c')
L=110; R=300; Wb=150; H=44
box(L,615,Wb,H,'102',['IMMUTABLE BOOT ROM','(HARDWARE ROOT OF TRUST)'])
box(R,615,Wb,H,'104',['OTP KEY STORE','(KEY HASH + HARDWARE ID)'])
box(L,545,Wb,H,'106',['FIRST-STAGE','BOOTLOADER'])
box(R,510,Wb,H,'110',['SIGNATURE','VERIFICATION ENGINE'])
box(L,475,Wb,H,'108',['SIGNED RUNTIME','FIRMWARE IMAGE'])
box(L,405,Wb,H,'112',['PERIPHERAL','INITIALIZATION'])
box(R,405,Wb,H,'116',['MAIN PROCESSOR'])
box(L,335,Wb,H,'114',['ADMISSION GATE','(POST + CAL + RANGE)'])
box(R,335,Wb,H,'118',['INDEPENDENT HARDWARE','WATCHDOG TIMER'])
box(L,265,Wb,H,'128',['APPEND-ONLY','DIAGNOSTIC EVENT LOG'])
box(R,265,Wb,H,'122',['SIGNED CALIBRATION','RECORD STORE'])
box(L,180,Wb,H,'120',['MULTICHANNEL SENSOR','INPUT INTERFACE'])
box(R,195,Wb,H,'124',['HARDWARE SAFE-STATE','LOGIC'])
# vertical boot chain arrows
for y1,y2 in [(615,589),(545,519),(475,449),(405,379)]: arrow(L+75,y1,L+75,y2)
arrow(R,637,L+Wb,637)              # 104 -> 102 (key hash read)
arrow(L+Wb,567,R,540)             # 106 -> 110
arrow(R,525,L+Wb,497)             # 110 -> 108 verified
arrow(L+Wb,427,R,427)             # 112 -> 116
arrow(R+75,405,R+75,379)          # 116 -> 118 heartbeat
arrow(R,287,L+Wb,357)             # 122 -> 114 cal record
arrow(L+75,335,L+75,309)          # 114 -> 128 log
arrow(L+Wb,345,R,225)             # 114 -> 124 release
poly([(R+Wb,357),(R+Wb+18,357),(R+Wb+18,217),(R+Wb,217)],arrowend=True)  # 118 -> 124 watchdog trip
arrow(L+Wb,200,R,207)             # 120 -> 124 range trip
# outside connections
c.setFont('S',8.2)
arrow(L+75,118,L+75,180); c.drawCentredString(L+75,106,'FROM SENSORS')
box(R,155,Wb,30,'126',['OUTPUT DRIVER STAGE'],fs=7.6)
arrow(R+75,195,R+75,185)
arrow(R+75,155,R+75,118); c.drawCentredString(R+75,106,'TO ACTUATORS, VALVES, RELAYS, CONTACTORS')
fig_label(1,72)
c.showPage()

# ---------------- FIG 2
page_start(2)
# top: sensor path
box(76,590,80,52,'216',['SENSOR'])
c.setLineWidth(1); 
for yy in (622,610):
    c.line(156,yy,300,yy)
for xx in range(170,300,16): c.line(xx,622,xx+8,610); 
c.setDash(4,3); c.roundRect(166,598,124,36,8); c.setDash()
lead('212',228,660,228,634,'c')
# enclosure wall
c.setLineWidth(3); c.line(330,578,330,690); c.setLineWidth(1)
c.setFont('S',7.5); c.drawCentredString(330,694-0,'') 
c.setFont('S',7.5); c.drawString(336,680,'ENCLOSURE WALL')
# connector 220 straddling wall
c.setLineWidth(1.1); c.rect(300,596,60,40); c.rect(312,630,10,6,fill=1)  # key
c.line(300,616,360,616)
lead('220',300,566,312,596,'c')
for yy in (622,610): c.line(360,yy,392,yy)
box(392,588,118,56,'218',['DIFFERENTIAL','RECEIVER + FILTER'])
# shield termination 214 at module end -> star ground
c.setLineWidth(1); c.line(290,616,296,616)
poly([(290,598),(290,585),(372,585),(372,470),(306,446)])
c.circle(290,598,3,fill=1)
lead('214',250,572,290,592,'c')
# middle: star ground
c.circle(300,440,7,fill=1)
lead('200',260,462,295,445,'c')
box(76,470,124,40,'202',['CHASSIS / ENCLOSURE','GROUND'])
box(76,400,124,40,'208',['POWER RETURN BUS'])
box(410,455,124,40,'210',['SIGNAL GROUND','REFERENCE'])
c.setLineWidth(1.1)
c.line(200,490,294,444); c.line(200,420,294,437); c.line(410,475,306,444)
c.line(300,433,300,372); ground(300,372)
lead('204',262,378,299,382,'l')
# bleed path 206
box(410,375,124,40,'',['CHARGED PART','(DUCT, ROD, ENCLOSURE)'])
c.setLineWidth(1.1)
zz=[(410,395),(402,395),(398,403),(390,387),(382,403),(374,387),(366,403),(362,395),(354,395)]
for i in range(len(zz)-1): c.line(zz[i][0],zz[i][1],zz[i+1][0],zz[i+1][1])
c.line(354,395,300,395); c.circle(300,395,2.5,fill=1)
lead('206',382,420,382,405,'c')
# bottom: interlock loop
c.setFont('S',8); c.drawString(78,284,'+V')
c.setLineWidth(1.2)
c.line(96,288,150,288)
def nc(x):
    c.line(150+x-150,288,x,288)
    c.circle(x+2,288,2.2); c.circle(x+30,288,2.2)
    c.line(x+2,284,x+30,284)  # NC bar (closed)
nodes=[150,240,330]
prev=96
for xx in nodes:
    c.line(prev,288,xx,288); c.circle(xx+2,288,2.2); c.circle(xx+30,288,2.2); c.line(xx+2,283,xx+30,283); c.line(xx+2,286,xx+2,283); c.line(xx+30,286,xx+30,283); prev=xx+32
c.line(prev,288,420,288)
c.setFont('S',7.2)
c.drawCentredString(166,264,'WATCHDOG 118'); c.drawCentredString(166,255,'CONTACT')
c.drawCentredString(256,264,'E-STOP / ENCLOSURE'); c.drawCentredString(256,255,'INTERLOCK')
c.drawCentredString(346,264,'SAFE-STATE LOGIC'); c.drawCentredString(346,255,'124 CONTACT')
# coil 224
c.rect(420,272,40,32); c.line(420,272,460,304)
c.line(460,288,500,288); c.line(500,288,500,220); c.line(500,220,96,220)
c.setFont('S',8); c.drawString(78,216,'0V')
lead('222',210,312,210,289,'c')
lead('224',440,320,440,304,'c')
# contactor contacts feeding actuator power
c.setDash(3,2); c.line(440,272,440,200); c.setDash()
c.line(300,185,420,185); c.circle(422,185,2.2); c.circle(458,185,2.2); c.line(424,186,452,196); c.line(460,185,520,185)
c.setFont('S',7.2); c.drawString(300,172,'ACTUATOR / VALVE / RELAY POWER'); c.drawString(300,161,'(CONTACT OF 224 OPENS TO SAFE STATE)')
fig_label(2,96)
c.showPage()

# ---------------- FIG 3
page_start(3)
cx=270; bw=250; bh=34; x0=cx-bw/2
steps=[('300',['START: RECEIVE SUB-ASSEMBLIES; CHECK PART','NUMERALS AGAINST BILL OF MATERIALS']),
 ('302',['MECHANICAL ASSEMBLY: BASEPLATE, VIBRATION','MOUNTS, MODULES, ENCLOSURE (FIG. 5)']),
 ('304',['ELECTRICAL ASSEMBLY: HARNESS, KEYED LATCHED','CONNECTORS, STAR GROUND (FIG. 2)']),
 ('306',['CONTINUITY, INSULATION AND','GROUND-BOND CHECKS']),
 ('308',['LOAD SIGNED FIRMWARE IMAGE;','RECORD MODULE HARDWARE ID']),
 ('310',['FACTORY CALIBRATION AGAINST','REFERENCE STANDARD']),
 ('312',['SIGN AND STORE CALIBRATION RECORD','BOUND TO HARDWARE ID']),
 ('314',['POWER-UP BUILT-IN SELF-TEST (POST)'])]
ys=[]
y=640
for num,ls in steps:
    box(x0,y,bw,bh,num,ls,fs=7.6); ys.append(y); y-=56
for i in range(len(ys)-1): arrow(cx,ys[i],cx,ys[i+1]+bh)
# diamond 316
dy=ys[-1]-60; dh=46; dw=150
p=c.beginPath(); p.moveTo(cx,dy+dh); p.lineTo(cx+dw/2,dy+dh/2); p.lineTo(cx,dy); p.lineTo(cx-dw/2,dy+dh/2); p.close(); c.setLineWidth(1.1); c.drawPath(p,fill=0,stroke=1)
c.setFont('SB',8.4); c.drawCentredString(cx,dy+dh/2+3,'316'); c.setFont('S',7.6); c.drawCentredString(cx,dy+dh/2-7,'POST PASS?')
arrow(cx,ys[-1],cx,dy+dh)
# pass -> 320
y320=dy-70
box(x0,y320,bw,40,'320',['PASS: RELEASE TO SERVICE; SET SCHEDULED','FIELD RECALIBRATION INTERVAL'],fs=7.6)
arrow(cx,dy,cx,y320+40); c.setFont('S',8); c.drawString(cx+6,dy-16,'YES')
# fail -> 318
box(418,dy,116,dh,'318',['FAIL: SAFE STATE,','LOG, REWORK'],fs=7.4)
arrow(cx+dw/2,dy+dh/2,418,dy+dh/2); c.setFont('S',8); c.drawString(cx+dw/2+6,dy+dh/2+5,'NO')
poly([(476,dy+dh),(476,ys[2]+bh/2),(x0+bw,ys[2]+bh/2)],arrowend=True)
fig_label(3,76)
c.showPage()

# ---------------- FIG 4
page_start(4)
cols=[(76,'400','TIER 1','OFF-THE-SHELF','COMMERCIAL'),(240,'408','TIER 2','MODULAR','SERVICEABLE'),(404,'416','TIER 3','UPGRADED','INTEGRATED BLOCK')]
cw=132; top=640; bot=250
for x,num,a,b,d in cols:
    c.setLineWidth(1.2); c.setDash(6,3); c.rect(x,bot,cw,top-bot); c.setDash()
    c.setFont('SB',10); c.drawCentredString(x+cw/2,top-18,num)
    c.setFont('SB',8.5); c.drawCentredString(x+cw/2,top-32,a); c.setFont('S',8); c.drawCentredString(x+cw/2,top-43,b); c.drawCentredString(x+cw/2,top-53,d)
bx=lambda col: cols[col][0]+10
box(bx(0),500,cw-20,56,'402',['COMMERCIAL','CONTROLLER (PLC OR','MICROCONTROLLER)'],fs=7.4)
box(bx(0),410,cw-20,56,'404',['COMMERCIAL','SENSORS AND','ACTUATORS'],fs=7.4)
box(bx(0),320,cw-20,56,'406',['COMMERCIAL','ENCLOSURE AND','DIN RAIL'],fs=7.4)
box(bx(1),500,cw-20,56,'410',['STANDALONE CONTROL','AND FIRMWARE','MODULE (FIG. 1)'],fs=7.4)
box(bx(1),410,cw-20,56,'412',['KEYED LATCHED','HARNESS AND','CONNECTORS'],fs=7.4)
box(bx(1),300,cw-20,76,'414',['SWAPPABLE MODULES:','THERMAL, FLUIDIC,','POWER, MECHANICAL,','OPTICAL, SENSOR /','COMPUTE'],fs=7.4)
box(bx(2),380,cw-20,120,'418',['INTEGRATED BLOCK','WITH EMBEDDED','CONTROL MODULE;','MOLDED, PRINTED','OR MACHINED','HOUSING'],fs=7.4)
arrow(208,445,240,445,head=6); arrow(372,445,404,445,head=6)
box(76,150,460,52,'420',['COMMON INTERFACE DEFINITION PERSISTING ACROSS ALL TIERS: MOUNTING PATTERN,','CONNECTOR KEYING AND PINOUT, SIGNED FIRMWARE AND CALIBRATION RECORD FORMAT'],fs=7.6)
c.setDash(3,3)
for x,*_ in cols: c.line(x+cw/2,bot,x+cw/2,202)
c.setDash()
fig_label(4,100)
c.showPage()

# ---------------- FIG 5
page_start(5)
c.saveState(); c.translate(0,110)
c.setLineWidth(1.2)
# host structure 520 with hatch
c.rect(140,160,320,50)
c.saveState(); p=c.beginPath(); p.rect(140,160,320,50); c.clipPath(p,stroke=0,fill=0)
c.setLineWidth(0.6)
for k in range(-60,380,14): c.line(140+k,160,190+k,210)
c.restoreState()
# mounts 510
for mx in (150,380):
    c.roundRect(mx,210,32,40,8)
    for yy in (220,230,240): c.line(mx+4,yy,mx+28,yy)
# fasteners 512
for mx in (166,396):
    c.setLineWidth(1.6); c.line(mx,200,mx,282); c.rect(mx-7,275,14,7,fill=0); c.setLineWidth(1.2)
# baseplate 508
c.rect(130,250,300,25)
# spreader 506, TIM 504, module 502
c.rect(185,275,190,25); c.setLineWidth(0.8); c.rect(185,300,190,8)
for k in range(185,375,8): c.line(k,300,k+5,308)
c.setLineWidth(1.2); c.rect(185,308,190,50)
for bxk in (200,250,300,340): c.rect(bxk,358,22,12)
# enclosure 500
c.setLineWidth(2); c.line(134,275,134,470); c.line(426,275,426,470); c.line(134,470,426,470); c.setLineWidth(1.2)
# connector 514 and cable, clamp 516
c.rect(420,385,32,26); c.rect(438,408,8,5,fill=1)
c.line(452,398,540,398); c.line(452,394,540,394)
c.rect(478,388,12,16)
# internal harness from module to connector
c.setLineWidth(0.9); poly([(375,335),(400,335),(400,398),(420,398)]); c.setLineWidth(1.2)
# ground strap 518
c.setLineWidth(1.4); poly([(130,262),(110,262),(110,140)]); ground(110,140); c.setLineWidth(1.2)
# leaders left
lead('500',80,452,134,452,'l')
lead('502',80,338,185,338,'l')
lead('504',80,308,185,304,'l')
lead('506',80,284,185,287,'l')
lead('510',80,232,150,230,'l')
lead('518',80,186,110,188,'l')
# leaders right
lead('514',440,432,436,413,'c')
lead('516',490,432,484,404,'c')
lead('508',490,262,430,262,'l')
lead('512',490,240,396,240,'l')
lead('520',490,185,460,185,'l')
c.restoreState()
fig_label(5,150)
c.showPage()
c.save()
print('ok drawings')
