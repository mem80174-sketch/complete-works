"""Test kits for the middle tiers (S4-S7). Entry kit (S4) is FREE ('to help the jump'); S5-S7 are paid (market-based prices, the to set).

WHICH SUITES SIT IN WHICH MIDDLE KIT: CLOSED  by the delegation, '' (brief 8C) and the t9:40/9:48 AM 'Test kits: match the middle-tier progression, entry free, the rest paid at rising prices': each kit adds the next-deeper suites of the translator (the sorting below), S4 free.
Unlock checking exists (tiers.verify_unlock, closed ); this local build does not enforce payment (prices stay open).
"""
from __future__ import annotations
from ..common import CASES
from .. import tiers
from .suites import SUITES, SuiteResult

KIT_SUITES = {                      # the delegated sorting: one step deeper per middle tier
    "S4": ("codes", "rounding"),
    "S5": ("codes", "rounding", "routing", "checks"),
    "S6": ("codes", "rounding", "routing", "checks", "timing", "dmz"),
    "S7": ("codes", "rounding", "routing", "checks", "timing", "dmz", "relay", "pipeline"),
}

def kit_for(tid: str):
    t = tiers.tier(tid)
    if "test kit" not in t.pieces:
        raise ValueError(f"{t.id} has no test kit (kits are the middle tiers S4-S7)")
    return KIT_SUITES[t.id]

def run_kit(tid: str, seed: int = 1, cases=CASES):
    """Run every suite of the kit in every case. Returns list of SuiteResult."""
    out = []
    for name in kit_for(tid):
        for c in cases:
            out.append(SUITES[name](c, seed))
    return out

def summarize(results):
    return {"suites": len(results), "passed": sum(r.passed for r in results), "failed": [(r.suite, r.case) for r in results if not r.passed]}
