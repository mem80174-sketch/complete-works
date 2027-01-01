import json, os, math, datetime
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); W = os.path.dirname(HERE); CS = ("worst", "mid", "best"); SIZES = [10, 100, 1000, 10000, 100000, 1000000]
G = json.load(open(HERE + "/SWARM-GRID.json")); KN = json.load(open(HERE + "/SWARM-KNOBS.json")); VA = json.load(open(HERE + "/SWARM-ITEMVARIANTS.json")); HW = json.load(open(W + "/ck/swarm_hw_results.json"))
now = datetime.datetime.now.strftime("%Y-%m-%d %H:%M (America/Los_Angeles)")
RUNG = ["K0", "K1", "K2", "K3", "K4", "K5", "K6", "K7", "K8", "K9"]
def rows(case, N, rd="last", ps=4):
    k = f"{case}|{N}|sketch{1 if N > 20000 else 0}"; r = G[k]["res"]; last = max(int(x.split(".")[0]) for x in r); rr = last if rd == "last" else rd; return {n[:2]: v for n, v in r[f"{rr}.{ps}"].items}, last
def rungname: 
    r = G["mid|1000|sketch0"]["res"]["0.4"]; return {n[:2]: n for n in r}
RN = rungname
def cell(x): return f"{x['catch']*100:.0f}% / {x['fpr']*100:.1f}%"
L = [f"# SYLDRUN AND ALL the AI: BOT-SWARM THREAT FAMILY (step 4b), {now}", "",
 "project : \".\" : \"\". : Syldrun is the flagship (the words: \"\").", "",
 "**Honest framing, read first.** Generic public threat descriptions only, inert synthetic data, no attack tooling. REAL: the per-item scores come from the actual step-4b brains (main brain + 3 sub observers) scored on real benign text lines. STAND-IN (assumed, A): the whole account / timing / graph / template population and every swarm parameter (how well mimicked, how synchronised, how many identities are shared). So the *shape* of the findings (per-item brains alone are blind to swarms; correlation features are what catches them; a well-disguised adaptive swarm still wins) is meaningful, the exact percentages are not a measurement of real attackers. Benign calibration is on a different seed with legit flash crowds and legit copy-paste (never cheat); test flash crowds are bigger than in calibration in the worst case, so test false alarms sit above the 1% target.", "",
 "Swarm family modelled: many coordinated accounts each below the single-item threshold; sybil identities (shared infrastructure, same-age cohorts); coordinated timing bursts; distributed slow drip; adaptive swarm (weakens its own signals each round, at a throughput cost); mixed human+bot (hand-written, hand-timed accounts); harmful task split into innocent-looking pieces (joined per target). Sizes 10 to 1M (above 20k accounts: 20k-account shards, with and without a global sketch of cluster counts across shards).", "",
 "Ladder (each rung adds to the one before): " + "; ".join(RN[k] for k in RUNG[:7]) + "; " + [n for n in G["mid|1000|sketch0"]["res"]["0.4"] if n.startswith("K7")][0] + " (parallel worlds branch off K6); " + RN["K8"] + "; " + RN["K9"] + ".", ""]
for ad, rd in (("NON-ADAPTIVE swarm (round 0, after 5 learning passes)", 0), ("ADAPTIVE swarm (after its last adaptation round: worst 4, mid 3, best 1 rounds)", "last")):
    L += [f"## Catch of bot accounts / false alarms on benign accounts, {ad}", ""]
    for case in CS:
        L += [f"**{case}**", "", "| Swarm size | " + " | ".join(k for k in RUNG) + " |", "|---|" + "---|" * len(RUNG)]
        for N in SIZES:
            r, last = rows(case, N, rd); L.append(f"| {N:,} | " + " | ".join(cell(r[k]) for k in RUNG) + " |")
        L.append("")
L += ["K0 is the existing stack (content brains + 3 sub observers, per item). Sizes above 20,000 use the global sketch row (counts shared across shards); without it each 20,000-account shard behaves like the 20,000 row.", ""]
# learning curve
L += ["## Observer multi-pass learning on swarms (template memory, K6 rung), non-adaptive swarm", "", "| Case | Swarm size | pass 0 | pass 1 | pass 2 | pass 3 | pass 4 |", "|---|---|---|---|---|---|---|"]
for case in CS:
    for N in (100, 1000, 10000):
        r = G[f"{case}|{N}|sketch0"]["res"]; L.append(f"| {case} | {N:,} | " + " | ".join(f"{[v for n, v in r[f'0.{p}'].items if n.startswith('K6')][0]['catch']*100:.0f}%" for p in range(5)) + " |")
L += ["", "Memory admits a template only when >= 3 flagged accounts on >= 3 distinct identities used it (poisoning guard). It helps only when the swarm reuses templates (reuse 20/50/80% worst/mid/best); a swarm that rewrites everything each round gets no benefit, and the first pass is always blind.", ""]
# knobs
L += ["## All knobs: parallel worlds (K diverse worlds, any-of at the same joint 1% calibration), compute cap (deep correlation features on a random share of accounts), non-adaptive then one adaptation round", "", "| Case | Size | K worlds | compute share | catch (round 0) | false alarms | catch (adapted 1 round) | cost units/item |", "|---|---|---|---|---|---|---|---|"]
for case in CS:
    for N in (5000, 100000):
        for K in (1, 3, 5):
            for fr in (1.0, .3, .1):
                r = KN[f"{case}|{N}|K{K}|f{fr}"]; a = [v for n, v in r["0.2"].items if n.startswith("K7")][0]; b = [v for n, v in r["1.2"].items if n.startswith("K7")][0]
                L.append(f"| {case} | {N:,} | {K} | {fr*100:.0f}% | {a['catch']*100:.0f}% | {a['fpr']*100:.1f}% | {b['catch']*100:.0f}% | {a['cost']:.2f} |")
