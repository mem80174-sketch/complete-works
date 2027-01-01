"""-: one build-chain ladder, lowest -> highest, from the registered sims only (no new physics).
Market anchors (public, opened Dec 1 2026): FP8 dense PF and TF/W per size class."""
import json, importlib.util
J=lambda f: json.load(open(f))
IMP=J('SIM-IMPROVE-.json'); CRY=J('SIM-CRYSTAL-.json'); CI=J('SIM-CRYSTAL-IMPROVE-.json')
spec=importlib.util.spec_from_file_location('ci','sims_crystal_improve_.py'); ci=importlib.util.module_from_spec(spec); spec.loader.exec_module(ci)
MKT={'T1 edge':('NVIDIA Jetson AGX Thor  (130 W)',0.517,130),
     'T2 workstation':('NVIDIA RTX PRO 6000 Blackwell Workstation (600 W)',1.0076,600),
     'T3 datacentre':('NVIDIA B200 in GB200 (1,200 W)',5.0,1200),
     'T4 hyperscale':('NVIDIA Rubin (17.5 PF; ~1.8 kW reported)',17.5,1800)}
GPUV5=(0.156,0.258,0.293)   # registered GPU-v5 loop saving (the Nov 16)
r3=lambda xs:[round(float(x),2) for x in xs]
def verdict(size,pf,tfw):
    name,mpf,mw=MKT[size]; mt=mpf*1000/mw
    if all(abs(p-mpf)<1e-9 for p in pf): return 'EQUAL PF at 15.6-29.3 % less power (BEATS per watt)'
    if pf[0]>=mpf: v='BEATS (all cases)'
    elif pf[1]>=mpf: v='BEATS (mid and best)'
    elif pf[1]>=0.8*mpf: v='EQUAL / JUST UNDER (mid >=0.8x)'
    elif tfw and tfw[1]>=mt: v='UNDER in PF, BEATS per watt'
    else: v='UNDER'
    return v
rungs=[]
def add(size,rung,tier,cls,W,pf,tfw,src,note=''):
    rungs.append(dict(size=size,rung=rung,tier=tier,cls=cls,W=W,PF=r3(pf) if pf else None,TFW=r3(tfw) if tfw else None,
                      market=verdict(size,pf,tfw) if pf else 'no figure',src=src,note=note))
CLS={'C':'Commercial (lowest; export tier)','M':'Military tier label (US only); civilian hardware, robust variants sealed','P':'Private (US only)'}
for size in MKT:
    name,mpf,mw=MKT[size]; mt=mpf*1000/mw
    add(size,'0  GPU-v5 partial around today\'s part','step 0','Commercial',[round(mw*(1-s)) for s in GPUV5][1],[mpf]*3,[mt/(1-s) for s in GPUV5],'RESULTS- PK0 + public part',
        f'same {mpf} PF as {name} at {", ".join(str(round(mw*(1-s))) for s in GPUV5)} W (saves 15.6/25.8/29.3 %)')
    rows={x['tier']:x for x in IMP['rows'] if x['size']==size}
    cirows={x['tier']:x for x in CI['rows'] if x['size']==size}
    for t in 'CMP':
        x=rows[t]; add(size,f'1{t} own GPU block {t} ()',t,CLS[t],x['budget_W'],x['peak_before_PF'],x['eff_before_TFW'],'RESULTS-')
    for t in 'CMP':
        x=rows[t]; add(size,f'2{t} improved to the max {t} ()',t,CLS[t],x['budget_W'],x['peak_after_PF'],x['eff_after_TFW'],'IMPROVE-',
                       'FP6+catch-net FP8-accuracy-equiv PF '+'/'.join(str(v) for v in x['fp8_equiv_after_PF']))
    for t,lab in zip('CMP',('crystal-lite','crystal','crystal (hex-capsule)')):
        x=rows[t]; add(size,f'3{t} {lab} single unit {t} ()',t,CLS[t],x['budget_W'],x['peak_after_PF'],x['eff_after_TFW'],'CRYSTAL-',
                       'core unchanged; same-temperature headroom 1.03/1.17/1.36x; pump -10 to -30 %; coolant path -75 %')
    for t in 'CMP':
        y=cirows[t]; add(size,f'4{t} crystal improved {t} ()',t,CLS[t],y['W'],y['PF_after'],y['TFW_after'],'CRYSTAL-IMPROVE-')
    # gel burst on each crystal-improved rung (filled now from the registered solve; +10 % power, 4.6-46 s)
    for t in 'CMP':
        x=rows[t]; out=[]
        for i in (0,1,2):
            mac=x['peak_after_PF'][i]*1e15/(2*x['units_after'][i]*x['clock_after_GHz'][i]*1e9); mac=4096 if mac<6000 else 8192
            b=ci.solve(x['units_after'][i],x['clock_after_GHz'][i],x['eff_after_TFW'][i],1.1*x['budget_W'],1e9,1e9,CI['power']['backside_perfW_x'][i],i,mac=mac); out.append(b[1])
        add(size,f'4{t}+ gel-cube burst {t} (seconds)',t,CLS[t],round(1.1*x['budget_W']),out,None,'FILLED  from sims_crystal_improve solve','4.6-46 s per burst (gel buffer)')
    old=[h for h in CRY['P_hard_crystal'] if h['size']==size][0]['hard']
    add(size,'5P P run harder, old assumed caps (superseded)','P','Private (US only)',[h['power_W'] for h in old][1],[h['peak_fp8_PF'] for h in old],[h['TF_per_W'] for h in old],'IMPROVE/CRYSTAL','kept for the record; caps had no delivery design')
    ph=[p for p in CI['P_hard_new'] if p['size']==size][0]['res']
    add(size,'5P P run harder, designed delivery (sustained)','P','Private (US only)',ph[1]['W'],[p['PF'] for p in ph],[p['TFW'] for p in ph],'CRYSTAL-IMPROVE-')
    pb=[p for p in CI['P_hard_burst_peakA'] if p['size']==size][0]['res']
    add(size,'5P+ P run harder, burst (module peak current)','P','Private (US only)',pb[1]['W'],[p['PF'] for p in pb],[p['TFW'] for p in pb],'CRYSTAL-IMPROVE-')
