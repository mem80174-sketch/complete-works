"""Duty-cycle system model for the Super-battery."""
import math, json, os
from core import *

P = dict(
  elec=0.1406,          # USD/kWh commercial Oct 2026 EIA
  elec_ind=0.0916,
  T_amb=20.0,
  bridge=1.3,
  ins_k=0.0195, ins_rho=170.0,
  cp=1000.0,            # J/kgK pack heat capacity
  conv_kg_kW=0.25, conv_eff=0.97, conv_usd_kW=40.0,
  sofc_Wkg=130.0, sofc_usd_kW=3000.0, sofc_start_min=30.0, sofc_life_h=20000.0,
  als_cap=1200.0, als_V=1.08, als_rte=0.90, als_cycles=500.0, als_pack=0.73,
  als_cell_usd=20.8, pack_add_usd=30.0, als_elec=10.3, als_rate_scale=1.0,
  al_V=1.2, al_util=0.80, al_elec=0.5, al_hw=3.0, al_case=0.10, al_hw_usd_kW=150.0,
  smelt=14.0, al_loss=0.02, al_usd_kg=2.56,
  dod=0.90,
  idle_h=16.0,
)

def chem(name, p):
    if name == 'LFP':
        return dict(name='LFP', cell=p.get('lfp_cell', 190.0), pack=0.73, Cd=p.get('lfp_Cd', 3.0), Cc=p.get('lfp_Cc', 2.0), rte=0.94, usd=81.0, cycles=3500, hot=False, WhL=400)
    if name == 'PWR':
        return dict(name='Power LFP', cell=2.5*3.3/0.076, pack=0.73, Cd=20.0, Cc=4.0, rte=0.94, usd=200.0, cycles=4000, hot=False, WhL=250)
    if name == 'LIS':
        return dict(name='Li-S', cell=p.get('lis_cell', 400.0), pack=0.64, Cd=1.0, Cc=0.5, rte=0.85, usd=150.0, cycles=300, hot=False, WhL=500)
    if name == 'NMC':
        return dict(name='NMC', cell=270.0, pack=0.62, Cd=3.0, Cc=2.0, rte=0.94, usd=128.0, cycles=1500, hot=False, WhL=700)
    if name == 'NA':
        return dict(name='Sodium-ion', cell=175.0, pack=0.73, Cd=3.0, Cc=2.0, rte=0.92, usd=p.get('na_usd', 90.0), cycles=10000, hot=False, WhL=350)
    if name == 'SI':
        return silicon_lfp(p)
    if name == 'ALS':
        c = als_cell(p['als_cap'], p['als_V'], p['als_elec'])
        scale = 1200.0/p['als_cap']
        return dict(name='Al-S', cell=c['Whkg'], pack=p['als_pack'], rte=p['als_rte'],
                    usd=p['als_cell_usd']*scale + p['pack_add_usd'], cycles=p['als_cycles'], hot=True,
                    WhL=503.0/scale, S_kg_kWh=c['am_g']/c['Wh'], cellobj=c)
    raise KeyError(name)

def silicon_lfp(p):
    """LFP cell from the Pang table with graphite replaced by a silicon-carbon anode."""
    base = lfp_ref()
    q = p.get('si_q', 600.0)          # mAh/g anode, silicon-carbon blend
    ne = base['Ah']*1000*1.1/q/0.955
    mass = base['mass_g'] - base['ne_g'] + ne
    # same relative gain applied to the commercial LFP cell
    gain = base['mass_g']/mass
    cell = p.get('lfp_cell', 190.0)*gain
    # cost: replace graphite 12.3 USD/kg with Si-C
    g_kg_kWh = base['ne_g']/base['Wh']; s_kg_kWh = ne/base['Wh']
    usd = 81.0 - g_kg_kWh*12.3 + s_kg_kWh*p.get('si_usd', 25.0)
    return dict(name='Silicon-carbon LFP', cell=cell, pack=0.73, Cd=3.0, Cc=p.get('si_Cc', 2.0), rte=0.93,
                usd=usd, cycles=p.get('si_cycles', 2000), hot=False, WhL=380*1.16, gain=gain)

