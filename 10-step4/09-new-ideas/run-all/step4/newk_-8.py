# : selected SC--1..5 (answers 1 yes /  / 4 yes / 5 yes) and gave  decisions: US only for now (all licence/territory options kept as modes), 7 names ok, 48/60 check and fix, parts lists accepted, narrow claims, real prior art, split pn5. Nothing filed.
import sys; sys.path.insert(0,'/workspace/legal/09-new-ideas/run-all-/step4')
from newk_t3280u import NEWK_T3280U
_A='the PICK '; _B='the DECISION '
_X=[('PICK--1','bench-test one-page checklist for the fin block fin heat cool liquid water oil dielectric copper rack bench test manifold (picked  "")',_A),
('PICK--2','claim-scope decision list across PN-3 PN-4 PN-5 filing parts list assembly drawing build detail ppa-20 template (picked  "2 yes")',_A),
('PICK--3','split pn5 twin provisional by field into four filings filing parts list assembly drawing build detail ppa-20 template tier license (picked  "3 if that\'s what\'s best")',_A),
('PICK--4','government customer-class outline no prices procurement path license sell rent commercial fin heat cool rack campus tier (picked  "4 yes")',_A),
('PICK--5','manifold v3 finer header-width grid 2 to 6 mm worst-channel objective fin heat cool liquid hole perforation wall manifold header (picked  "5 yes")',_A),
('HUSONLY','US only territory for now, all license and territory options kept as modes, foreign later through lawyer and buyers license sell rent commercial tier fin heat cool rack campus filing',_B),
('HNAMES7','the 7 proposed numeral names accepted, changeable filing parts list assembly drawing build detail ppa-20 template numeral',_B),
('H4860','numerals 48 and 60 checked, one numeral one part, fixed with suffixes 48A 48B 48C 60A 60B 60C filing parts list assembly drawing build detail ppa-20 template numeral',_B),
('HNARROW','narrow the claims to strengthen, fourth distinguishing part and limitation per independent claim, broad fallback kept as reserve filing parts list assembly drawing build detail ppa-20 template',_B),
('HPRIORART','all real prior art and patents screened claim by claim, correct drawings parts assembly where needed filing parts list assembly drawing build detail ppa-20 template',_B),
('HSPLIT','split pn5 into field provisionals filing parts list assembly drawing build detail ppa-20 template tier license',_B),
('HPARTS82','parts lists accepted since they cover many options or the best option filing parts list assembly drawing build detail ppa-20 template',_B),
('HWAIT','wait for the choices to finish, then one full run to use usage best filing parts list assembly drawing build detail ppa-20 template tier license',_B)]
_C=[('CHOICE--%d'%i,'optional design choice SC--%d %s'%(i,t),'SEALED CHOICE') for i,t in enumerate(
 ['bench-result recorder re-fit model loss coefficients from measurements fin heat cool liquid water oil dielectric copper rack bench test manifold',
  'claim-to-part-to-drawing map for each provisional filing parts list assembly drawing build detail ppa-20 template',
  'deadline and cost planner for the provisionals micro entity fee conversion dates filing parts list assembly drawing build detail',
  'non-confidential briefer for the intake filing parts list assembly drawing build detail ppa-20 template tier license',
  'pre-filing prior-art re-screen checklist per claim filing parts list assembly drawing build detail ppa-20 template'],1)]
NEWK_T3282U=list(NEWK_T3280U); _h={k for k,_,_ in NEWK_T3282U}
NEWK_T3282U+=[x for x in _X+_C if x[0] not in _h]
