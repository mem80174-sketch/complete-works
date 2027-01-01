""": #386 (JX-PPA-040, self-refilling self-reshaping wide-and-thin lanes; sand optional medium per claim 66) LEFTOVER first-order sims.
These run the needs_sim lines left in ppa-386-lanes-draft/sims/SIM-VERDICTS-.md and SIM-VERDICTS-.md (-, ).
Honest first-order public physics only. ASSUMED inputs are labelled ASSUMED. Nothing measured, nothing built. Not claim figures. The JX-PPA-040 PDFs are NOT edited.
Where no honest first-order figure exists the line stays needs_sim and says why. No shape, prism, tilt or medium is locked as the only best."""
import math, json, statistics as st, re
def W(w,m,b,unit,verdict,better='label',**kw):
    d={'worst':w,'mid':m,'best':b,'unit':unit,'verdict':verdict,'better':better,'derived':True,'no_overunity':True}; d.update(kw); return d
r=lambda x,n=4: round(x,n)
def comp(n,tau): return n*(1-math.exp(-(1.0/n)/tau)) if n>0 else 0.0     # same completed-rebuild model as sim_.py
TAU={'worst':0.5,'mid':0.2,'best':0.05}                                   # ASSUMED fill time constant / turn (same as /)
# 1. jointed / folding segments: joint load (bending), and sealing leak at joints
def jointed_load_seal:
    tab={}
    for n in (1,2,3,4,6):        # segments per arm; joints = n-1
        # uniform drag load q along arm length L: bending moment at distance x from root = q (L-x)^2/2; joint i at x=i L/n
        mj=[((n-i)/n)**2 for i in range(1,n)]
        tab['%d segments'%n]={'joints':n-1,'max_joint_moment_over_root_moment':r(max(mj)) if mj else 0.0,
            'joint_moments_over_root':[r(x) for x in mj]}
    leak={}
    for nm,g in (('worst',100e-6),('mid',50e-6),('best',10e-6)):   # ASSUMED joint gap
        # cube law: leak per joint ~ g^3 (laminar slot); relative to a 10 um gap
        leak[nm]={'joint_gap_um (ASSUMED)':g*1e6,'leak_per_joint_vs_10um_gap (cube law)':r((g/10e-6)**3,1),
                  'arm_leak_3_joints_vs_one_10um_joint':r(3*(g/10e-6)**3,1)}
    return W(r(tab['2 segments']['max_joint_moment_over_root_moment']),r(tab['4 segments']['max_joint_moment_over_root_moment']),r(tab['6 segments']['max_joint_moment_over_root_moment']),
      'largest joint bending moment / root moment (uniform drag along the arm; 2 / 4 / 6 segments)',
      'PASS on paper: the first joint carries (1-1/n)^2 of the root moment (0.25 at 2 segments, 0.56 at 4, 0.69 at 6), so joints near the root need root-class strength; sealing leak at a joint goes as gap cubed (100 / 50 / 10 um gap = 1000x / 125x / 1x a 10 um joint). Wear rate: needs_sim (no wear data for the joint materials; not invented).',
      better='label',table=tab,seal=leak,needs_sim=['joint wear rate'])
# 2. tilts for gels, supers, plasma
def tilts_gel_super_plasma:
    gel={}
    for n in (0.3,0.5,0.8):      # ASSUMED power-law index for shear-thinning gels
        gel['n=%.1f (ASSUMED)'%n]={'beta=%d'%b:r((math.sin(math.radians(b))/math.sin(math.radians(30)))**(n+1)) for b in (15,30,45,60,90)}
    # yield-stress (Bingham) gel: blade moves the gel only if stress exceeds tau_y; tilt lowers the normal share by sin(beta)
    bing={'beta=%d'%b:r(1/math.sin(math.radians(b)),3) for b in (15,30,45,60,90)}
    plasma={'field-line angle %d deg'%b:r(math.sin(math.radians(b))) for b in (15,30,45,60,90)}
    m=[gel['n=0.5 (ASSUMED)']['beta=%d'%b] for b in (15,45,90)]
    return W(m[0],m[1],m[2],'gel push force vs a 30 deg blade, power-law n = 0.5 ASSUMED (tilt 15 / 45 / 90 deg)',
      'PARTIAL: gels: push force scales about as (sin tilt)^(n+1) for a power-law gel (n ASSUMED 0.3-0.8); a yield-stress gel needs 1/sin(tilt) more blade stress at shallow tilt to yield (3.9x at 15 deg). Plasma: no blade (it erodes); the force is J x B, so the useful share goes as sin of the field-line angle (0.26 at 15 deg, 1.0 at 90). '
      'Superfluids / supersolids / supergases: needs_sim: below the critical velocity a superfluid shows no viscous drag, so blade tilt does nothing; above it drag is set by vortex nucleation, which has no honest first-order number here.',
      better='label',gel_power_law=gel,gel_yield_stress_blade_stress_factor=bing,plasma_JxB_share=plasma,needs_sim=['superfluid','supersolid','supergas'])
