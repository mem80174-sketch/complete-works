#!/usr/bin/env python3
"""base-v6 (project, 16 Nov 2026 4:17/4:20/): the BASE (interposer + package substrate), the BOARD/module, the TRAY/node and the RACK,
all using the methods: TwinPath (value-dependent short/long optical paths, common value on the short path), HoldGate (latch holds until
the value changes), latch-driven laser gating (light only on change), latch/activity-signal-driven power + cooling.
Everything else is an IMPLEMENTATION OPTION or ASSUMPTION (labelled A: in comments). Sourced anchors in SRC.
Reuses gpu-v5 -> ceiling-v4 -> v3 sandboxed models READ-ONLY (exec of code text; no writes outside base-v6/results).
Fix noted: the v3/v4 ev() cache key omits GPU watts, so gpu-v5 T4 Gen-1 Value reused T3 GPU watts. Here the cache is cleared per cell.
Choices pass (16 Nov 2026, 5:23-): the six design choices, each claimed as all listed embodiments. Run `python3 base_v6.py <variant>`
(pref | base_B1 | base_B0opt | tp_lane | tp_tile | latch_rx | latch_both). pref writes results/base_cells.json + board_tray_rack.json; others write
results/variants/. Fix in this pass: base-hop laser watts (GPU<->around-tower traffic) were never charged; now added to the off-package laser load."""
import os, sys, json, math, copy, time
H=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(H,"..","results")
G5=os.path.abspath(os.path.join(H,"..","..","gpu-v5","sims","gpu_v5.py"))
g={"__file__":G5,"__name__":"g5"}; exec(compile(open(G5).read().split('if __name__=="__main__":')[0],G5,"exec"),g)
V5=json.load(open(os.path.join(os.path.dirname(G5),"..","results","gpu_v5.json"))); SV=V5["gpu_best"]
gm50=g["gm50"]
SRC=dict(
 cowos="TSMC 3dfabric.tsmc.com CoWoS page: CoWoS-S up to 3.3x reticle (~2,700 mm2); CoWoS-L 3.5x in volume since 2024; LSI bridges, eDTC. Tom's Hardware (TSMC NA Symposium 2026): 5.5x reticle in mass production, up to 12 HBM3E/HBM4, yields >98 % (TSMC claim); 9.5x in 2027 needs 120x150 mm substrate; >14x with 24 HBM5E by 2029. TSMC AI IVR: 5x vertical power density vs board PMIC (EE Times 2025).",
 ucie="UCIe-A spec targets 165-1,317 GB/s/mm shoreline, 0.25-0.3 pJ/b, ~2 mm reach; UCIe-S 25 mm, 0.5 pJ/b (SNIA SDC 2024, HOTI 2025 slides). Measured: 0.29 pJ/b 5.27 Tb/s/mm on CoWoS (ISSCC 2025 / JSSC 2026). HBM IO ~0.9 pJ/b (HBM3 measured, HOTI 2025 slides).",
 lightmatter="Lightmatter Passage M1000: 4,000 mm2 photonic interposer, 114.6 Tb/s, 2.3 pJ/b incl. laser, 256 fibres, >1.5 kW delivery, 1.47 W/mm2 thermal test, >2.5 A/mm2 through TSVs (lightmatter.com, Tom's Hardware). Passage link 4.6 pJ/b wall incl. SerDes.",
 celestial="Celestial AI (Marvell, Feb 2026) Photonic Fabric: photonics in 2.5D CoWoS interposer (OMIB bridge), EAMs, laser 0.7 pJ/b + electronics 2.4 pJ/b (Hot Chips 2025).",
 glass="Intel glass core: ~10x via density (100 um TGV vs 325 um organic PTH), ~50 % less pattern distortion (company claims); ECTC 2026: 510x515 mm panel with EMIB bridges and optical waveguides. OSAT measured 30-40 % lower warpage. Glass CTE tunable ~3-10 ppm/K vs Si 2.6. Absolics Covington GA 12,000 m2/yr, mass-production samples Q1 2026, final qualification; industry yield view 75-85 % (Tom's Hardware, silicontosoftware.com, digitaltoday 2026).",
 glass_wg="Corning Ag ion-exchange glass waveguides 0.034 dB/cm, stable 5 yr at 85 C (ECTC 2024); glass CPO coupling ~0.5-0.65 dB (JSTQE 2023).",
 cooling="TSMC IMC-Si (ECTC 2024): 2 kW at 3.2 W/mm2, hotspots 14.6 W/mm2; TSMC direct-to-silicon cooler on CoWoS (2025) >2.6 kW.",
 cpo="NVIDIA: 1.6T pluggable ~30 W (~19 pJ/b) vs CPO ~9 W (~5.6 pJ/b), 3.5x (NVIDIA tech blog, LightCounting 2025).",
 rack="NVIDIA Vera Rubin NVL72 datasheet (Oct 2026): 72 GPUs, 1,400 TB/s HBM4, 216 TB/s NVLink, 227 kW MaxP, 45 C inlet; Rubin GPU 19.2 TB/s, NVLink 3 TB/s (datasheet; blog says 3.6 TB/s bidirectional). 800 VDC: +5 % end-to-end efficiency, 64:1 LLC 800->12 V next to the GPU, 26 % less area, Kyber 576 GPUs / 18 blades per chassis (NVIDIA blogs).",
 oam="OCP OAM v2.0: 170x102 mm, 48/54 V, ~1 kW TDP; OAM v1.0 700 W at 48 V (opencompute.org).")
