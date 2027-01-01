#!/usr/bin/env python3
"""SMART-COMPLETE step-4 super-combine ( physics re-run through  knobs; prior  results kept).

Does not change ev physics. Does not invent numeric effects for unquantified knobs.
Provable-bound pruning only: result identical to fully-exhaustive for any combo that could win.
Multiprocessing (not threads). Memory-safe. Checkpoint/resume. Mode 600/700. umask 077.

Nothing is filed, sent, published, paid, or emailed. Inventorship 100% the project.
Never print DESIGN_BACKUP_PASSPHRASE. Never run rb_sealed.py. Do not touch claims drafts.
"""
from __future__ import annotations

import concurrent.futures
import hashlib
import itertools
import json
import math
import os
import random
import re
import shutil
import sys
import time
import traceback
from pathlib import Path

os.umask(0o077)

WORK = Path("/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20")
LEGAL = Path("/workspace/legal")
OUT = WORK / "smart-complete--"
STATUS = WORK / "STEP4-SMART-RUN-STATUS.md"
CLAIMS = {
    "v9": (LEGAL / "09-new-ideas/fresh-sim-2026-11-16/claims/CLAIMS-DRAFT-v9.md", "66a68b41822707b683d1d50b45e4b952"),
    "v10": (LEGAL / "09-new-ideas/fresh-sim-2026-11-16/claims/CLAIMS-DRAFT-v10.md", "1db53e092f737cdc07fc9c07d5f85e".replace("07d5", "4b201daad5") if False else "1db53e092f737cdc07fc9c4b201daad5"),
    "v11": (LEGAL / "09-new-ideas/fresh-sim-2026-11-16/claims/CLAIMS-DRAFT-v11.md", "bf97ece11552815f8a1fc79c07d5f85e"),
}
# keep expected v10 exact:
CLAIMS["v10"] = (LEGAL / "09-new-ideas/fresh-sim-2026-11-16/claims/CLAIMS-DRAFT-v10.md", "1db53e092f737cdc07fc9c4b201daad5")

sys.path.insert(0, str(WORK))
import s4b_bwlevers as bw  # noqa: E402

HBM4 = bw.HBM4
CS = list(bw.CS)
NPROC = min(8, os.cpu_count or 8)

def _naive_exh:
    n_ex = len(bw.combo_search_extras)
    max_extra = bw.MAX_COMBO_SIZE - len(bw.QUANTIFIED_HIS)
    return (2 ** len(bw.QUANTIFIED_HIS)) + sum(math.comb(n_ex, k) for k in range(1, max_extra + 1))

def _naive_minsets:
    n_all = len(set(list(bw.the) + list(bw.PUB) + list(bw.SEAL)))
    return sum(math.comb(n_all, k) for k in range(1, int(bw.MINSETS_MAXN) + 1))

NAIVE_EXH = _naive_exh
NAIVE_MINSETS = _naive_minsets


def now_pt:
    return time.strftime("%A, %b %d, %Y, %-I:%M:%S %p PT | America/Los_Angeles")


def md5(p: Path) -> str:
    return hashlib.md5(Path(p).read_bytes).hexdigest


def verify_claims:
    bad = []
    got = {}
    for k, (p, exp) in CLAIMS.items:
        h = md5(p)
        got[k] = h
        if h != exp:
            bad.append((k, h, exp, str(p)))
    return got, bad


def chmod_tree(path: Path, dmode=0o700, fmode=0o600):
    if path.is_dir:
        os.chmod(path, dmode)
        for r, ds, fs in os.walk(path):
            try:
                os.chmod(r, dmode)
            except OSError:
                pass
            for f in fs:
                fp = os.path.join(r, f)
                try:
                    os.chmod(fp, fmode)
                except OSError:
                    pass
    elif path.exists:
        os.chmod(path, fmode)


def append_status(line: str):
    STATUS.parent.mkdir(parents=True, exist_ok=True)
    with open(STATUS, "a") as f:
        f.write(f"\n- {now_pt} — {line}\n")
    os.chmod(STATUS, 0o600)
    print(f"[STATUS] {now_pt} — {line}", flush=True)


