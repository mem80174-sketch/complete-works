#!/usr/bin/env python3
"""Phase 5: builds TIER-CATALOG md + csv files. The words/inventions only; nuclear and sealed content are kept out of the main tables."""
import csv, os, sys, json, collections, re, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); FIN = os.path.dirname(HERE); FS = os.path.dirname(FIN)
sys.path.insert(0, HERE); import tier_data as T
sys.path.insert(0, FS + "/work-race2-2026-11-19"); os.chdir(FS + "/work-race2-2026-11-19")
import lib2; MAT = lib2.MAT; os.chdir(HERE)
sys.path.insert(0, HERE); import tier_price as TP
OUT = FS + "/INTERNAL-TIER-LIST-FINAL-2026-11-19"
CLASSES = [("C", "Commercial"), ("M", "Military (generic)"), ("P", "Private")]
REGIONS = [("US", "US only"), ("AL", "US + allies"), ("GL", "Global")]
# ---- the region rules by band (tiers.py access, brief 6C), applied to every line; M and P classes are US only (the S9/S10)
def region_rule(band, cls, reg, kind, status):
    """returns (code, text). code: Y, Y-free, Y-paid, NDA, EXP, N, HOLD"""
    if status in ("PROJ", "CONCEPT"): return ("HOLD", "not offerable as a proven product: projection / concept (needs lab proof first)")
    free_item = kind in ("DOC", "SW") and band <= 4
    if cls != "C":
        if reg == "US": return ("Y", "US only line (the S9/S10 rule: Military generic and Private stay US only)")
        return ("N", "Military (generic) and Private lines stay US only")
    if band <= 3:
        return ("Y-free" if kind in ("DOC", "SW") else "Y", "bands 1-3: worldwide (the S1-S3 rule); free for guides/software, parts are priced by market" + ("; counsel export classification first outside the US" if reg != "US" else ""))
    if band == 4:
        if reg == "US": return ("Y-free" if kind in ("DOC", "SW") else "Y", "band 4: free in the US for guides/kits/software (the S4 rule), parts priced by market")
        return ("Y-paid", "band 4 abroad: first paid tier unless judged safe per product and country (the S4 rule)")
    if band in (5, 6):
        return ("Y" if reg == "US" else "Y-paid", "bands 5-6: paid, abroad allowed (the S5/S6 rule)" + ("" if reg == "US" else "; counsel export classification first"))
    if band in (7, 8):
        if reg == "US": return ("Y", "bands 7-8: US by default (the S7/S8 rule)")
        if reg == "AL": return ("NDA", "bands 7-8 allies only under special NDAs and contracts + US government OK + lawyer OK (the S7/S8 rule)")
        return ("N", "bands 7-8 global not allowed by default (US only; allies only under special NDA)")
    if reg == "US": return ("Y", "bands 9-10: US only (the S9/S10 rule)")
    return ("N", "bands 9-10 stay US only")
def nda_region(reg, ts):
    if ts == "TS6": return ("Y", "US only") if reg == "US" else ("N", "TS6 is US only")
    if ts in ("TS4",): return ("Y", "US") if reg == "US" else ("EXP", "export review before any foreign national sees it")
    if ts in ("TS7", "TS8"): return ("Y", "counsel decides what stays out of the patent") if reg == "US" else ("EXP", "counsel decides; export review")
    return ("Y", "NDA first; no recipes in a first approach") if reg == "US" else ("EXP", "NDA plus export review")
# ---------- offerings list (one row each)
OFF = []
def add(oid, line, band, name, kind, status, note, cls_avail="CMP", src="", group=False, cost_band=None):
    OFF.append(dict(id=oid, line=line, band=band, name=name, kind=kind, status=status, note=note, classes=cls_avail, src=src, group=group, cost_band=cost_band))
