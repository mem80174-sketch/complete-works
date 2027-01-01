"""Test-kit suites. Every suite runs the three cases (worst, middle, best) and returns plain dicts. numpy/CPU stand-ins only.
Case meaning is per suite and stated in each docstring. Numbers marked (A) in common.py are stand-ins, not measurements."""
from __future__ import annotations
from dataclasses import dataclass, asdict
from fractions import Fraction
import random
import numpy as np
from ..common import CASES, HOP_FAIL, N_INSTR
from ..translator import codes as C, rounding as R, timing as T
from ..translator.veins import Veins, RandomFaults
from ..translator.routing import Router
from ..translator.checks import CHECKS
from ..translator.dmz import make_key, open_session, Dmz, DmzDenied, PairSumMesh, ComplementMesh
from ..translator.relay import OneWayRelay, RelayOrderError, Phase, residue_found, model as relay_model, direct_pass
from ..translator.pipeline import Translator, TimingChannel, FlipChannel, TranslationFailed
from ..fixtures import fixture_registry

@dataclass
class SuiteResult:
    suite: str
    case: str
    passed: bool
    detail: dict

    def as_dict(self):
        return asdict(self)

_XOR_A5 = bytes(b ^ 0xA5 for b in range(256))

def _data(case, rng, n):
    """worst: heavy-tailed magnitudes (hard for rounding); middle: uniform(-1,1); best: uniform(1,2)."""
    if case == "worst":
        return (rng.normal(0, 1, n) * 10.0 ** rng.integers(-3, 4, n)).astype(np.float32)
    if case == "middle":
        return rng.uniform(-1, 1, n).astype(np.float32)
    return rng.uniform(1, 2, n).astype(np.float32)

