import json, math, os, copy
from system import *
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'raw'); os.makedirs(OUT, exist_ok=True)

def save(name, obj):
    json.dump(obj, open(os.path.join(OUT, name+'.json'), 'w'), indent=1, default=float)

def with_(**kw):
    q = dict(P); q.update(kw); return q

DEMO = with_(als_cap=520.0)          # demonstrated thick electrode, Pang 2022
TODAY = with_(sofc_Wkg=25.0)         # Bloom Energy Server class

def bisect(fn, lo, hi, n=40):
    """fn(x) true when x is enough. returns smallest x where fn true (monotone)."""
    if not fn(hi): return None
    if fn(lo): return lo
    for _ in range(n):
        mid = (lo+hi)/2
        if fn(mid): hi = mid
        else: lo = mid
    return hi

def stationary(bname, p, kW=1000.0, h=4.0, price=None):
    ch = chem(bname, p)
    usd = ch['usd'] if price is None else price
    if ch['hot']:
        D = None
        En = kW*h/p['dod']
        for _ in range(5):
            D = kW/En/(ch['S_kg_kWh']*1675*p['als_V']/1000*min(p['als_cap']/1200.0, 1.0))
            _, fr = als_power(ch, p, max(D, 0.05))
            En = kW*h/(p['dod']*fr)
        best=None
        for ti in (0.03,0.05,0.08,0.12,0.2,0.3):
            pk = pack_of(ch, En, p, ti)
            joule = kW*(1-ch['rte'])/2
            heat = max(pk['loss_kW']*24 - min(joule, pk['loss_kW'])*2*h, 0)
            c = heat*p['elec_ind'] + pk['ins_kg']*20/3650
            if best is None or c<best[0]: best=(c,pk,heat,ti)
        _, pk, heat, ti = best
    else:
        En = kW*h/p['dod']; pk = pack_of(ch, En, p); heat = 0.0; ti=0
    life = min(ch['cycles'], 20*365)
    capex = En*usd + pk['ins_kg']*20
    loss = kW*h*(1/ch['rte']-1) + heat
    lcos = (capex/life + loss*p['elec_ind'])/(kW*h)
    return dict(batt=ch['name'], E_nom=En, kg=pk['kg'], capex=capex, heat_kWh_day=heat, ins_mm=ti*1000,
                standby_kW=pk['loss_kW'], lcos=lcos, life_days=life, rte=kW*h/(kW*h+loss))

def validate():
    v = {}
    a, l, n = als_cell(), lfp_ref(), nmc_ref()
    v['pouch_Ah'] = dict(als=(a['Ah'], 8.95), lfp=(l['Ah'], 2.646), nmc=(n['Ah'], 2.751))
    v['pouch_Whkg'] = dict(als=a['Whkg'], lfp=l['Whkg'], nmc=n['Whkg'])
    v['als_vs_lfp_same_geometry'] = a['Whkg']/l['Whkg']
    # ELTECH 60 kW 720 kWh: 600 lb Al, 600 lb water, 600 lb O2, 400 lb equipment
    lb = 0.4536
    e = alair(720, 60, V=1.1, util=0.81, water_ratio=1.0, elec_ratio=0.0, hw_kg_kW=400*lb/60, case_frac=0, o2=True)
    v['eltech'] = dict(model_Al_kg=e['Al_kg'], ref_Al_kg=600*lb, model_mass=e['mass_kg'], ref_mass=2200*lb,
                       model_Whkg=e['Whkg'], ref_Whkg=327/lb)
    v['al_theoretical_Whkg'] = 3*F/MW['Al']/3.6*2.7
    m = mission('truck')
    tot = sum(dt*L for dt, L in profile(m))/m['per']
    v['profile_avg'] = (tot, m['avg'])
    s = simulate(m, 0, 1e9, 1e9)
    v['energy_balance_kWh'] = (s['net'], m['E'])
    v['bloom_Wkg'] = 325000/13000
    v['desta_Wkg'] = 2900/160
    return v

