""" IMPROVEMENT LOOP on the options (max-to-ceiling step for the models whose options are the words; : max improve = full combine = step 4).
Rocket frame / engine-use (#395/#397/#398): for EVERY one of the options (outline x height 120-128 x diameter 6..21 + proportional x material) start at the paper
start, wall 1 in ( "start at one inch"), and step up the wall steps (1,2,3,4,6,8,12,16,24,32,48,64) while the step improves the line:
  frame P  = stands full (buckling margin >= 1) AND structure <= 10 % of loaded mass (PUBLIC practice), with the most inside capacity;
  engine-use P = the most hoop-pressure capacity that still stays within the 10 % cap and thin-shell validity.
Each step that improves the line is one applied improvement. The loop repeats from the reached P until a pass applies 0 changes (P would not go further).
#386 lanes: for every medium x planform x fill time in the grid, start at the base (thin, plain), move one width step or one pattern at a time while
rebuilds x width-switch / drag improves; repeat until a pass applies 0 changes. No option is dropped or locked as the only best; engine mass / Isp stay needs_sim."""
import json,time,collections,re
S='/workspace/legal/09-new-ideas/full-run-/'
L=json.load(open(S+'step4/LOOP-RESULTS-.json')); SIMS=L['sims']
HISW=[1,2,3,4,6,8,12,16,24,32,48,64]
def mat_rows(sim):
    t=SIMS[sim].get('table',{})
    for hk,hv in t.items:
        if not isinstance(hv,dict) or 'diameters' not in hv: continue
        for dk,dv in hv['diameters'].items:
            st=dv.get('steps',{})
            mats=set
            for s in st.values: mats|=set(s.get('materials',{}))
            for m in mats:
                rows=[]
                for w in HISW:
                    s=st.get('%d in'%w)
                    if not s or m not in s.get('materials',{}): continue
                    mm=s['materials'][m]
                    bm=[v for k,v in mm.items if k.startswith('buckling_margin')]
                    hp=[v for k,v in mm.items if k.startswith('hoop_pressure')]
                    rows.append({'w':w,'cap':s.get('inside_capacity_m3 (wall subtracted, derived)'),'stand':(bm[0]>=1) if bm else None,'bm':bm[0] if bm else None,
                                 'in10':mm.get('within_flying_10pct_practice'),'thin':s.get('thin_shell_valid (t <= R/10, PUBLIC rule)'),'hoop':hp[0] if hp else None})
                yield hk,dk,m,rows
def better_frame(a,b):   # is b better than a for the frame line
    ok=lambda r: r['stand'] and r['in10']
    if ok(b) and not ok(a): return True
    if ok(b) and ok(a): return b['cap']>a['cap']
    if not ok(a) and not ok(b): return (b['bm'] or 0)>(a['bm'] or 0) and b['in10']   # moving toward standing while still within the cap
    return False
def better_engine(a,b):
    ok=lambda r: r['in10'] and r['thin']
    return ok(b) and (not ok(a) or (b['hoop'] or 0)>(a['hoop'] or 0))
def ascend(rows,start,better):
    i=start; steps=0; path=[rows[i]['w']]
    while i+1<len(rows) and better(rows[i],rows[i+1]): i+=1; steps+=1; path.append(rows[i]['w'])
    return i,steps,path
