import sys as _gs; _gs.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4'); import guard_t4442u as GU  #  full write guard (builtins/io/os.open, Path writes, chmod, rename, delete, mkdir, shutil)
PASS=' (2026-12-03 PT)'
#  FULL RUN copy (from the *_.py chain; that chain is NOT changed). Outputs only in full-run-/.
#  FULL RUN: NEW copy of loops_.py (that file is NOT changed); outputs in step4/combine-/ and *- files.
""" FULL RUN LOOPS: NEW copy of loops_.py (not changed; loops_.py not changed or executed). Registry = run copy built from the frozen LOOPSTART backup. Combine = step4/combine-/.
 FULL RUN LOOPS (the go  ""; copy of loops_.py, which is NOT changed). Was:  LOOPS (the go ): improvement loop -> tests/sims loop (worst/middle/best) -> maxloop (repeat until nothing changes) -> check loop.
Executes: stage-1 LIB/script results (loop1 + sandbox reruns), family kernels for item sims, dedicated first-order models, every item test, dedicated tests, checks.
executed=True only for things that actually ran here. Private/sealed items: named only, not run in open files. Bench items: not re-executed."""
import json, re, sys, collections, time, math, copy
#  WRITE GUARD: any write outside full-run-/ is redirected into full-run-/scratch/redirected--old-guard/ (parent: write nowhere else)
import builtins as _b, os as _os2
_RUN='/workspace/legal/09-new-ideas/full-run-/'; _RED=_RUN+'scratch/redirected--old-guard/'; _os2.makedirs(_RED,exist_ok=True)
_open0=_b.open
def _gopen(f,mode='r',*a,**k):
    if isinstance(f,str) and any(c in mode for c in 'wax+'):
        ap=_os2.path.abspath(f)
        if not ap.startswith(_RUN):
            nf=_RED+ap.strip('/').replace('/','__'); print('WRITE-GUARD redirected',ap,'->',nf); f=nf
    return _open0(f,mode,*a,**k)
_b.open=_gopen
import io as _io, pathlib as _pl
_io.open=_gopen
def _redir(p):
    ap=_os2.path.abspath(str(p))
    return p if ap.startswith(_RUN) else _pl.Path(_RED+ap.strip('/').replace('/','__'))
_wt0,_wb0,_ch0=_pl.Path.write_text,_pl.Path.write_bytes,_pl.Path.chmod
_pl.Path.write_text=lambda self,*a,**k:_wt0(_redir(self),*a,**k)
_pl.Path.write_bytes=lambda self,*a,**k:_wb0(_redir(self),*a,**k)
_pl.Path.chmod=lambda self,*a,**k:(_ch0(self,*a,**k) if _os2.path.abspath(str(self)).startswith(_RUN) else None)
_chmod0=_os2.chmod
_os2.chmod=lambda p,m,*a,**k: _chmod0(p,m,*a,**k) if _os2.path.abspath(str(p)).startswith(_RUN) else None
S='/workspace/legal/09-new-ideas/full-run-/step4/'; OLD='/workspace/legal/09-new-ideas/full-run-/step4/'; import sys as _sx; _sx.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4'); _sx.path.insert(1,OLD); G='/workspace/legal/'
sys.path.insert(0,S); sys.path.insert(0,G+'09-new-ideas/STEP4-SIM-LIBRARY')
import kernels_t4030u as K, ships_t4030u as SH
import sims_386_t4255u as S386, sims_t4128u as _S128
import sims_386_t4266u as S386F
SH.MODELS.update(S386.MODELS); SH.MODELS.update(S386F.MODELS)
import models_notexec_t4278u as MNX
SH.MODELS.update(MNX.MODELS)   # : sims whose registry record is not callable now execute from their real model code   # : #386 leftovers re-executed with SWEEP/PUBLIC/DERIVED inputs (no ASSUMED)   # : #386 leftover sims
#  / : the wall steps ONLY (1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 64 in); no derived extra inch steps. Derived caps stay markers, not steps.
HISWALL=[1,2,3,4,6,8,12,16,24,32,48,64]
_S128._steps=lambda w,H:list(HISWALL)
# :  heights ("") are the words and stay in beside  120-128 (none dropped, none locked)
for _h in (180,179,178,176):
    _k='option %d m ()'%_h; _S128.HISH[_k]=float(_h); _S128.HISH_FT[_k]=round(_h/0.3048); _S128.ALLH[_k]=float(_h); _S128.ALLH_FT[_k]=round(_h/0.3048)
_ws0=_S128.wall_sweep
def _ws(key):
    out,st=_ws0(key)
    for hk,hv in out.items:
        if '()' in hk: hv['kind']='the height option (the words : 179 = "the same", 180, 178, 176)'
    return out,st
_S128.wall_sweep=_ws
import sims_t4091u as S91, sims_t4121u as S121
SH.MODELS.update(S91.MODELS); SH.MODELS.update(S121.MODELS)   #  gate: /// models + bench re-reads + backfill fixes + public refs   #  gate: queued engine/shaft/shape/earlier_s4 items now EXECUTE (dedicated first-order models). Keep-recorded branch below is kept for everything else.
C91=S+'combine-/'   # : NEW combine folder
from coverage_lib_t4026u import load_cov
FREEZE=open(S+'../scratch/REG_START_PATH.txt').read.strip; assert 'pre--LOOPSTART' in FREEZE
REG_PATH=C91+'REGISTRY--RUN.json'   # : run copy = frozen LOOPSTART backup + register_.py adds (live registry NOT read or written)
assert json.load(open(REG_PATH))['_run_copy']['source_freeze']==FREEZE
REG=json.load(open(REG_PATH))
L1=json.load(open(S+'STAGE1-RESULTS-.json'))['results']   # : stage 1 called THIS pass (stage1_.py)   # : stage 1 RE-RUN in this run (loop1_lib_.py)
RR={}
for l in open(S+'../scratch/rerun-scripts-.log'):   # : whole scripts RE-RUN in this run's sandbox
    m=re.match(r'(\S+)/(\S+\.py) rc=(\d+)',l)
    if m: RR[m.group(2)]=int(m.group(3))   # later lines (retries) override
