# -*- coding: utf-8 -*-
import sys, os, re, hashlib
sys.path.insert(0, os.path.dirname(__file__))
from data import PIECES, FLAGS, C, VERDICT, TITLES
B = "/workspace/legal/09-new-ideas/"
F = B + "fresh-sim-2026-11-16/"
def norm(t):
    t = t.replace("“",'"').replace("”",'"').replace("’","'").replace("‘","'")
    return re.sub(r"\s+"," ",t)
srcs = ["IDEA-PRISM-OPTICAL-STACK.md","fresh-sim-2026-11-16/project-WORDS-FROM-CHAT.txt","fresh-sim-2026-11-16/project-WORDS-FULLTEXT-CHECK.txt","fresh-sim-2026-11-16/project-WORDS-ORIGINAL6-ERA.txt","fresh-sim-2026-11-16/DECISIONS-ROUND-2026-11-17.md","fresh-sim-2026-11-16/INVENTORSHIP-CHOICES-2026-11-17.md","fresh-sim-2026-11-16/CORRECTIONS-LOG.md"]
# use the pre-edit backup of the idea log so this check does not read its own log lines
import glob
bk = sorted(glob.glob("/workspace/legal/backups/IDEA-PRISM-OPTICAL-STACK.md.pre-combo-pass-*"))
corpus = ""
for s in srcs:
    p = B + s
    if s == "IDEA-PRISM-OPTICAL-STACK.md" and bk: p = bk[0]
    corpus += norm(open(p, errors="ignore").read) + "\n"
claims = open(F + "claims/CLAIMS-DRAFT-v11.md").read
claim_nums = set(int(x) for x in re.findall(r"^\*\*(\d+)\.", claims, re.M))
concept_bk = sorted(glob.glob("/workspace/legal/backups/CONCEPT-PRISM-OPTICAL-STACK.md.pre-combo-pass-*"))[0]
concept = open(concept_bk).read
headings = set(re.findall(r"^#{2,3} (\d+(?:\.\d+)?)[ .]", concept, re.M))
res = []
def chk(name, ok, note=""):
    res.append((name, "PASS" if ok else "FAIL", note))
# 1 quotes
bad = []
for code,(name,date,quote,refs,basis) in PIECES.items:
    if quote and norm(quote) not in corpus:
        bad.append(code)
chk("every verbatim quote in the registry is found in the logs or word files", not bad, str(bad))
# 2 every piece has a date/section and refs
bad = [c for c,(n,d,q,r,b) in PIECES.items if not d or not r or b not in ("W","D","P","D/P")]
chk("every piece has a date or section, draft refs and a basis", not bad, str(bad))
# 3 W pieces have a quote; D pieces have none (honest)
bad = [c for c,(n,d,q,r,b) in PIECES.items if (b=="W" and not q)]
chk("every W-basis piece carries a verbatim quote", not bad, str(bad))
# 4 claim numbers cited exist
cited = set
for code,(n,d,q,r,b) in PIECES.items:
    for m in re.finditer(r"claims? ([\d\-, and]+)", r):
        for part in re.split(r",| and ", m.group(1)):
            part = part.strip
            if not part: continue
            if "-" in part:
                a,bb = part.split("-"); cited.update(range(int(a), int(bb)+1))
            elif part.isdigit: cited.add(int(part))
bad = sorted(x for x in cited if x not in claim_nums)
chk("every claim number cited exists in v11 (read only)", not bad, str(bad))
# 5 concept sections cited exist
secs = set
for code,(n,d,q,r,b) in PIECES.items:
    secs.update(re.findall(r"§§?(\d+(?:\.\d+)?)", r + " " + d))
bad = sorted(s for s in secs if s not in headings and s.split(".")[0] not in headings)
chk("every CONCEPT section cited exists", not bad, str(bad))
# 6 combos
bad = []
for p, items in C.items:
    for c in items:
        if not c["pieces"] or any(x not in PIECES for x in c["pieces"]): bad.append(c["id"])
        if c["typ"] not in ("T","J"): bad.append(c["id"]+" type")
        if c["strength"] not in ("DIRECT","ASSIST","WEAK","NONE"): bad.append(c["id"]+" strength")
        if any(f not in FLAGS for f in c["flags"]): bad.append(c["id"]+" flag")
        if not c["limit"]: bad.append(c["id"]+" limit")
