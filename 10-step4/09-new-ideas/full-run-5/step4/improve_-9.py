""" IMPROVEMENT LOOPS on the options (: max improve = full combine = step 4). Reads LOOP-RESULTS-.json (every executed sim called this pass).
Method for every grid: walk EVERY combination of the options from the paper start (first listed option); each time the walk finds a better line it is an applied improvement;
pass 2 restarts from the reached P and must apply 0. Every option is combined (enumeration), so P is the best of the listed options for that line, not a hill-climb stop.
P is NOT written as the ceiling where (a) P sits on the edge of a model range that is not the number (it could go further), (b) the ranking metric is a PUBLIC proxy and not the goal,
or (c) a line the words name is not in the grid. Options labelled PUBLIC / EXAMPLE / NOT the are never used as the options. No 10 % structure cap and no PUBLIC reference
material (Al 7075) is used as the ceiling. Engine = the whole unit incl. the bell; engine thrust / mass / Isp / internals stay needs_sim and are not invented. Nothing locked."""
import sys; sys.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4'); import guard_t4284u as GU
import json,time,re,collections
S='/workspace/legal/09-new-ideas/full-run-/'
L=json.load(open(S+'step4/LOOP-RESULTS-.json')); SIMS=L['sims']; PASS=' (2026-12-03 PT)'
HISRE=re.compile(r"\bHIS\b|\bhis\b|\bt\d{3,4}u\b|the drawing|the sketch|the photo|the option|the written|\(the",re.I)
NOTHIS=re.compile(r"PUBLIC|EXAMPLE|NOT the|not the|comparison",re.I)
def isnum(x): return isinstance(x,(int,float)) and not isinstance(x,bool)
def walk(order,val,better):
    """order: the options in listed order; returns P, improvements pass1, pass2 (from P)"""
    sgn=1 if better=='higher' else -1
    cur=order[0]; imp=0; path=[cur]
    for o in order[1:]:
        if val[o] is not None and (val[cur] is None or sgn*val[o]>sgn*val[cur]+1e-12): cur=o; imp+=1; path.append(o)
    imp2=sum(1 for o in order if val[o] is not None and sgn*val[o]>sgn*val[cur]+1e-12)
    return cur,imp,imp2,path
# ---------- A. generic grids: every executed sim whose table/cases is a grid of the labelled options with one numeric metric and a better direction
generic=[]
for sid,v in SIMS.items:
    if not v.get('executed') or v.get('better') not in ('higher','lower'): continue
    if sid.startswith('needs_inout_wall_sweep_'): continue   # rocket walls handled in B with the steps
    for tk in ('table','cases','split_table','packing_table'):
        t=v.get(tk)
        if not isinstance(t,dict) or len(t)<2: continue
        # one level of options -> metric: leaf numeric directly, or dict with exactly one numeric that matches across options
        cells={}
        for ok,ov in t.items:
            if isnum(ov): cells[ok]={'__v':ov}
            elif isinstance(ov,dict): cells[ok]={k:x for k,x in ov.items if isnum(x)}
        if len(cells)<2: continue
        common=set.intersection(*[set(c) for c in cells.values]) if cells else set
        if not common: continue
        unit=str(v.get('unit',''))
        common={k for k in common if not re.search(r'height|diameter|wall_in|_ft\b|_m\b|^w$',k,re.I)}
        if not common: continue
        mk=sorted(common,key=lambda k:(-sum(w in unit.lower for w in re.findall(r'[a-z]{4,}',k.lower)),k))[0]
        opts=list(cells)
        the=[o for o in opts if HISRE.search(o) and not NOTHIS.search(o)]
        notlab=[o for o in opts if not HISRE.search(o) and not NOTHIS.search(o)]
        pub=[o for o in opts if NOTHIS.search(o)]
        use=the
        if len(use)<2:
            generic.append({'sim':sid,'grid':tk,'metric':mk,'his_options':len,'unlabelled_options':len(notlab),'public_or_example_options':len(pub),
                            'status':'not run as the-options loop: fewer than 2 options labelled the in the record (unlabelled / PUBLIC / EXAMPLE options are not used as the)'}); continue
        val={o:cells[o].get(mk) for o in use}
        if 'efficien' in mk.lower and any(isnum(x) and x>1 for x in val.values): continue   # over-unity guard
        P,i1,i2,path=walk(use,val,v['better'])
        edge=P==use[-1] and i1>0
        generic.append({'sim':sid,'serves':v.get('serves',[])[:8],'grid':tk,'metric':mk,'better':v['better'],'his_options':len(use),'paper_start':use[0],'paper_value':val[use[0]],
                        'P':P,'P_value':val[P],'improvements_pass1':i1,'improvements_pass2':i2,'walk':path[:20],
                        'P_on_last_listed_option':edge,'status':'all the listed options combined; P = best of them'+('; P is the LAST listed option, so the range may go further: open' if edge else '')})
