import json
G=json.load(open('gaps_merged.json'))
keep=[g for g in G if g['verdict'] in ('confirmed missing','altered','partly filed','came after filing') and g['importance'] in ('high','medium')]
for g in keep:
    claim=g['claim'].replace('\n',' ')
    ver=(g.get('verified_note') or '').replace('\n',' ')
    print(f"{g['gap_id']}|{g['name'][:28]}|{g['verdict'][:8]}|{g['importance'][:3]}|F{g['filings']}|{g['message_ids']}|{claim[:210]}|VER:{ver[:150]}")
