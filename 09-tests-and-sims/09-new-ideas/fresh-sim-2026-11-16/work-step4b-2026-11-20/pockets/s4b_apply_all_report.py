#!/usr/bin/env python3
import json, os, datetime
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = json.load(open(W + "/ck/apply_all_main.json"))
o, T = d["res"], d["tests"]
now = datetime.datetime.now.strftime("%Y-%m-%d %H:%M (America/Los_Angeles)")
CS = ["worst", "mid", "best"]
npass = sum(1 for x in T if x[1])

def r1(x, nd=1):
    return f"{x:.{nd}f}" if isinstance(x, float) else str(x)

L = []
A = L.append
A(f"# POCKET / VACUUM-FLASH / OUTLET / PACKING / NOZZLE FAMILY APPLIED TO ALL INVENTIONS (–), {now}\n")
A("The words (verbatim):")
A("-  \"\"")
A("-  \"\"")
A("-  \"\"")
A("-  \" ° 🤔\"")
A("-  \" 🤔\"")
A("-  \"\"\n")
A(f"**Framing.** First-order textbook physics (`pockets/s4b_vacphys.py`, `pockets/s4b_apply_all.py`), {npass}/{len(T)} tests pass, worst / mid / best. Not proof. Into vacuum the throat is CHOKED: more vacuum does not raise the flow past that point. The cooling benefit is the low boiling point. Open-loop coolant is lost overboard (mass tradeoff); long missions and ground plants use a closed loop. The private nuclear run is a separate file and is not in this report.\n")
A("**Default outlet ().** Direct holes are the default for vacuum-vented / flash cooling, so the cooler-part numbers are kept. A rounded lip on the hole raises Cd from 0.61 (sharp) to 0.95 and so improves those numbers (same geometric area carries more flow, or the same flow at a lower evaporator pressure). Vehicle vents stay an optional packaging alternative (no new hole, but the part runs hotter). Tiny movable nozzles that can aim over a full sphere (4π steradians, which is more than a single 360° circle) compete where aiming helps.\n")

A("## 1. Same-geometry outlet compare (the numbers we keep or improve)")
A("Water, rounded 5 mm hole, closed loop, 200 / 100 / 50 W, a 40% hot-spot. Only the outlet changes.\n")
A("| Case | Direct hole (default) T °C | Vents T °C | Tiny movable, full-sphere T °C | Tiny movable, single-axis 360° T °C | What is cooler |")
A("|---|---|---|---|---|---|")
for c in CS:
    d_ = o["compare_outlet"][c]
    rows = {k: d_[k]["T_part_C"] for k in d_}
    cool = min(rows, key=rows.get)
    A(f"| {c} | {rows['direct hole']:.1f} | {rows['vehicle vents']:.1f} | {rows['tiny movable nozzle (full-sphere)']:.1f} | {rows['tiny movable nozzle (single-axis 360)']:.1f} | {cool} |")
A("")
A("Reading: with the same fluid and the same hole size, a direct hole is always cooler than routing through the existing vents (about 6 / 3 / 1 °C in worst / mid / best). A tiny full-sphere nozzle is cooler still when there is a hot-spot, because it can point at it (about 3–5 °C better than the direct hole here). A single-axis 360° nozzle cannot hit every area (it misses the poles of the sphere) and lands in between. Vents do not improve the cooling numbers; they only save the mass of a new fitting. That is why the default for cooling is a direct hole, and why a movable full-sphere nozzle is the knob that can improve those numbers when a hot-spot or a pointing job is real. Stand-in; not proof.\n")

A("## 2. BAs in particular with vacuum-vented / flash cooling ()")
A("BAs is a public material; only this use in the stack is the. Under-die evaporator (the flash surface sits behind the die, short path) and a remote evaporator (heat must spread sideways in a 3 mm plate) are both shown. k_BAs = 250 / 500 / 1000 W/m·K (worst / mid / best). Copper is 400; AlN is 170.\n")
A("| Case | k_BAs | Flash sink °C | Die, BAs under-die °C | Die, Cu under-die °C | Die, BAs remote °C | Die, Cu remote °C | BAs beats Cu? | Vs Cu at a 60 °C conventional sink, under-die |")
A("|---|---|---|---|---|---|---|---|---|")
for c in CS:
    r = o["ba_special"][c]
    beats = ("no (k 250 < 400)" if c == "worst" else "yes")
    A(f"| {c} | {r['k_BAs_1mm']:.0f} | {r['T_evap_C']:.1f} | {r['T_die_under_BAs']:.1f} | {r['T_die_under_Cu']:.1f} | {r['T_die_remote_BAs']:.1f} | {r['T_die_remote_Cu']:.1f} | {beats} | {r['combo_vs_cu_conv']:.1f} K cooler |")
