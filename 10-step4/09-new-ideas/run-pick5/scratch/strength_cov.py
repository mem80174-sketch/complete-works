import re,json,subprocess
def txt(p): return subprocess.run(['pdftotext','-layout',p,'-'],capture_output=True,text=True).stdout.lower()
PN1={'cl 1 factory system':['work unit','appendage|limb','road-legal|section','joint','interlock'],
'cl 8 method of establishing a factory':['container','factory','site','work unit'],
'cl 12 method of constructing facility structures':['print','facility','fleet|work unit'],
'cl 16 work-unit family':['size class|micro','standard','large','coupler|family'],
'cl 22 space-capable cluster':['cluster','docking','module'],
'cl 25 aerial carrier':['carrier','bay','cassette','straddle'],
'cl 29 supervising method':['token','undo|observer','action'],
'cl 77 searching with flying work units':['flying','probability|cell','sweep','hive'],
'cl 79 universal coupler/terrain kit':['universal coupler|coupler','outrigger','track','pontoon|float'],
'cl 80 constructing a facility in order':['seed module|seed','print','tool','directed']}
spec19=txt('/workspace/legal/ppa-19-packet-2026-11-27/PPA-19-specification-and-claims.pdf'); dr19=txt('/workspace/legal/ppa-19-packet-2026-11-27/PPA-19-drawings.pdf')
i=spec19.find('17. parts lists and making order'); parts19=spec19[i:i+120000] if i>0 else spec19
def cov(terms,*docs):
    out=[]
    for t in terms:
        out.append(any(re.search(t,d) for d in docs))
    return out
rows=[]
for k,terms in PN1.items():
    a=cov(terms,dr19); b=cov(terms,parts19)
    rows.append((k,len(terms),sum(a),sum(b),[t for t,x in zip(terms,a) if not x],[t for t,x in zip(terms,b) if not x]))
PN2={'20A cl1 vehicle':['work bay','stabilis','load-retention|load retention','stowage latch','emergency stop','drive-inhibit|drive inhibit'],
'20A cl3 floating module':['buoyancy cell','thermosyphon','slurry|fibre','insulating envelope|envelope','chiller'],
'20A cl4 hull':['sandwich panel|panel','foam-glass|foam glass','retaining grid','bulkhead','dock'],
'20A cl6 fab building':['precast','column','slab','utility corridor|corridor','pad'],
'20B cl1 intake':['cone','inner door','gate','takeoff','index member','catch'],
'20B cl2 path system':['path pair|path','node','switchable midpoint|midpoint','depot','control layer'],
'20B cl3 rack':['store','front buffer','recycle unit','loss node'],
'20B cl4 enclosure':['flood port','tile channel','cooling medium','housing']}
s20a=txt('/workspace/legal/ppa-20-build-detail-draft/PPA-20A-specification.pdf'); s20b=txt('/workspace/legal/ppa-20b-build-detail-draft/PPA-20B-specification.pdf')
rows2=[]
for k,terms in PN2.items():
    s=s20a if k.startswith('20A') else s20b
    b=cov(terms,s)
    rows2.append((k,len(terms),sum(b),[t for t,x in zip(terms,b) if not x]))
# before-metrics: strengthening features present
def feat(t,name):
    return {'definitions section':bool(re.search(r'\ndefinitions|as used herein|is defined as',t)),'means-plus-function backup':bool(re.search(r'means for',t)),'sub-assembly list':bool(re.search(r'sub-?assembl',t)),'alternative embodiments':len(re.findall(r'alternative|in another embodiment|in some embodiments|in other embodiments',t)),'ordered assembly steps':bool(re.search(r'assembly order|order of making|assembly steps|order of assembly',t)),'method claims':len(re.findall(r'a method of',t)),'system/apparatus claims':len(re.findall(r'\n\d+\. an? (?!method)[a-z\- ]+(system|apparatus|carrier|cluster|family|unit|device|assembly)',t))}
f19=feat(spec19,'PN-1'); f20=feat(s20a+s20b,'PN-2')
json.dump({'pn1':rows,'pn2':rows2,'f19':f19,'f20':f20},open('strength/strength-coverage.json','w'),indent=1)
for r in rows: print(r)
for r in rows2: print(r)
print(f19); print(f20)
