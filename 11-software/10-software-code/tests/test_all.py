"""Tests (stdlib unittest, no installs). Every area runs worst, middle and best. Run:  python3 -m unittest discover -s tests -t . -v"""
import io, os, random, re, sys, unittest, contextlib, json
from fractions import Fraction
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from swstack.common import CASES, TodoDesign
from swstack import tiers, kits, backend, registry
from swstack.kits.suites import SUITES
from swstack.fixtures import fixture_registry
from swstack.translator import codes as C, rounding as R, veins as V, routing as RT, timing as T, dmz as D, relay as RL, checks as CK, pipeline as P

class Cases(unittest.TestCase):
    """Run one kit suite in every case."""
    def _suite(self, name):
        for case in CASES:
            with self.subTest(case=case):
                r = SUITES[name](case, 11)
                self.assertTrue(r.passed, r.detail)

class TestSuitesAllCases(Cases):
    def test_codes(self): self._suite("codes")
    def test_rounding(self): self._suite("rounding")
    def test_routing(self): self._suite("routing")
    def test_checks(self): self._suite("checks")
    def test_timing(self): self._suite("timing")
    def test_dmz(self): self._suite("dmz")
    def test_relay(self): self._suite("relay")
    def test_pipeline(self): self._suite("pipeline")

class TestTiers(unittest.TestCase):
    def test_ladder_shape(self):
        self.assertEqual(len(tiers.LADDER), 10)
        self.assertEqual([t.band for t in tiers.LADDER], ["bottom"] * 3 + ["middle"] * 4 + ["top"] * 3)
    def test_free_rules(self):
        for t in ("S1", "S2", "S3"):
            for region in ("US", "DE"):
                a = tiers.access(t, region); self.assertTrue(a.allowed and a.price == "free")
        self.assertEqual(tiers.access("S4", "US").price, "free")
        self.assertEqual(tiers.access("S4", "DE").price, "paid")
        self.assertEqual(tiers.access("S4", "DE", s4_free_abroad=True).price, "free")
    def test_us_only_rules(self):
        self.assertTrue(tiers.access("S5", "DE").allowed and tiers.access("S6", "DE").allowed)
        for t in ("S7", "S8"):
            self.assertFalse(tiers.access(t, "DE").allowed)
            self.assertTrue(tiers.access(t, "DE", special_agreement=True).allowed)
        for t in ("S9", "S10"):
            self.assertFalse(tiers.access(t, "DE", special_agreement=True).allowed)
            self.assertTrue(tiers.access(t, "US").allowed)
    def test_piece_order(self):
        self.assertEqual(tiers.pieces_up_to("S1"), ("guide",))
        self.assertEqual(tiers.pieces_up_to("S4"), ("guide", "test kit"))
        self.assertEqual(tiers.pieces_up_to("S7"), ("guide", "test kit", "tool"))
        self.assertEqual(tiers.pieces_up_to("S8"), ("guide", "test kit", "tool", "translator"))
    def test_stubs_raise(self):
        self.assertFalse(tiers.verify_unlock("S5"))                     # closed : no credential, no unlock
        with self.assertRaises(TodoDesign): tiers.price_for("S5")       # prices stay open (market based, the to set)

class TestCodes(unittest.TestCase):
    def test_every_id_small_lists(self):
        for n in (300,):
            for cb in C.all_codebooks(n):
                for k in range(1, n + 1):
                    self.assertEqual(cb.decode(cb.encode(k)), k, (cb.name, k))
                    self.assertEqual(cb.from_slots(cb.slots(k)), k, (cb.name, k))
    def test_known_words(self):
        self.assertEqual(C.CodeBook("roman", 100).encode(14), "XIV")
        self.assertEqual(C.CodeBook("prime", 100).encode(5), "11")
        self.assertEqual(C.CodeBook("alphabet", 100).encode(28), "AB")
        self.assertEqual(C.CodeBook("tally", 100).encode(7), "||||| || ")
        self.assertEqual(C.CodeBook("dots", 100).encode(3), "... ")
        self.assertEqual(C.CodeBook("braille", 100).encode(1), "\u2801")
        self.assertEqual(C.CodeBook("binary", 8).encode(1), "000")
    def test_bad_words_raise_decode_error(self):
        for cb in C.all_codebooks(300):
            with self.assertRaises(C.DecodeError):
                cb.decode("%%%")
    def test_fixed_order_is_stable(self):
        a = [C.CodeBook("prime", 2000).encode(k) for k in range(1, 50)]
        b = [C.CodeBook("prime", 20000).encode(k) for k in range(1, 50)]
        self.assertEqual(a, b)
    def test_command_list_is_a_stub(self):
        self.assertEqual(C.instruction_list, ("load", "store", "add", "multiply", "subtract", "compare", "jump", "convert", "divide", "wait"))

class TestVeinsRouting(unittest.TestCase):
    def test_eight_branches(self):
        self.assertEqual(V.BRANCHING, 8)
        self.assertEqual(V.depth_for(8), 1); self.assertEqual(V.depth_for(9), 2); self.assertEqual(V.depth_for(20000), 5)
    def test_steered_tag(self):
        self.assertEqual(V.tag_digits(0o1234, 4), [1, 2, 3, 4])
    def test_loop_saves_route(self):
        v = V.Veins(512, V.FixedFaults({(0, 0, 1, False)}))
        r = v.route(0o123); self.assertTrue(r.ok); self.assertEqual(r.loops_used, 1); self.assertEqual(r.leaf, 0o123)
        v = V.Veins(512, V.FixedFaults({(0, 0, 1, False), (0, 0, 1, True)}))
        r = v.route(0o123); self.assertFalse(r.ok); self.assertEqual(r.failed_at, 0)
    def test_holdgate_and_twinpath(self):
        for case in CASES:
            n = {"worst": 20000, "middle": 2000, "best": 300}[case]
            r = RT.Router(n, short_n=8)
            for k in (2, 2, 2, 9, 9, n, n, 2):
                self.assertTrue(r.lookup(k).ok)
            s = r.stats
            self.assertEqual((s.lookups, s.held), (8, 4))      # held: 2nd and 3rd '2', 2nd '9', 2nd 'n'; the last '2' is new after n
            self.assertGreaterEqual(s.short, 1)
    def test_range_check(self):
        with self.assertRaises(ValueError): RT.Router(10).lookup(11)

class TestRounding(unittest.TestCase):
    def test_twosum_exact(self):
        rng = np.random.default_rng(5)
        for _ in range(500):
            a, b = (rng.normal(size=2) * 10.0 ** rng.integers(-5, 5, 2)).astype(np.float32)
            s, e = R.two_sum(a, b)
            self.assertEqual(Fraction(float(s)) + Fraction(float(e)), Fraction(float(a)) + Fraction(float(b)))
    def test_t995u_rule_all_cases(self):
        rng = np.random.default_rng(9)
        gens = {"worst": lambda: (rng.normal(0, 1, 512) * 10.0 ** rng.integers(-3, 4, 512)).astype(np.float32),
                "middle": lambda: rng.uniform(-1, 1, 512).astype(np.float32), "best": lambda: rng.uniform(1, 2, 512).astype(np.float32)}
        for case, g in gens.items:
            with self.subTest(case=case):
                x = g; t = R.sum_totaled(x)
                ref = np.float32(0)
                for v in x: ref = np.float32(ref + v)
                self.assertEqual(t.vendor, ref)                                       # vendor gets the rounded total, same order
                self.assertEqual(t.exact, sum(Fraction(float(v)) for v in x))        # the side exact
                self.assertIsInstance(t.diff, int)                                     # the difference is a whole number
    def test_ties_to_even(self):
        for t in (Fraction(2 ** 24 + 1), Fraction(2 ** 24 + 3), Fraction(-(2 ** 24 + 1)), Fraction(1, 3)):
            self.assertEqual(R.round_half_even_f32(t), np.float32(float(t)))
    def test_muladd_unfused(self):
        a, b, c = np.float32(0.1), np.float32(0.3), np.float32(-0.03)
        m = R.muladd_totaled(a, b, c)
        self.assertEqual(m.vendor, np.float32(np.float32(a * b) + c))
        self.assertEqual(m.exact, Fraction(float(a)) * Fraction(float(b)) + Fraction(float(c)))
    def test_restamp_blocks(self):
        x = np.arange(100, dtype=np.float32) * np.float32(0.1)
        r = R.zero_restamp_sum(x, 10); self.assertEqual(r.blocks, 10)
        with self.assertRaises(ValueError): R.zero_restamp_sum(x, 0)
    def test_stubs(self):
        self.assertEqual(R.convert_format(1.5).kind, "exact")                # closed 

class TestOverflow(unittest.TestCase):
    """: split equal parts, by 0 or 1, not a number via the codes, grow small. Worst/middle/best value sizes."""
    def test_split_all_cases(self):
        from fractions import Fraction as Fr
        from swstack.translator import overflow as O
        for v in (Fr(10)**40, Fr(10)**39 * 7 + 3, -Fr(3) * Fr(2)**200 + 1):       # best / middle / worst sizes (A)
            s = O.split_equal(v)
            self.assertEqual(s.rebuild, v)
            self.assertLessEqual(abs(s.part), O.F32_MAX)
            self.assertGreaterEqual(s.parts, 2)
    def test_split_limit_is_open(self):
        from swstack.translator import overflow as O
        with self.assertRaises(TodoDesign): O.split_equal(10**60, max_parts=3)
    def test_grow_small_all_cases(self):
        from fractions import Fraction as Fr
        from swstack.translator import overflow as O
        for e in (-130, -300, -1100):
            v = Fr(3, 7) * Fr(2)**e
            g = O.grow_small(v)
            self.assertEqual(g.rebuild, v)
            self.assertGreater(abs(float(g.value)), 0.0)
    def test_by_zero_one(self):
        from fractions import Fraction as Fr
        from swstack.translator import overflow as O
        x = Fr(22, 7)
        self.assertEqual(O.identity_op("add", x, 0), x); self.assertEqual(O.identity_op("mul", x, 1), x)
        self.assertEqual(O.identity_op("div", x, 1), x); self.assertEqual(O.identity_op("mul", x, 0), 0)
        self.assertEqual(O.identity_op("sub", x, x), 0)
        self.assertEqual(O.identity_op("div", x, 0).kind, "divide by zero"); self.assertEqual(O.identity_op("div", 0, 0).kind, "invalid")
        self.assertIsNone(O.identity_op("add", x, 3))
    def test_nonnumber_every_code(self):
        from swstack.translator import overflow as O
        for code in ("binary", "oddeven", "prime", "alphabet", "braille", "roman"):
            words = {O.nonnumber(k, code).word for k in O.NONNUMBER_KINDS}
            self.assertEqual(len(words), len(O.NONNUMBER_KINDS))
    def test_divide_exact(self):
        from fractions import Fraction as Fr
        d = R.divide_totaled(1, 3)
        self.assertEqual(d.exact, Fr(1, 3))
        self.assertEqual(R.divide_totaled(5, 1).exact, 5)
        self.assertEqual(R.divide_totaled(1, 0).kind, "divide by zero")
    def test_divide_accepts_float32(self):
        import numpy as np
        d = R.divide_totaled(np.float32(1), np.float32(3))
        self.assertEqual(d.vendor, np.float32(1) / np.float32(3))
        self.assertEqual(R.divide_totaled(np.float32(5), np.float32(1)).exact, 5)
    def test_overflow_policy(self):
        from fractions import Fraction as Fr
        self.assertEqual(R.overflow_policy(Fr(5)), 5)
        self.assertEqual(R.overflow_policy(Fr(10)**50).rebuild, Fr(10)**50)
        self.assertEqual(R.overflow_policy(Fr(1, 10**50)).rebuild, Fr(1, 10**50))

class TestShadows(unittest.TestCase):
    """: unbounded shadows on the short path over a sealed link. Worst/middle/best skew."""
    def test_hit_rate_beats_fixed_16_all_cases(self):
        import random
        for case, s in (("worst", 0.8), ("middle", 1.0), ("best", 1.3)):
            n = 1000; w = [1 / (i ** s) for i in range(1, n + 1)]; rng = random.Random(7)
            seq = rng.choices(range(1, n + 1), weights=w, k=6000)
            a = RT.Router(n, holdgate=False); b = RT.Router(n, short_n=16, holdgate=False)
            for x in seq: a.lookup(x); b.lookup(x)
            self.assertGreater(a.stats.short, b.stats.short, case)
            self.assertGreater(a.stats.short / len(seq), 0.7, case)
    def test_ttl_expires(self):
        from swstack.translator.shadows import ShadowTwinPath
        t = ShadowTwinPath(ttl=3); t.is_short(1); t.learn(1)
        self.assertTrue(t.is_short(1))
        for _ in range(5): t.is_short(2)
        self.assertFalse(t.is_short(1))
    def test_return_timer_delays(self):
        from swstack.translator.shadows import ShadowTwinPath
        t = ShadowTwinPath(return_after=2)
        t.is_short(5); t.learn(5); self.assertFalse(t.is_short(5))
        t.learn(5); t.learn(5); self.assertTrue(t.is_short(5))
    def test_sealed_link_refuses_wrong_key_and_damage(self):
        from swstack.translator.shadows import SealedLink, LinkDenied
        L = SealedLink; blob = L.seal(b"command-17")
        self.assertEqual(L.open_(blob), b"command-17")
        with self.assertRaises(LinkDenied): L.open_(blob, key=b"x" * 32)
        bad = bytearray(blob); bad[14] ^= 1
        with self.assertRaises(LinkDenied): L.open_(bytes(bad))

