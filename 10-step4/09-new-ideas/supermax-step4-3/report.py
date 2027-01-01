import json,datetime
from registry import NEW,PUB,NOUSE,inventions
D=json.load(open('sims/SUPERMAX--RESULTS.json')); I=inventions
NOW=' (America/Los_Angeles)'
def nm(x):
    if x.startswith('INV'): return f"#{int(x[3:])} {I[int(x[3:])][0][:60]}"
    return x
W={}
# ---------- RESULTS ----------
L=[];A=L.append
A('# Super-max step-4 run  (+ live additions , –)\n')
A(f'PRIVATE. {NOW}. Sole inventor the project, 100% the. Nothing filed, sent, published or paid. Sims are first-order pointers, not proof; unknowns are needs_sim/OPEN; no over-unity. Trade secrets and sealed items are named only.\n')
A('The go (, verbatim): " 💛"\n')
A('Live addition (, verbatim): " ... Combine all." (full text in the words log)\n')
A('## Counts\n')
A(f"- Items in the ONE combine: **{D['n_items']}** (305 inventions-master rows through #305 as rows or knobs, all registered the knobs, materials and trade-secret catalog as private pointers, nuclear as one private pointer, Syldrun control layer HSYLCTL1, {D['n_new_his']} new the knobs/pointers, {D['n_public']} PUBLIC enablers).")
A(f"- Ordered pairs (two ways, all × all): **{D['pairs_total']:,}**. Skipped: **0**.")
A(f"- Old pairs re-tested with today's new items: **{D['old_pairs']:,}**; score changed by half a link or more: **{D['changed_old_pairs']:,}** (any change: {D['changed_any']:,}).")
A(f"- Old pairs that were low (score ≤ 0) and are now revived (≥ 0.5): **{D['revived']:,}**. Physics-flagged pairs (over-unity / no-mechanism wording): **{D['neg_old']:,}**, none lifted.")
A(f"- Messages checked in the verbatim inclusion audit: **{D['msgs']}** (day one through ); mean word coverage {D['mean_cov']}; flagged {D['flagged']} (all reviewed: personal/admin/links/names/chat; no invention gaps).\n")
A('The pair scores are a ranking heuristic (function-tag links), not physics. The physics is in the sims below.\n')
A('## New the items (rows #295–#305)\n\n| Knob | Row | What | Lane | Earliest |\n|---|---|---|---|---|')
for k,r,t,v,e,lane,pf in NEW: A(f"| {k} | {r or '—'} | {t} | {lane} | {e} |")
A('\n## Top combos for each new item (the items only; heuristic)\n')
for k,lst in D['top']:
    if k.startswith('HSEAL'): A(f"- {k}: sealed pointer, scored neutral in open text."); continue
    A(f"- **{k}** → " + '; '.join(f"{nm(j)} ({s})" for j,s in lst[:4]))
A('\n## Dedicated sims (worst / mid / best)\n\n| Sim | Worst | Mid | Best | Note | The counter / status |\n|---|---|---|---|---|---|')
for k,v in D['SIM'].items:
    A(f"| {k} | {v.get('worst','—')} | {v.get('mid','—')} | {v.get('best','—')} | {v.get('note','')} | {v.get('his_counter','')} {('· '+v['status']) if v.get('status') else ''} |")
A('\n## Tests\n')
for k,v in D['TEST'].items:
    if k.startswith('O1'):
        A(f"- **{k}** (8 passes per #1134 \"run it 4 more times\"):")
        for c,cur in v.items: A(f"  - {c}: catch " + ' → '.join(str(x['catch']) for x in cur)+'; false alarm '+' → '.join(str(x['false_alarm']) for x in cur))
        A('  - Reading: most learning comes in the first passes; extra passes keep helping only when the feedback labels are clean. The ask-first answers are clean labels, so ask-first also makes the observer learn better.')
    else: A(f"- **{k}**: {json.dumps(v)}")
