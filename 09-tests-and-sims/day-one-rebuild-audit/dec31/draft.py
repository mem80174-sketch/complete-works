import json,re
G=json.load(open('gaps_merged.json'))
kw=re.compile(r'drawing|numeral|figure|FIG|mismatch|wrong|parts list|parts table|cross-ref|label|drafting note|sheet|generic', re.I)
hits=[g for g in G if kw.search(g['claim']+' '+g['note']+' '+(g.get('verified_note') or ''))]
print(len(hits))
for g in sorted(hits, key=lambda g:(g['filings'] or [99], g['gap_id'])):
    print(f"{g['gap_id']} n{g['n']} {g['name'][:24]} | {g['verdict']} {g['importance']} | F{g['filings']} | {g['claim'][:260]} || {(g.get('verified_note') or g['note'])[:160]} | {g['citation'][:90]}")
