# LOOP2 (): group 2 with F1 five public materials (aerographite cover, Cu-diamond base, Fe-SC link, radiative film, basalt fibre) + vacuum panel option (V1) and size option A/B/C/D (F2/V3). usage: ultra_g2L.py <round> <A|B|C|D>
# SUPER phase: group 2 (materials M1-M7 + PPA-1..6 the original-six support items) with room / chip / wear limits, every card option, refined grids from state.json.
# usage: ultra_g2.py <round> <flag|sealed>. flag = the + COMMON (naion, cfrp the; BAs common). sealed = everything incl. optional-engineering picks (private).
import os, sys, json, itertools, math, random
R=int(sys.argv[1]); CAPO=sys.argv[2]; SET="f1"+CAPO
INC="naion,cfrp,bas,aerographite,radfilm,cudia,fesc,basalt"
os.environ.update(HISONLY="1",HIS_EXCLUDE="diamond",HIS_INCLUDE=INC,OMP_NUM_THREADS="1")
FS="/workspace/legal/09-new-ideas/fresh-sim-2026-11-16"; G1=FS+"/work-race-g1-2026-11-19"; C2=FS+"/work-check2-2026-11-19"
sys.path.insert(0,G1); sys.path.insert(0,os.getcwd); sys.path.insert(0,FS+"/work-race2-2026-11-19"); sys.path.insert(0,C2)
_c=os.getcwd; os.chdir(G1); import lib2, models2; from lane_util import lane_A; os.chdir(_c)
sys.argv=["g2_check2.py","x",INC]
src=open(C2+"/g2_check2.py").read; src=src[:src.index("out=dict(label=LABEL")]      # reuse the check-2 limits, EXT and CARDS definitions verbatim
ns={"__name__":"g2lib"}; exec(compile(src,"g2_check2_defs","exec"),ns)
wrapJ=ns["wrapJ"]; EXT=ns["EXT"]; CARDS=ns["CARDS"]; CS=ns["CS"]; safeJ=ns["safeJ"]
import vsms
_v=dict(lib2.MAT["aerogel"]); _v.update(id="vip",name="Vacuum insulation panel (evacuated fumed silica), effective",rho=0.18,cost=120,vac=1,src="A:vsms-VAC-1",note="V1 option (A)"); lib2.MAT["vip"]=_v
KV={"worst":vsms.RES["VAC-1"]["fn"]("worst")["effects"]["insul_k"],"middle":vsms.RES["VAC-1"]["fn"]("mid")["effects"]["insul_k"],"best":vsms.RES["VAC-1"]["fn"]("best")["effects"]["insul_k"]}
VIPK={"M3-cover":"mat","PPA-1":"cover","PPA-2":"envelope"}
ST=json.load(open("state.json")) if os.path.exists("state.json") else {}
ADD=ST.get("g2_add",{})
RES={"dT":1,"v":0.25,"t":10,"foam":0.01,"hrs":1,"TC":1,"ang":2.5,"frac":1,"tf":0.25,"hc":10,"comp":0.05,"kwh":25,"loopC":1,"cell_eta":0.01,"wkg":5,"supply":1,"export":0.05,
     "lift":2,"approach":0.5,"battery":0.5,"pads":1,"he_recovery":0.025,"mold_reuse":25,"ffu":0.05,"buffer_days":1,"margin":0.05,"T":1}
