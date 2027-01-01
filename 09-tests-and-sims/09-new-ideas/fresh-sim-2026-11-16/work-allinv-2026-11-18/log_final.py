import re
FS='/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/'
MSG=[("","3:00 PM","","answer to the overflow and exceptions stub (open item 4); tested in STUBS-VS-the-IDEAS Section 11 (stub 4 stays PARTLY, three gaps left)."),
("","3:04 PM","?","options A ( kept, sealed shadows) and B ('only keep yours' dropped, all encrypted) for item 23; tested in Section 12 (A is best; winner unchanged)."),
("","3:05 PM","Apply all this to everything software please","apply every settled answer and rule to every software layer and stub (Section 14; code updated)."),
("","3:05 PM","And all combos","run it in all combinations (Section 14: 1,152 setups)."),
("","3:08 PM",".","answer to the short-path size stub (open item 12); the connection is modelled as a sealed, encrypted, key-locked internal link (no open backdoor, to keep  and ); tested in Section 13 (SOLVED for the size; timer length still the)."),
("","3:15 PM","","answer to the pure-version stub (open item 18): the layer priority (parent's example stack: 1 apps, 2 libraries, 3 language, 4 compiler, 5 runtime/driver, 6 hardware floor), so runtime/driver, hardware floor, compiler, apps, libraries, language, plus extra layers if beneficial (quick dumps); tested in STUBS-VS-the-IDEAS Section 15 (stub 18 moved to PARTLY).")]
# brief
p=FS+'SOFTWARE-DESIGN-BRIEF-2026-11-18.md'; s=open(p).read
if '' not in s:
    rows="".join(f"| Nov 18, {t} | The message ({i}) | **Verbatim** (Section 8F). |\n" for i,t,_,_ in MSG)
    s=s.replace("|  | The message () | **Verbatim** (Section 8F). |\n","|  | The message () | **Verbatim** (Section 8F). |\n"+rows,1)
    blocks="".join(f"**{t.replace(' PM',' PM PT')} (chat id {i}), the message:**\n\n> \"{q}\"\n\n**Status line ():** read as: {st}\n\n" for i,t,q,st in MSG)
    s=s.replace("### 8G. The five problems the owner was asked",blocks+"### 8G. The five problems the owner was asked",1)
    open(p,'w').write(s)
# core
p=FS+'CORE-QUBITS-SOFTWARE-FROM-the-IDEAS-2026-11-18.md'; s=open(p).read
if '' not in s:
    lines=s.split("\n")
    for k,l in enumerate(lines):
        if l.startswith("- 2:47 PM ()"):
            j=k+1
            while j<len(lines) and lines[j].startswith("- Status line"): j+=1
            new=[]
            for i,t,q,st in MSG: new+= [f"- {t} ({i}): \"{q}\"",f"- Status line (): read as: {st}"]
            lines[j:j]=new; break
    open(p,'w').write("\n".join(lines))
# corrections log
p=FS+'CORRECTIONS-LOG.md'; s=open(p).read
if '| 71 |' not in s:
    row="| 71 | 5:10 PM 18 Nov | Brief 8F and Core Section 4 quotes ( to ); `STUBS-VS-the-IDEAS-2026-11-18.md` Sections 1, 11 to 14 (stub 12 moved to SOLVED for the size; stub 4 stays PARTLY; counts now 1 solved, 15 partly, 3 open; CUDA table: tools/debugger moved from open to partly); visuals open-04 redrawn, open-12b added (open-12 retired); `work-allinv-2026-11-18/` (overflow_check.py, item23_rerun.py, twin_shadow.py, all_applied.py, make_stubs_final.py); code in `10-software-code/` | New work. Checked: the first overflow test had a tuple-format bug and a JSON big-number bug (fixed); the all-combos rule checks hold by construction so they filter, not rank; the open-backdoor link is run only as a control. 'Timer return' in  is read as a delay before a long-side command is moved to the short side (my reading). Divide by zero is read as 'not a number' (my reading of two sentences). |\n"
    s=s.rstrip("\n")+"\n"+row; open(p,'w').write(s)
print('logged')
