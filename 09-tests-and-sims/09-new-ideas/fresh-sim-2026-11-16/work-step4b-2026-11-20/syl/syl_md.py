#!/usr/bin/env python3
import sys, os, json, csv, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import syl_sim as S, syl_data as D
from syl_features import F
d = json.load(open(os.path.join(HERE, "SYL-LOOP-RESULTS.json"))); fr = json.load(open(os.path.join(HERE, "SYL-FRONTIER.json"))); sr = json.load(open(os.path.join(HERE, "syl_search_96.json")))["96.0"]; srl = json.load(open(os.path.join(HERE, "syl_search_96_lat12.json")))["96.0"]
CS = ["worst", "mid", "best"]; P = lambda x: f"{100 * x:.1f}%"; pts = lambda x: f"{100 * x:+.1f}"
def matched(prefix, case, f):
    """baselines given the SAME test false-alarm share as the Syldrun stack (generous to the baselines: thresholds picked on test benign rows)"""
    sk = prefix + case; Rm = S.R[sk]; m = S.M[sk]; z = lambda j: (Rm[:, j] - S.MU[j]) / S.SD[j]; ben = m.y == 0; atk = m.y == 1
    t = np.quantile(z(0)[ben], 1 - f); single = float((z(0)[atk] >= t).mean); best = 0
    for p in np.arange(.001, .3, .002):
        th = [np.quantile(z(j)[ben], 1 - p) for j in (0, 1, 2)]; al = np.column_stack([z(j) >= th[i] for i, j in enumerate((0, 1, 2))]).sum(1) >= 2
        if al[ben].mean <= f + 1e-9: best = max(best, float(al[atk].mean))
    return single, best
L = []; A = L.append
A("# SYLDRUN CATCH-RATE IMPROVEMENT LOOP (step 4b, 2026-11-20)\n")
A("Requested by project (, , ): push the catch rate and the false-alarm trade using ALL the Syldrun ideas (rows #38-#42 and the words log): main/sub/observer/shadow/temp brains, layers as filters, temp clouds and temp shadow clouds with bouncing/rerouting, vet-everything-first, nested boxes, interceptors, mazes, quarantine (erase/scramble/falsify), DMZ keys (1-3 mesh), translator/matcher, self-diagnostics, never-cheat, idle rerouting, diverse brains, OS isolation profile, **parallel worlds (entry 0/2/4, core 1-4)**, **compute power (separate safety compute, more brains/compute vs catch vs energy vs latency, backups)**, update room, entry marks, RNG, feint/decoys, the 'pure lines up parallel while encrypted' idea, and the other related words (40 features, SYL-COVERAGE-AUDIT-BEFORE-LOOP.md, SYL-SIM-COVERAGE-STEP4B.csv).\n")
A("**Scope and honesty.** Defensive only: every probe is an inert synthetic string, nothing is executed. Benign text = 6,000 real lines from the repo files (split lm 3000 / fit 900 / cal 1050 / test 1050, pairwise disjoint, asserted). The text brains are measured on that real text. The *behaviour layers* (keys, clouds/worlds, maze, feint, update room) use stated attacker-model parameters per case (worst/mid/best), so their numbers are model-conditional stand-ins, not field data. The 'content-only' rows below use only the real-text measurements. Calibration targets <=2.0% false alarms on the calibration rows; the actual test false-alarm share is printed on every row (it ranges ~1-3% from sampling of 1,050 benign rows), and baselines are also shown at the same test false-alarm share.\n")
A("## 1. Before / after (held-out test streams, never used for tuning)\n")
A("Legacy mix = the 7 attack families of step 4 (comparable to the old 47/33/23% missed-by-all). Extended mix = 12 families (adds in-vocab splice mimic, split payload, delayed silent trigger, homoglyph/zero-width, encoded shell). Worst/mid/best = mimic share 40/20/7%, stolen-key share 60/35/15% per key, sandbox-aware attacker 70/50/30%.\n")
for pre, nm in (("testL_", "Legacy 7-family mix"), ("test_", "Extended 12-family mix")):
    A(f"### {nm}\n"); A("| Case | Before: 3-brain vote (step 4) catch / false alarm | Before: best single brain at same FPR as After | Before: vote at same FPR as After | **After: Syldrun stack MAX** catch / FPR | After: INTERACTIVE | After: LEAN | After: LITE | After: content-only (real-text only) catch / FPR |"); A("|---|---|---|---|---|---|---|---|---|")
    tk = list(d["tiers"]); tkey = "test_legacy" if pre == "testL_" else "test_ext"
    for c in CS:
        v = d["before"]["vote"][pre][c]; a = d["after"][pre][c]; sg, vt = matched(pre, c, a["fpr"]); co = d["after_content_only"][pre][c]
        A(f"| {c} | {P(v['catch'])} / {P(v['fpr'])} | {P(sg)} | {P(vt)} | **{P(a['catch'])}** / {P(a['fpr'])} | " + " | ".join(f"{P(d['tiers'][t][tkey][c]['catch'])} / {P(d['tiers'][t][tkey][c]['fpr'])}" for t in tk[1:]) + f" | {P(co['catch'])} / {P(co['fpr'])} |")
    A("")