# ---------------- 0. the six base-v6 choices (5:23/5:24/5:25/, 16 Nov 2026; log: ../../IDEA-PRISM-OPTICAL-STACK.md) ----------------
# Each choice is claimed as ALL listed embodiments; the sims run the PREFERRED version and the alternatives as embodiment rows.
# Every number below that is not sourced is an ASSUMPTION (A:) or an IMPLEMENTATION OPTION, not a measurement.
VARIANTS={  # name -> (base, twinpath, latch)
 "pref":        dict(base="B2",tp="lane+tile",latch="hub"),        # preferred: glass core, TwinPath every lane AND in tiles, receiving-end latches + hub tile
 "base_B1":     dict(base="B1",tp="lane+tile",latch="hub"),        # alt (1): one large silicon light interposer
 "base_B0opt":  dict(base="B0opt",tp="lane+tile",latch="hub"),     # alt (1): CoWoS-L + light bridges
 "tp_lane":     dict(base="B2",tp="lane",latch="hub"),             # alt (2): TwinPath on base lanes only
 "tp_tile":     dict(base="B2",tp="tile",latch="hub"),             # alt (2): TwinPath inside endpoint tiles only
 "latch_rx":    dict(base="B2",tp="lane+tile",latch="rx"),         # alt (3): receiving end only, no hub
 "latch_both":  dict(base="B2",tp="lane+tile",latch="both"),       # alt (3): both ends of each lane, no hub
}
CFG=dict(VARIANTS["pref"])
BASEV={  # A: per-base-variant parameters (sites limit, I/O area options, which base moves exist, loss budget pieces)
 "B2":   dict(sites={"T1 Edge":4,"T2 Workstation":8,"T3 Datacentre":16,"T4 Hyperscale":24},fio=[0.15,0.25,0.35,0.50],glass_attach=True,twosided=True,
              attach_dB=0.6,wg_dB=0.034*10,label="glass core + silicon light tiles + glass waveguides (PREFERRED)"),
 "B1":   dict(sites={"T1 Edge":4,"T2 Workstation":8,"T3 Datacentre":16,"T4 Hyperscale":16},fio=[0.15,0.25,0.35,0.50],glass_attach=False,twosided=True,
              attach_dB=1.5,wg_dB=0.5*10,label="one large silicon light interposer (A: stitched, max 16 sites; A: 0.5 dB/cm Si/SiN routing, 1.5 dB attach)"),
 "B0opt":dict(sites={"T1 Edge":4,"T2 Workstation":6,"T3 Datacentre":12,"T4 Hyperscale":16},fio=[0.15],glass_attach=False,twosided=False,
              attach_dB=1.5,wg_dB=1.0,label="CoWoS-L + light bridges (A: edge-band tiles only, 15 % I/O area; organic substrate, no base microchannels; 1 dB bridge routing)")}
