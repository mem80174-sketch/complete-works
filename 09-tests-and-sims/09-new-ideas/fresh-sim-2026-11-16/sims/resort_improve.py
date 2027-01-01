#!/usr/bin/env python3
"""Task 4: re-sort the improve-list scoreboard strictly by Score (= M x E x C). Ties: higher M, then higher E, then old rank.
Keeps the IMPROVE/REINVENT marks. Adds a 'Use #' column (the old rank = the use number used everywhere else, e.g. REINVENT picks)."""
import re,sys,json
P="/workspace/legal/09-new-ideas/improve-list/MASTER-IMPROVE-LIST.md"; s=open(P).read()
pre,rest=s.split("### 2.1 Scoreboard",1); blk,post=rest.split("### 2.2",1)
rx=re.compile(r"^\| (\d+) \| ([^|]+) \| ([^|]+) \| (\d) \| (\d) \| (\d) \| (\d+) \| (.*) \| (\*\*(?:IMPROVE|REINVENT)\*\*) \|$",re.M)
rows=[dict(old=int(m[1]),name=m[2].strip(),sector=m[3].strip(),M=int(m[4]),E=int(m[5]),C=int(m[6]),S=int(m[7]),filing=m[8].strip(),path=m[9]) for m in rx.finditer(blk)]
assert len(rows)==50 and all(r["S"]==r["M"]*r["E"]*r["C"] for r in rows), [r for r in rows if r["S"]!=r["M"]*r["E"]*r["C"]]
rows.sort(key=lambda r:(-r["S"],-r["M"],-r["E"],r["old"]))
lines=[l for l in blk.splitlines() if not rx.match(l) and not l.startswith("| Rank") and not l.startswith("|---")]
head="\n".join(l for l in lines if l.strip())
tbl=["| Rank | Use # | Existing use | Sector | M | E | C | Score | Target filing (short) | Path (7:09 PM) |","|---|---|---|---|---|---|---|---|---|---|"]
for i,r in enumerate(rows,1): tbl.append(f'| {i} | {r["old"]} | {r["name"]} | {r["sector"]} | {r["M"]} | {r["E"]} | {r["C"]} | {r["S"]} | {r["filing"]} | {r["path"]} |')
note=("\n\n**Re-sorted strictly by Score (fresh sim pass, 16 Nov 2026 ~9 PM PT, the 7:55 PM decision).** Score = Money × Ease × Claim. "
      "Ties are broken by Money, then Ease, then the previous rank. **Rank** is the new order. **Use #** is the old rank and stays the use's ID everywhere else "
      "(section 2.2 headings, `EMBODIMENT-USES.md`, and the 14 REINVENT picks: uses 2, 3, 4, 8, 22, 24, 35, 36, 37, 42, 43, 44, 47, 50). "
      "All IMPROVE/REINVENT marks are unchanged. No M, E or C score changed in the fresh pass: the fresh numbers moved by at most about 8 % "
      "(Gen-2 Best T4 package 13,624 → 14,730 TB/s) and the new CPU sim (use 8) narrowed the estimate rather than changing its band. "
      "Backup of the previous list: `backups/MASTER-IMPROVE-LIST.pre-freshsim-*.md`. Details: `../fresh-sim-2026-11-16/FRESH-SIM-REPORT.md`.\n\n")
blk2="\n\n"+head+note+"\n".join(tbl)+"\n\n"
open(P,"w").write(pre+"### 2.1 Scoreboard"+blk2+"### 2.2"+post)
json.dump([dict(rank=i,**r) for i,r in enumerate(rows,1)],open("/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/results/improve_resort.json","w"),indent=1)
for i,r in enumerate(rows[:15],1): print(i,r["old"],r["name"],r["S"],r["path"])
