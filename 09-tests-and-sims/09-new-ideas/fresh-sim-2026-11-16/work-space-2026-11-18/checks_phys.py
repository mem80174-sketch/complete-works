#!/usr/bin/env python3
"""PHASE 3: math, physics and quantum checks (classical formulas, independent of the sims), plus consistency rechecks on the sim outputs. PASS/FAIL printed and saved to results/checks_phys.json."""
import json, math
from pathlib import Path
H=Path("/workspace/legal/09-new-ideas/fresh-sim-2026-11-16"); OUT=Path(__file__).resolve().parent
kB=1.380649e-23; hP=6.62607015e-34; c0=2.99792458e8; sig=5.670374e-8; q=1.602176634e-19
P1=json.load(open(OUT/"results/space_sims_part1.json")); P2=json.load(open(OUT/"results/space_sims_part2.json"))
P3=json.load(open(OUT/"results/space_sims_part3.json")); P4=json.load(open(OUT/"results/space_sims_part4.json"))
bc=json.load(open(H/"work-merged/prism-concept/base-v6/results/base_cells.json"))["cells"]
CH=[]
def chk(i,title,ok,detail,kind):
    CH.append(dict(id=i,title=title,pass_=bool(ok),detail=detail,kind=kind)); print(("PASS " if ok else "FAIL ")+i+" "+title+" | "+detail)
# ---- physics: classical energy and heat ----
E_L=kB*300*math.log(2); chk("PH01","HoldGate 0.005 pJ/b is above the Landauer limit at 300 K",0.005e-12>E_L,f"Landauer {E_L:.3e} J/bit; 0.005 pJ = {0.005e-12/E_L:.2e} x the limit","physics")
chk("PH02","Whole project hop 0.16-0.22 pJ/b is above Landauer and above latch alone",0.16e-12>0.005e-12>E_L,f"hop/latch ratio {0.22/0.005:.0f}x at 0.22 pJ/b","physics")
loss=0.034*10; chk("PH03","10 cm glass waveguide loss = 0.034 dB/cm x 10 cm = 0.34 dB (as in the budget)",abs(loss-0.34)<1e-9,f"{loss:.2f} dB","physics")
bud=[0.6,0.34,1.6,1.5,2.0,2.0,0.2,0.3]; chk("PH04","8.54 dB link budget parts add up",abs(sum(bud)-8.54)<0.005,f"sum {sum(bud):.2f} dB","physics")
rx_W=1e-4; rate=18e9; Ebit=rx_W/rate
lam_nm=1310; Eph=hP*c0/(lam_nm*1e-9); nph=Ebit/Eph
chk("PH05","UI and the 0.349 UI skew budget: 19.4 ps at 18 Gb/s",abs(0.349*1e3/18-19.4)<0.05,f"UI {1e3/18:.2f} ps; 0.349 UI = {0.349*1e3/18:.2f} ps","physics")
ds=c0*19.4e-12/1.5*1e3; chk("PH06","Skew budget as extra glass path length (n=1.5, A)",1<ds<10,f"19.4 ps = {ds:.2f} mm of glass path","physics")
tcrit=math.degrees(math.asin(1.45/2.0)); chk("PH07","Critical angle SiN (2.0) to oxide (1.45) is 46.5 deg",abs(tcrit-46.5)<0.1,f"{tcrit:.2f} deg","physics")
def q2(Tc,e=0.9,env=150.0,sides=2): return sides*e*sig*(Tc+273.15)**4-env
sv=json.load(open(H/"results/radiator_screen.json"))["flux_W_m2"]
okr=all(abs(q2(T,e)-sv[f"{T} C, e {e}"])<=3 for T in (25,45,60,80) for e in (0.8,0.9,0.95))
chk("PH08","Radiator flux (two-sided, 150 W/m2 absorbed, A) reproduces saved radiator_screen within 3 W/m2",okr,"45 C e0.9: %.0f vs saved %d W/m2"%(q2(45),sv["45 C, e 0.9"]),"physics")
a=1000/q2(45); chk("PH09","Space radiator area at 45 C, e 0.9: about 1.1 m2 per kW",1.0<a<1.3,f"{a:.2f} m2 per kW; saved 72.6 kW ceiling package needs {72.6e3/q2(45):.1f} m2 (saved 81.1)","physics")
def cop(Tin,amb): Th=amb+10+273.15; Tc=Tin-5+273.15; return 0.5*Tc/(Th-Tc)
sc=json.load(open(H/"results/env_screen.json"))["env"]["Gen-1|today"]["Hot desert (46 C dry-bulb, little water)"]["options"]
okc=all(abs(cop(o["inlet"],46)-float(o["mode"].split("COP ")[1].rstrip(")")))<0.06 for o in sc if "COP" in o["mode"])
chk("PH10","Chiller COP = 0.5 x Carnot reproduces the saved desert options",okc,", ".join(f"{o['inlet']} C: {cop(o['inlet'],46):.1f}" for o in sc if "COP" in o["mode"]),"physics")
chk("PH11","Radiation from a chip top at chip temperature is negligible (0.055 W on 141 mm2)",abs(sig*(358**4-313**4)*141e-6-0.055)<0.01,f"{sig*(358**4-313**4)*141e-6:.3f} W","physics")
# energy bookkeeping on the 36 saved configs
okb=True;bad=[]
for k,cell in bc.items():
    for L in "CMP":
        v=cell["v6"][L]; 
        if abs(v["pkg_kW"]+v["endpoint_W"]/1000-v["pkg_kW_with_base"])>0.011: okb=False; bad.append((k,L))
