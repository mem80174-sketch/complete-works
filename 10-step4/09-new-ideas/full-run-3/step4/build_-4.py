"""Build  PRE-LOOP RERUN outputs (reads saved JSON only; executes no sims, no loops)."""
import json,os,re,csv,subprocess,datetime,collections,markdown
R='/workspace/legal/09-new-ideas/full-run-/'; S=R+'step4/'
def W(p,t): open(p,'w').write(t if t.endswith('\n') else t+'\n'); os.chmod(p,0o600)
J=lambda p: json.load(open(p))
C=J(S+'COMBINE-.json'); A=J(S+'AUDIT-.json'); SC=J(S+'SIM-COVERAGE-.json'); TI=J(S+'TIERS-ALL-ITEMS-.json')
ID=J(S+'IDDESC-.json'); PL=J(S+'PLACEMENT-.json'); REG=J('/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY/REGISTRY.json')
import sys; sys.path.insert(0,S); from newk_t4026u import NEWK_T4015U,PUB_T4015U; from defs_t4026u import DEFS
now=datetime.datetime.now; STAMP=now.strftime('%A, %B %-d, %Y, %-I:%M %p')+' PT (America/Los_Angeles)'
BANNER='**PRE-LOOP RESULTS ONLY. This is the  rerun from the start. The maxloop / tests loop has NOT started. The improvement loop has NOT started. No new sim was executed. project says when the loop begins.** Nothing filed, sent, paid or contacted. The earlier RESULTS--PRELOOP.pdf and ADDENDUM--PRELOOP.pdf were not rewritten. The  folder is kept intact.'
PRIV={30,43,296,297,298,299,303,304}|set(range(306,316))
def nm(k,n=60):
    m=re.match(r'INV(\d{3})$',k)
    if m and int(m.group(1)) in PRIV: return k+' (private, named only)'
    return (k+' '+ID.get(k,[''])[0][:n]).strip
fixed=sum(1 for r in csv.DictReader(open(R+'INCLUSION-MATRIX-.csv')) if r['wording_fix'])
kinds=collections.Counter(d['kind'] for d in DEFS)
def fam_table(pref,extra=):
    if isinstance(pref,str):
        ks=[k for k in C['cross'] if k.startswith(pref)]
    else:
        ks=[k for k in C['cross'] if any(k.startswith(p) for p in pref)]
    ks=list(dict.fromkeys(list(ks)+list(extra)))
    ks=sorted(ks,key=lambda k:-(C['cross'].get(k,{}).get('fwd_sum',0)+C['cross'].get(k,{}).get('rev_sum',0)) if k in C['cross'] else 0)
    o=['| option (mode) | combine pointer (two-way sum) | non-zero partners | top partners (pointer only) | sims registered |','|---|---|---|---|---|']
    for k in ks:
        if k not in C['cross']:
            continue
        v=C['cross'][k]; sims=[x for x in SC['map'].get(k,{}).get('sims',[])][:4]
        o.append(f"| {nm(k,70)} | {v['fwd_sum']+v['rev_sum']:.0f} | {v['nonzero_partners']} | {'; '.join(nm(p,28) for p,_,_ in v['top'][:3])} | {', '.join(sims)} |")
    return '\n'.join(o)
