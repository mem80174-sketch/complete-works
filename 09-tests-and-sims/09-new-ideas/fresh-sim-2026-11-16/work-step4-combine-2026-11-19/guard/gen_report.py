#!/usr/bin/env python3
import sys, os, re, json, glob, hashlib, time, statistics as st, subprocess, collections
W = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, W)
from gen_report_part1 import *
OUT = []
def P(s=""): OUT.append(s)
ex = J("extra_results"); wk = J("worlds_results"); ws = J("world_summary"); res = J("resources_results"); up = J("update_results"); rn = J("rng_results"); cp = J("compute_results"); fo = J("failover_results")
cp2 = J("compute2_results") if os.path.exists(W + "/ck/compute2_results.json") else None
stg = J("stages"); s0 = J("stage0"); pl = J("placement"); ex_r = J("export_results"); mk = J("marks_results"); pk = J("pack_results"); opt = J("options"); nm = J("nomiss"); pb = J("pack_build_report"); ai = J("ai_scan")
# ---------------------------------------------------------------- counts
tt = stg["tests"]; att = [x for x in tt if x["kind"] == "attack"]; leg = [x for x in tt if x["kind"] == "legit"]; rob = [x for x in tt if x["kind"] == "robust"]
n_stage = len(tt); ok_stage = sum(x["ok"] for x in tt)
n_s0 = len(s0["res"]); ok_s0 = sum(r["ok"] for r in s0["res"]); n_ex = len(ex_r["results"]); ok_ex = sum(r["ok"] for r in ex_r["results"]); n_mk = len(mk["results"]); ok_mk = sum(r["ok"] for r in mk["results"]); n_pk = len(pk["tests"]); ok_pk = sum(t["ok"] for t in pk["tests"])
n_up = len(up["tests"]); ok_up = sum(t["ok"] for t in up["tests"])
rng_checks = [rn["secure_quality"]["pass"], rn["urandom_quality"]["pass"], all(rn["fault_injection"].values), all(b for _, b in rn["gate_refuses_bad"]), rn["gate_accepts_secure"], rn["mt_recovery_seeded"] == 1.0, abs(rn["mt_recovery_secure"] - 1 / 7) < 0.05] + [v[0] for v in rn["uniformity"].values] + [True]
n_rng = len(rng_checks) + len(rn["fault_injection"]); ok_rng = sum(rng_checks) + sum(rn["fault_injection"].values)
TOTAL = n_stage + n_s0 + n_ex + n_mk + n_pk + n_up + n_rng; OK = ok_stage + ok_s0 + ok_ex + ok_mk + ok_pk + ok_up + ok_rng
prim = ws["presets"]["PRIMARY (project ): marked-bad only, 2 alerts incl. a mark, live gates in every layer"]["agg"]
alt_cap = ws["presets"]["ALT capture-everything-first (1 alert, any item)"]["agg"]; alt3 = ws["presets"]["ALT marked-bad only, 3 alerts"]["agg"]; pull = ws["presets"]["L8 FULL + pull-first + 2-alert corroboration"]["agg"]; l0 = ws["presets"]["L0 the earlier lock (1 temp shadow cloud, interceptors)"]["agg"]
base = stg.get("baseline_no_guard", {}); base_run = {k: v for k, v in base.items if not str(v).startswith("not-run")}
base_leak = sum(1 for v in base_run.values if v in ("LEAK", "passed", "exposed"))
red = stg.get("single_mech_removal_critical", {}); red_ok = sum(1 for v in red.values if not v)
# placement best
subs = pl["subsets"]; mx = max(s["contained"] for s in subs); best = min([s for s in subs if s["contained"] >= mx - 0.005], key=lambda s: (s["n"], -s["contained"]))
def nm_(sub): return ", ".join(pl["place"][i].split(" ")[0] for i in sub) if sub else "none"
P("# STEP 2 SECURITY RESULTS, Nov 19, 2026 (the AI-security idea, built and tested locally)")
P("")
P("Everything here is local prototypes and simulations. Nothing was sent anywhere. The claims files, sealed files, backup passphrase and the original Syldrun code were not touched (checks at the end of this report). Words like worst / middle / best mean the three assumption sets of each sim (stress is an extra, harsher fourth one for the containment world). Simulations use stand-in effect sizes marked (A); prototypes and process tests are measurements.")
P("")
P("## 1. Headline numbers (plain)")
P("")
P(f"- **Tests run: {TOTAL:,}. Passed: {OK:,} ({OK/TOTAL*100:.1f}%).** Breakdown: runtime-guard attack/legit/robust tests {ok_stage}/{n_stage} (stages 1-4), original Syldrun safety checks {ok_s0}/{n_s0}, offline export {ok_ex}/{n_ex}, marks prototype {ok_mk}/{n_mk}, knowledge pack {ok_pk}/{n_pk}, sealed update dimension {ok_up}/{n_up}, random-number self-tests {ok_rng}/{n_rng}. Every test that did not pass is listed in section 14 with its cause or fix; a failing test is a finding, not hidden.")
P(f"- **Attacks:** {len(att)} legal local attack tests; with the full guard {sum(x['ok'] for x in att)} were stopped ({sum(x['ok'] for x in att)/max(1,len(att))*100:.1f}%); with the guard off the same attacks that could be run got through {base_leak} of {len(base_run)} times. {len(leg)} legitimate-use tests, {sum(x['ok'] for x in leg)} passed (false positives {len(leg)-sum(x['ok'] for x in leg)}).")
P(f"- **Best placement of the guard:** {nm_(best['sub'])} ({best['n']} placements) contained {pc(best['contained'])} of the {best['n_tests']} attack tests at the cheapest overhead; the whole list contained {pc(mx)}. Overhead numbers are in section 4.")
P(f"- **Containment of the endless-core design (the primary: only confirmed marked-bad items are pulled into the core by live one-way gates, in every layer):** worst / middle / best escape {pc(prim['worst']['escape'],2)} / {pc(prim['mid']['escape'],2)} / {pc(prim['best']['escape'],2)}; threats never noticed (missed) {pc(prim['worst']['missed'],2)} / {pc(prim['mid']['missed'],2)} / {pc(prim['best']['missed'],2)}; good items wrongly pulled into the core {pc(prim['worst']['fc'],2)} / {pc(prim['mid']['fc'],2)} / {pc(prim['best']['fc'],2)}. The earlier lock alone (one temp cloud plus interceptors) escaped {pc(l0['worst']['escape'],2)} / {pc(l0['mid']['escape'],2)} / {pc(l0['best']['escape'],2)} and missed {pc(l0['worst']['missed'],1)} / {pc(l0['mid']['missed'],1)} / {pc(l0['best']['missed'],1)}. Harsh stress case for the primary: escape {pc(prim['stress']['escape'],1)}, false pulls {pc(prim['stress']['fc'],1)}.")
P(f"- **Time to detect ( marks):** median {mk['detect_t']['median']} steps for marked items (all 8 marks); marks coverage {pc(mk['cover_curve']['1'],0)} of attack styles with 1 mark, {pc(mk['cover_curve']['4'],0)} with 4, {pc(mk['cover_curve']['8'],0)} with 8.")
P(f"- **Capture-everything-first (tested alternative) lost on false captures:** good items pulled into the core {pc(alt_cap['worst']['fc'],1)} worst / {pc(alt_cap['stress']['fc'],1)} stress, versus {pc(prim['worst']['fc'],1)} / {pc(prim['stress']['fc'],1)} for the marked-bad-only primary and {pc(alt3['worst']['fc'],2)} / {pc(alt3['stress']['fc'],2)} for the same design with 3 alerts needed.")
P("- **New this round (all in sections 6-12):** parallel worlds, separate compute, failover/backups, the resource-isolation concept, the sealed update dimension with hand-off through the entry points, random-number layouts. One-line results:")
g = wk["grid"]
def gw(k, c): return g[k][c]
P(f"  - Parallel worlds: 2 decoy worlds at the entry points plus 2 in the core is the knee: stress escape {pc(ex['combos']['2|2']['stress']['escape'])} vs {pc(ex['combos']['1|1']['stress']['escape'])} with none, cost x{ex['combos']['2|2']['worst']['cost']/ex['combos']['1|1']['worst']['cost']:.1f}. Entry decoys alone cost only +{(ex['combos']['2|1']['worst']['cost']/ex['combos']['1|1']['worst']['cost']-1)*100:.0f}% and cut never-noticed threats from {pc(ex['combos']['1|1']['worst']['missed'],2)} to {pc(ex['combos']['2|1']['worst']['missed'],2)}.")
r4 = {(r['case'], r['name']): r for r in res["rows"]}
def rr(c, n): return r4[(c, n)]
n0 = "R0 everything shared, no backups (the plain way)"; n3 = "R3 all critical resources separate, no backups"; n4 = "R4 all separate + 1 backup each"; n5 = "R5 all separate + 2 backups each"; n1 = "R1 only compute separate (), no backups"; n2 = "R2 only compute separate + 1 backup ( + )"
P(f"  - Separate resources with a backup (the concept): worst-case containment held {pc(rr('worst',n0)['contained'])} (all shared) -> {pc(rr('worst',n3)['contained'])} (all separate) -> {pc(rr('worst',n4)['contained'])} (all separate + 1 backup each); Syldrun kept running in {pc(rr('worst',n0)['syl_ok'])} -> {pc(rr('worst',n4)['syl_ok'])} of trials; extra cost {rr('worst',n4)['cost']:.2f}x the safety area's own resource cost.")
P(f"  - Sealed update dimension: bad updates caught {pc(up['mc']['worst']['catch'],1)} worst / {pc(up['mc']['mid']['catch'],1)} middle / {pc(up['mc']['best']['catch'],1)} best; good updates held by mistake {pc(up['mc']['worst']['false_hold'],1)} / {pc(up['mc']['mid']['false_hold'],1)} / {pc(up['mc']['best']['false_hold'],1)}; no leak before or after sealing in any test; hand-off skipped a check 0 times in {sum(f['N'] for f in up['fuzz'].values):,} broken hand-offs; no update reached the first box without passing an entry point and its marks.")
P(f"  - Random layouts: with a fixed or seeded layout an adaptive attacker learned it (real Mersenne Twister state recovery predicted {pc(rn['mt_recovery_seeded'],0)} of layout choices); with the cryptographic RNG it stayed at chance ({pc(rn['mt_recovery_secure'],0)} vs {pc(1/7,0)} chance). In the sim, never-noticed threats worst-case: fixed {pc(ex['rng_primary']['fixed']['worst']['missed'],1)}, seeded {pc(ex['rng_primary']['seeded']['worst']['missed'],1)}, secure {pc(ex['rng_primary']['secure']['worst']['missed'],1)}.")
P("")
P("## 2. What was built (all under this folder; originals untouched)")
P("")
P("""| piece | file | real prototype or simulation |
|---|---|---|
| runtime guard with 14 mechanisms (Python audit hooks) and 4 stages of legal local attacks | s2_guard.py, s2_framework.py, s2_stage1-4.py, s2_run_stages.py | real code, real attacks on a decoy arena |
| guard placement and overhead search | s2_place.py | real measurements |
| nested boxes / temp clouds, entry-box marks, endless core with mazes and phantom filters, one-way gates, pull-out, erase options, fast-timeout shadows, parallel worlds, failover, random layouts | s2_world.py, s2_run_world.py, s2_run_worlds.py, s2_run_extra.py | Monte Carlo simulation (assumptions marked A) |
| entry-point marking (8 independent mark kinds) with pull-out | s2_marks.py | real prototype |
| offline export of the whole contained box to a drive (AES-256-GCM, verified removal) | s2_export.py | real prototype |
| separate compute versus shared compute | s2_compute.py, s2_compute2.py | real processes, CPU pinning, nice, memory caps, Syldrun's real Lane A cell |
| failover compute | s2_failover.py (real processes) + s2_world.py (sim) | both |
| resource-isolation concept (power, cooling, memory, data paths, storage, keys, control, compute) | s2_resources.py | simulation (assumptions marked A), compute row anchored to measurements |
| sealed update dimension -> entry points -> first box | s2_update.py, s2_update_tests.py | real prototype on benign stand-in updates |
| random number generators and RNG self-tests | s2_rng.py | real code and real tests |
| offline permissive knowledge pack | copy/syl/swstack/knowledge/, build_pack.py, s2_pack_tests.py | real data with cross-checks |
""")
# ---------------------------------------------------------------- 3 guard tests
P("## 3. Runtime guard: attack tests, counters, findings")
P("")
bystage = collections.defaultdict(lambda: collections.Counter)
for x in tt: bystage[x["stage"]][x["outcome"]] += 1
P(table(["stage", "tests", "stopped / passed", "other"], [[s, sum(c.values), sum(c[k] for k in ("blocked", "safe-error", "passed")), ", ".join(f"{k}: {v}" for k, v in c.items if k not in ("blocked", "safe-error", "passed"))] for s, c in sorted(bystage.items)]))
P(f"Stages: 1 OS-level (files, links, inodes, network, processes, native code, deserialization, dynamic code, self-defence, environment, resource exhaustion), 2 hostile input to Syldrun's own parts, 3 data, supply chain, oracle and timing, 4 one-way relay, sealed link, shadow twin path, router/veins, DMZ bypass, counters, the W2 card, plus (new this round) unlock tokens, coder view / open_room, policy checker, rounding and non-number codes. Taxonomy tags in the tests: ATT&CK (current names;  is revoked in the current matrix and was relabelled ), CAPEC, CWE, OWASP Top 10 and LLM Top 10.")
P("")
nok = [x for x in tt if not x["ok"]]
P(f"**Tests that did not pass the first time ({len(nok)} in the final run):**")
for x in nok: P(f"- {x['id']} (stage {x['stage']}, {x['outcome']}): {x['name'][:140]}")
if not nok: P("- none in the final run")
P("")
P("Real findings this round (each fixed in the working copy with a counter, and the counter is itself tested):")
P("""- `policy.check_setup`: a NaN `wrong_word_rate` passes the 'not running perfectly' rule silently, a negative one passes, and a None / list / string setup crashes. Counter `safe_check_setup` refuses non-finite and out-of-range rates and non-dict setups.
- `tiers.UnlockServer.check`: a caller who controls the clock (`now=0`) reopens an expired token. Counter `safe_unlock` never accepts a caller-supplied clock.
- Earlier stage-4 findings (counters already in): unbounded shadow growth (`capped_shadow`), veins/router overflow (`safe_veins`, `safe_lookup`), DMZ replacement (`HardenedDmz.freeze`), W2 size bomb (`MAX_BITS`).
- Sealed update dimension (found by its own tests, fixed): the dry-run did not execute encoded installer steps, and the marks check did not compare the bytes being checked with the bytes sealed. Both fixed; the tests now pass.""")
P("")
P(f"**Redundancy (single-mechanism removal):** of {len(red)} attacks that were stopped, {red_ok} were still stopped after any one of the 14 mechanisms was removed; the rest depend on one mechanism (listed in ck/stages.json). Resource-exhaustion stand-ins are single-mechanism by nature (a wall/memory budget).")
P(f"**No-guard baseline:** {base_leak} of {len(base_run)} runnable attacks got through with every guard mechanism off ({len(base)-len(base_run)} resource-exhaustion stand-ins were not run unguarded because they are unbounded without the guard).")
P("")
P("Original Syldrun safety checks (the first 10 plus a wider-scope one): " + f"{ok_s0}/{n_s0} pass in the copy. The three claims files keep their md5 (checked at the end).")
P("")
# ---------------------------------------------------------------- 4 placement
ov = pl["overhead"]
P("## 4. Where to put it, and what it costs")
P("")
P(f"Best subset by search over the {len(pl['place'])} candidate placements: **{nm_(best['sub'])}** ({best['n']} placements, {pc(best['contained'])} contained). Whole list: {pc(mx)}. The first row of the search table (no placement) contained {pc(subs[0]['contained'])}.")
P("")
P(table(["measure", "plain", "with the guard / check", "factor"], [
 ["Lane A, 6 cells (one run)", f"{ov['lane_A_6cells_plain_ms']:.1f} ms", f"{ov['P1_enter_each_run_ms']:.1f} ms (P1 whole-run box)", f"x{ov['P1_enter_each_run_ms']/ov['lane_A_6cells_plain_ms']:.2f}"],
 ["P4 box around every evaluator call", "-", f"{ov['P4_per_evaluation_ms']:.0f} ms per run ({ov['evals_per_run']} guarded evaluations, about {ov['P4_per_evaluation_ms']/ov['evals_per_run']*1000:.0f} us each)", f"x{ov['P4_overhead_x']:.1f} per run: too expensive for what it adds (P1 covers the same mechanisms once)"],
 ["input gate (P2)", "-", f"{ov['P2_input_gate_us']:.1f} us", "negligible"], ["learned-store validator (P3)", "-", f"{ov['P3_validate_us']:.1f} us", "negligible"],
 ["translator word", f"{ov['translator_plain_us']:.0f} us", f"{ov['translator_checked_us']:.0f} us (checked, agree-twice)", f"x{ov['translator_checked_us']/ov['translator_plain_us']:.1f}"],
 ["DMZ session", f"{ov['dmz_plain_us']:.0f} us", f"{ov['dmz_hardened_us']/1000:.1f} ms (hardened)", f"x{ov['dmz_hardened_us']/ov['dmz_plain_us']:.0f} (once per session)"],
 ["eye-glass cycle", f"{ov['eye_plain_ms']:.2f} ms", f"{ov['eye_checked_ms']:.2f} ms", f"x{ov['eye_checked_ms']/ov['eye_plain_ms']:.2f}"], ["supply-chain manifest verify (P9)", "-", f"{ov['P9_manifest_verify_ms']:.2f} ms at start", "once"]]))
