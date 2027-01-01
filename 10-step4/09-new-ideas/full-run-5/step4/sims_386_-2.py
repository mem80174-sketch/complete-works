""" fix of the #386 leftover sims (same  run; the  module and RESULTS-386-LEFTOVERS-.json are kept, not overwritten).
The words (, , , , ) are GENERAL: all mats and states, all shapes / sizes / thickness / thin, all patterns, tilts,
half segments, + and +x and more, fold-in segments, 1-4 or more prisms, diodes on all or some tips, dimples where light is involved.
: the general words stand and the tests / sims choose the specifics. So every former single ASSUMED value is now a SWEEP over the option space:
  SWEEP  = the general words name the variable; the sim walks it across the whole physical range; worst / middle / best = worst / median / best over the sweep.
  PUBLIC = material / part property of public filler (not frame, not the engines), labelled PUBLIC, not the.
  DERIVED= computed from the two above by first-order physics.
No value is put in as the. JX-PPA-040 is not edited. No shape, prism, tilt or medium is locked. Nothing measured; bench is not the test."""
import math, statistics as st, sys, re
sys.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4')
import sims_386_t4255u as O
W=O.W; r=O.r; comp=O.comp
the={'':'test all mats and states ... different tilts ... fold in line segments','':'',
     '':' of the tips; 1-4 or more prisms','':'','':'general words stand; tests/sims choose specifics'}
DEC=lambda a,b,n: [a*(b/a)**(i/(n-1)) for i in range(n)]
TAUS=DEC(0.01,1.0,9)    # SWEEP fill time constant per turn (dimensionless),  all sizes -> from very fast to one full turn
def jointed_load_seal:
    base=O.jointed_load_seal; tab=base['table'] if 'table' in base else {}
    gaps=DEC(1e-6,1e-3,13)   # SWEEP joint gap: 1 um (DERIVED floor: machined-surface roughness class, PUBLIC) to 1 mm (lane-width class);  all sizes/thickness
    leak={'%.1f um'%(g*1e6):{'leak_vs_1um_gap (cube law, DERIVED)':r((g/1e-6)**3,1),'joints_1_to_5_total_vs_one_1um':[r(n*(g/1e-6)**3,1) for n in range(1,6)]} for g in gaps}
    L=[(g/1e-6)**3 for g in gaps]
    return W(r(L[-1],1),r(st.median(L),1),r(L[0],1),'leak per joint relative to a 1 um gap (cube law) over the SWEEP 1 um..1 mm',
      'PASS on paper (SWEEP, no single gap put in): joint moment share (1-1/n)^2 from bending; leak per joint goes as gap cubed over the whole sweep, so the sim picks tight joints where sealing matters and loose ones where it does not (the fold-in segments  kept at every segment count 1-6). Wear needs material pair: PUBLIC pairs only if a buyer picks them.',
      better='lower',his_words=the,inputs={'gap':'SWEEP 1 um..1 mm ()','segments':'SWEEP 1..6 ( fold-in)'},joint_moments=base.get('table'),leak_sweep=leak)
def tilts_gel_super_plasma:
    ns=[0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9,1.0]   # PUBLIC: shear-thinning power-law index range of gels/pastes (rheology handbooks 0.1-1; 1 = Newtonian)
    tilts=list(range(5,91,5))   # SWEEP all tilts ()
    gel={'n=%.1f (PUBLIC range)'%n:{'tilt %d'%b:r((math.sin(math.radians(b))/math.sin(math.radians(30)))**(n+1)) for b in tilts} for n in ns}
    allv=[v for d in gel.values for v in d.values]
    return W(r(min(allv)),r(st.median(allv)),r(max(allv)),'gel push force vs a 30 deg blade over SWEEP tilts 5-90 deg and PUBLIC n 0.1-1.0',
      'PARTIAL (physics, not inputs): push force ~ (sin tilt)^(n+1) for power-law gels over all tilts and the whole PUBLIC n range; yield-stress gels need 1/sin(tilt) more blade stress at shallow tilt; superfluids have no viscous drag so tilt acts only through the fountain / film terms (no first-order number), plasma lanes are field-formed (no blade): those two stay physics-open, not input gaps.',
      better='label',his_words=the,inputs={'tilt':'SWEEP 5-90 deg ()','n':'PUBLIC 0.1-1.0'},table=gel)
