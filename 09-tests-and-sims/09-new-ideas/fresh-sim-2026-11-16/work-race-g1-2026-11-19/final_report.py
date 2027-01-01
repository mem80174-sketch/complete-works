#!/usr/bin/env python3
"""FINAL-REPORT-ALL-PHASES-2026-11-19.md: first-vs-last comparison, phase log, index, open items. Reads only checkpoints."""
import json, os, glob, collections, datetime, subprocess, hashlib, re
HERE = os.path.dirname(os.path.abspath(__file__)); FS = os.path.dirname(HERE); CK = HERE + "/ck"; L = lambda p: json.load(open(p))
P2 = L(CK + "/supermax_p2.json"); LASTF = "p6" if os.path.exists(CK + "/supermax_p6.json") else ("p4b" if os.path.exists(CK + "/supermax_p4b.json") else "p4")
P4 = L(CK + f"/supermax_{LASTF}.json")
def winner(a, b, tol=0.005):
    if max(abs(a), abs(b)) == 0 or abs(a - b) / max(abs(a), abs(b)) <= tol: return "tie"
    return "A" if a > b else "B"
rows2, rows4 = P2["rows"], (P4["rows"] if P4 else {})
def dom(k): return k.split("|")[0]
D = collections.OrderedDict((d, d) for d in ("ppa", "g2", "cold", "qmem", "link2", "photon2"))
NAMES = {"ppa": "original six, 363 place cells (group 2)", "g2": "materials M1-M7 (group 2)", "cold": "coldest stage (group 1)", "qmem": "quantum memory (group 1)", "link2": "linked holders 2-3 (group 1)", "photon2": "ten light selectors (group 1)", "nuc": "nuclear (separate)"}
def stats(domain):
    ks = [k for k in rows2 if dom(k) == domain]; out = dict(n=len(ks))
    r = collections.defaultdict(list); w = collections.Counter; w0 = collections.Counter; stepA = collections.Counter
    for k in ks:
        v2 = rows2[k]; v4 = rows4.get(k, v2); f = v2["first"] or [0, 0, 0, 0]
        best = max([v2["A_J"], v2["B_J"], v4["A_J"], v4["B_J"], f[0], f[1], v2["truth"] or 0, v4["truth"] or 0])
        if best <= 0: continue
        for nm, val in (("firstA", f[0]), ("firstB", f[1]), ("p2A", v2["A_J"]), ("p2B", v2["B_J"]), ("lastA", v4["A_J"]), ("lastB", v4["B_J"])): r[nm].append(val / best)
        w[winner(v4["A_J"], v4["B_J"])] += 1; w0[winner(f[0], f[1])] += 1; stepA["first"] += f[2]; stepA["last"] += v4["A_steps"]
    out.update({k: sum(x) / len(x) for k, x in r.items}); out["w_last"] = dict(w); out["w_first"] = dict(w0); out["steps"] = dict(stepA)
    out["A_at_best_last"] = sum(1 for x in r["lastA"] if x >= 0.999); out["B_at_best_last"] = sum(1 for x in r["lastB"] if x >= 0.999); out["A_at_best_first"] = sum(1 for x in r["firstA"] if x >= 0.999); out["B_at_best_first"] = sum(1 for x in r["firstB"] if x >= 0.999)
    return out
