#!/usr/bin/env python3
"""Builds BETTER-MATERIALS-PHYSICS-CHECK-2026-11-20.md from ck/physics_check_main.json. No recipes."""
import json, os
W = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(W, "ck", "physics_check_main.json")))
o, T = D["res"], D["tests"]; CS = ["worst", "mid", "best"]
V = {"a": "(a) physics OK + known make path", "b": "(b) physics OK on paper, no known make path", "c": "(c) physics says it will not beat BAs", "baseline": "baseline", "reference": "reference (not boron)", "split": "split: mid (a) via known materials / best (c) for boron"}
TC = {"T0": "free software sim on the box", "T1": "home / household-scale", "T2": "free-or-cheap shared access (library 3D printer, makerspace, community college)", "T3": "facility needed -> paper-only for now", "T4": "hazardous / regulated -> never at home, paper-only"}
L = []; A = L.append
A("# Better-materials physics check, assume-better-boron pass, and what-else-can-be-better (with testability)")
A("20 Nov 2026, America/Los_Angeles (PT). Step 4b add-on for , , . Mode 600. All literature values PUBLIC (refs R1-R13). No making or growth method appears in this file. Nuclear is not modeled here.\n")
A("## 0. Plain answer\n")
t = o["t1"]["target"]
A("- **Can a better-than-BAs boron material exist?** Yes, and it already does, but it is not new: isotope-enriched cubic boron nitride measured 1600-1660 W/m-K (PUBLIC, Science 2020) and isotope-enriched 11B-BAs measured ~1500 (PUBLIC, 2025), vs best natural BAs ~1300.")
A(f"- **The ~1500 mid target:** physically reachable. {t['mid_1500_by']}")
A(f"- **The ~2500 best target:** not reachable by any boron compound per current physics. {t['best_2500_why']} Only {t['best_2500_by_anything']} gets there.")
A("- **Correction to an earlier number:** the '>2000 W/m-K for isotope-enriched BAs' figure came from older theory that ignored four-phonon scattering. With it, theory and 2025 measurements agree on ~1500. The prior run's 2100 best band for enriched BAs is withdrawn and replaced with 1300 / 1450 / 1550.")
A(f"- **Physics vs making:** {t['physics_vs_making']}")
A(f"- **At chip temperature:** {t['at_chip_temperature']}\n")
A("## 1. Task 1: physics feasibility screen (PUBLIC values)\n")
A("| Candidate | Measured k (RT) | Theory k incl. 4-phonon | Model band worst/mid/best | x natural BAs (mid) | k at 85 C mid | Forms / stable? | Make path | Verdict |")
A("|---|---|---|---|---|---|---|---|---|")
for r in o["t1"]["rows"]:
    b = r["band"]
    A(f"| {r['name']} | {r['k_meas']} | {r['k_theory_4ph']} | {b['worst']} / {b['mid']} / {b['best']} | {r['vs_bas']['mid']} | {r['k_85C']['mid']} | {r['stable']} | {r['make']} | {V[r['verdict']]} |")
A("\n**Why (phonon physics, PUBLIC):** high lattice k needs light atoms, stiff bonds, low anharmonicity, few defects. BAs is special because heavy As vs light B opens a big acoustic-optical gap and bunches the acoustic branches, which blocks most three-phonon scattering; four-phonon scattering then sets its ceiling near 1300-1500. c-BN wins once its large boron-isotope disorder is removed (light N, very stiff B-N bond). Alloying, doping and nanostructuring always add scattering and lower k. Diamond (C-C, the stiffest light bond) is the practical ceiling for bulk 3D crystals.\n")
for r in o["t1"]["rows"]:
    if r["honest"]: A(f"- **{r['name']}:** {r['honest']}")
A("\n## 2. Task 2: assume-better-boron step-4 pass\n")
A(f"**{o['t2']['label']}** Mid assumes a crystal with k = 1500 at 25 C; best 2500 (physics says not reachable for boron); worst 800. Every crystal spreader also pays an extra bond resistance (worst/mid/best 2e-6 / 1e-6 / 2e-7 m2K/W). k is derated to operating temperature. Real enriched c-BN (PUBLIC, small crystals) and diamond are shown beside it.\n")
A("| Invention | Case | Tj copper | Tj BAs | Tj TARGET (unproven) | Tj real enriched c-BN | Tj diamond | TARGET gain vs BAs (C) | real c-BN gain vs BAs (C) |")
A("|---|---|---|---|---|---|---|---|---|")
for r in o["t2"]["rows"]:
    for c in CS:
        x = r["cases"][c]
        A(f"| {r['inv']} | {c} | {x['Tj_copper']} | {x['Tj_BAs']} | {x['Tj_TARGET']} | {x['Tj_enriched_cBN_real']} | {x['Tj_diamond']} | {x['upside_TARGET_vs_BAs_C']} | {x['upside_real_cBN_vs_BAs_C']} |")
