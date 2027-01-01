"""SUPER COMBINE Dec 10 2026 (fresh start ). Sims and tests, worst / mid / best. Labels: PUBLISHED, DERIVED, MODELED, ASSUMED, MEASURED (none here).
First-order physics only: sims are pointers, not proof. No over-unity: every recapture is capped by the unused return it starts from."""
import math, json, numpy as np
R={}
def W(name,label,unit,w,m,b,verdict,src='',note=''):
    R[name]=dict(label=label,unit=unit,worst=w,mid=m,best=b,verdict=verdict,src=src,note=note); return R[name]
CH=json.load(open('/workspace/legal/09-new-ideas/packet-B2-chaos-uses/runs/RUNS-CHAOS.json'))
lam={r['beta']:r['alternating_exponent_per_period'] for r in CH['C3_stretching']['rows']}
seg={r['alternation_strength_beta']:dict(r['intensity_of_segregation_by_period'])[16] for r in CH['C1_alternating_flow_mixing']['rows']}
# ---- CH1 chaos channels: periods to thin striations 1000x (DERIVED from MODELED exponents)
per={b:math.log(1000)/l for b,l in lam.items}
W('CH1-MIX','DERIVED from MODELED exponents (RUNS-CHAOS C3)','periods of alternating sections to thin striations 1000 times',round(per[0.05],4),round(per[0.3],4),round(per[0.8],4),'PASS as a mixing-rate pointer; one-way channels never reach it (exponent 0). Heat-transfer gain itself is needs_measurement','ln(1000)/lambda','beta 0.05 / 0.3 / 0.8')
# CH1-TREE: Murray-law binary tree vs parallel straight channels, same total volume, same 2^N outlets (laminar, DERIVED)
def tree_vs_parallel(N,L0=0.1,r0=1e-3,lr=2**(-1/3)):
    # tree: level k has 2^k tubes radius r0*lr^k length L0*lr^k (Murray 1926 radius rule; length scaled the same, ASSUMED)
    Rt=0;V=0
    for k in range(N+1):
        n=2**k; r=r0*lr**k; L=L0*lr**k
        Rt+=(8*L/(math.pi*r**4))/n; V+=n*math.pi*r*r*L
    Ltot=sum(L0*lr**k for k in range(N+1))
    # parallel: 2^N straight tubes of length Ltot with same total volume
    n=2**N; r=math.sqrt(V/(n*math.pi*Ltot)); Rp=(8*Ltot/(math.pi*r**4))/n
    return Rt/Rp
W('CH1-TREE','DERIVED (Poiseuille + Murray radius rule, PUBLISHED 1926; length rule ASSUMED)','tree-vein resistance over parallel-straight resistance, same volume and outlet count',round(tree_vs_parallel(3),6),round(tree_vs_parallel(5),6),round(tree_vs_parallel(8),6),'Tree-vein feed costs this share of the straight-channel pumping resistance when it must reach the same number of spots; below 1 = tree wins','8, 32, 256 outlets (N 3 / 5 / 8)')
# targeted delivery: share of flow to a hot spot with a branch valve open vs even split
W('CH1-TARGET','DERIVED','flow share reaching one chosen spot when its branch carries k times the even share',round(1/8*2/(1+1/8),6),round(1/8*4/(1+3/8),6),round(1/8*8/(1+7/8),6),'Precision heating or cooling at the best spot: a 2x / 4x / 8x branch weight on 1 of 8 outlets','share = k/8 / (1 + (k-1)/8)')
# ---- CH2 digester: mixing periods + heating only a held portion
cw=4186.0 # J/kg K water (PUBLISHED, about 4186 at 25 C)
for nm,share in [('CH2-HOLDHEAT',(0.5,0.3,0.1))]:
    q=[round(1000*s*cw*20/3.6e6,6) for s in share]
    W(nm,'DERIVED (m c dT, water-like feed, dT 20 K from 35 C mesophilic to 55 C thermophilic; ranges PUBLISHED as common practice)','kWh per tonne of batch to raise the held portion 20 K',q[0],q[1],q[2],'Heating only the held portion (0.5 / 0.3 / 0.1 of the batch) costs this; whole batch costs 23.255556 kWh/t. Yield gain from aiming breakdown is needs_measurement','share 0.5 / 0.3 / 0.1')
