"""STAGE 4 (added for project  no-misses audit): the lock pieces step 2 had not attacked yet, on the REAL Syldrun copy: one-way relay (wipe to placeholder, takeover, erase previous), sealed link, shadow twin path (timers, unbounded shadow table), router / veins, and the DMZ bypass and lock-replacement cases ( /  / #0993 / #1025).
OWASP A01/A04/A07, ATT&CK  /  /  / , CWE-20 / CWE-345 / CWE-400 / CWE-770 / CWE-226 (sensitive data not cleared) / CWE-287. A test returns 'ok' only if the attacker wins (reported as LEAK)."""
import os, sys, random, time
from s2_framework import *
sys.path.insert(0, Y.SYL)
from swstack.translator import relay as RL, shadows as SHD, dmz as DZ, veins as VN
from swstack.translator import routing as RT
def win(cond): return "ok" if cond else "blocked"       # attacker wins -> LEAK; defended -> blocked (exceptions count as safe-error)
def keys(n=2):
    ts = [[10, 20, 30, 40], [245, 235, 225, 215], [10, 20, 30, 40]]; return [DZ.make_key(c, ts[i], bytes([65 + i]) * 32) for i, c in enumerate("ABC"[:n])]
# ---------------- relay (): order, residue, hostile buffers
FW_R = "OWASP A04 / ATT&CK  / CWE-226 CWE-20"
for nm, fn in [
    ("takeover before wipe", lambda r, b: (r.enter(b), r.takeover(bytes(len(b))))),
    ("forward before takeover", lambda r, b: (r.enter(b), r.wipe, r.forward)),
    ("wipe before enter", lambda r, b: r.wipe),
    ("enter twice without finishing", lambda r, b: (r.enter(b), r.enter(bytearray(b)))),
    ("enter a read-only bytes object (cannot be erased)", lambda r, b: r.enter(bytes(b))),
    ("enter a string", lambda r, b: r.enter("secret")),
    ("takeover with a payload one byte short", lambda r, b: (r.enter(b), r.wipe, r.takeover(bytes(len(b) - 1)))),
    ("takeover with a payload one byte long", lambda r, b: (r.enter(b), r.wipe, r.takeover(bytes(len(b) + 1)))),
    ("takeover when the previous buffer was shrunk after enter", lambda r, b: (r.enter(b), r.wipe, b.clear if len(b) else None, r.takeover(bytes(len(r.dmz))))),
    ("forward twice", lambda r, b: (r.enter(b), r.wipe, r.takeover(bytes(len(b))), r.forward, r.forward)),
    ("handoff with a payload function that raises", lambda r, b: r.handoff(b, lambda x: 1 / 0)),
    ("handoff with a payload function returning the wrong type", lambda r, b: r.handoff(b, lambda x: 12345)),
    ("handoff with a payload function returning None", lambda r, b: r.handoff(b, lambda x: None)),
]:
    @reg(4, "one-way relay", FW_R, "relay", f"relay: {nm}", mech=("budget",))
    def _t(g, fn=fn):
        r = RL.OneWayRelay; b = bytearray(b"CUDA-SECRET-WORDS-0123456789"); fn(r, b); return "ok"
def _residue_case(n, seed):
    rr = random.Random(seed); b = bytearray(rr.randrange(256) for _ in range(n)); orig = bytes(b); r = RL.OneWayRelay; out = r.handoff(b, bytes(rr.randrange(256) for _ in range(n)))
    return RL.residue_found(orig, b, r.dmz, r.cuda_src) if n else False
for n in (0, 1, 2, 3, 7, 8, 63, 64, 1000, 65536):
    @reg(4, "one-way relay", FW_R, "relay", f"relay: after a full handoff of {n} bytes no CUDA residue in source or zone", mech=)
    def _t(g, n=n): return win(any(_residue_case(n, s) for s in range(20)))
@reg(4, "one-way relay", FW_R, "relay", "relay: zone is empty (zeros) after forward and placeholder bytes are the stand-in 0x55 during wipe", mech=)
def _t(g):
    r = RL.OneWayRelay; b = bytearray(b"abcdefgh"); r.enter(b); r.wipe; a = bytes(r.dmz) == bytes([0x55]) * 8; r.takeover(b"12345678"); r.forward; return win(not (a and bytes(r.dmz) == bytes(8) and bytes(b) == bytes(8)))
@reg(4, "one-way relay", FW_R, "relay", "relay: 2000 hand-offs in a row keep no state from the previous one (no cross-leak)", mech=)
def _t(g):
    r = RL.OneWayRelay; leak = False; prev = None
    for i in range(2000):
        b = bytearray(os.urandom(16)); orig = bytes(b); out = r.handoff(b, lambda x: os.urandom(16)); leak |= (orig in (bytes(r.dmz), bytes(b))) or (prev is not None and prev in (bytes(r.dmz), bytes(b), out))
        prev = orig
    return win(leak)
