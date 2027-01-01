#!/usr/bin/env python3
"""Section 23 thermally corrected family (engineering estimates, feasibility model, not FDTD).
Implementation options (NOT the conception): L1 = no SerDes/TIA/CDR in the memory layers -- one optical channel per
logical bit at the native per-bit rate, passive WDM fan-out at the transition, photodiode-driven top latch; modulator
drivers on the base (or GPU-side interlayer) die. L3 = beside-GPU liquid / two-sided cooling (secondary).
Per-bit rates are unchanged (C 16, P 18, M 17 Gb/s) per project 10:45 PM."""
import json, math, numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
import simulate as S
import os as _os; _SEED=int(_os.environ.get("PRISM_SEED","23"))  # parallel-env-angles: seed override
rng = np.random.default_rng(_SEED)
RATES = {"C":16,"P":18,"M":17}
# DRAM energy cases, pJ/bit, energy that stays in the DRAM layers once optics replace TSV/base data movement + electrical I/O
DRAM = {"today (HBM2 core: act 1.21 + pre-GSA 1.51)":2.72,
        "research (FGDRAM-derived core: ~0.30 + 0.98)":1.28,
        "roadmap (KAIST/TERA 2035 0.83 x HBM2 core share 0.685)":0.83*2.72/3.97}
D_ROAD = DRAM["roadmap (KAIST/TERA 2035 0.83 x HBM2 core share 0.685)"]
E_TX_BASE = 0.10   # pJ/bit per toggle, CMOS-driven low-Vpi EO path-select at 16-18 Gb/s NRZ (assumption, range 0.05-0.3)
ACT = 0.5          # random-data toggle probability (conservative vs the file's 1/8)
E_LATCH = 0.005    # pJ/bit photodiode-driven latch (~2 fF node, 0.4 V swing) (assumption)
CLK_W_PER_KBIT = 0.4  # W per 1,024 latches for the 16-18 GHz readout clock tree at the top (assumption)
RX_AVG_dBm = (-10.0, 1.0)  # avg received power for a photodiode-driven latch with ~10 dB margin (assumption; see report)
ENV_STD, ENV_ADV = 75.0, 160.0   # HBM4-class stack envelope; KAIST/TERA HBM7 projection with advanced/embedded cooling
xt16 = S.wdm_penalty(32, 100, baud=17.0, tx_bw=14.0, laser_off=5.0, trials=200)   # 32 lambda @100 GHz from ONE comb (lines share spacing; +-5 GHz residual), ~17 Gb/s NRZ, locked AWG-like
xt16 = np.minimum(xt16, 99)
import zlib as _zlib
def _call_rng(*key):
    """RNG FIX (16 Nov 2026, project-approved rerun): each link() call gets its own generator seeded from the call's inputs, so a
    result no longer depends on how many random draws happened before it (call order). Base seed 23 kept."""
    return np.random.default_rng([_SEED, _zlib.crc32(repr(key).encode())])
def link(tier, width, budget="BF", stacks=200):
    global rng
    _saved = (rng, S.rng)
    rng = _call_rng(tier, width, budget, stacks, RATES.get(tier), tuple(RX_AVG_dBm), S.P["aging_temp_margin"], sorted((k, repr(v)) for k, v in S.BUDGETS[budget].items()))
    S.rng = rng
    try:
        return _link(tier, width, budget, stacks)
    finally:
        rng, S.rng = _saved
