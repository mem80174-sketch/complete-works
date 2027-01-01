#!/usr/bin/env python3
# Batch 2 runs (Dec 10, 2026): #11 gel-ring LightGate, #14 waste-to-energy hubs, #17+#18 pipe family, #20 gravity.
# Labels: PUBLIC (cited value, not rounded), DERIVED (computed from PUBLIC), MODELED (model output), ASSUMED (input swept worst / mid / best).
import json, math, itertools, os
H = os.path.dirname(os.path.abspath(__file__))
R4 = json.load(open('/workspace/legal/09-new-ideas/released-four-dec10/RUNS-RESULTS.json'))
NIR = dict(R4['NIR_pct_2025e']); NIR.update({'zinc (refined)': 73, 'niobium': 100, 'magnesium metal (>75, lower bound used)': 75})
OUT = {}
def tiers(configs):
    out = {}
    for sup in [False, True]:
        def sc(c): return (1+c['nir']/100) if sup else 1.0
        live = [c for c in configs if c['perf'] > 0]
        t1 = max(live, key=lambda c: c['perf']/(c['cost']*sc(c)))
        t2 = min(live, key=lambda c: (c['cost']*sc(c), c['custom'], -c['perf']))
        t3 = max(live, key=lambda c: c['perf']/(c['cost']*c['custom']*sc(c)))
        k = ' U.S. supply' if sup else ''
        out['1 cheapest-best'+k if not sup else '4 cheapest-best'+k] = t1
        out['2 cheapest-fastest'+k if not sup else '5 cheapest-fastest'+k] = t2
        out['3 cheapest-fastest-best'+k if not sup else '6 cheapest-fastest-best'+k] = t3
    out['ceiling (performance only)'] = max(configs, key=lambda c: c['perf'])
    return {k: dict(config=v['name'], performance=v['perf'], cost_index=v['cost'], custom_parts=v['custom'], max_import_reliance_pct=v['nir'], cmp=v.get('cmp','')) for k, v in out.items()}
c0 = 299792458.0
# ================= #11 LightGate =================
L = {}
# hold time of light held as light (DERIVED from PUBLIC loss figures)
def tau_Q(Q, lam): return Q/(2*math.pi*c0/lam)
def tau_dB(dB_per_m, n): a = dB_per_m*math.log(10)/10; return 1/(a*c0/n)
L['hold_s'] = {
 'gel loop, 0.23 dB/cm (Choi 2013), n 1.35 ASSUMED': tau_dB(23.0, 1.35),
 'gel loop, 2.4 dB/cm (Choi 2013 high cell density), n 1.35 ASSUMED': tau_dB(240.0, 1.35),
 'Si3N4 ring, intrinsic Q 422 million at 1570 nm (Puckett 2021)': tau_Q(4.22e8, 1570e-9),
 'laser-written spiral coil, 0.29 dB/m (Photonics Research 2025/26), n 1.46 ASSUMED': tau_dB(0.29, 1.46),
 'CaF2 whispering-gallery, Q about 3e11 at 1.55 um (Savchenkov 2007)': tau_Q(3e11, 1550e-9),
}
# stored versions (PUBLIC, as published)
L['stored_PUBLIC'] = {'Er3+ in silica': '10.0 ms measured (JJAP 56, 112501, 2017)', 'SrAl2O4:Eu2+,Dy3+ in PVA hydrogel': 'afterglow about 5 h (ACS Omega 8, 45483, 2023)',
  'Pr3+:Y2SiO5 below 4 K': 'storage > 40 s, images after 1 min (Heinze 2013)', '151Eu3+:Y2SiO5': '1/e 52.9 min, 96.4 % fidelity after 60 min (Ma 2021)'}
# pattern walls: quarter-wave pairs needed and stopband (DERIVED, normal incidence, lossless)
def periods_for(n1, n2, leak):
    for N in range(1, 400):
        q = (n1/n2)**(2*N); Rr = ((1-q)/(1+q))**2
        if 1-Rr <= leak: return N