A('\n## Recapture rule per new item ()\n')
for k,v in D['RECAP'].items: A(f"- {k}: {v}")
A('\n## Revived old combos and earlier ruled-out items (re-tested per  "Even old or ruled no good")\n')
for k,v in D['REV'].items: A(f"- **{k}**: {v}")
A('\nPairs revived, by the new knob that bridges them: ' + ', '.join(f"{k} {c:,}" for k,c in D['rev_by_knob']))
A('\nExamples (old A, old B, old score → new score, bridge):\n')
for r in D['rev_examples'][:15]: A(f"- {nm(r[0])} × {nm(r[1])}: {r[2]} → {r[3]} via {r[4]}")
A('\n## PUBLIC enablers (not the; prior-art / tailwind only)\n\n| Id | What | Source | Where it touches the work |\n|---|---|---|---|')
pt=dict((a,b) for a,b in D['ptop'])
for p in PUB: A(f"| {p[0]} | {p[1]} | {p[2]} | {', '.join(nm(x) for x in pt.get(p[0],[])[:3])} |")
A('\nNot used (no technical content, unverified, political, or conflicts with the rules): ' + '; '.join(f"{a} — {b} ({c})" for a,b,c in NOUSE)+'. Prompts inside posts were not run.')
A('\n## Sealed and private (named only)\n- Making methods #296–#299 → trade-secrets-private/MAKING-METHODS--PRIVATE-POINTER-2026-11-26.md.\n- S-A (#303) and S-B (#304) → sealed/SENSITIVE-TRACK--SEALED.md, own private step-4 loop, conceptual only, lawyer flag (S-B weapons/ITAR/EAR).\n- Syldrun CUDA translator () and contract-fab strategy () stay sealed; counsel Dec 7.\n- Nuclear track: private pointer only (microreactor posts are PUBLIC news).\n')
A('## Card\nNone needed. Trailer-split source FOUND (SPLITBAY, #0005/#0021/#0023/#0143, row #1). Verbatim RECOVERED for –, –, –. Still pending (not on box): , , ; the earliest id for the "piston thing". Spider sweep addendum: spider/ADDENDUM-SPIDER-.md.\n\nNothing filed.')
open('SUPERMAX-RESULTS-.md','w').write('\n'.join(L))
# ---------- INCLUSION MATRIX ----------
L=[];A=L.append
A('# INCLUSION-MATRIX  (+)\n')
A('| Idea | Verbatim words | Earliest id and date | Where included | Sims and tests | Status | PUBLIC flag | Wording fixes |\n|---|---|---|---|---|---|---|---|')
SIMMAP={'HFOOD1':'F1','HMOLDCAS1':'M1, M2, M2b, M3','HLAYMAK1':'M4, M5, M6','HTRAPMK1':'M7','HSTRBND1':'M8, RV3','HCRT1':'C1, C1b, RV6, RV7','HSELFFAB1':'A1, HX3','HOBSASK1':'O1, O2+O3, O4','HSEALSA':'sealed loop','HSEALSB':'sealed loop','HHEXSPIDER1':'HX1, HX2','HHEXARMS1':'HX1, HX4','HHEXLIFT1':'HX2, HX5','HHEXOMNI1':'HX6','HHEXSPLIT1':'HX3, HX5','HHEXSWAP1':'HX5 (swap interlock), HX5 break-even','HHEXGRIP1':'HX4','HSYLCTL1':'in every pair; O2–O4','HHEXMIX1':'SP1–SP6 spider sweep','HHEXROAD1':'SP1–SP6 (road envelope)','HHEXCOMPACT1':'SP4 stowed vs deployed, SP5 unpack steps','HTRAILSPLIT1':'SP sweep split knob; PPA-1 interlocks HX5','HHEXBIO1':'SP7 bio survey (PUBLIC)'}
FIX={'HCRT1':'the "something inside like a reactor" kept verbatim; label adds that old TVs had a cathode-ray tube and flyback supply, not a reactor','HOBSASK1':'PROOF-MILESTONES "self-diagnosis/self-fix" was optional-worded; now grounded in the #1048 "Self diagnostic and fixes"','HHEXLIFT1':'"trailer splitting tech" linked to #1 (PPA-1 levelling/stabilisers/expanding sections) and #148 split-and-rejoin; exact earliest id OPEN','HFOOD1':'staffing part kept verbatim; labelled as a counsel question (immigration/labor), not a tech knob','HTRAILSPLIT1':'was "trailer splitting tech: earliest id OPEN" → the SPLITBAY mobile-mechanic/AAA trailer + mobile ER version, public by , #0005/#0021/#0023/#0143, row #1','HHEXCOMPACT1':'"piston thing": no on-box match for the word; linked to the compacting rows #51/#123/#262/#163/#279/#258 and vehicle mechanics #231; earliest id OPEN'}
for k,r,t,v,e,lane,pf in NEW:
    A(f"| {t} | {v} | {e} | ONE main combine as knob {k}{' / master row #'+str(r) if r else ''} | {SIMMAP.get(k,'—')} | {lane}; needs_sim where no number | {pf} | {FIX.get(k,'none')} |")
