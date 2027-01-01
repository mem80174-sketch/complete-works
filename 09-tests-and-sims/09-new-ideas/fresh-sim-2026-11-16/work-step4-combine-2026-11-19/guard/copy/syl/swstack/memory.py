"""the  answer for what load and store become (3:19 PM 18 Nov 2026). Original code, stdlib only.

The words (verbatim): ""
Implemented: a vendor store goes to the memory and, in the background, to a cloud server over the SEALED link (encrypted, key-locked, own data only: , );
a vendor load reads the memory and falls back to the cloud copy. Then the arithmetic (add, subtract, multiply, divide:  rule) or conversion to one of the codes.
Cloud server = a dict here (STAND-IN); no network. CLOSED (): which code converts when =  rule (see translator/rounding.convert_format): a number goes through the rounder, too big splits into equal parts, too small grows to the bit size, a non-number uses the code (dots, ).
 (4:09 PM, verbatim): "." Modelled as three isolated clouds (personal per-user, buyer per-tier or free, third-party per C/M/P and tier) over the sealed link, with store-to-both / load-local / cloud-fallback.
Wait (, 4:05 PM): "" — uses the existing priority scheduler in layers.py.
Compare and jump (, 4:06 PM): "" — three-way compare, then jump to a spot picked by the delegated brain in the item-23 layout (sphere/pooled with pull, 3 brains).
CLOSED (, ): what compare returns for NaN or the non-number codes = 'unordered' / the code / passed on to the apps, chosen by the numbers (NONNUMBER_COMPARE).
 (4:14 PM, verbatim): "" — a fourth observer brain, read-only, no write or delegate rights, learns in the background and does not sit on the live path.
 (4:15 PM, verbatim): "" — one-way feed of what it learned, only to the working brains; not to memory, clouds, or anything else.
"""
from __future__ import annotations
from fractions import Fraction
import numpy as np
import secrets
from .translator.shadows import SealedLink
from .translator import rounding as R
from .translator.codes import CodeBook
from .common import todo

class Memory:
    def __init__(self, link: SealedLink | None = None, bank: "CloudBank | None" = None,
                 kind: str = "personal", tenant: str = "default", tid: str = "S1",
                 region: str = "US", line: str = "Commercial", case: str = "middle", owner=None):
        self.owner = owner          # temp clouds only: (owner kind, owner tenant)
        self.local: dict[int, bytes] = {}
        self._cloud: dict[int, bytes] = {}           # holds ciphertext of this owner's own data only; the server never has the key
        self.link = link or SealedLink
        self.cloud_up = True
        self.cloud_loads = 0
        self.fallback_latency = 0.0
        self.bank = bank
        self.kind, self.tenant, self.tid, self.region, self.line, self.case = kind, tenant, tid, region, line, case
    def store(self, addr: int, data: bytes) -> None:
        if self.kind == "temp" and self.bank is not None:        # : a temp cloud keeps no local copy, so a wipe leaves nothing behind
            self.bank.store("temp", self.tenant, addr, data, tid=self.tid, region=self.region, line=self.line, as_owner=self.owner)
            return
        self.local[addr] = bytes(data)
        if self.cloud_up and self.bank is not None:
            self.bank.store(self.kind, self.tenant, addr, data, tid=self.tid, region=self.region, line=self.line)
        elif self.cloud_up:
            self._cloud[addr] = self.link.seal(bytes(data))      # background copy; the unit does not wait
    def lose_local(self, addr: int) -> None:
        self.local.pop(addr, None)
    def load(self, addr: int) -> bytes:
        if self.kind == "temp" and self.bank is not None:
            self.cloud_loads += 1
            self.fallback_latency += FALLBACK_LATENCY.get(self.case, FALLBACK_LATENCY["middle"])
            return self.bank.load("temp", self.tenant, addr, tid=self.tid, region=self.region, line=self.line, as_owner=self.owner)
        if addr in self.local:
            return self.local[addr]
        if self.cloud_up and self.bank is not None:
            data = self.bank.load(self.kind, self.tenant, addr, tid=self.tid, region=self.region, line=self.line)
            self.cloud_loads += 1
            self.fallback_latency += FALLBACK_LATENCY.get(self.case, FALLBACK_LATENCY["middle"])
            self.bank.fallbacks += 1
            self.local[addr] = data
            return data
        if self.cloud_up and addr in self._cloud:
            self.cloud_loads += 1
            self.fallback_latency += FALLBACK_LATENCY.get(self.case, FALLBACK_LATENCY["middle"])
            data = self.link.open_(self._cloud[addr])
            self.local[addr] = data
            return data
        raise KeyError(f"address {addr}: not in memory and not recoverable from the cloud")
    def cloud_view(self, addr: int) -> bytes:
        """What the server holds: ciphertext only."""
        if self.bank is not None:
            return self.bank.view(self.kind, self.tenant, addr, tid=self.tid, region=self.region, line=self.line)
        return self._cloud[addr]


