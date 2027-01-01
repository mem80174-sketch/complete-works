#!/usr/bin/env python3
"""Black-and-white patent-style drawings for PPA-14 (translator). Private. Not filed."""
import os, html
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'svg')
N=13
FS=15
def esc(t): return html.escape(t)
class S:
    def __init__(s,n): s.n=n; s.e=[]
    def box(s,x,y,w,h,label,ref=None,dash=False,r=0,fs=FS):
        d=' stroke-dasharray="7,5"' if dash else ''
        s.e.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="white" stroke="black" stroke-width="2"{d}/>')
        lines=label.split('\n'); lh=fs+3; y0=y+h/2-(len(lines)-1)*lh/2+fs/3
        for i,l in enumerate(lines):
            s.e.append(f'<text x="{x+w/2}" y="{y0+i*lh}" font-size="{fs}" text-anchor="middle">{esc(l)}</text>')
        if ref: s.ref(x+w-4,y-6,ref,anchor='end')
    def circ(s,cx,cy,r,label,ref=None):
        s.e.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="white" stroke="black" stroke-width="2"/>')
        lines=label.split('\n'); lh=FS+3; y0=cy-(len(lines)-1)*lh/2+FS/3
        for i,l in enumerate(lines): s.e.append(f'<text x="{cx}" y="{y0+i*lh}" font-size="{FS}" text-anchor="middle">{esc(l)}</text>')
        if ref: s.ref(cx+r+4,cy-r,ref,anchor='start')
    def diamond(s,cx,cy,w,h,label,ref=None):
        pts=f"{cx},{cy-h/2} {cx+w/2},{cy} {cx},{cy+h/2} {cx-w/2},{cy}"
        s.e.append(f'<polygon points="{pts}" fill="white" stroke="black" stroke-width="2"/>')
        lines=label.split('\n'); lh=FS+3; y0=cy-(len(lines)-1)*lh/2+FS/3
        for i,l in enumerate(lines): s.e.append(f'<text x="{cx}" y="{y0+i*lh}" font-size="{FS}" text-anchor="middle">{esc(l)}</text>')
        if ref: s.ref(cx+w/2+4,cy-h/2+10,ref,anchor='start')
    def line(s,x1,y1,x2,y2,arrow=True,dash=False,w=2):
        d=' stroke-dasharray="7,5"' if dash else ''
        m=' marker-end="url(#a)"' if arrow else ''
        s.e.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="black" stroke-width="{w}"{d}{m}/>')
    def poly(s,pts,arrow=True,dash=False):
        d=' stroke-dasharray="7,5"' if dash else ''
        m=' marker-end="url(#a)"' if arrow else ''
        p=' '.join(f'{a},{b}' for a,b in pts)
        s.e.append(f'<polyline points="{p}" fill="none" stroke="black" stroke-width="2"{d}{m}/>')
    def text(s,x,y,t,anchor='middle',fs=FS,it=False):
        st=' font-style="italic"' if it else ''
        s.e.append(f'<text x="{x}" y="{y}" font-size="{fs}" text-anchor="{anchor}"{st}>{esc(t)}</text>')
    def ref(s,x,y,t,anchor='middle'):
        s.e.append(f'<text x="{x}" y="{y}" font-size="16" font-weight="bold" text-anchor="{anchor}">{esc(t)}</text>')
    def raw(s,t): s.e.append(t)
    def save(s,fig):
        body='\n'.join(s.e)
        svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="8.5in" height="11in" viewBox="0 0 816 1056" font-family="Arial, Helvetica, sans-serif">