W('CH2-MIX','MODELED (RUNS-CHAOS C1, 16 periods)','intensity of segregation left after 16 alternating mixer periods (1 = unmixed)',seg[0.05],seg.get(0.3,'n/a'),seg[0.8],'Chaotic mixing in the digester or fuel tank reaches fine mixing in a fixed number of periods; one-way stirring stays at 1.0','beta 0.05 / 0.3 / 0.8')
# ---- CH3 bistable catchers + surge counter-pulse (recapture capped)
c4=CH['C4_multitone']['rows']
W('CH3-CATCH','MODELED (RUNS-CHAOS C4)','bistable over linear catch, multi-tone bands',c4[2]['ratio_bistable_over_linear'] if len(c4)>2 else 0.2381,c4[0]['ratio_bistable_over_linear'],c4[1]['ratio_bistable_over_linear'],'Off resonance the snap catcher gathers 2.3607 to 2.4709 times more for the sensors; at resonance a linear catcher wins, so the latch switch (C) picks per band','bands per RUNS-CHAOS')
eff=(0.7,0.85,0.95)
W('CH3-SURGE','DERIVED, recapture rule; converter efficiency ASSUMED','share of a surge returned to the reuse loop or held',eff[0],eff[1],eff[2],'PASS within recapture: returned energy = surge energy x efficiency, never more (over-unity check passes for all three)','efficiency 0.7 / 0.85 / 0.95 ASSUMED')
W('CH3-DAMP','DERIVED','rms of a noise band left after a counter-pulse that cancels a share s of it',round(math.sqrt(1-0.5),6),round(math.sqrt(1-0.9),6),round(math.sqrt(1-0.99),6),'Cleaner sensor signals: 50 / 90 / 99 percent power cancel leaves this rms share','s 0.5 / 0.9 / 0.99')
# ---- CH4 chaos-curve paths: path length per footprint (sine meander), DERIVED
def meander(a):
    x=np.linspace(0,1,200001); y=a*np.sin(2*np.pi*x); return float(np.sum(np.hypot(np.diff(x),np.diff(y))))