def v_waste():
    m = mission('car'); out = {}
    for b in ('LFP','NMC','NA','SI'):
        out[b] = system(m, P, b)
    out['SI_high'] = system(m, with_(si_q=1500.0, si_usd=50.0, si_cycles=1000), 'SI')
    out['SI_gain'] = silicon_lfp(P)['gain']; out['SI_high_gain'] = silicon_lfp(with_(si_q=1500.0))['gain']
    # aerogel fire barrier between cells: 1 mm sheets on one face of each cell
    out['barrier_kg_per_kWh'] = (1000/400.0/1000)/0.03*0.001*170  # 30 mm thick cells, 1 mm sheet
    out['breakeven_si_cycles'] = bisect(lambda c: system(m, with_(si_cycles=c), 'SI')['daily_cost'] <= out['LFP']['daily_cost'], 100, 20000)
    out['breakeven_na_usd'] = bisect(lambda u: system(m, with_(na_usd=-u), 'NA')['daily_cost'] <= out['LFP']['daily_cost'], -300, 0)
    out['breakeven_na_usd'] = -out['breakeven_na_usd'] if out['breakeven_na_usd'] is not None else None
    out['stationary'] = {b: stationary(b, P, price=(70.0 if b=='LFP' else None)) for b in ('LFP','NA')}
    return out

def v_design():
    """: , adding chlorine or ammonia and aluminum."""
    out = {}
    for k in ('car','truck'):
        m = mission(k); d = {}
        d['battery_only'] = system(m, P, 'SI')
        d['LFP_only'] = system(m, P, 'LFP')
        for fu in ('ethanol','ethylene','jet','ammonia'):
            d['SI+'+fu] = best_mix(m, P, 'SI', fuel=fu)
            d['LFP+'+fu] = best_mix(m, P, 'LFP', fuel=fu)
        d['SI+ethanol_today'] = best_mix(m, TODAY, 'SI')
        d['ALS+ammonia'] = best_mix(m, P, 'ALS', fuel='ammonia')
        d['SI+alair'] = min((system(m, P, 'SI', al_kW=f*m['avg']) for f in (0.3,0.5,0.7,0.9,1.0)), key=lambda r:r['mass'])
        out[k] = d
    # chemistry bounds for a single-cell reading
    out['bounds'] = {
      'Al-S theoretical Wh/kg active': 3*F/(2*MW['Al']+3*MW['S'])*2/3.6*1.1,
      'Al-air theoretical Wh/kg Al': 3*F/MW['Al']/3.6*2.7,
      'Al-Cl2 theoretical Wh/kg': 6*F/(2*MW['Al']+3*MW['Cl2'])/3.6*2.0,
      'ammonia LHV Wh/kg': FUELS['ammonia']['LHV']*1000,
      'ethanol LHV Wh/kg': FUELS['ethanol']['LHV']*1000,
      'jet LHV Wh/kg': FUELS['jet']['LHV']*1000,
    }
    return out

def v_C():
    out = {}
    for k in ('car','truck'):
        m = mission(k)
        d = {b: system(m, P, b) for b in ('LFP','NMC','NA','ALS')}
        d['ALS_demo'] = system(m, DEMO, 'ALS')
        d['ALS_cold'] = system(m, with_(T_amb=-20.0), 'ALS')
        ch = chem('ALS', P); pk = pack_of(ch, d['ALS']['E_nom'], P, d['ALS']['ins_mm']/1000)
        d['cold_start_kWh'] = pk['heat_cap']*(105-20)/3.6e6
        d['hold_hours_105_to_93'] = pk['heat_cap']*12/(pk['loss_kW']*1000)/3600
        d['be_cap_vs_NMC_mass'] = bisect(lambda c: system(m, with_(als_cap=c), 'ALS')['mass'] <= d['NMC']['mass'], 200, 1675)
        d['be_cap_vs_LFP_mass'] = bisect(lambda c: system(m, with_(als_cap=c), 'ALS')['mass'] <= d['LFP']['mass'], 200, 1675)
        d['be_cycles_vs_LFP_cost'] = bisect(lambda c: system(m, with_(als_cycles=c), 'ALS')['daily_cost'] <= d['LFP']['daily_cost'], 50, 50000)
        out[k] = d
    st = {b: stationary(b, P, price={'LFP':70.0,'NA':80.0,'ALS':None}[b]) for b in ('LFP','NA','ALS')}
    st['ALS_demo'] = stationary('ALS', DEMO)
    st['be_cycles'] = bisect(lambda c: stationary('ALS', with_(als_cycles=c))['lcos'] <= st['LFP']['lcos'], 50, 50000)
    st['be_cycles_demo'] = bisect(lambda c: stationary('ALS', with_(als_cap=520.0, als_cycles=c))['lcos'] <= st['LFP']['lcos'], 50, 100000)
    out['stationary'] = st
    return out