for ln in T.LINES:
    for b in ln["bands"]:
        if ln["code"] == "SW":
            cls = {9: "M", 10: "P"}.get(b["band"], "C")
        else: cls = "CMP"
        stg = next((f" Release stage {r[0]} ({r[2]}): {r[3]}." for r in T.STAGES if ln["code"] == "SW" and (b["band"] == int(r[1].split("-")[0][1:]) or (r[1].count("-") and int(r[1].split("-")[0][1:]) <= b["band"] <= int(r[1].split("-")[1][1:])))), "")
        grp = (ln["code"] == "OM") or (ln["code"] == "MT" and b["band"] <= 7)
        add(f"{ln['code']}-B{b['band']:02d}", ln["code"], b["band"], b["name"], b["kind"], b["status"], b["note"] + stg, cls, ln["src"], group=grp)
# chip ladder detail rows (the levels 0-39) for traceability
LAD = [(0, "Core optical-memory IP", "IP", 8), (1, "Latch cell / IP block", "COMP", 2), (2, "Prism / turning element", "COMP", 2), (3, "Light-shaft module", "COMP", 3), (4, "Laser / LED source module", "COMP", 3), (5, "Detector", "COMP", 2),
 (6, "Ceramic / LTCC / AlN base", "COMP", 4), (7, "Heat spreader", "COMP", 3), (8, "Oval-pin cold plate", "COMP", 3), (9, "Vented case", "COMP", 2), (10, "MHD / mag-bearing pump", "COMP", 4), (11, "Latch-timed controller", "COMP", 3),
 (12, "Radiator panel w/ sunshade / OSR", "COMP", 4), (13, "Heat-store module", "COMP", 3), (14, "Electrical buffer (tray / rack)", "COMP", 3), (15, "Single memory tower", "ASSY", 5), (16, "Tower array / base", "ASSY", 5),
 (17, "Small device (143 W / 301 W)", "ASSY", 5), (18, "Edge card", "ASSY", 5), (19, "Optical CPU package", "ASSY", 6), (20, "Gen-1 packages (cheapest / in-between / best-in-slot)", "ASSY", 6), (21, "Gen-2 Cheapest / fastest", "ASSY", 6),
 (22, "Gen-2 cost-cap (In-between)", "ASSY", 7), (23, "Gen-2 mid / Value-Middle cells", "ASSY", 7), (24, "Gen-2 Best T4 (headline package)", "ASSY", 8), (25, "Board", "ASSY", 7), (26, "Tray / node", "ASSY", 7), (27, "Rack, 12-site", "ASSY", 8),
 (28, "Rack, 16-site", "ASSY", 8), (29, "Pod / data-centre module", "SVC", 9), (30, "Environment variants", "SVC", 8), (31, "Full turnkey equipment", "SVC", 9), (32, "Commercial (C) and Military (M) lines", "ASSY", 8), (33, "Gen-1 near / ceiling horizons", "ASSY", 6),
 (34, "Gen-2 near (small partials)", "ASSY", 5), (35, "Gen-1.5 (label only)", "ASSY", 6), (36, "Gen-2.5 packages (projection)", "ASSY", 8), (37, "Gen-3 packages (projection)", "ASSY", 9), (38, "Gen-4 packages (projection)", "ASSY", 10), (39, "Gen-5 (concept only)", "ASSY", 10)]
for n, nm, k, bd in LAD:
    st = "PROJ" if n in (36, 37, 38) else "CONCEPT" if n == 39 else "LAB" if n in (8, 15, 16, 17, 18) else "OK"
    if n == 35: st = "OK"
    add(f"OM-L{n:02d}", "OM", bd, f"Ladder level {n}: {nm}", k, st, "the ladder level (PRODUCT-LADDER.md); band is the proposed sorting", "CMP", "PRODUCT-LADDER.md")
WIDTHS = [1, 2, 4, 8, 16, 32, 64, 128, 256, 300, 512, 800, 1024, 1080]
for wd in WIDTHS:
    bd = 1 if wd <= 16 else 4 if wd <= 128 else 5
    add(f"OM-W{wd:04d}", "OM", bd, f"Low-width / narrow-bus offering: {wd} bit" + ("" if wd != 1 else " (one optical lane)"), "COMP", "OK", "the width list (1, 300, 800, 1080 the; others fills under the direction)", "CMP", "PRODUCT-LADDER.md sec 12")
for tid, nm, rule in T.TS:
    add(f"TS-{tid[2]}", "TS", 7 if tid not in ("TS6",) else 8, f"{tid} {nm}", "NDA", "OK", f"trade-secret package under NDA; {rule}; never in a first approach", "CMP", "MARKET-MAP.md")
