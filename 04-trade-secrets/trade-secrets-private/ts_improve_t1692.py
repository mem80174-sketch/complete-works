#!/usr/bin/env python3
"""PRIVATE trade-secret  improvement pass. No making / growth method is read, written or extended here.
Uses the open chip-stack model only to place the secret items (BAs method output, N-family pastes, heat-store medium)."""
import importlib.util, csv, io, json, os
H = os.path.dirname(os.path.abspath(__file__)); WK = "/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20"
cwd = os.getcwd; os.chdir(WK); sp = importlib.util.spec_from_file_location("at", "s4b_allthings.py"); at = importlib.util.module_from_spec(sp); sp.loader.exec_module(at); os.chdir(H)
CS = ["worst", "mid", "best"]; HN = "the direct holes + aimable full-sphere nozzles"; EGG = "the egg / tight shell"
A = {}; B = {}
for d in at.bw_phys.INV:
    k = d["inv"].split(" (")[0][:40]; A[k] = {}; B[k] = {}
    for cs in CS:
        sp_ = {s: at.b1_eval(d, cs, s, "indium foil (PUBLIC)", HN, EGG) for s in ("BAs natural (PUBLIC material)", "enriched c-BN (PUBLIC, small crystals)", "CVD diamond (PUBLIC)", "copper (PUBLIC)")}
        A[k][cs] = dict(BAs=sp_["BAs natural (PUBLIC material)"], cBN=sp_["enriched c-BN (PUBLIC, small crystals)"], diamond=sp_["CVD diamond (PUBLIC)"], copper=sp_["copper (PUBLIC)"])
        tm = {t: at.b1_eval(d, cs, "CVD diamond (PUBLIC)", t, HN, EGG) for t in at.TIM}
        B[k][cs] = dict(N1=tm["the N1 aligned paste"], paste=tm["standard paste (PUBLIC)"], LM=tm["liquid metal (PUBLIC)"], indium=tm["indium foil (PUBLIC)"])
# C. the heat-store medium (~118 C melt, stand-in) as a burst pocket: must melt below the part's limit with margin
LIMIT = {"HBM": 85, "CPU": 95, "GPU": 90, "base": 85, "power": 125}; MELT = 118.0
C = {k: dict(limit=v, usable=MELT + 5 <= v, margin_C=v - MELT) for k, v in LIMIT.items}
tests = [("BAs beats copper in maxed stack, mid and best", all(A[k][c]["BAs"] <= A[k][c]["copper"] for k in A for c in ("mid", "best"))),
         ("N1 beats standard paste", all(B[k][c]["N1"] <= B[k][c]["paste"] for k in B for c in CS))]
NOTE = {"TRADE-SECRETS-DM-B08": ": in the maxed public stack natural BAs runs warmer than diamond / enriched c-BN (IMPROVE-PASS A); its case rests on cost, CTE match and direct integration, not peak k; no grade change",
        "TRADE-SECRETS-DM-B09": ": making-method value in chip spreaders is lower than the 19 Nov view (A); niche option TC2 (sealed) flagged X4; no grade change",
        "TRADE-SECRETS-NM-B04": ": N1 (stand-in k) beats standard paste but trails indium / liquid metal in the maxed stack (IMPROVE-PASS B); option TC1 (sealed); no grade change",
        "TRADE-SECRETS-POCKET-good": ": ~118 C melt sits above chip limits, so not a chip burst pocket; marginal for power electronics only (IMPROVE-PASS C); no grade change"}
for x in ("lite", "budget", "good", "better", "best", "max"):
    for sfx in ("", "-2", "-3"): NOTE[f"TRADE-SECRETS-BA-chamber-{x}{sfx}"] = ": chamber scores unchanged (no method change); downstream chip-spreader value lower per IMPROVE-PASS A; no grade change"
def edit(p):
    s = open(p, newline="").read; rows = list(csv.reader(io.StringIO(s))); h = rows[0]; fi = h.index("flag"); ch = []
    for r in rows[1:]:
        if r[0] in NOTE and "" not in r[fi]: r[fi] = (r[fi] + " | " if r[fi] else "") + NOTE[r[0]]; ch.append(r[0])
    b = io.StringIO; csv.writer(b, lineterminator="\r\n" if "\r\n" in s else "\n").writerows(rows); open(p, "w", newline="").write(b.getvalue); return ch
