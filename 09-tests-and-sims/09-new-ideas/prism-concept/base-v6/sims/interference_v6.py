#!/usr/bin/env python3
"""base-v6 light interference / crosstalk check (project, 16 Nov 2026 : "").
Every embodiment of choices 1-5 is checked. All parameters are ASSUMPTIONS (A:) from typical published ranges, not measurements.
Targets (A): each in-band (same-wavelength) crosstalk term <= -30 dB; total inter-channel (WDM) crosstalk <= -25 dB per receiver;
light reflected back into any laser <= -40 dB after isolation; total crosstalk power penalty <= 1.0 dB (half of the 2.0 dB link margin),
pre-FEC BER 1e-12 at the latch input. Fix-check: start from a plain implementation, add mitigations (implementation options) until every embodiment passes."""
import json,math,os
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","results")
dB=lambda x:10*math.log10(max(x,1e-300)); lin=lambda d:10**(d/10)
T_INBAND=-30; T_WDM=-25; T_REFL=-40; T_PP=1.0
def pp_inband(x): return -dB(1-2*math.sqrt(x)) if 2*math.sqrt(x)<1 else 99      # worst-case same-wavelength (beat) penalty
def pp_oob(x): return -dB(1-x)                                                  # inter-channel (filtered, incoherent) penalty
# --- A: waveguide platforms. coupling kappa(gap)=k0*exp(-gap/g) [1/mm]; XT=sin^2(kappa*L)
PLAT={"B2":dict(name="glass ion-exchange waveguides",k0=2.0,g_um=3.0,w_um=6.0,L_mm=100,pitch0_um=25,cross_dB=-45,n_cross=0),
      "B1":dict(name="large silicon light interposer (Si/SiN)",k0=100.0,g_um=0.25,w_um=0.8,L_mm=100,pitch0_um=3.0,cross_dB=-40,n_cross=20),
      "B0opt":dict(name="CoWoS-L light bridges (Si)",k0=100.0,g_um=0.25,w_um=0.5,L_mm=10,pitch0_um=2.0,cross_dB=-40,n_cross=4)}
def adj_xt(p,pitch_um,trench=False,interleave=False):
    gap=pitch_um-p["w_um"]; k=p["k0"]*math.exp(-gap/p["g_um"])*(0.1 if trench else 1.0)   # A: trench cuts coupling 10x
    x=2*math.sin(min(k*p["L_mm"],math.pi/2))**2                                            # two neighbours
    return x*(lin(-35) if interleave else 1.0)                                             # A: neighbours on alternate comb lines -> demux rejects 35 dB
# --- A: WDM. adjacent / non-adjacent isolation of the receive demux
WDM={"ring1_100G":dict(adj=-25,non=-35,spacing_GHz=100),"ring2_100G":dict(adj=-35,non=-45,spacing_GHz=100),"ring2_200G":dict(adj=-40,non=-50,spacing_GHz=200)}
def wdm_xt(f,n): w=WDM[f]; return 2*lin(w["adj"])+max(0,n-3)*lin(w["non"])
# --- A: TwinPath short/long merge. Path-select extinction ER; comb line linewidth; path difference
def twinpath(tp,er_dB,dual_input,dL_mm=1.9,linewidth_Hz=1e6,ng=1.5):
    Lc_m=3e8/(math.pi*ng*linewidth_Hz)                      # Lorentzian coherence length
    coherent=dL_mm/1000<Lc_m; phase_rms=math.sqrt(2*math.pi*linewidth_Hz*dL_mm/1000*ng/3e8)
    leak=lin(-er_dB); merges={"lane":1,"tile":1,"lane+tile":2}[tp]     # lane: merge at tile edge; tile: merge in tile; both: base merge + tile merge if paths re-merge
    if dual_input: x=leak*lin(-20)                           # A: short path -> set input, long path -> reset input of the latch; no optical merge, 20 dB detector-to-detector isolation
    else: x=leak*merges
    return dict(coherence_length_m=round(Lc_m,1),path_diff_mm=dL_mm,coherent=coherent,phase_noise_rad=round(phase_rms,5),merges=0 if dual_input else merges,xt=x,
                pp=pp_inband(x) if coherent else pp_oob(x))
