
import fitz, math
SRC='/workspace/legal/heliomesh-us-provisional-2026-12-20/02-MYSTERIUM-HELIOMESH-001-DRAWINGS.pdf'
src=fitz.open(SRC)
out=fitz.open()
N=21
for i,p in enumerate(src):
    np_=out.new_page(width=612,height=792)
    np_.show_pdf_page(np_.rect, src, i)
    # replace sheet counter text "i+1/19"
    hits=np_.search_for(f"{i+1}/19")
    for h in hits:
        np_.add_redact_annot(h, fill=(1,1,1))
    np_.apply_redactions()
    for h in hits:
        np_.insert_text((h.x0, h.y1-1), f"{i+1}/{N}", fontsize=10, fontname='helv')

def label(pg, x, y, t, size=10):
    pg.insert_text((x,y), t, fontsize=size, fontname='helv')

def lead(pg, x1,y1,x2,y2):
    pg.draw_line((x1,y1),(x2,y2), width=0.5)

def arrow(pg, x1,y1,x2,y2, w=0.8, dashed=False):
    pg.draw_line((x1,y1),(x2,y2), width=w, dashes='[3 2] 0' if dashed else None)
    a=math.atan2(y2-y1,x2-x1); L=7
    for s in (-0.4,0.4):
        pg.draw_line((x2,y2),(x2-L*math.cos(a+s), y2-L*math.sin(a+s)), width=w)

def sat(pg, cx, cy, w=46, h=26):
    pg.draw_rect(fitz.Rect(cx-w/2, cy-h/2, cx+w/2, cy+h/2), width=1)
    # solar wings
    for sx in (-1,1):
        x0 = cx + sx*(w/2); x1 = cx + sx*(w/2+34)
        r=fitz.Rect(min(x0,x1), cy-h/2+3, max(x0,x1), cy+h/2-3)
        pg.draw_rect(r, width=0.8)
        for k in range(1,4):
            xx=r.x0+k*(r.width/4); pg.draw_line((xx,r.y0),(xx,r.y1), width=0.4)
        pg.draw_line((r.x0, cy),(r.x1, cy), width=0.4)

# ---------- FIG. 20 ----------
pg=out.new_page(width=612,height=792)
label(pg, 290, 40, f"20/{N}")
# Sun
cx, cy, R = 95, 150, 34
pg.draw_circle((cx,cy), R, width=1.2)
for k in range(16):
    a=2*math.pi*k/16
    pg.draw_line((cx+(R+3)*math.cos(a), cy+(R+3)*math.sin(a)), (cx+(R+14)*math.cos(a), cy+(R+14)*math.sin(a)), width=0.6)
label(pg, 150, 120, "SUN")
# chain satellites along an arc from near sun to earth
pts=[(200,215),(285,265),(365,320)]
for (x,y) in pts: sat(pg,x,y)
# sunlight to first satellite
arrow(pg, 128, 172, 172, 200, dashed=True)
# hop links
arrow(pg, 236, 226, 262, 252)
arrow(pg, 318, 276, 345, 306)
# Earth
ex, ey, er = 440, 470, 62
pg.draw_circle((ex,ey), er, width=1.2)
# continents sketch
pg.draw_bezier((ex-40,ey-20),(ex-20,ey-40),(ex+5,ey-15),(ex-10,ey+5), width=0.5)
pg.draw_bezier((ex+10,ey+10),(ex+25,ey-5),(ex+45,ey+15),(ex+30,ey+35), width=0.5)
label(pg, ex-14, ey+er+16, "EARTH")
# earth orbit ellipse
pg.draw_oval(fitz.Rect(ex-110, ey-95, ex+110, ey+95), width=0.4, dashes='[2 3] 0')
# large earth father hub
hx, hy = ex-95, ey-55
pg.draw_rect(fitz.Rect(hx-26, hy-14, hx+26, hy+14), width=1.2)
pg.draw_rect(fitz.Rect(hx-62, hy-9, hx-28, hy+9), width=0.8)
pg.draw_rect(fitz.Rect(hx+28, hy-9, hx+62, hy+9), width=0.8)
arrow(pg, 392, 334, hx-10, hy-18)
# beam down to cities
arrow(pg, hx+8, hy+14, ex-30, ey-18, w=1.2)
# city blocks on earth edge
for k in range(3):
    pg.draw_rect(fitz.Rect(ex-48+k*12, ey-8-k*4, ex-40+k*12, ey+4), width=0.6)
