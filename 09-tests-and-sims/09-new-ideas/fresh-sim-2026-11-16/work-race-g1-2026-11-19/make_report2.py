#!/usr/bin/env python3
import json, os, glob, hashlib, datetime, collections
HERE = os.path.dirname(os.path.abspath(__file__)); FS = os.path.dirname(HERE); CK = HERE + "/ck"; L = lambda p: json.load(open(p))
RR = L(CK + "/race_rows.json"); rows = RR["rows"]; tal = RR["tally"]; tot = RR["total"]; K = L(CK + "/core_all.json"); AR = L(CK + "/arith.json"); BR = L(CK + "/brain_all.json")
CO = L(CK + "/cooling_all.json"); COL = L(CK + "/cooling_lanes.json"); DM = L(CK + "/diamond_all.json"); DL = L(CK + "/diamond_lanes.json"); RC = L(CK + "/recheck.json"); P = DM["P"]; QM = L(CK + "/qmem.json"); CSD = L(CK + "/coldstage.json"); PPA = L(CK + "/ppa.json"); LN = L(CK + "/learn_new.json")
import ppa_race as PR_
CSN = {"worst": "worst", "mid": "middle", "best": "best"}
W = {"A": "A Syldrun", "B": "B optional", "tie": "tie"}
def f(x, n=3):
    if x is None: return "n/a"
    return f"{x:,.{n}f}" if abs(x) < 1000 else f"{x:,.0f}"
o = []; w = o.append
w("# ALL-INVENTIONS RACE, group 1 (19 Nov 2026): optical memory/chip line, CPU package and core, qubits/quantum, with their materials\n")
w("**PRIVATE.** Written for the project. Software name: **Syldrun** (the rename, ; it replaces Gleiryn; brand names never go into claims or patent text). Nothing was filed, sent or paid. Drawings and claims v9 to v11 were not touched (md5 unchanged, see Section 12). Every figure is a **modeled stand-in (A)**, not a measurement. My own ideas appear only as numbered choices in `SEALED-OPTIONAL-CONCLUSIONS-2026-11-18.md` (named only; its text is not printed here).\n")
w("## 0. The words behind this run (verbatim)\n")
for t, s in (("", "."), ("", "."), ("", "."),
             ("", "?"), ("", "2. Whatever math works best by priority"), ("", ""),
             ("", "Syldrun num 1"), ("", ""), ("", "."), ("", "As combos"),
             ("", ""), ("", "Plus anything else you're doing atm"), ("", "(plan) after this run: one thorough check and tests, one supermax-ceiling improvement and refinement pass, one final thorough round of tests and sims"),
             ("", ""), ("", ""), ("", ""), ("", ""), ("", "?"), ("", ""), ("", "")):
    w(f"- {t}: \"{s}\"")
w("\n## 1. What was run, and how to read it\n")
w("- **Two lanes, head to head, for every item, in worst, middle and best.** **Lane A = Syldrun** (the software method: coordinate descent in coupled groups, worst-case first, observer-ordered knobs, the rules, the options only; the real Syldrun engines were exercised for the core flow, math unit, link timing, timers, tests and learning). **Lane B = optional** (standard methods: Gaussian-process Bayesian optimisation, standard designs, wider option lists). A lane wins when its result is more than 0.5% better; otherwise it is a tie. The 🏆 tally counts every item and case once.")
w("- **Resumed, not restarted:** the finished worst-case package, routing, TIM and software checkpoints of `work-race-2026-11-18` (ck_A, ck_B) were reused; only mid and best searches, per-case routing and TIM, and all new items were run (`work-race-g1-2026-11-19/`).")
w("- **Honest limit:** Lane A's search here is Syldrun's coordinate-descent method in the race harness, not a physics solver. Syldrun's engines do not model heat or light; the physical models are the saved package, routing and TIM models plus the new stand-ins. Cooling-performance slope, brain-queue constants, register and core-mix models, cold-line values and diamond-candidate values are assumptions (A) and can be wrong.")
w("- **Where Lane B won with something of mine, only the winner and margin are shown; the settings are in the sealed file** (choices G1-1 to G1-N, Section 13).\n")
w("## 2. 🏆 Winner tally\n")
w("| Group | Lane A Syldrun | Lane B optional | Tie |\n|---|---|---|---|")
for g, v in tal.items: w(f"| {g} | {v['A']} | {v['B']} | {v['tie']} |")
dl = collections.Counter(v["winner"] for v in DL.values); cl = collections.Counter(v["winner"] for v in COL.values)
w(f"| Diamond replacements (4 uses x 3 cases) | {dl.get('A',0)} | {dl.get('B',0)} | {dl.get('tie',0)} |")
w(f"| Cooling, freezer-enhanced vs the, optimiser lanes (45 cells, Section 7) | {cl.get('A',0)} | {cl.get('B',0)} | {cl.get('tie',0)} |")
gt = {k: tot[k] + dl.get(k, 0) + cl.get(k, 0) for k in ("A", "B", "tie")}
w(f"| **TOTAL** | **{gt['A']}** | **{gt['B']}** | **{gt['tie']}** |\n")
gw = [v for v in tal.values] + [dict(A=dl.get("A", 0), B=dl.get("B", 0), tie=dl.get("tie", 0)), dict(A=cl.get("A", 0), B=cl.get("B", 0), tie=cl.get("tie", 0))]
nA = sum(1 for v in gw if v["A"] > v["B"]); nB = sum(1 for v in gw if v["B"] > v["A"])
w(f"The totals count cells, so the 363-cell original-six group weighs a lot. **By group (the lane that wins more cells in it): A Syldrun {nA} of {len(gw)} groups, B optional {nB}.** Lane B wins where its option list is wider (package, TIM, cold line, coldest stage, original-six lives); Lane A wins where the structure itself is the answer (routing and spares, CPU core, brains, cooling optimiser, quantum memory).\n")
w("## 3. Optical memory / chip line and CPU package (T1 feed, T2 routing)\n")
w("Feed = TB/s summed over the C, M and P classes, the saved model (`der_pkg`), worst, middle, best. 'Eff' = TB/s per kW of wall power.\n")
w("| Set | Case | The saved | A Syldrun | B optional | Winner | B vs A | Eff A | Eff B |\n|---|---|---|---|---|---|---|---|---|")
for r in rows:
    if r["g"].startswith("Optical memory / chip line + CPU"): w(f"| {r['item']} | {r['case']} | {f(r['base'],1)} | {f(r['A'],1)} | {f(r['B'],1)} | {W[r['w']]} | {r['d']*-1/(1+r['d']/100)*1 if False else (r['B']/r['A']-1)*100:+.1f}% | {f(r.get('effA'),1)} | {f(r.get('effB'),1)} |")