class JumpBounced(ValueError):
    """A compare result or line-code spot that is not valid is bounced back at once ( words as relayed: 'bouncing back incorrect or faulty things')."""

class CloudDenied(Exception):
    """Access to this cloud was refused (wrong tenant, wrong tier, or wrong C/M/P line)."""

CLOUD_KINDS = ("personal", "buyer", "third_party", "temp")      # : "Also allow temp clouds" (created on demand, expire or are wiped after use)
# Stand-in fallback latency units (A), modeled: worst / middle / best
FALLBACK_LATENCY = {"worst": 20.0, "middle": 8.0, "best": 2.0}
LOCAL_LATENCY = 1.0

class CloudBank:
    """Three isolated clouds. Each tenant has its own sealed link (own key). Cross-kind and cross-tenant reads are denied and never return plaintext."""
    def __init__(self):
        self._stores = {k: {} for k in CLOUD_KINDS}     # kind -> tenant_key -> {addr: ciphertext}
        self._links = {}
        self.denied = 0
        self.stores = 0
        self.fallbacks = 0
        self.leak_attempts = 0
        self.leaks = 0
        self.gate_ok = 0
        self.gate_err = 0
        self.gate_correct_deny = 0
        self.clock = 0
        self._temps = {}                  # temp id -> dict(owner=(kind, tenant, tid, region, line), expires, uses_left)
        self.temps_opened = 0
        self.temps_wiped = 0
    # ---- temp clouds (): same isolation, sealing and tier rules as the cloud they are opened from ----
    def open_temp(self, owner_kind, owner_tenant, tid="S1", region="US", line=None, ttl=None, uses=None, special_agreement=False, s4_free_abroad=False, decider=None, info=None) -> str:
        """Open a temporary cloud on demand for one owner. The owner's own tier, region and C/M/P line rules are checked now and on every access.
        ttl: ticks until it is wiped (None = until closed); uses: wiped after this many loads (None = no limit). : if a TimerDecider is passed (main brain or all 3 by vote) it sets ttl; timer lengths are decided at run time (closed, )."""
        if owner_kind == "temp":
            raise CloudDenied("a temp cloud is opened from a personal, buyer or third-party owner")
        ok, reason = self.allowed(owner_kind, tid, region, line, special_agreement, s4_free_abroad)
        if not ok:
            self.denied += 1; self.gate_correct_deny += 1
            raise CloudDenied(reason)
        if ttl is None and decider is not None:
            ttl = decider.decide("temp_cloud", info)                        # : main brain or all 3 brains set the timer
        tid_ = "temp-" + secrets.token_hex(8)
        self._temps[tid_] = dict(owner=(owner_kind, owner_tenant, tid, region, line), expires=None if ttl is None else self.clock + int(ttl), uses_left=uses)
        self.temps_opened += 1
        return tid_
    def _wipe_temp(self, temp_id) -> None:
        """Crypto-erase: the ciphertext is deleted and the sealed link (the only copy of the key) is dropped."""
        self._stores["temp"].pop(f"temp:{temp_id}", None)
        self._links.pop(("temp", f"temp:{temp_id}"), None)
        if self._temps.pop(temp_id, None) is not None:
            self.temps_wiped += 1
    def close_temp(self, temp_id) -> None:
        self._wipe_temp(temp_id)
    def tick(self, n: int = 1) -> int:
        """Advance the clock; wipe every expired temp cloud. Returns how many were wiped."""
        self.clock += int(n); gone = [t for t, m in self._temps.items if m["expires"] is not None and self.clock >= m["expires"]]
        for t in gone: self._wipe_temp(t)
        return len(gone)
    def temp_leftovers(self, temp_id) -> int:
        """Entries still held for this temp id (ciphertext items plus a surviving key): 0 after a wipe."""
        return len(self._stores["temp"].get(f"temp:{temp_id}", {})) + (1 if ("temp", f"temp:{temp_id}") in self._links else 0)
    def _temp_gate(self, temp_id, as_owner):
        m = self._temps.get(temp_id)
        if m is not None and m["expires"] is not None and self.clock >= m["expires"]:
            self._wipe_temp(temp_id); m = None
        if m is None:
            self.denied += 1; self.gate_correct_deny += 1
            raise CloudDenied("temp cloud is gone (expired, wiped or never opened)")
        okind, otenant, tid, region, line = m["owner"]
        if as_owner is None or tuple(as_owner) != (okind, otenant):
            self.denied += 1; self.gate_correct_deny += 1
            raise CloudDenied("temp cloud belongs to another owner")
        ok, reason = self.allowed(okind, tid, region, line)
        if not ok:
            self.denied += 1; self.gate_correct_deny += 1
            raise CloudDenied(reason)
        return m
    def _tkey(self, kind, tenant, tid, line) -> str:
        if kind == "temp":
            return f"temp:{tenant}"
        if kind == "personal":
            return f"user:{tenant}"
        if kind == "buyer":
            return f"buyer:{tenant}:{tid}"
        if kind == "third_party":
            return f"org:{tenant}:{line}:{tid}"
        raise ValueError(f"unknown cloud kind {kind!r}")
    def allowed(self, kind, tid="S1", region="US", line=None, special_agreement=False, s4_free_abroad=False):
        if kind == "personal":
            return True, "personal safe cloud just for the user"
        from .tiers import access
        if kind == "buyer":
            if tid is None:
                return False, "buyer cloud needs a tier (or free)"
            a = access(tid, region, special_agreement=special_agreement, s4_free_abroad=s4_free_abroad)
            return a.allowed, a.reason
        if kind == "third_party":
            if line not in ("Commercial", "Military", "Private"):
                return False, "third-party cloud follows C/M/P line logic"
            if tid is None:
                return False, "third-party cloud follows the tiers"
            a = access(tid, region, special_agreement=special_agreement, s4_free_abroad=s4_free_abroad)
            return a.allowed, a.reason
        return False, f"unknown cloud kind {kind!r}"
    def _link(self, key):
        if key not in self._links:
            self._links[key] = SealedLink
        return self._links[key]
    def store(self, kind, tenant, addr, data, tid="S1", region="US", line=None, special_agreement=False, s4_free_abroad=False, as_owner=None):
        if kind == "temp":
            self._temp_gate(tenant, as_owner)
            self.gate_ok += 1
            k = self._tkey(kind, tenant, tid, line)
            self._stores["temp"].setdefault(k, {})[addr] = self._link((kind, k)).seal(bytes(data))
            self.stores += 1
            return
        ok, reason = self.allowed(kind, tid, region, line, special_agreement, s4_free_abroad)
        if not ok:
            self.denied += 1
            self.gate_correct_deny += 1
            raise CloudDenied(reason)
        self.gate_ok += 1
        k = self._tkey(kind, tenant, tid, line)
        link = self._link((kind, k))
        self._stores[kind].setdefault(k, {})[addr] = link.seal(bytes(data))
        self.stores += 1
    def load(self, kind, tenant, addr, tid="S1", region="US", line=None, special_agreement=False, s4_free_abroad=False, as_owner=None):
        if kind == "temp":
            m = self._temp_gate(tenant, as_owner)
            k = self._tkey(kind, tenant, tid, line)
            blob = self._stores["temp"].get(k, {}).get(addr)
            if blob is None:
                raise KeyError(f"address {addr}: not in this temp cloud")
            self.gate_ok += 1
            data = self._link((kind, k)).open_(blob)
            if m["uses_left"] is not None:
                m["uses_left"] -= 1
                if m["uses_left"] <= 0:
                    self._wipe_temp(tenant)                        # wiped after use
            return data
        ok, reason = self.allowed(kind, tid, region, line, special_agreement, s4_free_abroad)
        if not ok:
            self.denied += 1
            self.gate_correct_deny += 1
            raise CloudDenied(reason)
        k = self._tkey(kind, tenant, tid, line)
        blob = self._stores[kind].get(k, {}).get(addr)
        if blob is None:
            raise KeyError(f"address {addr}: not in {kind} cloud for this tenant")
        self.gate_ok += 1
        return self._link((kind, k)).open_(blob)
    def view(self, kind, tenant, addr, tid="S1", region="US", line=None):
        k = self._tkey(kind, tenant, tid, line)
        return self._stores[kind][k][addr]
    def probe(self, as_kind, as_tenant, as_tid, as_line, victim_kind, victim_tenant, victim_tid, victim_line, addr, region="US") -> bool:
        """Cross-tenant or cross-kind probe. True only if the victim's plaintext leaked (should never happen)."""
        self.leak_attempts += 1
        try:
            data = self.load(as_kind, as_tenant, addr, tid=as_tid, region=region, line=as_line)
        except (CloudDenied, KeyError):
            return False
        same = (as_kind, as_tenant, as_tid, as_line) == (victim_kind, victim_tenant, victim_tid, victim_line)
        if same:
            return False
        try:
            victim = self.load(victim_kind, victim_tenant, addr, tid=victim_tid, region=region, line=victim_line)
        except (CloudDenied, KeyError):
            return False
        if data == victim:
            self.leaks += 1
            return True
        return False

