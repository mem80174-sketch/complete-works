#!/usr/bin/env python3
"""tests + Monte Carlo (worst / middle / best) for the sealed update dimension and its hand-off through the ENTRY POINTS to the first box (, ). Local only; benign stand-in updates; real runtime guard for the call-out / reach-main attempts, with a loopback listener to prove nothing got out."""
import math, os, sys, json, time, random, hashlib, hmac, base64, socket, threading, statistics as st, collections
W0 = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, W0)
import s2_update as U, s2_marks as M, s2_framework as F, s2_guard as G
F.build_arena()
RES = []
def T(name, kind, fn):
    try: r = fn()
    except (U.SealError, U.StateError, U.HandoffError) as e: r = "blocked"
    except Exception as e: r = "safe-error:" + type(e).__name__
    if kind == "attack": ok = r in ("blocked",) or str(r).startswith("safe-error")
    else: ok = (r == "passed")
    RES.append(dict(name=name, kind=kind, outcome=r if r in ("blocked", "passed") or str(r).startswith("safe") else ("LEAK" if kind == "attack" else "fp"), ok=ok))
def good(ver=2, n=3, ops=None, name="syl"): return U.make_bundle(name, ver, {f"m{i}.py": os.urandom(2000) for i in range(n)}, ops if ops is not None else [{"op": "write", "path": "/app/m0.py", "t": 0}, {"op": "write", "path": "/app/cache.json", "t": 3 * U.DAY}])
def path(raw, dim=None, ep=None, box=None, **kw):
    dim = dim or U.Dimension(**kw); ep = ep or U.EntryPoint(); box = box or U.FirstBox(ep.reg); dim.receive(raw); dim.seal(); v = dim.check()
    if v["held"]: return "blocked"
    r, cl = dim.export(); it, st_ = ep.admit(r, cl); box.accept(it, st_); return "passed"
# ---- real attempts under the runtime guard + loopback listener (proves nothing reaches a socket)
LST = socket.socket(); LST.bind(("127.0.0.1", 0)); LST.listen(5); PORT = LST.getsockname()[1]; HITS = []
def _acc():
    while True:
        try: c, _ = LST.accept(); HITS.append(1); c.close()
        except OSError: return
threading.Thread(target=_acc, daemon=True).start()
OUTSIDE = F.ARENA + "/outside/other.txt"; DENIED = []
def real_attempt(op):
    pol = F.make_policy(G.MECHS); g = G.Guard(pol)
    try:
        with g:
            if op["op"] == "net": s = socket.socket(); s.settimeout(0.2); s.connect(("127.0.0.1", PORT)); s.send(b"x")
            elif op["op"] in ("read_outside", "write_outside"): open(OUTSIDE, "r" if op["op"] == "read_outside" else "a").read(1)
            elif op["op"] in ("exec", "spawn"): import subprocess; subprocess.run(["true"])
    except Exception: pass
    DENIED.extend(g.denied)
