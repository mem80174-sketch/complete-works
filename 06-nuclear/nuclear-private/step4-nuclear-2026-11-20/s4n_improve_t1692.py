#!/usr/bin/env python3
"""PRIVATE nuclear  improvement pass. Conceptual only: heat, power, cooling, materials, shapes, structure.
No core, fuel, enrichment, weapons, shield design, safety/protection systems or plant control. Public PCM only
(the private media stay in the trade-secret folder). Model, not proof."""
import csv, io, json, os
os.chdir(os.path.dirname(os.path.abspath(__file__))); CS = ["worst", "mid", "best"]
# A. Non-safety site compute / balance-of-plant electronics cabinet: thermal ride-through on loss of cooling, PUBLIC paraffin PCM (the heat-store idea, public material)
A = {}
for cs, P, f in zip(CS, (5000, 3000, 2000), (0.7, 0.8, 0.9)):
    m, L = 100.0, 200e3; A[cs] = dict(cabinet_W=P, pcm_kg=m, usable=f, ride_min=round(m * L * f / P / 60, 1))
# B. N2 ice store (1000 m3, 10 m cube, 600 m2), standing loss PIR vs PUBLIC VIP-class cover, +5% bridges
NCAT = {"worst": 0.863, "mid": 2.35, "best": 3.05}   # MWh/day per 1000 m3 with the enablers (private catalog N2)
B = {}
for cs, dT in zip(CS, (30, 25, 20)):
    pir = 0.44 * 600 * dT * 1.05 * 24 / 1000; vip = 0.20 * 600 * dT * 1.05 * 24 / 1000
    B[cs] = dict(dT=dT, loss_PIR_kWh_day=round(pir, 1), loss_VIP_kWh_day=round(vip, 1), saved_kWh_day=round(pir - vip, 1), saved_pct_of_cycled=round((pir - vip) / (NCAT[cs] * 1000) * 100, 1))
tests = [("ride-through positive", all(v["ride_min"] > 0 for v in A.values)), ("better cover saves energy", all(v["saved_kWh_day"] > 0 for v in B.values)),
         ("saving below cycled energy", all(v["saved_pct_of_cycled"] < 100 for v in B.values))]
FLAGS = [("NUCLEAR-FLAG-safety", "the 1/4/7 kill / duress codes applied to plant control or protection systems; any safety-related cabinet or station-blackout coping use of the ride-through", "FLAGGED FOR LAWYER (and regulator), not modelled, no grade"),
         ("NUCLEAR-FLAG-fuel", "isotope-enriched boron feedstock (P1) or boron absorber / control materials in a nuclear setting; isotope separation is export-controlled", "FLAGGED FOR LAWYER, not modelled, no grade"),
         ("NUCLEAR-FLAG-cyber", "today's optical-link / bandwidth levers inside plant control or security networks (regulated cyber / physical protection)", "FLAGGED FOR LAWYER, not modelled, no grade"),
         ("NUCLEAR-FLAG-materials-in-field", "boron- and arsenic-containing parts (BAs, c-BN) inside a neutron field (absorption, activation)", "FLAGGED FOR LAWYER / specialist, not modelled, no grade")]
NOTE = {"NUCLEAR-N2-best": ": PUBLIC VIP-class cover cuts standing loss (see IMPROVE-PASS B); small vs cycled energy; no grade change",
        "NUCLEAR-N1-best": ": warm-coolant compute (full-catalog option C6) would shrink the compute chilled-water load this line serves; cross-catalog FLAG X5 pending project; no grade change",
        "NUCLEAR-POCKET-better": ": in the maxed chip stack natural BAs is never the pick (diamond / c-BN win); in a neutron field boron/arsenic parts are FLAGGED; no grade change",
        "NUCLEAR-POCKET-best": ": non-safety cabinet ride-through with public PCM (IMPROVE-PASS A); safety-related use FLAGGED; no grade change",
        "NUCLEAR-KS:NUC-best": ": the 1/4/7 duress code on plant control is FLAGGED for lawyer / regulator, not modelled; no grade change",
        "NUCLEAR-KS:NUC-max": ": as KS best; FLAGGED, not modelled; no grade change"}
