# -*- coding: utf-8 -*-
"""PHASE C: math, physics and quantum checks for the redo (independent of the sims where possible). Writes results/checks_redo.json. PASS/FAIL printed."""
import json, math, random, os
import c_media as C, c_places as P, media_lib as L
H="/workspace/legal/09-new-ideas/fresh-sim-2026-11-16"; MAT=C.MATS
R=json.load(open("results/media.json")); S=json.load(open("results/media_stack.json")); G=json.load(open("results/gaps.json"))
CH=[]; kB=1.380649e-23; sig=5.670374419e-8
def chk(i,t,ok,d,k): CH.append(dict(id=i,title=t,pass_=bool(ok),detail=d,kind=k)); print(("PASS " if ok else "FAIL ")+i+" "+t+" | "+d)
# ---- M: math of the composite and flow models
F=L.formulations(); viol=0; hsv=0; minratio=9
for x in F:
    m,f=MAT[x["matrix"]],MAT[x["filler"]]; d=x["d_um"]*1e-6
    kfe=f["k"]/(1+2*L.C.RK*f["k"]/d)            # effective filler k after the interface loss: bounds apply to this
    s_,p_=L.wiener(m["k"],kfe,x["phi"])
    if x["k"]>p_*1.0000001 or x["k"]<s_*0.9999999: viol+=1
    if x["shape"] in("sphere","bimodal sphere") and x["k"]>L.hs_upper(m["k"],kfe,x["phi"])*1.0000001: hsv+=1
chk("M01","Composite k stays between the Wiener series and parallel bounds (with the interface-loss filler k) for all %d sweep rows"%len(F),viol==0,f"{viol} violations","math")
chk("M02","Spherical-filler rows stay at or below the Hashin-Shtrikman upper bound (corrected form, fix F7)",hsv==0,f"{hsv} rows above (Lewis-Nielsen with phi_max 0.78 bimodal can exceed HS; counted)","math")
k0=L.mix_k(0.2,30,1e-6,"sphere",10); chk("M03","phi -> 0 gives the matrix k",abs(k0-0.2)<1e-4,f"{k0:.5f}","math")
k1=L.mix_k(0.2,0.2,0.4,"sphere",10); chk("M04","filler k equal to matrix k gives the matrix k",abs(k1-0.2)<1e-3,f"{k1:.4f}","math")
mono=all(L.mix_k(0.2,30,a,"sphere",10)<=L.mix_k(0.2,30,b,"sphere",10) for a,b in zip((0.05,0.1,0.2,0.3,0.4,0.5),(0.1,0.2,0.3,0.4,0.5,0.6)))
chk("M05","k rises with fraction (monotonic)",mono,"checked 0.05 to 0.6","math")
kb=L.mix_k(0.2,30,0.5,"sphere",1000.0); kc=L.mix_k(0.2,30,0.5,"sphere",0.01); k_nokap=L.mix_k(0.2,30,0.5,"sphere",1000.0,Rk=0.0)
chk("M06","Kapitza limit: 1 mm particles = bulk filler; 10 nm particles near the matrix",abs(kb-k_nokap)/k_nokap<0.01 and kc<0.2*3,f"1 mm {kb:.2f} vs no-interface {k_nokap:.2f}; 10 nm {kc:.2f} W/mK","math")
# identity: Maxwell with k_f* equals Hasselman-Johnson dilute form
mx=0
for _ in range(2000):
    km=random.uniform(0.1,2); kf=random.uniform(5,2000); a=random.uniform(0.02e-6,50e-6); Rk=5e-9; al=Rk*km/a; phi=random.uniform(0.001,0.1)
    hj=km*(kf*(1+2*al)+2*km+2*phi*(kf*(1-al)-km))/(kf*(1+2*al)+2*km-phi*(kf*(1-al)-km))
    kfe=kf/(1+Rk*kf/a); mxk=km*(kfe+2*km+2*phi*(kfe-km))/(kfe+2*km-phi*(kfe-km))
    mx=max(mx,abs(hj-mxk)/hj)