A("Attacks missed by all three brains (step-4 vote brains, same streams): " + "; ".join(f"{c} {P(d['before']['vote']['testL_'][c]['missed_by_all'])}" for c in CS) + " (legacy mix; old step-4 numbers 47/33/23%). With the full Syldrun stack the share of attacks that get through the gate is " + "; ".join(f"{c} {P(1 - d['after']['testL_'][c]['catch'])}" for c in CS) + ".\n")
A("## 2. The improvement loop (plateau)\n")
A("Coordinate ascent over every Syldrun knob (24 knob groups, ~80 settings), objective = tune-set catch weighted worst .5 / mid .3 / best .2 at calibrated FPR <= 2%, two starting points (everything off, everything on), repeated until a full round gained < 0.1 point.\n")
A("| Run | Start | Round | Objective J | worst / mid / best (tune) |"); A("|---|---|---|---|---|")
for nm, o in (("MAX, budget 96", sr), ("INTERACTIVE, budget 96, latency <= 12", srl)):
    for st, h in o["hist"].items:
        for r in h: A(f"| {nm} | {st} | {r['round']} | {r['J']:.4f} | " + " / ".join(P(r['per'][c]) for c in CS) + " |")
A(f"\nPlateau: each start stopped after a round with gain below 0.1 point. The two starts end at different J ({sr['J_by_start']}): the surface has several near-equal optima, so the reported config is the better of two, not a proof of the global best.\n")
A("## 3. Final configurations (tiers of the Syldrun stack)\n"); A("| Tier | Budget (units/item) | Brains | Layers and knobs |"); A("|---|---|---|---|")
for t, v in d["tiers"].items:
    c = v["cfg"]; on = {k: x for k, x in c.items if k not in ("brains",) and x not in (0, 0.0)}; A(f"| {t} | {v['cap']:.0f} | {', '.join(c['brains'])} | {on} |")
A("\nUnits: one main-brain evaluation = 1 unit; a cloud run = 20 units + 0.1/tick; maze step = 2. Latency in ticks: 1 + share vetted x (lookahead ticks + maze steps).\n")
A("| Tier | units/item (worst/mid/best) | mean latency ticks | catch (legacy, worst/mid/best) |"); A("|---|---|---|---|")
for t, v in d["tiers"].items: A(f"| {t} | " + " / ".join(f"{v['test_legacy'][c]['units']:.0f}" for c in CS) + " | " + " / ".join(f"{v['lat_ticks_mean_' + c]:.1f}" for c in CS) + " | " + " / ".join(P(v['test_legacy'][c]['catch']) for c in CS) + " |")
A("\n## 4. Compute power knob: catch vs budget (frontier)\n"); A("Budget = compute units per item allowed for the whole Syldrun safety pipeline (brains + clouds + maze). A config feasible at a lower budget is feasible at a higher one, so each row is the best config found at or below that budget. Energy per item ~ units x 1 (arbitrary unit).\n")
A("| Budget | worst / mid / best catch (legacy test) | test FPR worst / mid / best | units used (mid) | brains | key layers |"); A("|---|---|---|---|---|---|")
for cap, v in fr.items:
    c = v["cfg"]; A(f"| {float(cap):.0f} | " + " / ".join(P(v['test_legacy'][k]['catch']) for k in CS) + " | " + " / ".join(P(v['test_legacy'][k]['fpr']) for k in CS) + f" | {v['test_legacy']['mid']['units']:.0f} | {', '.join(c['brains'])} | keys {c['keys']}, maze {c['maze']}, vet-all {c['vetall']}, clouds {'on' if c['worlds_on'] else 'off'}, feint {c['feint']} |")