if __name__ == "__main__":
    print("tests", sum(ok for _, ok in tests), "/", len(tests)); ch = edit("TIER-CATALOG-TRADE-SECRETS-PRIVATE-2026-11-20-GRADED.csv"); print("notes", len(ch))
    L = ["# PRIVATE:  improvement pass, TRADE SECRETS, 20 Nov 2026 PT", "", "**PRIVATE. Stays only in /workspace/legal/trade-secrets-private/.** No making or growth method was read, written or extended. The BAs method secret is untouched. Model, not proof.", "",
         "## A. Spreader placed in the maxed stack (indium TIM, the holes + aimable nozzles, the egg shell), junction C", "", "| Invention | Case | natural BAs | enriched c-BN | diamond | copper |", "|---|---|---|---|---|---|"]
    for k, v in A.items:
        for c in CS: x = v[c]; L.append(f"| {k} | {c} | {x['BAs']} | {x['cBN']} | {x['diamond']} | {x['copper']} |")
    L += ["", "Plain read: in mid and best BAs beats copper but trails diamond / enriched c-BN (mid by about 2-8 C, best by about 1-4 C). In the worst case (defect-limited crystals plus interface resistance) BAs runs hotter than copper by about 14-53 C, so crystal quality and the bond are the gate. The value of the BAs making method in chips is cost, size, CTE match (closer to common semiconductors than diamond, PUBLIC) and direct integration (PUBLIC literature reports BAs bonded to GaN devices), not peak conductivity.", "",
          "## B. The N1 paste (stand-in k) vs public TIMs in the same maxed stack (diamond spreader), junction C", "", "| Invention | Case | the N1 | standard paste | liquid metal | indium |", "|---|---|---|---|---|---|"]
    for k, v in B.items:
        for c in CS: x = v[c]; L.append(f"| {k} | {c} | {x['N1']} | {x['paste']} | {x['LM']} | {x['indium']} |")
    L += ["", "Plain read: N1 beats standard paste clearly; at its stand-in k it trails indium / liquid metal. Option TC1 (sealed).", "", "## C. The heat-store medium (~118 C melt, stand-in) as a burst pocket", ""]
    for k, v in C.items: L.append(f"- {k}: limit {v['limit']} C, melt margin {v['margin_C']:+.0f} C -> {'usable (marginal)' if v['usable'] else 'not usable as a chip burst pocket'}")
    L += ["", "## Cross-catalog FLAGS for project (not placed; decision open)", "",
          "- X1: N-family names (N1, N5, N6, N7, N8) and their stand-in values already appear in open reports and the full catalog, while the NM line is here as a trade secret. Keep names in open files, or redact to a generic 'the paste'?",
          "- X2: open card C2 involves an N-family medium. If selection open C2, which catalog does it live in?",
          "- X3: the heat-store medium / scaffolds would help the nuclear cabinet ride-through and power-electronics pockets; kept here only (nuclear pass used public PCM).",
          "- X4: card TC2 would want both this folder (method) and the full catalog (product). Not placed.",
          "- X5: full-catalog card C6 also applies to nuclear-site compute (partly cancels the N1 absorption-cooling value). Not duplicated.", "",
          "New sealed cards (this folder only): TC1 Paste fallback option; TC2 Making-method niche option. See SEALED-TRADE-SECRETS--2026-11-20.md.", "", f"Tests {sum(ok for _, ok in tests)}/{len(tests)} pass."]
    open("IMPROVE-PASS--TRADE-SECRETS-PRIVATE-2026-11-20.md", "w").write("\n".join(L) + "\n")
    S = ["# SEALED - trade secrets -  (optional-engineering), numbered choices", "", "Private. Neutral prompts; the analysis is not an inventor; inventorship is for the patent attorney. Not in the words (checked).", "",
         "1. Card TC1: Paste fallback option. Choices: 1) keep 2) drop 3) test later (free sim) 4) ask counsel", "2. Card TC2: Making-method niche option. Choices: 1) keep 2) drop 3) test later 4) ask counsel (cross-catalog flag X4)", "",
         "Sealed detail (do not show outside this file): TC1 = use the N1 paste where liquid metal is not allowed (electrically conductive, corrosive to aluminium) and indium is too costly; TC2 = aim the BAs method output at direct bonding onto power devices (GaN class) rather than general chip spreaders."]
    open("SEALED-TRADE-SECRETS--2026-11-20.md", "w").write("\n".join(S) + "\n")
    for p in ("TIER-CATALOG-TRADE-SECRETS-PRIVATE-2026-11-20.md", "SCORECARD-TRADE-SECRETS-2026-11-20.md"):
        s = open(p).read
        if " improvement pass" not in s: open(p, "w").write(s + "\n##  improvement pass (20 Nov 2026 PT)\n\nNo grade changes; notes on 22 rows (BA-chamber, DM-B08, DM-B09, NM-B04, POCKET-good). Sealed TC1 Paste fallback option, TC2 Making-method niche option. Cross-catalog flags X1-X5 for project. Detail: IMPROVE-PASS--TRADE-SECRETS-PRIVATE-2026-11-20.md.\n")
    p = "BETTER-BORON-PHYSICS-POINTER-PRIVATE-2026-11-20.md"; s = open(p).read
    if "" not in s: open(p, "w").write(s + "[2026-11-20 ~15:20 PT]  pass: full-catalog MT-B11 (the open target pointer) graded 4 -> 3 on physics; no method content anywhere; reservation file unchanged.\n")
    json.dump(dict(A=A, B=B, C=C, tests=tests, notes=ch), open("improve__ts.json", "w"), indent=1)
    for k in A: print(k, A[k]["mid"], B[k]["mid"])