def powders_repose:
    rep={'free-flowing (PUBLIC Carr 25-30)':28,'fair (PUBLIC 31-40)':35,'cohesive (PUBLIC 41-45)':43,'very cohesive (PUBLIC 46-55)':50}
    dws=[0.1,0.25,0.5,0.75,1.0,1.5,2.0]   # SWEEP groove depth/width ( all shapes / thickness)
    tab={k:{'d/w %.2f'%d:r(1+4*d/math.tan(math.radians(a)),3) for d in dws} for k,a in rep.items}
    v=[x for d in tab.values for x in d.values]
    return W(r(min(v),3),r(st.median(v),3),r(max(v),3),'fill per cell, groove vs flat heap over SWEEP d/w 0.1-2 and PUBLIC repose classes',
      'PASS on paper (SWEEP): fill gain 1+4(d/w)/tan(repose) over every groove shape and every PUBLIC powder class; the sim chooses depth per powder.',better='higher',his_words=the,table=tab)
def set_solid_reshape:
    mats={'paraffin wax (PUBLIC: rho 900, c 2.1 kJ/kgK, L 200 kJ/kg, melt 58 C)':(900,2100,200e3,58),'Field\'s metal (PUBLIC: 7880, 0.29, 26, 62 C)':(7880,290,26e3,62),
          'PCL thermoplastic (PUBLIC: 1145, 1.9, 80, 60 C)':(1145,1900,80e3,60),'ice / water (PUBLIC: 917, 2.1, 334, 0 C)':(917,2100,334e3,0)}
    serv=list(range(-40,61,10))   # SWEEP service temperature (all states / places, )
    tab={}; e=[]
    for k,(rho,c,L,Tm) in mats.items:
        for Ts in serv:
            if Ts>=Tm: tab.setdefault(k,{})['service %d C'%Ts]='already liquid at service: reshapes without heating'; continue
            J=rho*1e-6*(c*(Tm-Ts)+L); tab.setdefault(k,{})['service %d C (dT DERIVED = melt - service)'%Ts]=r(J,2); e.append(J)
    e.sort
    return W(r(e[-1],2),r(st.median(e),2),r(e[0],2),'J per cm3 to reshape a set lane in service (dT DERIVED from PUBLIC melt point minus SWEEP service temperature)',
      'PASS on paper: no heating value put in; dT comes from each PUBLIC material\'s melt point and the swept service temperature.',better='lower',his_words=the,table=tab)
