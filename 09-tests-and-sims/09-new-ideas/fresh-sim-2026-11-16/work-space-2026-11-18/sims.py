#!/usr/bin/env python3
"""PHASE 2 (sims) 18 Nov 2026 PT, run AFTER content.py was final. Seed 3203. Reuses the saved models read-only (work-a13-levers copy, ceiling-v4, base-v6 results).
Nothing here edits a model file. Every assumption is tagged A. Outputs: results/space_sims.json and charts/*.png"""
import sys, json, math, re, itertools, os, time
from pathlib import Path
H = Path("/workspace/legal/09-new-ideas/fresh-sim-2026-11-16"); OUT = Path(__file__).resolve.parent
(OUT/"results").mkdir(exist_ok=True); (OUT/"charts").mkdir(exist_ok=True)
sys.argv = [sys.argv[0]]
import importlib.util
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
spec = importlib.util.spec_from_file_location("a13", H/"sims/a13_gen1_levers_run_2026_11_17.py"); a13 = importlib.util.module_from_spec(spec); spec.loader.exec_module(a13)
Gmod = a13.Gmod; WORK = a13.WORK
Gmod["load_work"](WORK); Gw, _, W = Gmod["WORKS"][WORK]; g = Gw["g"]
cells = Gmod["load_cells"](WORK, "base_cells")
BV6 = H/"work-merged/prism-concept/base-v6/results"
RES = {"seed": 3203, "made": time.strftime("%d %b %Y %I:%M %p PT")}
MIN_PITCH = g["MIN_PITCH"]; RES["MIN_PITCH_um"] = MIN_PITCH
TIER_GPU_MM2 = {"T1 Edge":200,"T2 Workstation":750,"T3 Datacentre":1600,"T4 Hyperscale":3200}   # from base_v6.py line 60 (A there)
EP_FLUX_MAX = 1.0; SPARE = {"C":0.05,"M":0.20,"P":0.05}; BINF = {"C":0.80,"M":0.90,"P":1.0}   # base_v6.py (A there)
HBM_SLOT = (12.8, 11.0); SLOT_A = HBM_SLOT[0]*HBM_SLOT[1]

# ---------- G: tower footprint, shapes, edge capacity ----------
def ell_perim(a,b): h=((a-b)/(a+b))**2; return math.pi*(a+b)*(1+3*h/(10+math.sqrt(4-3*h)))
shapes = {}
def add(name, outer, P, silicon=121.0, inner=0.0, tile=1.0, bbox=None, note=""):
    shapes[name] = dict(outer_mm2=round(outer,1), edge_perimeter_mm=round(P,1), inner_perimeter_mm=round(inner,1), silicon_mm2=silicon,
                        own_bbox_mm2=round(bbox if bbox else outer,1), own_bbox_fill=round(outer/(bbox if bbox else outer),3), plane_tiling_fill=tile, note=note)
