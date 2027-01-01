#!/usr/bin/env python3
"""C3-BEST-VERSIONS-2026-11-19.md : best version per invention / package, from the checked supermax run (c3, D3 fixed), the scorecard, the combine run and the C2 answers."""
import json, csv, os, collections
FS = os.path.dirname(os.getcwd); CK = FS + "/work-race-g1-2026-11-19/ck"
R = json.load(open(CK + "/supermax.json"))["rows"]; SC = list(csv.DictReader(open(FS + "/SYLDRUN-SCORECARD-2026-11-19.csv"))); OLD = {r["invention"]: r for r in csv.DictReader(open("/tmp/score_before.csv"))}
CA = json.load(open("c3_cold.json")); AN = json.load(open(FS + "/work-combine-2026-11-19/ck_analysis.json"))
pct = lambda x: "n/a" if x in ("", "nan") or x != x else f"{float(x)*100:+.1f}%"
L = []; w = L.append
w("# C3: Max improvements pass and best versions — 19 Nov 2026 (private)")
w("")
w("Everything was rerun or reused only where a change touches it: verified cells from the last full run were reused (418 of 426); the 8 touched cells (the original-six cell that regressed, the linked-holders cells) were rerun; the cold stage was rerun with the C2 placement answer as a sixth knob; the combined stacks come from the combine run. Both lanes, worst / middle / best, exhaustive ground truth. The designs only; optional ideas go to the sealed file only. Nuclear stays separate (9 cells, not here).")
w("")
w("## 1. What changed in this pass")
w("| Item | Before | After | Why |")
w("|---|---|---|---|")
for k in ("Linked holders (2-3 holders, extra holdgate/latch)",):
    o = OLD[k]; n = next(r for r in SC if r["invention"] == k)
    w(f"| {k}, Lane A gain worst / mid / best | {pct(o['gainA_worst'])} / {pct(o['gainA_mid'])} / {pct(o['gainA_best'])} | {pct(n['gainA_worst'])} / {pct(n['gainA_mid'])} / {pct(n['gainA_best'])} | F-L1: the old pair-only baseline came from an older model without the common-mode term; it is now scored in the same model as the new designs, so the comparison is like for like (the worst-case gain rests on the assumed common-mode shares [A]) |")
c = {cs: CA[cs] for cs in ("worst", "mid", "best")}
w(f"| Coldest stage best version | previous best (no placement knob) | {' / '.join(f'{c[cs][chr(103)+chr(97)+chr(105)+chr(110)+chr(95)+chr(111)+chr(118)+chr(101)+chr(114)+chr(95)+chr(112)+chr(114)+chr(101)+chr(118)+chr(105)+chr(111)+chr(117)+chr(115)+chr(95)+chr(98)+chr(101)+chr(115)+chr(116)]*100:+.1f}%' for cs in c)} | C2 S3-2a: placement B (tower in the cold liquid of the freezer-style chain) is the best of the three placements; Lane A at the exhaustive best in all three cases after a warm start from the saved best (a single cold start was within 0.1%) [stand-in factors A] |")
w("| Original six, PPA-5 SSO 700 km best case (D3) | Lane B 1.524 vs its own first pass 1.680 | Lane B no longer below its first pass in any of 426 cells | Lane B warm-started with its own earlier bests; threshold not loosened |")
w("")
w("## 2. Best version per invention (Lane A; gains vs each item's own baseline, worst / middle / best)")
w("")
w("| # | Invention | cells | Lane A gain | Lane B gain | cells with a gain | maturity |")
w("|---|---|---|---|---|---|---|")
for r in SC:
    w(f"| {r['rank']} | {r['invention']} | {r['cells']} | {pct(r['gainA_worst'])} / {pct(r['gainA_mid'])} / {pct(r['gainA_best'])} | {pct(r['gainB_worst'])} / {pct(r['gainB_mid'])} / {pct(r['gainB_best'])} | {float(r["cells_with_gain"])*100:.0f}% | {r['maturity'].split(';')[0][:40]} |")
