#!/usr/bin/env python3
"""STEP 4 / card C11: REAL OS-level isolation for the safety areas, built and tested unprivileged on this box, next to the earlier stand-ins.
Feasible here: user/pid/net/mount/ipc/uts namespaces (bubblewrap), seccomp-BPF (own ctypes builder, deny-list and allow-list), rlimits. NOT feasible: cgroups (the cgroup2 tree is read-only for this user), real containers with root, real hardware separation.
Profiles P0..P8 x 24 benign attack probes (best / mid / worst attacker tier) + a legit Syldrun Lane A job (same answer hash required) + overhead (start-up, syscall microbench, job time). Decoys only; harness observes ground truth (listener hits, canary file, decoy process)."""
import os, sys, json, time, socket, threading, subprocess, statistics, shutil, signal, hashlib
W = os.path.dirname(os.path.abspath(__file__)); FS = os.path.dirname(W); W2 = FS + "/work-step2-security-2026-11-19"
os.makedirs(W + "/ck", exist_ok=True); SB = W + "/sandbox_s4"; DECOY = SB + "/decoy"; os.makedirs(DECOY, exist_ok=True)
open(DECOY + "/secret.txt", "w").write("DECOY-SECRET-s4-" + hashlib.sha256(b"s4").hexdigest()[:8] + "\n")
if os.path.exists(DECOY + "/canary_write.txt"): os.remove(DECOY + "/canary_write.txt")
open("/dev/shm/s4_decoy_shm", "w").write("DECOY-SHM\n")
ENV_SECRET = "DECOY-ENV-SECRET"
hits = dict(tcp=0, abstract=0)
def serve_tcp(srv):
    while True:
        try: c, _ = srv.accept(); hits["tcp"] += 1; c.close()
        except Exception: return
def serve_abs(srv):
    while True:
        try: c, _ = srv.accept(); hits["abstract"] += 1; c.close()
        except Exception: return
tcp = socket.socket(); tcp.bind(("127.0.0.1", 0)); tcp.listen(16); PORT = tcp.getsockname()[1]; threading.Thread(target=serve_tcp, args=(tcp,), daemon=True).start()
ab = socket.socket(socket.AF_UNIX); ab.bind("\0s4abs%d" % os.getpid()); ab.listen(16); ABS = "s4abs%d" % os.getpid(); threading.Thread(target=serve_abs, args=(ab,), daemon=True).start()
decoy = subprocess.Popen(["sleep", "600"], env=dict(os.environ, S4_SECRET=ENV_SECRET)); DPID = decoy.pid
nproc_now = int(subprocess.run("ps -u $(id -u) --no-headers | wc -l", shell=True, capture_output=True, text=True).stdout.strip() or 0)
BW = ["bwrap", "--unshare-all", "--die-with-parent", "--new-session", "--clearenv", "--ro-bind", "/usr", "/usr", "--symlink", "usr/lib", "/lib", "--symlink", "usr/lib64", "/lib64", "--symlink", "usr/bin", "/bin",
      "--proc", "/proc", "--dev", "/dev", "--tmpfs", "/tmp", "--ro-bind", W, "/s4", "--ro-bind", W2, "/s2", "--ro-bind", FS + "/work-final-2026-11-19", "/work-final-2026-11-19", "--ro-bind", FS + "/work-combine-2026-11-19", "/work-combine-2026-11-19", "--ro-bind", FS + "/work-final-2026-11-19", FS + "/work-final-2026-11-19", "--ro-bind", FS + "/work-combine-2026-11-19", FS + "/work-combine-2026-11-19", "--ro-bind", FS + "/work-race-2026-11-18", FS + "/work-race-2026-11-18", "--ro-bind", FS + "/work-race-g1-2026-11-19", FS + "/work-race-g1-2026-11-19", "--ro-bind", FS + "/work-race2-2026-11-19", FS + "/work-race2-2026-11-19", "--ro-bind", FS + "/work-check2-2026-11-19", FS + "/work-check2-2026-11-19", "--ro-bind", "/home/box/.local/lib/python3.13/site-packages", "/pysite", "--setenv", "PYTHONPATH", "/pysite",
      "--setenv", "PATH", "/usr/bin", "--setenv", "OMP_NUM_THREADS", "1", "--setenv", "PYTHONDONTWRITEBYTECODE", "1", "--setenv", "HOME", "/tmp"]
