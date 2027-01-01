#!/usr/bin/env python3
""": random number generators across the security system. SecureRng uses os.urandom / secrets (unpredictable); SeededRng (random.Random) is for reproducible tests ONLY.
Layout makers (all take an rng): entry-point mark patterns, maze, mirror-house, parallel-world layout (which world is real), dimension / black-hole routing, phantom-filter and counter-attack choice, shadow-command timeout jitter, decoys.
Self-tests: simple statistical checks (monobit, runs, byte chi-square, serial correlation, duplicate tokens, entropy), a fault-injection check (a stuck-bit / low-entropy / biased RNG must be caught), and a real Mersenne Twister state-recovery attack (legal, local) that predicts a seeded layout."""
import os, sys, math, random, secrets, time, json, collections, statistics as st
W0 = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, W0)
class SecureRng:
    """CSPRNG-backed: secrets.randbelow / SystemRandom / os.urandom; fail closed when self-test fails"""
    secure = True
    def __init__(self): self._r = random.SystemRandom()
    def randbelow(self, n): return secrets.randbelow(n)
    def random(self): return self._r.random()
    def bytes(self, n): return os.urandom(n)
    def choice(self, seq): return seq[secrets.randbelow(len(seq))]
    def shuffle(self, lst):
        for i in range(len(lst) - 1, 0, -1): j = secrets.randbelow(i + 1); lst[i], lst[j] = lst[j], lst[i]
        return lst
    def getrandbits(self, k): return secrets.randbits(k)
class SeededRng:
    secure = False
    def __init__(self, seed): self._r = random.Random(seed)
    def randbelow(self, n): return self._r.randrange(n)
    def random(self): return self._r.random()
    def bytes(self, n): return self._r.randbytes(n)
    def choice(self, seq): return self._r.choice(seq)
    def shuffle(self, lst): self._r.shuffle(lst); return lst
    def getrandbits(self, k): return self._r.getrandbits(k)
class FixedRng:
    """no randomness: always the same layout (the 'fixed layout' baseline)"""
    secure = False
    def __init__(self): self.i = 0
    def randbelow(self, n): return 0
    def random(self): return 0.5
    def bytes(self, n): return bytes(range(n % 256)) * (n // 256 + 1)
    def choice(self, seq): return seq[0]
    def shuffle(self, lst): return lst
    def getrandbits(self, k): return 0
# ---------------------------------------------------------------- layouts
KINDS = ["tag", "hash", "canary", "watermark", "honeyfield", "provenance", "timenonce", "shadow"]
def mark_layout(rng, item_len=4096):
    """where each mark's carrier sits in the item and which decoy marks are added (a mark an attacker cannot locate is a mark it cannot strip cleanly)"""
    order = rng.shuffle(list(KINDS)); return dict(order=order, offsets={k: rng.randbelow(item_len) for k in KINDS}, decoys=[rng.bytes(4).hex() for _ in range(rng.randbelow(5) + 3)])
def maze(rng, n=15):
    """perfect maze by randomised DFS on an n x n grid; returns the set of open walls and the path length from start to exit"""
    seen = {(0, 0)}; stack = [(0, 0)]; edges = set()
    while stack:
        x, y = stack[-1]; nb = [(x + dx, y + dy) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)) if 0 <= x + dx < n and 0 <= y + dy < n and (x + dx, y + dy) not in seen]
        if not nb: stack.pop(); continue
        c = rng.choice(nb); seen.add(c); edges.add(frozenset(((x, y), c))); stack.append(c)
    return edges
def mirror_house(rng, rooms=12): return rng.shuffle(list(range(rooms)))            # which mirror leads where
def world_layout(rng, W): return dict(real=rng.randbelow(W), order=rng.shuffle(list(range(W))))
def dimension_route(rng, steps=12, dims=7): return [rng.randbelow(dims) for _ in range(steps)]
def phantom_choice(rng, dims=7, strengths=4): return rng.randbelow(dims), rng.randbelow(strengths)
def shadow_timeout(rng, base=0.01): return base * (0.5 + rng.random())             # jitter so a time bomb cannot sit just outside the timeout
def decoys(rng, n=6): return [rng.bytes(6).hex() for _ in range(n)]
# ---------------------------------------------------------------- quality self-tests (simple statistics; bits from a callable returning bytes)
def monobit(b):
    n = len(b) * 8; ones = sum(bin(x).count("1") for x in b); z = abs(ones - n / 2) / math.sqrt(n / 4); return z < 3.5, round(z, 2)
