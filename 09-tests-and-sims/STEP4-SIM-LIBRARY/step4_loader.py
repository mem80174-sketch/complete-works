#  fix (Dec 17 2026): parse all newer [YYYY-MM-DD HH:MM PT] [tNNNNu], [YYYY-MM-DD HH:MM PT | tNNNNu], [tNNNNu] (Day Mon D, YYYY ...):, [tNNNNu] YYYY-MM-DD ..., [tNNNNu] text, [Mon D, YYYY ..., tNNNNu], and [YYYY-MM-DD ... tNNNNu] header formats so zero tNNNNu messages are missed or merged.
#  fix (): "[tNNNNu]  (America/Los_Angeles)...: text" lines (-) were merged into ; now their own entries.
#  fix (): "[YYYY-MM-DD tNNNNu] text" lines (35 entries, +) were read as CARD/TAG@date; now keyed by their t-id. Fix 2: "[tNNNNu] , project: text" lines (29, +) were merged into the previous entry; now their own entries.
#  fix (Nov 27 2026 8:1x PM PT): also reads "[tNNNNu] ... (relayed by parent as a summary ...):" headers so a relay-summary entry is its own message, not merged into the previous one.
# SHARED step-4 words loader ( process fix). One copy for every run: import from here instead of copying loader.py/msgs_all.py into each run.
import re
P='repo-path/legal/WORDS-MASTER.txt'

def _match_header(l):
    # 1. [2026-12-17 15:48 PT]  text
    m = re.match(r'^\[(20\d\d-[^\]]+)\]\s*\[(t\d+u(?:a\d+)?(?:-card)?)\]\s*(.*)$', l)
    if m: return m.group(2), m.group(1).strip(' |'), m.group(3)
    # 2. [2026-12-17 13:30 PT | ] text  OR  [2026-11-30  ] text
    m = re.match(r'^\[(20\d\d-[^\]]*?)\s*[|, ]\s*(t\d+u(?:a\d+)?(?:-card)?)\]\s*(.*)$', l)
    if m: return m.group(2), m.group(1).strip(' |,'), m.group(3)
    # 3. [, ...] text
    m = re.match(r'^\[([A-Z][a-z]{2}\s+\d{1,2},?\s+20\d\d[^]]*?),\s*(t\d+u(?:a\d+)?)(?:[^\]]*)\]\s*(.*)$', l)
    if m: return m.group(2), m.group(1).strip(' |,'), m.group(3)
    # 4.  (): text
    m = re.match(r'^\[(t\d+u(?:a\d+)?(?:-card)?)\]\s*\(([^)]+)\):?\s*(.*)$', l)
    if m: return m.group(1), m.group(2).strip(), m.group(3)
    # 5. [tNNNNu | date] text  OR  [tNNNNu, date] text  OR  [tNNNNu date] text
    m = re.match(r'^\[(t\d+u(?:a\d+)?(?:-card)?)[ |,]([^\]]*)\]\s*(.*)$', l)
    if m: return m.group(1), m.group(2).strip(' |,'), m.group(3)
    # 6. [tNNNNu] date (verbatim / relayed / card answer): text
    m = re.match(r'^\[(t\d+u(?:a\d+)?(?:-card)?)\]\s+([^(]*?)\s*\((?:verbatim|relayed verbatim|card answer, verbatim|relayed by parent as a summary)[^)]*\):?\s*(.*)$', l)
    if m: return m.group(1), m.group(2).strip(), m.group(3)
    # 7. [tNNNNu] 2026-12-03  ...  OR  [tNNNNu] Dec 2, 2026, ...: text  OR  [tNNNNu] Wed Dec 2 2026 ...: text
    m = re.match(r'^\[(t\d+u(?:a\d+)?(?:-card)?)(?: / t\d+u)?\]\s+((?:20\d\d-\d\d-\d\d|(?:Mon|Tue|Wed|Thu|Fri|Sat|Sun)\s+\w{3}\s+\d{1,2}|[A-Z][a-z]{2}\s+\d{1,2},?\s+20\d\d)[^:\n]*?)(?::\s*(.*)|$)', l)
    if m: return m.group(1), m.group(2).strip(), (m.group(3) or '')
    # 8. [tNNNNu] text (bare tag header, e.g.  accordingly we have all 34 now?)
    m = re.match(r'^\[(t\d+u(?:a\d+)?(?:-card)?)\]\s+(.*)$', l)
    if m: return m.group(1), '', m.group(2)
    # 9. tNNNNu | date] text  OR  tNNNNu, date (relayed verbatim): text
    m = re.match(r'^(t\d+u)(?:a\d+)?\s*\|\s*([^\]]+)\]\s*(.*)$', l)
    if m: return m.group(1), m.group(2).strip(), m.group(3)
    m = re.match(r'^(t\d+u),\s*([^(]*?)\s*\(relayed verbatim\):?\s*(.*)$', l)
    if m: return m.group(1), m.group(2).strip(), m.group(3)
    # 9b. tNNNNu — date / tNNNNu - date / tNNNNu, date (without colon)
    m = re.match(r'^(t\d+u(?:a\d+)?)\s*[—–-]\s*(.+?)(?::\s*(.*)|$)', l)
    if m: return m.group(1), m.group(2).strip(), (m.group(3) or '')
    m = re.match(r'^(t\d+u(?:a\d+)?),\s*((?:Mon|Tue|Wed|Thu|Fri|Sat|Sun|20\d\d|[A-Z][a-z]{2})[^:\n]*?)(?::\s*(.*)|$)', l)
    if m: return m.group(1), m.group(2).strip(), (m.group(3) or '')
    # 9c. tNNNNu [date] text  OR  [context] [tNNNNu date] text  OR  tNNNNu: text
    m = re.match(r'^(t\d+u(?:a\d+)?)\s*\[([^\]]+)\]\s*(.*)$', l)
    if m: return m.group(1), m.group(2).strip(), m.group(3)
    m = re.match(r'^\[[^\]]+\]\s*\[(t\d+u(?:a\d+)?)\s+([^\]]+)\]\s*(.*)$', l)
    if m: return m.group(1), m.group(2).strip(), m.group(3)
    m = re.match(r'^(t\d+u(?:a\d+)?)\s*:\s*(.*)$', l)
    if m: return m.group(1), '', m.group(2)
    # 10. [2026-...] tNNNNu?: text (fallback date-only tag)
    m = re.match(r'^\[(20\d\d-[^\]]+)\]\s*(t\d+u)?:?\s*(.*)$', l)
    if m: return (m.group(2) or 'tag?'), m.group(1).strip(' |'), m.group(3)
    return None

