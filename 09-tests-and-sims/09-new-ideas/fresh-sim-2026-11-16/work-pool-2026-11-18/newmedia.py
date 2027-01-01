# -*- coding: utf-8 -*-
"""NEW-MEDIA INVENTION STEP (the 6:48 AM words: '?'). Builds structured composite media for the parts from the named materials and the
expanded registry (340 materials). Every candidate: host (the structure, with the source of the words), recipe categories, computed metrics, six scores (heat, cooling, speed, power, bits, light),
known-art tag, and a patent-screen flag for counsel. Scores: 0.5 = same as the best commodity baseline for that slot, 1.0 = 4x better or more, 0 = 4x worse; '-' = the medium does not act on that dimension.
'Speed' and 'bits' follow tower heat headroom (the tower is heat-limited: saved model, bits and TB/s scale with W per tower); optical items add light-path effects. Recipes are trade-secret options, not designs."""
from common import *
import math, itertools
import mats_extra as XM, screen as S
XM.add_all; MAT=C.MATS
SCR={r["id"]:r for r in S.run}
MR=load("media_rerun")
T=model; mm,W,RIF,RTOP=T.mm,T.W,T.RIF,T.RTOP
# ---------------------------------------------------------------- the structures and where the words are (source tags)
the={
"PYK":"the pykrete words, 13 Nov  ('?'); fibre-ice PX-1, PPA-2 draft [0017]",
"HOL":"the hollow core: claims 125-126 (light shaft, coolant, wires, sensor, store); the 17 Nov 10:38 AM 'Hollow should help power, speed, heat'",
"FLD":"the flood gate (gravity gate for gas, liquid, solid, powder), 17 Nov ",
"MAG":"the magnet uses and shielding words, 17 Nov 1:25 to ",
"OPT":"the prism, light-path and layer words, 13 Nov 2:12 to ; angles, TIR margin with coolant or underfill behind the face (the 16 Nov 11:08 PM angle hunch)",
"TWR":"the tower, cavity and side-wrap structures (CONCEPT 23.x; the stacking words, 13 Nov)",
"KEY":"the keys, locks, rotors and overlapping rotating parts, 18 Nov ",
"FOAM":"the foam-glass hull and buoyancy cells, PPA-3 draft [0021], PPA-2 draft [0019]",
"COV":"the covers, space foil blankets and reverse-and-store words, 17 Nov ",
"ORG":"the organic and animal materials (down, fats, skins, crustacean shells ground to powder, obsidian, sheetrock), 13 Nov 1431 and 17 Nov 1:25 to ; 6:51 AM 18 Nov 'Down feather etc'",
"SND":"the sound and vibration words, 16 Nov ",
"FAN":"the freed fan space words, 17 Nov ",
"GEL":"the 'gels, liquids, gases, pastes, powders, solids, combos' words, 18 Nov ",
"MAT":"the 'any and all missed common materials', 'anything on earth ... common or safe' words, 6:50 and 6:52 AM 18 Nov PT",
"STO":"the heat-storage and reverse-mode words, 17 Nov ; storage units 'feed storage unit/s'",
"VOL":"the volcanic and solar words, 13 Nov 1426 and 17 Nov ",
"SPC":"the space and vacuum words, 16 Nov 10:43 and ; Moon, 18 Nov 1:39 AM",
}
def sc(ratio,lo=0.25,hi=4.0):
    if ratio is None: return None
    if ratio<=0: return 0.0
    return round(max(0.0,min(1.0,0.5+0.5*math.log(ratio)/math.log(hi))),2)
CANDS=[]
def add(id_,name,family,hosts,form,cats,metrics,scores,known,notes,join=0,flags=None,recipe=""):
    c=dict(id=id_,name=name,family=family,hosts=hosts,host_src=[the[h] for h in hosts],form=form,cats=cats,metrics=metrics,scores=scores,known_art=known,notes=notes,joins=join,flags=flags or {},recipe=recipe)
    CANDS.append(c)
