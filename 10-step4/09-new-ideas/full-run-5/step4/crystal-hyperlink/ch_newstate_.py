""" HYPERID NEW-STATE CANDIDATES (the words , after the 8:00 PM E=mc^2 question: a real Hyperid - a hybrid material, substance or new state that
maybe only the Hyperid method can make; a smart energy fluid that uses dense or loose mass for lots of power or speed; light or near-light speed; maybe a
liquid-ish light matter). Walks hybrid / new states reachable by the Hyperid method and scores each on energy (stored density or conversion) and signal speed
(group velocity, switching). Brand names stay out of titles.
PUBLIC baselines: room-temperature polariton superfluidity (Lerario et al., Nature Physics 13, 837, 2017); room-temperature organic polariton transistor, sub-ps
switching (Zasedatelev et al., Nature Photonics 13, 378, 2019); photon BEC at room temperature (Klaers et al., Nature 468, 545, 2010); photonic molecules /
'molecules of light' (Firstenberg, Lukin, Vuletic et al., Nature 502, 71, 2013); slow light 17 m/s (Hau et al., Nature 397, 594, 1999); discrete time crystals
(Zhang et al. and Choi et al., Nature 543, 2017); dipolar supersolids at nK (Tanzi, Bottcher, Chomaz et al., 2019); quark-gluon plasma at RHIC / LHC (trillions of K,
~1e-23 s lifetimes); metallic glasses ~2 GPa strength, ~2 % elastic strain; silica aerogels ~1-150 kg/m3, k ~0.013-0.02 W/mK; MOFs up to ~7,000 m2/g; ionic
liquids ~4-6 V windows (supercapacitor electrolytes); liquid crystals ms (nematic) to us (ferroelectric) switching; distributed Bragg reflectors and photonic crystals
are layered / periodic stacks (the Hyperid stack is one); moire photonic lattices from twisted layers (PUBLIC research). Mass-energy fractions from E = mc^2 with
PUBLIC specific energies. Writes HYPERID-NEWSTATE-.json (new). Nuclear / high-energy routes: named only, sealed."""
import json,os
H=os.path.dirname(os.path.abspath(__file__))+'/'
c2=(2.998e8)**2
SPEC={'Li-ion cell (~0.9 MJ/kg)':0.9e6,'TNT (4.184 MJ/kg)':4.184e6,'gasoline (~46 MJ/kg)':46e6,'hydrogen (~142 MJ/kg HHV)':142e6,'U-235 fission (~8.2e13 J/kg)':8.2e13,'D-T fusion (~3.4e14 J/kg)':3.4e14,'matter-antimatter annihilation':c2}
frac={k:float('%.2g'%(v/c2)) for k,v in SPEC.items}
CAND={
 'exciton-polariton "liquid light" condensate':dict(energy=0,speed=3,why='switches in sub-ps at room temperature (Zasedatelev 2019); group velocity ~1e6 m/s class in microcavities; stores almost no energy',hyperid='Hyperid stacks as the Bragg mirrors / twisted moire lattice of the microcavity',state='light-matter fluid (room-temperature superfluid-like)'),
 'photon BEC':dict(energy=0,speed=2,why='room-temperature condensate of light in a dye microcavity (Klaers 2010); a coherent light source, not a store',hyperid='curved Hyperid mirror stacks',state='light condensate'),
 'photonic molecules (Rydberg)':dict(energy=0,speed=2,why='photons that bind and interact (Firstenberg 2013); needs cold atoms; single-photon logic',hyperid='stack-guided cavity / waveguide',state='bound light'),
 'slow / stopped light media':dict(energy=0,speed=1,why='17 m/s group velocity (Hau 1999): a memory / buffer, not fast transport',hyperid='photonic-crystal stacks slow light at band edges',state='light stored in matter'),
 'time crystal':dict(energy=0,speed=1,why='periodic order in time; cannot supply energy (no free work); timing / sensing interest only',hyperid='driven spin stacks',state='non-equilibrium phase'),
 'supersolid':dict(energy=0,speed=0,why='nK dipolar gases only; physics interest',hyperid='none practical',state='solid + superfluid'),
 'quark-gluon plasma / high-energy plasmas':dict(energy='sealed',speed=0,why='trillions of K for ~1e-23 s at colliders; not storable; any energy route is nuclear / high-energy -> sealed, named only',hyperid='none',state='deconfined matter'),
 'metallic glass':dict(energy=0,speed=0,why='~2 GPa strength, ~2 % elastic strain: structural / spring energy (small), Hyperid shells and interlocks',hyperid='twist-laminated glass ribbons',state='amorphous metal'),
 'aerogel':dict(energy=0,speed=0,why='k ~0.013-0.02 W/mK: insulation and light-weight hosts for other phases',hyperid='aerogel-filled Hyperid pores',state='solid foam'),
 'MOF':dict(energy=1,speed=0,why='up to ~7,000 m2/g: stores fuels (H2 / CH4) and ions; chemical-scale energy',hyperid='MOF grown in Hyperid pores (graded)',state='porous crystal'),
 'ionic liquid':dict(energy=1,speed=1,why='4-6 V windows: supercapacitor / battery electrolytes; iontronic logic (ms)',hyperid='ionic liquid in ion-gated Hyperid stacks',state='salt liquid at room temp'),
 'liquid crystal':dict(energy=0,speed=2,why='ms-us switching; displays, tunable optics; cholesteric = helix stack (Hyperid-like)',hyperid='Hyperid twist is the cholesteric pitch',state='ordered liquid'),
 'metamaterial / photonic-crystal light-matter coupling':dict(energy=0,speed=3,why='strong coupling and all-optical switching at ps; the Hyperid stack is a photonic crystal',hyperid='direct',state='structured light-matter')}