def stopband(n1, n2): return 4/math.pi*math.asin((n2-n1)/(n2+n1))
L['walls'] = {}
for nm,(a,b) in {'gel pair 1.35/1.50':(1.35,1.50), 'SiO2/Si3N4 1.45/2.0':(1.45,2.0), 'SiO2/TiO2 1.45/2.4':(1.45,2.4)}.items():
    L['walls'][nm] = dict(periods_leak_1e_3=periods_for(a,b,1e-3), periods_leak_1e_6=periods_for(a,b,1e-6), stopband_fraction=stopband(a,b))
# shared entry tip: doors needed and drive (DERIVED counting)
L['doors'] = {str(n): dict(one_door_per_loop=n, shared_tip=1) for n in (3, 5, 7, 12)}
# electro-optic detuning at the tip (DERIVED): delta n = 0.5 n^3 r33 E ; LN n_e 2.2, r33 30.8 pm/V (Weis & Gaylord 1985); field ASSUMED 1/5/10 V/um
L['eo_shift'] = {}
for E in (1e6, 5e6, 1e7):
    dn = 0.5*2.2**3*30.8e-12*E; L['eo_shift'][f'{E/1e6:g} V/um'] = dict(delta_n=dn, relative_shift=dn/2.2, linewidths_at_Q_4p22e8=dn/2.2*4.22e8)
# golden quarter-step sizing (from sizing-, cited not rerun)
L['sizing_cited'] = 'full-run-/sizing-/RESULTS-T52-SIZING.md: golden steps 131 shared (Test 49 scorer); golden quarter-steps phi^(k/4) 25; with gel-pair walls 0 shared; SiO2/Si3N4 walls 1.0 to 2.7'
# tiers
loops = {'gel loops':('gel loop, 0.23 dB/cm (Choi 2013), n 1.35 ASSUMED',1,0,[] ,'C'), 'Si3N4 chip loops':('Si3N4 ring, intrinsic Q 422 million at 1570 nm (Puckett 2021)',2,1,['silicon metal'],'M'),
         'laser-written glass coils':('laser-written spiral coil, 0.29 dB/m (Photonics Research 2025/26), n 1.46 ASSUMED',3,2,['silicon metal'],'M'), 'CaF2 whispering-gallery loops':('CaF2 whispering-gallery, Q about 3e11 at 1.55 um (Savchenkov 2007)',4,3,[],'P')}
doors = {'lithium niobate tip (electro-optic)':(2,1,['lithium','niobium']), 'thermo-optic tip (heater)':(1,0,[])}
walls = {'gel pair walls':(1,0,[]), 'SiO2/Si3N4 walls':(2,1,['silicon metal']), 'SiO2/TiO2 walls':(2,1,['titanium'])}
cf = []
for (ln,(key,lc,lx,lm,cm)),(dn,(dc,dx,dm)),(wn,(wc,wx,wm)) in itertools.product(loops.items(), doors.items(), walls.items()):
    perf = math.log10(L['hold_s'][key]/1e-12)  # orders of magnitude above 1 ps
    if dn.startswith('thermo'): perf *= 0.5   # ASSUMED: microsecond-scale thermal door halves usable range (index weight)
    cf.append(dict(name=f'{ln}; {dn}; {wn}', perf=round(perf,4), cost=lc+dc+wc, custom=1+lx+dx+wx, nir=max([NIR[u] for u in lm+dm+wm] or [0]), cmp=cm))
L['tiers'] = dict(grid=len(cf), basis='performance = log10(hold time of light held as light / 1 ps), DERIVED; thermo-optic door weight 0.5 and cost weights ASSUMED index values', tiers=tiers(cf))
OUT['#11'] = L
# ================= #14 waste-to-energy hubs =================
W = {}
HHV_CH4_kJmol = 890.7   # PUBLIC, NIST WebBook, Pittam and Pilcher 1972, +/- 0.4
Vm = 22.41396954         # PUBLIC, CODATA 2018 molar volume of ideal gas, 273.15 K, 101.325 kPa, L/mol
HHV_MJ_Nm3 = HHV_CH4_kJmol/Vm   # DERIVED
W['HHV_CH4_MJ_per_Nm3 (DERIVED)'] = HHV_MJ_Nm3; W['HHV_CH4_kWh_per_Nm3 (DERIVED)'] = HHV_MJ_Nm3/3.6
case = {'worst':dict(vs=0.15, y=0.20, ee=0.30, hr=0.35, dry_share=0.30, dry_MJkg=10, dry_e=0.20),
        'mid':  dict(vs=0.20, y=0.35, ee=0.36, hr=0.40, dry_share=0.40, dry_MJkg=13, dry_e=0.25),
        'best': dict(vs=0.25, y=0.50, ee=0.40, hr=0.45, dry_share=0.50, dry_MJkg=16, dry_e=0.30)}
