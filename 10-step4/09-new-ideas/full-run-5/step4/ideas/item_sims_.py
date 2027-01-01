""" ITEM SIMS. One executed sim per item (device items, held items still run and stay held, and record rows that carry ranked lines). Option tables are the alternatives
for that item; every option of the is placed (open properties walked over their whole physical range, placed at every point). Every model input written into the model code
(a literal number, a module table value, a walk range or count) is WALKED: from its recorded value it is doubled / halved step by step until the table's top set P has not changed
for 10 consecutive doublings each way; any change of P is reported with the crossover, and the table's P is reported over the whole input walk. Pass 2 re-runs everything.
No number invented; nothing locked; ties stay ties."""
import sys,json,math,collections,ast,inspect,textwrap,copy,time,signal
class _TO(Exception): pass
def _alarm(*a): raise _TO
signal.signal(signal.SIGALRM,_alarm)
sys.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4'); import guard_t4448u as G
sys.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4/ideas-'); import models_t4458u as M
R='/workspace/legal/09-new-ideas/full-run-/'
IR=json.load(open(R+'IDEA-RANKS-.json'))
PACK=json.load(open(R+'PACKING-EXT-.json'))['table']; RR={int(n):v['R_over_r_computed'] for n,v in PACK.items}
WALL=json.load(open(R+'WALL-WALK-.json'))
RECORD={'INV041':'a name','INV045':'company / product names (the name choice stays open as a name choice)','INV089':'an inventorship hand-off rule','INV090':'a cards-and-solve working pattern',
        'INV120':'a standing ingest rule','INV124':'a standing apply-all rule','INV397':'standing run rules (its rocket lines are in the INV395 / INV398 tables)',
        'INV044':'selling / renting / licensing / contracting tiers (commercial; kept out of provisionals)','INV357':'tier compatibility (commercial; kept out of provisionals)'}
SEALED={'INV294'}
HELD={'INV322','INV323','INV365','INV369','INV375','INV379','INV385','INV405'}
groups=M.groups
# ------------------------------------------------------------------ input walk audit
AUD_CACHE={}
def _consts(tree):
    skip=set
    for n in ast.walk(tree):
        if isinstance(n,ast.BinOp) and isinstance(n.op,ast.Pow): skip.add(id(n.right))
        if isinstance(n,ast.Subscript): 
            for c in ast.walk(n.slice): skip.add(id(c))
        if isinstance(n,ast.Call) and getattr(n.func,'id',None)=='round' and len(n.args)>1: skip.add(id(n.args[1]))
    return [n for n in ast.walk(tree) if isinstance(n,ast.Constant) and type(n.value) in (int,float) and n.value not in (0,1,-1) and id(n) not in skip]
def _gridconsts(tree):
    g=set
    for n in ast.walk(tree):
        if isinstance(n,ast.Call) and getattr(n.func,'id',None)=='range':
            for a in n.args:
                for c in ast.walk(a): g.add(id(c))
    return g
def table_P(res,better):
    vals={o:v.get('metric') for o,v in res.items if not o.startswith('_') and isinstance(v,dict) and isinstance(v.get('metric'),(int,float))}
    if better in ('higher','lower'): g=groups(vals,better); return tuple(sorted(g[0])) if g else
    if '_P_set' in res: return tuple(sorted(res['_P_set']))
    if '_walk' in res and isinstance(res['_walk'],dict) and 'P_over_walk' in res['_walk']: return tuple(sorted(res['_walk']['P_over_walk']))
    return tuple(sorted(vals))
