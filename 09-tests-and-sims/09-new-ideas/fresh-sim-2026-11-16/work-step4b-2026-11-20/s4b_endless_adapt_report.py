import json, os
W = os.path.dirname(os.path.abspath(__file__)); NP = "/workspace/legal/nuclear-private/step4-nuclear-2026-11-20"
d = json.load(open(W + "/ck/endless_adapt_main.json")); o1, o2, o3, sw = d["f"], d["a"], d["g"], d["sw"]; CS = ("worst", "mid", "best")
KIND = ("all static", "mixed (half temp)", "all temp (clouds/phantoms)"); SC = ["central only (slow)", "per entry point", "per item locally (instant)"]
ATK = ["scripted bot (cheap)", "persistent human", "adaptive AI agent", "patient well-funded attacker", "swarm of cheap bots (per bot)"]; DEC = sorted({k.split("|")[2] for k in o3})
def p1:
    L = ["| case | layers F | " + " | ".join(KIND) + " | cost per item (static / all temp) |", "|---|---|---|---|---|---|"]
    for c in CS:
        for F in (1, 4, 8, 16, 32):
            L.append(f"| {c} | {F} | " + " | ".join(f"{o1[f'{c}|{k}|adaptive|{F}']['catch']:.2f} (naive atk {o1[f'{c}|{k}|naive|{F}']['catch']:.2f})" for k in KIND) + f" | {o1[f'{c}|all static|naive|{F}']['cost_per_item']:.1f} / {o1[f'{c}|all temp (clouds/phantoms)|naive|{F}']['cost_per_item']:.1f} |")
    return "\n".join(L)
def p2:
    L = ["| case | scope | catch (guarded) | catch (no guard) | false alarm (guarded) | update cost |", "|---|---|---|---|---|---|"]
    for c in CS:
        for s in SC: L.append(f"| {c} | {s} | {o2[f'{c}|{s}|guard']['catch']:.2f} | {o2[f'{c}|{s}|noguard']['catch']:.2f} | {o2[f'{c}|{s}|guard']['fpr']:.3f} | {o2[f'{c}|{s}|guard']['update_cost']:.2f} |")
    L += ["", "Catch vs how fast the attacker changes tactic (guarded), per-step change chance .002 / .01 / .05 / .2:", "", "| case | scope | .002 | .01 | .05 | .2 |", "|---|---|---|---|---|---|"]
    for c in CS:
        for s in SC: L.append(f"| {c} | {s} | " + " | ".join(f"{sw[f'{c}|{s}|{pa}']:.2f}" for pa in (.002, .01, .05, .2)) + " |")
    return "\n".join(L)
def p3:
    L = []
    for c in CS:
        L += [f"\n**{c}**, mean steps the attacker stays busy (x vs plain trap D0)\n", "| decoy | " + " | ".join(ATK) + " | cost |", "|---|" + "---|" * (len(ATK) + 1)]
        for dc in DEC: L.append(f"| {dc} | " + " | ".join(f"{o3[f'{c}|{a}|{dc}']['mean_time']:.0f} ({o3[f'{c}|{a}|{dc}']['mean_time'] / o3[f'{c}|{a}|{DEC[0]}']['mean_time']:.1f}x)" for a in ATK) + f" | {o3[f'{c}|{ATK[0]}|{dc}']['cost']:.1f} |")
    return "\n".join(L)
READ = """
## Reading
- (1) Many weak filter layers per entry point add up, but layers that share blind spots add less than their count: at a fixed 1% false-alarm rate the catch rises steadily from 1 to 32 layers, with diminishing returns. Against an ADAPTIVE attacker, static layers are learned and fall (worst case all-static F=8 catch is only 0.02), while temp/ephemeral layers (clouds, phantoms) keep working (0.22 worst, 0.56 mid, 0.95 best). So the '' is right: mixed is a good compromise, all-temp is best against adaptation at about 1.6x cost per layer.
- (2) On-the-fly adaptation: updating counters locally / per entry point beats central-only updates when the attacker changes tactics often. Updating faster also makes the counters easier to poison with attacker-fed decoy feedback: without a bound/guard the per-item scope loses a lot (worst 0.35 vs 0.66 guarded). Best in this model: local or per-entry-point updates WITH bounded, guarded updates. Fast updating without guards is worse than slow updating.
- (3) Goal-chase decoy: a plain trap is seen through in about 15-21 steps by an adaptive AI. A tailored receding goal (the rainbow to gold) adds a little alone (x1.6-3x), partial rewards add a bit more, and the big gain comes from making the world consistent (parallel worlds / mirrors that agree under reality checks) plus adapting to the attacker's checks: x5.5 worst, x7 mid, x10 best versus the plain trap. Cheap scripted bots and swarm bots stay busy longest relative to cost; patient well-funded attackers with strong reality checks leave first. Cost rises about 2.8x for the full version.
- Honest limits: all separations, hazards and costs are stand-ins; a real attacker that can verify the goal in the outside world (real on-chain check, say) defeats the rainbow, which is why the worlds/mirrors must stay consistent and sealed from the outside.
"""
def doc(title, extra):
    T = d["tests"]
    return f"""# {title}

The words (): ""
(: "" - so this is the existing design, now explicitly modeled and tested.)
{extra}
## Part 1: per-entry-point filter layers (catch at 1% false alarms; adaptive attacker, naive attacker in brackets)
{p1}

## Part 2: on-the-fly adaptation (where counters get updated)
{p2}

## Part 3: goal-chase decoy
{p3}
{READ}
Tests passed: {sum(1 for a, b in T if b)}/{len(T)}.
"""
open(W + "/ENDLESS-ENTRY-FILTERS-ADAPT-GOALCHASE-2026-11-20.md", "w").write(doc("Endless: per-entry filter layers, on-the-fly adaptation, goal-chase decoy (all AI)", ""))
open(NP + "/ENDLESS-ENTRY-FILTERS-ADAPT-GOALCHASE-NUCLEAR-CONTROL-2026-11-20.md", "w").write(doc("Endless: entry filters, adaptation, goal-chase on the PRIVATE nuclear control/AI layer (conceptual)", "\nPrivate. Applies to the nuclear control/AI layer inputs (commands, sensor feeds, operator requests) at a conceptual level. Same engine and stand-in numbers; government-flagged items flagged for lawyer, not modeled. In a control layer false alarms cost more, so choose the lower-false-alarm settings and keep the human killswitch supreme.\n"))
print("ok")
