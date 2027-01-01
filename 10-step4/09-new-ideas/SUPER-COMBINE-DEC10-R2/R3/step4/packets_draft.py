import json,os,re
os.umask(0o077)
RUN='/workspace/legal/09-new-ideas/SUPER-COMBINE-DEC10-R2/R3/'
C=json.load(open(RUN+'step4/COMBINE.json')); S=json.load(open(RUN+'sims/SIMS.json'))
def sv(k): s=S[k]; return f"{s['worst']} / {s['mid']} / {s['best']} {s['unit']} ({s['label']})"
def W(p,t):
    t=t.replace('\u2014','-').replace('\u2013','-'); os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'w').write(t); os.chmod(p,0o600)
PL=list(C['placements'])
simmap={'CH1-MIX':'CH1-MIX','CH1-TREE':'CH1-TREE','CH1-TARGET':'CH1-TARGET','CH2-MIX':'CH2-MIX','CH2-HOLDHEAT':'CH2-HOLDHEAT','CH3-CATCH':'CH3-CATCH','CH3-SURGE':'CH3-SURGE','CH4-LEN':'CH4-LEN','CH5-DOSE':'CH5-DOSE','BA-DT':'BA-DT','X6-EAR-PIPE':'X6-EAR-PIPE','X7-STORE-PEAK':'X7-STORE-PEAK','DCX5-SENSOR':'DCX5-SENSOR','HSYLCTL1-LEARN':'HSYLCTL1-LEARN'}
def clean(t):
    t=re.sub(r'\b(?:JX-PPA-0?(\d{2,3})|\((?:JX-PPA-)?0?(\d{3})\))',lambda m:'docket JX-PPA-0'+(m.group(1) or m.group(2)),t)
    return t.replace('HELD','held')
groups={'1':'Alternating-turn and tree-vein coolant channels and mats','2':'Alternating mixing in waste-to-fuel vessels with aimed heating or cooling of held portions','3':'Snap-between-two-positions catchers on leftover vibration','4':'Channels, coils and antennas laid along chaotic curves','5':'Alternating pipe-flow sections for treatment dosing and wall scrubbing'}
num=11400; NUMS=[]
D=['# PROVISIONAL APPLICATION FOR PATENT - DRAFT (R3 rebuild, not for filing as is)','','## TITLE','Chaotic-flow and chaotic-path placements for cooling, mixing, vibration catching, signal paths and pipe treatment','','. Proposed docket JX-PPA-053 (was JX-PPA-B2C). Draft built Dec 10, 2026 (PT) from the picks (all 28 placements yes; CH4-P24 placed on the mechanism already filed in PPA-16 and PN-8A). Placeholder claim directions only; no final claim text.','',
'## 1. CROSS-REFERENCE','The hosts named below are used as described in the filed applications and pending dockets; this application adds only the chaotic-path placements and their making by public methods. Reference numerals in this application are 11400-11499 (proposed map; the current packet uses 400-499).','',
'## 2. FIELD','Thermal management, mixing, vibration energy catching, signal paths and pipe treatment in which a flow or a path alternates or bends along a chaotic curve so that material, heat or signal spreads quickly and evenly or lands at chosen spots.','',
'## 3. BACKGROUND','Alternating (blinking) flows and twisted pipes are known to stretch and fold a fluid so that mixing grows quickly, while one-way laminar flow mixes slowly. Branching trees sized by Murray\'s law are known to lower path resistance. Bistable (snap-through) harvesters are known to gather energy from broadband vibration. Meander antennas and coils are known. These public results are cited only; the application covers their placement inside systems and the combinations below.','',
'## 4. SUMMARY','Each placement below puts a chaotic or alternating path inside one of systems, made by a public method (stamping, molding, 3D printing, etching, winding, bought parts). Each has a version that works today with existing equipment and a version using the self-propelled work units of 64/209,179, and a build chain from one to the other.','',
'## 5. DETAILED DESCRIPTION','']
for g in '12345':
    D+=[f'### 5.{g} {groups[g]}','']
    for p in [x for x in PL if x['pick']==g]:
        n=num; num+=1; NUMS.append((n,p['id']))
        sims=[x.strip for x in p['sims'].split(',')]
        figs='; '.join(f"{k}: {sv(k)}" for k in sims if k in S)
        D+=[f"**{p['id']} ({n}).** Host: {clean(p['host'])}. Placement: {p['what']}. Made by: {p['method']} (public methods only{'; any part that needs making method is left out' if 'b' in p['sort'] else ''}).",
            f"- Today version: the host built with ordinary parts, the {p['what'].split(';')[0].split(' (')[0]} made by {p['method'].split('(')[0].strip}.",
            f"- Version with the work units: the work units of 64/209,179 place, inspect or service the part.",
            f"- Build chain: stage 1 plain one-way path; stage 2 alternating or curved path made by the public method; stage 3 tuned path set by the control layer from sensor readings.",
            f"- First-order figures (pointers, not proof): {figs if figs else 'none run; needs_measurement'}.",'']