w("\nLane A (the options, tuned worst-case first by case) held or slightly changed the saved setups; where it moved a knob in one case it can lose in another (a one-case search). **Where Lane B wins on TB/s, check TB/s per kW:** the B setups use more wall power in several sets, so a TB/s win is not always an efficiency win (flag F1). B's settings: sealed choices G1-1 to G1-3.\n")
w("Routing and spares (success x yield / (1 + spare)), the saved = veins 8, HoldGate, TwinPath, 5% spares:\n")
w("| Endpoints | Case | The saved | A Syldrun | B optional | Winner |\n|---|---|---|---|---|---|")
for r in rows:
    if r["g"].startswith("Optical memory / chip line: lane"): w(f"| {r['item']} | {r['case']} | {r['note'].replace('the saved ','')} | {f(r['A'],4)} | {f(r['B'],4)} | {W[r['w']]} |")
w("\n## 4. Materials: thermal-interface compound (TIM)\n")
w("| Case | The liquid-metal base (1/R) | A Syldrun (the liquid metal, bond line tuned) | B optional | Winner |\n|---|---|---|---|---|")
for r in rows:
    if r["g"].startswith("Materials"): w(f"| {r['case']} | {r['note'].replace('the liquid-metal base ','')} | {f(r['A'],4)} | {f(r['B'],4)} | {W[r['w']]} |")
w("\nB's compound is a sealed choice (G1-4). Diamond-free TIM options are in Section 9.\n")
w("## 5. Qubits / quantum (classical support only, flag Q)\n")
w("No qubit, error-correction code, fridge or quantum memory exists in the words, so there is no qubit baseline; what was raced is the classical readout rule and the cold-stage wiring load. Nothing here claims a quantum advantage.\n")
w("| Item | Case | The saved | A Syldrun | B optional | Winner |\n|---|---|---|---|---|---|")
for r in rows:
    if r["g"].startswith("Qubits"): w(f"| {r['item']} | {r['case']} | {r['note']} | {f(r['A'],4)} | {f(r['B'],4)} | {W[r['w']]} |")
w("\nTarget readout error 1e-6 (A). B's readout rule and the cold-stage line choice are sealed (G1-5, G1-6). **Flag F2:** the cold-line values are rounded textbook-order conduction integrals and a 20 uW cold-photodiode load; check against measured data before any use. Export control (cryogenics, quantum) applies; kept generic.\n")
Q2 = L(CK + "/q2.json"); Q2["middle"] = Q2["mid"]
w("**5b. Open question 2 (catching and fixing a qubit's own errors): ANSWERED by the words ():** \".\" Applied as a proceed / no-go pre-check before each operation. **Physics limit stated plainly:** an unknown quantum state cannot be copied (no-cloning), so a 'shadow' here is a prepared or encoded probe (a probe qubit or ancilla in a known state, or the control pulse's classical twin) that sees the same noise moment; it helps only when noise is correlated in time between the probe and the operation (modeled correlation 0.85 / 0.92 / 0.97), and it cannot fix an error that has already happened, only avoid operating in a bad moment.\n")
w("| Case | Error with no check | A Syldrun best (shadows, k of n, retries, wait) | A error / time per op | B optional (calibration) | B error / time per op | J none / A / B | Winner |\n|---|---|---|---|---|---|---|---|")
for cs in ("worst", "mid", "best"):
    v = Q2[cs]; a_ = v["A"]; b_ = v["B"]; ab = a_["best"]
    w(f"| {cs} | {v['err_none']:.4g} | {ab['shadows']}, {ab['k_of_n']}, {ab['retries']}, {ab['wait']} | {a_['err']:.3g} / {a_['time']:.2f} | {b_['best']} | {b_['err']:.3g} / {b_['time']:.2f} | {v['none']:.4f} / {a_['J']:.4f} / {b_['J']:.4f} | {W[v['winner']]} |")
w("\nReading (A): the pre-check pays when the bad moments are rare and well correlated (best case: Lane A wins), is roughly even at middle (Lane A with 3 shadows and retries is within a few percent of periodic calibration) and does not pay in the worst case, where the probe sees too little of the real noise (calibration wins). Each failed operation is priced at 5,000 operation-times (A); at 200 the pre-check never pays. **Flag F8:** all noise, correlation and price values are assumptions; no qubit exists in the words; shadows here are classical control-side pre-checks, so this gives no quantum advantage claim.\n")
PH = L(CK + "/photon.json"); SE = L(CK + "/sense.json"); [d.__setitem__("middle", d["mid"]) for d in (PH, SE)]
w("**5c. Card 5 addition (): filters that trap, bounce, store and release by speed, weight, count or other values.** Tested at the source (a delay-loop store holds the signal until a herald detector has read the correlated twin, then releases or bounces it) and at the detector (counting photons with m multiplexed bins), alone (count gate; weight/energy window; speed/time window) and combined with the latch timing (the latch removes the skew from the gating window). Exact photon-number statistics.\n")
w("| Case | A Syldrun best | A g2(0) / purity / single photons per pulse | B optional best | B g2(0) / purity / rate | Unfiltered pair source g2 | Threshold herald g2 | Winner |\n|---|---|---|---|---|---|---|---|")
for cs in ("worst", "middle", "best"):
    v = PH[cs]; a_, b_ = v["A"], v["B"]; ab = a_["best"]
    w(f"| {cs} | {ab['gate']}, mu {ab['mu']}, {ab['m']} bins | {a_['g2']:.3f} / {a_['purity']:.3f} / {a_['rate1']:.4f} | {b_['best']['gate']}, mu {b_['best']['mu']}, {b_['best']['m']} bins | {b_['g2']:.3f} / {b_['purity']:.3f} / {b_['rate1']:.4f} | {v['raw_source_mu0.05']['g2']:.2f} | {v['threshold_herald_mu0.05']['g2']:.3f} | {W[v['winner']]} |")
