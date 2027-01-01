#!/usr/bin/env python3
"""Section 23.17: materials and shapes for heat in the prism tower (engineering estimate).
Prompted by the question of 16 Nov 2026 (credited verbatim in SECTION23_17.md). Every lever here is an
IMPLEMENTATION OPTION, not the conception. Reuses the calibrated 1-D ladder of Sec 23.11-23.16
(verification/thermal2.py, prism_placement.py). Every guessed number is tagged ASSUMPTION.
Public inputs (opened 2026-11-16):
 - TSMC VLSI 2021 direct water cooling: >2.6 kW, 4.8 W/mm2, 63 C rise -> ~13 mm2K/W (doi 10.23919/vlsicircuits52068.2021.9492489; Tom's Hardware 12 Jul 2021)
 - TSMC ECTC 2024 IMC-Si: 2 kW near-full-reticle, 3.2 W/mm2, 40 C water, pump <10 W (doi 10.1109/ectc51529.2024.00164)
 - IBM Zurich: cold-plate base-to-coolant 13 mm2K/W; interlayer cooling 390 W from 1 cm2 3-tier stack at 54.7 K (ITherm 2010)
 - Microsoft 2025: in-chip microfluidics up to 3x better than cold plates, -65 % max rise
 - Panasonic PGS: 1,950 W/mK in-plane (10 um), 10-20 W/mK through-thickness
 - Element Six TM200 CVD diamond >2,000 W/mK; cubic BAs 1,000-1,300 W/mK (Science 2018)
 - [REDACTED media A] 16.5 W/mK; aerogel sheet ~0.020 W/mK (Panasonic NASBIS); He 0.15 vs air 0.026 W/mK
"""
import json, sys, os, numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
HERE=os.path.dirname(os.path.abspath(__file__)); VER=os.path.join(HERE,"verification"); sys.path.insert(0,VER)
cwd=os.getcwd(); os.chdir(VER); import thermal2 as T; os.chdir(cwd)
DT=T.DT; A=T.A_MM2; RIF=T.R_IF_HB*0.70; RTOP=T.Rtop; GS=0.36895115126429806   # GS from prism_placement_results.json
DT_GPU=65.0     # ASSUMPTION: GPU junction limit ~105 C with 40 C coolant (no public Blackwell Tj figure used)
fam=json.load(open(os.path.join(VER,"rebalance_results.json")))["family"]
def solve(q, links, sinks):
    """q: node heat (W); links: list of (i,j,R K/W); sinks: dict node->R to 40 C coolant. Returns rise (K)."""
    n=len(q); G=np.zeros((n,n))
    for i,j,R in links: g=1/R; G[i,i]+=g; G[j,j]+=g; G[i,j]-=g; G[j,i]-=g
    for i,R in sinks.items(): G[i,i]+=1/R
    return np.linalg.solve(G,np.array(q,float))
def tower(q17, Rif=RIF, Rtop=RTOP*0.8, Rbot=0.70, g_side=0.0, cav_every=0, Rcav=None, under=None):
    """17-node tower (0 base..16 top). cav_every=k: interlayer coolant cavity after every k DRAM dies (sink Rcav on both
    neighbouring dies, plus pin-fin link R). under: dict for an on-top case: {'gpuW','Rint'(intercept to coolant or None),
    'Rlink' (GPU<->intercept), 'Rlink2' (intercept<->tower base)}. Returns (max DRAM rise, GPU rise or None)."""
    q=list(q17); off=0; links=[]; sinks={}
    if under:
        q=[under["gpuW"],0.0]+q; off=2
        links+= [(0,1,under["Rlink"]),(1,2,under["Rlink2"])]
        sinks[0]=Rbot                                    # GPU keeps the bottom lever, as in Sec 23.16
        if under.get("Rint"): sinks[1]=under["Rint"]
    else:
        sinks[off]=Rbot
    R_PIN=150e-6/(148*0.30*A*1e-6)                       # ASSUMPTION: 150 um cavity, 30 % silicon pin-fin fill
    for i in range(16):
        a,b=off+i,off+i+1; R=Rif+T.R_SI
        if cav_every and i>0 and i%cav_every==0:
            R+=R_PIN; sinks[a]=1/(1/sinks.get(a,1e12)+1/(2*Rcav)); sinks[b]=1/(1/sinks.get(b,1e12)+1/(2*Rcav))
        links.append((a,b,R))
    top=off+16; sinks[top]=1/(1/sinks.get(top,1e12)+1/Rtop)
    if g_side:
        for i in range(off+1,off+17): sinks[i]=1/(1/sinks.get(i,1e12)+g_side/16)
    t=solve(q,links,sinks); dram=t[off+1:off+17].max(); base=t[off]
    return float(max(dram,base)), (float(t[0]) if under else None)
