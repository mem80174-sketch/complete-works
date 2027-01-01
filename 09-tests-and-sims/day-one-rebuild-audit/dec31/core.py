import json
G=json.load(open('gaps_merged.json'))
keep=[]
for g in G:
    if g['verdict'] in ('confirmed missing','altered','partly filed','came after filing') and g['importance'] in ('high','medium'):
        keep.append(g)
print(len(keep))
for g in keep:
    print(f"{g['gap_id']} | {g['name'][:40]} | {g['verdict']} {g['importance']} | F{g['filings']} | ids {g['message_ids']}")
    print('   CLAIM:', g['claim'][:340].replace('\n',' '))
    vn=(g.get('verified_note') or '')
    if vn: print('   VER:', vn[:260].replace('\n',' '))
    print('   CITE:', g['citation'][:140])
