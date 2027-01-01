import re
from msgs_all import load as _load
P='/workspace/legal/WORDS-MASTER.txt'
def load():
    M=_load(); have={m['id'] for m in M}
    L=open(P,encoding='utf-8',errors='ignore').read().split('\n')
    # entries in the newer "tNNNNu, <date> (...): text" / "tNNNNu–tNNNNu (...)" formats that the old loader misses
    extra=[];cur=None
    for l in L:
        m=re.match(r'^(t\d+u)(?:[–-]t\d+u)?(?:, | \()(.{0,160}?)(?:\)|\)?):\s?(.*)$',l)
        if m and m.group(1) in {c['id'] for c in extra}:
            cur=next(c for c in extra if c['id']==m.group(1)); cur['txt'].append('[later entry] '+m.group(3)); continue
        if m and m.group(1) not in have:
            cur={'id':m.group(1),'date':m.group(2).strip(),'txt':[m.group(3)]}; extra.append(cur); have.add(m.group(1)); continue
        if cur is not None:
            if re.match(r'^(t\d+u|\[t\d+u|#\d{4} |\[20\d\d)',l): cur=None
            else: cur['txt'].append(l)
    for c in extra: c['txt']='\n'.join(c['txt']).strip()
    for m in M:
        out=[]
        for l in m['txt'].split('\n'):
            mm=re.match(r'^(t\d+u)(?:[–-]t\d+u)?(?:, | \()',l)
            if mm and mm.group(1)!=m['id']: break
            out.append(l)
        m['txt']='\n'.join(out).strip()
    def key(m):
        x=re.match(r'#(\d+)',m['id']); y=re.match(r't(\d+)u',m['id'])
        return (0,int(x.group(1))) if x else ((1,int(y.group(1))) if y else (2,0))
    return sorted(M+extra,key=key)
if __name__=='__main__':
    M=load(); print(len(M)); print([m['id'] for m in M[-20:]])