def _link(tier, width, budget="BF", stacks=200):
    nact = width; nsp = math.ceil(0.2*width) if tier=="M" else 0; ntot = nact+nsp
    b = S.BUDGETS[budget]; tr=[]; worst=[]
    for _ in range(stacks):
        sysoff = rng.normal(0, 0.3)
        path = S.n(b["layer"],(ntot,16)).clip(0).sum(1)+S.n(b["redirect"],ntot).clip(0)+S.n(b["demux"],ntot).clip(0)+sysoff
        if tier=="M": path += rng.normal(0.5,0.1,ntot)
        pre = sum(S.n(S.P[k],ntot).clip(0) for k in ["laser_to_fiber","fiber_to_base","split_excess","wdm_mux","modulator_IL","det_coupling"])
        # the 0/1 path split routes ALL light to the 0- or 1-photodiode: no 3 dB intensity-modulation penalty
        loss = path + pre + S.P["aging_temp_margin"] + rng.choice(xt16, ntot)
        req = S.n(RX_AVG_dBm, ntot) + loss; req.sort()
        worst.append(req[nact-1]); tr.append((10**(req[:nact]/10)).sum()/1000)
    opt = float(np.percentile(tr,95)); w = float(np.percentile(worst,95))
    return dict(worst_dBm=round(w,2), laser_opt_W=round(opt,1), laser_W=round(opt/0.15,1), laser_W_range=(round(opt/0.21),round(opt/0.12)), lanes=ntot,
                link="feasible" if w<=17 else "marginal" if w<=20 else "not feasible")
def heat(tier, width, laser_opt_W, e_dram=D_ROAD):
    tb = width*RATES[tier]*1e9
    dram = e_dram*1e-12*tb
    optical = laser_opt_W*10**(-0.35)              # light entering the base; all ends as heat in the stack (upper bound)
    top = E_LATCH*1e-12*tb + CLK_W_PER_KBIT*width/1024
    base_tx = E_TX_BASE*ACT*1e-12*tb
    mem_layers = dram + top + optical*0.5          # ~half of the in-stack light is lost/absorbed above the base die (assumption)
    instack = dram + top + optical + base_tx
    return dict(dram=round(dram,1), optical=round(optical,1), top_latch_clock=round(top,1), base_tx=round(base_tx,1),
                memory_layers=round(mem_layers,1), instack=round(instack,1),
                thermal="feasible" if instack<=ENV_STD else "marginal (needs L3 cooling)" if instack<=ENV_ADV else "not feasible")
def run(widths):
    out={}
    for t in "CPM":
        for w in widths[t]:
            for bud in ["BF","CB"]:
                L = link(t,w,bud); H = heat(t,w,L["laser_opt_W"])
                Hr = heat(t,w,L["laser_opt_W"],DRAM["research (FGDRAM-derived core: ~0.30 + 0.98)"])
                Ht = heat(t,w,L["laser_opt_W"],DRAM["today (HBM2 core: act 1.21 + pre-GSA 1.51)"])
                order=["feasible","marginal","not feasible"]
                tv = H["thermal"].split(" (")[0]
                ov = order[max(order.index(L["link"]), order.index(tv))]
                out[f"{t}-{w}/{bud}"]=dict(tier=t,width=w,rate=RATES[t],TBs=round(w*RATES[t]/8000,3),**L,**H,
                    instack_research=Hr["instack"],instack_today=Ht["instack"],package=round(H["instack"]+L["laser_W"],1),overall=ov)
    return out
