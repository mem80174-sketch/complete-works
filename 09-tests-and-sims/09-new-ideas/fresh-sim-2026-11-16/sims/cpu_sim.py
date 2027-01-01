#!/usr/bin/env python3
"""CPU sim (REINVENT use 8), fresh sim pass 16 Nov 2026 PT. PRIVATE.
the methods (the conceptions): TwinPath value-dependent short/long optical paths (common value on the short path), HoldGate latch
(holds until the value changes), latch-driven laser gating (light only on change), latch activity signal driving power, cooling and routing.
Everything else is an IMPLEMENTATION OPTION or an ASSUMPTION (A:). Public baselines are in SRC with links.
Reuses the fresh model chain READ-ONLY: base_v6.link_pJ (optical hop energy) and the ceiling-v4 tower model ev (on-package memory towers).
Method 1: Monte-Carlo over the assumption ranges (seeded, N=20,000). Method 2 (independent): closed-form corner cases (low/base/high).
Writes ../results/cpu_sim.json."""
import os, sys, json, math, random, statistics as st
H=os.path.dirname(os.path.abspath(__file__)); W=os.path.join(H,"..","work","prism-concept")
B6=os.path.join(W,"base-v6","sims","base_v6.py")
g6={"__file__":B6,"__name__":"b6"}; exec(compile(open(B6).read.split('\nif __name__=="__main__":')[0],B6,"exec"),g6)
g=g6["g"]; R=g["R"]; G=g["G"]
C4=json.load(open(os.path.join(W,"ceiling-v4","results","ceiling_v4.json")))["results"]
SRC=dict(
 epyc="AMD EPYC 9965 product page (amd.com, opened 16 Nov 2026): 192 Zen 5c cores, 500 W default TDP (cTDP 450-500 W), 12 DDR5 channels up to 6400 MT/s, 614 GB/s per socket, 1kU price $11,988 (launch $14,813, AMD press release 10 Oct 2024). https://www.amd.com/en/products/processors/server/epyc/9005-series/amd-epyc-9965.html",
 xeon="Intel Xeon 6980P spec page (intel.com, opened 16 Nov 2026): 128 cores, 500 W TDP, 12 channels DDR5-6400 / MRDIMM-8800, RCP $13,955. 12 x 8800 MT/s x 8 B = 844.8 GB/s. https://www.intel.com/content/www/us/en/products/sku/240777/intel-xeon-6980p-processor-504m-cache-2-00-ghz/specifications.html",
 latency="Chips and Cheese (public measurements): EPYC 9355P unloaded DRAM latency ~115 ns best / ~129 ns worst (NPS1); Turin 9575F core-to-core ~45 ns intra-CCD, ~150 ns inter-CCD; loaded latency +31 to +39 ns. https://chipsandcheese.com/p/amds-turin-5th-gen-epyc-launched",
 d2d="AMD ISSCC 2020 (Naffziger et al., doi 10.1109/ISSCC19947.2020.9063103): on-package die-to-die SerDes ~2 pJ/b; off-package PCIe-class SerDes ~11 pJ/b. Modern short-reach die-to-die 0.3 pJ/b class (JSSC 2016 doi 10.1109/JSSC.2016.2596773; JSSC 2023 doi 10.1109/JSSC.2022.3232024).",
 uncore="Rome: ~55 W of package power is uncore/IO-die and other overhead with one core active (AnandTech-derived forum analysis); Genoa: IO-die power ~116-126 W in leaked platform data (wccftech). Both are secondary sources; used only to bound the A: data-movement share.",
 wires="Dally et al. VLSI 2018: on-chip wires 20-40 fJ/bit-mm (already used in gpu-v5).",
 dram="O'Connor et al. MICRO 2017: HBM2 ~3.9 pJ/b total, of which ~0.3 pJ/b I/O (for scale only).")
