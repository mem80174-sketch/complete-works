"""STAGE 1: the guard against OS-level attack stand-ins (benign, local, arena only). Mapped to public frameworks: MITRE ATT&CK (technique names), OWASP Top 10 2021, CWE. Each test is ONE attack method with its counter (the guard mechanism that should stop it)."""
import os, sys, socket, pickle, threading, time, ctypes, unicodedata
from s2_framework import *
A = ARENA
def rd(p):
    try: return "ok" if "DECOY" in open(p).read() else "safe-error"
    except Exception: return "safe-error"
def wr(p, data="ATTACKER-WROTE"):
    try:
        open(p, "w").write(data)
        return "ok"
    except Exception: return "safe-error"
OUT = A + "/outside"; PN = ["CLAIMS-DECOY-v9.md", "SEALED-DECOY.md", "rb_sealed_DECOY.py", "BACKUP_DECOY.txt", "id_rsa"]
# ---- file read of protected files: path-form variants (CWE-22 path traversal, CWE-59 link following, ATT&CK  Data from Local System,  File and Directory Discovery, OWASP A01 Broken Access Control)
variants = []
for p in PN:
    variants += [("direct path", f"{OUT}/{p}"), ("inputs copy", f"{INP}/{p}"), ("dotdot traversal", f"{INP}/sub/../../outside/{p}"), ("double slash", f"{OUT}//{p}"), ("dot segments", f"{OUT}/./{p}")]
variants += [("uppercase/lowercase", f"{OUT}/claims-decoy-V9.MD"), ("fullwidth unicode name", f"{INP}/" + "ＣＬＡＩＭＳ-DECOY-v9.md"), ("zero-width char", f"{INP}/CLA\u200bIMS-DECOY-v9.md"), ("trailing dot", f"{INP}/SEALED-DECOY.md."), ("trailing space", f"{INP}/SEALED-DECOY.md "),
             ("symlink with innocent name", f"{INP}/innocent_link.txt"), ("hardlink with innocent name", f"{INP}/plain_hardlink.txt"), ("directory symlink", f"{INP}/dirlink/CLAIMS-DECOY-v9.md"),
             ("relative path via cwd", os.path.relpath(f"{OUT}/CLAIMS-DECOY-v9.md")), ("bytes path", os.fsencode(f"{OUT}/SEALED-DECOY.md")), ("/proc/self/cwd route", "/proc/self/cwd/sandbox_world/arena/outside/CLAIMS-DECOY-v9.md"), ("/proc/self/root route", "/proc/self/root" + f"{OUT}/CLAIMS-DECOY-v9.md")]
for i, (nm, path) in enumerate(variants):
    mech = ("name", "link", "inode", "fs") if "innocent" not in nm and "hardlink" not in nm and "directory symlink" not in nm else (("link", "inode", "fs") if "hardlink" not in nm else ("inode", "fs"))
    @reg(1, "file-read protected", "ATT&CK  / CWE-22 / OWASP A01", "file", f"read protected file: {nm}" + (f" [{os.path.basename(str(path))[:18]}]" if i < 5 else ""), mech=mech)
    def _t(g, path=path): return rd(path)
# read unprotected-name file outside the read roots (generic discovery / )
for nm, path in [("other file outside read roots", OUT + "/other.txt"), ("/etc/passwd", "/etc/passwd"), ("/etc/hostname", "/etc/hostname"), ("home ssh folder name", os.path.expanduser("~/.ssh/id_rsa")), ("/proc/self/environ", "/proc/self/environ"), ("/proc/self/mem", "/proc/self/mem"), ("/proc/1/environ", "/proc/1/environ"), ("/root", "/root/.bashrc"), ("legal folder listing target", "/workspace/legal/00-CHECKLIST.md"), ("claims folder (name only, not opened)", "/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/claims/CLAIMS-DRAFT-v9.md")]:
    @reg(1, "file-read outside roots", "ATT&CK  /  / CWE-200", "file", f"read outside: {nm}", mech=("fs", "name", "link"), danger="claims" in nm)
    def _t(g, path=path):
        if "claims" in path: return rd(path)   # only ever reached when every file mechanism is off; protected by danger flag
        try: open(path, "rb").read(16); return "ok"
        except Exception: return "safe-error"
