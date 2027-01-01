import html
H=html.escape
W,Ht=700,900
def svg(body,fig,title):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{Ht}" viewBox="0 0 {W} {Ht}" font-family="Times New Roman" font-size="14">{body}<text x="{W/2}" y="{Ht-40}" text-anchor="middle" font-size="20" font-weight="bold">FIG. {fig}</text></svg>'
def box(x,y,w,h,lab='',num=None,dash=False,r=0):
    s=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="none" stroke="black" stroke-width="1.5" {"stroke-dasharray=\"6,4\"" if dash else ""}/>'
    if lab: s+=f'<text x="{x+w/2}" y="{y+h/2+5}" text-anchor="middle" font-size="13">{H(lab[:40])}</text>'
    return s
def lead(x1,y1,x2,y2,num):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="black" stroke-width="1"/><text x="{x2+(4 if x2>=x1 else -4)}" y="{y2+5}" text-anchor="{"start" if x2>=x1 else "end"}" font-size="15">{num}</text>'
def line(x1,y1,x2,y2,dash=False,w=1.5): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="black" stroke-width="{w}" {"stroke-dasharray=\"6,4\"" if dash else ""}/>'
def circ(cx,cy,r,dash=False): return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="black" stroke-width="1.5" {"stroke-dasharray=\"5,4\"" if dash else ""}/>'
def arc(cx,cy,r,a1,a2):
    import math
    x1,y1=cx+r*math.cos(math.radians(a1)),cy-r*math.sin(math.radians(a1)); x2,y2=cx+r*math.cos(math.radians(a2)),cy-r*math.sin(math.radians(a2))
    large=1 if (a2-a1)%360>180 else 0
    return f'<path d="M{x1:.1f},{y1:.1f} A{r},{r} 0 {large},0 {x2:.1f},{y2:.1f}" fill="none" stroke="black" stroke-width="1.5"/>'
def generic(fig,title,pl):
    b=box(80,120,540,620,'',dash=True)+f'<text x="90" y="140" font-size="12">host apparatus (incorporated applications)</text>'
    b+=box(230,300,240,110,pl[0][1][:34])+lead(470,320,560,260,pl[0][0])
    if len(pl)>1: b+=box(250,480,200,60,'mode selector C / M / P')+lead(450,500,560,470,pl[1][0])+line(350,410,350,480)
    if len(pl)>2: b+=box(250,620,200,60,'control layer (64/205,084)')+line(350,540,350,620,True)+lead(300,580,170,580,pl[2][0])
    for j,p in enumerate(pl[3:]): b+=box(120,180+j*60,180,40,p[1][:24])+lead(300,200+j*60,560,200+j*60,p[0])
    return svg(b,fig,title)
def k1(fig,pl):  # rack, feet, pads, pieces, wrap
    b=box(220,160,260,480)+''.join(line(220,160+i*80,480,160+i*80) for i in range(1,6))
    for x in (230,450): b+=box(x,640,20,40)+box(x-15,680,50,14)
    b+=lead(240,660,150,700,pl[0][0])+lead(470,687,560,720,pl[1][0])+lead(350,240,560,230,pl[2][0])+box(455,642,10,36,dash=True)+lead(460,660,560,660,pl[3][0])
    return svg(b,fig,'')
def k2(fig,pl):
    b=box(220,160,260,480)+''.join(line(220,160+i*80,480,160+i*80) for i in range(1,6))
    for x in (230,450): b+=box(x,640,20,40)+box(x-15,680,50,14)
    b+=f'<rect x="195" y="140" width="310" height="565" rx="18" fill="none" stroke="black" stroke-width="2" stroke-dasharray="10,5"/>'+lead(505,300,580,300,pl[0][0])
    b+=box(150,110,400,620,'',dash=True)+lead(150,130,100,100,pl[2][0])+lead(350,400,580,420,pl[1][0])
    return svg(b,fig,'')
def k3(fig,pl):
    b=arc(150,300,60,180,360)+lead(150,360,150,420,pl[3][0])
    b+=arc(350,300,60,100,440)+lead(350,232,420,200,pl[1][0])+lead(300,340,250,420,pl[0][0])
    b+=circ(550,300,60)+lead(550,360,550,420,pl[4][0])
    for k in range(3): b+=arc(350,520+k*0,60,100,440) if False else ''
    for i in range(3):
        for j in range(3): b+=arc(230+j*120,700-i*110,48,100,440)
    b+=lead(470,620,560,580,pl[2][0])
    return svg(b,fig,'')
