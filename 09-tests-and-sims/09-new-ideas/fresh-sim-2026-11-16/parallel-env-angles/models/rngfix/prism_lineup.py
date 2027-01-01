#!/usr/bin/env python3
"""Section 23.19: package lineup - Value (fastest-for-cheapest, buildable soonest) / Middle / Best-in-slot x C<M<P, Gen-1 & Gen-2.
Requested by project 16 Nov 2026 (credited verbatim in SECTION23_19.md). Built on the inventions (prism split, top latch,
per-layer colour, hybrid shaft-to-edge route, laser gating). Cooling, materials, counts, laser parts = IMPLEMENTATION OPTIONS.
Reuses verification/maxw.py (link + heat), gating.py (save_frac), prism_materials.py (C1/C2/C3 ceilings, on-top intercept).
ASSUMPTION tags mark guesses."""
import json, os, sys, math, contextlib, io
HERE=os.path.dirname(os.path.abspath(__file__)); VER=os.path.join(HERE,"verification"); sys.path.insert(0,VER); sys.path.insert(0,HERE)
cwd=os.getcwd(); os.chdir(VER)
with contextlib.redirect_stdout(io.StringIO()):
    import maxw as MW, redesign as R, simulate as S, thermal2 as T, gating as G
os.chdir(cwd)
with contextlib.redirect_stdout(io.StringIO()): import prism_materials as M
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt, numpy as np
CF={"S3":dict(),"C1":M.LEV["C1 today: S3+L1+L2"],"C2":M.LEV["C2 near: S3+L4+L2"],"C3":M.LEV["C3 future: L4+L5+L3+L2"]}
_fam=json.load(open(os.path.join(VER,"rebalance_results.json")))["family"]
MIN_PITCH=min(float(v["edge_pitch_um"]) for v in _fam.values())   # ASSUMPTION: never go below the tightest edge pitch already in the headline family
E={"Gen-1":2.72,"Gen-2":R.D_ROAD}; GPU={"Gen-1":1000,"Gen-2":1200}; GPU_FLUX={"Gen-1":1000/1600,"Gen-2":1200/1600}
def ev(t,w,cool,gen,stacks=12,wpe=0.15):
    S.P["aging_temp_margin"]=2.0; L=R.link(t,w,"BF",stacks=stacks); S.P["aging_temp_margin"]=1.0
    rate=R.RATES[t]; tb=w*rate*1e9; opt_in=L["laser_opt_W"]*10**(-0.7)
    Pd=E[gen]*1e-12*tb; Ptop=R.E_LATCH*1e-12*tb+R.CLK_W_PER_KBIT*w/1024
    q=T.dist(Pd,Ptop,0,opt_in); c=M.ceiling(CF[cool],q); P=float(q.sum())
    laser=L["laser_W"]*0.15/wpe; tx=R.E_TX_BASE*R.ACT*1e-12*tb
    wg=math.ceil(L["lanes"]/32); pitch=44000/wg
    ok=P<=0.85*c and L["link"]=="feasible" and pitch>=MIN_PITCH
    return dict(line=t,bits=w,rate=rate,TBs=round(w*rate/8000,2),cool=cool,instack=round(P,1),ceiling=round(c,1),margin_pct=round(100*(1-P/c),1),
                laser_W=round(laser,1),offstack_tx_W=round(tx,1),worst_dBm=L["worst_dBm"],link=L["link"],edge_pitch_um=round(pitch,1),ok=bool(ok),q=q)
def max_width(t,cool,gen,start):
    best=None; w=start
    while True:
        x=ev(t,w,cool,gen)
        if x["ok"]: best=w; w+=512
        else: break
        if w>40000: break
    return best
