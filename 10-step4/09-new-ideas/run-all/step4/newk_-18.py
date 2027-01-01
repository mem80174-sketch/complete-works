# : the owner answered () "Ok I'll pick [B1] now... ." and () picks SC--1 yes, 2 yes, 3 just keep logged for reminder, 4 yes (cheat sheet), 5 two days before claims.
import sys; sys.path.insert(0,'/workspace/legal/09-new-ideas/run-all-/step4')
from newk_t3282u import NEWK_T3282U
_A='the PICK '; _B='the DECISION '
_X=[('PICK--1','bench-result recorder one page sheet and script re-fit model loss coefficients from measurements re-run fin and manifold sweeps with measured values fin heat cool liquid water oil dielectric copper rack bench test manifold (picked  "1 yes")',_A),
('PICK--2','claim-to-part-to-drawing map for all provisionals PN-1 to PN-6 filing parts list assembly drawing build detail ppa-20 template (picked  "2 yes")',_A),
('PICK--3','deadline and cost planner kept as a logged reminder only, build when filing dates exist micro entity fee conversion dates (picked  "3 just keep this logged for reminder")',_A),
('PICK--4','non-confidential intake cheat sheet for the Dec 7 call tier license filing parts list (picked  "4 Yes. Ah yes my cheatsheet")',_A),
('PICK--5','pre-filing prior-art re-screen checklist two days before claims are filed including PN-1 claim 22 and PN-2 20B-2A filing parts list assembly drawing (picked  "")',_A),
('HBONE','B1 steam-riser-preserving retrofit picked now: whole-building B1a and staged apartment-by-apartment B1b, energy options, standalone configs, domestic hot water options kept as modes heat pump steam radiator building filing parts list assembly drawing (picked  "Ok I\'ll pick it now")',_B),
('H19YES','yes to all 19 claim-scope decision items, they looked good filing parts list assembly drawing build detail ppa-20 template ()',_B),
('HPARTSOK','the parts seem ok general approval of the parts lists, optional fourth parts flagged for counsel filing parts list assembly drawing build detail ppa-20 template ()',_B),
('HREMIND',', reminders logged only no alarm filing parts list deadline fee ()',_B),
('HBTABLE',' table of B bench tests B categories choice B1 B2 filing parts list ()',_B),
('HLADDER','honest correction paired per-mode tier ladder C M P fin heat cool liquid water oil dielectric copper rack bench test manifold ( run)',_B),
('HFEES9','nine provisionals PN-1 to PN-6 micro entity fee 585 US only filing parts list deadline fee ( run)',_B)]
_C=[('CHOICE--%d'%i,'optional design choice SC--%d %s'%(i,t),'SEALED CHOICE') for i,t in enumerate(
 ['plain glossary of which B is which across bench tests categories choices filing parts list assembly drawing build detail ppa-20 template',
  'inventorship record of who conceived what with AI help filing parts list assembly drawing build detail ppa-20 template tier license',
  'a seventh provisional for the picked civil idea groups kept out of the six drafts filing parts list assembly drawing build detail ppa-20 template tier license',
  'one-riser pilot protocol for the steam retrofit heat pump steam radiator building bench test',
  'nonprovisional consolidation plan after the provisionals filing parts list assembly drawing build detail ppa-20 template tier license'],1)]
NEWK_T3285U=list(NEWK_T3282U); _h={k for k,_,_ in NEWK_T3285U}
NEWK_T3285U+=[x for x in _X+_C if x[0] not in _h]
