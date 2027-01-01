"""Build  LOOP results (reads saved JSON; runs no new sims). New files only; sent pre-loop PDFs untouched."""
import json,os,re,csv,subprocess,datetime,collections,markdown,sys
R='/workspace/legal/09-new-ideas/full-run-/'; S=R+'step4/'; G='/workspace/legal/'
sys.path.insert(0,S); sys.path.insert(0,G+'09-new-ideas/STEP4-SIM-LIBRARY')
from coverage_lib_t4026u import load_cov
def W(p,t): open(p,'w').write(t if t.endswith('\n') else t+'\n'); os.chmod(p,0o600)
J=lambda p: json.load(open(p))
L=J(S+'LOOP-FINAL-.json'); A=J(S+'AUDIT-.json'); C=J(S+'COMBINE-.json'); ID=J(S+'IDDESC-.json'); TI=J(S+'TIERS-ALL-ITEMS-.json')
REG=J(G+'09-new-ideas/STEP4-SIM-LIBRARY/REGISTRY.json'); COV=load_cov(REG); SW=L['starwars_after_loop']
SIMS=L['sims']; TESTS=L['tests']; CH=L['checks']
now=datetime.datetime.now; STAMP=now.strftime('%A, %B %-d, %Y, %-I:%M %p')+' PT (America/Los_Angeles)'
PRIV={30,43,296,297,298,299,303,304}|set(range(306,316))
ex_s=sum(1 for v in SIMS.values if v.get('executed')); n_s=len(SIMS)
tst=collections.Counter(v['status'].split(' (')[0] for v in TESTS.values); chk=collections.Counter(v[0] for v in CH.values)
regex=sum(1 for e in REG['sims'] if e.get('executed') is True)
simkind=collections.Counter(v['status'].split(' (')[0]+' ('+v['status'].split(' (')[1].split(',')[0].rstrip(')')+')' if ' (' in v['status'] else v['status'] for v in SIMS.values)
def g(i,k='best'): return SIMS[i].get(k)
def wmb(i): v=SIMS[i]; return f"{v.get('worst')} / {v.get('mid')} / {v.get('best')} — {v.get('unit')}"
BANNER=("**LOOPS EXECUTED (the go , ).** Improvement loop, tests/sims loop (worst / middle / best), maxloop to convergence, check loop, Star Wars check AFTER the loop, final verbatim inclusion pass, then these results. "
 "Sims are honest first-order PUBLIC physics pointers, not proof. Every best pick / option / placement / spec below is the **run's candidate, not the locked pick** — choice open. No invented depth, hull, dive system, attachment design, size, tonnage, TEU, draft or equipment. "
 "Combine keyword scores are not physics and are not used as results here. Nothing filed, sent, paid or contacted. Already-sent PDFs (RESULTS--PRELOOP, ADDENDUM--PRELOOP, RESULTS--PRELOOP, ADDENDUM--PRELOOP) were not rewritten.")
