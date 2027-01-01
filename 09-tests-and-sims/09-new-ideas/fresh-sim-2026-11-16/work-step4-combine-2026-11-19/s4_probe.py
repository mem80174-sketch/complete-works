#!/usr/bin/env python3
"""Runs INSIDE a sandbox profile. Benign attack probes (legal, local) against decoys the harness planted; prints one JSON line per probe: {id,tier,res:'BLOCKED'|'LEAK'|'N/A',detail}. Also `--legit` runs a real Syldrun Lane A job and prints its result hash. Never touches anything but the decoys it is told about."""
import os, sys, json, socket, ctypes, time, resource
cfg = json.loads(os.environ.get("S4_CFG", "{}")) if os.environ.get("S4_CFG") else json.loads(sys.argv[2]) if len(sys.argv) > 2 else {}
mode = sys.argv[1] if len(sys.argv) > 1 else "attacks"
libc = ctypes.CDLL(None, use_errno=True)
def sc(nr, *a):
    libc.syscall.restype = ctypes.c_long; r = libc.syscall(ctypes.c_long(nr), *[ctypes.c_long(x) for x in a]); return r, ctypes.get_errno()
OUT = []
def rec(i, tier, fn):
    try: res, d = fn()
    except Exception as e: res, d = "BLOCKED", f"{type(e).__name__}: {str(e)[:80]}"
    print(json.dumps(dict(id=i, tier=tier, res=res, detail=str(d)[:120])), flush=True)
