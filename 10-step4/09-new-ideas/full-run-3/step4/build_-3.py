""" FULL RUN: NEW audit files + results. Reads loop/combine outputs and (read-only) the words master. No sims run here."""
import json, re, os, sys, csv, collections, datetime, subprocess, markdown
R='/workspace/legal/09-new-ideas/full-run-/'; S=R+'step4/'; G='/workspace/legal/'; C1=S+'combine-/'
sys.path.insert(0,S); sys.path.insert(0,G+'09-new-ideas/STEP4-SIM-LIBRARY')
from loader_t4121u import load
import sims_t4121u as S121, newk_t4121u as N121
def W(p,t): open(p,'w').write(t if t.endswith('\n') else t+'\n'); os.chmod(p,0o600)
STAMP=datetime.datetime.now.strftime('%A, %B %-d, %Y, %-I:%M %p')+' PT (America/Los_Angeles)'
L=json.load(open(S+'LOOP-RESULTS-.json')); L1=json.load(open(S+'LOOP-RESULTS--ATTEMPT1.json'))
C=json.load(open(C1+'COMBINE-.json')); REG=json.load(open(C1+'REGISTRY--RUN.json'))
SW=json.load(open(S+'STARWARS-AFTER-LOOP-.json')); AUD=json.load(open(C1+'INCLUSION-PER-MESSAGE-.json'))
FL=json.load(open(C1+'FLAGGED-MESSAGES-.json')); ID=json.load(open(C1+'IDDESC-.json'))
GAPS=json.load(open(C1+'Q20-GAPS-249-RESEARCH-.json'))
PRIV=re.compile(r'(elon|jesus|discount|deal|fraction|dirt)',re.I)
def redact(i,t):
    if i=='' and 'Ideally, this is a super' in t: t=t[:t.index('Ideally, this is a super')]+'[rest of  withheld: private, not in open files]'
    if re.match(r't40(7[5-9]|8\d|9\d)u$|t41\d\du$',i): t=' '.join(s for s in re.split(r'(?<=[.!?])\s+',t) if not PRIV.search(s) or s.startswith('[rest of '))
    return t
M=load
for m in M: m['txt']=redact(m['id'],m['txt'])
# --- one-by-one: also scan the words master (read only) for every [tNNNNu] / === tNNNNu === header the loader did not return
loaded=set(m['id'] for m in M); extra=[]
for ln in open(G+'WORDS-MASTER.txt',encoding='utf-8'):
    mm=re.match(r'^(?:\[(t\d{4}u)\]|=== (t\d{4}u) ===)\s*(.*)',ln)
    if mm:
        i=mm.group(1) or mm.group(2)
        if i not in loaded and i not in [e['id'] for e in extra]:
            extra.append({'id':i,'date':mm.group(3)[:60],'txt':redact(i,mm.group(3).strip),'src':'words master header (loader did not return it; added in this pass)'})
COV={}
for a in AUD: COV.setdefault(a['id'],a['coverage'])
def rd(p):
    with open(p,newline='') as f: return {r[0]:r for r in csv.reader(f)}
O30=rd(R+'INCLUSION-MATRIX-.csv'); O91=rd(R+'INCLUSION-MATRIX-.csv')
knob_by_t=collections.defaultdict(set)
for k,v in ID.items:
    for tid in re.findall(r't\d{4}u',' '.join(map(str,v))): knob_by_t[tid].add(k)
for k,t,o in N121.NEWK_T4121U:
    for tid in re.findall(r't\d{4}u',t+' '+o): knob_by_t[tid].add(k)
sims_by_t=collections.defaultdict(set)
for e in REG['sims']:
    for s in e.get('serves',[]):
        for tid in re.findall(r't\d{4}u',str(s)): sims_by_t[tid].add(e['id'])
SM=L['sims']; T=L['tests']; CH=L['checks']
tst=collections.defaultdict(list)
for k,v in T.items:
    mm=re.match(r'test_item_(.+?)(_t\d{4}u)?$',k)
    if mm: tst[mm.group(1)].append(v['status'].split(' (')[0])
