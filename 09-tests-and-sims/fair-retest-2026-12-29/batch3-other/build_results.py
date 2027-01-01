import json, csv, collections
from reportlab.lib.pagesizes import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from xml.sax.saxutils import escape
rows=list(csv.DictReader(open('LEDGER.csv')))
C=[json.load(open(f"checkpoints/{r['audit_id']}.json")) for r in rows]
C.sort(key=lambda c:c['name'].lower())
T=[c for c in C if c['verdict']!='Excluded']
X=[c for c in C if c['verdict']=='Excluded']
cnt=collections.Counter(c['verdict'] for c in T)
md=["# Whole-system tests of the remaining filed inventions","",
f"{len(T)} inventions were tested as complete systems on the job each one is meant to do. Each result gives the whole-system outcome and, separately, what comes from the design itself. {len(X)} more were left out as outside the scope of this review. These are computer calculations, not physical builds.","",
"## Summary",""]
for k in ["Beats the standard","Competitive in a niche","No better","Worse","Can't be known without a lab","Not enough design detail"]:
    md.append(f"- {k}: {cnt.get(k,0)}")
md+=["","## Four earlier tests redone as whole systems","","The oil refinery, Dataplex, underwater tunnels and cargo hull were redone first. Their full write-up is also in redo/RESULTS.md."]
redo=open('redo/RESULTS.md').read().split('\n')
for l in redo[1:]:
    if l.startswith('### '): md.append('#### '+l[4:])
    elif l.startswith('## '): md.append('### '+l[3:])
    else: md.append(l)
md+=["","## Remaining inventions",""]
for c in T: md.append(f"- {c['name']}: {c['verdict']}")
for c in T:
    d=c['detail']
    md+=["",f"## {c['name']}","",d[0],"",f"**Verdict: {c['verdict']}**","",c['result'],"",f"Baseline: {c['baseline']}",""]
    md+=[f"- {x}" for x in d[1:]]
    if c['code'] and c['code']!='none': md+=["",f"Code: {c['code']}"]
md+=["","## Left out of this review","","These were outside the scope of this review and were not tested.",""]
md+=[f"- {c['name']}" for c in X]
open('RESULTS.md','w').write("\n".join(md)+"\n")
ss=getSampleStyleSheet()
H1=ParagraphStyle('h1',parent=ss['Heading1'],fontSize=15,leading=18)
H2=ParagraphStyle('h2',parent=ss['Heading2'],fontSize=12.5,leading=15,spaceBefore=10)
H3=ParagraphStyle('h3',parent=ss['Heading3'],fontSize=11.5,leading=14,spaceBefore=8)
H4=ParagraphStyle('h4',parent=ss['Heading4'],fontSize=10.5,leading=13,spaceBefore=6)
P=ParagraphStyle('p',parent=ss['BodyText'],fontSize=10,leading=13,spaceAfter=4)
L=ParagraphStyle('l',parent=P,leftIndent=10,bulletIndent=0)
st=[]
for line in md:
    if not line.strip(): continue
    t=escape(line)
    for pre,s in (('# ',H1),('## ',H2),('### ',H3),('#### ',H4)):
        if t.startswith(pre): st.append(Paragraph(t[len(pre):],s)); break
    else:
        if t.startswith('- '): st.append(Paragraph(t[2:],L,bulletText='\u2022'))
        elif t.startswith('**'): st.append(Paragraph('<b>'+t.strip('*')+'</b>',P))
        else: st.append(Paragraph(t,P))
SimpleDocTemplate('RESULTS.pdf',pagesize=(4.5*inch,8*inch),leftMargin=18,rightMargin=18,topMargin=20,bottomMargin=20,title='Whole-system tests').build(st)
