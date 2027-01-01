# registry of elements, quotes. Each quote: (spec,page,start,end[,layout])
import re
from lib import H,Q,logmsgs
from pg import pages

ORDER=['PPA-1','PPA-2','PPA-3','PPA-4','PPA-5','PPA-6','PPA-FS-A','PPA-FS-C','PPA-FS-D','PPA-FS-E','PPA-FS-F','PPA-FS-G','PPA-14','PPA-15','PPA-16','PPA-17','PPA-18','PPA-19','PPA-20A','PPA-20B','PPA-20C','PPA-20D','PN-3','PN-4','PN-6','PN-7','PN-8A','PN-8BC','PN-8D','PN-8E1','PN-8E2','PN-9A','PN-9B']
assert len(ORDER)==33

B='PPA-FS-B'
# element: id,title,words(list tids),fsb quotes list,claims str, others dict spec->list of (kind,page,start,end)
# kind: 'ON' = text on the same named parts/steps; 'REL' = related but different sentence (not the same thing)
E=[]
def el(id,title,words,claims,fsb,others,note=''):
    E.append(dict(id=id,title=title,words=words,claims=claims,fsb=fsb,others=others,note=note))

# ---- E01 cone
el('E01','Wide intake opening feeding a cone that tapers toward a throat',[''],'1, 2',
 [(1,'A wide intake','Delivery through the door is not assumed to be complete.'),(2,'1. (Independent','a path of the computing package.'),(2,'2. (Independent','into a path of the computing package.')],
 {'PPA-16':[('REL',12,'The energy door may be cone- or funnel-shaped','incorporated application 64/205,050.'),
            ('REL',22,'16. The system of claim 1, wherein the energy door','cone- or funnel-shaped.'),
            ('REL',2,'[0003] The paths, lanes','described below.')],
  'PPA-20B':[('ON',4,'840 Intake opening','Preferably a solid takeoff'),('ON',26,'1. A method of building an intake','release station.')],
  'PPA-17':[('REL',17,'At ends and joints, light is gathered','incorporated application 64/205,061.')],
 },
 'PPA-16 text says the energy door may be cone- or funnel-shaped; it does not describe an inner door, throat, or a wide opening as in FS-B. PPA-17 sentence is about light at joints, not an intake cone.')

# ---- E02 inner door / gate at throat
el('E02','Inner door or gate at the throat admitting flow to the takeoff',[''],'1, 2, 6',
 [(1,'An inner door or gate at the throat','joins a path of the package.'),(3,'6. The apparatus of claim 1','includes a gate.')],
 {'PPA-20B':[('ON',4,'844 Inner door At the throat','a converter or meter'),('ON',26,'1. A method of building an intake','release station.')],
  'PPA-16':[('REL',7,'[0017] Energy door means','incorporated applications.')],
  'PPA-20C':[('REL',37,'Superconducting segments 572 (FIG. 32) may be placed at the inner door 570','cold stage 574.')],
  'PPA-17':[('REL',20,'[0069] Superconducting segments 572','cold stage 574.'),('REL',17,'A splitting converter 370','puts the pieces back to normal.')],
  'PPA-FS-F':[('REL',1,'It may assign a more frequent value to a shorter path','short-path use of a rack frame.')],
  'PN-8D':[('REL',19,'8.22 Gate geometry','different shape, and also try many gates of different sizes (parallel gates), to see [#99]')],
 },
 'Specs quoted under REL name an inner door or a gate for a different purpose (superconducting segments at the inner door; converter before a gate; control-layer command; gate size lever). They do not describe the FS-B door-at-throat arrangement.')

# ---- E03 short takeoff preferably solid
el('E03','Short takeoff, preferably solid, from the inner door into a path of the package',[''],'1, 2, 5, 7',
 [(1,'to a short takeoff, preferably a solid takeoff','joins a path of the package.'),(3,'5. The apparatus of claim 1','solid takeoff.'),(3,'7. The apparatus of claim 1','short path of the package.')],
 {'PPA-20B':[('ON',4,'846 Short takeoff','Preferably a solid takeoff'),('ON',26,'1. A method of building an intake','release station.')],
  'PPA-FS-C':[('REL',6,'Clear or hollow pipes may serve as the solid short paths','multi-power incoming options.')],
  'PPA-FS-E':[('REL',5,'A semiconductor core that can ionize may be combined','assist conversion.')],
  'PPA-FS-G':[('REL',6,'[S01] Straight-through connection.','(FIG. 79).')],
  'PPA-16':[('REL',7,'32 shows short light and radio links','alongside solid connections.'),('REL',17,'a part can often be reached by a short, straight path 206','from the cable.')],
 },'REL quotes concern solid or short paths elsewhere in the system (pipes, straight-through run to the rack, short links); none says a short solid takeoff from an inner door.')

