import json,csv,collections
S='/workspace/legal/09-new-ideas/run-pick5-/sealed/'
# (id, title (name level, from the sealed index), category, flags, reason, path)
a='A';b='B';c='C'
I=[
('S-A','antimatter trap for shaping',b,'SOT','public physics says not feasible as a making tool; measuring use is already public (nothing to file)','keep sealed'),
('S-B','invisibility and heat-signature stealth',b,'ITAR,EAR,181','broadband cloak not real; only narrow-band concealment; weapons-adjacent','keep sealed; lawyer'),
('S-C1','military cloaking / adaptive camouflage',b,'ITAR,EAR,181','signature reduction is export-controlled; civilian twin (#317) carries the value','keep sealed; file civilian twin only'),
('S-C2','military heat-signature masking',b,'ITAR,EAR,181','IR signature reduction is export-controlled','keep sealed'),
('S-C3','engine-area decoy',b,'ITAR,EAR,181','military-only countermeasure, concept level by policy','keep sealed; never file'),
('S-C4','see-through military airframes',b,'ITAR,EAR','civilian transparent-panel twin is open','keep sealed; file civilian twin only'),
('S-D1','hardened all-terrain sections',b,'ITAR,EAR','hardening deltas over the open kits are the military part','keep sealed; lawyer'),
('S-D2','amphibious ship-to-shore variant',a,'EAR','civilian disaster / amphibious twin is public-equivalent','file civilian twin; military wording stays sealed'),
('S-D3','space servicer / tug with grapplers',a,'ITAR XV','civil on-orbit servicing and tugs are public today','file civilian twin; counsel on ITAR first'),
('S-D4','signature-managed variant',b,'ITAR,EAR,181','builds on S-C2','keep sealed'),
('S-D5','EMP / radiation / cyber hardening of control layer',b,'ITAR,EAR,TS','Syldrun control layer rule: stays trade secret','keep sealed'),
('S-E1','single-fuel multi-fuel SOFC energy section',a,'EAR','multi-fuel SOFC is public; civilian twin exists','file civilian twin'),
('S-E2','forward-base / island fuel-and-power kit',a,'EAR','civil microgrid and disaster power twin','file civilian twin'),
('S-E3','low-heat power module',b,'ITAR,EAR','signature-driven','keep sealed'),
('S-E4','ship / carrier hybrid power (nuclear named)',b,'ITAR,EAR,AEA','nuclear propulsion named; civilian hybrid ship power can ride in S-E1 / S-E2 family','keep sealed'),
('S-E5','fuel-choice router and hardened control',a,'EAR,TS','generic fuel router is public-equivalent; control layer excluded','file generic router only; Syldrun excluded'),
('S-E6','aluminium + seawater power for sea units',a,'EAR','aluminium-seawater cells are public','file civilian twin'),
('S-F1','base / port hardening kit',a,'EAR','civil storm and coastal hardening twin','file civilian twin'),
('S-F2','sensor delivery',a,'EAR','civil sensor drop twin','file civilian twin'),
('S-F3','space relay',a,'EAR','civil comms relay twin','file civilian twin'),
('S-F4','fleet routing',a,'EAR','civil routing is public-equivalent','file civilian twin'),
('S-F5','orbital / missile delivery',b,'ITAR,EAR,181','weapons-adjacent delivery','keep sealed; never file'),
('S-F6','nuclear (storm line)',b,'AEA,ITAR','nuclear with weapons-adjacent context','keep sealed; lawyer'),
('S-F7','hostile weather modification',b,'ENMOD,OST','prohibited by treaty','keep sealed; never file'),
('S-G1','rapid field fortification',a,'EAR','civil hardened construction twin','file civilian twin'),
('S-G2','hardened mega-builder, extending legs',b,'ITAR,EAR','contested-site hardening','keep sealed'),
('S-G3','climbing swarm for inspection / breaching',b,'ITAR,EAR','breaching use is the sensitive part','keep sealed; file inspection twin only if counsel agrees'),
('S-G4','mobile self-supplying hive base',a,'EAR','civil mobile base twin','file civilian twin'),
('S-H','storm-weakening carriers (military)',b,'ITAR,EAR,ENMOD','weather-weapon adjacency; civilian coastal pieces are in PPA-19','keep sealed'),
('S-I1','breaching / obstacle clearance',b,'ITAR,EAR','military engineering','keep sealed'),
('S-I2','CBRN / hazmat handling and decon set',a,'EAR','civil hazmat twin','file civilian twin'),
('S-I3','logistics / cargo and recovery heads',a,'EAR','civil logistics twin','file civilian twin'),
('S-I4','underwater / EOD-adjacent heads',b,'ITAR,EAR','EOD-adjacent','keep sealed; counsel first'),
('S-J1','hazardous / chemical waste handling',a,'EAR','civil twin','file civilian twin'),
('S-J2','UXO / war-debris clearance',b,'ITAR,EAR','EOD-adjacent; humanitarian twin possible','keep sealed; counsel first'),
('S-J3','nuclear waste handling and disposal',c,'AEA,NRC','civilian nuclear; treaty and NRC / DOE review','lawyer first'),
('S-J4','space launch of hazardous waste',b,'OST','treaty problems, almost certainly not viable','keep sealed'),
('S-K1','hardened strategic water reserves',a,'EAR','civil resilience twin','file civilian twin'),
('S-K2','forward-deployable desal + install packs',a,'EAR','civil disaster desal twin','file civilian twin'),
('S-K3','dual-use tunnel corridors',a,'EAR','civil utility corridor twin','file civilian twin'),
('S-K4','defence of desal / SCADA against attack',b,'EAR,TS','control and cyber layer','keep sealed'),
('S-L1','high-intensity beam modes',b,'ITAR,OST','dazzle / blinding use','keep sealed'),
('S-L2','beams at non-consenting spacecraft',b,'ITAR,OST','ASAT flags','keep sealed; never file'),
('S-L3','military forward-base power by beam',a,'EAR','beamed power to the field is public-equivalent','file civilian twin'),
('S-L4','personnel recovery in space with rescue spiders',a,'EAR','civil rescue twin is open','file civilian twin'),
('S-L5','nuclear (beam line)',b,'AEA,ITAR','nuclear named only','keep sealed'),
('S-L6','portable beamed-power receivers for field use',a,'EAR','civil twin','file civilian twin'),
('S-L7','hardened jam-resistant beam control',b,'ITAR,EAR,TS','control layer','keep sealed'),
('S-L8','solar-electric space tugs, military use',a,'EAR','solar-electric tugs are public','file civilian twin'),
('S-M1','concentrated-beam modes from ring sections',b,'ITAR,OST','weaponizable','keep sealed'),
('S-M2','shading / dimming of a region or body',b,'ENMOD,OST','treaty flags','keep sealed; never file'),
('S-M3','control of power supply as leverage',b,'ITAR,OST','coercive use','keep sealed'),
('S-M4','ring sections used against spacecraft',b,'ITAR,OST','ASAT flags','keep sealed; never file'),
('S-M5','nuclear (ring line)',b,'AEA','nuclear named only','keep sealed'),
('S-N1','airlift of armed / hardened sections',b,'ITAR','military','keep sealed'),
('S-N2','contested-zone insertion / extraction',b,'ITAR','military','keep sealed'),
('S-N3','lift-jet assault variant',b,'ITAR','military','keep sealed'),
('S-N4','signature-managed carrier',b,'ITAR,EAR,181','builds on S-C','keep sealed'),
('S-O1','energetic materials / propellant question',b,'ITAR,EAR','energetic materials','keep sealed'),
('S-O2','forward-base fuel independence',a,'EAR','civil twin','file civilian twin'),
('S-O3','dual-use garbage processing (hazardous / war debris feed)',a,'EAR','civil hazardous-waste twin','file civilian twin'),
('S-O4','military uses of mobile kit modules and drivers',a,'EAR','civil versions are in PPA-19 v2','file civilian twin (already in PPA-19)'),
('S-P1','military targeting / covert surveillance by spider drones',b,'ITAR,EAR','surveillance of people','keep sealed'),
('S-CR','creature-form military uses',b,'ITAR,EAR','named only','keep sealed'),
('S-CR2','mantis-strike military aspects',b,'ITAR,EAR','weapon aspects','keep sealed'),
('S-CR3','crowd-control / military tail tools',b,'ITAR,EAR','crowd control','keep sealed'),
('S-BAIT-M','military / surveillance uses of bait options',b,'ITAR,EAR','surveillance of people','keep sealed'),
('S-SIZE-M','military vehicle / route aspects of size compliance',a,'EAR','civil size and route study is public-equivalent','file civilian twin'),
('S-REGEN-M','regeneration applied to military-line units',a,'EAR','civil regeneration is generic','file generic regeneration only'),
('S-BIO','bio-hazard directions',b,'BWC','out of scope, never developed','keep sealed; never file'),
('S-CHIP-M','military uses of the chip line',b,'ITAR,EAR','named only','keep sealed'),
('S-GECKO-M','military / surveillance uses of wall climbers',b,'ITAR,EAR','named only','keep sealed'),
('S-SH-SPACE','hostile-craft interception with shield and creature units',b,'ITAR,OST','weapons-adjacent','keep sealed; never file'),
('LANE-FUSION-PROP','fusion and fast plasma propulsion lane',b,'AEA,ITAR,181','fusion plus export-controlled propulsion; may trigger secrecy order','keep sealed; lawyer'),
('LANE-GRAV-TIME','gravity / time-crystal lane',b,'none','most parts did not hold up; operable-device problem; open parts already moved to PPA-18','keep sealed'),
('LANE-MESH-D','mesh defence lane (passive sensing)',b,'ITAR,EAR','early-warning style sensing; government handling possible','keep sealed; lawyer'),
('LANE-MESH-X','mesh offensive lane',b,'ITAR,EAR','weapons','keep sealed; never file'),
('LANE-MESH-D2','mesh defence lane 2',b,'ITAR,EAR','defence','keep sealed; lawyer'),
('NUC-N1','site steam extraction driving absorption cooling',c,'AEA 2181(c)','civilian site-level, non-reactor side use; possible 180-day report duty (may be met by an application filed in time)','lawyer first, or provisional with counsel OK'),
('NUC-N2','ice / thermal store for a flat-running site',a,'none','works with any firm power source; file WITHOUT nuclear wording as a general thermal store','file civilian twin, nuclear wording removed'),
('NUC-N3','radiation-tolerant fibre sensing, advisory',c,'AEA 2181(c),EAR','civilian instrumentation; may be useful in atomic-energy utilization; DOE / export check','lawyer first, or provisional with counsel OK'),
('NUC-N4','boron-nitride away from neutron fields (a rule)',b,'none','a design rule, no standalone filing value','keep as note'),
('NUC-PTR','nuclear conceptual control / safety pointers (106 lines)',b,'AEA,TS','conceptual control and safety links; no reactor design','keep sealed'),
('NUC-REGEN','self-heal / dormancy applied to nuclear (pointer)',b,'AEA','pointer only','keep sealed'),
]
cnt=collections.Counter(x[2] for x in I)
nuc=[x for x in I if 'AEA' in x[3] or x[0].startswith('NUC')]
mil=[x for x in I if not x[0].startswith('NUC')]
T={'trade_secret_pointers':34,'note':'rows #30, #296-#299, #306-#315 (15), TS-OLD01..14 (14), TS-MC1/MC2/LY1/TR1/ST1 (5): stay secret, not classified further'}
out={'items':len(I),'military_lines':len(mil),'nuclear_items':len(nuc),'by_category_all':dict(cnt),
     'military_by_cat':dict(collections.Counter(x[2] for x in mil)),'nuclear_by_cat':dict(collections.Counter(x[2] for x in nuc)),
     'nuclear_ids':{k:[x[0] for x in nuc if x[2]==k] for k in 'ABC'},'category_ids':{k:[x[0] for x in I if x[2]==k] for k in 'ABC'},'trade_secrets':T,
     'civilian_nuclear_file_candidates_c':[x[0] for x in I if x[2]=='C']}
