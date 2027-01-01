#!/usr/bin/env python3
"""Speed (CPU seconds, a proxy for power) of the settled design, per case. usage: bench.py NAME  -> writes bench_NAME.json. Best of 3 runs each."""
import sys, json, time, random, resource
sys.set_int_max_str_digits(0)
sys.path.insert(0, "/workspace/legal/10-software-code")
from swstack.kits import run_kit
from swstack.translator import codes as C, checks as K, overflow as O
def best(fn, n=3):
    t = []
    for _ in range(n):
        t0 = time.process_time(); fn(); t.append(time.process_time() - t0)
    return min(t)
out = {}
for case in ("worst", "middle", "best"):
    out["kit_S7_" + case] = best(lambda: run_kit("S7", cases=(case,)))
N = {"worst": 20000, "middle": 2000, "best": 300}
for case, n in N.items():
    rnd = random.Random(1); ids = [rnd.randrange(1, n + 1) for _ in range(1500)]
    cbs = C.all_codebooks(n)
    out["codes_" + case] = best(lambda: [cb.from_slots(cb.slots(k)) for cb in cbs for k in ids])
rnd = random.Random(2)
for case, L in (("worst", 4000), ("middle", 400), ("best", 40)):
    sl = [tuple(rnd.randrange(2) for _ in range(L)) for _ in range(40)]
    out["checks_" + case] = best(lambda: [(K.domino_check(s, K.domino_tiles(s)), K.mahjong_check(s, K.mahjong_completion(s))) for s in sl])
for case, bn in (("worst", 400001), ("middle", 20001), ("best", 1001)):
    v = random.Random(3).getrandbits(bn) | 1
    out["pad_" + case] = best(lambda: [O.vendor_rounded_rebuild(O.vendor_round_split(v, 24, m)) for m in (O.PAD_SLOT_SPREAD, O.PAD_SLOT_ONE)])
out["peak_rss_mb"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024
json.dump(out, open(f"bench_{sys.argv[1]}.json", "w"), indent=1); print(json.dumps({k: round(v, 4) for k, v in out.items()}))
