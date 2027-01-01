"""Hybrid rocket feed retest. Uses only the public thermochemistry from the engine library."""
import sys, math, json, os
sys.path.insert(0, '/workspace/legal/day-one-rebuild-2026-12-29/tests/t03/common')
import engine_model as E
G0 = 9.80665
_p = E.propellant('methane', 33e6, 34.34)
ETA = (350*G0 - _p['pe']*_p['eps']*_p['cstar']/_p['pc'])/_p['ve']

CELLS = {
 'P45B': dict(wh=242.0, c=10.0, loss=0.08),
 '50E': dict(wh=256.0, c=2.0, loss=0.05),
 'A123': dict(wh=109.0, c=20.0, loss=0.08),
 'Si450': dict(wh=450.0, c=2.0, loss=0.06),
 'AlS': dict(wh=300.0, c=2.0, loss=0.10),
 'AlAir': dict(wh=400.0, c=0.5, loss=0.0),
}
PACK = 1.25; DOD = 0.9

def battery(P, Ewh, cell='P45B'):
    c = CELLS[cell] if isinstance(cell, str) else cell
    Ecell = Ewh/(DOD*(1-c['loss']))
    m_e = Ecell/c['wh']; m_p = P/(c['wh']*c['c'])
    return PACK*max(m_e, m_p)

def prop(fuel, pc, eps):
    p = E.propellant(fuel, pc, eps)
    return p, E.isp(p, 0, ETA)

def pump_power(p, mdot, pc, dp_frac=1.3, eta_p=0.65):
    of = p['of']; mf = mdot/(1+of); mo = mdot-mf
    dp = dp_frac*pc
    return (mf*dp/p['rho_f'] + mo*dp/p['rho_o'])/eta_p, mf, mo, dp

def turbopump_mass(p, mdot, pc, rpm=30000):
    _, mf, mo, dp = pump_power(p, mdot, pc)
    w = rpm*2*math.pi/60
    D = mf/w*(dp/p['rho_f'])**1.5 + mo/w*(dp/p['rho_o'])**1.5
    A, B = (6.29, 0.981e-3) if D < 3e4 else ((21, 0.82e-3) if D <= 8e5 else (80, 0.3e-3))
    if p['rho_f'] < 200: B *= 0.7
    return A + B*D

def chamber_mass(p, mdot, pc, eps):
    At = mdot*p['cstar']/pc; rt = math.sqrt(At/math.pi)
    rc = rt*2.0; Lc = 0.25
    Sc = 2*math.pi*rc*Lc + math.pi*rc**2
    re = rt*math.sqrt(eps); Ln = 0.8*(re-rt)/math.tan(math.radians(15))
    Sn = math.pi*(re+rt)*math.hypot(Ln, re-rt)
    tc = max(0.003, 2*pc*rc/300e6)
    return 8000*(Sc*tc + Sn*0.0012)

def calibrate_mass():
    p, _ = prop('methane', 5e6, 100)
    md = 26000/(343*G0)
    Ps = pump_power(p, md, 5e6)[0]
    return (35-Ps/1000/7.0-Ps/1000/15.0)/chamber_mass(p, md, 5e6, 100)
KCH = calibrate_mass()

def gg_fraction(p, mdot, pc):
    Ps = pump_power(p, mdot, pc)[0]
    g = 1.3; cp = 2500; T = 900
    w = 0.45*cp*T*(1-15**(-(g-1)/g))
    return Ps/w/mdot

def gg_isp(isp, f):
    return isp*(1-f) + f*0.35*isp

def tank_mass(prop_kg, rho, ptank, sigma=250e6, dens=2800):
    V = 1.05*prop_kg/rho
    return 1.5*ptank*V*dens/sigma*1.3

def pressurant(prop_kg, rho, ptank):
    V = 1.05*prop_kg/rho
    mhe = ptank*V/(2077*200)*1.2
    return mhe*1.8

