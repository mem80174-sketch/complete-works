# STEP 4 cycle-in (, ): the combine space has 3.6e10 combinations; the rounds r9-r11 used multi-start local search, an exhaustive 7-knob product and all-pairs sweeps (never the whole space).
# Everything that was not tested for volume reasons alone is cycled back in here: (1) ALL TRIPLES of knob values from the final best (swept until stable), (2) a large uniform random sample of the whole space, (3) every single knob value alone from the final best.
# worst / middle / best on every cell. Reports whether anything beats the round-11 best and the rank of the round-11 best inside the sample.
# usage: s4_cycle_in.py <n_random> [limit_jobs]
import sys, os, json, time, random, itertools
NR = int(sys.argv[1]); LIM = int(sys.argv[2]) if len(sys.argv) > 2 else 10**9
sys.argv = ["x", "11", "f1"]; sys.path.insert(0, ".")
import s4_combine as C
from multiprocessing import Pool
M = C.M; D = json.load(open("ck/combine_f1_r11.json"))["rows"]; SP = C.SP; NAMES = C.NAMES
def task(a):
    wl, tier, o = a; mmax = C.TIERS[tier]; out = {}
    sp = [(n, [x for x in v if n != "m" or x <= mmax]) for n, v in SP]; d = dict(sp)
    for c in M.CASES:
        base = C.ev(C.BASEP, wl, c, mmax); F = lambda p, c=c: C.obj(C.ev(p, wl, c, mmax), o, base)
        b0 = tuple(x if x in d[n] else d[n][0] for n, x in zip(NAMES, D[f"{wl}|{tier}|{o}"][c]["best"])); j0 = F(b0); b, j = b0, j0; n_ev = 1
        # (3) every single value, (1) all triples until stable
        sweeps = 0; improved_by = []
        while True:
            sweeps += 1; moved = False
            for i1, i2, i3 in itertools.combinations(range(len(sp)), 3):
                for a1 in sp[i1][1]:
                    for a2 in sp[i2][1]:
                        for a3 in sp[i3][1]:
                            p = list(b); p[i1] = a1; p[i2] = a2; p[i3] = a3; jj = F(tuple(p)); n_ev += 1
                            if jj > j * (1 + 1e-12): b, j, moved = tuple(p), jj, True; improved_by.append((sweeps, [NAMES[i1], NAMES[i2], NAMES[i3]], jj))
            if not moved or sweeps >= 4: break
        # (2) random sample of the whole space
        rg = random.Random(1000 + hash((wl, tier, o, c)) % 100000); best_r = (-2, None); vals = []
        for _ in range(NR):
            p = tuple(rg.choice(v) for _, v in sp); jj = F(p); n_ev += 1
            if jj > 0: vals.append(jj)
            if jj > best_r[0]: best_r = (jj, p)
        vals.sort(); beaten = sum(1 for v in vals if v > j0 * (1 + 1e-9))
        out[c] = dict(j_r11=j0, j_after_triples=j, triples_gain_pct=100 * (j / j0 - 1), triples_sweeps=sweeps, triples_moves=len(improved_by), best_triples=list(b), best_random=best_r[0], best_random_vs_r11_pct=100 * (best_r[0] / j0 - 1), random_n=NR, random_valid=len(vals), random_beating_r11=beaten, random_median_vs_r11=(vals[len(vals) // 2] / j0 if vals else None), evals=n_ev)
    return "|".join(a), out
if __name__ == "__main__":
    jobs = [(wl, t, o) for o in C.OBJS for wl in M.WL for t in C.TIERS][:LIM]; t0 = time.time(); part = "ck/cycle_in_part.json"
    R = json.load(open(part)) if os.path.exists(part) else {}; todo = [j for j in jobs if "|".join(j) not in R]; print("resume: done", len(R), "todo", len(todo), flush=True)
    with Pool(5, maxtasksperchild=1) as pl:
        for k, v in pl.imap_unordered(task, todo, chunksize=1):
            R[k] = v; json.dump(R, open(part + ".tmp", "w"), default=str); os.replace(part + ".tmp", part); print(f"{len(R)}/{len(jobs)} {k} {time.time()-t0:.0f}s", flush=True)
    tot = sum(x["evals"] for r in R.values() for x in r.values())
    json.dump(dict(jobs=len(jobs), cells=len(R) * 3, total_evals=tot, space=36333158400, rows=R, wall=time.time() - t0), open("ck/cycle_in.json", "w"), indent=1, default=str); os.chmod("ck/cycle_in.json", 0o600)
    print("done", tot, "evals", time.time() - t0)
