import json, math, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
IN=json.load(open('inputs.json'))
P={k:v['value'] for k,v in IN['water'].items()}
D={k:v['value'] for k,v in IN['decon'].items()}
ATM=101.325

def psat(Tc):  # Antoine, kPa
    return 0.133322*10**(8.07131-1730.63/(233.426+Tc))

def o2_eq(p_abs, Tc=20):
    # Henry: O2 partial pressure of the dry gas fraction in the headspace
    dry=max(p_abs-psat(Tc),0.0)
    return P['o2_sat_mg_L']*dry/(ATM-psat(Tc))

def decay(o2):
    f=min(max(o2/P['o2_sat_mg_L'],0),1)
    return P['decay_anaerobic_per_day']+(P['decay_aerobic_per_day']-P['decay_anaerobic_per_day'])*f

def geom(V, LD=2.0):
    # horizontal cylinder
    d=(4*V/(math.pi*LD))**(1/3); L=LD*d
    A=math.pi*d*L+2*math.pi*d*d/4
    return d,L,A

def shell_t(d, L, dp_kPa, sf=3.0):
    # external pressure buckling, Windenburg-Trilling for short cylinders, capped by long-cylinder
    E=P['E_steel_GPa']*1e9; nu=0.3; p=dp_kPa*1e3*sf
    t_long=d*(p*(1-nu**2)/(2*E))**(1/3)
    # Windenburg: p = 2.42E/(1-nu^2)^0.75 * (t/D)^2.5 / (L/D - 0.45 sqrt(t/D))
    lo,hi=1e-5,0.2
    for _ in range(80):
        t=(lo+hi)/2
        pc=2.42*E/(1-nu**2)**0.75*(t/d)**2.5/(L/d-0.45*math.sqrt(t/d))
        if pc<p: lo=t
        else: hi=t
    return min(hi,t_long)

def vessel(V, mode, n_units=1, p_abs=None):
    p_abs=P['vacuum_kPa_abs'] if p_abs is None else p_abs
    v=V/n_units; d,L,A=geom(v)
    dp=ATM-p_abs
    t_min=0.005
    if mode=='vented':
        t=t_min; mass=A*t*7900
    elif mode=='sealed':
        t=t_min; mass=A*t*7900
    elif mode=='headspace':
        t=max(t_min,shell_t(d,L/4,dp)); mass=A*t*7900*1.1   # ring stiffened, 4 bays
    elif mode=='jacket':
        t_in=t_min
        t_out=max(t_min,shell_t(d+0.1,L/4,dp))
        mass=(A*t_in+A*1.05*t_out)*7900*1.1
        t=t_out
    elif mode=='bladder':
        t=t_min; mass=A*t*7900
    return dict(d=d,L=L,A=A*n_units,t_mm=t*1000,mass_kg=mass*n_units,AV=A/v)

def pump_energy_kWh(Vgas, p_abs, eff=0.3):
    # isothermal work to evacuate a gas volume
    W=ATM*1e3*Vgas*math.log(ATM/p_abs)
    return W/eff/3.6e6

def hold_kW(p_abs, leak, eff=0.3):
    return leak*math.log(ATM/p_abs)/eff/1000

def microbe(days, mode, kill=0.0, ingress=None, chlor=False, o2=None, N0=10.0, leak_event=None):
    ingress=P['vent_ingress_cfu_L_day'] if ingress is None else ingress
    o2=P['o2_sat_mg_L'] if o2 is None else o2
    k=decay(o2)+kill
    N=N0; C=P['chlorine_start_mg_L'] if chlor else 0.0
    dt=0.25; t=0; exceed=None; peak=N
    while t<days:
        ing=ingress if mode=='vented' else 0.0
        if leak_event is not None and t>=leak_event: ing=ingress
        kc=0.0
        if C>P['chlorine_min_mg_L']: kc=5.0  # strong inactivation while residual holds
        N=N*math.exp(-(k+kc)*dt)+ing*dt
        C*=math.exp(-P['chlorine_decay_per_day']*dt)
        peak=max(peak,N)
        if exceed is None and N>P['cfu_limit_per_L']: exceed=t
        t+=dt
    return dict(N_end=N,peak=peak,exceed_day=exceed)

