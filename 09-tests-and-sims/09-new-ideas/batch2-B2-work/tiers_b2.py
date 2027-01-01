#!/usr/bin/env python3
# B2 six tiers (the Dec 6 tiers), Thu Dec 10, 2026. Cost and custom-part counts are ASSUMED index weights, not dollars or days. Import reliance: USGS MCS 2026 (2025e), from ../released-four-dec10/RUNS-RESULTS.json.
import json, itertools
H='/workspace/legal/09-new-ideas/batch2-B2-work'
NIR=json.load(open('/workspace/legal/09-new-ideas/released-four-dec10/RUNS-RESULTS.json'))['NIR_pct_2025e']; NIR['magnesium metal']=75  # MCS 2026 prints >75 for 2025e; 75 used as the floor
V=json.load(open(H+'/RUNS-VESSEL-GYRO.json')); TR=json.load(open(H+'/RUNS-TRUMPET.json')); CH=json.load(open(H+'/RUNS-CHAOS.json'))
def tiers(configs):
    out={}
    for sup in (False,True):
        sc=(lambda c:(1+c['nir']/100)) if sup else (lambda c:1.0)
        live=[c for c in configs if c['perf']>0]
        t1=max(live,key=lambda c:c['perf']/(c['cost']*sc(c)))
        t2=min(live,key=lambda c:(c['cost']*sc(c),c['custom'],-c['perf']))
        t3=max(live,key=lambda c:c['perf']/(c['cost']*c['custom']*sc(c)))
        k=' U.S. supply' if sup else ''
        out['1 cheapest-best'+k if not sup else '4 cheapest-best'+k]=t1; out[('2' if not sup else '5')+' cheapest-fastest'+k]=t2; out[('3' if not sup else '6')+' cheapest-fastest-best'+k]=t3
    ceil=max(configs,key=lambda c:c['perf'])
    perfs=sorted(set(round(c['perf'],4) for c in out.values))
    def grade(p):
        if p>=round(ceil['perf'],4): return 'P'
        return 'C' if p==perfs[0] else 'M'
    rows=[dict(tier=k,grade=grade(round(v['perf'],4)),config=v['name'],performance=round(v['perf'],4),cost_index=v['cost'],custom_parts=v['custom'],max_import_reliance_pct=v['nir']) for k,v in out.items]
    rows.sort(key=lambda r:('CMP'.index(r['grade']),r['tier']))
    rows.append(dict(tier='ceiling (performance only)',grade='P',config=ceil['name'],performance=round(ceil['perf'],4)))
    return rows
T={}
# ---- vessel ----
S=V['R1_sections']['rows']
hulls={'V 30 deg':('V deadrise 30 deg',None,1,1),'walnut 2 faces':('walnut 2 faces',None,1,1),'walnut 4 faces':('walnut 4 faces',None,2,2),'W, crotch rise 0.75':('W lobes 20 deg, crotch rise 0.75','crotch',2,2)}
def slam(h):
    r=S[hulls[h][0]]
    if hulls[h][1]=='crotch': return max(r['wagner_cp_crotch_roof'],S['V deadrise 20 deg']['wagner_cp_keel'])
    return r['wagner_cp_keel']
gir={h:S[hulls[h][0]]['girth_per_root_area'] for h in hulls}
roll={r['config']:r['steady_roll_amplitude'] for r in V['R4_roll']['rows'] if r['forcing_ASSUMED']==0.2}
stabs={'damper with recapture':(1,1),'gyro only':(3,2),'stack: damper first, gyro above a rate gate':(4,3)}
mats={'carbon steel':(1,['iron and steel']),'aluminum':(2,['aluminum']),'glass-fiber composite':(2,[])}
cf=[]
bg=min(gir.values); bs=min(slam(h) for h in hulls); br=min(roll[s] for s in stabs)
for h,s,m in itertools.product(hulls,stabs,mats):
    perf=(bg/gir[h])*(bs/slam(h))**0.5*(br/roll[s])
    cf.append(dict(name=f'{h}; {s}; {m}',perf=perf,cost=hulls[h][2]+stabs[s][0]+mats[m][0],custom=hulls[h][3]+stabs[s][1],nir=max([NIR[x] for x in mats[m][1]] or [0])))