# 3. which prism per job: rule applied to every master row that mentions a prism, by the job words in that row (the words), not invented numbers
def prism_per_job(rows):
    out={}; c={'reverse (heat / spread limited)':0,'normal (full intensity at one point)':0,'both kept (job words do not decide; test per use)':0}
    for n,t in rows.items:
        lt=t.lower
        if 'prism' not in lt: continue
        h=bool(re.search(r'heat|cool|thermal|hot|spread|identif|split',lt)); f=bool(re.search(r'full intensity|cut|burn|weld|laser|concentrat|focus to one|single point',lt))
        k='both kept (job words do not decide; test per use)' if h==f else ('reverse (heat / spread limited)' if h else 'normal (full intensity at one point)')
        out['#%d'%n]=k; c[k]+=1
    # delivered share at demand / heat-limit ratio (same model as  (m)): normal limited to heat limit, reverse 4-way split with ASSUMED loss
    dem={}
    for ratio in (0.5,1.0,1.5,4.0):
        for nm,loss in (('worst',0.10),('mid',0.05),('best',0.02)):
            nrm=min(1.0,1.0/ratio)*(1-loss); rev=(1-loss)**2
            dem.setdefault('demand %.1fx heat limit'%ratio,{})[nm]={'normal':r(nrm,3),'reverse':r(rev,3)}
    n=sum(c.values)
    return W(c['normal (full intensity at one point)'],c['both kept (job words do not decide; test per use)'],c['reverse (heat / spread limited)'],
      'prism rows in the master by job (normal / both kept / reverse), from the job words in each row',
      'PASS (rule applied to all %d prism rows): reverse where the row names heat, cooling or spread; normal where it names full intensity at one point; both kept where the words do not decide. Delivered share: below the heat limit normal wins (0.90-0.98 vs 0.81-0.96); at 1.5x and above reverse wins. Loss per pass ASSUMED 10 / 5 / 2 %%. No prism type locked as the only best.'%n,
      better='label',per_row=out,delivered=dem)
# 4. gases in small gaps: rarefaction (Knudsen) and slip
def gas_small_gaps:
    lam=68e-9   # PUBLIC mean free path of air at about 1 atm, 20 C
    tab={}
    for g in (0.5e-6,1e-6,10e-6,100e-6,1e-3):
        Kn=lam/g; regime='continuum' if Kn<0.001 else ('slip' if Kn<0.1 else ('transition' if Kn<10 else 'free molecular'))
        tab['gap %g um'%(g*1e6)]={'Kn':r(Kn,5),'regime':regime,'flow_enhancement_first_order_slip (1+6Kn)':r(1+6*Kn,3) if Kn<0.1 else 'needs_sim (transition regime: slip formula not valid)'}
    sw={}
    for nm,(g1,g2) in (('worst',(1e-6,2e-6)),('mid',(10e-6,20e-6)),('best',(100e-6,200e-6))):
        q=lambda g:(g**3)*(1+6*lam/g)
        sw[nm]={'gap_thin_um':g1*1e6,'gap_wide_um':g2*1e6,'wide/thin flow ratio with slip':r(q(g2)/q(g1),3),'continuum cube law':8.0}
    return W(sw['worst']['wide/thin flow ratio with slip'],sw['mid']['wide/thin flow ratio with slip'],sw['best']['wide/thin flow ratio with slip'],
      'gas flow ratio wide/thin for a 2x width switch (thin gap 1 / 10 / 100 um), first-order slip',
      'PASS on paper: in air the 2x width switch gives about %.1f / %.2f / %.2f x flow at 1 / 10 / 100 um gaps (cube law 8x; slip makes the thinnest gaps leak relatively more, so the switch is weaker there). Below about 0.7 um the gap is transition regime: needs_sim (slip formula not valid). Compressibility: isothermal flow with a large pressure ratio needs the real pressures: needs_sim.'%(sw['worst']['wide/thin flow ratio with slip'],sw['mid']['wide/thin flow ratio with slip'],sw['best']['wide/thin flow ratio with slip']),
      better='higher',table=tab,switch=sw,public='air mean free path 68 nm',needs_sim=['transition-regime gaps','large pressure ratio'])