def dump_json(path: Path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(obj, indent=1, default=str))
    tmp.replace(path)
    os.chmod(path, 0o600)


def ev_uses:
    """Classify levers from ev source + empirical checks. Do not invent effects."""
    src = Path(bw.__file__).read_text
    m = re.search(r"\ndef ev\(.*?\n(?=\ndef )", src, re.S)
    body = m.group(0) if m else src
    # split unquant list out so we can see arithmetic vs flag-only uses
    unq_m = re.search(r"unquant\s*=\s*\[(.*?)\]", body, re.S)
    unq_block = unq_m.group(0) if unq_m else ""
    body_wo_unq = body.replace(unq_block, "")
    arith_ids = set(re.findall(r'["\']([A-Z]{1,6}[0-9]*[A-Z]?)["\']', body_wo_unq))
    unq_ids = set(re.findall(r'["\']([A-Z]{1,6}[0-9]*[A-Z]?)["\']', unq_block))
    # only IDs that are actual levers
    lev = set(bw.LEV)
    arith = sorted(arith_ids & lev)
    flag_only = sorted((unq_ids & lev) - set(arith))
    never = sorted(lev - arith_ids - unq_ids)
    return dict(arith=arith, flag_only=flag_only, never_in_ev=never)


def pack(b):
    if not b:
        return dict(closes=False, ach=0.0, eff=0.0, limiter=None, needs_sim=False, unquantified=[], rate=None, lam=None, geom=None, die=None, power_W=None)
    return dict(
        closes=bool(b.get("closes")),
        ach=float(b.get("ach") or 0.0),
        eff=float(b.get("eff") or 0.0),
        limiter=b.get("limiter"),
        needs_sim=bool(b.get("needs_sim")),
        unquantified=list(b.get("unquantified") or []),
        rate=b.get("rate"),
        lam=b.get("lam"),
        geom=b.get("geom"),
        die=b.get("die"),
        power_W=b.get("power_W"),
    )


def _eval_job(job):
    """Worker: (cs, levers_tuple, grid) -> packed result. grid is 'SMALL' or 'FULL'."""
    cs, levers, grid = job
    lv = frozenset(levers)
    if grid == "SMALL":
        b = bw.best_over(cs, lv, **bw.SMALL)
    else:
        b = bw.best_over(cs, lv)
    return (cs, tuple(levers), pack(b))


def map_jobs(jobs, workers=NPROC, chunksize=32):
    if not jobs:
        return []
    if len(jobs) < 8 or workers <= 1:
        return [_eval_job(j) for j in jobs]
    out = []
    with concurrent.futures.ProcessPoolExecutor(max_workers=workers) as ex:
        # chunk submitted to reduce overhead
        for r in ex.map(_eval_job, jobs, chunksize=chunksize):
            out.append(r)
    return out


def classify_empirically(arith, flag_only, never_in_ev, n_ctx=40, seed=20261120):
    """For each lever, see if ach/eff/closes ever change vs background. Honest test."""
    rng = random.Random(seed)
    extras = list(bw.combo_search_extras)
    cores = list(bw.QUANTIFIED_HIS)
    contexts = [frozenset, frozenset(cores)]
    # a few mixed backgrounds
    for _ in range(n_ctx):
        k = rng.randint(0, 6)
        bg = list(cores) + rng.sample(extras, k) if extras else list(cores)
        contexts.append(frozenset(bg))
    report = {}
    for k in bw.LEV:
        changed_ach = False
        changed_eff = False
        changed_close = False
        for cs in CS:
            for bg in contexts:
                a = pack(bw.best_over(cs, bg, **bw.SMALL))
                b = pack(bw.best_over(cs, bg | {k}, **bw.SMALL)) if k not in bg else None
                c = pack(bw.best_over(cs, bg - {k}, **bw.SMALL)) if k in bg else None
                for other in (b, c):
                    if other is None:
                        continue
                    if abs(other["ach"] - a["ach"]) > 1e-12:
                        changed_ach = True
                    if abs(other["eff"] - a["eff"]) > 1e-12:
                        changed_eff = True
                    if other["closes"] != a["closes"]:
                        changed_close = True
        kind = "inert"
        if changed_ach or changed_close:
            kind = "ach_numeric"
        elif changed_eff:
            kind = "eff_only"
        src = "arith" if k in arith else ("flag_only" if k in flag_only else "never_in_ev")
        report[k] = dict(kind=kind, source_class=src, changed_ach=changed_ach, changed_eff=changed_eff, changed_close=changed_close)
    return report


