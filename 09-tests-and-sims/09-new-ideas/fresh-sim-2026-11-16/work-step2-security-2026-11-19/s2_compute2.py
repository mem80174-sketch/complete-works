#!/usr/bin/env python3
""" follow-up: (1) cross-talk channel re-measured with a random bit pattern (the first pass used a constant pattern: a harness bug, logged); (2) config C5 = separate 2 cores + limits + the safety monitor given priority over held threats."""
import sys, os, json, time, multiprocessing as mp
W0 = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, W0)
import s2_compute as C
NC = C.NC
C5 = dict(name="C5 separate: 2 dedicated cores + limits + monitor priority (held threats at nice 19, max 4)", syl_cores=list(range(0, NC - 2)), safe_cores=[NC - 2, NC - 1], nice=19, cap_mb=256, max_procs=4, dedicated=2)
if __name__ == "__main__":
    mp.set_start_method("fork"); C._init(); out = dict(crosstalk={}, c5=None); t0 = time.time()
    for c in C.CONFIGS + [C5]:
        row = {}
        for lvl in ("best", "mid", "worst"):
            r = []
            for s in (1, 2):
                o = C.run_window(c, lvl, crosstalk=True, seed=s); d = C.decode_channel(o); d["per_s"] = o["per_s"]; r.append(d)
            row[lvl] = r
        out["crosstalk"][c["name"]] = row; print("xt done", c["name"][:30], round(time.time() - t0), flush=True)
    row = dict(quiet={k: v for k, v in C.run_window(C5, "best", quiet=True).items() if k not in ("bits", "ts", "lat")}, levels={})
    for lvl in ("best", "mid", "worst"): row["levels"][lvl] = [{k: v for k, v in C.run_window(C5, lvl).items() if k not in ("bits", "ts", "lat")} for _ in range(2)]
    out["c5"] = row; out["wall"] = time.time() - t0; json.dump(out, open(W0 + "/ck/compute2_results.json", "w"), default=str); os.chmod(W0 + "/ck/compute2_results.json", 0o600); print("done", out["wall"])
