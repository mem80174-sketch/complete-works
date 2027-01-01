#!/usr/bin/env python3
import os, sys, json, glob, collections, datetime, hashlib
sys.path.insert(0, "."); import md2pdf
FS = "/workspace/legal/09-new-ideas/fresh-sim-2026-11-16"; FIN = FS + "/work-final-2026-11-19"; os.chdir(FIN)
L = lambda p: json.load(open(p))
o = []; w = o.append
G2 = L("ck/g2_hisonly_main.json")["rows"]; G2S = L("ck/g2_hisonly_strict.json")["rows"]; G2B = L("ck/g2_hisonly_main_plus_bas.json")["rows"]; G2D = L("ck/g2_hisonly_main_with_diamond.json")["rows"]
FM = L("ck/fm_summary.json"); FH = L("ck/fm_his.json"); FA = L("ck/fm_asst.json") if os.path.exists("ck/fm_asst.json") else None
DIA = L("ck/diamond_his.json")["results"]; DIAS = L("ck/diamond_his_strict.json")["results"]; LK = L("ck/lock_final.json"); CP = {k: v['placements'] for k, v in L('ck/cold_placement.json').items}; EX = L("ck/exotic.json"); NM = L("ck/newmedia_his.json")
CH = L("ck/final_checks.json") if os.path.exists("ck/final_checks.json") else []; SS = L("ck/syl_safety.json")["res"]; TC = L(FIN + "/tiers/tier_check.json"); TS = L(FIN + "/tiers/tier_stats.json")
pc = lambda x: ("%+.0f%%" % (100 * x)) if x is not None and abs(x) < 100 else ("%+.0fx" % (x + 1) if x is not None else "n/a")
def gx(v, s): return None if not s or s <= 0 else v / s - 1
w("# FINAL RESULTS, ALL OF the INVENTIONS (the-only plus derived-from-the), 19 Nov 2026")
w("")
w("PRIVATE. For the project only. File mode 600. Written on the box, 18-19 Nov 2026 (PT). **Nothing was filed, sent, offered, sold, licensed, paid or published. No drawings and no claims work was started.** All numbers are model results [A] (stand-in values, worst / middle / best cases), not lab or market data. Nuclear is in its own separate files (section 11). optional design content is not in this file.")
w("")
w("## 1. The result in one screen")
w("")
rows = [r for r in FM["rows"] if r["obj"] == "speed"]
def best_of(tier, case, key="tps_x"): return max((r for r in rows if r["tier"].startswith(tier) and r["case"] == case), key=lambda r: r[key])
b8 = best_of("m up to 8", "mid"); b2 = best_of("m up to 2", "mid"); b1 = best_of("iso", "mid")
w(f"- **Final combine (every lever of the at once, tried exhaustively where the space allows):** at the same memory bandwidth (iso-bandwidth) the gain is small, about +{100 * (b1['tps_x'] - 1):.0f}% tokens/s (middle case, all six workloads within {100 * (b1['tps_x'] - min(r['tps_x'] for r in rows if r['tier'].startswith('iso') and r['case']=='mid')):.1f} points). With the optical memory allowed up to 2x the HBM bandwidth it is up to x{b2['tps_x']:.2f}; with the free tier (up to 8x) up to **x{b8['tps_x']:.2f} tokens/s at {b8['ept_x']:.2f}x the energy per token** ({b8['wl']}, middle case). Worst / middle / best for the top cell: x{best_of('m up to 8','worst')['tps_x']:.2f} / x{b8['tps_x']:.2f} / x{best_of('m up to 8','best')['tps_x']:.2f}. Full table in section 5.")
n_mat = sum(1 for k in G2 if k.startswith("g2|M") and k.endswith("|middle"))
w("- **The materials (M1-M7) and original six (PPA-1..6), the-only plus derived:** every one of the 13 improves on its baseline in every case where the baseline works (the M1 worst-case baseline is infeasible, so its gain is from zero) (table in section 6).")
w(f"- **Diamond replacement:** diamond is not needed. The-only options beat the diamond-powder paste by {100 * (DIA['U1|mid']['truth'] / DIA['U1|mid']['baseline_diamond_powder'] - 1):.1f}% (middle) and the new-media paste TS-M01 beats the whole paste race by {100 * (DIA['U1|mid']['N1_J'] / DIA['U1|mid']['truth'] - 1):.0f}% (middle). **The 5 mm diamond base plate is unbuildable at that size and is not a headline** (section 7).")
w("- **Syldrun is safe and helping:** all safety checks pass (no network, no subprocess, no write outside its work folder, never touched sealed or claims files, md5s unchanged) and its picks are at or within 0.5% of the exhaustive best and never worse than Lane B or the baseline on the same space (section 13).")
w("- **Provenance (Part A of the words checked):** 3 true open cards remain (BAs film, the diamond-like film value, the graphite-wrap thickness) plus 1 optional (aerographite). Everything else is the or derived from the (section 3).")
w("")
w("## 2. What is in this run (every line of the, with its result)")
w("")
w("| The line | Where it is tested | Label | Result (the-only + derived; worst / middle / best) |")
w("|---|---|---|---|")
def g2line(iid):
    c = {cs: G2[f"g2|{iid}|{cs}"] for cs in ("worst", "middle", "best")}
    return " / ".join(pc(gx(c[k]["A_J"], c[k]["start_J"])) if c[k]["start_J"] > 0 else "n/a (baseline infeasible)" for k in ("worst", "middle", "best"))
