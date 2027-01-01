#!/usr/bin/env python3
import re, hashlib, pathlib, datetime
C = pathlib.Path(__file__).resolve().parent
FS = C.parent
v10 = (C/"CLAIMS-DRAFT-v10.md").read_text(); v11 = (C/"CLAIMS-DRAFT-v11.md").read_text()
def claims(t):
    return {int(m.group(1)): m.group(0) for m in re.finditer(r"^\*\*(\d+)\.[^\n]*(?:\n(?!\*\*\d+\.|\*\[|###|##)[^\n]*)*", t, re.M)}
def notes(t):
    out = {}
    cur = None
    for line in t.splitlines():
        m = re.match(r"\*\*(\d+)\.", line)
        if m: cur = int(m.group(1))
        if line.startswith("*[") and cur: out[cur] = line
    return out
c10, c11 = claims(v10), claims(v11)
n11 = notes(v11)
res = []
def chk(name, ok, info=""): res.append((name, bool(ok), info))
new = list(range(211, 219))
chk("claim count 218 = 210 + 8", max(c11) == 218 and len(c11) == 218, f"{len(c11)}")
chk("claims 1-210 text identical to v10", all(c11[i] == c10[i] for i in range(1, 211)))
chk("v10 still frozen (md5 1db53e09...)", hashlib.md5((C/"CLAIMS-DRAFT-v10.md").read_bytes()).hexdigest() == "1db53e092f737cdc07fc9c4b201daad5")
chk("v9 still frozen (md5 66a68b41...)", hashlib.md5((C/"CLAIMS-DRAFT-v9.md").read_bytes()).hexdigest() == "66a68b41822707b683d1d50b45e4b952")
chk("v1-v10 all present", all((C/f"CLAIMS-DRAFT-v{i}.md").exists() for i in range(1, 11)))
chk("new claims 211-218 contiguous", all(i in c11 for i in new))
deps = {}
for i in new:
    m = re.findall(r"\bclaims? (\d+)", c11[i].split("\n")[0])
    deps[i] = m
chk("each new claim depends on exactly one earlier claim", all(len(set(v)) == 1 and int(v[0]) < i for i, v in deps.items()), str(deps))
body = {i: re.sub(r"^\*\*\d+\.\*\*", "", c11[i].split("\n")[0]) for i in new}
chk('no "about"/"approximately"/"around" in new claims', not any(re.search(r"\b(about|approximately|around)\b", t, re.I) for t in body.values()))
chk("no nuclear / reactor / fuel / ITAR / military terms in new claim text", not any(re.search(r"nuclear|reactor|\bfuel\b|ITAR|military|reverse mode|run-hot|Pykrete", t) for t in body.values()))
chk("no dollar, recipe, supplier, yield, cutoff, setting in new claim text", not any(re.search(r"\$|recipe|supplier|yield|cutoff|setting|temperature of|\d+ ?(C|W|mm|nm|bits?)\b", t) for t in body.values()))
chk("no digits in new claim text beyond claim references", not any(re.search(r"\d", re.sub(r"claims? \d+", "", t)) for t in body.values()))
chk("independents 1-14 present and unchanged", all(c11[i] == c10[i] for i in range(1, 15)))
chk("every new claim has a dated source note", all(re.search(r"Nov 17, 2026, (9:23|10:50) PM PT", n11.get(i, "")) for i in new), str([i for i in new if i not in n11]))
chk("A7 claims 217/218 carry the  note", all("" in n11[i] for i in (217, 218)))
chk("A1/A2/A5/A6/A8/A9 claims carry the  note", all("" in n11[i] for i in range(211, 217)))
chk("export flag kept on 213 and 216 (kept; counsel export review)", all("kept; counsel export review" in n11[i] for i in (213, 216)))
chk('A3/A4/A10 not drafted as claims (no "interlock" claim from PPA-3/6, no cold store, no return pack)', not any(re.search(r"fibre-ice|energy return|gantry|tool-hall", t) for t in body.values()))
def fee(ind, tot): return 400 + (ind - 3) * 120 + (tot - 20) * 40
chk("fee arithmetic: 14/218 = $9,640 and 17/218 = $10,000", fee(14, 218) == 9640 and fee(17, 218) == 10000, f"{fee(14,218)} / {fee(17,218)}")
chk("fee string in v11 listing and fee note", v11.count("**$9,640** (14/218) or **$10,000** (17/218)") == 2)
chk("without the 19 optional dependents (200-218) the fee is $8,880 / $9,240", fee(14, 199) == 8880 and fee(17, 199) == 9240)
chk("v11 header states v10 md5", "1db53e092f737cdc07fc9c4b201daad5" in v11[:2500])
p = sum(r[1] for r in res)
md5 = hashlib.md5((C/"CLAIMS-DRAFT-v11.md").read_bytes()).hexdigest()
out = [f"# Stringent check — claims v11 (run 17 Nov 2026, {datetime.datetime.now().strftime('%-I:%M %p')} PT,  refresh)", "", "Draft for counsel review. Nothing filed. v11 copied from frozen v10; v1–v10 untouched.", ""]
for n, ok, info in res: out.append(f"- {'PASS' if ok else 'FAIL'} — {n}" + (f" — {info}" if info and not ok else ""))
out += ["", f"Result: {p} PASS / {len(res)-p} FAIL.", "", f"v11 md5: {md5}", ""]
(FS/"STRINGENT-CHECK-v11-claims-2026-11-17.md").write_text("\n".join(out))
print("\n".join(out))
