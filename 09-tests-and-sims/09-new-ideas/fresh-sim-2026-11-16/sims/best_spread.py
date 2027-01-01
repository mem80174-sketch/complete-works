#!/usr/bin/env python3
"""Tier rebuild + best-option spread (project 9:35/9:37 PM). Reads the RNG-fixed rerun (PRISM_WORK, default work-rngfix) tiers/cost files and
package cells; overlays what actually wins from this pass: vented enclosure (§9: rack power -1.00 / -1.18 / -1.33 %, low end of the ranges, A)
and the upgrade screen (upgrade_screen.json, if present). Lower versions: C (cut-down) and M (rugged/military) lines from the same cells,
plus the latch-only retrofit from link_pJ. Writes ../results/best_spread.json and ../results/best_spread.md"""
import os,json,math
H=os.path.dirname(os.path.abspath(__file__)); W=os.environ.get("PRISM_WORK",os.path.join(H,"..","work-rngfix","prism-concept")); R6=os.path.join(W,"base-v6","results")
T=json.load(open(os.path.join(R6,"tiers_v6.json")))["scenarios"]; CS=json.load(open(os.path.join(R6,"cost_supply_v6.json")))["gens"]
ALIAS={("B2","lane+tile","hub"):"base_cells",("B1","lane+tile","hub"):"variants/base_B1",("B0opt","lane+tile","hub"):"variants/base_B0opt",("B2","lane","hub"):"variants/tp_lane",
       ("B2","tile","hub"):"variants/tp_tile",("B2","lane+tile","rx"):"variants/latch_rx",("B2","lane+tile","both"):"variants/latch_both"}
def pk(b,tp,la): n=ALIAS.get((b,tp,la),f"variants/c__{b}__{tp}__{la}"); return json.load(open(os.path.join(R6,n+".json")))["cells"]
VENT={0:("package vents",0.0100),1:("package + rack vents",0.0118),2:("whole system enclosed",0.0133)}
NAMES={0:"Cheapest/fastest",1:"In-between",2:"Best-in-slot"}
US={0:"Mixed: ABF film/T-glass Japan (GAP), CoWoS Taiwan or Intel EMIB NM (US), HBM Korea (GAP). All-US +11–39 % cost, 40 months",
    1:"As cheapest + tray lasers (Coherent TX, US). All-US +11–39 %, 40 months",
    2:"Glass core Absolics GA (US, qualifying), Corning waveguides (US); HBM Korea (GAP). All-US +11–39 %, 40 months"}
CLAIM={0:"High (volume licensing: works on today's bridge packages)",1:"High (adds hub latch + activity signal + gated fibre links)",2:"Highest (glass base, all methods; flagship)"}
UP=None; up=os.path.join(H,"..","results","upgrade_screen.json")
if os.path.exists(up): UP=json.load(open(up))
out={}; md=[]
for gen in ("Gen-1","Gen-2"):
    sc=[v for k,v in T.items() if k.startswith(gen)][0]; lad=sc["ladder"]
    for i,v in enumerate(lad):
        cells=pk(v["base"],v["tp"],v["latch"])
        for ck,c in v["cells"].items():
            x=cells[ck]["v6"]; vn,vd=VENT[i]
            m=[r for r in CS[gen] if r["tier"]==NAMES[i] and r["cell"]==ck]; rk=m[0]["rack_TBs_kW"] if m else None
            row=dict(gen=gen,version=NAMES[i],cell=ck,build=f'{v["base"]}/{v["tp"]}/{v["latch"]}/{v["light"]}/{v["links"]}/L{v["signal"]}',
                     pkg_TBs=c["pkg_TBs"],pkg_kW=x["P"]["pkg_kW_with_base"],rack_TBs_kW=rk,rack_TBs_kW_vent=(round(rk/(1-vd),1) if rk else None),
                     x_NVL72_vent=(round(rk/(1-vd)/(1400/227),1) if rk else None),vent=vn,yield_=c["yield_"],cost_per_TBs_idx=c["cost_per_TBs"],months=v["months"],first_unit=(m[0]["first_unit"] if m else None),usd_per_TBs=(m[0]["usd_per_TBs"] if m else None),gm_parity=(m[0]["gm_parity"] if m else None),
                     cut_down_C=dict(TBs=round(x["C"]["delivered_TBs"]*0.97,1),kW=x["C"]["pkg_kW_with_base"]),rugged_M=dict(TBs=round(x["M"]["delivered_TBs"]*0.97,1),kW=x["M"]["pkg_kW_with_base"]),
                     us=US[i],claim=CLAIM[i])
            out[f"{gen}|{NAMES[i]}|{ck}"]=row
            f=lambda z:"—" if z is None else (f"{z[0]:,}–{z[1]:,}" if isinstance(z,list) else (f"{z:,.1f}" if isinstance(z,float) else str(z)))
            md.append(f'| {gen} | {NAMES[i]} | {ck.split("|",1)[1]} | {row["build"]} | {c["pkg_TBs"]:,.1f} | {x["P"]["pkg_kW_with_base"]:,.2f} | {f(rk)} / {f(row["rack_TBs_kW_vent"])} | {f(row["x_NVL72_vent"])} | {c["yield_"]*100:.1f} % | {c["cost_per_TBs"]:,.1f} | {v["months"]} | {f(row["first_unit"])} | {row["cut_down_C"]["TBs"]:,.1f} / {row["rugged_M"]["TBs"]:,.1f} |')
# cost/supply rack economics (T3 Value and T4 Best cells)
out["_economics"]={g:[{k:r[k] for k in ("tier","cell","x_NVL72","cogs_rack","usd_per_TBs","gm_parity","months","first_unit","cap_racks_yr") if k in r} for r in CS[g]] for g in CS}
out["_upgrade_screen"]=UP
json.dump(out,open(os.path.join(H,"..","results","best_spread.json"),"w"),indent=1)
hdr="| Gen | Version | Cell | Build (base/TwinPath/latch/light/links/signal) | Package TB/s (derated) | Package kW | Rack TB/s per kW: model / with vents (A) | × VR NVL72 per kW with vents | Min yield (A) | Cost per TB/s index (A) | Months to first unit (A) | First unit | Cut-down C / rugged M TB/s |\n|"+"---|"*13
open(os.path.join(H,"..","results","best_spread.md"),"w").write(hdr+"\n"+"\n".join(md)+"\n")
print("rows",len(out))
