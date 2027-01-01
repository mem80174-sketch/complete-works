# F8 runs, Dec 10 2026. Relay transmission T from the earlier SIM prism_route_74 (stealth- run, Nov 26 2026): worst 0.582, mid 0.782, best 0.953.
import json, math, itertools
NIR = json.load(open('/workspace/legal/09-new-ideas/released-four-dec10/RUNS-RESULTS.json'))['NIR_pct_2025e']
R = {}
T = {'worst':0.582,'mid':0.782,'best':0.953}
# 1. Top-up: transparent emissive layer on the relay exit adds (1-T)*Ls; exact match up to Ls* = Lmax/(1-T)
Lt = [400,1000,1500]   # ASSUMED max luminance of a transparent emissive layer, nits
Lo = [1500,3000,5000]  # opaque panel range from the Nov 26 run, nits
R['1_match_limit_topup_nits (MODELED)'] = {f'T {k} {v}': {f'Lmax {L}': L/(1-v) for L in Lt} for k,v in T.items()}
R['1_match_limit_display_only_nits (from Nov 26 run)'] = Lo
R['1_match_limit_relay_only'] = 'none: error 1-T at every scene brightness'
R['1_share_kept_on_power_loss (= T)'] = T
# top-up power share: emissive layer only supplies (1-T) of the scene, versus all of it for a display-only pillar
R['1_emitted_light_share_vs_display_only (DERIVED = 1-T)'] = {k:1-v for k,v in T.items()}
# 2. eye box of relay vs pillar size
E = {}
for w,D,a in itertools.product([0.08,0.12,0.15],[0.5,0.7,0.9],[2,4,6]):   # ASSUMED pillar width m, eye distance m, relay field half-angle deg
    E[f'w {w} D {D} a {a}'] = dict(pillar_deg=math.degrees(2*math.atan(w/(2*D))), eyebox_m=2*D*math.tan(math.radians(a)))
R['2_eyebox (DERIVED geometry, ASSUMED inputs)'] = E
# 3. clear panel guided-light check: critical angle (n ASSUMED nominal)
n = {'polycarbonate':1.586,'acrylic':1.491,'soda-lime glass':1.52,'sapphire':1.77,'ALON':1.79,'spinel':1.72}
R['3_critical_angle_deg (DERIVED)'] = {k: math.degrees(math.asin(1/v)) for k,v in n.items()}
R['3_guided_transmission_over_1m (MODELED, absorption per m ASSUMED)'] = {str(al): math.exp(-al*1.0) for al in [0.05,0.2,0.5]}
# 4. fixed-viewer corner unit: parallax error for a viewer moved d from the design point (background B behind, viewer D in front)
P = {}
for d,D,B in itertools.product([0.1,0.3,0.5],[2.0,5.0],[2.0,10.0]):
    P[f'd {d} D {D} B {B}'] = math.degrees(math.atan(d*B/(D*(D+B))))
R['4_parallax_error_deg (DERIVED, ASSUMED inputs)'] = P
# six tiers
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
cf=[]
for (rn,Tv,rc,rx,rm) in [('2-4 surface periscope, plain mirrors',0.582,1,1,['aluminum']),('coated prism relay, 4 prisms',0.782,2,2,['aluminum']),('8-12 surface coated prism relay',0.953,3,3,['aluminum'])]:
    for (dn,L,dc) in [('no emissive layer',0,0),('transparent emissive layer 400 nits',400,1),('transparent emissive layer 1500 nits',1500,2)]:
        perf = Tv if L==0 else min(1.0, (Tv*8000+L)/8000)   # share of a 8000 nit daylight scene matched (scene ASSUMED inside the 5-10k range)
        cf.append(dict(name=f'{rn}; {dn}',perf=perf,cost=rc+dc,custom=rx+(1 if L else 0),nir=max(NIR[x] for x in rm)))
R['TIERS_relay']=dict(basis='perf = share of an 8000 nit daylight scene matched (relay T plus top-up, capped at 1)',tiers=tiers(cf))
cf=[]
for (mn,mc,tr) in [('polycarbonate',1,0.88),('acrylic',1,0.92),('glass-fibre/epoxy index-matched',2,0.75),('ALON',4,0.85),('spinel',4,0.87)]:
    for (hn,hc) in [('no built-in check',0),('edge-light check',1)]:
        cf.append(dict(name=f'{mn}; {hn}',perf=tr*(1.0 if hc else 0.5),cost=mc+hc,custom=1+hc,nir=60 if mn=='ALON' else 0))
R['TIERS_panel']=dict(basis='perf = light through (Nov 26 table) x check factor (no check 0.5 ASSUMED)',tiers=tiers(cf))
json.dump(R,open('RUNS-F8.json','w'),indent=1)
print(json.dumps(R['1_match_limit_topup_nits (MODELED)'],indent=0)); print(R['3_critical_angle_deg (DERIVED)'])
for k in ['w 0.12 D 0.7 a 2','w 0.12 D 0.7 a 4','w 0.12 D 0.7 a 6','w 0.08 D 0.5 a 4','w 0.15 D 0.9 a 4']: print(k,E[k])
print({k:round(v,6) for k,v in P.items()})
for e in ['TIERS_relay','TIERS_panel']:
    print('==',e)
    for a,b in R[e]['tiers'].items(): print('  ',a,'|',b)
