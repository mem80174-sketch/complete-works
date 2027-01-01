import json,re,csv,collections,html
L=json.load(open('ledger-final.json'))
byid={e['id']:e for e in L}
rowst={e['row']:e for e in L if e.get('row')}
tiers=json.load(open('/workspace/legal/09-new-ideas/run-full-phase1-/step4/TIERS-ALL-ITEMS-.json'))
# inheritance: a version that restates a row (#N / row#N at start) takes that row's manual verdict
for e in L:
    if e['kind']!='VERSION' or e['status'] not in('GAP','GENERAL'): continue
    m=re.match(r'\s*(?:the\s+)?(?:row)?#(\d{1,3})\b',e['name'])
    if m and int(m.group(1)) in rowst:
        r=rowst[int(m.group(1))]
        if r['status'] in('FILED','GENERAL','SEALED','NOT-A-PRODUCT') or r['status']=='GAP':
            e['status']=r['status']; e['match']=r['match']; e['review']=f"inherits row #{m.group(1)} verdict"
for e in L:
    if e['kind']=='ROW' and e['status']=='GENERAL' and e.get('review','').startswith('auto'):
        m=e.get('match') or {}
        if m.get('app') and m['app'] in e.get('catalog_filing','') or (m.get('score') or 0)>=0.5:
            e['status']='FILED'; e['review']='auto term-match + catalog family agree (counsel to confirm)'
POS={'C':"just under / equal to today's market (floor)",'M':"equal to / a bit over today's market",'P':"above today's market (best)"}
# bundle membership
BA=[46,48,53,58,60,66,68,69,70,75,79,80,82,94,98,100,101,104,110,112,113,114,116,118,121,126,145,156,198,233,300,334,335,337,339,341,344,346]
BB=[28,31,34,343,348,350,352,353,355,356,361,368]
BC=[321,322,323,330,331,332,333,338,363,365,366,367,369,374,375,376,377]
HOLD=[320]
bund={}
for r in BA: bund[r]='A'
for r in BB: bund[r]='B'
for r in BC: bund[r]='C'
for k in ['K1','K2','K3','K4','K5','K6','K7']: byid[k]['bundle']='A'
for e in L:
    if e.get('row') in bund: e['bundle']=bund[e['row']]
    if e.get('row') in HOLD: e['bundle']='HOLD (export/military-adjacent delivery modes; counsel first)'
PL=json.load(open('placement.json'))
for k in ['K1','K2','K3','K4','K5','K6','K7']: byid[k]['bundle']=PL.get('K:'+k,'PN-8A')
for e in L:
    key=f"ROW{e['row']}" if e['kind']=='ROW' else e['id']
    if key in PL: e['bundle']=PL[key]
    elif e.get('bundle') in ('A','B','C'): e['bundle']={'A':'PN-8A','B':'PN-8BC','C':'PN-8BC'}[e['bundle']]
def short(s,n): s=re.sub(r'\s+',' ',str(s or '')).strip; return s if len(s)<=n else s[:n-1]+'…'
def filedtxt(e):
    m=e.get('match') or {}
    st=e['status']
    if st=='FILED': return f"FILED — {m.get('app','')} {m.get('appno','')}: \"{short(m.get('quote',''),170)}\""
    if st=='GENERAL': return f"general wording only — {m.get('app','')} {m.get('appno','')}: \"{short(m.get('quote',''),150)}\"" if m.get('app') else 'general wording only'
    if st=='GAP': return 'GAP'+(' (auto — verify)' if e.get('review','').startswith('auto') else '')
    return st