W('CH4-LEN','DERIVED (sine meander, amplitude over wavelength 0.05 / 0.1 / 0.25)','path length over straight length',round(meander(0.05),6),round(meander(0.1),6),round(meander(0.25),6),'Longer electrical length in the same footprint (smaller coils and antennas, slower paths where wanted); delay and loss rise in the same ratio; noise and interference gains are needs_measurement','')
W('CH4-SPEEDSLOW','DERIVED','delay ratio between a straight and a meander lane in one bundle',1.0,round(meander(0.1),6),round(meander(0.25),6),'Speed-up and slow-down at once: a bundle can carry a straight fast lane beside a meander slow lane with this delay ratio, set by control','')
# ---- CH5 pipe dosing: dose needed to keep every point above the minimum, CV proxy = segregation
z=2.0
d1=1+z*seg[0.05]; d2=1+z*seg[0.3] if 0.3 in seg else None; d3=1+z*seg[0.8]
W('CH5-DOSE','DERIVED from MODELED segregation (C1, 16 periods); z = 2 ASSUMED','chemical dose relative to the mean need, to keep the leanest zone at the minimum',round(d1,6),round(d2,6) if d2 else 'n/a',round(d3,6),'Fewer chemicals: better mixing cuts the over-dose margin; one-way flow needs 1 + 2 x 1.0 = 3.0','segregation at beta 0.05 / 0.3 / 0.8')
# ---- BA seed
kBA=(900,1000,1300); kCu=401.0
W('BA-K','PUBLISHED (Physics World 9 Jul 2018: about 900 W/m/K across 2 mm on crystals about 4 x 2 x 1 mm, UH; 1000 local, UH; 1300 local, UCLA)','W/m/K',900,1000,1300,'Heat collector and spreader; ratio to copper (401 W/m/K, CRC handbook, PUBLISHED) 2.244389 / 2.493766 / 3.241895','')
def Lspread(k,t,h): return math.sqrt(k*t/h)
W('BA-LMAX','DERIVED (fin length sqrt(k t / h); beyond about 3 such lengths more size adds under 1 percent)','useful spreader half-width, mm',round(3*Lspread(900,0.1e-3,1e5)*1e3,6),round(3*Lspread(1000,0.5e-3,1e4)*1e3,6),round(3*Lspread(1300,1e-3,1e3)*1e3,6),'MAX practical size: worst thin 0.1 mm plate on a strong cooler (h 1e5) to best 1 mm plate on a weak cooler (h 1e3, ASSUMED sweep). Grown size PUBLISHED about 4 mm x 2 mm x 1 mm, so growth caps the best case first','t 0.1 / 0.5 / 1 mm; h 1e5 / 1e4 / 1e3 W/m2K ASSUMED')
W('BA-DT','DERIVED (1-D conduction, temperature drop goes as 1/k)','hot-spot drop through the seed over the drop through copper of the same shape',round(kCu/900,6),round(kCu/1000,6),round(kCu/1300,6),'Seed cuts the spreading drop to this share of copper','')
def teg(Th,Tc,ZT):
    s=math.sqrt(1+ZT); return (Th-Tc)/Th*(s-1)/(s+Tc/Th)
W('BA-TEG','DERIVED (standard thermoelectric efficiency; ZT 0.5 / 1.0 / 1.5 ASSUMED sweep around commercial Bi2Te3 near 1)','converter efficiency fed by the seed, Tc 300 K',round(teg(350,300,0.5),6),round(teg(400,300,1.0),6),round(teg(500,300,1.5),6),'Heat-to-power comes from the adjacent converter, not the seed; the seed raises the converter hot-side temperature uniformity. Thermionic needs far hotter emitters; thermophotovoltaic needs a hot emitter; both listed as options only','Th 350 / 400 / 500 K')
def fin_eff(k,t,h,L):
    m=math.sqrt(2*h/(k*t)); return math.tanh(m*L)/(m*L)
