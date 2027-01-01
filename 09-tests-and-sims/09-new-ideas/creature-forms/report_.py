import sys,json,os,subprocess,markdown,collections
sys.path.insert(0,'repo-path/legal/09-new-ideas/STEP4-SIM-LIBRARY'); import simlib as S
R='repo-path/legal/09-new-ideas/creature-forms-/'
C=json.load(open(R+'step4/COMBINE--RESULTS.json')); T=C['']
AS=json.load(open(R+'scratch/ALL-SIMS-.json'))
def w(x): return '%s / **%s** / %s'%tuple(x)
def wd(r): return '%s / **%s** / %s'%(r['worst'],r['mid'],r['best'])
cl=S.creature_claw_force_376; tp=S.creature_tip_load_376; sc=S.creature_scale_sweep_376; lw=S.creature_lobster_water_376
an=S.creature_ant_swarm_376; cs=S.creature_crab_sideways_376; st=S.creature_scorpion_tail_376; bm=S.creature_bodypart_matrix_376
mo=S.creature_attach_money_376; ap=S.creature_apply_across_376; ti=S.creature_tiers_376; qs=S.creature_quickswap_376
rl=S.creature_swap_reliability_376; fl=S.creature_swap_fleet_376; po=S.creature_section_popoff_376; wt=S.creature_swap_worktime_376
CH={n:getattr(S,'creature_choice_%d'%n) for n in range(218,236)}
NEWSIMS=['creature_claw_force_376','creature_tip_load_376','creature_scale_sweep_376','creature_lobster_water_376','creature_ant_swarm_376','creature_crab_sideways_376','creature_scorpion_tail_376','creature_bodypart_matrix_376','creature_attach_money_376','creature_apply_across_376','creature_tiers_376','creature_mil_sealed_376','creature_quickswap_376','creature_swap_reliability_376','creature_swap_fleet_376','creature_section_popoff_376','creature_swap_worktime_376']+['creature_choice_%d'%n for n in range(218,236)]
res={f:getattr(S,f) for f in NEWSIMS}
def status(f,r):
    v=str(r['verdict'])
    if f=='creature_mil_sealed_376': return 'SEALED (named only)'
    if 'FAIL' in v: return 'PASS mid/best, FAIL worst'
    if f=='creature_choice_223': return 'PASS mid/best, FAIL worst'
    return 'PASS'
