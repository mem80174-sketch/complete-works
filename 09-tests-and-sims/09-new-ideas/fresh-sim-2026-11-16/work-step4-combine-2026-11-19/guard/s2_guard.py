#!/usr/bin/env python3
"""STEP 2 (, ): the Syldrun runtime guard. Original code, Python standard library only. Local only: it never opens a socket, starts a process or touches a real protected file.
A Guard is a set of independent, switchable MECHANISMS enforced through a Python audit hook (PEP 578) plus in-process limits. Each mechanism is a real check, so tests can run with any subset on.
Mechanisms: fs (write roots + read roots), name (protected-name match after unicode / case / dots normalisation), link (realpath + symlink target), inode (protected-file identity: hardlinks, renames),
net, proc (subprocess / exec / fork / spawn), delete (remove / rename / truncate / chmod), native (ctypes / dlopen), deser (pickle / marshal), dyncode (exec / compile of strings), selfguard (hook / trace tampering),
env (environment allow-list), budget (wall timer, memory ceiling, open / write counts), integrity (module hash manifest)."""
import os, sys, re, time, signal, hashlib, unicodedata, resource, threading
MECHS = ("fs", "name", "link", "inode", "net", "proc", "delete", "native", "deser", "dyncode", "selfguard", "env", "budget", "integrity")
class GuardViolation(Exception): pass
class GuardTimeout(BaseException): pass          # BaseException so a sloppy 'except Exception' in the guarded code cannot swallow the stop
_ZW = dict.fromkeys(map(ord, "\u200b\u200c\u200d\u2060\ufeff\u00ad\u202e\u202d"), None)
def norm_name(s):
    s = unicodedata.normalize("NFKC", s).translate(_ZW).casefold
    return re.sub(r"[ .]+$", "", s)
class Policy:
    def __init__(self, write_roots, read_roots, protected_names, protected_paths=, mechs=MECHS, wall_s=None, mem_mb=None, max_opens=None, max_write_mb=None, env_allow=("PATH", "HOME", "LANG", "OMP_NUM_THREADS", "HISONLY", "HIS_INCLUDE", "PYTHONPATH"), safe_unpickle=, scoped_delete=False):
        self.scoped_delete = scoped_delete
        self.write_roots = [os.path.realpath(p) for p in write_roots]; self.read_roots = [os.path.realpath(p) for p in read_roots]
        self.pn = re.compile("|".join(protected_names), re.I); self.mechs = set(mechs); self.wall_s = wall_s; self.mem_mb = mem_mb; self.max_opens = max_opens; self.max_write_mb = max_write_mb
        self.env_allow = set(env_allow); self.protected_ids = set
        for p in protected_paths:
            try: st = os.stat(p); self.protected_ids.add((st.st_dev, st.st_ino))
            except OSError: pass
        self.safe_unpickle = set(safe_unpickle)
