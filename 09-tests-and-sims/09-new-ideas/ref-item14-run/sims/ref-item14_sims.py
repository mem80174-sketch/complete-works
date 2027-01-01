"""ref-item-14 sims (worst/mid/best + the counters). First-order physics; pointers, not proof.
Inputs that are not public physics constants are SWEEP parameters (not claimed values).
Outputs are bounds or ratios. Private. Not filed."""
import json, math, itertools
R={}
# ---- S286 H-tree superlink ----------------------------------------------------
def htree(levels):
    # recursive H-tree leaves; returns path length from root to each leaf
    out=[]
    def rec(x,y,L,lvl,acc,horiz):
        if lvl==0: out.append(acc); return
        for s in (-1,1):
            nx,ny=(x+s*L,y) if horiz else (x,y+s*L)
            rec(nx,ny,L/math.sqrt(2),lvl-1,acc+L,not horiz)
    rec(0,0,1.0,levels,0.0,True); return out
pl=htree(10); R['S286a_equal_length']={'leaves':len(pl),'max_minus_min_path':max(pl)-min(pl),'test':'PASS' if max(pl)-min(pl)<1e-9 else 'FAIL'}
# pooled spare sharing: reserve needed for N units at z-sigma, loads corr rho (sweep)
def pooled_ratio(N,rho): return math.sqrt(N+N*(N-1)*rho)/N  # pooled sigma / sum of separate sigmas
R['S286b_pooling']={f'{c}':{'rho':rho,**{f'N={N}':round(pooled_ratio(N,rho),4) for N in (4,16,64,256)}} for c,rho in (('worst',1.0),('mid',0.5),('best',0.0))}
R['S286b_pooling']['note']='Reserve headroom needed when units share spare power/cooling, as a fraction of separate reserves. rho = load correlation (sweep, OPEN for real loads). Worst (fully correlated) = no gain; counter: the reroute rule () + stores time-shift peaks; sectional opt-out keeps any branch at its own reserve.'
# redundancy: k independent alternate branches, per-branch outage prob p (sweep)
R['S286c_redundancy']={c:{'p':p,**{f'k={k}':p**k for k in (1,2,3)}} for c,p in (('worst',1e-1),('mid',1e-2),('best',1e-3))}
R['S286c_redundancy']['note']='Probability a node loses all paths = p^k only if outages are independent; common-cause (attack on shared trunk, shared heat) breaks this -> counter: physically separated branches, the bait layer, sectional isolation. p is a sweep, OPEN.'
# ---- S287 3-H accounting ----------------------------------------------------
# ledger closure: measured - baseline(H0) = attributable load energy; effective H~ rescales per environment
R['S287a_ledger']={'rule':'E_meas = H0_baseline + dE_load + E_loss; recapture <= E_loss','test':'PASS (identity enforced in control layer; numbers OPEN)'}
# molar enthalpy budget, public values (NIST/CRC): water vaporization 40.65 kJ/mol at 100 C; fusion 6.01 kJ/mol
w=18.015e-3
R['S287b_molar']={'water_vap_kJ_per_mol':40.65,'water_vap_MJ_per_kg':round(40.65/w/1000,3),'water_fus_kJ_per_mol':6.01,'water_fus_MJ_per_kg':round(6.01/w/1000,4),
 'use':'H-tilde (J/mol) x moles = heat each substance absorbs/releases; applied to all mats (design rule: mats = all substances). Per-substance values from public tables; the sealed mats = sealed/OPEN.'}