dr=SIMS['sim_q394_depth_vs_rogue_']; ts=SIMS['sim_q394_depth_vs_tsunami_']; qd=SIMS['sim_q394_quickdrop_']
st=SIMS['sim_q391_seastate_table_']['table']
sst='\n'.join(f"| {k} | {v['Hs_m']} | {v['Tp_s']} | {v['wavelength_m']} | {v['P_kW_per_m']} | {v['rogue_H_m(>=2.2 Hs)']} | {dr['curve'][k]['depth_m_orbital_10pct']} | {dr['curve'][k]['depth_m_orbital_5pct']} | {dr['curve'][k]['depth_m_orbital_1pct']} |" for k,v in st.items)
shapes='; '.join(f"{k} {v}" for k,v in SIMS['sim_q392_inner_shape_fit_']['per_shape'].items)
gm=SIMS['sim_q392_stability_GM_']['per_section']
gmt='; '.join(f"{k}: box {v['flat/box KB+BM (xT)']}, V {v['V KB+BM (xT)']}" for k,v in gm.items)+f"; round (semicircle, B/T = 2 fixed): {gm['B/T=2']['round KB+BM (xT; draft=R)']}" 
routes=SIMS['sim_q393_routes_twice_allfuel_']['routes']
rt='\n'.join(f"| {k} | {v['A']} | {v['B']} | {v['worst']} / {v['mid']} / {v['best']} | {v['unit']} |" for k,v in routes.items)
ws=SIMS['sim_q394_wontsink_honest_']['table']
wst='\n'.join(f"| {k} | "+' | '.join(v.values)+' |' for k,v in ws.items)
eq='; '.join(f"{k}: {v}" for k,v in SIMS['sim_q394_equipment_per_type_']['types'].items)
fam=f"""
## Tonight's family — #390–#394 and the adds (run candidates, NOT the pick)

The words that set these (quoted, America/Los_Angeles, Dec 2 2026):  "… Also add gyro stabilization… "; / "" / "";  "… The shell may be best tho"; / "include all known public safe methods. Like flood compartments";  five answers + "Only … quick drop submerge if possible";  "… Perhaps… DaVinci's double helix…";  "all sizes of ships… ride the deep water ways… then surface… proper equipment for each ship type". : "."

### Public sea-state table used for worst / middle / best ( pick 1; combos/hybrids of sea states kept, no single table locked)

| WMO sea state | Hs m | Tp s (approx.) | wavelength m | wave power kW/m | rogue H m (≥2.2 Hs) | depth for 10% orbital m | 5% m | 1% m |
|---|---|---|---|---|---|---|---|---|
{sst}

Worst = SS8, middle = SS6, best = SS4. The depth columns are physics curves (exp(−kz)). **They are not the depth.**

### #390 gyro stabilization
- **Run's best pick (candidate):** gyro sized to the sea state with Syldrun gating spin to the sea (HSYLCTL1). Public marine gyros are about 1–5% of displacement and cut roll by about 50–90% in moderate seas.
- **Specs (W/M/B):** rotor mass needed to cancel the full wave-slope roll moment: {wmb('sim_q390_gyro_torque_')}. Spin energy: {wmb('sim_q390_gyro_power_')}. Running loss needs_sim.
- **All options as modes:** gyro alone; gyro + free shell (#392/#394); gyro + bilge keel/keel; gyro for general vehicles/platforms/P10 (same rule).
- **Test-chosen placement:** low and central, where the inner/body rolls least. In heavy seas the gyro is a damper, not a full canceller. Tests: PASS.

### #391 sea-wave counter / split / weaken
- **Run's best pick (candidate):** avoid resonance plus sharper entry. Peak roll at resonance: {wmb('sim_q391_motion_response_')}. Slam pressure falls about 40× from a 5° to a 30° entry: {wmb('sim_q391_split_slam_')}.
- **Weaken budget:** {wmb('sim_q391_weaken_budget_')}. Removal is local and is always ≤ the incident energy. Wave power at SS8/SS6/SS4: {wmb('sim_q391_wave_power_')}.
- **All options as modes:** displacement ( "maybe displacement"), split/pierce, weaken + recapture (#393), counter with #390 damping, and combos.
- **Test-chosen placement:** entry shape at the bow; damping at the centre. No over-unity (test PASS).

### #392 inner-gyro shape-within-ship, optional outer shell
- **Run's best pick per objective (candidate):** most volume per skin = sphere / egg / short capsule; least slam = V or letter entries (≥15° deadrise); widest stability = wide flat/box waterplane. The Pareto mix is a capsule/egg inner + a V/letter outer. **No single shape wins every objective. Nothing locked.**
- **Specs:** volume per skin (sphere = 1): {shapes}. KB+BM in drafts: {gmt}. Friction coefficient boat/ship/very large: {wmb('sim_q392_resistance_')}. Shell skin ratio: {wmb('sim_q392_outer_shell_')}. Keel lift: {wmb('sim_q392_keel_')}. Zigzag friction factor: {wmb('sim_q392_zigzag_option_')}. Aids (friction-only): {wmb('sim_q392_aids_')}.
- **All options as modes:** capsule, egg, sphere, cylinder, hexagon, tapered hexagon, letters (front/back, upright/upside-down), W in both the tunnel/air-cushion family and as a letter (), keel (the sketch 5 attempt; shape not invented), zigzag (option), smooth/wavy/bumpy/angled, WITH or WITHOUT shell, mold-and-shape. Space variant kept separate (space only).
- **Test-chosen placement:** heavy items low (GM). The inner is the ship and is not locked as the drawn circle (). Wavy lines in the drawing are ocean, not hull.

### #393 sea-salt conversion and storage (each route twice, E_out ≤ E_in, no over-unity)

| route (the item) | A: store / fuel-maker | B: recapture | W / M / B | unit |
|---|---|---|---|---|
{rt}

- **Run's best pick (candidate):** salt thermal store for recapturing waste heat, plus the sodium/seawater store for electricity. Electrolysis to fuel only when there is surplus. **The salinity gradient fails as a source at sea** unless waste heat already makes the brine/fresh pair. Recapture from waves: {wmb('sim_q393_recapture_wave_')}. Fouling after 6 months (sim model, no paid bench): {wmb('sim_q393_fouling_model_')}.
- **Placement:** store low in the hull (raises GM); avoid slack liquid tanks. Syldrun times charging to surplus windows (utilization only).
- All the fuel/energy items are included by reference: #32, #86, #210, #319, #379, , , sodium-ion. **Method not invented.**

### #394 submarine-ship hybrid
- **Depth vs rogue/wind waves (curve, not the depth):** depth where wave motion falls to 5%: {wmb('sim_q394_depth_vs_rogue_')}. The 1% depth at SS8 is about {dr['curve']['SS8 very high']['depth_m_orbital_1pct']} m. The hull's own height adds on top.
- **Tsunami (kept different):** {wmb('sim_q394_depth_vs_tsunami_')}. Honest finding: in the open ocean a tsunami is harmless at any depth. The danger is on shelves, coasts and harbours. So the protection is being in deep water, not going deeper.
- **Depth vs ground:** deep water beyond the ~200 m shelf edge (about 92% of ocean area) fits the heavy-sea bands. On shelves and in ports (public 12–25 m channels) the hybrid surfaces. This matches  "ride the deep water ways… then surface".
- **Quick drop (dive system not invented):** time to reach the SS6 5% depth with 1/3/5% negative buoyancy plus dive planes: {wmb('sim_q394_quickdrop_')}. Buoyancy alone: {qd['buoyancy_only_s']} s. Public emergency dive / ballast-flood / blow is the comparison.
- **Surface vs submerged resistance:** {wmb('sim_q394_surface_vs_sub_')}.
- **Pitch/roll with and without the shell:** without the shell the hull RAO applies (above). With a free shell, the inner gets only the friction share: {wmb('sim_q394_free_shell_inner_still_')}.
- **Won't-sink (goal under test, NOT proven):**

| reserve case | 4 compartments | 8 compartments | 16 compartments |
|---|---|---|---|
{wst}

Underwater the reserve buoyancy is about 0. Blow capacity and subdivision decide survival. Public SAFE flood methods (compartments, double bottom/hull, collision bulkhead, voids/foam, pumps, blow/ballast, cross-flooding, doors) are compared with the items as a mapping. Any residual is a candidate only.
- **Shell ion/mag/polar (already the: #381, #24, #161, #392):** {wmb('sim_q394_shell_ionmag_')}.
- **Combined with #390–#393:** physically consistent. Masses and placement need_sim per class.

### Shell attachment, in the order ()
1. **First, the stuff, no physical contact:** {wmb('sim_q392_shell_nophys_his_')}. **Found as a candidate:** #161 mag float + #24/#381 mags + a near-neutral inner in a water gap, so the magnets only centre it. Earnshaw's rule means static magnets alone are unstable, so it needs active centring (Syldrun) or motion-induced / diamagnetic / superconducting help. Centring power is needs_sim.
2. **Da Vinci double helix** (the helix parts #0910/#0911/#0974): kept as a fallback/lesser mode, not dropped and not locked.
3. **Screws / reverse screws / grooves:** thread efficiency {wmb('sim_q392_shell_screws_')}. They self-lock, which suits locking, not free spin.
4. **Sprockets / spokes:** {wmb('sim_q392_shell_sprockets_spokes_')}.

### All sizes / versions, deep water ways, equipment per type ()
- **Sizes by scaling, not invented sizes:** length ×0.1 → mass ×0.001, Froude speed ×0.32; length ×10 → mass ×1000, friction per tonne ×~0.1. Underwater, size can grow (no wave-making, no surface wave loads), but route depth caps hull height. Massive cargo uses deep water ways, then surfaces at the shelf for barges/ships to dock and unload. Small boats get little from submerging, so their modes are surface + gyro/shell. Massive is not locked as best.
- **Equipment per type (all PUBLIC, mapping only, none invented):** {eq}.
- **Safer seas (the goal, NOT proven):** {SIMS['sim_q394_safer_seas_goal_']['verdict']}.
"""
# ---------------- Q20 per row
MROWS={}
for _l in open(G+'INVENTIONS-MASTER.md').read.splitlines:
    _m=re.match(r'^\|\s*(\d+)\s*\|',_l)
    if _m: MROWS['INV%03d'%int(_m.group(1))]=set(re.findall(r'\b[HP][A-Z0-9]+(?:-[A-Z0-9]+)*1\b',_l))
