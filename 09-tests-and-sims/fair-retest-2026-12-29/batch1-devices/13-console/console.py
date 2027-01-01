import json, math, os, importlib.util, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
spec=importlib.util.spec_from_file_location('old','/workspace/legal/private-concepts/flipped-hex-airflow-sim-2026-12-12/flipped_hex_sim.py')
sys.dont_write_bytecode=True
m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
old=json.load(open('/workspace/legal/private-concepts/flipped-hex-airflow-sim-2026-12-12/flipped_hex_results.json'))
def find(o):
    if isinstance(o,dict):
        if o.get('kind')=='bipyramid' and 'waist_h_mm' in o: yield o
        for v in o.values(): yield from find(v)
    elif isinstance(o,list):
        for v in o: yield from find(v)
w=old['selected']; j=old['design_76mm_best']
hw,al=w['waist_h_mm'],w['flare_deg']
def run(kind,bp,r,P=300.0):
    Q=m.solve_flow(kind,bp,m.H0,r)['Q']
    h,Re,Nu=m.base_nu(Q/m.A_FACE)
    C=m.RC*Q; ntu=h*m.ETA_FIN*m.FIN_AREA/C; eps=1-math.exp(-ntu)
    return dict(Q=Q,dT_air=P/C,dT_junction=P/(C*eps)+P*m.R_DIE_FIN,shell_dP=m.shell_losses(kind,bp,Q)['dP'])
bp=m.profile('bipyramid',hw,al)
r=m.speed_for_dba(bp,30.0)
vol=m.geom('bipyramid',bp,m.H0)['volume_env_L']
# plain box of equal volume: straight walls, no shape loss
a=math.sqrt(vol*1e6/m.H0/(2*math.sqrt(3)))
box=[(0.0,a),(m.H0,a)]
R={'design_waist_mm':hw,'design_flare_deg':al,'fan_speed':r,'volume_L':vol}
R['bipyramid']=run('bipyramid',bp,r)
R['plain_box']=run('cone',box,r)
R['cupola']=run('cupola',m.profile('cupola'),r)
bj=m.profile('bipyramid',j['waist_h_mm'],j['flare_deg'])
R['design_76mm']=dict(waist_mm=j['waist_h_mm'],flare_deg=j['flare_deg'],**run('bipyramid',bj,r))
R['old_reported_with_assumed_gains']=w['thermal_300W']['dT_junction']
R['validation_air_rise']=dict(model=R['plain_box']['dT_air'],analytic=300/(m.RHO*m.CP*R['plain_box']['Q']))
# break-even heat transfer gain needed for 2 K
def gain_needed():
    Q=R['bipyramid']['Q']; h,_,_=m.base_nu(Q/m.A_FACE); C=m.RC*Q
    tgt=R['plain_box']['dT_junction']-2-300*m.R_DIE_FIN
    eps=300/(C*tgt)
    if eps>=1: return None
    return -math.log(1-eps)*C/(h*m.ETA_FIN*m.FIN_AREA)
R['ht_gain_needed_for_2K']=gain_needed()
json.dump(R,open('results.json','w'),indent=1); print(json.dumps(R,indent=1))