class TestLayersAndPolicy(unittest.TestCase):
    def test_his_order(self):
        from swstack import layers as L
        self.assertEqual([int(x) for x in L.PRIORITY], [5, 6, 4, 1, 2, 3])
        q = L.PriorityQueue
        for l in (3, 1, 6, 2, 5, 4): q.push(L.Layer(l), l)
        self.assertEqual([q.pop for _ in range(6)], [5, 6, 4, 1, 2, 3])
        self.assertEqual(L.order_jobs([(3, "a"), (5, "b"), (3, "c")]), [(5, "b"), (3, "a"), (3, "c")])
    def test_quick_dump_all_cases(self):
        from swstack.layers import QuickDump
        for cap, sp in ((3, 4.0), (6, 8.0), (12, 10.0)):
            q = QuickDump(cap, sp); held = [q.save(0.0, 2.0) for _ in range(cap)]
            self.assertTrue(all(h < 2.0 for h in held)); self.assertEqual(q.save(0.0, 2.0), 2.0)   # full: inline
            self.assertLess(q.save(10.0, 2.0), 2.0)                                                  # drained later
    def test_policy(self):
        from swstack.policy import check_setup
        self.assertEqual(check_setup(dict(link="sealed", encrypted_on_entry=True, wrong_word_rate=1e-12)), [])
        self.assertTrue(check_setup(dict(link="open")))
        self.assertTrue(check_setup(dict(other_side_plaintext_held=True)))
        self.assertTrue(check_setup(dict(other_side_ciphertext_held=True), strict_keep=True))
        self.assertFalse(check_setup(dict(other_side_ciphertext_held=True), strict_keep=False))
        self.assertFalse(check_setup(dict(other_side_ciphertext_held=True, keep_rule_dropped=True), strict_keep=True))

class TestMemoryAndFilters(unittest.TestCase):
    def test_store_load_cloud_fallback(self):
        from swstack.memory import Memory
        m = Memory
        for a in range(50): m.store(a, bytes([a, 255 - a, 7, 9]))
        self.assertEqual(m.load(3), bytes([3, 252, 7, 9]))
        self.assertNotEqual(m.cloud_view(3)[12:-16], bytes([3, 252, 7, 9]))        # cloud holds ciphertext only
        m.lose_local(3); self.assertEqual(m.load(3), bytes([3, 252, 7, 9])); self.assertEqual(m.cloud_loads, 1)
        m.lose_local(4); m.cloud_up = False
        with self.assertRaises(KeyError): m.load(4)
    def test_classes_all_arith_match_vendor(self):
        from swstack.memory import run_class
        import numpy as np
        f = np.float32
        for a, b in ((1.5, 2.25), (1e-30, 3e-30), (3e8, 7e-3)):          # best / middle / worst-ish magnitudes
            self.assertEqual(run_class("add", a, b).vendor, f(f(a) + f(b)))
            self.assertEqual(run_class("subtract", a, b).vendor, f(f(a) - f(b)))
            self.assertEqual(run_class("multiply", a, b).vendor, f(f(a) * f(b)))
            self.assertEqual(run_class("divide", a, b).vendor, f(f(a) / f(b)))
    def test_convert_and_open_classes(self):
        from swstack.memory import run_class
        for code in ("binary", "oddeven", "braille", "alphabet", "roman"):
            self.assertTrue(run_class("convert", 17, code=code))
        self.assertEqual(run_class("convert", 17).kind, "exact")                # no code named: the rounder decides ()
        self.assertEqual(run_class("compare", 1, 2), "lower")
        self.assertEqual(run_class("compare", 2, 2), "equal")
        self.assertEqual(run_class("compare", 3, 2), "higher")
        self.assertEqual(run_class("unknown_op", 1).name, "unknown_op")        # passed on as apps ()
    def test_filter_chain(self):
        from swstack import layers as L
        fs = [L.LayerFilter(l, (lambda it, l=l: it != int(l))) for l in L.Layer]          # layer k blocks item k
        ch = L.FilterChain(fs)
        self.assertEqual(ch.run(99), (True, None))
        self.assertEqual(ch.run(5), (False, L.Layer.RUNTIME_DRIVER))
        self.assertEqual(ch.run(3), (False, L.Layer.LANGUAGE))
        self.assertEqual(L.FilterChain([L.LayerFilter(L.Layer.APPS)]).run({"faults":}), (True, None))      # no special check: all the checks run ()
        self.assertEqual(L.FilterChain([L.LayerFilter(L.Layer.APPS)]).run({"faults": ("privacy",)}), (False, L.Layer.APPS))

class TestTiming(unittest.TestCase):
    def test_assigned_delays_equalise(self):
        plan = T.PathPlan(0.0, 100.0, 50.0)
        d = T.assign_delays([False, True, False], plan)
        arr = [d[i] + plan.delay(l) for i, l in enumerate([False, True, False])]
        self.assertEqual(len(set(arr)), 1)
    def test_latch_beats_no_latch_all_cases(self):
        for case in CASES:
            with self.subTest(case=case):
                rnd = random.Random(3); a = b = 0
                for _ in range(1500):
                    bits = [rnd.randrange(2) for _ in range(32)]
                    a += T.transmit_word(bits, case, rnd) == bits
                    b += T.transmit_word(bits, case, rnd, latch=False) == bits
                self.assertGreaterEqual(a, b); self.assertGreaterEqual(a / 1500, 0.999)
    def test_misarrival_is_flagged_not_silent(self):
        rnd = random.Random(1)
        out = T.transmit_word([1] * 32, "worst", rnd, sigma_scale=50.0)
        self.assertIn(None, out)

class TestDmz(unittest.TestCase):
    def test_threshold_logic(self):
        A = D.make_key("a", [1, 2]); B = D.make_key("b", [254, 253]); X = D.make_key("x", [7, 7])
        D.open_session([A, B]); D.open_session([A, B, X]); D.open_session([X, A, B])
        with self.assertRaises(D.DmzDenied): D.open_session([A, X])
        with self.assertRaises(D.DmzDenied): D.open_session([A, X, D.make_key("y", [3, 3])])
        with self.assertRaises(ValueError): D.open_session([A])
        with self.assertRaises(ValueError): D.open_session([A] * 7)             # : up to 6 keys now
    def test_locked_box_needs_its_code(self):
        A = D.make_key("a", [1, 2, 3]); B = D.make_key("b", [254, 253, 252])
        dz = D.Dmz; dz.register_lock(A); dz.register_lock(B)
        self.assertEqual(dz.enter(A, [b"\x00" * 8] * 3), 0); dz.enter(B)
        self.assertFalse(dz.meshes("a", "b"))
        self.assertEqual(dz.enter(A), 3); self.assertTrue(dz.meshes("a", "b"))
        dz.wipe; self.assertFalse(dz.session_ok)

class TestMeshKeyPolicy(unittest.TestCase):
    """: '' - the key count is chosen per case by the numbers."""
    def _keys(self, n):
        base = [7, 9, 11]; ks = [D.make_key("k0", base), D.make_key("k1", [255 - b for b in base])]
        # extra keys: each one is the complement of the first key, so any majority can mesh with the pair rule
        for i in range(2, n): ks.append(D.make_key(f"k{i}", [255 - b for b in base]))
        return ks[:n]
    def test_defaults_keep_his_two_and_three(self):
        self.assertEqual([D.default_threshold(n) for n in (1, 2, 3, 4, 5, 6)], [1, 2, 2, 3, 3, 4])
    def test_open_session_sizes(self):
        for n in (2, 3, 4, 5, 6): D.open_session(self._keys(n))
        with self.assertRaises(ValueError): D.open_session(self._keys(1))                 # one key only by policy
        self.assertTrue(D.open_session(self._keys(1), allow_single=True).session_ok)
        with self.assertRaises(ValueError): D.open_session([D.make_key("x", [1])] * 7)
    def test_four_keys_need_three_that_mesh(self):
        ks = self._keys(4); bad = D.make_key("k1", [5, 5, 5]); ks2 = [ks[0], bad, D.make_key("k2", [5, 5, 5]), D.make_key("k3", [5, 5, 5])]
        with self.assertRaises(D.DmzDenied): D.open_session(ks2)
    def test_picks_by_case(self):
        c = D.MeshKeyPolicy("Commercial")
        self.assertEqual([c.choose(pc) for pc in (1e-2, 1e-3, 1e-4)], [2, 2, 1])             # worst, middle, best
    def test_military_private_floor_and_worst_goes_up(self):
        for prof in ("Military", "Private"):
            m = D.MeshKeyPolicy(prof)
            picks = [m.choose(pc) for pc in (1e-2, 1e-3, 1e-4)]
            self.assertTrue(all(k >= 3 for k in picks), picks)
            self.assertEqual(picks[0], 4)                                                      # worst case: majority 3-of-4 beats 2-of-3
            self.assertTrue(all(m.floor_holds(pc) for pc in (1e-2, 1e-3, 1e-4)))
    def test_tradeoff_numbers(self):
        t2, t3 = D.mesh_tradeoff(2, 1e-2), D.mesh_tradeoff(3, 1e-2)
        self.assertAlmostEqual(t2["p_compromise"], 1e-4, places=9); self.assertLess(t2["p_compromise"], t3["p_compromise"])   # 2-of-2 is harder to steal than 2-of-3
        self.assertGreater(t2["p_denied"], t3["p_denied"])                                                                       # but denies more good sessions
        self.assertEqual((t2["tolerance"], t3["tolerance"]), (0, 1))
    def test_gain_vs_fixed_three(self):
        for prof in D.KEY_PROFILES:
            pol = D.MeshKeyPolicy(prof)
            for pc in (1e-2, 1e-3, 1e-4):
                self.assertGreaterEqual(D.mesh_score(pol.choose(pc), pc, prof), D.mesh_score(3, pc, prof) - 1e-12)

class TestRelay(unittest.TestCase):
    def test_takeover_only_after_wipe(self):
        r = RL.OneWayRelay; r.enter(bytearray(b"abcd"))
        with self.assertRaises(RL.RelayOrderError): r.takeover(b"wxyz")
        r.wipe; r.takeover(b"wxyz"); self.assertEqual(r.forward, b"wxyz")
    def test_erasure(self):
        for size in (1, 33, 4096):
            src = bytearray(random.Random(size).randbytes(size)); orig = bytes(src)
            r = RL.OneWayRelay; r.handoff(src, lambda z: z)
            self.assertTrue(all(b == 0 for b in src)); self.assertFalse(RL.residue_found(orig, src, r.dmz))
    def test_matching_happens_before_wipe(self):
        seen = {}
        def match(dmz_copy):
            seen["copy"] = dmz_copy; return dmz_copy
        r = RL.OneWayRelay; r.handoff(bytearray(b"hello"), match)
        self.assertEqual(seen["copy"], b"hello")
    def test_model_cases(self):
        for case in CASES:
            m = RL.model(case); d = RL.model(case, "direct-no-erase")
            self.assertLess(m.p_bit_residue, d.p_bit_residue)
            self.assertGreater(m.latency_ns, RL.model(case, "direct-takeover-erases").latency_ns)

class TestPipeline(unittest.TestCase):
    def _keys(self, n=2):
        a = D.make_key("the", [10, 20, 30, 40]); ks = [a, D.make_key("vendor", [245, 235, 225, 215])]
        if n == 3: ks.append(D.make_key("check", [1, 1, 1, 1]))
        return ks
    def test_every_code_and_check_end_to_end(self):
        reg = fixture_registry(300)
        x = np.random.default_rng(0).normal(size=64).astype(np.float32)
        for code in C.CodeBook.NAMES:
            for chk in ("none", "domino", "mahjong"):
                with self.subTest(code=code, check=chk):
                    t = P.Translator(reg, code=code, keys=self._keys(3), check=chk)
                    o = t.run("far.sum", x=x)
                    self.assertEqual(o.value.exact, sum(Fraction(float(v)) for v in x))
    def test_direct_mode_matches_dmz_result(self):
        reg = fixture_registry(100); x = np.random.default_rng(1).uniform(-1, 1, 64).astype(np.float32)
        a = P.Translator(reg, mode="dmz", keys=self._keys).run("fixture.sum", x=x)
        b = P.Translator(reg, mode="direct").run("fixture.sum", x=x)
        self.assertEqual((a.value.vendor, a.value.diff), (b.value.vendor, b.value.diff))
        self.assertEqual(b.relay_log, [["direct"]]); self.assertEqual(a.relay_log[0][-1], "forward")
    def test_dmz_mode_needs_meshing_keys(self):
        reg = fixture_registry(10)
        with self.assertRaises(D.DmzDenied): P.Translator(reg, keys=[D.make_key("a", [1]), D.make_key("b", [1])])
        with self.assertRaises(D.DmzDenied): P.Translator(reg, keys=None)
    def test_silent_flips_caught_by_checks(self):
        reg = fixture_registry(1000); rnd = random.Random(4); wrong = 0; done = 0
        t = P.Translator(reg, keys=self._keys, channel=P.FlipChannel(0.01, rnd), retries=3, check="domino")
        for _ in range(300):
            try:
                o = t.run("far.fixture_missing") if False else t.run("far.add", a=np.float32(1.5), b=np.float32(2.25))
                done += 1; wrong += o.value.exact != Fraction(15, 4)
            except P.TranslationFailed:
                pass
        self.assertEqual(wrong, 0); self.assertGreater(done, 250)
    def test_unlisted_item_is_todo(self):
        reg = fixture_registry(10); t = P.Translator(reg, mode="direct")
        self.assertEqual(t.run("unlisted.00001").value.name, "unlisted.00001")           # no class fits: passed on as apps ()
    def test_stubs(self):
        reg = fixture_registry(1); self.assertEqual(reg.update_vendor_list([])["ids_moved"], 0)
        self.assertEqual(P.Shield.wrap((1, 0)), (1, 0))
        self.assertEqual(float(backend.PureBackend.add(np.float32(0.5), np.float32(0.25))), 0.75)
    def test_every_todo_file_is_listed_in_stubs_doc(self):
        root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        with open(os.path.join(root, "STUBS-AWAITING-project.md")) as fh:
            doc = fh.read
        for dp, _, fs in os.walk(os.path.join(root, "swstack")):
            for f in fs:
                if f.endswith(".py") and f != "common.py":
                    with open(os.path.join(dp, f)) as fh:
                        if "TODO(project)" in fh.read:
                            self.assertIn(f, doc, f"{f} has TODO(project) but is not in STUBS-AWAITING-project.md")
    def test_open_items_are_stubs(self):
        from swstack import open_items as O
        self.assertFalse(O.job_goes_to_brain(1, 2))                          # cold start stays in its box
        self.assertEqual(set(O.hybrid_split("S2", [{"name": "a", "layer": 1}])), {"a"})

