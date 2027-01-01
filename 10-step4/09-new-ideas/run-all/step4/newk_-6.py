# : selected SC--1..5 ( words logged verbatim, answers 1..5 yes). Also : PPA-21 off hold, parts names, 8 missing drawings added, 28 category-A items released, strength pass, send 5. Nothing filed.
import sys; sys.path.insert(0,'/workspace/legal/09-new-ideas/run-all-/step4')
from newk_t3278u import NEWK_T3278U
_A='the PICK '
_X=[('PICK--1','PPA-20 combined upload set as one PDF with 20A 20B 20C template fix numeral sentences filing parts list assembly drawing build detail ppa-20 template numeral (picked  "1 yes")',_A),
('PICK--2','standalone fin-block provisional with no model-only claim fin heat cool liquid water oil dielectric copper rack tier license filing parts list assembly (picked  "2 yes")',_A),
('PICK--3','civilian-twin provisional for the 28 released items, keep C M P tiers, government is a customer class filing parts list assembly drawing build detail ppa-20 template tier license (picked  "3 yes")',_A),
('PICK--4','name the 99 unnamed FS numerals filing parts list assembly drawing build detail ppa-20 template numeral (picked  "4 yes")',_A),
('PICK--5','manifold v2 tree branched thinner header hybrid fin re-test fin heat cool liquid hole perforation wall manifold header (picked  "5 yes, more options and maxing improvements")',_A),
('HPPA21','PPA-21 off hold, ready with the others, sixteen improvement families filing parts list assembly drawing build detail ppa-20 template',_A),
('HRELEASEA','release the 28 category-A items for filing as civilian twins filing parts list assembly drawing build detail ppa-20 template tier license',_A),
('HGOV','government as a customer class and license mode, not a tier; C M P covers it tier license sell rent commercial fin heat cool rack campus',_A),
('HSTRENGTH','make filings as strong as possible: claims drawings parts assembly definitions means alternatives filing parts list assembly drawing build detail ppa-20 template',_A),
('HDRAW8','the 8 missing drawings added to the new filings drawing list filing parts list assembly drawing build detail ppa-20 template numeral',_A),
('HNUMNAMES','names for the 99 unnamed numerals filing parts list assembly drawing build detail ppa-20 template numeral',_A),
('HMANIFOLD2','manifold v2 tree and thin header fin heat cool liquid hole perforation wall manifold header',_A),
('HHYBRID2','hybrid fin re-test above 2 kPa fin heat cool liquid hole perforation wall manifold header',_A),
('HPN2','PN-2 combined PPA-20 set filing parts list assembly drawing build detail ppa-20 template numeral',_A),
('HPN3','PN-3 fin block provisional fin heat cool liquid water oil dielectric copper rack tier license filing parts list assembly',_A),
('SEAL-HCATB','sealed category B items stay sealed for the lawyer (private pointer, named only) security','SEALED '),
('SEAL-HTWINMAP','sealed twin map TW to sealed ids (private pointer, named only) security','SEALED ')]
_C=[('CHOICE--%d'%i,'optional design choice SC--%d %s'%(i,t),'SEALED CHOICE') for i,t in enumerate(
 ['bench-test protocol one-page checklist for the fin block fin heat cool liquid water oil dielectric copper rack bench test',
  'claim-scope decision list for PN-3 PN-4 PN-5 filing parts list assembly drawing build detail ppa-20 template',
  'split the twin provisional into smaller ones by field filing parts list assembly drawing build detail ppa-20 template tier license',
  'government customer-class term sheet outline tier license sell rent commercial fin heat cool rack campus',
  'finer header-width grid and worst-channel objective for manifold v2 fin heat cool liquid hole perforation wall'],1)]
NEWK_T3280U=list(NEWK_T3278U); _h={k for k,_,_ in NEWK_T3280U}
NEWK_T3280U+=[x for x in _X+_C if x[0] not in _h]
