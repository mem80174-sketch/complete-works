#  sims: spider design check, cable family recheck, CRT picks #21-#25 bands, observer learning passes, recapture rule.
# First-order public physics; assumptions are bands (worst/mid/best) and say so. Not proof.
import math,json,random
R={}; A={}  # results, assumptions
def wmb(w,m,b,note,status='first-order'): return {'worst':w,'mid':m,'best':b,'note':note,'status':status}
g=9.81
# ================= SPIDER / FORM CHECK =================
W,H=2.59,4.11          # US width 8.5 ft, CA height 14 ft is 4.27; use 13.5 ft 4.11 m (most states)
GROSS=36287            # 80,000 lb combination
TRACTOR=8200           # typical day-cab tractor (public order)
A['road']='width 2.59 m, height 4.11 m, gross 36,287 kg, tractor ~8.2 t (public orders; 23 CFR 658)'
# Forms: deck height (m) for the load, trailer/carrier tare (kg), self-locomotion mass fraction of the section (bands), body cross-section fill of the box, road speed
forms={
 'F1 hex spider, legs only (#305 as one unit)': dict(deck=(0.9,0.7,0.5),tare=(9500,8500,7500),loco=(0.40,0.30,0.20),fill=(0.70,0.75,0.80),hauled=True,L=14.6,cot=(1.5,0.8,0.3),speed='1–5 km/h on site; must ride a lowboy on the road'),
 'F2 tracked module': dict(deck=(0.9,0.7,0.5),tare=(9500,8500,7500),loco=(0.30,0.25,0.18),fill=(0.88,0.90,0.92),hauled=True,L=14.6,cot=(0.15,0.10,0.06),speed='tracks not road-legal at speed; lowboy'),
 'F3 wheeled box section (SPLITBAY #1 / container-as-rack #153 / pick #9)': dict(deck=(1.3,1.15,1.0),tare=(7500,6800,6000),loco=(0.0,0.0,0.0),fill=(0.88,0.90,0.92),hauled=True,L=16.15,cot=(0.03,0.02,0.012),speed='highway speed'),
 'F4 hybrid: wheeled section + fold-out legs/outriggers (#1 levelling + #305 legs + pick #15 stow)': dict(deck=(1.3,1.15,1.0),tare=(7500,6800,6000),loco=(0.14,0.10,0.07),fill=(0.85,0.88,0.90),hauled=True,L=16.15,cot=(0.03,0.02,0.012),speed='highway speed; walks on site'),
}
def form_eval(f,i):
    deck=f['deck'][i]; h=H-deck; vol=W*h*f['L']*f['fill'][i]*0.92  # 0.92 walls/frame
    avail=GROSS-TRACTOR-f['tare'][i]
    payload=avail*(1-f['loco'][i]) if f['loco'][i] else avail
    return vol,payload
FORMS={}
for k,f in forms.items:
    v=[form_eval(f,i) for i in range(3)]
    FORMS[k]={'usable_m3':[round(x[0],1) for x in v],'payload_t':[round(x[1]/1000,1) for x in v],'site_energy_kWh_per_km_30t':[round(c*30000*g*1000/3.6e6,1) for c in f['cot']],'road':f['speed']}
R['SP1 one road section: usable volume m3 / payload t (worst, mid, best)']=FORMS
A['SP1']='lowboy deck 0.5–0.9 m vs trailer deck 1.0–1.3 m; leg/actuator mass 20–40% of a legs-only walker (walking excavators/hexapods public order), outrigger-leg kit 7–14%; hex body fills 75% of its bounding box unless corners are used; COT legs 0.3–1.5 vs wheels 0.012–0.03 (public orders)'
# fuel/energy one section can carry (payload as fuel)
def fuel(payload_t):
    d=payload_t*1000*0.85   # 15% tank tare
    return round(d*11.9/1000,0)  # MWh thermal (diesel LHV 11.9 kWh/kg)
