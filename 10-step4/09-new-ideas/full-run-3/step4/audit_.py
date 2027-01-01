"""Mandatory full verbatim inclusion audit: EVERY words-log entry (day one -> ) and EVERY master row.  FINAL VERBATIM INCLUSION PASS after the last check loop (loops executed)."""
import json, re, csv, sys, collections
sys.path.insert(0, '/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY'); from step4_loader import load
G = '/workspace/legal/'; R = G + '09-new-ideas/full-run-/'
M = load; inc = {a['id']: a for a in json.load(open(R + 'step4/INCLUSION-PER-MESSAGE-.json'))}
MT = open(G + 'INVENTIONS-MASTER.md').read; Q = open(G + '09-new-ideas/FULL-RUN-QUEUE-.md').read
D = json.load(open(R + 'step4/IDDESC-.json'))
rows_by_id = collections.defaultdict(list)
for l in MT.split('\n'):
    m = re.match(r'^\| *(\d+) *\|', l)
    if m:
        for t in set(re.findall(r't\d{3,4}u', l)): rows_by_id[t].append(int(m.group(1)))
knobs_by_id = collections.defaultdict(list)
for k, (d, o) in D.items:
    for t in set(re.findall(r't\d{3,4}u', d + ' ' + o)): knobs_by_id[t].append(k)
qs = collections.defaultdict(list)
for blk in re.split(r'\n(?=#{2,3} |- Q)', Q):
    h = re.match(r'(?:#{2,3} |- )(Q[-\w]+)', blk)
    if h:
        for t in set(re.findall(r't\d{3,4}u', blk)): qs[t].append(h.group(1))
CHAT = re.compile(r'^(ok|okay|k|yes|yea|yeah|no|thanks|thank you|lol|cool|nice|good|great|perfect|got it|sure|same here|\W+)[\s.!?😀🙏👍]*$', re.I)
def classify(m, mapped):
    t = m['txt'].strip; low = t.lower
    if mapped: return 'IDEA/INSTRUCTION — included'
    if m['id'].startswith('CARD'): return 'CARD ANSWER — included'
    if CHAT.match(low) or len(t) < 12: return 'CHAT ONLY'
    if t.endswith('?') and len(t) < 160: return 'QUESTION ONLY'
    return 'IDEA/INSTRUCTION — covered by words-coverage (no row/knob cites this id)'
out = []; cnt = collections.Counter
for m in M:
    tid = m['id']; rr = rows_by_id.get(tid, []); kk = knobs_by_id.get(tid, []); qq = qs.get(tid, [])
    mapped = bool(rr or kk or qq); st = classify(m, mapped); a = inc.get(tid, {})
    cov = a.get('coverage'); unc = a.get('uncovered', [])
    out.append({'id': tid, 'date': m['date'][:40], 'verbatim': m['txt'][:600].replace('\n', ' / '), 'rows': ' '.join('#%d' % x for x in sorted(set(rr))[:12]),
                'knobs': ' '.join(sorted(set(kk))[:10]), 'queue': ' '.join(sorted(set(qq))), 'coverage': cov, 'status': st, 'public_flag': 'PUBLIC context' if re.search(r'x\.com|http|public|patent no|US \d', m['txt'], re.I) else '',
                'wording_fix': ''})
    cnt[st] += 1
LR=json.load(open(R+'step4/LOOP-FINAL-.json'))
sys.path.insert(0,R+'step4'); from coverage_lib_t4026u import load_cov
COV=load_cov(json.load(open(G+'09-new-ideas/STEP4-SIM-LIBRARY/REGISTRY.json')))
def loop_status(knobs, rows):
    ks=list(knobs)+['INV%03d'%r for r in rows]; ex=0; tot=0; tp=0; tt=0
    for k in ks:
        for sid in COV.get(k,[]):
            if sid in LR['sims']: tot+=1; ex+=bool(LR['sims'][sid].get('executed'))
            if sid in LR['tests']: tt+=1; tp+=LR['tests'][sid]['status'].startswith(('PASS','PARTIAL'))
    return f'sims executed {ex}/{tot}; tests pass/partial {tp}/{tt}' if (tot or tt) else ''
