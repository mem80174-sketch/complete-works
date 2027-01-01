from drawings import *
def hlead(c,x,y,tx,t):
    c.setLineWidth(0.6); c.line(x,y,tx,y); c.setFont('Helvetica-Bold',9); c.drawString(tx+3,y-3,t)
def slab(c,x0,y,w,h,t,dx=16,dy=8):
    c.setLineWidth(1)
    p=c.beginPath(); p.moveTo(x0,y); p.lineTo(x0+dx,y+dy); p.lineTo(x0+w+dx,y+dy); p.lineTo(x0+w,y); p.close(); c.drawPath(p,stroke=1,fill=0)
    c.rect(x0,y-h,w,h)
    q=c.beginPath(); q.moveTo(x0+w,y-h); q.lineTo(x0+w+dx,y-h+dy); q.lineTo(x0+w+dx,y+dy); c.drawPath(q,stroke=1,fill=0)
    c.setFont('Helvetica',7); c.drawCentredString(x0+w/2,y-h/2-2.5,t)
def fig3(c):
    frame(c,'FIG. 3',3,TOTAL); c.setFont('Helvetica',9); c.drawCentredString(W/2,H-T-22,'EXPLODED ASSEMBLY OF THE POTTED SECURE CORE IN THE PROTECTED UNIT 100')
    x0=L+40; w=330
    items=[
     ('HEAT SINK / COLD PLATE (OPEN, SERVICEABLE)',None),
     ('TAMPER-EVIDENT SEAL 136 OVER LID SEAM; SEAL-BREAK SENSOR 130','136'),
     ('SHELL 144, TOP PART, WITH SHELL-WALL LOOP 146','144'),
     ('FRAME 110, HEAT WINDOW 112, POTTING COMPOUND 104, FILLERS 106, 108','110'),
     ('TAMPER TRACE 114, LAYER 2 (OFFSET BY HALF A PITCH)','114'),
     ('SENSITIVE CORE 102: SECURE ELEMENT 116, KEY STORE 122, SENSORS','102'),
     ('TAMPER TRACE 114, LAYER 1','114'),
     ('STORED-ENERGY SOURCE 124 BESIDE THE CORE','124'),
     ('BOARD; CONNECTOR AREA 142 LEFT OPEN','142'),
     ('SHELL 144, BOTTOM PART, WITH SERVICE PORT 148','144'),
    ]
    top=H-T-56; step=52
    ys=[top-i*step for i in range(len(items))]
    for (t,n),y in zip(items,ys):
        slab(c,x0,y,w,24,t)
        if n: hlead(c,x0+w+16,y-12,x0+w+44,n)
    c.setDash(4,3); c.setLineWidth(0.7); c.line(x0+w/2,ys[-1]-36,x0+w/2,ys[0]+14); c.setDash()
    c.setFont('Helvetica',7.5); c.drawCentredString(W/2,ys[-1]-52,'ASSEMBLY AXIS. PARTS GO TOGETHER FROM THE BOTTOM UP, IN THE ORDER OF STEPS 1 TO 8.')
    c.setFont('Helvetica',7); c.drawCentredString(W/2,ys[-1]-64,'OPEN PARTS (FANS, FILTERS, PUMPS, CELLS, VALVES, FINS, PORTS) STAY OUTSIDE THE FRAME 110.')
    c.drawCentredString(W/2,ys[-1]-76,'STEP 8: TEST; LATER OWNER SERVICE AND RE-KEY ONLY THROUGH THE SERVICE PORT 148.')
    c.setFont('Helvetica',7)
    c.drawCentredString(W/2,ys[-1]-92,'STEP 1 PREPARE SHELL 144 AND LOOP 146; STEP 2 MOUNT CORE 102 AND FRAME 110; STEP 3 LAY TRACE 114;')
    c.drawCentredString(W/2,ys[-1]-102,'STEP 4 FIT SENSORS AND SOURCE 124, LOAD KEY 120; STEP 5 WIRE INPUTS 118; STEP 6 POUR COMPOUND 104;')
    c.drawCentredString(W/2,ys[-1]-112,'STEP 7 CLOSE SHELL 144, FIT SEALS 136, ARM; FULL WORDING IN THE ASSEMBLY STEPS OF THE SPECIFICATION.')
