import re,sys
T='/workspace/legal/filings-rigor-review-2026-12-28/work/txt/'
texts={}
for n in range(1,62):
    raw=open(T+f'{n:02d}.txt',errors='ignore').read()
    texts[n]=re.sub(r'\s+',' ',raw)
def search(pattern, only=None, width=90):
    rx=re.compile(pattern, re.I)
    res=[]
    for n,t in texts.items():
        if only and n not in only: continue
        ms=list(rx.finditer(t))
        if ms:
            res.append((n,len(ms),[t[max(0,m.start()-width):m.end()+width] for m in ms[:2]]))
    return res
if __name__=='__main__':
    pat=sys.argv[1]
    only=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 and sys.argv[2] else None
    res=search(pat, only)
    print('TERM:', pat, '| filings hit:', [ (n,c) for n,c,_ in res])
    shown=0
    for n,c,ex in res:
        for e in ex[:1]:
            if shown<6: print(f'   {n:02d}: ...{e}...')
            shown+=1
