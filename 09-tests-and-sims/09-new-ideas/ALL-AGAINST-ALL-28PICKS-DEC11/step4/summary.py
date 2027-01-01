#!/usr/bin/env python3
import json, gzip, csv, collections, os, re, subprocess
N='/workspace/legal/09-new-ideas/ALL-AGAINST-ALL-28PICKS-DEC11/'; R3='/workspace/legal/09-new-ideas/SUPER-COMBINE-DEC10-R2/R3/'
C=json.load(open(N+'step4/COMBINE.json')); O=json.load(open(R3+'step4/COMBINE.json'))
NOW=subprocess.run(['date','+%a %b %-d, %Y, %-I:%M %p'],capture_output=True,text=True).stdout.strip()+' PT'
PT=C['packet_ties']
# pairs touching picks / updates
rows=[]; thr=C['threshold_top']
with gzip.open(N+'scratch/COMBINE-ALL-PAIRS.csv.gz','rt') as f:
    r=csv.DictReader(f)
    for d in r:
        if d['a'].startswith(('PICK:','UPD:')) or d['b'].startswith(('PICK:','UPD:')): rows.append(d)
def nm(x): return x if not x.startswith('ROW#') else x  # row ids only, never row text
top_cross=[d for d in rows if d['band']=='TOP' and not (d['a'].startswith('PICK:') and d['b'].startswith('PICK:'))]
pp=collections.Counter(); 
for d in rows:
    if d['band']=='TOP':
        for x in (d['a'],d['b']):
            if x.startswith('PICK:'): pp[x]+=1
tv=thr if isinstance(thr,dict) else {}
L=[]
L.append('# All-against-all re-run with the 28 picked chaotic-path placements (Dec 11, 2026)\n')
L.append('Run: %s. Script step4/combine_28picks.py (adapted from SUPER-COMBINE-DEC10-R2/R3/step4/combine.py; R3 files read only). Hub-fair scorer STEP4-SIM-LIBRARY/step4_scorer.py, 17 tags, same adjacency. Every pair scored both ways; nothing skipped. No claim work; results feed the later claims stage.\n'%NOW)
L.append('## Size and balance vs R3\n')
L.append('| | R3 (Dec 10) | This run (Dec 11) |\n|---|---|---|')
L.append('| items | %s | %s |'%(O['n_items'],C['n_items']))
L.append('| pairs (each scored both ways) | %s | %s |'%(O['n_pairs'],C['n_pairs']))
for kk in ('top10_concentration','max_share','top10_concentration_old','threshold_top','top_band','low_band','skipped_for_volume'):
    L.append('| %s | %s | %s |'%(kk,O.get(kk),C.get(kk)))
L.append('| kinds | %s | %s |\n'%(json.dumps(O.get('kinds')),json.dumps(C.get('kinds_count',C.get('kinds')))))
L.append('R3 also carried 40 R2TOP knobs passed through EXTRA_KNOBS; that knob file was not saved in R3, so this run has no R2TOP knobs (783 - 40 + 28 picks + 17 update sections = 788).\n')
L.append('## Hubs (share of all top-10 lists)\n')
L.append('R3: '+', '.join('%s %s'%tuple(h) for h in O['hubs'][:8]))
L.append('\nThis run: '+', '.join('%s %s'%tuple(h) for h in C['hubs'][:8])+'\n')
L.append('## Each pick: best partners (packets, candidates, chaos families, picks, update sections)\n')
L.append('| pick | host | TOP-band pairs | best partners (score) | best filed |\n|---|---|---|---|---|')
PLH={p['id']:p['host'] for p in C['placements']}
for k in sorted(x for x in PT if x.startswith('PICK:')):
    v=PT[k]; L.append('| %s | %s | %d | %s | %s |'%(k[5:],PLH.get(k[5:],''),pp[k],'; '.join('%s %.4f'%(a,b) for a,b in v['vs_packets'][:4]),'; '.join('%s %.4f'%(a,b) for a,b in v['vs_filed'][:2])))
