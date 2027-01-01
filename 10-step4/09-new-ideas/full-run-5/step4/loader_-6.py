""" loader: loader_.load (read-only, not changed) PLUS the newer '=== tNNNNu <date> ===' header form the words log uses from  on.
Text kept as written; the verbatim line ('project, verbatim: "..."') is put first so the the-only readers take it. The words log is only read."""
import sys,re
sys.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4')
import loader_t4159u as _L
WL=_L.WL
def _eqhdr(have):
    out=[]; cur=None
    for l in open(WL,encoding='utf-8',errors='replace').read.split('\n'):
        m=re.match(r'^=== (t\d+u[a-z0-9]*)(\b.*?)===\s*$',l) or re.match(r'^={5} (t\d+u[a-z0-9]*)(\b.*?)={5}\s*$',l)   # : also the '===== tNNNNu <date> =====' form ( on)   # : suffixed ids (t4315ua68) kept as their own entry
        five=l.startswith('=====')
        mx=re.match(r'^\[(t\d+u[a-z][a-z0-9]*)\]\s?(.*)$',l)
        if mx and mx.group(1) not in have:   # : suffixed bracket entries ([t4326ua0]) the base loader does not take
            cur={'id':mx.group(1),'date':'','txt':[mx.group(2)],'src':'loader_ ([tNNNNuaN] line)'}; out.append(cur); have.add(mx.group(1)); continue
        if m and five and m.group(1) in have: cur=None; continue   # : '=====' header whose [tid] text the base loader already took
        if m:
            tid=m.group(1); cur=None
            if tid in have:   # : a second header with an id already loaded (e.g. ' continued / ') is kept as a continuation entry, not dropped
                n=2
                while '%s~%d'%(tid,n) in have: n+=1
                tid='%s~%d'%(tid,n)
            cur={'id':tid,'date':m.group(2).strip[:80],'txt':[],'src':'loader_ (=== header form)'}; out.append(cur); have.add(tid); continue
        if cur is not None:
            mb=re.match(r'^\[(t\d+u[a-z0-9]*)\]\s?(.*)$',l)
            if mb and cur['id'].split('~')[0]==mb.group(1): cur['txt'].append(mb.group(2)); continue   # : '[tid] text' line under its own '=====' header is the entry text
            if re.match(r'^(#\d{4} |\[t\d+u\]|=== t\d+u|={5,})',l): cur=None   # (a '=== t...' line that is not a full header ends the entry)
            else: cur['txt'].append(l)
    for c in out:
        t='\n'.join(c['txt']).strip
        q=re.search(r'project, verbatim:\s*("[^\n]*")',t)
        c['txt']=(q.group(1)+'\n'+t) if q else t
    return out
def load:
    M=_L.load; have={m['id'] for m in M}
    X=M+_eqhdr(have)
    def _k(m):   # : entries in log order of their t-id (so the combine's last_msgs end at the log's last id); '#NNNN' part-A entries keep their place first
        q=re.match(r't(\d+)u',m['id'])
        return (1,int(q.group(1))) if q else (0,0)
    return sorted(X,key=_k)
def audit:
    a=_L.audit; M=load; got={m['id'] for m in M if re.match(r't\d+u$',m['id'])}
    a['entries_loaded']=len(M); a['distinct_t_ids_loaded']=len(got); a['last_ids']=sorted(got,key=lambda x:int(x[1:-1]))[-5:]; a['loader']='loader_ ( + === header form)'
    return a