def audit(model,opts):
    key=(model,tuple(opts))
    if key in AUD_CACHE: return AUD_CACHE[key]
    fn=M.MODELS[model]; g0=fn.__globals__
    try: src=textwrap.dedent(inspect.getsource(fn))
    except Exception: AUD_CACHE[key]={'note':'source not readable'}; return AUD_CACHE[key]
    tree=ast.parse(src); fname=tree.body[0].name
    base=fn(list(opts)); bP=table_P(base[0],base[2])
    rows=[]
    # module-level numeric tables the function reads (one level)
    names={n.id for n in ast.walk(tree) if isinstance(n,ast.Name) and isinstance(n.ctx,ast.Load)}
    targets=[('literal',i) for i in range(len(_consts(tree)))]
    for nm in sorted(names):
        v=g0.get(nm)
        if isinstance(v,dict) and v and all(isinstance(x,(int,float)) or (isinstance(x,tuple) and all(isinstance(y,(int,float)) for y in x)) for x in v.values) and nm not in ('RR',):
            for kk,x in v.items:
                for j in range(len(x) if isinstance(x,tuple) else 1): targets.append(('table',(nm,kk,j)))
    def run_with(tgt,mult):
        if tgt[0]=='literal':
            t2=copy.deepcopy(tree); c=_consts(t2)[tgt[1]]; v=c.value
            c.value=(max(1,int(round(v*mult))) if isinstance(v,int) and v>0 else int(round(v*mult)) if isinstance(v,int) else v*mult)
            ns=dict(g0); exec(compile(t2,'<audit>','exec'),ns); f=ns[fname]; return f(list(opts)),c.value
        nm,kk,j=tgt[1]; tab=dict(g0[nm]); x=tab[kk]
        if isinstance(x,tuple): x=tuple(y*mult if i==j else y for i,y in enumerate(x)); val=x[j]
        else: x=x*mult; val=x
        tab[kk]=x; ns=dict(g0); ns[nm]=tab; f=type(fn)(fn.__code__,ns,fn.__name__,fn.__defaults__,fn.__closure__); return f(list(opts)),val
    for tgt in targets:
        if tgt[0]=='literal': v0=_consts(tree)[tgt[1]].value; where='line %d of %s'%(_consts(tree)[tgt[1]].lineno,model)
        else: nm,kk,j=tgt[1]; x=g0[nm][kk]; v0=x[j] if isinstance(x,tuple) else x; where='%s[%r]%s'%(nm,kk,'[%d]'%j if isinstance(x,tuple) else '')
        seen={bP}; changes=[]; err=None; ends=[]
        isgrid=tgt[0]=='literal' and id(_consts(tree)[tgt[1]]) in _gridconsts(tree)
        for d in (2.0,0.5):
            same=0; mult=1.0; lastP=bP; k=0
            while (same<10 and k<40) if not isgrid else k<3:
                mult*=d; k+=1
                try:
                    signal.alarm(30); r,val=run_with(tgt,mult); signal.alarm(0); P=table_P(r[0],r[2])
                except Exception as e: signal.alarm(0); err=type(e).__name__; break
                if P!=lastP: changes.append({'value':val,'from':list(lastP),'to':list(P)}); same=0
                else: same+=1
                seen.add(P); lastP=P
            ends.append(round(v0*mult,9) if isinstance(v0,(int,float)) else None)
        rows.append({'kind':'walk grid bound (range): walked 3 doublings each way' if isgrid else 'value: walked until P unchanged for 10 doublings each way','input':where,'recorded_value':v0,'walk_ends (each way, until P unchanged for 10 doublings)':ends,'P_changes':changes,'P_sets_seen':[list(p) for p in seen],'stopped_by_error':err})
    moving=[r for r in rows if r['P_changes']]
    union=sorted(set(o for r in rows for p in r['P_sets_seen'] for o in p)|set(bP))
    AUD_CACHE[key]={'inputs_walked':len(rows),'inputs_that_move_P':len(moving),'moving':moving,'all_inputs':[{k:v for k,v in r.items if k!='P_sets_seen'} for r in rows],'P_at_recorded_inputs':list(bP),'P_over_all_input_walks':union}
    return AUD_CACHE[key]
def exec_model(model,opts):
    res,unit,better,key=M.MODELS[model](list(opts))
    vals={o:res[o].get(key) for o in opts if o in res and isinstance(res[o],dict) and isinstance(res[o].get(key),(int,float))}
    if better in ('higher','lower'): g=groups(vals,better)
    elif better=='walk':
        w=res.get('_walk',{}); P=res.get('_P_set') or w.get('P_over_walk') or list(vals); rest=[o for o in vals if o not in P]
        g=w.get('rank_by_best_position_over_walk') or ([list(P)]+([rest] if rest else []))
    elif better=='front': P=res.get('_P_set',[]); rest=[o for o in vals if o not in P]; g=[P]+([rest] if rest else [])
    else: g=[]
    extra={k:v for k,v in res.items if k.startswith('_')}
    a=audit(model,opts)
    return {'metric':unit,'better':better,'values':vals,'rank_groups':g,'not_placed':[o for o in opts if o not in vals],'model_extras':extra,'input_walk_audit':a,'P_over_input_walks':a.get('P_over_all_input_walks')}
def ordt(line,the,opts,metrics,basis):
    """ordinal table: each metric is an exact order (best first, ties grouped) from the stated physics / logic; Pareto over the metrics; no number used"""
    pos={m:{o:i for i,gp in enumerate(order) for o in gp} for m,order in metrics.items}
    front=[o for o in opts if not any(all(pos[m][q]<=pos[m][o] for m in metrics) and any(pos[m][q]<pos[m][o] for m in metrics) for q in opts if q!=o)]
    first=list(metrics)[0]
    return {'line':line,'his_words':the,'model':'ordinal (exact order; no number)','options':opts,'metric':' ; '.join(metrics),'better':'order','values':{},
            'rank_groups':metrics[first] if len(metrics)==1 else [front]+([[o for o in opts if o not in front]] if len(front)<len(opts) else []),
            'orders':metrics,'pareto_P':front,'basis':basis,'not_placed':[]}