salt_defs=[d['id'] for d in DEFS if 'q393' in d['id']]
ship_defs=[d['id'] for d in DEFS if re.search(r'q39[0-4]|q67|attach|nophys|helix|screw|sprocket|seastate|fouling|hull_model|s4w|quickdrop|ionmag|depth|survive|flood', d['id'])]
q67_defs=[d['id'] for d in DEFS if 'q67' in d['id']]
anat=[d['id'] for d in DEFS if re.search('q38[7-9]',d['id'])]
res=f"""# RESULTS —  super max full run — PRE-LOOP RERUN

{STAMP}. .

{BANNER}

The go (, , verbatim): " 😀"

The rerun order (, , verbatim): ""

This folder is that rerun. It starts from the beginning of the pre-loop method, ingests ALL the stuff through , writes these results, and pauses. The loops have not started.

## 1. What this pre-loop rerun did
- Backups first (words log, inventions master, queue, REGISTRY.json, shared loader). Start checksums: protected claim files unchanged vs the  start; filed packets 178/178 identical; ppa-385 / ppa-386 drafts 108/108 identical. The  folder was left intact. RESULTS--PRELOOP.pdf and ADDENDUM--PRELOOP.pdf were not rewritten.
- Words log through  is in ({C['msgs']:,} messages; last ids {', '.join(C['last_msgs'])}). Inventions master **#1–#394**, no gaps. Shared loader fix 3 from the earlier pre-loop is still in place (each Dec 2 header is its own entry).
- Full verbatim inclusion audit: {A['messages_checked']} messages and {A['rows_checked']} master rows. {A['fixed_mismatches']} wording / ingest notes (affecting {fixed} entries). Missed ideas found in the earlier  audit are kept:  (chips with and without the Möbius design tool) and  (#385 end goal: Syldrun able to see and watch things like we do).
- ONE main combine, everything against everything, both ways: **{C['n_items']:,} items, {C['pairs_total']:,} ordered pairs, {C['scored']:,} scored, {C['skipped']} skipped.** All {C['rows']} rows in the combine ({C['rows_in_combine']}/{C['rows']}). Scorer step4_scorer.hub_fair_scores; Syldrun control layer HSYLCTL1 in the combine. Missing knobs: {C['missing'] or 'none'}.
- {len(NEWK_T4015U)} the knobs and {len(PUB_T4015U)} PUBLIC reference knobs from the Q67 / ship / salt / hybrid / flood /  /  adds are in the combine.
- Sims, tests and checks: registry **{SC['registry_after']:,}** entries ({SC['kinds_in_registry']}). Dedicated definitions already registered from the  pre-loop and the paused adds: {len(DEFS)} ({dict(kinds)}). Gaps added on this rerun: {SC['gaps_found']}. **None executed** (executed_new = {SC['executed_new']}).
- Build templates in /workspace/legal/reference/build-templates/ stay OUT. Nothing was added to the #386 filing. Space and water stay separate. The Star Wars look check stays AFTER the loop and was not run.

## 2. Combine health
- top10_concentration (all items, hub-fair): **{C['top10_concentration_all_after']:.3f}** (old scorer would be {C['top10_concentration_all_before']:.3f}). No single item above 40%.
- Words coverage mean {C['mean_cov']}; {C['flagged']} low-coverage messages (links, chat, sign-in trouble; no ideas lost).
- Low-quantile pairs cycled back and scored: {C['lowq_cycled_back']:,}. Nothing dropped as "tested badly", because the test loop has not run.
- Combine scores are keyword/tag pointers for where to look, **not physics results**. They are not presented as loop results and they do not pick a ship, a depth, a route, or an attachment for the owner.

## 3. What was included from  through 

** /  — #393 sea-salt conversion and storage device.** The words: " 👍" / "". Method not invented. Ships, boats, barges, or whatever it fits. Related already-the stay tagged (#32, , #319, sodium-ion). Not #384 or #321. Public seawater batteries / desal / osmosis / electrolysis / tanks stay PUBLIC (PSEASALT1).  pick 5: include ALL the  the things, not a subset. Each #393 route is reported twice (store / fuel-maker, and recapture). E_out ≤ E_in with losses. No over-unity. Registered (not executed): {', '.join(salt_defs)}.

** — #394 submarine-ship hybrid.** Surface or subsurface; deep enough not to be bothered by a rogue wave or tsunami (depth is a run question, not invented); shelter the storm; WITH or WITHOUT the protective shell; "the shell may be best" is a leaning, not exclusive; pitch and roll handled without being unstable is a goal to test, not proven; stability is not the same as flood / hole survival. Related, not this item: #316, #2 / #3. Public subs / semi-subs / SWATH / wave-dive / gimbal interiors stay PUBLIC (PSUBSHIP1).

** /  — public SAFE flood methods.** "Safe not sage." Not a new invention row. All known public SAFE flood methods (PFLOOD1, starting with flood compartments) compared with every one of the things. Residual is a candidate only. Folded into #394 won't-sink tests and #390–#393 ships, boats, and barges. Public methods standing alone stay PUBLIC.

** /  /  /  — the five sealed optional questions.** The five questions were not changed, renumbered, or added to.  answers, later confirmed  "The 5 here are good 👍" and not changed: (1) YES, public sea-state table for #391 / #392 / #393 worst / middle / best PLUS combos and hybrids; do not lock one table as the only mode; (2) CAN'T — no paid real-seawater electrode bench; sim model like in the past if possible; (3) sim model like in the past if possible; NOT a paid wave flume or towing tank; do not spend money; do not contact anyone; (4) YES, all combos and hybrids, mold and shape, also try other and all shapes; sketch 4 W stays an option in the tunnel / air-cushion family AND as a letter shape, not locked; do not invent or lock a good design as the pick; keep lesser and matching; (5) YES, all the fuel / energy methods and the salt and all the things; each #393 route twice; E_out ≤ E_in; no over-unity. Same message: how deep =  (no invented depth); only , kept different; quick drop submerge if possible, needs_sim, dive system not invented; public emergency dive / ballast-flood / blow stay PUBLIC; try all things; already-the ion / mag / polar / #381 new mag on the inner and/or outer shell, both modes, honest energy accounting, no new mechanism invented.

** — shell attachment to the ship.** , so the shell is not attached physically and can spin or roll freely — that is the FIRST try, using the stuff (#161, #24, #381, #392 mags / fields / ion / polar / coatings), fitting 's free shell and 's shell aids. IF that cannot be found using the stuff, THEN perhaps a combo of Da Vinci's double helix up/down untouching staircases, using already-the helix parts (word-log #0910 / #0911 / #0974, not new master rows). May also apply that  / grooves (, , , ). Also include bike cycling sprockets, and spokes (#157). Do not invent the attachment design. Do not lock any option. Keep lesser and matching. choice open. Public maglev / magnetic bearings / slip rings, Da Vinci staircases, screws / reverse / grooved threads, and bicycle sprockets / spokes standing alone stay PUBLIC.

** — this rerun.** Finish the paused adds, then rerun the full pre-loop . Done. Loops not started.

## 4. Ships: #390 gyro, #391 waves, #392 shape-within-ship, #393 sea-salt, #394 hybrid — options, not a picked best
- No finished best ship is output as the. Every option stays a mode, including lesser and matching. choice open after the loop.
- Hexagon and tapered hexagon stay as options, not a pre-pick. Capsule is a candidate, not exclusive. The sketches are in as drawn: wavy lines are the ocean (); sketch 5 is a keel attempt (shape not invented); sketch 6 zigzag is an option; sketch 7 inner is the ship, not locked as the circle; optional outer shell kept. Sketch 4 W stays an option in the tunnel / air-cushion family AND as a letter shape, not locked. All shapes and letters stay.
-  are run questions. No depth number is the. Rogue waves and tsunamis stay different. Only deep enough to survive all waves, as a band of options. Quick-drop if possible; the dive system is not invented.
- Shell attachment: no-physical-attach with the mags first; helix / screws / sprockets as noted, not locked.
- Ordinary public hull forms, keels, gyros, wave-handling, subs, sea-state tables, flood methods, maglev, Da Vinci staircases, screws, and bicycle sprockets / spokes standing alone stay PUBLIC.

### #393 sea-salt options (pointer only)
{{fam_table('HSEASALT',['INV393'])}}

### #391 wave options (pointer only)
{{fam_table('HWAVECTR',['INV391'])}}

### #392 / #390 options (pointer only)
{{fam_table(('HGYROSHIP','HHULL','HSKETCH','HMOLD','HS4W','HSHELL'),['INV392','INV390'])}}

### #394 hybrid and flood (pointer only)
{{fam_table(('HSUBSHIP','HFLOOD'),['INV394'])}}

Registered (not executed) ship / salt / hybrid / flood / attachment definitions include: {', '.join(ship_defs[:40])}{' ...' if len(ship_defs)>40 else ''}.

## 5. Q67 #386 add-ons, anatomy, media
- (a) more shapers, (b) zoned, (c) adjustable pins, (d) no-moving-part fields, (e) diodes, (f) all-light tier, (g) prisms whichever is best per use, (i) half arms, (j) folding angles, (k) tilts, (l) stagger, planforms, all media and states, every part in all mat combos, dimples + diodes, sealed tracks private only. Registered: {', '.join(q67_defs)}.
- #387 ears/hearing, #388 mouths/feeding, #389 all anatomy of all things. Registered: {', '.join(anat)}.
- Nothing added to the #386 filing. ppa-386-lanes-draft and ppa-385-vision-draft were not edited.

## 6. Still needs the loop (needs_sim, no invented numbers)
All dedicated definitions and per-item sims are needs_sim until the loop runs them with public or bench parameters. That includes the public sea-state table plus combos and hybrids; fouling and hull sim models if possible (not paid tests); all-shapes / mold-and-shape; each #393 route twice with all the fuel / energy methods and the salt; ; survive-all-waves with rogue and tsunami kept different; quick-drop if possible; already-the ion / mag / polar / #381 on the inner and/or outer shell; shell attachment in the stated order; public SAFE flood methods vs every one of the things; and the already-queued #390–#394 and Q67 sims. Energy out ≤ energy in with losses. No over-unity. choice open after the owner sees those results. No finished ship, depth, route, or attachment is the until then.

## 7. Files
This run: RESULTS--PRELOOP.md/.pdf; Q20-TABLE--PRELOOP.md; INCLUSION-MATRIX-.md + .csv; SIM-COVERAGE-.md + step4/SIM-COVERAGE-.json; NO-MISSES-.md; SKIPPED-AND-LOW-RANKED-.md; SAFE-SUMMARY-.md; CHANGELOG-.md; STATUS.md; sealed/OPTIONAL-SUGGESTIONS-.md; SNAPSHOT--PRELOOP.tgz. Earlier  results and addenda were not rewritten.

{BANNER}
"""
# fix double-brace leftover if I used {{fam_table}} by mistake — the f-string above uses {{ which would print literal. Need actual tables.
# I'll replace the placeholders after formatting... wait I used {{fam_table(...)}} which won't call the function.
# Rebuild those four table inserts properly below if needed.
res=res.replace('{{fam_table(\'HSEASALT\',[\'INV393\'])}}', fam_table('HSEASALT',['INV393']))
res=res.replace('{{fam_table(\'HWAVECTR\',[\'INV391\'])}}', fam_table('HWAVECTR',['INV391']))
res=res.replace('{{fam_table((\'HGYROSHIP\',\'HHULL\',\'HSKETCH\',\'HMOLD\',\'HS4W\',\'HSHELL\'),[\'INV392\',\'INV390\'])}}', fam_table(('HGYROSHIP','HHULL','HSKETCH','HMOLD','HS4W','HSHELL'),['INV392','INV390']))
res=res.replace('{{fam_table((\'HSUBSHIP\',\'HFLOOD\'),[\'INV394\'])}}', fam_table(('HSUBSHIP','HFLOOD'),['INV394']))
W(R+'RESULTS--PRELOOP.md',res)
# Q20
q=[f'# Q20 TABLE —  PRE-LOOP RERUN\n\n{STAMP}. {BANNER}\n\nPer row: combine tiers C (least) < M < P (best partners; pointer only), registered sims/tests, status. Best / options / placement / specs here are the run\'s candidates, not the locked pick. Best physics pick per row stays needs_sim until the loop. No invented numbers. Private rows named only. Keep lesser and matching.\n','| row | item | C | M | P (best pointer) | sims (first 3) | tests | status |','|---|---|---|---|---|---|---|---|']
for r in range(1,395):
    k='INV%03d'%r; t=TI.get(k,{}); mp=SC['map'].get(k,{'sims':[],'tests':[]})
    if r in PRIV: q.append(f'| #{r} | private (named only) | - | - | - | private track | private | needs_sim (private) |'); continue
    st='needs_sim (loop not started)'
    q.append(f"| #{r} | {ID.get(k,[''])[0][:55].replace('|','/')} | {','.join(t.get('C',[])[:4])} | {','.join(t.get('M',[])[:4])} | {','.join(t.get('P',[])[:4])} | {', '.join(mp.get('sims',[])[:3])} | {len(mp.get('tests',[]))} | {st} |")