<defs><marker id="a" markerWidth="10" markerHeight="8" refX="9" refY="4" orient="auto"><path d="M0,0 L10,4 L0,8 z" fill="black"/></marker></defs>
<rect width="816" height="1056" fill="white"/>
<text x="408" y="60" font-size="16" text-anchor="middle">{s.n}/{N}</text>
{body}
<text x="408" y="1000" font-size="26" font-weight="bold" text-anchor="middle">FIG. {fig}</text>
</svg>'''
        p=os.path.join(OUT,f'FIG-{fig:02d}.svg'); open(p,'w').write(svg); os.chmod(p,0o600)

# FIG 1 overall system
s=S(1)
s.box(310,110,200,60,'Application\n(existing platform code)','102')
s.box(110,260,180,110,'Vendor side\n(existing-platform\npath)','104')
s.box(320,240,180,150,'Sealed matching\nzone\n(blocked from\nboth sides)','108',dash=True)
s.box(530,260,180,110,'Native side\n(inventor\'s own\n"pure" path)','106')
s.box(310,480,200,70,'Processor\n(GPU / CPU / accelerator)','110')
s.box(530,640,180,80,'Unlock servers','112')
s.box(530,770,180,70,'List of vendor-side\nitems','114')
s.line(410,170,200,258); s.line(290,315,318,315); s.line(500,315,528,315); s.line(530,330,502,330)
s.line(620,370,470,478); s.line(200,370,350,478,dash=True)
s.line(620,638,620,372); s.line(620,770,620,722)
s.line(410,478,410,172)
s.text(408,600,'enc. in → match → enc. out',fs=14,it=True)
s.save(1)

# FIG 2 tier ladder
s=S(2)
y=120
bands=[('TOP TIERS (≥3)','Full native platform · Translator','216','206'),('UPPER MIDDLE','Tool (mid-level companies)','214',None),('MIDDLE TIERS (≥4)','Test kits (PC "elite" users)\nfirst middle tier free','212','204'),('BOTTOM TIERS (≥2)','Starter hybrid + free pure · Guide\nfree','210','202')]
for i,(b,t,r1,r2) in enumerate(bands):
    yy=y+i*150
    s.box(110,yy,330,120,b+'\n'+t,r1)
    if r2: s.ref(100,yy+60,r2,anchor='end')
# share bars
for i in range(4):
    yy=y+i*150+20; v=[0.15,0.35,0.6,0.85][i]
    s.raw(f'<rect x="500" y="{yy}" width="200" height="30" fill="white" stroke="black" stroke-width="2"/>')
    s.raw(f'<rect x="500" y="{yy}" width="{200*v}" height="30" fill="url(#h)" stroke="black" stroke-width="2"/>')
    s.raw(f'<rect x="500" y="{yy+40}" width="200" height="30" fill="white" stroke="black" stroke-width="2"/>')
    s.raw(f'<rect x="500" y="{yy+40}" width="{200*(1-v)}" height="30" fill="white" stroke="black" stroke-width="2" stroke-dasharray="4,3"/>')
s.raw('<defs><pattern id="h" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="8" stroke="black" stroke-width="2"/></pattern></defs>')
s.text(600,108,'native share (hatched) 222',fs=14); s.text(600,740,'vendor share (dashed) 220',fs=14)
s.line(470,700,470,130); s.text(470,760,'tier rises',fs=14)
s.box(110,790,330,70,'Region gate (worldwide /\ndomestic / by agreement)','218')
s.text(600,800,'(bar lengths illustrative only,',fs=13,it=True); s.text(600,818,'not measured values)',fs=13,it=True)
s.ref(108,104,'200',anchor='start')
s.save(2)

# FIG 3 flow
s=S(3)
steps=[('302','Start on vendor path'),('304','Native path lines up in parallel,\nencrypted'),('306','Encrypt known values; shield\nvendor path from coders'),('308','Request unlock from owner servers')]
yy=100
for r,t in steps:
    s.box(230,yy,360,62,t,r); s.line(410,yy+62,410,yy+92); yy+=92
s.diamond(410,yy+55,300,110,'Unlock granted\nfor this tier?','310'); 
s.line(410,yy+110,410,yy+150); s.text(425,yy+135,'yes',anchor='start')
s.poly([(260,yy+55),(160,yy+55),(160,yy-300+10)]); s.text(175,yy+45,'no: stay on',anchor='start',fs=13); s.text(175,yy+62,'vendor path',anchor='start',fs=13)
yy+=150
s.box(230,yy,360,62,'Enable native portions for tier;\ndecrypt only what is needed; run','312'); s.line(410,yy+62,410,yy+92); yy+=92
s.box(230,yy,360,62,'Application switched over to\nnative platform','314')
s.save(3)

# FIG 4 keys
s=S(4)
s.box(110,120,600,90,'Vendor side (402)  →  encrypted entry','402')
s.box(110,700,600,90,'Native side (404)  →  encrypted entry','404')
s.box(150,280,520,350,'','108',dash=True); s.text(410,305,'Sealed matching zone',fs=16)
def key(x,y,flip,ref,rb):
    s.raw(f'<circle cx="{x}" cy="{y}" r="28" fill="white" stroke="black" stroke-width="2"/>')
    s.raw(f'<rect x="{x+28}" y="{y-8}" width="200" height="16" fill="white" stroke="black" stroke-width="2"/>')
    for i in range(5):
        tx=x+60+i*36; ty=y+8 if not flip else y-8-26
        s.raw(f'<rect x="{tx}" y="{ty}" width="22" height="26" fill="white" stroke="black" stroke-width="2"/>')
    s.ref(x-36,y+5,ref,anchor='end')
    s.ref(x+60+4*36+40, y+30 if not flip else y-30, rb, anchor='start')
key(220,380,False,'406','412'); key(220,520,True,'408','412')
s.text(410,470,'teeth (410) unlock in zone and mesh',fs=14,it=True)
s.line(410,210,410,340); s.line(410,700,410,560)
s.text(410,660,'1, 2, 3 or more keys; x-axis / y-axis; any 2 of 3',fs=14)
s.save(4)

# FIG 5 relay & alternatives
s=S(5)
st=[('502','Vendor item enters zone'),('504','Wipe to placeholder 0s/1s'),('506','Native side takes over\nonly after wipe completes'),('508','Previous vendor item erased'),('510','Continue to application')]
yy=100
for r,t in st:
    s.box(110,yy,300,60,t,r)
    if r!='510': s.line(260,yy+60,260,yy+85)
    yy+=85
s.ref(110,90,'500',anchor='start')
s.box(470,100,250,90,'Bypass: sides\nconnect directly','520')
s.box(470,240,250,110,'Thin wall: codes\nencrypt on passing;\nsides stay apart','530')
s.box(470,400,250,110,'Shoot-through: fire at\nspeeds/lengths; swap\nwhile encoded','540')
s.box(470,560,250,90,'Volleys: shielded,\nmoving; prism bounce','542')
s.raw('<line x1="440" y1="90" x2="440" y2="680" stroke="black" stroke-width="1" stroke-dasharray="3,4"/>')
s.text(595,700,'alternatives',fs=14,it=True)
s.save(5)

# FIG 6 rounding
s=S(6)
s.box(300,110,220,70,'Exact value','606')
s.box(110,280,260,90,'Vendor side receives\nrounded total','602')
s.box(450,280,260,90,'Native side keeps\nwhole difference','604')
s.line(380,180,250,278); s.line(440,180,580,278)
s.box(250,460,320,80,'Exact = vendor result +\nretained difference')
s.line(240,370,330,458); s.line(580,370,490,458)
s.box(110,620,600,70,'Padding = vendor-side rounding; next slot only, or one side of a split')
s.box(250,760,320,80,'Zero-and-restamp variant:\nall values to 0, restamp','610')
s.ref(108,100,'600',anchor='start')
s.save(6)

# FIG 7 routing
s=S(7)
s.circ(410,130,30,'in')
lv=[(410,130)]
pts=[[(250,250),(570,250)],[(170,370),(330,370),(490,370),(650,370)]]
for a,b in [((410,160),(250,232)),((410,160),(570,232))]: s.line(*a,*b)
for (x,y) in pts[0]: s.circ(x,y,18,'')
for i,(x,y) in enumerate(pts[1]):
    px,py=pts[0][i//2]; s.line(px,py+18,x,y-18); s.circ(x,y,18,'')
s.poly([(268,250),(410,215),(552,250)],arrow=False,dash=True)
s.ref(415,205,'704',anchor='start'); s.ref(195,240,'702',anchor='end'); s.text(200,262,'tag',fs=12)
s.ref(110,140,'700',anchor='start')
s.box(110,470,280,70,'Short path: faster /\ncommon items','706')
s.box(430,470,280,70,'Long path: the rest','708')
s.box(110,580,600,60,'Assigned delays so items arrive correctly','710')
s.box(110,690,380,110,'Shadow command table\n(no fixed upper size)\nshort commands at once','712')
s.box(530,690,180,110,'Timers by\nsensitivity;\nexpire / return','714')
s.line(490,745,528,745)
s.line(250,420,250,468); s.line(570,420,570,468)
s.save(7)

# FIG 8 brains
s=S(8)
for i,x in enumerate([200,410,620]): s.circ(x,150,50,f'Main\nbrain {i+1}')
s.ref(700,100,'800',anchor='start')
s.box(160,260,500,90,'Shared job area (sphere / Venn / boxes)','802')
for x in [200,410,620]: s.line(x,200,x if x!=410 else 410,258)
for i in range(5):
    s.box(130+i*115,420,90,60,f'unit','804' if i==0 else None)
    s.line(410,350,175+i*115,418)
s.text(410,505,'units filter back when idle; high priority stays with main brains',fs=13,it=True)
s.box(110,560,190,80,'Observer brain\n(view only,\nlearns)','806')
s.box(320,560,190,80,'Sub-observer\nbrains','808')
s.box(530,560,180,80,'Temporary\nshadow brains','810')
s.line(205,560,205,202,dash=True)
s.box(110,720,330,90,'Job router: strength of task\n+ or × duration','812')
s.box(500,720,210,90,'Box (no longer idle,\nkept separate)','814')
s.line(440,765,498,765)
s.text(408,860,'main brains: 3, 2 or 1 by which does better',fs=14)
s.save(8)

# FIG 9 layers
s=S(9)
L=[('5','Runtime / driver'),('6','Hardware floor'),('4','Compiler'),('1','Applications'),('2','Libraries'),('3','Language')]
yy=110
for i,(n,t) in enumerate(L):
    s.box(150,yy,330,70,f'Layer {n}: {t}')
    s.box(500,yy+10,200,50,'speed · accuracy · encryption\nsafety · privacy · hack-proof',fs=11)
    if i<5: s.line(315,yy+70,315,yy+105)
    s.poly([(150,yy+35),(115,yy+35),(115,yy+20)],arrow=True,dash=True)
    yy+=105
s.ref(150,100,'900',anchor='start'); s.text(108,yy+20,'bounce back (902)',anchor='start',fs=14)
s.text(410,yy+60,'priority top down: 5, 6, 4, 1, 2, 3; check order tailored per task',fs=14)
s.save(9)

# FIG 10 instruction handling
s=S(10)
s.box(300,100,220,60,'Incoming item')
s.box(110,230,180,90,'Too big:\nsplit into\nequal parts','1002')
s.box(320,230,180,90,'Too small:\ngrow to correct\nbit size','1004')
s.box(530,230,180,90,'Not a number:\nname by a code;\ncorrect rounder','1006')
for x in [200,410,620]: s.line(410,160,x,228)
s.box(110,420,280,110,'Compare-and-jump:\nlower / equal / higher\n→ jump line of code','1008')
s.box(430,420,280,110,'Store / load to memory\nand cloud; then +, −, ×, ÷\nor convert to a code','1010')
s.box(110,620,600,70,'÷0 → 0 in one embodiment, or another value if tested better')
s.box(110,740,600,70,'Passed on as native or as the application\'s')
s.save(10)

# FIG 11 clouds
s=S(11)
s.box(300,110,220,80,'Memory','1100')
s.box(300,280,220,80,'Sealed cloud copy','1102')
s.line(410,190,410,278); s.line(430,278,430,192,dash=True); s.text(440,240,'fallback load',anchor='start',fs=13)
for i,(t,r) in enumerate([('Personal\nsafe cloud','1104'),('Buyer cloud\n(by tier / free)','1106'),('Third-party cloud\n(tiers; C/M/P)','1108'),('Temporary\nclouds','1110')]):
    x=110+i*155; s.box(x,480,140,90,t,r); s.line(410,360,x+70,478)
s.save(11)

# FIG 12 coder view
s=S(12)
s.box(110,110,600,60,'What a coder sees')
s.box(110,220,260,300,'Vendor parts\n(visible)','1204')
for i in range(4):
    s.box(420+(i%2)*150,220+(i//2)*160,130,130,'locked\nroom' if i!=2 else 'feigned\nroom','1202' if i==0 else ('1208' if i==2 else None))
s.box(110,620,600,110,'Shield on the wire: keyed encasing → shuffle / swap →\nfeigned items → run / decrypt only what is needed','1206')
s.save(12)

# FIG 13 processor flow + hook
s=S(13)
s.box(110,120,260,80,'Vendor or application\ninstructions','1302')
s.box(450,120,260,80,'Inventor\'s chips','1300')
s.line(370,160,448,160)
s.box(110,290,260,90,'Native instructions to\nvendor side, encrypted','1304')
s.box(450,290,260,90,'Shadow copies of both\nplatforms, encrypted','1306')
s.line(580,200,240,288); s.line(580,200,580,288)
s.box(250,450,320,70,'Vendor instruction → native answer')
s.line(240,380,360,448); s.line(580,380,460,448)
s.box(110,640,260,90,'Lowest hybrid','1310')
s.box(450,640,260,90,'Existing frameworks\nand applications','1312')
s.line(370,685,448,685)
s.save(13)
print('ok')
