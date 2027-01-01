""": the words only (read-only loader;  private words excluded). the(m): the leading quoted string, else the text before any '=', 'Decision:', 'optional' or parent-note marker."""
import sys,re; sys.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4'); import loader_t4448u as LW
def the(m):
    t=m['txt']
    if m['id'].startswith('#'): return t
    q=re.match(r'\s*"(.*?)"\s*(?:\n|$)',t,re.S)
    if q: return q.group(1)
    t=re.split(r'\n\s*(?:=|Decision:|optional|\[t\d+u\]|<parent-conversation|\[RELAYED)',t,maxsplit=1)[0]
    return '' if t.lstrip.startswith('[RELAYED') else t
W=[m for m in LW.load if m['id']!='']
the=[(m['id'],the(m)) for m in W if the(m).strip]