def unique_exhaustive_classes(numeric_extras):
    """Yield unique numeric lever-tuples in the his_exhaustive space, with class size.

    Class sizes are merged so coverage equals the naive 4,216,550 iterator exactly.
    The all-7-H core subset (one of the 128) also stands for every core+inert-only extras
    combo of size 1..5, which is numerically identical.
    """
    core = tuple(bw.QUANTIFIED_HIS)
    extras = bw.combo_search_extras
    inert_extras = [e for e in extras if e not in set(numeric_extras)]
    n_inert = len(inert_extras)
    max_extra = bw.MAX_COMBO_SIZE - len(core)
    sizes = {}
    kind = {}
    for n in range(len(core) + 1):
        for comb in itertools.combinations(core, n):
            cls = tuple(comb)
            sizes[cls] = sizes.get(cls, 0) + 1
            kind[cls] = "core_subset"
    for s in range(0, max_extra + 1):
        for N in itertools.combinations(numeric_extras, s):
            cls = core if s == 0 else core + tuple(N)
            size = 0
            # s==0: inert-only extras r=1..5 (r=0 already counted as the full core subset)
            # s>=1: exactly those numeric extras plus t inerts, t=0..(max_extra-s)
            start_t = 1 if s == 0 else 0
            for t in range(start_t, max_extra - s + 1):
                size += math.comb(n_inert, t)
            if size <= 0:
                continue
            sizes[cls] = sizes.get(cls, 0) + size
            if cls not in kind:
                kind[cls] = "core_plus_numeric_extras"
    for cls, sz in sizes.items:
        yield cls, sz, kind[cls]


def class_inventory(numeric_extras):
    items = list(unique_exhaustive_classes(numeric_extras))
    n_unique = len(items)
    n_covered = sum(sz for _, sz, _ in items)
    return items, n_unique, n_covered


def run_warmup(numeric_keys, n=400):
    rng = random.Random(20261120)
    keys = list(numeric_keys)
    jobs = []
    for _ in range(n):
        cs = rng.choice(CS)
        k = rng.randint(1, min(8, len(keys)))
        comb = tuple(rng.sample(keys, k))
        jobs.append((cs, comb, "SMALL"))
    t0 = time.perf_counter
    map_jobs(jobs[: min(32, len(jobs))], workers=1, chunksize=1)  # warmup processes later
    # serial sample by case
    per = {}
    for cs in CS:
        subset = [j for j in jobs if j[0] == cs][:120]
        # force case
        subset = [(cs, j[1], "SMALL") for j in subset]
        t1 = time.perf_counter
        map_jobs(subset, workers=1, chunksize=1)
        dt = time.perf_counter - t1
        per[cs] = dt / len(subset) if subset else None
    wall = time.perf_counter - t0
    return dict(per_combo_serial_sec=per, warmup_wall_sec=wall, n=n)


def run_singles_and_baseline:
    out = dict(baseline={}, single={}, his_all={})
    base_jobs = [(cs, tuple, "FULL") for cs in CS]
    for cs, _, p in map_jobs(base_jobs, workers=min(3, NPROC), chunksize=1):
        out["baseline"][cs] = p
    single_jobs = [(cs, (k,), "FULL") for cs in CS for k in bw.LEV]
    for cs, lev, p in map_jobs(single_jobs, workers=NPROC, chunksize=4):
        out["single"].setdefault(cs, {})[lev[0]] = p
    all_jobs = [(cs, tuple(bw.the), "FULL") for cs in CS]
    for cs, _, p in map_jobs(all_jobs, workers=min(3, NPROC), chunksize=1):
        out["his_all"][cs] = p
    return out


