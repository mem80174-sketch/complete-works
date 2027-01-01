import fitz, math
W,H=612,792
doc=fitz.open()
BK=(0,0,0)
def new(sheet,total=9):
    p=doc.new_page(width=W,height=H)
    p.insert_text((W/2-12,40),f"{sheet}/{total}",fontsize=10,fontname='helv')
    return p
def T(p,x,y,s,sz=8,bold=False,center=False):
    if center: x-=fitz.get_text_length(s,fontsize=sz)/2
    p.insert_text((x,y),s,fontsize=sz,fontname='hebo' if bold else 'helv')
def num(p,x,y,n,tx,ty):
    """numeral at (x,y) with leader to (tx,ty)"""
    p.insert_text((x,y),str(n),fontsize=9,fontname='helv')
    cx=x+fitz.get_text_length(str(n),fontsize=9)/2
    p.draw_line((cx,y+3 if ty>y else y-9),(tx,ty),color=BK,width=0.5)
def rect(p,x0,y0,x1,y1,**k): p.draw_rect(fitz.Rect(x0,y0,x1,y1),color=BK,width=k.get('w',0.8),dashes=k.get('dashes'))
def line(p,a,b,w=0.8,dashes=None): p.draw_line(a,b,color=BK,width=w,dashes=dashes)
def circ(p,c,r,w=0.8): p.draw_circle(c,r,color=BK,width=w)
def arrow(p,a,b,w=0.8):
    line(p,a,b,w); ang=math.atan2(b[1]-a[1],b[0]-a[0]); L=6
    for s in (2.6,-2.6):
        line(p,b,(b[0]-L*math.cos(ang+s/6*1.2),b[1]-L*math.sin(ang+s/6*1.2)),w)
def radiator(p,x,y,w=34,h=26):
    rect(p,x,y,x+w,y+h)
    for i in range(1,6):
        line(p,(x+i*w/6,y+2),(x+i*w/6,y+h-2),0.4)
def valve(p,x,y,s=7):
    p.draw_polyline([(x-s,y-s),(x,y),(x-s,y+s)],color=BK,width=0.8,closePath=True)
    p.draw_polyline([(x+s,y-s),(x,y),(x+s,y+s)],color=BK,width=0.8,closePath=True)
def pump(p,x,y,r=12):
    circ(p, (x,y), r); p.draw_polyline([(x-6,y-7),(x+8,y),(x-6,y+7)],color=BK,width=0.8,closePath=True)
def fan(p,x,y,r=9):
    circ(p,(x,y),r)
    for a in range(0,360,120):
        t=math.radians(a); line(p,(x,y),(x+r*math.cos(t),y+r*math.sin(t)),0.5)
def hx(p,x0,y0,x1,y1):
    rect(p,x0,y0,x1,y1)
    for i in range(1,5): line(p,(x0+i*(x1-x0)/5,y0),(x0+i*(x1-x0)/5,y1),0.4)

# FIG 1 building section
p=new(1)
T(p,W/2,720,'FIG. 1',12,True,True)
T(p,W/2,736,'BUILDING SECTION: EXISTING RISERS AND RADIATORS, VAPOR PLANT AND EXISTING BOILER',8,False,True)
# building
line(p,(120,120),(120,600),1.2); line(p,(470,120),(470,600),1.2)
line(p,(100,120),(300,70),1.2); line(p,(300,70),(490,120),1.2)
for y in (250,380,510): line(p,(120,y),(470,y),1.0)
T(p,300,600-70,'',8)
# risers
for rx in (190,330):
    line(p,(rx,170),(rx,560),1.6)
# radiators on each floor
rads=[]
for y in (185,315,445):
    radiator(p,200,y); line(p,(190,y+13),(200,y+13))
    radiator(p,340,y); line(p,(330,y+13),(340,y+13))
# basement plant
line(p,(120,510),(470,510),1.0)
rect(p,150,530,215,575); circ(p,(182,552),12); fan(p,182,552,8)  # heat pump
rect(p,240,530,310,575); line(p,(250,545),(300,545),0.5)  # vapor generator vessel with water line
for i in range(3): line(p,(255+i*18,556),(255+i*18,570),0.5)
line(p,(215,552),(240,552),1.0)
rect(p,370,525,440,575); 
for i in range(4): line(p,(380+i*15,535),(380+i*15,560),0.5)
line(p,(340,552),(370,552),1.2)
# header
line(p,(250,520),(350,520),2.2); line(p,(275,530),(275,520)); line(p,(190,560),(190,520)); line(p,(330,560),(330,520))
# roof? 
num(p,60,200,1400,190,210)
num(p,500,200,1402,374,198)
num(p,60,560,1404,150,552)
num(p,60,525,1408,262,535)
num(p,500,515,1410,350,520)
num(p,500,560,1442,440,550)
T(p,130,590,'BASEMENT',7)