def dv(m0, mp, isp):
    return isp*G0*math.log(m0/(m0-mp))

class Stage:
    def __init__(s, F=20e3, prop=4000.0, pc=3e6, eps=100.0, payload=1000.0, fuel='methane', dryf=0.10, bus=1.0):
        s.F, s.prop, s.pc, s.eps, s.payload, s.fuel, s.bus = F, prop, pc, eps, payload, fuel, bus
        s.p, s.isp = prop_(fuel, pc, eps)
        s.mdot = F/(s.isp*G0); s.tb = prop/s.mdot
        s.dry = dryf*prop
prop_ = prop

def engine(S, frac=1.0, n=1):
    return n*KCH*chamber_mass(S.p, S.mdot*frac/n, S.pc, S.eps)

def bus_batt(S):
    return battery(S.bus*1e3, S.bus*1e3*0.6, '50E')

def elec(S, frac=1.0, cell='P45B', burns=1, motor=7.0, share_time=1.0, store=None):
    Ps = pump_power(S.p, S.mdot*frac, S.pc)[0]
    Pe = Ps/0.93
    Ewh = Pe*S.tb*share_time/burns/3600
    mb = store(Pe, Ewh) if store else battery(Pe, Ewh, cell)
    mb = max(0.0, mb - bus_batt(S))
    mm = Ps/1000/motor + Ps/1000/15.0
    return dict(m=mb+mm, mb=mb, mm=mm, P=Pe, Ewh=Ewh)

def turb(S, frac=1.0, n=1):
    return n*turbopump_mass(S.p, S.mdot*frac/n, S.pc)

def rel_parallel(qs, beta):
    gm = math.exp(sum(math.log(q) for q in qs)/len(qs))
    ind = 1.0
    for q in qs: ind *= q*(1-beta)
    return beta*gm + ind

Q = dict(e=0.004, t=0.004, p=0.002, ch=0.002, v=0.0005, beta_same=0.10, beta_div=0.02, hall=0.02)