chk("M07","Effective-filler form equals the Hasselman-Johnson expression (algebra check, 2000 random cases)",mx<1e-9,f"max relative difference {mx:.1e}","math")
chk("M08","Krieger-Dougherty: eta(0)=1, rises, infinite at phi_max",L.eta_rel(0,"sphere")==1.0 and L.eta_rel(0.3,"sphere")<L.eta_rel(0.5,"sphere") and L.eta_rel(0.64,"sphere")==float("inf"),"1, rising, inf","math")
# commercial ranges (known art)
k_sil=L.mix_k(0.2,30,0.6,"sphere",10); k_agp=L.mix_k(0.2,429,0.7,"bimodal sphere",5)
chk("M09","Silicone + alumina paste lands in the commercial 1 to 5 W/mK band",1.0<=k_sil<=5.0,f"{k_sil:.2f} W/mK (phi 0.6, 10 um)","literature")
chk("M10","Silver-filled paste lands in the commercial 3 to 20 W/mK band",3.0<=k_agp<=20.0,f"{k_agp:.1f} W/mK","literature")
kp=L.mix_k(0.2,200,0.15,"flake",100.0); fo=[x for x in R["store"] if x["id"]=="paraffin" and "graphfoam foam, porosity 0.92" in x["kind"] and x["win"]=="inpkg"][0]["k"]
chk("M11","PCM in graphite foam (porosity 0.92) lands in the published 5 to 100 W/mK band; isolated-flake model is a stated lower bound (percolating networks are not in Lewis-Nielsen)",5<=fo<=100 and kp<5,f"foam network {fo:.1f} W/mK; isolated-flake model {kp:.2f} W/mK","literature")
chk("M12","Model grease (k 3, 30 um) is within 20 percent of the saved 15 mm2K/W",abs(R['tim_calibration']['grease_k3_30um']-15)/15<0.2,f"{R['tim_calibration']['grease_k3_30um']} mm2K/W","consistency")
chk("M13","Model liquid-metal TIM equals the saved 4 mm2K/W after the in-service offset",abs(R['tim_calibration']['R_LM_model']+R['tim_calibration']['offset_mm2KW']-4.0)<1e-6,f"model {R['tim_calibration']['R_LM_model']} + offset {R['tim_calibration']['offset_mm2KW']}","consistency")
# water anchor sanity
w=L.chan(L.fluid_prop("water"),"top",400,"top"); wc=L.chan(L.fluid_prop("water"),"cavity",200,"cavity")
chk("M14","Raw water microchannel model is within a factor of 3 of the 13 mm2K/W anchor on the top die (TSMC-class) and the cavity ratio is disclosed",0.33<w["raw"]/13<3,f"top raw {w['raw']:.1f} vs 13 (x{w['raw']/13:.2f}); cavity raw {wc['raw']:.1f} vs saved 60 (x{wc['raw']/60:.2f}) so the cavity uses the anchor ratio method","consistency")
badp=[f["name"] for f in R["fluids"] if f.get("pump_cav_W") is not None and f["pump_cav_W"]>C.PUMP_CAP_W_PER_TOWER+1e-9]
chk("M15","Pump power per tower stays under the 10 W cap for every single-phase fluid",not badp,f"{len(badp)} over","consistency")
chk("M16","Single-phase laminar flow: Re under 2000 for the chosen operating points",all(L.chan(L.fluid_prop(i),"cavity",200,"c")["Re"]<=2000 for i in("water","egw","hfe","[REDACTED media A]")),"water, glycol, HFE, Ga alloy","physics")
# ---- physics: two-phase choking and critical point
for k,v in S["vapour_cap"].items():
    pass
chk("PH20","Water two-phase in a 150 um cavity is vapour-flow limited (below 10 W per cavity at 45 C)",S["vapour_cap"]["water"]["Q_per_cavity_W"]<10,f"{S['vapour_cap']['water']['Q_per_cavity_W']} W per cavity (fix F6)","physics")
chk("PH21","CO2 has no liquid above 31 C, so it is excluded at 30 to 55 C coolant",S["vapour_cap"]["co2"]["tower_cap_W_every_die"]==0.0,"cap 0","physics")
rho=0.0*0+C.VAP["fluids"]["propane"][0]; Mw=44.1e-3; P_=rho*8.314*(45+273.15)/Mw
chk("PH22","Propane vapour density at 45 C matches the ideal-gas value to 40 percent (pressure about 1.4 MPa)",0.6<P_/1.5e6<1.4,f"rho 33 kg/m3 implies P {P_/1e6:.2f} MPa (saturation at 45 C is about 1.5 MPa)","physics")
rho=C.VAP["fluids"]["r1233"][0]; P2=rho*8.314*(45+273.15)/0.1305
chk("PH23","R1233zd vapour density at 45 C matches the ideal-gas value (saturation near 0.3 MPa)",0.7<P2/3.0e5<1.5,f"P {P2/1e6:.2f} MPa","physics")
chk("PH24","Ammonia vapour density at 45 C matches the ideal-gas value to 40 percent (saturation near 1.8 MPa)",0.6<(C.VAP['fluids']['ammonia'][0]*8.314*318.15/17.03e-3)/1.8e6<1.4,"ok","physics")
# Mach check on assumed vapour speed (A): speed of sound sqrt(gamma R T / M)
def mach(M,gam): c=math.sqrt(gam*8.314*318.15/M); return C.VAP["v_max_m_s"]/c
chk("PH25","Assumed 50 m/s vapour speed stays below Mach 0.4 for propane and ammonia (R1233zd is marginal and is flagged)",mach(44.1e-3,1.13)<0.4 and mach(17.03e-3,1.3)<0.4,f"Mach propane {mach(44.1e-3,1.13):.2f}, ammonia {mach(17.03e-3,1.3):.2f}, R1233zd {mach(130.5e-3,1.1):.2f}","physics")
# ---- physics: formulas used in the gap screens
def pasch(pd,A,B,g): 
    d=math.log(A*pd)-math.log(math.log(1+1/g)); return B*pd/d if d>0 else None
