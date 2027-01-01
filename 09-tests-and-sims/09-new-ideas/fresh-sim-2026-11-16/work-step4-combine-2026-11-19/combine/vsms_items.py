"""VAC-1b: vacuum-insulated panel (VIP) tried as a cover/envelope material inside the real group-2 item models (M3-cover, PPA-1, PPA-2) with the room / limit machinery of the g2 runs.
Pseudo-materials vip_w / vip_m / vip_b (k = worst / mid / best effective value from vsms.VAC-1) are injected at run time into models2.MAT; nothing on disk changes. Estimates pending a maker's data (A). usage: vsms_items.py -> ck/vsms_items.json"""
import os, sys, json, itertools, math
os.environ.update(HISONLY="1",HIS_EXCLUDE="diamond",HIS_INCLUDE="naion,cfrp,bas",OMP_NUM_THREADS="1")
FS="/workspace/legal/09-new-ideas/fresh-sim-2026-11-16"; G1=FS+"/work-race-g1-2026-11-19"; C2=FS+"/work-check2-2026-11-19"; HERE=os.getcwd()
sys.path.insert(0,G1); sys.path.insert(0,FS+"/work-race2-2026-11-19"); sys.path.insert(0,C2); sys.path.insert(0,HERE)
os.chdir(G1); import models2; os.chdir(HERE)
INC="naion,cfrp,bas"; sys.argv=["g2_check2.py","x",INC]
src=open(C2+"/g2_check2.py").read(); src=src[:src.index("out=dict(label=LABEL")]
ns={"__name__":"g2lib"}; os.chdir(G1); exec(compile(src,"g2_check2_defs","exec"),ns); os.chdir(HERE)
wrapJ,EXT,safeJ,CS=ns["wrapJ"],ns["EXT"],ns["safeJ"],ns["CS"]
import vsms
V=vsms.RES["VAC-1"]["fn"]; CK=json.load(open(FS+"/work-ultimate-2026-11-19/ck/g2_flag_r16.json"))["items"]
ST=json.load(open("state.json")); ADD=ST.get("g2_add",{})
M=models2.MAT; base=dict(M["aerogel"])
for c,cn in (("worst","vip_w"),("mid","vip_m"),("best","vip_b")):
    k=V(c)["effects"]["insul_k"]; m=dict(base); m.update(id=cn,name="Vacuum insulation panel (evacuated fumed silica), effective",k=k,rho=0.18,cost=120,vac=1,src="C:public",note="pseudo-material for VAC-1b (A)"); M[cn]=m
def num(v): return all(isinstance(x,(int,float)) and not isinstance(x,bool) for x in v)
out={}
for iid,knob in (("M3-cover","mat"),("PPA-1","cover"),("PPA-2","envelope")):
    it=models2.ITEMS[iid]; f=wrapJ(iid,it); sp=[]
    for n,v in it["space"]:
        vals=list(v)+[x for x in EXT.get(iid,{}).get(n,[]) if x not in v]+[x for x in ADD.get(iid,{}).get(n,[]) if x not in v]
        if iid in ('M3-cover','PPA-1') and n=='t': vals=list(vals)+[10,20,30,40]   # VIP panels are thin: extend the thickness grid downward (VAC-1b only)
        if iid=='PPA-2' and n=='t': vals=list(vals)+[25,50]
        if num(vals): vals=sorted(set(vals))
        sp.append((n,vals))
    for c,cn in (("worst","vip_w"),("middle","vip_m"),("best","vip_b")):
        cs={"worst":"worst","middle":"mid","best":"best"}[c]
        sub=[(n,[cn] if n==knob else v) for n,v in sp]; best=-1e18; bp=None
        for p in itertools.product(*[v for _,v in sub]):
            j=safeJ(f,p,c)
            if j>best: best,bp=j,p
        ref=CK[f"{iid}|{c}"]; out[f"{iid}|{c}"]=dict(flagship_J=ref["exh_J"],flagship_pick=ref["exh_best"],vip_J=best,vip_pick=[str(x) for x in bp],gain=best/ref["exh_J"]-1)
        print(iid,c,"flagship %.4g -> vip %.4g (%+.1f%%)"%(ref["exh_J"],best,100*(best/ref["exh_J"]-1)),[str(x) for x in bp],flush=True)
json.dump(out,open("ck/vsms_items.json","w"),indent=1,default=str)
