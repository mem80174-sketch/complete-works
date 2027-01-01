import json, os, datetime, re
import s4n_scale as S
H = os.path.dirname(os.path.abspath(__file__)); o = json.load(open(H + "/ck/nuclear_scale.json")); R = o["res"]; T = o["tests"]; CS = S.CS
now = datetime.datetime.now.strftime("%Y-%m-%d %H:%M (America/Los_Angeles)")
def eng(p): return {1e3: "1 kWe", 1e4: "10 kWe", 1e5: "100 kWe", 1e6: "1 MWe", 1e7: "10 MWe", 1e8: "100 MWe", 1e9: "1 GWe (stationary)"}[p]
L = [f"# NUCLEAR SIZE / MASS SCALE SWEEP (PRIVATE, CONCEPTUAL ONLY), {now}", "", "**PRIVATE. EXPORT-SENSITIVE. Stays only in /workspace/legal/nuclear-private/. Lawyer first; do not share.**", "",
 "project : \"\". : \"\".", "",
 "**Level and limits.** Conceptual balance of plant only: heat in, conversion, heat rejection (radiator), structure. The heat source and its shielding are BLACK-BOX mass lumps (mass grows as thermal power^0.65 plus a floor). **Not modelled and flagged for the lawyer / licensed people:** reactor core design, fuel form and enrichment, criticality, anything weapons-relevant, specific shield design, safety and control systems, launch-safety approval, and thermal-propulsion engines (those need core design). Space nuclear systems are export-controlled and need government launch approval; counsel should confirm before any of this leaves the folder. Every coefficient is an assumption (A).", "",
 "**Calibration against public system-level anchors (not design data):** the model gives " + f"{R['mid|1000']['pub']['mass']:.0f} kg at 1 kWe (published small space systems about 400 kg) and {R['mid|10000']['pub']['mass']:.0f} kg at 10 kWe (published about 1,500 kg). So it is optimistic by roughly 40% and 27% at those sizes; treat small-scale masses as lower bounds. Large-scale numbers (100 kWe to 100 MWe) are extrapolations with no public anchor and rest on the assumed 0.65 power law; see the sensitivity below.", "",
 "Method: for each power scale and case, pick the conversion type (thermoelectric, Stirling-class, Brayton-class, Rankine-class) and radiator temperature that minimise total system mass; radiator area from the Stefan-Boltzmann balance (two-sided panels, fin efficiency, 3 K sink); structure as a fraction of the rest. **Public** = rigid radiator, standard interface loss, angled truss structure. **The stack** = non-rigid umbrella-type deployable radiator (lighter per area, compact when stowed), BAs spreaders (higher fin efficiency, smaller heat-source-to-converter temperature drop), nature-shape stacked and curved structure (curved won every structural part in the shape sweep). Worst / middle / best cases change heat-source mass coefficient, shield class (distance / dose), radiator areal density, fin efficiency, structure fraction and the size of the gains.", "",
 "## 1. Power-to-mass and power-to-volume at every scale (public build | the stack)", ""]
for case in CS:
    L += [f"**{case}**", "", "| Scale | Public mass (kg) | W/kg | W/L | Conversion | Limiter (largest mass share) | The mass (kg) | W/kg | Saved kg (% ) | Rocket / spacecraft use (the stack) |", "|---|---|---|---|---|---|---|---|---|---|"]
    for p in S.PE:
        v = R[f"{case}|{int(p)}"]; a, b = v["pub"], v["the"]; sh = a["parts"][a["limiter"]] / a["mass"] * 100 if not a["tech"].startswith("stationary") else 100
        L.append(f"| {eng(p)} | {a['mass']:,.0f} | {a['spec_w_kg']:.1f} | {a['w_per_l']:.1f} | {a['tech']} | {a['limiter']} ({sh:.0f}%) | {b['mass']:,.0f} | {b['spec_w_kg']:.1f} | {v['saved_kg']:,.0f} ({v['saved_pct']:.1f}%) | {S.verdict(b)} |")
    L.append("")
L += ["Usability test used: small probe <= 1,500 kg, medium spacecraft <= 5,000 kg, heavy-lift single launch <= 20,000 kg; specific power >= 5 W/kg marginal, >= 20 W/kg electric-propulsion grade (public rules of thumb, A).", "",
      "## 2. What limits shrinking", "",
      "- **Small end (1 to 10 kWe):** the heat source plus its shield dominate (the black-box floor and the 0.65 power law), so specific power falls as you shrink: mid 4 W/kg at 1 kWe vs 9 at 10 kWe vs 23 at 100 kWe. Shrinking the power-conversion and radiator side barely helps because they are a small share. Whether the source and shield can be made smaller is exactly the part that is flagged and not modelled.",
      "- **Low conversion efficiency at small scale:** thermoelectric-class conversion is light but wastes heat (radiator grows); Stirling-class wins at kWe scale; Brayton-class only pays above about 100 kWe.",
      "- **Radiator:** area scales almost linearly with rejected heat; hotter radiators are much lighter (T^4) but cost conversion efficiency; the non-rigid umbrella-type radiator and BAs fins cut radiator mass about 40% in the mid case, which matters most at 100 kWe and above.",
      "- **Large end (10 MWe+):** conversion hardware and radiators take over; the model's specific power keeps rising only because of the assumed power-law economy of scale, not a measured fact.",
      "- **Stationary 1 GWe** is about 1 to 4 W/kg and about 1 W/L: containment, shielding and buildings make it unusable for flight, which is the expected result.", "",
      "## 3. Is each scale light enough for spacecraft or rockets (the stack, mid case)", ""]
