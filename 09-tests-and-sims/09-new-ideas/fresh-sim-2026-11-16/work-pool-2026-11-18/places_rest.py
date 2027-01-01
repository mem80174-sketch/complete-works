# -*- coding: utf-8 -*-
"""PLACES: the remaining gaps (the 6:43 AM 'Place: run the rest'; earlier 12:58 AM 'all the climates n space', 1:39 AM 'Gaps? Moon etc?'): lightning, fire and wildfire smoke, flood and tsunami, hail and ice, biofouling,
single-event upsets and radiation, and the lab-data gaps (tornado sensitivity of the tower model). Run for all 18 places (E01 to E14, P01 to P04) and for the three tiers C (Commercial), M (Military, generic) and P (Private).
Exposure numbers are public-typical ranges (A). Writes results/places_rest.json"""
from common import *
import math, random
import mats_extra as XM, screen as S
XM.add_all; MAT=C.MATS
import c_places as P
PL=P.all_places; OUT={}
SCR={r["id"]:r for r in S.run}
# exposure per place: (flash density per km2 per yr, wildfire 0..3, flood 0..3, hail/ice 0..3, biofouling 0..3, radiation factor vs sea level DRAM, altitude km)
EXP={"E01":(5,1,1,1,0,1.0,0.1),"E02":(2,2,1,1,0,1.1,0.5),"E03":(2,2,1,1,0,1.1,0.5),"E04":(30,0,3,1,2,1.0,0.0),"E05":(4,1,1,2,0,1.0,0.2),"E06":(0.2,1,1,3,0,1.2,0.3),"E07":(3,1,0,3,0,2.0,3.0),
"E08":(0,0,0,0,0,0.3,-0.1),"E09":(0,0,2,0,1,0.3,-0.1),"E10":(0,0,0,0,3,0.1,-0.5),"E11":(0,0,0,0,2,0.1,-0.3),"E12":(0,0,0,0,0,2000,500.0),"E13":(0,0,0,0,0,1.0,0.1),"E14":(2,0,2,1,2,1.0,0.1),
"P01":(0,0,0,0,0,1500,0),"P02":(0,0,0,0,0,1500,0),"P03":(0,0,0,0,0,500,0),"P04":(0,0,0,0,0,0.01,0)}
NAMES={p["id"]:p["name"] for p in PL}
# ---------------------------------------------------------------- 1 LIGHTNING
MU0=4e-7*math.pi
def induced_V(I_kA,dIdt_kA_us,d_m,area_m2): return MU0*area_m2/(2*math.pi*d_m)*dIdt_kA_us*1e3/1e-6      # volts, loop in the field of a vertical channel at distance d
LT=[]
for d in (10,30,100,300,1000):
    for A in (0.001,0.01,0.1,1.0):
        LT.append(dict(d_m=d,loop_m2=A,V_unshielded=round(induced_V(30,100,d,A),1),V_metal_case_40dB=round(induced_V(30,100,d,A)/100,2),V_fibre=0.0))
OUT["lightning_induced"]=LT
def p_strike(Ng,R_m): return 1-math.exp(-Ng*math.pi*(R_m/1000.0)**2)       # per year, strike within R metres of the site
OUT["lightning_p_within"]={pid:dict(Ng=EXP[pid][0],p100m=round(p_strike(EXP[pid][0],100),3),p30m=round(p_strike(EXP[pid][0],30),4),p1km=round(p_strike(EXP[pid][0],1000),3)) for pid in EXP}
OUT["lightning_notes"]=["The optical links carry no current: an induced surge cannot ride the light. The weak spots are the power lines, metal pipes of the coolant loop, data copper at the rack and any metal radiator mast.",
 "A direct strike on the enclosure puts about 30 kA through the case: only a lightning rod and bonded Faraday case save it; no chip survives a direct hit on its own.",
 "Surge parts: spark gap or varistor at the power entry, isolating (non-metal) coolant hoses, glass-fibre or ceramic standoffs, optical fibre between buildings."]
