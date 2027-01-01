""" loader: loader_.load (read-only, not changed) PLUS the newer 'tNNNNu — <date>' header form with '> ' quoted lines
the words log uses from  on (Fri Dec 4 2026). Without this, the  loader stops at .
The '> ' lines are the entry text; any other line under the header (a parent note) is kept after a '= note:' marker so the the-only reader cuts it off.
Digit runs shaped like a phone number are written as [number withheld] in the loaded text. The words log is only read."""
import sys,re
sys.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4')
import loader_t4400u as _L4
WL=_L4._L.WL
PH=re.compile(r'(?<!\d)(?:\+?1[\s.-]?)?\(?\d{3}\)?[\s.-]?\d{3}[\s.-]?\d{4}(?!\d)')
def _dash(have):
    out=[]; cur=None
    for l in open(WL,encoding='utf-8',errors='replace').read.split('\n'):
        m=re.match(r'^(t\d+u)\s+[—-]+\s+(.*)$',l)
        if m:
            tid=m.group(1)
            if tid in have: cur=None; continue
            cur={'id':tid,'date':m.group(2).strip[:80],'q':[],'n':[],'src':'loader_ (tNNNNu — date / > form)'}; out.append(cur); have.add(tid); continue
        if cur is None: continue
        if re.match(r'^(#\d{4} |\[t\d+u|=== t\d+u|={5,})',l): cur=None; continue
        if l.startswith('>'): cur['q'].append(l[1:].strip)
        elif l.strip: cur['n'].append(l.strip)
    for c in out:
        q='\n'.join(x for x in c['q']).strip; n=' '.join(c['n']).strip
        t=q+(('\n= note: '+n) if n else '')
        c['txt']=PH.sub('[number withheld]',t); del c['q'],c['n']
    return out
def load:
    M=_L4.load; have={m['id'] for m in M}
    X=M+_dash(have)
    def _k(m):
        q=re.match(r't(\d+)u',m['id'])
        return (1,int(q.group(1))) if q else (0,0)
    return sorted(X,key=_k)
def audit:
    a=_L4.audit; M=load; got={m['id'] for m in M if re.match(r't\d+u$',m['id'])}
    a['entries_loaded']=len(M); a['distinct_t_ids_loaded']=len(got); a['last_ids']=sorted(got,key=lambda x:int(x[1:-1]))[-5:]; a['loader']='loader_ ( + tNNNNu — date / > form)'
    return a
