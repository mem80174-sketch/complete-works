import csv, os, json, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
B='/workspace/legal/day-one-rebuild-2026-12-29'
W=[json.loads(l) for l in open(B+'/WORDS-COMPLETE.jsonl')]
rows=list(csv.DictReader(open(B+'/MESSAGE-MAP.csv')))
sib=re.compile(r'(^|; )(102|103|104|106|107) ')
kw=re.compile(r'rocket|solar arm|compound eye|convex|concave|thruster|recharg|lens|diode|pump|diamond', re.I)
extra={8156, 8136, 8139}
def W_(f,h,rs):
    with open(f,'w',newline='') as fh:
        w=csv.writer(fh); w.writerow(h); w.writerows(rs)
RULES=[
 (r'electric more powerful','independent electric and other feed, solar arms, diamond compound-eye lenses, diodes','run.py versions, share, cluster, combined; solar.py'),
 (r'recharg|power-pack|solar','rechargeable power in space','solar.py; run.py multiburn, combined; combos.py 100'),
 (r'lens|diode|diamond|prism|convex|concave','lenses, diodes and diamond optics','solar.py lenslets and diode readings'),
 (r'pump|feed|flow','pumping and flow','model.py electric feed; run.py cofeed, boost'),
 (r'batter|fuel|energy|power','battery, fuel and energy tech','combos.py 111, 116, 126; run.py cells'),
 (r'cluster|holes|nozzle|engine|shaft','engine and nozzle clusters','run.py cluster; combos.py 103, 106'),
 (r'pod|egg|jettison|jetison|drop|interlock|meteor','pods and detachable sections','combos.py 107, 108, 112'),
 (r'mat|ceramic|boron|shield|radiation|heat|cool','materials, heat and cooling','combos.py 122, 124, 013, 020; private/private_model.py'),
 (r'moon|mars|tanker|mission','mission plans','combos.py 110, 105'),
 (r'syldrun|security|ncc|scc','control and security','combos.py 046; private/private_model.py'),
 (r'hyperid|gem|gel','HyperIDs and gels','combos.py 014, 015, 016'),
 (r'all|everything|step ?4|combo|hybrid|tier','include everything and tiers','build_screen.py; combos.py search'),
]
out=[]
for i,r in enumerate(rows):
    t=W[i].get('text') or ''
    s=bool(sib.search(r['invention'])); k=bool(kw.search(t)); near=6440<=i<=6480 or 8085<=i<=8100 or 9440<=i<=9465
    if not (s or k or near or r['id'] in ('card@30673','','')): continue
    idea, where = 'process or status message', 'not a design statement'
    for p,a,b in RULES:
        if re.search(p,t,re.I): idea,where=a,b; break
    if r['id']=='': idea,where='tiers C, M and P','run.py C, M, P'
    if r['id']=='': idea,where='gimbal and reference engines','validate.py reference engines'
    if r['id']=='': idea,where='size and sweep the design','run.py scale; combos.py search'
    if r['id'] in ('card@30673','',''): idea,where='valve check before ignition','run.py diag'
    if near and not s and not k and idea!='valve check before ignition' and not re.search(r'rocket|engine|pod|batter|fuel',t,re.I):
        idea,where='surrounding session message on another topic','read for context, not part of the feed'
    out.append([r['id'],idea,where,'sibling' if s else ('keyword' if k else 'session'),r['time_pt']])
W_('WORDS-USED.csv',['id','idea','where_modeled_or_why_not','source','time_pt'],out)

L='/workspace/legal/'
prior=[
 ('Dec 11 hybrid rocket study',L+'trade-secrets-private/HYBRID-ROCKET-SOLAR-DIAMOND-RECHARGER-DEC11/sims/sim_hybrid_rocket_solar_diamond.py','dual feed cuts failures; diamond better as spreader','run.py versions, rel_sweep; solar.py','diverse feeds help; silica lens on diamond spreader is lightest'),
 ('Dec 17 sealed hybrids',L+'trade-secrets-private/STEP4-SEALED-HYBRIDS-2026-12-17/run_sealed_hybrids.py','typed recapture efficiency 0.68 to 0.88','combos.py 111, LEVER-REUSE','waste heat recovery adds under 1 m/s'),
 ('Dec 20 unfiled Step 4',L+'unfiled-sealed-nonsecret-2026-12-20/step4/run_unfiled_nonsecret_step4.py','typed added mass and efficiencies','run.py versions, combined','mass computed from pump power'),
 ('Dec 20 Sunday all-items Step 4',L+'step4-all-sunday-0928/private/STEP4-FULL-DAY1-FUNCTIONAL-HYBRIDS-AND-AUDIT--PRIVATE.md','valve precheck and feed pairings','run.py diag','diagnostics raise reliability slightly'),
 ('Dec 11 diodes and diamond cones',L+'09-new-ideas/063-DIODES-DIAMOND-CONES-HEAT-REUSE-DEC11/sims/sim_063_diodes_diamond_heat.py','optical diodes and heat reuse','solar.py; combos.py LEVER-REUSE','infrared rejection adds a little'),
 ('Dec 20 HelioMesh Step 4',L+'09-new-ideas/heliomesh-step4-2026-12-20/RESULTS-HELIOMESH-STEP4-2026-12-20.md','space power collection','combos.py 100','beamed power recharges faster'),
 ('Dec 29 fair retest',L+'fair-retest-2026-12-29/ALL-RESULTS.md','competitive in a niche against a single feed','run.py versions','against a twin-engine baseline the gap is smaller than first pass'),
 ('Dec 29 audit',L+'every-invention-audit-2026-12-29/AUDIT.md','later figures were typed','run.py','recomputed'),
 ('First pass',B+'/tests/t03/102-hybrid-rocket-feed/test_feed.py','most versions lose','run.py','about even on a small orbital tug'),
]
for f in ['dossiers/103-my-engine-58-395-398.md','dossiers/104-ground-versions-of-the-rocket-engine.md','dossiers/106-rocket-nozzle-and-reentry-skirt.md','dossiers/107-spacecraft-pods.md']:
    line=[l for l in open(B+'/'+f) if 'Earlier models' in l][0]
    for p in re.findall(r'/workspace/\S+?\.(?:py|cpp|md)', line):
        if any(p==x[1] for x in prior): continue
        n=f.split('/')[1][:3]
        prior.append(('Sibling test '+os.path.basename(p), p, 'engine, nozzle or pod behavior', 'combos.py '+n, 'retested only where it meets the feed'))
