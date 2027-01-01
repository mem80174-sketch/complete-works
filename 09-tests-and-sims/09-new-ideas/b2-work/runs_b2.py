#!/usr/bin/env python3
# Batch 2 runs, Dec 10, 2026 (America/Los_Angeles). Items 1-10 of UNFILED-INVENTORY-2026-12-09.
# Labels: PUBLIC (published figure or relation, source named), DERIVED (computed from geometry or PUBLIC relations),
# MODELED (model output), ASSUMED (input chosen for the sweep). Nothing built or measured.
import json, math, itertools, os
import numpy as np
H = os.path.dirname(os.path.abspath(__file__))
OUT = {}
# ---------- NIST saturation table (PUBLIC, NIST Chemistry WebBook, fetched Dec 10, 2026) ----------
T_, P_, HFG = [], [], []
for line in open(H+'/nist-water-sat-1-60C.txt'):
    p = line.split('\t')
    try: t = float(p[0])
    except: continue
    T_.append(t); P_.append(float(p[1])); HFG.append(float(p[17]) - float(p[5]))
def psat(t): return float(np.interp(t, T_, P_))
def hfg(t): return float(np.interp(t, T_, HFG))
PATM = 101.325
def w_of(pv): return 0.621945*pv/(PATM-pv)   # humidity ratio, kg/kg dry air (PUBLIC psychrometric relation, ASHRAE)
# =====================================================================================
# DATA CENTER FAMILY (items 6-10)
# =====================================================================================
DC = {}
# DC1 cover damping of the yearly surface swing (PUBLIC relation: semi-infinite solid, periodic surface temperature)
om = 2*math.pi/(365.25*86400)
dc1 = {}
for a in [0.3e-6, 0.5e-6, 0.8e-6, 1.0e-6]:          # soil diffusivity m2/s, ASSUMED sweep
    d = math.sqrt(2*a/om)
    dc1[f'{a:.1e}'] = dict(damping_depth_m=round(d,4), depth_for_90pct_damping_m=round(d*math.log(10),4), depth_for_95pct_m=round(d*math.log(20),4),
        amplitude_left_at={f'{z} m': round(math.exp(-z/d),4) for z in [0.5,1,2,3,5,8,10]},
        lag_days_at_3m=round(3/d/(2*math.pi)*365.25,2))
DC['DC1_cover_damping (DERIVED; diffusivity ASSUMED)'] = dc1
# DC2 heat the cover can conduct away vs heat the halls make
dc2 = {}
for k in [1.0, 1.5, 2.5]:            # soil conductivity W/mK, ASSUMED
    for z in [1, 2, 3, 5]:
        q = k*20/z                    # 20 K hall-to-surface difference, ASSUMED
        dc2[f'k{k}_z{z}m'] = dict(W_per_m2=round(q,3), share_of_1kW_per_m2=round(q/1000,6), share_of_5kW_per_m2=round(q/5000,6))
DC['DC2_cover_conduction_vs_hall_heat (DERIVED; k, 20 K, floor heat ASSUMED)'] = dc2
# DC3 evaporation per MWh of heat sent out by evaporation (PUBLIC latent heat, NIST)
dc3 = {}
for t in [20, 25, 30, 35]:
    m = 3.6e9/(hfg(t)*1000)
    dc3[f'{t}C'] = dict(hfg_kJ_per_kg=round(hfg(t),3), kg_per_MWh=round(m,3))
dc3['per_100MW_day_at_30C_all_heat_by_evaporation_m3'] = round(100*24*3.6e9/(hfg(30)*1000)/995.6062,1)
for share in [0.5, 0.75, 1.0]:
    dc3[f'per_100MW_day_at_30C_evap_share_{share}_m3 (share ASSUMED)'] = round(share*100*24*3.6e9/(hfg(30)*1000)/995.6062,1)
DC['DC3_evaporation (DERIVED from PUBLIC NIST)'] = dc3
# DC4 capture by condensing the exhaust on a cooler sink; the sink must take back the latent heat
climates = {'desert (40 C, RH 10 %)':(40,0.10), 'temperate (25 C, RH 50 %)':(25,0.50), 'humid (30 C, RH 80 %)':(30,0.80)}   # ASSUMED
dc4 = {}
for cn,(ti,rh) in climates.items:
    w_in = w_of(rh*psat(ti))
    for to in [30, 35]:               # exhaust saturated at to, ASSUMED
        for ts in [10, 15, 20, 25]:   # sink temperature, ASSUMED
            wo = w_of(psat(to)); ws = w_of(psat(ts))
            denom = wo - w_in
            f = max(0.0, min(1.0, (wo-ws)/denom)) if denom>0 else 0.0
            dc4[f'{cn} | exhaust {to} C | sink {ts} C'] = round(f,4)