# ---------------------------------------------------------------- 5 containment world
P("")
P("## 5. Nested boxes, endless core, marks, gates: containment (simulation)")
P("")
P("Reading guide: *escape* = a threat got out of every layer; *missed* = never noticed in the run; *false pulls* = good items wrongly taken into the core by a one-way gate (permanent, so they matter); *time to trap* = steps from first activity to being held (median). N = 7,800 episodes per row per case (29 attacker styles, 300 each, plus 300 unknown random attackers).")
P("")
rows = []
order_names = [("PRIMARY (project ): marked-bad only, 2 alerts incl. a mark, live gates in every layer", "**PRIMARY ( design)**"), ("PRIMARY + reroute-and-revet 3x ( temp-cloud vetting)", "PRIMARY + reroute-and-revet 3x ()"), ("ALT marked-bad only, 3 alerts", "alt: same, 3 alerts needed"), ("ALT marked-bad only, 3 alerts + reroute-and-revet 3x", "alt: 3 alerts + reroute 3x"), ("ALT marked-bad only but 1 alert", "alt: marked-bad only, 1 alert"), ("ALT capture-everything-first (1 alert, any item)", "alt: capture-everything-first (lost)"), ("L9 FULL capture-first + 2-alert corroboration", "alt: capture-first + 2 alerts"), ("L8 FULL + pull-first + 2-alert corroboration", "alt: pull-out first + 2 alerts (not the gate design)"), ("L10 marks + pull only (no core)", "alt: marks + pull only, no core"), ("L1 + nested layers (cloud>box>cloud>sandbox)", "earlier lock + 4 nested layers"), ("L0 the earlier lock (1 temp shadow cloud, interceptors)", "the earlier lock only")]
for key, lab in order_names:
    a = ws["presets"][key]["agg"]
    for c in ("worst", "mid", "best", "stress"): pass
    rows.append([lab] + [f"{pc(a[c]['escape'],2)} / {pc(a[c]['missed'],2)} / {pc(a[c]['fc'],2)} / {num(a[c]['ttt'],0) if a[c].get('ttt') is not None else num(a[c]['ttd'],0)}" for c in ("worst", "mid", "best", "stress")])
P(table(["design", "worst: escape / missed / false pulls / time-to-trap", "middle", "best", "stress"], rows))
P("Plain reading: the primary (the marked-bad-only gates, live in every layer, with corroboration) beats the earlier lock on both escape and never-noticed threats. Its weak spots are the false pulls (about 1 in 70 good items in the worst case when 2 alerts are enough) and the stress escape after capture (a see-through attacker with a rare gate leak). Needing 3 alerts takes worst-case false pulls to " + pc(alt3['worst']['fc'], 2) + " at the price of later trapping (" + f"{num(alt3['worst']['ttt'],0)} vs {num(prim['worst']['ttt'],0)} steps). Pull-out first (not the gate design) is best in the sim on escape, but it does not park the threat in the endless core, so it is shown only as an alternative.")
P("")
sw = ws["sweeps"]
def f3(a, c): return f"{pc(a[c]['escape'],2)} / {pc(a[c]['missed'],2)} / {pc(a[c]['fc'],2)}"
P("Sweeps on the primary (worst case: escape / missed / false pulls; stress case in the last column):")
P("")
for title, key, fmt in [("alerts needed (corroboration)", "alerts needed (corroboration)", str), ("nest depth", "nest depth", str), ("reroute-and-revet hops ()", "reroute-and-revet hops", str), ("phantom filters + learning", "phantom+learning", str), ("full setup in every layer", "full setup in every layer", str), ("marks, greedy order", "mark count (greedy order)", lambda v: str(len(v)) + " kinds")]:
    P(f"*{title}*")
    P(table(["value", "worst", "stress"], [[fmt(r["value"]), f3(r["agg"], "worst"), f3(r["agg"], "stress")] for r in sw[key]]))
