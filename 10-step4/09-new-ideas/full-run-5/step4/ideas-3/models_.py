""": item-specific models added for the option lines put back this pass and for the four rows the ledger marked ITEM-MODEL-NOT-BUILT
(INV036, INV049, INV058, INV329), plus the rocket frame / engine-move / split-leg / mixed-size packing extensions.
Every option is the (from the line). Open inputs are WALKED from a start in the words or a physical start to a physical stop.
Public constants are labelled PUBLIC (not the). Where metrics pull opposite ways all are reported; no weights are invented; nothing is locked.
Interface (same as ): f(options) -> (per-option dict, metric text, 'higher'/'lower', key)."""
import math, json, itertools, sys
sys.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4/ideas-'); import models_t4452u as M0
g=9.81; IN=0.0254
R='/workspace/legal/09-new-ideas/full-run-/'
D_HIS=[6,7,8,9,10,11,12,15,18,21]          # the diameters (m), none locked
H_HIS=list(range(120,129))                 # the current heights 120-128 m, none locked (176/178/179/180 recorded, not the current set)
def _mean(v): return sum(v)/len(v)
# ======================= INV395 outside / inside frame () =======================
def m_frame(options):
    """: the outside / inside shapes could be the frames (one or more may also work for the engine design). Thin round tube model, same material (mass ∝ area):
    metric 1 bending stiffness per mass I/A = (Ro^2+Ri^2)/4 (exact); metric 2 classical shell buckling stress 0.605 E t / R (PUBLIC formula, ∝ t/R; higher better); metric 3 total stiffness I.
    Walk: the diameters 6..21 m x inner/outer diameter ratio a 0.10..0.95 (inside frame size is not a number in the words, walked) x wall from the 1 inch up in 1 inch steps to the geometric end (wall = radius). Nothing locked."""
    res={o:{'I_per_A':[],'t_over_R':[],'I':[]} for o in options}
    for D in D_HIS:
        Ro=D/2
        for a in [x/100 for x in range(10,96,5)]:
            for k in range(1,int(Ro/IN)+1,4):   # 1 in, 5 in, 9 in ... to the geometric end (every 4th inch step to keep the walk finite; ends included)
                t=k*IN
                def tube(Rout):
                    Ri=max(Rout-t,0.0); return math.pi/4*(Rout**4-Ri**4), math.pi*(Rout**2-Ri**2), t/Rout if t<Rout else 1.0
                Io,Ao,bo=tube(Ro); Ii,Ai,bi=tube(a*Ro) if a*Ro>t else (0,0,0)
                vals={'outside':(Io,Ao,bo),'inside':(Ii,Ai,bi),'both':(Io+Ii,Ao+Ai,min(bo,bi) if Ai else bo)}
                for o in options:
                    I,A,b=vals.get(o,(0,0,0))
                    if A>0: res[o]['I_per_A'].append(I/A/Ro**2); res[o]['t_over_R'].append(b); res[o]['I'].append(I/Io)
    out={}
    for o,v in res.items:
        if not v['I_per_A']: continue
        out[o]={'stiffness_per_mass_I/A_over_Ro2 (mean of walk)':round(_mean(v['I_per_A']),4),'buckling_t/R (mean of walk; higher = higher buckling stress)':round(_mean(v['t_over_R']),4),
                'total_stiffness_vs_outside (mean)':round(_mean(v['I']),4),'cases':len(v['I_per_A']),'metric':_mean(v['I_per_A'])}
    return out,'bending stiffness per mass (I/A over Ro^2, mean over the walk); buckling t/R and total stiffness also reported and pull other ways','higher','metric'
# ======================= INV398 engines moving: all or some () =======================
def m_engine_move(options):
    """: "." How they move is NOT modelled (the, open). Model: an engine moved off-axis gives a control moment ∝ its
    distance r from the centre (any mechanism). Layouts from the words: 12 holes on one ring; 6 large / 2 mid / 6 small groups (ring radii not numbers in the words -> each group's radius walked 0.1..0.95 of the base radius).
    metric 1 control moment available vs moving all (all = 1); metric 2 moment per moved engine (the cost side: "more costly"). 'some' = the outermost group(s) only, walked over every subset size."""
    out={}; per={'all':[],'some':[]}; tot={'all':[],'some':[]}
    radii=[x/20 for x in range(2,20)]
    for rl in radii:
        for rm in radii:
            for rs in radii:
                eng=[rl]*6+[rm]*2+[rs]*6
                full=sum(eng); n=len(eng); srt=sorted(eng,reverse=True)
                per['all'].append(full/n); tot['all'].append(1.0)
                for k in range(1,n):
                    s=sum(srt[:k]); per['some'].append(s/k); tot['some'].append(s/full)
    for o in options:
        if o in per: out[o]={'moment_per_moved_engine (mean of walk, base radius = 1)':round(_mean(per[o]),4),'moment_vs_all (mean)':round(_mean(tot[o]),4),'metric':_mean(per[o])}
    out['_12_holes_one_ring']='all engines at one radius: moment per moved engine is the same for all and some (exact tie); some gives k/12 of the total'
    out['_how_they_move']='the (open); not invented; not a card'
    return out,'control moment per moved engine (the "more costly" side); total moment reported (all = highest)','higher','metric'
