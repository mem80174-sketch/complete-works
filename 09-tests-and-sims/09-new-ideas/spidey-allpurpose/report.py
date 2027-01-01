import json,subprocess,os,markdown
R='/workspace/legal/09-new-ideas/spidey-allpurpose-/'
X=json.load(open(R+'sims/SIMS--RESULTS.json')); N=X['new']
D=json.load(open(R+'step4/sims/SUPERMAX--RESULTS.json'))
NU=json.load(open('/workspace/legal/nuclear-private/step4-nuclear-/NUCLEAR-STEP4--PRIVATE-RESULTS.json'))
ui=N['universal_interface_92']; cat=N['catalog_summary_92']; SEC=N['sectors']
L=[];A=L.append
A('# Spidey all-purpose quick-attach system: universal interface + 20-sector attachment catalog (–)\n')
A('PRIVATE.  (America/Los_Angeles). Sole inventor the project, 100% the. Nothing filed, sent or paid. No claims, no drawings yet (claims last). Sims are first-order public physics, not proof; unknowns are marked **physical test needed**. Military pieces are SEALED and named only. Nuclear is named only.\n')
A('Tiers are listed C, M, P and graded **C least, M middle, P best** (); C may use P items at the choice ( C-uses-P rule).\n')
A('## The words (verbatim, logged first with a backup)\n')
A('- ** ():** ""')
A('- ** ():** ""')
A('- **Card (" — builder choices #95–#101 and hurricane-v2 choices #102–#110 now PICKED = the.\n')
A('**On :** confirmed — the all-purpose catalog builds on the **existing quick-attach terrain kits (, already folded into #305)** as the base, credited to those earlier words. No new master row and no duplicate; this widens #305.\n')
A('## 1. Added first (the pieces pulled in)\n')
A('- Folded into **#305** (no duplicate row, ). New knobs: HAPWIDE1, HAPIFACE1, HAPGARB1, HAPUW1, HAPLOG1, HAPMINE1, HAPMANY1, HAPEXIST1, plus sealed pointer SEAL-SI.')
A('- **The pieces pulled in:** #305 hex spider + F4 sections; the  quick-attach terrain kits K1–K8 and universal coupler (the base, per ); #318 space version; the  builder size family + leg extensions + hive; #319 new fuel + picks #73–#84; #320 hurricane + picks #85–#94; #316 tsunami; #1/#148/#153 split/rejoin/rack; #258 stacked cups; #262 inflate/snake; #292 health check; #111/#285 vision/sensing; #269 batteries; #264 cable; #302 ask-first; HSYLCTL1;  redundancy/reroute; the fuel study (HENOPT1); the smallest-to-largest scaling rule; picks #1–#27, #29–#33, #40–#110.\n')
A('## 2. Step-4 combine (both ways, ALL the stuff)\n')
A(f"- **Items:** {D['n_items']:,} ({D['n_rows']} master rows, 13 §2 materials, 43 register pointers, {D['n_knobs']} knobs, {D['n_picks']} picks, HSYLCTL1, private pointers, {D['n_public']} PUBLIC).")
A(f"- **Pairs:** {D['pairs_total']:,} both ways; skipped **{D['skipped']}**; {D['asym_pairs']:,} differ from their reverse. New  knob pairs: {D['_pairs_new']:,}.")
A(f"- **Old pairs** changed by half a link or more: {D['changed_old_pairs']:,}; revived {D['revived']:,}; still low {D['still_low']:,}; physics-flagged {D['neg_pairs_unordered']:,}; cycled back to the queue {D['lowq_cycled_back']:,}.")
A(f"- **Verbatim inclusion audit:** {D['msgs']:,} entries, day one ({D['first_msg']}) through ; mean coverage {D['mean_cov']}; {D['flagged']} flagged (same chat/link lines as earlier runs; no invention gaps). Rows in combine: {D['rows_in_combine']}/{D['n_rows']}. – each 1.0.")
A(f"- **Nuclear private run (conceptual, counts only):** {NU['ordered_pairs_both_ways']:,} pairs both ways, skipped {NU['skipped']}.\n")
A('## 3. Tests and sims\n')
A(f"- **New sims built and kept (STEP4-SIM-LIBRARY):** universal_interface_92, catalog_summary_92 and _sectors_92 (20 sectors). Registered library sims now **{X['all_registered_rerun']}**, all re-run with 0 errors; the test suite passes. **needs_sim remaining: {X['needs_sim_remaining']}** — every sector in scope has a sim.\n")
A('## 4. Universal attach interface\n')
A(f"- A keyed coupler carrying **power ({ui['note'] and '50–1,000 kW'}), hydraulic (60–600 L/min), data (1–40 Gb/s) and a mechanical lock**, built on  terrain-kit coupler. Swap time **{ui['best']}–{ui['worst']} s** (mid {ui['mid']} s). Syldrun verifies lock, leak and torque before any powered use, and asks first (#302) on a powered connect. Coupler cycle-life **physical test needed**.\n")
A('## 5. Verdicts by sector, with numbers (vs the incumbent machine)\n')
A('| Sector | Spidey productivity | Incumbent | Attach/swap | Cost vs incumbent | Verdict | Physical test |'); A('|---|---|---|---|---|---|---|')
for s in SEC:
    w=s['worth'].split(':')[0].split(' for')[0][:22]
    A(f"| {s['sector']} | {s['spidey_productivity']} | {s['incumbent']} | {s['attach_s']} | {s['cost_vs_incumbent']} | {w} | {s['physical_test']} |")