D+=['### 5.6 Control layer','A control layer reads sensors at the hot, slow or noisy spots and sets the alternation strength, the held portion, or the catcher threshold. Learning-pass utilization '+sv('HSYLCTL1-LEARN')+'. No throughput figure is claimed.','',
'### 5.7 Recapture','Surges and leftovers go to the reuse loop or are held; every returned share is below its source (no over-unity).','',
'### 5.8 Reference numerals','']+[f'- {n} {i}' for n,i in NUMS]
D+=['','## 6. PLACEHOLDER CLAIM DIRECTIONS (not claim text)','- One independent direction per pick family (5): the host plus the alternating or chaotic path, made by a public method.','- Dependents: tree-vein branching; aimed heating or cooling of a held portion; plain trapping of gases or particles; bistable catcher with surge counter-pulse to the reuse loop; meander slow lane beside a straight fast lane; insert sections that clean while the liner builds; today version; work-unit version; build chain; control layer.','- Final claims wait for the R3 results review, all at once, before filing.','',
'## 7. ABSTRACT (draft)','Alternating and chaotic flow and path placements in cooling channels and mats, waste-to-fuel mixers, vibration catchers, signal and coil paths and pipe inserts, each made by public methods, with a version for existing equipment, a version serviced by self-propelled work units, and a staged build chain.']
W(RUN+'packets-draft/053-chaos-uses/053-chaos-spec-DRAFT-R3.md','\n'.join(D)+'\n')
E=['# PROVISIONAL APPLICATION FOR PATENT - DRAFT (R3, candidate 057, not for filing as is)','','## TITLE','Networks of switchable vibration catchers and sensors powered by leftover ground vibration for earth sensing','','. Proposed docket JX-PPA-057, numerals 12200-12299 (proposed). Placeholder claim directions only.','',
'## 1. CROSS-REFERENCE','Uses the earth-sheltered data center of docket JX-PPA-050 (cancelers first; the leftover vibration powers sensors and backs up generator starts) and the self-propelled work units of 64/209,179 as described there.','',
'## 2. FIELD','Geophysical and environmental sensing networks: ground motion, sea-surface and pressure signs ahead of tsunamis, magnetic field, slow plate and deep movement, and signals carried through connected root and tree networks; also test rigs for physics measurements.','',
'## 3. BACKGROUND','Seismometer networks, tide and pressure gauges, magnetometers and bistable vibration harvesters are public and cited only.','',
'## 4. SUMMARY','Nodes (12200) each hold a snap-between-two-positions catcher (12210) on leftover vibration, a small store (12220), a damped sensor set (12230) and a link (12240). Inner nodes sit in buried halls and wells; outer nodes sit at the surface, on the sea floor and on trees. The network locates and times events and keeps running when grid power fails.','',
'## 5. DETAILED DESCRIPTION',
'- Power: duty supported versus a linear catcher '+sv('EDN-POWER')+'.',
'- Signal: noise amplitude left after damping '+sv('EDN-DAMP')+'.',
'- Location: relative scatter '+sv('EDN-LOC')+'.',
'- Surge handling: a counter-pulse sends a surge to the reuse loop or holds it, share '+sv('CH3-SURGE')+'.',
'- Today version: bought seismometers, gauges, magnetometers and piezo or magnet catchers on existing wells, piers and buildings.',
'- Version with the units: work units of 64/209,179 place and service nodes; buried-hall hosts of docket JX-PPA-050.',
'- Build chain: stage 1 single nodes on mains power; stage 2 nodes on leftover vibration with stores; stage 3 inner and outer network with control-layer timing.',
'- Physics test use: the same nodes used as low-noise test stations.','',
'## 6. PLACEHOLDER CLAIM DIRECTIONS (not claim text)','- Independent direction: a network of nodes powered by leftover ground vibration through bistable catchers, reporting earth signals.','- Dependents: inner and outer nodes; tsunami signs; magnetic field; tree-network signals; surge counter-pulse; today version; work-unit version; build chain.','',
'## 7. ABSTRACT (draft)','A network of earth-sensing nodes powered by leftover ground vibration through switchable catchers, with damped sensors, small stores and links, placed inside and outside buried halls, at sea and on trees.']
W(RUN+'packets-draft/057-earth-detectors/057-earth-detector-spec-DRAFT-R3.md','\n'.join(E)+'\n')
print(len(NUMS),num)
