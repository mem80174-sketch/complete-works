""" check of IMPROVE-LOOP-: does each step-wise P equal the best over ALL of the steps / grid cells for that option (no local stop)?"""
import json,importlib.util,sys,collections
S='/workspace/legal/09-new-ideas/full-run-/'
sys.argv=['x']; spec=importlib.util.spec_from_file_location('imp',S+'step4/improve_.py')
I=json.load(open(S+'IMPROVE-LOOP-.json'))
src=open(S+'step4/improve_.py').read.split('# #386')[0]
ns={}; exec(src.replace("json.dump(","(lambda *a,**k:None)("),ns)
rk=[];
for sim in ('needs_inout_wall_sweep_photo_','needs_inout_wall_sweep_sketch3_'):
    for hk,dk,m,rows in ns['mat_rows'](sim):
        if not rows: continue
        ok=[r for r in rows if r['stand'] and r['in10']]
        gf=max(ok,key=lambda r:r['cap'])['w'] if ok else None
        eo=[r for r in rows if r['in10'] and r['thin']]
        ge=max(eo,key=lambda r:r['hoop'] or 0)['w'] if eo else None
        rk.append((sim,hk,dk,m,gf,ge))
rmis=0; emis=0
G={(sim,hk,dk,m.split(' (')[0]):(gf,ge) for sim,hk,dk,m,gf,ge in rk}   # match by option key (material sets have no fixed order)
for r in I['rocket']:
    gf,ge=G[(r['outline_sim'],r['height'],r['diameter'],r['material'].split(' (')[0])]
    rmis+= r['frame_P_wall_in']!=gf; emis+= r['engine_use_P_wall_in']!=ge
L=json.load(open(S+'step4/LOOP-RESULTS-.json'))['sims']['needs_386_all_media_shapes_grid_']['table']
cells=collections.defaultdict(dict)
for k,v in L.items:
    p=[x.strip for x in k.split('|')]
    if isinstance(v,dict) and len(p)==5: cells[(p[0],p[1],p[2])][(p[3],p[4])]=v['rebuilds_per_turn']*v['width_switch_effect']/v['drag_vs_straight']
lmis=[x for x in I['lanes_386'] if abs(max(cells[(x['planform'],x['fill_time'],x['medium'])].values)-x['P_value (rebuilds x switch / drag)'])>1e-3]
out={'run':' run,  improvement check','rocket_cases':len(rk),'frame_P_not_equal_best_over_all_his_steps':rmis,'engine_use_P_not_equal_best_over_all_his_steps':emis,
     'lanes_cases':len(I['lanes_386']),'lanes_P_below_grid_best':len(lmis),'lanes_examples':lmis[:5]}
json.dump(out,open(S+'IMPROVE-CHECK-.json','w'),indent=1); print({k:v for k,v in out.items if k!='lanes_examples'})