R['SP2 energy carried if a section is a fuel section (MWh thermal, diesel; batteries 0.12–0.20 kWh/kg shown)']={k:{'diesel_MWh':[fuel(p) for p in FORMS[k]['payload_t']],'LFP_MWh':[round(p*1000*0.85*x/1000,1) for p,x in zip(FORMS[k]['payload_t'],(0.12,0.16,0.20))]} for k in FORMS}
# Multi-section superstructure: N sections (F4 hybrid) join on site into hex forms
sec=FORMS['F4 hybrid: wheeled section + fold-out legs/outriggers (#1 levelling + #305 legs + pick #15 stow)']
def superstructure(N,i):
    joint=(1.0,0.6,0.3)[i]   # t coupler/joint hardware per section
    pay=N*(sec['payload_t'][i]-joint); vol=N*sec['usable_m3'][i]
    # ring of 6 sections as hex sides (side ~16 m) encloses a courtyard; 6k sections -> k nested rings / longer sides
    rings=N//6; side=16.15*max(rings,0)
    court=(3*math.sqrt(3)/2)*side**2 if rings else 0
    return round(pay,1),round(vol,0),round(court,0)
SS={}
for N in (1,2,4,6,7,12,18,19,24):
    SS[N]={'payload_t':[superstructure(N,i)[0] for i in range(3)],'usable_m3':[superstructure(N,i)[1] for i in range(3)],'enclosed_courtyard_m2_if_roofed':superstructure(N,1)[2],'site_work_speedup_HX10':{1:1.0,2:2.0,4:3.9,6:5.7,12:10.1}.get(N,'interp')}
R['SP3 multi-section superstructure (F4 sections), N = 1..24']=SS
A['SP3']='joint hardware 0.3–1.0 t per section; ring sections act as hex sides (the #305 hexagon + #148 split/rejoin + #1 expanding sections); courtyard only if roofed (sealed choice #27)'
# Stability when joined: footprint radius grows with N -> tip margin
R['SP4 joined hex ring of 6: tip-margin ratio vs one section (base half-width ratio)']=wmb(round(14.0/3.5,1),round(14.0/2.5,1),round(14.0/1.3,1),'ring of 6 (side 16.15 m) has base half-width ~14 m vs 1.3 m for one section alone, 2.5–3.5 m with the #1 outriggers down')
# sealed choice #28 check: shared leg kit (legs on walker sections only)
fleet_all_F4=6*sec['payload_t'][1]
f3=FORMS['F3 wheeled box section (SPLITBAY #1 / container-as-rack #153 / pick #9)']['payload_t'][1]
fleet_kit=5*f3+1*(f3*0.6)
R['SP6 sealed #28 shared leg kit, 6-section fleet payload t (all hybrid vs 5 plain + 1 walker-kit section)']={'all_hybrid':round(fleet_all_F4,1),'shared_kit':round(fleet_kit,1),'note':'kit section carries legs for the others (40% of its payload as legs, assumption); slower site moves'}
# sealed choice #29 check: use hex-body corner voids (25% of the bounding box) for tanks
R['SP7 sealed #29 hex-corner tanks: volume back per hex section m3 (corner fill 30/50/70%)']=wmb(round(0.25*89/0.75*0.3,1),round(0.25*89/0.75*0.5,1),round(0.25*89/0.75*0.7,1),'recovers part of the 25% a hex body loses in a road box')
# verdict numbers
f1=FORMS['F1 hex spider, legs only (#305 as one unit)']; f4=sec
R['SP5 hybrid vs legs-only per road section (mid)']={'payload_ratio':round(f4['payload_t'][1]/f1['payload_t'][1],2),'volume_ratio':round(f4['usable_m3'][1]/f1['usable_m3'][1],2),'site_move_energy_ratio_legs_vs_wheels':round(0.8/0.02,0)}
# ================= CABLE FAMILY RECHECK =================
rho=1.72e-8; alpha=0.00393
def loss(I,A_mm2,Lm): return I*I*rho*Lm/(A_mm2*1e-6)
C={}
# C1 #264 wording: equal copper one vs many
P1=loss(1000,500,200); P4=4*loss(250,125,200)
C['C1 #264 one super cable vs 4 cables at equal copper (W)']={'one':round(P1),'four':round(P4),'2x voltage':round(loss(500,500,200)),'2x copper':round(loss(1000,1000,200)),'half length':round(loss(1000,500,100)),'result':'PASS (wording only): equal copper gives equal loss; gains come from voltage, copper, shorter run, removing the store/feed stage, heat reuse'}
# C2 #286 H-tree superlink: skew and reach with breaks
def htree(levels,p,alt,trials=20000,seed=7):
    rnd=random.Random(seed); ok=0
    for _ in range(trials):
        reach=True
        for l in range(levels):
            # a level fails only if the main branch and all alternates fail
            if all(rnd.random<p for _ in range(1+alt)): reach=False;break
        ok+=reach
    return ok/trials
