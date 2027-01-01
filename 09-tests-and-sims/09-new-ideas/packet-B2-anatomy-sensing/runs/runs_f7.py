# F7 runs, Dec 10 2026. Labels: PUBLIC (published relation or value), DERIVED (math on PUBLIC), MODELED (ASSUMED inputs swept worst/mid/best).
import json, math, itertools
R = {}
NIR = json.load(open('/workspace/legal/09-new-ideas/released-four-dec10/RUNS-RESULTS.json'))['NIR_pct_2025e']
# A. cochlea-type strip in a lane wall
g = lambda x: 165.4*(10**(2.1*x)-0.88)   # Greenwood 1990, human, x from apex (PUBLIC)
R['A_greenwood_endpoints_Hz (DERIVED)'] = dict(apex=g(0.0), base=g(1.0), mid=g(0.5))
mats = {'PVDF film':(2.5e9,1780), 'stainless steel 304':(193e9,8000), 'titanium Ti-6Al-4V':(114e9,4430)}  # ASSUMED nominal handbook values
def fcc(E,rho,t,b): return (4.730**2/(2*math.pi))*(t/b**2)*math.sqrt(E/(12*rho))  # clamped-clamped strip across slot width b (PUBLIC beam relation)
A = {}
for (mn,(E,rho)),t in itertools.product(mats.items(), [25e-6,40e-6,100e-6]):
    fr = {}
    for b in [1e-3,2e-3,4e-3,8e-3,16e-3]:
        fd = fcc(E,rho,t,b); w = {}
        for G,lab in [(0.5,'worst'),(0.67,'mid'),(0.8,'best')]:   # ASSUMED added-mass coefficient, water loading
            w[lab] = fd/math.sqrt(1+G*1000*b/(rho*t))
        fr[f'{b*1e3:g} mm'] = dict(dry_Hz=fd, water_Hz=w)
    A[f'{mn}, t={t*1e6:g} um'] = fr
R['A_strip_resonance_by_slot_width (MODELED)'] = A
# taper of a lane 2 to 4 mm (as Shintaku 2 to 4 mm slot, PUBLIC geometry) gives a 4:1 dry frequency span
R['A_frequency_span_for_2x_width_taper (DERIVED)'] = 4.0
# paired strips: location of a source between two strips spaced along a water lane
c = 1481.0  # ASSUMED sound speed in water near 20 C
R['A_pair_location_resolution_m (MODELED)'] = {f'{fs} Hz sampling': c/(2*fs) for fs in [8000,48000,192000]}
# B. baleen-type fringe screen with tongue wiper
B = {}
for d,p in [(0.1e-3,0.3e-3),(0.2e-3,0.5e-3),(0.3e-3,1.0e-3)]:   # ASSUMED fibre diameter and pitch
    B[f'fibre {d*1e3:g} mm pitch {p*1e3:g} mm'] = dict(open_area=(1-d/p)**2, cutoff_mm=(p-d)*1e3)
R['B_fringe_mesh (DERIVED)'] = B
R['B_wiper_interval_gain_vs_dead_end (MODELED, 1/(1-phi), phi = share carried to the trough by crossflow ASSUMED)'] = {str(ph): 1/(1-ph) for ph in [0.5,0.8,0.95]}
# C. turbinate-type regenerative inlet
k,cp,rho_a,mu = 0.0262,1006.0,1.177,1.846e-5   # ASSUMED air near 300 K
C = {}
for gap,L,u in itertools.product([1e-3,2e-3,3e-3],[0.05,0.15,0.30],[0.5,1.0,2.0]):
    h = 7.54*k/(2*gap); ntu = 2*h*L/(rho_a*u*gap*cp); eps = ntu/(1+ntu); dp = 12*mu*u*L/gap**2
    C[f'gap {gap*1e3:g} mm, L {L*100:g} cm, u {u:g} m/s'] = dict(NTU=ntu, effectiveness=eps, pressure_drop_Pa=dp)
R['C_regenerator (PUBLIC relations Nu 7.54, eps=NTU/(1+NTU), plane Poiseuille; inputs ASSUMED)'] = C
# D. ridged fingertip pad
D = {}
for lam in [0.2e-3,0.5e-3,1.0e-3,2.0e-3]:
    D[f'ridge pitch {lam*1e3:g} mm'] = dict(freq_at_0p1_m_s_Hz=0.1/lam, speed_for_250Hz_m_s=250*lam)
