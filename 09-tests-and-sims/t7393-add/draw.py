import pymupdf, math
SRC='/workspace/legal/provisional-packets-new/MYSTERIUM-BUNDLE-001/backups-pre-add-/02-MYSTERIUM-BUNDLE-001-DRAWINGS.pdf'
OUT='/workspace/-add/draw-new.pdf'
K=(0,0,0)
src=pymupdf.open(SRC)
TOTAL=24

def ctext(p,cx,base,text,size,font='hebo'):
    w=pymupdf.get_text_length(text,fontname=font,fontsize=size)
    p.insert_text((cx-w/2,base),text,fontname=font,fontsize=size,color=K)

def num(p,x,base,t):
    p.insert_text((x,base),t,fontname='hebo',fontsize=9.5,color=K)

def leader(p,a,b,dot=True):
    p.draw_line(a,b,color=K,width=0.75)
    if dot: p.draw_circle(b,2.0,color=K,fill=K,width=0.5)

def header(p,sheet,title,fig):
    ctext(p,319.5,44.64,f'Sheet {sheet}/{TOTAL}',10,'helv')
    p.insert_text((440.88,40.0),'MYSTERIUM-BUNDLE-001',fontname='helv',fontsize=8,color=K)
    ctext(p,306.0,80.8,title,11)
    ctext(p,306.0,750.0,fig,11)

def shelter_note(p):
    lines=['EARTH-SHELTERED COMPUTING HALLS 3404, THEIR TUNNELS, AND SHELTER ROOMS 3508',
           'ALSO SERVE AS SEALED PUBLIC SHELTERS FOR THE PUBLIC AGAINST SEVERE WEATHER,',
           'NATURAL DISASTERS, AND OTHER EMERGENCIES (PREFERRED FORM SEALED, WHOLLY UNDERGROUND)']
    for j,t in enumerate(lines):
        ctext(p,306.0,130.0+j*14.0,t,8.5)

HW=52.0; HH=60.0
def hexes(p,centers,cy,labels):
    for cx,L in zip(centers,labels):
        pts=[(cx,cy-HH/2),(cx+HW/2,cy-HH/4),(cx+HW/2,cy+HH/4),(cx,cy+HH/2),(cx-HW/2,cy+HH/4),(cx-HW/2,cy-HH/4)]
        p.draw_polyline(pts,color=K,fill=(1,1,1),closePath=True,width=1.4)
        for j,t in enumerate(['HEX HALL',L,'MODULE']):
            ctext(p,cx,cy-7.0+j*8.2+2.5,t,6.5)

def earth_hatch(p,rect,step=9.0):
    # short 45-degree strokes in a band, earth symbol
    x0,y0,x1,y1=rect
    y=y0+4
    while y<y1-2:
        x=x0+4
        while x<x1-6:
            p.draw_line((x,y+4),(x+4,y),color=K,width=0.4)
            x+=step*2
        y+=step

def crop(p,x,ybase,h=16):
    # stem with two leaves and a round head, as in the source farm figure
    p.draw_line((x,ybase),(x,ybase-h),color=K,width=0.6)
    p.draw_line((x,ybase-h*0.45),(x-4,ybase-h*0.65),color=K,width=0.6)
    p.draw_line((x,ybase-h*0.6),(x+4,ybase-h*0.8),color=K,width=0.6)
    p.draw_circle((x,ybase-h-2.2),2.4,color=K,fill=(1,1,1),width=0.6)

def box(p,r,lines,size=8.0,dashed=False):
    p.draw_rect(pymupdf.Rect(*r),color=K,fill=(1,1,1),width=1.3,dashes='[4 3] 0' if dashed else None)
    cx=(r[0]+r[2])/2; cy=(r[1]+r[3])/2
    n=len(lines); lh=size+2.2
    for j,t in enumerate(lines):
        ctext(p,cx,cy-(n-1)*lh/2+j*lh+size*0.35,t,size)