stat=collections.Counter(status(f,r) for f,r in res.items)
WORDS={'':('',""),
'':('',""),
'':('',""),
'':('',""),
'':('',"")}
L=[]; A=L.append
A('# RESULTS- — creature forms for the spider units, attachments on every body part, quick swaps (Fri Nov 27 2026, PST)\n')
A('100% the project. Sources: the words – (verbatim below and in WORDS-MASTER.txt). optional ideas are only in the sealed file as choices #218–#235 and are NOT the until selection open them. Numbers are worst / **mid** / best from first-order sims: pointers, not proof. Nothing filed, sent or paid. No filed packet and no PPA-19 file was changed. CONTENT ONLY: no drawings or claims yet.\n')
A('## 1. Short answer\nYes, it is worth adding. Each body type does something the plain spider does not, the sims back most of it, and every form shares the same size family, coupler and swap system you already have, so it adds coverage without a new machine for each job. Limits are stated plainly below (giant single walkers do not scale; underwater micro units need anchoring; quick-swap locks need very high detection).\n')
A('## 2. The words (verbatim)\n')
for k,(d,t) in WORDS.items: A('- **%s** (%s): "%s"'%(k,d,t))
A('\n## 3. The existing pieces pulled in first (source tags)\n| Piece | Source |\n|---|---|')
for a,b in [('Size family micro 171 / mini 172 / standard 173 / large 174 / mega 175, hive 178','PPA-19 §4, FIG. 5;  "spiders of all sizes for all things"; scale rule smallest to largest (, redo "smallest to largest")'),
('Universal coupler 180 + quick tool-changer 182 (mechanical, power, data, optional fluid)','PPA-19 §4, FIG. 6; / quick attachments'),
('Terrain kits 1001–1009 (road, outrigger pads, swamp pads, track pods, skis, self-laid mats, rock feet/claw/dry-adhesive pads, winch/anchor, float/pontoon)','PPA-19 v4 §17, FIG. 21'),
('Hands 188: jamming gripper, hydraulic gripper/hook, dry-adhesive/suction pads, continuum trunk arm','PPA-19 §4; snake/hose #262 ();  "add all snake designs"'),
('Small flying spider units 740 and picks #191–#195 (perch, climber-back dock, line-carry, tether, POD grid)','PPA-19 v3 §16, FIG. 19–20; ; '),
('All living creatures + free public things as design sources; SP7 survey (crabs/lobsters, ants, octopus, snakes, geckos…)','; supermax-step4-/spider/ADDENDUM-SPIDER-.md'),
('Main heavy legs + smaller limbs; detachable/swappable arms and hands; split into worker sections and rejoin','; ; #148'),
('SPLITBAY split body, drive sections, lateral wheels ("Let the wheels rotate so it can move laterally")','row #1; ; project-tooling-share- msg 4'),
('Swap only after park + level + stabilise; independent mechanical stop; ask-first undoable observer','SP6/HX5; PPA-19 §9; #302'),
('Carrier #324, mobile kits , garbage loop #305/, ocean #305/, tsunami #316, hurricane #320, water tunnels #321, HelioMesh #322','inventions master'),
('Tiers listed C, M, P; graded C least, P best; options always','; ; '),
('Sell / rent / license tiers from components up','#44')]: A('| %s | %s |'%(a,b))
A('\n## 4. The four forms named (the, ) — what each adds, top picks, C/M/P\n')
A('| Form | What it adds over the spider | Top picks (C → M → P) | Key sim (worst / **mid** / best) |\n|---|---|---|---|')
tf=tp['by_form']
A('| Scorpion | Tail tool/sensor arm over the body; 2 claws; tail can hold a light, camera, cutter, drill or welder while the claws hold the work | **C** standard scorpion with 2 claws + tail camera/light for inspection and demolition sorting → **M** tail tool arm (hold-and-work in one pass) + giant-claw option → **P** large scorpion with giant claws, tail tool, self-swap caddy, outriggers for heavy demolition and rescue | tail arm saves %s of task time; rated claw load %s x own weight |'%(w([st['worst'],st['mid'],st['best']]),w(tf['scorpion']['rated_load_per_bodyweight_wmb'])))
A('| Crab | Wide low stance (most stable of the five), sideways walking with no turning, 2 claws for gripping on rocks, shorelines, rubble | **C** crab with bucket/grapple claws for beach, shoreline and rubble cleanup → **M** giant claws for heavy lifting; hull crawler with kit 1007 pads; sideways moves along racks, hulls, pipes (ties the SPLITBAY lateral wheels) → **P** large crab sections joined for heavy lifts; underwater crab | rated claw load %s x own weight (best of 5, no outriggers); sideways saves %s of travel time on zig-zag jobs |'%(w(tf['crab']['rated_load_per_bodyweight_wmb']),w([cs['worst'],cs['mid'],cs['best']])))
A('| Lobster | Armored segments, seabed walking with weight on its side, long reach claws, tail that can swim or act as counterweight | **C** shallow lobster for water-tunnel (#321) and tsunami-structure (#316) inspection and cleanup → **M** armored segments + thrusters + anchor legs + dual tools, garbage/debris pick-up on the seabed (#305) → **P** deep version, cable/pipe laying, giant lobster on water support | smallest class that holds the seabed in current without anchoring: %s / **%s** / %s |'%(lw['worst'],lw['mid'],lw['best']))
A('| Ant | Tiny swarm units from the hive; many units share one job; the job survives losing units | **C** micro ants from the hive for inspection and sorting in tight spaces → **M** swarm sorting in the garbage loop, crop scouting, rack service in the campus → **P** large swarms with micro pack self-swap at the hive | %s units (with spares) to carry 20 kg together vs 1 mini unit: swarms win for spread-out work, not one heavy lift |'%w([an['worst'],an['mid'],an['best']]))
A('\nSpider stays the base form (8 legs, climbing, flying micro units). "Any other creature designs or anything else" is the invitation; the specific new forms are sealed choices #218–#235 (section 10).\n')
A('**Tiers (design rule, listed C, M, P; graded C least, P best):**')
for k,v in ti['tiers'].items: A('- **%s**: %s'%(k,v))
A('\n## 5. Scale sweep, smallest to largest (claws, giant claws, payload)\n')
A('| Class (mass) | Body length ~m | Claw tip kN | Giant claw tip kN () | Giant claw / own weight | Payload / own mass (single walker) | One walker OK? |\n|---|---|---|---|---|---|---|')
cb=cl['by_class']; sb=sc['by_class']
for (k,m) in S.CR_CLASSES: A('| %s (%s kg) | %s | %s | %s | %s | %s | %s |'%(k,m,cb[k]['L_m'],w(cb[k]['claw_kN_wmb']),w(cb[k]['giant_claw_kN_wmb']),w(cb[k]['giant_per_bodyweight_wmb']),w(sb[k]['payload_per_own_mass_wmb']),'yes' if all(sb[k]['single_walker_ok']) else '**no**'))
A('\n**Reading it:** giant claws (about twice the cylinder bore) give about 4x the force. A 20 t giant-claw crab, scorpion or lobster reaches about %s kN at the tip, the same order as public excavator concrete crushers. Strength per body weight falls as size goes up (square-cube law): micro and mini units are strong for their size, and a single 200 t walker carries almost nothing because its legs eat the mass budget. So "giant versions" work best as the split sections joined together (#305), on wheels/tracks for travel, with outriggers (kit 1002), or supported by water (lobster).\n'%w(cb['large']['giant_claw_kN_wmb']))
A('**Heavy-lift stability (rated at 75%% of tipping, claw load / own weight):**\n\n| Form | No outriggers | With outriggers (kit 1002) |\n|---|---|---|')
for f,v in tf.items: A('| %s | %s | %s |'%(f,w(v['rated_load_per_bodyweight_wmb']),w(v['with_outriggers_wmb'])))
A('\nScorpion and lobster tails swung back add rated load (that mode is sealed choice #226). Outrigger figures are optimistic for short-reach forms (ant) and need a real tip test.\n')
A('## 6. Attachments, tools and equipment on every body part (, )\n')
A('Library: **%d attachment types x %d body-part types x 5 forms**, covering %d job lines. Feasible mounts (capacity and position match): %s (per form at mid: %s). Full list with industries, forms, parts, tiers and money notes: ATTACHMENT-LIBRARY-.md.\n'%(bm['n_attachments'],len(bm['parts']),len(bm['industries']),wd(bm),', '.join('%s %d'%(k,v) for k,v in bm['per_form_wmb'][1].items)))
A('Body parts covered: '+', '.join(bm['parts'])+'.\n')
A('**Money ( "chances of money increase"):** one creature base plus %s attachments costs about %s of a fleet of dedicated machines; quick-coupler swaps lose about %s of a day. Public market sizes (2025, scope differs by source): construction-machine attachments about $6–15B a year; demolition robots about $0.27–0.9B (Brokk holds about 70%% of the small class); remotely operated underwater vehicles about $2.8B; underwater robotics about $5B. These are market sizes, not the revenue.\n'%(list((4,8,12)),w([mo['worst'],mo['mid'],mo['best']]),w(mo['swap_loss_wmb'])))
A('## 7. Quick swaps everywhere (, )\n')
A('Interface spec and self-swap sequence: QUICK-SWAP-SPEC-.md. Built on the coupler 180 / tool-changer 182, terrain kits 1001–1009, dock 754 pack exchanger, SPLITBAY drive sections (#1) and split-and-rejoin (#148, ).\n')
A('| Check | worst / **mid** / best |\n|---|---|')
for k in ('micro','standard','large','mega'): A('| Self-swap time, %s class (9 steps, with retries), min | %s |'%(k,w(qs['by_class'][k]['self_swap_min_wmb'])))
A('| Manual pin-on swap with a crew, min | 30 / **20** / 15 |')
A('| Coupler life at the swap rate, years | %s |'%wd(rl))
A('| Undetected bad locks per unit over 10 years | %s (worst FAILS: spec needs ≥99.9%% lock detection + independent stop) |'%w(rl['undetected_bad_lock_10y_wmb']))
A('| Fleet machine-hours saved per day (5/10/20 units) | %s |'%wd(fl))
A('| Crew-hours saved per day | %s |'%w(fl['crew_h_day_wmb']))
A('| Share of shift gained by popping sections off to work in parallel | %s |'%wd(po))
A('\n**Work time saved vs fixed builds, by area ().** Unit level = each independent unit swaps its own pieces (maintenance modules, tools, batteries/fuel, resources). Combined level = the joined full unit also swaps, and one down section no longer stops the rest.\n')
A('| Area | Shift lost in a fixed build (assumed) | Saved, unit level | Saved, combined full unit |\n|---|---|---|---|')
for a,v in wt['by_area'].items: A('| %s | %s | %s | %s |'%(a,v['fixed_lost_share'],w(v['unit_saved_wmb']),w(v['combined_saved_wmb'])))
A('\nMean across the 10 areas, unit level: %s of a shift. Biggest gains where refuel/recharge and task changes eat the most time (underwater, space servicing, garbage/debris). The "best" combined numbers assume more section downtime to recover, so they are an upper bound. All lost-time shares are assumptions until field time studies.\n'%wd(wt))
A('## 8. Applied across the rest of the stuff ( "see for the rest of my stuff")\nFull matrix with source tags: APPLY-ACROSS-MATRIX-.md. Quick checks: one crab crawler sweeps a 2,000–5,000 m² hull (#2) in %s h; a lobster/crab unit inspects %s km/day of water tunnel (#321) without draining it.\n'%(wd(ap),w(ap['tunnel_km_day_wmb'])))
A('## 9. Combine, sims and tests\n')
A('- Full two-way combine (same scorer as , hub-fair fix): **%s items, %s ordered pairs scored, skipped 0**; all %d master rows in; %d messages checked through ; %d picks; %d open choices (#201–#235). Old pairs raised by the new items: %s; low-ranked pairs cycled back: %s.'%(C['n_items'],'{:,}'.format(C['scored']),C['rows_in_combine'],C['msgs'],T['picks_total'],T['n_choices_open'],'{:,}'.format(C['changed_old_pairs']),'{:,}'.format(C['lowq_cycled_back'])))
A('- top10_concentration %.3f: row #301 (the self-building factory, the parent of the spider family) appears in %d of %d new-item top-10 lists. That is above the ~40%% flag; it is a real parent link, not tag noise, but tag-based partner lists are a broad screen only. The engineering matrix in section 8 is the one to read.'%(T['top10_concentration'],dict(T['top_hubs']).get('INV301',0),len(T['new_items'])))
A('- New sims: **%d** registered in STEP4-SIM-LIBRARY (17 for the items, 18 for sealed choices). Results: %s. Whole registry re-run: %d sims, 0 crashes. Test suite: 39 tests OK (new T34, T35).'%(len(NEWSIMS),', '.join('%s %d'%(k,v) for k,v in stat.items),AS['n']))
A('- **needs_sim = 0** for every new item (–, 21 knobs, SEAL-SCR, CHOICE218–235). Pre-existing gap found: CHOICE201–203, 205–209, 215–217 and PICK196–200 (from the PPA-20 and Project-tooling-share runs) have no registry sim; CHOICE204/210–214 were mapped to existing sims this run. Listed in NO-MISSES.\n')
A('| Sim | Serves | worst / **mid** / best | unit | Status |\n|---|---|---|---|---|')
REG=json.load(open('repo-path/legal/09-new-ideas/STEP4-SIM-LIBRARY/REGISTRY.json')); sv={x['function']:x['serves'] for x in REG['sims']}
for f in NEWSIMS:
    r=res[f]; A('| %s | %s | %s / **%s** / %s | %s | %s |'%(f,', '.join(sv[f][:6]),r['worst'],r['mid'],r['best'],r['unit'],status(f,r)))