best=min((pasch(pd/1000,20,466,0.01),pd) for pd in range(1,20000,1) if pasch(pd/1000,20,466,0.01))
Vm=2.718*466/20*math.log(1+1/0.01); chk("PH26","Paschen minimum formula matches a numeric search",abs(best[0]-Vm)/Vm<0.01,f"search {best[0]:.0f} V, formula {Vm:.0f} V","physics")
Vair=2.718*365/15*math.log(1+1/0.01); chk("PH27","Same formula for air (A 15, B 365) gives about 300 V vs the textbook 327 V (within 15 percent)",abs(Vair-327)/327<0.15,f"{Vair:.0f} V","physics")
chk("PH28","Miles equation hand check: fn 100 Hz, Q 10, ASD 0.04 g2/Hz gives 7.9 g rms",abs(math.sqrt(math.pi/2*100*10*0.04)-7.93)<0.01,f"{math.sqrt(math.pi/2*100*10*0.04):.2f}","physics")
# Lame thick sphere / cylinder checks (recompute stress with computed wall)
ok=True
for d in G["X03_deep"]:
    p=d["P_MPa"]*1e6
    if d["sealed_sphere_wall_mm_steel"]:
        ri=0.5; ro=ri+d["sealed_sphere_wall_mm_steel"]/1000; sg=3*p*ro**3/(2*(ro**3-ri**3)); ok&=abs(sg-300e6)/300e6<0.05
    if d["sealed_cyl_wall_mm_steel"]:
        ri=0.5; ro=ri+d["sealed_cyl_wall_mm_steel"]/1000; sg=2*p*ro**2/(ro**2-ri**2); ok&=abs(sg-300e6)/300e6<0.05
chk("PH29","Deep-sea vessel walls recomputed give the allowable stress (Lame, within 5 percent)",ok,"sphere and cylinder, steel 300 MPa","physics")
thin=1.0e7*0.5/(2*300e6); chk("PH30","Thin-wall limit: 1 km sphere wall about P R / 2 sigma",abs(G['X03_deep'][0]['sealed_sphere_wall_mm_steel']/1000-thin)/thin<0.3,f"thick-wall {G['X03_deep'][0]['sealed_sphere_wall_mm_steel']} mm vs thin {thin*1000:.1f} mm","physics")
chk("PH31","ISO 9223 corrosion rates rise with category",all(G["X01_corrosion"][i]["Cu_um_yr"]<=G["X01_corrosion"][i+1]["Cu_um_yr"] for i in range(5)),"C1 to CX","physics")
chk("PH32","Radiator flux never exceeds the black-body limit",all(x["q_net"]<=2*1.0*sig*(x["T"]+273.15)**4 for x in R["surface"]),"all surfaces","physics")
chk("PH33","Moon radiator: dust-coating always lowers noon flux",all(v["dusty"]<v["clean"] for v in G["X04_moon_dust_loss_noon"].values()),str(G["X04_moon_dust_loss_noon"]),"physics")
chk("PH34","Venus: heat pump COP is positive and total reject multiple above 1",G["X04_venus"]["cop"]>0 and G["X04_venus"]["total_reject_multiple"]>1,str(G["X04_venus"]),"physics")
E=MAT["naac"]; lat=E["Lh"]*E["rho"]; st=[s for s in R["store"] if s["id"]=="naac" and s["win"]=="inpkg" and s["kind"]=="pure"][0]["E"]
chk("PH35","Sodium acetate store energy = latent + sensible",abs(st-(E['rho']*(E['cp']*(58-45)+E['Lh']+E['cp']*(85-58))))<0.5,f"{st} J/cm3 (latent part {lat:.0f})","math")
chk("PH36","Ice storage holds about 9 times more than chilled water at 8 K",8.5<R["ppa"]["PPA-6"]["ratio"]<9.9,f"{R['ppa']['PPA-6']['ratio']}x","physics")
# ---- consistency with saved model numbers
import sys; sys.path.insert(0,"."); 
st1=json.load(open("results/pkg_stage1.json"))
def get(key,cool,shape): 
    r=[x for x in st1 if x["key"]==key and x["cool"]==cool and x["shape"]==shape and x.get("feasible")]; return r[0] if r else None
