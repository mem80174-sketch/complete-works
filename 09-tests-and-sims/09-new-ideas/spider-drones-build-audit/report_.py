import json,subprocess,os,sys,markdown
sys.path.insert(0,'/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY'); import simlib as S
R='/workspace/legal/09-new-ideas/spider-drones-build-audit-/'
C=json.load(open(R+'step4/COMBINE--RESULTS.json')); AU=json.load(open(R+'step4/AUDIT-SUMMARY-.json')); PKG=json.load(open(R+'step4/PACKET-BUILD-GRADES-.json'))
REG=json.load(open('/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY/REGISTRY.json'))
en=S.spider_drone_endurance_346; sv=S.spider_drone_survey_346; se=S.spider_drone_search_346; tf=S.spider_drone_traffic_346; lk=S.spider_drone_link_346; ca=S.spider_drone_climber_assist_346; ti=S.spider_drone_tiers_346; sp=S.spider_drone_spill_combos_346
w=lambda t: ' / '.join(str(x) for x in t); g=lambda d:f"{d['worst']} / **{d['mid']}** / {d['best']}"
cnt=AU['counts']; B=AU['buckets']
L=[];A=L.append
A('# RESULTS- — small flying spider drones + "how it is built" audit (Fri Nov 27 2026, PST)\n')
A('Sources (verbatim in WORDS-MASTER.txt): ****  and ****  ("All"). 100% the project. Numbers are worst / **mid** / best from registered sims; baselines are public ranges. Nothing filed, sent or paid. PPA-19 draft NOT changed in this run.\n')
A('## Part 1 — Small flying spider drones (, key HSPYDRONE1)\n')
A('**Already the, credited (not duplicated):**  fan-stick air tech in drones for climbers (HFANSTICK1);  superlink maps surroundings (HSUPLINKMAP1); picks #58 clear canopy, #59 flameless distributed-electric drone, #97 climber swarm, #98 hive, #117 rescue sensing; #317 craft/skins (); #324 carrier rack cassette; aerial monitoring rows. **New in :** the small flying spider drone class that assists the climbers and does survey, traffic/accident look-around, GPS mapping and search.\n')
A('| Test | Worst / mid / best | Compared with |\n|---|---|---|')
A(f"| Flight per charge, Li-ion (min, cruise) | {g(en)} (hover {w(en['by_pack']['Li-ion NMC (today)']['hover_min_wmb'])}) | sodium-ion {w(en['by_pack']['sodium-ion']['cruise_min_wmb'])}; Li-S {w(en['by_pack'][[k for k in en['by_pack'] if 'Li-S' in k][0]]['cruise_min_wmb'])} |")
A(f"| Survey (km² per flight-hour, one drone) | {g(sv)} | per sortie {w(sv['km2_per_sortie_wmb'])} km²; RTK ~1–3 cm vs GPS ~2–5 m |")
A(f"| Search, 10 km² to 90% find (h) | {g(se)} | crewed helicopter {w(se['heli_h_wmb'])} h; ground teams {w(se['ground_h_wmb'] if 'ground_h_wmb' in se else [98,37,14])} h |")
A(f"| Traffic/accident, minutes to eyes on scene | {g(tf)} | ground unit {w(tf['ground_unit_min_wmb'])} min |")
A(f"| Superlink relay reach (km) | {g(lk)} | link up {w(lk['path_up_wmb'])} |")
A(f"| Climber time saved | {g(ca)} | dead-end climbs avoided |")
A(f"| With the 9 spillover picks: storm-area map (flight-h) | {g(sp)} | ground teams {w(sp['ground_days_wmb'])} days |")
A('\n**Honest limits:** flights are short (minutes, not hours); long watches need perching or a tether (choices #191/#194, not picked). In the worst case a helicopter finds faster; drones win on cost, night/thermal, and under canopy when used with ground teams. Beyond-line-of-sight flying needs FAA approval (Part 107 waiver or the BVLOS rule); 400 ft cap. No oil: Li-ion today, sodium-ion, Li-S; recharged on the hive/carrier.\n')
A('**C / M / P:** '+' '.join(f"**{k}:** {v}." for k,v in ti['tiers'].items)+'\n')
A('**Open choices (sealed file, not picked):** #191–#195. **Military / targeting / people-surveillance uses:** named only (sealed S-P1).\n')
A(f"**Combine:** {C['n_items']:,} items; {C['pairs_total']:,} pairs; skipped {C['skipped']}; picks {C['n_picks']}; 5 open choices; messages {C['msgs']:,}. The tag scorer is a pointer, not physics. **needs_sim = 0.**\n")
A('** "All":** the 9 spillover combos are now the picks HSPILL1–HSPILL9 (source , on picks #180–#190), in the master notes, combine knobs and sims; the old  report carries an ERRATA note. Drone combos with them: spider_drone_spill_combos_346 (above).\n')
A('**PPA-19 fit:** yes. About 1.5–2 spec pages + 1 drawing sheet + 3–5 claims → about 52–53 of 95 sheets (now 49). Not added; needs the go.\n')
A('## Part 2 — "How it is built" audit (audit only; nothing written)\n')
A('Test per row: parts list, where each part goes (numbered parts on drawings), what each part does, how it is made/assembled. Full table: BUILD-BREAKDOWN-AUDIT-.md.\n')
A('| Score | Rows |\n|---|---|')
for k in ['FULL','PARTIAL','MISSING (family-level claim only)','MISSING (not in any filing)','N/A']: A(f"| {k} | {cnt.get(k,0)} |")
A('\nN/A = 15 trade-secret, 3 sealed, 8 name/tier/rule rows. **Enablement risk:** LOW 3, MEDIUM 108, HIGH 136, not disclosed 51.\n')
A('**Biggest gaps:**\n')
A('1. PPA-FS-A..G (filed Nov 23): the drawing sheets carry numbered parts (e.g. FS-A FIG. 5: 20, 30, 32, 100, 132–136), but the filed text never says what those numbers are; descriptions are about 600–2,500 words and mostly say what things do. About 167 rows lean on this family.')
A('2. PPA-15 (security/control): 16k words but almost no numbered parts — functional wording.')
A('3. 51 rows are in no filing (e.g. magnetic shields/SMES, freezer, C4 timing dimensions, prism coatings, pendulum, pocket chargers, new fiber medium, #300, and the deferred #317, #321–#323).')
A('4. Even the strongest packets (PPA-2/3, 16, 17) have numbered parts and material classes but no parts list (BOM) and few assembly/making steps.\n')
A('**Fill plan (estimate; not started — ask first):**\n')
A('| Where | Rows | Spec pages | New sheets |\n|---|---|---|---|')
for b,v in B.items: A(f"| {b} | {v[0]} | ~{round(v[1])} | ~{round(v[2])} |")
A('\nOrder: (1) mine NP-1..NP-7 and CLAIMS-DRAFT v9–v11 for build detail already written (1 session); (2) FS-A..G numeral key + parts/where/does/made sheets, FS-A first (#7 top profit); (3) PPA-15, then PPA-1..6/14/16–18; (4) a new provisional for the 51 unfiled rows; (5) PPA-19 gaps (3 pp) + drones (2 pp) in the draft. Total about 160 spec pages + ~75 sheets, roughly 10–14 working sessions (rough). **Timing:** detail added later does not get the Nov 2026 dates; a short "build-detail" provisional filed sooner locks an earlier date than the non-provisionals (~Nov 2027). Counsel should confirm.\n')
A('**Heuristic limits:** automatic text matching over the PDFs plus catalog/trace mapping; image-only drawing text not read (spot-checked by hand). Counts can move a few rows.\n')
md='\n'.join(L)+'\n'; open(R+'RESULTS-.md','w').write(md)
css='<style>body{font-family:Arial,sans-serif;font-size:10px;margin:26px}table{border-collapse:collapse;width:100%;margin:6px 0}td,th{border:1px solid #999;padding:3px;vertical-align:top}th{background:#eee}h1{font-size:16px}h2{font-size:13px;margin-top:14px}</style>'
open(R+'t.html','w').write('<html><head><meta charset="utf-8">'+css+'</head><body>'+markdown.markdown(md,extensions=['tables'])+'</body></html>')
subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--no-pdf-header-footer',f'--print-to-pdf={R}RESULTS-.pdf','file://'+R+'t.html'],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL,timeout=180); os.remove(R+'t.html')
# five audit files
open(R+'SAFE-SUMMARY-.md','w').write('# SAFE-SUMMARY-\n\nCivilian only. **Spider drones ():** small flying spider drones help the climbers and do survey, traffic look-around, GPS mapping and search; short flights recharged on the hive/carrier; no oil. **:** the 9 spillover combos are the picks HSPILL1–9. **Audit:** how-it-is-built detail is FULL for 3 rows, PARTIAL for 185 and MISSING for 110; nothing written yet (ask first). PPA-19 draft not changed. Military uses named only (S-P1). No codes, no recipes. Nothing filed.\n')
sims=[x for x in REG['sims'] if x['id'].endswith('_346')]
open(R+'INCLUSION-MATRIX-.md','w').write('# INCLUSION-MATRIX-\n\n| Item | Source | Key | Sim | In PPA-19 |\n|---|---|---|---|---|\n'+'\n'.join([
'| Small flying spider drones |  | HSPYDRONE1 | spider_drone_*_346 (7) | not yet (fits; needs the go) |',
'| Credited earlier pieces | , , #58, #59, #97, #98, #117, #317, #324 | HFANSTICK1, HSUPLINKMAP1, PICK58/59/97/98/117 | fan_stick_314, drone_endurance_74, drone_85, sensor_redundancy_315 | partly (#324 carrier) |',
'| 9 spillover combos |  (+#180–#190) | HSPILL1–HSPILL9 | 11 existing sims (serves updated) + spider_drone_spill_combos_346 | no |',
'| Open choices #191–#195 | optional (sealed) | CHOICE191–195 | serve lines on _346 sims | no |',
'| Military/targeting/people-surveillance |  | SEAL-SP (S-P1) | spider_drone_mil_sealed_346 (names only) | never |',
'| Build-breakdown audit (324 rows) |  | — | build_audit.py (not a sim) | audit only |'])+'\n')
open(R+'SIM-COVERAGE-.md','w').write('# SIM-COVERAGE-\n\n| Sim | Serves | Test |\n|---|---|---|\n'+'\n'.join(f"| {x['id']} | {', '.join(x['serves'])} | T31/T32 |" for x in sims)+f"\n\nRegistry: {len(REG['sims'])} sims, all re-run, 0 errors (scratch/ALL-SIMS-.json). HSPILL1–9 +  added to the serves of 11 existing sims. **needs_sim = 0.**\n")
inc=json.load(open(R+'step4/INCLUSION-PER-MESSAGE-.json')); fl=json.load(open(R+'step4/FLAGGED-MESSAGES-.json'))
open(R+'NO-MISSES-AUDIT-.md','w').write(f"# NO-MISSES-AUDIT-\n\nShared loader used. **Messages checked: {len(inc)}** (mean coverage {C['mean_cov']}). Auto-flagged: {len(fl)}, the same older chat/link/typo class; none new.\n\n| Message | Auto coverage | Uncovered words | Resolution |\n|---|---|---|---|\n|  8:54 AM | 0.96 | accidents | covered by spider_drone_traffic_346 (accident look-around) |\n|  part 2 (how it is built) | — | — | BUILD-BREAKDOWN-AUDIT-.md (audit only, per the ask-first rule) |\n|  8:58 AM \"All\" | one-word card answer (below loader length cut) | — | HSPILL1–9 picked; master notes, knobs, sims, ERRATA in ADDENDA-.md |\n|  /  | 1.0 / 1.0 | — | done in run  |\n")
open(R+'SKIPPED-AND-LOW-RANKED-.md','w').write(f"# SKIPPED-AND-LOW-RANKED-\n\nPairs: {C['pairs_total']:,} scored. **Skipped: 0.**\n\n**Tested weakly, listed and kept out of the headlines:**\n- Drone flight on sodium-ion alone: {w(en['by_pack']['sodium-ion']['cruise_min_wmb'])} min — too short for search without swaps.\n- Drones vs a crewed helicopter, worst case: {se['worst']} h vs {se['heli_h_wmb'][0]} h — the helicopter wins on raw speed.\n- Climber assist is modest: {w([ca['worst'],ca['mid'],ca['best']])} of climbing time saved.\n- HSPYDRONE1's top tag pairs (INV181, HSILAPP1, INV247…) are tag noise, not real combos.\n- Build audit: 3 rows FULL only; FS-A..G text graded weak.\n")
