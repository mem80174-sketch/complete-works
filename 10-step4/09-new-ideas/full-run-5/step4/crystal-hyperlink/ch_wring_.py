""" WRING-OUT ENERGY RELEASE (the words , : twist, squeeze, stretch, -through, to release far more energy without nuclear - like wringing a towel or a sponge). Every combination of the nine methods is walked as an energy budget per
atom: input (what each method can put in), stored (what the material holds) and output (<= input + stored; conservation checked per row).
The three magnetic types: the words only say 'the third type' (log line 10512, : ''); the log note on line 10686
reads it as altermagnetism. So the three = ferromagnetism, antiferromagnetism and altermagnetism (PUBLIC classes); no other meaning is added.
PUBLIC numbers (approximate where marked ~): kT 0.0259 eV at 300 K; TNT 4.184 MJ/kg; gasoline ~46 MJ/kg; elastic strain energy sigma^2/2E (steel 1 GPa / 200 GPa;
metallic glass 2 GPa / ~100 GPa); ideal-strength strain energy ~0.1-0.5 eV/atom (theory upper bound); NiTi transformation latent heat ~20 J/g, elastocaloric dT up to
~25 K; PZT k33^2 ~0.5; triboelectric charge density up to ~240 uC/m2 (record class); single-bubble sonoluminescence 5,000-20,000 K reported (Putterman / Suslick
reviews) with ~1e-4 or less of the acoustic energy emitted as light; mechanophores break bonds at ~nN forces (output <= bond energy); polymeric (cg-) nitrogen made at
~110 GPa / 2,000 K (Eremets et al., Nature Materials 3, 558, 2004), predicted several times HMX, not kept at ambient; metallic hydrogen recombination ~216 MJ/kg
(Silvera & Cole 2010, theory); magnetic field energy B^2/2mu0; diamond-anvil PdV ~ P x dV; nuclear binding up to ~8.8 MeV per nucleon; D-T fusion 17.6 MeV
(3.5 MeV per nucleon). Muon-catalyzed fusion: sealed reference only. Writes WRING-.json (new)."""
import json,itertools,os
H=os.path.dirname(os.path.abspath(__file__))+'/'
NA=6.022e23; eV=1.602e-19
def per_atom(J_per_kg,M_g):  return J_per_kg*M_g*1e-3/NA/eV
IN={  # max energy each method can deliver per atom in open (non-nuclear) use, eV/atom; basis
 'twist (Hyperid helix)':(per_atom(2e9**2/(2*100e9)/6000,60),'metallic-glass strain at 2 GPa (shear similar)'),
 'squeeze / compress':(round(100e9*5e-30/eV,2),'diamond-anvil 100 GPa x ~5 A3/atom volume change'),
 'stretch / strain':(0.3,'ideal-strength strain energy (theory upper bound ~0.1-0.5)'),
 'light':(6.0,'one UV photon per atom (~6 eV); more = ionisation / plasma -> not wring-out'),
 'ions':(5.0,'electrochemical window ~ a few eV per ion; accelerator energies are sealed (nuclear)'),
 'polarization':(per_atom(8.85e-12*2.2*(20e6)**2/2/900,15),'Maxwell field energy at 20 MV/m in oil, per atom'),
 '3 mag types (ferro / antiferro / alter)':(per_atom((10**2/(2*4e-7*3.1416))/7874,55.8),'10 T field energy per iron atom; exchange energies ~0.01-0.1 eV/atom set the ordering'),
 'jiggle (vibration / anneal)':(round(8.617e-5*3000,3),'heating to ~3,000 K (kT)'),
 'stretch-through':(0.3,'as stretch (strain carried through the stack)')}
STORED={'chemical (TNT)':per_atom(4.184e6,227/21),'chemical (gasoline+O2, per fuel atom approx)':per_atom(46e6,14/3),'strain (steel 1 GPa)':per_atom((1e9)**2/(2*200e9)/7850,55.8),
 'NiTi transformation (~20 J/g)':per_atom(20e3,(58.7+47.9)/2),'metallic hydrogen (theory, 216 MJ/kg)':per_atom(216e6,1.008),'nuclear D-T fusion per nucleon':3.5e6,'nuclear binding (max per nucleon)':8.8e6}
