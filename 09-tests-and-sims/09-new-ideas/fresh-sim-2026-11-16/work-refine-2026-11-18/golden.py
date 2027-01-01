#!/usr/bin/env python3
"""Behaviour-preservation check for the refinement pass: hashes of deterministic outputs that must NOT change (the settled design). Run before and after every edit.
usage: golden.py save|check"""
import sys, json, hashlib, random
sys.set_int_max_str_digits(0)
sys.path.insert(0, "/workspace/legal/10-software-code")
import numpy as np
from swstack.kits import run_kit
from swstack.translator import codes as C, checks as K, overflow as O, rounding as R
H = lambda o: hashlib.sha256(json.dumps(o, sort_keys=True, default=str).encode).hexdigest[:16]
def collect:
    g = {}
    for case in ("worst", "middle", "best"):
        g["kit_" + case] = H([r.as_dict for r in run_kit("S7", cases=(case,))])
    for n in (8, 300, 2000, 20000):
        rnd = random.Random(n); ids = sorted({1, 2, n} | {rnd.randrange(1, n + 1) for _ in range(200)})
        out = []
        for cb in C.all_codebooks(n):
            out.append([cb.name] + [(cb.encode(k), cb.slots(k), cb.from_slots(cb.slots(k)), cb.decode(cb.encode(k))) for k in ids])
        g[f"codes_{n}"] = H(out)
    rnd = random.Random(5)
    sl = [tuple(rnd.randrange(2) for _ in range(rnd.randrange(1, 200))) for _ in range(300)]
    g["checks"] = H([(K.domino_tiles(s), K.mahjong_completion(s), K.domino_check(s, K.domino_tiles(s)), K.mahjong_check(s, K.mahjong_completion(s))) for s in sl])
    out = []
    for bits_n in (1, 7, 64, 1000, 20001, 123457):
        v = rnd.getrandbits(bits_n) | 1
        for slot in (24, 53, 64):
            for mode in (O.PAD_SLOT_SPREAD, O.PAD_SLOT_ONE, O.PAD_AUTO):
                vr = O.vendor_round_split(v, slot, mode); out.append((bits_n, slot, mode, vr.vendor_parts if bits_n < 2000 else H(vr.vendor_parts), O.vendor_rounded_rebuild(vr) == v, vr.kept_difference))
        ws, parts, pad = O.split_lcd_bits(v, 24); out.append((bits_n, H(parts), pad, O.rebuild_lcd_bits(ws, parts) == v))
    g["overflow_api"] = H(out)
    return g
if __name__ == "__main__":
    mode = sys.argv[1]; g = collect; f = "golden.json"
    if mode == "save": json.dump(g, open(f, "w"), indent=1); print("saved", g)
    else:
        old = json.load(open(f)); bad = [k for k in g if old.get(k) != g[k]]; print("IDENTICAL" if not bad else f"CHANGED: {bad}")