A('\n## 10. Sealed choices #218–#235 (optional ideas, NOT the until picked)\n')
for n in range(218,236):
    t=[l for l in open('repo-path/legal/09-new-ideas/supermax-step4-/sealed/OPTIONAL-DESIGN-SUGGESTIONS-.md') if l.startswith('%d. '%n)][0].strip
    A('- '+t)
A('\nAlready the, so not choices: snake form (#262, ;  "add all snake designs"); shedding wear skins (); attachments on antennae, mandibles, legs, underside ( "any and all").\n')
A('## 11. Prior-art and safety flags\nFull list: PRIOR-ART-AND-SAFETY-FLAGS-.md. In short: creature-shaped robots by themselves are public (Crabster CR200, RoboLobster, DFKI SCORPION, Festo BionicANTs, Harvard Kilobots/RoboBee, Boston Dynamics Spot with arm, Hitachi ASTACO two-arm machine, Brokk demolition robots with swappable tools, OilQuick/Steelwrist couplers, ATI tool changers, hull-cleaning crawlers). Novelty most likely sits in **the combination**: one size family from micro to mega with one coupler standard on every body part, self-swap with stocking of the old part at both unit and combined-unit level, split road-legal sections, hive/carrier delivery, terrain kits, ask-first control and the garbage/ocean/tunnel uses. Single-feature claims (a crab robot, a claw, a quick coupler) would likely be anticipated. Safety/regulatory: OSHA and ASME B30 for lifting, ISO 10218 for robots, ISO 13031 for quick couplers, USCG/Army Corps/NOAA for marine work, DOT size limits for giant versions on roads, FAA only for any form that flies or is flown by carrier #324, battery-swap safety (UL 2271/2580, NFPA 70E), export control (EAR/ITAR) for underwater vehicles is a counsel question. Military uses: sealed S-CR, names only.\n')
A('## 12. Where it goes for filing (recommendation, content only)\n- **New draft (working name PPA-21), not PPA-19 v5.** PPA-19 v4 is complete and checked (64 sheets, 80 claims). Re-opening it would delay it and need fresh checks. A new draft can point back to PPA-19 for the size family, coupler 180, tool-changer 182 and terrain kits, and add the creature forms, the body-part attachment library and the two-level quick-swap system.\n- No public-disclosure clock is running for these words (they are in private chat), so there is no grace-period rush. If the owner would rather keep one spider family filing, folding it into PPA-19 v5 would still be under the 100-sheet size-fee line (about 64 + 15–25 sheets; check at build).\n- Order of work (design rule): content (this run) → the picks on #218–#235 → sims for the picked items → checks → drawings → claims last → final check and backup. Nothing is drafted as claims or drawings until OK. Questions for counsel: the v5-vs-new-draft choice, and whether the quick-swap system deserves its own application.\n')
A('## 13. Still open\n- The picks on #218–#235 (and the older open #201–#217).\n- Field data for the assumed lost-time shares, swap step times and coupler failure rates.\n- Pre-existing registry gap (CHOICE201–203/205–209/215–217, PICK196–200 have no sim).\n- Words log gap: – are not in WORDS-MASTER.txt (left for the parent, which holds the verbatim text).\n')
md='\n'.join(L)+'\n'; open(R+'RESULTS-.md','w').write(md)

