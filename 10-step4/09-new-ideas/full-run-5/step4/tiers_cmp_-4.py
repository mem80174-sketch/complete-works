"""- C / M / P TIERS, worst to best, as many tiers inside each as the record supports (LOCKED method and placements).
C = Commercial = floor / worst, M = Military = middle, P = Private = ceiling / best (/ lock).
Ranked from REAL PHYSICS standing in this run (share of an item's executed sims whose physics verdict holds on paper) plus what was actually
TESTED (number of executed sims) and FILED (filing record: MAXED-AUDIT- section 8 + FILED-LOG.md; not loose row words). NOT from the 1/3/6 keyword partner lists (keyword scores are not physics).
Method (locked): C = standing < 0.5 (FAIL dominates) plus items with no executed physics sim yet (C-0, needs_sim);
M = 0.5 <= standing < 1.0; P = standing 1.0 (every executed sim holds on paper). : these standing cuts are an ORDERING aid, NOT locked as the C/M/P method; per item C = its worst line, M = middle, P = over-capped best (NOV18-WMB-PASS-).
Sub-tiers: standing level (0.05 steps), then filed vs not, then tested depth (1 / 2-4 / 5-9 / 10+ sims). Worst first.
The options (outlines x heights x diameters x walls; 12 holes AND 6 large / 2 mid / 6 small; first and second engine design) are ALL kept and ranked
into the same locked C/M/P method on their own structural physics; none dropped, none made the only best. No engine number invented.
Sealed / military rows and private INV296-INV315 / trade-secret rows are named only as excluded, not tiered here. No legal or patent-outcome line."""
import sys as _gs; _gs.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4'); import guard_t4298u  #  full write guard
import json,re,collections,time,glob as _g
PUBSET_T=set
for _f in _g.glob('/workspace/legal/09-new-ideas/full-run-/step4/newk_t40*.py'):
    PUBSET_T|=set(re.findall(r"\('(P[A-Z0-9-]+1)'",open(_f).read))
S='/workspace/legal/09-new-ideas/full-run-/'
L=json.load(open(S+'step4/LOOP-RESULTS-.json')); SIMS=L['sims']
SR=json.load(open(S+'SEPARATE-PHYSICS-RANKINGS-.json'))
MT=open('/workspace/legal/INVENTIONS-MASTER.md').read
rows={}
for l in MT.split('\n'):
    m=re.match(r'^\| *(\d+) *\|([^|]*)\|',l)
    if m and int(m.group(1)) not in rows: rows[int(m.group(1))]=l
EXCL={43,303,304,30}|set(range(296,316))
FILEDRE=re.compile(r'\bFILED\b|\b64/\d{3},\d{3}\b|filed provisional|filed PPA|PPA-\d+[A-Z]? \(filed',re.I)
def norm(it):
    m=re.match(r'^#(\d+)$',it) or re.match(r'^INV-?(\d+)$',it)
    return 'INV%03d'%int(m.group(1)) if m else it
st={}
for r in SR['A_item_physics_standing_ranked']:
    k=norm(r['item']); s=r['physics_standing (share of its sims that hold on paper; derived)']
    if k in st: o=st[k]; n=o['sims']+r['sims']; st[k]={'standing':round((o['standing']*o['sims']+s*r['sims'])/n,3),'sims':n,'fail_sims':o['fail_sims']+r['fail_sims']}
    else: st[k]={'standing':s,'sims':r['sims'],'fail_sims':r['fail_sims']}
# rows whose own id has no sim: use the sims of the knobs / sims its own row text names (e.g. #398 -> HENG-ENGINE-FROM-DRAWINGS-T4128U1), labelled 'via row text'
VIA={}
for n,l in rows.items:
    k='INV%03d'%n
    if k in st: continue
    ks=[x for x in set(re.findall(r'\b(H[A-Z0-9]+(?:-[A-Z0-9]+)*)\b',l)) if x in st]
    if ks:
        tot=sum(st[x]['sims'] for x in ks)
        st[k]={'standing':round(sum(st[x]['standing']*st[x]['sims'] for x in ks)/tot,3),'sims':tot,'fail_sims':sum((st[x]['fail_sims'] for x in ks),[])}; VIA[k]=sorted(ks)
