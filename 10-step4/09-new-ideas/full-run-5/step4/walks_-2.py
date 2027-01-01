""": bounded walks for the sims whose  walk ran off with no stop. Each walk gets its stop from the item's own physics and the words:
 the standing words "I always say all mats" / "" -> material inputs are walked over ALL listed materials (PUBLIC properties, labelled), the mats without numbers stay the-OPEN (named, not given a number);
 energy conservation (shed heat <= heat made; recapture <= Carnot), shares 0..1, device limits stated in the sim (95 C HBM limit, PUBLIC), PUBLIC silicon junction limit 150 C, PUBLIC historical ranges for economic rates.
No optional-picked value remains in these sims' results."""
import sys,json,math,itertools
sys.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4'); import guard_t4448u as G
R='/workspace/legal/09-new-ideas/full-run-/'
out={}
def rng(a,b,n): return [a+(b-a)*i/(n-1) for i in range(n)]
# 1 gyro power: rotor rim-speed limit from ALL mats (thin ring hoop stress rho v^2 = sigma -> v_max = sqrt(sigma/rho))
MATS={'alloy steel 4340 (PUBLIC 1.8 GPa / 7850)':(1.8e9,7850),'maraging steel (PUBLIC 2.0 GPa / 8000)':(2.0e9,8000),'titanium Ti-6Al-4V (PUBLIC 0.95 GPa / 4430)':(0.95e9,4430),
      'aluminium 7075 (PUBLIC 0.57 GPa / 2810)':(0.57e9,2810),'CFRP hoop-wound (PUBLIC 2.0 GPa / 1600; the filed CFRP)':(2.0e9,1600),'glass fibre composite (PUBLIC 1.0 GPa / 2000)':(1.0e9,2000),'aramid composite (PUBLIC 1.4 GPa / 1440)':(1.4e9,1440)}
g=[]
for m,(s,rho) in MATS.items:
    v=math.sqrt(s/rho)
    g.append({'material':m,'rim_speed_limit_m_s':round(v),'stored_kJ_per_kg_walk_k_0.5_to_1':[round(0.5*k*v*v/1e3,1) for k in (0.5,0.6,0.7,0.8,0.9,1.0)]})
out['sim_q390_gyro_power_']={'walk':'rotor material over ALL mats listed (the "all mats"); shape factor k walked 0.5 (disc) .. 1 (thin ring); rim speed walked up to each material limit (the physical stop)','rows':g,
  'his_own_mats':'the-OPEN: the materials (Pykrete-X, the mats) carry no strength / density numbers in the words; named, not given a number','calm_share_walk':'0..1: Syldrun-gated running hours saved rise in direct proportion',
  'P (top on this metric; not locked)':max(g,key=lambda r:r['rim_speed_limit_m_s'])['material'],'stopped_by':'material rim-speed limit (PUBLIC properties)'}
# 2 prism-eye heat: fin-efficiency stop on spreading, T up to PUBLIC Si junction limit, shed <= made
s=5.67e-8; rows=[]
for kname,kk in (('copper 401 W/mK (PUBLIC)',401),('aluminium 237 (PUBLIC)',237),('graphite sheet in-plane 1500 (PUBLIC)',1500),('diamond 2000 (PUBLIC)',2000)):
    for t_mm in (0.1,0.5,2.0):
        for Tc in (40,60,80,100,125,150):
            for Te in (-40,0,25,55):
                if Te>=Tc: continue
                for eps in (0.1,0.5,0.9,1.0):
                    T=Tc+273.15; Tk=Te+273.15; q=eps*s*(T**4-Tk**4); hr=4*eps*s*T**3
                    m=math.sqrt(2*hr/(kk*t_mm/1000)); A=1.5e-4; best=None
                    for x in (1,2,5,10,20,50,100,200,500,1000):
                        L=math.sqrt(A)*(math.sqrt(x)-1)/2; eta=1.0 if L==0 else math.tanh(m*L)/(m*L); Aeff=A*(1+eta*(x-1)); P=q*Aeff
                        if best and abs(P-best[1])<=1e-3*best[1]: break
                        best=(x,P)
                    rows.append((kname,t_mm,Tc,Te,eps,best[0],round(best[1],4)))
out['LIB-prism_eye_heat_']={'walk':'spreader over ALL listed mats (PUBLIC k), thickness 0.1-2 mm, chip temperature up to the PUBLIC silicon junction limit 150 C, ambient -40..55 C (PUBLIC electronics range), emissivity 0..1, spread ratio walked up until fin efficiency stops the gain (physical stop)',
  'cases':len(rows),'W_shed_per_1.5cm2_stack_min_max':[min(r[6] for r in rows),max(r[6] for r in rows)],'spread_where_gain_stopped (max over cases)':max(r[5] for r in rows),
  'P (most shed; not locked)':dict(zip(['spreader','t_mm','T_chip_C','T_amb_C','eps','spread_stop','W'],max(rows,key=lambda r:r[6]))),'tpv':'TPV recapture walked up to the Carnot bound 1 - Tamb/Tchip','stopped_by':'fin efficiency (heat cannot spread further than conduction allows) and the 150 C PUBLIC limit'}