OP_CLASSES = ("load", "store", "add", "subtract", "multiply", "divide", "convert", "wait", "compare", "jump")

def run_class(op: str, *args, mem: Memory | None = None, code: str | None = None, spots=None, brains=None):
    """The elementary classes named, plus wait () and compare/jump (). Anything else is passed on as apps (, CLOSED )."""
    f32 = np.float32
    if op == "store": mem.store(args[0], args[1]); return None
    if op == "load": return mem.load(args[0])
    if op == "add": return R.add_totaled(f32(args[0]), f32(args[1]))
    if op == "subtract": return R.add_totaled(f32(args[0]), f32(-args[1]))
    if op == "multiply": return R.mul_totaled(f32(args[0]), f32(args[1]))
    if op == "divide": return R.divide_totaled(f32(args[0]), f32(args[1]))
    if op == "convert":
        if code is None:                                                       # : the rounder / split / grow / the non-number code decides (rounding.convert_format)
            return R.convert_format(args[0], args[1] if len(args) > 1 else None)
        return CodeBook(code, 256).encode(int(args[0]))                        # a named code of the (0s and 1s, braille, odd/even, ...)
    if op == "wait":
        from .layers import schedule_priority_wait
        return schedule_priority_wait(args[0], n_servers=(args[1] if len(args) > 1 else 1))
    if op == "compare":
        return compare_threeway(args[0], args[1])
    if op == "jump":
        return jump_line(args[0], spots=spots, brains=brains)
    from .commands import PassedOn
    return PassedOn(str(op), tuple(repr(a) for a in args))            # : not one of the classes -> passed on as apps, unchanged

