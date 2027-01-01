""" PRE-LOOP sim/test coverage mapping (reads registry + combine outputs; executes NO sims)."""
import json,re,collections
G='/workspace/legal/'; S=G+'09-new-ideas/full-run-/step4/'
def norm(tok):
    t=tok.strip(); out=set()
    for m in re.finditer(r'(?<![\w-])#(\d{1,3})(?!\d)',t): out.add('INV%03d'%int(m.group(1)))
    for m in re.finditer(r'\bINV(\d{1,3})\b',t): out.add('INV%03d'%int(m.group(1)))
    for m in re.finditer(r'(?i)\bpick ?#?(\d{1,3})\b',t): out.add('PICK%d'%int(m.group(1)))
    for m in re.finditer(r'\b(t\d{3,4}u)\b',t): out.add(m.group(1))
    w=t.split()[0] if t.split() else t
    out.add(w)
    return out
def load_cov(reg):
    idx=collections.defaultdict(set)
    for x in reg['sims']:
        for s in x.get('serves',[]):
            for k in norm(str(s)): idx[k].add(x['id'])
    return idx
def item_keys(k,desc,origin):
    keys={k}
    m=re.match(r'INV(\d+)$',k)
    if m: keys.add('INV%03d'%int(m.group(1)))
    m=re.match(r'PICK0*(\d+)$',k)
    if m: keys.add('PICK%d'%int(m.group(1)))
    for m in re.finditer(r'(?:(?<![\w-])|(?<=row))#(\d{1,3})(?!\d)',desc[:200]): keys.add('INV%03d'%int(m.group(1)))
    for m in re.finditer(r'\b(t\d{3,4}u)\b',origin+' '+desc[:200]): keys.add(m.group(1))
    return keys
