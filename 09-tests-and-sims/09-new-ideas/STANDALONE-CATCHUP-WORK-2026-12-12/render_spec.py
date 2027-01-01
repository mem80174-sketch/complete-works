
import json, re
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER, TA_LEFT
from reportlab.platypus import BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle, CondPageBreak, PageBreak
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas as rlcanvas
from xml.sax.saxutils import escape
W='/workspace/legal/09-new-ideas/STANDALONE-CATCHUP-WORK-2026-12-12'
O='/workspace/legal/09-new-ideas/STANDALONE-CATCHUP-PARTS-ASSEMBLY-FIRMWARE-2026-12-12'
B=json.load(open(W+'/blocks.json'))
blocks=B['blocks']; TITLE=B['title']
# ---------- Markdown
md=['# '+TITLE,'']
for k,v in blocks:
    if k=='n': md+=[v,'']
    elif k[0]=='h':
        lvl=int(k[1]); md+=['#'*(lvl+1)+' '+v,'']
    elif k=='p':
        n,t,steps=v; md+=['[%04d] %s'%(n,t),'']
        if steps:
            md+=['%d. %s'%(i+1,s) for i,s in enumerate(steps)]+['']
    elif k=='t':
        head,rows,w=v
        md+=['| '+' | '.join(head)+' |','|'+'---|'*len(head)]
        md+=['| '+' | '.join(c.replace('|','/') for c in r)+' |' for r in rows]+['']
txt='\n'.join(md).rstrip()+'\n'
open(O+'/STANDALONE-CATCHUP-SPEC.md','w').write(txt)
# ---------- PDF
pdfmetrics.registerFont(TTFont('DVS','/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf'))
pdfmetrics.registerFont(TTFont('DVSB','/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'))
from reportlab.lib.fonts import addMapping
addMapping('DVS',0,0,'DVS'); addMapping('DVS',1,0,'DVSB'); addMapping('DVS',0,1,'DVS'); addMapping('DVS',1,1,'DVSB')
body=ParagraphStyle('b',fontName='DVS',fontSize=10.5,leading=13.5,alignment=TA_JUSTIFY,spaceAfter=7)
step=ParagraphStyle('s',parent=body,leftIndent=28,firstLineIndent=-16,spaceAfter=3,alignment=TA_LEFT)
title=ParagraphStyle('t',fontName='DVSB',fontSize=12.5,leading=17,alignment=TA_CENTER,spaceAfter=12)
hs={1:ParagraphStyle('h1',fontName='DVSB',fontSize=11.5,leading=15,alignment=TA_CENTER,spaceBefore=10,spaceAfter=8),
    2:ParagraphStyle('h2',fontName='DVSB',fontSize=11,leading=15,alignment=TA_LEFT,spaceBefore=10,spaceAfter=7),
    3:ParagraphStyle('h3',fontName='DVSB',fontSize=11,leading=15,spaceBefore=8,spaceAfter=5),
    4:ParagraphStyle('h4',fontName='DVSB',fontSize=10.5,leading=14,spaceBefore=8,spaceAfter=5)}
cell=ParagraphStyle('c',fontName='DVS',fontSize=8.5,leading=10.0,wordWrap='LTR',splitLongWords=1)
cellh=ParagraphStyle('ch',fontName='DVSB',fontSize=8.5,leading=10.0)
def e(s): return escape(s)
story=[Paragraph(e(TITLE),title)]
for k,v in blocks:
    if k=='n': story.append(Paragraph(e(v),body))
    elif k[0]=='h':
        lvl=int(k[1]); story.append(CondPageBreak(0.8*inch)); story.append(Paragraph(e(v),hs[lvl]))
    elif k=='p':
        n,t,steps=v
        story.append(Paragraph('[%04d] %s'%(n,e(t)),body))
        if steps:
            for i,s in enumerate(steps): story.append(Paragraph('%d. %s'%(i+1,e(s)),step))
            story.append(Spacer(1,5))
    elif k=='t':
        head,rows,w=v
        tw=sum(w); scale=6.5/tw
        data=[[Paragraph(e(h),cellh) for h in head]]+[[Paragraph(e(c),cell) for c in r] for r in rows]
        t=Table(data,colWidths=[x*scale*inch for x in w],repeatRows=1)
        t.setStyle(TableStyle([('FONTNAME',(0,0),(-1,-1),'DVS'),('FONTSIZE',(0,0),(-1,-1),8.5),('GRID',(0,0),(-1,-1),0.5,colors.black),('VALIGN',(0,0),(-1,-1),'TOP'),('BACKGROUND',(0,0),(-1,0),colors.white),('LEFTPADDING',(0,0),(-1,-1),3),('RIGHTPADDING',(0,0),(-1,-1),3),('TOPPADDING',(0,0),(-1,-1),1.5),('BOTTOMPADDING',(0,0),(-1,-1),1.5)]))
        story.append(t); story.append(Spacer(1,8))
import copy
TOTAL=[0]
def footer(cv,doc):
    cv.saveState(); cv.setFont('DVS',9)
    cv.drawCentredString(letter[0]/2,0.6*inch,'Page %d of %d'%(doc.page,TOTAL[0]) if TOTAL[0] else 'Page %d'%doc.page)
    cv.restoreState()
def build(path,st):
    doc=BaseDocTemplate(path,pagesize=letter,initialFontName='DVS',leftMargin=inch,rightMargin=inch,topMargin=inch,bottomMargin=inch,
        title='Standalone provisional specification - modular firmware, electronics, BOM and assembly',author='the project',subject='Provisional patent application specification',creator='',producer='')
    doc.addPageTemplates([PageTemplate(id='a',frames=[Frame(inch,inch,6.5*inch,9*inch,id='f',leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)],onPage=footer)])
    doc.build(st); return doc.page
TOTAL[0]=build(W+'/_count.pdf',copy.deepcopy(story))
n=build(O+'/STANDALONE-CATCHUP-SPEC.pdf',story)
print('pages',n,TOTAL[0])
print('md chars',len(txt))