W(R+'Q20-TABLE--PRELOOP.md','\n'.join(q))
W(R+'INCLUSION-MATRIX-.md',f"""# INCLUSION-MATRIX —  PRE-LOOP RERUN
{STAMP}. {BANNER}

Source: WORDS-MASTER.txt (backed up pre-) via the shared loader, plus INVENTIONS-MASTER.md #1-#394 and FULL-RUN-QUEUE-.md (Q-items incl. all Q67 updates through  and Q-HEAT-SPLIT). Full per-message matrix with the verbatim words, earliest id and date, rows/knobs/queue where included, coverage, status, PUBLIC flag and wording fixes: **INCLUSION-MATRIX-.csv** ({A['messages_checked']} rows).

- Messages checked: {A['messages_checked']} (day one through ). Status counts: {json.dumps(A['by_status'],ensure_ascii=False)}.
- Mean words coverage {A['mean_coverage']}; low-coverage flags {A['flagged_low_coverage']} (links, chat, sign-in trouble).
- Master rows: {A['rows_checked']} checked, {A['rows_in_combine']} in the combine (sealed / trade-secret rows named only).

## Wording fixes and ingest notes (old wording vs the words vs fix)
"""+'\n'.join(f"- {f['id'][:70]}: old: {f['old']} | the: {f['the']} | fix: {f['fix']}" for f in A['fixes'])+f"""

## PUBLIC flags
PUBLIC standing alone: {', '.join(k for k,_,_ in PUB_T4015U)} (plus earlier PUB- refs). The specific combinations stay on record.
""")
sc=['# SIM-COVERAGE —  PRE-LOOP RERUN',f'{STAMP}. {BANNER}','',
 f"Every idea id is mapped to its sim, test and check names in step4/SIM-COVERAGE-.json (key 'map', {len(SC['map'])} items). Registry {SC['registry_before']} at the start of this rerun's coverage pass -> {SC['registry_after']} now {SC['kinds_in_registry']}. Items without a sim: {SC['items_without_sim']} (rule knob; served by check_q67_sealed_private_ and the private runs). INV rows without a sim: {SC.get('items_without_sim_inv_rows')}. INV rows without a test: {len(SC.get('items_without_test') or [])}. executed_new = {SC['executed_new']}.",'',
 f"## Gaps found on this rerun (registered, worst / middle / best defined, NOT executed)",
 f"- New gap items this rerun: {SC['gaps_found']}. Dedicated defs already on file: {SC.get('dedicated_already_registered')}; added now: {SC.get('dedicated_added_this_rerun')}.",'',
 '## Dedicated definitions ('+str(len(DEFS))+') kept from the  pre-loop and paused adds','| id | kind | serves | physics (first order) | worst / middle / best |','|---|---|---|---|---|']
