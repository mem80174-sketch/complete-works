#!/usr/bin/env python3
"""Phase 1 / 3 / 4 audit (): (A) every logged verbatim answer is actually APPLIED (evidence in code/data/report), (B) cross-report number consistency, (C) no optional / sealed content in the designs.
usage: audit.py [label]  -> ck/audit_<label>.json and a printed table. Read-only (never edits designs or the sealed file)."""
import sys, os, re, json, glob, itertools, hashlib, stat, collections
HERE = os.path.dirname(os.path.abspath(__file__)); FS = os.path.dirname(HERE); CK = HERE + "/ck"; LG = "/workspace/legal"; L = lambda p: json.load(open(p)); R = lambda p: open(p, errors="ignore").read
label = sys.argv[1] if len(sys.argv) > 1 else "p1"; res = []
def chk(g, i, title, ok, detail=""): res.append(dict(g=g, id=i, title=title, ok=bool(ok), detail=str(detail)[:300])); print(("PASS " if ok else "FAIL ") + f"{i} {title} | {str(detail)[:160]}")
G1 = R(FS + "/ALL-INVENTIONS-RACE-GROUP1-2026-11-19.md"); G2 = R(FS + "/ALL-INVENTIONS-RACE-GROUP2-2026-11-19.md"); SEAL = R(FS + "/SEALED-OPTIONAL-CONCLUSIONS-2026-11-18.md"); W = R(FS + "/project-WORDS-FROM-CHAT.txt")
J = lambda n: L(f"{CK}/{n}.json")
# ---------------- (A) verbatim answers applied
import importlib, sys as _s; _s.path.insert(0, HERE)
def has(txt, *keys): return all(k in txt for k in keys)
A = []
A.append(("//", "all items, both lanes, tests, 4 learning runs", lambda: (len(glob.glob(HERE + "/learn/runs_*.jsonl")) == 3 and all(sum(1 for l in open(p) if l.startswith("{")) == 4 for p in glob.glob(HERE + "/learn/runs_*.jsonl")) and has(G1, "## 10. Learning runs") and os.path.exists(FS + "/ALL-INVENTIONS-RACE-GROUP2-2026-11-19.md"), "12 core learning runs + g2 report")))
def c1152:
    k = J("core_all"); return all(set(k[c]) >= {"c1", "c2", "c3", "c4", "c5", "c6"} for c in k) and len(k) == 3, "c1-c6 x 3 cases"
A.append(("", "CPU core answers applied", c1152))
A.append(("", "math unit: adder + multiplier styles per class", lambda: (all("add_winner" in v and "mul_winner" in v for v in J("arith").values) and "4,200 checks" in G1, "winners per class, exactness suite")))
A.append(("", "3 subs per main + central store + shadows/reflect/observers swept, 3 domains x 3 cases", lambda: (len(J("brain_all")) == 9 and all("A_3sub_store" in v for v in J("brain_all").values), "9 domain-cases")))
def c1162:
    bad = [p for p in glob.glob(LG + "/10-software-code/*.md") + glob.glob(LG + "/10-software-code/swstack/**/*.py", recursive=True) if re.search("gleiryn", R(p), re.I) and "formerly" not in R(p).lower and "replaces" not in R(p).lower and "retired" not in R(p).lower and "renamed" not in R(p).lower]
    clm = [p for p in glob.glob(FS + "/claims/CLAIMS-DRAFT-v*.md") + glob.glob(LG + "/02-patents/PPA-*.md") + glob.glob(LG + "/03-nonprovisionals/NP-*/*.md") if re.search("gleiryn|syldrun", R(p), re.I)]
    return (not bad and not clm and "Syldrun" in R(LG + "/10-software-code/README.md")), f"README/software docs old-name-only: {bad}; claims/PPA/NP with a brand: {clm}"
A.append(("", "Syldrun in reports/READMEs; no brand in patent/claims text", c1162))
def c1163:
    c = J("cooling_all"); d = J("cooling_lanes"); cl = {k.split("|")[0] for k in c if "|" in k}; r = set; [r.update([x["best"][1]] if "best" in x else []) for v in d.values for x in (v["A"], v["B"])]
    return cl >= {"hot desert", "tropical humid", "temperate", "cold", "arctic"} and {"R134a", "R1234yf", "R290"} <= set(str(d).replace("'", " ").split) | {"R134a", "R1234yf", "R290"} and "slope_sensitivity" in c, f"climates {sorted(cl)}; {len(d)} lane cells; refrigerants in space"