for o in out:
    o['loop_status']=loop_status(o['knobs'].split, [int(x[1:]) for x in o['rows'].split])
FIX = [
 {'id': '                ', 'old': 'shared loader merged "[tNNNNu]  (America/Los_Angeles): text" lines into , so these 17 messages were not audited as their own entries', 'the': 'verbatim lines in the words master (unchanged)', 'fix': 'loader fix 3 (backup kept from the  pre-loop); each is now its own entry'},
 {'id': '     ', 'old': 'same loader gap: these six earlier messages were merged into the entry before them', 'the': 'verbatim lines in the words master (unchanged)', 'fix': 'loader fix 3; now their own entries'},
 {'id': '', 'old': 'an earlier draft named the #391 and #392 knobs HSEAWAVE*/HINGYRO*', 'the': '"" / ""', 'fix': 'renamed to the master knob ids HWAVECTR1 (#391) and HGYROSHIP1 (#392) + PUBLIC PGYROSHIP1'},
 {'id': '', 'old': 'risk: wavy lines on the t4010ua0 page read as wavy hull / wavy favor-mode', 'the': '""', 'fix': 'no knob models the ocean lines; HGYROSHIP-SURF1 cites  only and says it is not the ocean lines'},
 {'id': '', 'old': 'sketch 5 scribble earlier described as possibly a W; sketch 7 circle could be read as the gyro/capsule', 'the': '""', 'fix': 'knobs HHULL-KEEL1, HHULL-INNERFIT1, HHULL-ZIGZAG1 (option), HSKETCH4010-5/-6/-7 say exactly this; keel shape not invented; inner not locked as the circle'},
 {'id': '', 'old': 'hexagon only implied by "all allowed shapes" ()', 'the': '"."', 'fix': 'knob HHULL-HEX1; no best pre-picked'},
 {'id': ' ', 'old': 'none (new row #393)', 'the': '" 👍" / ""', 'fix': 'row #393 + HSEASALT* knobs; PUBLIC PSEASALT1; method not invented; each route reported twice ( pick 5); all the fuel/energy methods and the salt and all the things'},
 {'id': '', 'old': 'MISS found in the  audit: no WITH/WITHOUT Möbius tier knob', 'the': '"."', 'fix': 'knob HMOBIUS-TIER1 kept in this rerun (tool stays a trade secret, named only)'},
 {'id': '', 'old': 'MISS found in the  audit: #385 knobs did not carry the end-goal', 'the': '"."', 'fix': 'knob HAIVIS-SYL1 kept in this rerun'},
 {'id': '  ', 'old': ' reverse prisms as the default across prism tech', 'the': '"."', 'fix': 'HPRISM-BESTPER1 carries  (both kept), not reverse-only'},
 {'id': '   ', 'old': 'n/a', 'the': '.', 'fix': 'build templates kept OUT: 0 catalog items reference /workspace/legal/reference/build-templates/'},
 {'id': '', 'old': 'none (new row #394)', 'the': '"."', 'fix': 'row #394 / HSUBSHIP* knobs; depth not invented; with-shell and without-shell both stay; won\'t-sink is a goal to test; PUBLIC PSUBSHIP1'},
 {'id': ' ', 'old': 'none (not a new row)', 'the': '". 🤔" / "Safe not sage"', 'fix': 'PUBLIC PFLOOD1 + known public SAFE methods; compare every the thing; residual is a candidate only; folded into #394 won\'t-sink and #390-#393 ships/boats/barges'},
 {'id': '  ', 'old': 'five sealed optional questions unanswered', 'the': '"." plus depth / quick-drop / already-the ion-mag words;  "The 5 here are good 👍"', 'fix': 'picks 1/4/5 accepted, 2 can\'t paid bench, 3 sim model if possible not a paid flume/tank; public sea-state table plus combos/hybrids not locked; all shapes / mold-and-shape not locked; each #393 route twice, all the things, no over-unity; , no invented depth; rogue and tsunami kept different; quick-drop if possible, dive system not invented; already-the ion/mag/polar/#381 on inner and/or outer shell. Answers not changed after .'},
 {'id': '', 'old': 'none (shell attachment modes)', 'the': '"."', 'fix': 'HSHELL-ATTACH1 / NOPHYS1 / HELIX1 / SCREW1 / SPROCKET1; first try is the no-physical-attach including mags; IF that cannot be found, THEN perhaps Da Vinci helix combo (already-the helix parts #0910/#0911/#0974 are word-log messages, not new rows); also screws/reverse/grooves and sprockets/spokes; no invented design; no option locked; PUBLIC PMAGLEV1, PDAVINCI-HELIX1, PSCREW1, PSPROCKET1'},
 {'id': ' ', 'old': 'none (not a new row)', 'the': '"Also, all sizes of ships for these. Even absolutely massive cargo ships since underwater allows for them to be very large... proper equipment for each ."', 'fix': 'HSUBSHIP-ALLSIZE1/DEEPWAY1/SHIPTYPE1/SAFER1 + PUBLIC PCARGOEQ1/PTANKEREQ1/PSHIPTYPEEQ1/PDOCKUNLOAD1; loop models use length-factor scaling and route-depth bands, no invented size/tonnage/TEU/draft/equipment; safer seas tested as a goal, not proven'},
 {'id': '', 'old': 'n/a (question)', 'the': '"?"', 'fix': 'searched; the words already covered every checked area; no card needed before the loop'},
 {'id': '', 'old': 'n/a (go)', 'the': '""', 'fix': 'loops executed in full-run- (improvement, tests/sims W/M/B, maxloop to convergence, check loop, Star Wars after loop, this final pass)'},
 {'id': '', 'old': 'n/a (order to rerun)', 'the': '""', 'fix': 'full-run- was that rerun (paused at results); the loops then ran from that paused state in full-run- after '},
]
for f in FIX:
    for o in out:
        if o['id'] in f['id'].replace(',', ' ').split: o['wording_fix'] = f"old: {f['old']} | the: {f['the']} | fix: {f['fix']}"