# FILED status from the filing record, not loose row-text words: rows 1-381 from MAXED-AUDIT-.md section 8 "Filing" column (FILED / UNFILED / sealed);
# pointer rows #399-#404 point at filed packets (PN-9A 64/210,233; PN-3 64/209,221; PPA-20D 64/209,236; PN-4 64/209,213; PN-6 64/209,228; PN-7 64/209,246 per FILED-LOG.md);
# #405 PN-5 set UNFILED; #382-#398 not found in the filing logs checked (incl. #395 shape and #398 engine) -> not filed.
FILEDMAP={}
_A=open('/workspace/legal/09-new-ideas/maxed-audit-/MAXED-AUDIT-.md').read.split('\n'); _i=[k for k,l in enumerate(_A) if l.startswith('## 8. Full table')][0]
for l in _A[_i:]:
    m=re.match(r'^\| *(\d+) *\|',l)
    if m:
        c=[x.strip for x in l.strip.strip('|').split('|')]; FILEDMAP[int(m.group(1))]=(c[4].startswith('FILED'),c[5])
for n,app in ((366,'in filed PN-8BC (FINDINGS  line 114)'),(378,'PN-9B 64/210,235 (FINDINGS  row 34)'),(380,'in filed PN-9A 64/210,233 (parent )'),(381,'in filed PN-9A 64/210,233 (parent )'),(399,'PN-9A 64/210,233'),(400,'PN-3 64/209,221'),(401,'PPA-20D 64/209,236'),(402,'PN-4 64/209,213'),(403,'PN-6 64/209,228'),(404,'PN-7 64/209,246')): FILEDMAP[n]=(True,app)
def filed(k):
    m=re.match(r'INV(\d+)$',k)
    return bool(m and FILEDMAP.get(int(m.group(1)),(False,''))[0])
def depth(n): return '10+ sims' if n>=10 else ('5-9 sims' if n>=5 else ('2-4 sims' if n>=2 else '1 sim'))
DORD={'1 sim':0,'2-4 sims':1,'5-9 sims':2,'10+ sims':3}
items=set(st)|{'INV%03d'%n for n in rows}
excluded=sorted(k for k in items if re.match(r'INV(\d+)$',k) and int(k[3:]) in EXCL)
import ast as _ast
_src=open('/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20/s4b_bwlevers.py').read
PUBLIC_COMBO_EXTRA=set(_ast.literal_eval(_src.split('PUBLIC_COMBO_EXTRA = ',1)[1].split('\n',1)[0]))   # : PSTARLINK1 etc. are PUBLIC (s4b_bwlevers.py line 408)
PUBREF=sorted(k for k in items if k in PUBLIC_COMBO_EXTRA or k=='Starship' or k.startswith('PUB') or 'STARSHIP' in k.upper or (k in PUBSET_T))   # : public / comparison (incl. s4b_bwlevers PUBLIC_COMBO_EXTRA such as PSTARLINK1), NOT the tier items
excluded=excluded+PUBREF
tiers=collections.defaultdict(list)
for k in sorted(items):
    if k in excluded: continue
    if k not in st:
        tiers[('C',-1.0,False,'0 sims')].append(k); continue
    s=st[k]['standing']; band='C' if s<0.5 else ('M' if s<1.0 else 'P')
    tiers[(band,round(round(s/0.05)*0.05,2),filed(k),depth(st[k]['sims']))].append(k)
def key(t):
    b,s,f,d=t; return ('CMP'.index(b),s,int(f),DORD.get(d,-1))
out={'C':[],'M':[],'P':[]}
for t in sorted(tiers,key=key):
    b,s,f,d=t
    lab=('C-0 no executed physics sim in this run (paper not run yet; NOT a bench gap)' if s<0 else
         '%s | physics standing %.2f | %s | tested %s'%(b,s,'FILED (filing record)' if f else 'not filed',d))
    out[b].append({'tier':'%s%d'%(b,len(out[b])+1),'label':lab,'locked_':True,'count':len(tiers[t]),
                   'items':[{'id':k,'filed':(FILEDMAP.get(int(k[3:]),(False,''))[1] if re.match(r'INV\d+$',k) and filed(k) else None),'via_row_text':VIA.get(k),'standing':st.get(k,{}).get('standing'),'sims':st.get(k,{}).get('sims',0),'fail_sims':st.get(k,{}).get('fail_sims',[])[:6]} for k in tiers[t]]})