# --- A: back-reflections (dB per event) and isolators
def refl(light,apc,terminated,iso_dB):
    ev={"fibre_attach":-35 if not apc else -60,"vertical_couplers":-25,"connectors":-35 if not apc else -60,"unused_twinpath_port":-14 if not terminated else -45}  # -14 dB = open cleaved end
    n={"shelf":dict(fibre_attach=2,vertical_couplers=2,connectors=4,unused_twinpath_port=1),"tray":dict(fibre_attach=1,vertical_couplers=2,connectors=1,unused_twinpath_port=1),
       "tray+backup":dict(fibre_attach=1,vertical_couplers=2,connectors=1,unused_twinpath_port=1)}[light]
    rt_loss={"fibre_attach":2*1.0,"vertical_couplers":2*2.5,"connectors":2*0.5,"unused_twinpath_port":2*4.0}   # A: round-trip loss back to laser (dB)
    tot=sum(n[k]*lin(ev[k]-rt_loss[k]) for k in n)
    return dict(at_laser_dB=round(dB(tot)-iso_dB,1),iso_dB=iso_dB)
def backup_leak(switch_iso_dB,warm_standby): return lin(-switch_iso_dB) if warm_standby else 0.0     # backup comb leaking into tray lanes (different laser, in-band)
def det_xt(pitch_um,shield): base={40:-35,30:-30,20:-25}[pitch_um]; return lin(base-(10 if shield else 0))   # A: stray light between latch photodiodes on a tile
HUB_BUS=dict(dedicated_wavelength_outside_comb=True,filter_dB=-35)
def evaluate(emb,M):
    p=PLAT[emb["base"]]; pitch=M["wg_pitch"][emb["base"]]
    x_adj=adj_xt(p,pitch,M["trench"],M["interleave"]); x_cross=p["n_cross"]*lin(p["cross_dB"]) if not M["multilayer"] else min(p["n_cross"],4)*lin(p["cross_dB"])
    tp=twinpath(emb["tp"],M["er_dB"],M["dual_input"]); x_det=det_xt(emb["ep_pitch"],M["shield"])
    x_bk=backup_leak(M["switch_iso_dB"],emb["light"]=="tray+backup"); n_ch=emb["n_ch"]; x_w=wdm_xt(M["wdm"],n_ch)
    x_hub=lin(HUB_BUS["filter_dB"]) if emb["latch"]=="hub" and not M["hub_bus_dedicated"] else (lin(-50) if emb["latch"]=="hub" else 0)
    x_tap=lin(-30) if emb["latch"]=="both" else 0.0          # A: TX-side latch read-back tap (1 % tap, -30 dB back into lane)
    iso=M["iso_shelf"] if emb["light"]=="shelf" else M["iso_tray"]
    r=refl(emb["light"],M["apc"],M["terminate"],iso)
    inband=dict(adjacent_waveguide=x_adj,crossings=x_cross,twinpath_merge=tp["xt"],detector_stray=x_det,backup_leak=x_bk,hub_bus=x_hub,tx_latch_tap=x_tap)
    if not M["interleave"]: pass
    x_in_tot=sum(inband.values)
    pp=pp_inband(x_in_tot)+pp_oob(x_w)
    fails=[k for k,v in inband.items if v>0 and dB(v)>T_INBAND]
    if dB(x_w)>T_WDM: fails.append("wdm_total")
    if r["at_laser_dB"]>T_REFL: fails.append("back_reflection")
    if emb["links"]=="fibre_gated":
        x_fw=wdm_xt(M["wdm"],64); mpi=lin((-60 if M["apc"] else -35)*2)          # fibre: same demux, multipath interference from two connector reflections
        if dB(x_fw)>T_WDM: fails.append("fibre_wdm")
        if dB(mpi)>T_INBAND: fails.append("fibre_mpi")
    if pp>T_PP: fails.append("total_penalty")
    return dict(inband_dB={k:(round(dB(v),1) if v>0 else None) for k,v in inband.items},inband_total_dB=round(dB(x_in_tot),1),wdm_total_dB=round(dB(x_w),1),
                back_reflection_at_laser_dB=r["at_laser_dB"],twinpath=dict(tp,xt=None),penalty_dB=round(pp,2),margin_left_dB=round(2.0-pp-0.5,2),fails=fails,ok=not fails)
EMB=[]
for b in PLAT:
    for tp in ("lane","tile","lane+tile"):
        for la in ("rx","both","hub"):
            for light in ("shelf","tray","tray+backup"):
                for link,nch in (("fibre_gated",64),("package_only",64)):     # base always runs 64 comb lines; fibre_gated adds the lanes on fibre (checked below); package-only uses standard optics outside (to its own standard)
                    for ep in (40,30,20):
                        EMB.append(dict(base=b,tp=tp,latch=la,light=light,links=link,n_ch=nch,ep_pitch=ep))
