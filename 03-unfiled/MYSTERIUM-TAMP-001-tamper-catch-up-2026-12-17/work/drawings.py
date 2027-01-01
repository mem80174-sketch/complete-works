
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import cm
import math,sys
TOTAL=4
W,H=letter; L,R,T,B=2.5*cm,1.5*cm,2.5*cm,1.0*cm
def frame(c,t,s,n):
    c.setFont('Helvetica-Bold',16); c.drawCentredString(W/2,H-T-6,t)
    c.setFont('Helvetica',8); c.drawString(L,B+4,'Docket MYSTERIUM-TAMP-001'); c.drawRightString(W-R,B+4,'SHEET %d OF %d'%(s,n))
def lead(c,x,y,tx,ty,t):
    c.setLineWidth(0.7); c.line(x,y,tx,ty); c.setFont('Helvetica-Bold',9); c.drawString(tx+(3 if tx>=x else -22),ty-3,t)
def box(c,x,y,w,h,t,fs=7.5):
    c.setLineWidth(1); c.rect(x,y,w,h); c.setFont('Helvetica',fs)
    ls=t.split('\n')
    for i,l in enumerate(ls): c.drawCentredString(x+w/2,y+h/2+(len(ls)/2-i-0.8)*(fs+1.5),l)
def arrow(c,x1,y1,x2,y2):
    c.setLineWidth(0.9); c.line(x1,y1,x2,y2); a=math.atan2(y2-y1,x2-x1); s=5
    p=c.beginPath(); p.moveTo(x2,y2); p.lineTo(x2-s*math.cos(a-0.4),y2-s*math.sin(a-0.4)); p.lineTo(x2-s*math.cos(a+0.4),y2-s*math.sin(a+0.4)); p.close(); c.drawPath(p,fill=1,stroke=0)
def fig1(c):
    frame(c,'FIG. 1',1,TOTAL); c.setFont('Helvetica',9); c.drawCentredString(W/2,H-T-22,'SECTION OF A PROTECTED UNIT 100 WITH A POTTED SENSITIVE CORE')
    x0,y0=L+40,H/2-120; w,h=W-L-R-80,300
    c.setLineWidth(3); c.rect(x0,y0,w,h); c.setLineWidth(1)
    c.setDash(2,2); c.rect(x0+6,y0+6,w-12,h-12); c.setDash()
    bx,by,bw,bh=x0+60,y0+60,w-120,14; c.rect(bx,by,bw,bh)
    fx,fy,fw,fh=x0+110,by+bh,w-220,120; c.setLineWidth(2); c.rect(fx,fy,fw,fh); c.setLineWidth(1)
    import random; random.seed(3)
    for i in range(160):
        px=fx+4+random.random()*(fw-8); py=fy+4+random.random()*(fh-8)
        if fx+fw/2-45<px<fx+fw/2+45 and py>fy+fh-34: continue
        c.circle(px,py,0.9 if i%2 else 1.6,fill=1 if i%2 else 0)
    cx,cy,cw,ch=fx+fw/2-40,fy+10,80,50; c.setFillColorRGB(0.85,0.85,0.85); c.rect(cx,cy,cw,ch,fill=1); c.setFillColorRGB(0,0,0)
    c.rect(fx+fw/2-45,fy+fh-30,90,30)
    for k in range(2):
        c.setDash(1,1 if k==0 else 2); c.rect(cx-10-k*8,cy-6-k*4,cw+20+k*16,ch+22+k*8); c.setDash()
    c.rect(fx+fw/2-55,fy+fh,110,18)
    c.rect(bx+8,by-16,40,16)
    c.rect(x0+w-60,y0+h-8,40,12,fill=0)
    lead(c,x0+w,y0+h/2+60,x0+w+20,y0+h/2+60,'144'); lead(c,x0+w-6,y0+h/2,x0+w+20,y0+h/2,'146')
    lead(c,cx+cw/2,cy+ch/2,x0-10,cy+ch/2+60,'102'); lead(c,fx+30.5,fy+64.0,x0-10,fy+60,'104')
    lead(c,fx+28.7,fy+36.7,x0-10,fy+20,'106'); lead(c,fx+20.8,fy+93.7,x0-10,fy+110,'108')
    lead(c,fx+fw,fy+40,x0+w+20,fy+40,'110'); lead(c,fx+fw/2+45,fy+fh-15,x0+w+20,fy+fh-10,'112')
    lead(c,cx+cw+18,cy+20,x0+w+20,cy+10,'114'); lead(c,bx+28,by-8,bx+28-40,y0-20,'142')
    lead(c,x0+w-40,y0+h+4,x0+w-40,y0+h+30,'136')
    c.setFont('Helvetica',7); c.drawString(fx+fw/2-50,fy+fh+5,'HEAT SINK / COLD PLATE')
    c.drawString(x0,y0-50,'Dots: fillers 106 (filled) and 108 (open). Dashed rings: two-layer trace 114, half-pitch offset.')
def fig2(c):
    frame(c,'FIG. 2',2,TOTAL); c.setFont('Helvetica',9); c.drawCentredString(W/2,H-T-22,'TAMPER DETECTOR AND RESPONSE')
    x0=L+10; top=H-T-50
    box(c,W/2-90,top-110,180,80,'SECURE ELEMENT 116\nTAMPER-DETECT INPUTS 118\nKEY STORE 122\nSTORED KEY 120')
    sens=['TRACE 114','LIGHT 126','PRESSURE 128','SEAL BREAK 130','TEMPERATURE 132','VOLTAGE / CLOCK 134']
    for i,t in enumerate(sens):
        y=top-20-i*30; box(c,x0,y-20,110,22,t); arrow(c,x0+110,y-9,W/2-90,top-70)
    box(c,W-R-130,top-50,120,30,'STORED-ENERGY\nSOURCE 124'); arrow(c,W-R-130,top-35,W/2+90,top-55)
    box(c,W-R-130,top-100,120,30,'EVENT LOG 138'); arrow(c,W/2+90,top-90,W-R-130,top-85)
    box(c,W-R-130,top-150,120,30,'HOST CONTROLLER\n140'); arrow(c,W/2+90,top-100,W-R-130,top-135)
    box(c,W-R-130,top-200,120,30,'SERVICE PORT 148')
    c.setLineWidth(0.9); c.line(W-R-130,top-185,W/2+40,top-185); c.line(W/2+40,top-185,W/2+40,top-110)
    arrow(c,W/2+40,top-120,W/2+40,top-110)
    steps=['S1 MONITOR INPUTS','S2 EVENT ON AN INPUT?','S3 QUALIFY AND DEBOUNCE (DROP / VIBRATION IGNORED)','S4 ERASE STORED KEY 120 (OVERWRITE, REMOVE POWER)','S5 LATCH ENTRY IN EVENT LOG 138','S6 REFUSE BOOT UNTIL OWNER RE-KEY AT SERVICE PORT 148']
    y=top-260
    for i,t in enumerate(steps):
        box(c,W/2-150,y-i*55,300,32,t); 
        if i: arrow(c,W/2,y-i*55+55,W/2,y-i*55+32)
    c.setFont('Helvetica',7); c.drawString(W/2+155,y-55+16,'NO: BACK TO S1')
FIGS_EXTRA=True
if __name__=='__main__':
    from drawings_extra import fig3,fig4
    c=canvas.Canvas(sys.argv[1],pagesize=letter); fig1(c); c.showPage(); fig2(c); c.showPage(); fig3(c); c.showPage(); fig4(c); c.showPage(); c.save()

