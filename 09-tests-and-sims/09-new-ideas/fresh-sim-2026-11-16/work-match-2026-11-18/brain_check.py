#  (item 18, verbatim): "Add and combine how brains \U0001F9E0 "
# Brain principles (named only, the item): (1) signals are sparse spikes, only active cells pulse (energy follows activity); (2) many noisy cells vote (population code); (3) lateral inhibition lets the strongest answer win;
# (4) storage is spread over many cells and a mirrored pair of halves, so the table still works when the shape is opened, halved or in pieces.
# All figures (A) are mine. Table of n = 16 pieces. Damage scenarios: whole, opened (1 piece lost), halved (the 8 pieces of one half lost), pieces (4 random pieces lost).
import json
from math import comb
CASES=("worst","mid","best"); N=16
SC={"whole":0,"opened":1,"halved":8,"pieces":4}
def share_lost(layout,lost,sc):
    if lost==0: return 0.0
    if layout=="S1 one copy, 16 pieces": return lost/N
    if layout=="S2 mirrored halves (two full copies, 8 pieces each)":
        if sc=="halved": return 0.0                                  # the other hemisphere holds the whole table
        # a piece of an instruction's slot is lost in both copies: instruction share = (lost in copy A / 8) * (lost in copy B / 8), lost pieces split at random
        a=lost/2.0; return (a/8.0)*(a/8.0)
    if layout=="S3 spread, any 8 of 16 pieces rebuild it":
        return 0.0 if lost<=8 else (lost-8)/8.0
NL={"S1 one copy, 16 pieces":dict(lat=0.0,en=1.0,area=1.0),"S2 mirrored halves (two full copies, 8 pieces each)":dict(lat=0.0,en=1.0,area=2.0),"S3 spread, any 8 of 16 pieces rebuild it":dict(lat={"worst":0.2,"mid":0.1,"best":0.05},en=1.5,area=2.0)}
SIG={"G0 dense level-coded (as before)":dict(vote=1,spike=False,wta=False),"G1 sparse spikes":dict(vote=1,spike=True,wta=False),"G2 population vote of 5 cells":dict(vote=5,spike=False,wta=False),"G3 lateral inhibition (strongest wins)":dict(vote=1,spike=False,wta=True),
     "G4 spikes + vote of 5 + lateral inhibition":dict(vote=5,spike=True,wta=True)}
ACT={"worst":0.2,"mid":0.1,"best":0.05}          # (A) share of cells active at any time
PMISS={"worst":1e-3,"mid":1e-5,"best":1e-7}      # (A) spike timing miss per word
SPK_LAT={"worst":0.5,"mid":0.2,"best":0.05}      # (A) refractory and timing-window cost, ns
out=dict(storage=list(NL),signalling=list(SIG),scenarios=list(SC),N=N,params=dict(act=ACT,pmiss=PMISS,spk_lat=SPK_LAT,wta_halves_confusion=0.5,vote=5))
out["share_lost"]={st:{sc:share_lost(st,l,sc) for sc,l in SC.items} for st in NL}
out["storage_cost"]={st:{c:dict(lat=(v['lat'][c] if isinstance(v['lat'],dict) else v['lat']),en=v['en'],area=v['area']) for c in CASES} for st,v in NL.items}
out["signal_cost"]={sg:{c:dict(en=(ACT[c] if v['spike'] else 1.0)*v['vote'],lat=(SPK_LAT[c] if v['spike'] else 0.0),pmiss=(PMISS[c] if v['spike'] else 0.0),vote=v['vote'],wta=v['wta']) for c in CASES} for sg,v in SIG.items}
json.dump(out,open('brain_check.json','w'),indent=1)
print(json.dumps(out["share_lost"],indent=0))
