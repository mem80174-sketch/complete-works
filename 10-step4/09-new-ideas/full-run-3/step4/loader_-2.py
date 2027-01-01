""": NEW wrapper (loader_.py and step4_loader.py NOT changed). Read-only on the words log.
/ audit: the earlier loaders kept Part A (#NNNN), '[tNNNNu ...]' lines, 'tNNNNu, date:' lines and '=== tNNNNu ===' headers,
but DROPPED Part B entries of the form '#NNNN [date] [tNNNNu] [pos -] {...}' whose t-id had no other entry (about 240 ids, -),
and inline 'project tNNNNu: "..."' quotes with no entry of their own. This wrapper adds them as their own entries (text kept as written;
earlier wording is never dropped because a later message updated it). Ids that appear ONLY inside notes classifying them as third-party / pasted /
account-chat are listed, not added as the words."""
import re, sys
sys.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4')
from loader_t4121u import load as _load
WL='/workspace/legal/WORDS-MASTER.txt'
PBH=re.compile(r'^#(\d{4}) \[([^\]]*)\] \[(t\d+u)\] \[pos [^\]]*\]\s*(\{[^}]*\})?\s*(.*)$')
INL=re.compile(r'project (t\d+u): "([^"]+)"')
def _partB(have):
    L=open(WL,encoding='utf-8',errors='replace').read.split('\n'); out=[]; cur=None
    for l in L:
        m=PBH.match(l)
        if m:
            tid=m.group(3); cur=None
            if tid in have: continue
            cur={'id':tid,'date':m.group(2),'txt':[m.group(5)] if m.group(5) else [],'src':'loader_ (Part B earlier record '+(m.group(4) or '')+')'}; out.append(cur); have.add(tid); continue
        if cur is not None:
            if re.match(r'^(#\d{4} |\[t\d+u|=== t\d+u|t\d+u, |={5,})',l): cur=None
            else: cur['txt'].append(l)
    for c in out: c['txt']='\n'.join(c['txt']).strip
    return out
def _inline(have):
    T=open(WL,encoding='utf-8',errors='replace').read; out=[]
    for m in INL.finditer(T):
        if m.group(1) in have: continue
        out.append({'id':m.group(1),'date':'(inline quote in the log)','txt':'"'+m.group(2)+'"','src':'loader_ (inline project quote)'}); have.add(m.group(1))
    return out
HDRANY=re.compile(r'^(?:\[[^\]]{0,80}\b(t\d+u)(?:-card)?\b[^\]]{0,200}\]|(t\d+u) \| [^\]]{0,60}\])\s*(.*)$')
def _anyhdr(have):
    # any other line-start header that carries the t-id inside its first bracket ('[,  ...]', '[ Nov 19 ...]', '[2026-11-30 ... ]', ' | date]', ' ...')
    L=open(WL,encoding='utf-8',errors='replace').read.split('\n'); out=[]; cur=None
    for l in L:
        m=HDRANY.match(l)
        if m:
            tid=m.group(1) or m.group(2); cur=None
            if tid in have: continue
            cur={'id':tid,'date':l[:80],'txt':[m.group(3)],'src':'loader_ (other bracket header form)'}; out.append(cur); have.add(tid); continue
        if cur is not None:
            if re.match(r'^(#\d{4} |\[|=== t\d+u|t\d+u[,| ]|={5,})',l): cur=None
            else: cur['txt'].append(l)
    for c in out: c['txt']='\n'.join(c['txt']).strip
    return out
def load:
    M=_load; have={m['id'] for m in M}
    return M+_partB(have)+_inline(have)+_anyhdr(have)
def audit:
    T=open(WL,encoding='utf-8',errors='replace').read
    allt={'t%su'%x for x in re.findall(r'\bt(\d{1,4})u\b',T)}
    M=load; got={m['id'] for m in M if re.match(r't\d+u$',m['id'])}
    rest=sorted(allt-got,key=lambda x:int(x[1:-1]))
    return {'entries_loaded':len(M),'distinct_t_ids_in_log':len(allt),'distinct_t_ids_loaded':len(got),'part_A_#NNNN_loaded':sum(m['id'].startswith('#') for m in M),
            'card_entries':sum(m['id'].startswith('CARD') for m in M),'ids_only_inside_notes_not_loaded':rest,
            'last_ids':sorted(got,key=lambda x:int(x[1:-1]))[-5:]}
if __name__=='__main__':
    import json; print(json.dumps(audit,indent=1))
