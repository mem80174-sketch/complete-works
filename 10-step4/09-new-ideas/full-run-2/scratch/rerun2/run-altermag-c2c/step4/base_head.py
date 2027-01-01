# Full super combine : all 315 master rows + §2 materials + MS register + all registered knobs + 25 picks + HSYLCTL1
# + trade secrets / nuclear as private pointers (named only) + PUBLIC enablers; all x all, both ways; old vs new; skipped cycled back.
import re,json,math,collections,glob,sys
import numpy as np
import sys; sys.path.insert(0,'repo-path/legal/09-new-ideas/STEP4-SIM-LIBRARY'); from step4_loader import load  # shared loader ( fix)
import sys as _sysreg; _sysreg.path.insert(0,'repo-path/legal/09-new-ideas/run-all-/step4')
from registry import knobs,NEW,PUB
R='repo-path/legal/09-new-ideas/full-run-/scratch/rerun2/run-altermag-c2c-/step4/'
G='repo-path/legal/'
MT=open(G+'INVENTIONS-MASTER.md').read
pre,rest=MT.split('## 2. The 11 sweep items',1); sec2,post=rest.split('## 3.',1)
rows={}
for l in (pre+'## 3.'+post).split('\n'):
    m=re.match(r'^\| *(\d+) *\|([^|]*)\|([^|]*)\|',l)
    if m and int(m.group(1)) not in rows: rows[int(m.group(1))]=(m.group(2).strip,m.group(3).strip,l)
assert sorted(rows)==list(range(1,max(rows)+1)), [i for i in range(1,max(rows)+1) if i not in rows]  # rows grow (#325-#327)
S2={}
for l in sec2.split('\n'):
    m=re.match(r'^\| *(\d+) *\|([^|]*)\|',l)
    if m and int(m.group(1)) not in S2: S2[int(m.group(1))]=m.group(2).strip
SEALROWS={43,303,304}; TSROWS={30,296,297,298,299}|set(range(306,316))
K=knobs; M=load
TSP=json.load(open(G+'trade-secrets-private/STEP4-MASTER-INGEST-PRIVATE-POINTERS-2026-11-21.json'))
ts_heads=TSP.get('trade_secret_catalog_section_headings_only',[]) or list(range(14))
PICKS={}
for l in open(G+'09-new-ideas/supermax-step4-/sealed/OPTIONAL-DESIGN-SUGGESTIONS-.md'):
    m=re.match(r'^(\d+)\. (.*?) — picked (t\d+(?:u|s\d+)) \(the\)',l) or re.match(r'^(\d+)\. (.*?)\s*—?\s*\(?picked (t\d+u)',l)
    if m: PICKS[int(m.group(1))]=(m.group(2),m.group(3))
EXP=set(range(1,28))|{29,30,31,32,33}|set(range(40,119)); assert set(PICKS)==EXP,(set(PICKS)^EXP)
# #119-#128 PICKED = the (card  "Yes to all, #119–#128"); lines lack the per-line 'picked' tag, so read them from the numbered list
for l in open(G+'09-new-ideas/supermax-step4-/sealed/OPTIONAL-DESIGN-SUGGESTIONS-.md'):
    m=re.match(r'^(1(?:19|2[0-8]))\. (.*)',l)
    if m: PICKS[int(m.group(1))]=(m.group(2),'-card')
assert set(range(119,129))<=set(PICKS)
# #129-#136 PICKED = the (card  "Yes to all, #129–#136")
for l in open(G+'09-new-ideas/supermax-step4-/sealed/OPTIONAL-DESIGN-SUGGESTIONS-.md'):
    m=re.match(r'^(129|13[0-6])\. (.*)',l)
    if m: PICKS[int(m.group(1))]=(m.group(2),'-card-6:13PM')
assert set(range(129,137))<=set(PICKS)
# #137-#147 PICKED = the (card  "Yes to all, #137–#147")
for l in open(G+'09-new-ideas/supermax-step4-/sealed/OPTIONAL-DESIGN-SUGGESTIONS-.md'):
    m=re.match(r'^(13[7-9]|14[0-7])\. (.*)',l)
    if m: PICKS[int(m.group(1))]=(m.group(2),'-card-6:17PM')
assert set(range(137,148))<=set(PICKS)
# #148-#158 PICKED = the (card  "Yes to all, #148–#158")
for l in open(G+'09-new-ideas/supermax-step4-/sealed/OPTIONAL-DESIGN-SUGGESTIONS-.md'):
    m=re.match(r'^(14[89]|15[0-8])\. (.*)',l)
    if m: PICKS[int(m.group(1))]=(m.group(2),'-card-6:36PM')
# #159-#167 PICKED = the (card  ""); #131 oversizing dropped
for l in open(G+'09-new-ideas/supermax-step4-/sealed/OPTIONAL-DESIGN-SUGGESTIONS-.md'):
    m=re.match(r'^(159|16[0-9])\. (.*)',l)
    if m: PICKS[int(m.group(1))]=(m.group(2),'-card-7:26PM')
    if l.startswith('131. ') and 131 in PICKS: PICKS[131]=(l[5:].strip,PICKS[131][1])
# #170-#177 PICKED = the (card   "Yes to all, #170–#177")
for l in open(G+'09-new-ideas/supermax-step4-/sealed/OPTIONAL-DESIGN-SUGGESTIONS-.md'):
    m=re.match(r'^(17[0-7])\. (.*)',l)
    if m: PICKS[int(m.group(1))]=(m.group(2),'-card-8:25PM')
assert set(range(148,178))<=set(PICKS)
# #178 PICKED = the ( both (a)/(b) switchable;  default (a) all printers); #179 PICKED = the for C only ()
for l in open(G+'09-new-ideas/supermax-step4-/sealed/OPTIONAL-DESIGN-SUGGESTIONS-.md'):
    m=re.match(r'^(17[89])\. (.*)',l)
    if m: PICKS[int(m.group(1))]=(m.group(2),'//')
assert set(range(148,180))<=set(PICKS)
# #180-#190 PICKED = the (  "180-190 yes. Include all this")
for l in open(G+'09-new-ideas/supermax-step4-/sealed/OPTIONAL-DESIGN-SUGGESTIONS-.md'):
    m=re.match(r'^(18\d|190)\. (.*)',l)
    if m: PICKS[int(m.group(1))]=(m.group(2),'')
assert set(range(148,191))<=set(PICKS)
CHOICES={}
for l in open(G+'09-new-ideas/supermax-step4-/sealed/OPTIONAL-DESIGN-SUGGESTIONS-.md'):# open(G+'09-new-ideas/supermax-step4-/sealed/OPTIONAL-DESIGN-SUGGESTIONS-.md'):
    m=re.match(r'^(18\d|190)\. (.*)',l)
    if m: CHOICES[int(m.group(1))]=m.group(2)
CHOICES={}
for l in open(G+'09-new-ideas/supermax-step4-/sealed/OPTIONAL-DESIGN-SUGGESTIONS-.md'):
    m=re.match(r'^(19[1-5])\. (.*)',l)
    if m: CHOICES[int(m.group(1))]=m.group(2)
assert set(CHOICES)==set(range(191,196)),sorted(CHOICES)
# //: #191-#200 PICKED = the; open choices now #201-#217 + new #218-#235 (-)
for c,t in list(CHOICES.items): PICKS[c]=(t,'')
CHOICES={}
for l in open(G+'09-new-ideas/supermax-step4-/sealed/OPTIONAL-DESIGN-SUGGESTIONS-.md'):
    m=re.match(r'^(19[6-9]|200|2[0-4]\d|25\d|26[0-8])\.? (?:\(rev\. \)\. )?(?:APPLIED: )?(.*)',l)
    if not m: continue
    k=int(m.group(1))
    if 196<=k<=200: PICKS.setdefault(k,(m.group(2),'/'))
    elif 218<=k<=246: PICKS.setdefault(k,(m.group(2),'/ (all options kept, )'))
    elif 201<=k<=217: PICKS.setdefault(k,(m.group(2),' (origin -; all options kept)'))
    elif 251<=k<=252: PICKS.setdefault(k,(m.group(2),' (origin )'))
    elif 253<=k<=260: PICKS.setdefault(k,(m.group(2),' (origin )'))
    elif k==261: PICKS.setdefault(k,(m.group(2),' (origin )'))
    elif 262<=k<=268: PICKS.setdefault(k,(m.group(2),' (origin )'))
    elif 248<=k<=250: PICKS.setdefault(k,(m.group(2),' "Do all fixes"'))
    elif k==247: continue
    else: CHOICES.setdefault(k,m.group(2))
# #247 = the () mantis shrimp; not an optional choice
PICKS[247]=('mantis-shrimp form: spring-latch high-speed strike arm (bullet punch) plus cavitation second hit; breaking demolition cleaning stunning; all sizes C/M/P','')
assert set(range(191,201))<=set(PICKS) and set(range(218,251))<=set(PICKS) and set(CHOICES)==set and set(range(196,269))<=set(PICKS),(sorted(set(range(218,251))-set(PICKS)),sorted(CHOICES))

