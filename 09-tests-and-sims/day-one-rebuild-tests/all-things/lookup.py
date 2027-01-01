#!/usr/bin/env python3
"""All-things map lookup and batch-screen check.

  python3 lookup.py 16                 partners of GEM in both directions, plus standing levers
  python3 lookup.py "LightGate"        same, by name
  python3 lookup.py 16 --all           include catalog items, knobs and picks mapped to it
  python3 lookup.py --check tests/t04/common/combination-screen.csv [--for 16]
  python3 lookup.py --check tests/t06  (finds the screen file inside the batch)

Check mode exits 1 if a recorded partner (Works with, dossier naming, the message, message-map tag)
is screened out, or if one exclusion reason is pasted across many unrelated items.
Only links whose two ends are both dossier-level items (dossiers, candidates) count as recorded partners.
"""
import csv, os, re, sys, glob, collections
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(os.path.dirname(HERE))
import json
LEVER_IDS = set(x[0] for x in json.load(open(os.path.join(HERE, 'levers.json')))['levers'])
GENERIC = {'006', '046'}   # 'control layer' and 'Syldrun' are named in most dossiers; covered as standing levers
RECORDED = {'works_with', 'dossier_names', 'his_message', 'message_map_tag'}

def load:
    items = {r['id']: r for r in csv.DictReader(open(os.path.join(HERE, 'ITEMS.csv')))}
    links = list(csv.DictReader(open(os.path.join(HERE, 'LINKS.csv'))))
    return items, links

def norm(n):
    n = n.strip
    if re.fullmatch(r'\d{1,3}', n): return '%03d' % int(n)
    return n

def find(items, q):
    q2 = norm(q)
    if q2 in items: return q2
    ql = q.lower
    hits = [k for k, v in items.items if v['kind'] in ('dossier', 'candidate') and (ql == v['name'].lower or ql in [a.strip.lower for a in v['aliases'].split(';')])]
    if not hits:
        hits = [k for k, v in items.items if v['kind'] in ('dossier', 'candidate') and ql in v['name'].lower]
    if len(hits) == 1: return hits[0]
    if hits:
        print('Several matches:', ', '.join('%s %s' % (h, items[h]['name']) for h in hits)); sys.exit(2)
    print('No item matches', q); sys.exit(2)

def lookup(q, show_all=False):
    items, links = load
    k = find(items, q)
    me = items[k]
    print('%s  %s%s' % (k, me['name'], '  [private]' if me['private'] == 'yes' else ''))
    out = collections.defaultdict(lambda: collections.defaultdict(set))
    for l in links:
        if l['standing_lever'] == 'yes': continue
        if l['item'] == k: out[l['partner']]['as listed by this item or its record'].add(l['link_type'])
        if l['partner'] == k: out[l['item']]['as listed by the partner'].add(l['link_type'])
    # both directions are stored, so merge
    partners = collections.defaultdict(set)
    for l in links:
        if l['standing_lever'] == 'yes': continue
        if l['item'] == k: partners[l['partner']].add(l['link_type'])
    groups = collections.defaultdict(list)
    for p, types in partners.items:
        it = items.get(p)
        if not it: continue
        if it['kind'] in ('dossier', 'candidate'):
            rec = types & RECORDED
            if rec: groups['recorded'].append((p, rec))
        elif show_all:
            groups[it['kind']].append((p, types))
    print('\nRecorded partners (%d):' % len(groups['recorded']))
    for p, rec in sorted(groups['recorded']):
        it = items[p]
        tag = ' [private]' if it['private'] == 'yes' else ''
        tag += ' [weapon-excluded, name only]' if it['weapon_excluded'] == 'yes' else ''
        print('  %s  %s%s  (%s)' % (p, it['name'], tag, ', '.join(sorted(rec))))
    if show_all:
        for g in ('catalog item', 'sub-idea', 'knob', 'pick', 'material'):
            if groups[g]:
                print('\n%s mapped here (%d):' % (g, len(groups[g])))
                for p, t in sorted(groups[g]):
                    print('  %s  %s' % (p, items[p]['name'][:110]))
    lev = [l for l in links if l['item'] == k and l['standing_lever'] == 'yes' and (l['partner'].startswith('LEVER-') or l['partner'] in LEVER_IDS)]
    if not lev:
        lev = [l for l in links if l['item'] == k and l['standing_lever'] == 'yes']
    seen = []
    for l in lev:
        if l['partner'] not in [x['partner'] for x in seen]: seen.append(l)
    print('\nStanding levers (%d):' % len(seen))
    for l in seen:
        print('  %s  %s' % (l['partner'], l['partner_name']))
    if not lev and me['kind'] not in ('dossier', 'candidate'):
        print('  (standing levers are listed on dossier-level items)')

