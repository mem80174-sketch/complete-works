# 2:45 PM: verbatim ; log , ,  (items 14, 16, 18) and ; run from the fresh-sim dir.
V1031=""
NEW=[("(time not received; between 1:35 and 1:45 PM)","","","item 14: puzzle-piece keys and structures (pieces join only where the edge shapes match, the whole picture is the check). Tested in the key-family stage, all combinations (Section 4.3l, Result 8). Logged late: it was missed in the first report."),
("(time not received; between 1:35 and 1:45 PM)","","","item 16: reflect the light by prism angles so it only reaches the correct places, sensors or signals; a passive router tested in all combinations (Section 4.3l, Result 8)."),
("(time not received; between 1:35 and 1:45 PM)","","","item 18: brain signalling (sparse spikes, population vote, lateral inhibition) and storage that survives when the shape is opened, halved or in pieces; tested in all combinations (Section 4.3l, Result 8)."),
("2:18 PM",""," 😃😄🤗☺️💛💛💛","the 1:22 PM and 2:02 PM asks again: max out all the inventions while the coding and software are finished. 'Double instructions' has no earlier source in the log and is read as the twice-given ask. The all-inventions pass (ALL-INVENTIONS-PASS-2026-11-18.md) is the answer.")]
b=open('SOFTWARE-DESIGN-BRIEF-2026-11-18.md').read
old='> (summary, not verbatim; see the status line)'
assert old in b
b=b.replace(old,f'> "{V1031}"',1).replace("| Summary only, not verbatim (Section 8F). |\n","| **Verbatim** (Section 8F). |\n",1) if False else b.replace(old,f'> "{V1031}"',1)
b=b.replace("|  | The message () | Summary only, not verbatim (Section 8F). |","|  | The message () | **Verbatim** (Section 8F; replaced the summary ). |")
b=b.replace(" (summary only) and "," (verbatim since ) and ")
if "" not in b:
    blk="".join(f"**{t} PT (chat id {i}), the message:**\n\n> \"{q}\"\n\n**Status line ():** read as: {st}\n\n" for t,i,q,st in NEW)
    b=b.replace("### 8G. The five problems the owner was asked",blk+"### 8G. The five problems the owner was asked",1)
    rows="".join(f"| Nov 18, {t} | The message ({i}) | **Verbatim** (Section 8F). |\n" for t,i,q,st in NEW)
    a="|  | The message () | **Verbatim** (Section 8F; replaced the summary ). |\n"
    b=b.replace(a,a+rows,1)
open('SOFTWARE-DESIGN-BRIEF-2026-11-18.md','w').write(b)
c=open('CORE-QUBITS-SOFTWARE-FROM-the-IDEAS-2026-11-18.md').read
c=c.replace("- 2:14 PM (): (summary only, not verbatim)",f'- 2:14 PM (): "{V1031}"')
if "" not in c:
    ql="".join(f'- {t} ({i}): "{q}"\n- Status line (): read as: {st}\n' for t,i,q,st in NEW)
    k=c.index("\n### 4.1 Item by item"); c=c[:k].rstrip("\n")+"\n"+ql+c[k:]
i=c.index("### 4.3l"); j=c.index("## 5. Open problems"); c=c[:i]+open('work-match-2026-11-18/SEC_43l.md').read+"\n"+c[j:]
open('CORE-QUBITS-SOFTWARE-FROM-the-IDEAS-2026-11-18.md','w').write(c)
s=open('SEALED-OPTIONAL-CONCLUSIONS-2026-11-18.md').read
s=s.replace("-  was not received verbatim by this agent; only the parent's journal summary exists.","-  was first logged from a summary and replaced with the verbatim words .")
if "Addendum, 2:50" not in s:
    s+="""
## Addendum,  18 Nov: items 14, 16 and 18 (, , ), optional side only
- The prism-angle router is the fastest router tested (0.03 ns against 2 ns at 20,000 endpoints) but its worst-case success (85%) is below veins, so it is a latency choice, not the match-rate winner. Its beam-spread figures (0.5, 0.2, 0.05 degrees) are my assumptions.
- Of the brain ideas only lateral inhibition raises the winner's worst-case match (99.9983% to 99.9998%); sparse spikes save energy; a vote adds nothing at these error rates; mirrored halves or a spread layout are what keep the table working when it is halved. All brain-model constants are mine.
- Puzzle-piece keys tie with the other key families; they do not change the winner.
- Prior art to hand counsel: prism and mirror optical routing, micro-mirror (MEMS) switches, beam steering; lateral inhibition and spiking neural networks (neuromorphic), erasure-coded and mirrored storage, RAID; puzzle and edge-matching, geometric (shape) keys.
"""
open('SEALED-OPTIONAL-CONCLUSIONS-2026-11-18.md','w').write(s)
l=open('CORRECTIONS-LOG.md').read
if "| 63 |" not in l:
    l=l.rstrip("\n")+"\n| 63 | 2:45–2:55 PM 18 Nov | Brief 8F and Core Section 4 quotes; `SEALED-OPTIONAL-CONCLUSIONS-2026-11-18.md`; Core 4.3l Result 8 |  had been logged from a summary; replaced with the verbatim words. Items 14, 16 and 18 (, , ) had been run in the search but were missing from the first translator report and from the quote log; now logged verbatim, results added (Result 8).  logged. 'Double instructions' read as the twice-given ask (flagged). | Summary logged as quote; items omitted from report | No numbers in the winner changed (items 14, 16, 18 do not change the winner). |\n"
    open('CORRECTIONS-LOG.md','w').write(l)