def v_alair():
    m = mission('truck'); out = {}
    cases = {'optimistic': dict(al_V=1.3, al_util=0.9, al_elec=0.2, al_hw=2.0),
             'middle': {},
             'phinergy_like': dict(al_V=1.1, al_util=0.75, al_elec=2.0, al_hw=6.0, al_case=0.2)}
    for n, c in cases.items():
        q = with_(**c)
        a = alair(m['E'], m['avg'], q['al_V'], q['al_util'], 1.0, q['al_elec'], q['al_hw'], q['al_case'])
        sysr = min((system(m, q, 'LFP', al_kW=f*m['avg']) for f in (0.5,0.7,0.9,1.0)), key=lambda r:r['mass'])
        sysA = min((system(m, q, 'ALS', al_kW=f*m['avg']) for f in (0.5,0.7,0.9,1.0)), key=lambda r:r['mass'])
        out[n] = dict(cassette=a, with_LFP=sysr, with_ALS=sysA)
    out['LFP'] = system(m, P, 'LFP')
    # swap time: energy delivered per minute of downtime
    a = out['middle']['cassette']
    out['swap'] = {str(t): dict(kW_equiv=m['E']/(t/60)) for t in (1, 5, 15)}
    out['fast_charge_min_at_1.2MW'] = m['E']/1200*60
    # break-even electricity price for aluminum recycling vs diesel fuel cost
    d = diesel_hybrid(m, P)
    out['diesel_hybrid'] = d
    out['be_elec_vs_diesel'] = (d['energy_cost'] - a['Al_kg']*P['al_loss']*P['al_usd_kg'])/a['recycle_kWh']
    out['be_elec_vs_LFP'] = (out['LFP']['energy_cost'] - a['Al_kg']*P['al_loss']*P['al_usd_kg'])/a['recycle_kWh']
    return out

def v_M():
    out = {}
    for k in ('truck','site','car'):
        m = mission(k); d = {}
        d['M'] = best_mix(m, P, 'ALS')
        d['M_cost'] = best_mix(m, P, 'ALS', objective='daily_cost')
        d['M_ammonia'] = best_mix(m, P, 'ALS', fuel='ammonia')
        d['M_hydrogen'] = best_mix(m, P, 'ALS', fuel='hydrogen')
        d['M_demo'] = best_mix(m, DEMO, 'ALS')
        d['M_today'] = best_mix(m, TODAY, 'ALS')
        d['M_nojacket'] = best_mix(m, P, 'ALS', jacket=False)
        d['M_warm'] = best_mix(m, with_(keepwarm=0.03), 'ALS', start=0.0)
        d['PWR_SOFC'] = best_mix(m, P, 'PWR')
        d['be_sofc_usd_vs_diesel'] = bisect(lambda u: best_mix(m, with_(sofc_usd_kW=-u), 'ALS')['daily_cost'] <= diesel_hybrid(m, P)['daily_cost'], -20000, 0, 20)
        if d['be_sofc_usd_vs_diesel'] is not None: d['be_sofc_usd_vs_diesel'] *= -1
        d['M_cold70'] = best_mix(m, P, 'ALS', start=70.0)
        d['LFP_SOFC'] = best_mix(m, P, 'LFP')
        d['LFP'] = system(m, P, 'LFP'); d['NMC'] = system(m, P, 'NMC')
        d['diesel_hybrid'] = diesel_hybrid(m, P)
        d['be_sofc_Wkg_vs_diesel'] = bisect(lambda w: best_mix(m, with_(sofc_Wkg=w), 'ALS')['mass'] <= d['diesel_hybrid']['mass'], 20, 1000, 20)
        d['be_sofc_usd_vs_LFP'] = bisect(lambda u: best_mix(m, with_(sofc_usd_kW=-u), 'ALS', objective='daily_cost')['daily_cost'] <= d['LFP']['daily_cost'], -5000, 0, 20)
        if d['be_sofc_usd_vs_LFP'] is not None: d['be_sofc_usd_vs_LFP'] *= -1
        out[k] = d
    # depot megapack: 1 MW, 4 h
    out['depot'] = dict(ALS=stationary('ALS', P), LFP=stationary('LFP', P, price=70.0))
    return out