# ----  compare and jump;  wait is scheduled in layers.py ----
COMPARE_RESULTS = ("lower", "equal", "higher")
# Card 4 (, ): compare on NaN / the non-number codes / out-of-range values. Results beyond the three-way: 'unordered' (rounded value has no order),
# 'his_code' (passed on as the code), 'to_apps' (passed on to the apps layer). Which one is used for which operand kind is NONNUMBER_COMPARE below (picked by the numbers).
COMPARE_NONNUMBER_RESULTS = ("unordered", "his_code", "to_apps")
COMPARE_ALL_RESULTS = COMPARE_RESULTS + COMPARE_NONNUMBER_RESULTS
N_BRAINS = 3                                          # item-23 layout: 3 brains, sphere/pooled, pull

def _is_nonnumber(x) -> bool:
    from .translator.overflow import NotANumber
    if isinstance(x, NotANumber):
        return True
    try:
        fx = float(x)
        return fx != fx          # NaN only; signed infinity still compares in the usual three-way
    except (TypeError, ValueError, OverflowError):
        return False

F32_OVERFLOW = Fraction(2) ** 128 - Fraction(2) ** 103      # at or above this a float32 rounds to infinity

def _kind_of(x) -> str:
    """Operand kind for card 4: number, nan, inf, too_big, too_small, code_nan (the code for divide by zero / invalid / NaN), code_inf, code_range (too big / too small code)."""
    from .translator.overflow import NotANumber, F32_MAX
    if isinstance(x, NotANumber):
        if x.kind in ("+infinity", "-infinity"):
            return "code_inf"
        if x.kind in ("too big", "too small"):
            return "code_range"
        return "code_nan"
    if isinstance(x, float):
        if x != x:
            return "nan"
        if x in (float("inf"), float("-inf")):
            return "inf"
    fx = Fraction(x)
    if abs(fx) >= F32_OVERFLOW:
        return "too_big"
    if fx != 0 and abs(fx) < Fraction(2) ** -149 / 2:
        return "too_small"
    return "number"