# the options: shape / frame / engine-use cases, ranked by their own structural physics (window of wall steps that stand AND stay <= 10% structure), all kept
E_=SR['E_shape_frame_engine']['all_cases']
opt=collections.defaultdict(list)
for c in E_:
    n=len(c['window_steps_in (holds standing AND within flying 10%; derived)'])
    band='C' if n<=2 else ('M' if n<=5 else 'P')
    opt[(band,n)].append({'outline':c['outline'],'height_m':c['height_m'],'diameter':c['diameter'].split(' (')[0],'window_steps_in':c['window_steps_in (holds standing AND within flying 10%; derived)'],
                          'inside_m3_at_thinnest_window':(c['at_thinnest_window_step'] or {}).get('inside_capacity_m3')})
oout={'C':[],'M':[],'P':[]}
for t in sorted(opt,key=lambda t:('CMP'.index(t[0]),t[1])):
    b,n=t; oout[b].append({'tier':'%s%d'%(b,len(oout[b])+1),'label':'%s | %d wall steps that hold standing full AND keep structure <= 10%% of loaded mass (derived; PUBLIC buckling / practice rules)'%(b,n),'locked_':True,'count':len(opt[t]),'options':opt[t]})

# ----  PAPER-MAXED status (binding): bench / measured is NOT the test. Maxed = paper/PC work done on what provided:
# every sim serving the item EXECUTED in this run, none carries an ASSUMED input, no item number left not-derived, C/M/P triple present.
# ASSUMED input -> PAPER GAP (labelled, not invented, not skipped). Not maxed is NOT a legal or filing conclusion.
ASSRE=re.compile(r'\bASSUMED\b|\bassumed\b')
GAPRE=re.compile(r'not derived from the design here|needs_sim|not_derived|NOT derived')
BENCHRE=re.compile(r'bench_reused')
per=collections.defaultdict(lambda:{'exec':0,'notexec':[],'assumed':[],'gap':[],'bench_only':[],'cmp':0})
for i,r in SIMS.items:
    for it in r.get('serves',[]) or []:
        k=norm(it); p=per[k]; js=json.dumps(r)
        st_=str(r.get('status',''))
        if BENCHRE.search(st_): p['bench_only'].append(i); continue   # : bench record neither counts for nor against maxed
        if r.get('executed'): p['exec']+=1
        else: p['notexec'].append(i)
        if ASSRE.search(js): p['assumed'].append(i)
        if r.get('executed') and GAPRE.search(js): p['gap'].append(i)
        if any(x in js for x in ('worst','"C"','C-tier')) and any(x in js for x in ('best','"P"','P-tier')): p['cmp']+=1
for k,ks in VIA.items:
    for x in ks:
        for f in ('notexec','assumed','gap','bench_only'): per[k][f]+=per[x][f]
        per[k]['exec']+=per[x]['exec']; per[k]['cmp']+=per[x]['cmp']
PM={}
for k in sorted(set(per)|{'INV%03d'%n for n in rows}):
    if re.match(r'INV(\d+)$',k) and int(k[3:]) in EXCL: continue
    p=per[k]
    if p['exec']==0: s_='NOT RUN ON PAPER YET (no executed sim in this run)'
    elif p['assumed']: s_='PAPER GAP: ASSUMED input(s) (kept labelled ASSUMED; not invented; not maxed)'
    elif p['notexec']: s_='PAPER GAP: serving sim(s) not executed in this run'
    elif p['gap']: s_='PAPER GAP: item-specific number not derived from the design (public family kernels only)'
    else: s_='MAXED ON PAPER (: every serving sim executed here, no ASSUMED input, no underiv. number; bench not required)'
    PM[k]={'status':s_,'executed_sims':p['exec'],'not_executed':p['notexec'][:8],'assumed_in':p['assumed'][:8],'not_derived_in':p['gap'][:6],'bench_records_kept':len(p['bench_only'])}