# materials (the only)
the = {k: m for k, m in MAT.items if m["src"] == "H" or m["src"].startswith("S:") or k in ("cfrp", "radfilm", "aerographite", "cudia")}   # final run: cfrp (src/pykrete-v2.txt, PPA-3) and radfilm (the OSR/sunshade radiator, ladder L12, claim 87) have a record of the
asst = {k: m for k, m in MAT.items if k not in the}
costs = sorted(m["cost"] for m in the.values)
def cband(c):
    r = sum(1 for x in costs if x <= c) / len(costs); return max(1, min(10, int(r * 10 + 0.9999)))
RUNGS = [("R1", "data sheet (free public-level)", "DOC", 1), ("R2", "sample / test-coupon kit", "MAT", 2), ("R3", "small lot (lab / pilot)", "MAT", 3), ("R4", "bulk supply", "MAT", 5),
         ("R5", "blend / compound containing it (the combos)", "MAT", 6), ("R6", "engineered part made from it", "COMP", 6), ("R7", "selection licence: where it wins (the top-3, worst/middle/best)", "IP", 7)]
for k, m in sorted(the.items, key=lambda kv: (kv[1]["cost"], kv[0])):
    cb = cband(m["cost"])
    for rg_, rn, rk, rb in RUNGS:
        add(f"MAT-{k}-{rg_}", "MT", rb, f"{m['name']}: {rn} ({m['form']}; {', '.join(m['cats'])})", rk, "OK", f"cost index {m['cost']} (A, model units); cost band B{cb}; safety class {m['safety']}; supply {m['supply']}; source tag {m['src']}", "CMP", "lib2.MAT", cost_band=cb)
# cross-chip add-ons ()
FEAT = list(T.ADDONS)
for fi, (feat, lines_) in enumerate(T.ADDONS.items, 1):
    for lc in lines_:
        add(f"XA{fi}-{lc}", lc, 7, f"Add-on to line {lc}: {feat}", "SW" if "heat" not in feat else "COMP", "LAB" if "heat" in feat else "OK", "cross-chip add-on (); classical only; qubit states are never copied or sent; heat moves only through a real thermal path", "CMP", "xchip_race.py")

# ---------- deal matrix
DEALS = T.DEALS
def elig(kind, di): return T.ELIG[kind][di]
rows = []; allrows = 0
for o in OFF:
    if o["group"]: continue
    for cl, cname in CLASSES:
        if cl not in o["classes"]: continue
        for rg, rname in REGIONS:
            if o["kind"] == "NDA": rcode, rtxt = nda_region(rg, o["name"][:3])
            else: rcode, rtxt = region_rule(o["band"], cl, rg, o["kind"], o["status"])
            for di, (dcode, dname, dnote) in enumerate(DEALS):
                e = elig(o["kind"], di)
                if rcode == "HOLD": st = "HOLD"
                elif rcode == "N": st = "NO"
                elif e == "N": st = "NO"
                else:
                    st = {"Y": "YES", "Y-free": "YES", "Y-paid": "YES", "NDA": "YES-NDA", "EXP": "YES-EXPORT-REVIEW"}[rcode]
                    if e == "C": st += "+COUNSEL"
                    if dcode == "D16": st = "COUNSEL-ONLY"
                    if o["kind"] in ("DOC", "SW") and rcode == "Y-free" and dcode in ("D01", "D11", "D03") and o["band"] <= 4: st += "(FREE)"
                allrows += 1
                if st != "NO":
                    if o["line"] == "NL": pr = ("", "", "", "no price: public knowledge, not the", "")
                    else: pr = TP.deal_price(o["kind"], o["band"], cl, dcode, o["cost_band"], free=("(FREE)" in st))
                    rows.append([o["id"], o["line"], o["band"], cl, rg, dcode, st, rcode, pr[0], pr[1], pr[2], pr[3], pr[4], TP.LABEL])
