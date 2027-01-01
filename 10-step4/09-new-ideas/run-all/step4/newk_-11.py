#  FULL EVERYTHING-SINCE-DAY-ONE run. selected all 6 SC--1..6 (, confirms the earlier 'per parent brief' marking) and all 8 SC--1..8 ( +  #8 Yes), with the extras.
from newk_t3264u import NEWK_T3264U
_A='the PICK  (adopted )'
_Pn=[
('PICK--1','vented half-pipe: tiny pinholes in the half-pipe / tunnel wall for cooling or speed without compromise (picked  "") path rail carrier heat cool vent tunnel pipe hole thin layer mats',_A),
('PICK--2','light-aimed hops: pilot beam measures hop speed and angle before release (picked  "") path carrier beam launch hop jump light ricochet',_A),
('PICK--3','pilot-beam feedback loop (picked  " ... ") light laser optic prism pilot beam lane path sense radio diode pin dimple',_A),
('PICK--4','clear-body gas/gel shell for the carrier (picked  " ... ") gel clear water light coat thin layer mats path carrier glass optic',_A),
('PICK--5','smooth-taper sausage neck latch (picked  " things like strips and big and small pieces ... even just using less space") latch valve neck chamber link strip size mats structure',_A),
('PICK--6','hex honeycomb baffle and optical diode window (picked  "6. Yes") light polar window baffle security optic hexagon honeycomb',_A),
('PICK--7','AR prism elbow, black walls, gel microlens dimples; applied to the others and filing updates listed (picked  "") light optic prism coat black wall dimple gel microlens filing',_A),
('PICK--8','fins: forced air, vent, and the fin ways (picked  +  "" ... "8. Yes.") fin heat cool cpu vent forced air immersion gel hex vertical',_A)]
_X=[
('HFARADAY1','Faraday optical-isolator diode in places, replacing the crossed-polarizer window ( "") light optic polar window isolator diode laser security',''),
('HPICK3258CONFIRM1','CONFIRMS that SC--1..6 are the picks ( answers 1-6 in the words; earlier marking "per parent brief" is now confirmed) rule light path',''),
('HRELAYFILL1','relay cans and everywhere including previous things:  ( 1 "") light optic coat clean gel filler can relay lane path mats thin layer',''),
('HCLEARCARRIER1','clear carriers pair with the relay cans ( ") light optic carrier clear coat gel path lane glass',''),
('HGYRO1','gyroscope, the thing that always stays upright, or whatever helps wobble ( 3 "") light beam jitter wobble stable gyro gimbal laser lane path',''),
('HPRISMFOCUS1','prism or just angles  ( 3) light optic prism focus spread beam angle lane laser',''),
('HCAPDOTS1','capsules with dots in them:  ( 4 "") capsule dots energy store pack carrier path cable cup',''),
('HDAMPCLEAN1','damper lining: maybe add cleaners; or the reuse loop; or both ( 5 "") damper heat reuse cleaner rail ricochet lining mats',''),
('HDAMPTYPES1','check the dampeners to see which type works best ( 5) damper noise dampener eddy viscoelastic foam lining mats ricochet',''),
('HLAYOUTROT1','light strip: try top bottom and sides, or rotating them from a + shape to x or other shapes to see best fits ( 6) light strip lane layout cross rotate duct path hybrid',''),
('HPINHOLE1','tiny pinholes help the cooling or speed without compromise ( new 1) vent heat cool hole thin layer pinhole half-pipe tunnel rail',''),
('HHOPCONFIG1','experiment with different options, shapes and configurations of the light-aimed hops ( new 2) hop jump launch catcher trough path carrier light',''),
('HPILOTFB1','pilot feedback: prism or reverse prism at one end, both, middle; tongue; diode pins; light lanes; dimples; pins in spots; report by radio or light ( new 3) light prism sense radio pin diode dimple tongue lane pilot',''),
('HCLEARGEL1','clear gels; for water or better-but-absorbing fills, thin coat or encase (also from the no-light case); hybrids and combos ( new 4) gel water clear coat thin layer encase mats light optic',''),
('HLATCHSIZE1','latch shapes, sizes, materials, strips, big and small pieces, anything that saves space ( new 5) latch valve strip size space neck mats structure',''),
('HAPPLYOTHERS1','prism elbows, black walls, gel dimples: apply to the others ( new 7 "This one could help the others") light optic prism black wall dimple gel coat heat',''),
('HFILINGUPD1','list which of the FILINGS could use improvement updates since all the new work ( new 7; content only, nothing filed; the and counsel call) security filing rule update',''),
('HFINWAY1','fins: the better way or options with a cpu or similar, found in the record - and applied ( new 8 +  8 Yes) fin heat cool cpu vent immersion gel hex vertical forced air',' / ')]
_C=[('CHOICE--%d'%i,'optional design choice SC--%d %s'%(i,t),'SEALED CHOICE') for i,t in enumerate(
 ['frequency-split stabilizer gyro pilot radio light beam jitter local loop','dot-count ledger capsule energy meter store light','lane edge snapped to carrier rows ceiling strip light layout','black perforated fin vent heat tunnel wall pinhole radiate','water-jacket light tube clear channel annular cooling loop','three-stage latch ladder: latch valve strip chamber cooling channel link gpu compute neck diverse pilot-operated vote seal'],1)]
NEWK_T3267U=list(NEWK_T3264U); _have={k for k,_,_ in NEWK_T3267U}
NEWK_T3267U+=[x for x in _Pn+_X+_C if x[0] not in _have]
