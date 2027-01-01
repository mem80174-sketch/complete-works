#!/usr/bin/env python3
"""LATTICE-CHECK (HYPOTHESIS; simulation-hypothesis test as a physics question: does spacetime have a cubic lattice? Beane, Davoudi & Savage 2012, arXiv:1210.1847, Eur. Phys. J. A 50 148 (2014) - verified this pass).
Their prediction: a lattice of spacing b gives a cutoff E_max ~ pi hbar c / b on particle energies and a cubic-symmetric (rotational-symmetry-breaking) UHECR arrival pattern at the highest energies, aligned with the lattice axes.
DATA (verified, public): Pierre Auger Observatory open data, the 109 highest-energy SD events (E = 46-166 EeV, theta < 80 deg; opendata.auger.org catalog; data-auger/catalogSD.csv).
(a) CUTOFF BOUND: highest observed energy 166 EeV (+-13 EeV stated) gives b < pi hbar c / E_max (assumes the lattice frame = lab frame and E_cut = pi/b; FM relation).
(b) CUBIC ALIGNMENT: statistic T = max over 3-D orientations of |sum_i K4(R n_i)| / sqrt(N <K4^2>), K4 = x^4+y^4+z^4-3/5 (the l=4 cubic harmonic; zero for dipole/quadrupole). Null = isotropic sky x Auger geometric exposure
 w(dec) ~ cos(a0)cos(dec)sin(am) + am sin(a0) sin(dec) (Sommers 2001; a0 = -35.2 deg, theta_max = 80 deg; FM-standard, CHOSEN since the official exposure file was unreachable (404)). No energy-dependent lattice orientation is assumed.
TWIN: injected events are drawn within 20 deg (CHOSEN) of the 6 axes of a random-orientation cube; recovery vs injected fraction f. Blind H17: 12 mocks (N=109), injection on/off at random with f = 0.35; call = T > 95th percentile of null (frozen)."""
import json, os, csv, hashlib, secrets, numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
HERE = os.path.dirname(os.path.abspath(__file__)); TR = os.path.join(HERE, "twin-results"); PUB = os.path.abspath(os.path.join(HERE, ".."))
KEYDIR = os.path.abspath(os.path.join(HERE, "../../PRIVATE-LAYER/twin-salt-keys")); KEY = os.path.join(KEYDIR, "LATTICE-CHECK-SALT-KEY-.json")
rows = list(csv.DictReader(open(os.path.join(HERE, "data-auger/catalogSD.csv"))))
ra = np.radians([float(r["ra"]) for r in rows]); de = np.radians([float(r["dec"]) for r in rows]); E = np.array([float(r["energy"]) for r in rows]); N = len(rows)
vec = lambda a, d: np.stack([np.cos(d) * np.cos(a), np.cos(d) * np.sin(a), np.sin(d)], -1)
nobs = vec(ra, de)
rng = np.random.default_rng(4460)
# exposure sampler
a0 = np.radians(-35.2); am = np.pi if False else None
def w(dec):
    xi = (np.cos(np.radians(80)) - np.sin(a0) * np.sin(dec)) / (np.cos(a0) * np.cos(dec))
    am_ = np.where(xi > 1, 0.0, np.where(xi < -1, np.pi, np.arccos(np.clip(xi, -1, 1))))
    return np.cos(a0) * np.cos(dec) * np.sin(am_) + am_ * np.sin(a0) * np.sin(dec)
def sample_iso(n, g):
    out = []
    while len(out) < n:
        v = g.normal(size=(4 * n, 3)); v /= np.linalg.norm(v, axis=1)[:, None]; d = np.arcsin(v[:, 2]); u = g.random(4 * n) * w(np.radians(35.0)) * 0 + g.random(4 * n) * np.max(w(np.linspace(-1.4, 0.7, 200)))
        out.extend(v[u < w(d)].tolist())
    return np.array(out[:n])