REDRIVE=0.02      # A: pJ/b electrical re-drive on the tile from the receiver to the GPU micro-bump when light stops at the tile edge (TwinPath lane-only)
TILE_PS=0.05      # A: extra path-select stage inside the tile when the base lane is plain (TwinPath tile-only) = E_TX_BASE x ACT
TILE_dB=0.3       # A: in-tile waveguide + coupler loss when the short/long paths continue inside the tile to the latch
LONG_dB=0.2       # A: extra loss of the long path (charged on the laser budget, laser sized for the worse path)
HUB_W={"T1 Edge":0.5,"T2 Workstation":0.5,"T3 Datacentre":2.0,"T4 Hyperscale":2.0}   # A: hub tile watts (counts latch changes, sends activity signal)
PRED_MARGIN=0.10  # A (from ceiling-v4 S2): predictive VR/coolant from the latch activity signal lets tower margin go 15 % -> 10 %; only with the hub tile
def tp_extra(tp=None): return {"lane":REDRIVE,"tile":TILE_PS,"lane+tile":0.0}[tp or CFG["tp"]]
def ep_extra(): return tp_extra()+(0.005 if CFG["latch"]=="both" else 0.0)
def loss_budget(base=None,tp=None):
    b=BASEV[base or CFG["base"]]; tp=tp or CFG["tp"]
    return b["attach_dB"]+b["wg_dB"]+2*0.8+1.5+2.0+2.0+(LONG_dB if "lane" in tp else 0)+(TILE_dB if "tile" in tp else 0)
# ---------------- 1. BASE: intrinsic options ----------------
TIER_GPU_MM2={"T1 Edge":200,"T2 Workstation":750,"T3 Datacentre":1600,"T4 Hyperscale":3200}   # A: die area class (Blackwell = 2 reticle dies; T4 = 4 dies)
TIER_PKG_MM={"T1 Edge":(40,40),"T2 Workstation":(70,70),"T3 Datacentre":(120,150),"T4 Hyperscale":(150,180)}  # A: T3 = TSMC 2027 9.5x substrate
STD_SITES={"T1 Edge":2,"T2 Workstation":4,"T3 Datacentre":12,"T4 Hyperscale":12}              # electrical shoreline-limited (TSMC 12 stacks 2026)
V6_SITES={"T1 Edge":4,"T2 Workstation":8,"T3 Datacentre":16,"T4 Hyperscale":24}               # A: optical reach -> area-limited (24 = TSMC 2029 HBM5E count)
E_SITE_TBs=11*1.317                                                                              # electrical cap per site: 11 mm edge x UCIe-A top spec
def link_pJ(h, gate=True, base=None, tp=None, latch=None):
    """project base hop (TwinPath lane, HoldGate latch at receiver, latch-gated laser) - all ASSUMPTIONS except where sourced."""
    tx=g["R"].E_TX_BASE*g["R"].ACT; latch=g["R"].E_LATCH*(2 if (latch or CFG['latch'])=='both' else 1); tpx=tp_extra(tp); clk={"today":0.03,"near":0.02,"ceiling":0.01}[h]   # A: forwarded clock
    tune={"today":0.05,"near":0.03,"ceiling":0.01}[h]            # A: ring/EAM tuning on comb-locked grid
    loss_dB=loss_budget(base,tp)                                  # attach + routing + 2 vertical couplers + path-select + mux/demux + margin (+ long path, in-tile) (A)
    rate=18e9; rx_W=1e-4                                          # A: HoldGate latch input -10 dBm at 18 Gb/s (bench target)
    laser=rx_W*10**(loss_dB/10)/rate/0.30*1e12                    # pJ/b wall at 30 % WPE comb shelf
    return dict(tx=tx,latch=latch,clk=clk,tune=tune,laser=round(laser,3),loss_dB=round(loss_dB,2),
                tile_extra=tpx,total=round(tx+latch+clk+tune+tpx+laser*((1-gm50) if gate else 1),3),total_ungated=round(tx+latch+clk+tune+tpx+laser,3))
def yield_(A_mm2,D0): return math.exp(-D0*A_mm2/100)
BASE_OPTIONS={
 "B0 standard CoWoS-L (Si LSI bridges + RDL + organic substrate)":dict(reach_mm=2,pJ=0.9+0.3,site_TBs=E_SITE_TBs,cte=15,warp_rel=1.0,
     yield_note="TSMC claims >98 % (5.5x, 2026)",fibre_attach_dB=None),
 "B1 one large silicon photonic interposer (Passage-class)":dict(reach_mm=100,pJ=2.3,site_TBs=None,cte=2.6,warp_rel=0.9,
     yield_model=yield_(4000,0.05),yield_note="A: D0 0.05/cm2 on 4,000 mm2 active Si, before redundancy/stitch repair",fibre_attach_dB=1.5),
 "B2 glass core + small Si photonic endpoint tiles + ion-exchange glass waveguides (hybrid)":dict(reach_mm=150,pJ=None,site_TBs=None,cte=3.5,warp_rel=0.65,
     yield_model=0.80*yield_(50,0.05)**0,yield_note="glass panel 75-85 % (industry view) x KGD-tested tiles (A: 97.5 % each, screened before attach)",fibre_attach_dB=0.6)}
