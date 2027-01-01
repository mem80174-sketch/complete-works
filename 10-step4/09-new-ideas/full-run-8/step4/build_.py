"""Build  PRE-LOOP outputs (reads saved JSON only; executes no sims, no loops)."""
import json,os,re,csv,subprocess,datetime,collections,markdown
R='/workspace/legal/09-new-ideas/full-run-/'; S=R+'step4/'
def W(p,t): open(p,'w').write(t if t.endswith('\n') else t+'\n'); os.chmod(p,0o600)
J=lambda p: json.load(open(p))
C=J(S+'COMBINE-.json'); CB=J(S+'COMBINE--BASE.json'); A=J(S+'AUDIT-.json'); SC=J(S+'SIM-COVERAGE-.json'); TI=J(S+'TIERS-ALL-ITEMS-.json')
ID=J(S+'IDDESC-.json'); PL=J(S+'PLACEMENT-.json'); REG=J('/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY/REGISTRY.json')
import sys; sys.path.insert(0,S); from newk_t4015u import NEWK_T4015U,PUB_T4015U; from defs_t4015u import DEFS
now=datetime.datetime.now; STAMP=now.strftime('%A, %B %-d, %Y, %-I:%M %p')+' PT (America/Los_Angeles)'
BANNER='**PRE-LOOP RESULTS ONLY. The maxloop / tests loop has NOT started. The improvement loop has NOT started. No new sim was executed. project says when the loop begins.** Nothing filed, sent, paid or contacted.'
PRIV={30,43,296,297,298,299,303,304}|set(range(306,316))
def nm(k,n=60):
    m=re.match(r'INV(\d{3})$',k)
    if m and int(m.group(1)) in PRIV: return k+' (private, named only)'
    return (k+' '+ID.get(k,[''])[0][:n]).strip
fixed=sum(1 for r in csv.DictReader(open(R+'INCLUSION-MATRIX-.csv')) if r['wording_fix'])
newd=[d for d in DEFS]; kinds=collections.Counter(d['kind'] for d in newd)
def fam_table(pref,extra=):
    ks=[k for k in C['cross'] if k.startswith(pref)]+list(extra)
    ks=sorted(ks,key=lambda k:-(C['cross'][k]['fwd_sum']+C['cross'][k]['rev_sum']))
    o=['| option (mode) | combine pointer (two-way sum) | non-zero partners | top partners (pointer only) | sims registered |','|---|---|---|---|---|']
    for k in ks:
        v=C['cross'][k]; sims=[x for x in SC['map'].get(k,{}).get('sims',[])][:4]
        o.append(f"| {nm(k,70)} | {v['fwd_sum']+v['rev_sum']:.0f} | {v['nonzero_partners']} | {'; '.join(nm(p,28) for p,_,_ in v['top'][:3])} | {', '.join(sims)} |")
    return '\n'.join(o)
