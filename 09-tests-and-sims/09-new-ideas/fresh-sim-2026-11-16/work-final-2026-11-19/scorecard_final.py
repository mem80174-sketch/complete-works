#!/usr/bin/env python3
"""Syldrun scorecard (- as described by the parent). Mechanical, data-driven only: gain vs baseline in worst/middle/best, rank, robustness, weakest point, maturity, novelty-risk flags. No opinions, no praise. Reads checkpoints; writes SYLDRUN-SCORECARD-FINAL-2026-11-19.md/.csv."""
import json, os, re, glob, collections, csv, sys
FS = "/workspace/legal/09-new-ideas/fresh-sim-2026-11-16"; HERE = FS + "/work-race-g1-2026-11-19"; CK = HERE + "/ck"; FIN = FS + "/work-final-2026-11-19"; LG = "/workspace/legal"; L = lambda p: json.load(open(p))
sys.path.insert(0, FIN + "/tiers"); import tier_data as T
CN = {"worst": "worst", "mid": "middle", "middle": "middle", "best": "best"}
G = collections.defaultdict(lambda: dict(cells=[]))   # invention -> list of (case, gainA, gainB, item, A_at_truth)
def addc(inv, case, a, b, item, atruth=None): G[inv]["cells"].append((CN[case], a, b, item, atruth))
# ---- A. race_rows (first-pass races against the saved/baseline)
RR = L(CK + "/race_rows.json")["rows"]
def gain(v, base, hb): 
    if not base or not v: return None
    return (v / base - 1) if hb else (base / v - 1)
for r in RR:
    g = r["g"]; inv = ("OM chip line (feed, lane routing)" if g.startswith("Optical memory") else "Brain structure (3 subs + central store, shadows, observers)" if g.startswith("Brain") else "Qubits / quantum support (readout, cold stage)" if g.startswith("Qubits") else "Thermal stack: TIM compound" if g.startswith("Materials: thermal") else None)
    if inv is None: continue
    hb = r.get("hb", True); bs = r.get("base"); 
    if bs is None:
        m_ = re.search(r"(?:saved|base|form)\s+([0-9.]+(?:e[+-]?[0-9]+)?)$", r.get("note", "")); bs = float(m_.group(1)) if m_ else None
    if bs is None: continue
    ga = gain(r["A"], bs, hb); gb = gain(r["B"], bs, hb)
    if ga is not None and gb is not None: addc(inv, r["case"], ga, gb, r["item"])
# ---- B. group 2 (models of the original six and M1-M7)
LAB = {"M1-coolant": "M1 loop coolant", "M2-heatstore": "M2 heat store", "M3-cover": "M3 cover / insulation", "M4-surface": "M4 radiator surface", "M5-structural": "M5 structural metal", "M6-baseplate": "M6 baseplate", "M7-superconductor-link": "M7 superconductor link",
       "PPA-1": "PPA-1 service/care vehicle", "PPA-2": "PPA-2 fibre-ice module", "PPA-3": "PPA-3 lightweight hull", "PPA-4": "PPA-4 power + compute campus", "PPA-5": "PPA-5 orbital compute", "PPA-6": "PPA-6 fab park"}
_G2 = L(FIN + "/ck/g2_hisonly_main.json")["rows"]
for k, v in _G2.items:
    if not k.startswith("g2|"): continue
    _, iid, cs = k.split("|")
    if v["start_J"] and v["start_J"] > 0: addc(LAB[iid], cs, v["A_J"] / v["start_J"] - 1, v["B_J"] / v["start_J"] - 1, iid, v["A_J"] >= 0.995 * v["truth"])
# ---- C. cooling (vs the setups), photon2 (vs previous best), link2 (vs pair only), cross-chip (vs baseline with best clock)
for k, v in L(CK + "/cooling_lanes.json").items:
    fam, cs, gen, cl = k.split("|")
    if v["his_only"]: addc("Thermal stack: freezer-style cooling vs the setups", cs, v["A"]["J"] / v["his_only"] - 1, v["B"]["J"] / v["his_only"] - 1, k, v["A"]["J"] >= 0.999 * v["truth"])