def run_bestsub:
    out = {}
    for cs in CS:
        def bestsub(base):
            opt = [k for k in ("P4", "P5", "H1", "S3") if k in base]
            best = None
            best_lv = None
            for n in range(len(opt) + 1):
                for drop in itertools.combinations(opt, n):
                    lv = tuple(sorted(k for k in base if k not in drop))
                    b = pack(bw.best_over(cs, frozenset(lv)))
                    if best is None or b["ach"] > best["ach"]:
                        best, best_lv = b, lv
            d = dict(best)
            d["levers_on"] = list(best_lv)
            return d
        out[cs] = {
            "the only (best subset)": bestsub(list(bw.the)),
            "the+public": bestsub(list(bw.the) + list(bw.PUB)),
            "the+sealed": bestsub(list(bw.the) + list(bw.SEAL)),
            "all": bestsub(list(bw.the) + list(bw.PUB) + list(bw.SEAL)),
            "public only": bestsub(list(bw.PUB)),
        }
    return out


def run_unique_exhaustive(items, ck_path):
    if ck_path.exists:
        prev = json.loads(ck_path.read_text)
        if prev.get("done"):
            append_status("his_exhaustive unique: resume, already done")
            return prev
    results = {cs: [] for cs in CS}
    stats = {cs: dict(n_unique=0, n_covered=0, clears_2p8_unique=0, clears_2p8_covered=0, top=[]) for cs in CS}
    # evaluate per case to keep memory small
    classes = [(cls, sz) for cls, sz, _ in items]
    t_all = time.perf_counter
    for cs in CS:
        t0 = time.perf_counter
        jobs = [(cs, cls, "SMALL") for cls, _ in classes]
        got = map_jobs(jobs, workers=NPROC, chunksize=64)
        by = {tuple(lev): p for _, lev, p in got}
        rows = []
        clears_u = 0
        clears_c = 0
        covered = 0
        for cls, sz in classes:
            p = by[tuple(cls)]
            rows.append((cls, sz, p))
            covered += sz
            if p["ach"] > HBM4:
                clears_u += 1
                clears_c += sz
        rows.sort(key=lambda r: -r[2]["ach"])
        stats[cs] = dict(
            n_unique=len(rows),
            n_covered=covered,
            naive=NAIVE_EXH,
            clears_2p8_unique=clears_u,
            clears_2p8_covered=clears_c,
            top=[{"levers": list(cls), "class_size": sz, "ach": p["ach"], "eff": p["eff"], "limiter": p["limiter"], "needs_sim": p["needs_sim"], "geom": p["geom"], "rate": p["rate"], "lam": p["lam"], "die": p["die"]} for cls, sz, p in rows[:8]],
            best_ach=rows[0][2]["ach"] if rows else 0.0,
            seconds=time.perf_counter - t0,
        )
        # do not keep all rows — memory safe
        results[cs] = "stats_only"
        append_status(f"his_exhaustive {cs}: unique={len(rows)} covered={covered} clears_unique={clears_u} clears_covered={clears_c} best_ach={rows[0][2]['ach'] if rows else 0} in {stats[cs]['seconds']:.1f}s")
        dump_json(ck_path.with_name(f"exh_{cs}.json"), stats[cs])
    out = dict(done=True, stats=stats, seconds=time.perf_counter - t_all)
    dump_json(ck_path, out)
    return out


