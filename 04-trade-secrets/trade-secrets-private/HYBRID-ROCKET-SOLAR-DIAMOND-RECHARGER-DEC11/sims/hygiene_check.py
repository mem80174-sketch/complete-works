import re, sys, glob
files = ["HYBRID-ROCKET-SOLAR-DIAMOND-RECHARGER-REPORT.md"] + [x for x in sorted(glob.glob("sims/*.py") + glob.glob("sims/*.sh")) if not x.endswith("hygiene_check.py")] + sorted(glob.glob("results/*.json"))
verdict = re.compile(r"\b(ok|okay|cleared|file-ready|covered|nothing is missing|at the ceiling)\b", re.I)
priv = re.compile(r"syldrun|capsule|holdgate|(?<![\d.])056(?![\d])|nuclear|blast|projectile|stun|military|navy|\bsubs?\b|submarine|sub-rout|bible|religio|birth|street address|phone|ALL-WORDS-MASTER|light-being", re.I)
bad = dash_total = verdict_total = priv_total = 0
for f in files:
    t = open(f, encoding="utf8").read()
    c = t.count("\u2014") + t.count("\u2013")
    nonascii_dash = len(re.findall(r"[\u2012\u2015\u2212]", t))
    vv = verdict.findall(t); pp = priv.findall(t)
    dash_total += c + nonascii_dash; verdict_total += len(vv); priv_total += len(pp)
    if c or nonascii_dash or vv or pp:
        bad += 1; print("FLAG", f, "dashes", c + nonascii_dash, "verdict", vv[:3], "private", pp[:3])
print("hygiene files scanned", len(files), "flagged", bad)
print("em_en_dashes:", dash_total, "verdict_words:", verdict_total, "private_terms:", priv_total)
sys.exit(1 if bad else 0)