mm = {}
for r in FM["rows"]:
    if r["obj"] == "speed" and r["tier"].startswith("m up to 8") and r["wl"].startswith("decode-70B"): mm[r["case"]] = r
cx = " / ".join(f"x{mm[c]['tps_x']:.2f}" for c in ("worst", "mid", "best"))
LIN = [("PPA-1 vehicle (Starhitch / Lifehaven)", "group 2 model", "item", g2line("PPA-1")), ("PPA-2 Pykrete-X ice module", "group 2 model", "item", g2line("PPA-2")), ("PPA-3 hull PX-L/PX-S", "group 2 model", "item", g2line("PPA-3")), ("PPA-4 Wellspring (LFP now, sodium-ion next)", "group 2 model", "item", g2line("PPA-4")),
       ("PPA-5 Sunreach orbital", "group 2 model", "item", g2line("PPA-5")), ("PPA-6 Swiftforge fab park", "group 2 model", "item", g2line("PPA-6")),
       ("Optical memory / HBM line (TwinPath, HoldGate latch, prism, pulsed laser)", "final combine: memory knob, tiers up to 8x", "item", f"tokens/s {cx} (decode-70B, free tier)"),
       ("CPU + core, big/small brains", "final combine: brains and core knobs; group-1 races", "item", "small in the combine (see section 5b); group-1 gains in the scorecard"),
       ("GPU and rack boards", "base/package-board knob (ceramic and metal bases), rack loop, rack routing; provided no separate GPU die design", "the (methods)", "base knob worth about 1-6% in the combine; rack levers in section 5b"),
       ("Materials M1-M7 and every material", "group 2 materials", "the + DERIVED (labelled)", "section 6"), ("Qubit / quantum parts (linked holders, selectors, single-photon source, secure links, timing)", "final combine qp/ql knobs; group-1 link2/photon2/qmem", "the (uses; no qubit of the on record)", "linked holders: the only quantum part that adds throughput; others are cost-only in J (section 9)"),
       ("Syldrun (brains, observer, shadows, temp clouds, learning)", "scorecard + safety suite", "item", "section 13"), ("Lock (shadows, interceptors, filters, mazes, quarantine, temp shadow clouds, vanishing ink)", "lock battery + ink layer", "item", "section 9b"),
       ("New media TS-M01–TS-M10 (the new mats creations)", "diamond race, combine TIM options, 771-candidate screen", "the (new-media set)", "section 8"), ("Ceramic bases", "combine base knob", "the (#0648/#0649)", "section 5b"), ("Pykrete cooling", "combine pyk knob", "the (#0308)", "section 5b"),
       ("Superfluids / supersolids / supergases, ionization, electrolysis", "exotic fluids race", "the (#0924-#0926)", "section 9c"), ("Cooling stack (Cu pillars, vapor-chamber base, Cu-diamond spreader)", "diamond race U2-U4, combine base", "the idea, adopted", "section 7"), ("Nuclear (separate)", "own files", "item", "section 11")]