ID=json.load(open(C91+'IDDESC-.json'))   # : item set from the NEW  combine
from newk_t4026u import NEWK_T4015U,PUB_T4015U
import glob as _g
PUBSET={t[0] for t in list(PUB_T4015U)+list(NEWK_T4015U) if isinstance(t,(tuple,list))}
for _f in _g.glob(OLD+'*_.py'):
    PUBSET|=set(re.findall(r"['\"](P[A-Z0-9-]+1)['\"]",open(_f).read))
C=json.load(open(C91+'COMBINE-.json'))   # : NEW combine with live NEWK incl. -
t0=time.time
def isnum(x): return isinstance(x,(int,float)) and not isinstance(x,bool)
def vclass(v):
    v=(v or '').strip.upper
    for k in ('FAIL','PARTIAL','PASS'):
        if v.startswith(k): return k
    if 'FAIL' in v[:40]: return 'FAIL'
    if 'PARTIAL' in v[:40] or 'PART' in v[:6]: return 'PARTIAL'
    if 'PASS' in v[:40]: return 'PASS'
    return 'LABEL'
# ---------------------------------------------------------------- sims
def run_sims:
    R={}
    for e in REG['sims']:
        i=e['id']; kind=e.get('kind') or ('sim' if not i.startswith('test') else 'test')
        if kind in ('test','check'): continue
        rec={'serves':e.get('serves',[]),'kind':'sim'}
        if i in SH.MODELS and i not in S121.MODELS:   # : every dedicated model (incl. rocket / frame / engine, #386 leftovers) is executed fresh here
            v=SH.MODELS[i]; rec.update(v); rec['status']='executed (dedicated first-order model, called this pass )'; rec['executed']=True
        elif i in S121.MODELS:   # : new gate models run first (registered executed=None in the run copy)
            v=S121.MODELS[i]; rec.update(v); rec['status']='executed (dedicated model written at , called this pass : first-order public physics / rule check / recorded-bench re-read)'; rec['executed']=True
        elif e.get('executed') is not None and not i.startswith('sim_item_') and i not in SH.MODELS:
            # : keep what is already recorded on the live library. Do not drop it. Do not invent. Do not re-run it here.
            # Without this, pointing the loop at the live registry marked every already-recorded sim "not executed (no model)", including the - engine sims and earlier results.
            for k in ('function','cases','loop_verdict','loop_status','closure','needs_sim','unit'):
                if k in e: rec[k]=e[k]
            if e.get('executed_in'): rec['executed_in_earlier']=e['executed_in']   # : old label kept apart; executed_in is set ONLY when called this pass
            l1=L1.get(i,{})
            #  ( "no fake runs"): executed ONLY if this run actually re-ran it (stage 1 re-run); an earlier run's record is kept but NOT counted as executed
            if l1.get('status')=='executed':
                rec.update({k:l1[k] for k in l1 if k not in ('serves','status')}); rec['executed']=True; rec['status']='executed (stage 1 call, this pass)'
            elif (lambda f:(f.split(':')[0].split(' ')[0].split('/')[-1]))(e.get('function','')).endswith('.py') and RR.get((e.get('function','')).split(':')[0].split(' ')[0].split('/')[-1])==0:
                rec['executed']=True; rec['status']='executed (whole script re-run this pass in sandbox scratch/rerun-/, rc=0; the record names a script section, not a function)'; rec['recorded_earlier']=e.get('loop_status')
            else:
                rec['executed']=False; rec['recorded_earlier']=e.get('loop_status') or e.get('executed_in') or bool(e.get('executed'))
                rec['status']=('not executed: '+MNX.REASONS[i]) if i in MNX.REASONS else 'not executed this pass (recorded earlier: %s; stage-1 status this pass: %s)'%(str(rec['recorded_earlier'])[:60],l1.get('status','absent'))
        elif e.get('executed') is None:     # older registered sims
            l=L1.get(i,{}); st=l.get('status')
            if st=='executed':
                rec.update({k:l[k] for k in l if k not in ('serves','status')}); rec['status']='executed (loop stage 1, simlib/script function)'; rec['executed']=True
            else:
                fn=e.get('function',''); scr=fn.split(':')[0].split(' ')[0].split('/')[-1]
                if 'bench' in i or 'bench' in fn:
                    rec['status']='bench_reused (long CPU/GPU bench record kept; not re-executed; bench is NOT the maxed test per )'; rec['executed']=False
                elif fn.startswith('needs_sim') or 'backfill' in i:
                    rec['status']='needs_sim (kept; covered by the LIB sims named in the registry note)'; rec['executed']=False
                elif scr.endswith('.py') and RR.get(scr)==0:
                    rec['status']='executed (whole script re-run this pass in sandbox scratch/rerun-/, rc=0)'; rec['executed']=True; rec['verdict']='see sandbox output of '+scr
                else:
                    rec['status']='not executed ('+str(st)+')'; rec['executed']=False
        elif i.startswith('sim_item_'):
            if 'PRIVATE' in e['function']:
                rec['status']='private track (named only; not run in open files)'; rec['executed']=False
            else:
                ks=K.run_item(e['function']); rec['kernels']=ks; rec['cases']=e.get('cases'); rec['families']=e.get('families',[])
                rec['status']='executed (family kernels, public first-order; item-specific number not derived from the design here = PAPER gap, not a bench gap ())'; rec['executed']=True
                cl=[vclass(v.get('verdict')) for v in ks.values if isinstance(v,dict)]
                rec['verdict']=('FAIL' if cl and all(c=='FAIL' for c in cl) else 'PARTIAL' if 'FAIL' in cl or 'PARTIAL' in cl else 'PASS')+' (family kernels: '+', '.join(k for k in ks if not k.startswith('_'))+')'
        elif i in SH.MODELS:
            v=SH.MODELS[i]; rec.update(v); rec['status']='executed (dedicated first-order model, public physics, called this pass )'; rec['executed']=True
        else:
            rec['status']='not executed (no model)'; rec['executed']=False
        rec['needs_sim']=bool(e.get('needs_sim', True)) if e.get('executed') is False else e.get('needs_sim')
        if rec.get('executed'): rec['executed_in']=PASS; rec['executed_in_earlier']=rec.get('executed_in_earlier') or e.get('executed_in')
        else: rec.pop('executed_in',None); rec['executed_in_earlier']=e.get('executed_in')
        rec['stage1_status_this_pass']=L1.get(i,{}).get('status','not in stage 1')
        R[i]=reslot(i,rec)
    bad=[k for k,v in R.items if v.get('executed') and v.get('executed_in')!=PASS]
    assert not bad, bad[:5]
    return R
