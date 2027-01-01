#  ADOPT-10: the 10 adopted picks (were sealed SC--1..5, SC--1..5) now the permanent knobs +  extras; still-sealed choices kept; new sealed choices SC- named only.
from newk_t3247u import NEWK_T3247U
_A='adopted-by-pick '
_P=[
('PICK--1','qubit capsule with hex trap on the mid-plane chip and getter-textured wall (adopted ) qubit ion trap vacuum hexagon surface material',_A),
('PICK--2','GPU capsule tube with ring seam closed by TwinPath links (adopted ) gpu compute link light lane',_A),
('PICK--3','capsule rack gaps as coolant/reuse channels feeding the heat-pump loop (adopted ) rack cooling channel heat module',_A),
('PICK--4','GPU capsule PCM end caps plus flowing coolant core (adopted ) gpu compute heat store cooling',_A),
('PICK--5','qubit double jacket: inner cryogen, outer vacuum for cold; vacuum-only for warm (adopted ) qubit ion trap vacuum cool',_A),
('PICK--1','graded link between the link modes (adopted ) battery link module gel cooling',_A),
('PICK--2','two dimple depths on cooling surfaces (adopted ) surface material cooling channel drag',_A),
('PICK--3','adaptive amber band on the traffic-light sense (adopted ) sense light lane',_A),
('PICK--4','n+1 module inside the one pack (adopted ) battery module rack',_A),
('PICK--5','hybrid fold (adopted ) battery heat stack hybrid',_A),
]
_X=[
('HADOPT-TEXTURE1','try all getter/wall textures and combos or hybrids ("Try all textures and combos or hybrids", ) surface material vacuum qubit ion trap hybrid',''),
('HADOPT-PLACE1','trap placement and locations: edges may allow more than one vs the middle, or stacks/layers of them () qubit ion trap stack hexagon',''),
('HADOPT-NECK1',', kind of like the chambers () gpu link chamber cooling channel',''),
('HADOPT-MINIRACK1','wraps, racks, all-one-unit, and one mini rack per thing, plus the other ones () rack module wrap cooling channel',''),
('HADOPT-NEST1','path/polar (nested polar car cup) stacking applied to PCM end caps + coolant core and other things (; HNESTPACK1 ) gpu heat store cooling stack',''),
('HADOPT-JACKET3',' and/or at either or both ends; all the shapes, hybrids, combos () qubit vacuum cool hybrid',''),
('HADOPT-BOTTOM1',' so channels run on the sides plus something under () battery cooling channel module',''),
('HADOPT-AIRGAP1','air-gapped mode:  cannot be hacked;  ( question) compute security',' (question)'),
('HADOPT-PRISM1','something like a prism to spread the amber better and more adaptive () sense light lane prism',''),
('HADOPT-TONGUE1','better measuring: tongue measure or one of the other methods for the amber stage (; HTONGUE1) sense battery',''),
('HADOPT-HIVE1','n+1 inside one, inside all, inside some, spread out and/or connected like a hive, all combined into one / superunit / superlink () battery module rack link',''),
('HADOPT-FOLDSHAPE1','see if flat is best: all shapes and sizes, whole/strips/dots/hexagons/comb/hollow; other fold ways with the stuff () battery hexagon stack hybrid',''),
('HADOPT-HOLES1','adding holes to make it breathe () battery cooling channel',''),
('HADOPT-FLEX1','do not forget the bending flexible () battery wrap hybrid',''),
('HADOPT-ALL1','run the 10 adopted picks with extras two-way across GPU, qubit and the other families, every option selectable () gpu compute qubit ion battery module link',''),
]
_S3=[
('SEAL-MIL-ADOPT10-','military aspects of the 10 adopted picks (private pointer, named only; filing-ready) compute ion battery security','the sealed'),
('SEAL-AIRGAP-','air-gapped mode for the sealed/secret build (private pointer, named only) compute security','the sealed'),
]
_C=[('CHOICE--%d'%i,'optional design choice SC--%d %s'%(i,t),'SEALED CHOICE') for i,t in enumerate(
 ['qubit trap vacuum surface hybrid','gpu link chamber latch','rack module cooling channel hybrid','qubit vacuum cool material','compute security light','sense battery hybrid','battery module rack link','battery wrap hybrid'],1)]
_drop=tuple('CHOICE-T32%sU-'%x for x in ('40','43'))
NEWK_T3248U=[x for x in NEWK_T3247U if not x[0].startswith(_drop)]
_have={k for k,_,_ in NEWK_T3248U}
NEWK_T3248U+=[x for x in _P+_X+_S3+_C if x[0] not in _have]
