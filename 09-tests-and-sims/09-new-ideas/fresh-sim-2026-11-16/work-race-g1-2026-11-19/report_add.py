"""Extra report sections for the phase 1-2 additions: link2 (), photon2 (), supermax (), sealed25 combos ()."""
import json, collections, os
CK = "/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-race-g1-2026-11-19/ck"
L = lambda n: json.load(open(f"{CK}/{n}.json"))
def sci(x): return f"{x:.2e}"
def sec_photon(w):
    P = L("photon2"); w("\n## 5b. Ten light selectors on the single-photon source ()\n")
    w("The words (, verbatim): \",\". Each selector is a stand-in tuple (transmit, hold, stray rejection, rate gain, g2 factor), so the J values compare ideas inside one model; none is a lab number. Honest limits: single photons only by probabilistic heralding; gravity has no practical effect on photons, so gravity and forced gravity add nothing here (J equals the no-selector value) and are kept as tested, not as products.\n")
    names = list(P["mid"]["each_selector_added_to_A_best"])
    w("| Selector added to the previous A best | " + " | ".join(("worst", "middle", "best")) + " |\n|---|---|---|---|")
    for n in names:
        w(f"| {n} | " + " | ".join(f"{P[c]['each_selector_added_to_A_best'][n]:.4f}" for c in ("worst", "mid", "best")) + " |")
    w("\n| Case | A Syldrun best (gate, mu, m, selector) | A J | B optional J | exhaustive A-space | previous best J | winner |\n|---|---|---|---|---|---|---|")
    for c in ("worst", "mid", "best"):
        v = P[c]; b = v["A"]["best"]; w(f"| {'middle' if c == 'mid' else c} | {b['gate']}, {b['mu']}, {b['m']}, {b['sel']} | {v['A']['J']:.4f} | {v['B']['J']:.4f} | {v['exhaustive_A_space']:.4f} | {v['previous_best_J']['A']:.4f} | {v['winner']} |")
def sec_link2(w):
    P = L("link2"); w("\n## 6c. Two or three holders and one extra holdgate or latch ()\n")
    w("The words (, verbatim): \"\". Holders n = 2 (pair) or 3 (pair + one extra), kind same or mixed (HoldGate / latch; common-mode 0.10 same, 0.02 mixed), rule all-agree or vote. Lane B also tries n = 5 with a voter. Linked holders are classical correlated, not entanglement.\n")
    w("| Case | A Syldrun best (n, kind, rule) | A J | pair-only previous J | B optional best (n) | B J | winner | by design J (n/kind/rule) |\n|---|---|---|---|---|---|---|---|")
    for c in ("worst", "mid", "best"):
        v = P[c]; a = v["A"]["best"]; b = v["B"]["best"]; bd = "; ".join(f"{k} {x:.3f}" for k, x in v["by_design"].items)
        w(f"| {'middle' if c == 'mid' else c} | {a['n']}, {a['kind']}, {a['rule']} | {v['A']['J']:.4f} | {v['pair_only_prev_J']:.4f} | {b['n']} | {v['B']['J']:.4f} | {v['winner']} | {bd} |")
def sec_supermax(w, domains=None, title="10b. Supermax-ceiling pass (phase 2, )"):
    S = L("supermax"); rows = {k: v for k, v in S["rows"].items if domains is None or k.split("|")[0] in domains}; w(f"\n## {title}\n")
    w("design rule (): best possible outcomes, fastest and most accurate; test by priority; ; learn to the max. Stages: (1) scaled-down coarse screen of every cell (), (2) multi-start coordinate descent from the screen's top 3 in the learned knob order (Lane A, Syldrun), (3) three-seed Bayesian optimisation (Lane B), (4) compare with the exhaustive best and with the first-pass result. All values are model values.\n")
    dom = collections.OrderedDict; 
    for k, v in rows.items:
        t = k.split("|")[0]; d = dom.setdefault(t, dict(n=0, A_ok=0, B_ok=0, A_gain=[], B_gain=[], As=0, Bs=0))
        d["n"] += 1; d["A_ok"] += v["A_J"] >= v["truth"] * 0.999; d["B_ok"] += v["B_J"] >= v["truth"] * 0.999; d["As"] += v["A_steps"]; d["Bs"] += v["B_steps"]
        if v["first"] and v["first"][0]: d["A_gain"].append(v["A_J"] / v["first"][0] - 1)
        if v["first"] and v["first"][0]: d["B_gain"].append(v["B_J"] / v["first"][0] - 1)
    w("| Domain | cells | A within 0.1% of exhaustive best | B within 0.1% | mean change vs first pass A / B | evaluations A / B |\n|---|---|---|---|---|---|")
    mean = lambda x: (sum(x) / len(x) * 100) if x else float("nan")
    for t, d in dom.items: w(f"| {t} | {d['n']} | {d['A_ok']} | {d['B_ok']} | {mean(d['A_gain']):+.2f}% / {mean(d['B_gain']):+.2f}% | {d['As']:,} / {d['Bs']:,} |")
    tot = len(rows); w(f"\nTotal cells {tot} (this report's items; the whole pass had {len(S['rows'])} cells in one run, wall time {S['wall']:.0f} s). Top 3 per cell for both lanes are in `ck/supermax.json` (`A_top3`, `B_top3`), for the 'more or less' choice.\n")