# ---- E04 store/path order
el('E04','inner>path>store or inner>store>path; straight to path where no store is needed',[''],'none (no FS-B claim or sentence uses a store at the door)',
 [],
 {'PPA-FS-D':[('REL',1,'A front buffer may be coupled between a tray or door and the store.','.'),('REL',2,'5. The apparatus of claim 1, further comprising a front buffer','door and the store.')],
  'PPA-16':[('REL',21,'2. The system of claim 1, wherein no separate store stage','the at least one part.')],
  'PPA-20B':[('REL',6,'886 Front buffer','Buffers ahead of the store')],
 },'FS-B spec text has no sentence about a store or the order of inner door, path and store.')

# ---- E05 partial delivery
el('E05','Delivery through the door not assumed complete / partial',[''],'13',
 [(1,'Delivery through the door','assumed to be complete.'),(3,'13. The method of claim 2','rather than complete.')],
 {'PPA-20B':[('ON',4,'844 Inner door At the throat','a converter or meter')]},'')

# ---- E06 index member load/index/release
el('E06','Index member among load, index and release stations; inner door aligned with load station; load-index-release method',[''],'3, 4, 11, 15, 17',
 [(1,'an index member is rotatable or indexable','which may be a conveyor.'),(2,'3. (Independent','from the release station.'),('2-3','4. (Independent','releasing at a release station to a catch.'),(3,'15. The apparatus of claim 3','the catch.')],
 {'PPA-20B':[('ON',4,'860 Index member','Rotating door'),('ON',26,'1. A method of building an intake','release station.')],
  'PPA-FS-F':[('REL',1,'It may assign a more frequent value to a shorter path','short-path use of a rack frame.'),('REL',2,'5. The system of claim 1, wherein the control layer is further configured to command a load, index','at an inner door.'),('REL',2,'coordinate an inner-door or indexing release','indexing release;')],
  'PN-8E2':[('REL',30,'6165 — Carousel tool caddy','~5-10% mass.')],
 },'PPA-FS-F quotes are about a control layer commanding the sequence at an inner door; they do not describe an index member, stations or a catch.')

# ---- E07 catch / conveyor
el('E07','Catch that may be a conveyor',[''],'3, 8, 12',
 [(1,'a release station that delivers to a catch, which may be a conveyor.','which may be a conveyor.'),(3,'8. The apparatus of claim 3','is a conveyor.'),(3,'12. The method of claim 4','on a conveyor.')],
 {'PPA-20B':[('ON',4,'868 Catch','Conveyor or other catch')],
  'PPA-FS-C':[('REL',2,'Public parallelism, packing, pin-impression','not the invention.')],
  'PPA-17':[('REL',31,'a cilia conveyor 794 of beating elements','toward a purge;')],
  'PN-8E1':[('REL',19,'4884 — the PL1 reframe','rifle-volleys + artillery model')],
 },'')

# ---- E08 pocketed wheel / rotating door
el('E08','Index member as a pocketed wheel; rotating door as an alternate',[''],'9, 10, 18',
 [(1,'A rotating door is an alternate to a pocketed wheel.','pocketed wheel.'),(3,'9. The apparatus of claim 3','at the stations.'),(3,'10. The apparatus of claim 3','a rotating door.'),(3,'18. The apparatus of claim 10','pocketed wheel.')],
 {'PPA-20B':[('ON',4,'860 Index member','Rotating door')],
  'PN-9A':[('REL',3,'Rooms with doors, each holding prisms','take several shapes (section 6.14)')],
  'PN-8E2':[('REL',30,'6165 — Carousel tool caddy','~5-10% mass.')],
 },'')

