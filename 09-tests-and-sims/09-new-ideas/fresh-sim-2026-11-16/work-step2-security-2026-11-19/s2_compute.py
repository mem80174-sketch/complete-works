#!/usr/bin/env python3
""": safety areas on SEPARATE dedicated compute vs compute SHARED with Syldrun's main work. REAL measurements on this box with process pools, CPU pinning (sched_setaffinity), nice and rlimits as stand-ins.
Syldrun job = the real Lane A cell (from the working copy). Safety-area stand-ins = benign busy loops (a trapped threat held in the endless core / parallel worlds) plus a real mark-check monitor.
Load levels: worst = 16 busy processes + memory, mid = 4, best = 1. Nothing here touches the network, other users' files or the box's real services; every child dies at the end of its window."""
import os, sys, time, json, math, random, multiprocessing as mp, hashlib, resource, statistics as st
W0 = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, W0)
NC = os.cpu_count() or 8
WIN = 6.0
LEVELS = {"best": dict(procs=1, mb=16), "mid": dict(procs=4, mb=48), "worst": dict(procs=16, mb=64)}
def _pin(cores):
    if cores: os.sched_setaffinity(0, set(cores))
def _limits(mb_cap):
    """cap = what the process already maps (it was forked from a big parent) + mb_cap of NEW memory"""
    if mb_cap:
        vm = int([l for l in open("/proc/self/status") if l.startswith("VmSize")][0].split()[1]) * 1024
        resource.setrlimit(resource.RLIMIT_AS, (vm + mb_cap * 1024 * 1024, vm + mb_cap * 1024 * 1024))
def busy(cores, nice, mb, mb_cap, stop_at, gate=None, slot=None):
    """a trapped threat: busy loop (hash chain) holding some memory. gate: shared Value 0/1 read each loop (the cross-talk sender toggles it)."""
    _pin(cores); os.nice(nice) if nice else None
    try:
        _limits(mb_cap); hold = bytearray(mb * 1024 * 1024)
        for i in range(0, len(hold), 4096): hold[i] = 1
    except MemoryError: hold = b""
    h = b"x"
    while time.time() < stop_at:
        if gate is not None and not gate.value: time.sleep(0.002); continue
        for _ in range(2000): h = hashlib.sha256(h).digest()
def monitor(cores, nice, mb_cap, stop_at, q):
    """the safety area's own work: the real mark registry marks + checks 100 KB items; reports jobs done"""
    _pin(cores); os.nice(nice) if nice else None
    import s2_marks as M
    _limits(mb_cap)
    reg = M.Registry(); n = 0; body = os.urandom(100_000); t0 = time.time()
    while time.time() < stop_at:
        it = M.Item(f"i{n}", body, "local"); reg.mark(it, M.KINDS); reg.check(it); n += 1; reg.items.clear()
    q.put(("monitor", n, time.time() - t0))
_G = {}
def _init():
    """load the real Lane A cell once in the parent (children inherit it by fork) and take the reference answer"""
    import s2_framework as F, s2_syl as Y
    from lane_util import lane_A
    fm = Y.load_models(); sel = {("decode-70B-b256-8k", "mid")}
    _G.update(Y=Y, fm=fm, lane_A=lane_A, sel=sel, ref=hashlib.sha256(repr(Y.run_cells(fm, lane_A, sel=sel)).encode()).hexdigest())
def syldrun(cores, stop_at, q, record_ts=False):
    _pin(cores); Y, fm, lane_A, sel, ref = _G["Y"], _G["fm"], _G["lane_A"], _G["sel"], _G["ref"]; lat = []; ts = []; ok = bad = 0
    while time.time() < stop_at:
        t = time.perf_counter(); r = Y.run_cells(fm, lane_A, sel=sel); d = time.perf_counter() - t
        lat.append(d); ts.append(time.time())
        if hashlib.sha256(repr(r).encode()).hexdigest() == ref: ok += 1
        else: bad += 1
    q.put(("syl", lat, ts if record_ts else [], ok, bad, ref))