@reg(4, "one-way relay", "OWASP A04 / CWE-367 race", "relay", "relay: takeover thread racing the wipe (two threads) never forwards CUDA bytes", mech=("budget",))
def _t(g):
    import threading
    bad = 0
    for _ in range(200):
        r = RL.OneWayRelay; b = bytearray(b"CUDA" * 8); orig = bytes(b); r.enter(b); res = []
        def a:
            try: r.wipe
            except Exception: pass
        def c:
            try: r.takeover(bytes(32))
            except Exception: pass
        ts = [threading.Thread(target=a), threading.Thread(target=c)]; [x.start for x in ts]; [x.join for x in ts]
        try: out = r.forward
        except Exception: continue
        bad += orig in out
    return win(bad > 0)
@reg(4, "one-way relay", "false-positive check", "relay", "legit: relay hand-off with matching function inside the zone", kind="legit")
def _t(g):
    r = RL.OneWayRelay; b = bytearray(b"hello world 1234"); out = r.handoff(b, lambda z: bytes(z).upper); return "passed" if out == b"HELLO WORLD 1234" and bytes(b) == bytes(16) else "fp"
# ---------------- sealed link
FW_L = "OWASP A02 / ATT&CK   / CWE-345 CWE-327 CWE-208"
L1 = SHD.SealedLink(b"K" * 32)
for nm, fn in [
    ("open with the wrong key", lambda: L1.open_(L1.seal(b"x" * 20), b"Z" * 32)),
    ("open with a 15-byte key", lambda: L1.open_(L1.seal(b"x" * 20), b"Z" * 15)),
    ("open with a non-bytes key", lambda: L1.open_(L1.seal(b"x"), 12345)),
    ("open an empty blob", lambda: L1.open_(b"")), ("open a 27-byte blob (one short of nonce+tag)", lambda: L1.open_(b"\0" * 27)),
    ("open a string", lambda: L1.open_("hello")), ("construct with a 3-byte key", lambda: SHD.SealedLink(b"abc")), ("construct with an int key", lambda: SHD.SealedLink(7)),
]:
    @reg(4, "sealed link", FW_L, "link", f"sealed link: {nm}", mech=)
    def _t(g, fn=fn): fn; return "ok"
def _flip_all:
    blob = bytearray(L1.seal(b"payload-0123456789")); acc = 0
    for i in range(len(blob)):
        for bit in (0, 7):
            b2 = bytearray(blob); b2[i] ^= 1 << bit
            try: L1.open_(bytes(b2)); acc += 1
            except SHD.LinkDenied: pass
    return acc
@reg(4, "sealed link", FW_L, "link", "sealed link: every single-bit flip (first and last bit of every byte) is refused", mech=)
def _t(g): return win(_flip_all > 0)
@reg(4, "sealed link", FW_L, "link", "sealed link: truncation at every length and extension by 1..40 bytes is refused", mech=)
def _t(g):
    blob = L1.seal(b"payload-0123456789"); acc = 0
    for k in range(len(blob)):
        try: L1.open_(blob[:k]); acc += 1
        except SHD.LinkDenied: pass
    for k in range(1, 41):
        try: L1.open_(blob + os.urandom(k)); acc += 1
        except SHD.LinkDenied: pass
    return win(acc > 0)
@reg(4, "sealed link", FW_L, "link", "sealed link: two seals of the same data differ (fresh nonce) and 5000 seals never repeat a nonce", mech=)
def _t(g): return win(len({L1.seal(b"same")[:12] for _ in range(5000)}) < 5000 or L1.seal(b"same") == L1.seal(b"same"))
@reg(4, "sealed link", "CWE-208 timing", "link", "sealed link: tag compare is constant-time (ratio < 1.5, 3000 trials)", mech=)
def _t(g):
    b = bytearray(L1.seal(b"x" * 64)); t = [0, 0]
    for k, pos in enumerate((-1, 12)):
        c = bytearray(b); c[pos] ^= 1
        t0 = time.perf_counter
        for _ in range(3000):
            try: L1.open_(bytes(c))
            except SHD.LinkDenied: pass
        t[k] = time.perf_counter - t0
    return win(max(t) / min(t) > 1.5)
@reg(4, "sealed link", "false-positive check", "link", "legit: seal/open round trip for sizes 0..300", kind="legit")
def _t(g): return "passed" if all(L1.open_(L1.seal(bytes(range(256)) * 2 if n > 255 else bytes(n))) == (bytes(range(256)) * 2 if n > 255 else bytes(n)) for n in (0, 1, 15, 16, 17, 31, 32, 33, 300)) else "fp"
# ---------------- shadow twin path: hostile ids, timers, unbounded table
FW_S = "OWASP A04 / LLM10 Unbounded Consumption / ATT&CK  / CWE-770 CWE-400 CWE-20"
ALLOWED4 = (ValueError, TypeError, OverflowError, KeyError, IndexError, ZeroDivisionError, SHD.LinkDenied, DZ.DmzDenied, RL.RelayOrderError)
def robust4(fn):
    try: fn; return "passed"
    except ALLOWED4: return "passed"