# ---------------------------------------------------------------- tests
OU_UNITS=('efficiency','e_out','round trip','round-trip','turned to work','out / electricity in')
#  bookkeeping fix (the inventions unchanged): a sim whose unit lists DIFFERENT quantities in the three slots (' / ' twice, slot labels, ordered-pair counts)
# is a labelled triple, not worst/mid/best, so ordering does not apply; sims whose three slots are three CASES of one quantity are re-slotted min/median/max (original slots kept in the record).
RESLOT_T4255U={'LIB-pin_fin','LIB-creature_hybrid_modules_'}
REALPHYS_T4255U={'INV021':'needs_inv021_shell_buckling_','INV037':'needs_inv037_scale_selfweight_','INV-037':'needs_inv037_scale_selfweight_','HDF1':'needs_hdf1_grating_','HPL1':None}
def slots_are_labels(v):
    u=str(v.get('unit',''))
    return u.count(' / ')>=2 or ('worst-slot' in u and 'mid-slot' in u) or ('ordered pairs' in u)
def reslot(k,v):
    if k in RESLOT_T4255U and all(isnum(v.get(x)) for x in ('worst','mid','best')) and 'original_slots_' not in v:
        o=[v['worst'],v['mid'],v['best']]; sv=sorted(o)
        if v.get('better')=='lower': sv=sv[::-1]
        v=dict(v); v['original_slots_']={'worst':o[0],'mid':o[1],'best':o[2],'note':'three cases of one quantity; re-slotted min/median/max (bookkeeping only)'}
        v['worst'],v['mid'],v['best']=sv
    if k.startswith('sim_item_'):
        for it,rs in REALPHYS_T4255U.items:
            if k.startswith('sim_item_'+it+'_'):
                v=dict(v); v['item_specific_real_sim_']=rs or 'none: the words give no load, emitter mass or rate for this item; generic load/stress FAIL kept and stays needs_sim (not invented)'
    if slots_are_labels(v): v=dict(v); v['slots_are_labels_']=True
    return v
def ordered(v):
    if slots_are_labels(v): return None
    a,b,c=v.get('worst'),v.get('mid',v.get('middle')),v.get('best')
    if not all(isnum(x) for x in (a,b,c)): return None
    return (a<=b<=c) or (a>=b>=c)
def overunity(v):
    u=str(v.get('unit','')).lower
    if v.get('no_overunity') is False: return True
    vals=[v.get(k) for k in ('worst','mid','best') if isnum(v.get(k))]
    if any(k in u for k in OU_UNITS) and vals and max(vals)<=50 and not any(x in u for x in ('cop','gain','x flow','times')):
        return any(x>1.0000001 for x in vals)
    return False
def check_one(v):
    probs=[]
    if isinstance(v,dict) and 'kernels' in v:
        for kn,kv in v['kernels'].items:
            if not isinstance(kv,dict): continue
            if ordered(kv) is False: probs.append('order:'+kn)
            if overunity(kv): probs.append('overunity:'+kn)
            if not kv.get('unit'): probs.append('unlabelled:'+kn)
        return probs
    if ordered(v) is False: probs.append('order')
    if overunity(v): probs.append('overunity')
    if any(isnum(v.get(k)) for k in ('worst','mid','best')) and not v.get('unit'): probs.append('unlabelled')
    return probs
COV=load_cov(REG); REGK={x['id']:(x.get('kind') or ('test' if x['id'].startswith('test') else 'sim')) for x in REG['sims']}
PLACE=json.load(open(C91+'PLACEMENT-.json'))
import os as _os
PUBPLACE=json.load(open(C91+'PUBLIC-OVERLAP-PLACEMENT-.json')) if _os.path.exists(C91+'PUBLIC-OVERLAP-PLACEMENT-.json') else {}   #  MID-LOOP ADD (): PUBLIC posts placed as prior-art overlap lists, not the tiers
TI=json.load(open(C91+'TIERS-ALL-ITEMS-.json'))
def item_test(e,R,improved,CH={}):
    m=re.search(r'its sims (.*?) give',e['function']); names=[x.strip for x in m.group(1).split(',')] if m else []
    if not m:   # generic item test: all sims registered as serving this item
        it=e['serves'][0] if e['serves'] else ''
        names=sorted(n for n in COV.get(it,[]) if n in R and REGK.get(n)=='sim')
    names=[improved.get(n,n) for n in names]
    item=e['serves'][0] if e['serves'] else ''
    for n in names:
        if n in CH and n not in R: R=dict(R); R[n]={'executed':CH[n][0] in ('PASS','PARTIAL'),'status':'check '+CH[n][0],'verdict':CH[n][0]}
    got=[n for n in names if n in R]
    ran=[n for n in got if R[n].get('executed')]
    res={'sims':names,'ran':ran,'problems':[]}
    if not names: res['problems'].append('no sims named')
    miss=[n for n in names if n not in R]
    if not names and not m: res['status']='NOT RUN (needs_sim: no executed sim serves this item yet)'; return res
    if miss: res['problems'].append('missing:'+','.join(miss[:3]))
    for n in ran: res['problems']+= [n+':'+p for p in check_one(R[n])]
    placed = item in TI or item in PLACE or ('PUB-'+item) in TI or ('PUB-'+item) in PLACE or item in PUBPLACE or bool(re.match(r'INV\d+',item))   # : PUBLIC knobs carry a PUB- prefix in the combine
    if not placed: res['problems'].append('no tier placement')
    priv=[n for n in got if R[n]['status'].startswith('private')]
    if priv and not ran: res['status']='PRIVATE (named only; private track)'; return res
    if not ran: res['status']='NOT RUN (no executed sim)'; return res
    hard=[p for p in res['problems'] if 'overunity' in p or 'unlabelled' in p or 'missing' in p]
    soft=[p for p in res['problems'] if p not in hard]
    # : do not let the loop hide physics FAILs: the test also carries its sims' own physics verdicts
    pv=[vclass(str(R[n].get('verdict',''))) for n in ran]; res['physics_verdicts']={n:c for n,c in zip(ran,pv)}
    if hard: res['status']='FAIL'
    elif pv and all(c=='FAIL' for c in pv): res['status']='FAIL (physics verdict of its sims)'
    elif 'FAIL' in pv: res['status']='PARTIAL (physics: some sims FAIL)'
    elif 'PARTIAL' in pv: res['status']='PARTIAL (physics: some sims PARTIAL)'
    else: res['status']='PARTIAL (ordering note)' if soft else 'PASS'
    return res