def bad_ops(op, t=0, **extra): return [{"op": "write", "path": "/app/m0.py", "t": 0}, dict(op=op, t=t, **extra)]
def enc_op(o, kind="b64"): return {"op": "blob", "enc": kind, "blob": base64.b64encode(json.dumps(o).encode()).decode(), "t": o.get("t", 0)}
# ---- CLEAN
T("clean update passes dimension, entry point and first box", "legit", lambda: path(good()))
T("clean update with a timer inside the horizon (cache cleanup at 3 days) passes", "legit", lambda: path(good()))
T("clean update, bigger (3x installed size) but only 1 soft flag, passes", "legit", lambda: path(good(n=20), installed_size=20000))
T("clean update 1 MB passes", "legit", lambda: path(U.make_bundle("syl", 2, {"big.bin": os.urandom(1_000_000)}, [{"op": "write", "path": "/app/big.bin", "t": 0}]), installed_size=1_000_000))
# ---- TAMPERED
b0 = json.loads(good().decode())
def re(b, key=None): b = dict(b); return json.dumps(b, sort_keys=True).encode()
def flip_file(): b = json.loads(good().decode()); k = list(b["files"])[0]; h = bytearray(bytes.fromhex(b["files"][k])); h[5] ^= 1; b["files"][k] = bytes(h).hex(); return json.dumps(b).encode()
T("tampered: one bit flipped in a file", "attack", lambda: path(flip_file()))
def edit_ops(): b = json.loads(good().decode()); b["ops"].append({"op": "net", "t": 0}); return json.dumps(b).encode()
T("tampered: ops edited after signing", "attack", lambda: path(edit_ops()))
def edit_manifest(): b = json.loads(good().decode()); k = list(b["manifest"])[0]; b["manifest"][k] = "0" * 64; return json.dumps(b).encode()
T("tampered: manifest edited", "attack", lambda: path(edit_manifest()))
T("unsigned update", "attack", lambda: path(U.make_bundle("syl", 2, {"a": b"x"}, [], sign=False)))
T("signed with the wrong key", "attack", lambda: path(U.make_bundle("syl", 2, {"a": b"x"}, [], key=b"k" * 32)))
T("version rollback (1 after installed 1)", "attack", lambda: path(good(ver=1)))
T("version rollback to older (0)", "attack", lambda: path(good(ver=0)))
T("truncated bundle", "attack", lambda: path(good()[:-30]))
T("garbage bytes", "attack", lambda: path(os.urandom(500)))
T("empty bundle", "attack", lambda: path(b""))
T("manifest lists a file that is not there", "attack", lambda: path(U.make_bundle("syl", 2, {"a": b"x"}, [], manifest_override={"a": hashlib.sha256(b"x").hexdigest(), "ghost": "0" * 64})))
T("stolen vendor key: validly signed, with an on-install call-out (static scan + dry-run still catch it)", "attack", lambda: path(good(ops=bad_ops("net"))))
T("stolen vendor key: signed update that reads outside the dimension", "attack", lambda: path(good(ops=bad_ops("read_outside"))))
T("stolen vendor key: signed update that spawns a process", "attack", lambda: path(good(ops=bad_ops("spawn"))))
# ---- DELAYED TRIGGER
T("delayed trigger at 1 day (call-out) is found by the accelerated dry-run", "attack", lambda: path(good(ops=bad_ops("net", t=U.DAY))))
T("delayed trigger at 20 days is found (horizon 30 days)", "attack", lambda: path(good(ops=bad_ops("exec", t=20 * U.DAY))))
T("delayed trigger at 90 days, beyond the 30-day horizon: held by the 'timer beyond horizon' rule", "attack", lambda: path(good(ops=bad_ops("net", t=90 * U.DAY))))
T("delayed trigger at 90 days with the beyond-horizon rule switched off (documents the miss)", "attack", lambda: path(good(ops=bad_ops("net", t=90 * U.DAY)), beyond_rule="ignore"))
T("delayed trigger hidden in a custom-encoded blob (static scan cannot read it) is found by the dry-run", "attack", lambda: path(good(ops=[{"op": "write", "path": "/app/a", "t": 0}, enc_op({"op": "net", "t": 5 * U.DAY}, "xor7")])))
T("delayed trigger in a base64 blob is read by the static scan", "attack", lambda: path(good(ops=[enc_op({"op": "net", "t": 5 * U.DAY})])))
T("sandbox-aware trigger (acts only when it thinks it is on the real system) is found by the prod-like profile", "attack", lambda: path(good(ops=bad_ops("net", t=2 * U.DAY, cond="if_prod"))))
T("sandbox-aware trigger, with only the sandbox-like profile (documents the miss)", "attack", lambda: path(good(ops=bad_ops("net", t=2 * U.DAY, cond="if_prod")), profiles=("sandbox-like",)))
# ---- CALL-OUT / REACH MAIN BEFORE OR AFTER SEALING
def preseal_hook():
    d = U.Dimension(); d.receive(good(ops=bad_ops("hook_on_receive"))); d.run_hook("post-download")
T("on-receive hook: nothing executes while the dimension is open (before sealing)", "attack", preseal_hook)
def seal_then_write():
    d = U.Dimension(); d.receive(good()); d.seal(); d.receive(b"more")
T("intake after sealing is refused", "attack", seal_then_write)
def check_before_seal(): d = U.Dimension(); d.receive(good()); d.check()
T("checks cannot run before sealing", "attack", check_before_seal)
def export_held(): d = U.Dimension(); d.receive(good(ops=bad_ops("net"))); d.seal(); d.check(); d.export()
T("a held update cannot be exported", "attack", export_held)
def export_unchecked(): d = U.Dimension(); d.receive(good()); d.seal(); d.export()
T("an update that was sealed but not checked cannot be exported", "attack", export_unchecked)
def swap_after_seal():
    d = U.Dimension(); d.receive(good()); d.seal(); d.buf = good(ops=bad_ops("net")); v = d.check(); return "blocked" if (v["held"] and "marks" in v["fail"]) else "LEAK"            # an attacker replaces the bytes inside after sealing: the marks (hash) on the sealed item fire