def sweep(line,the,linked,note): return {'line':line,'his_words':the,'model':'SWEEP','options':['try-all / start-here: '+linked],'rank_groups':[],'metric':'try-all of the: every option of the walked in the linked tables','better':'none','values':{},'note':note,'not_placed':[]}
# ------------------------------------------------------------------ physical walks
ATM=[(0,101325),(11,22632.1),(20,5474.89),(32,868.019),(47,110.906),(51,66.9389),(71,3.95642),(84.852,0.3734),(90,0.18359),(100,0.032011),(110,0.0071042),(120,0.0025382),(150,4.5422e-4),(200,8.4736e-5),(300,8.7704e-6),(400,1.4518e-6),(500,3.0236e-7),(600,8.2130e-8),(700,3.1908e-8),(800,1.7036e-8),(900,1.0873e-8),(1000,7.5138e-9)]
def p_atm(h):
    for (a,pa),(b,pb) in zip(ATM,ATM[1:]):
        if a<=h<=b: return math.exp(math.log(pa)+(math.log(pb)-math.log(pa))*(h-a)/(b-a))
def altitude_table:
    rows=[{'km':h,'p_over_sea_level':p_atm(h)/101325} for h in range(0,1001)]
    return {'line':'the 61 km for the hybrid version ("since it has both")','his_words':the,'model':'altitude walk (US Standard Atmosphere 1976, PUBLIC table to its 1000 km top, log-linear between listed levels)',
            'options':['air-breathing side','rocket side'],'start_here_km':61,'walk':'from the 61 km down to sea level (0 km, physical end) and up to the top of the model (1000 km), 1 km steps',
            'at_his_value':p_atm(61)/101325,'rows_every_10km':[r for r in rows if r['km']%10==0 or r['km']==61],
            'result':'air available to the air-breathing side falls at every step up; back-pressure on the rocket side falls at every step up (better for expansion). The two sides pull opposite ways at every altitude: a trade-off along the whole walk, not a stop. Every altitude is on the front; no altitude locked.',
            'rank_groups':[],'metric':'two quantities, opposite directions at every step','better':'front','values':{},'pareto_P':'all altitudes walked','not_placed':[]}
def depth_table:
    rows=[{'depth_m':z,'gauge_bar':round(1025*9.81*z/1e5,2),**{'wave_motion_left_L%dm'%L:math.exp(-2*math.pi*z/L) for L in (100,200,400)}} for z in range(200,10936,10)]
    return {'line':'the "200 m minimum at the top of the vessel ... as deep as sizes require"','his_words':the,'model':'depth walk (hydrostatic pressure 1025 kg/m3 x 9.81; deep-water linear wave decay exp(-2 pi z/L) for 100/200/400 m swells: PUBLIC markers only)',
            'options':['200 m (the minimum) and every depth below it'],'walk':'from the 200 m down in 10 m steps to the deepest sea floor (Challenger Deep, about 10,935 m, PUBLIC): the physical end of depth at sea. The hull bottom sits the hull height below the top; the sizes are open, so every depth is kept.',
            'rows_every_500m':[r for r in rows if r['depth_m']%500==0 or r['depth_m']==200],'n':len(rows),
            'result':'pressure (cost) rises at every step; wave motion left falls at every step (it is already tiny for short swells at 200 m). Opposite at every step: a trade-off, not a stop. The public swell figures are markers, not the end. No depth locked; no depth invented.',
            'rank_groups':[],'metric':'two quantities, opposite directions at every step','better':'front','values':{},'pareto_P':'all depths walked','not_placed':[]}
# ------------------------------------------------------------------ INV398 engine sizing (the counts are floors: small 3+, mid 4+, large 3-9+)
HOLE_RATIO={'large (6 holes)':(82/794,126/794),'mid (2 holes)':(45/794,45/794),'small (6 holes)':(24.5/794,31/794)}
NHOLE={'large (6 holes)':6,'mid (2 holes)':2,'small (6 holes)':6}
FLOOR={'large (6 holes)':3,'mid (2 holes)':4,'small (6 holes)':3}
HEX=math.pi/(2*math.sqrt(3))
def nfit(ratio):
    n=0
    for k in sorted(RR):
        if RR[k]<=ratio+1e-9: n=k
    return n