salt_defs=[d['id'] for d in DEFS if 'q393' in d['id']]; ship_defs=[d['id'] for d in DEFS if re.search('q39[0-2]',d['id'])]; q67_defs=[d['id'] for d in DEFS if 'q67' in d['id']]; anat=[d['id'] for d in DEFS if re.search('q38[7-9]',d['id'])]
res=f"""# RESULTS —  super max full run — PRE-LOOP

{STAMP}. .

{BANNER}

The go (, , verbatim): " 😀"

Live add ( / , , verbatim): " 👍" / ""

## 1. What this pre-loop did
- Backups first (words log, inventions master, queue, REGISTRY.json, shared loader, drawings record, counsel list). Start checksums: protected claim files unchanged; filed packets 178/178 identical.
- Words log - present; inventions master #1-#393 present, no gaps (#393 sea-salt device).
- Shared loader fix: 17 messages - (and 6 older ones) had been merged into the entry before them. Each is now its own entry (backup kept).
- Full verbatim inclusion audit: {A['messages_checked']} messages and {A['rows_checked']} master rows. {A['fixed_mismatches']} fixes (affecting {fixed} entries). Two missed ideas found and added:  (chips with and without the Möbius design tool) and  (#385 end goal: Syldrun able to see and watch things like we do).
- ONE main combine, everything against everything, both ways: **{C['n_items']:,} items, {C['pairs_total']:,} ordered pairs, {C['scored']:,} scored, {C['skipped']} skipped.** All {C['rows']} rows in the combine ({C['rows_in_combine']}/{C['rows']}). Scorer step4_scorer.hub_fair_scores; Syldrun control layer HSYLCTL1 in the combine.
- 57 new the knobs (Q67 #386 add-ons, #387-#393, the ship options, the 7 sketches, the rules, #393 parts, 2 missed ideas) + 8 PUBLIC reference knobs.
- Sims, tests and checks: {SC['registry_before']} registered before, **{SC['registry_after']:,} now** ({SC['kinds_in_registry']}). Added: {len(DEFS)} dedicated definitions ({dict(kinds)}) + {SC['gaps_found']} per-item sim+test pairs for items no registered sim named + {SC['tests_added_for_covered_items']} per-item tests for items that had sims but no test. **None executed** (executed_new = {SC['executed_new']}).

## 2. Combine health
- top10_concentration (all items, hub-fair): **{C['top10_concentration_all_after']:.3f}** (old scorer would be {C['top10_concentration_all_before']:.3f}). No single item above 40%.
- New-knob top-10 lists: concentration {C['top10_concentration_new']}; top hubs {', '.join(f'{nm(a,30)} ({b})' for a,b in C['hubs_new'][:4])}.
- Words coverage mean {C['mean_cov']}; {C['flagged']} low-coverage messages (links, chat, sign-in trouble; no ideas lost).
- Low-quantile pairs cycled back and scored: {C['lowq_cycled_back']:,}. Nothing dropped as "tested badly", because the test loop has not run.
- Combine scores are keyword/tag pointers for where to look, not physics results. Example: #32 electrolysis scores low against #393 by tags only, but it stays a candidate route with its own sim (sim_q393_route_electrolysis_).

## 3. #393 sea-salt conversion and storage device (the,  + ) — how it was taken in
- Master row #393, knobs HSEASALT1 (device), HSEASALT-VESSEL1 (ships, boats, barges, or whatever it fits), HSEASALT-ION1 (with the #32 ionization/electrolysis where it fits), HSEASALT-STORE1 (stores incl. sodium-ion , #383, #86), HSEASALT-FUEL1 (#319 new fuel,  on-board fuel), HSEASALT-RECAP1 (recapture rule ). PUBLIC PSEASALT1 stays public.
- **The conversion method is NOT invented and no finished device is named.** The run compares candidate routes drawn from the items. Registered (not executed): {', '.join(salt_defs)}.
- Honest physics framing for the loop: every route must satisfy energy out <= energy in, with losses. Electrolysis and making a brine pair cost energy, so they are store/fuel-making routes. Salt as a heat store returns heat first. Wave/waste-heat recapture cannot exceed what is captured.
- Kept distinct from #384 liquid-salt air drying and #321 water-tunnel desalination.
- Combine pointer, two-way percentile of #393 against: #391 {dict((b,p) for b,s,p in C['ship_wave_salt_crosscheck']['INV393']).get('INV391')}, #392 {dict((b,p) for b,s,p in C['ship_wave_salt_crosscheck']['INV393']).get('INV392')}, #390 {dict((b,p) for b,s,p in C['ship_wave_salt_crosscheck']['INV393']).get('INV390')}, #319 {dict((b,p) for b,s,p in C['ship_wave_salt_crosscheck']['INV393']).get('INV319')}, #383 {dict((b,p) for b,s,p in C['ship_wave_salt_crosscheck']['INV393']).get('INV383')}, HSYLCTL1 {dict((b,p) for b,s,p in C['ship_wave_salt_crosscheck']['INV393']).get('HSYLCTL1')}.

{fam_table('HSEASALT',['INV393'])}

## 4. Ships: #390 gyro, #391 waves, #392 inner-gyro shape-within-ship — options, not a picked best
- No finished best ship is output as the. Every option stays a mode. Best per objective (speed, stability, strength, survivability, fuel use, heavy, lighter, advanced) is chosen by the sims in the loop; choice open after.
- Hexagon and tapered hexagon are in for the inside main hull and among shell options (). Capsule is the candidate for the gyro, outer layer or no layer, not exclusive (). Egg (#21) and the / egg/pinecone ship stay as lesser or matching versions.
- The sketches (t4010ua0) are in as drawn: wavy lines are the ocean/water (); sketch 5 scribble is the keel attempt (; keel shape not invented); sketch 6 inside zigzag need not mean anything, zigzag along bottom or sides is an option; sketch 7 inner is the ship in whatever fits the job, not locked as the circle and not asserted to be the gyro or capsule. "ship shell just one idea" keeps the optional outer shell.
- Tapered W / V / Y and all letters and other languages, front or back, upright or upside-down, with crotch treatments (curving, sloping, angles, staggered, combos, others): kept. The run finds out. Nothing pre-deleted. The Star Wars look check happens AFTER the loop (registered as check_q392_starwars_flag_AFTER_, not run now).
- Space and water stay separate (separate space sim; no space result used for water).
- Ordinary public hull forms, keels, gyros and wave-handling methods standing alone stay PUBLIC.
- The earlier items the combine surfaced next to the ship options (pointer only): PICK64 hex raft mode, PICK71 curved #316-shape bow/flap kit, #321 water tunnel network, #319 new fuel, #345 shock dampening links via sims.
- Registered (not executed): {', '.join(ship_defs)}.

### #391 options
{fam_table('HWAVECTR',['INV391'])}

### #392 options (incl. the sketches and #390 gyro)
{fam_table(('HGYROSHIP','HHULL','HSKETCH'),['INV392','HGYROST1','INV390'])}

## 5. Q67 #386 add-ons, anatomy, media
- (a) more shapers 1/2/3/4/6/8+, (b) zoned, (c) adjustable pins, (d) no-moving-part fields, (e) diodes, (f) all-light tier, (g) prisms around, prisms whichever is best per use (), (i) half arms, (j) folding angles, (k) tilts, (l) stagger, planforms, all media and states (sand as another all-mats material, not required), every part in all mat combos, dimples + diodes (), sealed tracks private only (). Registered: {', '.join(q67_defs)}.
- #387 ears/hearing, #388 mouths/feeding incl. microorganisms and whale tongue/mouth "brailline", #389 all anatomy of all things; eyes, tongues, nose confirmed in (). Registered: {', '.join(anat)}.
- Nothing added to the #386 filing. ppa-386-lanes-draft not edited.

## 6. Still needs the loop (needs_sim, no invented numbers)
All {len(DEFS)} new dedicated definitions and all {SC['gaps_found']} new per-item sims are needs_sim until the loop runs them with public or bench parameters. Key ones: #393 route energy budgets and vessel fit; #391 wave power and motion response; #390 gyro torque and power; #392 inner-shape fit, outer shell, resistance, stability (GM), letter shapes and crotch treatments, keel, zigzag option, surface modes, favor-mode Pareto, scaling boats to barges, space variant; #387-#389 anatomy sweeps; Q67 a-l, media and part sweeps.

## 7. Files
RESULTS--PRELOOP.md/.pdf; Q20-TABLE--PRELOOP.md; INCLUSION-MATRIX-.md + .csv; SIM-COVERAGE-.md + step4/SIM-COVERAGE-.json; NO-MISSES-.md; SKIPPED-AND-LOW-RANKED-.md; SAFE-SUMMARY-.md; CHANGELOG-.md; STATUS.md; sealed/OPTIONAL-SUGGESTIONS-.md; SNAPSHOT--PRELOOP.tgz.

{BANNER}
"""
W(R+'RESULTS--PRELOOP.md',res)
# Q20 table
q=[f'# Q20 TABLE —  PRE-LOOP\n\n{STAMP}. {BANNER}\n\nPer row: combine tiers C (least) < M < P (best partners; pointer only), registered sims/tests, status. Best physics pick per row stays needs_sim until the loop. No invented numbers. Private rows named only.\n','| row | item | C | M | P (best pointer) | sims (first 3) | tests | status |','|---|---|---|---|---|---|---|---|']
for r in range(1,394):
    k='INV%03d'%r; t=TI.get(k,{}); mp=SC['map'].get(k,{'sims':[],'tests':[]})
    if r in PRIV: q.append(f'| #{r} | private (named only) | - | - | - | private track | private | needs_sim (private) |'); continue
    st='needs_sim (loop)' if any(x.endswith('_') for x in mp['sims']) or not mp['sims'] else 'sims registered earlier; re-run in loop'
    q.append(f"| #{r} | {ID.get(k,[''])[0][:55].replace('|','/')} | {','.join(t.get('C',[]))} | {','.join(t.get('M',[]))} | {','.join(t.get('P',[]))} | {', '.join(mp['sims'][:3])} | {len(mp['tests'])} | {st} |")