uni=T.dist(1,0,0,0)
def ceiling(cfg,q=uni): return DT/tower(q/q.sum(),**cfg)[0]
mm=lambda r_mm2: r_mm2/A                                     # mm2K/W -> K/W on the 121 mm2 column
# ---- levers (implementation options). Rtop for S3 = 0.8*RTOP = 0.397 K/W = 48 mm2K/W (TIM+lid+plate+spreader)
RCAV=60   # ASSUMPTION: 60 mm2K/W per cavity incl. coolant-heating penalty; checked against IBM 390 W/cm2 @54.7 K anchor below
DRTIM=mm(15-4)   # ASSUMPTION: grease/pad TIM ~15 mm2K/W replaced by liquid metal ~4 mm2K/W
LEV={
 "S3 (current best, 23.16)": dict(),
 "S5 (lidless top + side, 23.16)": dict(Rtop=RTOP*0.65,g_side=GS),
 "L1 liquid-metal TIM (Ga alloy)": dict(Rtop=RTOP*0.8-DRTIM),
 "L2 graphite/diamond side-wall foil": dict(g_side=2.0),           # ASSUMPTION: 25 um PGS wrap, edge contact ~10 mm2K/W -> ~2 W/K
 "L3 filled bond / thermal pillars (Rif x0.5)": dict(Rif=RIF*0.5),
 "L4 microchannels etched in top die (TSMC/Microsoft)": dict(Rtop=mm(13)),
 "L5 interlayer pin-fin cavities every 4 dies (IBM)": dict(cav_every=4,Rcav=mm(RCAV)),
 "C1 today: S3+L1+L2": dict(Rtop=RTOP*0.8-DRTIM,g_side=2.0),
 "C2 near: S3+L4+L2": dict(Rtop=mm(13),g_side=2.0),
 "C3 future: L4+L5+L3+L2": dict(Rtop=mm(13),g_side=2.0,cav_every=4,Rcav=mm(RCAV),Rif=RIF*0.5),
}
SENS={"L4 Rtop 13/20/30 mm2K/W":[ceiling(dict(Rtop=mm(x))) for x in (13,20,30)],
      "L2 g_side 1/2/3 W/K":[ceiling(dict(g_side=x)) for x in (1,2,3)],
      "L5 Rcav 25/40/60/100":[ceiling(dict(cav_every=4,Rcav=mm(x))) for x in (25,40,60,100)]}
IBM_ANCHOR_W=round(390*(A/100)*DT/54.7,0)   # IBM ITherm 2010 demo scaled to 121 mm2 and 45 K
CEIL={k:round(ceiling(v),1) for k,v in LEV.items()}
# ---- family margins with the C-combos (beside the GPU)
def margin(row,cfg):
    q=T.dist(row["dram"],row["instack"]-row["dram"],0,0); c=ceiling(cfg,q); return round(100*(1-row["instack"]/c),1), round(c,1)
FAM={}
for k in ("today|C|3","today|P|3","2035|C|3","2035|P|3","2035|P|2"):
    r=fam[k]; FAM[k]={"instack":r["instack"],"TBs":r["TBs"]}
    for name in ("S3 (current best, 23.16)","C1 today: S3+L1+L2","C2 near: S3+L4+L2","C3 future: L4+L5+L3+L2"):
        FAM[k][name]=margin(r,LEV[name])
# ---- on top of the GPU: does any combo lift the tolerated GPU flux above 0.75 W/mm2?
RL=RIF   # hybrid-bonded link
ONTOP={
 "no intercept (23.16 model), S3":       (LEV["S3 (current best, 23.16)"], dict(Rlink=RL,Rlink2=RL,Rint=None)),
 "aerogel/air-gap insulator only":       (LEV["S3 (current best, 23.16)"], dict(Rlink=RL,Rlink2=mm(100e-6/0.02*1e6)/1e0,Rint=None)),
 "intercept cooling die 13 mm2K/W + S3": (LEV["S3 (current best, 23.16)"], dict(Rlink=RL,Rlink2=RL,Rint=mm(13))),
 "intercept 25 mm2K/W + C2":             (LEV["C2 near: S3+L4+L2"], dict(Rlink=RL,Rlink2=RL,Rint=mm(25))),
 "intercept 13 + C2":                    (LEV["C2 near: S3+L4+L2"], dict(Rlink=RL,Rlink2=RL,Rint=mm(13))),
 "intercept 13 + insulating bond + C2":  (LEV["C2 near: S3+L4+L2"], dict(Rlink=RL,Rlink2=mm(20),Rint=mm(13))),  # ASSUMPTION low-k bond layer 20 mm2K/W
 "intercept 13 + C3":                    (LEV["C3 future: L4+L5+L3+L2"], dict(Rlink=RL,Rlink2=RL,Rint=mm(13))),
}
def maxflux(cfg,und,qtower):
    def ok(f):
        d,g=tower(qtower,under=dict(und,gpuW=f*A),**cfg); return d<=DT and g<=DT_GPU
    if not ok(0): return 0.0
    lo,hi=0.0,5.0
    for _ in range(50):
        m=(lo+hi)/2
        if ok(m): lo=m
        else: hi=m
    return round(lo,3)
