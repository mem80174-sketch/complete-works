#  run: NEWK_ + the 5 PICKED battery choices SC--1..5 (adopted-by-pick ) + the extras, every mode kept selectable, applied both ways.
from newk_t3240u import NEWK_T3240U
_A='adopted-by-pick '
_P=[
('HPICKSC1','dual-use chamber: hex-packed small H2 fuel tubes and battery cells sharing one PPA-16 chamber wall and coolant (SC--1) energy fuel battery hexagon chamber cooling',_A),
('HLINKINTER1','connect mode: interlocking / bonded shared wall between cells, tubes, modules ( extra) link structure module frame cooling',_A),
('HLINKLINK1','connect mode: linked / connecting in any way (keyed, clipped, TIM-linked) ( extra) link module frame cable',_A),
('HLINKADJ1','connect mode: just adjacent, dry contact ( extra) module frame heat',_A),
('HLINKGAPE1','connect mode: space between, left empty (air or vacuum gap) ( extra) module frame vacuum heat insulation',_A),
('HLINKGAPF1','connect mode: space between, filled (coolant, gel, TIM, runaway barrier) ( extra) gel material cooling module channel',_A),
('HPICKSC2','capped pocket buffer: <=0.2 % of pack energy, lithium-ion capacitor plus energy-design cells, auto-off for long pulses (SC--2) pocket battery power store',_A),
('HDIMPLE1','golf-ball style surface dimples here and anywhere they may help: drag, thermal, surface area ( extra) cooling channel heat surface material drag',_A),
('HDIMPLEOFF1','no dimples, smooth surface kept as a mode ( both) surface material',_A),
('HPICKSC3','hold-until-change reads: the light-read monitor reports only cells whose colour lane shifts; pairs claim 71 with HoldGate (SC--3) light sense lane battery cell',_A),
('HTRAFFIC1','traffic-light style staged hold / pause / go signalling, here and anywhere it may help ( extra) sense light lane security power cooling',_A),
('HTRAFFICOFF1','plain two-state hold/go kept as a mode ( both) sense lane',_A),
('HPICKSC4','one pack per super unit (SC--4) battery energy module rack',_A),
('HONEUNIT1','all-one-unit / smaller = pack much more in, with the same connecting options ( extra) thin module container rack energy link',_A),
('HPACKRACK1','one pack across the whole rack ( extra) rack battery module frame',_A),
('HPACKSTACK1','one pack across stacks ( extra) stack battery tower module',_A),
('HPACKWALL1','one pack in container / wall-building forms ( extra) container building battery structure frame',_A),
('HPACKFLOOD1','one pack in the flooded / gel-filled forms ( extra) gel immersion cooling battery fluid',_A),
('HPICKSC5','folded pack from the GPU-block fold with a heat x layers check (SC--5) battery heat stack thin',_A),
('HFOLDNON1','non-folded flat pack kept as a mode ( both) battery module',_A),
('HFOLDMIX1','folded and non-folded combined: areas / sections / all / hybrids ( extra) battery module heat stack hybrid',_A),
]
NEWK_T3243U=list(NEWK_T3240U)+[x for x in _P if x[0] not in {k for k,_,_ in NEWK_T3240U}]
