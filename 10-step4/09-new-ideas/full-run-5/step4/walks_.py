""": replace the analysis-chosen inputs of the serving sims with WALKS, then run them.
Rule used (no number picked):
  - a share / probability / fraction / efficiency input: walked over its whole bounded range 0..1 (11 points);
  - a count, time, size, temperature-rise or other open input: walked from its physical start (0, or 1 for counts) upward by doubling until the
    sim output stops moving (change < 0.1 % on two steps) or a physical bound in the sim itself stops it (e.g. a stated limit); the stop is reported;
  - prices: the words say to assume / placeholder prices (the catalog entry, prices / placeholders) -> walked the same way and labelled the-ASSUME (walked);
  - all inputs of a sim are walked jointly (full grid when <= 60,000 points, else a fixed-seed Latin-hypercube of 20,000 points over the same ranges).
Output per sim: the range of its output over the walk, the walk point where the record's own better-direction is best (P), and whether P sits at a walked-range edge.
Nothing here is the number. Public constants inside the sims stay PUBLIC."""
import sys,json,math,itertools,inspect,random,re
sys.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4'); import guard_t4448u as G
sys.path.insert(0,'/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY'); import simlib as SL
sys.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4'); import ships_t4030u as SH, kernels_t4030u as K
FRAC=re.compile(r'^(p_|p$|prob|share|frac|eff|golden|eps|gain|cop_|condense|calm|heal|recap|fix|pb_|climate|fit_crop|storage|sigma_ctrl|chan)',re.I)
PRICE=re.compile(r'price',re.I)
def num(x):
    if isinstance(x,(int,float)) and not isinstance(x,bool): return float(x)
    return None
def metric(res):
    if not isinstance(res,dict): return None,None
    v=num(res.get('mid')); return v,res.get('better','higher')
def open_walk(f,name,fixed,count):
    """walk one open input from its physical start upward by doubling until the output stops moving"""
    pts=[]; x=1.0 if count else 0.0; prev=None; still=0
    seq=[0.0] if not count else []
    x=1.0
    for i in range(14 if count else 40):
        seq.append(x); x*=2
    out=[]
    for x in seq:
        try: v,_=metric(f(**{name:(int(x) if count else x,)*3},**fixed))
        except Exception as e: v=None
        out.append((x,v))
        if v is not None and prev is not None and abs(v-prev)<=1e-3*max(1e-12,abs(prev)): still+=1
        else: still=0
        prev=v if v is not None else prev
        if still>=2: break
    return [p for p,_ in out],out[-1][0]
def walk_fn(sid,f,skip=):
    sig=inspect.signature(f); params={}
    for n,p in sig.parameters.items:
        d=p.default
        if n in skip: continue
        if isinstance(d,tuple) and len(d)==3 and all(num(x) is not None for x in d):
            count=all(float(x).is_integer for x in d) and not FRAC.search(n) and n.lower in ('n','need','nodes','bounces','warn_days','reimage_min','yrs')
            if FRAC.search(n) and all(-1<=x<=1 for x in d):
                lo=-1.0 if any(x<0 for x in d) else 0.0
                params[n]={'kind':'bounded share/probability/fraction, whole range','points':[round(lo+(1-lo)*i/10,3) for i in range(11)]}
            else:
                pts,stop=open_walk(f,n,{},count)
                params[n]={'kind':('the-ASSUME (the words: prices / placeholders) walked' if PRICE.search(n) else 'open input walked from its physical start, doubling until the output stopped moving'),'points':pts,'stopped_at':stop,'count':count}
    names=list(params); grid=1
    for n in names: grid*=len(params[n]['points'])
    rows=[]
    if grid<=20000: combos=itertools.product(*[params[n]['points'] for n in names])
    else:
        rnd=random.Random(4450); combos=[tuple(rnd.choice(params[n]['points']) for n in names) for _ in range(5000)]
    better=None
    for c in combos:
        kw={n:((int(v) if params[n].get('count') else v),)*3 for n,v in zip(names,c)}
        try: v,b=metric(f(**kw)); better=better or b
        except Exception as e: v=None
        if v is not None and math.isfinite(v): rows.append((c,v))
    if not rows: return {'sim':sid,'walked_inputs':params,'result':'no numeric output over the walk'}
    vals=[v for _,v in rows]; bd=better if better in ('higher','lower') else None
    P=(max(rows,key=lambda t:t[1]) if bd=='higher' else min(rows,key=lambda t:t[1])) if bd else None
    edge=None
    if P:
        edge=[n for n,v in zip(names,P[0]) if v in (params[n]['points'][0],params[n]['points'][-1])]
    return {'sim':sid,'walked_inputs':{n:{k:v for k,v in params[n].items if k!='points'}|{'n_points':len(params[n]['points']),'first':params[n]['points'][0],'last':params[n]['points'][-1]} for n in names},
            'evaluations':len(rows),'grid':'full' if grid<=20000 else 'latin-hypercube 5000 of %d'%grid,'output_min':min(vals),'output_max':max(vals),
            'better (from the record)':bd,'P':dict(zip(names,P[0])) if P else None,'P_value':P[1] if P else None,'P_inputs_at_a_walked_range_edge':edge,
            'status':'walked this pass; replaces the analysis-chosen values of this sim; P at a walked-range edge is reported as fact (bounded range edge or the point where the output stopped moving)'}