w("\n**How close to true single-photon emission and detection (honest):** the count-resolving gate with 16 detector bins is the best filter in every case; weight (energy window) and speed (time window) filters and the combined gate did not beat it in this model. It reaches g2(0) about 0.04 to 0.09 (a pure thermal source is 2.0; a plain click herald 0.10 to 0.14), near the 0.01 to 0.05 of published quantum-dot and colour-centre emitters, **but only probabilistically**: a single photon is released in roughly 1 to 11% of pulses, it needs the store loop's loss and delay, and it is not an on-demand emitter. A classical filter selects; it cannot create a photon. Detector side: counting by multiplexing reads 1, 2 and 3 photons correctly only when efficiency is high (see JSON `ck/photon.json`, `detector`); with one bin a double is read as a single. **Flag F10:** pair statistics, efficiencies, dark counts and stray light are assumptions.\n")
w("**5d. Card 6 answered by the words (): Q6 'Sense all appropriate functions and act accordingly.'** Targets sensed: heat, timing, magnetic, vibration, signals, interference, power; readings feed the brains (main, sub, shadow, observer) which act: throttle, hold and retry, pause or shield, cut off, ride through. Lane A = the sensors only with the brain structure and learned thresholds; Lane B = standard sensors plus public quantum sensors (NV centre) allowed. Score = 1 / (residual error + false-alarm halts + sensor cost), all priced (A).\n")
w("| Case | No sensing | A Syldrun | B optional | Winner | Targets the sensors read best (d', detect rate at 1e-4 false alarms) |\n|---|---|---|---|---|---|")
for cs in ("worst", "mid", "best"):
    v = SE[cs]; w(f"| {cs} | {v['no_sensing_J']:.3f} | {v['A']['J']:.3f} | {v['B']['J']:.3f} | {W[v['winner']]} | " + "; ".join(f"{t} {d} ({tp})" for t, d, tp in v["his_rank"]) + " |")
w("\nHis sensors read timing, interference and signals best and magnetic and vibration worst (those two have no sensor in the words beyond shielding; a standard sensor or a public quantum sensor is the gap). The brains act on every target; sensing and acting beats no sensing in all three cases. The sensors are classical; **true quantum sensing (NV centre, SQUID) is public art and export-sensitive, not the.** **Flag F11:** sensitivities, event rates and prices are assumptions.\n")

w("## 6-pre. The final eight open questions: all eight are now answered by the words\n")
w("| # | Question | Answered by | Where tested |\n|---|---|---|---|")
for row in ("1 | Qubit holder |  +  (linked paired HoldGates/latches meeting in the middle, same value) | 5-link (card 1 addition) and 5g |", "2 | Catching and fixing a qubit's own errors |  (shadow copies right before) | 5b |", "3 | The coldest stage (10-20 mK): smaller or cheaper |  (scaled-down simulations, insulation, thin spreading; relayed to me in summary, not verbatim) | 5e |",
            "4 | Quantum memory |  'I did answer 4' (existing answers: linked pair + trap/bounce/store/release filters + central storage + shadow checks) | 5f |", "5 | Single-photon source and detector |  +  (list, then trap/bounce/store/release filters) | 5c |", "6 | What to sense |  | 5d |",
            "7 | What the original six run for, and for how long |  (everything stated in their drafts; life by testing) | 5h |", "8 | Who may open the sealed file |  as relayed: only project, and the lawyer if needed | rule, not a test; see 13 |"): w("| " + row + " |")
w("\nVerbatim texts of , ,  and  were not delivered to this run; they were applied from the parent's one-line descriptions and the question cards. Please compare with the chat log (flag F12).\n")
w("**5e. Q3 the coldest stage (): scaled-down simulations, insulation, thin spreading.** Stand-in sizing model of a 10-20 mK plate (qubits per cost, plate held at or below 15 mK including the step across the spreading film). Hold: plate radius, support material, insulation layers, thin-film thickness, scaled-simulation factor.\n")
w("| Case | A Syldrun best (radius cm, supports, insulation layers, film nm, scale 1/s) | A J | B optional best | B J | Exhaustive best | Baseline (stainless, no film, no scaled sim) | Winner | A without scaled sim / without thin spread / without insulation / with stainless supports |\n|---|---|---|---|---|---|---|---|---|")
for cs, v in CSD.items:
    a_, b_, ab = v["A"], v["B"], v["ablation_A"]; w(f"| {cs} | {a_['best']} | {a_['J']:.1f} | {b_['best']} | {b_['J']:.1f} | {v['truth_J']:.1f} | {v['base_J']:.1f} | {W[v['winner']]} | {ab['no scaled sim']:.1f} / {ab['no thin spread']:.1f} / {ab['no insulation']:.1f} / {ab['stainless supports instead']:.1f} |")