def endpoint_cap_TBs(tier,pitch_um,f_io,rate,spare=0.0):
    lanes=TIER_GPU_MM2[tier]*f_io/(pitch_um/1000)**2; return lanes*(1-spare)*rate/8000
EP_PJ={"today":0.005+0.03+0.05,"near":0.005+0.02+0.03,"ceiling":0.005+0.01+0.01}   # GPU-side endpoint energy (latch+clock+tuning), A
HZ={("Gen-1","Value"):"today",("Gen-1","Middle"):"near",("Gen-1","Best"):"ceiling",("Gen-2","Value"):"near",("Gen-2","Middle"):"near",("Gen-2","Best"):"ceiling"}
PITCH={"today":[40],"near":[40,30],"ceiling":[40,30,20]}; FIO=[0.15,0.25,0.35,0.50]; EP_FLUX_MAX=1.0   # A: W/mm2 limit for the endpoint layer under the GPU
# ---------------- 2. package cells: v5 recheck vs standard base vs v6 base ----------------
_RUN={}
def run(gen,lv,tier,extra,cap_minus=0.0):
    key=(gen,lv,tier,tuple(sorted((k,str(v)) for k,v in extra.items())),round(cap_minus,3))
    if key not in _RUN: _RUN[key]=_run(gen,lv,tier,extra,cap_minus)
    return _RUN[key]
def _run(gen,lv,tier,extra,cap_minus=0.0):
    T=g["TIERS"][tier]; gW=T["gpu"]*(1-SV["total"]); g["GPU"][gen]=gW; g["GPU_FLUX"][gen]=gW/1600; g["_C"].clear()
    cap=g["T4CAP"][lv] if tier=="T4 Hyperscale" else T["cap"]
    K=g["knobs"](gen,lv,tier,extra); f=g["family"](gen,K,None if cap is None else max(0.1,cap-cap_minus)*1000)
    return K,f,gW,cap
def pk(f,t): x=f[t]; return dict(bits=x["bits"],rate=x["rate"],n=x["n"],TBs=round(x["n"]*x["TBs"],1),per_tower=round(x["TBs"],2),pkg_kW=round(x["pkg_W"]/1000,2),wall_kW=round(x["wall_W"]/1000,2),margin=x["margin"])
def base_check(tier,h,K,f,ep):
    """Around-tower traffic must fit the GPU-side endpoint layer; endpoint watts and heat flux checked. ep=(pitch,f_io)."""
    out={}
    for t in "CMP":
        x=pk(f,t); around=min(K["around"],x["n"]); tb_around=around*x["per_tower"]
        # A (implementation option): fuse-binning of endpoints C 80 % / M 90 % / P 100 %; spare lanes (M 20 %, C/P 5 %) are EXTRA area, not capacity
        cap=endpoint_cap_TBs(tier,ep[0],ep[1],x["rate"])*{"C":0.80,"M":0.90,"P":1.0}[t]
        carried=min(tb_around,cap)                                   # FIX (choices pass): endpoints burn power only on traffic they carry
        W=carried*8e12*(EP_PJ[h]+ep_extra())*1e-12+(HUB_W[tier] if CFG['latch']=='hub' else 0.0); flux=W/(TIER_GPU_MM2[tier]*ep[1])
        bl=carried*8e12*link_pJ(h)['laser']*(1-gm50)*1e-12      # base-hop laser watts, off-package (shelf/tray); FIX: was not charged anywhere before
        eff=min(x["TBs"],x["TBs"]-tb_around+min(tb_around,cap)) if flux<=EP_FLUX_MAX else x["TBs"]-tb_around   # flux fail -> around traffic lost
        out[t]=dict(x,around_TBs=round(tb_around,1),endpoint_cap_TBs=round(cap,1),endpoint_W=round(W),endpoint_W_mm2=round(flux,2),delivered_TBs=round(eff,1),
                    pkg_kW_with_base=round(x["pkg_kW"]+W/1000,2),base_laser_kW=round(bl/1000,3))
    out["order_ok"]=out["C"]["delivered_TBs"]<out["M"]["delivered_TBs"]<out["P"]["delivered_TBs"]
    return out