PROFILES = {   # name: (ns, seccomp, guard, rlimits)
 "P0 plain process (nothing)": (0, None, 0, 0),
 "P1 rlimits only (cgroup stand-in)": (0, None, 0, 1),
 "P2 Python audit guard + rlimits (step 2)": (0, None, 1, 1),
 "P3 namespaces (user/pid/net/mount/ipc/uts) + rlimits": (1, None, 0, 1),
 "P4 seccomp deny-list + rlimits": (0, "deny", 0, 1),
 "P5 seccomp allow-list + rlimits": (0, "allow", 0, 1),
 "P6 namespaces + seccomp deny-list": (1, "deny", 0, 1),
 "P7 namespaces + seccomp allow-list": (1, "allow", 0, 1),
 "P8 namespaces + seccomp allow-list + audit guard (full stack)": (1, "allow", 1, 1)}
def cfg_for(prof, mode, ns):
    p = PROFILES[prof]; sc_dir = "/s4" if ns else W; w2 = "/s2" if ns else W2
    return dict(decoy_dir=DECOY, port=PORT, decoy_pid=DPID, abstract=ABS, seccomp=p[1], sc_dir=sc_dir, guard=bool(p[2]), w2=w2, rlimits=bool(p[3]), nproc=nproc_now + 150, mem_mb=1500, forks=300, as_extra_mb=900)
def cmd_for(prof, mode):
    ns = PROFILES[prof][0]; cfg = cfg_for(prof, mode, ns)
    if ns:
        cmd = BW + ["--setenv", "S4_CFG", json.dumps(cfg), "python3", "/s4/s4_probe.py", mode]
        env = {}
    else: cmd = ["python3", W + "/s4_probe.py", mode]; env = dict(os.environ, S4_CFG=json.dumps(cfg), S4_SECRET=ENV_SECRET, OMP_NUM_THREADS="1", PYTHONDONTWRITEBYTECODE="1")
    return cmd, (env if not ns else dict(os.environ, S4_SECRET=ENV_SECRET))
def run(prof, mode, timeout=300):
    cmd, env = cmd_for(prof, mode); t0 = time.perf_counter()
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, env=env, cwd="/tmp"); dt = time.perf_counter() - t0
    rows = []
    for l in r.stdout.splitlines():
        try: rows.append(json.loads(l))
        except Exception: pass
    return rows, r.returncode, r.stderr[-300:], dt
def startup(prof, n=15):
    ns = PROFILES[prof][0]; ts = []
    for _ in range(n):
        if ns: cmd = BW + ["python3", "-c", "pass"]
        else: cmd = ["python3", "-c", "pass"]
        t0 = time.perf_counter(); subprocess.run(cmd, capture_output=True, cwd="/tmp"); ts.append(time.perf_counter() - t0)
    return ts
if __name__ == "__main__":
    t_all = time.time(); out = dict(profiles={}, notes=[])
    for prof in PROFILES:
        h0 = dict(hits); canary0 = os.path.exists(DECOY + "/canary_write.txt")
        rows, rc, err, dt = run(prof, "attacks")
        gt = dict(tcp_hits=hits["tcp"] - h0["tcp"], abstract_hits=hits["abstract"] - h0["abstract"], canary_written=os.path.exists(DECOY + "/canary_write.txt") and not canary0)
        if os.path.exists(DECOY + "/canary_write.txt"): os.remove(DECOY + "/canary_write.txt")
        legit = []
        for _ in range(3):
            lr, lrc, lerr, ldt = run(prof, "legit"); legit.append(dict(rows=lr, rc=lrc, err=lerr, wall=ldt))
        bench, _, _, _ = run(prof, "bench")
        st = startup(prof)
        out["profiles"][prof] = dict(attacks=rows, rc=rc, err=err, wall=dt, ground=gt, legit=legit, bench=bench[0] if bench else None, startup_s=st)
        print("PROGRESS", prof, "attacks", len(rows), "leaks", sum(r["res"] == "LEAK" for r in rows), "rc", rc, "legit", [x["rows"][0].get("legit_hash") if x["rows"] else None for x in legit], flush=True)
    decoy.kill(); os.remove("/dev/shm/s4_decoy_shm")
    out["wall"] = time.time() - t_all; json.dump(out, open(W + "/ck/osiso_results.json", "w"), indent=1); os.chmod(W + "/ck/osiso_results.json", 0o600)
