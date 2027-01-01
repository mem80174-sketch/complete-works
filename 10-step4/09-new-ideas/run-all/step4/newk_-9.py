# : selected SC--1..4 ( words logged verbatim); #3 carries the condition. Nothing filed.
from newk_t3273u import NEWK_T3273U
_A='the PICK '
_X=[('PICK--1','PPA-20C draft: full parts tables, sub-assemblies, ordered assembly steps and an assembly drawing list for PPA-14 15 16 17 18 in ppa-20 format (picked  "1 yes and thank you") filing parts list assembly drawing build detail ppa-20 template security rule',_A),
('PICK--2','fix the PPA-20 template gaps: thin 20B lists (FS-F), assembly drawing lists, per-filing drawing list and reference numeral cross-check for all 18 filed (picked  "2 yes please") filing parts list assembly drawing build detail ppa-20 template numeral',_A),
('PICK--3','best-per-fluid pumped thin fin as the standard cooling block in campus and rack builds, water wavy louvered Al, dielectric wavy, oil elliptical pin, copper option, parts list assembly steps bench test (picked  "") fin heat cool liquid immersion oil dielectric water copper louver wavy pin rack campus tier license',_A),
('PICK--4','hybrid fin: plain thin fins plus one perforated supply-return wall as an option mode for low pump pressure only (picked  "4 yes") fin heat cool liquid hole perforation wall option water oil dielectric',_A),
('COND--3','the condition on pick 3, word for word: "": every C M P tier and license option stays a separate selectable mode (792 fin modes x sell license rent) tier license sell rent commercial private fin heat cool rack campus',_A),
('HPPA20C','PPA-20C draft parts tables sub-assemblies assembly order assembly drawing list for ppa 14 15 16 17 18 filing parts list assembly drawing build detail ppa-20 template',_A),
('HTEMPLATEFIX','template fix addendum numeral cross-check thin FS lists assembly drawing lists ppa-20 filing parts list assembly drawing build detail numeral',_A),
('HFINSTD','standard fin block pumped thin fin rack campus parts list assembly steps bench test tiers license fin heat cool liquid water oil dielectric copper rack campus tier license',_A),
('HFINHYBRID','hybrid fin option mode plain thin fins plus one perforated supply-return wall low pump pressure only fin heat cool liquid hole perforation',_A)]
_C=[('CHOICE--%d'%i,'optional design choice SC--%d %s'%(i,t),'SEALED CHOICE') for i,t in enumerate(
 ['numerals in spec text for FS-A..G and PPA-15 filing parts list numeral build detail',
  'patent-style assembly drawings A-1..A-4 for the 18 filed filing assembly drawing parts list',
  'bench-test plan for the standard fin block fin heat cool liquid water oil dielectric copper rack',
  'manifold model for the wall-flow hybrid fin fin heat cool liquid hole perforation wall',
  'offering matrix modes x sell license rent x territory for the tier trees tier license sell rent'],1)]
NEWK_T3276U=list(NEWK_T3273U); _h={k for k,_,_ in NEWK_T3276U}
NEWK_T3276U+=[x for x in _X+_C if x[0] not in _h]
