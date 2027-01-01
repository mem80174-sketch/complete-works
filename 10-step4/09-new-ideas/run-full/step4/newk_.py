#  FULL all-against-all run: NEWK_ + every logged LATCH form made explicit + sealed items given pointer-only tag words + all still-sealed CHOICES as named knobs.
from newk_t3243u import NEWK_T3243U
_L=[
('HLATHGRX1','HoldGate latch placement version 1: receiving end only of each lane (base-v6 "Latch: all three placements as versions", 2026-11-16) latch lane link light compute chip','the 2026-11-16 card'),
('HLATHGBOTH1','HoldGate latch placement version 2: both ends of each lane ("Latch do all 3", 2026-11-16) latch lane link light compute chip','the 2026-11-16 card'),
('HLATHGHUB1','HoldGate latch placement version 3, the preferred: receiving end with the hub tile that also sends the activity signal to power and cooling ("[card@1721]") latch lane hub power cooling compute','the 2026-11-16 card'),
('HLATHGTIER1','[card@1764]", 2026-11-16) latch lane compute','the 2026-11-16 card'),
('HLATPULSE1','pulse / gate laser coordinated with the top storage latch in the optical tower; fire only on change, bursts held by the latch (IDEA-PRISM-OPTICAL-STACK; INV010) latch light laser tower store lane','the 2026-11-12/'),
('HLATAMBER1','hold-until-change latch paired with the traffic-light amber band: green hold / amber pre-stage / red act ( pick 3 + ) latch sense light lane cooling power','/'),
('HLATCORE1','the latches in the CPU core (#36/#214): per-bit HoldGate at the receiving end plus bistable latch flipping a polarizer on the core light lanes (PPA-17 cl. 75-78) latch compute chip light lane core',' ("maybe cpur core")'),
('HLATSUPCH1','the latches inside the superlink single super unit with chambers: unified cell latch vents, valves, pocket release (INV279; PPA-17 cl. 80, 85-89, 151) latch chamber module energy pocket cooling link',' ("")'),
('HLATALL1','all the latch forms together, every mode selectable: material latch-levers (), HoldGate placements, pulse laser + top latch, hold-until-change + amber ( "make sure it is tried") latch material metal lane light chamber',''),
]
_SEALFIX={'SEAL-SECRETSALL':'trade secret making methods (private pointer, named only) mats making security',
'SEAL-TS-GPU-FMT':'trade secret GPU number format (private pointer, named only) compute security',
'SEAL-TS-TOWER-PROC':'trade secret tower process (private pointer, named only) making tower security',
'SEAL-TS-TRAP-MAT':'trade secret trap material (private pointer, named only) material ion security',
'SEAL-MIL-GPU-':'military GPU aspects (private pointer, named only; filing-ready) compute security',
'SEAL-MIL-QUBIT-':'military qubit aspects (private pointer, named only; filing-ready) ion security',
'SEAL-NUC-FUEL':'nuclear fuel track (private pointer, named only) energy heat security'}
_S2=[
('SEAL-MIL-GPU-','military GPU aspects  (private pointer, named only; filing-ready) compute security','the sealed'),
('SEAL-MIL-QUBIT-','military qubit aspects  (private pointer, named only; filing-ready) ion security','the sealed'),
('SEAL-MIL-BATT-','military battery aspects (private pointer, named only; filing-ready) battery energy security','the sealed'),
('SEAL-MIL-SHAPE-','military shape aspects (private pointer, named only; filing-ready) structure security','the sealed'),
('SEAL-MIL-PICKS-','military picked-battery aspects (private pointer, named only; filing-ready) battery energy security','the sealed'),
]
_C=[('CHOICE--%d'%i,'optional design choice SC--%d %s'%(i,t),'SEALED CHOICE') for i,t in enumerate(['qubit trap ion surface material','gpu compute lane link holdgate','qubit trap hexagon material light','qubit trap ion light','compute number format'],1)]
_C+=[('CHOICE--%d'%i,'optional design choice SC--%d %s'%(i,t),'SEALED CHOICE') for i,t in enumerate(['gpu compute tower stack link','holdgate power compute','ion trap magnet module','ion trap supercond sense','compute file fto','tower light lane'],1)]
_C+=[('CHOICE--%d'%i,'optional design choice SC--%d %s'%(i,t),'SEALED CHOICE') for i,t in enumerate(['qubit trap vacuum hexagon','gpu compute link light','rack cooling channel heat','gpu compute heat store cooling','qubit trap vacuum cool'],1)]
_C+=[('CHOICE--%d'%i,'optional design choice SC--%d (not the until picked; "I\'ll take the 5 now"  awaiting confirmation) %s'%(i,t),'SEALED CHOICE') for i,t in enumerate(['battery link module gel cooling','surface material cooling channel drag','sense light lane','battery module rack','battery heat stack hybrid'],1)]
NEWK_T3247U=[(k,_SEALFIX.get(k,t),(o+'; tag-fix  pointer-only') if k in _SEALFIX else o) for k,t,o in NEWK_T3243U]
_have={k for k,_,_ in NEWK_T3247U}
NEWK_T3247U+=[x for x in _L+_S2+_C if x[0] not in _have]
