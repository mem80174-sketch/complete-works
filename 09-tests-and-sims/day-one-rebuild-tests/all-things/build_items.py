#!/usr/bin/env python3
"""Build ITEMS.csv (public-safe) and private/ITEMS-PRIVATE.csv for the all-things map.
Reads dossiers, private dossiers, NEW-CANDIDATES.md, REGISTER.csv and the Step 4 registry (read only).
Never copies message text from WORDS-COMPLETE.jsonl, so no credential can leak."""
import csv, json, os, re, glob
os.umask(0o077)
B = '/workspace/legal/day-one-rebuild-2026-12-29'
LIB = '/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY'
OUT = B + '/tests/all-things'

reg = {int(r['n']): r for r in csv.DictReader(open(B + '/REGISTER.csv'))}
WEAPON = {178}          # names and outline only
WEAPON_PARTS = {186}    # weapon-delivery parts names only

SUPPLY = {
 'heat': r'cool|heat|thermal|fin\b|radiat|cryo|\b4 k\b|temperature|refriger|steam',
 'power': r'power|batter|energy|fuel|electric|solar|generator|capacitor|grid|nuclear|fusion|engine|turbine|charg',
 'compute': r'comput|processor|\bcpu|\bgpu|chip|memory|qubit|quantum|logic|tensor|number format|software|cuda|brain|\bai\b',
 'links': r'link|cable|interconnect|optical|light|lane|path|signal|wireless|prism|carrier|fiber|fibre|relay|beam',
 'structure': r'structur|hull|frame|panel|wall|building|dome|joint|interlock|latch|mount|housing|enclosure|rack|truss|rebar|concrete',
 'material': r'material|\bmat\b|mats\b|gel|ceramic|crystal|boron|diamond|film|coating|alloy|basalt|pykrete|media|semiconductor|superconductor|conductor',
 'control': r'control|schedul|firmware|syldrun|timing|route|routing|manage',
 'security': r'secur|tamper|vault|encrypt|protect|shield|backup|observer|admission|seal',
 'sensing': r'sens|detect|vision|camera|probe|scan|imaging|night-vision',
 'motion': r'robot|spider|vehicle|ship|rocket|propuls|pod|carrier|fleet|driv|wheel|levitat|gyro|flight|fly',
 'making': r'making|manufactur|growth|grow|fabricat|process|recipe|thinning|cascade|deposition',
 'water': r'water|desalin|tunnel|sea|ocean|pipe',
 'reuse': r'reuse|recaptur|recover|recycl|regenerat|heal|self-repair|repair|waste',
}
NEED = {
 'power': r'power|electric|batter|supply|charg',
 'cooling': r'cool|heat remov|thermal',
 'control': r'control|syldrun|firmware|schedul',
 'material': r'material|gel|crystal|coating|film',
 'links': r'link|cable|interconnect|optical',
 'structure': r'mount|frame|housing|enclosure|support',
}
def tags(text, table):
    t = text.lower
    return '; '.join(k for k, p in table.items if re.search(p, t))

def section(txt, head):
    m = re.search(r'^## ' + re.escape(head) + r'.*?$\n(.*?)(?=^## |\Z)', txt, re.S | re.M)
    return m.group(1).strip if m else ''

def clean(s, n=220):
    s = re.sub(r'\s+', ' ', s).strip
    s = s.replace('\u2014', ',').replace('\u2013', '-')
    return s[:n]

items = []   # public rows
priv = []    # private detail rows

def dossier_files:
    fs = sorted(glob.glob(B + '/dossiers/*.md')) + sorted(glob.glob(B + '/private/*.md'))
    return [f for f in fs if re.match(r'\d{3}-', os.path.basename(f))]

files = dossier_files
seen_nums = set
for f in files:
    base = os.path.basename(f)
    num = int(base[:3]); seen_nums.add(num)
    txt = open(f, encoding='utf-8').read
    title = txt.splitlines[0].lstrip('# ').strip
    name = reg.get(num, {}).get('name') or re.sub(r'^\d+\s+', '', title)
    is_priv = '/private/' in f
    purpose = section(txt, 'Purpose in the words')
    latest = section(txt, 'Latest complete design')
    aliases = set
    for h in re.findall(r'#\d+(?:\s*(?:to|,)\s*#?\d+)*', name): aliases.add(h)
    for a in re.findall(r'\(([^)]{2,60})\)', name):
        if not a.startswith('#'): aliases.add(a)
    short = re.sub(r'\s*\(.*?\)', '', name)
    short = re.sub(r'\s*#.*$', '', short).strip
    if short and short != name: aliases.add(short)
    weapon = num in WEAPON
    row = dict(id='%03d' % num, name=name, aliases='; '.join(sorted(aliases)),
               supplies='' if weapon else (tags(name, SUPPLY) or tags(purpose, SUPPLY)) if is_priv else (tags(name + ' ' + purpose, SUPPLY) or tags(latest[:600], SUPPLY)),
               needs='' if (weapon or is_priv) else '; '.join(sorted(set(NEED) & set(tags(latest, SUPPLY).split('; ')) - set(['']))),
               private='yes' if is_priv else 'no',
               source=os.path.relpath(f, B), kind='dossier',
               parent='', weapon_excluded='yes' if weapon else ('parts' if num in WEAPON_PARTS else 'no'),
               mapped_dossier='%03d' % num)
    if is_priv:
        priv.append(dict(id=row['id'], name=name, purpose='' if weapon else clean(purpose, 400),
                         latest_design='' if weapon else clean(latest, 600), source=row['source']))
        row['needs'] = ''
    items.append(row)

