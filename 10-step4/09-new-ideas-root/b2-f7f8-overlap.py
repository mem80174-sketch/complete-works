
import re, os, glob, subprocess
B='/workspace/legal/09-new-ideas/'
def txt(p): return subprocess.run(['pdftotext',p,'-'],capture_output=True,text=True).stdout
packs0={
 '382':[B+'packet-382-interlocking-layers/src/PPA-382-spec.md',B+'packet-382-interlocking-layers/PPA-382-specification.pdf',B+'packet-382-interlocking-layers/PPA-382-drawings.pdf'],
 '383':[B+'packet-383-hybrid-store/src/PPA-383-spec.md',B+'packet-383-hybrid-store/PPA-383-specification.pdf',B+'packet-383-hybrid-store/PPA-383-drawings.pdf'],
 '384':[B+'packet-384-desiccant-cooling/src/PPA-384-spec.md',B+'packet-384-desiccant-cooling/PPA-384-specification.pdf',B+'packet-384-desiccant-cooling/PPA-384-drawings.pdf'],
 '386':[B+'ppa-386-lanes-draft/src/PPA-386-spec-v7-dec10.md',B+'ppa-386-lanes-draft/JX-PPA-040-specification-v7-dec10.pdf',B+'ppa-386-lanes-draft/JX-PPA-040-drawings-v5-dec10.pdf'],
}
packs={'F7':[B+'packet-B2-anatomy-sensing/src/PPA-B2F7-spec-built.md',B+'packet-B2-anatomy-sensing/PPA-B2F7-specification.pdf',B+'packet-B2-anatomy-sensing/PPA-B2F7-drawings.pdf'],'F8':[B+'packet-B2-see-through-relay/src/PPA-B2F8-spec-built.md',B+'packet-B2-see-through-relay/PPA-B2F8-specification.pdf',B+'packet-B2-see-through-relay/PPA-B2F8-drawings.pdf']}
import sys
extra=sys.argv[1:]  # optional extra files as name=path
for e in extra:
    k,p=e.split('=',1); packs[k]=[p]
def toks(t): return re.findall(r"[a-z0-9]+", t.lower())
def sh(t):
    w=toks(t); return {' '.join(w[i:i+7]) for i in range(len(w)-6)}
PS={}
for k,fs in packs.items():
    t='\n'.join(txt(f) if f.endswith('.pdf') else open(f).read() for f in fs)
    PS[k]=sh(t)
roots=[]
for r in ['trade-secrets-private','nuclear-private','12-nuclear-energy-only-review','private','private-log','syldrun-weekly','11-go-to-market/CATALOG-FULL-PRIVATE.md','11-go-to-market/CATALOG-BUYERS-SELLERS-PRIVATE.md','11-go-to-market/CATALOG-PER-ITEM-BREAKDOWN-PRIVATE.md','11-go-to-market/catalog-full-private-mobile','11-go-to-market/catalog-buyers-sellers-private-mobile']: roots.append('/workspace/legal/'+r)
for dp,dn,fn in os.walk('/workspace/legal'):
    for d in list(dn):
        if re.search(r'sealed|private|secret|nuclear',d,re.I) and 'packet-B2-' not in dp and 'ppa-386' not in dp: roots.append(os.path.join(dp,d))
roots.append('/workspace/private-scratch'); roots=sorted(set(roots))
files=[];seen=set()
for r in roots:
    if not os.path.exists(r): continue
    cand=[r] if os.path.isfile(r) else [os.path.join(dp,f) for dp,dn,fn in os.walk(r) for f in fn]
    for f in cand:
        if f in seen or 'project-ALL-WORDS' in f: continue
        seen.add(f)
        if (f.endswith(('.md','.txt','.csv','.json','.py','.html','.tsv','.log','.svg')) or '.bak' in f or '.md.' in f) and os.path.getsize(f)<60_000_000: files.append(f)
print('roots',len(roots),'files',len(files))
hits={k:set() for k in PS}
for f in files:
    try: t=open(f,errors='ignore').read()
    except Exception: continue
    S=sh(t)
    for k in PS: hits[k]|=(PS[k]&S)
for k in PS:
    print(k,'distinct hits',len(hits[k]))
    for h in sorted(hits[k])[:40]: print('   *',h)
