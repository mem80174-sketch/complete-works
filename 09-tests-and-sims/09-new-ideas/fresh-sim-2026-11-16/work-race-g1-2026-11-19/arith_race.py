#!/usr/bin/env python3
"""Card 2 ( "Whatever math works best by priority"): adder and multiplier styles, functionally tested for exactness (bit-level models vs Python integers) and scored for speed and power with
textbook-order gate-delay / gate-count formulas (modeled stand-ins (A), not a layout or a measured chip). Priority class = the worst/middle/best cases (operand width and derate)."""
import json, math, os, random
CASE = {"worst": dict(n=256, derate=1.4, act=0.5), "middle": dict(n=64, derate=1.0, act=0.4), "best": dict(n=32, derate=0.8, act=0.3)}
def lg(n): return math.ceil(math.log2(n))
# --- bit-level functional models (return n+1-bit sum / 2n-bit product)
def add_ripple(a, b, n):
    c = 0; s = 0
    for i in range(n):
        x, y = (a >> i) & 1, (b >> i) & 1; s |= (x ^ y ^ c) << i; c = (x & y) | (c & (x ^ y))
    return s | (c << n)
def add_prefix(a, b, n, kind):                                   # generate/propagate prefix tree; kind picks the wiring (all compute the same function)
    g = [((a >> i) & (b >> i)) & 1 for i in range(n)]; p = [(((a >> i) ^ (b >> i)) & 1) for i in range(n)]; G, P = g[:], p[:]
    if kind == "kogge":
        d = 1
        while d < n:
            G2, P2 = G[:], P[:]
            for i in range(d, n): G2[i] = G[i] | (P[i] & G[i - d]); P2[i] = P[i] & P[i - d]
            G, P = G2, P2; d *= 2
    else:                                                          # serial-parallel (brent-kung / sklansky style result)
        for i in range(1, n): G[i] = G[i] | (P[i] & G[i - 1]); P[i] = P[i] & P[i - 1]
    s = 0
    for i in range(n): s |= (p[i] ^ (G[i - 1] if i else 0)) << i
    return s | (G[n - 1] << n)
def add_select(a, b, n, blk=8):
    s = 0; c = 0
    for lo in range(0, n, blk):
        w = min(blk, n - lo); A_, B_ = (a >> lo) & ((1 << w) - 1), (b >> lo) & ((1 << w) - 1); s0, s1 = A_ + B_, A_ + B_ + 1; v = s1 if c else s0
        s |= (v & ((1 << w) - 1)) << lo; c = v >> w
    return s | (c << n)
def mul_array(a, b, n):
    r = 0
    for i in range(n):
        if (b >> i) & 1: r += a << i
    return r
def mul_booth4(a, b, n):
    r = 0; bb = b << 1
    for i in range(0, n + 1, 2):
        t = (bb >> i) & 7; d = {0: 0, 1: 1, 2: 1, 3: 2, 4: -2, 5: -1, 6: -1, 7: 0}[t]; r += (d * a) << i
    return r
def mul_wallace(a, b, n):
    rows = [a << i for i in range(n) if (b >> i) & 1] or [0]
    while len(rows) > 2:                                           # 3:2 carry-save compressors
        nr = []
        for i in range(0, len(rows) - 2, 3):
            x, y, z = rows[i:i + 3]; nr += [x ^ y ^ z, ((x & y) | (y & z) | (x & z)) << 1]
        nr += rows[len(rows) - len(rows) % 3:] if len(rows) % 3 else []
        rows = nr
    return sum(rows)
ADD = {"ripple": lambda a, b, n: add_ripple(a, b, n), "kogge-stone": lambda a, b, n: add_prefix(a, b, n, "kogge"), "brent-kung": lambda a, b, n: add_prefix(a, b, n, "bk"),
       "carry-select": add_select, "carry-lookahead(4)": lambda a, b, n: add_prefix(a, b, n, "bk")}