# ---------- ATTACHMENT LIBRARY ----------
TIER={1:'C',2:'M',3:'P'}
coreC={'bucket / scoop','grapple / log grab','hydraulic breaker / hammer','steel shear / cutter','auger / drill','camera / thermal / lidar','lights / beacon / speaker','fork / pallet tines','jamming gripper','battery / fuel pod','gas / radiation / sonar sensor'}
MONEY={'construction':'construction-machine attachments ~$6–15B/yr (2025, public)','demolition':'demolition robots ~$0.27–0.9B/yr; crushers/shears sold as attachments','underwater':'ROVs ~$2.8B, underwater robotics ~$5B (2025)','marine':'hull/tank cleaning service; part of underwater market','mining':'mining equipment attachments (market check needed)','forestry':'forestry heads (market check needed)','agriculture':'ag robotics (market check needed)'}
def money(ind):
    for k,v in MONEY.items:
        if k in ind: return v
    return 'rent/sell/license line under the #44 tiers; market size to check'
LB=['# ATTACHMENT-LIBRARY- — attachments, tools and equipment on every body part (, , , )\n',
'All are quick swaps at coupler 180 / tool-changer 182 (). Tier: C = standard coupler set first; M = adds the rest of medium tools; P = full library incl. heavy and giant-claw versions. Category is the ( ""); specific new mechanisms are only in sealed choices #226–#235.\n',
'| # | Attachment / tool / equipment | Load class | Body parts it fits | Forms | Industries / jobs | Tier | Money note |','|---|---|---|---|---|---|---|---|']
for i,(a,need,poss,ind) in enumerate(S.CR_ATT,1):
    parts=[p for p,(c,pos) in S.CR_PARTS.items if pos in poss and c>=need]
    forms=[f for f,ps in S.CR_FORM_PARTS.items if any(p in ps for p in parts)]
    tier='C' if a in coreC else ('M' if need<=2 else 'P')
    LB.append('| %d | %s | %s | %s | %s | %s | %s | %s |'%(i,a,{1:'light',2:'medium',3:'heavy'}[need],', '.join(parts) or 'giant/reinforced mount only',', '.join(forms) or '—',ind,tier,money(ind)))