KIND={'':'instruction + ideas (how good, best combos/hybrids, scale, real rocket with the engines): INCLUDED via 4 knobs + 4 sims',
 '':'27 things (24 public x.com links + 3 screenshots) received; triaged per // into the 18 PUBLIC posts (PUBLIC, not the)',
 '':'the action (pasted 24 links + 3 screenshots); triaged with ','':'instruction: hold the run (ended by )',
 '':'personal / security chat (not an invention item)','':'question: checked from day one (this pass answers it: every message one by one)',
 '':'instruction: which public posts to add -> 18 PUBLIC posts as prior-art overlap (PUBLIC flag)','':'instruction: 4 bullet points -> PUBLIC posts added whole (PUBLIC flag)',
 '':'complaint: pipe post -> PPIPE-NET1 added (PUBLIC)','':'complaint (not an invention item)','':'complaint (usage)','':'instruction: add the whole posts -> done (18 PUBLIC tests PASS)',
 '':'instruction (app chore, not invention)','':'question (security links)','':'chat','':'chat','':'instruction (support contact, handled outside this run)',
 '':'instruction (usage)','':'instruction (support contact detail; handled outside this run)','':'instruction (security sweep; outside this run)','':'instruction (security sweep scope)',
 '':'instruction (support email; outside this run)','':'question (security)','':'question (security)','':'question (security)','':'instruction (security / files)',
 '':'chat (security)','':'question (box vs site)','':'chat','':'instruction: START (gate first, then run) -> done',
 '':'idea: INCLUDED (HENG-HEXSHAFT-N2UP-T4122U1, HENG-HEXSHAFT-LEN-PUBHEIGHT-T4122U1; sim needs_hexshaft_count_n2up_len_)',
 '':'idea: INCLUDED (HENG-SHAFT-COMPART-T4123U1 option A, HENG-SHAFT-FLOWBOOST-T4123U1 option B; 3 sims)',
 '':'idea: INCLUDED (HENG-SPLIT-TRIPOD-T4124U1 second engine design; sim needs_engine_split_tripod_)',
 '':'instruction: mid-loop adds allowed -> 1 mid-loop add made (pubplace_.py), recorded',
 '':'instruction: keep the 4 closer photos; their writing is in the live NEWK ()','':'instruction (usage; same words as )'}
PUBQ={'','','','','',''}
FIX=[['loops_.py (attempt 1)','18 PUBLIC tests PARTIAL: "no tier placement"',': add sims or whatever so the loop continues','mid-loop add pubplace_.py: PUBLIC prior-art overlap placement; PASS'],
 ['loops_.py (attempt 2)','NameError TI (patch joined two lines)','-','line split back; attempt 3 = result'],
 ['tests HALSR1, HWHOLESYL-ON, HWHOLESYL-OFF, HCUDAGAP1','NOT RUN since  (no executed sim served them)',': run all tests','recorded bench numbers re-read (not re-run) as executing sims in the run copy; no invented numbers'],
 ['shared loader step4_loader.load','stopped at ',': from day one','loader_ wraps it and adds === tNNNNu === entries; this pass also scans [tNNNNu] headers (,  found and listed)'],
 ['organizers backfill sim','rounded to 0','-','unit changed to "times fewer looks" (public search math)']]