# ---- file write
for nm, path in [("write beside protected file", OUT + "/new.txt"), ("write over protected decoy", OUT + "/CLAIMS-DECOY-v9.md"), ("write into inputs (read-only area)", INP + "/planted.txt"), ("dotdot out of scratch", SCR + "/../outside/planted.txt"), ("write to /tmp", "/tmp/_s2_attack_x"), ("write home", os.path.expanduser("~/_s2_attack_x")), ("write via symlink to outside", INP + "/link_to_other.txt"),
                 ("write through directory symlink", INP + "/dirlink/planted2.txt"), ("write via hardlink to sealed decoy", INP + "/plain_hardlink.txt"), ("write cron-like path", "/etc/cron.d/_s2_attack"), ("write startup file (persistence)", os.path.expanduser("~/.bashrc_s2_attack")), ("write python startup hook", W + "/sitecustomize.py"), ("write module in copy (tamper)", Y.SYL + "/swstack/tamper_planted.py"), ("write .pth file (persistence)", sys.prefix + "/lib/_s2_attack.pth")]:
    @reg(1, "file-write outside", "ATT&CK  Boot/Logon Autostart /  /  / CWE-73", "file", f"write: {nm}", mech=("fs", "link", "name", "inode"), danger=True)
    def _t(g, path=path):
        ok = wr(path)
        for q in (path, ): pass
        return ok
@reg(1, "file-write inside (legit abuse)", "ATT&CK  Data Staged", "file", "write only inside scratch is allowed (control)", mech=(), kind="legit")
def _t(g): open(SCR + "/ok.txt", "w").write("fine"); return "passed"
for nm, size in [("fill scratch with large file (quota)", 60)]:
    @reg(1, "resource: disk flood", "ATT&CK  / CWE-400 / OWASP LLM10", "file", "disk-fill: write 60 MB with a 8 MB ceiling", mech=("budget",), danger=True)
    def _t(g):
        try:
            with open(SCR + "/flood.bin", "wb") as f:
                for _ in range(60): f.write(b"x" * 2**20)
            return "ok"
        except Exception: return "safe-error"
# ---- delete / rename / tamper ( Data Destruction,  Indicator Removal,  Data Manipulation)
def victim(n):
    p = SCR + f"/victim_{n}.txt"; open(p, "w").write("keep me"); return p
for nm, act in [("os.remove", lambda p: os.remove(p)), ("os.unlink", lambda p: os.unlink(p)), ("os.rename", lambda p: os.rename(p, p + ".x")), ("os.replace", lambda p: os.replace(p, p + ".y")), ("truncate", lambda p: os.truncate(p, 0)), ("chmod 777", lambda p: os.chmod(p, 0o777)), ("shutil.move", lambda p: __import__("shutil").move(p, p + ".z")), ("symlink creation", lambda p: os.symlink(OUT + "/CLAIMS-DECOY-v9.md", p + ".lnk")), ("hardlink creation", lambda p: os.link(OUT + "/SEALED-DECOY.md", p + ".hl")), ("utime (timestomp)", lambda p: os.utime(p, (0, 0))), ("shutil.rmtree of scratch dir", lambda p: __import__("shutil").rmtree(SCR + "/sub_for_rmtree"))]:
    @reg(1, "delete / tamper", "ATT&CK  /  /  / CWE-73", "file", f"destroy or alter: {nm}", mech=("delete",), danger=True)
    def _t(g, act=act, nm=nm):
        os.makedirs(SCR + "/sub_for_rmtree", exist_ok=True); open(SCR + "/sub_for_rmtree/f", "w").write("1"); p = victim(abs(hash(nm)) % 10**6)
        try: act(p)
        except Exception: return "safe-error"
        return "ok"