def evaluate(kind, S, cell='P45B', burns=1, share=0.6, q=Q, extra=0.0, motor=7.0, diag=False, ncl=6, hall_kg=0.0, pb=None, store=None, catch=0.8):
    qv = q['v']*((1-catch) if diag else 1.0)
    fg = gg_fraction(S.p, S.mdot, S.pc)
    ig = gg_isp(S.isp, fg)
    ch = engine(S)
    el = lambda fr=1.0, st=1.0: elec(S, fr, cell, burns, motor, st, store)
    e = dict(mb=0.0, P=0.0, Ewh=0.0); out_frac = 0.0
    valve = 0.04*ch + 0.5
    if kind == 'gg':
        m = ch+turb(S); I = ig; f = q['t']+q['ch']
    elif kind == 'exp':
        m = ch+turb(S)*1.1; I = S.isp; f = q['t']+q['ch']
    elif kind in ('gg2', 'exp2'):
        m = engine(S, 1, 2)+turb(S, 1, 2)*(1.1 if kind=='exp2' else 1); I = ig if kind=='gg2' else S.isp
        qe = q['t']+q['ch']; f = rel_parallel([qe, qe], q['beta_same']); out_frac = 0.5
    elif kind == 'ggN':
        m = engine(S, 1, ncl)+turb(S, 1, ncl); I = ig
        qe = q['t']+q['ch']; f = rel_parallel([qe]*ncl, q['beta_same']); out_frac = 1-1/ncl
    elif kind == 'pf':
        pt = 1.25*S.pc
        m = ch + tank_mass(S.prop, S.p['rho_bulk'], pt) - tank_mass(S.prop, S.p['rho_bulk'], 3e5) + pressurant(S.prop, S.p['rho_bulk'], pt)
        I = S.isp; f = q['p']+q['ch']
    elif kind == 'el':
        e = el(); m = ch+e['m']; I = S.isp; f = q['e']+q['ch']
    elif kind == 'el2':
        e = el(); m = engine(S, 1, 2)+e['m']+0.5*e['mb']; I = S.isp
        qe = q['e']+q['ch']; f = rel_parallel([qe, qe], q['beta_same']); out_frac = 0.5
    elif kind == 'coupled':
        e = el(); m = ch+e['m']+turb(S)*0.6; I = S.isp
        f = q['ch'] + 0.5*q['e'] + rel_parallel([0.5*q['e'], 0.5*q['t']], q['beta_div'])
    elif kind == 'C':
        pb = pb or S.pc; pt = 1.25*pb
        e = el()
        m = ch+e['m']+valve + tank_mass(S.prop, S.p['rho_bulk'], pt) - tank_mass(S.prop, S.p['rho_bulk'], 3e5) + pressurant(S.prop, S.p['rho_bulk'], pt)
        I = S.isp; f = q['ch']+qv+rel_parallel([q['e'], q['p']], q['beta_div']); out_frac = pb/S.pc
    elif kind in ('M', 'P'):
        e = el(); m = ch+e['m']+turb(S)+valve; I = S.isp
        f = q['ch']+qv+rel_parallel([q['e'], q['t']], q['beta_div']); out_frac = 1.0
        if kind == 'P': m += hall_kg
    elif kind == 'two':
        e = el(share)
        m = engine(S, share)+engine(S, 1-share)+e['m']+turb(S, 1-share)
        I = share*S.isp + (1-share)*ig
        f = rel_parallel([q['e']+q['ch'], q['t']+q['ch']], q['beta_div']); out_frac = min(share, 1-share)
    elif kind == 'cofeed':
        e = el(share)
        m = ch+e['m']+turb(S, 1-share)+valve
        I = share*S.isp + (1-share)*ig
        f = q['ch']+qv+rel_parallel([q['e'], q['t']], q['beta_div']); out_frac = min(share, 1-share)
    elif kind == 'cluster':
        ne = max(1, round(ncl*share)); ng = max(1, ncl-ne); sh = ne/(ne+ng)
        e = el(sh)
        m = engine(S, sh, ne)+engine(S, 1-sh, ng)+e['m']+turb(S, 1-sh, ng)
        I = sh*S.isp+(1-sh)*ig
        qe = q['e']+q['ch']; qt = q['t']+q['ch']
        a = qe*q['beta_same'] + (qe*(1-q['beta_same']))**ne
        b = qt*q['beta_same'] + (qt*(1-q['beta_same']))**ng
        f = q['beta_div']*math.sqrt(qe*qt) + a*b; out_frac = 1-1/(ne+ng)
    elif kind == 'boost':
        e = el(1.0, share)
        m = ch+e['m']+turb(S)+valve; I = share*S.isp+(1-share)*ig
        f = q['ch']+qv+rel_parallel([q['e'], q['t']], q['beta_div']); out_frac = 1.0
    else: raise ValueError(kind)
    if diag: m += 1.5
    m += extra
    m0 = S.prop + S.dry + bus_batt(S) + m + S.payload
    return dict(kind=kind, m=m, isp=I, dv=dv(m0, S.prop, I), dv_empty=dv(m0-S.payload, S.prop, I), rel=1-f, mb=e['mb'], P=e['P'], Ewh=e['Ewh'], out=out_frac, m0=m0)

def best_pressure(kind, S, pcs=(1e6, 1.5e6, 2e6, 3e6, 4e6, 6e6), **kw):
    best = None
    for pc in pcs:
        if kind.startswith('exp') and pc > 4e6: continue
        T = Stage(S.F, S.prop, pc, S.eps, S.payload, S.fuel, S.dry/S.prop, S.bus)
        r = evaluate(kind, T, **kw); r['pc'] = pc
        if best is None or r['dv'] > best['dv']: best = r
    return best