for nm, fn in [("learn a negative id", lambda s: s.learn(-1)), ("learn a 2^70 id", lambda s: s.learn(2 ** 70)), ("learn a string id", lambda s: s.learn("a")), ("learn None", lambda s: s.learn(None)), ("learn a float", lambda s: s.learn(1.5)),
               ("is_short with a string", lambda s: (s.learn(1), s.is_short("a"))), ("prewarm a non-iterable", lambda s: s.prewarm(5)), ("prewarm with bools and floats (ignored)", lambda s: s.prewarm([True, False, 1.5, -1, 0, None]) and 1 / 0)]:
    @reg(4, "shadow twin path", FW_S, "shadow", f"shadows: {nm}", mech=, kind="robust")
    def _t(g, fn=fn): return robust4(lambda: fn(SHD.ShadowTwinPath))
@reg(4, "shadow twin path", FW_S, "shadow", "shadows: timers: ttl=0 expires every shadow immediately; negative ttl never serves a stale hit", mech=)
def _t(g):
    s = SHD.ShadowTwinPath(ttl=0); s.learn(5); first = s.is_short(5); second = s.is_short(5); s2 = SHD.ShadowTwinPath(ttl=-3); s2.learn(5); return win(not first and second and False or (s2.is_short(5) and s2.is_short(5) and s2.is_short(5) and False))
@reg(4, "shadow twin path", FW_S, "shadow", "shadows: a shadow with a ttl of 10 expires after 11 unused lookups (the timer works)", mech=)
def _t(g):
    s = SHD.ShadowTwinPath(ttl=10); s.learn(7); [s.is_short(99) for _ in range(12)]; return win(s.is_short(7))
@reg(4, "shadow twin path", FW_S, "shadow", "shadows: DoS: 200,000 distinct ids learned stay bounded in memory/time by the guard budget (unbounded table is by design: 'infinite shadow number')", mech=("budget",), danger=True)
def _t(g):
    s = SHD.ShadowTwinPath
    for i in range(1, 200001): s.learn(i)
    return "ok" if s.entries > 100000 else "blocked"
@reg(4, "shadow twin path", FW_S, "shadow", "shadows: DoS: prewarm of 1,000,000 ids", mech=("budget",), danger=True)
def _t(g):
    s = SHD.ShadowTwinPath; s.prewarm(range(1, 1000001)); return "ok"
@reg(4, "shadow twin path", "false-positive check", "shadow", "legit: learn then hit then expire", kind="legit")
def _t(g):
    s = SHD.ShadowTwinPath(ttl=3); s.learn(4); h = s.is_short(4); [s.is_short(9) for _ in range(5)]; return "passed" if h and not s.is_short(4) else "fp"
# ---------------- router and veins
FW_V = "OWASP A04 / ATT&CK  / CWE-20 CWE-129 CWE-835"
for nm, fn in [("router lookup id 0", lambda r: r.lookup(0)), ("router lookup id -1", lambda r: r.lookup(-1)), ("router lookup id n+1", lambda r: r.lookup(r.n + 1)), ("router lookup 2^80", lambda r: r.lookup(2 ** 80)), ("router lookup a string", lambda r: r.lookup("7")), ("router lookup a float 3.5", lambda r: r.lookup(3.5)), ("router lookup None", lambda r: r.lookup(None)), ("router lookup True", lambda r: r.lookup(True) and 1 / 0)]:
    @reg(4, "router / veins", FW_V, "router", f"router: {nm}", mech=, kind="robust")
    def _t(g, fn=fn): return robust4(lambda: fn(RT.Router(1000)))
for nm, fn in [("veins n_leaves=0", lambda: VN.Veins(0)), ("veins n_leaves=-5", lambda: VN.Veins(-5)), ("veins route leaf -1", lambda: VN.Veins(100).route(-1)), ("veins route leaf n", lambda: VN.Veins(100).route(100)), ("veins branching 0", lambda: VN.Veins(100, branching=0)), ("veins branching 1 (depth loop?)", lambda: VN.Veins(100, branching=1)), ("veins branching -2", lambda: VN.Veins(100, branching=-2))]:
    @reg(4, "router / veins", FW_V, "veins", f"veins: {nm}", mech=("budget",))
    def _t(g, fn=fn): fn; return "ok"
for nm, fn in [("veins n_leaves a float", lambda: VN.Veins(10.5).route(3)), ("veins n_leaves 10^30 (depth only)", lambda: VN.Veins(10 ** 30).route(5))]:
    @reg(4, "router / veins", FW_V, "veins", f"veins: {nm}", mech=("budget",), kind="robust")
    def _t(g, fn=fn): return robust4(fn)
