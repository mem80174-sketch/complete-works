#!/usr/bin/env python3
"""Build LINKS.csv: recorded pairings, stored two-way (one row per direction).
Sources: dossier 'Works with' lines, dossiers naming each other, the messages in WORDS-COMPLETE.jsonl
(only message ids are cited, never message text), MESSAGE-MAP tags, and the standing levers."""
import csv, json, os, re, glob, collections, sys
os.umask(0o077)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from aliases import ALIAS, compile_aliases
B = '/workspace/legal/day-one-rebuild-2026-12-29'
OUT = B + '/tests/all-things'
stage = json.load(open(OUT + '/private/_items_stage.json'))
items = {i['id']: i for i in stage['items']}
dossiers = {k: v for k, v in items.items if v['kind'] == 'dossier'}
PATS = compile_aliases
CRED_IDS = {''}   # row 2633 holds a password: never read its text

def mentions(text):
    found = collections.defaultdict(list)
    for d, a, p in PATS:
        if p.search(text): found[d].append(a)
    return found

links = {}  # (a,b,type) -> dict
def add(a, b, typ, source, note=''):
    if a == b or a not in items or b not in items: return
    for x, y in ((a, b), (b, a)):
        k = (x, y, typ)
        if k in links:
            if source not in links[k]['sources']: links[k]['sources'].append(source)
        else:
            links[k] = dict(item=x, partner=y, link_type=typ, sources=[source], note=note)

files = sorted(glob.glob(B + '/dossiers/[0-9]*.md')) + sorted(glob.glob(B + '/private/[0-9]*.md'))
by_num = {}
for f in files:
    by_num.setdefault(os.path.basename(f)[:3], []).append(f)

# resolve Works-with names
name_index = []
for d, it in dossiers.items:
    nm = re.sub(r'\s*\(.*?\)', '', it['name']).strip.lower
    name_index.append((nm, d))
extra = {'syldrun': '046', 'lightgate': '018', 'gem': '016', 'dataplex': '076', 'hyperid standalone': '015',
         'gel computing': '014', 'crystal unit': '011', 'four-mode computing': '024', 'gpu software': '027'}
unresolved = collections.Counter
FRAG = {'flood': '007', 'seal enclosure': '007', 'rack frame': '005', 'capacitor store': '111', 'salt-liquid dryer': '077', 'salt liquid dryer': '077', 'veins': '033', 'roots': '033', 'gel energy matter': '016', 'spider family': '060', 'moon': '110', 'security software': '046', 'ceramic': '122', 'waste-to-energy': '078', 'pipe protection': '079', 'super cable': '010'}
def resolve(piece):
    p = piece.strip.strip('.').lower
    p = re.sub(r'\(.*?\)', '', p).strip
    p = re.sub(r'^(and|the)\s+', '', p).strip
    if not p: return None
    for key, d in extra.items:
        if p == key or p.startswith(key + ' '): return d
    best = None
    for nm, d in name_index:
        if p == nm or p.startswith(nm) or nm.startswith(p) and len(p) > 5:
            if best is None or len(nm) > len(best[0]): best = (nm, d)
    if best: return best[1]
    f = mentions(piece)
    if len(f) == 1: return next(iter(f))
    if 'hyperid' in p: return '015'
    return None

works_count = 0
for num, fs in by_num.items:
    for f in fs:
        txt = open(f, encoding='utf-8').read
        for line in txt.splitlines:
            if line.startswith('Works with'):
                body = line.split(':', 1)[1] if ':' in line else ''
                body = re.split(r'\.\s+(?:He|No|The|The|Tiers)\b', body)[0]
                parts = [body]
                for piece in parts:
                    got = set(mentions(piece))
                    low = piece.lower
                    for key, dd in extra.items:
                        if key in low: got.add(dd)
                    for frag, dd in FRAG.items:
                        if frag in low: got.add(dd)
                    for d in got:
                        add(num, d, 'works_with', '%s Works with line' % os.path.relpath(f, B)); works_count += 1
                    if not got: unresolved[piece.strip[:60]] += 1
        # dossiers naming each other: Latest complete design, Versions retained, Test inputs, Sub-ideas
        keep = []
        for head in ('Latest complete design', 'Versions retained', 'Test inputs', 'Sub-ideas', 'Parts, assembly and drawings'):
            m = re.search(r'^## ' + re.escape(head) + r'.*?$\n(.*?)(?=^## |\Z)', txt, re.S | re.M)
            if m: keep.append(m.group(1))
        body = '\n'.join(keep)
        body = '\n'.join(l for l in body.splitlines if not l.startswith('Works with'))
        for d, al in mentions(body).items:
            add(num, d, 'dossier_names', '%s names %s' % (os.path.relpath(f, B), '/'.join(sorted(set(al)))[:60]))

# the messages
reg = {int(r['n']): r for r in csv.DictReader(open(B + '/REGISTER.csv'))}
mnum = collections.defaultdict(set)
for n, r in reg.items:
    for a, b in re.findall(r'#(\d+)(?:\s*to\s*#?(\d+))?', r['name']):
        a = int(a); b = int(b) if b else a
        if b - a < 40:
            for k in range(a, b + 1): mnum[k].add('%03d' % n)