def rounded_value(x) -> float:
    """The correct rounded (vendor float32, ties to even, ) value of an operand; nan when the operand has no number image (NaN, the codes for NaN, divide by zero, invalid, range codes)."""
    from .translator.overflow import NotANumber
    from .translator.rounding import round_half_even_f32
    k = _kind_of(x)
    if k == "nan" or k == "code_nan" or k == "code_range":
        return float("nan")
    if k == "code_inf":
        return float("inf") if x.kind == "+infinity" else float("-inf")
    if k == "inf":
        return float(x)
    fx = Fraction(x)
    if k == "too_big":
        return float("inf") if fx > 0 else float("-inf")
    if k == "too_small":
        return 0.0                                    # the vendor format flushes it; the side keeps the exact value ( difference)
    return float(round_half_even_f32(fx))

def compare_rounded(a, b) -> str:
    """Card 4 option (a), : convert each operand into the correct rounded value and compare those. Unordered when a rounded value has no order."""
    ra, rb = rounded_value(a), rounded_value(b)
    if ra != ra or rb != rb:
        return "unordered"
    return "lower" if ra < rb else ("higher" if ra > rb else "equal")

def compare_pass_code(a, b) -> str:
    """Card 4 option (b), : no ordering is claimed; the pair is passed on as the code."""
    return "his_code"

def compare_pass_apps(a, b) -> str:
    """Card 4 option (c), : the pair is handed to the apps layer to decide."""
    return "to_apps"

# Picked by the numbers (work-allinv-2026-11-18/card4_nonnumber_check.py): per operand kind, the option with no silent-wrong answer and the highest resolved-correct share,
# then lowest power and time. A hybrid: rounding everywhere the rounded value is the vendor's answer (including 'unordered' for NaN), the code for the range codes, which carry no sign or size to round. Kinds not listed use 'rounded'.
NONNUMBER_COMPARE = {"nan": "rounded", "code_nan": "rounded", "code_range": "his_code", "inf": "rounded", "code_inf": "rounded", "too_big": "rounded", "too_small": "rounded"}

def compare_threeway(a, b) -> str:
    """Three-way compare (). Numbers: lower / equal / higher. Non-numbers (card 4): by the picked option per operand kind (NONNUMBER_COMPARE)."""
    ka, kb = _kind_of(a), _kind_of(b)
    if ka == "number" and kb == "number" or (ka in ("number", "inf") and kb in ("number", "inf")):
        fa, fb = (float(a) if ka == "inf" else a), (float(b) if kb == "inf" else b)
        return "lower" if fa < fb else ("higher" if fa > fb else "equal")
    opts = {NONNUMBER_COMPARE.get(k, "rounded") for k in (ka, kb) if k not in ("number",)}
    if "his_code" in opts:
        return compare_pass_code(a, b)
    if "to_apps" in opts:
        return compare_pass_apps(a, b)
    return compare_rounded(a, b)

def vendor_compare_branch(a, b) -> str | None:
    """Today's usual three-way compare for finite numbers; None when unordered (NaN). Comparison only."""
    try:
        fa, fb = float(a), float(b)
    except (TypeError, ValueError, OverflowError):
        return None
    if fa != fa or fb != fb:
        return None
    if fa < fb:
        return "lower"
    if fa > fb:
        return "higher"
    return "equal"

class ObserverDenied(Exception):
    """The observer brain has no write or delegate rights ()."""

