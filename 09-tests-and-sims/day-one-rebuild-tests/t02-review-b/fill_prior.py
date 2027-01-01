import csv,json,re,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
P=json.load(open('private/prior_raw.json'))
M=[
(r'','.py data_full, compress','denser packing raises capacity; compression depends on the data'),
(r'||||||||','.py feed; combos.py 002','a second feeder removes the bottleneck; tapered feed saves a few watts'),
(r'|','.py gravity','a thermosyphon loop gives well under a watt'),
(r'||','.py hex, packing','removing aisles about doubles floor use; hexagons save wall length only'),
(r'','combos.py 007','wall feeds cut bus loss'),
(r'|||||||','.py conductors, hts_hall, semi','superconductors pay only on long high-current feeders'),
(r'','.py delivery, focal, interceptor','edge store shortens links; focal points save wiring but add a hop'),
(r'|','.py placement','middle placement is best for one store'),
(r'','.py heat, light, grabber','heat recovery is about 1 percent'),
(r'|','.py frame_volume, shortcut, dual','frame shortcuts help neighbor traffic; dual feed matches top and bottom shelves'),
(r'','.py feed cache, data_link','a cache beside the store cuts delay'),
(r'||','.py heat, heat_series','in-series recovery costs more leakage than it returns'),
(r'|||','.py encased, potting','immersion needs less area than air; potting adds resistance'),
(r'||||bundle-10','.py jam','recycling into a depot matches a larger buffer'),
(r'','.py heat_assist','hotter converters lose more'),
(r'|||coreconv','.py ionize, noise, radio','avalanche gain can cut laser power'),
(r'','.py optical, beam','an expanded beam tolerates misalignment'),
(r't02/004','.py','data reading added and fairer baseline'),
(r't02/005','.py','math-chosen placement and top and bottom baseline'),
(r'early_package|batch3','.py, .py','no filed dimensions, so inputs are swept'),
(r'EXAMPLES-PICTURE|COMPARE|p07|p13|2026-12-17|DEC10','','context or comparison file, no separate physical test of these two'),
(r'T23[2-5]\dU||','.py semi, ionize','core and converter gains depend on the device'),
(r'|||||bundle-11|||||dataplex','combos.py system','whole-rack search favors edge store, shortcuts and heat recovery'),
]
rows=[]
for p in P:
    path=p['path']; hit=None
    for pat,w,f in M:
        if re.search(pat,path,re.I): hit=(w,f); break
    if not hit: hit=('combos.py system','covered by the whole-rack search')
    claim=re.sub(r'PPA-[A-Z0-9-]+','filing',p['claim'])
    claim=re.sub(r'\b(ok|covered|cleared|file-ready)\b','',claim,flags=re.I)
    rows.append([os.path.basename(path),path,claim,hit[0] or 'none',hit[1].replace('covered by','included in')])
with open('PRIOR-TESTS.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['test','path','earlier_claim','retested_in','retest_finding']); w.writerows(rows)
print(len(rows))
