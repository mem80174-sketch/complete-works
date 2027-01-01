import csv, os, collections, re
os.umask(0o077)
R='/workspace/legal/day-one-rebuild-2026-12-29/'
H=os.path.dirname(os.path.abspath(__file__))
items={r['id']:r for r in csv.DictReader(open(R+'tests/all-things/ITEMS.csv'))}
links=[l for l in csv.DictReader(open(R+'tests/all-things/LINKS.csv')) if l['item']=='116']
src=collections.defaultdict(set)
for l in links: src[l['partner']].add(l['link_type'])
for k in ('046','059','103','102','104','111','011','014','015','016','126'): src[k].add('standing_lever')
MOD={
'006':('both','Control layer schedules SOFC preheat; combos.py 006'),
'010':('both','Super cable carries DC bus with fewer conversion stages; combos.py 010'),
'011':('battery->partner','Crystal unit as a computing load on the pack; combos.py compute'),
'013':('partner->battery','Fin block cools the warm Al-S pack; combos.py 013'),
'014':('battery->partner','HyperID all-in-one as a computing load; combos.py compute'),
'015':('battery->partner','Standalone HyperID as a computing load; combos.py compute'),
'016':('both','GEM as a power body; break-even Wh/kg in combos.py 016'),
'020':('partner->battery','Chaos cooling paths bounded by the same cooler mass; combos.py 013'),
'021':('both','Split cells recover SOFC exhaust heat; combos.py 021'),
'022':('partner->battery','Self-refilling lanes as coolant paths; combos.py 022'),
'023':('partner->battery','BA seed thermoelectric on SOFC exhaust; combos.py 023'),
'033':('partner->battery','Tapered root-vein busbar bounded by cable mass; more.py rootvein'),
'034':('battery->partner','Interconnect as a computing load; combos.py compute'),
'046':('partner->battery','Syldrun control layer schedules preheat; combos.py 006'),
'060':('battery->partner','Spider factory units powered by the pack; more.py spider'),
'061':('battery->partner','Spider carrier as an aircraft load; more.py aircraft'),
'062':('battery->partner','Space spider eclipse storage; more.py space_spider'),
'063':('battery->partner','Spider add-ons with new battery; more.py spider'),
'066':('both','Construction fleet duty and charging pickup; combos.py 066'),
'069':('partner->battery','Ice store charged by SOFC heat; more.py ice'),
'074':('partner->battery','Steam riser heat lifts Al-S warmth; more.py steam'),
'075':('partner->battery','Water-side ice stores charged by SOFC heat; more.py ice'),
'076':('both','Dataplex campus storage and host heat; more.py campus'),
'077':('partner->battery','SOFC heat regenerates salt cooling; combos.py 077'),
'078':('both','Waste hub biogas feeds SOFC and storage; combos.py 078'),
'083':('battery->partner','Tube track traction storage; more.py tube'),
'090':('battery->partner','Inner-gyro ship marine duty; combos.py 091'),
'091':('both','Sea-salt and seawater Al-air marine duty; combos.py 091'),
'092':('battery->partner','Submerged duty with carried oxygen; more.py submarine'),
'094':('battery->partner','Cargo hull mass saved per MWh; more.py cargo'),
'096':('partner->battery','Flood water power charging storage; more.py flood'),
'100':('partner->battery','HelioMesh solar recharging; more.py tanker'),
'102':('battery->partner','Electric pump feed and solar recharge; combos.py 102'),
'103':('both','Engine heat warms pod; liftoff boost; combos.py 103'),
'104':('both','Ground engine plus Al-S and burner warmth; combos.py 104'),
'105':('battery->partner','Catcher lift energy; more.py catcher'),
'106':('partner->battery','Nozzle skirt heat for pod warmup; more.py nozzle'),
'107':('both','Battery pod section; run.py v_pod'),
'108':('battery->partner','Power pod landed; combos.py 108'),
'110':('both','Lunar night and cryocooler; run.py v_pod, combos.py 110'),
'111':('partner->battery','Capacitor or Li-ion capacitor beside Al-S; combos.py 111'),
'112':('partner->battery','Interlocking layers as pack structure; combos.py 112'),
'113':('partner->battery','Coal refinery sulfuric acid for LFP feed; more.py coal_feed'),
'114':('partner->battery','Steel furnace iron for LFP feed; more.py steel_feed'),
'115':('both','Refinery chlorine, aluminum, sulfur and insulation; combos.py 115'),
'117':('both','Per-wheel regen and wheel-well DC charge; combos.py 117'),
'118':('both','200 MPGe car pack mass and DC dock; combos.py 118'),
'119':('partner->battery','Cushion and wall pack armor; combos.py 119'),
'120':('both','Hexformer backup storage and surge recapture; run.py v_hex'),
'121':('both','Oil refinery host heat, sulfur, graphite, vanadium; more.py oil_host, graphite, vrfb'),
'122':('partner->battery','Ceramic hot-bay surround; combos.py 123'),
'123':('partner->battery','Ceramic-hex hot-bay surround; combos.py 123'),
'124':('partner->battery','Shield water as thermal mass; more.py shield'),
'125':('partner->battery','New mats as hot-bay surround; combos.py 123'),
'126':('both','Fuel mixes, SOFC-GT, Li-S, router; combos.py 126'),
'136':('partner->battery','Farm greenhouse uses SOFC heat and CO2; combos.py farm'),
}
OWE={
'001':('battery->partner','HoldGate package could take a local buffer store'),
'002':('partner->battery','Cone intake could be a low-loss power intake'),
'004':('battery->partner','Rack-edge storage could host a rack buffer'),
'005':('partner->battery','Rack frame material regions could hold a pack'),
'007':('partner->battery','Sealed enclosures could house a pack'),
'009':('partner->battery','H-tree branching could lay out a busbar'),
'018':('partner->battery','LightGate heat handling could apply to the hot bay'),
'025':('partner->battery','Potted cores could protect pack electronics'),
'026':('partner->battery','AI vision could inspect cells'),
'042':('battery->partner','Levitation core needs power'),
'052':('partner->battery','Four-way sensing could monitor pack heat'),
'058':('partner->battery','Safety firmware could guard the pack'),
'064':('battery->partner','Space robots need storage'),
'065':('battery->partner','Grappler arms need power'),
'067':('partner->battery','Concrete forms could make storage vaults'),
'068':('battery->partner','Starhitch and Lifehaven need storage'),
'070':('partner->battery','Lightweight hull could carry packs'),
'071':('battery->partner','Wellspring needs power'),
'072':('partner->battery','Sunreach could recharge storage'),
'073':('battery->partner','Swiftforge needs power'),
'079':('partner->battery','Pipe protection could guard fuel lines'),
'080':('battery->partner','Detector network needs remote power'),
'081':('battery->partner','Hex capsule domes need storage'),
'082':('battery->partner','Crater-sea city needs storage'),
'085':('partner->battery','Water tunnel network could supply water or power'),
'086':('battery->partner','Civilian twins could use the fuel combo'),
'087':('partner->battery','Hazmat handling could cover molten salt and ammonia'),
'088':('battery->partner','Gyro stabilization needs power'),
'089':('partner->battery','Wave counter could recharge ship storage'),
'093':('battery->partner','Underwater barge tunnel needs power'),
'097':('battery->partner','Hurricane stoppers need power'),
'099':('battery->partner','Gravity movers need power'),
'101':('partner->battery','Sun Ring could recharge storage'),
'109':('partner->battery','Orbital water delivery could feed a regenerative fuel cell'),
'134':('partner->battery','Night-vision solar could recharge small packs'),
'141':('both','Ten small improvements catalog not screened item by item'),
'142':('both','Device add-on catalog not screened item by item'),
'143':('both','Building and vehicle add-on catalog not screened item by item'),
'144':('both','Short idea lists not screened item by item'),
'145':('both','Cross-cutting ideas not screened item by item'),
}
OUTR={
'003':'Internal signal lanes in a chip package carry no battery current',
'008':'Optical processor core design does not change cell chemistry or pack layout',
'012':'A memory stick is a tiny load already bounded by the computing-load case',
'017':'Crystal hyperlink is a data link with no energy-storage role',
'019':'Air-gap isolation is a security layout, not a storage function',
'024':'Shared memory pooling is a compute architecture choice',
'027':'Tensor engine arithmetic does not interact with the battery',
'028':'Overflow compute lanes are on-chip routing',
'029':'Collatz folding is a numeric format',
'030':'Conical X-hub is on-chip interconnect geometry',
'031':'Rounding underlanes are arithmetic hardware',
'032':'Negative-exponent scaling is a number format',
'035':'A 4 K quantum computer cannot share a 105 C molten-salt bay',
'036':'Trapped-ion vacuum hardware has no storage link',
'037':'Photonic quantum computing has no storage link',
'038':'Qubit devices have no storage link',
'039':'Game console power is a small consumer load',
'040':'Display power is a small consumer load',
'041':'Floating console is a user interface',
'043':'Probe timing is a measurement method',
'044':'Two-note trumpet is an acoustic device',
'045':'Prism-face spacer is an optical part',
'047':'Cuda replacement is software',
'048':'Hybrid GPU runtime is software',
'049':'Security hooks are software protection',
'050':'Crystal wrap and path-cut protect compute hardware',
'051':'Temp-cloud undo is software isolation',
'053':'Sealed backup containers are data security',
'054':'Vault bridge is physical access control',
'055':'Security hardware is unrelated to storage',
'056':'Learning security observer is software',
'057':'Keyed sensor admission is an access rule',
'084':'Noise-reshaping walls are acoustic',
'095':'Wall textures and vibration mounts are mechanical finishes',
'098':'See-through relay is an optical relay',
'128':'Interactive holo is a display',
'129':'Elder Freedom is a care service',
'130':'Robot medical scans are imaging',
'131':'Anatomy sensing is medical sensing',
'132':'Body armor is worn protection',
'133':'Home oxygen kits are a medical device',
'135':'Synthetic brain is a computing concept',
'185':'Interactive periodic table is a teaching tool',
'N1':'Movie app is software',
'N4':'Quantum chain link is a data link',
'N6':'Floating droplet toy has no storage role',
}
rows=[]; owed=[]
for k,it in sorted(items.items):
    if it['kind'] not in ('dossier','candidate') or k=='116': continue
    if it['private']=='yes' or it['weapon_excluded']!='no': continue
    s=', '.join(sorted(src.get(k,))) or 'screened'
    nm=re.sub(r'\s*\(#.*?\)','',it['name'])
    if k in MOD: rows.append((k,nm,'modeled',MOD[k][0],MOD[k][1],s))
    elif k in OWE:
        rows.append((k,nm,'owed',OWE[k][0],OWE[k][1],s)); owed.append(('Super-battery',nm,OWE[k][0],OWE[k][1],s))
    elif k in OUTR: rows.append((k,nm,'out','none',OUTR[k],s))
    else: raise SystemExit('missing '+k)