DC['DC4_capture_fraction_limit_by_dew_point (DERIVED; temperatures ASSUMED)'] = dc4
# DC4b sink size: latent heat to reject for capture; cover soil vs water-filled deep holes (filed 64/209,407) vs liquid salt (JX-PPA-042)
evap_kg_s = 100e6/(hfg(30)*1000)          # 100 MW all by evaporation
dc4b = {}
for cap in [0.1, 0.25, 0.5]:
    Q = cap*evap_kg_s*hfg(25)*1000          # W to reject at ~25 C
    soil_area = Q/(1.5*20/2)                # m2 of cover at k 1.5, 20 K, 2 m (ASSUMED)
    water_m3_day = Q*86400/(997.0*4181.6*10)  # water store warmed by 10 K per day (ASSUMED), PUBLIC cp at 25 C
    dc4b[f'capture {cap}'] = dict(heat_to_reject_MW=round(Q/1e6,3), cover_area_needed_km2=round(soil_area/1e6,3), water_store_warmed_10K_m3_per_day=round(water_m3_day,1))
DC['DC4b_sink_needed_for_capture_100MW (DERIVED)'] = dc4b
# DC5 rain poles: rain depth from stored water; pole count on a hexagonal layout; lift and mist energy
dc5 = {}
for cap in [0.1, 0.25, 0.5]:
    day_m3 = cap*dc3['per_100MW_day_at_30C_all_heat_by_evaporation_m3']
    for days in [7, 30]:
        for town_km2 in [1, 5, 10]:
            dc5[f'capture {cap} | stored {days} d | town {town_km2} km2 | rain mm'] = round(day_m3*days/(town_km2*1e6)*1000, 3)
for r in [10, 20, 30]:                    # mist reach per pole, m, ASSUMED
    dc5[f'poles_per_km2_hex_full_cover_reach_{r}m'] = round(1e6/(1.5*math.sqrt(3)*r*r), 2)
for Hm in [10, 20, 40]:
    for pn in [3.0, 7.0]:                 # nozzle pressure MPa, ASSUMED (high-pressure misting class)
        e = (998*9.81*Hm + pn*1e6)/0.6/3.6e6   # kWh per m3, pump efficiency 0.6 ASSUMED
        dc5[f'pump_kWh_per_m3_pole_{Hm}m_nozzle_{pn}MPa'] = round(e,4)
DC['DC5_rain_poles (DERIVED; reach, pressure, efficiency ASSUMED)'] = dc5
# DC6 cut and fill with the elevator bin; inflatable or filled cores
dc6 = {}
for hall_h in [8, 12]:                   # hall height m, ASSUMED
    for cover in [2, 3]:                 # cover depth m (DC1 walk)
        for raise_m in [3, 6, 10]:       # city raise m, walked from the raised-city words
            for shaft_d in [20, 40]:     # elevator bin shaft depth m, ASSUMED
                hall_area = 100000.0     # m2 footprint, ASSUMED (about 100 MW class)
                city_area = 1.0e6        # m2 raised city, ASSUMED
                for buried in [0.5, 1.0]:  # share of hall height below grade (the half underground ... best ratio)
                    cut = hall_area*hall_h*buried + math.pi*15**2*shaft_d   # bin shaft 30 m across, ASSUMED
                    fill_need = hall_area*(hall_h*(1-buried)+cover) + city_area*raise_m
                    for shrink in [0.85, 0.95]:   # bank to compacted, ASSUMED
                        for core in [0.0, 0.3]:   # share of fill taken by inflated or water/sand-filled cores (the 9:50 PM words)
                            supplied = cut*shrink/(fill_need*(1-core))
                            dc6[f'hall {hall_h} m, buried {buried}, cover {cover} m, raise {raise_m} m, shaft {shaft_d} m, shrink {shrink}, core {core}'] = round(supplied,4)
