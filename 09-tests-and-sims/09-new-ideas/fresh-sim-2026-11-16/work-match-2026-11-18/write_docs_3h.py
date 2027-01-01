NEW=[("2:39 PM","","","the top-level command rules for the whole stack: R1 never take others' data and keep only the; R2 always protect all data; R3 always run perfectly. Applied as acceptance tests to every combination (STUBS-VS-the-IDEAS-2026-11-18.md Section 6). Not read as the per-instruction command list (stubs 1 and 2 stay open).")]
b=open('SOFTWARE-DESIGN-BRIEF-2026-11-18.md').read
if "" not in b:
    blk="".join(f"**{t} PT (chat id {i}), the message:**\n\n> \"{q}\"\n\n**Status line ():** read as: {st}\n\n" for t,i,q,st in NEW)
    b=b.replace("### 8G. The five problems the owner was asked",blk+"### 8G. The five problems the owner was asked",1)
    a="|  | The message () | **Verbatim** (Section 8F). |\n"; assert a in b
    b=b.replace(a,a+"|  | The message () | **Verbatim** (Section 8F). |\n",1)
    open('SOFTWARE-DESIGN-BRIEF-2026-11-18.md','w').write(b)
c=open('CORE-QUBITS-SOFTWARE-FROM-the-IDEAS-2026-11-18.md').read
if "" not in c:
    ql="".join(f'- {t} ({i}): "{q}"\n- Status line (): read as: {st}\n' for t,i,q,st in NEW)
    k=c.index("\n### 4.1 Item by item"); c=c[:k].rstrip("\n")+"\n"+ql+c[k:]
    open('CORE-QUBITS-SOFTWARE-FROM-the-IDEAS-2026-11-18.md','w').write(c)
s=open('SEALED-OPTIONAL-CONCLUSIONS-2026-11-18.md').read
if "Addendum, 3:40" not in s:
    s+="""
## Addendum,  18 Nov: the three rules (), optional side only
- Read as acceptance tests: only the full DMZ winner (key mesh plus shielded moving volleys) passes all of R1, R2 and practical R3; every thin-wall variant and the one-way relay miss a rule in the worst case. Nothing is perfect in the worst case (99.9983% at 20,000 instructions). The 99.99% and 0.1% thresholds are mine.
- Whether 'always run perfectly' means 100% in the worst case or only in normal use is the to say; it decides whether the thin wall and the relay can be used at all under these rules.
"""
    open('SEALED-OPTIONAL-CONCLUSIONS-2026-11-18.md','w').write(s)
l=open('CORRECTIONS-LOG.md').read
if "| 66 |" not in l:
    l=l.rstrip("\n")+"\n| 66 | 3:40 PM 18 Nov | Brief 8F and Core Section 4 quotes (); `STUBS-VS-the-IDEAS-2026-11-18.md` Section 6; visuals for stubs 1 and 2 redrawn with example vendor commands and question marks only; `work-allinv-2026-11-18/rules_check.py` |  logged verbatim; rules applied as constraints. The first visuals for stubs 1 and 2 were redrawn on the parent's request (simpler, concrete). | n/a | n/a | n/a |\n"
    open('CORRECTIONS-LOG.md','w').write(l)