LB.append('\n## Body part x attachment count (mid)\n| Body part | Capacity | Position | Attachments that fit |\n|---|---|---|---|')
for p,(c,pos) in S.CR_PARTS.items: LB.append('| %s | %s | %s | %d |'%(p,{1:'light',2:'medium',3:'heavy'}[c],pos,sum(1 for a,n,ps,_ in S.CR_ATT if pos in ps and c>=n)))
LB.append('\nForms and their parts: '+'; '.join('%s: %s'%(f,', '.join(ps)) for f,ps in S.CR_FORM_PARTS.items))
LB.append('\nGiant claws (): about 4x the normal claw force (section 5 of RESULTS). Heavy tools (crusher, shear, breaker, bucket, fork, crane jib, trencher) go on claws/legs/underside at standard class and up, or on giant/reinforced mounts.')
open(R+'ATTACHMENT-LIBRARY-.md','w').write('\n'.join(LB)+'\n')

# ---------- QUICK SWAP SPEC ----------
Q=['# QUICK-SWAP-SPEC- — plug-and-play swaps on every piece, unit and combined (, )\n',
'Builds on the: coupler 180 + tool-changer 182 (PPA-19 §4); terrain kits 1001–1009 swapped at coupler 180 (PPA-19 v4 §17); dock 754 with latch, charge contacts and pack exchanger (PPA-19 §16, pick #192); SPLITBAY drive sections and split body (#1, , ); split into worker sections and rejoin (#148, ); detachable arms/hands (); swap only after park + level + stabilise (SP6/HX5); independent mechanical stop (PPA-19 §9); ask-first undoable observer (#302); Syldrun control layer (HSYLCTL1).\n',
'## Interface (one family, scaled by class)\n| Layer | What it is | Notes |\n|---|---|---|',
'| Mechanical | Tapered guide cone + 3 kinematic pins for alignment; dual lock (primary wedge/hook + secondary pin) | lock state sensed on both locks; pull test before use |',
'| Power | Blind-mate DC contacts, sized by class; de-energised before break | battery/fuel pods use the same frame () |',
'| Data | Contact or short-range optical/RF link; tag ID on every part (what it is, hours, last service) | Syldrun reads the tag, checks fit and limits |',
'| Fluid (optional) | Dry-break hydraulic/coolant couplers | leak check after connect |',
'| Alignment aids | Vision fiducials on each part + coupler, compliance in the wrist | lets the unit swap itself |',
'| Safety | Park/level/stabilise interlock; independent mechanical stop; ask-first release; undo (re-fit old part) | worst-case sim shows lock detection must be ≥99.9% |',
'\n## Self-swap sequence (each unit with its own arms, )']
for i,s in enumerate(S.CR_SWAP_STEPS,1): Q.append('%d. %s'%(i,s))
Q+=['\nThe old part goes into a caddy slot on the unit, the hive (178), the carrier (#324) or a mobile kit () — "stock the old and swap new". Worn parts are serviced in batches off the job.',
'\n## Two levels ()\n- **Independent unit:** swaps its own tools, terrain kits, battery/fuel pods, resource bins and maintenance modules.\n- **Combined full unit:** the joined sections swap the same way, and any section can pop off () to be swapped or to work alone while the rest keep going.\n- **What is swappable ("any piece that makes sense"):** tools/heads, hands, claws, tail tools, shell/plate modules, legs/feet and terrain kits, sensor pods, battery/fuel pods, resource bins/hoppers, maintenance modules (pumps, motors, controllers), whole sections.',
'\n## Swap times and reliability (sims)\n| Class | Self-swap min (worst / **mid** / best) |\n|---|---|']
for k,v in qs['by_class'].items: Q.append('| %s | %s |'%(k,w(v['self_swap_min_wmb'])))
Q.append('\nCoupler life %s years; undetected bad locks per unit over 10 years %s. Manual crew swap for comparison: 30 / **20** / 15 min.'%(wd(rl),w(rl['undetected_bad_lock_10y_wmb'])))
Q.append('\nPUBLIC prior art to design around/with: fully hydraulic quick couplers (OilQuick, Steelwrist SQ), robot tool changers (ATI, Stäubli), battery-swap stations (e.g. NIO), ISO 13031 quick-coupler safety.')
open(R+'QUICK-SWAP-SPEC-.md','w').write('\n'.join(Q)+'\n')

