Q=[("2:14 PM","",None,"item 21: a thin but very secure wall both sides' full codes pass through, are encrypted once they cross  side, so all processing can be applied while each stays encrypted on the opposite side and neither can take or see the other. The words were not received verbatim by this agent; the sentence is the parent's journal summary and is marked as a summary, not a quote."),
("2:15 PM","","","item 21 corrected: the two sides' codes must bypass each other while crossing the thin wall (the earlier words 'bypassing each other'), unless they can shoot through each other. Tested both ways (bypass: separate lanes that never touch; shoot through: same space, opposite directions) in Section 4.3l, Result 7.")]
b=open('SOFTWARE-DESIGN-BRIEF-2026-11-18.md').read
blk=""
for t,i,q,st in Q:
    qq=f'> "{q}"' if q else "> (summary, not verbatim; see the status line)"
    blk+=f"**{t} PT (chat id {i}), the message:**\n\n{qq}\n\n**Status line ():** read as: {st}\n\n"
if "" not in b:
    b=b.replace("### 8G. The five problems the owner was asked",blk+"### 8G. The five problems the owner was asked",1)
    rows="".join(f"| Nov 18, {t} | The message ({i}) | {'**Verbatim**' if q else 'Summary only, not verbatim'} (Section 8F). |\n" for t,i,q,st in Q)
    anchor="|  | The message () | **Verbatim** (Section 8F). |\n"
    b=b.replace(anchor,anchor+rows,1)
    b=b.replace("- Added  18 Nov:","- Added  18 Nov:  (summary only) and  (verbatim) logged in Section 8F; item 21 (thin wall) tested with codes bypassing each other and shooting through each other, core report Section 4.3l, Result 7.\n- Added  18 Nov:",1)
open('SOFTWARE-DESIGN-BRIEF-2026-11-18.md','w').write(b)
c=open('CORE-QUBITS-SOFTWARE-FROM-the-IDEAS-2026-11-18.md').read
sec=open('work-match-2026-11-18/SEC_43l.md').read
i=c.index("### 4.3l"); j=c.index("## 5. Open problems"); c=c[:i]+sec+"\n"+c[j:]
if "" not in c.split("### 4.1 Item by item")[0]:
    ql="".join((f"- {t} ({i}): \"{q}\"\n" if q else f"- {t} ({i}): (summary only, not verbatim)\n")+f"- Status line (): read as: {st}\n" for t,i,q,st in Q)
    k=c.index("\n### 4.1 Item by item"); c=c[:k].rstrip("\n")+"\n"+ql+c[k:]
row="| Thin wall with codes bypassing or shooting through each other (item 21, , ) | TESTED: bypass wins the worst case | Both cost match rate in the worst case (bypass 98%, shoot-through 92% at 20,000, against 99.998% with no wall) and tie in the middle and best cases; shoot-through uses one aperture, bypass two (4.3l Result 7) |\n"
if "Thin wall with codes" not in c:
    k=c.index("| One-way relay with wipe to placeholder"); e=c.index("\n",k); c=c[:e+1]+row+c[e+1:]
open('CORE-QUBITS-SOFTWARE-FROM-the-IDEAS-2026-11-18.md','w').write(c)
s=open('SEALED-OPTIONAL-CONCLUSIONS-2026-11-18.md').read
if "item 21" not in s:
    s+="""
## Addendum,  18 Nov: item 21, the thin wall (, ), optional side only
- Both variants lose match rate in the worst case relative to the earlier model without a wall, because the wall adds crosstalk to a link with almost no margin. Bypass (separate lanes) loses about 2 points, shoot-through about 8 points at 20,000, mostly from the two circulators' loss. Middle and best cases are unaffected. Retries recover most of it; no retry-free number should be quoted.
- the optional read: bypass is the safer wording and also the better performer under these assumptions; shoot-through is only competitive where the light budget has room. Every wall figure (lane coupling, circulator loss, reflection, nonlinear term, mismatch) is an assumption of mine.
- Prior art to hand counsel: optical circulators and bidirectional (counter-propagating) transmission on one fibre, directional couplers, waveguide crosstalk, data diodes and one-way gateways, air-gap and guard-wall isolation.
-  was not received verbatim by this agent; only the parent's journal summary exists.
"""
    open('SEALED-OPTIONAL-CONCLUSIONS-2026-11-18.md','w').write(s)
l=open('CORRECTIONS-LOG.md').read
if "| 62 |" not in l:
    l=l.rstrip("\n")+"\n| 62 | 2:15–2:40 PM 18 Nov | `SOFTWARE-DESIGN-BRIEF-2026-11-18.md/.html/.pdf` (8F, status); `CORE-QUBITS-SOFTWARE-FROM-the-IDEAS-2026-11-18.md/.html/.pdf` (4.3l Result 7, helped-or-not row, Section 4 quotes); `SEALED-OPTIONAL-CONCLUSIONS-2026-11-18.md` (addendum); `work-match-2026-11-18/` (wall_check.py, full_space2.py) | (1)  logged verbatim;  logged as the parent's journal summary only (not verbatim). (2) Item 21 tested as bypass (separate lanes) and shoot-through (same space, opposite directions), crossed with every relay mode and with the full-DMZ winner at each size. (3) The earlier model had no wall; its worst-case figures do not include wall crosstalk, so Result 7 is the figure to use when the wall is in. (4) all-inventions pass still NOT started. |\n"
    open('CORRECTIONS-LOG.md','w').write(l)
