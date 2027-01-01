""": layers act as a filtering device (each layer filters, sorts or blocks before passing on). Analytic model, stand-ins marked (A).
Tested inputs: sealed-link forgery acceptance 0/500 (mem_check.json), code-decode malformed catch 90-93% (malformed_catch.json), check coverage 99.9999988% (runtime_check RT3),
words lost to false blocks and retry numbers (runtime_check RT2, failsafe_check)."""
import json
MAL=json.load(open('malformed_catch.json'));M_C=min(MAL.values)          # 0.90 tested (worst code)
C_CORR=1-1.2e-8; C_FORGE=1-3/500                                           # tested coverage; rule-of-three upper bound on misses for 0/500
BAD={'worst':dict(malformed=.02,corruption=.03,foreign=.005,forged=.005),
     'mid':dict(malformed=.005,corruption=.003,foreign=.001,forged=.001),
     'best':dict(malformed=.0005,corruption=.0002,foreign=.0001,forged=.0001)}   # (A) share of inputs that are bad
MON_SHARE={'worst':.6,'mid':.4,'best':.2}                                  # the interference monitor sees this share of corruption events directly (from the cutoff model)
LOST={'worst':6e-4,'mid':4e-6,'best':2e-8}                                 # good words lost to false blocks per layer without retries (RT2 words_lost, fraction)
LOST_RETRY={'worst':2.2e-10,'mid':6.4e-17,'best':8e-24}                    # after 2 retries per layer (failsafe_check cut_off_rate)
COST={5:.02,6:.01,4:.05,1:.04,2:.03,3:.03,7:.02}                           # (A) filter time per layer relative to one job's service time of 1.0
NAME={1:'apps',2:'libraries',3:'language',4:'compiler',5:'runtime/driver',6:'hardware floor',7:'quick-dump'}
ORDERS={'the order 5 6 4 1 2 3':[5,6,4,1,2,3],'top-down 1 2 3 4 5 6':[1,2,3,4,5,6],'reverse of the 3 2 1 4 6 5':[3,2,1,4,6,5],'bottom-up 6 5 4 3 2 1':[6,5,4,3,2,1]}
RHO={'same check in every layer':1.0,'a different one of the checks or codes per layer':0.1}   # (A) miss correlation between layers
def miss_after(m,n,rho):
    out=m
    for _ in range(n-1): out*=rho+(1-rho)*m
    return out
def run(case,layers,rho,monitor,failsafe,order_name):
    b=BAD[case]
    mc=1-C_CORR
    if monitor: mc=mc*(1-MON_SHARE[case]*0.99)
    miss=dict(malformed=1-M_C,corruption=mc,foreign=1-C_FORGE,forged=1-C_FORGE)
    n=len(layers)
    esc={k:miss_after(miss[k],n,rho) for k in miss}
    bad_total=sum(b.values); escaped=sum(b[k]*esc[k] for k in b)
    # latency/cost per input: item stops at the first layer that blocks it (expected, use independent-stop approximation with each layer catching 1-miss)
    cost=0.0; alive=1.0
    for l in layers:
        cost+=alive*COST[l]
        caught=sum(b[k]*(1-(miss[k] if rho==1.0 else miss[k]*(1 if True else 1))) for k in b)   # first layer sees everything; later ones only what is left, approximated below
        if l!=layers[0]: caught=sum(b[k]*(esc_prev[k]-esc_cur[k]) for k in b) if False else caught
        alive=alive  # replaced below
    # explicit stepwise stopping
    cost=0.0; alive_bad={k:b[k] for k in b}; alive_good=1-bad_total; cum=0
    for idx,l in enumerate(layers):
        cost+=sum(alive_bad.values)+alive_good
        cost_layer=COST[l]
        # cost accumulates filter time: recompute properly
    cost=0.0; ab={k:b[k] for k in b}; ag=1-bad_total; prev={k:1.0 for k in b}
    for idx,l in enumerate(layers):
        cost+=(sum(ab.values)+ag)*COST[l]
        for k in b:
            cond=miss[k] if idx==0 else (rho+(1-rho)*miss[k])
            ab[k]*=cond
        ag*= (1-(LOST_RETRY[case] if failsafe else LOST[case]))
    service_work_bad=sum(ab.values)                      # bad items that reach the service
    good_lost=1-ag/(1-bad_total)
    per_type={k:1-esc[k] for k in b}
    return dict(catch_overall=1-escaped/bad_total,escape_per_input=escaped,per_type_catch=per_type,filter_cost=cost,good_lost=good_lost,
                work_per_input=cost+(1-bad_total+service_work_bad),bad_reaching_service=service_work_bad)
out={}
for case in BAD:
    out[case]={}
    for oname,o in ORDERS.items:
        for rname,rho in RHO.items:
            for lname,layers in (('wire only (hardware floor)',[6]),('six layers',o),('six layers + quick-dump layer',o+[7])):
                for mon in (False,True):
                    for fs in (False,True):
                        k=f"{oname} | {rname} | {lname} | {'monitor' if mon else 'no monitor'} | {'failsafe retries' if fs else 'no retries'}"
                        out[case][k]=run(case,layers,rho,mon,fs,oname)
    # save safety: quick-dump layer filters the saved state
    mc=1-C_CORR
    out[case]['_saves']=dict(bad_saves_unfiltered=BAD[case]['corruption'],bad_saves_with_filter=BAD[case]['corruption']*mc)
json.dump(out,open('layers_filter.json','w'),indent=1)
for case in BAD:
    print(case)
    for k,r in out[case].items:
        if k.startswith('_'): print(' ',k,r); continue
        if k.startswith('the order') and 'monitor' in k and 'failsafe retries' in k and 'no monitor' not in k:
            print('  %-150s catch %.6f escape %.2e cost %.4f lost %.1e'%(k,r['catch_overall'],r['escape_per_input'],r['filter_cost'],r['good_lost']))