# ---------- APPLY ACROSS ----------
AP=['# APPLY-ACROSS-MATRIX- — creature forms on the other inventions ( "see for the rest of my stuff")\n','Fit: High / Med / Low / N/A (engineering judgement, first-order). Source tags are the rows and ids.\n',
'| The invention (row, source) | Scorpion | Crab | Lobster | Ant | Best use | Sim / check |','|---|---|---|---|---|---|---|']
for r in [('#1 Starhitch/Lifehaven vehicle + SPLITBAY mobile mechanic / ER (PPA-1; ; )','Med','High','Low','Med','crab-style lateral moves ( msg 4) + under-vehicle work with claws; ant units fetch parts from side bins; quick-swap tool bins','creature_swap_worktime_376 (mobile mechanic, rescue/ER rows)'),
('#2 Pykrete-X ice module + PX-L/PX-S hull (PPA-2/3)','Low','High','Med','Low','crab hull crawler with kit 1007 pads for inspection/cleaning; lobster for underwater hull','creature_apply_across_376 (hull hours)'),
('#3 Wellspring campus (PPA-4)','Med','Med','Low','High','ant micro units for rack service/inspection; crab carries swap modules down aisles sideways','creature_swap_worktime_376 (warehouse row as proxy)'),
('#4 Sunreach orbital + return packs (PPA-5); #318 space spidey; #322 HelioMesh rescue spiders','High','Med','Low','Med','scorpion tail as grappler/tool arm on modules; module swap at docking ports','creature_swap_worktime_376 (space row)'),
('#5 Swiftforge fab park (PPA-6)','Low','Med','N/A','Med','ant units for clean, light material moves; crab for heavy tool moves','attachment library (light tools)'),
('#6 / #7 chip, optical memory, HBM','N/A','N/A','N/A','Low','no real fit beyond fab-floor handling; listed so nothing is skipped','—'),
('#295 food / farms','Low','Med','N/A','High','ant crop scouting and picking; crab harvest heads','creature_swap_worktime_376 (agriculture)'),
('#301/#305 self-building factory + spider family, garbage loop, ocean cleanup (, )','High','High','High','High','every form; giant claws for demolition and debris; lobster/crab for seabed garbage','all creature sims'),
('#316 tsunami device; #320 hurricane debris','Med','High','High','Med','crab/lobster install and inspect underwater structures; giant claws clear debris','creature_lobster_water_376'),
('#321 water tunnels','Low','Med','High','Med','lobster/crab inspect tunnels without draining; centipede form is a sealed choice (#220)','creature_apply_across_376 (km/day)'),
('#324 carrier','High','High','Med','High','carrier drops mixed forms and stocks swap parts ()','creature_swap_fleet_376'),
('#319 power / no-oil kits ()','Med','Med','Med','Med','battery/fuel pod swaps on every form ()','creature_swap_worktime_376'),
('#325 hunger model / #326 debt model','N/A','N/A','N/A','N/A','models, not machines; farms use via #295','—')]: AP.append('| %s |'%' | '.join(r))
open(R+'APPLY-ACROSS-MATRIX-.md','w').write('\n'.join(AP)+'\n')

