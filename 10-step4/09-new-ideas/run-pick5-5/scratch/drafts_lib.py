import re,json,sys
sys.path.insert(0,'/workspace/legal/09-new-ideas/run-pick5-/scratch')
from docgen import topdf

STD_NOTES=['LATER WORDS (, ): on the 55-row parts and problems sheet noted "". Every distinguishing part, design choice and fourth part listed on that sheet is therefore ACCEPTED, and each remains an optional design choice, accepted by project  (not reworded as the idea). INVENTORSHIP FLAG STAYS: accepting optional proposals is not the same as conceiving them; counsel decides inventorship (USPTO revised guidance of Nov 28, 2025, Fed. Reg. 2025-21457: AI is a tool; only a natural person who conceives the complete invention is an inventor).',
'LATER WORDS (): accepted the corrected tier ladder ("1 ok"): C < M holds in 264 of 264 modes; M < P in 239 of 264 (a size order by definition, not guaranteed performance). On the header width noted "Do what you think is best here" (decision recorded in header/HEADER-DECISION-.md). On the parts and 4th distinguishing parts requested what "restated" meant; a problem-style sheet was made (sheet/), the owner answered it on  (yes to all 55 rows; see the  note above).',
'DECISIONS (): the owner reviewed the claim-scope list (CLAIM-SCOPE-DECISIONS) and said all 19 items looked good; applied as written. Item 19 (micro-entity status) stays the certification on the PTO form. Parts lists: noted "the parts seem ok" () = a general OK.',
'INVENTORSHIP FLAG FOR COUNSEL: the part names, the fourth distinguishing parts and the limitations in this draft are optional proposals. The general OK of the parts is logged, but on record not restated each one individually, and they are NOT written up as the ideas. Under the USPTO revised guidance of Nov 28, 2025 (Federal Register 2025-21457) AI is a tool and only a natural person who conceives the complete invention can be an inventor; counsel decides inventorship before any filing.',
'Prior-art screen is a free web search (not an FTO opinion, not a status check; cannot see unpublished applications). Re-run it TWO DAYS before the claims are filed or finalized ( instruction).']

def low(s): return s[0].lower+s[1:] if s else s

