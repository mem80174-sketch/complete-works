#!/usr/bin/env python3
"""PRIVATE report. Do not copy into any public write-up."""
import json, os, datetime
W = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(W + "/ck/pockets_vac_nuclear.json"))
o, T = d["res"], d["tests"]
now = datetime.datetime.now.strftime("%Y-%m-%d %H:%M (America/Los_Angeles)")
CS = ["worst", "mid", "best"]
L = []
A = L.append
A(f"# PRIVATE: pocket / vacuum-flash / outlet / packing / nozzle family on the nuclear run (–), {now}\n")
A("**PRIVATE. Stays only in /workspace/legal/nuclear-private/.** Conceptual only: heat, power, cooling, materials, shapes, structure. No core, fuel, enrichment, weapons, shield design, safety-system, or thermal-propulsion design.\n")
A("The words:  \"\" /  \"\" /  \"...\" /  direct holes as the default, plus tiny movable nozzles with full-sphere aim /  compressed air and lighter substances /  all nozzle shapes and sizes.\n")
A(f"Model `s4n_pockets_vac.py` ({sum(1 for x in T if x[1])}/{len(T)} tests pass). Same honest physics as the public run: choked flow into vacuum; the benefit is the low boiling point; closed loops recycle coolant (no overboard dump, no thrust credit). Direct holes are the default for cooling numbers. Stand-in, not proof.\n")

A("## Flagged for the lawyer — not modelled, no grade")
A("| ID | Topic | Status |")
A("|---|---|---|")
for x in o["flagged"]:
    A(f"| {x['id']} | {x['name']} | {x['status']} |")
A("")
A("N6 below is a generic heat-loaded wall, not a fusion first wall. F1 (fusion breeding blanket / first wall) stays in the flagged list and is not modelled.\n")

A("## Winner per conceptual family")
A("| Item | Case | Score winner | Direct-hole T °C | Full-sphere movable T °C | Vents T °C | Same-geometry direct vs vents (water/first fluid, rounded) |")
A("|---|---|---|---|---|---|---|")
for fid, cell in o["families"].items:
    if not cell["applies"]:
        A(f"| {cell['name']} | — | N/A: {cell['note'][:160]} | — | — | — | — |")
        continue
    for c in CS:
        w, d, m, v = cell["cases"][c]["winner"], cell["cases"][c]["best_direct"], cell["cases"][c]["best_movable"], cell["cases"][c]["best_vents"]
        cmp = cell["cases"][c]["compare"]
        sg = f"{cmp['direct hole']['T_part_C']:.1f} vs {cmp['vehicle vents']['T_part_C']:.1f} °C"
        A(f"| {cell['name']} | {c} | {w['outlet']}, {w['shape']}, {w['fluid']}, {w['T_part_C']:.1f} °C | {d['T_part_C']:.1f} | {m['T_part_C']:.1f} | {v['T_part_C']:.1f} | {sg} |")
A("")
A("Reading, conceptual only:")
A("- **N1, N2, N4 (plant loops).** Closed-loop vacuum flash, vacuum ice making, and flash tanks are public practice. Coolant is recycled, not dumped overboard. After the (wrong) thrust credit on a closed loop was removed, a **direct** showerhead or bell on ammonia or water is the score winner in almost every case, and the same-geometry compare still has the direct opening cooler than a long vented duct (several °C). At MW scale these are large evaporators, not 'tiny' nozzles. A gimbal is not the main plant story.")
A("- **N3.** Almost no heat; pockets and flash cooling barely matter.")
A("- **N5.** A vacuum or gas pocket does **not** cut radiation dose. No-help for the shielding job. Specific shield design is flagged and was not modelled.")
A("- **N6 (generic wall, not a first wall).** Film / flash / transpiration of a generic heat-loaded wall. A full-sphere movable nozzle can point at a moving hot region (same-geometry mid: 46.6 °C vs 50.5 °C direct). F1 is not this item.")
A("- **SZ (space nuclear-electric cooling only).** Waste-heat path of a conceptual electric power system. Thermal-propulsion engine design is flagged and was not modelled. Long missions need a closed loop plus a radiator; open-loop dump is only a short-pulse option (coolant is lost mass).")
A("- **BAs on nuclear-side cooling hardware.** Mid and best, an under-die / compact face slightly beats copper (about 2.0 vs 2.5 K mid; 1.0 vs 2.5 K best). Worst (k = 250 W/m·K) loses to copper (4.0 vs 2.5 K). This is a high-flux electronics / compact-spreader effect, not a MW plant-HX game-changer. Material compatibility and activation are left as an engineering and lawyer question; they were not modelled as a weapons topic.\n")

A("## BAs, compact face (100 W/cm² class)")
A("| Case | k_BAs | Flash sink °C | Under-die ΔT BAs / Cu (K) | BAs beats Cu under-die? |")
A("|---|---|---|---|---|")
for c in CS:
    r = o["ba"][c]
    beats = "no" if r["dT_under_BAs"] > r["dT_under_Cu"] else "yes"
    A(f"| {c} | {r['k']:.0f} | {r['T_evap_C']:.1f} | {r['dT_under_BAs']:.2f} / {r['dT_under_Cu']:.2f} | {beats} |")
A("")
A("Remote-plate figures were also computed; they blow up if the plate is undersized for the load, which is a geometry failure for any metal, not a BAs finding. The under-die column is the honest compact-cooler comparison.\n")
A("Nothing in this file was copied into a public write-up.\n")
path = W + "/POCKETS-VACUUM-BAS-NUCLEAR-PRIVATE-2026-11-20.md"
open(path, "w").write("\n".join(L) + "\n")
os.chmod(path, 0o600)
print("nuclear report", path)