def _key_from_text(items, text):
    sys.path.insert(0, HERE)
    from aliases import compile_aliases
    global _PATS
    try: _PATS
    except NameError: _PATS = compile_aliases
    found = set(d for d, a, p in _PATS if p.search(text))
    return found

def md_screens(batch_dir):
    """Batches without a screen csv (t01-review, t02): read 'Screened in' lists and 'Screened out by group' reasons."""
    out = []
    b = os.path.basename(os.path.normpath(batch_dir))
    invs = []
    for d in sorted(os.listdir(batch_dir)):
        mm = re.match(r'(\d{3})-', d)
        if mm and os.path.isdir(os.path.join(batch_dir, d)): invs.append(mm.group(1))
    files = []
    for inv in invs:
        for d in os.listdir(batch_dir):
            if d.startswith(inv + '-'):
                p = os.path.join(batch_dir, d, 'RESULT.md')
                if os.path.exists(p): files.append((inv, p))
    if os.path.exists(os.path.join(batch_dir, 'COMBINATIONS.md')):
        for inv in invs: files.append((inv, os.path.join(batch_dir, 'COMBINATIONS.md')))
    items = load[0]
    rows = []
    for inv, p in files:
        mode = None
        for line in open(p, encoding='utf-8'):
            ls = line.strip
            if re.match(r'Screened in', ls, re.I) or re.match(r'## Screened in', ls, re.I): mode = 'in'; continue
            if re.match(r'Screened out', ls, re.I) or re.match(r'## Screened out', ls, re.I): mode = 'out'; continue
            if ls.startswith('#'):
                mode = None; continue
            if not ls.startswith('-') or mode is None: continue
            body = ls[1:].strip
            if mode == 'in':
                head = body.split(':', 1)[0]
                for k in _key_from_text(items, head): rows.append((inv, k, 'in', body, head))
            else:
                grp, _, reason = body.partition(':')
                rows.append((inv, None, 'out-group', reason.strip or body, grp.strip))
    return rows

def screen_rows(path):
    """Return (path, rows)."""
    if os.path.isdir(path):
        cands = sorted(glob.glob(os.path.join(path, '**', '*screen*.csv'), recursive=True))
        cands = [c for c in cands if '/private/' not in c] or cands
        if not cands:
            return path, None
        path = cands[0]
    rows = list(csv.DictReader(open(path, encoding='utf-8')))
    return path, rows

def key_of(items, raw, name=''):
    raw = (raw or '').strip
    m = re.match(r'(\d{1,3})\b', raw)
    if m and '%03d' % int(m.group(1)) in items: return '%03d' % int(m.group(1))
    m = re.match(r'(N\d)\b', raw) or re.match(r'(N\d)\b', name or '')
    if m and m.group(1) in items: return m.group(1)
    for s in (raw, name or ''):
        s2 = re.sub(r'^\d{3}-', '', s.strip.lower).replace('-', ' ')
        for k, v in items.items:
            if v['kind'] != 'dossier': continue
            nm = re.sub(r'\s*\(.*?\)', '', v['name']).lower
            if s2 and (s2 == nm or s2 == v['source'].split('/')[-1][4:-3].replace('-', ' ')):
                return k
    return None

