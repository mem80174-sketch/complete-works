""": unbounded shadow commands on the short path, rest on the long path, expiry/return timers, sealed keyed internal link.
All workload numbers are stand-ins (A): Zipf popularity over U instructions, exponents 1.3/1.0/0.8, drift per case."""
import random, bisect, json, itertools
random.seed(54)
CASES=[('worst',0.8,20000,0.20),('mid',1.0,50000,0.05),('best',1.3,0,0.0)]  # name, zipf s, drift period, drift share
SHORT,LONG,LINK,ENC=0.3,1.0,0.2,0.05   # (A) relative lookup times; link transfer; encrypt/unlock on the sealed link
ENTRY_BITS,TIMER_BITS=64,16            # (A) shadow entry size, timer size
TAP=7.8e-6                             # tap share of a signal, from the shielding tests
N=200000
def stream(U,s,period,share):
    w=[1/(i**s) for i in range(1,U+1)];cum=[];t=0
    for x in w: t+=x;cum.append(t)
    perm=list(range(U))
    for i in range(N):
        if period and i and i%period==0:
            k=int(U*share)
            idx=random.sample(range(U),k); vals=[perm[j] for j in idx]; random.shuffle(vals)
            for j,v in zip(idx,vals): perm[j]=v
        r=bisect.bisect_left(cum,random.random*t)
        yield perm[min(r,U-1)]
def run(U,s,period,share,mode,cap=None,ttl=None,delay=None,link='sealed'):
    short={}   # id -> last-use time (for expiry)
    pend={}    # id -> time first seen on long (for return timer)
    hits=0;tm=0.0;transfers=0;peak=0;memsum=0
    for t,x in enumerate(stream(U,s,period,share)):
        if mode=='static':
            hit = x<cap
            tm+= SHORT if hit else LONG; hits+=hit; continue
        # expiry
        if ttl is not None and x in short and t-short[x]>ttl: del short[x]
        if x in short:
            hits+=1; tm+=SHORT; short[x]=t
        else:
            tm+=LONG
            if delay is None:
                add=True
            else:
                f=pend.setdefault(x,t); add = (t-f)>=delay
                if add: del pend[x]
            if add:
                if cap and len(short)>=cap:
                    old=min(short,key=short.get); del short[old]
                short[x]=t; transfers+=1; tm+=LINK+(ENC if link=='sealed' else 0)
        if t%1000==0 and ttl is not None:
            for k in [k for k,v in short.items if t-v>ttl]: del short[k]
        peak=max(peak,len(short)); memsum+=len(short)
    n=N
    exp = TAP if link=='sealed' else 1.0   # share of moved commands readable by a tapper; open backdoor is a control that breaks /
    return dict(hit=hits/n,lookup_time=tm/n,transfers_per_1000=1000*transfers/n,peak_entries=peak,mean_entries=memsum/n,
                mem_kbit_peak=peak*(ENTRY_BITS+(TIMER_BITS if (ttl or delay) else 0))/1000,
                exposure_per_transfer=exp if mode!='static' else 0.0)
VARS=[('static top-16 (old TwinPath, stand-in size)',dict(mode='static',cap=16)),
      ('static top-256',dict(mode='static',cap=256)),
      ('infinite shadows, no timers',dict(mode='shadow')),
      ('infinite shadows, expire after 1,000 lookups',dict(mode='shadow',ttl=1000)),
      ('infinite shadows, expire after 10,000 lookups',dict(mode='shadow',ttl=10000)),
      ('infinite shadows, expire 100,000',dict(mode='shadow',ttl=100000)),
      ('infinite, return-after-timer 10 lookups (no expiry)',dict(mode='shadow',delay=10)),
      ('infinite, return-after-timer 100 + expire 10,000',dict(mode='shadow',delay=100,ttl=10000)),
      ('capped 1,024 shadows, expire 10,000 (control)',dict(mode='shadow',cap=1024,ttl=10000)),
      ('infinite shadows, no timers, OPEN backdoor link (control, breaks /)',dict(mode='shadow',link='open'))]
out={}
for U in (1000,20000):
    for c,s,p,sh in CASES:
        out[f'U{U}|{c}']={v:run(U,s,p,sh,**kw) for v,kw in VARS}
        print(U,c,'done',flush=True)
json.dump(out,open('twin_shadow.json','w'),indent=1)
for k,v in out.items:
    print(k)
    for n,r in v.items: print('  %-80s hit %.3f time %.3f xfer/1k %.1f peak %d kbit %.1f exp %.1e'%(n[:80],r['hit'],r['lookup_time'],r['transfers_per_1000'],r['peak_entries'],r['mem_kbit_peak'],r['exposure_per_transfer']))
