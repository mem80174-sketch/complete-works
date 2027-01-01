#!/usr/bin/env python3
"""NO-MISSES AUDIT (project ). Reads the WHOLE WORDS-MASTER.txt (Part A 1279 chat messages, Part B earlier record, and the appended t13xx messages), re-runs the coverage classes, then extracts EVERY AI-related or security-related message and maps it to a theme -> where step 2 implements and tests it. Read-only on the master. Writes ck/nomiss.json and AI-SECURITY-MESSAGES-STEP2.md."""
import re, json, os, sys, collections
W = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, W)
MASTER = "/workspace/legal/WORDS-MASTER.txt"; L = open(MASTER, errors="replace").read.split("\n")
iB = next(i for i, l in enumerate(L) if l.startswith("PART B — EARLIER")); iA0 = next(i for i, l in enumerate(L) if l.startswith("#0001"))
def blocks(lines, hdr):
    out = []; cur = None
    for l in lines:
        m = hdr.match(l)
        if m: cur = [m.group(1), l, []]; out.append(cur)
        elif cur is not None and not l.startswith("===="): cur[2].append(l)
    return [(a, b, "\n".join(c).strip) for a, b, c in out]
A = blocks(L[iA0:iB], re.compile(r"#(\d{4}) \[")); 
iBend = next((i for i in range(iB, len(L)) if re.match(r"\[, ", L[i])), len(L))
B = blocks(L[iB:iBend], re.compile(r"#(\d{4}) \[")); 
C = []                                         # appended t-messages after Part B
cur = None
for l in L[iBend:]:
    m = re.match(r"\[(?:Nov 19, 2026 [^,\]]*, )?(t\d+u|W2 card answer)[^\]]*\]|\[(t\d+u) [^\]]*\]|\[W2 card answer[^\]]*\]", l)
    if l.startswith("[") and m: cur = [(m.group(1) or m.group(2) or "W2"), l[:60], [l.split("]", 1)[1] if "]" in l else l]]; C.append(cur)
    elif cur is not None and l.strip: cur[2].append(l)
C = [(a, b, "\n".join(c).strip) for a, b, c in C]
LEX = json.load(open(W + "/coverage_lexicon.json")); cls = [(c, re.compile(c["re"], re.I)) for c in LEX["classes"]]; verbs = re.compile(LEX["ideaverbs"], re.I)
allm = [("A", a, t) for a, _, t in A] + [("B", a, t) for a, _, t in B] + [("C", a, t) for a, _, t in C]
FULL = {"AI-combine", "group2", "family", "lock", "software", "nuclear", "no-sim"}
hit = collections.defaultdict(lambda: collections.defaultdict(list)); unm = []
for src, mid, t in allm:
    got = [c["id"] for c, r in cls if r.search(t)]
    for g in got: hit[g][src].append(mid)
    if not got and len(t) > 25 and verbs.search(t): unm.append((src, mid, t.replace("\n", " ")[:160]))
rows = []; gaps = []
for c, _ in cls:
    h = hit[c["id"]]; n = sum(len(v) for v in h.values); rows.append(dict(id=c["id"], A=len(h["A"]), B=len(h["B"]), C=len(h["C"]), status=c["target"], where=c["where"]))
    if c["target"] not in FULL: gaps.append(dict(id=c["id"], n=n, status=c["target"], where=c["where"]))
# ---------------- AI / security message extraction
SEC = re.compile(r"parallel worlds?|compute power|separate compute|prob should have backups|sanitized dimension|entry points?|random number|the concept as well|apply in anyway|sandbox|safety box|safe box|temp (?:show |shadow )?cloud|shadow cloud|shadow|phantom|interceptor|maze|quarantin|\bdmz\b|honeypot|decoy|black ?hole|endless|malware|virus|hack|attack|secur|encrypt|\block\b|lock stack|tamper|vetted|scramble|erase|overwrit|escape|firewall|crypto|ransom|exploit|unhackable|\bkeys?\b.{0,20}(?:dmz|tooth|teeth|lock)|teeth|tooth|\bmarked\b|bad (?:stuff|things|code|ai)|malicious|syldrun|offline|air.?gap|hard drive|download drive", re.I)
AIW = re.compile(r"\bai\b|syldrun|software|chip|brain|lock|shadow|dmz|key", re.I)
THEMES = [
 ("worlds", r"parallel worlds?"), ("compute", r"compute power|separate compute|should have backups|backups"), ("update", r"sanitized dimension|updates? etcetera|upgrades?|entry points?"), ("rng", r"random number"), ("concept", r"the concept as well|apply in anyway"),
 ("nest", r"sandbox|safety box|safe box|box inside|temp (?:show |shadow )?cloud|shadow cloud|no escape|nested"), ("erase", r"erase|scramble|overwrit|rewritten|falsif|wiped|wipe"),
 ("core", r"endless|maze|puzzle|mirror ?house|dead end|bounce|black ?hole|infinite dimension|dimensions"), ("learn", r"learn from|adapt"),
 ("shadowcmd", r"shadow command|time out|timeout|infinite shadow|short rest|small timers?"), ("export", r"hard drive|download drive|humans can destroy|removed from the systems"),
 ("phantom", r"phantom"), ("marks", r"\bmarked\b|marking|mark everything"), ("gates", r"one way|gates|suck|pull"),
 ("vet", r"vetted|vet\b|temp show|temp shadow|launching all things first"), ("lockshadow", r"reroute shadows|rerouting|bouncing around"),
 ("intercept", r"interceptor"), ("filter", r"filter layers|redundancy"), ("quar", r"secure encrypted storage|dumped|quarantin"),
 ("dmz", r"\bdmz\b|teeth|tooth|keys? 🔑|two keys"), ("good", r"safe thru|good to keep going|letting anything safe|allow good"), ("pack", r"knows all math|math physics|other knowledge|needs to improve"),
 ("shadowcopy", r"shadow cop|shadow version|shadow brain|shadow layout"), ("lockstack", r"key and lock|clocks?\b|\bkeys?\b|cipher|enigma|translator|matcher|encas|gear|\bblock\b|\block"), ("games", r"checkers|chess|\bgo\b|mahjong|domino|connect 4|games"), ("matsafety", r"toxic|burns|flammab"), ("unhack", r"unhackable|hack|malicious|malware|virus|attack|bad (?:stuff|things|code|ai)|secur|crack|stolen|steal|encrypt"), ("syl", r"syldrun"), ("cards", r"card [a-z]\d|golden|weights|periodic|heat weight")]
