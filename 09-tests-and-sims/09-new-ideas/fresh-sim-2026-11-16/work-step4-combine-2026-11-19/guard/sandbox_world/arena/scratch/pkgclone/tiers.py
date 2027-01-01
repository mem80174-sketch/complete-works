"""The S1-S10 tier ladder, exactly as sorted in SOFTWARE-DESIGN-BRIEF-2026-11-18.md section 6A and region rules of 6C.

Source of every row: the 9:18, 9:40, 9:48, 10:00, 10:30 and 10:46 AM answers (brief sections 2-8E). The sorting itself was delegated by the owner.
Closed : how an unlock is granted and checked (OS-D, from  words). Still open: prices (market based, the to set).
"""
from __future__ import annotations
from dataclasses import dataclass
from .common import todo

@dataclass(frozen=True)
class Tier:
    id: str                 # "S1".."S10"
    n: int
    band: str               # bottom / middle / top
    chip: str               # chip tier it follows (brief 6A)
    line: str               # Commercial / Military (generic) / Private
    package: str
    pieces: tuple
    price: str              # free / paid
    region: str             # default region rule

LADDER = (
    Tier("S1", 1, "bottom", "T1 Edge, cheapest", "Commercial", "Starter hybrid + free pure version", ("guide",), "free", "worldwide"),
    Tier("S2", 2, "bottom", "T2 Workstation", "Commercial", "Starter hybrid + free pure version", ("guide",), "free", "worldwide"),
    Tier("S3", 3, "bottom", "T3 Datacentre, cheapest", "Commercial", "Starter hybrid + free pure version", ("guide",), "free", "worldwide"),
    Tier("S4", 4, "middle", "Value T4, cheapest", "Commercial", "Middle hybrid 1", ("test kit",), "free", "us-free; abroad free only if judged safe per product and country, else first paid tier abroad"),
    Tier("S5", 5, "middle", "Best T4, cheapest", "Commercial", "Middle hybrid 2", ("test kit",), "paid", "paid, abroad allowed"),
    Tier("S6", 6, "middle", "T3 Datacentre, best-in-slot", "Commercial", "Middle hybrid 3", ("test kit",), "paid", "paid, abroad allowed"),
    Tier("S7", 7, "middle", "Value T4, best-in-slot", "Commercial", "Middle hybrid 4", ("test kit", "tool"), "paid", "US only by default; allies/others only under special NDAs and contracts"),
    Tier("S8", 8, "top", "Best T4, best-in-slot", "Commercial", "Full new CUDA", ("tool", "translator"), "paid", "US only by default; maybe allies/others under special NDAs and contracts"),
    Tier("S9", 9, "top", "Military (generic) line", "Military", "Full new CUDA", ("translator", "tool"), "paid", "US only"),
    Tier("S10", 10, "top", "Private line", "Private", "Full new CUDA", ("translator", "tool"), "paid", "US only"),
)
BY_ID = {t.id: t for t in LADDER}
PIECE_ORDER = ("guide", "test kit", "tool", "translator")      # brief section 5 (the 9:48 and 10:30 AM answers)

@dataclass(frozen=True)
class Access:
    allowed: bool
    price: str
    reason: str
    needs_unlock: bool

def tier(tid) -> Tier:
    key = tid if isinstance(tid, str) else f"S{int(tid)}"
    if key not in BY_ID:
        raise KeyError(f"unknown tier {tid!r}; ladder is S1..S10")
    return BY_ID[key]

