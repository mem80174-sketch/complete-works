#!/usr/bin/env python3
"""COMPLETENESS GATE (project : make sure 'missing / forgotten' does not keep happening). Re-runnable. Re-reads the whole master, re-runs the audit and FAILS (exit 1) if:
 G1 any idea-like message since day one matches no class AND has no classification in gen_s4_b.UNM;
 G2 any appended t-message (t13xx / t14xx) has neither a curated audit row nor a class match;
 G3 any idea class lacks a target or a 'where';
 G4 any class marked partial / VSMS / earlier-screen is not listed as an honest gap;
 G5 the newest message in the master has a row (nothing newer than the audit).
Run it again whenever new messages are appended to the master. Keyword triage is first-pass: the gate cannot see an idea phrased with no keyword; the 'idea-like' filter and the classified unmapped list are the human-review net."""
import os, sys, json, re, subprocess
W = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, W)
subprocess.run([sys.executable, W + "/s4_nomiss.py"], capture_output=True, cwd=W)
import gen_s4_b as B
d = json.load(open(W + "/ck/nomiss4.json")); lex = json.load(open(W + "/coverage_lexicon_s4.json")); res = []
def chk(i, name, ok, detail=""): res.append((i, name, bool(ok), detail)); print(("PASS " if ok else "FAIL "), i, name, str(detail)[:200])
un = []
for src, mid, t in d["unmapped"]:
    key = f"{src}{mid}" if src != "C" else f"C-{mid}"
    if key not in B.UNM: un.append(key)
chk("G1", f"every idea-like message since day one is mapped to a class or classified ({len(d['unmapped'])} classified, {sum(r['A'] > 0 or r['B'] > 0 or r['C'] > 0 for r in d['classes'])} classes in use)", not un, un[:10])
cs = d["c_ids"]; cls = {c["id"] for c in lex["classes"]}
M = open("/workspace/legal/WORDS-MASTER.txt", errors="replace").read()
miss = []
for tid in cs:
    if not re.match(r"t\d{4}u$", tid): continue
    n = int(tid[1:5])
    if n < 1388: continue                                        # earlier messages: covered by the class table (audited in loop 2 / step 2 and again here)
    if tid not in B.CURATED: miss.append(tid)
_n = len([t for t in cs if re.match(r"t\d{4}u$", t) and int(t[1:5]) >= 1388])
chk("G2", "every appended t-message from  on has an audit row (%d messages)" % _n, not miss, miss)
bad = [c["id"] for c in lex["classes"] if not c.get("target") or not c.get("where")]
chk("G3", f"every idea class has a target and a 'where' ({len(lex['classes'])} classes)", not bad, bad)
partial = {c["id"] for c in lex["classes"] if c["target"] in ("step4-partial", "VSMS", "earlier-screen", "V2", "excluded-safety")}; gl = {g["id"] for g in d["gaps"]}
chk("G4", "every partial class is listed as an honest gap", partial <= gl, partial - gl)
last = max(int(t[1:5]) for t in cs if re.match(r"t\d{4}u$", t)); allt = [int(x) for x in re.findall(r"\bt(\d{4})u\b", M)]
chk("G5", "nothing newer than the audit rows (newest in master t%du; newest curated row t%du)" % (max(allt), max(int(k[1:5]) for k in B.CURATED if re.match(r"t\d{4}u$", k))), max(allt) <= max(int(k[1:5]) for k in B.CURATED if re.match(r"t\d{4}u$", k)), "")
json.dump(dict(res=res, newest=max(allt)), open(W + "/ck/gate.json", "w"), indent=1, default=str); os.chmod(W + "/ck/gate.json", 0o600)
print(sum(1 for r in res if r[2]), "/", len(res), "pass"); sys.exit(0 if all(r[2] for r in res) else 1)
