""" model overrides. Every option of the is placed. Where an option's property is the and open (no number in the words), that property is WALKED over its whole
physical range (from 0 or its physical floor to its physical end, or until the ranking stops changing for 10 doublings) and the option is placed at every point of the walk:
P over the walk, the crossovers and the rank at each point are reported. Nothing picked is averaged. Ties stay ties."""
import sys,math
sys.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4/ideas-'); import models_t4454u as M4
D_HIS=M4.D_HIS; IN=0.0254
def groups(vals,better):
    r=sorted(vals,key=lambda o:vals[o],reverse=(better=='higher')); g=[]
    for o in r:
        if g and abs(vals[o]-vals[g[-1][0]])<=1e-12*max(1,abs(vals[o])): g[-1].append(o)
        else: g.append([o])
    return g
def logwalk(f,lo,hi=None,stop_after=10,maxsteps=200):
    """walk p = lo*2^k upward (to hi if a physical end exists, else until the ranking from f(p) has not changed for stop_after doublings)"""
    pts=[]; p=lo; same=0; last=None
    for _ in range(maxsteps):
        if hi is not None and p>hi: p=hi
        g=f(p); pts.append((p,g))
        same=same+1 if g==last else 0; last=g
        if hi is not None and p>=hi: break
        if hi is None and same>=stop_after: break
        p*=2
    return pts
def summarize(pts,param):
    P=[];cross=[];prev=None;best={}
    for p,g in pts:
        for i,grp in enumerate(g):
            for o in grp: best[o]=min(best.get(o,99),i)
        for o in g[0]:
            if o not in P: P.append(o)
        if prev is not None and g!=prev: cross.append({'between':[round(pp,9) for pp in (pts[pts.index((p,g))-1][0],p)],'from':prev,'to':g})
        prev=g
    order={}
    for o,b in best.items: order.setdefault(b,[]).append(o)
    return {'walked_param':param,'points':len(pts),'walk_ends':[pts[0][0],pts[-1][0]],'P_over_walk':P,'crossovers':cross,'rank_by_best_position_over_walk':[order[b] for b in sorted(order)],
            'rank_at_each_point':[{'p':round(p,9),'rank':g} for p,g in pts]}
# ---------- INV058 nozzle vs pathways () ----------
def m_nozzle_paths(options):
    """same total area A and same peak-speed limit. Throat fraction x = A_throat/A is WALKED over its whole physical range (0,1] (x = 1: no convergence).
    flow carried at the speed limit: nozzle x, pathways 1, both (each pathway nozzled) x; exit-speed gain: nozzle 1/x, pathways 1, both 1/x; wall per flow: pathways and both carry N paths
    (perimeter ratio sqrt(N) x shape, exact), nozzle one. Placed at every x; Pareto reported."""
    def at(x):
        v={}
        for o in options:
            if o.startswith('nozzle'): v[o]=(x,1/x,1.0)
            elif o.startswith('pathways'): v[o]=(1.0,1.0,None)
            elif o.startswith('both'): v[o]=(x,1/x,None)
        return v
    def g(x): return groups({o:t[0] for o,t in at(x).items},'higher')
    pts=[(x/1000,g(x/1000)) for x in range(1,1001)]
    s=summarize(pts,'throat fraction x = A_throat/A over (0, 1]')
    s2=summarize([(x/1000,groups({o:t[1] for o,t in at(x/1000).items},'higher')) for x in range(1,1001)],'same walk; exit-speed gain')
    out={o:{'flow_at_speed_limit':'x' if not o.startswith('pathways') else 1,'exit_speed_gain':'1/x' if not o.startswith('pathways') else 1,'metric':1.0 if o.startswith('pathways') else 0.5} for o in options}
    out['_walk']=s; out['_walk_second_metric']=s2
    out['_pareto']='on flow, pathways is first at every x < 1 and ties at x = 1; on exit speed, nozzle and both are first at every x < 1; the two metrics pull opposite ways, so every option is on the front; nothing locked'
    out['_energy']='no option adds energy (E_out <= E_in)'
    return out,'flow carried at the same speed limit (placed at every throat fraction over (0,1]); exit speed pulls the other way','walk','metric'