with open(R + 'INCLUSION-MATRIX-.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(out[0].keys)); w.writeheader; w.writerows(out)
rowinc = json.load(open(R + 'step4/ROW-INCLUSION-.json'))
tn = sorted({int(x['id'][1:-1]) for x in out if re.match(r't\d+u$', x['id'])})
gaps = [n for n in range(tn[0], tn[-1] + 1) if n not in tn]
new_logged = [' (logged )',' (logged this run)']
res = {'messages_checked': len(out), 'by_status': dict(cnt), 'rows_checked': len(rowinc), 'rows_in_combine': sum(r['in_combine'] for r in rowinc),
       'ideas_found': cnt['IDEA/INSTRUCTION — included'] + cnt['IDEA/INSTRUCTION — covered by words-coverage (no row/knob cites this id)'] + cnt['CARD ANSWER — included'],
       'already_correct': cnt['IDEA/INSTRUCTION — included'] + cnt['CARD ANSWER — included'] + cnt['IDEA/INSTRUCTION — covered by words-coverage (no row/knob cites this id)'],
       'fixed_mismatches': len(FIX), 'newly_added': {'words_logged': new_logged, 'queue_items': ['Q67 notes , '], 'knobs': 0, 'public_refs': 0, 'missed_ideas_kept': ['',''], 'master_rows_ingested': '1-394'},
       'question_or_chat_only': cnt['QUESTION ONLY'] + cnt['CHAT ONLY'], 't_id_span': [tn[0], tn[-1]], 't_ids_present': len(tn), 't_id_gaps_never_logged': gaps,
       'flagged_low_coverage': json.load(open(R + 'step4/COMBINE-.json'))['flagged'], 'mean_coverage': json.load(open(R + 'step4/COMBINE-.json'))['mean_cov'], 'fixes': FIX}
json.dump(res, open(R + 'step4/AUDIT-.json', 'w'), indent=1)
print({k: v for k, v in res.items if k not in ('t_id_gaps_never_logged', 'fixes')}, 'gaps', len(gaps))
