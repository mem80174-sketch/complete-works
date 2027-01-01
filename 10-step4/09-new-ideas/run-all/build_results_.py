import sys,json
sys.path.insert(0,'/workspace/legal/09-new-ideas/run-all-'); 
exec(open('/workspace/legal/09-new-ideas/run-all-/build_.py').read.split('# ---------- INCLUSION-MATRIX')[0])
L=['# RESULTS —  RUN-ALL (super combine step 4)','',
'**Date:** Fri Nov 27, 2026, ~7:58- (America/Los_Angeles). **Status:** content/sim run only. Nothing filed, sent, paid or published. Claims stay last. Mode 600.',
'**Order run:** log  (+  steering) with backups -> start checksums + backup tarball -> add new knobs -> one main combine (all x all, both ways) -> dedicated sims + tests -> improvement sweep + errata -> audits -> results.',
'**Source:**  "%s";  parent relay SUMMARY (Roman hypocaust wall/water heating & cooling, managed natural flow, "more possibly").'%q('').split(' / ')[1],'',
'## Counts','',
'- Combine: **%d items**, **%d ordered pairs scored, 0 skipped**, asymmetric pairs %d (two-way kept separate). New/run knobs in combine: **%d (0 missing)**. top10 concentration **%.3f** (no hub >40%%). Low-ranked pairs cycled back: %d.'%(res['n_items'],res['scored'],res['asym_pairs'],res['new_knobs'],res['top10_concentration'],res['lowq_cycled_back']),
'- Sims: registry **475 -> 497** (22 new), all ran, **0 errors**; unit tests **114 pass** (12 new). **needs_sim = 0.**',
'- Inclusion: **2,596 messages** + **327/327 master rows**; HSYLCTL1 standing knob in; trade secrets / nuclear / SEAL-VOLC as private pointers, named only.',
'- Note: the global tag scorer is a coarse pointer (keyword tags); the hand-scored seed x seed cross and the seed-vs-existing pull-ins below are the meaningful combine.','',
'## Per seed: honest worst / mid / best and prior-art verdict','',
'| # | seed | sim | worst / mid / best | prior-art verdict | named ids (claim-by-claim notes) | honest note |','|---|---|---|---|---|---|---|']
for s in SEEDS:
    fs=[f for f in __import__('re').findall(r'[a-z0-9_]+_t3\d{3}u',s[4])]
    r=sims[fs[0]]
    L.append('| %s | %s (%s) | `%s` | %s / %s / %s %s | **%s** | %s | %s |'%(s[0],s[2],s[1],fs[0],r['worst'],r['mid'],r['best'],r['unit'],s[5],s[6],s[7]))
L+=['','## Survivor buckets','',
'- **Claim-open candidates (NARROW; professional search required):** B1 steam-riser-preserving method core (filing pick); N2 spin edge-reinforcement of thinned parts (combo with the making methods); S3 leg/foot/sucker contact-taste on spider units for sorting.',
'- **Combination-only:** N1 software targeting (the HSYLCTL1 on the trade-secret methods); N3 hypocaust (inside C2+C3 with fibre-ice + gel-pad PCM); S4 reverse-noise + spin contactless shaping; S6 vent geothermal; S7 co-extruded cord; S8 digging; S6+S7+S8 self-powering subsea spider; Syldrun Side 1/Side 2; C1, C2+C3, C6 (unchanged from ).',
'- **Likely taken (as broad ideas):** ML closed-loop thinning; centrifugal graded rims / spin thinning / VFD; hypocaust walls incl. PCM; IR-to-visible / colour night vision (passive form impossible); synthetic/organoid brains; electronic tongues; acoustic levitation/force; foldables/UTG; vent TEG robot charging; magma wells; printed traces.','',
'## Strongest new crosses (seed x seed, both ways, score >=4)','',
'- HYPO<->C2C3 (5): hypocaust wall loop discharging the fibre-ice store - adds a no-fan path to the pick.',
'- GEO<->DIG (5), CORD<->DIG (5), GEO<->CORD (4): one self-powering burrowing spider.',
'- SW<->VORT (4), VORT<->REVN (4), SW<->SCREEN (4): software-targeted spin + acoustic shaping feeding thinner glass/dies.',
'- HYPO<->B1 (4), B1<->C2C3 (4): passive wall loop as a B1 riser-preserving add-on.',
'- NV<->SCREEN (4). Low pairs (<=1, %d) listed in SKIPPED-AND-LOW-RANKED, kept selectable.'%len(X['low']),'',
'## Physics guard rails honored','',
'- Software targeting tightens spread only; floor unchanged (test asserts). Spin moves particles and films, not electrons (force ~1e-6 of a 1 V/m field at 10k rpm) and not atoms at lab rpm (ratio 1.01 at 1k rpm). Hypocaust moves only heat already in the store (no over-unity). Night vision cannot be passive (6-8 orders of photons). Sound force is Pa-level. Printed plastic cords fail. Supervolcano relief is not claimed (sealed pointer).','',
'## Improvement sweep + errata','',
'- Loader fixed to read relay-summary headers ( had merged into ). Backup: `STEP4-SIM-LIBRARY/step4_loader.py.bak-*-pre--relaysummary`.',
'- ERRATA appended (with backups) to B1-ENERGY, C-SERIES-RUN, WORLD-SCOUR, INVENT-SEEDS memos: the four filing picks are locked; PICK keys added.',
'- Built the B1 sim and the 7 queued  shield sims that were flagged "next combine run" (T1-C reuses existing; Lean extension + real-phone/red-team remain open, not sims).',
'- Words-log gaps reported, not invented (see NO-MISSES).','',
'## optional design choices','','9 new numbered choices in `sealed/SEALED-OPTIONAL-CHOICES-.md` (SC--1..9). Not the until selection open. No card issued (no real decision is blocking).','',
'## Files','','INCLUSION-MATRIX-.md, SIM-COVERAGE-.md, NO-MISSES-AUDIT-.md, SKIPPED-AND-LOW-RANKED-.md, SAFE-SUMMARY-.md, SEED-REGISTER-.md, step4/ (combine script, newk, JSON outputs), sealed/, snapshot tarball, scratch/ checksum verifies.','',
'Free screen only - not a paid FTO. Money ranges are rough judgment, not sims.']
open(D+'RESULTS-.md','w').write('\n'.join(L)+'\n')
S2=['# SAFE SUMMARY —  run-all (plain, no secrets)','','Fri Nov 27, 2026 PT. Content run only; nothing filed, sent or paid.','',
'- Ran a full combine of everything (1,957 items, 3.8M pairs, none skipped) with 22 new sims and 12 new tests; needs_sim ended at 0; checksums clean start and end.',
'- New seeds tested: software-targeted thinning (small real gain, can\'t beat the physical floor), vortex spinning with edges as targets (works for particles and films, not electrons/atoms), hypocaust walls (passive, modest top-up), plus night vision, synthetic brain, tongue, reverse noise, screens, ocean geothermal, printed cord, digging, B1, and both Syldrun sides.',
'- Narrow claim-open candidates to search: B1 core, spin edge-reinforcement of thinned parts, leg-mounted contact taste for sorting. Most others are combination-only or already taken.',
'- Some older messages (-, , , , , ; - individually;  exact text) are missing verbatim from the words log.']
open(D+'SAFE-SUMMARY-.md','w').write('\n'.join(S2)+'\n')
print('ok')