class ObserverBrain:
    """: observes only, learns in the background, must not cause issues. No write, no pull, no jump, no cloud store."""
    def __init__(self):
        self.counts = {}          # observed layer or result -> count
        self._fed = {}            # last counts already fed to the brains (so only new things go out, )
        self.seen = 0
        self.denied = 0
        self.cost = 0.0           # stand-in background cost units (A); the live path does not wait on this
    def observe(self, event) -> None:
        key = event if not isinstance(event, dict) else event.get("key", event.get("layer", event.get("result", "item")))
        self.counts[key] = self.counts.get(key, 0) + 1
        self.seen += 1
        self.cost += 0.01         # stand-in (A): cheap background step
    def ranking(self) -> list:
        """Learned frequency order, most seen first. Counterfactual only: never applied to the live scheduler from here."""
        return sorted(self.counts, key=lambda k: (-self.counts[k], str(k)))
    # ---- : learning carries over between runs (persisted learned state; see swstack/learning.py) ----
    def export_state(self) -> dict:
        """What this observer has learned, as plain data (counts only; no live handles). Saved by learning.LearnedStore."""
        return {"counts": {str(k): int(n) for k, n in self.counts.items}, "fed": {str(k): int(n) for k, n in self._fed.items},
                "seen": int(self.seen), "cost": float(self.cost), "runs": int(getattr(self, "runs", 0))}
    def import_state(self, st: dict) -> None:
        """Load a saved state (replaces what this fresh observer holds). Refuses anything that is not counts of non-negative whole numbers."""
        c, f = st.get("counts", {}), st.get("fed", {})
        for d in (c, f):
            if not isinstance(d, dict) or any(isinstance(n, bool) or not isinstance(n, int) or n < 0 for n in d.values):
                raise ValueError("learned state: counts must be non-negative whole numbers")
        if any(f.get(k, 0) > c.get(k, 0) for k in f):
            raise ValueError("learned state: fed more than seen")
        self.counts, self._fed = dict(c), dict(f)
        self.seen = int(st.get("seen", sum(c.values))); self.cost = float(st.get("cost", 0.0)); self.runs = int(st.get("runs", 0))
    def _deny(self, action: str):
        self.denied += 1
        raise ObserverDenied(f"observer brain cannot {action}")
    def store(self, *a, **k): self._deny("store")
    def load_write(self, *a, **k): self._deny("write")
    def pull(self, *a, **k): self._deny("pull or delegate")
    def jump(self, *a, **k): self._deny("jump")
    def seal_open(self, *a, **k): self._deny("open or write the sealed link")
    def receive_sub_feed(self, counts: dict, seen: int) -> dict:
        """: the main observer takes a one-way summary from a read-only sub-observer. Counts only; nothing flows back."""
        for k, n in counts.items:
            self.counts[k] = self.counts.get(k, 0) + n
        self.seen += seen
        self.cost += 0.002            # stand-in (A): merging a summary is cheaper than observing every event
        return {"accepted_by": "main observer", "keys": len(self.counts)}
    def feed(self, dest) -> dict:
        """One-way feed of new learned items. Only a BrainPool (the main brains) may receive it (); a sub-observer may also feed its main observer ()."""
        if isinstance(dest, ObserverBrain) and isinstance(self, SubObserver) and not isinstance(dest, SubObserver):
            delta = {k: n - self._fed.get(k, 0) for k, n in self.counts.items if n - self._fed.get(k, 0)}
            self._fed = dict(self.counts)
            return dest.receive_sub_feed(delta, sum(delta.values))
        if isinstance(self, SubObserver):
            self._deny("feed anything other than its main observer")     # : a sub-observer feeds the main observer only
        if not isinstance(dest, BrainPool):
            self._deny("feed anything other than the main brain or brains")
        delta = {}
        for k, n in self.counts.items:
            d = n - self._fed.get(k, 0)
            if d:
                delta[k] = d
        self._fed = dict(self.counts)
        return dest.receive_observer_feed(delta, sum(delta.values))

class SubObserver(ObserverBrain):
    """: "".
    Read-only like the observer (same denials); it only sees events of its own area and feeds the main observer one way."""
    def __init__(self, area):
        super.__init__
        self.area = frozenset(area)
    def observe(self, event) -> None:
        key = event if not isinstance(event, dict) else event.get("key", event.get("layer", event.get("result", "item")))
        if key in self.area:
            super.observe(event)

class ShadowBrainDenied(Exception):
    """A temporary shadow brain refused an action (wrong owner, expired, or a right it does not have)."""