def serp(c,x,y,w,rows,pitch,dash=None):
    c.setLineWidth(0.9)
    if dash: c.setDash(*dash)
    p=c.beginPath(); yy=y; p.moveTo(x,yy); left=False
    for i in range(rows):
        p.lineTo(x+w if not left else x, yy)
        if i<rows-1:
            yy2=yy+pitch; p.lineTo(x+w if not left else x, yy2); yy=yy2
        left=not left
    c.drawPath(p,stroke=1,fill=0); c.setDash()
def fig4(c):
    frame(c,'FIG. 4',4,TOTAL); c.setFont('Helvetica',9); c.drawCentredString(W/2,H-T-22,'TWO-LAYER TAMPER TRACE 114 WITH HALF-PITCH OFFSET, AND THE ASSEMBLY AND SERVICE SEQUENCE')
    x,y,w,h=L+40,H-T-250,210,170
    c.setLineWidth(1); c.rect(x,y,w,h)
    serp(c,x+12,y+12,w-24,8,18)
    serp(c,x+12,y+12+9,w-24,8,18,dash=(2,2))
    c.setFont('Helvetica',8); c.drawCentredString(x+w/2,y-14,'FIG. 4A  TRACE LAYERS (LAYER 2 DASHED)')
    hlead(c,x+w,y+h-20,x+w+16,'114')
    tx=x+w+50
    c.setFont('Helvetica',7.5)
    notes=['Solid lines: layer 1 of the trace 114.','Dashed lines: layer 2, on a second film or','side, with its runs offset by half a pitch','from the runs of layer 1.','Line width 0.15 mm and pitch 0.15 mm','[ASSUMED]; line plus space 0.3 mm','[DERIVED], so a drill of 0.3 mm or more','that crosses a layer cuts or shorts a run.']
    for i,t in enumerate(notes): c.drawString(tx,y+h-20-i*12,t)
    sx=L+10; top=y-60
    steps=[
     ('A1','PREPARE SHELL 144; LAY SHELL-WALL LOOP 146; CLEAN BOARD'),
     ('A2','MOUNT SENSITIVE CORE 102; PLACE FRAME 110; KEEP HEAT WINDOW 112 AND CONNECTOR AREA 142 OPEN'),
     ('A3','LAY TAMPER TRACE 114 LAYER 1, THEN LAYER 2 OFFSET BY HALF A PITCH'),
     ('A4','FIT SENSORS 126, 128, 130, 132, 134 AND STORED-ENERGY SOURCE 124; LOAD STORED KEY 120'),
     ('A5','WIRE TRACE 114, LOOP 146 AND SENSORS TO TAMPER-DETECT INPUTS 118 OF SECURE ELEMENT 116'),
     ('A6','MIX COMPOUND 104 WITH FILLERS 106, 108; POUR OR DISPENSE INTO FRAME 110; CURE'),
     ('A7','CLOSE SHELL 144; FIT TAMPER-EVIDENT SEALS 136; ARM DETECTOR; RUN DROP AND TAMPER TESTS'),
     ('A8','IN SERVICE: EVENT ERASES KEY 120 AND LOGS IN 138; OWNER RE-KEYS ONLY AT SERVICE PORT 148'),
    ]
    for i,(k,t) in enumerate(steps):
        yy=top-i*42
        box(c,sx,yy-28,W-L-R-20,30,'')
        c.setFont('Helvetica-Bold',8); c.drawString(sx+6,yy-16,k)
        c.setFont('Helvetica',6.6); c.drawString(sx+28,yy-16,t)
        if i: arrow(c,W/2,yy+14,W/2,yy+2)
