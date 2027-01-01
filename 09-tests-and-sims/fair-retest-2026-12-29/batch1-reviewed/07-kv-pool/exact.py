# Supplementary: exact eviction for the heat scores, so sampled eviction does not handicap Mode D.
# score = w/(1+age). The lowest score at time t is found by scanning candidates in numpy.
import json, os, numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)))
src=open('kv3.py').read(); exec(src[:src.index('R={}')])
class Exact:
    def __init__(s,c,a=1.,b=1.,g=1.):
        s.c=c; s.a=a; s.b=b; s.g=g; s.idx={}
        s.n=np.zeros(c); s.last=np.zeros(c); s.sh=np.zeros(c,np.int64); s.key=[None]*c; s.free=list(range(c))
        s.w=np.zeros(c)
    def __contains__(s,k): return k in s.idx
    def upd(s,i):
        s.w[i]=(1+s.n[i])**s.a*(1+bin(int(s.sh[i])).count('1'))**s.b
    def add(s,k,h=0,t=0):
        i=s.idx.get(k)
        if i is not None:
            s.n[i]+=1; s.last[i]=t; s.sh[i]|=1<<h; s.upd(i); return
        if s.free: i=s.free.pop()
        else:
            age=1+t-s.last
            sc=s.w/(age if s.g==1 else age**s.g)
            i=int(sc.argmin()); del s.idx[s.key[i]]
        s.idx[k]=i; s.key[i]=k; s.n[i]=0; s.last[i]=t; s.sh[i]=1<<h; s.upd(i)
R={}
for name in ('conversation_trace','toolagent_trace'):
    tr=[json.loads(l) for l in open(f'../data/{name}.jsonl')]
    o={}
    for nm,p in (('modeD',(1,1,1)),('freq',(1,0,1)),('soft',(0.5,0.5,1))):
        o[nm]=run(tr,Exact(20000,*p)); print(name,nm,o[nm],flush=True)
    R[name]=o
json.dump(R,open('exact.json','w'),indent=1)