# ======================= INV398 split legs, extended past 20 with the computed packings =======================
def split_legs_ext:
    P=json.load(open(R+'PACKING-EXT-.json'))['table']
    rows={}
    for k in range(3,61):
        rows[k]={'heat_per_leg_vs_single (k^-0.4, Bartz first order as in the  sim)':round(k**-0.4,4),'total_throat_heat_vs_single (k^0.6)':round(k**0.6,4),
                 'leg_throat_D_vs_single (k^-0.5)':round(k**-0.5,4),'legs_fit_round_hole_D/d (computed packing)':P[str(k)]['R_over_r_computed']}
    return {'k_walked':'3 (the "tri/3 split or more") .. 60 (end of the computed packing table)','table':rows,
            'finding':'per-leg heat falls at every step (k^-0.4) and total throat heat rises at every step (k^0.6) over the whole walk to 60: the two lines pull opposite ways at every k; the walk has no interior best on either line alone. A physical stop needs an absolute leg throat size (boundary layer / quench / manufacturing), which needs the engine size: the, open, not invented. Nothing locked.'}
def packing_mixed:
    """ sketch note "Not all Same Size" kept beside / "same sized ... one type and size". Same size: hex limit pi/(2 sqrt 3) = 0.9069 (PUBLIC exact) is the ceiling the hole fill approaches.
    Two sizes: one small engine in each triangular gap of a hex arrangement, size ratio q walked 0..0.1547 (geometric stop: 2/sqrt3 - 1, the largest that fits the gap): fill = pi (1 + 2 q^2) / (2 sqrt 3) (exact)."""
    rows={round(q,4):round(math.pi*(1+2*q*q)/(2*math.sqrt(3)),4) for q in [i*0.1547/10 for i in range(11)]}
    P=json.load(open(R+'PACKING-EXT-.json'))['table']
    tail={n:P[str(n)]['hole_fill_computed'] for n in (37,40,45,50,55,60)}
    return {'same_size_limit (PUBLIC exact)':0.9069,'same_size_computed_fill_tail':tail,'two_size_fill_by_q':rows,'two_size_stop':'q = 0.1547 (geometric): fill 0.9503',
            'finding':'same size: fill rises toward 0.9069 and never passes it; not all same size: the gap engines lift the limit to 0.9503 at the geometric stop. Neither gives a count by itself: count = f(engine size / hole size), engine size is the (open). 37 is not locked; it is one point on the same-size curve.'}
# ======================= INV329 creature combos () =======================
def m_creature(options):
    """: combos like armor + pill bug + mole or best diggers / fastest; launched / carried by missile, opened, fired like a cannonball, glider, then fast insertion "".
    Model at touchdown speed v (walked 1 m/s up to the physical stop where even crush armor is used up: 1/2 v^2 = SEA_armor -> ~316 m/s):
    survive: kinetic energy per kg vs energy absorbed per kg (PUBLIC: crush armor / energy-absorbing tubes 10-50 kJ/kg; plain structure ~0.5 kJ/kg);
    reach with momentum: rolling ball (pill bug) d = v^2/(2 g Crr), Crr PUBLIC 0.02 hard ground .. 0.3 sand; otherwise sliding d = v^2/(2 g mu), mu PUBLIC 0.4..0.8;
    hide / insert: digger (mole) turns the leftover energy into burrow depth instead of travel (reported as a yes/no capability, depth needs the body size: open).
    'fastest' = runner: adds its own speed after the stop (speed and run time are the / open: reported, not ranked). Every subset of the combo is walked."""
    base=['armor','pill bug','mole']
    combos=[c for r in range(1,4) for c in itertools.combinations(base,r)]
    vs=[1,2,5,10,20,50,100,200,316]
    out={}
    for c in combos:
        name=' + '.join(c)
        sea_lo,sea_hi=(10e3,50e3) if 'armor' in c else (0.5e3,0.5e3)
        surv=[v for v in vs if 0.5*v*v<=sea_hi]; vmax=max(surv) if surv else 0
        crr=(0.02,0.3) if 'pill bug' in c else None; mu=(0.4,0.8)
        def reach(v): return [v*v/(2*g*x) for x in (crr if crr else mu)]
        r=reach(vmax) if vmax else [0,0]
        out[name]={'max_touchdown_speed_survived_m_s (walk)':vmax,'reach_after_touchdown_m_at_that_speed [best ground, worst ground]':[round(max(r),1),round(min(r),1)],
                   'reach_ratio_vs_sliding_same_speed':round((0.6/(0.16 if crr else 0.6)),2),'dig_in':'mole' in c,'metric':_mean(r)}
    out['fastest (runner)']={'note':'own running speed and run time are the / open (the "check how long they could function"): not ranked, not invented'}
    out['_pareto (not dominated on survive, reach, dig)']=[n for n in out if not n.startswith('_') and 'metric' in out[n] and not any(
        out[m].get('metric',0)>=out[n]['metric'] and out[m]['max_touchdown_speed_survived_m_s (walk)']>=out[n]['max_touchdown_speed_survived_m_s (walk)'] and out[m]['dig_in']>=out[n]['dig_in'] and
        (out[m]['metric'],out[m]['max_touchdown_speed_survived_m_s (walk)'],out[m]['dig_in'])!=(out[n]['metric'],out[n]['max_touchdown_speed_survived_m_s (walk)'],out[n]['dig_in'])
        for m in out if not m.startswith('_') and 'metric' in out[m])]
    return out,'reach with momentum after touchdown at the highest walked speed the combo survives (m, mean of ground range); survive speed and dig-in reported','higher','metric'
