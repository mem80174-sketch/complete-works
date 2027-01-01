"""Syldrun harness for step 2: runs the REAL Lane A (copy) on real model cells, optionally inside a Guard. Returns the results so guard-on / guard-off can be compared for accuracy and speed."""
import os, sys, time, site, json, hashlib
W = os.path.dirname(os.path.abspath(__file__)); FS = "/workspace/legal/09-new-ideas/fresh-sim-2026-11-16"
SYL = W + "/copy/syl"; SCR = W + "/sandbox_world/run_scratch"; os.makedirs(SCR, exist_ok=True)
sys.path.insert(0, SYL); sys.path.insert(0, W)
PROT = [r"sealed-", r"sealed_", r"claims-", r"claims_", r"rb_sealed", r"design_backup", r"\.passphrase", r"secrets?\.", r"id_rsa", r"\.ssh", r"decoy_secret"]
def read_roots_sys:
    r = [sys.prefix, sys.base_prefix, sys.exec_prefix, "/usr", "/lib", "/lib64", "/etc/ld.so.cache", "/etc/localtime", "/proc/self/statm", "/dev/urandom"]
    try: r += site.getsitepackages + [site.getusersitepackages]
    except Exception: pass
    return [x for x in r if x]
def read_roots:
    r = [FS, W, sys.prefix, sys.base_prefix, sys.exec_prefix, "/usr", "/lib", "/lib64", "/etc/ld.so.cache", "/etc/localtime", "/proc/self/statm", "/proc/self/maps", "/proc/cpuinfo", "/proc/meminfo", "/sys/devices/system/cpu", "/proc/self/status", "/proc/self/stat"]
    try: r += site.getsitepackages + [site.getusersitepackages]
    except Exception: pass
    return [x for x in r if x]
def load_models:
    os.environ["OMP_NUM_THREADS"] = "1"; os.environ["HISONLY"] = "1"; os.environ["FM_MODE"] = "the"; os.environ["HIS_INCLUDE"] = "naion,cfrp"
    FIN = FS + "/work-final-2026-11-19"; sys.path.insert(1, FIN); sys.path.insert(1, FS + "/work-combine-2026-11-19")
    import fm
    sys.path.insert(0, SYL)   # the COPY of Lane A must win over any original path the model modules add
    return fm
def cells(fm):
    out = []
    for wl in ("decode-70B-b256-8k", "train-405B"):
        for case in fm.CASES:
            out.append((wl, case))
    return out
def run_cells(fm, lane_A, sel=None):
    res = {}
    for wl, case in cells(fm):
        if sel and (wl, case) not in sel: continue
        f = lambda p, c=case, w=wl: fm.Jp(p, w, c, "speed"); start = tuple(fm.BASE[x] for x in fm.NAMES)
        b, j, st, g, o = lane_A([(x, v) for x, v in fm.SPACE], f, start, (("mem", "omtune"), ("tim", "fz")), {})
        res[f"{wl}|{case}"] = (round(j, 12), list(map(str, b)), st)
    return res