# ---- catalog / grouped sub-items
SUBSEC_GROUPS = {}  # dossiers whose sub-ideas are headings with paragraphs, not bullets
for f in files:
    base = os.path.basename(f); num = int(base[:3])
    txt = open(f, encoding='utf-8').read
    sub = section(txt, 'Sub-ideas')
    if not sub: continue
    is_priv = '/private/' in f
    group = ''
    idx = 0
    lines = sub.splitlines
    has_bullets = any(l.startswith('- ') for l in lines)
    i = 0
    while i < len(lines):
        l = lines[i]
        if l.startswith('### '):
            group = l[4:].strip
            if not has_bullets:
                body = []
                j = i + 1
                while j < len(lines) and not lines[j].startswith('### '):
                    body.append(lines[j]); j += 1
                idx += 1
                nm = re.sub(r'\s*\(#.*$', '', group)
                items.append(dict(id='%03d-s%02d' % (num, idx), name=nm, aliases='; '.join(re.findall(r'#\d+', group)),
                    supplies='' if num in WEAPON else tags(group + ' ' + ' '.join(body), SUPPLY), needs='',
                    private='yes' if is_priv else 'no', source='%s (Sub-ideas: %s)' % (os.path.relpath(f, B), group),
                    kind='sub-idea', parent='%03d' % num, weapon_excluded='yes' if num in WEAPON else 'no', mapped_dossier='%03d' % num))
                if is_priv: priv.append(dict(id=items[-1]['id'], name=nm, purpose='', latest_design=clean(' '.join(body), 500), source=items[-1]['source']))
                i = j; continue
        elif l.startswith('- ') and has_bullets:
            idx += 1
            body = l[2:].strip
            nm = re.sub(r'\s*\((?:[^]*T/\d+\.txt[^]*)\)\s*$', '', body)
            nm = clean(nm, 140)
            items.append(dict(id='%03d-i%03d' % (num, idx), name=nm, aliases='; '.join(sorted(set(re.findall(r'#\d+', body)))),
                supplies='' if num in WEAPON else tags(group + ' ' + body, SUPPLY), needs='',
                private='yes' if is_priv else 'no', source='%s (Sub-ideas: %s)' % (os.path.relpath(f, B), group),
                kind='catalog item', parent='%03d' % num, weapon_excluded='yes' if num in WEAPON else 'no', mapped_dossier='%03d' % num))
            if is_priv: priv.append(dict(id=items[-1]['id'], name=nm, purpose='', latest_design=clean(body, 500), source=items[-1]['source']))
        i += 1

# ---- the candidates
nc = open(B + '/NEW-CANDIDATES.md', encoding='utf-8').read
for m in re.finditer(r'^## (N\d+) ([^\n]*)\n(.*?)(?=^## |^# |\Z)', nc, re.S | re.M):
    nid, title, body = m.group(1), m.group(2).strip, m.group(3)
    low = (title + ' ' + body).lower
    if 'withdrawn' in title.lower or 'optional' in title.lower or 'dropped' in title.lower:
        continue
    weapon = 'excluded' in title.lower
    items.append(dict(id=nid, name=(nid + ' excluded (name only)') if weapon else title, aliases='',
        supplies='' if weapon else tags(title + ' ' + body, SUPPLY), needs='', private='no',
        source='NEW-CANDIDATES.md (%s)' % nid, kind='candidate', parent='', weapon_excluded='yes' if weapon else 'no', mapped_dossier=''))

json.dump(dict(items=items, priv=priv), open(OUT + '/private/_items_stage.json', 'w'), indent=0)
import collections
print(len(items), collections.Counter(i['kind'] for i in items), 'private detail rows', len(priv))
print(sorted(seen_nums) == list(range(1, 188)))