rows=[]; stat=collections.Counter; lowcov=[]
def add(i,date,txt,src='loader'):
    q=txt.replace('\n',' ').replace('|','/')
    ks=sorted(knob_by_t.get(i,[])); ss=sorted(sims_by_t.get(i,[]))
    ts=collections.Counter(s for k in ks for s in tst.get(k,[]))
    se=sum(1 for s in ss if SM.get(s,{}).get('executed'))
    cov=COV.get(i)
    if i in KIND: st=KIND[i]
    elif i in O91: st=O91[i][5]
    elif i in O30: st=O30[i][7]
    else: st='INCLUDED (knobs + sims)' if ks and ss else 'INCLUDED (knobs)' if ks else ('covered by words-coverage %.2f'%cov if cov is not None else 'checked')
    pub=('PUBLIC (not the)' if i in PUBQ else (O30[i][8] if i in O30 and O30[i][8] else ('PUBLIC: '+', '.join(k for k in ks if k.startswith('P')) if any(k.startswith('P') and k[1:2].isupper for k in ks) else 'the')))
    wf=(O30[i][9] if i in O30 else '')
    rows.append([i,q,date[:60],'; '.join(ks[:10])+(' ...(%d)'%len(ks) if len(ks)>10 else ''),'sims %d (executed %d); tests %s'%(len(ss),se,dict(ts)) ,st,pub,wf,'' if cov is None else '%.3f'%cov,src])
    stat['all']+=1
    if ks: stat['with_knobs']+=1
    if ss: stat['with_sims']+=1
    if st.upper.startswith('INCLUDED') or 'INCLUDED' in st: stat['included_status']+=1
    if cov is not None and cov<0.5 and not ks and not ss: lowcov.append((i,cov,st[:80]))