class TestKitsGuideTool(unittest.TestCase):
    def test_kit_tiers(self):
        for tid in ("S4", "S5", "S6", "S7"):
            res = kits.run_kit(tid, 5)
            self.assertEqual(len(res), len(kits.kit_for(tid)) * 3)
            self.assertTrue(all(r.passed for r in res), kits.summarize(res))
        with self.assertRaises(ValueError): kits.kit_for("S1")
        with self.assertRaises(ValueError): kits.kit_for("S8")
    def test_guide_runs(self):
        from swstack.guide import run_guide
        buf = io.StringIO; res = run_guide(lambda s: buf.write(s + "\n"))
        self.assertTrue(res["add_ok"] and res["order_differs"] and res["small"])
        self.assertNotIn("totaled", buf.getvalue.lower); self.assertNotIn("dmz", buf.getvalue.lower)     # free tier shows no translator internals
    def test_tool_cli(self):
        from swstack.tool import main
        for argv in (["tiers"], ["access", "--tier", "S7", "--region", "DE"], ["translate", "--mode", "direct"], ["translate", "--keys", "3", "--code", "braille"], ["kit", "--tier", "S4"]):
            with contextlib.redirect_stdout(io.StringIO) as f:
                self.assertEqual(main(argv), 0, argv)
        with contextlib.redirect_stdout(io.StringIO) as f:
            main(["translate"]); js = json.loads(f.getvalue); self.assertEqual(len(js["results"]), 2)

class TestLicenseHygiene(unittest.TestCase):
    def test_only_stdlib_and_numpy_imported(self):
        root = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "swstack")
        allowed = {"numpy", "__future__", "dataclasses", "fractions", "math", "random", "hmac", "hashlib", "secrets", "itertools", "enum", "bisect","heapq", "argparse", "json", "sys", "collections", "re", "os", "time", "tempfile"}
        for dp, _, fs in os.walk(root):
            for f in fs:
                if f.endswith(".py"):
                    with open(os.path.join(dp, f)) as fh:
                        src = fh.read
                    for m in re.finditer(r"^\s*(?:from|import)\s+([A-Za-z_][\w]*)", src, re.M):
                        mod = m.group(1)
                        if mod in ("swstack",):
                            continue
                        self.assertIn(mod, allowed | {"typing"}, f"{f} imports {mod}")


class TestLcdSplit(unittest.TestCase):
    """: 'LCD for 1'. Literal LCD = LCM of the widths; plus the flagged common-divisor (GCD) reading."""
    def test_card_example_both_readings(self):
        from swstack.translator import overflow as O
        for r in (O.READING_LCD_LCM, O.READING_COMMON_DIVISOR):
            s = O.split_lcd(64, 16, r)
            self.assertEqual(s.parts, 4)
            self.assertTrue(s.fits and s.exact)
    def test_million_into_16(self):
        from swstack.translator import overflow as O
        for r in (O.READING_LCD_LCM, O.READING_COMMON_DIVISOR):
            s = O.split_lcd(1_000_000, 16, r)
            self.assertEqual(s.parts, 62_500)
            self.assertTrue(s.fits and s.exact)
    def test_odd_and_prime_widths_roundtrip(self):
        from swstack.translator import overflow as O
        cases = ((1_000_001, 16), (1_000_001, 7), (1_000_003, 13), (64, 16), (100, 16), (15, 16))
        for v, s in cases:
            for r in (O.READING_LCD_LCM, O.READING_COMMON_DIVISOR):
                plan = O.split_lcd(v, s, r)
                self.assertTrue(plan.fits, (v, s, r, plan))
                self.assertEqual(plan.rebuild_width, v)
                if v <= 256:
                    bits = (1 << v) - 1
                    plan2, parts, _ = O.split_lcd_bits(bits, s, r)
                    self.assertEqual(O.rebuild_lcd_bits(plan2, parts), bits)
        # A mid-size odd width still does a full bit round-trip (both readings)
        for r in (O.READING_LCD_LCM, O.READING_COMMON_DIVISOR):
            bits = (1 << 129) - 1
            plan2, parts, _ = O.split_lcd_bits(bits, 16, r)
            self.assertEqual(O.rebuild_lcd_bits(plan2, parts), bits)
    def test_already_fits_is_one_part(self):
        from swstack.translator import overflow as O
        s = O.split_lcd(8, 16, O.READING_LCD_LCM)
        self.assertEqual((s.parts, s.chunk_width, s.padded_bits), (1, 8, 0))

class TestGrowBitSize(unittest.TestCase):
    """: 'It grows to the correct bit size'. Tested as the slot/format width (a reading)."""
    def test_grows_and_roundtrips_all_cases(self):
        from fractions import Fraction as Fr
        from swstack.translator import overflow as O
        # best: 1 bit short; middle: several bits short; worst: tiny fraction
        samples = ((Fr(5), 16), (Fr(1), 32), (Fr(3, 2**80), 16), (Fr(7, 2**400), 64))
        for v, w in samples:
            g = O.grow_to_bit_size(v, w)
            self.assertEqual(g.rebuild, v)
            self.assertGreaterEqual(O.magnitude_bits((Fr(float(g.value)) if g.value != 0 else 0) + g.diff or v * Fr(2)**g.shift), 1)
            self.assertEqual(O.magnitude_bits(v * Fr(2)**g.shift), w if O.magnitude_bits(v) < w else O.magnitude_bits(v))
    def test_zero_stays_zero(self):
        from swstack.translator import overflow as O
        g = O.grow_to_bit_size(0, 16)
        self.assertEqual(g.rebuild, 0)

class TestDivZero(unittest.TestCase):
    """: divide by zero = the non-number code (closed). Zero, one, IEEE and trap stay as comparison policies."""
    def test_default_is_his_code(self):
        from swstack.translator import overflow as O
        self.assertEqual(O.div_by_zero(7).kind, "divide by zero")
        self.assertEqual(O.div_by_zero(-7).kind, "divide by zero")
        self.assertEqual(O.div_by_zero(0).kind, "invalid")
        self.assertIsInstance(O.div_by_zero(7), O.NotANumber)
        self.assertEqual(O.DIV0_HIS_CODE, "his_code")
    def test_no_silent_wrong_number(self):
        from swstack.translator import overflow as O
        for n in (7, -7, 0, 1e30, -1e-8, 22 / 7):
            self.assertIsInstance(O.div_by_zero(n), O.NotANumber)
    def test_comparison_policies_still_exist(self):
        from swstack.translator import overflow as O
        from fractions import Fraction as Fr
        self.assertEqual(O.div_by_zero(7, O.DIV0_BASELINE), Fr(0))
        self.assertEqual(O.div_by_zero(7, O.DIV0_HIS_ONE), 1)
        self.assertTrue(O.div_by_zero(7, O.DIV0_IEEE_INF) == float("inf"))
        import math
        self.assertTrue(math.isnan(O.div_by_zero(7, O.DIV0_IEEE_NAN)))
        with self.assertRaises(O.DivZeroTrap):
            O.div_by_zero(7, O.DIV0_TRAP)
    def test_identity_op_unchanged(self):
        from swstack.translator import overflow as O
        from fractions import Fraction as Fr
        self.assertEqual(O.identity_op("div", Fr(22, 7), 0).kind, "divide by zero")

class TestWaitPriority(unittest.TestCase):
    """: wait when priorities order commands, vs a plain barrier."""
    def test_higher_priority_goes_first(self):
        from swstack import layers as L
        # No preemption: if both are ready together, the higher-priority command starts first.
        low2 = L.WaitCmd("low2", L.Layer.LANGUAGE, 0.0, 10.0)
        high2 = L.WaitCmd("high2", L.Layer.RUNTIME_DRIVER, 0.0, 1.0)
        r2 = L.schedule_priority_wait([low2, high2], n_servers=1)
        self.assertFalse(r2.deadlock)
        self.assertEqual(r2.starts[id(high2)], 0.0)
        self.assertEqual(r2.starts[id(low2)], 1.0)
    def test_no_deadlock_and_barrier_does_deadlock_if_missing(self):
        from swstack import layers as L
        cmds = [L.WaitCmd(i, L.Layer.APPS, float(i), 1.0, group=1) for i in range(3)]
        rp = L.schedule_priority_wait(cmds, n_servers=1)
        self.assertFalse(rp.deadlock)
        rb = L.schedule_barrier_wait(cmds, n_servers=1, expected_groups={1: 3})
        self.assertFalse(rb.deadlock)
        dead = L.schedule_barrier_wait(cmds[:2], n_servers=1, expected_groups={1: 3}, horizon=100.0)
        self.assertTrue(dead.deadlock)

class TestCompareJump(unittest.TestCase):
    """: three-way compare then jump to a brain-delegated line. Non-numbers: card 4, see TestCompareNonNumbers."""
    def test_matches_vendor_finite(self):
        from swstack.memory import compare_threeway, vendor_compare_branch, compare_and_jump, BrainPool
        from swstack.common import TodoDesign
        for a, b in ((1, 2), (2, 2), (3, 1), (-5, -1), (0, 0), (1e30, 1e-30), (float("inf"), 0)):
            self.assertEqual(compare_threeway(a, b), vendor_compare_branch(a, b))
        brains = BrainPool
        spots = {"lower": 10, "equal": 20, "higher": 30}
        self.assertEqual(compare_and_jump(1, 2, spots=spots, brains=brains)["line"], 10)
        self.assertEqual(compare_and_jump(2, 2, spots=spots, brains=brains)["line"], 20)
        self.assertEqual(compare_and_jump(3, 2, spots=spots, brains=brains)["line"], 30)
        self.assertEqual(compare_threeway(float("nan"), 1), "unordered")      # card 4 closed (/): see TestCompareNonNumbers

class TestCloudBank(unittest.TestCase):
    """: personal, buyer, third-party clouds; isolation, tier gating, fallback."""
    def test_personal_isolation_and_fallback(self):
        from swstack.memory import Memory, CloudBank
        bank = CloudBank
        a = Memory(bank=bank, kind="personal", tenant="ann", case="best")
        b = Memory(bank=bank, kind="personal", tenant="bob", case="best")
        a.store(1, b"ann-secret")
        b.store(1, b"bob-secret")
        a.lose_local(1)
        self.assertEqual(a.load(1), b"ann-secret")
        self.assertEqual(a.cloud_loads, 1)
        self.assertFalse(bank.probe("personal", "bob", "S1", "Commercial", "personal", "ann", "S1", "Commercial", 1))
        self.assertEqual(bank.leaks, 0)
        self.assertNotEqual(a.cloud_view(1)[12:-16], b"ann-secret")
    def test_buyer_and_third_party_gating(self):
        from swstack.memory import CloudBank, CloudDenied, Memory
        bank = CloudBank
        ok = Memory(bank=bank, kind="buyer", tenant="b1", tid="S3", region="DE")  # free worldwide
        ok.store(7, b"free-buyer")
        ok.lose_local(7)
        self.assertEqual(ok.load(7), b"free-buyer")
        with self.assertRaises(CloudDenied):
            Memory(bank=bank, kind="buyer", tenant="spy", tid="S9", region="DE").store(7, b"nope")  # S9 US only
        mil = Memory(bank=bank, kind="third_party", tenant="org", tid="S9", region="US", line="Military")
        mil.store(2, b"mil")
        with self.assertRaises(CloudDenied):
            Memory(bank=bank, kind="third_party", tenant="org", tid="S9", region="DE", line="Military").load(2)
        # Commercial buyer cannot read the military third-party record
        self.assertFalse(bank.probe("buyer", "b1", "S3", "Commercial", "third_party", "org", "S9", "Military", 2))
        self.assertEqual(bank.leaks, 0)

class TestNamedFilters(unittest.TestCase):
    """: filters for speed, accuracy, encryption, safety, privacy, hack-break-proof, both directions."""
    def test_each_named_filter_catches_its_fault_both_ways(self):
        from swstack import layers as L
        ch = L.named_filter_chain
        self.assertEqual(ch.run({"faults":}, "both"), (True, None))
        for kind in L.NAMED_FILTERS:
            for d in ("down", "up", "both"):
                ok, layer = ch.run({"faults": (kind,)}, d)
                self.assertFalse(ok, (kind, d))
                self.assertIsNotNone(layer)
    def test_clean_item_passes_and_overhead_is_charged(self):
        from swstack import layers as L
        ch = L.named_filter_chain
        ch.overhead = 0
        self.assertEqual(ch.run({"faults":}, "both"), (True, None))
        expected = 2 * sum(L.NAMED_OVERHEAD[k] for k in L.NAMED_FILTERS)  # down and up
        self.assertEqual(ch.overhead, expected)