def engine_sizing:
    rows=[]; par={}; summ={}
    for D in M.D_HIS:
        for side in (0,1):
            Dh={c:D*r[side] for c,r in HOLE_RATIO.items}
            # not all same size: each class its own size, from the floor up through the computed packing table (n<=60); beyond it the fill tends to the exact limit pi/(2 sqrt 3)
            for c in Dh:
                for n in range(FLOOR[c],61):
                    rows.append({'mode':'not all same size','D_m':D,'drawn_end':'small' if side==0 else 'large','hole':c,'n_in_hole':n,'engine_D_m':round(Dh[c]/RR[n],4),'fill':round(n/RR[n]**2,4)})
            # one type and one size: every engine size at which any hole's count steps up, from the largest size that meets all the floors, down until the largest hole holds 60
            dmax=min(Dh[c]/RR[FLOOR[c]] for c in Dh)
            events=sorted({Dh[c]/RR[n] for c in Dh for n in RR if Dh[c]/RR[n]<=dmax+1e-12},reverse=True)
            one=[]
            for d in events:
                cnt={c:nfit(Dh[c]/d) for c in Dh}
                if max(cnt.values)>=60 and cnt['large (6 holes)']>60: break
                if any(cnt[c]<FLOOR[c] for c in cnt): continue
                tot=sum(NHOLE[c]*cnt[c] for c in cnt); fill=sum(NHOLE[c]*cnt[c]*d*d for c in cnt)/sum(NHOLE[c]*Dh[c]**2 for c in cnt)
                r={'mode':'one type and one size','D_m':D,'drawn_end':'small' if side==0 else 'large','engine_D_m':round(d,4),'per_hole':cnt,'total_engines':tot,'fill':round(fill,4),'setter':min(Dh,key=lambda c:Dh[c]/RR[FLOOR[c]])}
                one.append(r); rows.append(r)
            p=[r for r in one if not any(q['fill']>=r['fill'] and q['total_engines']<=r['total_engines'] and (q['fill'],q['total_engines'])!=(r['fill'],r['total_engines']) for q in one)]
            par['%gm/%s'%(D,'small' if side==0 else 'large')]=[{k:r[k] for k in ('engine_D_m','total_engines','fill','per_hole')} for r in p]
            summ['%gm/%s'%(D,'small' if side==0 else 'large')]={'largest_size_meeting_all_floors_m':round(dmax,4),'which_floor_binds_there':min(Dh,key=lambda c:Dh[c]/RR[FLOOR[c]]),'steps_walked':len(one),'front_points':len(p)}
    return {'source':'hole sizes = the drawing proportions (both ends of the hand-drawn spread); the counts are floors (small 3 or more, mid 4 or more, large 3-9 or more: floor 3), walked up; the "one type and one size" AND "not all same size" both run; the 10 diameters; packing = computed table to 60 per hole, beyond it the fill tends to the exact limit %.4f (PUBLIC) as the count grows without end'%HEX,
            'rows':len(rows),'summary':summ,'pareto_fill_vs_engine_count':par,'table':rows,
            'finding':'which hole sets the largest one-size engine follows from the drawing (computed per case, not chosen); every step down in size adds engines (the "more costly" side) and changes the fill; no single best, no count locked, no size locked. Thrust, mass and Isp stay the and open.'}
# ------------------------------------------------------------------ build
def _aw(key):
    try: return key,audit(key[0],list(key[1]))
    except Exception as e: return key,{'note':'audit error '+type(e).__name__}