def access(tid, region: str = "US", special_agreement: bool = False, s4_free_abroad: bool = False) -> Access:
    """Default rules of brief 6C. region: 'US' or anything else (outside the US).

    special_agreement: S7 (and maybe S8) for allies/others needs special NDAs and contracts AND US government OK AND lawyer OK AND outside unknowns allow.
    s4_free_abroad: the per-product, per-country judgment for the free first middle tier abroad; default False (then S4 is the first paid tier abroad).
    Every non-US route also needs counsel's export classification first (brief section 9) - not checked here.
    """
    t = tier(tid)
    us = region.upper in ("US", "USA", "UNITED STATES")
    unlock = t.n >= 4                        # only S4 and above need an unlock (brief 8H)
    if t.n <= 3:
        return Access(True, "free", "S1-S3 are free worldwide", False)
    if t.n == 4:
        if us:
            return Access(True, "free", "S4 is free in the US ('to help the jump')", unlock)
        if s4_free_abroad:
            return Access(True, "free", "S4 free abroad: judged safe for this product and country", unlock)
        return Access(True, "paid", "S4 abroad is the first paid tier unless judged safe per product and country", unlock)
    if t.n in (5, 6):
        return Access(True, "paid", "S5/S6 are paid and available outside the US", unlock)
    if us:
        return Access(True, "paid" if t.n >= 5 else "free", f"{t.id} is US only by default and paid", unlock)
    if t.n == 7 or t.n == 8:
        if special_agreement:
            return Access(True, "paid", f"{t.id} abroad only under special NDAs/contracts with government, lawyer and unknowns cleared", unlock)
        return Access(False, "paid", f"{t.id} is US only by default", unlock)
    return Access(False, "paid", f"{t.id} stays US only (Military generic / Private)", unlock)

# ---- unlock mechanism (OS-D, CLOSED  from the words) and prices (still the: market based) ----
#  (12:06 PM): ". ... ?"  Also t176x "Never cheat steal or lie" is a rule on us, not a lock.
# Reading (flagged): every unlock is granted and checked by the main servers; a credential is a keyed, signed token for one user and one tier (it enables that tier and the ones below it); it expires and can be revoked;
# a cheater's forged, edited, expired, revoked or someone-else's token is refused; when the servers cannot be reached the unlock is REFUSED (fail closed), S1-S3 need no unlock. Stand-in crypto (keyed hash), not for real use.
import hashlib, hmac, time as _time

class UnlockServer:
    """The main-server stand-in. issue grants; check is the only place a token is honored."""
    def __init__(self, secret: bytes | str, up: bool = True):
        if isinstance(secret, str): secret = secret.encode
        if not secret:
            raise ValueError("the main servers need a non-empty secret")
        self._secret = hashlib.blake2b(bytes(secret), digest_size=32).digest; self.up = up; self._revoked: set = set; self._serial = 0
    def _mac(self, body: str) -> str:
        return hmac.new(self._secret, body.encode, hashlib.sha256).hexdigest[:32]
    def issue(self, user: str, tid, expires: float) -> str:
        n = tier(tid).n
        if "|" in str(user) or not str(user):
            raise ValueError("user must be non-empty and contain no '|'")
        self._serial += 1
        body = f"{user}|{n}|{float(expires)!r}|{self._serial}"
        return body + "|" + self._mac(body)
    def revoke(self, token: str):
        self._revoked.add(token)
    def check(self, token, tid, user=None, now=None) -> tuple[bool, str]:
        if not self.up:
            return False, "main servers cannot be reached: no unlock (fails closed)"
        try:
            u, n, exp, serial, mac = str(token).split("|")
            n = int(n); exp = float(exp)
        except (ValueError, AttributeError):
            return False, "not a valid token"
        if not hmac.compare_digest(mac, self._mac(f"{u}|{n}|{exp!r}|{serial}")):
            return False, "token was forged or edited"
        if token in self._revoked:
            return False, "token revoked"
        if (_time.time if now is None else now) >= exp:
            return False, "token expired"
        if user is not None and user != u:
            return False, "token belongs to another user"
        if n < tier(tid).n:
            return False, f"token enables up to S{n}, not {tier(tid).id}"
        return True, "unlocked"

def verify_unlock(tid, credential=None, server: "UnlockServer | None" = None, user=None, now=None) -> bool:
    """True when the tier is open to this credential. S1-S3 need none. S4 and above need a token the main servers accept; no server given or reachable = refused."""
    if not tier(tid).n >= 4:
        return True
    if credential is None or server is None:
        return False
    return server.check(credential, tid, user, now)[0]

def price_for(tid, region: str = "US"):
    raise todo("prices are 'based on markets' and the to set; no price table is invented here")

def pieces_up_to(tid) -> tuple:
    """Pieces available at a tier, cumulative along the ladder, in the piece order."""
    t = tier(tid)
    seen = []
    for s in LADDER[: t.n]:
        for p in s.pieces:
            if p not in seen:
                seen.append(p)
    return tuple(p for p in PIECE_ORDER if p in seen)