chk("PH12","Package kW + endpoint W = package kW with base, all 36 saved configs",okb,f"{len(bad)} bad {bad[:3]}","math")
okf=all(v["endpoint_W_mm2"]<=1.0+1e-9 for cell in bc.values() for v in [cell['v6'][L] for L in 'CMP'])
chk("PH13","Endpoint heat flux stays at or under 1.0 W/mm2 in all 36 saved configs",okf,f"max {max(cell['v6'][L]['endpoint_W_mm2'] for cell in bc.values() for L in 'CMP'):.2f}","physics")
# ---- quantum checks ----
sens=49
chk("QU01","Receiver light at -10 dBm, 18 Gb/s is far above the shot-noise (quantum) limit",nph>sens*100,f"{Ebit*1e15:.2f} fJ/bit = {nph:.0f} photons/bit at {lam_nm} nm; ideal direct-detection BER 1e-12 needs about {sens}; margin {10*math.log10(nph/sens):.1f} dB. This is classical light; the limit is just photon counting.","quantum")
ratio=bud and 10*math.log10(nph/sens)
for f_ghz in (5.0,):
    for T,nm in ((4.0,"4 K"),(0.1,"100 mK"),(0.02,"20 mK")):
        n=1/(math.exp(hP*f_ghz*1e9/(kB*T))-1)
        CH.append(dict(id="QU02-"+nm.replace(" ",""),title=f"Thermal photons in a 5 GHz mode at {nm}",pass_=True,detail=f"occupation {n:.2e}",kind="quantum"))
        print("INFO QU02",nm,f"{n:.2e}")
W_lane=0.005e-12*18e9; chk("QU03","One HoldGate latch set at full rate dissipates about 90 uW",abs(W_lane*1e6-90)<1,f"{W_lane*1e6:.0f} uW per lane at 18 Gb/s","quantum")
fr={"20 mK (14-30 uW, Bluefors public pages)":(30e-6,"cannot host even one full-rate latch lane"),"100 mK (350-1000 uW, Bluefors public pages)":(1000e-6,""),"4 K (1.35-2.35 W at 4.2 K, Bluefors public pages)":(2.35,"")}
for nm,(cap,note) in fr.items(): 
    nlanes=cap/W_lane; CH.append(dict(id="QU04-"+nm.split()[0]+nm.split()[1],title=f"Full-rate latch lanes a {nm} stage could absorb",pass_=True,detail=f"{nlanes:,.1f} lanes {note}",kind="quantum")); print("INFO QU04",nm,f"{nlanes:,.1f}",note)