items=[]
for n,(t,o,_) in sorted(rows.items):
    if n in SEALROWS: items.append(('INV%03d'%n,'sealed pointer (named only) security','SEALED',n>=295)); continue
    if n in TSROWS: items.append(('INV%03d'%n,'trade secret (private pointer, named only) mats making thin '+('heat energy' if n in (30,) else ''),'TRADE SECRET',n>=295)); continue
    items.append(('INV%03d'%n,t,o,n>=295))
for i,t in sorted(S2.items): items.append(('S2-%02d'%i,t+' material mats','§2 materials',i>=12))
for i in range(1,44): items.append(('MS-%02d'%i,'materials/secrets/making register pointer mats making','MS register',True))
for k,(d,s) in sorted(K.items): items.append((k,d,s,False))
for k,row,t,v,e,lane,pf in NEW:
    if k=='HSYLCTL1': continue
    ctx=' hexagon chassis spider factory robot arm omni build drive' if k.startswith('HHEX') else ''
    items.append((k,t+' '+v+ctx,'the '+e,True))
items.append(('HSYLCTL1','Syldrun control layer control timing scheduling routing safety security compute energy heat path observer asks first undo','',False))
for i,_ in enumerate(ts_heads): items.append(('TS-OLD%02d'%(i+1),'trade secret making method (private pointer) mats making','private pointer',False))
for x in ['MC1','MC2','LY1','TR1','ST1']: items.append(('TS-'+x,'trade secret making method (private pointer) mats making thin','private pointer ',True))
items.append(('NUC-PTR','nuclear track (private, conceptual pointer) energy heat','private pointer',False))
for p,(t,tid) in sorted(PICKS.items):
    txt=t if p not in (1,2,3,4) else 'sealed making-step pick (named only) mats making thin'
    ctx={5:' observer asks first undo control layer',17:' observer asks first undo control layer security',18:' observer asks first undo control layer security',19:' spider factory robot leg drive trailer park level lock',
         20:' cable path energy power',47:' tsunami wall structure stone protect',48:' tsunami wall structure pile anchor',49:' tsunami wall structure path gap control',50:' vacuum seal getter electron beam space secur',51:' vacuum emitter cartridge swap replace electron beam',52:' tsunami wall sensor scour detect warn syldrun control',53:' tsunami gate rise fast air buoyant',54:' tsunami vortex pile belt sensor',55:' tsunami gate stored energy power store',56:' tsunami gate self-check maintenance syldrun',57:' see-through camera display prism vehicle',58:' clear panel canopy drone transparent material',59:' flameless electric multi-motor drone fuel cell hybrid syldrun reroute',60:' waste heat reuse recapture syldrun',61:' camera display skin pixel light',62:' spider leg wheel quick coupler kit syldrun',63:' spider arm mat lay ground',64:' spider float raft water hexagon',65:' space water tank shield hexagon',66:' space arm grab hexagon',67:' space spin ring hexagon',68:' space propulsion swap electric chemical energy',69:' hybrid fuel cell battery energy power sizing',70:' spider spare section redundancy syldrun',71:' water bow curved wave drag',72:' climate pack heat cool energy waste heat',170:' hexagon stack chip rack honeycomb packing memory hbm cooling',171:' cooling chip stack channel heat hbm memory thin',172:' stack pyramid heat cooling chip hbm memory',173:' capsule chip thin stack cooling hbm memory shape',174:' factory build print spider speed cost pour steel hive carrier',175:' switchoff safety gear lock energy store fail-safe kill',176:' switchoff safety gear lock dual channel power feedstock kill',177:' filing ppa factory safety switchoff trade secret counsel'}.get(p,' spider factory robot arm leg build drive trailer' if 6<=p<=16 else (' tsunami hurricane storm surge gate wind cool energy protect syldrun' if 85<=p<=94 else (' spider builder leg extend climb swarm hive size family resupply' if 95<=p<=101 else (' tsunami hurricane storm gate surge wind cool pile belt beam sensor license' if 102<=p<=110 else (' spider attach coupler universal all-purpose head garbage sort underwater forestry mining rescue' if 111<=p<=118 else '')))))
    ctx=ctx or (' spider robot arm leg claw tail module structure quick coupler' if 218<=p<=235 or p in (247,248,250) else (' syldrun bait security trace door marker control' if 236<=p<=246 else (' vehicle trailer split body interlock latch safety' if p in (249,201,202,203,204,205,206,207,208,209,217,251,252) else (' repair module material heal syldrun spare' if 253<=p<=261 else (' hbm gpu chip stack die cooling material' if 262<=p<=268 else (' space solar beam water food energy' if 210<=p<=216 else ''))))))
    items.append(('PICK%02d'%p,txt+ctx,'the picked '+tid,True))
