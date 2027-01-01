#!/usr/bin/env python3
"""base-v6 combination tiers (the standing rule, 16 Nov 2026 : when selection open "all", claim every option AND find
BEST-IN-SLOT, CHEAPEST/FASTEST-TO-MAKE and justified in-between tiers). 486 combos = base(3) x paths(3) x latch(3) x light(3) x links(2) x signal(3),
for Gen-1 and Gen-2. Package results come from the saved fix-check runs (27 package combos in results/variants + results/base_cells.json);
rack results are recomputed here with base_v6.rack(). A 3 % link-protection derate is applied to every TB/s figure.
COST and TIME-TO-MAKE are RELATIVE, ASSUMPTION-DRIVEN INDICES (A:), not quotes. Writes ../results/tiers_v6.json"""
import json,os,sys,math,itertools
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); import base_v6 as B
R=os.path.join(H,"..","results"); V=os.path.join(R,"variants")
DERATE=0.97
BASES=("B2","B1","B0opt"); TPS=("lane","tile","lane+tile"); LATCH=("rx","both","hub"); LIGHT=("shelf","tray","tray+backup"); LINKS=("fibre_gated","package_only"); SIG=(1,2,3)
ALIAS={("B2","lane+tile","hub"):"pref",("B1","lane+tile","hub"):"base_B1",("B0opt","lane+tile","hub"):"base_B0opt",("B2","lane","hub"):"tp_lane",
       ("B2","tile","hub"):"tp_tile",("B2","lane+tile","rx"):"latch_rx",("B2","lane+tile","both"):"latch_both"}
def load(b,tp,la):
    n=ALIAS.get((b,tp,la))
    if n=="pref": return json.load(open(os.path.join(R,"base_cells.json")))
    return json.load(open(os.path.join(V,(n or f"c__{b}__{tp}__{la}")+".json")))
PK={(b,tp,la):load(b,tp,la) for b in BASES for tp in TPS for la in LATCH}
# ---- A: cost / yield / time assumptions (relative indices) ----
C_AREA={"B0opt":1.0,"B2":0.7,"B1":2.5}
GLASS_C=float(os.environ.get("GLASS_C","0.7")); C_AREA["B2"]=GLASS_C; SUFFIX="" if GLASS_C==0.7 else f"_glass{GLASS_C:g}"   # sensitivity runs write separate files           # A: relative base cost per mm2 (organic + Si bridges = 1.0; glass panel lower per area per industry claims; stitched active Si higher)
Y_BASE={"B0opt":0.98,"B2":0.80,"B1":0.13}        # sourced/assumed (TSMC claim >98 %; glass 75-85 % industry view; large Si raw ~13 % at D0 0.05/cm2, A)
C_TILE=30.0; Y_ATTACH=0.995                      # A: one ~50 mm2 known-good light tile = 30 base-mm2 units; 99.5 % per attach
TP_TILE_F={"lane":1.0,"tile":1.10,"lane+tile":1.10}; TP_BASE_F={"lane":1.05,"tile":1.0,"lane+tile":1.05}   # A: in-tile paths +10 % tile cost; lane paths +5 % base routing
LATCH_TILE_F={"rx":1.0,"both":1.05,"hub":1.0}; HUB_TILES={"rx":0,"both":0,"hub":1}                         # A
C_LASER_KW={"shelf":40.0,"tray":46.0,"tray+backup":52.0}    # A: units per kW of off-package laser (tray sources smaller/more of them; backup adds a shelf)
C_NET_KW={"fibre_gated":30.0,"package_only":20.0}            # A: units per kW-equivalent of link hardware (custom no-DSP lanes vs bought standard optics), x network TB/s below
C_NET_TBS={"fibre_gated":0.8,"package_only":1.0}             # A: units per TB/s of network bandwidth
C_SIG={1:0.0,2:0.01,3:0.02}                                  # A: controls/storage-electronics share of package cost
T_BASE={"B0opt":12,"B2":24,"B1":18}; T_TP={"lane":9,"tile":12,"lane+tile":12}; T_LATCH={"rx":9,"both":10,"hub":12}
T_LIGHT={"shelf":9,"tray":12,"tray+backup":15}; T_LINK={"package_only":6,"fibre_gated":15}; T_SIG={1:6,2:9,3:12}; T_INT=6   # A: months; tracks run in parallel, +6 integration
YIELD_MIN=0.50   # A: cost screen (system check)
DROOP={"hub":1.5,"rx":3.0,"both":3.0}; DROOP_LIM=3.0; DROOP_GUARD=1.0   # results/system_check_v6.json (LAB); A: tiers above the cheapest need >= 1 point of droop guard band
REL={"shelf":"N+1 shelf: single failure tolerated","tray":"single laser failure takes the tray down (0.35 h/tray-yr, A)","tray+backup":"fail-operational"}
GEN_CELLS={g:[k for k in PK[("B2","lane+tile","hub")]["cells"] if k.startswith(g)] for g in ("Gen-1","Gen-2")}
def tiles(c,tier,la): kn=c["v6_knobs"]; return math.ceil(B.TIER_GPU_MM2[tier]*kn["io_area_frac"]/50)+kn["around"]+HUB_TILES[la]
def pkg_cost(c,tier,b,tp,la):
    a=B.TIER_PKG_MM[tier][0]*B.TIER_PKG_MM[tier][1]; n=tiles(c,tier,la)
    y=Y_BASE[b]*Y_ATTACH**n
    base=a*C_AREA[b]*TP_BASE_F[tp]; til=n*C_TILE*TP_TILE_F[tp]*LATCH_TILE_F[la]
    return (base+til)/y,y,n