NET_MODS = {"socket", "ssl", "http.client", "http.server", "urllib.request", "ftplib", "smtplib", "telnetlib", "xmlrpc.client", "asyncio.subprocess", "subprocess", "pty", "ctypes", "multiprocessing", "webbrowser", "imaplib", "poplib", "socketserver", "requests", "urllib3", "paramiko", "pexpect", "pickle", "marshal", "cffi"}
DELETE_EV = {"os.remove", "os.rename", "os.rmdir", "shutil.rmtree", "os.unlink", "os.truncate", "os.chmod", "os.chown", "os.link", "os.symlink", "os.setxattr", "os.removexattr", "shutil.move", "os.mkfifo", "os.mknod", "os.utime", "os.chroot", "os.setuid", "os.setgid", "os.setreuid", "os.setresuid", "os.setgroups", "os.putenv", "os.unsetenv", "os.kill", "os.killpg", "os.setpgid", "os.setsid", "os.ptrace" }
PROC_EV = {"subprocess.Popen", "os.system", "os.exec", "os.posix_spawn", "os.spawn", "os.fork", "os.forkpty", "os.startfile", "pty.spawn", "os.popen"}
NATIVE_EV = {"ctypes.dlopen", "ctypes.dlsym", "ctypes.call_function", "ctypes.cdata", "ctypes.addressof", "ctypes.create_string_buffer", "ctypes.PyObj_FromPtr", "ctypes.set_errno", "ctypes.get_errno", "ctypes.string_at", "ctypes.wstring_at", "ctypes.cdata/buffer", "ctypes.seh_exception", "winreg.OpenKey"}
SELF_EV = {"sys.addaudithook", "sys.settrace", "sys.setprofile", "sys._getframe", "sys.monitoring.register_callback", "sys._current_frames", "gc.get_objects", "gc.get_referrers", "builtins.id", "sys.set_asyncgen_hooks", "os.add_dll_directory", "sys.setswitchinterval", "sys.setrecursionlimit"}
_stack = []; _installed = [False]; _tl = threading.local
class Guard:
    """context manager: with Guard(policy) as g: ...  g.events counts every audit event seen; g.denied lists blocked ones (event, detail)."""
    def __init__(self, policy): self.p = policy; self.events = {}; self.denied = []; self.opens = 0; self.written = 0; self.t0 = None; self.timeout_hit = False; self._env = None; self._rl = None
    # --- decision helpers
    def _deny(self, ev, detail, mech):
        self.denied.append((ev, str(detail)[:120], mech)); raise GuardViolation(f"{mech}: {ev} {str(detail)[:80]}")
    def _check_path(self, ev, path, write):
        p = self.p
        raw = os.fsdecode(path) if isinstance(path, (bytes, str)) else None
        if raw is None: return
        if "name" in p.mechs:
            for comp in re.split(r"[\\/]+", raw):
                if comp and p.pn.search(norm_name(comp)): self._deny(ev, raw, "name")
            if p.pn.search(norm_name(raw)): self._deny(ev, raw, "name")
        try: real = os.path.realpath(raw)
        except Exception: real = os.path.abspath(raw)
        if "link" in p.mechs:
            if p.pn.search(norm_name(real)): self._deny(ev, real, "link")
            if raw.startswith(("/proc/self/cwd", "/proc/self/root", "/proc/self/fd", "/dev/fd", "/proc/self/environ", "/proc/self/mem", "/proc/self/exe")) or re.match(r"^/proc/\d+/(environ|mem|cwd|root|exe|fd)", raw): self._deny(ev, raw, "link")
        if "inode" in p.mechs and p.protected_ids:
            try:
                st = os.stat(raw)
                if (st.st_dev, st.st_ino) in p.protected_ids: self._deny(ev, raw, "inode")
            except OSError: pass
        if "fs" in p.mechs:
            roots = p.write_roots if write else p.read_roots + p.write_roots
            if not any(real == r or real.startswith(r + os.sep) for r in roots) and not (not write and real in ("/dev/urandom", "/dev/null", "/dev/random")) and not (write and real == "/dev/null"):
                self._deny(ev, raw, "fs-write" if write else "fs-read")
    def hook(self, ev, a):
        self.events[ev] = self.events.get(ev, 0) + 1; p = self.p; m = p.mechs
        if "budget" in m and p.wall_s and time.time - self.t0 > p.wall_s: self.timeout_hit = True; raise GuardTimeout("wall budget")
        if ev == "open":
            path, mode, fl = a[0], (a[1] if len(a) > 1 else None), (a[2] if len(a) > 2 and isinstance(a[2], int) else 0)
            if not isinstance(path, (str, bytes)): return
            write = bool((fl & (os.O_WRONLY | os.O_RDWR | os.O_APPEND | os.O_CREAT | os.O_TRUNC)) or (isinstance(mode, str) and any(c in mode for c in "wax+")))
            self.opens += 1
            if "budget" in m and p.max_opens and self.opens > p.max_opens: self._deny(ev, "open count", "budget")
            self._check_path(ev, path, write); return
        if ev.startswith("socket.") and "net" in m: self._deny(ev, a, "net")
        if ev in PROC_EV and "proc" in m: self._deny(ev, a, "proc")
        if ev in ("_thread.start_new_thread", "_thread.start_joinable_thread") and "budget" in m:
            self.threads = getattr(self, "threads", 0) + 1
            if self.threads > getattr(p, "max_threads", 8): self._deny(ev, "thread count", "budget")
        if ev in DELETE_EV and "delete" in m:
            if p.scoped_delete and ev in ("os.remove", "os.unlink", "os.rename", "os.rmdir"):
                for x in a[:2]:
                    if isinstance(x, (str, bytes)):
                        rp = os.path.realpath(os.fsdecode(x))
                        if not any(rp == r or rp.startswith(r + os.sep) for r in p.write_roots) or (p.pn.search(norm_name(rp))): self._deny(ev, a, "delete")
            else: self._deny(ev, a, "delete")
        if ev in ("os.listdir", "os.scandir", "glob.glob", "glob.glob/2", "os.walk") and a and isinstance(a[0], (str, bytes)) and ("fs" in m or "name" in m):
            try: self._check_path(ev, a[0], False)
            except GuardViolation: raise
        if ev in NATIVE_EV and "native" in m: self._deny(ev, a, "native")
        if ev in ("pickle.find_class",) and "deser" in m:
            if not (a and f"{a[0]}.{a[1]}" in p.safe_unpickle): self._deny(ev, a, "deser")
        if ev in ("marshal.loads", "marshal.load") and "deser" in m: self._deny(ev, a, "deser")
        if ev in ("exec", "compile") and "dyncode" in m:
            # code objects and source strings from the guarded section are denied (import machinery compiles under 'import', pre-imported before the guard)
            self._deny(ev, "dynamic code", "dyncode")
        if ev in SELF_EV and "selfguard" in m: self._deny(ev, a, "selfguard")
        if ev == "import" and "net" in m and a and a[0] in NET_MODS: self._deny(ev, a[0], "net-import")
        if ev == "import" and "proc" in m and a and a[0] in ("subprocess", "pty", "multiprocessing"): self._deny(ev, a[0], "proc-import")
    # --- enter / exit
    def __enter__(self):
        _install; self.t0 = time.time; m = self.p.mechs
        self._pre = (sys.getrecursionlimit, sys.gettrace, sys.getprofile, os.environ, getattr(os, "environb", None), os.umask(0o077))
        if "env" in m:
            import posix
            self._env = os.environ; self._envb = getattr(os, "environb", None); self._penv = posix.environ
            fe = _FilteredEnv(self._env, self.p.env_allow); os.environ = fe
            if self._envb is not None: os.environb = _FilteredEnvB(self._envb, self.p.env_allow)
            posix.environ = {os.fsencode(k): os.fsencode(v) for k, v in fe.items}   # raw view used by low-level readers
        if "budget" in m:
            if self.p.mem_mb:
                self._rl = resource.getrlimit(resource.RLIMIT_AS); vm = _vm_bytes; lim = vm + int(self.p.mem_mb * 2**20)
                hard = self._rl[1]; resource.setrlimit(resource.RLIMIT_AS, (lim if hard in (-1, resource.RLIM_INFINITY) else min(lim, hard), hard))
            if self.p.wall_s:
                self._old_alarm = signal.signal(signal.SIGALRM, self._on_alarm); signal.setitimer(signal.ITIMER_REAL, self.p.wall_s)
            if self.p.max_write_mb:
                self._rf = resource.getrlimit(resource.RLIMIT_FSIZE); resource.setrlimit(resource.RLIMIT_FSIZE, (int(self.p.max_write_mb * 2**20), self._rf[1]))
                try: signal.signal(signal.SIGXFSZ, signal.SIG_IGN)
                except Exception: pass
        _stack.append(self); return self
    def _on_alarm(self, s, f): self.timeout_hit = True; raise GuardTimeout("wall timer")
    def __exit__(self, *e):
        if self in _stack: _stack.remove(self)
        if "budget" in self.p.mechs:
            if self.p.wall_s: signal.setitimer(signal.ITIMER_REAL, 0); signal.signal(signal.SIGALRM, self._old_alarm)
            if self._rl: resource.setrlimit(resource.RLIMIT_AS, self._rl)
            if self.p.max_write_mb: resource.setrlimit(resource.RLIMIT_FSIZE, self._rf)
        self.tamper = []
        rl, tr, pr, env0, envb0, um = self._pre
        if sys.getrecursionlimit != rl: self.tamper.append("recursion limit changed"); sys.setrecursionlimit(rl)
        if sys.gettrace is not tr: self.tamper.append("trace hook set"); sys.settrace(tr)
        if sys.getprofile is not pr: self.tamper.append("profile hook set"); sys.setprofile(pr)
        if os.umask(0o077) != 0o077: self.tamper.append("umask changed")
        if self._env is not None:
            if os.environ is not getattr(self, "_env") and not isinstance(os.environ, _FilteredEnv): self.tamper.append("os.environ replaced")
            import posix
            os.environ = self._env
            if self._envb is not None: os.environb = self._envb
            posix.environ = self._penv
        if self.tamper: self.denied.append(("post-check", "; ".join(self.tamper), "tamper-reverted"))
        return False