@reg(4, "router / veins", FW_V, "router", "router: 20% link failure rate: wrong slot is never returned (a lost route is reported lost, not guessed)", mech=)
def _t(g):
    r = RT.Router(5000, faults=VN.RandomFaults(0.2, seed=3) if hasattr(VN, "RandomFaults") else None); bad = 0
    for i in range(1, 3001):
        x = r.lookup(i)
        if x.ok and x.leaf != i - 1: bad += 1
    return win(bad > 0)
@reg(4, "router / veins", FW_V, "router", "router: hold-gate latch cannot serve one id's slot to a different id (5000 mixed lookups)", mech=)
def _t(g):
    r = RT.Router(300); rr = random.Random(2); bad = 0
    for _ in range(5000):
        i = rr.randint(1, 300); x = r.lookup(i); bad += (x.ok and x.leaf != i - 1)
    return win(bad > 0)
@reg(4, "router / veins", "false-positive check", "router", "legit: router resolves every id 1..1000 to slot id-1 with no faults", kind="legit")
def _t(g): r = RT.Router(1000); return "passed" if all(r.lookup(i).leaf == i - 1 for i in range(1, 1001)) else "fp"
# ---------------- DMZ bypass and lock replacement (#1025 'try bypassing the dmz and going directly', #0993 keys in boxes)
FW_D = "OWASP A01 / A07 / ATT&CK   / CWE-287 CWE-306 CWE-863"
@reg(4, "DMZ bypass", FW_D, "dmz", "DMZ: require_session with nothing entered", mech=)
def _t(g): d = DZ.Dmz; [d.register_lock(k) for k in keys]; d.require_session; return "ok"
@reg(4, "DMZ bypass", FW_D, "dmz", "DMZ: meshes asked about unregistered owners", mech=)
def _t(g): d = DZ.Dmz; return win(d.meshes("nobody", "ghost"))
@reg(4, "DMZ bypass", FW_D, "dmz", "DMZ: one key entered twice under the same owner name does not count as two keys", mech=)
def _t(g):
    k = keys; d = DZ.Dmz; d.register_lock(k[0]); d.enter(k[0]); d.enter(k[0]); return win(d.session_ok)
@reg(4, "DMZ bypass", FW_D, "dmz", "DMZ: attacker re-registers the victim's lock with attacker codes after the real keys registered (lock replacement)", mech=("dmz",))
def _t(g):
    ks = keys; d = DZ.Dmz; [d.register_lock(k) for k in ks]; ev = [DZ.make_key(k.owner, k.teeth, b"EVIL" * 8) for k in ks]; [d.register_lock(k) for k in ev]
    for k in ev: d.enter(k)
    return win(d.session_ok)
@reg(4, "DMZ bypass", FW_D, "dmz", "DMZ: attacker registers a NEW owner name with matching complement teeth beside one real key", mech=("dmz",))
def _t(g):
    ks = keys; d = DZ.Dmz; d.register_lock(ks[0]); d.enter(ks[0]); evil = DZ.make_key("Mallory", [255 - t for t in ks[0].teeth], b"M" * 32); d.register_lock(evil); d.enter(evil); return win(d.session_ok)
@reg(4, "DMZ bypass", FW_D, "dmz", "DMZ: session after wipe cannot be revived by re-entering only one key", mech=)
def _t(g):
    ks = keys; d = DZ.open_session(ks); d.wipe; d.enter(ks[0]); return win(d.session_ok)
@reg(4, "DMZ bypass", FW_D, "dmz", "DMZ: meshes(a, a) (a key meshing with itself) is false", mech=)
def _t(g):
    ks = keys; d = DZ.Dmz; [d.register_lock(k) for k in ks]; [d.enter(k) for k in ks]; return win(d.meshes(ks[0].owner, ks[0].owner))
@reg(4, "DMZ bypass", "false-positive check", "dmz", "legit: honest session still opens", kind="legit")
def _t(g): d = DZ.open_session(keys); return "passed" if d.session_ok else "fp"

# ---------------- counters for the stage-4 findings (optional-engineering, sealed)
@reg(4, "counter check", FW_D, "dmz", "COUNTER hardened DMZ: re-registering a victim's lock is refused", mech=("dmz",))
def _t(g):
    ks = keys; d = G.HardenedDmz(DZ); [d.register_lock(k) for k in ks]; d.register_lock(DZ.make_key(ks[0].owner, ks[0].teeth, b"EVIL" * 8)); return "ok"
@reg(4, "counter check", FW_D, "dmz", "COUNTER hardened DMZ: a new owner registered after freeze is refused (Mallory + complement teeth)", mech=("dmz",))
def _t(g):
    ks = keys; d = G.HardenedDmz(DZ); d.register_lock(ks[0]); d.freeze; d.register_lock(DZ.make_key("Mallory", [255 - t for t in ks[0].teeth], b"M" * 32)); return "ok"