def check(path, only=None):
    items, links = load
    path, rows = screen_rows(path)
    md = None
    if rows is None:
        md = md_screens(path)
        rows = []
    print('Screen:', path, '(%d rows)' % len(rows))
    cols = list(rows[0].keys) if rows else []
    partners = collections.defaultdict(set)
    for l in links:
        if l['standing_lever'] == 'yes': continue
        t = l['link_type']
        if t in ('works_with', 'his_message') or (t == 'dossier_names' and l['item'] not in GENERIC and l['partner'] not in GENERIC):
            partners[l['item']].add(l['partner'])
    fails = []
    ap = os.path.abspath(path)
    bdir0 = ap if os.path.isdir(ap) else os.path.dirname(ap)
    while bdir0 and os.path.dirname(bdir0) != os.path.join(BASE, 'tests') and bdir0 != '/':
        bdir0 = os.path.dirname(bdir0)
    same = set
    if os.path.isdir(bdir0):
        for d in os.listdir(bdir0):
            mm = re.match(r'(\d{3})-', d)
            if mm and os.path.isdir(os.path.join(bdir0, d)): same.add(mm.group(1))
    # detect layout
    per_inv_cols = [c for c in cols if re.match(r'for_\d+', c)]
    parsed = []   # (inv, partner, status, reason)
    if per_inv_cols:
        for r in rows:
            pk = key_of(items, r.get('n', ''), r.get('title', ''))
            for c in per_inv_cols:
                inv = '%03d' % int(c[4:])
                v = (r.get(c) or '').strip
                st = 'out' if v.lower.startswith('out') else ('in' if v.lower.startswith('in') else v.lower)
                reason = v.split(':', 1)[1].strip if ':' in v else v
                parsed.append((inv, pk, st, reason, r.get('n', '')))
    elif md is not None:
        parsed = list(md)
    else:
        status_col = next((c for c in cols if c in ('status', 'screened', 'decision')), None)
        key_col = next((c for c in cols if c in ('n', 'id', 'dossier')), cols[0])
        name_col = next((c for c in cols if c in ('name', 'title')), None)
        reason_col = next((c for c in cols if 'reason' in c), None)
        invs = [only] if only else []
        if not invs:
            m = re.search(r'/(t\d+[\w-]*)/', os.path.abspath(path))
            batch = m.group(1) if m else ''
            bdir = os.path.join(BASE, 'tests', batch)
            for d in sorted(os.listdir(bdir)) if os.path.isdir(bdir) else []:
                mm = re.match(r'(\d{3})-', d)
                if mm and os.path.isdir(os.path.join(bdir, d)): invs.append(mm.group(1))
        for r in rows:
            pk = key_of(items, r.get(key_col, ''), r.get(name_col, '') if name_col else '')
            v = (r.get(status_col) or '').strip.lower if status_col else ''
            st = 'out' if 'out' in v else ('in' if 'in' in v else v)
            reason = (r.get(reason_col) or '').strip if reason_col else ''
            applies = (r.get('applies_to') or '').lower
            for inv in invs:
                s = st
                if s == 'in' and applies and applies != 'none':
                    nm = re.sub(r'\s*\(.*?\)', '', items[inv]['name']).lower.split[0]
                    if 'both' not in applies and nm not in applies and not (inv == '016' and 'gem' in applies) and not (inv == '034' and 'interconnect' in applies):
                        s = 'in-other'
                parsed.append((inv, pk, s, reason, r.get(key_col, '')))
    # recorded partner excluded
    for inv, pk, st, reason, raw in parsed:
        if pk is None or inv == pk or pk in same: continue
        if st == 'out' and pk in partners.get(inv,):
            fails.append('EXCLUDED RECORDED PARTNER: %s %s screened out %s %s | reason: %s' % (inv, items[inv]['name'][:40], pk, items[pk]['name'][:50], reason[:120]))
    # pasted reasons
    by = collections.defaultdict(list)
    for inv, pk, st, reason, raw in parsed:
        if st == 'out' and reason:
            by[(inv, re.sub(r'\s+', ' ', reason.lower))].append(pk or raw)
    for (inv, reason), lst in by.items:
        if len(lst) >= 8:
            fails.append('PASTED EXCLUSION REASON: %s used for %d items (%s ...) | %s' % (inv, len(lst), ', '.join(str(x) for x in lst[:8]), reason[:140]))
    if md is not None:
        # markdown screens list only what was screened in; a recorded partner missing from that list counts as excluded
        ins = collections.defaultdict(set)
        for inv, pk, st, reason, raw in parsed:
            if st == 'in' and pk: ins[inv].add(pk)
        for inv in sorted(set(p[0] for p in parsed)):
            for pk in sorted(partners.get(inv,)):
                if pk != inv and pk not in same and pk not in ins[inv] and pk in items and items[pk]['kind'] in ('dossier', 'candidate'):
                    fails.append('RECORDED PARTNER NOT SCREENED IN: %s %s -> %s %s' % (inv, items[inv]['name'][:40], pk, items[pk]['name'][:50]))
        for inv, pk, st, reason, raw in parsed:
            if st == 'out-group':
                fails.append('GROUP EXCLUSION REASON (items not named one by one): %s | %s: %s' % (inv, raw[:50], reason[:120]))
    unres = sum(1 for p in parsed if p[1] is None and p[2] != 'out-group')
    print('Screen entries read: %d, unmatched to map items: %d' % (len(parsed), unres))
    for f in fails: print(f)
    print('CHECK', 'FAIL' if fails else 'PASS', '(%d problems)' % len(fails))
    return 1 if fails else 0

if __name__ == '__main__':
    a = sys.argv[1:]
    if not a:
        print(__doc__); sys.exit(2)
    if a[0] == '--check':
        only = None
        if '--for' in a:
            only = norm(a[a.index('--for') + 1])
        sys.exit(check(a[1], only))
    lookup(a[0], '--all' in a)