# ---------- FIG. 17A farm version ----------
def fig17a():
    p=src.new_page(width=612,height=792)  # temporary, moved later
    header(p,18,'FIG. 17A - FARM VERSION OF THE EARTH-SHELTERED COMPUTING HALL CLUSTER',"FIG. 17A")
    shelter_note(p)
    G=290.0  # ground line / top of farm surface
    # adjoining fields left and right
    p.draw_line((72,G),(170,G),color=K,width=1.8)
    p.draw_line((442,G),(540,G),color=K,width=1.8)
    # farm surface band over the cover
    p.draw_rect(pymupdf.Rect(170,G,442,G+22),color=K,fill=(1,1,1),width=1.0)
    for x in range(180,440,15):
        crop(p,x,G)
    for x in range(82,166,15):
        crop(p,x,G)
    for x in range(452,536,15):
        crop(p,x,G)
    # earth cover band
    top=G+22; bot=G+92
    p.draw_rect(pymupdf.Rect(170,top,442,bot),color=K,width=1.0)
    earth_hatch(p,(170,top,442,bot))
    # waterproofing and drainage layer (thick line) under cover, over roofs
    p.draw_line((170,bot),(442,bot),color=K,width=2.6)
    # pit dashed outline
    p.draw_rect(pymupdf.Rect(160,bot+4,452,bot+118),color=K,width=0.8,dashes='[5 3] 0')
    # ground below
    # halls
    cy=bot+62
    hexes(p,[228,280,332,384],cy,['A','B','C','D'])
    # numerals
    num(p,92,232,'3420'); leader(p,(104,236),(112,G-4))
    num(p,470,232,'3418'); leader(p,(472,236),(430,G+12))
    num(p,478,G+50,'3402'); leader(p,(476,G+52),(444,G+52))
    num(p,478,cy-30,'3404'); leader(p,(476,cy-28),(410,cy-20))
    # labels inside cover
    ctext(p,306,top+40,'EARTH-MASS THERMAL SHIELDING COVER 3402',7.5)
    ctext(p,306,top+52,'WATERPROOFING AND DRAINAGE MEMBRANES',7.0)
    # tunnel and shelter room below halls
    y0=bot+132
    box(p,(150,y0,296,y0+52),['SUBSURFACE TRANSIT','& UTILITY TUNNEL','3504'],8.0)
    box(p,(316,y0,462,y0+52),['SEALED UNDERGROUND','PUBLIC SHELTER','ROOM & AIRLOCK 3508'],8.0)
    # captions
    caps=['FARM VERSION: CROPLAND ON THE FARM SURFACE 3418, LEVEL WITH THE ADJOINING FIELDS 3420,',
          'SO FARM MACHINES CROSS WITHOUT A STEP; CROP ROOTS STAY ABOVE THE HALL ROOFS',
          'AND THE WATERPROOFING AND DRAINAGE MEMBRANES OF THE COVER 3402.',
          'THE FARMLAND KEEPS WORKING AND THE HALLS 3404 ARE OUT OF SIGHT.']
    for j,t in enumerate(caps):
        ctext(p,306,624+j*12,t,7.5)
    return p