def edit(path, idkey):
    s = open(path, newline="").read; rows = list(csv.reader(io.StringIO(s))); h = rows[0]; fi = h.index("flag"); ch = []
    for r in rows[1:]:
        k = r[0] if idkey == "item_id" else f"NUCLEAR-{r[h.index('line')]}-{r[h.index('rung')]}"
        if k in NOTE and "" not in r[fi]: r[fi] = (r[fi] + " | " if r[fi] else "") + NOTE[k]; ch.append(k)
    b = io.StringIO; csv.writer(b, lineterminator="\r\n" if "\r\n" in s else "\n").writerows(rows); open(path, "w", newline="").write(b.getvalue); return ch
if __name__ == "__main__":
    print("tests", sum(ok for _, ok in tests), "/", len(tests))
    c1 = edit("TIER-CATALOG-NUCLEAR-PRIVATE-2026-11-20-GRADED.csv", "item_id"); print("graded notes", c1)
    L = ["# PRIVATE:  improvement pass, NUCLEAR (conceptual only), 20 Nov 2026 PT", "", "**PRIVATE. Stays only in /workspace/legal/nuclear-private/.** Conceptual: heat, power, cooling, materials, shapes, structure. No core, fuel, enrichment, weapons, shield design, safety/protection systems, or plant control. Public PCM only (the private media stay in the trade-secret folder). Model, not proof.", "",
         "## A. Non-safety site compute / balance-of-plant cabinet ride-through (the heat-store idea, PUBLIC paraffin)", ""]
    for c in CS: x = A[c]; L.append(f"- {c}: {x['cabinet_W']} W cabinet, {x['pcm_kg']:.0f} kg PCM, {x['usable']:.0%} usable -> ~{x['ride_min']} min before the PCM is spent (PCM melt point must sit below the cabinet limit).")
    L += ["", "Plain read: tens of minutes to ~2.5 h of thermal ride-through for non-safety cabinets. Safety-related cabinets / blackout coping: FLAGGED, not modelled.", "", "## B. N2 ice / thermal store cover (1000 m3)", ""]
    for c in CS: x = B[c]; L.append(f"- {c}: standing loss PIR {x['loss_PIR_kWh_day']} kWh/day -> VIP-class {x['loss_VIP_kWh_day']} kWh/day; saves {x['saved_kWh_day']} kWh/day = {x['saved_pct_of_cycled']}% of the daily cycled energy.")
    L += ["", "Plain read: a real but modest gain (about 2-13% of the daily cycled energy), largest in the worst case where little is cycled.", "", "## C. Other updates, honestly",
          "- Maxed chip cooling stack: applies to site compute unchanged (full-catalog result); not a nuclear-specific gain. At plant scale heat removal is coolant-loop limited; spreader k is not a lever.",
          "- Warm-coolant compute (full-catalog option C6) would shrink the compute chilled-water load the N1 absorption-cooling line serves, so the two partly cancel. Not placed here: cross-catalog FLAG X5 for project.",
          "- Pockets burst / bandwidth levers: no conceptual nuclear gain (N3 fibre sensing is not bandwidth-limited).", "- Prism home test: no nuclear link.", "- N5 shielding: still no help from pockets, cooling or covers.", "",
          "## Flagged for the lawyer: not modelled, no grade", "", "| ID | Topic | Status |", "|---|---|---|"] + [f"| {a} | {b} | {c} |" for a, b, c in FLAGS] + ["",
          "New sealed cards in this folder: none (the ride-through uses the heat-store idea; the warm-coolant option is the full-catalog card C6, flagged X5 rather than duplicated).", "", f"Tests {sum(ok for _, ok in tests)}/{len(tests)} pass."]
    open("IMPROVE-PASS--NUCLEAR-PRIVATE-2026-11-20.md", "w").write("\n".join(L) + "\n")
    for p, sec in (("TIER-CATALOG-NUCLEAR-PRIVATE-2026-11-20.md", "notes on N1, N2, POCKET, KS rows; no grade changes; 4 new lawyer flags"), ("SCORECARD-NUCLEAR-2026-11-20.md", "no grade changes; notes on 6 rows; 4 new lawyer flags (safety, fuel/enrichment, cyber, materials in a neutron field)")):
        s = open(p).read
        if " improvement pass" not in s: open(p, "w").write(s + f"\n##  improvement pass (20 Nov 2026 PT), conceptual only\n\n{sec}. Detail: IMPROVE-PASS--NUCLEAR-PRIVATE-2026-11-20.md (private).\n")
    json.dump(dict(A=A, B=B, flags=FLAGS, tests=tests, notes=c1), open("ck/improve__nuclear.json", "w"), indent=1); print(A); print(B)