A("")
A("Reading: BAs helps when its conductivity actually beats copper (mid and best). In the worst case (250 W/m·K film) it loses to copper, and that is reported honestly. The gain is small on a short under-die path (a fraction of a degree to a few degrees) and larger when heat must spread sideways to a remote evaporator (mid: about 12 K; best: about 17 K). Most of the drop versus a conventional 60 °C sink is the vacuum flash itself (the sink falls to about 23 / 11 / 0 °C), not a magic BAs-vacuum synergy: the two add. Open-loop water at 100 W still costs about 0.15 kg/h if you dump overboard, so a closed loop is the long-mission default.\n")

A("## 3.  — compressed air and lighter substances, 'to carry more'")
A("The words: \".\" Two readings were tested: more mass in a fixed 10 L bay, and more mass (and more stored cooling) in a fixed 10 kg system. Mid-case figures:\n")
A("| Substance | Mass in 10 L (kg) | kg substance per kg of system | Cooling stored in 10 L (kJ) | Cooling in a 10 kg system (kJ) |")
A("|---|---|---|---|---|")
rows = o["packing"]["mid"]["rows"]
order = ["compressed air 200 bar", "compressed air 300 bar", "compressed air 700 bar", "compressed N2 300 bar", "compressed H2 300 bar", "compressed He 300 bar", "LH2", "LN2", "liquid air", "LOX", "LCH4", "water", "water ice", "dry ice", "ammonia (liquid)", "propane (liquid)"]
for n in order:
    if n not in rows: continue
    r = rows[n]
    A(f"| {n} | {r['m_in_10L']:.2f} | {r['kg_per_kg']:.3f} | {r['cool_kJ_10L']:.0f} | {r['cool_kJ_10kg']:.0f} |")
A("")
p = o["packing"]["mid"]
A(f"Winners, mid: most mass in 10 L = {p['win_mass_per_10L']}; most kg per kg of system = {p['win_kg_per_kg']}; most cooling in 10 L = {p['win_cool_10L']}; most cooling in a 10 kg system = {p['win_cool_10kg']}.")
A("Honest reading: a lighter gas does **not** carry more mass in less volume. At the same 300 bar, compressed hydrogen holds about 15 times less mass in 10 L than compressed air (0.25 kg vs 3.63 kg), because density scales with molecular weight. Raising air pressure from 200 to 700 bar does pack more mass into the same volume (2.4 → 8.5 kg in 10 L), but the tank mass rises with pressure too, so the kg-per-kg-of-system figure stays about 0.23 (it is set by the tank performance factor PV/W, not by the pressure you pick). Liquids and solids beat every compressed gas on mass in a given volume: water 10 kg, dry ice 15.6 kg in the same 10 L. For stored cooling, water ice wins both per volume and per system kg among the public set. Liquefying a light gas (LH2, LN2) is how you 'carry more' of that gas; LH2 is still only 0.71 kg in 10 L. Stand-in tank and insulation factors; not proof.\n")

A("## 4.  — nozzle shapes, sizes, widths, dimensions")
A("Shapes swept: sharp orifice, rounded orifice (the improved default hole), short tube, 15° cone, bell, trumpet, slit/slot, annular, showerhead (multi-hole), pintle, aerospike. Throat diameters 0.5–20 mm, expansion ratios 1–100, slit aspects 1 / 8 / 20, and 1–8 nozzles. Honest physics: **mass flow is set by the throat area and Cd**, not by the diverging shape; the shape sets thrust / Isp, jet coverage, and atmospheric overexpansion loss. A rounded hole (Cd 0.95) beats a sharp hole (Cd 0.61) on flow for the same geometric area.\n")
A("| Duty | Best overall | Best direct hole | Best movable full-sphere | Coolest direct |")
A("|---|---|---|---|---|")
labn = {"part_cool_100W_mid": "100 W part cooling, mid, vacuum", "rocket_8kW_vac_mid": "8 kW rocket dump, mid, vacuum", "rocket_8kW_atm_mid": "8 kW rocket dump, mid, atmosphere"}
for lab, v in o["nozzles"].items:
    def fmt(x):
        return f"{x.get('outlet','')} / {x.get('shape','')} d={x['d_mm']:.1f} mm ε={x['eps']} T={x['T_part_C']:.1f} °C"
    A(f"| {labn.get(lab,lab)} | {fmt(v['best'])} | {fmt(v['best_direct'])} | {fmt(v['best_movable'])} | {v['coolest_direct']['shape']} d={v['coolest_direct']['d_mm']:.1f} mm T={v['coolest_direct']['T_part_C']:.1f} °C |")
