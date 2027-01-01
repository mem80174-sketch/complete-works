NEW=[("2:43 PM","",".","the runtime and scheduler rules ('orioer' read as 'priority'); tested with the brain delegation, TwinPath learning and save layouts (STUBS-VS-the-IDEAS-2026-11-18.md Section 8a, 8b). The parent's 'item 23, 3 brains delegation' has no text of the that gives a number of brains; modelled as 3 and flagged."),
("2:44 PM","",".","runtime rule: look out for outside interference and cut off; tested against the shielding stub and the security layer (Section 8c)."),
("2:46 PM","","Self diagnostic and fixes","runtime rule: self diagnostic and fixes, combined with the domino and mahjong checks and the cutoff; tested against the tools and diagnostics stub (Section 8d)."),
("2:47 PM","","","runtime rule ('thingd' read as 'things'): correct values with failsafes everywhere; the checks, retries, latch and self diagnostics combined, tested against all 19 stubs (Section 9).")]
b=open('SOFTWARE-DESIGN-BRIEF-2026-11-18.md').read
if "" not in b:
    blk="".join(f"**{t} PT (chat id {i}), the message:**\n\n> \"{q}\"\n\n**Status line ():** read as: {st}\n\n" for t,i,q,st in NEW)
    b=b.replace("### 8G. The five problems the owner was asked",blk+"### 8G. The five problems the owner was asked",1)
    a="|  | The message () | **Verbatim** (Section 8F). |\n"; assert a in b
    b=b.replace(a,a+"".join(f"| Nov 18, {t} | The message ({i}) | **Verbatim** (Section 8F). |\n" for t,i,q,st in NEW),1)
    open('SOFTWARE-DESIGN-BRIEF-2026-11-18.md','w').write(b)
c=open('CORE-QUBITS-SOFTWARE-FROM-the-IDEAS-2026-11-18.md').read
if "" not in c:
    ql="".join(f'- {t} ({i}): "{q}"\n- Status line (): read as: {st}\n' for t,i,q,st in NEW)
    k=c.index("\n### 4.1 Item by item"); c=c[:k].rstrip("\n")+"\n"+ql+c[k:]
    open('CORE-QUBITS-SOFTWARE-FROM-the-IDEAS-2026-11-18.md','w').write(c)
s=open('SEALED-OPTIONAL-CONCLUSIONS-2026-11-18.md').read
if "Addendum, 4:10" not in s:
    s+="""
## Addendum,  18 Nov: the runtime rules (, , , ), optional side only
- 'Never corrupts' and 'always correct' are met to about one wrong word in 1e11 to 1e16 (worst to best case) with latch, check and cutoff; never literally zero, because a check catches everything except damage that looks valid. The coverage figures are the saved check results; the interference rates, monitor catch rates, test duty and backup costs are my assumptions.
- The latch is what makes the checks usable; without it the check cuts off most words in the worst case.
- Inline backup is unstable above about 90% load in my queue model; background backup is not. The backup percentages are mine.
- Prior art to hand counsel: forward error correction and CRC, ARQ (automatic repeat request), watchdog and built-in self-test, checkpointing, priority scheduling and aging, adaptive caching.
"""
    open('SEALED-OPTIONAL-CONCLUSIONS-2026-11-18.md','w').write(s)
l=open('CORRECTIONS-LOG.md').read
if "| 68 |" not in l:
    l=l.rstrip("\n")+"\n| 68 | 4:10 PM 18 Nov | Brief 8F and Core Section 4 quotes (, , , ); `STUBS-VS-the-IDEAS-2026-11-18.md` Sections 8 and 9; sealed addendum; `work-allinv-2026-11-18/` (runtime_check.py, failsafe_check.py) | New work. Checked against the tables before saving: the check-coverage range (99.9999971% to 99.999999999%) replaced an over-simple '99.99999%' in the first prose. The parent's label 'item 23, 3 brains delegation' has no text of the behind it; flagged, not invented. | n/a | n/a | n/a |\n"
    open('CORRECTIONS-LOG.md','w').write(l)