LEVELS={
 "Value":  dict(desc="fastest for cheapest: shipping parts only",ladder=["S3","C1"],around=8,top={"C":0,"M":0,"P":0},wpe=0.15,intercept=None,build="today",cost="low"),
 "Middle": dict(desc="near-term: top-die microchannels, 12-site package",ladder=["S3","C1","C2"],around=12,top={"C":0,"M":0,"P":0},wpe=0.15,intercept=None,build="near-term",cost="medium"),
 "Best":   dict(desc="best in slot: interlayer cavities + towers on top over a cooling die",ladder=["C2","C3"],around=12,top={"C":4,"M":8,"P":12},wpe=0.25,intercept=M.mm(13),build="research",cost="high"),
}
def ontop_margin(x,gen,cool,Rint):
    """margin of an on-top tower over the intercept cooling die at the GPU's average flux (no hotspots)."""
    q=x["q"]; f=GPU_FLUX[gen]; und=dict(Rlink=M.RIF,Rlink2=M.RIF,Rint=Rint,gpuW=f*M.A)
    lo,hi=0.0,10.0
    for _ in range(40):
        m=(lo+hi)/2; d,g=M.tower(q*m,under=und,**CF[cool])
        if d<=M.DT and g<=M.DT_GPU: lo=m
        else: hi=m
    return round(100*(1-1/lo),1) if lo>0 else -100.0
rows=[]
for gen in ("Gen-1","Gen-2"):
    start={"Gen-1":2048,"Gen-2":10240}[gen]
    for lv,L in LEVELS.items():
        best_cool=L["ladder"][-1]
        wp=max_width("P",best_cool,gen,start)                       # Private: best cooling of the level, widest feasible
        while not any(ev("M",wp-512,c,gen)["ok"] for c in L["ladder"]):   # Military (+20 % spare lanes) must also fit the pitch/heat rules
            wp-=512
        widths={"P":wp,"M":wp-512,"C":wp-1024}                      # keep C<M<P on bits (and rates 16<17<18 keep TB/s order)
        for t in "CMP":
            x=None
            lad=[best_cool] if t=="P" else L["ladder"]               # Private always gets the level's best cooling
            for cool in lad:                                         # C/M: cheapest cooling on the level's ladder that keeps >=15 %
                y=ev(t,widths[t],cool,gen,stacks=150,wpe=L["wpe"])
                x=y
                if y["ok"] and y["margin_pct"]>=15: break
            n_top=L["top"][t]; n=L["around"]+n_top
            mt=ontop_margin(x,gen,x["cool"],L["intercept"]) if n_top else None
            gb=G.save_frac(0.10,"bursty")[0]; gm=G.save_frac(0.50,"bursty")[0]
            tower_W=x["instack"]+x["offstack_tx_W"]
            pkg_nolaser=GPU[gen]+n*tower_W; las=n*x["laser_W"]
            rows.append(dict(gen=gen,level=lv,line={"C":"Commercial","M":"Military","P":"Private"}[t],bits=x["bits"],rate=x["rate"],TBs_tower=x["TBs"],
                cool=x["cool"],n_around=L["around"],n_top=n_top,intercept_die=bool(n_top),pkg_TBs=round(n*x["TBs"],1),vs_8xHBM4E=round(n*x["TBs"]/32,1),
                margin_beside_pct=x["margin_pct"],margin_ontop_pct=mt,ceiling_W=x["ceiling"],instack_W=x["instack"],edge_pitch_um=x["edge_pitch_um"],worst_dBm=x["worst_dBm"],
                link=x["link"],laser_wpe=L["wpe"],pkg_W_no_laser=round(pkg_nolaser),laser_W=round(las),pkg_W_with_laser=round(pkg_nolaser+las),
                pkg_W_gated_10pct=round(pkg_nolaser+las*(1-gb)),pkg_W_gated_50pct=round(pkg_nolaser+las*(1-gm)),
                TBs_per_kW_gated50=round(n*x["TBs"]/((pkg_nolaser+las*(1-gm))/1000),1),
                max_coolant_C=round(85-45*x["instack"]/(0.85*x["ceiling"]),1),build=L["build"],cost=L["cost"]+(" (lowest in level)" if t=="C" else " (highest in level)" if t=="P" else "")))
