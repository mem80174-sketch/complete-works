NEW=[("2:41 PM","","","the answer to the command-list stub: all math, data moves and compares become the answers by the methods. Mapped class by class in STUBS-VS-the-IDEAS-2026-11-18.md Section 7 (stubs 1 and 2 moved from open to partly).")]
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
if "Addendum, 3:55" not in s:
    s+="""
## Addendum,  18 Nov: op classes against the methods (), optional side only
- Applying the whole-difference method to division (the exact remainder) and to narrowing conversions is my extension of  words; the owner did not state it for those. It works exactly in my tests (the remainder and the conversion difference each fit one double), but it is an application, not the statement.
- Compare is the one class where the words and the rule 'same numbers as the vendor' can pull apart: the exact answer and the vendor's rounded answer differ on every rounding tie. Which wins is the to say.
- Overflow and exceptions have no method in the ideas. Prior art counsel will see: IEEE 754 exception handling (overflow, divide by zero, invalid), saturating arithmetic, error-free transformations (TwoSum, TwoProduct, exact remainder), interval arithmetic.
"""
    open('SEALED-OPTIONAL-CONCLUSIONS-2026-11-18.md','w').write(s)
l=open('CORRECTIONS-LOG.md').read
if "| 67 |" not in l:
    l=l.rstrip("\n")+"\n| 67 | 3:55 PM 18 Nov | Brief 8F and Core Section 4 quotes (); `STUBS-VS-the-IDEAS-2026-11-18.md` Sections 1, 6 and 7 (stubs 1 and 2 changed from STILL OPEN to PARTLY; count now 15 partly, 4 open); `visuals-open-2026-11-18/open-04-overflow-exceptions.png` added; `work-allinv-2026-11-18/ops_check.py` |  answered the command-list stub at class level; statuses updated. | n/a | n/a | n/a |\n"
    open('CORRECTIONS-LOG.md','w').write(l)
