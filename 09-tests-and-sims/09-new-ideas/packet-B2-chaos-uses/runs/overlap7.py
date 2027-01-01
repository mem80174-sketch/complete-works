#!/usr/bin/env python3
# 7-word overlap scan of B2 packet texts against sealed, private, nuclear and trade-secret roots (read only; nothing copied out)
import os, re, sys, subprocess, json, hashlib
ROOT='/workspace/legal'
KEYS=('sealed','trade-secret','trade_secret','private','nuclear','syldrun')
EXT=('.md','.txt','.json','.html','.py','.csv','.tsv')
SKIP=('/.lake/','/.git/','venv','/site-packages/','/node_modules/')
def toks(t): return re.findall(r"[a-z0-9]+(?:'[a-z]+)?", t.lower())
def shingles(t,n=7):
    w=toks(t); return {hashlib.md5(' '.join(w[i:i+n]).encode()).digest()[:8] for i in range(len(w)-n+1)}
roots=[]; S=set(); nfiles=0
for dp,dn,fn in os.walk(ROOT):
    if any(s in dp+'/' for s in SKIP): dn[:]=[]; continue
    low=dp.lower()
    if 'packet-b2-' in low or 'batch2-b2-work' in low: continue
    if not any(k in low for k in KEYS): continue
    for f in fn:
        if not f.endswith(EXT): continue
        p=os.path.join(dp,f)
        try:
            if os.path.getsize(p)>4_000_000: continue
            S|=shingles(open(p,errors='ignore').read()); nfiles+=1
        except Exception: pass
print('root files',nfiles,'shingles',len(S))
res={}
for pk in sys.argv[1:]:
    hits=[]
    for dp,dn,fn in os.walk(pk):
        if '/backups' in dp or '/superseded' in dp: continue
        for f in fn:
            p=os.path.join(dp,f)
            if f.endswith('.pdf'):
                if 'SB-15A' in f: continue
                t=subprocess.run(['pdftotext',p,'-'],capture_output=True,text=True).stdout
            elif f.endswith(('.md','.html')): t=open(p,errors='ignore').read()
            else: continue
            w=toks(t)
            for i in range(len(w)-6):
                h=hashlib.md5(' '.join(w[i:i+7]).encode()).digest()[:8]
                if h in S: hits.append((os.path.relpath(p,pk),' '.join(w[i:i+7])))
    uniq=sorted(set(h[1] for h in hits))
    res[pk]=dict(hit_windows=len(hits),unique=len(uniq),samples=uniq[:400])
json.dump(res,open('/workspace/legal/09-new-ideas/batch2-B2-work/OVERLAP-7WORD.json','w'),indent=1)
for k,v in res.items(): print(k.split('/')[-1],v['hit_windows'],v['unique'])
