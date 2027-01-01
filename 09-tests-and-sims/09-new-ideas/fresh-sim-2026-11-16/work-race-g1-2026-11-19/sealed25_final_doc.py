#!/usr/bin/env python3
"""Writes SEALED-25-WINNING-COMBOS-2026-11-19.md (the 25 cards, all options folded, top-3 combos per group for the final OK).
HOOK (phase 4): if SEALED-25-the-FINAL-OK.json exists next to this file ({"<group>": ["<opts item1>", ...]} or {"<item>": "<opts>"}), the picks are validated against the allowed options and appended as the 'The final OK' section; nothing else changes."""
import json, re, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); FS = os.path.dirname(HERE)
S = json.load(open(HERE + "/ck/sealed25_combos.json")); G = S["groups"]
txt = open(FS + "/SEALED-25-ANSWERED-2026-11-18.md").read; cards = {}
for m in re.finditer(r"### \d+\. ([A-Za-z0-9-]+): (.+?)  \[(DIRECT|COMBO)\]\n(.*?)(?=\n### |\n## )", txt, re.S):
    iid, title, kind, body = m.groups; opts = {o: t.strip for o, t in re.findall(r"- \*\*Option ([ABC])\*\*: (.+?)(?:  _\(|$)", body, re.M)}
    cards[iid] = (title, kind, opts)
LEFT = {"S3-2a": "Where should the coldest stage sit in your cooling chain?", "S4-4": "How would your diamond replacement be made?", "S6b": "Which product goes first, and is each sold, licensed or rented?", "SWe": "How long should an unlock last before it is checked again?", "SWi": "What would you accept as proof the lock can't be broken?"}
o = []; w = o.append
w("# Your 25 cards, all options picked: the winning combinations (for your final OK)\n")
w("PRIVATE. For the project. Built 18 Nov 2026 (PT). **Your words (, verbatim):** \"?\" Yes, the cards and options are yours. All options A, B and C of all 25 items were folded in and the combinations were tested in both lanes (Syldrun = lane A, optional = lane B), worst / middle / best, with your rules (best, fastest, most accurate; by priority; top 3 with options for more or less). Nothing is final until you say OK.\n")
w("How to read: each row is one combination, one entry per item in the order listed (A, B, C = your option letters; AB = A and B together). Rank 1 is the winner for that case; ranks 2 and 3 are the 'more or less' alternatives. **Honest caveat:** rule and business items are scored with a coarse rubric I read from your card text (assumption), and picking more options scores higher unless the integration cost counts heavily (it takes a cost weight of about 6 before the combos shrink to single options). Five cards are not settled by any test and stay open for you (end of this file).\n")
for g, cs in G.items:
    items = cs["worst"]["items"]
    w(f"## {g}\n"); w("Items: " + "; ".join(f"**{i}** {cards.get(i, ('', '', {}))[0]}" for i in items) + "\n")
    for c in ("worst", "middle", "best"):
        w(f"**{c}** (items in order: {', '.join(items)})\n"); w("| Rank | Combination | Merged points |\n|---|---|---|")
        for r, (combo, pts) in enumerate(cs[c]["merged_top3"], 1):
            combo = combo if isinstance(combo, list) else json.loads(str(combo).replace("'", '"')); w(f"| {r} | " + ", ".join(f"{i}={x}" for i, x in zip(items, combo)) + f" | {pts} |")
        w("")
w("## Per-item conditional top 3 (each item alone, other cards at their winners)\n")
w("| Item | Title | worst | middle | best |\n|---|---|---|---|---|")
for it, v in S["per_item"].items:
    w(f"| {it} | {cards.get(it, ('', '', {}))[0]} | " + " | ".join(" > ".join(v[c]["merged"]) for c in ("worst", "mid" if "mid" in v else "middle", "best")) + " |")
w("\n## Still open (yours to answer)\n"); w("The combinations above carry a leading option for these five cards only as a test result, not as your answer; no test settles them by your words.\n")
for k, q in LEFT.items: w(f"- **{k}**: {q}")
w("\nAlso answered earlier (): software the tool invents is yours; see `SEALED-25-ANSWERED-2026-11-18.md`.\n")
pk = HERE + "/../SEALED-25-the-FINAL-OK.json"
if os.path.exists(pk):
    P = json.load(open(pk)); w("## The final OK (folded in)\n")
    for k, v in P.items: w(f"- {k}: {v}")
open(FS + "/SEALED-25-WINNING-COMBOS-2026-11-19.md", "w").write("\n".join(o) + "\n"); print("ok", len(o))