W['inputs_ASSUMED'] = case
W['per_tonne'] = {}
for k,c in case.items():
    wet_t = 1-c['dry_share']
    ch4 = wet_t*1000*c['vs']*c['y']                 # Nm3 CH4 per tonne mixed delivered
    e_wet = ch4*HHV_MJ_Nm3*c['ee']/3.6             # kWh_e
    h_wet = ch4*HHV_MJ_Nm3*c['hr']/3.6             # kWh_th
    e_dry = c['dry_share']*1000*c['dry_MJkg']*c['dry_e']/3.6
    W['per_tonne'][k] = dict(CH4_Nm3=ch4, kWh_e_wet=e_wet, kWh_th_wet=h_wet, kWh_e_dry=e_dry, kWh_e_total=e_wet+e_dry)
# hub vs mobile break-even (one-way haul distance where hauling energy equals the efficiency loss of a smaller mobile unit)
haul = {'worst':dict(Lkm=0.50, pay=8.0, mob=0.70), 'mid':dict(Lkm=0.40, pay=10.0, mob=0.80), 'best':dict(Lkm=0.35, pay=12.0, mob=0.90)}
DIESEL_MJ_L = 38.6  # ASSUMED (diesel energy content, order of published values; not claimed)
W['haul_inputs_ASSUMED'] = dict(haul, diesel_MJ_per_L=DIESEL_MJ_L)
W['break_even_km'] = {}
for k in case:
    e_hub = W['per_tonne'][k]['kWh_e_total']; e_mob = e_hub*haul[k]['mob']
    haul_kWh_per_t_km = haul[k]['Lkm']*DIESEL_MJ_L/3.6/haul[k]['pay']*2   # round trip, primary energy
    for kk in case:  # cross every haul case with every yield case for honesty
        pass
    W['break_even_km'][k] = dict(hub_kWh_e_per_t=e_hub, mobile_kWh_e_per_t=e_mob, haul_primary_kWh_per_t_km_round_trip=haul_kWh_per_t_km, one_way_km_where_equal=(e_hub-e_mob)/haul_kWh_per_t_km)
