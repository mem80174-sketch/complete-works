import re,json
FS='../'
Q=[]
def add(i,src,t): Q.append(dict(id=i,src=src,text=re.sub(r'\s+',' ',t).strip()))
# CPU-OPEN 1..46
for l in open(FS+'CPU-OPEN-PROBLEMS-2026-11-18.md',encoding='utf-8'):
    m=re.match(r'\*\*(\d+[a-f]?)\. (.*)',l)
    if m: add('Q'+m.group(1),'CPU-OPEN',m.group(2).replace('**',' '))
for f,src in (('FULL-REPORT-POOL-2026-11-18.md','POOL'),('BIOMIMETIC-LIBRARIES-2026-11-18.md','BIO'),('DERATING-2026-11-18.md','DERATING')):
    for l in open(FS+f,encoding='utf-8'):
        m=re.match(r'\*\*(\d+)\. (.*)',l)
        if m and int(m.group(1))>=47:
            if f.startswith('FULL') and int(m.group(1))>66: continue
            add('Q'+m.group(1),src,m.group(2).replace('**',' '))
for l in open(FS+'FULL-REPORT-REDO2-2026-11-18.md',encoding='utf-8'):
    m=re.match(r'\*\*(F\d)\. (.*)',l)
    if m: add(m.group(1),'REDO2',m.group(2).replace('**',' '))
    m=re.match(r'\*\*(\d+)\. (.*)',l)
    if m and int(m.group(1))>=86: add('Q'+m.group(1),'REDO2',m.group(2).replace('**',' '))
    m=re.match(r'\*\*(P-\d+)\.\*\* (.*)',l)
    if m: add(m.group(1),'OPTIONS',m.group(2))
json.dump(Q,open('questions.json','w'),indent=1,ensure_ascii=False)
from collections import Counter
print(len(Q),Counter(q['src'] for q in Q)); print([q['id'] for q in Q if q['src']=='POOL'][:3])
ids=[q['id'] for q in Q]; print([i for i in ids if ids.count(i)>1])
