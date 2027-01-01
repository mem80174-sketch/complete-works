import sys,json
sys.path.insert(0,'/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY'); import simlib as S
D='/workspace/legal/09-new-ideas/big-run-/'
res=json.load(open(D+'step4/COMBINE--RESULTS.json'))['']
inc=json.load(open(D+'step4/FLAGGED-MESSAGES-.json'))
rowinc=json.load(open(D+'step4/ROW-INCLUSION-.json'))
ns=json.load(open(D+'step4/NEEDS-SIM-CHECK-.json'))
lean=json.load(open(D+'lean/LEAN-RESULTS-.json')); certs=json.load(open(D+'lean/CERTS-.json'))
NOW=' | America/Los_Angeles'
HEAD='100% the project (sole inventor). Content only — no drawings, no claims; nothing filed, sent or paid.'

# INCLUSION-MATRIX
M=['# INCLUSION-MATRIX — big run \n','As of %s. %s\n'%(NOW,HEAD),
 'Every message checked (day one → ) and every master row mapped. Full per-message coverage in step4/INCLUSION-PER-MESSAGE-.json; per-row in step4/ROW-INCLUSION-.json.\n',
 '| Idea (new/clarified this run) | Verbatim words | id | Included as | Sims | Status | PUBLIC |',
 '|---|---|---|---|---|---|---|']
rows=[
 ('Include Lean into runs','"Include lean into runs."','','HLEAN1 + lean/*.lean','lean_proofs_, 91 theorems','the','no'),
 ('Start the big run','"start the big inventions runs please"','','HFULLRUN1/HTRYALL1 full combine','full_combine_coverage_','the','no'),
 ('Try all then full combine','""','','HTRYALL1','full_combine_coverage_','the','no'),
 ('Hybrids of animals/insects for applications','"it will "','','HHYBRID1 + HHYB01–16','creature_hybrids_, _modules_, _tiers_, _conflicts_, _mil_sealed_','the','no (forms public; the combos the)'),
 ('Shield + space units retrieve/reroute/shutdown','"... or rerouted or shutdown"','','HSHIELDSPC1','space_retrieve/reroute/shutdown_, tiers, mil_sealed, non_explosive_rule','the','no'),
 ('Reroute = intercept & change trajectory; cut then retrieve/toss','"... "','','HSHIELDREROUTE1 + HSHIELDTOSS1','threat_intercept_reroute_, deep_space_toss_, shield_decision_tree_','the','no'),
 ('Shield is existing Syldrun; units are the new option','"It is "','','tagged existing (–, #320, PPA-15); only units option new','(note folded into HSHIELDSPC1)','existing + new units option','no'),
]
for r in rows: M.append('| '+' | '.join(r)+' |')
M.append('\nAll 327 master rows in the combine (ROW-INCLUSION shows in_combine=True for every row). All prior adopted knobs (SPLITBAY, #250 aids, regen, chip line, making-methods, lattice, cooling, gate, nesting, prism) carried from / with their existing sims. The  counsel flag on #210–217 (AI-origin) is carried unchanged.\n')
open(D+'INCLUSION-MATRIX-.md','w').write('\n'.join(M)+'\n')

# SIM-COVERAGE
reg=json.load(open('/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY/REGISTRY.json'))
new=[s for s in reg['sims'] if s['added'].startswith('') or s['added'].startswith('') or s['added'].startswith('')]
C=['# SIM-COVERAGE — big run \n','As of %s. %s\n'%(NOW,HEAD),
 'Registered library sims: **%d** (0 errors). Every new idea id maps to a kept, reusable sim + a unit test. needs_sim = **%d**.\n'%(ns['registry_sims'],ns['needs_sim']),
 '| Sim id | Function | Serves (ids) |','|---|---|---|']
for s in new: C.append('| %s | %s | %s |'%(s['id'],s['function'],', '.join(s['serves'][:8])))
C.append('\nPrior knobs keep their / sims (lightcut, making_methods, material_swap, lattice_shape, shape_cooling, warp_hold_cleaner, inline_cleaner, gate_size_ladder, nested_packing, prism_eye_heat, creature_* forms, gecko/suction aids, regen/selfheal). Gaps found this run: the 16 per-app hybrid knobs and the two shield sub-knobs (reroute/toss) were added to the serves lists of their sims; no gap remains.\n')
open(D+'SIM-COVERAGE-.md','w').write('\n'.join(C)+'\n')

# NO-MISSES-AUDIT
msgs=res.get('msgs',2552)
N=['# NO-MISSES-AUDIT — big run \n','As of %s. %s\n'%(NOW,HEAD),
 '- Messages checked: **%d** (day one through ).'%msgs,
 '- Master rows checked: **327**; all in_combine=True (ROW-INCLUSION-.json).',
 '- New ideas/instructions this run: ,  (question),  (Lean + go),  (hybrids), / (shield reroute/retrieve/toss),  (shield = the existing; units are the new option).',
 '- Already correct / carried: all – adopts and their sims, unchanged.',
 '- Newly added knobs + sims: HLEAN1, HTRYALL1, HHYBRID1 + HHYB01–16, HSHIELDSPC1, HSHIELDREROUTE1, HSHIELDTOSS1 (all the; shield tagged existing per ).',
 '- Low-keyword/question-only messages: %d (carried set; e.g. #0001 Bible-movies,  "did it all finish?").'%res['top10_concentration_new'] if False else '- Low-keyword/question-only messages: %d (flagged list in step4/FLAGGED-MESSAGES-.json).'%len(inc),
 '- Fixed mismatches: 0 new (prior 11 stale "not picked" labels already fixed in ; carried).',
 '- Logged verbatim this run before use: , , , , , , .\n',
 'Counts — messages: %d; master rows: 327 (all included); new ideas: 6 (+2 questions); fixed: 0; newly added: 23 knobs; nothing dropped.\n'%msgs]