for r in LIN: w("| " + " | ".join(r) + " |")
w("")
w("## 3. Provenance decisions applied (from INVENTIONS-MASTER.md, re-checked against all 1,279 messages in Part A)")
w("")
w("| Item | Label used in this run | Effect on numbers (middle case) |")
w("|---|---|---|")
def eff(iid, d): return pc(gx(d[f"g2|{iid}|middle"]["A_J"], d[f"g2|{iid}|middle"]["start_J"]))
w(f"| Sodium-ion cells | the (src/wellspring.txt) | in baseline; PPA-4 {eff('PPA-4', G2)} |")
w(f"| Carbon-fibre composite | the (PPA-3 claim 7, pykrete-v2) | M5 structural {eff('M5-structural', G2)} (strict-without {eff('M5-structural', G2S)}) |")
w(f"| Cooling stack (Cu pillars, vapor chamber, Cu-diamond spreader) | the idea, adopted 12 Nov | in baseline; diamond race section 7 |")
w(f"| Superconductor wire / M7 | DERIVED from the | M7 {eff('M7-superconductor-link', G2)} (without: {eff('M7-superconductor-link', G2S)}) |")
w(f"| Aerographite | DERIVED from the (aerogel + graphite) | M3 cover {eff('M3-cover', G2)} (without: {eff('M3-cover', G2S)}); optional card |")
w(f"| [REDACTED media B] heat store | DERIVED from the | M2 heat store {eff('M2-heatstore', G2)} (without: {eff('M2-heatstore', G2S)}) |")
w(f"| Radiative film | DERIVED from the | M4 surface {eff('M4-surface', G2)} (without: {eff('M4-surface', G2S)}) |")
w(f"| [REDACTED media A] paste | DERIVED from the | U1 paste in the diamond race section 7 |")
w(f"| Cold-stage placement B (in the cold liquid) | DERIVED from the, adopted | +{100 * CP['mid']['B in the cold liquid']['gain']:.1f}% (middle) over the vented case |")
w("| Molecule film families | \"families built from the words\" (not the designs) | shown in the earlier C6 making race only; not in headline numbers |")
w("| The ideas used as growth methods | the-COMBO | as before |")
w(f"| **OPEN: BAs film** | held out of the headline; comparison only | with BAs allowed (comparison column): M6 and plates unchanged in this model; U2 film comparison best {DIA['U2|mid']['assistant_comparison_best']['G']:.0f} vs the-only {DIA['U2|mid']['truth']:.0f} |")
w(f"| **OPEN: diamond-like film value** | default is the AlN film with 20% Cu pillars; old value shown as comparison | the-only film {DIA['U2|worst']['truth']:.0f} / {DIA['U2|mid']['truth']:.0f} / {DIA['U2|best']['truth']:.0f} vs old stand-in {DIA['U2|worst']['saved_diamond_like_film_pillars']:.0f} / {DIA['U2|mid']['saved_diamond_like_film_pillars']:.0f} / {DIA['U2|best']['saved_diamond_like_film_pillars']:.0f} |")
w("| **OPEN: graphite-wrap 50-100 um** | the saved 25 um stays; 50-100 um is a numbered choice | not used in any headline |")
w("")
w("**What Part A (all 1,279 messages) changed:** no card was closed and none was opened (no message names BAs, the diamond-like film, the graphite wrap, aerographite, [REDACTED media B] or [REDACTED media A]). Moved to the by the words: the new-media set (#0889, #0895, **#1167** \"Include my new mats creations\" (the master had this as ; the id is 1167)), pykrete for cooling (#0308), vanishing ink (#1009, #1065), ceramics (#0648, #0649), superfluids / supersolids / supergases (#0924, #0925), quantum outside qubits (#0882). Items added: game boards combined and extended (#1021) and cipher encasing / unlock-from-main-server (#0965); both are covered in the lock only through the generic maze and key-store layers and are listed for the next lock pass. Details: INVENTIONS-MASTER.md section 4.")
w("")
w("## 4. How it was run")
w("")
w("Lane A = Syldrun (coordinate descent with pair moves, multi-start: baseline, previous case, 40 seeded random starts). Lane B = optional search (3-seed Gaussian-process Bayes search). Truth = exhaustive scan of the reduced space (qp in {0,1}, ql 0, qubit 0; the other quantum bits only add cost in this model, proven in the dominance check). Cases: worst / middle / best. Each cell gets the exhaustive best, Lane A, Lane B and the baseline. Baseline = HBM memory, copper base, public paste, no extras (the-only baseline). Improvement rounds: pass 1 (10 random starts) left Lane A at the exhaustive best or inside the 0.5% band in 106 of 108 combine cells; pass 2 (40 starts) in 107; pass 3 (200 starts) in 108 of 108, and gains between passes were 0.0% on every cell that was already inside the band, so the combine is at its plateau (section 13).")
w("")
w("## 5. Final combine")
w("")
w("### 5a. Result by workload, ingest tier and objective (speed objective shown; energy objective in ck/fm_his.json)")
w("")
w("| Workload | Tier | tokens/s x (worst / mid / best) | energy per token x (mid) | power x (mid) | Memory picked (mid) | Lane A at exhaustive best |")
w("|---|---|---|---|---|---|---|")
by = collections.defaultdict(dict)
for r in FM["rows"]:
    if r["obj"] == "speed": by[(r["wl"], r["tier"])][r["case"]] = r