# chain per row
out=[]; csvrows=[]
A=out.append
A('# CHAIN-LEDGER —  (private, mode 600)\n')
A('Monday, Nov 30, 2026, about 9 PM PT (America/Los_Angeles). Inventor 100% the project. Read-only on every filed packet. Nothing filed, paid or sent.\n')
A('The ask (, ): "... ." Added (, ): "".\n')
A('## How to read this\n')
A('- **Every catalog item** (invention-master rows #1–#377, the same rows the private catalogs carry) is a section. Under it is its **build chain**: the item plus the parts, versions and combo partners the combine/test run picked to build it at each market tier: **C** (lowest market version: just under or equal to today\'s market) → **M** (adds the next improvements: equal to or a bit over) → **P** (best: above today\'s market). Tiers run C < M < P. Lesser versions are kept, never pruned.')
A('- **Chosen by:** the  full combine (Q20 tiers file TIERS-ALL-ITEMS-.json; 2,536 items, every pair both ways) plus any registered sim that serves the item (STEP4-SIM-LIBRARY, SIM-RESULTS  / ). Bench tests are noted, never blocking.')
A('- **The words:** quoted with the date/source. Where a version is a test pick, the quote is the idea words for that piece, or the master row provided; picks were kept under the A5 rule (): "?"')
A('- **Filed status:** FILED (app number + short quote of the filed text), general wording only, GAP, SEALED (trade secret / military / nuclear: named only, never filed), PUBLIC (a public building block, not the standing alone), optional design choice (needs the adopt words), PROCESS/RULE (not a claimable feature). Rows were checked by hand against all 27 filed texts (grep + reading); versions were checked by an automated term match first and marked "(auto — verify)" where not hand-checked. Counsel (counsel) confirms; a provisional gives a date for what is written, claims come in the non-provisional.')
A('- Full register of every version (2,474 entries) is in CHAIN-LEDGER.csv beside this file.\n')
cnt=collections.Counter
for n in range(1,378):
    e=byid.get('INV%03d'%n)
    if not e: 
        A(f"\n### #{n} — sealed row (named only)\n- Filed status: SEALED — kept as trade secret / sealed; not in any filing.\n"); continue
    A(f"\n### #{n} — {short(e['name'],200)}")
    A(f"- **C/M/P:** {e.get('cmp','') or 'n/a'} · **Bundle:** {e.get('bundle','—')}")
    A(f"- **The words:** {short(e.get('words') or '(see source)',330)} — *{short(e.get('words_src'),140)}*")
    A(f"- **Filed status:** {filedtxt(e)}  ({e.get('review','')})")
    A(f"- **Chosen by:** {short(e.get('chosen'),300)}")
    t=tiers.get('INV%03d'%n,{})
    if t:
        A('\n| Tier (market position) | Version id | Plain name | Filed status |\n|---|---|---|---|')
        seen=set
        for tier in 'CMP':
            for v in t.get(tier,[]):
                if v in seen: continue
                seen.add(v); ve=byid.get(v,{'name':v,'status':'SEALED' if re.match(r'(SEAL|MS-|TS-|NUC)',v) else '?'})
                nm='(sealed, named only)' if ve.get('status')=='SEALED' else short(ve.get('name'),110)
                A(f"| {tier} — {POS[tier]} | {v} | {nm.replace('|','/')} | {short(filedtxt(ve) if ve.get('status')!='SEALED' else 'SEALED',120).replace('|','/')} |")
# chain links
A('\n## Chain links found in the rack / path checks (–)\n')
for k in ['K1','K2','K3','K4','K5','K6','K7']:
    e=byid[k]; A(f"- **{k} — {e['name']}.** The words: {e['words']} — *{e['words_src']}*. Filed status: {filedtxt(e)}. Bundle {e.get('bundle')}.")
open('../CHAIN-LEDGER-.md','w').write('\n'.join(out)+'\n')
with open('../CHAIN-LEDGER-.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['id','kind','row','plain_name','cmp','his_words','words_source_date','chosen_by','filed_status','filed_app','filed_appno','filed_quote','review','bundle','in_C_M_P_of'])
    mem=collections.defaultdict(list)
    for it,d in tiers.items:
        for tier in 'CMP':
            for v in d.get(tier,[]): mem[v].append(f"{tier}:{it}")
    for e in L:
        m=e.get('match') or {}
        w.writerow([e['id'],e['kind'],e.get('row',''),short(e.get('name'),300),e.get('cmp',''),short(e.get('words'),400) if e['status']!='SEALED' else '(sealed)',short(e.get('words_src'),160),short(e.get('chosen'),400),e['status'],m.get('app',''),m.get('appno',''),short(m.get('quote',''),260),e.get('review',''),e.get('bundle',''),' '.join(dict.fromkeys(mem.get(e['id'],[])))[:500]])
json.dump(L,open('ledger-final2.json','w'),indent=0)
c=collections.Counter; 
for e in L: c[(e['kind'],e['status'].split(' (')[0].split(' —')[0])]+=1
print(c)
print('total',len(L))