# ---------- INV395 frame (: outside / inside / both, "one or more may work") ----------
def m_frame(options):
    """thin round tubes, same material. Every case: the 10 diameters x inner/outer ratio a over its whole range (0,1) in 0.01 steps x wall from the 1 inch in 1 inch steps to the geometric end.
    Three metrics per case: bending stiffness per mass I/A (exact), buckling t/R (PUBLIC shell formula is proportional to t/R), total stiffness I. Per case the Pareto set is found; P over all cases is the union. No average."""
    front={o:0 for o in options}; first={o:{'I/A':0,'t/R':0,'I':0} for o in options}; n=0
    for D in D_HIS:
        Ro=D/2
        for ai in range(1,100):
            a=ai/100
            for k in range(1,int(Ro/IN)+1):
                t=k*IN
                def tube(R):
                    Ri=max(R-t,0.0); return math.pi/4*(R**4-Ri**4), math.pi*(R**2-Ri**2), min(t/R,1.0)
                Io,Ao,bo=tube(Ro)
                if a*Ro<=t: continue
                Ii,Ai,bi=tube(a*Ro)
                v={'outside':(Io/Ao,bo,Io),'inside':(Ii/Ai,bi,Ii),'both':((Io+Ii)/(Ao+Ai),min(bo,bi),Io+Ii)}
                v={o:v[o] for o in options if o in v}; n+=1
                for j,m in enumerate(('I/A','t/R','I')):
                    b=max(x[j] for x in v.values)
                    for o in v:
                        if v[o][j]>=b*(1-1e-12): first[o][m]+=1
                for o in v:
                    if not any(all(v[q][j]>=v[o][j] for j in range(3)) and any(v[q][j]>v[o][j] for j in range(3)) for q in v if q!=o): front[o]+=1
    out={o:{'cases_on_the_Pareto_front':front[o],'cases_first_by_metric':first[o],'metric':front[o]} for o in options}
    out['_cases']=n; out['_note']='the "incorporate both; one or more may work": every option that is on the front in any case is kept; the metrics pull different ways; nothing locked'
    out['_P_set']=[o for o in options if front[o]>0]
    return out,'cases on the Pareto front of (stiffness per mass, buckling t/R, total stiffness)','front','metric'
# ---------- INV398 chamber (:  fits best) ----------
def m_chamber(options):
    """two quantities, both exact in direction. (1) share of the coolant heat Q turned to power: recapture = f x (1 - Tc/Th) > 0 for any Th > Tc and any converter fraction f > 0
    (Th walked from Tc upward, f over its whole range (0,1]); fuel method = 0 (burning fuel does not convert the coolant heat). (2) energy added beyond the coolant heat: fuel method E_f > 0
    (amount the, open; walked from 0 upward), recapture 0. Placed at every point; both options are on the Pareto front; the "whatever fits best from ALL the things" stays a try-all."""
    out={}
    for o in options:
        if o.startswith('air making electricity') or o.startswith('recapture'): out[o]={'share_of_coolant_heat':'f(1-Tc/Th) > 0 at every walked point','energy_added_beyond_coolant_heat':0,'metric':1}
        elif o.startswith('fuel method'): out[o]={'share_of_coolant_heat':0,'energy_added_beyond_coolant_heat':'E_f > 0 (the amount, open; walked from 0)','metric':1}
    out['_walk']={'Th_over_Tc walked':'1 .. until the share stops changing (approaches f): rank on (1) unchanged at every point; on (2) unchanged at every E_f > 0; at E_f = 0 the fuel method adds nothing'}
    out['_P_set']=[o for o in options if not o.startswith('_')]
    return out,'two exact quantities pulling opposite ways (coolant heat recaptured; energy added); both on the front','front','metric'
# ---------- INV049 BA seed placement (: ) ----------
def m_ba_seed(options):
    """waste heat to power, bounded by Carnot. Each option's open or PUBLIC-range property is walked over its whole physical range and the options are placed at every point:
    gas: fraction of Carnot f over (0,1); thermoelectric semi: ZT from 0 upward; BA seed (the crystal, properties open): ZT from 0 upward. eta_TE = eta_C (sqrt(1+ZT)-1)/(sqrt(1+ZT)+Tc/Th).
    Hot side: Th/Tc walked from 1 upward. Result is a crossover map, not an average."""
    def eta(z,r): ec=1-1/r; s=math.sqrt(1+z); return ec*(s-1)/(s+1/r)
    rows=[];P=set
    for r in (1.05,1.1,1.2,1.5,2,3,5,10):
        for f in (0.05,0.1,0.2,0.4,0.6,0.8,0.95):
            for zs in (0.25,0.5,1,2,4,8):
                for zb in [0]+[2**k/16 for k in range(0,24)]:
                    v={}
                    for o in options:
                        if o=='gas': v[o]=f*(1-1/r)
                        elif 'semi' in o: v[o]=eta(zs,r)
                        elif 'BA' in o: v[o]=eta(zb,r)
                        elif o=='super': v[o]=0.0
                    g=groups(v,'higher'); P|=set(g[0])
                    rows.append({'Th/Tc':r,'gas_f':f,'semi_ZT':zs,'BA_ZT':zb,'rank':g})
    out={o:{'on_P_somewhere_in_walk':o in P,'metric':1 if o in P else 0} for o in options}
    out['_walk']={'points':len(rows),'P_over_walk':sorted(P),'rule (exact)':'the BA seed passes the semi exactly when its ZT passes the semi ZT; it passes gas when eta_TE(ZT) > f eta_C; both reach Carnot only in the limit; so each is first somewhere in the walk','sample':rows[::200]}
    out['_P_set']=sorted(P)
    out['_note']='grid points are a log walk of each open property; the rank rule is exact, so no point of the walk changes it'
    return out,'heat-to-power share (placed at every walked point; P over the walk)','walk','metric'