class TestObserverBrain(unittest.TestCase):
    """: a read-only observer brain learns in the background and cannot write or delegate."""
    def test_cannot_write_or_delegate(self):
        from swstack.memory import ObserverBrain, ObserverDenied, BrainPool, compare_and_jump
        ob = ObserverBrain
        for fn in (ob.store, ob.pull, ob.jump, ob.seal_open, ob.load_write):
            with self.assertRaises(ObserverDenied):
                fn
        self.assertEqual(ob.denied, 5)
        pool = BrainPool(observer=ob)
        spots = {"lower": 1, "equal": 2, "higher": 3}
        compare_and_jump(1, 2, spots=spots, brains=pool)
        self.assertEqual(pool.n, 3)                 # observer is not a fourth working brain
        self.assertIn(pool.pulls, (1, 2))          # only working brains pulled
        self.assertGreater(ob.seen, 0)              # it did observe the pull
        self.assertNotIn(ob, [0, 1, 2])
    def test_learns_frequency_background(self):
        from swstack.memory import ObserverBrain
        from swstack import layers as L
        ob = ObserverBrain
        for layer in (L.Layer.RUNTIME_DRIVER, L.Layer.RUNTIME_DRIVER, L.Layer.LANGUAGE, L.Layer.APPS):
            ob.observe({"key": int(layer), "layer": layer})
        self.assertEqual(ob.ranking[0], int(L.Layer.RUNTIME_DRIVER))
        self.assertEqual(ob.seen, 4)
    def test_feed_only_to_brains(self):
        from swstack.memory import ObserverBrain, ObserverDenied, BrainPool, Memory, CloudBank
        from swstack import layers as L
        ob = ObserverBrain; ob.observe({"key": "A"}); ob.observe({"key": "A"}); ob.observe({"key": "B"})
        pool = BrainPool(observer=ob)
        rec = ob.feed(pool)
        self.assertEqual(rec["accepted_by"], "brains")
        self.assertEqual(pool.learned["A"], 2)
        for dest in (Memory, CloudBank, L.PriorityQueue, "not a brain", object):
            with self.assertRaises(ObserverDenied):
                ObserverBrain.feed(dest) if not isinstance(dest, ObserverBrain) else None
            # each attempt uses a fresh observer to keep the pool's observer clean; retry with ob itself:
        ob2 = ObserverBrain; ob2.observe({"key": 1})
        for dest in (Memory, CloudBank, L.PriorityQueue):
            with self.assertRaises(ObserverDenied):
                ob2.feed(dest)
        self.assertGreaterEqual(ob2.denied, 3)
        self.assertFalse(hasattr(Memory, "learned"))


class TestSubObserver(unittest.TestCase):
    """: read-only sub-observers target one area and feed the main observer one way."""
    def test_area_only_and_feeds_main_only(self):
        from swstack.memory import SubObserver, ObserverBrain, ObserverDenied, BrainPool, Memory, CloudBank
        sub = SubObserver(area={"A", "B"}); main = ObserverBrain
        for k in ("A", "A", "B", "C", "D", "A"):
            sub.observe({"key": k})
        self.assertEqual(sub.counts, {"A": 3, "B": 1})            # only its own area counted
        rec = sub.feed(main)
        self.assertEqual(rec["accepted_by"], "main observer")
        self.assertEqual(main.counts, {"A": 3, "B": 1})
        sub.observe({"key": "A"}); sub.feed(main)
        self.assertEqual(main.counts["A"], 4)                      # only the new item went across
        for dest in (BrainPool, Memory, CloudBank, SubObserver(area={"A"}), "x"):
            with self.assertRaises(ObserverDenied):
                sub.feed(dest)
        self.assertGreaterEqual(sub.denied, 5)
    def test_read_only_and_live_path_unchanged(self):
        from swstack.memory import SubObserver, ObserverBrain, ObserverDenied, BrainPool, compare_and_jump
        sub = SubObserver(area={"brain0"})
        for fn in (sub.store, sub.pull, sub.jump, sub.seal_open, sub.load_write):
            with self.assertRaises(ObserverDenied):
                fn
        spots = {"lower": 1, "equal": 2, "higher": 3}
        plain = BrainPool; withsub = BrainPool(observer=ObserverBrain)
        r1 = [compare_and_jump(i % 5, 2, spots=spots, brains=plain) for i in range(30)]
        main = ObserverBrain; wp = BrainPool(observer=main); r2 = []
        for i in range(30):
            r2.append(compare_and_jump(i % 5, 2, spots=spots, brains=wp)); sub.observe({"key": "brain0"}); sub.feed(main)
        self.assertEqual(r1, r2)                                   # same answers with a sub-observer running
        self.assertEqual(plain.pulls, wp.pulls)

class TestShadowBrain(unittest.TestCase):
    """: temporary, sealed shadow brains: owner-only, expire by time or uses, crypto-erase, no extra rights."""
    OWNER = ("buyer", "alice")
    def test_owner_only_and_sealed(self):
        from swstack.memory import BrainPool, ShadowBrainDenied
        pool = BrainPool; b = pool.spawn_shadow(self.OWNER, ttl=10)
        secret = b"secret-payload-0123456789"
        self.assertEqual(b.run(self.OWNER, "k", secret, fn=lambda x: x[::-1]), secret[::-1])
        self.assertTrue(all(secret not in v and secret[::-1] not in v for v in b._sealed.values))    # ciphertext only at rest
        for other in (("buyer", "mallory"), None, ("third_party", "alice")):
            with self.assertRaises(ShadowBrainDenied):
                b.run(other, "k2", b"x")
    def test_expiry_by_time_and_uses_leaves_nothing(self):
        from swstack.memory import BrainPool, ShadowBrainDenied
        pool = BrainPool; a = pool.spawn_shadow(self.OWNER, ttl=3); u = pool.spawn_shadow(self.OWNER, uses=2)
        a.run(self.OWNER, "k", b"data", clock=pool.clock); u.run(self.OWNER, "k", b"data"); u.run(self.OWNER, "k", b"data")
        self.assertFalse(u.alive); self.assertEqual(u.leftover, 0)
        with self.assertRaises(ShadowBrainDenied):
            u.run(self.OWNER, "k", b"again")
        self.assertEqual(pool.tick(2), 0); self.assertEqual(pool.tick(1), 1)
        self.assertFalse(a.alive); self.assertEqual(a.leftover, 0)
        with self.assertRaises(ShadowBrainDenied):
            a.run(self.OWNER, "k", b"late", clock=pool.clock)
        self.assertEqual(len(pool.shadows), 0)
    def test_no_extra_rights_and_cap(self):
        from swstack.memory import BrainPool, ShadowBrainDenied
        pool = BrainPool; b = pool.spawn_shadow(self.OWNER, ttl=50, max_alive=2); pool.spawn_shadow(self.OWNER, ttl=50, max_alive=2)
        for fn in (b.open_cloud, b.feed, b.spawn):
            with self.assertRaises(ShadowBrainDenied):
                fn
        with self.assertRaises(ShadowBrainDenied):
            pool.spawn_shadow(self.OWNER, ttl=50, max_alive=2)      # cap on alive shadows
        self.assertEqual(pool.n, 3)                                 # shadows are not working brains


class TestPadNextSlotOneSide(unittest.TestCase):
    """: pad only to the next slot; on one side or spread over the parts; hybrid picks per case. Card 1 closed."""
    def test_all_modes_exact_and_fit(self):
        import random
        from swstack.translator import overflow as O
        rnd = random.Random(1105)
        for v, sl in ((64, 16), (100, 16), (48, 18), (1000, 24), (13, 16), (97, 16), (1_000_001, 7), (999_983, 16)):
            for mode in (O.PAD_SLOT_SPREAD, O.PAD_SLOT_ONE, O.PAD_AUTO, O.PAD_TO_LCM):
                for b in ((1 << v) - 1, 1 << (v - 1), 1, rnd.getrandbits(v) | (1 << (v - 1))):
                    vr = O.vendor_round_split(b, sl, mode)
                    self.assertTrue(vr.plan.fits)
                    self.assertTrue(all(0 <= p < (1 << vr.plan.chunk_width) for p in vr.vendor_parts))
                    self.assertEqual(O.vendor_rounded_rebuild(vr), b)
    def test_pad_never_passes_next_slot(self):
        from swstack.translator import overflow as O
        for v, sl in ((100, 16), (97, 16), (1000, 24), (1_000_003, 13)):
            b = 1 << (v - 1)
            for mode in (O.PAD_SLOT_SPREAD, O.PAD_SLOT_ONE, O.PAD_AUTO):
                self.assertLess(O.vendor_round_split(b, sl, mode).kept_difference, sl)
        self.assertEqual(O.vendor_round_split(1 << 99, 16, O.PAD_SLOT_ONE).kept_difference, 12)
        self.assertEqual(sum(O.vendor_round_split(1 << 99, 16, O.PAD_SLOT_SPREAD).pads), 12)
    def test_one_side_puts_all_pad_in_one_part_and_spread_in_many(self):
        from swstack.translator import overflow as O
        one = O.vendor_round_split((1 << 100) - 1, 16, O.PAD_SLOT_ONE)
        spr = O.vendor_round_split((1 << 100) - 1, 16, O.PAD_SLOT_SPREAD)
        self.assertEqual(sum(1 for p in one.vendor_parts if p & 0xFFF == 0), 1)         # only the last part holds the pad (12 zero low bits)
        self.assertGreater(sum(1 for x in spr.pads if x), 1)
    def test_hybrid_choice_by_case(self):
        from swstack.translator import overflow as O
        self.assertEqual(O.choose_pad_mode(1 << 99, 16, 0.1), O.PAD_SLOT_SPREAD)          # short value: spread absorbs the rounding in every part
        self.assertEqual(O.choose_pad_mode(1 << 999_982, 16, 0.5), O.PAD_SLOT_ONE)        # huge value: one pad bit, one side is cheaper
        self.assertEqual(O.choose_pad_mode(1 << 99, 16, 0.0), O.PAD_SLOT_ONE)             # no rounding expected: one side
        self.assertEqual(O.vendor_round_split(1 << 99, 16).pad_mode, O.choose_pad_mode(1 << 99, 16, 0.1))   # default is the hybrid

class TestAdaptiveBrains(unittest.TestCase):
    """: main brain count switches 3 / 2 / 1; the extras are read-only sub-observers feeding the main observer one way."""
    def test_switch_down_makes_subs_and_up_retires_them(self):
        from swstack.memory import BrainPool, AdaptiveBrains, SubObserver
        pool = BrainPool; ab = AdaptiveBrains(pool, dwell=3)
        self.assertEqual((pool.n, len(pool.subs)), (3, 0))
        for _ in range(3):
            ab.observe(0.2)
        self.assertEqual((pool.n, len(pool.subs)), (1, 2))
        self.assertTrue(all(isinstance(s, SubObserver) for s in pool.subs.values))
        self.assertEqual(pool.n + len(pool.subs), pool.physical)
        ab.observe(0.99)                                          # going up is immediate
        self.assertEqual((pool.n, len(pool.subs)), (3, 0))
    def test_dwell_hysteresis_and_failure_force(self):
        from swstack.memory import BrainPool, AdaptiveBrains
        pool = BrainPool; ab = AdaptiveBrains(pool, dwell=5)
        for _ in range(4):
            ab.observe(0.1)
        self.assertEqual(pool.n, 3)                               # not before the dwell
        ab.observe(0.1); self.assertEqual(pool.n, 1)
        for u in (0.40, 0.41, 0.39, 0.40, 0.41, 0.39, 0.40):     # on the line: at most one more change, no flapping
            ab.observe(u)
        self.assertLessEqual(pool.switches, 3)
        pool2 = BrainPool; ab2 = AdaptiveBrains(pool2, dwell=1)
        for _ in range(3):
            ab2.observe(0.1, fail_rate=0.06)
        self.assertEqual(pool2.n, 3)                              # brains failing: stay at 3
        ab2.observe(0.1, backlog_hot=True); self.assertEqual(pool2.n, 3)
    def test_live_path_same_and_subs_feed_only_main_observer(self):
        from swstack.memory import BrainPool, AdaptiveBrains, ObserverBrain, compare_and_jump, ObserverDenied
        spots = {"lower": 1, "equal": 2, "higher": 3}
        plain = BrainPool; r1 = [compare_and_jump(i % 5, 2, spots=spots, brains=plain) for i in range(40)]
        main = ObserverBrain; pool = BrainPool(observer=main); ab = AdaptiveBrains(pool, dwell=1); ab.observe(0.1)
        self.assertEqual(pool.n, 1)
        r2 = [compare_and_jump(i % 5, 2, spots=spots, brains=pool) for i in range(40)]
        self.assertEqual(r1, r2)                                  # the answers do not change with fewer mains
        self.assertGreater(pool.sync_subs, 0)
        self.assertGreater(main.seen, 0)
        sub = next(iter(pool.subs.values))
        for dest in (BrainPool, "x", object):
            with self.assertRaises(ObserverDenied):
                sub.feed(dest)
        with self.assertRaises(ValueError):
            pool.set_mains(0)


