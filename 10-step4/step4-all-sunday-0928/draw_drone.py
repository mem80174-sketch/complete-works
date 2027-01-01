import fitz, math
doc=fitz.open(); p=doc.new_page(width=612,height=792); BK=(0,0,0)
def line(a,b,w=0.8,dashes=None): p.draw_line(a,b,color=BK,width=w,dashes=dashes)
def T(x,y,s,sz=8,bold=False,c=False):
    if c: x-=fitz.get_text_length(s,fontsize=sz)/2
    p.insert_text((x,y),s,fontsize=sz,fontname='hebo' if bold else 'helv')
def num(x,y,n,tx,ty):
    p.insert_text((x,y),str(n),fontsize=9,fontname='helv'); cx=x+fitz.get_text_length(str(n),fontsize=9)/2
    line((cx,y+3 if ty>y else y-9),(tx,ty),0.5)
def rect(a,b,c,d,w=0.8): p.draw_rect(fitz.Rect(a,b,c,d),color=BK,width=w)
def circ(c,r,w=0.8): p.draw_circle(c,r,color=BK,width=w)
def arrow(a,b,w=0.8):
    line(a,b,w); ang=math.atan2(b[1]-a[1],b[0]-a[0])
    for s in (0.4,-0.4): line(b,(b[0]-7*math.cos(ang+s),b[1]-7*math.sin(ang+s)),w)
p.insert_text((296,40),'1/1',fontsize=10,fontname='helv')
# sky
# satellite
rect(250,80,300,100); rect(200,82,245,98); rect(305,82,350,98)
for x in range(205,245,8): line((x,82),(x,98),0.3)
for x in range(310,350,8): line((x,82),(x,98),0.3)
T(360,95,'SATELLITE',7)
# home
p.draw_polyline([(120,640),(120,560),(200,510),(280,560),(280,640)],color=BK,width=1.0,closePath=True)
rect(185,600,215,640)
T(200,660,'HOME OR BUILDING',7,c=True)
# console and handheld
rect(300,600,350,630); T(325,620,'CONSOLE',6,c=True)
rect(365,605,385,632); T(375,645,'HANDHELD',6,c=True)
# drone body
cx,cy=300,300
rect(cx-36,cy-26,cx+36,cy+26,1.2)
for dx,dy in [(-95,-65),(95,-65),(-95,65),(95,65)]:
    line((cx+(28 if dx>0 else -28),cy+(20 if dy>0 else -20)),(cx+dx,cy+dy),1.2)
    p.draw_oval(fitz.Rect(cx+dx-26,cy+dy-7,cx+dx+26,cy+dy+7),color=BK,width=0.8)
    circ((cx+dx,cy+dy),3)
# components inside body as labeled blocks
rect(cx-31,cy-21,cx-3,cy-3,0.5); T(cx-17,cy-9,'RADIO',5,c=True)
rect(cx+3,cy-21,cx+31,cy-3,0.5); T(cx+17,cy-9,'POS.',5,c=True)
rect(cx-31,cy+3,cx-3,cy+21,0.5); T(cx-17,cy+15,'FLIGHT',5,c=True)
rect(cx+3,cy+3,cx+31,cy+21,0.5); T(cx+17,cy+15,'BATT.',5,c=True)
# hover height
line((420,300),(420,640),0.5,dashes='[4 2] 0'); line((410,300),(430,300),0.5); line((410,640),(430,640),0.5)
T(432,470,'HOVER POINT',7); T(432,480,'ABOVE HOME',7)
# links
line((275,100),(cx-60,cy-60),0.6,dashes='[2 2] 0')
line((cx,cy+20),(325,600),0.6,dashes='[2 2] 0')
line((cx+10,cy+20),(375,605),0.6,dashes='[2 2] 0')
# docking pad
rect(60,630,110,640); T(85,655,'DOCKING PAD',6,c=True)
# tether
line((cx-28,cy+20),(480,600),0.7)
rect(460,600,520,640); T(490,625,'GROUND',6,c=True); T(490,634,'POWER',6,c=True)
# beam transmitter
rect(530,560,575,600); T(552,640,'BEAM',6,c=True); T(552,649,'TRANSMITTER',6,c=True)
for off in (-3,3): line((552+off,560),(cx+28+off,cy+10),0.4,dashes='[1 2] 0')
num(222,303,5521,cx-36,cy)
num(196,282,5522,cx-31,cy-12)
num(392,282,5523,cx+31,cy-12)
num(196,324,5524,cx-31,cy+12)
num(392,324,5525,cx+31,cy+12)
num(40,610,5526,60,632)
num(470,440,5527,420,470)
num(470,680,5528,490,640)
num(540,520,5529,552,560)
# multi-drone upper mesh
for mx in (120,480):
    rect(mx-12,170,mx+12,182,0.6)
    for dx in (-22,22): p.draw_oval(fitz.Rect(mx+dx-10,160,mx+dx+10,166),color=BK,width=0.5)
line((132,176),(288,176),0.4,dashes='[2 2] 0'); line((468,176),(312,176),0.4,dashes='[2 2] 0')
line((120,182),(cx-70,cy-55),0.4,dashes='[2 2] 0')
num(80,150,5530,120,170)
T(306,720,'FIG. 1 (SUPPLEMENTAL RELAY DRONE)',11,True,True)
T(306,736,'NUMERALS MATCH THE FILED CONSOLE DESCRIPTION OF THE OPTIONAL DRONE RELAY (HX6-002A, FIG. A9C, [0299]-[0308])',6.5,c=True)
doc.save('drawings/MYSTERIUM-RELAY-DRONE-DRAWING-REVIEW-NUMERALS-MATCHED.pdf')
