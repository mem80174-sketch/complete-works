import itertools, json
from multiprocessing import Pool
from adaptive_model import *
GRID = list(itertools.product((0.85, 0.95, 1.1), (0.4, 0.6, 0.8, 1.1), (0.05, 1.0), (0.01, 1.0), (100, 400)))
def f(g):
    up, down, fh, fm, dw = g
    if down > up: return None
    return g, {c: avg("adaptive", c, seeds=range(1, 5), up=up, down=down, fail_hi=fh, fail_mid=fm, dwell=dw)["score"] for c in ("worst", "middle", "best")}
if __name__ == "__main__":
    f3 = {c: avg("fixed3", c, seeds=range(1, 5))["score"] for c in ("worst", "middle", "best")}
    with Pool(8) as p: res = [r for r in p.map(f, GRID) if r]
    rows = sorted(res, key=lambda r: -min(f3[c] / r[1][c] for c in f3))
    for g, sc in rows[:8]: print(g, {c: round(100 * (f3[c] / sc[c] - 1), 2) for c in sc})
    json.dump(dict(f3=f3, rows=[(list(g), sc) for g, sc in rows]), open("adaptive_tune.json", "w"))
