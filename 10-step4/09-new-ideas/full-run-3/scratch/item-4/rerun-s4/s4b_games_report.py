import json, os
W = os.path.dirname(os.path.abspath(__file__)); d = json.load(open(W + "/ck/games.json")); T = d["table"]; V = d["value"]; R = d["real"]
def cls(k):
    r = R["worst"][k], R["mid"][k], R["best"][k]
    if all(r): return "REAL VALUE (all attacker strengths)"
    if r[1] and r[2]: return "real vs generic/naive attackers only"
    if r[2]: return "real vs naive attackers only"
    return "JUST COST (attacker effort ~ defender cost)"
rows = sorted(T, key=lambda k: -V["mid"][k]); L = []
for k in rows: L.append(f"| {k}{'' if k in d['the'] and '(the' not in k else ''} | {'measured' if T[k]['measured'] else 'stand-in'} | {T[k]['gen']:.3g} | {T[k]['naive']:.3g} | {T[k]['smart']:.3g} | {V['worst'][k]:.3g} / {V['mid'][k]:.3g} / {V['best'][k]:.3g} | {cls(k)} |")
A = d["adaptive"]; t = sum(1 for a, b in d["tests"] if b)
txt = f"""# More games / puzzle mechanics as decoys, traps and learning challenges (project )

The words: "". Already the: checkers, chess, go, mahjong, dominoes, connect-four, puzzle pieces where only certain pieces connect, mazes/DOS-like games, mirror-houses, dead ends, bounce-backs. Added here: reversi/othello, backgammon, shogi, xiangqi, nim, sliding puzzles, sudoku, nonograms, mazes of mazes, labyrinths with teleports, card/bluffing, tower of hanoi, constraint/matching, procedurally generated endless levels, adaptive adversarial traps. Generic puzzle logic only, no exploit code.

## How it is measured
- MEASURED rows: I actually generated instances and counted nodes expanded by a naive solver and by a smarter one (heuristic / propagation / closed form) vs the defender cost to generate (and verify) the instance. STAND-IN rows: assumed effort numbers (not measured), so treat them as indicative only.
- Value = attacker effort per unit of defender cost. Cases: worst = attacker has the smart solver, mid = geometric mean, best = naive attacker.

## (a) Decoy value (sorted by mid-case value; value worst / mid / best)
| game | basis | defender cost | attacker naive | attacker smart | value w / m / b | verdict |
|---|---|---|---|---|---|---|
{chr(10).join(L)}

## Adaptive trap (difficulty follows the attacker), stand-in
Static instance: attacker time {A['worst']['static_time']:.0f} / {A['mid']['static_time']:.0f} / {A['best']['static_time']:.0f} steps (worst/mid/best). Adaptive: {A['worst']['adaptive_time']:.0f} / {A['mid']['adaptive_time']:.0f} / {A['best']['adaptive_time']:.0f} steps at about {A['mid']['defender_cost_ratio']:.0f}x the defender cost: the adaptive trap is the strongest time-waster per unit cost, because a fast attacker cannot just out-compute a fixed instance.

## (b) Learning challenges for the observers/brains (stand-in)
Skills trained: {', '.join(d['skills'])}. Greedy cheapest set that covers all six skills: {', '.join(d['learn_order'])} (coverage {min(d['learn_cov']):.1f} on every skill). Adding the rest gives no new skills, only more cost, so for training use a small diverse set; use the larger set for decoys.

## What adds real value vs just cost
- REAL VALUE: tower of hanoi (the attacker must submit every move no matter how smart its solver; defender verifies by sampling), procedurally generated endless levels, adaptive adversarial traps, the big strategy games (chess/go/shogi/xiangqi: huge effort, but these effort numbers are stand-ins), card/bluffing (opponent modelling), constraint/matching, mirror-house/dead-end/bounce-back, nested mazes only when combined with bounce-backs/gates.
- JUST COST: a plain maze, even a maze of mazes (measured: a smart attacker walks it in about the defender's own generation cost), nim (closed form, one operation), sudoku with constraint propagation (measured 17 vs 41,000 nodes), sliding puzzles with a good heuristic. They are only useful against naive attackers, so use them as cheap filler layers, not as the main wall.
- Honest limit: all decoy values assume the attacker cannot tell a decoy from real progress; mirror-house/dead-end/bounce-back and the endless depth (see PRESTAGE-AND-DEPTH report) are what keep that illusion up.

Tests passed: {t}/{len(d['tests'])}.
"""
open(W + "/MORE-GAMES-PUZZLES-DECOYS-2026-11-20.md", "w").write(txt); print("ok")
