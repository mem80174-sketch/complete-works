import json, os
W = os.path.dirname(os.path.abspath(__file__)); NP = "/workspace/legal/nuclear-private/step4-nuclear-2026-11-20"; CS = ("worst", "mid", "best")
def J(p): return json.load(open(p))
ks, kl = J(W + "/ck/killswitch_results.json"), J(W + "/ck/killswitch_layers.json"); ex = J(W + "/ck/expel_main.json"); mc = J(W + "/ck/multicore_main.json")
kt = J(W + "/ck/killswitch_tests.json") + J(W + "/ck/killswitch_layers_tests.json")
# ---------- killswitch ----------
V = sorted({k.split("|")[0] for k in ks}); LAY = list(dict.fromkeys(k.split("|")[0] for k in kl)); SC = list(dict.fromkeys(k.split("|")[2] for k in ks))
def ks_doc(extra=""):
    L = ["# Human-operated external killswitch + layered kill system, all AI (project , )\n", "The words:  \".\"  \"\"\n", extra,
         "HONEST FRAMING: '100% guaranteed' is the design goal. Every probability is a stand-in assumption; the value is the ranking and the residual list. No variant reaches 100%.\n", "## Part 1: the single switch, from software-only to hardened human-side hardware (success = kill lands; worst / mid / best)\n", "| variant | S1 AI fully compromised (w/m/b) | ALL: observer dead + adaptive + swarm + 5x breakout (w/m/b) |", "|---|---|---|"]
    for v in V: L.append(f"| {v} | " + " / ".join(f"{ks[f'{v}|{c}|{SC[0]}']['success']*100:.1f}%" for c in CS) + " | " + " / ".join(f"{ks[f'{v}|{c}|{SC[-1]}']['success']*100:.1f}%" for c in CS) + " |")
    L += ["\nResidual failure modes of the best variant (V5, mid case, S1): " + "; ".join(f"{m} {p*100:.1f}%" for m, p in sorted(ks[f"{V[-1]}|mid|{SC[0]}"]["residual"].items, key=lambda x: -x[1])[:8]) + ". (These overlap; they are per-mode chances, not a partition.)\n",
          "## Part 2: layered / defense-in-depth layouts (success under ALL scenarios, and false trips per year; worst / mid / best)\n", "| layout | success w / m / b | false trips per year w / m / b |", "|---|---|---|"]
    for l in LAY: L.append(f"| {l} | " + " / ".join(f"{kl[f'{l}|{c}|{SC[-1]}']['success']*100:.1f}%" for c in CS) + " | " + " / ".join(f"{kl[f'{l}|{c}|{SC[-1]}']['false_trips_per_year']:.2f}" for c in CS) + " |")
    L += ["\n## Reading", "- A software-only kill (V0) fails badly against a compromised AI; the winning single design is human-side hardware: power cutoff + data air-gap cutoff + independent sensing + dead-man + 3 parties + redundant diverse contactors with ALL power sources behind the cutoff (V5).",
          "- Layered external layers (master + 8 distributed layers) beat the single switch; adding the AI's own self-kill is an extra layer that never replaces the human one; self-kill ALONE is never recommended (the AI polices itself).", "- Automatic tripwires add speed but also false trips: any-one-agrees trips most often, 4-of-8 least; operators who see too many false trips disable the automatic layers (cry-wolf is modelled), so 2-of-8 is the practical middle. Outside-human authority stays supreme.",
          f"- Tests passed: {sum(1 for a, b in kt if b)}/{len(kt)}. All numbers are stand-ins."]
    return "\n".join(L) + "\n"