class Draft:
    """One filing draft as structured data. parts: (ref, name, where, does(base phrase), made). subs: name -> [refs]. steps: (text, [refs]). dis: (di_id, fig_label, text, [refs]).
    claims: dict(no, kind, dep, text, elems=[(phrase,[refs])])"""
    def __init__(s, pn, docket, title, field, background, purpose):
        s.pn=pn; s.docket=docket; s.title=title; s.field=field; s.background=background; s.purpose=purpose
        s.parts=[]; s.subs={}; s.steps=[]; s.dis=[]; s.claims=[]; s.alts=[]; s.defs={}; s.means=[]; s.notes=[]; s.abstract=''; s.extra=[]
    def part(s,ref,name,where,does,made): s.parts.append((str(ref),name,where,does,made))
    def refs(s): return [p[0] for p in s.parts]
    def pname(s,ref):
        for p in s.parts:
            if p[0]==str(ref): return p[1]
        raise KeyError(ref)
    def claim(s,kind,dep,text,elems): s.claims.append({'no':len(s.claims)+1,'kind':kind,'dep':dep,'text':text,'elems':elems}); return len(s.claims)
    def auto_ladder(s, core, extra_dep=, method_steps=None, tiers=True):
        """Generate a standard ladder from core part refs: independent apparatus, dependents, method, means-backup, system claim."""
        P={p[0]:p for p in s.parts}
        el=[('%s (%s) %s'%(P[r][1].lower,r,P[r][2][0].lower+P[r][2][1:]),[r]) for r in core]
        body='; '.join(e[0]+' configured to '+P[e[1][0]][3] for e in el)
        c1=s.claim('apparatus',None,'An apparatus for %s, comprising: %s.'%(s.purpose,body),[(e[0]+' configured to '+P[e[1][0]][3],e[1]) for e in el])
        for r in core[1:]:
            pass
        # dependents: each further part of the draft added one by one (up to 6)
        added=[p for p in s.parts if p[0] not in core][:6]
        for p in added:
            s.claim('apparatus',c1,'The apparatus of claim %d, further comprising a %s (%s) %s, configured to %s.'%(c1,p[1].lower,p[0],p[2][0].lower+p[2][1:],p[3]),[(p[1].lower,[p[0]])])
        if tiers:
            s.claim('apparatus',c1,'The apparatus of claim %d, provided in a first capacity tier (C), a second capacity tier (M) higher than the first, or a third capacity tier (P) higher than the second, the tiers differing in capacity and not in the kinds of parts used.'%c1,[('capacity tier C, M or P',[core[0]])])
            s.claim('apparatus',c1,'The apparatus of claim %d, offered to a commercial customer, a private customer or a public-sector customer under a sale, a licence or a rental, the customer class and the licence kind being independent of the capacity tier.'%c1,[('customer class and licence kind',[core[0]])])
        # method claim
        steps=method_steps or [(st,rf) for st,rf in s.steps[:5]]
        mtxt='A method of making an apparatus for %s, comprising: '%s.purpose+'; '.join(re.sub(r'^\(\d+\)\s*','',t).rstrip('.') for t,_ in steps)+'.'
        m=s.claim('method',None,mtxt,[(t.rstrip('.'),r) for t,r in steps])
        s.claim('method',m,'The method of claim %d, further comprising testing the apparatus against a bench test list before use.'%m,[('testing',[core[0]])])
        # means-plus-function backup
        mean='An apparatus for %s, comprising: '%s.purpose+'; '.join('means for %s'%P[r][3] for r in core)+'.'
        s.claim('means',None,mean,[('means for '+P[r][3],[r]) for r in core])
        # system claim
        s.claim('system',None,'A system comprising a plurality of the apparatus of claim %d coupled to a common control layer that receives a state of each apparatus and sends a command to it.'%c1,[('control layer',[core[0]])])
    def check(s):
        """Coverage check. Returns dict of problems and counts."""
        refs=set(s.refs); prob=[]
        nums=[p[0] for p in s.parts]
        if len(nums)!=len(refs): prob.append('duplicate numerals')
        dis_refs=set; 
        for d in s.dis: dis_refs|=set(map(str,d[3]))
        for d in s.dis:
            for r in d[3]:
                if str(r) not in refs: prob.append('DI %s names unknown numeral %s'%(d[0],r))
        for r in refs-dis_refs: prob.append('part %s not on any drawing item'%r)
        claimed=set
        nel=0
        for c in s.claims:
            for ph,rs in c['elems']:
                nel+=1
                if not rs: prob.append('claim %d element without part: %s'%(c['no'],ph[:40]))
                for r in rs:
                    if str(r) not in refs: prob.append('claim %d element refs unknown numeral %s'%(c['no'],r))
                    claimed.add(str(r))
        for ref,rs in s.subs.items:
            for r in rs:
                if str(r) not in refs: prob.append('sub-assembly %s names unknown %s'%(ref,r))
        for st,rs in s.steps:
            for r in rs:
                if str(r) not in refs: prob.append('step names unknown %s'%r)
        stepped=set(r for _,rs in s.steps for r in map(str,rs))
        for r in refs-stepped: prob.append('part %s not in any assembly step'%r)
        subd=set(r for rs in s.subs.values for r in map(str,rs))
        for r in refs-subd: prob.append('part %s not in any sub-assembly'%r)
        kinds={c['kind'] for c in s.claims}
        return {'problems':prob,'n_parts':len(refs),'n_claims':len(s.claims),'n_elems':nel,'n_dis':len(s.dis),'claimed_parts':len(claimed&refs),'kinds':sorted(kinds),'n_steps':len(s.steps),'n_subs':len(s.subs),'indep':sum(1 for c in s.claims if c['dep'] is None),'n_alts':len(s.alts),'n_defs':len(s.defs),'means':sum(1 for c in s.claims if c['kind']=='means')}
    def md(s, header_note=''):
        L=[]; w=L.append
        w('# %s — %s'%(s.pn,s.title)); w('')
        w('**PRIVATE. DRAFT. CONTENT ONLY. NOT FILED.** Docket %s. Prepared Sat Nov 28, 2026 (Pacific time). %s'%(s.docket,header_note)); w('')
        w('## Field'); w(s.field); w('')
        w('## Background'); w(s.background); w('')
        w('## Definitions'); 
        for k,v in s.defs.items: w('- **%s**: %s'%(k,v))
        w('')
        w('## Brief description of the drawings (drawing production HELD until "get all ready to file")')
        w('| Item | Figure | Shows | Numerals |'); w('|---|---|---|---|')
        for d in s.dis: w('| %s | %s | %s | %s |'%(d[0],d[1],d[2],', '.join(map(str,d[3]))))
        w('')
        w('## Parts list'); w('| Ref. | Part | Where it goes | What it does | Made of |'); w('|---|---|---|---|---|')
        for p in s.parts: w('| %s | %s | %s | To %s | %s |'%(p[0],p[1],p[2],p[3],p[4]))
        w('')
        w('## Sub-assemblies')
        for k,v in s.subs.items: w('- **%s**: %s'%(k,', '.join('%s %s'%(s.pname(r),r) for r in v)))
        w('')
        w('## Assembly (ordered)')
        for i,(t,rs) in enumerate(s.steps,1): w('%d. %s (parts: %s)'%(i,t.rstrip('.')+'.',', '.join(map(str,rs))))
        w('')
        if s.alts:
            w('## Alternative embodiments (each is an option that may be accepted or dropped)')
            for a in s.alts: w('- '+a)
            w('')
        for e in s.extra: w(e); w('')
        w('## Claims (narrowed after the prior-art screen; broader reserve wording is kept in the notes, not in the claim set)')
        for c in s.claims: w('%d. %s'%(c['no'],c['text']))
        w('')
        w('## Abstract'); w(s.abstract or ''); w('')
        w('## Coverage check (machine-made)')
        r=s.check; w('Parts %d; sub-assemblies %d; steps %d; drawing items %d; claims %d (independent %d; kinds: %s; means-plus-function backups %d); claim elements %d, each tied to at least one numeral; parts used in a claim %d of %d; problems found: **%d**.'%(r['n_parts'],r['n_subs'],r['n_steps'],r['n_dis'],r['n_claims'],r['indep'],', '.join(r['kinds']),r['means'],r['n_elems'],r['claimed_parts'],r['n_parts'],len(r['problems'])))
        for p in r['problems'][:40]: w('- PROBLEM: '+p)
        w('')
        w('## Notes and open items')
        import os
        _rj=json.load(open('/workspace/legal/09-new-ideas/run-pick5-/scratch/related.json')) if os.path.exists('/workspace/legal/09-new-ideas/run-pick5-/scratch/related.json') else {}
        _key=s.pn.split(' ')[0]
        _rel=[_rj[_key]] if _key in _rj else []
        for n in list(s.notes)+_rel+STD_NOTES: w('- '+n)
        return '\n'.join(L)+'\n'
