#!/usr/bin/env python3
"""Section 23.16: how many prism towers ON TOP of a GPU vs AROUND it (beside, on the interposer).
Engineering estimate; implementation options, NOT the conception. Reuses the calibrated 1-D ladder
(verification/thermal2.py, combos.py, rebalance.py). Every assumption is flagged 'ASSUMPTION'.
Public inputs (opened 2026-11-16):
 - NVIDIA Blackwell datasheet: two reticle-limited dies; 8 HBM3E stacks; TDP up to 1,000 W (HGX B200) / 1,200 W (GB200).
 - TSMC via Tom's Hardware 27 Apr 2026: reticle 26x33 mm = 858 mm2; 5.5-reticle CoWoS in mass production with up to 12 HBM3E/HBM4 stacks.
 - SK hynix Hot Chips 2026 via ServeTheHome: HBM4 part 12.8 x 11 mm, 775 um Z-height.
 - DRAM case temp: 0-85 C normal, 85-95 C extended with 2x refresh (JEDEC-standard DDR4 datasheet, Digi-Key D2516AN9EXGXN).
 - Competitors (already cited in Sec 20.1): Samsung HBM4E 4 TB/s/stack, HBM4 3.3 TB/s; Chip Log: 4x zHBM ~32 TB/s vs 4x HBM4E ~13.6 TB/s."""
import json, sys, os, numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
HERE=os.path.dirname(os.path.abspath(__file__)); VER=os.path.join(HERE,"verification"); sys.path.insert(0,VER)
cwd=os.getcwd(); os.chdir(VER); import thermal2 as T; os.chdir(cwd)
DT=T.DT; RIF=T.R_IF_HB*0.70; RTOP=T.Rtop
# side-wall conductance: same calibration as combos.py (17 % lower rise, JSTS 2025)
uni=T.dist(1,0,0,0)
def ladder(q,Rif,Rtop,Rbot,g_side=0.0,gpu=None):
    """q: 17-node tower (0=base .. 16=top DRAM). gpu=(Q_gpu_W) adds node below base; Rbot then cools the GPU node."""
    q=list(q); off=0
    if gpu is not None: q=[gpu]+q; off=1
    n=len(q); G=np.zeros((n,n)); b=np.array(q,float)
    for i in range(n-1):
        g=1/(Rif+T.R_SI); G[i,i]+=g; G[i+1,i+1]+=g; G[i,i+1]-=g; G[i+1,i]-=g
    G[-1,-1]+=1/Rtop; G[0,0]+=1/Rbot
    for i in range(1+off,n): G[i,i]+=g_side/16
    return np.linalg.solve(G,b)
def _rise(gs): return ladder(uni,T.Rif_muf,RTOP,T.RBOT_1S,gs).max()
lo,hi=0,50
for _ in range(60):
    m=(lo+hi)/2
    if _rise(m)>0.83*_rise(0): lo=m
    else: hi=m
GS=m
CF={"S3":dict(Rif=RIF,Rtop=RTOP*0.8,Rbot=0.70),
    "S5":dict(Rif=RIF,Rtop=RTOP*0.65,Rbot=0.70,g_side=GS),
    "S6":dict(Rif=RIF,Rtop=RTOP*0.5,Rbot=0.70,g_side=GS),
    "P1":dict(Rif=RIF,Rtop=RTOP*0.5,Rbot=0.40,g_side=GS)}