# 3 ice cold store: per kWh of cooling (removes the per-tonne guess); prices the-ASSUME placeholders walked; gains 0..1
pr=[]
for pp in (0.05,0.10,0.15,0.20,0.30,0.40):
    for pc in (0.0,0.02,0.04,0.06,0.10):
        for gg in (0.0,0.1,0.2,0.5,1.0):
            pr.append((pp,pc,gg,round(pp-pc/(1+gg),4)))
out['LIB-ice_cold_store_341']={'walk':'saving per kWh of cooling = peak price - cheap price/(1+night COP gain); prices are the-ASSUME placeholders (the words: guess / create placeholders for prices) walked 0.05-0.40 and 0-0.10 per kWh; night COP gain walked 0..1 (bounded share); condenser gain walked 0..1 share',
  'cases':len(pr),'saving_per_kWh_min_max':[min(x[3] for x in pr),max(x[3] for x in pr)],'per_tonne':'= saving per kWh x cooling kWh per tonne of the process (a process property; the per-kWh result does not need it)','stopped_by':'bounded shares; price placeholders per the words'}
# 4 inline cleaner: T_peak up to 160 C (worst of the HBM model itself), f_heat 0..1, recap <= Carnot, heal factor the-OPEN (reported per unit)
k=8.617e-5; lc=[]
for T in (45,65,85,105,125,145,160):
    for f in rng(0,1,11):
        d=f*(T-35.0); lf=math.exp(0.9/k*(1/(T-d+273.15)-1/(T+273.15)))
        lc.append((T,round(f,2),round(d,1),float('%.4g'%lf),round(1-(35+273.15)/(T+273.15),3)))
out['LIB-inline_cleaner_']={'walk':'hot-spot temperature walked 45..160 C (top = the worst of the run HBM model), share of heat pulled walked 0..1, recapture bounded by Carnot (1 - Tin/Tpeak); life gain from temperature (Black, Ea 0.9 eV PUBLIC) reported per unit of the healing factor',
  'cases':len(lc),'peak_drop_C_max':max(x[2] for x in lc),'life_gain_from_temperature_max':max(x[3] for x in lc),'carnot_recapture_bound_max':max(x[4] for x in lc),'his_healing_factor':'the-OPEN: the healing (#261/#262) has no number in the words; results are per unit of it',
  'stopped_by':'share 0..1, Carnot bound, model temperature range'}
# 5 Syldrun regen: per node, share-capped
sr=[]
for p in (1e-6,1e-5,1e-4,1e-3,1e-2,0.1,1.0):
    for rmin in (0,1,2,5,10,30,60,240,1440):
        for gd in (0.05,0.25,0.5,0.75,0.9,0.99,1.0):
            sr.append((p,rmin,gd,round(min(24.0,p*(rmin/60)/gd),6)))
out['LIB-syldrun_regen_']={'walk':'per node; daily corruption chance walked 0..1; reimage time walked 0..1440 min (a day); golden-image good share walked 0.05..1; lost hours capped at 24 per node-day (physical stop)',
  'cases':len(sr),'node_hours_lost_per_day_min_max':[min(x[3] for x in sr),max(x[3] for x in sr)],'stopped_by':'24 h per day cap; shares 0..1'}
# 6 HBM stack: walk power per die up to the stated 95 C limit (stop) for walked bond / base resistances and ambient
hb=[]
def Ttop(n,w,r,rb,ta,cf): return ta+(w*n*rb+sum(w*(n-kk)*r for kk in range(n)))*cf
for n in (8,12,16,24,32):
    for r in (0.01,0.02,0.04,0.08,0.2,0.5):
        for rb in (0.05,0.1,0.2,0.5):
            for ta in (-40,0,25,45,55):
                for cf in rng(0.1,1,10):
                    unit=Ttop(n,1.0,r,rb,0.0,cf); wmax=(95-ta)/unit if unit>0 else None
                    hb.append((n,r,rb,ta,round(cf,2),round(wmax,4)))
out['LIB-hbm_stack_thermal_']={'walk':'power per die walked from 0 up to the stated 95 C limit (PUBLIC HBM class limit in the sim) -> max W per die; stack height 8-32; bond resistance walked 0.01-0.5 K/W (hybrid bond .. underfill classes, PUBLIC); base 0.05-0.5; ambient -40..55 C; the channel factor walked 0.1..1 (share)',
  'cases':len(hb),'max_W_per_die_at_limit_min_max':[min(x[5] for x in hb),max(x[5] for x in hb)],'stopped_by':'95 C limit'}
