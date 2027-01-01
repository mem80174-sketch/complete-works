""": run the Crystal hyperlink item model (+ linked crystal monitor item), then pass 2 (fresh re-run of every section; joins re-run at the exact crossovers
x_L = 0.5 +- 1e-6 and at h/w = 1/(2 x_L) +- 1e-6, and at every walk end). Writes CRYSTAL-HYPERLINK-.json (O_EXCL, 600)."""
import json, os, sys, importlib, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ch_model_t4460u as M
def run_all:
    R={}
    R['units_per_space']=M.ups_all; R['shapes']=M.shape_screen
    R['joins']={vn:M.join_all(vn) for vn in M.VERS}
    R['scale']={vn:M.scale(vn) for vn in M.VERS}
    R['couplers']=M.couplers; R['gel']=M.gel; R['materials']=M.materials
    R['giant_vs_stack']={vn:M.giant(vn) for vn in M.VERS}
    R['combos_xL_0.25']=M.combos(xL=0.25); R['combos_xL_0.75']=M.combos(xL=0.75)
    R['pc_fit']=M.pc_fit; R['crystal_monitor_item']=M.monitor; R['parts']=M.parts
    return R
def Pfields(R):
    P={}
    P['ups']=R['units_per_space']['P_distinct_over_walk']
    P['shapes']=[R['shapes'][k] for k in ('P_single','P_for_top_under_stacks','P_for_side_joins')]
    P['joins']={vn:{h:(x['front_at_xL_0_25'],x['front_at_xL_0_75'],x['P_link_changes_over_xL']) for h,x in j['by_hw'].items} for vn,j in R['joins'].items}
    P['couplers']={m:x['P'] for m,x in R['couplers']['ranking'].items}
    P['gel']={k:v for k,v in R['gel'].items if k.startswith('P_')}
    P['materials']={k:v['kept_top_set'] for k,v in R['materials'].items}
    P['combos']={xl:{k:(v['n_front'],v['best_per_metric']) for k,v in R[xl]['results'].items} for xl in ('combos_xL_0.25','combos_xL_0.75')}
    return P
if __name__=='__main__':
    R1=run_all; P1=Pfields(R1)
    importlib.reload(M); R2=run_all; P2=Pfields(R2)
    same=json.dumps(P1,sort_keys=True,default=str)==json.dumps(P2,sort_keys=True,default=str)
    # crossover re-runs
    cx=[]
    for xL in (0.5-1e-6,0.5,0.5+1e-6):
        rows=[M.join_metrics(o,p,b,xL,1.0,'4P single crystal package (improved P)') for o in M.ORI for p in M.PLC for b in M.BRG]
        Pl=M.P_of({r['name']:{'x':r['logic_link_mm']} for r in rows},'x',-1); cx.append(dict(x_L=xL,P_link=Pl))
    for xL in (0.25,0.75):
        hstar=1/(2*xL)
        for hw in (hstar*(1-1e-6),hstar,hstar*(1+1e-6)):
            rows=[M.join_metrics(o,p,b,xL,hw,'4P single crystal package (improved P)') for o in M.ORI for p in M.PLC for b in M.BRG]
            cx.append(dict(x_L=xL,h_over_w=hw,P_link=M.P_of({r['name']:{'x':r['logic_link_mm']} for r in rows},'x',-1)))
    R1['pass2']=dict(result='unchanged' if same else 'moved', what='every section re-run fresh; P sets compared', crossover_reruns=cx,
        walk_ends='h/w walk 1/64..64 from the "cube layout" start, magnet walk 1..1024 x "slightly", gel 10..10240 cm3, giant to 600 mm: re-run inside the fresh run')
    s=json.dumps(R1,indent=0,default=str)
    fd=os.open('CRYSTAL-HYPERLINK-.json',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd,s.encode); os.close(fd)
    print('written',len(s),'pass2',R1['pass2']['result'])
    for c in cx: print(c)
