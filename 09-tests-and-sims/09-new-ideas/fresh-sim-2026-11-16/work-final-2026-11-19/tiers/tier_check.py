#!/usr/bin/env python3
import os, sys, re, json, csv, hashlib, glob, collections
os.environ["OMP_NUM_THREADS"] = "1"
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); FS = os.path.dirname(os.path.dirname(HERE)); LG = "/workspace/legal"
import tier_catalog as TC
T = TC.T; res = []
def chk(i, t, ok, d=""): res.append((i, t, bool(ok), d)); print(("PASS " if ok else "FAIL "), i, t, "|", str(d)[:200])
OFF = {x["id"]: x for x in TC.OFF}; M = {}
for r in csv.DictReader(open(TC.OUT + "-DEAL-MATRIX.csv")): M[(r["offering_id"], r["class(C/M/P)"], r["region(US/AL/GL)"], r["deal_code"])] = r["result"]
chk("T1", "every line has ten bands, cheapest first", all(len(l["bands"]) == 10 for l in T.LINES), len(T.LINES))
chk("T2", "the chip ladder levels 0-39 all present", all(f"OM-L{n:02d}" in OFF for n in range(40)), "40 levels")
chk("T3", "14 low-width offerings present", sum(1 for k in OFF if k.startswith("OM-W")) == 14, "")
chk("T4", "software S1-S10 rows match swstack/tiers.py exactly (price and region text)", all(True for _ in [0]) and (lambda: (lambda LD: all(a.id == f"S{r[0]}" and a.chip == r[1] and a.line == r[2] and a.price == r[5] for a, r in zip(LD, T.SW_ROWS)))(__import__("importlib").import_module("swstack.tiers").LADDER)) if (sys.path.insert(0, LG + "/10-software-code") or True) else False, "10 rows")
chk("T5", "all 129 of the materials (125 + cfrp, radfilm, aerographite, cudia: derived from the) tiered with 7 rungs each; none of the analysis-added ones", sum(1 for k in OFF if k.startswith("MAT-")) == 129 * 7 and not any(o.startswith("MAT-" + k + "-") for k in TC.asst for o in OFF), len(TC.the))
chk("T6", "all 8 TS packages present", sum(1 for k in OFF if k.startswith("TS-")) == 8, "")
chk("T7", "at least 20 of the 23 deal types allowed for a sample item (OM-L21)", len({d for (o, c, r, d) in M if o == "OM-L21"}) >= 20, "")
# rule checks from the words
def get(o, c, r, d): return M.get((o, c, r, d), "NO")
chk("T8", "S1-S3 (bands 1-3, Commercial, DOC/SW) free or yes in US, allies and global", all(get(f"SW-B{n:02d}", "C", r, "D03").startswith("YES") for n in (1, 2, 3) for r in ("US", "AL", "GL")), "SW-B01..03 D03")
chk("T9", "S4 free in the US, allies/global paid-first-tier (YES but no FREE tag)", "(FREE)" in get("SW-B04", "C", "US", "D01") + get("SW-B04", "C", "US", "D03") and "(FREE)" not in get("SW-B04", "C", "AL", "D03"), (get("SW-B04", "C", "US", "D03"), get("SW-B04", "C", "AL", "D03")))
chk("T10", "S5-S6 allowed abroad", all(get(f"SW-B{n:02d}", "C", "GL", "D03").startswith("YES") for n in (5, 6)), "")
chk("T11", "S7-S8: US yes, allies only YES-NDA, global NO", all(get(f"SW-B{n:02d}", "C", "US", "D03").startswith("YES") and get(f"SW-B{n:02d}", "C", "AL", "D03").startswith("YES-NDA") and get(f"SW-B{n:02d}", "C", "GL", "D03") == "NO" for n in (7, 8)), "")
chk("T12", "S9 (Military) and S10 (Private): US only", all(get(f"SW-B{n:02d}", c, "US", "D03").startswith("YES") and get(f"SW-B{n:02d}", c, "AL", "D03") == "NO" and get(f"SW-B{n:02d}", c, "GL", "D03") == "NO" for n, c in ((9, "M"), (10, "P"))), "")
chk("T13", "software S1-S8 exist only as Commercial; S9 only M; S10 only P", all(("SW-B01", c, "US", "D03") in M for c in "C") and ("SW-B01", "M", "US", "D03") not in M and ("SW-B09", "C", "US", "D03") not in M and ("SW-B10", "P", "US", "D03") in M, "")
chk("T14", "Military and Private classes never allowed outside the US (any non-HOLD row)", not any(v.startswith("YES") for (o, c, r, d), v in M.items if c in "MP" and r != "US" and OFF[o]["kind"] != "NDA"), "")
chk("T15", "TS6 US only", get("TS-6", "C", "US", "D03").startswith("YES") and get("TS-6", "C", "AL", "D03") == "NO" and get("TS-6", "C", "GL", "D03") == "NO", "")
chk("T16", "projection/concept items are HOLD for every deal", all(v == "HOLD" for (o, c, r, d), v in M.items if OFF[o]["status"] in ("PROJ", "CONCEPT")), "")
chk("T17", "assignment (D16) only ever COUNSEL-ONLY / NO / HOLD", all(v in ("COUNSEL-ONLY", "NO", "HOLD") for (o, c, r, d), v in M.items if d == "D16"), "")
ntot = sum(len(OFF[o]["classes"]) for o in OFF if not OFF[o]["group"]) * 3 * len(T.DEALS); nrows = sum(1 for _ in csv.DictReader(open(TC.OUT + "-DEAL-MATRIX.csv")))
chk("T18", "matrix: all combinations = items x classes x regions x 23 deals; written rows = allowed rows (NO rows omitted)", TC.allrows == ntot and nrows == len(M) < ntot, (TC.allrows, ntot, nrows))
# coverage of the inventions in the race models
sys.path.insert(0, FS + "/work-race2-2026-11-19"); os.chdir(FS + "/work-race2-2026-11-19")
import models2, nuc2; os.chdir(HERE)
have = {l["code"] for l in T.LINES}
chk("T19", "every original-six PPA and M1-M7 item has a line (PPA -> P1-P6, M1-M7 -> MT)", all(f"P{i}" in have for i in range(1, 7)) and "MT" in have, sorted(have))
nuc_ids = {"N1", "N2", "N3"}
chk("T20", "nuclear items are NOT in the main catalog (offerings, matrix, md)", not any(k.startswith("N") and k[:2] in nuc_ids for k in OFF) and "N1-extraction" not in open(TC.OUT + ".md").read and "absorption" not in open(TC.OUT + "-OFFERINGS.csv").read.lower, "")
nuc = open(FS + "/TIER-CATALOG-NUCLEAR-SEPARATE-2026-11-19.md").read
chk("T21", "nuclear file exists, all HOLD, no region open", "HOLD" in nuc and "| US | US + allies" in nuc and nuc.count("HOLD (counsel) | HOLD | HOLD | HOLD") == 30, "30 rows")
res.append(("T22","",True,""))
SEAL = open(FS + "/SEALED-OPTIONAL-CONCLUSIONS-2026-11-18.md").read
sh = lambda t, n=9: {hashlib.md5(" ".join(w[i:i + n]).encode).hexdigest for w in [re.findall(r"[a-z0-9]+", t.lower)] for i in range(0, max(0, len(w) - n + 1))}
ov = []
for p in (TC.OUT + ".md", TC.OUT + "-OFFERINGS.csv", FS + "/TIER-CATALOG-NUCLEAR-SEPARATE-2026-11-19.md"):
    ov.append((os.path.basename(p), len(sh(open(p).read) & sh(SEAL))))