# ground receiver
pg.draw_line((ex-52, ey+6),(ex-8, ey+6), width=0.8)
# Moon
mx,my,mr=150,560,34
pg.draw_circle((mx,my), mr, width=1.0)
label(pg, mx-14, my+mr+16, "MOON")
pg.draw_oval(fitz.Rect(mx-62,my-52,mx+62,my+52), width=0.4, dashes='[2 3] 0')
mhx, mhy = mx+50, my-40
pg.draw_rect(fitz.Rect(mhx-18,mhy-10,mhx+18,mhy+10), width=1.2)
pg.draw_rect(fitz.Rect(mhx-40,mhy-6,mhx-20,mhy+6), width=0.7)
pg.draw_rect(fitz.Rect(mhx+20,mhy-6,mhx+40,mhy+6), width=0.7)
arrow(pg, hx-30, hy+14, mhx+20, mhy-10, dashed=True)
# spacecraft customer
sx, sy = 540, 300
pg.draw_rect(fitz.Rect(sx-16,sy-10,sx+16,sy+10), width=1)
pg.draw_line((sx-16,sy),(sx-30,sy), width=0.8); pg.draw_line((sx+16,sy),(sx+30,sy), width=0.8)
arrow(pg, hx+40, hy-30, sx-20, sy+12)
# rescue spider
rx, ry = 520, 600
pg.draw_circle((rx,ry), 12, width=1)
for k in range(6):
    a=math.pi*k/3 + 0.3
    pg.draw_polyline([(rx+12*math.cos(a), ry+12*math.sin(a)), (rx+26*math.cos(a+0.25), ry+26*math.sin(a+0.25)), (rx+36*math.cos(a-0.1), ry+36*math.sin(a-0.1))], width=0.8)
# another body
bx, by = 90, 380
pg.draw_circle((bx,by), 20, width=1)
pg.draw_oval(fitz.Rect(bx-38,by-30,bx+38,by+30), width=0.4, dashes='[2 3] 0')
pg.draw_rect(fitz.Rect(bx+26,by-26,bx+44,by-16), width=1)
# labels with leaders
label(pg, 470, 130, "2000"); lead(pg, 470, 134, 300, 250)
label(pg, 160, 290, "2010"); lead(pg, 182, 286, 196, 232)
label(pg, 318, 232, "2020"); lead(pg, 322, 236, 292, 256)
label(pg, 206, 262, "2030"); lead(pg, 228, 258, 249, 239)
label(pg, 250, 420, "2040"); lead(pg, 276, 416, hx-30, hy-14)
label(pg, 215, 500, "2050"); lead(pg, 240, 498, mhx-10, mhy-10)
label(pg, 352, 470, "2060"); lead(pg, 370, 466, ex-60, ey-30)
label(pg, 556, 262, "2070"); lead(pg, 560, 266, sx+6, sy-10)
label(pg, 470, 680, "2080"); lead(pg, 486, 672, rx-16, ry+28)
label(pg, 60, 330, "2085"); lead(pg, 80, 334, bx+28, by-26)
label(pg, 262, 740, "FIG. 20", 13)

# ---------- FIG. 21 ----------
pg=out.new_page(width=612,height=792)
label(pg, 290, 40, f"21/{N}")
# selector
pg.draw_rect(fitz.Rect(216,90,396,140), width=1.2)
label(pg, 232, 120, "TIER AND OPTION SELECTOR", 9)
label(pg, 404, 100, "2100"); lead(pg, 404, 98, 396, 110)
tiers=[("TIER C", "COMMERCIAL / FLOOR", 110, "2102"),("TIER M","MIDDLE", 306, "2104"),("TIER P","BEST", 502, "2106")]
for name, sub, x, num in tiers:
    pg.draw_rect(fitz.Rect(x-70,210,x+70,270), width=1.1)
    label(pg, x-24, 236, name, 11); label(pg, x-len(sub)*2.6, 256, sub, 8)
    arrow(pg, 306, 140, x, 210)
    label(pg, x+50, 204, num)
# options columns
opts=[(110,["HELIOMESH PRIME","STORE-AND-FORWARD","CHAIN 2110","EARLIER V1 KEPT"]),
      (306,["PHASED GROWTH","START SMALL,","THEN GRAND 2114","LESSER TIERS KEPT"]),
      (502,["V2 PASS-THROUGH","RELAYS + SINGLE","CONVERSION 2112","REFLECTOR SWARM"])]
for x, lines in opts:
    pg.draw_rect(fitz.Rect(x-78,340,x+78,440), width=1)
    for k,t in enumerate(lines):
        label(pg, x-len(t)*2.7, 366+k*18, t, 9)
    pg.draw_line((x,270),(x,340), width=0.7)
# every lesser tier stays option: arrows between tiers
arrow(pg, 180, 240, 236, 240, dashed=True)
arrow(pg, 376, 240, 432, 240, dashed=True)
label(pg, 196, 300, "EVERY LESSER TIER AND EARLIER VERSION STAYS A SELECTABLE OPTION", 8)
# parts row
parts=["COLLECT","HUBS","SUN RING","GROUND","COMMS","AID","TUGS"]
for k,t in enumerate(parts):
    x0=56+k*72
    pg.draw_rect(fitz.Rect(x0,520,x0+64,566), width=0.9)
    label(pg, x0+32-len(t)*2.0, 546, t, 7)
label(pg, 150, 500, "EACH PART SELECTABLE IN TIER C, M, OR P WITH ITS OWN OPTIONS", 8)
for x in (110,306,502):
    pg.draw_line((x,440),(x,480), width=0.6)
pg.draw_line((110,480),(502,480), width=0.6)
for k in range(7):
    x0=56+k*72+32
    pg.draw_line((x0,480),(x0,520), width=0.6)
label(pg, 262, 740, "FIG. 21", 13)
out.save('/workspace/legal/heliomesh-us-provisional-2026-12-20/02-MYSTERIUM-HELIOMESH-001-DRAWINGS.pdf', garbage=3, deflate=True)
print('saved', len(out))