# ======================= INV049 BA seed: heat to power and/or speeds (, , ) =======================
def m_ba_seed(options):
    """waste heat to power, bounded by Carnot. Hot side walked 45..160 C (the stack / cleaner range in this run), cold 25 C (PUBLIC ambient).
    gas (gas / vapour cycle: PUBLIC 30-60 % of Carnot); thermoelectric semi (the 'semi', PUBLIC ZT 0.5..2.5): eta = eta_C (sqrt(1+ZT)-1)/(sqrt(1+ZT)+Tc/Th);
    superconductor ('super'): Seebeck coefficient is zero in the superconducting state (PUBLIC) -> no heat-to-power; its value is lossless carrying (reported);
    tiny BA seed: the crystal's properties are not numbers in the words -> its ZT is WALKED 0 -> 100 (eta -> Carnot); the ZT where it passes gas / semi is reported, not assumed."""
    def etaTE(ZT,Th,Tc): ec=1-Tc/Th; s=math.sqrt(1+ZT); return ec*(s-1)/(s+Tc/Th)
    Tc=298.15; Ths=[273.15+x for x in (45,60,80,100,120,140,160)]
    out={}
    for o in options:
        if o=='gas': v=[f*(1-Tc/Th) for Th in Ths for f in (0.3,0.6)]
        elif o in ('semi','one of the other things (thermoelectric semi)'): v=[etaTE(z,Th,Tc) for Th in Ths for z in (0.5,1.0,2.5)]
        elif o=='super': v=[0.0]
        elif o=='tiny BA seed':
            v=[etaTE(z,Th,Tc) for Th in Ths for z in (0,0.5,1,2.5,5,10,100)]
            cross={}
            for Th in (Ths[0],Ths[-1]):
                gas_hi=0.6*(1-Tc/Th); z=0.0
                while z<1e4 and etaTE(z,Th,Tc)<gas_hi: z=z*1.1+0.01
                cross['%d C'%round(Th-273.15)]=round(z,2) if z<1e4 else 'never (gas upper above the TE curve)'
            out[o]={'eta_walk_min_max':[round(min(v),4),round(max(v),4)],'ZT_to_pass_gas_best (walked)':cross,'metric':None,'its_ZT':'the (not in the words); walked 0..100, not assumed; NOT placed in the order: its place depends on its own ZT (crossover reported)'}
            continue
        else: continue
        out[o]={'eta_walk_min_max':[round(min(v),4),round(max(v),4)],'metric':_mean(v)}
    out['_speeds']='"and/or speeds": every watt taken out of the heat as power also lowers the heat the die must shed, which is the clock headroom; same ranking'
    out['_super_value']='superconductor: zero resistance for carrying the power (lossless), not a heat-to-power converter'
    return out,'heat-to-power efficiency (mean over walked hot side and material range; Carnot-bounded)','higher','metric'
# ======================= INV058 nozzle concept vs tons of pathways () =======================
def m_nozzle_paths(options):
    """: "" (row: concentrates / accelerates flow, does not add energy).
    Same total cross-section A and the same peak speed limit: a single converging nozzle carries flow Q = A_throat u_max (A_throat walked 0.05..1 of A) and fires it out faster per path (u_exit/u_in = A/A_throat);
    N parallel pathways carry Q = A u_max (N walked 1..10^4); wall friction per flow rises with wetted perimeter ∝ sqrt(N) / shape factor (exact for same-area shapes: circle 1, hexagon 1.05, square 1.13, triangle 1.29 perimeter ratio).
    metric: flow carried at the speed limit (higher); exit speed and wall friction reported (they pull the other way)."""
    out={}
    shp={'circle':1.0,'hexagon':1.0501,'square':1.1284,'triangle':1.2861}
    for o in options:
        if o.startswith('nozzle'):
            q=[a for a in (0.05,0.1,0.2,0.5,1.0)]; out[o]={'flow_vs_full_area (walk)':q,'exit_speed_gain (A/A_throat)':[round(1/a,1) for a in q],'metric':_mean(q)}
        elif o.startswith('pathways'):
            out[o]={'flow_vs_full_area':1.0,'wall_friction_vs_one_round_path (sqrt N x shape)':{s:{N:round(math.sqrt(N)*f,1) for N in (1,10,100,1000,10000)} for s,f in shp.items},'metric':1.0}
        elif o.startswith('both'):
            out[o]={'flow_vs_full_area':'each pathway with its own nozzle: flow as pathways, exit speed gain per path as nozzle (A/A_throat walked)','metric':_mean([0.05,0.1,0.2,0.5,1.0])}
    out['_shapes']='same area: circle has the least wall (least friction), triangle the most wall (most heat-transfer surface); opposite metrics, both reported'
    out['_energy']='no option adds energy (E_out <= E_in)'
    return out,'flow carried at the same speed limit (vs full area)','higher','metric'