def rack_lev(light,link,sig): return dict(v800=True,base_ivr=True,links=link,light=light,signal=sig)
def rack_second(c,tier,lev):
    """SECOND METHOD: per-package wall power rebuilt from the board/package fields without calling base_v6.rack()."""
    x=c["v6"]["P"]; h=c["horizon"]; mem=x["delivered_TBs"]
    fib=B.FIBRES[h]*B.FIB_LAM[h]*B.FIB_RATE[h]/8000; net=min(B.NET_RATIO*mem,fib)
    sg=B.SIGNAL[lev["signal"]]; u=sg["u"]
    pj=(5.6/u) if lev["links"]=="package_only" else ({"today":1.0,"near":0.8,"ceiling":0.6}[h]*(1+0.10*(1-u)/u))
    netk=net*8*pj/1000                                   # TB/s * 8 bit * pJ/b -> kW
    laser=(x["wall_kW"]-x["pkg_kW"]+x["base_laser_kW"])*B.LIGHT_F[lev["light"]]*sg["laser"]
    eff=0.975*0.91*0.99; cpu=0.3*B.TRAY.get(tier,dict(cpus=1))["cpus"]/B.TRAY.get(tier,dict(pkgs=1))["pkgs"]
    per=((x["pkg_kW_with_base"]+netk/2)/eff+netk/2+laser+cpu)*(1+sg["pump"])*sg["store_loss"]
    avail=B.RACK_KW[tier]*0.93*sg["feed"]; return avail/per*mem/B.RACK_KW[tier],per,netk     # unfloored (the floor can flip by one package on rounding)
