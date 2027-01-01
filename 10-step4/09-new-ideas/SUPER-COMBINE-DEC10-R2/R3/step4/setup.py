import json,re
RUN='repo-path/legal/09-new-ideas/SUPER-COMBINE-DEC10-R2/R3/'
ROOT='repo-path/legal/09-new-ideas/'
P={
'PN-9C':dict(name='Heat-activated split cells on exhaust (PN-9C)',docket='JX-PPA-039',dir='packet-JX-PPA-039-PN-9C',spec='packet-JX-PPA-039-PN-9C/src/PN-9C-spec-v4-dec10.md',runs='packet-JX-PPA-039-PN-9C/RUNS-DEC10.md',batch=1,rows=['379'],num='9400-9499'),
'386':dict(name='Self-refilling wide-and-thin lanes with a fixed shaper (#386)',docket='JX-PPA-040',dir='ppa-386-lanes-draft',spec='ppa-386-lanes-draft/src/PPA-386-spec-v7-dec10.md',runs='ppa-386-lanes-draft/RUNS-DEC10.md',batch=1,rows=['386'],num='9500-9617'),
'383':dict(name='Battery plus capacitor hybrid store (#383)',docket='JX-PPA-041',dir='packet-383-hybrid-store',spec='packet-383-hybrid-store/src/PPA-383-spec.md',runs='packet-383-hybrid-store/RUNS-DEC10.md',batch=1,rows=['383'],num='9700-9799'),
'384':dict(name='Salt-liquid drying and evaporative cooling with stored recharge (#384)',docket='JX-PPA-042',dir='packet-384-desiccant-cooling',spec='packet-384-desiccant-cooling/src/PPA-384-spec.md',runs='packet-384-desiccant-cooling/RUNS-DEC10.md',batch=1,rows=['384'],num='9800-9899'),
'382':dict(name='Interlocking lamella layers and plate microstructure (#382)',docket='JX-PPA-043',dir='packet-382-interlocking-layers',spec='packet-382-interlocking-layers/src/PPA-382-spec.md',runs='packet-382-interlocking-layers/RUNS-DEC10.md',batch=1,rows=['382'],num='9900-9999'),
'044':dict(name='Gel-ring LightGate light holder',docket='JX-PPA-044',dir='packet-B2-gel-ring-lightgate',spec='packet-B2-gel-ring-lightgate/src/PPA-044-spec.md',runs='packet-B2-gel-ring-lightgate/RUNS-DEC10.md',batch=2,rows=[],num=None),
'045':dict(name='Waste-to-energy hubs and mobile units',docket='JX-PPA-045',dir='packet-B2-waste-energy-hubs',spec='packet-B2-waste-energy-hubs/src/PPA-045-spec.md',runs='packet-B2-waste-energy-hubs/RUNS-DEC10.md',batch=2,rows=[],num=None),
'046':dict(name='Pipe protection pins, liners and paired sensing',docket='JX-PPA-046',dir='packet-B2-pipe-protection-sensing',spec='packet-B2-pipe-protection-sensing/src/PPA-046-spec.md',runs='packet-B2-pipe-protection-sensing/RUNS-DEC10.md',batch=2,rows=[],num=None),
'047':dict(name='Gravity movers and drop lines',docket='JX-PPA-047',dir='packet-B2-gravity-uses',spec='packet-B2-gravity-uses/src/PPA-047-spec.md',runs='packet-B2-gravity-uses/RUNS-DEC10.md',batch=2,rows=[],num=None),
'HY':dict(name='Hyperid computing medium and functional gel body (GEM safe side)',docket='JX-PPA-048',dir='packet-B2-hyperid-gel-medium',spec='packet-B2-hyperid-gel-medium/src/PPA-B2-HY-spec.md',runs='packet-B2-hyperid-gel-medium/RUNS-DEC10-B2.md',batch=2,rows=['31'],num=None),
'CX':dict(name='Unit arrays around a central light source, reversed stacks, monitor',docket='JX-PPA-049',dir='packet-B2-unit-arrays-light-source',spec='packet-B2-unit-arrays-light-source/src/PPA-B2-CX-spec.md',runs='packet-B2-unit-arrays-light-source/RUNS-DEC10-B2.md',batch=2,rows=['380','381'],num=None),
'DC':dict(name='Earth-sheltered data center family',docket='JX-PPA-050',dir='packet-B2-earth-sheltered-data-center',spec='packet-B2-earth-sheltered-data-center/src/PPA-B2-DC-spec.md',runs='packet-B2-earth-sheltered-data-center/RUNS-DEC10-B2.md',batch=2,rows=[],num=None),
'V':dict(name='Vessel and stabilization family',docket='JX-PPA-B2V (placeholder)',dir='packet-B2-vessel-gyro',spec='packet-B2-vessel-gyro/src/B2-vessel-gyro-spec.md',runs='packet-B2-vessel-gyro/RUNS-DEC10.md',batch=2,rows=['390','391','392','393','394'],num=None),
'T':dict(name='Two-note trumpet',docket='JX-PPA-B2T (placeholder)',dir='packet-B2-two-note-trumpet',spec='packet-B2-two-note-trumpet/src/B2-trumpet-spec.md',runs='packet-B2-two-note-trumpet/RUNS-DEC10.md',batch=2,rows=[],num=None),
'C':dict(name='Chaos uses (alternating-turn paths, switchable harvester, mixing)',docket='JX-PPA-B2C (placeholder)',dir='packet-B2-chaos-uses',spec='packet-B2-chaos-uses/src/B2-chaos-spec.md',runs='packet-B2-chaos-uses/RUNS-DEC10.md',batch=2,rows=[],num=None),
'F7':dict(name='Anatomy sensing (ears, baleen mouths, nose exchanger, finger pads)',docket='JX-PPA-B2F7 (placeholder)',dir='packet-B2-anatomy-sensing',spec='packet-B2-anatomy-sensing/src/PPA-B2F7-spec-built.md',runs='packet-B2-anatomy-sensing/RUNS-DEC10.md',batch=2,rows=['387','388','389'],num=None),
'F8':dict(name='Civilian see-through relay, display skins, clear shells',docket='JX-PPA-B2F8 (placeholder)',dir='packet-B2-see-through-relay',spec='packet-B2-see-through-relay/src/PPA-B2F8-spec-built.md',runs='packet-B2-see-through-relay/RUNS-DEC10.md',batch=2,rows=['317'],num=None),
'RKT':dict(name='Rocket engine: ground versions and safe parts (space version held for counsel)',docket='not assigned (HELD)',dir='HELD-B2-rocket-engine',spec=None,runs='HELD-B2-rocket-engine/README.md',batch=2,rows=['395','398'],num=None),
'BA':dict(name='Tiny boron arsenide seed as heat collector feeding a heat-to-electric converter',docket='not assigned (new candidate)',dir=None,spec=None,runs='B2-DECLINED-INV049-INV122-INV124-DEC10.md',batch=2,rows=['49'],num=None)}
json.dump(P,open(RUN+'step4/packets.json','w'),indent=1)
H={}
def h(ids,status,where='',fix='',sims=''):
    for i in ids.split: H[i]=dict(status=status,where=where,fix=fix,sims=sims)
