#!/usr/bin/env python3
# Bi-directional reference-numeral check for MYSTERIUM-FIL-FS1519 (reads only; changes nothing).
# Source of drawn numerals: filed-drawing-numerals-from-OCR.json (text layer or OCR of the filed drawing PDFs, read-only).
import re, subprocess, json, os
D=os.path.dirname(os.path.abspath(__file__))+'/'
P=D+'../MYSTERIUM-FIL-FS1519-specification.pdf'
J=json.load(open(D+'filed-drawing-numerals-from-OCR.json'))
LET={'PPA-FS-A':'A','PPA-FS-B':'B','PPA-FS-C':'C','PPA-FS-D':'D','PPA-FS-E':'E','PPA-FS-F':'F','PPA-FS-G':'G','PPA-15':'H','PPA-17':'J','PPA-18':'K','PPA-19':'L'}
t=subprocess.run(['pdftotext','-layout',P,'-'],capture_output=True,text=True).stdout
heads=[(m.start(),m.group(1)) for m in re.finditer(r'\n\s*PART ([A-L]) - ',t)]
heads.append((re.search(r'\n\s*TAMPER PROTECTION\s*\n',t).start(),'END'))
sec={heads[i][1]:t[heads[i][0]:heads[i+1][0]] for i in range(len(heads)-1)}
res={}; allpass=True
for k,L in LET.items():
    s=sec[L]
    table=set(m.group(1) for m in re.finditer(r'^\s{0,3}(\d{1,5}[a-z]?)\s{2,}\S',s,re.M))
    shared=set()
    for m in re.finditer(r'shared with Part [A-L] \(same part.*?\): (.*?)\. In Part',re.sub(r'\s+',' ',s)):
        shared|=set(x.strip() for x in m.group(1).split(','))
    listed=table|shared
    need=set(J[k]['checked_numerals'])
    s1=re.sub(r'\s+',' ',s)
    steps=' '.join(re.findall(r'Step \d+\..*?(?=Step \d+\.|$)',s1))
    in_steps=set(x for x in need if re.search(r'(?<![\d.,/])'+re.escape(x)+r'(?!\d|,\d|/|[a-z])',steps))
    r=dict(drawn_checked=len(need),listed=len(listed),drawn_not_listed=sorted(need-listed),listed_not_drawn=sorted(listed-need),drawn_not_in_assembly_steps=sorted(need-in_steps))
    r['PASS']=not(r['drawn_not_listed'] or r['listed_not_drawn'] or r['drawn_not_in_assembly_steps'])
    allpass&=r['PASS']; res[k]=r
res['ALL_PASS']=allpass
print(json.dumps(res,indent=1))
