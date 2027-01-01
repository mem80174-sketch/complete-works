import re, json, os
L='/workspace/legal'; G=L+'/11-go-to-market'
W=L+'/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20'
APP={'PPA-1':'64/204,907','PPA-2':'64/204,951','PPA-3':'64/204,976','PPA-4':'64/204,991','PPA-5':'64/205,008','PPA-6':'64/205,021',
'PPA-FS-A':'64/205,038','PPA-FS-B':'64/205,050','PPA-FS-C':'64/205,061','PPA-FS-D':'64/205,065','PPA-FS-E':'64/205,075','PPA-FS-F':'64/205,084','PPA-FS-G':'64/205,090'}
# --- master rows
master={}
for l in open(L+'/INVENTIONS-MASTER.md'):
    m=re.match(r'^\| (\d{1,3}) \| ',l)
    if m and int(m.group(1)) not in master:
        master[int(m.group(1))]=l.split(' | ')[1]
assert sorted(master)==list(range(1,267))
# --- catalog fields rows 1-246
cat={}; cur=None
for l in open(G+'/CATALOG-FULL-PRIVATE.md'):
    m=re.match(r'^### #(\d+) — (.*)',l)
    if m: cur=int(m.group(1)); cat[cur]={'title':re.sub(r'\s*\*\*TOP PROFIT\*\*','',m.group(2)).strip,'top':'TOP PROFIT' in l}; continue
    if cur is None: continue
    for k,tag in [('fs','Filing status:'),('cmp','C/M/P:'),('deal','Best deal types:'),('diff','Difficulty / cost:')]:
        if l.startswith('- **'+tag+'**'): cat[cur][k]=l.split('**',2)[2].strip
def short(s,n=70):
    s=re.sub(r'\s*\(t\d+u.*','',s); s=re.sub(r'\*\*','',s).strip
    return s if len(s)<=n else s[:n-1].rstrip+'…'
