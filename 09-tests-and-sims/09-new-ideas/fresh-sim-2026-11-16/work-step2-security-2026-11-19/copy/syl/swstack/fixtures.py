"""TEST FIXTURE ONLY. A small generic list of arithmetic operations so the machinery can be exercised on the CPU stand-in.

This is NOT the per-instruction list and NOT a design of what instructions exist on the chip. Handlers use the numpy float32 vendor-style STAND-IN
and the  totaled-rounding helpers. The real list and handlers: swstack/commands.py (closed ).
"""
from __future__ import annotations
import numpy as np
from .registry import InstructionRegistry
from .translator import rounding as R

def _sum(args):
    return R.sum_totaled(args["x"])
def _add(args):
    return R.add_totaled(args["a"], args["b"])
def _mul(args):
    return R.mul_totaled(args["a"], args["b"])
def _muladd(args):
    return R.muladd_totaled(args["a"], args["b"], args["c"])
def _restamp(args):
    return R.zero_restamp_sum(args["x"], args.get("K", 32))

FIXTURE_OPS = ("fixture.add", "fixture.mul", "fixture.muladd", "fixture.sum", "fixture.sum_restamp")

def fixture_registry(extra_unlisted: int = 0, far_copies: bool = True) -> InstructionRegistry:
    """Fixture ops first (small IDs: TwinPath short path), then `extra_unlisted` placeholder entries with NO handler of their own (the registry gives them their class handler or passes them on as apps)
    to give the tables realistic size, then 'far.' copies of the fixture ops at the very end (large IDs: long path through the veins)."""
    r = InstructionRegistry
    table = (("add", _add), ("mul", _mul), ("muladd", _muladd), ("sum", _sum), ("sum_restamp", _restamp))
    for nm, h in table:
        r.add("fixture." + nm, h)
    for i in range(extra_unlisted):
        r.add(f"unlisted.{i + 1:05d}")
    if far_copies:
        for nm, h in table:
            r.add("far." + nm, h)
    return r