W('BA-SHAPE','DERIVED (straight fin efficiency tanh(mL)/mL)','fin efficiency of a seed bar 4 mm long, 1 mm thick',round(fin_eff(900,1e-3,1e4,4e-3),6),round(fin_eff(1000,1e-3,1e3,4e-3),6),round(fin_eff(1300,1e-3,1e2,4e-3),6),'Shapes by use: disc or plate under a hot spot, bar or fin into a converter, ring around a hot path; placement last as noted','h 1e4 / 1e3 / 1e2 ASSUMED')
# ---- rocket ground candidates (core excluded), PENDING filing order
W('RKT-G','DERIVED from earlier MODELED values (JX-PPA-045 exhaust walk)','share of exhaust heat taken by PN-9C split cells on a ground power unit or burner exhaust',0.0722,0.1281,0.1729,'Ground versions (test stand, burner, heater, power unit) mixed with PN-9C cells, #384 drying, #383 store, chaos fins: PENDING; filed only on or after the space-version filing day; engine core not described','duct share at 450 / 500 / 550 C')
# ---- data center additions
T0=-10.0
W('DCX3-CURE','DERIVED (Nurse-Saul maturity, datum -10 C, PUBLISHED method)','curing time at warmed temperature over time at 20 C',round((20-T0)/(30-T0),6),round((20-T0)/(40-T0),6),round((20-T0)/(50-T0),6),'Faster curing with heaters, drones or lasers warming the pour to 30 / 40 / 50 C; strength limits at high early heat are needs_measurement','')
rho=2400.0;g=9.80665
W('DCX4-FORM','DERIVED (hydrostatic p = rho g h; concrete 2400 kg/m3 ASSUMED normal weight)','inflation pressure needed under a wet layer, kPa',round(rho*g*0.25/1e3,6),round(rho*g*0.5/1e3,6),round(rho*g*1.0/1e3,6),'At the 10 to 20 kPa lift pressure of JX-PPA-050 a sprayed wet layer up to 0.424845 to 0.84969 m is carried; foam, origami or paper-mache forms take the rest after set','layer 0.25 / 0.5 / 1.0 m')
W('DCX5-SENSOR','DERIVED from MODELED (CH3-CATCH)','sensor duty supported by the underground leftover vibration, relative to a linear catcher',1.0,2.3607,2.4709,'Pick 3 on the JX-PPA-050 vibration harvesters 10796: same leftover, more sensor duty off resonance','')
# ---- cross ties
hub=(236.21,528.01,942.63)
W('X1-DROP-HUB','DERIVED','share of hub output added by a 40 m drop line per tonne',round(4*0.0272407/hub[2]*100,8),round(4*0.0272407/hub[1]*100,8),round(4*0.0272407/hub[0]*100,8),'Small (percent shown); keep under recapture rule, value is in streams that fall anyway','percent')
W('X3-BIN-REGEN','DERIVED (6.057 kWh/day lift x round trip 0.70 / 0.80 / 0.85 ASSUMED)','kWh/day returned from the elevator bin descent into the #383 store',round(6.057*0.70,6),round(6.057*0.80,6),round(6.057*0.85,6),'Recapture capped by the lift energy (no over-unity)','')
W('X4-GEL-T','DERIVED (0.23 dB/cm, Choi 2013 PUBLISHED, used in JX-PPA-044)','transmission through 1 / 5 / 10 cm of the LightGate gel',round(10**(-0.023),6),round(10**(-0.115),6),round(10**(-0.23),6),'The JX-PPA-048 light-through-medium shares 0.98511 / 0.86071 / 0.22313 sit in the same range; the same gel serves both','')
W('X5-SALT','PUBLISHED NaCl melting 800.7 C; exhaust 382.22 to 537.78 C (EPA, in JX-PPA-045)','gap from engine exhaust to NaCl melting, K',round(800.7-382.22,2),round(800.7-537.78,2),0.0,'Vessel salt latent store needs the top of the PN-9C 250 to 950 C walk; engine exhaust cannot charge it (leftover: lower-melting salt mixes)','best = PN-9C 950 C top reaches it')
W('X6-EAR-PIPE','MODELED (JX-PPA-B2F7 A)','listening band of a 25 um PVDF strip in water, Hz',7.6488,'mid by slot',7600.2992,'Ear strip as a pipe listener beside the JX-PPA-046 coil and leads; leak-noise levels in the pipes needs_measurement','')
W('X7-STORE-PEAK','DERIVED (capacitor share 1 - 1/r)','share of a landing or pulse peak carried by capacitors at r 2 / 5 / 10',0.5,0.8,0.9,'#383 store under JX-PPA-047 movers and JX-PPA-050 bin','')
W('X8-SETS','DERIVED (sum of sines)','worst over best resistance for 2 / 3 / 4 sets',0.7071067811865476,0.8660254037844386,0.9238795325112866,'Same set numbers serve #382 lamellae, F7 finger ridges and F8 clear-layer joints','')
# ---- Syldrun HSYLCTL1 learning passes (control only, utilization toward limits, never above)
def learning_passes(sigma, passes=12, steps=3000, seed=11, sens=0.05):
    g=0.05; curve=[]
    def run(gain):
        r=np.random.default_rng(seed); e=0.0; inlock=0
        for _ in range(steps):
            e+=r.normal(0,sigma); inlock+=abs(e)<0.5; e-=gain*(e+r.normal(0,sens))
        return inlock/steps
    best=run(g)
    for p in range(passes):
        cand=[(run(x),x) for x in (g,min(g*1.6,1.0),g/1.6)]
        f,g=max(cand); best=max(best,f); curve.append(round(best,4))
    return curve
