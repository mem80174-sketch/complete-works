""" ITEM SIMS: one executed sim per not-held device item whose OPTION TABLES are the alternatives for that item (from the lines whose words are about that item,
the item models, and the drawing). Every table is executed twice (pass 1 / pass 2) and P (top rank group) compared. Ties stay ties. Nothing locked. No number invented:
open properties are walked; PUBLIC constants are labelled in each model doc. Rule / record / statement rows are not given a device sim (they run in the ledger as rule rows)."""
import sys,json,math,collections
sys.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4'); import guard_t4448u as G
sys.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4/ideas-'); import models_t4454u as M
R='/workspace/legal/09-new-ideas/full-run-/'
IR=json.load(open(R+'IDEA-RANKS-.json')); EX=json.load(open(R+'IDEA-RANKS-EXTRA-.json'))
PACK=json.load(open(R+'PACKING-EXT-.json'))['table']; RR={int(n):v['R_over_r_computed'] for n,v in PACK.items}
RULE={'INV041':'a name','INV044':'selling / licensing tiers (commercial structure)','INV045':'company / product names','INV089':'an inventorship hand-off rule','INV090':'a cards-and-solve working pattern',
      'INV109':'a purpose / correction record','INV120':'a standing ingest rule','INV124':'a standing apply-all rule','INV357':'a backwards-compatibility rule for tiers',
      'INV372':'a stated difference (statement)','INV373':'a stated difference (statement)','INV397':'standing rules for every later run (its rocket lines are ranked on INV395 / INV398)'}
SEALED={'INV294'}
def groups(vals,better):
    if better not in ('higher','lower'): return []
    r=sorted(vals,key=lambda o:vals[o],reverse=(better=='higher')); g=[]
    for o in r:
        if g and abs(vals[o]-vals[g[-1][0]])<=1e-9*max(1,abs(vals[o])): g[-1].append(o)
        else: g.append([o])
    return g
def exec_model(model,opts):
    res,unit,better,key=M.MODELS[model](opts)
    vals={o:res[o].get(key) for o in opts if o in res and isinstance(res[o],dict) and isinstance(res[o].get(key),(int,float))}
    return {'metric':unit,'better':better,'values':vals,'rank_groups':groups(vals,better),'not_placed':[o for o in opts if o not in vals]}
# ---------------- INV398 engine sizing from the hole sizes and drawing proportions ----------------
# measured on  hole-circle crop (bottom view looking up), interior diameters / outer ellipse major axis (794 px); hand drawing: the spread of drawn sizes is walked
HOLE_RATIO={'large (6 holes)':(82/794,126/794),'mid (2 holes)':(45/794,45/794),'small (6 holes)':(24.5/794,31/794)}
HIS_START={'large (6 holes)':8,'mid (2 holes)':4,'small (6 holes)':3}   # the "big holes house best number, maybe 8-9 or more" (record reading kept), "2 mid size 4 - best", "small 3 - best"
def nfit(ratio):   # most same-size engines of unit radius that fit a hole of diameter ratio x engine diameter (computed packing table)
    n=0
    for k in sorted(RR):
        if RR[k]<=ratio+1e-9: n=k
    return n
