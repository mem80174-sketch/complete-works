import re, json, os, glob
LEG='/workspace/legal'
# ---- words index
W=open(f'{LEG}/WORDS-MASTER.txt').read().split('\n')
words={}  # key -> (date, text)
cur=None; buf=[]
def flush():
    global cur,buf
    if cur:
        k,date=cur
        txt=' '.join(x.strip() for x in buf).strip()
        if k not in words or len(words[k][1])<20: words[k]=(date,txt)
    cur=None; buf=[]
pat_t=re.compile(r'^\[?(t\d{3,4}u)\b[\s|,\]]*(.*)$')
pat_n=re.compile(r'^#(\d{4})\s+\[([^\]]+)\]')
for l in W:
    m=pat_n.match(l)
    if m:
        flush(); cur=('#'+m.group(1), m.group(2)); continue
    m=pat_t.match(l)
    if m:
        flush()
        rest=m.group(2)
        dm=re.match(r'([^\]]*?(?:AM|PM|PT|PST|\d{2}:\d{2})[^\]]*?)\]\s*(.*)',rest)
        if dm: date,txt=dm.group(1).strip(' |'),dm.group(2)
        else:
            dm2=re.match(r'((?:Mon|Tue|Wed|Thu|Fri|Sat|Sun|Nov|Dec)[^:]{0,40}\d{1,2}:\d{2}\s*[AP]M[^():]*)[:)]?\s*(.*)',rest)
            date,txt=(dm2.group(1),dm2.group(2)) if dm2 else ('',rest)
        cur=(m.group(1),date); buf=[txt]; continue
    if cur is not None:
        if len(buf)<40: buf.append(l)
flush()
json.dump(words,open('words_index.json','w'))
print('words keys',len(words))
# ---- master rows
L=open(f'{LEG}/INVENTIONS-MASTER.md').read().split('\n')
rows={}
for i,l in enumerate(L):
    if 325<=i<362: continue  # sweep table
    m=re.match(r'\|\s*#?(\d{1,3})\s*\|(.*)',l)
    if not m: continue
    n=int(m.group(1))
    if not (1<=n<=377) or n in rows: continue
    cells=[c.strip() for c in m.group(2).split('|')]
    rows[n]={'line':i+1,'cells':cells,'raw':l}
print('rows',len(rows))
for n,r in rows.items():
    c=r['cells']; r['name']=c[0]
    r['label']=c[1] if len(c)>1 else ''
    q=[x for x in c[1:] if '"' in x or '“' in x]
    r['quote']=q[0] if q else ''
    srcs=[x for x in c[1:] if re.search(r't\d{3,4}u|Nov 202|\d{1,2} Nov|AM PT|PM PT',x)]
    r['source']=srcs[-1] if srcs else (c[-1] if c else '')
    r['tids']=sorted(set(re.findall(r't\d{3,4}u',r['raw'])),key=lambda s:int(s[1:-1]))
json.dump(rows,open('master_rows.json','w'))
# ---- catalog cards
t=open(f'{LEG}/11-go-to-market/CATALOG-PER-ITEM-BREAKDOWN-PRIVATE.md').read()
cards={}
for x in re.split(r'\n### ',t.split('## Per-item cards')[1])[1:]:
    head=x.split('\n')[0]
    m=re.match(r'(#\S+)\s+—\s+(.*)',head)
    if not m: continue
    key=m.group(1); fs=re.search(r'\*\*Filing status:\*\*\s*(.*)',x); cmp_=re.search(r'\*\*C/M/P:\*\*\s*(\S+)',x)
    cards[key]={'name':m.group(2),'filing':fs.group(1).strip() if fs else '','cmp':cmp_.group(1) if cmp_ else ''}
json.dump(cards,open('catalog_cards.json','w'))
print('cards',len(cards), [k for k in cards if not re.match(r'#\d+$',k)][:40])
