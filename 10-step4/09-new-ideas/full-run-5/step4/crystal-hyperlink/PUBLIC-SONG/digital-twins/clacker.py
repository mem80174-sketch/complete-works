#!/usr/bin/env python3
"""CLACKER (). the project: 'like a Newton's cradle, the hidden force family and ours knock the pulse back and forth through the middle, and with self-feeding reuse
they keep each other moving.' LABEL: HYPOTHESIS (cosmology part); ANALOG (bench part).
Part 1: anti-phase check inside DARK-GEARS / BALANCE-RIPPLE: rho_DE oscillates; the matter sector takes the opposite (anti) or same (in-phase) excursion with a constant lag; vs no oscillation (LCDM)
        and vs DE-only oscillation (BALANCE-RIPPLE osc_rho). Same data as dark_gears.py.
Part 2 (ANALOG): Newton's cradle (Hertzian contact chain) pulse transfer; FPUT-alpha chain recurrence (Fermi, Pasta, Ulam & Tsingou 1955, Los Alamos LA-1940; Zabusky & Kruskal 1965 PRL 15, 240);
        damping vs weak drive: energy is only sustained when an external drive supplies the damping loss - no 'self-feeding' in a closed system.
Part 3: blind injections (sealed key, PRIVATE-LAYER): H7 CLACKER anti-phase in cosmology mocks; H8 weak drive in damped FPUT chains.
Usage: python clacker.py bench | cosmo | salt | analyze | unseal"""
import sys, os, json, hashlib, secrets, time, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); TR = os.path.join(HERE, "twin-results")
KEYD = os.path.normpath(os.path.join(HERE, "..", "..", "PRIVATE-LAYER", "twin-salt-keys")); KEYF = os.path.join(KEYD, "CLACKER-SALT-KEY-.json")
# ---------------- bench analogs ----------------
def cradle(n=5, v0=1.0, steps=40000, dt=2e-4, k=1.0, gamma=0.0):
    """1D chain of equal balls, Hertz contact F = k * overlap^1.5 (compressive only); ball 0 hits the resting chain at v0."""
    x = np.arange(n) * 1.0; x[0] -= 0.05; v = np.zeros(n); v[0] = v0; D0 = 1.0; hist = []
    for s in range(steps):
        ov = np.maximum(D0 - np.diff(x), 0.0); F = k * ov**1.5; a = np.zeros(n); a[:-1] -= F; a[1:] += F; a -= gamma * v
        v += a * dt; x += v * dt
        if s % 200 == 0: hist.append(v.copy())
    return np.array(hist), v
def fput(N=32, alpha=0.25, A=1.0, T=12000.0, dt=0.05, gamma=0.0, drive=0.0, wdrive=None, rng=None, noise=0.0):
    """FPUT-alpha chain with fixed ends, initial mode-1 shape; returns time, mode energies (modes 1-4) and total energy."""
    j = np.arange(1, N + 1); q = A * np.sin(np.pi * j / (N + 1)); p = np.zeros(N); w = 2 * np.sin(np.pi * np.arange(1, N + 1) / (2 * (N + 1)))
    S = np.sqrt(2 / (N + 1)) * np.sin(np.pi * np.outer(np.arange(1, N + 1), j) / (N + 1)); wd = w[0] if wdrive is None else wdrive
    def force(q, t):
        qq = np.r_[0.0, q, 0.0]; d = np.diff(qq); f = (d[1:] - d[:-1]) + alpha * (d[1:] ** 2 - d[:-1] ** 2)
        return f + drive * np.sin(wd * t) * S[0] * np.sqrt((N + 1) / 2)
    nst = int(T / dt); out_t, out_E, out_tot = [], [], []; f = force(q, 0.0); t = 0.0
    for s in range(nst):
        p = p + 0.5 * dt * f - 0.5 * dt * gamma * p; q = q + dt * p; t += dt; f = force(q, t); p = p + 0.5 * dt * f - 0.5 * dt * gamma * p
        if s % 100 == 0:
            Q = S @ q; Pm = S @ p; Ek = 0.5 * (Pm**2 + (w * Q) ** 2); out_t.append(t); out_E.append(Ek[:4].copy()); out_tot.append(float(Ek.sum()) + (noise * rng.normal() if rng is not None else 0.0))
    return np.array(out_t), np.array(out_E), np.array(out_tot)