for k,v in CAND.items: v['score_total']=(v['energy'] if isinstance(v['energy'],int) else 0)+v['speed']
rank=sorted(CAND,key=lambda k:-CAND[k]['score_total'])
out=dict(what=__doc__,mass_energy_fraction=frac,candidates=CAND,rank=rank,
 honest=['chemical and condensed-matter routes release ~1e-11 to 1e-9 of their mass-energy (table); fission ~1e-3; D-T fusion ~4e-3; only annihilation reaches ~1 - so the E = mc^2 route to large energy means nuclear or antimatter (sealed, named only, the small-units-only / no-harm rules)',
   'no new state of matter is known that stores energy far beyond chemistry without being nuclear; light-matter states win on speed and switching energy, not on storage',
   '"liquid light" exists (polariton condensates, photon BECs) - in thin microcavities, not as a bulk fluid you can pour or pump',
   'a Hyperid method that builds layered / twisted stacks maps directly onto Bragg mirrors, photonic crystals, cholesteric optics and moire lattices - the route to light-matter states is real; a state only it can make is not shown'],
 superfluid_xlink='polariton condensates give a room-temperature superfluid-like option for signals / logic (Lerario 2017) with no cryo penalty; they do not replace He-4 as a bulk coolant (SITE2 still holds for cooling)',
 open_wins=['polariton logic and light-matter switching (sub-ps, room temperature)','Hyperid-stack microcavities and moire photonic lattices','ionic-liquid + Hyperid ion-gated storage','MOF-in-Hyperid graded storage'],
 candidate_hyperid_materials=[dict(item='Hyperid-stack polariton microcavity (twisted Bragg stacks, moire polariton lattice)',sealed=False),dict(item='ionic liquid in ion-gated Hyperid stack (iontronic store + switch)',sealed=False),dict(item='MOF grown in graded Hyperid pores',sealed=False),dict(item='nuclear / antimatter / high-energy Hyperid routes',sealed=True,note='named only; small-units-only, no-harm')],
 tiers=dict(C='polariton logic, optics, storage',M='protective / comms uses only',P='sealed: nuclear and high-energy items'),options_kept=list(CAND))
a=json.dumps(frac,sort_keys=True); out['pass2']='unchanged (fractions recomputed identically)' if a==json.dumps({k:float('%.2g'%(v/c2)) for k,v in SPEC.items},sort_keys=True) else 'moved'
fd=os.open(H+'HYPERID-NEWSTATE-.json',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd,json.dumps(out,indent=0).encode); os.close(fd)
print(frac,rank[:4],out['pass2'])