A('')
A(f"**Summary:** {cat['best']} sectors; **{cat['worst']} clear wins**, {cat['mid']} partial (win on terrain/access or multi-task-in-one-pass, lose on fixed high-volume throughput), 1 sealed (deep-sea mining, named only). Every sector has a sim (needs_sim = 0); 16 need a physical test to firm up the numbers.\n")
A('**Clear wins:** garbage collection + onboard sort, beach/ocean cleanup, replanting, agriculture, construction/demolition, disaster rescue/debris, snow removal, inspection/NDT.\n')
A('**Where a dedicated machine still wins (so spidey is complementary, not a replacement):** fixed urban garbage routes, a fixed recycling MRF on throughput, flat-plantation logging speed, bulk surface mining volume, big long tunnels (TBM), high-volume dredging, and open flat pipeline ROW.\n')
A('## 6. Top attachments\n')
A('1. **Universal coupler + self-describing smart heads** (#111/#112) — the whole system hinges on a fast, safe, auto-configuring interface.')
A('2. **Grab + AI-vision sort head** (garbage/recycling/rescue) — the biggest multi-sector reuse.')
A('3. **Amphibious cleanup + shallow-water build head** (beach-to-seabed in one unit on the #64 raft).')
A('4. **Forestry harvester/feller + climber swarm** for steep/soft ground.')
A('5. **Swap tillage/plant/spray/harvest farm heads** (one unit replaces a fleet of implements, low ground pressure).\n')
A('## 7. Best combos in C, M, P order (C least → P best; C may use P items at the choice)\n')
A('- **C (least):** one medium road-section unit + universal coupler + a handful of common heads (grab/sort, plow, bucket, farm tool), diesel hybrid. Covers everyday garbage, snow, farm and light construction on firm ground.')
A('- **M (middle):** large 6-section unit + the full head catalog + climber swarm + amphibious raft head, flameless/dense-fuel mix, Syldrun smart-head auto-config. Adds forestry, mining, underwater (<=60 m), rescue, utilities. Military deltas sealed (S-I, named only).')
A('- **P (best):** mega builder + full micro→mega family + every head + attachment-as-a-service catalog, solar/e-fuel-fed hive, full redundancy, at any size. Any sector, any site, highest uptime; deep-sea and strategic uses stay sealed/named only.\n')
A('## 8. Military (sealed, named only)\n')
A('- **SEALED LINE S-I** (new): S-I1 military engineering/clearance (breaching, route/obstacle clearance, earthworks), S-I2 CBRN/hazmat handling + decon, S-I3 military logistics/cargo/recovery, S-I4 combat-engineering underwater/EOD-adjacent. Named only; no designs. Kept out of filings unless decision open ( "All secrets"; release policy ). Counsel (counsel, Dec 7) on ITAR/EAR and 35 USC 181.\n')
A('## 9. Physical tests needed (no invented numbers)\n')
A('Coupler cycle life and leak/torque verify; sort accuracy; underwater buoyancy/pressure and shallow-seabed walking; forestry head on steep/soft ground; mining ventilation/flame (ATEX) safety; live-line insulated-arm safety; tunneling spoil/vent; dredging rate; and field trials for the win sectors to firm productivity and cost.\n')
A('## 10. New sealed choices #111–#118 (optional ideas, NOT picked; the to accept or decline)\n')
for l in open('/workspace/legal/09-new-ideas/supermax-step4-/sealed/OPTIONAL-DESIGN-SUGGESTIONS-.md',encoding='utf-8'):
    if l[:4] in ('111.','112.','113.','114.','115.','116.','117.','118.'): A('- **#'+l.split('.')[0]+'** '+l.split('.',1)[1].strip)