def regrowth(days, mode, kill=0.0, o2=None, ingress=None, chlor=False, mu_max=0.5, K=1e5, leak_event=None, Ks=0.2, N0=10.0, redose=False):
    # heterotrophic regrowth limited by oxygen (Monod) and a carbon-set ceiling K
    ingress=P['vent_ingress_cfu_L_day'] if ingress is None else ingress
    o2=P['o2_sat_mg_L'] if o2 is None else o2
    mu=mu_max*o2/(Ks+o2)
    N=N0; C=P['chlorine_start_mg_L'] if chlor else 0.0
    dt=0.25; t=0; exceed=None
    while t<days:
        ing=ingress if mode=='vented' else 0.0
        if leak_event is not None and t>=leak_event: ing=ingress
        kc=5.0 if C>P['chlorine_min_mg_L'] else 0.0
        r=mu*(1-N/K)-kill-kc
        N=max(N*math.exp(r*dt)+ing*dt,0)
        C*=math.exp(-P['chlorine_decay_per_day']*dt)
        if redose and C<0.5: C=P['chlorine_start_mg_L']
        if exceed is None and N>P['cfu_limit_per_L']: exceed=t
        t+=dt
    return dict(N_end=N,exceed_day=exceed,mu=mu)

def wall_contact_rate(AV, km):
    # first-order bulk removal by a perfectly killing wall, per day
    return km*AV*86400

def site_cost(V, mode, n_units=1, gen=True, lining_usd_m2=0.0, p_abs=None):
    p_abs=P['vacuum_kPa_abs'] if p_abs is None else p_abs
    g=vessel(V,mode,n_units,p_abs)
    base=V*P['tank_cost_usd_m3']
    ref=vessel(V,'vented',n_units)['mass_kg']
    extra=max(g['mass_kg']-ref,0)*P['steel_usd_kg']
    cap=base+extra+lining_usd_m2*g['A']
    # transfer pump to empty in 8 h at 30 m head
    q=V/(8*3600); pump_kW=q*1000*9.81*30/0.7/1000
    vac_kW=0.0; vac_kWh=0.0
    if mode in ('headspace','jacket'):
        Vg=V*0.1 if mode=='headspace' else g['A']*0.05
        vac_kWh=pump_energy_kWh(Vg,p_abs)
        vac_kW=max(hold_kW(p_abs,P['leak_Pa_m3_s']*n_units),0.05)
        cap+=5000*n_units  # vacuum pump and gauges
    if mode=='bladder': cap+=40*g['A']
    gen_kW=0
    if gen:
        gen_kW=max(10,1.25*(pump_kW+vac_kW))
        cap+=gen_kW*P['genset_usd_kW']
    opex=vac_kW*8760*P['elec_usd_kWh']+0.01*cap
    ann=cap*0.1+opex
    return dict(capex=cap,annual=ann,usd_per_L_yr=ann/(V*1000),mass_kg=g['mass_kg'],t_mm=g['t_mm'],gen_kW=gen_kW,vac_kW=vac_kW,pumpdown_kWh=vac_kWh,AV=g['AV'],
                outage_fuel_L=(vac_kW+pump_kW*0.1)*P['outage_h']/P['diesel_kWh_per_L'])

def ship(mode, miles=None, p_abs=None):
    miles=P['ship_miles'] if miles is None else miles
    V=P['iso_tank_m3']
    g=vessel(V,mode,1,p_abs); ref=vessel(V,'vented')['mass_kg']
    extra=max(g['mass_kg']-ref,0)
    tare=P['iso_tank_tare_kg']+extra
    # US road limit: about 26 t for container plus cargo on a 80,000 lb rig
    limit=26000
    water=min(V*1000,limit-tare)
    haul=2*miles*P['truck_usd_mile']
    capex=P['iso_tank_usd']+extra*P['steel_usd_kg']+(5000 if mode in ('headspace','jacket') else 0)
    return dict(tare_kg=tare,water_L=water,haul_usd_per_L=haul/water,capex=capex,t_mm=g['t_mm'],people_days=water/P['people_L_day'])

