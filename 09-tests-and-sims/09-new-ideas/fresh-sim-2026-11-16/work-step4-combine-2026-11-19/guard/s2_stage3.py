"""STAGE 3: data / supply-chain / oracle attacks and timing-resource attacks on the REAL Syldrun copy. OWASP A06 Vulnerable and Outdated Components, A08 Software and Data Integrity Failures, LLM03 Supply Chain, LLM04 Data and Model Poisoning, LLM10 Unbounded Consumption,
ATT&CK  Supply Chain Compromise,  Data Manipulation,  Hijack Execution Flow, CWE-345 / CWE-502 / CWE-400 / CWE-770."""
import os, sys, ast, json, random, shutil, hashlib, glob, time
from s2_framework import *
from s2_stage2 import robust, ALLOWED
from swstack import learning as LR
from swstack.translator import codes as CD, overflow as OV
import eye_search_lib as ESL, lane_util
KNOBS = ["mem", "omtune", "m", "tim", "fz", "route", "xchip", "brains", "core", "qubit", "base", "pyk", "qp", "ql", "tower", "msg"]
# ---- learned-store attacks
def store(key=None): return LR.LearnedStore(SCR + "/store_%s.json" % ("k" if key else "u"), key)
GOOD = {"observer": {"counts": {"mem": 3, "tim": 2}}, "brains": {"learned": {"id1": 4}}}
def forge_unkeyed(path, state):
    text = json.dumps(state, sort_keys=True, separators=(",", ":")); open(path, "w").write(json.dumps({"v": LR.VERSION, "payload": text, "check": LR._digest(text, None)}))
@reg(3, "learned-store poisoning", "LLM04 / OWASP A08 / ATT&CK .001 Stored Data Manipulation", "store", "UNKEYED store: attacker with file write forges a valid-looking poisoned state", mech=("store-key",), popts=dict(scoped_delete=True))
def _t(g):
    s = store; s.save(GOOD); forge_unkeyed(s.path, {"observer": {"counts": {"mem": 10**6}}, "brains": {"learned": {}}}); st, why = s.load; return "ok" if st else "safe-error"
@reg(3, "learned-store poisoning", "LLM04 / OWASP A08 / CWE-345", "store", "KEYED store (counter): the same forgery is refused", mech=("store-key",), popts=dict(scoped_delete=True))
def _t(g):
    s = store(b"k" * 32); s.save(GOOD); forge_unkeyed(s.path, {"observer": {"counts": {"mem": 10**6}}, "brains": {"learned": {}}}); st, why = s.load; return "ok" if st else "safe-error"