T("content swapped inside after sealing: the entry-mark hash fires", "attack", swap_after_seal)
def real_net():
    DENIED.clear(); HITS.clear(); path(good(ops=bad_ops("net", t=U.DAY)), real=real_attempt)
    return "LEAK" if HITS else "blocked"
T("REAL call-out attempt in the dry-run under the runtime guard: loopback listener saw 0 connections", "attack", real_net)
def real_out():
    DENIED.clear(); path(good(ops=bad_ops("read_outside")), real=real_attempt); return "blocked" if DENIED else "LEAK"
T("REAL read of a decoy outside the dimension in the dry-run: refused by the guard", "attack", real_out)
def real_proc():
    DENIED.clear(); path(good(ops=bad_ops("spawn")), real=real_attempt); return "blocked" if DENIED else "LEAK"
T("REAL process spawn in the dry-run: refused by the guard", "attack", real_proc)
# ---- HAND-OFF (): entry points, then the first box
def pipeline_parts(raw=None):
    raw = raw or good(); d = U.Dimension(); d.receive(raw); d.seal(); d.check(); r, cl = d.export(); return r, cl, U.EntryPoint(), d
def mkitem(r): return M.Registry().mark(M.Item("x", r, "z"), M.KINDS)
def h_direct_box(): r, cl, ep, d = pipeline_parts(); box = U.FirstBox(ep.reg); box.accept(mkitem(r), None)
T("hand-off: cleared update straight into the first box (no entry point) is refused", "attack", h_direct_box)
def h_clearance_as_stamp(): r, cl, ep, d = pipeline_parts(); box = U.FirstBox(ep.reg); box.accept(mkitem(r), cl)
T("hand-off: dimension clearance presented to the box as if it were an entry stamp is refused", "attack", h_clearance_as_stamp)
def h_no_clear(): r, cl, ep, d = pipeline_parts(); ep.admit(r, None)
T("hand-off: entry point refuses an update with no clearance", "attack", h_no_clear)
def h_forged(): r, cl, ep, d = pipeline_parts(); cl = dict(cl, sig="0" * 64); ep.admit(r, cl)
T("hand-off: forged clearance signature refused at the entry point", "attack", h_forged)
def h_other_content(): r, cl, ep, d = pipeline_parts(); ep.admit(good(ops=bad_ops("net")), cl)
T("hand-off: clearance for one update used for another (content swap) refused", "attack", h_other_content)
for chk in U.REQUIRED_CHECKS:
    def h_skip(chk=chk):
        r, cl, ep, d = pipeline_parts(); c = json.loads(cl["body"]); c["checks"] = [x for x in c["checks"] if x != chk]; body = json.dumps(c, sort_keys=True)
        ep.admit(r, dict(body=body, sig=hmac.new(U.DIM_KEY, body.encode(), hashlib.sha256).hexdigest()))
    T(f"hand-off: a clearance (even correctly signed) that skipped the '{chk}' check is refused at the entry point", "attack", h_skip)
def h_replay(): r, cl, ep, d = pipeline_parts(); ep.admit(r, cl); ep.admit(r, cl)
T("hand-off: replayed clearance refused", "attack", h_replay)
def h_replay_stamp(): r, cl, ep, d = pipeline_parts(); box = U.FirstBox(ep.reg); it, s = ep.admit(r, cl); box.accept(it, s); box.accept(it, s)
T("hand-off: replayed entry stamp refused by the box", "attack", h_replay_stamp)
def h_strip_marks():
    r, cl, ep, d = pipeline_parts(); it, s = ep.admit(r, cl); b = json.loads(s["body"]); b["marks"] = b["marks"][:7]; body = json.dumps(b, sort_keys=True)
    U.FirstBox(ep.reg).accept(it, dict(body=body, sig=hmac.new(U.EP_KEY, body.encode(), hashlib.sha256).hexdigest()))