# ---------- expel ----------
D = list(dict.fromkeys(k.split("|")[0] for k in ex["res"])); SX = list(dict.fromkeys(k.split("|")[2] for k in ex["res"])); R = ex["res"]
def ex_doc(extra=""):
    L = ["# Expel paths out of the endless core: reuse the update channels vs separate dedicated channels (project , , )\n",
         "The words:  \"\"  \"Maybe also just use separates, I think\"  \"\"\n", extra,
         "Compared: A = reuse the update/upgrade channels (one or many); B = separate dedicated expel-only one-way channels (one or many, diverse, with drills); C = separate first, update channel only as a fallback. Stand-in model (generic).\n",
         "## Expel success, escape-through-the-channel, BACKFLOW and update-path-touched (worst / mid / best)\n", "| design | success normal | success when the update channel is attacked | escape via channel (attacked) | backflow (normal) | update path touched (normal) | cost | parts |", "|---|---|---|---|---|---|---|---|"]
    f = lambda d, s, m, c=CS: " / ".join(f"{R[f'{d}|{x}|{s}'][m]*100:.1f}%" for x in c)
    for d in D: L.append(f"| {d} | {f(d, SX[0], 'success')} | {f(d, SX[2], 'success')} | {f(d, SX[2], 'escape_via_channel')} | {f(d, SX[0], 'backflow')} | {f(d, SX[0], 'update_path_touched')} | {R[f'{d}|mid|{SX[0]}']['cost']:.1f} | {R[f'{d}|mid|{SX[0]}']['parts']} |")
    L += ["\n## Swarm (100 threats expelled at once): share expelled and legit-update disruption (mid)\n", "| design | expelled within window | legit updates disrupted |", "|---|---|---|"]
    for d in D: L.append(f"| {d} | {R[f'{d}|mid|{SX[3]}']['success']*100:.0f}% | {R[f'{d}|mid|{SX[3]}']['legit_update_disruption']*100:.0f}% |")
    L += ["\n## Recommendation (stand-in evidence)", "- SEPARATE dedicated one-way expel-only channels are safer. Reusing the update channels makes the expel path two-way, so a hijack turns into an escape route (worst case attacked: 24-38% escape via channel vs ~1-2% separate), allows things to come BACK (backflow 9-14% worst vs about 1% separate) and touches the update path (22-31% worst vs about 1%).",
          "- With separate channels the update/upgrade download-upload path stays untouched in this model (touched 0.1-1.0% from shared facilities/people only), so the 'always safe and untouched' goal holds to about 99%, not 100%.", "- Best value: B3/B4, several separate channels with scheduled drills (untested dedicated channels rot: B1 0.69 vs B2 0.80 worst). B4 (diverse media/makes) is best (about 93% / 97% / 98% success); hybrid C adds fallback but re-opens the update path a little, so only use C if the update channel is itself isolated.",
          "- Cost: separate channels cost 3-4x per channel and add parts; reuse is cheapest but rides the update path, which is the thing required kept clean. Expel is a one-way door, so endless depth does not slow it.", "- Residual: human handling of the physical drive (the threat arrives in the real world: keep it air-gapped), common-mode flaws in shared keys or hardware, drills not done, fake acknowledgements, and a fast breakout before the expel lands.",
          f"- Tests passed: {sum(1 for a, b in ex['tests'] if b)}/{len(ex['tests'])}."]
    return "\n".join(L) + "\n"
# ---------- multicore ----------
RT = list(dict.fromkeys(k.split("|")[0] for k in mc["res"])); M_ = mc["res"]
def mc_doc(extra=""):
    L = ["# Multiple separate endless-core boxes vs one (project )\n", "The words:  \"Perhaps multiple endless core box things\"\n", extra, "Stand-in model. Threats are distributed over M cores; breakout of one core can cascade to others with an isolation-dependent chance; cores above capacity weaken; threats in the same core collude; a swarm built on one template can correlate across cores through a leak. Cost: single core = 1.0.\n"]
    for N in (100, 1000):
        L += [f"\n## {N} threats: share of contained threats freed / P(any gets out) / P(systemic majority cracked)\n", "| routing | M | worst | mid | best | cost | overload (mid) |", "|---|---|---|---|---|---|---|"]
        for r in RT:
            for M in (1, 3, 10, 30):
                if r.startswith("R1") and M > 1: continue
                q = [M_[f"{r}|{M}|{N}|{c}"] for c in CS]; L.append(f"| {r} | {M} | " + " | ".join(f"{x['freed']*100:.1f}% / {x['p_any']*100:.0f}% / {x['p_systemic']*100:.0f}%" for x in q) + f" | {q[1]['cost']:.1f} | {q[1]['overload']*100:.0f}% |")
    L += ["\n## Reading", "- Many cores shrink the BLAST RADIUS a lot (worst, 100 threats: about 88% freed with one core, 17-28% with 10 cores; mid 23% -> 2-3%) because a crack frees only the threats inside that core, load per core stays under capacity, and colluders are split up. Diverse core designs help most because a crack transfers less.",
          "- But P(ANY threat gets out) does not fall in proportion, and with 30 cores it can rise again (more independent cores = more chances for one crack, plus cross-core correlation by a template swarm). So multiple cores limit the damage of an escape, they do not prevent every escape; keep depth, the expel path and the human killswitch.",
          "- Cost rises from 1.0x (one core) to about 1.8x at 3 cores, 4.5x at 10 and 12x at 30 (per-core fixed overhead + a small shared layer upkeep); in the middle case blast radius is already ~2% at 10 diverse cores, so more than about 10 buys little and costs a lot.", "- Residual: shared hypervisor/hardware/keys (cascade), a side channel that lets an attacker correlate across cores, an orchestrator/router compromise, overload during a big swarm, and the admin plane that manages all cores.",
          f"- Tests passed: {sum(1 for a, b in mc['tests'] if b)}/{len(mc['tests'])}."]
    return "\n".join(L) + "\n"
open(W + "/KILLSWITCH-LAYERED-ALL-AI-2026-11-20.md", "w").write(ks_doc)
open(W + "/EXPEL-PATHS-AND-MULTI-CORE-ALL-AI-2026-11-20.md", "w").write(ex_doc + "\n" + mc_doc)
nx = "\nPRIVATE: applies to the nuclear control/AI layer at a conceptual level only. Same engine and stand-in numbers; government-flagged items flagged for lawyer, not modeled. Human killswitch authority stays supreme.\n"
open(NP + "/KILLSWITCH-EXPEL-MULTICORE-NUCLEAR-CONTROL-2026-11-20.md", "w").write(ks_doc(nx) + "\n" + ex_doc + "\n" + mc_doc)
print("ok")