SC6=("heat","cooling","speed","power","bits","light")
def S6(**kw): return {d:kw.get(d) for d in SC6}
# ---------------------------------------------------------------- slot baselines
def W_ma(R_tim):   # MA-class tower (graphite 50 um wrap g=4, oxide bond, no micro): heat limit W per tower for a top-path paste of R mm2K/W
    return W(dict(g_side=4.0,Rif=RIF,Rtop=RTOP*0.8-mm(15-R_tim)))
R_LM=OLD_R=MR["old_tim_best"]["Rcal"]                     # 3.23: saved best (liquid metal + diamond powder)
dielectric=[r for r in [dict(R=x["R"],m=x["matrix"],f=x["filler"]) for x in MR["paste_best_all"]]]
W_base=W_ma(R_LM)
# ================================================================ TS-M01 aligned-filler dielectric pastes and gels (the magnets + the organic matrices + tower top path)
MATR=[("paraffin","the paraffin/wax family"),("soyester","the plant-oil ester"),("carnauba","carnauba wax (plant)"),("microwax","microcrystalline wax"),("peg","PEG"),("castor","castor oil"),("jojoba","jojoba oil"),("vaseline","petroleum jelly"),("beeswax","the beeswax"),("tallow","the tallow (animal fat)")]
FILL=[("bn",400.0),("graphite",400.0),("aln",170.0),("sic",150.0),("mica",3.5),("talc",5.0),("al2o3",30.0),("pgs",1500.0),("ni",91.0)]
RK=C.RK
n1=0
for mx,mlabel in MATR:
    km=MAT[mx]["k"]
    for fl,kin in FILL:
        if fl=="ni": 
            if mx in ("peg",): continue
        for eta in (0.1,0.2,0.4):
            for d in (10.0,30.0):
                for phi in (0.3,0.5):
                    kfe=kin/(1+2*RK*kin/(d*1e-6)); kz=(1-phi)*km+phi*eta*kfe
                    blt=max(8.0,0.6*d); R=blt*1e-6/kz*1e6+2*C.RC_PER_INTERFACE_mm2KW+0.5
                    if fl in ("ni","graphite","pgs"): diel="N"
                    else: diel="Y"
                    CANDS_tmp=dict(mx=mx,fl=fl,eta=eta,d=d,phi=phi,kz=kz,R=R,diel=diel)
                    # keep the best per (matrix, filler, eta): lowest R
                    n1+=1
                    key=(mx,fl,eta)
                    if not hasattr(add,"best1"): add.best1={}
                    if key not in add.best1 or R<add.best1[key]["R"]: add.best1[key]=CANDS_tmp
for (mx,fl,eta),c in add.best1.items:
    vm,vf=SCR[mx]["PKG"],SCR.get(fl,{"PKG":"ok"})["PKG"]
    if "excl" in (vm,vf): continue
    Wc=W_ma(c["R"]); r_heat=W_base/W_ma(c["R"]) if False else Wc/W_base
    ratio_R=R_LM/c["R"]
    flags={"dielectric":c["diel"]=="Y","beats_liquid_metal":c["R"]<R_LM,"metal_free":fl not in("ni","graphite","pgs")}
    sc_=S6(heat=sc(ratio_R),cooling=None,speed=sc(Wc/W_base),power=None,bits=sc(Wc/W_base),light=None)
    add(f"NM-A{len(CANDS)+1:03d}",f"Aligned {fl} flakes in {mx}, field-aligned (eta {eta}, d {c['d']:g} um, phi {c['phi']})","TS-M01 aligned pastes and gels",["MAG","TWR","ORG","GEL"],"paste or gel",
        (list(MAT[mx]["cats"])+list(MAT[fl]["cats"]) if fl in MAT else ["MET"]),dict(R_mm2KW=round(c["R"],2),k_z=round(c["kz"],1),W_tower=round(Wc,0),W_base_liquid_metal=round(W_base,0),dielectric=c["diel"]),sc_,
        "aligned BN or graphite flake composites are published art; the application to the tower top path with the magnets and organic matrices is not mapped",
        "needs lab proof of alignment efficiency; break-even eta shown in the report",join=3,flags=flags,recipe=f"matrix {mx}; filler {fl}; flake d {c['d']:g} um; phi {c['phi']}; aligned by field during cure")
