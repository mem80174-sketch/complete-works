#!/usr/bin/env python3
"""Section 23.18: heat reuse + outside-the-box materials screen (engineering estimate).
Prompted by the question of 16 Nov 2026 (credited verbatim in SECTION23_18.md). Every lever is an IMPLEMENTATION
OPTION, not the conception (except laser gating, Sec 23.15, which is the). Reuses prism_materials.py ladder.
ASSUMPTION tags mark guesses. Sources are listed in SECTION23_18.md."""
import json, os, sys, numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import contextlib, io
with contextlib.redirect_stdout(io.StringIO): import prism_materials as M
T=M.T; A=M.A; mm=M.mm; DT=M.DT; RTOP=M.RTOP
fam=M.fam; S3=dict; C1=M.LEV["C1 today: S3+L1+L2"]; C2=M.LEV["C2 near: S3+L4+L2"]
def ceil(cfg): return M.ceiling(cfg)
# ---------- 1. Thermoelectric generator (TEG) in the tower's heat path ----------
def eta_teg(Th,Tc,ZT=1.0,leg_frac=0.5):
    """Bi2Te3, ZT~1. Only ~half the module dT reaches the legs (PMC5503391). Returns efficiency."""
    dT=(Th-Tc)*leg_frac; Thl=Tc+(Th-Tc)*(0.5+leg_frac/2); Tcl=Thl-dT
    if dT<=0: return 0.0
    m=np.sqrt(1+ZT); return dT/Thl*(m-1)/(m+Tcl/Thl)
TEG={}
for t_um in (20,100):
    R_teg=(t_um*1e-6)/(1.5*0.5*A*1e-6)              # ASSUMPTION k=1.5 W/mK, 50 % leg fill
    for name,cfg in (("S3",S3),("C2",C2)):
        base=ceil(cfg); c=dict(cfg); c["Rtop"]=c.get("Rtop",RTOP*0.8)+R_teg; new=ceil(c)
        Rt=c["Rtop"]; q_top=DT/Rt                       # upper bound: top node at the 45 K limit
        dTt=q_top*R_teg; Tc=273.15+40; Th=Tc+dTt; e=eta_teg(Th,Tc)
        TEG[f"{t_um} um TEG on {name}"]=dict(ceiling_before=round(base,1),ceiling_after=round(new,1),
            capacity_lost_pct=round(100*(1-new/base),1),dT_TEG_K=round(dTt,1),eta_pct=round(100*e,2),recovered_W=round(e*min(q_top,new),2),
            recovered_pct_of_tower_heat=round(100*e,2))
# facility TEG on hot return water (60 C) vs 25 C ambient water
eF=eta_teg(273.15+60,273.15+25,leg_frac=0.5)
# ---------- 2. coolant temperature vs ceiling (lets the heat be reused) ----------
def ceil_at(cfg,Tcool): return ceil(cfg)*(85-Tcool)/45.0
COOL={}
for name,cfg in (("S3",S3),("C1 today",C1),("C2 near",C2)):
    COOL[name]={str(t):round(ceil_at(cfg,t),1) for t in (40,45,50,55,60,65)}
def max_cool(cfg,instack,margin=0.15):
    return round(85-45*instack/(0.85*ceil(cfg)) if margin else 0,1)
MAXC={k:{n:max_cool(c,fam[k]["instack"]) for n,c in (("S3",S3),("C1",C1),("C2",C2))} for k in ("today|P|3","2035|P|3","today|C|3")}
# ---------- 3. per-package energy budget, Gen-2 P-Prem 12 top + 8 around (Sec 23.17) ----------
r=fam["2035|P|3"]; n=20; GPU=1200
IT=GPU+n*r["instack"]+n*r["laser_W"]                              # W electrical into the package+lasers
laser=n*r["laser_W"]; opt=laser*0.15                              # WPE 15 % (simulate.py)
REUSE={}
REUSE["in-chip TEG (20 um, C2)"]=[TEG["20 um TEG on C2"]["recovered_pct_of_tower_heat"]*0.01*(n*r["instack"])/IT*100]*2
REUSE["facility TEG on 60 C return water"]=[100*eF*0.5,100*eF]     # 50-100 % of heat routed through it
REUSE["laser photon recycling (PV 50 %)"]=[100*opt*0.2*0.5/IT,100*opt*0.5*0.5/IT]   # ASSUMPTION 20-50 % of optical power is dumped
REUSE["thermophotovoltaic / radiation"]=[100*M.out["radiation_W_per_tower_eps1"]*n*0.2/IT]*2
REUSE["piezo / pyroelectric"]=[0.0,0.001]
# facility-level (savings on cooling electricity; IT power unchanged)
# ASSUMPTION: chiller-based plant uses 0.30-0.40 W of cooling power per W IT (OSTI: cooling 30-40 % of DC power vs IT 50-60 %)
REUSE["warm-water, chiller-free cooling (45 C+ loop)"]=[0.0,round(100*(1-1.1/1.5),1)]   # % of FACILITY power: PUE 1.5 chiller plant -> 1.1 (ASSUMPTION); ~0 if already at PUE 1.1
REUSE["adsorption chiller on hot GPU loop (COP 0.5-0.75)"]=[100*(GPU/IT)*0.5/5,100*(GPU/IT)*0.75/4]  # chilled water displaces chiller at COP 4-5
REUSE["district heating (offsets heating elsewhere)"]=[0.0,0.0]
LEVERS={"laser gating (project, 23.15), 10 % bursty":[49,51],"laser gating, 50 % bursty":[24,25],
        "laser wall-plug 15 -> 25 % (ASSUMPTION future lasers)":[100*laser*(1-15/25)/IT]*2}
