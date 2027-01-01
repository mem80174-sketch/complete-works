import pymupdf, math, re
SRC='/workspace/legal/provisional-packets-new/MYSTERIUM-BUNDLE-001/backups-pre-options-/02-MYSTERIUM-BUNDLE-001-DRAWINGS.pdf'
OUT='/workspace/-opt/draw-new.pdf'
K=(0,0,0); TOTAL=25
src=pymupdf.open(SRC)
def ctext(p,cx,base,text,size,font='hebo'):
    w=pymupdf.get_text_length(text,fontname=font,fontsize=size)
    p.insert_text((cx-w/2,base),text,fontname=font,fontsize=size,color=K)
def num(p,x,base,t): p.insert_text((x,base),t,fontname='hebo',fontsize=9.5,color=K)
def leader(p,a,b):
    p.draw_line(a,b,color=K,width=0.75); p.draw_circle(b,2.0,color=K,fill=K,width=0.5)
def box(p,r,lines,size=8.0):
    p.draw_rect(pymupdf.Rect(*r),color=K,fill=(1,1,1),width=1.3)
    cx=(r[0]+r[2])/2; cy=(r[1]+r[3])/2; n=len(lines); lh=size+2.2
    for j,t in enumerate(lines): ctext(p,cx,cy-(n-1)*lh/2+j*lh+size*0.35,t,size)
HW=52.0; HH=60.0
def hexes(p,centers,cy,labels):
    for cx,L in zip(centers,labels):
        pts=[(cx,cy-HH/2),(cx+HW/2,cy-HH/4),(cx+HW/2,cy+HH/4),(cx,cy+HH/2),(cx-HW/2,cy+HH/4),(cx-HW/2,cy-HH/4)]
        p.draw_polyline(pts,color=K,fill=(1,1,1),closePath=True,width=1.4)
        for j,t in enumerate(['HEX HALL',L,'MODULE']): ctext(p,cx,cy-7.0+j*8.2+2.5,t,6.5)
def earth_hatch(p,rect,step=11.0):
    x0,y0,x1,y1=rect; y=y0+4
    while y<y1-2:
        x=x0+4
        while x<x1-6:
            p.draw_line((x,y+4),(x+4,y),color=K,width=0.4); x+=step*2
        y+=step
def tufts(p,xs,G):
    for x in xs:
        p.draw_line((x,G),(x-3,G-7),color=K,width=0.5); p.draw_line((x,G),(x,G-8),color=K,width=0.5); p.draw_line((x,G),(x+3,G-7),color=K,width=0.5)

p=src.new_page(width=612,height=792)
ctext(p,319.5,44.64,f'Sheet 20/{TOTAL}',10,'helv')
p.insert_text((440.88,40.0),'MYSTERIUM-BUNDLE-001',fontname='helv',fontsize=8,color=K)
ctext(p,306.0,80.8,'FIG. 17C - BURIED REGULAR VERSION WITHOUT A CITY WITH OPTIONAL HEX-BODY CAPSULE DOME ON TOP',10.5)
for j,t in enumerate(['EARTH-SHELTERED COMPUTING HALLS 3404, THEIR TUNNELS, AND SHELTER ROOMS 3508',
           'ALSO SERVE AS SEALED PUBLIC SHELTERS FOR THE PUBLIC AGAINST SEVERE WEATHER,',
           'NATURAL DISASTERS, AND OTHER EMERGENCIES (PREFERRED FORM SEALED, WHOLLY UNDERGROUND)']):
    ctext(p,306.0,124.0+j*14.0,t,8.5)

G=330.0
DL,DR=200.0,412.0; cx=(DL+DR)/2
rb_bot=G; rb_top=G-12; wall_top=rb_top-58
# ground
p.draw_line((72,G),(DL-8,G),color=K,width=1.8)
p.draw_line((DR+8,G),(540,G),color=K,width=1.8)
tufts(p,range(84,int(DL)-12,28),G); tufts(p,range(int(DR)+22,536,28),G)
# ring beam foundation 2102
p.draw_rect(pymupdf.Rect(DL-8,rb_top,DR+8,rb_bot),color=K,fill=(1,1,1),width=1.3)
# walls 2104
p.draw_rect(pymupdf.Rect(DL,wall_top,DR,rb_top),color=K,fill=(1,1,1),width=1.3)
for x in range(int(DL)+22,int(DR)-10,22):
    p.draw_line((x,wall_top+3),(x,rb_top-3),color=K,width=0.4)
p.draw_line((DL,wall_top+29),(DR,wall_top+29),color=K,width=0.4)
# tension ring 2112
p.draw_rect(pymupdf.Rect(DL-6,wall_top-6,DR+6,wall_top),color=K,fill=(1,1,1),width=1.0)
base=wall_top-6
apex=base-(DR-DL)*0.27
N=8
fac=[]
for i in range(N+1):
    t=i/N; x=DL-6+(DR-DL+12)*t
    y=base-(base-apex)*math.sin(math.pi*t)**0.85
    fac.append((x,y))