def _load_raw():
    L=open(P,encoding='utf-8',errors='ignore').read().split('\n')
    pb=next(i for i,l in enumerate(L) if l.startswith('PART B — EARLIER'))
    out=[];cur=None
    # Part A
    for l in L[7:pb]:
        m=re.match(r'#(\d{4}) \[([^\]]+)\] \[pos (\d+)\]',l)
        if m: cur={'id':'#'+m.group(1),'date':m.group(2),'txt':[]}; out.append(cur)
        elif cur and not l.startswith('===='): cur['txt'].append(l)
    # after part B: tagged entries
    start=next(i for i,l in enumerate(L) if i>pb+20 and (_match_header(l) is not None))
    cur=None
    for l in L[start:]:
        h=_match_header(l)
        if h:
            tid,date,rest=h
            cur={'id':tid,'date':date,'txt':[rest]}; out.append(cur)
        elif cur is not None:
            cur['txt'].append(l)
    for c in out: c['txt']='\n'.join(c['txt']).strip()
    return out

def _load_v1():
    M=_load_raw(); have={m['id'] for m in M}
    L=open(P,encoding='utf-8',errors='ignore').read().split('\n')
    extra=[];cur=None
    for l in L:
        m=re.match(r'^(t\d+u)(?:[–-]t\d+u)?(?:, | \()(.{0,160}?)(?:\)|\)?):\s?(.*)$',l)
        if m and m.group(1) in {c['id'] for c in extra}:
            cur=next(c for c in extra if c['id']==m.group(1)); cur['txt'].append('[later entry] '+m.group(3)); continue
        if m and m.group(1) not in have:
            cur={'id':m.group(1),'date':m.group(2).strip(),'txt':[m.group(3)]}; extra.append(cur); have.add(m.group(1)); continue
        if cur is not None:
            if re.match(r'^(t\d+u|\[t\d+u|#\d{4} |\[20\d\d)',l): cur=None
            else: cur['txt'].append(l)
    for c in extra: c['txt']='\n'.join(c['txt']).strip()
    for m in M:
        out=[]
        for l in m['txt'].split('\n'):
            mm=re.match(r'^(t\d+u)(?:[–-]t\d+u)?(?:, | \()',l)
            if mm and mm.group(1)!=m['id']: break
            out.append(l)
        m['txt']='\n'.join(out).strip()
    def key(m):
        x=re.match(r'#(\d+)',m['id']); y=re.match(r't(\d+)u',m['id'])
        return (0,int(x.group(1)),0) if x else ((1,int(y.group(1)),0 if m['id']==f"t{y.group(1)}u" else 1) if y else (2,0,0))
    return sorted(M+extra,key=key)

import re as _re
def load():
    M=_load_v1(); out=[]; n=0
    for m in M:
        if m['id']=='tag?': n+=1; m=dict(m,id='CARD/TAG@'+m['date'][:40]); out.append(m); continue
        parts=_re.split(r'\n(?=\[card)',m['txt']); m=dict(m,txt=parts[0].strip()); out.append(m)
        for p in parts[1:]:
            mm=_re.match(r'^\[(card[^\]]*)\]\s*(.*)',p,_re.S); n+=1
            out.append({'id':'CARD@'+(mm.group(1) if mm else 'card')+' (after '+m['id']+') #%d'%n,'date':(mm.group(1) if mm else ''),'txt':(mm.group(2) if mm else p).strip(),'card':True})
    return out
if __name__=='__main__':
    M=load(); print(len(M)); print(sum(1 for m in M if m['id'].startswith('CARD')),'card/tag entries'); print([m['id'] for m in M[-15:]])