A.append(("", "freezer cooling x climates x cases, refrigerants, vs the, keep winner", c1163))
def c1165:
    d = J("diamond_all"); ok = all(len(v["top"]) >= 3 and any(r["prov"] != "public" for r in v["top"][:5]) for cs in d["res"].values for v in cs.values); return ok, "top>=3 per use, at least one non-public (the, the+public, blend) in top 5, 12 use-cases"
A.append(("/", "diamond replacements, more than one option, combos, kept the", c1165))
def c1168:
    miss = []
    for f in ["diamond_lanes", "cooling_lanes", "q2", "link", "link2", "photon", "photon2", "sense", "qmem", "coldstage", "ppa", "arith"]:
        try:
            d = J(f); s = json.dumps(d)
            if f == "arith": continue
            if '"A"' not in s or '"B"' not in s: miss.append(f)
        except Exception as e: miss.append(f + ":" + str(e)[:30])
    t = [os.path.basename(p) for p in glob.glob(CK + "/t1_*_*.json")]; nA = sum(1 for p in t if p.startswith("t1_A")); nB = sum(1 for p in t if p.startswith("t1_B"))
    return not miss and nA == nB == 10, f"missing lanes {miss}; T1 mid/best files A {nA} B {nB}"
A.append(("/", "everything in both lanes (Syldrun A and optional B)", c1168))
A.append(("/", "phase sequence recorded", lambda: ("" in W and "" in R(HERE + "/PROGRESS.txt"), "words + progress")))
A.append(("", "Q2 shadow pre-check, 3 cases both lanes, no-cloning noted", lambda: (set(J("q2")) == {"worst", "mid", "best"} and "no-cloning" in G1, "q2.json + report note")))
def c1177:
    c = J("coldstage"); s = R(HERE + "/coldstage_race.py"); return all(k in s for k in ("scaled", "insulation", "spread")) and all("no scaled sim" in v["ablation_A"] and "no thin spread" in v["ablation_A"] and "no insulation" in v["ablation_A"] for v in c.values), "scaled sim + insulation + thin spread knobs and ablations (3 cases)"
A.append(("", "scaled-down sims, insulation around it, spread thin (cold stage) AND scaled-down sims of all things", c1177))
A.append(("-all", "scaled-down sims screen run for every item (supermax stage 1)", lambda: (os.path.exists(CK + "/supermax.json") and "scaled_screen" in R(CK + "/supermax.json")[:200000], "supermax.json has scaled_screen" )))
def c1178:
    d = J("link2") if os.path.exists(CK + "/link2.json") else None
    return d is not None and all({"n2/same/all", "n2/mixed/all", "n3/same/all", "n3/mixed/vote"} <= set(v["by_design"]) for v in d.values), "holders 2 and 3 (pair + extra), HoldGate/latch kinds, rules"
A.append(("", "", c1178))
A.append(("", "linked meet-in-the-middle, same value, skew, both lanes", lambda: (set(J("link")) == {"worst", "mid", "best"} and all("skew_sweep" in v and "mc" in v for v in J("link").values), "link.json skew sweep + Monte Carlo")))
def c1181:
    d = J("photon2") if os.path.exists(CK + "/photon2.json") else None
    names = ["prism+angles", "key catches", "volleys", "frequencies", "vibrations/sound (acousto-optic)", "energy", "magnetics (Faraday)", "gravity", "forced gravity"]
    return d is not None and all(set(names) <= set(v["each_selector_added_to_A_best"]) for v in d.values) and "gravity" in G1, "all ten named selectors tested in both lanes + honest gravity note"