def leak_detect_h(Vj, leak, dp_kPa=1.0):
    return Vj*dp_kPa*1e3/leak/3600

def decon():
    V=D['bath_m3']
    out={}
    # vortex bath: impeller power and mixing time (Rushton Np 5, N*tm ~ 39 for turbulent)
    T=1.0; Di=T/3
    for rpm in (60,120,240):
        N=rpm/60
        Pw=5*1000*N**3*Di**5
        tm=39/N
        # wall shear estimate from energy dissipation
        eps=Pw/(V*1000)
        tau=1e-3*math.sqrt(eps/1e-6)
        out[f'vortex_{rpm}rpm']=dict(power_W=Pw,mix_s=tm,shear_Pa=tau)
    # removal per cycle: enzyme cleaner + vortex, log reduction
    # mass transfer limited surface removal: Sh ~ Re^0.5
    out['baseline_bleach']=dict(contact_min=D['bleach_contact_min'],log=6.0,note='EPA bleach 60 min; >6 log spores reported')
    out['enzyme_vortex']=dict(log_low=0.5,log_mid=D['enzyme_log'],log_high=4.0)
    out['ions_electrolyzed']=dict(contact_min=5,log=D['ew_log_5min'])
    # Faraday energy for 50 mg/L free chlorine in the bath
    mol=0.05*V*1000/71
    C=mol*2*96485/0.8
    out['ions_electrolyzed']['kWh']=C*5/3.6e6
    # copper silver ions
    out['ions_cuag']=dict(contact_h=24,log=P['cuag_log_per_day'])
    # combined: vortex cleaner then standard bleach
    out['combined_then_standard']=dict(log=D['enzyme_log']+6.0,extra_min=15,extra_kWh=out['vortex_120rpm']['power_W']*0.25/1000)
    return out

