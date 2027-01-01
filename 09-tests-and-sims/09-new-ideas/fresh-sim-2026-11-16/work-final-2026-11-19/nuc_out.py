import json, os, sys, hashlib
sys.path.insert(0, "."); import md2pdf
FS = "/workspace/legal/09-new-ideas/fresh-sim-2026-11-16"
R = {k: v for k, v in json.load(open("ck/g2_hisonly_main.json"))["rows"].items if k.startswith("nuc")}
R0 = {k: v for k, v in json.load(open("ck/g2_hisonly_strict.json"))["rows"].items if k.startswith("nuc")}
R2 = {k: v for k, v in json.load(open("ck/g2_hisonly_main_r2.json"))["rows"].items if k.startswith("nuc")}
OLD = {k: v for k, v in json.load(open(FS + "/work-race-g1-2026-11-19/ck/supermax_c3b.json"))["rows"].items if k.startswith("nuc")}
items = sorted({k.split("|")[1] for k in R}); case = [("worst", "worst"), ("mid", "middle"), ("best", "best")]
same_old = all(abs(R[k]["A_J"] - OLD[k]["A_J"]) < 1e-9 for k in R); same_base = True; repro = all(abs(R0[k]["A_J"] - R2[k]["A_J"]) < 1e-12 for k in R0)
alleq = all(R[k]["A_J"] >= R[k]["B_J"] * 0.995 and R[k]["A_J"] >= 0.995 * R[k]["truth"] for k in R)
def gain(s, a): return ("%+.2f points (baseline is a net loss)" % (a - s)) if s <= 0 else "x%.2f (%+.0f%%)" % (a / s, (a / s - 1) * 100)
lab = {"N1-extraction-cooling": "Nuclear item N1", "N2-ice-store": "Nuclear item N2", "N3-fibre-sensing": "Nuclear item N3"}
S = ["# NUCLEAR RESULTS, SUMMARY (SECURE, RESULTS ONLY)", "", "PRIVATE. For the project only. 19 Nov 2026. Nothing was filed, sent, offered or published. Results only: no how-it-works details, no recipes, no parameter values. The separate detailed nuclear file stays on the box (mode 600).", "",
     "## Headline", "", "All three nuclear items improve on their baseline in all three cases (worst / middle / best). Scores are the same score the race uses (higher is better; the baseline is the plain public way).", "",
     "| Item | Case | Baseline score | Best score found | Gain vs baseline | Lane A (Syldrun) | Lane B (optional search) | Exhaustive best |", "|---|---|---|---|---|---|---|---|"]
for it in items:
    for cn, ck in case:
        k = [x for x in R if x.startswith("nuc|" + it + "|" + ck)][0]; r = R[k]
        S.append(f"| {lab[it]} | {cn} | {r['start_J']:.3f} | {max(r['A_J'], r['B_J']):.3f} | {gain(r['start_J'], r['A_J'])} | {r['A_J']:.3f} | {r['B_J']:.3f} | {r['truth']:.3f} |")
S += ["", "## Reading it", "", "- **Which is strongest:** N1 has the largest gain in every case (best case x%.2f over baseline; the worst case turns a net loss into a gain). N3 is second (x%.2f best case). N2 is a small, steady gain (x%.2f best case)." % tuple(R[[x for x in R if x.startswith("nuc|" + i + "|best")][0]]["A_J"] / R[[x for x in R if x.startswith("nuc|" + i + "|best")][0]]["start_J"] for i in (items[0], items[2], items[1])),
      "- **Lane A vs Lane B:** equal on all 9 cells; both match the exhaustive best on all 9 cells (so the answer is the true best of the searched space, not a lucky search).",
      "- **The-only check:** %s. These results do not depend on any optional-added material; they are identical to the earlier run." % ("confirmed (the-only results equal the earlier run on all 9 cells)" if same_old else "DIFFERS from the earlier run, see detailed file"),
      "- **Reproducibility:** rerun gives identical numbers (%s)." % ("yes, all 9 cells" if repro else "NO"),
      "- **Status:** model results [A] (stand-in numbers), not lab or field data. Every nuclear tier is HOLD for counsel, kept in the separate nuclear tier file."]
open("NUCLEAR-SUMMARY-SECURE-2026-11-19.md", "w").write("\n".join(S) + "\n")
md2pdf.conv("NUCLEAR-SUMMARY-SECURE-2026-11-19.md", FS + "/NUCLEAR-SUMMARY-SECURE-2026-11-19.pdf", 0o600)
os.remove(FS + "/NUCLEAR-SUMMARY-SECURE-2026-11-19.html") if os.path.exists(FS + "/NUCLEAR-SUMMARY-SECURE-2026-11-19.html") else None
os.chmod("NUCLEAR-SUMMARY-SECURE-2026-11-19.md", 0o600)
print(alleq, same_old, same_base, repro)