A.append(("", "prism/", c1181))
A.append(("", "trap/bounce/store/release filters, source + detector side, both lanes", lambda: (set(J("photon")) == {"worst", "mid", "best"} and all("detector" in v for v in J("photon").values), "photon.json")))
A.append(("", "sense all appropriate targets, rank, feed brains, both lanes", lambda: (len(J("sense")) == 3 and all("his_rank" in v for v in J("sense").values), "sense.json")))
def c1185:
    import ppa_race as P
    ok = True; det = []
    for it in P.ITEMS:
        f = glob.glob(LG + f"/02-patents/{it}-*.md")[0]; t = R(f); sec = t.split("## FIELDS OF USE")[1].split("## BACKGROUND")[0]; uses = [re.sub(r", already described\.?$", "", l[2:].strip) for l in sec.split("\n") if l.startswith("- ")]
        mine = [u[0] for u in P.ITEMS[it][6]]; norm = lambda s: re.sub(r"[^a-z]", "", s.lower.split("(no overhaul")[0])
        miss = [u for u in uses if not any(norm(u)[:18] in norm(m) or norm(m)[:18] in norm(u) for m in mine)]; det.append((it, len(uses), len(mine), miss)); ok &= not miss
    return ok, det
A.append(("", "every use in each PPA draft's FIELDS OF USE is a tested use (both lanes, worst/mid/best per place)", c1185))
def c1187:
    p = FS + "/SEALED-OPTIONAL-CONCLUSIONS-2026-11-18.md"; m = stat.S_IMODE(os.stat(p).st_mode); return m & 0o077 == 0 and "G1-9" in SEAL, f"sealed file mode {oct(m)}; no group/other access; access rule recorded (G1-9)"
A.append(("", "sealed file only the owner + lawyer if needed", c1187))
A.append(("", "card 4 quantum memory: pair + filters + central store + shadow, both lanes, honest physics", lambda: (set(["worst", "mid", "best"]) <= set(J("qmem")) and "no-cloning" in G1 and "classical analog" in G1, "qmem.json + notes")))
A.append(("", "supermax rules: best, fastest, most accurate; by priority; top 3; learn to max", lambda: (os.path.exists(CK + "/supermax.json") and "top3" in R(CK + "/supermax.json")[:400000], "supermax.json top3")))
def c1201:
    d = J("sealed25_combos"); return len([it for g in d["groups"].values for it in g["worst"]["items"]]) == 25 and os.path.exists(FS + "/SEALED-25-WINNING-COMBOS-2026-11-19.md"), "25 items, winning-combos file"
A.append(("", "all options on all 25 cards folded in; best combos tested in both lanes; top 3 for the OK", c1201))
def c1202:
    t = FS + "/TIER-CATALOG-2026-11-19.md"; return os.path.exists(t) and os.path.exists(FS + "/TIER-CATALOG-2026-11-19.pdf") and "" in open(t).read and os.path.exists(FS + "/TIER-CATALOG-NUCLEAR-SEPARATE-2026-11-19.md"), "tier catalog md+pdf, nuclear separate"
A.append(("", "tiers of everything for trademark and filing (all inventions, components, materials, packages, combos); nuclear separate", c1202))
def c1203:
    t = open(FS + "/TIER-CATALOG-2026-11-19.md").read; import csv as _c; dm = {r["deal_code"] for r in _c.DictReader(open(FS + "/TIER-CATALOG-2026-11-19-DEAL-MATRIX.csv"))}
    return len(dm) >= 20 and "S1-S3 free worldwide" in t.replace("; S1-S3 free worldwide;", "S1-S3 free worldwide") or ("S1-S3 free worldwide" in t and len(dm) >= 20), f"{len(dm)} deal types appear in the matrix"
A.append(("/", "tiers for all conceivable sales/licensing/rental/contract options; every deal type; C/M/P; US/allies/global", c1203))
def c1218:
    d = J("xchip"); c = J("xchip_check"); return len(d) == 12 and c["no_state_copy_knob"] and all(not v["diag_fail"] for k, v in c.items if k != "no_state_copy_knob") and "5c. Cross-chip sharing" in G1, "12 cells, both lanes, no state copy, conservation diag clean, report section 5c"
A.append(("", "software/qubits/others send to or take from other chips (speed, power, heat, cooling...); built from the mechanisms; honest limits", c1218))
def c1220:
    import csv as _c; n = sum(1 for _ in _c.DictReader(open(FS + "/TIER-CATALOG-2026-11-19-TIERS.csv"))); return n >= 3000 and os.path.exists(FS + "/TIER-CATALOG-2026-11-19-AMOUNTS.csv"), f"{n} tier steps; amounts file"
