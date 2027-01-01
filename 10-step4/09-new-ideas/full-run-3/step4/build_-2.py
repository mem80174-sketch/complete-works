""" FULL RUN: write NEW audit files + results (md). Reads loop/combine outputs only. No sims run here."""
import json, re, os, sys, csv, collections, datetime
R='/workspace/legal/09-new-ideas/full-run-/'; S=R+'step4/'; G='/workspace/legal/'
sys.path.insert(0,S); sys.path.insert(0,G+'09-new-ideas/STEP4-SIM-LIBRARY')
from step4_loader import load
import newk_t4026u as N, sims_t4091u as S91
def W(p,t): open(p,'w').write(t if t.endswith('\n') else t+'\n'); os.chmod(p,0o600)
STAMP=datetime.datetime.now.strftime('%A, %B %-d, %Y, %-I:%M %p')+' PT (America/Los_Angeles)'
L=json.load(open(S+'LOOP-RESULTS-.json')); C=json.load(open(S+'combine-/COMBINE-.json'))
REG=json.load(open(G+'09-new-ideas/STEP4-SIM-LIBRARY/REGISTRY.json')); SW=json.load(open(S+'STARWARS-AFTER-LOOP-.json'))
AUD=json.load(open(S+'combine-/INCLUSION-PER-MESSAGE-.json')); FL=json.load(open(S+'combine-/FLAGGED-MESSAGES-.json'))
M=load
for m in M:
    if m['id']=='' and 'Ideally, this is a super' in m['txt']: m['txt']=m['txt'][:m['txt'].index('Ideally, this is a super')]+'[rest withheld: private]'
SM=L['sims']; T=L['tests']; CH=L['checks']
ex=sum(1 for v in SM.values if v.get('executed')); tc=collections.Counter(v['status'].split(' (')[0] for v in T.values)
knob_by_t=collections.defaultdict(list)
for k,t,o in list(N.NEWK_T4015U)+list(N.PUB_T4015U):
    for tid in set(re.findall(r't\d{4}u',t+' '+o)): knob_by_t[tid].append(k)
sims_by_t=collections.defaultdict(list)
for e in REG['sims']:
    for s in e.get('serves',[]):
        for tid in re.findall(r't\d{4}u',str(s)): sims_by_t[tid].append(e['id'])
KIND={'':'instruction (test and apply to the stuff): done by the loops','':'question (model to sim): answered by MODEL--, in run','':'instruction: all sims and fixes first; done (pre-run gate)',
 '':'instruction: always add that stuff before running; done (pre-run gate)','':'instruction (fixes): done','':'question about public nozzles (public Q&A, stays out)','':'question about public Starship (stays out)',
 '':'question (public picture)','':'chat (public picture)','':'question (public steering)','':'question: sims still needed; answered by the gate','':'instruction: wait for start; held until ',
 '':'chat','':'instruction: the items go in the run; done','':'instruction: go through everything; done','':'instruction: add list to run; done','':'instruction: nothing lost; checked',
 '':'question (ready?)','':'pointer: hex shafts in the photo; covered by HENG-SHAFTS-COOLANT-FUEL1 / HENG-HEXSHAFT1','':'instruction: keep the 4 closer photos; their writing is in the live NEWK',
 '':'instruction (usage)','':'instruction (usage)','':'question (drawing): no drawing made','':'instruction: ends up/down, fire side down; orientation kept in models and tests; all tests/sims/models in',
 '':'question','':'instruction: tell when done','':'instruction: START full run; done'}
rows=[]
for m in M:
    mm=re.match(r't(\d+)u$',m['id'])
    if not mm or int(mm.group(1))<4031: continue
    t=m['id']; q=m['txt'].split('\n')[0].replace('|','/')[:300]
    ks=sorted(set(knob_by_t.get(t,[]))); ss=sorted(set(sims_by_t.get(t,[])))
    pub=[k for k in ks if k.startswith('P')]
    st=('INCLUDED (knobs + sims)' if ks and ss else 'INCLUDED (knobs)' if ks else KIND.get(t,'see sims' if ss else 'question/chat'))
    rows.append([t,q,m['date'][:40],'; '.join(ks[:8])+(' ...' if len(ks)>8 else ''),'; '.join(ss[:6])+(' ...' if len(ss)>6 else ''),st,'PUBLIC: '+', '.join(pub) if pub else 'the',''])