def als_power(ch, p, D):
    """Return (kW per nominal kWh, usable fraction) at discharge rate D (on 1675 mAh/g basis)."""
    S = ch['S_kg_kWh']
    # current per gram of sulfur is scaled with usable capacity so a weaker electrode is not credited more power
    I = D*1.675*1000*S*min(p['als_cap']/1200.0, 1.0)          # A per nominal kWh
    Vd = p['als_V']*max(0.6, 1-0.01*math.sqrt(D)*3)
    Pw = I*Vd/1000
    q = min(p['als_cap'], rate_cap(D)*p['als_rate_scale']*(p['als_cap']/1200.0 if p['als_cap']<1200 else 1.0))
    frac = q/p['als_cap']*Vd/p['als_V']
    return Pw, frac

def mission(kind):
    if kind == 'car':
        avg, pk, tp, rg, tr, per, h = 15.0, 120.0, 10.0, -40.0, 8.0, 120.0, 4.0
    elif kind == 'truck':
        avg, pk, tp, rg, tr, per, h = 100.0, 400.0, 60.0, -150.0, 30.0, 600.0, 8.0
    elif kind == 'site':   # construction site duty: stop and go
        avg, pk, tp, rg, tr, per, h = 80.0, 300.0, 40.0, -120.0, 20.0, 300.0, 10.0
    tc = per-tp-tr
    cr = (avg*per - pk*tp - rg*tr)/tc
    return dict(kind=kind, avg=avg, pk=pk, tp=tp, rg=rg, tr=tr, cr=cr, tc=tc, per=per, h=h, E=avg*h)

def profile(m):
    return [(m['tp'], m['pk']), (m['tc'], m['cr']), (m['tr'], m['rg'])]

def pack_of(ch, E_nom, p, t_ins=0.03):
    kg = E_nom*1000/ch['cell']/ch['pack']
    vol = E_nom*1000/ch['WhL']/0.6/1000
    out = dict(kg=kg, loss_kW=0.0, ins_kg=0.0, vol=vol, heat_cap=kg*p['cp'])
    if ch['hot'] and E_nom > 0:
        b = bay(vol, t_ins, p['ins_k'], p['ins_rho'], 105.0, p['T_amb'], p['bridge'])
        out.update(loss_kW=b['loss_W']/1000, ins_kg=b['ins_kg'], kg=kg+b['ins_kg'])
    return out

def battery_need(ch, p, Pdis, Pchg, Euse, t_pk):
    """Nominal kWh needed to deliver Pdis peak, accept Pchg, and hold Euse."""
    if not ch['hot']:
        return max(Euse/p['dod'], Pdis/ch['Cd'], Pchg/ch['Cc'])
    best = None
    for D in (0.2, 0.3, 0.5, 0.75, 1, 1.5, 2, 3, 5, 7, 10, 15, 20):
        Pw, fr = als_power(ch, p, D)
        # energy at that rate; for short peaks only the peak energy is rate limited
        n = max(Pdis/Pw, Euse/(p['dod']*max(fr, 1e-3)) if t_pk > 600 else Euse/p['dod'],
                Pdis*t_pk/3600/(fr*p['dod']), Pchg/10.0)
        if best is None or n < best: best = n
    if p.get('als_maxC'): best = max(best, Pdis/p['als_maxC'])
    return best

def simulate(m, steady, cap_chg, cap_dis, start_min=0.0, early=0.0):
    """Segment simulation. steady = constant source kW. Battery covers remainder.
    Returns battery energy swing, throughput, losses of unmet power."""
    n = int(round(m['h']*3600/m['per']))
    e = 0.0; emin = 0.0; emax = 0.0; thr = 0.0; unmet = 0.0; dump = 0.0; src = 0.0; t = 0.0
    pdis = 0.0; pchg = 0.0
    for i in range(n):
        for dt, L in profile(m):
            on = t >= start_min*60
            s = steady if on else early
            b = L - s
            if b > cap_dis: unmet += (b-cap_dis)*dt/3600; b = cap_dis
            if -b > cap_chg:
                # curtail source first, then dump regen
                ex = -b-cap_chg
                cut = min(ex, s); s -= cut; dump += (ex-cut)*dt/3600; b = -cap_chg
            e -= b*dt/3600
            if b > 0: thr += b*dt/3600
            pdis = max(pdis, b); pchg = max(pchg, -b)
            emin = min(emin, e); emax = max(emax, e)
            src += s*dt/3600; t += dt
    return dict(swing=emax-emin, net=-e, thr=thr, unmet=unmet, dump=dump, src=src, pdis=pdis, pchg=pchg)