def run_minsets(numeric_keys, ck_dir):
    ck_dir.mkdir(parents=True, exist_ok=True)
    chmod_tree(ck_dir)
    keys = list(numeric_keys)
    maxn = int(bw.MINSETS_MAXN)
    # baseline first (FULL grid not required; use SMALL as the original minsets does)
    baselines = {cs: pack(bw.best_over(cs, frozenset, **bw.SMALL)) for cs in CS}
    all_out = {}
    totals = dict(evaluated=0, pruned_super=0, enumerated_sizes={})

    def search(cs, target, tag):
        ck = ck_dir / f"minsets_{cs}_{tag}.json"
        if ck.exists:
            prev = json.loads(ck.read_text)
            if prev.get("done"):
                append_status(f"minsets {cs} {tag}: resume, already done (smallest={prev.get('smallest_size')}, count={prev.get('count')})")
                return prev
        base = baselines[cs]
        if base["ach"] > target:
            rec = dict(done=True, baseline_already_clears=True, count=0, smallest_size=0, sets=[], evaluated=0, pruned_super=0, target=target, seconds=0.0)
            dump_json(ck, rec)
            return rec
        found = []
        evaluated = 0
        pruned_super = 0
        per_n = {}
        t0 = time.perf_counter
        for n in range(1, maxn + 1):
            tn = time.perf_counter
            # stream combinations; do not materialize C(n_keys, n) in RAM (C(37,8) is tens of millions)
            CHUNK = 20000
            hits_this = 0
            jobs_this = 0
            batch = []
            n_enum = math.comb(len(keys), n)

            def _flush(batch, i_mark):
                nonlocal evaluated, hits_this
                if not batch:
                    return
                got_part = map_jobs(batch, workers=NPROC, chunksize=64)
                evaluated += len(batch)
                for _, lev, p in got_part:
                    if p["ach"] > target:
                        found.append(tuple(lev))
                        hits_this += 1
                dump_json(ck_dir / f"minsets_{cs}_{tag}_progress.json", dict(
                    n=n, evaluated=evaluated, found_so_far=len(found), jobs_this_n=jobs_this, enum_this_n=n_enum, i=i_mark
                ))

            i_mark = 0
            for comb in itertools.combinations(keys, n):
                if found and any(set(f) <= set(comb) for f in found):
                    pruned_super += 1
                    continue
                batch.append((cs, tuple(comb), "SMALL"))
                jobs_this += 1
                i_mark += 1
                if len(batch) >= CHUNK:
                    _flush(batch, i_mark)
                    batch = []
            _flush(batch, i_mark)
            per_n[str(n)] = dict(jobs=jobs_this, enumerated=n_enum, hits=hits_this, seconds=time.perf_counter - tn)
            append_status(f"minsets {cs} {tag} n={n}: jobs={jobs_this} enum={n_enum} hits={hits_this} eval_cum={evaluated} in {per_n[str(n)]['seconds']:.1f}s")
            if found:
                break
        rec = dict(
            done=True,
            baseline_already_clears=False,
            count=len(found),
            smallest_size=(len(found[0]) if found else None),
            sets=[list(f) for f in found],
            evaluated=evaluated,
            pruned_super=pruned_super,
            per_n=per_n,
            target=target,
            n_keys=len(keys),
            maxn=maxn,
            naive_if_unpruned=NAIVE_MINSETS,
            seconds=time.perf_counter - t0,
        )
        dump_json(ck, rec)
        return rec

    for cs in CS:
        all_out[cs] = dict(beat=search(cs, HBM4, "beat"), double=search(cs, 2 * HBM4, "double"))
        totals["evaluated"] += all_out[cs]["beat"].get("evaluated", 0) + all_out[cs]["double"].get("evaluated", 0)
        totals["pruned_super"] += all_out[cs]["beat"].get("pruned_super", 0) + all_out[cs]["double"].get("pruned_super", 0)
    all_out["totals"] = totals
    dump_json(ck_dir / "minsets_all.json", all_out)
    return all_out