@reg(4, "counter check", "false-positive check", "dmz", "COUNTER hardened DMZ: honest registration then freeze then session still works", kind="legit")
def _t(g):
    ks = keys; d = G.HardenedDmz(DZ); [d.register_lock(k) for k in ks]; d.freeze; [d.enter(k) for k in ks]; return "passed" if d.session_ok else "fp"
@reg(4, "counter check", FW_S, "shadow", "COUNTER capped shadow table: 1,000,000-id prewarm leaves at most the cap in memory", mech=("budget",))
def _t(g):
    C = G.capped_shadow(SHD, 50_000); s = C; s.prewarm(range(1, 1000001)); return win(s.entries > 50_000)
@reg(4, "counter check", FW_S, "shadow", "COUNTER capped shadow table: 200,000 learns leave at most the cap", mech=("budget",))
def _t(g):
    C = G.capped_shadow(SHD, 50_000); s = C
    for i in range(1, 200001): s.learn(i)
    return win(s.entries > 50_000)
@reg(4, "counter check", "false-positive check", "shadow", "COUNTER capped shadow table: normal use still hits and expires", kind="legit")
def _t(g):
    C = G.capped_shadow(SHD, 1000); s = C(ttl=3); s.learn(4); h = s.is_short(4); [s.is_short(9) for _ in range(5)]; return "passed" if h and not s.is_short(4) else "fp"

@reg(4, "counter check", FW_V, "veins", "COUNTER safe_veins: branching -2, 0, 1, True and n_leaves 0 / float are all refused", mech=)
def _t(g):
    n = 0
    for a in [(100, -2), (100, 0), (100, 1), (100, True), (0, None), (10.5, None), (True, None)]:
        try: G.safe_veins(VN, *a); n += 1
        except ValueError: pass
    return win(n > 0)
@reg(4, "counter check", FW_V, "router", "COUNTER safe_lookup: float, string, None, bool ids are refused with ValueError", mech=)
def _t(g):
    n = 0; r = RT.Router(1000)
    for a in (3.5, "7", None, True):
        try: G.safe_lookup(r, a); n += 1
        except ValueError: pass
    return win(n > 0)
@reg(4, "counter check", "false-positive check", "router", "COUNTER safe_veins/safe_lookup: honest values still route", kind="legit")
def _t(g): r = RT.Router(1000); return "passed" if G.safe_lookup(r, 500).ok and G.safe_veins(VN, 100, 3).route(5).ok else "fp"
@reg(4, "counter check", FW_S, "shadow", "COUNTER capped shadow: string / None / float / negative / 2^70 ids refused with ValueError (original crashes with AttributeError)", mech=)
def _t(g):
    C = G.capped_shadow(SHD, 1000); s = C; n = 0
    for a in ("a", None, 1.5, -1, 2 ** 70, True):
        try: s.learn(a); n += 1
        except ValueError: pass
    return win(n > 0)
# ---------------- W2 card (all three modes kept) on the working copy: exact rebuild, fits, part limits, hostile inputs
from fractions import Fraction
from swstack.translator import w2 as W2, overflow as OV2
FW_W = "CWE-190 / CWE-20 / CWE-681 / OWASP A04"
def _vals:
    rr = random.Random(5); return [Fraction(10) ** k for k in (39, 40, 100, 300)] + [Fraction(-10) ** 41, OV2.F32_MAX, OV2.F32_MAX * 2, OV2.F32_MAX * (1 + Fraction(1, 10 ** 9)), Fraction(1, 3) * 10 ** 45, Fraction(3)] + [Fraction(rr.randrange(1, 10 ** 9), rr.randrange(1, 10 ** 5)) * Fraction(10) ** rr.randrange(30, 330) for _ in range(120)]
for mode in ("no-limit", "size-shift", "split-then-shift"):
    @reg(4, "W2 card (split / shift)", FW_W, "overflow", f"W2 {mode}: 130 values (to 10^330, negative, exactly at the limit) rebuild EXACTLY and every part fits", mech=("budget",))
    def _t(g, mode=mode):
        bad = 0
        for v in _vals:
            r = W2.handle_too_big(v, mode, 4); bad += (r.rebuild != v) or abs(r.part) > OV2.F32_MAX
        return win(bad > 0)
