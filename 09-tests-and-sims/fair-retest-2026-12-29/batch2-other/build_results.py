import json, csv
from reportlab.lib.pagesizes import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, KeepTogether
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from xml.sax.saxutils import escape
d=json.load(open('build_data.json'))
intro="Fair retests of the non-device inventions, Dec 29, 2026. Each test had its pass line written down before it ran. These are computer calculations, not physical builds. Where a first run had a mistake, the corrected run is the one reported and the mistake is recorded in the pre-registration file."
md=["# Fair retest results: non-device inventions","",intro,"","## Summary",""]
for e in d['entries']: md.append(f"- {e[0]}: {e[2]}")
for n,desc,v,kind,base,nums,val,cav,code in d['entries']:
    md+=["",f"## {n}","",desc,"",f"**Verdict: {v}**","",f"Kind of test: {kind}","",f"Baseline: {base}",""]
    md+=[f"- {x}" for x in nums]
    md+=["",f"Validation: {val}","",f"Caveats: {cav}","",f"Code: {', '.join('tests/'+c.strip()+'.py' for c in code.split(','))}"]
md+=["","## Parts lists and add-on filings","","These fold into their parent inventions and are not tested on their own.",""]
md+=[f"- {a}: folds into {b}." for _,a,b in d['mapping']]
md+=["","## Excluded","","- The defense-related group and the sensitive energy concept were not modeled. Both need review by qualified specialists.","","## Still to test",""]
md+=[f"- {n}: {desc}." for _,n,desc,s in d['remaining'] if s!='Excluded']
open('RESULTS.md','w').write("\n".join(md)+"\n")
with open('REMAINING.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['row','name','description','state'])
    for r in d['remaining']: w.writerow(r)
    for r,a,b in d['mapping']: w.writerow([r,a,'Folds into '+b,'Folded into parent'])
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
SimpleDocTemplate('RESULTS.pdf',pagesize=(4.5*inch,8*inch),leftMargin=18,rightMargin=18,topMargin=20,bottomMargin=20,title='Fair retest results').build(st)