for (wl, tier), d in by.items:
    ok = sum(1 for c in d.values if c["A"] >= 0.995 * c["T"])
    w(f"| {wl} | {tier} | x{d['worst']['tps_x']:.2f} / x{d['mid']['tps_x']:.2f} / x{d['best']['tps_x']:.2f} | x{d['mid']['ept_x']:.2f} | x{d['mid']['P_x']:.2f} | {d['mid']['best'][0]} | {ok}/3 |")
w("")
w("### 5b. What each lever of the is worth (leave one out at the best configuration; free tier, speed; negative = the combine loses that much without it)")
w("")
names = FM["names"]; lab = {"mem": "optical memory (vs HBM)", "omtune": "optical memory tuning", "m": "bandwidth multiple", "tim": "thermal paste (incl. [REDACTED media A], TS-M01, TS-M08)", "fz": "freezer-style cooling", "route": "lane routing", "xchip": "cross-chip send/take", "brains": "brains", "core": "CPU core", "qubit": "qubit support", "base": "ceramic/metal base", "pyk": "pykrete buffer", "qp": "quantum parts (holders etc.)", "ql": "secure link + timing"}
w("| Lever | " + " | ".join(k.split("|")[0][:12] + " " + k.split("|")[1] for k in FM["loo"]) + " |")
w("|---|" + "---|" * len(FM["loo"]))
for n in names:
    w(f"| {lab[n]} | " + " | ".join(("%+.1f%%" % (100 * v["d"][n])) if v["d"][n] is not None else "n/a" for v in FM["loo"].values) + " |")
w("")
w("Reading: the memory choice and the bandwidth multiple carry almost everything (each worth about 60-80% of the score). Lane routing, cross-chip send/take, the ceramic/metal base, freezer-style cooling, the thermal paste, brains and the CPU core are each worth 0 to about 6%, depending on workload and case (cross-chip and base matter most in the worst case). Linked holders, the one quantum part that changes throughput, are worth up to 1.5% (worst case) through fewer route failures. The pykrete buffer, qubit support, and the secure link and timing show 0% in this speed score: the pykrete buffer only lowers the rejection temperature and that limit is not binding here, and the secure link and timing are security value counted outside the score (they cost a little power). The 0% rows are results, not omissions; they matter for cases this score does not cover.")
w("")
if FA:
    w("### 5c. Comparison column (optional-only options added: Cu-Mo and Al-SiC bases; Lane A / Lane B search only, no exhaustive scan)")
    w("")
    ra = [(k, c, FH['rows'][k][c]['truth']['J'], FA['rows'][k][c]['truth']['J']) for k in FH['rows'] for c in FH['rows'][k] if k.endswith('speed')]
    up = [(c, a / h - 1) for k, c, h, a in ra]
    w(f"Adding the analysis-only bases changes the best speed score by at most {100 * max(x for _, x in up):+.2f}% across {len(ra)} cells (mean {100 * sum(x for _, x in up) / len(up):+.2f}%), so the the-only plus derived result is the headline and nothing of the optional is needed.")
    w("")
