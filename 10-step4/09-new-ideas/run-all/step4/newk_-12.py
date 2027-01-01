# : selected SC--1..4, HELD 5 (PPA-21 bundle); standing FILING-COMPLETENESS-RULE; deep thin liquid fin sweep with holes / shapes / lattices. Nothing filed.
from newk_t3270u import NEWK_T3270U
_A='the PICK '
_X=[('PICK--1','metre relay can with the frequency-split stabilizer riding in the can (picked  "1 yes") light beam relay can gyro pilot jitter lane carrier',_A),
('PICK--2','two-stage diverse seal: strip stage to the space role, diversity on the final big + small stage (picked  "2 yes") latch valve strip chamber cooling channel link gpu compute neck diverse pilot-operated vote',_A),
('PICK--3','polarization-safe light window: polarization-independent dual-stage isolator where PDM lanes cross a Faraday window (picked  "3 yes") polar optic isolator faraday window light',_A),
('PICK--4','deep thin liquid fins taller than 60 mm at sub-mm gaps, copper where mass allows, plus holes, shapes and hex lattice designs (picked  "") fin heat cool liquid immersion oil dielectric water copper hex lattice hole perforation louver wavy offset pin gyroid foam rack',_A),
('HPPA21HOLD','PPA-21 filing bundle HELD: yes but hold for now, until all things are improved and maxed the owner will say when to get all files ready ( "5 yes but hold for now") filing new provisional hold security rule',_A),
('HCOMPLETE','filing completeness standing rule: every filing needs full parts lists, sub-assemblies, assembly steps in order and drawings of the assembly; log so parts and assembly are not missed again (,  "") filing parts list assembly drawing build detail ppa-20 template security rule',_A),
('HDEEPTHIN73','deep thin liquid fin sweep with holes where a pressure difference exists vs not, louvers, wavy, offset-strip, pins round hex elliptical, hex lattice honeycomb, gyroid TPMS, foam, stretched vertical rectangles, heights above 60 mm, gaps under 1 mm, Al and Cu, oil dielectric water fin heat cool liquid rack',_A)]
_C=[('CHOICE--%d'%i,'optional design choice SC--%d %s'%(i,t),'SEALED CHOICE') for i,t in enumerate(
 ['parts and assembly pass for the five unfilled filings ppa 14 15 16 17 18 in ppa-20 format filing parts list assembly drawing build detail',
  'template gap fix drawing list numeral cross check per filing parts list assembly drawing build detail filing',
  'standard cooling block deep thin fin pumped plate parts list assembly steps rack campus heat cool liquid fin',
  'hybrid fin plain thin fins plus one perforated supply return wall option mode fin heat cool liquid hole perforation'],1)]
NEWK_T3273U=list(NEWK_T3270U); _h={k for k,_,_ in NEWK_T3273U}
NEWK_T3273U+=[x for x in _X+_C if x[0] not in _h]