# ---------- 4. outside-the-box materials screen ----------
# k W/mK, latent J/g, melt C, density g/cc ; src key -> SECTION23_18.md
MAT=[("Down feathers",0.025,None,None,None),("Feathers",0.034,None,None,None),("Wool",0.039,None,None,None),
 ("Cork board",0.043,None,None,None),("Leather (dry)",0.14,None,None,None),("Softwood",0.12,None,None,None),
 ("Silica aerogel sheet",0.020,None,None,None),("Obsidian",1.0,None,None,None),("Nacre (shell)",1.0,None,None,None),
 ("Spider silk (re-measured)",1.2,None,None,None),("Gypsum board",0.25,464,"90-250 (releases steam)",None),
 ("Sodium acetate trihydrate",0.5,264,58,1.45),("[REDACTED media B]",0.7,340,118,1.45),("Paraffin wax / fats",0.2,200,"tunable 40-70",0.8),
 ("Gallium",29,80,29.8,5.9),("[REDACTED media A] (LM TIM)",16.5,None,None,None),("Grease TIM (ref.)",4,None,None,None),
 ("CNT array (bonded)",None,None,None,None),("hBN",390,None,None,None),("CVD diamond",2000,None,None,None),("Cubic BAs",1300,None,None,None)]
def as_TIM(k,blt_um=50,contact=2.0):
    """replace the S3 top TIM (15 mm2K/W ~ grease 4 W/mK at 50 um + 2) with this material at 50 um bondline (+2 mm2K/W contact)."""
    rpp=(blt_um*1e-6/k)*1e6+contact; c={"Rtop":RTOP*0.8-mm(15)+mm(rpp)}; return round(ceil(c),1)
TIMC={m[0]:as_TIM(m[1]) for m in MAT if m[1]}
TIMC["CNT array (bonded)"]=round(ceil({"Rtop":RTOP*0.8-mm(15)+mm(2.0)}),1)   # 0.3-3.5 mm2K/W bonded
# insulation: GPU-to-tower shield (aerogel vs down vs cork) when beside the GPU, 1 mm gap, 12.8 mm side
SHIELD={m[0]:round(m[1]*(12.8e-3*0.775e-3)/1e-3*20,4) for m in MAT if m[0] in ("Down feathers","Cork board","Silica aerogel sheet","Wool")}  # W leaked at 20 K across 1 mm
# PCM energy per tower pocket (100 um over footprint) and seconds at +50 W
PCMJ={}
for m in MAT:
    if m[2] and m[4]: E=m[2]*m[4]*(12.8*11*0.1/1000); PCMJ[m[0]]=dict(J=round(E,2),s_at_50W=round(E/50,3),melt=m[3])
out=dict(TEG=TEG,facility_TEG_eta_pct=round(100*eF,2),coolant_ceilings=COOL,max_coolant_C_for_15pct_margin=MAXC,
 package=dict(model="Gen-2 P-Prem 12 top + 8 around",IT_W=round(IT),laser_W=round(laser),optical_W=round(opt)),
 reuse_pct_of_package_power=REUSE,power_levers_pct=LEVERS,TIM_ceiling_W=TIMC,shield_leak_W=SHIELD,PCM=PCMJ)
json.dump(out,open(os.path.join(HERE,"prism_heatreuse_results.json"),"w"),indent=1,default=float)
# ---------- chart ----------
fig,ax=plt.subplots(1,2,figsize=(14,5.2))
items=list(REUSE.items)+list(LEVERS.items)
lab=[k for k,_ in items]; lo=[v[0] for _,v in items]; hi=[v[1] for _,v in items]
col=["#c44e52"]*5+["#4c72b0"]*3+["#55a868"]*3
ax[0].barh(range(len(lab)),hi,color=col,alpha=0.35); ax[0].barh(range(len(lab)),lo,color=col)
for i,(a,b) in enumerate(zip(lo,hi)): ax[0].text(b+0.5,i,f"{a:.1f}–{b:.1f} %" if abs(b-a)>0.05 else f"{b:.2f} %",va="center",fontsize=7)
ax[0].set_yticks(range(len(lab))); ax[0].set_yticklabels(lab,fontsize=7); ax[0].invert_yaxis; ax[0].set_xlim(0,62)
ax[0].set_xlabel("Power saved, % of package power (Gen-2, 12 top + 8 around)")
ax[0].set_title("Red: turn heat into electricity · Blue: facility reuse · Green: use less power")
ks=sorted(TIMC,key=lambda k:TIMC[k]); v=[TIMC[k] for k in ks]
ax[1].barh(range(len(ks)),v,color=["#c44e52" if x<150 else "#999" if x<180 else "#55a868" for x in v]); ax[1].set_xscale("log")
ax[1].axvline(TIMC["Grease TIM (ref.)"],ls="--",c="k"); ax[1].text(TIMC["Grease TIM (ref.)"]*1.02,0.5,"today's grease",fontsize=7)
for i,x in enumerate(v): ax[1].text(x*1.05,i,f"{x:.0f} W",va="center",fontsize=7)
ax[1].set_yticks(range(len(ks))); ax[1].set_yticklabels(ks,fontsize=7)
ax[1].set_xlabel("Tower ceiling if used as the top heat-paste layer (W, log)"); ax[1].set_title("Outside-the-box materials as heat paste (50 µm)")
fig.suptitle("Fig. 20 (Sec. 23.18) — heat reuse and materials screen (engineering estimate; implementation options)",fontsize=10)
fig.tight_layout; fig.savefig(os.path.join(HERE,"fig20-heatreuse-materials.png"),dpi=130)
print(json.dumps(out,indent=1,default=float))