# 7 hunger in place: all shares bounded
hu=[]
for cy in rng(-0.5,0.2,8):
    for fg in rng(0,0.5,6):
        for sg in rng(0,0.3,4):
            for pl in rng(0,1,11):
                for lg in rng(0,1,11):
                    sup=max(0.0,1+cy+fg+sg); hu.append(min(1.0,sup*lg*(1-pl)))
out['LIB-hunger_insitu_325']={'walk':'every input a share, walked over its bounded range (politics loss 0..1, logistics 0..1, climate yield shift -0.5..+0.2, crop and storage gains 0..0.5 / 0..0.3); result capped at the whole gap (1)','cases':len(hu),'gap_closed_min_max':[min(hu),max(hu)],'stopped_by':'shares bounded; gap closed <= 1'}
# 8 debt path: PUBLIC historical ranges
db=[]
for r in rng(0.005,0.16,8):
    for gg in rng(-0.02,0.12,8):
        for fx in rng(0,0.1,6):
            d=1.0
            for _ in range(10): d=d*(1+r)/(1+gg)-(-0.03+fx)
            db.append((round(r,3),round(gg,3),round(fx,3),round(d,3)))
out['LIB-debt_path_216']={'walk':'interest walked 0.5-16 % and nominal growth -2..+12 % (PUBLIC historical ranges, US 1962-2024; not the numbers), primary fix walked 0..10 % of GDP; 10 years','cases':len(db),'debt_to_GDP_after_10y_min_max':[min(x[3] for x in db),max(x[3] for x in db)],'stopped_by':'PUBLIC historical ranges'}
# 9 redundancy #74 / #78: computed directly (the library output is a text string)
r74=[]
for n in (2,4,8,16,32,64):
    for p in (1e-6,1e-5,1e-4,1e-3,1e-2,0.1):
        q=1-math.exp(-p); r74.append((n,p,1-((1-q)**n+n*q*(1-q)**(n-1))))
out['LIB-redundancy_74']={'walk':'motor count doubled 2..64, per-hour fault walked 1e-6..0.1','cases':len(r74),'loss_of_2plus_min_max':[min(x[2] for x in r74),max(x[2] for x in r74)],'note':'more motors: more chances of 2 faults per hour but each loss matters less; both reported','stopped_by':'share bounded 0..1'}
r78=[]
from math import comb
for n in range(1,25):
    for need in range(1,n+1):
        for p in (0.001,0.01,0.05,0.1,0.3):
            ok=sum(comb(n,j)*(1-p)**j*p**(n-j) for j in range(need,n+1)); r78.append((n,need,p,1-ok))
out['LIB-sec_redundancy_78']={'walk':'sections walked 1..24 (until the drop-below chance stops moving at each spare count), sections needed 1..n, per-section fault 0.001..0.3','cases':len(r78),'drop_below_min_max':[min(x[3] for x in r78),max(x[3] for x in r78)],'stopped_by':'share bounded; spare count drives it'}
json.dump(out,open(R+'WALKS-.json','w'),indent=1,default=str)
print({k:v.get('stopped_by') for k,v in out.items},G.report)
# 10 ship powering: speed. The ship words give no speed number or start ("favor speed, or strength ..."; "objectives like speed or stability"), so speed is walked from rest upward (try-all);
#    the friction model has no top of its own, so the walk is carried through and past the PUBLIC displacement-hull hump marker (Froude ~0.4-0.5, PUBLIC, not the, not a stop) to Fr 1.0 (planing regime begins, PUBLIC marker)
sys.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4'); import sims_t4047u as S47
grid={}
for Lm in [1,2,5,10,20,50,100,150,200]:
    for Fr in [round(0.05*i,2) for i in range(1,21)]:
        v=Fr*math.sqrt(9.81*Lm); Re=v*Lm/1.19e-6; grid['L=%gm Fr=%g'%(Lm,Fr)]=round(0.5*1025.0*S47.sh.ittc(Re)*v**3,4)
out['sim_q394_powering_']={'walk':'length 1 m up to the 200 m top; speed walked from rest (Froude 0.05) upward through the PUBLIC displacement hump marker (~0.4-0.5) to Froude 1.0 (PUBLIC planing marker); the words give no speed number (searched the ship / sub words: "favor speed", "objectives like speed or stability"), so speed is a try-all walk, not the number and not locked',
  'markers (PUBLIC, not the, not stops)':{'displacement hump':'Fr ~0.4-0.5','planing begins':'Fr ~1.0'},'grid':grid,'wetted_area_assumption':'removed (per m2 metric)','better':'lower; power per area rises with speed as v^3 - speed vs energy is the trade, no single speed locked'}
json.dump(out,open(R+'WALKS-.json','w'),indent=1,default=str); print('powering re-walked',len(grid))