# ---- E09 holdgate / semi
el('E09','holdgate at the inner (door) and "semi" on the end (words only; neither word is in FS-B)',[''],'none',
 [],
 {'PPA-FS-A':[('REL',1,'First, a storage element holds a data value until an incoming bit differs','need not be fired.')],
  'PPA-17':[('REL',10,'[0018] Hold-until-change element','incorporated application 64/205,038.')],
  'PN-8A':[('REL',27,'The words: "Holdgate can help','(, )'),('REL',33,'HoldGate latch placement version 1','[HLATHGRX1; the chain version]')],
  'PN-8BC':[('REL',38,'5871 — all the latch forms together','HoldGate placements')],
  'PPA-20A':[('REL',21,'630 computing package base (HoldGate','beyond the sheet.')],
  'PN-8E1':[('REL',17,'4872 — HoldGate activity predicts','power/cooling needs'),('REL',34,'per-bit HoldGate at the receiving end','core light lanes')],
  'PN-9A':[('REL',11,'a holdgate 9276 (the hold-then-release gate of the incorporated applications)','at the room catch point 9277 (FIG. 18).'),('REL',17,'A light-trap room structure comprising','neighbouring room.')],
 },'The word holdgate (any case) is in PPA-17, PN-8A, PN-8BC, PN-8E1, PN-9A text, and PPA-20A p21 as a table label. None of the quoted sentences places a holdgate at an inner door. "Semi" (as in ) is in no other spec: the only hit for the string is "semi-enclosed" in PN-8A p2 (cable tray).')

# ---- E10 combos
el('E10','Same inner door used by cone intake and indexing apparatus; intake at a tray or rack; system with rack, tray, package',[],'11, 14, 16, 17',
 [(1,'The same inner door may serve both','holds the package.'),(3,'14. The apparatus of claim 1','holds the computing package.'),(3,'16. A computing system comprising','claim 3.')],
 {'PPA-20B':[('ON',4,'Mount cone 842 behind opening 840','release, catch.')],
  'PPA-FS-F':[('REL',1,'It may assign a more frequent value to a shorter path','short-path use of a rack frame.')],
  'PPA-17':[('REL',2,'The computing package, trays, towers','embodiments below.')],
 },'')

# ---- E11 #157
el('E11','#157 selectable-ratio mechanism (gears of different sizes, chain, main/crank gear, shifter/throttle) coupled to the index member',['',''],'19, 20, 24',
 [(1,'a selectable-ratio mechanism','to the index member;'),(3,'19. The apparatus of claim 3','efficiency result.'),(3,'20. The method of claim 4','efficiency result.')],
 {'PPA-20B':[('ON',4,'Further parts, unnumbered: a selectable-ratio mechanism','shifter or throttle);'),('ON',7,'Further commanded parts, unnumbered (084 FIG. 78)','a regulator;')],
  'PPA-FS-F':[('ON',1,'It may also command, as combinations in this system only','a regulator that throttles, pauses, or regulates flow;'),('ON',3,'18. The system of claim 1, further comprising a selectable-ratio','bicycle drivetrain standing alone.'),('ON',3,'20. The controller of claim 3','public regulator standing alone.'),('ON',2,'Public schedulers, bicycle drivetrains','not the invention.')],
  'PN-8D':[('ON',27,'8.33 Bicycle-drivetrain-inspired selectable-ratio mechanism','[#157]'),('ON',27,'Bicycle-drivetrain-inspired selectable-ratio mechanism: spokes, multiple lined-up gears of different sizes, chain(s), a main/crank gear, and a gear-shifter/throttle. Reference numerals','are shown in FIG. 33.')],
  'PPA-14':[('REL',6,'clock-and-gear arrangements','may be used,')],
  'PPA-17':[('REL',5,'A master pulsed source feeds equal-length radial spokes','for the clock.')],
 },'PPA-14 and PPA-17 sentences are about key arrangements and clock spokes, not a bicycle-style gear/chain/shifter mechanism.')

# ---- E12 #160 pins / sand
el('E12','#160 reconfigurable displacement array of pins or displaceable granular medium (pin-screen / sand-screen)',[''],'21, 24',
 [(1,'a reconfigurable displacement array of','which stations are used;'),(3,'21. The apparatus of claim 3','sand-drawing screen standing alone.')],
 {'PPA-20B':[('ON',4,'a reconfigurable displacement array of pins','which stations are used;')],
  'PPA-FS-C':[('ON','1-2','a reconfigurable displacement array of pins','which lanes or nodes are used;'),('ON',2,'Public parallelism, packing, pin-impression','not the invention.'),('ON',4,'24. The path system of claim 2','screen standing alone.')],
  'PPA-FS-F':[('ON',1,'a reconfigurable displacement array of pins','that changes what is used.'),('ON',4,'22. The system of claim 1, further comprising a reconfigurable','screen standing alone.')],
  'PPA-19':[('REL',12,'[0065] Hands and end effectors 188 include: a granular jamming gripper','irregular items;')],
  'PN-8D':[('REL',43,'.','shake the worst.')],
 },'PPA-19 (gripper) and PN-8D (vibration composite) mention granular or sand material for different uses.')

