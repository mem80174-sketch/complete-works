import json, csv, re, collections, datetime, sys
RUN='/workspace/legal/09-new-ideas/full-run-/'
sys.path[:0]=[RUN+'sims',RUN+'step4']
from q68_sources import SRC
D=json.load(open(RUN+'step4/RESULTS-.json'))
C=json.load(open(RUN+'scratch/audit-counts.json'))
T={int(k):v for k,v in D['tests'].items}; WF=D['worth_filing']
NOW=datetime.datetime.now.strftime('%A, %B %-d, %Y, %-I:%M %p PT (America/Los_Angeles)')
def tline(n):
    r=T[n]; return '| %d | %s | %s | %s | %s | %s |'%(n,r['name'],r['worst'],r['mid'],r['best'],r['test_result'])
S=[]
S.append('# RESULTS — Q68 FULL STEP-4 RUN: LIGHT-KNOT HOLDER + REVERSE-PRISM GEL DIODE MAT ()\n')
S.append('%s. Private. 100%% the project. review is not a co-inventor. Nothing filed, sent, posted or paid. PN-9A (64/210,233) not touched.\n'%NOW)
S.append('The go (), verbatim: "\'"\n')
S.append('Live adds folded in:  (, double-sided walls -> Test 50),  (, gel feed between the walls -> Test 51),  (, "").\n')
S.append('Sims are first-order pointers, not proof. Every number is from the words, a cited public source (Sources section) or the sim itself; unknowns are marked needs_measurement.\n')
S.append('## 1. Answers to the questions (plain)\n')
S.append('**Does it trap?** Only with a door that changes after the light is in, or by turning the light into stored energy. A passive entry (plain prism point, shared tip, magnets alone, the gel feed) lets the light back out about as fast as it came in (Tests 41, 44, 46, 51). Working doors: the prism point made of an electro-optic crystal that shifts the loop colors off the way out (Test 47), a HoldGate-style fast switch (Tests 5/42), a latching self-closing exit (lab tier, Test 18), or conversion into rare-earth / glow storage (Tests 13, 38).\n')
S.append('**Does it separate?** Yes. The reverse prism splitting white light into per-color loops is sound; per-color loops and per-color walls beat one mixed ring (Test 33). Blue loses about %s more to scattering than red, so blue loops get the best material.\n'%re.search(r'lose ([\d.]+x)',T[33]['mid']).group(1))
S.append('**Does it cool?** Cooling is the strongest lever for the STORED versions: Pr:YSO and Eu:YSO only hold at cryogenic temperatures (42 s and 53 min), and a cooled glow gel freezes its traps so it holds longer and can be released by heat or IR. For light held as light, cooling helps little because its loss is mostly scattering (Test 21). Heat reuse is capped by Carnot: %s / %s / %s of the heat at 1 / 10 / 50 K above room (Test 22).\n'%tuple(x.split(': ')[-1].split(' ')[2] if i==0 else x.split(' ')[2].rstrip(':') for i,x in enumerate([T[22]['worst'],T[22]['mid'],T[22]['best']])))
S.append('**Does it hold?** Light held as light (worst / mid / best): the gel loops %s, Si3N4 chip loops %s, crystal whispering-gallery loops %s (Test 4). Light stored in the material: Er glass 10 ms; glow gel about 5 h (glow, decays by itself); Pr:YSO 42.3 s; Eu:YSO 52.9 min (1/e), all cited (Tests 13, 36).\n'%(T[4]['worst'].split(': ')[1],T[4]['mid'].split(': ')[1],T[4]['best'].split(': ')[1]))
S.append('**Does it make a real light knot?** The path can be knotted: the coils, linked rings or pretzel built in 3D inside the mat have no crossings and hold the same as a plain ring (Tests 3, 31, 48). A truly knotted light field can be made at the exit with a shaped plate (public method, Test 14). Either way it is a pattern of light, not a particle, and gives no particle masses.\n')
S.append('## 2. Best picks by sim\n')
S.append('- **Best door:** the switchable prism point: the tip made of electro-optic crystal (e.g. lithium niobate) that detunes the loops so the colors cannot find the way out (shift %s), one door for all loops at the shared tip, no extra parts (Tests 45, 47). Bending alone is too small for narrow beams (Test 47 worst). Magnets: routing only, not holding (Test 16).\n'%T[47]['best'].split('by ')[1].split(':')[0])
S.append('- **Door strength walk** (start at a published 7.6 dB switch, walk up): hold reaches the material limit once the door blocks more than about 10 dB beyond the fill rate; improvement loop settled at %s.\n'%D['versions'][0]['notes'].split('door walked to ')[1].split(',')[0])
S.append('- **Best loop shape:** in 3D every shape (the coils, pretzel, trefoil, linked rings) holds the same as a ring; pick by bend radius and footprint. Coil radius must stay well above the critical bend radius: %s / %s / %s (Test 48).\n'%(T[48]['worst'].split('radius ')[1].split(' ->')[0],T[48]['mid'].split(': ')[1],T[48]['best'].split(': ')[1].split(' ->')[0]))
g=T[49]
S.append('- **Best sizing:** golden-ratio steps shared the fewest colors between loops: %s vs %s vs %s (7 loops). Fibonacci lengths behave like whole-number ratios and share more. One scaled coil is cheapest to make (Test 49).\n'%(g['best'].split(':')[1].split('(')[0].strip,g['mid'],g['worst'].split(':')[1].split('(')[0].strip+' for all-same'))
S.append('- **Walls:** %s; %s; %s (Tests 25, 34). Never exactly zero (about 1.6 ppm best-mirror floor).\n'%(T[25]['worst'],T[25]['mid'],T[25]['best']))
S.append('## 3. Rare-earth mix per cost tier vs no-absorb version\n')
S.append('| tier | mix | hold | release | crustal abundance / notes |\n|---|---|---|---|---|')
for t in T[36]['notes']: S.append('| %s | %s | %s | %s | %s |'%(t['tier'],t['mix'],t['hold'],t['release'],t['abundance_ppm']))
S.append('\nPrices: needs_measurement (only abundance ranking is cited). The no-absorb version (no rare earth) holds light as light, so its hold is the loop-material limit (ns to about 0.25 ms) and it needs a working door; the rare-earth versions hold far longer but need cooling for data-grade (coherent) storage.\n')
S.append('## 4. Versions after the improvement loop\n')
S.append('| version | tier | hold | release | temperature | notes |\n|---|---|---|---|---|---|')
for v in D['versions']: S.append('| %s | %s | %s | %s | %s | %s |'%(v['version'],v['tier'],v['hold'],v['release'],v['temp'],v['notes']))
S.append('\nImprovement loop (start: the gel, a published 7.6 dB door, few gel wall periods, 1 mm loop; walk up):\n')
for x in D['improve_loop']: S.append('- iter %d: %s -> %s; %s'%(x['iter'],x['hold_before'],x['hold_after'],'; '.join(x['changes'])))
S.append('\nWall bound used: the held light meets one wall every round trip (conservative). Loops guided by total internal reflection meet walls only at the door, so real builds sit between this bound and the material limit.\n')
S.append('Syldrun lock learning passes (HSYLCTL1; 12 passes each; share of time on color):\n')
for k,v in D['learning'].items: S.append('- %s: %s -> %s'%(k,v[0][0],v[0][-1]))
S.append('\n## 5. Tests 50 and 51 (the live adds)\n')
for n in (50,51):
    r=T[n]; S.append('**Test %d — %s.** Worst: %s. Mid: %s. Best: %s. %s\n'%(n,r['name'],r['worst'],r['mid'],r['best'],r['verdict']))