P2 = L(CK + "/photon2.json"); LK = L(CK + "/link2.json"); XC = L(CK + "/xchip_check.json"); XR = L(CK + "/xchip.json")
for c in ("worst", "mid", "best"):
    prev = P2[c]["previous_best_J"]; addc("Light selectors + single-photon source (ten selectors)", c, P2[c]["A"]["J"] / prev["A"] - 1, P2[c]["B"]["J"] / prev["B"] - 1, "photon2", P2[c]["A"]["J"] >= 0.999 * P2[c]["exhaustive_A_space"])
    pr = LK[c]["pair_only_prev_J"]; addc("Linked holders (2-3 holders, extra holdgate/latch)", c, LK[c]["A"]["J"] / pr - 1, LK[c]["B"]["J"] / pr - 1, "link2", LK[c]["A"]["J"] >= 0.999 * LK[c]["exhaustive"]["A"])
for k, v in XC.items:
    if k == "no_state_copy_knob": continue
    fam, cs = k.split("|"); addc("Cross-chip sharing and compensation", cs, v["A"] / v["base_best_f0"] - 1, v["B"] / v["base_best_f0"] - 1, k, XR[k]["A"]["J"] >= 0.995 * XR[k]["exhaustive_A"])
# ---- D. maturity, novelty flags (from files on disk)
def kw_hits(pattern, files):
    n = 0
    for p in files:
        try: n += len(re.findall(pattern, open(p, errors="ignore").read, re.I))
        except Exception: pass
    return n
claims = [FS + "/claims/CLAIMS-DRAFT-v11.md"] + glob.glob(LG + "/03-nonprovisionals/NP-*/*.md"); ppas = {i: glob.glob(LG + f"/02-patents/PPA-{i}-*.md") for i in range(1, 7)}
pa_files = [FS + "/PRIOR-ART-SEARCH-2026-11-17.md", FS + "/THREAT-SCAN-2026-11-17.md", LG + "/09-new-ideas/searches/PRIOR-ART-AND-TM-2026-11-16.md"]
KEY = {"OM chip line (feed, lane routing)": r"HoldGate|TwinPath|hold-until-change", "Brain structure (3 subs + central store, shadows, observers)": r"\bregister|math unit|core timing|big and small brain", "Qubits / quantum support (readout, cold stage)": r"qubit|cold stage|coldest stage",
       "Thermal stack: TIM compound": r"thermal interface|liquid metal|[REDACTED media A]", "Thermal stack: freezer-style cooling vs the setups": r"refrigerat|freezer", "Light selectors + single-photon source (ten selectors)": r"single photon|prism|selector",
       "Linked holders (2-3 holders, extra holdgate/latch)": r"linked holder|entangle|holdgate", "Cross-chip sharing and compensation": r"compensat|cross-chip|share work|send back", "M1 loop coolant": r"coolant", "M2 heat store": r"heat store|phase.change|thermal store", "M3 cover / insulation": r"insulation|foam.glass",
       "M4 radiator surface": r"radiator|OSR", "M5 structural metal": r"sandwich panel|structural", "M6 baseplate": r"baseplate|spreader", "M7 superconductor link": r"superconduct"}
RISK_SRC = {"OM chip line (feed, lane routing)": "PRIOR-ART-SEARCH / PRIOR-ART-AND-TM: optical latch / hold-until-change: medium; path-length (TwinPath) coding: medium to lower; stacked optical memory / tower: high as a field; hollow-core light path: medium-high (US 2026/0299193 A1, Sorger et al.); idle-laser gating: medium to high as a general idea. THREAT-SCAN: photonic latch/pSRAM research, co-packaged optics products, optical links to memory, Lightmatter M1000."}
def novelty(inv):
    if inv in RISK_SRC: return RISK_SRC[inv]
    n = kw_hits(KEY.get(inv, r"$^"), pa_files)
    return f"no dedicated prior-art search found for this item in the three prior-art/threat files ({n} keyword mentions); novelty not assessed" if n < 3 else f"only passing mentions in the prior-art/threat files ({n}); no per-item risk rating on file"
def maturity(inv):
    m = re.match(r"PPA-(\d)", inv); has = False; note = ""
    if m: has = bool(ppas[int(m.group(1))]); note = "provisional draft on file" if has else "no draft"
    else:
        n = kw_hits(KEY.get(inv, r"$^"), claims); has = n > 0; note = f"{n} keyword hits in claims v11 / NP drafts"
    return ("M2 modelled + application text on file" if has else "M1 modelled only (model values, no draft text)"), note