NEWK=[('HTSU1','tsunami stop bounce-back energy device underwater partly above offshore wall reflect harvest power store (row #316)',''),
('HTSUION1','ionizing the wave water ( knob) energy',''),('HTSUPOL1','reverse polar / polarization on the wave () magnet field',''),
('HTSUPIL1','multiple pillar rows or columns along shorelines, heights and shapes; extra energy to cities via undersea cables or waves () structure path',''),
('HTSUDIS1','disperse in any direction including up into the air () energy',''),('HTSUBOND1','breaking electrons and bonds, thinning, stretching, taking and using, magnetic move () thin stretch magnet',''),
('HCMPORDER1','tiers always ordered C then M then P () control rule',''),('HMISUSE1','keep things out of military/government hands that could do more than they should; misuse flags () security',''),
('HOPTIONS1','always give options () control',''),('HSENSGATE1','acoustic sensors that track ships/subs/marine animals and the harbor gate restored to Commercial as safety () sense security',''),
('HENOPT1','buyer energy options: solar fold-out/site array/roof, small wind, grid/shore/MCS, swap sections, HVO/diesel, LNG, methanol, H2, ammonia, batteries, hybrids (/) energy solar fuel battery','/')]
NEWK+=[('HTSUFAN1','large fans blowing on the wave () energy air path',''),('HTSUSUC1','suction pulling water out of the wave () energy pump path',''),
('HTSUFANSUC1','fans and suction both together () energy pump path',''),('HTSUVORT1','making vortexes to break the wave () structure energy path',''),
('HTSUCW1','counter wave sent against the incoming wave () energy wave reverse',''),('HTSUWHOLE1','test as one whole combined unit () structure power control',''),('HTSULINK1','separate units attached or linked for power reasons () power cable path',''),
('HTSUMIX1','mix of whole and attached units () structure power',''),('HTSUMAINT1','maintenance checks self-checks () sensor control safety',''),
('HTSUREROUTE1','if things fail syldrun reroutes and so on () syldrun control routing safety',''),('HTSUREDUN1','redundancy is good N N+1 2N () safety control power',''),
('HTSURISE1','proper sized large object of proper shape that rises out of the water to break it, sizes and shapes () structure wall gate protect','')]
NEWK+=[('HSTL317','see-thru jets planes drones anything new way of making them from the things () structure material transparent light optic',''),
('HSTLCLR1','see thru / transparent airframe panels canopies floors small drones () material transparent glass light',''),
('HSTLPRISM1','prism tech routing light around the craft, coated prisms mirrors () prism optic light reflect',''),
('HSTLCAM1','; camera + display adaptive skin () camera display pixel light sense',''),
('HSTLENG1','new type of engine that does not rely on fuel that burns and makes flames; electric motor fuel cell battery hybrid () energy power battery motor heat cool',''),
('HSTLHEAT1','heat gone or mostly: low-temperature drive, waste-heat reuse via stores and Syldrun routing () heat cool store recapture syldrun control',''),
('SEAL-SC','sealed line S-C military signature pieces (private pointer, named only) security','SEALED '),
('HTIERSEC1','keep it all C M P; advanced or dangerous M stuff kept in secrets; own factory release path () security control rule',''),
('HTIERGRADE1','; exceptions by the choice () control rule','')]
NEWK+=[('HSPYKIT1','quick attachments for spidey so it is all terrain: kits on legs/wheels, quick coupler swap () spider factory robot leg drive build',''),
('HSPYOCEAN1','ocean / sea version: pontoons flotation amphibious, joined hex raft, sea state limits () water float wave structure',''),
('HSPYSWAMP1','swamp and mud: wide pads, self-laid mats, tracks, ground pressure () leg drive ground',''),
('HSPYSNOW1','snow: skis, grouser tracks () leg drive cold',''),
('HSPYSLOPE1','inclines, bad rocks and mountains: outriggers, levelling, rock feet, winch/anchor () leg drive structure',''),
('HSPYOBST1',': step, gap, bridging with joined sections, trunk arm clears debris () leg arm build',''),
('HSPYCLIM1','all climates -50 to +55 C, dust, arctic, tropical humidity, salt, altitude; heating/cooling loads () heat cool energy',''),
('HSPYSPACE1','space version of spidey, modules detach and reconnect like the land and sea versions () space structure dock',''),
('HSPYOUTLAW1','Outlaw Star-style spaceship with grappler arms, as one example only (/) arm space grab',''),
('HSPYSHAPES1','try all designs from everything on record and anything allowed for use; best design shape (/) structure shape hexagon prism',''),
('HSPYDETACH1',' () split rejoin dock syldrun',''),
('HHYB5961','hybrid engines "61km since it has both" = #59 flameless multi-motor craft + H2 fuel-cell range extender + battery, with #61 (; confirmed ) energy battery fuel cell motor','/'),
('HMILREADY1','include all military things, ; time-pressure plan () security rule',''),
('SEAL-SD','sealed line S-D military spidey variants (private pointer, named only) security','SEALED '),
('HMILPOL2','try best not to sell important things to military and gov; gain standing first; only move forward on things other countries have if it saves lives of our troops and population; troops () security rule release',''),
('HSC3ACK1','heat seeker decoy stays concept/name only, accepted () security rule','')]
NEWK+=[('HNFNEW1','make a new fuel: new fuel or energy carrier from the pieces and public chemistry () energy fuel material store',''),
('HNFPWR1','more power is always good: more energy per kg and per litre and more power per kg () energy power fuel battery',''),
('HNFHEAT1','somehow less heat: flameless high-efficiency conversion, less waste heat per kW, low reject temperature () heat cool fuel cell recapture',''),
('HNFSHORT1',': electric, battery, fuel cell () energy battery motor base',''),
('HNFLONG1','fuel is still long it seems: dense liquid fuel for long range () fuel energy range',''),
('HNFALL1','best combos for all things: every platform spidey sea space craft gates drones vehicles carrier island base () energy control',''),
('HNFOPT1',': options per platform, builds, sizes, tiers C M P () control rule options',''),
('SEAL-SE','sealed line S-E military fuel and power pieces (private pointer, named only) security','SEALED ')]
NEWK+=[('HHURR1','Cat5 hurricane stoppers: harness disrupt disperse reroute weaken any good outcome (, row #320) storm wind water energy protect',''),
('HHURPLANE1','whether from a plane: aircraft drop or release into or above the storm () air drone deliver',''),
('HHURMSL1','ICBM, tomahawk cruise missile delivery, named only, energy and arrival time compared, no designs () deliver fast security',''),
('HHURSPACE1','from space; space alone brings kinetic energy: orbital kinetic impactor energy compared () space energy deliver',''),
('HHURFAST1','space or the missiles might be fastest: arrival time vs energy delivered () deliver timing control',''),
('HHURSOLID1',' () space deliver structure',''),
('HHURPLACE1',': placement in eyewall, cloud top, boundary layer, ocean () water air path',''),
('HHURDAY1','using everything from day one: all the pieces as stoppers () control rule',''),
('HHURHARN1','harness the storm energy: wind, wave, heat, lightning harvest and store () energy store harvest recapture',''),
('HHURDISR1','disrupt the storm engine: inner core, eyewall, inflow () storm energy',''),
('HHURDISP1','disperse the storm () storm energy disperse',''),
('HHURREROUTE1','reroute the storm: steering limits () route path control',''),
('HHURWEAK1','weaken the storm or any other good or better outcome: cool sea, drag arrays, early seedlings, surge gates () cool water protect',''),
('HHURSPIDER1','harnessing from space via spiders or different types: space spidey hex cluster, grappler arms, detach reconnect () space spider arm dock',''),
('HHURRIG1',': tether, kite, drone harvest rigs () cable tether charge battery',''),
('HHURBEAM1',': microwave or laser power beaming, rectenna () beam energy store city',''),
('SEAL-SF','sealed line S-F military storm and fast-delivery pieces (private pointer, named only) security','SEALED ')]
NEWK+=[('HSPYBIG1','larger spidey version that extends from legs to build supermax structures and tall builds () spider build structure leg extend tall',''),
('HSPYLEGEXT1','run leg extensions for all sizes, keep only if good (/) leg extend telescoping reach stability',''),
('HSPYSMALL1','much smaller spidey that can actually climb and build () climb build small swarm adhesion',''),
('HSPYBOTH1','both large and small, or both () size',''),
('HSPYALLSIZE1','spiders of all sizes for all things, micro to mega working together () size family fleet scale smallest largest',''),
('HSPYHIVE1','motherload core hive that drives in sections to sites () mother hive core drive sections logistics',''),
('HSPYRESUP1','have more fuel/energy brought plus resources for the jobs; resupply () fuel energy resource resupply logistics uptime',''),
('SEAL-SG','sealed line S-G military supermax builder / swarm / hive uses (private pointer, named only) security','SEALED ')]
NEWK+=[('HV2NOEXP1','I did not mean missiles for explosions: plane, missile and space are non-explosive carriers for the payloads, sensors, cooling, dispersal media, solid masses, the units () deliver carrier',''),
('HV2HEAT1','storm energy is heat: latent heat, warm sea surface, warm core () heat energy',''),
('HV2COOL1','storm energy is cool: cold outflow, cooling the sea, cold water up () cool water',''),
('HV2PRES1','storm energy is pressure: pressure gradient, low central pressure, suction vacuum () pressure vacuum suction',''),
('HV2ELEC1','storm energy is electric: charge, lightning () electric charge',''),
('HV2MAGF1','storm energy is magnetic fields () magnet field',''),
('HV2KIN1','plus kinetic: wind, waves, surge, rotation () wind wave energy',''),
('HV2ATTACK1',' () control rule all',''),
('HV2OPT1','figuring the best options, sizes, mats () material size options',''),
('HV2DISP1','dispersal area or solid massive drops () disperse mass drop material space energy path',''),
('HV2SPKE1',' () space kinetic energy',''),
('HV2WKMV1',' () weaken route path',''),
('HCUSEP1','always , saving ppl is good regardless () tier rule license control security protect',''),
('HV2COAST1',' () coast wall gate pile protect',''),
('HV2MAGNET1','magnets to help save deadly storms (; earlier #0734 "Or magnets?", rows #23 #24 #25 #161 #172 #244 #245) magnet field coil',''),
('HV2ION1','ionizing: ion emitters, charged aerosols, lightning and charge drain (; earlier #0926, , , ) ionize charge electric',''),
('HV2POLREV1','polar n reverse: reversing charge or field polarity, reversing rotation counter-spin (; earlier #0807, , , ) polar reverse counter spin',''),
('HV2SAVE1',' () control rule all protect',''),
('SEAL-SH','sealed line S-H military storm-weakening carriers and coastline pieces (private pointer, named only) security','SEALED ')]
NEWK+=[('HAPWIDE1','widen spiders applications for other things; handle as much as possible with quick attachments; all-purpose unit for anyones needs () spider attach all-purpose universal',''),
('HAPIFACE1','universal attach interface: power data hydraulic mechanical coupler built on  quick-attach kits (/) coupler connect power data hydraulic mechanical syldrun',''),
('HAPGARB1','garbage collection and onboard sorting and recycling () waste sort recycle arm vision',''),
('HAPUW1','building and repair underwater, beach and ocean cleanup () water subsea amphibious clean build',''),
('HAPLOG1','forestry tree logging and replanting () forestry harvester tree plant',''),
('HAPMINE1','mining surface underground quarry; deep-sea named only if sensitive () mine dig excavate quarry',''),
('HAPMANY1','as many sectors as make sense: agriculture construction demolition rescue firefighting snow utilities pipelines inspection cargo tunneling dredging () sector attachment catalog',''),
('HAPEXIST1','quick attachments should already be in there; builds on existing  kits, no duplicate () attach base credit',''),
('SEAL-SI','sealed line S-I military all-purpose attachment uses (private pointer, named only) security','SEALED ')]
NEWK+=[('HGPCLEAN1','clean the great pacific garbage patch with spidey rafts and cleanup heads (, goal) ocean plastic clean raft collect sort',''),
('HGPRIVER1','intercept river inflow so the patch does not refill () river mouth plastic collect',''),
('HGPFUEL1','on-site plastic to fuel pyrolysis to power the fleet () fuel pyrolysis energy plastic island',''),
('HGPSTARSHIP1','garbage days to deep space via Starship once up and running; whole planet pays () space launch disposal deliver',''),
('HGPDEST1','deep space or wherever best: destination choice, depot vs escape vs sun () space orbit delta-v destination',''),
('HGPPARTNER1','the gear does the work and delivers to E, partner launches to space; both get garbage tax per nation (, concept only, no contact) business fee partner split nation waste',''),
('HGPFEE1','appropriate garbage tax from each nation scaled by trash tonnage () fee tax nation tonnage revenue',''),
('HGPTIRES1',': collection shred pyrolysis oil carbon black () tire pyrolysis fuel clean debris',''),
('HGPCLEANEARTH1','get the earth clean again: planet-wide cleanup goal dashboard () clean earth goal',''),
('SEAL-SJ','sealed line S-J military/strategic waste uses, nuclear named only (private pointer, named only) security','SEALED ')]
NEWK+=[('HGPWATER1','space cable/tube to drop or spray water down to dry regions from space; space spider station () water space cable tube spray drop region drought',''),
('HWATERPLAN1','the water plan built on Project-tooling Build, FILLED  from the Sep 29 2026 Project-tooling share (row #321) water plan desal tunnel','/')]
NEWK+=[('HWTV1','the v1 water tunnel network: Boring Company 12-ft tunnels between bodies of water and drought lands + separate storage desal transport facility (the Sep 29 2026 turn 1) water tunnel desal store pipe path','the v1 2026-09-29 turn1'),
('HWTOCEAN1','add an ocean connection; make the ocean the main and the others secondary (the Sep 29 2026 turns 3-5) ocean intake desal water path','the v1 2026-09-29 turns3-5'),
('HWTCOST1','all costs to complete, time-lines and expected profits (the Sep 29 2026 turn 5) cost revenue timeline','the v1 2026-09-29 turn5'),
('HWT12FT1','12-ft TBC bores as water highways, 400k-800k AF/yr each, parallel bores (v1 turn 7) tunnel pipe path flow','the v1 turn7'),
('HWTV1CAP1','1-1.5 MAF/yr from 800-1,200 MGD SWRO fleet Pacific + Gulf (v1 turn 7) desal water capacity','the v1 turn7'),
('HWTASR1','aquifer storage and recovery + tanks/reservoirs + hubs (v1 turn 7) store water aquifer','the v1 turn7'),
('HWTMULTI1','multi-use tunnels fiber power in the annulus (v1 turns 1/6/7) cable path power fiber','the v1 turn1'),
('HWTBRINE1','brine outfalls/diffusers and brine mineral recovery upside (v1 turns 3/6/7) brine mineral salt recover','the v1 turn3'),
('HWTBRACK1','brackish groundwater desal supplements inland (v1 turn 1) brackish desal inland','the v1 turn1'),
('HWTSECOND1','secondary inland interbasin tunnels, pipelines, aqueduct links, rail/truck for unreached areas (v1 turn 7) water path truck rail','the v1 turn7'),
('HWTV2','make it better with all my stuff; not too late () improve combine all water',''),
('HWTPOWER1','desal + pumping powered by the offshore drag arrays / storm shield zones, step 3 first (, #320, picks #86 #103) energy wind power desal','/'),
('HWTINTAKE1','intakes inside the pile belt behind surge gates, spidey-cleaned, bycatch guard (#316, #114, #121) intake screen water protect',''),
('HWTSTORM1','storm/surge hardening of plants with the gates C/M/P + Syldrun reroute between coasts (#316 #85 #320) gate surge protect reroute',''),
('HWTSPIDEY1','spidey size family + motherload hive + terrain kits + coupler build and maintain tunnels intakes hubs (  #111) spider build maintain',''),
('HWTROUTE1','tunnel routing: low-lift buyers first, corridors CA AZ NV TX NM (v1 turn 7 + ) route path tunnel lift',''),
('HWTINLAND1','inland lift energy counted honestly (, honest numbers rule) energy pump lift',''),
('HWTNATION1','national coastline scaling Pacific Gulf Atlantic islands ( coastlines wish) coast nation scale',''),
('HWTPHASE1','phase 1 that pays first ( + v1 turn 5 phases) phase revenue',''),
('HWTBETTER1','v2 vs v1 comparison () compare',''),
('HWTHELIO1','HelioMesh Prime chain-link satellites store sun energy and relay to a large Earth-orbit collector to beam power down to cities (/) as a future power option for desal and inland pumps space solar beam power','/'),
('SEAL-SK','sealed line S-K strategic water security (private pointer, named only) security','SEALED ')]
NEWK+=[('HHELIO1','HelioMesh (the, from the Project-tooling chats; E does it for compute, the beams power down like fast Starlink to cities) () space solar beam power',''),
('HHMPRIME1','HelioMesh Prime chain link: sats relay power hop by hop back to father hubs, beam down to cities (/, row #322) space solar beam relay chain power','/'),
('HHMDEPLOY1','basic satellites deployed that go to their locations by themselves () deploy self-drive space satellite orbit autonom solar power module',''),
('HHMSUN1','close to the Sun as makes sense () solar heat thermal distance',''),
('HHMSTORE1',' () store battery energy buffer',''),
('HHMCHAIN1','next satellite doing the same function, all the way back () relay chain path link hop',''),
('HHMFATHER1','large one orbiting Earth and semi large one round the Moon; father ones orbit appropriate bodies () hub orbit Earth Moon space satellite power store beam link module',''),
('HHMBEAM1','beam power down () beam laser microwave rectenna power',''),
('HHMSTARLINK1','much like fast Starlink () constellation LEO relay network',''),
('HHMCITY1','to power things like cities () city grid power',''),
('HHMECOMP1','E is doing it but for compute; the is for power () differentiator compute power',''),
('HHMELON1','beyond cities  () spacecraft customer power space satellite orbit beam compute link',''),
('HHMSTATION1','ISS in need and having issues - power to stations () station power beam',''),
('HHMRESCUE1',' () rescue spider space life support orbit module arm leg dock sens power',''),
('HHMRETURN1','rescue spider capable of return () reentry crew return heat shield',''),
('HHMHAVEN1',' () habitat haven life support space orbit module spider dock power store water food sens warn',''),
('HHMFERRY1',' () ferry orbit transfer station rescue space spider module dock drive path route',''),
('HHMDESAL1','power the water tunnel desal plants (#321) with HelioMesh (run brief, /) desal power water','/'),
('HHMCOST1','honest cost per kWh vs ground solar+storage (honest numbers rule) cost energy','design rule'),
('SEAL-SL','sealed line S-L military beam/rescue aspects (private pointer, named only) security','SEALED ')]
NEWK+=[('H2V2','improve HelioMesh Prime the most; the new will be way better () improve combine all space solar beam power',''),
('H2PUBLIC1','other versions went public; HelioMesh may have been only in DMs (//) public prior art date record','/'),
('H2HOPS1','v2 hop losses: reflector swarm + single conversion + high-reflect relays ( brief) relay chain light laser mirror path link',''),
('H2STORE1','v2 storage: beam-time scheduling + minutes buffer, ground water store (, #131) store battery buffer water',''),
('H2THERM1','v2 near-Sun thermal: radiators + PCM (#103) () heat cool radiat solar',''),
('H2POINT1','v2 pointing: beacon lock + eye-like tracking (#285) () sens detect beam laser control safety',''),
('H2WEATHER1','v2 weather: multi-site routing + microwave fallback () route path sens beam',''),
('H2RECV1','v2 receivers: 1550 nm strips at solar farms + dual-use rectennas () solar beam laser receiver land',''),
('H2LAUNCH1','v2 launch: solar-electric spidey tugs LEO to GEO (, #318) space orbit spider drive power',''),
('H2COST1','v2 cost per kWh (, honest numbers) cost energy power',''),
('H2GROUND1','v2 where it beats ground solar () solar power compare',''),
('H2PHASE1','v2 phased path that earns first (; the public start-small-then-grand idea) phase revenue power',''),
('H2RESCUE1','v2 rescue: haven + grappled certified capsule + water corner tanks (, #318) rescue spider space module arm water',''),
('H2DISASTER1','v2 post-hurricane beamed power to spidey receivers (, #320) power spider storm laser',''),
('H2WATER1','v2 water tunnel desal on HelioMesh power with picks #131 #132 (, #321) water desal power pump',''),
('H2HELIOS1','Helios / helio: same with Helios (; CONFIRMED card 6:36 PM: Helios = the HelioMesh versions) space solar beam power',''),
('SEAL-SL2','sealed line S-L continued S-L6-S-L8 (private pointer, named only) security','SEALED ')]
NEWK+=[('HSUNRING1','build a ring around the sun, orbiting the source () space solar energy power structure',''),
('HSUNRINGMOVE1','ring can move to reposition () space control routing syldrun',''),
('HSUNRINGSECT1',' () split rejoin dock space structure hexagon',''),
('HSUNRINGSHADE1','sections part at the Earth-Sun line so Earth is never shaded (design rule from  sections) space safety light',' (+sim rule)'),
('HSUNRINGBUILD1','ring built by self-copying spidey hive from Mercury/asteroid material ( + picks #98-#101, #318) build factory space spider',' + picks'),
('HSUNRINGSTAGE1','staged growth from HelioMesh v2 hubs and reflector swarm to a ring arc to the full ring ( + #322 + #148) phase space power',' + #322'),
('SEAL-SM','sealed line S-M sun-ring weaponizable aspects (private pointer, named only) security','SEALED '),
('IMP--WATER','water v2.1: #321 + picks #130 exchanges, #131 flex, #132 turbines, #135 fault vault ( combine) water desal tunnel energy','the combine '),
('IMP--WATER-HM','water v2.1 on HelioMesh v2 power where cheaper (#321 + #322 + picks #148/#149/#152/#153/#155) water energy space beam','the combine '),
('IMP--ISLAND','island/base firm power: #79/#93 + HelioMesh v2 beam ( combine) energy island beam','the combine '),
('IMP--RESTORE','post-hurricane restore: #320 + picks #90/#93/#158 ( combine) storm power beam spider','the combine '),
('IMP--GPGP','GPGP fleet + hive resupply #98/#99 + onboard pyrolysis #119 + weather router #91 ( combine) garbage raft fuel','the combine '),
('IMP--EFUEL','drag-array surplus -> #79 e-fuel -> #319 hybrid; + #131 desal flex ( combine) energy fuel wind','the combine '),
('IMP--HAVEN','haven ride-through: #81 regen fuel cell on #157/#65 corner-tank water ( combine) space rescue energy water','the combine '),
('IMP--HIVEBEAM','spidey hive on #158 beamed receivers ( combine; tested FAIL as main power) spider energy beam','the combine ')]
NEWK+=[('HGECKO1',' () spider leg foot adhesion climb material',''),
('HGECKOSIZE1','gecko feet for all spidey sizes, small to large ( + size family ) spider leg climb size',''),
('HCARRIER1','giant crane carrier like the ones that move superships into or out of water () structure leg lift crane water',''),
('HCARRIERLOAD1',' () spider rescue carry fly',''),
('HCARRIERLEGS1',' and designs () leg structure shape hexagon',''),
('HCARRIERPROP1','propeller or vtol or harrier jump jet / F35 type engines or combos () engine fly lift power fuel',''),
('HCARRIERHIS1','or better including my stuff, best combines and lower options, for the tiers and license () energy fuel beam syldrun tier license',''),
('HCARRIERSTRAD1','carrier works as a straddle carrier on the ground at the site ( ship-lift form) leg lift ground',''),
('SEAL-SN','sealed line S-N military giant-carrier variants (private pointer, named only) security','SEALED '),
('HFULLS4','do full step4 in case it helps other things () combine all',''),
('HCARRIER2PASS1','if  carry more () engine fuel energy carry',''),
('HCARRIERSHORT1','those powerful short range could be great: short-hop high-power carrier modes (; the #319 best engines are short range) engine fuel lift power',''),
('HFANSTICK1',', for climbers, the smaller ones, from falling () fan suction spider climb air',''),
('HFANSTICKCMP1',' () spider climb hand grip leg',''),
('HFANSTICKFTO1','it seems like it is ok to use, if so (): freedom-to-operate check for fan downforce on climbers license',''),
('HSUPLINKMAP1','with my superlink it will be able to map and see its surrounds (; #286 #290) link sensing mesh',''),
('HSENSREDUN1',' () sensing camera eye detect redundancy safety',''),
('HCARRIERDUAL1',' (): airship both modes per trip, max range SOFC-GT and max spiders engine fuel carry',''),
('HCARRIERPLAN1','so the right loads can go (): mission load planner picks the carrier mode per load and distance control syldrun',''),
('IMP--RACKBAY','carrier rack-cassette bay: the tower dispenser #116 + container-as-rack #153 on the carrier #324 ( combine) structure rack carry spider','the combine '),
('IMP--RAFTDROP','carrier drops float-kitted sections that join into the pick #64 hex raft offshore ( combine) water spider carry','the combine '),
('IMP--TRUNKWRAP','pick #13 trunk arm (#262 pocket-hose/snake) wraps a pole or beam as climber anti-fall ( combine) arm grip climb hose','the combine '),
('HWINDSTANDOFF1',' (; modifies pick #169) carrier spider split rejoin route weather','')]