def ceil_beside(c): return DT/ladder(uni,**CF[c]).max()
CEIL={c:round(ceil_beside(c),1) for c in CF}
fam=json.load(open(os.path.join(VER,"rebalance_results.json")))["family"]
# ---- package geometry
RET=858.0; GPU_DIES=2; DIE_MM2=800.0          # ASSUMPTION: ~800 mm2 per reticle-limited die (858 mm2 reticle max)
FP=(12.8,11.0); FP_MM2=FP[0]*FP[1]            # SK hynix HBM4 footprint
def fit(w,h,a,b): return max((w//a)*(h//b),(w//b)*(h//a))
TOP_SITES_PER_DIE=int(fit(26,33,*FP))          # geometric fit on a full 26x33 reticle die, 0 keep-out (optimistic)
TOP_SITES=GPU_DIES*TOP_SITES_PER_DIE
BEACH={"8 (B200-class, shipping)":8,"12 (TSMC 5.5-reticle CoWoS, in production)":12}
GPU_W={"Gen-1 (today)":[1000,1200],"Gen-2 (~2035)":[1200,1600]}   # Gen-2 1,600 W = ASSUMPTION (no public spec)
A_TH=T.A_MM2   # thermal model column area (121 mm2, as in Sec 23.11-23.15)
def ontop(row,c,flux):
    """tower of this model sitting on a GPU patch of flux W/mm2; bottom cold plate now under the GPU (same Rbot lever)."""
    q=T.dist(row["dram"],row["instack"]-row["dram"],0,0)
    t=ladder(q,gpu=flux*A_TH,**CF[c]); return float(t.max())
def maxflux(row,c):
    lo,hi=0.0,3.0
    if ontop(row,c,0)>DT: return 0.0
    for _ in range(50):
        m=(lo+hi)/2
        if ontop(row,c,m)<=DT: lo=m
        else: hi=m
    return lo
COMP={"8x HBM4 (Samsung 3.3 TB/s)":8*3.3,"8x HBM4E (Samsung 4 TB/s)":8*4.0,"4x zHBM (Chip Log ~32 TB/s)":32.0}
rows=[]
for gk,gname in (("today","Gen-1 (today)"),("2035","Gen-2 (~2035)")):
    for L in "CMP":
        for ti,tn in ((2,"Standard 3"),(3,"Premium")):
            r=fam[f"{gk}|{L}|{ti}"]; c=r["combo"]
            mf=maxflux(r,c); gw=GPU_W[gname]; fl=[w/(GPU_DIES*DIE_MM2) for w in gw]
            n_top=TOP_SITES if mf>=fl[0] else 0
            for nb in (8,12):
                rows.append(dict(gen=gname,line=L,tier=tn,combo=c,bits=r["bits"],TBs_tower=r["TBs"],instack=r["instack"],
                  pkg_tower=r["package"],laser=r["laser_W"],margin_beside=r["margin_pct"],ceiling_beside=r["ceiling"],
                  maxflux_ontop=round(mf,3),gpu_flux=[round(x,3) for x in fl],n_top=n_top,n_around=nb,
                  pkg_TBs=round((n_top+nb)*r["TBs"],1),
                  tower_W_total=round((n_top+nb)*r["package"],0),
                  pkg_W=[round(w+(n_top+nb)*r["package"],0) for w in gw],
                  vs_8HBM4E=round((n_top+nb)*r["TBs"]/COMP["8x HBM4E (Samsung 4 TB/s)"],2)))
# on-top: what tower power fits at a given GPU flux (S3 and P1), for the chart
FLUX=np.linspace(0,1.0,41)
def tower_cap(c,flux):
    lo,hi=0.0,400.0
    for _ in range(50):
        m=(lo+hi)/2; q=uni*m
        if ladder(q,gpu=flux*A_TH,**CF[c]).max()<=DT: lo=m
        else: hi=m
    return lo
caps={c:[tower_cap(c,f) for f in FLUX] for c in CF}
out=dict(ceilings_beside=CEIL,G_SIDE=GS,top_sites_per_die=TOP_SITES_PER_DIE,top_sites=TOP_SITES,footprint_mm=FP,
  gpu_W=GPU_W,die_mm2_assumed=DIE_MM2,competitors=COMP,rows=rows,
  gpu_only_rise_K={f:round(float(ladder(np.zeros(17),gpu=f*A_TH,**CF["P1"]).max()),1) for f in (0.3,0.625,0.75,1.0)},
  cap_at_flux={c:{str(round(f,3)):round(v,1) for f,v in zip(FLUX[::8],caps[c][::8])} for c in CF})
json.dump(out,open(os.path.join(HERE,"prism_placement_results.json"),"w"),indent=1)
# ---- chart
fig,ax=plt.subplots(1,2,figsize=(12,4.6))
for c in CF: ax[0].plot(FLUX,caps[c],label=f"{c} (beside: {CEIL[c]:.0f} W)")
for f,lab in ((1000/1600,"B200 1,000 W avg"),(1200/1600,"GB200 1,200 W avg")):
    ax[0].axvline(f,ls="--",c="grey"); ax[0].text(f+0.01,15,lab,rotation=90,fontsize=8)
for r in rows:
    if r["n_around"]==8 and r["tier"]=="Premium" and r["gen"].startswith("Gen-2"): ax[0].axhline(r["instack"],ls=":",lw=0.8,c="k")
ax[0].set_xlabel("GPU heat flux under the tower (W/mm², average)"); ax[0].set_ylabel("Max tower in-stack power at 85 °C DRAM (W)")
ax[0].set_title("ON TOP: GPU heat soaks into the tower"); ax[0].legend(fontsize=8); ax[0].set_ylim(0,300)
sel=[r for r in rows if r["n_around"]==12]
lab=[f'{r["gen"][:5]} {r["line"]} {"S3" if r["tier"]=="Standard 3" else "Pr"}' for r in sel]
ax[1].bar(range(len(sel)),[r["pkg_TBs"] for r in sel],color=["#4c72b0" if r["gen"].startswith("Gen-1") else "#dd8452" for r in sel],label="prism, 0 on top + 12 around")
ax[1].bar(range(len(sel)),[r["TBs_tower"]*8 for r in sel],color="none",edgecolor="k",hatch="//",label="prism, 8 around")
for k,(n,v) in enumerate(COMP.items()): ax[1].axhline(v,ls=["-","--",":"][k],c="green",label=n)
ax[1].set_xticks(range(len(sel))); ax[1].set_xticklabels(lab,rotation=60,fontsize=8); ax[1].set_ylabel("Package bandwidth (TB/s)")
ax[1].set_title("AROUND: beachfront-limited package bandwidth"); ax[1].legend(fontsize=7)
fig.suptitle("Fig. 18 (Sec. 23.16) — prism tower placement: on top vs around the GPU (engineering estimate)",fontsize=10)
fig.tight_layout(); fig.savefig(os.path.join(HERE,"fig18-placement-on-top-vs-around.png"),dpi=130)
print("ceilings beside",CEIL,"top sites",TOP_SITES,"GPU-only rise K (P1)",out["gpu_only_rise_K"])
for c in CF: print(c,"cap W at flux",out["cap_at_flux"][c])
for r in rows:
    if r["n_around"]==8: print(r["gen"],r["line"],r["tier"],r["combo"],"TB/s",r["TBs_tower"],"inst",r["instack"],"pkg",r["pkg_tower"],"maxflux",r["maxflux_ontop"],"ntop",r["n_top"],
        "| 8:",round(8*r["TBs_tower"],1),"TB/s",[round(w+8*r["pkg_tower"]) for w in GPU_W[r["gen"]]],"W | 12:",round(12*r["TBs_tower"],1),"TB/s",[round(w+12*r["pkg_tower"]) for w in GPU_W[r["gen"]]],"W margin",r["margin_beside"])