# 5. some powders: repose and cohesion (PUBLIC Carr flowability classes)
def powders_repose:
    tab={}
    for nm,phi in (('free-flowing (Carr 25-30 deg, PUBLIC)',28),('fair (31-40)',35),('passable / cohesive (41-45)',43),('very cohesive (46-55)',50)):
        for dw in (0.25,0.5,1.0):   # ASSUMED groove depth / width
            ratio=1+4*dw/math.tan(math.radians(phi))
            tab.setdefault(nm,{})['groove depth/width %.2f (ASSUMED)'%dw]=r(ratio,3)
    v=[tab['very cohesive (46-55)']['groove depth/width 0.50 (ASSUMED)'],tab['fair (31-40)']['groove depth/width 0.50 (ASSUMED)'],tab['free-flowing (Carr 25-30 deg, PUBLIC)']['groove depth/width 0.50 (ASSUMED)']]
    return W(r(v[0],3),r(v[1],3),r(v[2],3),'fill per cell, groove vs flat heap (depth/width 0.5 ASSUMED; very cohesive / fair / free-flowing)',
      'PARTIAL: fill gain from a groove is 1 + 4 (depth/width) / tan(repose): free-flowing powders fill most (%.2fx at depth/width 0.5), cohesive less. Cohesive powders (repose above about 45 deg) can bridge and stop refilling: arching needs cohesion and wall friction data (Jenike): needs_sim. Repose ranges are PUBLIC Carr classes, not the material numbers.'%v[2],
      better='higher',table=tab,needs_sim=['cohesive arching / bridging'])
# 6. set solids in service: reshape by softening or phase change (energy per cm3)
def set_solid_reshape:
    mats={'paraffin wax (PUBLIC: rho 900 kg/m3, c 2.1 kJ/kgK, L 200 kJ/kg)':(900,2100,200e3),
          'low-melt alloy, Field-metal class (PUBLIC: rho 7880, c 0.29 kJ/kgK, L about 25 kJ/kg)':(7880,290,25e3),
          'thermoplastic softening, no latent (PUBLIC order: rho 1200, c 1.5 kJ/kgK)':(1200,1500,0.0)}
    tab={}; e=[]
    for k,(rho,c,L) in mats.items:
        for nm,dT in (('worst',60),('mid',30),('best',10)):   # ASSUMED heating above service temperature
            J=rho*1e-6*(c*dT+L); tab.setdefault(k,{})['%s dT %d K (ASSUMED)'%(nm,dT)]=r(J,2); e.append(J)
    e.sort
    return W(r(e[-1],2),r(st.median(e),2),r(e[0],2),'energy to soften or melt 1 cm3 of lane for in-service reshaping, J (largest / median / smallest over PUBLIC materials and ASSUMED dT)',
      'PASS on paper: reshaping a set lane in service by softening or phase change costs about %.2f to %.0f J per cm3 (PUBLIC wax, low-melt alloy, thermoplastic; heating ASSUMED 10-60 K above service). The energy is spent once per reshape, so it suits slow reshaping, not fast switching. the mat materials: needs_sim (no property numbers for them here).'%(e[0],e[-1]),
      better='lower',table=tab,needs_sim=['the mat materials'])
# 7. diodes along the line: power, response, shadowing
def diodes_line:
    tab={}
    for nm,(N,d_mm,L_mm,P_mw,C_pf) in (('worst',(16,2.0,100,1.0,100)),('mid',(8,1.0,100,0.1,30)),('best',(4,0.5,100,0.01,10))):   # ASSUMED
        tab[nm]={'diodes (ASSUMED)':N,'diode width mm (ASSUMED)':d_mm,'line length mm (ASSUMED)':L_mm,'shadowed share of line (N d / L)':r(N*d_mm/L_mm,3),
                 'power per line mW (N x P, P ASSUMED)':r(N*P_mw,3),'response time ns (2.2 R C, R 50 ohm, C ASSUMED)':r(2.2*50*C_pf*1e-12*1e9,2)}
    return W(tab['worst']['shadowed share of line (N d / L)'],tab['mid']['shadowed share of line (N d / L)'],tab['best']['shadowed share of line (N d / L)'],
      'share of the shaper line shadowed by the diodes (N x width / length, ASSUMED)',
      'PASS on paper: diodes along the line shadow N x width / length of it (0.32 / 0.08 / 0.02 for the ASSUMED cases), draw N x P (16 / 0.8 / 0.04 mW) and respond in about 11 / 3.3 / 1.1 ns (RC). More diodes catch more spread waste ( upper bound N/2 x two tip diodes) but shadow more: the best count is a trade, kept open. Absorption length in the media: needs_sim.',
      better='lower',table=tab,needs_sim=['absorption length in the media','diode wear'])