os.makedirs(OUT + ".files", exist_ok=True) if False else None
with open(OUT + "-OFFERINGS.csv", "w", newline="") as fh:
    c = csv.writer(fh); c.writerow(["offering_id", "line", "tier_band", "kind", "status", "classes_available", "group_label_not_counted", "cost_band", "name", "note", "source", "ai_use_"])
    for o in OFF: c.writerow([o["id"], o["line"], o["band"], o["kind"], o["status"], o["classes"], o["group"], o["cost_band"] or "", o["name"], o["note"], o["src"], T.ai_use(o["line"])])
with open(OUT + "-TIERS.csv", "w", newline="") as fh:
    c = csv.writer(fh); c.writerow(["tier_id", "offering_id", "step", "step_meaning", "line", "tier_band", "kind", "status", "classes_available", "volume_bands", "name", "placeholder_low_usd", "placeholder_mid_usd", "placeholder_high_usd", "price_unit", "basis_tag", "price_sources", "price_method", "price_label"])
    for o in OFF:
        if o["group"]: continue
        for si, st_ in enumerate("abc"):
            c.writerow([f"{o['id']}-{st_}", o["id"], st_, T.STEPS[o["kind"]][si], o["line"], o["band"], o["kind"], o["status"], o["classes"], " | ".join(T.VOLUME[o["kind"]]), o["name"]] + (list(["", "", "", "no price: public knowledge, not the", "", "", "", TP.LABEL]) if o["line"] == "NL" else list(TP.tier_price(o["kind"], o["band"], st_, "P", o["cost_band"])[:3]) + [TP.tier_price(o["kind"], o["band"], st_, "P", o["cost_band"])[3] + (" (Private line; Commercial x%.2f, Military x%.2f)" % (TP.CLASSF["C"], TP.CLASSF["M"]) if o["kind"] in TP.HW else ""), TP.tier_price(o["kind"], o["band"], st_, "P", o["cost_band"])[4], TP.tier_price(o["kind"], o["band"], st_, "P", o["cost_band"])[5], TP.tier_price(o["kind"], o["band"], st_, "P", o["cost_band"])[6], TP.LABEL]))
with open(OUT + "-AMOUNTS.csv", "w", newline="") as fh:
    c = csv.writer(fh); c.writerow(["deal_code", "deal", "fee_structures", "volume_bands_by_kind", "term_options", "sourced_comparable_estimate", "placeholder_factor_low", "placeholder_factor_mid", "placeholder_factor_high", "placeholder_unit_or_percent", "basis_tag", "sources", "method", "price_label"])
    for d in T.DEALS: c.writerow([d[0], d[1], T.FEES[d[0]], "; ".join(f"{k}: {len(v)} bands" for k, v in T.VOLUME.items), " | ".join(T.TERMS), T.ANCHORS.get(d[0], "no sourced rate; placeholder from the method in the last columns (design rule: prices follow markets; project sets final)"), TP.DEALP[d[0]][0], TP.DEALP[d[0]][1], TP.DEALP[d[0]][2], TP.DEALP[d[0]][3], TP.DEALP[d[0]][4], TP.DEALP[d[0]][5], TP.DEALP[d[0]][6], TP.LABEL])
with open(OUT + "-DEAL-MATRIX.csv", "w", newline="") as fh:
    c = csv.writer(fh); c.writerow(["offering_id", "line", "tier_band", "class(C/M/P)", "region(US/AL/GL)", "deal_code", "result", "region_rule_code", "placeholder_low_usd", "placeholder_mid_usd", "placeholder_high_usd", "price_unit_or_percent", "basis_tag", "price_label"]); c.writerows(rows)
json.dump(dict(offerings=len(OFF), counted_offerings=sum(1 for o in OFF if not o['group']), tiers=3 * sum(1 for o in OFF if not o['group']), matrix_all=allrows, matrix_rows=len(rows), his_materials=len, assistant_added_materials=len(asst), by_line=collections.Counter(o["line"] for o in OFF)), open(HERE + "/tier_stats.json", "w"), indent=1)
open(HERE + "/asst_added_materials.txt", "w").write("\n".join(f"{k}\t{m['name']}\t{m['src']}" for k, m in sorted(asst.items)))
print(len(OFF), "offerings", len(rows), "matrix rows", len, "the materials", len(asst), "optional-added (excluded)")