W_('PRIOR-TESTS.csv',['test','path','earlier_claim','retested_in','retest_finding'],prior)
C=json.load(open('raw/combos.json')); R=json.load(open('raw/results.json')); S=json.load(open('raw/solar.json'))
c=C['combos']
def pk(nm): return max(r['W_kg'] for r in S['cal'] if r['name']==nm)
best=[
 ('Dec 11 study','silica lenslets on a diamond spreader','20x, 2 mm pitch','%d W/kg against 225 flat'%pk('silica Fresnel on diamond spreader')),
 ('Dec 11 study','infrared rejection diode stack','20x','%d W/kg'%pk('coated diamond lenslets with infrared rejection')),
 ('Dec 17 sealed hybrids','pulse store and recapture loop','capacitor plus waste heat','%.0f m/s'%c['111']['dv_P45B']),
 ('Dec 20 Sunday','valve precheck','80 percent catch','%.4f reliability'%R['diag']['0.8']),
 ('Bundle 11 Step 4','battery and capacitor hybrid','power cell plus capacitor','%.0f m/s'%c['111']['dv_P45B']),
 ('Bundle 11 Step 4','fuel cell for cruise, battery for climb','fuel cell','needs %.0f W/kg'%c['126']['fc_breakeven_wkg']),
 ('Bundle 11 Step 4','aluminum-air','aluminum-air store','%.0f m/s'%R['cells']['AlAir']['two']),
 ('Bundle 11','hull nozzle','expansion 300','%.0f m/s against %.0f'%(c['106']['two'],c['106']['gg2'])),
 ('First pass','jettison spent battery','half midway','+%.0f m/s'%c['107']['gain']),
 ('First pass','fuel cell instead of battery','2 kW/kg','%.0f m/s'%c['126']['fc_2000']),
 ('First pass','beamed power recharge','20 kW','%.1f h'%c['100']['recharge_h_20kW']),
 ('This run','two separate drives, three burns, hull nozzle','55 percent electric, 40 bar','%.0f m/s against %.0f'%(C['best'][0]['dv'],C['base300']['dv'])),
]
W_('BEST-COMBOS.csv',['source','combo','settings','retest_result'],best)
kn=[]
M_={'B11R_HULL_NOZZLE':'combos.py 106','B11R_QUICK_DROP_PODS':'combos.py 107','B11P3_ORBITAL_DROP_POD':'combos.py 108','B11R_PUSH_TWIST_INTERLOCK':'combos.py 112',
 'B11_CERAMIC_THERMAL_FRAME':'combos.py 122','HSURGECAP25':'combos.py 111','HALAIRSW25':'run.py cells AlAir','HALSCL25':'combos.py 116','H312CASC25':'combos.py 116',
 'HHEXFORM25':'combos.py 120','HRADSTACK26':'combos.py 124','P7_SYL_CONTROL_LAYER':'combos.py 046','B10_OVF_LANE':'combos.py 028','B10_TIER1_CU_GEM_LOCAL':'combos.py 016',
 'P6_GEM_SILICON_HYBRID':'combos.py 016','HSLAGBASALT26':'combos.py 122','HSILICAMESH26':'combos.py 122','P5_DP_FAULT_BYPASS':'run.py M'}
for r in csv.DictReader(open(B+'/tests/t05b/116-super-battery/LATER-KNOBS-USED.csv')):
    k=r['knob']
    if k in M_: kn.append([k,'modeled',M_[k]])
    elif k.startswith('HOIL') or k.startswith('HW2M') or k.startswith('HCC'): kn.append([k,'out','refinery, waste or civil process knob'])
    else: kn.append([k,'owed','could bear on the controller, materials or structure'])
W_('LATER-KNOBS-USED.csv',['knob','status','where_or_why'],kn)
print(len(out),len(prior),len(kn))