EDGE_OK={("M3-cover","t"),("PPA-1","kwh"),("PPA-1","t"),("PPA-2","t")}    # room-limited knobs: the room limit makes the score turn over, so the range may grow
TOP={("M3-cover","t"):400,("PPA-1","kwh"):900,("PPA-1","t"):300,("PPA-2","t"):500}; MULT={"A":1.0,"B":1.25,"C":1.5,"D":8.0}[CAPO]
EDGE_CAP={k:v*MULT for k,v in TOP.items}   # size options: A biggest card option, B 1.25x, C 1.5x (flagged stand-in), D as far as the room limit lets the score go (grid to 8x)   # range growth stops at 1.5x the top of the card option (A); beyond needs the enclosure drawing
def num(v): return all(isinstance(x,(int,float)) and not isinstance(x,bool) for x in v)
out=dict(round=R,set=SET,include=INC,items={},cards={},refine={})
for iid,it in models2.ITEMS.items:
    f0w=wrapJ(iid,it)
    def f(p,c,f0w=f0w):
        if "vip" in (p if isinstance(p,(tuple,list)) else): lib2.MAT["vip"]["k"]=KV[c]
        return f0w(p,c)
    sp=[]
    for n,v in it["space"]:
        vals=list(v)+[x for x in EXT.get(iid,{}).get(n,[]) if x not in v]+[x for x in ADD.get(iid,{}).get(n,[]) if x not in v]
        if iid in VIPK and n==VIPK[iid]: vals=vals+["vip"]
        if (iid,n) in EDGE_CAP and num(vals):
            vals=sorted(set(vals+([round(TOP[(iid,n)]*k/10) for k in range(10,81,5)] if CAPO=="D" else [])))
            vals=[x for x in vals if x<=EDGE_CAP[(iid,n)]]
        if num(vals): vals=sorted(set(vals))
        sp.append((n,vals))
    size=math.prod(len(v) for _,v in sp); prop={}
    for c in CS:
        F=lambda p,c=c: safeJ(f,p,c)
        rg=random.Random(11+R); nst=40 if iid in ("M1-coolant","M2-heatstore") else 10
        starts=[tuple(it["base"])]+[tuple(rg.choice(v) for _,v in sp) for _ in range(nst)]; bA,jA=None,-1e18
        if R>=2:
            coarse=[v[::2] if len(v)>3 else v for _,v in sp]; cp=list(itertools.product(*coarse))
            if len(cp)>3000: cp=random.Random(7).sample(cp,3000)
            starts+=sorted(cp,key=lambda p:-F(p))[:3]
        for s in starts:
            b,j,_,_,_=lane_A(sp,F,s,it["pairs"],{})
            if j>jA: bA,jA=b,j
        bE,jE=None,-1e18
        for p in itertools.product(*[v for _,v in sp]):
            j=F(p)
            if j>jE: bE,jE=p,j
        jb=F(tuple(it["base"]))
        out["items"][f"{iid}|{c}"]=dict(base_J=jb,A_J=jA,exh_J=jE,A_best=[str(x) for x in bA],exh_best=[str(x) for x in bE],gain_vs_base=(jE/jb-1) if jb>0 else None,A_ok=jA>=0.995*jE,size=size)
        for (n,v),x in zip(sp,bE):                       # refinement proposals: midpoints next to the best; one step past a room-limited edge
            if not num(v) or n not in RES: continue
            i=v.index(x); new=[]
            for k in (i-1,i+1):
                if 0<=k<len(v) and abs(v[k]-x)>=2*RES[n]:
                    m=(v[k]+x)/2; m=round(m/RES[n])*RES[n]; m=int(m) if all(isinstance(y,int) for y in v) and float(m).is_integer else round(m,4)
                    if m not in v: new.append(m)
            if (iid,n) in EDGE_OK and i==len(v)-1:
                nx=type(x)(x+(v[-1]-v[-2]))
                if nx<=EDGE_CAP[(iid,n)]: new.append(nx)
                else: out.setdefault("edge_capped",[]).append(f"{iid}|{n}|{c}")
            if new: prop.setdefault(n,set).update(new)
    out["refine"][iid]={n:sorted(s) for n,s in prop.items}
    for card,(cid,knob,opts) in CARDS.items:
        if cid!=iid: continue
        ks=knob if isinstance(knob,tuple) else (knob,)
        for c in CS:
            F=lambda p,c=c: safeJ(f,p,c); res={}
            for o in opts:
                ov=o if isinstance(o,tuple) else (o,); fixed=dict(zip(ks,ov))
                if any(v not in dict(sp)[k] for k,v in fixed.items): res[str(o)]=None; continue
                sub=[(n,[fixed[n]] if n in fixed else v) for n,v in sp]; best=-1e18; bp=None
                for p in itertools.product(*[v for _,v in sub]):
                    j=F(p)
                    if j>best: best,bp=j,p
                res[str(o)]=dict(J=best,pick=[str(x) for x in bp])
            out["cards"][f"{card}|{c}"]=res
    print(SET,R,iid,{c:round(out["items"][f"{iid}|{c}"]["exh_J"],4) for c in CS},out["refine"][iid],flush=True)
json.dump(out,open(f"ck/g2_{SET}_r{R}.json","w"),indent=1,default=str)