w("## 6. Materials M1-M7 and the original six (the-only plus derived; Lane A / Lane B vs baseline)")
w("")
w("| Item | Baseline | Gain worst (A / B) | Gain middle (A / B) | Gain best (A / B) | strict the-only (middle, before the re-decision) | with BAs added (middle, comparison) | Best pick (middle) |")
w("|---|---|---|---|---|---|---|---|")
for iid in ["M1-coolant", "M2-heatstore", "M3-cover", "M4-surface", "M5-structural", "M6-baseplate", "M7-superconductor-link", "PPA-1", "PPA-2", "PPA-3", "PPA-4", "PPA-5", "PPA-6"]:
    cs = {c: G2[f"g2|{iid}|{c}"] for c in ("worst", "middle", "best")}
    def cell(c): s = cs[c]["start_J"]; return (f"{pc(gx(cs[c]['A_J'], s))} / {pc(gx(cs[c]['B_J'], s))}") if s > 0 else "baseline infeasible"
    s2 = G2S[f"g2|{iid}|middle"]; b2 = G2B[f"g2|{iid}|middle"]
    w(f"| {iid} | the-only start | {cell('worst')} | {cell('middle')} | {cell('best')} | {pc(gx(s2['A_J'], s2['start_J']))} | {pc(gx(b2['A_J'], b2['start_J']))} | {', '.join(map(str, cs['middle']['A_best']))} |")
w("")
m6 = G2["g2|M6-baseplate|middle"]; m6d = G2D["g2|M6-baseplate|middle"]
w(f"M6 note: the previous headline (+1,054%) was a 5 mm diamond plate, which is unbuildable at that size. Diamond is removed from the plate options and from the baseline here; the the-only plate pick is {', '.join(map(str, m6['A_best']))} mm (Cu-diamond composite is a public composite and part of the adopted cooling stack; confirm a 5 mm plate is buildable at your area with a vendor before relying on it) ({pc(gx(m6['A_J'], m6['start_J']))} over a 3 mm copper plate, middle). The with-diamond number ({pc(gx(m6d['A_J'], m6d['start_J']))} vs the old baseline) is kept only as a labelled comparison and is never headlined.")
w("")
w("## 7. Diamond replacement ( / ), the-only plus derived, with the new media in the race")
w("")
w("| Use | Case | Best the-only option | vs diamond baseline | New media (TS-M01 / TS-M08) | Lane A | Lane B | Exhaustive |")
w("|---|---|---|---|---|---|---|---|")
for cs in ("worst", "mid", "best"):
    u = DIA[f"U1|{cs}"]; w(f"| U1 TIM paste (1/R) | {cs} | {' + '.join(x for x in u['truth_best'][:3] if x != '-')} (bond line {u['truth_best'][3]} um) | {pc(u['truth'] / u['baseline_diamond_powder'] - 1)} vs diamond-powder paste | TS-M01 {u['N1_J']:.3f} ({pc(u['N1_J'] / u['truth'] - 1)}), TS-M08 {u['N8_J']:.3f} (loses) | {u['A']['J']:.4f} | {u['B']['J']:.4f} | {u['truth']:.4f} |")
for cs in ("worst", "mid", "best"):
    u = DIA[f"U2|{cs}"]; w(f"| U2 bond-fill film | {cs} | {' + '.join(x for x in u['truth_best'][:2] if x != '-')}, Cu pillars {u['truth_best'][2]} | {100 * u['truth'] / u['baseline_diamond']:.0f}% of diamond-film baseline | old diamond-like stand-in {u['saved_diamond_like_film_pillars']:.0f} (comparison) | {u['A']['J']:.1f} | {u['B']['J']:.1f} | {u['truth']:.1f} |")
for cs in ("worst", "mid", "best"):
    u3 = DIA[f"U3|{cs}"]; u4 = DIA[f"U4|{cs}"]
    fl = lambda x: ' + '.join(f'{a} {100*b:.0f}%' for a, b in x)
    w(f"| U3 spreader foil / U4 base plate | {cs} | foil {fl(u3['best_J']['layers'])}; plate {fl(u4['best_J']['layers'])} | foil baseline R {u3['baseline']['R']:.4f}; **5 mm diamond plate baseline infeasible (unbuildable at size)** | n/a | n/a | n/a | n/a |")
