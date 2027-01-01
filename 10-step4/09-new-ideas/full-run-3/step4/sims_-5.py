"""/: none / little / many keels and full-length ridges, ships AND boats, all sizes, surface+underwater, as MODES.
Public lifting-line pointer; example sizes are NOT the (provided no keel shape/count/depth/placement). Not locked. E_out<=E_in."""
import json,math,sys,os
sys.path.insert(0,'.')
from kernels_t4030u import W,r,RHO_W
import ships_t4030u as sh
from pathlib import Path
REG=Path('/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY/REGISTRY.json')
L=15.0; S=3*L*L; alpha=math.radians(5)   # example hull length, wetted ~3L^2 (NOT the)
def mode(N,span,chord):
    AR=span/chord; cla=2*math.pi*AR/(AR+2); A=N*span*chord
    return {'N':N,'span_over_L':r(span/L),'chord_over_L':r(chord/L),'AR':r(AR),'lift_area_gain_per_hull_wetted_area_at_5deg':r(cla*alpha*A/S,4),'added_wetted_share':r(2*A/S,4),'lift_per_friction_ratio':r((cla*alpha*A)/(2*A),4) if A else 0}
M={'none':mode(0,0.1*L,0.2*L),'little (N=1, example)':mode(1,0.1*L,0.2*L),'many (N=5, example)':mode(5,0.1*L,0.2*L),'full-length ridge (example 0.02L high, chord = L)':mode(1,0.02*L,L)}
ks=list(M)
w=W(M[ks[0]]['lift_area_gain_per_hull_wetted_area_at_5deg'],M[ks[1]]['lift_area_gain_per_hull_wetted_area_at_5deg'],M[ks[2]]['lift_area_gain_per_hull_wetted_area_at_5deg'],
 'side-force (lift) area gain per hull wetted area at 5 deg leeway, for NONE / LITTLE / MANY keels (CL slope 2 pi AR/(AR+2); example sizes NOT the); full-length ridge in the note',
 'PARTIAL: public lifting-line pointer; the keel shape, count, depth, placement are NOT invented (sketch 5 = the keel attempt, ); more keel adds lift and wetted friction; NONE, little, many, ridge all kept as modes; run decides; roll damping, trim, slamming, grounding and underwater control need_sim',
 note=json.dumps(M),better='label')
sid='sim_q392_keels_ridges_all_modes_'
w={**w,'executed':True,'closure':'first_order_pointer','modes':M,'serves':['#392','#394','HHULL-KEEL1','HSKETCH4010-5','PKEEL1','','','']}
R=json.loads(REG.read_text); R['sims']=[e for e in R['sims'] if e['id']!=sid]
R['sims'].append({'id':sid,'function':'none / little / many keels and full-length ridges as modes for ships and boats (public lifting-line pointer; example sizes NOT the)','serves':w['serves'],'added':'2026-12-02 - pre-run add','needs_sim':True,'kind':'sim','cases':{'worst':w['worst'],'middle':w['mid'],'best':w['best']},'executed':True,'executed_in':'- pre-run add','loop_status':'executed (on-paper first-order, public physics, inputs NOT the; not a maxloop)','loop_verdict':w['verdict'],'unit':w['unit'],'closure':'first_order_pointer'})
REG.write_text(json.dumps(R,indent=1)); os.chmod(REG,0o600)
p=Path('../ALL-SIMS-ADDED-.json'); d=json.loads(p.read_text); d['sims'][sid]={**w,'id':sid}; d['registry_n']=len(R['sims']); d['registry_executed_true']=sum(1 for e in R['sims'] if e.get('executed') is True); d['new_closure_counts']['first_order_pointer']+=1
p.write_text(json.dumps(d,indent=1,default=str))
print(M); print(d['registry_n'],d['registry_executed_true'])
