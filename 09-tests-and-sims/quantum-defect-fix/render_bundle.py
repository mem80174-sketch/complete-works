import re, sys
from reportlab.lib.pagesizes import letter
from reportlab.platypus import BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, NextPageTemplate
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER
from reportlab.lib import colors

SRC=sys.argv[1]; OUT=sys.argv[2]
DOCKET='MYSTERIUM-BUNDLE-001'

body=ParagraphStyle('body', fontName='Times-Roman', fontSize=10, leading=13, alignment=TA_JUSTIFY, spaceAfter=6)
bul=ParagraphStyle('bul', parent=body, leftIndent=16, bulletIndent=8, bulletFontName='Times-Roman', bulletFontSize=10, spaceAfter=6)
title=ParagraphStyle('title', fontName='Times-Bold', fontSize=12.5, leading=15.5, alignment=TA_CENTER, spaceAfter=10)
h1=ParagraphStyle('h1', fontName='Times-Bold', fontSize=11.5, leading=14.5, spaceBefore=0, spaceAfter=6, alignment=TA_CENTER)
h2=ParagraphStyle('h2', fontName='Times-Bold', fontSize=10.5, leading=13.5, spaceBefore=6, spaceAfter=4)
h3=ParagraphStyle('h3', fontName='Times-Bold', fontSize=10, leading=13, spaceBefore=6, spaceAfter=6)
h4=ParagraphStyle('h4', fontName='Times-BoldItalic', fontSize=9.8, leading=13, spaceBefore=6, spaceAfter=4)
meta=ParagraphStyle('meta', fontName='Times-Roman', fontSize=10, leading=13, alignment=TA_JUSTIFY, spaceAfter=2)

def inline(s):
    s=s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
    s=re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
    s=re.sub(r'(?<!\*)\*(?!\*)(.+?)\*(?!\*)', r'<i>\1</i>', s)
    s=s.replace(chr(96),'')
    return s

lines=open(SRC).read().split('\n')
story=[]
i=0
first_heading=True
meta_lines=[]
while i<len(lines):
    l=lines[i]
    st=l.strip()
    if st=='' or st=='---':
        i+=1; continue
    if st.startswith('|'):
        rows=[]
        while i<len(lines) and lines[i].strip().startswith('|'):
            r=lines[i].strip()
            if not re.match(r'^\|[\s:\-|]+\|$', r):
                cells=[c.strip() for c in r.strip('|').split('|')]
                rows.append(cells)
            i+=1
        ncol=max(len(r) for r in rows)
        if ncol==5:
            widths=[39.6,104.4,147.6,97.2,79.2]
        elif ncol==3:
            widths=[54,144,270]
        elif ncol==2:
            widths=[100.8,367.2]
        else:
            widths=[468/ncol]*ncol
        cell=ParagraphStyle('cell', fontName='Times-Roman', fontSize=7.3, leading=9)
        cellb=ParagraphStyle('cellb', fontName='Times-Bold', fontSize=7.5, leading=9.2)
        data=[]
        for ri,r in enumerate(rows):
            r=r+['']*(ncol-len(r))
            data.append([Paragraph(inline(c), cellb if ri==0 else cell) for c in r])
        t=Table(data, colWidths=widths, repeatRows=1, hAlign='CENTER')
        t.setStyle(TableStyle([('GRID',(0,0),(-1,-1),0.5,colors.black),('VALIGN',(0,0),(-1,-1),'TOP'),
                               ('BACKGROUND',(0,0),(-1,0),colors.Color(.909804,.909804,.909804)),
                               ('LEFTPADDING',(0,0),(-1,-1),3),('RIGHTPADDING',(0,0),(-1,-1),3),
                               ('TOPPADDING',(0,0),(-1,-1),2),('BOTTOMPADDING',(0,0),(-1,-1),2)]))
        story.append(t); story.append(Spacer(1,6))
        continue
    m=re.match(r'^(#+)\s+(.*)$', st)
    if m:
        lvl=len(m.group(1)); txt=inline(m.group(2))
        if lvl==1 and first_heading:
            story.append(Paragraph(txt, title)); first_heading=False
        elif lvl==1:
            story.append(PageBreak()); story.append(Paragraph(txt, h1))
        elif lvl==2:
            story.append(Paragraph(txt, h2))
        elif lvl==3:
            story.append(Paragraph(txt, h3))
        else:
            story.append(Paragraph(txt, h4))
        i+=1; continue
    if re.match(r'^\*\*(Attorney Docket Number|Application Type|Inventor|Customer Number|Entity Status):\*\*', st):
        meta_lines.append(st); i+=1
        if len(meta_lines)==5:
            story.append(Paragraph(' '.join(inline(x) for x in meta_lines), meta)); story.append(Spacer(1,6))
        continue
    if st.startswith('**Part'):
        story.append(Paragraph(inline(st), body)); i+=1; continue
    mb=re.match(r'^(\s*)[-*]\s+(.*)$', l)
    if mb:
        story.append(Paragraph(inline(mb.group(2)), bul, bulletText='-')); i+=1; continue
    mn=re.match(r'^(\s*)(\d+)\.\s+(.*)$', l)
    if mn:
        story.append(Paragraph(inline(mn.group(3)), bul, bulletText=mn.group(2)+'.')); i+=1; continue
    para=[st]; i+=1
    while i<len(lines) and lines[i].strip()!='' and not re.match(r'^\s*(#|\||[-*]\s|\d+\.\s|---)', lines[i]):
        para.append(lines[i].strip()); i+=1
    story.append(Paragraph(inline(' '.join(para)), body))

def page(canvas, doc):
    canvas.saveState()
    canvas.setFont('Times-Roman', 9)
    canvas.drawString(72, 752.4, 'Attorney Docket No.: ' + DOCKET)
    canvas.drawCentredString(letter[0]/2, 36, str(doc.page))
    canvas.restoreState()

doc=BaseDocTemplate(OUT, pagesize=letter, title='', author='')
fw=456
doc.addPageTemplates([
 PageTemplate(id='first', frames=[Frame(78, 59.5, fw, 665.8, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)], onPage=page),
 PageTemplate(id='later', frames=[Frame(78, 59.5, fw, 667.8, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)], onPage=page),
])
story.insert(1, NextPageTemplate('later'))
doc.build(story)