# ---------------------------------------------------------------- 2 FIRE AND WILDFIRE (1-D transient wall, explicit finite difference)
SIG=5.670374419e-8
def fire_wall(layers,q_ext=50e3,t_end=1800.0,T0=300.0,eps=0.9,h=15.0,Tamb_fire=300.0):
    """layers: list of (thickness m, k, rho, cp). Implicit (backward Euler) finite volumes on a graded mesh, 1 s steps; outer face gets absorbed flux less re-radiation and convection (linearised each step); inner face adiabatic."""
    import numpy as np
    nodes=[]
    for (t,k,rho,cp) in layers:
        n=1 if t<=0.004 else 24
        nodes+=[(t/n,k,rho,cp)]*n
    N=len(nodes); dx=np.array([n[0] for n in nodes]); k=np.array([n[1] for n in nodes]); C_=np.array([n[2]*n[3]*n[0] for n in nodes])
    kh=2*k[:-1]*k[1:]/(k[:-1]+k[1:]); G=kh/((dx[:-1]+dx[1:])/2)         # conductance between nodes W/m2K
    T=np.full(N,T0); dt=1.0; t=0.0; Tmax=T0
    while t<t_end:
        Ts=T[0]; hr=eps*SIG*4*Ts**3; q0=eps*q_ext+eps*SIG*(3*Ts**4+Tamb_fire**4)*1.0-0*Ts   # linearised: q = eps*q_ext - eps*sig*(Ts^4-Tamb^4) - h(Ts-Tamb)
        # build A T_new = rhs
        a=np.zeros(N); b=np.zeros(N); c=np.zeros(N); r=np.zeros(N)
        for i in range(N):
            b[i]=C_[i]/dt; r[i]=C_[i]/dt*T[i]
            if i>0: b[i]+=G[i-1]; a[i]=-G[i-1]
            if i<N-1: b[i]+=G[i]; c[i]=-G[i]
        b[0]+=hr+h; r[0]+=eps*q_ext+(eps*SIG*(3*Ts**4+Tamb_fire**4))+h*Tamb_fire
        # Thomas
        cp_=np.zeros(N); dp_=np.zeros(N); cp_[0]=c[0]/b[0]; dp_[0]=r[0]/b[0]
        for i in range(1,N):
            m=b[i]-a[i]*cp_[i-1]; cp_[i]=c[i]/m if i<N-1 else 0; dp_[i]=(r[i]-a[i]*dp_[i-1])/m
        Tn=np.zeros(N); Tn[-1]=dp_[-1]
        for i in range(N-2,-1,-1): Tn[i]=dp_[i]-cp_[i]*Tn[i+1]
        T=Tn; t+=dt; Tmax=max(Tmax,T[-1])
    return T[-1]-273.15,T[0]-273.15
def L_(mid,t): m=MAT[mid]; return (t,m["k"],m["rho"]*1000,m["cp"]*1000)
STEEL=(0.003,45.0,7850.0,490.0)
INS={"foamglass (the hull foam-glass)":"foamglass","rock wool (volcanic)":"rockwool","aerogel blanket":"aerogel","pumice or perlite fill (volcanic)":"pumice","geopolymer (the Warmcrete class)":"geopoly","calcium silicate board":"calsil","gypsum board (sheetrock)":"gypsum","UHPC concrete":"cement","AAC block":"aac",
 "PIR foam (burns)":"pir","cellulose fill (burns)":"cellulose","kapok or down fill (burns)":"kapok","wood (chars)":"wood","fibreglass wool":"fibreglass"}
FR=[]
for flux,lab,tend in ((25e3,"house-fire radiant, 30 min",1800.0),(50e3,"wildfire front, 10 min",600.0),(100e3,"wildfire crown fire, 5 min",300.0)):
    for nm,mid in INS.items:
        for t_mm in (25,50,100,200):
            Tin,Ts=fire_wall([STEEL,L_(mid,t_mm*1e-3)],flux,tend)
            comb=MAT[mid]["Thi"]<300 or mid in("pir","cellulose","kapok","wood")
            FR.append(dict(exposure=lab,flux_kW_m2=flux/1e3,ins=nm,mm=t_mm,T_inner_C=round(Tin,0),T_outer_C=round(Ts,0),combustible=comb,inner_ok_85=Tin<85))
