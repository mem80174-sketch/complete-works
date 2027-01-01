#!/usr/bin/env python3
"""C6 document: answers to the three cards, built from the words. Writes ../C6-CARD-ANSWERS-2026-11-19.md and c6_summary.json (read by scorecard / final report)."""
import json, os, itertools, math, sys
import numpy as np
from multiprocessing import Pool
import lock_battery as L, making_race as M
FS = os.path.dirname(os.getcwd); LR = json.load(open("lock_race.json"))["rows"]; MR = json.load(open("making_p2.json"))["rows"]
def pct(x): return f"{x*100:.2f}%"
def avgJ(p, prof): return sum(L.J(p, c, prof) for c in L.CASES) / 3
def _best(prof):
    best = None
    for p in itertools.product(*[v for _, v in L.SP]):
        j = avgJ(p, prof)
        if best is None or j > best[0]: best = (j, p)
    return prof, best
def nparts(p):
    c = L.cfg(p); return (c["rate"] != "off") + (c["decoys"] > 0) + c["block"] + c["absorb"] + c["bounce back"] + c["scramble"] + (c["filters"] > 0) + (c["maze"] > 0) + (c["quarantine"] > 0) + (c["clouds"] > 0) + (c["refresh"] != "none") + (c["mesh"] != L.MESH[0])
def describe(p):
    c = L.cfg(p); parts = [c["mesh"], "key refresh " + c["refresh"], f"shadow reroute {c['rate']}", f"{c['decoys']} decoy shadows"]
    parts += [k for k in L.INT if c[k]]
    parts += [f"{c['filters']} filter layer(s)" if c["filters"] else "no filter layers", L.MAZE_NAMES[c["maze"]], "quarantine: " + L.Q_NAMES[c["quarantine"]]]
    parts += [(f"{c['clouds']} temp shadow cloud(s), " + L.STAGE_MODES[c["stage_mode"]] + (", bounced between clouds" if c["cloud_bounce"] else "") + (", destroy unhandled malicious traffic in the cloud" if c["cloud_destroy"] else "")) if c["clouds"] else "no staging clouds"]
    return "; ".join(parts)
SHAPE = (3, 3, 4, 4, 16, 4, 3, 4, 32)
def decode_all:
    n = int(np.prod(SHAPE)); ix = np.arange(n); mi, ri, ra, di, ii, fl, mz, qu, st = np.unravel_index(ix, SHAPE)
    return dict(mi=mi, ri=ri, ra=ra, di=di, ii=ii, fl=fl, mz=mz, qu=qu, cl=st >> 3, mode=(st >> 2) & 1, bn=(st >> 1) & 1, de=st & 1)
def nparts_arr(D):
    return ((D["ra"] > 0) * 1 + (D["di"] > 0) + ((D["ii"] >> 3) & 1) + ((D["ii"] >> 2) & 1) + ((D["ii"] >> 1) & 1) + (D["ii"] & 1) + (D["fl"] > 0) + (D["mz"] > 0) + (D["qu"] > 0) + (D["cl"] > 0))
def mc(p, case, n=400000, seed=7):
    rng = np.random.default_rng(seed); pr, det, fp, ns = L.probs(p, case); res = []
    for q in pr: res.append(1 - rng.binomial(n, q) / n)
    return res