def fig17b():
    p=src.new_page(width=612,height=792)
    header(p,19,'FIG. 17B - REGULAR VERSION WITHOUT A CITY OF THE EARTH-SHELTERED COMPUTING HALL CLUSTER',"FIG. 17B")
    shelter_note(p)
    G=280.0
    # natural ground surface: gentle irregular line, bare or planted
    pts=[]
    for i in range(0,469,6):
        x=72+i
        y=G-4*math.sin(i/38.0)-2*math.sin(i/13.0)
        pts.append((x,y))
    p.draw_polyline(pts,color=K,width=1.8)
    # a few grass tufts (planted option)
    for x in range(90,535,28):
        yy=G-4*math.sin((x-72)/38.0)-2*math.sin((x-72)/13.0)
        p.draw_line((x,yy),(x-3,yy-7),color=K,width=0.5)
        p.draw_line((x,yy),(x,yy-8),color=K,width=0.5)
        p.draw_line((x,yy),(x+3,yy-7),color=K,width=0.5)
    # earth cover only: hatched region from surface down to waterproofing
    bot=G+110
    p.draw_line((150,bot),(462,bot),color=K,width=2.6)
    # side boundaries of cover zone dashed
    p.draw_line((150,G-2),(150,bot),color=K,width=0.7,dashes='[5 3] 0')
    p.draw_line((462,G-2),(462,bot),color=K,width=0.7,dashes='[5 3] 0')
    earth_hatch(p,(150,G+8,462,bot-4),step=11)
    ctext(p,306,G+40,'EARTH-MASS THERMAL SHIELDING COVER 3402 ONLY',8.0)
    ctext(p,306,G+52,'(PLAIN EARTH COVER; DIRT ALONE)',7.5)
    p.draw_rect(pymupdf.Rect(140,bot+4,472,bot+118),color=K,width=0.8,dashes='[5 3] 0')
    cy=bot+62
    hexes(p,[228,280,332,384],cy,['A','B','C','D'])
    num(p,300,222,'3422'); leader(p,(306,226),(318,G-6))
    num(p,500,G+70,'3402'); leader(p,(498,G+70),(464,G+70))
    num(p,500,cy-30,'3404'); leader(p,(498,cy-28),(410,cy-20))
    y0=bot+132
    box(p,(150,y0,296,y0+52),['SUBSURFACE TRANSIT','& UTILITY TUNNEL','3504'],8.0)
    box(p,(316,y0,462,y0+52),['SEALED UNDERGROUND','PUBLIC SHELTER','ROOM & AIRLOCK 3508'],8.0)
    caps=['REGULAR VERSION WITHOUT A CITY: THE HALLS 3404 OF CLUSTER 3400 SIT UNDER THE',
          'EARTH-MASS THERMAL SHIELDING COVER 3402 ONLY, WITH THE NATURAL GROUND SURFACE 3422',
          'LEFT AS NATURAL GROUND, BARE OR PLANTED, AND NOTHING BUILT ON TOP.',
          'USED WHERE TERRAIN, CLIMATE, OR PERMITS OR LAW DO NOT ALLOW A FARM OR A CITY ON TOP.']
    for j,t in enumerate(caps):
        ctext(p,306,y0+72+j*12,t,7.5)
    # placement note
    box(p,(92,y0+124,520,y0+184),[ 'OTHER REGULAR VERSIONS WITHOUT A CITY, CHOSEN FOR THE SITE:',
        'UNDER A MOUNTAIN OR HILL (ROCK COVER); UNDER DESERT (DRY-AIR STAGE AHEAD OF THE COVER);',
        'UNDER A POND, LAKE, RESERVOIR, OR COASTAL WATER; OR UNDER AN EXISTING PLACE',
        'THAT CANNOT BE RAISED'],7.5)
    return p

pa=fig17a(); pb=fig17b()
# build output: pages 0..16 of src (sheets 1-17), new pages, then old 18-22
out=pymupdf.open()
out.insert_pdf(src,from_page=0,to_page=16)
# the new pages were appended to src at indices 22 and 23
out.insert_pdf(src,from_page=22,to_page=23)
out.insert_pdf(src,from_page=17,to_page=21)
# renumber sheet labels
import re
for i,p in enumerate(out):
    n=i+1
    hits=[]
    for b in p.get_text('dict')['blocks']:
        for l in b.get('lines',[]):
            for s in l['spans']:
                m=re.fullmatch(r'(Sheet )?(\d+)/22',s['text'].strip())
                if m and s['bbox'][1]<60:
                    hits.append((s,m.group(1) or ''))
    if not hits:
        print('no label', n); continue
    assert len(hits)==1,(n,hits)
    s,pre=hits[0]
    r=pymupdf.Rect(s['bbox']); r.x0-=2; r.x1+=2; r.y0-=1; r.y1+=1
    p.add_redact_annot(r,fill=(1,1,1))
    p.apply_redactions(images=0,graphics=0)
    size=s['size']; font='hebo' if 'Bold' in s['font'] else 'helv'
    t=f"{pre}{n}/{TOTAL}"
    cx=(s['bbox'][0]+s['bbox'][2])/2
    w=pymupdf.get_text_length(t,fontname=font,fontsize=size)
    p.insert_text((cx-w/2,s['origin'][1]),t,fontname=font,fontsize=size,color=K)
out.save(OUT,garbage=3,deflate=True)
print('saved',OUT,len(out))
