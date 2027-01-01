#!/usr/bin/env python3
# Six standing tiers for batch 2 (same rule as ../released-four-dec10/tiers_dec10_four.py), presented Commercial, Military, Private.
import json, os, itertools, math
H=os.path.dirname(os.path.abspath(__file__))
R=json.load(open(H+'/RUNS-B2-RESULTS.json'))
NIR=json.load(open(H+'/../released-four-dec10/RUNS-RESULTS.json'))['NIR_pct_2025e']
def tiers(configs):
    out={}
    for sup in [False,True]:
        def sc(c): return (1+c['nir']/100) if sup else 1.0
        live=[c for c in configs if c['perf']>0]
        t1=max(live,key=lambda c:c['perf']/(c['cost']*sc(c)))
        t2=min(live,key=lambda c:(c['cost']*sc(c),c['custom'],-c['perf']))
        t3=max(live,key=lambda c:c['perf']/(c['cost']*c['custom']*sc(c)))
        k=' U.S. supply' if sup else ''
        out['cheapest-best'+k]=t1; out['cheapest-fastest'+k]=t2; out['cheapest-fastest-best'+k]=t3
    out['ceiling (performance only)']=max(configs,key=lambda c:c['perf'])
    return {k:dict(config=v['name'],grade=v['grade'],performance=round(v['perf'],4),cost_index=v['cost'],custom_parts=v['custom'],max_import_reliance_pct=v['nir']) for k,v in out.items()}
T={}
# ---- data center family: share of fill from own dig (DC6 rows), hall 12 m, cover 2 m, shaft 40 m, shrink 0.95 ----
dc6=R['DC']['DC6_share_of_fill_from_own_dig (DERIVED; sizes ASSUMED)']['sample']
cf=[]
for (bn,b),(rn,rv),(cn,(core,cc,cx,cm)),(sn,(scst,sm)) in itertools.product(
    {'half buried':0.5,'fully buried under a raised mound':1.0}.items(), {'raise 3 m':3,'raise 6 m':6}.items(),
    {'no core':(0.0,0,0,[]),'water or sand filled tube cores':(0.3,1,1,[]),'inflated form cores':(0.3,1,1,[])}.items(),
    {'cast concrete hex modules':(2,[]),'steel frame hex modules':(2,['iron and steel'])}.items()):
    key=f'hall 12 m, buried {b}, cover 2 m, raise {rv} m, shaft 40 m, shrink 0.95, core {core}'
    perf=dc6[key]
    grade='Commercial' if core==0 else 'Private'
    cf.append(dict(name=f'{bn}; {rn}; {cn}; {sn}',perf=perf,cost=1+(1 if b==1.0 else 0)+cc+scst,custom=1+cx,nir=max([NIR[u] for u in sm] or [0]),grade=grade))
T['data-center family: share of fill supplied by own dig']=dict(grid=len(cf),basis='DC6 rows (DERIVED; sizes ASSUMED); cost and custom are ASSUMED index weights; cement has no figure in the table used and is counted as U.S.-made (0)',tiers=tiers(cf))
# water capture, 100 MW, desert, exhaust 35 C: dew-point limit x sink limit
d4=R['DC']['DC4_capture_fraction_limit_by_dew_point (DERIVED; temperatures ASSUMED)']
evap_heat_MW=100.0
cf=[]
for (sn,(Ts,sink_MW,c,x,g)) in {'cover soil only, 1.1 km2 at 15 W/m2':(20,1.1e6*15/1e6,1,1,'Commercial'),
                               'cover soil plus water store in deep holes warmed 10 K per day, 20,825 m3/day':(20,1.1e6*15/1e6+10.049,2,2,'Military'),
                               'cover soil plus water store plus night air coil':(15,1.1e6*15/1e6+10.049+10.0,3,3,'Private')}.items():
    dew=d4[f'desert (40 C, RH 10 %) | exhaust 35 C | sink {Ts} C']
    perf=min(dew, sink_MW/evap_heat_MW)
    cf.append(dict(name=sn,perf=perf,cost=c,custom=x,nir=13 if c>1 else 0,grade=g))