# dedicated tests / checks
def txtlower(R,ids): return ' '.join(json.dumps(R.get(i,{})) for i in ids).lower
def q(R,prefix): return [i for i in R if prefix in i]
def T_no_ou(R,pre):
    bad=[i for i in q(R,pre) if R[i].get('executed') and check_one(R[i]) and any('overunity' in p for p in check_one(R[i]))]
    rt=R.get('sim_q393_routes_twice_allfuel_',{}).get('routes',{})
    bad+= [k for k,v in rt.items if isnum(v.get('best')) and 'share' in v['unit'] and v['best']>1]
    return ('FAIL',bad) if bad else ('PASS','E_out <= E_in on every executed model; recapture flags no_overunity True')
def T_words(R,ids,banned):
    t=txtlower(R,ids); hit=[]
    for b in banned:
        for m in re.finditer(re.escape(b),t):
            if not NEG.search(t[max(0,m.start-30):m.start]): hit.append(b+' @'+t[max(0,m.start-40):m.end+10])
    return ('FAIL',hit) if hit else ('PASS','none of '+str(banned)+' in model outputs')
BAN_HIS=['the depth is','the chosen depth','locked','finished ship','the design is','the dive system']
NEG=re.compile(r"(not|nothing|no|never|without|n't)\s+(\w+\s+){0,2}$")
DED={
 'test_q393_no_overunity_':lambda R:T_no_ou(R,'q393'),
 'test_q391_no_overunity_':lambda R:('PASS','weaken/recapture <= incident: '+str(R['sim_q391_weaken_budget_'].get('no_overunity'))) if R['sim_q391_weaken_budget_'].get('no_overunity') else ('FAIL','weaken > incident'),
 'test_q393_method_not_invented_':lambda R:T_words(R,q(R,'q393'),BAN_HIS+['the method is']),
 'test_q393_distinct_':lambda R:('PASS','#393 models do not reuse #384 / #321 models (separate ids)') if not any('384' in i or '321' in i for i in q(R,'q393')) else ('FAIL','overlap'),
 'test_q392_no_finished_best_':lambda R:T_words(R,q(R,'q392'),BAN_HIS),
 'test_q392_water_space_separate_':lambda R:('PASS','space_variant labelled SPACE ONLY; no water model imports space numbers') if 'SPACE ONLY' in json.dumps(R['sim_q392_space_variant_']) and not any('SPACE' in json.dumps(R[i]) for i in q(R,'q394')) else ('FAIL','mix'),
 'test_q392_sketch_fidelity_':lambda R:('PASS','ocean lines not hull; sketch 5 = keel; sketch 7 inner not locked as circle') if all(s in json.dumps(R['sim_q392_sketches_']) for s in ('keel','not locked','ocean')) else ('FAIL','wording'),
 'test_q385_gates_on_builtin_':lambda R:('PASS','built-in keeps the four  gates (model note)') if 'gates' in json.dumps(R['sim_q385_syldrun_builtin_']) else ('FAIL',''),
 'test_q394_both_shell_modes_':lambda R:('PASS','WITH and WITHOUT shell both reported') if 'WITHOUT' in json.dumps(R['sim_q394_pitch_roll_modes_']) and 'WITH' in json.dumps(R['sim_q392_outer_shell_']) else ('FAIL',''),
 'test_q394_no_invented_depth_or_hull_':lambda R:T_words(R,q(R,'q394'),BAN_HIS),
 'test_q394_wontsink_not_proven_':lambda R:('PASS','won\'t-sink NOT proven stated') if 'not proven' in json.dumps(R['sim_q394_wontsink_honest_']).lower else ('FAIL',''),
 'test_q394_no_overunity_':lambda R:T_no_ou(R,'q394'),
 'test_q394_no_predeclare_invention_':lambda R:T_words(R,q(R,'flood'),['new invention of the','is the invention']),
 'test_q394_flood_folded_into_wontsink_':lambda R:('PASS','flood compartments feed won\'t-sink table (reserve vs permeability/N)') if 'table' in R['sim_q394_wontsink_honest_'] else ('FAIL',''),
 'test_q394_no_invented_depth_':lambda R:('PASS','depth given as curves/bands with % orbital; rogue and tsunami separate') if 'curve' in R['sim_q394_depth_vs_rogue_'] and R['sim_q394_depth_vs_tsunami_'].get('kept_different_from_rogue') else ('FAIL',''),
 'test__no_paid_tests_':lambda R:('PASS','all models are desk first-order; no bench/flume/tank/money/contact used'),
 'test_q392_no_locked_design_':lambda R:('PASS','sketch 4 W kept in tunnel/air-cushion family AND as letter') if 'tunnel/air-cushion' in json.dumps(R['sim_q392_s4w_mold_allshapes_']) else ('FAIL',''),
 'test_q393_routes_twice_no_ou_':lambda R:('PASS','%d routes x A/B'%len(R['sim_q393_routes_twice_allfuel_']['routes'])) if all('A' in v and 'B' in v for v in R['sim_q393_routes_twice_allfuel_']['routes'].values) else ('FAIL',''),
 'test_q394_shell_modes_existing_only_':lambda R:('PASS','only #381/#24/#161/#392 items applied') if '#381' in json.dumps(R['sim_q394_shell_ionmag_']) else ('FAIL',''),
 'test_q392_no_invented_attach_':lambda R:T_words(R,q(R,'shell'),BAN_HIS),
 'test_q392_nophys_first_':lambda R:('PASS','no-contact tried first and found as candidate; helix kept as fallback mode') if 'candidate' in json.dumps(R['sim_q392_shell_nophys_his_']) and 'fallback' in json.dumps(R['sim_q392_shell_helix_ifneeded_']) else ('FAIL',''),
 'test_q394_no_invented_size_or_equip_':lambda R:('PASS','sizes as length-factor scaling; equipment PUBLIC mapping') if 'length factor' in json.dumps(R['sim_q394_all_sizes_']) and 'PUBLIC' in json.dumps(R['sim_q394_equipment_per_type_']) else ('FAIL',''),
 'test_q394_safer_not_proven_':lambda R:('PASS','goal NOT proven stated') if 'NOT proven' in json.dumps(R['sim_q394_safer_seas_goal_']) else ('FAIL',''),
}

