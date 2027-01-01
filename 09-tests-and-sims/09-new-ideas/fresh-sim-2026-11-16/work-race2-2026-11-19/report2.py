import json, os, sys, glob
from lib2 import *
HERE = RHERE
import models2, nuc2
FS = H
def load(d, tag): 
    return {os.path.basename(f)[:-5]: json.load(open(f)) for f in glob.glob(os.path.join(HERE, d, "*.json"))}, json.load(open(os.path.join(HERE, tag)))
def _sl(v):
    if v == "aerographite": return "[sealed G2-2]"
    if v in ("radfilm", "vo2"): return "[sealed G2-4]"
    if v in SC: return "[sealed G2-3]"
    if v in ADD: return "[sealed G2-1]"
    return v
def kv(it, strs): return ", ".join("%s=%s" % (n, _sl(s)) for (n, _), s in zip(it["space"], strs))
def g(x, b): return ("%+.0f%%" % (100 * (x / b - 1))) if b and b > 1e-12 else "n/a (baseline infeasible)"
def f4(x): return "%.4g" % x
def tie(a, b): return abs(a - b) <= 1e-3 * max(abs(a), abs(b), 1e-12)
def tally(items, ck, chk, extra=):
    rows = []; T = dict(A=0, B=0, tieA=0, tieB=0)
    for iid in items:
        for case in CASES:
            c = ck[iid]["cases"][case]; a, b = c["A"]["J"], c["B"]["J"]
            if tie(a, b):
                w = "A" if c["A"]["steps"] <= c["B"]["steps"] else "B"; T["tie" + w] += 1; tag = "tie, fewer steps"
            else: w = "A" if a > b else "B"; T[w] += 1; tag = ""
            rows.append((iid, case, w, tag))
    for iid, case, a, b, sa, sb in extra:
        if tie(a, b): w = "A" if sa <= sb else "B"; T["tie" + w] += 1; tag = "tie, fewer steps"
        else: w = "A" if a > b else "B"; T[w] += 1; tag = ""
        rows.append((iid, case, w, tag))
    return rows, T
def item_md(it, o, r):
    s = ["### %s: %s" % (it["id"], it["label"]), "Unit: %s. Space: %s points. The baseline: %s." % (it["unit"], format(o["space_size"], ","), kv(it, o["base"]) + (" (" + it["baseline_note"] + ")" if it["baseline_note"] else "")), "",
         "| Case | Baseline | Lane A | Lane B | Winner (steps A / B) | Gain of winner | The-registry-only best | Brute-force true best |", "|---|---|---|---|---|---|---|---|"]
    for case in CASES:
        c = o["cases"][case]; x = r[case]; wj = max(c["A"]["J"], c["B"]["J"]); w = ("A" if c["A"]["steps"] <= c["B"]["steps"] else "B") if tie(c["A"]["J"], c["B"]["J"]) else ("A" if c["A"]["J"] > c["B"]["J"] else "B")
        s.append("| %s | %s | %s | %s | %s %s (%d / %d) | %s | %s (%s) | %s |" % (case, f4(c["base_J"]), f4(c["A"]["J"]), f4(c["B"]["J"]), "🏆" + w, "(tie)" if tie(c["A"]["J"], c["B"]["J"]) else "", c["A"]["steps"], c["B"]["steps"], g(wj, c["base_J"]), f4(x["his_only_J"]), g(x["his_only_J"], c["base_J"]), f4(x["brute_J"])))
    s.append(""); s.append("Winning settings (middle case): " + kv(it, r["middle"]["winner_pt"]) + ("  (uses a race-2 library addition: see sealed file, choice list)" if r["middle"]["needs_added"] else ""))
    s.append("Winning settings (worst case): " + kv(it, r["worst"]["winner_pt"]) + ". Best case: " + kv(it, r["best"]["winner_pt"]) + ".")
    if r["middle"]["needs_added"]: s.append("The-registry-only settings (middle): " + kv(it, r["middle"]["his_only_pt"]) + ".")
    mc = r.get("_mc"); 
    if mc: s.append("Checks: determinism rerun %s; brute force confirms lanes %s (worst lane regret A %.2f%% / B %.2f%%); physics assertions %s; Monte Carlo (300 draws): winner >= baseline in %d%%, median gain %+.0f%%, 5th-percentile gain %+.0f%%." % ("identical" if r["_deterministic"] else "DIFFERENT", "never beat the true optimum" if all(r[c]["brute_ok"] for c in CASES) else "EXCEEDED brute force (bug)", 100 * max(r[c]["regret_A"] for c in CASES), 100 * max(r[c]["regret_B"] for c in CASES), "all pass" if all(r[c]["physics_ok"] for c in CASES) else "FAIL", 100 * mc["p_winner_ge_baseline"], 100 * mc["median_gain"], 100 * mc["p5_gain"]))
    if "_sim" in r["middle"]: s.append("Time-stepped sim: " + "; ".join("%s: %s" % (c, {k: (round(v, 3) if isinstance(v, float) else v) for k, v in r[c]["_sim"].items}) for c in CASES) + ".")
    s.append(""); return "\n".join(s)
def tally_md(rows, T, label):
    tot = sum(T.values)
    s = ["| 🏆 tally (%s) | Lane A (the software method) | Lane B (usual methods) |" % label, "|---|---|---|", "| Decisive wins (better figure of merit by more than 0.1%%) | %d | %d |" % (T["A"], T["B"]), "| Ties within 0.1%% (awarded to fewer evaluations) | %d | %d |" % (T["tieA"], T["tieB"]), "| Total races (item x worst/middle/best) | %d | |" % tot, "| Total incl. ties | %d | %d |" % (T["A"] + T["tieA"], T["B"] + T["tieB"]), ""]
    s.append("| Item | worst | middle | best |"); s.append("|---|---|---|---|")
    by = {}
    for iid, case, w, tg in rows: by.setdefault(iid, {})[case] = "🏆" + w + (" (tie)" if tg else "")
    for iid, d in by.items: s.append("| %s | %s | %s | %s |" % (iid, d["worst"], d["middle"], d["best"]))
    return "\n".join(s) + "\n"
def learn_md:
    s = ["| Case | Run | Lookups | Hops (speed, lower is faster) | Hops per lookup | Failed lookups (accuracy) | Attempts per lookup | Keys prewarmed from learning | Modeled power (hops x 1 link-hop unit) |", "|---|---|---|---|---|---|---|---|---|"]; sums = []
    for c in CASES:
        name = {"middle": "middle", "worst": "worst", "best": "best"}[c]
        L = [json.loads(l) for l in open("/workspace/legal/10-software-code/learned/group2-%s.log" % name) if l.startswith("{")]
        for r in L: s.append("| %s | %d | %d | %d | %.3f | %d | %.4f | %d | %d |" % (c, r["seed"], r["lookups"], r["hops"], r["hops"] / r["lookups"], r["failed_lookups"], r["attempts"] / r["lookups"], r["prewarmed"], r["hops"]))
        a, b = L[0], L[-1]; sums.append("%s: speed (hops per lookup) %.3f to %.3f (%+.1f%%), accuracy (failed lookups) %d to %d, attempts per lookup %.4f to %.4f, modeled power %d to %d hop-units (%+.1f%%)." % (c, a["hops"] / a["lookups"], b["hops"] / b["lookups"], 100 * (b["hops"] / a["hops"] - 1), a["failed_lookups"], b["failed_lookups"], a["attempts"] / a["lookups"], b["attempts"] / b["lookups"], a["hops"], b["hops"], 100 * (b["hops"] / a["hops"] - 1)))
    return "\n".join(s), sums
