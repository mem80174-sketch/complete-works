import json, os
W = os.path.dirname(os.path.abspath(__file__)); NP = "/workspace/legal/nuclear-private/step4-nuclear-2026-11-20"; CS = ("worst", "mid", "best")
d = json.load(open(W + "/ck/magnet_main.json")); R = d["res"]; D = list(dict.fromkeys(k.split("|")[0] for k in R))
def doc(title, extra):
    L = [f"# {title}\n", "The words (): \"\"\n", extra,
         "Stand-in model. A swarm of N marked threats tries to escape; counters (counter/temp/shadow bots) pull them in. Retention = share pulled in and force-teleported before they escape. Ties: marking at entry, the  prestage, per-item encasings (), multi-core destinations ().\n"]
    for N in (10, 100, 1000):
        L += [f"\n## Swarm of {N}: retention (w / m / b), mean lock-on time (mid, steps), counters, cost, escape-hazard multiplier from mark leakage (mid)\n", "| design | retention | lock-on steps (mid) | counters | cost | hazard x |", "|---|---|---|---|---|---|"]
        for k in D: L.append(f"| {k} | " + " / ".join(f"{R[f'{k}|{N}|{c}']['retention']*100:.0f}%" for c in CS) + f" | {R[f'{k}|{N}|mid']['mean_lock_t']:.1f} | {R[f'{k}|{N}|mid']['counters']} | {R[f'{k}|{N}|mid']['cost']:.1f} | {R[f'{k}|{N}|mid']['escape_hazard_x']:.2f} |")
    L += ["\n## Reading", "- An attracting mark helps a lot: counters that search by themselves keep only 5-22% of a 100-bot swarm; with a static mark 26-56%; with the mark bound into the per-item refreshed encasing (so the lock holds and the force-teleport works) about 95-97%; full design lock-on time falls from ~47-64 steps (searching) to ~4 steps.",
          "- RISK, as the owner would expect: a plain static mark can be cloned or stripped (spoofed locks waste counters) and its gradient leaks where the cores/exits are (escape hazard up by x1.1-1.5). The fix is a rotating RNG-keyed verified mark, the mark inside the encasing, an inward-only gradient plus decoy marks. Residual spoof/leak risk does not go to zero.",
          "- Most of the big jump comes from the force-teleport actually succeeding (encasing, ) rather than from the pull alone: marks find threats, encasings make them movable. Swarms of 1,000 need more counters (cheap temp/shadow counters help).", "- Residual: mark-issuing authority compromised, counters themselves spoofed or exhausted, a threat that never gets marked at entry (miss at the entry filter), and attacker-triggered decoy floods that drain counters.",
          f"- Tests passed: {sum(1 for a, b in d['tests'] if b)}/{len(d['tests'])}. All numbers are stand-ins."]
    return "\n".join(L) + "\n"
open(W + "/COUNTER-ATTRACTING-MARK-ALL-AI-2026-11-20.md", "w").write(doc("Counter agents with an attracting (magnet-like) mark (all AI)", ""))
open(NP + "/COUNTER-ATTRACTING-MARK-NUCLEAR-CONTROL-2026-11-20.md", "w").write(doc("Counter agents with an attracting mark on the PRIVATE nuclear control/AI layer (conceptual)", "\nPRIVATE, conceptual only. Same engine and stand-in numbers. Government-flagged items: flagged for lawyer, not modeled.\n"))
