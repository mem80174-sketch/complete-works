# t3255a ADOPT pass: the 8 picks of SC--1..8 (now the permanent knobs PICK--1..8) + // extras; new sealed choices SC--1..8 named only.
from newk_t3248u import NEWK_T3248U
_A='adopted-by-pick  ()'
_P=[
('PICK--1','zoned getter texture: smooth near the ion, rough or hex-comb far wall; tiers C/M/P (adopted ) surface material vacuum qubit ion trap hexagon thin layer',_A),
('PICK--2','valved sausage neck: bistable latch closes one GPU capsule segment on a fault (adopted ) gpu compute link chamber cooling channel latch',_A),
('PICK--3','docked mini-racks into one unit, with best-option tiers C/M/P (adopted ) rack module cooling channel structure',_A),
('PICK--4','both-ends MLI jacket on the qubit capsule, with best-option tiers C/M/P (adopted ) qubit vacuum cool heat layer thin',_A),
('PICK--5','air-gap mode C: light-tight shielded case plus one-way data diode IN, with smaller versions as an option (adopted ) compute security light',_A),
('PICK--6','fused amber vote of prism sub-bands, off-gas tongue, fiber sensor, swell; test using more sensors (adopted ) sense battery light warn measure',_A),
('PICK--7','lean hive: few pooled spares across packs, with best and other option tiers (adopted ) battery module rack link',_A),
('PICK--8','rigid flat hexagon core with flexible edges; best shape; breathable edges or not (adopted ) battery hexagon heat stack structure mats',_A),
]
_X=[
('HA8-TIERS1','best option tiers C/M/P plus other option tiers for the docked mini-racks, MLI jacket and lean hive (: "Have the best option tiers", "Have the best n other option tiers") rack module battery qubit heat',''),
('HA8-MORE1','see if using MORE sensors / votes is good in the fused amber vote ( 6) sense battery measure detect warn',''),
('HA8-SHAPE1','best shape for the flat solid, probably hexagons ( 8) hexagon structure mats battery',''),
('HA8-BREATH1','for the flex edges see if breathable is good or not ( 8) thin layer mats heat cooling channel',''),
('HA8-MATS1',' () mats material metal gel foam crystal hybrid',''),
('HCUPRIC1','cup + ricochet-path hybrid: a split between the full light-only path (HSTRIPATH1, the best path mode) and cup stacking (HNESTPACK1),  the whole way () path cable lane link carrier structure vehicle light',''),
('HPOLSTACK1','polarization stacking tried as a NEW separate mode if never used anywhere (; the earlier polarization is reverse polar #258, fins #263, latch gates #270, mantis-shrimp eye #285) light optic polar prism path sense',''),
('HAIRSMALL1','no-light (light-tight) case locked in, with SMALLER versions as an option for small parts () security light compute structure thin',''),
('HDIODE1',' () security energy light electron heat path battery',''),
]
_S3=[
('SEAL-MIL-','military aspects of the 8 picks, cup-guide path, polarization stack, diodes (private pointer, named only; filing-ready) compute ion battery security','the sealed'),
('SEAL-AIRGAPC-','air-gap mode C light-tight case incl smaller versions for the sealed/secret build (private pointer, named only) compute security','the sealed'),
]
_C=[('CHOICE--%d'%i,'optional design choice SC--%d %s'%(i,t),'SEALED CHOICE') for i,t in enumerate(
 ['qubit trap vacuum surface laser make hybrid','gpu link chamber latch valve vote','battery module rack link diode','light polar security window','path cable carrier lane structure hybrid','mats make heat store hexagon','battery hexagon heat thin layer cooling','mats make hexagon spreader thin film'],1)]
_drop=tuple('CHOICE--%d'%i for i in range(1,9))
NEWK_T3255A=[x for x in NEWK_T3248U if x[0] not in _drop]
_have={k for k,_,_ in NEWK_T3255A}
NEWK_T3255A+=[x for x in _P+_X+_S3+_C if x[0] not in _have]