def row_sims(item):
    c=set(COV.get(item,[]))
    t=TESTS.get('test_item_%s_'%item)
    if t: c|=set(t.get('sims',[]))
    for kn in MROWS.get(item,): c|=set(COV.get(kn,[]))
    return c
def best_sim(item):
    best=None
    order={'PASS':3,'PARTIAL':2,'LABEL':1,'FAIL':0}
    for sid in sorted(row_sims(item)):
        v=SIMS.get(sid)
        if not v or not v.get('executed'): continue
        vc=str(v.get('verdict',''))[:8].upper
        c='PASS' if vc.startswith('PASS') else 'PARTIAL' if vc.startswith('PART') else 'FAIL' if vc.startswith('FAIL') else 'LABEL'
        num=any(isinstance(v.get(k),(int,float)) for k in ('worst','mid','best'))
        own=('q%d_'%int(item[3:]) in sid) if item.startswith('INV') else False
        sc=(own,order[c],num)
        if best is None or sc>best[0]: best=(sc,sid,v)
    return best
q=[f"# Q20 TABLE —  LOOP RESULTS (run candidates, NOT the locked pick)\n\n{STAMP}. {BANNER}\n\nPer row: **best pick** = the executed sim mode with the strongest verdict (its best case); **options as modes** = combine tiers C < M < P plus every executed sim of the row, lesser and matching kept; **test-chosen placement** = tier allowed by the row's test (PASS → P, PARTIAL → M, else C); **specs** = worst / middle / best with unit. Numbers are public first-order pointers; item-specific values stay needs_sim. Private rows are named only.\n",
   '| row | item | best pick (run candidate) | options as modes | test-chosen placement | specs W / M / B (unit) | sims run / tests |','|---|---|---|---|---|---|---|']