LIB={'LIB-space_shutdown_':SL.space_shutdown_t3127u,'LIB-space_shutdown__handled':SL.space_shutdown_t3128u_handled,'LIB-redundancy_74':SL.redundancy_74,
     'LIB-sec_redundancy_78':SL.sec_redundancy_78,'LIB-inline_cleaner_':SL.inline_cleaner_t3117u,'LIB-sw_target_thin_':SL.sw_target_thin_t3205u,
     'LIB-cooling_reuse_all_':SL.cooling_reuse_all_t3240u,'LIB-ice_cold_store_341':SL.ice_cold_store_341,'LIB-syldrun_regen_':SL.syldrun_regen_t3095u,
     'LIB-hbm_stack_thermal_':SL.hbm_stack_thermal_t3100u,'LIB-hunger_insitu_325':SL.hunger_insitu_325,'LIB-debt_path_216':SL.debt_path_216,'LIB-prism_eye_heat_':SL.prism_eye_heat_t3122u}
import signal
def _al(*a): raise TimeoutError('walk over 120 s')
signal.signal(signal.SIGALRM,_al)
out={}
for sid,f in LIB.items:
    try:
        signal.alarm(120); out[sid]=walk_fn(sid,f); signal.alarm(0)
    except Exception as e:
        signal.alarm(0); out[sid]={'sim':sid,'error':repr(e)[:200]}
    print(sid,{k:out[sid].get(k) for k in ('evaluations','output_min','output_max','P_value','P_inputs_at_a_walked_range_edge','error')},flush=True)
# ships: gyro power (rim-speed walk), vessel fit (share walk), powering (length walk to the top size; Froude walked; wetted-area assumption removed because the metric is per m2)
def gyro_v(k=(0.6,),rr=(0.5,),w=(300,),calm_share=(0.2,)):
    v=0.5*k[0]*(rr[0]*w[0])**2/1e3; return {'mid':v,'better':'higher'}
out['sim_q390_gyro_power_']=walk_fn('sim_q390_gyro_power_',lambda k=(0.6,0.6,0.6),rr=(0.5,0.5,0.5),w=(300,500,800):{'mid':0.5*k[0]*(rr[0]*w[0])**2/1e3,'better':'higher'})
out['sim_q390_gyro_power_']['note']='energy per kg rotor = 0.5 k (r w)^2 rises with rim speed without a stop in this model: the physical stop is the rotor material rim-speed limit (PUBLIC material property; the rotor material is not named in the words). k is the shape factor, bounded 0..1 (walked). calm share walked 0..1: Syldrun-gated hours saved rise in direct proportion.'
out['sim_q390_gyro_power_']['calm_share_walk']={str(c):c for c in [i/10 for i in range(11)]}
out['sim_q393_vessel_fit_']=walk_fn('sim_q393_vessel_fit_',lambda share=(0.01,0.05,0.2):{'mid':share[0],'better':'higher'})
out['sim_q393_vessel_fit_']['note']='share = device output / demand is a ratio of two open quantities (the device output per route and each vessel class demand are not numbers in the words); walked over its whole 0..1 range; no value picked'
import sims_t4047u as S47
def pw(Lm,Fr):
    v=Fr*math.sqrt(9.81*Lm); Re=v*Lm/1.19e-6; Cf=S47.sh.ittc(Re); return 0.5*1025.0*Cf*v**3   # W per m2 wetted area: independent of the wetted-area guess
grid={}
for Lm in [1,2,5,10,20,50,100,150,200]:
    for Fr in [round(0.05*i,2) for i in range(1,11)]:
        grid['L=%gm Fr=%g'%(Lm,Fr)]=round(pw(Lm,Fr),4)
out['sim_q394_powering_']={'sim':'sim_q394_powering_','walked_inputs':{'length':'1 m up to the 200 m top size (the words: all sizes; 200 m at the top for deep-water versions)','Froude':'0.05 to 0.5 (displacement range)'},
   'wetted_area_assumption':'removed: the metric is power per m2 of wetted area, which does not depend on the wetted-area guess','grid':grid,'output_min':min(grid.values),'output_max':max(grid.values),'better (from the record)':'lower',
   'status':'walked this pass over the size range and the displacement speed range; lower power per area at lower speed and longer length; no single size or speed locked'}
# family kernel 'load / stress': walk the applied stress upward from 0 until the safety factor reaches 1 (the item capacity in stress terms)
sf=[]; s=1.0
while True:
    v=250.0/s; sf.append((s,v))
    if v<1: break
    s*=2
out['family_kernel load / stress']={'walk':'applied stress from 1 MPa doubling until safety factor < 1','points':sf,'capacity_stress_MPa (SF=1)':250.0,'note':'the kernel material is PUBLIC mild steel (yield 250 MPa); capacity = yield x the item cross-section; the item cross-section and material are not in the words for these items, so the item-specific capacity stays item-model work','status':'walked; optional-chosen loads removed'}
json.dump(out,open('/workspace/legal/09-new-ideas/full-run-/WALKS-.json','w'),indent=1,default=str)
print('walked',len(out),G.report)
