""": input walk of the specific (non-item) sims that still serve items whose other checks are true. Each number written in the sim code is walked from its recorded value
(doubling / halving until the sim's verdict class has not changed for 10 doublings each way; grid bounds of range() 3 doublings). A verdict class that changes inside the walk is
reported with the crossover; the item cannot keep the all-true mark on a verdict that flips inside the walk of a value the run chose."""
import sys,ast,inspect,textwrap,copy,json,math,re,signal,types
sys.path.insert(0,'/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY'); import simlib as SL
class _TO(Exception): pass
def _al(*a): raise _TO()
signal.signal(signal.SIGALRM,_al)
B='/workspace/legal/09-new-ideas/'
def fsrc(path,name):
    t=ast.parse(open(path).read())
    for n in t.body:
        if isinstance(n,ast.FunctionDef) and n.name==name: return ast.get_source_segment(open(path).read(),n)
TARGETS={'LIB-layered_escape':('SL','layered_escape'),'LIB-rollback_ok':('SL','rollback_ok'),'LIB-adc_bound':('SL','adc_bound'),'LIB-space_shutdown_':('SL','space_shutdown_'),
 'LIB-space_shutdown__handled':('SL','space_shutdown__handled'),'LIB-switchoff_analog_route_322':('SL','switchoff_analog_route_322'),'LIB-spider_drone_link_346':('SL','spider_drone_link_346'),
 'LIB-hunger_insitu_325':('SL','hunger_insitu_325'),'LIB-hunger_steps_215':('SL','hunger_steps_215'),'LIB-inflated_bait_327':('SL','inflated_bait_327'),
 'sim_q387_hearing_':(B+'full-run-/step4/ships_.py','q387'),'sim_q388_feeding_filter_':(B+'full-run-/step4/ships_.py','q388'),
 'sim_q389_anatomy_sweep_':(B+'full-run-/step4/ships_.py','q389'),'sim_q124_rulecheck_applyall_':(B+'full-run-/step4/sims_.py','rc_124')}
def vclass(r):
    s=json.dumps(r,default=str)
    m=re.search(r'"verdict"\s*:\s*"([A-Za-z /]+?)[:( ]',s) or re.search(r'\b(PASS/PARTIAL|PARTIAL/PASS|PASS|PARTIAL|FAIL|PICK|RULE CHECK)\b',s)
    return m.group(1).strip() if m else ('numbers:'+s[:0])
def consts(tree):
    skip=set()
    for n in ast.walk(tree):
        if isinstance(n,ast.BinOp) and isinstance(n.op,ast.Pow): skip.add(id(n.right))
        if isinstance(n,ast.Subscript):
            for c in ast.walk(n.slice): skip.add(id(c))
        if isinstance(n,ast.Call) and getattr(n.func,'id',None)=='round' and len(n.args)>1: skip.add(id(n.args[1]))
    return [n for n in ast.walk(tree) if isinstance(n,ast.Constant) and type(n.value) in (int,float) and n.value not in (0,1,-1) and id(n) not in skip]
def grid(tree):
    g=set()
    for n in ast.walk(tree):
        if isinstance(n,ast.Call) and getattr(n.func,'id',None)=='range':
            for a in n.args:
                for c in ast.walk(a): g.add(id(c))
    return g
out={}
for sid,(where,name) in TARGETS.items():
    if where=='SL': src=textwrap.dedent(inspect.getsource(getattr(SL,name))); g0=dict(SL.__dict__)
    else: src=fsrc(where,name); g0=dict(SL.__dict__); g0.update({'math':math})
    if not src: out[sid]={'note':'function not found'}; continue
    tree=ast.parse(src); fname=tree.body[0].name
    def run(t):
        ns=dict(g0); exec(compile(t,'<a>','exec'),ns); signal.alarm(30); r=ns[fname](); signal.alarm(0); return r
    try: base=run(tree); bv=vclass(base)
    except Exception as e: signal.alarm(0); out[sid]={'note':'base call error '+type(e).__name__}; continue
    rows=[]; G=grid(tree); nums_moved=set()
    for i,c0 in enumerate(consts(tree)):
        isg=id(c0) in G; ch=[]; err=None
        for d in (2.0,0.5):
            same=0; k=0; mult=1.0; last=bv
            while (same<10 and k<40) if not isg else k<3:
                mult*=d; k+=1; t2=copy.deepcopy(tree); c=consts(t2)[i]; v=c.value
                c.value=(max(1,int(round(v*mult))) if isinstance(v,int) and v>0 else v*mult if isinstance(v,float) else int(round(v*mult)))
                try: rr=run(t2); vv=vclass(rr); nums_moved.add(json.dumps({k:rr.get(k) for k in ('worst','mid','best')} if isinstance(rr,dict) else str(rr)[:200],default=str)!=json.dumps({k:base.get(k) for k in ('worst','mid','best')} if isinstance(base,dict) else str(base)[:200],default=str))
                except Exception as e: signal.alarm(0); err=type(e).__name__; break
                if vv!=last: ch.append({'value':c.value,'from':last,'to':vv}); same=0
                else: same+=1
                last=vv
        rows.append({'line':c0.lineno,'recorded_value':c0.value,'kind':'grid bound' if isg else 'value','verdict_changes':ch,'stopped_by':err})
    mv=[r for r in rows if r['verdict_changes']]
    out[sid]={'function':name,'verdict_class_at_recorded_inputs':bv,'inputs_walked':len(rows),'inputs_that_flip_the_verdict':len(mv),'worst_mid_best_moved_in_the_walk':(True in nums_moved),'verdict_follows_the_numbers':not ((True in nums_moved) and not mv),'flips':mv,'all':rows}
json.dump(out,open('/workspace/legal/09-new-ideas/full-run-/SERVING-SIM-INPUT-WALK-.json','w'),indent=1,default=str)
for k,v in out.items(): print(k,v.get('verdict_class_at_recorded_inputs'),v.get('inputs_walked'),v.get('inputs_that_flip_the_verdict'),v.get('verdict_follows_the_numbers'),v.get('note',''))
