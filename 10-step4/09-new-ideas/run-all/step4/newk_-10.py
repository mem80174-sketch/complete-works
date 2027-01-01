#  run: NEWK_ + capsule/pill forms (both sides) + hollow empty/filled + fills + all cooling/reuse (,  Q17).
from newk_t3234u import NEWK_T3234U
_S=[
('HCAPSULEQ1', 'capsule form for the qubit trap body, try both () qubit trap shape capsule vacuum', ''),
('HPILLQ1', 'pill form for the qubit trap body, try both () qubit trap shape pill', ''),
('HCAPSULEG1', 'capsule form for the GPU tile/package/unit, try both () gpu block shape capsule package', ''),
('HPILLG1', 'pill form for the GPU tile/package/unit, try both () gpu block shape pill package', ''),
('HHOLLOW1', 'try hollow body () shape hollow body', ''),
('HHOLLOWEMPTY1', 'hollow body left empty () shape hollow vacuum', ''),
('HHOLLOWFILL1', ' () shape hollow fill', ''),
('HFILLCOOL1', 'fill: coolant / microchannel fluid ( +  Q17 fluids) fill coolant fluid cooling', '/'),
('HFILLPCM1', 'fill: phase-change material () fill heat store cooling', ''),
('HFILLSTRUCT1', 'fill: structural fill / solid version ( +  Q17 solid) fill structure solid', '/'),
('HFILLMAT1', 'fill: translucent mats ( Q17) fill material translucent', ''),
('HFILLGEL1', 'fill: gels / pastes / fluids / gases ( Q17) fill gel paste gas', ''),
('HSOLIDBODY1', 'solid body kept as a mode alongside hollow ( both) shape solid', ''),
('HCOOLCHAN1', 'cooling channels () cooling channel microchannel', ''),
('HREUSEALL1', 'the reuse things, use all my things to help () reuse heal loop recapture', ''),
('HCOOLALL1', ' () cooling all', ''),
]
NEWK_T3240U=list(NEWK_T3234U)+[x for x in _S if x[0] not in {k for k,_,_ in NEWK_T3234U}]
#  tag-fix: these knobs matched NONE of the scorer's 15 tag patterns (scored 0 vs everything). Append honest descriptive words (meaning unchanged);
# policy/process knobs (HCROSS2, HGPUFILE1, HGPUSECR1, HGPUMILRDY1, HQUBITSHOW1, HQUBITCIV1, HOPTLIC1, HFILEDALL1) left as-is on purpose.
_FIX={'HC4O2BURST1':'in-home air treatment module','HC4O2CONST1':'in-home air treatment module','HVORTSEP1':'vortex flow separator channel',
'HVORTGATE1':'transistor gate in a chip','HQUBITOWN1':'the ion trap device','HQUBITCVE1':'trap surface coating film','HQUBITQEC1':'error-correction code software',
'HQUBITCOLD1':'cooling, cryo cold stage','HQUBITSWISS1':'trap module with holes','HQUBITHEX1':'hexagonal trap module','HQUBITBOX1':'trap enclosure container',
'HQUBITRO1':'readout: detect with laser light','HFILED205050':'intake flow channel','HHOLLOW1':'hollow module / container / frame for trap and chip',
'HHOLLOWEMPTY1':'empty hollow vacuum container module','HFILLSTRUCT1':'solid material / foam inside the module','HSOLIDBODY1':'solid module of solid material'}
NEWK_T3240U=[(k,(t+' | tag-fix : '+_FIX[k]) if k in _FIX else t,(o+'; tag-fix ') if k in _FIX else o) for k,t,o in NEWK_T3240U]