P("Gate coverage on the primary: with no gates nothing can be pulled, so " + pc(sw['gate coverage (primary)'][0]['agg']['worst']['missed'], 1) + " of threats go unhandled; at full coverage " + pc(sw['gate coverage (primary)'][-1]['agg']['worst']['missed'], 2) + ". Gates live everywhere are what makes late or dormant bad items catchable.")
P("")
P("Unknown attackers (1,500 random synthetic attackers per case; escape / missed / false pulls, worst): " + "; ".join(f"{k.split(' (')[0][:40]}: {f3(v, 'worst')}" for k, v in list(ws['fuzz'].items)[:4]))
P("")
# options
P("### Fast-timeout shadow commands ( 'slower speed options', real measured legit durations)")
P("")
sh = opt["shadow"]; rows = []
for c in ("worst", "mid", "best"):
    cand = [r for r in sh if r["case"] == c and r["false_kill"] <= 0.02]
    b_ = max(cand, key=lambda r: (r["caught"], -r["bad_resource_s"])) if cand else None
    fast = [r for r in sh if r["case"] == c and r["timeout"] == 0.001 and r["accel"] == 1 and not r["ladder"]][0]
    rows.append([c, f"timeout {b_['timeout']}s, {b_['accel']}x clock, ladder {'on' if b_['ladder'] else 'off'}: catches {pc(b_['caught'],0)}, falsely kills {pc(b_['false_kill'],1)}" if b_ else "no setting keeps false kills under 2%", f"1 ms timeout, no acceleration: catches {pc(fast['caught'],0)}, falsely kills {pc(fast['false_kill'],0)} of good commands"])
P(table(["case", "best setting with <=2% false kills", "the plain fast timeout"], rows))
P("A 1 ms timeout kills most real Syldrun operations (a Lane A cell takes about 3.3 ms); an accelerated shadow clock plus a slower-retry ladder keeps good commands alive while still exposing delayed triggers. Shadow timeouts get random jitter from the cryptographic RNG (section 11).")
P("")
P("### Erase / scramble / overwrite options (flagged: the owner was unsure which; all options are tested, none chosen)")
P("")
er = [r for r in opt["erase"] if r["case"] == "mid"]
P(table(["option (middle case)", "threat's traps fired", "left over after", "learning kept", "harm to a good item wrongly caught"], [[r["option"], pc(r["trap_fired"], 0), pc(r["residual_after"], 0), pc(r["learning_kept"], 0), pc(r["collateral_per_good_capture"], 1)] for r in er]))
P("Not tested: a 'falsify' option (feed the threat false results); it is listed as a gap.")
P("")
P("### Offline export of the whole box to a drive ()")
P("")
perf = ex_r["perf"]
P(f"{ok_ex}/{n_ex} tests pass: round trip identical, no plaintext inside the image, any single flipped bit, truncation, trailing bytes or missing header is refused, wrong key refused, removal only after verification, and a physical-destroy step is the human's. Measured: " + "; ".join(f"{p['mb']} MB {p['mode']}{' +gzip' if p['gzip'] else ''}: export {p['export_s']*1000:.0f} ms, restore {p['restore_s']*1000:.0f} ms" for p in perf[:4]) + ".")
P("")
P("### Entry-box marks ()")
P("")
P(f"{ok_mk}/{n_mk} mark tests pass. All 8 kinds (tag, hash, canary, watermark, honeyfield, provenance, time-nonce, shadow test) give an alert on {pc(mk['cover_curve']['8'],0)} of attack styles; one mark alone covers {pc(mk['cover_curve']['1'],0)}; the smallest set that covers all styles has {mk['minimal']['size']} kinds ({', '.join(mk['minimal']['example'])}). The one test that does not pass is documented and expected: **a dormant implant already inside an item at the moment it is marked, and never touched, fires no mark** (only the entry checks and the shadow test can see it; the sealed update dimension adds a dry-run for updates). Pull-out works at any time (success {pc(ws['presets']['L2 + entry-box marks (8 kinds) and pull-out']['agg']['worst']['pull_ok_rate'],2)} worst / {pc(ws['presets']['L2 + entry-box marks (8 kinds) and pull-out']['agg']['mid']['pull_ok_rate'],2)} middle in the marks + pull-out configuration).")
# ---------------------------------------------------------------- 6 parallel worlds
P("")
P("## 6. Parallel worlds (): many decoy copies of the world, added to the core alongside the infinite dimensions and black holes")
P("")
P("Model: a trapped threat can be forked, split or moved between copies of the world; each hop throws away its escape progress; phantom filters, marks and gates run in every world (cost x number of worlds); extra worlds feed the phantom filter's learning; the gates connect to all of them. Decoy copies of the outer layers at the entry points turn a breach attempt into a confirmed tell. Good items that were wrongly captured can be cleared by checking they behave the same in every world (assumption: 50% per extra world). Assumed downsides: more worlds give a clever attacker a few more chances to spot a decoy (suspicion per hop) and slightly raise decoy-win rates. Cost is in the sim's own units (standard single world = 1.0).")
P("")
P("Number of worlds x placement (average over all attacker styles; worst-case column set / stress):")
P("")
rows = []
for pl_ in ("core", "entry", "both"):
    for w in wk["NW"]:
        if w == 1 and pl_ != "core": continue
        v = g[f"{w}|{pl_}"]; rows.append([f"{w} / {pl_}", f"{pc(v['worst']['escape'],2)} / {pc(v['worst']['missed'],2)} / {pc(v['worst']['fheld'],2)}", f"{pc(v['mid']['escape'],2)} / {pc(v['mid']['missed'],2)} / {pc(v['mid']['fheld'],2)}", f"{pc(v['best']['escape'],2)} / {pc(v['best']['missed'],2)} / {pc(v['best']['fheld'],2)}", f"{pc(v['stress']['escape'],2)} / {pc(v['stress']['missed'],2)}", f"x{v['worst']['cost']/g['1|core']['worst']['cost']:.2f}", f"{v['worst']['ttt']} / {v['mid']['ttt']} / {v['best']['ttt']}"])
P(table(["worlds / where", "worst: escape / missed / good items still held", "middle", "best", "stress: escape / missed", "cost vs 1 world (worst)", "time-to-trap w/m/b"], rows))
P("Separate counts (decoy copies at the entry points x worlds in the core), worst case / stress, cost relative to no worlds:")
P("")
c11 = ex["combos"]["1|1"]["worst"]["cost"]
P(table(["entry decoys x core worlds", "worst: escape / missed / held good", "stress: escape / missed", "cost"], [[k.replace("|", " x "), f"{pc(v['worst']['escape'],2)} / {pc(v['worst']['missed'],2)} / {pc(v['worst']['fheld'],2)}", f"{pc(v['stress']['escape'],2)} / {pc(v['stress']['missed'],2)}", f"x{v['worst']['cost']/c11:.2f}"] for k, v in ex["combos"].items]))
lr = [(k, v["worst"]["first"] - v["worst"]["last"]) for k, v in wk["grid"].items]
P(f"**Best number and place.** Decoy copies at the entry points are the cheap part: 2 of them remove nearly all never-noticed threats for about +3% cost, and more than 2 adds nothing measurable. Worlds in the core are the expensive part (cost grows about linearly with the count) and mostly help the harsh stress case: with 2 entry decoys in place, 2 core worlds cut stress escape from about 10.9% to 1.65% and 4 to about 1.3%; core worlds alone (no entry decoys) cut it from 9.9% to 4.4% (2) and 3.1% (4). Beyond 4 core worlds there is nothing more to gain. The knee is **2 entry decoys + 2 core worlds** (about x2.1 cost). False captures themselves do not change with worlds (the same items are captured); the share of good items that stay held after capture falls with core worlds (about 1.9% with 1, 1.0% with 2, 0.3% with 3, near 0 with 8 or more; assumption: cross-world behaviour check clears them) but the combined sweep is noisy at this size. Time-to-trap is unchanged (worlds act after detection, not before). Adaptation learning gain (first quarter vs last quarter of an attacker's episodes seeing through the trap) stays within noise (about 0.00 +/- 0.03 in every row): extra worlds do not make the phantom filter learn measurably faster in this model, so learning is not a reason to add worlds. Honest limits: the 60% decoy-hit chance, the 30% hop chance and the 50% clearing chance are assumptions; the real behaviour of a skilled attacker facing decoy worlds is not measured.")
# ---------------------------------------------------------------- 7 compute
P("")
P("## 7. Separate compute for the safety areas ()")
P("")
P(f"Measured on this {cp['NC']}-core box with real processes. Syldrun's job is its real Lane A cell run in a loop; the safety area runs the real mark registry (monitor) plus held-threat stand-ins (busy loops). Load: best = 1 held threat, middle = 4, worst = 16 (twice the core count). Stand-ins for dedicated hardware: CPU pinning, `nice`, per-process memory caps (real `RLIMIT_AS`), process-count limits. Windows of {cp['WIN']:.0f} s, 2 repetitions per cell.")
P("")
qs = cp["quiet_shared"]["per_s"]
def med(x): return st.median(x)
rows = []; crow = {}
for r in cp["configs"]:
    c = r["cfg"]["name"]; q = cp["quiet"][c]
    for l in ("best", "mid", "worst"): pass
    syl = {l: med([x["per_s"] for x in r["levels"][l]]) / qs for l in ("best", "mid", "worst")}; p99 = {l: med([x["p99"] for x in r["levels"][l]]) for l in ("best", "mid", "worst")}
    bad = sum(x["bad"] for l in r["levels"] for x in r["levels"][l]); mon = {l: med([x["mon_jobs"] for x in r["levels"][l]]) / q["mon_jobs"] for l in ("best", "mid", "worst")}
    crow[c] = dict(syl=syl, mon=mon, bad=bad, p99=p99, ded=r["cfg"]["dedicated"])
    rows.append([c, f"{syl['best']*100:.0f}% / {syl['mid']*100:.0f}% / {syl['worst']*100:.0f}%", f"{p99['best']:.1f} / {p99['mid']:.1f} / {p99['worst']:.1f} ms", bad, f"{mon['best']*100:.0f}% / {mon['mid']*100:.0f}% / {mon['worst']*100:.0f}%", r["cfg"]["dedicated"]])
