import io, os, re
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
import fitz
B='/workspace/legal/unfiled-sealed-nonsecret-2026-12-20'
W,H=letter

class D:
    def __init__(s,c): s.c=c
    def box(s,x0,y0,x1,y1,w=1.2,dash=None):
        c=s.c; c.saveState(); c.setLineWidth(w)
        if dash: c.setDash(dash)
        c.rect(x0,y0,x1-x0,y1-y0,stroke=1,fill=0); c.restoreState()
    def circ(s,x,y,r,w=1.2):
        c=s.c; c.saveState(); c.setLineWidth(w); c.circle(x,y,r,stroke=1,fill=0); c.restoreState()
    def line(s,a,b,w=0.9,dash=None):
        c=s.c; c.saveState(); c.setLineWidth(w)
        if dash: c.setDash(dash)
        c.line(a[0],a[1],b[0],b[1]); c.restoreState()
    def poly(s,pts,w=1.2,close=True):
        c=s.c; c.saveState(); c.setLineWidth(w); p=c.beginPath(); p.moveTo(*pts[0])
        for q in pts[1:]: p.lineTo(*q)
        if close: p.close()
        c.drawPath(p,stroke=1,fill=0); c.restoreState()
    def arrow(s,a,b,w=0.9):
        import math
        s.line(a,b,w); ang=math.atan2(b[1]-a[1],b[0]-a[0]); L=7
        for da in (2.6,-2.6):
            s.line(b,(b[0]+L*math.cos(ang+da),b[1]+L*math.sin(ang+da)),w)
    def lead(s,num,lx,ly,tx,ty):
        c=s.c; c.saveState(); c.setFont('Helvetica',9); c.drawString(lx,ly,str(num)); c.restoreState()
        c.saveState(); c.setLineWidth(0.6); c.setFillColorRGB(0,0,0)
        sx = lx-2 if tx<lx else lx+c.stringWidth(str(num),'Helvetica',9)+2
        c.line(sx,ly+3,tx,ty); c.circle(tx,ty,1.6,stroke=0,fill=1); c.restoreState()
    def text(s,x,y,t,sz=8,bold=False,center=False):
        c=s.c; c.saveState(); c.setFont('Helvetica-Bold' if bold else 'Helvetica',sz)
        (c.drawCentredString if center else c.drawString)(x,y,t); c.restoreState()
    def valve(s,x,y,r=14):
        s.poly([(x-r,y-r*0.7),(x-r,y+r*0.7),(x+r,y+r*0.7),(x+r,y-r*0.7)],1.1)  # bowtie-ish placeholder

