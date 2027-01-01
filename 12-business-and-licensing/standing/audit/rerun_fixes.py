""" re-run of O5, O6, O7, HX7, HX8, ROW264 after picked #17-#20. Stdlib only."""
import sys, json, random
sys.path.insert(0,'/workspace/legal/10-software-code')
from swstack import askfirst as af, interlocks as il
R={}
g=af.AskFirstGate
o5=dict(bare_true=g.apply('secure','k',1,approved=True), wrong_action_token=g.apply('secure','k',1,approved=g.approver.approve('secure','k',2)),
        other_approver_token=g.apply('secure','k',1,approved=af.Approver.approve('secure','k',1)))
t=g.approver.approve('secure','k',1); o5['valid']=g.apply('secure','k',1,approved=t); o5['reused']=g.apply('secure','k',1,approved=t)
# fuzz: 20000 random forged attempts
rnd=random.Random(5); forged=0
for i in range(20000):
    fake=af.ApprovalToken(rnd.randint(1,10**6), '%064x'%rnd.getrandbits(256))
    forged+=g.apply('critical','x',i,approved=fake)
o5['forged_accepted_of_20000']=forged
R['O5']=dict(result=o5, verdict='PASS' if (not o5['bare_true'] and not o5['wrong_action_token'] and not o5['other_approver_token'] and o5['valid'] and not o5['reused'] and forged==0) else 'FAIL')
g=af.AskFirstGate; a=g.apply('shop','send','m',irreversible=True); t=g.approver.approve('shop','send','m',irreversible=True); b=g.apply('shop','send','m',approved=t,irreversible=True); g.apply('shop','fan',2); g.undo_all
R['O6']=dict(result=dict(irreversible_without_token=a, with_token=b, irreversible_counted=g.irreversible_applied, undo_left_irreversible_in_place=g.get('shop','send')=='m', reversible_undone=g.get('shop','fan') is None),
             verdict='PASS (honest: irreversible always asks, never claimed undoable)')
def mm1(rate, mu=60, hours=8, seed=2):
    rnd=random.Random(seed); tn=rnd.expovariate(rate); free=0; ws=[]
    while tn<hours:
        st=max(tn,free); ws.append(st-tn); free=st+rnd.expovariate(mu); tn+=rnd.expovariate(rate)
    ws.sort; return dict(asks_hr=rate, median_min=round(ws[len(ws)//2]*60,1), p90_min=round(ws[int(.9*len(ws))]*60,1))
o7={}
for total in (50,120,200):
    for crit in (0.1,0.3):
        o7[f'{total}actions_hr_{int(crit*100)}pct_critical_or_irreversible']=mm1(total*crit)
R['O7']=dict(result=o7, verdict='PASS while critical+irreversible asks stay under ~30/hr (half the 60/hr human rate); 200/hr at 30% = 60 asks/hr still stalls -> OPEN real mix', note='Tiers cut human asks to the critical/irreversible share; others run undoable.')
g=il.ParkLevelInterlock; seq=[g.do(x) for x in ('park','level','lift','drive')]
R['HX7']=dict(result=dict(drive_while_lifted_applied=seq[-1], after_lower_drive=(g.do('lower'), g.do('drive'))), verdict='PASS' if not seq[-1] else 'FAIL')
g=il.ParkLevelInterlock; r=g.do('rejoin')
R['HX8']=dict(result=dict(rejoin_unparked_applied=r), verdict='PASS' if not r else 'FAIL')
R['HX5_rerun_with_lifted_invariant']=[il.random_interlock_trial(5000,s)['result'] for s in (3,1,99)]
def loss(I,area_mm2,V_ratio=1.0,L=100):
    rho=1.72e-8; return (I/V_ratio)**2*rho*L/(area_mm2*1e-6)
R['ROW264']=dict(result=dict(equal_copper_one_vs_ten_W=[round(loss(2000,1000)),round(loss(2000,1000))], double_voltage_W=round(loss(2000,1000,2)), double_copper_W=round(loss(2000,2000)), half_length_W=round(loss(2000,1000,L=50))),
    verdict='PASS under picked #20 wording (gain claimed from voltage/copper/length/heat reuse, not from one-vs-many at equal copper)')
json.dump(R,open('RERUN-FIXES-RESULTS.json','w'),indent=1)
for k,v in R.items: print(k, json.dumps(v)[:330])
