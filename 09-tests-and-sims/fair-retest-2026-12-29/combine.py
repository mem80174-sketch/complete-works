import re,unicodedata
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from xml.sax.saxutils import escape
L=lambda f:open(f).read().split('\n')
def demote(ls): return ['#'+l if l.startswith('#') else l for l in ls]
out=["# Retest results for every invention","December 29, 2026. Private.",
"## Read this first",
"These are rough computer estimates, not physical tests and not a final judgment on any invention.",
"Parts 1 to 3 were checked twice. Parts 4 and 5 are a quick single pass, mostly short back-of-envelope calculations, and some compare a design with a standard version of the same idea. Treat those as a first look only.",
"Parts 2 and 3 were done before the whole-system approach and often judge one feature of an invention.",
"\"No better\" usually means the design works about as well as the best known alternative, often because much of it uses known techniques. It does not mean the idea fails.",
"The saved log of your messages ends December 23, so later details may have been missed.",
"# Part 1. The four you questioned, redone as whole systems"]
out+=L('batch3-other/redo/RESULTS.md')[1:]
out+=["# Part 2. Main device and computing inventions"]+demote(L('batch1-reviewed/RESULTS.md')[15:173])
out+=["# Part 3. Other earlier inventions"]
keep=False
for l in L('batch2-reviewed/RESULTS.md')[22:]:
    if l.startswith('## '): keep=l[3:] not in ('Dataplex','Underwater barge tunnel','Cargo hull','Oil refinery')
    if keep: out.append(l)
out+=["# Part 4. Quick pass: remaining devices, unfiled ideas and trade secrets"]+L('batch3-devices/RESULTS.md')[14:]
out+=["# Part 5. Quick pass: remaining filed inventions"]+L('batch3-other/RESULTS.md')[149:]
out=[l for l in out if l.strip() and not l.startswith('Code:') and not l.startswith('Changed from the first pass') and not l.startswith('What changed:')]
txt='\n'.join(out)
open('ALL-RESULTS.md','w').write(txt)
rep={'—':', ','–':'-','’':"'",'‘':"'",'“':'"','”':'"','µ':'u','μ':'u','≈':'about ','≤':'<=','≥':'>=','→':' to ','ø':'o','Ø':'O','−':'-','₂':'2','³':'3','²':'2'}
def clean(s):
    for k,v in rep.items(): s=s.replace(k,v)
    s=s.replace('`','')
    s=''.join(c if ord(c)<256 else (unicodedata.normalize('NFKD',c).encode('ascii','ignore').decode() or ' ') for c in s)
    s=escape(s)
    return re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',s)
doc=SimpleDocTemplate('All-retest-results.pdf',pagesize=(110*mm,200*mm),leftMargin=7*mm,rightMargin=7*mm,topMargin=8*mm,bottomMargin=8*mm,title='Retest results for every invention')
h1=ParagraphStyle('h1',fontName='Helvetica-Bold',fontSize=15,leading=19,spaceBefore=8,spaceAfter=6,keepWithNext=1)
h2=ParagraphStyle('h2',fontName='Helvetica-Bold',fontSize=12.5,leading=16,spaceBefore=10,spaceAfter=4,keepWithNext=1)
h3=ParagraphStyle('h3',fontName='Helvetica-Bold',fontSize=11.5,leading=14,spaceBefore=9,spaceAfter=3,keepWithNext=1)
b=ParagraphStyle('b',fontName='Helvetica',fontSize=10.5,leading=14,spaceAfter=4)
li=ParagraphStyle('li',parent=b,leftIndent=10,bulletIndent=0,spaceAfter=2)
v=ParagraphStyle('v',parent=b,fontName='Helvetica-Bold',keepWithNext=1)
S=[]
for l in out:
    m=re.match(r'(#+) (.*)',l)
    if m: S.append(Paragraph(clean(m[2]),[h1,h2,h3,h3][min(len(m[1]),4)-1]))
    elif l.lstrip().startswith('- '): S.append(Paragraph(clean(l.lstrip()[2:]),li,bulletText='\u2022'))
    elif l.startswith('Verdict'): S.append(Paragraph(clean(l),v))
    else: S.append(Paragraph(clean(l),b))
doc.build(S)
