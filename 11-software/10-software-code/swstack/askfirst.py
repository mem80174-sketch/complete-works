"""Ask-first + all-undoable gate for Syldrun. Original code, stdlib only. 100% the project.

The words (verbatim,  Page B / row #302 / HOBSASK1): "Learning security observer brain, in super secure area, to learn and make new and better counters and improvements plus early warning alerts. It always asks before and or makes all undoable in case of issues. Same for all other important or critical areas. If possible, same for CUDA side. All combos. Apply to all."
Standing rule (): ""

Implemented (: picked #17 token + #18 tiers): AskFirstGate — no action is applied without an approval token; every applied change records its previous value and can be undone, in reverse, back to the start state. The same gate covers named critical areas, including a CUDA-side *channel* (logic only). Translator internals stay sealed and are named only (O4).
This is a software stand-in of the gate, not a measured catch rate on real hardware.
"""
from __future__ import annotations
from collections.abc import Hashable
import hashlib, json

_MISSING = object


class NotApproved(Exception):
    """Raised only if a caller tries to force an apply without approval. The gate never applies that change."""


#  (picked #17, the): approval is a one-time token bound to the exact action, minted only by an
# Approver that holds a secret key (the human side). The gate only verifies. A plain True is refused.
#  (picked #18, the): tiers. Critical areas and irreversible actions ALWAYS ask first. Reversible
# actions in non-critical areas may run without asking because they stay undoable. Irreversible actions
# are never put in the undo log as if undoable; they are counted separately (honest: undo cannot restore them).
CRITICAL_AREAS = frozenset({"secure", "critical", "cuda-side"})


class Approver:
    """Human-side approval channel (stand-in). Holds a secret key the gate's callers do not have."""
    def __init__(self, key: bytes | None = None):
        import os
        self._key = key or os.urandom(32)
        self._nonce = 0

    def approve(self, area: str, key: Hashable, new_value, irreversible: bool = False) -> "ApprovalToken":
        import hmac
        self._nonce += 1
        msg = _action_bytes(area, key, new_value, irreversible, self._nonce)
        return ApprovalToken(self._nonce, hmac.new(self._key, msg, hashlib.sha256).hexdigest)

    def _check(self, tok, area, key, new_value, irreversible) -> bool:
        import hmac
        if not isinstance(tok, ApprovalToken):
            return False
        msg = _action_bytes(area, key, new_value, irreversible, tok.nonce)
        return hmac.compare_digest(tok.mac, hmac.new(self._key, msg, hashlib.sha256).hexdigest)


class ApprovalToken:
    __slots__ = ("nonce", "mac")
    def __init__(self, nonce: int, mac: str):
        self.nonce, self.mac = nonce, mac


def _action_bytes(area, key, new_value, irreversible, nonce) -> bytes:
    return json.dumps([str(area), repr(key), repr(new_value), bool(irreversible), int(nonce)]).encode


class AskFirstGate:
    def __init__(self, approver: Approver | None = None):
        self._approver = approver or Approver
        self._used: set[int] = set
        self._state: dict[tuple[str, Hashable], object] = {}
        self._undo: list[tuple[str, Hashable, object]] = []
        self.applied = 0
        self.blocked = 0
        self.auto_undoable = 0          # reversible, non-critical, ran without asking (still undoable)
        self.irreversible_applied = 0   # approved irreversible actions; undo cannot restore these
        self.asks = 0                   # actions that needed a human token
        self.unapproved_applied = 0     # must stay 0

    @property
    def approver(self) -> Approver:
        """Exposed for tests/sims that play the human. Production code must not hand this to callers."""
        return self._approver

    def needs_ask(self, area: str, irreversible: bool = False) -> bool:
        return bool(irreversible) or str(area) in CRITICAL_AREAS

    def apply(self, area: str, key: Hashable, new_value, approved=None, irreversible: bool = False) -> bool:
        """Apply a change. `approved` must be an ApprovalToken from the Approver for this exact action
        when needs_ask(area, irreversible). A bare True/False is not a token and is refused.
        area='cuda-side' is a logic-only channel; it does not open the sealed translator."""
        if self.needs_ask(area, irreversible):
            self.asks += 1
            tok = approved
            ok = (isinstance(tok, ApprovalToken) and tok.nonce not in self._used
                  and self._approver._check(tok, area, key, new_value, irreversible))
            if not ok:
                self.blocked += 1
                return False
            self._used.add(tok.nonce)
        else:
            self.auto_undoable += 1
        slot = (str(area), key)
        if irreversible:
            self.irreversible_applied += 1
            self._state[slot] = new_value   # recorded, NOT undoable
            self.applied += 1
            return True
        prev = self._state[slot] if slot in self._state else _MISSING
        self._undo.append((slot[0], slot[1], prev))
        self._state[slot] = new_value
        self.applied += 1
        return True

    def force_apply(self, area: str, key: Hashable, new_value) -> None:
        """There is no unapproved path. Callers that omit approval are refused."""
        raise NotApproved("ask-first: no unapproved apply ( / #302)")

    def get(self, area: str, key: Hashable, default=None):
        return self._state.get((str(area), key), default)

    def undo_all(self) -> None:
        """Walk the inverse log backwards until the start state of all reversible changes is restored."""
        while self._undo:
            area, key, prev = self._undo.pop
            slot = (area, key)
            if prev is _MISSING:
                self._state.pop(slot, None)
            else:
                self._state[slot] = prev

    def snapshot(self) -> str:
        """Stable hash of current state (JSON, sorted). Used to prove full undo restores the start."""
        items = sorted(((a, repr(k), _jsonable(v)) for (a, k), v in self._state.items), key=lambda x: (x[0], x[1]))
        return hashlib.sha256(json.dumps(items, sort_keys=True, default=str).encode).hexdigest


def _jsonable(v):
    if v is _MISSING:
        return None
    return v


def gate_undo_trial(trials: int = 2000, seed: int = 7, areas=None) -> dict:
    """Random action log, same shape as the  O2+O3 sim. Honest counts only."""
    import random
    rnd = random.Random(seed)
    areas = list(areas or ("secure", "critical", "cuda-side"))
    g = AskFirstGate
    h0 = g.snapshot
    # Weekly pass Nov 29 2026 (core rule "never lie"; honest numbers): count unapproved applies OUTSIDE the
    # gate, from the module's own CRITICAL_AREAS list, so a broken gate cannot report itself clean.
    # Reproduced first: a gate whose needs_ask always said False still printed PASS with 0 unapproved.
    unapproved = with_token = 0
    for _ in range(trials):
        area = rnd.choice(areas)
        key = rnd.choice("ab")
        dv = rnd.randint(-5, 5)
        cur = g.get(area, key, 0)
        tok = g.approver.approve(area, key, cur + dv) if rnd.random < 0.7 else None
        done = g.apply(area, key, cur + dv, approved=tok)
        if done and tok is None and str(area) in CRITICAL_AREAS:
            unapproved += 1
        if done and tok is not None:
            with_token += 1
    applied, blocked = g.applied, g.blocked
    g.undo_all
    h1 = g.snapshot
    unapproved += g.unapproved_applied
    ok = h0 == h1 and unapproved == 0 and applied + blocked == trials
    return {
        "trials": trials,
        "applied_with_approval": with_token,
        "applied_total": applied,
        "blocked_without_approval": blocked,
        "unapproved_applied": unapproved,
        "full_undo_restores_start": h0 == h1,
        "result": "PASS" if ok else "FAIL",
    }
