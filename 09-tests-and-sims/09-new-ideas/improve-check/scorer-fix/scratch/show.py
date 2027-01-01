import json,sys,collections
sys.path.insert(0,'.'); src=open('run.py').read(); ns={}
exec(src[:src.index('\npairs_total=n*(n-1)')],ns)
txt={x[0]:x[1] for x in ns['ALL']}
D=json.load(open('sims/SUPERMAX--RESULTS.json'))['_scorer']
by=collections.defaultdict(list)
for a,b,s in D['surfaced_for_new_items']: by[a].append((b,s))
for a,v in by.items():
    print('##',a,'|',txt[a][:70]); 
    for b,s in v: print('   ',s,b,'|',txt[b][:110])
print('GLOBAL')
seen=set()
for a,b,s in D['top_new_global_pairs']:
    if b in seen: continue
    seen.add(b); print(s,a,'|',txt[a][:60],'<>',b,'|',txt[b][:80])