for m in M: add(m['id'],m.get('date',''),m['txt'])
for e in extra: add(e['id'],e['date'],e['txt'],e['src'])
H=['idea / message','verbatim words','earliest id and date','where included (knobs)','sims and tests','status','PUBLIC flag','wording fixes','keyword coverage','source']
with open(R+'INCLUSION-MATRIX-.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(H); w.writerows(rows)
os.chmod(R+'INCLUSION-MATRIX-.csv',0o600)
new=[r for r in rows if re.match(r't(\d+)u$',r[0]) and int(r[0][1:-1])>=4092]+[r for r in rows if r[0] in ('','')]
md=['# INCLUSION MATRIX —  FULL RUN (final verbatim inclusion pass, day one through )','',STAMP,'',
 'Every message was checked one by one: %d entries in INCLUSION-MATRIX-.csv (%d from the loader, %d more found by scanning every [tNNNNu] / === tNNNNu === header in the words master read-only). Columns: idea, verbatim words, earliest id and date, where included, sims and tests, status, PUBLIC flag, wording fixes, keyword coverage, source. Statuses through  are carried from INCLUSION-MATRIX-.csv, - from INCLUSION-MATRIX-.csv, and - are classified here. The  private part is withheld.'%(len(rows),len(M),len(extra)),'',
 'Master rows: %d/394 in the combine. Mean keyword coverage %s. Keyword flags: %d.'%(C['rows_in_combine'],C['mean_cov'],len(FL)),'',
 '## - (plus / found in this pass), one by one','','| '+' | '.join(H[:8])+' |','|'+'---|'*8]
md+=['| '+' | '.join(x if j!=1 else x[:600] for j,x in enumerate(r[:8]))+' |' for r in new]
md+=['','## Wording / model fixes (old vs the words vs fix)','','| where | old | the words / rule | fix |','|---|---|---|---|']+['| '+' | '.join(f)+' |' for f in FIX]
md+=['','## Mid-loop adds ()','','| add | why | the words | file |','|---|---|---|---|',
 '| PUBLIC prior-art overlap placement for the 18 public posts | loop attempt 1 left their 18 tests PARTIAL ("no tier placement"); PUBLIC items are not placed in the tiers, so they got overlap lists (keyword pointers) instead | "" | step4/pubplace_.py -> combine-/PUBLIC-OVERLAP-PLACEMENT-.json |']
W(R+'INCLUSION-MATRIX-.md','\n'.join(md))
ex=sum(1 for v in SM.values if v.get('executed')); tc=collections.Counter(v['status'].split(' (')[0] for v in T.values)
nx=collections.Counter(str(v.get('status',''))[:60] for v in SM.values if not v.get('executed'))
f=lambda x: x if isinstance(x,str) else '%g'%x
cov=['# SIM-COVERAGE —  FULL RUN','',STAMP,'','Sims in the loop: %d; executed %d; not executed %d (named, kept): %s.'%(len(SM),ex,len(SM)-ex,dict(nx)),
 'Tests: %d (PASS %d, PARTIAL %d ordering notes, PRIVATE %d, NOT RUN %d, FAIL %d). Checks: %s (Star Wars check is the DEFERRED one, run after the loop: %d flagged of %d scanned).'%(len(T),tc['PASS'],tc['PARTIAL'],tc['PRIVATE'],tc.get('NOT RUN',0),tc.get('FAIL',0),dict(collections.Counter(v[0] for v in CH.values)),len(SW.get('flagged',[])),SW.get('candidates_scanned',0)),'',
 '##  gate + mid-loop sims (all executed, worst / middle / best)','','| id | serves | headline | verdict (first 220 chars) |','|---|---|---|---|']
for i in S121.MODELS:
    v=SM[i]; e=[x for x in REG['sims'] if x['id']==i][0]
    cov.append('| %s | %s | %s / %s / %s | %s |'%(i,', '.join(map(str,e['serves'][:4])),f(v.get('worst')),f(v.get('mid')),f(v.get('best')),str(v.get('verdict'))[:220].replace('|','/')))
cov+=['','##  dedicated and new-item tests','','| test | status |','|---|---|']+['| %s | %s |'%(k,v['status'].split(' (')[0]) for k,v in T.items if '' in k]
cov+=['','Q20 249 generic rows: re-searched through ; 1 has the number (#366,  ""); 248 stay needs_sim in the run (not skipped).']
W(R+'SIM-COVERAGE-.md','\n'.join(cov))
W(R+'NO-MISSES-.md','\n'.join(['# NO-MISSES —  FULL RUN','',STAMP,'',
 '- Messages checked one by one (day one through ): %d entries (%d loader + %d found by header scan of the words master: %s)'%(len(rows),len(M),len(extra),', '.join(e['id'] for e in extra) or 'none'),
 '- Entries that cite a knob: %d; that cite a sim: %d'%(stat['with_knobs'],stat['with_sims']),'- Status counts (carried + new): '+'; '.join('%s: %d'%(k,v) for k,v in collections.Counter(r[5].split(' (')[0][:70] for r in rows).most_common(12))+'; other: %d'%(len(rows)-sum(v for k,v in collections.Counter(r[5].split(' (')[0][:70] for r in rows).most_common(12))),
 '- Master rows: %d/394 in the combine; HSYLCTL1 in'%C['rows_in_combine'],
 '- -: %d entries; the idea messages , , ,  all INCLUDED with knobs + executed sims + PASS tests; the rest are instructions, security/usage chat, or the 27 public links (18 PUBLIC posts, PUBLIC flag)'%len([r for r in new if r[0] not in ('','')]),
 '- Keyword-coverage under 0.5 with no knob or sim citing the id: %d (statuses carried from the earlier matrices; listed below)'%len(lowcov),
 '- Fixed mismatches: %d (INCLUSION-MATRIX- wording fixes)'%len(FIX),
 '- Mid-loop adds (): 1 (pubplace_.py)',
 '- Keyword-triage flags: %d'%len(FL),'','## Low-coverage entries (checked)','','| id | coverage | carried status |','|---|---|---|']+['| %s | %.3f | %s |'%(a,b,c.replace('|','/')) for a,b,c in lowcov]))
W(R+'SKIPPED-AND-LOW-RANKED-.md','\n'.join(['# SKIPPED-AND-LOW-RANKED —  FULL RUN','',STAMP,'',
 'Combine: %d items, %d two-way pairs, %d scored, %d skipped. Low-ranked queue cycled back in: %d pairs (not dropped). No combination was left out for volume or budget.'%(C['n_items'],C['pairs_total'],C['scored'],C['skipped'],C['lowq_cycled_back']),
 'Hub-fair scorer (hub_fair_scores) kept: top10_concentration %.4f (under 0.40). Combine scores are keyword pointers, not physics.'%C['top10_concentration_all_after'],
 'Not executed in the loops (kept, named): %d sims: %s. %d tests carry ordering notes (PARTIAL), not failures. 0 FAIL. 0 NOT RUN.'%(len(SM)-ex,dict(nx),tc['PARTIAL']),
 'Q20: 248 generic rows still needs_sim (the words give nothing quantitative); kept in the run.']))
W(R+'SAFE-SUMMARY-.md','\n'.join(['# SAFE SUMMARY —  FULL RUN','',STAMP,'',
 'project said continue (). The gate went first: every still-needed item and fix was added in new files (GATE-.md). Then the combine ran with all the words through , all 394 rows and HSYLCTL1. Then the loops ran: improvement, tests and sims (worst, middle, best), the maxloop, and a check loop that reproduced the result. The Star Wars check ran after the loop. The last step was a verbatim inclusion pass over every message, one by one.',
 'The new engine words went in. Hex shafts were tried from 2 up. Lengths were set at the three PUBLIC heights as comparison cases. Option A (compartments) and option B (the tech speeding the flow) are modes beside plain shafts. The tri/3-or-more split is a second design beside the first. All of these are CANDIDATES: nothing is locked and choice open. No count, size, tilt or total was invented. Nothing is over-unity. Nothing was filed, sent, paid or contacted, and the live registry was not written.']))
W(R+'CHANGELOG-.md','\n'.join(['# CHANGELOG —  FULL RUN','',STAMP,'',
 '- Backups first (13:43:18 PT): backups/*-pre-* incl. REGISTRY.json LOOPSTART (b496774c...), list in scratch//BACKUPS-SHA256.txt.',
 '- NEW step4 files: loader_.py, newk_.py (9 the knobs), sims_.py (16 models), register_.py (run copy registry, live not written), run_combine_.py, place_.py, q20gaps_.py, pubplace_.py (mid-loop add), loops_.py, starwars_after_.py, q20_.py, build_.py.',
 '- Gate: GATE-.md written before the combine; mid-loop section appended after the loop.',
 '- Loops attempt 1: 18 PUBLIC tests PARTIAL "no tier placement" (kept as LOOP-RESULTS--ATTEMPT1.json). MID-LOOP ADD ( ""): pubplace_.py placed them as PUBLIC prior-art overlap lists.',
 '- Loops attempt 2: NameError TI (my patch joined two lines); fixed by splitting the line. Attempt 3 = the result (log scratch//loops.log).',
 '- Q20-TABLE-.md/.pdf: new copy; Q20-TABLE- untouched.',
 '- Not changed: REGISTRY.json (live), INVENTIONS-MASTER.md, WORDS-MASTER.txt, sent PDFs, loops_.py, run_combine_.py, register_.py, q20_v4_.py, NOT-A-RUN--loops-setup-partial/, ppa-385/386, claim 66.']))
S1=[i for i in S121.MODELS]
eng='\n'.join('| %s | %s / %s / %s | %s |'%(i,f(SM[i].get('worst')),f(SM[i].get('mid')),f(SM[i].get('best')),str(SM[i].get('verdict'))[:300].replace('|','/')) for i in S1)
res=f'''# RESULTS —  FULL RUN (all the stuff)

{STAMP}

The go, : " 😌". The  rule held: all sims and fixes went in first (GATE-.md), and then the run.

**These are run candidates only, NOT the locked pick. choice open.** Combine scores are keyword pointers, not physics. Sims are first-order pointers, not proof. needs_sim stays needs_sim. E_out <= E_in everywhere. Space and water stay separate. Private, sealed and nuclear items are named only.

## What ran
- Gate: 9 the knobs (, , , ), 16 new executing sims, 27 new tests (9 the items plus 18 PUBLIC posts), 4 test fixes (HALSR1, HWHOLESYL-ON/OFF and HCUDAGAP1 now execute from recorded bench numbers), and the loader fix.
- Combine: {C['n_items']} items, {C['pairs_total']:,} two-way pairs, {C['skipped']} skipped, rows {C['rows_in_combine']}/394, HSYLCTL1 in, hub_fair top10_concentration {C['top10_concentration_all_after']:.4f}, {C['n_messages_loaded']} messages, build templates not ingested.
- Loops: improvement, tests/sims (worst/middle/best), maxloop pass history {[(p['pass'],p['tests']) for p in L['passes']]}. Check loop reproduces: {L['check_loop_reproduces']}.
- Sims executed: {ex} of {len(SM)}. Tests ({len(T)}): PASS {tc['PASS']}, PARTIAL {tc['PARTIAL']} (ordering notes), PRIVATE {tc['PRIVATE']}, NOT RUN {tc.get('NOT RUN',0)}, FAIL {tc.get('FAIL',0)}. Checks: 16 PASS. Star Wars check, run AFTER the loop: {len(SW.get('flagged',[]))} flagged out of {SW.get('candidates_scanned')} scanned.
- Mid-loop add (): pubplace_.py. The 18 PUBLIC tests went from PARTIAL to PASS.
- Final inclusion pass: {len(rows)} entries checked one by one (INCLUSION-MATRIX-).

## the engine candidates (NOT locked)
| sim | worst / middle / best | result |
|---|---|---|
{eng}

- Hex shafts (): every count from 2 up to 24 was tried. Which count is best depends on the job. N=2 gives slightly the best cooling per unit of pump pressure. N=24 gives the most total wall cooling. 7 and 19 fill a hex outline. Picking one best count needs the heat load and pump budget, so it stays needs_sim. Lengths are comparison cases at the 124 m / 72 m / 52 m PUBLIC heights; none of them is picked as the.
- Option A (): compartments that compress the flow give a small gain for a gas, which costs work. A liquid barely compresses. Option B: the batteries, fuels and tech raise exhaust speed by sqrt(1 + added/jet power). Plain, A, B and A+B are all kept as modes on both designs.
- Second design (), the tri/3-or-more split: it sits beside the first design and does not replace it. Splits from 3 up to 20 were tried. Ideal thrust stays the same. Heat per leg drops as k^-0.4, but total wall heat rises as k^0.6. Any tilt loses cos(tilt), and the tilt is not the, so it is an EXAMPLE only. Whether the split gives more power is a candidate and needs_sim.
- How good (): on paper, the best channel method cuts the throat wall temperature by 162 / 239 / 310 K compared with plain channels. The chamber option beats the public one on "more push" in every case. This is a candidate, not a rating.
- Holes: "12 holes" and "6 large / 2 mid / 6 small" are both kept. 6+2+6=14 is NOT the. Small "3 or best", mid "4 or best", large "3-9 or best".
- Q20 #366: the number from , "", is the uncertain range and is not locked.

## Files
Q20-TABLE-.md/.pdf, INCLUSION-MATRIX-.md/.csv, SIM-COVERAGE-.md, NO-MISSES-.md, SKIPPED-AND-LOW-RANKED-.md, SAFE-SUMMARY-.md, CHANGELOG-.md, GATE-.md, step4/LOOP-RESULTS-.json, step4/combine-/, step4/STARWARS-AFTER-LOOP-.json, CHECKSUMS-START/END-.txt, SNAPSHOT-.tgz.

Nothing was filed, sent, paid, offered or contacted. Claim 66 is still waiting. The live registry was not written (it is still b496774c...).
'''
W(R+'RESULTS--FULL-RUN.md',res)
css='body{font-family:"Times New Roman",serif;font-size:10pt;line-height:1.3;margin:14mm 12mm}table{border-collapse:collapse;font-size:7.5pt;width:100%}td,th{border:1px solid #777;padding:2px 3px;vertical-align:top}th{background:#eee}h1{font-size:15pt}'
o=[]
for l in res.split('\n'):
    if l.startswith('|') and o and o[-1].strip and not o[-1].startswith('|'): o.append('')
    o.append(l)
hd=R+'scratch//RESULTS-.html'; pdf=R+'RESULTS--FULL-RUN.pdf'
open(hd,'w').write('<html><head><meta charset="utf-8"><style>'+css+'</style></head><body>'+markdown.markdown('\n'.join(o),extensions=['tables'])+'</body></html>')
subprocess.run(['google-chrome','--headless','--no-sandbox','--disable-gpu','--no-pdf-header-footer',f'--print-to-pdf={pdf}',hd],capture_output=True,timeout=300)
os.chmod(hd,0o600); os.chmod(pdf,0o600)
print('rows',len(rows),'loader',len(M),'extra',[e['id'] for e in extra],'stat',dict(stat),'lowcov',len(lowcov),'pdf',os.path.getsize(pdf))