def std_base(tier,f,K,cap=None):
    o={}
    for t in "CMP":
        x=pk(f,t); around=min(K["around"],x["n"],STD_SITES[tier]); top=x["n"]-min(K["around"],x["n"])
        tb=around*min(x["per_tower"],E_SITE_TBs)+top*x["per_tower"]; ioW=around*min(x["per_tower"],E_SITE_TBs)*8e12*0.9e-12
        if cap is not None and x["pkg_kW"]+ioW/1000>cap: tb*=cap/(x["pkg_kW"]+ioW/1000)   # linear scale-back estimate
        o[t]=round(tb,1)
    return o
def score(bc): return bc["P"]["delivered_TBs"] if bc["order_ok"] else 0.001
def cell(gen,lv,tier,log):
    h=HZ[(gen,lv)]; v5=V5["cells"][f"{gen}|{lv}|{tier}"]
    K0={k:v5["knobs"][k] for k in ("inlet","margin","around")}; K0["topP"]=v5["knobs"]["topP"]
    if v5["knobs"].get("shape"): K0["shape"]=v5["knobs"]["shape"]   # fresh-sim logic fix: carry the per-cell tower shape chosen in gpu_v5
    if K0["topP"] and (h=="today" or (gen,lv)==("Gen-2","Value")): K0["intercept"]=6.0   # v5 loop added intercept 6.0 with topP; others keep v4 value
    K,f,gW,cap=run(gen,lv,tier,K0); rechk={t:pk(f,t) for t in "CMP"}
    sb=std_base(tier,f,K,cap)
    def evaluate(ex,ep):
        K2,f2,_,_=run(gen,lv,tier,ex)
        if not f2: return None
        bc2=base_check(tier,h,K2,f2,ep)
        cm=0.0
        for _ in range(10):                                            # base endpoint watts count against the cap: refit until inside (4 -> 10 iterations, choices pass)
            if cap is None or bc2["P"]["pkg_kW_with_base"]<=cap: break
            cm+=bc2["P"]["pkg_kW_with_base"]-cap+0.005
            K2,f2,_,_=run(gen,lv,tier,ex,cap_minus=cm)
            if not f2: return None
            bc2=base_check(tier,h,K2,f2,ep)
        if cap is not None and bc2["P"]["pkg_kW_with_base"]>cap: return None
        return K2,f2,bc2
    FIO=BASEV[CFG['base']]['fio']; best=None
    for ep0 in [(p,fi) for p in PITCH[h] for fi in FIO]:               # FIX (choices pass): start point could fail the cap refit and crash; try each endpoint option
        e0=evaluate(dict(K0),ep0)
        if e0: best=dict(extra=dict(K0),ep=ep0); K,f,bc=e0; break
    if best is None: raise RuntimeError(f"no feasible start {gen} {lv} {tier} {CFG}")
    sc=score(bc); steps=[(f"start (v5 knobs, {best['ep'][0]}um, {int(best['ep'][1]*100)} % I/O area, base watts inside cap)",round(sc,1))]
    moves=[]
    if CFG['latch']=='hub' and K["margin"]>PRED_MARGIN: moves.append(("hub-tile activity signal -> predictive VR/coolant (margin -> 10 %, ceiling-v4 S2 assumption)",dict(margin=PRED_MARGIN)))
    if K["ext_laser"] and BASEV[CFG['base']]['glass_attach']: moves.append(("glass fibre attach + low-loss glass waveguides (+0.5 dB)",dict(loss_cut=K["loss_cut"]+0.5)))
    if BASEV[CFG['base']]['twosided']: moves.append(("base microchannels under dies (double-sided cooling, ~ -4 C inlet equivalent)",dict(inlet=K["inlet"]-4)))
    for n in range(K["around"]+4,BASEV[CFG['base']]['sites'][tier]+1,4): moves.append((f"optical reach: {n} sites around",dict(around=n)))
    for it in range(3):
        gain=False
        for name,mv in moves:
            ex=dict(best["extra"],**mv)
            if ex==best["extra"]: continue
            for ep in [(p,fi) for p in PITCH[h] for fi in FIO]:
                e=evaluate(ex,ep)
                if not e: continue
                K2,f2,bc2=e; s2=score(bc2)
                if s2>=max(sc*1.02,sc+0.01):
                    best=dict(extra=ex,ep=ep); bc,sc,K,f=bc2,s2,K2,f2; steps.append((name+f" | endpoints {ep[0]}um, {int(ep[1]*100)} % area",round(s2,1))); gain=True; break
        # cheapen: smallest I/O area that keeps the score
        if not gain: break
    # FIX (choices pass): fewest around-sites that keep >=98 % of the score (stops building towers the endpoint layer cannot carry)
    for n in range(K0["around"],best["extra"]["around"],4):
        ex=dict(best["extra"],around=n); e=evaluate(ex,best["ep"])
        if e and score(e[2])>=0.98*sc:
            best["extra"]=ex; K,f,bc=e; steps.append((f"trim: {n} sites around keeps >=98 %",round(score(bc),1))); break
    # minimum endpoint area that keeps >=98 % of score
    for fi in FIO:
        for p in sorted(PITCH[h],reverse=True):
            b=base_check(tier,h,K,f,(p,fi))
            if score(b)>=0.98*sc: best["ep"]=(p,fi); bc=b; break
        else: continue
        break
    # electrical-only rerun of the final knobs (what a standard base could do with the same towers)
    sb6=std_base(tier,f,K,cap)
    r=dict(horizon=h,cap_kW=cap,gpu_W=round(gW),v5=dict(P=v5["family"]["P"]["pkg_TBs"],M=v5["family"]["M"]["pkg_TBs"],C=v5["family"]["C"]["pkg_TBs"]),
           v5_recheck={t:rechk[t]["TBs"] for t in "CMP"},v5_recheck_pkg_kW={t:rechk[t]["pkg_kW"] for t in "CMP"},
           std_base_same_towers=sb,v6=bc,v6_knobs=dict(best["extra"],endpoint_pitch_um=best["ep"][0],io_area_frac=best["ep"][1]),
           std_base_v6_towers=sb6,steps=steps)
    print(gen,lv,tier,"v5",r["v5"]["P"],"recheck",r["v5_recheck"]["P"],"std",sb["P"],"v6",bc["P"]["delivered_TBs"],bc["P"]["pkg_kW_with_base"],"kW",steps[-1],flush=True)
    return r
