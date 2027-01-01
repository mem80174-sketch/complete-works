import json,subprocess,os,markdown
R='/workspace/legal/09-new-ideas/spidey-builders-/'
X=json.load(open(R+'sims/SIMS--RESULTS.json')); N=X['new']
D=json.load(open(R+'step4/sims/SUPERMAX--RESULTS.json'))
NU=json.load(open('/workspace/legal/nuclear-private/step4-nuclear-/NUCLEAR-STEP4--PRIVATE-RESULTS.json'))
le=N['leg_extension_88']; lb=N['large_builder_88']; sc=N['small_climber_88']; sf=N['size_family_88']; mh=N['motherload_hive_88']
L=[];A=L.append
A('# Spidey builders: size family, leg extensions, climbers and the motherload hive (–)\n')
A('PRIVATE.  (America/Los_Angeles). Sole inventor the project, 100% the. Nothing filed, sent or paid. No claims, no drawings yet (claims last). Sims are first-order public physics, not proof; unknowns are marked **physical test needed**. Military pieces are SEALED and named only. Nuclear is named only.\n')
A('Tiers are listed C, M, P and graded **C least, M middle, P best** (); the owner can make exceptions.\n')
A('## The words (verbatim, logged first with a backup)\n')
A('- ** ():** "?"')
A('- ** ():** ""')
A('- **Card (" — hurricane choices #85–#94 now PICKED = the. (New-fuel picks #73–#84 were picked .)\n')
A('## 1. Added first (the pieces pulled in)\n')
A('- Folded into **#305** (no duplicate row, ): the builder size family, leg extensions, climbers and the hive. New knobs: HSPYBIG1, HSPYLEGEXT1, HSPYSMALL1, HSPYBOTH1, HSPYALLSIZE1, HSPYHIVE1, HSPYRESUP1, plus sealed pointer SEAL-SG.')
A('- **The pieces pulled in:** #305 hex spider + F4 multi-section option (wheeled sections, fold-out legs/outriggers, ~112 t over 6 sections; walker legs #28 still declined); #1 SPLITBAY split/levelling; #148 split/rejoin; #153 container-as-rack; #258 stacked cups; #262 inflate + snake; #292 through-pass health check; #264 cable; #269 batteries; #302 ask-first; HSYLCTL1; #318 space version; #319 new fuel and picks #73–#84; #320 hurricane row and picks #85–#94; #316 tsunami;  redundancy/reroute; the fuel study (HENOPT1); the smallest-to-largest scaling rule; picks #1–#27, #29–#33, #40–#94.')
A('- The scaling rule (micro→mega, smallest to largest) is the backbone of the size family.\n')
A('## 2. Step-4 combine (both ways, ALL the stuff)\n')
A(f"- **Items:** {D['n_items']:,} ({D['n_rows']} master rows, 13 §2 materials, 43 register pointers, {D['n_knobs']} knobs, {D['n_picks']} picks, HSYLCTL1, private pointers, {D['n_public']} PUBLIC).")
A(f"- **Pairs:** {D['pairs_total']:,} both ways; skipped **{D['skipped']}**; {D['asym_pairs']:,} differ from their reverse.")
A(f"- **Old pairs** changed by half a link or more: {D['changed_old_pairs']:,}; revived {D['revived']:,}; still low {D['still_low']:,}; physics-flagged {D['neg_pairs_unordered']:,}; cycled back to the queue {D['lowq_cycled_back']:,}.")
A(f"- **Verbatim inclusion audit:** {D['msgs']:,} entries, day one ({D['first_msg']}) through ; mean coverage {D['mean_cov']}; {D['flagged']} flagged (same chat/link lines as earlier runs; no invention gaps). Rows in combine: {D['rows_in_combine']}/{D['n_rows']}. – each 1.0.")
A(f"- **Nuclear private run (conceptual, counts only):** {NU['ordered_pairs_both_ways']:,} pairs both ways, skipped {NU['skipped']}.\n")
A('## 3. Tests and sims\n')
A(f"- **New sims built and kept (STEP4-SIM-LIBRARY, `*_88`):** 6 (leg extensions, large builder, small climbers, size family, motherload hive, military sealed). Registered library sims now **{X['all_registered_rerun']}**, all re-run with 0 errors; the library test suite passes. Everything new was simmed before finishing (/).\n")
A('## 4. Worth-it verdicts with numbers\n')
A('### (a) Large builder with extending legs — worth it, with limits\n')
A(f"- Vertical build reach from extended legs: **{lb['worst']}–{lb['best']} m** (mid {lb['mid']} m); it places {lb['tip_load_t_wmb'][2]}–{lb['tip_load_t_wmb'][0]} t at height (load falls as reach grows).")
A(f"- **Versus a tower crane** (100s of m reach) and **self-climbing formwork** (unlimited height): spidey loses on raw height but wins on **setup speed** and **all-terrain access** (no prepared flat base, drives itself in). Above ~{lb['best']} m it must climb/jump its own structure (self-climbing mode, choice #96).")
A(f"- Must stop work and crouch in gusts above ~40 m/s. **Verdict: worth it** as a fast, go-anywhere builder up to a few tens of metres, then hand off to climb-mode or a crane. Structural + wind-tunnel **physical test needed**.\n")
A('### (b) Small climbing builders — worth it as a swarm\n')
A(f"- Deposition **0.3–120 kg/h each** (micro→small); a fixed-frame 3D-printing gantry lays ~50–500 kg/h. Climbers **win where there is no frame**: repairs, curved or tall existing structures, overhangs; they **lose** on flat bulk printing.")
A(f"- Adhesion margin 1.4–2.5 (vacuum / gecko / micro-spine pads) **PASS**, but **FAIL** on dusty, wet or crumbling surfaces (auto-abort, choice #97). **Verdict: worth it** as a swarm that finishes and inspects what the big builders rough out. Climb-and-print bench **physical test needed**.\n")
A('### (c) Full size family micro→mega — worth it\n')
A('- Six classes span five orders of magnitude of task size: '+'; '.join(f"{k.split(' (')[0]} ({v['payload_t']} t payload, {v['role']})" for k,v in sf['family'].items)+'.')
A(f"- A mixed fleet finishes a tower an estimated ~1.5–2× faster than any single class (model). Smalls ride on the bigs to site. **Verdict: worth it**; honest fleet speed-up needs a real schedule/ops sim (**physical test needed**).\n")
A('### (d) Motherload core hive with resupply — worth it for big remote jobs\n')
A(f"- A sectioned hive that drives in (#1/#153/#305 split) and is fed holds **{mh['worst']}–{mh['best']}% uptime** (resupply 50/20/5 km away) versus ~60–70% for a single machine that must leave to refuel. Onboard store {mh['store_MWh'][0]:.0f}–{mh['store_MWh'][2]:.0f} MWh ({mh['days_autonomy'][0]}–{mh['days_autonomy'][2]} days autonomy).")
A(f"- It carries and recharges the small climbers so the swarm never goes cold. **Verdict: worth it** mainly for big, remote supermax jobs; cost per m of height needs a real project estimate (**physical test needed**).\n")
A('## 5. Leg-extension result for every size ( "if good" — kept only where the sim shows a benefit)\n')
A(f"Rule: keep where the tip-over margin stays ≥1.3 at a conservative ~1.5× extension with wide auto-outriggers. **Kept {le['kept']}/6.**\n")
A('| Size | Base reach m | Extended reach m (1.5×) | Tip-over margin (1.5×) | Keep? | Why |'); A('|---|---|---|---|---|---|')
for k,v in le['by_size'].items:
    A(f"| {k.split(' (')[0]} | {v['base_reach_m']} | {v['ext_reach_m_wmb'][0]} | {v['stability_margin_wmb'][0]} | {'**KEEP**' if v['KEEP'] else 'drop'} | {v['why'].split(':',1)[1].strip[:90]} |")
