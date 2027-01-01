import json, math, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import model as M, solar as SO
from scipy.optimize import brentq
R = {}
S = M.Stage()
R['stage'] = dict(F=S.F, prop=S.prop, pc=S.pc, isp=S.isp, tb=S.tb, payload=S.payload, dry=S.dry, bus_batt=M.bus_batt(S))
sol = SO.run()
flat = sol['rows'][0]
def pick(key, nm): return max([r for r in sol[key] if r['name']==nm], key=lambda r: r['W_kg'])
dia = pick('cal', 'diamond lenslets coated, thin spreader')
sil = pick('cal', 'silica Fresnel on diamond spreader')
R['solar_pick'] = dict(flat=flat['W_kg'], diamond=dia['W_kg'], silica_diamond=sil['W_kg'])

def arm(P, wkg):
    return P/wkg + 3.0 + 0.0003*P   # arms and hinges

# Hall sized to array power
def hall(P, xe):
    F = P/1000*0.0593; isp = 1600
    md = F/(isp*M.G0)
    hw = P/1350*4 + P/1000*4 + 0.12*xe + 3
    return dict(P=P, F=F, isp=isp, md=md, hw=hw, xe=xe, m=hw+xe)

PA = 5000.0
H = hall(PA, 40)
R['hall'] = H

kinds = ['gg','exp','gg2','exp2','pf','el','el2','coupled','C','M','P','two','cofeed','cluster','ggN','boost']
V = {}
for k in kinds:
    kw = dict(hall_kg=H['m']) if k=='P' else {}
    if k=='boost': kw['share']=0.3
    V[k] = M.evaluate(k, S, **kw)
    V[k]['best'] = M.best_pressure(k, S, **kw)
R['versions'] = V
# Tier C with partial backup pressure
R['C_partial'] = [dict(M.evaluate('C', S, pb=pb), pb=pb) for pb in (0.5e6, 1e6, 1.5e6, 2e6)]
R['share'] = {k: [dict(M.evaluate(k, S, share=x), share=x) for x in (0.5, 0.6, 0.7, 0.8, 0.9)] for k in ('two','cofeed')}
R['cluster'] = [dict(n=n, hyb=M.evaluate('cluster', S, ncl=n), base=M.evaluate('ggN', S, ncl=n)) for n in (3, 4, 6, 9, 12)]
R['diag'] = {c: M.evaluate('M', S, diag=True, catch=c)['rel'] for c in (0.5, 0.8, 0.95)}
# Hall recovery
R['hall_recovery'] = dict(any_prop=1-(1-V['P']['rel'])*M.Q['hall'],
    dv=M.dv(V['P']['m0']-S.payload, H['xe'], H['isp']),
    days=H['xe']/H['md']/86400/0.616)

# multi-burn recharge
MB = []
for b in (1, 2, 3, 4, 6, 8):
    for k in ('M', 'two'):
        r = M.evaluate(k, S, burns=b)
        MB.append(dict(k=k, burns=b, dv=r['dv'], mb=r['mb'], recharge_h=max(1.0, SO.recharge_h(r['Ewh'], PA-S.bus*1e3))))
R['multiburn'] = MB

# combined system: propulsion plus solar arms. Baseline carries only its bus array.
busA = arm(S.bus*1e3/0.6, flat['W_kg'])
base = M.evaluate('gg2', S, extra=busA)
comb = {}
for k in ('M', 'two', 'cofeed', 'cluster'):
    for b in (1, 2, 4):
        for nm, w in (('flat', flat['W_kg']), ('diamond', dia['W_kg']), ('silica_diamond', sil['W_kg'])):
            for P in (2500, 5000, 10000):
                r = M.evaluate(k, S, burns=b, diag=True, extra=arm(P, w))
                comb[f'{k}|{b}|{nm}|{P}'] = dict(dv=r['dv'], rel=r['rel'], m=r['m'], recharge_h=max(1.0, SO.recharge_h(r['Ewh'], P-S.bus*1e3)), total_wait_h=(b-1)*max(1.0, SO.recharge_h(r['Ewh'], P-S.bus*1e3)))
R['combined'] = dict(base=base, bus_array=busA, cases=comb)

# battery break-even
def be(k, ref='gg2', **kw):
    t = M.evaluate(ref, S)['dv']
    g = lambda x: M.evaluate(k, S, cell=dict(wh=x, c=10, loss=0.08), **kw)['dv'] - t
    return brentq(g, 50, 1e5) if g(1e5) > 0 else None
R['breakeven'] = {k: be(k, **({'hall_kg':H['m']} if k=='P' else {})) for k in ('el','C','M','P','two','cofeed','cluster')}
R['breakeven_exp'] = {k: be(k, 'exp2') for k in ('M','two')}
R['cells'] = {c: {k: M.evaluate(k, S, cell=c)['dv'] for k in ('M','two')} for c in M.CELLS}

# reliability sweeps
RS = []
for bs in (0.05, 0.1, 0.2):
    for bd in (0.01, 0.02, 0.05, 0.1):
        q = dict(M.Q, beta_same=bs, beta_div=bd)
        RS.append(dict(bs=bs, bd=bd, gg2=M.evaluate('gg2',S,q=q)['rel'], two=M.evaluate('two',S,q=q)['rel'], M=M.evaluate('M',S,q=q)['rel'], cl=M.evaluate('cluster',S,q=q)['rel']))