p.draw_polyline(fac,color=K,width=1.4)
for (x,y) in fac[1:-1]:
    p.draw_line((x,y),(cx,apex-7),color=K,width=0.5)
p.draw_oval(pymupdf.Rect(cx-15,apex-9,cx+15,apex+2),color=K,fill=(1,1,1),width=1.0)
p.draw_rect(pymupdf.Rect(cx-62,wall_top+8,cx+62,wall_top+46),color=None,fill=(1,1,1),width=0)
ctext(p,cx,wall_top+20,'OPTIONAL HEX-BODY',7.5)
ctext(p,cx,wall_top+30,'CAPSULE DOME 2100',7.5)
ctext(p,cx,wall_top+40,'(OR DOME CLUSTER 2200)',6.5)

# buried part
CL,CR=150.0,462.0
bot=G+92
p.draw_line((CL,G),(CL,bot),color=K,width=0.7,dashes='[5 3] 0')
p.draw_line((CR,G),(CR,bot),color=K,width=0.7,dashes='[5 3] 0')
earth_hatch(p,(CL,G+6,CR,bot-4))
p.draw_line((CL,bot),(CR,bot),color=K,width=2.6)
ctext(p,306,G+36,'EARTH-MASS THERMAL SHIELDING COVER 3402',8.0)
ctext(p,306,G+47,'WATERPROOFING AND DRAINAGE MEMBRANES',7.0)
p.draw_rect(pymupdf.Rect(CL-10,bot+4,CR+10,bot+112),color=K,width=0.8,dashes='[5 3] 0')
cy=bot+58
hexes(p,[228,280,332,384],cy,['A','B','C','D'])
y0=bot+120
box(p,(150,y0,296,y0+50),['SUBSURFACE TRANSIT','& UTILITY TUNNEL','3504'],8.0)
box(p,(316,y0,462,y0+50),['SEALED UNDERGROUND','PUBLIC SHELTER','ROOM & AIRLOCK 3508'],8.0)

# numerals
num(p,452,apex+18,'2100'); leader(p,(450,apex+20),(fac[6][0]+2,fac[6][1]-2))
num(p,118,wall_top-40,'2106'); leader(p,(140,wall_top-38),(fac[2][0]-1,fac[2][1]-1))
num(p,150,wall_top+40,'2104'); leader(p,(172,wall_top+38),(DL-1,wall_top+30))
num(p,470,rb_top-2,'2102'); leader(p,(468,rb_top+2),(DR+9,rb_top+6))
num(p,84,G-24,'3422'); leader(p,(96,G-20),(110,G-1))
num(p,500,G+50,'3402'); leader(p,(498,G+52),(CR+1,G+52))
num(p,500,cy-30,'3404'); leader(p,(498,cy-28),(410,cy-20))

caps=['OPTION OF THE REGULAR VERSION WITHOUT A CITY: WHERE THE SITE ALLOWS, THE HALLS 3404 ARE',
      'BURIED PARTLY OR WHOLLY BELOW SURROUNDING GRADE UNDER THE EARTH-MASS THERMAL SHIELDING COVER 3402.',
      'WHERE A DOME IS WANTED, AN OPTIONAL HEX-BODY CAPSULE DOME 2100 OR DOME CLUSTER 2200 OF PART II',
      'IS PLACED ON TOP, BECAUSE THE DOME COOLS THINGS; THE DOME IS OPTIONAL.']
for j,t in enumerate(caps):
    ctext(p,306,y0+70+j*12,t,7.5)
ctext(p,306,750.0,'FIG. 17C',11)

out=pymupdf.open()
out.insert_pdf(src,from_page=0,to_page=18)   # sheets 1-19
out.insert_pdf(src,from_page=24,to_page=24)  # new page
out.insert_pdf(src,from_page=19,to_page=23)
for i,pg in enumerate(out):
    n=i+1
    if n==20: continue
    hits=[]
    for b in pg.get_text('dict')['blocks']:
        for l in b.get('lines',[]):
            for s in l['spans']:
                m=re.fullmatch(r'(Sheet )?(\d+)/24',s['text'].strip())
                if m and s['bbox'][1]<60: hits.append((s,m.group(1) or ''))
    assert len(hits)==1,(n,len(hits))
    s,pre=hits[0]
    r=pymupdf.Rect(s['bbox']); r.x0-=2; r.x1+=2; r.y0-=1; r.y1+=1
    pg.add_redact_annot(r,fill=(1,1,1)); pg.apply_redactions(images=0,graphics=0)
    size=s['size']; font='hebo' if 'Bold' in s['font'] else 'helv'
    t=f"{pre}{n}/{TOTAL}"; c=(s['bbox'][0]+s['bbox'][2])/2
    w=pymupdf.get_text_length(t,fontname=font,fontsize=size)
    pg.insert_text((c-w/2,s['origin'][1]),t,fontname=font,fontsize=size,color=K)
out.save(OUT,garbage=3,deflate=True)
print('saved',len(out))
