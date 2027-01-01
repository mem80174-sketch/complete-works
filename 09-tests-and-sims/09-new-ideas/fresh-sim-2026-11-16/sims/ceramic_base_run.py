#!/usr/bin/env python3
"""Ceramic pass (16 Nov 2026  idea, project). Runs base-v6's own cell()/rack() with extra base variants added IN MEMORY
(base_v6.py on disk is not edited). Same package config as preferred: TwinPath lane+tile, hub latch.
  C_AlN : AlN core (co-fired or thin-film), polished top + thin-film fine RDL, Si/SiN light bridges (AlN is opaque: no in-base glass waveguides),
          embedded coolant channels -> double-sided cooling credit like B2. A: T4 limited to 16 sites (largest standard AlN sheets ~114-190 mm); I/O area <=25 %.
  C_LTCC: LTCC core (100/150 um lines, +-0.2-0.5 % firing shrink) + thin-film RDL on top; channels possible; A: 100 mm std fired size -> 12 sites at T3/T4; I/O area 15 %.
  B2_spread<D>: preferred glass base + ceramic/diamond hot-spot spreaders, modelled as D degC inlet-equivalent (from spreader_sim.py).
Writes ../results/ceramic/<variant>.json"""
import os,sys,json,time
H=os.path.dirname(os.path.abspath(__file__)); W=os.environ.get("PRISM_WORK",os.path.join(H,"..","work","prism-concept")); B6=os.path.join(W,"base-v6","sims","base_v6.py")   # PRISM_WORK=../work-rngfix/prism-concept for the RNG-fixed rerun
b={"__file__":B6,"__name__":"b6"}; exec(compile(open(B6).read().split('\nif __name__=="__main__":')[0],B6,"exec"),b)
BV=b["BASEV"]
BV["C_AlN"]=dict(sites={"T1 Edge":4,"T2 Workstation":8,"T3 Datacentre":16,"T4 Hyperscale":16},fio=[0.15,0.25],glass_attach=False,twosided=True,attach_dB=1.5,wg_dB=1.0,label="AlN core + thin-film RDL + Si light bridges + embedded channels (A)")
BV["C_LTCC"]=dict(sites={"T1 Edge":4,"T2 Workstation":8,"T3 Datacentre":12,"T4 Hyperscale":12},fio=[0.15],glass_attach=False,twosided=True,attach_dB=1.5,wg_dB=1.0,label="LTCC core + thin-film RDL + Si light bridges (A)")
BV["C_AlN24"]=dict(BV["C_AlN"],sites=dict(BV["B2"]["sites"]),fio=list(BV["B2"]["fio"]),label="SENSITIVITY: AlN core with glass-size panel (24 sites) and full I/O-area options; still opaque (bridge routing)")
BV["C_AlN_glasslayer"]=dict(BV["B2"],label="HYBRID: AlN core + laminated glass optical layer (glass waveguides/fibre attach) - model treats optics/sites as B2, thermal credit as B2 (A)")
name=sys.argv[1]; D=0.0
if name.startswith("B2_spread"):
    D=float(name[len("B2_spread"):]); base="B2"
    orig=b["_run"]
    def _run2(gen,lv,tier,extra,cap_minus=0.0):
        e=dict(extra); e["inlet"]=e["inlet"]-D; K,f,gW,cap=orig(gen,lv,tier,e,cap_minus); K=dict(K); K["inlet"]=extra["inlet"]; return K,f,gW,cap
    b["_run"]=_run2
else: base=name
b["CFG"].update(dict(base=base,tp="lane+tile",latch="hub"))
t0=time.time(); out=dict(variant=name,inlet_equiv_C=D,base=base,label=BV[base]["label"],link={h:b["link_pJ"](h) for h in ("today","near","ceiling")},cells={},racks={})
for gen in ("Gen-1","Gen-2"):
    for lv in ("Value","Middle","Best"):
        for tier in b["g"]["TIERS"]:
            if lv!="Value" and tier!="T4 Hyperscale": continue
            k=f"{gen}|{lv}|{tier}"; c=b["cell"](gen,lv,tier,None); out["cells"][k]=c
            if tier in b["RACK_KW"]: out["racks"][k]=b["rack"](c,tier,b["PREF_LEV"])
out["secs"]=round(time.time()-t0)
json.dump(out,open(os.path.join(H,"..","results",os.environ.get("CER_OUT","ceramic"),name+".json"),"w"),indent=1,default=str); print("done",out["secs"])