def fig15(d, y0):
    # rocket feed valve diagnostics
    top=y0+190
    d.box(70,top-60,120,top,1.3); d.text(95,top-34,'OXIDIZER',6.5,center=True)
    d.box(70,y0+20,120,y0+80,1.3); d.text(95,y0+46,'FUEL',7,center=True)
    d.lead('100',40,top-20,70,top-30)
    # electric pump loop
    d.line((120,top-30),(170,top-30)); d.circ(185,top-30,15); d.text(185,top-33,'P',8,bold=True,center=True)
    d.lead('102',150,top+8,185,top-15)
    d.line((200,top-30),(270,top-30))
    # fallback loop
    d.line((120,y0+50),(185,y0+50)); d.box(185,y0+36,225,y0+64,1.1); d.text(205,y0+46,'GG',8,bold=True,center=True)
    d.lead('104',150,y0+4,205,y0+36)
    d.line((225,y0+50),(270,y0+50))
    # check valve block
    d.box(270,y0+25,350,top-5,1.4)
    for yy in (top-30,y0+50):
        d.poly([(282,yy-10),(282,yy+10),(300,yy)],1.1); d.line((300,yy-10),(300,yy+10),1.4)
        d.line((300,yy),(338,yy))
    d.lead('106',306,top+8,312,top-5)
    d.line((350,top-30),(400,top-30)); d.line((350,y0+50),(400,y0+50))
    d.line((400,top-30),(400,y0+50))
    # injector & chamber
    d.box(400,(y0+50+top-30)/2-12,425,(y0+50+top-30)/2+12,1.1)
    cy=(y0+50+top-30)/2
    d.line((425,cy),(440,cy))
    d.poly([(440,cy-25),(490,cy-25),(505,cy-38),(520,cy-38),(520,cy+38),(505,cy+38),(490,cy+25),(440,cy+25)],1.3)
    d.lead('108',520,y0+4,515,cy-38)
    # transducers 122 across each check valve
    for yy,lab_y in ((top-30,top+8),(y0+50,y0+4)):
        d.box(262,yy+16,276,yy+30,1.0); d.box(306,yy+16,320,yy+30,1.0)
        d.line((276,yy+23),(306,yy+23),0.7,[2,2])
    d.lead('122',236,top+8,266,top-30+30)
    d.lead('122',352,y0+22,318,y0+50+22)
    # comparator 124
    d.box(250,y0+78,345,y0+112,1.2); d.text(297,y0+97,'SEATING-DRIFT',6.5,center=True); d.text(297,y0+87,'COMPARATOR',6.5,center=True)
    d.line((269,top-30+16),(269,y0+112),0.7,[3,2]); d.line((313,y0+50+30),(313,y0+112),0.7,[3,2])
    d.lead('124',222,y0+124,262,y0+112)
    d.arrow((345,y0+95),(372,y0+95)); d.text(376,y0+92,'PRE-IGNITION',6); d.text(376,y0+84,'CHECK',6)
    d.text(306,y0-14,'FIG. 15',12,bold=True,center=True)
    d.text(306,y0-26,'OPTIONAL ROCKET FEED VALVE DIAGNOSTICS (PART 1)',7.3,center=True)

def fig16(d,y0):
    cx=300; base=y0+20
    # capsule: heat shield cone + body
    d.poly([(cx-90,base+70),(cx+90,base+70),(cx+55,base),(cx-55,base)],1.4)
    d.line((cx-90,base+70),(cx+90,base+70),1.4)
    d.box(cx-70,base+70,cx+70,base+120,1.2)
    d.lead('306',cx-150,base+30,cx-72,base+35)
    # parachute
    d.c=d.c
    c=d.c; c.saveState(); c.setLineWidth(1.2); p=c.beginPath(); p.moveTo(cx-60,base+150); p.curveTo(cx-60,base+180,cx+60,base+180,cx+60,base+150); c.drawPath(p); c.restoreState()
    for xx in (cx-60,cx-20,cx+20,cx+60): d.line((xx,base+150),(cx,base+120),0.6)
    d.text(cx,base+157,'PARACHUTE',6,center=True)
    # beacon on top side
    d.box(cx+25,base+120,cx+65,base+140,1.1)
    d.lead('310',cx+110,base+135,cx+65,base+130)
    # radio waves two bands
    for r in (10,18,26):
        c.saveState(); c.setLineWidth(0.7); c.arc(cx+65-r,base+140-r,cx+65+r,base+140+r,10,80); c.restoreState()
    d.text(cx+80,base+165,'BAND A / BAND B',6)
    # corner reflector on side
    d.poly([(cx-70,base+80),(cx-70,base+108),(cx-45,base+80)],1.1); d.line((cx-70,base+80),(cx-58,base+92),0.7)
    d.lead('312',cx-150,base+100,cx-70,base+95)
    # water line
    d.line((80,base+12),(530,base+12),0.8,[6,3]); d.text(500,base+16,'SEA',6.5)
    d.text(306,y0-14,'FIG. 16',12,bold=True,center=True)
    d.text(306,y0-26,'OPTIONAL RE-ENTRY RETURN BEACON AND CORNER REFLECTOR (PART 3)',7.3,center=True)