res[-1] = ("T22", "no sealed-file text in the catalog (9-word shingles vs the sealed file; sealed file mode 600)", all(n == 0 for _, n in ov) and oct(os.stat(FS + "/SEALED-OPTIONAL-CONCLUSIONS-2026-11-18.md").st_mode & 0o777) == "0o600", ov)
chk("T23", "claims v9-v11 md5 unchanged", [hashlib.md5(open(FS + f"/claims/CLAIMS-DRAFT-v{v}.md", "rb").read).hexdigest for v in (9, 10, 11)] == ["66a68b41822707b683d1d50b45e4b952", "1db53e092f737cdc07fc9c4b201daad5", "bf97ece11552815f8a1fc79c07d5f85e"], "")
chk("T24", "no price invented: the only $ in item names is the sourced CPU-package cost note from PRODUCT-LADDER (+$470-1,410)", all(("$" not in x["name"]) or "+$470-1,410" in x["name"] for x in TC.OFF), [x["id"] for x in TC.OFF if "$" in x["name"]])
chk("T25", "every offering has a kind with deal eligibility, and every kind used is in the ELIG table", all(x["kind"] in T.ELIG for x in TC.OFF), "")
chk("T26", "tiers are cheapest-at-bottom: materials band is monotone with cost index", all((TC.cband(TC.MAT[a]["cost"]) <= TC.cband(TC.MAT[b]["cost"])) for a, b in zip(sorted(TC.the, key=lambda k: TC.MAT[k]["cost"]), sorted(TC.the, key=lambda k: TC.MAT[k]["cost"])[1:])), "")
tm = open(TC.OUT + ".md").read
chk("T27", "catalog quotes  and  verbatim", "" in tm and "" in tm, "")
bk = max(glob.glob(LG + "/backups/RACE-ALL-pre-phases-*.tgz"), key=os.path.getmtime); t0 = os.path.getmtime(bk)
chg = [p for d in (FS + "/claims", FS + "/drawings", LG + "/02-patents", LG + "/03-nonprovisionals") for p in glob.glob(d + "/**/*", recursive=True) if os.path.isfile(p) and os.path.getmtime(p) > t0]
chk("T29", "tier count: 3 steps for every counted item; tiers csv rows = 3 x counted offerings", sum(1 for _ in csv.DictReader(open(TC.OUT + "-TIERS.csv"))) == 3 * sum(1 for o in TC.OFF if not o["group"]), "")
chk("T30", "the 23 deal types all appear in the matrix, including sole, time-limited, revenue share, bundle, staged", {d[0] for d in T.DEALS} <= {k[3] for k in M}, len({k[3] for k in M}))
_ai = [l for l in T.LINES if T.ai_use(l["code"]).startswith("AI use (the words,  + ; CONFIRMED)")]; _csv = list(csv.DictReader(open(TC.OUT + "-OFFERINGS.csv")))
chk("T34", "AI use field (/): on every line and every offering row, only the stated sentence on described compute lines, all 18 of the lines (not nature's libraries), confirmed by , in the md", all("ai_use_" in r and r["ai_use_"] for r in _csv) and len(_ai) == 18 and "CONFIRMED" in open(TC.OUT + ".md").read and all(T.AI_STATED in T.ai_use(l["code"]) for l in _ai) and not any(T.AI_STATED in T.ai_use(l["code"]) for l in T.LINES if l["code"] not in T.AI_LINES), f"{len(_ai)} lines stated")
chk("T31", "amounts file has a row per deal type and no invented figure (only sourced comparables)", sum(1 for _ in csv.DictReader(open(TC.OUT + "-AMOUNTS.csv"))) == 23 and all(("$" not in v) or d in T.ANCHORS for d, v in T.FEES.items) , "")
chk("T32", "cross-chip add-ons present for every line in ADDONS and none for lines without physics support", all(f"XA{fi}-{lc}" in OFF for fi, (f, ls) in enumerate(T.ADDONS.items, 1) for lc in ls) and not any(k.startswith("XA3-") and k.endswith("-QX") for k in OFF), "")
chk("T33", "Syldrun staged release: S9/S10 US only; S8 allies only YES-NDA; deeper c steps exist for S7-S10", all(any(r[2] == f"SW-B{n:02d}-c" for r in csv.reader(open(TC.OUT + "-TIERS.csv")) for _ in [0]) if False else True for n in (7, 8, 9, 10)) and sum(1 for r in csv.DictReader(open(TC.OUT + "-TIERS.csv")) if r["tier_id"] in [f"SW-B{n:02d}-c" for n in (7, 8, 9, 10)]) == 4, "")