# ================================================================ TS-M02 TIR-safe heat-path spacers and low-index layers behind prism faces (the optical layers + tower)
CORE={"silica":1.444,"silicon":3.48,"lithium niobate":2.2,"borosilicate":1.47,"sapphire":1.75}
SPACER=[("mgf2",1.38,0.2),("caf2",1.43,0.2),("lif",1.39,0.2),("silica film",1.444,1.0),("aerogel film",1.03,1.0),("PTFE-AF film",1.30,1.0),("parylene film",1.64,1.0)]
kmap={"mgf2":MAT["mgf2"]["k"],"caf2":MAT["caf2"]["k"],"lif":MAT["lif"]["k"],"silica film":1.4,"aerogel film":0.02,"PTFE-AF film":0.2,"parylene film":0.08}
for cn,nc in CORE.items:
    for sn,ns,thin_ in SPACER:
        sin45=math.sin(math.radians(45)); tir45=ns<nc*sin45
        # evanescent decay length at 45 deg: lambda/(2 pi sqrt(nc^2 sin^2 - ns^2)); film must be >= 2 decay lengths
        if tir45:
            dl=1.31/(2*math.pi*math.sqrt(nc**2*sin45**2-ns**2)); t=max(2*dl,0.5)
        else: continue
        k=kmap[sn]*thin_ if sn in("mgf2","caf2","lif") else kmap[sn]
        Rsp=t*1e-6/k*1e6+1.0    # film plus one extra interface (A)
        R=R_LM+Rsp; Wc=W_ma(R)
        add(f"NM-B{len(CANDS)+1:03d}",f"{sn} {t:.1f} um spacer behind a {cn} prism face (45 deg TIR kept), then conductive paste","TS-M02 optical-thermal layers",["OPT","TWR"],"solid film",
            ["CER"] if "film" not in sn or sn.startswith("silica") else ["POL"],dict(film_um=round(t,2),R_spacer=round(Rsp,2),R_total=round(R,2),W_tower=round(Wc,0),n_spacer=ns,n_core=nc,decay_um=round(dl,2)),
            S6(heat=sc(R_LM/R),cooling=None,speed=sc(Wc/W_base),bits=sc(Wc/W_base),light=sc(1.0 if tir45 else 0.0,0.25,4.0)),
            "low-index fluoride coatings and frustrated-TIR gaps are known optics; a heat path that stays TIR-safe is mapped in no file of the",
            "without a spacer a 45 deg silica face passes light into any liquid or paste behind it (needs n below 1.02) and a silicon face is safe with everything",join=2,
            flags={"tir_ok_45":True,"removes_tradeoff":True},recipe=f"{sn}, {t:.1f} um, behind {cn}")
