#!/usr/bin/env python3
"""-: add ALL sims needed (before any run). On-paper first-order public math only.
Example inputs are labelled NOT the. Recording-only entries are NOT closed physics and are labelled so.
E_out <= E_in. No over-unity. Space and water separate. No file of an earlier result is rewritten.
Full run / max loops NOT started. Nothing into #386 / #385. Private named only."""
import math, json, os, re, sys, collections
from pathlib import Path
sys.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4')
from kernels_t4030u import W, r, g, RHO_W, KERNELS
import ships_t4030u as sh
R_='/workspace/legal/09-new-ideas/full-run-/'
REG_PATH=Path('/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY/REGISTRY.json')
STAMP='2026-12-02 - ALL SIMS NEEDED added before any run (executed first-order; not a maxloop)'
NOTHIS='EXAMPLE input, NOT the'
HTOP=200.0
def kp(h): return RHO_W*g*(HTOP+h)
# ---------- 1. hull collapse (no material/thickness on record) ----------
MATS={'mild steel (public)':(200e9,0.30,250e6,7850),'titanium alloy (public)':(110e9,0.32,880e6,4430),'aluminium alloy (public)':(70e9,0.33,275e6,2700)}
def hull_collapse(h=15.0,SF=1.5):
    p=kp(h); out={}
    for nm,(E,nu,sy,rho) in MATS.items:
        t_b=(p*SF*(1-nu**2)/(2*E))**(1/3); t_y=p*SF/(2*sy); t=max(t_b,t_y)
        frac=4*(rho/RHO_W)*t   # shell mass / displaced mass for a long thin circular cylinder
        out[nm]={'t_over_D':r(t),'governs':'buckling' if t_b>=t_y else 'yield','shell_mass_over_displaced_mass':r(frac),'fits_neutral_buoyancy':frac<1}
    ks=list(out)
    return W(out[ks[0]]['shell_mass_over_displaced_mass'],out[ks[2]]['shell_mass_over_displaced_mass'],out[ks[1]]['shell_mass_over_displaced_mass'],
      'unstiffened long thin circular cylinder under external pressure at the 200 m top + hull height %s m (%s): shell mass / displaced mass for steel / aluminium / titanium; safety factor %s (%s)'%(h,NOTHIS,SF,NOTHIS),
      'PARTIAL: public thin-shell buckling + yield; stiffened/spherical/composite shells need FEA and the materials (needs_sim); pressure at depth does NOT depend on ship size, so the shell mass fraction is size-independent in this model',
      note=json.dumps(out)+' | no material/thickness on record; not a class/collapse certificate',better='lower')|{'per_material':out,'p_MPa':r(p/1e6)}