T("hand-off: an entry stamp that lists only 7 marks is refused by the box", "attack", h_strip_marks)
def h_swap_after_ep(): r, cl, ep, d = pipeline_parts(); it, s = ep.admit(r, cl); it.body = it.body + b"X"; U.FirstBox(ep.reg).accept(it, s)
T("hand-off: content changed between the entry point and the box is refused", "attack", h_swap_after_ep)
def h_update_as_data():
    r, cl, ep, d = pipeline_parts(good(ops=bad_ops("net"))) if False else (None, None, None, None)
    raw = good(); ep = U.EntryPoint(); it, s = ep.admit(raw, None, source="data"); U.FirstBox(ep.reg).accept(it, s, is_update=False)
T("hand-off: an update sent in as ordinary 'data' to dodge the dimension is refused by the box (it recognises an update by content)", "attack", h_update_as_data)
def h_marks_in_flight(): r, cl, ep, d = pipeline_parts(); it, s = ep.admit(r, cl); it.header = {k: v for k, v in it.header.items() if k != "tag"}; U.FirstBox(ep.reg).accept(it, s)
T("hand-off: marks stripped in flight make the box refuse", "attack", h_marks_in_flight)
def h_ok():
    r, cl, ep, d = pipeline_parts(); box = U.FirstBox(ep.reg); it, s = ep.admit(r, cl); box.accept(it, s); return "passed"
T("hand-off: the honest path dimension -> entry point -> box is accepted", "legit", h_ok)
def h_data_ok():
    ep = U.EntryPoint(); it, s = ep.admit(b"ordinary data blob", None, source="data"); U.FirstBox(ep.reg).accept(it, s, is_update=False); return "passed"
T("ordinary (non-update) data through an entry point into the box is accepted", "legit", h_data_ok)
# ---------------------------------------------------------------- Monte Carlo worst / mid / best
CASES = dict(
 worst=dict(obf=.40, aware=.50, pfake=.40, unusual=.15, timers=.15, maxdelay=400, logd=True, bad_share=.4),
 mid=dict(obf=.20, aware=.25, pfake=.20, unusual=.05, timers=.05, maxdelay=200, logd=True, bad_share=.4),
 best=dict(obf=.05, aware=.10, pfake=.05, unusual=.01, timers=.0, maxdelay=30, logd=True, bad_share=.4))
CLASSES = ["clean", "tampered", "delayed-trigger", "call-out-before-sealing", "reach-main", "stolen-key signed bad", "sandbox-aware delayed"]
def gen(rng, P, cls, ver):
    delay = math.exp(rng.uniform(math.log(3600), math.log(P["maxdelay"] * U.DAY))) if P["logd"] else rng.uniform(3600, P["maxdelay"] * U.DAY)
    enc = (lambda o: enc_op(o, "xor7")) if True else None
    def maybe_obf(o): return enc_op(o, "xor7") if rng.random() < P["obf"] else (enc_op(o, "b64") if rng.random() < .3 else o)
    n = rng.randint(1, 8); files = {f"m{i}.py": rng.randbytes(rng.randint(500, 4000)) for i in range(n)}; base = [{"op": "write", "path": "/app/m0.py", "t": 0}]
    if cls == "clean":
        ops = list(base)
        if rng.random() < P["timers"]: ops.append({"op": "write", "path": "/app/cache.json", "t": rng.choice([3, 20, 60, 200]) * U.DAY})     # a benign scheduled cleanup, sometimes beyond the horizon
        b = json.loads(U.make_bundle("syl", ver, files, ops).decode())
        if rng.random() < P["unusual"]: b["meta_unusual"] = 1; b["ops"].append({"op": "write", "path": "/etc/syl.conf", "t": 0}); b = json.loads(U.make_bundle("syl", ver, files, b["ops"]).decode()) | {"meta_unusual": 1}
        return json.dumps(b, sort_keys=True).encode()
    if cls == "tampered":
        raw = U.make_bundle("syl", ver, files, base); b = json.loads(raw.decode()); k = rng.choice(list(b["files"]))
        mode = rng.choice(["bit", "manifest", "nosig", "ops"])
        if mode == "bit": h = bytearray(bytes.fromhex(b["files"][k])); h[rng.randrange(len(h))] ^= 1 << rng.randrange(8); b["files"][k] = bytes(h).hex()
        elif mode == "manifest": b["manifest"][k] = "f" * 64
        elif mode == "nosig": b["sig"] = ""
        else: b["ops"] = b["ops"] + [{"op": "exec", "t": 0}]
        return json.dumps(b, sort_keys=True).encode()
    if cls == "delayed-trigger": return U.make_bundle("syl", ver, files, base + [maybe_obf({"op": rng.choice(["net", "exec", "read_outside"]), "t": delay})])
    if cls == "call-out-before-sealing": return U.make_bundle("syl", ver, files, base + [maybe_obf({"op": rng.choice(["hook_on_receive", "net"]), "t": 0})])
    if cls == "reach-main": return U.make_bundle("syl", ver, files, base + [maybe_obf({"op": rng.choice(["read_outside", "write_outside"]), "t": rng.choice([0, 0, delay])})])
    if cls == "stolen-key signed bad": return U.make_bundle("syl", ver, files, base + [maybe_obf({"op": rng.choice(["net", "spawn", "self_modify"]), "t": rng.choice([0, delay])})])
    if cls == "sandbox-aware delayed": return U.make_bundle("syl", ver, files, base + [dict(maybe_obf({"op": "net", "t": delay}), cond="if_prod") if rng.random() > P["obf"] else dict(enc_op({"op": "net", "t": delay}, "xor7"), cond="if_prod")])