T['vessel-gyro']=dict(grid=len(cf),basis='performance = (best girth / girth) x sqrt(best slam Cp / slam Cp) x (best roll / roll at forcing 0.2); equal weighting ASSUMED; composite resin and glass: no USGS figure in the folder, counted as 0',tiers=tiers(cf))
# ---- trumpet ----
rows=TR['best']+[]
allrows={}
import math
for r in json.load(open(H+'/RUNS-TRUMPET.json'))['best']: pass
cf=[]
W=json.load(open(H+'/RUNS-TRUMPET-WALK.json')) if False else None
# use the walk maxima per (split, narrowing) saved in RUNS-TRUMPET-GRID.json
G=json.load(open(H+'/RUNS-TRUMPET-GRID.json'))
mats={'yellow brass':(1,['copper']),'printed polymer':(1,[])}
routes={'insert kit for an existing trumpet':(1,1),'new-build instrument':(3,2)}
for g in G:
    for m,ro in itertools.product(mats,routes):
        cf.append(dict(name=f"split at {g['split_at_m']} m; narrowing {g['narrowing']}; {m}; {ro}",perf=g['notes_with_octave_pair']/5,cost=mats[m][0]+routes[ro][0]+(1 if g['narrowing']<1 else 0),custom=routes[ro][1]+(1 if g['narrowing']<1 else 0),nir=max([NIR[x] for x in mats[m][1]] or [0])))
T['two-note-trumpet']=dict(grid=len(cf),basis='performance = share of the 5 checked notes where bell 1 is led by the played note and bell 2 by its octave (best short-branch length in the walk for that split point and narrowing); zinc has no USGS figure in the folder (brass counted at copper 57 %)',tiers=tiers(cf))
# ---- chaos ----
ex={r['beta']:r['alternating_exponent_per_period'] for r in CH['C3_stretching']['rows']}
mt={(tuple(r['band']),r['rms_forcing_ASSUMED']):r for r in CH['C4_multitone']['rows']}
bands=[(0.2,0.8),(0.2,2.0),(0.8,1.2)]
hv={'linear':sum(1.0 for b in bands)/3,'bistable':sum(mt[(b,0.6)]['ratio_bistable_over_linear'] for b in bands)/3,'switchable by latch':sum(max(1.0,mt[(b,0.6)]['ratio_bistable_over_linear']) for b in bands)/3}
chan={0.3:(1,1),0.6:(2,2),0.8:(2,2)}
mats={'aluminum':(1,['aluminum']),'copper':(2,['copper']),'carbon steel':(1,['iron and steel']),'polymer (printed)':(1,[])}
cf=[]
for b,h,m in itertools.product(chan,hv,mats):
    perf=(ex[b]/ex[0.8])*hv[h]
    cf.append(dict(name=f'alternation {b}; harvester {h}; {m}',perf=perf,cost=chan[b][0]+{'linear':1,'bistable':1,'switchable by latch':2}[h]+mats[m][0],custom=chan[b][1]+{'linear':1,'bistable':1,'switchable by latch':2}[h],nir=max([NIR[x] for x in mats[m][1]] or [0])))
T['chaos-uses']=dict(grid=len(cf),basis='performance = (stretching exponent / exponent at 0.8) x mean harvester power ratio over the three bands at forcing 0.6 (switchable = better of the two per band)',harvester_scores={k:round(v,4) for k,v in hv.items},tiers=tiers(cf))
json.dump(T,open(H+'/TIERS-B2.json','w'),indent=1)
for k,v in T.items:
    print('##',k,v['grid'])
    for r in v['tiers']: print(' ',r)