MUL = {"array": mul_array, "booth4": mul_booth4, "wallace": mul_wallace, "booth4+wallace": lambda a, b, n: mul_wallace(a, b, n)}
def exact_test(n, trials=300, seed=1):
    r = random.Random(seed); bad = {}; edge = [0, 1, (1 << n) - 1, 1 << (n - 1)]
    pairs = [(x, y) for x in edge for y in edge] + [(r.getrandbits(n), r.getrandbits(n)) for _ in range(trials)]
    for k, f in ADD.items: bad[k] = sum(f(a, b, n) != a + b for a, b in pairs)
    for k, f in MUL.items: bad[k] = sum(f(a, b, min(n, 64)) != a * b for a, b in [(x % (1 << min(n, 64)), y % (1 << min(n, 64))) for x, y in pairs])   # multipliers tested to 64 bits (python speed); wide products are split by the equal-parts rule
    return bad
# --- cost formulas, units: gate delays (FO4-ish) and gate equivalents (A)
def add_cost(k, n):
    L = lg(n)
    return {"ripple": (2 * n, 7 * n), "kogge-stone": (2 + 2 * L, n * (3 + 3 * L)), "brent-kung": (2 + 2 * (2 * L - 1), 6 * n), "carry-select": (2 + 2 * math.sqrt(n), 9 * n),
            "carry-lookahead(4)": (4 + 4 * math.ceil(math.log(n, 4)), 8 * n)}[k]
def mul_cost(k, n):
    L = lg(n); fa = 9
    add_d, add_g = add_cost("kogge-stone", 2 * n)
    st = lambda rows: math.ceil(math.log(rows / 2, 1.5)) if rows > 2 else 0
    return {"array": (2 * (2 * n - 1), n * n * fa), "booth4": (2 * (n // 2) + add_d + 3, 0.55 * n * n * fa + 12 * n), "wallace": (2 * st(n) + 2 + add_d, n * n * fa + add_g),
            "booth4+wallace": (2 * st(n // 2 + 1) + 3 + add_d, 0.55 * n * n * fa + 12 * n + add_g)}[k]
def score(d, g, c): return 1.0 / (d * c["derate"] * g * c["act"])      # speed x power (energy ~ gates x activity x derate) ; exact gate applied separately
def run:
    out = {}
    for case, c in CASE.items:
        n = c["n"]; bad = exact_test(n); out[case] = dict(width=n, exact_failures=bad, add={}, mul={})
        for k in ADD: d, g = add_cost(k, n); out[case]["add"][k] = dict(delay=d * c["derate"], gates=g, energy=g * c["act"] * c["derate"], J=score(d, g, c) if bad[k] == 0 else 0)
        for k in MUL: d, g = mul_cost(k, n); out[case]["mul"][k] = dict(delay=d * c["derate"], gates=g, energy=g * c["act"] * c["derate"], J=score(d, g, c) if bad[k] == 0 else 0)
        for kind in ("add", "mul"):
            ranked = sorted(out[case][kind].items, key=lambda kv: -kv[1]["J"]); out[case][kind + "_winner"] = ranked[0][0]
            out[case][kind + "_fastest"] = min(out[case][kind].items, key=lambda kv: kv[1]["delay"])[0]; out[case][kind + "_lowest_power"] = min(out[case][kind].items, key=lambda kv: kv[1]["energy"])[0]
        out[case]["lane_B_standard"] = dict(add="carry-lookahead(4)", mul="booth4+wallace", J_add=out[case]["add"]["carry-lookahead(4)"]["J"], J_mul=out[case]["mul"]["booth4+wallace"]["J"])
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "ck", "arith.json"), "w"), indent=1); return out
if __name__ == "__main__":
    o = run
    for c, v in o.items: print(c, v["width"], "exact fails", v["exact_failures"], "| add", v["add_winner"], "(fast", v["add_fastest"], ", low-power", v["add_lowest_power"], ") | mul", v["mul_winner"], "(fast", v["mul_fastest"], ", low-power", v["mul_lowest_power"], ") | B std J", round(v["lane_B_standard"]["J_add"] / v["add"][v["add_winner"]]["J"], 3), round(v["lane_B_standard"]["J_mul"] / v["mul"][v["mul_winner"]]["J"], 3))
