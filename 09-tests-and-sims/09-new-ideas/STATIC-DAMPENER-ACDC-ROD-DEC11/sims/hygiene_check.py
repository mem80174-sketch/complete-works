import re, sys, glob
bad = 0
files = ["STATIC-DAMPENER-ACDC-ROD-REPORT.md"] + [x for x in sorted(glob.glob("sims/*.py") + glob.glob("sims/*.sh")) if not x.endswith("hygiene_check.py")] + sorted(glob.glob("results/*.json"))
verdict = re.compile(r"\b(ok|okay|cleared|file-ready|covered|nothing is missing|at the ceiling)\b", re.I)
priv = re.compile(r"syldrun|capsule|holdgate|(?<![\d.])056(?![\d])|nuclear|blast|projectile|stun|birth|street address|trade-secrets-private|ALL-WORDS-MASTER", re.I)
for f in files:
    t = open(f, encoding="utf8").read()
    c = t.count("\u2014") + t.count("\u2013")
    vv = verdict.findall(t); pp = priv.findall(t)
    if c or vv or pp:
        bad += 1; print("FLAG", f, "dashes", c, "verdict", vv[:3], "private", pp[:3])
print("hygiene files scanned", len(files), "flagged", bad)
sys.exit(1 if bad else 0)
