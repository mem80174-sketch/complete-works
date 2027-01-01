
import sys, math, json
sys.path.insert(0, "/workspace/legal/private-concepts/flipped-hex-airflow-sim-2026-12-12")
import flipped_hex_sim as fs
import numpy as np
from scipy.optimize import brentq

H, HW, ALPHA = 150.0, 50.0, 8.0
BP = fs.profile("bipyramid", HW, ALPHA, H)
CFM = fs.CFM

def solve3(rf, rr, rt, bp=BP):
    """front 92 intake at rf, 3 rear 92 exhaust at rr, top 140 exhaust at rt."""
    def q_branch(size, Kexit, D, r, p_pl):
        Af = math.pi / 4 * (D / 1000.0) ** 2
        kf = Kexit * 0.5 * fs.RHO / Af ** 2
        def f(q):
            k = kf * (fs.K_RECIRC if q < 0 else 1.0)
            return p_pl + fs.fan_dp(size, r, q) - k * q * abs(q)
        return brentq(f, -0.3, 0.3, xtol=1e-13)
    def exhaust(p):
        qt = q_branch(140, fs.K_TOP_GRILLE, 140, rt, p)
        qr = q_branch(92, fs.K_REAR_EXIT, 92, rr, p)
        return qt + 3 * qr, qt, qr
    kchin = fs.K_CHIN * 0.5 * fs.RHO / fs.CHIN_A ** 2
    def q_in(p):
        f = lambda Q: fs.fan_dp(92, rf, Q) - kchin * Q * abs(Q) - fs.shell_losses("bipyramid", bp, Q)["dP"] - fs.fin_dp(Q) - p
        return brentq(f, -0.3, 0.3, xtol=1e-13)
    p = brentq(lambda p: q_in(p) - exhaust(p)[0], -80, 80, xtol=1e-11)
    Qe, qt, qr = exhaust(p)
    Q = q_in(p)
    return dict(Q=Q, Q_top=qt, Q_rear=qr, p_pl=p, dP_chin=kchin*Q*Q, dP_fin=fs.fin_dp(Q), dP_shell=fs.shell_losses("bipyramid", bp, Q)["dP"])

def noise(rf, rr, rt, bp=BP):
    L = [fs.FANS[92]["dba"] + 50 * math.log10(rf)] + [fs.FANS[92]["dba"] + 50 * math.log10(rr)] * 3 + [fs.FANS[140]["dba"] + 50 * math.log10(rt)]
    return 10 * math.log10(sum(10 ** (x / 10) for x in L)) + fs.sep_penalty(bp)

def rt_for_noise(rf, rr, target=30.0):
    rest = 10 ** ((fs.FANS[92]["dba"] + 50 * math.log10(rf)) / 10) + 3 * 10 ** ((fs.FANS[92]["dba"] + 50 * math.log10(rr)) / 10)
    tot = 10 ** (target / 10)
    if tot <= rest: return None
    Lt = 10 * math.log10(tot - rest)
    return 10 ** ((Lt - fs.FANS[140]["dba"]) / 50)

def full(rf, rr, rt):
    s = solve3(rf, rr, rt)
    out = dict(rf=rf, rr=rr, rt=rt, noise=noise(rf, rr, rt), Q_cfm=s["Q"] * CFM, Q_top_cfm=s["Q_top"] * CFM, Q_rear_cfm_each=s["Q_rear"] * CFM,
               p_pl=s["p_pl"], dP_total=s["dP_chin"] + s["dP_fin"] + s["dP_shell"], dP_chin=s["dP_chin"], dP_fin=s["dP_fin"], dP_shell=s["dP_shell"])
    for P in (220.0, 300.0):
        out["dT%d" % P] = fs.thermal("bipyramid", BP, H, s["Q"], P)["dT_junction"]
    return out

if __name__ == "__main__":
    base = full(0.770665369173176, 0.770665369173176, 0.770665369173176)
    print("baseline", {k: round(v, 3) for k, v in base.items()})
    best = None
    rows = []
    for r92 in np.arange(0.30, 1.0001, 0.01):
        rt = rt_for_noise(r92, r92)
        if rt is None or rt < fs.R_MIN or rt > 1.0: continue
        o = full(r92, r92, rt); rows.append(o)
    for o in rows[::5]: print(round(o["rf"],2), round(o["rt"],3), round(o["Q_cfm"],2), round(o["Q_top_cfm"],2), round(o["dT300"],3))
