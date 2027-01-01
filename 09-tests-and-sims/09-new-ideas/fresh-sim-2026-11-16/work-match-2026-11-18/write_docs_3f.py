# 2:45 PM: log  (item 22) and  verbatim; refresh 4.3l (Result 9); sealed addendum; corrections row 64. Run from the fresh-sim dir.
NEW=[("2:30 PM","","","item 22: shoot-through at different speeds and lengths, codes written as a mix of lines, dots and Braille in the shortest form, encrypted by the collision, then swapped or decrypted as they pass (and the reverse orders), staying encoded; tested in all combinations against item 21 and the DMZ winner (Section 4.3l, Result 9)."),
("2:32 PM","","","re-test every one of the ideas and combinations against the 19 open software items (STUBS-AWAITING-project.md), mark each solved, partly or still open, ask any still-open item again more simply and with a visual, then max all inventions (STUBS-VS-the-IDEAS-2026-11-18.md; ALL-INVENTIONS-PASS-2026-11-18.md).")]
b=open('SOFTWARE-DESIGN-BRIEF-2026-11-18.md').read
if "" not in b:
    blk="".join(f"**{t} PT (chat id {i}), the message:**\n\n> \"{q}\"\n\n**Status line ():** read as: {st}\n\n" for t,i,q,st in NEW)
    b=b.replace("### 8G. The five problems the owner was asked",blk+"### 8G. The five problems the owner was asked",1)
    rows="".join(f"| Nov 18, {t} | The message ({i}) | **Verbatim** (Section 8F). |\n" for t,i,q,st in NEW)
    a="|  | The message () | **Verbatim** (Section 8F). |\n"
    assert a in b; b=b.replace(a,a+rows,1)
    open('SOFTWARE-DESIGN-BRIEF-2026-11-18.md','w').write(b)
c=open('CORE-QUBITS-SOFTWARE-FROM-the-IDEAS-2026-11-18.md').read
if "" not in c.split("### 4.1 Item by item")[0]:
    ql="".join(f'- {t} ({i}): "{q}"\n- Status line (): read as: {st}\n' for t,i,q,st in NEW)
    k=c.index("\n### 4.1 Item by item"); c=c[:k].rstrip("\n")+"\n"+ql+c[k:]
i=c.index("### 4.3l"); j=c.index("## 5. Open problems"); c=c[:i]+open('work-match-2026-11-18/SEC_43l.md').read+"\n"+c[j:]
open('CORE-QUBITS-SOFTWARE-FROM-the-IDEAS-2026-11-18.md','w').write(c)
s=open('SEALED-OPTIONAL-CONCLUSIONS-2026-11-18.md').read
if "Addendum, 2:55" not in s:
    s+="""
## Addendum,  18 Nov: item 22 (), optional side only
- Shooting through at different speeds and lengths, with the code in the shortest of lines, dots and Braille cells, is the best of the shoot-through variants (worst-case match about 93.4% against 92.1% for plain shoot-through at 20,000 instructions) but still below bypass (98.1%) in the worst case. Every figure for the collision encryption (mixing loss, timing tolerance, jitter), the overlap fractions, the speed ratio and the length factors is my assumption, not measured.
- The shortest-form saving only exists if the words are structured; on random-looking words the form is longer than plain bits. This is an assumption to test on real data.
- Prior art to hand counsel: counter-propagating pulses and optical circulators, nonlinear (four-wave and cross-phase) mixing, optical time-division multiplexing and different line rates, run-length and Morse-style variable-length codes, Braille cell coding, optical encryption by mixing, data diodes.
"""
    open('SEALED-OPTIONAL-CONCLUSIONS-2026-11-18.md','w').write(s)
l=open('CORRECTIONS-LOG.md').read
if "| 64 |" not in l:
    l=l.rstrip("\n")+"\n| 64 | 2:30–2:55 PM 18 Nov | Core 4.3l (Result 9 added; Result 7 tables limited to the three item-21 variants); Brief 8F and Core Section 4 quotes (, ); `SEALED-OPTIONAL-CONCLUSIONS-2026-11-18.md`; `work-match-2026-11-18/` (wall_check2.py added, wall_check.json and full_space.json regenerated) | Item 22 () was new;  logged. Before the rerun the saved wall_check.json was backed up (wall_check.json.bak_pre22). | Added item 22 as 16 more wall variants; the winner and all earlier numbers are unchanged (checked: the item-21 rows and the DMZ winner are identical to before). | `wall_check.json.bak_pre22` | Winner chain 99.999909% / 99.999696% / 99.998294% (worst at 300 / 2,000 / 20,000) rechecked after the rerun. |\n"
    open('CORRECTIONS-LOG.md','w').write(l)
