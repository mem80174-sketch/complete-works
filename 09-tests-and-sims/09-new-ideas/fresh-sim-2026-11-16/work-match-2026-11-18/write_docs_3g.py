NEW=[("2:38 PM","","","recombine all of the ideas against the 19 open software stubs and say, if possible, whether invented a new CUDA: STUBS-VS-the-IDEAS-2026-11-18.md Sections 4 and 5 (no separate text for an item numbered 23 was received; this message is read as that item).")]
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
if "Addendum, 3:30" not in s:
    s+="""
## Addendum,  18 Nov: has the owner invented a new CUDA? (), optional side only
- My read, not a legal opinion: not yet, as a complete stack. In STUBS-VS-the-IDEAS-2026-11-18.md Section 5 none of the seven CUDA-equivalent layers is fully covered; four are partly covered (translator, runtime and scheduler, driver, security) and three are open (language and programming interface, libraries, tools and debugger). what is on record is a compatibility-and-protection design (run CUDA first, the side in parallel and encrypted, a sealed matching zone, exact arithmetic, tier unlocks) plus chips; the programming model and toolchain that make a CUDA are not in it yet.
- The strongest candidates for something new are the combinations rather than any single part: the sealed two-sided matching zone with a thin wall and different-speed shoot-through (items 19 to 22), the whole-difference arithmetic (), and the key-mesh families. Whether any is new is for counsel and a prior-art search.
- Prior art counsel will see first: CUDA compatibility and translation layers and source translators (for example HIP and HIPIFY, SYCLomatic, ZLUDA), open programming models (OpenCL, SYCL, Vulkan compute), optical interconnect and optical computing literature, and confidential-computing and enclave security.
- The 4.3 quadrillion-combination search and the stub tests are my work on the ideas only; nothing was added to the claims.
"""
    open('SEALED-OPTIONAL-CONCLUSIONS-2026-11-18.md','w').write(s)
l=open('CORRECTIONS-LOG.md').read
if "| 65 |" not in l:
    l=l.rstrip("\n")+"\n| 65 | 2:32–3:30 PM 18 Nov | New `STUBS-VS-the-IDEAS-2026-11-18.md`; `visuals-open-2026-11-18/` (6 PNG); Brief 8F and Core Section 4 quotes (); sealed addendum; `work-allinv-2026-11-18/` (stubs_test.py, make_stubs_doc.py, make_visuals.py) | New work: the 19 open stubs tested against the ideas, none solved by the words alone (13 partly, 6 open). Worst, middle and best figures for the arithmetic rows were first printed for the worst case only and were corrected to all three before saving. | n/a | n/a | claims md5 check run after (see the final snapshot line). |\n"
    open('CORRECTIONS-LOG.md','w').write(l)