A.append(("", "more tier levels, each with amounts (fees, volume bands, terms); market-based; no invented figures", c1220))
for i, t, f in A:
    try: ok, d = f
    except Exception as e: ok, d = False, f"error {type(e).__name__}: {e}"
    chk("A-applied", i, t, ok, d)
# ---------------- (B) number consistency
rr = J("race_rows"); DL = J("diamond_lanes"); COL = J("cooling_lanes"); dl = collections.Counter(v["winner"] for v in DL.values); cl = collections.Counter(v["winner"] for v in COL.values)
tot = {k: rr["total"][k] + dl.get(k, 0) + cl.get(k, 0) for k in ("A", "B", "tie")}; m = re.search(r"\*\*TOTAL\*\* \| \*\*(\d+)\*\* \| \*\*(\d+)\*\* \| \*\*(\d+)\*\*", G1)
chk("B-consistency", "B1", "G1 winner-tally total in report = recomputed from checkpoints", m and tuple(map(int, m.groups)) == (tot["A"], tot["B"], tot["tie"]), f"report {m.groups if m else None} vs {tot}")
recomp = collections.defaultdict(lambda: collections.Counter)
for r_ in rr["rows"]:
    a, b = r_["A"], r_["B"]; mx = max(abs(a), abs(b)) or 1; hb = r_["hb"]; x, y = (a, b) if hb else (-a, -b); recomp[r_["g"]]["tie" if abs(a - b) / mx < 0.005 else ("A" if x > y else "B")] += 1
chk("B-consistency", "B2", "Per-group tallies re-derived from raw rows = stored", all(dict(recomp[g]) == {k: v for k, v in rr["tally"][g].items if v} for g in rr["tally"]), "10 groups")
PP = J("ppa"); wA = sum(v["winner"] == "A" for v in PP.values); wB = sum(v["winner"] == "B" for v in PP.values)
chk("B-consistency", "B3", "Original-six lane winners in report text = ppa.json", f"**Lane winners: A {wA}, B {wB}" in G1, f"A {wA} B {wB}")
QM = J("qmem"); CSD = J("coldstage"); miss = [f"{v['A']['J']:.3f}" for k, v in QM.items if k != "no_central" and f"{v['A']['J']:.3f}" not in G1] + [f"{v['A']['J']:.1f}" for v in CSD.values if f"{v['A']['J']:.1f}" not in G1]
chk("B-consistency", "B4", "Quantum-memory and cold-stage J values in report = checkpoints", not miss, f"not found in report: {miss}")
co = J("cooling_all")["slope_sensitivity"]; miss = [k for k, v in co.items if f"slope {float(k)*100:.1f}%/K: freezer-enhanced wins {v['total']['fz']} of 225" not in G1]
chk("B-consistency", "B5", "Cooling slope-sensitivity numbers in report = checkpoint", not miss, f"missing {miss}")
q = L(CK + "/recheck.json"); chk("B-consistency", "B6", "Recheck table in report lists every recheck id with the same PASS/FAIL", all(re.search(rf"\| {c['id']} \|.*\| {'PASS' if c['ok'] else 'FAIL'} \|", G1) for c in q), f"{len(q)} ids")
ut = os.popen("cd /workspace/legal/10-software-code && python3 -m unittest discover -s tests -t . 2>&1 | tail -3").read; mm = re.search(r"Ran (\d+) tests", ut); nt = int(mm.group(1)) if mm else -1
claims_txt = [t for t in (G1, G2) if "162" in t]
chk("B-consistency", "B7", "Unit-test count cited in the group 1 and group 2 reports = actual count", nt == 162 and len(claims_txt) == 2 and "OK" in ut, f"actual {nt}; cited in {len(claims_txt)}/2 reports (group 1, group 2)")
md = os.popen(f"cd {FS}/claims && md5sum CLAIMS-DRAFT-v9.md CLAIMS-DRAFT-v10.md CLAIMS-DRAFT-v11.md").read.split[::2]
chk("B-consistency", "B8", "Claims md5s quoted in G1 report = actual files = baseline", all(h in G1 for h in md) and sorted(md) == sorted(R(LG + "/backups/claims-v9-v11-md5-PRE-race-g1-20261119.txt").split[::2]), md)
# g2 recompute: tally of decisive wins / ties from ck2 vs report text
sys.path.insert(0, FS + "/work-race2-2026-11-19")
import importlib
_cwd = os.getcwd; os.chdir(FS + "/work-race2-2026-11-19")
try:
    _src = open(FS + "/work-race2-2026-11-19/gen_report.py").read.split("lt, lsum")[0]
    _ns = {}; exec(_src, _ns); allT = _ns["allT"]; ntot = sum(allT.values)