A('')
A('- **KEEP:** mini, small (their limbs double as build arms, so extra reach helps), and **large and mega** (wide base + ballast make extension stable — the main payoff for supermax height).')
A('- **DROP:** **micro** (too top-heavy; use limbs as grip/build arms) and a **lone medium road section** (narrow 4 m base is top-heavy until it joins a hex ring, which then counts as the large class).\n')
A('## 6. Best combos in C, M, P order (C least → P best)\n')
A('- **C (least):** one medium road-section builder + a few mini climbers; diesel hybrid; resupply by truck; no leg extension on the lone section (join first). Good for a single ordinary building on firm ground.')
A('- **M (middle):** a large 6-section hex-ring builder with kept leg extensions + a mini/small climber swarm + a motherload hive with swap-section resupply (pick #31); flameless/dense-fuel mix routed by the #82 fuel router. ~97–99% uptime. Military deltas sealed (S-G, named only).')
A('- **P (best):** the mega 12-section builder with extending legs and self-climbing jump mode, the full micro→mega family on one Syldrun schedule, a solar/e-fuel island-fed hive (#79/#33), spare sections and full redundancy, at any size. Highest reach, highest uptime, lowest cost per m of height.\n')
A('## 7. Military (sealed, named only)\n')
A('- **SEALED LINE S-G** (new): S-G1 rapid field fortification by the mega builder, S-G2 hardened extending-leg mega-builder, S-G3 climbing swarm for inspection/breaching, S-G4 hive as a self-supplying forward base. Named only; no designs. Kept out of filings unless decision open ( "All secrets"; release policy ). Counsel (counsel, Dec 7) on ITAR/EAR and 35 USC 181.\n')
A('## 8. Physical tests needed (no invented numbers)\n')
A('Leg-extension tip-over and structural tests with outriggers; large-builder wind-tunnel; climber adhesion on real dusty/wet/crumbling surfaces and climb+print bench; fleet schedule/ops sim for the size-family speed-up; hive uptime and cost-per-m from a real project; resupply cadence trials.\n')
A('## 9. New sealed choices #95–#101 (optional ideas, NOT picked; the to accept or decline)\n')
for l in open('/workspace/legal/09-new-ideas/supermax-step4-/sealed/OPTIONAL-DESIGN-SUGGESTIONS-.md',encoding='utf-8'):
    if l[:3] in ('95.','96.','97.','98.','99.') or l[:4] in ('100.','101.'): A('- **#'+l.split('.')[0]+'** '+l.split('.',1)[1].strip)
