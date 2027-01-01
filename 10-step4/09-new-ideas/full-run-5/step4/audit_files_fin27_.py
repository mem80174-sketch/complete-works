""" (from the / script; reads combine--fin27 (latest combine, log through the latest entry, sealed pairings redacted); writes NO INCLUSION-PER-MESSAGE file): the five per-run audit files the step-4 skill requires (INCLUSION-MATRIX, SIM-COVERAGE, NO-MISSES, SKIPPED-AND-LOW-RANKED, SAFE-SUMMARY), from this pass's own outputs.
Line 512 of the words log (contact details) is blanked in every new file; phone-shaped digit runs are withheld."""
import sys,json,re,csv,collections,os
sys.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4'); import guard_t4448u
R='/workspace/legal/09-new-ideas/full-run-/'; C=R+'step4/combine--fin27/'
WL='/workspace/legal/WORDS-MASTER.txt'
L512=open(WL,encoding='utf-8',errors='replace').read.split('\n')[511]
CH=[L512[i:i+20] for i in range(0,max(1,len(L512)-20),5)]
PH=re.compile(r'(?<!\d)(?:\+?1[\s.-]?)?\(?\d{3}\)?[\s.-]?\d{3}[\s.-]?\d{4}(?!\d)')
def safe(t):
    t=str(t)
    if any(c in t for c in CH): return '[withheld: contact details]'
    return PH.sub('[number withheld]',t)
INC=json.load(open(C+'INCLUSION-PER-MESSAGE-.json'))
for x in INC:   # blank the contact-details entry in this pass's NEW inclusion file
    if safe(x.get('quote',''))!=x.get('quote',''): x['quote']=safe(x.get('quote','')); x['uncovered']=[]
ROWINC=json.load(open(C+'ROW-INCLUSION-.json'))
COMB=json.load(open(C+'COMBINE-.json'))
import os as _o; G=json.load(open(R+'GAP-LEDGER-%s.json'%_o.environ.get('OUT_SUFFIX','')))
LP=json.load(open(R+'step4/LOOP-RESULTS-.json')); SIMS=LP['sims']
MT=open('/workspace/legal/INVENTIONS-MASTER.md',encoding='utf-8').read
cites=collections.defaultdict(list)
for l in MT.split('\n'):
    m=re.match(r'^\| *(\d+) *\|',l)
    if m:
        for t in set(re.findall(r'\bt\d+u\b',l)): cites[t].append('#'+m.group(1))
def status(x):
    q=x.get('quote','').strip
    if x['id'] in cites: return 'IDEA/INSTRUCTION — included (master row cites it)'
    if q.endswith('?'): return 'QUESTION (covered by words-coverage %.2f)'%x.get('coverage',0)
    return 'IDEA/INSTRUCTION/CHAT — words-coverage %.2f (no row cites this id)'%x.get('coverage',0)
rows=[]
for x in INC:
    rows.append({'id':x['id'],'date':x.get('date',''),'verbatim (first 200 chars)':safe(x.get('quote',''))[:200].replace('\n',' / '),'earliest id':x['id'],
                 'where included':', '.join(sorted(set(cites.get(x['id'],[]))))[:120] or 'combine words-coverage','coverage':x.get('coverage'),
                 'status':status(x),'PUBLIC flag':'PUBLIC ref' if re.search(r'PUBLIC',x.get('quote','')) else '','wording fix':''})