class TestTimerDecider(unittest.TestCase):
    """: expiry timers set by the main brain or by all 3 brains (agree, majority, middle value); clamped; safe on failure."""
    def _d(self, vals, mode, **k):
        from swstack.timers import TimerDecider
        return TimerDecider([(lambda i, v=v: v) for v in vals], mode=mode, **k)
    def test_main_uses_first_brain_only(self):
        d = self._d([(10, 0.5), (999, 5), (999, 5)], "main")
        self.assertEqual(d.decide("shadow"), 10); self.assertEqual(d.cost, 1.0)
    def test_vote_agree_majority_and_middle(self):
        self.assertEqual(self._d([(10, 1), (10, 1), (10, 1)], "vote").decide("x"), 10)
        d = self._d([(10, 1), (10, 1), (1000, 5)], "vote"); self.assertEqual(d.decide("x"), 10); self.assertEqual(d.last["outvoted"], 1)
        d = self._d([(10, 1), (30, 1), (1000, 5)], "vote"); self.assertEqual(d.decide("x"), 30); self.assertEqual(d.last["outvoted"], 2)
        self.assertEqual(d.disagreed, 1)
    def test_clamp_failure_and_safe_default(self):
        from swstack.timers import TimerDecider
        d = TimerDecider([lambda i: (10 ** 9, 1)] * 3, mode="vote", min_ttl=2, max_ttl=500); self.assertEqual(d.decide("x"), 500)   # never open-ended
        bad = TimerDecider([lambda i: 1 / 0, lambda i: (float("nan"), 1), lambda i: (-5, 1)], mode="vote", min_ttl=3)
        self.assertEqual(bad.decide("x"), 3)                      # no valid proposal: the shortest timer
        one = TimerDecider([lambda i: 1 / 0, lambda i: (40, 1), lambda i: (50, 1)], mode="vote"); self.assertEqual(one.decide("x"), 40)   # main failed: the other two, shorter wins when they differ
        with self.assertRaises(ValueError):
            TimerDecider([lambda i: (1, 1)] * 2)
    def test_hybrid_sensitive_goes_to_vote(self):
        d = self._d([(10, 0.5), (500, 5), (500, 5)], "hybrid"); self.assertEqual(d.decide("x"), 10)       # low sensitivity: main decides
        d = self._d([(10, 3.0), (500, 5), (500, 5)], "hybrid"); self.assertEqual(d.decide("x"), 500)      # sensitive: the vote outvotes
    def test_auto_follows_outvote_rate_and_audits(self):
        from swstack.timers import TimerDecider
        import itertools
        good = [lambda i: (10, 0.5)] * 3
        d = TimerDecider(good, mode="auto", audit_every=5)
        for _ in range(20):
            d.decide("x")
        self.assertEqual(d.mode_in_force, "main"); self.assertGreater(d.votes, 0)          # audits measured calm
        cyc = itertools.cycle([10, 10, 900])
        noisy = [lambda i: (next(cyc), 1.0)] * 3
        d2 = TimerDecider(noisy, mode="auto", audit_every=1, risk_hi=0.3)
        for _ in range(30):
            d2.decide("x")
        self.assertEqual(d2.mode_in_force, "vote")
    def test_hooks_set_ttl_on_temp_cloud_shadow_and_shadow_brain(self):
        from swstack.memory import CloudBank, BrainPool
        from swstack.translator.shadows import ShadowTwinPath
        from swstack.timers import TimerDecider
        d = TimerDecider([lambda i: (3, 1.0)] * 3, mode="vote")
        cb = CloudBank; t = cb.open_temp("personal", "alice", decider=d); self.assertEqual(cb._temps[t]["expires"], cb.clock + 3)
        cb.tick(3); self.assertEqual(cb.temp_leftovers(t), 0)
        pool = BrainPool; b = pool.spawn_shadow(("buyer", "a"), decider=d); self.assertEqual(b.expires, pool.clock + 3)
        sh = ShadowTwinPath(decider=d); sh.learn(7); self.assertTrue(sh.is_short(7))
        for _ in range(5):
            sh.is_short(99)
        self.assertFalse(sh.is_short(7))                         # its decided timer (3 lookups) ran out

class TestT1129uClosures(unittest.TestCase):
    """Items the words already answered (): convert_format, command list and handlers, vendor-list update, shield, coder view, job router, tier unlock/split, pure backend, layer checks."""
    def test_convert_format_kinds_and_exact_rebuild(self):
        from fractions import Fraction as F
        for v, kind in ((0, "exact"), (3, "exact"), (F(1, 3), "rounded"), (F(2) ** 200, "split"), (F(2) ** -160, "grown")):
            c = R.convert_format(v, 24); self.assertEqual(c.kind, kind)
            self.assertEqual(c.rebuild, F(v))                                   # whole value always comes back exactly
        for bad, word in ((float("nan"), "NaN"), (float("inf"), "infinity"), (-float("inf"), "infinity")):
            c = R.convert_format(bad); self.assertEqual(c.kind, "nonnumber"); self.assertIn(word, c.value.kind)
    def test_command_list_handlers_and_classes(self):
        from swstack import commands as K
        self.assertEqual(set(K.instruction_list), set(K.COMMAND_CLASSES))
        self.assertEqual(K.instruction_list({"divide": 9, "wait": 5})[:2], ("divide", "wait"))
        with self.assertRaises(ValueError): K.instruction_list({"nonsense": 1})
        for name, cls in (("FADD.F32", "add"), ("ldg", "load"), ("bar.sync", "wait"), ("setp.lt", "compare"), ("bra", "jump")):
            self.assertEqual(K.classify(name), cls)
        self.assertIsNone(K.classify("zzz.weird"))
        out = K.PassOnToApps("zzz.weird")({"x": 1}); self.assertEqual(out.name, "zzz.weird")
        h = K.class_handler("add")({"a": np.float32(0.1), "b": np.float32(0.2)}); self.assertEqual(float(h.vendor), float(np.float32(0.1) + np.float32(0.2)))
    def test_vendor_update_keeps_ids_and_answers(self):
        import copy
        from swstack.registry import InstructionRegistry, identical_answers
        r = InstructionRegistry.from_vendor_list(["FADD.F32", "fmul", "LDG", "bar.sync"]); r2 = copy.deepcopy(r)
        info = r2.update_vendor_list(["FADD.F32", "fmul", "LDG", "new.op"], renames={"bar.sync": "bar.arrive"})
        self.assertEqual(info["ids_moved"], 0); self.assertTrue(r2.is_retired("bar.sync") is False)    # renamed names stay live
        self.assertEqual(r2.id_of("bar.arrive"), r.id_of("bar.sync")); self.assertEqual(r2.id_of("new.op"), 5)
        self.assertTrue(identical_answers(r, r2, [("FADD.F32", {"a": np.float32(1.5), "b": np.float32(2.25)}), ("fmul", {"a": np.float32(3), "b": np.float32(0.1)})]))
        with self.assertRaises(KeyError): r2.update_vendor_list([], renames={"nope": "x"})
    def test_shield_roundtrip_damage_and_wrong_key(self):
        from swstack.translator.shield import CipherShield
        rnd = random.Random(3); s = CipherShield(b"key1")
        for n in (0, 1, 7, 8, 9, 40, 300):
            x = tuple(rnd.randrange(2) for _ in range(n)); self.assertEqual(s.unwrap(s.wrap(x)), x)
        x = tuple(rnd.randrange(2) for _ in range(30)); w = list(s.wrap(x)); w[25] ^= 1
        self.assertEqual(sum(a != b for a, b in zip(x, s.unwrap(tuple(w)))), 1)       # single-bit damage stays single-bit (the domino check still sees it)
        self.assertNotEqual(CipherShield(b"other").unwrap(s.wrap(x)), x)
        w = list(s.wrap(x)); w[0] = None; self.assertTrue(all(b is None for b in s.unwrap(tuple(w))))
        with self.assertRaises(ValueError): s.wrap((0, 2))
        with self.assertRaises(ValueError): CipherShield(b"")
    def test_dmz_translator_uses_shield_by_default(self):
        from swstack.translator.dmz import make_key
        reg = fixture_registry(50); k1 = make_key("the", [1, 2, 3, 4, 5, 6, 7, 8]); keys = [k1, make_key("vendor", [255 - t for t in k1.teeth])]
        t = P.Translator(reg, keys=keys, check="domino"); self.assertIn("cipher", t.shield.name)
        o = t.run("fixture.add", a=np.float32(1), b=np.float32(2)); self.assertEqual(float(o.value.vendor), 3.0)
        self.assertEqual(P.Translator(reg, mode="direct").shield.name[:4], "none")
    def test_coder_view_hides_pure_and_opens_for_his_side(self):
        from swstack import open_items as O
        parts = {"a": {"side": "vendor", "payload": (1, 0, 1)}, "b": {"side": "pure", "payload": (1, 1, 0, 1, 0, 0)}, "c": {"side": "pure", "payload": (0, 0, 1)}}
        v = O.coder_view(parts, b"k"); self.assertEqual(v.visible, {"a": (1, 0, 1)}); self.assertGreater(len(v.rooms), 2)      # feigned rooms added
        self.assertEqual(O.open_room(v, b"k"), {"b": (1, 1, 0, 1, 0, 0), "c": (0, 0, 1)})
        with self.assertRaises(PermissionError): O.open_room(v, b"wrong")
        with self.assertRaises(ValueError): O.coder_view({"x": {"side": "mine", "payload":}}, b"k")
    def test_job_router_plus_times_and_cold_start(self):
        from swstack import open_items as O
        self.assertEqual(O.job_score(3, 4, "plus"), 7); self.assertEqual(O.job_score(3, 4, "times"), 12)
        with self.assertRaises(ValueError): O.job_score(-1, 2)
        with self.assertRaises(ValueError): O.job_score(float("nan"), 2)
        for truth in ("times", "plus"):                                           # whichever combination ranks the true work, auto learns it
            r = O.JobRouter("auto"); rnd = random.Random(5)
            for _ in range(120):
                s, d = rnd.uniform(1, 50), rnd.uniform(1, 50); r.record(s, d, s * d if truth == "times" else s + d)
            self.assertEqual(r.current_mode, truth)
            self.assertEqual(r.route(48, 49), "brain"); self.assertEqual(r.route(1, 1), "box")
        self.assertEqual(O.JobRouter.route(None, None), "box")                  # nothing known beforehand: nothing guessed
    def test_hybrid_split_by_tier_and_unlock(self):
        from swstack import open_items as O
        parts = [{"name": str(i), "layer": l} for i, l in enumerate((1, 2, 3, 4, 5, 6))]
        s1 = O.hybrid_split("S3", parts, False); self.assertEqual(sum(v == "pure" for v in s1.values), 2)
        self.assertTrue(all(v == "cuda" for v in O.hybrid_split("S6", parts, False).values))          # locked: starts and stays on CUDA
        s6 = O.hybrid_split("S6", parts, True); self.assertEqual(sum(v == "pure" for v in s6.values), 4); self.assertEqual(s6["4"], "pure")   # layer 5 first (the 5 6 4 1 2 3)
        self.assertTrue(all(v == "pure" for v in O.hybrid_split("S8", parts, True).values))
        r = O.run_on_tier("S6", [{"name": "a", "layer": 5, "cuda": lambda: "c", "pure": lambda: "p"}], True); self.assertEqual(r.results, {"a": "p"})
    def test_unlock_server_refuses_cheats_and_fails_closed(self):
        srv = tiers.UnlockServer("s"); tok = srv.issue("joe", "S7", 2e12)
        self.assertTrue(tiers.verify_unlock("S7", tok, srv, "joe")); self.assertTrue(tiers.verify_unlock("S5", tok, srv))
        self.assertFalse(tiers.verify_unlock("S8", tok, srv)); self.assertFalse(tiers.verify_unlock("S7", tok, srv, "eve"))
        self.assertFalse(tiers.verify_unlock("S7", tok[:-1] + ("0" if tok[-1] != "0" else "1"), srv))             # edited
        self.assertFalse(tiers.verify_unlock("S7", tok.replace("|7|", "|10|"), srv))                                # forged tier
        self.assertFalse(tiers.verify_unlock("S7", tok, srv, now=3e12))                                             # expired
        self.assertFalse(tiers.verify_unlock("S7", tok, tiers.UnlockServer("other")))                               # not issued by these servers
        srv.revoke(tok); self.assertFalse(tiers.verify_unlock("S7", tok, srv))
        t2 = srv.issue("joe", "S7", 2e12); srv.up = False; self.assertFalse(tiers.verify_unlock("S7", t2, srv))     # servers unreachable
        self.assertTrue(tiers.verify_unlock("S2")); self.assertFalse(tiers.verify_unlock("S4"))
        with self.assertRaises(TodoDesign): tiers.price_for("S7")
    def test_pure_backend_exact_and_bounces_faults(self):
        from fractions import Fraction
        p, c = backend.PureBackend, backend.CpuStandIn
        x = np.float32([1e8, 1, -1e8, 1] * 50); exact = Fraction(100)
        self.assertEqual(float(p.sum_sequential(x)), 100.0); self.assertEqual(p.exact_sum(x), exact)               # vendor order loses it: 1.0
        self.assertEqual(float(c.sum_sequential(x)), 1.0)
        self.assertEqual(float(p.sum_pairwise(x)), float(p.sum_sequential(x)))
        self.assertEqual(float(p.mul(np.float32(0.1), np.float32(3))), float(R.round_half_even_f32(Fraction(float(np.float32(0.1))) * 3)))
        for k in ("speed", "accuracy", "encryption", "safety", "privacy", "hack_break_proof"):
            with self.assertRaises(ValueError): p.add(1, 2, faults=(k,))
    def test_every_layer_runs_all_checks_tailored_per_task(self):
        from swstack import layers as L
        for task in tuple(L.FILTER_ORDER_BY_TASK) + ("unknown_task", None):
            ch = L.chain_for_task(task) if task else L.all_checks_chain
            self.assertEqual(len(ch.filters), 6)                                   # all six layers, the priority order
            for k in L.NAMED_FILTERS:
                ok, layer = ch.run({"faults": (k,)}, "both"); self.assertFalse(ok)
            self.assertEqual(ch.run({"faults":}, "both"), (True, None))
        clean = L.all_checks_chain; clean.run({"faults":}, "down"); paired = L.chain_for_task("add", every_layer=False); paired.run({"faults":}, "down")
        self.assertGreater(clean.overhead, paired.overhead)                       # measured cost of running every check in every layer
        self.assertEqual(L.all_checks_chain.filters[0].layer, L.Layer.RUNTIME_DRIVER)
    def test_run_class_convert_and_unknown(self):
        from swstack.memory import run_class, JumpBounced, jump_line
        self.assertEqual(run_class("convert", float("nan")).kind, "nonnumber")
        self.assertEqual(run_class("wibble", 1, 2).name, "wibble")
        with self.assertRaises(JumpBounced): jump_line("sideways")

