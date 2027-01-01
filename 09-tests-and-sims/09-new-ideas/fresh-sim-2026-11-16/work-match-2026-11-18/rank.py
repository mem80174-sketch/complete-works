import json
out={}
def key(x): return (x['carriers'],x['route'],x['mods'])
for need in (300,2000,20000):
    R=json.load(open(f'engine_{need}.json'))
    def sc(x):
        ncov=sum(x[c]['covers'] for c in ('worst','mid','best'))
        return (ncov, x['worst']['success'] if x['worst']['covers'] else 0, x['mid']['success'] if x['mid']['covers'] else 0, x['best']['success'] if x['best']['covers'] else 0, -x['worst']['shortfall_dB'], -x['mid']['latency_ns'])
    R.sort(key=sc,reverse=True)
    out[need]=R[:15]
    print('NEED',need,'covers all three cases:',sum(1 for x in R if all(x[c]['covers'] for c in ('worst','mid','best'))),'of',len(R))
    for x in R[:10]:
        print(' ',x['carriers'],x['route'],x['mods'],{c:('%.3f'%x[c]['success'],'%.0e'%x[c]['err'],'M%.1f'%x[c]['margin'],'%.3gns'%x[c]['latency_ns']) for c in ('worst','mid','best')})
    # baselines
    for b in (("Cf","none","000"),("Cr","none","000"),("Dr","none","000"),("Df","none","000")):
        for x in R:
            if key(x)==b: print('  base',b,{c:('cov' if x[c]['covers'] else 'no','%.3f'%x[c]['success']) for c in ('worst','mid','best')}); break
json.dump({str(k):v for k,v in out.items()},open('rank_top.json','w'),indent=1)