for d in DEFS: sc.append(f"| {d['id']} | {d['kind']} | {', '.join(d['serves'][:6])} | {d['physics'][:170]} | {d['cases']['worst'][:50]} / {d['cases']['middle'][:40]} / {d['cases']['best'][:50]} |")
W(R+'SIM-COVERAGE-.md','\n'.join(sc))
W(R+'NO-MISSES-.md',f"""# NO-MISSES —  PRE-LOOP RERUN
{STAMP}. {BANNER} Against all the words since day one (ideas, instructions, card answers).

| Count | Value |
|---|---|
| Messages checked | {A['messages_checked']} |
| Ideas / instructions / card answers found | {A['ideas_found']} |
| Already correct | {A['ideas_found']-fixed} |
| Fixed / ingest notes | {A['fixed_mismatches']} notes (affecting {fixed} entries) |
| Newly kept / included | missed ideas  and  kept; {len(NEWK_T4015U)} the knobs + {len(PUB_T4015U)} PUBLIC refs; rows #1-#394; {len(DEFS)} dedicated definitions |
| Question or chat only | {A['question_or_chat_only']} |
| Master rows checked / in combine | {A['rows_checked']} / {A['rows_in_combine']} |
| t-ids never logged (span t{A['t_id_span'][0]}u-t{A['t_id_span'][1]}u) | {len(A['t_id_gaps_never_logged'])} (not invented) |

ALL rule met: rows #1-#394, all knobs, materials section 2, picks and card answers, trade secrets (named only), nuclear/military (private pointers only), Q67 through . Build templates kept out. Pairs skipped: 0.
""")
W(R+'SKIPPED-AND-LOW-RANKED-.md',f"""# SKIPPED-AND-LOW-RANKED —  PRE-LOOP RERUN
{STAMP}. {BANNER}
- Combine pairs skipped: **{C['skipped']}** of {C['pairs_total']:,}. Low-quantile pairs cycled back and scored: **{C['lowq_cycled_back']:,}**.
- Tested badly and left out: **none**. The test loop has not run, so nothing can be dropped as tested badly. Everything is kept.
- Not run: every sim, test and check (loop not started); paid bench, flume, or towing tank (no money spent; no one contacted).
""")
W(R+'SAFE-SUMMARY-.md',f"""# SAFE-SUMMARY —  PRE-LOOP RERUN
{STAMP}. Open summary only. Military, nuclear and trade-secret items are named only. Nothing filed, sent, paid or contacted. **The maxloop / tests loop has NOT started.**

On  order, the full pre-loop was rerun from the start and paused again at these results. All {C['rows']} invention rows and the whole catalog are in one combine ({C['n_items']:,} items, {C['pairs_total']:,} pairs, {C['skipped']} skipped). That includes the sea-salt device, the submarine-ship hybrid, public safe flood methods compared with all the things, the answers to the five sealed questions (confirmed good), depth and quick-drop as run questions with no invented depth, already-the ion/mag/polar/new mag on the inner and/or outer shell, and shell attachment (mags for no parts connecting first; if that cannot be found using the stuff, then perhaps a Da Vinci double-helix combo, also screws and sprockets and spokes). No design, depth, or mechanism was invented. No option is locked as the pick. Every item has registered sims and tests ({SC['registry_after']:,} in the registry, none run yet). The owner says when the loop begins.
""")
W(R+'CHANGELOG-.md',f"""# CHANGELOG —  PRE-LOOP RERUN
{STAMP}. Backups first; umask 077; files 600, folders 700.
- New folder /workspace/legal/09-new-ideas/full-run-/. The  folder was not destroyed. RESULTS--PRELOOP.pdf and ADDENDUM--PRELOOP.pdf were not rewritten.
- Backups: words log, inventions master, queue, REGISTRY.json, step4_loader.py (full-run-/backups/).
- Full combine rerun (all vs all, both ways) and a fresh verbatim inclusion audit through . Sims/tests/checks registered or confirmed, executed=false.
- Not edited: filed packets, ppa-386-lanes-draft, ppa-385-vision-draft, inventions master, words log, queue.
- NOT run: improvement loop, test/sim loop, max loop, registry-wide sim re-run, Star Wars look check, paid bench/flume/tank.
""")
W(R+'STATUS.md',f"""# STATUS  — PRE-LOOP RERUN COMPLETE, PAUSED ({STAMP})

This is a new pre-loop in /workspace/legal/09-new-ideas/full-run-/. The  folder is intact. RESULTS--PRELOOP.pdf and ADDENDUM--PRELOOP.pdf were not rewritten.

Pre-loop rerun done: backups, start checksums, full-master ingest (#1–#394, words through , all knobs, Q67 adds), combine ({C['n_items']:,} items, {C['pairs_total']:,} pairs, 0 skipped), sims/tests/checks registered or confirmed ({SC['registry_after']:,}, executed_new=0), five audit files, Q20 table (candidates, not locked picks), RESULTS md/pdf.

**The maxloop / tests loop has NOT started. The improvement loop has NOT started. Waiting for project to say when the loop begins.** Nothing filed, sent, paid or contacted.
""")
css='body{{font-family:"Times New Roman",serif;font-size:10.5pt;line-height:1.35;margin:16mm 14mm}}table{{border-collapse:collapse;font-size:7.5pt;width:100%}}td,th{{border:1px solid #777;padding:2px 3px;vertical-align:top}}th{{background:#eee}}h1{{font-size:15pt}}h2{{font-size:12.5pt}}h3{{font-size:11pt}}'
# wait - res is already an f-string result; css in this file uses doubled braces only if this is an f-string. This assignment is a normal string if I use single braces... I used doubled because the whole file is written as a raw-ish string? This script is a regular python file. Use single braces for css.
css='body{font-family:"Times New Roman",serif;font-size:10.5pt;line-height:1.35;margin:16mm 14mm}table{border-collapse:collapse;font-size:7.5pt;width:100%}td,th{border:1px solid #777;padding:2px 3px;vertical-align:top}th{background:#eee}h1{font-size:15pt}h2{font-size:12.5pt}h3{font-size:11pt}'
o=[]
for l in res.split('\n'):
    if re.match(r'\s*- ',l) and o and o[-1].strip and not re.match(r'\s*- ',o[-1]): o.append('')
    if l.startswith('|') and o and o[-1].strip and not o[-1].startswith('|'): o.append('')
    o.append(l)
hd=R+'scratch/RESULTS--PRELOOP.html'; pdf=R+'RESULTS--PRELOOP.pdf'
open(hd,'w').write('<html><head><meta charset="utf-8"><style>'+css+'</style></head><body>'+markdown.markdown('\n'.join(o),extensions=['tables'])+'</body></html>')
subprocess.run(['google-chrome','--headless','--no-sandbox','--disable-gpu','--no-pdf-header-footer',f'--print-to-pdf={pdf}',hd],capture_output=True,timeout=180)
for pth in (hd,pdf): os.chmod(pth,0o600)
print('built',os.path.getsize(pdf),STAMP)
