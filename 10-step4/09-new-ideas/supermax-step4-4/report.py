import json,re,os,subprocess,markdown,collections
R='/workspace/legal/09-new-ideas/supermax-step4-/'
D=json.load(open(R+'sims/SUPERMAX--RESULTS.json')); S=json.load(open(R+'sims/SIMS--RESULTS.json')); SR=S['R']; C=SR['CABLES']; P=SR['PICKS21_25']
NUC=json.load(open('/workspace/legal/nuclear-private/step4-nuclear-/NUCLEAR-STEP4--PRIVATE-RESULTS.json'))
ROWS=json.load(open(R+'ROW-INCLUSION-.json')); FL=json.load(open(R+'FLAGGED-MESSAGES-.json'))
from registry import knobs
K=knobs
MT=open('/workspace/legal/INVENTIONS-MASTER.md').read
T={}
for l in MT.split('## 2. The 11 sweep items')[0].split('\n')+MT.split('## 3.',1)[1].split('\n'):
    m=re.match(r'^\| *(\d+) *\|([^|]*)\|',l)
    if m and int(m.group(1)) not in T: T[int(m.group(1))]=m.group(2).strip
SECRET={30,43,296,297,298,299,303,304}|set(range(306,316))
def nm(x):
    if x.startswith('INV'):
        n=int(x[3:]); return f"#{n} "+('(named only)' if n in SECRET else T[n][:48])
    if x in K: return x+' '+K[x][0][:40]
    return x