# ---- E13 #161 levitation
el('E13','#161 magnetic or diamagnetic levitation support (floating on magnets)',[''],'22, 24',
 [(1,'a magnetic or diamagnetic levitation support','free-energy support;'),('3-4','22. The apparatus of claim 3','over-unity result.')],
 {'PPA-20B':[('ON',4,'a magnetic or diamagnetic levitation support for member 860','contact loss;'),('ON',6,'A magnetic or diamagnetic levitation support may carry','placed element.'),('ON',7,'Further commanded parts, unnumbered (084 FIG. 78)','a regulator; a levitation support;')],
  'PPA-FS-E':[('ON','1-2','and a magnetic or diamagnetic levitation support for a tray, package, or','free-energy support.'),('ON',3,'23. The computing rack of claim 4','over-unity result.'),('ON',4,'24. The computing package of claim 2','over-unity result.')],
  'PPA-FS-F':[('ON',1,'a magnetic or diamagnetic levitation support;','that changes what is used.'),('ON',3,'21. The system of claim 1, further comprising a magnetic','without claiming public')],
  'PPA-FS-C':[('REL',8,'Like-charge repulsion, magnetic levitation','(FIG. 81).')],
  'PPA-16':[('REL',10,'Passive charge or magnetic lift alone','remain the hold and the charge assist is optional.')],
  'PN-8D':[('REL',39,'The words: "','meglev one on the other."')],
  'PN-8E1':[('REL',29,'4939 — Degauss-style decaying-field reset','magnet-based parts (C4).')],
 },'REL quotes: FS-C names magnetic levitation as an exclusion; PPA-16 describes charge or magnetic lift as an optional assist on a carrier; PN-8D quotes the words about cars floating on a path; PN-8E1 mentions magnet-float steering. None of those is a levitation support for an index member or catch.')

# ---- E14 #162 hub
el('E14','#162 central circulation hub (octagon as example), rotation or field-driven circulation, exit onto sized straight pathways',[''],'23, 24',
 [('1-2','a central circulation hub','sized straight pathways toward the short takeoff.'),(2,'Field-driven circulation applies energy','does not create energy.'),(4,'23. The apparatus of claim 1','creates energy.')],
 {'PPA-20B':[('ON',4,'a central circulation hub of a selected shape','toward takeoff 846;')],
  'PPA-FS-C':[('ON',2,'and a central circulation hub of a selected shape','Circulation does not create energy.'),('ON',4,'25. The branching path system of claim 3','creates energy.'),('ON',4,'26. The method of claim 4','creates energy.')],
  'PN-8D':[('ON',25,'#162 Central circulate-and-exit pathway hub: an octagon or whatever size or shape is','(filed: PPA-FS-B)')],
 },'PN-8D p25 is a one-line label naming #162 and "filed: PPA-FS-B"; the hub is not described there.')

# ---- E15 open side
el('E15',' / feeder paths connected',[''],'25',
 [(5,'[S01] Open side and regulator.','(FIG. 73).'),(5,'FIG. 73 shows a fully open intake side','shaped type-entry spots.'),(5,'25. The apparatus of claim 1','admission.')],
 {'PPA-20B':[('ON',4,'840 Intake opening','Opening or door')],
  'PPA-FS-C':[('REL',6,'A straight road of several big and small lanes','used only in jams.'),('REL',1,'a wider or open lane,','branching from a trunk')],
  'PPA-FS-G':[('REL',6,'[S01] Straight-through connection.','(FIG. 79).')],
 },'')

