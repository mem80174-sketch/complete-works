import re
from reportlab.lib.pagesizes import letter, landscape
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from xml.sax.saxutils import escape
OUT='/workspace/legal/09-new-ideas/improve-sizing-/'
lines=open(OUT+'IMPROVE-SIZING-.md').read().split('\n')
ss=getSampleStyleSheet()
body=ParagraphStyle('b',parent=ss['BodyText'],fontSize=8.5,leading=10.5)
cell=ParagraphStyle('c',parent=body,fontSize=6.6,leading=7.8)
cellb=ParagraphStyle('cb',parent=cell,fontName='Helvetica-Bold')
h1=ParagraphStyle('h1',parent=ss['Heading1'],fontSize=14,leading=17)
h2=ParagraphStyle('h2',parent=ss['Heading2'],fontSize=11,leading=13)
h3=ParagraphStyle('h3',parent=ss['Heading3'],fontSize=9.5,leading=11)
def inl(t):
    t=escape(t)
    t=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',t)
    t=re.sub(r'`(.+?)`',r'<font face="Courier">\1</font>',t)
    return t
W=landscape(letter)[0]-48
story=[];i=0
while i<len(lines):
    l=lines[i]
    if l.startswith('# '): story.append(Paragraph(inl(l[2:]),h1))
    elif l.startswith('## '):
        if 'Per-item' in l or 'Details' in l: story.append(PageBreak())
        story.append(Paragraph(inl(l[3:]),h2))
    elif l.startswith('### '): story.append(Paragraph(inl(l[4:]),h3))
    elif l.startswith('|'):
        tb=[]
        while i<len(lines) and lines[i].startswith('|'):
            cells=[c.strip() for c in lines[i].strip().strip('|').split('|')]
            if not all(re.fullmatch(r'-+',c) for c in cells): tb.append(cells)
            i+=1
        n=max(len(r) for r in tb)
        data=[[Paragraph(inl(c),cellb if ri==0 else cell) for c in r+['']*(n-len(r))] for ri,r in enumerate(tb)]
        if n==9: cw=[0.03,0.13,0.11,0.15,0.11,0.08,0.13,0.13,0.13]
        elif n==6: cw=[0.07,0.2,0.2,0.2,0.18,0.15]
        elif n==5: cw=[0.03,0.36,0.14,0.27,0.20]
        elif n==3: cw=[0.28,0.47,0.25]
        else: cw=[1.0/n]*n
        t=Table(data,colWidths=[W*c for c in cw],repeatRows=1)
        t.setStyle(TableStyle([('GRID',(0,0),(-1,-1),0.25,colors.grey),('BACKGROUND',(0,0),(-1,0),colors.HexColor('#e8e8e8')),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),2),('RIGHTPADDING',(0,0),(-1,-1),2),('TOPPADDING',(0,0),(-1,-1),1),('BOTTOMPADDING',(0,0),(-1,-1),1)]))
        story.append(t); story.append(Spacer(1,5)); continue
    elif l.startswith('- '): story.append(Paragraph('• '+inl(l[2:]),body))
    elif re.match(r'^\d+\. ',l): story.append(Paragraph(inl(l),body))
    elif l.strip(): story.append(Paragraph(inl(l),body))
    else: story.append(Spacer(1,3))
    i+=1
def foot(c,d):
    c.setFont('Helvetica',7); c.drawString(24,14,'PRIVATE - the project - IMPROVE-SIZING- - not a filing - page %d'%d.page)
SimpleDocTemplate(OUT+'IMPROVE-SIZING-.pdf',pagesize=landscape(letter),leftMargin=24,rightMargin=24,topMargin=24,bottomMargin=28).build(story,onFirstPage=foot,onLaterPages=foot)
