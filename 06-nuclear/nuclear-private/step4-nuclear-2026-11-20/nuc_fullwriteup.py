#!/usr/bin/env python3
import os, subprocess, datetime
NP = os.path.dirname(os.path.abspath(__file__)); os.chdir(NP)
PDF = "/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20/s4_pdf.py"
now = datetime.datetime.now.strftime("%Y-%m-%d %H:%M (America/Los_Angeles)")
def demote(t, n=2):
    out = []; fence = False
    for l in t.split("\n"):
        if l.startswith("```"): fence = not fence
        out.append(("#" * n + l) if (not fence and l.startswith("#")) else l)
    return "\n".join(out)
L = [f"# NUCLEAR SIDE: FULL PRIVATE WRITE-UP (step 4b), {now}\n",
 "**PRIVATE. Export-sensitive. Kept apart from every other file by design rule ('nuclear separate ofc').** Site-level, balance-of-plant, control-layer and non-safety-side items only, conceptual. No reactor core, fuel, enrichment, weapons or reprocessing is modelled. Items that touch government-flagged areas are listed as 'flagged for lawyer, not modeled' with no grade; nothing is decided about them here. Everything is a stand-in model (worst / middle / best), not proof. Nothing was filed, sent or paid.\n",
 ": all the recent additions ( onward) apply to all AI plus the nuclear side. The nuclear twin of each is below.  wording ('') versus 'flagged for lawyer, not modeled' is an open decision for the owner.\n",
 "## Contents\n"]
ORDER = ["POCKETS-VACUUM-BAS-NUCLEAR-PRIVATE", "SCORECARD-NUCLEAR", "NUCLEAR-STEP4-RESULTS-PRIVATE", "NUCLEAR-SIZE-SCALE-PRIVATE", "NUCLEAR-CROSS-ALL-VS-ALL-PRIVATE", "NUCLEAR-LEARNING-LAYER-PRIVATE", "SELFGRADE-NUCLEAR-POOL", "SWARM-ON-NUCLEAR-CONTROL-PRIVATE", "PRESTAGE-AND-DEPTH-NUCLEAR-CONTROL", "ENDLESS-ENTRY-FILTERS-ADAPT-GOALCHASE-NUCLEAR-CONTROL", "KILLSWITCH-EXPEL-MULTICORE-NUCLEAR-CONTROL", "ENCASING-FORCE-MOVE-NUCLEAR-CONTROL", "COUNTER-ATTRACTING-MARK-NUCLEAR-CONTROL", "COMPUTE-POWER-KNOB-NUCLEAR-CONTROL", "LANGUAGES-ALARM-SIGNALLING-NUCLEAR-CONTROL", "TIER-CATALOG-NUCLEAR-PRIVATE"]
for i, n in enumerate(ORDER, 1): L.append(f"{i}. {n}")
for i, n in enumerate(ORDER, 1):
    f = f"{n}-2026-11-20.md"
    if os.path.exists(f): L += [f"\n---\n\n## {i}. {n}\n", demote(open(f, errors="replace").read, 2)]
    else: L.append(f"\n(missing {f})")
open("NUCLEAR-FULL-PRIVATE-WRITEUP-2026-11-20.md", "w").write("\n".join(L) + "\n")
subprocess.run(["python3", PDF, "NUCLEAR-FULL-PRIVATE-WRITEUP-2026-11-20.md", "NUCLEAR-FULL-PRIVATE-WRITEUP-2026-11-20.pdf"], check=True); print("ok")
