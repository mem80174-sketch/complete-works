import math, json, os
G = 1361.0; SIG = 5.670e-8
def fresnel(n): r = ((n-1)/(n+1))**2; return (1-r)**2

def cell_eff(C, T, e0=0.295):
    # triple junction: 0.2 percent per K, about 1 point per decade of concentration
    return e0*(1-0.002*(T-301)) + 0.01*math.log10(max(C, 1))

def balance(C, opt, spread_dT=0.0, reject=0.0, emis=0.85):
    # per m2 of aperture; heat leaves from both faces of the whole aperture
    T = 330.0
    for _ in range(60):
        e = cell_eff(C, T+spread_dT)
        heat = G*opt*(1-reject) - G*opt*e
        Tn = (heat/(2*emis*SIG))**0.25
        T = 0.5*(T+Tn)
    return T+spread_dT, e, G*opt*e

def spreader(C, k, t, side=0.003, q=0.7):
    # lateral conduction from cell to tile edge
    rc = side/2; R = rc*math.sqrt(C)
    Qh = G*C*side**2*q
    return Qh/(2*math.pi*k*t)*math.log(R/rc)

def lenslet_mass(pitch, n, rho, fnum=1.5, web=20e-6, fresnel_zones=0):
    f = fnum*pitch; R = (n-1)*f
    sag = (pitch/2)**2/(2*R)
    avg = sag/2 if not fresnel_zones else sag/2/fresnel_zones
    return rho*(avg+web), sag

def array(name, C=1, opt=1.0, lens=0.0, struct=1.2, cell=0.85, spread=0.0, spread_m=0.0, reject=0.0, e0=0.295):
    T, e, W = balance(C, opt, spread, reject)
    if e0 != 0.295: W *= e0/0.295
    m = cell/C + lens + struct + spread_m
    return dict(name=name, C=C, T=T, eff=e, W_m2=W, kg_m2=m, W_kg=W/m, lens=lens)

def accept(C, n=1.0):
    return math.degrees(math.asin(min(1, n/math.sqrt(C))))

def recharge_h(Ewh, P, sun=0.616, eff=0.9):
    return Ewh/(P*sun*eff)

def run():
    # calibrate structure so flat ZTJ roll-out gives 225 W/kg
    _, _, W = balance(1, 1.0)
    st = W/225 - 0.85
    rows = [array('flat roll-out', struct=st)]
    for C in (4, 8, 20):
        for pitch in (0.002, 0.005, 0.02):
            lm, sag = lenslet_mass(pitch, 2.42, 3510)
            dT = spreader(C, 2000, 0.1e-3)
            sm = 3510*0.1e-3
            rows.append(dict(array('diamond lenslets bare', C, fresnel(2.42)*0.97, lm, st, spread=dT, spread_m=sm), pitch=pitch))
            rows.append(dict(array('diamond lenslets coated', C, 0.91, lm, st, spread=dT, spread_m=sm), pitch=pitch))
            rows.append(dict(array('diamond lenslets coated, thin spreader', C, 0.91, lm, st, spread=spreader(C, 2000, 0.02e-3), spread_m=3510*0.02e-3), pitch=pitch))
            ls, _ = lenslet_mass(pitch, 1.41, 1030, fresnel_zones=10)
            rows.append(dict(array('silicone Fresnel', C, 0.91, ls, st, spread=spreader(C, 400, 0.05e-3), spread_m=8960*0.05e-3), pitch=pitch))
            lq, _ = lenslet_mass(pitch, 1.46, 2200, fresnel_zones=10)
            rows.append(dict(array('silica Fresnel on diamond spreader', C, 0.91, lq, st, spread=spreader(C, 2000, 0.02e-3), spread_m=3510*0.02e-3), pitch=pitch))
    # diode readings
    best = max([r for r in rows if r['name']=='diamond lenslets coated, thin spreader'], key=lambda r: r['W_kg'])
    C = best['C']
    ir = array('coated diamond lenslets with infrared rejection', C, 0.91*0.99, best['lens'], st, spread=spreader(C, 2000, 0.02e-3), spread_m=3510*0.02e-3, reject=0.078)
    rows.append(ir)
    # fixed body panel: cosine average over a tumbling or nadir-pointing body
    fixed = dict(rows[0], name='fixed body panel', W_m2=rows[0]['W_m2']*0.5, W_kg=rows[0]['W_kg']*0.5)
    rows.append(fixed)
    # break-even efficiency for diamond lenslets to match flat
    be = 0.295*rows[0]['W_kg']/best['W_kg']
    # concentrator support calibrated to the flown-class Stretched Lens Array, 8x, 1.6 kg/m2
    ls8, _ = lenslet_mass(0.08, 1.41, 1030, fresnel_zones=20)
    sla_struct = 1.6 - 0.85/8 - ls8
    sla = array('SLA check', 8, 0.91, ls8, sla_struct)
    cal = []
    for r in rows:
        if r['C'] > 1:
            m = r['kg_m2'] - st + sla_struct
            cal.append(dict(name=r['name'], C=r['C'], pitch=r.get('pitch'), kg_m2=m, W_kg=r['W_m2']/m))
    # same modern structure plus a standoff frame of 0.15 kg/m2
    mid = [dict(name=r['name'], C=r['C'], pitch=r.get('pitch'), W_kg=r['W_m2']/(r['kg_m2']+0.15)) for r in rows if r['C'] > 1]
    return dict(sla=sla, struct=st, sla_struct=sla_struct, cal=cal, mid=mid, rows=rows, best=best, be_eff=be, accept={c: [accept(c), accept(c, 2.42)] for c in (4, 8, 20, 50)},
                fresnel_diamond=fresnel(2.42))
if __name__ == '__main__':
    R = run()
    json.dump(R, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'raw/solar.json'), 'w'), indent=1)
    print(R['struct'], R['rows'][0]); print(R['best'], R['be_eff'], R['accept'])
    for nm in sorted(set(r['name'] for r in R['rows'])):
        b = max([r for r in R['rows'] if r['name']==nm], key=lambda r: r['W_kg']); print(nm, b['C'], b.get('pitch'), round(b['W_m2']), round(b['kg_m2'],2), round(b['W_kg']), round(b['T']))

    for key in ('cal','mid'):
        for nm in sorted(set(r['name'] for r in R[key])):
            b = max([r for r in R[key] if r['name']==nm], key=lambda r: r['W_kg']); print(key, nm, b['C'], b['pitch'], round(b['W_kg']))
    print(R['sla_struct'])
    print(R['sla'])