# 8. all-light lanes with real surfaces (roughness scatter)
def light_real_surfaces:
    lam=550e-9; tab={}; T=[]
    for sig in (1e-9,5e-9,20e-9):          # ASSUMED rms roughness
        for R0 in (0.95,0.98,0.995):
            for nb,lab in ((8.75,'thin'),(4.4,'2x wide')):
                th=math.radians(85)        # grazing: 5 deg beam -> 85 deg from normal
                Rs=R0*math.exp(-(4*math.pi*sig*math.cos(th)/lam)**2)
                t=Rs**nb; tab['sigma %g nm | R %.3f | %s'%(sig*1e9,R0,lab)]=r(t,4)
                if lab=='thin': T.append(t)
    T.sort
    return W(r(T[0]),r(st.median(T)),r(T[-1]),'thin-lane transmission after 8.75 bounces with real roughness (rms 1 / 5 / 20 nm ASSUMED, R 0.95-0.995, 550 nm, 5 deg beam)',
      'PASS on paper: at a 5 deg grazing beam the roughness loss term (4 pi sigma cos theta / lambda)^2 is tiny for 1-20 nm rms, so real-surface transmission stays close to the smooth figures (thin %.2f to %.2f). Rough or loose surfaces well above 50 nm rms, or steeper beams, lose more; loose sand scatters (set or smooth lanes needed). Coatings and dust: needs_sim.'%(T[0],T[-1]),
      better='higher',table=tab,needs_sim=['coatings','dust / contamination'])
# 9. dimples per medium (heat with fin efficiency; band-sized dimples)
def dimples_media:
    tab={}; g=[]
    for A in (1.2,1.5,1.9):
        for eta in (0.5,0.75,0.95):    # ASSUMED surface (fin) efficiency of the added dimple area
            h=1+(A-1)*eta; tab['area ratio %.1f | efficiency %.2f (ASSUMED)'%(A,eta)]=r(h,3); g.append(h)
    band={}
    for f_khz in (1,5,17.2):
        lamc=343/(f_khz*1e3); band['sound %.1f kHz: dimple size for 0.25 wavelength (mm)'%f_khz]=r(0.25*lamc*1e3,1)
    for f_ghz in (5,15,60):
        lamc=3e8/(f_ghz*1e9); band['radio %g GHz: dimple size for 0.25 wavelength (mm)'%f_ghz]=r(0.25*lamc*1e3,2)
    g.sort
    return W(r(g[0],3),r(st.median(g),3),r(g[-1],3),'heat-transfer gain from dimples = 1 + (area ratio - 1) x surface efficiency (ASSUMED)',
      'PARTIAL: dimples raise heat transfer by %.2f to %.2fx (area 1.2-1.9, efficiency ASSUMED 0.5-0.95), less than the area ratio. For sound or radio a dimple must be about a quarter wavelength to act (17 mm at 5 kHz in air; 5 mm at 15 GHz). In liquids, gels and powders dimples may clog or add drag: needs_sim (no clogging data).'%(g[0],g[-1]),
      better='higher',table=tab,band_sizes=band,needs_sim=['clogging in powders / pastes','drag in liquids'])
# 10. zigzag / wavy / curved per medium: drag and wear scale with arm length; crossings unchanged
def planform_media:
    arms={'straight':1.0,'curved (lag 90 deg, arc 1.11x, ASSUMED radius)':1.11,'wavy a/lambda 0.05':1.02,'wavy 0.1':1.09,'wavy 0.25':1.46,'zigzag 45 deg legs':1.414}
    law={'liquid (drag ~ length)':1.0,'gel (drag ~ length)':1.0,'granular (drag ~ length x depth)':1.0,'gas (drag ~ length)':1.0,'light (no drag; hit spacing only)':0.0}
    tab={a:{m:r(1+(L-1)*k,3) for m,k in law.items} for a,L in arms.items}
    v=sorted(set(x for d in tab.values for x in d.values if x>0))
    return W(r(v[-1],3),r(st.median(v),3),r(v[0],3),'drag / wear relative to a straight arm (first order: proportional to arm length; crossings per turn unchanged)',
      'PASS on paper: zigzag, wavy and curved arms keep crossings per turn and spread crossing instants (timing, load), at 1.02-1.46x the drag and wear of a straight arm in liquids, gels, gases and granular media; light lanes see no drag. Which planform is best per job stays open; every planform kept.',
      better='lower',table=tab)