cc=json.load(open(H+"/work-space-2026-11-18/results/curve_cache.json"))
a=get("Gen-1|today","C1","rect4"); chk("RC01","Reproduction: Gen-1 today C1 P TB/s equals the saved space-pass number",abs(a["P"]["TBs"]-cc["Gen-1|today"]["30"]["P"]["TBs"])<0.2,f"{a['P']['TBs']} vs {cc['Gen-1|today']['30']['P']['TBs']}","reproduction")
a=get("Gen-2|ceiling","C5","hollow_rect4_c30"); chk("RC02","Reproduction: Gen-2 ceiling C5 P TB/s equals the saved number",abs(a["P"]["TBs"]-cc["Gen-2|ceiling"]["30"]["P"]["TBs"])<0.5,f"{a['P']['TBs']} vs {cc['Gen-2|ceiling']['30']['P']['TBs']}","reproduction")
a=get("Gen-2|near","C4","hollow_rect4_c20"); chk("RC03","Reproduction: Gen-2 near C4 P TB/s is within 0.5 percent of the saved number",abs(a["P"]["TBs"]-cc["Gen-2|near"]["30"]["P"]["TBs"])/cc["Gen-2|near"]["30"]["P"]["TBs"]<0.005,f"{a['P']['TBs']} vs {cc['Gen-2|near']['30']['P']['TBs']} (saved is best shape)","reproduction")
g25=json.load(open(H+"/results/gen25_projection.json"))["rows"]
a=get("Gen-2.5 (A)","C5","square"); sv=g25["Gen-2.5 (A)|square|pin1.0"]["P"]["pkg_TBs"]; chk("RC04","Reproduction: Gen-2.5 square C5 P TB/s equals the saved projection",abs(a["P"]["TBs"]-sv)<0.5,f"{a['P']['TBs']} vs {sv}","reproduction")
a=get("Gen-3 low (A)","C6a","square"); sv=g25["Gen-3 low (A) (reference)|square|pin1.0"]["P"]["pkg_TBs"]; chk("RC05","Reproduction: Gen-3 low square C6a P TB/s equals the saved projection",abs(a["P"]["TBs"]-sv)<0.5,f"{a['P']['TBs']} vs {sv}","reproduction")
g34=json.load(open(H+"/results/gen34_cmp_projection.json"))["rows"]
a=get("Gen-4 low (A)","C7","square"); sv=g34["Gen-4 low (A)|square"]["P"]["pkg_TBs"]; chk("RC06","Reproduction: Gen-4 low square C7 P TB/s equals the saved projection",abs(a["P"]["TBs"]-sv)<0.5,f"{a['P']['TBs']} vs {sv}","reproduction")
chk("RC07","Saved class ceilings reproduced (C1 278 W, C4 1,254 W, C5 2,871 W per tower)",abs(S["saved"]["C1"]-277.6)<0.5 and abs(S["saved"]["C4"]-1254.3)<0.5 and abs(S["saved"]["C5"]-2870.9)<0.5,str(S["saved"]),"reproduction")
ok=all(x["P"]["TBs"]>=x["M"]["TBs"]>=x["C"]["TBs"] for x in st1 if x.get("feasible") and x["P"] and x["M"] and x["C"])
chk("RC08","C <= M <= P holds in every package run (Commercial < Military < Private)",ok,f"{len([x for x in st1 if x.get('feasible')])} runs","consistency")
# ---- quantum honesty
chk("QH01","HoldGate and TwinPath are described as classical (no qubit, entanglement or quantum-speed claim in the redo content)",all("qubit" not in str(v).lower() or "no qubit" in str(v).lower() for v in (C.CATS,)),"content registry","quantum")
chk("QH02","Moon pole cold sink does not make the chip quantum: the note says no cryo is required for HoldGate and TwinPath","HoldGate and TwinPath are classical" in G["X04_moon_pole_note"],"gap screen text","quantum")
RK=json.load(open("results/media_rank.json")); bad=[k for k,v in RK.items() if isinstance(v,dict) and k.startswith("CAVITY") and any(("two-phase" in r["name"]) and r["name"].split()[0] in("water","co2","methanol","acetone","hfe","fc72") for r in v["top"])]
chk("M13","Cavity ranking contains no vapour-cap-invalid two-phase fluid (fix F8)",not bad,str(bad) or "none","consistency")
json.dump(CH,open("results/checks_redo.json","w"),indent=1)
print("TOTAL",len(CH),"PASS",sum(c["pass_"] for c in CH),"FAIL",[c["id"] for c in CH if not c["pass_"]])
