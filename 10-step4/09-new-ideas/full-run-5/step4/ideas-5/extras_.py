""" extras: (1) item models for rows whose cited words gave 0 option phrases to the search, (2) the 'no better-direction' lines ranked on a model metric,
(3) walks for the creature sims' optional-chosen penalties / speeds."""
import sys,json,math,inspect,hashlib
sys.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4'); import guard_t4448u as G
sys.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4/ideas-'); import models_t4452u as M
sys.path.insert(0,'/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY'); import simlib as SL
R='/workspace/legal/09-new-ideas/full-run-/'
out={'items_with_no_option_phrase':{},'lines':{},'walks':{}}
# INV383 battery + capacitor hybrid: the words "?"
EB=(150,250); PB=(300,1000); EC=(5,10); PC=(5000,10000)   # Wh/kg, W/kg PUBLIC classes (Li-ion; supercapacitor)
rows=[]
for E in (100,1000,10000):            # Wh needed per event, walked
    for ratio in (0.1,1,10,100,1000):   # peak W per Wh, walked (slow .. very peaky)
        P=E*ratio
        for eb,pb,ec,pc in ((EB[0],PB[0],EC[0],PC[0]),(EB[1],PB[1],EC[1],PC[1])):
            mb=max(E/eb,P/pb); mc=max(E/ec,P/pc)
            mh=min(max(E*(1-f)/eb, 0)+0+max(E*f/ec,0)+max(0,(P-(E*(1-f)/eb)*pb)/pc) for f in [i/20 for i in range(21)])
            mh=min(mh,mb,mc)
            rows.append({'Wh':E,'W_per_Wh':ratio,'battery_only_kg':round(mb,3),'capacitor_only_kg':round(mc,3),'hybrid_kg':round(mh,3)})
win={'battery only':sum(1 for r in rows if r['battery_only_kg']<=min(r['capacitor_only_kg'],r['hybrid_kg'])+1e-9),'capacitor only':sum(1 for r in rows if r['capacitor_only_kg']<=min(r['battery_only_kg'],r['hybrid_kg'])+1e-9),
     'hybrid':sum(1 for r in rows if r['hybrid_kg']<r['battery_only_kg']-1e-9 and r['hybrid_kg']<r['capacitor_only_kg']-1e-9)}
out['items_with_no_option_phrase']['INV383']={'his_options':['battery (stores more)','capacitor (releases faster)','hybrid'],'model':'least store mass for an event of energy E (walked 100-10,000 Wh) and peak power P = E x ratio (ratio walked 0.1-1000 W/Wh); PUBLIC classes: Li-ion 150-250 Wh/kg, 0.3-1 kW/kg; supercapacitor 5-10 Wh/kg, 5-10 kW/kg; hybrid: battery carries the energy, capacitor the peak above the battery power, split walked 0..1',
  'cases':len(rows),'lightest_count':win,'rank':'hybrid lightest in %d of %d walked cases (the peaky middle); battery only where peaks are low; capacitor only where the event is very short; no single split locked'%(win['hybrid'],len(rows)),'status':'ranked on its item model'}
# INV384 liquid-salt desiccant drying + evaporative: wet-bulb model
def wb(T,RH):   # Stull 2011 wet-bulb (PUBLIC)
    return T*math.atan(0.151977*(RH+8.313659)**0.5)+math.atan(T+RH)-math.atan(RH-1.676331)+0.00391838*RH**1.5*math.atan(0.023101*RH)-4.686035
r4=[]
for T in (20,25,30,35,40,45):
    for RH in (10,30,50,70,90):
        for dry in (0,0.25,0.5,0.75):   # share of the humidity the desiccant removes, walked 0..0.75 (bounded share)
            r4.append({'T':T,'RH':RH,'desiccant_removes':dry,'evap_only_min_T':round(wb(T,RH),2),'desiccant_then_evap_min_T':round(wb(T,max(5,RH*(1-dry))),2)})
out['items_with_no_option_phrase']['INV384']={'his_options':['evaporative only (baseline of the principle)','liquid-salt desiccant drying then evaporative'],'model':'lowest reachable temperature = wet-bulb (Stull 2011, PUBLIC) at the air temperature and humidity walked; desiccant removes a share of the humidity walked 0..0.75; regenerating the desiccant costs heat (reported, not netted)',
  'cases':len(r4),'mean_extra_cooling_C':round(sum(x['evap_only_min_T']-x['desiccant_then_evap_min_T'] for x in r4)/len(r4),2),'rank':'desiccant then evaporative reaches a lower temperature in every walked case with removal > 0; gain is largest in humid air','status':'ranked on its item model'}