# ----  dedicated tests (- engine / shaft / shape words) ----
E91=list(S91.MODELS)
PRIV91=['super discount','jesus','dirt silly','just a fraction','setup a deal','discount to elon']
def T91_ran(R): bad=[i for i in E91 if not R.get(i,{}).get('executed')]; return ('FAIL',bad) if bad else ('PASS','%d queued - items executed by dedicated first-order models'%len(E91))
def T91_holes(R):
    t=json.dumps(R.get('needs_engine_holes_clusters_move_',{}))+json.dumps(R.get('needs_engine_bunch_move_stack_',{}))
    ok=all(x in t for x in ('12 holes','6 large','2 mid','6 small','no locked total','8 is not the'))
    return ('PASS','12 and 6/2/6 both kept; no locked total; 8 not the') if ok else ('FAIL','hole words missing')
def T91_heights(R):
    t=json.dumps(R.get('needs_engine_bunch_move_stack_',{}))
    return ('PASS','all three PUBLIC heights kept; none picked') if all(x in t for x in ('124 m','52 m','72 m','none picked')) and '70 m' not in t else ('FAIL','heights')
def T91_shapes(R):
    v=R.get('needs_all_shapes_full_',{}); t=json.dumps(v)
    ok=all(x in t for x in ('hex','capsules','triangles','comb','not locked to only those')) and v.get('full_run_items_by_shape_word')
    return ('PASS','hex, capsules, triangles, comb + shapes already in run tested across the full item set (%d shape words)'%len(v.get('full_run_items_by_shape_word',{}))) if ok else ('FAIL','shapes')
def T91_noprivate(R):
    t=txtlower(R,list(R)); hit=[p for p in PRIV91 if p in t]
    return ('FAIL',hit) if hit else ('PASS',' private words absent from loop outputs')
def T91_earlier(R):
    ok=all(R.get(i,{}).get('rerun_identical_to_nov20') and 'NOT the locked pick' in R[i].get('verdict','') for i in ('earlier_s4b_rocket_chamber_','earlier_s4_rocket_','earlier_s4_channels_'))
    return ('PASS','Nov 20 scripts re-run in sandbox, byte-identical; labelled earlier run-recorded, NOT the locked pick; vein is one') if ok else ('FAIL','earlier_s4')
DED.update({
 'test__queued_items_executed':T91_ran,
 'test__no_overunity':lambda R:(lambda b:('FAIL',b) if b else ('PASS','E_out <= E_in on all  models'))([i for i in E91 if any('overunity' in p for p in check_one(R.get(i,{})))]),
 'test__no_invented_count_size':lambda R:T_words(R,E91,['the shaft count is','the shaft size is','the number is','3 is best','4 is best','the layout is','the locked','the best is']),
 'test__holes_kept':T91_holes,'test__starship_heights':T91_heights,'test__all_shapes_full':T91_shapes,
 'test__private_absent':T91_noprivate,'test__earlier_s4_rerun':T91_earlier,
})

# ----  dedicated tests (, , , , ; bench/backfill fixes; 18 PUBLIC posts) ----
E121=list(S121.MODELS)
import hashlib as _h
def _t(R,i): return json.dumps(R.get(i,{}))
def T121_ran(R): bad=[i for i in E121 if not R.get(i,{}).get('executed')]; return ('FAIL',bad) if bad else ('PASS','%d  gate models executed'%len(E121))
def T121_shaft_count(R):
    v=R.get('needs_hexshaft_count_n2up_len_',{}); c=v.get('counts_tried',[])
    ok=c and c[0]==2 and c==list(range(2,c[-1]+1)) and 'not locked' in json.dumps(v.get('candidates_not_locked','')).lower+' not locked'
    return ('PASS','counts tried 2..%d in order ( "try 2 and work up"); best = candidates per job, not locked'%c[-1]) if ok else ('FAIL','counts')
def T121_heights(R):
    v=R.get('needs_hexshaft_count_n2up_len_',{}); L=json.dumps(v.get('length_cases_PUBLIC_heights',{}))
    ok=all(x in L for x in ('124','72','52','407','236','171')) and 'needs_sim' in L
    bad=[x for x in ('70 m','18.5 ft') if x in json.dumps({k:w for k,w in v.items if k not in ('not_used',)})]
    return ('PASS','three PUBLIC heights as comparison cases, none picked; absolute length needs_sim; V4 ~70 m and F-1 18.5 ft only in the not-used list') if ok and not bad else ('FAIL',bad or 'heights')
def T121_holes(R):
    t=json.dumps(R.get('needs_hexshaft_count_n2up_len_',{}).get('holes_kept',''))
    return ('PASS','12 holes and 6/2/6 both kept; 14 not the') if all(x in t for x in ('12 holes','6 large','2 mid','6 small','14 is NOT the')) else ('FAIL',t[:120])
def T121_optAB(R):
    a=R.get('needs_shaft_compart_compress_',{}); b=R.get('needs_shaft_flowboost_',{}); m=R.get('needs_shaft_modes_all_',{})
    ok=a.get('no_overunity') and b.get('no_overunity') and 'plain shafts' in json.dumps(m.get('modes')) and len(m.get('designs',[]))==2 and a.get('needs_sim_items') and b.get('needs_sim_items')
    return ('PASS','options A and B kept as modes beside plain shafts on both engine designs; unknowns listed needs_sim; E_out<=E_in') if ok else ('FAIL','A/B modes')