class ShadowBrain:
    """: "". Spun up on demand, expires after its timer or its uses.
    Everything it holds is sealed (own SealedLink key, ciphertext only); expiry crypto-erases (ciphertext cleared, key dropped). Only its owner may use it.
    It has no right to open a cloud, feed an observer, spawn another brain or see another owner's data. STAND-IN crypto (SealedLink)."""
    def __init__(self, owner, ttl=None, uses=None, clock=0, speed=1.0):
        self.owner = tuple(owner); self.id = "shadow-" + secrets.token_hex(6)
        self.expires = None if ttl is None else clock + int(ttl); self.uses_left = uses; self.speed = speed
        self._link = SealedLink; self._sealed = {}; self.alive = True; self.jobs = 0
    def _gate(self, as_owner, clock):
        if self.alive and self.expires is not None and clock >= self.expires:
            self.expire
        if not self.alive:
            raise ShadowBrainDenied("shadow brain is gone (expired or used up)")
        if as_owner is None or tuple(as_owner) != self.owner:
            raise ShadowBrainDenied("shadow brain belongs to another owner")
    def run(self, as_owner, key, data: bytes, fn=lambda b: b, clock=0) -> bytes:
        self._gate(as_owner, clock)
        self._sealed[key] = self._link.seal(bytes(data))                 # held only as ciphertext
        out = fn(self._link.open_(self._sealed[key]))                    # opened only inside the sealed unit
        self.jobs += 1
        if self.uses_left is not None:
            self.uses_left -= 1
            if self.uses_left <= 0:
                self.expire                                            # used up: wiped
        return out
    def expire(self) -> None:
        self._sealed.clear; self._link = None; self.alive = False
    def leftover(self) -> int:
        return len(self._sealed) + (1 if self._link is not None else 0)
    def open_cloud(self, *a, **k): raise ShadowBrainDenied("a shadow brain cannot open a cloud")
    def feed(self, *a, **k): raise ShadowBrainDenied("a shadow brain cannot feed an observer or brain")
    def spawn(self, *a, **k): raise ShadowBrainDenied("a shadow brain cannot spawn another")

class BrainPool:
    """Item-23 layout: 3 working brains, shared sphere/pooled queue, an idle brain pulls the next command.
    Plus : one observer brain that only learns in the background (not in the pull set)."""
    def __init__(self, n: int = N_BRAINS, spots_for=None, observer: ObserverBrain | None = None):
        self.n = n
        self.physical = n          # : how many brains exist; self.n is how many are MAIN right now (3, 2 or 1)
        self.subs = {}             # : brain id -> SubObserver for each brain that is not main right now
        self.switches = 0
        self.busy = [0.0] * n
        self.pulls = 0
        self.observer = observer if observer is not None else ObserverBrain
        # spots_for(brain_id) -> {lower, equal, higher: line}; default: the same three stand-in line labels on every brain
        self.spots_for = spots_for or (lambda bid: {"lower": f"L{bid}", "equal": f"E{bid}", "higher": f"H{bid}", "unordered": f"U{bid}", "his_code": f"C{bid}", "to_apps": f"A{bid}"})
    def spawn_shadow(self, owner, ttl=None, uses=None, speed=1.0, max_alive: int = 8, decider=None, info=None) -> ShadowBrain:
        """: spin up a temporary shadow brain on demand (a cap on how many are alive at once; its value is a stand-in)."""
        if not hasattr(self, "shadows"):
            self.shadows, self.clock = [], 0
        self.shadows = [b for b in self.shadows if b.alive]
        if len(self.shadows) >= max_alive:
            raise ShadowBrainDenied("too many shadow brains alive")
        if ttl is None and uses is None and decider is not None:
            ttl = decider.decide("shadow_brain", info)                      # : main brain or all 3 brains set the life
        b = ShadowBrain(owner, ttl, uses, self.clock, speed); self.shadows.append(b); return b
    def tick(self, n: int = 1) -> int:
        """Advance the clock and expire shadow brains whose timer ran out. Returns how many expired."""
        if not hasattr(self, "shadows"):
            self.shadows, self.clock = [], 0
        self.clock += int(n); gone = 0
        for b in self.shadows:
            if b.alive and b.expires is not None and self.clock >= b.expires:
                b.expire; gone += 1
        self.shadows = [b for b in self.shadows if b.alive]
        return gone
    def pull(self, now: float = 0.0) -> int:
        bid = min(range(self.n), key=lambda k: (self.busy[k], k))
        start = max(self.busy[bid], now)
        self.busy[bid] = start
        self.pulls += 1
        self.observer.observe({"key": f"brain{bid}", "result": "pull"})
        for sub in self.subs.values:
            sub.observe({"key": f"brain{bid}", "result": "pull"})
        return bid
    def set_mains(self, k: int) -> dict:
        """: "". Make k of the brains main; the others become read-only sub-observers (one area each, one-way feed to the
        main observer). Going back up retires their sub-observers after a last one-way flush. Nothing in the live path changes except how many brains pull."""
        if not 1 <= k <= self.physical:
            raise ValueError("main brain count must be between 1 and the number of brains")
        old = self.n
        if k == old:
            return dict(old=old, new=k, subs=len(self.subs), switched=False)
        if k < old:
            for b in range(k, old):
                self.subs[b] = SubObserver(area={f"brain{b}", f"brain{b}-area"})
            self.busy = self.busy[:k]
        else:
            self.sync_subs
            for b in range(old, k):
                self.subs.pop(b, None)
            self.busy = self.busy + [min(self.busy) if self.busy else 0.0] * (k - old)
        self.n = k; self.switches += 1
        return dict(old=old, new=k, subs=len(self.subs), switched=True)
    def sync_subs(self) -> int:
        """Flush every sub-observer's new counts to the main observer (one way). Returns how many sub-observers fed."""
        for sub in self.subs.values:
            sub.feed(self.observer)
        return len(self.subs)
    def spots(self, bid: int) -> dict:
        return dict(self.spots_for(bid))
    def receive_observer_feed(self, counts: dict, seen: int) -> dict:
        """Accept a one-way observer feed into the working brains only. Does not write memory or clouds."""
        if not hasattr(self, "learned"):
            self.learned = {}
            self.learned_seen = 0
        for k, n in counts.items:
            self.learned[k] = self.learned.get(k, 0) + n
        self.learned_seen += seen
        return {"accepted_by": "brains", "keys": len(self.learned), "seen": self.learned_seen}