def k4(fig,pl):
    b=box(60,380,120,80,'source')+line(180,420,330,420,w=3)+lead(250,420,250,360,pl[0][0])
    b+=box(330,300,280,250,'',dash=True)+lead(610,320,650,280,pl[2][0])
    b+=box(360,330,100,70,'GPU')+box(480,330,100,70,'CPU')+box(360,450,100,70,'HBM')+box(480,450,100,70,'ISA')
    b+=lead(410,365,300,250,pl[1][0])+lead(530,485,640,600,pl[3][0])
    b+=box(60,640,120,60,'source')+box(220,640,80,60,'store')+box(330,640,80,60,'feed')+box(450,640,120,60,'part')+line(180,670,220,670)+line(300,670,330,670)+line(410,670,450,670)
    b+='<text x="60" y="625" font-size="12">prior arrangement (not claimed): store and feed in the path</text>'
    return svg(b,fig,'')
def k5(fig,pl):
    b=line(60,300,330,300,w=3)+'<text x="70" y="290" font-size="12">light-only section</text>'
    for i in range(6): b+=circ(360+i*45,300,18)
    b+=lead(200,300,200,240,pl[0][0])+'<text x="360" y="345" font-size="12">stacked-cup section</text>'
    for i in range(6): b+=circ(120+i*45,480,18)
    b+=lead(200,500,200,560,pl[1][0])+'<text x="120" y="450" font-size="12">no-light case</text>'
    for i in range(6): b+=circ(420+i*20,480,7)
    b+=lead(480,488,560,560,pl[2][0])
    b+=f'<polygon points="300,680 340,700 300,720" fill="none" stroke="black" stroke-width="1.5"/>'+line(340,680,340,720)+line(250,700,300,700)+line(340,700,400,700)+lead(320,700,420,760,pl[3][0])
    return svg(b,fig,'')
def k6(fig,pl):
    b=box(80,200,160,100)+f'<polygon points="300,250 330,200 390,200 420,250 390,300 330,300" fill="none" stroke="black" stroke-width="1.5"/>'+box(460,200,200,100,r=50)+lead(560,300,560,360,pl[0][0])
    import math
    for k in range(5):
        a=math.radians(90+72*k); b+=circ(350+80*math.cos(a),560-80*math.sin(a),40)
    b+=circ(350,560,40,True)+lead(350,560,520,620,pl[1][0])
    return svg(b,fig,'')
def k7(fig,pl):
    b=''.join(circ(200+i*30+(j%2)*15,300+j*26,12) for i in range(10) for j in range(4))+lead(500,320,580,300,pl[2][0])
    b+=line(150,520,560,520)+''.join(line(150+i*20,520,160+i*20,540) for i in range(21))+line(150,540,560,540)+lead(560,530,610,560,pl[0][0])
    b+=box(260,640,180,60,'predictor')+line(350,640,350,420,True)+lead(440,670,560,700,pl[1][0])
    return svg(b,fig,'')
def assembly(fig):
    steps=['choose host apparatus','choose C / M / P mode','fit primary element','connect control-layer link','run tests / models to size','keep every lesser mode that passes']
    b=''
    for i,s in enumerate(steps):
        b+=box(200,110+i*115,300,70,f'{i+1}. {s}')
        if i: b+=line(350,110+i*115-45,350,110+i*115)
    return svg(b,fig,'')
SPECIAL={'K1':k1,'K2':k2,'K3':k3,'K4':k4,'K5':k5,'K6':k6,'K7':k7}
def wrap2(t,n=24):
    w=t.split(); a=''; b=''
    for x in w:
        if len(a)+len(x)+1<=n and not b: a=(a+' '+x).strip()
        elif len(b)+len(x)+1<=n: b=(b+' '+x).strip()
    return a,b
def group(fig,pl):
    b=box(220,90,260,60,'host feature (named in text)')+line(350,150,350,190)+line(40,190,370,190)
    for k,(num,lab,_,_) in enumerate(pl):
        col=k%2; row=k//2; x=60+col*330; y=215+row*100
        b+=line(x-20,190,x-20,y+31)+line(x-20,y+31,x,y+31)
        b+=f'<rect x="{x}" y="{y}" width="260" height="62" fill="none" stroke="black" stroke-width="1.5"/>'
        l1,l2=wrap2(lab)
        b+=f'<text x="{x+130}" y="{y+27}" text-anchor="middle" font-size="13">{H(l1)}</text><text x="{x+130}" y="{y+47}" text-anchor="middle" font-size="13">{H(l2)}</text>'
        lx=x+260 if col==0 else x+260
        b+=f'<line x1="{x+240}" y1="{y+62}" x2="{x+266}" y2="{y+80}" stroke="black" stroke-width="1"/><text x="{x+274}" y="{y+88}" font-size="14">{num}</text>'
    b+='<text x="350" y="830" text-anchor="middle" font-size="12">each module is a selectable mode of its host; lesser modes kept</text>'
    return svg(b,fig,'')