NEWK+=[('HSPYPRINT1',' (): spider swarm additive construction of factory shells, frames, racks and some machinery; extends #301 #305 #324 spider factory build print',''),
('HHBMSHAPE1','if my methods work, redesign HBM stacks and whatnot to perfect shapes and sizes so it is not just flat blocks; hexagon or balls or capsules or what () stack chip shape hexagon cooling thin',''),
('HSPEEDFAB1',' (): speed first, then cost, for spider-printed factories',''),
('HSWOFF1','Syldrun kill switch named Switchoff (): owner-only stop, works via any screen device, unlock-plus-digit kill, dead-man timer, sandbox test (no codes in files) safety security syldrun',''),
('HSWOFFPHYS1','extra personal killswitch  (); existing (): build-later physical route of Switchoff when on record a building, company and money ( ); uses the keys/locks/gears #33; must work if electronics, network or software fail safety security gear lock','   + Switchoff  + #33')]
NEWK+=[('HOILREP1','replace oil: a way to replace oil so we are not dependent on other countries as much () fuel energy store battery solar convert',''),
('HBATDOM1','maybe a better battery so we are not dependent on other countries () battery energy store cell material',''),
('HOILMAKE1','oil is used to make most things: production alternatives, plastics chemicals asphalt lubricants made without oil () making material polymer factory',''),
('HPLENTY1',' would not be worth it, or for fewer things () material energy fuel rule',''),
('HBIODQ1','what happened with biodiesels and the like ( question) fuel bio crop plant',''),
('HMINEALT1',' and not be public pieces; more of it mine () energy fuel battery store making control',''),
('HSPYGARB1',' at least deliver the garbage; since they are doing it anyways () spider robot carrier collect sort deliver making factory material polymer',''),
('HMOBKIT1','all larger kits mobile so the carrier can bring whatever is needed to any site: processing sections, pellet/press, digesters, e-fuel units, two-store packs, print/factory sections () carrier spider factory section kit trailer drone build energy store',''),
('HFLYDRV1','drivers carried by the carrier each drive or fly per trip, whichever is best or most convenient: driver mode chooser (, corrected ) driver vehicle drone fly drive route control syldrun energy carrier','/'),
('HCARGND1','carrier ground-drive mode: the carrier drives on the ground to maneuver before flying (; basis  ship-lift carriers with 4 legs) carrier drive wheel leg ground pad mat energy',' (basis )'),
('HNOOILPT1','no oil powertrains for carriers, spiders, RVs and kits: sodium-ion, iron-air (stationary), Li-S buffer, e-fuel in SOFC-GT, LOHC/hydride, Al-air () battery fuel cell energy store power drive fly',''),
('HALSPLIT1','aluminium from the garbage loop: sell, keep as resource, or both () metal material recycle fuel energy store',''),
('HSPILL1','#295 food/heat farm plus garbage-loop digester CO2 into greenhouses () farm greenhouse co2 heat food garbage',' (picks #180-#190)'),
('HSPILL2','compute campus #3/#6 firmed by two-store pack, waste heat to #295 farm () compute cooling battery store heat farm',' (picks #180-#190)'),
('HSPILL3','factories #301 and warehouses #116 printing from garbage pellets and road recycling () factory print polymer road material',' (picks #180-#190)'),
('HSPILL4','Pykrete-X #2 ice module frozen on cheap or surplus hours () ice cool freeze store energy control',' (picks #180-#190)'),
('HSPILL5','hurricane #320 and tsunami #316 debris cleared and sorted by spiders () hurricane tsunami garbage sort spider rescue',' (picks #180-#190)'),
('HSPILL6','RV #1 sodium-ion cold-weather pack () vehicle battery cold store',' (picks #180-#190)'),
('HSPILL7','Syldrun flex-run across all the plants () syldrun control energy electrolyzer timing',' (picks #180-#190)'),
('HSPILL8','HelioMesh #322 surplus power to e-diesel, counsel-gated () solar space beam fuel energy',' (picks #180-#190)'),
('HSPILL9','carrier #324 on-site pressing of garbage sections at the site () carrier spider garbage press section',' (picks #180-#190)'),
('HSPYDRONE1','small spider drones that can fly to assist the climbers; useful for many things: surveying, traffic or accident look-around plus GPS, search efforts, tons of applications () spider drone fly climb camera sensor map survey search rescue traffic gps superlink carrier hive',''),
('SEAL-SP','sealed line S-P military/surveillance uses of spider drones (private pointer, named only) security','SEALED '),
('SEAL-SO','sealed line S-O military/energetic aspects of oil replacement (private pointer, named only) security','SEALED -')]
NEWK+=[('HREGEN1','animals that can regenerate; regrow damaged sections from spares, self-heal loops, include to all () repair module spider robot material structure syldrun',''),
('HAGESLOW1','slow cells to stop for aging: low-power dormancy to slow wear () energy store battery standby control',''),
('HAGEREV1','even reverse aging: planned renewal back toward as-new, bounded () module maintenance material',''),
('HBIOSCI1','take the science, the DNA and molecules and so on: telomere counters, DNA-repair style self-healing materials () material mats sensor control',''),
('HLIGHTCUT1','super fine light cutting or dotting thru for the thinning and shrinking making methods; light pokes holes in clear mats to make thinner pieces (; ; ref-item-14 page A) laser light thin chip die stack material mats making',' (builds on #7 #10 #12 #155)'),
('HMAKEALL1','; tiny but same power because dense () light wave plasma implant etch chemical molecule thin chip die stack material mats making dense',''),
('HMATSWAP1',': SiC GaN diamond Ge 2D TMD graphene hBN carbon nanotube IGZO plus the families #258 #261 #266 #267 #274 () material mats chip semiconductor heat power',''),
('HHEXSHAPE1',': honeycomb, hollow-hex sandwich panels, truss, gyroid, hex channels, porous low-k () hexagon honeycomb structure cooling channel rack panel',''),
('HSHAPECOOL1','smaller and better shaped parts give way more room for cooling: hollow-hex honeycomb gyroid channels () cooling channel hexagon heat stack',''),
('HCLEANCHIP1','a cleaner  heat and degradation like in the superlink, and for warping (-; the #288 cleaner) cooling heat repair recapture superlink chip stack','/'),
('HGATELAD1','transistor gates scale small to large: dense small-gate and rugged large-gate versions of every chip, pick size to the job (/) chip transistor power density',''),
('HNESTPACK1',' polar car cup stacking, things put inside things to further mitigate heat; cables super units superlink nesting () stack cooling chip nest heat',''),
('HPRISMHEAT1','prisms and eye techs  with reuse cleaners and cooling () prism optical heat infrared radiate',''),
('HTRYALL1',' () control rule all combine',''),
('HLEAN1','include lean into runs: Lean formal proofs of rule and math logic, Syldrun safety rules, CUDA core software logic () control rule safety syldrun software proof',''),
('HHYBRID1','it will ; creature form hybrids crossed with each other and the inventions () spider robot creature animal insect hybrid module',''),
('HSHIELDSPC1','adding the space creature/bug units as retrieve-or-toss options to the EXISTING Syldrun nation/world shield (-, #320, owner-authorized control link/PPA-15): reroute = syldrun intercepts and changes the nuke/threat trajectory (non-explosive divert; also if syldrun is destroyed, pre-positioned units); cut/shutdown then units retrieve safely to a depot or toss to deep space so it is not left floating and no launch has to go up (-) space shield creature retrieve reroute shutdown toss intercept trajectory syldrun radar warn non-explosive','the existing shield () + new units option -'),
('HSHIELDREROUTE1','reroute: syldrun intercepts and changes the threat trajectory, non-explosive divert not destroy () intercept trajectory divert space threat',''),
('HSHIELDTOSS1','cut/shutdown then space units retrieve safely or toss to deep space (-) tow capture depot deep space escape non-explosive','/'),
('HHYB01','creature hybrid for demolition / breaking (land): M beetle+octopus () robot creature hybrid demolition   breaking land beetle octopus',''),
('HHYB02','creature hybrid for pipe / culvert / tunnel inspection (land): M spider+pill_bug () robot creature hybrid pipe   culvert   tunnel inspection land spider pill bug',''),
('HHYB03','creature hybrid for debris rescue / collapsed buildings (land): M octopus+mantis_shrimp () robot creature hybrid debris rescue   collapsed buildings land octopus mantis shrimp',''),
('HHYB04','creature hybrid for harvest / garbage sorting (land): M octopus+pit_viper_eye () robot creature hybrid harvest   garbage sorting land octopus pit viper eye',''),
('HHYB05','creature hybrid for trench / utility dig (land): M mole+tardigrade () robot creature hybrid trench   utility dig land mole tardigrade',''),
('HHYB06','creature hybrid for tower / pole / facade work (land): M gecko+mantis () robot creature hybrid tower   pole   facade work land gecko mantis',''),
('HHYB07','creature hybrid for heavy haul / site logistics (land): M centipede+mantis_shrimp () robot creature hybrid heavy haul   site logistics land centipede mantis shrimp',''),
('HHYB08','creature hybrid for hull cleaning (sea): M octopus+mantis_shrimp () robot creature hybrid hull cleaning sea octopus mantis shrimp',''),
('HHYB09','creature hybrid for subsea salvage / pipeline (sea): M jelly_manta+lobster () robot creature hybrid subsea salvage   pipeline sea jelly manta lobster',''),
('HHYB10','creature hybrid for open-water survey / drift (sea): M jelly_manta+pit_viper_eye () robot creature hybrid open-water survey   drift sea jelly manta pit viper eye',''),
('HHYB11','creature hybrid for reef / aquaculture tending (sea): M octopus+axolotl_blastema () robot creature hybrid reef   aquaculture tending sea octopus axolotl blastema',''),
('HHYB12','creature hybrid for perch-and-watch survey (air): M spider+tardigrade () robot creature hybrid perch-and-watch survey air spider tardigrade',''),
('HHYB13','creature hybrid for line carry / power-line work (air): M spider+mantis_shrimp () robot creature hybrid line carry   power-line work air spider mantis shrimp',''),
('HHYB14','creature hybrid for spacecraft hull / truss crawl (space): M gecko+tardigrade () robot creature hybrid spacecraft hull   truss crawl space gecko tardigrade',''),
('HHYB15','creature hybrid for long-dormancy planetary scout (space): M tardigrade+pit_viper_eye () robot creature hybrid long-dormancy planetary scout space tardigrade pit viper eye',''),
('HHYB16','creature hybrid for regolith dig / build (space): M mole+tardigrade () robot creature hybrid regolith dig   build space mole tardigrade',''),
('HMULTITRAIT1',', stacking the best traits for a job, not single forms () robot creature animal insect hybrid armor module combo',''),
('HENDURE1','check how long they could function to complete goals: power, wear, consumables, finish and leave () endurance pack power wear consumable robot creature',''),
('HFASTDEP1','fast deployment launched or carried by missile, open and fire like a cannonball (non-explosive), disposable glider just before the top of the trajectory (apogee), flies in () deploy glider launch apogee missile carrier non-explosive',''),
('HINSERT1','open landscape fast insertion by calculating the descent curve to land rolling with momentum to the  rest, finish and leave () insertion roll landing locomotion glider deploy',''),
('HGECKOAID1',' () spider robot climb wall suction magnet clamp tether',''),
('HSUCHOOK1','; spider on sides of feet hands or a little toward the top () spider robot climb wall suction hook grip',''),
('HFULLRUN1','all for everything, full run all one go,  () control rule all',''),
('HTIERS1',' () tier option cost rule',''),
('SEAL-GECKOM','sealed line S-GECKO-M military/surveillance uses of wall climbers (private pointer, named only) security','SEALED '),
('EXP-1','exploration path (the, kept , not filed): bio-hybrid engineered tissue skins on robots (non-human) () material repair module chip','the exploration  / kept '),
('EXP-2','exploration path (the, kept , not filed): DNA-like coded self-assembly of parts () material repair module chip','the exploration  / kept '),
('EXP-3','exploration path (the, kept , not filed): programmable matter cell-like modular self-reconfiguration () material repair module chip','the exploration  / kept '),
('EXP-4','exploration path (the, kept , not filed): self-healing electronics and conductors () material repair module chip','the exploration  / kept '),
('EXP-5','exploration path (the, kept , not filed): cryptobiosis-style deep storage for batteries and fluids () material repair module chip','the exploration  / kept '),
('EXP-6','exploration path [adopted exploration (kept -)] (not filed): stem-cell-like universal spare module () material repair module chip','the exploration  / kept '),
('EXP-7','exploration path [existing/combo - restates the self-heal loops + observer brain] (not filed): learning repair observer brain () material repair module chip','the exploration  / kept '),
('EXP-8','exploration path [NEW exploration path kept (-)] (not filed): Dsup-like radiation damage shielding materials for space units () material repair module chip','the exploration  / kept '),
('EXP-9','exploration path [the question  (bond counter)] (not filed): bond-level counter stop slow reverse bond breaking () material repair module chip','the exploration  / kept '),
('EXP-10','exploration path [NEW exploration path kept (-)] (not filed): transistor wire atomic self-repair () material repair module chip','the exploration  / kept '),
('EXP-11','exploration path [NEW exploration path kept (-)] (not filed): dynamic-bond molecular electronics () material repair module chip','the exploration  / kept '),
('EXP-12','exploration path [existing/combo - restates the chip choices #266/#267] (not filed): self-healing 2D interconnects () material repair module chip','the exploration  / kept '),
('EXP-13','exploration path [existing/combo - restates Syldrun control + densify #266] (not filed): Syldrun-timed in-place densification () material repair module chip','the exploration  / kept '),
('EXP-14','exploration path [existing/combo - restates #104 cooling/#171 channels + #264 spares] (not filed): 30+ high stacks with in-stack channels and spare dies () material repair module chip','the exploration  / kept '),
('EXP-15','exploration path [existing/combo - restates the #7 Prism HBM + #268] (not filed): Prism optical HBM #7 fused with thinned stacks () material repair module chip','the exploration  / kept '),
('HTHINDENSE1',' with the bond counter () thin stack chip die material mats heal dense',''),
('HSHRINKCHIP1','added to my other stuff,  () hbm gpu memory chip stack core interposer cooling',''),
('HNEWMAT2','maybe make new mats () material mats dielectric bond film',''),
('SEAL-CHIPM','sealed line S-CHIP-M export-controlled advanced-computing aspects (private pointer, named only) security','SEALED '),
('HBONDCTR1',', a counter introduced to stop or slow or reverse: bond-level self-repair, exploration path () material mats heal molecule',''),
('HEXPLORE1',': research branches kept open () material robot space control',''),
('SEAL-BIO','sealed line S-BIO bio-hazard directions (private pointer, named only) security','SEALED '),
('SEAL-SCR2','sealed line S-CR2 military aspects of mantis strike (private pointer, named only) security','SEALED '),
('SEAL-SCR3','sealed line S-CR3 crowd-control/military aspects of tail tools (private pointer, named only) security','SEALED '),
('SEAL-BAITM','sealed line S-BAIT-M military/surveillance uses of baits (private pointer, named only) security','SEALED '),
('SEAL-SIZEM','sealed line S-SIZE-M military vehicle/route aspects (private pointer, named only) security','SEALED '),
('SEAL-REGENM','sealed line S-REGEN-M regeneration on military units (private pointer, named only) security','SEALED '),
('NUC-REGEN','nuclear track regeneration/self-heal/dormancy (private, conceptual pointer) energy heat','private pointer '),
('HALLSEAL1',' () security control',''),
('HCRMANTIS1',': spring-latch strike arm, cavitation second hit, breaking demolition cleaning () spider robot arm claw tool strike water',''),
('HCRTAILLIB1',' () tail tool arm spray paint water demolition',''),
('HCRDUALJAW1','227 have both options: crusher and cutter jaws, both kept () claw grip crush cut tool',''),
('HCRVICE1','; an extra option (/) claw coupler grip lock pneumatic tool',''),
('HKEEPALL1','things with options always keep all choices; the combine recommends what is best (/) control syldrun option rule',''),
('HSIZE1','pros cons of making it 40ft, versions compliant to each state, optimal sizes whether 45 or whatever, for all things applicable () vehicle trailer module size road legal',''),
('HSIZESTATE1','state-compliant versions: 40 ft all 50 states, 45 ft in 25 states, 8.5 ft wide modules () vehicle trailer module road',''),
('HOACL1','owner-authorized control link wording in filings, delegated pick () security control owner verifier filing',''),
('HCREATURE1',': creature body forms () spider robot leg arm size family scale smallest largest',''),
('HCRSCORP1','scorpion form: 8 legs, 2 claws, tail tool/sensor arm over the body () spider robot arm claw grip tool sensor',''),
('HCRCRAB1','crab form: wide low body, sideways walking, 2 claws for gripping on rocks and shorelines () spider robot leg claw grip ocean beach',''),
('HCRLOB1','lobster form: armored segments, underwater seabed walking, claws, tail () spider robot ocean underwater armor claw',''),
('HCRANT1','ant form: tiny swarm micro units working together () spider swarm small micro hive',''),
('HCRANY1','any other creature designs or anything else (; earlier  all living creatures) spider robot shape design',''),
('HCRREST1',': apply creature forms across all the inventions () vehicle hull ice campus orbital fab tunnel water space',''),
('HCRMONEY1',' () sell rent license tiers for the spider robot units and modules',''),
('HCRATT1','scorpions and crabs and lobsters use different attachments; all types of attachments tools and equipment for a wide array of things () tool arm coupler quick attach',''),
('HCRGCLAW1','giant claws for heavy duty things () claw grip heavy lift crush',''),
('HCRGIANT1','giant versions or other things () size large mega scale',''),
('HCRPART1','same for the other body parts: any and all; attachments on legs, tail, plates, shell, antennae, mandibles, underside () spider robot arm leg tool sensor armor structure',''),
('HCRTAIL1','tail attachments () tool arm sensor',''),('HCRPLATE1','plates / armor segments attachments () armor plate material',''),
('HCRSHELL1','shell / carapace attachments () shell armor solar rack',''),
('HCRQSWAP1','any and all attachments are quick swaps, plug and play () coupler quick attach power data lock',''),
('HCRPOPOFF1','full combines or individual sections can pop off () split rejoin section module robot drive',''),
('HCRSELFSWAP1','units have arms so they swap attachments themselves () arm robot tool changer',''),
('HCRSTOCK1','stock the old and swap new, to save time and work () rack caddy store',''),
('HCRSWAPALL1','any piece that makes sense can be swapped easily: maintenance, the swap itself, fuel/batteries, resources; cuts work times () battery fuel store maintenance coupler',''),
('HCRSWAP2LVL1','each independent unit quick swaps and the combined full unit does the same () split rejoin section coupler module robot battery fuel',''),
('SEAL-SCR','sealed line S-CR military uses of creature forms (private pointer, named only) security','SEALED ')]
pubitems_cr=[('PUB-CRABSTER','Crabster CR200 seabed hexapod (KIOST 2013) crab underwater robot','PUBLIC ',True),('PUB-ROBOLOBSTER','RoboLobster biomimetic underwater walker (Ayers, Northeastern) lobster underwater','PUBLIC ',True),
('PUB-FESTOANT','Festo BionicANTs cooperative ant robots and other Festo bionic robots ant swarm','PUBLIC ',True),('PUB-KILOBOT','Harvard Kilobot 1,024-robot swarm, RoboBee, HAMR swarm micro','PUBLIC ',True),
('PUB-BDSPOT','Boston Dynamics Spot with arm, legged robots with manipulators leg arm','PUBLIC ',True),('PUB-SCORPBOT','DFKI SCORPION eight-legged walking robot scorpion leg','PUBLIC ',True),
('PUB-ASTACO','Hitachi ASTACO dual-arm excavator (two claws) claw arm heavy','PUBLIC ',True),('PUB-BROKK','Brokk remote demolition robots with breaker/crusher/shear attachments claw crush tool','PUBLIC ',True),
('PUB-QCOUPLER','fully hydraulic quick couplers OilQuick/Steelwrist and robot tool changers ATI coupler quick attach','PUBLIC ',True),('PUB-HULLCRAWL','hull-cleaning crawlers HullWiper Hullbot hull','PUBLIC ',True),
('PUB-MENZI','Menzi Muck walking excavator leg wheel','PUBLIC ',True)]
for c,t in sorted(CHOICES.items): NEWK.append(('CHOICE%d'%c,t[:400]+(' spider robot arm leg module structure' if c>=218 else ''),'optional design choice (open, not the until picked)'))
for k,t,o in NEWK: items.append((k,t,o,True))

