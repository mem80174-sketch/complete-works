
"""Markdown (headings, paragraphs, bullets, numbered steps, pipe tables) -> letter PDF, Times 11, matching existing spec style."""
import re, sys
from xml.sax.saxutils import escape
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY

body = ParagraphStyle('b', fontName='Times-Roman', fontSize=10, leading=13, alignment=TA_JUSTIFY, spaceAfter=6)
title = ParagraphStyle('t', fontName='Times-Bold', fontSize=13, leading=16, alignment=TA_CENTER, spaceAfter=10)
h2 = ParagraphStyle('h2', fontName='Times-Bold', fontSize=11.5, leading=14, spaceBefore=8, spaceAfter=6)
h3 = ParagraphStyle('h3', fontName='Times-Bold', fontSize=11, leading=14, spaceBefore=6, spaceAfter=4)
li = ParagraphStyle('li', parent=body, leftIndent=18, firstLineIndent=-12, spaceAfter=2)
cell = ParagraphStyle('c', fontName='Times-Roman', fontSize=8.5, leading=10.5)

def inline(s):
    s = escape(s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
    return s

def build(md_path, pdf_path, footer=None):
    lines = open(md_path, encoding='utf-8').read().split('\n')
    story = []; i = 0
    while i < len(lines):
        l = lines[i].rstrip()
        if not l.strip():
            i += 1; continue
        if l.startswith('|'):
            rows = []
            while i < len(lines) and lines[i].startswith('|'):
                cells = [c.strip() for c in lines[i].strip().strip('|').split('|')]
                if not all(re.fullmatch(r':?-{2,}:?', c) for c in cells):
                    rows.append([Paragraph(inline(c), cell) for c in cells])
                i += 1
            ncol = max(len(r) for r in rows)
            for r in rows:
                r += [Paragraph('', cell)] * (ncol - len(r))
            avail = 612 - 2*72
            widths = None
            if ncol == 5: widths = [avail*x for x in (0.09, 0.24, 0.30, 0.24, 0.13)]
            t = Table(rows, colWidths=widths, repeatRows=1)
            t.setStyle(TableStyle([('GRID', (0,0), (-1,-1), 0.4, colors.black), ('VALIGN', (0,0), (-1,-1), 'TOP'),
                                   ('BACKGROUND', (0,0), (-1,0), colors.Color(0.92,0.92,0.92))]))
            story.append(t); story.append(Spacer(1, 6)); continue
        if l.startswith('# '):
            story.append(Paragraph(inline(l[2:]), title))
        elif l.startswith('### '):
            story.append(Paragraph(inline(l[4:]), h3))
        elif l.startswith('## '):
            story.append(Paragraph(inline(l[3:]), h2))
        elif re.match(r'^\s*[-*] ', l):
            story.append(Paragraph('&#8226; ' + inline(re.sub(r'^\s*[-*] ', '', l)), li))
        elif re.match(r'^\s*\d+\. ', l):
            story.append(Paragraph(inline(l.strip()), li))
        else:
            para = [l]; i += 1
            while i < len(lines) and lines[i].strip() and not re.match(r'^(#|\||\s*[-*] |\s*\d+\. |\[\d{4}\])', lines[i]) and not re.match(r'^\[\d{4}\]', l):
                para.append(lines[i].strip()); i += 1
            story.append(Paragraph(inline(' '.join(para)), body)); continue
        i += 1
    def onpage(c, doc):
        c.saveState(); c.setFont('Helvetica', 9)
        c.setFont('Times-Roman', 9); c.drawCentredString(306, 40, str(doc.page))
        if footer: c.setFont('Times-Roman', 8); c.drawCentredString(306, 36, footer)
        c.restoreState()
    doc = SimpleDocTemplate(pdf_path, pagesize=letter, leftMargin=72, rightMargin=72, topMargin=72, bottomMargin=64,
                            title=None, author=None)
    doc.build(story, onFirstPage=onpage, onLaterPages=onpage)

if __name__ == '__main__':
    build(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