h('#0314 #0327','COVERED (by hand): chip stack light source and storage placement','filed PPA-17 / PPA-18 stack and light path')
h('#0469','COVERED (by hand): materials and shapes sweep','materials rows and shape runs; materials redesign row #122')
h('#0470','COVERED (by hand): heat reuse as energy','recapture rule #119 (filed PPA-17 10.1); PN-9C exhaust cells')
h('#0892','COVERED (by hand): key, lock and clock principles','latch-step4-; filed latch families')
h('#0911','COVERED (by hand): tree, plant root and animal helix shapes','creature-forms-; NOW also the source shapes for chaos pick 1 tree-vein channels (CH1)',sims='CH1 tree-vein vs straight vs alternating channel sims')
h('#1021 #1036 #1051 #1055 #1059 #1065 #1075 #1078 #1079 #1159 #0965 #0966 #0968 #0972 #1026 #1039 #1043 #1219 #1184','COVERED (by hand): software, CUDA and Syldrun logic','filed PPA-14 / PPA-15 software families; Syldrun private files; HSYLCTL1 knob')
h('#1249 #1250 #1253','COVERED (by hand): Syldrun security shadows, interceptors, mazes, vetting clouds','filed PPA-14 / PPA-15; inventory item 29 (Syldrun security layers, private)')
h('#0080 ','HELD (space host; held for counsel)','HOLD-LIST')
h('#0082','COVERED (by hand): Pykrete-X','filed PPA-2 / PPA-3')
h('#0023 #0045','COVERED (by hand): service trailer and mobile ER','filed PPA-1')
h('#0085','COVERED (by hand): Sunreach power question','original six filed set')
h('#0785 #0799 #0807 #0808 #0810','COVERED (by hand): tiers, single light lane, all shapes and letters','shape runs (h-symbols-, run-shapes-)')
h('     ','COVERED (by hand): earth-sheltered data center, raised cities, hexhive city','packet-B2-earth-sheltered-data-center (JX-PPA-050) S3 and raised sections')
h('','COVERED (by hand): disaster shelter use of the buried site','JX-PPA-050 shelter rooms 10793 (civil disaster use only)')
h('','NEWLY ADDED: faster concrete curing by drones, heaters or lasers during the build','combine knob NEW-CURE; DC build chain stage candidate',sims='DCX3 cure-time sim (Arrhenius maturity, worst/mid/best)')
h('','NEWLY ADDED: paper-mache, origami or foam forms with inflatables; drones spray concrete','combine knob NEW-FORMS; DC raised sections and hall shells',sims='DCX4 form-pressure sim (hydrostatic concrete head on inflated forms)')
h('','NEWLY ADDED: underwater barge tunnel as undersea roadway, dug only as deep as needed','combine knob NEW-UNDERSEA-ROAD; vessel family cross-tie; DC undersea version (watch)',sims='VX4 depth-for-wave-quiet sim reused (R2 relation)')
h('       ','HELD (attometer / Planck probe stack, HOLD-LIST Dec 6; full-run-)','full-run-; HOLD-LIST')
h('                                   ','PRIVATE SCIENCE (logged to private-science; tested privately; never in packets or public files)','private-science/HYPOTHESES-PRIVATE.md; SUPER-COMBINE sealed private science section')
h('','IDEA/INSTRUCTION: hexagon vs pentagon wording note','JX-PPA-049 shell: hexagon faces catch light, pentagon faces are ports; consistent with the note, no fix')
h('','IDEA/INSTRUCTION: watch looped transformers for the software','watch list (software)')
h('','HELD (Syldrun security layers; inventory item 29; private)','private Syldrun files')
h(' ','COVERED (by hand): #382 material version approval; host examples','packet-382 v2; PN-9C v3 host examples')
h('','IDEA/INSTRUCTION: improve older items and use them toward unfiled and filed','applied: older rows carried as knobs in this combine')
# new since pause
h('','FIXED: rocket engine ground versions','HELD-B2-rocket-engine + this run RKT candidates',fix='old: HELD README said the words give no ground use and runs may not invent one | the words: lesser build-chain versions mixed with the other things, safe, space engine only to SpaceX / NASA / Space Force | fix: ground candidates RKT-G1..G4 simmed PENDING filing order (same day as the space version or after), engine core excluded',sims='RKT-G1..G4')
h('','FIXED: whale mouth word is baleen; mouth and tongue part of all anatomy','JX-PPA-B2F7 element B; tongue cross-tie PN-8E1',fix='old: packet built on baleen as an interpretation with card 1 | the words: baleen yes, mouth and tongue part of all anatomy | fix: card 1 closed; baleen confirmed; tongue named as P-level cross-tie')
h('  ','IDEA/INSTRUCTION: chaos uses applied wherever the run finds a fit; lists sent at once','CHAOS-PLACEMENTS.md (this run)')
h('   ','FIXED: chaos pick 1, coolant channels and mats in all the things plus public versions, tree-vein shapes, precision heating or cooling; mats sorted public-method vs the method','CHAOS-PLACEMENTS.md; JX-PPA-B2C scope',fix='old: packet had fin fields and a wall coolant path only, inventorship card open | the words: pick 1 yes in all the things plus public; mats public only if makeable publicly | fix: CH1 placements across all packets; mats sorted (a) public-method (b) the-method',sims='CH1, CH1-TREE, CH1-RESCORE')
h('  ','FIXED: chaos pick 2, waste-to-fuel mixing with targeted heating or cooling; isolating, slowing, plain trapping allowed; ion trapping public','JX-PPA-045 and JX-PPA-B2C',fix='old: sealed-word list blocked ion-trap and trapped-ion words outright | the words: ion trapping is public; only trapping tied to sealed items stays out | fix: plain trapping and batch holding allowed in packets; element-change trapping stays sealed',sims='CH2 mixing-time and hold sims')
h('','FIXED: chaos pick 3, snap-between-two-positions catchers tied to the underground site leftover energy only good for sensors ()','JX-PPA-050 vibration harvesters 10796 + JX-PPA-B2C harvester',fix='old: harvester packet had no host spectrum and no surge path | the words: noise dampening, cleaner sensor signals, counter-pulse to a surge diverted to reuse or held, inner and outer earth detectors | fix: CH3 placements with recapture ledger',sims='CH3, CH3-SURGE')
h(' ','FIXED: chaos pick 4, channels, coils and antennas along chaos curves; bit paths and pure-energy paths; all-in-one superfluid; re-score lower-tier shapes','CHAOS-PLACEMENTS.md; re-score table',fix='old: pointer only, not run | the words: pick 4 yes; less than top tier may surpass | fix: CH4 sims and breakeven re-score of every lower-tier shape',sims='CH4, CH1-RESCORE')
h('','FIXED: chaos pick 5, chaotic pipe flow for treatment mixing and wall scrubbing; making methods; clean while building','JX-PPA-046 and JX-PPA-B2C',fix='old: pipe-clogging flow pointer only | the words: precise mixing, fewer chemicals, cleaning while building | fix: CH5 sims',sims='CH5')
h('      ','IDEA/INSTRUCTION: BA seed filing question; do not resume the paused run; apply all new math and science','this run started fresh; BA candidate')
h('','IDEA/INSTRUCTION: HoldGate in a filed spec means trademark before publication or rename','ref-item-75 fold-in note (counsel)')
h('','FIXED: tiny BA seed sizing, heat-to-electric, placement last','BA candidate (this run)',fix='old: B2-DECLINED said no structure or conversion path, not built | the words: max size first, shapes and sizes by use, public heat-to-electric and/or the things, placement last | fix: BA-1..BA-4 sims; candidate packet with public growth cited only',sims='BA-1 max size, BA-2 spreader, BA-3 converter pairing, BA-4 shapes')
h(' ','FIXED: all-in-ones not sealed (crystal all-in-one PC, fluid or gel all-in-one, GEM all-in-one); GEM stun side sealed','JX-PPA-048, JX-PPA-049; sealed sort',fix='old: some lists grouped all-in-ones with sealed items | the words: all-in-ones are not sealed, GEM has a sealed side | fix: all-in-ones allowed in packets; GEM stun stays sealed')
json.dump(H,open(RUN+'step4/hand_classes.json','w'),indent=1)
# row classes from OLDER-ROWS + packets
R={}
for k,v in P.items:
    for n in v['rows']: R[n]=dict(where='%s (%s)'%(v['docket'],k),status='IN PACKET + COMBINE' if k not in ('RKT','BA') else 'CANDIDATE + COMBINE (pending filing order or new packet)')
txt=open(ROOT+'OLDER-ROWS-AUDIT-DEC10.md').read
sec=None
for l in txt.split('\n'):
    m=re.match(r'^## (FILED|PARTLY FILED|UNFILED|SEALED or HELD)',l)
    if m: sec=m.group(1); continue
    m=re.match(r'^\| INV0*(\d+) \| ([^|]+)\| ([^|]+)',l)
    if m and sec and m.group(1) not in R:
        R[m.group(1)]=dict(where='OLDER-ROWS-AUDIT: '+sec+' - '+m.group(3).strip[:120],status=sec+' (older-rows audit) + IN COMBINE' if not sec.startswith('SEALED') else 'SEALED or HELD: private run only')
json.dump(R,open(RUN+'step4/row_classes.json','w'),indent=1)
print(len(P),len(H),len(R))
