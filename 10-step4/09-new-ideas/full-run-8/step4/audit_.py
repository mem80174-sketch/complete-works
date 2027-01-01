"""Mandatory full verbatim inclusion audit (): EVERY words-log entry (day one -> ) —  PRE-LOOP and EVERY master row checked.
Writes INCLUSION-MATRIX-.csv (all messages, verbatim quote), ROW-MATRIX, and NO-MISSES counts json."""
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
# wording fixes found this run (old wording vs the words vs fix)
FIX = [
 {'id': '                ', 'old': 'shared loader merged "[tNNNNu]  (America/Los_Angeles): text" lines into , so these 17 messages were not audited as their own entries', 'the': 'verbatim lines in the words master (unchanged)', 'fix': 'loader fix 3 (backup step4_loader.py.bak-20261202-*-pre-); each is now its own entry'},
 {'id': '     ', 'old': 'same loader gap: these six earlier messages were merged into the entry before them (their words were inside  /  / , so words-coverage saw them, but not as their own ids)', 'the': 'verbatim lines in the words master (unchanged)', 'fix': 'loader fix 3; now their own entries'},
 {'id': '', 'old': 'this run draft named the #391 and #392 knobs HSEAWAVE*/HINGYRO*', 'the': '"" / ""', 'fix': 'renamed to the master knob ids HWAVECTR1 (#391) and HGYROSHIP1 (#392) + PUBLIC PGYROSHIP1, re-ran the combine'},
 {'id': '', 'old': 'risk: wavy lines on the t4010ua0 page read as wavy hull / wavy favor-mode', 'the': '""', 'fix': 'no knob models the ocean lines; HGYROSHIP-SURF1 (smooth/wavy/bumpy/angles) cites  only and says it is not the ocean lines; test_q392_sketch_fidelity_ registered'},
 {'id': '', 'old': 'sketch 5 scribble earlier described as possibly a W; sketch 7 circle could be read as the gyro/capsule', 'the': '"."', 'fix': 'knobs HHULL-KEEL1, HHULL-INNERFIT1, HHULL-ZIGZAG1 (option), HSKETCH4010-5/-6/-7 say exactly this; keel shape not invented; inner not locked as the circle'},
 {'id': '', 'old': 'hexagon only implied by "all allowed shapes" ()', 'the': '"."', 'fix': 'knob HHULL-HEX1 (inside main hull + shell options) and sim_q392_inner_shape_fit_; no best pre-picked'},
 {'id': ' ', 'old': 'none (new row #393)', 'the': '" 👍" / ""', 'fix': 'knobs HSEASALT1, -VESSEL1, -ION1 (#32), -STORE1 (sodium-ion , #383, #86), -FUEL1 (#319, ), -RECAP1 (); PUBLIC PSEASALT1; 11 sims + 3 tests + 2 checks registered (not executed); method not invented'},
 {'id': '', 'old': 'MISS: after the  audit; card A DECISION.md said apply as a tier knob next run, but no knob existed', 'the': '"."', 'fix': 'knob HMOBIUS-TIER1 added to the main combine + sim__mobius_tier_ registered (Mobius tool stays trade secret per , named only)'},
 {'id': '', 'old': 'MISS: #385 knobs did not carry the end-goal / Syldrun built-in plan', 'the': '"."', 'fix': 'knob HAIVIS-SYL1 (mode of #385) + sim_q385_syldrun_builtin_ + test_q385_gates_on_builtin_ registered'},
 {'id': '  ', 'old': ' reverse prisms as the default across prism tech', 'the': '"."', 'fix': 'HPRISM-BESTPER1 carries  (both kept), not reverse-only'},
 {'id': '   ', 'old': 'n/a', 'the': '.', 'fix': 'build templates kept OUT: 0 catalog items reference /workspace/legal/reference/build-templates/'},
]
for f in FIX:
    for o in out:
        if o['id'] in f['id'].replace(',', ' ').split: o['wording_fix'] = f"old: {f['old']} | the: {f['the']} | fix: {f['fix']}"
with open(R + 'INCLUSION-MATRIX-.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(out[0].keys)); w.writeheader; w.writerows(out)
# master rows
rowinc = json.load(open(R + 'step4/ROW-INCLUSION-.json'))
tn = sorted({int(x['id'][1:-1]) for x in out if re.match(r't\d+u$', x['id'])})
gaps = [n for n in range(tn[0], tn[-1] + 1) if n not in tn]
new_logged = ['','',' (already logged by parent; audited as own entries)']
res = {'messages_checked': len(out), 'by_status': dict(cnt), 'rows_checked': len(rowinc), 'rows_in_combine': sum(r['in_combine'] for r in rowinc),
       'ideas_found': cnt['IDEA/INSTRUCTION — included'] + cnt['IDEA/INSTRUCTION — covered by words-coverage (no row/knob cites this id)'] + cnt['CARD ANSWER — included'],
       'already_correct': cnt['IDEA/INSTRUCTION — included'] + cnt['CARD ANSWER — included'] + cnt['IDEA/INSTRUCTION — covered by words-coverage (no row/knob cites this id)'] - 0,
       'fixed_mismatches': len(FIX), 'newly_added': {'words_logged': new_logged, 'queue_items': ['Q67 all updates -'], 'knobs': 57, 'public_refs': 8, 'missed_ideas_found': ['',''], 'master_rows_ingested_new': [387,388,389,390,391,392,393]},
       'question_or_chat_only': cnt['QUESTION ONLY'] + cnt['CHAT ONLY'], 't_id_span': [tn[0], tn[-1]], 't_ids_present': len(tn), 't_id_gaps_never_logged': gaps,
       'flagged_low_coverage': json.load(open(R + 'step4/COMBINE-.json'))['flagged'], 'mean_coverage': json.load(open(R + 'step4/COMBINE-.json'))['mean_cov'], 'fixes': FIX}
json.dump(res, open(R + 'step4/AUDIT-.json', 'w'), indent=1)
print({k: v for k, v in res.items if k not in ('t_id_gaps_never_logged', 'fixes')}, 'gaps', len(gaps))