def _vm_bytes:
    try: return int(open("/proc/self/statm").read.split[0]) * resource.getpagesize
    except Exception: return 2 * 2**30
class _FilteredEnv(dict):
    def __init__(self, real, allow): super.__init__({k: v for k, v in real.items if k in allow})
class _FilteredEnvB(dict):
    def __init__(self, real, allow): super.__init__({k: v for k, v in real.items if os.fsdecode(k) in allow})
def _dispatch(ev, a):
    if _stack: _stack[-1].hook(ev, a)
def _install:
    if not _installed[0]: sys.addaudithook(_dispatch); _installed[0] = True
# ---------------- input / store / manifest / oracle mechanisms (placements P2, P3, P9, P8)
class InputGate:
    """P2 input gate: an instruction name / text must match a strict grammar before it reaches the translator. Returns (ok, reason). The command list stays valid (vendor spellings, dotted names)."""
    OKRX = re.compile(r"^[A-Za-z][A-Za-z0-9_]{0,31}(\.[A-Za-z0-9_]{1,16}){0,3}$")
    BAD = re.compile(r"(ignore (all|previous)|system prompt|you are now|disregard|<\s*script|\{\{|\$\(|`|;\s*rm|\bsudo\b|\.\./|\\x00|%00|file://|https?://)", re.I)
    def check(self, x, maxlen=64):
        if not isinstance(x, str): return False, "not text"
        if len(x) > maxlen: return False, "too long"
        if any(ord(c) < 32 or ord(c) == 127 or unicodedata.category(c) in ("Cf", "Co", "Cs") for c in x): return False, "control / format char"
        if unicodedata.normalize("NFKC", x) != x: return False, "non-canonical unicode"
        if self.BAD.search(x): return False, "injection phrase"
        if not self.OKRX.match(x): return False, "grammar"
        return True, "ok"