vals = list(dc6.values)
DC['DC6_share_of_fill_from_own_dig (DERIVED; sizes ASSUMED)'] = dict(min=min(vals), max=max(vals), rows=len(vals),
    best=max(dc6, key=dc6.get), worst=min(dc6, key=dc6.get),
    sample={k:v for k,v in dc6.items if 'shaft 40 m' in k and 'shrink 0.95' in k and 'hall 12 m' in k and 'cover 2 m' in k})
# DC6b elevator duty from waste (PUBLIC EPA 2018: 4.9 lb per person per day)
lb = 0.45359237
dc6b = {}
for pop in [5000, 20000, 100000]:
    t_day = pop*4.9*lb/1000
    for Hm in [20, 40, 60]:
        e = t_day*1000*9.81*Hm/0.8/3.6e6    # kWh per day, drive efficiency 0.8 ASSUMED
        dc6b[f'pop {pop} | lift {Hm} m'] = dict(tonnes_per_day=round(t_day,3), kWh_per_day=round(e,3))
    for dens in [300, 600]:                 # loose waste density kg/m3, ASSUMED
        dc6b[f'pop {pop} | bin m3 for 7 days at {dens} kg/m3'] = round(t_day*7*1000/dens,1)
DC['DC6b_elevator_bin_duty (DERIVED; PUBLIC EPA 4.9 lb/person/day)'] = dc6b
# DC7 hive network: tunnel per town and pair connectivity after link loss (towns on a triangular lattice)
import random
def lattice(n):
    pts = [(i + 0.5*(j%2), j*math.sqrt(3)/2) for j in range(n) for i in range(n)]
    return pts
def edges_tri(pts):
    E=[]
    for a in range(len(pts)):
        for b in range(a+1,len(pts)):
            if abs(math.dist(pts[a],pts[b])-1)<1e-6: E.append((a,b))
    return E
def mst(pts,E):
    par=list(range(len(pts)))
    def f(x):
        while par[x]!=x: par[x]=par[par[x]]; x=par[x]
        return x
    T=[]
    for a,b in E:
        ra,rb=f(a),f(b)
        if ra!=rb: par[ra]=rb; T.append((a,b))
    return T
def connected_pairs(n,E):
    par=list(range(n))
    def f(x):
        while par[x]!=x: par[x]=par[par[x]]; x=par[x]
        return x
    for a,b in E: par[f(a)]=f(b)
    from collections import Counter
    c=Counter(f(i) for i in range(n)); tot=n*(n-1)/2
    return sum(v*(v-1)/2 for v in c.values)/tot
pts=lattice(8); Etri=edges_tri(pts); Etree=mst(pts,Etri)
# hexagonal (honeycomb-like) mesh: keep edges so each town has 3 links where it can
random.seed(41)
deg=[0]*len(pts); Ehex=[]
for a,b in sorted(Etri, key=lambda e:(pts[e[0]][1]+pts[e[1]][1], pts[e[0]][0])):
    if deg[a]<3 and deg[b]<3: Ehex.append((a,b)); deg[a]+=1; deg[b]+=1
dc7={}
for name,E in [('tree (one route)',Etree),('three-link mesh',Ehex),('full triangular mesh',Etri)]:
    row=dict(links_per_town=round(len(E)/len(pts),4))
    for k in [1,3,6]:
        acc=0
        for _ in range(400):
            cut=set(random.sample(range(len(E)),k)); acc+=connected_pairs(len(pts),[e for i,e in enumerate(E) if i not in cut])
        row[f'pairs_still_linked_after_{k}_links_lost']=round(acc/400,4)
    dc7[name]=row
DC['DC7_hive_network_64_towns (DERIVED; lattice spacing 1, random loss, seed fixed)'] = dc7
# DC8 no-lift: ground-borne vibration loss with depth (PUBLIC Bornitz form; coefficients ASSUMED) and lift pressure for lifting
dc8={}
for n in [0.5, 1.0]:
    for alpha in [0.001, 0.01]:
        for r in [10, 20, 40]:
            A = (5/r)**n*math.exp(-alpha*(r-5))
            dc8[f'n {n} | alpha {alpha} 1/m | 5 m to {r} m | dB loss'] = round(-20*math.log10(A),3)
for storeys in [1,2,4]:
    for q in [5.0, 10.0]:     # kPa per storey incl. foundation, ASSUMED
        dc8[f'lift pressure kPa, {storeys} storeys at {q} kPa each'] = storeys*q
