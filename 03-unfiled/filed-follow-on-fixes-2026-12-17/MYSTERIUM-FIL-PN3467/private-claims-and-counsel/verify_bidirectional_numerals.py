#!/usr/bin/env python3
# Bi-directional reference-numeral check for MYSTERIUM-FIL-PN3467 (reads only; changes nothing)
import re, subprocess, json, sys
D='/workspace/legal/filed-follow-on-fixes-2026-12-17/MYSTERIUM-FIL-PN3467/'
def txt(p,f=None,l=None):
    a=['pdftotext','-layout']+(['-f',str(f),'-l',str(l)] if f else [])+[p,'-']
    return subprocess.run(a,capture_output=True,text=True).stdout
dp=D+'MYSTERIUM-FIL-PN3467-drawings.pdf'; sp=D+'MYSTERIUM-FIL-PN3467-specification.pdf'
n=int(re.search(r'Pages:\s+(\d+)',subprocess.run(['pdfinfo',dp],capture_output=True,text=True).stdout).group(1))
perfig={}
for i in range(1,n+1):
    t=txt(dp,i,i); fig=re.search(r'FIG\. (\d+)',t).group(1)
    t=re.sub(r'\b\d+/\d+\b','',t); t=re.sub(r'FIG\. \d+','',t); t=re.sub(r'STEP \d+','',t)
    perfig[fig]=set(re.findall(r'\b(\d{4})\b',t))
s=txt(sp); s1=re.sub(r'\s+',' ',s)
# per-figure paragraphs
bad=[]
for fig,nums in perfig.items():
    m=re.search(r'Referring to FIG\. %s \((.*?)\), the figure shows (.*?)(?=\[\d{4}\]| Part [IV]+ - )'%fig,s1)
    if m:
        tn=set(re.findall(r'\b(\d{4})\b',m.group(2)))
        if tn!=nums: bad.append((fig,'para',sorted(nums-tn),sorted(tn-nums)))
    else:
        m2=re.search(r'FIG\. %s shows the assembly sequence'%fig,s1)
        if not m2: bad.append((fig,'no paragraph'))
# parts tables: every numeral in tables drawn, every drawn numeral in tables
tab=set(re.findall(r'^\s*(\d{4})\s',s,re.M))
drawn=set().union(*perfig.values())
body=re.sub(r'\[\d{4}\]','',s1).replace('PN3467','').replace('2026','')
specnums=set(re.findall(r'(?<![\d/,.])(\d{4})(?![\d,/])',body))
res=dict(figures=len(perfig),drawn_numerals=len(drawn),table_numerals=len(tab),
 drawn_not_in_table=sorted(drawn-tab),table_not_drawn=sorted(tab-drawn),
 spec_text_not_drawn=sorted(specnums-drawn),drawn_not_in_spec_text=sorted(drawn-specnums),per_figure_mismatches=bad)
res['PASS']=not any([res['drawn_not_in_table'],res['table_not_drawn'],res['spec_text_not_drawn'],res['drawn_not_in_spec_text'],bad])
print(json.dumps(res,indent=1))