def sec_sealed25(w):
    S = L("sealed25_combos"); G = S["groups"]; w("\n## 13b. Sealed 25: all options on all cards, best combinations ()\n")
    w("The words (, verbatim): \"?\" Yes: the cards and options are the (`SEALED-25-ANSWERED-2026-11-18.md`). Every option A, B and C of all 25 items was folded in. Combinations are scored by coverage (an option added covers what the others miss), with an integration cost per extra option; Lane A = Syldrun coordinate descent in priority order, worst case first; Lane B = exhaustive group search; the lanes' top 3 are merged by Borda count. **Rubric numbers for rule and business items are assumptions read from each card's own text (flag F14); model items use the race models.**\n")
    for g, cs in G.items:
        w(f"\n**{g}** (items {', '.join(cs['worst']['items'])})\n"); w("| Case | Top 1 | Top 2 | Top 3 | A matches exhaustive (the weights) |\n|---|---|---|---|---|")
        for c in ("worst", "middle", "best"):
            m = cs[c]["merged_top3"]; w(f"| {c} | " + " | ".join(("/".join(x[0]) if isinstance(x[0], list) else str(x[0])) + f" ({x[1]} pts)" for x in m) + f" | {cs[c]['A_matches_exhaustive_under_his_weights']} |")
    s = S["penalty_sensitivity"]; w("\n**Honest caveat (coverage bias):** because a combination's score is a coverage union, adding an option can only raise speed, accuracy and safety, so 'pick all' wins unless the integration cost is weighted heavily. Sensitivity: " + "; ".join(f"penalty {k}: {v['multi_option_picks']} of {v['picks']} picks use more than one option" for k, v in s.items if not k.startswith("cost")) + ".")
    cs_ = s.get("cost_weight_sensitivity_at_pen_0.60")
    if cs_: w(" With penalty 0.60 and the cost weight raised: " + "; ".join(f"cost weight {v['cost_weight']:g}: {v['multi_option_picks']} of {v['picks']}" for v in cs_.values) + ".")
    w("\n**Winning combinations for the final OK** are the Top 1 rows above per case (Top 2 and Top 3 are the 'more or less' alternatives). **Five items stay open** (nothing in the tests settles them by the words): S3-2a placement, S4-4 how it is made, S6b which product first and sold / licensed / rented, SWe unlock length, SWi proof lock that can't be broken.\n")
def sec_sw_learning(w):
    import glob, json as J
    base = "/workspace/legal/10-software-code/learned"
    w("\n## 10c. Software learning to the max (phase 2,  'learn and make best improvements to max')\n")
    w("Four more learning runs per case (seeds 7-10) on a copy of the group-1 store (`learned/group1-p2.store`), so the store has seen 12 earlier + 12 new runs; hops are the power proxy, cpu seconds the speed proxy; failed lookups and attempts are the accuracy proxy.\n")
    w("| Case | Run 4 of first pass: hops | New run 4 (run 16 overall): hops | Change | cpu s first pass run 4 / new | Failed lookups new | Short-path share new |\n|---|---|---|---|---|---|---|")
    first = {"worst": (9086, 0.103), "middle": (2961, 0.041), "best": (932, 0.0108)}
    for c in ("worst", "middle", "best"):
        p = f"{base}/p2-{c}.log"
        if not os.path.exists(p): continue
        rs = [J.loads(l) for l in open(p) if l.startswith("{")]
        if not rs: continue
        r = rs[-1]; sh = r["short"] / max(1, r["short"] + r["long"]); h0, c0 = first[c]
        w(f"| {c} | {h0} | {r['hops']} | {100*(r['hops']/h0-1):+.1f}% | {c0} / {r['cpu_s']} | {r['failed_lookups']} | {sh:.2f} |")
    w("")
