import io,subprocess,re,sys
from PIL import Image, ImageDraw
from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas as rlc
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import cm
from reportlab.lib.utils import ImageReader
TOTAL=int(sys.argv[2]) if len(sys.argv)>2 else 22
DOCK='MYSTERIUM-HX6-002'
W='/workspace/legal/MYSTERIUM-HX6-002-console-follow-on-2026-12-17/work/'
pw,ph=letter; L,Rm,Tm,B=2.5*cm,1.5*cm,2.5*cm,1.0*cm; aw,ah=pw-L-Rm,ph-Tm-B
def clean(im):
    im=im.convert('RGB'); d=ImageDraw.Draw(im)
    w,h=im.size
    d.rectangle([0,0,w,32],fill='white'); d.rectangle([0,h-80,w,h],fill='white')
    d.rectangle([0,0,32,h],fill='white'); d.rectangle([w-32,0,w,h],fill='white')
    return im
def png_sheet(path,no):
    im=clean(Image.open(path)).rotate(90,expand=True)
    b0=io.BytesIO(); im.save(b0,'PNG')
    s=min(aw/im.width,ah/im.height); w,h=im.width*s,im.height*s
    buf=io.BytesIO(); cv=rlc.Canvas(buf,pagesize=letter)
    cv.drawImage(ImageReader(io.BytesIO(b0.getvalue())),L+(aw-w)/2,B+(ah-h)/2,w,h)
    cv.setFillColorRGB(0,0,0); cv.setFont('Times-Roman',8)
    cv.drawRightString(pw-Rm-0.1*cm,B-0.35*cm,'SHEET %d OF %d'%(no,TOTAL)); cv.drawString(L,B-0.35*cm,'Docket '+DOCK)
    cv.showPage(); cv.save(); buf.seek(0); return PdfReader(buf).pages[0]
def words_of(srcpdf,pageidx):
    xml=subprocess.run(['pdftotext','-bbox','-f',str(pageidx+1),'-l',str(pageidx+1),srcpdf,'-'],capture_output=True,text=True).stdout
    return [(float(a),float(b),float(c),float(d),t) for a,b,c,d,t in re.findall(r'xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]*)<',xml)]
def relabel(srcpdf,pageidx,no):
    page=out.add_page(PdfReader(srcpdf).pages[pageidx])
    words=words_of(srcpdf,pageidx)
    tgt=[w for w in words if w[4] in ('Docket','MYSTERIUM-HX6-001','SHEET','OF') or (w[4].isdigit() and len(w[4])<=2)]
    lines=set(round(w[1],1) for w in tgt if w[4] in ('SHEET','Docket'))
    tgt=[w for w in tgt if round(w[1],1) in lines]
    buf=io.BytesIO(); cv=rlc.Canvas(buf,pagesize=letter)
    for ly in lines:
        ws=[w for w in tgt if round(w[1],1)==ly]
        dk=[w for w in ws if w[4] in ('Docket','MYSTERIUM-HX6-001')]; sh=[w for w in ws if w[4] not in ('Docket','MYSTERIUM-HX6-001')]
        hgt=ws[0][3]-ws[0][1]; fs=hgt*0.72
        for grp,txt in ((dk,'Docket '+DOCK),(sh,'SHEET %d OF %d'%(no,TOTAL))):
            if not grp: continue
            x0=min(w[0] for w in grp); x1=max(w[2] for w in grp); y0=min(w[1] for w in grp); y1=max(w[3] for w in grp)
            cv.setFillColorRGB(1,1,1); cv.rect(x0-1,ph-y1-1,x1-x0+2,y1-y0+2,stroke=0,fill=1)
            cv.setFillColorRGB(0,0,0); cv.setFont('Helvetica',fs)
            (cv.drawRightString(x1,ph-y1+hgt*0.22,txt) if txt.startswith('SHEET') else cv.drawString(x0,ph-y1+hgt*0.22,txt))
    for w in words:
        if w[4]=='covered':
            hgt=w[3]-w[1]; cv.setFillColorRGB(1,1,1); cv.rect(w[0]-0.5,ph-w[3]-0.5,w[2]-w[0]+1,hgt+1,stroke=0,fill=1); cv.setFillColorRGB(0,0,0); cv.setFont('Helvetica',hgt*0.62); cv.drawString(w[0]+1,ph-w[3]+hgt*0.24,'closed')
    cv.showPage(); cv.save(); buf.seek(0)
    page.merge_page(PdfReader(buf).pages[0]); return page
def renum(srcpdf,pageidx,no):
    page=out.add_page(PdfReader(srcpdf).pages[pageidx])
    words=words_of(srcpdf,pageidx)
    lines=set(round(w[1],1) for w in words if w[4]=='SHEET')
    buf=io.BytesIO(); cv=rlc.Canvas(buf,pagesize=letter)
    for ly in lines:
        ws=[w for w in words if round(w[1],1)==ly and w[0]>pw/2]
        if not ws: continue
        hgt=ws[0][3]-ws[0][1]; fs=hgt*0.72
        x0=min(w[0] for w in ws); x1=max(w[2] for w in ws); y0=min(w[1] for w in ws); y1=max(w[3] for w in ws)
        cv.setFillColorRGB(1,1,1); cv.rect(x0-1,ph-y1-1,x1-x0+2,y1-y0+2,stroke=0,fill=1)
        cv.setFillColorRGB(0,0,0); cv.setFont('Helvetica',fs)
        cv.drawRightString(x1,ph-y1+hgt*0.22,'SHEET %d OF %d'%(no,TOTAL))
    cv.showPage(); cv.save(); buf.seek(0)
    page.merge_page(PdfReader(buf).pages[0]); return page
out=PdfWriter()
out.add_page(png_sheet(W+'draw/FIG1_fixed.png',1))
relabel(W+'draw/newfigs_probe.pdf',0,2)
for i,f in enumerate(['FIG_2_console_3sizes_rear_io_dock.png','FIG_3_controller_morph_unified_2d.png','FIG_4_handheld_and_forearm_holsters.png']):
    out.add_page(png_sheet(W+'figsrc/'+f,3+i))
for k in range(3): relabel(W+'draw/monitor_clean.pdf',k,6+k)
relabel(W+'draw/newfigs_probe.pdf',1,9)
nf=PdfReader(W+'draw/new_F1_F3.pdf')
for k in range(len(nf.pages)): renum(W+'draw/new_F1_F3.pdf',k,10+k)
nw=PdfReader('/tmp/aud/hx/new.pdf')
for k in range(len(nw.pages)): out.add_page(nw.pages[k])
with open(sys.argv[1],'wb') as f: out.write(f)
print(len(out.pages))