def fig17(d,y0):
    cx=300; cy=y0+110
    # chamber
    c=d.c; c.saveState(); c.setLineWidth(1.4); c.roundRect(cx-150,cy-60,300,120,30,stroke=1,fill=0); c.restoreState()
    d.lead('400',cx-170,cy+80,cx-128,cy+44)
    d.lead('1200',cx-150,cy-86,cx-128,cy-44)
    # getter walls textured (hatched inner)
    c.saveState(); c.setLineWidth(0.6)
    for x in range(cx-130,cx+131,8):
        c.line(x,cy+44,x+4,cy+52); c.line(x,cy-52,x+4,cy-44)
    c.restoreState()
    d.lead('428 / 1230',cx+120,cy+85,cx+90,cy+50)
    # ion trap
    d.box(cx-40,cy-8,cx+40,cy+8,1.1); d.circ(cx,cy,3)
    d.text(cx,cy-22,'ION TRAP',6.5,center=True)
    # heaters 444 on walls
    for x in (cx-110,cx-60,cx+60,cx+110):
        d.box(x-14,cy+52,x+14,cy+60,0.9); d.box(x-14,cy-60,x+14,cy-52,0.9)
    d.lead('444',cx-200,cy-70,cx-110,cy-56)
    # controller
    d.box(cx+175,cy-25,cx+240,cy+25,1.2); d.text(cx+207,cy+4,'SCHEDULE',6.5,center=True); d.text(cx+207,cy-8,'CONTROLLER',6.5,center=True)
    d.lead('446',cx+185,cy+45,cx+210,cy+25)
    d.line((cx+124,cy+56),(cx+207,cy+56),0.8); d.line((cx+207,cy+56),(cx+207,cy+25),0.8)
    d.line((cx+124,cy-56),(cx+170,cy-56),0.8); d.line((cx+170,cy-56),(cx+170,cy-25),0.8); d.line((cx+170,cy-25),(cx+180,cy-25),0.8)
    # CPU core
    d.box(cx-245,cy-25,cx-175,cy+25,1.2); d.text(cx-210,cy+4,'CPU-PLUS-',6.5,center=True); d.text(cx-210,cy-8,'QUBIT CORE',6.5,center=True)
    d.lead('410',cx-240,cy+45,cx-215,cy+25)
    d.arrow((cx-175,cy),(cx-150,cy),0.8)
    d.line((cx-210,cy-25),(cx-210,cy-45),0.8,[3,2]); d.line((cx-210,cy-45),(cx+207,cy-45),0.8,[3,2]); d.line((cx+207,cy-45),(cx+207,cy-25),0.8,[3,2])
    d.lead('448',cx+30,cy-84,cx+40,cy-45)
    
    d.text(306,y0-14,'FIG. 17',12,bold=True,center=True)
    d.text(306,y0-26,'OPTIONAL TRAPPED-ION GETTER REGENERATION (PART 4 AND PART 12)',7.3,center=True)