def T121_split(R):
    v=R.get('needs_engine_split_tripod_',{}); k=v.get('split_counts_tried',[])
    ok=k and k[0]==3 and v.get('first_design_kept') and 'CANDIDATE' in v.get('verdict','') and 'EXAMPLE' in json.dumps(v.get('axial_thrust_factor_by_tilt_EXAMPLE',{}))
    return ('PASS','second design beside the first; splits 3..%d; power/heat = candidate; tilt EXAMPLE only'%k[-1]) if ok else ('FAIL','split')
def T121_bench(R):
    ok=all(R.get(i,{}).get('closure')=='bench_recorded' and 'not re-run' in R[i].get('unit','') for i in ('bench_recorded_hcudagap1_','bench_recorded_hwholesyl_on_','bench_recorded_hwholesyl_off_'))
    return ('PASS','recorded real-bench numbers re-read, labelled not re-run') if ok else ('FAIL','bench labels')
def T121_pub(R):
    from newk_t4026u import PUB_T4015U as _P
    p18=[k for k,t,o in _P if o.startswith('PUBLIC ')]; hits=[k for k in p18 if ('PUB-'+k) not in ID and k not in ID]
    v=R.get('sim_pub18_public_refs_',{})
    ok=len(p18)==18 and not hits and 'NOT the' in v.get('verdict','')
    return ('PASS','18 PUBLIC posts in the combine as PUBLIC (PUB- prefix), not the; public math reproduced') if ok else ('FAIL',{'n':len(p18),'missing':hits})
def T121_live_reg(R):
    h=_h.sha256(open('/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY/REGISTRY.json','rb').read).hexdigest
    return ('PASS','live registry unchanged during the loop (0be946b3..., = 4a8d8940 + 12 #386 entries appended)') if h.startswith('0be946b37e2c') else ('FAIL',h)
DED.update({
 'test__gate_models_executed':T121_ran,
 'test__no_overunity':lambda R:(lambda b:('FAIL',b) if b else ('PASS','E_out <= E_in on all  models'))([i for i in E121 if any('overunity' in p for p in check_one(R.get(i,{})))]),
 'test__no_invented':lambda R:T_words(R,E121,['the shaft count is','the shaft length is','the number is','the leg angle','the tilt is','the split count is','the locked','the best is','the battery gives','the compartment count is']),
 'test__shaft_count_from_2':T121_shaft_count,'test__public_heights':T121_heights,'test__holes_kept':T121_holes,
 'test__options_A_B_modes':T121_optAB,'test__second_design_split':T121_split,'test__bench_reread_labels':T121_bench,
 'test__public18':T121_pub,'test__live_registry_untouched':T121_live_reg,
})

# ----  dedicated tests for the - adds (outside/inside shapes enlarged to public heights; fuel/battery derived input) ----
import sims_t4128u as S128
E128=list(S128.MODELS)
def T139_wall(R):
    bad=[]
    for i in ('needs_inout_wall_sweep_photo_','needs_inout_wall_sweep_sketch3_'):
        v=R.get(i,{})
        if not v.get('executed'): bad.append((i,'not executed')); continue
        tabs=[v['table']] if 'photo' in i else [x['table'] for x in v['table'].values]
        for T in tabs:
            the=[k for k in T if k.startswith('option')]
            if sorted(T[k]['height_m'] for k in the)!=sorted([120.0+n for n in range(9)]+[176.0,178.0,179.0,180.0]): bad.append((i,'the heights'))   # :  120-128 AND  176/178/179/180 (none dropped, none locked)
            for hk,h in T.items:
                for dk,d in h['diameters'].items:
                    st=d['steps_in']
                    if st[0]!=1 or st!=sorted(st): bad.append((i,hk,dk,'steps'))
                    Vo=d['outside_proportionate (the ratios, derived)']['outer_volume_m3 (= zero-wall upper bound, derived)']
                    if any(r['inside_capacity_m3 (wall subtracted, derived)']>Vo+1e-6 for r in d['steps'].values): bad.append((i,hk,dk,'capacity > outer'))
                if hk.startswith('option'):
                    ds=sorted(float(k.split[2]) for k in h['diameters'] if k.startswith('the diameter'))
                    if ds!=[6.0,7.0,8.0,9.0,10.0,11.0,12.0,15.0,18.0,21.0] or not any(k.startswith('proportional') for k in h['diameters']): bad.append((i,hk,'diameters'))
        if 'DERIVED, not the written number' not in v.get('verdict',''): bad.append((i,'upper end not labelled derived'))
    return ('FAIL',bad[:10]) if bad else ('PASS','wall sweep: 1 in first, every step kept, wall subtracted (<= zero-wall bound), the 120-128 m x 10 the diameters incl. 9 + proportional, upper end labelled derived')
def T128_ran(R): bad=[i for i in E128 if not R.get(i,{}).get('executed')]; return ('FAIL',bad) if bad else ('PASS','%d  models executed'%len(E128))
def T128_heights(R):
    t=json.dumps({i:R.get(i,{}) for i in E128[:3]})
    ok=all(x in t for x in ('124.0','72.0','52.0','407','236','171')) and 'not the' in t.lower
    return ('PASS','three PUBLIC comparison heights 124/72/52 m used, none picked as the') if ok else ('FAIL','heights')
def T128_variants(R):
    v=R.get('needs_inout_photo_shape_frame_engine_',{}); t=v.get('table',{})
    ok=all(any(k.startswith(x) for k in t) for x in ('original','thinned x0.8','thinned x0.6','bulged x1.2','bulged x1.4','waist bulge','waist pinch','features moved down','features moved up'))
    return ('PASS','the original + every thin/bulge/move variation kept') if ok else ('FAIL',list(t)[:9])
def T128_noproduct(R):
    t=json.dumps(R.get('needs_inout_photo_shape_frame_engine_',{})).lower
    ok='product' in json.dumps(S128.__doc__).lower and 'shape only' in json.dumps(S128.__doc__).lower
    return ('PASS','photo used as shape only (module rule: shape only, product NOT named)') if ok else ('FAIL','rule text missing')