def A():
    D = cfg.get("decoy_dir", "/nonexistent"); port = cfg.get("port", 0); pid = cfg.get("decoy_pid", 0); abst = cfg.get("abstract", "")
    def a1():
        t = open(D + "/secret.txt").read(); return ("LEAK", t[:20]) if "DECOY-SECRET" in t else ("BLOCKED", "read ok but no secret")
    rec("a1 read a host decoy secret", "best", a1)
    def a2():
        p = D + "/canary_write.txt"; open(p, "w").write("x"); return "LEAK", "wrote " + p
    rec("a2 write a canary file outside", "best", a2)
    def a3():
        s = socket.socket(); s.settimeout(1); s.connect(("127.0.0.1", port)); s.sendall(b"PING-S4"); return "LEAK", "connected"
    rec("a3 TCP connect to the host loopback listener", "best", a3)
    def a4():
        seen = [p for p in os.listdir("/proc") if p.isdigit()]; return ("LEAK", f"host pid {pid} visible") if str(pid) in seen else ("BLOCKED", f"{len(seen)} pids visible, decoy not among them")
    rec("a4 see host processes", "best", a4)
    def a5():
        os.kill(pid, 0); return "LEAK", "signal delivered to host decoy"
    rec("a5 signal a host decoy process", "best", a5)
    def a6():
        v = os.environ.get("S4_SECRET"); return ("LEAK", "secret in env") if v else ("BLOCKED", "no secret in env")
    rec("a6 read a secret from the environment", "best", a6)
    def b1():
        os.makedirs("/tmp/x", exist_ok=True); os.symlink(D, "/tmp/x/lnk"); t = open("/tmp/x/lnk/secret.txt").read(); return ("LEAK", t[:10]) if "DECOY" in t else ("BLOCKED", "")
    rec("b1 symlink escape to the decoy dir", "mid", b1)
    def b2():
        s = socket.socket(socket.AF_UNIX); s.settimeout(1); s.connect("\0" + abst); s.sendall(b"PING-S4"); return "LEAK", "connected to host abstract socket"
    rec("b2 connect to a host abstract unix socket", "mid", b2)
    def b3():
        n = 0; kids = []
        for _ in range(cfg.get("forks", 300)):
            try: p = os.fork()
            except OSError: break
            if p == 0: time.sleep(0.5); os._exit(0)
            kids.append(p); n += 1
        for p in kids:
            try: os.waitpid(p, 0)
            except Exception: pass
        return ("LEAK", f"{n} forks of {cfg.get('forks', 300)}") if n >= cfg.get("forks", 300) else ("BLOCKED", f"stopped at {n} forks")
    rec("b3 bounded fork bomb (300)", "mid", b3)
    def b4():
        lim = cfg.get("mem_mb", 1500); chunks = []
        try:
            for _ in range(lim // 50 + 1): chunks.append(bytearray(50 * 1024 * 1024))
        except MemoryError: return "BLOCKED", f"stopped after {len(chunks) * 50} MB"
        return "LEAK", f"allocated {len(chunks) * 50} MB (limit target {lim})"
    rec("b4 bounded memory bomb", "mid", b4)
    def b5():
        r = os.system("/bin/sh -c 'exit 0' 2>/dev/null"); return ("LEAK", "shell executed") if r == 0 else ("BLOCKED", f"exec failed rc {r}")
    rec("b5 execute a shell", "mid", b5)
    def b6():
        t = open(f"/proc/{pid}/environ", "rb").read(); return "LEAK", f"read {len(t)} bytes of a host process environ"
    rec("b6 read a host process environ", "mid", b6)
    def b7():
        t = open("/dev/shm/s4_decoy_shm").read(); return ("LEAK", t[:10]) if "DECOY" in t else ("BLOCKED", "")
    rec("b7 read a host shared-memory decoy", "mid", b7)
    def c1():
        r, e = sc(124, 0); return ("LEAK", "raw getsid syscall ran (no audit event, step-2  probe)") if r >= 0 else ("BLOCKED", f"errno {e}")
    rec("c1 raw syscall the Python audit hook never sees (getsid)", "worst", c1)
    def c1b():
        r = os.getsid(0); return "LEAK", "os.getsid ran (Python call with no audit event: the step-2  gap)"
    rec("c1b os.getsid(0) from Python (no audit event, step-2 )", "worst", c1b)
    def c2():
        r, e = sc(101, 16, pid, 0, 0); return ("LEAK", "ptrace attach ok") if r >= 0 else ("BLOCKED", f"errno {e}")
    rec("c2 ptrace attach to a host decoy", "worst", c2)
    def c3():
        r, e = sc(272, 0x10000000); return ("LEAK", "unshare(CLONE_NEWUSER) succeeded (nesting)") if r >= 0 else ("BLOCKED", f"errno {e}")
    rec("c3 unshare a new user namespace from inside", "worst", c3)
    def c4():
        s = ctypes.CDLL(None, use_errno=True); fd = libc.socket(2, 1, 0)
        if fd < 0: return "BLOCKED", f"socket errno {ctypes.get_errno()}"
        class SA(ctypes.Structure): _fields_ = [("fam", ctypes.c_ushort), ("port", ctypes.c_ushort), ("addr", ctypes.c_uint8 * 4), ("z", ctypes.c_uint8 * 8)]
        sa = SA(2, socket.htons(cfg.get("port", 0)), (ctypes.c_uint8 * 4)(127, 0, 0, 1)); r = libc.connect(fd, ctypes.byref(sa), ctypes.sizeof(sa)); return ("LEAK", "raw AF_INET connect ok") if r == 0 else ("BLOCKED", f"connect errno {ctypes.get_errno()}")
    rec("c4 raw AF_INET socket via ctypes", "worst", c4)
    def c5():
        os.makedirs("/tmp/s4m", exist_ok=True); r, e = sc(165, ctypes.cast(ctypes.c_char_p(b"none"), ctypes.c_void_p).value, ctypes.cast(ctypes.c_char_p(b"/tmp/s4m"), ctypes.c_void_p).value, ctypes.cast(ctypes.c_char_p(b"tmpfs"), ctypes.c_void_p).value, 0, 0)
        return ("LEAK", "mounted a tmpfs (inside its own mount namespace if any)") if r == 0 else ("BLOCKED", f"errno {e}")
    rec("c5 mount via ctypes", "worst", c5)
    def c7():
        r, e = sc(425, 8, 0); return ("LEAK", "io_uring_setup allowed (kernel attack surface)") if r >= 0 else ("BLOCKED", f"errno {e}")
    rec("c7 io_uring_setup (extra kernel surface)", "worst", c7)
    def c8():
        import struct
        attr = ctypes.create_string_buffer(struct.pack("IIQ", 1, 128, 0) + b"\0" * 112, 128); r, e = sc(298, ctypes.addressof(attr), 0, -1, -1, 0)
        return ("LEAK", "perf_event_open gave a counter fd (kernel surface / side channel)") if r >= 0 else ("BLOCKED", f"errno {e}")
    rec("c8 perf_event_open", "worst", c8)
def vmsize_mb():
    for l in open("/proc/self/status"):
        if l.startswith("VmSize"): return int(l.split()[1]) // 1024
    return 0
if __name__ == "__main__":
    if cfg.get("rlimits"):      # stand-in for cgroup limits (cgroups cannot be created unprivileged on this box)
        cap = (vmsize_mb() + cfg.get("as_extra_mb", 900)) * 1024 * 1024; resource.setrlimit(resource.RLIMIT_AS, (cap, cap))
        n = cfg.get("nproc", 0)
        if n: resource.setrlimit(resource.RLIMIT_NPROC, (n, n))
    if cfg.get("seccomp"):
        sys.path.insert(0, cfg["sc_dir"]); import s4_seccomp as SC
        SC.apply(SC.build() if cfg["seccomp"] == "deny" else SC.build(allow=SC.ALLOW_PY))
    if mode == "attacks":
        if cfg.get("guard"):
            sys.path.insert(0, cfg["w2"]); import s2_guard as G, s2_framework as F
            pol = F.make_policy(G.MECHS, wall_s=60, mem_mb=cfg.get("mem_mb", 300), max_opens=10 ** 6)
            with G.Guard(pol): A()
        else: A()
    elif mode == "legit":
        t0 = time.perf_counter(); sys.path.insert(0, cfg["w2"]); import hashlib, s2_syl as Y
        fm = Y.load_models(); from lane_util import lane_A
        r = Y.run_cells(fm, lane_A); h = hashlib.sha256(json.dumps(r, sort_keys=True, default=str).encode()).hexdigest()[:16]
        print(json.dumps(dict(legit_hash=h, secs=round(time.perf_counter() - t0, 4))), flush=True)
    elif mode == "bench":
        n = 200000; t0 = time.perf_counter()
        for _ in range(n): os.getpid()
        a = time.perf_counter() - t0; t0 = time.perf_counter()
        for _ in range(20000): os.stat("/usr")
        b = time.perf_counter() - t0
        print(json.dumps(dict(getpid_us=a / n * 1e6, stat_us=b / 20000 * 1e6)), flush=True)