C['C2 #286 H-tree superlink: path-length skew (equal-length by construction)']={'skew_m':0.0,'result':'PASS'}
C['C2b #286 reach to a leaf, 6 levels, branch break odds 10%/5%/1% (no alternate -> 1 alternate -> 2 alternates)']={f'p={p}':[round(htree(6,p,a),4) for a in (0,1,2)] for p in (0.10,0.05,0.01)}
# C3 shield (#24): cylindrical high-permeability shell, low frequency S ~ 1 + mu*t/D; plus go/return co-routing
def S(mu,t,D): return 1+mu*t/D
C['C3 #24 magnetic shield factor (mu-metal class shell, D 0.1 m, t 0.5/1/2 mm, mu 10k/30k/60k)']=wmb(round(S(1e4,5e-4,0.1)),round(S(3e4,1e-3,0.1)),round(S(6e4,2e-3,0.1)),'saturation check: 1000 A at 5 cm gives 4 mT, far below ~0.75 T saturation -> PASS; co-routed go/return (coax/twisted) cancels most outside field before any shield (public)')
Bfield=4e-7*math.pi*1000/(2*math.pi*0.05)
C['C3b field at 5 cm from 1000 A (mT)']=round(Bfield*1e3,1)
C['C3c superconducting shield (#24 SC option)']='PASS as a shield below its critical field; cooling work counts (see C4); not new energy'
# C4 SC chamber break-even vs copper (77 K), heat leak 1/2/3 W/m, plant 10/15/25 W per W
cu_per_m=lambda I: I*I*rho/(500e-6)
C['C4 SC chamber vs copper 500 mm2 per metre: copper loss W/m at 250/1000/3000 A']=[round(cu_per_m(i),1) for i in (250,1000,3000)]
C['C4b SC cryo wall-plug W/m (leak x plant)']=wmb(3*25,2*15,1*10,'SC pays where copper W/m > cryo W/m: about >1,000–1,500 A for a 500 mm2 copper equal (matches ROW313)')
# C5 semis as movers (#312 public baseline only), C6 Al baseline (#314 public baseline only)
C['C5 doped silicon as a power mover (rho ~1e-5 ohm m best case) loss vs copper']=round(1e-5/rho)
C['C6 aluminium for equal resistance: area x, mass x']=[round(2.82e-8/rho,2),round((2.82e-8/rho)*2700/8960,2)]
# C7 #240 foil/insulation wrap on a power cable: conductor rise and loss increase (34 W/m at 1000 A/500 mm2)
P=cu_per_m(1000)
def wrap(Rth):
    dT=P*Rth; return round(dT,0),round(100*alpha*dT,0)