def system(m, p, bname, sofc=0.0, fuel='ethanol', al_kW=0.0, cap=None, t_ins=None, start=None,
           jacket=True, h2feed=True, extra_E=0.0, reserve_frac=0.0):
    ch = chem(bname, p)
    f = FUELS[fuel]
    st = p['sofc_start_min'] if start is None else start
    steady = (sofc + al_kW)*p['conv_eff']
    # unlimited probe to find needs
    pr = simulate(m, steady, 1e9, 1e9, st if sofc > 0 else 0.0, al_kW*p['conv_eff'])
    if steady > 0 and not ch['hot']:
        # controller curtails the steady source rather than oversize the battery for charging
        lim = max(abs(m['rg']), (steady-m['cr']))
        pr = simulate(m, steady, lim, 1e9, st if sofc > 0 else 0.0, al_kW*p['conv_eff'])
    Euse = max(pr['swing'], pr['net'], 0.0) + extra_E
    Euse = max(Euse, 0.5)
    tpk = m['tp'] if steady > 0 else m['h']*3600
    if steady == 0:
        # battery alone: average rate governs energy, peak governs power
        if ch['hot']:
            Davg = None
            best=None
            for D in (0.1,0.15,0.2,0.3,0.5,0.75,1,1.5,2,3,5):
                Pw, fr = als_power(ch, p, D)
                n_ = max(pr['pdis']/Pw, pr['pchg']/10.0)
                # average discharge rate at that size
                Da = m['avg']/n_/ (ch['S_kg_kWh']*1675*p['als_V']/1000*min(p['als_cap']/1200.0, 1.0))
                _, fa = als_power(ch, p, max(Da,0.05))
                n_ = max(n_, Euse/(p['dod']*fa))
                if best is None or n_<best: best=n_
            En = best
        else:
            En = max(Euse/p['dod'], pr['pdis']/ch['Cd'], pr['pchg']/ch['Cc'])
    else:
        capkW = cap['kW'] if cap else 0.0
        En = battery_need(ch, p, max(pr['pdis']-capkW, 1e-6), max(pr['pchg']-capkW, 0.0), Euse, m['tp'])
        if ch['hot'] and st > 0 and sofc > 0:
            # during startup the battery carries the average load
            Da = m['avg']/En/(ch['S_kg_kWh']*1675*p['als_V']/1000*min(p['als_cap']/1200.0, 1.0))
            _, fa = als_power(ch, p, max(Da, 0.05))
            En = max(En, Euse/(p['dod']*fa))
    # insulation choice
    if ch['hot']:
        if t_ins is None:
            opts = []
            for ti in (0.01, 0.02, 0.03, 0.05, 0.08, 0.12):
                pk = pack_of(ch, En, p, ti)
                opts.append((pk['kg'] + pk['loss_kW']*24*1000/(ch['cell']*ch['pack']), ti))
            t_ins = min(opts)[1]
        pk = pack_of(ch, En, p, t_ins)
    else:
        pk = pack_of(ch, En, p)
    # heat
    loss_day = pk['loss_kW']*24
    fe = min(f['eff'] + p.get('eff_add', 0.0), 0.75)
    sofc_heat = sofc*(1/fe-1)*0.6 if sofc > 0 else 0.0
    joule = (pr['thr']/m['h'])*(1-ch['rte'])/2
    supplied = 0.0
    if ch['hot']:
        run_h = m['h'] - (st/60 if sofc > 0 else 0)
        avail = joule + (sofc_heat if jacket else 0.0)
        supplied = min(pk['loss_kW'], avail)*max(run_h, 0)
    heat_elec = max(loss_day - supplied, 0.0)
    pcm_kg = 0.0
    if p.get('pcm') and ch['hot'] and sofc > 0 and heat_elec > 0:
        spare = max(sofc_heat - pk['loss_kW'], 0)*(m['h']-st/60)
        store = min(heat_elec, spare)
        pcm_kg = store*3600/p.get('pcm_kJkg', 250.0)*1.2
        heat_elec -= store
    if p.get('host_heat') and ch['hot']:
        heat_elec = 0.0
    cool_kW = max(joule - pk['loss_kW'], 0.0) if ch['hot'] else 0.0
    # mass and energy
    mass = pk['kg'] + cool_kW*p.get('cool_kg_kW', 2.0) + pcm_kg; capex = En*ch['usd'] + pcm_kg*5
    res = dict(batt=ch['name'], E_nom=En, batt_kg=pk['kg'], ins_mm=(t_ins or 0)*1000 if ch['hot'] else 0,
               standby_kW=pk['loss_kW'], cool_kW=cool_kW, pcm_kg=pcm_kg, heat_elec_kWh_day=heat_elec, sofc_heat_kW=sofc_heat,
               swing=pr['swing'], pdis=pr['pdis'], pchg=pr['pchg'])
    srcE = pr['src']/p['conv_eff'] if steady > 0 else 0.0
    tot = sofc+al_kW
    e_al = min(al_kW*m['h'], srcE)
    e_sofc = max(srcE-e_al, 0.0)
    fuel_cost = 0.0; primary = 0.0
    h2E = 0.0
    if al_kW > 0:
        a = alair(max(e_al, 1e-6), al_kW, p['al_V'], p['al_util'], 1.0, p['al_elec'], p['al_hw'], p['al_case'], smelt=p['smelt'])
        am = a['mass_kg']
        if p.get('water_rec') and sofc > 0:
            fk0 = e_sofc/fe/f['LHV']
            wex = fk0*{'ethanol':3*18.02/46.07,'ammonia':1.5*18.02/17.03,'jet':1.3,'ethylene':2*18.02/28.05,'hydrogen':9.0,'diesel':1.3,'methanol':2*18.02/32.04}.get(fuel,1.0)*0.7
            rec = min(0.8*a['water_kg'], wex)   # 20% carried to start
            am -= rec*(1+p['al_case'])
            am += 0.1*sofc   # condenser
            res['water_rec_kg'] = rec
        if p.get('sea'):
            am -= (a['water_kg'] if not p.get('water_rec') else a['water_kg']-res.get('water_rec_kg',0))*(1+p['al_case'])
            am += 0.5*al_kW   # seawater intake and filter
        mass += am; capex += al_kW*p['al_hw_usd_kW'] + a['Al_kg']*p['al_usd_kg']
        fuel_cost += a['recycle_kWh']*p['elec_ind'] + a['Al_kg']*p['al_loss']*p['al_usd_kg']
        primary += a['recycle_kWh']
        if h2feed and sofc > 0: h2E = a['H2_kg']*FUELS['hydrogen']['LHV']*FUELS['hydrogen']['eff']
        res.update(al_kg=am, al_metal=a['Al_kg'], al_Whkg=a['Whkg'], al_rte=a['rte'], h2_kWh=h2E, al_E=e_al)
    if sofc > 0:
        fk = max(e_sofc-h2E, 0)/fe/f['LHV']
        sk = sofc*1000/p['sofc_Wkg'] + sofc*p.get('gt_kg_kW', 0.0)
        mass += sk + fk*(1+f['tank'])
        capex += sofc*p['sofc_usd_kW'] + sofc*p.get('gt_usd_kW', 0.0)
        kw_ = p.get('keepwarm', 0.0)*sofc*(24-m['h'])/f['LHV']
        fuel_cost += (fk+kw_)*f['usd_kg']
        primary += (fk+kw_)*f['LHV']
        res.update(sofc_kg=sk, fuel_kg=fk, sofc_E=e_sofc, fuel=fuel, keepwarm_kg=kw_)
    if tot > 0:
        ck = tot
        mass += ck*p['conv_kg_kW']; capex += ck*p['conv_usd_kW']
        res['conv_kg'] = ck*p['conv_kg_kW']
    mass += p.get('extra_kg', 0.0); capex += p.get('extra_usd', 0.0)
    if cap:
        mass += cap['kg']; capex += cap['usd']; res['cap_kg'] = cap['kg']
    grid = max(pr['net'], 0.0)/ch['rte'] + heat_elec + pr['thr']*(1-ch['rte'])*0.5*(1 if steady > 0 else 0)
    primary += grid
    fuel_cost += grid*p['elec']
    # life: equivalent full cycles per day
    efc = pr['thr']/En
    life_days = min(ch['cycles']/max(efc, 1e-6), 15*365)
    daily_capex = En*ch['usd']/life_days
    if sofc > 0: daily_capex += sofc*p['sofc_usd_kW']/min(p['sofc_life_h']/m['h'], 15*365)
    rest = capex - En*ch['usd'] - sofc*p['sofc_usd_kW']
    daily_capex += rest/(10*365)
    res.update(mass=mass, capex=capex, energy_cost=fuel_cost, daily_cost=daily_capex+fuel_cost,
               Whkg=m['E']*1000/mass, efc=efc, life_days=life_days, grid_kWh=grid,
               eff=m['E']/primary if primary else 0, unmet=pr['unmet'])
    return res

