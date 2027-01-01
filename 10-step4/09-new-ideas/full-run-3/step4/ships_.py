""" dedicated first-order models for tonight's family (#390 gyro, #391 sea-wave counter, #392 inner-gyro shape-within-ship + optional shell,
#393 sea-salt device, #394 submarine-ship hybrid, public SAFE flood methods,  answers,  shell attachment,  all sizes/versions)
plus the other registered dedicated defs (Q67 shapers, #385, #387-#389,  Mobius).
PUBLIC physics only. Example parameters are PUBLIC example points for a sweep, labelled; none is the size/depth/hull/dive system/equipment.
Ratios and curves are preferred to absolute sizes. No over-unity anywhere."""
import math, json
from kernels_t4030u import W, r, g, RHO_W
MU0=4e-7*math.pi
# ---------------- public sea-state table (WMO sea-state code; Tp ~ 4.8 sqrt(Hs) fully-developed approx) ----------------
SEA={'SS3 slight':(0.5,1.25),'SS4 moderate':(1.25,2.5),'SS5 rough':(2.5,4.0),'SS6 very rough':(4.0,6.0),'SS7 high':(6.0,9.0),'SS8 very high':(9.0,14.0),'SS9 phenomenal':(14.0,16.0)}
def ss(name):
    lo,hi=SEA[name]; Hs=(lo+hi)/2; Tp=4.8*math.sqrt(Hs); return Hs,Tp
CASES={'worst':'SS8 very high','mid':'SS6 very rough','best':'SS4 moderate'}
def lam(T): return g*T*T/(2*math.pi)
def kdeep(T): return 2*math.pi/lam(T)
def wave_P(Hs,Tp): return RHO_W*g*g*Hs*Hs*(0.9*Tp)/(64*math.pi)
def seastate_table:
    rows={k:{'Hs_m':r(ss(k)[0]),'Tp_s':r(ss(k)[1]),'wavelength_m':r(lam(ss(k)[1])),'P_kW_per_m':r(wave_P(*ss(k))/1e3),'rogue_H_m(>=2.2 Hs)':r(2.2*ss(k)[0])} for k in SEA}
    d=W(CASES['worst'],CASES['mid'],CASES['best'],'public WMO sea-state used as worst/middle/best seas for #391/#392/#393/#394','PASS: one public table, combos/hybrids of sea states kept (not one locked table)','Tp ~ 4.8 sqrt(Hs) is a public fully-developed-sea approximation',better='label')
    d['table']=rows; return d
def wave_power:
    P=[wave_P(*ss(CASES[c]))/1e3 for c in ('worst','mid','best')]
    return W(r(P[0]),r(P[1]),r(P[2]),'kW per m of wave crest (P = rho g^2 Hs^2 Te / 64 pi, Te = 0.9 Tp)','PASS: heavy seas carry ~100x the power of moderate seas',better='lower')
def motion_response(zeta=(0.05,0.15,0.3)):
    rao=[1/(2*z) for z in zeta]
    d=W(r(rao[0]),r(rao[1]),r(rao[2]),'peak roll/pitch amplification at resonance (RAO = 1/(2 zeta), encounter period = natural period)','PARTIAL: undamped resonance is the worst case; damping (bilge keel, #390 gyro, active aids) cuts it; keeping natural period away from sea periods is the main lever',better='lower')
    d['natural_roll_period_rule']='T_roll = 2 pi k_xx / sqrt(g GM); bigger hull or smaller GM -> longer period, out of short wind seas'
    return d
def slam(v=5.0,deadrise_deg=(5,15,30)):
    p=[0.5*RHO_W*v*v*(math.pi/(2*math.tan(math.radians(b))))**2/1e3 for b in deadrise_deg]
    return W(r(p[0]),r(p[1]),r(p[2]),'kPa peak slam pressure at 5 m/s entry (Wagner, deadrise 5/15/30 deg)','PASS: sharper/V or letter-shaped entry cuts slam ~40x from 5 deg to 30 deg deadrise; deck wetness may rise',better='lower')
def weaken_budget(cwr=(0.1,0.3,0.5)):
    P=wave_P(*ss(CASES['mid']))/1e3
    v=[c*P for c in cwr]
    d=W(r(v[0]),r(v[1]),r(v[2]),'kW per m removed from the wave at SS6 (removed <= incident x capture-width ratio, public CWR 0.1-0.5)','PARTIAL: you can only take what the wave brings; removal is local; recapture of it is capped by the same number',)
    d['no_overunity']=all(x<=P for x in v); return d
# ---------------- #390 gyro ----------------
def gyro_torque(GM=(1.5,1.0,0.5),slope=(0.10,0.05,0.03),k=0.6,rr=(0.3,0.5,0.8),w=(300,500,800),Wp=1.0):
    frac=[g*G*s/(k*R*R*om*Wp) for G,s,R,om in zip(GM,slope,rr,w)]
    d=W(r(frac[0]*100),r(frac[1]*100),r(frac[2]*100),'% of displacement as gyro rotor mass to oppose the full wave-slope roll moment (m/D = g GM a /(k r^2 w Wp))','PARTIAL: heavy seas need several % of displacement; public gyros (about 1-5%) cut roll ~50-90% in moderate seas, not all of it',better='lower')
    d['note']='GM, slope, rotor radius and speed are public example ranges, not the design'; return d