T['data-center family: share of evaporated water captured (desert, 100 MW)']=dict(grid=len(cf),basis='min(dew-point limit DC4, sink heat / evaporated heat); night air coil 10 MW ASSUMED; grades here mark the build stage',tiers=tiers(cf))
# ---- crystal array: orb catch x link length ----
cx4=R['CX']['CX4_orb_catch (DERIVED; Monte Carlo 200000 rays, truncated icosahedron shell)']
cx1=R['CX']['CX1_stacked_pair_link_length (DERIVED; unit height 1; traffic ASSUMED)']
cf=[]
for (an,(catch,ac,ax)),(st,(L,sx)),(cn,(cc,cxx,cm)) in itertools.product(
    {'flat rack board facing the light':(0.5,1,0),'hemisphere shell':(0.5,2,1),'hex faces of a truncated icosahedron shell':(cx4['hex_faces_only'],2,1),'full shell, all faces':(1.0,3,2)}.items(),
    {'same direction':(cx1['same direction']['weighted_link_length'],0),'reversed (mirror)':(cx1['reversed (mirror)']['weighted_link_length'],0)}.items(),
    {'mechanical latch':(1,0,['iron and steel']),'magnetized edge pads (NdFeB)':(1,1,['rare-earth compounds and metals']),'gel seat only':(1,0,[])}.items()):
    perf=catch*(cx1['reversed (mirror)']['weighted_link_length']/L)
    g='Commercial' if an.startswith('flat') else ('Military' if an.startswith('hemi') else 'Private')
    cf.append(dict(name=f'{an}; {st}; {cn}',perf=perf,cost=ac+cc,custom=1+ax+sx+cxx,nir=max([NIR[u] for u in cm] or [0]),grade=g))
T['crystal array: light caught x link length']=dict(grid=len(cf),basis='performance = share of orb light caught (CX4) x shortest weighted link length / link length (CX1); costs ASSUMED; silicon metal 50 % applies to every row and is left out of the max',tiers=tiers(cf))
# ---- hyperid / gel carrier ----
cf=[]
for (mn,(hold,mc,mx)),(pn,(pw,pc,px)),(un,(uc,ux,um)) in itertools.product(
    {'dielectric liquid, stirred':(0.5,1,0),'density-matched liquid':(0.8,2,1),'commodity gel above the hold stress (GEM)':(1.0,1,0),'gel with hardened skin (GEM)':(1.0,2,1)}.items(),
    {'light through the wall to cells on the modules':(0.9,2,1),'induction coils in the wall':(0.7,2,1)}.items(),
    {'silicon micro modules':(1,0,['silicon metal']),'sealed micro hex units (64/210,233)':(2,1,['silicon metal'])}.items()):
    cf.append(dict(name=f'{mn}; {pn}; {un}',perf=hold*pw,cost=mc+pc+uc,custom=1+mx+px+ux,nir=max(NIR[u] for u in um),grade='Commercial' if uc==1 and mc==1 else ('Military' if mx==0 else 'Private')))
T['hyperid and gel carrier']=dict(grid=len(cf),basis='performance = hold share (ASSUMED 0.5 stirred, 0.8 matched, 1.0 gel above the HY3 stress) x power share (ASSUMED 0.9 light, 0.7 coils); costs ASSUMED',tiers=tiers(cf))
json.dump(T,open(H+'/TIERS-B2.json','w'),indent=1)
for k,v in T.items():
    print('##',k,v['grid'])
    for t,x in v['tiers'].items(): print(' ',t,'|',x['config'],'|',x['grade'],'|',x['performance'],x['cost_index'],x['custom_parts'],x['max_import_reliance_pct'])