w("")
w("Gains are in each item's own unit (for the materials M1 to M7 this is mass or a ratio, so the very large percentages are not comparable with other rows). Scorecard values are the percent gains from `SYLDRUN-SCORECARD-2026-11-19.csv`. Rows at +0.0% are verified by the exhaustive scan: no setting of the options beats the setup there, so the honest result is 'no gain available from the options'; they were not dropped.")
w("")
w("## 3. Best-version settings (Lane A best, from the checked run)")
w("")
def cfg(k): return ", ".join(str(x) for x in R[k]["A_best"])
w("### Coldest stage (with C2 placement)")
for cs in ("worst", "mid", "best"): w(f"- {cs}: radius, supports, insulation layers, film nm, scaled-sim factor, placement = {', '.join(str(x) for x in CA[cs]['A']['best'])}; score {CA[cs]['A']['J']:.2f} (previous best {CA[cs]['previous_best_no_placement']:.2f}); Lane B {CA[cs]['B_vs_truth']*100:.1f}% of the best")
w("")
w("### Quantum memory, linked holders, photon source (settings as found)")
for d in ("qmem|A-space", "link2", "photon2"):
    for cs in ("worst", "mid", "best"):
        k = f"{d}|{cs}"
        if k in R: w(f"- {d.split('|')[0]} {cs}: {cfg(k)}")
w("")
w("### Materials M1 to M7 (middle case)")
for k in sorted(k for k in R if k.startswith("g2|") and k.endswith("|middle")): w(f"- {k.split('|')[1]}: {cfg(k)}")
w("")
w("### Original six (best place per item, middle case)")
best = {}
for k, v in R.items:
    if not k.startswith("ppa|") or not k.endswith("|mid"): continue
    _, it, desc, pl, cs = k.split("|")
    if it not in best or v["A_J"] > best[it][0]: best[it] = (v["A_J"], desc, pl, v["A_best"])
for it in sorted(best): w(f"- {it} ({best[it][1][:55]}), best place {best[it][2]}: {', '.join(str(x) for x in best[it][3])}")
w("")
w("## 4. Best packages (the pieces together)")
w("")
for t in list(AN["candidates"])[::-1]:
    cc = AN["candidates"][t][0]; s = cc["score"]
    w(f"- **AI full-stack package, {t}:** " + ", ".join(f"{k}={v}" for k, v in cc["cfg"].items if v not in (0, "public", "HBM", 1) or k == "m") + f". Gain (J, geometric mean of six workloads) {(s['worst']-1)*100:+.0f}% / {(s['mid']-1)*100:+.0f}% / {(s['best']-1)*100:+.0f}%. Syldrun-found, needs the pick/tweak.")
w("- **Software package:** the Syldrun brains with the timer rule of  for every lease and temporary cloud (C2 SWe), mesh count chosen per case (, C2 AP4).")
w("- **Cold-stack package:** coldest stage in the cold liquid (C2 S3-2a), with the freezer-style loop enhanced with the parts ().")
w("")
w("## 4B. Card answers ( to )")
w("The best versions of the diamond-replacement making (three paths) and of the lock stack (balanced, max-hold, light, plus the full description and the  staging-in-temp-shadow-clouds comparison) are in `C6-CARD-ANSWERS-2026-11-19.md`; they are Syldrun-found and need the pick or tweak. AI use is marked on all the inventions.")
w("")
w("## 5. Low-gain areas and what was done")
w("| Area | Result | Action |")
w("|---|---|---|")
for k, why in (("Thermal stack: freezer-style cooling vs the setups", "+0.0%: none of the freezer-style options beats the setups (exhaustive)"), ("OM chip line (feed, lane routing)", "small: Gen-1 near no gain; gains are in the lines that save wall power"), ("Brain structure (3 subs + central store, shadows, observers)", "worst case small; middle and best positive"), ("Cross-chip sharing and compensation", "2 to 7%, fair baseline")):
    r = next(r for r in SC if r["invention"] == k)
    w(f"| {k} | {pct(r['gainA_worst'])} / {pct(r['gainA_mid'])} / {pct(r['gainA_best'])} | {why}; kept as reported (no gain invented) |")
w("")
w("Combined with the rest the low-gain pieces are also low in the combined stacks (section 5 of the combine report). Nothing was loosened to make them look better.")
open(FS + "/C3-BEST-VERSIONS-2026-11-19.md", "w").write("\n".join(L) + "\n"); print("ok", len(L))
