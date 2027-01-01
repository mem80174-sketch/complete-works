from reportlab.lib.pagesizes import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from xml.sax.saxutils import escape
md=open('RESULTS.md').read().split('\n')
ss=getSampleStyleSheet()
H1=ParagraphStyle('h1',parent=ss['Heading1'],fontSize=15,leading=18)
H2=ParagraphStyle('h2',parent=ss['Heading2'],fontSize=12.5,leading=15,spaceBefore=10)
P=ParagraphStyle('p',parent=ss['BodyText'],fontSize=10,leading=13,spaceAfter=4)
L=ParagraphStyle('l',parent=P,leftIndent=10,bulletIndent=0)
st=[]
for line in md:
    if not line: continue
    t=escape(line)
    if t.startswith('# '): st.append(Paragraph(t[2:],H1))
    elif t.startswith('## '): st.append(Paragraph(t[3:],H2))
    elif t.startswith('- '): st.append(Paragraph(t[2:],L,bulletText='\u2022'))
    elif t.startswith('**'): st.append(Paragraph('<b>'+t.strip('*')+'</b>',P))
    else: st.append(Paragraph(t,P))
SimpleDocTemplate('RESULTS.pdf',pagesize=(4.5*inch,8*inch),leftMargin=18,rightMargin=18,topMargin=20,bottomMargin=20,title='Reviewed retests').build(st)
