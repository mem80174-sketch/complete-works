import json
S={}
def sc(x):
    ncov=sum(x[c]['covers'] for c in ('worst','mid','best'))
    return (ncov,*(x[c]['success'] if x[c]['covers'] else 0 for c in ('worst','mid','best')),-x['mid']['latency_ns'])
def fmt(x):
    return dict(carriers=x['carriers'],route=x['route'],mods=x['mods'],**{c:dict(success=round(x[c]['success'],4),err=x[c]['err'],margin_dB=round(x[c]['margin'],1),latency_ns=x[c]['latency_ns'],R=round(x[c]['R'],4),covers=x[c]['covers']) for c in ('worst','mid','best')})
for need in (300,2000,20000):
    R=json.load(open(f'engine_{need}.json'))
    allc=[x for x in R if all(x[c]['covers'] for c in ('worst','mid','best'))]
    good=[x for x in allc if x['worst']['success']>=0.9 and x['mid']['success']>=0.99 and x['best']['success']>=0.999]
    S[need]=dict(total=len(R),cover_all=len(allc),good=len(good))
    def top(filt,n=5,seen=None):
        L=sorted([x for x in R if filt(x)],key=sc,reverse=True); out=[]; keys=set()
        for x in L:
            k=(x['carriers'],x['route'])
            if k in keys: continue
            keys.add(k); out.append(fmt(x))
            if len(out)>=n: break
        return out
    S[need]['top_overall']=top(lambda x:True,6)
    S[need]['top_with_colour']=top(lambda x:'C' in x['carriers'],5)
    S[need]['top_colour_forward_only_family']=top(lambda x:'Cf' in x['carriers'],3)
    S[need]['top_no_routing']=top(lambda x:x['route'] in('none','table'),5)
    S[need]['top_helix']=top(lambda x:'H' in x['carriers'],3)
    S[need]['top_magnetic']=top(lambda x:'M' in x['carriers'],3)
    S[need]['top_reverse_carrier']=top(lambda x:'r' in x['carriers'].replace('routing only',''),4)
    for kind in ('tree','roots','veins','table'):
        S[need]['top_'+kind]=top(lambda x,k=kind:x['route'].startswith(k),2)
    S[need]['top_positive_light_margin_mid_best']=top(lambda x:x['mid']['margin']>=0 and x['best']['margin']>=0,4)
    S[need]['top_positive_light_margin_all']=top(lambda x:x['worst']['margin']>=0,4)
json.dump(S,open('summary.json','w'),indent=1)
for need in S:
    print('NEED',need,{k:S[need][k] for k in('total','cover_all','good')})
    for k,v in S[need].items():
        if k.startswith('top_'):
            print(' ',k)
            for x in v[:3]: print('    ',x['carriers'],x['route'],x['mods'],{c:(x[c]['success'],'%.0e'%x[c]['err'],x[c]['margin_dB'],'%.3g'%x[c]['latency_ns']) for c in('worst','mid','best')})