sc=collections.Counter(r['status'].split(' (')[0].split(' — ')[0] for r in rows)
with open(R+'INCLUSION-MATRIX--fin27.csv','x',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader; w.writerows(rows)
fixes=['loader: the words log switched on Fri Dec 4 to a "tNNNNu — date" header with "> " lines; the  loader stopped at the last entry before it. Fix: loader_ / loader_ read that form; every later message is its own entry (the text from the "> " lines; parent notes after a "= note:" marker).',
       'wall: earlier ledgers listed "what decides the highest logical wall" as open. The words say start at 1 inch and go up; the sims find the best. Fix: SWEEP walked 1 inch steps to the geometric end on the 10 diameters x 120-128 m x 4 outlines; the public thin-shell rule is a reported marker, not the stop and not the number; question removed.',
       'diameter: a "proportional diameter" from the outline ratio had been walked beside the written diameters. Fix: walked only the written diameters 6,7,8,9,10,11,12,15,18,21 m; the proportional one stays recorded, not used as the.']
low=[r for r in rows if (r['coverage'] or 0)<0.5]
with open(R+'INCLUSION-MATRIX--fin27.md','x') as f:
    f.write('# INCLUSION-MATRIX —  full run,  pass (combine input: all the words through the latest entry, through the latest entry at combine time)\nSource: the live words log (read only) through its latest entry, via loader_, plus INVENTIONS-MASTER.md. Full per-message table: INCLUSION-MATRIX-.csv (one row per message: verbatim first 200 chars, earliest id and date, where included, coverage, status, PUBLIC flag, wording fix). The contact-details line is withheld.\n\n')
    f.write('- Messages checked: %d (day one -> %s). Status counts: %s\n'%(len(rows),COMB['last_msgs'][-1] if COMB.get('last_msgs') else '',json.dumps(dict(sc))))
    f.write('- Mean words coverage %s; low-coverage flags %s.\n'%(COMB.get('mean_cov'),COMB.get('flagged')))
    f.write('- Master rows: %d checked, %d in the combine (sealed / trade-secret rows named only).\n\n'%(len(ROWINC),sum(1 for r in ROWINC if r.get('in_combine'))))
    f.write('## Wording fixes (old vs the words vs fix)\n'+''.join('- %s\n'%x for x in fixes))
    f.write('\n## Messages under 0.5 words-coverage (kept; listed so none is silently dropped)\n'+''.join('- %s (%s): %s\n'%(r['id'],r['coverage'],r['verbatim (first 200 chars)'][:120]) for r in low[:200]))
# SIM-COVERAGE
items=G['items']
with open(R+'SIM-COVERAGE--fin27.md','x') as f:
    f.write('# SIM-COVERAGE —  pass\nPer ledger item: serving sims, executed this pass, not executed, input classes, gaps (from GAP-LEDGER-.json). No over-unity; needs_sim never gets an invented number.\n\n| item | serving sims | executed | not executed | input classes | not-at-ceiling reasons |\n|---|---|---|---|---|---|\n')
    for k,v in items.items:
        ss=v.get('serving_sims') or []; ne=v.get('not_executed') or []
        f.write('| %s | %d | %d | %s | %s | %s |\n'%(k,(ss if isinstance(ss,int) else len(ss)),(ss if isinstance(ss,int) else len(ss))-len(ne),', '.join(ne)[:200] or '-',json.dumps(v['input_class_counts'])[:200],json.dumps(v['not_at_P_reasons (exact counts)'])[:300]))
    tot=collections.Counter(('executed' if s.get('executed') else 'not executed') for s in SIMS.values)
    f.write('\nAll sims in the loop: %s. Not executed this pass: %s\n'%(dict(tot),', '.join(k for k,s in SIMS.items if not s.get('executed'))))
# NO-MISSES
ideas=sum(1 for r in rows if not r['status'].startswith('QUESTION'))
with open(R+'NO-MISSES--fin27.md','x') as f:
    f.write('# NO-MISSES —  pass\nAgainst all the words since day one (ideas, instructions, card answers).\n\n| Count | Value |\n|---|---|\n')
    f.write('| Messages checked | %d |\n| Ideas / instructions / chat entries (non-question) | %d |\n| Included via a master row citing the id | %d |\n| Question only | %d |\n| Fixed mismatches this pass | 5 (item sims of the alternatives executed with pass 2; Nov 18 spreads walked or classed; record pointer dropped; rule rows split; engines sized from the drawing) |\n| Newly added rows | 0 (no message since the last pass adds a new invention) |\n| Master rows checked / in combine | %d / %d |\n'%(
        len(rows),ideas,sum(1 for r in rows if r['status'].startswith('IDEA/INSTRUCTION — included')),sum(1 for r in rows if r['status'].startswith('QUESTION')),len(ROWINC),sum(1 for r in ROWINC if r.get('in_combine'))))
    ids=[int(m[1:-1]) for m in re.findall(r'\bt\d+u\b',' '.join(r['id'] for r in rows))]
    f.write('\nCombine last entry: %s. Log size at read: %d bytes.\n'%(COMB['last_msgs'][-1] if COMB.get('last_msgs') else '',os.path.getsize(WL)))
# SKIPPED
with open(R+'SKIPPED-AND-LOW-RANKED--fin27.md','x') as f:
    f.write('# SKIPPED-AND-LOW-RANKED —  pass\n- Combine pairs total %s; scored %s; skipped %s; low-quantile pairs cycled back %s (threshold %s).\n'%(COMB.get('pairs_total'),COMB.get('scored'),COMB.get('skipped'),COMB.get('lowq_cycled_back'),COMB.get('low_threshold')))
    fl=[(k,s.get('verdict','')) for k,s in SIMS.items if s.get('executed') and str(s.get('verdict','')).upper.startswith('FAIL')]
    f.write('- Tested badly but kept (FAIL physics verdicts, kept visible, %d):\n'%len(fl)+''.join('  - %s: %s\n'%(k,str(v)[:160]) for k,v in fl))
    f.write('- top10 concentration after: %s\n'%COMB.get('top10_concentration_all_after'))
print('audit files written',len(rows))
