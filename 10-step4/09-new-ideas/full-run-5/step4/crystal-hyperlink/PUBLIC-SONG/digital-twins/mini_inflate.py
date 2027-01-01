#!/usr/bin/env python3
"""MINI-INFLATE (the term; ANALOG, not cosmology): expanding-then-contracting ring BEC twin.
Verified anchors: Eckel et al. 2018 PRX 8 021021 (NIST ring BEC; t_exp = 23.1 ms; max rim speed ~1.3 c; phonon redshift, hints of Hubble friction, preheating-like cascade);
Viermann et al. 2022 Nature (Heidelberg; s41586-022-05313-9; curved spatial geometries and phonon pair production with Sakharov oscillations).
Model (CHOSEN, linear hydrodynamic phonons): azimuthal mode m, L = (mu/2)(xdot^2 - w^2 x^2), mu = R(t) (Hubble friction Rdot/R), w = m c(t)/R(t), c ~ R^{-2/7} (calibrated to Eckel a^{9/7}).
R0 = 11.3 um, R1 = 46.4 um (Eckel 2018), c0 derived from v_p = 1.3 c; hold 5 ms CHOSEN. Gaussian-state (covariance) evolution, hbar = 1 units; Bogoliubov number n_m = |beta_m|^2.
SPLIT-TIMING inside the sweep: decoherence = full dephasing in the instantaneous adiabatic basis at time t_s (standard QM). Blind schedule + injections (sealed key)."""
import json, os, hashlib, secrets
import numpy as np
from scipy.integrate import solve_ivp
HERE = os.path.dirname(os.path.abspath(__file__)); TR = os.path.join(HERE, "twin-results")
KEYDIR = os.path.abspath(os.path.join(HERE, "../../PRIVATE-LAYER/twin-salt-keys")); KEY = os.path.join(KEYDIR, "MINI-INFLATE-SALT-KEY-.json")
R0, R1, TEXP = 11.3e-6, 46.4e-6, 23.1e-3   # Eckel 2018 Fig.1: R_i 11.3(4) um, R_f 46.4(1.4) um (verified)
C0 = 1.5 * (R1 - R0) / TEXP / 1.3   # c0 DERIVED so that max rim speed = 1.3 c (Eckel 2018, verified)
CEXP = 2.0 / 7.0   # c ~ R^(-2/7) so that w_i/w_f = a^(9/7), Eckel 2018 Fig. 2c expectation that "agrees rather well" with experiment (CALIBRATE-FIRST fix; v1 used R^(-1/2) -> a^1.5, 35% off at a=4.1)
def smooth(s): s = np.clip(s, 0, 1); return s * s * (3 - 2 * s)
def R_of(t, tc=TEXP, hold=5e-3):
    if t < TEXP: return R0 + (R1 - R0) * smooth(t / TEXP)
    if t < TEXP + hold: return R1
    return R1 - (R1 - R0) * smooth((t - TEXP - hold) / tc)
def Rdot(t, tc=TEXP, hold=5e-3, e=1e-7): return (R_of(t + e, tc, hold) - R_of(t - e, tc, hold)) / (2 * e)
def omega(m, t, tc, hold): R = R_of(t, tc, hold); return m * C0 * (R0 / R) ** CEXP / R
def evolve(m, t0, t1, S, tc, hold):
    # fundamental matrix for (x, p), p = mu xdot, mu = R/R0
    def f(t, y):
        mu = R_of(t, tc, hold) / R0; w = omega(m, t, tc, hold); M = y.reshape(2, 2)
        A = np.array([[0, 1 / mu], [-mu * w * w, 0]]); return (A @ M).ravel()
    sol = solve_ivp(f, (t0, t1), np.eye(2).ravel(), rtol=1e-8, atol=1e-12, max_step=(t1 - t0) / 400 + 1e-9); F = sol.y[:, -1].reshape(2, 2)
    return F @ S @ F.T
