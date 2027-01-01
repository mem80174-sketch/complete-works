#!/usr/bin/env python3
"""Part C (step 4b): trees and tiers for everything -> four separate catalogs (full, Syldrun, nuclear private, trade secrets private).
Reads the step-4b result files; re-run after the AI combine (rounds 12-13) finishes to refresh the AI-stack numbers. Prices are PLACEHOLDERS (the owner can change any price any time, #1245). Every number is a modelled first-order result (A), not a quote."""
import json, os, sys, csv, re, datetime, math
W = "/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20"; os.chdir(W)
sys.path.insert(0, "/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-final-2026-11-19/tiers")
import tier_data as T
NUC = "/workspace/legal/nuclear-private/step4-nuclear-2026-11-20"; TS_DIR = "/workspace/legal/trade-secrets-private"
J = lambda f: json.load(open(f)); CS = ("worst", "mid", "best")
RUNGS = ["lite", "budget", "good", "better", "best", "max"]; RB = dict(zip(RUNGS, (2, 4, 5, 6, 8, 10)))
def ph(rung, kind="ASSY"):
    b = RB[rung]
    if b <= 3: return (0, 0, 0)
    base = 250 * 2 ** (b - 4) * (3 if kind in ("ASSY", "SVC") else 1); return (round(base * .5), round(base), round(base * 2))
OFFER = "sell | license (per unit / per year / royalty) | rent | contract (build or service)"
TS_LINES = {"DM", "NM"}                                        # legacy lines that are trade secrets (the A4: '')
pct = lambda x: f"{100 * x:.1f}%"
def table(h, rows): return ["| " + " | ".join(h) + " |", "|" + "---|" * len(h)] + ["| " + " | ".join(str(c).replace("|", "/") for c in r) + " |" for r in rows]
OUTC = {}          # catalog -> (md lines, csv rows)
def new(cat, title, intro):
    OUTC[cat] = dict(md=[f"# {title}\n", intro + "\n"], csv=[]); return OUTC[cat]
def add_csv(cat, line, rung, name, kind, metrics, price=None, offer=OFFER, flag=""):
    pr = price or ph(rung, kind); OUTC[cat]["csv"].append(dict(line=line, rung=rung, band=RB[rung], name=name, kind=kind, metrics=metrics, placeholder_low_usd=pr[0], placeholder_mid_usd=pr[1], placeholder_high_usd=pr[2], offer_types=offer, flag=flag))
now = datetime.date(2026, 11, 20).isoformat
HONEST = "Honest framing: every figure is a first-order model (A) with worst / middle / best cases; prices are placeholders; nothing here is a quote, a patent claim or a guarantee. 'Public' = prior art or public practice (flag for counsel); 'the' = the combination."
# ============================================================ FULL
F = new("full", f"TIER CATALOG, FULL (step 4b), {now} (PRIVATE until the owner releases it)", "All lines except the three kept apart: Syldrun (own catalog, it is first out, ), nuclear (private, separate), trade secrets (private). " + HONEST)
A = F["md"].append
A("## 1. Earlier product lines (19 Nov ladders, 10 bands each), with the step-4b status of each\n")
S4 = {"OM": "step 4b AI combine + prism/optical add-on knob; N1 TwinPath bit model; N2 lanes; N3 linked latches", "CPU": "AI combine core/brain knobs", "QX": "AI combine qubit knobs (qp/ql)", "TH": "AI combine tower/base/TIM knobs; heat-to-power and coated-channel add-ons", "SN": "N2 lane interference; pulsing sims", "KL": "lock lane; verbal audit F-list", "SW": "software stack (10-software-code, 162 tests); Syldrun catalog", "MT": "materials library; add-ons", "CS": "AI combine winners (section 2)", "LK": "lock lane + Syldrun loop"}
for ln in T.LINES:
    if ln["code"] in TS_LINES: continue
    A(f"### {ln['code']}: {ln['name']}\n"); A(f"Source: {ln['src']}. Step 4b: {S4.get(ln['code'], 'covered by the inclusion pass (see SIM-COVERAGE)')}.\n")
    A("\n".join(table(["Band", "Kind", "Status", "What is offered", "Note"], [[b["band"], b["kind"], b["status"], b["name"], b["note"]] for b in ln["bands"]])) + "\n")
    for b in ln["bands"]: F["csv"].append(dict(line=ln["code"], rung="B%02d" % b["band"], band=b["band"], name=b["name"], kind=b["kind"], metrics=f"status {b['status']}", placeholder_low_usd="", placeholder_mid_usd="", placeholder_high_usd="", offer_types=OFFER, flag=b["note"]))