# ---- E16 regulator / fuse box at inner door
el('E16','Inner-door regulator or fuse box',[''],'25',
 [(5,'[S01] Open side and regulator.','(FIG. 73).'),(5,'25. The apparatus of claim 1','admission.')],
 {'PPA-20B':[('ON',4,'844 Inner door At the throat','a converter or meter')],
  'PPA-FS-F':[('REL',1,'It may also command, as combinations in this system only','a regulator that throttles, pauses, or regulates flow;'),('REL',3,'20. The controller of claim 3','public regulator standing alone.')],
  'PPA-16':[('REL',14,'The control layer may (FIG. 25): regulate what enters through the energy door (300);','steady (302);')],
  'PPA-17':[('REL',22,'Pocket boosts and regulators along the path','extend a release briefly.')],
 },'')

# ---- E17 push-button fuse box
el('E17','Fuse box with buttons not switches (push-button)',[''],'26',
 [(5,'The fuse box may use buttons instead of switches (FIG. 73).','(FIG. 73).'),(5,'26. The apparatus of claim 25','rather than switches.')],
 {'PPA-20B':[('ON',4,'844 Inner door At the throat','a converter or meter')],
  'PN-8E1':[('ON',10,'4838 — Spark plug and igniter','(, )',True)],
 },'PN-8E1 p10 quotes  words; it does not describe a push-button fuse box at an inner door.')

# ---- E18 converter or meter
el('E18','Converter or meter at the inner door, on the paths, or wherever it helps',[''],'27',
 [(5,'[S02] Measuring and sorting at the door.','right form.'),(5,'27. The apparatus of claim 1','at the inner door.')],
 {'PPA-20B':[('ON',4,'844 Inner door At the throat','a converter or meter'),('ON',4,'add the optional ratio mechanism','hub and meter.')],
  'PPA-17':[('REL',17,'A splitting converter 370','puts the pieces back to normal.')],
  'PN-8D':[('REL',17,'The words: "','either side if gate."')],
  'PPA-FS-A':[('REL',5,'Generic components named below','known standing alone;')],
  'PPA-FS-C':[('REL',5,'Generic components named below','known standing alone;')],
  'PPA-FS-D':[('REL',4,'Generic components named below','known standing alone;')],
  'PPA-FS-E':[('REL',5,'Generic components named below','known standing alone;')],
  'PPA-FS-F':[('REL',5,'Generic components named below','known standing alone;'),('REL',5,'[S02] Serializer and converter control.','jitter.')],
  'PPA-FS-G':[('REL',6,'Generic components named below','known standing alone;')],
 },'The FS-A, C, D, E, F, G quotes are the supplement preamble that lists meters among generic components; they do not describe a meter at an inner door.')

# ---- E19 entry spots
el('E19','Shaped entry spots admitting only a designated type; portion not admitted is converted',[''],'28',
 [(5,'Shaped entry spots may admit only a designated type','right form.'),(6,'28. The apparatus of claim 1','is converted.')],
 {'PPA-20B':[('ON',4,'and shaped entry spots at door 844','designated type.')],
  'PPA-15':[('REL',5,'FIG. 5 — One-way black-hole entry-only gates that admit only bad-marked items','from wherever and whenever the bad appears.')],
 },'PPA-15 sentence concerns security gates that admit only bad-marked items (software containment).')

# ---- E20 prism / optics converter
el('E20',':  combination',[''],'none (FS-B supplement preamble lists prisms and lenses as generic components; no prism converter sentence)',
 [(5,'Generic components named below','known standing alone;')],
 {'PPA-FS-A':[('ON',6,'conversion. A prism converter, an optics-and-lenses converter','are further alternatives.')],
  'PPA-17':[('ON',17,'In an optical form, a prism converter 376','recombined beam.')],
  'PPA-20C':[('ON',35,'In an optical form, a prism converter 376','smaller colors.')],
  'PN-8A':[('REL',28,'Solar cells in night-vision goggles, cams, or systems, with a prism or reverse-prism converter','recreate daylight vision.')],
 },'PN-8A quote is a prism converter used with solar cells in night-vision goggles.')

# ---- E21 thin pins
el('E21',': station thin pins that conduct or redirect energy to measure and send the right amounts faster',[''],'none',
 [],
 {'PPA-FS-A':[('ON',6,'Stationed thin pins of conducting or energy-redirecting material','amounts faster.')],
  'PN-8BC':[('REL',35,'','radio back or light or something."')],
 },'PN-8BC quote is  words about pins in certain spots with dampeners.')

