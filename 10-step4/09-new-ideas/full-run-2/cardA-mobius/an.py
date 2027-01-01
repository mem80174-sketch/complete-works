import json
L={v:json.load(open(f'{v}/CARDA-DUMP.json')) for v in ('BASE','A','B')}
D=json.load(open('../step4/IDDESC-.json'))
for v,d in L.items(): print(v,d['n_items'],d['top10_conc'],d['all_total_open'],d['hubs'] if not isinstance(d['hubs'],float) else d['hubs'])
a=L['A']; print({k:a[k] for k in ('mob_nonzero','mob_score_pctile_overall')}); print(a['mob_top20'][:12]); print('in top10 of',len(a['mob_in_top10_of']),a['mob_in_top10_of'][:15])
pr=a['prism_rows']; 
import statistics
for v in ('A','B'):
    dl=[L[v]['prism_totals'][k]-L['BASE']['prism_totals'][k] for k in pr if k in L[v]['prism_totals']]
    ch=[k for k in pr if L[v]['prism_top10'][k]!=L['BASE']['prism_top10'][k]]
    print(v,'prism rows',len(pr),'sum delta',round(sum(dl),2),'mean',round(statistics.mean(dl),3),'rows w/ top10 change',len(ch))
b=L['B']
for k in ('INV007','INV218','INV019','INV010'):
    print(k,'tot base/A/B',L['BASE']['prism_totals'][k],a['prism_totals'][k],b['prism_totals'][k]); print('  B new in top10:',[x for x in b['prism_top10'][k] if x not in L['BASE']['prism_top10'][k]], 'A:',[x for x in a['prism_top10'][k] if x not in L['BASE']['prism_top10'][k]])
# non-prism lift in B/A