def fig8(d,y0):
    x0,x1=150,460
    d.box(x0,y0+20,x1,y0+50,1.3); d.text((x0+x1)/2,y0+31,'HOTSPOT INTERFACE',7,center=True)
    d.lead('1300',70,y0+30,x0,y0+35)
    # micropillars
    d.box(x0,y0+50,x1,y0+90,0.8)
    import math
    for x in range(x0+10,x1-5,14):
        c=d.c; c.saveState(); c.setLineWidth(1.0); p=c.beginPath(); p.moveTo(x,y0+50); p.curveTo(x+3,y0+62,x-3,y0+78,x+2,y0+90); c.drawPath(p); c.restoreState()
    d.lead('1310',70,y0+66,x0,y0+70)
    d.lead('1312',490,y0+66,x0+10+14*5+2,y0+70)
    d.box(x0,y0+90,x1,y0+140,1.5); d.text((x0+x1)/2,y0+110,'HIGH-CONDUCTIVITY SPREADING SEED',7,center=True)
    d.lead('1302',70,y0+112,x0,y0+115)
    # fins
    for x in range(x0+15,x1-10,30):
        d.box(x,y0+140,x+8,y0+200,0.9)
    d.line((x0,y0+140),(x1,y0+140),1.2)
    d.lead('1304',490,y0+175,x0+15+30*9+8,y0+175)
    d.box(x0+60,y0+200,x1-60,y0+225,1.1); d.text((x0+x1)/2,y0+208,'THERMAL-TO-ELECTRIC CONVERTER',7,center=True)
    d.lead('1306',70,y0+208,x0+60,y0+212)
    d.box(x0+40,y0+225,x1-40,y0+245,1.1); d.text((x0+x1)/2,y0+231,'COLD-SIDE HEAT REJECTION',7,center=True)
    d.lead('1308',490,y0+232,x1-40,y0+235)
    d.text(306,y0-4,'FIG. 8',12,bold=True,center=True)
    d.text(306,y0-16,'OPTIONAL HEAT-SPREADING SEED STRESS RELIEF (PART 3)',7.3,center=True)

def fig9(d,y0):
    cy=y0+150
    # shutters
    d.box(90,cy-50,130,cy+50,1.3); d.line((110,cy-50),(110,cy+50),2.0)
    d.text(110,cy-64,'SHUTTER A',6.5,center=True)
    d.lead('1400',70,cy+75,110,cy+50)
    d.box(480,cy-50,520,cy+50,1.3); d.line((500,cy-50),(500,cy+50),2.0)
    d.text(500,cy-64,'SHUTTER B',6.5,center=True)
    d.lead('1402',530,cy+75,500,cy+50)
    # turret
    d.circ(305,cy,55,1.4); d.box(280,cy-40,330,cy+40,1.0)
    d.lead('1404',285,cy+85,305,cy+55)
    # cam on turret
    c=d.c; c.saveState(); c.setLineWidth(1.1); p=c.beginPath(); p.moveTo(305+30,cy-20); p.curveTo(350,cy-10,350,cy+25,305+22,cy+30); c.drawPath(p); c.restoreState()
    d.lead('1412',340,cy-90,336,cy-16)
    # pin
    d.box(345,cy+8,470,cy+20,1.2)
    d.lead('1410',400,cy+60,410,cy+20)
    d.arrow((470,cy+14),(480,cy+14),0.9)
    # pin left
    d.box(140,cy-20,262,cy-8,1.2)
    d.arrow((140,cy-14),(130,cy-14),0.9)
    d.lead('1410',190,cy-70,200,cy-20)
    # lead screw platform
    d.box(230,cy-110,380,cy-95,1.0); d.text(305,cy-106,'LEAD-SCREW RISE PLATFORM',6,center=True)
    d.lead('1406',196,cy-104,230,cy-102)
    d.box(400,y0+10,520,y0+35,1.0); d.text(460,y0+19,'MUTUAL-EXCLUSION CUTOUT',6,center=True)
    d.lead('1408',530,y0+18,520,y0+22)
    d.text(306,y0-14,'FIG. 9',12,bold=True,center=True)
    d.text(306,y0-26,'OPTIONAL VAULT BRIDGE OPTICAL INTERLOCK (PART 4)',7.3,center=True)