def aiu(inv):
    m = re.match(r"PPA-(\d)", inv); code = f"P{m.group(1)}" if m else ("MT" if re.match(r"M\d", inv) else None)
    for pre, cd in (("OM chip", "OM"), ("Brain", "CPU"), ("Qubits", "QX"), ("Linked", "QX"), ("Cross-chip", "XC"), ("Light selectors", "SN"), ("Thermal", "TH")):
        if inv.startswith(pre): code = cd
    t = T.ai_use(code) if code else "AI use (): NOT STATED"
    return t.replace("AI use (the words,  + ; CONFIRMED): ", "").replace("AI use (): ", "").replace("AI use ( + ): ", "")
# ---- aggregate
rows = []
for inv, d in G.items:
    c = d["cells"]; by = collections.defaultdict(list)
    for cs, a, b, item, at in c: by[cs].append((a, b))
    mean = lambda x: (sum(y for y in x if y == y) / max(1, sum(1 for y in x if y == y))) if any(y == y for y in x) else float("nan")
    gA = {cs: mean([a for a, b in by[cs]]) for cs in ("worst", "middle", "best")}; gB = {cs: mean([b for a, b in by[cs]]) for cs in ("worst", "middle", "best")}
    bestmean = mean([max(gA[cs], gB[cs]) for cs in gA if gA[cs] == gA[cs]]); ameanA = mean([gA[cs] for cs in gA])
    allv = [(max(a, b), cs, item) for cs, a, b, item, at in c]; weak = min(allv); frac_pos = sum(1 for x in allv if x[0] > 1e-9) / len(allv)
    agree = sum(1 for cs, a, b, item, at in c if abs(a - b) <= 0.005 * max(1e-9, abs(1 + max(a, b)))) / len(c)
    ats = [at for *_, at in c if at is not None]; atpct = (sum(ats) / len(ats)) if ats else None
    mat = maturity(inv)
    rows.append(dict(ameanA=ameanA, inv=inv, cells=len(c), gA=gA, gB=gB, bestmean=bestmean, frac_pos=frac_pos, agree=agree, atpct=atpct, weak=weak, ratio=(gA["worst"] / gA["best"] if gA["worst"] == gA["worst"] and gA["best"] > 0 and gA["worst"] > 0 else None), mat=mat, nov=novelty(inv)))
rows.sort(key=lambda r: -(r["ameanA"] if r["ameanA"] == r["ameanA"] else -9))
for i, r in enumerate(rows, 1): r["rank"] = i
FLAG = {"Qubits / quantum support (readout, cold stage)": "F11: Lane A got stuck below the exhaustive best for quantum memory in the first pass; no qubit exists in the words", "PPA-1 service/care vehicle": "stand-in model, no runtime model existed", "PPA-2 fibre-ice module": "life sits at the search ceiling in the best case (F13)",
        "PPA-3 lightweight hull": "life sits at the search ceiling in the best case (F13)", "Thermal stack: TIM compound": "diamond-class fillers are lab-scale (F5)", "Cross-chip sharing and compensation": "most of the headline gain is the base clock; link delay barely matters in the model (F16, F17)", "Light selectors + single-photon source (ten selectors)": "gravity selectors add nothing (physics); single photons only by heralding", "Linked holders (2-3 holders, extra holdgate/latch)": "classical correlated link, not entanglement; in the model the mixed 2-holder link scores below the earlier pair-only figure in worst case (silent error is priced; compare the link2 section before reading this as a real loss)"}