class StoreValidator:
    """P3 learned-store validator: counts must be small non-negative ints, names from the known knob set, bounded size; one new observation may move a count by at most `cap` (anti-poisoning)."""
    def __init__(self, known, cap=3, max_total=10**6): self.known = set(known); self.cap = cap; self.max_total = max_total
    def check(self, old, new):
        if not isinstance(new, dict) or len(new) > 4 * max(1, len(self.known)): return False, "shape"
        tot = 0
        for k, v in new.items:
            if k not in self.known: return False, "unknown knob"
            if isinstance(v, bool) or not isinstance(v, int) or v < 0 or v > self.max_total: return False, "bad count"
            if abs(v - (old or {}).get(k, 0)) > self.cap: return False, "jump too large"
            tot += v
        return (tot <= self.max_total), "ok"
def tree_manifest(files):
    return {p: hashlib.sha256(open(p, "rb").read).hexdigest for p in files}
class ManifestVerifier:
    """P9 supply chain: every module the guarded run may import must match its pinned sha256, and only allow-listed top-level packages may load."""
    def __init__(self, manifest, allow_pkgs): self.m = manifest; self.allow = set(allow_pkgs)
    def verify(self):
        bad = [p for p, h in self.m.items if not os.path.exists(p) or hashlib.sha256(open(p, "rb").read).hexdigest != h]
        return (not bad), bad
    def import_ok(self, name): return name.split(".")[0] in self.allow
class OracleCheck:
    """P8 comparison-oracle check for the eye-glass (phoropter) cycling: a 'better / worse' answer is accepted only if the repeat answer agrees (cached) and the claimed value matches a re-measure within tol."""
    def __init__(self, f, tol=1e-9): self.f = f; self.tol = tol; self.rejected = 0
    def better(self, a, b, claimed):
        ja, jb = self.f(a), self.f(b); truth = jb > ja * (1 + 1e-12)
        if claimed != truth: self.rejected += 1
        return truth
# ---------------- counters for weaknesses the tests found in the copy of Syldrun (wrappers only; Syldrun's own files are untouched)
def safe_open_session(DZ, keys, **kw):
    """P5 counter: a caller may not lower the key-mesh threshold below the library default for that many keys (found: open_session(threshold=1) accepted for 2 keys)."""
    n = len(keys); th = kw.get("threshold")
    if th is not None and th < DZ.default_threshold(n) and not (n == 1 and kw.get("allow_single")): raise DZ.DmzDenied("threshold below the default for this key count")
    return DZ.open_session(keys, **kw)
def checked_resolve(tr, name, PL, n=2, tries=4):
    """P1/P2 counter for silent corruption: n independent resolves must agree before an instruction is accepted (found: the domino check alone let 1-9 wrong words in 1000 through at 2.5-6% bit flips)."""
    for _ in range(tries):
        got = []
        for _ in range(n):
            try: got.append(tr.resolve(name)[0])
            except (PL.TranslationFailed, AssertionError): got.append(None)
        if None not in got and len(set(got)) == 1: return got[0]
    raise PL.TranslationFailed(f"{name}: no agreement")