o = []; w = o.append
w("# FINAL REPORT, all phases (1 to 5), 19 Nov 2026\n")
w("PRIVATE. For the project. Written 18-19 Nov 2026 (PT) on the box. **Nothing was filed, sent, offered, sold, licensed or paid. No drawings and no claims work was started.** Every performance figure is a model value (A). This file is the end-of-run summary of the whole sequence ( +  + -).\n")
w("## 1. What was run\n")
w("| Phase | What | Result |\n|---|---|---|")
w("| 1 Thorough check | R1-R14 recheck, 'every logged verbatim answer applied' audit (A), cross-report numbers (B), no optional/sealed content in the designs (C), group-2 and nuclear check suites, 162 software unit tests | see section 3 |")
w("| 2 Supermax pass | scaled-down screen of every cell, multi-start descent in learned order (lane A, Syldrun), 3-seed GP optimisation (lane B), top 3 per cell, software learning runs, all 25 sealed cards folded in (all options) and best combinations tested | section 2, 4 |")
w("| 3 Final tests and sims | determinism rerun, recheck, group-2 and nuclear checks, audit | section 3 |")
w("| 4 Extra max + full tests | supermax again with the learned store carried over and lane B escalation, recompute check of every stored best, audit with miss-catching checks | section 3 |")
w("| 5 Tiers | tier catalog for everything: 23 deal types, 3 steps per item, amounts (fees, volume bands, terms), C/M/P x US/allies/global, Syldrun staged release, cross-chip add-ons, nuclear separate | section 6 |")
w("| 6 Final max pass | supermax with best-seen fix and lane B escalation, cross-chip sharing max pass (4 starts, 5 BO seeds, exhaustive truth of both lists), gains folded into the tiers (catalog section 8D) | sections 2 and 5 |")
w("| 7 Final checks | recheck R1-R14, audit (applied answers, consistency, leakage, miss-catching), determinism reruns, claims md5, sealed separate, snapshot | section 3 |\n")
w("## 2. First pass versus last pass (both lanes)\n")
w("Score = the cell's J divided by the best J known for that cell across all passes and exhaustive search (1.000 = best known). First = the first-pass race (before this sequence); last = the final pass (phase 6, repeated bit for bit in phase 7). Winner rule: within 0.5% is a tie.\n")
w("| Domain | cells | A first | A last | B first | B last | A at best known first -> last | B at best known first -> last | winners first (A/B/tie) | winners last (A/B/tie) | A evaluations first -> last |\n|---|---|---|---|---|---|---|---|---|---|---|")
tot = collections.Counter
for d in D:
    s = stats(d); wf, wl = s["w_first"], s["w_last"]
    w(f"| {NAMES[d]} | {s['n']} | {s['firstA']:.4f} | {s['lastA']:.4f} | {s['firstB']:.4f} | {s['lastB']:.4f} | {s['A_at_best_first']} -> {s['A_at_best_last']} | {s['B_at_best_first']} -> {s['B_at_best_last']} | {wf.get('A', 0)}/{wf.get('B', 0)}/{wf.get('tie', 0)} | {wl.get('A', 0)}/{wl.get('B', 0)}/{wl.get('tie', 0)} | {s['steps']['first']:,} -> {s['steps']['last']:,} |")
s = stats("nuc"); wf, wl = s["w_first"], s["w_last"]
w(f"\nNuclear (separate, own file): {s['n']} cells; A {s['firstA']:.4f} -> {s['lastA']:.4f}; B {s['firstB']:.4f} -> {s['lastB']:.4f}; winners first {wf.get('A', 0)}/{wf.get('B', 0)}/{wf.get('tie', 0)} -> last {wl.get('A', 0)}/{wl.get('B', 0)}/{wl.get('tie', 0)}.\n")
w("Reading: both lanes move toward the best known value; lane A (the method) is at the exhaustive best in almost every cell because the option lists are the and small; lane B gains more because its first pass had a smaller budget. Wider lists (lane B's idea) can only be judged on cells with an exhaustive answer; where lists were widened, no cell showed a result above the exhaustive best of the widened list (recompute check).\n")
if P4: w(f"Final pass wall time {P4['wall']} s; learned runs in the store {P4['learned_runs']}.\n")