NEW={ # rows 247-266: the rows; family placement per PPA-16 trace or OPEN
247:('component','OPEN (check filed text; pulled into PPA-16 context)','C','mid'),
248:('component','OPEN (check filed text)','C','cheap'),
249:('subsystem','referenced in PPA-16 (rack-link)','P','upper'),
250:('component','OPEN (check filed text)','C','mid'),
251:('component','OPEN (check filed text)','M','mid'),
252:('subsystem','referenced in PPA-16 (rack-link)','P','upper'),
253:('component','OPEN (check filed text)','C','mid'),
254:('subsystem','likely 64/205,101 security family — counsel confirm','C','sec'),
255:('subsystem','likely 64/205,101 / 64/205,084 — counsel confirm','P','sec'),
256:('subsystem','likely 64/205,101 — counsel confirm','P','sec'),
257:('component','OPEN (check filed text)','C','mid'),
258:('component','PPA-16 (filed Nov 24, 2026, 64/205,358)','C','mid'),
259:('component','PPA-16 (filed Nov 24, 2026, 64/205,358)','C','mid'),
260:('subsystem','PPA-16 (filed Nov 24, 2026, 64/205,358)','C','mid'),
261:('subsystem','PPA-16 (filed Nov 24, 2026, 64/205,358)','C','upper'),
262:('component','PPA-16 (filed Nov 24, 2026, 64/205,358)','C','fast'),
263:('component','PPA-16 (filed Nov 24, 2026, 64/205,358)','C','mid'),
264:('subsystem','PPA-16 (filed Nov 24, 2026, 64/205,358)','P','max'),
265:('system','PPA-16 (filed Nov 24, 2026, 64/205,358)','P','max'),
266:('subsystem','PPA-16 (filed Nov 24, 2026, 64/205,358)','P','upper'),}
CONNECT={'PPA-1':'vehicle chassis, work-bay, fleet ops','PPA-2':'marine platforms, cold storage, floating sites','PPA-3':'hulls, floating structures, US/allied/world material sets',
'PPA-4':'power island, campus, grid tie, DC distribution, heat export','PPA-5':'satellites, orbital compute, energy-return packs','PPA-6':'fab parks, fab shells, shared utilities',
'PPA-FS-A':'memory stacks, GPUs/CPUs, boards, optical I/O','PPA-FS-B':'path intake, energy door, inner door','PPA-FS-C':'paths, lanes, cables, branching, hops',
'PPA-FS-D':'store / buffer / recycle (optional with PPA-16 stripped path)','PPA-FS-E':'material regions, sectioned units, rack frame','PPA-FS-F':'control layer over everything (timing only, no capacity)',
'PPA-FS-G':'containers, racks, wall/floor racks, housings, flood/empty/seal','PPA-16':'super cable ↔ energy door ↔ chambers ↔ rack board ↔ parts; containers, the cases, open room, wall unit, flood/gel'}
rows=[]
for n in range(1,267):
    c=cat.get(n,{})
    title=short(c.get('title') or master[n])
    fs=c.get('fs','')
    fams=re.findall(r'PPA-(?:FS-)?[A-G1-6]\b',fs)
    fams=[f for f in dict.fromkeys(fams)]
    if n in NEW:
        level,filed,cmp_,grp=NEW[n]; fams=['PPA-16'] if n>=258 else fams
        diff={'cheap':'Easier, low cost','fast':'Medium, low-mid cost (public parts)','mid':'Medium, mid cost','upper':'Medium-hard, mid-high cost','max':'Hard, high cost','sec':'Medium, low-mid cost (software)'}[grp]
    else:
        level='component'
        if 'TRADE-SECRET' in fs: filed='trade secret — pointer only'; level='know-how'
        elif 'NOT A PRODUCT' in fs: filed='not a product'; level='—'
        elif 'security' in fs: filed='security option — likely 64/205,101; counsel confirm'; level='subsystem'
        elif fams: filed='FILED Nov 23: '+', '.join(f"{f} {APP[f]}" for f in fams)
        else: filed='not in a Nov-22 family; filed-text coverage OPEN (counsel check)'
        if 'DRAFT-PPA' in fs: level='system' if any(f in fams for f in ['PPA-1','PPA-2','PPA-3','PPA-4','PPA-5','PPA-6']) else 'subsystem'

        m=re.search(r'\*\*\s*?([CMP])\b',c.get('cmp','')) or re.match(r'([CMP])',c.get('cmp',''))
        cmp_=m.group(1) if m else '—'
        d=c.get('diff','Medium'); diff=d.split('.')[0]
        if diff.startswith('Do'): diff='Medium (file/confirm coverage first)'
        grp=None
    # deal mode
    if level=='—': deal,lp='not sold','—'
    elif level=='know-how': deal,lp='license (NDA know-how fee) only','LICENSE-ONLY'
    elif filed.startswith('not in') or filed.startswith('OPEN'): deal,lp='license (after coverage confirmed)','LICENSE-ONLY'
    elif 'security' in filed or grp=='sec' or fams==['PPA-FS-F']: deal,lp='license (software / eval / subscription)','LICENSE-ONLY'
    elif level in ('system',) or n in (11,12,261,264,265,266) or any(f in fams for f in ['PPA-4','PPA-5','PPA-6','PPA-1','PPA-2','PPA-3']):
        deal,lp='license + partner (JDA / paid build) ; sell = counsel flag','PARTNER-ABLE'
    elif level=='subsystem': deal,lp='license + partner ; sell = counsel flag','PARTNER-ABLE'
    else: deal,lp='license (add-on / feature)','LICENSE-ONLY'
    # tier tags
    t=[]
    dl=diff.lower
    if dl.startswith('easier') or 'PPA-FS-F' in fams or grp in('cheap','sec'): t.append('CHEAP')
    if dl.startswith('easier') or grp=='fast' or any(f in fams for f in ['PPA-FS-G','PPA-FS-E']) or n in (265,): t.append('FAST')
    if level not in('—','know-how') and 'software' not in deal: t.append('SUPPLY')
    if dl.startswith('medium') and not dl.startswith('medium-hard'): t.append('MID')
    if dl.startswith('medium-hard') or grp=='upper' or c.get('top'): t.append('UPPER')
    if dl.startswith('hard') or grp=='max' or (c.get('top') and cmp_=='P'): t.append('MAX')
    if c.get('top') or n in (11,12,261,264,265,266): t.append('MAXPROFIT')
    if level in ('component','subsystem') : t.append('OPTIONS')
    if cmp_=='M' or any(f in fams for f in ['PPA-1','PPA-2','PPA-3','PPA-5']): t.append('M-GATED')
    if level=='—': t=['—']
    conn='; '.join(CONNECT[f] for f in fams if f in CONNECT) or ('PPA-16 stack (rack board, links, cable)' if n in (249,252) else 'see family / OPEN')
    rows.append(dict(n=n,title=title,level=level,filed=filed,cmp=cmp_,deal=deal,lp=lp,tiers=' '.join(t),diff=diff,conn=conn))
json.dump(rows,open(G+'/tiers-/TIERS--ROWS.json','w'),indent=1,ensure_ascii=False)
from collections import Counter
print(Counter(r['lp'] for r in rows)); print(Counter(x for r in rows for x in r['tiers'].split))
print(Counter(r['level'] for r in rows))