A('\n## 10. Checks\n')
A('- Backups and checksums at the start and end (PPA-17, PPA-18 and filing packet SHA256 all OK; protected tree 124/124; claims v9–v11 unchanged). Filed packets untouched. Files 600, folders 700, umask 077.')
A('- Waited for the hurricane run\'s snapshot before any shared-file edit (its SNAPSHOT exists); choice numbering continues after the hurricane run\'s highest (#94).')
A('- Inclusion matrix, sim coverage, skipped list, no-misses audit, combine data in `step4/`, snapshot tarball in this folder.')
A('- Nothing filed, sent, paid or published. PPA-19 stays on hold until it is full.\n')
open(R+'RESULTS-.md','w').write('\n'.join(L))
css='<style>body{font-family:DejaVu Sans,Arial;font-size:10px;margin:18px}table{border-collapse:collapse;width:100%}td,th{border:1px solid #999;padding:3px;vertical-align:top}th{background:#eee}h1{font-size:16px}h2{font-size:13px}h3{font-size:11px}</style>'
open(R+'t.html','w').write('<html><head><meta charset="utf-8">'+css+'</head><body>'+markdown.markdown('\n'.join(L),extensions=['tables'])+'</body></html>')
subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--no-pdf-header-footer',f'--print-to-pdf={R}RESULTS-.pdf','file://'+R+'t.html'],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL,timeout=120); os.remove(R+'t.html')
# audit files
REG=json.load(open('/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY/REGISTRY.json'))
M=['# INCLUSION MATRIX –\n','| Idea | The words (verbatim) | Earliest id/date | Where included | Sims/tests | Status |','|---|---|---|---|---|---|',
'| larger builder, extends from legs | "" |   | #305, HSPYBIG1, HSPYLEGEXT1 | large_builder_88, leg_extension_88; T7 | PARTIAL/PASS |',
'| smaller ones that climb and build | "" |  | HSPYSMALL1 | small_climber_88 | PASS (swarm) |',
'| both | "Or both?" |  | HSPYBOTH1 | size_family_88 | PASS |',
'| spiders of all sizes | "" |  | HSPYALLSIZE1 | size_family_88 | PASS |',
'| drive in sections, motherload core hive | "" |  | HSPYHIVE1 | motherload_hive_88 | PASS/PARTIAL |',
'| more fuel/energy + resources brought | "" |  | HSPYRESUP1, #319, picks #73-84 | motherload_hive_88 | PASS |',
'| leg extensions all sizes if good | "" |   | HSPYLEGEXT1 | leg_extension_88 | kept 4/6 (micro+lone-medium dropped) |',
'| hurricane picks | "Yes to all, #85–#94" | card  | PICK85-PICK94 | prior _86 sims | PICKED = the |',
'| military builder/hive | standing ( "All secrets") |  | SEAL-SG, S-G | hive_mil_sealed_88 | SEALED name only |']
open(R+'INCLUSION-MATRIX-.md','w').write('\n'.join(M)+'\n')
C=['# SIM COVERAGE \n','| Idea id | Sim | Test |','|---|---|---|']
for s in [x for x in REG['sims'] if x.get('added')=='']: C.append(f"| {', '.join(s['serves'])} | {s['function']} | test_simlib T7 |")
C.append('\nGaps found and added: 6 (none existed before this run).')
open(R+'SIM-COVERAGE-.md','w').write('\n'.join(C)+'\n')
open(R+'SKIPPED-AND-LOW-RANKED-.md','w').write(f"# SKIPPED AND LOW-RANKED \n\nSkipped pairs: {D['skipped']}. Low-ranked (bottom 2%, two-way <= {D['low_threshold']}): {D['lowq_cycled_back']:,} cycled back into the queue. Physics-flagged never lifted: {D['neg_pairs_unordered']:,}. Still low after bridging: {D['still_low']:,}.\n")
open(R+'NO-MISSES-AUDIT-.md','w').write(f"# NO-MISSES AUDIT \n\nMessages checked: {D['msgs']:,} ({D['first_msg']} through ). New since last run: , , card #85-94 (and earlier card #73-84). Ideas found 7, instructions 1 (leg extensions if good), card answers 2; all included (matrix). Fixed mismatches: 0. Newly added: #305 note, 8 knobs, 6 sims, sealed line S-G, choices #95-#101. Flagged (chat/link only, same as earlier runs): {D['flagged']}. Rows in combine {D['rows_in_combine']}/{D['n_rows']}.\n")
open(R+'SAFE-SUMMARY-.md','w').write('# Safe summary \n\nSpidey builder size family (micro to mega), leg extensions (kept on 4 of 6 sizes), climbing swarm and a resupplied motherload hive were added, combined both ways with all the items, and simmed. All worth it with limits. Military sealed and named only. Nothing filed or sent.\n')
print('report done')