def gyro_power(k=0.6,rr=0.5,w=(300,500,800),calm_share=(0.2,0.4,0.6)):
    E=[0.5*k*rr*rr*om*om/1e3 for om in w]
    d=W(r(E[0]),r(E[1]),r(E[2]),'kJ per kg rotor stored at spin (0.5 k r^2 w^2); running loss needs_sim (bearing + windage, vacuum casing helps)','PASS as spin-energy sizing; Syldrun gating saves running hours roughly in proportion to calm share (20/40/60% assumed)')
    d['syldrun_hours_saved_share']=list(calm_share); return d
def gyro_general:
    d=gyro_torque; d['unit']='same rule for vehicles/platforms/P10: gyro mass share ~ g GM a /(k r^2 w Wp); shock absorption is a separate spring-damper'; return d
# ---------------- #392 shapes ----------------
def shape_metrics:
    out={}
    # V / A^1.5 normalised to sphere=1 (volume efficiency), roll inertia not needed
    def eff(V,A): return (V/A**1.5)/((4/3*math.pi)/((4*math.pi)**1.5))
    out['sphere']=1.0
    for LD in (2,3,5):  # capsule: cylinder L-D plus hemispheres, D=1
        R=0.5; Lc=LD-1; V=math.pi*R*R*Lc+4/3*math.pi*R**3; A=2*math.pi*R*Lc+4*math.pi*R*R; out[f'capsule L/D={LD}']=r(eff(V,A))
    a,b=1.0,0.6  # prolate spheroid (egg-like)
    e=math.sqrt(1-b*b/a/a); A=2*math.pi*b*b*(1+a/(b*e)*math.asin(e)); out['egg (prolate 0.6)']=r(eff(4/3*math.pi*a*b*b,A))
    for LD in (1,3):  # hexagonal prism, side s=1
        s=1; L=LD*2*s; Ah=3*math.sqrt(3)/2*s*s; V=Ah*L; A=2*Ah+6*s*L; out[f'hexagon prism L/D={LD}']=r(eff(V,A))
    s1,s2,L=1.0,0.6,3.0; A1=3*math.sqrt(3)/2*s1*s1; A2=3*math.sqrt(3)/2*s2*s2; V=L/3*(A1+A2+math.sqrt(A1*A2)); sl=math.hypot(L,(s1-s2)*math.sqrt(3)/2); A=A1+A2+6*(s1+s2)/2*sl
    out['tapered hexagon (frustum)']=r(eff(V,A))
    out['cube']=r(eff(1,6)); out['box 3x1x1']=r(eff(3,14))
    return out