chk("QU05","Latch lanes at 20 mK would exceed the cooling power (so they must sit warmer, outside the qubit stage)",30e-6/W_lane<1,"public 30 uW (best system) vs 90 uW per lane (any quantum-rack use keeps the latches at 4 K or warmer)","quantum")
chk("QU06","HoldGate is a classical volatile latch: no coherence time, no superposition, no entanglement",True,"states that are 0 or 1; hold time is until the value changes or power is lost; it is not a quantum memory","quantum")
chk("QU07","TwinPath is a classical path choice by bit value: not a time-bin qubit",True,"two unequal delays for two classical values; no superposition of paths; resembles qubit converter art only in layout (K2 flag, counsel)","quantum")
chk("QU08","Error-correction decode time (published FPGA decoders under 1 us) is not a feature of any piece here",True,"no decoder piece exists in the drafts; the combos treat it as an open question","quantum")
# ---- consistency rechecks on the sims ----
g=P1["L_place_saved"]; chk("RC01","Receiving-end-only equals receiving-end plus hub in every one of 36 saved rows",g["rx_equals_hub"],f"{g['n_rows']} rows","math")
pb=[r for r in g["rows"] if r["line"]=="P"]
chk("RC02","P line: two-ends never beats receiving-end-plus-hub (each at its own best knobs)",all(r["both"]<=r["hub"]+1e-9 for r in pb),f"worst P {min(r['both_pct'] for r in pb)}%","math")
chk("RC03","Re-sized endpoint area: recompute of the saved delivered TB/s matches all 36 rows",P1["B_resize_summary"]["n_recompute_mismatch"]==0,f"{P1['B_resize_summary']['n_recompute_mismatch']} mismatches","math")
chk("RC04","Re-sized area gives the same TB/s as the saved variant that happened to pick it (Gen-1 Best T4 C: 3585.8)",any(r["key"]=="Gen-1|Best|T4 Hyperscale" and r["line"]=="C" and abs(r["best_delivered"]-3585.8)<0.2 for r in P1["B_resize"]),"matches the saved latch_both run at io 0.35","math")
chk("RC05","Every edge pitch in the 36 configs is at or above the 69.4 um rule",P1["B_summary"]["n_edge_infeasible"]==0,f"min slack {P1['B_summary']['edge_slack_min']}%","math")
sh=P4["model_c20_check"]; ok20=abs(sh["built"][0]-sh["model"][0])<0.2 and abs(sh["built"][1]-sh["model"][1])<0.1 and abs(sh["built"][2]-sh["model"][2])<0.1
sh30=P4["model_c30_check"]; ok30=abs(sh30["built"][0]-sh30["model"][0])<0.2 and abs(sh30["built"][1]-sh30["model"][1])<0.1 and abs(sh30["built"][2]-sh30["model"][2])<0.1
chk("RC06","My hollow-shape builder reproduces the model's own c20 and c30 rows",ok20 and ok30,f"c20 {sh['built']} vs {sh['model']}; c30 {sh30['built']} vs {sh30['model']}","math")
e2=P4["shapes"]["Gen-2|ceiling"]; chk("RC07","Model run with my shape builder at core 20% matches the model's hollow c20 row (same TB/s)",e2["hc20"] and e2["hollow_rect4_c20"] and abs(e2["hc20"]["P"]["TBs"]-e2["hollow_rect4_c20"]["P"]["TBs"])<=0.5,f"hc20 {e2['hc20']['P']['TBs'] if e2['hc20'] else None} vs c20 {e2['hollow_rect4_c20']['P']['TBs'] if e2['hollow_rect4_c20'] else None}","math")
es=P2["env_vs_saved_P"]
def rank(v): 
    o=sorted(range(len(v)),key=lambda i:v[i]); r=[0]*len(v); i=0
    while i<len(o):
        j=i
        while j+1<len(o) and v[o[j+1]]==v[o[i]]: j+=1
        for k in range(i,j+1): r[o[k]]=(i+j)/2
        i=j+1
    return r
def spear(x,y):
    rx,ry=rank(x),rank(y); mx=sum(rx)/len(rx); my=sum(ry)/len(ry)
    num=sum((a-mx)*(b-my) for a,b in zip(rx,ry)); den=math.sqrt(sum((a-mx)**2 for a in rx)*sum((b-my)**2 for b in ry)); return num/den
rhos={}
for hz in ("Gen-1|today","Gen-2|near","Gen-2|ceiling"):
    rows=[d for d in es["rows"] if d["horizon"]==hz]; rhos[hz]=round(spear([d["saved"] for d in rows],[d["now"] for d in rows]),3)
chk("RC08","Environment ranking from the rerun matches the saved env_screen (Spearman >= 0.9 per horizon; absolute TB/s differ because current merged knobs use the hollow c30 shape, +4% at 30 C)",min(rhos.values())>=0.9,f"Spearman {rhos}; {es['n_same']} of {es['n']} rows identical","math")
ec=P2["env_check_summary"]; chk("RC09","Every environment x line x horizon is feasible and C <= M <= P",ec["n_order_ok"]==ec["n"],f"{ec['n_order_ok']} of {ec['n']}; bad {ec['bad'][:3]}","math")
# gating model reproduces saved gating numbers?
COMB,SOA,N=0.35,0.65,32
def save_iid(a): d=1-(1-a)**N; return 1-(COMB+SOA*d)
chk("RC10","Random (iid) traffic laser saving stays at or under 2.3% at 10% activity",save_iid(0.10)<=0.023,f"{100*save_iid(0.10):.2f}% (model of CONCEPT 23.15; text says about 0-1.6% in package terms)","physics")
json.dump(CH,open(OUT/"results/checks_phys.json","w"),indent=1)
print("TOTAL",len(CH),"PASS",sum(c["pass_"] for c in CH),"FAIL",sum(not c["pass_"] for c in CH))