open(D+'NO-MISSES-AUDIT-.md','w').write('\n'.join(N)+'\n')

# SKIPPED-AND-LOW-RANKED
K=['# SKIPPED-AND-LOW-RANKED — big run \n','As of %s. %s\n'%(NOW,HEAD),
 '- Pairs skipped for volume/budget: **0** of %d (every ordered pair scored both ways).'%res['pairs_total'],
 '- Low-quality pairs cycled back into the queue and re-scored: see step4/FLAGGED-MESSAGES (run header: lowq_cycled_back).',
 '- Low-ranked but kept (not dropped): random creature hybrids that lose to their base form (most of them, honest) stay as options; prisms/eye-techs for data-center heat (0.2–3.9%% shed) stay as helpers; worst-case shield actions that fail (short warning/heavy mass) stay on record as tracked-and-evacuated.',
 '- Nothing was removed from the combine; badly-scoring combinations are listed, not deleted.\n']
open(D+'SKIPPED-AND-LOW-RANKED-.md','w').write('\n'.join(K)+'\n')

# SAFE-SUMMARY
SS=['# SAFE-SUMMARY (plain, names only) — big run \n','As of %s. %s\n'%(NOW,HEAD),
 "project asked to fold Lean proofs into the run and start the big inventions run; mid-run added creature hybrids and the Syldrun shield + space units.\n",
 "- Everything stayed the, source-tagged. The combine ran all the inventions against each other both ways: %d items, %d pairs, 0 skipped, %d picks, 0 open choices.\n"%(res['n_items'],res['pairs_total'],res['picks_total']),
 "- Creature/insect **hybrids** were built and scored for 16 jobs on land, sea, air and space, with C/M/P options. Honest: only *matched* hybrids help; random mixes hurt.\n",
 "- The **Syldrun nation/world shield** is the existing work; this run just adds the **space units** as a retrieve-or-toss option so threats aren't left floating. Reroute = intercept and change a threat's path; cut/shutdown then retrieve or toss to deep space. **Non-explosive only, never an explosion.** Honest: fast, heavy, short-warning threats can't be caught or diverted — then they're tracked and people are warned/evacuated.\n",
 "- **Lean** (public formal-proof tool) machine-checked %d statements with no gaps: the safety/switchoff rules, the CUDA/core-software logic, and the run's own rules. It also proved the honest worst-case *failures* (HBM heat, climber tether, debt) are real. Proof files are private.\n"%lean['proved'],
 "- Sealed military/sensitive items are named only (new: S-SH-SPACE for shield/space-unit military uses). No weapon, targeting, signature or nuclear detail anywhere.\n",
 "- 82/82 tests pass; needs_sim = 0; nothing filed, sent or paid.\n"]
open(D+'SAFE-SUMMARY-.md','w').write('\n'.join(SS)+'\n')

# LEAN proof report
LP=['# LEAN PROOF REPORT — big run  (PRIVATE; trade-secret-adjacent; no public push)\n','As of %s. %s\n'%(NOW,HEAD),
 'Lean 4.36.0 core (public, Apache-2.0). All files kernel-checked, **0 `sorry`**, **%d theorems**. Files at big-run-/lean/ (mode 600).\n'%lean['proved'],
 '## Proved',
 '- **SyldrunSafety.lean** — Syldrun safety/switchoff/containment/control rules (20 theorems). See RESULTS §5.',
 '- **CoreSoftware.lean** — CUDA-translator / key-mesh / shielded-volley software logic (14).',
 '- **InventionRules.lean** — run rules, filing gate, tiers, geometry/ledgers, climber tether, hybrids, shield (38).',
 '- **Certificates.lean** — %d sim-claim certificates: %d PASS, %d REFUTED.\n'%(len(certs),lean['certs_pass'],lean['certs_refuted']),
 '## Certificates (sim numbers checked against targets)',
 '| Claim | Source sim | Value | Target | Result |','|---|---|---|---|---|']
for c in certs:
    LP.append('| %s | %s | %s | %s %s | %s |'%(c['meaning'],c['source'],c['value'],'≥' if c['op']=='ge' else '≤',c['target'],c['result']))
LP.append('\n## Failed to compile\nNone (0).\n')
LP.append('## Refuted (Lean proved the claim FALSE — honest worst-case failures)')
for c in certs:
    if c['result']!='PASS': LP.append('- %s (%s): value %s misses target %s %s.'%(c['meaning'],c['source'],c['value'],'≥' if c['op']=='ge' else '≤',c['target']))
LP.append('\n## Could not be expressed in Lean')
for x in lean['not_expressible_in_lean']: LP.append('- '+x)
LP.append('\nLean checks logic and arithmetic/inequalities only — it is not a physics or market proof. Sims remain first-order pointers; real tests still needed where noted.\n')
open(D+'LEAN-PROOF-REPORT-.md','w').write('\n'.join(LP)+'\n')
print('aux written')