# FIG 2 vapor plant schematic
p=new(2)
T(p,W/2,720,'FIG. 2',12,True,True)
T(p,W/2,736,'VAPOR PLANT SCHEMATIC: HEAT PUMP, HOT LOOP, GENERATOR, HEADER, VACUUM PUMP, CONDENSATE',8,False,True)
rect(p,80,300,170,380); fan(p,125,330,14); T(p,125,372,'HEAT PUMP',7,False,True)
# hot loop
line(p,(170,320),(260,320),1.2); arrow(p,(200,320),(225,320))
line(p,(260,360),(170,360),1.2); arrow(p,(230,360),(205,360))
pump(p,215,360,8)
# generator vessel
p.draw_rect(fitz.Rect(260,270,360,410),color=BK,width=1.0,radius=0.2)
for y in range(360,400,6): 
    pts=[(270+i*4,y+ (3 if i%2 else -3)) for i in range(20)]; p.draw_polyline(pts,color=BK,width=0.5)
line(p,(265,350),(355,350),0.5,dashes='[2 2] 0')
T(p,310,300,'VAPOR',7,False,True)
# header
line(p,(310,270),(310,220),1.2); arrow(p,(310,255),(310,235))
line(p,(200,220),(500,220),2.4)
for rx in (380,450):
    line(p,(rx,220),(rx,150),1.6); arrow(p,(rx,200),(rx,170))
# vacuum pump
line(p,(470,220),(470,300)); pump(p,470,315,14)
# condensate return
for rx in (380,450): line(p,(rx+8,150),(rx+8,470),0.8,dashes='[4 2] 0')
line(p,(388,470),(458,470),0.8,dashes='[4 2] 0')
hx(p,300,450,360,490)
line(p,(388,470),(360,470),0.8,dashes='[4 2] 0')
rect(p,200,445,260,495); line(p,(205,480),(255,480),0.5)
pump(p,230,495,7)
line(p,(300,470),(260,470),0.8,dashes='[4 2] 0')
line(p,(230,445),(230,410),0.8); line(p,(230,410),(262,410),0.8)
num(p,60,290,1404,90,310)
num(p,215,290,1406,215,320)
num(p,380,400,1408,360,395)
num(p,200,190,1410,240,220)
num(p,520,320,1412,484,315)
num(p,380,520,1420,330,490)
num(p,150,480,1422,200,475)

# FIG 3 riser interface
p=new(3)
T(p,W/2,720,'FIG. 3',12,True,True)
T(p,W/2,736,'RISER INTERFACE: ISOLATION VALVE, SWING CONNECTION, FEED INTERLOCK, ZONE PRESSURE SENSOR',8,False,True)
line(p,(300,150),(300,560),2.2)
# isolation valve
valve(p,300,220,12)
# swing connection: two branches
line(p,(300,330),(180,330),1.4); line(p,(300,400),(420,400),1.4)
valve(p,240,330,10); valve(p,360,400,10)
T(p,180,320,'FROM EXISTING',7,False,True); T(p,180,345,'STEAM MAIN',7,False,True)
T(p,430,395,'FROM VAPOR',7,False,True); T(p,430,408,'HEADER 1410',7,False,True)
# interlock linkage between the two valves
line(p,(240,318),(240,290),0.8); line(p,(360,388),(360,290),0.8)
line(p,(240,290),(360,290),1.2)
circ(p,(300,290),5)
T(p,300,280,'INTERLOCK LINKAGE',6,False,True)
# sensor
line(p,(300,470),(350,470)); circ(p,(362,470),12); T(p,362,474,'P',8,False,True)
num(p,330,160,1400,300,170)
num(p,180,230,1428,290,220)
num(p,120,380,1424,240,338)
num(p,420,280,1426,330,290)
num(p,420,480,1414,372,472)
T(p,300,575,'RISER FOOT',7,False,True)
arrow(p,(300,540),(300,500))

# FIG 4 control layer
p=new(4)
T(p,W/2,720,'FIG. 4',12,True,True)
T(p,W/2,736,'CONTROL LAYER: CONTROLLER, SETPOINT TABLE, LEAK-UP GATE, DISPATCH, INPUTS, TEST RECORD',8,False,True)
rect(p,190,170,430,560,w=1.4)
T(p,310,195,'VAPOR-PRESSURE CONTROLLER 1416',8,True,True)
rect(p,220,220,400,320)  # table
for i in range(1,5): line(p,(220,220+i*20),(400,220+i*20),0.4)
line(p,(310,220),(310,320),0.4)
T(p,265,216,'OUTDOOR C',6,False,True); T(p,355,216,'ZONE kPa',6,False,True)
for i,(a,b) in enumerate([('-7','20'),('0','27'),('7','38'),('13','55')]):
    T(p,265,235+i*20,a,7,False,True); T(p,355,235+i*20,b,7,False,True)