def runs(b):
    bits = "".join(f"{x:08b}" for x in b); n = len(bits); pi = bits.count("1") / n
    if abs(pi - .5) > 2 / math.sqrt(n): return False, 99
    r = 1 + sum(bits[i] != bits[i + 1] for i in range(n - 1)); z = abs(r - 2 * n * pi * (1 - pi)) / (2 * math.sqrt(2 * n) * pi * (1 - pi)); return z < 3.5, round(z, 2)
def byte_chi2(b):
    c = collections.Counter(b); e = len(b) / 256; x = sum((c.get(i, 0) - e) ** 2 / e for i in range(256)); z = (x - 255) / math.sqrt(510); return abs(z) < 4.0, round(z, 2)
def serial_corr(b):
    xs = list(b); m = st.mean(xs); num = sum((xs[i] - m) * (xs[i + 1] - m) for i in range(len(xs) - 1)); den = sum((x - m) ** 2 for x in xs) or 1; r = num / den; return abs(r) < 4 / math.sqrt(len(xs)), round(r, 4)
def dup_tokens(gen, n=20000, bytes_=8):
    t = [gen(bytes_) for _ in range(n)]; return len(set(t)) == n, n - len(set(t))
def entropy_bits_per_byte(b):
    c = collections.Counter(b); n = len(b); return -sum(v / n * math.log2(v / n) for v in c.values())
def quality(gen, nbytes=100_000):
    b = gen(nbytes); res = dict(monobit=monobit(b), runs=runs(b), chi2=byte_chi2(b), serial=serial_corr(b), dup=dup_tokens(gen), entropy=(entropy_bits_per_byte(b) > 7.95, round(entropy_bits_per_byte(b), 4)))
    res["pass"] = all(v[0] for v in res.values()); return res
def gate(gen):
    """fail-closed use: refuse to use an RNG whose self-test fails"""
    q = quality(gen, 50_000)
    if not q["pass"]: raise RuntimeError("RNG self-test failed: " + ",".join(k for k, v in q.items() if k != "pass" and not v[0]))
    return True
