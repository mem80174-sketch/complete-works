import json
G=json.load(open('gaps_merged.json'))
keep=[g for g in G if g['verdict'] in ('confirmed missing','altered','partly filed','came after filing') and g['importance'] in ('high','medium')]
print(len(keep))
for g in sorted(keep, key=lambda g:(g['filings'] or [99], g['gap_id'])):
    txt=(g.get('verified_note') or g['note'] or '')
    print(f"{g['gap_id']} n{g['n']} {g['name'][:28]} | {g['verdict']} {g['importance']} | F{g['filings']} | ids {g['message_ids'][:40]} | {g['claim'][:330]} || {txt[:200]}")
