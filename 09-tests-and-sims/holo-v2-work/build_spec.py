import re, sys
from reportlab.platypus import BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle, HRFlowable
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER, TA_LEFT
from reportlab.lib import colors

SRC, OUT = sys.argv[1], sys.argv[2]
md = open(SRC).read().split('\n')

def inline(t):
    t = t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
    return t

FS = 9.2; LD = 12.2
body = ParagraphStyle('body', fontName='Helvetica', fontSize=FS, leading=LD, alignment=TA_JUSTIFY, spaceAfter=10)
title = ParagraphStyle('title', fontName='Helvetica-Bold', fontSize=11, leading=14, alignment=TA_CENTER, spaceAfter=8)
meta = ParagraphStyle('meta', fontName='Helvetica', fontSize=FS, leading=LD, alignment=TA_LEFT, spaceAfter=4)
h2 = ParagraphStyle('h2', fontName='Helvetica-Bold', fontSize=10.5, leading=14, alignment=TA_LEFT, spaceBefore=10, spaceAfter=5.3)
h3 = ParagraphStyle('h3', fontName='Helvetica-Bold', fontSize=10, leading=13, alignment=TA_LEFT, spaceBefore=8, spaceAfter=5)
h4 = ParagraphStyle('h4', fontName='Helvetica-Bold', fontSize=9.5, leading=12.5, alignment=TA_LEFT, spaceBefore=6, spaceAfter=4)
bullet = ParagraphStyle('bullet', parent=body, leftIndent=14, bulletIndent=6, spaceAfter=3)
cellL = ParagraphStyle('cellL', fontName='Helvetica', fontSize=7.4, leading=9.2, alignment=TA_LEFT, leftIndent=-3)
cellLB = ParagraphStyle('cellLB', parent=cellL, fontName='Helvetica-Bold')
cellR = ParagraphStyle('cellR', fontName='Helvetica', fontSize=7.4, leading=9.2, alignment=2)
cellRB = ParagraphStyle('cellRB', parent=cellR, fontName='Helvetica-Bold')

def is_table_line(k):
    return k < len(md) and md[k].startswith('|')

story = []
i = 0
while i < len(md):
    line = md[i].rstrip()
    if not line.strip():
        i += 1; continue
    if line.strip() == '---':
        story.append(Spacer(1, 4)); story.append(HRFlowable(width='100%', thickness=0.5, color='black')); story.append(Spacer(1, 4))
        i += 1; continue
    if line.startswith('|'):
        rows = []
        while i < len(md) and (md[i].startswith('|') or (not md[i].strip() and is_table_line(i+1) and rows)):
            if md[i].startswith('|'):
                cells = [c.strip() for c in md[i].strip().strip('|').split('|')]
                if not all(re.fullmatch(r':?-+:?', c) for c in cells):
                    rows.append(cells)
            i += 1
        if not rows: continue
        ncol = max(len(r) for r in rows)
        avail = 468
        if ncol == 5:
            widths = [34, 106, 96, 144, 88]
        elif ncol == 3:
            widths = [156, 156, 156]
        elif ncol == 6:
            widths = [92, 62, 64, 86, 98, 66]
        else:
            widths = [avail / ncol] * ncol
        rightcols = set()
        if ncol == 6:
            rightcols = {5}
        data = []
        style = [('GRID', (0,0), (-1,-1), 0.4, 'black'), ('VALIGN', (0,0), (-1,-1), 'TOP'),
                 ('LEFTPADDING', (0,0), (-1,-1), 3), ('RIGHTPADDING', (0,0), (-1,-1), 3),
                 ('TOPPADDING', (0,0), (-1,-1), 2), ('BOTTOMPADDING', (0,0), (-1,-1), 3),
                 ('BACKGROUND', (0,0), (-1,0), colors.Color(0.92,0.92,0.92))]
        r_i = 0
        for ri, r in enumerate(rows):
            rr = r + [''] * (ncol - len(r))
            data.append([Paragraph(inline(c), (cellRB if ri == 0 else cellR) if ci in rightcols else (cellLB if ri == 0 else cellL)) for ci, c in enumerate(rr)])
            r_i += 1
            if ri >= 1 and ri < len(rows) - 1:
                data.append([''] * ncol)
                style.append(('SPAN', (0, r_i), (-1, r_i)))
                style.append(('TOPPADDING', (0, r_i), (-1, r_i), 0))
                style.append(('BOTTOMPADDING', (0, r_i), (-1, r_i), 2))
                r_i += 1
        t = Table(data, colWidths=widths, repeatRows=1)
        t.setStyle(TableStyle(style))
        t.hAlign = 'CENTER'
        story.append(t); story.append(Spacer(1, 8))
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
        story.append(Paragraph(inline(line[2:]), bullet, bulletText='-'))
    elif line.startswith('**'):
        story.append(Paragraph(inline(line.strip()), meta))
    else:
        story.append(Paragraph(inline(line), body))
    i += 1

def deco(c, doc):
    c.saveState()
    c.setFont('Helvetica', 8.5)
    c.drawRightString(540, 792 - 30.5 - 8.5, 'Docket: MYSTERIUM-BUNDLE-002')
    c.drawCentredString(306, 792 - 743.3 - 8.5, '- %d -' % doc.page)
    c.restoreState()

doc = BaseDocTemplate(OUT, pagesize=(612, 792), leftMargin=78, rightMargin=78, topMargin=66, bottomMargin=56, title='', author='')
frame = Frame(78, 56, 612 - 156, 792 - 66 - 56, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
doc.addPageTemplates([PageTemplate(id='p', frames=[frame], onPage=deco)])
doc.build(story)
print('built')
