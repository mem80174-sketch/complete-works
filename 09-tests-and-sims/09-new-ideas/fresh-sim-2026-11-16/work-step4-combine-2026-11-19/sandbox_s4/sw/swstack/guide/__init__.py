"""GUIDE (piece 1; for beginners; free in S1-S3 worldwide). A step-by-step walk-through with small runnable exercises on the CPU stand-in.

Free tiers show their contents to every user, so this guide deliberately holds ONLY generic, public-level material: the ladder, the four pieces, and basic
float32 facts. It says nothing about how the translator works inside. Not for release before filing and counsel.
"""
from __future__ import annotations
import numpy as np
from .. import tiers
from ..backend import CpuStandIn

STEPS = []
def step(title):
    def deco(fn):
        STEPS.append((title, fn))
        return fn
    return deco

@step("Welcome: what this stack is")
def s_welcome(out, run):
    out("This stack lets code written for today's GPU software also reach a new, better pure version, step by step.")
    out("You can work on both the current way and the new way. The new way is meant to feel like an add-on, not a whole new game.")
    out("Everything here runs on a CPU stand-in (numpy). It is not Nvidia hardware and not the final chip.")

@step("The ladder: ten tiers, four pieces")
def s_ladder(out, run):
    out("Tier  Band    Price  Pieces")
    for t in tiers.LADDER:
        out(f"{t.id:<5} {t.band:<7} {t.price:<6} {', '.join(t.pieces)}")
    out("Piece order: " + " -> ".join(tiers.PIECE_ORDER) + "  (guide first, then test kits, then tool, then translator)")
    out("S1-S3 (this guide) are free worldwide. S4 (the first test kit) is free in the US 'to help the jump'.")

@step("Exercise 1: add two lists of numbers")
def s_add(out, run):
    b = CpuStandIn()
    a = np.array([1.5, 2.5, 3.5], np.float32); c = np.array([0.25, 0.25, 0.25], np.float32)
    r = b.add(a, c)
    out(f"{a.tolist()} + {c.tolist()} = {r.tolist()}")
    run["add_ok"] = r.tolist() == [1.75, 2.75, 3.75]

@step("Exercise 2: the order of adding changes the answer (a fact about float32 everywhere)")
def s_order(out, run):
    b = CpuStandIn()
    x = np.array([1e8, 1.0, -1e8, 1.0] * 4, np.float32)
    seq, pair = b.sum_sequential(x), b.sum_pairwise(x)
    out(f"Adding left to right gives {float(seq)}; adding in pairs gives {float(pair)}. The true answer is 8.0.")
    out("Same numbers, same machine, different order, different answer. Remember this when you compare results between two systems.")
    run["order_differs"] = float(seq) != float(pair)

@step("Exercise 3: compare your result against a reference")
def s_compare(out, run):
    b = CpuStandIn()
    rng = np.random.default_rng(7)
    x = rng.uniform(-1, 1, 1000).astype(np.float32)
    ref = float(np.sum(x.astype(np.float64)))
    got = float(b.sum_sequential(x))
    out(f"float32 sum {got:.7f} vs reference {ref:.7f}; difference {abs(got - ref):.2e}")
    out("A tiny difference is normal. Later pieces (test kits) check such things for you in worst, middle and best cases.")
    run["small"] = abs(got - ref) < 1e-3

@step("Where to go next")
def s_next(out, run):
    out("Next piece: the test kits (S4 is free in the US). They check the same ideas in three cases: worst, middle and best.")
    out("Run:  python -m swstack.tool kit --tier S4")

def run_guide(print_fn=print, tier: str = "S1"):
    t = tiers.tier(tier)
    if "guide" not in tiers.pieces_up_to(t.id):
        raise ValueError("the guide belongs to the bottom tiers S1-S3 and is part of every higher tier")
    results = {}
    for i, (title, fn) in enumerate(STEPS, 1):
        print_fn(f"\n== Step {i}: {title} ==")
        fn(print_fn, results)
    return results

if __name__ == "__main__":
    run_guide()
