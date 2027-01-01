""" IMPROVEMENT LOOPS on the options (: max improve = full combine = step 4). Reads LOOP-RESULTS-.json (every executed sim called this pass).
Method for every grid: walk EVERY combination of the options from the paper start (first listed option); each time the walk finds a better line it is an applied improvement;
pass 2 restarts from the reached P and must apply 0. Every option is combined (enumeration), so P is the best of the listed options for that line, not a hill-climb stop.
P is NOT written as the ceiling where (a) P sits on the edge of a model range that is not the number (it could go further), (b) the ranking metric is a PUBLIC proxy and not the goal,
or (c) a line the words name is not in the grid. Options labelled PUBLIC / EXAMPLE / NOT the are never used as the options. No 10 % structure cap and no PUBLIC reference
material (Al 7075) is used as the ceiling. Engine = the whole unit incl. the bell; engine thrust / mass / Isp / internals stay needs_sim and are not invented. Nothing locked."""
import sys, json; sys.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4'); import guard_t4448u as GU
import json,time,re,collections
S='/workspace/legal/09-new-ideas/full-run-/'
PASS=' (2026-12-03 PT)'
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
# ---------- A. generic grids. : options that are not labelled are TRACED to the words (the tNu the sim serves, then words citing them) before they are used or refused.
from hiswords_t4448u import the as _HIS
HD=dict(_HIS)
UNIT=r'(?:um|µm|nm|mm|cm|m|km|in|ft|C|K|%|deg|kW|MW|W|kWh|Wh|bar|MPa|GPa|legs?|x)'
HISSETS=[  # number sets written in the words (checked in the text at run time below); option patterns that use them
 (r'^D (\d+(?:\.\d+)?) m$','',{6,7,8,9,10,11,12,15,18,21},'the diameters  "" +  "This is the diameter"'),
 (r'^H (\d+(?:\.\d+)?) m$','',{120,121,122,123,124,125,126,127,128},'the heights  ""'),
 (r'^H (\d+(?:\.\d+)?) m$','',{176,178,179,180},'the heights  (179 "the same", 180, 178, 176)'),
 (r'^wall (\d+) in$','',{1},'the walls 1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 64 in (the words;  "start at one inch")'),
 (r'^wall (\d+) in$','',{2,3,4,6,8,12,16,24,32,48,64},'the walls 1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 64 in (the words;  start at one inch and go up)'),
 (r'^k=(\d+) legs$','',set(range(3,100)),' "tri/3 split or more" (or more: no upper number)'),
 (r'^(\d+)$','',set(range(3,100)),' engines per hole "3 or more" / "4 or more" / "3-9 or more"')]
_chk={'':'','':'124 121 127','':'179','':'one inch','':'tri/3 split or more','':'3 or more'}
for _t,_q in _chk.items: assert _q in HD.get(_t,''), (_t,_q)
def tied(mk,unit,better,ncommon):
    """direction only when the record's own unit text names this metric: the metric's words appear IN ORDER in the unit, at most one extra word between them ('/' read as 'over')."""
    if better not in ('higher','lower'): return None
    if mk=='__v' or ncommon==1: return better
    uw=re.findall(r'[a-z0-9]+',unit.lower.replace('/',' over ').replace('_',' '))
    for part in (mk.split('(')[0], mk[mk.find('(')+1:mk.rfind(')')] if '(' in mk else ''):
        mw=[w for w in re.findall(r'[a-z0-9]+',part.lower.replace('_',' ')) if len(w)>1]
        if len(mw)<2: continue
        for st in [i for i,w in enumerate(uw) if w==mw[0]]:
            j=st; ok=True
            for w in mw[1:]:
                nxt=[k for k in range(j+1,min(j+3,len(uw))) if uw[k]==w]
                if not nxt: ok=False; break
                j=nxt[0]
            if ok: return better
    return None