rect(p,220,345,300,395); T(p,260,373,'LEAK-UP',7,False,True); T(p,260,383,'GATE',7,False,True)
rect(p,320,345,400,395); T(p,360,373,'DISPATCH',7,False,True); T(p,360,383,'MODULE',7,False,True)
rect(p,220,420,400,470); T(p,310,448,'PILOT-RISER TEST RECORD',7,False,True)
rect(p,220,495,400,540); T(p,310,520,'PRICE AND WEATHER INPUT',7,False,True)
# inputs/outputs
arrow(p,(80,300),(190,300)); T(p,80,290,'ZONE PRESSURE',6); T(p,80,315,'SENSOR 1414',6)
arrow(p,(80,520),(190,520)); T(p,80,540,'OUTDOOR TEMP',6)
arrow(p,(430,370),(540,370)); T(p,470,360,'TO VAPOR',6); T(p,470,385,'GENERATOR 1408',6)
num(p,120,180,1416,190,185)
num(p,460,250,1418,400,260)
num(p,150,370,1430,220,370)
num(p,460,520,1452,400,450)
num(p,460,380,1440,400,370)
num(p,460,540,1444,400,520)

# FIG 5 apartment detail
p=new(5)
T(p,W/2,720,'FIG. 5',12,True,True)
T(p,W/2,736,'APARTMENT DETAIL: RADIATOR WITH VACUUM CHECK VENT, METERING VALVE, BOOSTER FAN COIL, THERMOSTAT',8,False,True)
line(p,(150,180),(150,600),1.8)
line(p,(150,520),(230,520),1.2)
valve(p,200,520,9)
radiator(p,230,330,150,190)
line(p,(230,520),(230,520))
# check vent on top
line(p,(360,330),(360,300)); rect(p,350,280,370,300); p.draw_polyline([(353,297),(367,297),(360,284)],color=BK,width=0.6,closePath=True)
# booster fan coil beside
rect(p,400,380,470,470); fan(p,435,425,22)
# thermostat on wall
rect(p,470,220,510,260); circ(p,(490,240),10)
line(p,(470,240),(440,240),0.5,dashes='[3 2] 0')
num(p,90,300,1400,150,300)
num(p,330,250,1432,362,290)
num(p,200,560,1434,200,530)
num(p,435,520,1436,435,470)
num(p,520,200,1438,505,220)
num(p,300,560,1402,330,500)

# FIG 6 staging
p=new(6)
T(p,W/2,720,'FIG. 6',12,True,True)
T(p,W/2,736,'STAGING: THREE STAGES OF THE CONVERSION',8,False,True)
for k,(x0,title) in enumerate([(50,'STAGE 1: PILOT RISER'),(225,'STAGE 2: MORE RISERS'),(400,'STAGE 3: ALL RISERS')]):
    T(p,x0+80,110,title,8,True,True)
    rect(p,x0,130,x0+165,640,dashes='[3 3] 0')
    for j,rx in enumerate((x0+45,x0+115)):
        line(p,(rx,180),(rx,520),1.4)
        for y in (200,300,400):
            radiator(p,rx+5,y,26,20); line(p,(rx,y+10),(rx+5,y+10))
        converted = (k==0 and j==0) or (k==1 and j==0) or (k==2)
        valve(p,rx,490,7)
        line(p,(rx,497),(rx,525),0.8)
        if converted:
            line(p,(rx,525),(rx,580),1.4)
            T(p,rx,536,'ON VAPOR',4.5,False,True)
        else:
            line(p,(rx,525),(rx+14,525),0.8,dashes='[4 2] 0'); line(p,(rx+14,525),(rx+14,610),0.8,dashes='[4 2] 0')
            T(p,rx+2,536,'ON STEAM',4.5)
    # vapor header / steam main
    line(p,(x0+20,580),(x0+150,580),2.0)
    line(p,(x0+20,610),(x0+150,610),1.0,dashes='[4 2] 0')
    T(p,x0+85,573,'VAPOR HEADER 1410',5.5,False,True)
    T(p,x0+85,622,'STEAM MAIN (DASHED)',5.5,False,True)
    if k<2:
        rect(p,x0+120,625,x0+155,638)
# boiler
num(p,30,200,1400,95,190)
num(p,560,370,1424,545,490) if False else None
num(p,18,490,1424,92,490)
num(p,116,462,1426,161,488)
num(p,355,462,1428,344,488)
T(p,60,690,'SOLID RISER FOOT: ON VAPOR HEADER 1410. DASHED RISER FOOT: STILL ON STEAM MAIN FROM BOILER 1442.',7)
num(p,395,660,1442,375,634)
num(p,560,180,1402,515,210)