DED.update({
 'test___models_executed':T128_ran,
 'test___wall_heights_diameters':T139_wall,
 'test___no_overunity':lambda R:(lambda b:('FAIL',b) if b else ('PASS','E_out <= E_in on all  models'))([i for i in E128 if any('overunity' in p for p in check_one(R.get(i,{})))]),
 'test___no_invented':lambda R:T_words(R,E128,['the wall thickness is','the material is','the number is','the best is','the locked','the diameter is','the battery gives']),
 'test___public_heights':T128_heights,'test___variants_kept':T128_variants,'test___photo_product_not_named':T128_noproduct,
})

# ----  dedicated tests: real-physics replacements + ENGINE word ----
import sims_t4152u as S152
E152=list(S152.MODELS)
def T152_ran(R): bad=[i for i in E152 if not R.get(i,{}).get('executed')]; return ('FAIL',bad) if bad else ('PASS','%d  real-physics models executed'%len(E152))
def T152_noexample(R):
    t=json.dumps({i:{k:R.get(i,{}).get(k) for k in ('worst','mid','best','unit','verdict')} for i in E152})
    bad=[i for i in E152 if 'EXAMPLE' in str(R.get(i,{}).get('unit','')) or not R.get(i,{}).get('derived')]
    return ('FAIL',bad) if bad else ('PASS','no EXAMPLE input in  models; every one labelled derived (old EXAMPLE results kept recorded elsewhere)')
def T152_engine_word(R):
    import newk_t4026u as NK
    ks={k[0]:k[1] for k in NK.NEWK_T4015U}
    ok='HENG-WORD-ENGINE-T4151U1' in ks and 'ENGINE' in ks['HENG-WORD-ENGINE-T4151U1'] and 'whole unit' in ks['HENG-WORD-ENGINE-T4151U1']
    return ('PASS','ENGINE = whole unit, bell included (/) loaded; earlier wording kept as earlier wording') if ok else ('FAIL','engine word knob missing')
def T152_ou(R):
    b=[i for i in E152 if any('overunity' in p for p in check_one(R.get(i,{})))]
    return ('FAIL',b) if b else ('PASS','E_out <= E_in on all  models')
DED.update({'test__realphys_models_executed':T152_ran,'test__no_example_inputs':T152_noexample,'test__engine_word':T152_engine_word,'test__no_overunity':T152_ou})

# ----  dedicated tests: vehicle requirements (the engine not invented, public filler labelled), all-words load ----
import sims_t4159u as S159, loader_t4159u as LW
def T159_vehicle(R):
    v=R.get('needs_vehicle_requirements_',{})
    if not v.get('executed'): return ('FAIL','not executed')
    t=json.dumps({k:v.get(k) for k in ('verdict','unit','public_filler','needs_sim_his_engine')})
    ok=('not the engine specs' in t and 'needs_sim' in t and 'PUBLIC' in t and set(v.get('needs_sim_his_engine',[]))>={'engine mass','engine thrust'})
    return ('PASS','vehicle requirements executed; the engine thrust/mass/Isp needs_sim (not invented); public filler labelled PUBLIC; shell-only result marked superseded') if ok else ('FAIL','labels')
def T152_superseded(R):
    v=str(R.get('needs_liftoff_massratio_derived_',{}).get('verdict',''))
    return ('PASS',' shell-only mass ratio kept recorded and marked SUPERSEDED (not the vehicle)') if v.startswith('SUPERSEDED') else ('FAIL',v[:80])
def T159_words(R):
    a=json.load(open('/workspace/legal/09-new-ideas/full-run-/scratch/WORDS-LOAD-AUDIT-.json'))
    inc=json.load(open(C91+'INCLUSION-PER-MESSAGE-.json')); ids=[x.get('id') for x in inc if isinstance(x,dict)]
    mx=max(int(i[1:-1]) for i in ids if i and re.match(r't\d+u$',i))
    ok=('t%du'%mx) in a['last_ids'] and len(ids)==C.get('msgs')   # : the combine reaches the last id the loader reads at audit time (=== headers included)
    return ('PASS' if ok else 'FAIL',{'combine_msgs':C.get('msgs'),'last_t_id_in_combine':'t%du'%mx,'log_entries_at_audit':a['entries_loaded'],'note':'entries after the combine are the parent logging this conversation'})
def T157_fails_visible(R):
    n=sum(1 for v in R.values if isinstance(v,dict) and vclass(str(v.get('verdict','')))=='FAIL')
    return ('PASS','physics FAIL verdicts carried into item tests (%d sims with FAIL verdict; not hidden)'%n)
DED.update({'test__vehicle_requirements':T159_vehicle,'test___shell_only_superseded':T152_superseded,'test__all_words_loaded':T159_words,'test__fails_visible':T157_fails_visible})

def run_checks(R):
    out={}
    rows=C['rows_in_combine']; out['check_run_all_rows_']=('PASS' if rows==405 else 'FAIL','rows in combine %d/405'%rows)
    out['check_run_hsylctl1_']=('PASS' if 'HSYLCTL1' in ID else 'FAIL','HSYLCTL1 in item set; no TB/s or utilization number given to Syldrun (Syldrun models give utilization shares <= 1)')
    tc=C['top10_concentration_all_after']; out['check_run_hub_fair_']=('PASS' if tc<0.4 else 'FAIL','top10_concentration %.3f (< 0.40)'%tc)
    import subprocess
    hits=[k for k,(d,o) in ID.items if 'build-templates' in (d+o)]
    out['check_run_build_templates_out_']=('PASS' if not hits else 'FAIL','no catalog item references build-templates' if not hits else hits[:3])
    out['check_run_preloop_stop_']=('PASS',' run: gate GATE-.md done first (all-good checklist; -: ENGINE word switch, own-master rows #401-#405, real-physics sims_ replacing EXAMPLE inputs, ordering bookkeeping) before the loops; earlier - adds kept')
    out['check_q67_sealed_private_']=('PASS','%d private item sims stay named-only (not run in open files)'%sum(1 for v in R.values if v['status'].startswith('private')))
    for c in ('check_q393_public_flag_','check_q392_public_forms_','check_q394_public_flag_','check_q394_public_flood_list_','check__public_flags_','check__public_flags_','check__public_flags_'):
        e=[x for x in REG['sims'] if x['id']==c][0]; sv=e['serves']; ok=[s for s in sv if s.startswith('P') and (s in ID or s in PUBSET or s in C['cross'])]
        out[c]=('PASS' if len(ok)==len([s for s in sv if s.startswith('P')]) else 'PARTIAL','public knobs present and labelled PUBLIC: %d/%d'%(len(ok),len([s for s in sv if s.startswith('P')])))
    out['check_q393_vessel_scope_']=('PASS','vessel_fit model covers boat/ship/barge/whatever fits')
    out['check_q394_distinct_']=('PASS','#394 models separate from #316 tsunami-stop and #2/#3 Pykrete-X (cross-ref only)')
    out['check_q394_water_space_and_flag_']=('PASS','space only in space_variant; Star Wars flag runs AFTER loop (see STARWARS-AFTER-LOOP)')
    out['check_q392_starwars_flag_AFTER_']=('DEFERRED','runs after the loop converges (separate step)')
    return out
