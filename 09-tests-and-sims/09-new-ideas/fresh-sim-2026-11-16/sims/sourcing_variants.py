#!/usr/bin/env python3
"""Racks are power-limited (1 MW), so rack $ per TB/s scales with the inverse of TB/s per kW. Sourcing / materials / cost-cap variants per tier (project 11:50 PM). Reads RNG-fixed cost_supply (via best_spread_rngfix.json),
us_supply.json (all-US costs, months, yield) and abundant_screen.json. New assumptions (A) are listed in A below.
Writes ../results/sourcing_variants.json and .md"""
import os,json
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(H,"..","results")
E=json.load(open(os.path.join(R,os.environ.get("SPREAD","best_spread_rngfix.json"))))["_economics"]; US=json.load(open(os.path.join(R,"us_supply.json"))); AB=json.load(open(os.path.join(R,"abundant_screen.json")))
A=dict(global_saving=(0.01,0.03),          # (A) global commodity sourcing saves 5-15 % on the 20 % subsystem share = 1-3 % of COGS
       abundant_cost=(0.00,0.02),          # (A) Si power stages / ferrite motors / Al-dielectric mirrors / Si faces: 0-2 % COGS
       start="2026-11")
def add_months(m):
    y,mo=map(int,A["start"].split("-")); t=y*12+mo-1+m; return f"{t//12}-{t%12+1:02d}"
TIER_US={("Gen-1","Cheapest/fastest"):"Cheapest/fastest",("Gen-1","In-between 1"):"In-between 1",("Gen-1","Best-in-slot"):"Best-in-slot"}
rows=[]; md=["| Gen | Tier | Cell | Variant | Rack COGS $M | $ per TB/s | × VR NVL72 per kW | Min yield | Months / first unit | Supply risk (A) |","|"+"---|"*10]
ab={"Gen-1":AB["Gen-1|today|shelf + Si detectors 0.5 A/W"]["TBs"]/AB["Gen-1|today|design"]["TBs"],
    "Gen-2":AB["Gen-2|ceiling|shelf + Si detectors 0.5 A/W"]["TBs"]/AB["Gen-2|ceiling|design"]["TBs"]}
abkW={g:(AB[f"{k}|shelf + Si detectors 0.5 A/W"]["wall_kW_with_Si_VR_and_ferrite"]/AB[f"{k}|design"]["wall_kW"]) for g,k in (("Gen-1","Gen-1|today"),("Gen-2","Gen-2|ceiling"))}
for gen,lst in E.items():
    for r in lst:
        cell=r["cell"].split("|",1)[1]; u=[t for t in US["tiers"] if t["gen"]==gen and t["tier"]==r["tier"] and t["cell"]==cell][0]
        c0=r["cogs_rack"]; p0=r["usd_per_TBs"]; x0=r["x_NVL72"]; y0=u["yield_mixed"]; m0=r["months"]
        V=[("US + allies (design chain: US, Japan, Korea, Taiwan, NL)",c0,p0,x0,f"{y0*100:.1f} %",f"{m0} / {r['first_unit']}","Medium: Taiwan packaging/logic concentration, Korean HBM, Japanese ABF/T-glass; Ga/In/Ge raw from China (suspension ends 27 Nov 2026); SG/MY assembly now needs BIS licences"),
           ("US-only (secrecy-capable)",u["us_cogs_rack_M"],[round(p0[0]*u["us_cogs_rack_M"][0]/c0[0]),round(p0[1]*u["us_cogs_rack_M"][1]/c0[1])],x0,f"{u['yield_us'][1]*100:.1f}–{u['yield_us'][0]*100:.1f} %",f"{u['months_us']} / {add_months(u['months_us'])}",
            f"Low geopolitical, High schedule: waits for US HBM (~2029), no US ABF film/T-glass/InP wafers/Ga/In/EUV tools (10 gaps); stress cost ${u['us_cogs_stress_M']}M"),
           ("Global (allies + rest of world for raw materials and commodity parts only)",[round(c0[0]*(1-A["global_saving"][1]),2),round(c0[1]*(1-A["global_saving"][0]),2)],[round(p0[0]*(1-A["global_saving"][1])),round(p0[1]*(1-A["global_saving"][0]))],x0,f"{y0*100:.1f} %",f"{m0} / {r['first_unit']}",
            "High: export controls forbid making or shipping these chips/tech in D:5 countries; China export bans on Ga/Ge/Sb; tariffs (232/301). Final assembly must stay US/allied"),
           ("Abundant, practical (Si power stages instead of GaN, ferrite/induction motors, Al or dielectric mirrors, Si prism faces; Ge and InP bought only from allied sources)",[round(c0[0]*(1+A["abundant_cost"][0]),2),round(c0[1]*(1+A["abundant_cost"][1]),2)],
            [round(p0[0]*1.0163),round(p0[1]*(1+A["abundant_cost"][1])*1.0163)],round(x0/1.0163,1),f"{y0*100:.1f} %",f"{m0} / {r['first_unit']}","Low-medium: no Ga or rare earths; Ge from Belgium/Canada/Germany, InP wafers from Japan; HBM/ABF as design chain"),
           ("Abundant, strict (also no Ge: all-Si detectors 0.5 A/W; lasers concentrated on a shelf) -> better as a later-gen / fallback",[round(c0[0]*(1+A["abundant_cost"][0]),2),round(c0[1]*(1+A["abundant_cost"][1]),2)],
            [round(p0[0]*abkW[gen]/ab[gen]),round(p0[1]*(1+A["abundant_cost"][1])*abkW[gen]/ab[gen])],round(x0*ab[gen]/abkW[gen],1),f"{y0*100:.1f} %",f"{m0} / {r['first_unit']}","Lowest materials risk; costs speed and power (see ratios)")]
        for v in V:
            rows.append(dict(gen=gen,tier=r["tier"],cell=cell,variant=v[0],cogs_rack_M=v[1],usd_per_TBs=v[2],x_VR=v[3],yield_=v[4],months_first=v[5],risk=v[6]))
            f=lambda z:f"{z[0]}–{z[1]}" if isinstance(z,list) else str(z)
            md.append(f"| {gen} | {r['tier']} | {cell} | {v[0]} | {f(v[1])} | {f(v[2])} | {v[3]}× | {v[4]} | {v[5]} | {v[6]} |")
json.dump(dict(assumptions=A,abundant_TBs_ratio=ab,abundant_kW_ratio=abkW,rows=rows),open(os.path.join(R,"sourcing_variants.json"),"w"),indent=1)
open(os.path.join(R,"sourcing_variants.md"),"w").write("\n".join(md)+"\n"); print("\n".join(md))