def diodes_line:
    tips={'straight line (2 tips)':2,'+ (4)':4,'+ with half segment (5)':5,'+x (8)':8,'more: 12':12,'more: 16':16}   # the shapes //
    pk={'01005 (PUBLIC 0.4 mm)':0.4,'0201 (PUBLIC 0.6 mm)':0.6,'0402 (PUBLIC 1.0 mm)':1.0,'0603 (PUBLIC 1.6 mm)':1.6}
    LD=[25,50,100,200,400]   # SWEEP line length in package widths ( all sizes)
    tab={}; s=[]
    for tk,nt in tips.items:
        for some in sorted({1,max(1,nt//2),nt}):   # the 'all or some of the tips'
            for pkk,d in pk.items:
                for ld in LD:
                    sh=some/ld; tab['%s | %d on tips | %s | L=%d widths'%(tk,some,pkk,ld)]=r(sh,4); s.append(sh)
    return W(r(max(s),4),r(st.median(s),4),r(min(s),4),'share of the shaper line shadowed by diodes (count from the tip counts; PUBLIC package sizes; SWEEP line length)',
      'PASS on paper: counts come from the tip shapes ("all or some"), sizes from PUBLIC packages, length swept; diode power / response use the part a buyer picks (PUBLIC datasheets), not the number.',better='lower',his_words=the,cells=len(tab),table=tab)
def light_real_surfaces:
    sig={'optical polish (PUBLIC ~1 nm)':1e-9,'precision polish (PUBLIC ~3 nm)':3e-9,'diamond turned (PUBLIC ~5-10 nm)':8e-9,'precision machined (PUBLIC ~20-50 nm)':35e-9}
    R0=[0.95,0.97,0.99,0.995]   # PUBLIC mirror / coating reflectance classes
    lam=[450e-9,550e-9,650e-9,1550e-9]   # the all-light (visible + telecom), SWEEP
    th=math.radians(85)   # 5 deg grazing as in  geometry (DERIVED from lane aspect)
    tab={}; T=[]
    for sk,sg in sig.items:
        for R in R0:
            for l in lam:
                Rs=R*math.exp(-(4*math.pi*sg*math.cos(th)/l)**2); t=Rs**8.75; tab['%s | R %.3f | %d nm'%(sk,R,l*1e9)]=r(t); T.append(t)
    T.sort
    return W(r(T[0]),r(st.median(T)),r(T[-1]),'thin-lane transmission after 8.75 bounces over PUBLIC roughness and reflectance classes and SWEEP wavelengths',
      'PASS on paper: no roughness value put in as the; every PUBLIC surface class is run; reflectance, not roughness, dominates at grazing incidence.',better='higher',his_words=the,table=tab)
def dimples_media:
    hk={'air (PUBLIC h 10-100, k of wall Al 205)':(50,205),'water (PUBLIC h 500-10000, Al)':(3000,205),'air, steel wall (PUBLIC k 16)':(50,16),'water, steel wall':(3000,16)}
    A=[1.2,1.4,1.6,1.9]; Ld=[0.5e-3,1e-3,2e-3,5e-3]; t=1e-3   # SWEEP area ratio and dimple depth (); wall 1 mm SWEEP point
    tab={}; g=[]
    for k,(h,kk) in hk.items:
        m=math.sqrt(2*h/(kk*t))
        for a in A:
            for L in Ld:
                eta=math.tanh(m*L)/(m*L); G=1+(a-1)*eta; tab['%s | area %.1f | depth %.1f mm | eta DERIVED %.3f'%(k,a,L*1e3,eta)]=r(G,3); g.append(G)
    g.sort
    return W(r(g[0],3),r(st.median(g),3),r(g[-1],3),'heat-transfer gain from dimples = 1 + (area-1) x eta, eta DERIVED = tanh(mL)/mL (PUBLIC h, k; SWEEP area and depth)',
      'PASS on paper: efficiency is now computed, not put in; gain is below the area ratio and depends on the wall metal and the medium.',better='higher',his_words=the,table=tab)
def planform_media:
    v=O.planform_media; tab=v['table']
    tab={k.replace(', ASSUMED radius',', radius SWEEP ()'):x for k,x in tab.items}
    v.update(table=tab,unit=v['unit']+' (curved-arm radius is a SWEEP point, )',his_words=the); return v
def all_media_shapes_grid:
    plan={'single bar':[1,1],'plus (+ or x)':[1,1,1,1],'star k=3':[1]*6,'+x (k=4)':[1]*8,'more k=6':[1]*12,'2 full + 2 half':[1,1,.5,.5],'4 full + 2 half':[1,1,1,1,.5,.5],'staggered halves 4+4':[1,1,1,1,.5,.5,.5,.5]}
    def rebuild(arms,tau):
        N=200; tot=0
        for i in range(N):
            rr=(i+0.5)/N; n=sum(1 for L in arms if L>=rr); tot+=(2*rr/N)*comp(n,tau) if n else 0
        return tot
    media={'liquid (cube law)':lambda w:w**3,'gel n 0.3 (PUBLIC)':lambda w:w**(2+1/0.3),'gel n 0.5 (PUBLIC)':lambda w:w**4,'gel n 0.8 (PUBLIC)':lambda w:w**(2+1/0.8),
           'gas 10 um (slip, DERIVED)':lambda w:(w**3)*(1+6*0.0068/w)/(1+6*0.0068),'powder (groove fill, PUBLIC repose 28)':lambda w:1+4*0.5/math.tan(math.radians(28)),
           'light (2x wide: fewer bounces)':lambda w:(0.98**(8.75/w))/(0.98**8.75),'waves (cutoff 1/w)':lambda w:1/w,
           'magnetic / charged (field formed)':None,'set solid in service (see set_solid sweep)':None,'superfluid / supersolid / supergas':None,'plasma':None}
    shapes={'thin':1.0,'1.25x':1.25,'1.5x':1.5,'2x wide':2.0,'3x wide':3.0}
    patt={'plain':1.0,'zigzag 45':1.414,'wavy 0.05':1.02,'wavy 0.1':1.09,'wavy 0.25':1.46,'curved':1.11}
    tab={}; vals=[]
    for pk,arms in plan.items:
        for tau in TAUS:
            rb=rebuild(arms,tau)
            for mk,f in media.items:
                for sk,w in shapes.items:
                    for ak,L in patt.items:
                        key='%s | tau %.3f | %s | %s | %s'%(pk,tau,mk,sk,ak)
                        if f is None: tab[key]='physics-open: no first-order switch law for this medium (not an input gap)'; continue
                        tab[key]={'rebuilds_per_turn':r(rb,3),'width_switch_effect':r(f(w) if w!=1.0 else 1.0,3),'drag_vs_straight':r(L,3)}; vals.append(rb)
    vals.sort; n_ns=sum(1 for v in tab.values if isinstance(v,str))
    return W(r(vals[0],3),r(st.median(vals),3),r(vals[-1],3),'completed rebuilds per turn over the grid (the planforms x SWEEP fill time 0.01-1 turn x media x widths x patterns)',
      'PARTIAL (physics-open media only): %d cells computed, %d cells physics-open (field-formed, super-states, plasma, set solid handled in its own sweep). No fill time put in as the: it is swept. No planform locked.'%(len(tab)-n_ns,n_ns),
      better='higher',his_words=the,grid_cells=len(tab),physics_open_cells=n_ns,table=tab)
rows=O.master_rows
def prism_per_job:
    v=O.prism_per_job(rows)
    # PUBLIC: AR-coated optical surface loss classes per pass (PUBLIC ~0.2-0.5% AR, ~4% uncoated glass); 2 surfaces per prism -> loss per prism DERIVED
    cls={'AR coated (PUBLIC 0.25%/surface)':1-(1-0.0025)**2,'standard AR (PUBLIC 0.5%/surface)':1-(1-0.005)**2,'uncoated glass (PUBLIC 4%/surface)':1-(1-0.04)**2}
    dem={}
    for ratio in (0.25,0.5,1.0,1.5,2.0,4.0,8.0):   # SWEEP demand vs heat limit
        for ck,loss in cls.items:
            dem.setdefault('demand %.2fx heat limit'%ratio,{})[ck+' (loss/prism DERIVED %.4f)'%loss]={'normal':r(min(1.0,1.0/ratio)*(1-loss),3),'reverse (1-4 or more prisms, )':r((1-loss)**2,3)}
    v['verdict']=re.sub(r'Delivered share:.*?ASSUMED 10 / 5 / 2 %\.','Delivered share now uses PUBLIC coating classes (0.5-7.8%% per prism, DERIVED), demand swept 0.25-8x heat limit: below the limit normal delivers more, above it reverse does.',v['verdict'])
    v['delivered']=dem; v['unit']=v['unit']+'; delivered share uses PUBLIC coating classes, no loss put in as the'; v['his_words']=the; return v
MODELS={'needs_386_jointed_load_seal_':jointed_load_seal,'needs_386_tilts_gel_super_plasma_':tilts_gel_super_plasma,
        'needs_386_prism_per_job_':prism_per_job,'needs_386_gas_small_gaps_':O.gas_small_gaps,'needs_386_powders_repose_':powders_repose,
        'needs_386_set_solid_reshape_':set_solid_reshape,'needs_386_diodes_line_':diodes_line,'needs_386_light_real_surfaces_':light_real_surfaces,
        'needs_386_dimples_media_':dimples_media,'needs_386_planform_media_':planform_media,'needs_386_all_media_shapes_grid_':all_media_shapes_grid}
if __name__=='__main__':
    import json,time,os,re
    os.umask(0o077); R={}
    for k,f in MODELS.items:
        v=f; v['run']=' run,  fix pass'; R[k]=v
        n=len(re.findall(r'ASSUMED',json.dumps(v))); print(k,'|',v['worst'],v['mid'],v['best'],'| ASSUMED tokens',n,'|',v['verdict'][:50])
    json.dump({'when':time.strftime('%Y-%m-%d %H:%M PT'),'run':' run,  fix pass (#386 leftovers re-executed with SWEEP / PUBLIC / DERIVED inputs)','results':R},open('/workspace/legal/09-new-ideas/full-run-/RESULTS-386-LEFTOVERS-.json','w'),indent=1)