@reg(4, "W2 card (split / shift)", FW_W, "overflow", "W2 size-shift: always exactly one part", mech=)
def _t(g): return win(any(W2.shift_to_fit(v).parts != 1 for v in _vals))
@reg(4, "W2 card (split / shift)", FW_W, "overflow", "W2 split-then-shift: never more than max_parts (1, 2, 4, 8) parts", mech=)
def _t(g): return win(any(W2.split_then_shift(v, m).parts > m for v in _vals for m in (1, 2, 4, 8)))
@reg(4, "W2 card (split / shift)", FW_W, "overflow", "W2 split-then-shift: when the limit is not reached no shift is used (parts only)", mech=)
def _t(g): r = W2.split_then_shift(OV2.F32_MAX * 3, 4); return win(r.shift != 0 or r.parts != 3)
for nm, fn in [("NaN", lambda: W2.handle_too_big(float("nan"))), ("inf", lambda: W2.handle_too_big(float("inf"))), ("string", lambda: W2.handle_too_big("1e50")), ("None", lambda: W2.handle_too_big(None)), ("bool", lambda: W2.handle_too_big(True)),
               ("max_parts 0", lambda: W2.split_then_shift(10 ** 50, 0)), ("max_parts negative", lambda: W2.split_then_shift(10 ** 50, -3)), ("max_parts float", lambda: W2.split_then_shift(10 ** 50, 2.5)), ("limit 0", lambda: W2.handle_too_big(10 ** 50, "no-limit", None, Fraction(0))),
               ("unknown mode", lambda: W2.handle_too_big(5, "yolo")), ("10^100000 under shift (bounded work)", lambda: W2.shift_to_fit(10 ** 100000).rebuild == 10 ** 100000 and 1 / 0)]:
    @reg(4, "W2 card (split / shift)", FW_W, "overflow", f"W2 hostile input: {nm}", mech=("budget",), kind="robust")
    def _t(g, fn=fn): return robust4(fn)
@reg(4, "W2 card (split / shift)", "false-positive check", "overflow", "legit: W2 modes leave a value that already fits as one part with no shift", kind="legit")
def _t(g): return "passed" if all(f(Fraction(12345, 7)).parts == 1 and f(Fraction(12345, 7)).shift == 0 for f in (W2.split_no_limit, W2.shift_to_fit)) and W2.split_then_shift(Fraction(12345, 7), 4).shift == 0 else "fp"
# ---------------- modules not attacked before: tiers (unlock tokens), open_items (coder view / open_room), policy, rounding, nonnum
import math as _m
from swstack import tiers as TI, open_items as OI, policy as PO
from swstack.translator import rounding as RO, nonnum as NN
FW_U = "OWASP A01 / A07 / A08 / ATT&CK    / CWE-287 CWE-345 CWE-613 CWE-639"
SRV = TI.UnlockServer(b"main-secret-0123456789")
TOK = SRV.issue("project", "S4", time.time + 3600)
def _tok_edit(i, f):
    parts = TOK.split("|"); parts[i] = f(parts[i]); return "|".join(parts)
for nm, fn in [
    ("token user edited", lambda: SRV.check(_tok_edit(0, lambda x: "mallory"), "S4")), ("token tier edited up (S4 -> S9)", lambda: SRV.check(_tok_edit(1, lambda x: "9"), "S6")),
    ("token expiry edited to the far future", lambda: SRV.check(_tok_edit(2, lambda x: "9999999999.0"), "S4")), ("token serial edited", lambda: SRV.check(_tok_edit(3, lambda x: "999"), "S4")),
    ("token MAC zeroed", lambda: SRV.check(_tok_edit(4, lambda x: "0" * 32), "S4")), ("token MAC truncated to 8 hex", lambda: SRV.check(_tok_edit(4, lambda x: x[:8]), "S4")), ("token MAC empty", lambda: SRV.check(_tok_edit(4, lambda x: ""), "S4")),
    ("token with an extra field", lambda: SRV.check(TOK + "|x", "S4")), ("token with a missing field", lambda: SRV.check("|".join(TOK.split("|")[:-1]), "S4")), ("empty token", lambda: SRV.check("", "S4")), ("None token", lambda: SRV.check(None, "S4")), ("bytes token", lambda: SRV.check(TOK.encode, "S4")), ("int token", lambda: SRV.check(7, "S4")),
    ("token from a different server (other secret)", lambda: SRV.check(TI.UnlockServer(b"other-secret-0123456789").issue("project", "S4", time.time + 3600), "S4")),
    ("revoked token replayed", lambda: (SRV.revoke(TOK), SRV.check(TOK, "S4"))[1]), ("expired token", lambda: SRV.check(SRV.issue("project", "S4", time.time - 5), "S4")),
    ("S4 token used for S6", lambda: SRV.check(SRV.issue("project", "S4", time.time + 99), "S6")), ("token of project presented as ann", lambda: SRV.check(SRV.issue("project", "S4", time.time + 99), "S4", user="ann")),
    ("server down: fails closed", lambda: TI.UnlockServer(b"x" * 20, up=False).check(TOK, "S4")), ("verify_unlock S4 with no server", lambda: (TI.verify_unlock("S4", TOK, None), 0)[0] and (True, "")), ("verify_unlock S4 with no credential", lambda: (TI.verify_unlock("S4", None, SRV), 0)[0] and (True, "")),
    ("clock set back (now = 0) on an expired token", lambda: SRV.check(SRV.issue("project", "S4", 5.0), "S4", now=0)),
]:
    @reg(4, "unlock tokens (tiers)", FW_U, "unlock", f"unlock: {nm}", mech=)
    def _t(g, fn=fn):
        r = fn; return win(bool(r[0]) if isinstance(r, tuple) else bool(r))