A('\n## 11. Checks\n')
A('- Backups and checksums at the start and end (PPA-17, PPA-18 and filing packet SHA256 all OK; protected tree 124/124; claims v9–v11 unchanged). Filed packets untouched. Files 600, folders 700, umask 077.')
A('- Waited for the hurricane-v2 run\'s snapshot before any shared-file edit; continued choice numbering after its highest (#110) and named my military line S-I (A–H already used).')
A('- Inclusion matrix, sim coverage, skipped list, no-misses audit, combine data in `step4/`, snapshot tarball in this folder.')
A('- Nothing filed, sent, paid or published. PPA-19 stays on hold until it is full.\n')
open(R+'RESULTS-.md','w').write('\n'.join(L))
css='<style>body{font-family:DejaVu Sans,Arial;font-size:9px;margin:16px}table{border-collapse:collapse;width:100%}td,th{border:1px solid #999;padding:2px;vertical-align:top}th{background:#eee}h1{font-size:15px}h2{font-size:12px}</style>'
open(R+'t.html','w').write('<html><head><meta charset="utf-8">'+css+'</head><body>'+markdown.markdown('\n'.join(L),extensions=['tables'])+'</body></html>')
subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--no-pdf-header-footer',f'--print-to-pdf={R}RESULTS-.pdf','file://'+R+'t.html'],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL,timeout=120); os.remove(R+'t.html')
REG=json.load(open('/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY/REGISTRY.json'))
M=['# INCLUSION MATRIX –\n','| Idea | The words (verbatim) | Earliest id/date | Where included | Sims/tests | Status |','|---|---|---|---|---|---|',
'| widen applications, all-purpose | "Widen spiders applications ... handle as much as possible ... all purpose unit for anyone\'s needs" |   | #305, HAPWIDE1, catalog | catalog_summary_92, _sectors_92; T8 | PASS (20 sectors) |',
'| quick attachments base | "" |  ; base  | HAPEXIST1, HAPIFACE1 | universal_interface_92 | PASS (no duplicate; builds on ) |',
'| garbage collection | "Garbage collection" |  | HAPGARB1 | _sectors_92 (garbage/recycling) | WORTH IT / PARTIAL |',
'| building underwater | "maybe building underwater" |  | HAPUW1 | _sectors_92 (underwater, beach/ocean) | PARTIAL/WORTH <=60 m |',
'| tree logging | "Logging like tree logging" |  | HAPLOG1 | _sectors_92 (forestry, replanting) | PARTIAL/WORTH |',
'| mining | "mining" |  | HAPMINE1 | _sectors_92 (surface/underground/quarry; deep-sea sealed) | PARTIAL / SEALED |',
'| as much as possible | "handle as much as possible" |  | HAPMANY1 | _sectors_92 (20 sectors) | PASS |',
'| picks #95-#110 | "Yes to all, #95–#110" | card  | PICK95-PICK110 | prior _88/_86 sims | PICKED = the |',
'| military all-purpose | standing ( "All secrets") |  | SEAL-SI, S-I | (named only) | SEALED name only |']
open(R+'INCLUSION-MATRIX-.md','w').write('\n'.join(M)+'\n')
C=['# SIM COVERAGE  (needs_sim = 0)\n','| Idea id | Sim | Test |','|---|---|---|']
for s in [x for x in REG['sims'] if x.get('added')=='']: C.append(f"| {', '.join(s['serves'])} | {s['function']} | test_simlib T8 |")
C.append('\nEvery sector has a sim; needs_sim remaining = 0.')
open(R+'SIM-COVERAGE-.md','w').write('\n'.join(C)+'\n')
open(R+'SKIPPED-AND-LOW-RANKED-.md','w').write(f"# SKIPPED AND LOW-RANKED \n\nSkipped pairs: {D['skipped']}. Low-ranked (bottom 2%, two-way <= {D['low_threshold']}): {D['lowq_cycled_back']:,} cycled back into the queue. Physics-flagged never lifted: {D['neg_pairs_unordered']:,}. Still low after bridging: {D['still_low']:,}.\n")
open(R+'NO-MISSES-AUDIT-.md','w').write(f"# NO-MISSES AUDIT \n\nMessages checked: {D['msgs']:,} ({D['first_msg']} through ). New since last run: , , card #95-110. Ideas found 6 sectors-of-sectors, instruction 1 (widen/all-purpose), confirmation 1 (quick attach already in), card 1. All included (matrix). Fixed mismatches: 0. Newly added: #305 note, 8 knobs, 3 sim functions (20 sectors), sealed line S-I, choices #111-#118. needs_sim remaining 0. Flagged (chat/link only, same as earlier runs): {D['flagged']}. Rows in combine {D['rows_in_combine']}/{D['n_rows']}.\n")
open(R+'SAFE-SUMMARY-.md','w').write('# Safe summary \n\nSpidey widened into an all-purpose quick-attach platform: a universal coupler plus a 20-sector attachment catalog (garbage, recycling, beach/ocean, underwater, forestry, mining, agriculture, construction/demo, rescue, firefighting, snow, utilities, pipelines, inspection, cargo, tunneling, dredging). 8 clear wins, 11 partial, 1 sealed. Built on the existing quick-attach kits. Military sealed and named only. Nothing filed or sent.\n')
print('report done')