# ---------- B. rocket frame / engine-use: the wall steps, the heights / diameters, the filed material only
HISW=[1,2,3,4,6,8,12,16,24,32,48,64]
rocket=[]
for sim in ('needs_inout_wall_sweep_photo_','needs_inout_wall_sweep_sketch3_'):
    t=SIMS.get(sim,{}).get('table',{})
    for hk,hv in t.items:
        if not isinstance(hv,dict) or 'diameters' not in hv: continue
        if NOTHIS.search(hk): continue                     # PUBLIC comparison heights are not the design
        for dk,dv in hv['diameters'].items:
            st=dv.get('steps',{})
            for w in HISW:
                pass
            mats=set
            for s in st.values: mats|=set(s.get('materials',{}))
            for m in mats:
                if 'PUBLIC reference' in m: continue            # Al 7075 is a PUBLIC reference, not the
                rows=[]
                for w in HISW:
                    s=st.get('%d in'%w)
                    if not s or m not in s.get('materials',{}): continue
                    mm=s['materials'][m]
                    bm=next((x for k,x in mm.items if k.startswith('buckling_margin')),None); hp=next((x for k,x in mm.items if k.startswith('hoop_pressure')),None)
                    rows.append({'wall_in':w,'inside_m3':s.get('inside_capacity_m3 (wall subtracted, derived)'),'buckling_margin':bm,'hoop_bar':hp,'thin_shell_valid':s.get('thin_shell_valid (t <= R/10, PUBLIC rule)'),
                                 'structure_share (PUBLIC 10 % practice shown as a side label only, not the ceiling)':mm.get('structure_share_of_loaded_mass')})
                stand=[r for r in rows if r['buckling_margin'] is not None and r['buckling_margin']>=1]
                first=stand[0]['wall_in'] if stand else None
                imp=sum(1 for a,b in zip(rows,rows[1:]) if (b['buckling_margin'] or 0)>(a['buckling_margin'] or 0))
                rocket.append({'outline_sim':sim,'height':hk,'diameter':dk,'material':m.split(' (')[0]+' (the filed material, PPA-3 claim 7; property values PUBLIC)',
                    'his_steps_walked':[r['wall_in'] for r in rows],'steps':rows,'first_his_step_that_stands_full':first,'buckling_improvements_walking_up':imp,
                    'status':'all the wall steps walked ( ""); the highest LOGICAL step is not defined by a number in the words, so no wall is written as P / ceiling; open'})
# ---------- C. engine holes: both the layouts; engines per hole from the lower bounds; packing metric PUBLIC
pk=SIMS.get('needs_engine_bunch_move_stack_',{}).get('packing_table',{})
fill={int(k):v.get('hole_fill') for k,v in pk.items if k.isdigit}
NMAX=max(fill) if fill else None
holes=[]
for layout,classes in (('6 large / 2 mid / 6 small ()',{'small (3 or more / 3 or the best amount; NOT 3 is best)':3,'mid (4 or more / 4 or best amount)':4,'large (3-9 or more / 3-9 or best amount)':3}),
                       ('12 holes (; sizes per hole not split in the words)',{'each hole (the lower bound 3 from  "3 or more")':3})):
    for cl,lo in classes.items:
        order=[n for n in sorted(fill) if n>=lo]
        if not order: continue
        P,i1,i2,path=walk(order,fill,'higher')
        holes.append({'layout':layout,'hole_class':cl,'his_lower_bound':lo,'counts_combined':order,'P_count':P,'P_hole_fill':fill[P],'improvements_pass1':i1,'improvements_pass2':i2,'walk':path,
                      'status':'every count from the lower bound up to %d combined (upper end = packing-table range, NOT the number; "or more"); ranking metric is PUBLIC circle-packing hole fill, not thrust or the goal; the cluster-vs-hole fit is one line of the engine, not the whole unit; open'%NMAX})