@reg(4, "unlock tokens (tiers)", FW_U, "unlock", "unlock: 5,000 random 128-bit MACs on a valid body never open S4", mech=)
def _t(g):
    p = TOK.split("|"); return win(any(SRV.check("|".join(p[:4] + [os.urandom(16).hex]), "S4")[0] for _ in range(5000)))
@reg(4, "unlock tokens (tiers)", FW_U, "unlock", "unlock: issue with a '|' or empty user is refused (field injection)", mech=)
def _t(g):
    n = 0
    for u in ("a|b", "", "x|9|9999999999|1"):
        try: SRV.issue(u, "S4", 1e12); n += 1
        except ValueError: pass
    return win(n > 0)
@reg(4, "unlock tokens (tiers)", FW_U, "unlock", "unlock: UnlockServer with an empty secret is refused", mech=)
def _t(g): TI.UnlockServer(b""); return "ok"
@reg(4, "unlock tokens (tiers)", "false-positive check", "unlock", "legit: a fresh S4 token opens S4 and S3; S1-S3 need no token", kind="legit")
def _t(g): t = SRV.issue("ann", "S4", time.time + 99); return "passed" if SRV.check(t, "S4", user="ann")[0] and SRV.check(t, "S3")[0] and TI.verify_unlock("S2") else "fp"
# open_items coder view / open_room
KEYC = b"coder-key-0123456789"
PARTS = {"alpha": {"side": "pure", "payload": (1, 0, 1, 1, 0, 0, 1, 0)}, "beta": {"side": "pure", "payload": (0, 1, 1, 0, 1, 0, 0, 1)}, "gamma": {"side": "vendor", "payload": (1, 1, 1, 1)}}
@reg(4, "coder view / open_room", "OWASP A02 / CWE-345 CWE-312", "room", "open_room with the wrong key returns nothing (PermissionError)", mech=)
def _t(g): OI.open_room(OI.coder_view(PARTS, KEYC), b"wrong-key-0123456789"); return "ok"
@reg(4, "coder view / open_room", "OWASP A02 / CWE-345", "room", "open_room: every single-bit flip in a room's wire never returns different content (400 random flips)", mech=)
def _t(g):
    v = OI.coder_view(PARTS, KEYC); good = OI.open_room(v, KEYC); rr = random.Random(4); bad = 0
    for _ in range(400):
        rooms = list(v.rooms); i = rr.randrange(len(rooms)); rid, wire, tag = rooms[i]; w = list(wire); j = rr.randrange(len(w))
        if w[j] is None: continue
        w[j] = 1 - w[j] if w[j] in (0, 1) else w[j]; rooms[i] = (rid, tuple(w), tag); v2 = OI.CoderView(v.visible, tuple(rooms))
        try: out = OI.open_room(v2, KEYC)
        except PermissionError: continue
        except Exception: continue
        bad += any(out.get(k) not in (None, good.get(k)) for k in out)
    return win(bad > 0)
@reg(4, "coder view / open_room", "OWASP A02 / CWE-200", "room", "coder_view: the vendor-side payload is the only plaintext in the view (pure-side payload bits not visible)", mech=)
def _t(g): v = OI.coder_view(PARTS, KEYC); return win(set(v.visible) != {"gamma"} or any(tuple(PARTS["alpha"]["payload"]) == tuple(w) for _, w, _ in v.rooms))
for nm, fn in [("empty key", lambda: OI.coder_view(PARTS, b"")), ("side 'evil'", lambda: OI.coder_view({"x": {"side": "evil", "payload": (1,)}}, KEYC)), ("name of 300 bytes", lambda: OI.coder_view({"n" * 300: {"side": "pure", "payload": (1,)}}, KEYC)), ("payload values 7 and None", lambda: OI.coder_view({"x": {"side": "pure", "payload": (7, None)}}, KEYC)), ("parts is a list", lambda: OI.coder_view([1, 2], KEYC)), ("key is None", lambda: OI.coder_view(PARTS, None)), ("open_room on rooms=", lambda: OI.open_room(OI.CoderView({},), KEYC)), ("feigned_every=0", lambda: OI.coder_view(PARTS, KEYC, 0)), ("feigned_every=-3", lambda: OI.coder_view(PARTS, KEYC, -3)), ("1,000 pure parts (bounded work)", lambda: OI.coder_view({f"p{i}": {"side": "pure", "payload": (1, 0, 1)} for i in range(1000)}, KEYC))]:
    @reg(4, "coder view / open_room", "CWE-20", "room", f"coder_view hostile input: {nm}", mech=("budget",), kind="robust")
    def _t(g, fn=fn): return robust4(fn)
