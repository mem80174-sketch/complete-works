import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "common"))
import engine_model as E
from scipy.optimize import brentq
E.calibrate()
R = {}
B = E.optimize_engine(); b0 = E.score(B)
HEX = dict(mode="burn", shafts=2, shape="hex")
# coated channels: friction reduction and fouling resistance
for fm in (1.0, 0.95, 0.9, 0.81):
    e = E.optimize_engine(HEX, f_mult=fm)
    R[f"coating_{fm}"] = dict(isp=e["isp_vac"], mass=e["mass"], ddv=E.score(e)-b0)
# radiation leaving as light at wall temperature
R["radiative_share_at_800K"] = 5.67e-8*800**4/B["qmax"]
# liquid metal intermediate loop: extra resistance of a second exchanger
R["liquid_metal_note"] = "a second loop adds a heat exchanger resistance and mass; regenerative fuel cooling has neither"
# superconducting motor for the hybrid feed
for kw in (10, 20, 40):
    ef = E.electric_feed(28.04, 6e6, 713, motor_kWkg=kw)
    R[f"motor_{kw}"] = ef["m_total"]
# magnetic confinement of plasma: pressure of field vs chamber pressure
R["field_pressure_1T_bar"] = 1/(2*4e-7*math.pi)/1e5
R["field_needed_for_330bar_T"] = math.sqrt(2*4e-7*math.pi*33e6)
# phase change store on engine
R["pcm_kg_per_second_at_1MW"] = 1e6/3e5
json.dump(R, open(os.path.join(HERE, "private_results.json"), "w"), indent=1, default=float)
print(json.dumps(R, default=float))
