import re, sys
from reportlab.lib.pagesizes import letter
from reportlab.platypus import BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer, Table, TableStyle, CondPageBreak, PageBreak
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER, TA_LEFT
from reportlab.lib import colors
from reportlab.pdfbase.pdfmetrics import stringWidth

SRC=sys.argv[1]; OUT=sys.argv[2]
DOCKET='MYSTERIUM-Q4K-001'

body=ParagraphStyle('body', fontName='Times-Roman', fontSize=11, leading=15.5, alignment=TA_JUSTIFY, spaceAfter=7)
title=ParagraphStyle('title', fontName='Helvetica-Bold', fontSize=12.5, leading=16, alignment=TA_CENTER, spaceAfter=0)
meta=ParagraphStyle('meta', fontName='Helvetica', fontSize=9.5, leading=13, alignment=TA_CENTER, spaceAfter=0)
head=ParagraphStyle('head', fontName='Helvetica-Bold', fontSize=11, leading=14, alignment=TA_LEFT, spaceBefore=12, spaceAfter=6.0)
cell=ParagraphStyle('cell', fontName='Helvetica', fontSize=7.2, leading=9.2)
cellb=ParagraphStyle('cellb', fontName='Helvetica-Bold', fontSize=7.2, leading=9.2)
cellh=ParagraphStyle('cellh', fontName='Helvetica-Bold', fontSize=7.5, leading=9.2)

def esc(s):
    return s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')

def inline(s):
    s=esc(s)
    s=re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
    return s

def bodypara(t):
    m=re.match(r'^(\[\d{4}\])\s+(.*)$', t)
    if m:
        return Paragraph('<b>'+esc(m.group(1))+'</b> '+inline(m.group(2)), body)
    return Paragraph(inline(t), body)

lines=open(SRC).read().split('\n')
story=[]
i=0
# title
assert lines[0].startswith('# ')
title_txt=lines[0][2:].strip()
story.append(Spacer(1, 0.6))
story.append(Paragraph(esc(title_txt), title))
story.append(Spacer(1, 9.7))
story.append(Paragraph('Attorney Docket No.: '+DOCKET+'&nbsp;&nbsp;|&nbsp;&nbsp;', meta))
story.append(Paragraph('Customer Number: REDACTED_CUSTOMER_NUMBER&nbsp;&nbsp;|&nbsp;&nbsp;Entity Status: Micro Entity&nbsp;&nbsp;|&nbsp;&nbsp;Standalone Provisional Specification', meta))
# skip md identification block
i=1
while i<len(lines) and lines[i].strip()!='---':
    i+=1
i+=1
first_head=True
while i<len(lines):
    l=lines[i]; st=l.strip()
    if st=='' or st=='---':
        i+=1; continue
    if st.startswith('|'):
        rows=[]
        while i<len(lines) and lines[i].strip().startswith('|'):
            r=lines[i].strip()
            if not re.match(r'^\|[\s:\-|]+\|$', r):
                rows.append([c.strip() for c in r.strip('|').split('|')])
            i+=1
        ncol=max(len(r) for r in rows)
        if ncol==5:
            widths=[30.24,99.36,154.8,111.6,93.6]
        elif ncol==3:
            widths=[42.0,165.0,477.6-207.0]
        else:
            widths=[477.6/ncol]*ncol
        data=[]
        for ri,r in enumerate(rows):
            r=r+['']*(ncol-len(r))
            if ri==0:
                r=['Ref.']+r[1:]
                data.append([Paragraph(inline(c), cellh) for c in r])
            else:
                data.append([Paragraph(inline(r[0]), cellb)]+[Paragraph(inline(c), cell) for c in r[1:]])
        t=Table(data, colWidths=widths, repeatRows=1, hAlign='CENTER')
        t.setStyle(TableStyle([('GRID',(0,0),(-1,-1),0.4,colors.black),('VALIGN',(0,0),(-1,-1),'TOP'),
                               ('BACKGROUND',(0,0),(-1,0),colors.Color(.92,.92,.92)),
                               ('LEFTPADDING',(0,0),(-1,-1),3.5),('RIGHTPADDING',(0,0),(-1,-1),3.5),
                               ('TOPPADDING',(0,0),(-1,0),3.3),('BOTTOMPADDING',(0,0),(-1,0),3.0),
                               ('TOPPADDING',(0,1),(-1,-1),3.0),('BOTTOMPADDING',(0,1),(-1,-1),3.0)]))
        story.append(Spacer(1,0.0))
        story.append(t); story.append(Spacer(1,6))
        continue
    m=re.match(r'^(#+)\s+(.*)$', st)
    if m:
        if m.group(2).startswith('DETAILED DESCRIPTION') or m.group(2).strip()=='ABSTRACT':
            story.append(PageBreak())
        story.append(Paragraph(esc(m.group(2)), head))
        i+=1; continue
    para=[st]; i+=1
    while i<len(lines) and lines[i].strip()!='' and not re.match(r'^\s*(#|\||---|[-*]\s)', lines[i]):
        para.append(lines[i].strip()); i+=1
    story.append(bodypara(' '.join(para)))

def page(canvas, doc):
    canvas.saveState()
    canvas.setFont('Helvetica', 8.5)
    canvas.drawString(61.2, 756.0, 'PROVISIONAL PATENT APPLICATION SPECIFICATION')
    s='Docket: '+DOCKET
    canvas.drawString(550.8-stringWidth(s,'Helvetica',8.5), 756.0, s)
    canvas.setLineWidth(0.5)
    canvas.line(61.2, 792-40.32, 550.8, 792-40.32)
    canvas.setFont('Helvetica', 8.5)
    canvas.drawCentredString(letter[0]/2, 36.0, 'Page %d of %d' % (doc.page, doc.page_count if hasattr(doc,'page_count') else 0))
    canvas.restoreState()

from reportlab.platypus.doctemplate import PageTemplate
class Doc(BaseDocTemplate):
    def __init__(self,*a,**k):
        super().__init__(*a,**k)
        self.page_count=0

import io, copy
story_snapshot=[copy.copy(x) for x in story]
def build(out, total):
    doc=Doc(out, pagesize=letter, title=DOCKET+' Provisional Patent Specification', author='the project')
    doc.page_count=total
    doc.addPageTemplates([PageTemplate(id='p', frames=[Frame(67.2, 66, 477.6, 792-66-66.6, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)], onPage=page)])
    import copy as _c
    doc.build(_c.deepcopy(story))
    return doc.page

# two passes for total page count
n=build(io.BytesIO(), 0)
build(OUT, n)