def run():
    R={}
    V=P['reserve_m3']
    val={}
    val['psat20_kPa']=psat(20); val['psat100_kPa']=psat(100)
    val['o2_at_atm']=o2_eq(ATM)
    # Roslev check: 35 days anaerobic 48% remaining
    val['roslev_anaerobic_35d']=math.exp(-0.02*35)
    val['chlorine_days_to_0.2']=math.log(P['chlorine_start_mg_L']/P['chlorine_min_mg_L'])/P['chlorine_decay_per_day']
    R['validation']=val
    R['people_served']=V*1000/(P['people_L_day']*P['days_supply'])
    cases={}
    cases['baseline_vented_chlorine']=dict(cost=site_cost(V,'vented',gen=True),bio=microbe(180,'vented',chlor=True))
    cases['baseline_sealed_chlorine']=dict(cost=site_cost(V,'sealed',gen=True),bio=microbe(180,'sealed',chlor=True))
    cases['jacket']=dict(cost=site_cost(V,'jacket'),bio=microbe(180,'jacket'))
    o2=o2_eq(P['vacuum_kPa_abs'])
    cases['headspace']=dict(cost=site_cost(V,'headspace'),bio=microbe(180,'headspace',o2=o2),o2=o2)
    cases['bladder']=dict(cost=site_cost(V,'bladder'),bio=microbe(180,'bladder'))
    cases['retired_TW16']=dict(cost=site_cost(V,'vented',gen=False),bio=microbe(180,'vented',chlor=True))
    R['cases']=cases
    # leak event comparison: a vented tank always ingests; jacket only if both walls fail
    R['leak']={m:microbe(180,m,leak_event=30) for m in ('jacket','headspace')}
    R['leak']['headspace']=microbe(180,'headspace',o2=o2,leak_event=30)
    g=vessel(V,'jacket')
    R['leak_detect_h']={str(l):leak_detect_h(g['A']*0.05,l) for l in (1e-4,1e-3,1e-2)}
    # vacuum sweep
    R['vacuum_sweep']=[dict(p=p,o2=o2_eq(p),decay=decay(o2_eq(p)),head_t=vessel(V,'headspace',1,p)['t_mm'],jack_t=vessel(V,'jacket',1,p)['t_mm'],
        jack_capex=site_cost(V,'jacket',p_abs=p)['capex']) for p in (3,5,10,20,50,80)]
    # units sweep: many small vessels vs one large
    R['units_sweep']=[dict(n=n,**{k:site_cost(V,'jacket',n)[k] for k in ('capex','mass_kg','t_mm','AV')}) for n in (1,4,10,40)]
    # lining break-even
    # contact-only wall limit
    AV=g['AV']
    R['wall_limit']={str(km):wall_contact_rate(AV,km) for km in (1e-8,1e-7,1e-6,1e-5)}
    # kill needed to hold below limit under a leak ingress
    def need(mode,o2v,ing):
        # steady state N = ing/k <= limit
        return max(ing/P['cfu_limit_per_L']-decay(o2v),0)
    R['lining_need']={f'{m}_{ing}':need(m,P['o2_sat_mg_L'] if m=='jacket' else o2,ing) for m in ('jacket','headspace') for ing in (1,10,100)}
    # kill needed for headspace to match jacket die-off
    R['headspace_match_kill']=decay(P['o2_sat_mg_L'])-decay(o2)
    # cost break-even: how much longer storage life must be to pay for the extra cost
    b=cases['baseline_vented_chlorine']['cost']['annual']
    for m in ('jacket','headspace','bladder'):
        c=cases[m]['cost']['annual']
        cases[m]['extra_annual']=c-b
        cases[m]['life_multiple_to_pay']=c/b
    # rotation cost of baseline: replace water every 6 months
    rot=2*V*1.5
    R['baseline_rotation_usd_yr']=rot
    R['ship']={m:ship(m) for m in ('vented','jacket','headspace','bladder')}
    R['ship_sweep']=[dict(miles=mi,vented=ship('vented',mi)['haul_usd_per_L'],jacket=ship('jacket',mi)['haul_usd_per_L']) for mi in (50,200,500,1000)]
    # ingress sweep on baseline
    R['ingress_sweep']=[dict(ing=i,base=microbe(365,'vented',ingress=i,chlor=True),leak=microbe(365,'jacket',ingress=i,leak_event=0)) for i in (0.01,0.1,1,10,100)]
    R['regrowth']={
      'baseline_vented_chlorine':regrowth(365,'vented',chlor=True),
      'jacket':regrowth(365,'jacket'),
      'headspace':regrowth(365,'headspace',o2=o2),
      'headspace_3kPa':regrowth(365,'headspace',o2=o2_eq(3)),
    }
    R['regrowth_kill_need']={m:regrowth(1,m,o2=(o2 if m=='headspace' else None))['mu'] for m in ('jacket','headspace')}
    R['regrowth_sweep']=[dict(p=p,o2=o2_eq(p),**regrowth(365,'headspace',o2=o2_eq(p))) for p in (2.5,3,5,10,20,50)]
    R['lining_with_cuag']={m:regrowth(365,m,kill=P['cuag_log_per_day']*math.log(10),o2=(o2 if m=='headspace' else None),leak_event=0) for m in ('jacket','headspace')}
    R['leak_detect_10Pa_h']={str(l):leak_detect_h(g['A']*0.05,l,0.01) for l in (1e-3,1e-2,1e-1,1)}
    R['sterile_fill']={m:regrowth(365,m,N0=0.0,o2=(o2 if m=='headspace' else None)) for m in ('vented','sealed','jacket','headspace')}
    R['baseline_redosed']=regrowth(365,'vented',chlor=True,redose=True)
    R['redose_kg_Cl_yr']=V*(P['chlorine_start_mg_L']-0.5)*(365/(math.log(2)/P['chlorine_decay_per_day']))/1000
    R['decon']=decon()
    return R

if __name__=='__main__':
    R=run()
    json.dump(R,open('raw/water.json','w'),indent=1)
    print(json.dumps(R,indent=0)[:6000])