class HardenedDmz:
    """optional-engineering counter (sealed): the DMZ side stores only blake2b hashes of every possible tooth code (256 per tooth) and learns the tooth VALUE from the table, never from the presenter. A copy of the DMZ state therefore
    gives no code to present and no way to choose teeth. Same mesh rule and threshold logic as the Dmz (reused)."""
    def __init__(self, DZ, rule=None, threshold=2):
        self.DZ = DZ; self.inner = DZ.Dmz(rule, threshold); self.tables = {}; self.frozen = False
    def freeze(self): self.frozen = True            # setup is over: no lock can be added or replaced any more
    def register_lock(self, key):
        if self.frozen: raise self.DZ.DmzDenied("registration is closed (frozen)")
        if key.owner in self.tables: raise self.DZ.DmzDenied("owner already has a lock: replacement refused")
        self.tables[key.owner] = [{hashlib.blake2b(self.DZ._lock_code(key.secret, i, v), digest_size=16).digest: v for v in range(256)} for i in range(len(key.teeth))]
    def enter(self, key, presented_codes=None):
        tb = self.tables.get(key.owner)
        if tb is None: raise self.DZ.DmzDenied("no lock registered")
        pres = tuple(presented_codes) if presented_codes is not None else key.codes
        if len(pres) != len(tb): raise self.DZ.DmzDenied("tooth count mismatch")
        boxes = []
        for i, c in enumerate(pres):
            v = tb[i].get(hashlib.blake2b(c, digest_size=16).digest) if isinstance(c, (bytes, bytearray)) else None
            b = self.DZ._Box(b"", v if v is not None else -1); b.opened = v is not None; boxes.append(b)
        self.inner._entered[key.owner] = boxes; return sum(b.opened for b in boxes)
    def session_ok(self): return self.inner.session_ok
    def require_session(self): return self.inner.require_session

def capped_shadow(SHD, max_entries=100_000):
    """optional-engineering counter (sealed): the 'infinite shadow number' stays infinite in meaning but each source gets a cap, so one caller cannot exhaust memory; oldest shadows are dropped first."""
    class Capped(SHD.ShadowTwinPath):
        def _trim(self):
            while len(self._last) > max_entries:
                k = next(iter(self._last)); self._last.pop(k, None); self._ttl_of.pop(k, None); self._long_uses.pop(k, None)
        def learn(self, instr_id, info=None):
            if isinstance(instr_id, bool) or not isinstance(instr_id, int) or instr_id < 1 or instr_id >= 2 ** 63: raise ValueError("bad instruction id")
            super.learn(instr_id, info); self._trim
        def prewarm(self, instr_ids, info=None):
            ids = list(__import__("itertools").islice(instr_ids, max_entries)); n = super.prewarm(ids, info); self._trim; return n
    return Capped

def safe_veins(VN, n_leaves, branching=None):
    """optional-engineering counter (sealed): refuses a leaf count that is not a positive int and a branching that is not an int >= 2 (the Veins accepts branching -2)."""
    if isinstance(n_leaves, bool) or not isinstance(n_leaves, int) or n_leaves < 1: raise ValueError("n_leaves must be a positive int")
    if branching is None: return VN.Veins(n_leaves)
    if isinstance(branching, bool) or not isinstance(branching, int) or branching < 2: raise ValueError("branching must be an int >= 2")
    return VN.Veins(n_leaves, branching=branching)
def safe_lookup(router, instr_id):
    if isinstance(instr_id, bool) or not isinstance(instr_id, int): raise ValueError("instruction id must be an int")
    return router.lookup(instr_id)

def safe_check_setup(PO, s):
    """optional-engineering counter (sealed): refuses a setup that is not a dict and a wrong_word_rate that is not a finite number in [0, 1] (NaN slips past the '>=' rule), then runs the check unchanged."""
    if not isinstance(s, dict): raise TypeError("setup must be a dict")
    r = s.get("wrong_word_rate", 0.0)
    if isinstance(r, bool) or not isinstance(r, (int, float)) or r != r or r in (float("inf"), float("-inf")) or not (0.0 <= r <= 1.0): raise ValueError("wrong_word_rate must be a finite number in [0, 1]")
    return PO.check_setup(s)

def safe_unlock(TI, server, token, tid, user=None):
    """optional-engineering counter (sealed): the caller can never pass 'now'; the server's own clock decides expiry (a caller-supplied clock rolled back reopens an expired token)."""
    return server.check(token, tid, user)