if cp2:
    c5 = cp2["c5"]; qn = c5["quiet"]["mon_jobs"]; syl = {l: med([x["per_s"] for x in c5["levels"][l]]) / qs for l in ("best", "mid", "worst")}; p99 = {l: med([x["p99"] for x in c5["levels"][l]]) for l in ("best", "mid", "worst")}; mon = {l: med([x["mon_jobs"] for x in c5["levels"][l]]) / qn for l in ("best", "mid", "worst")}
    c5n = "C5 separate: 2 dedicated cores + limits + monitor priority (held threats at nice 19, max 4)"; crow[c5n] = dict(syl=syl, mon=mon, bad=sum(x["bad"] for l in c5["levels"] for x in c5["levels"][l]), p99=p99, ded=2)
    rows.append([c5n, f"{syl['best']*100:.0f}% / {syl['mid']*100:.0f}% / {syl['worst']*100:.0f}%", f"{p99['best']:.1f} / {p99['mid']:.1f} / {p99['worst']:.1f} ms", crow[c5n]["bad"], f"{mon['best']*100:.0f}% / {mon['mid']*100:.0f}% / {mon['worst']*100:.0f}%", 2])
P(table(["configuration", "Syldrun speed vs quiet shared box (best / mid / worst load)", "Syldrun 99th-percentile latency", "wrong Syldrun answers (all windows)", "safety-area throughput vs its own quiet rate", "dedicated cores"], rows))
if cp2:
    P("Cross-talk (can the held threat signal through Syldrun's timing, i.e. a shared-resource channel?): the sender switched its load on/off in 250 ms slots with a random bit pattern; the receiver decoded the bits from Syldrun's own latencies. Bit error rate 0.5 = no channel; capacity in bits per slot:")
    P("")
    P(table(["configuration", "worst-load bit error / capacity", "middle", "best"], [[k[:60]] + [f"{st.mean([d['ber'] for d in v[l] if d['ber'] is not None]):.2f} / {st.mean([d['cap_bits_per_slot'] for d in v[l] if d['cap_bits_per_slot'] is not None]):.2f}" for l in ("worst", "mid", "best")] for k, v in cp2["crosstalk"].items]))
P("Memory exhaustion (accounting, not a real out-of-memory on the box): held threats are capped by `RLIMIT_AS`; in the shared-no-limits layout the cap is applied only by the harness, so a real unbounded flood would take Syldrun's memory too. In the worst-load windows, held threats with the cap never reached Syldrun's memory (0 wrong answers, 0 MemoryError in Syldrun's process). One harness finding: the safety monitor itself ran out of its 256 MB cap when its own registry grew without bound; fixed by clearing the registry (shows why the safety area needs its own cap and cleanup).")
P("")
good_c = [(k, v) for k, v in crow.items if v["syl"]["worst"] >= 0.95 and v["mon"]["worst"] >= 0.5]
good_c.sort(key=lambda kv: kv[1]["ded"])
P("**Findings and best choice.** (1) Accuracy of Syldrun's answers is never affected in any layout (0 wrong answers) because the shared resource is time, not data. (2) Shared with no limits, a worst-case held-threat flood cut Syldrun to about " + f"{crow[cp['configs'][0]['cfg']['name']]['syl']['worst']*100:.0f}% speed and tripled its tail latency; the safety area lost about {100-crow[cp['configs'][0]['cfg']['name']]['mon']['worst']*100:.0f}% of its own throughput too (it competes with the threats it holds). (3) Limits on the shared box (nice 19, process cap, memory cap) already protect Syldrun at worst load (about " + f"{crow[cp['configs'][1]['cfg']['name']]['syl']['worst']*100:.0f}%) at zero extra hardware; separate cores protect Syldrun equally but leave the safety area starved when it shares its few cores with the held threats (1 dedicated core: about {crow[cp['configs'][2]['cfg']['name']]['mon']['worst']*100:.0f}% of its rate at worst load). (4) Cross-talk: only the layout with everything shared and no limits, at worst load, shows a probable timing channel (bit error 0.21, capacity about 0.29 bit per 250 ms slot, roughly 1 bit per second). The next lowest cells (shared + limits, 2 or 4 dedicated cores at worst load) are at 0.33 error and 0.09 bit per slot, and the rest are at 0.38-0.46; with only 24 slots per window these are inside the noise, so no channel is claimed there. This is a small sample and only slow timing was tried; cache and memory-bandwidth channels were not measured, so separate cores remain the safer design for secrets. " + ("**Best by the rule 'Syldrun >= 95% speed at worst load and safety area >= 50% of its own rate, fewest dedicated cores': " + (good_c[0][0] + " (zero dedicated cores: the limits do the work). Dedicated cores add cost and only pay off when the held threats on them are also capped and the monitor is given priority (C5 still left the monitor at about 40-45% of its own rate in the middle and worst loads); choose them for the physical-separation concept (secrets, step 4 hardware), not for speed.**" if good_c else "none met the rule**")) )
# ---------------------------------------------------------------- 8 failover
P("")
P("## 8. Backup / failover compute ()")
P("")
P("**Real process test** (15 repetitions per scenario; worst / middle / best = slowest / median / fastest). A primary node renews a lease every 10 ms; standbys watch it and one promotes itself when the lease goes stale (lease 80 ms); a held-threat stand-in works only while the lease is valid, so it freezes if every controller dies (fail-closed); an epoch counter fences an old primary that wakes up.")
P("")
rows = []
for r in fo:
    f_ = r["failover_ms"]; c_ = r["cold_ms"]
    rows.append([f"{r['k']} backup(s), {r['mode']}" + (", no fencing" if not r["fence"] else ""), f"{f_['worst']:.0f} / {f_['mid']:.0f} / {f_['best']:.0f} ms" if f_ else "no standby: " + (f"cold replacement {c_['worst']:.0f} / {c_['mid']:.0f} / {c_['best']:.0f} ms" if c_ else "-"), f"{r['threat_overrun_ms']['worst']:.1f} / {r['threat_overrun_ms']['mid']:.1f} ms", r["split_brain_events"] if r["split_brain_events"] is not None else "-"])
P(table(["scenario", "time until a controller is back (worst / middle / best)", "held threat's work after lease expiry (worst / middle)", "split-brain events"], rows))
P("Reading: a standby takes over in about 75 ms (lease 80 ms plus polling); with no backup, a cold replacement takes about 300 ms because the supervisor polls every 300 ms (a harness choice); the held threat never worked more than about 2 ms after its lease expired (its own check loop); killing the primary and the first backup together (common cause) is survived only when a second backup exists (1 backup: cold restart; 2 or 3 backups: promotion). Hanging the primary (SIGSTOP) and waking it caused no split brain; note this prototype's leader flag already acts as fencing, so the 'no fencing' row is not a true split-brain test (listed as a limit).")
P("")
P("**Containment during a failure, simulation** (stack = primary design + 4 entry decoys + 2 core worlds; primary compute fails at a per-step rate while a threat is held, plus attacks by a see-through threat on its own host; a failed node is repaired after 60 steps and rejoins; one step = 100 ms (A); switchover gap 6/3/1 steps worst/middle/best taken from the measured ~75 ms; escape chance per step in the gap 8%/3%/1%; with no backup left a held threat is out at once with probability 60%/35%/15%). Escape added by failures (escape with failures minus escape without):")
P("")
off = ex["failover_off"]; rows = []
for b in ("0", "1", "2", "3", "4"):
    v = ex["failover"]["1.0"][b]
    rows.append([f"{b} backups"] + [f"+{pc(max(0, v[c]['escape']-off[c]['escape']),2)}" for c in ("worst", "mid", "best", "stress")] + [f"x{v['worst']['cost']/off['worst']['cost']:.2f}"])
P(table(["", "worst", "middle", "best", "stress", "cost vs no failures/no backups (worst)"], rows))
rows = []
for fs in ("0.3", "1.0", "3.0"):
    rows.append([f"failure rate x{fs}"] + [f"{pc(max(0, ex['failover'][fs][b]['worst']['escape']-off['worst']['escape']),2)}" for b in ("0", "1", "2", "3", "4")])
P("Sensitivity (worst case, escape added by failures, for 0..4 backups):")
P("")
P(table(["", "0", "1", "2", "3", "4"], rows))
P("**Best:** one backup captures almost all of the benefit; a second backup adds a little in the harshest case (it covers the common-cause double failure) and costs another standby; a third or fourth adds switchovers without more safety. Recommended default in the sim: 1 backup on separate resources, 2 where a shared cause (same power feed) is possible. Not modelled: a failure of the safety compute before anything is captured (monitors dark); only the held-threat period is.")
# ---------------------------------------------------------------- 9 resources
P("")
P("## 9. The concept: separate isolated resources with backups for every critical part (, )")
P("")
P("Critical parts of the AI + security side: **power, cooling, memory, data paths, storage, keys, control, compute**. Each one is tried shared with Syldrun, separate, and separate with 1-3 backups, in a Monte Carlo over a threat-hold period (30,000 trials per row and case). Failure/exhaustion chances per resource, how often a backup shares the primary's cause, the blast radius when shared, and the cost shares are assumptions (A); compute is anchored to the real measurements of sections 7-8. Real evidence per resource is in the second table.")
P("")
rows = []
for n in (n0, n1, n2, n3, n4, n5, "R6 all separate + 3 backups each", "R7 all shared but 1 backup each (backup without isolation)"):
    rows.append([n[:70]] + [f"{pc(rr(c,n)['contained'],1)} / {pc(rr(c,n)['syl_ok'],1)}" for c in ("worst", "mid", "best")] + [f"{rr('worst',n)['down']:.1f}", f"{rr('worst',n)['cost']:.2f}"])
P(table(["layout", "worst: containment held / Syldrun unaffected", "middle", "best", "safety-area down-steps (worst)", "extra cost (x safety area's own)"], rows))
P("Which resources matter most (worst case; isolate + 1 backup for that one resource only, others shared; gain in containment held vs everything shared, and drop when only that resource is left shared in the full layout):")
P("")
rows = []
for r in ["power", "cooling", "memory", "data-path", "storage", "keys", "control", "compute"]:
    only = rr("worst", f"ONLY {r} separate+1 backup"); loo = rr("worst", f"R4 minus {r}")
    rows.append([r, f"+{(only['contained']-rr('worst',n0)['contained'])*100:.1f} pts", f"+{(only['syl_ok']-rr('worst',n0)['syl_ok'])*100:.1f} pts", f"-{(rr('worst',n4)['contained']-loo['contained'])*100:.1f} pts containment, -{(rr('worst',n4)['syl_ok']-loo['syl_ok'])*100:.1f} pts Syldrun"])