def sec_xchip(w):
    R = L("xchip"); C = L("xchip_check"); w("\n## 5c. Cross-chip sharing and compensation ()\n")
    w("The words (, verbatim): \".\" Built only from the mechanisms: the brains (observer software), sensing (), shadow pre-checks (), linked holders and the central store. Four chip families (Syldrun + CPU core chips, optical memory chips, qubit control chips, a mixed package), worst / middle / best chip-to-chip spread, 24 random chip sets per cell. **Model values (A), not lab numbers.**\n")
    w("**Physics limits kept:** qubit states are never copied or sent (no-cloning); only classical control data and results are shared (the model has no knob for state copying, asserted); heat moves only through a real thermal path (a shared coolant loop with a capacity and a pump cost); moved work is counted once (conservation checked); a shared power rail has a cap; each chip stays inside its own thermal limit or is throttled.\n")
    w("| Family | Case | Plain baseline J | Baseline with its best clock J | Lane A J | Lane B J | Winner | Gain vs plain | **Gain vs baseline with best clock** | Gain with identical chips | Gain over 5 other chip sets | All sharing on at max (vs plain) |\n|---|---|---|---|---|---|---|---|---|---|---|---|")
    for k, v in C.items:
        if k == "no_state_copy_knob": continue
        fam, cs = k.split("|"); r = R[k]
        w(f"| {fam} | {'middle' if cs == 'mid' else cs} | {v['base']:.3f} | {v['base_best_f0']:.3f} | {v['A']:.3f} | {v['B']:.3f} | {r['winner']} | {100*v['gain_vs_plain_baseline']:+.1f}% | **{100*v['gain_vs_baseline_with_best_clock']:+.1f}%** | {100*v['identical_chips']['gain']:+.1f}% | {100*min(v['seed_gains']):+.1f}% to {100*max(v['seed_gains']):+.1f}% | {100*v['all_on_vs_base']:+.1f}% |")
    w("\n**Best configurations (Lane A, Syldrun; the options only):**\n"); w("| Family | Case | move share | clock | power share | heat share | central store | shadow | update period | sensing | link | base clock |\n|---|---|---|---|---|---|---|---|---|---|---|---|")
    for k, r in R.items:
        b = r["A"]["best"]; fam, cs = k.split("|"); w(f"| {fam} | {'middle' if cs == 'mid' else cs} | {b['move']} | {b['clock']} | {b['power']} | {b['heat']} | {b['store']} | {b['shadow']} | {b['period']} | {b['sense']} | {b['topo']} | {b['f0']} |")
    w("\n**What each part adds (J lost if that knob is switched off in Lane A's best; worst case):**\n"); w("| Family | " + " | ".join(["move", "clock", "power", "heat", "store", "shadow", "period", "sense", "topo", "f0"]) + " |\n|---|" + "---|" * 10)
    for fam in R and ("cpu", "mem", "qubit", "mix"):
        a = C[f"{fam}|worst"]["ablation_drop_when_knob_off"]; w(f"| {fam} | " + " | ".join((f"{100*a[n]:+.1f}%" if n in a else "off") for n in ["move", "clock", "power", "heat", "store", "shadow", "period", "sense", "topo", "f0"]) + " |")
    w("\n**Honest reading:**\n")
    w("1. The headline gain against a plain baseline (+15% to +22%) is mostly just choosing a better base clock; **the real sharing gain, against a baseline that also picks its best clock, is +1.4% to +9.6%**: largest in the worst case (most chip-to-chip spread: +4.7% to +9.6%), smallest in the best case (+1.4% to +2.0%).")
    w("2. **Where it does not help:** with identical chips there is nothing to compensate, so the gain is 0.0% for CPU and memory chips. For qubit-control and mixed packages the identical-chip gain (0.5% to 3.7%) is not compensation at all: it is the shared classical calibration cutting drift error (flag F16).")
    w("3. **Switching everything on at maximum is worse than doing nothing** (-6% to -12.5% vs plain): moving work, pump power and sensing cost more than they save. The tests pick a few parts, not all.")
    w("4. Link delay barely changes the result in this model (8x delay changes the gain by under 1 point), so the delay model is probably too gentle (flag F17); treat the staleness effect as unproven.")
    w("5. Lane B's wider list (ring and all-to-all links, predictive and model-predictive control) wins by 0.5% to 0.8% in the worst case and ties elsewhere; Lane A (the options only) is within 0.5% of the exhaustive best in all 12 cells.")
    w("6. Heat sharing is only as good as the real loop: it needs a shared coolant path and a 3-D thermal proof before it can be sold as proven (tier status LAB).\n")
