"""Persisted learning: the observers' learned state carries over between runs (). Original code, stdlib only.

The words (verbatim, , 6:01 PM 18 Nov 2026): "."
Earlier words this builds on:  "";  "";
 "".
What is saved: the observer's and every sub-observer's counts, the brains' learned table (fed one way by the observer), the job router's history, and a run counter. What is NOT saved: keys, memory, clouds, sealed links, shadows' ciphertext (a
carried shadow is rebuilt over the sealed link at the start of a run). The file is plain counts, checksummed (and keyed-MAC'd when a key is given), written atomically with one previous copy kept; a corrupt, edited, oversize or
wrong-version file is REFUSED and the run starts fresh (it never loads silently wrong). Only the observer->brains one-way feed may use what was learned ().
Learning-run command (the 4 extra runs happen later, on the word):  python3 -m swstack.learning --store PATH --runs 4 --case worst"""
from __future__ import annotations
import hashlib, hmac, json, os, tempfile, time

VERSION = 1
MAX_BYTES = 16 * 1024 * 1024
MAX_KEYS = 1_000_000

def _digest(payload_text: str, key: bytes | None) -> str:
    if key:
        return "mac:" + hmac.new(hashlib.blake2b(key, digest_size=32).digest, payload_text.encode, hashlib.sha256).hexdigest
    return "sum:" + hashlib.blake2b(payload_text.encode, digest_size=32).hexdigest

class LearnedStore:
    """One file of learned state. save is atomic and keeps the previous copy at <path>.prev; load returns (state or None, status)."""
    def __init__(self, path: str, key: bytes | str | None = None):
        self.path = str(path); self.key = key.encode if isinstance(key, str) else key
        if self.key is not None and not self.key:
            raise ValueError("an empty key is not a key")
    def save(self, state: dict) -> str:
        text = json.dumps(state, sort_keys=True, separators=(",", ":"))
        env = json.dumps({"v": VERSION, "payload": text, "check": _digest(text, self.key)})
        d = os.path.dirname(os.path.abspath(self.path)); os.makedirs(d, exist_ok=True)
        if os.path.exists(self.path):
            os.replace(self.path, self.path + ".prev")
        fd, tmp = tempfile.mkstemp(dir=d, prefix=".learn-", suffix=".tmp")
        try:
            with os.fdopen(fd, "w") as f:
                f.write(env); f.flush; os.fsync(f.fileno)
            os.replace(tmp, self.path)
        except BaseException:
            if os.path.exists(tmp): os.unlink(tmp)
            raise
        return self.path
    def _read(self, path):
        if not os.path.exists(path):
            return None, "fresh: no saved learning"
        if os.path.getsize(path) > MAX_BYTES:
            return None, "refused: file too large"
        try:
            env = json.load(open(path))
            if env.get("v") != VERSION:
                return None, "refused: wrong version"
            text = env["payload"]
            if not hmac.compare_digest(str(env["check"]), _digest(text, self.key)):
                return None, "refused: checksum or key does not match (edited, corrupt or wrong key)"
            st = json.loads(text)
            n = sum(len(st.get("observer", {}).get("counts", {})) for _ in (0,)) + len(st.get("brains", {}).get("learned", {}))
            if n > MAX_KEYS:
                return None, "refused: too many keys"
            return st, "ok"
        except (ValueError, KeyError, TypeError, OSError) as e:
            return None, f"refused: unreadable ({type(e).__name__})"
    def load(self):
        st, status = self._read(self.path)
        if st is None and status.startswith("refused") and os.path.exists(self.path + ".prev"):
            st2, s2 = self._read(self.path + ".prev")
            if st2 is not None:
                return st2, "ok (previous copy; the latest file was refused)"
        return st, status

def capture(pool, job_router=None, runs: int | None = None) -> dict:
    """Plain-data snapshot of everything learned: main observer, each sub-observer, the brains' learned table, the job router."""
    obs = pool.observer.export_state
    if runs is not None:
        obs["runs"] = int(runs)
    st = {"observer": obs,
          "subs": {str(b): {"area": sorted(s.area), "state": s.export_state} for b, s in pool.subs.items},
          "brains": {"learned": {str(k): int(n) for k, n in getattr(pool, "learned", {}).items}, "learned_seen": int(getattr(pool, "learned_seen", 0))}}
    if job_router is not None:
        st["job_router"] = {"scores": {m: list(d) for m, d in job_router._scores.items}, "work": list(job_router._work), "est": {str(k): list(v) for k, v in job_router._est.items}}
    return st