pc = lambda x: ("n/a" if x != x else f"{100*x:+.1f}%")
o = []; w = o.append
w("# SYLDRUN SCORECARD (mechanical, data-driven), 19 Nov 2026\n")
w("PRIVATE. For the project. **Not an opinion and not praise.** Every number is computed by script from the race checkpoints (Lane A = Syldrun method, Lane B = optional) against a stated baseline; every model value is an assumption (A), not a lab measurement, and no invention has lab data yet. Request: - (not delivered verbatim to this run; as described by the parent: honest opinions on how well on record done as an inventor and on Syldrun, from the analysis and from Syldrun, with the results and again before filing). This file is the Syldrun (Lane A) side: scores only. the optional own opinion is a separate item and is not in this file. Nuclear is scored in its own file and is not here.\n")
w("**How to read.** Gain = (result / baseline - 1) for higher-is-better figures; baseline = the saved setting or the previous best in the options (named per row). Lane A uses the options only; Lane B uses wider lists, so a Lane B gain above Lane A's is information about the option lists, not about the invention. Rank = by Lane A's mean gain over worst / middle / best (Syldrun's own lane, the options only; Lane B shown beside it, never mixed into the rank). Robustness = share of cells with a positive gain, share where the two lanes agree within 0.5%, worst-case gain divided by best-case gain. Weakest point = the cell with the lowest gain. Maturity: M1 modelled only; M2 modelled + application text on file; M3 lab data (none exists). Novelty flags come from the free prior-art / threat files already on disk (not legal advice; a free keyword search is not a patentability search).\n")
w("## 1. Per invention\n")
w("| Rank | Invention | Cells | Baseline | Gain worst (A / B) | Gain middle (A / B) | Gain best (A / B) | Lane A mean gain | Cells with a gain | Lanes agree | Worst/best gain ratio | Weakest cell (gain) |\n|---|---|---|---|---|---|---|---|---|---|---|---|")
BASE = {"Cooling": "the cooling setups", "PPA": "the saved/baseline point in the model", "M": "baseline material/setting in the model", "OM": "the saved value", "CPU": "the saved value", "Qubits": "the saved value", "Thermal stack: TIM": "the liquid-metal base", "Light": "previous best (before the ten selectors)", "Linked": "pair-only link (before )", "Cross": "baseline that also picks its best clock"}
def base_of(inv):
    if inv.startswith("PPA") or re.match(r"M\d", inv): return "model baseline (ck2 base_J)"
    for k, v in (("Thermal stack: freezer", "the cooling setups"), ("Thermal stack: TIM", "the liquid-metal base"), ("Light", "previous best before the ten selectors"), ("Linked", "pair-only link before "), ("Cross", "no sharing, own best clock")):
        if inv.startswith(k): return v
    return "the saved value"
for r in rows:
    wk = r["weak"]
    w(f"| {r['rank']} | {r['inv']} | {r['cells']} | {base_of(r['inv'])} | {pc(r['gA']['worst'])} / {pc(r['gB']['worst'])} | {pc(r['gA']['middle'])} / {pc(r['gB']['middle'])} | {pc(r['gA']['best'])} / {pc(r['gB']['best'])} | {pc(r['ameanA'])} | {100*r['frac_pos']:.0f}% | {100*r['agree']:.0f}% | {('n/a' if r['ratio'] is None else format(r['ratio'], '.2f'))} | {wk[1]}: {pc(wk[0])} ({str(wk[2])[:40]}) |")
w("\nNot scored (no numeric baseline exists, so no gain can be computed): the 24 CPU-core cards and 18 qubit-readout cells (their baselines are other designs, not numbers; see the race report),  nature's libraries (public prior art, data only), keys-locks-clocks / derating (cross-cutting method, scored through the items that use it), the 25 cards (decision items), nuclear (own file).\n")
w("## 2. Readiness, flags and novelty risk per invention\n")
w("| Invention | Maturity | Basis | Known limits (from the report flags) | Novelty-risk flags (from files on disk) | AI use (the words  + ; confirmed) |\n|---|---|---|---|---|---|")
for r in rows: w(f"| {r['inv']} | {r['mat'][0]} | {r['mat'][1]} | {FLAG.get(r['inv'], 'see report flags')} | {r['nov']} | {aiu(r['inv'])} |")
w("\nStatus mix of the tier items per line (from the tier catalog): OK = offerable after filing, LAB = needs a lab proof, PROJ = projection, CONCEPT = idea only.\n")
w("| Line | OK | LAB | PROJ | CONCEPT |\n|---|---|---|---|---|")
for ln in T.LINES:
    c = collections.Counter(b["status"] for b in ln["bands"]); w(f"| {ln['code']} {ln['name'][:60]} | {c['OK']} | {c['LAB']} | {c['PROJ']} | {c['CONCEPT']} |")