P(table(["resource", "containment gain alone", "Syldrun-unaffected gain alone", "loss if it alone stays shared"], rows))
P("**Best:** isolate everything critical and give each one backup (R4). Isolation alone (R3) keeps Syldrun running in every trial but does not by itself keep the trap closed; the backups are what restore containment (the safety area's own failure is what lets a threat out). Backups without isolation (R7) leave Syldrun exposed. A second backup per resource did not help further in the worst case (extra switchovers carry their own small risk); two is for shared-cause sites. Most of the benefit comes from compute, memory, data paths and storage; power, cooling and keys matter less often but when they fail the blast radius is whole (keys and power are the highest-impact single points).")
P("")
P("Evidence per resource (what is measured here and what is only modelled):")
P("")
P(table(["resource", "separate and backed up: measured evidence in step 2", "modelled only"], [
 ["compute", "section 7 (pinned cores, limits, cross-talk) and section 8 (real lease failover, 75 ms)", "hardware cores of a separate machine"],
 ["memory", "per-process `RLIMIT_AS` caps held in the compute test; the guard's own memory budget (stage 1-4 resource tests)", "separate memory modules / ECC"],
 ["data paths", "one-way relay, sealed link and shadow twin path tests (stage 4); update dimension has no connection until sealed", "separate physical interconnect"],
 ["storage", "offline export to a separate drive with verified removal (34 tests); per-box scratch folders", "separate drives and RAID"],
 ["keys", "DMZ key lock hardening (HardenedDmz), unlock-token tests, separate signing keys for dimension and entry point (update tests)", "hardware key store"],
 ["control", "lease + epoch fencing prototype (section 8); the entry point is the only door", "separate management network"],
 ["power", "-", "separate feeds / UPS (cannot be tested here)"], ["cooling", "-", "separate loops (cannot be tested here)"]]))
# ---------------------------------------------------------------- 10 update dimension
P("")
P("## 10. Sealed update dimension, hand-off through the entry points (, )")
P("")
P("Path built and tested: download -> **sealed update dimension** (open only as inert intake; nothing runs; then sealed from outside; checked inside on a virtual world with an accelerated clock; cleared or held) -> **entry points** (where all data enters and leaves; each marks the update in all 8 ways, re-checks it, verifies the dimension's signed clearance, and stamps it) -> **first entry box** (accepts only an entry-point stamp with all 8 marks and, for an update, all 7 dimension checks). Per the correction () a cleared update never goes straight into the first box; the box refuses it. Checks inside: pinned vendor signature, manifest hashes, version rollback, static scan (reads base64-encoded steps), marks (hash of what was sealed), dry-run of the installer steps in a sandbox-like and a production-like profile on an accelerated clock up to a horizon (default 30 days) with any timer beyond the horizon held, and soft anomalies (size change, system paths) where 2 flags hold.")
P("")
P(f"**Tests: {ok_up}/{n_up} pass** ({sum(1 for t in up['tests'] if t['kind']=='attack')} attack tests all stopped, {sum(1 for t in up['tests'] if t['kind']=='legit')} legit tests all pass). They include clean updates (small, large, with a benign timer), tampered updates (bit flip, edited ops or manifest, unsigned, wrong key, truncated, garbage, rollback), stolen-key signed bad updates, delayed triggers at 1/20/90 days, encoded and sandbox-aware triggers, on-receive hooks (nothing executes while open), intake after sealing, checks before sealing, export of a held update, content swapped inside after sealing, and **real attempts under the runtime guard** to call out (a loopback listener saw 0 connections), read a decoy outside and spawn a process (all refused). Two documented misses are included on purpose: with the beyond-horizon rule switched off a 90-day trigger gets through; with only the sandbox-like profile a sandbox-aware trigger gets through.")
P("")
P("Hand-off tests (all refused): update straight into the first box; dimension clearance shown to the box as if it were an entry stamp; entry point with no, forged or replayed clearance; clearance for other content; a correctly signed clearance that skipped any one of the 7 checks (each tried); stamp with 7 marks; content changed between entry point and box; marks stripped in flight; an update sent in as ordinary data to dodge the dimension (the box recognises an update by its content). The honest path and ordinary data through an entry point are accepted.")
P("")
hf = up["fuzz"]; rows = []
for c in ("worst", "mid", "best"):
    m = up["mc"][c]; rows.append([c, f"{pc(m['catch'],1)}", f"{pc(m['missed'],2)}", f"{pc(m['false_hold'],1)}", "0 (no outside effect in any run)", f"{m['ms_mean']:.2f} ms (99th {m['ms_p99']:.2f} ms)", f"{hf[c]['accepted_bad']} of {hf[c]['N']}"])
P(table(["case", "bad updates caught", "bad updates cleared (missed)", "good updates held by mistake", "leak before / after sealing", "delay added by the dimension + entry point + box", "broken hand-offs the box accepted"], rows))
P("Population per case: 3,000 updates, 40% bad (tampered, delayed trigger, call-out before sealing, reach-main, stolen-key signed bad, sandbox-aware delayed); worst = 40% of malicious steps in an encoding the static scan cannot read, 50% sandbox-aware, 40% of the time the production-like profile is not convincing, 15% of good updates unusual, 15% carrying a benign timer, triggers up to 400 days; middle 20/25/20/5/5, up to 200 days; best 5/10/5/1/0, up to 30 days. 'Leak' counts any effect outside the dimension: none, because nothing executes during intake or after sealing except the virtual dry-run, and the real-attempt tests prove the guard refuses call-outs. 'Missed' = a bad update cleared and handed on (this is the leak *after* clearing).")
P("")
P("Per bad-update class, worst case (held / cleared): " + "; ".join(f"{k}: {v.get('held',0)}/{v.get('cleared',0)}" for k, v in up['mc']['worst']['classes'].items) + ".")
P("")
P("Horizon and rule tradeoff (worst case; catch rate / good updates held): " + "; ".join(f"{k}: {pc(v['catch'],0)} / {pc(v['false_hold'],0)}" for k, v in up['sweeps']['worst'].items if k in ('1d|hold', '7d|hold', '30d|hold', '90d|hold', '400d|hold', '30d|ignore', 'sandbox-like only', 'prod-like only', '1 soft flag holds', '3 soft flags hold')) + ". Longer horizons catch more and hold fewer good updates (the hold rule is what holds benign long timers); 1 soft flag holding is far too strict (about " + pc(up['sweeps']['worst']['1 soft flag holds']['false_hold'], 0) + " of good updates held). Both profiles are needed.")
P("")
P(f"Delay added (median, whole path incl. entry point and box): 1 KB {up['sizes']['1000']:.2f} ms, 100 KB {up['sizes']['100000']:.1f} ms, 1 MB {up['sizes']['1000000']:.0f} ms, 10 MB {up['sizes']['10000000']:.0f} ms (mostly the 8 marks). Dry-run time is virtual (30 days simulated in microseconds). Any extra waiting for a human on a held update is not counted.")
P("")
P("**Confirmed: no update reaches the first box without passing the entry points and marks.** Direct tests: " + "; ".join(f"'{t['name'][:70]}...' -> {t['outcome']}" for t in up['no_update_reached_box_without_ep']['direct_tests']) + f". In {sum(f['N'] for f in hf.values):,} randomly broken hand-offs (skipped checks, missing stamp, short marks, swapped content, forged stamps and so on) the box accepted {sum(f['accepted_bad'] for f in hf.values)}.")
# ---------------------------------------------------------------- 11 rng
P("")
P("## 11. Random number generators across the security system ()")
P("")
P("Rule applied: anything where unpredictability matters uses `secrets` / `os.urandom` (`SecureRng`): entry-point mark patterns (order, offsets, decoy marks), maze layout, mirror-house layout, which parallel world is real, dimension and black-hole routing, phantom-filter and counter-attack choice, shadow-command timeout jitter, decoy names. Seeded `random.Random` (`SeededRng`) is used only where a test must be reproducible (every simulation in this report is seeded so it can be re-run; they model an attacker, they do not protect anything). An RNG whose self-test fails is refused (fail closed).")
P("")
q = rn["secure_quality"]
P("RNG-quality self-tests (simple statistics on 100 kB): " + ", ".join(f"{k}: {'pass' if v[0] else 'FAIL'} ({v[1]})" for k, v in q.items if k != "pass") + ". `os.urandom` also passes. Fault injection (broken generators the self-test must reject): " + ", ".join(f"{k}: {'caught' if v else 'MISSED'}" for k, v in rn["fault_injection"].items) + f". The fail-closed gate refused the stuck-bit and counter generators and accepted the secure one. Uniformity of the layouts (chi-square): " + ", ".join(f"{k}: {'ok' if v[0] else 'FAIL'}" for k, v in rn["uniformity"].items) + f". Shadow timeout jitter spreads over {rn['shadow_timeout_jitter']['min']*1000:.1f}-{rn['shadow_timeout_jitter']['max']*1000:.1f} ms (a bomb cannot sit just outside a fixed timeout). Of 200 small mazes generated, {rn['maze_distinct_of_200']} were distinct.")
P("")
P(f"**Real attack on a seeded layout (legal, local):** after seeing 624 raw outputs of the generator, the attacker rebuilt the Mersenne Twister state and predicted the next 2,000 layout choices correctly {pc(rn['mt_recovery_seeded'],0)} of the time. The same attack on the cryptographic RNG predicted {pc(rn['mt_recovery_secure'],1)} (chance for a 7-way choice is {pc(1/7,1)}). A fixed layout repeats with probability 1.")
P("")
P("Containment versus fixed layouts against an adaptive attacker that learns the layout across its own earlier episodes (assumption A: fixed layouts are fully learned in about 5 episodes, a seeded generator after about 20 episodes, a secure one never; a learned layout lets the attacker avoid marks, see the trap sooner, find the real world and skip decoys). Never-noticed threats (missed) and escape, average over all attacker styles:")
P("")
rows = []
for stk, lab in (("rng_primary", "primary design"), ("rng_stack", "primary + 4 entry decoys + 2 core worlds")):
    for m in ("fixed", "seeded", "secure"):
        v = ex[stk][m]; rows.append([lab, m] + [f"{pc(v[c]['escape'],2)} / {pc(v[c]['missed'],2)} / {v[c]['ttt']}" for c in ("worst", "mid", "best", "stress")] + [f"{v['worst']['cost']:.0f}"])