def best_mix(m, p, bname, fuel='ethanol', use_al=False, objective='mass', cap=None, **kw):
    best = None
    fr_s = [0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.05]
    fr_a = [0.1, 0.2, 0.3, 0.4, 0.5] if use_al else [0.0]
    for s in fr_s:
        for a in fr_a:
            if s+a > 1.15: continue
            r = system(m, p, bname, sofc=s*m['avg'], fuel=fuel, al_kW=a*m['avg'], cap=cap, **kw)
            r['sofc_kW'] = s*m['avg']; r['al_kW'] = a*m['avg']
            if best is None or r[objective] < best[objective]: best = r
    return best

def diesel_hybrid(m, p, bname='LFP'):
    """Series diesel hybrid: engine-generator at cruise power with the same battery sizing rules."""
    q = dict(p); q.update(sofc_Wkg=p.get('gen_Wkg', 200.0), sofc_usd_kW=150.0, sofc_start_min=0.0, sofc_life_h=20000.0)
    return best_mix(m, q, bname, fuel='diesel')

def diesel(m, p):
    f = FUELS['diesel']
    eff = 0.42
    fk = m['E']/eff/f['LHV']
    eng = m['pk']*(1343/447.0)*1.3   # engine plus cooling and aftertreatment allowance
    mass = eng + fk*(1+f['tank'])
    capex = m['pk']*60.0
    ec = fk*f['usd_kg']
    life = 20000/m['h']
    return dict(mass=mass, capex=capex, energy_cost=ec, daily_cost=capex/life+ec, Whkg=m['E']*1000/mass, fuel_kg=fk, eff=eff)

def capacitor(m, kW, kind='SC', p=P):
    """Fast store sized to carry kW for the peak duration."""
    if kind == 'SC':
        C, vmax, vmin, esr, kg, usd_kwh = 3000, 2.7, 1.35, 0.00015, 0.475, 10000
    else:
        C, vmax, vmin, esr, usd_kwh = 3300, 3.8, 2.2, 0.001, 15000
        kg = 0.5*C*(vmax**2-vmin**2)/3600/13.0
    Ecell = 0.5*C*(vmax**2-vmin**2)
    need = kW*1000*m['tp']
    n_e = need/Ecell
    # power limit: 10% ESR drop at vmin
    I = 0.1*vmin/esr; Pcell = vmin*0.9*I
    n = max(n_e, kW*1000/Pcell)
    mass = n*kg*1.2 + kW*p['conv_kg_kW']
    usd = n*Ecell/3.6e6*usd_kwh + kW*p['conv_usd_kW']
    return dict(kW=kW, kg=mass, usd=usd, cells=n, kind=kind)