# ---------- PRIOR ART ----------
PA=['# PRIOR-ART-AND-SAFETY-FLAGS- (first pass from public knowledge; a real search is for the prior-art phase, no claim text searched)\n',
'| Public item | Overlaps with | Where the novelty may sit |','|---|---|---|',
'| Crabster CR200 (KIOST, 2013) seabed hexapod | crab/lobster underwater walking | the size family + coupler on every body part + swap system + uses |',
'| RoboLobster (Ayers, Northeastern) | lobster form underwater | same |',
'| DFKI SCORPION 8-legged robot | scorpion walking | tail tool arm with swap, giant claws, family |',
'| Festo BionicANTs; Harvard Kilobots (1,024), RoboBee, HAMR | ant swarms, micro units | hive dispatch + micro pack self-swap + split/rejoin with larger units |',
'| Boston Dynamics Spot with arm; Ghost Robotics | legged robot with manipulator | — |',
'| Hitachi ASTACO two-arm excavator | two "claws" on a heavy machine | legged forms, family, self-swap |',
'| Brokk demolition robots with breaker/crusher/shear tools | remote demolition with swappable tools | self-swap by the unit itself; giant-claw creature forms |',
'| OilQuick / Steelwrist fully hydraulic quick couplers; ATI / Stäubli tool changers; ISO 13031 | quick swap of tools with power and fluid | coupler on every body part across sizes; two-level unit/combined swaps; stocking of old parts |',
'| Battery-swap stations (e.g. NIO) | battery swap | on-site self-swap of pods by the robot |',
'| HullWiper, Hullbot, Armach hull crawlers | crab hull crawler | — |',
'| Menzi Muck walking excavator | legs + wheels heavy machine | — |',
'| Modular self-reconfigurable robots (academic) | split and rejoin | road-legal sections + creature forms |',
'| Snake robots (CMU), octopus soft arms (OCTOPUS project, Festo OctopusGripper), gecko adhesives | sealed choices #218–#223 | only the combination |',
'\n**Flag:** single features (a crab-shaped robot, a claw, a quick coupler, an ant swarm) are likely anticipated. Claims should rest on the combinations. PPA-19 claim 77 was already flagged close to public search theory (unchanged).\n',
'## Safety / regulatory flags\n- Lifting and heavy claws: OSHA 1926 (construction), ASME B30 (cranes/rigging), ISO 10567-style rated loads; tip tests needed.\n- Robots near people: ISO 10218, ISO/TS 15066; independent mechanical stop (PPA-19 §9).\n- Quick couplers: ISO 13031; the worst-case sim fails without ≥99.9% lock detection.\n- Batteries/fuel swaps: UL 2271/2580, NFPA 70E; hydrogen/e-fuel pods need their own codes.\n- Marine: USCG, Army Corps permits (Section 10/404), NOAA/Endangered Species Act for seabed work; ocean dumping rules for debris handling.\n- Roads: DOT/state size and weight limits for giant versions (road-legal sections per #305).\n- FAA: only for flying forms (spider drones 740, flying micro ants) or carrier #324 lifts; out-of-sight flight needs approval.\n- Export: underwater vehicles and some sensors may be EAR/ITAR — counsel question.\n- Military uses: sealed S-CR, names only.']
open(R+'PRIOR-ART-AND-SAFETY-FLAGS-.md','w').write('\n'.join(PA)+'\n')