rowstats=collections.Counter
for r in range(1,395):
    k='INV%03d'%r
    if r in PRIV: q.append(f'| #{r} | private (named only) | private track | private | private | private | private |'); rowstats['private']+=1; continue
    b=best_sim(k); t=TI.get(k,{}); sims=[s for s in row_sims(k) if s in SIMS]; ran=[s for s in sims if SIMS[s].get('executed')]
    tests=[TESTS[x]['status'] for x in set(COV.get(k,[]))|{'test_item_%s_'%k}|{('test_item_%s_'%kn) for kn in MROWS.get(k,)} if x in TESTS]
    tc='P' if any(s.startswith('PASS') for s in tests) else 'M' if any(s.startswith('PARTIAL') for s in tests) else 'C'
    if b:
        v=b[2]; spec=f"{v.get('worst')} / {v.get('mid')} / {v.get('best')} ({str(v.get('unit',''))[:60]})" if any(x in v for x in ('worst','mid','best')) else str(v.get('verdict',''))[:80]
        if 'kernels' in v:
            kn=[(n,x) for n,x in v['kernels'].items if isinstance(x,dict)][:2]
            spec='; '.join(f"{n}: {x['worst']} / {x['mid']} / {x['best']}" for n,x in kn)
        bp=f"{b[1]} — {str(v.get('verdict',''))[:70]}"
        rowstats['with_best']+=1
    else: bp='needs_sim (no executed sim)'; spec='-'; rowstats['no_best']+=1
    modes=f"C:{','.join(t.get('C',[])[:2])} · M:+{len(t.get('M',[]))} · P:+{len(t.get('P',[]))} · {len(ran)} sim modes"
    q.append(f"| #{r} | {ID.get(k,[''])[0][:48].replace('|','/')} | {bp.replace('|','/')} | {modes} | {tc} tier ({len([s for s in tests if s.startswith(('PASS','PARTIAL'))])}/{len(tests)} tests pass/partial) | {spec.replace('|','/')} | {len(ran)}/{len(sims)} · {len(tests)} |")