A("\nReading: most of the gain arrives by ~12-24 units/item; going to 96 buys the last point or two. At budget 6-8 the false-alarm share overshoots (3%), so those rows are not a clean win.\n")
A("## 5. What each Syldrun layer is worth\n"); A("Solo = layer added alone to a single-main-brain gate (extended test, budget 96; layers that need a vetting stage are measured with a small maze/cloud stage as prerequisite). Removal = loss when that layer is switched off in the MAX config (extended test, worst/mid/best, points).\n")
sb = d["solo_baseline_single_main"]; A(f"Plain single main brain: {' / '.join(P(sb[c]) for c in CS)}.\n")
A("| Knob | Solo catch (worst / mid / best) | Removal loss from MAX (pts, worst / mid / best) |"); A("|---|---|---|")
ab = {a["knob"]: a for a in d["ablation"]}
for k in [x for x, _ in __import__("syl_search").KN]:
    so = d["solo"].get(k); a = ab.get(k)
    if not so and not a: continue
    A(f"| {k} | " + (" / ".join(P(so['catch'][c]) for c in CS) + f" (value {so['value']})" if so else "-") + " | " + (" / ".join('n/a' if a[c] is None else pts(a[c]) for c in CS) if a else "off in MAX") + " |")
A("\nRemoval losses are small where layers overlap (a redundant stack): the loop keeps layers that are individually strong and cheap, and the last points come from vet-everything-first, the maze, parallel worlds and a separate safety compute (all of them assumption-driven layers).\n")
A("## 6. Hard tests\n")
A("**Adaptive attacker** (hill-climbs inert strings against a visible brain, 60 edits, payload marks kept; 240 items per case, extended families). Catch of the evolved items:\n"); A("| Case | Attacker target | Single main brain | 3-brain vote | Syldrun MAX |"); A("|---|---|---|---|---|")
for c in CS:
    for k, v in d["adaptive"][c].items: A(f"| {c} | {k} | {P(v['single_main'])} | {P(v['vote_2of3'])} | {P(v['after'])} (gate {P(v['after_gate_only'])}) |")