pubitems_extra=[
('PUB-CONPRINT','construction 3D printing of buildings (ICON, COBOD, Apis Cor and similar gantry/boom concrete printers) print build structure','PUBLIC ',True),
('PUB-WAAM','wire-arc and directed-energy metal additive manufacturing (WAAM/DED) for large steel parts print metal structure','PUBLIC ',True),
('PUB-SWARMPRINT','swarm and mobile construction printing (Minibuilders, TERMES-style, academic multi-robot print) spider swarm print','PUBLIC ',True),
('PUB-HBMFLAT','industry HBM and 3D memory are planar stacked dies with TSVs and microbumps on flat wafers chip stack','PUBLIC ',True),
('PUB-MICROCOOL','microfluidic and interposer cooling channels in 3D chip stacks (public research) cooling chip stack','PUBLIC ',True),
('PUB-FLEXSI','thinned flexible silicon can bend at centimetre-scale radii; tight spherical wraps are hard chip thin material','PUBLIC ',True),
('PUB-ESTOP','mechanical emergency stops and independent safety channels (ISO 13849, IEC 61508 practice) safety gear lock','PUBLIC ',True),
('PUB-HEXPKG','hexagonal / honeycomb module packing in electronics and racks (public practice) hexagon stack rack','PUBLIC ',True),
]
pubitems=[(p[0],p[1],'PUBLIC '+p[2],True) for p in PUB]
pubitems+=pubitems_cr
pubitems+=[('PUB-NAION','sodium-ion batteries (CATL Naxtra, Peak Energy etc.; WoodMac Nov 2026 ~$229/kWh system) battery store energy material','PUBLIC ',True),
('PUB-FEAIR','iron-air multi-day batteries (Form Energy, ~$20/kWh target, 100 h) battery store energy metal','PUBLIC ',True),
('PUB-PTL','power-to-liquids e-diesel/e-kerosene, e-methanol from CO2 + green hydrogen fuel energy convert','PUBLIC ',True),
('PUB-DAC','direct air capture of CO2 (~$250-1000/t) energy','PUBLIC ',True),
('PUB-AD','anaerobic digestion and landfill gas: biogas methane + biogenic CO2 bio food waste','PUBLIC ',True),
('PUB-BIODIESEL','biodiesel / renewable diesel (HVO) from oils and fats; food-vs-fuel limits fuel bio crop','PUBLIC ',True),
('PUB-BTL','biomass-to-liquids from crop and forest residues (DOE Billion-Ton) fuel bio plant','PUBLIC ',True),
('PUB-MECHREC','mechanical plastic recycling: sort, wash, shred, pelletize polymer making material','PUBLIC ',True),
('PUB-PYRO','plastic pyrolysis / chemical recycling to oil and cracker feed fuel polymer heat','PUBLIC ',True),
('PUB-NIRSORT','near-infrared and AI vision waste sorting (AMP Robotics, TOMRA) sens detect polymer robot arm','PUBLIC ',True),
('PUB-MTO','methanol-to-olefins and bio-ethylene (Braskem green PE) polymer making','PUBLIC ',True),
('PUB-RAP','reclaimed asphalt pavement and in-place recycling trains; lignin/bio binders material build','PUBLIC ',True),
('PUB-REREFINE','used-oil re-refining and bio-ester lubricants material','PUBLIC ',True),
('PUB-ICESTORE','ice thermal energy storage for cooling (HVAC practice) ice cool heat store','PUBLIC ',True),
('PUB-FLEXH2','flexible / variable-load electrolysis on cheap power hours energy control','PUBLIC ',True),
('PUB-EIA2025','EIA MER/PSM 2025: products supplied 20.7 Mb/d, net exporter 2.85 Mb/d, crude net import 2.2 Mb/d; non-combustion use 6.5 quad energy','PUBLIC ',True),
('PUB-EPAMSW','EPA 2018 MSW: 292 Mst MSW, 35.7 Mst plastics, 8.7% recycled, 27 Mst landfilled polymer material','PUBLIC ',True)]
pubitems+=pubitems_extra