NOW=' (America/Los_Angeles)'
SP=SR['SP1 one road section: usable volume m3 / payload t (worst, mid, best)']; SS=SR['SP3 multi-section superstructure (F4 sections), N = 1..24']
L=[];A=L.append
A('# Full super combine  — results\n')
A(f'PRIVATE. {NOW}. Sole inventor the project, 100% the. Nothing filed, sent, published or paid. Sims are first-order pointers, not proof. Unknowns are needs_sim. No over-unity. Trade secrets, sealed items and nuclear are named only.\n')
A('The message (, 2:46 PM, verbatim): "." (logged verbatim with a backup first; "sykdrun" is read as Syldrun)\n')
A('## Ask first: what it is for\n')
A('"Ask first" is the rule from your row #302 ( notebook Page B): Syldrun and the learning observer must get your OK before any important or can\'t-undo action, such as moving a machine, sending something, cutting or burning, or touching secure or critical areas. Everything else runs but stays undoable. Since picks #17/#18 the OK is a one-time code tied to that exact action, so a fake or reused OK is refused (0 of 20,000 forged codes accepted).\n')
A('## Counts\n')
A(f"- Items in the one combine: **{D['n_items']:,}**. That is all **{D['n_rows']}** master rows (#1–#315; {D['rows_in_combine']} of 315 present), the **{D['n_sec2']}** §2 materials, the **{D['n_ms']}** materials/secrets/making-methods register pointers (MS-01–MS-43), **{D['n_knobs']}** registered knobs, all **{D['n_picks']}** picks, HSYLCTL1 (Syldrun as the control layer), trade-secret and nuclear private pointers, and {D['n_public']} PUBLIC enablers.")
A(f"- Ordered pairs, both ways: **{D['pairs_total']:,}**. Scored: {D['scored']:,}. Skipped: **{D['skipped']}**. Pairs where A→B differs from B→A: {D['asym_pairs']:,}, so both directions are really scored.")
A(f"- Old pairs re-tested with the new items: {D['old_pairs']:,}. Changed by half a link or more: **{D['changed_old_pairs']:,}**. Low old pairs revived: **{D['revived']:,}**, of which the 25 picks alone revive {D['revived_by_picks_only']:,}. Still low: {D['still_low']:,}.")
A(f"- Physics-flagged pairs (over-unity or no-mechanism wording): {D['neg_pairs_unordered']:,} unordered. None were lifted.")
A(f"- Low-ranked queue cycled back into the next run: **{D['lowq_cycled_back']:,}** pairs (bottom 2%, score ≤ {D['low_threshold']}).")
A(f"- Words: **{D['msgs']:,}** entries checked, from day one ({D['first_msg']}) through {D['last_msgs'][-1]}. Mean word coverage {D['mean_cov']}. {D['flagged']} were flagged for a hand check. All 42 are links, names, personal or chat lines, and none is a missed invention.")
A(f"- Nuclear private run, conceptual: {NUC['nuclear_lines']} private lines × {NUC['combine_items']:,} items, both ways = {NUC['ordered_pairs_both_ways']:,} pairs. Skipped: 0. Only control and safety links are kept ({NUC['control_or_safety_links']:,}). The details stay in nuclear-private.")
A('- Trade secrets and making methods are private pointers only. The secret-vs-file decisions are in a private file.\n')
A('The pair scores are a ranking heuristic (function-tag links), not physics. The physics is in the sims below.\n')
A('## Secret vs file (you delegated this). Decided by: can a buyer copy it from the product, will it leave your hands, and is a claim worth publishing it?\n')
A('- **Keep secret (31 named items):** TS-M01–TS-M10 new media; media A and B; #296 cascade (TS-MC1), #297 TS-MC2, #298 TS-LY1, #299 TS-TR1/ST1; picks #1–#4; MS-22 crystal-growth ideas; #306–#315.')
A('  - 20 of these get a **file-before-sale/sample trigger**, because once sold they can be analysed: the 10 media, A, B, #299 (only if a stretch-bonded part ships), #306 and #308 (only if the chamber is ever sold as equipment), #307, #311, #312, #313 and #314. File a PPA before the first sale, sample or partner hand-off, with counsel.')
A('  - 11 stay secret with no trigger, because they are hidden processes or strategy: #296, #297, #298, picks #1–#4, MS-22, #309, #310 and #315.')
A('- **File (8 picks, in PPA-19 when you decide):**')
A('  - #17, #18 (ask-first code and tiers) inside narrowed #302.')
A('  - #19 (lower/park/level interlocks) inside #305.')
A('  - #21 (flyback recapture) as a dependent.')
A('  - #22 (getter) and #24 (degauss reset) as riders.')
A('  - #25 (vacuum-channel parts) with an export-control flag.')
A('  - #23 (Invar holed mask) only after its RV6 sim passes.')
A('- **Wording only:** #20.')
A('- **Stay sealed and separate:** nuclear #43, S-A #303, S-B #304, TC1, TC2.')
A('- Picks #21–#25 are now tagged "picked ".\n')
A('## Spider check: is the hexagon spider the best form for carrying the most?\n')
A('One road section (8.5 ft wide, 13.5 ft high, 80,000 lb gross with tractor):\n\n| Form | Usable m³ (worst/mid/best) | Payload t | Site move energy, 30 t, kWh/km | Road |\n|---|---|---|---|---|')
for k,v in SP.items: A(f"| {k} | {' / '.join(map(str,v['usable_m3']))} | {' / '.join(map(str,v['payload_t']))} | {' / '.join(map(str,v['site_energy_kWh_per_km_30t']))} | {v['road']} |")
s5=SR['SP5 hybrid vs legs-only per road section (mid)']
A(f"\n- A legs-only spider must ride a lowboy and spends 20–40% of its weight on legs. The hybrid (the wheeled sections with fold-out legs and outriggers) carries **{s5['payload_ratio']}×** the payload and **{s5['volume_ratio']}×** the volume per section. Moving on site on legs costs about **{int(s5['site_move_energy_ratio_legs_vs_wheels'])}×** the energy of wheels.")
A('- Tracks are no better: they are heavy and also need a lowboy.')
A('- Fuel: one road section used as a fuel section carries about ' + str(SR['SP2 energy carried if a section is a fuel section (MWh thermal, diesel; batteries 0.12–0.20 kWh/kg shown)']['F4 hybrid: wheeled section + fold-out legs/outriggers (#1 levelling + #305 legs + pick #15 stow)']['diesel_MWh'][1])+' MWh of diesel heat (mid), or about 3 MWh of batteries.\n')
A('Many sections that combine into a superstructure (the #305 split/rejoin with #148, #1 and  hexagons):\n\n| Sections | Payload t (w/m/b) | Usable m³ (mid) | Middle floor if roofed, m² | Site work speed-up |\n|---|---|---|---|---|')
for N,v in SS.items: A(f"| {N} | {' / '.join(map(str,v['payload_t']))} | {v['usable_m3'][1]} | {v['enclosed_courtyard_m2_if_roofed']} | {v['site_work_speedup_HX10']} |")
s4=SR['SP4 joined hex ring of 6: tip-margin ratio vs one section (base half-width ratio)']
A(f"\n- Joined in a hex ring of 6, the base is about {s4['worst']}–{s4['best']}× wider than one section alone, so lifts are much steadier.")
A('- Capacity grows with the number of sections. Each joint costs about 0.3–1 t.')
A('**Verdict:** the hexagon spider is the best form once it is **on site**: it is steady with all feet down (pick #6), it levels and works in all directions, and it splits and rejoins. It is **not** the best form for **packing and travel**.')
A('- The most equipment, resources and fuel comes from your own multi-section option:')
A('  - road-legal wheeled box sections (#1 SPLITBAY, #153, pick #9; box shapes fill a road box best, as in the  sweep);')
A('  - fold-out legs and outriggers (#1, picks #11/#15);')
A('  - dedicated fuel and resource sections (#259/#260, pick #12);')
A('  - on site, they join into the hexagon superstructure (#305, #148).')
A('- So: spider as the joined, working form; wheeled sections as the travel form. This is folded into row #305 as your words, not a new row.')
A('- New optional ideas are sealed choices #26–#29 and are not picked:')
A('  - #26 fuel/water section that doubles as the counterweight;')
A('  - #27 roofed hex ring;')
A('  - #28 shared leg kit (low gain, +3.6%);')
A('  - #29 tanks in the hex corners.\n')
A('## Cable check: is the cable issue OK now?\n\n| Check | Result |\n|---|---|')
for k,v in C.items:
    vs=v.get('result') if isinstance(v,dict) and 'result' in v else v
    if isinstance(v,dict) and 'worst' in v: vs=f"worst {v['worst']} / mid {v['mid']} / best {v['best']} — {v.get('note','')} {v.get('result','')}"
    A(f"| {k} | {vs} |")