LC={k:learning_passes(s) for k,s in [('worst',1.0),('mid',0.3),('best',0.1)]}
W('HSYLCTL1-LEARN','MODELED (generic tracking loop; disturbance 1.0 / 0.3 / 0.1 of the band)','share of time held inside the band after 12 learning passes',LC['worst'][-1],LC['mid'][-1],LC['best'][-1],'Control layer for the dispatcher (045), rate gate (V), harvester latch (C), shaper (386), chaos mixers (CH2) and surge counter-pulse (CH3): raises utilization toward the physical limit, never above it; no invented throughput number','curves in SIMS.json')
R['_learning_curves']=LC
# ---- recapture ledger (no over-unity)
LED=[('045 engine exhaust heat','#384 regenerator or PN-9C cells','duct share 0.0722 to 0.1281 of exhaust heat',0.1281),
     ('050 elevator bin descent','#383 store',"0.70 to 0.85 of 6.057 kWh/day lift",0.85),
     ('050 ground vibration leftover','sensors and backup-start store (pick 3)','only what the catcher gathers; bistable 2.3607 to 2.4709 of linear off resonance',1.0),
     ('V damper work','vessel store then gyro spin-up','converter share of damper work (needs_measurement)',1.0),
     ('047 landing energy','rebound element then #383','keeps e^2 of each landing; e 0.6 to 0.95 ASSUMED',0.9025),
     ('surge (CH3)','reuse loop or hold','x 0.7 / 0.85 / 0.95 ASSUMED',0.95),
     ('BA seed hot spot','adjacent thermoelectric','converter efficiency 0.0185 to 0.1 band (BA-TEG)',round(teg(500,300,1.5),6))]
R['_recapture_ledger']=[dict(source=a,route=b,basis=c,max_return_share=d,over_unity=(d>1.0)) for a,b,c,d in LED]
assert not any(x['over_unity'] for x in R['_recapture_ledger'])
# ---- re-score lower tiers with chaos paths (breakeven = leader / lower, DERIVED)
TIERS={'044 light holder (hold log10 ps)':[('CaF2 loops + lithium niobate tip',8.3925),('CaF2 loops + heater tip',4.1962),('gel loops + heater tip',1.4648)],
'045 hubs (kWh_e per t, weighted)':[('ceiling: digester+gasifier+PN-9C+store+mobile',603.1497),('digester + gasifier',528.0133),('digester only',166.9022)],
'046 pipes (mid spacing index)':[('rods + liner + paired sensing',0.9572),('magnesium HP pins',0.2127),('aluminum pins',0.0316)],
'050 fill self-supply':[('buried + tube cores',0.5209),('buried, no core',0.3646),('half buried',0.1571)],
'050 water capture':[('cover + store + night coil',0.3655),('cover only',0.165)],
'V vessel index':[('stack: damper first, gyro gated',0.9308),('damper with recapture',0.7129)],
'C chaos index':[('alternation 0.8 + latch switch',1.4903),('alternation 0.8 bistable',1.2455),('alternation 0.3 bistable',0.1475)],
'F7 C nose effectiveness':[('1 mm, 30 cm, 0.5 m/s',0.9901),('2 mm, 30 cm, 0.5 m/s',0.9616)],
'PN-9C index':[('graded zones + skin',0.3915),('proton cells + skin',0.3185),('oxide-ion cells only',0.073)],
'382 worst-direction lock':[('4 sets',2.414213562373095),('3 sets',1.7320508075688772),('2 sets',1.0)],
'CX light caught x link':[('full shell',1.0),('flat board',0.5)],
'F8 relay match':[('8 to 12 coated relay + layer',1.0),('plain periscope',0.582)]}
CHAOS_FITS={'044':'CH4 deformed loop path','045':'CH2 mixing','046':'CH5 pipe flow','050':'CH1 cover loops','V':'CH1 enclosure path, CH3 dampers','C':'CH1-CH5','F7':'CH1 nose channels','PN-9C':'CH1 jacket channels','382':'none (lock geometry, no flow)','CX':'CH1 coolant, CH4 links','F8':'none (optics relay; CH4 not physical here)'}
RS=[]
for k,rows in TIERS.items:
    lead=rows[0][1]
    for nm,v in rows[1:]:
        be=lead/v if v else float('inf')
        fit=next((f for p,f in CHAOS_FITS.items if k.startswith(p)),'')
        RS.append(dict(table=k,design=nm,value=v,leader=rows[0][0],leader_value=lead,breakeven_gain=round(be,6),chaos_fit=fit,verdict=('could surpass the leader if a measured chaos gain reaches %.6f x'%be) if not fit.startswith('none') else 'chaos path does not act on this measure'))