OUT["fire"]=FR
OUT["fire_min_mm"]={ex:{nm:next((r["mm"] for r in FR if r["exposure"]==ex and r["ins"]==nm and r["inner_ok_85"] and not (r["combustible"]) ),None) for nm in INS} for ex in set(r["exposure"] for r in FR)}
OUT["smoke"]=dict(soot_PM_ug_m3_wildfire=[100,500,1000],filter_loading_g_m2_per_day={k:round(v*1e-6*1.0*86400,2) for k,v in {"100":100,"500":500,"1000":1000}.items},note="smoke particles are conductive soot and clog fins: sealed case with outside radiator, no open air path; air-cooled fan builds have a 1 m/s face velocity (dust model)")
# ---------------------------------------------------------------- 3 FLOOD AND TSUNAMI
FL=[]
for depth in (0.5,1,3,10,30):
    P_kPa=1000*9.81*depth/1e3
    FL.append(dict(depth_m=depth,hydro_kPa=round(P_kPa,1)))
OUT["flood_pressure"]=FL
# tsunami / flood flow drag on a 1 x 1 m cabinet face, and debris impact
OUT["flood_drag"]=[dict(v_m_s=v,Cd=1.5,F_kN_per_m2=round(0.5*1025*1.5*v*v/1e3,1)) for v in (2,5,8,12)]
OUT["flood_debris"]=[dict(mass_kg=m,v_m_s=v,E_kJ=round(0.5*m*v*v/1e3,1)) for m,v in ((50,3),(500,5),(5000,6))]
# buoyancy: enclosure of volume V, mass m, with foam-glass cell fraction f (the hull foam-glass; rho 0.12)
BU=[]
for V in (1.0,10.0):
    for f in (0.0,0.2,0.4):
        m_shell=V**(2/3)*6*0.005*7850      # 5 mm steel box
        m_eq=V*(1-f)*400.0+V*f*120.0       # contents avg 400 kg/m3 (A)
        BU.append(dict(V_m3=V,foam_fraction=f,mass_kg=round(m_shell+m_eq,0),net_buoyancy_kg=round(1000*V-(m_shell+m_eq),0),floats=1000*V>(m_shell+m_eq)))
OUT["flood_buoyancy"]=BU
OUT["flood_cooling_bonus"]=dict(air_natural_conv_W_m2K=8,water_natural_conv_W_m2K=500,note="a sealed, watertight module cooled by an outside radiator runs COOLER when submerged: natural convection in water is 50 to 100 times better than in air. The danger is the seal, the power connection and silt, not the heat.")
# ---------------------------------------------------------------- 4 HAIL AND ICE
HL=[]
for D_mm in (25,50,75,100,150):
    r=D_mm/2e3; m=4/3*math.pi*r**3*900; v=min(9.0*math.sqrt(D_mm/10.0)*1.0*math.sqrt(10)/math.sqrt(10)*1.0,60.0)   # terminal speed about 9 sqrt(D cm) m/s -> D in cm below
    v=9.0*math.sqrt(D_mm/10.0)
    E=0.5*m*v*v
    for t in (1,2,3,6):
        Eok=25.0*(t**1.5)     # J, aluminium panel no-puncture class estimate (A)
        HL.append(dict(D_mm=D_mm,v_m_s=round(v,0),E_J=round(E,0),t_mm=t,safe=E<=Eok,allow_J=round(Eok,0)))
OUT["hail"]=HL
ICE=[]
for t_mm in (5,10,25,50):
    mass=900*t_mm*1e-3; R=t_mm*1e-3/2.2
    ICE.append(dict(ice_mm=t_mm,load_kg_m2=round(mass,1),extra_dT_K_at_500W_m2=round(500*R,1),melt_power_W_m2_to_clear_in_1h=round(mass*334e3/3600,0)))