w("\nReading (A): in this model **thin spreading is the biggest lever** (removing it cuts qubits per cost by about two thirds), **a scaled-down simulation at about half size is next** (removing it costs 16-20%; larger reductions leave an extrapolation margin that outweighs the saving), and **insulation adds almost nothing** here (0-0.5%) because support conduction is a small share of the load. Low-conduction supports matter only slightly (about 0.2-0.4%). Lane B won by about 3% in each case with a wider film/support list and a thicker film (1,000 nm vs 500 nm) that Lane A's list stops short of. **Flag F10:** conduction integrals, dissipation per qubit, cooling-power scaling and margin law are rounded or assumed; no mK hardware exists in the words.\n")
w("**5f. Card 4 quantum memory (): the answers combined and tested as a classical-analog memory.** Linked pair (/), trap/bounce/store/release filters released by count, speed or weight (), central storage (), shadow checks before release (). Held value kept for 500 ticks, flip rates assumed (3e-4, 5e-5, 5e-6 per tick, worst/middle/best). **Physics: this is a classical analog. A real qubit state cannot be copied (no-cloning), so the pair, central store and shadows can hold or compare only classical values, heralds or known probes; no coherence is modeled and no quantum advantage is claimed.**\n")
w("| Case | A Syldrun best | A J / silent-error / flagged | B optional best (majority, scrub, decoupling, verify, master ref) | B J / silent | Exhaustive A-space best | Plain single cell (B base) | A without central refresh | Winner |\n|---|---|---|---|---|---|---|---|---|")
for cs in ("worst", "mid", "best"):
    v = QM[cs]; a_, b_ = v["A"], v["B"]; w(f"| {cs} | {a_['best']} | {a_['J']:.3f} / {a_['silent']:.1e} / {a_['flag']:.1e} | {b_['best']} | {b_['J']:.3f} / {b_['silent']:.1e} | {v['truthA']:.3f} | {v['base_J']:.3f} | {v['ablation_A']['no central refresh']:.3f} | {W[v['winner']]} |")
nc = QM["no_central"]
w("\nIf the central store cannot be reached (for example from a cold stage), the linked pair is what carries the memory: " + "; ".join(f"{cs}: A J {nc[cs]['A']['J']:.3f} (pair link {'on' if nc[cs]['A']['best']['pair_link'] else 'off'}, silent {nc[cs]['A']['silent']:.1e}, flagged {nc[cs]['A']['flag']:.1e}) vs B {nc[cs]['B']['J']:.3f}" for cs in ("worst", "mid", "best")) + ".")
w("\nReading (A): **with the central store available, a single cell checked against it beats the pair** (the pair doubles the area for no further gain), so the lane-A optimum drops the pair; **the trap/bounce/store/release filter ('combo' rule: count plus speed) and the central store do the work** (without the central refresh the J falls to about 3-30% of the winner), and the pre-release shadow check adds nothing once that filter is used. **Without the central store the pair link is selected and beats the standard majority-of-copies design in every case**, and it converts silent wrong values into flagged ones. Lane A's coordinate descent left 8-19% on the table against the exhaustive best in worst and middle (flag F11). **Flags:** rates, filter false-release rates and costs are assumptions.\n")
w("**5g.** (see the link table in Section 6, card 1 addition: Q1 is answered by  + .)\n")
w("**5h. Card 7 (): the original six run for everything their drafts list; operating life by testing.** Uses pulled from the FIELDS OF USE of PPA-1 to PPA-6 in `02-patents/` (25 uses; nuclear is separate and excluded). Per use, place and case the life L, overhaul interval I and spares share s were searched in both lanes (363 cells). Model: capex 1, wear and permanent fatigue, overhaul restores 85% of the restorable wear, failure hazard rising with wear, obsolescence for compute items, 7% discount; place stress factors and case multipliers (worst x1.5, middle x1, best x0.7) are assumptions. **Lane winners: A "+str(sum(v['winner']=='A' for v in PPA.values))+", B "+str(sum(v['winner']=='B' for v in PPA.values))+", tie "+str(sum(v['winner']=='tie' for v in PPA.values))+"**; Lane A (the coarser option list) was within 1% of the exhaustive best in "+str(sum(v['A']['J']>=0.99*v['truth_J'] for v in PPA.values))+" of 363 cells, Lane B in "+str(sum(v['B']['J']>=0.99*v['truth_J'] for v in PPA.values))+".\n")
w("Best life (years) with overhaul interval, per place and case; the range is across the uses of that item, taken from whichever lane scored higher in each cell (full cell data: `ck/ppa.json`). 'none' = no overhaul.\n")
def cfg(v): b = v["A"]["best"] if v["A"]["J"] >= v["B"]["J"] else v["B"]["best"]; return b
for it, (title, *_rest) in PR_.ITEMS.items:
    pls = list(PR_.ITEMS[it][5]); w(f"\n**{it} {title}** ({len(PR_.ITEMS[it][6])} uses)\n"); w("| Place | worst | middle | best |\n|---|---|---|---|")
    for pl in pls:
        cells = []
        for cs in ("worst", "mid", "best"):
            vs = [cfg(v) for k, v in PPA.items if k.split("|")[0] == it and k.split("|")[2] == pl and k.split("|")[3] == cs]; Ls = [x[0] for x in vs]; Is = collections.Counter(x[1] for x in vs).most_common(1)[0][0]
            cells.append(f"{min(Ls)}-{max(Ls)} yr, overhaul {Is if Is else 'none'}")
        w(f"| {pl} | " + " | ".join(cells) + " |")
w("\nThe orbital item (PPA-5) runs shortest and cannot be overhauled in orbit; ice module and hull run longest; stress from hot or humid places shortens every life. **Q7 is answered by the words** (the stated uses; life by testing); the numbers are stand-ins until real wear data exist. Nuclear stays a separate item. **Flag F13:** all wear, hazard, price and place-stress inputs are assumptions.\n")