# 11. all mats and states x all shapes x sizes x thickness x patterns: grid of first-order pieces (completed rebuilds x flow switch x drag), needs_sim kept
def all_media_shapes_grid:
    plan={'single bar':[1,1],'plus (+ or x)':[1,1,1,1],'star k=3':[1]*6,'star k=4':[1]*8,'star k=6':[1]*12,'2 full + 2 half':[1,1,.5,.5],'4 full + 2 half':[1,1,1,1,.5,.5]}
    def rebuild(arms,tau):
        N=400; tot=0
        for i in range(N):
            rr=(i+0.5)/N; n=sum(1 for L in arms if L>=rr); tot+=(2*rr/N)*comp(n,tau) if n else 0
        return tot
    media={'liquid (cube law)':lambda w:w**3,'gel n=0.5 (ASSUMED)':lambda w:w**4,'gel n=0.8 (ASSUMED)':lambda w:w**(2+1/0.8),'gas 10 um (slip)':lambda w:(w**3)*(1+6*0.0068/w)/(1+6*0.0068),
           'powder free-flowing (fill ratio, groove)':lambda w:1+4*0.5/math.tan(math.radians(28)),'light (2x wide: fewer bounces)':lambda w:(0.98**(8.75/w))/(0.98**8.75),
           'waves (cutoff moves 1/w)':lambda w:1/w,'magnetic / charged (field formed)':None,'set solid (reshape at manufacture)':None,'superfluid / supersolid / supergas':None,'plasma':None}
    shapes={'thin':1.0,'1.25x':1.25,'2x wide':2.0,'3x wide':3.0}
    patt={'plain':1.0,'zigzag 45':1.414,'wavy 0.1':1.09,'curved':1.11}
    tab={}; vals=[]
    for pk,arms in plan.items:
        for tk,tau in TAU.items:
            rb=rebuild(arms,tau)
            for mk,f in media.items:
                for sk,w in shapes.items:
                    for ak,L in patt.items:
                        key='%s | tau %s | %s | %s | %s'%(pk,tk,mk,sk,ak)
                        if f is None: tab[key]='needs_sim (no honest first-order switch figure for this medium)'; continue
                        sw=f(w) if w!=1.0 else 1.0
                        tab[key]={'rebuilds_per_turn':r(rb,3),'width_switch_effect':r(sw,3),'drag_vs_straight':r(L,3)}
                        vals.append(rb)
    vals.sort
    n_ns=sum(1 for v in tab.values if isinstance(v,str))
    return W(r(vals[0],3),r(st.median(vals),3),r(vals[-1],3),'completed rebuilds per turn over the grid (planforms x ASSUMED fill time); each cell also carries the medium width-switch effect and drag',
      'PARTIAL: %d grid cells computed (7 planforms x 3 fill times x 7 media x 4 widths x 4 patterns), %d cells needs_sim (magnetic/charged field forming, set solids in service, super-states, plasma: no honest first-order switch figure). Every planform, width, pattern and medium kept; none locked as the only best. Sand is one optional granular medium (claim 66), not required.'%(len(tab)-n_ns,n_ns),
      better='higher',grid_cells=len(tab),needs_sim_cells=n_ns,table=tab)
def MODELS_FOR(rows):
    return {'needs_386_jointed_load_seal_':jointed_load_seal,'needs_386_tilts_gel_super_plasma_':tilts_gel_super_plasma,
            'needs_386_prism_per_job_':lambda:prism_per_job(rows),'needs_386_gas_small_gaps_':gas_small_gaps,'needs_386_powders_repose_':powders_repose,
            'needs_386_set_solid_reshape_':set_solid_reshape,'needs_386_diodes_line_':diodes_line,'needs_386_light_real_surfaces_':light_real_surfaces,
            'needs_386_dimples_media_':dimples_media,'needs_386_planform_media_':planform_media,'needs_386_all_media_shapes_grid_':all_media_shapes_grid}
def master_rows:
    rows={}
    for l in open('/workspace/legal/INVENTIONS-MASTER.md',encoding='utf-8',errors='replace'):
        m=re.match(r'^\| *(\d+) *\|([^|]*)\|',l)
        if m and int(m.group(1)) not in rows: rows[int(m.group(1))]=m.group(2)
    return rows
MODELS=MODELS_FOR(master_rows)
if __name__=='__main__':
    import time,os
    os.umask(0o077); R={}
    for k,f in MODELS.items:
        t0=time.time; v=f; R[k]=v; print(k,'|',v['worst'],v['mid'],v['best'],'|',round(time.time-t0,2),'s')
    json.dump({'when':time.strftime('%Y-%m-%d %H:%M %Z'),'results':R},open('/workspace/legal/09-new-ideas/full-run-/RESULTS-386-LEFTOVERS-.json','w'),indent=1)