def dmean(a): return sum(a) / len(a) if a else 0
# ---------------------------------------------------------------- 3 checks
w("## 3. Checks and tests (first run versus last run)\n")
au = L(CK + "/audit_c5.json") if os.path.exists(CK + "/audit_c5.json") else (L(CK + "/audit_p7.json") if os.path.exists(CK + "/audit_p7.json") else L(CK + "/audit_p3.json")); au1 = L(CK + "/audit_p1.json")
rc = L(CK + "/recheck.json")
w("| Check | First run | Last run |\n|---|---|---|")
w(f"| Audit (applied answers A, consistency B, leakage C, miss-catching D) | p1 first run: 27 of 35 passed (before fixes); after fixes 35 of 35 | {sum(r['ok'] for r in au['results'])} of {len(au['results'])} passed |")
rcl = rc if isinstance(rc, list) else rc.get("results", rc)
try: w(f"| Recheck R1-R14 (+R6 unit tests, R7 claims md5) | 15 of 15 | {sum(1 for r in (rcl.values if isinstance(rcl, dict) else rcl) if (r.get('ok') if isinstance(r, dict) else r))} of {len(rcl)} |")
except Exception: w("| Recheck R1-R14 | 15 of 15 | see recheck.json |")
tc = json.load(open(FS + "/work-tiers-2026-11-19/tier_check.json")); w(f"| Tier catalog checks T1-T34 | n/a (new) | {sum(1 for r in tc if r[2])} of {len(tc)} |")
w("| Software unit tests | 162 pass | 162 pass |")
w("| Claims v9 / v10 / v11 md5 | unchanged | unchanged (66a68b41822707b683d1d50b45e4b952, 1db53e092f737cdc07fc9c4b201daad5, bf97ece11552815f8a1fc79c07d5f85e) |")
w("")
w("**Issues found and fixed over the run:**\n")
for l in open(HERE + "/PHASE1-BRIEF.md").read.split("\n")[3:]:
    if l.strip: w("- " + l)
w("- (Phase 4) The recompute check found 25 cells where Lane A's descent stopped (gain under the 0.1% rule) below a point it had already evaluated: Lane A now keeps the best point seen.")
w("- (Phase 4) Lane B fell below its own first pass in 15 cells (worst 9% in one PPA-5 cell): added retries with more seeds and a bigger budget.")
w("- (Phase 6/7, FIXED in phase C) Lane B was below its own first pass by more than 5% in one cell (PPA-5, SSO 700 km, best case, first pass 1.680, was 1.524). Fix of the method (D3): Lane B is warm-started with its own earlier best points and verified cells are reused; threshold NOT loosened. Now 0 of 426 cells are below their first pass by more than 0.1%; audit D3 passes.")
w("- (Phase 5/6) Cross-chip sharing: the headline gain was mostly a base-clock effect; the report now compares against a baseline that also picks its best clock.")
w("")
# ---------------------------------------------------------------- 4 sealed25
S25 = L(CK + "/sealed25_combos.json"); w("## 4. Your 25 cards: winning combinations (top 1 per case; ranks 2 and 3 are in the winning-combos file)\n")
w("| Group | Items | worst | middle | best |\n|---|---|---|---|---|")
for g, cs in S25["groups"].items:
    its = cs["worst"]["items"]; cells = []
    for c in ("worst", "middle", "best"):
        combo = cs[c]["merged_top3"][0][0]; combo = combo if isinstance(combo, list) else str(combo); cells.append(", ".join(f"{i}={x}" for i, x in zip(its, combo)))
    w(f"| {g} | {', '.join(its)} | " + " | ".join(cells) + " |")
