import re, sys
from reportlab.platypus import BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import letter

SRC, OUT = sys.argv[1], sys.argv[2]
md = open(SRC).read().split('\n')

def inline(t):
    t = t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
    return t

body = ParagraphStyle('body', fontName='Times-Roman', fontSize=10, leading=13.0, alignment=TA_JUSTIFY, spaceAfter=6)
title = ParagraphStyle('title', fontName='Times-Bold', fontSize=12, leading=15, alignment=TA_CENTER, spaceAfter=8)
meta = ParagraphStyle('meta', fontName='Times-Roman', fontSize=10, leading=13, alignment=TA_LEFT, spaceAfter=2)
h2 = ParagraphStyle('h2', fontName='Times-Bold', fontSize=11, leading=14, alignment=TA_LEFT, spaceBefore=8, spaceAfter=6)
h3 = ParagraphStyle('h3', fontName='Times-Bold', fontSize=10.5, leading=13.5, alignment=TA_LEFT, spaceBefore=8, spaceAfter=6)
h4 = ParagraphStyle('h4', fontName='Times-Bold', fontSize=10, leading=13, alignment=TA_LEFT, spaceBefore=6, spaceAfter=4)
bullet = ParagraphStyle('bullet', parent=body, leftIndent=18, bulletIndent=6, spaceAfter=4)
cell = ParagraphStyle('cell', fontName='Times-Roman', fontSize=8, leading=9.6, alignment=TA_LEFT)
cellb = ParagraphStyle('cellb', parent=cell, fontName='Times-Bold')

story = []
i = 0
while i < len(md):
    line = md[i].rstrip()
    if not line.strip() or line.strip() == '---':
        i += 1; continue
    if line.startswith('|'):
        rows = []
        while i < len(md) and md[i].startswith('|'):
            cells = [c.strip() for c in md[i].strip().strip('|').split('|')]
            if not all(re.fullmatch(r':?-+:?', c) for c in cells):
                rows.append(cells)
            i += 1
        if not rows: continue
        ncol = max(len(r) for r in rows)
        data = [[Paragraph(inline(c), cellb if ri == 0 else cell) for c in r] + [Paragraph('', cell)] * (ncol - len(r)) for ri, r in enumerate(rows)]
        avail = 456
        if ncol == 5:
            widths = [38, 100, 130, 118, 70]
        elif ncol == 3:
            widths = [110, 173, 173]
        else:
            widths = [avail / ncol] * ncol
        t = Table(data, colWidths=widths, repeatRows=1)
        t.setStyle(TableStyle([('GRID', (0,0), (-1,-1), 0.4, 'black'), ('VALIGN', (0,0), (-1,-1), 'TOP'),
                               ('LEFTPADDING', (0,0), (-1,-1), 2), ('RIGHTPADDING', (0,0), (-1,-1), 2),
                               ('TOPPADDING', (0,0), (-1,-1), 2), ('BOTTOMPADDING', (0,0), (-1,-1), 2)]))
        story.append(t); story.append(Spacer(1, 6))
        continue
    if line.startswith('# '):
        story.append(Paragraph(inline(line[2:]), title))
    elif line.startswith('## '):
        story.append(Paragraph(inline(line[3:]), h2))
    elif line.startswith('### '):
        story.append(Paragraph(inline(line[4:]), h3))
    elif line.startswith('#### '):
        story.append(Paragraph(inline(line[5:]), h4))
    elif line.startswith('- '):
        story.append(Paragraph(inline(line[2:]), bullet, bulletText='\u2022'))
    elif line.startswith('**'):
        story.append(Paragraph(inline(line.strip()), meta))
    else:
        story.append(Paragraph(inline(line), body))
    i += 1

def deco(c, doc):
    c.saveState()
    c.setFont('Times-Roman', 9)
    c.drawCentredString(306, 792 - 36 - 9, 'Attorney Docket No.: MYSTERIUM-BUNDLE-002')
    c.drawCentredString(306, 34, '- %d -' % doc.page)
    c.restoreState()

doc = BaseDocTemplate(OUT, pagesize=letter, leftMargin=78, rightMargin=78, topMargin=58, bottomMargin=56, title='', author='')
frame = Frame(78, 56, 612 - 156, 792 - 58 - 56, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
doc.addPageTemplates([PageTemplate(id='p', frames=[frame], onPage=deco)])
doc.build(story)
print('built')