so = J("ck/stack_opt.json")
A("## 2. AI-stack and all-16-invention performance ladders (step 4b stacked add-on loop)\n")
A("Rungs: lite = flow-only; budget = staged levels only; good = every add-on on; better = best subset; best = best subset (exhaustive check agrees); max = best subset + self-run share. Metric: cut in outside energy (%), worst / middle / best. Refresh after rounds 12-13 of the combine.\n")
rows = []
for inv, d in so.items:
    if inv.startswith("_"): continue
    v = lambda k: " / ".join(pct(d[c][k]) if isinstance(d[c].get(k), (int, float)) else "n/a" for c in CS)
    selfrun = " / ".join(pct(d[c]["sustainable"]["self_run"]) if isinstance(d[c].get("sustainable"), dict) else "n/a" for c in CS)
    rows.append([inv, v("cut_flow_only"), v("ladder_cut"), v("cut_all_on"), v("cut_best_subset"), v("cut_exhaustive"), selfrun])
    for r_, k in zip(RUNGS, ("cut_flow_only", "ladder_cut", "cut_all_on", "cut_best_subset", "cut_exhaustive", None)):
        m = (f"outside-energy cut worst/mid/best {v(k)}" if k else f"self-run share worst/mid/best {selfrun}"); add_csv("full", "AI16:" + inv, r_, f"{inv} {r_}", "ASSY", m)
A("\n".join(table(["Invention", "lite (flow-only)", "budget (staged)", "good (all on)", "better (best subset)", "best (exhaustive)", "max adds self-run share"], rows)) + "\n")
# rocket + vehicle track
rc = J("ck/rocket_chamber_results.json")
A("## 3. Rocket combustion chamber (s4b_rocket_chamber) - ladders by priority\n"); A("Public best vs the best (with public parts). Net vacuum Isp gain (s) / relative life (x, capped at 10 in the score) / mass factor / wall margin. Patent-or-secret choice for the coated-channel recipe is for counsel. Gov-flagged items stay in the private catalogs.\n")
rows = []
for c in CS:
    for p, v in rc[c]["priorities"].items:
        pb, hb = v["public_best"], v["his_best"]; rows.append([c, p.split("(")[0].strip, f"{pb['isp_gain_s']:.1f} s / x{pb['life']:.1f} / x{pb['mass']:.2f} / {pb['margin_K']:.0f} K", f"{hb['isp_gain_s']:.1f} s / x{hb['life']:.1f} / x{hb['mass']:.2f} / {hb['margin_K']:.0f} K", v["verdict"]])
        add_csv("full", "RK-chamber", {"worst": "good", "mid": "better", "best": "best"}[c], f"rocket chamber, {p.split('(')[0].strip}, {c}", "IP", f"the {hb['isp_gain_s']:.1f} s / x{hb['life']:.1f} life / x{hb['mass']:.2f} mass vs public {pb['isp_gain_s']:.1f} s / x{pb['life']:.1f}", flag=v["verdict"])
