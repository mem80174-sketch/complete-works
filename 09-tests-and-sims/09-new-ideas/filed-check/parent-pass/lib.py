import re,sys,csv
B='/workspace/legal/09-new-ideas/filed-check-'
pdfs=[l.rstrip('\n').split('\t') for l in open(f'{B}/work/pdfs.tsv')]
ORDER=[p[0] for p in pdfs]
DATE={'PPA-1':'Nov 23','PPA-2':'Nov 23','PPA-3':'Nov 23','PPA-4':'Nov 23','PPA-5':'Nov 23','PPA-6':'Nov 23','PPA-FS-A':'Nov 23','PPA-FS-B':'Nov 23','PPA-FS-C':'Nov 23','PPA-FS-D':'Nov 23','PPA-FS-E':'Nov 23','PPA-FS-F':'Nov 23','PPA-FS-G':'Nov 23','PPA-14':'Nov 23','PPA-15':'Nov 23','PPA-16':'Nov 24','PPA-17':'Nov 24','PPA-18':'Nov 24','PPA-20C':'Nov 30','PPA-19':'Nov 30','PPA-20A':'Nov 30','PPA-20B':'Nov 30','PN-4':'Nov 30','PN-3':'Nov 30','PN-6':'Nov 30','PPA-20D':'Nov 30','PN-7':'Nov 30','PN-8A':'Nov 30 PT (USPTO Dec 1)','PN-8BC':'Nov 30 PT (USPTO Dec 1)','PN-8D':'Nov 30 PT (USPTO Dec 1)','PN-8E1':'Nov 30 PT (USPTO Dec 1)','PN-8E2':'Nov 30 PT (USPTO Dec 1)','PN-9A':'Dec 1','PN-9B':'Dec 1'}
APP={p[0]:p[1] for p in pdfs}
pages={}
for n in ORDER:
    t=open(f'{B}/parent-pass/txt/{n}.txt',errors='ignore').read()
    pages[n]=[re.sub(r'\s+',' ',x) for x in t.split('\f')]
W=open('/workspace/legal/WORDS-MASTER.txt',errors='ignore').read().split('\n')
hdr=re.compile(r'^(#\d{4} \[[^\]]+\]|\[t\d+u[^\]]*\]|\[\d{4}-\d\d-\d\d t\d+u\]|\[t\d+u\])')
def wid(i):
    j=i
    while j>=0:
        m=hdr.match(W[j])
        if m: return m.group(1)[:70], j+1
        j-=1
    return '?',0
def sp(rx, only=None, ctx=90, maxper=3):
    r=re.compile(rx,re.I); out=[]
    for n in ORDER:
        if only and n not in only: continue
        k=0
        for pi,pg in enumerate(pages[n],1):
            for m in r.finditer(pg):
                out.append(f'  {n} p.{pi}: ...{pg[max(0,m.start()-ctx):m.end()+ctx]}...'); k+=1
                break
            if k>=maxper: break
    print(f'SPEC /{rx}/: {len(out)} hits'); print('\n'.join(out[:40]))
def ww(rx, ctx=160, maxn=12):
    r=re.compile(rx,re.I); n=0
    for i,l in enumerate(W):
        m=r.search(l)
        if m:
            h,ln=wid(i); print(f'  WORDS L{i+1} [{h}] ...{l[max(0,m.start()-ctx):m.end()+ctx]}...'); n+=1
            if n>=maxn: break
    print(f'WORDS /{rx}/: shown {n}')
led={x['row']:x for x in csv.DictReader(open('/workspace/legal/09-new-ideas/chain-coverage-/CHAIN-LEDGER-.csv')) if x['kind']=='ROW'}
def row(r):
    x=led[str(r)]
    print(f"ROW #{r}: {x['plain_name']}\n  his_words: {x['his_words'][:700]}\n  src: {x['words_source_date'][:300]}\n  filed: {x['filed_app']} quote: {x['filed_quote'][:300]}\n  review: {x['review']}")
def qpage(n,q):
    q=re.sub(r'\s+',' ',q).strip().rstrip('…').strip()
    for L in (60,40,25):
        s=q[:L]
        if len(s)<15: break
        for pi,pg in enumerate(pages.get(n,[]),1):
            if s.lower() in pg.lower(): return pi
    return None
def refs(r, tids=()):
    pats=[r'\[#%s\]'%r, r'item #%s \('%r, r'row #%s\b'%r]+[re.escape(t) for t in tids]
    for p in pats:
        hits=[]
        for n in ORDER:
            for pi,pg in enumerate(pages[n],1):
                m=re.search(p,pg)
                if m: hits.append(f'{n} p.{pi}')
        print(f'   refs /{p}/: {", ".join(hits[:12])}{" ..." if len(hits)>12 else ""}')
