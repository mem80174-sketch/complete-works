import re,os,glob
_cache={}
def pages(spec):
    if spec in _cache: return _cache[spec]
    t=open(f'raw/{spec}.txt').read()
    d={}
    for blk in re.split(r'=====PAGE (\d+)=====',t)[1:]:
        pass
    parts=re.split(r'=====PAGE (\d+)=====',t)
    for i in range(1,len(parts),2):
        d[int(parts[i])]=re.sub(r'\s+',' ',parts[i+1]).strip()
    _cache[spec]=d
    return d
def ctx(spec,page,rx,before=150,after=350):
    p=pages(spec)[page]
    out=[]
    for m in re.finditer(rx,p,re.I):
        out.append(p[max(0,m.start()-before):m.end()+after])
    return out
if __name__=='__main__':
    import sys
    spec,page,rx=sys.argv[1],int(sys.argv[2]),sys.argv[3]
    b=int(sys.argv[4]) if len(sys.argv)>4 else 150
    a=int(sys.argv[5]) if len(sys.argv)>5 else 350
    for c in ctx(spec,page,rx,b,a): print('>>',c,'\n')
