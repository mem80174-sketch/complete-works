#!/usr/bin/env python3
"""Simple-name + ID + 0-10 grade scorecards for EVERY item in all four catalogs (project , ). 10 = best. HONEST rule: no stand-in-model item can reach 10; grades are capped by evidence (see GRADE KEY in each file).
Grade = strength (from the modelled gain, rung, or measured rate) limited by an evidence cap: measured on real text 8, first-order physics sim 7, screen only 6, rubric / concept 4-5, documentation 3. Items flagged for the lawyer are listed with no grade."""
import csv, re, os, sys, json, datetime, collections
W = "/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20"; os.chdir(W)
sys.path.insert(0, "/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-final-2026-11-19/tiers"); import tier_data as T
NUC = "/workspace/legal/nuclear-private/step4-nuclear-2026-11-20"; TSD = "/workspace/legal/trade-secrets-private"
LN = {l["code"]: l["name"].split(" (")[0].split(":")[0] for l in T.LINES}
NEWLN = dict(POCKET='Pockets of gas / fluid (substance per use)', RELTX='Free religious texts (content source)', LANG='Languages / scripts / codes / signals', BAIT='Bait / demo (public-only, after filing)', OPEN='Open-problem coupling', OPENFLAG='Prior-art caution (not built)', PS='Auto pre-stage into the endless', DEP='Deep layered endless', EXP='Expel paths (separate channels)', MC='Multiple separate endless cores', ENC='Per-item refreshed encasing / force-move', MAG='Counters with an attracting mark', CK='Compute power as a dynamic knob', KS='Human killswitch + layered kill', FIL='Per-entry filter layers', SG='Self-naming / numbering / grading', GM='Decoy games and puzzles', SHIP='Stacked nature-shape ship')
LN.update(NEWLN)
FILES = {"FULL": (W + "/TIER-CATALOG-FULL-STEP4B-2026-11-20", W, "Main run: all lines except Syldrun, nuclear and trade secrets"), "SYLDRUN": (W + "/TIER-CATALOG-SYLDRUN-2026-11-20", W, "Syldrun"), "NUCLEAR": (NUC + "/TIER-CATALOG-NUCLEAR-PRIVATE-2026-11-20", NUC, "Nuclear (PRIVATE, conceptual)"), "TRADE-SECRETS": (TSD + "/TIER-CATALOG-TRADE-SECRETS-PRIVATE-2026-11-20", TSD, "Trade secrets (PRIVATE)")}
now = datetime.datetime.now.strftime("%Y-%m-%d %H:%M (America/Los_Angeles)")
def cl(x, lo=0, hi=10): return max(lo, min(hi, x))
def pn(s): return [float(x) for x in re.findall(r"-?\d+\.?\d*", s)]
def grade(r):
    m = r["metrics"] or ""; b = int(float(r["band"] or 5)); kind = r["kind"]; line = r["line"]
    if line.startswith("DM-"): return None, "demo tier: a decision for the owner, not graded"
    if m.startswith("good w/m/b"):
        t3 = [float(x) for x in re.findall(r"(\d+)%", m)]; mid = t3[1] if len(t3) > 1 else 0
        return round(cl(min(mid / 100 * 6.5, 6))), f"good figure {t3[0]:.0f} / {t3[1]:.0f} / {t3[2]:.0f}% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement"
    if m.startswith("flagged:"): return None, "flagged (prior-art caution or lawyer), not graded"
    if m.startswith("open-problem:"):
        v = re.findall(r"-?\d+\.\d+", m); mid = float(v[1]) if len(v) > 1 else 0
        cap = 5 if m.startswith("open-problem: WORTH IT") else 4 if "SMALL" in m else 2
        return round(cl(min(mid * 6, cap))), f"open problem (not the invention); the coupling: {m.split(';')[0][14:]}; capped at {cap} (assumed coupling factors, stand-in model)"
    if m.startswith("games:"):
        return (6 if "real value" in m else 4 if "generic" in m else 2), "decoy value: " + m[6:].strip + " (measured or stand-in effort ratio, see the games report)"
    if m.startswith("status"):
        st = m.split[1] if len(m.split) > 1 else "OK"; f = dict(OK=1.0, LAB=.85, PROJ=.7, CONCEPT=.5).get(st, .9)
        if kind == "DOC": return 3, f"guide / documentation, no performance claim (rung {b} of 10)"
        g = b * .9 * f * (.85 if kind in ("IP", "NDA") else 1.0); cap = 7
        return round(cl(min(g, cap + 1 if st == "OK" and b >= 9 else cap))), f"performance rung {b} of 10, status {st} ({'built to sim' if st=='OK' else 'needs lab proof' if st=='LAB' else 'projection' if st=='PROJ' else 'idea only'}); capped because every figure is a stand-in model"
    if m.startswith("worst:"):
        ps = pn(m); pairs = [(ps[i], ps[i + 1]) for i in range(0, len(ps) - 1, 2)][:3]; gains = [(h / p - 1) if p > 0 else 0 for p, h in pairs]; g = sum(gains) / 3
        S = 1 if g < .005 else 3 if g < .03 else 5 if g < .10 else 6.5 if g < .30 else 8 if g < .80 else 9
        if gains[0] <= .001: S -= .5
        if b <= 4: return min(round(S), 4), f"public practice / guide level (rung {b}): the gain needs the enablers; the gain vs best public in worst / mid / best = " + " / ".join(f"{x*100:+.0f}%" for x in gains)
        return round(cl(min(S, 7))), "the gain vs best public in worst / mid / best = " + " / ".join(f"{x*100:+.0f}%" for x in gains) + "; capped at 7 (first-order conceptual model)"
    if "the materials save 0%" in m: return 1, "the materials save 0% against the best public ones in this model"
    if m.startswith("mid the stack"):
        w = pn(m); wkg = w[1] if len(w) > 1 else 0; mass = w[0]; S = 7 if wkg >= 40 else 6 if wkg >= 20 else 5 if wkg >= 9 else 3 if wkg >= 4 else 2
        if mass > 20000: S -= 1
        return min(S, 6), f"{mass:,.0f} kg at {wkg:.0f} W/kg (mid); conceptual only, small sizes optimistic by 30-40% against public anchors, large sizes are extrapolations"
    if m.startswith("outside-energy cut"):
        v = pn(m.split("mid")[0] if "mid" in m else m); t3 = [float(x) for x in re.findall(r"(\d+\.?\d*)%", m)]; mid = t3[1] if len(t3) > 1 else (t3[0] if t3 else 0)
        return round(cl(min(mid / 6, 7))), f"cuts outside-energy by {mid:.0f}% in the mid case (worst / best {t3[0]:.0f}% / {t3[-1]:.0f}%); first-order model"
    if m.startswith("score") and "verdict" in m:
        sc = pn(m)[0]; trails = "TRAILS" in m; g = 3 if trails else min(7, 3 + 4 * min(1, math.log10(sc + 1) / 1.3)) if (math := __import__("math")) else 3
        return round(g), f"score {sc:g}; {'trails' if trails else 'beats'} the strongest public design in this case; first-order model"
    if m.startswith("screen mid"):
        x = pn(m)[0]; return round(cl(min(x * 13, 6))), f"quick screen only (mid score {x:.2f}); needs its own simulation before anyone should rely on it"
    if m.startswith("ext catch"):
        t = re.findall(r"(\d+\.?\d*)%", m); e = [float(x) for x in t[:3]]; fp = [float(x) for x in t[6:9]] if len(t) >= 9 else [2.0, 2.0, 2.0]
        return round(cl(min(e[1] / 10 - (.5 if fp[1] > 2.5 else 0), 7))), f"catch (extended attack set) {e[0]:.0f} / {e[1]:.0f} / {e[2]:.0f}% worst / mid / best, false alarms {fp[1]:.1f}% (mid); capped at 7 because the full-stack figure rests on stand-in attacker parameters (content-only is measured on real text)"
    if m.startswith("adaptive-swarm"):
        t = [float(x) for x in re.findall(r"(\d+)%", m)]; mid = t[1] if len(t) > 3 else (t[0] if t else 0); b1 = t[4] if len(t) > 4 else mid
        return round(cl(min(mid / 12, 6))), f"catch of an adaptive bot swarm at 1,000 bots {t[0]:.0f} / {t[1]:.0f} / {t[2]:.0f}% (worst / mid / best); stand-in swarm model, worst-case swarms mostly get through"
    if m.startswith("mid ") and "kg" in m: return 4, "mass-trade result for the stacked ship; assumption-driven value weights"
    if "rubric" in (r["flag"] or ""): return 4, "difficulty rubric, not a measurement"
    return round(cl(b * .6, 0, 6)), f"ladder position {b} of 10 only: no separate measured metric for this item, so the grade is held at or below 6"