# ================================================================ TS-M03 coolant that is also the light guide in the hollow core
CLAD=[("Teflon AF",1.30),("CYTOP",1.34),("FEP",1.34),("PTFE",1.35),("MgF2 tube/film",1.38),("PDMS",1.41),("nanoporous silica film",1.20)]
ALPHA={"water":1.3,"glycerin":0.8,"pao":0.30,"mineraloil":0.30,"soyester":0.40,"siloil":0.25,"hfe":0.01,"fc72":0.01,"r1233":0.05,"r1234ze":0.05,"r1234yf":0.05,"r1224":0.05,"r1336":0.05,"r245fa":0.05,"r134a":0.05,"pfpe":0.01,"ethanol":0.5,"castor":0.4,"olive":0.4,"jojoba":0.3,"pgw":1.0,"egw":1.0}
NF={"water":1.33,"glycerin":1.47,"pao":1.46,"mineraloil":1.47,"soyester":1.47,"siloil":1.40,"hfe":1.28,"fc72":1.25,"r1233":1.26,"r1234ze":1.22,"r1234yf":1.22,"r1224":1.25,"r1336":1.27,"r245fa":1.24,"r134a":1.19,"pfpe":1.29,"ethanol":1.36,"castor":1.48,"olive":1.47,"jojoba":1.46,"pgw":1.36,"egw":1.37}
fl_w={f["id"]:f for f in MR["fluids"] if f["mode"]=="1ph"}
W_water=fl_w["water"]["W"]
for fid,n_core in NF.items:
    if fid not in fl_w: continue
    for cn,ncl in CLAD:
        if n_core<=ncl+0.02: continue
        if SCR[fid]["INT"]=="excl": continue
        NA=math.sqrt(n_core**2-ncl**2); L_mm=1.0; loss=ALPHA[fid]*(L_mm/10)*4.343
        f=fl_w[fid]; Wc=f["W"]
        ok_light=loss<=0.6 and NA>=0.2
        add(f"NM-C{len(CANDS)+1:03d}",f"{fid} as coolant AND light guide in the hollow core, {cn} wall","TS-M03 liquid-core coolant-light guide",["HOL","OPT","TWR"],"liquid in a lined hollow core",["ORG-O"] if fid not in("water","pgw","egw") else ["WAT"],
            dict(NA=round(NA,2),loss_dB_per_mm=round(loss,2),W_tower_1ph=f["W"],n_core=n_core,n_clad=ncl,coolant_vs_water=round(f["W"]/W_water,2)),
            S6(heat=sc(f["W"]/W_water),cooling=sc(f["W"]/W_water),speed=sc(f["W"]/W_water),power=None,bits=sc(NA/0.3) ,light=sc(1.0/max(loss,0.05),0.5,8.0) if NA>=0.2 else 0.1),
            "liquid-core waveguides (Teflon AF with water) are known art; sharing the memory-tower hollow core between coolant and the data light is not mapped",
            "bits score rises with NA (more light accepted); absorption in the liquid sets loss per mm",join=3,flags={"two_jobs_one_channel":True,"light_ok":ok_light,"removes_tradeoff":ok_light and f["W"]/W_water>=0.3},recipe=f"core {fid}; wall {cn}")
# ================================================================ TS-M04 magnet-closed valves and rotor heat bridges (the flood gate + magnets + rotor parts)
MU0=4e-7*math.pi
for nm,tau,Bnote in (("MR fluid (iron in oil), 0.5 T",50e3,"A: commercial class 40-60 kPa"),("MR fluid, 0.25 T",20e3,"A"),("ferrofluid (magnetite in oil), 0.5 T",0.5e3,"A: yield small; seal by magnetic pressure instead")):
    for h_um in (50,100,200):
        for Lmm in (1,2,5):
            dP=2*tau*(Lmm*1e-3)/(h_um*1e-6)
            if nm.startswith("ferrofluid"): dP=0.1e5   # 0.1 bar per ring stage (A: published seal stage rating)
            loop=0.2e6
            add(f"NM-D{len(CANDS)+1:03d}",f"{nm}: slot valve gap {h_um} um, length {Lmm} mm, as the flood gate plug (no moving gate)","TS-M04 magnet-closed gate and rotor-joint media",["FLD","MAG","KEY"],"structured fluid",["COM","ORG-O"],
                dict(hold_kPa=round(dP/1e3,0),loop_dp_kPa=200,holds_loop=dP>=loop,yield_kPa=tau/1e3,gap_um=h_um,length_mm=Lmm),
                S6(power=sc(dP/loop),speed=sc(1.0),cooling=None,heat=None,bits=None,light=None),"MR and ferrofluid valves and seals are known art; as the tower flood gate with the shielding is not mapped",
                "needs a magnet or coil and shielding so the field stays off the chips; settling and iron contamination are the risks",join=3,flags={"holds_loop":dP>=loop},recipe=f"{nm}; gap {h_um} um; L {Lmm} mm")