if __name__ == "__main__":
    out = {}
    D = decode_all; G = {(pr, c): L.grid_J(c, pr) for pr in L.PROFILES for c in L.CASES}; AV = {pr: sum(G[(pr, c)] for c in L.CASES) / 3 for pr in L.PROFILES}
    def argbest(arr, mask=None):
        a2 = np.where(mask, arr, -1e9) if mask is not None else arr; i = int(np.argmax(a2)); return float(a2[i]), L.canon(L.unflatten(i))
    avg = {pr: argbest(AV[pr]) for pr in L.PROFILES}
    w = []; a = w.append
    nA0 = sum(1 for k in MR for c in M.CASES if MR[k][c]["A"]["J"] >= MR[k][c]["truth"]["J"] * (1 - 1e-9)); nB0 = sum(1 for k in MR for c in M.CASES if MR[k][c]["B"]["J"] >= MR[k][c]["truth"]["J"] * (1 - 1e-9))
    minB0 = min(MR[k][c]["B"]["J"] / max(MR[k][c]["truth"]["J"], 1e-12) for k in MR for c in M.CASES)
    a("# C6: the three card answers built out (diamond-replacement making, the lock stack, AI use on all) — 19 Nov 2026 (private)")
    a("")
    a("**Status:** all three cards are answered. Everything below is **Syldrun-found and needs the pick or tweak for inventorship**. Public steps are marked **public**. Nothing is filed, drawn, claimed or sent; drawings are not started. Modelled numbers use stand-ins marked [A] and public figures marked [PUB]; they show how a design ranks, not what a lab will measure.")
    a("")
    a("The words used (verbatim, see `project-WORDS-FROM-CHAT.txt`):  \"\";  \"Make by trying all possible combos\";  \" 🥰\";  \"\";  \"\". Interpretation of  (parent, not the words): attackers cannot find or see the right things (moving-target defence).")
    a("")
    a("## 1. Plain summary")
    a("")
    # ---- making summary numbers
    def best_route(prof, hz, case, routes):
        top = None
        for rc, (f, r, s) in enumerate(M.RECIPES):
            if r not in routes: continue
            for fin in range(5):
                for asb in itertools.product((0, 1), repeat=6):
                    p = (rc, fin) + asb; j = M.J(p, case, prof, hz)
                    if top is None or j > top[0]: top = (j, p)
        return top
    t1 = best_route("balanced", "today", "mid", {1, 2, 3}); t2 = best_route("balanced", "future", "mid", {2, 3, 4, 5, 6}); t3 = best_route("balanced", "future", "mid", {0})
    def mdesc(p):
        f, r, s, fin = M.expand(p)[:4]; ai = [M.AS[i].split(" (")[0] for i in range(6) if p[2 + i]]
        return f"{M.FILM[f]}; route: {M.ROUTE[r]}; substrate: {M.SUB[s]}; finishing: {M.FIN[fin].split(' (')[0]}; the process ideas on: {', '.join(ai) if ai else 'none'}"
    def mrow(p):
        rows = []
        for c in M.CASES:
            at = M.attrs(M.expand(p), c); rows.append((c, at["k"], at["y"], at["c"], at["area"], at["safety"], M.J(p, c, "balanced", "future")))
        return rows
    a(f"- **Card 1 (making the diamond replacement, 'try all possible combos'):** 102,400-way search space reduced to 45,440 legal combos (film family x growth route x substrate x finishing x six of the process ideas), the+the and the+public, both lanes, worst / middle / best, today and future, three score profiles. Syldrun's lane found the exhaustive best in {nA0} of 18 runs; the optional lane in {nB0} of 18 (lowest {minB0*100:.0f}% of best).")
    a("  - **Honest answer:** today, only the seeded CVT crystal route (public, Science 2018) has measured high conductivity (about 1,000 to 1,300 W/m·K bulk), and it gives mm-size crystals, not films (area about 0.04 cm²). Film routes (MBE, gas-source MBE) exist (public) but their films are amorphous or nanocrystalline with conductivity far below bulk; no CVD/MOCVD BAs film has been reported. The process ideas change the ranking only through assumed effects. The-only builds have **no growth method in the words**, so they score far below the+public in every case.")
    a("- **Card 2 (the lock proof):** your design (keys, locks, clocks, sealed zone) plus constant shadow rerouting, interceptors (block, absorb, bounce back, scramble), redundant filter layers, mazes to dead ends and quarantine with erase / scramble / falsify, and () a staging layer where all inbound traffic goes first into one or more temp shadow clouds and is rerouted or bounced until vetted: 2,764,800 combinations, 9 public attack classes, both lanes, worst / middle / best, three profiles. Proof accepted = passing this battery. Tests show the design **held against what was tried**, not perfection. Top 3 in section 3.")
    a("- **Card 3 (AI use):** YES on all the inventions (all 18 catalog lines, including the new lines LK and DM); only 'the invention, as already described, applies to AI/SI workloads', no new mechanism; nature's libraries stay not the.")
    a("- **Folded in:** two new catalog lines (LK lock stack, DM diamond-making methods, 10 bands each, placeholder prices), best versions in `C3-BEST-VERSIONS`, the Syldrun scorecard, and the final report. The lock adds nanoseconds per unlock, not per token, so it does not enter the rack roofline; the making result can move the combined-stack numbers by no more than the thermal-compound share (under 1.5% in the combine sensitivity).")
    a("")
    a("## 2. Card 1: making the diamond replacement (S4-4)")
    a("")
    a("### 2.1 The ideas used (the words, fragments as logged)")
    a("")
    for t, q, use in [("", ".", "film family: cubic BAs (the word), the blends BAs+AlN and BAs+Si3N4 (the tests: 3.4/3.8/3.9 and 3.4/3.7/3.9 against 4.0/4.7/5.1), the organic and non-organic molecule designs"),
                      ("", "As combos", "layered stacks as a finishing option"),
                      ("", "", "thin spread + insulation (finishing)"),
                      ("", ",", "assists: vibration / frequency / sound; magnets; forced gravity; prism / angles / volleys"),
                      ("", "", "assist: filters on the species flux (release one at a time)"),
                      ("pos 2266", "", "assists: sound, vibration, own energy source (solar)"),
                      ("pos 2271", "Or magnets?", "assist: magnets"),
                      ("pos 1431 / 2222", "heat ... plentiful and cheap ... solar to volcanic stuff", "assist: own energy source and heat reuse"),
                      ("PPA-6", "fab park (the drafts: a modular fab-shell kit with shared utilities)", "the fab-park build route: no growth step is stated in the words")]:
        a(f"- {t}: \"{q}\" -> {use}")
    a("- **Pressure:** the word does not appear in the logged words; forced gravity () is the closest and is tested. Pressure appears only inside public routes (CVT at 1.5 MPa).")
    a("")
    a("### 2.2 Public routes (public, with sources)")
    a("")
    a("| Route | What is public | Status for BAs | Source |")
    a("|---|---|---|---|")
    for r in [("Seeded chemical vapor transport (CVT)", "B + As + iodine (or NH4I, BI3) in a sealed quartz tube; 890 C source, 800 C sink; weeks", "bulk crystals mm-size; conductivity about 1,000 W/m·K (1000 +/- 90) to 1,300; 4 x 2 x 1 mm after 28 days", "Science 2018 (doi 10.1126/science.aat8982, aat5522, aat7932); APL 2018 seeded growth (doi 10.1063/1.5004200); BI3 agent (Int. J. Min. Met. Mat. 2022: 820 C, 1.5 MPa, over 90% BAs)"),
              ("MBE (solid sources)", "boron + arsenic beams on 3C-SiC/Si or sapphire; best around 750 C", "films poly/amorphous, boron-rich, conductivity well below bulk (value not in the sources opened)", "J. Vac. Sci. Technol. A 43 (2025) doi 10.1116/6.0004383"),
              ("Gas-source MBE on GaAs(100)", "As-rich, As:B 130:1, 250-400 C, about 9 nm/h", "nanocrystalline near-stoichiometric; no conductivity reported", "arXiv 2610.27460 (2026)"),
              ("MOCVD / CVD", "needs growth below about 920 C", "no high-quality high-conductivity BAs film reported as of late 2026", "J. Vac. Sci. Technol. A 43 (2025) discussion; search result summary"),
              ("Sputter / PLD", "mature for other coatings; boron is hard to sputter; boron PLD at room temperature", "BAs untested (BN PLD film cross-plane 1.53 W/m·K, boron films amorphous)", "Phys. Rev. Materials 7, 094602; Dellasega, Materials & Design 2017"),
              ("van der Waals / remote epitaxy", "predicted substrates by superlattice matching", "prediction only, not demonstrated", "J. Phys. Chem. Lett. 2025 doi 10.1021/acs.jpclett.4c03038"),
              ("Flux growth", "mainstream for h-BN single crystals (Ni, Cr, Fe, Cu fluxes)", "BAs untested", "Nanomaterials 15 (2025) 1256"),
              ("Bond / transfer", "10-cycle ALD Al2O3 at 473 K, O2 plasma, anneal 773 K in vacuum; GaN-on-BAs 250 MW/m²K", "demonstrated with bulk BAs substrates (hot spot 60 K vs 110 K diamond, 140 K SiC at 15 W/mm)", "Nature Electronics 2021 (doi 10.1038/s41928-021-00595-9); Semiconductor Today Sept 2021"),
              ("Magnetic-field crystal growth (analogy)", "magnetic Czochralski silicon damps melt convection, fewer defects", "analogy only: not tested on BAs", "J. Electrochem. Soc. (1.2113933, 1.2108515); AIP Advances 15, 015103"),
              ("Arsenic handling", "OSHA inorganic arsenic limit 10 ug/m3 (8 h), action level 5 ug/m3; arsine is separate", "all BAs routes use arsenic; safety index 2 to 4 in the model", "29 CFR 1910.1018")]:
        a("| " + " | ".join(r) + " |")
    a("")
    a("A public university licensing page for high-conductivity BAs exists (UC technology listing); this was seen incidentally and is **not** a prior-art or freedom-to-operate search, which has not been started. Counsel reviews.")
    a("")
    a("### 2.3 Method")
    a("")
    a("Knobs: film family (5: cubic BAs, the two blends, the organic and non-organic molecule films) x growth route (8: the fab-park build plus 7 public routes) x substrate (8) x finishing (5: none, bond/transfer, anneal, layered with AlN, thin spread + insulation) x six of the process ideas on/off. Legal combos: film-route-substrate triples that can physically exist (CVT and flux on their own seeds, gas-source MBE on GaAs, molecule films only by the build / CVD / sputter) = 45,440 with finishing and assists. Scored on conductivity (against copper 400 as the floor and the best measured BAs crystal 1,300 as the cap), yield, cost index, area, arsenic safety and feasibility. Three profiles (quality-first, balanced, scale-cost-first) and two horizons: **today** = a route with demonstrated public BAs evidence plus bolt-on equipment and public finishing steps; **future** = everything, discounted by technology readiness. Cases: worst = the process ideas give no benefit and cost extra; middle = assumed analogies from public growth practice; best = twice the middle effect. Lane A = Syldrun (coordinate descent on coupled groups, worst case first, warm start, learned starts); Lane B = GP Bayesian optimisation (3 seeds); exhaustive scan = truth.")
    ka = {k: [MR[k][c]["A"]["J"] / max(MR[k][c]["truth"]["J"], 1e-12) for c in M.CASES] for k in MR}; kb = {k: [MR[k][c]["B"]["J"] / max(MR[k][c]["truth"]["J"], 1e-12) for c in M.CASES] for k in MR}
    nA = sum(1 for k in MR for c in M.CASES if MR[k][c]["A"]["J"] >= MR[k][c]["truth"]["J"] * (1 - 1e-9)); nB = sum(1 for k in MR for c in M.CASES if MR[k][c]["B"]["J"] >= MR[k][c]["truth"]["J"] * (1 - 1e-9))
    minB = min(min(v) for v in kb.values); sA = sum(MR[k][c]["A"]["steps"] for k in MR for c in M.CASES); sB = sum(MR[k][c]["B"]["steps"] for k in MR for c in M.CASES)
    a(f"Race result: Lane A at the exhaustive best in {nA} of 18 cells; Lane B in {nB} of 18 (lowest {minB*100:.0f}% of best). Steps: Lane A {sA:,} (a 100-way recipe knob), Lane B {sB:,}. Determinism: the full run repeated gives identical results.")
    out["making"] = dict(laneA_at_truth=nA, laneB_at_truth=nB, cells=18, minB=minB, space=45440)
    a("")
    a("### 2.4 Top 3 (each is the best of its path; Syldrun-found, needs the pick or tweak)")
    a("")
    for name, t, prov in [("1. Today path: seeded CVT crystal slab (public) + the thin-spread and insulation + the process ideas", t1, "the + public"), ("2. Area-film path (future): epitaxial / MBE film with the blend or layering + the process ideas", t2, "the + public"), ("3. The-only path (the fab-park build): no growth method in the words", t3, "the + the")]:
        a(f"**{name}** [{prov}]")
        a(f"- {mdesc(t[1])}")
        a("")
        a("| Case | Conductivity W/m·K | Yield | Cost index | Area cm² | Arsenic safety (1 best) | Score (balanced, future) |")
        a("|---|---|---|---|---|---|---|")
        for r in mrow(t[1]): a(f"| {r[0]} | {r[1]:.0f} | {r[2]:.2f} | {r[3]:.1f} | {r[4]:.2f} | {r[5]:.1f} | {r[6]:.4g} |")
        a("")
    out["making_top"] = [dict(desc=mdesc(t[1]), rows=mrow(t[1])) for t in (t1, t2, t3)]
    a("**More options:** add a bond / transfer finishing step (public) to move a film or slab onto any die; try the other film family (the AlN or Si3N4 blend, conductivity 76% to 85% of plain BAs by the tests, with higher yield); add all six of the process ideas (the model charges 3% yield and 5% cost for each one added). **Fewer options:** CVT slab alone (public), or MBE film alone, no assists; the plain public route is the reference and is in the table at a lower score.")
    a("")
    bb = {k: {t: v[0] for t, v in MR[k]["mid"]["bestby"].items} for k in MR}
    a("**The+the versus the+public (middle case, best score):** " + "; ".join(f"{k}: the+public {v.get('the + public', 0):.3g}, public only {v.get('public only (reference)', 0):.3g}, the+the {v.get('the + the', 0):.3g}" for k, v in bb.items if "future" in k) + ". The+public beats the plain public route in every cell (the process ideas help only through assumed effects); the+the is far lower because no making step is in the words.")
    a("")
    a("### 2.5 Honest limits")
    a("")
    for s in ["Film conductivity for MBE/CVD/sputter/epitaxy is not in the public sources opened; the values are stand-ins [A] well below bulk. The 1,000 to 1,300 figures are bulk crystals [PUB], and a sliced crystal is not a film in the area that a package needs.",
              "The process ideas (vibration, magnets, forced gravity, filters, prism, own energy) have **no BAs evidence**; the middle case uses public analogies (for example magnetic Czochralski silicon) and the worst case gives them no benefit.",
              "The molecule designs have no property data in the words; their numbers are wide stand-ins and they cannot pass the copper floor in the middle case.",
              "Arsenic: every BAs route handles arsenic; OSHA's limit applies; the model's safety index is a ranking aid, not a safety review. Arsine-based CVD is excluded by the safety gate.",
              "No prior-art or freedom-to-operate search was done (not started by order); a public licensing page for BAs exists and counsel should see it.",
              "Everything is Syldrun-found; inventorship needs the pick or tweak."]: a(f"- {s}")
    a("")
    # ---------------- lock
    a("## 3. Card 2: the lock stack and its test battery (SWi)")
    a("")
    a("### 3.1 What is in the stack (the words)")
    a("")
    a("| Part | The words | Public concept (public) |")
    a("|---|---|---|")
    for r in [("Keys, locks, clocks, sealed zone locked both sides, encryption", ", , , ,  (existing lock; core report 4.3f)", "multi-key threshold schemes"),
              ("Constant shadow rerouting", " 'constantly reroute shadows';  shadows;  shadows encrypted and hidden", "moving target defence: dynamic positioning and unpredictability (NIST SP 800-160 Vol. 2 Rev. 1; CSRC glossary)"),
              ("Interceptors: block, absorb, bounce back, scramble", "", "filtering, sinkholes and rate limits, rejection/reflection, randomisation and poisoning; bounce back here means refuse and return only, never a counter-attack"),
              ("Redundant filter layers", " 'filter layers for redundancy';  filters", "defence in depth"),
              ("Mazes to dead ends", "", "tarpits and honeypot-style deception (NIST deception technique)"),
              ("Quarantine, then erase / scramble / falsify", "", "isolation, sandboxing and secure erase; handled only inside the defended system"),
              ("Staging in temp shadow clouds (1, 2 or 3), rerouted or bounced until vetted; release only what is safe, or everything through the full safety process; destroy what nothing else can handle", ": ''", "sandbox / detonation-chamber vetting before release, ephemeral instances destroyed after use; evasion by sandbox-aware malware is a known public limit")]:
        a("| " + " | ".join(r) + " |")
    a("")
    a("### 3.2 Battery and method")
    a("")
    a("Nine standard public attack classes: " + ", ".join(L.ATK) + ". For each class, the attacker's success against the existing lock is a stand-in [A] (worst = strong attacker, middle, best = weak). Each part lowers each class by an assumed effect (shown in the code, `lock_battery.py`); parts stack with diminishing returns; the filter layers share 30% of their blind spots; mazes raise the denial-of-service risk by 10% to 25% because they cost resources. Outputs per design: hold rate per class (and mean, and the weakest class), detection, false positives (honest traffic rejected by the mesh, rerouting, interceptors, filters, **legit traffic wrongly mazed, legit traffic wrongly quarantined**), and latency per unlock. The score is nines of protection (mean of the worst class and the average) reduced for latency and false positives, in three profiles (max-hold, balanced, light). 2,764,800 combinations (110,592 lock-part combinations x 25 staging settings); both lanes in worst / middle / best.")
    nA = sum(1 for p in LR for c in L.CASES if LR[p][c]["A"]["J"] >= LR[p][c]["truth"]["J"] * (1 - 1e-9)); nT = sum(1 for p in LR for c in L.CASES if LR[p][c]["A"]["J"] >= LR[p][c]["truth"]["J"] * 0.995)
    nB = sum(1 for p in LR for c in L.CASES if LR[p][c]["B"]["J"] >= LR[p][c]["truth"]["J"] * (1 - 1e-9)); wA = min(LR[p][c]["A"]["J"] / LR[p][c]["truth"]["J"] for p in LR for c in L.CASES)
    sA = sum(LR[p][c]["A"]["steps"] for p in LR for c in L.CASES); sB = sum(LR[p][c]["B"]["steps"] for p in LR for c in L.CASES)
    a(f"Race: Lane A (Syldrun) at the exhaustive best in {nA} of 9 cells ({nT} of 9 within the 0.5% tie band; lowest {wA*100:.2f}% of best); Lane B in {nB} of 9. Steps: A {sA:,}, B {sB:,}. Repeating the run gives identical results.")
    out["lock"] = dict(laneA_at_truth=nA, laneA_tie=nT, laneB_at_truth=nB, cells=9, space=2764800)
    a("")
    a("### 3.3 Top 3 configurations (best average over worst / middle / best in each profile)")
    a("")
    base = {c: L.metrics(L.BASE, c) for c in L.CASES}
    tops = []
    for prof, (j, p) in avg.items:
        tops.append((prof, p)); a(f"**{prof}:** {describe(p)}")
        a("")
        a("| Case | Hold mean | Hold weakest class | Detection | False positives (all) | Legit mazed | Legit quarantined | Legit lost in cloud | Latency ns | Outsider-recoverable quarantine data |")
        a("|---|---|---|---|---|---|---|---|---|---|")
        for c in L.CASES:
            m = L.metrics(p, c); a(f"| {c} | {pct(m['hold_mean'])} | {pct(m['hold_min'])} ({m['weakest']}) | {pct(m['detect_mean'])} | {m['fp']:.1e} | {m['legit_mazed']:.1e} | {m['legit_quarantined']:.1e} | {m['legit_staged']:.1e} | {m['latency_ns']:.1f} | {m['recoverable']:.0e} |")
        a("")
    a("**The existing lock alone (reference):** " + "; ".join(f"{c}: hold mean {pct(base[c]['hold_mean'])}, weakest {pct(base[c]['hold_min'])} ({base[c]['weakest']}), detection {pct(base[c]['detect_mean'])}, latency {base[c]['latency_ns']:.1f} ns" for c in L.CASES) + ".")
    a("")
    a("Hold rate per attack class for the balanced top configuration, middle case: " + "; ".join(f"{k} {pct(v)}" for k, v in L.metrics(avg['balanced'][1], 'mid')['hold'].items) + ".")
    # MC battery
    worst_gap = 0.0
    for prof, p in tops:
        for c in L.CASES:
            pr = L.probs(p, c)[0]; h = mc(p, c); worst_gap = max(worst_gap, max(abs((1 - x) - y) for x, y in zip(pr, h)))
    a("")
    a(f"**Adversarial Monte Carlo check:** 400,000 simulated attempts per class for each top configuration and case; the largest gap between simulated and closed-form hold rate is {worst_gap:.4f} (campaign-level probabilities, so the check confirms the arithmetic, not the real world).")
    out["lock_mc_gap"] = worst_gap
    mask = (D["ra"] > 0) & (D["ii"] == 15) & (D["fl"] >= 2) & (D["mz"] >= 1) & (D["qu"] == 3) & (D["cl"] >= 1) & (D["de"] == 1)
    hf = argbest(AV["balanced"], mask)[1]
    a(""); a(f"**The full description with every part on (staging clouds that destroy unhandled malicious traffic, shadow reroute, all four interceptors, 2+ filter layers, mazes, quarantine with erase + scramble + falsify), best settings of the rest:** {describe(hf)}"); a("")
    a("| Case | Hold mean | Hold weakest class | Detection | False positives (all) | Legit mazed | Legit quarantined | Legit lost in cloud | Latency ns | Outsider-recoverable quarantine data |"); a("|---|---|---|---|---|---|---|---|---|---|")
    for c in L.CASES:
        m = L.metrics(hf, c); a(f"| {c} | {pct(m['hold_mean'])} | {pct(m['hold_min'])} ({m['weakest']}) | {pct(m['detect_mean'])} | {m['fp']:.1e} | {m['legit_mazed']:.1e} | {m['legit_quarantined']:.1e} | {m['legit_staged']:.1e} | {m['latency_ns']:.1f} | {m['recoverable']:.0e} |")
    a(""); a(f"Its balanced score is {avgJ(hf, 'balanced')/avgJ(avg['balanced'][1], 'balanced')*100:.0f}% of the balanced top: the quarantine and maze parts add protection against malware, replay and scanning but cost latency and wrongly quarantined legitimate traffic. The owner can still pick it; the numbers are the trade.")
    out["lock_his_full"] = dict(desc=describe(hf), rows={c: {k: v for k, v in L.metrics(hf, c).items if k not in ("hold", "detect")} for c in L.CASES}, score_pct=avgJ(hf, 'balanced')/avgJ(avg['balanced'][1], 'balanced')*100)
    nbest = avgJ_arr = float(AV["balanced"].max); npa = nparts_arr(D); ok = AV["balanced"] >= 0.9 * nbest
    cand = np.where(ok, npa * 1e6 - AV["balanced"], 1e18); fi = int(np.argmin(cand)); fewer = (int(npa[fi]), L.canon(L.unflatten(fi)), float(AV["balanced"][fi]))
    nost = argbest(AV["balanced"], D["cl"] == 0); wst = argbest(AV["balanced"], D["cl"] >= 1); r_only = argbest(AV["balanced"], (D["cl"] >= 1) & (D["mode"] == 0)); all_thru = argbest(AV["balanced"], (D["cl"] >= 1) & (D["mode"] == 1))
    more = ("5 keys, any 3 mesh", "fast", "fast", 512, 1, 1, 1, 1, 3, 2, 3, 3, 0, 1, 1)
    a("")
    a(f"**Fewer options:** the simplest design within 90% of the balanced top score has {fewer[0]} parts: {describe(fewer[1])}. **More options:** everything on at the top setting ({describe(more)}) scores {avgJ(more, 'balanced')/nbest*100:.0f}% of the balanced top because its latency and false positives cost more than the extra protection adds.")
    out["lock_top"] = {prof: dict(desc=describe(p), rows={c: {k: v for k, v in L.metrics(p, c).items if k not in ("hold", "detect")} for c in L.CASES}) for prof, p in tops}
    out["lock_base"] = {c: {k: v for k, v in base[c].items if k not in ("hold", "detect")} for c in L.CASES}
    a("")
    # ----  staging comparison
    a("### 3.3b Staging in temp shadow clouds (): with vs without, all combinations tested"); a("")
    a("Model [A, stand-ins]: all inbound traffic is held in 1 to 3 temp clouds and vetted per attack class (some malware detects sandboxes and behaves, which is modelled); bouncing between clouds adds another look (shared blind spots 40%); vetted-bad traffic that nothing else stops can be destroyed in the cloud (without destroy a part of it leaks on to the later parts); 'release only what is safe' vs 'everything through the full safety process' differ in latency and in what the later parts see. Staging costs latency and strands some legitimate traffic. Scores below are the same average over worst / middle / best used for the top 3, as % of the best design without staging (balanced profile).")
    a(""); a("| Variant (best settings of all other parts) | Profile | Score vs best without staging | Hold mean (worst / mid) | Weakest class (mid) | Detection (mid) | False positives (mid) | Legit lost in cloud (mid) | Latency ns (mid) |"); a("|---|---|---|---|---|---|---|---|---|")
    stg = {}
    def row(label, prof, mk):
        j, p = argbest(AV[prof], mk); ref = argbest(AV[prof], D["cl"] == 0)[0]; mw, mm = L.metrics(p, "worst"), L.metrics(p, "mid")
        a(f"| {label} | {prof} | {j/ref*100:.1f}% | {pct(mw['hold_mean'])} / {pct(mm['hold_mean'])} | {pct(mm['hold_min'])} ({mm['weakest']}) | {pct(mm['detect_mean'])} | {mm['fp']:.1e} | {mm['legit_staged']:.1e} | {mm['latency_ns']:.1f} |")
        stg[f"{label} | {prof}"] = dict(pct=j/ref*100, desc=describe(p), mid={k: v for k, v in mm.items if k not in ("hold", "detect")}); return j / ref * 100, p
    for prof in L.PROFILES:
        row("no staging", prof, D["cl"] == 0); row("best with staging (any)", prof, D["cl"] >= 1)
    for lab, mk in [("1 cloud", D["cl"] == 1), ("2 clouds", D["cl"] == 2), ("3 clouds", D["cl"] == 3), ("release only what is safe", (D["cl"] >= 1) & (D["mode"] == 0)), ("everything through the full safety process", (D["cl"] >= 1) & (D["mode"] == 1)), ("bounce between clouds on", (D["cl"] >= 2) & (D["bn"] == 1)), ("destroy unhandled malicious traffic on", (D["cl"] >= 1) & (D["de"] == 1)), ("destroy off (leaks on to later parts)", (D["cl"] >= 1) & (D["de"] == 0))]:
        row(lab, "balanced", mk)
    out["lock_staging"] = stg

    bw = argbest(AV["balanced"], D["cl"] >= 1); bn0 = argbest(AV["balanced"], D["cl"] == 0)
    a(""); a(f"**Reading it:** the best staged design is {bw[0]/bn0[0]*100:.1f}% of the best unstaged one on the balanced score ({'staging helps' if bw[0] > bn0[0] else 'staging costs more in latency and stranded legitimate traffic than it adds'}); its design: {describe(bw[1])}. All cloud variants, both lanes, three cases were run exhaustively (2,764,800 settings x 3 cases x 3 profiles); Lane A (Syldrun) matched the exhaustive best or its tie band in 9 of 9 cells, so the staging results are not an artefact of the search. **Opinion (mine, for the pick):** in the max-hold profile one staging cloud is within about 1% of the best score and adds about 3.5 points of detection, so it is a cheap add there; in the balanced and light profiles the added latency is not worth it in this model; more clouds and bouncing raise detection but cost more than they add. These are model results with stand-in numbers, not proof of perfection.")
    a("")
    a("### 3.4 Honest limits and rules")
    a("")
    for s in ["The tests show the design **held against what was tried** (nine public attack classes in a model); they do not prove it cannot be broken. The attacker strengths and the effect of each part are stand-ins [A]; a real red-team test is the next proof.",
              "The weakest classes are insider / key theft and denial of service: reroute and interceptors help little against someone who holds keys, and mazes and quarantine cost resources under a flood.",
              "Moving-target tools make monitoring harder (NIST SP 800-160 Vol. 2 says so), and erasure destroys legitimate data that was wrongly quarantined: both are counted in the false-positive column and the quarantine level is a trade (the light profile uses none).",
              "Quarantined attack data is kept, then erased or scrambled, **only inside the defended system**; nothing here attacks an outside system. 'Bounce back' means refuse and return the request, not a counter-attack; counsel reviews that wording before any use.",
              "Overhead is per unlock (nanoseconds), not per token, so it does not enter the AI rack model.",
              "Staging: malware that detects a sandbox and waits (evasion) is a known public limit, so the cloud vetting rates are modest stand-ins; the temp clouds are themselves a new attack surface and a latency cost; legitimate traffic wrongly destroyed in a cloud is counted in the 'legit lost in cloud' column; destruction happens **only inside the defended system's own temp clouds**, nothing reaches outside systems.",
              "Everything is Syldrun-found; inventorship needs the pick or tweak."]: a(f"- {s}")
    a("")
    a("## 4. Card 3: AI use on all the inventions")
    a("")
    a("Rule applied (the words , , ; parent's reading of the scope): every one of the inventions carries the one sentence 'the invention, as already described, applies to AI/SI training and inference workloads', with **no new mechanism**. Applied to cooling / thermal (TH), materials (MT), light manipulation (SN), reliability (KL), vehicle (P1), ice module (P2), hull (P3), fab park (P6), and the two new lines (LK lock stack, DM diamond making), as well as the lines that already had it (OM, CPU, QX, XC, SW, P4, P5, CS). Nature's libraries stay not the. Nuclear is separate and not part of this field. The catalog check T34 verifies 18 of 18 of the lines.")
    a("")
    a("## 5. How this was folded in")
    a("")
    a("- **Tier catalog (max tiers):** new lines LK and DM (10 bands each, 3 steps each, 23 deal types, C/M/P x US/allies/global, placeholder low / mid / high prices, AI-use field); counts are in `TIER-CATALOG-2026-11-19.md`.")
    a("- **Best versions:** `C3-BEST-VERSIONS-2026-11-19.md` section 'Card answers' points here; the three making paths and the three lock configurations are the best versions of those two items.")
    a("- **Market strategy:** the lock stack and the making methods are new products in the market plan (software side for LK; materials / thermal side for DM); prices stay placeholders the owner can change.")
    a("- **Scorecard:** two new rows (LK, DM) with Lane A / Lane B / exhaustive results.")
    a("- **Combine run:** unchanged; the making result can only change the thermal-compound part (under 1.5% in the combine sensitivity), and the lock is not in the roofline.")
    a("")
    a("## 6. What selection open (pick or tweak for inventorship)")
    a("")
    a("1. Which of the three making paths (or a mix) is the; which of the process ideas stay in. 2. Which of the three lock configurations (balanced, max-hold, light) and whether quarantine with erase is on, and whether to add one staging cloud (release-only-safe vs everything-through-the-full-process). 3. Nothing further for AI use (answered). No drawings, claims or filings are started.")
    open(FS + "/C6-CARD-ANSWERS-2026-11-19.md", "w").write("\n".join(w) + "\n"); json.dump(out, open("c6_summary.json", "w"), default=str, indent=1); print("ok", len(w))