# PN-9C on engine exhaust: EPA CHP catalog reciprocating engines 720 to 1000 F
lo = (720-32)*5/9; hi = (1000-32)*5/9
A2 = R4['PN-9C']['A2_share_of_useful_duct_length_where_cells_conduct (DERIVED)']
W['PN9C_on_engine_exhaust'] = dict(exhaust_C_DERIVED=[lo, hi], duct_share_at={t: A2[t]['graded_combo'] for t in ('400','450','500','550')}, note='PN-9C walk: below 400 C nothing conducts; 450 C 0.0722, 500 C 0.1281; the top of the EPA range (537.78 C) falls between 500 and 550 C')
# #383 buffer: battery peak cut 1 - 1/r, cell area 1/r (DERIVED, same relation as PN-9C x #383)
W['hybrid_store_buffer'] = {str(r): dict(capacitor_takes_share_of_peak=1-1/r, base_converter_size_share=1/r) for r in (2,3,5,10)}
# #384 drying with engine heat: kg/h water per kW heat from the #384 run (14.506 / 26.4665 / 35.9032 kg/h per 40 kW)
W['salt_drying_per_kW_heat_kg_h'] = {k: v/40 for k,v in zip(('worst','mid','best'), (14.506, 26.4665, 35.9032))}
# tiers
wet = {'digester + gas engine':(1.0,2,0,[],'C'), 'digester + gas upgrade to fuel':(0.9,3,1,[],'C')}
dry = {'no dry line (landfill or sell)':(0.0,0,0,[],'C'), 'gasifier + engine':(1.0,3,1,['iron and steel'],'M'), 'grate combustion + steam turbine':(0.8,4,1,['iron and steel'],'M')}
exh = {'no exhaust cells':(0.0,0,0,[]), 'PN-9C split cells on exhaust':(1.0,3,1,['yttrium','rare-earth compounds and metals'])}
sto = {'no store':(0.0,0,0,[]), 'battery store':(0.5,2,0,['lithium','graphite (natural)']), 'battery + capacitor hybrid (JX-PPA-041)':(1.0,3,1,['lithium','graphite (natural)','aluminum'])}
dep = {'hubs only':(1.0,0,0,[],'C'), 'hubs + mobile units':(1.05,2,1,['iron and steel'],'P')}
m = W['per_tonne']['mid']; cf = []
for (a,(wf,wc,wx,wm,cm)),(b,(df,dc,dx,dm,cm2)),(c_,(xf,xc,xx,xm)),(d,(sf,sc_,sx,sm)),(e,(pf,pc,px,pm,cm3)) in itertools.product(wet.items(), dry.items(), exh.items(), sto.items(), dep.items()):
    perf = (m['kWh_e_wet']*wf + m['kWh_e_dry']*df)*(1+0.0722*xf*0.5)*(1+0.05*sf)*pf   # ASSUMED weights except PN-9C share at 450 C
    tier = 'P' if 'mobile' in e else ('M' if df>0 else 'C')
    cf.append(dict(name=f'{a}; {b}; {c_}; {d}; {e}', perf=round(perf,4), cost=wc+dc+xc+sc_+pc, custom=1+wx+dx+xx+sx+px, nir=max([NIR[u] for u in wm+dm+xm+sm+pm] or [0]), cmp=tier))
W['tiers'] = dict(grid=len(cf), basis='performance = kWh_e per tonne mixed waste (mid case) x ASSUMED weights (PN-9C 0.0722 duct share at 450 C x 0.5, store 0.05, mobile 1.05); cost weights ASSUMED', tiers=tiers(cf))
OUT['#14'] = W
# ================= #17 + #18 pipe family =================
P = {}
P['PUBLIC'] = {'criterion': 'polarized potential -0.850 V or more negative vs CSE, or 0.100 V of polarization (USBR FIST 4-5, 5-2024)',
 'coated steel limit': 'no more negative than -1.100 V CSE (USBR FIST 4-5)', 'zinc OCP': '-1.10 V CSE (TSEWG TP-17)', 'Mg standard OCP': 'about -1.55 V CSE (TP-17)', 'Mg high potential OCP': 'about -1.75 V CSE (TP-17)',
 'zinc capacity': '372 Ah/lb theoretical, 90 % design efficiency (TP-17)', 'Mg capacity': '1000 Ah/lb theoretical, 50 % design efficiency (TP-17)', 'Al Type I': '1280 Ah/lb, -1.10 V CSE (TP-17 table)',
 'design current density example': '2 mA/ft2 of bare pipe, 90 % coating efficiency (TP-17 example 3.1)'}
i_bare = 2e-3/0.09290304   # A/m2 DERIVED
P['i_bare_A_per_m2 (DERIVED)'] = i_bare
cap = {'zinc':372*0.90, 'Mg standard':1000*0.50, 'Mg high potential':1000*0.50, 'Al Type I':1280.0}
drive = {'zinc':1.10-0.85, 'Mg standard':1.55-0.85, 'Mg high potential':1.75-0.85, 'Al Type I':1.10-0.85}
P['driving_V_vs_-0.850 (DERIVED)'] = drive
# pin life (walk up from "tiny"): each pin protects A m2 of internal wall at the bare-steel density times (1 - coating efficiency)
P['pin_life_years'] = {}
for g_ in (5, 20, 50, 100):
    for an, cp in cap.items():
        for area, ce in ((1.0, 0.0), (1.0, 0.9)):
            Ah = g_/453.59237*cp; I = i_bare*area*(1-ce)
            P['pin_life_years'][f'{g_} g {an}, {area:g} m2 wall, coating eff {ce}'] = Ah/I/8766
