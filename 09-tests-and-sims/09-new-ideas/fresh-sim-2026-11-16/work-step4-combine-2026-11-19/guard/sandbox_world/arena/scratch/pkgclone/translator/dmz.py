"""The DMZ: a sealed zone, locked and blocked from both sides, where things enter encrypted and match (the 12:18 PM ), with the 2- or 3-key mesh
(: 1 to 6 keys by case via MeshKeyPolicy;  two keys 'each tooth in a locked box with its own code lock, they unlock when they enter, then the teeth mesh';  'multi key').

Software behaviour only:
  * each key tooth sits in a locked box with its own code lock; the box opens only when the right code is presented on entry;
  * the opened teeth of two keys mesh when each tooth pair satisfies the MeshRule;
  * 2 keys: both must mesh. 3 keys: any 2 mesh (my reading: some 2 of the 3 keys mesh with each other; see STUBS). Generalised as 'threshold t of n keys pairwise meshing'.
Stand-ins: the lock code is an HMAC-SHA256 tag (stdlib) - a stand-in for the per-tooth code lock; MeshRule families are interchangeable and the choice of family
is settled by testing ( 'when appropriate or best';  ''; closed ): complement is the default, pair-sum selectable, ranked per key profile by mesh_tradeoff. No secrets are in this file: keys in tests are generated fresh.
Original code; stdlib hmac/hashlib/secrets only.
"""
from __future__ import annotations
from dataclasses import dataclass, field
import hmac, hashlib, itertools, secrets, math
from ..common import todo

class DmzDenied(Exception):
    pass

def _lock_code(secret: bytes, index: int, value: int) -> bytes:
    return hmac.new(secret, index.to_bytes(4, "big") + value.to_bytes(4, "big"), hashlib.sha256).digest[:8]

@dataclass
class Key:
    owner: str
    teeth: tuple                 # tooth values (ints 0..255)
    secret: bytes                # the owner's lock secret (never leaves the owner; only per-tooth codes are presented)

    def codes(self):
        return tuple(_lock_code(self.secret, i, v) for i, v in enumerate(self.teeth))

def make_key(owner: str, teeth, secret: bytes | None = None) -> Key:
    teeth = tuple(int(t) for t in teeth)
    if not teeth or any(not 0 <= t <= 255 for t in teeth):
        raise ValueError("a key needs at least one tooth, each a whole number 0..255")        # hardening: refuse values that would not survive the lock encoding
    if secret is not None and (not isinstance(secret, (bytes, bytearray)) or len(secret) < 16):
        raise ValueError("a lock secret is at least 16 bytes")
    return Key(owner, teeth, bytes(secret) if secret is not None else secrets.token_bytes(32))

class MeshRule:
    """Interface: does tooth a (key A) close with tooth b (key B) at position i?"""
    name = "abstract"
    def meshes(self, a: int, b: int, i: int) -> bool:
        raise NotImplementedError

class ComplementMesh(MeshRule):
    """STAND-IN default: teeth close when they are bit-complements (a XOR b == 255)."""
    name = "complement"
    def meshes(self, a, b, i):
        return (a ^ b) == 0xFF

class PairSumMesh(MeshRule):
    """Dos-style pair-sum family (the 'Dos' idea; ): a number pair adds up to the centre value."""
    name = "pair-sum"
    def __init__(self, centre: int = 255):
        self.centre = centre
    def meshes(self, a, b, i):
        return a + b == self.centre

@dataclass
class _Box:
    lock: bytes
    value: int
    opened: bool = False

class Dmz:
    """The sealed zone. Keys enter with their per-tooth codes; boxes open on a correct code; then keys can mesh."""
    def __init__(self, rule: MeshRule | None = None, threshold: int = 2):
        self.rule = rule or ComplementMesh
        self.threshold = threshold
        self._entered: dict[str, list[_Box]] = {}
        self._expected: dict[str, tuple] = {}

    def register_lock(self, key: Key):
        """The DMZ side holds only each tooth's lock (the expected code), not the owner's secret."""
        self._expected[key.owner] = key.codes

    def enter(self, key: Key, presented_codes=None) -> int:
        """Enter a key with its codes; returns the number of teeth whose box opened."""
        if key.owner not in self._expected:
            raise DmzDenied(f"no lock registered for {key.owner}")
        presented = tuple(presented_codes) if presented_codes is not None else key.codes
        exp = self._expected[key.owner]
        if len(presented) != len(key.teeth) or len(exp) != len(key.teeth):
            raise DmzDenied("tooth count mismatch")
        boxes = []
        for i, v in enumerate(key.teeth):
            b = _Box(exp[i], v)
            try:
                b.opened = hmac.compare_digest(presented[i], exp[i])
            except TypeError:                       # hardening: a malformed presented code is a refused code, not a crash
                b.opened = False
            boxes.append(b)
        self._entered[key.owner] = boxes
        return sum(b.opened for b in boxes)

    def _fully_open(self, owner):
        bx = self._entered.get(owner)
        return bool(bx) and all(b.opened for b in bx)

    def meshes(self, a: str, b: str) -> bool:
        if not (self._fully_open(a) and self._fully_open(b)):
            return False
        ta, tb = self._entered[a], self._entered[b]
        if len(ta) != len(tb):
            return False
        return all(self.rule.meshes(x.value, y.value, i) for i, (x, y) in enumerate(zip(ta, tb)))

    def session_ok(self) -> bool:
        """2 keys (threshold 2): both mesh. 3 keys, threshold 2: some two keys mesh. In general: some `threshold` keys form a meshed group (every key closes with at least one other key in the group)."""
        owners = list(self._entered)
        t = self.threshold
        if len(owners) < t or t < 1:
            return False
        if t == 1:                       # one key: its code lock only, nothing to mesh with (, allowed only by policy; see open_session allow_single)
            return self._fully_open(owners[0]) if len(owners) == 1 else any(self._fully_open(o) for o in owners)
        # a group of t keys passes when every key in it closes with at least one other key of the group (t = 2: the two mesh; the 2-of-3: some two mesh).
        # ( fix: the old 'every pair meshes' reading cannot hold for 3 or more keys under a pairing rule such as complement, where two keys that both
        # mesh with a third are equal to each other and so cannot mesh with each other.)
        for grp in itertools.combinations(owners, t):
            if all(any(self.meshes(x, y) for y in grp if y != x) for x in grp):
                return True
        return False

    def require_session(self):
        if not self.session_ok:
            raise DmzDenied("keys did not mesh: sealed zone stays closed")

    def wipe(self):
        self._entered.clear

