import json,re,collections,gen,merge,bundle_d
from docs import md2pdf,TODAY,FEEURL,S
ROOT='repo-path/legal/09-new-ideas/chain-coverage-'
L=gen.L; byid=gen.byid
pk={'A':'JX-PPA-030-PN-8A','B':'JX-PPA-031-PN-8B','C':'JX-PPA-032-PN-8C','BC':'JX-PPA-031-PN-8BC','D':'JX-PPA-033-PN-8D'}
bun={n:b for b in 'ABCD' for n in gen.BUN[b]['rows']}
inpk={};held={}
for b in 'ABC':
    for v in gen.VAR[b]:
        if re.match(r'PICK|EXP',v['id']): held[v['id']]=b
        elif gen.keep_variant(v): inpk[v['id']]=b
sealv={v['id'] for v in gen.SEALEDV}; holdv={v['id'] for v in gen.HOLDV}
EXPORT={322:'space power beaming',323:'space power (sun ring)',365:'space residence units',375:'space power relay coordination',369:'ground receiving hub for space power',341:'trapped-ion quantum'}
DISC={321:'v1 shared publicly on X (Project-tooling share) Sep 29, 2026 — US grace period ends Sep 29, 2027; foreign rights likely lost for v1',322:'HelioMesh "came from project-tooling too" — check whether any Project-tooling share link was ever public',323:'same HelioMesh check',375:'same HelioMesh check'}
R=[e for e in L if e['kind']=='ROW']
def nm(e): return gen.short_title(e['name'])[:110].replace('|','/')
g=[f'# GAP-LIST — chain coverage ()\n\n{TODAY}. Ranked list of everything in your chain that was **not** yet covered by filed text, and where each now goes. Nothing filed, sent or paid. ⚠ = public-disclosure risk; ✈ = export check first.\n']
g.append('## Rank 1 — chain links (the spine that ties the builds together, up and down the chain)\n\n| # | Item | Status before | Goes in | The words (date) |\n|---|---|---|---|---|')
for k in ['K1','K2','K3','K4','K5','K6','K7']:
    e=byid[k]; g.append(f"| {k} | {e['name'][:100]} | {e['status']} | PN-8A | {e['words'][:140].replace('|','/')} ({e['words_src']}) |")
g.append('\nRow #342 (pack more into one space without losing tiny pieces; safety nets) is the same item as K7 and is covered there.\n')
gr=sorted([e for e in R if e['status']=='GAP'],key=lambda e:-(e.get('weight') or 0))
g.append('## Rank 2 — item rows with no filed text (gaps), by weight\n\n| Rank | Item | Weight | Goes in | Flags | The words (date) |\n|---|---|---|---|---|---|')
for i,e in enumerate(gr,1):
    n=e['row']; dest={'A':'PN-8A','B':'PN-8B (or PN-8BC)','C':'PN-8C (or PN-8BC)'}.get(bun.get(n),'HOLD' if n==320 else ('PN-8A via K7' if n==342 else '-'))
    fl=' '.join(x for x in [('⚠ '+DISC[n]) if n in DISC else '',('✈ '+EXPORT[n]) if n in EXPORT else '','HOLD — sealed-adjacent delivery modes; counsel first' if n==320 else ''] if x)
    q,w=gen.quote(n) if str(n) in gen.rows else ('','')
    g.append(f"| {i} | #{n} {nm(e)} | {e.get('weight')} | {dest} | {fl} | {q[:120].replace('|','/')} ({w}) |")
gg=[e for e in R if e['status']=='GENERAL']
g.append(f'\n## Rank 3 — rows filed only in general wording ({len(gg)})\n\nCovered in general terms already. {sum(1 for e in gg if e["row"] in bun)} get specific sections in PN-8D; the rest are kept out for the reason shown.\n\n| Item | General wording in | Goes in |\n|---|---|---|')
WHY={41:'working name, not a product',44:'business tiers, not a product',89:'inventorship rule, not a product',119:'standing rule',129:'sealed-adjacent',133:'security / sealed-adjacent',134:'kill-switch option, sealed',142:'security option, sealed',186:'direction / need, not a build',193:'direction / need',195:'direction / need',255:'owner-only stop, security',290:'service policy',295:'policy concept',327:'security bait, sealed-adjacent'}
for e in gg:
    m=e.get('match') or {}
    g.append(f"| #{e['row']} {nm(e)} | {m.get('app','')} {m.get('appno','')} | {'PN-8D' if e['row'] in bun else 'kept out: '+WHY.get(e['row'],'')} |")
VG=[e for e in L if e['kind']=='VERSION' and e['status']=='GAP']
cnt=collections.Counter
lines=[]
for e in VG:
    i=e['id']
    if i in inpk: d='in '+{'A':'PN-8A','B':'PN-8B','C':'PN-8C'}[inpk[i]]+' §9'; cnt['in packet']+=1
    elif i in held: d='held — adopted pick, your call'; cnt['held pick']+=1
    elif i in sealv: d='sealed list'; cnt['sealed']+=1
    elif i in holdv: d='HOLD'; cnt['hold']+=1
    else: d='not placed — process / duplicate / public part / review'; cnt['not placed']+=1
    lines.append(f"| {i} | {re.split(r'\\s\\|\\s',e['name'])[0][:110].replace('|','/')} | {d} |")
g.append(f'\n## Rank 4 — version-level gaps (auto term-match; verify)\n\n{len(VG)} versions had no close match in filed text by the automatic check. Where they went: '+', '.join(f'{k} {v}' for k,v in cnt.items)+'. "Not placed" rows are mostly process notes, duplicates of a placed row, or public parts; scan them and say if any should go in.\n\n| ID | Version | Where |\n|---|---|---|')
g+=lines
open(f'{ROOT}/GAP-LIST-.md','w').write('\n'.join(g)); md2pdf(f'{ROOT}/GAP-LIST-.md')
json.dump(dict(cnt),open('vcount.json','w'))
# SEALED LIST
sl=[f'# SEALED / HOLD list ()\n\n{TODAY}. Names only. These stay out of every new packet. Nothing here goes into a public search or a filing until counsel says so.\n','## Sealed item rows','']
for e in R:
    if e['status']=='SEALED': sl.append(f"- #{e['row']} {re.sub(r'[^A-Za-z0-9 /#+-]','',e['name'])[:60]}")
sl+=['','## Sealed chain versions (by ID only)','',', '.join(sorted(sealv|{e['id'] for e in L if e['kind'] in('SEALED',) or (e['kind']=='VERSION' and e['status']=='SEALED')})),'','## HOLD (counsel first)','','- #320 Cat 5 hurricane stoppers (delivery modes)','- Versions: '+', '.join(sorted(holdv)),'','## Not in this run','','- PN-5A–D (export hold; unfiled) — out, unchanged.']
open(f'{ROOT}/SEALED-LIST-.md','w').write('\n'.join(sl))
print(cnt,len(gr),len(gg))