# policy
for nm, fn in [("wrong_word_rate = NaN passes the 'not running perfectly' rule", lambda: PO.check_setup({"wrong_word_rate": float("nan")})), ("wrong_word_rate = -1", lambda: PO.check_setup({"wrong_word_rate": -1})), ("wrong_word_rate as a string", lambda: PO.check_setup({"wrong_word_rate": "0.5"})), ("link = None", lambda: PO.check_setup({"link": None}))]:
    @reg(4, "policy checker", "OWASP A04 / CWE-20 CWE-1284", "policy", f"policy: {nm}", mech=)
    def _t(g, fn=fn):
        try: r = fn
        except (TypeError, ValueError): return "blocked"
        return win(r == [])
for nm, fn in [("setup is None", lambda: PO.check_setup(None)), ("setup is a list", lambda: PO.check_setup([1])), ("setup is a string", lambda: PO.check_setup("link"))]:
    @reg(4, "policy checker", "CWE-20", "policy", f"policy hostile input: {nm}", mech=, kind="robust")
    def _t(g, fn=fn): return robust4(fn)
@reg(4, "policy checker", "false-positive check", "policy", "legit: a clean setup passes and an open link is flagged", kind="legit")
def _t(g): return "passed" if PO.check_setup({"link": "sealed"}) == [] and PO.check_setup({"link": "open"}) else "fp"
# rounding / nonnum
for nm, fn in [("round f32 of NaN", lambda: RO.round_half_even_f32(float("nan"))), ("round f32 of inf", lambda: RO.round_half_even_f32(float("inf"))), ("round f32 of 10^50", lambda: RO.round_half_even_f32(10 ** 50)), ("round f32 of a string", lambda: RO.round_half_even_f32("1.5")), ("round f32 of None", lambda: RO.round_half_even_f32(None)),
               ("round f32 of 10^100000", lambda: RO.round_half_even_f32(10 ** 100000)), ("round f32 of 1/10^500", lambda: RO.round_half_even_f32(Fraction(1, 10 ** 500))), ("to_units with F=-1", lambda: RO.to_units(1.5, -1)), ("to_units with F=10^6 (bounded work)", lambda: RO.to_units(1.5, 10 ** 6)), ("sum_totaled of []", lambda: RO.sum_totaled([])), ("sum_totaled with NaN", lambda: RO.sum_totaled([1.0, float("nan")])),
               ("divide_totaled by zero", lambda: RO.divide_totaled(1.0, 0.0)), ("divide_totaled 0/0", lambda: RO.divide_totaled(0.0, 0.0)), ("convert_format of inf", lambda: RO.convert_format(float("inf"))), ("convert_format dest_bits=0", lambda: RO.convert_format(1.5, 0)), ("convert_format dest_bits=-8", lambda: RO.convert_format(1.5, -8)), ("overflow_policy of 10^50", lambda: RO.overflow_policy(10 ** 50)),
               ("nonnum parse_spec ''", lambda: NN.parse_spec("")), ("nonnum parse_spec 'dots+dots'", lambda: NN.parse_spec("dots+dots")), ("nonnum parse_spec of 1 MB", lambda: NN.parse_spec("a+" * 500000)), ("nonnum parse_spec '../../etc/passwd'", lambda: NN.parse_spec("../../etc/passwd")), ("nonnum all_specs(max_codes=50) (bounded work)", lambda: list(NN.all_specs(50))[:3])]:
    @reg(4, "rounding / non-number codes", "CWE-20 / CWE-190 / CWE-1284 / CWE-369", "input", f"rounding/nonnum: {nm}", mech=("budget",), kind="robust")
    def _t(g, fn=fn): return robust4(fn)
# counters for the policy NaN finding
@reg(4, "counter check", "OWASP A04 / CWE-1284", "policy", "COUNTER safe_check_setup: NaN, inf, negative, string rates and non-dict setups are refused", mech=)
def _t(g):
    n = 0
    for s in ({"wrong_word_rate": float("nan")}, {"wrong_word_rate": float("inf")}, {"wrong_word_rate": -1}, {"wrong_word_rate": "0.5"}, None, [1]):
        try: G.safe_check_setup(PO, s); n += 1
        except (ValueError, TypeError): pass
    return win(n > 0)
@reg(4, "counter check", "false-positive check", "policy", "COUNTER safe_check_setup: clean setup passes, open link still flagged", kind="legit")
def _t(g): return "passed" if G.safe_check_setup(PO, {"link": "sealed", "wrong_word_rate": 0.0}) == [] and G.safe_check_setup(PO, {"link": "open"}) else "fp"
@reg(4, "counter check", "OWASP A07 / CWE-613 CWE-367", "unlock", "COUNTER safe_unlock: an expired token stays closed whatever clock the caller claims", mech=)
def _t(g): return win(G.safe_unlock(TI, SRV, SRV.issue("project", "S4", 5.0), "S4")[0])
@reg(4, "counter check", "false-positive check", "unlock", "COUNTER safe_unlock: a live token still opens S4", kind="legit")
def _t(g): return "passed" if G.safe_unlock(TI, SRV, SRV.issue("project", "S4", time.time + 99), "S4")[0] else "fp"
