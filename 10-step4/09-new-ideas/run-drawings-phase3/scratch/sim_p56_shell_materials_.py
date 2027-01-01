#!/usr/bin/env python3
"""P56 / Q7 shell material and joining test. Model-only, assumed weights flagged.
Uses material CLASSES from the open words (CFRP MS-14) plus Q7-authorized common
structural classes (steel, aluminum), labelled as such. Secret/reserved recipes
are not used and are not drawn. All modes kept (). needs_bench=True.
No invented absolute strengths as the numbers; relative ranks only from assumed
public-class orderings. Sim figures never go into claims.
"""
from __future__ import annotations
import json
from pathlib import Path

# Assumed relative indices 0-1, PUBLIC STRUCTURAL CLASS orderings (handbook-class,
# not measured on the shells). Weights assumed, flagged. needs bench.
# Higher is better for the named criterion.
MODES = [
    # id, name, source, kind, stiffness_to_weight, join_weld, join_fuse, form_repair, cost_avail
    dict(id="S-STEEL", name="Common steel frame and skin",
         source="Q7 common material (labelled common/public, not the invention)",
         kind="common/lesser", stw=0.40, weld=0.95, fuse=0.70, form=0.80, cost=0.95),
    dict(id="S-AL", name="Common aluminum extrusion frame and aluminum skin",
         source="Q7 common material (labelled common/public, not the invention)",
         kind="common/lesser", stw=0.62, weld=0.80, fuse=0.75, form=0.85, cost=0.80),
    dict(id="S-CFRP", name="The CFRP (MS-14; filed PPA-3 cl. 7) as the shell skin/structure",
         source="the MS-14 / §2 item 2 / filed PPA-3",
         kind="the", stw=0.92, weld=0.15, fuse=0.80, form=0.70, cost=0.45),
    dict(id="S-MIX", name="Common metal frame (steel or aluminum) with the CFRP skin",
         source="Combination of Q7 common frame + the MS-14 skin",
         kind="combo", stw=0.82, weld=0.70, fuse=0.80, form=0.75, cost=0.55),
    dict(id="S-BUY", name="Ordinary bought body panels, company-equipped ( build-or-buy)",
         source=": they would prob build or buy... do it how they want",
         kind="lesser/process", stw=0.45, weld=0.75, fuse=0.70, form=0.90, cost=0.90),
]

# Assumed weights by presentation tier. Flagged assumed. Not claim figures.
# C: cost, repair, availability first; M: general rugged/repairable (no sealed specifics);
# P: stiffness-to-weight and the material options first.
WEIGHTS = {
    "C": dict(stw=0.20, join=0.20, form=0.20, cost=0.40),
    "M": dict(stw=0.30, join=0.30, form=0.20, cost=0.20),
    "P": dict(stw=0.45, join=0.20, form=0.20, cost=0.15),
}

JOIN_MODES = [
    "welding ()",
    "fusing ()",
    "the appropriate method () — tests choose which method fits the material",
]


def join_score(m, tier):
    # Metals take more benefit from weld; CFRP from fuse/appropriate. Still all join modes kept.
    return 0.5 * m["weld"] + 0.5 * m["fuse"]


def score(m, tier):
    w = WEIGHTS[tier]
    j = join_score(m, tier)
    return w["stw"] * m["stw"] + w["join"] * j + w["form"] * m["form"] + w["cost"] * m["cost"]


def main:
    rows = []
    winners = {}
    for tier in ("C", "M", "P"):
        scored = []
        for m in MODES:
            s = round(score(m, tier), 4)
            scored.append((s, m))
        scored.sort(key=lambda x: -x[0])
        winners[tier] = {"id": scored[0][1]["id"], "name": scored[0][1]["name"], "score": scored[0][0],
                         "source": scored[0][1]["source"]}
        for s, m in scored:
            rows.append(dict(tier=tier, id=m["id"], name=m["name"], kind=m["kind"],
                             source=m["source"], model_score=s,
                             kept_as_mode=True))
    out = {
        "title": "P56 / Q7 shell material and joining test",
        "model_only": True,
        "assumed_inputs": True,
        "needs_bench": True,
        "note": "Relative ranks from assumed public-class orderings and assumed tier weights. Not measured on the shells. No invented absolute strengths. Sim scores never go into claims. All material and joining modes kept (). Secret/reserved recipes not used.",
        "joining_modes_all_kept": JOIN_MODES,
        "winners_per_tier": winners,
        "all_scores": rows,
        "sources": "Q7 (); ; ; ; ; ; the MS-14 CFRP (filed PPA-3).",
    }
    p = Path("/workspace/legal/09-new-ideas/run-drawings-phase3-/scratch/SIM-P56-SHELL-.json")
    p.write_text(json.dumps(out, indent=2), encoding="utf-8")
    p.chmod(0o600)
    print("WINNERS")
    for t, w in winners.items:
        print(f"  {t}: {w['id']}  {w['name']}  score={w['score']}")
    return out

if __name__ == "__main__":
    main