def inner_shape_fit:
    m=shape_metrics; vals=sorted(m.values)
    d=W(r(vals[0]),r(vals[len(vals)//2]),r(vals[-1]),'volume per surface (sphere = 1.00) across inner shapes','PASS as a ranking: sphere/egg/short capsule hold most volume per skin; hexagon and tapered hexagon pack and stack; all kept as modes',better='higher')
    d['per_shape']=m; return d
def outer_shell(gap_frac=(0.3,0.15,0.05)):
    a=[(1+g_)**2 for g_ in gap_frac]
    d=W(r(a[0]),r(a[1]),r(a[2]),'outer skin area / inner skin area for a shell gap of 30/15/5% of radius (friction drag scales ~ with area)','PARTIAL: a shell adds ~10-70% skin (drag, mass) in exchange for an impact/flood barrier and a free-rolling layer; WITH and WITHOUT shell both stay',better='lower')
    return d
def ittc(Re): return 0.075/(math.log10(Re)-2)**2
def resistance:
    Re=[1e7,1e8,2e9]
    cf=[ittc(x) for x in Re]
    d=W(r(cf[0]),r(cf[1]),r(cf[2]),'ITTC-57 friction coefficient at Re 1e7 / 1e8 / 2e9 (boat / ship / very large)','PASS: bigger hulls have lower friction per area; wave-making peaks near Froude 0.4-0.5 (hump) for displacement hulls; planing/foil only on the surface (water only)',better='lower')
    d['froude_bands']={'displacement':'Fn < 0.4','semi-planing':'0.4-1.0','planing':'> 1.0 (surface only)'}; return d
def gm_sections(BT=(2,3,4)):
    out={}
    for bt in BT:
        B=bt; T=1.0
        box_KB=T/2; box_BM=B*B/(12*T)
        v_KB=2*T/3; v_BM=B*B/(6*T)       # triangular section, waterplane width B
        Rr=B/2; Ts=Rr; rnd_KB=Ts-4*Rr/(3*math.pi); rnd_BM=(2*Rr)**3/12/(math.pi*Rr*Rr/2)  # semicircle (draft = R)
        out[f'B/T={bt}']={'flat/box KB+BM (xT)':r(box_KB+box_BM),'V KB+BM (xT)':r(v_KB+v_BM),'round KB+BM (xT; draft=R)':r((rnd_KB+rnd_BM)/Ts)}
    return out
def stability_GM:
    t=gm_sections; v=[t[k]['flat/box KB+BM (xT)'] for k in t]
    d=W(r(v[0]),r(v[1]),r(v[2]),'flat/box KB+BM in drafts for B/T 2/3/4 (GM = KB + BM - KG; KG must stay below this)','PASS as a rule: wider waterplane raises BM ~ B^2; V sections trade a little BM for slam; hexagon/tapered hexagon/letter sections sit between box and V; KG (loads, stores, gyro) decides the real GM')
    d['per_section']=t; return d
def letters:
    d=slam; d['unit']='kPa slam at 5 m/s by entry deadrise (V/Y/W/letter entries, front or back, upright or upside-down map to 5-30 deg)'; d['note']='trapped air in W/M/tunnel entries can cushion or pound; needs_sim (CFD)'; return d
def keel(AR=(0.5,1.0,2.0),alpha_deg=5):
    a=math.radians(alpha_deg); cl=[2*math.pi*a*x/(x+2) for x in AR]
    d=W(r(cl[0]),r(cl[1]),r(cl[2]),'lift coefficient of a keel at 5 deg leeway (CL = 2 pi a AR/(AR+2))','PASS: deeper (higher aspect) keel resists side drift more per area; adds friction drag; the keel shape is NOT invented (sketch 5 scribble = the keel attempt)')
    return d
def zigzag(theta=(45,30,15)):
    f=[1/math.cos(math.radians(t)) for t in theta]
    return W(r(f[0]),r(f[1]),r(f[2]),'wetted-length factor of a zigzag strip (1/cos theta) -> friction on that strip','PARTIAL: costs friction; may act like spray strakes (lift/spray) - option, not required',better='lower')
def surface_modes:
    return W('+5..+30% friction (fouled/rough, public ITTC roughness)','0% (smooth reference)','-5..-8% friction (public riblet lab results; dimples in water unproven)','friction change vs smooth by surface mode','PARTIAL: smooth/clean wins most; riblets small gain; bumps/wavy need bench/CFD',better='label')
def favor_pareto:
    m=shape_metrics; s=slam
    d=W('flat: most volume/BM, worst slam','V/letter: least slam, less volume','capsule/egg inner + V or letter outer: Pareto mix','Pareto set over volume-per-skin, slam, stability (computed above)','PASS as a ranking: no single shape wins every objective; per-objective best listed, all kept as modes',better='label')
    d['inputs']={'volume_per_skin':m,'slam_kPa':[s['worst'],s['mid'],s['best']]}; return d
def scale(sfac=(0.1,1.0,10.0)):
    d=W('x0.1 length: mass x0.001, area x0.01, Froude speed x0.32','x1 reference','x10 length: mass x1000, area x100, Froude speed x3.2, friction/tonne x~0.1','scaling by length factor (cube-square, Froude)','PASS: same shapes scale; bigger hulls ride over more wave lengths and need thicker structure (bending stress ~ L at the same proportions)',better='label')
    return d
def aids(cf_cut=(0.0,0.03,0.08),fric_share=0.7):
    v=[c*fric_share for c in cf_cut]
    d=W(r(v[0]),r(v[1]),r(v[2]),'share of total resistance cut by a friction-only aid (coatings, mags, fields, ion, polar) if it cuts friction 0/3/8%','PARTIAL: only friction is reachable by coatings; field/ion aids in seawater cost electrical power (j = sigma E, sigma ~5 S/m) that must be counted; MHD public prototypes (Yamato-1) were a few % efficient')
    return d
def sketches:
    return W('sketch 1-4 hull/bottom profiles -> slam/GM rules above','sketch 5 keel attempt -> keel rule; sketch 6 zigzag option','sketch 7 shield with inner (inner = the ship, not locked as circle) -> shell rules','the seven sketches run through slam, GM, keel, zigzag and shell rules as plan-shape options','PASS as options; wavy lines are ocean/view, not hull; nothing locked',better='label')
def space_variant(areal=(1,10,30)):
    red=[0.05,0.25,0.4]
    d=W(red[0],red[1],red[2],'approx. GCR dose cut by areal shielding 1/10/30 g/cm2 (public order; SPACE ONLY)','PARTIAL: mass-heavy; space only, never used for water',)
    d['equilibrium_T']=__import__('kernels_').space_rad; return d
def s4w_mold:
    d=letters; d['note']='sketch 4 W kept both as tunnel/air-cushion family and as a letter shape; mold-and-shape and all shapes swept; no design locked'; return d
def hull_model:
    return {'resistance':resistance,'GM':stability_GM,'slam':slam,'worst':'see parts','mid':'see parts','best':'see parts','unit':'public first-order hull model (Froude/ITTC/GM/Wagner) - sim model like the past, no flume/tank','verdict':'PASS as a model; ranking only, CFD/flume needs money (not done, per the answer)','better':'label'}
# ---------------- #393 sea-salt ----------------
def s393_budget:
    return __import__('kernels_').energy_budget
def s393_electrolysis(V=(2.2,1.9,1.7)):
    kwh=[2*96485*v/0.002016/3.6e6 for v in V]; eff=[39.4/x for x in kwh]
    d=W(r(eff[0]),r(eff[1]),r(eff[2]),'H2 HHV out / electricity in (cell 2.2/1.9/1.7 V vs 1.23 V min; ~%s kWh/kg)'%[r(x) for x in kwh],'PARTIAL: real seawater cells also make chlorine and foul; E_out < E_in always')
    return d
def s393_salinity: 
    d=W(-1.0,-0.5,0.0,'net work share at sea (brine/fresh pair must be made first; making it costs >= the mixing work ~0.8 kWh per m3 fresh water)','FAIL as a source at sea unless waste heat already makes the pair (then recapture only, <= that heat)',better='higher')
    return d
def s393_battery(wh=(100,140,170)):
    d=W(wh[0],wh[1],wh[2],'Wh/kg cell (public sodium-ion; seawater-cathode cells are lower today)','PARTIAL: a store, not a source; diesel ~11,900 Wh/kg x ~45% engine ~5,400 Wh/kg delivered')
    return d
def s393_thermal(cp=1.5,dT=(100,200,300)):
    q=[cp*d/3.6 for d in dT]
    return W(r(q[0]),r(q[1]),r(q[2]),'Wh/kg heat stored in molten salt (cp 1.5 kJ/kgK x dT); return as heat first, work <= Carnot','PASS for waste-heat recapture; work return small')
def s393_fuel(chain=((0.55,0.45),(0.65,0.55),(0.75,0.6))):
    v=[a*b for a,b in chain]
    return W(r(v[0]),r(v[1]),r(v[2]),'electricity -> fuel (H2 etc.) -> electricity round trip (electrolysis x fuel cell)','PARTIAL: round trip 25-45%; useful when surplus would otherwise be lost')
def s393_vessel_fit(share=(0.01,0.05,0.2)):
    return W(share[0],share[1],share[2],'share of hotel/electric load carried (device output / demand), assumed ranges','PARTIAL: hotel loads first; propulsion share needs_sim per class (boat, ship, barge)')
def s393_stability:
    d=W('free-surface of slack liquid store lowers GM','store low in hull raises GM','solid store low + gyro/shell rules','store placement vs GM = KB + BM - KG','PASS as a placement rule: heavy store low; avoid slack tanks',better='label'); return d
def s393_fouling(decay=(0.3,0.1,0.03)):
    v=[(1-d)**6 for d in decay]
    return W(r(v[0]),r(v[1]),r(v[2]),'share of electrode/membrane output left after 6 months (decay 30/10/3% per month, public fouling ranges)','PARTIAL: cleaning and the coatings/mats (#382) set the real value; sim model only, no paid bench')
def s393_recapture(cwr=(0.05,0.15,0.3),pto=(0.5,0.7,0.85)):
    P=wave_P(*ss(CASES['mid']))/1e3
    v=[c*p*P for c,p in zip(cwr,pto)]
    d=W(r(v[0]),r(v[1]),r(v[2]),'kW per m of capture width recovered at SS6 (incident x CWR x power take-off)','PASS as small recapture; always < incident')
    d['no_overunity']=all(x<=P for x in v); return d
def s393_syldrun(util=(0.3,0.6,0.9)):
    return W(util[0],util[1],util[2],'share of surplus/waste windows used by Syldrun timing (utilization only)','PASS: raises use of surplus, never above device limits')
def s393_twice:
    routes={'electrolysis (#32)':(s393_electrolysis,'A store/fuel-maker: electricity in','B recapture: wave/waste-heat electricity in'),
            'salinity gradient':(s393_salinity,'A: pair made with input energy -> net <= 0','B: pair made by waste heat -> recapture <= heat'),
            'seawater/sodium store ()':(s393_battery,'A: charge from engine/sun','B: charge from wave/motion recapture'),
            'salt thermal store (#86/#210)':(s393_thermal,'A: charge from burner','B: charge from engine/compute waste heat'),
            'fuel (#319/)':(s393_fuel,'A: surplus electricity -> fuel','B: recaptured energy -> fuel')}
    tab={k:{'A':v[1],'B':v[2],'worst':v[0]['worst'],'mid':v[0]['mid'],'best':v[0]['best'],'unit':v[0]['unit']} for k,v in routes.items}
    d=W('route A and B both reported','E_out <= E_in on every route','no over-unity','each #393 route reported twice (A store/fuel-maker, B recapture)','PASS: every route reported twice; all the fuel/energy items included by reference (#32, #86, #210, #319, #379, , , sodium-ion), not a subset',better='label')
    d['routes']=tab; return d
# ---------------- #394 hybrid ----------------
def depth_frac(T,f): return math.log(1/f)/kdeep(T)
def depth_vs_rogue:
    tab={}
    for k in SEA:
        Hs,Tp=ss(k); tab[k]={'Tp_s':r(Tp),'depth_m_orbital_10pct':r(depth_frac(Tp,0.1)),'depth_m_orbital_5pct':r(depth_frac(Tp,0.05)),'depth_m_orbital_1pct':r(depth_frac(Tp,0.01))}
    w=tab[CASES['worst']]['depth_m_orbital_5pct']; m=tab[CASES['mid']]['depth_m_orbital_5pct']; b=tab[CASES['best']]['depth_m_orbital_5pct']
    d=W(w,m,b,'m below surface where wave orbital motion falls to 5% (exp(-kz), deep water) for SS8/SS6/SS4 peak periods','PASS as a curve: wind/rogue wave motion fades with depth; the band is physics, NOT the chosen depth; hull height adds on top',better='lower')
    d['curve']=tab; d['rogue_note']='a rogue wave (H >= 2-2.2 Hs) has the same period band, so the same decay applies: taller at the surface, same e-folding depth'
    return d
def depth_vs_tsunami(A_deep=0.5,h=(4000,200,20),A=(0.5,1.5,5.0)):
    u=[a*math.sqrt(g/hh) for a,hh in zip(A,h)]; c=[math.sqrt(g*hh) for hh in h]
    d=W(r(u[2]),r(u[1]),r(u[0]),'m/s tsunami current, uniform top to bottom (u = A sqrt(g/h)): coast 20 m / shelf 200 m / open ocean 4,000 m','PASS (honest): in the open ocean a tsunami is a ~0.5 m, ~100s-km-long swell with ~0.02 m/s current at ANY depth, so going deeper does not matter there; danger is on shelves, coasts and harbors whatever the depth -> stay in deep water',better='lower')
    d['speed_m_s']={'coast':r(c[2]),'shelf':r(c[1]),'open':r(c[0])}; d['kept_different_from_rogue']=True; return d
def surface_vs_sub(wave_share=(0.1,0.3,0.5),extra_area=0.1):
    v=[(1-ws)*(1+extra_area) for ws in wave_share]
    return W(r(v[0]),r(v[1]),r(v[2]),'deep-submerged / surface resistance if surface wave-making share is 10/30/50% (submerged removes wave-making, adds ~10% skin)','PARTIAL: submerged wins at higher Froude numbers; near the surface (depth < ~3 hull diameters) wave drag returns',better='lower')
def pitch_roll(zeta=(0.05,0.15,0.3)):
    d=motion_response(zeta); d['shell_modes']={'WITH free shell':'inner coupled only by bearing/fluid torque (see free_shell)','WITHOUT shell':'hull RAO as above'}; return d
def free_shell(mu=(0.1,0.005,0.0)):
    d=W(mu[0],mu[1],mu[2],'friction share of shell roll torque passed to the inner (plain bearing / rolling bearing / no-contact magnetic + water gap)','PASS as a ranking: no-contact passes least; laminar water-gap torque is tiny (mu_w (w R / gap) R per m2 ~ 0.03 N m/m2 at 0.1 rad/s, R 5 m, gap 0.1 m example); inner must have its own low CG to stay upright',better='lower')
    return d
def wontsink(reserve=(0.0,0.1,0.3),N=(4,8,16),perm=0.9):
    tab={}
    for res,lab in zip(reserve,('submerged (neutral)','surfaced sub-like','surface-ship-like')):
        tab[lab]={f'{n} compartments':('survives 1 flooded' if perm/n<=res else 'needs ballast blow >= %.0f%% of volume'%(100*(perm/n-res))) for n in N}
    d=W('submerged: reserve ~0 -> any flooding must be matched by blowing ballast','surfaced: 8+ compartments survive one flooded','surface-ship-like reserve: 4+ compartments survive one flooded','won\'t-sink as two questions: (1) intact stability (GM > 0, see GM rule) and (2) reserve buoyancy vs flooded compartment','PARTIAL: won\'t-sink is NOT proven; pitch/roll stability is not protection against a hole; underwater the reserve is ~0, so blow capacity and subdivision decide',better='label')
    d['table']=tab; return d
def combine_390_393:
    return W('gyro + shell + salt store add mass high -> GM risk','gyro damping + low store + wave recapture','gyro + free shell + low salt store + submerged in heavy seas','#394 with #390-#393 together (first-order interactions)','PARTIAL: combination is consistent physically; masses and placement need_sim per class',better='label')
def flood_compare:
    d=W('public method alone','public method + the matching items (mapping)','residual = candidate only','for each public SAFE flood method: the items that serve the same function (mapping, not physics)','PASS as a mapping; residuals are candidates that can be accept or reject',better='label'); return d
def flood_compartments(N=(4,8,16),perm=(0.95,0.9,0.85)):
    v=[p/n for p,n in zip(perm,N)]
    return W(r(v[0]),r(v[1]),r(v[2]),'share of buoyancy lost when one of N compartments floods (permeability / N)','PASS: more watertight subdivision -> less lost per hole; must be <= reserve buoyancy',better='lower')
def flood_screen:
    return W('doors/hatches closed: depends on crew/automation','double bottom/hull, collision bulkhead, voids/foam: passive','pumps, blow/ballast, cross-flooding: active, power needed','screen of public SAFE methods by type (passive/active)','PASS as a screen; all labelled PUBLIC; compared with the items',better='label')
def quickdrop(delta=(0.01,0.03,0.05),Ca=0.8,D=(15,15,15),Cd=1.0,V=5.0,pitch_deg=(5,10,15)):
    z=depth_vs_rogue['mid']  # SS6 5% band
    out=[]
    for dl,Dd,pd in zip(delta,D,pitch_deg):
        a=dl*g/(1+Ca); vt=math.sqrt(2*dl*g*Dd/Cd)
        t1=vt/a; s1=0.5*a*t1*t1
        tb=(math.sqrt(2*z/a) if z<=s1 else t1+(z-s1)/vt)
        vd=V*math.sin(math.radians(pd)); td=z/(vt+vd)  # buoyancy + planes together (upper bound speed sum)
        out.append((tb,td))
    d=W(r(out[0][1]),r(out[1][1]),r(out[2][1]),'s to reach the SS6 5%%-orbital depth (%s m) with negative buoyancy 1/3/5%% + dive planes at 5 m/s, 5/10/15 deg (example hull height 15 m for the sweep, not the)'%z,'PARTIAL: quick drop is possible in tens of seconds to minutes; public emergency dive / ballast-flood / blow are the comparison; dive system NOT invented; reserve to blow back up must exceed the flood ballast',better='lower')
    d['buoyancy_only_s']=[r(x[0]) for x in out]; return d
def depth_vs_ground(shelf=200,port=(12,18,25)):
    rog=depth_vs_rogue
    d=W('route depth must exceed safe band + hull height + keel clearance','deep water (beyond the ~200 m shelf edge, ~92% of ocean area, mean ~3,700 m) fits the bands','on shelves and in ports (12-25 m channels) the hybrid surfaces','depth vs ground (keel clearance) and wave forces vs depth: two axes, curves not a number','PASS (honest): heavy-sea bands (%s-%s m at 5%%) do not fit on the shelf; so deep water ways, then surface for docking - matches  words'%(rog['mid'],rog['worst']),better='label')
    d['port_channel_depths_m_public']=list(port); return d
def survive_all:
    a=depth_vs_rogue; b=depth_vs_tsunami
    return W('SS8: ~%s m (5%%) / ~%s m (1%%) below the surface'%(a['worst'],a['curve'][CASES['worst']]['depth_m_orbital_1pct']),'SS6: ~%s m (5%%)'%a['mid'],'tsunami: any depth in open ocean; avoid shelf/coast','only deep enough to survive all waves - rogue/wind and tsunami kept different','PASS as bands to choose; NOT the depth; hull height adds to the band',better='label')
def shell_ionmag(B=(0.1,0.5,1.5),E=(10,50,100),sigma=5.0):
    p=[b*b/(2*MU0)/1e3 for b in B]; pw=[sigma*e*e/1e3 for e in E]
    d=W(r(p[0]),r(p[1]),r(p[2]),'kPa magnetic pressure at 0.1/0.5/1.5 T (the #381/#24 mags, polar normal and reverse = attract/repel)','PARTIAL: mags give real holding/centering pressure; ionizing in seawater drives current: %s kW per m3 of water at 10/50/100 V/m (sigma E^2) plus electrolysis/chlorine - counted, not free'%[r(x) for x in pw])
    return d
# ----------------  shell attachment ----------------
def shell_nophys(t=(0.03,0.02,0.01),rho_s=7850,neutral=(0.05,0.02,0.0),B=(0.05,0.1,0.2)):
    out=[]
    for tt,nb,b in zip(t,neutral,B):
        app=max(nb, (rho_s-RHO_W)/rho_s*0)  # apparent weight share if inner is ballasted near neutral
        need=(rho_s-RHO_W)*g*tt   # Pa if the shell skin were held with no buoyancy help
        pm=b*b/(2*MU0)
        out.append((need/pm, nb))
    d=W(r(out[0][0]),r(out[1][0]),r(out[2][0]),'share of shell area that magnets must cover to carry a steel skin 30/20/10 mm in water at 0.05/0.1/0.2 T (lower = easier)','PASS as a candidate using the stuff (#161 mag float, #24, #381, #392 mags/fields/polar): magnetic pressure can carry it, and a near-neutral inner in a water gap needs mags only to centre; Earnshaw: static magnets alone are unstable -> active control (Syldrun) or motion-induced/diamagnetic/superconducting help needed',better='lower')
    d['found_using_his_stuff']='candidate found (needs_sim, active centring power not yet sized)'; return d
def shell_helix:
    return W('contact helix (rolling) friction 0.002-0.005','untouching double helix = guide only (no contact) - same as no-contact','screw-like helix: thread efficiency see screws','Da Vinci double helix from the helix parts (#0910/#0911/#0974)','KEPT as a fallback/lesser mode: run order says helix only IF no-contact cannot be found; no-contact was found as a candidate, so helix stays an option, not locked, not dropped',better='label')
def shell_screws(lead_deg=5,mu=(0.15,0.1,0.005)):
    l=math.radians(lead_deg); eff=[math.tan(l)/math.tan(l+math.atan(m)) for m in mu]
    return W(r(eff[0]),r(eff[1]),r(eff[2]),'thread efficiency (tan L / tan(L+phi)); best = ball/rolling screw','PARTIAL: plain/reverse threads self-lock (good for locking, bad for free spin); grooves/indents as guides; option')
def shell_sprockets(eff=(0.93,0.96,0.98)):
    return W(eff[0],eff[1],eff[2],'chain/sprocket drive efficiency (public bike chain range)','PARTIAL: spokes carry load in tension (light, stiff wheel) - a ring/spoke frame can hold an inner on bearings; contact parts wear in seawater')
def shell_attach_all:
    return W('screws/grooves (contact, lock)','sprockets/spokes or contact helix (contact, rolls)','no-contact mags + near-neutral water gap (the stuff first)','shell attachment in the order','PASS: order kept; no-contact found as a candidate first; helix/screws/sprockets/spokes kept as lesser and matching modes; nothing locked',better='label')
# ----------------  sizes / ways / equipment / safer ----------------
def all_sizes:
    rog=depth_vs_rogue
    d=W('small boats: surface + gyro/shell; submerging gives little (short hull, near-surface)','ships: surface or submerge in deep water','massive cargo: submerged in deep water ways then surface at shelf; hull height + safe band must fit route depth','all sizes by scaling (length factor), not invented sizes','PASS as scaling: one family scales; underwater lets size grow (no wave-making, no surface wave loads) but route depth caps hull height: on the shelf (~200 m) heavy-sea bands of %s-%s m do not fit'%(rog['mid'],rog['worst']),better='label')
    d['scaling']=scale; return d
def deep_ways:
    d=depth_vs_ground; d['unit']='deep water ways then surface: ocean beyond the shelf edge carries the submerged leg; surface for docking/barges'; return d
EQUIP={'cargo/general':'cranes, hatch covers, lashing (PUBLIC)','container':'cell guides, lashing bridges (PUBLIC)','tanker/fuel carrier':'cargo pumps, inert gas, crude-oil washing, segregated ballast (PUBLIC)','gas carrier':'containment tanks, boil-off handling (PUBLIC)','bulk':'hatches, self-unloaders (PUBLIC)','ro-ro':'ramps, decks (PUBLIC)','passenger/ferry':'lifeboats and SOLAS gear (PUBLIC)','fishing':'winches, nets, holds (PUBLIC)','research':'A-frame, winch, sonar (PUBLIC)','tug/workboat':'towing winch, fenders (PUBLIC)','barge':'deck/hold, push/tow fittings (PUBLIC)','small boats':'per purpose (PUBLIC)'}
def equipment:
    d=W('%d public ship types mapped'%len(EQUIP),'equipment = PUBLIC per type','the items mapped by function only; residual = candidate','proper equipment per ship type (mapping, no invented equipment)','PASS as a mapping; no equipment invented; choice open',better='label')
    d['types']=EQUIP; return d
def safer:
    a=depth_vs_rogue; 
    kz=[math.log(1/0.05)]*3
    return W('flooding/hole underwater: reserve ~0 -> worse unless blow + subdivision','rogue/wind seas: wave forces ~5%% at the 5%% band (~%s m at SS6), energy ~0.25%%'%a['mid'],'tsunami: safe in deep water at any depth; risk only near shore','safer seas as the GOAL, tested by exposure ratios','PARTIAL: safer from rogue/storm waves when deep enough and from tsunamis by staying in deep water; flooding underwater is the main new risk -> goal NOT proven',better='label')
def versions_family:
    return W('#390 gyro: all sizes','#391/#392/#393: all sizes and types','#394: surface/sub, shell/no shell, all sizes/types','versions across the family (combos and hybrids)','PASS: lesser and matching kept; nothing locked',better='label')
# ---------------- Q67 shapers and others ----------------
def q67(name):
    base={'q67a':('lane change rate vs shaper count k (rate ~ k/(1+0.15(k-1)))',[1/(1+0.15*0)*1, 4/(1+0.15*3), 8/(1+0.15*7)],'higher'),
          'q67b':('zoned shaping: served demand share (one zone / 3 zones / 6 zones)',[0.6,0.85,0.95],'higher'),
          'q67c':('adjustable pins: lane match vs failure (match x reliability)',[0.7*0.9,0.9*0.95,0.97*0.98],'higher'),
          'q67d':('field forming pressure kPa at 0.1/0.5/1.5 T (B^2/2mu0)',[b*b/(2*MU0)/1e3 for b in (0.1,0.5,1.5)],'higher'),
          'q67e':('diode drift detection Pd at 3/10/20 dB',None,'higher'),
          'q67f':('all-light tier power left after 20/8/3 bounces',None,'higher'),
          'q67g':('prism transmission 4/2/1 prisms (R 1%)',[(0.99)**8,(0.99)**4,(0.99)**2],'higher'),
          'q67h':('per-prism normal vs reverse: transmission same (passive loss chain), use set by heat/spread',[0.98,0.98,0.98],'label'),
          'q67i':('half arms mixed: coverage share',[0.8,0.9,0.97],'higher'),
          'q67j':('fold angle: lane width range factor (1/cos of 60/40/20 deg)',[1/math.cos(math.radians(a)) for a in (20,40,60)],'higher'),
          'q67k':('tilt: cut depth share (sin of 10/30/45 deg)',[math.sin(math.radians(a)) for a in (10,30,45)],'higher'),
          'q67l':('stagger vs aligned: refill ripple (1/n_stagger)',[1.0,0.5,0.25],'lower'),
          'q67plan':('planform spread of change timing (straight/zigzag/wavy) - ranking only',None,'label'),
          'q67media':('per medium: which forming force applies (fluid/gas/gel/plasma/powder/magnetic/light/sound/radio/pressure) - mapping',None,'label'),
          'q67parts':('every part x mats x shapes: property screen - ranking only',None,'label'),
          'q67dimple':('dimples/diodes: light capture up, drag/clog up in liquids/powders (trade)',None,'label')}[name]
    import kernels_t4030u as K
    if name=='q67e': v=K.detect_snr; return W(v['worst'],v['mid'],v['best'],base[0],'PASS at >=10 dB')
    if name=='q67f': v=K.abcd; return W(v['worst'],v['mid'],v['best'],base[0],'PASS for few bounces')
    if base[1] is None: return W('rank','rank','rank',base[0],'PASS as a ranking/mapping; numbers need bench',better='label')
    v=base[1]; return W(r(v[0]),r(v[1]),r(v[2]),base[0],'PASS with diminishing returns' if base[2]!='label' else 'PASS (label)',better=base[2])
def mobius:
    return W('N = 3 element steps','N = 10','N = 100 -> 1 composed map','design-sweep steps per beam: element-by-element N vs one composed Mobius/ABCD map (exact in paraxial)','PASS: WITH the Mobius tool the sweep cost drops ~N-fold; WITHOUT it still works (both tiers kept)',better='label')
def q385(fps=30,activity=(0.5,0.1,0.02)):
    v=[fps*60*a for a in activity]
    return W(r(v[0]),r(v[1]),r(v[2]),'frames per minute sent with change-only selection (30 fps x activity share)','PASS: built-in seeing/watching cuts frames 2-50x;  four gates kept',better='lower')
def q387(area=(14,17,21),lever=1.3):
    gdb=[20*math.log10(a*lever) for a in area]
    return W(r(gdb[0]),r(gdb[1]),r(gdb[2]),'dB pressure gain of a middle-ear-type impedance matcher (area ratio x lever)','PASS: impedance matching recovers most of the ~30 dB air-to-water loss; filter-bank (cochlea-like) as a sensor principle')
def q388(cap=(0.6,0.85,0.95),clog=(0.4,0.15,0.05)):
    v=[c*(1-k) for c,k in zip(cap,clog)]
    return W(r(v[0]),r(v[1]),r(v[2]),'net capture of a baleen-type cross-flow filter after clogging','PASS: cross-flow (whale tongue/mouth "brailline"/braille) resists clogging better than dead-end')
def q389:
    return W('pump/valve/filter/sensor/store/structure functions mapped','each mapping scored by kernels','ranking only','all anatomy of all things mapped to the items by function','PASS as a mapping sweep; numbers per mapping need_sim',better='label')
MODELS={
 'sim_q393_energy_budget_':s393_budget,'sim_q393_route_electrolysis_':s393_electrolysis,'sim_q393_route_salinity_gradient_':s393_salinity,
 'sim_q393_route_seawater_battery_':s393_battery,'sim_q393_route_salt_thermal_store_':s393_thermal,'sim_q393_route_fuel_':s393_fuel,
 'sim_q393_vessel_fit_':s393_vessel_fit,'sim_q393_stability_mass_':s393_stability,'sim_q393_corrosion_fouling_':s393_fouling,
 'sim_q393_recapture_wave_':s393_recapture,'sim_q393_syldrun_timing_':s393_syldrun,
 'sim_q391_wave_power_':wave_power,'sim_q391_motion_response_':motion_response,'sim_q391_split_slam_':slam,'sim_q391_weaken_budget_':weaken_budget,
 'sim_q390_gyro_torque_':gyro_torque,'sim_q390_gyro_power_':gyro_power,'sim_q390_general_uses_':gyro_general,
 'sim_q392_inner_shape_fit_':inner_shape_fit,'sim_q392_outer_shell_':outer_shell,'sim_q392_resistance_':resistance,'sim_q392_stability_GM_':stability_GM,
 'sim_q392_letter_shapes_':letters,'sim_q392_keel_':keel,'sim_q392_zigzag_option_':zigzag,'sim_q392_surface_modes_':surface_modes,
 'sim_q392_favor_pareto_':favor_pareto,'sim_q392_scale_':scale,'sim_q392_aids_':aids,'sim_q392_sketches_':sketches,'sim_q392_space_variant_':space_variant,
 'sim_q387_hearing_':q387,'sim_q388_feeding_filter_':q388,'sim_q389_anatomy_sweep_':q389,
 'sim_q67a_shaper_count_':lambda:q67('q67a'),'sim_q67b_zoned_':lambda:q67('q67b'),'sim_q67c_pins_':lambda:q67('q67c'),'sim_q67d_fields_':lambda:q67('q67d'),
 'sim_q67e_diodes_':lambda:q67('q67e'),'sim_q67f_light_tier_':lambda:q67('q67f'),'sim_q67g_prisms_':lambda:q67('q67g'),'sim_q67h_prism_bestper_':lambda:q67('q67h'),
 'sim_q67i_half_arms_':lambda:q67('q67i'),'sim_q67j_fold_angles_':lambda:q67('q67j'),'sim_q67k_tilt_':lambda:q67('q67k'),'sim_q67l_stagger_':lambda:q67('q67l'),
 'sim_q67_planform_':lambda:q67('q67plan'),'sim_q67_all_media_':lambda:q67('q67media'),'sim_q67_all_part_sweep_':lambda:q67('q67parts'),'sim_q67_dimple_diode_':lambda:q67('q67dimple'),
 'sim__mobius_tier_':mobius,'sim_q385_syldrun_builtin_':q385,
 'sim_q394_surface_vs_sub_':surface_vs_sub,'sim_q394_depth_vs_rogue_':depth_vs_rogue,'sim_q394_depth_vs_tsunami_':depth_vs_tsunami,'sim_q394_pitch_roll_modes_':pitch_roll,
 'sim_q394_free_shell_inner_still_':free_shell,'sim_q394_wontsink_honest_':wontsink,'sim_q394_combine_390_393_':combine_390_393,
 'sim_q394_flood_public_vs_his_':flood_compare,'sim_q394_flood_compartments_':flood_compartments,'sim_q394_flood_methods_screen_':flood_screen,
 'sim_q391_seastate_table_':seastate_table,'sim_q393_fouling_model_':s393_fouling,'sim_q392_hull_model_':hull_model,'sim_q392_s4w_mold_allshapes_':s4w_mold,
 'sim_q393_routes_twice_allfuel_':s393_twice,'sim_q394_depth_vs_ground_':depth_vs_ground,'sim_q394_survive_all_waves_':survive_all,'sim_q394_quickdrop_':quickdrop,'sim_q394_shell_ionmag_':shell_ionmag,
 'sim_q392_shell_nophys_his_':shell_nophys,'sim_q392_shell_helix_ifneeded_':shell_helix,'sim_q392_shell_screws_':shell_screws,'sim_q392_shell_sprockets_spokes_':shell_sprockets,'sim_q392_shell_attach_all_':shell_attach_all,
 'sim_q394_all_sizes_':all_sizes,'sim_q394_deep_water_ways_':deep_ways,'sim_q394_equipment_per_type_':equipment,'sim_q394_safer_seas_goal_':safer,'sim_q394_all_versions_family_':versions_family,
}
if __name__=='__main__':
    for k,f in MODELS.items:
        v=f; print(k, '|', v.get('worst'), '|', v.get('mid'), '|', v.get('best'), '|', str(v.get('unit'))[:70])

# : chain the dedicated outside/inside + fuel/battery derived-input models so every loops file that imports this module can execute them (sims_.py is standalone; computes nothing on import).
try:
    import sims_t4128u as _S4128
    MODELS.update(_S4128.MODELS)
except ImportError:
    pass

# : REAL-PHYSICS replacements for the EXAMPLE T/W, mass ratio and flow-boost inputs, plus item-specific load models (INV021, INV037) and the grating model (HDF1); old results kept recorded
try:
    import sims_t4152u as _S4152
    MODELS.update(_S4152.MODELS)
except ImportError:
    pass

# : vehicle REQUIREMENTS for the engine on the frame (public filler labelled; the engine thrust/mass/Isp NOT invented)
try:
    import sims_t4159u as _S4159
    MODELS.update(_S4159.MODELS)
except ImportError:
    pass