# ---------------- 3-5. BOARD, TRAY, RACK ----------------
NET_RATIO=3.0/19.2                       # Rubin: NVLink 3 TB/s per 19.2 TB/s HBM4 (datasheet)
FIBRES={"today":256,"near":512,"ceiling":1024}; FIB_LAM={"today":32,"near":64,"ceiling":64}; FIB_RATE={"today":18,"near":25,"ceiling":32}  # A (256 = Lightmatter M1000)
U=0.40                                   # A: average scale-up link utilisation
def net_pJ_useful(kind,h,u=None):
    u=U if u is None else u
    if kind=="cpo_always_on": return 5.6/u                                  # NVIDIA CPO 5.6 pJ/b, links idle-on
    act={"today":1.0,"near":0.8,"ceiling":0.6}[h]                           # A: TwinPath fibre lane, HoldGate rx, forwarded clock, no DSP
    return act+0.10*act*(1-u)/u                                             # A: HoldGate-gated idle = 10 % of active
def pdn_eff(kind):
    # A: board chains. std: 54V->12V IBC 97.5 % x 12V->core VRM 90 % x 3 % PCB/package I2R. v6: 800V->12V 64:1 LLC 97.5 % x base-IVR 91 % x 1 % I2R
    return {"std_54V":0.975*0.90*0.97,"v6_800V_baseIVR":0.975*0.91*0.99}[kind]
def board(cellr,line="P"):
    h=cellr["horizon"]; x=cellr["v6"][line]; mem=x["delivered_TBs"]
    want=NET_RATIO*mem; fib=FIBRES[h]*FIB_LAM[h]*FIB_RATE[h]/8000; net=min(want,fib)
    res={}
    for kind in ("cpo_always_on","design_gated"):
        nW=net*8e12*net_pJ_useful(kind,h)*1e-12
        res[kind]=dict(net_TBs=round(net,1),net_kW=round(nW/1000,2))
    laser_on_shelf=x["wall_kW"]-x["pkg_kW"]+x.get("base_laser_kW",0.0)     # tower lasers + base-hop lasers (base hop added in the choices pass)
    pkg_kW=x["pkg_kW_with_base"]; flow=pkg_kW*1000/(4186*10)*60            # L/min at 10 K rise (water)
    return dict(mem_TBs=mem,net_want_TBs=round(want,1),fibre_cap_TBs=round(fib,1),net=res,pkg_kW=pkg_kW,laser_shelf_kW=round(laser_on_shelf,2),
                pdn={k:round(pdn_eff(k),3) for k in ("std_54V","v6_800V_baseIVR")},
                board_in_kW={k:round((pkg_kW+res["design_gated"]["net_kW"]*0.5)/pdn_eff(k),2) for k in ("std_54V","v6_800V_baseIVR")},
                coolant_L_min_10K=round(flow,1))