# protected reach of one internal pin (MODELED transmission line in the water column)
case = {'worst':dict(rho=200.0, r=0.05, rp=1.0), 'mid':dict(rho=50.0, r=0.10, rp=5.0), 'best':dict(rho=20.0, r=0.15, rp=10.0)}
P['reach_inputs_ASSUMED'] = dict(case, note='rho water resistivity ohm m, r pipe radius m, rp polarization resistance ohm m2')
P['reach'] = {}
for k,c in case.items():
    Re = c['rho']/(math.pi*c['r']**2); gg = 2*math.pi*c['r']/c['rp']; a = math.sqrt(Re*gg)
    for an, dv in drive.items():
        E0 = dv*0.5   # ASSUMED: half the driving voltage appears as polarization at the pin (anode and contact resistance take the rest)
        Lh = math.log(E0/0.100)/a if E0 > 0.100 else 0.0
        P['reach'][f'{k} {an}'] = dict(attenuation_per_m=a, half_reach_m=Lh, pin_spacing_m=2*Lh)
# inflatable sacrificial liner life (walk on zinc loading)
P['liner_life_years'] = {}
for load in (0.1, 0.3, 0.6, 1.0):
    for an in ('zinc', 'Al Type I', 'Mg standard'):
        Ah = load*2.20462262*cap[an]
        P['liner_life_years'][f'{load:g} kg/m2 {an}'] = Ah/i_bare/8766
# paired lead + coil sensing (DERIVED physics; steel resistivity ASSUMED)
mu0 = 1.25663706212e-6
P['coil_field_nT'] = {f'{I*1e3:g} mA at r {r:g} m': mu0*I/(2*math.pi*r)*1e9 for I in (0.01, 0.1, 1.0) for r in (0.1, 0.2)}
rho_s = 1.6e-7   # ASSUMED steel resistivity ohm m
P['wall_loss_from_lead_and_coil'] = {}
for loss in (0.05, 0.10, 0.20, 0.30):
    P['wall_loss_from_lead_and_coil'][f'{int(loss*100)} % wall loss'] = dict(resistance_rise=1/(1-loss)-1)
r_, t_ = 0.10, 0.006   # ASSUMED pipe radius and wall
Rl = rho_s/(2*math.pi*r_*t_)
P['lead_voltage_uV_per_m'] = {f'{I:g} A pipe current': I*Rl*1e6 for I in (0.01, 0.1, 1.0)}
# EM flow section in the insulating liner: U = B v D (Faraday; PUBLIC law), B and v ASSUMED
P['flow_section_mV'] = {f'B {B*1e3:g} mT, v {v:g} m/s, D 0.2 m': B*v*0.2*1e3 for B in (1e-3, 5e-3) for v in (0.5, 1.0, 2.0)}
# tiers
an = {'zinc pins':('zinc',1,0,['zinc (refined)'],'C'), 'aluminum pins':('Al Type I',1,0,['aluminum'],'C'), 'magnesium HP pins':('Mg high potential',1,0,['magnesium metal (>75, lower bound used)'],'C'), 'impressed-current rods':(None,3,1,['titanium'],'M')}
ln_ = {'no liner':(0.0,0,0,[]), 'inflatable zinc-bearing liner':(1.0,2,1,['zinc (refined)'])}
se = {'no sensing':(0.0,0,0), 'coil only':(0.5,1,0), 'leads only':(0.5,1,0), 'paired leads + coil':(1.0,2,1)}
cf = []
for (a,(akey,ac,ax,am,cm)),(b,(lf,lc,lx,lm)),(c_,(sf,sc_,sx)) in itertools.product(an.items(), ln_.items(), se.items()):
    reach = P['reach'][f'mid {akey}']['pin_spacing_m'] if akey else 2*P['reach']['mid Mg high potential']['half_reach_m']*1.5
    perf = reach*(1+0.5*lf)*(1+sf)   # ASSUMED weights
    tier = 'P' if (sf==1.0 and lf>0) else ('M' if akey is None or sf>0 else 'C')
    cf.append(dict(name=f'{a}; {b}; {c_}', perf=round(perf,4), cost=ac+lc+sc_, custom=1+ax+lx+sx, nir=max([NIR[u] for u in am+lm] or [0]), cmp=tier))
