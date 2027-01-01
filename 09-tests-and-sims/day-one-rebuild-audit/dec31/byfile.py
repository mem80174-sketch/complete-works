import json, collections
G=json.load(open('gaps_merged.json'))
print('gaps', len(G), 'keys', list(G[0].keys()))
by=collections.defaultdict(list)
none=[]
for g in G:
    fs=g.get('filings') or []
    if not fs: none.append(g)
    for f in fs: by[f].append(g)
print('no filing', len(none))
for f in range(1,62):
    gs=by.get(f,[])
    vc=collections.Counter(g['verdict'] for g in gs)
    print(f'{f:02d}', len(gs), dict(vc))