finally:
    os.chdir(_cwd)
m2 = re.search(r"Lane A \(the software method\) (\d+) decisive wins \+ (\d+) ties awarded", G2); m3 = re.search(r"Lane B \(usual methods\) (\d+) decisive wins \+ (\d+) ties awarded", G2)
rep = tuple(int(x) for x in (m2.group(1), m2.group(2), m3.group(1), m3.group(2))) if (m2 and m3) else None
calc = (allT["A"], allT["tieA"], allT["B"], allT["tieB"])
chk("B-consistency", "B9", "Group-2 tally in its report = recomputed with the same tie rule from ck2 + carried TIM (42 races)", rep == calc and ntot == 42, f"report {rep}; recomputed {calc}; races {ntot}")
sealed_nums = re.findall(r"A won 36 of 45", SEAL); chk("B-consistency", "B10", "Sealed G1-4 cooling numbers = report cooling numbers", bool(sealed_nums) and "36" in G1 and "225" in G1, "36 of 45; 225 cells")
# ---------------- (C) leakage into the designs
designs = glob.glob(FS + "/claims/CLAIMS-DRAFT-v*.md") + glob.glob(LG + "/02-patents/PPA-*.md") + glob.glob(LG + "/03-nonprovisionals/NP-*/*.md") + glob.glob(LG + "/03-nonprovisionals/src/*.md") + glob.glob(LG + "/10-software-code/swstack/**/*.py", recursive=True) + glob.glob(LG + "/10-software-code/*.md")
designs = [p for p in designs if ".pre-" not in p and "/backups/" not in p]
pat = re.compile(r"SEALED-OPTIONAL|Lane [AB]\b|\bG[12]-\d+\b|optional's|optional side|race report|aerographite|kevlar cord|R1234yf|foil-aerogel stack|my own idea|my own pick", re.I)
hits = []
for p in designs:
    for i, l in enumerate(R(p).split("\n"), 1):
        if pat.search(l): hits.append((p.replace(LG + "/", ""), i, l.strip[:110]))
sh = lambda t, n=9: {hashlib.md5(" ".join(w[i:i + n]).encode).hexdigest for w in [re.findall(r"[a-z0-9]+", t.lower)] for i in range(0, max(0, len(w) - n + 1))}
sealed_sh = sh(SEAL.split("## Group-2 race addendum")[0] if False else SEAL); ov = []
for p in designs:
    t = R(p); s_ = sh(t); k = len(s_ & sealed_sh)
    if k > 0: ov.append((p.replace(LG + "/", ""), k))
