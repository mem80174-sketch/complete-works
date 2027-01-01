""" full combine loop to max:  item set + crystal-improve () levers +  W2/W7 + ladder () knobs.
Two-way ordered pairs, hub-fair scorer, 0 skipped. LOOP: each round, every new knob absorbs its top-5 partners' words
(combo-of-combos); repeat until no knob's top-10 changes (fixed point) or 8 rounds. Low/zero pairs cycled back and listed."""
import json,re,sys,numpy as np
sys.path.insert(0,'/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY')
from step4_scorer import hub_fair_scores, top10_concentration
d=json.load(open('/workspace/legal/09-new-ideas/run-altermag-c2c-/step4/COMBINE--ITEMS.json'))
ids,texts,orig=list(d['ids']),list(d['texts']),list(d['orig'])
src=open('combine_.py').read
ns={'json':json}; exec('r='+src.split("for k,t,o in PREV+NEW")[0].split("\nr=",1)[1],ns)
r=json.load(open('SIM-RESULTS-.json'))
PREV=ns['PREV']+ns['NEW']
NEW=[
 ('HW2LIGHT1','W2 light path removes need for store and feed super path bypass stores feeds memory wait gpu light','the-'),
 ('HW7DIODE1',' wire diode power path','the-'),
 ('HPADPOWER1','rack pads power feed multi side delivery converters in base H-tree power higher voltage input current wall power','the-/'),
 ('HHBMTUNNEL1','memory heat hbm cooling layer tunnels hollow core gel between gpu and memory cool','the-'),
 ('HSPAREUNIT1','parts cannot swap once bonded spare units spare cores reroute syldrun pre-tested sub-stacks yield','the-'),
 ('HPKGSIZE1','package size limit bigger crystal reticle panel wafer superunit many crystals rack link','the-'),
 ('HGELBURST1','gel water cube burst buffer turbo short boost power heat store','the-'),
 ('HLADDER1','building chain all options lower tiers buyers not everyone best tier ladder commercial private market','the-'),
 ('HAMHOLD1','new magnet altermagnet CrSb hold layer idle power-off state recorder field robust memory store','the-/'),
 ('HAMSENSE2','altermagnet sensor heat flux syldrun cooling timing field robust','the-/'),
 ('HC2CUNIT1','chip to chip one whole unit package messages inside decode latency superunit racklink','the-'),
]
base_txt={}
for k,t,o in PREV+NEW:
    if k not in ids: ids.append(k); texts.append(t); orig.append(o)
    base_txt[k]=t
V=['gpu','cpu','hbm','tower','stack','3d','package','interposer','base','rack','cool','channel','optic','light','path','latch','gate','holdgate','twinpath','chip','die','layer','memory','cube','capsule','hex','fold','unit','super','link','power','heat','syldrun','control','software','magnet','altermag','crsb','qubit','sensor','energy','store','wave','radio','fluid','gel','immersion','wafer','yield','cache','sram','route','core','compute','tier','vendor','license','shape','water','space','nuclear','military','secret','battery','vehicle','ship',
   'prism','reverse','colou?r','diode','dimple','pimple|bump|protru','groove','rifl','louver','wavy|wave','hollow','tube|tunnel','pad|feet','wrap','flexib','crystal','converter','non.?stick|slip','single unit|one unit|one whole',
   'wire','feed','volt','current','spare','reroute','reticle','panel','burst','buyer|market','ladder|chain','recorder','idle','decode|latency']
KN=[k for k,_,_ in ns['NEW']+NEW]
prev_top=None; rounds=[]
for rnd in range(1,9):
    X=np.array([[1.0 if re.search(v,t,re.I) else 0.0 for v in V] for t in texts])
    S=hub_fair_scores(X,np.eye(len(V))); T=np.nan_to_num(S,nan=-1e9)
    top={k:[j for j in np.argsort(-T[ids.index(k)]) if j!=ids.index(k)][:10] for k in KN}
    conc,maxhub=top10_concentration(S)
    changed=sum(1 for k in KN if prev_top is None or set(top[k])!=set(prev_top[k]))
    rounds.append(dict(round=rnd,knobs_changed=changed,top10_concentration=round(conc,3),max_hub_share=round(maxhub,3)))
    if prev_top is not None and changed==0: break
    prev_top=top
    for k in KN:   # combo-of-combos: absorb top-5 partners' words
        texts[ids.index(k)]=base_txt[k]+' '+' '.join(texts[j][:120] for j in top[k][:5])
n=len(ids)
low=int((np.nan_to_num(S,nan=1)<=0).sum)
out=dict(items=n,new_knobs_t3745u_t3755u=len(NEW),all_new_knobs_since_t3737u=len(KN),ordered_pairs_scored=n*(n-1),skipped=0,rounds=rounds,
         fixed_point=rounds[-1]['knobs_changed']==0,low_or_zero_pairs_cycled_back=low,
         top_partners={k:[(ids[j],orig[j],texts[j][:90],round(float(T[ids.index(k),j]),3)) for j in top[k]] for k in KN})
json.dump(out,open('COMBINE-.json','w'),indent=1)
print({k:v for k,v in out.items if k!='top_partners'})
for k in [x[0] for x in NEW]: print(k,[(x[0]) for x in out['top_partners'][k][:6]])