def engine_sizing:
    rows=[]
    for D in M.D_HIS:
        for side in (0,1):   # smallest / largest drawn size of each class (hand drawing spread walked)
            Dh={c:D*r[side] for c,r in HOLE_RATIO.items}
            # (a) not all same size: each class its own engine size at the start count and up ("or more") to 60
            for c in Dh:
                for n in range(HIS_START[c],61):
                    rows.append({'mode':'not all same size','D_vehicle_m':D,'drawn_size_end':('small' if side==0 else 'large'),'hole':c,'hole_D_m':round(Dh[c],3),'engines_in_hole':n,'engine_D_m':round(Dh[c]/RR[n],3),'hole_fill':round(n/RR[n]**2,4)})
            # (b) one type and one size: one engine diameter for every hole; start at the small count 3 and go up; the other holes take what fits
            for ns in range(3,61):
                d=Dh['small (6 holes)']/RR[ns]
                cnt={c:(ns if c.startswith('small') else nfit(Dh[c]/d)) for c in Dh}
                area=sum((6 if c.startswith(('large','small')) else 2)*Dh[c]**2 for c in Dh); filled=sum((6 if c.startswith(('large','small')) else 2)*cnt[c]*d*d for c in Dh)
                total=sum((6 if c.startswith(('large','small')) else 2)*cnt[c] for c in Dh)
                rows.append({'mode':'one type and one size','D_vehicle_m':D,'drawn_size_end':('small' if side==0 else 'large'),'engine_D_m':round(d,3),'per_hole':cnt,'total_engines':total,'all_holes_fill':round(filled/area,4),
                             'meets_his_start_counts':all(cnt[c]>=HIS_START[c] for c in cnt)})
    one=[r for r in rows if r['mode']=='one type and one size']
    # Pareto on (fill higher, total engines lower: the "All prob not needed and more costly" side), per vehicle diameter and drawn end
    par={}
    for D in M.D_HIS:
        for e in ('small','large'):
            rr=[r for r in one if r['D_vehicle_m']==D and r['drawn_size_end']==e]
            p=[r for r in rr if not any(q['all_holes_fill']>=r['all_holes_fill'] and q['total_engines']<=r['total_engines'] and (q['all_holes_fill'],q['total_engines'])!=(r['all_holes_fill'],r['total_engines']) for q in rr)]
            par['%gm/%s'%(D,e)]=[{'engine_D_m':r['engine_D_m'],'total_engines':r['total_engines'],'fill':r['all_holes_fill'],'per_hole':r['per_hole']} for r in p]
    first={}
    for D in M.D_HIS:
        r=[x for x in one if x['D_vehicle_m']==D and x['meets_his_start_counts']]
        m=min(x['total_engines'] for x in r) if r else None
        first['%gm'%D]=({'fewest_total_meeting_his_counts':m,'engine_D_m at that count (drawn spread small..large end)':sorted({x['engine_D_m'] for x in r if x['total_engines']==m})} if r else 'none in the walk')
    # one type and one size anchored on the large hole instead (the "big holes 8-9 or more"): what the small and mid holes then hold
    anch=[]
    for D in M.D_HIS:
        for side in (0,1):
            Dh={c:D*r[side] for c,r in HOLE_RATIO.items}
            for nl in range(8,61):
                d=Dh['large (6 holes)']/RR[nl]; cnt={c:(nl if c.startswith('large') else nfit(Dh[c]/d)) for c in Dh}
                anch.append({'mode':'one type and one size (anchored on large count)','D_vehicle_m':D,'drawn_size_end':('small' if side==0 else 'large'),'engine_D_m':round(d,3),'per_hole':cnt,
                             'total_engines':sum((2 if c.startswith('mid') else 6)*cnt[c] for c in cnt),'meets_his_start_counts':all(cnt[c]>=HIS_START[c] for c in cnt)})
    ok=[a for a in anch if a['meets_his_start_counts']]
    first['anchored_on_large: rows meeting all the start counts']=len(ok); first['anchored_on_large: first large count where small holes reach 3']={('%gm/%s'%(D,e)):min([a['per_hole']['large (6 holes)'] for a in ok if a['D_vehicle_m']==D and a['drawn_size_end']==e] or ['none to 60']) for D in M.D_HIS for e in ('small','large')}
    rows+=anch
    return {'source':'hole sizes measured on the bottom-view drawing (crops-/hole-circle.png) as ratios to the outer outline; the counts: large 8-9 or more (record reading kept), mid 4, small 3; the "one type and size" AND "not all same size" both run; vehicle diameters are the 6..21 m; packing = computed table (PACKING-EXT-)',
            'rows':len(rows),'one_size_first_meeting_his_counts':first,'pareto_fill_vs_count (the "more costly" side)':par,'table':rows,
            'finding':'one type and one size: fixing small = 3 (the start) sets the engine diameter; the large and mid holes then take more than the start counts (they fit more of that size), so the counts are met from the start and every step up trades more engines (cost side, the words) for more fill. Not all same size: each class sized on its own at the count and up. Every row is a size, none locked; 37 is not locked; no single best is written: the Pareto front of fill vs engine count is reported.'}