OUT["ice"]=ICE
OUT["ice_notes"]=["Freezing rain at 5 mm per hour needs about 460 W per square metre to stay ahead of it; a loaded radiator sheds 300 to 1,000 W per square metre of waste heat, so the reverse mode (waste heat routed to the cold surface) can clear ice during ordinary operation.",
 "Ice layer heat penalty is small (10 K for 45 mm); the damage risks are load (up to 45 kg per square metre) and blocked louvres."]
# ---------------------------------------------------------------- 5 BIOFOULING
BF=[]
for kind,thick_mm,rate in (("slime film (biofilm)",1.0,"weeks"),("soft algae mat",5.0,"months"),("barnacle and mussel layer",30.0,"1 year warm sea"),("heavy fouling",80.0,"2 years warm sea")):
    R=thick_mm*1e-3/(0.6 if "slime" in kind or "algae" in kind else 1.0)
    Uclean=500.0; Uf=1/(1/Uclean+R)
    BF.append(dict(kind=kind,thick_mm=thick_mm,R_m2K_W=round(R,5),U_ratio=round(Uf/Uclean,3),after=rate))
OUT["biofouling"]=BF
AF=[("copper-nickel 90/10 sheet (cuni)","cuni","metal sheds fouling; known; 0.1 mm/yr corrosion",0.1),("brass / bronze sheet","brass","some copper release",0.3),("silicone foul-release paint (outside only)","siliconerub","slippery; fouling washes off at speed; outside radiator only",0.3),
    ("ultrasonic transducer (the sound and vibration words)","pzt","ultrasound at 20 to 40 kHz keeps biofilm off a few metres around the transducer",0.4),("hot flush 65 C for 5 min weekly (the reverse mode and heat store)","hotflush","kills settled larvae and slime; costs 5 min of loop heat",0.6),
    ("electro-chlorination at the intake","chlor","small cell makes hypochlorite from seawater; corrosive: outside only",0.7),("UV lamp at the intake","uv","kills larvae in the water stream",0.5),("smooth hard coating (ceramic, glass-like)","glasscoat","fouling grips less; needs scrubbing",0.2)]
OUT["antifoul"]=[dict(option=a,mat=b,note=c,efficacy_A=e) for a,b,c,e in AF]
# ---------------------------------------------------------------- 6 RADIATION AND SINGLE-EVENT UPSETS
FIT_SL=20.0                      # FIT per Mbit, sea level, DRAM class (A; range x10)
bits_tower=16*24e9               # 16 layers x 24 Gb (A, HBM-class tower)
def sef_per_bit_s(factor): return FIT_SL/1e9/3600.0/1e6*factor
def alt_factor(h_km): P_mb=1013.25*math.exp(-h_km/7.4); return math.exp((1033-P_mb*1.0197)/131.3) if h_km>=0 else 0.3
RAD=[]
TIERS={"C":dict(label="Commercial",ecc="SECDED 72/64",scrub_s=3600.0,cell=1.0,mbu=0.08,devfail=False),"M":dict(label="Military (generic)",ecc="SECDED + hardened cells + 1 s scrub",scrub_s=1.0,cell=0.2,mbu=0.04,devfail=False),"P":dict(label="Private",ecc="chipkill-class + spare lanes + 10 s scrub",scrub_s=10.0,cell=1.0,mbu=0.08,devfail=True)}
for pid,(Ng,wf,fl,ha,bf,rf,hkm) in EXP.items:
    factor=rf if pid in ("E12","P01","P02","P03","P04") else rf*alt_factor(hkm)/1.0
    for t,tc in TIERS.items:
        lam=sef_per_bit_s(factor)*tc["cell"]                      # upsets per bit per second
        n_events=lam*bits_tower                                   # per second per tower (single-bit)
        words=bits_tower/64.0; lam_w=lam*72                       # per word per second
        # uncorrectable in SECDED = two upsets in the same word before scrub, plus multi-bit upsets that hit one word
        unc_double=words*(lam_w**2)*tc["scrub_s"]/2.0
        unc_mbu=n_events*tc["mbu"]*0.3                            # 30 percent of multi-bit events put 2+ bits in one word (A)
        rate_unc=unc_double+unc_mbu
        if tc["devfail"]: rate_unc*=0.01                          # chipkill-class corrects symbol or device errors (A: 100x)
        RAD.append(dict(place=pid,tier=t,upsets_per_tower_per_day=round(n_events*86400,4),uncorrectable_per_tower_year=round(rate_unc*3.156e7,6),factor=round(factor,2)))
