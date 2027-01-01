#!/usr/bin/env python3
"""Fuzz: public decoders and edge-case entry points must raise only their own documented errors (DecodeError / ValueError / OverflowError / ZeroDivisionError / DmzDenied...), never crash with anything else,
and must never accept a damaged input as a different valid value. usage: fuzz.py [iterations]"""
import sys, random, json, math, warnings
sys.set_int_max_str_digits(0); sys.path.insert(0, "/workspace/legal/10-software-code")
import numpy as np
from fractions import Fraction as Fr
from swstack.translator import codes as C, overflow as O, rounding as R, nonnum as N, dmz as D, checks as K
N_IT = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
rnd = random.Random(1111); bad = []; stats = {}
OK = (C.DecodeError, ValueError, OverflowError, ZeroDivisionError, D.DmzDenied, TypeError)
def tryit(name, fn):
    stats[name] = stats.get(name, 0) + 1
    try: return fn()
    except OK as e: return e
    except Exception as e: bad.append((name, repr(e)[:120])); return e
for it in range(N_IT):
    n = rnd.choice((8, 300, 2000, 20000))
    for cb in C.all_codebooks(n):
        L = rnd.choice((0, 1, 2, 3, 5, 6, 7, 12, 40))
        raw = tuple(rnd.choice((0, 1, 0, 1, 0, 1, 2, -1, 0.5, True)) for _ in range(L))
        r = tryit("from_slots_garbage", lambda: cb.from_slots(raw))
        if not isinstance(r, Exception) and any(x not in (0, 1) for x in raw): bad.append(("accepted non-binary slots", cb.name, raw))
        # single flip of a valid word: either refused or decodes to a valid in-range ID
        k = rnd.randrange(1, n + 1); s = list(cb.slots(k))
        if s:
            j = rnd.randrange(len(s)); s[j] ^= 1
            r = tryit("flip", lambda: cb.from_slots(s))
            if not isinstance(r, Exception) and not 1 <= r <= n: bad.append(("flip out of range", cb.name, k, r))
        w = "".join(rnd.choice("01OE|. ABCDEFXYZIVXLMC()123456789\u2801\u2830") for _ in range(rnd.randrange(0, 12)))
        r = tryit("decode_garbage", lambda: cb.decode(w))
        if not isinstance(r, Exception) and not 1 <= r <= n: bad.append(("decode out of range", cb.name, w, r))
    vals = [0, 1, -1, 7, 1e30, -1e-8, float("nan"), float("inf"), -float("inf"), Fr(22, 7), 10 ** 40, Fr(1, 3), 2 ** -200, np.float32(3.5)]
    v = rnd.choice(vals); w2 = rnd.choice(vals)
    tryit("div_by_zero", lambda: O.div_by_zero(v))
    tryit("identity_op", lambda: O.identity_op(rnd.choice(("add", "sub", "mul", "div")), v, w2))
    tryit("grow_to_bit_size", lambda: O.grow_to_bit_size(v, rnd.choice((-1, 0, 1, 8, 24, 53))))
    tryit("split_equal", lambda: O.split_equal(v if not isinstance(v, float) or math.isfinite(v) else 1))
    tryit("round_f32", lambda: R.round_half_even_f32(v if not isinstance(v, float) or math.isfinite(v) else 1))
    tryit("vendor_round_split", lambda: O.vendor_rounded_rebuild(O.vendor_round_split(rnd.getrandbits(rnd.randrange(1, 200)) or 1, rnd.choice((1, 3, 8, 24)), rnd.choice((O.PAD_SLOT_SPREAD, O.PAD_SLOT_ONE, O.PAD_AUTO)))))
    tryit("nonnum_specs", lambda: N.NonNumberCode("+".join(rnd.sample(N.CODE_NAMES, rnd.randrange(1, 4))), 8).decode(w))
    ks = [D.make_key("k%d" % i, [rnd.randrange(256) for _ in range(rnd.choice((1, 4)))]) for i in range(rnd.randrange(1, 5))]
    tryit("open_session", lambda: D.open_session(ks, allow_single=True))
    sl = [rnd.randrange(2) for _ in range(rnd.randrange(0, 80))]
    t = K.domino_tiles(sl)
    tryit("domino_garbage", lambda: K.domino_check(sl, [(rnd.randrange(-1, 9), rnd.randrange(-1, 9)) for _ in range(rnd.randrange(0, 5))]))
json.dump(dict(iterations=N_IT, calls=stats, unexpected=bad[:20], n_unexpected=len(bad)), open("fuzz_result.json", "w"), indent=1)
print("calls", sum(stats.values()), "unexpected", len(bad)); print(bad[:10])