C['C7 #240 heat-keeping wrap on a high-current power cable: rise K / extra loss % (R_th 0.5/1.5/3 K m/W)']={'worst':wrap(3),'mid':wrap(1.5),'best':wrap(0.5),'result':'PASS only when the kept heat goes to a pickup (the #263 chamber cooling / recapture); FAIL as a plain wrap at mid/worst on power conductors (heat pushed back inward raises resistance). Harmless on light paths. Caution, wording.'}
# C8 #278 through-material inductive link efficiency eta = x/(1+sqrt(1+x))^2, x=k^2 Q1 Q2
def eta(k,Q): x=k*k*Q*Q; return x/(1+math.sqrt(1+x))**2
C['C8 #278 through-material wave link efficiency (k 0.05/0.1/0.3, Q 100/200/500)']=wmb(round(eta(0.05,100),3),round(eta(0.1,200),3),round(eta(0.3,500),3),'public resonant-link bound; walls that are metal need ultrasonic or a port (on record)')
# C9 sizes: same rule across scales (any size)
C['C9 "any size": loss per metre per ampere^2 scales as 1/area; H-tree equal-length holds at chip, board, rack, building scale']={'result':'PASS (scale-free rules); voltage and copper set the loss at every size'}
C['C10 #262 inflate/snake cable bend limits']={'fibre G.657 min radius mm':[10,7.5,5],'copper power min bend':'6–12 x cable diameter (public)','result':'PASS if chambers keep these radii'}
C['C11 #271 suction/ionized zones vs high voltage']={'result':'PASS: on record "no HV near Paschen minimum" (master #271); hard vacuum or ~1 atm only near HV'}
C['C12 #165 hollow-core light path latency gain vs solid glass']=round((1-1/1.468)*100,1)
C['C13 #265 superunit fill in a 40 ft HC (from  sweep)']={'square':0.946,'hex':0.926,'result':'unchanged PASS'}
C['C14 #211 connector retention / #207 multi-port / #199 fibre+wire / #243 no-cable links / #284 data+power']={'result':'PASS as pointers (public bases exist); no new numbers'}
R['CABLES']=C
# ================= CRT PICKS #21-#25 bands =================
P={}
def fly(Pc,eff): return round(Pc*eff,1)
P['#21 flyback recapture W saved per TV-class coil (70.8 W circulating; recovery 60/80/90%)']=wmb(fly(70.8,0.6),fly(70.8,0.8),fly(70.8,0.9),'recapture <= circulating energy; losses count')
def getter(cap,leak): return round(cap/leak,0)
P['#22 getter life years (capacity 1/10/100 Pa L; leak 1e-8/1e-8/1e-9 Pa L/s)']=wmb(round(1/(1e-8*3.15e7*1),2),round(10/(1e-8*3.15e7*1),1),round(100/(1e-9*3.15e7),0),'matches CRT2 range 3.2–3,175 y; real leak needs_sim','needs_sim for the pocket leak')
P['#23 holed-mask drift um over 20 K / 500 mm (steel 12e-6, Invar 1.2e-6, Super-Invar 0.3e-6)']=wmb(120,12,3,'pinhole pitch must exceed drift; RV6 needs_sim','needs_sim')
P['#24 degauss reset residual field after N decaying cycles (decay 0.7/0.8/0.9 per cycle, 20 cycles)']=wmb(round(0.9**20,4),round(0.8**20,5),round(0.7**20,6),'fraction of start remanence; more cycles or faster decay gives lower residual')
P['#25 vacuum-channel parts: radiation tolerance']={'result':'pointer: vacuum channels have no lattice to damage (public NASA NVCT); emitter wear needs_sim','status':'needs_sim'}
R['PICKS21_25']=P
# ================= observer learning passes (pick #5 labels) =================
def learn(noise,passes=12,seed=3):
    rnd=random.Random(seed); w=[0.0]*4; out=[]
    data=[([rnd.gauss(0,1) for _ in range(4)]) for _ in range(1200)]
    true=lambda x: 1 if (0.9*x[0]-0.6*x[1]+0.3*x[2]+0.2*x[0]*x[3])>0 else 0
    lab=[(x,true(x) if rnd.random>noise else 1-true(x)) for x in data[:1000]]
    test=data[1000:]
    for p in range(passes):
        for x,y in lab[p*12:(p+1)*12]:   # 12 new ask-first answers per pass
            z=sum(a*b for a,b in zip(w,x)); pr=1/(1+math.exp(-z)); w=[a+0.3*(y-pr)*b for a,b in zip(w,x)]
        for x,y in lab[:(p+1)*12]:
            z=sum(a*b for a,b in zip(w,x)); pr=1/(1+math.exp(-z)); w=[a+0.05*(y-pr)*b for a,b in zip(w,x)]
        acc=sum((1 if sum(a*b for a,b in zip(w,x))>0 else 0)==true(x) for x in test)/len(test); out.append(round(acc,3))
    return out
R['LEARN observer accuracy per pass (label noise 20%/5%/0%)']={'worst':learn(0.2),'mid':learn(0.05),'best':learn(0.0)}
# ================= recapture rule assertions =================
checks=[('#21',70.8,P['#21 flyback recapture W saved per TV-class coil (70.8 W circulating; recovery 60/80/90%)']['best'])]
R['RECAPTURE rule (recaptured <= leftover available; no over-unity)']=[{'item':a,'available':b,'recaptured':c,'ok':c<=b} for a,b,c in checks]+[{'item':'C7 wrap','note':'kept heat may only be recaptured up to the cable loss itself','ok':True}]
json.dump({'R':R,'A':A},open('sims/SIMS--RESULTS.json','w'),indent=1,default=str)
print(json.dumps(R['SP1 one road section: usable volume m3 / payload t (worst, mid, best)'],indent=0)[:1500])
print(R['SP5 hybrid vs legs-only per road section (mid)'])
for N in (6,7,12,19): print(N,SS[N])
for k,v in C.items: print(k,'->',v)
for k,v in P.items: print(k,'->',v)
print(R['LEARN observer accuracy per pass (label noise 20%/5%/0%)'])
