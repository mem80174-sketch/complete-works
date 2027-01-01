
import math
H='<svg xmlns="http://www.w3.org/2000/svg" width="816" height="1056" viewBox="0 0 816 1056" font-family="Arial" font-size="13" stroke="black" fill="none" stroke-width="1.6">\n<defs><pattern id="hs" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="8" stroke="black" stroke-width="1"/></pattern></defs>\n'
def T(x,y,s,sz=12,a='middle'): return f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="{sz}" fill="black" stroke="none">{s}</text>'
def R(x,y,w,h,sw=1.6,d='',f=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" stroke-width="{sw}" {d} {("fill=%s" % chr(34)+f+chr(34)) if f else ""}/>'
def L(x1,y1,x2,y2,sw=1.6,d=''): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke-width="{sw}" {d}/>'
def N(n,x,y,tx,ty): return L(x,y,tx,ty,0.8)+T(tx+(4 if tx>=x else -4),ty+4,n,13,'start' if tx>=x else 'end')
def fig(n,title,body,cap=''):
    s=H+T(408,70,f'FIG. {n}',20)+T(408,92,title,12)+body
    if cap: s+=T(408,990,cap,11)
    s+=T(736,1016,f'JX-PPA-040 Sheet {n}',11,'end')+'</svg>\n'
    open(f'FIG-{n:02d}.svg','w').write(s)
def C(x,y,r,sw=1.6,d=''): return f'<circle cx="{x}" cy="{y}" r="{r}" stroke-width="{sw}" {d}/>'
def hub(cx,cy,r,angles,lab,wc):
    b=C(cx,cy,r+14,1.2,'stroke-dasharray="5,4"')
    for a in angles:
        x=cx+r*math.cos(math.radians(a)); y=cy-r*math.sin(math.radians(a))
        b+=L(cx,cy,x,y,3.2)
    b+=C(cx,cy,5,1.6,'fill="white"')
    b+=T(cx,cy+r+44,lab,12)+T(cx,cy+r+62,wc,11)
    return b
# FIG 17: six arms at 60 degrees, compared with plus and plus-with-X
b=T(408,130,'six arms 9613 at 60 degrees about the hub 9583 (three bars crossing)',12)
b+=hub(408,330,150,[0,60,120,180,240,300],'six arms, 60 degrees apart','worst-direction coverage 0.8660 (estimate, geometry)')
b+=N('9583',408,330,330,380)+N('9613',408+150*math.cos(math.radians(60)),330-150*math.sin(math.radians(60)),560,200)
b+=N('9500',408+164,330,640,330)
b+=A if False else ''
# arc marking 60 degrees
b+=f'<path d="M{408+70},330 A70,70 0 0 0 {408+70*math.cos(math.radians(60)):.1f},{330-70*math.sin(math.radians(60)):.1f}" stroke-width="1"/>'+T(408+92,318,'60 deg',11,'start')
b+=T(408,640,'for comparison (same hub, same bed)',12)
b+=hub(200,790,90,[0,90,180,270],'plus, 90 degrees','coverage 0.7071')
b+=hub(616,790,90,[0,45,90,135,180,225,270,315],'plus with X, 45 degrees','coverage 0.9239')
b+=T(408,960,'worst direction = a lane direction halfway between two neighbouring bar lines',11)
fig(17,'Six-arm shaper at 60 degrees, compared with a plus and a plus with X',b)
# FIG 18: hybrid shaper forms
def hatch(x,y,w,h): return R(x,y,w,h,1.6,'',"url(#hs)")
def poly(pts,fill='white',sw=1.6): return '<polygon points="'+' '.join(f'{x},{y}' for x,y in pts)+f'" stroke-width="{sw}" fill="{fill}"/>'
b=''
# (a) locked facing in dovetail groove, section
b+=T(210,170,'(a) steel core with locked facing, section',12)
b+=poly([(100,300),(150,300),(138,335),(262,335),(250,300),(300,300),(300,390),(100,390)],'url(#hs)')
b+=poly([(120,250),(280,250),(280,300),(250,300),(262,335),(138,335),(150,300),(120,300)],'white')
b+=N('9614',100,370,60,420)+N('9615',200,250,200,205)+N('9616',150,318,60,300)
b+=T(210,455,'core 9614, facing 9615, locking groove 9616',11)
# (b) bolted facing with slotted hole, section
b+=T(600,170,'(b) steel core with bolted facing, section',12)
b+=hatch(480,300,240,90)
b+=R(480,250,240,50,1.6)
b+=R(582,236,36,14,1.4)+R(592,250,16,100,1.2,'','white')
b+=L(560,265,560,300,0.8)+L(640,265,640,300,0.8)
b+=N('9616',618,243,690,205)+N('9615',500,255,520,205)+N('9614',500,370,460,420)
b+=T(600,455,'slotted hole, screw 9616; facing 9615 free to slide',11)
# (c) zoned, plan
b+=T(210,530,'(c) steel smooth zone, UHMW-PE notched zone, plan',12)
b+=hatch(60,560,150,50)+R(210,560,150,50,1.6)
for x in range(216,360,18): b+=poly([(x,610),(x+9,632),(x+18,610)],'white',1.4)
b+=L(210,552,210,640,1.2,'stroke-dasharray="4,3"')
b+=N('9511',120,560,100,590+0)+N('9512',300,560,330,595)
b+=N('9514',210,640,210,680)
b+=T(210,715,'smooth zone 9511, notched zone 9512, boundary 9514',11)
# (d) body with inserts
b+=T(600,530,'(d) UHMW-PE body with steel inserts, plan',12)
b+=R(470,560,260,50,1.6)
for x in (500,560,620,680): b+=hatch(x,600,20,22)
b+=hatch(470,552,30,8)+hatch(700,552,30,8)
b+=N('9617',510,622,480,670)+N('9617',690,622,720,670)+N('9617',485,552,440,520)
b+=T(600,715,'edge, tip, tooth or pin inserts 9617 of steel',11)
b+=T(408,820,'hatched = carbon steel;  plain = UHMW-PE',12)
b+=T(408,850,'a single material (carbon steel or UHMW-PE) stays selectable beside every form above',11)
fig(18,'Hybrid shaper forms: core and facing, zoned, and body with inserts',b)