def randrot(n, g):
    q = g.normal(size=(n, 4)); q /= np.linalg.norm(q, axis=1)[:, None]; a, b, c, d = q.T
    return np.stack([np.stack([a*a+b*b-c*c-d*d, 2*(b*c-a*d), 2*(b*d+a*c)], -1), np.stack([2*(b*c+a*d), a*a-b*b+c*c-d*d, 2*(c*d-a*b)], -1), np.stack([2*(b*d-a*c), 2*(c*d+a*b), a*a-b*b-c*c+d*d], -1)], 1)
ROT = randrot(1200, np.random.default_rng(7))
# <K4^2> for isotropic: E[(x^4+y^4+z^4-3/5)^2]
_g = np.random.default_rng(1); _v = _g.normal(size=(400000, 3)); _v /= np.linalg.norm(_v, axis=1)[:, None]; K2 = float(np.mean(((_v**4).sum(1) - 0.6) ** 2))
def Tstat(n):
    p = np.einsum("rij,nj->rni", ROT, n); k = (p**4).sum(-1) - 0.6; s = k.sum(1) / np.sqrt(len(n) * K2); return float(np.abs(s).max())
WMAX = float(np.max(w(np.linspace(-1.4, 0.7, 400))))
def inject(n_ev, f, g, width=20.0):
    R = randrot(1, g)[0]; ax = np.concatenate([np.eye(3), -np.eye(3)]) @ R.T; k = int(round(f * n_ev)); out = np.zeros((0, 3))
    while len(out) < k:
        m = 6 * k + 20; s_ = ax[g.integers(0, 6, m)]; c = np.cos(np.radians(width)); z = g.uniform(c, 1, m); ph = g.uniform(0, 2 * np.pi, m); sq = np.sqrt(1 - z * z)
        h = np.where(np.abs(s_[:, :1]) < 0.9, np.array([[1.0, 0, 0]]), np.array([[0, 1.0, 0]])); e1 = np.cross(s_, h); e1 /= np.linalg.norm(e1, axis=1)[:, None]; e2 = np.cross(s_, e1)
        v = sq[:, None] * np.cos(ph)[:, None] * e1 + sq[:, None] * np.sin(ph)[:, None] * e2 + z[:, None] * s_
        keep = g.random(m) < w(np.arcsin(np.clip(v[:, 2], -1, 1))) / WMAX; out = np.concatenate([out, v[keep]])
    return out[:k]
def mock(f, g):
    k = int(round(f * N)); base = sample_iso(N - k, g)
    return np.concatenate([base, inject(N, f, g)]) if k else sample_iso(N, g)
NM = 800
null = np.array([Tstat(sample_iso(N, rng)) for _ in range(NM)]); T95 = float(np.percentile(null, 95)); Tobs = Tstat(nobs); pval = float((null >= Tobs).mean())
fgrid = [0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.7]; power = []; med = []
for f in fgrid:
    ts = np.array([Tstat(mock(f, rng)) for _ in range(60)]); power.append(float((ts > T95).mean())); med.append(float(np.median(ts))); print("f", f, "power", power[-1], "median T", med[-1], flush=True)
# 95% upper limit on f: smallest f in a fine grid with P(T_f >= Tobs) >= 0.95
fine = np.linspace(0.05, 0.8, 10); ul = None; pge = []
for f in fine:
    ts = np.array([Tstat(mock(f, rng)) for _ in range(40)]); pge.append(float((ts >= Tobs).mean()))
    if ul is None and pge[-1] >= 0.95: ul = float(f)
# blind
sr = np.random.default_rng(int.from_bytes(secrets.token_bytes(4), "little")); key = []; mocks = []
for i in range(12):
    inj = bool(sr.random() < 0.5); mocks.append(mock(0.35 if inj else 0.0, sr)); key.append(dict(i=i, injected=inj))