def restore(pool, state: dict, job_router=None) -> dict:
    """Load a saved snapshot into a fresh pool. A sub-observer whose brain is main again has its un-fed counts merged into the main observer (nothing learned is lost)."""
    pool.observer.import_state(state["observer"]); merged = restored = 0
    for b, rec in state.get("subs", {}).items:
        bid = int(b); sub = pool.subs.get(bid)
        if sub is not None and sorted(sub.area) == rec["area"]:
            sub.import_state(rec["state"]); restored += 1
        else:
            delta = {k: n - rec["state"]["fed"].get(k, 0) for k, n in rec["state"]["counts"].items if n - rec["state"]["fed"].get(k, 0)}
            if delta:
                pool.observer.receive_sub_feed(delta, sum(delta.values)); merged += 1
    br = state.get("brains", {})
    pool.learned = {k: int(n) for k, n in br.get("learned", {}).items}; pool.learned_seen = int(br.get("learned_seen", 0))
    if job_router is not None and "job_router" in state:
        j = state["job_router"]
        for m in ("plus", "times"):
            job_router._scores[m].clear; job_router._scores[m].extend(j["scores"].get(m, []))
        job_router._work.clear; job_router._work.extend(j["work"]); job_router._est = {k: list(v) for k, v in j["est"].items}
    return {"subs_restored": restored, "subs_merged": merged, "keys": len(pool.observer.counts), "runs": pool.observer.runs}

# ------------------------------------------------------------------ one learning run (what the extra runs call)
def _workload(case: str, seed: int):
    import random
    from .common import HOP_FAIL, N_INSTR
    n = {"worst": 20000, "middle": 2000, "best": 300}[case]; L = {"worst": 6000, "middle": 3000, "best": 1000}[case]
    r = random.Random(seed); w = [1.0 / (i + 1) ** 1.1 for i in range(n)]
    ids = r.choices(range(1, n + 1), weights=w, k=L)
    return n, HOP_FAIL[case], ids

def learning_run(store: LearnedStore, case: str = "worst", seed: int = 1, learn: bool = True, observers: int = 3) -> dict:
    """One run: load saved learning (if any), prewarm the short path from it, run the workload with the observer watching, feed the brains one way, save. learn=False runs the same workload cold and saves nothing."""
    from .memory import BrainPool, ObserverBrain
    from .fixtures import fixture_registry
    from .translator.pipeline import Translator, TranslationFailed
    from .translator.veins import RandomFaults
    import random
    n, hop_fail, ids = _workload(case, seed)
    pool = BrainPool; pool.set_mains(3 if observers >= 3 else max(1, observers))
    status, info = "cold (learning off)", {}
    load_s = save_s = 0.0
    if learn:
        _t = time.process_time; st, status = store.load
        if st is not None:
            info = restore(pool, st)
        load_s = time.process_time - _t
    reg = fixture_registry(n)
    T = Translator(reg, code="binary", mode="direct", check="domino", retries=2, faults=RandomFaults(hop_fail, random.Random(seed + 7)), observer=pool.observer if learn else None)
    names = [reg.name_of(i) for i in range(1, n + 1)]
    t0 = time.process_time; failed = 0; attempts = 0
    pre = T.prewarm(pool) if learn else 0                  # the carry-over cost is inside the timing
    for i in ids:
        try:
            _, a, _ = T.resolve(names[i - 1]); attempts += a
        except TranslationFailed:
            failed += 1; attempts += T.retries + 1
    cpu = time.process_time - t0; s = T.router.stats
    if learn:
        pool.observer.feed(pool); pool.sync_subs
        pool.observer.runs = getattr(pool.observer, "runs", 0) + 1
        _t = time.process_time; store.save(capture(pool, runs=pool.observer.runs)); save_s = time.process_time - _t
    return dict(case=case, seed=seed, learn=learn, status=status, restored=info, prewarmed=pre, lookups=len(ids), long=s.long, short=s.short, held=s.held,
                hops=s.hops, failed_lookups=failed, attempts=attempts, cpu_s=round(cpu, 4), load_s=round(load_s, 4), save_s=round(save_s, 4), runs_saved=(pool.observer.runs if learn else 0))

def main(argv=None) -> int:
    import argparse
    ap = argparse.ArgumentParser(prog="swstack.learning", description="Run the learning loop and persist what the observers learned.")
    ap.add_argument("--store", required=True); ap.add_argument("--runs", type=int, default=1); ap.add_argument("--case", choices=("worst", "middle", "best"), default="worst")
    ap.add_argument("--seed", type=int, default=1); ap.add_argument("--key")
    a = ap.parse_args(argv); st = LearnedStore(a.store, a.key)
    for k in range(a.runs):
        print(json.dumps(learning_run(st, a.case, a.seed + k)))
    return 0

if __name__ == "__main__":
    raise SystemExit(main)