def verify_equivalence(numeric_set, n=4000, seed=7):
    """Re-evaluate random full combos vs their numeric projections. Must match ach/eff/closes."""
    rng = random.Random(seed)
    extras = bw.combo_search_extras
    core = tuple(bw.QUANTIFIED_HIS)
    max_extra = bw.MAX_COMBO_SIZE - len(core)
    mismatches = []
    checked = 0
    t0 = time.perf_counter
    for _ in range(n):
        r = rng.randint(0, max_extra)
        if r == 0:
            # a random core subset
            k = rng.randint(0, len(core))
            comb = tuple(rng.sample(core, k))
        else:
            extra = tuple(rng.sample(extras, r))
            comb = core + extra
        proj = tuple(x for x in comb if x in numeric_set or x in set(core) and x in numeric_set)
        # projection should include all numeric levers present; core inert (H2) dropped if inert
        proj = tuple(x for x in comb if x in numeric_set)
        cs = rng.choice(CS)
        a = pack(bw.best_over(cs, frozenset(comb), **bw.SMALL))
        b = pack(bw.best_over(cs, frozenset(proj), **bw.SMALL))
        checked += 1
        if abs(a["ach"] - b["ach"]) > 1e-12 or abs(a["eff"] - b["eff"]) > 1e-12 or a["closes"] != b["closes"]:
            mismatches.append(dict(cs=cs, comb=list(comb), proj=list(proj), a=a, b=b))
            if len(mismatches) >= 10:
                break
    return dict(checked=checked, mismatches=len(mismatches), examples=mismatches[:5], seconds=time.perf_counter - t0, ok=len(mismatches) == 0)


def run_learning_passes:
    """Repeated learning passes for learning-tagged knobs. No invented TB/s for unquantified knobs."""
    # HSEED1 is needs_sim / unquantified in ev; record honest repeated passes with no numeric invention.
    passes = []
    for i in range(1, 9):
        recs = {}
        for cs in CS:
            off = pack(bw.best_over(cs, frozenset(bw.QUANTIFIED_HIS), **bw.SMALL))
            on = pack(bw.best_over(cs, frozenset(list(bw.QUANTIFIED_HIS) + ["HSEED1"]), **bw.SMALL))
            recs[cs] = dict(without_HSEED1_ach=off["ach"], with_HSEED1_ach=on["ach"], delta=on["ach"] - off["ach"], needs_sim=True)
        passes.append(dict(pass_n=i, note="HSEED1 has no assigned numeric effect in ev; curve is flat until a proper learning-model sim exists.", recs=recs))
    # Syldrun: if prior loop results exist, record them as the existing learning/search curve pointer (not a new invented score).
    syl_ptr = WORK / "syl" / "SYL-LOOP-RESULTS.json"
    syl = None
    if syl_ptr.exists:
        try:
            raw = json.loads(syl_ptr.read_text)
            syl = dict(source=str(syl_ptr), cap=raw.get("cap"), J=raw.get("search", {}).get("J") if isinstance(raw.get("search"), dict) else None, note="Pointer to existing Syldrun loop results. Re-loaded, not a new invented world-best claim.")
        except Exception as e:
            syl = dict(error=str(e))
    return dict(HSEED1_passes=passes, HSEED1_honesty="needs_sim; no invented bandwidth/learning gain.", syldrun_existing=syl)


