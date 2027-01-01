import unittest,random,json,numpy as np
from physics import *
from tsunami_ctl import Ctl
class Phys(unittest.TestCase):
    def test_energy_conserved_lossless(self):
        for T in (600,1200,3600):
            for reg in ([(20,0,0),(5,0,800),(20,0,0)],[(4000,0,0),(200,0,0)],[(200,0,0),(50,0,3000),(120,0,2000),(20,0,0)]):
                R,Ta,TE,D=tm(reg,T); self.assertAlmostEqual(R*R+TE,1.0,places=9)
    def test_lamb_step(self):
        R,_,_,_=tm([(4000,0,0),(200,0,0)],1200); self.assertAlmostEqual(R,lamb_step(4000,200),places=9)
    def test_zero_reflection_block(self):  # k2*B = pi -> R = 0 (Mei)
        T=1200; h2=10; B=lam(h2,T)/2; R,_,_,_=tm([(20,0,0),(h2,0,B),(20,0,0)],T); self.assertLess(R,1e-9)
    def test_friction_dissipates_not_creates(self):
        for r in (1e-4,1e-3,1e-2):
            R,Ta,TE,D=tm([(20,0,0),(20,r,2000),(20,0,0)],1200); self.assertGreater(D,0); self.assertLessEqual(R*R+TE,1.0)
    def test_green_flux_conserved(self):
        self.assertAlmostEqual(flux(green(0.5,4000,20),20),flux(0.5,4000),places=6)
    def test_harvest_le_dissipated(self):
        R=json.load(open('SIMS--RESULTS.json'))
        for cs,v in R['S3_tsunami_harvest'].items(): self.assertLessEqual(v['captured_MWh_per_event_per_km'],v['incident_mean_MW_per_km']*3*3600)  # never more than incident
    def test_no_over_unity_mhd(self):
        R=json.load(open('SIMS--RESULTS.json'))
        for cs,v in R['S7_MHD_magnetic'].items(): self.assertGreater(v['B1T']['x_ITER_magnet_energy'],100)
    def test_bonds_cost_more_than_wave(self):
        R=json.load(open('SIMS--RESULTS.json'))
        for cs,v in R['S8_ionize_bonds_polarity'].items():
            for k in ('x_tsunami_boil','x_tsunami_electrolysis','x_tsunami_ionize_1pct'): self.assertGreater(float(v[k]),100)
class Control(unittest.TestCase):
    def test_no_raise_without_token(self):
        c=Ctl(); c.sense(True,True,0.1); self.assertFalse(c.act('raise_crest')); self.assertFalse(c.crest_up)
    def test_token_bound_to_action(self):
        c=Ctl(); t=c.gate.issue('raise_crest','A'); self.assertFalse(c.act('close_gate','A',token=t)); self.assertFalse(c.act('raise_crest','A',token=t))  # token spent/wrong
        t2=c.gate.issue('raise_crest','A'); self.assertTrue(c.act('raise_crest','A',token=t2))
    def test_vessel_interlock(self):
        c=Ctl(standing_emergency=True); self.assertFalse(c.act('close_gate',vessel_in_gate=True,official_warning=True))
    def test_standing_rule_only_with_warning(self):
        c=Ctl(standing_emergency=True); self.assertFalse(c.act('raise_crest',official_warning=False)); self.assertTrue(c.act('raise_crest',official_warning=True))
    def test_pto_survival_reversible(self):
        c=Ctl(pto_limit_MN=0.5); c.sense(False,False,0.9); self.assertEqual(c.pto,'survival')
    def test_fuzz(self):
        viol=0
        for seed in (1,3,99):
            rng=random.Random(seed)
            for _ in range(3000):
                c=Ctl(standing_emergency=rng.random()<0.5)
                for _ in range(20):
                    w=rng.random()<0.3; v=rng.random()<0.2; a=rng.choice(['close_gate','raise_crest','dump_store','lower_crest'])
                    tok=c.gate.issue(a,'') if rng.random()<0.2 else None
                    before=c.gate_closed; ok=c.act(a,'',token=tok,vessel_in_gate=v,official_warning=w)
                    if a=='close_gate' and v and ok: viol+=1
                    if a in ('dump_store',) and ok and tok is None: viol+=1
                    if a=='raise_crest' and ok and tok is None and not (c.standing and w): viol+=1
        self.assertEqual(viol,0)
if __name__=='__main__': unittest.main(verbosity=2)