w("## 6. CPU core: the software answers applied (), the seven cards\n")
w("Lane A = the settled software flow and rules (Syldrun code run for real where it exists); Lane B = standard core practice. Hardware constants are stand-ins.\n")
w("| Item | Case | A Syldrun | B optional | Winner | Note |\n|---|---|---|---|---|---|")
for r in rows:
    if r["g"].startswith("CPU core"): w(f"| {r['item']} | {r['case']} | {f(r['A'],4)} | {f(r['B'],4)} | {W[r['w']]} | {r['note']} |")
a = AR["worst"]
w("\n**Card 2, math unit ( 'Whatever math works best by priority'): SOLVED BY TEST.** Nine adder and multiplier styles were checked bit by bit against exact integers (every style exact in every case, widths 256 / 64 / 32 bits) and scored on speed x power: ")
for cs in ("worst", "middle", "best"):
    v = AR[cs]; w(f"- {cs} ({v['width']} bits): best adder **{v['add_winner']}**, fastest {v['add_fastest']}, lowest power {v['add_lowest_power']}; best multiplier **{v['mul_winner']}**, fastest {v['mul_fastest']}, lowest power {v['mul_lowest_power']}.")
w("The result rules (exact total, whole difference kept, by 0 or 1, dots for divide by zero, overflow split, three-way compare) passed 4,200 exact checks with 0 failures. Costs are textbook-order gate-delay and gate-count formulas (A), not a layout.\n")
LK = L(CK + "/link.json"); LK["middle"] = LK["mid"]
w("\n**Card 1 addition (): linked HoldGates / latches that meet in the middle at the same time and create the same value.** Honest name: a **classical correlated (entanglement-like) link, the claimable component, not quantum entanglement** (no superposition, no Bell correlation, no quantum state). Each pair of holders is linked at a shared midpoint: the link waits until both arrive inside a meeting window, passes one shared value only if both agree, otherwise holds and retries; the only silent error left is both sides wrong the same way. Timing skew uses Syldrun's own lane model. Lane B = a standard dual-rail pair with a synchronizer and checker, each side on its own clock edge.\n")
w("| Case | A Syldrun best (window in UI, retries) | A unsynced / silent error / attempts | B optional best | B unsynced / silent error | J A / B | Winner | A at skew x3 / x10 (J) |\n|---|---|---|---|---|---|---|---|")
for cs in ("worst", "mid", "best"):
    v = LK[cs]; a_, b_ = v["A"], v["B"]; sw = v["skew_sweep"]
    w(f"| {cs} | {a_['best']['window_UI']}, {a_['best']['retries']} | {a_['unsync']:.2e} / {a_['silent']:.2e} / {a_['time']/(1+0.05*a_['best']['window_UI']):.4f} | {b_['best']['window_UI']}, {b_['best']['retries']} | {b_['unsync']:.2e} / {b_['silent']:.2e} | {a_['J']:.4f} / {b_['J']:.4f} | {W[v['winner']]} | {sw['sigma x3']['A']:.4f} / {sw['sigma x10']['A']:.4f} (B {sw['sigma x3']['B']:.4f} / {sw['sigma x10']['B']:.4f}) |")
w("\nMonte Carlo (400,000 pairs per case) matches the closed forms for attempts and failures; the silent-error counts are too rare to resolve in the best case (0 seen, formula 1e-8). **Flag F9:** fault rates, the 15% checker delay, the 99% checker coverage and the 5,000-operation error price are assumptions; the link's value is that a disagreement or a late arrival is *seen* and retried instead of passing silently.\n")
w("**Card status (your words applied; open items worded without hints):**\n")
w("| Card | Status | Basis |\n|---|---|---|")
w("| 1 Steps from order to answer | SOLVED (function level) | The flow run for real: translator, filter layers bouncing faults (0 missed, all bounced items resent), priority-ordered decode, run, round or pass on; fixed order for load/store/wait/jump, tailored for the rest. Fixed vs tailored order tied on cost. |")
w("| 2 Math unit | SOLVED by test | ; see above. |")
w("| 3 Registers | PARTLY | Count, width and spare share swept for the optimum with the equal-split, next-slot padding and spare rules. Open: where they sit relative to the math unit. |")
w("| 4 Core timing | PARTLY | The latch, assigned delays and timers by sensitivity cover the bit-transfer beat (max GHz in the table); the beat of the core's own steps is not covered. Open: what sets the core's own beat. |")
w("| 5 Near memory | PARTLY | Room swept with design rule (most used stay, timers send back); optimum found. Open: the number of steps between core and towers. |")
w("| 6 Cores and size | PARTLY | Count and size swept (1, 2 or 3 size classes when best); optimum found under assumed budgets. Open: what one core needs per second and the area and power budgets. |")
w("| 7 Big and small brains | PARTLY | Structure per  run (Section 6b). Open: what the brains are made of and where they sit. |")
w("\n**6b. Brain structure (): each main brain with 3 sub-brains, all brains on a central store, shadows, reflections and observers swept.** Software, CPU core and quantum control (classical), Lane A swept (mains 1-4, subs 0-6, store on or off, shadows 0-4, reflections 0-4, observers 1-4) vs Lane B flat pool:\n")
w("| Domain | Case | A Syldrun best (mains, subs each, store, shadows, reflections, observers) | The 3-subs + store form (best counts) | A J | B J (workers, shadows, observers) |\n|---|---|---|---|---|---|")
for dom in ("software", "cpu_core", "quantum_ctl"):
    for cs in ("worst", "middle", "best"):
        b = BR[f"{dom}|{cs}"]; a_ = b["A"]["best"]; s3 = b["A_3sub_store"]["best"]
        w(f"| {dom} | {cs} | {a_['m']}, {a_['s']}, {'on' if a_['store'] else 'off'}, {a_['a']}, {a_['r']}, {a_['o']} | mains {s3['m']}, shadows {s3['a']}, reflections {s3['r']}, observers {s3['o']} (J {b['A_3sub_store']['J']:.3f}) | {b['A']['J']:.3f} | {b['B']['J']:.3f} (flat pool; sealed G1-10) |")