os.makedirs(KEYDIR, exist_ok=True); kb = json.dumps(dict(H17=key)).encode(); open(KEY, "wb").write(kb); os.chmod(KEY, 0o600); h = hashlib.sha256(kb).hexdigest(); del key
open(os.path.join(TR, "LATTICE-CHECK-SALT-KEY.sha256"), "w").write(h + "\n")
calls = [Tstat(m) > T95 for m in mocks]; key = json.loads(open(KEY, "rb").read())["H17"]
ub = dict(H17=dict(label="LATTICE-CHECK cubic alignment (f = 0.35, 20 deg cones)", injected=sum(k["injected"] for k in key), recovered=sum(k["injected"] and c for k, c in zip(key, calls)),
                   false_flags=sum((not k["injected"]) and c for k, c in zip(key, calls)), nulls=sum(not k["injected"] for k in key)), key_sha256=h)
json.dump(ub, open(os.path.join(TR, "lattice-check-salt-unsealed.json"), "w"), indent=1)
hbarc = 0.1973269804   # GeV fm
Emax_GeV = E.max() * 1e9; Ecut_err = 13e9
b_bound = float(np.pi * hbarc / Emax_GeV)
out = dict(module="LATTICE-CHECK (HYPOTHESIS; simulation-hypothesis test)", N_events=N, E_min_EeV=float(E.min()), E_max_EeV=float(E.max()), b_bound_fm=b_bound, b_bound_note="b < pi hbar c / E_max with E_max=166 EeV; = %.2e fm" % b_bound,
           compare="Beane et al. quote b <~ 1e-12 fm-order for cutoffs near 1e11 GeV (FM, order of magnitude check only)", T_obs=Tobs, T95_null=T95, p_value_obs=pval, K4_variance=K2, n_rotations=len(ROT), n_null_mocks=NM,
           power_vs_f=dict(f=fgrid, power_at_T95=power, median_T=med), f_UL95=ul, P_T_ge_Tobs=dict(f=fine.tolist(), p=pge), blind=ub, exposure="analytic (CHOSEN; official sd1500exposure.csv 404)",
           reading="Nothing cubic is seen in the 109 highest-energy Auger events if p_value_obs is not small; the bound on the injected cubic fraction f is for aligned 20 deg cones only. The cutoff bound only tests the energy cutoff idea.",
           look_elsewhere=dict(cutoff=1, cubic_alignment=2000 * 0 + 1, orientation_scan="inside T (1200 rotations, max over orientations)", count=3), religious_framing="none (kept out of public files)")
json.dump(out, open(os.path.join(TR, "lattice_check.json"), "w"), indent=1, default=float)
fig, ax = plt.subplots(1, 3, figsize=(16, 4.8)); a = ax[0]; a.hist(null, 40, color="tab:gray", alpha=0.7, label="isotropic x Auger exposure (N=109)"); a.axvline(Tobs, color="r", label="observed T=%.2f (p=%.2f)" % (Tobs, pval)); a.axvline(T95, color="k", ls="--", label="95%"); a.legend(fontsize=7); a.set_xlabel("T (max over orientations)"); a.set_title("LATTICE-CHECK: cubic-alignment statistic")
a = ax[1]; a.plot(fgrid, power, "o-"); a.set_xlabel("injected cubic fraction f"); a.set_ylabel("power at 95% null"); a.set_title("twin: blind-injection power"); a.axhline(0.95, ls=":")
a = ax[2]; ev = np.degrees(np.arctan2(nobs[:, 1], nobs[:, 0])); a.scatter(np.degrees(ra), np.degrees(de), c=E, s=14); a.set_xlabel("RA (deg)"); a.set_ylabel("Dec (deg)"); a.set_title("109 Auger events (E 46-166 EeV)")
fig.suptitle("LATTICE-CHECK (HYPOTHESIS; simulation-hypothesis test) - DRAFT, "); fig.tight_layout(); fig.savefig(os.path.join(PUB, "LATTICE-CHECK-.png"), dpi=110)
print(json.dumps(dict(Tobs=Tobs, T95=T95, p=pval, power=power, med=med, f_UL95=ul, pge=pge, blind=ub, b_bound=b_bound)))