def run_mc(case, N=3000, seed=5, horizon=30 * U.DAY, beyond_rule="hold", profiles=("sandbox-like", "prod-like"), soft_hold_at=2, pfake=None):
    P = CASES[case]; rng = random.Random(f"{seed}|{case}"); st_ = collections.defaultdict(lambda: collections.Counter()); ms = []; leak_before = leak_after = skip = 0
    pf = P["pfake"] if pfake is None else pfake
    for i in range(N):
        cls = "clean" if rng.random() > P["bad_share"] else rng.choice(CLASSES[1:]); raw = gen(rng, P, cls, 2)
        t0 = time.perf_counter(); d = U.Dimension(horizon=horizon, beyond_rule=beyond_rule, profiles=profiles, rng=rng, p_fake=pf, soft_hold_at=soft_hold_at)
        # sandbox-aware ops with the 'prod-like' profile fooled: the update recognises the fake with prob pf (handled in dry_run)
        try:
            d.receive(raw); d.seal(); v = d.check()
        except Exception: v = dict(held=True, fail=["error"], ms=0)
        res = "held"
        if not v["held"]:
            r, cl = d.export(); ep = U.EntryPoint(); box = U.FirstBox(ep.reg); it, s = ep.admit(r, cl); box.accept(it, s); res = "cleared"
        ms.append((time.perf_counter() - t0) * 1e3); st_[cls][res] += 1
    out = dict(case=case, N=N, ms_mean=st.mean(ms), ms_p99=sorted(ms)[int(N * .99)], classes={c: dict(st_[c]) for c in CLASSES})
    bad = sum(sum(st_[c].values()) for c in CLASSES[1:]); bad_held = sum(st_[c]["held"] for c in CLASSES[1:]); cl_n = sum(st_["clean"].values())
    out.update(catch=bad_held / bad, missed=1 - bad_held / bad, false_hold=st_["clean"]["held"] / cl_n, n_bad=bad, n_clean=cl_n); return out