class TestPersistedLearning(unittest.TestCase):
    """: the observers' learning carries over between runs."""
    def setUp(self):
        import tempfile
        self.d = tempfile.mkdtemp
    def tearDown(self):
        import shutil
        shutil.rmtree(self.d, ignore_errors=True)
    def test_state_roundtrip_and_sub_observers(self):
        from swstack import learning as LN
        from swstack.memory import BrainPool
        pool = BrainPool; pool.set_mains(2)
        for _ in range(30): pool.pull
        pool.observer.observe("id5"); pool.observer.feed(pool); pool.sync_subs
        st = LN.LearnedStore(os.path.join(self.d, "s.json")); st.save(LN.capture(pool, runs=1))
        p2 = BrainPool; p2.set_mains(2); loaded, status = st.load; self.assertEqual(status, "ok")
        info = LN.restore(p2, loaded)
        self.assertEqual(p2.observer.counts, pool.observer.counts); self.assertEqual(p2.learned, pool.learned)
        self.assertEqual(info["subs_restored"], 1); self.assertEqual(p2.subs[2].counts, pool.subs[2].counts)
        p3 = BrainPool; p3.set_mains(3); info = LN.restore(p3, loaded)                    # the third brain is main now: its un-fed counts are merged, nothing is lost
        self.assertGreaterEqual(sum(p3.observer.counts.values), sum(pool.observer.counts.values))
    def test_refuses_edited_corrupt_wrong_key_and_hostile_files(self):
        from swstack import learning as LN
        path = os.path.join(self.d, "s.json"); st = LN.LearnedStore(path, key="k1"); st.save({"observer": {"counts": {"id1": 3}, "fed": {}}, "brains": {"learned": {}}})
        self.assertEqual(st.load[1], "ok")
        self.assertTrue(LN.LearnedStore(path, key="k2").load[1].startswith("refused"))           # wrong key
        txt = open(path).read; open(path, "w").write(txt.replace("3", "9", 1)); self.assertTrue(LN.LearnedStore(path, key="k1").load[1].startswith("refused"))
        open(path, "w").write("{not json"); self.assertTrue(LN.LearnedStore(path, key="k1").load[1].startswith("refused"))
        open(path, "w").write("x" * (LN.MAX_BYTES + 1)); self.assertIn("too large", LN.LearnedStore(path).load[1])
        os.remove(path); self.assertTrue(LN.LearnedStore(path).load[1].startswith("fresh"))
        from swstack.memory import ObserverBrain
        with self.assertRaises(ValueError): ObserverBrain.import_state({"counts": {"a": -1}})
        with self.assertRaises(ValueError): ObserverBrain.import_state({"counts": {"a": 1}, "fed": {"a": 2}})
        with self.assertRaises(ValueError): LN.LearnedStore(path, key=b"")
    def test_previous_copy_survives_a_bad_latest(self):
        from swstack import learning as LN
        path = os.path.join(self.d, "s.json"); st = LN.LearnedStore(path)
        st.save({"observer": {"counts": {"id1": 1}, "fed": {}}, "brains": {"learned": {}}}); st.save({"observer": {"counts": {"id1": 2}, "fed": {}}, "brains": {"learned": {}}})
        open(path, "w").write("garbage"); loaded, status = st.load; self.assertIn("previous copy", status); self.assertEqual(loaded["observer"]["counts"]["id1"], 1)
    def test_learning_runs_help_in_all_cases_and_never_hurt_results(self):
        from swstack import learning as LN
        for case in CASES:
            st = LN.LearnedStore(os.path.join(self.d, f"{case}.json"))
            cold = LN.learning_run(LN.LearnedStore(os.path.join(self.d, "none.json")), case, 100, learn=False)
            first = LN.learning_run(st, case, 1); self.assertTrue(first["status"].startswith("fresh")); self.assertEqual(first["prewarmed"], 0)
            warm = LN.learning_run(LN.LearnedStore(os.path.join(self.d, f"{case}.json")), case, 100)
            self.assertEqual(warm["status"], "ok"); self.assertGreater(warm["prewarmed"], 0)
            self.assertLess(warm["hops"], cold["hops"]); self.assertLess(warm["long"], cold["long"])           # power proxy and long-path use fall
            self.assertLessEqual(warm["failed_lookups"], cold["failed_lookups"] + 1)                         # never silently worse results
            self.assertEqual(warm["runs_saved"], 2)
    def test_learning_off_saves_nothing_and_prewarm_is_safe(self):
        from swstack import learning as LN
        p = os.path.join(self.d, "off.json"); LN.learning_run(LN.LearnedStore(p), "best", 1, learn=False); self.assertFalse(os.path.exists(p))
        from swstack.memory import BrainPool
        pool = BrainPool; pool.learned = {"id3": 9, "id999999": 5, "idx": 2, "id0": 4, "other": 3}
        t = P.Translator(fixture_registry(10), mode="direct"); self.assertEqual(t.prewarm(pool), 1)            # only ids inside the registry
        t2 = P.Translator(fixture_registry(10), mode="direct", short_n=4) if "short_n" in P.Translator.__init__.__code__.co_varnames else None
        if t2 is not None: self.assertEqual(t2.prewarm(pool), 0)                                              # fixed short table: nothing to carry


if __name__ == "__main__":
    unittest.main


class TestVendorRoundedSplit(unittest.TestCase):
    """: literal LCD split, padding = vendor-side rounding, the side keeps the whole difference. Both pad extents exact."""
    def test_roundtrip_and_fit(self):
        import random
        from swstack.translator import overflow as O
        rnd = random.Random(1083)
        for v, sl in ((64, 16), (100, 16), (48, 18), (1000, 24), (1_000_001, 7), (999_983, 16), (13, 16)):
            for mode in (O.PAD_TO_LCM, O.PAD_TO_SLOT):
                for b in ((1 << v) - 1, 1 << (v - 1), rnd.getrandbits(v) | (1 << (v - 1))):
                    vr = O.vendor_round_split(b, sl, mode)
                    self.assertTrue(vr.plan.fits)
                    self.assertTrue(all(0 <= p < (1 << vr.plan.chunk_width) for p in vr.vendor_parts))
                    self.assertEqual(O.vendor_rounded_rebuild(vr), b)
    def test_overhead_numbers(self):
        from swstack.translator import overflow as O
        b = 1 << 99
        self.assertEqual(O.vendor_round_split(b, 16, O.PAD_TO_LCM).kept_difference, 300)     # 100 into 16: LCM 400
        self.assertEqual(O.vendor_round_split(b, 16, O.PAD_TO_SLOT).kept_difference, 12)
        self.assertEqual(O.vendor_round_split(1 << 63, 16).kept_difference, 0)
    def test_card2_is_closed_slot_width(self):
        from fractions import Fraction as Fr
        from swstack.translator import overflow as O
        g = O.grow_to_bit_size(Fr(3, 2 ** 80), 16)
        self.assertEqual(g.rebuild, Fr(3, 2 ** 80))


class TestHybridFilterOrder(unittest.TestCase):
    """: one fixed order where it applies better, tailored orders for the other task types; catch stays 100% both ways."""
    def test_table_is_hybrid(self):
        from swstack import layers as L
        vals = list(L.FILTER_ORDER_BY_TASK.values)
        self.assertTrue(any(v is None for v in vals) and any(v is not None for v in vals))
        for v in vals:
            if v is not None:
                self.assertEqual(sorted(v), sorted(L.NAMED_FILTERS))
    def test_every_task_chain_catches_everything_both_ways(self):
        from swstack import layers as L
        for task in list(L.FILTER_ORDER_BY_TASK) + ["unknown"]:
            for kind in L.NAMED_FILTERS:
                for d in ("down", "up", "both"):
                    ok, layer = L.chain_for_task(task).run({"faults": (kind,)}, d)
                    self.assertFalse(ok, (task, kind, d))
            self.assertTrue(L.chain_for_task(task).run({"faults":}, "both")[0])

class TestCompareNonNumbers(unittest.TestCase):
    """Card 4 (, ): round and return / pass on as the code / pass on to apps; hybrid per operand kind."""
    def test_hybrid_table(self):
        from swstack import memory as M
        from swstack.translator.overflow import nonnumber
        from fractions import Fraction as Fr
        self.assertEqual(M.compare_rounded(float("nan"), 1), "unordered")
        self.assertEqual(M.compare_threeway(nonnumber("divide by zero"), 1), "unordered")
        self.assertEqual(M.compare_threeway(nonnumber("too big"), 1), "his_code")
        self.assertEqual(M.compare_threeway(nonnumber("+infinity"), 5), "higher")
        self.assertEqual(M.compare_threeway(Fr(10) ** 40, Fr(10) ** 45), "equal")      # both round to infinity in the vendor format
        self.assertEqual(M.compare_threeway(Fr(10) ** 40, 5), "higher")
        self.assertEqual(M.compare_threeway(1, 2), "lower")
        self.assertEqual(M.compare_pass_code(1, 2), "his_code"); self.assertEqual(M.compare_pass_apps(1, 2), "to_apps")
    def test_jump_has_spots_for_nonnumber_results(self):
        from swstack import memory as M
        for res in M.COMPARE_NONNUMBER_RESULTS:
            self.assertEqual(M.jump_line(res, brains=M.BrainPool)["result"], res)

class TestTempClouds(unittest.TestCase):
    """: temp clouds: on demand, expire or wiped after use; same isolation, sealing and tier rules."""
    def test_owner_only_and_ciphertext_only(self):
        from swstack.memory import CloudBank, CloudDenied
        b = CloudBank; t = b.open_temp("personal", "ann")
        b.store("temp", t, 1, b"secret-ann", as_owner=("personal", "ann"))
        self.assertEqual(b.load("temp", t, 1, as_owner=("personal", "ann")), b"secret-ann")
        for who in (("personal", "bob"), ("buyer", "ann"), None):
            with self.assertRaises(CloudDenied): b.load("temp", t, 1, as_owner=who)
        self.assertNotIn(b"secret-ann", b._stores["temp"][f"temp:{t}"][1])
    def test_expiry_and_wipe_leave_nothing(self):
        from swstack.memory import CloudBank, CloudDenied
        b = CloudBank; ow = ("personal", "ann")
        t1 = b.open_temp(*ow, ttl=2); t2 = b.open_temp(*ow, uses=1); t3 = b.open_temp(*ow)
        for t in (t1, t2, t3): b.store("temp", t, 0, b"x", as_owner=ow)
        b.load("temp", t2, 0, as_owner=ow)            # wiped after use
        b.close_temp(t3)
        self.assertEqual(b.tick(2), 1)
        for t in (t1, t2, t3):
            self.assertEqual(b.temp_leftovers(t), 0)
            with self.assertRaises(CloudDenied): b.load("temp", t, 0, as_owner=ow)
        self.assertEqual(len(b._temps), 0)
    def test_tier_and_region_rules_still_apply(self):
        from swstack.memory import CloudBank, CloudDenied
        b = CloudBank
        with self.assertRaises(CloudDenied): b.open_temp("buyer", "x", tid="S10", region="DE")
        with self.assertRaises(CloudDenied): b.open_temp("third_party", "org", tid="S9", region="DE", line="Military")
        with self.assertRaises(CloudDenied): b.open_temp("temp", "x")
    def test_memory_temp_keeps_no_local_copy(self):
        from swstack.memory import CloudBank, CloudDenied, Memory
        b = CloudBank; ow = ("personal", "ann"); t = b.open_temp(*ow, ttl=1)
        m = Memory(bank=b, kind="temp", tenant=t, owner=ow); m.store(0, b"q"); self.assertEqual(m.load(0), b"q"); self.assertEqual(m.local, {})
        b.tick(1)
        with self.assertRaises(CloudDenied): m.load(0)


class TestNonNumberCombos(unittest.TestCase):
    """: '' - single codes and combos for the not-a-number word."""
    def test_all_candidates_round_trip(self):
        from swstack.translator import nonnum as N
        specs = list(N.all_specs(3)); self.assertEqual(len(specs), 129)
        for s in specs:
            c = N.NonNumberCode(s, 8)
            for k in range(1, 9):
                self.assertEqual(c.decode(c.encode(k)), k); self.assertEqual(c.decode_lanes(c.lanes(k)), k)
    def test_disagreeing_lanes_are_an_error_not_a_guess(self):
        from swstack.translator import nonnum as N
        c = N.NonNumberCode("prime+dots", 8)
        with self.assertRaises(C.DecodeError): c.decode_lanes((c.lanes(3)[0], c.lanes(4)[1]))
    def test_colour_code(self):
        from swstack.translator import nonnum as N
        c = N.ColourCode(8); self.assertEqual([c.decode(c.encode(k)) for k in range(1, 9)], list(range(1, 9)))
        with self.assertRaises(C.DecodeError): c.decode("pink")
    def test_unknown_or_repeated_code_refused(self):
        from swstack.translator import nonnum as N
        with self.assertRaises(ValueError): N.NonNumberCode("prime+prime", 8)
        with self.assertRaises(ValueError): N.NonNumberCode("emoji", 8)
    def test_winner_is_default_and_div0_uses_it(self):
        from swstack.translator import overflow as O
        res = json.load(open(os.path.join(os.path.dirname(__file__), "..", "..", "09-new-ideas", "fresh-sim-2026-11-16", "work-final-2026-11-18", "nonnum__check.json")))
        self.assertEqual(res["winner"], O.NONNUMBER_CODE)
        r = O.div_by_zero(7); self.assertEqual((r.kind, r.code), ("divide by zero", O.NONNUMBER_CODE))
    def test_combo_word_in_not_a_number(self):
        from swstack.translator import overflow as O
        r = O.nonnumber("invalid", "prime+tally"); self.assertEqual(r.code, "prime+tally"); self.assertIn("/", r.word)
    def test_single_flip_detection_beats_plain_binary(self):
        from swstack.translator import nonnum as N
        def silent(spec):
            c = N.NonNumberCode(spec, 8); bad = tot = 0
            for k in range(1, 9):
                lanes = [list(l) for l in c.lanes(k)]
                for li, l in enumerate(lanes):
                    for i in range(len(l)):
                        l[i] ^= 1
                        try: bad += c.decode_lanes(tuple(tuple(x) for x in lanes)) != k
                        except C.DecodeError: pass
                        l[i] ^= 1; tot += 1
            return bad / tot
        self.assertEqual(silent("dots"), 0.0); self.assertEqual(silent("binary"), 1.0)


