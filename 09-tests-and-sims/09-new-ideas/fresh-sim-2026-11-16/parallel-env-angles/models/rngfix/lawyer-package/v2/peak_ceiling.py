#!/usr/bin/env python3
"""v2 peak-ceiling study (project pt472u). Re-implements prism_lineup.ev() WITHOUT importing prism_lineup (that module rewrites its JSON on import).
Private line, each lineup level, cumulative improvement packages. Engineering estimates; ASSUMPTION tags mark guesses. Improvements = implementation options."""
import json, os, sys, math, copy, contextlib, io
HERE=os.path.dirname(os.path.abspath(__file__)); PC=os.path.abspath(os.path.join(HERE,"..","..")); VER=os.path.join(PC,"verification")
sys.path.insert(0,VER); sys.path.insert(0,PC); sys.path.insert(0,'/workspace/legal/09-new-ideas/prism-concept/lawyer-package/v3'); from sandbox import load  # 16 Nov fix: never import originals (side effects)
R,S,T,G,M=load('redesign','simulate','thermal2','gating','prism_materials')
LU=json.load(open(os.path.join(PC,"prism_lineup.json"))); MIN_PITCH=LU["assumptions"]["min_edge_pitch_um"]
CF={"C1":M.LEV["C1 today: S3+L1+L2"],"C2":M.LEV["C2 near: S3+L4+L2"],"C3":M.LEV["C3 future: L4+L5+L3+L2"]}
CF["C3+"]=dict(CF["C3"],cav_every=2)                                   # IO: interlayer pin-fin cavity every 2 dies (adds height)
E={"Gen-1":2.72,"Gen-2":R.D_ROAD}; GPU={"Gen-1":1000,"Gen-2":1200}
def ev(w,cool,gen,rate=18,rx_shift=0.0,e_rx=None,wpe=0.15,lam=32,rows=1,stacks=12):
    R.RATES["P"]=rate; base=R.RX_AVG_dBm; R.RX_AVG_dBm=(base[0]+rx_shift,base[1]); S.P["aging_temp_margin"]=2.0
    L=R.link("P",w,"BF",stacks=stacks); S.P["aging_temp_margin"]=1.0; R.RX_AVG_dBm=base; R.RATES["P"]=18
    tb=w*rate*1e9; opt_in=L["laser_opt_W"]*10**(-0.7); Pd=E[gen]*1e-12*tb
    Ptop=(e_rx if e_rx is not None else R.E_LATCH)*1e-12*tb+R.CLK_W_PER_KBIT*w/1024*(rate/18)
    q=T.dist(Pd,Ptop,0,opt_in); c=M.ceiling(CF[cool],q); P=float(q.sum())
    pitch=44000*rows/math.ceil(L["lanes"]/lam); tx=R.E_TX_BASE*R.ACT*1e-12*tb
    ok=P<=0.85*c and L["link"]=="feasible" and pitch>=MIN_PITCH
    return dict(bits=w,rate=rate,TBs=round(w*rate/8000,1),instack_W=round(P,1),ceiling_W=round(c,1),margin_pct=round(100*(1-P/c),1),
                laser_W=round(L["laser_W"]*0.15/wpe,1),laser_opt_W=L["laser_opt_W"],worst_dBm=L["worst_dBm"],edge_pitch_um=round(pitch,1),tx_W=round(tx,1),ok=bool(ok))
def widest(cool,gen,start,**k):
    best=None; w=start
    while w<=200000:
        x=ev(w,cool,gen,**k)
        if x["ok"]: best=x; w+=512
        else: break
    return best
LEVEL={"Value":("C1",8,0),"Middle":("C2",12,0),"Best":("C3",12,12)}
PKG=[("P0 baseline (lineup rules)",dict()),
     ("P1 +64 colours/waveguide (QD comb 100 GHz) & 2 edge rows",dict(lam=64,rows=2)),
     ("P2 +NRZ 25 Gb/s (latch <=3.6 fF)",dict(lam=64,rows=2,rate=25,rx_shift=0.7)),
     ("P3 +PAM4 36 Gb/s at 18 GBd (TIA rx 0.10 pJ/b)",dict(lam=64,rows=2,rate=36,rx_shift=4.8,e_rx=0.10)),
     ("P4 +3 dB lower optical loss & 25 % WPE",dict(lam=64,rows=2,rate=36,rx_shift=1.8,e_rx=0.10,wpe=0.25)),
     ("P5 +C3+ cooling (cavity every 2 dies) on Best",dict(lam=64,rows=2,rate=36,rx_shift=1.8,e_rx=0.10,wpe=0.25,cplus=True)),
     ("P6 BEST MIX: 64 col x2 rows, NRZ 25, -3 dB loss, 25 % WPE, C3+ on Best",dict(lam=64,rows=2,rate=25,rx_shift=0.7-3.0,wpe=0.25,cplus=True))]