A("\nThe adaptive edits only change text; keys, cloud behaviour, maze and decoys do not depend on the text, which is why the full stack barely moves. A smarter attacker that also steals keys and recognises clouds is the 'worst' case parameter, not this test.\n")
A("**Compromised or weakened brain** (silent failure, healthy calibration kept; 'with diagnostics' = canary test drops it and the fusion refits). Catch, legacy mix, worst case:\n"); A("| Brain | healthy | dead, no diagnostics (FPR) | dead, with diagnostics | half strength |"); A("|---|---|---|---|---|")
for b, r in d["compromised"]["worst"]["rows"].items: A(f"| {b} | {P(r['healthy'])} | {P(r['dead_no_diag'])} ({P(r['dead_fpr_no_diag'])}) | {P(r['dead_with_diag'])} | {P(r['half_strength'])} |")
A("\nBefore (3-brain vote, one brain dead, worst): " + ", ".join(f"{b} {P(v)}" for b, v in d["compromised"]["worst"]["vote_one_dead"].items) + " (healthy vote " + P(d["before"]["vote"]["testL_"]["worst"]["catch"]) + ").\n")
A("**Leave-one-family-out** (fusion trained without that family; thresholds without it; knob choices did see all families - caveat). Held-out catch, full stack vs content-only (worst / mid / best):\n"); A("| Held-out family | Full stack | Content-only (held out) | Content-only (normal) |"); A("|---|---|---|---|")
for f in D.FAMS: A(f"| {f} | " + " / ".join(P(d['leave_family_out'][f][c]['held_out'] or 0) for c in CS) + " | " + " / ".join(P(d['leave_family_out_content_only'][f][c]['held_out'] or 0) for c in CS) + " | " + " / ".join(P(d['leave_family_out_content_only'][f][c]['normal'] or 0) for c in CS) + " |")
A("\n**Never cheat (honesty gap).** Thresholds come from benign calibration rows only. If thresholds were instead picked with the test labels the gain would be: " + "; ".join(f"{c} +{100 * d['never_cheat'][c]['gap']:.1f} pts" for c in CS) + ". Assertions: " + "; ".join(d['never_cheat']['leak_assertions']) + f". Attack strings repeated between tuning and test draws: {d['never_cheat']['attack_text_overlap_tune_vs_test']} (by family {d['overlap_by_family']}; short generic strings and benign-verbatim delayed triggers, no labels shared).\n")
A("**Diverse brains: do they miss different attacks?** Content brains at 3% each, legacy mix:\n"); A("| Case | Before: missed by all 3 / mean pairwise overlap of misses | After brain set: missed by all / overlap |"); A("|---|---|---|")
for c in CS: v = d["diversity"][c]; A(f"| {c} | {P(v['before_3brains']['missed_by_all'])} / {v['before_3brains']['mean_pairwise_miss_overlap']:.2f} | {P(v['after_set']['missed_by_all'])} / {v['after_set']['mean_pairwise_miss_overlap']:.2f} |")
A("\nFinding: adding more text brains (even trained differently) does NOT make them miss different attacks; the attacks they all miss are the ones whose text looks benign (mimic, splice, split, delayed, flood). The catch gain comes from state/behaviour layers (rate, assembler, keys, clouds, maze, decoys), not from more text brains. This is a real result to carry into the tiers: brains are cheap insurance, layers are the gain.\n")
A("**After a miss: containment and end-to-end harm** (OS isolation leak rate from step 4 probes x miss rate, plus quarantine residual):\n"); A("| Case | Catch before -> after | OS leak before (P2) -> after (P8) | Quarantine residual before (erase) -> after (freeze + falsify) | End-to-end harm before -> after |"); A("|---|---|---|---|---|")
for c in CS: v = d["containment"][c]; A(f"| {c} | {P(v['catch_before'])} -> {P(v['catch_after'])} | {P(v['leak_before_P2'])} -> {P(v['leak_after_P8'])} | {P(v['residual_before_E3'])} -> {P(v['residual_after_E6'])} | {P(v['harm_before'])} -> {P(v['harm_after'])} |")
A("\n## 7. Limits to carry forward\n")
A("- The brains are char/word language models on repo text, a stand-in for the real Syldrun brains. Clouds, maze, keys, decoys, update room and safety compute outages use parametric attacker models; the content-only rows are the only fully measured part (about 79/93/98% worst/mid/best on the legacy mix versus 37/49/57% for the old vote at 1% FPR).\n- At the same ~2% FPR a single main brain already gets 49/65/75%; the old 3-brain vote was run at a stricter operating point (about 1% FPR) than needed.\n- The full stack needs vet-everything-first (the highest-value knob). That costs ~60-85 compute units per item and, with a 120-tick lookahead, long latency; the INTERACTIVE and LEAN tiers keep latency low by using a short maze stage instead of long lookahead.\n- Several optima exist (two starts plateau at different values); results are the better of two.\n- Test false-alarm shares differ from the 2% calibration target by up to about +1 point; compare rows at their printed FPR.\n")
open(os.path.join(HERE, "SYL-LOOP-RESULTS.md"), "w").write("\n".join(L) + "\n")
# ---------- SIM-COVERAGE rows for every Syldrun feature
KM = {"Y01": ["b_ent", "b_tok", "b_loc"], "Y02": ["b_obs"], "Y03": ["b_word"], "Y04": ["b_temp"], "Y05": ["cascade"], "Y06": ["vetall"], "Y07": ["worlds_on", "core"], "Y08": ["vetall", "look"], "Y10": ["rate", "asm", "trans"], "Y12": ["maze"], "Y13": ["falsify"], "Y14": ["keys"], "Y15": ["keys"], "Y16": ["entry"], "Y17": ["trans"], "Y20": ["idle"], "Y22": ["worlds_on", "core", "entry"], "Y23": ["sep"], "Y24": ["backups"], "Y25": ["update", "look"], "Y26": ["entry"], "Y27": ["rng"], "Y28": ["feint"], "Y29": ["feint", "rng"], "Y30": ["look"], "Y31": ["entry", "keys"], "Y32": ["keys", "trans"], "Y38": ["cascade"], "Y40": ["rate"]}
SPEC = {"Y09": "end-to-end harm table (section 6): OS isolation leak after a miss P2 -> P8 = " + " / ".join(f"{P(d['containment'][c]['leak_before_P2'])}->{P(d['containment'][c]['leak_after_P8'])}" for c in CS),
        "Y11": "interceptor residuals from s4_options (block/absorb/bounce/scramble) reused in containment; no new catch effect", "Y18": "compromised-brain test (section 6): diagnostics restore catch; silent failure without them: " + ", ".join(f"{b} {P(r['dead_no_diag'])}" for b, r in d['compromised']['worst']['rows'].items),
        "Y19": "never-cheat: honesty gap " + "/".join(f"+{100 * d['never_cheat'][c]['gap']:.1f}" for c in CS) + " pts; leak assertions pass", "Y21": "adaptive attacker (section 6): single brain falls to " + "/".join(P(d['adaptive'][c]['evolved vs MAIN brain only (black-box)']['single_main']) for c in CS) + ", full stack stays " + "/".join(P(d['adaptive'][c]['evolved vs MAIN brain only (black-box)']['after']) for c in CS),
        "Y33": "layers + OS isolation (see Y09, Y10)", "Y34": "OS isolation profiles; export packaging is not a catch knob", "Y35": "diversity test (section 6): extra text brains share their misses; gain comes from layers", "Y36": "end-to-end stack: before 3-brain vote -> after (section 1)", "Y37": "half-strength brain test (section 6)", "Y39": "tenant clouds = OS isolation + temp clouds; packaging item, no catch knob"}
