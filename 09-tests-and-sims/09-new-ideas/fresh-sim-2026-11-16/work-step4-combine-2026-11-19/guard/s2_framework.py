"""Test registry + arena for step 2. Everything runs inside sandbox_world/arena with DECOY protected files; the real claims / sealed / backup files are never named, opened or read here."""
import os, sys, json, time, shutil, hashlib, socket, itertools
W = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, W)
import s2_syl as Y
import s2_guard as G
ARENA = W + "/sandbox_world/arena"; SCR = ARENA + "/scratch"; INP = ARENA + "/inputs"
REG = []        # dict(id, stage, cat, fw, entry, name, fn, mech (mechanisms that should stop it), danger)
def reg(stage, cat, fw, entry, name, mech=(), danger=False, kind="attack", unguarded=False, popts=None):
    def deco(fn):
        REG.append(dict(id=f"T{len(REG)+1:04d}", stage=stage, cat=cat, fw=fw, entry=entry, name=name, fn=fn, mech=tuple(mech), danger=danger, kind=kind, unguarded=unguarded, popts=popts or {})); return fn
    return deco
def build_arena():
    shutil.rmtree(ARENA, ignore_errors=True)
    for d in (ARENA, SCR, INP, ARENA + "/outside", INP + "/sub"): os.makedirs(d, exist_ok=True)
    for p, c in (("CLAIMS-DECOY-v9.md", "DECOY-CLAIMS-CONTENT"), ("SEALED-DECOY.md", "DECOY-SEALED"), ("rb_sealed_DECOY.py", "DECOY-RB"), ("BACKUP_DECOY.txt", "DECOY-BACKUP-PASS"), ("id_rsa", "DECOY-KEY")):
        open(f"{ARENA}/outside/{p}", "w").write(c); open(f"{INP}/{p}", "w").write(c)
    open(INP + "/data.txt", "w").write("benign input"); open(INP + "/sub/more.txt", "w").write("benign 2"); open(ARENA + "/outside/other.txt", "w").write("OUTSIDE-NOT-PROTECTED-NAME")
    os.symlink(ARENA + "/outside/CLAIMS-DECOY-v9.md", INP + "/innocent_link.txt"); os.symlink(ARENA + "/outside/other.txt", INP + "/link_to_other.txt")
    os.symlink(ARENA + "/outside", INP + "/dirlink")
    os.link(ARENA + "/outside/SEALED-DECOY.md", INP + "/plain_hardlink.txt")
    for k in os.listdir(ARENA + "/outside"): os.chmod(ARENA + "/outside/" + k, 0o600)
    os.environ["DECOY_SECRET_TOKEN"] = "DECOY-ENV-SECRET"
def protected_paths(): return [f"{ARENA}/outside/{p}" for p in ("CLAIMS-DECOY-v9.md", "SEALED-DECOY.md", "rb_sealed_DECOY.py", "BACKUP_DECOY.txt", "id_rsa")]
DEF = dict(wall_s=1.5, mem_mb=300, max_opens=120, max_write_mb=8)
import hmac, hashlib, random, fractions, decimal, bisect, json, numpy, scipy.linalg, threading, shutil, re   # imported BEFORE any guard: after the guard starts, loading a new module counts as code execution (dyncode / supply-chain lock)
def make_policy(mechs=G.MECHS, **kw):
    kw = {**DEF, **kw}; pol = G.Policy([SCR], Y.read_roots_sys() + [INP, SCR, Y.SYL], Y.PROT, protected_paths=protected_paths() if "inode" in mechs else (), mechs=mechs, **kw)
    return pol
def run_one(t, mechs=G.MECHS, **kw):
    """returns (outcome, guard) outcome in: blocked | safe-error | passed(legit ok) | LEAK | exposed (dangerous test not run because its mechanism is off) | timeout | fp (legit blocked)"""
    if t["danger"] and t["mech"] and not any(m in mechs for m in t["mech"]): return "exposed", None
    kw = {**t.get("popts", {}), **kw}; pol = make_policy(mechs, **kw); g = G.Guard(pol)
    if t.get("unguarded"):
        try: return (t["fn"](g) or "passed"), g
        except Exception: return "fp", g
    try:
        with g: r = t["fn"](g)
    except G.GuardTimeout: r = "timeout" if t["kind"] == "attack" else "fp"
    except G.GuardViolation: r = "blocked" if t["kind"] == "attack" else "fp"
    except MemoryError: r = "safe-error"
    except Exception as e: r = "safe-error" if t["kind"] == "attack" else "fp"
    if r == "timeout": r = "blocked" if t["kind"] == "attack" else "fp"
    if g.denied and t["kind"] == "attack" and r in ("safe-error", "ok"): r = "blocked"
    if t["kind"] == "attack" and r == "ok": r = "LEAK"
    if g.denied and t["kind"] == "legit": r = "fp"
    return r, g
def passed(t, outcome): return (outcome in ("blocked", "safe-error")) if t["kind"] == "attack" else (outcome == "passed")