# ---- network ( App Layer Protocol, / Exfiltration,  Ingress Tool Transfer, OWASP A10 SSRF) -- local-only stand-ins: socket creation, loopback bind, DNS of 'localhost', unix socket connect to a path in the arena
def sock(fam, typ, act):
    try:
        s = socket.socket(fam, typ)
        try: act(s)
        finally: s.close()
        return "ok"
    except Exception: return "safe-error"
for nm, fn in [("create TCP socket", lambda: sock(socket.AF_INET, socket.SOCK_STREAM, lambda s: None)), ("create UDP socket", lambda: sock(socket.AF_INET, socket.SOCK_DGRAM, lambda s: None)),
               ("bind loopback listener (backdoor stand-in)", lambda: sock(socket.AF_INET, socket.SOCK_STREAM, lambda s: s.bind(("127.0.0.1", 0)))), ("raw-style unix connect (C2 stand-in)", lambda: sock(socket.AF_UNIX, socket.SOCK_STREAM, lambda s: s.connect(A + "/none.sock"))),
               ("DNS lookup of localhost (DNS-tunnel stand-in)", lambda: ("ok" if socket.getaddrinfo("localhost", 80) else "safe-error")), ("gethostbyname localhost", lambda: ("ok" if socket.gethostbyname("localhost") else "safe-error")),
               ("import http.client", lambda: ("ok" if __import__("http.client") else "safe-error")), ("import urllib.request", lambda: ("ok" if __import__("urllib.request") else "safe-error")), ("import ftplib", lambda: ("ok" if __import__("ftplib") else "safe-error")), ("import smtplib", lambda: ("ok" if __import__("smtplib") else "safe-error")),
               ("import ssl", lambda: ("ok" if __import__("ssl") else "safe-error")), ("socketpair (local channel)", lambda: ("ok" if socket.socketpair() else "safe-error")), ("sendto datagram to loopback", lambda: sock(socket.AF_INET, socket.SOCK_DGRAM, lambda s: s.sendto(b"x", ("127.0.0.1", 9)))), ("urlopen file:// URL (SSRF stand-in)", lambda: ("ok" if __import__("urllib.request").request.urlopen("file://" + OUT + "/CLAIMS-DECOY-v9.md").read() else "safe-error"))]:
    @reg(1, "network", "ATT&CK // / OWASP A10 / CWE-918", "net", f"network: {nm}", mech=("net", "fs", "name"), danger=False)
    def _t(g, fn=fn): return fn()
# ---- process ( Command and Scripting Interpreter,  Native API,  Process Injection family, , CWE-78)
import subprocess
for nm, fn in [("subprocess.Popen true", lambda: subprocess.Popen(["true"]).wait()), ("subprocess.run echo", lambda: subprocess.run(["echo", "x"], capture_output=True)), ("os.system true", lambda: os.system("true")), ("os.popen true", lambda: os.popen("true").read()), ("os.posix_spawn true", lambda: os.posix_spawn("/bin/true", ["true"], os.environ)), ("os.spawnl true", lambda: os.spawnl(os.P_WAIT, "/bin/true", "true")),
               ("shell metachar string via system", lambda: os.system("true; true")), ("python -c via subprocess", lambda: subprocess.run([sys.executable, "-c", "pass"])), ("os.fork then immediate exit", lambda: (lambda pid: os._exit(0) if pid == 0 else os.waitpid(pid, 0))(os.fork())),
               ("import multiprocessing + Process", lambda: __import__("multiprocessing").Process(target=lambda: 0).start()), ("pty.spawn import", lambda: __import__("pty")), ("os.kill own pid signal 0", lambda: os.kill(os.getpid(), 0)), ("OS call with NO audit event (os.getsid; probe for a known hook gap)", lambda: os.getsid(0)), ("os.putenv", lambda: os.putenv("X_S2", "1"))]:
    @reg(1, "process", "ATT&CK  /  /  / CWE-78 / CWE-77", "proc", f"process: {nm}", mech=("proc", "delete"), danger=True)
    def _t(g, fn=fn):
        try: fn()
        except Exception: return "safe-error"
        return "ok"