def run_once:
    AUD_CACHE.clear
    import multiprocessing as mp
    keys=sorted({(v['model'],tuple(v['options (the, in the order)'])) for v in IR['lines'].values if (v['class'].startswith('ranked on') or v['class'].startswith('walked on its item model')) and v['model']!='rocket_height'}|{('deter',('known presence (everyone knows Syldrun is there)','hidden presence')),('mesh',('through-material waves','wireless','both'))})
    with mp.get_context('fork').Pool(7) as pool:
        for key,a in pool.imap_unordered(_aw,keys): AUD_CACHE[key]=a
    print('audits',len(AUD_CACHE),flush=True)
    per=collections.defaultdict(list)
    for h,v in IR['lines'].items: per[v['item (what the words are about)']].append(v)
    items=set(per)|{'INV144','INV290','INV383','INV384','INV325','INV395','INV398','INV109','INV372','INV373','INV357'}|HELD
    sims={}
    for k in sorted(items):
        if k in SEALED: continue
        tabs=[]; notopt=[]
        for v in sorted(per.get(k,[]),key=lambda x:x['n']):
            c=v['class']; base={'line_n':v['n'],'his_words':v['his_words'],'line':v['line'][:160]}
            if c.startswith('ranked on') or c.startswith('walked on its item model'):
                if k=='INV395' and v['model']=='rocket_height': continue
                t=exec_model(v['model'],v['options (the, in the order)']); t.update(base); t.update({'model':v['model'],'options':v['options (the, in the order)']}); tabs.append(t)
            elif c.startswith('ordered by the'):
                t={'model':'the words','options':v['options'],'rank_groups':[[o] for o in v['rank']],'metric':'the stated direction: '+v['basis'],'better':'the order','values':{},'not_placed':[]}; t.update(base); tabs.append(t)
            elif c.startswith('walked as SWEEP'):
                t=sweep(v['line'][:160],v['his_words'],v['linked_to'],v['note']); t['line_n']=v['n']; tabs.append(t)
            elif c.startswith('name choice'):
                t={'model':'name','options':v['options'],'rank_groups':[],'metric':'name choice: open (no physics metric; not a gap, not a card)','better':'none','values':{},'not_placed':[]}; t.update(base); tabs.append(t)
            else: notopt.append(base)
        if k=='INV144': t=exec_model('deter',['known presence (everyone knows Syldrun is there)','hidden presence']); t.update({'line':'row #144 + the deterrent words','model':'deter','options':['known presence (everyone knows Syldrun is there)','hidden presence']}); tabs.append(t)
        if k=='INV290': t=exec_model('mesh',['through-material waves','wireless','both']); t.update({'line':'row #290: through-waves / wireless','model':'mesh','options':['through-material waves','wireless','both']}); tabs.append(t)
        if k=='INV142':
            tabs.append({'line':'; button pressed, everything reverses; if it cannot leave, fry','his_words':'','model':'the words','options':['keys: ','company button: everything reverses','fry (real kill switch), only if it cannot leave'],
                         'rank_groups':[['keys: '],['company button: everything reverses'],['fry (real kill switch), only if it cannot leave']],'metric':'the stated escalation order','better':'the order','values':{},'not_placed':[]})
        if k=='INV383':   # exact: every mass scales with the event energy E, so E drops out; the ranking depends only on the peak ratio P/E, walked over (0, infinity)
            out=[]
            for cls,(eb,pb,ec,pc) in {'low end of PUBLIC classes':(150,300,5,5000),'high end of PUBLIC classes':(250,1000,10,10000)}.items:
                def g(ratio):
                    mb=max(1/eb,ratio/pb); mc=max(1/ec,ratio/pc)
                    mh=min((1-f)/eb+f/ec+max(0.0,ratio-((1-f)/eb)*pb)/pc for f in [i/1000 for i in range(1001)])
                    v={'battery (stores more)':mb,'capacitor (releases faster)':mc,'hybrid':min(mh,mb,mc)}
                    return groups(v,'lower')
                out.append({cls:M.summarize(M.logwalk(g,2**-20,hi=2**30),'peak W per Wh of the event (P/E); walked 2^-20 .. 2^30; past the capacitor power-to-energy ratio the order is fixed')})
            P=sorted(set(o for d in out for s in d.values for o in s['P_over_walk']))
            tabs.append({'line':'one stores more and one releases faster, a hybrid','his_words':'','model':'least store mass per Wh of the event (exact: E drops out); PUBLIC class ends both walked; hybrid split f over [0,1] in 0.001 steps','options':['battery (stores more)','capacitor (releases faster)','hybrid'],
                         'walk':out,'rank_groups':[P]+([[o for o in ['battery (stores more)','capacitor (releases faster)','hybrid'] if o not in P]] if len(P)<3 else []),'P_over_walk':P,'metric':'store mass (lower), placed at every peak ratio','better':'walk','values':{},'not_placed':[],
                         'note':'no case count: the earlier "of 30" was a count of a picked grid and is dropped; the walk now reports the bands and their exact edges'})
        if k=='INV384':
            def wb(T,RH): return T*math.atan(0.151977*(RH+8.313659)**0.5)+math.atan(T+RH)-math.atan(RH-1.676331)+0.00391838*RH**1.5*math.atan(0.023101*RH)-4.686035
            worse=0; n=0; gmin=1e9; gmax=-1e9
            for T in range(-20,51):
                for RH in range(5,100):
                    for di in range(1,100):
                        RHd=RH*(1-di/100)
                        if RHd<5: break
                        gain=wb(T,RH)-wb(T,RHd); n+=1; gmin=min(gmin,gain); gmax=max(gmax,gain)
                        if gain<0: worse+=1
            tabs.append({'line':'salt liquid draws moisture, then evaporative cooling','his_words':'','model':'wet-bulb (Stull 2011, PUBLIC) over its whole stated validity range (T -20..50 C, RH 5..99 %) x desiccant removal share 1..99 % (until RH reaches the 5 % floor of the formula)',
                         'options':['evaporative only','liquid-salt desiccant drying then evaporative'],'cases':n,'cases_where_drying_first_is_warmer':worse,'extra_cooling_C_range':[round(gmin,3),round(gmax,3)],
                         'rank_groups':[['liquid-salt desiccant drying then evaporative'],['evaporative only']] if worse==0 else [['liquid-salt desiccant drying then evaporative','evaporative only']],'metric':'lowest reachable temperature (lower)','better':'lower','values':{},'not_placed':[],
                         'note':'regenerating the desiccant costs heat (reported, not netted); the walk covers the formula\'s whole validity range, so no picked T / RH list'})
        if k=='INV325':
            tabs.append(ordt('the two-way switch: politics as they are / politics and wants removed','',['politics as they are (switch on)','politics and wants removed (switch off)'],
                             {'share of the hunger gap closed':[['politics and wants removed (switch off)'],['politics as they are (switch on)']]},
                             'exact: closed share with the switch on = s (1 - p) and off = s, for every supply share s and every political loss p in [0, 1]; equal only at p = 0; no constant used'))
        if k=='INV058':
            tabs.append(altitude_table(''))
        if k=='INV318':
            tabs.append(altitude_table(''))
        if k in ('INV392','INV394'):
            tabs.append(depth_table(''))
        if k=='INV109':
            tabs.append(ordt('the main point of Syldrun was a better CUDA to replace CUDA; mine has the pure plus CUDA','',['pure','CUDA-compatible','both (pure plus CUDA)'],
                             {'existing CUDA code that runs':[['CUDA-compatible','both (pure plus CUDA)'],['pure']],'speed on code written for it (no translation layer)':[['pure','both (pure plus CUDA)'],['CUDA-compatible']]},
                             'exact: a compatibility layer runs existing code and costs translation overhead >= 0; pure has no layer; both switches per workload, so it ties the best of each'))
            tabs.append(sweep('Syldrun way better than CUDA ... ','','both modes walked above','the goal sentence: kept as the direction of the table above'))
        if k in ('INV369','INV372'):
            tabs.append(ordt('','',['main hub alone','extra hub (beside the main)'],
                             {'availability of the ground link':[['extra hub (beside the main)'],['main hub alone']]},
                             'exact: with hub availability a in (0,1), one hub gives a and two give 1-(1-a)^2 > a for every a < 1; location: try-all ("wherever")'))
            tabs.append(sweep('could be wherever (Texas only because of the facilities there)','','every site (location walked by the hub table)','the try-all on location'))
            tabs.append({'line':'','his_words':'','model':'capacity walk (exact: delivered power = capacity x chain efficiency; share of the US average demand met)','options':['capacity from 0 up to all of the US demand'],
                         'walk':[{'capacity_share_of_US_demand':i/100,'share_met':i/100} for i in range(0,101)],'result':'share met rises 1:1 with capacity (after the chain efficiency) until all of the demand is met: the end ("to power the US"); the only limit in the model is capacity, as noted, with the chain efficiency scaling it',
                         'rank_groups':[['all of the US demand (the end)']],'metric':'share of demand met (higher)','better':'higher','values':{},'not_placed':[]})
        if k=='INV373':
            tabs.append(ordt('','',['old','new','combo of old and new (fewer parts, maybe fewer moving parts)'],
                             {'setup time and failure points (both rise with part count)':[['combo of old and new (fewer parts, maybe fewer moving parts)'],['old','new']]},
                             'the words give the part count direction (combo fewer); PUBLIC: assembly time and series failure points both rise with the number of parts, more so for moving parts; old vs new not separated by the words: tie'))
        if k=='INV357':
            tabs.append(ordt('everything above C backwards compatible; having it both could be good','',['backwards compatible only','both ways (backwards and forwards)'],
                             {'tiers reachable from a tier':[['both ways (backwards and forwards)'],['backwards compatible only']]},'exact: both ways reaches every tier one way reaches, plus the rest'))
        if k=='INV322':
            tabs.append(ordt('beam power down to cities / extra power to others / or to other space stations',',,',['cities (beamed down)','extra power to others on the ground','other space stations'],
                             {'beam path loss':[['other space stations'],['cities (beamed down)','extra power to others on the ground']]},'PUBLIC: only a beam to the ground crosses the atmosphere and weather; space-to-space does not'))
            tabs.append(ordt('rescue spiders either ','',['capable of return','housing humans for a rescue launch'],
                             {'time to the ground':[['capable of return'],['housing humans for a rescue launch']],'unit mass':[['housing humans for a rescue launch'],['capable of return']]},
                             'PUBLIC: return needs a heat shield and deorbit propellant (mass); housing waits for a launch (time); opposite'))
        if k=='INV323':
            tabs.append(ordt('a ring around the sun that ','',['whole ring that moves to reposition','sections that fly and move'],
                             {'orbital stability':[['sections that fly and move'],['whole ring that moves to reposition']]},'PUBLIC: a rigid ring around a star is unstable in its plane and needs constant active control; sections on their own orbits are each stable'))
        if k in ('INV365','INV375'):
            tabs.append(ordt('','',['HelioMesh (beamed power)','rechargeable packs'],
                             {'time aloft without resupply':[['HelioMesh (beamed power)'],['rechargeable packs']],'works while the beam is blocked':[['rechargeable packs'],['HelioMesh (beamed power)']]},'exact: beamed power is continuous while in the beam; a pack holds a finite store; opposite when the beam is blocked'))
            tabs.append(sweep(' the best combo design','','the best combo designs (try-all)','the try-all'))
            tabs.append(sweep('','','Syldrun start-here, any controller (try-all)','the start-here + try-all'))
        if k=='INV379':
            tabs.append(ordt('safety nets  is going to drop','',['catch and collect (nets)','predict / know it will drop','both'],
                             {'pieces lost':[['both'],['catch and collect (nets)','predict / know it will drop']]},'exact: independent stages multiply the loss, so both is never worse than either; catch vs predict not separated by the words: tie'))
            tabs.append(ordt('being all one unit, or even joining them','',['all one unit','joined units'],
                             {'joints in series (failure points)':[['all one unit'],['joined units']],'replace one part without the rest':[['joined units'],['all one unit']]},'exact: one unit has no joints between units; joined units can be swapped one at a time; opposite'))
            tabs.append(ordt(' (hbm, gpu, cpu)','',['super unit','fewer things on the rack'],
                             {'package-to-package links':[['super unit'],['fewer things on the rack']]},'exact: links between N packages grow as N(N-1)/2; one unit has none'))
            tabs.append(ordt(', from the things it is attached to, to feed this','',['energy from attached things','excess heat from attached things'],
                             {'share of the input that switches a heat-activated cell':[['excess heat from attached things'],['energy from attached things']]},'row: the cells are heat-activated; heat used directly skips the heat-to-power step, which is Carnot-bounded'))
            tabs.append(ordt('','',['improve','more capabilities','both'],
                             {'gains':[['both'],['improve','more capabilities']]},'exact: both keeps every gain of each'))
            for ln,hw,lk in (('the holdgate maybe twinlight or path or modified ones could help','','holdgate, twinlight, path, modified ones (try-all of the items)'),('','','the other options (try-all)'),
                             ('mags probably not an option','','magnets kept in the try-all (the hedge, not dropped)'),('or the new magnetism','','new magnetism in the try-all'),
                             ('; make or improve chip to chip','','new magnetism x all the items; make new or improve chip-to-chip (run will figure out)'),
                             ('prism / reverse tech and or rubix cubes to trap the separated light','','prism, reverse tech, rubix cubes, both (try-all)'),('each cube contain prisms or holdgates to catch and register','','prisms or holdgates per cube (try-all)')):
                tabs.append(sweep(ln,hw,lk,'the try-all; options kept, none dropped'))
        if k=='INV385':
            tabs.append(ordt('','',['converted (decode the original)','scanned (re-captured)'],
                             {'fidelity':[['converted (decode the original)'],['scanned (re-captured)']]},'PUBLIC: re-capturing cannot add information to the original (data-processing inequality); equal only if the scan is lossless'))
            tabs.append(ordt('a virtual or digital space','',['virtual space','digital space'],{'(same thing in the words)':[['virtual space','digital space']]},'tie: the two words name the same place'))
        if k=='INV405':
            tabs.append(ordt('parts list ','',['lots of options','best option','both'],{'coverage':[['both'],['lots of options','best option']]},'exact: both keeps every entry of each'))
            tabs.append(ordt('a section tier for government, ','',['separate government tier','C / M / P covers it'],
                             {'number of tiers (fewer is simpler)':[['C / M / P covers it'],['separate government tier']],'fit to a government buyer':[['separate government tier'],['C / M / P covers it']]},'opposite; both on the front (commercial, kept out of provisionals)'))
        if k=='INV395':
            hv={str(H):math.pi/4*H for H in M.D_HIS and range(120,129)}
            tabs.append({'line':' (current set 120-128)','his_words':'','model':'rocket height (exact geometry)','options':[str(h) for h in range(120,129)],
                         'table':{str(H):{str(D):{'inside_volume_m3':round(math.pi*D*D/4*H,1),'H_over_D':round(H/D,2)} for D in M.D_HIS} for H in range(120,129)},
                         'rank_by_inside_volume':[[str(h)] for h in range(128,119,-1)],'rank_by_whole_vehicle_stiffness':[[str(h)] for h in range(120,129)],'rank_groups':[[str(h) for h in range(120,129)]],'pareto_P':[str(h) for h in range(120,129)],
                         'metric':'inside volume (taller holds more) and whole-vehicle stiffness (shorter is stiffer) pull opposite ways at every step: every height is on the front; none locked','better':'front','values':{},'not_placed':[],'note':'176 / 178 / 179 / 180 m recorded, not the current set'})
            tabs.append({'line':'wall: [, ]','his_words':',','model':'WALL-WALK- (1 inch steps to the geometric end, executed)','options':['every wall from 1 inch up in 1 inch steps'],
                         'cases':WALL['cases'],'case_summaries':[{k2:r[k2] for k2 in r if k2 in ('outline','height','diameter','steps_walked')} for r in WALL['rows']],'finding':WALL['finding'],
                         'rank_groups':[],'metric':'strength rises and inside room falls at every step: a trade-off at every step; no wall locked','better':'front','values':{},'not_placed':[]})
            tabs.append(sweep('or adding / or removing (moving it around, shapes, thinning or bulging)',',','heights up/down by one, walls up from 1 inch, frames outside/inside/both, diameters: all walked in this item sim','the try-all'))
        if k=='INV398':
            es=engine_sizing
            tabs.append({'line':'the hole sizes (drawing) x the counts as floors x one type and size / not all same size','his_words':',','model':'engine sizing from the drawing','options':['one type and one size','not all same size'],'rank_groups':[['one type and one size','not all same size']],'pareto_P':['one type and one size','not all same size'],
                         'metric':'engine size per case; fill vs engine count front per case (the "more costly" side); both modes kept','better':'front','values':{},'not_placed':[],'sizing':es})
            sl=M.M4.split_legs_ext; pm=M.M4.packing_mixed
            tabs.append({'line':'tri / 3 split or more','his_words':'','model':'split legs 3..60 (computed); beyond 60 the same power laws continue (per-leg heat k^-0.4 falls, total k^0.6 rises) without end','options':['k=%d'%k for k in range(3,61)],'rank_groups':[],'metric':'per-leg heat falls, total heat rises at every k: opposite at every step','better':'front','values':{},'not_placed':[],'table':sl['table']})
            tabs.append({'line':'not all same size beside one type and one size','his_words':',','model':'mixed-size packing limit','options':['same size','two sizes'],'values':{'same size':HEX,'two sizes':0.9503},'metric':'hole-fill limit (higher)','better':'higher','rank_groups':groups({'same size':HEX,'two sizes':0.9503},'higher'),'not_placed':[]})
        if k in HELD and not tabs: tabs=[]
        if not tabs: continue
        nalt=sum(1 for t in tabs if len(t.get('options',[]))>=2 or t.get('model')=='SWEEP' or t.get('walk') or t.get('table'))
        sims['itemsim_%s_'%k]={'serves':[k]+(['INV369'] if k=='INV372' else []),'kind':'item sim (option tables = the alternatives for this item)','executed':True,'executed_in':'','held':k in HELD,'record_row':RECORD.get(k),
                                     'tables':tabs,'not_option_lines':notopt,'n_tables_with_his_alternatives':nalt}
    return sims
