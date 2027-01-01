"""Self-diagnose and fix: reproduce the fault first, then fix, then re-run a control. Original code, stdlib only. 100% the project.

The words: #1048 "Self diagnostic and fixes"; #1047 "always learn and self improve"; #133 dream-world full replica; #136 dream world inside sealed bubbles.
Apply note S2 ( SYLDRUN-AND-OPTIONAL-APPLY): reproduce first inside the replica, then fix, then re-run — baseline (before), candidate (after), control (normal case).

The real fault library is OPEN (needs_sim). This module is the process harness only. It does not invent a catch rate. Synthetic demo faults in the tests are stand-ins (A), not measured field rates.
A candidate is accepted only if (1) the fault was first reproduced in the replica, (2) the candidate no longer shows that fault, and (3) a normal control case still works.
"""
from __future__ import annotations
from dataclasses import dataclass
from collections.abc import Callable
from typing import Any


class NeedReproduceFirst(Exception):
    """A fix may not be tried until the fault has been reproduced in the replica."""


class ReplicaDenied(Exception):
    """The replica refused a bad or incomplete run."""


@dataclass(frozen=True)
class Baseline:
    reproduced: bool
    input: Any
    output: Any
    expected: Any
    note: str = ""


class SelfDiag:
    """Sealed-replica harness. Work happens on a copy; the caller's live object is not mutated by reproduce."""

    def reproduce(self, fn: Callable, fault_input, expected) -> Baseline:
        """Run fn on a copy of the input (the replica). Record whether the fault appeared (output != expected)."""
        replica_in = _copy(fault_input)
        try:
            output = fn(replica_in)
        except Exception as e:
            output = e
        reproduced = not _same(output, expected)
        return Baseline(reproduced=reproduced, input=_copy(fault_input), output=output, expected=expected,
                        note="fault reproduced in replica" if reproduced else "no fault seen (cannot fix what was not reproduced)")

    def try_fix(self, baseline: Baseline | None, candidate_fn: Callable,
                control_fn: Callable, control_input, control_expected) -> dict:
        """After a reproduced baseline: run the candidate on the same input, and a normal control. Accept only if both pass."""
        if baseline is None:
            raise NeedReproduceFirst("self-diag: reproduce the fault first (#1048 / #133)")
        if not baseline.reproduced:
            return {
                "accepted": False,
                "after_ok": False,
                "control_ok": False,
                "reason": "no reproduced fault; fix not attempted",
                "fault_library": "OPEN",
                "rates": "needs_sim",
            }
        try:
            after = candidate_fn(_copy(baseline.input))
        except Exception as e:
            after = e
        after_ok = _same(after, baseline.expected)
        try:
            control_out = control_fn(_copy(control_input))
        except Exception as e:
            control_out = e
        control_ok = _same(control_out, control_expected)
        accepted = bool(after_ok and control_ok)
        return {
            "accepted": accepted,
            "after_ok": bool(after_ok),
            "control_ok": bool(control_ok),
            "reason": "accepted" if accepted else ("fault remains" if not after_ok else "control broke"),
            "fault_library": "OPEN",
            "rates": "needs_sim",
        }


def _copy(v):
    if isinstance(v, (list, tuple)):
        return type(v)(_copy(x) for x in v)
    if isinstance(v, dict):
        return {k: _copy(x) for k, x in v.items}
    return v


def _same(a, b) -> bool:
    if type(a) is not type(b) and not (isinstance(a, Exception) and isinstance(b, Exception)):
        # allow int/int, and numeric equality for ints
        if isinstance(a, (int, float)) and isinstance(b, (int, float)):
            return a == b
        return False
    if isinstance(a, Exception):
        return type(a) is type(b) and str(a) == str(b)
    return a == b