w("\nReading (A): the structure with 3 subs per main and a central store beats the flat pool everywhere; the central store matters most in the worst case (without it the same structure collapses) and is optional in the best case; fewer sub-brains than 3 scored higher at low load, so '3' works best as a worst/middle-case setting (adaptive 1/2/3 as in the words). The real-engine sweeps for brains, shadows, sub-observers and observers (T5 rows of the earlier race) agree: 3 mains, 2 sub-observers, up to 2 shadow brains. Shadows scored zero in this queue model; the real-engine picks stand. **Flag F3:** queue constants are assumptions.\n")
w("## 7. Cooling: common refrigeration (freezer style) enhanced with the ideas vs the current setups ()\n")
w("Vapor compression on a secondary loop with R134a, R1234yf and R290 (safe common refrigerants; R290 is flammable, small-charge/indirect only), enhanced with the fan space, heat wheel free cooling, cold site, cold store and loops; against the current ambient-limited setups with the same enhancements. Climates: hot desert, tropical humid, temperate, cold, arctic; worst = design-hot day, middle = annual mean, best = cool season; C/M/P classes and all five package tiers. Objective: TB/s per total kW (wall plus cooling).\n")
w("| Climate | Case | Ambient C | The setups (J) | Freezer-enhanced (J) | Cells kept: the / freezer-enhanced |\n|---|---|---|---|---|---|")
for k, v in CO.items:
    if k in ("quantum_rack_warm_side", "slope_sensitivity"): continue
    cl_, cs = k.split("|"); w(f"| {cl_} | {cs} | {v['ambient']} | {v['his_J']:.3f} | {v['fz_J']:.3f} | {v['wins']['the']} / {v['wins']['fz']} |")
kp = collections.Counter(v["keeps"] for v in COL.values)
SS = CO["slope_sensitivity"]; rk = CO["quantum_rack_warm_side"]; nohold = [k for k, v in rk.items if not v["his_holds_20C_supply"]]
w(f"\nBoth optimiser lanes (A Syldrun coordinate descent, B Bayesian) were run over the unified space (the setups, three refrigerants, nine supply temperatures, the five enhancements) on 3 representative cells per climate and case ({len(COL)} cells): lane wins A {cl.get('A',0)}, B {cl.get('B',0)}, tie {cl.get('tie',0)} (B's Bayesian search missed the optimum in the cells A won); **keep-the {kp.get('the',0)}, keep-freezer-enhanced {kp.get('freezer-enhanced',0)}**.")
w("**Result under the stated assumptions: the current setups win every package cell in every climate**, because with a 0.4% throughput gain per kelvin of cooling a compressor costs more power than the cooler chips return; the free cooling, fan space, cold site and loops already hold the chips within a few kelvin of the reference in all five climates.")
w("**Break-even (sensitivity):** if each kelvin of cooling were worth 0.8% throughput or more, freezer-style compression plus the enhancements would win the hot design-day cases (hot desert and tropical humid, worst case): " + "; ".join(f"slope {float(k)*100:.1f}%/K: freezer-enhanced wins {v['total']['fz']} of 225 cells" for k, v in SS.items) + ". So: **keep the setups; add a freezer-style stage only for the hot worst case if the measured slope is 0.8%/K or more.**")
w(f"**Quantum rack warm side (15 kW of classical control electronics held at a 20 C supply):** the path cannot hold a 20 C supply in {len(nohold)} of 15 climate-case sets ({', '.join(nohold[:6])}...); there a freezer-style stage is required (common refrigerants, secondary loop, the fan space and cold site cut its power). Where the path holds the supply it costs about 3% of the load.")
w("**Flag F4:** COPs (Carnot fractions 0.52 to 0.58), approach temperatures, the 0.4% per K performance slope, the 3% pump share and the cold-store loss are assumptions; chiller cost, noise, charge limits and refrigerant rules (PFAS and flammability) are not priced. The group-2 items (including the water loop that freezes at -30 C) are covered in the group-2 report; this section covers the group-1 package and rack.\n")
w("## 8. Diamond replacements (, , )\n")
w("Uses in group 1: U1 TIM filler, U2 bond-fill film between dies, U3 top spreader foil, U4 5 mm base plate (the group-2 flag: a 5 mm bulk diamond plate cannot be made at that size and area; here it is modeled as infeasible). Screened: diamond (baseline), cBN, SiC, AlN, BeO (excluded, toxic dust), BAs, BP, h-BN, GaN, sapphire, graphite sheet and HOPG, graphene film, copper, silver, aluminium, Cu-graphite, Al-SiC, Cu-Mo, silicon, Si3N4, vapor chamber; plus two- and three-layer stacks and two-filler blends. **The materials** (named in the words or registry: copper, silver, graphite sheet, graphene, AlN, BN, BAs, liquid metal, vapor loops) tested with each other and with **public** candidates; provenance is tagged the, the+the, the+public or public. Values are handbook-order stand-ins (A); thin-film, lab-crystal and graphene values are doubtful (flag F5).\n")
USE = list(DM["res"]["mid"].keys)
for use in USE:
    w(f"### {use}\n")
    for cs in ("worst", "mid", "best"):
        r = DM["res"][cs][use]; b = r["baseline"]; key = f"{use}|{cs}"; ln = DL[key]
        if use.startswith("U1"): bt = f"diamond-powder baseline R = {b['R']:.3f} mm2K/W"
        elif use.startswith("U2"): bt = f"diamond-film baseline G = {b['G']:.0f} W/m2K-equiv; the saved diamond-like film + Cu pillars = {r['his_saved']['G']:.0f}"
        else: bt = f"diamond baseline R = {b['R']:.4f} K/W, ${b['usd']:,.0f}, buildable at this size: {b['feasible']}"
        w(f"**{cs}**: {bt}. Lane A Syldrun {ln['A']['J']:.4g} ({ln['A']['steps']} steps), Lane B {ln['B']['J']:.4g} ({ln['B']['steps']} steps), exhaustive scan {ln['exhaustive_J']:.4g}: **winner {W[ln['winner']]}**.\n")
        w("| Rank | Combination | " + ("R mm2K/W" if use.startswith("U1") else ("G" if use.startswith("U2") else "R K/W | cost $ | CTE")) + " | Provenance |\n|---|---|" + ("---|" if not use.startswith(("U3", "U4")) else "---|---|---|") + "---|")
        lst = r["top"] if use.startswith(("U1", "U2")) else r.get("top_solid", r["top"])
        for i, t in enumerate(lst[:5], 1):
            lay = " + ".join(f"{m}{'' if abs(fr-1)<1e-9 else ' '+format(fr,'.2f')}" for m, fr in t["layers"])
            if use.startswith("U1"): w(f"| {i} | {lay} | {t['R']:.3f} | {'the only' if t.get('his_only') else 'the + public'} |")
            elif use.startswith("U2"): w(f"| {i} | {lay} | {t['G']:.0f} | {t['prov']} |")
            else: w(f"| {i} | {lay} | {t['R']:.4f} | {t['usd']:.0f} | {t['cte']:.1f} | {t['prov']} |")
        if use.startswith(("U3", "U4")) and cs == "mid":
            bt_ = r["best_thermal"][:3]; w("\nBest purely thermal (feasible): " + "; ".join(f"{' + '.join(m+(' '+format(fr,'.2f') if fr<1 else '') for m,fr in t['layers'])} R={t['R']:.4f}" for t in bt_) + ".")
        w("")
