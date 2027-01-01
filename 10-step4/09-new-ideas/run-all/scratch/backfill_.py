import re
P='/workspace/legal/WORDS-MASTER.txt'
L=open(P,encoding='utf-8').read().split('\n')
V={
'':"5 please",
'':"?",
'':"",
'':".",
'':"Then 1-5 is solid 👌",
'':"",
'':".",
'':"?",
'':" 🙃",
'':".",
'':"()",
'':".",
'':"Wasn't done hit send by accident",
'':".",
'':"C3 is a yes.",
'':"",
'':"",
'':"",
'':"",
'':". 🤔",
'':".",
'':"?",
'':"",
}
W={'':'between ~4:45 PM () and ~5:05 PM ()','':'between ~5:05 PM and ~5:17 PM','':'between ~5:17 PM and ~5:23 PM',
   '':'between ~5:29 PM and ~5:38 PM','':'between ~5:38 PM and ~5:49 PM','':'between ~5:49 PM and ~6:56 PM','':'~8:03 PM'}
def when(t):
    n=int(t[1:-1])
    if 3158<=n<=3162: return W['']
    if 3170<=n<=3171: return W['']
    if 3175<=n<=3186: return W['']
    return W[t]
TAG=' PST (verbatim, relayed; corrected-to-full , replacing missing/compiled/summary entry):'
def blk(t): return ['[%s] Nov 27, 2026, %s%s'%(t,when(t),TAG),V[t],'']
def idx(prefix): 
    i=[k for k,l in enumerate(L) if l.startswith(prefix)]; assert len(i)==1,(prefix,i); return i[0]
# 1) : replace summary header+line
i=idx(''); assert L[i+1].startswith('[RELAY SUMMARY]'); L[i:i+2]=blk('')[:2]
# 2) compiled block - -> individual entries
i=idx('[-]'); j=idx('')
new=[]; [new.extend(blk('t%du'%n)) for n in range(3175,3187)]
L[i:j]=new
# 3) inserts before anchors (do from bottom up)
for anchor,ids in [('',['']),('',['','']),('',['']),('',['']),('',['','','','',''])]:
    i=idx(anchor); ins=[]; [ins.extend(blk(t)) for t in ids]; L[i:i]=ins
open(P,'w',encoding='utf-8').write('\n'.join(L))
print('ok')
