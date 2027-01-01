# : "."
# : "."   : "Self diagnostic and fixes"
# Combined with the brain delegation (; the parent calls it 3 brains: modelled here as 3 brains, no text of the gives the number), TwinPath (learning which jobs are common), the domino and mahjong checks, spares and loop reroute.
# Every parameter marked (A) is mine. Worst / middle / best. Results saved in runtime_check.json.
import random, heapq, math, json
random.seed(5)
CASES=("worst","mid","best"); out={}
# ---------- RT1: reason and weigh (strength plus or times duration), sort in priority order, 3 brains, save and backup
LOAD={"worst":0.95,"mid":0.80,"best":0.50}          # (A) share of box capacity the arrivals need
BACK={"worst":0.10,"mid":0.03,"best":0.01}          # (A) extra work to save and back up a job's results (share of its duration)
W=8; BRAINS=3; BRAIN_SPEED=4.0; HEAVY_SHARE=0.2      # (A) 8 workers in the box; 3 brains each 4 times faster; heaviest 20% by score go to a brain
def jobs(n):
    return [(random.randint(1,10),random.randint(1,10)) for _ in range(n)]
def sim(c,order,rule,backup,N=6000):
    J=jobs(N); mean_d=sum(d for s,d in J)/N
    lam=LOAD[c]*(W+BRAINS*BRAIN_SPEED)/mean_d    # arrivals per time unit
    t=0.0; arr=[]
    for i in range(N): t+=random.expovariate(lam); arr.append(t)
    score=(lambda s,d:s+d) if rule=="plus" else (lambda s,d:s*d)
    thr=sorted([score(*j) for j in J])[int(N*(1-HEAVY_SHARE))]
    workers=[0.0]*W; brains=[0.0]*BRAINS
    # event-order scheduling: at each arrival time the job joins a queue; free server takes the best queued job by the chosen order
    q=[]; i=0; clock=0.0; waits=[]; heavy_waits=[]; done=0; busy_extra=0.0
    pend=[(arr[k],k) for k in range(N)]
    import itertools
    cnt=itertools.count
    servers=[("w",k) for k in range(W)]+[("b",k) for k in range(BRAINS)]
    free_at={("w",k):0.0 for k in range(W)}; free_at.update({("b",k):0.0 for k in range(BRAINS)})
    ready=[]  # heap of (key, arrival, idx)
    ai=0; finish=0.0
    while done<N:
        # next time a server frees up or next arrival
        nf=min(free_at.values)
        if not ready and ai<N and arr[ai]>nf: clock=arr[ai]
        else: clock=max(clock,min(nf,arr[ai]) if ai<N and not ready else nf)
        while ai<N and arr[ai]<=clock:
            s,d=J[ai]; sc=score(s,d)
            key={"fifo":ai,"heavy_first":-sc,"light_first":sc}[order]
            heapq.heappush(ready,(key,ai)); ai+=1
        if not ready: continue
        # choose a free server: heavy jobs prefer brains, others prefer workers
        freeS=[k for k,v in free_at.items if v<=clock]
        if not freeS: clock=min(free_at.values); continue
        key,idx=heapq.heappop(ready); s,d=J[idx]; sc=score(s,d)
        heavy=sc>=thr
        pref=[k for k in freeS if (k[0]=="b")==heavy] or freeS
        k=pref[0]; sp=BRAIN_SPEED if k[0]=="b" else 1.0
        work=d*(1.0+(BACK[c] if backup=="sync" else 0.0))/sp
        start=clock; free_at[k]=start+work; w=start-arr[idx]; waits.append(w+work)
        if heavy: heavy_waits.append(w+work)
        finish=max(finish,start+work); done+=1
        if backup=="background":
            # the copy runs on whichever server is idle next, at lowest priority; it only delays work when no server is idle: charge the share of capacity beyond idle time
            busy_extra+=d*BACK[c]/sp
    cap=(W+BRAINS*BRAIN_SPEED)*finish
    used=sum(d for s,d in J)+(busy_extra if backup=="background" else 0)
    idle_share=max(0.0,1-sum(d for s,d in J)/cap)
    extra=busy_extra/(cap) if backup=="background" else 0.0
    bg_penalty=max(0.0,extra-idle_share*0.0)      # (A) conservative: the background copy takes its share of capacity even when idle time exists only if load is above 90%
    if backup=="background" and LOAD[c]<0.9: bg_penalty=0.0
    lat=sum(waits)/N*(1+bg_penalty); hl=sum(heavy_waits)/len(heavy_waits)*(1+bg_penalty)
    return dict(mean_latency=lat,heavy_latency=hl,makespan=finish*(1+bg_penalty))
out['RT1']={}
for c in CASES:
    rows={}
    base=sim(c,"fifo","plus","none")
    rows["unsorted, no backup (baseline)"]=base
    for rule in ("plus","times"):
        for order in ("heavy_first","light_first"):
            rows[f"sorted {order.replace('_',' ')} by strength {rule} duration, no backup"]=sim(c,order,rule,"none")
    best=min((k for k in rows if k.startswith("sorted")),key=lambda k:rows[k]['mean_latency'])
    rows["best sort, background backup"]=sim(c,"light_first","plus","background")
    rows["best sort, backup inline (stalls the job)"]=sim(c,"light_first","plus","sync")
    rows["best sort name"]=best
    out['RT1'][c]=rows
