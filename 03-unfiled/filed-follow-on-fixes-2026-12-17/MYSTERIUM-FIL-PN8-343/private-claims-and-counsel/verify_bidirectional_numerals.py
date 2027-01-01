#!/usr/bin/env python3
# Bi-directional reference-numeral check for MYSTERIUM-FIL-PN8-343 (reads only; changes nothing).
# filed-numerals.json = numerals read from the filed PN-8 section-10 parts lists and section-9 chain entries,
# and the six FIG. 1-6 family lists of 64/218,343 (filed text, read-only).
import re, subprocess, json, os
D=os.path.dirname(os.path.abspath(__file__))+'/'
P=D+'../MYSTERIUM-FIL-PN8-343-specification.pdf'
J=json.load(open(D+'filed-numerals.json'))
t=subprocess.run(['pdftotext','-layout',P,'-'],capture_output=True,text=True).stdout
heads=[(m.start(),m.group(1)) for m in re.finditer(r'\n\s*PART ([A-F]) - ',t)]
heads.append((re.search(r'\n\s*TAMPER PROTECTION\s*\n',t).start(),'END'))
sec={heads[i][1]:t[heads[i][0]:heads[i+1][0]] for i in range(len(heads)-1)}
M={'PN-8A':'A','PN-8BC':'B','PN-8D':'C','PN-8E1':'D','PN-8E2':'E','64/218,343':'F'}
res={}; allpass=True
for k,L in M.items():
    s=sec[L]
    if k=='64/218,343': need=set(n for v in J[k]['families'].values() for n in v)
    else: need=set(J[k]['parts_list_numerals'])|set(J[k]['section9_numerals'])
    listed=set(m.group(1) for m in re.finditer(r'^\s{0,2}(\d{2,5}[a-z]?)\s{2,}\S',s,re.M))
    flat=re.sub(r'\s+',' ',s)
    orders=' '.join(re.findall(r'Assembly order for .*?(?=\[\d{4}\]|Part [A-F], |$)',flat))
    in_orders=set(x for x in need if re.search(r'(?<![\d.,/])'+re.escape(x)+r'(?!\d|,\d|/|[a-z])',orders))
    r=dict(filed_numerals=len(need),listed=len(listed),filed_not_listed=sorted(need-listed),listed_not_filed=sorted(listed-need),not_in_assembly_order=sorted(need-in_orders))
    r['PASS']=not(r['filed_not_listed'] or r['listed_not_filed'] or r['not_in_assembly_order'])
    allpass&=r['PASS']; res[k]=r
res['ALL_PASS']=allpass
print(json.dumps(res,indent=1))