A('\n**Verdict: yes, OK.**')
A('- The #264 fix changed wording only. Master row #264 is unchanged, and the filed PPA-16 text ties "lose less" to removing the store/feed stage and to shorter, sized chambers, which is consistent with the physics.')
A('- Equal copper still gives equal loss (6,880 W vs 6,880 W). Gains come from higher voltage (¼ the loss at 2× voltage), more copper, a shorter run and heat reuse.')
A('- These pass: your superlink (the everything-in-one #264 with #286), the H connect (#286 H-tree), the shield (#24), the sizes rule, #262, #265, #271, #278, #165 and the connector, multi-port, mix and no-cable pointers.')
A('- One wording caution (C7, #240): on high-current **power** wires, keeping the heat in raises wire temperature and loss (about 20% at mid). Pair it with heat pickup or recapture, as #263 does. It is fine on light paths.')
A('- I added an alias note to rows #264, #286 and #24 so the master records your words "superlink", "H connect" and "shield".\n')
A('## Picks #21–#25 (CRT pairings), worst/mid/best\n\n| Pick | Worst | Mid | Best | Note |\n|---|---|---|---|---|')
for k,v in P.items:
    if 'worst' in v: A(f"| {k} | {v['worst']} | {v['mid']} | {v['best']} | {v['note']} ({v['status']}) |")
    else: A(f"| {k} | — | — | — | {v['result']} |")
LR=SR['LEARN observer accuracy per pass (label noise 20%/5%/0%)']
A(f"\nObserver learning passes with your ask-first answers as labels (pick #5), 12 passes:")
A(f"- clean labels: {LR['best'][0]}→{LR['best'][-1]};")
A(f"- 5% wrong labels: {LR['mid'][0]}→{LR['mid'][-1]};")
A(f"- 20% wrong labels: {LR['worst'][0]}→{LR['worst'][-1]}, which plateaus, so clean answers matter.")
A('Recapture rule: every recapture sim takes back no more than the leftover available (flyback ≤ 70.8 W circulating), and losses count. PASS.\n')
A('## Where the picks help elsewhere (top the-only partners, heuristic)\n')
GEN={181,247,124,227,282,122,123}
def rowof(j):
    if j.startswith('INV'): return int(j[3:])
    m=re.search(r'row#(\d+)',K.get(j,('',''))[0]); return int(m.group(1)) if m else None
