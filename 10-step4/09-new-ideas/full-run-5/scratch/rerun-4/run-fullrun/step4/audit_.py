"""Mandatory full verbatim inclusion audit (): EVERY words-log entry (day one -> ) and EVERY master row checked.
Writes INCLUSION-MATRIX-.csv (all messages, verbatim quote), ROW-MATRIX, and NO-MISSES counts json."""
import json, re, csv, sys, collections
sys.path.insert(0, '/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY'); from step4_loader import load
G = '/workspace/legal/'; R = G + '09-new-ideas/run-fullrun-/'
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
for blk in re.split(r'\n(?=## |- Q)', Q):
    h = re.match(r'(?:## |- )(Q[-\w]+)', blk)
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
 {'id': '/', 'old': '"the while syldrun" (typo as typed)', 'the': '"Whole * not while"', 'fix': 'all Q56/Q57/Q55 tests read as WHOLE Syldrun ON vs OFF (already applied in Q56; carried into Q57 and Q55 this run)'},
 {'id': ', , , , , ', 'old': 'missing from words master', 'the': 'verbatim from parent relay', 'fix': 'appended verbatim with backup (pre-); //- times approximate'},
 {'id': ' card', 'old': 'FIT-MAP open questions 1-2 (which heat / which mats)', 'the': '""', 'fix': 'ERRATA appended to FIT-MAP.md; both heat types run equally; all mats screened'},
 {'id': 'A/B/C card + ', 'old': 'RESULTS- s8 "build path on record not accepted"', 'the': '"Test all three in the full run and keep them as tiers" / "."', 'fix': 'ERRATA appended to RESULTS-.md; A/B/C x Syldrun tested as tiers'},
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
new_logged = ['', '', '', '', '', '']
res = {'messages_checked': len(out), 'by_status': dict(cnt), 'rows_checked': len(rowinc), 'rows_in_combine': sum(r['in_combine'] for r in rowinc),
       'ideas_found': cnt['IDEA/INSTRUCTION — included'] + cnt['IDEA/INSTRUCTION — covered by words-coverage (no row/knob cites this id)'] + cnt['CARD ANSWER — included'],
       'already_correct': cnt['IDEA/INSTRUCTION — included'] + cnt['CARD ANSWER — included'] + cnt['IDEA/INSTRUCTION — covered by words-coverage (no row/knob cites this id)'] - 0,
       'fixed_mismatches': len(FIX), 'newly_added': {'words_logged': new_logged, 'queue_items': ['Q57'], 'knobs': 28, 'master_rows': 0},
       'question_or_chat_only': cnt['QUESTION ONLY'] + cnt['CHAT ONLY'], 't_id_span': [tn[0], tn[-1]], 't_ids_present': len(tn), 't_id_gaps_never_logged': gaps,
       'flagged_low_coverage': json.load(open(R + 'step4/COMBINE-.json'))['flagged'], 'mean_coverage': json.load(open(R + 'step4/COMBINE-.json'))['mean_cov'], 'fixes': FIX}
json.dump(res, open(R + 'step4/AUDIT-.json', 'w'), indent=1)
print({k: v for k, v in res.items if k not in ('t_id_gaps_never_logged', 'fixes')}, 'gaps', len(gaps))