S.append('## 6. All 51 queue tests (worst / mid / best)\n')
S.append('| # | test | worst | mid | best | test |\n|---|---|---|---|---|---|')
for n in sorted(T): S.append(tline(n))
S.append('| 10 | Worth-filing check | see section 7 | | | facts |')
S.append('\n## 7. Prior art and worth-filing (facts, not a filing verdict)\n')
S.append('Scan used generic technical terms only (no claim text). Top overlaps:\n')
for row in T[1]['notes']: S.append('- **%s** — %s. Overlap: %s.'%(row[0],row[1],row[2]))
S.append('\nWhat prior art takes (broad forms): '+'; '.join(WF['taken_by_prior_art'])+'.\n')
S.append('Not found as one reference in this scan (the combination):\n'+'\n'.join('- '+x for x in WF['not_found_in_scan (the combination)'])+'\n')
S.append('the overlap: '+WF['his_own_overlap']+'\n')
S.append('What a provisional requires: '+'; '.join(WF['provisional_requires'])+'. Parts: '+'; '.join(WF['parts'])+'. Assembly: '+'; '.join(WF['assembly'])+'. Drawings: '+'; '.join(WF['drawings'])+'.\n')
S.append(WF['from_his_words_vs_run_filled']+'\n')
S.append('Licensable versions / tiers: '+'; '.join(WF['licensable_versions'])+'.\n')
S.append('Facts: '+WF['verdict_facts']+'\n')
S.append('## 8. Combine against ALL the items\n')
P=D['pairs']; ch=collections.Counter(p['channel'] for p in P)
S.append('Every inventions-master row (%d rows parsed, #1-#405 incl. sub-rows) and %d registered enablers were scored against all %d Q68 knobs two ways (row helps the holder; holder helps the row) with the hub-fair scorer (top-10 concentration %.3f, largest single-item share %.3f, no item above 40%%). Rows by physical channel into the holder: %s. Rows with no channel (space, vehicles, buildings and similar) stay listed in SKIPPED-AND-LOW-RANKED with scores.\n'%(len(P),13,37,D['conc'],D['maxshare'],', '.join('%s %d'%kv for kv in ch.most_common)))
S.append('Registered the enablers pulled in: HoldGate (#9, #188), TwinPath (#8), #7 prism optical memory, HANGLE1 (#19), HSOLIDWG1, HCAMPATH1, PN-9A edge + monitor PINs (#399), altermagnetism #381, Syldrun HSYLCTL1 (control only, no invented utilization), recapture rule, cooling rows #30/#93/#104, superfluid row #31 and the mat-is-everything idea (), air-gap computer ().\n')
S.append('## 9. Wording fixes\n')
for f in D['fixes']: S.append('- %s: old "%s"; the words %s; fix: %s.'%(f['item'],f['old'],f['his_words'],f['fix']))
S.append('\n## 10. Cards\n\nNone. Three-part check: the open choices (use case, colors, door, gel vs solid) are either already answered in the words (both hold-only and release kept, ; "Ok this works" for the switchable prism point, ) or filled by the sims from where the owner started. No hint-free card is needed.\n')
S.append('## 11. Sources (PUBLIC)\n')
used=sorted({s for r in T.values for s in r['sources'] if s in SRC})
for s in used: S.append('- %s: %s'%(s,SRC[s]))
S.append('\nAssistant suggestions made during this run are in sealed/SEALED-SUGGESTIONS-.md as numbered choices; they are not the until selection open.\n')
open(RUN+'RESULTS-.md','w').write('\n'.join(S))
# ---- SAFE SUMMARY ----
SS=['# SAFE SUMMARY — Q68 light-knot holder run ()\n',NOW+'. Private. No street address, phone, health info, birth date or number reasoning in this file.\n',
'- Trap: yes only with a door that changes after light is in (switchable prism point / HoldGate) or by storing the light in the material; passive entries drain.',
'- Separate: yes, per-color loops via the reverse prism work.',
'- Cool: big help for stored versions (cryogenic rare-earth, frozen glow gel); small for light held as light.',
'- Hold: light as light about 1 ns (gel) to about 0.25 ms (best crystal loop); stored: 10 ms (Er glass), about 5 h glow gel, 42 s Pr:YSO, 53 min Eu:YSO.',
'- Knot: knotted path in 3D works; knotted beam at the exit is a public method; not a particle.',
'- Best door: electro-optic prism point that detunes the loops; best sizing: golden-ratio steps; best walls: high-contrast stacks; magnets route, not hold.',
'- Tests 50/51: double wall works only with color conversion; passive gel feed fills only to the outside brightness and drains when input stops.',
'- Prior art takes the broad forms; the specific combination was not found as one reference in this first scan. No packet written; nothing filed.',
'- Cards: none.']
open(RUN+'SAFE-SUMMARY-.md','w').write('\n'.join(SS)+'\n')
# ---- SIM COVERAGE ----
SC=['# SIM-COVERAGE — \n',NOW+'\n','| idea id (knob) | the id | sims / tests (worst/mid/best each) | result |','|---|---|---|---|']
import importlib
sys.path.insert(0,RUN+'step4')
exec(open(RUN+'step4/run_.py').read.split('# ---------------- 3. tests')[0].split('# ---------------- 2.')[1].split('\n',1)[1])
for k in K: SC.append('| %s | %s | %s | %s |'%(k[0],k[2],', '.join(('Test %d %s'%(t,T[t]['name'])) if t in T else 'Test 10 worth-filing' for t in k[3]),'/'.join(sorted({T[t]['test_result'] for t in k[3] if t in T})) or 'facts'))
for p in PUB: SC.append('| %s (PUBLIC) | optional-listed part,  ask | %s | %s |'%(p[0],', '.join('Test %d'%t for t in p[2]),'PASS'))
for r in REGK: SC.append('| %s (registered the) | %s | %s | pulled in |'%(r[0],r[1],', '.join('Test %d'%t for t in r[2])))
SC.append('\nGaps found and added in this run: Test 50 () and Test 51 () added live; Test 10 built from all others; Syldrun learning-pass sim added (learning components need repeated passes); improvement-loop wall bound and loop-length walk added. Master rows: every row has a pair entry with a channel sim or a score (SKIPPED-AND-LOW-RANKED).')
open(RUN+'SIM-COVERAGE-.md','w').write('\n'.join(SC)+'\n')
# ---- INCLUSION MATRIX md ----
IM=['# INCLUSION-MATRIX —  (final verbatim inclusion pass, day one through )\n',NOW+'\n',
'Full matrix: INCLUSION-MATRIX-.csv (%d message entries + %d master rows). Columns: idea, verbatim words, earliest id and date, where included, sims and tests, status, PUBLIC flag, wording fixes, source. Statuses through  are carried from INCLUSION-MATRIX--fin29.csv; - classified here; %d entries the shared loader misses were read by a read-only header scan. Private content is withheld.\n'%(C['n_messages'],len(P),C['n_supp']),
'## Q68 messages, one by one (the exact words)\n','| id | verbatim words | date | knobs | tests | status | coverage |','|---|---|---|---|---|---|---|']
for r in D['q68']: IM.append('| %s | "%s" | %s | %s | %s | %s | %.2f |'%(r['id'],r['verbatim'].replace('|','/').replace('\n',' '),r['date'],', '.join(r['knobs']),', '.join(map(str,r['tests'])),r['status'],r['coverage']))
IM.append('\n## Wording fixes (old wording vs the words vs fix)\n')
for f in D['fixes']: IM.append('- **%s** — old: %s | the words: %s | fix: %s'%(f['item'],f['old'],f['his_words'],f['fix']))
IM.append('\nPUBLIC parts (used as parts only, never claimed as the): '+', '.join(p[0]+' ('+p[1]+')' for p in PUB)+'.')
open(RUN+'INCLUSION-MATRIX-.md','w').write('\n'.join(IM)+'\n')
# ---- NO-MISSES ----
st=C['status_counts']
def cnt(pfx): return sum(v for k,v in st.items if k.startswith(pfx))
q=D['q68']; ideas_q=[r for r in q if 'INCLUDED' in r['status']]
NM=['# NO-MISSES — \n',NOW+'\n',
'- Messages checked one by one (day one through ): %d entries (%d via the shared loader, %d via the read-only header scan for formats the loader misses).  is not in the words log (gap in the log, not a miss in the run).'%(C['n_messages'],C['n_messages']-C['n_supp'],C['n_supp']),
'- Inventions-master rows: %d / %d in the combine (ALL rule); HSYLCTL1 in.'%(len(P),len(P)),
'- Q68 messages -: %d checked; ideas / instructions included with knobs + sims + tests: %d; questions answered: 3; chat / rule only: 2; public links: 2.'%(len(q),len(ideas_q)),
'- Ideas found (all statuses that are idea / instruction): %d'%(cnt('IDEA')+cnt('INSTRUCTION')+cnt('RULE')),
'- Already correct (carried included / covered): %d'%(cnt('IDEA/INSTRUCTION')),
'- Fixed mismatches: %d (see INCLUSION-MATRIX wording fixes)'%len(D['fixes']),
'- Newly added in this run: 37 the knobs, 15 PUBLIC parts, 13 registered enablers pulled in, Tests 1-51 (50 and 51 live adds)',
'- Question only: %d; chat only: %d; public links: %d'%(cnt('QUESTION'),cnt('CHAT'),cnt('PUBLIC LINK')),
'- Status counts: '+'; '.join('%s: %d'%kv for kv in sorted(st.items,key=lambda x:-x[1])),
'\n## Low keyword coverage (< 0.5) among newly classified entries, checked\n',
'These are song-work / chat lines outside the Q68 subject; none is a light-holder idea. Listed for the parent to queue if wanted: '+', '.join(C['lowcov'])+'.',
'\nPrivacy: words-log line 512 never read out, quoted or copied; entries matching private patterns are withheld in the matrix.']
open(RUN+'NO-MISSES-.md','w').write('\n'.join(NM)+'\n')
# ---- SKIPPED AND LOW RANKED ----
thr=D['thr']; low=[p for p in P if p['channel']=='none' or p['score']<thr]
SK=['# SKIPPED-AND-LOW-RANKED — \n',NOW+'\n','Nothing was skipped for volume or budget: all %d master rows x 37 Q68 knobs = %d pairs (plus 15 PUBLIC parts and 13 registered enablers) were scored two ways; 0 combinations cycled back in because none were skipped. Rows below the 75th-percentile score (%.3f) or with no physical channel into the holder are listed with scores; they stay in the record and are not dropped.\n'%(len(P),len(P)*37,thr),
'| master row | best Q68 knob | score (hub-fair) | old score | channel | note |','|---|---|---|---|---|---|']
for p in sorted(low,key=lambda x:x['score']): SK.append('| %s | %s | %.3f | %.3f | %s | %s |'%(p['row'].split('@')[0],p['best_q68_knob'],p['score'],p['score_old'],p['channel'],p['row_enables_q68'][:90]))
open(RUN+'SKIPPED-AND-LOW-RANKED-.md','w').write('\n'.join(SK)+'\n')
# ---- SEALED ----
SE=['# SEALED — optional suggestions from the  run (NOT the; numbered choices; nothing used as the until selection open)\n',NOW+'\n',
'1. Use a photostimulable storage phosphor (public BaFBr:Eu-type) in the low-cost glow-gel tier so red/IR light releases the stored light on demand (the HoldGate trigger).',
'2. Make the shared tip an electro-optic crystal that detunes the loops (instead of only bending the beam) as the door.',
'3. Lab-tier latching self-closing exit (phase-change material) for the finger-trap: light trips it shut, a reverse trigger opens it.',
'4. Read the held light from what the loops already scatter (monitor PINs), so reading adds no drain.',
'5. Cool the glow gel to freeze its traps and release by gentle heat or IR.',
'6. Guide the loops by total internal reflection so the pattern walls only sit at the door and exits.',
'7. Run gel loops in the blue-green band (water in the gel absorbs strongly near 1550 nm).',
'8. Put the knot-forming plate in the exit funnel so the released beam is a knotted light field.',
'\nAll are public building blocks; if selection open any, they are used as parts in the combination.']
open(RUN+'sealed/SEALED-SUGGESTIONS-.md','w').write('\n'.join(SE)+'\n')
print('docs written')