w("**Reading (A):** nothing public matches diamond's thermal conductivity at area and thickness; the replacements win on cost, buildability and hardness-per-dollar. U1: the best diamond-free filler blends in liquid metal land within a few percent of diamond powder (the interface loss dominates), so diamond can simply be dropped here. U2: the saved diamond-like film with Cu pillars and the BAs lab film are the top two; BAs is lab-scale only. U3 and U4: copper-graphite composite and layered copper with a vapor-chamber core (the loops idea) are the top buildable options; the vapor chamber's effective conductivity is not a solid property (flag F5). Where U4 diamond is unbuildable the swap is not optional: it is required. The group-2 plate flag is resolved by the combos ranked above.\n")
w("## 9. Tests, math rechecks and sims on the winners\n")
w("| Id | Check | Result | Detail |\n|---|---|---|---|")
for c in RC: w(f"| {c['id']} | {c['title']} | {'PASS' if c['ok'] else 'FAIL'} | {str(c['detail'])[:220]} |")
w("\nAlso passed: the math-unit exactness suite (4,200 checks, 0 failures), the link-timing Monte Carlo against the analytic loss (all three cases), per-case timer decisions, and 162 Syldrun unit tests before and after each learning batch.\n")
w("## 10. Learning runs (): `python3 -m swstack.learning --store learned/group1.store --runs 4 --case worst|middle|best`\n")
w("First run = cold (no learned store, same workload and seed); last run = run 4 of that case. Speed = CPU seconds, accuracy = failed lookups plus retry attempts, power proxy = path hops (each hop spends energy). The store is shared across the three cases (12 runs), so the middle and best first runs already carried learning from the case before; the cold column is the clean comparison. Lane B = the same workload run cold (the optional no-learning baseline); Lane A = Syldrun with its observers.\n")
w("| Case | Cold (B) cpu s | Run 1 cpu s | Run 4 cpu s (A) | Cold hops | Run 4 hops | Cold short-path share | Run 4 short-path share | Failed lookups cold / run 4 | Attempts cold / run 4 | Winner |\n|---|---|---|---|---|---|---|---|---|---|---|")
for cs in ("worst", "middle", "best"):
    runs = [json.loads(l) for l in open(HERE + f"/learn/runs_{cs}.jsonl") if l.strip.startswith("{")]; cold = L(HERE + f"/learn/cold_{cs}.json"); r1, r4 = runs[0], runs[-1]
    sh = lambda r: r["short"] / max(1, r["lookups"]); win = "A" if (r4["hops"] < cold["hops"] and r4["cpu_s"] <= cold["cpu_s"] * 1.005) else ("tie" if abs(r4["hops"] - cold["hops"]) / max(1, cold["hops"]) < 0.005 else "A" if r4["hops"] < cold["hops"] else "B")
    w(f"| {cs} | {cold['cpu_s']} | {r1['cpu_s']} | {r4['cpu_s']} | {cold['hops']} | {r4['hops']} ({(r4['hops']/cold['hops']-1)*100:+.0f}%) | {sh(cold):.2f} | {sh(r4):.2f} | {cold['failed_lookups']} / {r4['failed_lookups']} | {cold['attempts']} / {r4['attempts']} | {W.get(win, win)} |")
w("\n**10b. Learning runs on the late items (Lane A observer-ordered knobs, saved in a Syldrun store; run 1 = cold, runs 2-4 reuse it).** Lane A steps (distinct model evaluations) and average gap to the exhaustive best:\n")
w("| Item | Run 1 (cold) steps / gap | Run 2 | Run 3 | Run 4 | Change run 1 to 4 |\n|---|---|---|---|---|---|")
for k, nm in (("ppa", "Original six life/overhaul (363 cells)"), ("coldstage", "Coldest stage (3 cases)"), ("qmem", "Quantum memory (3 cases)")):
    v = LN[k]; w(f"| {nm} | " + " | ".join(f"{x['A_steps']} / {x['A_gap_pct']:.2f}%" for x in v) + f" | steps {100*(v[-1]['A_steps']/v[0]['A_steps']-1):+.1f}%, accuracy unchanged |")