# checks
chk={}
for gen in ("Gen-1","Gen-2"):
    for lv in LEVELS:
        r={x["line"][0]:x for x in rows if x["gen"]==gen and x["level"]==lv}
        chk[f"{gen}|{lv}"]=dict(order_bits=r["C"]["bits"]<r["M"]["bits"]<r["P"]["bits"],order_TBs=r["C"]["pkg_TBs"]<r["M"]["pkg_TBs"]<r["P"]["pkg_TBs"],
            margins_ge15=all(x["margin_beside_pct"]>=15 and (x["margin_ontop_pct"] is None or x["margin_ontop_pct"]>=15) for x in r.values()),
            links=all(x["link"]=="feasible" for x in r.values()),pitch_ok=all(x["edge_pitch_um"]>=MIN_PITCH for x in r.values()))
    for t in "CMP":
        s=[x for x in rows if x["gen"]==gen and x["line"][0]==t]; s={x["level"]:x for x in s}
        chk[f"{gen}|{t}|levels"]=s["Value"]["pkg_TBs"]<s["Middle"]["pkg_TBs"]<s["Best"]["pkg_TBs"]
out=dict(assumptions=dict(min_edge_pitch_um=MIN_PITCH,gpu_W=GPU,gpu_flux=GPU_FLUX,gating="10 % / 50 % activity, bursty (gating.py save_frac)",
   best_laser_wpe="25 % (ASSUMPTION future lasers; others 15 %)",hbm4e_8x_TBs=32,margin_rule=">=15 % beside and on top",
   width_rule="Private = widest feasible on the level's best cooling; M = P-512, C = P-1024; Private always gets the level best cooling; C/M get the cheapest on the level ladder that keeps >=15 %"),
   rows=rows,checks=chk)
json.dump(out,open(os.path.join(HERE,"prism_lineup.json"),"w"),indent=1)
# chart
fig,ax=plt.subplots(1,2,figsize=(14,5))
for k,gen in enumerate(("Gen-1","Gen-2")):
    a=ax[k]; s=[x for x in rows if x["gen"]==gen]; xs=np.arange(3)
    for j,(ln,col) in enumerate((("Commercial","#4c72b0"),("Military","#999999"),("Private","#dd8452"))):
        v=[next(x for x in s if x["level"]==lv and x["line"]==ln) for lv in LEVELS]
        a.bar(xs+(j-1)*0.27,[x["pkg_TBs"] for x in v],0.27,color=col,label=ln)
        for i,x in enumerate(v): a.text(i+(j-1)*0.27,x["pkg_TBs"]*1.01,f'{x["pkg_TBs"]:.0f}\n{x["pkg_W_gated_50pct"]/1000:.1f}kW',ha="center",fontsize=6)
    a.axhline(32,ls="--",c="green"); a.text(-0.4,34,"8× HBM4E / 4× zHBM ≈ 32 TB/s",fontsize=7,color="green")
    a.set_xticks(xs); a.set_xticklabels([f"{lv}\n({LEVELS[lv]['build']})" for lv in LEVELS]); a.set_ylabel("Package TB/s"); a.set_title(f"{gen}: TB/s and package kW (gated, 50 % activity, incl. laser)"); a.legend(fontsize=7)
fig.suptitle("Fig. 21 (Sec. 23.19) — prism package lineup, C < M < P (engineering estimate; implementation options on the inventions)",fontsize=10)
fig.tight_layout(); fig.savefig(os.path.join(HERE,"fig21-lineup.png"),dpi=130)
for x in rows: print(x["gen"],x["level"],x["line"][0],x["bits"],x["cool"],f'{x["n_top"]}+{x["n_around"]}',x["pkg_TBs"],x["vs_8xHBM4E"],"m",x["margin_beside_pct"],x["margin_ontop_pct"],"W",x["pkg_W_no_laser"],x["laser_W"],x["pkg_W_with_laser"],x["pkg_W_gated_10pct"],x["pkg_W_gated_50pct"],"pitch",x["edge_pitch_um"],x["worst_dBm"],"Tc",x["max_coolant_C"],"TB/kW",x["TBs_per_kW_gated50"])
print(json.dumps(chk))