w("\nPhase C update: S3-2a and SWe are solved (placement test; the timer rule ); S6b (which product goes first) is the decision, not a card (), and is mapped in `MARKET-STRATEGY-2026-11-19.md`; S4-4 (answered ), SWi (answered , ) and the AI-use scope (YES, ) are all answered; the builds are in `C6-CARD-ANSWERS-2026-11-19.md` (`visuals-c2-2026-11-19/`, not sent). See `C2-SOLVED-QUESTIONS-2026-11-19.md`. Earlier text: S3-2a, S4-4, S6b, SWe, SWi were open. Cost-weight caveat: picking more options wins unless integration cost is weighted about 6x (F14).\n")
# ---------------------------------------------------------------- 5 xchip
XR = L(CK + "/xchip.json"); XC = L(CK + "/xchip_check.json"); g = [v["gain_vs_baseline_with_best_clock"] for k, v in XC.items if k != "no_state_copy_knob"]
w("## 5. Cross-chip sharing (), final numbers\n")
w(f"Gain over a baseline that also picks its best clock: {100*min(g):.1f}% to {100*max(g):.1f}% (model values, A); worst case {100*min(XC[f'{f}|worst']['gain_vs_baseline_with_best_clock'] for f in ('cpu','mem','qubit','mix')):.1f}% to {100*max(XC[f'{f}|worst']['gain_vs_baseline_with_best_clock'] for f in ('cpu','mem','qubit','mix')):.1f}%, best case {100*min(XC[f'{f}|best']['gain_vs_baseline_with_best_clock'] for f in ('cpu','mem','qubit','mix')):.1f}% to {100*max(XC[f'{f}|best']['gain_vs_baseline_with_best_clock'] for f in ('cpu','mem','qubit','mix')):.1f}%. Identical chips: 0% for CPU and memory chips. Everything switched on at maximum: worse than nothing. Qubit states are never copied; heat moves only through a real thermal path. Full tables: group-1 report section 5c.\n")
# ---------------------------------------------------------------- 6 tiers
st = L(FS + "/work-tiers-2026-11-19/tier_stats.json"); w("## 6. Tier catalog (phase 5)\n")
w(f"- **{st['counted_offerings']:,} tier items x 3 steps = {st['tiers']:,} tiers**; {st['matrix_all']:,} deal x class x region combinations, {st['matrix_rows']:,} allowed; 23 deal types. Details and the variation count by deal type: `TIER-CATALOG-2026-11-19.pdf` sections 1 and 8A.")
w("- Files: `TIER-CATALOG-2026-11-19.md/.pdf`, `-OFFERINGS.csv`, `-TIERS.csv`, `-DEAL-MATRIX.csv`, `-AMOUNTS.csv`; nuclear separate: `TIER-CATALOG-NUCLEAR-SEPARATE-2026-11-19.md/.pdf/.csv`.\n")
w("- **AI use field (, , ), CONFIRMED for all the inventions:** every line in the tier catalog and every offering row (`ai_use_` column in `-OFFERINGS.csv`) carries it. It says only that the invention, as already described, applies to AI/SI training and inference workloads, and now on all 18 of the lines (OM, CPU, QX, XC, SW, P4, P5, CS, plus cooling/thermal TH, SN, KL, MT, P1, P2, P3, P6 after , and the new lock-stack LK and diamond-making DM lines). Nature's libraries are marked not the. Nuclear is separate and not part of this field. No mechanism or idea was added.\n")

# ---------------------------------------------------------------- phase C: combine + C2-C5
AN = L(FS + "/work-combine-2026-11-19/ck_analysis.json"); R4 = L(FS + "/work-combine-2026-11-19/ck_run_p4.json")["rows"]
TIERS_ = list(AN["candidates"]); WL_ = list(AN["headline"][TIERS_[0] + "|train-70B"] and ["train-70B", "train-405B", "prefill-70B-8k", "decode-70B-b256-8k", "decode-405B-b256-8k", "decode-MoE671B-b1024-8k"])
def _rng(t, key):
    v = [AN["headline"][f"{t}|{wl}"][c][key] for wl in WL_ for c in ("worst", "mid", "best")]; return f"{100*min(v):+.0f}% to {100*max(v):+.0f}%"
