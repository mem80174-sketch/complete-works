#!/usr/bin/env python3
"""Verbatim-audit ADD (#0810): '' for the lock / key stack (defensive).
Alphabets: lowercase, alnum, printable ASCII, ASCII + common keyboard symbols (currency, card suits, geometric), and the full symbol set of the example. Key lengths 8-64, 1-3 mesh keys (tooth keys add independently).
Measured: guess resistance in bits, brute-force time at attacker guess rates worst/mid/best = 1e12 / 1e9 / 1e6 per second (stand-in), and the usability cost: confusable-symbol share raises benign mis-handshake (typo / lookalike) probability."""
import math, json, os
W = os.path.dirname(os.path.abspath(__file__))
AL = {"lowercase (26)": (26, .02), "alphanumeric (62)": (62, .05), "printable ASCII (94)": (94, .08), "ASCII + keyboard symbols (~190)": (190, .14), "the example set * ) ; spade diamond pound won tilde brace (and all keyboard options, ~400)": (400, .22)}   # (size, confusable share A)
RATE = dict(worst=1e12, mid=1e9, best=1e6); YEAR = 3.15e7
out = {}
for nm, (a, conf) in AL.items:
    for L in (8, 16, 32, 64):
        for mesh in (1, 2, 3):
            bits = mesh * L * math.log2(a); t = {c: 2.0 ** min(bits - math.log2(RATE[c] * YEAR), 1000) for c in RATE}; mis = 1 - (1 - conf * .01) ** (L * mesh)
            out[f"{nm}|{L}|{mesh}"] = dict(bits=bits, years=t, benign_mis_handshake=mis)
tests = [("bits rise with alphabet size", all(out[f"{a}|16|1"]["bits"] < out[f"{b}|16|1"]["bits"] for a, b in zip(list(AL), list(AL)[1:]))), ("bits add across mesh keys", abs(out["printable ASCII (94)|16|3"]["bits"] - 3 * out["printable ASCII (94)|16|1"]["bits"]) < 1e-9),
         ("bigger alphabet costs usability (mis-handshake up)", all(out[f"{a}|16|1"]["benign_mis_handshake"] < out[f"{b}|16|1"]["benign_mis_handshake"] for a, b in zip(list(AL), list(AL)[1:]))), ("8-char lowercase falls in worst case (< 1 s)", out["lowercase (26)|8|1"]["years"]["worst"] * YEAR < 1.0)]
json.dump(dict(out=out, tests=[(a, bool(b)) for a, b in tests]), open(W + "/ck/keyboard_keys.json", "w"), indent=1)
for a, b in tests: print("PASS" if b else "FAIL", a)
print("best alphabet at length 16, 1 key: %.0f bits vs lowercase %.0f bits; the full set wins on bits but loses %.1f points of usability vs ASCII" % (out["the example set * ) ; spade diamond pound won tilde brace (and all keyboard options, ~400)|16|1"]["bits"], out["lowercase (26)|16|1"]["bits"], 100 * (out["the example set * ) ; spade diamond pound won tilde brace (and all keyboard options, ~400)|16|1"]["benign_mis_handshake"] - out["printable ASCII (94)|16|1"]["benign_mis_handshake"])))