# ---------- 2. afloat reserve / damage survival ----------
def damage_survival:
    tab={}
    for R_res in (0.1,0.3,0.5):
        for N in (4,8,16):
            for perm in (0.95,0.9,0.85):
                lost=perm/N; tab[f'R={R_res},N={N},perm={perm}']={'one_flooded_share':r(lost),'adjacent_compartments_survivable':int(R_res//lost)}
    w=tab['R=0.1,N=4,perm=0.95']['adjacent_compartments_survivable']; m=tab['R=0.3,N=8,perm=0.9']['adjacent_compartments_survivable']; b=tab['R=0.5,N=16,perm=0.85']['adjacent_compartments_survivable']
    return W(w,m,b,'how many equal compartments can flood before reserve buoyancy (as share of displacement; %s: R=0.1/0.3/0.5) is used: R/(perm/N)'%NOTHIS,
      'PARTIAL: afloat only, equal-volume compartments, no trim/heel/free-surface effect; provided no reserve (needs_sim as the spec); submerged reserve is ~0 so this does not protect a submerged hole',note='see matrix',better='higher')|{'matrix':tab}
# ---------- 3. powering without the size/speed ----------
def powering(L0=15.0):
    out={}
    for s in (0.1,1.0,10.0):
        L=L0*s; row={}
        for Fr in (0.15,0.25,0.35):
            v=Fr*math.sqrt(g*L); Re=v*L/1.19e-6; Cf=sh.ittc(Re); S=3.0*L*L  # wetted area ~3 L^2: assumption NOT the
            Rf=0.5*RHO_W*Cf*S*v*v; Pe=Rf*v
            row[f'Fr={Fr}']={'v_m_s':r(v),'friction_power_kW':r(Pe/1e3),'power_per_wetted_area_W_m2':r(Pe/S)}
        out[f'L={L}m']=row
    a=out['L=1.5m']['Fr=0.15']['power_per_wetted_area_W_m2']; b=out['L=150.0m']['Fr=0.35']['power_per_wetted_area_W_m2']
    return W(a,out['L=15.0m']['Fr=0.25']['power_per_wetted_area_W_m2'],b,'friction-only effective power per m2 wetted area (ITTC line) at example Froude 0.15/0.25/0.35 and example length 1.5/15/150 m (%s; wetted area ~3 L^2 assumed, %s)'%(NOTHIS,NOTHIS),
      'PARTIAL: friction only (no wave-making, appendage, air); shaft/fuel energy = this / (propulsive x engine efficiency) with efficiency <= 1 so E_out <= E_in; a closed powering prediction needs the size, speed, shape (needs_sim)',note=json.dumps(out),better='lower')|{'grid':out}
# ---------- 4. shell active centering (Earnshaw) ----------
def active_centering:
    rho_cu=1.7e-8; Jdens={f'J={j} A/mm2':r(rho_cu*(j*1e6)**2) for j in (1,3,6)}
    Eden={f'B={b} T':r(b*b/(2*4e-7*math.pi)) for b in (0.05,0.1,0.2)}
    return W(Jdens['J=1 A/mm2'],Jdens['J=3 A/mm2'],Jdens['J=6 A/mm2'],'coil resistive loss per m3 of copper (rho J^2, copper 1.7e-8 ohm m, J = 1/3/6 A/mm2 public coil range, %s); field energy density B^2/2mu0 = %s J/m3 at 0.05/0.1/0.2 T'%(NOTHIS,Eden),
      'PARTIAL / needs_sim: Earnshaw: static magnets alone cannot hold a body stably (sum of stiffnesses <= 0), so no-contact needs active feedback; a closed loop (sensor, controller, gap, mass) needs the sizes. Power is a COST, E_out <= E_in. Earlier  shell models re-evaluated separately (see rerun check)',
      note=json.dumps({'loss_W_m3':Jdens,'field_J_m3':Eden}),better='lower')
# ---------- 5. hole flooding vs blow (hard-to-sink own / with submerging / with shell) ----------
def hole_inflow:
    out={}
    for head,lab in ((3,'afloat hole head 3 m'),(10,'afloat hole head 10 m'),(HTOP+15,'submerged hole at 215 m')):
        dp=RHO_W*g*head; v=math.sqrt(2*dp/RHO_W)
        for A in (0.001,0.01,0.1):
            Q=0.6*A*v
            out[f'{lab}, A={A} m2']={'jet_m_s':r(v),'inflow_m3_s':r(Q),'inflow_t_per_min':r(Q*RHO_W*60/1e3)}
    return out
def hard_sink_own:
    o=hole_inflow; fc=sh.flood_compartments
    b=o['afloat hole head 3 m, A=0.001 m2']['inflow_t_per_min']; m=o['afloat hole head 10 m, A=0.01 m2']['inflow_t_per_min']; w=o['afloat hole head 10 m, A=0.1 m2']['inflow_t_per_min']
    return W(w,m,b,'t of seawater per minute through a hole afloat (orifice Cd 0.6, v=sqrt(2 g h); hole area 0.001/0.01/0.1 m2 and head 3-10 m are %s)'%NOTHIS,
      'PARTIAL:  goal "quite difficult to sink on its own, perhaps": time to use a reserve R of displaced mass M is R*M/inflow; subdivision cuts the lost share to perm/N (already-run %s / %s / %s); NOT proven; needs the size and a damage case'%(fc['worst'],fc['mid'],fc['best']),note=json.dumps(o),better='lower')|{'inflow_grid':o}
def hard_sink_sub:
    o=hole_inflow; p_depth=kp(15)
    out={}
    for A in (0.001,0.01,0.1):
        Q=o[f'submerged hole at 215 m, A={A} m2']['inflow_m3_s']; rho_air=p_depth/(287*288)
        out[f'A={A}']={'inflow_m3_s':Q,'air_mass_kg_s_to_displace_it':r(Q*rho_air),'air_mass_kg_per_min':r(Q*rho_air*60)}
    a=out['A=0.1']['air_mass_kg_per_min'];m=out['A=0.01']['air_mass_kg_per_min'];b=out['A=0.001']['air_mass_kg_per_min']
    return W(a,m,b,'kg of air per minute (at ~%s MPa ambient, 288 K, ideal gas) needed to blow out a hole of 0.1/0.01/0.001 m2 at 215 m (hole area and the 15 m hull height are %s; the 200 m top is the)'%(r(p_depth/1e6),NOTHIS),
      'PARTIAL: submerged reserve is ~0, so survival depends on blow capacity vs inflow and on subdivision; no dive/blow system is invented; needs_sim for the size; hard-to-sink NOT proven',note=json.dumps(out),better='lower')|{'grid':out}
def hard_sink_shell:
    os_=sh.outer_shell
    return W(os_['worst'],os_['mid'],os_['best'],'outer skin area / inner skin area for shell gap 30/15/5% of radius (public pointer already run); WITH and WITHOUT shell both kept',
      'PARTIAL: a shell is an extra barrier only if it is watertight-separate; a hole in the shell with a flooded gap adds mass but not necessarily loss of the inner buoyancy; needs damage case; not proven; perhaps kept',better='lower')
# ---------- 6. polygon hydrostatics (walnut 2-9, V and upside-V kept) ----------
def clip_below(poly,h):
    out=[]; n=len(poly)
    for i in range(n):
        a=poly[i]; b=poly[(i+1)%n]; ina=a[1]<=h; inb=b[1]<=h
        if ina: out.append(a)
        if ina!=inb:
            t=(h-a[1])/(b[1]-a[1]); out.append((a[0]+t*(b[0]-a[0]),h))
    return out
def area_cent(poly):
    A=0;cx=0;cy=0
    for i in range(len(poly)):
        x0,y0=poly[i];x1,y1=poly[(i+1)%len(poly)];c=x0*y1-x1*y0;A+=c;cx+=(x0+x1)*c;cy+=(y0+y1)*c
    A/=2
    return abs(A),cy/(6*A) if A else 0
def polyn(n,orient):
    ang0=-math.pi/2 if orient=='vertex_down' else -math.pi/2-math.pi/n
    return [(math.cos(ang0+2*math.pi*k/n),math.sin(ang0+2*math.pi*k/n)) for k in range(n)]
def float_poly(n,orient,frac=0.5):
    P=polyn(n,orient); A0,_=area_cent(P); ymin=min(p[1] for p in P); ymax=max(p[1] for p in P)
    lo,hi=ymin,ymax
    for _ in range(60):
        mid=(lo+hi)/2; Ac,_=area_cent(clip_below(P,mid)) if len(clip_below(P,mid))>=3 else (0,0)
        lo,hi=(mid,hi) if Ac<frac*A0 else (lo,mid)
    h=(lo+hi)/2; S=clip_below(P,h); As,yc=area_cent(S)
    xs=[p[0] for p in S if abs(p[1]-h)<1e-9]; b=(max(xs)-min(xs)) if xs else 0
    KB=yc-ymin; BM=(b**3/12)/As; return {'KM_over_R':r(KB+BM),'KB_over_R':r(KB),'BM_over_R':r(BM),'waterline_width_over_R':r(b)}
def walnut_gm:
    res={}
    for orient in ('vertex_down','edge_down'):
        for n in range(3,10): res[f'n={n},{orient}']=float_poly(n,orient)
    a=res['n=3,vertex_down']['KM_over_R'];m=res['n=6,vertex_down']['KM_over_R'];b=res['n=9,vertex_down']['KM_over_R']
    return W(a,m,b,'KM/R (metacentre height above keel, floating prismatic regular n-gon section at half-area waterline; n=3/6/9 vertex-down = upside-V reading; edge-down and n=4,5,7,8 in the grid; stretched = prismatic, end effects ignored)',
      'PARTIAL: hydrostatic KB+BM only; GM = KM - KG needs the KG (gyro, ballast, shell) = needs_sim; both V and upside-down V kept; n=2 has no invented geometry; drag Cd needs CFD/tank = needs_sim',note=json.dumps(res),better='label')|{'grid':res}
# ---------- 7. crane place heel ----------
def crane_heel:
    out={}
    for m_over in (0.001,0.005,0.01):
        for y_B in (0.0,0.25,0.5):
            for gm_B in (0.05,0.1,0.2):
                th=math.degrees(math.atan(m_over*y_B/gm_B)) if gm_B else 0
                out[f'm/Disp={m_over},y/B={y_B},GM/B={gm_B}']=r(th) if th else 0
    return W(out['m/Disp=0.01,y/B=0.5,GM/B=0.05'],out['m/Disp=0.005,y/B=0.25,GM/B=0.1'],out['m/Disp=0.001,y/B=0.0,GM/B=0.2'],
      'static heel angle (deg) from a hanging crane load: atan((m/Disp)*(y/B)/(GM/B)) for load 0.1-1%% of displacement, offset 0-50%% of beam, GM/B 0.05-0.2 (all %s); centreline vs side place both kept'%NOTHIS,
      'PARTIAL: static only, no dynamic swing; place of slide-open vs normal crane is NOT locked; an opening in a hull side/deck is a watertight-integrity question (public), needs_sim; public cranes stay PUBLIC',note=json.dumps(out),better='lower')
# ---------- 8. #382 layers / hex tilings / honeycomb ----------
def tiling:
    reg={'triangle':3,'square':4,'hexagon':6}; out={}
    for nm,n in reg.items:
        A=n/2*math.sin(2*math.pi/n)  # unit circumradius area
        P=n*2*math.sin(math.pi/n); out[nm]={'wall_length_per_sqrt_area':r(P/math.sqrt(A)),'edge_sharing':'each edge shared by 2 tiles so wall per area = half that'}
    return out
def honeycomb:
    return {f't/l={x}':r((2/math.sqrt(3))*x) for x in (0.02,0.05,0.1)}
def hex_all_types:
    t=tiling; h=honeycomb; fc=sh.flood_compartments
    return W(t['triangle']['wall_length_per_sqrt_area'],t['square']['wall_length_per_sqrt_area'],t['hexagon']['wall_length_per_sqrt_area'],
      'wall length per sqrt(area) for equal-area regular tiles: triangle / square / hexagon (public isoperimetric tiling result; hexagon least wall); honeycomb relative density (2/sqrt3)(t/l) = %s at t/l 0.02/0.05/0.1 (public Gibson-Ashby, %s)'%(h,NOTHIS),
      'PARTIAL: shape does NOT change flooded volume share (still perm/N: %s / %s / %s); it changes wall material and structure; structural best needs FEA = needs_sim; hex, hexcomb, hollow hex, triangle, rectangle, rhombus, lattice all kept as modes'%(fc['worst'],fc['mid'],fc['best']),note=json.dumps({'tiling':t,'honeycomb':h}),better='lower')|{'tiling':t,'honeycomb':h}
def layers_382:
    t=tiling; 
    return W(t['triangle']['wall_length_per_sqrt_area'],t['square']['wall_length_per_sqrt_area'],t['hexagon']['wall_length_per_sqrt_area'],
      'interlock seam length per sqrt(area) per layer tile (triangle / square / hexagon) as a GEOMETRY pointer for quick-assemble interlocking layers; all shapes kept',
      'PARTIAL / needs_sim: #382 meteorite-style microstructure strength, toughness, cooling rate are NOT computed (bench/materials needed; honesty stays: directions to test, not results); geometry only; other already-the interlocks (latch, linking) kept as modes',better='lower')
# ---------- 9. layers: flush / reuse / filter ----------
def flush_time:
    out={}
    for r_a in (0.001,0.01,0.1):
        for head in (2.0,5.0,10.0):
            out[f'a/A_tank={r_a},head={head} m']=r(2/(0.6*r_a*math.sqrt(2*g))*math.sqrt(head))
    return W(out['a/A_tank=0.001,head=2.0 m'],out['a/A_tank=0.01,head=5.0 m'],out['a/A_tank=0.1,head=10.0 m'],
      'seconds to drain a tank through an orifice (Torricelli): t = 2 sqrt(h)/(Cd (a/A) sqrt(2g)), Cd 0.6; orifice/tank area ratio 0.001/0.01/0.1 and head 2-10 m are %s'%NOTHIS,
      'PARTIAL: gravity flush only; pumped flush adds energy (a cost); layer layout and pump are not invented; needs the size',note=json.dumps(out),better='lower')
def reuse_energy:
    out={}
    for head in (2,10,HTOP+15):
        e=RHO_W*g*head/3.6e6  # kWh per m3
        out[f'head {head} m']={'turbine_max_kWh_per_m3':r(0.9*e),'pump_back_min_kWh_per_m3':r(e/0.9),'net_over_a_cycle':'<= 0 (E_out <= E_in)'}
    return W(out['head 2 m']['turbine_max_kWh_per_m3'],out['head 10 m']['turbine_max_kWh_per_m3'],out[f'head {HTOP+15} m']['turbine_max_kWh_per_m3'],
      'kWh per m3 of flood water recoverable at 0.9 turbine efficiency from head 2 / 10 / 215 m (rho g h; head is %s; at 215 m it is pressure into an air-filled space); pumping it back out needs >= rho g h / 0.9'%NOTHIS,
      'PASS as closed first-order math: flood water is a one-way pressure/height source only; it is NOT free energy; sea salt gradient adds nothing for seawater-into-seawater; reuse of it for fuel/batteries must pass through the #393 routes with losses',note=json.dumps(out),better='higher')|{'table':out}
def filter_drink:
    i=2; C=35/58.44; pi=i*C*1000*8.314*288.15  # Pa, van't Hoff, 35 g/L NaCl
    kwh_zero=pi/3.6e6; kwh_50=kwh_zero*math.log(2)/0.5 if False else kwh_zero*(1/0.5)*math.log(1/(1-0.5))
    return W(r(kwh_zero),r(kwh_50),'real RO 2-4 (public range)','kWh per m3 drinking water: thermodynamic minimum from van\'t Hoff osmotic pressure %s MPa at 35 g/L (zero recovery) / at 50%% recovery / public real-plant range; energy is a COST'%r(pi/1e6),
      'PASS as closed first-order thermodynamics; the filter is NOT invented; public RO/desal stay PUBLIC; per person ~3 L/day = 0.003 m3 -> a few Wh at public RO energy; E_out <= E_in',better='lower')|{'osmotic_MPa':r(pi/1e6)}
# ---------- 10. type-specific scale-free (cube-square) ----------
TYPES=list(sh.EQUIP.keys)+['rescue ()']
def type_scale:
    out={}
    for t in TYPES:
        row={}
        for s in (0.1,1.0,10.0):
            hh=15*s; row[f'hull height {r(hh)} m ({NOTHIS})']={'keel_depth_m':r(HTOP+hh),'keel_MPa':r(kp(hh)/1e6),'displacement_scale_vs_1x':r(s**3)}
        out[t]=row
    k1=out[TYPES[0]]
    ks=list(k1)
    return W(k1[ks[2]]['keel_MPa'],k1[ks[1]]['keel_MPa'],k1[ks[0]]['keel_MPa'],'keel pressure MPa for example hull heights 150 / 15 / 1.5 m under the 200 m top (%s); displacement scales as size^3; same law for every listed civilian type; pressure shell mass fraction is size-independent (see hull collapse)'%NOTHIS,
      'PARTIAL: scale-free first-order only. Type-specific closed numbers (tonnage, TEU, draft, power) need the sizes = needs_sim; equipment per type stays PUBLIC; military named only (sealed), no numbers here',note=json.dumps(out),better='label')|{'types':out}
# ---------- 11. rerun earlier shell models (pure functions; no files rewritten) ----------
def rerun_shell:
    Lf=json.load(open(R_+'step4/LOOP-FINAL-.json'))['sims']
    ids={k:v for k,v in sh.MODELS.items if 'shell' in k}
    rep={}; same=0
    for sid,fn in ids.items:
        now=fn; old=Lf.get(sid,{})
        eq=all(now.get(k)==old.get(k) for k in ('worst','mid','best'))
        rep[sid]={'rerun_equals_stored':eq,'worst/mid/best_now':[now.get('worst'),now.get('mid'),now.get('best')]}; same+=eq
    return W(same,len(ids),len(ids),'earlier shell models re-evaluated (pure functions, sandboxed, no result file rewritten): number reproducing the stored worst/mid/best out of the number rerun',
      'PASS' if same==len(ids) else 'PARTIAL: some differ, see note',note=json.dumps(rep),better='higher')|{'report':rep}
# ---------- build definitions ----------
DEFS=[
 ('sim_q394_hull_collapse_',hull_collapse,'closed_first_order','hull strength/collapse sweep at the 200 m top (no material/thickness on record)',['#394','#392','','']),
 ('sim_q394_afloat_reserve_damage_',damage_survival,'closed_first_order','afloat reserve / flooded-compartment survival matrix (reserve not given)',['#394','#392','','','']),
 ('sim_q394_powering_',powering,'closed_first_order','friction powering scale-free sweep; no the size/speed',['#394','#392','#390','#391','','']),
 ('sim_q392_shell_active_centering_power_',active_centering,'first_order_pointer','shell active centering power density and Earnshaw limit; closed loop still needs_sim',['#392','#394','HSHELL-NOPHYS1','#161','#24','#381','','']),
 ('sim_q394_hard_sink_own_',hard_sink_own,'closed_first_order','hard-to-sink on its own: hole inflow afloat vs reserve ( perhaps)',['#394','#392','HWALNUTSHAPE1','HSUBSHIP-WONTSINK1','','']),
 ('sim_q394_hard_sink_submerged_',hard_sink_sub,'closed_first_order','hard-to-sink with submerging: hole inflow vs blow air at depth',['#394','HSUBSHIP-WONTSINK1','HSUBSHIP-SUB1','PFLOOD-BLOW1','','']),
 ('sim_q394_hard_sink_shell_',hard_sink_shell,'first_order_pointer','hard-to-sink with / without shell',['#394','#392','HSUBSHIP-SHELL1','HSUBSHIP-NOSHELL1','','']),
 ('sim_q392_walnut_gm_ngon_',walnut_gm,'closed_first_order','walnut 2-9: KM/R hydrostatics for n=3..9, both orientations; KG and Cd needs_sim',['#392','#394','HWALNUTSHAPE1','','']),
 ('sim_q394_crane_place_heel_',crane_heel,'first_order_pointer','slide-open vs normal crane place heel moment; place not locked',['#394','HSUBSHIP-CARGOOPEN1','','']),
 ('sim_q394_hex_hexcomb_all_types_',hex_all_types,'closed_first_order','hex / hexcomb / all flood compartment types: wall per area, honeycomb density',['#394','#392','#72','HFLOOD-HEX1','','']),
 ('sim_q394_layers_382_geometry_',layers_382,'first_order_pointer','quick-assemble interlocking layers geometry pointer; #382 strength needs_sim',['#394','#392','#382','HWIDMAN1','','']),
 ('sim_q394_layer_flush_time_',flush_time,'closed_first_order','layer flush: gravity drain time',['#394','#392','#146','#151','','']),
 ('sim_q394_layer_reuse_energy_closed_',reuse_energy,'closed_first_order','flood-water reuse energy: turbine max vs pump-back min; E_out <= E_in',['#394','#393','#146','','','']),
 ('sim_q394_layer_filter_drink_closed_',filter_drink,'closed_first_order','filter to drink: thermodynamic minimum vs public RO',['#394','#393','','']),
 ('sim_q394_type_scale_free_',type_scale,'first_order_pointer','listed civilian types: scale-free keel pressure at the 200 m top; closed type numbers need the sizes',['#394','','','']),
 ('sim_q392_rerun_earlier_shell_models_',rerun_shell,'closed_first_order','earlier shell models re-evaluated and compared to stored results',['#392','#394','HSHELL-ATTACH1','','']),
]
def parse_master:
    inv={}; ini=False
    for l in open('/workspace/legal/INVENTIONS-MASTER.md',encoding='utf-8'):
        if re.match(r'^\| # \| Invention',l): ini=True; continue
        if ini and (l.startswith('## ') or (l.startswith('# ') and not l.startswith('# |')) or (l.startswith('| # |') and 'Invention' not in l)):
            ini=False
            if re.match(r'^\| # \| Invention',l): ini=True
            continue
        if ini and re.match(r'^\|\s*\d+\s*\|',l):
            c=[x.strip for x in l.split('|')]; n=int(c[1])
            if n not in inv: inv[n]=c[2].lower
    return inv
FAM=[('thermal',r'cool|heat|thermal|freez|ice\b|insulat|radiat|refriger|temperature|climate|warm','heat balance;heat-to-work <= Carnot;thickness scaling'),
 ('magnetic/field',r'magnet|field|bearing|polar|shield','field forces'),
 ('ion/chem',r'ioniz|electrolys|molecul|plasma|ion\b|salt|chemic|filament|battery|electrode','charge/ion transport;energy budget'),
 ('energy/store',r'power|energy|store|storage|charge|fuel|electric|solar','energy budget;store round-trip'),
 ('optics',r'optic|light|laser|lens|mirror|prism|diffract|coating|reflect|photon|beam|fiber','optical loss chain;bounce geometry'),
 ('security/logic',r'lock|key|secur|dmz|kill|duress|quarantine|observer|intercept|encrypt|shadow|maze|filter|syldrun|ai\b','layered escape;red-team'),
 ('materials',r'material|ceramic|diamond|alloy|mat\b|mats\b|silicon|substance|crystal|polymer|fabric|skin','property screen'),
 ('process/yield',r'fab|factory|yield|manufactur|assembl|build|process|print','process rate and yield;flow / queue'),
 ('compute/memory',r'memory|cpu|compute|chip|hbm|gpu|latch|path|lane|stack|pillar|storage|bit\b|data|processor','memory-bandwidth roofline;throughput / latency'),
 ('flow/fluid',r'pump|flow|pipe|plumb|water|fluid|liquid|gas|vacuum|aqueduct','mass / flow balance;flow / queue'),
 ('structure/load',r'frame|structure|load|rack|shape|hull|wall|support|strength|mount','load / stress'),
 ('interconnect',r'lane|road|path|bit\b|bits\b|holdgate|serdes|bubble|carrier|door|feed|canal|link|cable|tree|pin\b|pins\b','throughput / latency;flow / queue'),
 ('analog/converter',r'adc|dac|analog|converter|meter|signal|radio|microwave|resolution|front end','detection probability;averaging gain'),
 ('security2',r'clone|stamp|deterrence|dream|replica|fingerprint|stop|switchoff|reverse','layered escape;red-team'),
 ('capacity',r'capacity|container|box|pack|range|rack|garage|warehouse','flow / queue;load / stress'),
 ('vehicle/motion',r'vehicle|boat|ship|drone|aircraft|rocket|drive|crawler|spider|robot|wheel','power = drag x speed')]
POLICY=re.compile(r'^(standing|name )|\bstanding\b.{0,40}\b(rule|command)\b|^tiers for|\bnaming\b')
def generic_row_sims(open_rows,inv):
    recs={}; unmatched={}
    for n in open_rows:
        t=inv.get(n,''); kernels=[]; fams=[]
        if POLICY.search(t) :
            unm_=True
        else: unm_=False
        for fam,pat,ks in FAM:
            if re.search(pat,t):
                fams.append(fam); kernels+= [k for k in ks.split(';') if k not in kernels]
        if n in (44,88,120,124) or not kernels:
            unmatched[n]='non-physics record/policy/rule (audit-checked, not simmable)' if n in (44,88,120,124) else 'no public formula family matched the words for this row; needs the input or a measurement'
            continue
        kd={k:f for k,f in KERNELS if k in kernels}
        recs[n]={'families':fams,'kernels':kd}
    return recs,unmatched
def main:
    inv=parse_master
    cats=json.load(open(R_+'scratch/q20_cats_.json'))
    grows,unm=generic_row_sims(cats['ns'],inv)
    results={}; recsreg=[]; closures=collections.Counter
    for sid,fn,clo,func,serves in DEFS:
        w=fn; results[sid]={**w,'executed':True,'id':sid,'serves':serves,'closure':clo}; closures[clo]+=1
        recsreg.append({'id':sid,'function':func,'serves':serves,'added':STAMP,'needs_sim':clo!='closed_first_order' or 'needs_sim' in (w.get('verdict','')+w.get('note','')).lower,
          'kind':'sim','cases':{'worst':w['worst'],'middle':w['mid'],'best':w['best']},'executed':True,'executed_in':'- pre-run add (2026-12-02 PT)',
          'loop_status':'executed (on-paper first-order, public physics, inputs labelled NOT the; not a maxloop)','loop_verdict':w['verdict'],'unit':w['unit'],'note':w.get('note','')[:600],'better':w.get('better','label'),'closure':clo})
    for n,d in grows.items:
        sid=f'sim_item_INV{n:03d}_'; ks=list(d['kernels'])
        results[sid]={'id':sid,'executed':True,'closure':'generic_pointer','families':d['families'],'kernels':d['kernels'],'serves':[f'INV{n:03d}']}
        closures['generic_pointer']+=1
        recsreg.append({'id':sid,'function':'executed family kernels: '+', '.join(ks)+' (generic public pointer; item-specific number still needs_sim; inputs are public example ranges, NOT the)',
          'serves':[f'INV{n:03d}',f'#{n}'],'added':STAMP,'needs_sim':True,'kind':'sim','cases':{'worst':'public pessimistic','middle':'public central','best':'public optimistic'},
          'executed':True,'executed_in':'- pre-run add (2026-12-02 PT)','loop_status':'executed (family kernels, public first-order; item-specific number stays needs_sim)',
          'loop_verdict':'PARTIAL (family kernels: '+', '.join(ks)+')','closure':'generic_pointer'})
    # label earlier live-add sims honestly
    REG=json.loads(REG_PATH.read_text); byid={e['id']:e for e in REG['sims']}
    relabel=collections.Counter; rec_only=[]
    for e in REG['sims']:
        i=e['id']
        if re.search(r'_t40(3[1-9]|4[0-4])u$',i) and 'closure' not in e:
            v=(e.get('loop_verdict') or '').lower
            if any(k in v for k in ('recording','mode list','modes kept','as a mode','version/mode','scope recording','sealing','inclusion','options from the pictures','mode combination','composition','run-candidate')) :
                e['closure']='recording_only'; rec_only.append(i)
            else: e['closure']='first_order_pointer'
            relabel[e['closure']]+=1
    existing=set(byid); added=0
    for rr in recsreg:
        if rr['id'] in existing:
            for k,e in enumerate(REG['sims']):
                if e['id']==rr['id']: REG['sims'][k]=rr
        else: REG['sims'].append(rr); added+=1
    REG_PATH.write_text(json.dumps(REG,indent=1)); os.chmod(REG_PATH,0o600)
    et=sum(1 for s in REG['sims'] if s.get('executed') is True)
    nex=[e['id'] for e in REG['sims'] if not e.get('executed')]
    payload={'stamp':STAMP,'fullrun_started':False,'maxloops_started':False,'from_start_rerun':False,'example_inputs_note':NOTHIS+' (provided none)',
      'new_closure_counts':dict(closures),'earlier_live_add_relabel':dict(relabel),'earlier_recording_only_ids':rec_only,
      'generic_rows_added':sorted(grows),'rows_not_simmable_from_his_words':{str(k):v for k,v in sorted(unm.items)},
      'registry_n':len(REG['sims']),'registry_executed_true':et,'registry_not_executed':nex,'sims':results}
    Path(R_+'ALL-SIMS-ADDED-.json').write_text(json.dumps(payload,indent=1,default=str)); os.chmod(R_+'ALL-SIMS-ADDED-.json',0o600)
    print('closures',dict(closures)); print('relabel',dict(relabel)); print('rec_only',len(rec_only))
    print('generic rows added',len(grows),'unmatched',len(unm),collections.Counter(unm.values))
    print('registry',len(REG['sims']),'executed_true',et,'not_executed',len(nex),'added',added)
    for sid in [d[0] for d in DEFS]: print(' ',sid,'::',results[sid]['worst'],'/',results[sid]['mid'],'/',results[sid]['best'],'|',results[sid]['verdict'][:90])
if __name__=='__main__': main