# ---------- D. bell / split legs (engine = whole unit incl. the bell)
sp=SIMS.get('needs_engine_split_tripod_',{}).get('split_table',{})
legs={int(re.search(r'k=(\d+)',k).group(1)):v for k,v in sp.items if re.search(r'k=(\d+)',k)}
bell={}
if legs:
    order=sorted(legs); per={k:legs[k].get('heat_per_leg_vs_single') for k in order}; tot={k:legs[k].get('total_throat_heat_vs_single') for k in order}
    P,i1,i2,path=walk(order,per,'lower'); Pt,j1,j2,_=walk(order,tot,'lower')
    bell={'legs_combined':order,'P_heat_per_leg':P,'heat_per_leg_at_P':per[P],'improvements_pass1':i1,'improvements_pass2':i2,'P_total_throat_heat':Pt,'total_heat_at_P':tot[Pt],
          'status':'per-leg heat keeps improving to the last count in the model (%d legs, the model range, not the number) while total throat heat is lowest at %d legs (the single-bell side): the two lines pull opposite ways; thrust / mass / Isp stay needs_sim; open'%(order[-1],Pt)}
# ---------- E. #386 width x pattern grid (enumeration per cell; - options)
G=SIMS.get('needs_386_all_media_shapes_grid_',{}).get('table',{})
cells=collections.defaultdict(dict)
for k,v in G.items:
    p=[x.strip for x in k.split('|')]
    if isinstance(v,dict) and len(p)==5: cells[(p[0],p[1],p[2])][(p[3],p[4])]=v['rebuilds_per_turn']*v['width_switch_effect']/v['drag_vs_straight']
lanes=[]
for key,tab in cells.items:
    order=list(tab); P,i1,i2,path=walk(order,tab,'higher')
    lanes.append({'planform':key[0],'fill_time':key[1],'medium':key[2],'paper_start':' | '.join(order[0]),'P':' | '.join(P),'P_value':round(tab[P],4),'improvements_pass1':i1,'improvements_pass2':i2})
gr=[g for g in generic if 'P' in g]
out={'run':' run,  improvement loops on the options','pass':PASS,'generated':time.strftime('%Y-%m-%d %H:%M PT'),'rule':__doc__,
 'counts':{'generic_his_option_grids_run':len(gr),'generic_improvements_pass1':sum(g['improvements_pass1'] for g in gr),'generic_improvements_pass2':sum(g['improvements_pass2'] for g in gr),
           'generic_grids_P_on_last_listed_option (open)':sum(g['P_on_last_listed_option'] for g in gr),'generic_grids_not_run (options not labelled the)':len(generic)-len(gr),
           'rocket_option_cases (the heights/diameters, CFRP)':len(rocket),'rocket_buckling_improvements_walking_up':sum(r['buckling_improvements_walking_up'] for r in rocket),
           'rocket_cases_where_no_his_step_stands':sum(1 for r in rocket if r['first_his_step_that_stands_full'] is None),
           'holes_lines':len(holes),'holes_improvements_pass1':sum(h['improvements_pass1'] for h in holes),'holes_improvements_pass2':sum(h['improvements_pass2'] for h in holes),
           'bell_improvements_pass1':bell.get('improvements_pass1'),'bell_improvements_pass2':bell.get('improvements_pass2'),
           'lanes_cells':len(lanes),'lanes_improvements_pass1':sum(x['improvements_pass1'] for x in lanes),'lanes_improvements_pass2':sum(x['improvements_pass2'] for x in lanes)},
 'not_written_as_ceiling':'rocket walls (highest logical not a number in the words), holes (packing range edge, PUBLIC metric), bell (lines pull opposite ways, range edge), engine thrust/mass/Isp needs_sim; generic grids where P is the last listed option',
 'not_locked':'every option keeps its own line; no height, diameter (18 m included), wall, outline, hole count or medium is the only best',
 'guard':GU.report,'generic':generic,'rocket':rocket,'holes':holes,'bell':bell,'lanes_386':lanes}
json.dump(out,open(S+'IMPROVE-LOOP-.json','w'),indent=1)
print(out['counts'])