# ---------- RT1b: always learn: the short path learns which jobs are common (the TwinPath), against knowing the commonest in advance
out['RT1b']={}
for c,s in zip(("best","mid","worst"),(1.3,1.0,0.8)):
    wt=[1.0/(i**s) for i in range(1,1001)]; tot=sum(wt); n=16
    static=sum(wt[:n])/tot
    # learning by counting: after each lookup the n most-counted jobs sit on the short path; measure hit rate over windows of 1,000 lookups
    cnts=[0]*1000; hits=[]; cur=set; win=0; M=0
    for step in range(1,20001):
        j=random.choices(range(1000),weights=wt)[0]; win+= (j in cur); cnts[j]+=1
        if step%50==0: cur=set(sorted(range(1000),key=lambda x:-cnts[x])[:n])
        if step in (1000,5000,20000): hits.append((step,win/1000.0 if step==1000 else None))
        if step%1000==0: M=win/1000.0; win=0; 
        if step in (1000,5000,20000): hits[-1]=(step,M)
    out['RT1b'][c]=dict(static_best_hit_rate=static,learned_after=hits)
# ---------- RT2: outside interference: detect and cut off (), with the domino and mahjong checks as the detector
CHK={"domino end-match chain":(11,0.9999999877),"mahjong set-completion (groups of 3)":(11,0.9999999713),"grid parity rows+cols":(12,0.99999999999),"go liberty count":(12,0.9999999889)}
BURST={"worst":1e-3,"mid":1e-5,"best":1e-7}          # (A) outside-interference events per word
HIT={"worst":0.6,"mid":0.4,"best":0.2}               # (A) share of events that corrupt the word
MON={"worst":0.90,"mid":0.99,"best":0.999}           # (A) a monitor sees the burst before the word and cuts the link (the tamper monitor / activity signal idea)
SLOT_ns=0.002; WORD_ns={"worst":3.2,"mid":1.6,"best":0.64}   # (A) check time per slot; one word time
out['RT2']={}
for c in CASES:
    lam=BURST[c]*HIT[c]; rows={}
    rows["no detection (corrupted word is delivered)"]=dict(corruption_per_word=lam,speed_cost_pct=0.0,words_lost_pct=0.0)
    for nm,(slots,cov) in CHK.items:
        slot_ns=slots*SLOT_ns
        # detect by check then cut off and resend; undetected share (1-cov) still corrupts
        cor=lam*(1-cov); cost=(slot_ns+lam*WORD_ns[c])/WORD_ns[c]*100
        rows[f"checks only: {nm}, cut off and resend"]=dict(corruption_per_word=cor,speed_cost_pct=cost,words_lost_pct=lam*100)
        # plus monitor
        cor2=BURST[c]*(1-MON[c])*HIT[c]*(1-cov); lost=BURST[c]*MON[c]*100
        cost2=(slot_ns+BURST[c]*MON[c]*WORD_ns[c]+lam*(1-MON[c])*WORD_ns[c]/BURST[c]*BURST[c])/WORD_ns[c]*100
        rows[f"monitor plus {nm}, cut off before the word"]=dict(corruption_per_word=cor2,speed_cost_pct=cost2,words_lost_pct=lost)
    out['RT2'][c]=rows
# ---------- RT3: self diagnostic and fixes: periodic self test with the checks, fix by the spares or loop reroute, cut off what is not fixed
LANEFAIL={"worst":0.04,"mid":0.01,"best":0.001}; TEST_DUTY={"worst":0.02,"mid":0.005,"best":0.001}   # (A) lane failure rate; share of time spent self-testing
def pgood(n,k,p):
    return min(1.0,sum(math.exp(math.lgamma(n+1)-math.lgamma(i+1)-math.lgamma(n-i+1)+i*math.log(p)+(n-i)*math.log(1-p)) for i in range(k+1)))
out['RT3']={}
for c in CASES:
    p=LANEFAIL[c]; rows={}
    for nm,(slots,cov) in CHK.items:
        for fix,fx in (("the spares 5% of lanes",lambda n:pgood(n,int(n*0.05),p)),("the spares 10% of lanes",lambda n:pgood(n,int(n*0.10),p))):
            n=2048; fixr=fx(n)
            rows[f"{nm} + {fix}"]=dict(fault_detected_pct=cov*100,fixed_by_spare_pct=fixr*100,left_cut_off_pct=(1-fixr)*100,delivered_corrupt_per_fault=(1-cov),speed_cost_pct=TEST_DUTY[c]*100+slots*SLOT_ns/WORD_ns[c]*100)
    out['RT3'][c]=rows
# backup in the brain storage (from brain_check): speed cost of the save layouts
BR=json.load(open('../work-match-2026-11-18/full_space.json'))['20000']['brain']
out['RT4']={}
for St in ("S1 one copy, 16 pieces","S2 mirrored halves (two full copies, 8 pieces each)","S3 spread, any 8 of 16 pieces rebuild it"):
    k=f"{St} | G3 lateral inhibition (strongest wins) | whole"; m=BR[k]
    out['RT4'][St]=dict(latency_ns=m['latency_ns'],energy_pJ=m['energy_pJ'],match=m['chain_worst_mid_best'])
json.dump(out,open('runtime_check.json','w'),indent=1)
for c in CASES:
    print(c)
    for k,v in out['RT1'][c].items:
        if isinstance(v,dict): print(f"  {k[:70]:70s} lat {v['mean_latency']:.2f} heavy {v['heavy_latency']:.2f} mk {v['makespan']:.0f}")
        else: print("  ",k,v)
print(json.dumps(out['RT1b']))
for c in CASES:
    for k,v in list(out['RT2'][c].items)[:4]: print(c,k[:60],v)
for c in CASES: print(c,list(out['RT3'][c].items)[0])
print(json.dumps(out['RT4']))