for p in S.PE: v = R[f"mid|{int(p)}"]["the"]; L.append(f"- {eng(p)}: {v['mass']:,.0f} kg, {v['spec_w_kg']:.1f} W/kg: {S.verdict(v)}.")
L += ["", "Reading: in the mid case the 1 kWe to 100 kWe range fits probes and medium spacecraft, and from about 100 kWe the specific power reaches electric-propulsion grade; megawatt-class systems are too heavy for one launch unless the best-case coefficients hold (best case: 1 MWe at about 12 t). **For rockets proper (thermal propulsion), nothing is claimed**: that needs core design, which is flagged and not modelled.", "",
      "## 4. Cross-application with the recent ideas", "",
      "| Idea | Applied here | Result |", "|---|---|---|",
      f"| Nature-shape stacking, curved vs angled, rigid vs non-rigid | structure fraction down 8 / 15 / 20% (worst/mid/best), non-rigid radiator | part of the saved mass in section 1; curved structure won every structural part in the shape sweep |",
      f"| Saved mass for payload | the 'Saved kg' column is mass that can go to payload, fuel or local reinforcement | mid: {R['mid|10000']['saved_kg']:.0f} kg at 10 kWe, {R['mid|100000']['saved_kg']:.0f} kg at 100 kWe, {R['mid|1000000']['saved_kg']:,.0f} kg at 1 MWe |",
      "| Umbrella / deployable shape | non-rigid radiator, 0.58x areal density (mid), compact stowed | largest single gain above 100 kWe |",
      "| BAs spreaders | fin efficiency +8 pts, interface temperature drop 80 K to 45 K (mid) | raises conversion efficiency slightly and shrinks the radiator |",
      "| Heat-to-power cycles (the N4 idea) | the conversion block is the cycle; no extra cascade modelled | the Brayton-class choice at 100 kWe+ is the public version of it |",
      "| Counter-agents, pulsing, optical memory, Syldrun | not applicable to this mass question | skipped |", "",
      "## 5. Sensitivity: the heat-source exponent (mid case, the stack)", "", "| Heat-source exponent | 100 kWe W/kg | 1 MWe W/kg | 10 MWe W/kg |", "|---|---|---|---|"]
import copy
for ex in (.55, .65, .80, .95):
    src = open(H + "/s4n_scale.py").read.replace("(Q / 1e3) ** .65", f"(Q / 1e3) ** {ex}"); ns = {"__name__": "x"}; exec(compile(src, "s", "exec"), ns); r = ns["run"]
    L.append(f"| {ex} | " + " | ".join(f"{r[f'mid|{p}']['the']['spec_w_kg']:.1f}" for p in (100000, 1000000, 10000000)) + " |")
L += ["", "With an exponent near 1 (no economy of scale) megawatt-class specific power falls about eight-fold (46 to 5.7 W/kg at 1 MWe), so the large-scale spacecraft verdicts are fragile; the small-scale verdicts are fragile the other way (published anchors say the real mass is higher).", "",
      "## 6. Both directions ()", "", "The items against nuclear targets and nuclear assets against the targets are in `NUCLEAR-CROSS-ALL-VS-ALL-PRIVATE-2026-11-20.md` (same folder). Secret-dependent pairs are noted by ID only in the private trade-secrets catalog.", "",
      "## 7. Tests", ""] + [f"- {'PASS' if b else 'FAIL'}: {a}" for a, b in T] + ["", "## 8. Government-flagged, named for the lawyer, NOT modelled", "", "- reactor core design and geometry; fuel form, enrichment and criticality", "- weapons-relevant isotopes, materials and effects", "- specific shielding design and dose analysis", "- safety, control and protection systems", "- launch-safety analysis and government launch approval; export classification of space nuclear systems", "- thermal-propulsion engine design (nuclear thermal / pulsed concepts)", ""]
open(H + "/NUCLEAR-SIZE-SCALE-PRIVATE-2026-11-20.md", "w").write("\n".join(L)); os.chmod(H + "/NUCLEAR-SIZE-SCALE-PRIVATE-2026-11-20.md", 0o600); print(len(L))