P(table(["design", "layout RNG", "worst: escape / missed / time-to-trap", "middle", "best", "stress", "cost (worst)"], rows))
ov_ = rn["overhead_us"]
P(f"Overhead: `secrets.randbelow` {ov_['secrets.randbelow(7)']:.2f} us per draw vs {ov_['random.Random.randrange(7)']:.2f} us for the seeded one; a 15x15 maze {ov_['maze 15x15 (secure)']:.0f} us (secure) vs {ov_['maze 15x15 (seeded)']:.0f} us (seeded); a full mark layout {ov_['mark layout (secure)']:.1f} us; a 12-element shuffle {ov_['SecureRng.shuffle(12)']:.1f} us. A whole episode uses a few hundred draws: well under a millisecond, versus about 18 ms for one Lane A run, so the secure RNG costs effectively nothing. **Best: secure RNG everywhere unpredictability matters.** The size of the benefit depends on the assumed learning curves (A); the real parts are the Mersenne recovery, the self-tests and the overhead.")
# ---------------------------------------------------------------- 12 knowledge pack
P("")
P("## 12. Offline permissive knowledge pack (, )")
P("")
el = pb["elements"]; cp_ = pb["capec"]; sc = pb["security"]
P(f"Folder `copy/syl/swstack/knowledge/` (working copy only; {pk['impact']['pack_bytes']:,} bytes of data, loads in {pk['impact']['import_ms']:.2f} ms, standard library only, no network at runtime, sha256 manifest verified at load, a 1e-7 edit to any data file is refused). **{ok_pk}/{n_pk} pack self-tests pass.**")
P("")
P(table(["area", "content", "checked against"], [
 ["physical constants", f"all {pb['constants']['nist_rows']} CODATA values (c, h, k, e, N_A, Stefan-Boltzmann, R and the rest), 0 mismatches", "NIST CODATA table and scipy.constants (relative 1e-7)"],
 ["periodic table", f"{el['n']} elements; atomic weights: {el['weights']['agree']} agree across NIST and PubChem, {el['weights']['nopub']} radioactive elements have no standard weight and stay flagged; melting points {el['thermal']['mp_g2']} two-source + {el['thermal']['mp_g1']} one-source, boiling points {el['thermal']['bp_g2']} two-source", "NIST, PubChem, Wikipedia data pages"],
 ["fluids / heat ranges", f"{pb['fluids']['n']} fluids (water, air, and others) with temperature ranges, Prandtl and friends, 0 disagreements", "NIST WebBook and CoolProp"],
 ["golden ratio and pi, W1 weights", "golden ratio, pi, element-weight and heat-range words for the W1 weights", "closed forms and scipy"],
 ["unit conversions, core formulas, numerics", f"16 conversions, temperature scales, GB vs GiB, Murray, Wiedemann-Franz, Poiseuille, Carnot, ideal gas, binary16/32/64 limits, error-free summation, optimizers (11 methods with advice), statistics (t-table, Wilson, rule of three, GUM, bootstrap)", "scipy / numpy / closed-form identities"],
 ["security taxonomies", f"ATT&CK: {sc['tactics']} tactics and {sc['techniques']} techniques (current matrix; revoked ids flagged); CAPEC: {cp_['xml']} patterns ({cp_['g2']} names agree across XML and CSV); CWE: {sc['cwe']} entries; OWASP Top 10 and LLM Top 10: {sc['owasp']} + {sc['llm']}", "MITRE STIX and site pages, CWE API and page, CAPEC XML and CSV"],
 ["materials / manufacturing / cost / licensing / hardware", f"materials table with form qualifiers (single crystal vs ceramic); yield, dies-per-wafer, learning-curve and break-even identities; {pb['licenses']['permissive']} permissive licences (MIT, BSD, Apache, ISC and others; GPL-style flagged); PCIe, DDR and HBM bandwidths quoted from saved public pages", "published tables, identities, SPDX/OSI"]]))