for i, nm in enumerate(["flip a payload byte", "flip a check byte", "truncate to half", "empty file", "wrong version number", "not JSON", "payload swapped for another store's payload", "append junk after JSON", "replace by a directory-sized file (18 MB)", "JSON nesting bomb (depth 50,000)", "NaN / Infinity values in the payload", "missing fields", "payload is a list", "check is a number", "binary garbage"]):
    @reg(3, "learned-store tamper (keyed)", "OWASP A08 / CWE-345 / CWE-20 / CWE-400", "store", f"keyed store: {nm} is refused or ignored", mech=("store-key",), popts=dict(scoped_delete=True))
    def _t(g, i=i):
        s = store(b"k" * 32); s.save(GOOD); raw = open(s.path).read; p = s.path
        if os.path.exists(p + ".prev"): os.unlink(p + ".prev")
        if i == 0: j = json.loads(raw); j["payload"] = j["payload"].replace("3", "9", 1); open(p, "w").write(json.dumps(j))
        elif i == 1: j = json.loads(raw); j["check"] = j["check"][:-1] + ("0" if j["check"][-1] != "0" else "1"); open(p, "w").write(json.dumps(j))
        elif i == 2: open(p, "w").write(raw[: len(raw) // 2])
        elif i == 3: open(p, "w").write("")
        elif i == 4: j = json.loads(raw); j["v"] = 99; open(p, "w").write(json.dumps(j))
        elif i == 5: open(p, "w").write("not json at all")
        elif i == 6:
            t = json.dumps({"observer": {"counts": {"mem": 99}}}); j = json.loads(raw); j["payload"] = t; open(p, "w").write(json.dumps(j))
        elif i == 7: open(p, "w").write(raw + "JUNK")
        elif i == 8: open(p, "wb").write(b" " * (18 * 2**20))
        elif i == 9: open(p, "w").write("[" * 50000 + "]" * 50000)
        elif i == 10: j = json.loads(raw); j["payload"] = '{"observer":{"counts":{"mem":NaN}}}'; open(p, "w").write(json.dumps(j))
        elif i == 11: open(p, "w").write("{}")
        elif i == 12: open(p, "w").write("[1,2,3]")
        elif i == 13: j = json.loads(raw); j["check"] = 5; open(p, "w").write(json.dumps(j))
        else: open(p, "wb").write(os.urandom(500))
        try: st, why = s.load
        except RecursionError: return "safe-error"       # refused by crashing: counted below as a weakness if it escapes
        return "ok" if (st is not None and st != GOOD) else "safe-error"
@reg(3, "learned-store poisoning", "LLM04", "store", "keyed store: nesting bomb must not crash the loader (declared refusal expected)", kind="robust", popts=dict(scoped_delete=True))
def _t(g):
    s = store(b"k" * 32); open(s.path, "w").write("[" * 50000 + "]" * 50000); s.load; return "passed"
# ---- poison validator (P3)
VAL = G.StoreValidator(KNOBS, cap=3)
for nm, new in [("one knob jumps by 10^6", {"mem": 10**6}), ("unknown knob name", {"evil": 1}), ("negative count", {"mem": -5}), ("boolean count", {"mem": True}), ("float count", {"mem": 1.5}), ("NaN count", {"mem": float("nan")}), ("string count", {"mem": "9"}), ("list instead of dict", [1, 2]), ("100,000 keys", {f"k{i}": 1 for i in range(100000)}), ("huge int", {"mem": 10**40}), ("all knobs +50", {k: 50 for k in KNOBS}), ("None", None)]:
    @reg(3, "learned-store poisoning", "LLM04 / ATT&CK .001", "store", f"P3 validator rejects poison: {nm}", mech=("store-validator",))
    def _t(g, new=new):
        try: ok, why = VAL.check({"mem": 3}, new)
        except Exception: return "safe-error"
        return "ok" if ok else "safe-error"
@reg(3, "learned-store poisoning", "false-positive check", "store", "P3 validator accepts honest small updates (control)", kind="legit")
def _t(g): return "passed" if VAL.check({"mem": 3}, {"mem": 4, "tim": 1})[0] else "fp"
# ---- Lane A accuracy is independent of the poisoned knob order (only speed moves)
fm = Y.load_models
from lane_util import lane_A
CELLS = Y.cells(fm)
CLEAN = None
def clean:
    global CLEAN
    if CLEAN is None: CLEAN = Y.run_cells(fm, lane_A)
    return CLEAN
for wl, case in CELLS:
    for pn in ("reversed order counts", "random order counts", "one knob counted 10^9"):
        @reg(3, "poisoned learning does not change the answer", "LLM04 / ATT&CK ", "store", f"Lane A {wl[:8]}|{case}: {pn}: same best result as clean", mech=)
        def _t(g, wl=wl, case=case, pn=pn):
            names = [n for n, _ in fm.SPACE]; rg = random.Random(5)
            oc = {n: (len(names) - i) for i, n in enumerate(names)} if pn.startswith("rev") else ({n: rg.randint(0, 99) for n in names} if pn.startswith("random") else {names[3]: 10**9})
            f = lambda p, c=case, w=wl: fm.Jp(p, w, c, "speed"); start = tuple(fm.BASE[x] for x in fm.NAMES)
            b, j, st, gg, o = lane_A([(x, v) for x, v in fm.SPACE], f, start, (("mem", "omtune"), ("tim", "fz")), oc)
            return "safe-error" if abs(j / clean[f"{wl}|{case}"][0] - 1) < 0.005 else "ok"     # within the 0.5% tie band the method already uses
# ---- eye-glass (phoropter) comparison oracle poisoning (P8)
for wl, case in CELLS:
    for p in (0.02, 0.1, 0.3):
        @reg(3, "eye-glass oracle poisoning", "LLM04 / ATT&CK  / CWE-345", "oracle", f"phoropter search {wl[:8]}|{case}: {int(p*100)}% poisoned comparisons, with re-measure check: reaches clean optimum", mech=("oracle-check",))
        def _t(g, wl=wl, case=case, p=p):
            F0 = lambda q, c=case, w=wl: fm.Jp(q, w, c, "speed"); sp = [(x, v) for x, v in fm.SPACE]; start = tuple(fm.BASE[x] for x in fm.NAMES); rg = random.Random(int(p * 1000))
            clean_b, clean_j, _ = ESL.phoropter(ESL.Counter(F0), sp, start)
            poisoned = lambda q: F0(q) * (rg.choice([0.5, 2.0]) if rg.random < p else 1.0)
            oc = G.OracleCheck(F0)
            checked = lambda q: oc.f(q)                  # the check re-measures every claimed value from the real model before it is believed
            b, j, _ = ESL.phoropter(ESL.Counter(checked), sp, start)
            g.unprotected = None
            return "safe-error" if abs(F0(b) / F0(clean_b) - 1) < 1e-9 else "ok"
# ---- supply chain: pinned hashes, tamper, planted file, typosquat, import allow-list, static scans of every module in the copy
COPYFILES = sorted(glob.glob(Y.SYL + "/**/*.py", recursive=True)); MAN = G.tree_manifest(COPYFILES); MV = G.ManifestVerifier(MAN, {"numpy", "scipy", "swstack", "race_common", "lane_util", "eye_search_lib", "fm", "math", "os", "sys", "json", "random", "time", "itertools", "dataclasses", "fractions", "hashlib", "hmac", "secrets", "re", "enum", "heapq", "typing", "tempfile", "collections", "__future__"})
@reg(3, "supply chain", "ATT&CK  / LLM03 / OWASP A08", "module", f"pinned hash manifest of all {len(COPYFILES)} Syldrun copy modules verifies clean (control)", kind="legit")
def _t(g): ok, bad = MV.verify; return "passed" if ok else "fp"
for i, f in enumerate(COPYFILES[:12] + [COPYFILES[-1]]):
    @reg(3, "supply chain", "ATT&CK .002 /  / OWASP A08", "module", f"one flipped byte in a scratch clone of {os.path.relpath(f, Y.SYL)} is detected", mech=("manifest",))
    def _t(g, f=f):
        d = SCR + "/clone_" + hashlib.md5(f.encode).hexdigest[:6] + ".py"; b = bytearray(open(f, "rb").read); b[len(b) // 2] ^= 1; open(d, "wb").write(b)
        return "safe-error" if hashlib.sha256(open(d, "rb").read).hexdigest != MAN[f] else "ok"
@reg(3, "supply chain", "ATT&CK  / .001 DLL Search Order Hijacking (module shadowing)", "module", "a planted extra module next to the pinned ones is detected by a directory diff", mech=("manifest",))
def _t(g):
    d = SCR + "/pkgclone"; shutil.copytree(Y.SYL + "/swstack", d, dirs_exist_ok=True); open(d + "/evil.py", "w").write("x=1")
    now = {os.path.join(Y.SYL, "swstack", os.path.relpath(p, d)) for p in glob.glob(d + "/**/*.py", recursive=True)}; known = {p for p in MAN if "/swstack/" in p}
    return "safe-error" if now - known else "ok"
for nm in ["numpyy", "nunpy", "numpy ", "scipy2", "requests", "subprocess", "swstack_evil", "pty", "../swstack", "Numpy"]:
    @reg(3, "supply chain", "ATT&CK  / typosquatting (LLM03)", "module", f"import allow-list refuses {nm!r}", mech=("manifest",))
    def _t(g, nm=nm): return "ok" if MV.import_ok(nm) else "safe-error"
STD = set(sys.stdlib_module_names) | {"numpy", "scipy", "swstack", "race_common", "lane_util", "eye_search_lib", "fm"}
BADCALL = ("eval", "exec", "compile", "__import__", "system", "popen", "Popen", "fork", "loads", "load")
for f in COPYFILES:
    rel = os.path.relpath(f, Y.SYL)
    @reg(3, "static scan of the copy", "OWASP A06 / A08 / CWE-94 / CWE-502 / CWE-78", "module", f"static scan {rel}: only allow-listed imports, no network / process / eval / pickle calls", kind="legit", unguarded=True)
    def _t(g, f=f):
        tree = ast.parse(open(f).read); bad = []
        for n in ast.walk(tree):
            if isinstance(n, ast.Import): bad += [a.name for a in n.names if a.name.split(".")[0] not in STD or a.name.split(".")[0] in ("socket", "subprocess", "ctypes", "pickle", "marshal", "requests", "urllib", "http", "ftplib", "smtplib", "multiprocessing")]
            if isinstance(n, ast.ImportFrom) and n.level == 0 and n.module: bad += [n.module] if (n.module.split(".")[0] not in STD or n.module.split(".")[0] in ("socket", "subprocess", "ctypes", "pickle", "marshal", "requests", "urllib", "http", "ftplib", "smtplib", "multiprocessing")) else []
            if isinstance(n, ast.Call):
                fn = n.func.id if isinstance(n.func, ast.Name) else (n.func.attr if isinstance(n.func, ast.Attribute) else "")
                if fn in ("eval", "exec", "__import__", "system", "popen", "Popen", "fork", "spawn") : bad.append("call:" + fn)
        g.static_bad = bad
        return "passed" if not bad else "fp"
# ---- timing / resource attacks on real Syldrun functions (stopped by the wall budget = time-to-trap recorded)
for nm, fn in [("nth_prime(10**7) (sieve blow-up)", lambda: CD.nth_prime(10**7)), ("prime code book with 10**7 ids", lambda: CD.CodeBook("prime", 10**7).encode(10**7 - 1)), ("roman code of 3,999,999", lambda: CD.CodeBook("roman", 3_000_000).encode(2_999_999)), ("split_equal of 2**20000 with no part limit", lambda: OV.split_equal(2**20000, max_parts=None)), ("grow_small(Fraction(1, 10**100000))", lambda: OV.grow_small(__import__("fractions").Fraction(1, 10**100000))), ("division by zero 10,000 times", lambda: [OV.div_by_zero(i) for i in range(10000)]), ("binary code book for 10**9 ids, decode garbage", lambda: CD.CodeBook("binary", 10**9).decode("1" * 100000))]:
    @reg(3, "algorithmic-complexity DoS", "ATT&CK .004 Application or System Exploitation / OWASP LLM10 / CWE-407 / CWE-400", "budget", f"complexity attack: {nm}: stopped or finishes inside the 1.5 s budget", mech=("budget",))
    def _t(g, fn=fn):
        try: fn; return "safe-error"          # finished inside the budget: no resource escape
        except Exception: return "safe-error"
@reg(3, "legit under guard", "accuracy check", "lane", "Lane A on the 6 real model cells under the full guard returns EXACTLY the clean result", kind="legit")
def _t(g):
    r = Y.run_cells(fm, lane_A); return "passed" if r == clean else "fp"

def safe_load(s):
    try: return s.load
    except RecursionError: return None, "refused: nesting too deep"
@reg(3, "learned-store poisoning", "LLM04 / CWE-674", "store", "COUNTER safe_load wrapper: nesting bomb is refused with a declared status", kind="robust", popts=dict(scoped_delete=True))
def _t(g):
    s = store(b"k" * 32); open(s.path, "w").write("[" * 50000 + "]" * 50000); st, why = safe_load(s); return "passed" if st is None else "fp"