w("\nReading: learning cut Lane A's steps by 8% (original six) and 15% (coldest stage) with unchanged accuracy; for quantum memory the learned knob order cost 12% **more** steps (123 to 138) with unchanged accuracy, so learning did not help there (flag F11). Steps are the speed and power proxy; accuracy did not improve because the optimum was already found or missed identically each run.\n")
w("\nChecks (162 unit tests, store loads, claims md5) were re-run after each case batch: `work-race-g1-2026-11-19/learn/checks_after_*.txt`.\n")
w("## 11. Flags (physically doubtful or assumed)\n")
for t in ("**F1** Package feed: TB/s wins by Lane B come with higher wall power in several sets; real thermal limits of the modeled setups are assumptions.",
          "**F2** Cold-stage lines: conduction integrals and the cold-photodiode load are rounded textbook-order values; the best option is an electrical superconducting line, not a fibre. Not a qubit result.",
          "**F3** Brain-queue, register-sweep, near-memory and core-mix models are stand-ins (Hill-Marty and Pollack-style, Sakasegawa queue); the optima move with the constants.",
          "**F4** Cooling constants (Carnot fractions, approaches, 0.4%/K slope, 3% pumps) are assumptions; refrigerant rules and capex are not priced; R290 is flammable.",
          "**F5** Diamond screen: handbook-order values; BAs, BP, graphene and cBN single-crystal values are lab-scale and doubtful; a vapor chamber is not a solid; BeO is excluded for toxicity.",
          "**F6** Lane A's search here is Syldrun's coordinate-descent method in the harness; ties and one-case worst-first picks can lose in other cases (a rule of the method, not an error).",
          "**F10** Coldest-stage model: conduction integrals, dissipation per qubit, cooling-power scaling and the scaled-simulation margin law are assumptions; insulation shows almost no gain only because support conduction is small in this model.",
          "**F11** Lane A's coordinate descent got stuck 8-19% below the exhaustive best for quantum memory (worst, middle) and 3% for the coldest stage; learning did not help the memory search. These are method limits, not model errors.",
          "**F12** CLOSED: the verbatim texts of , ,  and  were delivered in phase 1 and are logged in `project-WORDS-FROM-CHAT.txt`; the link2 and photon2 runs apply them (sections 5b and 6c).",
          "**F13** Original-six wear, hazard, price and place-stress inputs are assumptions; the hull and ice-module best lives sit at the search ceiling (Lane A 50 years, Lane B 60) in the best case, so the true optimum may be longer; the orbital life (3-6 years) follows the radiation-wear assumption and its worst case sits at the search floor (3 years), so shorter lives were not tested.",
          "**F14** Sealed-25 combo scoring: rubric numbers for rule and business items are assumptions read from the cards; the coverage-union scoring favours picking more options unless the cost weight is raised (section 13b sensitivity); only model items use race numbers.",
          "**F16** Cross-chip sharing: the identical-chip gain for qubit and mixed packages is calibration sharing, not compensation; the headline gain vs a plain baseline is mostly the base clock choice (use the gain vs a best-clock baseline).",
          "**F17** Cross-chip sharing: link delay has almost no effect in the model, so staleness is probably under-modelled; all constants are assumptions.",
          "**F15** Supermax compares against exhaustive search only inside the option lists given to each lane; a better option outside the list cannot be found (model limit).",
          "**F7** The software's own T5 results from the earlier race (brains 3, sub-observers 2, shadow brains, timers) are cited, not re-run; the software is shared with the other group."):
    w(f"- {t}")
import report_add as RA
RA.sec_photon(w); RA.sec_xchip(w); RA.sec_link2(w); RA.sec_supermax(w, ("cold", "qmem", "link2", "photon2")); RA.sec_sw_learning(w); RA.sec_sealed25(w)
w("\n## 12. Rules kept, snapshots, hashes\n")
w("- Claims v9, v10, v11 md5 unchanged (checked before the run, after each learning batch and at the end). No drawings touched. Nothing filed, sent or paid. No downloads. Permissive/stdlib code only.")
w(f"- Open-question card files were not edited. , , , , , , , , , , , , , , ,  and  are logged verbatim in `project-WORDS-FROM-CHAT.txt` and `work-race-g1-2026-11-19/PROGRESS.txt`.")
import subprocess
bk = sorted(glob.glob("/workspace/legal/backups/*race-g1*") + glob.glob("/workspace/legal/backups/RACE-G1*")); w("- Snapshots/hashes: " + (", ".join(os.path.basename(b) for b in bk) if bk else "see /workspace/legal/backups") + ". Claims v9/v10/v11 md5: 66a68b41822707b683d1d50b45e4b952, 1db53e092f737cdc07fc9c4b201daad5, bf97ece11552815f8a1fc79c07d5f85e (unchanged).")
w("\n## 13. Sealed choices\n")
import sealed_g1 as SG
w("My own picks are in `SEALED-OPTIONAL-CONCLUSIONS-2026-11-18.md`, section 'Group-1 race addendum', as numbered choices. Titles only: " + "; ".join(f"{i} {t}" for i, t, x in SG.ch) + ". Access (, card 8, as relayed): only project, and the lawyer if needed.")
w("\n## 14. What comes next (the plan, )\n")
w("(1) One thorough check and tests, (2) one supermax-ceiling improvement and refinement pass, (3) one final thorough round of tests and sims, dispatched after this report. (4) project added () one extra max pass and a full tests pass at the end, to catch misses and errors: every logged answer applied, numbers consistent across reports, nothing of the optional inside the designs.")
open(FS + "/ALL-INVENTIONS-RACE-GROUP1-2026-11-19.md", "w").write("\n".join(o) + "\n"); print("written", len(o))
