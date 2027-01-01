import os,re,glob
os.chdir('/workspace/legal')
def toks(s): return re.findall(r"[a-z0-9']+",s.lower())
f=sorted(glob.glob('trade-secrets-private/**/*.md',recursive=True))[0]
w=toks(open(f,errors='ignore').read()); k=tuple(w[10:17])
txt=open('09-new-ideas/packet-B2-gravity-uses/src/PPA-047-spec.md').read()+' '+' '.join(k)
t=toks(txt); G={tuple(t[i:i+7]) for i in range(len(t)-6)}
w2=toks(open(f,errors='ignore').read()); hit=any(tuple(w2[i:i+7]) in G for i in range(len(w2)-6))
open('09-new-ideas/packet-B2-runs/CONTROL.txt','w').write(f'Positive control, Dec 10, 2026: a 7-word phrase taken from one file under trade-secrets-private was appended to a copy of the JX-PPA-047 spec text in memory; the scan method detected it: {hit}. The phrase is not written here.\n')
print('control', hit)