gm=lambda v:math.exp(sum(math.log(max(x,1e-9)) for x in v)/len(v))
ROWS=[]; dev2=dict(pkg=0.0,rack=0.0)
for (b,tp,la),d in PK.items():
    for light,link,sig in itertools.product(LIGHT,LINKS,SIG):
        lev=rack_lev(light,link,sig)
        for gen in ("Gen-1","Gen-2"):
            pk=[];rk=[];rku=[];cost=[];yl=[];order=True;cells={}
            for k in GEN_CELLS[gen]:
                c=d["cells"][k]; tier=k.split("|")[2]; x=c["v6"]["P"]
                order&=c["v6"]["order_ok"]
                # second method, package: delivered = built - around + min(around, endpoint cap) if heat ok
                alt=min(x["TBs"],x["TBs"]-x["around_TBs"]+min(x["around_TBs"],x["endpoint_cap_TBs"])) if x["endpoint_W_mm2"]<=B.EP_FLUX_MAX else x["TBs"]-x["around_TBs"]
                dev2["pkg"]=max(dev2["pkg"],abs(alt-x["delivered_TBs"])/max(x["delivered_TBs"],1e-6))
                cst,y,nt=pkg_cost(c,tier,b,tp,la)
                if tier in B.RACK_KW:
                    r=B.rack(c,tier,lev); s2,per2,netk2=rack_second(c,tier,lev)
                    dev2["rack"]=max(dev2["rack"],abs(s2-r["TBs_per_kW_unfloored"])/max(r["TBs_per_kW_unfloored"],1e-9) if x["delivered_TBs"]>0 else 0)
                    rk.append(r["TBs_per_kW"]*DERATE); rku.append(r["TBs_per_kW_unfloored"]*DERATE)
                    lcost=r["laser_kW_per_pkg"]*C_LASER_KW[light]; ncost=B.board(c)["net"]["design_gated"]["net_TBs"]*C_NET_TBS[link]
                    cst=(cst+lcost+ncost)*(1+C_SIG[sig])
                    cells[k]=dict(pkg_TBs=round(x["delivered_TBs"]*DERATE,1),rack_TBs_kW=round(r["TBs_per_kW"]*DERATE,1),rack_unfl=round(r["TBs_per_kW_unfloored"]*DERATE,1),
                                  x_NVL72=round(r["TBs_per_kW"]*DERATE/(1400/227),1),pkgs=r["pkgs"],yield_=round(y,3),cost=round(cst),cost_per_TBs=round(cst/max(x["delivered_TBs"]*DERATE,1e-6),3))
                else:
                    cells[k]=dict(pkg_TBs=round(x["delivered_TBs"]*DERATE,1),yield_=round(y,3),cost=round(cst),cost_per_TBs=round(cst/max(x["delivered_TBs"]*DERATE,1e-6),3))
                pk.append(x["delivered_TBs"]*DERATE); cost.append(cst/max(x["delivered_TBs"]*DERATE,1e-6)); yl.append(y)
            t=max(T_BASE[b],T_TP[tp],T_LATCH[la],T_LIGHT[light],T_LINK[link],T_SIG[sig])+T_INT
            ROWS.append(dict(gen=gen,base=b,tp=tp,latch=la,light=light,links=link,signal=sig,pkg_gm=gm(pk),rack_gm=gm(rk),rack_unfl_gm=gm(rku),cost_per_TBs_gm=gm(cost),
                             min_yield=min(yl),months=t,order_ok=order,cells=cells,reliability=REL[light]))
def feasible(r,b1_allowed=False,strict_rel=True,guard=False):
    if not r["order_ok"]: return False,"C<M<P fails"
    if r["base"]=="B1" and not b1_allowed: return False,f"yield {r['min_yield']*100:.0f} % < 50 % screen"
    if r["min_yield"]<YIELD_MIN and not (r["base"]=="B1" and b1_allowed): return False,f"yield {r['min_yield']*100:.0f} % < 50 %"
    if strict_rel and r["light"]=="tray": return False,"single laser failure takes a tray down"
    if guard and DROOP_LIM-DROOP[r["latch"]]<DROOP_GUARD: return False,f"core droop {DROOP[r['latch']]} % = {DROOP_LIM} % limit, no guard band (A: >= {DROOP_GUARD} pt needed above the cheapest tier)"
    return True,""
