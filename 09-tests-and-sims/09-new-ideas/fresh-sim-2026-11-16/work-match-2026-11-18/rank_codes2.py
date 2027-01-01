import json
S=json.load(open('summary_codes.json')); out={}
J=json.load(open('code_single.json'))
for need in (300,2000,20000):
    R=json.load(open(f'engine_codes_{need}.json'))
    good=[x for x in R if all(x[c]['covers'] for c in('worst','mid','best')) and x['worst']['success']>=0.9 and x['mid']['success']>=0.99 and x['best']['success']>=0.999]
    def lat(x): return (x['worst']['latency_ns'],x['mid']['latency_ns'],x['best']['latency_ns'])
    L=sorted(good,key=lambda x:(x['worst']['latency_ns'],x['mid']['latency_ns']))
    seen=set(); top=[]
    for x in L:
        k=(x['codes'],x['layout'],x['route'])
        if k in seen: continue
        seen.add(k); top.append(x)
        if len(top)>=12: break
    out[need]=top
    print('NEED',need,'good',len(good))
    for x in top[:8]: print('  ',x['codes'],x['layout'],x['route'],x['mods'],[f"{x[c]['success']*100:.2f}" for c in('worst','mid','best')],[f"{x[c]['latency_ns']:.3g}" for c in('worst','mid','best')],[f"{x[c]['margin']:+.1f}" for c in('worst','mid','best')],x['worst']['slots_max'])
    # per-code best latency among good
    for c in "POBATRDK":
        L2=[x for x in good if c in x['codes'].split('+')]
        if L2:
            x=min(L2,key=lambda x:(x['worst']['latency_ns'],x['mid']['latency_ns']))
            print('   with',c,x['codes'],x['layout'],x['route'],x['mods'],[f"{x[c2]['success']*100:.2f}" for c2 in('worst','mid','best')],[f"{x[c2]['latency_ns']:.3g}" for c2 in('worst','mid','best')])
        else: print('   with',c,'NONE reaches 90/99/99.9')
json.dump({str(k):[dict(codes=x['codes'],layout=x['layout'],route=x['route'],mods=x['mods'],worst=x['worst'],mid=x['mid'],best=x['best']) for x in v] for k,v in out.items()},open('rank_codes_latency.json','w'),indent=1)
print()
for c in "POBATRDK":
    print(c,[ (n,[ (J['codes'][c][str(n)][k]['covers'],J['codes'][c][str(n)][k]['slots_max'],J['codes'][c][str(n)][k]['slots_avg'],J['codes'][c][str(n)][k]['latency_ns_avg']) for k in ('worst','mid','best')]) for n in (300,2000,20000)])