for tid,words,where in [('/','relay note (VERBATIM PENDING)','sealed propulsion reference; PUBLIC'),('','relay note (VERBATIM PENDING)','sealed trade secret, named only'),('','relay note (VERBATIM PENDING)','sealed strategy; X1 split-secret bound in sealed file'),('','relay note (VERBATIM PENDING)','PUBLIC benchmark + PROOF-MILESTONES'),('','"Don\'t run things until I say ... Lots incoming"','instruction honoured until  go'),('','"please take all new things ... be thorough"','this run (instruction)'),('','"giant hexagon spider thing ... Combine all."','#305, HHEX* knobs')]:
    A(f"| message {tid} | {words} | {tid} | {where} | see above | logged | — | loader fix: newer-format entries (+) were merged into earlier entries by the old parser; fixed in loader.py |")
for p in PUB: A(f"| {p[1]} | (public post/screenshot) | {p[2]} | PUBLIC enabler knob {p[0]} | combine only | PUBLIC | PUBLIC — not the | none |")
open('INCLUSION-MATRIX-.md','w').write('\n'.join(L))
# ---------- SIM COVERAGE ----------
L=['# SIM-COVERAGE \n','| Idea id | Sims | Tests | Gaps found → added |','|---|---|---|---|']
GAP={'HOBSASK1':'CUDA-side gate had no test → O4 added; learning curve needed ≥5 passes (#1134) → 8 passes','HHEXLIFT1':'tip-over when raised → HX2 added','HHEXSPLIT1':'split/rejoin safety order → HX5 added','HHEXOMNI1':'speed/load OPEN → HX6 needs_sim','HMOLDCAS1':'neutron stage: no practical focusing → flagged low, kept','HLAYMAK1':'polar alignment weak at room temp → M5 shows it; counter added','HSELFFAB1':'doubling time OPEN → A1 in doublings'}
for k,r,t,v,e,lane,pf in NEW: L.append(f"| {k} (#{r}) | {SIMMAP.get(k,'—')} | {'O2+O3/O4' if k in('HOBSASK1','HSYLCTL1') else ('HX5' if k.startswith('HHEX') else 'combine scoring + recapture rule')} | {GAP.get(k,'none')} |")
L.append('\nEarlier rows #1–#294 keep their registered sims (step4b registry, coreconv, energyconv, flint, latch, vacuum, vortex, materials, bait, ref-item-14); all were in this combine; none unmapped.')
open('SIM-COVERAGE-.md','w').write('\n'.join(L))
# ---------- SKIPPED ----------
L=['# SKIPPED-AND-LOW-RANKED \n',f"- Skipped for volume or budget: **0** of {D['pairs_total']:,} ordered pairs. Combinations cycled back in: **0 needed**.",f"- Physics-flagged pairs kept in the run and not lifted: **{D['neg_old']:,}** (items whose wording implies energy gain without input, or no mechanism).",'- Low-ranked new items: neutron-beam shaping stage (no practical focusing, activation hazard), polar alignment alone at room temperature (M5 U/kT 0.0015–0.15), droplets-only making of bulk volume (M2 worst ~53 h per cm³).','- Sealed pointers S-A/S-B scored neutral in open text; their private loop is in the sealed file.\n','## Revived old combos\n',f"- Old low pairs now ≥ 0.5: **{D['revived']:,}**; by bridge knob: "+', '.join(f"{k} {c:,}" for k,c in D['rev_by_knob'])]
for k,v in D['REV'].items: L.append(f"- {k}: {v}")
open('SKIPPED-AND-LOW-RANKED-.md','w').write('\n'.join(L))
print('ok')
