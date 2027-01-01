import os,re,glob
os.umask(0o077)
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, CondPageBreak, KeepTogether, Table, TableStyle
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from xml.sax.saxutils import escape
D='/workspace/legal/every-invention-audit-2026-12-29'
fr=glob.glob('/usr/share/fonts/**/DejaVuSans.ttf',recursive=True)
pdfmetrics.registerFont(TTFont('F',fr[0])); pdfmetrics.registerFont(TTFont('FB',fr[0].replace('DejaVuSans.ttf','DejaVuSans-Bold.ttf')))
pdfmetrics.registerFontFamily('F',normal='F',bold='FB',italic='F',boldItalic='FB')
B=ParagraphStyle('b',fontName='F',fontSize=11,leading=15,spaceAfter=6)
H1=ParagraphStyle('1',fontName='FB',fontSize=17,leading=21,spaceAfter=8)
H2=ParagraphStyle('2',fontName='FB',fontSize=14,leading=18,spaceBefore=10,spaceAfter=6,textColor=colors.HexColor('#1f3a5f'))
H3=ParagraphStyle('3',fontName='FB',fontSize=11.5,leading=15,spaceBefore=8,spaceAfter=3)
SM=ParagraphStyle('s',fontName='F',fontSize=9.5,leading=12.5,spaceAfter=6,textColor=colors.HexColor('#444444'))
LI=ParagraphStyle('l',parent=B,leftIndent=12,bulletIndent=0)
TC=ParagraphStyle('t',fontName='F',fontSize=9,leading=11)
def inl(t): return re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',escape(t))
st=[]; tab=[]; cur=None
def flush():
    global tab,cur
    if tab:
        t=Table([[Paragraph(inl(c),TC) for c in r] for r in tab],colWidths=[112,40,48,52,40])
        t.setStyle(TableStyle([('GRID',(0,0),(-1,-1),0.4,colors.grey),('BACKGROUND',(0,0),(-1,0),colors.HexColor('#e8eef5')),('VALIGN',(0,0),(-1,-1),'MIDDLE')]))
        st.extend([t,Spacer(1,8)]); tab=[]
    if cur: st.append(KeepTogether(cur)); cur=None
for l in open(D+'/AUDIT.md').read().splitlines():
    if l.startswith('|'):
        c=[x.strip() for x in l.strip('|').split('|')]
        if set(''.join(c))<=set('-'): continue
        tab.append(c); continue
    if tab: flush()
    if not l.strip(): continue
    if l.startswith('# '): st.append(Paragraph(inl(l[2:]),H1))
    elif l.startswith('## '): flush(); st.append(CondPageBreak(140)); st.append(Paragraph(inl(l[3:]),H2))
    elif l.startswith('### '): flush(); cur=[Paragraph(inl(l[4:]),H3)]
    elif l.startswith('- '): st.append(Paragraph(inl(l[2:]),LI,bulletText='\u2022'))
    elif cur is not None: cur.append(Paragraph(inl(l),SM if l.startswith('Outside risk') else B))
    else: st.append(Paragraph(inl(l),B))
flush()
def pn(c,d):
    c.setFont('F',8); c.drawCentredString(170,14,str(d.page))
SimpleDocTemplate(D+'/AUDIT.pdf',pagesize=(340,620),leftMargin=20,rightMargin=20,topMargin=22,bottomMargin=28,title='Every invention audit').build(st,onFirstPage=pn,onLaterPages=pn)
