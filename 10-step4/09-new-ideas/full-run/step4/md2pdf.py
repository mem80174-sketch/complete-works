import sys, re
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from xml.sax.saxutils import escape
src,dst=sys.argv[1],sys.argv[2]
ss=getSampleStyleSheet(); body=ParagraphStyle('b',parent=ss['BodyText'],fontSize=8.5,leading=11)
cell=ParagraphStyle('c',parent=body,fontSize=6.5,leading=8)
def inl(t):
    t=escape(t); t=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',t); return t
story=[]; tbl=[]
def flush():
    global tbl
    if tbl:
        rows=[r for r in tbl if not re.match(r'^\|[-| ]+\|$',r)]
        data=[[Paragraph(inl(c.strip()),cell) for c in r.strip().strip('|').split('|')] for r in rows]
        n=max(len(r) for r in data); data=[r+[Paragraph('',cell)]*(n-len(r)) for r in data]
        t=Table(data,colWidths=[540/n]*n,repeatRows=1); t.setStyle(TableStyle([('GRID',(0,0),(-1,-1),0.3,colors.grey),('BACKGROUND',(0,0),(-1,0),colors.HexColor('#e8e8e8')),('VALIGN',(0,0),(-1,-1),'TOP')]))
        story.append(t); story.append(Spacer(1,6)); tbl=[]
for line in open(src,encoding='utf-8').read().split('\n'):
    if line.startswith('|'): tbl.append(line); continue
    flush()
    if line.startswith('# '): story.append(Paragraph(inl(line[2:]),ss['Title']))
    elif line.startswith('## '): story.append(Paragraph(inl(line[3:]),ss['Heading2']))
    elif line.startswith('- '): story.append(Paragraph('&bull; '+inl(line[2:]),body))
    elif line.strip(): story.append(Paragraph(inl(line),body))
    else: story.append(Spacer(1,4))
flush()
SimpleDocTemplate(dst,pagesize=letter,leftMargin=36,rightMargin=36,topMargin=36,bottomMargin=36,title='Q69 RESULTS  (private)').build(story)