A("")
A("Reading: for a 100 W part in vacuum, a direct slit/slot (fan coverage) or a rounded/showerhead hole is the cooling winner; a movable trumpet is slightly warmer here because the extra swivel loss and actuator mass are not paid back when the load is uniform-ish. For an 8 kW rocket dump, a movable trumpet (or a fixed bell at ε≈50) wins: expansion ratio now pays, and aiming the dump / film at a hot region pays too. An aerospike holds up better in atmosphere than an overexpanded bell, but a well-aimed trumpet still scored higher in this stand-in. Bigger throats lower the evaporator pressure (cooler) until they are oversized for the mass budget.\n")

A("## 5. Winner per invention family (all three cases)")
A("Direct holes remain the default for the cooling numbers. The table also names the stand-in score winner (mass + temperature + aim + coverage) and the best movable nozzle, so a packaging or aiming job can still pick a different outlet. Syldrun / software has no physical role (N/A). Ground plants and long missions are closed-loop (no overboard dump).\n")
A("| Family | Case | Score winner (outlet, shape, fluid, T °C) | Best direct hole T °C | Best full-sphere movable T °C | Best vents T °C | Default for cooling |")
A("|---|---|---|---|---|---|---|")
for fid, cell in o["families"].items:
    if not cell["applies"]:
        A(f"| {cell['name']} | — | N/A ({cell.get('note','')[:80]}) | — | — | — | N/A |")
        continue
    for c in CS:
        w = cell["cases"][c]["winner"]; d = cell["cases"][c]["best_direct"]; m = cell["cases"][c]["best_movable"]; v = cell["cases"][c]["best_vents"]
        win = f"{w['outlet']}, {w['shape']}, {w['fluid']}, {w['T_part_C']:.1f} °C"
        A(f"| {cell['name']} | {c} | {win} | {d['T_part_C']:.1f} | {m['T_part_C']:.1f} | {v['T_part_C']:.1f} | direct hole |")
A("")
A("Reading, in short:")
A("- **Electronics, ships, Sunreach, Starhitch, Swiftforge, Wellspring:** water (sometimes ammonia in the plant loop) in a closed or short open loop, parts in a 10–30 °C band. A direct rounded hole or showerhead keeps the cooler numbers; vents are 1–6 °C hotter in the matched compare. A full-sphere movable nozzle is the one that can beat the direct-hole temperature when a hot-spot must be tracked (see §1).")
A("- **Rockets and heat shield:** dump / film cooling in vacuum is a real use. Ammonia or LN2 can run the wall much colder than water (margin), at the cost of carrying that fluid and, if open, throwing it overboard for the length of the burn. A movable full-sphere nozzle is worth it when the hot region moves (heat-shield / throat). BAs is **not** used as a hot-gas wall (oxidation and arsenic risk); it can still spread heat in electronics bays on the vehicle.")
A("- **Qubits:** water flash is far too warm (mK–4 K needed). LHe is the only fluid in this sweep that even approaches that stage; LN2 is a pre-cooler only. This is not a dilution refrigerator. A movable nozzle is a weak stand-in here; the real work is the cryocooler path.")
A("- **Syldrun / software / locks / observers:** no physical pocket, nozzle, or cooling role.\n")

A("## 6. What this does not prove")
A("Stand-in first-order models, not measurements. Choked-flow and Clausius-Clapeyron are textbook; tank PV/W, insulation factors, actuator masses, boiling heat-transfer, and the good-score weights are assumptions (worst / mid / best). A real vent, gimbal seal, or showerhead in vacuum has freeze, leak, and clog risks that are named but not fully scored. Nuclear results, including any BAs-in-nuclear pairing, stay in `/workspace/legal/nuclear-private/` only.\n")
open(W + "/POCKETS-APPLY-ALL-2026-11-20.md", "w").write("\n".join(L) + "\n")
print("public report ok", W + "/POCKETS-APPLY-ALL-2026-11-20.md")