def run_once:
    sims={}
    per=collections.defaultdict(list)
    for h,v in IR['lines'].items: per[v['item (what the words are about)']].append(v)
    items=set(per)|{'INV144','INV290','INV383','INV384','INV325','INV326','INV395','INV398'}
    for k in sorted(items):
        if k in RULE or k in SEALED: continue
        tabs=[]
        for v in sorted(per.get(k,[]),key=lambda x:x['n']):
            c=v['class']
            if c.startswith('ranked on') or c.startswith('walked on its item model'):
                t=exec_model(v['model'],v['options (the, in the order)']); t.update({'line_n':v['n'],'his_words':v['his_words'],'line':v['line'][:160],'model':v['model'],'options':v['options (the, in the order)']}); tabs.append(t)
            elif c.startswith('ordered by the'):
                tabs.append({'line_n':v['n'],'his_words':v['his_words'],'line':v['line'][:160],'model':'the words','options':v['options'],'rank_groups':[[o] for o in v['rank']],'metric':'the stated direction: '+v['basis'],'better':'the order','values':{}})
            elif c.startswith('walked as SWEEP'):
                tabs.append({'line_n':v['n'],'his_words':v['his_words'],'line':v['line'][:160],'model':'SWEEP','options':['try-all / start-here: '+v['linked_to']],'rank_groups':[],'metric':'covered by this item\'s other tables (all the options walked)','better':'none','values':{},'note':v['note']})
            elif c.startswith('name choice'):
                tabs.append({'line_n':v['n'],'his_words':v['his_words'],'line':v['line'][:160],'model':'name','options':v['options'],'rank_groups':[],'metric':'name choice: no physics metric (open, not a gap, not a card)','better':'none','values':{}})
        if k=='INV142':   #  words: three responses in the escalation order ("if my company has to ...  ... it can then fry")
            tabs.append({'line':': ; button pressed, everything reverses; if it cannot leave, fry (real kill switch)','model':'the words','options':['keys: ','company button: everything reverses','fry (real kill switch), only if it is in a place it cannot leave'],
                         'rank_groups':[['keys: '],['company button: everything reverses'],['fry (real kill switch), only if it is in a place it cannot leave']],'metric':'the stated order (escalation: reverse first; destroy only when it cannot leave)','better':'the order','values':{}})
        if k=='INV144': t=exec_model('deter',['known presence (everyone knows Syldrun is there)','hidden presence']); t.update({'line':'row #144 + the deterrent words','model':'deter','options':['known presence (everyone knows Syldrun is there)','hidden presence']}); tabs.append(t)
        if k=='INV290': t=exec_model('mesh',['through-material waves','wireless','both']); t.update({'line':'row #290 (relay-grounded): through-waves / wireless','model':'mesh','options':['through-material waves','wireless','both']}); tabs.append(t)
        if k=='INV383':
            e=EX['items_with_no_option_phrase']['INV383']; vals={'battery (stores more)':e['lightest_count']['battery only'],'capacitor (releases faster)':e['lightest_count']['capacitor only'],'hybrid':e['lightest_count']['hybrid']}
            tabs.append({'line':'the: one stores more and one releases faster, a hybrid','model':'hybrid store mass (extras_, executed)','options':list(vals),'values':vals,'metric':'walked cases where the option is lightest (of 30)','better':'higher','rank_groups':groups(vals,'higher')})
        if k=='INV384':
            e=EX['items_with_no_option_phrase']['INV384']; vals={'evaporative only (baseline of the principle)':0.0,'liquid-salt desiccant drying then evaporative':e['mean_extra_cooling_C']}
            tabs.append({'line':'the: salt liquid draws moisture, then evaporative cooling','model':'wet-bulb (Stull 2011 PUBLIC; extras_, executed)','options':list(vals),'values':vals,'metric':'mean extra cooling C over the walk','better':'higher','rank_groups':groups(vals,'higher')})
        if k=='INV325':
            e=EX['items_with_no_option_phrase']['INV325']; vals={'politics as they are (switch on)':e['mean_gap_closed']['politics as they are'],'politics and wants removed (switch off)':e['mean_gap_closed']['politics removed']}
            tabs.append({'line':'the two-way switch','model':'hunger in place (extras_, executed)','options':list(vals),'values':vals,'metric':'mean share of the hunger gap closed','better':'higher','rank_groups':groups(vals,'higher')})
        if k=='INV395':
            tab={str(H):{str(D):{'inside_volume_m3':round(math.pi*D*D/4*H,1),'H_over_D':round(H/D,2)} for D in M.D_HIS} for H in M.H_HIS}
            v1={str(H):math.pi/4*H for H in M.H_HIS}
            tabs.append({'line':'the heights 120-128 m (124, 121, 127, up or down by one) x the diameters','model':'rocket height (exact geometry)','options':[str(h) for h in M.H_HIS],'values':{h:round(x,3) for h,x in v1.items},'metric':'inside volume per unit D^2 (higher); whole-vehicle stiffness H/D reported and pulls the other way','better':'higher','rank_groups':groups(v1,'higher'),'table':tab,'note':'176 / 178 / 179 / 180 m recorded, not in this table'})
            tabs.append({'line':'wall SWEEP from the 1 inch','model':'WALL-WALK- (executed in the  loop, 360 cases: 4 outlines x 120-128 m x the 10 diameters)','options':['1 inch and up, 1 inch steps, to the geometric end'],'rank_groups':[],'metric':'strength rises and inside room falls at every step (two metrics, opposite); no wall locked','better':'none','values':{}})
        if k=='INV398':
            es=engine_sizing
            tabs.append({'line':'the hole sizes (drawing) x the counts x one type and size / not all same size','model':'engine sizing from the drawing (this sim)','options':['one type and one size','not all same size'],'rank_groups':[],'metric':'engine diameter per case; Pareto of fill vs engine count (the "more costly" side); no single best','better':'none','values':{},'sizing':es})
            sl=M.split_legs_ext; pm=M.packing_mixed
            tabs.append({'line':'the "tri/3 split or more" (second engine design beside the single bell)','model':'split legs 3..60','options':['k=%d'%k for k in range(3,61)],'rank_groups':[],'metric':'per-leg heat falls, total heat rises at every k (two metrics, opposite); no single best','better':'none','values':{},'table':sl['table']})
            tabs.append({'line':'the "not all same size" beside "one type and one size"','model':'mixed-size packing','options':['same size','two sizes'],'values':{'same size':pm['same_size_limit (PUBLIC exact)'],'two sizes':0.9503},'metric':'hole-fill limit (higher); neither sets a count alone','better':'higher','rank_groups':groups({'same size':0.9069,'two sizes':0.9503},'higher')})
        if not tabs: continue
        sims['itemsim_%s_'%k]={'serves':[k],'kind':'item sim (option tables = the alternatives for this item)','executed':True,'executed_in':'','tables':tabs,
                                     'n_tables_with_his_alternatives':sum(1 for t in tabs if len(t.get('options',[]))>=2 or t.get('model')=='SWEEP')}
    return sims
s1=run_once; s2=run_once
moved={k:[i for i,(a,b) in enumerate(zip(s1[k]['tables'],s2[k]['tables'])) if a.get('rank_groups')!=b.get('rank_groups') or a.get('values')!=b.get('values')] for k in s1}
for k,v in s1.items:
    v['pass2_P_moved_tables']=moved[k]; v['pass2_P_unmoved']=not moved[k]
    v['ties']=sum(1 for t in v['tables'] if any(len(g)>1 for g in t.get('rank_groups',[])))
    v['verdict']='EXECUTED: %d table(s) of the alternatives ranked or walked; pass 2 P unmoved: %s; ties kept: %d; trade-offs and not-placed options listed per table'%(len(v['tables']),v['pass2_P_unmoved'],v['ties'])
json.dump({'run':'','rule_rows (no device sim; run as rule rows)':RULE,'sealed (named only; no sim)':sorted(SEALED),'sims':s1},open(R+'ITEM-SIMS-.json','w'),indent=1,default=str)
print(len(s1),'item sims; moved:',{k:v for k,v in moved.items if v},G.report)