def fig10(d,y0):
    x0,x1=170,450
    layers=[('2100','FACET SHELL',y0+250,y0+285),
            ('2102','FUNNEL-TRAP SPREADER',y0+210,y0+245),
            ('2106','HARDEN-ON-COMMAND GEL',y0+170,y0+205),
            ('2108','GRADED-STIFFNESS CUSHION',y0+125,y0+165)]
    for num,name,a,b in layers:
        d.box(x0,a,x1,b,1.2); d.text((x0+x1)/2,(a+b)/2-3,name,7,center=True)
    d.poly([(x0,y0+285),(x0+40,y0+300),(x0+80,y0+285),(x0+120,y0+300),(x0+160,y0+285),(x0+200,y0+300),(x0+240,y0+285),(x1,y0+300)],1.0,close=False)
    for num,name,a,b in layers:
        d.lead(num,90,(a+b)/2-3,x0,(a+b)/2)
    d.lead('2104',500,y0+222,x1-20,y0+228)
    d.box(x1-45,y0+215,x1-10,y0+240,0.8)
    d.lead('2110',500,y0+262,x1,y0+267)
    # comfort liner
    d.box(x0,y0+60,x1,y0+115,1.4)
    for x in range(x0+12,x1-10,26):
        c=d.c; c.saveState(); c.setLineWidth(0.9); c.roundRect(x,y0+70,16,35,6,stroke=1,fill=0); c.restoreState()
    d.text((x0+x1)/2,y0+48,'WEARER SIDE',7,center=True)
    d.lead('2112',90,y0+85,x0,y0+88)
    d.lead('2114',500,y0+85,x0+12+26*9+8,y0+88)
    d.text(306,y0-4,'FIG. 10',12,bold=True,center=True)
    d.text(306,y0-16,'OPTIONAL PROTECTIVE BODY ARMOR THERMAL COMFORT LINER (PART 1)',7.3,center=True)

def make_sheet(path, figs, sheet_no, total):
    c=canvas.Canvas(path,pagesize=letter)
    d=D(c)
    for f,y in figs: f(d,y)
    c.showPage(); c.save()

def headers(doc):
    res=[]
    for p in doc:
        hs=[]
        for b in p.get_text('dict')['blocks']:
            for l in b.get('lines',[]):
                for s in l['spans']:
                    if s['bbox'][1]<60 and re.fullmatch(r'\s*\d+/\d+\s*',s['text']): hs.append(s['text'].strip())
        res.append(hs)
    return res

def rebuild(pkt, sheet_maker, figs):
    src=f'{B}/{pkt}/02-{pkt}-DRAWINGS.pdf'
    doc=fitz.open(src)
    old=len(doc); new=old+1
    buf=io.BytesIO(); 
    tmp=f'/workspace/legal/sunday-choices-1641-work/{pkt}-newsheet.pdf'
    sheet_maker(tmp,figs,new,new)
    # remove old header text in top band
    for p in doc:
        rects=[]
        for b in p.get_text('dict')['blocks']:
            for l in b.get('lines',[]):
                for s in l['spans']:
                    if s['bbox'][1]<60 and re.fullmatch(r'\s*\d+/\d+\s*',s['text']): rects.append(fitz.Rect(s['bbox']))
        for r in rects: p.add_redact_annot(r, fill=None)
        if rects: p.apply_redactions(images=0, graphics=0, text=0)
    nd=fitz.open(tmp); doc.insert_pdf(nd); nd.close()
    for i,p in enumerate(doc):
        p.draw_rect(fitz.Rect(240,20,372,56), color=(1,1,1), fill=(1,1,1), width=0)
        nh=f'{i+1}/{new}'
        tw=fitz.get_text_length(nh,fontname='helv',fontsize=10)
        p.insert_text((W/2-tw/2,46),nh,fontname='helv',fontsize=10,color=(0,0,0))
    out=src+'.tmp'
    doc.save(out,deflate=True,garbage=3); doc.close()
    os.chmod(out,0o600); os.replace(out,src)
    chk=fitz.open(src); print(pkt,len(chk),headers(chk)); chk.close()

def s1(path,figs,n,t): make_sheet(path,[(fig15,520),(fig16,285),(fig17,50)],n,t)
def s2(path,figs,n,t): make_sheet(path,[(fig8,420),(fig9,70)],n,t)
def s3(path,figs,n,t): make_sheet(path,[(fig10,380)],n,t)
rebuild('MYSTERIUM-UNF-001',s1,None)
rebuild('MYSTERIUM-UNF-002',s2,None)
rebuild('MYSTERIUM-MIL-001',s3,None)