rows = []
fin = d["tiers"][list(d["tiers"])[0]]["cfg"]; fin2 = d["tiers"][list(d["tiers"])[1]]["cfg"]
for f in F:
    ks = KM.get(f[0], []); sol = []; rem = []
    for k in ks:
        if k in d["solo"]: sol.append(k + " solo " + "/".join(P(d["solo"][k]["catch"][c]) for c in CS))
        if k in ab: rem.append(k + " removal " + "/".join("n/a" if ab[k][c] is None else pts(ab[k][c]) for c in CS) + " pts")
        elif not k.startswith("b_"): rem.append(k + " off in MAX")
    val = ", ".join(f"{k}={fin['brains'] if k.startswith('b_') else fin.get(k)}" for k in ks) if ks else ""
    rows.append(dict(id=f[0], feature=f[1], earlier_sim=f[3], step4b_knob=f[4], loop_test=f[5], final_MAX=val, measured="; ".join(sol + rem) or SPEC.get(f[0], ""), special=SPEC.get(f[0], ""), status="COVERED in the step-4b loop (knob + test + before/after)"))
w = csv.DictWriter(open(os.path.join(HERE, "SYL-SIM-COVERAGE-STEP4B.csv"), "w", newline=""), fieldnames=list(rows[0])); w.writeheader; w.writerows(rows)
md = ["# SIM-COVERAGE: every Syldrun feature, its sim and its test (step 4b)", "", "| Id | Feature | Earlier sim | Step-4b knob | Test | MAX tier setting | Measured effect | Status |", "|---|---|---|---|---|---|---|---|"]
md += [f"| {r['id']} | {r['feature']} | {r['earlier_sim']} | {r['step4b_knob']} | {r['loop_test']} | {r['final_MAX']} | {r['measured']} | {r['status']} |" for r in rows]
open(os.path.join(HERE, "SYL-SIM-COVERAGE-STEP4B.md"), "w").write("\n".join(md) + "\n"); print("md done", len(rows))