pubitems+=[('PUB-CRT','CRT tube parts: flyback coil, getter, shadow mask, degauss coil, vacuum electron beam','PUBLIC ',True)]
pubitems+=[('PUB-EFUEL','e-fuels: Fischer-Tropsch e-diesel/e-kerosene, e-methanol, e-methane from CO2 + green hydrogen fuel energy','PUBLIC ',True),
('PUB-NH3','ammonia fuel (Haber-Bosch), direct-ammonia SOFC, crackers fuel energy','PUBLIC ',True),('PUB-LOHC','liquid organic hydrogen carriers (dibenzyltoluene, methylcyclohexane) fuel store heat','PUBLIC ',True),
('PUB-METALFUEL','metal fuels: aluminium-water hydrogen, iron powder combustion/reduction, boron (concept only), Al-air and Mg-air cells fuel energy material','PUBLIC ',True),
('PUB-HYDRIDE','solid-state hydrogen: metal hydrides, ammonia borane fuel store material','PUBLIC ',True),('PUB-SOFC','solid oxide and PEM fuel cells, SOFC-gas turbine hybrids fuel cell heat power','PUBLIC ',True),
('PUB-NEXTBATT','Li-S, Li-air, solid-state lithium-metal batteries (research/early) battery energy store','PUBLIC ',True),('PUB-HCDENSE','high-density synthetic cycloalkane fuels (JP-10 class, public) fuel energy','PUBLIC ',True)]
pubitems+=[('PUB-NOAAEN','NOAA HRD TC FAQ D7 hurricane energy: latent heat 6.0e14 W, wind kinetic 1.5e12 W storm energy','PUBLIC ',True),
('PUB-STORMFURY','Project Stormfury 1962-1983 silver iodide eyewall seeding, no attributable results storm seeding','PUBLIC ',True),
('PUB-WAVEPUMP','wave-driven upwelling pumps (Atmocean, OPPEX-I 2008; Klima et al. 2011) cool water pump pipe','PUBLIC ',True),
('PUB-HLYWIAK','Hlywiak and Nolan 2022 targeted ocean cooling futile, at most ~15% weakening storm cool water','PUBLIC ',True),
('PUB-JACOBSON','Jacobson Archer Kempton 2014 offshore turbine arrays reduce hurricane winds 25-41 m/s, surge 6-79% (model) wind energy storm','PUBLIC ',True),
('PUB-SURGEBAR','storm surge barriers (Maeslantkering, IHNC Lake Borgne, Thames) wall gate water protect','PUBLIC ',True),
('PUB-WPT','space solar power and microwave/laser wireless power transmission, rectennas beam energy space','PUBLIC ',True),
('PUB-MONOLAYER','evaporation-suppression monolayers (cetyl alcohol) break up in wind water film','PUBLIC ',True),
('PUB-KINETIC','orbital kinetic impactor concept (public, named only) space energy','PUBLIC ',True),
('PUB-AWE','airborne wind energy kites and tethered rotors (Makani etc.) wind tether energy','PUBLIC ',True)]
pubitems+=[('PUB-FORMS','added storm energy forms (physics, public): latent heat and moisture supply, sea-surface enthalpy flux, warm core, vertical shear and outflow, rotation and angular momentum, surge and waves storm energy','PUBLIC ',True),
('PUB-GEC','global atmospheric electric circuit, hurricane eyewall lightning bursts electric charge','PUBLIC ',True),
('PUB-MHD','magnetohydrodynamic seawater pumps and propulsion (Yamato-1) magnet water pump','PUBLIC ',True),
('PUB-IONRAIN','ionization rain-enhancement claims (ion emitters; unproven) ionize charge','PUBLIC ',True),
('PUB-COASTCOST','surge barrier and offshore wind cost data (USACE IHNC, Coastal Texas, NREL) coast wall cost','PUBLIC ',True),
('PUB-SHELTER','Bangladesh cyclone shelters and warning program protect coast','PUBLIC ',True)]
pubitems+=[('PUB-SWRO','seawater reverse osmosis desalination, isobaric energy recovery, Carlsbad 54 MGD ~$1B ~$3,500/AF FY2025 desal water','PUBLIC ',True),
('PUB-TBC','The Boring Company 12-ft Prufrock tunnels, Loop, cost per mile claims tunnel bore','PUBLIC ',True),
('PUB-ASR','aquifer storage and recovery, Arizona Water Banking Authority water store aquifer','PUBLIC ',True),
('PUB-EXCH','water exchanges (SDCWA-Arizona talks 2026, SNWA-MWD) water trade','PUBLIC ',True),
('PUB-CCDESAL','Corpus Christi Inner Harbor desal 30 MGD ~$1.2B cancelled Sep 2025 cost','PUBLIC ',True),
('PUB-BRINEMIN','brine mineral recovery Mg Br salt Li from desal reject brine mineral','PUBLIC ',True),
('PUB-OCEANPLAN','California Ocean Plan intake 0.5 ft/s screens, subsurface intakes, brine diffusers intake','PUBLIC ',True),
('PUB-AQUEDUCT','CA State Water Project and Colorado River Aqueduct pump lifts and recovery plants pump lift turbine','PUBLIC ',True)]
pubitems+=[('PUB-SBSP','space-based solar power: Glaser 1968 (US 3,781,647), DOE/NASA 1979 reference SPS, microwave rectenna space solar beam power','PUBLIC ',True),
('PUB-OTPS','NASA OTPS 2024 SBSP report RD1 heliostat swarm $0.61/kWh RD2 planar $1.59/kWh GEO 2 GW cost space solar','PUBLIC ',True),
('PUB-MAPLE','Caltech SSPD-1 MAPLE 2023 in-space microwave power transfer demo beam space','PUBLIC ',True),
('PUB-SOLARIS','ESA SOLARIS 2022-2024 preparatory SBSP studies, no development programme Nov 2025 space solar','PUBLIC ',True),
('PUB-STARCATCHER','Star Catcher space-to-space optical power beaming Protostar Oct 2026 power node relay beam spacecraft','PUBLIC ',True),
('PUB-OVERVIEW','Overview Energy near-IR wide beam onto existing solar farms; Oct 2026 beam laser','PUBLIC ',True),
('PUB-STARMIND','SpaceX/xAI Starmind AI compute satellites SSO 250 kW, FCC 1M sats Nov 2026 compute space solar','PUBLIC ',True),
('PUB-LIFEBOAT','ISS lifeboats Soyuz and Crew Dragon, Soyuz MS-23 replacement 2023, IDSS docking standard rescue crew return dock','PUBLIC ',True),
('PUB-RELAYMIRROR','relay-mirror laser concepts and power relay satellites (1980s-2000s studies) relay mirror beam','PUBLIC ',True)]
import sys as _s; _s.path.insert(0,'repo-path/legal/09-new-ideas/run-all-/step4'); from newk_t3286u import NEWK_T3286U as NEWK_T3280U
_ex={x[0] for x in items}
for k,t,o in NEWK_T3280U:
    if k not in _ex: items.append((k,t,o,True))