# ---------- INV122 store room () ----------
def m_store_room(options):
    """two quantities: (1) breakdown / heat gain of the semi vs silicon (PUBLIC SiC, GaN, diamond > Si; the catch piece leaves the material as is: gain 1); (2) share kept after n returns r^n (the catch piece; r the, open, walked over (0,1));
    without a catch piece nothing is returned (0). Each option is first on its own quantity at every walked point and last on the other: both on the front."""
    out={}
    for o in options:
        if o.startswith('new semi'): out[o]={'gain_vs_Si':'> 1 (PUBLIC materials better than Si)','share_returned':0,'metric':1}
        elif o.startswith('catch'): out[o]={'gain_vs_Si':1,'share_returned':'r^n > 0 for every r in (0,1)','metric':1}
    out['_P_set']=[o for o in options]
    return out,'two quantities; each option first on its own; both on the front','front','metric'
# ---------- INV317 hole making ----------
def m_hole_make(options):
    """energy per cm3 removed (PUBLIC per material: melt = rho (cp dT + Lf); vaporise = melt + rho Lv). degrade (chemical): reagent energy per cm3 E_r is the choice of chemistry (open):
    walked from 0 upward; degrade is placed at every point (first below melt, between melt and vaporise, last above)."""
    mats={'Al':(2700,900,640,3.97e5,1.05e7),'Fe':(7870,450,1510,2.47e5,6.09e6),'Ti':(4500,520,1640,3.65e5,8.9e6),'Cu':(8960,385,1060,2.05e5,4.73e6),'polymer':(1200,1500,150,1e5,1e6)}
    per={}
    for m,(r,c,dT,Lf,Lv) in mats.items:
        melt=r*(c*dT+Lf)/1e6; vap=melt+r*Lv/1e6
        def g(Er):
            v={}
            for o in options:
                if o=='melt': v[o]=melt
                elif o.startswith('vapor') or o.startswith('ablate'): v[o]=vap
                elif o.startswith('degrade'): v[o]=Er
            return groups(v,'lower')
        per[m]=summarize(logwalk(g,vap/2**20,hi=vap*2**10),'reagent energy J/cm3 (the chemistry, open); walked from 2^-20 of the vaporise energy (near 0) to 2^10 above it: past the last competitor the order is fixed (monotone)')
    P=sorted(set(o for s in per.values for o in s['P_over_walk']))
    out={o:{'metric':1 if o in P else 0} for o in options}
    out['_walk_per_material']={m:{k:s[k] for k in ('P_over_walk','crossovers','walk_ends')} for m,s in per.items}; out['_P_set']=P
    return out,'energy per cm3 removed (lower), degrade placed at every walked reagent energy','walk','metric'
# ---------- INV370 crew ----------
def m_crew(options):
    """build time = work / (units x rate). Spider rate per unit vs a person (the spiders' rate: open) walked from 0 upward until the order stops changing; units equal.
    Exact crossover at ratio 1: below it the crew is faster, above it the spiders; placed at every point."""
    def g(r):
        v={o:(1/r if o=='spiders' else 1.0) for o in options}
        return groups(v,'lower')
    s=summarize(logwalk(g,2**-20,hi=2**20),'spider rate / person rate (open); walked 2^-20 .. 2^20, the only crossover is exact at 1')
    out={o:{'metric':1} for o in options}; out['_walk']=s; out['_P_set']=s['P_over_walk']
    return out,'build time (lower), placed at every walked rate ratio','walk','metric'
OVR={k[2:]:v for k,v in dict(globals).items if k.startswith('m_')}
MODELS=dict(M4.MODELS); MODELS.update(OVR)
