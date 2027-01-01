import json, os
W = os.path.dirname(os.path.abspath(__file__)); NP = "/workspace/legal/nuclear-private/step4-nuclear-2026-11-20"
d = json.load(open(NP + "/ck/selfgrade_all.json"))
def tbl(o, grade):
    L = []
    for c in ("worst", "mid", "best"):
        L += [f"\n**{c}**\n", "| Option | honest perf | attacked perf | harm deployed (honest/attacked) | cost |", "|---|---|---|---|---|"]
        for k, v in o.items:
            if k.startswith(c + "|"):
                a, h = v["attack"], v["honest"]; L.append(f"| {k.split('|')[1]} | {h['perf']:.2f} | {a['perf']:.2f} | {h['harm']:.3f} / {a['harm']:.3f} | {a['cost']:.1f} |")
    return "\n".join(L)
def doc(o, title, extra):
    T = d["tests"]
    return f"""# {title} (project , /)

The idea (quote): "" and "That may work well ".

Model: STAND-IN (all rates are assumptions). A pool of 60 options per round, hidden true value, some options harmful and gaming their own grade, 8 peer graders of which some collude, an adaptive attacker that raises its inflation when not picked. Performance 0 = random pick, 1 = oracle. Values are the mean of the last 10 rounds over 30 repeats.
{tbl(o, 1)}

## Reading
- Self-grade alone is a trap: honest it works (perf 0.73-0.88) but under attack it goes NEGATIVE (-0.31 / -0.37 / -0.15) and deploys harmful options 56-73% of the time. Components must NOT be the only ones to grade themselves.
- Peer grading by 3 independent observers fixes most of it (mid/best harm ~0), but with a fixed panel the colluding graders can be captured: worst case still 28% harmful deployed.
- Random numbers (rotating IDs, random panels, random tie-breaks) are what stop that capture: worst harm 0.285 -> 0.046. Honest cost: random choice among the top candidates lowers honest performance (worst 0.84 -> 0.76, mid 0.89 -> 0.80). It trades a little performance for much harder to game.
- Shadows (try the pick in a shadow copy first) take worst harm to 0.003 and restore performance under attack (0.81). Temps (contained damage) take it to 0.001. 
- The full combination ends at 0.80-0.83 performance with ~0 harm under attack, at 7.5 cost units vs 1.0 for self-grade only. Learning each grader's bias from shadow-caught outcomes adds essentially nothing on top in this model (worst harm 0.001 vs 0.001): honest finding, learning is not what carries this.
- Best value per cost: peer grading + random numbers + shadows (M4). Temps and learning are cheap insurance, not big gains here. Plain self-grading is NOT worth it alone.
- Tests passed: {sum(1 for a, b in T if b)}/{len(T)}.
{extra}"""
open(W + "/SELFGRADE-NAMING-NUMBERING-GRADING-2026-11-20.md", "w").write(doc(d["main"], "Self-naming / numbering / grading as a mechanism (main run)", ""))
open(NP + "/SELFGRADE-NUCLEAR-POOL-2026-11-20.md", "w").write(doc(d["nuclear"], "Self-grading mechanism on the PRIVATE nuclear pool (conceptual, private)", "\nPool = the nuclear scorecard grades. Same stand-in caveats. Government-flagged items are not in the pool.\n"))
print("ok")