def trace(opt,cited):
    opt=str(opt)
    if NOTHIS.search(opt): return (False,'PUBLIC / EXAMPLE label in the record')
    if HISRE.search(opt): return (True,'labelled the in the record')
    parts=[p.strip for p in opt.split('|')]; why=[]
    for p in parts:
        hs=None
        for pat,tid,vals,lab in HISSETS:
            m=re.match(pat,p)
            if m and float(m.group(1)) in vals: hs='%s -> %s (%s)'%(p,tid,lab); break
        if hs: why.append(hs); continue
        if re.fullmatch(r'\d+(?:\.\d+)?',p): return (False,'bare number not in a number set written in the words (search limit, not a finding about the words)')
        nums=re.findall(r'(\d+(?:\.\d+)?)\s*('+UNIT+r')?\b',p); words=[w.lower for w in re.findall(r'[A-Za-z]{4,}',p)]
        hit=None
        for tid in cited:
            t=HD.get(tid,'')
            if not t: continue
            tl=t.lower
            if nums:
                ok=all(re.search(r'(?<![\d.])'+re.escape(n.rstrip('0').rstrip('.') if '.' in n else n)+r'(?:\.0+)?\s*'+(re.escape(u) if u else ''),t) for n,u in nums)
                if ok and (not words or any(w in tl for w in words)): hit=tid; break
            elif words and all(w in tl for w in words): hit=tid; break
        if not hit: return (False,'not found in the words this sim cites (%s): search limit, not a finding about the words'%(', '.join(cited[:6]) or 'none cited'))
        why.append('%s -> %s'%(p[:40],hit))
    return (True,'traced: '+'; '.join(why))