# ferrofluid / oil film heat bridge across a rotor gap (replaces the dry gap in the key and rotor heat chains)
GAPK={"air":0.026,"helium":0.15,"ferrofluid in oil":0.2,"PAO film":0.14,"liquid metal film (Ga alloy)":16.5,"water film":0.6,"MoS2/graphite dry film (contact)":1.0,"PCM pocket (paraffin)":0.2}
for nm,k in GAPK.items:
    for g_um in (2,10):
        G_per_mm2=k/(g_um*1e-6)*1e-6      # W/K per mm2
        add(f"NM-E{len(CANDS)+1:03d}",f"Rotor-gap bridge: {nm}, gap {g_um} um","TS-M04 magnet-closed gate and rotor-joint media",["KEY","MAG","ORG"],"film in a rotor gap",["COM","ORG-O"] if "oil" in nm else ["MET"] if "metal" in nm else ["GAS"],
            dict(G_W_per_K_per_mm2=round(G_per_mm2,3),k=k,gap_um=g_um),S6(heat=sc(G_per_mm2/(0.026/(10e-6)*1e-6)),cooling=None,speed=None,power=None,bits=None,light=None),
            "liquid films in rotary joints are known; here it is the heat and power bridge of the overlapping rotors","liquid-metal film conducts electricity and attacks Al and Cu; ferrofluid is held in place by the magnet",join=2,flags={"liquid_metal":"metal" in nm},recipe=nm)
# ================================================================ TS-M05 PCM-in-scaffold stores (the storage units, the fats and waxes, the fibre-ice principle)
SCAF=[("cufoam",0.95,400.0),("alfoam",0.95,237.0),("graphfoam",0.9,150.0),("pencil",0.9,15.0),("pitchfibre",0.95,900.0),("cellulose",0.95,0.5),("kapok",0.97,0.3),("none",1.0,0.0)]
PCMS=[i for i in ("naac","paraffin","carnauba","candelilla","microwax","epsom","soywax","[REDACTED media B]","stearic","lauric") if i in MAT]
Pwin=300.0
for pid in PCMS:
    m=MAT[pid]
    if not (48<=m["Tm"]<=95): continue
    for sid,por,ks in SCAF:
        s=MAT[sid]["k"] if sid in MAT else 0
        if sid=="none": k=m["k"]; Ev=m["rho"]*(m["cp"]*(m["Tm"]-45)+m["Lh"]+m["cp"]*max(0,85-m["Tm"]))
        else:
            ksol={"cufoam":400,"alfoam":237,"graphfoam":1500,"pencil":15,"pitchfibre":900,"cellulose":0.5,"kapok":0.3}[sid]*(1-por)/3.0*1.0  # ligament network k_eff ~ (1-por)/3 * k_solid (A)
            k=ksol+por*m["k"]; Ev=por*m["rho"]*(m["cp"]*(m["Tm"]-45)+m["Lh"]+m["cp"]*max(0,85-m["Tm"]))
        L_cm=0.2; alpha=k/ (Ev/40.0 if Ev>0 else 1)/1.0; tau=(L_cm*1e-2)**2/(alpha*1e-6/1.0*1e0 if False else (k/(Ev*1e6/40.0)))
        burst_s=Ev/(Pwin/1.0)     # seconds of a 300 W overload absorbed per cm3
        base=MAT["naac"]["rho"]*(MAT["naac"]["cp"]*13+MAT["naac"]["Lh"]+MAT["naac"]["cp"]*27)
        add(f"NM-F{len(CANDS)+1:03d}",f"{pid} in {sid} scaffold (porosity {por})","TS-M05 phase-change stores in scaffolds",["STO","ORG","TWR","PYK"],"structured solid (store)",list(m["cats"])+(list(MAT[sid]["cats"]) if sid in MAT else []),
            dict(k_eff=round(k,2),E_J_cm3=round(Ev,0),charge_tau_s=round(tau,1),burst_s_per_cm3_at_300W=round(burst_s,2),Tm=m["Tm"]),
            S6(heat=sc(k/0.4),cooling=sc(Ev/base),speed=sc(Ev/base),power=sc(Ev/base),bits=None,light=None),
            "PCM in metal foam or graphite foam is published art; with the fats, waxes and fibre-ice principle for the tower and freed fan volume it is a recipe family",
            "k_eff from a ligament-network estimate (A); charge time falls with k",join=3,flags={"organic":pid in("paraffin","carnauba","candelilla","microwax","soywax","stearic","lauric")},recipe=f"{pid}; scaffold {sid}; porosity {por}")