L.append('\n## Each updated packet section: best partners\n')
L.append('| update | best partners | best filed | best leftovers |\n|---|---|---|---|')
for k in sorted(x for x in PT if x.startswith('UPD:')):
    v=PT[k]; L.append('| %s | %s | %s | %s |'%(k[4:],'; '.join('%s %.4f'%(a,b) for a,b in v['vs_packets'][:4]),'; '.join('%s %.4f'%(a,b) for a,b in v['vs_filed'][:2]),'; '.join('%s %.4f'%(a,b) for a,b in v['vs_leftovers'][:2])))
# pick placed on host: does host rank high?
L.append('\n## Pick-to-host check (does each pick land near the packet it was placed in?)\n')
HK={'PN-9C':'PN-9C','#383':'383','#384':'384','#386':'386','HY':'HY','CX':'CX','DC':'DC','Vessel':'V','F7':'F7','LightGate':'044','Waste hubs':'045','Pipes':'046','Gravity':'047'}
sc={}
for d in rows:
    for a,b in ((d['a'],d['b']),(d['b'],d['a'])):
        if a.startswith('PICK:'): sc.setdefault(a,[]).append((float(d['score']),b))
L.append('| pick | host packet | best host-claim score | rank of host among all partners | verdict |\n|---|---|---|---|---|')
watch=[]
for k in sorted(sc):
    host=PLH.get(k[5:],''); hk=next((v for h,v in HK.items() if host.startswith(h)),None)
    if not hk: L.append('| %s | %s | n/a | n/a | host not a built packet (filed family, candidate or method) |'%(k[5:],host)); continue
    s=sorted(sc[k],reverse=True); rk=next((i+1 for i,(x,b) in enumerate(s) if b.startswith('PKT:%s:'%hk) or b=='UPD:'+hk),None); best=next((x for x,b in s if b.startswith('PKT:%s:'%hk) or b=='UPD:'+hk),None)
    verdict='strong fit' if rk and rk<=25 else ('fair fit' if rk and rk<=100 else 'weak tag fit: leftover to watch')
    if verdict.startswith('weak'): watch.append((k[5:],host,best,rk))
    L.append('| %s | %s | %.4f | %s of %d | %s |'%(k[5:],hk,best if best is not None else float('nan'),rk,len(s),verdict))
L.append('\n## Top new cross pairs (TOP band, a pick or update section with anything outside its own host)\n')
top_cross.sort(key=lambda d:-float(d['score']))
L.append('| a | b | score | shared tags |\n|---|---|---|---|')
for d in top_cross[:25]: L.append('| %s | %s | %s | %s |'%(d['a'],d['b'],d['score'],d['a_enables_b_via']))
L.append('\n## Leftovers to watch (kept with exact gaps, not dropped)\n')
for w in watch: L.append('- %s on %s: best host score %s, host rank %s; the tag model sees little overlap, recheck with a real sim of that placement.'%w)
L.append('- R2TOP knobs missing from this run (R3 had 40); if the knob file is rebuilt, rerun with EXTRA_KNOBS for a like-for-like count.')
L.append('- F7 and F8 numeral lists are not in the "- NNNNN" bullet form the numeral parser reads, so the collision check covers them only through the renumber report (packet-B2-runs/dec11-sync/RENUMBER-REPORT.json, 0 collisions).')
L.append('- Leftover rechecks: %s'%json.dumps(dict(collections.Counter(x['recheck'][:40] for x in C['leftovers']))))
L.append('\n## Checks in this run\n')
L.append('- Numeral collisions between packets: %d (%s).'%(len(C['numeral_collisions']),'none' if not C['numeral_collisions'] else json.dumps(C['numeral_collisions'])))
L.append('- Old placeholder dockets still in files: only the history lines of the Dec 11 sync notes in README.md and FILING-CARD.md of V, T, C, F7, F8 ("JX-PPA-B2x to JX-PPA-05x"); none in any specification or drawing.')
L.append('- Master rows and sealed items appear here only as IDs or counts.')
TXT='\n'.join(L)+'\n'; TXT=TXT.replace('air-gap computer (#450)','air-gap computer (held row, not touched here)')
open(N+'SUMMARY.md','w').write(TXT)
print(TXT[TXT.index('## Pick-to-host'):])