TRAY={"T3 Datacentre":dict(pkgs=4,cpus=2),"T4 Hyperscale":dict(pkgs=2,cpus=2)}; CPU_KW=0.3; TRAY_KW_MAX=60   # A (GB200-class tray: 4 GPUs + 2 CPUs)
RACK_KW={"T3 Datacentre":227,"T4 Hyperscale":1000}                          # Vera Rubin NVL72 MaxP 227 kW; 1 MW 800 VDC class
# Choice 4 (light), 5 (links), 6 (rack latch signal) - all embodiments; PREFERRED marked. A: = assumption.
LIGHT_F={"shelf":1.0,"tray":0.83,"tray+backup":0.83*1.02}   # A: tray comb saves ~0.8 dB shelf->tray loss (-17 %); backup shelf rated 10 % of rack laser load, warm at 20 % -> +2 %
SIGNAL={0:dict(pump=0.03,feed=1.0,store_loss=1.0,laser=1.0,u=U,label="none (no latch-signal control)"),
        1:dict(pump=0.025,feed=1.0,store_loss=1.0,laser=1.0,u=U,label="L1 coolant + power"),
        2:dict(pump=0.025,feed=1.03,store_loss=1.01,laser=1.0,u=U,label="L2 = L1 + energy storage + grid smoothing"),
        3:dict(pump=0.025,feed=1.03,store_loss=1.01,laser=0.90,u=0.45,label="L3 = L2 + light routing + job placement (PREFERRED)")}
# A: L1 predictive coolant cuts pump/CDU/fan overhead 3 % -> 2.5 %. L2 forecast-steered storage shaves peaks so the same grid feed carries 3 % more
# average load, minus 1 % storage round-trip loss. L3 routing light to lanes about to change cuts shared laser power 10 %; placing jobs where latches
# change lifts average link use 40 % -> 45 %. None of these are measured; each is shown separately so it can be zeroed.
PREF_LEV=dict(v800=True,base_ivr=True,links="fibre_gated",light="tray+backup",signal=3)
S0_LEV=dict(v800=False,base_ivr=False,links="package_only",light="shelf",signal=0)
def rack(cellr,tier,lev):
    """lev: v800, base_ivr, links ('fibre_gated' PREFERRED | 'package_only' = standard always-on CPO outside), light, signal. P line."""
    b=board(cellr); x=cellr["v6"]["P"]; sg=SIGNAL[lev["signal"]]; h=cellr["horizon"]
    kind="design_gated" if lev["links"]=="fibre_gated" else "cpo_always_on"
    netk=b["net"][kind]["net_TBs"]*8e12*net_pJ_useful(kind,h,sg["u"])*1e-12/1000
    pdn=pdn_eff("v6_800V_baseIVR" if lev["base_ivr"] else "std_54V"); chain=0.93 if lev["v800"] else 0.88   # chain from ceiling-v4
    laser=b["laser_shelf_kW"]*LIGHT_F[lev["light"]]*sg["laser"]
    per_pkg=(b["pkg_kW"]+netk*0.5)/pdn + netk*0.5 + laser + CPU_KW*TRAY.get(tier,dict(pkgs=1,cpus=1))["cpus"]/TRAY.get(tier,dict(pkgs=1))["pkgs"]
    per_pkg*=(1+sg["pump"])*sg["store_loss"]
    avail=RACK_KW[tier]*chain*sg["feed"]; n=max(0,math.floor(avail/per_pkg))
    return dict(pkgs=n,per_pkg_wall_kW=round(per_pkg,2),net_kW_per_pkg=round(netk,2),laser_kW_per_pkg=round(laser,2),rack_mem_TBs=round(n*x["delivered_TBs"]),
                rack_net_TBs=round(n*b["net"][kind]["net_TBs"]),TBs_per_kW=round(n*x["delivered_TBs"]/RACK_KW[tier],1),
                TBs_per_kW_unfloored=round(avail/per_pkg*x["delivered_TBs"]/RACK_KW[tier],1),
                x_VR_NVL72_per_kW=round(n*x["delivered_TBs"]/RACK_KW[tier]/(1400/227),1))