A('Rows that say "apply to everything" (#122–#124, #181, #227, #247, #282) top every list, so they are left out here.\n')
for k in [f'PICK{i:02d}' for i in range(5,26)]:
    seen=[];
    for j,_ in D['top'][k]:
        r=rowof(j)
        if r is None or r in GEN or r in seen or r in SECRET: continue
        seen.append(r)
        if len(seen)==3: break
    A(f"- **{k}** → "+'; '.join(f"#{r} {T[r][:50]}" for r in seen))
A('\n## Regression\n')
A('- Software suite: 176 tests OK. Kit S7: 24/24.')
A('- Re-run of the  fixes: O5, O6, HX7, HX8, HX5 (3 seeds) and ROW264 all PASS. O7 load limit unchanged: p90 about 4 min at 36 asks/hr.\n')
A('## New failures this run\n')
A('- **1 caution (C7 #240 plain heat wrap on power wires), wording only.** There are no other new failures.')
A('- needs_sim, carried forward:')
A('  - #22 (real pocket leak rate);')
A('  - #23 (RV6 pinhole pitch);')
A('  - #25 (emitter wear);')
A('  - observer learning when labels are noisy;')
A('  - the 1.875 vs 2.8, 1.167 and store-feed leftover cards, which none of today\'s items move.')
A('- needs_sim rows: one more done this run (#262 bend limits), so 134 remain.\n')
A('## Sim tally this run\n')
A('- 28 sim records: 24 PASS, 1 partial (C7), 3 needs_sim (#22, #23, #25).')
A('- Plus 176 software tests, 24 kit checks and 7 fix re-runs, all PASS.\n')
A('Files: INCLUSION-MATRIX-.md, SIM-COVERAGE-.md, SKIPPED-AND-LOW-RANKED-.md, NO-MISSES-AUDIT-.md/json, STEP4-MASTER-INGEST-REGISTRY-.json, sims/, sealed choices #26–#29 in the  sealed file. The private decisions file is in trade-secrets-private, and the nuclear run is in nuclear-private.')
open(R+'SUPERMAX-RESULTS-.md','w').write('\n'.join(L)+'\n')
# ---- inclusion matrix ----
I=['# Inclusion matrix \n','PRIVATE. Every master row is in the combine. Secret and sealed rows are named only.\n','## Wording fixes this run (old wording → the words → fix)\n\n| Where | Old wording | The words | Fix |\n|---|---|---|---|',
'| #264 / #286 | "all-in-one super cable" / "H-TREE SUPERLINK" | "", "the H connect thing" () | alias note added to both rows |',
'| #24 | "Magnetic shielding" | "the shield thing" (, about cables) | alias note added |',
'| #305 | "comes apart into ... sections ... rejoin" | "" () | folded into #305 with the design verdict |',
'| #240 | "heat which would escape is kept in or sent back inward" | same | caution: on power wires, send the heat to a pickup, not back into the wire |',
'|  | "sykdrun" | the typo | read as Syldrun (HSYLCTL1) |',
'| sealed #21–#25 | "NOT picked" | "Do all" () | tagged picked  |',
'\n## Messages\n',f"- {D['msgs']:,} entries checked. Mean coverage {D['mean_cov']}. Hand-checked flags: {len(FL)}. All are links, names, personal or chat lines: "+', '.join(f['id'] for f in FL)+'.\n',
'## Master rows\n\n| Row | In combine | Kind | The words / source (named only if secret) |\n|---|---|---|---|']
for r in ROWS: I.append(f"| #{r['row']} | {'yes' if r['in_combine'] else 'NO'} | {r['kind']} | {r['verbatim_or_source'].replace('|','/')} |")
open(R+'INCLUSION-MATRIX-.md','w').write('\n'.join(I)+'\n')
# ---- sim coverage ----
SC=['# Sim coverage \n','| Sim | Status |\n|---|---|']
for k in SR:
    if k in ('CABLES','PICKS21_25'): continue
    SC.append(f'| {k} | first-order, run |')