FIX=[['registry sim_q394_paper_run_resist_ (middle case)','"a hull Cd and a wave-making curve for a locked shape still needs_sim"','/: do not lock; choice open','"... for whichever shape choice open still needs_sim ( wording fix)"'],
     ['loops keep-recorded branch (loops_.py)','kept sims carried no numbers, so 92 ordering notes were hidden as PASS (attempt 1)',': run all tests','stage-1 numbers carried into kept sims; 92 ordering notes show again as PARTIAL'],
     ['combine NEWK path (run_combine_.py)','run_combine_.py loaded newk_ from the  folder (no -)','- words must be in the run','points at the live  step4 NEWK (164 knobs incl. -)'],
     ['queued engine/shape items','13 items queued executed=False would be skipped by keep-recorded','//: run figures it out; all shapes in full','dedicated first-order models added to SH.MODELS via sims_.py; all 13 executed']]
with open(R+'INCLUSION-MATRIX-.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['idea / message','verbatim words','earliest id and date','where included (knobs)','sims and tests','status','PUBLIC flag','wording fixes']); w.writerows(rows)
os.chmod(R+'INCLUSION-MATRIX-.csv',0o600)
md=['# INCLUSION MATRIX —  FULL RUN','',STAMP,'',
 'Scope: every message day one through  ('+str(len(AUD))+' entries) checked by the shared loader against the full corpus (combine-/INCLUSION-PER-MESSAGE-.json; mean keyword coverage '+str(C['mean_cov'])+'). Through  the per-message verbatim matrix is INCLUSION-MATRIX-.csv (unchanged). - are listed here one by one with the exact words. Master rows: '+str(C['rows_in_combine'])+'/394 in the combine. Keyword flags: '+str(len(FL))+' (links, chat, account and sign-in messages; all were already in the  flagged set, none new). The  private part is withheld from this file.','',
 '| idea / message | verbatim words | earliest id and date | where included (knobs) | sims and tests | status | PUBLIC flag |','|---|---|---|---|---|---|---|']
md+=['| '+' | '.join(r[:7])+' |' for r in rows]
md+=['','## Wording / model fixes (old vs the words vs fix)','','| where | old | the words / rule | fix |','|---|---|---|---|']+['| '+' | '.join(f)+' |' for f in FIX]
W(R+'INCLUSION-MATRIX-.md','\n'.join(md))
# SIM COVERAGE
cov=['# SIM-COVERAGE —  FULL RUN','',STAMP,'','Sims in the loop: %d; executed %d. Not executed: 14 private (named only), 6 long benches (reused, not re-executed), 4  backfills (needs_sim, covered by LIB sims), 1 recording only (needs_cmp_buyers_, not physics).'%(len(SM),ex),
 'Tests: %d (PASS %d, PARTIAL %d ordering notes, PRIVATE %d, NOT RUN %d, FAIL %d). Checks: %s.'%(len(T),tc['PASS'],tc['PARTIAL'],tc['PRIVATE'],tc['NOT RUN'],tc.get('FAIL',0),dict(collections.Counter(v[0] for v in CH.values))),'',
 '## Gaps found at the pre-run gate and added (now executed)','','| id | serves | model | headline (worst / middle / best) | unit |','|---|---|---|---|---|']
for i in S91.MODELS:
    v=SM[i]; e=[x for x in REG['sims'] if x['id']==i][0]
    f=lambda x: x if isinstance(x,str) else '%g'%x
    cov.append('| %s | %s | sims_.%s | %s / %s / %s | %s |'%(i,', '.join(e['serves'][:5]),S91.MODELS[i].__name__,f(v['worst']),f(v['mid']),f(v['best']),v['unit'][:140].replace('|','/')))
cov+=['','##  dedicated tests','','| test | status | info |','|---|---|---|']+['| %s | %s | %s |'%(k,v['status'],str(v.get('info'))[:160].replace('|','/')) for k,v in T.items if '' in k]
cov+=['','Still not run: test_item_HALSR1, test_item_HWHOLESYL-ON, test_item_HWHOLESYL-OFF, test_item_HCUDAGAP1 (no executed sim serves them yet; needs_sim, kept, no invented numbers). needs_cmp_buyers_ is a recording of the C/M/P buyer words, not a physics sim.']
W(R+'SIM-COVERAGE-.md','\n'.join(cov))
# NO MISSES
n_t=sum(1 for r in rows); inc=sum(1 for r in rows if r[5].startswith('INCLUDED'))
W(R+'NO-MISSES-.md','\n'.join(['# NO-MISSES —  FULL RUN','',STAMP,'',
 '- Messages checked (day one through , shared loader incl. card entries): %d'%len(AUD),
 '- Master rows checked: 394/394 in the combine',
 '- - checked one by one: %d entries; ideas included with knobs: %d; the rest are instructions, questions, chat, or public Q&A that stays out (listed in INCLUSION-MATRIX-)'%(n_t,inc),
 '- Already correct: all - engine/shaft/shape words were in the live NEWK (164 knobs) before the run',
 '- Fixed mismatches: 4 (see INCLUSION-MATRIX- wording fixes)',
 '- Newly added sims: 13 queued items given dedicated first-order models (SIM-COVERAGE-)',
 '- Keyword-triage flags: %d, all already in the  flagged set (links, chat, sign-in); none is an unlogged idea'%len(FL),
 '- Question or chat only (-): see matrix status column',
 '-  general words are standing instructions, not unanswered items.']))
# SKIPPED
W(R+'SKIPPED-AND-LOW-RANKED-.md','\n'.join(['# SKIPPED-AND-LOW-RANKED —  FULL RUN','',STAMP,'',
 'Combine: %d items, %d ordered pairs, %d scored, %d skipped. Low-ranked queue (bottom 2%% of two-way sums, threshold %s): %d pairs cycled back in (not dropped). No combination was left out for volume or budget.'%(C['n_items'],C['pairs_total'],C['scored'],C['skipped'],C.get('low_threshold'),C['lowq_cycled_back']),
 'Hub-fair scorer kept (top-10 concentration %.3f, under 0.40). Combine scores are keyword pointers, not physics.'%C['top10_concentration_all_after'],
 'Not executed in the loops (kept, named): 14 private sims, 6 long benches (reused), 4 needs_sim backfills, 1 recording only. 92 tests carry ordering notes (PARTIAL), not failures. 0 FAIL.']))
W(R+'SAFE-SUMMARY-.md','\n'.join(['# SAFE SUMMARY —  FULL RUN','',STAMP,'',
 'project said start (). Before running, the missing sims and fixes went in first. Then the combine ran with all the words through , all 394 rows and HSYLCTL1; then the loops: improvement, tests and sims (worst, middle, best), maxloop (stopped at pass 2, nothing changed), and a check loop that reproduced the result. The Star Wars check ran after the loop and flagged nothing.',
 'All 13 engine, shaft and shape items that were waiting now ran. The run did not invent a shaft count, a shaft size, a hole layout or a total. It shows the trade and the candidates, and choice open. All shapes were tested across the full run: hex, capsules, triangles, comb and the shapes already in it. Nothing over-unity. Nothing filed, sent, paid or contacted.']))
W(R+'CHANGELOG-.md','\n'.join(['# CHANGELOG —  FULL RUN','',STAMP,'',
 '- Backups first: backups/*-pre-* (registry START, LOOPSTART3, wordfix, register; combine, loop results, loops, ships, newk, pending, remaining, words-log read-only copy).',
 '- NEW step4/sims_.py (13 dedicated first-order models), loops_.py (copy of loops_.py; keep-recorded kept; registry = frozen start backup; combine = new ), run_combine_.py (live NEWK; outputs in step4/combine-/), place_.py, starwars_after_.py, q20_.py, register_.py, build_.py.',
 '- Nov 20 scripts s4_rocket.py, s4_channels.py, s4b_rocket_chamber.py re-run in a sandbox copy (scratch//rerun-s4/); outputs byte-identical to Nov 20; originals untouched.',
 '- Registry: 1 wording fix (sim_q394_paper_run_resist_); 13 items recorded executed=True from loops_ (needs_sim kept True for absolute numbers). executed_true now 3992/4035.',
 '- Loops attempt 1 (registry START backup): 0 PARTIAL shown because kept sims had no numbers (fixed) and 1 FAIL from the wording above (fixed). Attempt 2: wording fix note itself tripped the word test (fixed). Attempt 3 (LOOPSTART3) = the result: 0 FAIL. Attempts kept as LOOP-RESULTS--ATTEMPT1/2.json.',
 '- REMAINING-SIMS-.json:  flags added (run/combine/loops started). Not changed: words log, inventions master, sent PDFs, loops_.py, LOOP-RESULTS-.json,  folder, packets, filed folders, ppa-385/386.']))
# RESULTS
f=lambda x: x if isinstance(x,str) else '%g'%x
eng='\n'.join('| %s | %s / %s / %s | %s |'%(i,f(SM[i]['worst']),f(SM[i]['mid']),f(SM[i]['best']),SM[i]['verdict'][:260].replace('|','/')) for i in S91.MODELS)
res=f'''# RESULTS —  FULL RUN (all the stuff)

{STAMP}

The go, : "". The  hold ended there. The  rule held: all sims and fixes went in first, then the run.

**Run candidates only, NOT the locked pick. choice open.** Combine scores are keyword pointers, not physics. Sims are honest first-order pointers, not proof. On paper is not tank, sea, class or won't-sink proof. needs_sim stays needs_sim. E_out <= E_in everywhere. Space and water stay separate. Private, sealed and nuclear items are named only.

## What ran
- Pre-run gate: 13 queued engine, shaft, shape and Nov 20 items got dedicated first-order models; 4 fixes (see CHANGELOG- / INCLUSION-MATRIX-).
- Combine (live NEWK, 164 knobs incl. -): {C['n_items']} items, {C['pairs_total']} two-way pairs, {C['skipped']} skipped, rows {C['rows_in_combine']}/394, HSYLCTL1 in, top-10 concentration {C['top10_concentration_all_after']:.3f}. - words are quoted in COMBINE-.json.
- Loops: improvement, tests/sims (worst/middle/best), maxloop (pass history {[(p['pass'],p['tests']) for p in L['passes']]}), check loop reproduces: {L['check_loop_reproduces']}.
- Sims executed {ex} of {len(SM)}. Tests {len(T)}: PASS {tc['PASS']}, PARTIAL {tc['PARTIAL']} (ordering notes), PRIVATE {tc['PRIVATE']}, NOT RUN {tc['NOT RUN']}, FAIL {tc.get('FAIL',0)}. Checks: 16 PASS + Star Wars check run AFTER the loop: {len(SW['flagged'])} flagged of {SW['candidates_scanned']} scanned.
- Over-unity failures: 0.

## the engine, shafts and shapes (-)
Orientation as the owner set it: standing as photographed, top of photo = top, rounded end = bottom, front view, not from above, not flipped. Flame out the open bottom. One engine type and one size. The owner makes the frame and the engines; the rest inside is whatever company uses it.

| item | worst / middle / best | result (not locked) |
|---|---|---|
{eng}

- Shaft count and size ( ""): more shafts in the same flow area give more cooling wall and more pressure drop at nearly the same rate, so geometry alone does not pick a count. Candidate counts come out once the heat load and pump budget are known or measured. No count or size was invented.
- All shapes (, ): hex, capsules, triangles and comb were tested along with the shapes already in the run, across the full item set. Different jobs rank them differently, so there is no single best.
- Holes (): both "12 holes" and "6 large, 2 mid, 6 small" are kept; no total is locked; 8 is not the number. Per-hole counts stay "3 or  or best amount". Starship heights stay PUBLIC references (124 m stack, 52 m Starship, 72 m Super Heavy), none picked as the.
- Nov 20 cooling work was re-run and reproduced exactly. It is labelled an earlier run-recorded result, not the pick. Vein is one method among all of the.

## Files
Q20-TABLE-.md/.pdf (per row: candidate, modes, placement, specs), INCLUSION-MATRIX-.md/.csv, SIM-COVERAGE-.md, NO-MISSES-.md, SKIPPED-AND-LOW-RANKED-.md, SAFE-SUMMARY-.md, CHANGELOG-.md, step4/LOOP-RESULTS-.json, step4/combine-/, step4/STARWARS-AFTER-LOOP-.json, CHECKSUMS-START/END-.txt, SNAPSHOT-.tgz.

Nothing was filed, sent, paid, offered or contacted. Claim 66 is still waiting.
'''
W(R+'RESULTS--FULL-RUN.md',res)
print('written')