R['rel_sweep'] = RS
R['qfeed'] = [dict(q=x, gg=M.evaluate('gg',S,q=dict(M.Q,e=x,t=x))['rel'], gg2=M.evaluate('gg2',S,q=dict(M.Q,e=x,t=x))['rel'], M=M.evaluate('M',S,q=dict(M.Q,e=x,t=x))['rel'], two=M.evaluate('two',S,q=dict(M.Q,e=x,t=x))['rel']) for x in (0.001,0.004,0.01,0.02)]
R['qvalve'] = [dict(v=x, M=M.evaluate('M',S,q=dict(M.Q,v=x))['rel']) for x in (0.0001,0.0005,0.002)]

# scale
SC = []
for F, pr in ((5e3,1e3),(10e3,2e3),(20e3,4e3),(50e3,10e3),(100e3,20e3),(500e3,100e3)):
    T = M.Stage(F, pr, 3e6, 100, 0.25*pr)
    SC.append(dict(F=F, **{k: M.evaluate(k,T)['dv'] for k in ('gg2','exp2','el','M','two')}, two4=M.evaluate('two',T,burns=4)['dv']))
R['scale'] = SC
T = M.Stage(100e3, 20e3, 6e6, 80, 2e3, dryf=0.08)
R['first_pass_stage'] = {k: M.evaluate(k, T)['dv'] for k in ('gg2','el','M','two')}
R['first_pass_stage']['two4'] = M.evaluate('two', T, burns=4)['dv']
R['motor'] = {m: M.evaluate('two', S, motor=m)['dv'] for m in (4, 7, 12)}

# finite burn loss for an orbit raise if one engine is out
def finite_loss(m0, F, isp, dvreq):
    # planar two-body integration, thrust along velocity
    mu = 3.986e14; r0 = 6.771e6
    x, y, vx, vy = r0, 0.0, 0.0, math.sqrt(mu/r0)
    m = m0; md = F/(isp*M.G0); t = 0; dt = 2.0; acc = 0
    while acc < dvreq:
        r = math.hypot(x, y); v = math.hypot(vx, vy)
        a = F/m
        ax = -mu*x/r**3 + a*vx/v; ay = -mu*y/r**3 + a*vy/v
        vx += ax*dt; vy += ay*dt; x += vx*dt; y += vy*dt
        m -= md*dt; acc += a*dt; t += dt
    r = math.hypot(x, y); v2 = vx*vx+vy*vy
    en = v2/2 - mu/r
    return en
m0 = V['gg2']['m0']
e_imp = (math.sqrt(3.986e14/6.771e6)+1500)**2/2 - 3.986e14/6.771e6
def eq(F):
    # delta-v needed to reach the same energy as an impulsive 1500 m/s
    g = lambda d: finite_loss(m0, F, 360, d) - e_imp
    return brentq(g, 1400, 3000, xtol=2)
R['finite'] = {f: eq(S.F*f) for f in (1.0, 0.5, 0.4)}

# electric propulsion alongside chemical
def ep_mix(frac_ep, P=20000):
    h = hall(P, 0)
    m_dry = S.dry + M.engine(S) + M.turb(S) + arm(P, flat['W_kg']) + h['hw']
    # fixed 4000 m/s mission
    d1 = 4000*(1-frac_ep); d2 = 4000*frac_ep*1.6  # low thrust penalty
    mf = m_dry + S.payload
    m1 = mf*math.exp(d2/(1600*M.G0)); m0 = m1*math.exp(d1/(360*M.G0))
    return dict(frac=frac_ep, m0=m0, days=(m1-mf)/h['md']/86400/0.616)
R['ep_mix'] = [ep_mix(f) for f in (0.0, 0.25, 0.5, 0.75)]
mf = S.dry + M.engine(S) + M.turb(S) + S.payload + busA
R['chem_only_m0'] = mf*math.exp(4000/(360*M.G0))
json.dump(R, open('raw/results.json','w'), indent=1, default=float)
for k in kinds:
    v = V[k]; print(k, round(v['m']), round(v['isp'],1), round(v['dv']), round(v['rel'],5), round(v['mb']), 'best', v['best']['pc']/1e5, round(v['best']['dv']))
print(R['breakeven'], R['breakeven_exp']); print(R['cells']); print(R['hall_recovery'], H)
for x in MB: print(x)
print(R['scale']); print(R['first_pass_stage']); print(R['finite']); print(R['ep_mix'], R['chem_only_m0'])
print('base', base['dv'])
for k,v in sorted(comb.items(), key=lambda kv:-kv[1]['dv'])[:8]: print(k, v)
print([ (round(c['pb']/1e5), round(c['dv'])) for c in R['C_partial']])
print([(c['n'], round(c['hyb']['dv']), round(c['base']['dv']), c['hyb']['rel']) for c in R['cluster']])
print([(c['share'], round(c['dv'])) for c in R['share']['two']])
print(R['diag'], R['motor'])