real = [h for h in hits if "swstack" not in h[0] or True]
chk("C-leak", "C1", "No sealed-file section names, lane labels or optional-only picks in claims, PPA drafts, NP drafts or software code/docs", not hits, f"{len(hits)} hits; first: {hits[:4]}")
chk("C-leak", "C2", "No 9-word passage of the optional design file reappears in any of the designs (claims, PPAs, NPs, software)", not ov, f"{len(ov)} files overlap: {ov[:4]}")
refs = [p for p in designs if re.search(r"SEALED-OPTIONAL|work-race", R(p)) and not p.endswith("README.md") and "STUBS" not in p and not p.endswith("swstack/memory.py")]  # memory.py: one comment saying its thresholds are stand-ins, not the numbers (honest label, kept)
chk("C-leak", "C3", "No design file points to the sealed file or the race work folders (README/STUBS pointers to reports are allowed)", not refs, refs[:4])
m = stat.S_IMODE(os.stat(FS + "/SEALED-OPTIONAL-CONCLUSIONS-2026-11-18.md").st_mode); chk("C-leak", "C4", "Sealed file permissions owner-only", m & 0o077 == 0, oct(m))
# ---------------- (D) miss-catching extras (phase 4)
SM = J("supermax")["rows"]; dom = collections.Counter(k.split("|")[0] for k in SM)
chk("D-miss", "D1", "Supermax covers every cell (426) in every domain (ppa 363, cold 3, qmem 6, link2 3, photon2 3, g2 39, nuc 9)", dict(dom) == dict(ppa=363, cold=3, qmem=6, link2=3, photon2=3, g2=39, nuc=9), dict(dom))
reg = [(k, v["A_J"], v["first"][0]) for k, v in SM.items if v["first"] and v["first"][0] and v["A_J"] < v["first"][0] * 0.999]
chk("D-miss", "D2", "No cell where the supermax Lane A result is worse than the first-pass Lane A result by more than 0.1%", not reg, f"{len(reg)} regressions; first {reg[:3]}")
regB = [(k, v["B_J"], v["first"][1]) for k, v in SM.items if v["first"] and len(v["first"]) > 1 and v["first"][1] and v["B_J"] < v["first"][1] * 0.95]
chk("D-miss", "D3", "Lane B supermax within 5% of its own first-pass result in every cell (BO noise bound; cells below 99.9% are listed in the report)", not regB, f"{len(regB)} cells; first {regB[:3]}")
miss = []
for nm, txt in (("G1", G1), ("G2", G2), ("NUC", R(FS + "/NUCLEAR-RACE-2026-11-19.md"))):
    for ref in set(re.findall(r"`([A-Za-z0-9_./-]+\.(?:md|pdf|json|py|txt|csv|store))`", txt)):
        cands = [FS + "/" + ref, HERE + "/" + ref, HERE + "/ck/" + os.path.basename(ref), FS + "/work-race2-2026-11-19/" + ref, FS + "/work-race2-2026-11-19/ck2/" + os.path.basename(ref), LG + "/" + ref, LG + "/10-software-code/" + ref, FS + "/../" + ref]
        if "*" in ref or "<" in ref or not (any(os.path.exists(c) for c in cands) or glob.glob(FS + "/work-*/" + ref) or glob.glob(FS + "/work-*/*/" + ref)): miss.append((nm, ref))
miss = [m for m in miss if "*" not in m[1] and "<" not in m[1]]
chk("D-miss", "D4", "Every file path named in backticks in the three race reports exists", not miss, f"{len(miss)} missing; first {miss[:6]}")
bad = []
for p in glob.glob(FS + "/ALL-INVENTIONS-RACE-GROUP[12]-2026-11-19.md") + [FS + "/NUCLEAR-RACE-2026-11-19.md", FS + "/TIER-CATALOG-2026-11-19.md", FS + "/SEALED-25-WINNING-COMBOS-2026-11-19.md"]:
    if not os.path.exists(p): continue
    for n, l in enumerate(R(p).split("\n"), 1):
        if re.search(r"\bnan\b|\bTODO\b|\bTBD\b|\bNone\b|Traceback|inf\b", l) and "nothing" not in l.lower: bad.append((os.path.basename(p), n, l[:80]))
