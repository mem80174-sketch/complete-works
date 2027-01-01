#!/usr/bin/env python3
"""Syldrun coverage audit (run BEFORE the loop). Reads the whole words master (Part A, Part B, appended t13xx-t15xx), counts messages per Syldrun feature,
lists Syldrun/AI/security messages that match no feature. Read-only on the words record."""
import re, json, os, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from syl_features import F
L = open("/workspace/legal/WORDS-MASTER.txt", errors="replace").read().split("\n")
iB = next(i for i, l in enumerate(L) if l.startswith("PART B — EARLIER")); iA0 = next(i for i, l in enumerate(L) if l.startswith("#0001"))
def blocks(lines, hdr):
    out = []; cur = None
    for l in lines:
        m = hdr.match(l)
        if m: cur = [m.group(1), l[:60], []]; out.append(cur)
        elif cur is not None and not l.startswith("===="): cur[2].append(l)
    return [(a, b, "\n".join(c).strip()) for a, b, c in out]
A = [("A#" + a, b, t) for a, b, t in blocks(L[iA0:iB], re.compile(r"#(\d{4}) \["))]
iBend = next((i for i in range(iB, len(L)) if re.match(r"\[, ", L[i])), len(L))
B = [("B#" + a, b, t) for a, b, t in blocks(L[iB:iBend], re.compile(r"#(\d{4}) \["))]
C = []; cur = None
for l in L[iBend:]:
    if l.startswith("["):
        m = re.search(r"\b(t\d{4}u)\b", l[:90])
        if m: cur = [m.group(1), l[:60], [l.split("]", 1)[1] if "]" in l else l]]; C.append(cur); continue
    if cur is not None and l.strip(): cur[2].append(l)
C = [(a, b, "\n".join(c).strip()) for a, b, c in C]
ALL = A + B + C
cls = [(f[0], re.compile(f[2], re.I)) for f in F]
hit = collections.defaultdict(list)
SEC = re.compile(r"brain|shadow|cloud|phantom|dmz|\bkeys?\b|maze|quarantin|interceptor|syldrun|parallel world|compute power|entry point|sanitized|never cheat|self diagnostic|idle|translator|matcher|rng|random number|filter", re.I)
unm = []
for mid, hd, t in ALL:
    got = [c for c, r in cls if r.search(t)]
    for g in got: hit[g].append((mid, hd))
    if not got and SEC.search(t) and len(t) > 25: unm.append((mid, t.replace("\n", " ")[:170]))
rows = []
for f in F:
    h = hit[f[0]]; rows.append(dict(id=f[0], feature=f[1], messages=len(h), first=(h[0][0] + " " + h[0][1][:40]) if h else None, earlier_sim=f[3], loop_knob=f[4], loop_test=f[5]))
md = ["# SYLDRUN COVERAGE AUDIT (before the catch-rate loop)", "", f"Messages read: {len(A)} (Part A) + {len(B)} (Part B) + {len(C)} (appended t13xx-t15xx). Keyword triage; one message can match several features.", "",
      "| Id | Syldrun feature | Msgs | First message | Earlier sim | Loop knob (step 4b) | Loop test |", "|---|---|---|---|---|---|---|"]
md += [f"| {r['id']} | {r['feature']} | {r['messages']} | {r['first'] or 'none matched by keywords (from inventions-master / card)'} | {r['earlier_sim']} | {r['loop_knob']} | {r['loop_test']} |" for r in rows]
md += ["", f"## Syldrun/AI/security-word messages matching NO feature ({len(unm)}), for a human look", "", "| Message | Text |", "|---|---|"] + [f"| {a} | {b.replace('|', '/')} |" for a, b in unm]
open(os.path.join(HERE, "SYL-COVERAGE-AUDIT-BEFORE-LOOP.md"), "w").write("\n".join(md) + "\n")
json.dump(dict(rows=rows, unmapped=unm), open(os.path.join(HERE, "SYL-COVERAGE-AUDIT-BEFORE-LOOP.json"), "w"), indent=1)
print("features", len(F), "no-message features", [r["id"] for r in rows if r["messages"] == 0], "unmapped", len(unm))
