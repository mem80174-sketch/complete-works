import json, os, datetime
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); d = json.load(open(W + "/ck/ventcool_main.json")); o = d["res"]; T = d["tests"]; CS = ["worst", "mid", "best"]
now = datetime.datetime.now.strftime("%Y-%m-%d %H:%M (America/Los_Angeles)")
L = [f"\n## 5. Vent-to-vacuum part cooling through the existing vents (, ), {now}\n",
 "The words:  \"\"  \"\"\n",
 f"Model `pockets/s4b_ventcool.py` ({sum(1 for x in T if x[1])}/{len(T)} tests pass): open-loop water boiling at the part, vapour vented to vacuum; outlet = a plain dedicated orifice or the angled / extendable vents (SC255), angle useful or random, fixed or extendable. Honest physics: into vacuum the outlet is CHOKED, so the 'extra vacuum push' raises the flow only up to the choke point; after that, lower outside pressure adds nothing. What the vacuum does give is a low boiling point (water boils at about 7-40 C at 1-7 kPa), which is what cools the part. Coolant is lost overboard.\n",
 "| Case | Best design | Part temp C | Extra mass kg | Back-pressure exposure | Best plain-orifice design | Part temp C | Extra mass kg | Net (stand-in score) gain |", "|---|---|---|---|---|---|---|---|---|"]
for c in CS:
    r = o[c]; a = r["designs"][r["best"]]; b = r["designs"][r["best_plain"]]
    L.append(f"| {c} | {r['best']} | {a['T_part_C']:.1f} | {a['added_mass_kg']:.2f} | {a['back_pressure_share']:.2f} | {r['best_plain']} | {b['T_part_C']:.1f} | {b['added_mass_kg']:.2f} | {r['gain']:+.2f} |")
L += ["", "Reading: routing the cooling vapour through the existing vents helps in this stand-in mainly because it avoids cutting a separate hole (mass, structure, sealing), and an angle chosen for a useful direction turns the small cold-vapour thrust (about 0.4-2 N here) into a help instead of a disturbance. The price: longer ducting raises the evaporator pressure, so the part runs about 1-7 C hotter, and vents that face the flow see ram / back pressure during ascent (they need a check valve or a closed position in atmosphere). Extendable vents did not win (choked flow does not care; they only reduce plume impingement, which a good angle already handles). So it is more than a duplicate of a plain orifice, but the gain is a packaging / mass gain, not better cooling. Stand-in weights; not proof."]
p = W + "/POCKETS-AND-SUBSTANCES-2026-11-20.md"; t = open(p).read; i = t.find("\n## 5. Vent-to-vacuum"); t = t[:i] if i >= 0 else t
open(p, "w").write(t.rstrip("\n") + "\n" + "\n".join(L) + "\n"); print("ok")