class TestMeshGroups(unittest.TestCase):
    """: a group of t keys passes when every key closes with at least one other key of the group."""
    def test_three_of_four_with_complement_rule(self):
        base = [7, 9, 11]
        ks = [D.make_key("a", base)] + [D.make_key(f"c{i}", [255 - b for b in base]) for i in range(3)]
        self.assertTrue(D.open_session(ks).session_ok)
    def test_stranger_pair_cannot_pass_with_one_good_key(self):
        base = [7, 9, 11]
        ks = [D.make_key("a", base), D.make_key("x", [1, 2, 3]), D.make_key("y", [1, 2, 3]), D.make_key("z", [4, 4, 4])]
        with self.assertRaises(D.DmzDenied): D.open_session(ks)
    def test_single_key_has_no_mesh_and_is_refused_by_default(self):
        with self.assertRaises(ValueError): D.open_session([D.make_key("a", [1])])
    def test_check_file_matches_policy(self):
        res = json.load(open(os.path.join(os.path.dirname(__file__), "..", "..", "09-new-ideas", "fresh-sim-2026-11-16", "work-final-2026-11-18", "mesh__check.json")))
        for prof, rows in res["profiles"].items:
            pol = D.MeshKeyPolicy(prof)
            for cs, r in rows.items: self.assertEqual(pol.choose(r["pc"]), r["pick"])
            self.assertTrue(all(r["floor"] == pol.floor for r in rows.values))