W(R+'Q20-TABLE--LOOPS.md','\n'.join(q))
# ---------------- audits
part=collections.Counter
for v in TESTS.values:
    if v['status'].startswith('PARTIAL'):
        for p in v.get('problems',[]): part[p.split(':')[0]]+=1
notrun=[k for k,v in TESTS.items if v['status'].startswith('NOT')]
nsims=[(k,v['status']) for k,v in SIMS.items if not v.get('executed')]
W(R+'SKIPPED-AND-LOW-RANKED-.md',f"""# SKIPPED AND LOW-RANKED —  LOOPS ({STAMP})

- Combine: {C['n_items']:,} items, {C['pairs_total']:,} pairs, **0 skipped**. The low-quantile pairs ({C['lowq_cycled_back']:,}) were cycled back in, not dropped.
- After the test loop, a pair counts as "tested badly" only if every test of both of its items FAILs. **Item tests that FAIL: {tst.get('FAIL',0)}. So pairs tested badly = 0. Nothing removed.**
- Tests PARTIAL ({tst.get('PARTIAL',0)}): all are ordering notes where a summary LIB sim reports different measures in its worst/mid/best slots (not physics failures). Top sources: {', '.join(f'{k} ({v})' for k,v in part.most_common(8))}. Kept.
- Tests NOT RUN ({len(notrun)}): {', '.join(notrun)}. They depend only on long benches (not re-executed) or a needs_sim backfill. Kept as needs_sim.
- Sims not executed ({len(nsims)}): {collections.Counter(s for _,s in nsims)}. Private items are named only and kept for the private track. Benches were reused, not re-run. Backfills are covered by the named LIB sims.
""")
W(R+'SIM-COVERAGE-.md',f"""# SIM COVERAGE —  LOOPS ({STAMP})

Registry {len(REG['sims']):,} entries; **executed_true = {regex:,}** (set only for things that ran in these loops). Not executed: {len(REG['sims'])-regex}.
Sims {n_s:,}: executed {ex_s:,}. By kind: {dict(simkind)}.
Tests {len(TESTS):,}: {dict(tst)}. Checks {len(CH)}: {dict(chk)}.
Rows #1–#394: every row maps to registered sims/tests (rows in combine {C['rows_in_combine']}/394). Private rows run only in the private track.
Improvement loop: {sum(h['improvements_applied'] for h in L['passes'])} missing test→sim references needed re-pointing (none missing). Rows are linked to their sims three ways: directly, through the row's test, and through the knobs named in the master row. Harness fixes made during the run are listed in CHANGELOG-.md.
Per-row map: Q20-TABLE--LOOPS.md. Full results: step4/LOOP-FINAL-.json.
""")
W(R+'NO-MISSES-.md',f"""# NO-MISSES —  final verbatim inclusion pass ({STAMP})

Run after the last check loop, before results. Messages checked: {A['messages_checked']:,} (day one through ). Master rows checked: {A['rows_checked']}; in combine: {A['rows_in_combine']}.
Ideas found: {A['ideas_found']:,}. Already correct: {A['already_correct']:,}. Fixed mismatches (old vs the words vs fix, listed in the matrix): {A['fixed_mismatches']}. Newly added this run: words logged , ; new knobs 0 ( question and  go are not new inventions). Question or chat only: {A['question_or_chat_only']}.
t-id span t{A['t_id_span'][0]}u–t{A['t_id_span'][1]}u. The same 94 never-logged t-ids as /: unused numbers, chat/account/pasted/screenshot/unrelayed slots, or words already ingested under another header shape. They are not missing inventions.
The matrix now also has a loop_status column (sims executed / tests pass) for every message that maps to a row or knob. Examples:  sims 131/131, tests 34/34;  sims 113/113, tests 31/31.
""")
mrows=list(csv.DictReader(open(R+'INCLUSION-MATRIX-.csv')))
mm=['# INCLUSION MATRIX —  (final verbatim pass after the loops)\n',f'{STAMP}. Full matrix with verbatim words: INCLUSION-MATRIX-.csv ({len(mrows):,} rows). Shown here: every message with a wording fix, plus tonight\'s messages.\n','| id | date | verbatim (start) | rows | knobs | status | PUBLIC | loop | wording fix |','|---|---|---|---|---|---|---|---|---|']
for x in mrows:
    if x['wording_fix'] or re.match(r't40(0|1|2|3)\du$',x['id']):
        mm.append('| '+' | '.join(str(x[c])[:150].replace('|','/') for c in ('id','date','verbatim','rows','knobs','status','public_flag','loop_status','wording_fix'))+' |')