def v_P():
    out = {}
    for k in ('truck','car'):
        m = mission(k); d = {}
        d['P'] = best_mix(m, P, 'ALS', use_al=True)
        d['P_cost'] = best_mix(m, P, 'ALS', use_al=True, objective='daily_cost')
        d['P_noh2'] = system(m, P, 'ALS', sofc=d['P']['sofc_kW'], al_kW=d['P']['al_kW'], h2feed=False)
        d['P_demo'] = best_mix(m, DEMO, 'ALS', use_al=True)
        d['P_today'] = best_mix(m, TODAY, 'ALS', use_al=True)
        d['P_ammonia'] = best_mix(m, P, 'ALS', fuel='ammonia', use_al=True)
        d['M'] = best_mix(m, P, 'ALS')
        d['LFP'] = system(m, P, 'LFP'); d['NMC'] = system(m, P, 'NMC')
        d['diesel_hybrid'] = diesel_hybrid(m, P)
        # reserve reading: Stage 2 carried as a 20% range reserve
        r = d['M']; a = alair(0.2*m['E'], 0.3*m['avg'], P['al_V'], P['al_util'], 1.0, P['al_elec'], P['al_hw'], P['al_case'])
        d['reserve'] = dict(kg=a['mass_kg'], E=0.2*m['E'], total_kg=r['mass']+a['mass_kg'],
                            Whkg=1.2*m['E']*1000/(r['mass']+a['mass_kg']),
                            fuel_equiv_kg=0.2*m['E']/FUELS['ethanol']['eff']/FUELS['ethanol']['LHV']*1.08)
        out[k] = d
    # long haul sensitivity
    out['duration'] = {}
    for h in (2, 4, 8, 16, 24):
        m = mission('truck'); m['h'] = h; m['E'] = m['avg']*h
        out['duration'][h] = dict(LFP=system(m,P,'LFP')['mass'], ALS=system(m,P,'ALS')['mass'],
            M=best_mix(m,P,'ALS')['mass'], P=best_mix(m,P,'ALS',use_al=True)['mass'], D=diesel_hybrid(m,P)['mass'])
    return out

def v_hex():
    """Hexformer: 50 MVA transformer, co-located 5 MW / 20 MWh backup."""
    MVA = 50.0
    noload = 0.0005*MVA*1000; load = 0.004*MVA*1000   # kW
    lf = 0.5
    loss = noload + load*lf**2
    st = stationary('ALS', P, 5000, 4); sl = stationary('LFP', P, 5000, 4, price=70.0); sn = stationary('NA', P, 5000, 4, price=80.0)
    # oil temperature vs load, IEEE C57.91 style top-oil rise
    R = load/noload; rise_rated = 55.0; amb = 20.0
    oil = amb + rise_rated*((lf**2*R+1)/(R+1))**0.8
    oil_full = amb + rise_rated
    # heat pump lift from oil to 110 C
    def cop(Ts, Th=110.0, eff=0.5):
        return eff*(Th+273.15)/(Th-Ts)
    c = cop(oil)
    hp_kW = st['standby_kW']/c
    # swell recapture: 1.2 pu for 1 s on the transformer rating
    swell_kWh = 0.2*MVA*1000*1/3600
    m = dict(tp=1.0)
    cap = capacitor(m, 5000, 'SC')
    # outage backup hours
    return dict(loss_kW=loss, oil_C=oil, oil_full_C=oil_full, cop=cop(oil), hp_kW=hp_kW,
                direct_heat_possible=oil_full > 105, ALS=st, LFP=sl, NA=sn,
                swell_kWh=swell_kWh, cap_kg=cap['kg'], cap_usd=cap['usd'],
                backup_h_at_10pct=20000/(0.1*MVA*1000),
                sofc_bay=dict(kW=1000, heat_kW=1000*(1/0.52-1)*0.6))