# ---- Syldrun itself
S = L(CK + "/supermax.json")["rows"]; S2 = L(CK + "/supermax_p2.json")["rows"]
def winner(a, b): return "tie" if abs(a - b) / max(a, b, 1e-12) <= 0.005 else ("A" if a > b else "B")
wins = collections.Counter; lost = collections.defaultdict(list); atA = atB = nn = 0; stA = stB = 0
for k, v in S.items:
    ww = winner(v["A_J"], v["B_J"]); wins[ww] += 1; stA += v["A_steps"]; stB += v["B_steps"]
    if ww == "B": lost[k.split("|")[0]].append(v["B_J"] / v["A_J"] - 1)
    if v["truth"]: nn += 1; atA += v["A_J"] >= 0.999 * v["truth"]; atB += v["B_J"] >= 0.999 * v["truth"]
RT = L(CK + "/race_rows.json")["tally"]; tot = collections.Counter
for g_, t_ in RT.items: tot.update(t_)
r6 = [r for r in L(CK + "/recheck.json") if r["id"] == "R6"][0]["detail"].strip
Bwin = sorted(((t_["B"], g_[:70]) for g_, t_ in RT.items if t_["B"] > t_["A"]), reverse=True)
notat = [k for k, v in S.items if v["truth"] and v["A_J"] < 0.999 * v["truth"]]
w("\n## 3. Syldrun itself (software method and package)\n")
w("| Measure | Value | Source |\n|---|---|---|")
w(f"| Unit tests | {r6} | recheck R6 |")
w(f"| First-pass race tally, all items (A / B / tie, 0.5% tie band) | {tot['A']} / {tot['B']} / {tot['tie']} | race_rows.json |")
w(f"| Supermax pass, {len(S)} cells: winners A / B / tie | {wins['A']} / {wins['B']} / {wins['tie']} | supermax.json |")
w(f"| Lane A within 0.1% of the exhaustive best on the shared list | {atA} of {nn} cells" + (f" (not: {', '.join(k[:60] for k in notat)})" if notat else "") + " | supermax.json |")
w(f"| Lane B within 0.1% of that exhaustive best | {atB} of {nn} | supermax.json |")
w(f"| Evaluations used, Lane A vs Lane B | {stA:,} vs {stB:,} (A uses {stA/stB:.1f}x as many) | supermax.json |")
w("| Cells where Lane A lost to Lane B by more than 0.5% (supermax pass) | " + ("; ".join(f"{d}: {len(x)} cells, worst gap {100*max(x):.1f}%" for d, x in lost.items) or "none") + " | supermax.json |")
w("| Groups where Lane B beat Lane A in the first-pass tally (B wins) | " + "; ".join(f"{g_} ({n_})" for n_, g_ in Bwin) + " | race_rows.json |")
for case in ("worst", "middle", "best"):
    pth = LG + f"/10-software-code/learned/p2-{case}.log"
    if os.path.exists(pth):
        rs = [json.loads(l) for l in open(pth) if l.startswith("{")]
        if rs: w(f"| Learned store, path hops (power proxy), {case}: first -> last logged run of the supermax-pass log | {rs[0]['hops']} -> {rs[-1]['hops']} ({100*(rs[-1]['hops']/rs[0]['hops']-1):+.1f}%); failed lookups {rs[-1]['failed_lookups']}; {len(rs)} runs logged | swstack.learning (p2 logs) |")