def light_reliability(mtbf_h=100_000,mttr_h=4.0,shelf_modules=9):
    """A: comb-source MTBF 100,000 h, swap time 4 h, shelf N+1 = 8+1 modules, switch-over to backup < 1 s. Illustrative only."""
    lam=1/mtbf_h; f_yr=lam*8760
    shelf_out=shelf_modules*lam*8760*((shelf_modules-1)*lam*mttr_h)
    return dict(assumptions=dict(mtbf_h=mtbf_h,mttr_h=mttr_h,shelf_modules=shelf_modules,switchover="<1 s"),
        shelf_only=dict(whole_rack_outages_per_yr=round(shelf_out,6),note="rare, but takes every tray down; shared fibre plant is one path"),
        tray_only=dict(tray_laser_failures_per_tray_yr=round(f_yr,4),outage_h_per_tray_yr=round(f_yr*mttr_h,3)),
        tray_plus_shelf_backup=dict(outage_h_per_tray_yr=round(f_yr*(shelf_out*mttr_h/8760)*mttr_h,9),switchovers_per_tray_yr=round(f_yr,4),
                                    note="tray keeps running on shelf light during the swap (PREFERRED)"))

if __name__=="__main__":
    name=sys.argv[1] if len(sys.argv)>1 else "pref"
    if name.startswith("c__"): _,b_,tp_,la_=name.split("__"); VARIANTS[name]=dict(base=b_,tp=tp_,latch=la_)   # tiers pass: any of the 27 package combos
    CFG.update(VARIANTS[name])
    t0=time.time(); out=dict(variant=name,config=dict(CFG),base_label=BASEV[CFG["base"]]["label"],sources=SRC,
        link={h:link_pJ(h) for h in ("today","near","ceiling")},base_options=BASE_OPTIONS,cells={})
    if name=="pref":
        out["link_embodiments"]={f"{b}|{tp}|{la}":{h:link_pJ(h,base=b,tp=tp,latch=la)["total"] for h in ("today","ceiling")}
                                 for b in BASEV for tp in ("lane","tile","lane+tile") for la in ("rx","both")}
    for gen in ("Gen-1","Gen-2"):
        for lv in ("Value","Middle","Best"):
            for tier in g["TIERS"]:
                if lv!="Value" and tier!="T4 Hyperscale": continue     # v5 finding: one build per tier at T1-T3
                out["cells"][f"{gen}|{lv}|{tier}"]=cell(gen,lv,tier,None)
    VD=os.path.join(OUT,"variants"); os.makedirs(VD,exist_ok=True)
    json.dump(out,open(os.path.join(OUT,"base_cells.json") if name=="pref" else os.path.join(VD,name+".json"),"w"),indent=1,default=str)
    # boards, trays, racks: preferred levers, lever-by-lever history, and every embodiment row for choices 4-6
    BR={"light_reliability":light_reliability()}
    for k,c in out["cells"].items():
        gen,lv,tier=k.split("|"); BR[k]=dict(board={t:board(c,t) for t in "CMP"})
        if tier in RACK_KW:
            lev=dict(S0_LEV); r=rack(c,tier,lev); hist=[("S0 54V chain, package-only links (always-on CPO), rack shelf, no latch signal",r["TBs_per_kW"],r["TBs_per_kW_unfloored"])]
            for key,val in (("v800",True),("base_ivr",True),("links","fibre_gated"),("light","tray+backup"),("signal",1),("signal",2),("signal",3)):
                lev=dict(lev,**{key:val}); r2=rack(c,tier,lev)
                # fresh-sim 16 Nov 2026 logic fix: a cell with 0 delivered TB/s (e.g. tile-only TwinPath with no feasible endpoint) crashed the whole variant here
                d=(r2["TBs_per_kW_unfloored"]/r["TBs_per_kW_unfloored"]-1) if r["TBs_per_kW_unfloored"] else 0.0
                hist.append((f"+ {key}={val} ({d*100:+.1f} %{'' if d>=0.02 else ', <2 %'})",r2["TBs_per_kW"],r2["TBs_per_kW_unfloored"])); r=r2
            emb=dict(light={v:rack(c,tier,dict(PREF_LEV,light=v)) for v in LIGHT_F},
                     links={v:rack(c,tier,dict(PREF_LEV,links=v)) for v in ("fibre_gated","package_only")},
                     signal={SIGNAL[v]["label"]:rack(c,tier,dict(PREF_LEV,signal=v)) for v in SIGNAL})
            BR[k]["rack"]=dict(final=rack(c,tier,PREF_LEV),levers=PREF_LEV,s0=rack(c,tier,S0_LEV),loop=hist,embodiments=emb)
            print(k,"rack",BR[k]["rack"]["final"],flush=True)
    json.dump(BR,open(os.path.join(OUT,"board_tray_rack.json") if name=="pref" else os.path.join(VD,name+"_rack.json"),"w"),indent=1,default=str)
    print("done %.0f s"%(time.time()-t0))
