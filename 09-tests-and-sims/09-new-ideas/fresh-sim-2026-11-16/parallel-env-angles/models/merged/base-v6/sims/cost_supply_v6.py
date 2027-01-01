#!/usr/bin/env python3
"""base-v6 cost, price, margin and time-to-volume per combination tier (6:23 PM task). EVERY $ FIGURE IS AN ESTIMATE built from
cited public anchors plus stated assumptions (A:). Reads ../results/tiers_v6.json, writes ../results/cost_supply_v6.json."""
import json,os
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(H,"..","results")
SUF=os.environ.get("TIERS_SUFFIX",""); T=json.load(open(os.path.join(R,f"tiers_v6{SUF}.json")))
RACK_KW={"T3 Datacentre":227,"T4 Hyperscale":1000}; AREA_M2={"T3 Datacentre":0.120*0.150,"T4 Hyperscale":0.150*0.180}
# anchors (cited in BASE-v6.md): Vera Rubin NVL72 rack ~$7.8M (digitalcitizen) to $8.8M (Tom's Hardware); NVIDIA gross margin 74.0 % Q3 FY27 guide, 72-73 % FY28 outlook
P_REF=(7.8e6,8.8e6); GM_REF=(0.72,0.74)
SUB_SHARE=0.20      # A: share of reference rack COGS that is the package base + light + links subsystem this file changes
VALUE_SHARE=(0.10,0.25)   # A: share of the per-kW bandwidth advantage captured in price (value pricing option)
ROYALTY=(0.02,0.05) # A: licence royalty on selling price (the licensing view)
RAMP=(6,12)         # A: months from first unit to volume
GLASS_M2_YR=12000; GLASS_ALLOC=(0.05,0.10)   # cited Phase-1 capacity of the first US glass-core plant; A: share allocated
COWOS_WPM=130000; COWOS_ALLOC=(0.01,0.03); PKG_PER_WAFER_EQ=1   # cited end-2026 CoWoS capacity; A: allocation, 1 large package per 300 mm wafer-equivalent
START=(2026,11)
def add_months(m): y,mo=START; t=y*12+mo-1+m; return f"{t//12}-{t%12+1:02d}"
ref_cogs_kw=[P_REF[i]*(1-GM_REF[i])/227 for i in (0,1)]   # low/high $/kW
out=dict(assumptions=dict(P_REF=P_REF,GM_REF=GM_REF,SUB_SHARE=SUB_SHARE,VALUE_SHARE=VALUE_SHARE,ROYALTY=ROYALTY,RAMP=RAMP,GLASS_M2_YR=GLASS_M2_YR,
         GLASS_ALLOC=GLASS_ALLOC,COWOS_WPM=COWOS_WPM,COWOS_ALLOC=COWOS_ALLOC,PKG_PER_WAFER_EQ=PKG_PER_WAFER_EQ,start=START,ref_cogs_per_kW=ref_cogs_kw),gens={})
chk=[]
for sk,sc in T["scenarios"].items():
    gen=sk.split("|")[0]; L=sc["ladder"]; names=["Cheapest/fastest"]+[f"In-between {i}" for i in range(1,len(L)-1)]+["Best-in-slot"]
    ref=L[0]; rows=[]
    for name,r in zip(names,L):
        for cell in (f"{gen}|Value|T3 Datacentre",f"{gen}|Best|T4 Hyperscale"):
            tier=cell.split("|")[2]; c=r["cells"][cell]; c0=ref["cells"][cell]; kw=RACK_KW[tier]
            I=c["cost"]*c["pkgs"]/kw; I0=c0["cost"]*c0["pkgs"]/kw
            cogs=[x*kw*((1-SUB_SHARE)+SUB_SHARE*I/I0) for x in ref_cogs_kw]
            par=[P_REF[0]/227*kw,P_REF[1]/227*kw]; x=c["x_NVL72"]
            val=[par[0]*(1+VALUE_SHARE[0]*(x-1)),par[1]*(1+VALUE_SHARE[1]*(x-1))]
            gm=lambda p,q:1-q/p
            gm_par=(gm(par[0],cogs[0]),gm(par[1],cogs[1])); gm_val=(gm(val[0],cogs[0]),gm(val[1],cogs[1]))
            # second method: margin = (price - cost)/price computed from totals
            chk.append(abs(((par[0]-cogs[0])/par[0])-gm_par[0]))
            # capacity cap (good packages/yr -> racks/yr)
            if r["base"]=="B2": raw=[GLASS_M2_YR*a/AREA_M2[tier] for a in GLASS_ALLOC]; src="glass panel"
            else: raw=[COWOS_WPM*12*a*PKG_PER_WAFER_EQ for a in COWOS_ALLOC]; src="advanced-package capacity"
            good=[v*c["yield_"] for v in raw]; racks=[g/c["pkgs"] for g in good]
            rows.append(dict(tier=name,combo=r,cell=cell,pkgs=c["pkgs"],pkg_TBs=c["pkg_TBs"],rack_TBs_kW=c["rack_TBs_kW"],x_NVL72=x,yield_=c["yield_"],
                cost_index_pkg=c["cost"],cost_index_per_rack_kW=round(I,1),cost_index_ratio=round(I/I0,3),cogs_rack=[round(v/1e6,2) for v in cogs],
                cogs_pkg=[round(v/c["pkgs"]/1e6,3) for v in cogs],price_parity=[round(v/1e6,2) for v in par],price_value=[round(v/1e6,2) for v in val],
                gm_parity=[round(v*100,1) for v in gm_par],gm_value=[round(v*100,1) for v in gm_val],royalty_rack=[round(par[0]*ROYALTY[0]/1e3),round(val[1]*ROYALTY[1]/1e3)],
                usd_per_TBs=[round(cogs[0]/(c["pkg_TBs"]*c["pkgs"])),round(cogs[1]/(c["pkg_TBs"]*c["pkgs"]))],
                months=r["months"],first_unit=add_months(r["months"]),volume=[add_months(r["months"]+RAMP[0]),add_months(r["months"]+RAMP[1])],
                cap_source=src,cap_good_pkgs_yr=[round(v) for v in good],cap_racks_yr=[round(v) for v in racks]))
    out["gens"][gen]=[{k:(v if k!="combo" else dict(base=v["base"],tp=v["tp"],latch=v["latch"],light=v["light"],links=v["links"],signal=v["signal"])) for k,v in d.items()} for d in rows]
out["second_method_max_dev_gm"]=max(chk)
json.dump(out,open(os.path.join(R,f"cost_supply_v6{SUF}.json"),"w"),indent=1)
for g,rows in out["gens"].items():
    for d in rows: print(g,d["tier"],d["cell"].split("|",1)[1],d["combo"]["base"],d["combo"]["latch"],"x",d["x_NVL72"],"idx",d["cost_index_ratio"],"COGS",d["cogs_rack"],"par",d["price_parity"],d["gm_parity"],"val",d["price_value"],d["gm_value"],"roy k$",d["royalty_rack"],"$/TBs",d["usd_per_TBs"],d["first_unit"],d["volume"],d["cap_racks_yr"])
print("second method",out["second_method_max_dev_gm"])