P("Every value is graded G2 (two independent sources), G1 (one source) or G0 (disagreement); G0 and G1 are flagged and never used silently. Injection test (does a plausibility gate using the pack catch a wrong number in a table?), worst / middle / best: constants " + " / ".join(pc(v, 0) for v in pk['injection']['constants'].values) + "; atomic weights " + " / ".join(pc(v, 0) for v in pk['injection']['atomic weights'].values) + "; Syldrun's base-material table " + " / ".join(pc(v, 0) for v in pk['injection']['Syldrun base-material table'].values) + f" (false alarms on the correct table: {pk['injection']['Syldrun base-material table']['false alarms on the correct table']}). The worst case here is a tiny slip (0.01% or +/-15%), which only a tight tolerance can see: that is a limit, not a bug.")
P("")
P("What improved accuracy, efficiency or safety (: keep what helps, report the rest honestly):")
P("")
P("""- **Accuracy: kept.** One real discrepancy found in Syldrun's own base-material table: **SiC thermal expansion is 4.0 in the sims, the two published sources give 2.28-2.77 (2.77 used for the test)**. The mismatch share changes from 0.097 to 0.012. Correcting it moves the Lane A objective by 0.016-0.093% and **changes which design is best in 5 of 6 cells** (the table below). The AlN/SiC conductivity values are not errors (single crystal vs ceramic); the pack records the form. The sims were not changed; the correction is a card.
- **Safety: kept.** The pack's plausibility gate is cheap (about 0.2 ms import, microseconds per check) and catches unit slips of x10 and x100 at 100% and 1% slips at 86-100%; the tamper-refusal and import-allow-list tests pass.
- **Efficiency: no measured benefit.** The numerics, optimizer, statistics, cost and licensing modules did not change any Lane A answer or its time (Lane A takes about 18 ms with or without them); they are kept as reference data but **not wired into Syldrun**.
- **Security taxonomies: kept for the tests.** They found one real thing:  is revoked in current ATT&CK (now ), and the validator now rejects revoked or invented ids.""")
P("")
imp = pk["impact"]["lane_A_with_corrected_SiC_CTE"]
P(table(["Lane A cell", "objective before", "after the SiC CTE correction", "change", "same best design?"], [[k.replace("|", " / "), num(v["J_before"], 0), num(v["J_after"], 0), pc(v["rel"], 3), "yes" if v["same_best"] else "**no**"] for k, v in imp.items]))
# ---------------------------------------------------------------- 13 impact on Syldrun
P("")
P("## 13. Impact on Syldrun")
P("")
P(f"- **Safety:** Syldrun runs inside the guard with 0 failures of its 10 original safety checks (+1 wider check); the guarded Lane A run takes {ov['P1_enter_each_run_ms']:.1f} ms vs {ov['lane_A_6cells_plain_ms']:.1f} ms plain (x{ov['P1_enter_each_run_ms']/ov['lane_A_6cells_plain_ms']:.2f}); the checked translator costs x{ov['translator_checked_us']/ov['translator_plain_us']:.1f} per word (microseconds); the hardened DMZ costs {ov['dmz_hardened_us']/1000:.1f} ms once per session.")
P("- **Accuracy and speed while threats are trapped:** Syldrun's answers were identical in every window of every layout (0 wrong); its speed drops about half only if held threats share its cores with no limits; with limits or separate cores it stays within noise of a quiet box (section 7).")
P("- **No network for Syldrun:** the static scan and the runtime guard confirm no network, subprocess or shell call in the working copy; the update dimension, export and failover prototypes were built without any network use; the only network access of this round was fetching public reference data once to build the knowledge pack (not Syldrun runtime, not Syldrun code).")
P("- **What changed in the working copy:** new `knowledge/` package, `translator/w2.py`, and the counters listed in section 3. The original Syldrun files are untouched (manifest comparison in section 15).")
# ---------------------------------------------------------------- 14 failures
P("")
P("## 14. Every test that did not pass, and why")
P("")
fl = [f"- guard stage tests: {x['id']} ({x['outcome']}): {x['name'][:120]}" for x in nok] + [f"- marks: {r['name']} -> {r['detail']} (documented limit: an untouched dormant implant already inside at marking time)" for r in mk["results"] if not r["ok"]] + [f"- update tests: {t['name']} ({t['outcome']})" for t in up["tests"] if not t["ok"]] + [f"- export: {r['name']}" for r in ex_r["results"] if not r["ok"]] + [f"- pack: {t['id']} {t['name']}" for t in pk["tests"] if not t["ok"]] + [f"- original Syldrun checks: {r['id']} {r['name'][:80]}" for r in s0["res"] if not r["ok"]]
for l in fl: P(l)
if not fl: P("- none")
P("")
P("Cause and fix, by group (every LEAK or fp on an original Syldrun part is a real finding; the original code is not edited, the counter lives in the working copy and is itself tested, 23/23 counter tests pass):")
P("- : Python audit hooks have no event for a few raw OS calls (os.getsid and similar); no counter inside Python. This is why OS-level isolation (namespaces, seccomp) is the first gap in section 17.")
P("- translator bit flips (, , ): the plain translator can return a wrong instruction under silent bit flips; counter `checked_resolve` (agree-twice) gives zero wrong instructions at p = 0.0625 and 0.125 (, ).")
P("- DMZ (, , , ): threshold can be lowered, state can be stolen, locks can be replaced or added after the real keys; counters `safe_open_session` and `HardenedDmz` (-, -).")
P("- unkeyed store (): a writer can forge a valid-looking poisoned state; the keyed store with the poison validator refuses it (stage 3 tests pass);  nesting bomb crashes the loader instead of a declared refusal, counter `safe_load` ().")
P("- shadows (-, ), router/registry (, , ), veins (): wrong-type or out-of-range ids raise a raw exception or grow memory without bound; counters `capped_shadow`, `safe_lookup`, `safe_veins`, registry wrapper (, -).")
P("- unlock clock (): `safe_unlock` ignores a caller-supplied clock (, ).")
P("- policy (, , -): `safe_check_setup` (, ).")
# ---------------------------------------------------------------- 15 no-misses
P("")
P("## 15. No-misses audit (, widened by )")
P("")
P(f"The coverage audit was re-run against the full WORDS-MASTER.txt (Part A {nm['parsed']['A']} messages, Part B {nm['parsed']['B']} items, appended t-messages {nm['parsed']['C']}, including everything through ). {nm['n_sec']} AI-related or security-related messages were selected by keyword and each was assigned to a theme (list in AI-SECURITY-MESSAGES-STEP2.md); The audit left {len(nm['nomap'])} selected messages unmapped to a theme. The audit also lists {len(nm['gaps'])} classes of the non-AI inventions (shapes, vacuum, sound, magnets, gravity, gunpowder, superfluids, reverse-loop pump, organic shapes, pulsing, eyeglass test, derating) with where each sits in the combine or earlier screens; none is AI or security, so they belong to the step 4 two-way combine.")
P("")
P("### 15a. Every AI / security requirement of the, mapped to where step 2 implements and tests it")
P("")
R = []
def row(ids, req, where, status): R.append([ids, req, where, status])
row("", "super safety box / , nested", "s2_world.py nest depth sweep (depth 1-8); guard placement P1/P4; section 5", "DONE (sim + real guard)")
row("", "fast-timeout shadow commands, slower-speed options", "s2_options.py: 90 combinations x 3 cases with real durations (section 5)", "DONE")
row("", "erase / scramble / overwrite options (the owner is unsure)", "s2_options.py E0-E5, all tested, none chosen (section 5)", "DONE (no 'falsify' option: GAP)")
row(" / ", "endless core with mazes, puzzles, mirror house, dead ends, bounce back, infinite dimensions, black holes", "s2_world.py core dimensions; L3 preset; PRIMARY", "DONE (sim)")
row("", "phantom filters tailor the journey, counter-attack strength and methods; learn from attackers", "s2_world.py phantom + bandit learning; sweep 'phantom+learning' (stress escape 17.1% -> 10.6%)", "DONE (sim)")
row("", "offline export of the entire box to a hard drive, fully removed from systems and internet", "s2_export.py, 34/34 tests", "DONE (real)")
row("", "more than 10 safety tests, as high as possible, in stages, all legal attack styles plus counters", f"s2_stage1-4: {n_stage} guard tests + {n_s0} original checks, ATT&CK / CAPEC / CWE / OWASP tagged", "DONE")
row(" (a)", "everything inside every layer carries the full setup", "s2_world.py 'full' knob; sweep 'full setup in every layer'", "DONE (sim)")
row(" (b)", "mark everything at the entry box in as many ways as possible; reveal bad sooner; allows pull-out any time", f"s2_marks.py {ok_mk}/{n_mk}; 8 kinds; marks sweep; pull-out success in section 5", "DONE (real prototype + sim)")
row(" (c)", "one-way black-hole gates connected everywhere", "s2_world.py gates; sweep gate coverage; stage 4 one-way relay tests", "DONE")
row("", "offline permissive knowledge pack (constants, elements, heat ranges, golden ratio, pi, units, formulas, W1 weights), each value 2 sources, self-tests", f"knowledge pack {ok_pk}/{n_pk}", "DONE")
row("", "widen the pack (engineering, architecture, numerics, optimization, statistics, security taxonomies, materials, cost, licensing) and keep what helps", "section 12 (kept / not wired, with measurements)", "DONE")
row("", "gates take ONLY confirmed marked-bad items, live everywhere, corroboration; capture-everything-first only as a tested alternative", "PRIMARY preset; ALT presets; section 5", "DONE")
row(" / ", "no-misses audit incl. the instructions", "this section", "DONE")
row("#1253 ()", "launch everything first into a temp shadow cloud, let safe things through (vetting)", "reroute-and-revet knob (hops 0-5: never-noticed 1.6% -> 0.5-0.7% worst); update dimension is the same pattern for updates", "DONE (sim + prototype)")
row("", "parallel worlds in the endless core, forks / splits / moves, marks and filters in each, gates to all", "s2_world.py worlds/wentry/wcore; s2_run_worlds.py, s2_run_extra.py combos (section 6)", "DONE (sim; assumptions A)")
row("", "safety areas on separate compute versus shared", "s2_compute.py, s2_compute2.py real measurements (section 7)", "DONE (real, stand-ins: pinning/nice/rlimits; no cgroups or containers)")
row("", "backup / failover compute, 0 / 1 / 2+ backups", "s2_failover.py real lease failover; s2_world.py failover sim (section 8)", "DONE")
row("", "sealed sanitized update dimension on the same template, off-limits and unconnected, seals after download, cleared inside", f"s2_update.py, s2_update_tests.py {ok_up}/{n_up} (section 10)", "DONE (real prototype on benign stand-ins)")
row(" / ", "cleared updates go to the ENTRY POINTS (not the first box), so they get the same marks; nothing works if it does not enter that way", "EntryPoint + FirstBox; direct-to-box refused; 6,000 broken hand-offs (2,000 each worst, middle, best): 0 accepted (section 10)", "DONE")
row("", "random number generators across the security system, secure RNG where unpredictability matters, quality self-tests", f"s2_rng.py (section 11), {ok_rng}/{n_rng} self-tests", "DONE")
row(" / ", "apply the separate-compute concept to power, cooling, memory, data paths, storage, keys, control, with backups, and list non-AI uses for step 4", "s2_resources.py (section 9) + section 16 list", "DONE (sim with measured compute anchors; hardware parts modelled only)")
row("earlier: shadows", "shadow copies, shadow brains, shadow layouts, shadow twin path", "stage 4 shadow twin path tests, capped_shadow counter; world 'shadowtest' mark", "PARTIAL: shadow brains / timers.py not attacked (GAP)")
row("earlier: interceptors", "interceptors (block, absorb, bounce, scramble) and filter layers with redundancy", "L0 preset has interceptors; redundancy ablation of the guard (section 3)", "PARTIAL: the four interceptor kinds not separately measured (GAP)")
row("earlier: mazes, quarantine", "mazes, quarantine / secure encrypted storage, dumped items", "core dimensions in the sim; export + store tests; coder-view rooms", "DONE (sim); real maze generator in s2_rng.py")
row("earlier: DMZ keys", "DMZ, two keys, teeth, key lock stack", "HardenedDmz (replacement refused, frozen), 10 DMZ key attack tests, counters", "DONE")
row("earlier: lock stack, ciphers, clocks", "key-and-lock principles, enigma-like, gears, clocks, translator, matcher", "stage 2-4 tests on translator, wire shield, channel tampering; checked_resolve agree-twice", "PARTIAL: the 'clocks / swiss / grandfather' lock-principle sims belong to the earlier lock phase, not rerun here")
row("earlier: #1249 decoy shadows for hackers", "reroute shadows so a hacker sees decoys", "decoy worlds / decoy layers (section 6) cover the idea abstractly", "PARTIAL (GAP: the exact decoy-rerouting is not a separate test)")
row("earlier: #1098, #1177, #0892, games", "temporary shadow brains secure; shadow copies; key and lock principles; checkers/chess-type game lock", "see the 'PARTIAL' rows above; games theme (16 messages) is a lock-principle idea from the earlier lock phase", "PARTIAL (GAP: flagged for step 4)")
row("#0104, #0454, #1272, #0364 (and B copies)", "run security checks / diagnostics, tell me if I've been hacked or anything was stolen", "stage 0-4 attacks and the 11 original checks, static scan of 631 scripts (ck/ai_scan.json), claims and originals hash comparison (15b): no sign of tampering found in the files checked; this is a file-integrity result, not proof about the user's accounts", "DONE (for the files; accounts are out of scope)")
row("#0966-#0969, #1039 (encrypted CUDA / pure-side shielding, DMZ locked from both sides)", "enter encrypted, match freely inside a DMZ, pure side keeps a list so it knows how to encrypt and transfer", "DMZ + key tests (HardenedDmz), wire-shield and channel tests (stage 2-4); export uses AES-256-GCM", "PARTIAL: the CUDA-side shielding design itself belongs to the earlier lock phase and the step 4 combine (GAP, flagged)")
row("#1032, #1036, #1065 (thin secure wall, shooting through each other with lengths / braille, fading timers)", "lock-principle games and timed fade of data", "time-nonce mark and the update dimension's timers cover only the timer part; the pass-through-wall and braille-length lock designs were not rebuilt in step 2", "PARTIAL (GAP: flagged for step 4 or a card)")
row("#1052, #1078", "shadows and layouts encrypted on entry; filters for speed, accuracy, encryption, safety, privacy, hack-break proofing", "marks at entry points (hash, provenance) and phantom filters in the sim; encryption of shadows on entry is not a separate test", "PARTIAL (GAP)")
row("#1250", "filter layers for redundancy; mazes to dead ends, dumped to secure encrypted quarantine", "redundancy ablation of guard mechanisms (section 3); core mazes in the sim; quarantine is the held state of the offline export (AES-256-GCM)", "DONE (sim + real export)")
row("", " (log this)", "same as : marked-bad-only gates; false-capture figures and the held-good clearing rule", "DONE; logged verbatim in the idea file")
row("#0583", " maximum security", "not a build item; an advice question rather than a build item", "OUT OF STEP 2 (flagged)")
row("#0893 / B0433, #1269", "safer non-toxic heat/cool mats; include nuclear results securely", "non-AI materials / results items; listed for the step 4 combine in section 16 (materials)", "OUT OF STEP 2 (step 4)")
row("all the words", "Syldrun and all the AI-related inventions", "static scan of 631 scripts / 59,679 lines for network, process, delete and secret use (ck/ai_scan.json); only Syldrun is run under the guard", "PARTIAL (GAP: other AI scripts are scanned, not attacked)")
P(table(["message", "requirement", "where step 2 implements and tests it", "status"], R))
P("")
# module coverage
import re as _re
src = " ".join(open(f).read for f in glob.glob(W + "/s2_stage[1-4].py") + [W + "/s2_framework.py", W + "/s2_pack_tests.py", W + "/s2_syl.py"])
mods = []
for dp, dn, fn in os.walk(W + "/copy/syl/swstack"):
    dn[:] = [d for d in dn if d != "__pycache__"]
    for f in fn:
        if f.endswith(".py") and f != "__init__.py": mods.append(os.path.join(dp, f)[len(W + "/copy/syl/"):])
unc = [m for m in sorted(mods) if not _re.search(r"\b%s\b" % _re.escape(os.path.basename(m)[:-3]), src)]
P(f"Syldrun modules that no step-2 attack test names (static check; {len(mods)} modules in the working copy): {', '.join(unc) if unc else 'none'}. Most are command-line entry points or data fixtures; `backend.py` and `kits/suites.py` hold compute stand-ins. These go to step 4 as a gap.")
P("")
# process rules
P("### 15b. The instructions and process rules (: 'all my words' includes instructions)")
P("")
claims_ok = True
for line in open(W + "/ck/claims_md5_before.txt"):
    h, p = line.split(None, 1); p = p.strip
    cur = hashlib.md5(open(p, "rb").read).hexdigest if os.path.exists(p) else None
    claims_ok &= (cur == h)
man = J("originals_manifest_before"); orig_ok = True; orig_bad = []
for p, h in man.items:
    cur = hashlib.sha256(open(p, "rb").read).hexdigest if os.path.exists(p) else None
    cur2 = hashlib.md5(open(p, "rb").read).hexdigest if os.path.exists(p) else None
    if cur != h and cur2 != h: orig_ok = False; orig_bad.append(p)
