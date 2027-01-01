""": NEW wrapper around the shared loader (STEP4-SIM-LIBRARY/step4_loader.py is NOT changed).
Fix found at the  gate: the shared loader stops at  because later entries use the '=== tNNNNu (date) ===' header form.
This wrapper keeps every entry load returns and appends the '=== tNNNNu ===' entries ( onward) that load misses.
The words = the quoted text after 'project, verbatim:'.  = the pasted 24 URLs + 3 screenshots (the action, no words).
The  FOLLOW-UP public post text is NOT the words and is not added as the. Read-only on the words log."""
import re, sys
sys.path.insert(0,'/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY')
from step4_loader import load as _load
WL='/workspace/legal/WORDS-MASTER.txt'
HDR=re.compile(r'^=== (t\d{4}u) \(([^)]*)\)[^=]*===\s*$')
def extra_entries(have):
    lines=open(WL,encoding='utf-8',errors='replace').read.split('\n'); out=[]
    i=0
    while i<len(lines):
        m=HDR.match(lines[i])
        if not m or m.group(1) in have: i+=1; continue
        tid,date=m.group(1),m.group(2); j=i+1; blk=[]
        while j<len(lines) and not lines[j].startswith('=== '): blk.append(lines[j]); j+=1
        b='\n'.join(blk)
        q=re.search(r'project, verbatim: "(.*?)"\s*(?:\n(?=\S)|\s*$)',b,re.S)
        if q: txt='"'+q.group(1).strip+'"'
        elif tid=='': txt='[the action, no other words] '+'\n'.join(l for l in blk if l[:3].strip.rstrip('.').isdigit or l.startswith(('Count as received','the ACTION','Screenshot')))
        else: txt=b.strip[:600]
        out.append({'id':tid,'date':date,'txt':txt,'src':'loader_ (=== header form)'}); have.add(tid); i=j
    return out
def load:
    M=_load; have={m['id'] for m in M}
    return M+extra_entries(have)
if __name__=='__main__':
    M=load; print(len(M)); [print(m['id'],m['date'],m['txt'][:100].replace('\n',' ')) for m in M if m.get('src')]
