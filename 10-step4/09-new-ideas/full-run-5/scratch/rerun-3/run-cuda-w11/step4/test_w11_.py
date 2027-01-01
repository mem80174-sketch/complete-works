import json, unittest
W = json.load(open('SIM-W11-.json')); C = json.load(open('COMBINE-W11-.json')); K = json.load(open('SIM-CUBE-.json'))
class T(unittest.TestCase):
    def test_w11_inline(self):
        for k, v in W['tests'].items(): self.assertTrue(v, k)
    def test_cube_inline(self):
        for k, v in K['tests'].items(): self.assertTrue(v, k)
    def test_loops_fixed_point_equal_exhaustive(self):
        for n, L in C['merged_loops'].items(): self.assertTrue(L['loop_equals_exhaustive'], n); self.assertLess(L['rounds'], 29)
    def test_no_skipped_pairs(self):
        self.assertEqual(len(C['skipped']), 0); self.assertEqual(C['n_pairs_scored'], C['n_pairs'])
    def test_knobs_commute(self):
        self.assertEqual(C['noncommuting_nonconflict_pairs'], 0)
    def test_no_accuracy_above_full(self):
        for n, L in C['merged_loops'].items():
            for c in ('worst', 'mid', 'best'): self.assertLessEqual(L['res'][c]['acc'], 40.8 + 1e-9)
    def test_tri_anchor(self):
        t = W['candidates']['PUBLIC TriAttention order-preserving (anchor)']['cases']['mid']
        self.assertAlmostEqual(t['tps'], 563.5, delta=1.0); self.assertAlmostEqual(t['mem_ratio'], 10.7, delta=0.05)
    def test_light_energy_small(self):
        for v in K['light_energy_best'].values(): self.assertLess(v['link_energy_saved_frac'], 0.02)
if __name__ == '__main__': unittest.main(verbosity=1)