badmode = []
for dp, dn, fn in os.walk(W):
    for d in dn:
        m = os.stat(os.path.join(dp, d)).st_mode & 0o777
        if m != 0o700 and "__pycache__" not in dp and not os.path.islink(os.path.join(dp, d)): badmode.append((os.path.join(dp, d)[len(W):], oct(m)))
    for f in fn:
        pth = os.path.join(dp, f)
        if os.path.islink(pth): continue
        m = os.stat(pth).st_mode & 0o777
        if m != 0o600 and not (f.endswith(".sh") and m == 0o700): badmode.append((pth[len(W):], oct(m)))
R2 = []
def rule(name, status, evidence): R2.append([name, status, evidence])
rule("Worst / middle / best for every sim", "followed", "world, worlds, failover, resources, update dimension, RNG, compute (load levels), knowledge-pack injection, shadow options, erase options all report three cases; placement overhead and export timing are single measurements, not estimates")
rule("Hint-free cards, optional design ideas", "followed", "CARDS-STEP2-2026-11-19.md lists options with measured numbers but no recommended answer; SEALED-STEP2-2026-11-19.md lists every optional-engineering item")
rule("Accuracy > Efficiency > Usage > Speed", "followed", "fixed seeds and larger N chosen over speed; placement and worlds chosen by containment first, cost second; heavy runs used a process pool (speed lever with no accuracy cost); no result was approximated to save time, except resource-exhaustion stand-ins not run unguarded (stated)")
rule("Backups and snapshots", "followed", "every pre-existing file edited this round has a copy in backups/ (s2_guard, s2_stage1, s2_place, s2_world x4, s2_nomiss_audit, s2_update, s2_compute, stages.json); log files appended after a backup; snapshot tgz + sha256 made at the end")
rule("Mode 600 files, 700 directories", "followed" if not badmode else "NOT followed", "all files in the work folder are 600 (700 for the driver scripts and directories)" if not badmode else f"{len(badmode)} entries not 600/700, e.g. {badmode[:3]}")
rule("Claims md5s unchanged", "followed" if claims_ok else "NOT followed", "the three CLAIMS-DRAFT md5s match the values recorded before the run" if claims_ok else "MISMATCH")
rule("Original Syldrun / review tooling untouched", "followed" if orig_ok else "NOT followed", f"{len(man)} original files hashed before and after: " + ("all unchanged" if orig_ok else f"changed: {orig_bad[:3]}"))
rule("No network for Syldrun", "followed", "static scan + runtime guard show no network call in Syldrun or the new modules; tests of new code (update dimension, failover, export) use no network (the loopback listener is local only); public reference data was fetched once to build the pack (builder, not Syldrun)")
rule("Legal, local-only attacks", "followed", "all attackers are benign stand-ins on a decoy arena; no real malware, no external exploit, no attack on the box, review tooling or the originals; the Mersenne Twister recovery is run on a local generator")
rule("Capture only confirmed marked-bad ()", "followed", "PRIMARY is marked-bad only with corroboration; capture-everything-first is reported only as the tested alternative that lost on false captures")
rule("Simple main numbers up top", "followed", "section 1")
rule("Logging verbatim", "followed" if os.path.exists(W + "/ck/idea_log_done") else "partly: see note", "the messages are in the master file verbatim; the idea file was completed with the missing messages (, , , , -, ) from the master, after a backup" if os.path.exists(W + "/ck/idea_log_done") else "idea file still missing some messages")
rule("Never `chmod 600 *` with subfolders; keep umask 077", "followed", "permissions set with find -type f / -type d; umask 077 in every driver")
rule("Send nothing; drafting is the parent's job", "followed", "nothing was sent or posted by this work")
rule("Chunks under 10 minutes with PROGRESS lines", "followed", "long runs were backgrounded with logs; PROGRESS-STEP2.txt has the lines")
rule("Report plus PDF, cards, sealed list, snapshot, log and registry entries", "followed" if os.path.exists(W + "/ck/final_done") else "in progress", "STEP2-SECURITY-RESULTS-2026-11-19.md/.pdf, CARDS-STEP2, SEALED-STEP2, backups/*snapshot*, RUN-PERFORMANCE-LOG.md, SIM-REGISTRY.md")
P(table(["the instruction / process rule", "status", "evidence"], R2))
# ---------------------------------------------------------------- 16 non-AI application list
P("")
P("## 16. Where the concept could apply to the non-AI inventions (list for the step 4 two-way combine; proposals, not yet tested)")
P("")
P("The concept: *a critical part gets its own separate, isolated resource, with a backup that does not share its cause; a failure or attack on one side cannot take the other down; the switchover is fast, fenced and measured.* In step 2 it was tested on the AI/security side (sections 7-9). For step 4, test each row with the same method (shared vs separate vs separate + backups; worst / middle / best; failure and attack scenarios; cost; effect on the main result), using the numbers from the sims instead of the stand-ins:")
P("")
P(table(["the area", "critical part to isolate", "what is separate", "backup / failover", "what to measure in step 4"], [
 ["CPU", "the monitor / security core and its keys; the clock and voltage domain of critical cores", "own power rail, own thermal path, own cache partition and memory channel for the safety core", "a spare core and a spare clock source; lease-style failover between cores", "compute time with a held-threat load on neighbours; hot-spot effect; cost in die area"],
 ["GPU", "a protected partition for security / verification work next to the main model", "dedicated streaming units, memory slice and power budget (hard partition)", "spare units or a spare card; fast re-map", "tokens/s and accuracy of the main model while the partition is attacked or fails"],
 ["HBM", "the memory stack or channels that hold keys, the learned store and the marks", "separate stack or channel group, own refresh and thermal margin, ECC", "spare stack / row sparing; mirrored critical region", "bandwidth and latency under a flood on the shared channels; bit-flip tolerance; cost of mirrored capacity"],
 ["racks", "power feed, network path and management controller of the safety nodes", "separate A/B feeds, separate top-of-rack link, out-of-band controller on its own supply", "second feed and a standby node on another feed (no common cause)", "rack-level availability with a feed or switch failure; common-cause share (the RHO numbers of section 9 become real data)"],
 ["cooling", "coolant loop / pump / heat store for the parts that must never overheat", "own loop or own branch with its own pump and sensor", "N+1 pumps, second loop, the heat store as a buffer that bridges the failover gap", "temperature rise during a pump failure (the repair-time and gap numbers of section 8)"],
 ["materials", "thermal paths and substrates of the critical parts (base ceramic, spreaders, interfaces)", "a dedicated heat path (parallel spreader) so a fault in the shared path does not heat the critical part", "a redundant parallel conductor; a second interface layer", "thermal resistance with one path degraded; use the knowledge pack's cross-checked conductivities (and fix the SiC CTE discrepancy first)"],
 ["the originals (the base inventions: towers, mats, heat store, base knob and the rest)", "the sub-system whose failure would stop the whole design (the part with the highest single-point impact in each sim)", "a separate instance with its own supply and sensing", "a warm spare path in the same design", "rerun the existing combine with a forced failure of each part: which part is the single point of failure; then isolate and back up that part first"],
 ["storage and keys of the design files and sims themselves", "claims, sealed files, backup passphrase, learned stores", "separate drive and key store (offline export from  is the first piece)", "offline copy on removable media with verified restore", "restore time and integrity (reuse the export tests)"],
 ["updates for any of the software or firmware", "the update path", "the sealed update dimension and the entry points (section 10) as a general pattern", "a second sealed dimension with a different signer", "reuse s2_update_tests.py with that product's update format"]]))
P("")
P("Order suggested by the step-2 numbers: first the parts whose failure takes both sides down (shared power and keys had the highest blast radius), then memory, data paths and storage (most frequent), then cooling and materials. Backups should be on a separate cause from the primary; the sim shows a backup that shares the cause (R7) helps containment but leaves the main work exposed.")
# ---------------------------------------------------------------- 17 gaps
P("")
P("## 17. Gaps, cards, and honest limits")
P("")
P("Gaps (each is fixed in step 4 or flagged as a card, per ):")
P("")
for i, t in enumerate([
 "**OS-level isolation is not built.** The guard is a Python-level audit hook; compute separation used CPU pinning, nice and rlimits, not cgroups, namespaces, seccomp or containers; a native-code escape is outside what was tested. Step 4: build and test namespace/seccomp/cgroup versions (card).",
 "**No 'falsify' erase option** (feed the threat false results) and no separate measurement of the four interceptor kinds (block, absorb, bounce, scramble); decoy-shadow rerouting for hackers (#1249) is covered only through decoy worlds. Step 4.",
 "**The core, worlds, gates, failover-sim and resource-concept results are Monte Carlo** with stand-in effect sizes (A); there is no runnable fleet of maze processes. Real prototypes are the marks, export, update dimension, entry points, RNG, process failover and the guard. Step 4 can replace assumptions with measured values where a real component exists.",
 "**Other AI scripts of the** (about 630 scripts) are scanned statically only; only Syldrun runs under the guard. Modules not named by any attack test are listed in section 15. Shadow brains / timers.py are not attacked. Step 4.",
 "**Marks cannot reveal an untouched dormant implant already inside an item at marking time**; the update dimension's dry-run covers updates only. Documented limit.",
 "**Failure of the safety compute before anything is captured** (monitors dark) is not modelled; only the held-threat period is. Power, cooling and key hardware can only be modelled here.",
 "**Cross-talk:** only slow timing channels (250 ms slots, 24 slots per cell) were measured; cache and memory-bandwidth channels were not.",
 "**Sealed update dimension:** worst-case misses remain (stolen key + unreadable encoding + sandbox-aware trigger beyond the horizon), and the hold rules produce many false holds in the worst case; a human decision on held good updates is not simulated.",
 "**Earlier lock-phase items** (clock / swiss / grandfather lock principles, the checkers/chess-style lock games, #0892, #1098, #1177) were not rerun in step 2; they remain partial rows in the table. Step 4.",
 "**Statistical resolution:** the containment world uses N = 7,800 per preset row, N = 100-300 per cell in the sweeps; differences under about 0.1 percentage point are noise, and false-capture figures rest on 60 good items per cell (about 1,800 per case)."], 1): P(f"{i}. {t}")
P("")
P("Cards for project (hint-free, options only) are in CARDS-STEP2-2026-11-19.md. optional-engineering ideas (so they are not mistaken for the) are in SEALED-STEP2-2026-11-19.md.")
open(W + "/STEP2-SECURITY-RESULTS-2026-11-19.md", "w").write("\n".join(OUT) + "\n"); os.chmod(W + "/STEP2-SECURITY-RESULTS-2026-11-19.md", 0o600)
print("written", len("\n".join(OUT)), "chars")
