import os
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from xml.sax.saxutils import escape
os.chdir(os.path.dirname(os.path.abspath(__file__)))
doc=SimpleDocTemplate('RESULTS.pdf',pagesize=(110*mm,200*mm),leftMargin=7*mm,rightMargin=7*mm,topMargin=8*mm,bottomMargin=8*mm,title='Retest of the remaining device, material and private inventions')
h1=ParagraphStyle('h1',fontName='Helvetica-Bold',fontSize=15,leading=19,spaceAfter=6)
h2=ParagraphStyle('h2',fontName='Helvetica-Bold',fontSize=13,leading=16,spaceBefore=10,spaceAfter=4,keepWithNext=1)
h3=ParagraphStyle('h3',fontName='Helvetica-Bold',fontSize=11.5,leading=14,spaceBefore=9,spaceAfter=3,keepWithNext=1)
b=ParagraphStyle('b',fontName='Helvetica',fontSize=10.5,leading=14,spaceAfter=4)
li=ParagraphStyle('li',parent=b,leftIndent=10,bulletIndent=0,spaceAfter=2)
v=ParagraphStyle('v',parent=b,fontName='Helvetica-Bold',spaceAfter=1,keepWithNext=1)
t=ParagraphStyle('t',parent=b,fontName='Helvetica-Oblique',fontSize=9.5,keepWithNext=1)
S=[]
for line in open('RESULTS.md'):
    line=line.rstrip('\n')
    if not line: continue
    e=escape(line)
    if line.startswith('### '): S.append(Paragraph(escape(line[4:]),h3))
    elif line.startswith('## '): S.append(Paragraph(escape(line[3:]),h2))
    elif line.startswith('# '): S.append(Paragraph(escape(line[2:]),h1))
    elif line.startswith('- '): S.append(Paragraph(escape(line[2:]),li,bulletText='\u2022'))
    elif line.startswith('Verdict:'): S.append(Paragraph(e,v))
    elif line.startswith('Test type:'): S.append(Paragraph(e,t))
    else: S.append(Paragraph(e,b))
doc.build(S)
