import json, os, datetime
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); d = json.load(open(W + "/ck/openadds_main.json")); T = json.load(open(W + "/ck/openadds_tests.json")); CS = ["worst", "mid", "best"]
now = datetime.datetime.now.strftime("%Y-%m-%d %H:%M (America/Los_Angeles)")
SRC = {"A1": "A1 (8/10)", "A2": "A2 (8/10)", "A4": "A4 (6/10)", "A5": "A5 (7/10)", "B1": "B1 (6/10)", "B2": "B2 (5/10, crowded)", "B3": "B3 (7/10)", "B5": "B5 (5/10)", "C1": "C1 (8/10)", "D1": "D1 (7/10)", "D2": "D2 (6/10)", "E1": "E1 (7/10)", "E2": "E2 (7/10)", "E3": "E3 (6/10)", "E4": "E4 (7/10)", "E5": "E5 (6/10)", "E6": "E6 (5/10)", "F2": "F2 (6/10)", "F3": "F3 (7/10)"}
CAUT = {"A1": "collusion probes / scan statistics are published (prior art); only the link to graduated containment is a candidate", "A2": "awareness measurement and prompt rewriting are published", "A4": "escape benchmarks are open source; adaptive deception systems exist, counsel to check", "A5": "confidential computing / AI DRM patented (e.g. Microsoft US 12,596,771 B2); the RAND bandwidth-limit idea is public", "B1": "decoder algorithms heavily published; Riverlane / Google / IBM active", "B2": "crowded (Intel, QuTech, IBM, Google); photonic links to the cold stage exist in research", "B3": "generic TMR/ECC crowded; one cited paper already proposes adaptive redundancy", "B5": "IBM dominant electronically", "C1": "large academic prior art (Oxford / Muenster / Exeter, COMET)", "D1": "pykrete itself is 1940s public domain", "D2": "UHTC compositions active", "E1": "Astroscale, ClearSpace, Northrop, Chinese filings; eddy-current detumbling is published research", "E2": "fibre-optic structural health monitoring patented generally", "E3": "NASA, Lockheed, Eta Space active", "E4": "water walls are old prior art", "E5": "ICON, AI SpaceFactory, universities", "E6": "decades of tether prior art", "F2": "Caltech, Aetherflux, Space Solar, Northrop", "F3": "many system patents; integration space open"}
def verdict(k):
    g = [d[k]["res"][c]["gain"] for c in CS]
    if g[1] >= 0.05 and g[0] >= -0.005: return "WORTH IT (gain in the middle case, no loss in the worst)"
    if g[0] >= 0.05 and g[1] >= -0.005: return "WORTH IT FOR THE WORST CASE (robustness; little change in the middle)"
    if g[1] >= 0.02: return "SMALL GAIN"
    return "NOT WORTH IT in this model (: '')"
fmt = lambda x: f"{x:.3g}" if isinstance(x, (int, float)) else str(x)
L = [f"# OPEN-PROBLEM ADDITIONS FOLDED INTO STEP 4b (, , , ), {now}\n",
 "The words:  \".\"  \"Just add them all\"  \"\"  \"Yes\". Source list: `/workspace/legal/09-new-ideas/ADDITIONS-RESEARCH-2026-11-20.md` (25 sections, scores and prior-art notes there).\n",
 "**Framing (read first).** Each item is a PUBLIC open problem; it is NOT on record as an invention. What is tested is the specific coupling mechanism tied to the existing inventions (named per item). 'Before' = the best public approach in the model; 'after' = the coupling after the improvement loop (coordinate ascent until a round gains under 1%, then an exhaustive check). All numbers are stand-in models with stated assumptions (in `openadds/s4b_openadds.py`), worst / middle / best; not proof, not prior-art clearance. Nothing becomes the because it is on this list: the owner still has to conceive and log the specific solution, and counsel must search before filing. These items ran in their own sim and loop; they were not inserted into the already-running `s4b_combine.py` rounds (doing so would restart the combine). Nothing nuclear is here.\n",
 f"Tests: {sum(1 for r in T if r[1])}/{len(T)} pass (`openadds/test_openadds.py`).\n",
 "## 1. Summary: before / after (good figure, higher = better) and verdict\n",
 "| ID (research score) | Open problem + the coupling | Good: before -> after (worst / mid / best) | Key metric before -> after (mid) | Verdict |", "|---|---|---|---|---|"]
for k, v in d.items:
    if k.startswith("_"): continue
    r = v["res"]; key = v["key"]
    gg = " / ".join(f"{r[c]['before']['good']:.2f} -> {r[c]['after']['good']:.2f}" for c in CS)
    L.append(f"| {SRC.get(k, k)} | {v['name']} | {gg} | {key}: {fmt(r['mid']['before'][key])} -> {fmt(r['mid']['after'][key])} | {verdict(k)} |")
L += ["", "Good-figure definitions are per item (section 2). Gains are only comparable inside one item.", "", "## 2. Per item: settings chosen, metrics, caution\n"]
for k, v in d.items:
    if k.startswith("_"): continue
    L.append(f"### {k}. {v['name']}\n"); L.append(f"Good figure: {v['metric']}. Prior-art caution: {CAUT.get(k, '')}.\n")
    L.append("| Case | Before (best public) settings | Before metrics | After (the coupling) settings | After metrics | Loop rounds |"); L.append("|---|---|---|---|---|---|")
    for c in CS:
        x = v["res"][c]; m = lambda z: ", ".join(f"{a} {fmt(b)}" for a, b in z.items)
        L.append(f"| {c} | {m(x['before_cfg'])} | {m(x['before'])} | {m(x['after_cfg'])} | {m(x['after'])} | {x['rounds']} |")
    L.append("")
L += ["## 3. Flagged, NOT built, kept OUT of the fileable-additions set (prior-art cautions only)\n", "| ID | Area | Why |", "|---|---|---|"]
for k, (a, b) in d["_flagged"].items: L.append(f"| {k} | {a} | {b} |")
L += ["", "## 4. Honest reading\n",
 "- The biggest modelled gains are where the public 'before' is weak in this model: collusion tied to containment (A1, but NOT in the worst case: 2 colluders with weak signals stay below the over-3 rule and the joint test), self-hardening sandbox (A4: only in the worst case; deeper static stacks were allowed on the public side and already do well in the middle and best cases), embedded shield sensing (E2), optical memory scaling (C1) and the weight-egress throttle (A5, which only helps if detection is fast: with 30-day detection most weights still leave).",
 "- Small or nothing: tumbling capture (E1: the public eddy-current plus net already does most of it; the compliant-magnet grip never won; the only gain comes from an ASSUMED stronger magnet), ice creep in warm high-stress sites (D1 worst), radiation wall (E4: a few points; the secondary residual dominates), beamed power worst case (F2), radiation-adaptive redundancy in benign orbits (B3 best).",
 "- Each coupling's value rests on stated assumptions (factors such as 'the insulation cuts heat leak 20%', 'the magnet stack gives 2-3x eddy force per kg', 'TwinPath shortens the average path 45%'). Those are inputs, not results. Measuring them is the next step before any claim.",
 "- Before filing: counsel compares A1/A2/A4 against the Radware trap patent and the published collusion/awareness papers, A5 against confidential-computing / AI-DRM patents, C1 against photonic PCM groups; F1 goes through the export-control folder.",
 "", "## 5. Cards\n", "No card is needed to proceed. The open decisions (which items, if any, required to write the specific solution for) are listed in the final report."]
open(W + "/OPEN-PROBLEM-ADDITIONS-2026-11-20.md", "w").write("\n".join(L) + "\n"); print("ok")