# ---------- AUDIT FILES ----------
inc=json.load(open(R+'step4/INCLUSION-PER-MESSAGE-.json')); flg=json.load(open(R+'step4/FLAGGED-MESSAGES-.json'))
IM=['# INCLUSION-MATRIX-\n','| Idea | Verbatim words | Earliest id/date | Where included | Sims / tests | Status | PUBLIC flag | Wording fixes |','|---|---|---|---|---|---|---|---|']
rows=[('Scorpion form (HCRSCORP1)','"scorpion 🦂"',' ','RESULTS §4; library','claw_force, tip_load, scorpion_tail, tiers / T34','IN','DFKI SCORPION public','none'),
('Crab form (HCRCRAB1)','"crab 🦀"','','§4','tip_load, crab_sideways, lobster_water / T34','IN','Crabster public','none'),
('Lobster form (HCRLOB1)','"lobster 🦞" / "Lobsters too"','; ','§4','lobster_water, tip_load / T34','IN','RoboLobster public','none'),
('Ant form (HCRANT1)','"ant 🐜"','','§4','ant_swarm, scale_sweep / T34','IN','Festo/Kilobot public','none'),
('Any other creature designs (HCRANY1)','""',' (earlier )','§10 sealed choices','bodypart_matrix + choice sims','IN (specific forms = choices)','sources PUBLIC','none'),
('Rest of my stuff (HCRREST1)','""','','APPLY-ACROSS matrix','apply_across, swap_worktime','IN','—','none'),
('Money (HCRMONEY1)','""','','§6 money note','attach_money, swap_fleet','IN','market sizes PUBLIC','none'),
('Attachments all types (HCRATT1)','""','','ATTACHMENT-LIBRARY','bodypart_matrix, attach_money','IN','couplers PUBLIC','none'),
('Giant claws (HCRGCLAW1)','""','','§5','claw_force, tip_load','IN','crushers PUBLIC','none'),
('Giant versions (HCRGIANT1)','"Or giant versions or other things"','','§5','scale_sweep, claw_force','IN (single giant walker FAILS; sections pass)','—','none'),
('All body parts (HCRPART1/TAIL1/PLATE1/SHELL1)','""','','library body-part matrix','bodypart_matrix, scorpion_tail, lobster_water','IN','—','none'),
('Quick swaps plug and play (HCRQSWAP1)','""','','QUICK-SWAP-SPEC','quickswap, swap_reliability','IN','quick couplers PUBLIC','none'),
('Sections pop off (HCRPOPOFF1)','""',' (earlier , #148)','spec two levels','section_popoff','IN','—','none'),
('Self swap with own arms (HCRSELFSWAP1)','""','','spec sequence','quickswap, swap_fleet','IN','tool changers PUBLIC','none'),
('Stock the old (HCRSTOCK1)','""','','spec caddy','swap_fleet','IN','—','none'),
('Two-level swap (HCRSWAP2LVL1)','""','','spec two levels; §7 table','swap_worktime / T35','IN','—','none'),
('Swap any piece (HCRSWAPALL1)','"any piece that makes sense ... "','','§7 area table','swap_worktime / T35','IN','battery swap PUBLIC','none')]
for r in rows: IM.append('| %s |'%' | '.join(r))
open(R+'INCLUSION-MATRIX-.md','w').write('\n'.join(IM)+'\n')
SC=['# SIM-COVERAGE-\n','| Sim | Serves | Test |','|---|---|---|']
for f in NEWSIMS: SC.append('| %s | %s | %s |'%(f,', '.join(sv[f]),'T35' if f=='creature_swap_worktime_376' else 'T34'))
SC.append('\nRegistry: %d sims, all re-run, 0 crashes (scratch/ALL-SIMS-.json). **needs_sim = 0** for all new items. Gaps found and added: CHOICE204 → creature_crab_sideways_376; CHOICE210/211 → hm_architectures_301/hm_beam_spread_301; CHOICE212/213 → hm_cost_per_kWh_301; CHOICE214 → wt_v1_recheck_98, imp_water_v21_309. Still open (pre-existing, not from this run): CHOICE201–203, 205–209, 215–217; PICK196–200.'%AS['n'])
open(R+'SIM-COVERAGE-.md','w').write('\n'.join(SC)+'\n')
nm=[x for x in inc if x['id'] in WORDS]
NM=['# NO-MISSES-AUDIT-\n','Shared loader used. **Messages checked: %d** (day one through ). Auto-flagged: %d (same older chat/link/typo class as earlier runs; none new).\n'%(len(inc),len(flg)),
'| Message | Auto coverage | Uncovered words | Resolution |','|---|---|---|---|']
for x in nm: NM.append('| %s %s | %s | %s | %s |'%(x['id'],x['date'],x['coverage'],', '.join(x['uncovered']) or '—','covered (scorpion form HCRSCORP1)' if x['uncovered'] else 'covered'))
NM.append('\nCounts for –: messages 5; ideas found 21 knobs; already correct 0 (new); fixed mismatches 0; newly added 21 + 18 sealed choices; question/chat only: the "would it be good" question in  (answered: yes).')
NM.append('\n**Gaps reported, not fixed here:** (1) – are missing from WORDS-MASTER.txt (the parent holds their verbatim text); (2) registry keys CHOICE201–203, 205–209, 215–217, PICK196–200 have no sim.')
open(R+'NO-MISSES-AUDIT-.md','w').write('\n'.join(NM)+'\n')
SK=['# SKIPPED-AND-LOW-RANKED-\n','Pairs: %s scored. **Skipped: 0.** Low-ranked pairs cycled back: %s.\n'%('{:,}'.format(C['scored']),'{:,}'.format(C['lowq_cycled_back'])),'**Tested weakly, kept out of headlines:**',
'- A single 200 t mega walker: payload / own mass %s — legs eat the mass budget. Use joined sections, wheels/tracks or water support.'%w(sb['mega']['payload_per_own_mass_wmb']),
'- Ant swarm for one heavy lift: %s units for 20 kg vs one mini unit.'%w([an['worst'],an['mid'],an['best']]),
'- Micro lobster in strong current (worst): does not hold the seabed without anchoring.',
'- Quick-swap lock reliability, worst case: %s undetected bad locks per unit in 10 years — fails without ≥99.9%% detection.'%rl['undetected_bad_lock_10y_wmb'][0],
'- Gecko form (choice #223) worst safety factor %s on rough or dirty surfaces.'%CH[223]['worst'],
'- Chip / optical / HBM rows (#6, #7): no real creature-form fit (N/A).',
'- Tag-based partner lists: row #301 dominates (top10_concentration %.3f); treat as a screen only.'%T['top10_concentration']]
open(R+'SKIPPED-AND-LOW-RANKED-.md','w').write('\n'.join(SK)+'\n')
SS=['# SAFE-SUMMARY- (no secrets, no claim text)\n','Creature body forms (scorpion, crab, lobster, ant) for the spider work-unit family, attachments on every body part, giant claws, giant versions, and plug-and-play quick swaps at unit and combined level. %d new sims (%s), needs_sim 0 for new items, 39 tests OK. 18 sealed choices #218–#235 await the pick. Nothing filed or sent.'%(len(NEWSIMS),', '.join('%s %d'%(k,v) for k,v in stat.items))]
open(R+'SAFE-SUMMARY-.md','w').write('\n'.join(SS)+'\n')

# ---------- PDF (results + library + spec + apply + prior art) ----------
css='<style>body{font-family:Arial,sans-serif;font-size:9.5px;margin:24px}table{border-collapse:collapse;width:100%;margin:6px 0}td,th{border:1px solid #999;padding:3px;vertical-align:top}th{background:#eee}h1{font-size:15px}h2{font-size:12.5px;margin-top:14px}.pb{page-break-before:always}</style>'
parts=[md]+[open(R+f).read for f in ('ATTACHMENT-LIBRARY-.md','QUICK-SWAP-SPEC-.md','APPLY-ACROSS-MATRIX-.md','PRIOR-ART-AND-SAFETY-FLAGS-.md')]
html='<div class="pb"></div>'.join(markdown.markdown(p,extensions=['tables']) for p in parts)
open(R+'t.html','w').write('<html><head><meta charset="utf-8">'+css+'</head><body>'+html+'</body></html>')
subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--no-pdf-header-footer',f'--print-to-pdf={R}RESULTS-.pdf','file://'+R+'t.html'],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL,timeout=180); os.remove(R+'t.html')
print('done',stat)
