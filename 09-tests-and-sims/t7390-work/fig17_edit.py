import pymupdf, math, sys
SRC=sys.argv[1]; OUT=sys.argv[2]
d=pymupdf.open(SRC)
p=d[16]
K=(0,0,0)
# pointy-top hexagons, same orientation and line weight as FIG. 16
HW=52.0; HH=60.0
cx0=258.0; cy=390.0; pitch=52.0
hexes=[]
for i in range(3):
    cx=cx0+i*pitch
    pts=[(cx,cy-HH/2),(cx+HW/2,cy-HH/4),(cx+HW/2,cy+HH/4),(cx,cy+HH/2),(cx-HW/2,cy+HH/4),(cx-HW/2,cy-HH/4)]
    p.draw_polyline(pts, color=K, fill=(1,1,1), closePath=True, width=1.4)
    hexes.append((cx,cy))
def ctext(cx, baseline, text, size, font='hebo'):
    w=pymupdf.get_text_length(text, fontname=font, fontsize=size)
    p.insert_text((cx-w/2, baseline), text, fontname=font, fontsize=size, color=K)
    return (cx-w/2, cx+w/2)
labels=['A','B','C']
for (cx,cy),L in zip(hexes,labels):
    for j,t in enumerate(['HEX HALL',L,'MODULE']):
        ctext(cx, cy-7.0+j*8.2+2.5, t, 6.5)
# caption lines under the row
capt=['EARTH-SHELTERED COMPUTING HALLS 3404','(DATA CENTER OF CLUSTER 3400)','UNDERNEATH THE MOUND CITY']
for j,t in enumerate(capt):
    ext=ctext(310.0, 432.5+j*8.6, t, 7.0)
    print(t,[round(v,1) for v in ext])
# 3404 numeral centered above middle hex B, with a vertical leader ending in a dot on its top vertex
p.insert_text((310.0-pymupdf.get_text_length('3404',fontname='hebo',fontsize=9.5)/2, 353.5), '3404', fontname='hebo', fontsize=9.5, color=K)
p.draw_line((310.0, 354.6), (310.0, 360.0), color=K, width=0.75)
p.draw_circle((310.0, 360.0), 2.0, color=K, fill=K, width=0.5)
d.save(OUT, garbage=0, deflate=True)
print('saved', OUT)