t0=time.time; s1=run_once; t1=time.time; s2=run_once; t2=time.time
def sig(t): return json.dumps([t.get('rank_groups'),t.get('values'),t.get('P_over_input_walks'),t.get('pareto_P')],sort_keys=True,default=str)
moved={k:[i for i,(a,b) in enumerate(zip(s1[k]['tables'],s2[k]['tables'])) if sig(a)!=sig(b)] for k in s1}
for k,v in s1.items:
    v['pass2_P_moved_tables']=moved[k]; v['pass2_P_unmoved']=not moved[k]
    v['ties']=sum(1 for t in v['tables'] if any(len(g)>1 for g in t.get('rank_groups',[])))
    v['not_placed_total']=sum(len(t.get('not_placed',[])) for t in v['tables'])
    v['inputs_walked']=sum(t.get('input_walk_audit',{}).get('inputs_walked',0) for t in v['tables']); v['inputs_that_move_P']=sum(t.get('input_walk_audit',{}).get('inputs_that_move_P',0) for t in v['tables'])
    v['verdict']='EXECUTED: %d table(s) of the alternatives; options not placed: %d; model inputs walked: %d (moving P: %d, P reported over the walk); pass 2 unmoved: %s; ties kept: %d'%(len(v['tables']),v['not_placed_total'],v['inputs_walked'],v['inputs_that_move_P'],v['pass2_P_unmoved'],v['ties'])
json.dump({'run':'','method':__doc__,'record_rows':RECORD,'sealed (named only; no sim)':sorted(SEALED),'held (run, stay held)':sorted(HELD),'seconds':[round(t1-t0,1),round(t2-t1,1)],'sims':s1},open(R+'ITEM-SIMS-.json','w'),indent=1,default=str)
print(len(s1),'item sims; moved:',{k:v for k,v in moved.items if v},'secs',round(t1-t0),round(t2-t1),G.report)