def key_best(r): return (round(r["pkg_gm"],0),round(r["rack_unfl_gm"],1),r["latch"]=="hub",-r["cost_per_TBs_gm"],-r["months"])
# tie-break after TB/s and TB/s per kW: the hub tile (the preferred latch, 6:18 PM) keeps 1.5 % droop vs 3.0 % at the limit without it (system check)
def key_fast(r): return (r["months"],r["cost_per_TBs_gm"],-r["pkg_gm"])
def perf(r,ref): return math.sqrt(r["pkg_gm"]/ref["pkg_gm"]*r["rack_unfl_gm"]/ref["rack_unfl_gm"])
def tiers(gen,b1=False,strict=True):
    F0=[r for r in ROWS if r["gen"]==gen and feasible(r,b1,strict)[0]]          # cheapest tier may sit at the droop limit (LAB)
    F=[r for r in F0 if feasible(r,b1,strict,True)[0]]                           # best-in-slot and in-between tiers need the droop guard band
    best=max(F,key=key_best); fast=min(F0,key=key_fast); fast_guard=min(F,key=key_fast)
    # why nothing beats best: any combo (feasible or not) better on either metric
    beaters=[]
    for r in ROWS:
        if r["gen"]!=gen or r is best: continue
        if r["pkg_gm"]>best["pkg_gm"]*1.0005 or r["rack_unfl_gm"]>best["rack_unfl_gm"]*1.0005:
            ok,why=feasible(r,b1,strict,True)
            beaters.append(dict(combo=label(r),pkg=round(r["pkg_gm"],1),rack=round(r["rack_unfl_gm"],2),feasible=ok,
                                why=why if not ok else ("lower package TB/s" if r["pkg_gm"]<best["pkg_gm"]*0.9995 else "ties package TB/s, so it loses on the tie-break")))
    # Pareto frontier on (perf up, cost down, months down)
    P=[r for r in F if not any((o["pkg_gm"]>=r["pkg_gm"] and o["rack_unfl_gm"]>=r["rack_unfl_gm"] and o["cost_per_TBs_gm"]<=r["cost_per_TBs_gm"] and o["months"]<=r["months"]) and
                                (o["pkg_gm"]>r["pkg_gm"] or o["rack_unfl_gm"]>r["rack_unfl_gm"] or o["cost_per_TBs_gm"]<r["cost_per_TBs_gm"] or o["months"]<r["months"]) for o in F)]
    # distinct time steps on the frontier: best combo at each available months value (the time axis is what separates buildable generations)
    steps={}
    for r in P:
        m=r["months"]
        if m not in steps or key_best(r)>key_best(steps[m]): steps[m]=r
    ladder=[steps[m] for m in sorted(steps)]
    # keep a rung only if it is >= 5 % better (perf) than the previous kept rung
    kept=[fast]; 
    for r in ladder:
        if r is fast: continue
        if perf(r,best)>=perf(kept[-1],best)*1.05: kept.append(r)
    if kept[-1] is not best:
        if perf(best,best)>=perf(kept[-1],best)*1.05 or True: kept=[k for k in kept if perf(k,best)<0.999]+[best]
    return dict(best=best,fast=fast,fast_guard=fast_guard,frontier=P,ladder=kept,beaters=beaters,n_feasible=len(F0),n_feasible_guard=len(F))
def label(r): return f"{r['base']} | paths {r['tp']} | latch {r['latch']} | light {r['light']} | links {r['links']} | signal L{r['signal']}"
OUT=dict(assumptions=dict(DERATE=DERATE,C_AREA=C_AREA,Y_BASE=Y_BASE,C_TILE=C_TILE,Y_ATTACH=Y_ATTACH,C_LASER_KW=C_LASER_KW,C_NET_TBS=C_NET_TBS,C_SIG=C_SIG,
         T_BASE=T_BASE,T_TP=T_TP,T_LATCH=T_LATCH,T_LIGHT=T_LIGHT,T_LINK=T_LINK,T_SIG=T_SIG,T_INT=T_INT,YIELD_MIN=YIELD_MIN),
         n_rows=len(ROWS),second_method_max_dev=dev2,scenarios={})