OUT["radiation"]=RAD
OUT["radiation_notes"]=["Sea-level soft-error rate used: 20 FIT per Mbit (A, a 10x range either way). Altitude factor from the JEDEC-style pressure rule. Space factors 500 to 2,000 times sea level are class estimates (A).",
 "The optical hold-until-change latch is a light and photodiode cell: single-event transients on the detector are an open item. No radiation data exist for it.",
 "Total dose (not upsets) is the Moon, GEO and Jupiter-class killer: see the dose table in the earlier gap pass; shielding with regolith or water is the answer there, not ECC."]
# ---------------------------------------------------------------- 7 LAB-DATA GAPS: tornado sensitivity of the tower model
T=model; mm,W,RIF,RTOP=T.mm,T.W,T.RIF,T.RTOP
def cls(name):
    if name=="MA": return dict(g_side=4.0,Rif=RIF,Rtop=RTOP*0.8-mm(15-3.23))
    if name=="MB water": return dict(g_side=6.0,Rif=RIF*0.5,Rtop=mm(13.0),cav_every=2,Rcav=mm(60.0))
    if name=="MC R134a-class": return dict(g_side=6.0,Rif=RIF*0.34,Rtop=mm(max(3.5,13*77e3/35e3)),cav_every=1,Rcav=mm(1e6/35e3))
base={n:W(cls(n)) for n in ("MA","MB water","MC R134a-class")}
TOR=[]
def tweak(n,key,f):
    cf=cls(n)
    if key=="side wrap conductance g_side":cf["g_side"]/=f
    elif key=="bond interface Rif": cf["Rif"]*=f
    elif key=="top path R (paste + contact)": cf["Rtop"]*=f
    elif key=="cavity R (fluid film)":
        if "Rcav" in cf: cf["Rcav"]*=f
        else: return None
    elif key=="boiling or channel h (cavity and top)":
        cf["Rtop"]*=f
        if "Rcav" in cf: cf["Rcav"]*=f
    return cf
for key in ("side wrap conductance g_side","bond interface Rif","top path R (paste + contact)","cavity R (fluid film)","boiling or channel h (cavity and top)"):
    row=dict(parameter=key)
    for n in base:
        lo=tweak(n,key,2.0); hi=tweak(n,key,0.5)
        row[n]=None if lo is None else dict(W_if_2x_worse=round(W(lo),0),W_if_2x_better=round(W(hi),0),swing_pct=round((W(hi)-W(lo))/base[n]*100,0))
    TOR.append(row)
