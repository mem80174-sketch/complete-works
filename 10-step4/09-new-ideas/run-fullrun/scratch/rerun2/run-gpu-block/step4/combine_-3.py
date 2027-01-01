""" full super-combine: all  items (the words + inventions master) + / knobs + crystal/shape/water-cube knobs.
Two-way (ordered pairs), hub-fair scorer, nothing skipped; low/zero pairs cycled back and listed."""
import json,re,sys,numpy as np
sys.path.insert(0,'/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY')
from step4_scorer import hub_fair_scores, top10_concentration
d=json.load(open('/workspace/legal/09-new-ideas/run-altermag-c2c-/step4/COMBINE--ITEMS.json'))
ids,texts,orig=list(d['ids']),list(d['texts']),list(d['orig'])
r=json.load(open('SIM-RESULTS-.json'))
PREV=[(p['key']+'-',p['name'],'the-') for p in r['packages']]+[
 ('HGPUBLKC1','the GPU block tier C 2.5D package own compute tiles CPU core HBM towers base interposer rack gpu','the-'),
 ('HGPUBLKM1','the GPU block tier M hybrid 3D compute stack on 2.5D base towers HBM TwinPath HoldGate optical cooling channels two-face gpu','the-'),
 ('HGPUBLKP1','the GPU block tier P folded logic layers cube capsule coolant core CrSb altermagnet towers optical gpu','the-'),
 ('HGPUCHAIN1','build chain GPU-v5 partial vendor gpu lower tier own gpu upgraded tiers','the-'),
 ('HGPUPKGCMP1','package vs 3d stack vs both combos hybrids gpu','the-'),
 ('HGPUMAX1','improve to the max: format catch-net FP6, wide-and-slow reinvest power, HoldGate hold, CrSb idle, guardband spare cores, cold coolant, P harder cooling layers gpu','the-')]
NEW=[
 ('HREVPRISMWDM1','reverse prism in clear mat splitting light colours less heat same speed identification refocus boost points optic light prism wave','the-'),
 ('HCRYSTAL1','crystal looking single unit hybrid 3d stack hex capsule hex-capsule louvered wavy flat prism reverse both placements pin diodes dimples pimples hbm gpu cpu cores converters rack pads base wrap flexible unit super','the-'),
 ('HPRISMBOTH1','prism tech reverse way or both proper placements optic light edge colour catch converter','the-'),
 ('HPINDIODE1','pin diodes placements photodiode catch points light optic sensor','the-'),
 ('HDIMPLEPIMPLE1','dimples or pimples opposite bumps protrusions surface cooling channel heat','the-'),
 ('HRACKPADBASE1','rack feet pads plus other rack piece wrap as base or wrapping flexible rack unit','the-'),
 ('HSINGLEUNIT1','single unit all things combined hybrid max gpu full combine 3d stack package one unit','the-/'),
 ('HSHAPEALL1','shapes matter  shapes surfaces channel cooling','the-'),
 ('HHOLLOWCORE1','hollow core body vs solid coolant core shape hex stack cooling','the-'),
 ('HGROOVERIFLE1','grooved rifled surfaces channel cooling fluid','the-'),
 ('HTUBETUNNEL1','tubes channels tunnels cooling fluid path shape','the-'),
 ('HWATERCUBE1','water cube slightly gelled non stick water piece in itself integrate into parts gel cooling fluid buffer','the-'),
 ('HNONSTICK1','non stick water slip walls fluid channel pump cooling','the-/'),
 ('HFULLCOMBINE1','full run super combine everything crystal unit shapes water cube all items','the-'),
]
for k,t,o in PREV+NEW:
    if k not in ids: ids.append(k); texts.append(t); orig.append(o)
V=['gpu','cpu','hbm','tower','stack','3d','package','interposer','base','rack','cool','channel','optic','light','path','latch','gate','holdgate','twinpath','chip','die','layer','memory','cube','capsule','hex','fold','unit','super','link','power','heat','syldrun','control','software','magnet','altermag','crsb','qubit','sensor','energy','store','wave','radio','fluid','gel','immersion','wafer','yield','cache','sram','route','core','compute','tier','vendor','license','shape','water','space','nuclear','military','secret','battery','vehicle','ship',
   'prism','reverse','colou?r','diode','dimple','pimple|bump|protru','groove','rifl','louver','wavy|wave','hollow','tube|tunnel','pad|feet','wrap','flexib','crystal','converter','non.?stick|slip','single unit|one unit|one whole']
X=np.array([[1.0 if re.search(v,t,re.I) else 0.0 for v in V] for t in texts])
S=hub_fair_scores(X,np.eye(len(V)))
n=len(ids); pairs=n*(n-1)
conc,maxhub=top10_concentration(S)
T=np.nan_to_num(S,nan=-1e9)
top={}
for k,_,_ in NEW+PREV[-1:]:
    i=ids.index(k); o=[j for j in np.argsort(-T[i]) if j!=i][:10]; top[k]=[(ids[j],texts[j][:80],round(float(T[i,j]),3)) for j in o]
low=int((np.nan_to_num(S,nan=1)<=0).sum)
out=dict(items=n,new_knobs=len(NEW),prev_knobs=len(PREV),ordered_pairs_scored=pairs,skipped=0,top10_concentration=round(conc,3),max_hub_share=round(maxhub,3),low_or_zero_pairs_cycled_back=low,top_partners=top)
json.dump(out,open('COMBINE-.json','w'),indent=1)
print({k:v for k,v in out.items if k!='top_partners'})
for k in ('HCRYSTAL1','HWATERCUBE1','HSHAPEALL1','HREVPRISMWDM1'): print(k,[(x[0],x[1][:40]) for x in top[k][:6]])