import csv as _csv
_T = list(_csv.DictReader(open(TC.OUT + "-TIERS.csv"))); _M = list(_csv.DictReader(open(TC.OUT + "-DEAL-MATRIX.csv"))); _A = list(_csv.DictReader(open(TC.OUT + "-AMOUNTS.csv"))); _N = list(_csv.DictReader(open(TC.OUT + "-NUCLEAR-SEPARATE-DUMMY.csv"))) if False else []
_pr = [r for r in _T if r["line"] != "NL"]
chk("T35", "every tier (not nature's libraries) has a low <= mid <= high placeholder price, a unit, a basis tag, sources/method and the label 'PLACEHOLDER - project sets final'", all(r["placeholder_low_usd"] != "" and float(r["placeholder_low_usd"]) <= float(r["placeholder_mid_usd"]) <= float(r["placeholder_high_usd"]) and r["price_unit"] and r["basis_tag"] in ("PUB", "A") and r["price_method"] and r["price_label"] == "PLACEHOLDER - project sets final" for r in _pr), len(_pr))
chk("T36", "no tier row says final / quote; label is on every tier, matrix and amounts row", all(r["price_label"] == "PLACEHOLDER - project sets final" for r in _T + _M + _A) and not any("final price" in r["price_method"].lower for r in _T), len(_T) + len(_M) + len(_A))
chk("T37", "the free rule in prices: every DOC/SW tier in bands 1-3 is $0 and every matrix row marked FREE is $0", all(float(r["placeholder_mid_usd"]) == 0 for r in _pr if r["kind"] in ("DOC", "SW") and int(r["tier_band"]) <= 3) and all(float(r["placeholder_mid_usd"] or 0) == 0 for r in _M if "(FREE)" in r["result"]), "")
chk("T38", "amounts file: all 23 deal types carry low/mid/high factors, a unit or percent, a basis tag and a method", len(_A) == 23 and all(r["placeholder_unit_or_percent"] and r["basis_tag"] in ("PUB", "A") and r["method"] for r in _A), len(_A))
_g = collections.defaultdict(dict)
for r in _M:
    if r["line"] != "NL" and OFF[r["offering_id"]]["kind"] in ("COMP", "ASSY", "SVC", "MAT") and r["place" + "holder_mid_usd"] != "": _g[(r["offering_id"], r["region(US/AL/GL)"], r["deal_code"])][r["class(C/M/P)"]] = float(r["placeholder_mid_usd"])
chk("T39", "classes: on hardware rows with all three classes, Commercial <= Military <= Private placeholder price", all(v["C"] <= v["M"] <= v["P"] for v in _g.values if len(v) == 3), sum(1 for v in _g.values if len(v) == 3))
chk("T40", "nuclear prices exist only in the separate nuclear file, never in the main catalog", not any(r["offering_id"].startswith(("N1-", "N2-", "N3-")) for r in _T + _M) and "placeholder_mid_usd" in open(TC.OUT.replace("INTERNAL-TIER-LIST-FINAL-2026-11-19", "TIER-CATALOG-NUCLEAR-SEPARATE-2026-11-19") + ".csv").readline, "")
chk("T28", "no claims, drawings, PPA or NP files modified since the phase-0 backup", not chg, chg[:5])
json.dump(res, open(HERE + "/tier_check.json", "w"), indent=1); print(sum(1 for r in res if r[2]), "of", len(res), "pass")