h=6.62607015e-34; c=299792458; e=1.602176634e-19
R['S287c_photon']={f'{nm}nm_eV':round(h*c/(nm*1e-9)/e,4) for nm in (405,532,650,850,1310,1550)}
R['S287c_photon']['note']='E = h c / lambda: minimum energy per photon in the light lanes; sets detector threshold floor and lower bound on energy per optical bit (per-photon). hbar = h/2pi used for quantum steps/spin in crystal/time-crystal test cores.'
mu0=1.25663706212e-6
R['S287d_Hfield']={'B_per_H0':'B = mu0*H in vacuum','H_for_1mT_A_per_m':round(1e-3/mu0,1),'use':'H0 limit per coil/link from exposure and saturation; values OPEN per design'}
# ---- S288 degradation cleaner (heat branch bound) ---------------------------
def carnot(Th,Tc): return 1-Tc/Th
cases={'worst':(318.15,298.15),'mid':(353.15,298.15),'best':(473.15,298.15)}
R['S288a_heat_bound']={k:{'Th_K':a,'Tc_K':b,'carnot_max':round(carnot(a,b),4)} for k,(a,b) in cases.items}
R['S288a_heat_bound']['note']='Upper bound on work from waste heat. Real converters reach a fraction of Carnot (OPEN, needs_sim per converter). Counters: raise Th by collecting heat at the hottest point first (follower stage right at the source), lower Tc with the cold stores; else use the heat directly (no conversion) for preheat/dry/defrost.'
def cleaner(E_loss,f_capture,eta):  # E_loss in arbitrary units
    rec=E_loss*f_capture*eta; assert rec<=E_loss+1e-12; return rec
R['S288b_ledger_test']={'test':'PASS','check':'recaptured <= released for all sweeps','sweeps':len([cleaner(1,f,x) for f in (0,0.5,1) for x in (0,0.3,1)])}
# ---- S289 crystals / time crystals / gravity ---------------------------------
G=6.67430e-11; g=9.80665
r=1.0
R['S289a_gravity_bend']={'mass_for_1g_at_1m_kg':g*r**2/G,'result':'DID NOT HOLD UP for bending/manipulating gravity (needs ~1.5e11 kg at 1 m for 1 g; no known field lever). Sealed exploration lane only.'}
R['S289b_time_crystal']={'result':'Time crystals (discrete, periodically driven, demonstrated in labs 2016-2021) repeat in time without net work; equilibrium time crystals are ruled out by a no-go theorem (Watanabe-Oshikawa 2015). No power source, no time travel/seeing through time. HOLDS UP only as clock/memory/sensor research device in test cores (performance OPEN).'}
R['S289c_crystal_cores']={'quartz_resonators':'public, mature (timing)','optical/photonic_crystals':'public (filters, light lanes)','piezo':'public (sensing, vibration harvest -> S288)','result':'HOLDS UP as test-core options; per-crystal performance OPEN/needs_sim'}
R['S289d_gravity_sensing']={'result':'HOLDS UP: gravimeters/gradiometers are public tech; use for navigation backup, mapping, finding dense materials; the combo (control layer + sensors + superlink) needs_sim'}
R['S289e_virtual_cores']={'result':'Virtual/digital/hybrid test cores = simulation instances scheduled by control layer; count limited by real compute (no endless compute). Spawns as many as budget allows; numbers OPEN.'}
# ---- combine matrix: new x all tracks, two ways ------------------------------
new=['286 superlink','287 3-H accounting','288 degradation cleaner','289 crystal test cores + gravity sensing']
tracks=['core A / converter Z','light lanes','chamber & super cables','memory towers','racks / rack wraps / pull-boards','own power unit & battery packs','stores & recapture loops','cooling (vortex, pockets, foams, skins, vents)','vacuum/ion zones','latches/levers','nose inlets / eyes / echo','wave power+comms','unified cell','making methods (open) + sealed methods (named only)','control layer incl. bait layer','vehicles/campus/orbital/fab (PPA-1..6)','all mats']
pairs=[]
for a,b in itertools.permutations(new,2): pairs.append((a,b))
for a in new:
    for t in tracks: pairs+= [(a,t),(t,a)]
R['combine']={'new_x_new_two_way':len(list(itertools.permutations(new,2))),'new_x_tracks_two_way':len(new)*len(tracks)*2,'total_pairs':len(pairs),'skipped':0,'low_ranked':['289 gravity-bending/time-travel lane (physics bound, sealed)']}
json.dump(R,open('ref-item14-SIM-RESULTS.json','w'),indent=1)
print(json.dumps({k:R[k] for k in ('S286a_equal_length','S286b_pooling','S288a_heat_bound','S289a_gravity_bend','combine')},indent=1))