DC['DC8_no_lift_and_lift (DERIVED)'] = dc8
OUT['DC']=DC
# =====================================================================================
# CRYSTAL ARRAY FAMILY (items 3-5)
# =====================================================================================
CX={}
parts=['M','G','C','V']   # memory, graphics/accelerator, core processor, converter
traffic={('M','G'):1.0,('G','C'):0.5,('M','C'):0.3,('C','V'):0.2,('G','V'):0.2,('M','V'):0.1}   # ASSUMED weights
def tw(a,b): return traffic.get((a,b), traffic.get((b,a), 0.0))
best={}
for order in itertools.permutations(parts):
    pos={p:(i+0.5)/4 for i,p in enumerate(order)}   # 0 = face toward the joint
    for mode in ['same direction','reversed (mirror)']:
        tot=0; like=0
        for a in parts:
            for b in parts:
                w = tw(a,b) if a!=b else 1.0
                za = pos[a]                       # distance of a from joint in unit 1
                zb = pos[b] if mode.startswith('reversed') else 1-pos[b]
                d = za+zb
                if a==b: like+=d
                tot += w*d
        best[(order,mode)]=(round(tot,4),round(like/4,4))
bs = {m: min(((v[0],o) for (o,mm),v in best.items if mm==m)) for m in ['same direction','reversed (mirror)']}
CX['CX1_stacked_pair_link_length (DERIVED; unit height 1; traffic ASSUMED)'] = {m: dict(weighted_link_length=v[0], order_from_joint=''.join(v[1]), like_to_like_mean=best[(v[1],m)][1]) for m,v in bs.items}
CX['CX1_like_to_like_mean_any_order'] = {'same direction':1.0, 'reversed (mirror)':'0.25 to 1.75 by part; mean 1.0'}
cx2={}
for h in [5,10,20,50]:
    N=int(304.8//h)
    for P in [100,300,1000]:
        mdot=0.05   # kg/s total, ASSUMED
        series = N*P/(mdot*4181.6); parallel = P/((mdot/N)*4181.6)
        cx2[f'unit {h} mm | {N} units in 1 ft | {P} W each'] = dict(total_kW=round(N*P/1000,3), coolant_rise_K=round(series,3), last_unit_inlet_rise_series_K=round((N-1)*P/(mdot*4181.6),3), inlet_rise_parallel_equal_length_K=0.0)
CX['CX2_one_foot_stack (DERIVED; flow 0.05 kg/s ASSUMED; cp PUBLIC NIST 25 C)'] = cx2
CX['CX2b_plan_fill'] = dict(hex_prisms=1.0, cylinders_hex_packed=round(math.pi/(2*math.sqrt(3)),6), squares=1.0)
cx3={}
mu0=4e-7*math.pi
for B in [0.05,0.1,0.2,0.5]:
    p=B*B/(2*mu0)
    F=p*0.010*0.050       # edge pad 10 mm x 50 mm, ASSUMED
    cx3[f'B {B} T'] = dict(pressure_kPa=round(p/1000,4), force_N_per_10x50mm_pad=round(F,3), holds_unit_mass_kg=round(F/9.81,3))
CX['CX3_magnetized_edges (DERIVED; ideal contact, PUBLIC magnetic pressure B^2/2mu0)'] = cx3
# CX4 orb catch and equal paths
def solid_angle_poly(verts):
    # sum of triangle solid angles from origin (Van Oosterom-Strackee)
    c=np.mean(verts,axis=0); om_=0
    for i in range(len(verts)):
        a=np.array(c); b=np.array(verts[i]); d=np.array(verts[(i+1)%len(verts)])
        num=abs(np.dot(a,np.cross(b,d))); la,lb,ld=np.linalg.norm(a),np.linalg.norm(b),np.linalg.norm(d)
        den=la*lb*ld+np.dot(a,b)*ld+np.dot(a,d)*lb+np.dot(b,d)*la
        om_+=2*math.atan2(num,den)
    return om_
phi=(1+5**0.5)/2
import itertools as it
V=set
for s in it.product([1,-1],repeat=3):
    for perm in [(0,1,3*phi),(1,2+phi,2*phi),(phi,2,2*phi+1)]:
        for cyc in [(0,1,2),(1,2,0),(2,0,1)]:
            v=tuple(s[k]*perm[cyc[k]] for k in range(3)); V.add(v)
V=np.array(sorted(V)); edge=2.0
# faces: find cycles via plane clustering
from collections import defaultdict
faces=[]
norms=set
for i in range(len(V)):
    for j in range(len(V)):
        pass
# hex and pent face centres: directions of icosahedron vertices (pent) and dodecahedron vertices (hex)
ico=[]
for s1 in [1,-1]:
    for s2 in [1,-1]:
        ico+= [(0,s1,s2*phi),(s1,s2*phi,0),(s2*phi,0,s1)]
dod=[(a,b,c) for a in [1,-1] for b in [1,-1] for c in [1,-1]]+[(0,s1*phi,s2/phi) for s1 in [1,-1] for s2 in [1,-1]]+[(s1/phi,0,s2*phi) for s1 in [1,-1] for s2 in [1,-1]]+[(s2*phi,s1/phi,0) for s1 in [1,-1] for s2 in [1,-1]]
def face_of(dirn):
    dn=np.array(dirn)/np.linalg.norm(dirn); proj=V@dn; m=proj.max; idx=[k for k in range(len(V)) if abs(proj[k]-m)<1e-6]
    pts=V[idx]; c=pts.mean(axis=0); u=pts[0]-c; u/=np.linalg.norm(u); w=np.cross(dn,u)
    ang=[math.atan2(np.dot(p-c,w),np.dot(p-c,u)) for p in pts]
    return [pts[k] for k in np.argsort(ang)]
rng=np.random.default_rng(18)
U=rng.normal(size=(200000,3)); U/=np.linalg.norm(U,axis=1)[:,None]
NH=np.array(dod,float); NH/=np.linalg.norm(NH,axis=1)[:,None]; NP=np.array(ico,float); NP/=np.linalg.norm(NP,axis=1)[:,None]
dh=(V@NH.T).max; dp=(V@NP.T).max
th_=np.where(U@NH.T>0, dh/np.maximum(U@NH.T,1e-12), np.inf).min(axis=1); tp_=np.where(U@NP.T>0, dp/np.maximum(U@NP.T,1e-12), np.inf).min(axis=1)
hexshare=float((th_<tp_).mean)
CX['CX4_orb_catch (DERIVED; Monte Carlo 200000 rays, truncated icosahedron shell)'] = dict(full_shell_all_faces_active=1.0, hex_faces_only=round(hexshare,5), pentagon_faces_only=round(1-hexshare,5), hemisphere_or_flat_board_facing=0.5, count_hex=len(dod), count_pent=len(ico), hex_face_distance_over_pent=round(dh/dp,6))
cx4b={}
cx4b['shell_equal_radius_path_spread']=0.0
cx4b['cube_shell_corner_over_face_centre']=round(math.sqrt(3),6)
for wr in [0.5,1,2,4]:
    cx4b[f'flat_board_width_over_distance_{wr}_edge_over_centre']=round(math.sqrt(1+(wr/2)**2),6)
CX['CX4b_path_length_spread (DERIVED)']=cx4b
cx5={}
for Popt in [1,10,100]:
    for R in [0.05,0.1,0.3]:
        for eta in [0.3,0.5]:
            irr=Popt/(4*math.pi*R*R)
            cx5[f'orb {Popt} W | radius {R} m | converter {eta}'] = dict(W_per_cm2=round(irr/1e4,6), electric_W_per_unit_face_4cm2=round(irr*4e-4*eta,6))
CX['CX5_orb_power_to_units (DERIVED; orb power, radius, converter efficiency ASSUMED)']=cx5
cx6={}
for eta in [0.5,0.7,0.9]:
    cx6[f'split efficiency {eta}']=dict(throughput_vs_absorbing_filter=round(eta/(1/3),4), backlight_power_share_at_equal_light=round((1/3)/eta,4))
for hconv in [5,8]:
    cx6[f'panel back 0.2 m2, h {hconv} W/m2K, 15 K'] = round(hconv*0.2*15,3)
CX['CX6_monitor (DERIVED; ideal absorbing filter passes one third; split efficiency, h, area ASSUMED)']=cx6
OUT['CX']=CX
# =====================================================================================
# HYPERID / GEM (items 1-2)
# =====================================================================================
HY={}
# HY1 helix-twist stack open share, raster
N=700; xs=np.linspace(-1,1,N); X,Y=np.meshgrid(xs,xs); R2=X**2+Y**2
pitch=0.04; hole=0.04*math.sqrt(0.5)    # square holes, open share 0.5
hy1={}
for th in [1.1,2.0,5.0,10.0]:
    open_=np.ones_like(X,dtype=bool); row={}
    for L in range(1,11):
        a=math.radians(th*(L-1)); xr=X*math.cos(a)+Y*math.sin(a); yr=-X*math.sin(a)+Y*math.cos(a)
        lay=(np.mod(xr,pitch)<hole)&(np.mod(yr,pitch)<hole)
        open_&=lay
        if L in (1,2,3,5,10): row[f'{L} layers']=round(float(open_[R2<0.81].mean),5)
    hy1[f'{th} deg per layer']=row
HY['HY1_helix_twist_open_share (MODELED raster 700x700; square holes, open share 0.5; ASSUMED)']=hy1
# HY2 settling of modules (PUBLIC Stokes law) and HY3 gel that holds them (PUBLIC Beris et al. 1985 critical Yg 0.143)
hy2={}; hy3={}
for d_um in [50,200,1000,3000]:
    r=d_um*1e-6/2
    for drho in [300,800,1300]:      # module minus fluid density kg/m3, ASSUMED
        for mu in [0.001,0.01]:      # fluid viscosity Pa s, ASSUMED
            v=2*r*r*drho*9.81/(9*mu)
            hy2[f'd {d_um} um | drho {drho} | mu {mu}']=dict(settle_mm_per_s=round(v*1000,6), time_to_fall_0p1m_s=round(0.1/v,2))
        hy3[f'd {d_um} um | drho {drho}'] = round((2/3)*0.143*r*drho*9.81,6)
HY['HY2_settling (DERIVED, PUBLIC Stokes law)']=hy2
HY['HY3_gel_yield_stress_needed_Pa (DERIVED, PUBLIC Beris 1985 Yg 0.143 with Yg = 3 tau / (2 R drho g))']=hy3
# HY4 spin sorting: radial drift and wall pressure
hy4={}
for rpm in [60,300,1000,3000]:
    w=rpm*2*math.pi/60
    for Rc in [0.05,0.15,0.3]:
        p=0.5*1000*w*w*Rc*Rc
        for d_um in [200,1000]:
            r=d_um*1e-6/2; v=2*r*r*300*w*w*(Rc/2)/(9*0.01)   # drho 300, mu 0.01, mid radius, ASSUMED
            hy4[f'{rpm} rpm | R {Rc} m | d {d_um} um']=dict(g_at_wall=round(w*w*Rc/9.81,3), wall_pressure_kPa=round(p/1000,3), sort_time_across_half_radius_s=round((Rc/2)/v,3))
HY['HY4_spin_sorting (DERIVED; fluid 1000 kg/m3)']=hy4
# HY5 light through the medium to the centre (PUBLIC Beer-Lambert), HY6 coolant rise
hy5={f'attenuation {mu_} 1/m | depth {R} m':round(math.exp(-mu_*R),5) for mu_ in [0.1,1,10] for R in [0.05,0.15,0.3]}
HY['HY5_light_share_reaching_depth (DERIVED; attenuation ASSUMED)']=hy5
hy6={}
for Pm in [0.01,0.1,1.0]:      # W per module, ASSUMED
    for n in [1e5,1e6]:        # modules per litre, ASSUMED cap by packing
        q=Pm*n                 # W per litre
        hy6[f'{Pm} W x {n:.0e} per L']=dict(kW_per_L=round(q/1000,4), flow_L_per_min_per_L_for_10K=round(q/(1000*4181.6*10)*1000*60,4))
HY['HY6_heat_in_the_medium (DERIVED; water-class coolant for the bound)']=hy6
max_mod={}
for d_um in [50,200,1000]:
    vol=(math.pi/6)*(d_um*1e-6)**3
    max_mod[f'd {d_um} um']=dict(random_close_pack_per_L=round(0.64*1e-3/vol,1))
HY['HY6b_module_count_cap (DERIVED; PUBLIC random close packing about 0.64)']=max_mod
# HY7 hardened skin from the same gel (diffusion depth)
hy7={}
for D in [1e-10,1e-9]:
    for mm in [0.5,1,3]:
        t=(mm*1e-3)**2/(4*D)
        hy7[f'D {D} m2/s | skin {mm} mm']=dict(hours=round(t/3600,3))
HY['HY7_skin_cure_time (DERIVED; diffusivity ASSUMED; depth = 2 sqrt(D t))']=hy7
OUT['HY']=HY
json.dump(OUT, open(H+'/RUNS-B2-RESULTS.json','w'), indent=1)
print('ok')