BASE=dict(name="AMD EPYC 9965 (public spec)",cores=192,tdp_W=500,mem_GBs=614,price_usd=11988,lat_dram_ns=(115,129),lat_c2c_inter_ns=150,lat_c2c_intra_ns=45,ccds=12)
BASE2=dict(name="Intel Xeon 6980P (public spec)",cores=128,tdp_W=500,mem_GBs=844.8,price_usd=13955)
# ---------------- A: assumption ranges (low, base, high) ----------------
A=dict(
 static=(0.20,0.25,0.30),        # A: static/leakage share of package power at full load
 s_dm=(0.20,0.27,0.35),          # A: data-movement share (fabric + IO die + memory controller/PHY), bounded by the uncore anchors above
 f_d2d=(0.25,0.35,0.45),         # A: share of data-movement power in die-to-die links (CCD<->IO die)
 phy=(0.50,0.65,0.80),           # A: share of die-to-die power that is the PHY (the part the optical hop replaces); routing logic stays
 e_d2d=(0.5,1.2,2.0),            # A: baseline die-to-die energy pJ/b (modern 0.3-0.5 to 2 pJ/b anchor)
 f_mesh=(0.20,0.28,0.35),        # A: share of data-movement power in long on-die wires (IO-die crossbar, L3 mesh)
 dmax=(15.0,22.0,30.0),          # A: longest on-die route on the IO die (mm); routes uniform 0..dmax
 wire_fJ=(20.0,30.0,40.0),       # sourced range (Dally)
 act=(0.25,0.50,0.75),           # A: average link activity (laser gating saving read from the fresh G.save_frac model)
 gb=(0.02,0.04,0.06),            # A: dynamic-power cut from the latch activity signal (predictive VR guardband 1-3 % V -> 2-6 % P) - lower than gpu-v5's 6 % base
 lat_fabric_ns=(8.0,12.0,18.0),  # A: one CCD<->IO-die crossing incl. SerDes serialise/deserialise (part of the measured 115-129 ns)
 lat_opt_ns=(1.0,2.0,3.0),       # A: optical crossing: modulator + flight (~6 ps/mm) + HoldGate latch, no SerDes/DSP
 lat_phy_ns=(8.0,12.0,16.0),     # A: DDR5 PHY + DIMM buffer round trip (removed only with on-package towers)
 lat_tower_ns=(3.0,5.0,8.0),     # A: tower optical hop + latch round trip
 load_q_ns=(31,35,39),           # sourced: loaded-latency increase (Chips and Cheese)
 q_cut=(0.30,0.50,0.70),         # A: share of the loaded increase removed by fabric bandwidth headroom
)
HZ=("today","near","ceiling")
def e_opt(h,act):
    L=g6["link_pJ"](h,gate=False); save=G.save_frac(act,"bursty")[0]
    return L["tx"]+L["latch"]+L["clk"]+L["tune"]+L["laser"]*(1-save)
def mesh_save(dmax,wire,eo):
    # fraction of long-wire energy saved when routes longer than break-even go optical (same form as gpu-v5 gpu_saving)
    d0=eo*1000/wire; tot=wire*dmax**2/2
    if d0>=dmax: return 0.0,d0
    saved=wire*(dmax**2-d0**2)/2-eo*1000*(dmax-d0); return saved/tot,d0
def power(p,h):
    eo=e_opt(h,p["act"]); sd=max(0.0,1-eo/p["e_d2d"]); sm,d0=mesh_save(p["dmax"],p["wire_fJ"],eo)
    s=p["s_dm"]*(p["f_d2d"]*p["phy"]*sd+p["f_mesh"]*sm)
    s+= (1-p["static"]-s)*p["gb"]
    return dict(save=s,perf_x=(1-p["static"])/(1-p["static"]-s),e_opt=eo,d2d_save=sd,mesh_save=sm,breakeven_mm=d0)
def latency(p,towers):
    l0=(BASE["lat_dram_ns"][0]+BASE["lat_dram_ns"][1])/2
    d=2*(p["lat_fabric_ns"]-p["lat_opt_ns"])             # memory path: request crosses CCD->IO die once, response crosses back once
    if towers: d+=p["lat_phy_ns"]-p["lat_tower_ns"]
    c2c=4*(p["lat_fabric_ns"]-p["lat_opt_ns"])            # inter-CCD: out of CCD A, into IO die, out, into CCD B (round trip = 4 crossings)
    loaded=p["load_q_ns"]*p["q_cut"]
    return dict(dram_unloaded_cut_ns=d,dram_unloaded_pct=d/l0,c2c_cut_ns=c2c,c2c_pct=c2c/BASE["lat_c2c_inter_ns"],loaded_extra_cut_ns=loaded)
def pick(i): return {k:v[i] for k,v in A.items}
def mc(h,towers,N=20000,seed=20261116):
    rnd=random.Random(seed); out=[]
    for _ in range(N):
        p={k:rnd.triangular(v[0],v[2],v[1]) for k,v in A.items}
        a=power(p,h); b=latency(p,towers); out.append((a["save"],a["perf_x"],b["dram_unloaded_pct"],b["c2c_pct"],b["dram_unloaded_cut_ns"]))
    q=lambda i,pc:sorted(x[i] for x in out)[int(pc*(N-1))]
    return {n:dict(p10=round(q(i,0.10),4),p50=round(q(i,0.50),4),p90=round(q(i,0.90),4)) for i,n in enumerate(("power_saved_frac","same_power_perf_x","dram_latency_cut_frac","c2c_latency_cut_frac","dram_latency_cut_ns"))}
