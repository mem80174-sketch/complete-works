""": merge the rebuild runs (pass 1 and pass 2) into SERVING-REBUILD-.json. Each of the 305 serving sims ends in:
 route 'b' = rebuilt: its own model code re-run with every number in it (and the module values and same-module helpers it reads) walked from the recorded value to where the
             computed result stopped changing for 10 steps, to the model's physical end (an output leaves its sign domain / a share passes 1 / the model's domain), or to 2^40;
             the computed result is P of every option table in its output and of its worst/mid/best cases, with every crossover; pass 2 re-ran it and the result is unchanged;
 or a 'not done' record with the exact reason. The written verdict text is kept as text only and is not used as a result."""
import json,os,sys,glob,collections
H=os.path.dirname(os.path.abspath(__file__))+'/'; R='/workspace/legal/09-new-ideas/full-run-/'
LIST=json.load(open(H+'SERVING-305-LIST-.json'))
def load(tags):
    out={}
    for t in tags:
        p=H+'REBUILD-RAW-%s.json'%t
        if os.path.exists(p):
            for k,v in json.load(open(p)).items:
                if k in out and 'base_error' not in v and 'base_error' in out[k]: out[k]=v
                elif k not in out: out[k]=v
                elif 'base_error' not in v: out[k]=v
    return out
P1=load(sys.argv[1].split(',')); P2={}
for t in sys.argv[2].split(','):
    if os.path.exists(H+'PASS2-%s.json'%t): P2.update(json.load(open(H+'PASS2-%s.json'%t)))
LOOP=json.load(open(R+'step4/LOOP-RESULTS-.json'))['sims']
def vclass(s):
    s=str(s or '').strip.upper
    for k in ('FAIL','PARTIAL','PASS','PICK'):
        if s.startswith(k): return k
    return 'LABEL/OTHER'
sims={}; cnt=collections.Counter
for sid,items in LIST.items:
    a=P1.get(sid); b=P2.get(sid); rec={'serves_items':items,'written_verdict (text only; not used as a result)':str(LOOP.get(sid,{}).get('verdict') or LOOP.get(sid,{}).get('loop_verdict'))[:300],
       'written_verdict_class':vclass(LOOP.get(sid,{}).get('verdict') or LOOP.get(sid,{}).get('loop_verdict'))}
    why=None
    if a is None: why='not in the pass 1 rebuild output'
    elif 'base_error' in a: why='its model code did not run at its recorded inputs: '+a['base_error']
    else:
        nw=[r for r in a['rows'] if 'not_walked' in r]
        tl=[r['site'] for r in a['rows'] for d,x in r.get('directions',{}).items if x['end'].startswith('model run time limit')]
        if nw: why='%d of its inputs were not walked (%s)'%(len(nw),nw[0]['not_walked'])
        elif tl: why='a walk direction ended at the per-call time limit, not at P-stop or a physical end (%s)'%tl[0]
        elif b is None: why='pass 2 did not run'
        elif b['pass2']!='unchanged': why='pass 2 did not reproduce it: '+'; '.join(b.get('pass2_differences',[]))[:200] if b['pass2']=='moved' else 'pass 2: '+b['pass2']
    if why: rec.update({'route':'not done','why_not_done':why}); cnt['not done']+=1
    else:
        ch=[{'input':r['site'],'recorded_value':r['recorded_value'],'direction':d,'changes':x['changes'][:6]} for r in a['rows'] for d,x in r['directions'].items if x['n_changes']]
        ends=collections.Counter(x['end'].split(' at value')[0].split(' of ')[0] for r in a['rows'] for x in r['directions'].values)
        rec.update({'route':'b','code':a.get('code'),'functions':a.get('functions'),'module_values_walked':a.get('module_values_walked'),
            'inputs_walked':len(a['rows']),'computed_result_at_recorded_inputs':a['sig0'],'P_over_all_walks':a['P_union'],'output_range_over_all_walks (worst/mid/best)':a['slot_range'],
            'inputs_that_change_the_computed_result':len({c['input'] for c in ch}),'crossovers':ch[:40],'walk_ends':dict(ends),'pass2':'unchanged (re-run at the recorded inputs, every crossover and every walk end: %d runs)'%b['pass2_reruns'],
            'computed_result_short':'P over all walks: %s'%json.dumps(a['P_union'])[:240],
            'his_options_in_this_sim':'option tables are the labels in the sim output (the options where the sim lists the; EXAMPLE / PUBLIC / run cases where labelled so); the worst/mid/best table is the run\'s three cases, ranked, not the options',
            'kept_visible':('written %s kept visible (the item stays open on it; no fix invented)'%rec['written_verdict_class']) if rec['written_verdict_class'] in ('PARTIAL','FAIL') else None})
        cnt['b']+=1
    sims[sid]=rec
out={'run':'','rule':__doc__,'counts':dict(cnt),'sims':sims}
p=R+'SERVING-REBUILD-.json'
if os.path.exists(p): p=R+'SERVING-REBUILD--%s.json'%sys.argv[3]
t=json.dumps(out,indent=1,default=str); fd=os.open(p,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd,t.encode); os.close(fd)
print(p,dict(cnt)); print(collections.Counter(v.get('why_not_done','')[:70] for v in sims.values if v['route']!='b'))
