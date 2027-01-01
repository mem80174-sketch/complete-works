import json
S={}
def sc(x):
    ncov=sum(x[c]['covers'] for c in ('worst','mid','best'))
    return (ncov,*(x[c]['success'] if x[c]['covers'] else 0 for c in ('worst','mid','best')),-x['mid']['latency_ns'])
def fmt(x): return dict(codes=x['codes'],layout=x['layout'],route=x['route'],mods=x['mods'],**{c:{k:(round(v,5) if isinstance(v,float) and k not in('err','latency_ns') else v) for k,v in x[c].items()} for c in('worst','mid','best')})
for need in (300,2000,20000):
    R=json.load(open(f'engine_codes_{need}.json'))
    allc=[x for x in R if all(x[c]['covers'] for c in('worst','mid','best'))]
    good=[x for x in allc if x['worst']['success']>=0.9 and x['mid']['success']>=0.99 and x['best']['success']>=0.999]
    s=dict(total=len(R),cover_all=len(allc),good=len(good))
    def top(filt,n=5):
        L=sorted([x for x in R if filt(x)],key=sc,reverse=True); out=[]; seen=set()
        for x in L:
            k=(x['codes'],x['layout'],x['route'])
            if k in seen: continue
            seen.add(k); out.append(fmt(x))
            if len(out)>=n: break
        return out
    s['top_overall']=top(lambda x:True,8)
    s['top_prior_best_alone']=top(lambda x:x['codes']=='none' and x['route']=='veins8-steer',1)
    s['top_codes_no_routing']=top(lambda x:x['codes']!='none' and x['route'] in('none',),5)
    s['top_with_veins8']=top(lambda x:x['codes']!='none' and x['route']=='veins8-steer',5)
    for c in "POBATRDK": s['top_with_'+c]=top(lambda x,c=c:c in x['codes'].split('+'),2)
    s['top_single_code']=top(lambda x:x['codes']!='none' and '+' not in x['codes'],8)
    S[need]=s
json.dump(S,open('summary_codes.json','w'),indent=1)
def p(x): return f"{x['codes']:8s} {x['layout']:4s} {x['route']:16s} {x['mods']} "+" | ".join(f"{x[c]['success']*100:.2f}% M{x[c]['margin']:+.1f} {x[c]['latency_ns']:.3g}ns {'cov' if x[c]['covers'] else 'SHORT'}" for c in('worst','mid','best'))
for need in S:
    s=S[need]; print('NEED',need,s['total'],s['cover_all'],s['good'])
    for k in ('top_overall','top_prior_best_alone','top_codes_no_routing','top_with_veins8','top_single_code'):
        print(' ',k)
        for x in s[k][:4]: print('    ',p(x))