# the answers (6:18 PM): latch = receiving end + hub tile (preferred); tray lasers + rack backup preferred, so tiers must be fail-operational
# on a single laser failure; Gen-2 T4 Best listed as BOTH the 16-site package maximum and the 12-site rack-best build; big silicon interposer = claim breadth only.
for gen in ("Gen-1","Gen-2"):
    for b1 in (False,):
        for strict in (True,):
            T=tiers(gen,b1,strict); sk=f"{gen}|big-Si {'allowed' if b1 else 'excluded'}|reliability {'fail-operational' if strict else 'relaxed'}"
            strip=lambda r:{k:v for k,v in r.items()}
            OUT["scenarios"][sk]=dict(best=strip(T["best"]),fast=strip(T["fast"]),fast_guard=strip(T["fast_guard"]),n_feasible_guard=T["n_feasible_guard"],ladder=[strip(r) for r in T["ladder"]],beaters=T["beaters"],n_feasible=T["n_feasible"],
                                      frontier_size=len(T["frontier"]),frontier=[dict(label=label(r),pkg=r["pkg_gm"],rack=r["rack_unfl_gm"],cost=r["cost_per_TBs_gm"],months=r["months"]) for r in T["frontier"]])
            print(sk,"| feasible",T["n_feasible"],"| with droop guard",T["n_feasible_guard"],"| frontier",len(T["frontier"]))
            print("   fast with guard:",label(T["fast_guard"]),"%.1f %.2f %.3f %d"%(T["fast_guard"]["pkg_gm"],T["fast_guard"]["rack_unfl_gm"],T["fast_guard"]["cost_per_TBs_gm"],T["fast_guard"]["months"]))
            for i,r in enumerate(T["ladder"]): print("   tier",i,label(r),"pkg_gm %.1f rack %.2f cost %.3f months %d"%(r["pkg_gm"],r["rack_unfl_gm"],r["cost_per_TBs_gm"],r["months"]))
# Gen-2 T4 Best: 12-site rack-best build for every tier combo (project: list both builds)
def build12(r):
    k="Gen-2|Best|T4 Hyperscale"; c=PK[(r["base"],r["tp"],r["latch"])]["cells"][k]; B.CFG.update(dict(base=r["base"],tp=r["tp"],latch=r["latch"]))
    kn=dict(c["v6_knobs"]); ep=(kn.pop("endpoint_pitch_um"),kn.pop("io_area_frac")); kn["around"]=12
    K,f,_,_=B.run("Gen-2","Best","T4 Hyperscale",kn); bc=B.base_check("T4 Hyperscale",c["horizon"],K,f,ep); c2=dict(c,v6=bc)
    rr=B.rack(c2,"T4 Hyperscale",rack_lev(r["light"],r["links"],r["signal"]))
    return dict(sites16=dict(around=c["v6_knobs"]["around"],pkg_TBs=round(c["v6"]["P"]["delivered_TBs"]*DERATE,1),pkg_kW=c["v6"]["P"]["pkg_kW_with_base"],
                rack_TBs_kW=r["cells"][k]["rack_TBs_kW"],x_NVL72=r["cells"][k]["x_NVL72"],pkgs=r["cells"][k]["pkgs"]),
                sites12=dict(around=12,pkg_TBs=round(bc["P"]["delivered_TBs"]*DERATE,1),pkg_kW=bc["P"]["pkg_kW_with_base"],order_ok=bc["order_ok"],
                rack_TBs_kW=round(rr["TBs_per_kW"]*DERATE,1),x_NVL72=round(rr["TBs_per_kW"]*DERATE/(1400/227),1),pkgs=rr["pkgs"]))
for sk,sc in OUT["scenarios"].items():
    if sk.startswith("Gen-2"):
        for r in sc["ladder"]: r["gen2_t4best_builds"]=build12(r); print(label(r),r["gen2_t4best_builds"])
json.dump(OUT,open(os.path.join(R,"tiers_v6.json".replace(".json",SUFFIX+".json")),"w"),indent=1,default=str)
json.dump(ROWS,open(os.path.join(R,"tiers_all_rows.json".replace(".json",SUFFIX+".json")),"w"),default=str)
print("rows",len(ROWS),"second-method max deviation",dev2)