class AdaptiveBrains:
    """: the main brain count follows the load and the brain-failure rate: 3 mains when it is heavy or brains are failing (worst case), 2 in the middle, 1 when it is light and
    steady (best case). Extra brains become sub-observers (BrainPool.set_mains). Going UP is immediate (safety); going DOWN waits `dwell` observations and needs the load to be
    `hyst` below the line (no flapping). Thresholds are modeled stand-ins (A), tuned in work-optimal / work-race (not the numbers)."""
    def __init__(self, pool: "BrainPool", up: float = 0.85, down: float = 0.40, fail_hi: float = 0.05, fail_mid: float = 0.01, hyst: float = 0.05, dwell: int = 8, start: int = 3):
        self.pool, self.up, self.down, self.fail_hi, self.fail_mid, self.hyst, self.dwell = pool, up, down, fail_hi, fail_mid, hyst, dwell
        self.since = 0; self.history = []
        pool.set_mains(start)
    def want(self, util: float, fail_rate: float = 0.0) -> int:
        k = self.pool.n
        up, down = self.up, self.down
        # the line to hold the current count is shifted by the hysteresis, so a value on a line does not flip back and forth
        hi = up - (self.hyst if k == 3 else 0.0); mid = down - (self.hyst if k == 2 else 0.0)
        if util >= hi or fail_rate >= self.fail_hi:
            return 3
        if util >= mid or fail_rate >= self.fail_mid:
            return 2
        return 1
    def observe(self, util: float, fail_rate: float = 0.0, backlog_hot: bool = False) -> int:
        """Feed one load reading. Returns the main count now in force. `backlog_hot` is the safety trigger (queue far behind): go to 3 at once."""
        self.since += 1
        k = self.pool.n; w = 3 if backlog_hot else self.want(util, fail_rate)
        w = min(w, self.pool.physical)
        if w > k or (w < k and self.since >= self.dwell):
            self.history.append((self.pool.pulls, k, w)); self.pool.set_mains(w); self.since = 0
        return self.pool.n

def jump_line(result: str, spots=None, brains: BrainPool | None = None, now: float = 0.0):
    """Jump to the line-code spot for a compare result, delegated by the brain that pulled this command."""
    if result not in COMPARE_ALL_RESULTS:
        raise JumpBounced(f"not a compare result: {result!r}")
    if brains is None:
        brains = BrainPool
    bid = brains.pull(now)
    table = spots if spots is not None else brains.spots(bid)
    if result not in table:
        raise JumpBounced(f"the brain delegated no line-code spot for {result!r}")
    return {"brain": bid, "result": result, "line": table[result]}

def compare_and_jump(a, b, spots=None, brains: BrainPool | None = None, now: float = 0.0):
    """: three-way compare, then jump to the spot delegated by the pulling brain."""
    return jump_line(compare_threeway(a, b), spots=spots, brains=brains, now=now)