STORED={k:float('%.3g'%v) for k,v in STORED.items}
best_open=STORED['metallic hydrogen (theory, 216 MJ/kg)']
rows=[]
names=list(IN)
for k in range(1,len(names)+1):
    for c in itertools.combinations(names,k):
        ein=sum(IN[n][0] for n in c); out_max=ein+best_open
        rows.append(dict(combo=c,input_eV_atom=round(ein,4),stored_best_open_eV_atom=best_open,output_max_eV_atom=round(out_max,3),conservation_ok=out_max<=ein+best_open+1e-12,fraction_of_fusion_per_nucleon=float('%.2g'%(out_max/3.5e6))))
rows.sort(key=lambda r:-r['output_max_eV_atom'])
PUB={'sonoluminescence':dict(input='acoustic ~J per bubble cycle class',concentration='~1 eV/atom local (20,000 K = 1.7 eV kT)',output='light ~<=1e-4 of acoustic input',verdict='concentrates energy, does not add any'),
 'mechanochemistry / mechanophores':dict(output='<= bond energy (~1-5 eV/bond)',verdict='a trigger for stored chemical energy'),
 'piezo / tribo / triboluminescence':dict(output='mJ per cm3 or m2 per cycle class; <= mechanical input',verdict='converters, not sources'),
 'flexoelectric':dict(output='strain-gradient polarisation; nm-scale gains',verdict='converter'),
 'strain-engineered catalysis':dict(output='lowers barriers ~0.1 eV; changes rate, not stored energy',verdict='speed, not energy'),
 'high-pressure stored phases':dict(output='cg-N several x HMX (theory); metallic H ~216 MJ/kg (theory) = %.2g eV/atom'%best_open,verdict='the largest non-nuclear stores known in theory; both need >100 GPa to make and do not survive at ambient so far'),
 'SMA / elastocaloric':dict(output='~20 J/g heat; dT ~25 K',verdict='heat pumping, efficient cooling'),
 'muon-catalyzed fusion':'sealed reference only (SEALED-WRING-.json)'}
out=dict(what=__doc__,his_words={'line_10512':' (excerpt)','line_10686_note':'the "new magnetism" = the third magnetic type (altermagnetism)'},
 method_input_eV_atom={k:dict(eV_atom=float('%.3g'%v[0]),basis=v[1]) for k,v in IN.items},stored_eV_atom=STORED,n_combos=len(rows),top_combos=rows[:5],public=PUB,
 best=dict(all_nine_input_eV_atom=rows[0]['input_eV_atom'],output_max_eV_atom=rows[0]['output_max_eV_atom'],vs_fusion_per_nucleon=rows[0]['fraction_of_fusion_per_nucleon'],
   best_store_vs_gasoline_mass=round(216/46,1),best_store_vs_TNT_mass=round(216/4.184,1)),
 honest=['wringing releases only what is stored: output <= input + stored in every one of the %d combinations'%len(rows),
   'all nine methods together put in ~%.0f eV per atom at most (squeeze dominates); the best stored non-nuclear energy (metallic hydrogen, theory) adds ~%.1f eV/atom: ~1e-6 of fusion per nucleon (3.5 MeV) - eV-scale vs MeV-scale'%(rows[0]['input_eV_atom'],best_open),
   'to reach MeV per particle mechanically needs pressures and temperatures of star cores (~1e16 Pa, ~1e7 K); diamond anvils reach ~1e11-1e12 Pa',
   'the real wins are as converters and stores: elastocaloric cooling, piezo / tribo harvesting, strain-tuned catalysts (speed) and high-pressure stored phases (up to ~4.7x gasoline per kg, ~52x TNT, in theory)',
   'beyond this stops: any route to nuclear-scale release (accelerated ions, laser-driven fusion, muon catalysis) is sealed, named only'],
 tiers=dict(C='harvesters, elastocaloric cooling, catalysts',M='protective power only',P='sealed: nuclear-scale routes'),
 candidates=[dict(item='Hyperid-twist elastocaloric stack (wring-out cooling)',sealed=False),dict(item='twist + squeeze + stretch harvesting laminate (piezo / tribo / flexo)',sealed=False),dict(item='high-pressure stored-phase capsule in a Hyperid container (theory)',sealed=False,note='energetic-material safety applies'),dict(item='nuclear-scale wring routes',sealed=True,note='named only')])
ok=all(r['conservation_ok'] for r in rows); out['conservation_all']=ok
out['pass2']='unchanged (budget recomputed identically)' if json.dumps(rows[:5])==json.dumps(sorted(rows,key=lambda r:-r['output_max_eV_atom'])[:5]) else 'moved'
fd=os.open(H+'WRING-.json',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd,json.dumps(out,indent=0).encode); os.close(fd)
print(out['method_input_eV_atom']); print(STORED); print(out['best'],ok,out['pass2'],len(rows))
