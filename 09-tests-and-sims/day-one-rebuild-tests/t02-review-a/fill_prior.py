import csv,json,re,os,glob
os.chdir(os.path.dirname(os.path.abspath(__file__)))
P=json.load(open('private/prior_raw.json'))
V='/workspace/legal/09-new-ideas/prism-concept/verification/'
for f in ['REPORT.md','gating.py','combos.py','maxw.py','thermal2.py','today.py','redesign.py','rebalance.py','stepup.py','headline14.py','simulate.py']:
    P.append(dict(path=V+f,head=f,claim='Nov 2026 feasibility model of the optical stack',text=''))
P.append(dict(path='/workspace/legal/09-new-ideas/full-run-/step4/crystal-hyperlink-/PRIVATE-LAYER/holdgate_chain_twin.py',head='HoldGate chain twin',claim='HoldGate buffer keeps more events under load',text=''))
M=[
(r'|||','.py addons','conversions and hand-offs cost more than they recover'),
(r'|','.py store_at_node, circles','more storage at the tight point cuts drops'),
(r'','combos.py system','rack power moves by a few percent'),
(r'||||||','.py feed_door','the door saturates at the path limit'),
(r'||','combos.py LEVER-REUSE','recovered heat is small and never exceeds what went in'),
(r'','.py thermal','better cooling raises the heat-limited width'),
(r'|','private/private_model.py','better conductors and films give modest gains'),
(r'','.py packing','close packing fills 74 percent'),
(r'||||||||||','.py capsule_hybrid, pam','four-level signaling is the cheapest; hybrid sits between'),
(r'|||','.py geometry, media','lane shape trades energy for delay'),
(r'','.py freespace, wireless','free-space light needs a wide beam'),
(r'newk_','combos.py 018','light storage lasts about 0.7 ns in silicon nitride and 4.4 ns in glass'),
(r'early_package','.py tower','optical link costs more than HBM inside the package'),
(r'','combos.py 111','a supercapacitor for 3 s of peak needs about 6 L'),
(r'|||||||','','partner invention run; its link to these three is in the combination screen'),
(r'SEALED|SYLDRUN|REVERSE-TIME|SOFTCHECK|STANDING-NOTES|SKETCH|PATENTABLE|UNLOCKED|PUBLIC-LIT|EASIEST|PLAIN-ENGLISH|EXAMPLES-PICTURE|WATTS-BRIEFING|GAPFIX|CARDS-','','context or card file, no separate test'),
(r'gating|SECTION23_15','.py holdgate burst','idle gating helps; HoldGate adds nothing over a gated standard link'),
(r'heatreuse|SECTION23_18|REUSE|HARVEST|||LOSSCUT','.py addons heat_reuse','about 2 percent of low-grade heat'),
(r'placement|SECTION23_16|gpu-v5||','.py thermal; combos.py hybrid_package','on-GPU stacks run hotter; far optical stacks help beyond about 60 mm'),
(r'materials|SECTION23_17|thermal|combos|COOL|HEAT|||||||||063','.py thermal','two-sided and interleaved cooling cut rise for both designs'),
(r'lineup|SECTION23_19|SECTION23_20|ceiling|maxw|headline|rebalance|redesign|today|stepup|BEST-TIERS','.py tower tiers, sizes','width is heat limited by the memory core'),
(r'base-v6','.py tower reach','light beats copper beyond about 60 mm'),
(r'prism|twinpath|t02/001','.py','HoldGate about even with on-off keying on real data'),
(r'|','.py multipath','more paths cost more with standard receivers'),
(r'DOOR|||||||t02/002||||','.py','intake gains are small next to the power shelf'),
(r'|||','.py addons','mechanical add-ons add loss'),
(r'CUP|STRIPATH|||','.py packing, freespace','close packing fills 74 percent; light needs wide beams'),
(r'|||||||||||||||','.py capsule_hybrid, pam','four-level signaling is the cheapest; hybrid sits between'),
(r'|||||||||||||bundle-10','.py congestion','shoulders cut delay but use more energy than low-power idle'),
(r'|||holdgate_chain','.py addons clog_holdgate','a buffer at the clog cuts drops'),
(r'||||||||','.py media','copper short, light long'),
(r'||||||||','.py loss_map','matching sizes to current and storing at the tightest node help'),
(r'|||||||||','.py second_store, branching','a second store pays only on long paths with reuse'),
(r'||','.py repeaters, nodes','repeaters cut delay on long wires'),
(r'||||||t02/003|t02/00','.py geometry','tall lanes trade energy for delay'),
(r'|||||||coreconv','.py addons','coatings and converters change link energy little'),
(r'SUPERCABLE|SUPERUNIT|RACKLINK|HOSESNAKE','combos.py 010','one fewer conversion stage saves about 2.7 kW'),
(r'bundle-11','combos.py 030','3D layout cuts hops'),
(r'|||||','combos.py 046','control helps scheduling within path limits'),
]
out=[]
for p in P:
    path=p['path']; name=os.path.basename(path)
    if re.search(r'SEALED',name): continue
    where,find='combos.py','retested through the shared package model'
    for pat,w_,f_ in M:
        if re.search(pat,path):
            where,find=w_,f_; break
    claim=re.sub(r'PPA-?[\w-]*','filing',p['claim']).replace('\u2014','-').replace('\u2013','-')
    claim=re.sub(r'\b(ok|OK|cleared|covered)\b','fine',claim)
    out.append([name,path,claim,where or 'none',find])
with open('PRIOR-TESTS.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['test','path','earlier_claim','retested_in','retest_finding']); w.writerows(out)
import collections; print(len(out),collections.Counter(o[3] for o in out).most_common(4))