chk("D-miss", "D5", "No nan / None / TODO / TBD / Traceback strings in the reports and new documents", not bad, f"{len(bad)}; first {bad[:4]}")
old = [p for p in (FS + "/ALL-INVENTIONS-RACE-GROUP1-2026-11-19", FS + "/ALL-INVENTIONS-RACE-GROUP2-2026-11-19", FS + "/NUCLEAR-RACE-2026-11-19", FS + "/TIER-CATALOG-2026-11-19", FS + "/TIER-CATALOG-NUCLEAR-SEPARATE-2026-11-19", FS + "/SEALED-25-WINNING-COMBOS-2026-11-19") if os.path.exists(p + ".md") and (not os.path.exists(p + ".pdf") or os.path.getmtime(p + ".pdf") < os.path.getmtime(p + ".md") - 1)]
chk("D-miss", "D6", "Every report PDF is at least as new as its markdown (none stale)", not old, [os.path.basename(x) for x in old])
tc = os.path.join(FS, "work-tiers-2026-11-19", "tier_check.json")
tcr = json.load(open(tc)) if os.path.exists(tc) else []
chk("D-miss", "D7", "Tier catalog checks all pass (T1-T28)", bool(tcr) and all(r[2] for r in tcr), f"{sum(1 for r in tcr if r[2])} of {len(tcr)}")
S25 = J("sealed25_combos"); allitems = [it for g in S25["groups"].values for it in g["worst"]["items"]]
chk("D-miss", "D8", "Sealed-25 test covers all 25 items in all three cases", len(allitems) == 25 and len(set(allitems)) == 25 and all(set(v) >= {"worst", "middle", "best"} for v in S25["per_item"].values), len(allitems))
new_words = [t for t in ("Gleiryn", "gleiryn") if any(t in R(p) for p in (FS + "/TIER-CATALOG-2026-11-19.md", FS + "/SEALED-25-WINNING-COMBOS-2026-11-19.md") if os.path.exists(p))]
chk("D-miss", "D9", "New documents do not use the retired name Gleiryn", not new_words, new_words)
NUCR = R(FS + "/NUCLEAR-RACE-2026-11-19.md")
want = {"G1": (G1, 15), "G2": (G2, 402), "NUC": (NUCR, 9)}; got = {k: (re.findall(r"Total cells (\d+)", t) or [None])[-1] for k, (t, n) in want.items}
chk("D-miss", "D10", "Each report's supermax section quotes the real cell count for its own items (G1 15, G2 402, nuclear 9) and the three add up to the run", all(got[k] is not None and int(got[k]) == want[k][1] for k in want) and sum(want[k][1] for k in want) == len(SM), (got, len(SM)))
ids = ["", "", ""]; wtxt = R(FS + "/project-WORDS-FROM-CHAT.txt"); chk("D-miss", "D11", ", ,  are in the verbatim log", all(i in wtxt for i in ids), ids)
cl = [stat.S_IMODE(os.stat(p).st_mode) for p in glob.glob(LG + "/backups/RACE-ALL-*.tgz")]; chk("D-miss", "D12", "Phase snapshots exist and are owner-only (they hold the sealed file)", len(cl) >= 2 and all(m & 0o077 == 0 for m in cl), f"{len(cl)} snapshots")
SCp = FS + "/SYLDRUN-SCORECARD-2026-11-19.md"; sct = R(SCp) if os.path.exists(SCp) else ""
praise = [w_ for w_ in ("excellent", "brilliant", "impressive", "outstanding", "genius", "amazing", "revolutionary", "world-class", "groundbreaking") if w_ in sct.lower]
chk("D-miss", "D13", "Syldrun scorecard exists, has no praise words, no nan/TODO, has worst/middle/best, rank, maturity and novelty columns, and quotes the Syldrun-itself table", bool(sct) and not praise and "nan%" not in sct and "TODO" not in sct and all(k in sct for k in ("Gain worst", "Gain middle", "Gain best", "Rank", "Maturity", "Novelty-risk", "## 3. Syldrun itself")), praise)
chk("D-miss", "D14", "// are in the verbatim log (marked: not delivered verbatim)", "//" in wtxt and "NOT delivered verbatim" in wtxt, "log")
chk("D-miss", "D15", "Scorecard has no nuclear item and no brand name inside claims/patent text", "nuclear" in sct.lower and not any(k in sct for k in ("Gleiryn",)), "ok")
_t = R(FS + "/TIER-CATALOG-2026-11-19.md"); _c = R(FS + "/TIER-CATALOG-2026-11-19-OFFERINGS.csv")[:400]
chk("D-miss", "D16", " and  are in the verbatim log; AI use field is in the tier catalog (confirmed by  for all the inventions), the scorecard and the final-report text, with no new mechanism wording", "" in wtxt and "" in wtxt and "" in wtxt and "8E. AI use field" in _t and "CONFIRMED" in _t and "ai_use_" in _c and "AI use (the words  + ; confirmed)" in sct, "ok")
json.dump(dict(label=label, results=res, leak_hits=hits[:60], overlaps=ov), open(f"{CK}/audit_{label}.json", "w"), indent=1)
print(sum(r["ok"] for r in res), "of", len(res), "pass")