# INV325 hunger: the switch (politics as they are / removed)
hu_on=[];hu_off=[]
for cy in [(-0.5+0.1*i) for i in range(8)]:
    for pl in [i/10 for i in range(11)]:
        for lg in [i/10 for i in range(11)]:
            sup=max(0.0,1+cy+0.1+0.05); hu_on.append(min(1,sup*lg*(1-pl))); hu_off.append(min(1,sup*lg))
out['items_with_no_option_phrase']['INV325']={'his_options':['politics as they are (switch on)','politics and wants removed (switch off)'],'model':'LIB hunger in-place model, every share walked (WALKS-.json)','mean_gap_closed':{'politics as they are':round(sum(hu_on)/len(hu_on),3),'politics removed':round(sum(hu_off)/len(hu_off),3)},'rank':'politics removed closes at least as much of the gap in every walked case; the difference is the politics share','status':'ranked on its item model (the two-way switch)'}
for k,why in (('INV041','the row is a name (Syldrun); no design alternative'),('INV326','the words ask for one solver (no alternatives named); the solver model is walked over PUBLIC historical rates (WALKS-.json)'),
              ('INV372','the words state a difference (energy from space limited only by capacity) as a question; no alternatives named'),('INV373','the words state a difference (old + new combo, fewer parts, quick setup); no alternatives named')):
    out['items_with_no_option_phrase'][k]={'status':'no design alternatives in the words its row cites (read in full this pass)','fact':why}
# lines with no better-direction in the record: ranked on model metrics
res,unit,better,key=M.m_size(['small boats','ships','barges'])
out['lines']['|']={'model':'size','values':{o:res[o]['metric'] for o in res},'better':better,'metric':unit,'rank':sorted(res,key=lambda o:res[o]['metric'])}
def rocket(H,D):   # whole-vehicle slenderness and inside volume (exact geometry); CFRP wall walk is in WALL-WALK-
    return {'inside_volume_m3 (cylinder, higher)':round(math.pi*D*D/4*H,1),'slenderness H/D (lower = stiffer whole-vehicle bending, Euler ~ (D/H)^2)':round(H/D,2)}
for key_,Hs in (("|",(179,180,178,176)),("|",(124,121,127,123,125,120,122,126,128))):
    tab={str(H):{str(D):rocket(H,D) for D in (6,7,8,9,10,11,12,15,18,21)} for H in Hs}
    out['lines'][key_]={'model':'rocket_height','table (the heights x the diameters)':tab,'rank_by_inside_volume':[str(h) for h in sorted(Hs,reverse=True)],'rank_by_whole_vehicle_stiffness':[str(h) for h in sorted(Hs)],
                        'note':'two metrics, opposite directions: taller holds more, shorter is stiffer for the same diameter; both ranks reported, no height locked'}
# creature walks
src=inspect.getsource(SL.creature_hybrid_modules_t3126u).replace('def creature_hybrid_modules_:','def _cm(pen):').replace('base=creature_hybrids_[\'apps\']; pen=(0.03,0.015,0.008); out={}','base=creature_hybrids_[\'apps\']; out={}')
ns=dict(SL.__dict__); exec(src,ns)
cw={}
for p in (0.0,0.005,0.01,0.02,0.05,0.1,0.2,0.5,1.0):
    r=ns['_cm']((p,p,p)); cw[str(p)]=r['mid']
out['walks']['LIB-creature_hybrid_modules_']={'walk':'penalty per added module walked 0..1 (the whole score scale; bounded)','mean_gain_by_penalty':cw,'note':'modules stop being added once the penalty passes their lift; the walk shows where'}
ca=[]
for o in (0.0,0.1,0.2,0.3,0.5):
    ca.append({'overlap_share':o,'hours_x_coverage_rate (h x m2/s)':round(1/(3600*(1-o)),6)})
out['walks']['LIB-creature_apply_across_376']={'walk':'hull sweep time per unit of crawler coverage rate (speed x width), overlap walked 0..0.5; the crawler speed and width are a design property of the crab unit with no number in the words (the-OPEN), so the result is given per unit coverage rate','rows':ca}
json.dump(out,open(R+'IDEA-RANKS-EXTRA-.json','w'),indent=1,default=str)
print({k:len(v) for k,v in out.items},out['items_with_no_option_phrase']['INV383']['rank'],out['walks']['LIB-creature_hybrid_modules_']['mean_gain_by_penalty'],G.report)