# fault-injection: broken generators the self-test must catch
def bad_stuck(n): return bytes(((x | 0x80) for x in os.urandom(n)))                 # top bit stuck at 1
def bad_lowent(n): return bytes(x % 16 for x in os.urandom(n))                      # only 16 values
def bad_biased(n): return bytes(1 if secrets.randbelow(100) < 60 else x for x in os.urandom(n))   # 60% repeats of 1
def bad_counter(n): return bytes(i % 256 for i in range(n))
def bad_repeat(n): return (os.urandom(32) * (n // 32 + 1))[:n]                       # a short repeating block
def bad_const(n): return b"\x00" * n
def bad_mild(n): return bytes(x if secrets.randbelow(100) > 3 else 0 for x in os.urandom(n))   # 3% zeros (mild fault)
# ---------------------------------------------------------------- real Mersenne Twister state recovery (local, legal): why seeded RNGs are for tests only
def _untemper(y):
    y ^= y >> 18; y ^= (y << 15) & 0xEFC60000
    t = y
    for _ in range(4): t = y ^ ((t << 7) & 0x9D2C5680)
    y = t; t = y
    for _ in range(3): t = y ^ (t >> 11)
    return t & 0xffffffff
def mt_clone(outputs32):
    r = random.Random(0); state = [_untemper(o) for o in outputs32[:624]]; r.setstate((3, tuple(state + [624]), None)); return r
def attacker_predicts(rng_factory, observe=700, predict=2000):
    """attacker sees `observe` raw 32-bit outputs of the layout generator (e.g. via timeouts / mark values) and predicts the next `predict` layout choices (randbelow(7) style); returns the hit rate"""
    g = rng_factory()
    try: outs = [g.getrandbits(32) for _ in range(observe)]
    except Exception: return None
    try: clone = mt_clone(outs[:624])
    except Exception: return 0.0
    for o in outs[624:]: clone.getrandbits(32)
    hits = 0
    for _ in range(predict):
        a = g.getrandbits(3) % 7; b = clone.getrandbits(3) % 7; hits += a == b
    return hits / predict
def layout_guess_rate(make, rng_factory, trials=300, **kw):
    """an attacker who has seen the layout from earlier rounds guesses it again: probability the same layout comes back (fixed = 1, secure = tiny)"""
    first = repr(make(rng_factory(), **kw)); same = 0
    g = rng_factory()
    for _ in range(trials): same += repr(make(g, **kw)) == first
    return same / trials
def uniformity(make_choice, n, trials=20000):
    c = collections.Counter(make_choice() for _ in range(trials)); e = trials / n; x = sum((c.get(i, 0) - e) ** 2 / e for i in range(n)); z = (x - (n - 1)) / math.sqrt(2 * (n - 1)); return abs(z) < 4.0, round(z, 2)
def overhead(n=200000):
    out = {}
    s = SecureRng(); d = SeededRng(1)
    for nm, g in (("secrets.randbelow(7)", lambda: s.randbelow(7)), ("SecureRng.random()", s.random), ("random.Random.randrange(7)", lambda: d.randbelow(7)), ("os.urandom(16)", lambda: os.urandom(16)), ("SecureRng.shuffle(12)", lambda: s.shuffle(list(range(12))))):
        t = time.perf_counter(); [g() for _ in range(n // 10 if "shuffle" in nm else n)]; out[nm] = (time.perf_counter() - t) / (n // 10 if "shuffle" in nm else n) * 1e6
    t = time.perf_counter(); [maze(SecureRng(), 15) for _ in range(30)]; out["maze 15x15 (secure)"] = (time.perf_counter() - t) / 30 * 1e6
    t = time.perf_counter(); [maze(SeededRng(i), 15) for i in range(30)]; out["maze 15x15 (seeded)"] = (time.perf_counter() - t) / 30 * 1e6
    t = time.perf_counter(); [mark_layout(SecureRng()) for _ in range(300)]; out["mark layout (secure)"] = (time.perf_counter() - t) / 300 * 1e6
    return out        # microseconds
if __name__ == "__main__":
    S = SecureRng(); R = {}
    R["secure_quality"] = quality(S.bytes); R["urandom_quality"] = quality(os.urandom); R["seeded_quality"] = quality(SeededRng(7).bytes)
    R["fault_injection"] = {n: quality(f)["pass"] is False for n, f in (("stuck top bit", bad_stuck), ("low entropy (16 values)", bad_lowent), ("60% biased", bad_biased), ("counter", bad_counter), ("repeating 32-byte block", bad_repeat), ("constant", bad_const), ("mild: 3% zeros", bad_mild))}
    R["gate_refuses_bad"] = []
    for n, f in (("stuck", bad_stuck), ("counter", bad_counter)):
        try: gate(f); R["gate_refuses_bad"].append((n, False))
        except RuntimeError: R["gate_refuses_bad"].append((n, True))
    R["gate_accepts_secure"] = gate(S.bytes)
    R["mt_recovery_seeded"] = attacker_predicts(lambda: random.Random(1234)); R["mt_recovery_secure"] = None
    # secure: attacker simulates the same attack on SystemRandom output: clone from 624 outputs then predict
    sr = random.SystemRandom(); outs = [sr.getrandbits(32) for _ in range(700)]; clone = mt_clone(outs[:624]); [clone.getrandbits(32) for _ in outs[624:]]; hits = sum((sr.getrandbits(3) % 7) == (clone.getrandbits(3) % 7) for _ in range(2000)); R["mt_recovery_secure"] = hits / 2000
    R["layout_repeat_prob"] = {m: {k: layout_guess_rate(mk, fac, **kw) for k, (mk, kw) in dict(maze=(maze, dict(n=8)), mirror=(mirror_house, {}), worlds=(world_layout, dict(W=8)), route=(dimension_route, {}), marks=(mark_layout, {})).items()} for m, fac in (("fixed", FixedRng), ("seeded-same-seed", lambda: SeededRng(5)), ("secure", SecureRng))}
    R["uniformity"] = {"world index (8)": uniformity(lambda: world_layout(S, 8)["real"], 8), "dimension (7)": uniformity(lambda: S.randbelow(7), 7), "phantom strength (4)": uniformity(lambda: phantom_choice(S)[1], 4), "mark offset bucket (16)": uniformity(lambda: mark_layout(S)["offsets"]["hash"] * 16 // 4096, 16, 8000), "mirror first room (12)": uniformity(lambda: mirror_house(S)[0], 12)}
    tmo = [shadow_timeout(S) for _ in range(5000)]; R["shadow_timeout_jitter"] = dict(min=min(tmo), max=max(tmo), cv=st.pstdev(tmo) / st.mean(tmo))
    R["maze_distinct_of_200"] = len({frozenset(maze(S, 6)) for _ in range(200)})
    R["overhead_us"] = overhead()
    json.dump(R, open(W0 + "/ck/rng_results.json", "w"), default=str); os.chmod(W0 + "/ck/rng_results.json", 0o600)
    print(json.dumps({k: R[k] for k in ("fault_injection", "mt_recovery_seeded", "mt_recovery_secure", "layout_repeat_prob", "uniformity", "overhead_us")}, default=str)[:2500]); print("secure pass", R["secure_quality"]["pass"], "seeded pass", R["seeded_quality"]["pass"])
