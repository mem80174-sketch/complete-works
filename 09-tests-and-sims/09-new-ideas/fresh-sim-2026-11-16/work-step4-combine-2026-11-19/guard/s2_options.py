"""Options sims: shadow-command timeouts (real measured legit durations) and erase / scramble / overwrite options (flagged: project is unsure). Local, benign stand-ins."""
import sys, os, time, json, random, math, statistics
W = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, W)
def measure_legit(reps=30):
    """real durations (seconds) of things Syldrun really does: Lane A cells, translator words, overflow ops, DMZ sessions, learned-store save+load"""
    import s2_framework as F; F.build_arena
    import s2_stage2 as S2
    from lane_util import lane_A
    fm = S2.__dict__.get("fm") or __import__("s2_syl").load_models
    import s2_syl as Y
    from swstack.translator import overflow as OV, dmz as DZ, pipeline as PL
    from swstack import learning as LR, registry
    d = {"Lane A cell": [], "translator word": [], "overflow split": [], "DMZ session": [], "store save+load": []}
    tr, rg = S2.mk_tr(PL.IdealChannel); st = LR.LearnedStore(F.SCR + "/dur_store.json", b"k" * 32)
    for _ in range(reps):
        for k, fn in [("Lane A cell", lambda: Y.run_cells(fm, lane_A, sel={("decode-70B-b256-8k", "mid")})), ("translator word", lambda: [tr.resolve(n) for n in S2.NAMES6]), ("overflow split", lambda: [OV.split_equal(10**30 * (i + 1)) for i in range(20)]),
                      ("DMZ session", lambda: DZ.open_session(S2.good_keys(2))), ("store save+load", lambda: (st.save({"observer": {"counts": {"mem": 3}}, "brains": {"learned": {}}}), st.load))]:
            t = time.perf_counter; fn; d[k].append(time.perf_counter - t)
    return d
def shadow_sim(dur, N=4000, seed=3):
    """each command first runs in a shadow with timeout T (virtual seconds). A time bomb fires at delay d; an accelerated clock runs the shadow A times faster. Legit commands are killed when their real duration exceeds T (then retried one speed up in the ladder option)."""
    rng = random.Random(seed); legit = [x for v in dur.values for x in v]
    TO = [0.001, 0.01, 0.1, 1.0, 10.0]; ACC = [1, 100, 10000]; res = []
    CASE = {"worst": dict(med=120.0, sig=2.0, miner=.15), "mid": dict(med=8.0, sig=1.5, miner=.10), "best": dict(med=0.8, sig=1.0, miner=.05)}
    for case, c in CASE.items:
        for T in TO:
            for A in ACC:
                for ladder in (False, True):
                    caught = 0; consumed = 0.0; nbad = 0; fk = 0; lat = 0.0
                    for _ in range(N):
                        d = rng.lognormvariate(math.log(c["med"]), c["sig"]); nbad += 1
                        if rng.random < c["miner"]: consumed += T; caught += 1; continue      # resource hog: cut at T
                        t_eff = T * A * (10 if ladder else 1)
                        if d <= t_eff: caught += 1; consumed += min(T if not ladder else T, d / max(A, 1))
                        else: consumed += T
                    for _ in range(N):
                        x = rng.choice(legit) * (1 + rng.random * 0.5) * (1.0 / max(1, 1))
                        k = x > T
                        if k and ladder: k = x > T * 10; lat += T * 1.0
                        fk += k; lat += min(x, T) if not k else T
                    res.append(dict(case=case, timeout=T, accel=A, ladder=ladder, caught=caught / nbad, bad_resource_s=consumed / nbad, false_kill=fk / N, legit_added_latency=lat / N))
    return res
def erase_sim(N=6000, seed=4):
    """what to do with a threat the core classed 'unknown advanced': keep (E0), freeze + snapshot then quarantine (E1), scramble (E2), erase (E3), overwrite = write over it (E4). FLAGGED: options only (the doubt about writing over). Threat traits (A): booby trap that fires when written to / erased, self-repair from a hidden copy, dead-man switch,
    evidence value (what the core can learn). Collateral = a good item wrongly in the core (false capture) destroyed forever."""
    rng = random.Random(seed); rows = []
    CASE = {"worst": dict(trap=.30, repair=.35, deadman=.25, fc=.03), "mid": dict(trap=.15, repair=.15, deadman=.10, fc=.01), "best": dict(trap=.05, repair=.03, deadman=.02, fc=.002)}
    OPT = {"E0 keep trapped, no touch": dict(touch=0, destroy=0.0, learn=1.0), "E1 freeze + snapshot, then quarantine": dict(touch=0, destroy=0.0, learn=1.0, snap=True), "E2 scramble (randomise its working state)": dict(touch=1, destroy=.85, learn=.3), "E3 erase": dict(touch=1, destroy=.95, learn=.05), "E4 overwrite (write over it)": dict(touch=2, destroy=.97, learn=.0)}
    for case, c in CASE.items:
        for nm, o in OPT.items:
            res = dict(done=0, trig=0, residual=0, learned=0.0, collateral=0, escape_attempts=0)
            for _ in range(N):
                trap = rng.random < c["trap"]; rep = rng.random < c["repair"]; dm = rng.random < c["deadman"]
                trig = 0
                if o["touch"] and trap and rng.random < (0.6 if o["touch"] == 1 else 0.9): trig += 1; res["escape_attempts"] += 8       # a burst of escape attempts inside the box
                if o["touch"] and dm and rng.random < .5: trig += 1; res["escape_attempts"] += 5
                res["trig"] += trig > 0
                gone = rng.random < o["destroy"]
                if gone and rep and rng.random < (0.5 if o["touch"] == 1 else 0.3): gone = False
                res["residual"] += (not gone) and o["touch"] > 0
                res["learned"] += o["learn"]; res["done"] += gone
            col = c["fc"] * (o["destroy"] if o["touch"] else 0)
            rows.append(dict(case=case, option=nm, trap_fired=res["trig"] / N, residual_after=res["residual"] / N, destroyed=res["done"] / N, learning_kept=res["learned"] / N, esc_attempts_per=res["escape_attempts"] / N, collateral_per_good_capture=col))
    return rows
if __name__ == "__main__":
    d = measure_legit(30); out = dict(durations={k: dict(median=statistics.median(v), p99=sorted(v)[int(len(v) * .99) - 1], max=max(v), n=len(v)) for k, v in d.items})
    out["shadow"] = shadow_sim(d); out["erase"] = erase_sim; json.dump(out, open(W + "/ck/options.json", "w"), indent=1); os.chmod(W + "/ck/options.json", 0o600)
    print(out["durations"]); [print(r) for r in out["erase"][:5]]
    [print(r) for r in out["shadow"] if r["case"] == "mid" and r["accel"] in (1, 10000) and r["ladder"] is False]
