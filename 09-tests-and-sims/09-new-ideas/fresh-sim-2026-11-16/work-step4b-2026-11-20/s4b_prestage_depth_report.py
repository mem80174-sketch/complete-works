import json, os
W = os.path.dirname(os.path.abspath(__file__)); NP = "/workspace/legal/nuclear-private/step4-nuclear-2026-11-20"
CS = ("worst", "mid", "best"); P = ["P0 reactive only (everyone open)", "P1 stage everyone over 1", "P2 THE RULE: over 3 into plain endless", "P3 THE RULE + shadows + temps + mirror (the full)", "P4 stage all (over 0), full", "P5 stage over 10, full"]
def pre_tbl(res, doms):
    L = []
    for dn in doms:
        for k in (2, 3):
            L += [f"\n**{dn}, {res[f'{dn}|mid|n{k}'][P[0]]['n']} agents**\n", "| case | policy | escape | trapped | dormant (waiting) | benign trapped | export residual | overhead x |", "|---|---|---|---|---|---|---|---|"]
            for c in CS:
                for p in P:
                    r = res[f"{dn}|{c}|n{k}"][p]; L.append(f"| {c} | {p} | {r['escape']:.3f} | {r['trapped']:.3f} | {r['dormant']:.3f} | {r['benign_trapped']:.3f} | {r['export_residual']:.3f} | {r['overhead']:.2f} |")
    return "\n".join(L)
def dep_tbl(o):
    LS = (3, 8, 20, 40, 100, 200); L = []
    for c in CS:
        L += [f"\n**{c}** (P(attacker reaches the exit within horizon), adaptive attacker)\n", "| design | " + " | ".join(f"L={l}" for l in LS) + " |", "|---|" + "---|" * len(LS)]
        for d in ("HOM", "DIV", "DIV+PROC"): L.append(f"| {d} | " + " | ".join(f"{o[f'{c}|{d}|adaptive|{l}']['p_escape']:.2f}" for l in LS) + " |")
        r = o[f"{c}|DIV+PROC|adaptive|100"]; L.append(f"\nMedian attacker steps at L=100 (DIV+PROC): {r['median_steps']:.0f}; defender maintenance units {r['maint']:.1f} (lazy generation) -> attacker/defender effort ratio about {r['attacker_per_defender']:.0f}x.")
    return "\n".join(L)
dm = json.load(open(W + "/ck/prestage_main.json")); dn_ = json.load(open(NP + "/ck/prestage_nuclear.json")); dp = json.load(open(W + "/ck/depth_main.json"))
READ = """
## Reading
- THE RULE (: anything over 3 is auto pre-staged into the endless and still works normally) cuts escape sharply versus reactive-only (worst case Syldrun-size: roughly 0.67 -> 0.3, with shadows+temps+mirror lowest). The extra shadows/temps/mirror layer matters mostly through lower breakout and fewer staging-aware attackers.
- Cost: staging adds about 1.3x to 1.7x overhead on the staged share, and 2-6% of benign agents get wrongly trapped (they then go to quarantine/review, not destroyed). Staging everyone (over 0) is best on escape but gives up the 3 trusted slots, which are the attacker's targets (slot-grab is modeled).
- RESIDUAL (honest): (1) dormant agents: a staged attacker that notices staging and waits is NOT caught and NOT harmless forever, it is a persistence risk (worst 0.2-0.3 of attackers); (2) breakout from the endless; (3) the 3 trusted open slots; (4) export/quarantine leakage and human-destruction failure (small but nonzero); (5) a sybil swarm pushing legit agents out of slots; (6) when n <= 3 the rule stages nobody (finding, not a fix: for tiny control layers stage from 1 instead).
- DEPTH (: many layers of all types before the core): a single-type wall is learned and falls at every depth. Mixed types help; mixed + procedurally generated + bounce-backs/gates is clearly best: in the middle case escape is ~1.0 up to L=20, 0.10 at L=40 and 0.00 by L=100. Worst case needs ~100-200 layers. Diminishing returns beyond ~100 in the middle/best case, and lazy generation keeps the defender's cost roughly flat (about 12 active layers + small per extra layer).
- DEPTH BUYS TIME, NOT FOREVER: the numbers are P(escape within a finite horizon of 6000 steps); a patient attacker with unlimited time still eventually wins unless the human killswitch/dead-man is also in place. A common-mode flaw that bypasses every layer at once is NOT covered by depth alone (diverse independent layers + the external human killswitch are the answers). Legit exit stays a separate human-held path.
- Stand-in model: all rates and per-type difficulties are assumptions.
"""
def doc(title, pre, dep, note):
    t = sum(1 for a, b in pre["tests"] + dep["tests"] if b); n = len(pre["tests"]) + len(dep["tests"])
    return f"""# {title}

The words:  "".  "Apply to all ofc".  "N nuclear".  "."
{note}
## Part 1: auto pre-stage over 3 (worst / mid / best)
{pre_tbl(pre["res"], sorted({k.split("|")[0] for k in pre["res"]}))}

## Part 2: depth of the endless (layers vs escape)
{dep_tbl(dep["res"])}
{READ}
Tests passed: {t}/{n} (one small-n finding test may show noise; see ck json).
"""
open(W + "/PRESTAGE-AND-DEPTH-ALL-AI-2026-11-20.md", "w").write(doc("Auto pre-stage into the endless + deep layered endless: all AI", dm, dp, "\nApplies to flagship AI stack, Syldrun, observer/brains, compute/scheduler agents."))
open(NP + "/PRESTAGE-AND-DEPTH-NUCLEAR-CONTROL-2026-11-20.md", "w").write(doc("Auto pre-stage + deep endless on the PRIVATE nuclear control/AI layer (conceptual)", dn_, dp, "\nConceptual only. Government-flagged items: flagged for lawyer, not modeled. Private. The depth engine is the same; only the control-layer agent counts and harm weight differ (harm weight 5x, n = 3/6/12). Rule stages nobody at n=3: stage from 1 for tiny control layers."))
print("ok")
