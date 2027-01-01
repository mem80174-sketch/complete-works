import re,glob,os,sys,json
T={os.path.basename(f)[:-4]:re.sub(r'\s+',' ',open(f).read()) for f in glob.glob('filed-text/*.txt')}
BAD=re.compile(r'known on its own|none is claimed|standing alone|BACKGROUND|CN \d{6}|US \d,\d{3},\d{3}',re.I)
def g(rx,n=1):
    out=[]
    for app,t in T.items():
        hits=[m for m in re.finditer(rx,t,re.I)]
        good=[]
        for m in hits:
            s=t.rfind('. ',0,m.start())+2; e=t.find('. ',m.end()); e=e if e>0 else m.end()+200
            sn=t[s:e+1]
            if not BAD.search(sn): good.append(sn[:230])
        if good: out.append((app,len(good),good[0]))
    return sorted(out,key=lambda x:-x[1])
if __name__=='__main__':
    for line in open(sys.argv[1]):
        line=line.strip()
        if not line or line.startswith('#'): continue
        k,rx=line.split('\t',1)
        r=g(rx)
        print(k, '=>', '; '.join(f'{a}:{c}' for a,c,_ in r[:5]) or 'NONE')
        if r: print('    ', r[0][0], r[0][2][:200])
