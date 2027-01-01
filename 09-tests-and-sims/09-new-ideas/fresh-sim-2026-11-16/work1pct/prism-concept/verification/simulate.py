#!/usr/bin/env python3
"""Stage 2: feasibility-level physics model of the Section 21 family (NOT FDTD; engineering estimates).
All device parameters are assumptions listed in PARAMS with source notes in REPORT.md."""
import json, math, numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from scipy.special import erfc, erfcinv
rng = np.random.default_rng(20261112)
C0 = 299792458.0
P = dict(  # (mean, sigma) dB unless noted -- ASSUMPTIONS
  laser_to_fiber=(1.5,0.3), fiber_to_base=(1.5,0.4), split_excess=(0.5,0.2), wdm_mux=(1.0,0.2),
  modulator_IL=(1.5,0.3),  # TFLN on-chip <0.5 dB (Wang 2018) + two SiN<->TFLN transitions
  modulation_penalty=3.0,  # MZM at quadrature, PAM4 average transmission ~50%
  det_coupling=(0.5,0.2), aging_temp_margin=1.0,
  rx_sens_avg_dBm=(-7.0,0.5),  # avg power at pre-FEC BER 2.4e-4, 200G PAM4: mid of IEEE 802.3df/dj baseline Rx avg-power mins (-4.9..-7.3 dBm); lab demo ~-8 dBm OMA
  stack_systematic_sigma=0.3, design_launch_dBm=20.0,  # 100 mW per lane line: top of published CW-WDM/ELSFP DFB class
  WPE=(0.15,0.12,0.21),  # nominal, low, high (12% 16-ch DFB array; 21% single high-power DFB)
)
BUDGETS = {"BF":dict(layer=(0.2,0.05),redirect=(0.8,0.2),demux=(2.0,0.3)),
           "CB":dict(layer=(0.3,0.07),redirect=(1.0,0.25),demux=(3.0,0.4))}
RATES={"C":16,"P":18,"M":17}; WIDTHS=[8192,12288,16384]; NLAYER=16
def q_from_ber(b): return math.sqrt(2)*erfcinv(2*b/0.75)  # PAM4 Gray: BER ~ (3/4)*0.5*erfc(Q/sqrt2)... approx
def ber_from_q(q): return 0.75*0.5*erfc(q/np.sqrt(2))
Q_FEC = q_from_ber(2.4e-4); Q_MEM = q_from_ber(1e-12)
DQ_MEM_dB = 10*math.log10(Q_MEM/Q_FEC)   # thermal-noise-limited: Q linear in optical power

