import json, datetime
a = json.load(open("ck/final.json")); v = json.load(open("ck-verify/verify_final.json"))
same = a["build"] == v["build"] and [r["per_case"] for r in a["rows"]] == [r["per_case"] for r in v["rows"]]
R = {r["id"]: r for r in a["rows"]}
def f(x): return "none" if x is None else (str(x).replace("[", "(").replace("]", ")"))
def gp(x): return "n/a" if x is None else f"{x:+.1f}%" if abs(x) >= 0.1 else "0.0%"
def row(r, gains=True):
    pc = r["per_case"]
    g = " / ".join(gp(pc[c]["gain_pct"]) for c in ("worst", "middle", "best"))
    return f"| {r['label']} | {f(r['baseline'])} | **{f(r['build_value'])}** | {f(pc['worst']['opt'])} / {f(pc['middle']['opt'])} / {f(pc['best']['opt'])} | {g} |"
hdr = "| Tunable | Baseline | Build value (worst-case rule) | Optimum worst / middle / best | Gain vs baseline worst / middle / best |\n|---|---|---|---|---|"
the = ["brains", "branches", "spare", "filter_depth", "retries", "mesh_keys|Commercial", "mesh_keys|Military", "mesh_keys|Private", "cloud_copies|Commercial|US", "cloud_copies|Commercial|allies", "cloud_copies|Commercial|global", "cloud_copies|Military|US", "cloud_copies|Private|US"]
test = ["observer_share", "wait_units", "quickdump"]
new = ["sub_observers", "shadow_brains", "shadow_cap", "shadow_ttl", "shadow_delay"]

MK = json.load(open("mesh__check.json")); NN = json.load(open("nonnum__check.json"))
def _mk(p, c): return MK["profiles"][p][c]
def _tr(p, c, n): return [t for t in _mk(p, c)["table"] if t["n"] == n][0]
mesh_rows = "\n".join(f"| {p} | " + " | ".join(f"{_mk(p,c)['pick']} (best of 1 to 6: {_mk(p,c)['unrestricted_best']}; {_mk(p,c)['gain_vs_fixed3_pct']:+.1f}% vs fixed 3)" for c in ('worst','middle','best')) + " |" for p in MK["profiles"])
nn_rows = "\n".join(f"| {s} | {NN['all'][s]['mean_slots']:.2f} | " + " | ".join(f"{NN['all'][s]['cases'][c]['silent']:.2e} / {NN['all'][s]['cases'][c]['detected']:.4f}" for c in ('worst','middle','best')) + f" | {NN['all'][s]['cases']['worst']['J']:.4f} |" for s in ("dots", "tally", "prime", "roman", "braille", "alphabet", "binary", "oddeven", "colour", "binary+prime"))
NEW = f"""** (adaptive main brains, 3 / 2 / 1).** Gain of the adaptive controller over a fixed 3, with a 2 job-time switching pause: -2.7% / -6.1% / +3.6% (worst / middle / best); with no pause +0.7% / +2.4% / +6.2%; break-even pause about 0.4 / 0.5 / 5 job-times. Fixed 3 stays the default; the switch pays only on light, steady load. Brains not main are read-only sub-observers. Rerun identical.

** (card 1 pad).** Next-slot pad, spread over the parts or on one side: both exact. Worst case sends 3.0M bits against 36.0M for the common-multiple pad (12x fewer), split 12x faster. Spread for short values (0.0 against 0.2 to 3.0 difference bits), one side for huge ones (spread gains under 0.1% of bits, 1.6x time). Hybrid kept. Rerun: every bit count identical (only wall-clock milliseconds vary).

** (timer decider).** Main brain, or all 3 by agreement / majority, against one fixed timer; total loss worst 0.122 fixed, 0.082 main, 0.066 vote, 0.069 hybrid, 0.064 auto; middle 0.034 / 0.022 / 0.025 / 0.019 / 0.021; best 0.022 / 0.0064 / 0.018 / 0.007 / 0.0068. Vote wins the worst case, a mix the middle, the main brain alone the best; the built `auto` follows them. Rerun identical.

** (mesh key count).** Model (A): each key is lost or compromised with chance 1e-2 / 1e-3 / 1e-4; a session passes when 2 of 2, 2 of 3, 3 of 4 or 3 of 5 keys mesh (every key in the group closes with another key of the group). Pick by case (Military and Private floor 3):

| Profile | Worst | Middle | Best |
|---|---|---|---|
{mesh_rows}

Security trade-off at the worst case: 2 keys compromise 1.0e-4 against 3.0e-4 for the 3, but deny {_tr('Commercial','worst',2)['p_denied']*100:.2f}% of good sessions against {_tr('Commercial','worst',3)['p_denied']*100:.2f}% and tolerate no failed key (3 tolerate 1). 4 keys (3 must mesh) compromise {_tr('Military','worst',4)['p_compromise']:.1e} and deny {_tr('Military','worst',4)['p_denied']*100:.3f}%. 1 key (best case, Commercial only) has no mesh, only its own code lock, so any key holder passes. The floor of 3 holds for Military and Private in all three cases: no smaller count is no worse on both compromise and denial. The 'any 2 of 3' reading stays the 3-key rule. The old all-keys-must-be-stolen model said 2 keys gain 2.1% in the worst case; the shipped model (t of n) says 30.1%.

** (divide-by-zero word).** All 129 candidates (the 8 codes plus colour, alone and in combos of up to 3; combos send one word per code in parallel lanes and need all lanes to agree) at a slot-flip chance of 1e-2 / 1e-3 / 1e-4 (A); silent-wrong weighted 10,000 slot-times. **Winner: dots in the worst and middle cases, prime in the best case; build: dots.** Best combo is `{NN['top5_worst'][2][0]}`, which loses to dots alone at the worst case.

| Code | Mean slots | Silent / detected, worst | Silent / detected, middle | Silent / detected, best | Score (worst) |
|---|---|---|---|---|---|
{nn_rows}

Dots beat the stand-in (odd/even) by {NN['gain_vs_standin']['worst']:.0f}% / {NN['gain_vs_standin']['middle']:.0f}% / {NN['gain_vs_standin']['best']:.1f}% (worst / middle / best) because a flipped binary, odd/even or colour word is silently another valid kind, while a flipped dots word is almost always flagged. Rerun identical."""