OT={}
for name,(cfg,und) in ONTOP.items():
    OT[name]={}
    for k in ("today|C|3","today|P|3","2035|P|3"):
        r=fam[k]; q=T.dist(r["dram"],r["instack"]-r["dram"],0,0); OT[name][k]=maxflux(cfg,und,q)
    # which limit binds at 0.75 W/mm2 for Gen-1 P-Prem
    r=fam["today|P|3"]; q=T.dist(r["dram"],r["instack"]-r["dram"],0,0)
    d,g=tower(q,under=dict(und,gpuW=0.75*A),**cfg); OT[name]["at_0.75_dram_gpu_K"]=[round(d,1),round(g,1)]
# ---- package if on-top works (C2 + intercept 13): 12 on top + 8 around (Sec 23.16 geometry, optimistic fit)
PKG={}
for k,g,gw in (("today|P|3","Gen-1",1000),("2035|P|3","Gen-2",1200)):
    r=fam[k]
    for ntop in (0,4,12):
        n=ntop+8; PKG[f"{g} P-Prem {ntop} top + 8 around"]=dict(TBs=round(n*r["TBs"],1),vs_8HBM4E=round(n*r["TBs"]/32,1),
            on_package_W_no_laser=round(gw+n*r["instack"]),laser_W=round(n*r["laser_W"]),coolant_L_per_min_10K_rise=round((gw+n*r["instack"])/(4180*10)*60,1))
# ---- phase-change buffer (burst heat; ties to laser-gating bursts, Sec 23.15)
PCM={}
for name,jcm3 in (("paraffin (~200 J/g, 0.2 W/mK; too slow in-stack)",160),("low-melt metal alloy (ASSUMPTION ~300 J/cm3)",300)):
    vol_cm3=12.8*11.0*0.10/1000   # ASSUMPTION: 100 um pocket layer over full footprint (would cost stack height)
    E=jcm3*vol_cm3; PCM[name]=dict(J=round(E,1),seconds_at_50W_over=round(E/50,2))
# ---- radiation, honestly
sig=5.670e-8; rad_W=sig*(358.15**4-313.15**4)*(12.8*11e-6)
out=dict(ceilings_W=CEIL,sensitivity=SENS,family=FAM,on_top_max_flux=OT,package=PKG,pcm=PCM,
         radiation_W_per_tower_eps1=round(rad_W,3),IBM_anchor_W=IBM_ANCHOR_W,search_cap_W_per_mm2=5.0,DT_GPU_assumed=DT_GPU,
         notes="1-D ladder, uniform flux, no hotspots, no coolant heating along channels, no pressure-drop/pump/leak model.")
json.dump(out,open(os.path.join(HERE,"prism_materials_results.json"),"w"),indent=1)
# ---- chart
fig,ax=plt.subplots(1,2,figsize=(13,5))
ks=list(CEIL); ax[0].barh(range(len(ks)),[CEIL[k] for k in ks],color=["#999"]*2+["#4c72b0"]*5+["#dd8452"]*3)
for i,k in enumerate(ks): ax[0].text(CEIL[k]+3,i,f"{CEIL[k]:.0f} W",va="center",fontsize=8)
ax[0].set_xlim(0,760); ax[0].set_yticks(range(len(ks))); ax[0].set_yticklabels(ks,fontsize=8); ax[0].invert_yaxis()
ax[0].axvline(IBM_ANCHOR_W,ls=":",c="k"); ax[0].text(IBM_ANCHOR_W+5,0.2,"IBM demo level (scaled)",fontsize=7)
ax[0].set_xlabel("Per-tower in-stack ceiling at 85 °C DRAM (W)"); ax[0].set_title("Beside the GPU: materials & shapes")
names=list(OT); vals=[OT[n]["today|P|3"] for n in names]
ax[1].barh(range(len(names)),vals,color=["#c44e52" if v<0.75 else "#55a868" for v in vals])
ax[1].axvline(0.625,ls="--",c="grey"); ax[1].axvline(0.75,ls="--",c="k"); ax[1].text(0.76,len(names)-0.6,"GB200 avg 0.75",fontsize=8)
for i,v in enumerate(vals): ax[1].text(v+0.02,i,(f"≥{v:.1f} (capped)" if v>=4.99 else f"{v:.2f}"),va="center",fontsize=8)
ax[1].set_yticks(range(len(names))); ax[1].set_yticklabels(names,fontsize=8); ax[1].invert_yaxis()
ax[1].set_xlabel("Max GPU W/mm² under a Gen-1 P-Premium tower\n(DRAM ≤85 °C, GPU ≤105 °C assumed)")
ax[1].set_title("On top of the GPU: needs a cooling layer in between")
fig.suptitle("Fig. 19 (Sec. 23.17) — materials and shapes for prism tower heat (engineering estimate; implementation options)",fontsize=10)
fig.tight_layout(); fig.savefig(os.path.join(HERE,"fig19-materials.png"),dpi=130)
print(json.dumps({k:out[k] for k in ("ceilings_W","IBM_anchor_W","sensitivity","on_top_max_flux","family","package","pcm","radiation_W_per_tower_eps1")},indent=1))
