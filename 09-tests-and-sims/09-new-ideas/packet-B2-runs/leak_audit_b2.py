import os,re,subprocess,sys,glob,json
os.chdir('repo-path/legal')
PK={'LG':'09-new-ideas/packet-B2-gel-ring-lightgate','WS':'09-new-ideas/packet-B2-waste-energy-hubs','PP':'09-new-ideas/packet-B2-pipe-protection-sensing','GR':'09-new-ideas/packet-B2-gravity-uses'}
def toks(s): return re.findall(r"[a-z0-9']+",s.lower)
G={}; TXT={}
for k,d in PK.items:
    txt=open(glob.glob(d+'/src/*-spec.md')[0]).read
    for f in sorted(glob.glob(d+'/src/figs/FIG-*.svg')): txt+=' '+' '.join(re.findall(r'>([^<>]+)</text>',open(f).read))
    TXT[k]=txt; t=toks(txt)
    for i in range(len(t)-6): G.setdefault(tuple(t[i:i+7]),set).add(k)
roots=['trade-secrets-private','nuclear-private','09-new-ideas/private-science','syldrun-weekly','12-nuclear-energy-only-review']
for dp,dn,fn in os.walk('.'):
    b=os.path.basename(dp).lower
    if (b.startswith('sealed') or b=='private-notes') and '/backups' not in dp: roots.append(dp[2:])
roots=sorted(set(r for r in roots if os.path.isdir(r))); files=0; hits=[]
for r in roots:
    for dp,dn,fn in os.walk(r):
        for f in fn:
            p=os.path.join(dp,f); files+=1
            try:
                if f.endswith('.pdf'): s=subprocess.run(['pdftotext',p,'-'],capture_output=True,text=True,timeout=60).stdout
                elif f.endswith(('.tgz','.gz','.zip','.png','.jpg','.jpeg','.tar')): continue
                else: s=open(p,errors='ignore').read
            except Exception: continue
            w=toks(s)
            for i in range(len(w)-6):
                kk=tuple(w[i:i+7])
                if kk in G: hits.append((p,' '.join(kk),sorted(G[kk])))
seen={}
for p,k,pk in hits: seen.setdefault(k,(p,pk))
# positive control
ctrl=None
# source-catalog overlap (verbatim quotes of the informal notes); file is read in code only
wl=open('WORDS-MASTER.txt',errors='ignore').read.split('\n')
wlhits={}
for li,line in enumerate(wl,1):
    if li==512: continue
    w=toks(line)
    for i in range(len(w)-6):
        kk=tuple(w[i:i+7])
        if kk in G: wlhits.setdefault(' '.join(kk),sorted(G[kk]))
TERMS=['syldrun','pn-8h','pn-5','alchemy','nuclear','weapon','stun','heliomesh','military','birth','phone','trap','ion trap','trapped','spider','capsule','light-being','light being','bible','jesus','god ','lesser reality','holdgate','space','orbit','rocket','missile','combat','armor','blast','golden ratio timing']
term={k:{t:TXT[k].lower.count(t) for t in TERMS if TXT[k].lower.count(t)} for k in TXT}
print(json.dumps(dict(roots=len(roots),files=files,sealed_hits=seen,wordslog_hits=wlhits,terms=term),indent=1,default=str))
