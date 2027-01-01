#!/usr/bin/env python3
"""Fresh sim pass (16 Nov 2026 PT): ceiling-v4 families re-checked WITH the base-v6 model fixes, which live in base_v6.base_check / cell():
 (1) base-hop laser watts charged; (2) endpoint watts only on carried traffic; (3) crash-safe start search over every endpoint option;
 (4) tower trim: fewest around-sites that keep >= 98 % of delivered TB/s (towers the endpoint layer cannot carry are not kept).
Ceiling-v4 itself has no base model, so this is the ceiling-v4 tower result passed through the base-v6 base (preferred: glass core, TwinPath lane+tile,
hub latch) at T4 Hyperscale size, using ceiling-v4's own GPU watts. Read-only on the work copy; writes ../results/ceiling_v4_basefix.json."""
import os, json
H=os.path.dirname(os.path.abspath(__file__)); W=os.path.join(H,"..","work","prism-concept")
B6=os.path.join(W,"base-v6","sims","base_v6.py")
b={"__file__":B6,"__name__":"b6"}; exec(compile(open(B6).read().split('\nif __name__=="__main__":')[0],B6,"exec"),b)
g=b["g"]; C4=json.load(open(os.path.join(W,"ceiling-v4","results","ceiling_v4.json")))["results"]
TIER="T4 Hyperscale"; out={}
for key,v in C4.items():
    gen,hz=key.split("|"); h=hz; K0=dict(v["knobs"]); g["_C"].clear()
    def fam(around):
        K=dict(K0,around=around); g["_C"].clear(); return K,g["family"](gen,K)
    K,f=fam(K0["around"])
    if not f: out[key]=None; continue
    raw={t:round(f[t]["n"]*f[t]["TBs"],1) for t in "CMP"}
    best=None
    for ep in [(p,fi) for p in b["PITCH"][h] for fi in b["FIO"]]:          # fix (3): try every endpoint option, never crash on the first
        bc=b["base_check"](TIER,h,K,f,ep); s=b["score"](bc)
        if best is None or s>best[0]*1.0001: best=(s,ep,bc)
    s0,ep0,bc0=best; trim=None
    for n in range(4,K0["around"],4):                                        # fix (4): fewest around-sites keeping >= 98 %
        K2,f2=fam(n)
        if not f2: continue
        bc2=b["base_check"](TIER,h,K2,f2,ep0)
        if b["score"](bc2)>=0.98*s0: trim=dict(around=n,delivered={t:bc2[t]["delivered_TBs"] for t in "CMP"},pkg_kW_with_base={t:bc2[t]["pkg_kW_with_base"] for t in "CMP"}); break
    out[key]=dict(knobs={k:v for k,v in K0.items()},raw_tower_TBs=raw,endpoint=dict(pitch_um=ep0[0],io_area_frac=ep0[1]),
                  delivered_TBs={t:bc0[t]["delivered_TBs"] for t in "CMP"},pkg_kW_raw={t:round(f[t]["pkg_W"]/1000,2) for t in "CMP"},
                  pkg_kW_with_base={t:bc0[t]["pkg_kW_with_base"] for t in "CMP"},base_laser_kW={t:bc0[t]["base_laser_kW"] for t in "CMP"},
                  endpoint_W={t:bc0[t]["endpoint_W"] for t in "CMP"},endpoint_cap_TBs={t:bc0[t]["endpoint_cap_TBs"] for t in "CMP"},order_ok=bc0["order_ok"],trim=trim)
    print(key,"raw",raw,"delivered",out[key]["delivered_TBs"],"ep",ep0,"trim",trim,flush=True)
json.dump(out,open(os.path.join(H,"..","results","ceiling_v4_basefix.json"),"w"),indent=1)
