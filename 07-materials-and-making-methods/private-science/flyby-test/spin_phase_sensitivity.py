"""How much would Earth's rotation angle (UT1 / spin phase) or pole orientation have to be wrong
for the rotating geopotential energy transfer to shift by the observed anomaly?"""
import numpy as np, json
import flyby_model as fm
from flyby_model import *
Cnm, Snm = load_gfc('gravity/EGM2008_deg60.gfc', 60)
eff = json.load(open('effects.json'))
OBS = {'GLL1':3.92,'GLL2':-4.6,'NEAR':13.46,'CAS':-2.0,'ROS1':1.80,'MES':0.02,'ROS2':0.0,'ROS3':0.0,'JUNO':0.0}
out = {}
orig = fm.gmst
for n in FLYBYS:
    d = load_vec(f'horizons/{n}_fine.txt'); jd = d[:,0]; jdp = eff[n]['jd_perigee_tdb']
    t = (jd-jdp)*86400; m = np.abs(t)<=WIN; jd, R, t = jd[m], d[m,1:4], t[m]
    vinf = eff[n]['vinf']; vals = {}
    for dth in (-0.01, 0.0, 0.01):  # degrees
        fm.gmst = (lambda dd: (lambda j: orig(j)+np.radians(dd)))(dth)
        U, dUdl = geopot(R, jd, Cnm, Snm, nmin=2, nmax=50)
        vals[dth] = cumint(t, OMEGA*dUdl)[-1]/vinf*1e3
    fm.gmst = orig
    sens = (vals[0.01]-vals[-0.01])/0.02   # mm/s per degree
    need_deg = OBS[n]/sens if OBS[n] else 0.0
    out[n] = dict(dV0=vals[0.0], sens_mm_s_per_deg=sens, angle_error_needed_deg=need_deg,
                  time_error_needed_s=need_deg/360*86164.0905)
    print(n, f"dV={vals[0.0]:.4f} mm/s  sens={sens:.4f} mm/s/deg  needed angle={need_deg:.3f} deg = {out[n]['time_error_needed_s']:.0f} s of UT1")
json.dump(out, open('spin_phase_sensitivity.json','w'), indent=1)