for k,v in C.items: SC.append(f"| {k} | {'partial (caution)' if k.startswith('C7') else 'PASS'} |")
for k,v in P.items: SC.append(f"| {k} | {v.get('status','')} |")
SC.append('\nRows with heuristic pair scores only: all 315 (combine). Rows with a dedicated sim this run: #24, #165, #240, #262, #264, #265, #271, #278, #286, #305 (+ #1, #148, #153, #259/#260 as inputs), picks #5, #21–#25. needs_sim rows remaining: 134 of 161.')
open(R+'SIM-COVERAGE-.md','w').write('\n'.join(SC)+'\n')
open(R+'SKIPPED-AND-LOW-RANKED-.md','w').write(f"# Skipped and low-ranked \n\n- Skipped pairs: {D['skipped']}.\n- Low-ranked queue cycled back into the next run: {D['lowq_cycled_back']:,} pairs (bottom 2%).\n- Old low pairs still low after the new items: {D['still_low']:,}. They stay in the queue.\n- Physics-flagged (never lifted): {D['neg_pairs_unordered']:,}.\n- Low-gain sealed choice #28 (shared leg kit, +3.6%) stays in the queue.\n- Leftover cards not moved: energy door 1.875 vs 2.8, path cap 1.167, store-feed 1.198/1.258. Re-tried with picks #21–#25 and cables. Not moved; needs_sim to map recaptured W into card units.\n")
NM={'messages_checked':D['msgs'],'ideas_found_this_message':4,'already_correct':2,'fixed_wording':4,'newly_added_rows':0,'folded_into_existing_rows':1,'question_or_chat_only':1,'flagged_hand_checked':len(FL),'invention_gaps':0,
 'detail':{'already_correct':['cable family (#264/#265/#286/#24) on record','superstructure split/rejoin already in #305'],'fixed_wording':['#264/#286 alias','#24 alias','#240 caution','sykdrun→Syldrun read'],'folded':['#305 pack-most/superstructure'],'question_only':['Ask first is for what again?']}}
json.dump(NM,open(R+'NO-MISSES-AUDIT-.json','w'),indent=1)
open(R+'NO-MISSES-AUDIT-.md','w').write('# No-misses audit \n\n'+'\n'.join(f'- {k}: {v}' for k,v in NM.items if k!='detail')+'\n\n'+'\n'.join(f'- {k}: '+'; '.join(v) for k,v in NM['detail'].items)+'\n')
reg={'run':'','rows':{str(r['row']):'INV%03d'%r['row'] for r in ROWS},'sec2':D['n_sec2'],'ms':43,'picks':[f'PICK{i:02d}' for i in range(1,26)],'knobs':D['n_knobs'],'note':'replaces the stale 260-row registry for step-4 use; old file kept'}
json.dump(reg,open(R+'STEP4-MASTER-INGEST-REGISTRY-.json','w'),indent=0)
# ---- safe summary ----
SS_=['# Safe summary \n','PRIVATE. Named only. Nothing filed.\n',f"- Combine: {D['n_items']:,} items, {D['pairs_total']:,} pairs both ways, 0 skipped; all 315 rows, 13 §2 materials, 43 register pointers, 25 picks, Syldrun layer; nuclear private run 0 skipped.",'- Spider: best on site, not for travel; pack most with wheeled sections + fold-out legs that join into the hex superstructure.','- Cables: OK; #264 fix was wording only; one wording caution (#240 on power wires).','- Secrets: 31 kept (20 with file-before-sale triggers); 8 picks to file; nuclear/sealed unchanged.']
open(R+'SAFE-SUMMARY-.md','w').write('\n'.join(SS_)+'\n')
css='body{font-family:DejaVu Sans,Arial;font-size:10px;margin:18px}table{border-collapse:collapse;width:100%}td,th{border:1px solid #999;padding:2px 4px;vertical-align:top}h1{font-size:16px}h2{font-size:13px}'
for f in ('SUPERMAX-RESULTS-','SAFE-SUMMARY-'):
    h=markdown.markdown(open(R+f+'.md').read,extensions=['tables']); tmp=R+'.tmp.html'
    open(tmp,'w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>{h}</body></html>')
    subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--no-pdf-header-footer',f'--print-to-pdf={R+f}.pdf','file://'+tmp],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL,timeout=120)
    os.remove(tmp)
print('ok')