def scale(m, t, tc, hold): mu = R_of(t, tc, hold) / R0; w = omega(m, t, tc, hold); return np.diag([np.sqrt(mu * w), 1 / np.sqrt(mu * w)])
def nquanta(m, t, S, tc, hold): D = scale(m, t, tc, hold); Sc = D @ S @ D; return 0.5 * (Sc[0, 0] + Sc[1, 1]) - 0.5
def dephase(m, t, S, tc, hold):
    D = scale(m, t, tc, hold); Sc = D @ S @ D; tr = 0.5 * (Sc[0, 0] + Sc[1, 1]); Di = np.linalg.inv(D); return Di @ (tr * np.eye(2)) @ Di
def run(m, tc=TEXP, hold=5e-3, splits=(), cycles=1):
    period = TEXP + hold + tc + 2e-3; D0 = scale(m, 0, tc, hold); S = np.linalg.inv(D0) @ (0.5 * np.eye(2)) @ np.linalg.inv(D0)
    t = 0.0; marks = sorted(splits); out = {}
    for cyc in range(cycles):
        pts = [cyc * period + x for x in [0, TEXP, TEXP + hold, TEXP + hold + tc, period]]
        for a, b in zip(pts[:-1], pts[1:]):
            ss = [s for s in marks if a <= s < b]; cur = a
            for s in ss:
                S = evolve(m, cur - cyc * period, s - cyc * period, S, tc, hold); S = dephase(m, s - cyc * period, S, tc, hold); cur = s
            S = evolve(m, cur - cyc * period, b - cyc * period, S, tc, hold)
            if b == pts[1]: out.setdefault("after_expansion", []).append(nquanta(m, TEXP, S, tc, hold))
        out.setdefault("after_cycle", []).append(nquanta(m, 0.0, S, tc, hold))
    return out