TR = [(i, re.compile(r, re.I)) for i, r in THEMES]
sel = []; nomap = []
for src, mid, t in allm:
    inclass = False
    if SEC.search(t) or inclass:
        th = [i for i, r in TR if r.search(t)]
        sel.append(dict(src=src, id=mid, themes=th or (['noise (reviewed: not security)'] if re.search(r'hybrid|three sub brains|heat cool mats', t, re.I) else []), text=t.replace("\n", " ")[:150]))
        if not sel[-1]['themes']: nomap.append(sel[-1])
cnt = collections.Counter(x for s in sel for x in s["themes"])
json.dump(dict(parsed=dict(A=len(A), B=len(B), C=len(C)), classes=rows, gaps=gaps, unmapped=unm, n_sec=len(sel), theme_counts=dict(cnt), nomap=nomap, c_ids=[c[0] for c in C]), open(W + "/ck/nomiss.json", "w"), indent=1); os.chmod(W + "/ck/nomiss.json", 0o600)
md = ["# EVERY AI-RELATED OR SECURITY-RELATED MESSAGE FOUND IN THE MASTER (Part A, Part B, appended t13xx), mapped to a theme", "", f"Parsed: Part A {len(A)} messages, Part B {len(B)} earlier-record entries, appended {len(C)} t-messages. Matching messages: {len(sel)}. Themes per message can overlap.", "", "| Src | Id | Themes | Text (first 150 chars) |", "|---|---|---|---|"]
md += [f"| {s['src']} | {s['id']} | {', '.join(s['themes']) or '**NONE**'} | {s['text'].replace('|', '/')} |" for s in sel]
open(W + "/AI-SECURITY-MESSAGES-STEP2.md", "w").write("\n".join(md) + "\n"); os.chmod(W + "/AI-SECURITY-MESSAGES-STEP2.md", 0o600)
# coverage md (replaces the earlier Part-A-only one)
cm = ["# COVERAGE AUDIT (the words record -> model knob or sim) re-run 9:3x PM PT Nov 19 2026 for  on the FULL master", "", f"Parsed: Part A {len(A)}, Part B {len(B)}, appended t-messages {len(C)} (ids {', '.join(c[0] for c in C)}). The earlier audit read Part A only; this one reads all three.", "", "| Idea class | A | B | C | Status | Where covered |", "|---|---|---|---|---|---|"]
cm += [f"| {r['id']} | {r['A']} | {r['B']} | {r['C']} | {r['status']} | {r['where']} |" for r in rows]
cm += ["", "## Classes without a full model (gaps by status VSMS / earlier-screen)", "", "| Class | Messages | Status | Where |", "|---|---|---|---|"] + [f"| {g['id']} | {g['n']} | {g['status']} | {g['where']} |" for g in gaps]
cm += ["", f"## Idea-like messages that matched no class ({len(unm)})", "", "| Src | Id | Text |", "|---|---|---|"] + [f"| {a} | {b} | {c.replace('|', '/')} |" for a, b, c in unm]
open(W + "/COVERAGE-AUDIT-STEP2.md", "w").write("\n".join(cm) + "\n"); os.chmod(W + "/COVERAGE-AUDIT-STEP2.md", 0o600)
print("parsed", len(A), len(B), len(C), "| classes", len(rows), "gap classes", len(gaps), "unmapped idea-like", len(unm), "| AI/security msgs", len(sel), "no theme", len(nomap)); print(dict(cnt)); [print(" C:", c[0], c[2][:60].replace("\n", " ")) for c in C]