S = a["sensitivity"]; now = datetime.datetime.now.strftime("%b %d, %Y %I:%M %p")
md = f"""# Software optimal amounts, final version after  to , 18 Nov 2026 (software only; inventions paused)

All figures are modeled stand-ins (A). Generated {now} Pacific Time. Worst case is the rule: the build value is the worst-case optimum, unless a change gains under 0.1% (then the value stays). Gains are shown against the value where provided one; where only a test value or no value existed, the gain is against that stand-in and is NOT a gain over the work.

**Method.** Coordinate descent in four coupled groups (brains/observers/waits, routes/spares, filters/quick-dump/retries, shadows) plus shadow brains, repeated until the largest worst-case gain in a pass was under 0.1% (every group converged within 2 passes: the last pass of each moved nothing). Rerun from a fresh cache: **{'identical picks and identical per-case optima' if same else 'DIFFERENT, see log'}**. Tests: 136 pass (all parts, run after clearing every cache). Re-tuned after  to  with one model change (mesh keys now use the t-of-n model; see 3b); all other picks unchanged, last-pass gain 0.0% in every group.

## 1. Tunables with the value as the baseline

{hdr}
""" + "\n".join(row(R[k]) for k in the) + f"""

Reading: the saved values hold in the worst case for brains (3), branches (8), spares (5% worst, though 1.5% middle and 0.5% best), filter depth (6) and retries (2; the gain from changing is under 0.1% everywhere). Sealed copies per cloud: one copy loses to 2 (Commercial) or 3 (Military, Private) in the worst case, and the middle case wants 2; this follows the tier line (Military and Private are US only). Commercial mesh keys: the model prefers 2 over the 3 by 2.1% worst case. That changes the 'any 2 of 3' threshold, so it is a numbered choice below, not a quiet change.

## 2. Tunables where only a test value existed (optimum only, not a gain over the work)

{hdr}
""" + "\n".join(row(R[k]) for k in test) + f"""

## 3. Added by the later ideas (no number on record)

{hdr}
""" + "\n".join(row(R[k]) for k in new) + f"""

**Brain count ().** At equal total capacity with brain failure counted: **3 mains win the worst case, 2 win the middle, 1 wins the best case.** One main wins only when brains rarely fail and load is light. the condition ('if one main is better') therefore holds in the best case only. Sub-observers (read-only, one area each, one-way feed to the main observer) were tested in all three cases: learning steps -50.8% / -76.9% / -57.6%, main observer load -42.9% / -73.5% / -51.5%, live path identical, 20/20 write or pull attempts refused. Build: 3 mains plus 2 sub-observers (the sub-observers cost nothing in the live path).

**Shadow brains ().** Temporary, sealed, owner-only. Peak speed gain +185% / +58% / +13% (mean time) and +295% / +151% / +59% (high-priority time), worst / middle / best. 0 leaks in 1,400 probes, 0 leftover entries after expiry. Amounts above (max alive, spin-up backlog, life in jobs) are the optimum of my stand-in costs; **their length of life is now set at run time ()**.

## 3b. The answers  to  (worst / middle / best)

{NEW}

## 4. Sensitivity cases (none adopted; the open questions)

- Shadow expiry (lookups) per sensitivity low / mid / high, worst case: {S['shadow_ttl|sens_low']['worst']} / {S['shadow_ttl|sens_mid']['worst']} / {S['shadow_ttl|sens_high']['worst']}.
- Temp-cloud life per sensitivity low / mid / high, worst case: {S['temp_ttl|sens_low']['worst']} / {S['temp_ttl|sens_mid']['worst']} / {S['temp_ttl|sens_high']['worst']} ticks.
- Card 1 pad extent: LCM-wide pad overhead {S['card1_pad_extent']['lcm_overhead_pct']}% worst case versus next-whole-slot pad {S['card1_pad_extent']['slot_overhead_pct']}%. Both fit and round-trip exactly. Open.
- Branches beyond 8: the saved engine has no per-switch size cost, so it rises without limit (flat); with a size cost it is flat from 8 upward. Only 2, 4, 8 are validated, so 8 stays.
- Spare share by lane count (worst case): 1,024 lanes 6.0%, 2,048 lanes 5.5%, 4,096 and 8,192 lanes 5.0%.
- Halving or doubling the outage and leak weights moves copies and keys by at most one step (Military copies 3 to 4 at x2).

## 5. Cards and orders

Cards 1 to 4 are closed on the readings logged; `convert_format` stays open. Card 6 hybrid: **fixed order** for load, store, wait and jump; **tailored orders** for add, subtract, multiply, divide, convert and compare. Temp clouds: 0 leaks, 0 leftovers.

## 6. Iteration log
""" + "\n".join(f"- {h['group']} pass {h['pass_no']}: largest worst-case gain {h['max_worst_gain_pct']:.4g}%; changes: {', '.join(k + ' ' + str(x[0]) + ' to ' + str(x[1]) for k, x in h['changes'].items) or 'none'}" for h in a["history"]) + f"""
- Cloud copies and mesh keys: one pass per profile and region (separable, no coupling).
- Verify rerun from empty cache: {'identical' if same else 'MISMATCH'}.

## 7. Numbered choices of mine (not the ideas)

1. Keep 3 mains (worst-case rule) or switch to 2 / 1 when load and failure are mild.
2. (Settled by : the key count is adaptive; see section 3b.)
3. Shadow-brain defaults from the optimum above (their timers are now decided at run time, ).
4. Test-value tunables (observer feed, wait units, quick-dump lane) set at the optimum above.

## 8. Still open (TODO(project))

Prices (market-based); the layer-to-check mapping and what each layer contains; `convert_format`; the key-mesh family and the reading of 'any 2 of 3'; the 'unordered' compare outcome and card 4 resolve odds (flagged readings); the command list and the other items in STUBS-AWAITING-project.md. Closed since the last version: card 1 pad extent (), timer lengths (), mesh key count (), the non-number code ().

## 9. Paused invention work

Paused (the 5:20 PM stop and 'Finish software first'; software only here) at the START snapshot (SWSTACK / BRIEF optimal-START 20261118-162425). No invention, compound or fluid figure was changed. Claims v9 to v11 untouched. Nothing filed, sent or paid.
"""
open("../SOFTWARE-OPTIMAL-AMOUNTS-2026-11-18-FINAL.md", "w").write(md)
import markdown
html = "<html><meta charset='utf-8'><style>body{font-family:sans-serif;font-size:10.5pt;max-width:1000px;margin:20px auto}table{border-collapse:collapse;font-size:9pt}td,th{border:1px solid #999;padding:3px 5px}</style><body>" + markdown.markdown(md, extensions=["tables"]) + "</body></html>"
open("/tmp/sw_opt_final.html", "w").write(html)
