import os, sys, csv
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import tier_data as T
import tier_price as TP
FS = os.path.dirname(HERE); OUT = FS + "/TIER-CATALOG-NUCLEAR-SEPARATE-2026-11-19"
LAD = {"N1": ["Free public-level explainer (steam extraction to absorption cooling)", "Site data sheet (public level)", "Absorption-chiller sizing calculator", "Extraction-valve and controls kit", "Site extraction module", "Extraction + absorption plant unit", "Plant retrofit package", "Full site cooling system", "Method licence", "Programme licence"],
       "N2": ["Free public-level explainer (ice / thermal store for a flat-running site)", "Store sizing data sheet", "Store sizing calculator (10 MW peak case)", "Ice-tank module", "Store controller (peak buffer)", "Store + chiller unit", "Site store system", "Store + site integration", "Method licence", "Programme licence"],
       "N3": ["Free public-level explainer (radiation-tolerant fibre sensing, hold-until-change)", "Sensor data sheet", "Fibre sensor element", "Hold-until-change reporting module", "Sensing node (advisory, non-safety side)", "Sensing rack", "Plant sensing system", "Full advisory sensing programme", "Method licence", "Programme licence"]}
KIND = ["DOC", "DOC", "SW", "COMP", "COMP", "ASSY", "ASSY", "SVC", "IP", "IP"]
o = []; w = o.append
w("# TIER CATALOG, NUCLEAR (kept separate from every other catalog), 19 Nov 2026\n")
w("PRIVATE. For the project only. **Nothing filed, sent, offered, sold or paid.** Nuclear stays in its own file and its own filing path (design rule; `HOLD-FOR-COUNSEL-FIELDS.md` items 44, 45, 47 'keep the wall'). Nuclear and space-nuclear subject matter is under export and nuclear controls: **every region cell below is HOLD for counsel** (no tier is offerable, in any region, until counsel clears the control route). Not legal advice.\n")
w("Items (the three nuclear-side items, `NUCLEAR-RACE-2026-11-19.md`): N1 site steam extraction driving absorption cooling; N2 ice / thermal store for a flat-running site; N3 radiation-tolerant fibre sensing with hold-until-change (non-safety, advisory). All are non-reactor, non-safety side uses; no reactor design is tiered here.\n")
w("Bands B1 (cheapest, free public-level guide) to B10 (top programme). Classes C / M / P as in the main catalog (Military (generic) and Private stay US only if ever cleared). Deal types D01-D18 as in the main catalog by kind.\n")
for k, items in LAD.items:
    w(f"## {k}\n"); w("| Band | Item | Kind | Status | US | US + allies | Global | Deal types that fit |\n|---|---|---|---|---|---|---|---|")
    for i, nm in enumerate(items): w(f"| B{i+1} | {nm} | {KIND[i]} | HOLD (counsel) | HOLD | HOLD | HOLD | " + " ".join(f"D{j+1:02d}" for j, e in enumerate(T.ELIG[KIND[i]]) if e in ("Y", "C")) + " |")
    w("")
w("## Placeholder prices\n"); w("Every nuclear tier has a PLACEHOLDER price (low / mid / high, Private line, step b) in the csv, by the same method as the main catalog (`TIER-CATALOG-2026-11-19.md` section 7). Planning only: nuclear stays on counsel HOLD, nothing may be offered. project sets final.\n"); w("## Notes\n"); w("- The free-guide rule (B1-B3 free worldwide) does **not** apply to nuclear until counsel decides what is public-level.\n- Numbers behind N1-N3 are model values (A) from the nuclear race file.\n- Ready for the nuclear drawings/claims path later; nothing started.\n")
open(OUT + ".md", "w").write("\n".join(o) + "\n")
with open(OUT + ".csv", "w", newline="") as fh:
    c = csv.writer(fh); c.writerow(["offering_id", "band", "kind", "name", "status", "US", "US+allies", "global", "placeholder_low_usd", "placeholder_mid_usd", "placeholder_high_usd", "price_unit", "price_label"])
    for k, items in LAD.items:
        for i, nm in enumerate(items): c.writerow([f"{k}-B{i+1:02d}", i + 1, KIND[i], nm, "HOLD", "HOLD", "HOLD", "HOLD"] + list(TP.tier_price(KIND[i], i + 1, "b", "P")[:4]) + ["PLACEHOLDER - project sets final (nuclear: planning only, counsel hold)"])
print("ok")