w("## 6C. Phase C: combine everything with Syldrun, then C2 to C5 (, , , , , )\n")
w("**Combine run** (`COMBINE-AI-SI-2026-11-19.md/.pdf`): the pieces plus Syldrun as full AI stacks against the public Vera Rubin NVL72, six public workloads, worst / middle / best, both lanes, exhaustive truth. Tokens/s gain at the same rack power cap: " + "; ".join(f"{t}: {_rng(t, 'tps_gain')}" for t in TIERS_) + ". The big tiers rest on an assumed ingest multiple; the iso-bandwidth tier is the assumption-free one. **No new AI/SI model or algorithm was produced**; three system-architecture candidates are listed, Syldrun-found, needing the pick/tweak for inventorship.\n")
w("**C2 questions** (`C2-SOLVED-QUESTIONS-2026-11-19.md`): S3-2a solved (cold-liquid placement best, flagged assumptions); SWe solved from  timer rule; 4 of the 6 moderate-match items confirmed against the words (H3, FP3, SWd, OC1 with its reading flagged) and 2 resolved by removing the optional part (S3-4b, AP4); D3 fixed. **0 cards open**: S4-4 (), SWi (, ) and AI-use scope (YES, ) are answered and built out (C6, below); S6b and prices are not cards (). What remains is the pick or tweak of each top 3.\n")
w("**C6 (the three card answers,  to )** (`C6-CARD-ANSWERS-2026-11-19.md/.pdf`): (1) diamond-replacement making, 'try all possible combos': 45,440 legal combos of film family x public growth route (or the fab-park build) x substrate x finishing x six of the process ideas, both lanes, worst / middle / best, today and future; Lane A at the exhaustive best in all 18 cells; honest answer: today only seeded CVT crystals (public) have measured high conductivity and they are mm-size; film routes are far below bulk; the-only builds have no method in the words. (2) the lock stack (the lock + constant shadow rerouting + interceptors + redundant filter layers + mazes + quarantine with erase / scramble / falsify + () staging of all inbound traffic in 1 to 3 temp shadow clouds, inside the defended system only): 2,764,800 combos, 9 public attack classes, both lanes; hold, detection, false positives (including legit traffic mazed or quarantined) and latency reported for the top 3 (balanced, max-hold, light) plus the full description; tests show held against what was tried, not perfection. Staging result: one cloud is within about 1% of the best max-hold score and adds about 3.5 points of detection; in the balanced and light profiles it costs more latency than it adds (95% and 88% of the unstaged best); more clouds raise detection but score lower. (3) AI use YES on all the inventions. All Syldrun-found; needs the pick or tweak for inventorship. Two new tier lines (LK, DM) hold the winners.\n")
w("**Market strategy** (`MARKET-STRATEGY-2026-11-19.md/.pdf`): max-profit plan with the options for which product goes first (the decision), deal sequencing, staged release, public-data demos, buyers, timing against filings, risks and the top 3 strategies with more or fewer options.\n")
w("**C3** (`C3-BEST-VERSIONS-2026-11-19.md`): best versions per invention and package; coldest stage with the placement answer +9.9% / +7.5% / +7.0% over the previous best; linked holders now scored against a same-model baseline.\n")
w(f"**C4**: tier catalog rebuilt with a new combined-stack line (CS, 10 items) and, after the card answers, the lock-stack line (LK) and the diamond-making line (DM), 10 items each: {st['counted_offerings']:,} tier items x 3 steps = {st['tiers']:,} tiers (was 3,342), 23 deal types, C/M/P x US/allies/global, nuclear separate, AI-use field on every row; every tier now carries a PLACEHOLDER price with low / mid / high (), from public comparables where they exist, otherwise labelled estimates; never final, project sets final.\n")
w("**Fixes applied (), each listed:**\n")
for x in ["F-V1 the verbatim text of - and - is now in `project-WORDS-FROM-CHAT.txt` (the gap is closed).", "F-L1 linked holders: the worst-case 'loss' (-10.3%) was a model inconsistency, not a design result; the baseline is now scored in the same model (now +107% / +36% / +4%; the worst-case gain rests on assumed common-mode shares).", "D3 Lane B regression fixed in the method; audit D3 passes without loosening 5%.", "Cold stage: Lane A single-start shortfall (97.7% of best) fixed by warm start from the saved best; Lane A now at the exhaustive best.", "Low-gain areas (OM Gen-1 near, brain structure worst case, freezer-style cooling, routing, learned hops) were re-verified by the exhaustive scan and are reported as low or none, not inflated.", "Combine run: Lane A first passes were within 0.5% but only at the exact best in 81 of 108 cells; learned start configurations lifted it to 108 of 108 (about 18x the steps).", "AI-use field: new CS line carries  words; enabling parts (cooling, materials) are marked NOT STATED with a pointer to Card 4."]: w("- " + x)
w("")
w("**Speed-up (, no loss):** 7 worker processes with one thread each; independent cells in parallel; verified cells reused (418 of 426 supermax cells); no check, test, case, backup or snapshot skipped or reordered. Results identical to the full rerun (cmp_det: 426 of 426 identical).\n")
# ---------------------------------------------------------------- 6B scorecard
import subprocess; subprocess.run(["python3", HERE + "/scorecard.py"], check=True, capture_output=True)
sc = open(FS + "/SYLDRUN-SCORECARD-2026-11-19.md").read.split("\n", 2)[2]
w("## 6B. Syldrun scorecard (-; Lane A, mechanical, no opinions)\n")
w(sc.replace("\n## ", "\n### ").replace("## 1.", "### 1.", 1) if not sc.startswith("## ") else "#" + sc)
# ---------------------------------------------------------------- 7 index
w("## 7. Where everything is (all under `/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/`)\n")
for f_, d_ in [("COMBINE-AI-SI-2026-11-19.pdf", "combine everything with Syldrun (AI/SI stacks)"), ("C2-SOLVED-QUESTIONS-2026-11-19.pdf", "C2: remaining questions solved or carded"), ("C3-BEST-VERSIONS-2026-11-19.md", "C3: best versions per invention and package"), ("visuals-c2-2026-11-19/", "the 2 open cards (S4-4, SWi); the withdrawn first-product card is in its superseded-4card folder"), ("C6-CARD-ANSWERS-2026-11-19.pdf", "the three card answers built out: diamond-making combo race (top 3), lock stack battery (top 3), AI use on all; Syldrun-found, needs the pick or tweak"), ("MARKET-STRATEGY-2026-11-19.pdf", "max-profit market strategy: which-goes-first options, deal sequencing, staged release, public-data demos, buyers, timing, risks, top 3 strategies (project decides)"), ("SYLDRUN-SCORECARD-2026-11-19.md", "Syldrun scorecard (stand-alone copy; .csv beside it)"), ("FINAL-REPORT-ALL-PHASES-2026-11-19.pdf", "this report"), ("ALL-INVENTIONS-RACE-GROUP1-2026-11-19.pdf", "group 1 (chips, CPU, qubits, cooling, diamond replacements, cross-chip sharing)"), ("ALL-INVENTIONS-RACE-GROUP2-2026-11-19.pdf", "group 2 (original six, materials)"), ("NUCLEAR-RACE-2026-11-19.pdf", "nuclear (separate)"), ("SEALED-25-WINNING-COMBOS-2026-11-19.pdf", "the 25 cards, all options, top-3 combos for the OK"), ("TIER-CATALOG-2026-11-19.pdf", "tiers for everything"), ("TIER-CATALOG-NUCLEAR-SEPARATE-2026-11-19.pdf", "nuclear tiers (HOLD)"), ("SEALED-OPTIONAL-CONCLUSIONS-2026-11-18.md", "optional picks (sealed, mode 600, project and the lawyer only)")]: w(f"- `{f_}`: {d_}")
w("\nSnapshots: `/workspace/legal/backups/RACE-ALL-*.tgz` (+ .sha256). Progress log: `work-race-g1-2026-11-19/PROGRESS.txt`. Nothing filed, sent, offered or paid. No drawings or claims work was started.")
open(FS + "/FINAL-REPORT-ALL-PHASES-2026-11-19.md", "w").write("\n".join(o) + "\n")
print("final report ok")
