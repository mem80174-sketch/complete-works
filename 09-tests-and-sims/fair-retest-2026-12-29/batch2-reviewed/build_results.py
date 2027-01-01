import json, subprocess, os
from reportlab.lib.pagesizes import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from xml.sax.saxutils import escape
E=json.load(open('entries.json'))
os.makedirs('checkpoints',exist_ok=True)
for i,e in enumerate(E,1):
    outs={}
    for c in e['code']:
        if c.startswith('..'):
            p='/workspace/legal/fair-retest-2026-12-29/'+c[3:].replace('tests/','checkpoints/')+'.json'
            outs[c]=json.load(open(p))
        else:
            outs[c]=json.loads(subprocess.run(['python3',f'tests/{c}.py'],capture_output=True,text=True,check=True).stdout)
    json.dump({'entry':e,'outputs':outs},open(f'checkpoints/{i:02d}.json','w'),indent=1)
def cp(c): return ('/workspace/legal/fair-retest-2026-12-29/'+c[3:]+'.py') if c.startswith('..') else f'tests/{c}.py'
md=["# Reviewed retests of the non-device inventions","","Each of the 15 earlier retests was checked against the filed design and later work. Three were kept and twelve were redone. Pass lines for the redone tests were written before they ran. These are computer calculations, not physical builds.","","## Summary",""]
for e in E: md.append(f"- {e['n']}: {e['v']}")
for e in E:
    md+=["",f"## {e['n']}","",e['d'],"",f"**Verdict: {e['v']}**",""]
    if e.get('scope'): md+=[e['scope'],""]
    md+=[f"Baseline: {e['base']}",""]+[f"- {x}" for x in e['nums']]
    md+=["",f"What changed: {e['chg']}","",f"Validation: {e['val']}","",f"Caveats: {e['cav']}","",f"Code: {', '.join(cp(c) for c in e['code'])}"]
open('RESULTS.md','w').write("\n".join(md)+"\n")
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