# ---------------- (d) WDM crosstalk ----------------
def wdm_penalty(N, spacing_GHz, baud=106.25, bw_frac=0.6, shape="gauss", laser_off=50.0, dT=20.0, trials=400, tracked=True, tx_bw=50.0):
    """Incoherent WDM crosstalk + filter capture penalty for the centre (worst) channel.
    tracked=True: victim demux filter is locked to its own laser (residual N(0,5 GHz)); neighbours keep +-laser_off grid error.
    tracked=False: stress case, filter fixed to grid and drifts with temperature."""
    f = np.arange(-6000, 6000, 1.0)
    Htx = lambda x: np.exp(-np.log(2)*(x/tx_bw)**2)      # modulator/driver band-limit (3 dB at tx_bw)
    psd = lambda x: np.sinc(x/baud)**2*Htx(x)
    W = bw_frac*spacing_GHz
    def H(x):
        if shape=="gauss": return np.exp(-np.log(2)*(2*x/W)**2)
        return 1/(1+(2*x/W)**2)  # first-order ring (Lorentzian) drop port
    drift_per_K = 2.8  # GHz/K filter drift, from dn/dT 2.45e-5/K at 1310 nm, n_g~2 (assumption)
    tot = psd(f).sum(); pens=[]
    k = np.arange(N) - N//2
    for _ in range(trials):
        off = rng.uniform(-laser_off, laser_off, N)
        if tracked: fc = off[N//2] + rng.normal(0,5.0)
        else: fc = drift_per_K*rng.uniform(-dT/2, dT/2)
        sig = (psd(f-off[N//2])*H(f-fc)).sum()
        xt = sum((psd(f-(kk*spacing_GHz+off[i]))*H(f-fc)).sum() for i,kk in enumerate(k) if kk!=0)
        X = xt/sig; cap = sig/tot
        pen = 99.0 if 3*X>=1 else -10*np.log10(1-3*X)
        pens.append(min(99.0, pen - 10*np.log10(cap)))
    return np.array(pens)
xt_cases = {}
for N,sp in [(16,200),(16,400),(32,100),(32,200)]:
    for shape in ["gauss","ring"]:
        for tr in [True, False]:
            pen = wdm_penalty(N,sp,shape=shape,trials=150,tracked=tr)
            xt_cases[f"{N}λ@{sp}GHz/{'AWG-like' if shape=='gauss' else '1st-order ring'}/{'locked' if tr else 'unlocked'}"] = dict(median=float(np.median(pen)), p95=float(np.percentile(pen,95)), frac_closed=float(np.mean(pen>=99)))
XT_SAMPLES = wdm_penalty(32,200,shape="gauss",trials=600)   # Section 21 assumes 32 λ; 200 GHz AWG-like demux assumed
XT_SAMPLES = np.minimum(XT_SAMPLES, 99.0)

# ---------------- (a) link-budget Monte Carlo ----------------
def n(ms, size): return rng.normal(ms[0], ms[1], size)
def link_mc(tier, width, budget, stacks=300):
    tbps = width*RATES[tier]/1000; nact = math.ceil(tbps*1000/200)
    nsp = math.ceil(nact*0.2) if tier=="M" else 0; ntot = nact+nsp
    b = BUDGETS[budget]; req_stack=[]; marg=[]; ber_med=[]; trimmed=[]
    for s in range(stacks):
        sysoff = rng.normal(0, P["stack_systematic_sigma"])
        path = n(b["layer"],(ntot,NLAYER)).clip(0).sum(1) + n(b["redirect"],ntot).clip(0) + n(b["demux"],ntot).clip(0) + sysoff
        if tier=="M": path += rng.normal(0.5,0.1,ntot)
        pre = sum(n(P[k],ntot).clip(0) for k in ["laser_to_fiber","fiber_to_base","split_excess","wdm_mux","modulator_IL","det_coupling"])
        loss = path + pre + P["modulation_penalty"] + P["aging_temp_margin"] + rng.choice(XT_SAMPLES, ntot)
        sens = n(P["rx_sens_avg_dBm"], ntot)
        req = sens + DQ_MEM_dB + loss            # launch per channel needed for BER 1e-12
        req.sort(); r_stack = req[nact-1]; trimmed.append((10**(req[:nact]/10)).sum()/1000)        # all active lanes must close; military may route around worst spares
        req_stack.append(r_stack); marg.append(P["design_launch_dBm"]-r_stack)
        rx = P["design_launch_dBm"] - loss; q = Q_FEC*10**((rx-sens)/10)
        ber_med.append(np.median(ber_from_q(q)))
    req_stack=np.array(req_stack); marg=np.array(marg)
    p95 = np.percentile(req_stack,95); per_ch_W = 10**(p95/10)/1000
    opt_W = per_ch_W*nact  # uniform launch sized for worst active lane; spares unlit (as in concept file)
    opt_trim = float(np.percentile(trimmed,95))  # per-lane power trim (ideal adjustable split)
    return dict(id=f"{tier}-{width}",budget=budget,channels=ntot,active=nact,req_dBm_p95=round(float(p95),2),
        req_dBm_med=round(float(np.median(req_stack)),2),margin_med=round(float(np.median(marg)),2),margin_p5=round(float(np.percentile(marg,5)),2),
        laser_opt_W=round(opt_W,1),laser_elec_W_nom=round(opt_W/P["WPE"][0],1),laser_elec_W_range=(round(opt_W/P["WPE"][2],1),round(opt_W/P["WPE"][1],1)),laser_opt_W_trim=round(opt_trim,1),laser_elec_W_trim=round(opt_trim/P["WPE"][0],1),
        median_lane_BER_at_design=float(np.median(ber_med)), marg_samples=marg.tolist())

# ---------------- (c) thermal / power ----------------
E_TX=(0.5,0.3,1.0); E_RX=(0.7,0.4,1.5)  # pJ/bit in-stack electronics (assumption ranges)
E_MOD=4.49e-3  # pJ/bit, TFLN EO switching energy (Optics Express 30, 25309, 2022)
E_DRAM=(0.83,4.7)  # pJ/bit whole-stack anchors: KAIST/TERA HBM7 projection 160W@24TB/s ; HBM4 75W@2TB/s
DIE_CM2=1.21
def thermal(tier,width,laser_opt_W,budget):
    tbps=width*RATES[tier]/1000; bits=tbps*1e12
    act_doc=1/8; act_rand=1/2; static=0.5
    io = lambda E,a: E*1e-12*bits*(static+(1-static)*a)
    lb = BUDGETS[budget]; path_db = lb["layer"][0]*16+lb["redirect"][0]+lb["demux"][0]+(0.5 if tier=="M" else 0)
    into_base = laser_opt_W*10**(-(1.5+1.5+0.5)/10)   # after laser->fiber, fiber->base, split
    optical_heat = into_base  # all light entering the stack ends as heat in the stack (upper bound)
    mod = E_MOD*1e-12*bits
    io_lo = io(E_TX[1]+E_RX[1],act_doc); io_nom=io(E_TX[0]+E_RX[0],act_doc); io_hi=io(E_TX[2]+E_RX[2],act_rand)
    return dict(optical_heat=round(optical_heat,1),mod=round(mod,2),io_lo=round(io_lo,1),io_nom=round(io_nom,1),io_hi=round(io_hi,1),
        instack_nom=round(optical_heat+mod+io_nom,1),instack_range=(round(optical_heat+mod+io_lo,1),round(optical_heat+mod+io_hi,1)),
        dram_lo=round(E_DRAM[0]*1e-12*bits,0),dram_hi=round(E_DRAM[1]*1e-12*bits,0),
        W_per_cm2_nom=round((optical_heat+mod+io_nom)/DIE_CM2,1))

# ---------------- (b) timing ----------------
def timing():
    ng=2.0; res={}
    periods={"16 Gb/s bit":1e12/16e9,"17 Gb/s bit":1e12/17e9,"18 Gb/s bit":1e12/18e9,"200G PAM4 UI":1e12/106.25e9,"8:1 word @16G":8e12/16e9}
    Nmc=200000
    # Case U: no fold equalisation. 0/1 arm difference 1.5 mm (doc example) + lane lateral spread 0..2.5 mm (shaft->edge on 11 mm die)
    dL01 = rng.normal(1.5e-3,0.05e-3,Nmc); dLat = rng.uniform(0,2.5e-3,Nmc)
    elec = rng.normal(0,2.0,Nmc)  # ps, CDR/clock-tree random skew (assumption)
    clk_skew = rng.uniform(-5,5,Nmc)  # ps, clock distribution skew budget across top die (assumption)
    sU_01 = np.abs(ng*dL01/C0*1e12 + elec + clk_skew)
    sU_all = np.abs(ng*(dL01+dLat)/C0*1e12 + elec + clk_skew)
    # Case E: folds/length-matching equalise designed lengths; residual = litho length error + n_g variation + thermal gradient
    Lpath = 7e-3
    dlen = rng.normal(0,2e-6,Nmc)*np.sqrt(4); dng = rng.normal(0,0.005,Nmc); dT = rng.uniform(0,40,Nmc)  # 40 K on-GPU worst
    sE = np.abs((ng*dlen + Lpath*dng + Lpath*2.45e-5*dT)/C0*1e12 + elec + clk_skew)
    for name,s in [("unequalised 0/1 only",sU_01),("unequalised 0/1 + lateral",sU_all),("fold-equalised",sE)]:
        res[name]={"p50":float(np.median(s)),"p99.9":float(np.percentile(s,99.9)),
                   **{f"frac_of_{k}":float(np.percentile(s,99.9)/v) for k,v in periods.items()}}
    # fold cost
    folds = {d:math.ceil(1.5e-3/(d*math.sqrt(2))) for d in [50e-6,100e-6,200e-6]}
    res["folds_for_1p5mm"]={f"{int(d*1e6)}um":{"crossings":k,"loss_dB@0.05":round(0.05*k,2),"loss_dB@0.2":round(0.2*k,2)} for d,k in folds.items()}
    res["periods_ps"]=periods; res["samples"]={"U01":sU_01[:20000].tolist(),"Uall":sU_all[:20000].tolist(),"E":sE[:20000].tolist()}
    return res

if __name__=="__main__":
    links=[]; therm={}
    for budget in ["BF","CB"]:
        for t in "CPM":
            for w in WIDTHS:
                r=link_mc(t,w,budget); links.append(r)
                therm[f"{t}-{w}/{budget}"]=thermal(t,w,r["laser_opt_W_trim"],budget)
    tim=timing()
    verdict={}
    for r in links:
        k=f'{r["id"]}/{r["budget"]}'; th=therm[k]; worst=r["req_dBm_p95"]
        link = "feasible" if worst<=17 else "marginal" if worst<=20 else "not feasible"
        link_fec = "feasible" if worst-DQ_MEM_dB<=17 else "marginal" if worst-DQ_MEM_dB<=20 else "not feasible"
        ins=th["instack_nom"]; therm_v = "feasible" if ins<=40 else "marginal" if ins<=100 else "not feasible"
        bits=int(r["id"].split("-")[1])*RATES[r["id"][0]]*1e9
        order=["feasible","marginal","not feasible"]; overall=order[max(order.index(link),order.index(therm_v))]
        verdict[k]=dict(link=link,link_with_FEC=link_fec,thermal=therm_v,overall=overall,instack_nom=ins,
                        pJ_per_bit_allowed_for_40W=round(40/(bits*1e-12),3))
    json.dump(verdict,open("verdicts.json","w"),indent=1)
    for k,v in verdict.items(): print("VERDICT",k,v)
    json.dump(dict(links=[{k:v for k,v in r.items() if k!="marg_samples"} for r in links],thermal=therm,
                   timing={k:v for k,v in tim.items() if k!="samples"},xt=xt_cases,DQ_MEM_dB=DQ_MEM_dB,Q_FEC=Q_FEC,Q_MEM=Q_MEM,
                   xt32_200_median=float(np.median(XT_SAMPLES)),xt32_200_p95=float(np.percentile(XT_SAMPLES,95))),open("sim_results.json","w"),indent=1)
    # ---- charts ----
    ids=[f"{t}-{w}" for t in "CPM" for w in WIDTHS]; x=np.arange(9)
    doc_bf=[142.4,213.5,284.7,160.2,240.2,320.3,169.7,254.6,339.4]
    bf=[r for r in links if r["budget"]=="BF"]; cb=[r for r in links if r["budget"]=="CB"]
    fig,ax=plt.subplots(figsize=(10,5))
    ax.bar(x-0.27,doc_bf,0.27,label="Concept file, BF (whole optical engine, duty 1/8)",color="#999")
    ax.bar(x,[r["laser_elec_W_trim"] for r in bf],0.27,label="This model: laser only, 6.0 dB (BF), CW, per-lane trim",color="#2a7")
    ax.bar(x+0.27,[r["laser_elec_W_trim"] for r in cb],0.27,label="This model: laser only, 8.8 dB (CB), CW, per-lane trim",color="#c52")
    for i,r in enumerate(bf):
        o=r["laser_opt_W_trim"]; ax.plot([i,i],[o/0.21,o/0.12],color="k",lw=1)
    ax.set_xticks(x,ids,rotation=30); ax.set_ylabel("External laser electrical power per stack (W)")
    ax.set_title("Chart 1 - External laser power, BER 1e-12, 95th-percentile stack (engineering estimate)"); ax.legend(fontsize=8); fig.tight_layout(); fig.savefig("chart1_laser_power.png",dpi=130)
    fig,ax=plt.subplots(figsize=(10,5))
    data=[r["marg_samples"] for r in bf]+[r["marg_samples"] for r in cb]
    bp=ax.boxplot([r["marg_samples"] for r in bf],positions=x-0.2,widths=0.35,patch_artist=True,showfliers=False)
    for b_ in bp["boxes"]: b_.set_facecolor("#9d9")
    bp=ax.boxplot([r["marg_samples"] for r in cb],positions=x+0.2,widths=0.35,patch_artist=True,showfliers=False)
    for b_ in bp["boxes"]: b_.set_facecolor("#e99")
    ax.axhline(0,color="k"); ax.axhline(3,color="g",ls="--",lw=1)
    ax.set_xticks(x,ids,rotation=30); ax.set_ylabel("Worst-lane margin vs 100 mW (20 dBm) per-lane ceiling (dB)")
    ax.set_title("Chart 2 - Link margin for BER 1e-12 (green = 6.0 dB BF, red = 8.8 dB CB); dashed = 3 dB target"); fig.tight_layout(); fig.savefig("chart2_link_margin.png",dpi=130)
    fig,ax=plt.subplots(figsize=(10,5))
    for lab,key,c in [("Unequalised 0/1 arms (1.5 mm)","U01","#36c"),("Unequalised 0/1 + lateral spread","Uall","#c63"),("Fold-equalised","E","#3a3")]:
        ax.hist(tim["samples"][key],bins=120,histtype="step",lw=1.5,label=lab,color=c,density=True)
    for k,v in tim["periods_ps"].items():
        if v<100: ax.axvline(v,ls=":",color="k"); ax.text(v,ax.get_ylim()[1]*0.9,k,rotation=90,fontsize=7,ha="right")
    ax.set_xlabel("|arrival skew| at top latch (ps)"); ax.set_ylabel("density"); ax.set_xlim(0,70)
    ax.set_title("Chart 3 - Skew vs clock period, 16-layer stack (feasibility model)"); ax.legend(fontsize=8); fig.tight_layout(); fig.savefig("chart3_timing_skew.png",dpi=130)
    fig,ax=plt.subplots(figsize=(10,5))
    th=[therm[f"{i}/BF"] for i in ids]
    ax.bar(x-0.3,[17.4 if False else v for v in [8.5,12.1,15.6,9.4,13.4,17.4,9.9,14.1,18.4]],0.3,label="Concept file in-stack W (BF)",color="#999")
    ax.bar(x,[t["instack_nom"] for t in th],0.3,label="This model: optics + I/O electronics (nominal)",color="#36c")
    ax.bar(x+0.3,[t["dram_lo"] for t in th],0.3,label="DRAM+I/O at 0.83 pJ/bit (2035 HBM7 projection)",color="#c63")
    for i,t in enumerate(th): ax.plot([i,i],t["instack_range"],color="k",lw=1)
    ax.axhline(75,color="k",ls="--",lw=1); ax.text(8.4,77,"HBM4 ~75 W/stack",fontsize=8,ha="right")
    ax.axhline(160,color="r",ls="--",lw=1); ax.text(8.4,162,"HBM7 projection ~160 W",fontsize=8,ha="right")
    ax.set_xticks(x,ids,rotation=30); ax.set_ylabel("W per stack"); ax.set_title("Chart 4 - Thermal sanity check (excluding GPU heat)"); ax.legend(fontsize=8); fig.tight_layout(); fig.savefig("chart4_thermal.png",dpi=130)
    fig,ax=plt.subplots(figsize=(10,6))
    keys=list(xt_cases); vals=[min(xt_cases[k]["p95"],15) for k in keys]
    ax.barh(keys,vals,color=["#3a3" if v<1 else "#ca3" if v<3 else "#c33" for v in vals]); ax.set_xlabel("95th-pct WDM penalty, 106 GBd PAM4 (dB; 15 = eye closed)"); ax.tick_params(axis="y",labelsize=7)
    ax.set_title("Chart 5 - Wavelength crosstalk/filter penalty (±50 GHz laser grid error, 20 K drift)"); fig.tight_layout(); fig.savefig("chart5_wdm_crosstalk.png",dpi=130)
    for r in links: print(r["id"],r["budget"],r["channels"],r["laser_elec_W_trim"],r["req_dBm_p95"],r["margin_med"],r["margin_p5"],r["laser_opt_W"],r["laser_elec_W_nom"],r["laser_elec_W_range"],"%.1e"%r["median_lane_BER_at_design"])
    for k,v in therm.items(): print(k,v)
    print(json.dumps({k:v for k,v in tim.items() if k!="samples"},indent=0)[:3000]); print(json.dumps(xt_cases,indent=0)); print("DQ",DQ_MEM_dB,Q_FEC,Q_MEM, np.median(XT_SAMPLES), np.percentile(XT_SAMPLES,95))