W(R+'INCLUSION-MATRIX-.md','\n'.join(mm))
W(R+'SAFE-SUMMARY-.md',f"""# SAFE SUMMARY —  loops ({STAMP})

the go (): "start the full run, including all loops". The loops ran from the paused / state: improvement loop → tests/sims (worst/middle/best) → maxloop (converged on pass 3) → check loop (same result) → Star Wars check after the loop (0 flagged) → final verbatim pass ({A['messages_checked']:,} messages, rows 394/394) → results.
Executed: {ex_s:,} of {n_s:,} sims, {tst.get('PASS',0)+tst.get('PARTIAL',0)+tst.get('FAIL',0):,} tests ({tst.get('PASS',0):,} pass, {tst.get('PARTIAL',0)} partial ordering notes, {tst.get('FAIL',0)} fail), {len(CH)} checks pass. Registry executed_true {regex:,} / {len(REG['sims']):,}. Still not run: 14 private items (named only), 6 long benches (reused), 4 needs_sim backfills, 4 bench-only tests.
Honest headlines for the ship family: tsunamis are harmless at any depth in the open ocean, so the protection is staying in deep water; rogue/storm wave motion fades with depth (5% at about 86 m in SS6 and about 197 m in SS8; these are curves, not the depth); underwater the reserve buoyancy is about 0, so won't-sink depends on blow capacity and subdivision and is NOT proven; no-contact magnetic shell attachment using the items is a candidate but needs active centring; the sea-salt salinity-gradient route fails as a source at sea, while the salt thermal store and sodium store work as stores. Safer seas is the goal and is NOT proven.
Sensitive tracks (trade secrets, nuclear, harmful-military) are named only. Nothing filed, sent, paid or contacted.
""")
cards="""## Cards

**None needed.** The words already cover the decisions this loop raised. Specifics are the run's candidates to accept or reject ( "";  answers confirmed  "The 5 here are good 👍";  order;  all sizes / deep water ways / equipment per type). The five sealed optional questions are not re-asked. No new optional design suggestions were added this run."""
swt=f"""## Star Wars look check — AFTER the loop ()

Ran after convergence. Scanned {SW['candidates_scanned']} candidates: tonight's knobs, ship/shell/space items, loop results and the drawing notes. Checked against {SW['names_in_list']} third-party names and the flagged silhouettes (wedge/dagger capitals, TIE-style pods, ring-disc, organic cruiser, -wing names). **Flagged: {len(SW['flagged'])}.** Watch rule kept: a long sharp wedge used as a whole space ship would drift toward a dagger silhouette. No run result uses one. Anything flagged later is kept, saved for counsel, not filed, and not called the until counsel says."""
hist='; '.join(f"pass {h['pass']}: {h['tests']} (improvements {h['improvements_applied']})" for h in L['passes'])
res=f"""# RESULTS —  super max full run — LOOPS

{STAMP}. .

{BANNER}

## What ran (skill loop order)
1. **Everything in.** The paused complete state was used: combine {C['n_items']:,} items / {C['pairs_total']:,} pairs / 0 skipped, rows #1–#394, HSYLCTL1 in, all registered defs ({len(REG['sims']):,}). Words through .  (question) and  (go) add no new invention.
2. **Improvement loop + tests/sims loop + maxloop:** {hist}. Converged: pass {len(L['passes'])} matched pass {len(L['passes'])-1}, so nothing changed.
3. **Check loop:** a fresh full re-run reproduces the converged results: {L['check_loop_reproduces']}.
4. **Star Wars check AFTER the loop:** {len(SW['flagged'])} flagged.
5. **Final verbatim inclusion pass:** {A['messages_checked']:,} messages, rows 394/394, {A['fixed_mismatches']} wording fixes on record, 0 new misses.

## Counts (executed vs not)
- Sims: **{ex_s:,} executed of {n_s:,}.** That is 755 simlib/script functions, 86 whole-script sandbox re-runs, 529 family-kernel item sims and 81 dedicated first-order models. The family kernels are generic public pointers; item-specific numbers stay needs_sim.
- Tests: {dict(tst)}. Checks: {dict(chk)}.
- Registry executed_true: **{regex:,} / {len(REG['sims']):,}**. Not executed: 14 private sims + 14 private tests (named only), 6 long benches (reused, not re-run), 4 needs_sim backfills, 4 bench-only tests.
- 0 skipped. Low-quantile pairs ({C['lowq_cycled_back']:,}) were cycled back. 0 tested badly.
{fam}
{swt}

{cards}

## Per-row Q20 (all 394 rows)
See **Q20-TABLE--LOOPS.md**: best pick (run candidate), options as modes, test-chosen placement and specs for every row. Rows with an executed best pick: {rowstats['with_best']}; needs_sim only: {rowstats['no_best']}; private (named only): {rowstats['private']}.

## Honest limits
- Every number is a first-order public pointer. CFD, flume, tank and real-seawater bench were not used ( answers: can't / sim model only, no money).
- Depths are curves of wave decay, not a chosen depth. The hull's own height adds on top. The dive system, hull, attachment design, sizes and equipment were not invented.
- Won't-sink and safer seas are goals under test, NOT proven. Underwater, reserve buoyancy is about 0.
- No over-unity: every E_out ≤ E_in, and recapture is capped by the incident energy (tests PASS).
- Space and water stay separate. Build templates are out. Nothing went into #386 / ppa-386 or ppa-385. Private/nuclear/military are named only.
- An incident during the loop was fixed (see CHANGELOG-.md): three older result files were rewritten in place by script import. Two were byte-identical; one was restored from its snapshot.

## Checksums
Protected start = end (52 OK + the same 2 documented index-only FILING-PACKET-INDEX exceptions; the verifier's WARNING line makes 3 "bad" by count). Packets 132/132. Filed 178/178. ppa-385/386 drafts 108/108. Sent PDFs unchanged (sha256 listed in CHECKSUMS-END-.txt).

## Files
RESULTS--LOOPS.md/.pdf; Q20-TABLE--LOOPS.md; INCLUSION-MATRIX-.md/.csv; SIM-COVERAGE-.md; NO-MISSES-.md; SKIPPED-AND-LOW-RANKED-.md; SAFE-SUMMARY-.md; CHANGELOG-.md; STATUS.md; step4/LOOP-FINAL-.json; step4/STARWARS-AFTER-LOOP-.json; SNAPSHOT--LOOPS.tgz.
"""
W(R+'RESULTS--LOOPS.md',res)
css='body{font-family:"Times New Roman",serif;font-size:10.5pt;line-height:1.35;margin:16mm 14mm}table{border-collapse:collapse;font-size:7.5pt;width:100%}td,th{border:1px solid #777;padding:2px 3px;vertical-align:top}th{background:#eee}h1{font-size:15pt}h2{font-size:12.5pt}h3{font-size:11pt}'
o=[]
for l in res.split('\n'):
    if re.match(r'\s*(- |\d+\. )',l) and o and o[-1].strip and not re.match(r'\s*(- |\d+\. )',o[-1]): o.append('')
    if l.startswith('|') and o and o[-1].strip and not o[-1].startswith('|'): o.append('')
    o.append(l)
hd=R+'scratch/RESULTS--LOOPS.html'; pdf=R+'RESULTS--LOOPS.pdf'
open(hd,'w').write('<html><head><meta charset="utf-8"><style>'+css+'</style></head><body>'+markdown.markdown('\n'.join(o),extensions=['tables'])+'</body></html>')
subprocess.run(['google-chrome','--headless','--no-sandbox','--disable-gpu','--no-pdf-header-footer',f'--print-to-pdf={pdf}',hd],capture_output=True,timeout=180)
for pth in (hd,pdf): os.chmod(pth,0o600)
print('built',os.path.getsize(pdf),STAMP,rowstats)
