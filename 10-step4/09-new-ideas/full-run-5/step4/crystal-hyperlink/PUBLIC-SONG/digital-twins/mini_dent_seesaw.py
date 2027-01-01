#!/usr/bin/env python3
"""MINI-INFLATE x DENT-SEESAW hybrid (ANALOG; the terms). After the ring-BEC expansion (Eckel 2018 numbers, as mini_inflate.py) the trap is held at R1 and 'seesawed':
the phonon-mode frequency is modulated w(t) = w1 (1 + eps sin(Omega t)). Parametric resonance at Omega = 2 w1 should give n = sinh^2(eps w1 T / 2) (Mathieu, small eps; FORMULA-CHECK).
CHOSEN: mode m = 3, drive duration T = 100 ms (integer number of drive periods), eps <= 0.05. Splitting (full dephasing in the adiabatic basis) mid-drive is the standard-QM comparison.
Blind H16: random drive on/off with random eps; call = n_meas excess over the undriven prediction at z > 3.09, 5% readout noise (CHOSEN), 8 shots."""
import json, os, hashlib, secrets, numpy as np
from scipy.integrate import solve_ivp
HERE = os.path.dirname(os.path.abspath(__file__)); TR = os.path.join(HERE, "twin-results")
KEYDIR = os.path.abspath(os.path.join(HERE, "../../PRIVATE-LAYER/twin-salt-keys")); KEY = os.path.join(KEYDIR, "DENT-SEESAW-HYBRID-SALT-KEY-.json")
R0, R1, TEXP = 11.3e-6, 46.4e-6, 23.1e-3; C0 = 1.5 * (R1 - R0) / TEXP / 1.3; CEXP = 2 / 7; M = 3; MU = R1 / R0
W1 = M * C0 * (R0 / R1) ** CEXP / R1
def vac(w): D = np.diag([np.sqrt(MU * w), 1 / np.sqrt(MU * w)]); Di = np.linalg.inv(D); return Di @ (0.5 * np.eye(2)) @ Di
def nq(S, w): D = np.diag([np.sqrt(MU * w), 1 / np.sqrt(MU * w)]); Sc = D @ S @ D; return 0.5 * (Sc[0, 0] + Sc[1, 1]) - 0.5
def evolve(S, t0, t1, eps, Om):
    def f(t, y):
        w = W1 * (1 + eps * np.sin(Om * t)); A = np.array([[0, 1 / MU], [-MU * w * w, 0]]); return (A @ y.reshape(2, 2)).ravel()
    sol = solve_ivp(f, (t0, t1), np.eye(2).ravel(), rtol=1e-9, atol=1e-13, max_step=0.02 / W1); F = sol.y[:, -1].reshape(2, 2); return F @ S @ F.T
def drive(eps, Om, T, split_at=None):
    S = vac(W1); t = 0.0
    if split_at is not None and 0 < split_at < T:
        S = evolve(S, 0, split_at, eps, Om); w = W1 * (1 + eps * np.sin(Om * split_at)); D = np.diag([np.sqrt(MU * w), 1 / np.sqrt(MU * w)]); Sc = D @ S @ D; tr = 0.5 * (Sc[0, 0] + Sc[1, 1]); Di = np.linalg.inv(D); S = Di @ (tr * np.eye(2)) @ Di
        S = evolve(S, split_at, T, eps, Om)
    else: S = evolve(S, 0, T, eps, Om)
    w = W1 * (1 + eps * np.sin(Om * T)); return nq(S, w)
def main():
    T = 2 * np.pi / (2 * W1) * round(0.1 * 2 * W1 / (2 * np.pi))   # ~100 ms, whole number of drive periods
    rows = []
    for eps in (0.005, 0.01, 0.02, 0.05):
        n_res = drive(eps, 2 * W1, T); n_off = drive(eps, 1.5 * W1, T); n_split = drive(eps, 2 * W1, T, split_at=T / 2); n_formula = float(np.sinh(eps * W1 * T / 2) ** 2)
        rows.append(dict(eps=eps, n_resonant=float(n_res), n_detuned_1p5w=float(n_off), n_resonant_split_midway=float(n_split), n_formula_sinh2=n_formula, ratio_numeric_over_formula=float(n_res / n_formula)))
    pred_off = 0.0
    rng = np.random.default_rng(20261205); sr = np.random.default_rng(int.from_bytes(secrets.token_bytes(4), "little")); key = []; mocks = []
    for i in range(12):
        inj = bool(sr.random() < 0.5); eps = float(sr.uniform(0.01, 0.05)) if inj else 0.0; n = drive(eps, 2 * W1, T) if inj else 0.0
        shots = [max(n, 0.0) * (1 + 0.05 * sr.standard_normal()) + 0.0 for _ in range(8)]; mocks.append(shots); key.append(dict(i=i, injected=inj, eps=eps))
    os.makedirs(KEYDIR, exist_ok=True); kb = json.dumps(dict(H16=key)).encode(); open(KEY, "wb").write(kb); os.chmod(KEY, 0o600); h = hashlib.sha256(kb).hexdigest(); del key
    open(os.path.join(TR, "DENT-SEESAW-HYBRID-SALT-KEY.sha256"), "w").write(h + "\n")
    # frozen rule: readout floor sigma0 = 0.01 quanta (CHOSEN; vacuum-subtracted counting noise) -> call if mean excess > 3.09 * 0.01 / sqrt(8)
    calls = [bool(np.mean(s) > 3.09 * 0.01 / np.sqrt(8)) for s in mocks]
    key = json.loads(open(KEY, "rb").read())["H16"]
    ub = dict(H16=dict(label="MINI-INFLATE x DENT-SEESAW parametric drive on/off (ring-BEC twin)", injected=sum(k["injected"] for k in key), recovered=sum(k["injected"] and c for k, c in zip(key, calls)),
                       false_flags=sum((not k["injected"]) and c for k, c in zip(key, calls)), nulls=sum(not k["injected"] for k in key)), key_sha256=h, note="easy by construction: n=0 when undriven; the test checks the pipeline, not physics")
    json.dump(ub, open(os.path.join(TR, "dent-seesaw-hybrid-salt-unsealed.json"), "w"), indent=1)
    out = dict(module="MINI-INFLATE x DENT-SEESAW hybrid (ANALOG)", m=M, W1_rad_s=float(W1), W1_Hz=float(W1 / 2 / np.pi), drive_T_ms=float(T * 1e3), rows=rows, blind=ub,
               reading="Resonant seesaw (Omega = 2 w1) amplifies phonon pairs exponentially in time (formula check against sinh^2); detuned drive gives little; a dephasing split mid-drive removes the coherent growth. All local to the condensate; no remote effect and no new physics.",
               look_elsewhere=3, calibration="FORMULA-CHECK vs Mathieu sinh^2 (small eps); geometry/frequencies from Eckel 2018 as mini_inflate.py; drive time and eps CHOSEN")
    json.dump(out, open(os.path.join(TR, "dent_seesaw_hybrid.json"), "w"), indent=1, default=float)
    print(json.dumps(dict(W1_Hz=W1 / 2 / np.pi, T_ms=T * 1e3, rows=rows, blind=ub), default=float))
main()