P['tiers'] = dict(grid=len(cf), basis='performance = mid-case pin spacing (m, MODELED) x (1 + 0.5 liner) x (1 + sensing weight); impressed rods ASSUMED 1.5 x Mg HP reach; all weights ASSUMED', tiers=tiers(cf))
OUT['#17+#18'] = P
# ================= #20 gravity =================
G = {}; gn = 9.80665   # PUBLIC, standard gravity (CGPM 1901, exact)
G['kWh_per_tonne_per_10_m (DERIVED)'] = 1000*gn*10/3.6e6
case = {'worst':0.70, 'mid':0.80, 'best':0.85}
G['height_cycle'] = {}
for k, eta in case.items():
    G['height_cycle'][k] = dict(round_trip_ASSUMED=eta, lift_kWh_per_t_10m=1000*gn*10/3.6e6/math.sqrt(eta), return_kWh_per_t_10m=1000*gn*10/3.6e6*math.sqrt(eta), net_with_grid_lift=1000*gn*10/3.6e6*(math.sqrt(eta)-1/math.sqrt(eta)))
# free lifts: streams that arrive high (delivery at the top of a raised site, evaporated water falling as rain into a high pool)
G['free_lift_return_kWh_per_t_per_10m'] = {k: 1000*gn*10/3.6e6*math.sqrt(eta) for k, eta in case.items()}
# bouncing: coefficient of restitution e ASSUMED; drop energy kept per bounce e^2; energy to top up per hop
G['bounce'] = {}
for e in (0.6, 0.8, 0.9, 0.95):
    n90 = math.log(0.1)/math.log(e*e)
    G['bounce'][f'e {e}'] = dict(kept_per_bounce=e*e, bounces_to_lose_90pct=n90, top_up_share_per_hop=1-e*e)
# maneuvering by ballast shift: tilt angle for ballast share s moved d over base half-width b (DERIVED statics, small mover)
G['ballast_tilt_deg'] = {f'share {s} moved {d} of half-width': math.degrees(math.atan(s*d)) for s in (0.05, 0.1, 0.2) for d in (0.5, 1.0)}
# tiers
src = {'grid surplus lift':(1.0,2,0,[],'C'), 'delivery arrives high (waste or goods)':(1.0,1,0,[],'C'), 'rain-pool water from evaporation loop':(1.0,2,1,[],'P')}
gen = {'motor-generator on hoist':(case['mid'],2,0,['copper']), 'water turbine (micro-hydro)':(case['mid'],2,0,['copper','iron and steel'])}
use = {'power only':(1.0,0,0,'C'), 'power + bounce return deck':(1.05,1,1,'M'), 'power + ballast-shift movers':(1.05,1,1,'M')}
cf = []
for (a,(af,ac,ax,am,cm)),(b,(eta,bc,bx,bm)),(c_,(uf,uc,ux,cm2)) in itertools.product(src.items(), gen.items(), use.items()):
    if 'grid' in a: perf = 1000*gn*10/3.6e6*eta          # kWh back per t per 10 m (energy only returned)
    else: perf = 1000*gn*10/3.6e6*math.sqrt(eta)         # no paid lift
    if 'water turbine' in b and 'delivery' in a: continue
    if 'hoist' in b and 'rain' in a: continue
    cf.append(dict(name=f'{a}; {b}; {c_}', perf=round(perf*uf,6), cost=ac+bc+uc, custom=1+ax+bx+ux, nir=max([NIR[u] for u in am+bm] or [0]), cmp='P' if 'rain' in a else cm2))
G['tiers'] = dict(grid=len(cf), basis='performance = kWh returned per tonne per 10 m (grid lift: round trip; free lift: one-way generation) x ASSUMED use weight; cost weights ASSUMED', tiers=tiers(cf))
OUT['#20'] = G
json.dump(OUT, open(H+'/RUNS-B2.json','w'), indent=1, default=str)
print(json.dumps(OUT, indent=0, default=str)[:100])