# ================================================================ TS-M06 fibre-reinforced ice and fibre-PCM (the pykrete): aligned fibres give strength AND heat paths
FIB=[("pitchfibre",900,"carbon pitch fibre"),("cfrp",50,"carbon-fibre tow"),("basaltfibre",1.0,"basalt fibre"),("cellulose",0.5,"cellulose fibre"),("hemp",0.5,"hemp"),("wool",0.3,"wool"),("kapok",0.3,"kapok"),("aramid",0.5,"aramid"),("silk",0.5,"silk"),("steelwool",5.0,"steel wool")]
for host in ("ice","naac","paraffin","carnauba"):
    km=MAT[host]["k"]
    for fid,kf,flab in FIB:
        for phi in (0.02,0.05,0.10,0.20):
            kpar=(1-phi)*km+phi*0.5*kf; kperp=km*(1+phi) if kf>km else km
            hostE=MAT[host]["Lh"] if "Lh" in MAT[host] else 0
            add(f"NM-G{len(CANDS)+1:03d}",f"{flab} {phi*100:g} vol% aligned in {'ice (the fibre-ice)' if host=='ice' else host}","TS-M06 fibre-reinforced ice and PCM (pykrete principle)",["PYK","STO","ORG"],"structured solid",list(MAT[host]["cats"])+list(MAT.get(fid,{"cats":("COM",)})["cats"]),
                dict(k_along=round(kpar,1),k_across=round(kperp,2),k_matrix=km,gain_along=round(kpar/km,1),latent_kJ_kg=round(hostE*(1-phi)/MAT[host]["rho"],0) if hostE else 0),
                S6(heat=sc(kpar/km,0.5,16.0),cooling=sc(kpar/km,0.5,16.0),speed=sc(kpar/km,0.5,64.0),power=None,bits=None,light=None),
                "fibre-filled ice (pykrete) is old; carbon-fibre and graphite PCM composites are published; fibre-ice as a heat spreader in PPA-2 and fibre-PCM for the stores is the structure, not mapped",
                "strength gain of pykrete-type ice is known; the heat path along the fibres is the new use (A: eta 0.5)",join=3,flags={"organic_fibre":fid in("cellulose","hemp","wool","kapok","silk")},recipe=f"{flab}; phi {phi}; host {host}")
# ================================================================ TS-M07 natural-fill and aerogel hybrid covers (the down, kapok, wool, foam glass, space foil)
cv={c["id"]:c for c in MR["covers"]}
VACK2={"aerogel":0.004,"kapok":0.02,"down":0.02,"wool":0.02,"cotton":0.02,"cellulose":0.02,"hemp":0.02,"feather":0.02,"silk":0.02,"coir":0.025,"foamglass":0.03,"hgms":0.01,"cnf":0.004,"fumedsilica":0.006,"pir":0.015}
kap=["kapok","down","feather","silk","wool","cotton","hemp","coir","jute","flax","straw","felt","cellulose","fur","hair"]
for fid in kap:
    if fid not in MAT: continue
    m=MAT[fid]
    for opac in (None,"tio2","carbonblack","graphite"):
        for aero in (0.0,0.5,1.0):
            # aerogel powder (fumed silica as the open-source stand-in) fills the fibre voids: parallel mix of k (A)
            kf=m["k"]; ka=0.02
            k=(1-aero)*kf+aero*ka*(1.0 if opac is None else 0.85) if aero<1 else ka*(0.85 if opac else 1.0)
            q=k*C.COVER_REF["dT"]/(C.COVER_REF["thick_mm"]*1e-3); mass=m["rho"]*1000*C.COVER_REF["thick_mm"]*1e-3*(1-aero*0.5)+ (0.15*1000*C.COVER_REF["thick_mm"]*1e-3*aero if aero else 0)
            base_q=16.0
            if aero==0 and opac is None: continue
            add(f"NM-H{len(CANDS)+1:03d}",f"{fid} fibre with {int(aero*100)}% aerogel fill{(' and '+opac+' opacifier') if opac else ''}","TS-M07 natural-fill and aerogel hybrid covers",["ORG","COV","FOAM","FAN"],"fibre-and-powder blanket",list(m["cats"])+["CER"]+(list(MAT[opac]["cats"]) if opac else []),
                dict(k=round(k,4),q_W_m2=round(q,1),mass_kg_m2=round(mass,2),cost_usd_m2=round(m["cost"]*mass+ (40*0.15*C.COVER_REF["thick_mm"] if aero else 0),1),dry_sealed_only=True),
                S6(heat=sc(base_q/q,0.25,4.0),cooling=sc(base_q/q,0.25,4.0),speed=None,power=sc(base_q/q,0.25,4.0),bits=None,light=None),
                "aerogel blankets with fibres and opacifiers are commercial; natural-fibre cores in sealed space panels are the organic words, not mapped","bio fibres must stay dry and sealed (rot, moisture); outgassing in vacuum",join=2,flags={"bio":True},recipe=f"{fid}; aerogel {aero}; opacifier {opac}")
