import re
Q=[("1:30 PM","","","item 13: self-erasing data or keys in the sealed zone; tested with  in Section 4.3j."),
("1:36 PM","","Make sure all combos are tried","every combination of every stage is enumerated per stage and counted exactly; the method is in Section 4.3l."),
("1:36 PM","","Plus all ideas everyrhing","every idea group since day one is in the final pass; the groups are listed in Section 4.3l."),
("1:41 PM","","","nautilus whole, split pair and sliced taps, periodic-table cell code and key grid, and molecule node code and shape key are in Section 4.3l."),
("1:42 PM","","Assigning the info as weights","the assigned-weights code and weight-ordered routing are in Section 4.3l."),
("1:43 PM"," and ","Giddens ratio and pi",' corrected the first word to "Golden": golden ratio and pi as path spacing, spiral layout, key shapes and code spacing are in Section 4.3l.'),
("1:45 PM","","Combine all","the final pass combines all the items and every past idea, worst, middle and best, and ranks the best overall (Section 4.3l)."),
("1:48 PM","","","item 17: game boards and rules as structures for keys, routing, matching and placement; Section 4.3l."),
("1:49 PM","","Mazes and games like dos","item 17 extended: mazes (routes only the right key can solve) and Dos-style games. Ambiguity noted: read first as the number and colour matching card game Dos; classic DOS-era games (Minesweeper, Tetris, Pac-Man-style mazes, dungeon key-and-door games) were also considered and only the Minesweeper-style neighbour-count check was run (Section 4.3l)."),
("1:49 PM","","Combine and try all","all 17 items and every past idea tried together, worst, middle and best, and ranked (Section 4.3l)."),
("1:54 PM","","","item 19: every top combination run with the DMZ and directly (no DMZ), side by side on speed, match rate and exposure (Section 4.3l)."),
("2:01 PM","","","item 20: one-way relay (vendor, DMZ wipe to placeholder, the takeover erasing the previous CUDA, on to the app), with and without the DMZ (Section 4.3l)."),
("2:02 PM",""," \U0001F64F","report first, stating whether a solution was reached; the all-inventions improvement pass is launched separately and was NOT started in this pass (Section 4.3l).")]
b=open('SOFTWARE-DESIGN-BRIEF-2026-11-18.md').read
blk=""
for t,i,q,st in Q:
    blk+=f"**{t} PT (chat id {i}), the message:**\n\n> \"{q}\"\n\n**Status line ():** read as: {st}\n\n"
b=b.replace("### 8G. The five problems the owner was asked",blk+"### 8G. The five problems the owner was asked",1)
rows="".join(f"| Nov 18, {t} | The message ({i}) | **Verbatim** (Section 8F). |\n" for t,i,q,st in Q)
b=b.replace("|  | The message () | **Verbatim** (Section 8F). |\n","|  | The message () | **Verbatim** (Section 8F). |\n"+rows,1)
b=b.replace("- Added  18 Nov:","- Added  18 Nov: ,  to ,  to , ,  and  messages logged verbatim in Section 8F with status lines (items 14 to 20); results of the all-combinations pass, games and mazes, the DMZ-versus-direct comparison and the one-way relay are in the core report, Section 4.3l.\n- Added  18 Nov:",1)
open('SOFTWARE-DESIGN-BRIEF-2026-11-18.md','w').write(b)
c=open('CORE-QUBITS-SOFTWARE-FROM-the-IDEAS-2026-11-18.md').read
ql="".join(f"- {t} ({i}): \"{q}\"\n- Status line (): read as: {st}\n" for t,i,q,st in Q)
anchor="\n### 4.1 Item by item"
k=c.index(anchor,c.index("()"))
c=c[:k].rstrip("\n")+"\n"+ql+c[k:]
open('CORE-QUBITS-SOFTWARE-FROM-the-IDEAS-2026-11-18.md','w').write(c)