for l in open(B + '/NEW-CANDIDATES.md'): pass
msg_pairs = collections.Counter
msg_src = collections.defaultdict(list)
nmsg = 0
for l in open(B + '/WORDS-COMPLETE.jsonl', encoding='utf-8'):
    m = json.loads(l)
    if m['id'] in CRED_IDS: continue
    if m.get('kind') != 'message': continue   # card answers are numbered option lists, not pairings
    nmsg += 1
    f = mentions(m['text'])
    ids = set(f)
    for x in re.findall(r'#(\d+)', m['text']):
        ds = mnum.get(int(x), set)
        if len(ds) == 1: ids |= ds   # skip numbers shared by two dossiers
    ids = sorted(i for i in ids if i in items)
    if 2 <= len(ids) <= 8:
        for i in range(len(ids)):
            for j in range(i + 1, len(ids)):
                msg_pairs[(ids[i], ids[j])] += 1
                if len(msg_src[(ids[i], ids[j])]) < 6: msg_src[(ids[i], ids[j])].append(m['id'])
for (a, b), c in msg_pairs.items:
    add(a, b, 'his_message', 'WORDS-COMPLETE ' + ', '.join(msg_src[(a, b)]) + (' (%d messages)' % c))

# MESSAGE-MAP tags: messages tagged to several inventions (optional tagging, weaker evidence)
tag_pairs = collections.Counter; tag_src = collections.defaultdict(list)
for r in csv.DictReader(open(B + '/MESSAGE-MAP.csv')):
    ids = set
    for part in r['invention'].split(';'):
        mm = re.match(r'\s*(\d{1,3}) ', part)
        if mm and ('%03d' % int(mm.group(1))) in dossiers: ids.add('%03d' % int(mm.group(1)))
        for nid in ('N1', 'N4', 'N6'):
            if part.strip.startswith(nid + ' '): ids.add(nid)
    ids = sorted(ids)
    if 2 <= len(ids) <= 5:
        for i in range(len(ids)):
            for j in range(i + 1, len(ids)):
                tag_pairs[(ids[i], ids[j])] += 1
                if len(tag_src[(ids[i], ids[j])]) < 4: tag_src[(ids[i], ids[j])].append(r['id'])
for (a, b), c in tag_pairs.items:
    add(a, b, 'message_map_tag', 'MESSAGE-MAP ' + ', '.join(tag_src[(a, b)]) + (' (%d rows)' % c))

# catalog items and sub-ideas belong to their parent dossier; knobs/picks/materials to mapped dossier
for it in stage['items']:
    if it['kind'] in ('catalog item', 'sub-idea') and it['parent']:
        add(it['parent'], it['id'], 'contains', it['source'])
    if it['kind'] in ('knob', 'pick', 'material') and it['mapped_dossier']:
        add(it['mapped_dossier'], it['id'], 'registry_' + it['kind'], 'Step 4 registry mapped to dossier (%s)' % it.get('map_votes', ''))

# standing levers
LEVERS = [
 ('046', 'Syldrun control layer', 'super-combine-step-4 SKILL standing combine rule (/)'),
 ('059', 'Syldrun control layer (sealed layers)', 'STANDING-SCOPE: Syldrun control layer in every whole-system test'),
 ('LEVER-REUSE', 'Recapture and reuse loops', 'super-combine-step-4 SKILL standing recapture rule ()'),
 ('103', 'Engine tech', 'STANDING-SCOPE: engine tech in scope for every run'),
 ('102', 'Engine tech (hybrid rocket feed)', 'STANDING-SCOPE: engine 102-104'),
 ('104', 'Engine tech (ground versions)', 'STANDING-SCOPE: engine 102-104'),
 ('111', 'Battery tech (hybrid battery and capacitor store)', 'STANDING-SCOPE: battery 111/116'),
 ('116', 'Battery tech (super-battery)', 'STANDING-SCOPE: battery 111/116'),
 ('126', 'Fuel and energy tech', 'STANDING-SCOPE: fuel 126'),
 ('015', 'HyperIDs (standalone)', 'TEST-BRIEF HyperIDs reminder Dec 29; '),
 ('014', 'HyperIDs (gel computing all-in-one)', 'TEST-BRIEF HyperIDs reminder Dec 29; '),
 ('016', 'GEM', ' "Don\'t forget hyperids and gem"'),
 ('011', 'Crystal unit', 'TEST-BRIEF all things rule: standing levers include crystal'),
 ('LEVER-MATS', 'The materials (new mats, media, making methods)', 'TEST-BRIEF all things rule: standing levers include the materials'),
]
items['LEVER-REUSE'] = dict(id='LEVER-REUSE', name='Recapture and reuse loops (standing lever)', kind='lever')
items['LEVER-MATS'] = dict(id='LEVER-MATS', name='The materials (standing lever)', kind='lever')

cols = ['item', 'item_name', 'partner', 'partner_name', 'link_type', 'standing_lever', 'source', 'note']
def nm(k):
    it = items.get(k, {})
    return it.get('name', k)
rows = []
for k, v in links.items:
    src = ' | '.join(v['sources'][:4])
    rows.append([v['item'], nm(v['item']), v['partner'], nm(v['partner']), v['link_type'], 'no', src, v['note']])
lever_rows = 0
for lid, lname, lsrc in LEVERS:
    for d in sorted(dossiers) + ['N1', 'N4', 'N6']:
        if d == lid or d not in items: continue
        if lid == '059' and d == '046': continue
        for x, y in ((d, lid), (lid, d)):
            rows.append([x, nm(x), y, lname if y == lid else nm(y), 'standing_lever', 'yes', lsrc, 'applies everywhere']); lever_rows += 1
with open(OUT + '/LINKS.csv', 'w', newline='') as fh:
    w = csv.writer(fh); w.writerow(cols); w.writerows(rows)
json.dump(dict(levers=LEVERS), open(OUT + '/levers.json', 'w'), indent=1)
c = collections.Counter(r[4] for r in rows)
print('rows', len(rows), dict(c))
print('works resolved', works_count, 'unresolved', sum(unresolved.values), unresolved.most_common(25))
print('messages scanned', nmsg, 'message pairs', len(msg_pairs), 'tag pairs', len(tag_pairs))