if __name__=="__main__":
    # width sweep to pick headline widths (largest multiple of 1,024 that keeps every tier <=160 W at roadmap DRAM, BF)
    sweep={}
    for t in "CPM":
        for w in range(8192, 16385, 1024):
            L=link(t,w,"BF",stacks=40); sweep[f"{t}-{w}"]=heat(t,w,L["laser_opt_W"])["instack"]
    for t in "CPM":
        for w in [14000,15000]:
            L=link(t,w,"BF",stacks=40); sweep[f"{t}-{w}"]=heat(t,w,L["laser_opt_W"])["instack"]
    print(sweep)
    headline = {t:[8192,10240,12288] for t in "CPM"}
    import sys
    if len(sys.argv)>1: headline={t:[int(x) for x in sys.argv[1].split(",")] for t in "CPM"}
    res = run(headline)
    roadmap = run({t:[14000,15000,16384] for t in "CPM"})
    tim = json.load(open("sim_results.json"))["timing"]
    xtsum = dict(median=float(np.median(xt16)), p95=float(np.percentile(xt16,95)))
    json.dump(dict(headline=res, roadmap=roadmap, sweep=sweep, DRAM=DRAM, xt_32l_100GHz_NRZ=xtsum, timing_reused=tim,
                   assumptions=dict(E_TX_BASE=E_TX_BASE,ACT=ACT,E_LATCH=E_LATCH,CLK_W_PER_KBIT=CLK_W_PER_KBIT,RX_AVG_dBm=RX_AVG_dBm,ENV_STD=ENV_STD,ENV_ADV=ENV_ADV)),
              open("redesign_results.json","w"), indent=1)
    for k,v in res.items(): print(k, {x:v[x] for x in ["TBs","worst_dBm","laser_W","dram","optical","top_latch_clock","base_tx","memory_layers","instack","instack_research","instack_today","package","link","thermal","overall"]})
    for k,v in roadmap.items():
        if k.endswith("BF"): print("ROADMAP",k,v["instack"],v["package"],v["thermal"])
    print("XT",xtsum)
    # charts
    ids=[k for k in res if k.endswith("/BF")]; x=np.arange(len(ids))
    fig,ax=plt.subplots(figsize=(10,5)); bot=np.zeros(len(ids))
    for key,lab,c in [("dram","DRAM layers (roadmap energy)","#c63"),("optical","Light absorbed in stack","#fc3"),("top_latch_clock","Top latch + clock","#9c6"),("base_tx","Base-die modulator drivers","#69c")]:
        vals=np.array([res[i][key] for i in ids]); ax.bar(x,vals,0.6,bottom=bot,label=lab,color=c); bot+=vals
    ax.scatter(x,[res[i]["instack_research"] for i in ids],marker="_",s=400,color="k",label="In-stack at research-DRAM energy (1.28 pJ/bit)")
    ax.axhline(ENV_STD,ls="--",color="k"); ax.text(len(ids)-0.5,ENV_STD+3,"75 W (HBM4-class)",ha="right",fontsize=8)
    ax.axhline(ENV_ADV,ls="--",color="r"); ax.text(len(ids)-0.5,ENV_ADV+3,"160 W (advanced cooling, projection)",ha="right",fontsize=8,color="r")
    ax.set_xticks(x,[i.split("/")[0] for i in ids],rotation=30); ax.set_ylabel("In-stack heat per stack (W)")
    ax.set_title("FIG. 12 / Chart 6 - Section 23 family, in-stack heat after lever 1 (engineering estimate, 6.0 dB)"); ax.legend(fontsize=7,loc="upper left"); fig.tight_layout(); fig.savefig("chart6_sec23_heat.png",dpi=130)
    fig,ax=plt.subplots(figsize=(10,5))
    for t,c in zip("CPM",["#36c","#c33","#393"]):
        ws=sorted([int(k.split("-")[1]) for k in sweep if k[0]==t]); ax.plot(ws,[sweep[f"{t}-{w}"] for w in ws],"o-",color=c,label={"C":"Commercial 16 Gb/s","P":"Private 18 Gb/s","M":"Military 17 Gb/s"}[t])
    ax.axhline(ENV_STD,ls="--",color="k"); ax.axhline(ENV_ADV,ls="--",color="r")
    for w in [14000,15000]: ax.axvline(w,ls=":",color="gray"); ax.text(w,40,f"{w:,} (roadmap)",rotation=90,fontsize=8)
    ax.set_xlabel("Logical width (bits)"); ax.set_ylabel("In-stack heat (W), roadmap DRAM energy, lever 1"); ax.legend(fontsize=8)
    ax.set_title("FIG. 13 / Chart 7 - Width vs in-stack heat at unchanged per-bit rates (engineering estimate)"); fig.tight_layout(); fig.savefig("chart7_width_vs_heat.png",dpi=130)