R['D_ridge_frequency f=v/lambda (PUBLIC relation, Scheibert 2009; pitches ASSUMED)'] = D
R['D_worst_over_best_response_by_ridge_orientation_sets (DERIVED, same as #382 sets)'] = {n: (math.cos(math.pi/(2*n)) if n>1 else 0.0) for n in [1,2,3,4]}
# six tiers per element (index weights ASSUMED, as the Dec 10 batch-1 runs)
def tiers(cf):
    out={}
    for sup in [False,True]:
        sc=lambda c:(1+c['nir']/100) if sup else 1.0
        k=' U.S. supply' if sup else ''
        out['1 cheapest-best'+k]=max(cf,key=lambda c:c['perf']/(c['cost']*sc(c)))
        out['2 cheapest-fastest'+k]=min(cf,key=lambda c:(c['cost']*sc(c),c['custom'],-c['perf']))
        out['3 cheapest-fastest-best'+k]=max(cf,key=lambda c:c['perf']/(c['cost']*c['custom']*sc(c)))
    out['ceiling']=max(cf,key=lambda c:c['perf'])
    return {k:dict(pick=v['name'],perf=round(v['perf'],4),cost=v['cost'],custom=v['custom'],nir=v['nir']) for k,v in out.items()}
T={}
cf=[]
for (mn,mc,mm) in [('PVDF film',1,[]),('stainless steel 304',2,['chromium','nickel']),('titanium Ti-6Al-4V',3,['titanium'])]:
    for (rn,rc,rp) in [('discrete graded cantilevers',1,0.5),('continuous tapered membrane',2,1.0)]:
        cf.append(dict(name=f'{mn}; {rn}',perf=rp,cost=mc+rc,custom=rc,nir=max([NIR[x] for x in mm] or [0])))
T['A']=dict(basis='perf = place resolution index (continuous 1.0, discrete 0.5 ASSUMED)',tiers=tiers(cf))
cf=[]
for (pn,pc,pm) in [('wedge-wire steel plates',1,['iron and steel']),('polymer plates',1,[]),('titanium plates',3,['titanium'])]:
    for ph in [0.5,0.8,0.95]:
        cf.append(dict(name=f'{pn}; crossflow share {ph}',perf=1/(1-ph),cost=pc+(1 if ph>0.8 else 0),custom=1+(1 if ph>0.8 else 0),nir=max([NIR[x] for x in pm] or [0])))
T['B']=dict(basis='perf = wiper interval gain 1/(1-phi)',tiers=tiers(cf))
cf=[]
for kk,v in C.items():
    if v['pressure_drop_Pa']>200: continue
    gap=float(kk.split()[1]); cf.append(dict(name=kk+'; aluminium scroll',perf=v['effectiveness'],cost=1+(1 if gap<2 else 0),custom=1+(1 if gap<2 else 0),nir=NIR['aluminum']))
    cf.append(dict(name=kk+'; polymer scroll',perf=v['effectiveness'],cost=1+(1 if gap<2 else 0),custom=1+(1 if gap<2 else 0),nir=0))
T['C']=dict(basis='perf = sensible effectiveness; rows with pressure drop over 200 Pa (ASSUMED limit) dropped',tiers=tiers(cf))
cf=[]
for n in [1,2,3]:
    for (mn,mc) in [('silicone pad',1),('printed elastomer pad',2)]:
        cf.append(dict(name=f'{n} ridge orientation set(s); {mn}',perf=R['D_worst_over_best_response_by_ridge_orientation_sets (DERIVED, same as #382 sets)'][n],cost=mc+n-1,custom=n,nir=0))
T['D']=dict(basis='perf = worst/best ridge response over sliding direction',tiers=tiers(cf))
R['TIERS']=T
json.dump(R,open('RUNS-F7.json','w'),indent=1)
print(json.dumps(R['A_greenwood_endpoints_Hz (DERIVED)']))
for m in A: print(m, {b:(round(v['dry_Hz'],4),round(v['water_Hz']['mid'],4)) for b,v in A[m].items()})
print(R['A_pair_location_resolution_m (MODELED)']); print(B)
for kk in ['gap 1 mm, L 5 cm, u 1 m/s','gap 2 mm, L 15 cm, u 1 m/s','gap 3 mm, L 30 cm, u 1 m/s','gap 2 mm, L 30 cm, u 2 m/s']: print(kk, {a:round(b,6) for a,b in C[kk].items()})
print(D)
for e,t in T.items():
    print('==',e)
    for a,b in t['tiers'].items(): print('  ',a,'|',b)