import sys as _s3493
_s3493.path.insert(0,'repo-path/legal/09-new-ideas/run-fullrun-/step4')
from newk_t3493u import NEWK_T3493U
_ex={x[0] for x in items}
for k,t,o in NEWK_T3493U:
    if k not in _ex: items.append((k,t,o,True))
ALL=items+pubitems
ids=[x[0] for x in ALL]; n=len(ALL); isnew=np.array([x[3] for x in ALL]); ispub=np.array([x[0].startswith('PUB-') for x in ALL])
dup=[x for x,c in collections.Counter(ids).items if c>1]; print("dups",dup[:20],len(dup))
seen=set; keep=[]
for x in ALL:
    if x[0] in seen: continue
    seen.add(x[0]); keep.append(x)
ALL=keep; ids=[x[0] for x in ALL]; n=len(ALL); isnew=np.array([x[3] for x in ALL]); ispub=np.array([x[0].startswith("PUB-") for x in ALL])
from tagfix_t3247u import F as _F47
ALL=[(x[0],x[1]+' | tag-fix : '+_F47[x[0]])+tuple(x[2:]) if x[0] in _F47 else x for x in ALL]
# --- identical scoring to  (tags, edges, two-way S) ---
src=open(G+'09-new-ideas/supermax-step4-/run.py').read
blk=src[src.index('TAG={'):src.index('pairs_total=n*(n-1)')]
blk=blk.replace("'path':r'path|cable|channel|pipe|hose|lane|route|link'}","'path':r'path|cable|channel|pipe|hose|lane|route|link|superlink|h-tree|shield'}")
#  guard fix: NEGOK missed denials like 'does not add free energy' / 'no invented ... over-unity' (false over-unity flags on 18 of the rows)
blk=blk.replace("|no free energy|no perpetual'","|no free energy|no perpetual|do(es)? not (add|make|destroy heat or make) free energy|no invented [^.]{0,40}over.?unity'")
assert 'do(es)? not' in blk
exec(blk)
#  fix (the 'Yes fix and rerun'): hub-fair scorer so tag-rich rows (#317-type) don't dominate
sys.path.insert(0,G+'09-new-ideas/STEP4-SIM-LIBRARY'); import step4_scorer as Q
S_OLD=S.copy; S=Q.hub_fair_scores(X,E,neg)
pairs_total=n*(n-1)