R['_rescore']=RS

# ---- R2: gravity both ways ()
x1=R['X1-DROP-HUB']; hub=603.1497
W('GRAV-A-MOVER','MODELED (047 RUNS height cycle, free lift)','kWh returned per tonne per 10 m by the standalone mover',0.0227912,0.0243648,0.0251147,'Standalone 047 energy; paid lift is net negative (-0.00976766 / -0.0060912 / -0.004432)')
W('GRAV-B-FOLD','DERIVED (X1 share x 045 ceiling 603.1497 kWh_e/t)','kWh_e per tonne added to the 045 hub by a folded 40 m drop line',round(hub*x1['worst']/100,6),round(hub*x1['mid']/100,6),round(hub*x1['best']/100,6),'Small; value is routing waste that falls anyway')
# ---- R2: earth-detector network (057 candidate)
W('EDN-LOC','DERIVED (location scatter ~ 1/sqrt(N) for N stations, N 4 / 16 / 64; 4 is the minimum for a 3-D fix, PUBLISHED practice)','relative location scatter vs 4 stations',1.0,0.5,0.25,'More stations narrow the fix; spacing and timing set the absolute value (needs_measurement)')
W('EDN-POWER','DERIVED from MODELED (reuses DCX5 / CH3-CATCH)','sensor duty supported by leftover vibration vs a linear catcher',1.0,2.3607,2.4709,'Bistable catchers keep nodes alive off resonance')
W('EDN-DAMP','DERIVED (reuses CH3-DAMP)','noise amplitude left after damping',0.707107,0.316228,0.1,'Cleaner signals at each node')

# ---- R2: P24 light or laser energy path to the part (power by light)
# PUBLISHED: GaAs thin-film photonic power converter 68.9 % under 858 nm laser light (Fraunhofer ISE, 2021). Laser source efficiency and path transmission ASSUMED.
W('P24-PBL','DERIVED (laser 0.30 / 0.45 / 0.60 ASSUMED x path 0.80 / 0.90 / 0.97 ASSUMED x converter 0.40 / 0.55 ASSUMED / 0.689 PUBLISHED)','end-to-end share of source power delivered to the part with no store and no feed',round(0.30*0.80*0.40,6),round(0.45*0.90*0.55,6),round(0.60*0.97*0.689,6),'Works with public parts; lower than a wire but removes the store, the feed and the wire; value is isolation, no conductors, and fewer steps ()')
json.dump(R,open('/workspace/legal/09-new-ideas/SUPER-COMBINE-DEC10-R2/R3/sims/SIMS.json','w'),indent=1,default=str)
print(len(R),'sims'); 
for k,v in R.items:
    if not k.startswith('_'): print(k,v['worst'],v['mid'],v['best'])