rocket=[]; hist=[]
for sim in ('needs_inout_wall_sweep_photo_','needs_inout_wall_sweep_sketch3_'):
    if sim not in SIMS: continue
    for hk,dk,m,rows in mat_rows(sim):
        if not rows: continue
        fi,fs,fp=ascend(rows,0,better_frame); fi2,fs2,_=ascend(rows,fi,better_frame)          # pass 2 from reached P
        ei,es,ep=ascend(rows,0,better_engine); ei2,es2,_=ascend(rows,ei,better_engine)
        fok=rows[fi]['stand'] and rows[fi]['in10']
        rocket.append({'outline_sim':sim,'height':hk,'diameter':dk,'material':m.split(' (')[0]+(' (PUBLIC reference, not the)' if 'PUBLIC reference' in m else ' (the filed material; property values PUBLIC)'),
          'paper_start_wall_in':rows[0]['w'],'frame_P_wall_in':rows[fi]['w'],'frame_P_inside_m3':rows[fi]['cap'],'frame_P_stands_within_10pct':bool(fok),
          'frame_improvements_pass1':fs,'frame_improvements_pass2':fs2,'frame_path_in':fp,
          'engine_use_P_wall_in':rows[ei]['w'],'engine_use_P_hoop_bar':rows[ei]['hoop'],'engine_improvements_pass1':es,'engine_improvements_pass2':es2,
          'verdict':'P reached (pass 2 applied 0)' if fs2==0 and es2==0 else 'still moving',
          'physics':'PASS: stands within the 10 %% cap at P' if fok else 'FAIL: no the wall step both stands and stays within the 10 %% cap at this option (kept, shown)'})
# #386
G=SIMS.get('needs_386_all_media_shapes_grid_',{}).get('table',{})
cells=collections.defaultdict(dict)
for k,v in G.items:
    if not isinstance(v,dict): continue
    p=[x.strip for x in k.split('|')]
    if len(p)!=5: continue
    cells[(p[0],p[1],p[2])][(p[3],p[4])]=v['rebuilds_per_turn']*v['width_switch_effect']/v['drag_vs_straight']
WID=['thin','1.25x','1.5x','2x wide','3x wide']; PAT=['plain','wavy 0.05','wavy 0.1','curved','wavy 0.25','zigzag 45']
lanes=[]
for key,tab in cells.items:
    def val(w,p): return tab.get((w,p))
    cur=('thin','plain'); passes=[]
    for ps in range(1,6):
        ch=0
        while True:
            w,p=cur; best=cur; bv=val(*cur)
            nb=[(WID[i],p) for i in (WID.index(w)-1,WID.index(w)+1) if 0<=i<len(WID)]+[(w,PAT[j]) for j in (PAT.index(p)-1,PAT.index(p)+1) if 0<=j<len(PAT)]
            for c in nb:
                if val(*c) is not None and val(*c)>bv+1e-12: best,bv=c,val(*c)
            if best==cur: break
            cur=best; ch+=1
        passes.append(ch)
        if ch==0: break
    lanes.append({'planform':key[0],'fill_time':key[1],'medium':key[2],'base':'thin | plain','P':' | '.join(cur),'P_value (rebuilds x switch / drag)':round(val(*cur),4),
                  'base_value':round(val('thin','plain'),4) if val('thin','plain') is not None else None,'improvements_per_pass':passes,'verdict':'P reached (last pass applied 0)' if passes[-1]==0 else 'still moving'})
tot=lambda xs,k: sum(x[k] for x in xs)
out={'run':' run,  improvement loop on the options','generated':time.strftime('%Y-%m-%d %H:%M PT'),'rule':__doc__,
 'rocket_cases':len(rocket),'rocket_improvements_applied_pass1':tot(rocket,'frame_improvements_pass1')+tot(rocket,'engine_improvements_pass1'),
 'rocket_improvements_applied_pass2':tot(rocket,'frame_improvements_pass2')+tot(rocket,'engine_improvements_pass2'),
 'rocket_frame_FAIL_cases (no the wall step stands within the cap)':sum(1 for r in rocket if not r['frame_P_stands_within_10pct']),
 'lanes_cases':len(lanes),'lanes_improvements_applied':sum(sum(x['improvements_per_pass']) for x in lanes),'lanes_last_pass_zero':all(x['improvements_per_pass'][-1]==0 for x in lanes),
 'not_locked':'every option keeps its own P; no height, diameter, wall, outline, prism, shape or medium is the only best; engine mass / Isp needs_sim',
 'rocket':rocket,'lanes_386':lanes}
json.dump(out,open(S+'IMPROVE-LOOP-.json','w'),indent=1)
print({k:v for k,v in out.items if not isinstance(v,(list,str))})