W(R+'Q20-TABLE--PRELOOP.md','\n'.join(q))
# five audit files
W(R+'INCLUSION-MATRIX-.md',f"""# INCLUSION-MATRIX —  PRE-LOOP
{STAMP}. {BANNER}

Source: WORDS-MASTER.txt (backed up pre-) via the shared loader (fixed this run), plus INVENTIONS-MASTER.md #1-#393 and FULL-RUN-QUEUE-.md (Q-items incl. all Q67 updates and Q-HEAT-SPLIT). Full per-message matrix with the verbatim words, earliest id and date, rows/knobs/queue where included, coverage, status, PUBLIC flag and wording fixes: **INCLUSION-MATRIX-.csv** ({A['messages_checked']} rows).

- Messages checked: {A['messages_checked']} (day one #0001 -> ). Status counts: {json.dumps(A['by_status'],ensure_ascii=False)}.
- Mean words coverage {A['mean_coverage']}; low-coverage flags {A['flagged_low_coverage']} (links, chat, sign-in trouble).
- Master rows: {A['rows_checked']} checked, {A['rows_in_combine']} in the combine (sealed / trade-secret rows named only).
- Messages - (new since the  audit) were read one by one, not keyword-triaged.

## Wording fixes and misses (old wording vs the words vs fix)
"""+'\n'.join(f"- {f['id'][:60]}: old: {f['old']} | the: {f['the']} | fix: {f['fix']}" for f in A['fixes'])+f"""

## PUBLIC flags
PUBLIC standing alone: {', '.join(k for k,_,_ in PUB_T4015U)} (plus earlier PUB- refs). The specific combinations stay on record. Public EaW mod list is reference only, not the, not in the combine.
""")
sc=['# SIM-COVERAGE —  PRE-LOOP',f'{STAMP}. {BANNER}','',
 f"Every idea id is mapped to its sim, test and check names in step4/SIM-COVERAGE-.json (key 'map', {len(SC['map'])} items). Registry {SC['registry_before']} -> {SC['registry_after']} entries {SC['kinds_in_registry']}. Items without a sim: {SC['items_without_sim']} (rule knob; served by check_q67_sealed_private_ and the private runs). Items without a test: {len(SC['items_without_test'])}.",'',
 f"## Gaps found and added (registered, worst / middle / best defined, NOT executed)",
 f"- Items no registered sim named before this run: {SC['gaps_found']} (of {SC['his_items']}); {sum(1 for k,_ in SC['gap_items'] if re.match(r'INV\d{3}$',k))} of them master rows. Each now has sim_item_<id>_ (first-order physics template from its tags; worst = C tier, middle = M tier, best = P tier; public/bench parameters only) and test_item_<id>_. Private rows: private-pointer wording only ({SC['private_rows_pointer_only']}).",
 f"- Items that had sims but no test: {SC['tests_added_for_covered_items']} tests added (test_item_<id>_).",'',
 '## Dedicated new definitions ('+str(len(DEFS))+')','| id | kind | serves | physics (first order) | worst / middle / best |','|---|---|---|---|---|']