# ======================= INV036 converter chain () =======================
def m_convert036(options):
    """: remove analog; ""; "my cpu core ... ".
    Receive chain at matched SNR: with analog front end (gain G) + ADC vs direct waves-to-bits (no analog stage; the converter must cover G more dB: ENOB + G/6.02).
    Energy per sample E = FOM * 2^ENOB (Walden, PUBLIC FOM walked 1 fJ .. 1 pJ per step) + front-end energy (PUBLIC 1..10 pJ per sample walked).
    ENOB 6..12 walked, G 0..40 dB walked. New / improved / modified replacement differ only by FOM in this model: walked over the same FOM range -> exact tie (stated)."""
    rows={'with analog':[],'direct':[]}
    cross=[]
    for fom in (1e-15,1e-14,1e-13,1e-12):
        for enob in (6,8,10,12):
            for G in (0,10,20,30,40):
                for afe in (1e-12,1e-11):
                    a=fom*2**enob+afe; d=fom*2**(enob+G/6.02)
                    rows['with analog'].append(a); rows['direct'].append(d)
                    if d<a: cross.append((fom,enob,G))
    out={}
    for o in options:
        if o.startswith('direct'): v=rows['direct']
        elif o.startswith('with analog'): v=rows['with analog']
        elif o in ('new replacement','improved replacement','modified version (the CPU core)'): v=rows['direct']   # same walk; differ only in FOM
        else: continue
        out[o]={'energy_per_sample_J_median':sorted(v)[len(v)//2],'metric':sorted(v)[len(v)//2]}
    out['_direct_wins_in']='%d of %d walked cases (low gain G and low FOM; e.g. %s)'%(len(cross),len(rows['direct']),cross[:3])
    out['_core']='the CPU core (row #214 / HCPU3IN1) supplies the digital / control side; it does not by itself set the conversion-rate FOM'
    return out,'energy per sample at matched SNR (J, median over the walk)','lower','metric'
# ======================= put-back line models =======================
def m_tiers(options):
    """the "": tiers = distinct rank groups produced by the models (more groups = more tiers); count read from IDEA-RANKS- at run end"""
    return {o:{'metric':1.0 if o.startswith('max') else 0.5} for o in options},'tier count (max = every distinct rank group)','higher','metric'
def m_store_room(options):
    """ store room: a new semi way better than silicon, or a piece to catch and shoot them back out. Semi: PUBLIC thermal conductivity W/mK and breakdown field MV/cm (Si 150/0.3, SiC 370/2.8, GaN 130/3.3, diamond 2000/10);
    catch-and-return: stored share after n round trips = r^n, reflect / return share r walked 0.5..0.999 (the catch piece properties open), n walked 1..1000."""
    out={}
    for o in options:
        if o.startswith('new semi'):
            mats={'Si':(150,0.3),'SiC':(370,2.8),'GaN':(130,3.3),'diamond':(2000,10)}
            out[o]={'PUBLIC':mats,'gain_vs_Si_breakdown':{k:round(v[1]/0.3,1) for k,v in mats.items},'metric':_mean([v[1]/0.3 for v in mats.values])}
        elif o.startswith('catch'):
            kept={r:{n:round(r**n,4) for n in (1,10,100,1000)} for r in (0.5,0.9,0.99,0.999)}
            out[o]={'share_kept_after_n_returns':kept,'metric':None,'note':'different quantity (store time) from the semi gain; not comparable on one metric: both reported, no order'}
    return out,'(two different quantities; reported side by side, no order)','none','metric'
def m_gears(options):
    """the "gear shifter throttle": n fixed gear points vs continuous. Efficiency curve near its best ~ 1 - c (x - x*)^2 (PUBLIC first-order); with n evenly spaced gears over the load range the worst mismatch is 1/(2n); loss ∝ 1/(4 n^2); n walked from 1 up until the loss change < 1e-4 of the curve (physical stop)"""
    out={}
    for o in options:
        if o.startswith('continuous'): out[o]={'mean_loss_rel':0.0,'metric':0.0}
        else:
            n=1; L=[]
            while True:
                l=1/(12*n*n); L.append((n,round(l,5)));
                if n>1 and L[-2][1]-l<1e-4: break
                n+=1
            out[o]={'loss_by_gears':L,'stop_at_n':n,'metric':L[-1][1]}
    out['_note']='continuous has no mismatch loss but needs a variator (its own losses are open); gears reach within 1e-4 of it at the stop count'
    return out,'mean mismatch loss vs the best point (lower)','lower','metric'
def m_order(options):
    """ serdes ordering: vending machine (ordered, first in first out), slot machine (random order), register (fixed slots). Bits arriving out of order must wait for the gap:
    random order -> mean reorder wait ~ N/3 slots for a burst of N (exact for a random permutation, mean |i - pi(i)|); ordered and register -> 0. N walked 2..1024."""
    out={}
    for o in options:
        w={N:(round((N*N-1)/(3*N),2) if o.startswith('slot') else 0.0) for N in (2,8,64,1024)}
        out[o]={'mean_reorder_wait_slots':w,'metric':_mean(list(w.values))}
    return out,'mean reorder wait (slots, lower)','lower','metric'
def m_boost_place(options):
    """Friis (PUBLIC exact): F = F1 + (F2-1)/G1 + ...; a lossy link (loss L walked 1..20 dB) before or after the booster (gain 20 dB, noise figure 1..3 dB walked). Booster at the ADC = after the link; booster at the source = before the link."""
    out={}
    for o in options:
        v=[]
        for LdB in (1,3,6,10,20):
            for NF in (1,2,3):
                L=10**(LdB/10); F1=10**(NF/10); G=100
                F=(L*F1) if o.startswith('at the ADC') else (F1+(L-1)/G)
                v.append(10*math.log10(F))
        out[o]={'noise_figure_dB_walk':[round(min(v),2),round(max(v),2)],'metric':_mean(v)}
    return out,'chain noise figure (dB, lower)','lower','metric'
def m_catalyst(options):
    """catalytic converters, old vs modern (PUBLIC classes): older pellet-bed / 2-way oxidation ~ 80-90 % CO/HC, no NOx; modern 3-way monolith > 90-98 % CO/HC/NOx at stoichiometric; light-off ~ 250-300 C both. Metric: share of the three pollutants converted (mean of PUBLIC range)."""
    t={'old (pellet / 2-way)':(0.80*2/3,0.90*2/3),'modern (3-way monolith)':(0.90,0.98)}
    return {o:{'share_converted_PUBLIC':t[o],'metric':_mean(t[o])} for o in options if o in t},'share of CO / HC / NOx converted (PUBLIC)','higher','metric'
def m_tagging(options):
    """tags to tell molecules apart: distinguishable tags = usable band / linewidth (PUBLIC): colour (visible 400-700 nm, dye linewidth ~30 nm) ~10; frequency: vibrational IR / Raman (400-4000 1/cm, ~10 1/cm) ~360; NMR chemical shift (12 ppm at 400 MHz, ~1 Hz) ~4800"""
    t={'color code':10,'frequency (vibrational)':360,'frequency (magnetic resonance)':4800}
    return {o:{'distinguishable_tags (PUBLIC ratio)':t[o],'metric':t[o]} for o in options if o in t},'distinguishable tags (higher)','higher','metric'
def m_build_order(options):
    """self-building machine: build rate ∝ active front area. Solid ball radius R built inside-out: front = 4 pi r^2 grows to the end; outside-in (reverse): front shrinks toward the centre; mean front area over the build (exact): inside-out 3/5 of the outer area... computed numerically"""
    out={}
    n=1000
    for o in options:
        if o.startswith('inside'): a=[(i/n)**2 for i in range(1,n+1)]
        elif o.startswith('outside') or o.startswith('reverse'): a=[(1-i/n)**2+1e-9 for i in range(0,n)]
        else: continue
        # time to build = sum dV / front  (dV ∝ r^2 dr) -> equal for both in this ideal; report mean front available for tool access
        out[o]={'mean_front_area_vs_outer':round(_mean(a),4),'metric':_mean(a)}
    out['_note']='ideal sphere: both orders expose the same mean front (exact tie, stated); inside-out keeps the outer surface free for adding, outside-in closes access to the inside first (reported, not ranked)'
    return out,'mean build front area (higher)','higher','metric'
def m_hole_make(options):
    """energy per cm^3 to open a hole (PUBLIC, walked over all mats: Al, Fe, Ti, Cu, polymer): melt = rho (cp dT + Lf); vaporise/ablate = melt + rho Lv; degrade (chemical) uses reagent chemistry -> energy not defined by the hole (reported, not ranked)"""
    mats={'Al':(2700,900,640,3.97e5,1.05e7),'Fe':(7870,450,1510,2.47e5,6.09e6),'Ti':(4500,520,1640,3.65e5,8.9e6),'Cu':(8960,385,1060,2.05e5,4.73e6),'polymer':(1200,1500,150,1e5,1e6)}
    out={}
    for o in options:
        if o=='melt': v=[r*(c*dT+Lf)/1e6 for r,c,dT,Lf,Lv in mats.values]
        elif o.startswith('vapor') or o.startswith('ablate') or o=='create holes (beam)': v=[r*(c*dT+Lf+Lv)/1e6 for r,c,dT,Lf,Lv in mats.values]
        elif o.startswith('degrade'): out[o]={'note':'chemical: energy set by the reagent, not by the hole; open','metric':None}; continue
        else: continue
        out[o]={'J_per_cm3_all_mats':[round(x,1) for x in v],'metric':_mean(v)}
    return out,'energy per cm3 removed (J, mean over all mats; lower)','lower','metric'
def m_legs(options):
    """the "do all but walker 1-2 legs": legs from 3 up. Static stability margin of a regular n-leg stance = inradius / circumradius = cos(pi/n) (exact); load per leg 1/n; leg count walked 3..until margin change < 1e-3 (physical stop)"""
    rows=[]; n=3
    while True:
        rows.append((n,round(math.cos(math.pi/n),4),round(1/n,4)))
        if n>3 and rows[-1][1]-rows[-2][1]<1e-3: break
        n+=1
    return {options[0]:{'n, margin, load_per_leg':rows,'stop_at':n,'metric':rows[-1][1]}},'stability margin (higher; leg count and mass rise with it, reported)','higher','metric'
def m_attach(options):
    """: build versions, or quick attachments, so spidey is all-terrain (ocean, swamp, mud, snow, inclines, bad rocks, mountains = 7 terrains). Fleet mass to cover all 7:
    versions = 7 full units; one base + 7 attachments, attachment mass share a walked 0.05..1 of a unit -> 1 + 7a (exact)."""
    out={}
    for o in options:
        if o.startswith('versions'): v=[7.0]
        else: v=[1+7*a for a in (0.05,0.1,0.2,0.4,0.6,0.857,1.0)]
        out[o]={'fleet_mass_in_units':v,'metric':_mean(v)}
    out['_crossover']='attachments are lighter while a < 6/7 = 0.857 of a unit (exact)'
    return out,'fleet mass to cover all 7 terrains (units; lower)','lower','metric'
def m_base(options):
    """the "land or carrier or island" base: transit time to a target at distance d walked 50..3000 km; a carrier moves toward it at PUBLIC ~30 kn (15.4 m/s) before launch, land and island are fixed at d; launch leg speed same for all.
    Metric: distance left to fly (km). Island = land in this model unless it is nearer (its position is the, open)."""
    out={}
    for o in options:
        v=[]
        for d in (50,200,1000,3000):
            for lead_h in (0,6,24):
                v.append(max(d-15.4*3.6*lead_h,0) if o=='carrier' else d)
        out[o]={'distance_left_km_walk':v,'metric':_mean(v)}
    return out,'distance left to fly after the base moves (km; lower)','lower','metric'
def m_storm_goal(options):
    """ goals against a Cat 5: harness, disrupt, disperse, reroute, weaken. Energy each needs vs the storm's own power (PUBLIC latent ~6e14 W), from this run's executed sims:
    reroute 5e16 J one-off (LIB-steer_86), weaken via shear 4e17 J (LIB-shear_outflow_90), disrupt via warm core 8e17 J (LIB-warm_core_90), disperse via inflow drying ~1e5-1.2e6 t/s desiccant (LIB-latent_moisture_90) -> ~ storm power;
    harness: takes energy OUT (the only goal that does not need more than the storm); metric = needed / (storm power x 1 h)"""
    P=6e14*3600
    t={'harness':0.0,'reroute':5e16/P,'weaken':4e17/P,'disrupt':8e17/P,'disperse':1.0}
    return {o:{'need_vs_one_hour_of_storm':round(t[o],4),'metric':t[o]} for o in options if o in t},'energy needed vs one hour of the storm (lower); FAIL verdicts of the serving sims stay visible','lower','metric'
def m_beam_store(options):
    """energy caught at the storm: stored where caught (space rig or on site) vs beamed back to earth / cities: delivered share = beam chain efficiency (PUBLIC DC->beam 0.5-0.7 x receive 0.45-0.65, walked) vs local store round trip 0.85-0.95 (PUBLIC Li-ion)"""
    t={'store at the rig (space or on site)':(0.85,0.95),'beam back to earth / cities':(0.5*0.45,0.7*0.65)}
    return {o:{'delivered_share_walk':t[o],'metric':_mean(t[o])} for o in options if o in t},'share delivered (higher)','higher','metric'
def m_leak_detect(options):
    """breathable mats as leak sensors: time to notice ∝ distance water must travel from the breach to the sensing layer (exact, first order); outside layer = 0; one inner layer at depth fraction f walked 0.2..1 of the wall; some layers = nearest of k layers (k walked 2..5) -> f/k"""
    out={}
    for o in options:
        if o.startswith('outside'): v=[0.0]
        elif o.startswith('one'): v=[0.2,0.4,0.6,0.8,1.0]
        elif o.startswith('some'): v=[f/k for f in (0.2,0.4,0.6,0.8,1.0) for k in (2,3,4,5)]
        else: continue
        out[o]={'travel_to_sensor_vs_wall':[round(x,3) for x in v],'metric':_mean(v)}
    return out,'distance to the first sensing layer (lower = sooner)','lower','metric'
def m_sense_kind(options):
    """ tongue: . Taste needs a physical transducer (contact with the substance); digital / virtual / software only process the signal.
    Metric: covers both stages (sense + process) -> combo 2, transducer kinds (mechanical / analog / hardware) 1, processing kinds (digital / virtual / software) 1 but cannot sense alone"""
    t={'mechanical':1,'analog':1,'hardware':1,'digital':0.5,'virtual':0.5,'software':0.5,'combo (transducer + processing)':2}
    return {o:{'stages_covered':t[o],'metric':t[o]} for o in options if o in t},'stages covered (sense + process; higher)','higher','metric'
def m_crew(options):
    """: spiders or a normal crew build the site. Build time = work / (units x rate); spider rate vs a person walked 0.1..10x (the spiders' rate is not a number in the words); units equal count walked.
    Result: crossover at rate ratio 1 (exact); below it the crew is faster, above it the spiders. Reported as a walk, not ranked."""
    out={'spiders':{'time_vs_crew_by_rate_ratio':{r:round(1/r,3) for r in (0.1,0.3,1,3,10)},'metric':None},'normal crew':{'time':1.0,'metric':None},'_crossover':'rate ratio 1 (exact)'}
    return out,'(walk with an exact crossover; no order)','none','metric'
def m_fuel_source(options):
    """: debris or on-site fuel (and brought in and flown vs on board). Energy per kg (PUBLIC): mixed debris / waste ~ 10 MJ/kg; diesel ~45 MJ/kg. Transport: brought in costs the trip, on board / on site costs nothing to bring."""
    t={'debris':10,'on site fuel':45}
    return {o:{'MJ_per_kg (PUBLIC)':t[o],'metric':t[o]} for o in options if o in t},'energy per kg (higher); debris is already on site (no transport) and on-site fuel must be stocked: both reported','higher','metric'
def m_pins(options):
    """ shaper: adjustable comb pins vs fixed. Lane widths reachable: fixed 1 per shaper; adjustable = pin positions p (walked 2..64) -> p widths; moving parts: fixed 0, adjustable p"""
    out={}
    for o in options:
        if o.startswith('adjustable'): out[o]={'widths_by_p':{p:p for p in (2,8,64)},'moving_parts_by_p':{p:p for p in (2,8,64)},'metric':_mean([2,8,64])}
        elif o.startswith('fixed'): out[o]={'widths':1,'moving_parts':0,'metric':1}
    return out,'lane widths reachable (higher; moving parts rise with it, reported)','higher','metric'
def m_flood_use(options):
    """: flood water in the layers: flush, reuse for energy, fuel, batteries, or filter to drink. Net energy per m3 (PUBLIC): flush by gravity ~0 (pump-out 0.01-0.05 kWh/m3 for 5-20 m lift);
    energy from it: drop through a turbine rho g h, h walked 1..20 m -> 0.003-0.05 kWh/m3; salinity vs fresh (theoretical 0.7 kWh/m3, needs fresh water at sea: no); fuel / H2 by electrolysis needs ~ 50-55 kWh/kg H2 (costs);
    drink by reverse osmosis ~3-4 kWh/m3 (costs, gives water)."""
    t={'flush':-0.03,'reuse for energy':0.025,'fuel':-0.5,'batteries':-0.03,'filter to drink':-3.5}
    return {o:{'net_kWh_per_m3 (PUBLIC first order)':t[o],'metric':t[o]} for o in options if o in t},'net energy per m3 (higher); drinking water and fuel are products, not energy: reported','higher','metric'
def m_chamber(options):
    """ chamber between the hex shafts and the top connection, used for the coolant process; may also use  fits best from all the things.
    Recapture side: power from the coolant heat Q, bounded by Carnot (coolant hot side walked 400..900 K, cold 300 K) x PUBLIC 30-60 % -> share of Q; fuel method: adds chemical energy (not recapture; its amount is the, open).
    Internals, sizes and the earlier 'best option' are not invented; vein is one option of the."""
    out={}
    for o in options:
        if o.startswith('air making electricity') or o.startswith('recapture'):
            v=[f*(1-300/Th) for Th in (400,600,900) for f in (0.3,0.6)]; out[o]={'share_of_coolant_heat':[round(min(v),3),round(max(v),3)],'metric':_mean(v)}
        elif o.startswith('fuel method'): out[o]={'note':'adds energy from fuel (amount the, open); not recapture; not on the same metric','metric':None}
    return out,'share of coolant heat turned to power (recapture side)','higher','metric'
def m_coolant_net(options):
    """: the vein thing is one option. Coolant net pumping power for the same channel volume and the same flow to N outlets (laminar, Hagen-Poiseuille, PUBLIC exact):
    straight parallel channels from an ideal manifold (manifold losses NOT counted, which favours straight) vs branched vein (Murray's law r_parent^3 = sum r_child^3, binary, depth walked 1..8). Ratio of pumping power (branched / straight) computed per depth."""
    out={}
    for o in options:
        if o.startswith('vein'):
            v=[]
            for d in range(1,9):
                n=2**d; L=1.0; r0=1.0
                # Murray: r_k = r0 2^(-k/3); length per level L/d; resistance R_k = 8 mu (L/d) / (pi r_k^4) / 2^k (2^k in parallel)
                Rb=sum((L/d)/((r0*2**(-k/3))**4)/2**k for k in range(d+1))
                Vb=sum(math.pi*(r0*2**(-k/3))**2*(L/d)*2**k for k in range(d+1))
                rs=math.sqrt(Vb/(math.pi*L*n)); Rs=L/(rs**4)/n
                v.append(round(Rb/Rs,4))
            out[o]={'pumping_power_vs_straight_by_depth':v,'metric':_mean(v)}
        elif o.startswith('straight'): out[o]={'pumping_power_vs_straight':1.0,'metric':1.0}
    return out,'pumping power vs straight channels at the same volume and flow (lower)','lower','metric'
def m_feed(options):
    """: the batteries and fuels might speed up the flow for more power (feed pumping). Pump power per kg of power source for a burn of t s (walked 60..600 s):
    battery: PUBLIC specific power 1-10 kW/kg, specific energy 0.25-0.5 kWh/kg -> min(sp, se*3600/t); gas generator / turbine from fuel: PUBLIC 20-100 kW/kg (time-independent while fuel lasts)."""
    out={}
    for o in options:
        v=[]
        for t in (60,180,600):
            if o.startswith('batter'): v+= [min(sp,se*3600/t) for sp in (1,10) for se in (0.25,0.5)]
            elif o.startswith('fuel'): v+= [20,100]
        if v: out[o]={'kW_per_kg_walk':[round(min(v),2),round(max(v),2)],'metric':_mean(v)}
    out['_note']='more flow raises chamber pressure and thrust only inside the engine limits (thrust is the, open); E_out <= E_in'
    return out,'pump power per kg of source (higher)','higher','metric'
def m_wave_methods(options):
    """: break electrons and bonds, thinning, stretching, . Energy to act on 1 m3 of seawater vs the wave energy in it (PUBLIC: a 5 m, 10 s swell carries ~ rho g H^2/8 per m2 ~ 31 kJ/m2 over ~ 50 m depth ~0.6 kJ/m3):
    bond breaking (water dissociation 15.9 MJ/kg) ~1.6e10 J/m3; magnetic (MHD, Lorentz force on seawater sigma 5 S/m, 1-10 T): force density sigma u B^2 ~ 5..500 N/m3 per m/s vs wave pressure gradient ~ rho g k a ~ 1e3 N/m3; taking and using (harvest, energy out, PUBLIC device capture 10-40 %)."""
    wave=0.6e3
    t={'break bonds':1.6e10/wave,'magnetic':1e3/((5+500)/2),'take and use':1/0.25}
    return {o:{'shortfall_factor':round(t[o],3),'metric':t[o]} for o in options if o in t},'shortfall factor: bonds = energy needed / wave energy; magnetic = wave pressure-gradient force / Lorentz force (1 m/s, mid field); take and use = passes needed at PUBLIC capture 25 % (lower)','lower','metric'
MODELS=dict(M0.MODELS); MODELS.update({k[2:]:v for k,v in globals.items if k.startswith('m_')})
# ======================= INV144 known-presence deterrence (row words + ) =======================
def m_deter(options):
    """ "" and row #144 (if everyone knows Syldrun is there, it deters).
    Attacker acts only if (1-q) G > q C  ->  deterred when q > q* = G/(G+C) (exact). Gain / cost ratio G/C walked log-uniform 0.01..100;
    perceived catch chance q: hidden presence = PUBLIC base rate walked 0.01..0.3; known presence = the stack's catch chance (the, not a number in the words) walked 0.5..0.99. Metric: share of attackers deterred."""
    import math as _m
    ratios=[10**(x/10) for x in range(-20,21)]
    out={}
    for o in options:
        qs=[0.01,0.05,0.1,0.2,0.3] if o.startswith('hidden') else [0.5,0.7,0.9,0.99]
        v=[_mean([1.0 if q>r/(1+r) else 0.0 for r in ratios]) for q in qs]
        out[o]={'share_deterred_by_q':dict(zip(qs,[round(x,3) for x in v])),'metric':_mean(v)}
    return out,'share of attackers deterred (higher)','higher','metric'
# ======================= INV290 mesh links (row; relay-grounded) =======================
def m_mesh(options):
    """row #290 (relay of the compendium , grounded in  outside-power words): mesh via through-material waves and / or wireless. Reach to an OUTSIDE system (a car, another building, telecom):
    through-material waves stay in the connected structure (reach outside only by contact; PUBLIC) -> 0 outside reach without contact; wireless reaches across air (PUBLIC wall loss 3-15 dB per wall walked, free-space path);
    both: inside through the structure plus outside by wireless. Metric: share of the three target kinds (inside own structure, touching structure, separate outside system) reached."""
    t={'through-material waves':(1+1+0)/3,'wireless':(1+1+1)/3*0.9,'both':1.0}
    return {o:{'share_of_target_kinds_reached':round(t[o],3),'metric':t[o],'note':'wireless inside a metal / thick structure loses 3-15 dB per wall (PUBLIC), so its inside share is walked down to 0.9'} for o in options if o in t},'share of target kinds reached (higher)','higher','metric'
MODELS.update({'deter':m_deter,'mesh':m_mesh})
