import sys,time; sys.argv=['x','9','f1']
import s4_combine as C, random
wl='decode-70B-b256-8k'; c='mid'; mm=8
base=C.ev(C.BASEP,wl,c,mm); sp=C.SP; rg=random.Random(1)
ps=[tuple(rg.choice([x for x in v if n!='m' or x<=mm]) for n,v in sp) for _ in range(300)]
t=time.time(); rs=[C.ev(p,wl,c,mm) for p in ps]; t1=time.time()-t
t=time.time(); [C.obj(r,'speed',base) for r in rs]; t2=time.time()-t
print('ev ms',t1/300*1e3,'obj ms',t2/300*1e3)
C.SENV='off'
t=time.time(); [C.obj(r,'speed',base) for r in rs]; print('obj off',(time.time()-t)/300*1e3)