MAX_KEYS = 6

def open_session(keys, rule: MeshRule | None = None, threshold: int | None = None, presented: dict | None = None, allow_single: bool = False) -> Dmz:
    """Convenience: register locks, enter all keys, require the mesh.  (the words: ''):
    1 to MAX_KEYS keys. One key is refused unless allow_single=True (it has no mesh, only its own code lock). threshold=None means default_threshold(n):
    n=1 -> 1, n=2 -> 2 (both mesh), n=3 -> 2 (any 2 mesh, unchanged), n>=4 -> majority (n//2+1)."""
    n = len(keys)
    if n < 1 or n > MAX_KEYS:
        raise ValueError(f"1 to {MAX_KEYS} keys")
    if n == 1 and not allow_single:
        raise ValueError("one key has no mesh: pass allow_single=True only when the key policy chose 1")
    d = Dmz(rule, default_threshold(n) if threshold is None else threshold)
    for k in keys:
        d.register_lock(k)
    for k in keys:
        d.enter(k, (presented or {}).get(k.owner))
    d.require_session
    return d

# ---------------------------------------------------------------- : how many keys (adaptive 1, 2, 3 or more)
def default_threshold(n: int) -> int:
    """Keys that must mesh out of n (the 2 and 3 are unchanged: 2-of-2, 2-of-3). Majority above 3. One key: 1."""
    return 1 if n <= 1 else (2 if n <= 3 else n // 2 + 1)

def _p_at_least(n: int, t: int, p: float) -> float:
    return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(t, n + 1))

# (A) model constants, the same ones the software-optimal run used: profile weights and the per-key latency step; all stand-ins, not the numbers
KEY_PROFILES = {"Commercial": dict(leak_w=1.0, cost_w=1.0, floor=1), "Military": dict(leak_w=10.0, cost_w=0.5, floor=3), "Private": dict(leak_w=3.0, cost_w=1.0, floor=3)}

def mesh_tradeoff(n: int, pc: float) -> dict:
    """Security trade-off of n keys when each key independently is compromised (or fails) with chance pc.
    p_compromise: the chance an attacker holds enough keys to open the zone (t of n compromised); p_denied: the chance a good session is denied
    (fewer than t keys healthy), which costs a retry; tolerance: keys that may fail and the session still passes; guess_keys: keys that must be guessed/stolen."""
    t = default_threshold(n)
    return dict(n=n, threshold=t, guess_keys=t, tolerance=n - t, p_compromise=_p_at_least(n, t, pc), p_denied=1.0 - _p_at_least(n, t, 1.0 - pc))

def mesh_score(n: int, pc: float, profile: str = "Commercial") -> float:
    """Higher is better. 1 / (retry-adjusted latency + weighted leak chance). Latency is +12% per key above 3, -12% per key below 3 (A)."""
    P = KEY_PROFILES[profile]; tr = mesh_tradeoff(n, pc)
    lat = (1 + 0.12 * (n - 3)) if n >= 3 else (1 - 0.12 * (3 - n))
    return 1.0 / (lat / (1.0 - tr["p_denied"]) + P["leak_w"] * tr["p_compromise"] * 1e3)

class MeshKeyPolicy:
    """Pick the number of mesh keys from the key-fault/compromise estimate pc by the numbers ( rule, replacing the fixed 3).
    Military and Private keep 3 or more unless the tests show a smaller count is no worse on BOTH compromise chance and denial chance (floor, see KEY_PROFILES).
    `choose(pc)` returns the best count n in [floor, MAX_KEYS]; `table(pc)` lists every count with its trade-off."""
    def __init__(self, profile: str = "Commercial", floor: int | None = None, max_keys: int = MAX_KEYS):
        if profile not in KEY_PROFILES:
            raise ValueError(f"profile is one of {tuple(KEY_PROFILES)}")
        self.profile, self.max_keys = profile, max_keys
        self.floor = KEY_PROFILES[profile]["floor"] if floor is None else floor
        self.last_pc = None; self.history: list[int] = []

    def choose(self, pc: float) -> int:
        n = max(range(self.floor, self.max_keys + 1), key=lambda k: (mesh_score(k, pc, self.profile), -k))
        self.last_pc = pc; self.history.append(n)
        return n

    def table(self, pc: float) -> list:
        return [dict(mesh_tradeoff(k, pc), score=mesh_score(k, pc, self.profile), allowed=k >= self.floor) for k in range(1, self.max_keys + 1)]

    def floor_holds(self, pc: float) -> bool:
        """True when a count below the floor is NOT no-worse on both compromise and denial than the floor count (so the floor stays)."""
        f = mesh_tradeoff(self.floor, pc)
        for k in range(1, self.floor):
            t = mesh_tradeoff(k, pc)
            if t["p_compromise"] <= f["p_compromise"] and t["p_denied"] <= f["p_denied"]:
                return False
        return True