# FIG 7 setpoint graph
p=new(7)
T(p,W/2,720,'FIG. 7',12,True,True)
T(p,W/2,736,'SETPOINT TABLE GRAPH: VAPOR TEMPERATURE AGAINST OUTDOOR TEMPERATURE',8,False,True)
arrow(p,(110,600),(110,140)); arrow(p,(110,600),(520,600))
T(p,60,150,'VAPOR',7); T(p,60,160,'TEMP C',7)
T(p,300,640,'OUTDOOR TEMPERATURE C',8,False,True)
for i,v in enumerate([-18,-11,-4,4,13]):
    x=130+i*90; line(p,(x,600),(x,606)); T(p,x,620,str(v),7,False,True)
for i,v in enumerate([40,55,70,85,100]):
    y=580-i*100; line(p,(104,y),(110,y)); T(p,95,y+3,str(v),7)
# three curves best/middle/worst oversize
import numpy as np
xs=np.linspace(130,490,30)
for off,lab,dash,ly in [(0,'WORST OVERSIZE (91 C)',None,0),(18,'MIDDLE (77 C)','[5 2] 0',1),(36,'BEST OVERSIZE (68 C)','[2 2] 0',2)]:
    pts=[(x, 250+off + (x-130)*0.75) for x in xs]
    p.draw_polyline(pts,color=BK,width=1.0,**({'dashes':dash} if dash else {}))
    T(p,495,pts[-1][1]+3+ (0 if ly!=2 else 8),lab,6)
num(p,300,170,1418,300,300)
num(p,60,580,1416,110,560)

# FIG 8 DHW options
p=new(8)
T(p,W/2,720,'FIG. 8',12,True,True)
T(p,W/2,736,'DOMESTIC HOT WATER OPTIONS',8,False,True)
# tank cylinder
p.draw_rect(fitz.Rect(330,200,450,520),color=BK,width=1.0,radius=0.15)
T(p,390,370,'DHW TANK',8,False,True)
# heat pump water heater add-on
rect(p,120,200,230,290); fan(p,175,245,20)
line(p,(230,230),(330,230)); arrow(p,(280,230),(300,230))
line(p,(330,270),(230,270)); arrow(p,(280,270),(260,270))
# subcooler with preheat coil
hx(p,120,420,240,500)
pts=[(130+i*5,460+(8 if i%2 else -8)) for i in range(22)]; p.draw_polyline(pts,color=BK,width=0.7)
line(p,(240,440),(330,440),0.8); arrow(p,(290,440),(305,440))
line(p,(330,480),(240,480),0.8); arrow(p,(290,480),(275,480))
num(p,90,190,1446,120,210)
num(p,90,520,1448,140,490)
num(p,500,200,1450,450,220)
num(p,180,540,1420,180,500)

# FIG 9 assembly sequence
p=new(9)
T(p,W/2,740,'FIG. 9',12,True,True)
T(p,W/2,756,'ASSEMBLY SEQUENCE FLOW SHEET, TEN STEPS',8,False,True)
steps=[
('1','Survey risers and radiators; size plant; fill setpoint table','1400, 1402, 1418'),
('2','Install heat pump, hot loop, generator, header, vacuum pump, receiver; keep boiler','1404, 1406, 1408, 1410, 1412, 1422, 1442'),
('3','Fit condensate subcooler and domestic hot water options','1420, 1448, 1446, 1450'),
('4','Fit controller, setpoint table, price and weather input, dispatch module','1416, 1418, 1444, 1440'),
('5','Fit riser interface on the pilot riser','1428, 1424, 1426, 1414'),
('6','Fit vacuum check vents, metering valves, thermostats','1432, 1434, 1438'),
('7','Run leak-up test on pilot riser; store pilot-riser record','1430, 1416, 1408, 1452'),
('8','Move further risers onto the vapor header','1428, 1424, 1426, 1414, 1432, 1430, 1410, 1452'),
('9','Fit booster fan coil beside under-sized radiators','1436, 1402'),
('10','Keep existing boiler as backup or retire it','1416, 1418, 1442'),
]
y=70
for i,(n,s,parts) in enumerate(steps):
    rect(p,70,y,540,y+52)
    circ(p,(92,y+26),13); T(p,92,y+30,n,9,True,True)
    T(p,115,y+22,s,7.5)
    T(p,115,y+40,'parts: '+parts,7)
    if i<9: arrow(p,(305,y+52),(305,y+62))
    y+=64
doc.save('drawings/PN-6-64-209-228-STRUCTURE-DRAWINGS-REVIEW.pdf')
print('saved',doc.page_count)