M0=dict(wg_pitch={"B2":25,"B1":3.0,"B0opt":2.0},trench=False,interleave=False,multilayer=False,er_dB=20,dual_input=False,shield=False,switch_iso_dB=20,
        wdm="ring1_100G",apc=False,terminate=False,iso_shelf=30,iso_tray=0,hub_bus_dedicated=False)
FIXES=[("terminate unused short/long ports with absorbers",dict(terminate=True)),
       ("angled (APC) fibre attach and connectors",dict(apc=True)),
       ("isolator in each tray comb module (A: 25 dB micro-optic)",dict(iso_tray=25)),
       ("second-order ring demux (adjacent -35 dB)",dict(wdm="ring2_100G")),
       ("dual-input latch: short path -> set, long path -> reset (no optical merge)",dict(dual_input=True)),
       ("path-select extinction >= 25 dB",dict(er_dB=25)),
       ("wider waveguide pitch (glass 32 um, Si 4 um, bridge 3 um)",dict(wg_pitch={"B2":32,"B1":4.0,"B0opt":3.0})),
       ("neighbouring lanes on alternate comb lines (wavelength interleave)",dict(interleave=True)),
       ("deep trench / metal shield between latch photodiodes",dict(shield=True)),
       ("break-before-make backup switch, >= 30 dB off-isolation",dict(switch_iso_dB=30)),
       ("multilayer routing, <= 4 crossings per lane",dict(multilayer=True)),
       ("hub activity signal on its own wavelength outside the comb",dict(hub_bus_dedicated=True)),
       ("200 GHz grid with second-order rings",dict(wdm="ring2_200G")),
       ("trenches between glass waveguides",dict(trench=True))]
def run_all(M):
    R=[evaluate(e,M) for e in EMB]; return R,sum(not r["ok"] for r in R),sum(len(r["fails"]) for r in R)+sum(min(r["penalty_dB"],99) for r in R)/1000
if __name__=="__main__":
    M=dict(M0); R,nf,sc=run_all(M); loop=[("plain implementation",nf,sorted({f for r in R for f in r["fails"]}))]
    for name,mv in FIXES:                                   # add a mitigation only if it reduces failures; stop when all pass
        if nf==0: break
        M2=dict(M,**mv); R2,nf2,sc2=run_all(M2)
        if sc2<sc-1e-9: M,R,nf,sc=M2,R2,nf2,sc2; loop.append(("+ "+name,nf,sorted({f for r in R for f in r["fails"]})))
        else: loop.append(("x "+name+" (no change, not needed)",nf2,None))
    worst=max(R,key=lambda r:r["penalty_dB"]); wi=R.index(worst)
    summary={}
    for e,r in zip(EMB,R):
        for key in ("base","tp","latch","light","links"):
            s=summary.setdefault(key,{}).setdefault(e[key],dict(n=0,ok=0,worst_pp=0,worst_inband=-99,worst_wdm=-99,worst_refl=-99))
            s["n"]+=1; s["ok"]+=r["ok"]; s["worst_pp"]=max(s["worst_pp"],r["penalty_dB"]); s["worst_inband"]=max(s["worst_inband"],r["inband_total_dB"])
            s["worst_wdm"]=max(s["worst_wdm"],r["wdm_total_dB"]); s["worst_refl"]=max(s["worst_refl"],r["back_reflection_at_laser_dB"])
    pref=[r for e,r in zip(EMB,R) if e["base"]=="B2" and e["tp"]=="lane+tile" and e["latch"]=="hub" and e["light"]=="tray+backup" and e["links"]=="fibre_gated"]
    out=dict(targets=dict(inband_dB=T_INBAND,wdm_total_dB=T_WDM,reflection_at_laser_dB=T_REFL,total_penalty_dB=T_PP,ber="1e-12 pre-FEC"),
             n_embodiment_combos=len(EMB),loop=loop,final_mitigations=M,failures_left=nf,worst=dict(emb=EMB[wi],res=worst),summary=summary,
             preferred_rows={f"ep {e}um":r for e,r in zip((40,30,20),pref)},
             twinpath_physics=twinpath("lane+tile",M["er_dB"],False))
    json.dump(out,open(os.path.join(OUT,"interference_v6.json"),"w"),indent=1,default=str)
    for l in loop: print(l)
    print("failures left",nf,"worst",EMB[wi],worst["penalty_dB"],worst["fails"])
    for k,v in summary.items: print(k,v)
    print("preferred:",{k:(v["penalty_dB"],v["inband_total_dB"],v["wdm_total_dB"],v["back_reflection_at_laser_dB"]) for k,v in out["preferred_rows"].items})