A("\n".join(table(["Case", "Priority", "Public best", "The best", "Verdict"], rows)) + "\n")
cm = J("ck/counter_mass_results.json")
A("## 4. Mass-limited counter agents (s4b_counter) - ladders by agent mass budget\n"); A("Best practical agent per budget (not propellant-drawn, not hazardous): hole-rate factor (lower is better) at the middle case. Rung = budget size.\n")
rows = []
for loc in cm["per_loc"]:
    bud = sorted(float(b) for b in cm["per_loc"][loc]["mid"]["budgets"])
    pick = [bud[0], bud[min(1, len(bud) - 1)], bud[len(bud) // 2], bud[(2 * len(bud)) // 3], bud[-2] if len(bud) > 1 else bud[0], bud[-1]]
    for r_, b in zip(RUNGS, pick):
        x = cm["per_loc"][loc]["mid"]["budgets"][str(float(b))]["best_non_propellant_non_hazard"]
        s = f"{x['agent'][:26]} ({x['mode'][:22]}), hole-rate x{x['hole_rate_x']:.2f}, warp x{x['warp_x']:.2f}, {x['mass_kg']:.1f} kg" if x else "no practical option works"
        rows.append([loc, r_, f"{b:g} kg", s]); add_csv("full", "CA:" + loc, r_, f"counter agent, {loc}, budget {b:g} kg", "ASSY", s)
A("\n".join(table(["Location", "Rung", "Budget", "Best practical (middle case)"], rows)) + "\n")
A("## 5. Other step-4b results as offerings (patent candidates; numbers in the RESULTS files)\n")
A("\n".join(table(["Line", "Rungs (lite to max)", "Where the numbers are"], [
 ["Vehicle shapes / spin / shed jacket / throat modules", "public-practice baseline -> the combination (tree/vein channels, BAs spreader, umbrella + bullet bodies, extendable fins, disposable shed jacket)", "ck/vehicle_results.json, spin_results.json, shed_results.json, rocket_results.json; RESULTS-STEP4B-*"],
 ["Lane count / TwinPath bits / linked latches", "N1-N3: single lane up to 64, 0/1 split with flip, single / pair / triple latches", "ck/inclusion_adds.json (35 tests)"]])) + "\n")
A("## 6. Pointers\n- Syldrun: `TIER-CATALOG-SYLDRUN-2026-11-20.md` (its own catalog).\n- Nuclear: `/workspace/legal/nuclear-private/` (private, separate).\n- Trade secrets: `/workspace/legal/trade-secrets-private/` (private).\n- Deal types on every line: " + OFFER + ".\n")
# ============================================================ SYLDRUN
Sy = new("syldrun", f"TIER CATALOG, SYLDRUN (the name, ), {now}", "Syldrun gets its own catalog because it is first out ( / : ''). " + HONEST + " Catch rates on the full stack depend on STAND-IN attacker parameters; only the content-only figure is measured on real text.")
A = Sy["md"].append
fr = J("syl/SYL-FRONTIER.json"); sr = J("syl/SYL-LOOP-RESULTS.json")
A("## 1. Compute-capped tiers from the catch-rate loop (units = relative compute per item)\n")
A("Each rung is the best configuration found under that compute cap (coordinate ascent from several starts, plateau reached). Extended = the harder attack set (12 families incl. mimic, split, delayed, homoglyph, encoded shell); legacy = the original 7 families. Catch at about 2% false alarms where the cap allows. **Every catch figure in this first table is FULL-STACK and is driven by stand-in attacker parameters; only the content-only figure (section 2) is measured on real text, and it is far lower.**\n")
caps = sorted(float(k) for k in fr); pick = dict(zip(RUNGS, [caps[0], caps[2], caps[4], caps[5], caps[6], caps[-1]]))
rows = []
for r_, cap in pick.items:
    x = fr[str(cap)]; e, l = x["test_ext"], x["test_legacy"]; cfg = x["cfg"]
    cs_ = lambda t: " / ".join(pct(t[c]["catch"]) for c in CS); fp = " / ".join(pct(e[c]["fpr"]) for c in CS)
    un = e["mid"]["units"]; ld = "brains " + "+".join(cfg["brains"]) + f", keys {cfg['keys']}, maze {cfg['maze']}, core {cfg['core']}, entry {cfg['entry']}, cascade {cfg['cascade']}, vet-all {cfg['vetall']}"
    rows.append([r_, f"{cap:g}", cs_(e), cs_(l), fp, f"{un:.1f}", ld]); add_csv("syldrun", "SY", r_, f"Syldrun {r_} (compute cap {cap:g})", "SW", f"ext catch {cs_(e)}; legacy {cs_(l)}; fpr {fp}; units {un:.1f}", offer="license | rent (per seat / per month) | contract", flag="stand-in attacker parameters")
A("\n".join(table(["Rung", "Compute cap", "Catch, extended set (worst / mid / best)", "Catch, legacy set", "False alarms (ext)", "Units (mid)", "Configuration"], rows)) + "\n")
b = sr["before"]; af = sr["after_content_only"]
A("## 2. Before and after the loop (mid case unless stated)\n")
A(f"Content-only after the loop, measured on real text with synthetic inert attacks: extended {' / '.join(pct(af['test_'][c]['catch']) for c in CS)}; legacy {' / '.join(pct(af['testL_'][c]['catch']) for c in CS)}. Full stack (stand-in attacker parameters, indicative only): extended {' / '.join(pct(sr['after']['test_'][c]['catch']) for c in CS)}; legacy {' / '.join(pct(sr['after']['testL_'][c]['catch']) for c in CS)}. Details and ablations: `SYL-CATCH-RATE-LOOP-RESULTS-2026-11-20.md`.\n")
A("## 3. Option tree (every feature in the Syldrun list, as a switch the buyer can ask for)\n")
import importlib.util; spec = importlib.util.spec_from_file_location("sf", "syl/syl_features.py"); sf = importlib.util.module_from_spec(spec); sys.path.insert(0, "syl"); spec.loader.exec_module(sf)
A("\n".join(table(["ID", "Feature (the words)", "Loop knob", "Loop test"], [[f[0], f[1][:110], f[5][:90] if len(f) > 5 else "", f[6][:60] if len(f) > 6 else ""] for f in sf.F])) + "\n")
if os.path.exists("syl/SYL-OBSERVER-LEARNING.json"): A("## 4. Observer-learning option ( / )\n\nSee `SYL-OBSERVER-LEARNING-2026-11-20.md`; rung placement: sub observers + learning are an add-on from 'good' upward; guards (drift canary, admission rule) are included from 'good'.\n")
A("## 5. Bot swarms and all-AI resilience (, ): see `SYL-SWARM-AND-AI-RESULTS-2026-11-20.md`\n")
SG = J("syl/SWARM-GRID.json")
def _sw(case, N, k):
    r = SG[f"{case}|{N}|sketch{1 if N > 20000 else 0}"]["res"]; last = max(int(x.split(".")[0]) for x in r); return [v for n, v in r[f"{last}.4"].items if n.startswith(k)][0]
rows_ = []
for rg, k in (("good", "K0"), ("better", "K3"), ("best", "K4"), ("max", "K6")):
    cells = []
    for N in (1000, 100000):
        cells.append(" / ".join("%.0f%%" % (100 * _sw(c, N, k)["catch"]) for c in CS))
    rows_.append([rg, k, cells[0], cells[1], " / ".join("%.1f%%" % (100 * _sw(c, 100000, k)["fpr"]) for c in CS)])
    add_csv("syldrun", "SW", rg, "Syldrun swarm rung " + k, "SW", f"adaptive-swarm catch 1k {cells[0]}; 100k {cells[1]}", offer="license | rent | contract", flag="stand-in swarm model (A)")
A("\n".join(table(["Rung", "Swarm features", "Catch, adaptive swarm, 1,000 bots (w/m/b)", "100,000 bots", "False alarms (100k)"], rows_)) + "\nK0 = existing per-item stack, K3 = + timing and similarity (flags legit crowds, not for sale alone), K4 = + identity graph (safe correlation), K6 = + observer template memory. Worst-case adaptive swarms stay mostly uncaught at every rung.\n")
A("## 6. Demo / sample tiers (, : the sample or demo is the bait). Options only; what to release and when is the decision, with counsel\n")
DEMO = [["D0", "Public swarm-detection benchmark / challenge (generic classes, public scoring, leaderboard)", "none", "per-item detection is blind to swarms; the owner framed and measured it"], ["D1", "Open sample baseline from public techniques only", "none if clean-room", "reference to compare against"], ["D2", "Hosted black-box scoring demo", "behaviour exposes structure by probing; after filing only", "real performance without shipping code"], ["D3", "Closed-door NDA demo", "the full architecture", "full capability; only after filing or with written clearance"]]
A("\n".join(table(["Demo tier", "What", "Exposure of the unfiled IP", "Would prove"], DEMO)) + "\nStanding rule: demos use only free public things, nothing of the, until filed. Details and the must-stay-private list: the demo-readiness section of `SYL-SWARM-AND-AI-RESULTS-2026-11-20.md`.\n")
for d in DEMO: add_csv("syldrun", "DM-" + d[0], "lite", "Syldrun demo tier " + d[0] + ": " + d[1], "DEMO", "exposure: " + d[2], price=(0, 0, 0), offer="decision pending", flag="no IP released unless decision open")
A("## 7. Deal types\n" + OFFER + ". Samples first ():  combination.\n")
# ============================================================ NUCLEAR (private)
Nc = new("nuclear", f"TIER CATALOG, NUCLEAR (PRIVATE, EXPORT-SENSITIVE), {now}", "Kept apart (the 'nuclear separate ofc'). Site-level, balance-of-plant, non-safety items only; no core, fuel, enrichment, weapons, reprocessing or plant-control detail. " + HONEST)
A = Nc["md"].append; n = J(NUC + "/ck/nuclear_final.json")
NAME = {"N1": "Site steam extraction driving absorption cooling", "N2": "Ice / thermal store for data-centre cooling peaks", "N3": "Fibre sensing, hold-until-change reporting (advisory)", "N4": "Heat-to-power cycles on site heat", "N5": "Shielding mass trades (generic materials)", "N6": "Plasma-facing wall heat flux (generic)"}
def head(k):
    out = {}
    for c in CS:
        d = n[k][c]
        if k == "N1": out[c] = (d["public_best_no_enablers"]["net_MWe_equiv"], d["best_with_enablers"]["net_MWe_equiv"], "net MWe-equiv")
        elif k == "N2": out[c] = (d["public_best"]["saved_per_1000m3"], d["best_with_his"]["saved_per_1000m3"], "MWh/day per 1000 m3")
        elif k == "N3": out[c] = (d["public_best"]["net_M_per_year"], d["best_with_his"]["net_M_per_year"], "net $M/yr")
        elif k == "N4": out[c] = (d["public_best_eta"]["eta"], d["his_best_eta"]["eta"], "efficiency")
        elif k == "N6": out[c] = (d["public_best"].get("q"), d["his_best"].get("q"), "allowable flux (see file)")
        else: out[c] = None
    return out
rows = []
for k in ("N1", "N2", "N3", "N4", "N5", "N6"):
    h = head(k)
    if h["mid"] is None: s = "areal-mass trade (see private results file); the materials save 0% vs best public in every row of the model"; unit = "kg/m2"
    else: s = " ; ".join(f"{c}: public {h[c][0]:.3g} -> with the {h[c][1]:.3g}" if isinstance(h[c][0], (int, float)) and isinstance(h[c][1], (int, float)) else f"{c}: see file" for c in CS); unit = h["mid"][2]
    rows.append([k, NAME[k], unit, s])
    for r_, txt in zip(RUNGS, ("guide + method note (public practice, no enablers)", "public best design sheet", "single best enabler retrofit", "two to three enablers", "full enabler winner (all enablers of the best design)", "full winner + large-scale variant (N1: 20 MWt)")):
        add_csv("nuclear", k, r_, f"{NAME[k]}: {txt}", "IP", s, price=ph(r_, "SVC"), offer="license | design study | contract (non-safety scope)", flag="PRIVATE / export-sensitive")
A("## 1. Lines, with the headline model numbers (private results file has the rest)\n"); A("\n".join(table(["Line", "Name", "Metric", "Worst / mid / best: public best -> with the enablers"], rows)) + "\n")
A("## 2. Rungs on every line\n- lite: guide and method note (public practice only)\n- budget: public best design sheet\n- good: best single enabler retrofit\n- better: two to three enablers\n- best: full enabler winner\n- max: full winner at large scale (N1 at 20 MWt)\nPlaceholder prices use the same doubling curve with the service multiplier; none is a quote. Export-control and licensing review is required before ANY release (flag).\n")
# ============================================================ TRADE SECRETS (private)
Ts = new("trade_secrets", f"TIER CATALOG, TRADE SECRETS (PRIVATE), {now}", "Items the owner keeps closed-door (the A4: '';  on boron: trade secrets would be best because it is closed doors). Offered only as NDA packages, rented know-how or contracts, never as published specs. " + HONEST)
A = Ts["md"].append
ch = J("ck/chamber_results.json")
A("## 1. BAs growth / making chamber (s4b_chamber)\n"); A("Score is a unit-free balance of loss, energy, throughput, inventory and hazard. Rungs: lite = public cluster tool as a reference sheet; budget = the plain design; good = the + public options; better = the + all options; best/max = best option subset found.\n")
rows = []
for c in CS:
    x = ch[c]; rows.append([c, f"{x['best_public_with_public_options_score']:.2f}", f"{x['best_his_step4_score']:.2f}", f"{x['best_his_with_public_options_score']:.2f}", f"{x['best_his_all_score']:.2f}", x["verdict_vs_stronger_public"], f"{x['extra_score_needed_to_tie_pct']:.0f}%"])
    for r_, sc in zip(RUNGS, (x["best_public_with_public_options_score"], x["best_his_step4_score"], x["best_his_with_public_options_score"], x["best_his_all_score"], x["best_his_all_score"], x["best_his_all_score"])): add_csv("trade_secrets", "BA-chamber", r_, f"BAs growth chamber {r_} ({c})", "NDA", f"score {sc:.2f}; verdict vs strongest public {x['verdict_vs_stronger_public']}", price=ph(r_, "SVC"), offer="NDA package | know-how rental | contract", flag="TRADE SECRET")
A("\n".join(table(["Case", "Strongest public", "The plain", "The + public options", "The + all options", "Verdict vs strongest public", "Extra score to tie"], rows)) + "\n")
A("Honest note: against the strongest public design the chamber trails in the WORST case and wins in the middle and best cases.\n")
A("## 2. Closed-door recipe lines carried from 19 Nov (diamond-replacement making methods, new media)\n")
for ln in T.LINES:
    if ln["code"] in TS_LINES:
        A(f"### {ln['code']}: {ln['name']}\n"); A("\n".join(table(["Band", "Kind", "Status", "What is offered", "Note"], [[b["band"], b["kind"], b["status"], b["name"], b["note"]] for b in ln["bands"]])) + "\n")
        for b in ln["bands"]: Ts["csv"].append(dict(line=ln["code"], rung="B%02d" % b["band"], band=b["band"], name=b["name"], kind=b["kind"], metrics=f"status {b['status']}", placeholder_low_usd="", placeholder_mid_usd="", placeholder_high_usd="", offer_types="NDA package | know-how rental | contract", flag="TRADE SECRET " + b["note"]))
A("## 3. Counter-agent and coated-channel recipes\nThe agent choice, burst timing and channel geometry are recipes; whether they are patented or kept secret is for counsel (public overlaps are flagged in RESULTS-STEP4B-CHAMBERS-COUNTER).\n")

# ============================================================ cross-application (-)
FA = F["md"].append
CX = J(W + "/ck/cross_shapes_mass.json"); CP = list(csv.DictReader(open(W + "/ck/cross_pairs_public.csv"))); CC = J(W + "/ck/cross_counts.json")
NJ = J(NUC + "/cross_nuclear.json"); import glob
def _cw(sweep):
    n = len(sweep) * 3; c = sum(1 for p in sweep for k in CS if sweep[p][k]["curved_beats_angled"]); return c, n
c, n = _cw(CX["sweep"]); FA("## 5. Ease-of-making tiers, build-speed tiers and the laptop / edge class (the #0918, #0785; added by the  AI audit)\n")
EZ = [["Easiest", "flat or cylindrical spreaders, plain channels, standard heat store, rate / identity layers in software", "fastest to build; every rung from lite"], ["Middle", "helix and honeycomb channels, coated channels, prism links, stacked modules with plain joints, observer learning", "weeks to months of tooling"], ["Hardest", "tree / vein / root networks, pinecone-scale shells, nature-shape stacked ship with detachable modules, BAs growth at scale (private), full lock stack plus worlds", "slowest; needs the most validation"]]
FA("\n".join(table(["Ease tier", "Examples", "Build speed"], EZ)) + "\nDifficulty ranking is a rubric (A), not a measurement. Speed tiers: fastest to build = the easiest tier at the lite / budget rungs; cheapest = lite; max = hardest tier at the max rung. Laptop / edge class (the #0785: smaller stacks and fewer HBM + GPU + towers): the lite and budget rungs of each hardware line, defined as one base, 2 to 4 HBM stacks and one GPU die (A, a labelled definition, the to change).\n")
for e_ in EZ: add_csv("full", "EZ", "good", "Ease tier " + e_[0] + ": " + e_[1][:60], "SVC", e_[2], flag="rubric (A)")
FA("## 4. Cross-application: shapes on every part, mass-trade knob, quantum, all-vs-all ( to )\n")
FA(f"Shape sweep, 21 shapes x rigid/non-rigid x {len(CX['sweep'])} public parts (rocket, AI stack, ALL quantum parts, BAs vessel): curved beats sharp-angled in {c} of {n} part-case cells; angled/triangulated wins on frames, shielding stacks and nested frames (stiffness per mass). Full tables: `CROSS-APPLICATION-WRITEUP-2026-11-20.md`. It is a screen on tabulated attributes (A), not a physics loop.\n")
FA("\n".join(table(["Mission", "keep as savings / payload / reinforcement (mid)", "protection"], [[m, "%.0f%% / %.0f%% / %.0f%%" % tuple(100 * CX["mass_trade"]["mid"]["missions"][m][k] for k in ("keep_as_savings", "spend_on_payload", "spend_on_local_reinforcement")), "%.0f%%" % (100 * CX["mass_trade"]["mid"]["missions"][m]["risk_protection"])] for m in CX["mass_trade"]["mid"]["missions"]])) + "\n")
for m in CX["mass_trade"]["mid"]["missions"]: add_csv("full", "X1", "good", "Stacked-ship mass trade: " + m, "SVC", "mid mix payload %.0f%% reinforce %.0f%%" % (100 * CX["mass_trade"]["mid"]["missions"][m]["spend_on_payload"], 100 * CX["mass_trade"]["mid"]["missions"][m]["spend_on_local_reinforcement"]), flag="the stacked design; modular/detachable = PUBLIC")
top = sorted([r for r in CP if r["plausible"] == "True" and r["home"] == "False"], key=lambda r: -float(r["mid"]))[:10]
FA(f"All-vs-all: {CC['items']} items x {CC['targets']} targets, both ways. Plausible public cross-domain pairings (screen, worst/mid/best):\n"); A("\n".join(table(["Item", "Target", "w/m/b"], [[r["item_name"], r["target_name"], "%s/%s/%s" % (r["worst"], r["mid"], r["best"])] for r in top])) + "\n")
for r in top: add_csv("full", "X2", "good", r["item_name"] + " -> " + r["target_name"], "ASSY", "screen mid %s" % r["mid"], flag="screen only, needs bespoke sim")
FA(f"Private-catalog pairings: a private-catalog pairing improved heat/cost targets, see private file (count {CC['secret'][1]} plausible).\n")
tsx = open(TS_DIR + "/CROSS-ALL-VS-ALL-TRADE-SECRETS-2026-11-20.md").read; Ts["md"].append("## 4. Cross-application / all-vs-all, trade-secret pairings (, )\nFull private list: `CROSS-ALL-VS-ALL-TRADE-SECRETS-2026-11-20.md` in this folder. Summary: " + f"{CC['secret'][1]} plausible, {CC['secret'][2]} cross-domain; nuclear-target pairings that use a secret item are in the private nuclear folder only (pair IDs listed in the file above).\n")
Nc["md"].append("## 4. Cross-application / all-vs-all inside the nuclear run (, ), conceptual only\nFull private file: `NUCLEAR-CROSS-ALL-VS-ALL-PRIVATE-2026-11-20.md`. Nuclear parts shape sweep: curved wins %d of %d cells; %d plausible item pairings against the nine conceptual targets (%d cross-domain). Government-flagged topics named for the lawyer, not modelled.\n" % (*_cw(NJ["sweep"]), NJ["nuclear"][1], NJ["nuclear"][2]))
SC = J(NUC + "/ck/nuclear_scale.json")["res"]
Nc["md"].append("## 5. Size / mass scale sweep, 1 kWe to 1 GWe (), conceptual only\nFull private file: `NUCLEAR-SIZE-SCALE-PRIVATE-2026-11-20.md` and `.pdf`. Mid case, the stack: " + "; ".join("%s %.0f kg %.1f W/kg" % (lab, SC["mid|%d" % p]["the"]["mass"], SC["mid|%d" % p]["the"]["spec_w_kg"]) for lab, p in (("1 kWe", 1000), ("10 kWe", 10000), ("100 kWe", 100000), ("1 MWe", 1000000))) + ". Core design, fuel, enrichment, weapons-relevant items, shield design, safety systems and thermal propulsion are flagged for the lawyer and not modelled.\n")
for lab, p in (("1 kWe", 1000), ("10 kWe", 10000), ("100 kWe", 100000), ("1 MWe", 1000000), ("10 MWe", 10000000)):
    add_csv("nuclear", "SZ", "good", "Nuclear size class " + lab + " (conceptual, balance of plant)", "SVC", "mid the stack %.0f kg, %.1f W/kg, %.1f W/L" % (SC["mid|%d" % p]["the"]["mass"], SC["mid|%d" % p]["the"]["spec_w_kg"], SC["mid|%d" % p]["the"]["w_per_l"]), flag="conceptual; flagged items not modelled")
exec(open(W + '/tiers4b/tiers_add4b.py').read)
# ============================================================ write
FN = {"full": ("TIER-CATALOG-FULL-STEP4B-2026-11-20", W), "syldrun": ("TIER-CATALOG-SYLDRUN-2026-11-20", W), "nuclear": ("TIER-CATALOG-NUCLEAR-PRIVATE-2026-11-20", NUC), "trade_secrets": ("TIER-CATALOG-TRADE-SECRETS-PRIVATE-2026-11-20", TS_DIR)}
for cat, (nm, d) in FN.items:
    os.makedirs(d, exist_ok=True); os.chmod(d, 0o700) if d != W else None
    p = os.path.join(d, nm + ".md"); open(p, "w").write("\n".join(OUTC[cat]["md"]) + "\n"); os.chmod(p, 0o600)
    cols = ["line", "rung", "band", "name", "kind", "metrics", "placeholder_low_usd", "placeholder_mid_usd", "placeholder_high_usd", "offer_types", "flag"]
    p2 = os.path.join(d, nm + ".csv")
    with open(p2, "w", newline="") as fh: w = csv.DictWriter(fh, fieldnames=cols); w.writeheader; w.writerows(OUTC[cat]["csv"])
    os.chmod(p2, 0o600); print(cat, len(OUTC[cat]["md"]), "md blocks", len(OUTC[cat]["csv"]), "csv rows", p)