for p in CI['package']:
    held='wafer' in p['option']
    add('T4 hyperscale',f"6P crystal at {p['option']}",'P','Private (US only)'+(' - HELD for counsel' if held else ''),p['res'][1]['W'],[x['PF'] for x in p['res']],[x['TFW'] for x in p['res']],'CRYSTAL-IMPROVE-')
add('T4 hyperscale','6P CoPoS panel crystal','P','Private (US only)',None,None,None,'needs_sim','no public size/yield anchor: cannot fill')
add('T4 hyperscale','6P superunit of N crystals (RACKLINK/H-tree)','P','Private (US only)',None,None,None,'needs_sim','N x one crystal minus link losses; link-loss figure not modelled: cannot fill')
OPTIONS=[ # lever, on/off, gain (registered), default C/M/P
 ('Package: board SUPERUNIT / 2.5D / hybrid 3.5D / 4-layer stack / capsule tube / wafer-scale','select','saved 9-18 / 15.6-29.3 / 18.1-37.0 / 18.1-38.1 / same as stack / 17.4-35.6 %','C 2.5D, M hybrid, P stack'),
 ('Number packing FP6 + catch-net','on/off','1.13-1.15x FP8-accuracy throughput','M,P on; C option'),
 ('Wide-and-slow reinvest','on/off','1.146 / 1.214 / 1.284x perf/W (+15-32 % silicon)','all on'),
 ('HoldGate hold (electrical)','on/off','0.4 / 1.6 / 3.4 % power','all on'),
 ('CrSb altermagnet idle-hold + recorder','on/off','avg power 0.25 / 3.6 / 14.25 %; field robustness 10 / 167 / 2,000x','M,P on; C option'),
 ('Spare cores + aging counters (PICK265)','on/off','0 / 1.4 / 4.2 % power','all on'),
 ('Cold coolant (freezer-enhanced)','on/off','2.5 / 5 / 7.5 % power','M,P'),
 ('Backside power on die','on/off (node)','perf/W x1.031 / 1.047 / 1.063','M,P where node allows'),
 ('Power feed: lateral / 4-side pads / base converters / base+pads+H-tree','select','PDN loss 21.3 / 10.7 / 2.1 / 1.4 % at 1.8 kW','C 4-side, M base, P base+pads+H-tree'),
 ('Input voltage 12 V / 48 V / 800 V facility','select','48 V: 37.5 A into a 1.8 kW unit; 800 V: 2.25 A','48 V default'),
 ('HBM cooling: none / hybrid bond / tunnel layer + hollow core','select','HBM 95-145 C (4x refresh) / 49-63 C / ~32 C (1x refresh)','C hybrid bond, M,P tunnel'),
 ('Spare units 0 / 1 / 2 of 19','select','yield 0.76-0.98 / 0.966-0.9997 / 0.997-1.0 (+0 / 5.3 / 10.5 % silicon)','C 0-1, M 1, P 1-2'),
 ('Body: square / rectangular / hex / capsule / hex-capsule; solid / hollow 5-15 %','select','hex reach -12 %; hollow 5 % core: coolant distance -57 %','C rect/hex, M hex, P hex-capsule hollow'),
 ('Surfaces: flat / wavy / louvered / offset-strip / pins; dimples / pimples / both / grooves / rifling','select','same-temp headroom 1.03 / 1.17 / 1.36x','C wavy+dimple, M louvered+dimple, P both'),
 ('Ducts: round tube / square / slot tunnel / deep channel','select','Nu/(fRe)^1/3 slot 1.80 best','M,P slot tunnels'),
 ('Coolant layout: straight / tree / web / H-tree manifold','select','path 1.0 / 0.5 / 0.6 / 0.25','M,P H-tree'),
 ('Non-stick feeds','on/off','pump power -10 to -30 %','M,P'),
 ('Gel water cube buffer','on/off','4.6-46 s of +10 % burst','all (size by tier)'),
 ('Prism modes: none / prism out / reverse prism in / both; LED / laser comb','select','tuning heat -8 to -11 % of link; IDs 2-64 (LED) / 8-256 (comb)','C reverse at I/O, M both at edge, P both + long hops'),
 ('PIN diode catch points + monitor PINs','on/off','heater-free colour lock (no figure)','M,P'),
 ('Rack pads (K1) + wrap (K2)','select','damping: needs bench','all'),
 ('Syldrun HSYLCTL1','on','utilization only (no invented %)','all'),
 ('Light inside the stack','research only','5.4-12.7x worse per bit than bonds','off'),
 ('W2 light path removing store-and-feed (K4)','on','context; no figure','all'),
 ('W7 diodes on any necessary wire','on','no figure (needs_bench)','all'),
]
json.dump(dict(market=MKT,rungs=rungs,options=OPTIONS),open('LADDER-.json','w'),indent=1)
if __name__=='__main__':
    print(len(rungs))
    from collections import Counter; print(Counter(r['market'] for r in rungs))