add("square 1:1", 121, 44.0, note="model SHAPE square (11 x 11)")
add("rect4 4:1", 121, 55.0, note="model SHAPE rect4 (5.5 x 22)")
add("rect8 8:1", 121, 70.0, note="model SHAPE rect8")
w=math.sqrt(121/1.618); add("golden 1.618:1", 121, 2*(w+121/w), note="the golden-ratio proportion")
w=math.sqrt(121/2.618); add("golden^2 2.618:1", 121, 2*(w+121/w), note="saved shape row 'golden^2'")
b=math.sqrt(121/(2*math.pi)); a=2*b; add("egg/ellipse 2:1", 121, ell_perim(a,b), bbox=4*a*b, tile=round(math.pi/(2*math.sqrt(3)),3), note="ellipse stand-in for egg")
s=math.sqrt(121/(1.5*math.sqrt(3))); add("hexagon / honeycomb", 121, 6*s, bbox=2*s*math.sqrt(3)*s, tile=1.0, note="tiles the plane with no gap; own bounding box fill 0.75")
r=math.sqrt(121/math.pi); add("circle", 121, 2*math.pi*r, bbox=4*r*r, tile=round(math.pi/(2*math.sqrt(3)),3), note="stand-in for round / nautilus outer")
add("hollow 4:1 core 20% (model c20)", 151.2, 61.5, inner=89-61.5, note="model SHAPE hollow_rect4_c20; outer area 151.2 mm2 is 107% of the 140.8 mm2 HBM4-class slot")
add("hollow 4:1 core 30% (model c30)", 172.9, 65.7, inner=101.7-65.7, note="model SHAPE hollow_rect4_c30; outer area 172.9 mm2 is 123% of the slot")
core = SLOT_A-121.0
add("slot-fill hollow 12.8x11 (core %.1f%%)" % (100*core/SLOT_A), SLOT_A, 2*(HBM_SLOT[0]+HBM_SLOT[1]), inner=2*math.sqrt(math.pi*core)*0+4*math.sqrt(core), note="THIS PASS: core sized so 121 mm2 of silicon plus the core equals the slot exactly (square core stand-in)")
for nm, sh in shapes.items:
    sh["edge_channels_per_row_at_min_pitch"] = int(sh["edge_perimeter_mm"]*1000//MIN_PITCH)
    sh["silicon_fill_of_HBM_slot"] = round(121.0/SLOT_A,3) if sh["outer_mm2"]<=SLOT_A+0.01 and nm.startswith(("square","slot")) else None
    sh["perimeter_per_area_mm_per_mm2"] = round(sh["edge_perimeter_mm"]/sh["outer_mm2"],3)
RES["G_shapes"] = shapes
RES["G_slot"] = dict(slot_mm=HBM_SLOT, slot_mm2=SLOT_A, silicon_mm2=121.0, silicon_fill=round(121/SLOT_A,4), leftover_mm2=round(SLOT_A-121,1), leftover_pct=round(100*(SLOT_A-121)/SLOT_A,1),
    shaft_strip_mm2_at_52_wg=round(52*0.025*11,2), note="52 shaft waveguides at 25 um = 1.3 mm wide strip on an 11 mm column")
# shaft strip for the preferred widths
RES["G_shaft"] = {n: dict(strip_mm=round(n*0.025,3), strip_mm2=round(n*0.025*11,2), pct_of_121=round(100*n*0.025*11/121,1)) for n in (1,8,40,52,60,128,512)}

# ---------- P: package edge packing (towers beside the GPU) ----------
def best_edge(L, gap, A=12.8, B=11.0):
    best=None
    for na in range(0,6):
        for nb in range(0,6):
            n=na+nb
            if n==0: continue
            need=na*A+nb*B+(n-1)*gap
            if need<=L+1e-9:
                key=(n, -(L-need)); 
                if best is None or key>best[0]: best=(key,dict(n=n,n12_8=na,n11=nb,used_mm=round(need,2),leftover_mm=round(L-need,2),leftover_pct=round(100*(L-need)/L,1)))
    return best[1] if best else None
# GPU die about 800 mm2 (D, CONCEPT 23.16); reticle 26 x 33 mm = 858 mm2 (D): die 26 x 30.8 mm
pk = {}
for L,lab in ((30.8,"long edge 30.8 mm"),(26.0,"short edge 26.0 mm")):
    pk[lab] = {f"gap {gp} mm (A)": best_edge(L,gp) for gp in (0.5,1.0,2.0)}
    for ln,nm in ((12.8,"all towers with 12.8 mm along the edge"),(11.0,"all towers with 11 mm along the edge")):
        n=int((L+1.0)//(ln+1.0)); used=n*ln+(n-1)*1.0
        pk[lab][nm+" (gap 1.0)"]=dict(n=n,used_mm=round(used,2),leftover_mm=round(L-used,2),leftover_pct=round(100*(L-used)/L,1))
RES["P_edge"] = pk

# ---------- L: latch placement, counts, timing, gating group ----------
def deliv(path):
    d=json.load(open(path))["cells"]; return {k:{L:v["v6"][L]["delivered_TBs"] for L in "CMP"} for k,v in d.items}
def knobs(path):
    d=json.load(open(path))["cells"]; return {k:(v["v6_knobs"]["endpoint_pitch_um"],v["v6_knobs"]["io_area_frac"]) for k,v in d.items}
KP=knobs(BV6/"base_cells.json"); KB=knobs(BV6/"variants"/"latch_both.json"); KR=knobs(BV6/"variants"/"latch_rx.json")
pref=deliv(BV6/"base_cells.json"); both=deliv(BV6/"variants"/"latch_both.json"); rx=deliv(BV6/"variants"/"latch_rx.json")
rows=[]; 
for k in pref:
    for L in "CMP":
        rows.append(dict(cell=k,line=L,hub=pref[k][L],rx=rx[k][L],both=both[k][L],both_pct=round(100*(both[k][L]/pref[k][L]-1),1) if pref[k][L] else None,knobs_same=bool(KP[k]==KB[k]),rx_pct=round(100*(rx[k][L]/pref[k][L]-1),1) if pref[k][L] else None))
same=[r for r in rows if r["knobs_same"]]
RES["L_place_saved"]=dict(rows=rows, n_rows=len(rows), n_same_knobs=len(same), worst_both_pct_same_knobs=min(r["both_pct"] for r in same), worst_rx_pct=min(r["rx_pct"] for r in rows),
                          both_never_better_same_knobs=all(r["both"]<=r["hub"]+1e-9 for r in same), rx_equals_hub=all(abs(r["rx"]-r["hub"])<=0.05 for r in rows),
                          n_both_loses_same_knobs=sum(1 for r in same if r["both_pct"]<-0.05),
                          knob_artefact_rows=[(r["cell"],r["line"],r["both_pct"]) for r in rows if (not r["knobs_same"])])
# in-tower extra latches: heat room per tower from ev
E_LATCH=0.005   # pJ/b (D)
cfgs=[]
for key,c in cells.items:
    gen,lv,tier=key.split("|"); kn={k:v for k,v in c["v6_knobs"].items if k not in ("endpoint_pitch_um","io_area_frac")}
    K,f,gW0,cap0=Gw["run"](gen,lv,tier,kn); K=dict(K)
    for k,v in kn.items:
        if k in ("inlet","margin","around","topP","shape","loss_cut"): K[k]=v
    for line in "CMP":
        v=c["v6"][line]; g["GPU"][gen]=c["gpu_W"]; g["GPU_FLUX"][gen]=c["gpu_W"]/1600; g["_C"].clear; a13.set_seed(g,3203)
        x=g["ev"](line,v["bits"],gen,K,stacks=4)
        cfgs.append(dict(key=key,gen=gen,level=lv,tier=tier,line=line,bits=v["bits"],rate=v["rate"],n=v["n"],K=K,x=x,v=v,c=c))
latch=[]
for cf in cfgs:
    x=cf["x"]; P=x["instack"]; mg=x["margin"]/100
    ceil_W=P/(1-mg) if mg<1 else None; need=1-(cf["K"]["margin"]+(0.05 if cf["line"]=="M" else 0))
    room=need*ceil_W-P if ceil_W else None
    tb=cf["bits"]*cf["rate"]*1e9; W1=E_LATCH*1e-12*tb
    kmax=int(room//W1) if room is not None and W1>0 else None
    latch.append(dict(key=cf["key"],line=cf["line"],bits=cf["bits"],rate=cf["rate"],ok=x["ok"],instack_W=P,heat_room_W=round(room,1) if room is not None else None,one_latch_set_W=round(W1,3),k_extra_max_heat=kmax,
                      pJ_per_latch_set=E_LATCH))
RES["L_intower"]=latch
RES["L_intower_summary"]=dict(min_kmax=min(l["k_extra_max_heat"] for l in latch if l["k_extra_max_heat"] is not None),
    max_one_latch_W=max(l["one_latch_set_W"] for l in latch), n_cfg=len(latch), n_ok=sum(1 for l in latch if l["ok"]))
# timing: skew budget with k in-tower re-timing latches (A: random per-hop skew, additive in quadrature)
UI=lambda r: 1000.0/r   # ps
tim=[]
for rate in (16,18,25,32):
    for N in (16,32):
        for k in (0,1,2,3,5):
            seg=N/(k+1); budget=0.349*UI(rate)       # 0.349 UI = 19.4 ps at 18 Gb/s (D, CONCEPT 17.7)
            sigma_max=budget/(3*math.sqrt(seg))      # 3-sigma rule (A)
            tim.append(dict(rate=rate,layers=N,k=k,budget_ps=round(budget,1),max_per_hop_sigma_ps=round(sigma_max,2)))
RES["L_timing"]=tim
# gating group size g (A: SOA gate overhead c_g as fraction of one lane's SOA power; lanes independent = worst case, fully correlated = best case)
COMB,SOA,NW,GUARD,IDLE_K,WAKE=0.35,0.65,32,1.15,0.5,0.95
def lane_duty(a,traffic):
    if traffic=="iid": return 1-(1-a)**NW,0.0
    I=IDLE_K*(1-a)*WAKE; return min(1.0,GUARD*a/(1-I)),I
gate=[]
for traffic in ("iid","bursty"):
    for a in (0.10,0.25,0.50):
        d1,I=lane_duty(a,traffic)
        for cg in (0.01,0.03,0.10):
            best=None
            for gsz in (1,2,4,8,16,32,64,128,256):
                duty=1-(1-d1)**gsz               # independent lanes (A, worst case for grouping)
                P=(1-I)*(COMB+SOA*duty)+SOA*cg/gsz*0+cg*SOA/gsz   # gate power per lane = cg*SOA/g
                if best is None or P<best[1]: best=(gsz,P)
            P1=(1-I)*(COMB+SOA*d1)+cg*SOA
            gate.append(dict(traffic=traffic,activity=a,gate_cost_frac=cg,best_group=best[0],power_vs_ungated=round(best[1],3),power_one_gate_per_lane=round(P1,3)))
RES["L_gating_group"]=gate

# ---------- B: endpoint-tile ledger and edge-pitch ledger on the 36 saved configs ----------
led=[]
for cf in cfgs:
    c=cf["c"]; v=cf["v"]; kn=c["v6_knobs"]; tier=cf["tier"]; p=kn["endpoint_pitch_um"]; fio=kn["io_area_frac"]; line=cf["line"]
    A_alloc=TIER_GPU_MM2[tier]*fio
    cap_lanes=A_alloc/(p/1000)**2                          # lanes the allocated area can host
    carried_TBs=min(v["around_TBs"],v["endpoint_cap_TBs"])
    lanes_used=carried_TBs*8000/v["rate"]/BINF[line]       # lanes needed incl. fuse-binning (A in base_v6)
    A_sites=lanes_used*(1+SPARE[line])*(p/1000)**2
    A_heat=v["endpoint_W"]/EP_FLUX_MAX
    A_need=max(A_sites,A_heat)
    tiles=math.ceil(A_need/50.0)
    led.append(dict(key=cf["key"],line=line,pitch_um=p,io_frac=fio,A_alloc_mm2=round(A_alloc,1),A_sites_mm2=round(A_sites,1),A_heat_mm2=round(A_heat,1),
        limit="heat" if A_heat>A_sites else "sites",A_need_mm2=round(A_need,1),waste_mm2=round(A_alloc-A_need,1),waste_pct=round(100*(A_alloc-A_need)/A_alloc,1),
        over_subscribed=bool(A_need>A_alloc+1e-6),tiles_50mm2=tiles,tile_round_waste_mm2=round(tiles*50-A_need,1),
        io_frac_min=round(A_need/TIER_GPU_MM2[tier],3),flux_W_mm2=v["endpoint_W_mm2"],around_TBs=v["around_TBs"],cap_TBs=v["endpoint_cap_TBs"]))
RES["B_endpoint_ledger"]=led
# edge pitch ledger (tower column): pitch from ev vs the 69.4 um rule
pl=[]
for cf in cfgs:
    x=cf["x"]; K=cf["K"]
    pl.append(dict(key=cf["key"],line=cf["line"],shape=K.get("shape","square"),rows=K["rows"],lam=K["lam"],pitch_um=x["pitch"],min_pitch_um=MIN_PITCH,
                   perimeter_slack_pct=round(100*(1-MIN_PITCH/x["pitch"]),1) if x["pitch"]>0 else None,margin_pct=x["margin"],ok=x["ok"]))
RES["B_edge_pitch"]=pl
RES["B_summary"]=dict(
  n=len(led), waste_pct_min=min(l["waste_pct"] for l in led), waste_pct_median=sorted(l["waste_pct"] for l in led)[len(led)//2], waste_pct_max=max(l["waste_pct"] for l in led),
  n_heat_limited=sum(1 for l in led if l["limit"]=="heat"), n_over=sum(1 for l in led if l["over_subscribed"]),
  n_zero_waste=sum(1 for l in led if abs(l["waste_pct"])<=1.0),
  edge_slack_min=min(p["perimeter_slack_pct"] for p in pl), edge_slack_median=sorted(p["perimeter_slack_pct"] for p in pl)[len(pl)//2], edge_slack_max=max(p["perimeter_slack_pct"] for p in pl),
  n_edge_infeasible=sum(1 for p in pl if p["pitch_um"]<MIN_PITCH))

# ---- line-specific endpoint area re-size (reuses base_v6 formulas) ----
EP_PJ={"today":0.005+0.03+0.05,"near":0.005+0.02+0.03,"ceiling":0.005+0.01+0.01}
HZ={("Gen-1","Value"):"today",("Gen-1","Middle"):"near",("Gen-1","Best"):"ceiling",("Gen-2","Value"):"near",("Gen-2","Middle"):"near",("Gen-2","Best"):"ceiling"}
HUB_W={"T1 Edge":0.5,"T2 Workstation":0.5,"T3 Datacentre":2.0,"T4 Hyperscale":2.0}
FIO=[0.15,0.25,0.35,0.50]
resize=[]
for cf in cfgs:
    c=cf["c"]; v=cf["v"]; kn=c["v6_knobs"]; tier=cf["tier"]; p=kn["endpoint_pitch_um"]; line=cf["line"]; h=HZ[(cf["gen"],cf["level"])]
    def deliver(fio):
        cap=TIER_GPU_MM2[tier]*fio/(p/1000)**2*v["rate"]/8000*BINF[line]
        carried=min(v["around_TBs"],cap)
        Wt=carried*8e12*(EP_PJ[h])*1e-12+HUB_W[tier]; flux=Wt/(TIER_GPU_MM2[tier]*fio)
        eff=v["TBs"]-v["around_TBs"]+carried if flux<=EP_FLUX_MAX else v["TBs"]-v["around_TBs"]
        return dict(fio=fio,cap=round(cap,1),W=round(Wt),flux=round(flux,2),delivered=round(eff,1))
    base=deliver(kn["io_area_frac"])
    best=max((deliver(f) for f in FIO),key=lambda d:(d["delivered"],-d["fio"]))
    # smallest fraction that reaches the best delivered value
    ok=[d for d in (deliver(f) for f in FIO) if d["delivered"]>=best["delivered"]-0.05]; small=min(ok,key=lambda d:d["fio"])
    resize.append(dict(key=cf["key"],line=line,saved_io=kn["io_area_frac"],saved_delivered=v["delivered_TBs"],recomputed_saved=base["delivered"],best_io=small["fio"],best_delivered=small["delivered"],
                       gain_TBs=round(small["delivered"]-v["delivered_TBs"],1),gain_pct=round(100*(small["delivered"]/v["delivered_TBs"]-1),1),best_flux=small["flux"],extra_W=small["W"]-base["W"]))
RES["B_resize"]=resize
RES["B_resize_summary"]=dict(n_improved=sum(1 for r in resize if r["gain_pct"]>0.05),max_gain_pct=max(r["gain_pct"] for r in resize),
    mean_gain_pct_improved=round(sum(r["gain_pct"] for r in resize if r["gain_pct"]>0.05)/max(1,sum(1 for r in resize if r["gain_pct"]>0.05)),1),
    recompute_mismatch=[(r["key"],r["line"],r["saved_delivered"],r["recomputed_saved"]) for r in resize if abs(r["saved_delivered"]-r["recomputed_saved"])>0.2][:6],
    n_recompute_mismatch=sum(1 for r in resize if abs(r["saved_delivered"]-r["recomputed_saved"])>0.2))
# ---- tile size ladder: round-up waste ----
tl={}
for t in (6.25,12.5,25.0,50.0,100.0):
    tot=0;nd=0
    for l in led:
        need=l["A_need_mm2"]; tiles=math.ceil(need/t); tot+=(tiles*t-need)/need; nd+=1
    tl[str(t)]=round(100*tot/nd,1)
RES["B_tile_ladder_mean_roundup_waste_pct"]=tl
tt={}
for tier in TIER_GPU_MM2:
    xs=[l for l in led if l["key"].split("|")[2]==tier]
    tt[tier]={str(t):round(100*sum((math.ceil(l["A_need_mm2"]/t)*t-l["A_need_mm2"])/l["A_need_mm2"] for l in xs)/len(xs),1) for t in (6.25,12.5,25.0,50.0,100.0)}
RES["B_tile_ladder_by_tier"]=tt
json.dump(RES,open(OUT/"results"/"space_sims_part1.json","w"),indent=1,default=str)
print("part1 done"); 
print(json.dumps({k:RES[k] for k in ("G_slot","L_intower_summary","B_summary")},indent=1))
print({k:v for k,v in RES["L_place_saved"].items if k!="rows"})
