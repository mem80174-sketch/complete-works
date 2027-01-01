import os,re,subprocess,sys
D='09-new-ideas/ppa-386-lanes-draft/'
txt=open(D+'src/PPA-386-spec-v5-dec10.md').read()
import glob
for f in sorted(glob.glob(D+'src/FIG-*.svg')): txt+=' '.join(re.findall(r'>([^<>]+)</text>',open(f).read()))
def toks(s): return re.findall(r"[a-z0-9']+",s.lower())
t=toks(txt); G={}
for i in range(len(t)-6): G.setdefault(tuple(t[i:i+7]),i)
roots=['trade-secrets-private','nuclear-private']
for dp,dn,fn in os.walk('.'):
    if os.path.basename(dp).lower().startswith('sealed') and 'backups' not in dp.split(os.sep)[:2]: roots.append(dp[2:])
roots=sorted(set(roots)); files=0; hits=[]
for r in roots:
    for dp,dn,fn in os.walk(r):
        for f in fn:
            p=os.path.join(dp,f); files+=1
            try:
                if f.endswith('.pdf'): s=subprocess.run(['pdftotext',p,'-'],capture_output=True,text=True).stdout
                elif f.endswith(('.tgz','.gz','.zip','.png','.jpg')): continue
                else: s=open(p,errors='ignore').read()
            except Exception: continue
            w=toks(s)
            for i in range(len(w)-6):
                k=tuple(w[i:i+7])
                if k in G: hits.append((p,' '.join(k)))
print('roots',len(roots),'files',files,'hits',len(hits))
seen=set()
for p,k in hits:
    if (k) in seen: continue
    seen.add(k); print(p,'|',k)
terms=['syldrun','syl ','mobius','möbius','guard','observer','trade secret','sealed','erin','nuclear','military','weapon','hmobius','psandln','hsandln','knob']
low=txt.lower()
print({x:low.count(x) for x in terms if low.count(x)})