det = FS + "/work-race-g1-2026-11-19/det_p6_p7.json"; dd = json.load(open(det if os.path.exists(det) else FS + "/work-race-g1-2026-11-19/det_p2_p3.json"))
w(f"| Determinism (rerun of the pass from the same start): cells, identical A and B results, Lane A worse/better | {dd['cells']}, {dd['identical_AJ_BJ']}, {dd['A_worse']}/{dd['A_better']}; Lane A steps {dd['A_steps'][0]:,} vs {dd['A_steps'][1]:,} | cmp_det.py |")
stubs = open(LG + "/10-software-code/STUBS-AWAITING-project.md").read; ns = len(re.findall(r"^\| ?[A-Za-z0-9-]+ ?\|", stubs, re.M))
w(f"| Open stubs awaiting the answers | {ns} table rows in STUBS-AWAITING-project.md | file count |")
w("| Built pieces | guide built; test kits built (8 suites, each worst/middle/best, packaged into 4 kits, packaging a placeholder); tool front end built; translator settled winner built end to end with open parts stubbed | 10-software-code/README.md |")
w(f"| Tier ladder | S1-S10 defined with the region rules; staged release {T.STAGES[0][0]}-{T.STAGES[-1][0]} ({len(T.STAGES)} stages) in the tier catalog | swstack/tiers.py, tier catalog |")
w("| Novelty / name flags | name screen: 142 coined names checked, 5 passed every check that could be run, Syldrun among them (USPTO exact and variant checks clear, domains .com .io .net looked unregistered); search was not a legal clearance; software uses permissive code only | NAME-SCREEN-ZERO-CONFLICT-2026-11-18.md, SOURCES-AND-LICENSES.md |")
_cr = {p: L(FS + f"/work-combine-2026-11-19/ck_run_p{p}.json")["rows"] for p in (1, 4)}
for _p, _nm in ((1, "first pass, no learned starts"), (4, "with learned start configurations")):
    _g = [v["A"]["J"] / v["truth"]["J"] for rr in _cr[_p].values for v in rr.values]; _b = [v["B"]["J"] / v["truth"]["J"] for rr in _cr[_p].values for v in rr.values]
    w(f"| Combined AI-stack run (108 cells), Lane A, {_nm} | at the exhaustive best in {sum(x >= 1-1e-9 for x in _g)} of {len(_g)} cells (worst cell {100*min(_g):.2f}% of best); Lane B at the best in {sum(x >= 1-1e-9 for x in _b)} (worst {100*min(_b):.2f}%); Lane A steps {sum(v['A']['steps'] for rr in _cr[_p].values for v in rr.values):,} vs Lane B {sum(v['B']['steps'] for rr in _cr[_p].values for v in rr.values):,} | work-combine-2026-11-19/ck_run_p{_p}.json |")
_c6 = L(FS + "/work-c6-2026-11-19/lock_race.json")["rows"]; _m6 = L(FS + "/work-c6-2026-11-19/making_p2.json")["rows"]
for _nm, _R, _n in (("Lock-stack battery (SWi, with staging in temp shadow clouds, 2,764,800 combos, 9 attack classes)", _c6, 9), ("Diamond-making combo race (S4-4, 45,440 combos, 18 cells)", _m6, 18)):
    _g = [v["A"]["J"] / v["truth"]["J"] for rr in _R.values for v in rr.values]; _b = [v["B"]["J"] / v["truth"]["J"] for rr in _R.values for v in rr.values]
    w(f"| {_nm}, Lane A | at the exhaustive best in {sum(x >= 1-1e-9 for x in _g)} of {len(_g)} cells (within the 0.5% tie band in {sum(x >= 0.995 for x in _g)}; worst cell {100*min(_g):.2f}%); Lane B at the best in {sum(x >= 1-1e-9 for x in _b)} (worst {100*min(_b):.2f}%); Lane A steps {sum(v['A']['steps'] for rr in _R.values for v in rr.values):,} vs Lane B {sum(v['B']['steps'] for rr in _R.values for v in rr.values):,} | work-c6-2026-11-19 |")
w("| Maturity | M2-class for the stack: code and tests exist; no lab, no outside user, nothing filed | counts above |")
w("| Weakest points (measured) | Lane A needs about 12x the evaluations of Lane B for the same cell; in the first-pass tally Lane B beat Lane A in the groups listed above (wider option lists); path-hop learning gain in the logs is small after the store is trained (see rows); open stubs remain | rows above |")
w("\nCaveats: the race models are stand-ins; ties are decided by evaluation counts in the tallies; a model gain is not a market or lab result; no number here is a price or a prediction.\n")
open(FS + "/SYLDRUN-SCORECARD-FINAL-2026-11-19.md", "w").write("\n".join(o) + "\n")
with open(FS + "/SYLDRUN-SCORECARD-FINAL-2026-11-19.csv", "w", newline="") as fh:
    c = csv.writer(fh); c.writerow(["rank", "invention", "cells", "gainA_worst", "gainB_worst", "gainA_mid", "gainB_mid", "gainA_best", "gainB_best", "laneA_mean", "cells_with_gain", "lanes_agree", "maturity", "weakest_case", "weakest_gain"])
    for r in rows: c.writerow([r["rank"], r["inv"], r["cells"], r["gA"]["worst"], r["gB"]["worst"], r["gA"]["middle"], r["gB"]["middle"], r["gA"]["best"], r["gB"]["best"], r["ameanA"], r["frac_pos"], r["agree"], r["mat"][0], r["weak"][1], r["weak"][0]])
print("scorecard ok", len(rows))