def process(cat, path, dirpath, title):
    R = list(csv.DictReader(open(path + ".csv"))); out = []; cnt = collections.Counter
    for r in R:
        cnt[(r["line"], r["rung"])] += 1; iid = f"{cat}-{r['line']}-{r['rung']}" + (f"-{cnt[(r['line'], r['rung'])]}" if cnt[(r['line'], r['rung'])] > 1 else "")
        g, why = grade(r); base = LN.get(r["line"].split(":")[0], r["line"]); nm = r["name"].strip; plain = (nm if len(nm) > 20 else base + ": " + nm)[:110]
        r2 = dict(r); r2.update(item_id=iid, plain_name=plain, grade=("" if g is None else g), grade_why=why); out.append(r2)
    cols = ["item_id", "plain_name", "grade", "grade_why"] + list(R[0].keys)
    with open(path + "-GRADED.csv", "w", newline="") as f: w = csv.DictWriter(f, fieldnames=cols); w.writeheader; w.writerows(out)
    os.chmod(path + "-GRADED.csv", 0o600); return out
KEY = ["## Grade key (10 = best)", "", "| Grade | Meaning |", "|---|---|", "| 9-10 | not used: nothing built on stand-in models earns this |", "| 7-8 | strong in the model AND measured or well-supported (rare here) |", "| 5-6 | good in the model, but first-order or screen-level |", "| 3-4 | small gain, public-practice level, or a rubric / projection |", "| 1-2 | no gain over the best public, or idea only |", "| none | flagged for the lawyer: not modelled, so not graded |", ""]
def card(cat, out, title, extra=None):
    L = [f"# SCORECARD: {title}, {now}", "", "project  / : simple name, ID number and a 0-10 grade (10 best) for every item, with one honest line on why. " + ("**PRIVATE. Stays only in /workspace/legal/nuclear-private/.**" if cat == "NUCLEAR" else "**PRIVATE (trade secrets): stays in /workspace/legal/trade-secrets-private/.**" if cat == "TRADE-SECRETS" else ""), ""] + KEY
    gs = [int(r["grade"]) for r in out if r["grade"] != ""]; L += [f"Items: {len(out)}; graded: {len(gs)}; mean grade {sum(gs)/max(len(gs),1):.1f}; distribution: " + ", ".join(f"{k}: {v}" for k, v in sorted(collections.Counter(gs).items)), ""]
    if extra: L += extra
    cur = None
    for r in out:
        ln = r["line"]
        if ln != cur: cur = ln; L += ["", f"## {LN.get(ln.split(':')[0], ln)}  ({ln})", "", "| ID | Plain name | Grade | Why |", "|---|---|---|---|"]
        L.append(f"| {r['item_id']} | {r['plain_name'].replace('|', '/')} | {r['grade'] if r['grade'] != '' else 'n/a'} | {r['grade_why'].replace('|', '/')} |")
    dirpath = FILES[cat][1]; open(dirpath + f"/SCORECARD-{cat}-2026-11-20.md", "w").write("\n".join(L)); os.chmod(dirpath + f"/SCORECARD-{cat}-2026-11-20.md", 0o600)