rows.append(('LEVER-REUSE','Recapture and reuse loops','modeled','partner->battery','Exhaust water, hydrogen cross-feed and heat store; combos.py reuse','standing_lever'))
rows.append(('LEVER-MATS','The materials','modeled','partner->battery','Ceramic and silica surrounds, limestone aerogel; combos.py 115, 123','standing_lever'))
with open(H+'/combination-screen.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['n','name','status','direction','reason','source']); w.writerows(rows)
with open(H+'/COMBOS-OWED.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['invention','partner','direction','why_relevant','source']); w.writerows(owed)
done=[]
for r in csv.DictReader(open(R+'tests/all-things/COMBOS-OWED.csv')):
    if r['partner']=='116' or r['invention']=='116':
        other=r['invention'] if r['partner']=='116' else r['partner']
        done.append((r['batch'],r['invention_name'],r['partner_name'],MOD[other][1]))
with open(H+'/COMBOS-DONE.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['earlier_batch','invention','partner','modeled_as']); w.writerows(done)
# later knobs
KM={'H312CASC25':'run.py v_P','HALAIRSW25':'run.py v_alair','HALSCL25':'run.py v_C','HW2MBATT24':'run.py v_waste','HW2MREF24':'combos.py 115',
'HNETMARG25':'combos.py 115','HLIMEMOL25':'combos.py 115 blend','HBASEBLEED25':'more.py base_bleed','HCUSHWALL25':'combos.py 119','HBASALTREB25':'combos.py 119',
'HDBLDONUT25':'combos.py 117','HWELLSUB25':'combos.py 117','HHEXLOCK25':'combos.py 117','HDCROD25':'run.py v_hex','HDUALWALL25':'more.py dualwall',
'HHEXFORM25':'run.py v_hex','HSURGECAP25':'more.py surge','HXMALL25':'combos.py latest','HCCPADFUN24':'combos.py 118','HCCTRUNK24':'more.py base_bleed',
'HCCPENTHS24':'combos.py 117 cable','HCCWHEEL24':'combos.py 118','HOILFLUE26':'more.py oil_host','HOILWHR26':'more.py oil_host','HOILSLOPE26':'more.py oil_host',
'HOILGRAPH26':'more.py graphite','HOILBYPR26':'more.py graphite','HOILVNI26':'more.py vrfb','HOILACID26':'combos.py oil','HSILICAMESH26':'combos.py 123',
'HSLAGBASALT26':'combos.py 123','HCOMPTRITIER26':'combos.py 123','B10_CER_HEX':'more.py cerhex','B11_CERAMIC_THERMAL_FRAME':'more.py cerhex',
'B10_TAPER_ROOT_VEIN':'more.py rootvein','HRADSTACK26':'more.py shield','HRADTHERM26':'combos.py 123','B11P3_ORBITAL_DROP_POD':'combos.py 108',
'B11R_QUICK_DROP_PODS':'run.py v_pod','B11R_POD_INTERIORS':'run.py v_pod','B11R_HEAT_SPREADER_OVERHANG':'more.py regen_cool','P7_SYL_CONTROL_LAYER':'combos.py 006',
'HF453BAS25':'more.py steel_feed'}
kn=[]
for r in csv.DictReader(open(H+'/later-knobs.csv')):
    k=r['knob']
    if k in KM: kn.append((k,'modeled',KM[k]))
    elif k.startswith(('B10_','B11_','P5_','P6_','P7_')): kn.append((k,'not modeled','Compute or security knob; its power draw is bounded by combos.py compute'))
    elif k.startswith('HOIL'): kn.append((k,'not modeled','Oil refinery process step; only heat and byproducts reach the battery'))
    elif k.startswith(('B11R','B11P3')): kn.append((k,'not modeled','Rocket or landing hardware with no storage link'))
    else: kn.append((k,'not modeled','Material or structure detail with no direct storage link'))
with open(H+'/116-super-battery/LATER-KNOBS-USED.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['knob','status','where_or_why']); w.writerows(kn)
print(collections.Counter(r[2] for r in rows), len(done), collections.Counter(k[1] for k in kn))