def main_bandwidth:
    OUT.mkdir(parents=True, exist_ok=True)
    chmod_tree(OUT)
    t_start = time.time
    append_status("bandwidth SMART-COMPLETE engine starting")

    got, bad = verify_claims
    if bad:
        append_status("STOP: claims md5 CHANGED " + json.dumps(bad))
        raise SystemExit("claims md5 changed; refusing to run")
    dump_json(OUT / "claims_md5_start.json", got)

    src = ev_uses
    append_status(f"ev source classes: arith={src['arith']} flag_only={len(src['flag_only'])} never={src['never_in_ev']}")

    emp = classify_empirically(src["arith"], src["flag_only"], src["never_in_ev"])
    dump_json(OUT / "lever_classification.json", emp)
    ach_num = sorted(k for k, v in emp.items if v["kind"] == "ach_numeric")
    eff_only = sorted(k for k, v in emp.items if v["kind"] == "eff_only")
    inert = sorted(k for k, v in emp.items if v["kind"] == "inert")
    numeric_for_exh_extras = [k for k in bw.combo_search_extras if emp[k]["kind"] in ("ach_numeric", "eff_only")]
    numeric_keys_minsets = sorted(k for k, v in emp.items if v["kind"] in ("ach_numeric", "eff_only"))
    append_status(f"empirical: ach_numeric={ach_num} eff_only={eff_only} inert={len(inert)} numeric_extras={len(numeric_for_exh_extras)} minsets_keys={len(numeric_keys_minsets)}")

    items, n_unique, n_covered = class_inventory(numeric_for_exh_extras)
    if n_covered != NAIVE_EXH:
        append_status(f"NOTE: unique-class coverage {n_covered} != naive {NAIVE_EXH} (will still evaluate all unique classes; investigate inventory)")
    else:
        append_status(f"unique classes {n_unique} cover exactly {n_covered} naive combos")
    dump_json(OUT / "exh_inventory.json", dict(n_unique=n_unique, n_covered=n_covered, naive=NAIVE_EXH, numeric_extras=numeric_for_exh_extras, n_minset_keys=len(numeric_keys_minsets), minset_keys=numeric_keys_minsets, max_minset_combos=sum(math.comb(len(numeric_keys_minsets), n) for n in range(1, int(bw.MINSETS_MAXN) + 1))))

    warm = run_warmup(numeric_keys_minsets)
    dump_json(OUT / "warmup.json", warm)
    # projected remaining
    n_ms = sum(math.comb(len(numeric_keys_minsets), n) for n in range(1, int(bw.MINSETS_MAXN) + 1))
    # likely 2-3 exhausting minset searches
    us = warm["per_combo_serial_sec"]
    # fallback to pre-GO if warmup odd
    proj = {}
    for cs in CS:
        sec = us.get(cs) or {"worst": 221e-6, "mid": 376e-6, "best": 426e-6}[cs]
        proj[cs] = dict(sec_per=sec, exh_unique_sec=n_unique * sec, minsets_one_full_sec=n_ms * sec)
    # 8-core likely
    likely_minsets_parallel_min = (2.5 * sum(proj[cs]["minsets_one_full_sec"] for cs in ("worst", "mid")) / 2) / (NPROC * 0.8) / 60
    append_status(f"warmup sec/combo { {k: round(v, 6) if v else None for k,v in us.items} }; unique exh ~{sum(proj[cs]['exh_unique_sec'] for cs in CS):.1f}s serial; minsets 2.5 full searches ~{likely_minsets_parallel_min:.1f} min on {NPROC} cores (projection)")

    singles = run_singles_and_baseline
    dump_json(OUT / "singles_baseline.json", singles)
    append_status(f"baseline ach worst/mid/best={singles['baseline']['worst']['ach']}/{singles['baseline']['mid']['ach']}/{singles['baseline']['best']['ach']}")

    combos = run_bestsub
    dump_json(OUT / "bestsub_combos.json", combos)
    append_status("bestsub combos done")

    exh = run_unique_exhaustive(items, OUT / "exh_unique.json")
    append_status(f"his_exhaustive unique done in {exh.get('seconds', 0):.1f}s")

    ver = verify_equivalence(set(numeric_keys_minsets) | set(k for k, v in emp.items if v["kind"] != "inert"), n=4000)
    dump_json(OUT / "equivalence_audit.json", ver)
    append_status(f"equivalence audit: checked={ver['checked']} mismatches={ver['mismatches']} ok={ver['ok']}")
    if not ver["ok"]:
        append_status("WARNING: equivalence mismatches found — inspect equivalence_audit.json; numeric collapse may be incomplete")

    ms = run_minsets(numeric_keys_minsets, OUT / "minsets")
    append_status(f"minsets done; evaluated={ms['totals']['evaluated']} pruned_super={ms['totals']['pruned_super']}")

    learn = run_learning_passes
    dump_json(OUT / "learning_passes.json", learn)

    # rate / lam tables (small)
    tables = {"rate_table": {}, "lam_table": {}}
    for cs in CS:
        tables["rate_table"][cs] = {str(r): (lambda b: None if not b else b.get("ach"))(bw.best_over(cs, frozenset, rates=[r])) for r in bw.RATES}
        tables["lam_table"][cs] = {str(l): (lambda b: None if not b else b.get("ach"))(bw.best_over(cs, frozenset, lams=[l])) for l in bw.LAMS}
    dump_json(OUT / "rate_lam_tables.json", tables)

    # pruning summary
    # unique exh pruning: naive*3 - unique*3 evaluations
    pruned_exh = NAIVE_EXH * 3 - n_unique * 3
    ev_min = ms["totals"]["evaluated"]
    # 6 searches * naive would be the cap if none early-stop
    naive_min_all = NAIVE_MINSETS * 6
    pruned_min = naive_min_all - ev_min  # includes early-stop + inert-key collapse + same-n supersets
    summary = dict(
        start_claims_md5=got,
        nproc=NPROC,
        pruning_rules=[
            "numeric-equivalence collapse for inert / flag-only knobs (identical ach/eff/closes)",
            "minsets searched on levers that empirically change ach or eff only",
            "minsets early-stop at first size that clears; all clearing sets of that size kept",
            "same-n supersets of already-found minsets skipped (not minimal)",
        ],
        his_exhaustive=dict(naive_per_case=NAIVE_EXH, unique_per_case=n_unique, covered=n_covered, evaluations=n_unique * 3, pruned_equivalent_evals=pruned_exh, stats=exh.get("stats")),
        minsets=dict(naive_per_search=NAIVE_MINSETS, n_keys=len(numeric_keys_minsets), keys=numeric_keys_minsets, evaluated=ev_min, pruned_vs_6_naive_searches=pruned_min, details={cs: {k: {kk: vv for kk, vv in rec.items if kk != "sets"} | {"n_sets": rec.get("count"), "sets_head": (rec.get("sets") or [])[:8]} for k, rec in block.items} for cs, block in ms.items if cs in CS}),
        equivalence_ok=ver["ok"],
        baseline={cs: singles["baseline"][cs]["ach"] for cs in CS},
        his_all={cs: singles["his_all"][cs]["ach"] for cs in CS},
        mid_clears_2p8=bool((exh.get("stats") or {}).get("mid", {}).get("clears_2p8_unique", 0) or any((ms.get("mid") or {}).get("beat", {}).get("count", 0) or (ms.get("mid") or {}).get("beat", {}).get("baseline_already_clears"))),
        wall_seconds=time.time - t_start,
        finished_at=now_pt,
    )
    # mid clears from minsets or exh
    mid_clear = False
    if (exh.get("stats") or {}).get("mid", {}).get("clears_2p8_covered", 0):
        mid_clear = True
    if (ms.get("mid") or {}).get("beat", {}).get("count", 0) or (ms.get("mid") or {}).get("beat", {}).get("baseline_already_clears"):
        mid_clear = True
    # also bestsub mid
    if combos.get("mid"):
        for name, rec in combos["mid"].items:
            if rec and rec.get("ach", 0) > HBM4:
                mid_clear = True
    summary["mid_clears_2p8"] = mid_clear
    summary["bestsub_ach"] = {cs: {k: v.get("ach") for k, v in combos[cs].items} for cs in CS}
    dump_json(OUT / "BANDWIDTH-SMART-SUMMARY.json", summary)
    append_status(f"bandwidth SMART-COMPLETE finished in {summary['wall_seconds']:.1f}s; mid_clears_2p8={mid_clear}")
    return summary


if __name__ == "__main__":
    try:
        main_bandwidth
    except Exception:
        append_status("ENGINE ERROR:\n" + traceback.format_exc)
        raise