# ---- E22 bits as light/wave/photodiodes; diodes in all combos
el('E22',': ; diodes in all combinations',['',''],'none (FS-B preamble lists diodes as generic components)',
 [(5,'Generic components named below','known standing alone;')],
 {'PPA-FS-A':[('ON',6,'[S06] Endpoint stages.','faster.'),('ON',7,'34. The computing package of claim 4, further comprising a C-shaped','lined with diodes.')],
  'PN-8D':[('ON',34,'8.41 Inputs ','(, )'),('ON',35,'8.43 A C-shape lined with diodes','(, )')],
  'PPA-17':[('REL',10,'[0019] Detector includes photodiodes','lightto-electric converters.')],
 },'PPA-17 quote is a definition of detector.')

# ---- E23 foam / gel for converting
el('E23',': special foam and/or gel serving the converting',[''],'none',
 [],
 {'PPA-FS-A':[('ON',6,'As further alternatives in the conversion stage','a special foam or gel;')],
  'PPA-FS-E':[('ON',5,'A special foam or gel, or a tiny additive or coating','assist conversion.')],
  'PPA-17':[('REL',18,'Foams, gels, and coupling media may cushion','change the form of a signal.')],
 },'PPA-17 states that foams, gels and coupling media do not by themselves change the form of a signal.')

# ---- E24 analog less / improved
el('E24',': analog needs to go / using less analog / improved or new analog',[''],'none',
 [],
 {'PPA-17':[('ON',4,'reduce, rather than claim to eliminate, the analog front of a converter;','second law of thermodynamics.'),('ON',18,'The analog front 396 is kept as small as possible','It is not described as eliminated.')],
  'PPA-20C':[('ON',35,'analog front 396 is kept as small as possible','with a minimal electronic stage.')],
  'PN-8D':[('ON',34,'8.42 After seeing that analog cannot simply be removed','(, )')],
  'PPA-FS-A':[('ON',6,'piano-key-and-string principles for a faster, more robust analog stage','analog stage;')],
 },'')

# ---- E25  switches/piano/sparkplug/vehicle mechanics/filaments
el('E25',': tiny wall-type switches; filaments anywhere; analog on switches or piano keys and strings; sparkplug and igniter; vehicle mechanics',[''],'none (FS-B preamble lists switches as generic components; no other  sentence)',
 [(5,'Generic components named below','known standing alone;')],
 {'PPA-FS-A':[('ON',6,'As further alternatives in the conversion stage: switches, including tiny wall-switch-like','vehicle-mechanics principles; filaments;')],
  'PN-8D':[('ON',36,'8.44 Better, faster, more robust analog built on switches','(, )'),('ON',37,'8.45 Vehicle mechanics, concepts, and principles applied across everything','(, )'),('ON',9,'8.7 Ionization, electrolysis, filaments','(, )')],
  'PN-8E1':[('ON',10,'4837 — Analog on switches / piano keys and strings (#228)','CC-PIANO; the chain version]'),('ON',10,'4838 — Spark plug and igniter','CC-SPARK; the chain version]')],
  'PPA-17':[('REL',3,'piezoelectric and ferrocerium igniters','spark-emission spectroscopy;')],
 },'PPA-17 quote lists igniters in a survey of known devices.')

# ---- E26 best mats
el('E26',': "include best mats for all"',[''],'none',
 [],
 {'PN-8D':[('ON',27,'The words: "Put anywhere with anything.','(, )')]},
 'Other specs use the word mat(s) for other things (PN-7 protective mat set in a vault; PN-8A hard outer mats; PN-8BC "better mats for the spider family" and others); none is a mat for the gear mechanism.')

# ---- E27 combinations-in-this-system-only language
el('E27','Fold-in wording: further embodiments only as combinations in this system, public mechanism standing alone not the invention',[''],'24',
 [(1,'Further embodiments The intake and indexing apparatus may further include, as combinations in this system only','Further embodiments The intake and indexing apparatus may further include, as combinations in this system only'),(4,'24. The system of claim 16','standing alone.')],
 {'PPA-FS-C':[('ON',1,'The path system may further include, as combinations in this system only','without a measured path-capacity result;')],
  'PPA-FS-F':[('ON',1,'It may also command, as combinations in this system only','a regulator that throttles, pauses, or regulates flow;')],
  'PPA-FS-E':[('ON',1,'The function-placed package and the functional rack frame may further include, as combinations in this system only','without a measured capacity result;')],
 },'')