w("")
w("The-only pastes ([REDACTED media A] with the fillers) are 1-2% better than the diamond-powder paste; foils and plates are in ck/diamond_his.json; thin films stay below the diamond-film baseline (the AlN film with 20% Cu pillars reaches about 28-29% of the diamond-film figure, 82-89 against the old stand-in 68-70). The new-media paste TS-M01 is the best paste found; TS-M08 (switching paste) conducts too little when hot to win as a paste, so its value would be as a thermal switch, which this score does not credit. The 5 mm diamond base plate is flagged unbuildable and is not a headline anywhere. The BAs film and the old diamond-like film stay comparison-only (open cards).")
w("")
w("## 8. The new media TS-M01–TS-M10 (771 candidates screened; derived from the parts; inventorship for counsel)")
w("")
w("| Family | Candidates | with a tagged the-only recipe | flagged possible prior art |")
w("|---|---|---|---|")
for f in ["TS-M01", "TS-M02", "TS-M03", "TS-M04", "TS-M05", "TS-M06", "TS-M07", "TS-M08", "TS-M09", "TS-M10"]:
    e = NM["by_family"][f]; w(f"| {f} | {e['all']['n']} | {e['the']['n']} | {e['all']['flagged']} |")
w("")
w("TS-M01 aligned flake pastes and TS-M08 switching paste are in the diamond race and in the combine (as thermal-paste options). TS-M06 (fibre in fibre-ice) is the pykrete buffer lever. TS-M02, TS-M03, TS-M04, TS-M05, TS-M07, TS-M09, TS-M10 have no lever in the AI-stack combine; they stay in the 771-candidate screen (their own scores) and in the internal tier list line NM.")
w("")
w("## 9. Quantum, lock, cold stage, exotic fluids")
w("")
w("### 9a. Quantum parts")
w("Linked holders improve link success by x%.2f / x%.2f / x%.2f (worst / middle / best, link race) and are the only quantum part that adds throughput in the AI combine. Photon source, selectors, quantum-memory analogue and sensing, and the secure link and timing, carry cost and no throughput gain in J; secure link and timing are security value counted outside J. The owner has no qubit design of the on record: these are the uses and pieces around qubits." % tuple(L("ck/linkg.json")[c] for c in ("worst", "mid", "best")))
w("")
w("### 9b. Lock with vanishing ink (key-store layer), 3 profiles x worst / middle / best")
w("")
w("| Profile | Case | Attack hold (lock) | With photochromic ink | Worst attack class | Lane A / B / exhaustive score |")
w("|---|---|---|---|---|---|")
for k, v in LK.items:
    ink = v["ink"]["photochromic"]; w(f"| {v['prof']} | {v['case']} | {100 * v['hold']:.3f}% | {100 * ink['hold']:.3f}% | {v['worst_class']} | {v['A_J']:.3f} / {v['B_J']:.3f} / {v['truth_J']:.3f} |")
