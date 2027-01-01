# -*- coding: utf-8 -*-
"""Component-level derating (closed-form, the saved paper values). Worst / mid / best for each. Writes results/der_comp.json"""
import json, math, os, sys
from math import comb
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import der_params as DP
SIG=5.670374419e-8
OUT={}
# --- 1. Radiator (K29 / PPA-5): paper 960 m2/MW at 45 C loop, two-sided; backed-out paper flux 1,041 W/m2 (eps 0.9 two-sided, 0 K sink, fin eff 1)
def rad_area(T_loop_C,eps,fin,sink_frac,dT_K):
    T=T_loop_C+273.15-dT_K; flux=2*eps*SIG*T**4*fin*(1-sink_frac); return 1e6/flux
paper=rad_area(45,0.90,1.0,0.0,0.0)
R={"paper":dict(eps=0.90,fin=1.0,sink=0.0,dT=0.0),"worst":dict(eps=0.80,fin=0.85,sink=0.10,dT=5.0),"mid":dict(eps=0.86,fin=0.92,sink=0.04,dT=3.0),"best":dict(eps=0.92,fin=1.0,sink=0.0,dT=0.0)}
OUT["radiator"]={k:dict(v,area_m2_per_MW=round(rad_area(45,v["eps"],v["fin"],v["sink"],v["dT"]),0)) for k,v in R.items}
OUT["radiator"]["saved_paper_area"]=960; OUT["radiator"]["saved_plain_panel_area"]=1605
OUT["radiator"]["note"]="Saved 960 m2/MW matches eps 0.9 two-sided, 0 K sink (formula gives %d). Aging (UV, contamination) raises absorptivity and lowers emissivity; end-of-life emissivity 0.8 is an assumption (A). The plain-panel comparison is scaled by the same factors for emissivity and temperature only; sun load on the unshaded panel is not re-modelled."%round(paper)
# --- 2. Spare lanes (K31, the pick A6): probability a tower is fully repaired, binomial
def p_ok(N,p,s):
    k=int(s*N); lg=math.lgamma; return min(1.0,sum(math.exp(lg(N+1)-lg(i+1)-lg(N-i+1)+i*math.log(p)+(N-i)*math.log(1-p)) for i in range(0,k+1)))
PL={"worst":0.04,"mid":0.01,"best":0.001}
rows=[]
for N in (1080,16384):
    for s in (0.0,0.05,0.20):
        rows.append(dict(lanes=N,spare=s,**{c:round(p_ok(N,p,s),4) for c,p in PL.items}))
OUT["spare_lanes"]=dict(rows=rows,defect_per_lane=PL,note="Per-lane defect probability after test is an assumption (A). Spares assumed perfectly re-routable. Without spares a tower with any dead lane is lost or binned down.")
# --- 3. Optical loss to laser power (K05, K06): laser W scales as 10^(dB/10) at fixed received power
OUT["optical"]={c:dict(added_dB=DP.CASE["loss_db"][c],laser_power_x=round(10**(DP.CASE["loss_db"][c]/10),3)) for c in ("worst","mid","best")}
# --- 4. Yield and cost per good TB/s (saved yields (A), public HBM3E 12-high 70-80%)
Y={"Gen-2 Best T4 best-in-slot":0.638,"Gen-2 cheapest T4":0.878,"Gen-1 cheapest T1":0.965}
fac={"worst":0.80,"mid":0.95,"best":1.03}
OUT["yield"]={k:{c:dict(yield_=round(min(0.99,y*f),3),cost_x=round(y/min(0.99,y*f),3)) for c,f in fac.items} for k,y in Y.items}
OUT["yield"]["note"]="Saved yields are assumptions (A) from the tier table. Public: 12-high HBM3E stacks about 70% (Micron) to 80% (SK hynix); a reported hybrid-bonded 16-high HBM4 prototype about 10% (Samsung). Case factors on the saved yields are assumptions (A). Cost per good TB/s rises as 1/yield; the per-kW edge is unaffected."
# --- 5. Pump: electrical power vs efficiency, Murray manifold counter (hydraulic power share of manifold)
hyd=2.5   # W hydraulic available when 10 W electrical cap at eta 0.25 (the saved pump sweep)
OUT["pump"]=dict(eta_rows=[dict(eta=e,hydraulic_W_at_10W_elec=round(10*e,2)) for e in (0.25,0.4,0.6)],
 murray_ratio="12 to 42x lower manifold pressure drop vs uniform tree, 8 to 28x vs parallel (nature sim B1); manifold share of total pressure drop is not measured here (A)",
 counter_rows=[dict(manifold_share=s,hydraulic_power_falls_to=round(1-s*(1-1/12),3)) for s in (0.3,0.5,0.7)])
# --- 6. Commercial yardstick (public): NVIDIA Vera Rubin NVL72 1,400 TB/s; 227 kW MaxP, 187 kW MaxQ, 156 kW MaxLPS; sustained HBM bandwidth 85-93% of peak
CM={"datasheet_MaxP":1400/227,"datasheet_MaxQ":1400/187,"sustained85_MaxP":1400*0.85/227,"sustained93_MaxP":1400*0.93/227,"sustained85_MaxQ":1400*0.85/187,"sustained93_MaxQ":1400*0.93/187}
OUT["commercial"]={k:round(v,2) for k,v in CM.items}
OUT["commercial"]["cases"]=dict(his_edge_baseline=round(1400/227,3),commercial_strongest=round(1400*0.93/187,3),commercial_weakest=round(1400*0.85/227,3))
json.dump(OUT,open(os.path.join(HERE,"results/der_comp.json"),"w"),indent=1)
print(json.dumps(OUT["radiator"],indent=0)[:600]); print(OUT["commercial"]); print(OUT["spare_lanes"]["rows"][:3])
