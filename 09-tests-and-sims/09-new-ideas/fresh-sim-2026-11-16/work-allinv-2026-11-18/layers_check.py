""": the layer priority 5 6 4 1 2 3 (runtime/driver, hardware floor, compiler, apps, libraries, language), with and without a quick-dump layer.
Stand-ins (A): job mix, service times, load, dump sizes. The order is the only thing under test; nothing about layer contents is invented."""
import heapq, random, json, statistics as st
random.seed(56)
NAMES={1:'apps',2:'libraries',3:'language',4:'compiler',5:'runtime/driver',6:'hardware floor'}
the=[5,6,4,1,2,3]
POL={'the order 5 6 4 1 2 3':the,'reverse (3 2 1 4 6 5)':the[::-1],'top-down as shown 1 2 3 4 5 6':[1,2,3,4,5,6],'bottom-up 6 5 4 3 2 1':[6,5,4,3,2,1],'first come first served':None}
MIX={1:.35,2:.15,3:.05,4:.20,5:.15,6:.10}                     # (A) share of jobs per layer
SVC={1:1.4,2:0.8,3:0.5,4:1.1,5:0.6,6:0.4}                     # (A) mean service time per layer (exponential)
CASES={'worst':dict(load=0.85,units=8,dump=4.0,every=30,dump_speedup=4,buf=3),
       'mid':dict(load=0.80,units=8,dump=2.0,every=40,dump_speedup=8,buf=6),
       'best':dict(load=0.50,units=8,dump=0.5,every=80,dump_speedup=10,buf=12)}   # dump = inline cost of saving state (time units), buf = quick-dump buffer capacity (dumps)
N=60000
def run(policy,c,quick):
    P=CASES[c]; mean_s=sum(MIX[l]*SVC[l] for l in MIX); lam=P['load']*P['units']/mean_s
    rank={l:i for i,l in enumerate(POL[policy])} if POL[policy] else None
    rng=random.Random(5600+hash(c)%100)   # same job stream for every policy of a case
    t=0.0; jobs=[]
    for i in range(N):
        t+=rng.expovariate(lam); l=rng.choices(list(MIX),list(MIX.values))[0]
        jobs.append((t,l,rng.expovariate(1/SVC[l])))
    free=[0.0]*P['units']; heapq.heapify(free)
    pending=[]; ai=0; wait={l:[] for l in MIX}; k=0; stall=0.0; busy=0.0; lane=[]   # lane: finish times of dumps in the quick-dump layer's own lane
    while ai<N or pending:
        tf=free[0]
        td=max(tf, jobs[ai][0]) if not pending else tf
        while ai<N and jobs[ai][0]<=td:
            a=jobs[ai]; ai+=1; heapq.heappush(pending,((rank[a[1]] if rank else 0, a[0]),a))
        _,a=heapq.heappop(pending); f=heapq.heappop(free); start=max(td,f)
        k+=1; extra=0.0
        if k%P['every']==0:                              # state save (: always save and backup)
            lane=[x for x in lane if x>start]
            if quick and len(lane)<P['buf']:
                extra=P['dump']/P['dump_speedup']        # quick-dump layer takes it at speed; drains on its own lane
                lane.append(start+P['dump'])
            else:
                extra=P['dump']; stall+=extra            # inline: the unit is held for the whole save
        wait[a[1]].append(start-a[0]); heapq.heappush(free,start+a[2]+extra); busy+=a[2]+extra
    res={'makespan':max(free),'dump_stall_pct':100*stall/busy,'mean_wait_all':st.mean(x for w in wait.values for x in w)}
    per={}
    for l in MIX:
        w=sorted(wait[l]); per[NAMES[l]]=dict(mean_wait=st.mean(w),p95=w[int(.95*len(w))-1],max=w[-1])
    res['per_layer']=per
    res['importance_weighted_wait']=sum((6-the.index(l))*MIX[l]*per[NAMES[l]]['mean_wait'] for l in MIX)/sum((6-the.index(l))*MIX[l] for l in MIX)
    return res
out={}
for c in CASES:
    out[c]={}
    for pol in POL:
        for q in (False,True):
            out[c][f"{pol} | {'quick-dump layer' if q else 'no dump layer'}"]=run(pol,c,q)
    print(c,'done',flush=True)
json.dump(out,open('layers_check.json','w'),indent=1)
for c in CASES:
    print(c)
    for k,r in out[c].items:
        pl=r['per_layer']
        print('  %-62s makespan %8.0f imp-wait %.3f stall %.2f%% all-wait %.3f | rt %.2f hw %.2f comp %.2f apps %.2f lib %.2f lang %.2f (max %.1f)'%(k,r['makespan'],r['importance_weighted_wait'],r['dump_stall_pct'],r['mean_wait_all'],pl['runtime/driver']['mean_wait'],pl['hardware floor']['mean_wait'],pl['compiler']['mean_wait'],pl['apps']['mean_wait'],pl['libraries']['mean_wait'],pl['language']['mean_wait'],pl['language']['max']))