A("\nWorst-case rows are large because the worst BAs band (poor crystal, 250) is worse than copper; that is a crystal-quality risk, not a gain from the target. Read mid and best for the prize.\n")
for q in o["t2"]["qualitative"]:
    A(f"- **{q['inv']}:** {q['note']}")
A("\n**Size of the prize (mid):** a few degrees C per die (about 2 C on an HBM/prism hot spot, about 5-7 C on CPU/GPU/board), and almost all of it is already available from PUBLIC enriched c-BN. The extra prize from a hypothetical 2500 crystal beyond that is ~0-2 C. Interfaces and the rest of the cooling path, not the spreader k, dominate once k is above ~1000.\n")
A("## 3. Task 3: what else can be made better, and is it testable with your stuff ()\n")
A("Testable = a realistic way exists to make or check a sample with the methods and household-scale or free shared access. It is not a promise it works. Nothing is bought, filed or sent without the OK; free options first.\n")
A("Classes: " + "; ".join(f"**{k}** {v}" for k, v in TC.items) + "\n")
A("| Item | Current public best | Modeled target worst/mid/best | Status | Make path | Test class | How to validate (no recipe) | Owner | Safety |")
A("|---|---|---|---|---|---|---|---|---|")
for r in o["t3"]["rows"]:
    g = r["target"]
    A(f"| {r['item']} | {r['now']} | {g['worst']} / {g['mid']} / {g['best']} | {r['status']} | {r['make']} | {r['test']} | {r['how']} | {r['owner']} | {r.get('safety','')} |")
home = [r["item"] for r in o["t3"]["rows"] if r["test"].startswith(("T0", "T1", "T2"))]
paper = [r["item"] for r in o["t3"]["rows"] if not r["test"].startswith(("T0", "T1", "T2"))]
A("\n### Better X that is actually testable with your stuff\n")
for i in home: A(f"- {i}")
A("\n### Modeled-only / needs facilities for now\n")
for i in paper: A(f"- {i}")
A("\n## 4. Rules and audits\n")
A("- Claims md5s checked before and after (v9 / v10 / v11 unchanged). rb_sealed.py not run. No passphrase printed. No claim text or secrets in web searches (searches were generic physics terms only).")
A("- Trade-secret items stay private; the private pointer note is in trade-secrets-private (no recipe). Nuclear note is conceptual and in nuclear-private only.")
A(f"- Self-tests: {sum(1 for _, ok in T if ok)}/{len(T)} pass.")
A("\n## References (PUBLIC)\n")
for ref in [
 "R1 Kang et al., Science 361, 575 (2018), BAs ~1300 W/m-K", "R2 Li et al., Science 361, 579 (2018), BAs ~1000, 4-phonon calc 1260", "R3 Tian et al., Science 361, 582 (2018)",
 "R4 Feng, Lindsay, Ruan, PRB 96, 161201 (2017), four-phonon BAs ~1400", "R5 Kim et al., Advanced Science (2025), 10B-BAs 1420, 11B-BAs 1500, natural 1320",
 "R6 Chen et al., Science 367, 555 (2020), enriched c-BN 1600-1660, natural ~850-880", "R7 Lindsay, Broido, Reinecke, PRL 111, 025901 (2013), 3-phonon-only predictions (overestimates)",
 "R8 Kang et al., Nano Lett. 17, 7507 (2017), BP 460", "R9 Zheng et al., Adv. Funct. Mater. (2018), BP 490 / 11BP 540; J. Appl. Phys. 137, 215102 (2025) 550-580",
 "R10 Yuan et al., Commun. Phys. (2019), isotope-enriched h-BN in-plane ~585", "R11 general phonon boundary-scattering literature (BAs mean free paths 0.5-2 um, R5)",
 "R12 diamond: natural ~2000-2200, 12C-enriched ~3300 (Wei et al., PRL 1993; Anthony et al., PRB 1990)", "R13 Phys. Rev. B 103, L041203 (2021), B-C-X ternaries predicted up to ~2100"]:
    A(f"- {ref}")
p = os.path.join(W, "BETTER-MATERIALS-PHYSICS-CHECK-2026-11-20.md"); open(p, "w").write("\n".join(L) + "\n"); print(p, len(L))