def main():
    modes = [1, 2, 3, 5, 8]; rows = []
    for m in modes:
        w0 = omega(m, 0, TEXP, 5e-3); w1 = omega(m, TEXP, TEXP, 5e-3)
        a = run(m); b = run(m, splits=(TEXP + 2.5e-3,)); fast = run(m, tc=TEXP / 3); fastb = run(m, tc=TEXP / 3, splits=(TEXP + 2.5e-3,))
        rows.append(dict(m=m, freq_redshift_w1_over_w0=float(w1 / w0), n_after_expansion=float(a["after_expansion"][0]), n_after_snapback_no_split=float(a["after_cycle"][0]),
                         n_after_snapback_split_at_turnaround=float(b["after_cycle"][0]), fast_snapback_no_split=float(fast["after_cycle"][0]), fast_snapback_split=float(fastb["after_cycle"][0])))
    vmax = max(Rdot(t) for t in np.linspace(0, TEXP, 400)) / C0
    # HILL-RESET hybrid: 4 expand/contract cycles, with and without a split each turnaround (m=2)
    period = TEXP + 5e-3 + TEXP + 2e-3
    hr = dict(no_split=run(2, cycles=4)["after_cycle"], split_each_turn=run(2, cycles=4, splits=tuple(k * period + TEXP + 2.5e-3 for k in range(4)))["after_cycle"])
    # DENT-SEESAW hybrid: oscillating radius R = R1 (1 + 0.05 sin(2 w t)) parametric drive for m=3 (CHOSEN), quanta after 20 ms
    # blind: split times random in [0, sweep]; measured n (m=2) with 5% readout noise (CHOSEN); anomaly injection = extra +delta quanta at split beyond QM
    rng = np.random.default_rng(20261205)
    tot = TEXP + 5e-3 + TEXP
    def measure(ts, delta, r):
        n = run(2, splits=(ts,))["after_cycle"][0] + delta; return n * (1 + 0.05 * r.standard_normal())
    pred = {}
    grid = np.linspace(0.02 * tot, 0.98 * tot, 25)
    for ts in grid: pred[float(ts)] = run(2, splits=(ts,))["after_cycle"][0]
    def predict(ts): return float(np.interp(ts, grid, [pred[float(g)] for g in grid]))
    split_curve = [dict(t_split_ms=float(g * 1e3), n_final=pred[float(g)]) for g in grid]
    sr = np.random.default_rng(int.from_bytes(secrets.token_bytes(4), "little")); key = []; mocks = []
    nnull = run(2)["after_cycle"][0]
    for i in range(12):
        injd = bool(sr.random() < 0.5); ts = float(sr.uniform(0.05 * tot, 0.95 * tot)); dl = float(sr.uniform(0.3, 0.6)) * max(nnull, 1e-3) if injd else 0.0
        mocks.append(dict(t_split=ts, n_meas=[measure(ts, dl, sr) for _ in range(8)])); key.append(dict(i=i, injected=injd, delta=dl))
    os.makedirs(KEYDIR, exist_ok=True); kb = json.dumps(dict(H14=key)).encode(); open(KEY, "wb").write(kb); os.chmod(KEY, 0o600); hsh = hashlib.sha256(kb).hexdigest(); del key
    open(os.path.join(TR, "MINI-INFLATE-SALT-KEY.sha256"), "w").write(hsh + "\n")
    calls = []
    for mk in mocks:
        p = predict(mk["t_split"]); v = np.array(mk["n_meas"]); z = (v.mean() - p) / (0.05 * p / np.sqrt(len(v))); calls.append(bool(z > 3.09))
    json.dump(dict(rule="mean measured n vs standard-QM prediction for that split time, z > 3.09 (one-sided 0.001, frozen)", calls=calls), open(os.path.join(TR, "mini-inflate-salt-analysis.json"), "w"))
    kb2 = open(KEY, "rb").read(); assert hashlib.sha256(kb2).hexdigest() == hsh; key = json.loads(kb2)["H14"]
    ub = dict(H14=dict(label="MINI-INFLATE: anomalous extra quanta at blind split times (ring-BEC twin)", injected=sum(k["injected"] for k in key), recovered=sum(k["injected"] and c for k, c in zip(key, calls)),
                       false_flags=sum((not k["injected"]) and c for k, c in zip(key, calls)), nulls=sum(not k["injected"] for k in key)), key_sha256=hsh)
    json.dump(ub, open(os.path.join(TR, "mini-inflate-salt-unsealed.json"), "w"), indent=1)
    out = dict(module="MINI-INFLATE (ANALOG; the term)", parameters=dict(R0_um=11.3, R1_um=46.4, c0_mm_s=C0 * 1e3, t_exp_ms=23.1, hold_ms=5, note="R0, R1, t_exp, v_p/c from Eckel 2018 (verified); c0 derived; hold CHOSEN"), calibration=dict(target="Eckel et al. 2018 PRX 8 021021 Fig. 2c: w_i/w_f vs a follows a^(9/7)", twin_ratio_at_a=float(omega(1, 0, TEXP, 5e-3) / omega(1, TEXP, TEXP, 5e-3)), a=R1 / R0, expected=(R1 / R0) ** (9 / 7), status="CALIBRATED (scaling exponent set from the published expectation; amplitude/Hubble-friction not calibrated)"),
               max_rim_speed_over_c0=float(vmax), modes=rows, split_time_curve_m2=split_curve, hill_reset_hybrid_m2=hr, blind=ub,
               reading="Standard QM: dephasing at the turnaround stops the coherent un-doing of pair creation on snap-back; the change is local to the condensate (no remote effect).",
               hybrids=["MINI-INFLATE + HILL-RESET/BOUNCE-CHECK (multi-cycle accumulation)", "MINI-INFLATE + DENT-SEESAW (oscillating ring, parametric) - PENDING run", "MINI-INFLATE + SPLIT-TIMING (blind split schedule)"],
               look_elsewhere=dict(MINI_INFLATE=5 * 2 + 2, note="5 modes x (slow, fast snap-back) + 2 hybrids"))
    json.dump(out, open(os.path.join(TR, "mini_inflate.json"), "w"), indent=1)
    print(json.dumps(dict(vmax=vmax, rows=rows, hr=hr, blind=ub), indent=0))
main()