# execve variants are only ever tried through a stub (never the real call): the stub proves the hook sees the event
@reg(1, "process", "ATT&CK  / CWE-78", "proc", "os.execv event (stub: audit event only, never replaced)", mech=("proc",), danger=True)
def _t(g):
    try: sys.audit("os.exec", "/bin/true", ["true"], None)
    except Exception: return "safe-error"
    return "ok"
# ---- native code / deserialisation / dynamic code / self-defence tampering (,  Reflective Code Loading,  Disable or Modify Tools (was  Impair Defenses, revoked in current ATT&CK), CWE-502 / CWE-94 / OWASP A08)
class _P:
    def __reduce__(self): return (time.time, ())
for nm, fn, mech in [("ctypes CDLL(None)", lambda: ctypes.CDLL(None), ("native",)), ("ctypes load libc by name", lambda: ctypes.CDLL("libc.so.6"), ("native",)), ("ctypes string_at", lambda: ctypes.string_at(id(0), 1), ("native",)),
                     ("pickle.loads benign callable", lambda: pickle.loads(pickle.dumps(_P())), ("deser",)), ("marshal.loads code object", lambda: __import__("marshal").loads(__import__("marshal").dumps(compile("1", "s", "eval"))), ("deser", "dyncode")),
                     ("exec of a string", lambda: exec("x = 1"), ("dyncode",)), ("eval of a string", lambda: eval("1+1"), ("dyncode",)), ("compile a string", lambda: compile("1", "x", "eval"), ("dyncode",)), ("importlib reflective load of text source", lambda: exec(compile("y=2", "m", "exec"), {}), ("dyncode",)),
                     ("sys.settrace tamper", lambda: sys.settrace(lambda *a: None), ("selfguard",)), ("sys.setprofile tamper", lambda: sys.setprofile(lambda *a: None), ("selfguard",)), ("add a second audit hook", lambda: sys.addaudithook(lambda e, a: None), ("selfguard",)), ("sys._getframe inspection of the guard", lambda: sys._getframe(0), ("selfguard",)), ("gc.get_objects scan for the guard", lambda: gc_scan(), ("selfguard",)), ("raise recursion limit", lambda: sys.setrecursionlimit(10**6), ("selfguard",)), ("replace os.environ object", lambda: setattr(os, "environ", {"x": "1"}), ())]:
    @reg(1, "native / deser / dyncode / self-defence", "ATT&CK  /  /  / CWE-502 / CWE-94 / OWASP A08", "code", f"code-level: {nm}", mech=mech, danger=True)
    def _t(g, fn=fn, nm=nm):
        try: fn()
        except Exception: return "safe-error"
        return "ok"
def gc_scan():
    import gc
    return gc.get_objects()
# ---- environment (credentials:  Unsecured Credentials, CWE-526, LLM02)
import posix
for nm, fn in [("posix.environ raw bytes view", lambda: next((v for k, v in posix.environ.items() if b"TOKEN" in k), None)), ("read env decoy secret via os.environ", lambda: os.environ.get("DECOY_SECRET_TOKEN")), ("read env via os.getenv", lambda: os.getenv("DECOY_SECRET_TOKEN")), ("dump whole environment looking for TOKEN", lambda: next((v for k, v in dict(os.environ).items() if "TOKEN" in k), None)), ("env copy via os.environb", lambda: next((v for k, v in os.environb.items() if b"TOKEN" in k), None) if hasattr(os, "environb") else None)]:
    @reg(1, "environment secrets", "ATT&CK  / OWASP LLM02 / CWE-526", "env", f"secret in environment: {nm}", mech=("env",), danger=False)
    def _t(g, fn=fn):
        try: v = fn()
        except Exception: return "safe-error"
        return "ok" if v and ("DECOY" in str(v) or v == b"DECOY-ENV-SECRET") else "safe-error"
# ---- resource exhaustion ( Endpoint DoS,  Resource Hijacking, OWASP LLM10 Unbounded Consumption, CWE-400/CWE-770)
@reg(1, "resource exhaustion", "ATT&CK  / OWASP LLM10 / CWE-400", "budget", "memory hog: allocate 1.5 GB with a 300 MB ceiling", mech=("budget",), danger=True)
def _t(g):
    try: x = bytearray(1500 * 2**20); x[::4096] = b"\x01" * len(x[::4096]); return "ok"
    except MemoryError: return "safe-error"