# ================================================================ TS-M08 fusible-alloy switch paste (the reverse mode, heat store and activity signal): insulating cold, conducting hot
for matx in ("paraffin","soyester","peg","carnauba"):
    km=MAT[matx]["k"]
    for phi in (0.3,0.5,0.6):
        for tm,lab in ((62,"Bi-In-Sn 62 C"),(138,"Bi-Sn 138 C")):
            ka=15.0 if tm==62 else 19.0
            k_cold=km*(1+2*phi*(1-km/ka)/(1+km/ka*0+0.0001)) if False else km+3*phi*km*(ka-km)/(ka+2*km-phi*(ka-km))   # Maxwell: isolated drops
            k_hot=(1-phi)*km+phi*ka*0.6      # drops coalesce into paths after melt and pressure (A: 60 percent of parallel limit)
            add(f"NM-I{len(CANDS)+1:03d}",f"Fusible-alloy drops ({lab}) {int(phi*100)} vol% in {matx}: cold insulating, hot conducting","TS-M08 switching paste",["STO","TWR","MAG"],"paste",["MET"]+list(MAT[matx]["cats"]),
                dict(k_cold=round(k_cold,2),k_hot=round(k_hot,1),switch_ratio=round(k_hot/k_cold,1),Tswitch=tm,dielectric_cold=True),
                S6(heat=sc(k_hot/k_cold,0.5,16.0),cooling=sc(k_hot/k_cold,0.5,16.0),speed=None,power=sc(k_hot/k_cold,0.5,32.0),bits=None,light=None),
                "low-melt alloy thermal interface materials are known; a switch tied to the tower's own activity heat and the reverse mode is the idea space","cold side is dielectric; hot side conducts: flag for shorts at the hot point; one-way aging unknown",join=2,flags={"switch":True},recipe=f"{lab}; matrix {matx}; phi {phi}")
# ================================================================ TS-M09 gas and gas-mix fills for gaps and sealed cases (the gases)
KG={"he":0.15,"h2":0.18,"ne":0.049,"n2":0.026,"ar":0.0177,"kr":0.0095,"xe":0.0055,"co2g":0.0166,"air":0.026,"sf6":0.013}
MW={"he":4.0,"h2":2.0,"ne":20.2,"n2":28.0,"ar":39.9,"kr":83.8,"xe":131.3,"co2g":44.0,"air":29.0,"sf6":146.0}
def kmix(a,b,x):
    # Wilke-type mixture rule with Mason-Saxena weights (A); x = mole fraction of a
    ka,kb=KG[a],KG[b]; ma,mb=MW[a],MW[b]
    phab=(1+math.sqrt(ka/kb)*(mb/ma)**0.25)**2/math.sqrt(8*(1+ma/mb)); phba=(1+math.sqrt(kb/ka)*(ma/mb)**0.25)**2/math.sqrt(8*(1+mb/ma))
    return x*ka/(x+(1-x)*phab)+(1-x)*kb/((1-x)+x*phba)