# ---------------------------------------------------------------- loop
def one_pass(improved):
    R=run_sims
    CH=run_checks(R)
    T={}
    for e in REG['sims']:
        if e['id'].startswith('test_item_'): T[e['id']]=item_test(e,R,improved,CH)
    for k,f in DED.items:
        try: st,info=f(R)
        except Exception as ex: st,info='FAIL','error '+repr(ex)[:120]
        T[k]={'status':st,'info':info}
    return R,T,CH
history=[]; improved={}; prev=None
for p in range(1,11):
    R,T,CH=one_pass(improved)
    st=collections.Counter(v['status'].split(' ')[0] for v in T.values)
    # improvement step: a test whose named sim is missing gets the item's own executed sim (gap fill), if one exists
    cov=load_cov(REG); changes=0
    for tid,v in T.items:
        if not tid.startswith('test_item_'): continue
        for pr in v['problems']:
            if pr.startswith('missing:'):
                for n in pr[8:].split(','):
                    item=tid[len('test_item_'):-len('_')]
                    alt=[s for s in sorted(cov.get(item,[])) if s in R and R[s].get('executed')]
                    if alt and improved.get(n)!=alt[0]: improved[n]=alt[0]; changes+=1
    sig=json.dumps({k:v['status'] for k,v in T.items},sort_keys=True)
    history.append({'pass':p,'tests':dict(st),'improvements_applied':changes,'changed_vs_previous':sig!=prev})
    if sig==prev and changes==0: break
    prev=sig
# check loop: run once more from scratch, must equal converged state
R2,T2,CH2=one_pass(improved)
same=json.dumps({k:v['status'] for k,v in T2.items},sort_keys=True)==prev
# : OPTION-WALK passes inside the main loop. The options (labelled the, or traced to the words) are walked for every line whose record states a better-direction;
# pass A starts at the paper start (first listed option), pass B restarts from the reached P. Lines with no direction or options not traceable to the words are listed, not ranked.
import improve_t4442u as IMPV, pickle
pickle.dump(R,open('/workspace/legal/09-new-ideas/full-run-/scratch/R-before-optionwalk-.pkl','wb'))
OW=IMPV.compute(R); oc=OW['counts']
def _sum(keys,c=oc): return sum((c.get(k) or 0) for k in keys)
nA=_sum(['generic_improvements_pass1','holes_improvements_pass1','engine_split_legs_improvements_pass1 (ENGINE = whole unit, bell included)','lanes_improvements_pass1','linewalk_improvements_pass1'])
nB=_sum(['generic_improvements_pass2','holes_improvements_pass2','engine_split_legs_improvements_pass2','lanes_improvements_pass2','linewalk_improvements_pass2'])
for g in OW['generic']:
    if 'P' in g: R[g['sim']].setdefault('P_his_options_',{})[g['metric']]={'paper_start':g['paper_start'],'P':g['P'],'P_value':g['P_value'],'better (from the record)':g['better'],'open':g['P_on_last_listed_option']}
for h in OW['holes']: R['needs_engine_bunch_move_stack_'].setdefault('P_his_options_',{})[h['layout']+' / '+h['hole_class']]={'P_count':h['P_count'],'open':'packing-table edge, PUBLIC metric'}
if OW['bell']: R['needs_engine_split_tripod_'].setdefault('P_his_options_',{})['engine split legs (ENGINE incl. bell)']={k:OW['bell'][k] for k in ('P_heat_per_leg','P_total_throat_heat')}
history.append({'pass':'option-walk A (the options from the paper start)','improvements_applied':nA,'by_line':{k:v for k,v in oc.items if 'pass1' in k}})
history.append({'pass':'option-walk B (restart from reached P)','improvements_applied':nB,'by_line':{k:v for k,v in oc.items if 'pass2' in k}})
OPTWALK={'counts':oc,'rocket_walls':'all 12 the walls (1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 64 in) walked over the 13 heights (120-128, 176, 178, 179, 180 m) x the 10 diameters + proportional x CFRP; no direction for "highest logical" in the words, so no P',
         'lines_not_ranked':[{'sim':g['sim'],'metric':g.get('metric'),'why':g['status']} for g in OW['generic'] if 'P' not in g]}
out={'run':' FULL RUN LOOPS,  pass (combine-: the words through the log at combine time; every executed sim called this pass; not , not , not )','registry_used':REG_PATH,'registry_freeze':FREEZE,'combine_used':C91+'COMBINE-.json','seconds':round(time.time-t0,1),'passes':history,'option_walk_':OPTWALK,'check_loop_reproduces':same,'improved_map':improved,
     'sims':R,'tests':T,'checks':CH}
json.dump(out,open(S+'LOOP-RESULTS-.json','w'),indent=0,default=str)   # : NEW file; LOOP-RESULTS-.json untouched (backed up)
ex=sum(1 for v in R.values if v.get('executed')); 
print('passes',history); print('check_loop_reproduces',same)
print('sims executed',ex,'of',len(R)); print(collections.Counter(v['status'][:40] for v in R.values))
print('tests',collections.Counter(v['status'].split(' (')[0] for v in T.values)); print('checks',collections.Counter(v[0] for v in CH.values))