json.dump(out,open(S+'sealed-review-counts-.json','w'),indent=1)
with open(S+'SEALED-REVIEW-.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['id','name-level title','category','flags','reason','path']); [w.writerow(x) for x in I]
md=['# SEALED REVIEW  — military and nuclear items (PRIVATE, mode 600; names only; open only by project and counsel)\n',
'Sat Nov 28, 2026 (Pacific time). The OK:  "." Read internally from the sealed index files only. **No designs, figures, recipes or targets are written here.** optional judgment, not legal advice; counsel (counsel intake Dec 7, then a patent lawyer) decides.\n',
'**Categories.** (A) likely coming anyway or public-equivalent: the **civilian or public-equivalent twin** is a candidate to move out for filing; the military-use wording itself stays sealed. (B) too advanced, too sensitive, treaty-limited or no filing value: keep sealed. (C) civilian nuclear: could be filed, but with DOE / secrecy-order risk and 42 USC 2181 limits, so counsel first (lawyer) unless decision open otherwise.\n',
'| ID | Item (name level) | Cat | Flags | Why | Path |\n|---|---|---|---|---|---|']
for x in I: md.append('| %s | %s | %s | %s | %s | %s |'%x)
md.append('\n## Counts\n')
md.append('Items reviewed: %d (military lines %d, nuclear-flagged %d, overlap where a military line names nuclear). Category A %d, B %d, C %d. Trade-secret pointers (not classified, stay secret): %d.\n'%(len(I),len(mil),len(nuc),cnt['A'],cnt['B'],cnt['C'],34))
md.append('Nuclear-flagged: A %d, B %d, C %d.\n'%tuple(out['nuclear_by_cat'].get(k,0) for k in 'ABC'))
md.append('## Rules applied\n- Weapon-only inventions are not patentable under 42 USC 2181(a); weapon-related nuclear items stay sealed (B).\n- 42 USC 2181(c): an invention useful in the production or utilization of special nuclear material or atomic energy needs a report to the Commission (DOE now) unless it is described in a patent application filed within 180 days after the owner first had reason to believe it is useful; the USPTO may notify the Commission. If N1 and N3 date from Nov 17 to Nov 19, 2026, 180 days ends about **May 16 to May 18, 2027** (ASSUMED dates; counsel to confirm which applies and whether a provisional counts).\n- 35 USC 181: any filing that touches signature, EW, propulsion, nuclear or weapons subject matter can draw a secrecy order; foreign-filing licence (35 USC 184) does not cover export of technical data to a partner.\n- ITAR and EAR: giving drawings to a foreign partner or tester is an export.\n- Syldrun control layer and project\'s making methods stay trade secrets (T).\n- Release path the owner set: the factory later (); release policy .\n')
md.append('## Partner-for-each-secret strategy ( idea) — question for counsel, not a decision\n- the owner may need a different partner for each secret if money is short, so no one partner holds the whole method (layered secrets with the kill / owner-code methods, see MANUFACTURING-STRATEGY-SEALED).\n- Ask: contract structure for each partner (NDA plus manufacturing / IP agreement, tolling versus joint venture versus field-of-use exclusive licence); how to keep trade-secret status ("reasonable measures"); who owns improvements a partner makes; export-control and foreign-ownership checks (CFIUS) per partner; what to do if a secret sits unused and others catch up (file the civilian twin earlier to fix a date).\n- Honest note: a partner for every secret multiplies the leak paths; fewer, better-checked partners and filing civilian twins may protect more than many secret partners.\n')
open(S+'SEALED-REVIEW-.md','w').write('\n'.join(md))
print(json.dumps({k:out[k] for k in ('items','military_lines','nuclear_items','by_category_all','military_by_cat','nuclear_by_cat')}))
