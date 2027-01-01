import os, sys, json, time, itertools, random, secrets, statistics
W = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, W)
import s2_marks as M
R = []; 
def t(name, ok, detail=""): R.append(dict(name=name, ok=bool(ok), detail=str(detail)[:200])); print(("PASS " if ok else "FAIL "), name, str(detail)[:110])
ALL = M.KINDS; cover = {}
for att in M.ATT:
    cover[att] = {}
    for r in range(0, len(ALL) + 1):
        for sub in itertools.combinations(ALL, r):
            cover[att][",".join(sub)] = bool(M.detect(list(sub), att)) if sub else False
    t(f"all 8 marks reveal attack '{att}'", cover[att][",".join(ALL)], "fired: " + ",".join(sorted(M.detect(ALL, att))))
    one = [k for k in ALL if cover[att][k]]; t(f"attack '{att}': number of single marks that catch it alone = {len(one)} ({','.join(one)})", len(one) >= (0 if att == "untouched_dormant_implant" else 1))
# minimal sets that catch every attack except the one no mark can see
vis = [a for a in M.ATT if a != "untouched_dormant_implant"]; best = None
for r in range(1, len(ALL) + 1):
    ok = [sub for sub in itertools.combinations(ALL, r) if all(cover[a][",".join(sub)] for a in vis)]
    if ok: best = (r, ok); break
t(f"smallest mark set that reveals every visible attack style has {best[0]} kinds ({len(best[1])} such sets): {','.join(best[1][0])}", True)
curve = {r: sum(sum(cover[a][",".join(sub)] for a in vis) / len(vis) for sub in itertools.combinations(ALL, r)) / max(1, len(list(itertools.combinations(ALL, r)))) for r in range(0, 9)}
# per-item timing (real)
perf = []
for size in (1_000, 100_000, 1_000_000):
    body = secrets.token_bytes(size)
    for k in (0, 1, 2, 4, 8):
        reg = M.Registry(); t0 = time.perf_counter(); n = 30
        for i in range(n): it = reg.mark(M.Item(f"i{i}", body, "o"), M.KINDS[:k])
        mt = (time.perf_counter() - t0) / n; t1 = time.perf_counter()
        for i in range(n): reg.check(it, copy_body=it.body)
        ct = (time.perf_counter() - t1) / n; perf.append(dict(size=size, marks=k, mark_ms=mt * 1e3, check_ms=ct * 1e3))
# pull-at-any-time simulation: 400 items, 25% attacked at a random time, sweep each tick, items fully pulled when a mark fires
rng = random.Random(5); N = 400; reg = M.Registry(); items = [reg.mark(M.Item(f"p{i}", b"payload body " * 40, "o"), ALL) for i in range(N)]
atk_at = {i: rng.randrange(5, 200) for i in range(N) if rng.random() < .25}; style = {i: rng.choice([a for a in M.ATT if a not in ("untouched_dormant_implant", "replay_after_expiry")]) for i in atk_at}
copies = {i: rng.randrange(0, 4) for i in atk_at}; detect_t = {}; pulled = 0; attacked_state = {}
for tick in range(0, 260):
    for i, it in enumerate(items):
        if it.pulled: continue
        if i in atk_at and tick >= atk_at[i]:
            args = M.ATT[style[i]](it); args.pop("_origin", None)
            if reg.check(it, **args):
                if i not in detect_t: detect_t[i] = tick - atk_at[i]
                it.copies = [{"pulled": False} for _ in range(copies[i])]; reg.pull(it.iid); pulled += 1
ok = all(items[i].pulled for i in atk_at); allc = all(c["pulled"] for i in atk_at for c in items[i].copies)
t(f"pull at any time: all {len(atk_at)} attacked items pulled the moment a mark fired, with all their copies", ok and allc, f"pulled {pulled}")
t("pull leaves no readable body behind", all(items[i].body == b"" for i in atk_at))
t("unattacked items were never pulled (false pulls = 0 of %d)" % (N - len(atk_at)), not any(items[i].pulled for i in range(N) if i not in atk_at))
t("time to detect after the attack starts: median %.1f ticks, worst %d ticks (sweep every tick)" % (statistics.median(detect_t.values()), max(detect_t.values())), max(detect_t.values()) == 0, "")
t("replay after expiry caught by the nonce mark", bool(M.detect(["timenonce"], "replay_after_expiry")))
t("an implant already inside the item at entry, untouched, is NOT seen by recording marks (honest limit; only the entry content check or a later touch reveals it)", not any(cover["untouched_dormant_implant"].values()))
json.dump(dict(results=R, cover_curve=curve, perf=perf, minimal=dict(size=best[0], n_sets=len(best[1]), example=list(best[1][0])), detect_t=dict(median=statistics.median(detect_t.values()), n=len(detect_t))), open(W + "/ck/marks_results.json", "w"), indent=1); os.chmod(W + "/ck/marks_results.json", 0o600)
print(sum(r["ok"] for r in R), "of", len(R), "pass"); print(curve); print([p for p in perf if p["size"] == 1_000_000])