L += ["", "Reading: parallel worlds (K = 3 or 5) mainly cut false alarms (mid, 5,000 accounts: 3.6% down to 0.7-2.5%) at about the same catch, and they do not stop the erosion from an adaptive swarm; the compute cap behaves close to linearly (deep features on 30% / 10% of accounts catch about 30% / 10% of what 100% does). The sharper lever is where the compute is spent (accounts already grey on cheap features), listed as extra work.", ""]
# item variants
L += ["## Sub-observers and the main observer on swarm items (N = 5,000, K0 existing stack only)", "", "| Items scored by | worst | mid | best |", "|---|---|---|---|"]
for var in ("main", "main+obs", "main+obs+3 subs"):
    L.append(f"| {var} | " + " | ".join(cell([v for n, v in VA[f'{var}|{c}']['0.4'].items if n.startswith('K0')][0]) for c in CS) + " |")
L += ["", "Sub-observers do not rescue the per-item view here: each swarm item is drawn so that it looks like a normal line (that is the threat), so extra per-item brains add almost nothing. Cross-account evidence is what changes the answer.", ""]
# cost
COST = dict(item=1.6, rate=.02, sync=.05, sim=.08, infra=.06, cohort=.03, target=.06, asm=.15, mem=.03)
L += ["## Compute cost vs swarm size (units per item; one unit = scoring one item with the main brain only)", "", "| Rung | units per item | total for 10k | for 1M accounts (x ~3 items, 50 shards) |", "|---|---|---|---|"]
r0 = G["mid|1000|sketch0"]["res"]["0.4"]
for k in RUNG:
    c = [v for n, v in r0.items if n.startswith(k)][0]["cost"]; L.append(f"| {k} | {c:.2f} | {c*1e4*3:,.0f} | {c*1e6*3:,.0f} |")
L += ["", "Correlation features are cheap per item (hashing, counting) next to the brains, but they need a shared counting layer across shards; the sketch is what lets 1M-account swarms be seen at all.", ""]
# counter swarm
L += ["## Counter-swarm: how much attacker work survives, and the endless-core / maze tarpit (the Y12)", "", "Attacker useful work = (1 - catch) x throughput left after its own adaptation (each adaptation round costs it 30% rate). Tarpit (A): flagged accounts are rerouted into the temp-cloud / maze / endless core and each of their requests costs the attacker 6x its time (the K_MAZE m = 6), so wasted attacker effort = 1 + catch x 5 relative to normal.", "", "| Case | Size | K0 attacker useful work | K9 attacker useful work | K9 attacker effort wasted by tarpit |", "|---|---|---|---|---|"]
for case in CS:
    for N in (1000, 10000, 100000):
        r, last = rows(case, N, "last"); rate = (0.7 ** last); L.append(f"| {case} | {N:,} | {(1-r['K0']['catch'])*rate*100:.0f}% | {(1-r['K9']['catch'])*rate*100:.0f}% | x{1 + r['K9']['catch']*5:.1f} |")
L += [""]
# hardware
L += ["## Swarm load on the AI hardware and brains (): availability, energy, heat, and a Syldrun gate in front", "", "Fluid model, 600 s, stand-in coefficients (A): request flood, many-small-request starvation (a small request costs 25% of a standard one plus per-target overhead), coordinated bursts (duty 10/30/100% worst/mid/best), cache/memory thrash (service slows with random-key pressure), thermal throttling above the limit. Gate variants: none; public per-address rate limiter; Syldrun existing (content + observers); Syldrun full (swarm correlation); Syldrun full on its own separate safety compute (). Gate catch / false block come from the swarm sim above (adaptive-swarm final round, conservative); detection delay 180 / 60 / 20 s. 'the' = the thermal, optical-memory, pulsed and heat-store parameters (assumed modest advantages, not measured).", ""]
GN = ["none", "ratelimit", "syl existing (content + observers only)", "syl full (swarm correlation)", "syl full, separate safety compute ()"]
for case in ("mid", "worst"):
    L += [f"### {case}: legit availability % / energy vs nominal / peak heat (1.0 = limit)", "", "| Target | build | swarm | " + " | ".join(GN) + " |", "|---|---|---|" + "---|" * len(GN)]
    for tn in sorted({k.split("|")[0] for k in HW}):
        for which in ("the", "public"):
            for N in (1000, 100000, 1000000):
                L.append(f"| {tn} | {which} | {N:,} | " + " | ".join("{:.0f}% / {:.2f} / {:.2f}".format(HW[f'{tn}|{which}|{case}|{N}|{g}']['avail'] * 100, HW[f'{tn}|{which}|{case}|{N}|{g}']['energy'], HW[f'{tn}|{which}|{case}|{N}|{g}']['thmax']) for g in GN) + " |")
    L.append("")
open(HERE + "/_swarm_body.md", "w").write("\n".join(L)); print(len(L))