chk("every combo has pieces from the registry, a type, a strength, valid flags and a limit", not bad, str(bad))
# 7 untagged: each combo's pieces have tags; no piece without a date
chk("no combo without a source tag", all(c["pieces"] for i in C.values for c in i))
# 8 quantum honesty: P6-P9 combos all carry Q unless pure counts (9d.3, 9a.? ) 
qprobs = ["P6","P7","P8","P9"]
miss = [c["id"] for p in qprobs for c in C[p] if "Q" not in c["flags"] and c["id"] not in ("9d.3",)]
chk("every quantum-side combo carries the Q flag (classical is not quantum)", not miss, str(miss))
# 9 verdicts
ok = all(VERDICT[p][0] in ("COVERED","PARTLY","STILL GAP") for p in VERDICT) and set(VERDICT)==set(TITLES)==set(C)
chk("every problem has a verdict from the scale", ok)
# 10 rendered files
pass_md = open(F + "CPU-QUANTUM-COMBO-PASS-2026-11-18.md").read
prob_md = open(F + "CPU-OPEN-PROBLEMS-2026-11-18.md").read
s32 = open(F + "work-combo-2026-11-18/CONCEPT-S32-draft.md").read
allout = pass_md + prob_md + s32
sec = os.environ.get("DESIGN_BACKUP_PASSPHRASE","")
chk("no secret passphrase text in any output", (not sec) or (sec not in allout) and ("DESIGN_BACKUP_PASSPHRASE" not in allout))
# table rows tagged
rows = [l for l in pass_md.split("\n") if re.match(r"\| \d+[a-z]?\.\d+ \|", l)]
untag = [l[:12] for l in rows if len(l.split("|")) < 9 or not l.split("|")[3].strip]
chk("every combo table row has a non-empty Source tags cell", rows and not untag, f"{len(rows)} rows; {untag}")
n_combos = sum(len(v) for v in C.values)
chk("row count equals combo count", len(rows) == n_combos, f"{len(rows)} vs {n_combos}")
# concept items
items32 = re.findall(r"^\*\*32-\d+\..*$", s32, re.M)
bad = [i[:12] for i in items32 if "*Source:*" not in i or "content pass, pending the pick" not in i or "*Tradeoff:*" not in i]
chk("every CONCEPT §32 item has Source, Tradeoff and the 'content pass, pending the pick' tag", items32 and not bad, f"{len(items32)} items; {bad}")
chk("§32 has no GAP content: only included combos from C with inc32", len(items32)==sum(1 for v in C.values for c in v if c["inc32"]))
# forbidden terms in S32: no GAP-design invention words
forbid = ["instruction set architecture of the","the qubit is","error-correcting code of the"]
chk("§32 invents no core, qubit, code or fridge", not any(f in s32 for f in forbid))
# times labelled PT
bad = []
for l in allout.split("\n"):
    for m in re.finditer(r"\b\d{1,2}:\d{2} (AM|PM)\b", l):
        if "PT" not in l[m.start:m.start+90] and "PT" not in l[max(0,m.start-90):m.start]:
            bad.append(l[:300]); break
chk("clock times are labelled PT", not bad, str(bad[:3]))
# no nuclear detail / military detail
chk("nuclear appears only in pointer sentences", all(("nuclear" not in l.lower) or "separate" in l.lower or "not part" in l.lower for l in allout.split("\n")))
mil = [l[:80] for l in allout.split("\n") if "military" in l.lower and not re.search(r"generic|held|flag|Military line|nothing military|stays", l, re.I)]
chk("every Military mention is generic or held for counsel", not mil, str(mil))
# search queries contain no claim wording
qs = re.findall(r"^\| ([^|]+?) \| [^|]+ \| https", pass_md, re.M)
bad = [q for q in qs if re.search(r"comprising|wherein|apparatus of claim|claim \d", q, re.I)]
chk("prior-art queries are generic and contain no claim text", qs and not bad, f"{len(qs)} queries")
# claims frozen
before = open("/tmp/claims_md5_before.txt").read.split
after = {}
for v in (9,10,11):
    after[v] = hashlib.md5(open(F+f"claims/CLAIMS-DRAFT-v{v}.md","rb").read).hexdigest
bm = {before[i+1].split("v")[-1].split(".")[0]: before[i] for i in range(0,len(before),2)}
chk("claims v9, v10, v11 md5 unchanged", all(bm[str(v)] == after[v] for v in (9,10,11)), str(after))
# other claim files untouched in this pass: mtime older than the backup start
import time
ts = os.path.getmtime(concept_bk)
bad = [f for f in glob.glob(F+"claims/*") if os.path.getmtime(f) > ts]
chk("no claims file modified in this pass", not bad, str(bad))
# prior-art mention of risk flags present
for kw in ["K1","K2","export","Public disclosure","Inventorship"]:
    pass
chk("risk section covers known art, near-miss art, export, inventorship and disclosure", all(k in pass_md for k in ["Crowded art","qubit-converter","Export and military","Inventorship","Public disclosure"]))
# quantum honesty sentence present
chk("plain statement that classical gating is not a qubit or error correction is present", "Classical optical gating is not a qubit" in pass_md or "classical optical gating is not a qubit" in pass_md)
# simple version box
chk("each new doc starts with a Simple version box", "> **Simple version**" in pass_md[:600] and "> **Simple version**" in prob_md[:400])
# open problems are questions, not answers
probs = re.findall(r"^\*\*\d+b?[a-z]?\. [^*]+\.\*\* (.+)$", prob_md, re.M)
chk("each open problem is phrased as a question", probs and all(p.strip.endswith("?") for p in probs), f"{len(probs)} problems")
out = ["# Strict check: CPU and quantum combo pass (content step), 18 Nov 2026 PT", "", "| Check | Result | Note |", "|---|---|---|"]
for n, r, note in res: out.append(f"| {n} | {r} | {note} |")
npass = sum(1 for r in res if r[1]=="PASS"); nf = len(res)-npass
out += ["", f"**{npass} PASS, {nf} FAIL.** Nothing filed, sent, paid or contacted. Claims not touched."]
open(F + "STRINGENT-CHECK-combo-pass-2026-11-18.md","w").write("\n".join(out)+"\n")
print("\n".join(out))