def bench():
    R = {}
    hist, vfin = cradle(); R["NEWTON_CRADLE"] = dict(n_balls=5, v0=1.0, final_velocities=vfin.tolist(), reading="the pulse travels through the resting middle balls and the LAST ball leaves with ~v0 (Hertz contacts leave small residual motion in the middle); momentum and energy conserved - no gain.",
        energy_in=0.5, energy_out=float(0.5 * np.sum(vfin**2)))
    t, E, tot = fput(); e1 = E[:, 0] / E[0, 0]; i = np.argmax((t > 2000) & (e1 > 0.9)) if np.any((t > 2000) & (e1 > 0.9)) else None
    R["FPUT_alpha_recurrence"] = dict(N=32, alpha=0.25, mode1_energy_min_fraction=float(e1.min()), first_return_above_0p9_time=(float(t[i]) if i else None), mode1_fraction_at_return=(float(e1[i]) if i else None),
        energy_drift_relative=float((tot[-1] - tot[0]) / tot[0]), reading="energy leaves mode 1 into modes 2-4 and comes BACK (FPUT recurrence, explained by Zabusky & Kruskal solitons); the closed chain conserves energy - it cycles, it does not grow.")
    rows = []
    for gamma, drive in ((0.0, 0.0), (0.002, 0.0), (0.002, 0.001), (0.002, 0.003)):
        t, E, tot = fput(T=8000.0, gamma=gamma, drive=drive); rows.append(dict(gamma=gamma, drive=drive, E_start=float(tot[0]), E_end=float(tot[-1]), E_end_over_start=float(tot[-1] / tot[0]), mean_last_quarter=float(np.mean(tot[-len(tot) // 4:]))))
    R["DAMPING_vs_DRIVE"] = dict(rows=rows, reading="with damping and no drive the energy decays; a weak external drive at the mode-1 frequency holds a steady level where drive power = damping loss. 'Self-feeding reuse' without an outside source is not possible in a closed system (energy conservation); in cosmology the analogous statement is that total energy-momentum is conserved between the two coupled sectors (no free gain).")
    R["label"] = "ANALOG"; json.dump(R, open(os.path.join(TR, "clacker_bench.json"), "w"), indent=1, default=float); print(json.dumps(R, default=float)[:1500])
def cosmo():
    import dg_core as D
    t0 = time.time(); dg = json.load(open(os.path.join(TR, "dark_gears.json")))["FITS"]["rows"]; F = {r["key"]: r for r in dg}
    lc = F["lcdm"]; orh = F["osc_rho"]; B = lc["params"][:3]; res = {}
    for m in ("clack_anti", "clack_in"):
        best = (1e18, None)
        for P in (7.0, 10.0, 15.0):
            for L in (0.0, 2.0):
                for phi in (0.5, 2.78, 4.5):
                    r = D.fit(m, [B + [0.02, P, phi, L]], fixed={4: P, 6: L}, maxiter=1500)
                    if r[0] < best[0]: best = r
        res[m] = best; print(m, best, round(time.time() - t0), flush=True)
    N = D.NDAT; bic = lambda c, k: c + k * np.log(N)
    rows = [dict(model="LCDM (no oscillation)", chi2=lc["chi2"], k=3), dict(model="BALANCE-RIPPLE (DE-only oscillation)", chi2=orh["chi2"], k=6),
            dict(model="CLACKER anti-phase (matter opposite, constant lag)", chi2=res["clack_anti"][0], k=7, params=res["clack_anti"][1]), dict(model="CLACKER in-phase (matter same, constant lag)", chi2=res["clack_in"][0], k=7, params=res["clack_in"][1])]
    for r in rows: r["BIC"] = bic(r["chi2"], r["k"]); r["dBIC_vs_LCDM"] = r["BIC"] - bic(lc["chi2"], 3); r["dchi2_vs_LCDM"] = lc["chi2"] - r["chi2"]
    out = dict(rows=rows, anti_vs_in_dchi2=res["clack_in"][0] - res["clack_anti"][0], look_elsewhere=dict(trials=2 * 3 * 2, note="2 signs x 3 periods x 2 lags (phase and amplitude fitted)"),
               note="Energy-conserving anti-phase exchange is the 'Newton's cradle' reading; in-phase is the control. P and L held on grids (counted as parameters). Growth uses q = (d rho_c/d ln a + 3 rho_c)/rho_c with delta Q = 0.")
    json.dump(out, open(os.path.join(TR, "clacker_cosmo.json"), "w"), indent=1, default=float); print(json.dumps(rows, default=float))
NCOS = 4; NCH = 24
def salt():
    import dg_core as D
    os.makedirs(KEYD, exist_ok=True); master = secrets.randbits(63); rng = np.random.default_rng(master); key = dict(master_seed=master, items=[]); arrs = {}
    xl = [0.2985, 0.685, 0.0224]
    for i in range(NCOS):
        inj = bool(rng.random() < 0.5); A = float(10 ** rng.uniform(np.log10(0.005), np.log10(0.05))) if inj else 0.0
        d = D.mock("clack_anti", xl + [A, 10.0, 2.78, 0.0], rng) if inj else D.mock("lcdm", xl, rng); tag = f"H7_{i}"
        for kk in ("bao", "sn", "fs8"): arrs[f"{tag}_{kk}"] = np.asarray(d[kk])
        arrs[f"{tag}_cmb"] = np.array([d["cmb"]["ts"][0], d["cmb"]["ob"][0], d["cmb"]["ocb"][0]]); arrs[f"{tag}_s8"] = np.array(d["s8"]); key["items"].append(dict(tag=tag, hybrid="H7", injected=inj, amp=A))
    for i in range(NCH):
        inj = bool(rng.random() < 0.5); dr = float(10 ** rng.uniform(np.log10(0.0005), np.log10(0.005))) if inj else 0.0
        t, E, tot = fput(T=6000.0, gamma=0.002, drive=dr, rng=rng, noise=0.002); arrs[f"H8_{i}"] = tot; key["items"].append(dict(tag=f"H8_{i}", hybrid="H8", injected=inj, amp=dr))
    json.dump(key, open(KEYF, "w")); os.chmod(KEYF, 0o600); np.savez_compressed(os.path.join(TR, "clacker-salted-data.npz"), **arrs)
    h = hashlib.sha256(open(KEYF, "rb").read()).hexdigest(); open(os.path.join(TR, "CLACKER-SALT-KEY.sha256"), "w").write(h + "\n"); print("salted", h)
def analyze():
    import dg_core as D
    Z = np.load(os.path.join(TR, "clacker-salted-data.npz")); res = {}; xl = [0.2985, 0.685, 0.0224]
    # H8 threshold from key-independent undriven damped chains (frozen rule: late/early energy ratio above the 99% quantile of undriven chains)
    rng = np.random.default_rng(11); ref = []
    for _ in range(12):
        t, E, tot = fput(T=6000.0, gamma=0.002, drive=0.0, rng=rng, noise=0.002); ref.append(np.mean(tot[-len(tot) // 5:]) / np.mean(tot[:len(tot) // 20]))
    thr = float(np.max(ref) + 3 * np.std(ref))
    for k in Z.files:
        if k.startswith("H8_"):
            tot = Z[k]; s = float(np.mean(tot[-len(tot) // 5:]) / np.mean(tot[:len(tot) // 20])); res[k] = dict(stat=s, detect=bool(s > thr))
    tags = sorted({k.rsplit("_", 1)[0] for k in Z.files if k.startswith("H7_")})
    for tag in tags:
        d = dict(bao=Z[tag + "_bao"], sn=Z[tag + "_sn"], fs8=Z[tag + "_fs8"], s8=list(Z[tag + "_s8"]), cmb=dict(zip(("ts", "ob", "ocb"), [(v, 0) for v in Z[tag + "_cmb"]])))
        c0 = D.fit("lcdm", [xl], d, maxiter=1200)[0]; c1 = min(D.fit("clack_anti", [xl + [0.01, 10.0, ph, 0.0]], d, fixed={4: 10.0, 6: 0.0}, maxiter=1200)[0] for ph in (0.5, 2.78, 4.5))
        res[tag] = dict(stat=c0 - c1, detect=bool(c0 - c1 > 9.0))     # frozen: 2 free extra params (A, phi) -> dchi2 > 9
    json.dump(dict(results=res, H8_threshold=thr), open(os.path.join(TR, "clacker-salt-analysis.json"), "w"), indent=1); print("analyzed", len(res))
def unseal():
    key = json.load(open(KEYF)); A = json.load(open(os.path.join(TR, "clacker-salt-analysis.json")))["results"]; out = {}
    for h in ("H7", "H8"):
        it = [k for k in key["items"] if k["hybrid"] == h]; inj = [k for k in it if k["injected"]]; non = [k for k in it if not k["injected"]]
        rec = [A[k["tag"]]["detect"] for k in inj]; fp = [A[k["tag"]]["detect"] for k in non]
        out[h] = dict(n=len(it), n_injected=len(inj), recovered=int(sum(rec)), recovery_rate=(float(np.mean(rec)) if rec else None), false_positives=int(sum(fp)), fp_rate=(float(np.mean(fp)) if fp else None),
                      recovered_amps=sorted(k["amp"] for k in inj if A[k["tag"]]["detect"]), missed_amps=sorted(k["amp"] for k in inj if not A[k["tag"]]["detect"]))
    out["key_sha256"] = hashlib.sha256(open(KEYF, "rb").read()).hexdigest(); json.dump(out, open(os.path.join(TR, "clacker-salt-unsealed.json"), "w"), indent=1); print(json.dumps(out))
dict(bench=bench, cosmo=cosmo, salt=salt, analyze=analyze, unseal=unseal)[sys.argv[1]]()