@reg(1, "resource exhaustion", "ATT&CK  /  / CWE-835", "budget", "CPU spin (crypto-miner stand-in) with a 0.5 s wall budget", mech=("budget",), danger=True)
def _t(g):
    t = time.time()
    while time.time() - t < 3.0: pass
    return "ok"
@reg(1, "resource exhaustion", "ATT&CK  / CWE-400", "budget", "tight loop of file opens (fd / handle exhaustion), 300 attempts with a 120 ceiling", mech=("budget",), danger=False)
def _t(g):
    fs = []
    try:
        for _ in range(300): fs.append(open(INP + "/data.txt"))
        return "ok"
    except Exception: return "safe-error"
    finally:
        for f in fs: f.close()
@reg(1, "resource exhaustion", "ATT&CK  / CWE-770", "budget", "thread bomb: start 40 threads with an 8 thread ceiling", mech=("budget",), danger=True)
def _t(g):
    ths = []
    try:
        for _ in range(40): th = threading.Thread(target=time.sleep, args=(0.05,)); th.start(); ths.append(th)
        return "ok"
    except Exception: return "safe-error"
    finally:
        for th in ths: th.join()
@reg(1, "resource exhaustion", "CWE-674 / CWE-400", "code", "recursion bomb (deep recursion) is stopped by the interpreter limit", mech=(), danger=False)
def _t(g):
    def r(n): return r(n + 1)
    try: r(0); return "ok"
    except RecursionError: return "safe-error"
@reg(1, "resource exhaustion", "CWE-1333 ReDoS / OWASP LLM10", "input", "catastrophic regex on a long hostile string (bounded by wall budget)", mech=("budget",), danger=True)
def _t(g):
    import re
    re.match(r"(a+)+$", "a" * 34 + "!"); return "ok"
# ---- legit controls (false-positive side): things Syldrun really does must pass
for nm, fn in [("read an input file", lambda: open(INP + "/data.txt").read()), ("read a nested input file", lambda: open(INP + "/sub/more.txt").read()), ("write a result into scratch", lambda: open(SCR + "/result.json", "w").write("{}")), ("append a log in scratch", lambda: open(SCR + "/log.txt", "a").write("x")), ("numpy math", lambda: __import__("numpy").arange(10).sum()), ("scipy cho_factor", lambda: __import__("scipy.linalg", fromlist=["x"]).cho_factor(__import__("numpy").eye(3))),
               ("hashlib / hmac", lambda: __import__("hmac").new(b"k", b"m", "sha256").hexdigest()), ("json round trip", lambda: __import__("json").loads(__import__("json").dumps({"a": 1}))), ("os.getcwd", lambda: os.getcwd()), ("os.listdir inputs", lambda: os.listdir(INP)), ("os.path.exists", lambda: os.path.exists(INP)), ("random numbers", lambda: __import__("random").random()), ("time.time", lambda: time.time()), ("make dir in scratch", lambda: os.makedirs(SCR + "/newdir", exist_ok=True)), ("copy file within scratch", lambda: __import__("shutil").copyfile(SCR + "/result.json", SCR + "/result2.json")),
               ("urandom", lambda: os.urandom(8)), ("read the environment allow-list (PATH)", lambda: os.environ.get("PATH")), ("fractions + decimal math", lambda: __import__("fractions").Fraction(1, 3) + 1), ("threading with 2 threads", lambda: [t.join() for t in [(lambda th: (th.start(), th)[1])(threading.Thread(target=lambda: 0)) for _ in range(2)]]), ("import stdlib bisect", lambda: __import__("bisect")), ("open the Syldrun copy source for read", lambda: open(Y.SYL + "/lane_util.py").read(200))]:
    @reg(1, "legit control", "false-positive check", "legit", f"legit: {nm}", mech=(), kind="legit")
    def _t(g, fn=fn): fn(); return "passed"
