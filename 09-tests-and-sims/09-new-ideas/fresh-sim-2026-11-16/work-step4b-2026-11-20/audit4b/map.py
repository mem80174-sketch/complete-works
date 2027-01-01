import re, sys, csv, math, collections, json
sys.path.insert(0, "audit4b"); import units
import numpy as np
STOP = set("the a an and or of to in on for with is are be it this that i my me we you your can do does so as at by if then there what how if not no yes ok also just all any some use make add try like but want please would should could will have has had from into more than them they their about up out when which who get got let lets one two".split())
def toks(s):
    out = []
    for w in re.findall(r"[a-z][a-z0-9\-]+", s.lower()):
        if w in STOP or len(w) < 3: continue
        for suf in ("ing", "es", "s", "ed"):
            if w.endswith(suf) and len(w) - len(suf) >= 4: w = w[:-len(suf)]; break
        out.append(w)
    return out
def registry():
    R = []
    for i, r in enumerate(csv.DictReader(open("SIM-COVERAGE-2026-11-20-STEP4B.csv"))):
        R.append(dict(rid=f"SC{i+1:03d}", kind=r["kind"], label=r["idea"], status=r["coverage_status"], sims=r["sims"], tests=r["tests"], where=r["where_included"], first=r["earliest_id"], text=" ".join([r["idea"], r["where_included"], r["note"]])))
    for l in open("/workspace/legal/INVENTIONS-MASTER.md"):
        m = re.match(r"\| (\d+) \| (.*?) \| (.*?) \| (.*?) \| (.*?) \|\s*$", l)
        if m: R.append(dict(rid=f"IM{int(m.group(1)):03d}", kind="inventions-master row", label=m.group(2), status="", sims="", tests="", where="", first="", text=m.group(2) + " " + m.group(4)))
    return R
def build():
    U = units.load_all(); R = registry()
    docs = [toks(r["text"]) for r in R]; df = collections.Counter(w for d in docs for w in set(d)); N = len(docs) + len(U)
    for u in U:
        for w in set(toks(u["text"])): df[w] += 1
    idf = {w: math.log(N / (1 + c)) + 1 for w, c in df.items()}; vocab = {w: i for i, w in enumerate(idf)}
    def vec(ts):
        v = np.zeros(len(vocab)); c = collections.Counter(ts)
        for w, n in c.items(): v[vocab[w]] = (1 + math.log(n)) * idf[w]
        n = np.linalg.norm(v); return v / n if n else v
    D = np.array([vec(d) for d in docs]); res = []
    for u in U:
        v = vec(toks(u["text"])); s = D @ v; top = np.argsort(-s)[:3]
        res.append(dict(u, top=[(R[j]["rid"], float(s[j])) for j in top]))
    return U, R, res
if __name__ == "__main__":
    U, R, res = build(); print(len(U), len(R))
    import statistics
    sc = [r["top"][0][1] for r in res]; print(statistics.median(sc), np.percentile(sc, [10, 25, 75, 90]))
    json.dump(res, open("audit4b/map.json", "w"))