if __name__ == "__main__":
    allout = {}
    for cat, (path, d, title) in FILES.items: allout[cat] = process(cat, path, d, title)
    # nuclear extras
    NJ = json.load(open(NUC + "/cross_nuclear.json")); NR = json.load(open(NUC + "/cross_nuclear_reverse.json"))["reverse"]; SC = json.load(open(NUC + "/ck/nuclear_scale.json"))
    X = ["", "## Plain names for the six nuclear ideas", "", "| ID | Plain name | What it is, in plain words |", "|---|---|---|", "| N1 | Plant steam makes cooling | use spare site steam to run chillers that cool a data centre |", "| N2 | Ice / heat bank | store cold or heat to ride through demand peaks |", "| N3 | Sensors that speak only on change | fibre sensing that stays quiet until something moves (advisory, not safety) |", "| N4 | Turn leftover heat into power | extra power from site heat |", "| N5 | Lighter shielding trade-offs | trading shield mass against protection with generic materials |", "| N6 | Wall heat-load margin | how much heat a wall can take (generic) |", "| SZ | Size / weight classes | how small and light a nuclear power system could go, 1 kW to 10 MW, conceptual |", "| NX | Cross pairings | the inventions applied to nuclear items, and nuclear items applied to the |", "| LN | Learning layer | whether a learning observer improves balance-of-plant tuning |", ""]
    nx = []; k = 0
    for r in NJ["pairs"] + NR:
        if not r["plausible"]: continue
        k += 1; g = round(cl(min(r["mid"] * 13, 6))); nx.append(dict(item_id=f"NUCLEAR-NX-{k:02d}", plain_name=f"{r['item_name']} applied to {r['target_name']}", grade=g, grade_why=f"quick screen only (mid score {r['mid']:.2f}, robust {r['robust']*100:.0f}% under noise); needs its own sim", line="NX", rung="screen"))
    nx.append(dict(item_id="NUCLEAR-LN-01", plain_name="Learning observer on balance-of-plant dispatch", grade=2, grade_why="nothing to tune in the conceptual plant; no gain in speed or energy", line="LN", rung="model"))
    for g_ in ("reactor core design and control", "fuel and enrichment", "weapons-relevant materials and effects", "specific shield design", "safety and protection systems", "thermal-propulsion engine design"): nx.append(dict(item_id="NUCLEAR-FLAG-" + g_[:8].replace(" ", "-"), plain_name=g_, grade="", grade_why="FLAGGED FOR LAWYER / LICENSED PEOPLE: not modelled, so not graded", line="FLAG", rung="flag"))
    extra_out = allout["NUCLEAR"] + nx; card("NUCLEAR", extra_out, "NUCLEAR (private, conceptual)", X)
    card("FULL", allout["FULL"], "MAIN RUN (all lines except Syldrun, nuclear and trade secrets)"); card("SYLDRUN", allout["SYLDRUN"], "SYLDRUN"); card("TRADE-SECRETS", allout["TRADE-SECRETS"], "TRADE SECRETS (private)")
    print({c: len(v) for c, v in allout.items}, len(nx))