class TestRefinementHardening(unittest.TestCase):
    """Refinement pass (): behaviour of the settled design unchanged; damaged or hostile inputs are refused, never read as another value."""
    def test_slots_must_be_zero_or_one_all_codes(self):
        for n in (300, 2000, 20000):                                              # best / middle / worst list sizes
            for cb in C.all_codebooks(n):
                good = cb.slots(2)
                for bad in (2, -1, 0.5, 255):
                    broken = list(good); broken[0] = bad
                    with self.assertRaises(C.DecodeError, msg=(cb.name, bad)): cb.from_slots(broken)
    def test_prime_decode_refuses_hostile_words_without_growing_the_table(self):
        import time
        cb = C.CodeBook("prime", 2000); C.nth_prime(2001); cb.decode(str(C.nth_prime(2000))); before = len(C._PR); t0 = time.time
        for w in ("9" * 40, "1", "0", "-7", str(C.nth_prime(2001)), "abc", ""):
            with self.assertRaises(C.DecodeError): cb.decode(w)
        with self.assertRaises(C.DecodeError): cb.from_slots((1,) * 400)
        self.assertLess(time.time - t0, 2.0); self.assertEqual(len(C._PR), before)
        self.assertEqual(cb.decode(str(C.nth_prime(2000))), 2000)
    def test_unary_codes_fast_path_equals_word_path(self):
        for name in ("tally", "dots"):
            cb = C.CodeBook(name, 400)
            for k in (1, 2, 4, 5, 6, 9, 10, 11, 123, 400):
                s = cb.slots(k); self.assertEqual(cb.from_slots(s), k); self.assertEqual(cb.from_slots(s), cb.decode(cb.encode(k)))
                self.assertEqual(s, tuple(1 if c in "|." else 0 for c in cb.encode(k)))
            for bad in (, (0,), (1,), (1, 1, 0, 1, 0), (1,) * 401 + (0,), (0, 1, 0)):
                with self.assertRaises(C.DecodeError): cb.from_slots(bad)
    def test_domino_and_mahjong_fast_paths_match_the_plain_rules(self):
        rnd = random.Random(7)
        for L in (0, 1, 8, 9, 10, 27, 64, 400, 4000):                              # best .. worst word lengths
            for _ in range(20):
                sl = [rnd.randrange(2) for _ in range(L)]
                t = CK.domino_tiles(sl); self.assertTrue(CK.domino_check(sl, t))
                self.assertEqual(t[0][0], 0); self.assertTrue(all(t[i][0] == t[i - 1][1] for i in range(1, len(t))))
                til = CK._tiles3(sl); plain = tuple((-(sum(til[i:i + 3]))) % 9 for i in range(0, len(til), 3))
                self.assertEqual(CK.mahjong_completion(sl), plain)
                if L:
                    j = rnd.randrange(L); dam = list(sl); dam[j] ^= 1
                    self.assertFalse(CK.domino_check(dam, t)); self.assertFalse(CK.mahjong_check(dam, plain))
    def test_domino_digits_chunked_equals_plain_division(self):
        def plain(n, base):
            out = []
            while n:
                n, r = divmod(n, base); out.append(r)
            return out[::-1] or [0]
        rnd = random.Random(3)
        for _ in range(300):
            n = rnd.getrandbits(rnd.randrange(0, 2500))
            for b in (7, 9, 2): self.assertEqual(CK._digits(n, b), plain(n, b))
        for n in (0, 1, 6, 7, 7 ** 20 - 1, 7 ** 20, 7 ** 40): self.assertEqual(CK._digits(n, 7), plain(n, 7))
    def test_float32_rounding_never_clamps_silently(self):
        mx = Fraction(float(np.finfo(np.float32).max))
        self.assertEqual(R.round_half_even_f32(mx), np.finfo(np.float32).max)
        self.assertEqual(R.round_half_even_f32(mx + 1), np.finfo(np.float32).max)             # inside the rounding band: still the largest value
        for big in (Fraction(2) ** 128 - Fraction(2) ** 103, Fraction(2) ** 200, Fraction(10) ** 400, -Fraction(2) ** 128):
            with self.assertRaises(OverflowError): R.round_half_even_f32(big)
        import warnings
        with warnings.catch_warnings:
            warnings.simplefilter("error"); R.round_half_even_f32(mx)
    def test_dmz_key_and_code_hardening(self):
        for bad in ([], [256], [-1], ["x"]):
            with self.assertRaises((ValueError, TypeError)): D.make_key("a", bad)
        with self.assertRaises(ValueError): D.make_key("a", [1], secret=b"short")
        a = D.make_key("a", [7, 9]); d = D.Dmz; d.register_lock(a)
        self.assertEqual(d.enter(a, presented_codes=[None, 5]), 0)                           # malformed codes: refused, no crash
        self.assertEqual(d.enter(a), 2)
    def test_sealed_link_hardening_and_format(self):
        from swstack.translator import shadows as SH
        L = SH.SealedLink(b"k" * 32)
        for n in (0, 1, 31, 32, 33, 5000):
            data = bytes(range(256)) * (n // 256) + bytes(range(n % 256)); self.assertEqual(L.open_(L.seal(data)), data)
        blob = L.seal(b"secret")
        for bad in (b"", b"x" * 27, blob[:-1], blob[:12] + bytes([blob[12] ^ 1]) + blob[13:]):
            with self.assertRaises(SH.LinkDenied): L.open_(bad)
        with self.assertRaises(SH.LinkDenied): L.open_(blob, key=b"")                          # an empty key must not fall back to the link's own key
        with self.assertRaises(SH.LinkDenied): L.open_(blob, key=b"z" * 32)
        with self.assertRaises(ValueError): SH.SealedLink(b"short")
        self.assertEqual(SH.SealedLink(b"k" * 32).open_(blob), b"secret")
    def test_vendor_rebuild_all_modes_all_sizes(self):
        sys_digits = __import__("sys").set_int_max_str_digits; sys_digits(0)
        from swstack.translator import overflow as O
        rnd = random.Random(11)
        for bits_n in (1, 7, 24, 25, 1001, 20001):                                           # best .. worst value sizes
            v = rnd.getrandbits(bits_n) | 1
            for slot in (8, 24, 53):
                for mode in (O.PAD_SLOT_SPREAD, O.PAD_SLOT_ONE, O.PAD_AUTO):
                    self.assertEqual(O.vendor_rounded_rebuild(O.vendor_round_split(v, slot, mode)), v, (bits_n, slot, mode))


# ---  weekly Syldrun pass (Thu Nov 26 2026): the #302 ask-first / #1048 self-diag / #305+#1 interlocks ---
# Sources:  Page B, , -, . Nothing here opens sealed translator internals.

class TestAskFirstGate(unittest.TestCase):
    """ / #302: always asks before and/or makes all undoable; same for critical areas and, if possible, the CUDA side."""
    def test_refuses_without_approval(self):
        from swstack.askfirst import AskFirstGate, NotApproved
        g = AskFirstGate
        self.assertFalse(g.apply("secure", "a", 1, approved=False))
        self.assertIsNone(g.get("secure", "a"))
        self.assertEqual(g.blocked, 1)
        self.assertEqual(g.applied, 0)
        self.assertEqual(g.unapproved_applied, 0)
        with self.assertRaises(NotApproved):
            g.force_apply("secure", "a", 1)
        self.assertIsNone(g.get("secure", "a"))
        self.assertEqual(g.unapproved_applied, 0)

    def test_full_undo_restores_start(self):
        from swstack.askfirst import AskFirstGate
        g = AskFirstGate
        h0 = g.snapshot
        g.apply("secure", "a", 5, approved=g.approver.approve("secure", "a", 5))
        g.apply("critical", "b", 9, approved=g.approver.approve("critical", "b", 9))
        g.apply("secure", "a", 7, approved=g.approver.approve("secure", "a", 7))
        self.assertEqual(g.get("secure", "a"), 7)
        self.assertNotEqual(g.snapshot, h0)
        g.undo_all
        self.assertEqual(g.snapshot, h0)
        self.assertIsNone(g.get("secure", "a"))

    def test_cuda_side_is_same_gate_logic_only(self):
        from swstack.askfirst import AskFirstGate
        g = AskFirstGate
        h0 = g.snapshot
        self.assertFalse(g.apply("cuda-side", "slot", "change", approved=False))
        self.assertTrue(g.apply("cuda-side", "slot", "change", approved=g.approver.approve("cuda-side", "slot", "change")))
        self.assertEqual(g.get("cuda-side", "slot"), "change")
        g.undo_all
        self.assertEqual(g.snapshot, h0)

    def test_random_trials_worst_middle_best_seeds(self):
        from swstack.askfirst import gate_undo_trial
        # three seeds, same trial count as  O2+O3
        for seed, case in ((7, "mid-seed"), (1, "alt-a"), (99, "alt-b")):
            r = gate_undo_trial(trials=2000, seed=seed)
            with self.subTest(case=case, seed=seed):
                self.assertEqual(r["trials"], 2000)
                self.assertEqual(r["unapproved_applied"], 0)
                self.assertTrue(r["full_undo_restores_start"])
                self.assertEqual(r["applied_with_approval"] + r["blocked_without_approval"], 2000)
                self.assertEqual(r["result"], "PASS")


    def test_t2956u_bare_true_and_forged_and_reused_tokens_refused(self):
        """picked #17 (): a caller-passed True, a token for another action, a token from another approver,
        and a reused token are all refused."""
        from swstack.askfirst import AskFirstGate, Approver
        g = AskFirstGate
        self.assertFalse(g.apply("secure", "k", 1, approved=True))
        tok_other = g.approver.approve("secure", "k", 2)
        self.assertFalse(g.apply("secure", "k", 1, approved=tok_other))
        self.assertFalse(g.apply("secure", "k", 1, approved=Approver.approve("secure", "k", 1)))
        tok = g.approver.approve("secure", "k", 1)
        self.assertTrue(g.apply("secure", "k", 1, approved=tok))
        self.assertFalse(g.apply("secure", "k", 1, approved=tok))
        self.assertEqual(g.unapproved_applied, 0)

    def test_t2956u_tiers_irreversible_always_ask_and_not_faked_undoable(self):
        """picked #18 (): irreversible always asks, even in a non-critical area; reversible non-critical
        runs undoable without asking; undo never claims to restore irreversible actions."""
        from swstack.askfirst import AskFirstGate
        g = AskFirstGate
        self.assertFalse(g.apply("shop", "send", "msg", approved=None, irreversible=True))
        self.assertTrue(g.apply("shop", "fan", 3))           # reversible, non-critical: auto, undoable
        self.assertEqual(g.auto_undoable, 1)
        tok = g.approver.approve("shop", "send", "msg", irreversible=True)
        self.assertTrue(g.apply("shop", "send", "msg", approved=tok, irreversible=True))
        self.assertEqual(g.irreversible_applied, 1)
        g.undo_all
        self.assertIsNone(g.get("shop", "fan"))
        self.assertEqual(g.get("shop", "send"), "msg")       # honest: an irreversible action stays done


class TestSelfDiag(unittest.TestCase):
    """#1048 / #133 / S2: reproduce first in a replica; baseline, candidate, control. Fault library OPEN; no invented rates."""
    @staticmethod
    def _faulty_add(x):
        a, b = x
        return a - b  # stand-in fault (A)

    @staticmethod
    def _fixed_add(x):
        a, b = x
        return a + b

    @staticmethod
    def _broken_fix(x):
        return "broken"

    @staticmethod
    def _control_mul(x):
        a, b = x
        return a * b

    def test_must_reproduce_before_fix(self):
        from swstack.selfdiag import SelfDiag, NeedReproduceFirst
        d = SelfDiag
        with self.assertRaises(NeedReproduceFirst):
            d.try_fix(None, self._fixed_add, self._control_mul, (2, 3), 6)

    def test_no_fault_seen_is_not_accepted(self):
        from swstack.selfdiag import SelfDiag
        d = SelfDiag
        # already-correct function: reproduce should not claim a fault
        base = d.reproduce(self._fixed_add, (2, 3), expected=5)
        self.assertFalse(base.reproduced)
        r = d.try_fix(base, self._fixed_add, self._control_mul, (2, 3), 6)
        self.assertFalse(r["accepted"])
        self.assertEqual(r["fault_library"], "OPEN")
        self.assertEqual(r["rates"], "needs_sim")

    def test_fix_accepted_only_if_fault_gone_and_control_holds(self):
        from swstack.selfdiag import SelfDiag
        d = SelfDiag
        base = d.reproduce(self._faulty_add, (2, 3), expected=5)
        self.assertTrue(base.reproduced)
        self.assertEqual(base.output, -1)
        good = d.try_fix(base, self._fixed_add, self._control_mul, (2, 3), 6)
        self.assertTrue(good["after_ok"] and good["control_ok"] and good["accepted"])
        self.assertEqual(good["rates"], "needs_sim")
        bad = d.try_fix(base, self._broken_fix, self._control_mul, (2, 3), 6)
        self.assertFalse(bad["accepted"])
        self.assertFalse(bad["after_ok"])

    def test_rejects_candidate_that_breaks_control(self):
        from swstack.selfdiag import SelfDiag
        d = SelfDiag
        base = d.reproduce(self._faulty_add, (2, 3), expected=5)
        def candidate_ok_control_broken(x):
            return 5
        def bad_control(x):
            raise RuntimeError("control broke")
        r = d.try_fix(base, candidate_ok_control_broken, bad_control, (2, 3), 6)
        self.assertTrue(r["after_ok"])
        self.assertFalse(r["control_ok"])
        self.assertFalse(r["accepted"])
        self.assertEqual(r["reason"], "control broke")


class TestParkLevelInterlock(unittest.TestCase):
    """ / #305 / #1 PPA-1: split, lift and swap only after park and level; drive only when rejoined."""
    def test_split_swap_refused_until_parked_and_leveled(self):
        from swstack.interlocks import ParkLevelInterlock
        g = ParkLevelInterlock
        self.assertFalse(g.do("split", 4))
        self.assertFalse(g.do("swap"))
        self.assertFalse(g.do("lift"))
        self.assertEqual(g.sections, 1)
        self.assertTrue(g.do("park"))
        self.assertFalse(g.do("split", 4))   # parked but not leveled
        self.assertTrue(g.do("level"))
        self.assertTrue(g.do("split", 4))
        self.assertEqual(g.sections, 4)
        self.assertTrue(g.do("swap"))
        self.assertFalse(g.do("drive"))      # still split
        self.assertEqual(g.sections, 4)
        self.assertTrue(g.do("rejoin"))
        self.assertTrue(g.do("drive"))
        self.assertFalse(g.parked)
        self.assertFalse(g.leveled)
        self.assertEqual(g.violations, 0)
        self.assertTrue(g.invariant_ok)

    def test_level_refused_unless_parked(self):
        from swstack.interlocks import ParkLevelInterlock
        g = ParkLevelInterlock
        self.assertFalse(g.do("level"))
        self.assertFalse(g.leveled)
        self.assertEqual(g.blocked, 1)

    def test_t2956u_lower_before_drive_and_rejoin_needs_park(self):
        """picked #19 (): no drive while raised; rejoin only when parked and leveled."""
        from swstack.interlocks import ParkLevelInterlock
        g = ParkLevelInterlock
        self.assertFalse(g.do("rejoin"))
        for a in ("park", "level", "lift"):
            self.assertTrue(g.do(a))
        self.assertFalse(g.do("drive"))
        self.assertTrue(g.do("lower"))
        self.assertTrue(g.do("drive"))
        self.assertEqual(g.violations, 0)

    def test_random_trials_zero_violations(self):
        from swstack.interlocks import random_interlock_trial
        # same trial count as  HX5; three seeds
        for seed in (3, 1, 99):
            r = random_interlock_trial(trials=5000, seed=seed)
            with self.subTest(seed=seed):
                self.assertEqual(r["trials"], 5000)
                self.assertEqual(r["interlock_violations"], 0)
                self.assertEqual(r["result"], "PASS")


class TestWeeklyAuditsNov29(unittest.TestCase):
    """Weekly pass Sun Nov 29 2026: the trial audits are independent of the code they check (core rule: never lie; honest numbers).
    Reproduced first: a gate with needs_ask always False printed PASS / 0 unapproved; an interlock with _ready always True was caught in only 292 of 5,000 trials."""

    def test_broken_gate_is_caught(self):
        import swstack.askfirst as A
        class Broken(A.AskFirstGate):
            def needs_ask(self, area, irreversible=False):
                return False
        orig = A.AskFirstGate
        try:
            A.AskFirstGate = Broken
            r = A.gate_undo_trial(trials=2000, seed=7)
        finally:
            A.AskFirstGate = orig
        self.assertEqual(r["result"], "FAIL")
        self.assertGreater(r["unapproved_applied"], 0)

    def test_real_gate_multiseed(self):
        from swstack.askfirst import gate_undo_trial
        for seed in (7, 1, 99):
            r = gate_undo_trial(trials=2000, seed=seed)
            with self.subTest(seed=seed):
                self.assertEqual(r["unapproved_applied"], 0)
                self.assertEqual(r["applied_with_approval"], r["applied_total"])
                self.assertTrue(r["full_undo_restores_start"])
                self.assertEqual(r["result"], "PASS")

    def test_broken_interlock_is_caught_every_way(self):
        import swstack.interlocks as I
        class Broken(I.ParkLevelInterlock):
            def _ready(self):
                return True
        orig = I.ParkLevelInterlock
        try:
            I.ParkLevelInterlock = Broken
            r = I.random_interlock_trial(trials=5000, seed=3)
        finally:
            I.ParkLevelInterlock = orig
        self.assertEqual(r["result"], "FAIL")
        self.assertGreater(r["interlock_violations"], 292)


class TestOldNewSelector(unittest.TestCase):
    """: new CUDA can use old, and . All modes kept (, )."""

    def test_mode_must_be_chosen_and_all_modes_exist(self):
        from swstack.failsafe import OldNewSelector
        with self.assertRaises(TypeError):
            OldNewSelector
        with self.assertRaises(ValueError):
            OldNewSelector("auto")
        for m in ("old", "new", "both"):
            s = OldNewSelector(m)
            self.assertEqual(float(s.add(1.5, 2.25)), 3.75)

    def test_switch_at_run_time(self):
        from swstack.failsafe import OldNewSelector
        s = OldNewSelector("old")
        s.add(1, 2); self.assertEqual(s.last["mode"], "old")
        s.set_mode("new"); s.add(1, 2); self.assertEqual(s.last["mode"], "new")
        s.set_mode("both"); s.add(1, 2); self.assertEqual(s.last["mode"], "both")

    def test_both_agree_on_single_ops_random(self):
        from swstack.failsafe import OldNewSelector
        rnd = np.random.default_rng(5)
        a = rnd.standard_normal(400).astype(np.float32) * np.float32(1e3)
        b = rnd.standard_normal(400).astype(np.float32)
        s = OldNewSelector("both", check=True)
        s.add(a, b); s.mul(a, b)
        self.assertEqual(s.refused, 0)
        self.assertTrue(s.last["agree"])

    def test_mismatch_is_never_sent(self):
        from swstack.failsafe import OldNewSelector, ValueMismatch
        s = OldNewSelector("both", check=True)
        s.old.add = lambda x, y: np.float32(999)          # stand-in fault on the old side
        with self.assertRaises(ValueMismatch):
            s.add(1, 2)
        self.assertEqual((s.refused, s.sent), (1, 0))
        s2 = OldNewSelector("both", check=False)          # check off is kept as an option
        s2.old.add = lambda x, y: np.float32(999)
        self.assertEqual(float(s2.add(1, 2)), 3.0)

    def test_sum_order_difference_reported_not_refused(self):
        from swstack.failsafe import OldNewSelector
        s = OldNewSelector("both", prefer="new")
        x = [1e8, 1.0, -1e8, 1.0]
        y = s.sum_sequential(x)
        self.assertEqual(float(y), 2.0)                    # the whole sum rounded once
        self.assertEqual(s.sum_order_differences, 1)       # sequential float32 gives 1.0
        s.prefer = "old"
        self.assertEqual(float(s.sum_sequential(x)), 1.0)


class TestRerouteGroup(unittest.TestCase):
    """: if things fail syldrun could reroute; redundancy is good."""

    def test_reroute_then_safe_stop_never_bad_value(self):
        from swstack.failsafe import RerouteGroup, SafeStop
        g = RerouteGroup({"main": lambda x: x * 2, "spare1": lambda x: x * 2, "spare2": lambda x: x * 2})
        chk = lambda x, y: y == x * 2
        self.assertEqual(g.run(3, chk), 6)
        g.units["main"] = lambda x: x * 2 + 1             # main starts sending wrong values
        self.assertEqual(g.run(3, chk), 6)                 # same input retried on spare1
        self.assertEqual(g.active, "spare1")
        g.units["spare1"] = lambda x: 1 / 0
        self.assertEqual(g.run(4, chk), 8)
        g.units["spare2"] = lambda x: -1
        with self.assertRaises(SafeStop):
            g.run(5, chk)
        self.assertEqual(g.safe_stops, 1)

    def test_reroute_is_undoable(self):
        from swstack.failsafe import RerouteGroup
        g = RerouteGroup({"main": abs, "spare": abs})
        g.mark_failed("main")
        self.assertEqual(g.active, "spare")
        self.assertTrue(g.undo_last)
        self.assertEqual(g.active, "main")
        self.assertTrue(g.healthy["main"])
        self.assertFalse(g.undo_last)

    def test_random_faults_no_bad_value_sent(self):
        from swstack.failsafe import RerouteGroup, SafeStop
        for seed in (2, 1, 99):
            rnd = random.Random(seed); bad = stops = ok = 0
            for _ in range(2000):
                faulty = {u: rnd.random < 0.3 for u in ("main", "s1", "s2")}
                g = RerouteGroup({u: (lambda f: (lambda x: x + (7 if f else 0)))(faulty[u]) for u in faulty})
                try:
                    y = g.run(10, lambda x, y: y == x)
                    bad += int(y != 10); ok += 1
                except SafeStop:
                    stops += 1
            with self.subTest(seed=seed):
                self.assertEqual(bad, 0)
                self.assertEqual(ok + stops, 2000)


class TestTwoPathShutoff(unittest.TestCase):
    """#175 stored-energy trip, #176 two shutoff paths (card  'Yes to all'); default on all printers ()."""

    def test_either_path_stops_and_no_power_trip(self):
        from swstack.failsafe import TwoPathShutoff
        for p in ("A", "B"):
            for power in (True, False):
                s = TwoPathShutoff; self.assertTrue(s.start)
                self.assertTrue(s.trip(p, outside_power=power))
                self.assertFalse(s.running)

    def test_one_broken_path_other_still_stops(self):
        from swstack.failsafe import TwoPathShutoff
        s = TwoPathShutoff; s.start
        s.path_ok["A"] = False
        self.assertFalse(s.trip("A"))
        self.assertTrue(s.trip("B", outside_power=False))
        self.assertFalse(s.running)

    def test_found_fault_stops_and_blocks_restart(self):
        from swstack.failsafe import TwoPathShutoff
        s = TwoPathShutoff; s.start
        s.path_fault("B")
        self.assertFalse(s.running)
        self.assertFalse(s.start)
        s.reset("B")
        self.assertTrue(s.start)

    def test_random_trial_multiseed(self):
        from swstack.failsafe import shutoff_trial
        for seed in (11, 1, 99):
            r = shutoff_trial(5000, seed)
            with self.subTest(seed=seed):
                self.assertEqual(r["missed_stops"], 0)
                self.assertEqual(r["timing"], "needs_sim")


class TestOwnInventoryGate(unittest.TestCase):
    """#240 own-register only; #245 owner verifier plus inventory before arming (adopted )."""

    def test_not_owned_refused_even_with_token(self):
        from swstack.failsafe import OwnInventoryGate
        g = OwnInventoryGate({"rack-1", "node-7"})
        self.assertFalse(g.command("flush", "someone-else"))
        tok = g.owner_token("quarantine", "someone-else")
        self.assertFalse(g.command("quarantine", "someone-else", tok))
        self.assertEqual(g.refused_not_owned, 2)

    def test_arm_needs_owner_token_once(self):
        from swstack.failsafe import OwnInventoryGate
        g = OwnInventoryGate({"rack-1"})
        self.assertFalse(g.command("quarantine", "rack-1"))
        self.assertFalse(g.command("quarantine", "rack-1", True))
        tok = g.owner_token("quarantine", "rack-1")
        self.assertFalse(g.command("black-hole", "rack-1", tok))   # token bound to the exact command
        self.assertTrue(g.command("quarantine", "rack-1", tok))
        self.assertFalse(g.command("quarantine", "rack-1", tok))   # one-time
        self.assertTrue(g.command("bait-drop", "rack-1"))

    def test_random_commands_never_outside(self):
        from swstack.failsafe import OwnInventoryGate
        for seed in (4, 1, 99):
            rnd = random.Random(seed)
            inv = {f"own-{i}" for i in range(10)}
            g = OwnInventoryGate(inv); outside = 0
            for _ in range(3000):
                t = rnd.choice(sorted(inv) + [f"other-{i}" for i in range(10)])
                k = rnd.choice(("bait-drop", "flush", "quarantine", "black-hole"))
                tok = g.owner_token(k, t) if rnd.random < 0.5 else None
                if g.command(k, t, tok) and t not in inv:
                    outside += 1
            with self.subTest(seed=seed):
                self.assertEqual(outside, 0)