HELD={'INV379':'PN-9C held for counsel (); RUN only, not unheld, not filed','INV322':'carried in held PN-8H (FINDINGS )','INV369':'carried in held PN-8H (FINDINGS )','INV385':'#385 waits for lawyer'}
SPLIT={'can_be_filed_paper_maxed_unfiled (NOT a legal clearance; ready on paper only)':[],'held_for_lawyer':[],'already_filed':[]}
for k,v in PM.items:
    if not re.match(r'INV\d+$',k): continue
    if filed(k): SPLIT['already_filed'].append(k); continue
    if k in HELD: SPLIT['held_for_lawyer'].append({'id':k,'why':HELD[k],'paper':v['status']}); continue
    if v['status'].startswith('MAXED ON PAPER'): SPLIT['can_be_filed_paper_maxed_unfiled (NOT a legal clearance; ready on paper only)'].append(k)
    else: SPLIT['held_for_lawyer'].append({'id':k,'why':'unfiled, paper not maxed yet','paper':v['status']})

res={'run':' run,  pass (every executed sim called this pass) C/M/P TIERS (worst to best; locked method and placements, -)','generated':time.strftime('%Y-%m-%d %H:%M PT'),
 'method_locked':__doc__,'loop_passes':L['passes'],
 'items_tiers':out,'items_tier_counts':{b:[x['count'] for x in v] for b,v in out.items},
 'his_options_tiers (frame / engine-use outlines x heights x diameters x walls; all kept)':oout,
 'his_options_tier_counts':{b:[x['count'] for x in v] for b,v in oout.items},
 'engine_options_kept_not_split_by_physics':{'hole layouts':['12 holes','6 large / 2 mid / 6 small'],'designs':['first engine design (-)','second engine design ( split tripod), beside the first'],
    'why':'no executed physics sim separates them yet (the engine thrust / mass / Isp / internals are needs_sim, not invented); both sit together in every option tier'},
 'vehicle':'needs_vehicle_requirements_ (re-executed in THIS run) gives REQUIREMENTS on the frame only (not the engine, not the vehicle); not used to rank the engine',
 'ceiling_status_and_split':'see GAP-LEDGER-.json / .md (: the  regex rule that marked items not maxed for any ASSUMED token is withdrawn)',
 'public_or_comparison_not_his (not tiered)':PUBREF,'excluded_named_only':{'sealed / military':['INV043','INV303','INV304'],'private / trade-secret (named only, not tiered)':'INV030, INV296-INV315'}}
json.dump(res,open(S+'TIERS-CMP-.json','w'),indent=1)
with open(S+'TIERS-CMP-.md','w') as f:
    f.write('# C / M / P tiers, worst to best ( run,  pass (every executed sim called this pass); method and placements LOCKED per -)\n\nC = Commercial = floor / worst, M = Military = middle, P = Private = ceiling / best. Ranked from real physics standing in this run plus tested depth and the filing record (MAXED-AUDIT- section 8 + FILED-LOG.md); not keyword scores. Every option kept. Sealed / military and private INV030, INV296-INV315 named only, not tiered. No engine number invented.\n\n')
    for b in 'CMP':
        f.write('## %s (%d tiers)\n\n'%(b,len(out[b])))
        for x in out[b]: f.write('- **%s** (%d): %s: %s\n'%(x['tier'],x['count'],x['label'],', '.join(i['id'] for i in x['items'][:40])+(' ...' if x['count']>40 else '')))
        f.write('\n')
    f.write('## The frame / engine-use options (all %d kept)\n\n'%len(E_))
    for b in 'CMP':
        for x in oout[b]: f.write('- **%s** (%d): %s\n'%(x['tier'],x['count'],x['label']))
    f.write('\nEngine hole layouts 12 holes AND 6 large / 2 mid / 6 small, and the first and second engine designs, are all kept; no executed physics separates them yet (engine numbers needs_sim).\n')
with open(S+'TIERS-CMP-.md','a') as f:
    f.write('\nPublic / comparison items (not the, not tiered): %s\n\nCeiling status and the unfiled vs held split: GAP-LEDGER-.md.\n'%', '.join(PUBREF))
print({b:len(v) for b,v in out.items}, res['items_tier_counts'], res['his_options_tier_counts'])