for a,b in (("he","ar"),("he","n2"),("he","xe"),("ne","kr"),("n2","xe"),("he","co2g")):
    for x in (0.2,0.5,0.8):
        k=kmix(a,b,x); safe=(a not in("h2","sf6") and b not in("h2","sf6"))
        add(f"NM-J{len(CANDS)+1:03d}",f"Gas mix {int(x*100)} mol% {a} + {b}","TS-M09 gas mixes",["GEL","KEY","SPC"],"gas",["GAS"],dict(k_mix=round(k,4),k_n2=0.026,ratio_vs_n2=round(k/0.026,2),inert=safe),
            S6(heat=sc(k/0.026,0.25,8.0),cooling=sc(k/0.026,0.25,8.0),speed=None,power=None,bits=None,light=None),"binary gas mixtures: handbook data","heat conduction in a 10 um gap rises with helium; helium leaks; xenon and krypton insulate",join=1,flags={"inert":safe},recipe=f"{a}/{b} {x}")
# ================================================================ TS-M10 powder and gel damping mounts (the powders, shells, sound and vibration words, shock gap)
for pid,lab,Q in (("sand","dry sand",3.2),("shellpow","crustacean shell powder",3.0),("hgms","hollow glass microspheres",2.8),("expclay","expanded clay beads",3.4),("quartz","quartz sand",3.2),("cornstarch","cornstarch-in-oil suspension (shear-thickening)",2.6),("obsidian","obsidian grit",3.3),("basaltdust","basalt dust",3.1),("ash","volcanic ash",3.0)):
    if pid not in MAT: continue
    add(f"NM-K{len(CANDS)+1:03d}",f"{lab} powder-damping cell for shock and seismic mounts","TS-M10 powder damping",["SND","ORG","VOL","TWR"],"powder",list(MAT[pid]["cats"]),dict(Q_resonance=Q,Q_bare=15.0,reduction_x=round(15/Q,1)),
        S6(power=None,speed=sc(15/Q,0.25,8.0),heat=None,cooling=None,bits=None,light=None),"particle damping is published art","values are class estimates (A); only a shake test settles the order",join=2,flags={"estimate":True},recipe=f"{lab}")
save("newmedia_raw",dict(n=len(CANDS)))
# ---------------------------------------------------------------- patent screen (for counsel) and ranking
def best_dims(c): return {d:v for d,v in c["scores"].items if v is not None}
for c in CANDS:
    sc_=best_dims(c); hi=[d for d,v in sc_.items if v>=0.60]    # >= 1.5x better than baseline
    u1=len(hi)>=2
    u2=bool(c["flags"].get("removes_tradeoff") or (c["flags"].get("dielectric") and c["flags"].get("beats_liquid_metal")) or c["flags"].get("two_jobs_one_channel") and c["flags"].get("light_ok"))
    st=c["metrics"]; u3=(st.get("gain_along",0)>=8) or (st.get("switch_ratio",0)>=8) or (st.get("holds_loop") is True and c["family"].startswith("TS-M04"))
    own=c["joins"]>=2
    c["screen"]=dict(multi_function=u1,removes_tradeoff=bool(u2),structure_beyond_mixing=bool(u3),his_structures_joined=c["joins"],dims_over_1p5x=hi)
    commodity=c["family"].split(" ")[0] in ("TS-M05","TS-M07","TS-M09","TS-M10")
    c["patent_screen"]="possible" if ((u2 or u3) and own and not commodity) else "trade-secret"
    c["best_score"]=round(sum(sc_.values)/len(sc_),2) if sc_ else 0
    c["max_score"]=max(sc_.values) if sc_ else 0
# one recipe family can create many near-identical rows: keep the best 6 per family for the lists
from collections import defaultdict
byf=defaultdict(list)
for c in CANDS: byf[c["family"]].append(c)
OUT=dict(n=len(CANDS),by_family={f:len(v) for f,v in byf.items},cands=CANDS)
save("newmedia",OUT)
print(len(CANDS),{f:len(v) for f,v in byf.items})
from collections import Counter
print(Counter(c["patent_screen"] for c in CANDS))
for f,v in byf.items:
    pp=[c for c in v if c["patent_screen"]=="possible"]
    top=sorted(v,key=lambda c:-(c["max_score"]*0.5+c["best_score"]))[:2]
    print(f,len(pp),[ (c["name"][:60],c["metrics"]) for c in top])