OUT["tornado_base"]={k:round(v,0) for k,v in base.items}; OUT["tornado"]=TOR
OUT["lab_gaps"]=[
 dict(item="Hybrid-bond interface thermal resistance (Rif)",why="small lever in this model (7 percent or less when it moves 2x); no measurement exists for the stack, so it is a check, not a priority",test="thermal test die with heater and sensors across one bond layer"),
 dict(item="Side-wrap contact conductance (graphite sheet to tower sides)",why="biggest lever for the near-term towers: 2x worse or better moves class MA by about 70 percent (tornado table)",test="sheet-wrapped dummy tower on a hot plate"),
 dict(item="Flow-boiling h in 50 um by 150 um cavities for the picked fluid",why="biggest lever for the ceiling classes: a 2x change moves heat by 80 to 120 percent (tornado table); the bands are class values, not data",test="single-cavity boiling cell with R134a or R1224yd(Z)"),
 dict(item="Vapour-flow limit (50 m/s assumption) in the cavity",why="caps the ceiling (R1233zd and R1336mzz are cap-limited)",test="two-phase pressure drop in a cavity row"),
 dict(item="Alignment efficiency of field-aligned dielectric flakes",why="decides whether the aligned dielectric paste beats liquid metal (break-even about 0.1)",test="cure a 10 mm by 10 mm pad in a 0.5 T field and measure R"),
 dict(item="Optical latch cell: single-event transient and total dose",why="no radiation data for the photodiode or laser cell",test="proton or heavy-ion beam time (a service)"),
 dict(item="Liquid-core light loss in the hollow core (real liquids at 1310 nm)",why="loss numbers here are class values with a factor 3 range",test="spectrometer on a 5 mm liquid column"),
 dict(item="Outgassing of paste, gel and wax candidates near optics",why="decides which organic options survive the optics screen",test="quartz crystal microbalance outgassing test (ASTM E1559-class)"),
 dict(item="Pump efficiency of a mm-scale gear pump",why="the one place pump efficiency moved earlier results",test="bench pump on water at 200 kPa"),
 dict(item="Rotor-set wear and contact resistance of a touching bearing set",why="decides whether bearings can carry power or data",test="bearing life test at one rpm and load")]
# ---------------------------------------------------------------- PLACE x HAZARD x TIER residual index (0 none .. 3 severe exposure; mitigation C/M/P lowers it)
MIT={"lightning":{"C":0.5,"M":0.2,"P":0.3},"fire":{"C":0.5,"M":0.25,"P":0.3},"flood":{"C":0.5,"M":0.3,"P":0.25},"hail_ice":{"C":0.5,"M":0.25,"P":0.35},"biofouling":{"C":0.6,"M":0.35,"P":0.3}}
HZ=[]
for pid,(Ng,wf,fl,ha,bf,rf,hkm) in EXP.items:
    lt=0 if Ng==0 else (3 if Ng>=20 else 2 if Ng>=4 else 1)
    ex={"lightning":lt,"fire":wf,"flood":fl,"hail_ice":ha,"biofouling":bf}
    row=dict(place=pid,name=NAMES[pid][:50],**{f"{h}_exposure":v for h,v in ex.items})
    for t in "CMP":
        row[f"{t}_residual"]={h:round(v*MIT[h][t],2) for h,v in ex.items}
    HZ.append(row)
OUT["hazard_matrix"]=HZ
# which of the materials survive each hazard
OUT["material_hazard_notes"]={"fire":"combustible fills (down, kapok, wool, cellulose, PIR, wood) must not be used on the fire-side of a wildfire-zone enclosure; foam glass, rock wool, aerogel, pumice, geopolymer and calcium silicate pass.",
 "flood":"foam-glass cells and sealed cases float; hygroscopic fills (sugar, cotton, paper, salts) fail if the seal fails.",
 "hail_ice":"outside radiator faces need 2 to 3 mm aluminium or a hail screen above 50 mm stones; ice is a load and a louvre blocker.",
 "biofouling":"copper-nickel, hot flush and ultrasound are the options that use the words (reverse mode, sound and vibration).",
 "lightning":"optical links and glass or ceramic standoffs stay immune; metal pipes and power lines are the path."}
save("places_rest",OUT)
print("fire min mm",{k:{n:v for n,v in d.items if v} for k,d in OUT["fire_min_mm"].items})
print([ (r["place"],r["tier"],r["upsets_per_tower_per_day"],r["uncorrectable_per_tower_year"]) for r in RAD if r["tier"] in "CP" and r["place"] in("E05","E07","E12","P01")])
print(OUT["tornado_base"]); [print(t["parameter"],t["MA"],t["MB water"],t["MC R134a-class"]) for t in TOR]