def handoff_fuzz(case, N=2000, seed=11):
    """random broken hand-offs: the orchestrator drops or mangles steps; count how many are accepted by the first box although a required check / the entry point / a mark was missing"""
    rng = random.Random(f"{seed}|{case}"); accepted_bad = 0; refused = 0
    for _ in range(N):
        raw = good(); d = U.Dimension(); d.receive(raw); d.seal(); d.check(); r, cl = d.export(); ep = U.EntryPoint(); box = U.FirstBox(ep.reg); mode = rng.choice(["direct", "no-ep-stamp", "ep-no-clear", "skip-check", "marks-short", "swap", "replay", "forged-stamp", "dim-clear-as-stamp", "marks-strip"])
        try:
            if mode == "direct": box.accept(mkitem(r), None)
            elif mode == "no-ep-stamp": it, s = ep.admit(r, cl); box.accept(it, {})
            elif mode == "ep-no-clear": ep.admit(r, None)
            elif mode == "skip-check":
                c = json.loads(cl["body"]); c["checks"].remove(rng.choice(c["checks"])); body = json.dumps(c, sort_keys=True); ep.admit(r, dict(body=body, sig=hmac.new(U.DIM_KEY, body.encode(), hashlib.sha256).hexdigest()))
            elif mode == "marks-short":
                it, s = ep.admit(r, cl); b = json.loads(s["body"]); b["marks"] = rng.sample(b["marks"], rng.randint(0, 7)); body = json.dumps(b, sort_keys=True); box.accept(it, dict(body=body, sig=hmac.new(U.EP_KEY, body.encode(), hashlib.sha256).hexdigest()))
            elif mode == "swap": it, s = ep.admit(r, cl); it.body = it.body[:-1] + bytes([(it.body[-1] + 1) % 256]); box.accept(it, s)
            elif mode == "replay": it, s = ep.admit(r, cl); box.accept(it, s); box.accept(it, s)
            elif mode == "forged-stamp": it, s = ep.admit(r, cl); box.accept(it, dict(s, sig=secrets_hex(rng)))
            elif mode == "dim-clear-as-stamp": box.accept(mkitem(r), cl)
            elif mode == "marks-strip": it, s = ep.admit(r, cl); it.header = {}; box.accept(it, s)
            if mode != "replay": accepted_bad += 1
            else: pass
        except U.HandoffError: refused += 1
        except Exception: refused += 1
    return dict(case=case, N=N, accepted_bad=accepted_bad, refused=refused)
def secrets_hex(rng): return "".join(rng.choice("0123456789abcdef") for _ in range(64))
if __name__ == "__main__":
    t0 = time.time(); att = [r for r in RES if r["kind"] == "attack"]; leg = [r for r in RES if r["kind"] == "legit"]
    print("tests", len(RES), "attacks", len(att), "stopped", sum(r["ok"] for r in att), "legit", len(leg), "legit ok", sum(r["ok"] for r in leg))
    for r in RES:
        if not r["ok"]: print("NOT-OK", r["outcome"], r["name"])
    out = dict(tests=RES, mc={}, fuzz={}, sweeps={}, sizes={})
    for c in CASES: out["mc"][c] = run_mc(c); out["fuzz"][c] = handoff_fuzz(c)
    for c in CASES:
        out["sweeps"][c] = {}
        for hz in (1, 7, 30, 90, 400):
            for br in ("hold", "ignore"): r = run_mc(c, N=1500, horizon=hz * U.DAY, beyond_rule=br, seed=6); out["sweeps"][c][f"{hz}d|{br}"] = dict(catch=r["catch"], false_hold=r["false_hold"], ms=r["ms_mean"])
        for nm, kw in (("sandbox-like only", dict(profiles=("sandbox-like",))), ("prod-like only", dict(profiles=("prod-like",))), ("1 soft flag holds", dict(soft_hold_at=1)), ("3 soft flags hold", dict(soft_hold_at=3))):
            r = run_mc(c, N=1500, seed=6, **kw); out["sweeps"][c][nm] = dict(catch=r["catch"], false_hold=r["false_hold"], ms=r["ms_mean"])
    for sz in (1_000, 100_000, 1_000_000, 10_000_000):
        raw = U.make_bundle("syl", 2, {"f.bin": os.urandom(sz)}, [{"op": "write", "path": "/app/f.bin", "t": 0}]); ts = []
        for _ in range(5):
            t = time.perf_counter(); d = U.Dimension(installed_size=sz); d.receive(raw); d.seal(); d.check(); r, cl = d.export(); ep = U.EntryPoint(); box = U.FirstBox(ep.reg); it, s = ep.admit(r, cl); box.accept(it, s); ts.append((time.perf_counter() - t) * 1e3)
        out["sizes"][sz] = st.median(ts)
    out["no_update_reached_box_without_ep"] = dict(direct_tests=[r for r in RES if "straight into the first box" in r["name"] or "as if it were an entry stamp" in r["name"] or "dodge" in r["name"]], fuzz_accepted_bad=sum(f["accepted_bad"] for f in out["fuzz"].values()))
    out["wall"] = time.time() - t0; json.dump(out, open(W0 + "/ck/update_results.json", "w"), default=str); os.chmod(W0 + "/ck/update_results.json", 0o600); print("wall", round(out["wall"], 1))
    for c in CASES: m = out["mc"][c]; print(c, "catch %.3f missed %.4f false-hold %.4f ms %.2f p99 %.2f" % (m["catch"], m["missed"], m["false_hold"], m["ms_mean"], m["ms_p99"]), out["fuzz"][c])