# ------------------------------------------------------------------ codes
def suite_codes(case: str, seed: int = 1) -> SuiteResult:
    """Round-trip every code. worst/middle/best = 20,000 / 2,000 / 300 instructions (largest list is hardest)."""
    n = N_INSTR[case]
    rnd = random.Random(seed)
    ids = sorted(set([1, 2, 3, n // 2, n - 1, n] + [rnd.randrange(1, n + 1) for _ in range(300)]))
    ids = [i for i in ids if 1 <= i <= n]
    bad, lens = [], {}
    for cb in C.all_codebooks(n):
        mx = 0
        for k in ids:
            w = cb.encode(k)
            ok = cb.decode(w) == k and cb.from_slots(cb.slots(k)) == k
            if not ok:
                bad.append((cb.name, k))
            mx = max(mx, len(cb.slots(k)))
        lens[cb.name] = mx
    return SuiteResult("codes", case, not bad, dict(n=n, ids_tested=len(ids), codes=len(lens), max_slots=lens, failures=bad[:5]))

# ------------------------------------------------------------------ rounding
def suite_rounding(case: str, seed: int = 1) -> SuiteResult:
    """: vendor gets the rounded total (bit-identical to the vendor-style sequential float32 chain, ties to even); the side's exact = vendor + whole difference.
    Data: heavy-tailed / uniform(-1,1) / uniform(1,2). Also unfused multiply-add and zero-and-restamp."""
    rng = np.random.default_rng(seed)
    M, N = 60, 256
    bad_vendor = bad_exact = 0
    maxbits = 0
    for _ in range(M):
        x = _data(case, rng, N)
        t = R.sum_totaled(x)
        ref = np.float32(0)
        for v in x:
            ref = np.float32(ref + v)
        bad_vendor += int(t.vendor != ref)
        exact = sum(Fraction(float(v)) for v in x)
        bad_exact += int(t.exact != exact)
        maxbits = max(maxbits, t.diff_bits)
    bad_ma = 0
    for _ in range(300):
        a, b, c = (_data(case, rng, 1)[0] for _ in range(3))
        m = R.muladd_totaled(a, b, c)
        ref = np.float32(np.float32(a * b) + c)
        ex = Fraction(float(a)) * Fraction(float(b)) + Fraction(float(c))
        bad_ma += int(m.vendor != ref or m.exact != ex)
    # round-half-even on ties (same rule as the vendor chain)
    ties = [Fraction(2 ** 24 + 1), Fraction(2 ** 24 + 3), Fraction(2 ** 25 + 2)]
    bad_rhe = sum(int(R.round_half_even_f32(t) != np.float32(float(t))) for t in ties)
    # zero-and-restamp: rounded once at the end, equals RHE of the wide total
    x = _data(case, rng, 512)
    rs = R.zero_restamp_sum(x, 32)
    bad_rs = int(rs.rounded != R.round_half_even_f32(rs.wide_exact) or rs.blocks != 16)
    ex = sum(Fraction(float(v)) for v in x)
    err_restamp = float(abs(rs.wide_exact - ex))
    seq = R.sum_totaled(x)
    err_seq_vendor = float(abs(Fraction(float(seq.vendor)) - ex))
    ok = bad_vendor == 0 and bad_exact == 0 and bad_ma == 0 and bad_rhe == 0 and bad_rs == 0
    return SuiteResult("rounding", case, ok, dict(vectors=M, length=N, vendor_mismatch=bad_vendor, exact_mismatch=bad_exact, muladd_mismatch=bad_ma,
                                                   rhe_mismatch=bad_rhe, restamp_mismatch=bad_rs, max_diff_bits=maxbits,
                                                   abs_err_vendor_chain=err_seq_vendor, abs_err_restamp_wide=err_restamp))

# ------------------------------------------------------------------ routing
def suite_routing(case: str, seed: int = 1) -> SuiteResult:
    """Veins with 8 branches: every healthy route lands on its own slot; under link-failure rate f (0.04 / 0.01 / 0.001 stand-ins) the observed success
    matches (1-f^2)^depth within 4 sigma. HoldGate skips repeats; TwinPath short path is one hop."""
    n = N_INSTR[case]
    f = HOP_FAIL[case]
    # healthy
    v0 = Veins(n)
    rnd = random.Random(seed)
    leaves = [rnd.randrange(n) for _ in range(2000)] + [0, n - 1]
    wrong = sum(int(v0.route(L).leaf != L) for L in leaves)
    # faulty
    v = Veins(n, RandomFaults(f, random.Random(seed + 1)))
    trials = 20000
    ok = sum(int(v.route(rnd.randrange(n)).ok) for _ in range(trials))
    p = v.analytic_success(f)
    sigma = (p * (1 - p) / trials) ** 0.5
    z = abs(ok / trials - p) / sigma if sigma > 0 else 0.0
    # misrouted among successes is impossible by construction; HoldGate/TwinPath behaviour
    r = Router(n, short_n=16)
    r.lookup(3); r.lookup(3); r.lookup(3); r.lookup(n); r.lookup(n)
    s = r.stats
    gate_ok = (s.lookups == 5 and s.held == 3 and s.short == 1 and s.long == 1)
    r2 = Router(n, short_n=16, holdgate=False)
    r2.lookup(3); r2.lookup(3)
    no_gate_ok = r2.stats.held == 0 and r2.stats.short == 2
    passed = wrong == 0 and z < 4 and gate_ok and no_gate_ok
    return SuiteResult("routing", case, passed, dict(n=n, depth=v.depth, f=f, observed=ok / trials, analytic=p, z=round(z, 2), wrong_slots=wrong,
                                                      holdgate_ok=gate_ok, nogate_ok=no_gate_ok))

# ------------------------------------------------------------------ checks
def suite_checks(case: str, seed: int = 1) -> SuiteResult:
    """Domino and mahjong checks catch every single damaged slot in the word or the check. Word length 8 / 40 / 200 slots for best / middle / worst."""
    L = {"best": 8, "middle": 40, "worst": 200}[case]
    rnd = random.Random(seed)
    tot = missed = 0
    for kind in ("domino", "mahjong"):
        enc, ver = CHECKS[kind]
        for _ in range(150):
            s = [rnd.randrange(2) for _ in range(L)]
            chk = enc(s)
            if not ver(s, chk):
                missed += 1
            tot += 1
            for j in range(L):
                s2 = list(s)
                s2[j] ^= 1
                tot += 1
                if ver(s2, chk):
                    missed += 1
    return SuiteResult("checks", case, missed == 0, dict(word_slots=L, trials=tot, missed=missed))

# ------------------------------------------------------------------ timing
def suite_timing(case: str, seed: int = 1) -> SuiteResult:
    """Latch deskew with long/short paths: with assigned delays and the latch, 32-bit words arrive intact. Controls: no latch (only the 0.349 UI budget) and no assigned delays."""
    rnd = random.Random(seed)
    N = 3000
    res = {}
    for name, fn, latch in (("latch+assigned", T.transmit_word, True), ("no_latch+assigned", T.transmit_word, False), ("latch_no_assigned", T.without_assigned_delays, True)):
        ok = 0
        for _ in range(N):
            bits = [rnd.randrange(2) for _ in range(32)]
            out = fn(bits, case, rnd, latch=latch)
            ok += int(out == bits)
        res[name] = ok / N
    passed = res["latch+assigned"] >= 0.999 and res["latch+assigned"] >= res["no_latch+assigned"]
    return SuiteResult("timing", case, passed, dict(words=N, word_exact=res, sigma_ps=round(T.sigma_total_ps(case), 2)))

# ------------------------------------------------------------------ dmz
def suite_dmz(case: str, seed: int = 1) -> SuiteResult:
    """2- and 3-key mesh. Teeth per key 4 / 16 / 64 for best / middle / worst. Rejects: wrong code, non-meshing key, one-key sessions, replayed codes from another key."""
    teeth = {"best": 4, "middle": 16, "worst": 64}[case]
    rnd = random.Random(seed)
    tv = [rnd.randrange(256) for _ in range(teeth)]
    A = make_key("the", tv)
    B = make_key("vendor", [255 - t for t in tv])
    C3 = make_key("check", [rnd.randrange(256) for _ in range(teeth)])
    checks = {}
    open_session([A, B]); checks["2 keys mesh"] = True
    open_session([A, B, C3]); checks["3 keys, any 2 mesh"] = True
    def denied(fn):
        try:
            fn
        except DmzDenied:
            return True
        return False
    checks["non-meshing pair denied"] = denied(lambda: open_session([A, C3]))
    bad_codes = list(A.codes)
    bad_codes[rnd.randrange(teeth)] = b"\x00" * 8
    checks["wrong tooth code denied"] = denied(lambda: open_session([A, B], presented={"the": bad_codes}))
    other = make_key("the", tv)                               # same teeth, different lock secret
    checks["replayed codes of another key denied"] = denied(lambda: open_session([A, B], presented={"the": other.codes}))
    rule = PairSumMesh(centre=255)
    open_session([A, B], rule=rule); checks["pair-sum rule meshes complement teeth"] = True
    checks["pair-sum rule rejects a wrong centre"] = denied(lambda: open_session([A, B], rule=PairSumMesh(centre=254)))
    forged = 0
    for _ in range(300):
        F = make_key("vendor", [rnd.randrange(256) for _ in range(teeth)])
        try:
            open_session([A, F]); forged += 1
        except DmzDenied:
            pass
    checks["random forged keys all denied"] = forged == 0 or teeth < 3
    try:
        open_session([A]); checks["one key refused"] = False
    except ValueError:
        checks["one key refused"] = True
    return SuiteResult("dmz", case, all(checks.values), dict(teeth=teeth, checks=checks))

# ------------------------------------------------------------------ relay
def suite_relay(case: str, seed: int = 1) -> SuiteResult:
    """One-way relay: takeover only after the wipe completes; the previous CUDA copy is erased; DMZ left empty. Payload 1 byte / 4 KiB / 1 MiB for best / middle / worst
    (odd sizes included). Also the model order: the order beats direct-without-erase on residue."""
    size = {"best": 1, "middle": 4096, "worst": 1_048_576 + 3}[case]
    rnd = random.Random(seed)
    data = bytes(rnd.randrange(1, 256) for _ in range(min(size, 4096))) * (size // min(size, 4096) + 1)
    data = data[:size]
    checks = {}
    src = bytearray(data)
    r = OneWayRelay
    the = data.translate(_XOR_A5)
    out = r.handoff(src, the)
    checks["the payload delivered"] = out == the
    checks["previous CUDA erased"] = not residue_found(data, src, r.dmz) and not any(src)
    checks["DMZ empty after forward"] = not any(r.dmz)
    checks["log order enter,wipe,takeover,forward"] = r.log == ["enter", "wipe-complete", "takeover-complete", "forward"]
    def raises(fn):
        try:
            fn
        except RelayOrderError:
            return True
        return False
    r2 = OneWayRelay; r2.enter(bytearray(data[:8] or b"x"))
    checks["takeover before wipe refused"] = raises(lambda: r2.takeover(b"\x00" * len(r2.dmz)))
    checks["forward before takeover refused"] = raises(lambda: r2.forward)
    r3 = OneWayRelay
    checks["wipe before enter refused"] = raises(lambda: r3.wipe)
    r4 = OneWayRelay; s4 = bytearray(b"secret-cuda-bytes"); r4.enter(s4); r4.wipe
    checks["DMZ holds only placeholder after wipe"] = set(r4.dmz) == {r4.placeholder} and len(r4.dmz) == len(s4)
    d = direct_pass(bytearray(data[:16] or b"x"))
    checks["direct mode passes data unerased (control)"] = d == (data[:16] or b"x")
    m1, m2 = relay_model(case), relay_model(case, "direct-no-erase")
    checks["model: two erase events beat none"] = m1.p_bit_residue < m2.p_bit_residue
    return SuiteResult("relay", case, all(checks.values), dict(bytes=size, checks=checks, model_latency_ns=m1.latency_ns, model_residue=m1.p_bit_residue))

# ------------------------------------------------------------------ pipeline
def suite_pipeline(case: str, seed: int = 1) -> SuiteResult:
    """End to end on the CPU stand-in. Channel: worst = silent bit flips p=0.003/slot on top of the timing model at 3x sigma, middle = timing model at 1x,
    best = ideal. Passes when no instruction is ever mis-matched, every completed sum is vendor-bit-identical with the exact difference, and >= 99.5% of
    instructions get through within 2 retries (>= 99% in the worst stress case: its expected give-up rate is about 0.3% = per-try failure ~14% cubed)."""
    rnd = random.Random(seed)
    rng = np.random.default_rng(seed)
    n_extra = {"best": 250, "middle": 1990, "worst": 19990}[case]
    reg = fixture_registry(n_extra)
    keys = [make_key("the", [rnd.randrange(256) for _ in range(8)])]
    keys.append(make_key("vendor", [255 - t for t in keys[0].teeth]))
    if case == "worst":
        class Both:
            def __init__(s):
                s.a = TimingChannel("worst", rnd, sigma_scale=3.0); s.b = FlipChannel(0.003, rnd)
            def send(s, slots):
                got = s.a.send(slots)
                return tuple(None if g is None else g for g in s.b.send([0 if g is None else g for g in got]))
        ch = Both
    elif case == "middle":
        ch = TimingChannel("middle", rnd)
    else:
        ch = None
    code = "binary"
    T_ = Translator(reg, code=code, keys=keys, channel=ch, retries=2, check="domino", faults=None)
    ok = fail = bad = 0
    ops = ["fixture.sum", "far.sum", "fixture.add", "far.muladd", "far.sum_restamp"]
    N = 1000
    for i in range(N):
        op = ops[i % len(ops)] if rnd.random > 0.3 else ops[0]          # repeats exercise HoldGate
        x = _data(case, rng, 64)
        try:
            if op.endswith("add") and not op.endswith("muladd"):
                a, b = x[0], x[1]
                o = T_.run(op, a=a, b=b)
                good = o.value.exact == Fraction(float(a)) + Fraction(float(b))
            elif op.endswith("muladd"):
                a, b, c = x[0], x[1], x[2]
                o = T_.run(op, a=a, b=b, c=c)
                good = o.value.exact == Fraction(float(a)) * Fraction(float(b)) + Fraction(float(c))
            elif op.endswith("restamp"):
                o = T_.run(op, x=x, K=16)
                good = o.value.rounded == R.round_half_even_f32(o.value.wide_exact)
            else:
                o = T_.run(op, x=x)
                ref = np.float32(0)
                for v in x:
                    ref = np.float32(ref + v)
                good = o.value.vendor == ref and o.value.exact == sum(Fraction(float(v)) for v in x)
            ok += 1
            bad += int(not good)
        except TranslationFailed:
            fail += 1
    st = T_.router.stats
    rate = ok / N
    bar = 0.99 if case == "worst" else 0.995
    return SuiteResult("pipeline", case, bad == 0 and rate >= bar, dict(n_list=len(reg), instructions=N, completed=ok, gave_up=fail, wrong_results=bad,
                                                                         completion_rate=rate, bar=bar, holdgate_held=st.held, short=st.short, long=st.long))

SUITES = {"codes": suite_codes, "rounding": suite_rounding, "routing": suite_routing, "checks": suite_checks,
          "timing": suite_timing, "dmz": suite_dmz, "relay": suite_relay, "pipeline": suite_pipeline}