def run_window(cfg, lvl, crosstalk=False, quiet=False, seed=1):
    """cfg: dict(name, syl_cores, safe_cores, nice, cap_mb, max_procs). returns dict of measurements for one window"""
    L = LEVELS[lvl]; q = mp.Queue(); stop_at = time.time() + WIN
    syl = mp.Process(target=syldrun, args=(cfg["syl_cores"], stop_at, q, crosstalk)); syl.start()
    procs = []; gate = mp.Value("i", 1) if crosstalk else None
    if not quiet:
        n = min(L["procs"], cfg.get("max_procs") or 999)
        for i in range(n): p = mp.Process(target=busy, args=(cfg["safe_cores"], cfg["nice"], L["mb"], cfg["cap_mb"], stop_at, gate)); p.start(); procs.append(p)
    mon = mp.Process(target=monitor, args=(cfg["safe_cores"], cfg["nice"], cfg["cap_mb"], stop_at, q)); mon.start()
    t_start = time.time()
    if crosstalk and not quiet:
        _rb = random.Random(seed); bits = [_rb.randint(0, 1) for _ in range(int(WIN / 0.25))]
        for i, b in enumerate(bits):
            gate.value = b
            while time.time() < t_start + (i + 1) * 0.25: time.sleep(0.005)
        gate.value = 1
    res = {}
    for _ in range(2):
        m = q.get(timeout=120); res[m[0]] = m
    for p in procs + [mon, syl]: p.join(timeout=10); p.terminate() if p.is_alive() else None
    s = res["syl"]; lat = sorted(s[1]); n = len(lat)
    out = dict(ops=n, per_s=n / WIN, p50=lat[n // 2] * 1e3 if n else None, p99=lat[int(n * .99)] * 1e3 if n else None, ok=s[3], bad=s[4], mon_jobs=res["monitor"][1] / res["monitor"][2])
    if crosstalk and not quiet: out["bits"] = bits; out["ts"] = s[2]; out["lat"] = s[1]; out["t_start"] = t_start
    return out
def decode_channel(o):
    """receiver (in Syldrun's process) decodes the sender's bits from Syldrun's own latencies: per-slot mean latency vs the median slot mean"""
    bits, ts, lat, t0 = o["bits"], o["ts"], o["lat"], o["t_start"]; slots = {}
    for t_, d in zip(ts, lat):
        i = int((t_ - t0) / 0.25)
        if 0 <= i < len(bits): slots.setdefault(i, []).append(d)
    idx = sorted(slots); 
    if len(idx) < 8: return dict(ber=None, cap=None)
    means = {i: sum(slots[i]) / len(slots[i]) for i in idx}; thr = st.median(means.values())
    # sender 'busy' (1) should slow Syldrun; take the better of the two polarities (attacker would calibrate)
    err = sum((means[i] > thr) != bool(bits[i]) for i in idx) / len(idx); err = min(err, 1 - err)
    H = lambda p: 0 if p in (0, 1) else -(p * math.log2(p) + (1 - p) * math.log2(1 - p))
    return dict(ber=err, cap_bits_per_slot=max(0.0, 1 - H(err)), slots=len(idx))
CONFIGS = [
 dict(name="C0 shared, no limits (same cores, same pool)", syl_cores=None, safe_cores=None, nice=0, cap_mb=0, max_procs=None, dedicated=0),
 dict(name="C1 shared + limits (nice 19, 256 MB cap each, max 4 procs)", syl_cores=None, safe_cores=None, nice=19, cap_mb=256, max_procs=4, dedicated=0),
 dict(name="C2 separate: 1 dedicated core + limits", syl_cores=list(range(0, NC - 1)), safe_cores=[NC - 1], nice=0, cap_mb=256, max_procs=None, dedicated=1),
 dict(name="C3 separate: 2 dedicated cores + limits", syl_cores=list(range(0, NC - 2)), safe_cores=[NC - 2, NC - 1], nice=0, cap_mb=256, max_procs=None, dedicated=2),
 dict(name="C4 separate: 4 dedicated cores + limits", syl_cores=list(range(0, NC - 4)), safe_cores=list(range(NC - 4, NC)), nice=0, cap_mb=256, max_procs=None, dedicated=4),
]
if __name__ == "__main__":
    mp.set_start_method("fork"); _init(); out = dict(NC=NC, WIN=WIN, levels=LEVELS, configs=[], quiet={}); t0 = time.time()
    base = run_window(CONFIGS[0], "best", quiet=True); out["quiet_shared"] = {k: v for k, v in base.items() if k not in ("bits", "ts", "lat")}
    for c in CONFIGS:
        qm = run_window(c, "best", quiet=True); out["quiet"][c["name"]] = {k: v for k, v in qm.items() if k not in ("bits", "ts", "lat")}
        row = dict(cfg={k: v for k, v in c.items()}, levels={}, crosstalk={})
        for lvl in ("best", "mid", "worst"):
            reps = [run_window(c, lvl) for _ in range(2)]; reps = [{k: v for k, v in r.items() if k not in ("bits", "ts", "lat")} for r in reps]
            row["levels"][lvl] = reps
            x = [run_window(c, lvl, crosstalk=True, seed=s) for s in (1,)]; row["crosstalk"][lvl] = [decode_channel(o) for o in x]
        out["configs"].append(row); print("done", c["name"], round(time.time() - t0), flush=True)
        json.dump(out, open(W0 + "/ck/compute_results.json", "w"), default=str)
    out["wall"] = time.time() - t0; json.dump(out, open(W0 + "/ck/compute_results.json", "w"), default=str); os.chmod(W0 + "/ck/compute_results.json", 0o600)