def v_pod():
    """25 t payload in a 9 m pod, lunar night 354 h."""
    M = 25000.0; night = 354.0
    out = {}
    sig = 5.67e-8
    for name, cap in (('ALS', 1200.0), ('ALS_demo', 520.0)):
        q = with_(als_cap=cap); ch = chem(name[:3], q)
        # MLI blanket
        vol_per_kWh = 1000/ch['WhL']/0.6/1000
        kg_per_kWh = 1000/ch['cell']/ch['pack']
        E = M/kg_per_kWh
        for _ in range(4):
            vol = E*vol_per_kWh; s = vol**(1/3); A = 6*s*s
            Q = 0.03*sig*A*((378.15)**4 - 100**4)/1000
            heat = Q*night
            usable = E*q['dod'] - heat
            E = (M - A*1.0)/kg_per_kWh
        out[name] = dict(E_nom=E, usable=usable, loss_kW=Q, heat_kWh=heat, kW_night=usable/night, Whkg=usable*1000/M)
        # warmup from 20 C
        out[name]['warmup_kWh'] = M*1000*85/3.6e6
    for name, w in (('Li-ion SOA', 160.0), ('RFC minimum', 320.0), ('RFC threshold', 600.0)):
        out[name] = dict(usable=M*w/1000, kW_night=M*w/1000/night, Whkg=w)
    # one-shot cascade with carried oxygen
    f = FUELS['ethanol']
    kwh_per_kg_prop = f['LHV']*f['eff']/(1+f['o2'])/1.1
    out['ethanol_O2_oneshot_Whkg'] = kwh_per_kg_prop*1000
    a = alair(1000, 10, 1.2, 0.8, 1.0, 0.5, 3.0, 0.1, o2=True)
    out['alO2_oneshot_Whkg'] = a['Whkg']
    # engine heat: fraction of a burn
    burn_s = 300; 
    out['engine_heat_needed_kW_for_warmup_in_300s'] = out['ALS']['warmup_kWh']*3600/burn_s
    # electric pump for hybrid rocket feed: 1 MW for 300 s
    Ep = 1000*300/3600
    ch = chem('ALS', P)
    n = battery_need(ch, P, 1000, 0, Ep, 300)
    nl = battery_need(chem('NMC', P), P, 1000, 0, Ep, 300)
    np_ = battery_need(chem('PWR', P), P, 1000, 0, Ep, 300)
    nd = battery_need(chem('ALS', DEMO), DEMO, 1000, 0, Ep, 300)
    out['pump'] = dict(E=Ep, ALS_kg=pack_of(ch, n, P)['kg'], ALS_demo_kg=pack_of(chem('ALS',DEMO), nd, DEMO)['kg'], NMC_kg=pack_of(chem('NMC',P), nl, P)['kg'], PWR_kg=pack_of(chem('PWR',P), np_, P)['kg'])
    # jettison: delta-v gain from dropping an empty pod
    ve = 340*9.81
    out['jettison_dv_gain_per_10pct_mass'] = ve*math.log(1/0.9)
    # flip: RCS impulse to rotate a 200 t, 40 m stack 180 deg in 60 s
    I = 200000*40**2/12; w = math.pi/60*2
    out['flip_impulse_Ns'] = 2*I*w/20*2
    out['flip_prop_kg'] = out['flip_impulse_Ns']/(220*9.81)
    out['be_cap_vs_Li'] = bisect(lambda c: (1000/(1000/als_cell(c)['Whkg']/0.73))*0.9 >= 160, 200, 1675)
    return out

if __name__ == '__main__':
    import sys
    todo = sys.argv[1:] or ['validate','v_waste','v_design','v_C','v_alair','v_M','v_P','v_hex','v_pod']
    for t in todo:
        r = globals()[t](); save(t, r); print('done', t, flush=True)