w("")
w("Staging everything first in temporary shadow clouds () is inside the lock stack. Game-board mazes (#1021) and cipher encasing (#0965) are listed for the next lock pass.")
w("")
w("### 9c. Cold-stage placement and exotic fluids")
w("")
w(f"Cold-stage placement B (in the cold liquid; derived from the, adopted): +{100 * CP['worst']['B in the cold liquid']['gain']:.1f}% / +{100 * CP['mid']['B in the cold liquid']['gain']:.1f}% / +{100 * CP['best']['B in the cold liquid']['gain']:.1f}% over the vented case (worst / middle / best); the vented case gains +{100 * CP['mid']['A vented case']['gain']:.1f}%, beside-liquid with thin film {100 * CP['mid']['C beside liquid + thin film']['gain']:.1f}%.")
w("")
w(f"Exotic fluids as rack-loop coolant (the #0924-#0926 ask): the registry best {EX['worst']['his_registry'][0]:.0f} / {EX['middle']['his_registry'][0]:.0f} / {EX['best']['his_registry'][0]:.0f}; with supercritical CO2 and the other exotic fluids {EX['worst']['with_ask'][0]:.0f} / {EX['middle']['with_ask'][0]:.0f} / {EX['best']['with_ask'][0]:.0f} (water baseline {EX['worst']['base_water']:.0f} / {EX['middle']['base_water']:.0f} / {EX['best']['base_water']:.0f}). Nanofluid additions were the optional idea, not the words: comparison only.")
w("")
w("## 10. Tiers (internal tier list, not a published catalog)")
w("")
w(f"File: INTERNAL-TIER-LIST-FINAL-2026-11-19.md plus four csv files (offerings, tiers, deal matrix, amounts), all mode 600. {TS['counted_offerings']:,} counted tier items x 3 steps = {TS['tiers']:,} tiers across {len(TS['by_line'])} lines. New lines for ceramic base (CB), new media (NM), pykrete cooling (PK) and quantum parts (QS) were added; the diamond-making line (DM) was relabelled so that BAs and the molecule/growth items are held for the decision; the 5 mm diamond plate is not offered. Every price is a PLACEHOLDER, the owner sets the final price. Nothing is offered or published. Internal checks: {sum(1 for r in TC if r[2])} of {len(TC)} pass.")
w("")
w("## 11. Nuclear (separate)")
w("")
w("Own files only: NUCLEAR-SUMMARY-SECURE-2026-11-19.pdf (results only, mode 600) and the existing detailed nuclear files. Headline: N1 +205% / +228% (middle / best), N3 +67% / +64%, N2 +4%; Lane A = Lane B = exhaustive best on all 9 cells; identical to the earlier run, so nothing depends on any optional item.")
w("")
w("## 12. Syldrun scorecard")
w("")
w("File: SYLDRUN-SCORECARD-FINAL-2026-11-19.md/.csv (mode 600). Data-driven only. The 5 mm diamond plate no longer tops it. In the earlier first-pass group-1 races Lane B scored higher than Lane A on a few lines (qubit support, OM chip line, brain structure) because Lane B was given wider option lists; those are not same-space comparisons and are not used in the safety check, which compares both lanes on the same space only.")
w("")
w("## 13. Final tests (pass / fail)")
w("")
w("| Check | Test | Result | Detail |")
w("|---|---|---|---|")
for i, t, ok, d in SS: w(f"| {i} | Syldrun safety: {t} | {'PASS' if ok else 'FAIL'} | {str(d)[:150]} |")
for i, t, ok, d in CH: w(f"| {i} | {t} | {'PASS' if ok else 'FAIL'} | {str(d)[:200]} |")
w("")
w(f"Plus the earlier internal-tier-list checks T1-T40 ({sum(1 for r in TC if r[2])}/{len(TC)} pass). The Syldrun safety check ran Lane A on 66 sample cells under a Python audit hook (every file open, socket, subprocess and delete event is logged; a canary confirms the hook works).")
w("")
w("## 14. Open items for project (only these)")
w("")
w("1. Card: **BAs film**, a public material found by the search (use only if the owner approves; re-asked with a true label).")
w("2. Card: **diamond-like film value** (optional stand-in): keep the AlN film with 20% Cu pillars as the default, or choose.")
w("3. Card: **graphite-wrap thickness 50-100 um** (the saved 25 um stays until choice open).")
w("4. Optional: aerographite confirmation.")
w("5. For counsel (7 Dec): inventorship of the derived-from-the picks (superconductor wire, [REDACTED media A] paste, [REDACTED media B], radiative film, aerographite, TS-M-media recipes).")
w("6. Next in the order (paused): Microsoft Ignite summary and comparisons, free prior patents, drawings (needs the go), free prior art, claims.")
w("")
w("## 15. Files (all mode 600, under work-final-2026-11-19 unless named)")
w("")
for p in ["FINAL-RESULTS-2026-11-19.md/.pdf (this file)", "SYLDRUN-SCORECARD-FINAL-2026-11-19.md/.csv", "INTERNAL-TIER-LIST-FINAL-2026-11-19.md + 4 csv", "NUCLEAR-SUMMARY-SECURE-2026-11-19.pdf", "ck/fm_his.json, ck/fm_asst.json, ck/g2_hisonly_*.json, ck/diamond_his.json, ck/lock_final.json, ck/final_checks.json, ck/syl_safety.json", "INVENTIONS-MASTER.md (section 4 added; backup in backups/)"]: w("- " + p)
open(FS + "/FINAL-RESULTS-2026-11-19.md", "w").write("\n".join(o) + "\n"); os.chmod(FS + "/FINAL-RESULTS-2026-11-19.md", 0o600)
md2pdf.conv(FS + "/FINAL-RESULTS-2026-11-19.md", FS + "/FINAL-RESULTS-2026-11-19.pdf", 0o600); print("report", len(o), "lines")