OUT={"peak":{}}
for gen in ("Gen-1","Gen-2"):
    for lv,(cool,na,nt) in LEVEL.items():
        base=next(r for r in LU["rows"] if r["gen"]==gen and r["level"]==lv and r["line"]=="Private")
        res=[]
        for name,k in PKG:
            k=dict(k); cp=k.pop("cplus",False); c=("C3+" if (cp and lv=="Best") else cool)
            if name.startswith("P0"): x=ev(base["bits"],cool,gen,wpe=base["laser_wpe"]); x["ok"]=True
            else:
                k.setdefault("wpe",base["laser_wpe"])
                x=widest(c,gen,1024,**k)
            n=na+nt; tw=x["instack_W"]+x["tx_W"]
            res.append(dict(pkg=name,cool=c,**x,pkg_TBs=round(n*x["TBs"]),x_8xHBM4E=round(n*x["TBs"]/32,1),pkg_kW_with_laser=round((GPU[gen]+n*(tw+x["laser_W"]))/1000,1),
                            laser_share_pct=round(100*n*x["laser_W"]/(GPU[gen]+n*(tw+x["laser_W"])),0),pJ_per_bit_pkg=round((GPU[gen]*0+n*(tw+x["laser_W"]))/(n*x["TBs"]*8e12)*1e12,2)))
        OUT["peak"][f"{gen} {lv} Private"]=res
# --- spare link margin use ---
mg={}
for m in (6.3,6.8,10.0):
    mg[f"{m} dB"]=dict(PAM4_fits=m>=4.8+1.0,extra_layers_at_0p2dB=int(m//0.2),rate_x_thermal_limited=round((10**(m/10))**2,1),
        fanout_lanes_per_source_line=int(10**(m/10)),laser_W_saved_if_used_as_lower_power_pct="0 (laser already set per lane to need; headroom is unused ceiling)")
mg["per 1 dB of loss removed"]=f"laser optical power -{round(100*(1-10**-0.1))} %"
mg["per 3 dB loss removed"]=f"-{round(100*(1-10**-0.3))} %"
OUT["margin_use"]=mg
# --- 'charging the top piece' (photovoltaic harvesting) ---
r=next(r for r in LU["rows"] if r["gen"]=="Gen-2" and r["level"]=="Best" and r["line"]=="Private")
rx_W=r["bits"]*1e-4                                    # -10 dBm avg per lane at the top
tb=r["bits"]*18e9; top_W=R.E_LATCH*1e-12*tb+R.CLK_W_PER_KBIT*r["bits"]/1024
OUT["top_harvest"]=dict(light_arriving_top_W=round(rx_W,2),top_die_load_W=round(top_W,1),pv_eff_assumed=0.4,
    harvest_if_all_light_converted_W=round(0.4*rx_W,2),fraction_of_top_load_pct=round(100*0.4*rx_W/top_W,1),
    photonic_power_delivery_efficiency_pct=round(100*0.25*0.4,1),
    verdict="Signal light IS already used: the photocurrent charges the latch node (receiverless). Extra harvesting can cover <~10 % of the top die and sending light to power it is ~10x worse than copper (laser 25 % x PV 40 %). Not worth it except to hold latch state during gating (tiny retention power).")
# --- geometry / fits ---
A=T.A_MM2; side=math.sqrt(A)
geo=dict(column_mm2=A,column_side_mm=round(side,2),perimeter_square_mm=round(4*side,1),perimeter_round_mm=round(2*math.sqrt(math.pi*A),1),
    perimeter_hex_mm=round(math.sqrt(8*math.sqrt(3)*A),1),perimeter_rect_2to1_mm=round(2*(math.sqrt(A/2)+math.sqrt(2*A)),1),perimeter_rect_4to1_mm=round(2*(math.sqrt(A/4)+math.sqrt(4*A)),1))
lam_um=1.311; n_si=3.5
def beam(Lum,n=n_si): w0=math.sqrt(lam_um*Lum/(math.pi*n)); return w0,w0*math.sqrt(2)
spec=[]
for row in LU["rows"]:
    beams=math.ceil((row["bits"]*(1.2 if row["line"]=="Military" else 1))/32)
    w0,wL=beam(700); pitch=3*wL; D=pitch*math.sqrt(4*beams/math.pi)/1000
    n_lay=16; h=50+n_lay*35+50+(0 if row["cool"]!="C3" else 3*120)+(300 if row["cool"] in ("C2","C3") else 0)
    spec.append(dict(model=f'{row["gen"]} {row["level"]} {row["line"]}',beams=beams,beam_waist_um=round(w0,1),beam_pitch_um=round(pitch,0),shaft_diam_mm=round(D,2),
        shaft_area_pct=round(100*math.pi*(D/2)**2/A,1),stack_height_um=h,over_775=h>775,edge_pitch_um=row["edge_pitch_um"],
        towers=row["n_around"]+row["n_top"],pkg_area_mm2=round(1600+row["n_around"]*144+ (0)),ontop_cover_of_GPU_pct=round(100*row["n_top"]*A/1600)))
OUT["geometry"]=geo; OUT["spec_fits"]=spec
OUT["cowos_fit"]={"5.5x reticle CoWoS-L (vol. 2026)":4720,"9.5x (2027, 120x150 mm substrate)":7885,"14x (2028)":12020}
json.dump(OUT,open(os.path.join(HERE,"peak_ceiling_results.json"),"w"),indent=1)
for k,v in OUT["peak"].items():
    print(k); [print("  ",x["pkg"][:34].ljust(34),x["cool"],x["bits"],x["rate"],"tower",x["TBs"],"pkg",x["pkg_TBs"],"x",x["x_8xHBM4E"],"m%",x["margin_pct"],"dBm",x["worst_dBm"],"kW",x["pkg_kW_with_laser"],"las%",x["laser_share_pct"],"pitch",x["edge_pitch_um"],"pJ/b",x["pJ_per_bit_pkg"]) for x in v]
print(OUT["margin_use"]); print(OUT["top_harvest"]); print(geo); print(spec[-1], spec[2])