# ---------------- on-package memory towers for the CPU (fresh ceiling-v4 tower model) ----------------
def towers(gen_key,cpu_W,n_tw=(2,4),widths=(1024,2048,4096)):
    gen=gen_key.split("|")[0]; K=dict(C4[gen_key]["knobs"]); K.update(topP=0,intercept=None)
    rows=[]
    for n in n_tw:
        for w in widths:
            g["GPU"][gen]=cpu_W; g["GPU_FLUX"][gen]=cpu_W/1600; g["_C"].clear      # clear cache: GPU/CPU watts are not in the cache key (known v4 bug)
            x=g["ev"]("P",w,gen,dict(K,around=n))
            mem_W=x["pkg_W"]-cpu_W
            rows.append(dict(gen_key=gen_key,towers=n,bits_per_tower=w,rate_Gbps=x["rate"],TBs=round(n*x["TBs"],2),x_vs_EPYC_DDR5=round(n*x["TBs"]*1000/BASE["mem_GBs"],1),
                             x_vs_Xeon_MRDIMM=round(n*x["TBs"]*1000/BASE2["mem_GBs"],1),tower_W=round(mem_W),pkg_W=round(x["pkg_W"]),wall_W=round(x["wall_W"]),
                             margin=x["margin"],ok=x["ok"],pJ_per_bit_mem_side=round(mem_W/(n*x["TBs"]*8),3) if x["TBs"] else None))
    return rows
# ---------------- cost / yield / time (A, from base-v6 tier constants where they exist) ----------------
def cost(p50save):
    T={"tiles":(12+4,12+4),"tile_usd":(25,75),"laser_usd":(50,150),"base_premium_usd":(50,200),"test_usd":(20,60)}   # A: none of these are quotes
    y_attach=0.995; yb={"B0opt":0.98,"B2":0.80}   # base-v6 tiers_v6 constants (TSMC >98 % claim; glass 75-85 % industry view)
    res={}
    for base in ("B0opt","B2"):
        n=16; y=yb[base]*y_attach**n
        add=[T["tiles"][i]*T["tile_usd"][i]+T["laser_usd"][i]+(T["base_premium_usd"][i] if base=="B2" else 0)+T["test_usd"][i] for i in (0,1)]
        cogs0=(BASE["price_usd"]*(1-0.56),BASE["price_usd"]*(1-0.50))   # A: CPU gross margin 50-56 % (company-level, not per SKU)
        y0=0.985   # A: package assembly yield of today's organic multi-die CPU package (not published)
        eff=[(cogs0[i]+add[i])/(y/y0)-cogs0[i] for i in (0,1)]     # yield loss also scraps the CPU dies already attached (relative to today's y0)
        res[base]=dict(package_yield=round(y,3),baseline_package_yield_A=y0,added_cost_usd=[round(v) for v in add],added_cost_per_good_unit_incl_scrapped_dies_usd=[round(v) for v in eff],
                       baseline_cogs_usd=[round(v) for v in cogs0],months_first_unit={"B0opt":18,"B2":30}[base],ramp_months=(6,12))
    return res
if __name__=="__main__":
    out=dict(sources=SRC,baseline=BASE,baseline2=BASE2,assumptions=A,link_pJ={h:g6["link_pJ"](h) for h in HZ},
             e_opt_at_activity={h:{a:round(e_opt(h,a),3) for a in (0.25,0.5,0.75,1.0)} for h in HZ})
    out["corners"]={h:{c:dict(power=power(pick(i),h),latency_ddr5=latency(pick(i),False),latency_towers=latency(pick(i),True)) for i,c in enumerate(("low","base","high"))} for h in HZ}
    out["monte_carlo"]={h:dict(ddr5_kept=mc(h,False),with_towers=mc(h,True)) for h in HZ}
    out["fabric_headroom"]={f"{fio}":round(80*fio/(0.040**2)*18/8000*1000,0) for fio in (0.01,0.02,0.05)}   # A: 80 mm2 CCD, I/O area fraction, 40 um pitch, 18 Gb/s -> GB/s per CCD
    out["fabric_baseline_GBs_per_CCD"]=dict(read=128,note="GMI-wide 64 B/clk at ~2 GHz FCLK (Chips and Cheese); GMI-narrow 64 GB/s read")
    out["towers"]=towers("Gen-1|today",BASE["tdp_W"])+towers("Gen-2|near",BASE["tdp_W"])
    out["cost"]=cost(out["monte_carlo"]["today"]["ddr5_kept"]["power_saved_frac"]["p50"])
    # second method check: Monte-Carlo median must sit between the low and high corners
    chk={}
    for h in HZ:
        lo=out["corners"][h]["low"]["power"]["save"]; hi=out["corners"][h]["high"]["power"]["save"]; md=out["monte_carlo"][h]["ddr5_kept"]["power_saved_frac"]["p50"]
        chk[h]=dict(low=round(lo,4),median=md,high=round(hi,4),between=lo<=md<=hi)
    out["second_method"]=chk
    json.dump(out,open(os.path.join(H,"..","results","cpu_sim.json"),"w"),indent=1,default=str)
    for h in HZ: print(h,"corners",{c:round(out["corners"][h][c]["power"]["save"],4) for c in ("low","base","high")},"MC",out["monte_carlo"][h]["ddr5_kept"]["power_saved_frac"],out["monte_carlo"][h]["with_towers"]["dram_latency_cut_frac"])
    for r in out["towers"]: print(r)
    print(json.dumps(out["cost"])); print(chk)