for d in DEFS: sc.append(f"| {d['id']} | {d['kind']} | {', '.join(d['serves'][:6])} | {d['physics'][:170]} | {d['cases']['worst'][:50]} / {d['cases']['middle'][:40]} / {d['cases']['best'][:50]} |")
sc+=['','## Already registered and kept in the run',f"{SC['registry_before']} earlier entries (723 library sims, script sims, bench reuse, needs_sim backfills, the 19  sims). They re-run in the loop, not now."]
W(R+'SIM-COVERAGE-.md','\n'.join(sc))
W(R+'NO-MISSES-.md',f"""# NO-MISSES —  PRE-LOOP
{STAMP}. {BANNER} Against all the words since day one (ideas, instructions, card answers).

| Count | Value |
|---|---|
| Messages checked | {A['messages_checked']} |
| Ideas / instructions / card answers found | {A['ideas_found']} |
| Already correct | {A['ideas_found']-fixed} |
| Fixed mismatches | {A['fixed_mismatches']} fixes (affecting {fixed} entries) |
| Newly added | 2 missed ideas (, ); 57 the knobs + 8 PUBLIC refs; rows #387-#393 ingested; {len(DEFS)} dedicated sim/test/check definitions; {SC['gaps_found']} per-item sim+test pairs; {SC['tests_added_for_covered_items']} per-item tests |
| Question or chat only | {A['question_or_chat_only']} |
| Master rows checked / in combine | {A['rows_checked']} / {A['rows_in_combine']} |
| t-ids never logged (span t{A['t_id_span'][0]}u-t{A['t_id_span'][1]}u) | {len(A['t_id_gaps_never_logged'])} (not invented) |

ALL rule met: rows #1-#393, all knobs, materials section 2, picks and card answers, trade secrets (named only), nuclear/military (private pointers only). Build templates kept out. Pairs skipped: 0.
""")
W(R+'SKIPPED-AND-LOW-RANKED-.md',f"""# SKIPPED-AND-LOW-RANKED —  PRE-LOOP
{STAMP}. {BANNER}
- Combine pairs skipped: **{C['skipped']}** of {C['pairs_total']:,}. Low-quantile pairs cycled back and scored: **{C['lowq_cycled_back']:,}**.
- Tested badly and left out: **none**. The test loop has not run, so nothing can be dropped as tested badly. Everything is kept.
- Earlier tested-badly items stay in as modes ( list unchanged).
- Zero-score catalog ids: longstanding tag-dictionary misses, kept in (step4/ZERO-ROWS-.json).
- Not run: every sim, test and check (loop not started); bench or lab tests (no money spent).
""")
W(R+'SAFE-SUMMARY-.md',f"""# SAFE-SUMMARY —  PRE-LOOP
{STAMP}. Open summary only. Military, nuclear and trade-secret items are named only. Nothing filed, sent, paid or contacted. **The maxloop / tests loop has NOT started.**

On  go, the pre-loop put all the stuff into one combine: all {C['rows']} inventions rows and the whole catalog ({C['n_items']:,} items, {C['pairs_total']:,} pairs, {C['skipped']} skipped). The audit checked {A['messages_checked']:,} logged messages and found two missed ideas (chips with and without the Möbius design tool; Syldrun able to see and watch things like we do) and added them. It added 57 knobs for the Q67 add-ons, ears, mouths, all anatomy, gyro, the wave counter, the inner-gyro ship options (incl. hexagon and tapered hexagon, letters, the keel, the seven sketches) and the new sea-salt device (#393). The sea-salt device is in for ships, boats and barges or whatever it fits. Its method is not invented: the run will compare routes from the items. Every item now has registered sims and tests ({SC['registry_after']:,} in the registry, none run yet). Nothing about the ships is picked; every shape stays an option until the loop's sims, then choice open.
""")
W(R+'CHANGELOG-.md',f"""# CHANGELOG —  PRE-LOOP
{STAMP}. Backups first; umask 077; files 600, folders 700.
- Backups: words log, inventions master, queue, REGISTRY.json, step4_loader.py, DRAWINGS-.md, counsel list (backups/ and *.bak-20261202-194959-pre-).
- step4_loader.py fix 3 (new header format -; 6 older merged entries split).
- run_combine_.py =  combine + NEWK_/PUB_ + ship/wave/salt cross-check + rows #1-#393 vs new knobs. Knob ids for #391/#392 renamed to the master ids HWAVECTR1/HGYROSHIP1.
- REGISTRY.json: {SC['registry_before']} -> {SC['registry_after']} entries (definitions only, executed=false).
- Not edited: filed packets, ppa-386-lanes-draft, ppa-385-vision-draft, inventions master, words log, queue, drawings record.
- NOT run: improvement loop, test/sim loop, max loop, registry-wide sim re-run, Star Wars look check.
""")
W(R+'STATUS.md',f"""# STATUS  — PRE-LOOP COMPLETE, STOPPED ({STAMP})
Pre-loop done: backups, checksums, loader fix, verbatim audit (2 misses added), combine ({C['n_items']:,} items, {C['pairs_total']:,} pairs, 0 skipped), sims/tests/checks registered ({SC['registry_after']:,}), five audit files, RESULTS md/pdf, sealed options, snapshot.
**The maxloop / tests loop has NOT started. Waiting for project to say when the loop begins.** Nothing filed, sent, paid or contacted.
""")
# PDF
css='body{font-family:"Times New Roman",serif;font-size:10.5pt;line-height:1.35;margin:16mm 14mm}table{border-collapse:collapse;font-size:7.5pt;width:100%}td,th{border:1px solid #777;padding:2px 3px;vertical-align:top}th{background:#eee}h1{font-size:15pt}h2{font-size:12.5pt}h3{font-size:11pt}'
o=[]
for l in res.split('\n'):
    if re.match(r'\s*- ',l) and o and o[-1].strip and not re.match(r'\s*- ',o[-1]): o.append('')
    if l.startswith('|') and o and o[-1].strip and not o[-1].startswith('|'): o.append('')
    o.append(l)
hd=R+'scratch/RESULTS--PRELOOP.html'; pdf=R+'RESULTS--PRELOOP.pdf'
open(hd,'w').write('<html><head><meta charset="utf-8"><style>'+css+'</style></head><body>'+markdown.markdown('\n'.join(o),extensions=['tables'])+'</body></html>')
subprocess.run(['google-chrome','--headless','--no-sandbox','--disable-gpu','--no-pdf-header-footer',f'--print-to-pdf={pdf}',hd],capture_output=True,timeout=180)
for p in (hd,pdf): os.chmod(p,0o600)
print('built',os.path.getsize(pdf))