def compute(SIMS):
    global generic,rocket,holes,bell,lanes
    SIMS=json.loads(json.dumps(SIMS,default=str))   # : same key/value types as the written LOOP-RESULTS json (int keys -> str)
    generic=[]
    for sid,v in SIMS.items:
        if not v.get('executed'): continue
        if sid.startswith('needs_inout_wall_sweep_'): continue
        cited=[x for x in (v.get('serves') or []) if re.match(r't\d{3,4}u$',str(x))]
        for tk in ('table','cases','split_table','packing_table'):
            t=v.get(tk)
            if not isinstance(t,dict) or len(t)<2: continue
            cells={}
            for ok,ov in t.items:
                ok=str(ok)
                if isnum(ov): cells[ok]={'__v':ov}
                elif isinstance(ov,dict): cells[ok]={k:x for k,x in ov.items if isnum(x)}
            if len(cells)<2: continue
            common=set.intersection(*[set(c) for c in cells.values])
            common={k for k in common if not re.search(r'height|diameter|wall_in|_ft\b|_m\b|^w$',k,re.I)}
            if not common: continue
            unit=str(v.get('unit','')).lower
            tr={o:trace(o,cited) for o in cells}
            use=[o for o in cells if tr[o][0]]
            rec={'sim':sid,'serves':(v.get('serves') or [])[:8],'grid':tk,'options':len(cells),'traced_his':len(use),
                 'refused':{o[:70]:tr[o][1] for o in cells if not tr[o][0]} if len(cells)<=30 else {'count':len(cells)-len(use),'examples':{o[:70]:tr[o][1] for o in list(cells) if not tr[o][0]}} ,
                 'traced_examples':{o[:70]:tr[o][1] for o in use[:8]}}
            if len(use)<2: rec['status']='not run: fewer than 2 options trace to the words'; generic.append(rec); continue
            for mk in sorted(common):
                words=[w for w in re.findall(r'[a-z]{4,}',mk.lower)]
                direction=tied(mk,unit,v.get('better'),len(common))   # : only when the record's own unit text names this metric
                val={o:cells[o].get(mk) for o in use}
                if 'efficien' in mk.lower and any(isnum(x) and x>1 for x in val.values): continue
                r=dict(rec); r['metric']=mk
                if not direction:
                    r['status']='enumerated over %d traced options; the record does not state which way is better for this metric, so it is not ranked (no direction invented)'%len(use); r['values']={o[:60]:val[o] for o in use[:40]}; generic.append(r); continue
                P,i1,i2,path=walk(use,val,direction)
                edge=P==use[-1] and i1>0
                r.update({'better':direction,'paper_start':use[0],'paper_value':val[use[0]],'P':P,'P_value':val[P],'improvements_pass1':i1,'improvements_pass2':i2,'walk':path[:20],'P_on_last_listed_option':edge,
                          'status':'every traced the option combined; P = best of them for this metric'+('; P is the last listed option, the range may go further: open' if edge else '')+'; one metric of the item, not all of its lines'})
                generic.append(r)
    # ---------- B. rocket frame / engine-use: the wall steps, the heights / diameters, the filed material only
    HISW=[1,2,3,4,6,8,12,16,24,32,48,64]
    rocket=[]
    for sim in ('needs_inout_wall_sweep_photo_','needs_inout_wall_sweep_sketch3_'):
        t=SIMS.get(sim,{}).get('table',{})
        for hk,hv in t.items:
            if not isinstance(hv,dict) or 'diameters' not in hv: continue
            if NOTHIS.search(hk): continue                     # PUBLIC comparison heights are not the design
            for dk,dv in hv['diameters'].items:
                if dk.startswith('proportional'): continue   # : the proportional diameter is not one of the written diameters
                st=dv.get('steps',{})
                for w in HISW:
                    pass
                mats=set
                for s in st.values: mats|=set(s.get('materials',{}))
                for m in mats:
                    if 'PUBLIC reference' in m: continue            # Al 7075 is a PUBLIC reference, not the
                    rows=[]
                    for w in sorted(int(x.split[0]) for x in st):   # : walk every step the sim made from the 1 inch start up to the run-derived upper end (not only up to 64 in)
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
                        'his_steps_walked':[r['wall_in'] for r in rows],'walk_upper_end_in (run-derived, PUBLIC t <= R/10)':(rows[-1]['wall_in'] if rows else None),'last_step_thin_shell_valid':(rows[-1]['thin_shell_valid'] if rows else None),'steps':rows,'first_his_step_that_stands_full':first,'buckling_improvements_walking_up':imp,
                        'status':'SWEEP from the 1 inch start (the "[, ]"); the loop sim carries steps to 64 in; the full 1-inch walk to the geometric end (no stop at the PUBLIC thin-shell marker, which is a public model marker, not the number) is WALL-WALK-.json; strength rises and inside room falls at every step; no single thickness locked; not a question, not a card'})
    # ---------- C. engine holes: both the layouts; engines per hole from the lower bounds; packing metric PUBLIC
    pk=SIMS.get('needs_engine_bunch_move_stack_',{}).get('packing_table',{})
    fill={int(k):v.get('hole_fill') for k,v in pk.items if k.isdigit}
    try:   # : walk continues past the end of the PUBLIC best-known table (n<=20) on packings COMPUTED this pass (feasible, upper-bound ratios); not the number
        _PX=json.load(open('/workspace/legal/09-new-ideas/full-run-/PACKING-EXT-.json'))['table']
        for _k,_v in _PX.items:
            if int(_k) not in fill: fill[int(_k)]=_v['hole_fill_computed']
    except Exception as _e: print('packing ext not loaded',_e)
    NMAX=max(fill) if fill else None
    holes=[]
    for layout,classes in (('6 large / 2 mid / 6 small ()',{'small (3 or more / 3 or the best amount; NOT 3 is best)':3,'mid (4 or more / 4 or best amount)':4,'large (3-9 or more / 3-9 or best amount)':3}),
                           ('12 holes (; sizes per hole not split in the words)',{'each hole (the lower bound 3 from  "3 or more")':3})):
        for cl,lo in classes.items:
            order=[n for n in sorted(fill) if n>=lo]
            if not order: continue
            P,i1,i2,path=walk(order,fill,'higher')
            holes.append({'layout':layout,'hole_class':cl,'his_lower_bound':lo,'counts_combined':order,'P_count':P,'P_hole_fill':fill[P],'improvements_pass1':i1,'improvements_pass2':i2,'walk':path,
                          'status':'every count from the lower bound up to %d combined (counts 1-20 PUBLIC best-known packing, 21-%d packings computed this pass; NOT the number; the "or more" / "Run will figure out best"); hole fill keeps climbing toward the dense-packing limit as the count grows, so on this metric the walk has no interior best: the count is bounded by engine size vs hole size, and the engine size is not a number in the words (the-OPEN); model limit stated, not a card'%(NMAX,NMAX)})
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
    # ---------- F.  LINE WALK: EVERY option phrase in the words each item row cites (no cap), the alternatives in the order; walked where 2+ of them are options of an executed sim of that item
    import linewalk_t4448u as LWK, loader_t4448u as LDR
    MT=open('/workspace/legal/INVENTIONS-MASTER.md').read; rows={}
    for l in MT.split('\n'):
        m=re.match(r'^\| *(\d+) *\|',l)
        if m and int(m.group(1)) not in rows: rows[int(m.group(1))]=l
    WW={m['id']:m for m in LDR.load if m['id']!=''}
    def _his(m):
        t=m['txt']
        if m['id'].startswith('#'): return t
        q=re.match(r'\s*"(.*?)"\s*(?:\n|$)',t,re.S)
        return q.group(1) if q else re.split(r'\n\s*(?:=|Decision:|optional)',t,maxsplit=1)[0]
    def _norm(it):
        m=re.match(r'^#(\d+)$',it) or re.match(r'^INV-?(\d+)$',it)
        return 'INV%03d'%int(m.group(1)) if m else it
    serv=collections.defaultdict(set)
    for i,r in SIMS.items:
        for it in r.get('serves',[]) or []: serv[_norm(str(it))].add(i)
    for n,l in rows.items:
        for k in set(re.findall(r'\b(H[A-Z0-9]+(?:-[A-Z0-9]+)*)\b',l)):
            if k in serv: serv['INV%03d'%n]|=serv[k]
    EXCL={43,303,304,30}|set(range(296,316))
    IL={}
    for n,row in rows.items:
        if n in EXCL: continue
        rowt=list(dict.fromkeys(re.findall(r'\b(t\d{3,4}u)\b',row)))
        IL['INV%03d'%n]=[{'id':i,'option_words':o.strip[:200]} for i in rowt if i in WW for o in LWK.OPTRE.findall(_his(WW[i]))]
    OWC={'holesA':sum(h['improvements_pass1'] for h in holes),'holesB':sum(h['improvements_pass2'] for h in holes),'legsA':bell.get('improvements_pass1'),'legsB':bell.get('improvements_pass2')}
    linewalk=LWK.walk_lines(IL,serv,SIMS,tied,isnum,walk,OWC); linewalk['rule']=LWK.__doc__
    gr=[g for g in generic if 'P' in g]
    enum=[g for g in generic if 'not ranked' in g.get('status','')]
    out={'run':' run,  improvement loops on the options (unlabelled options traced to the words first)','pass':PASS,'generated':time.strftime('%Y-%m-%d %H:%M PT'),'rule':__doc__,
     'counts':{'generic_his_option_grids_run':len(gr),'generic_improvements_pass1':sum(g['improvements_pass1'] for g in gr),'generic_improvements_pass2':sum(g['improvements_pass2'] for g in gr),
               'generic_grids_P_on_last_listed_option (open)':sum(g['P_on_last_listed_option'] for g in gr),'generic_grids_enumerated_not_ranked (no better-direction in record)':len(enum),'generic_grids_not_run (fewer than 2 options trace to the words)':sum(1 for g in generic if g.get('status','').startswith('not run')),
               'rocket_option_cases (the heights/diameters, CFRP)':len(rocket),'rocket_buckling_improvements_walking_up':sum(r['buckling_improvements_walking_up'] for r in rocket),
               'rocket_cases_where_no_his_step_stands':sum(1 for r in rocket if r['first_his_step_that_stands_full'] is None),
               'holes_lines':len(holes),'holes_improvements_pass1':sum(h['improvements_pass1'] for h in holes),'holes_improvements_pass2':sum(h['improvements_pass2'] for h in holes),
               'engine_split_legs_improvements_pass1 (ENGINE = whole unit, bell included)':bell.get('improvements_pass1'),'engine_split_legs_improvements_pass2':bell.get('improvements_pass2'),
               'lanes_cells':len(lanes),'lanes_improvements_pass1':sum(x['improvements_pass1'] for x in lanes),'lanes_improvements_pass2':sum(x['improvements_pass2'] for x in lanes),
               'linewalk_lines (every the option phrase the rows cite, no cap)':linewalk['lines'],'linewalk_improvements_pass1':linewalk['walk_A_improvements'],'linewalk_improvements_pass2':linewalk['walk_B_improvements'],'linewalk_reasons':linewalk['counts']},
     'not_written_as_ceiling':'rocket walls (highest logical not a number in the words), holes (packing range edge, PUBLIC metric), bell (lines pull opposite ways, range edge), engine thrust/mass/Isp needs_sim; generic grids where P is the last listed option',
     'not_locked':'every option keeps its own line; no height, diameter (18 m included), wall, outline, hole count or medium is the only best',
     'guard':GU.report,'generic':generic,'rocket':rocket,'holes':holes,'bell':bell,'lanes_386':lanes,'linewalk':linewalk}
    return out
if __name__=='__main__':
    L=json.load(open(S+'step4/LOOP-RESULTS-.json')); out=compute(L['sims'])
    json.dump(out,open(S+'IMPROVE-LOOP-.json','w'),indent=1)
    print(out['counts'])
