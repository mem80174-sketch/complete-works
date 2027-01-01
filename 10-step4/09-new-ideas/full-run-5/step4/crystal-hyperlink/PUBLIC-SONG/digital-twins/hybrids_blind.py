#!/usr/bin/env python3
"""HYBRID BLIND INJECTIONS (), after the LIGO 'Big Dog' blind-injection idea. HYPOTHESIS twins only - recovery rates of the frozen hybrid pipelines, not physics.
Steps (separate processes): salt -> analyze (no key) -> unseal. Key: PRIVATE-LAYER/twin-salt-keys/HYBRID-SALT-KEY-.json (mode 600); its sha256 is public.
Hybrids: H1 REACTION+DARK-GEARS, H2 BALANCE-RIPPLE+DARK-GEARS, H3 DARK-GEARS energy+momentum, H4 NUCLEAR-HAND+BALANCE-RIPPLE (clock-drift phase match),
H5 BOUNCE+INFLATION-PUMP+MAG-WEB (low-l cutoff leg; magnetic legs carry no fittable data), H6 WAVE-RIDE+MAG-WEB (GRB periodicity leg).
Frozen detection rules (set before salting): cosmology hybrids: dchi2(hybrid vs parent) > 6.0; clock: |slope/sd| > 3; low-l: dchi2 > 9.0; periodicity: max Z2 > null 99% quantile."""
import sys, os, json, hashlib, secrets, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "twin-results")
KEYD = os.path.normpath(os.path.join(HERE, "..", "..", "PRIVATE-LAYER", "twin-salt-keys")); KEYF = os.path.join(KEYD, "HYBRID-SALT-KEY-.json")
DATAF = os.path.join(OUT, "hybrid-salted-data.npz"); ANAF = os.path.join(OUT, "hybrid-salt-analysis.json"); UNF = os.path.join(OUT, "hybrid-salt-unsealed.json")
NCOS = int(os.environ.get("HB_NCOS", "4")); NCLK = 40; NLOWL = 40; NPER = 30
def salt():
    import dg_core as D
    os.makedirs(KEYD, exist_ok=True); os.chmod(KEYD, 0o700); master = secrets.randbits(63); rng = np.random.default_rng(master); key = dict(master_seed=master, items=[]); arrs = {}
    xl = [0.3016, 0.6812, 0.02239]
    # cosmology hybrids: each mock gets the parent model; with prob 1/2 a drag A (or for H3 a drag on top of qvac) is injected, amplitude log-uniform 2..30 (dimensionless)
    parents = dict(H1=("reaction_ds", xl + [0.72, 0.9]), H2=("osc_rho_ds", xl + [0.049, 10.0, 2.70]), H3=("qvac_ds", xl + [0.0, -0.9]))
    for h, (m, xp) in parents.items():
        for i in range(NCOS):
            inj = bool(rng.random() < 0.5); A = float(10 ** rng.uniform(np.log10(2), np.log10(30))) if inj else 0.0
            x = xp + [A] if m != "qvac_ds" else xl + [0.0, -0.9, A]
            d = D.mock(m, x, rng); tag = f"{h}_{i}"
            arrs[tag + "_bao"] = d["bao"]; arrs[tag + "_sn"] = d["sn"]; arrs[tag + "_cmb"] = np.array([d["cmb"]["ts"][0], d["cmb"]["ob"][0], d["cmb"]["ocb"][0]]); arrs[tag + "_s8"] = np.array(d["s8"]); arrs[tag + "_fs8"] = d["fs8"]
            key["items"].append(dict(tag=tag, hybrid=h, injected=inj, amp=A))
    # H4 clock: 3 yr of monthly Th/Sr-like ratio points, white noise sd 1.06e-12 (Th/Sr ratio uncertainty, cosmic_magnetism.py); injected drift = kappa x dlnrho/dt (osc_rho 1.18e-11/yr), kappa log-uniform
    t = np.arange(36) / 12.0
    for i in range(NCLK):
        inj = bool(rng.random() < 0.5); kap = float(10 ** rng.uniform(-1.5, 0.5)) if inj else 0.0; slope = kap * 1.18e-11
        y = slope * t + rng.normal(0, 1.06e-12, len(t)); arrs[f"H4_{i}"] = y; key["items"].append(dict(tag=f"H4_{i}", hybrid="H4", injected=inj, amp=kap))
    # H5 low-l: chi2_nu-distributed band powers around an LCDM-like template C_l ~ 1/(l(l+1)) (shape only), injected cutoff 1 - exp(-(l/lc)^1.5), lc log-uniform 2..6
    ell = np.arange(2, 30); tmpl = 1.0 / (ell * (ell + 1.0))
    for i in range(NLOWL):
        inj = bool(rng.random() < 0.5); lc = float(10 ** rng.uniform(np.log10(2), np.log10(6))) if inj else 0.0
        cl = tmpl * (1 - np.exp(-(ell / lc) ** 1.5)) if inj else tmpl.copy(); nu = 2 * ell + 1
        arrs[f"H5_{i}"] = cl * rng.chisquare(nu) / nu; key["items"].append(dict(tag=f"H5_{i}", hybrid="H5", injected=inj, amp=lc))
    # H6 periodicity: synthetic burst photon lists from a Gaussian-pulse envelope (8000 photons in 1.2 s); injected sinusoidal modulation, fraction log-uniform 0.03..0.3, f uniform 60..480 Hz
    for i in range(NPER):
        inj = bool(rng.random() < 0.5); m = float(10 ** rng.uniform(np.log10(0.03), np.log10(0.3))) if inj else 0.0; f = float(rng.uniform(60, 480))
        tt = np.arange(0, 1.2, 0.001) + 0.0005; lam = 8000 * 0.001 * np.exp(-0.5 * ((tt - 0.6) / 0.2) ** 2) / (0.2 * np.sqrt(2 * np.pi)) * (1 + m * np.sin(2 * np.pi * f * tt))
        n = rng.poisson(lam); arrs[f"H6_{i}"] = np.repeat(tt - 0.0005, n) + rng.uniform(0, 0.001, n.sum()); key["items"].append(dict(tag=f"H6_{i}", hybrid="H6", injected=inj, amp=m, f=f))
    json.dump(key, open(KEYF, "w")); os.chmod(KEYF, 0o600); np.savez_compressed(DATAF, **arrs)
    h = hashlib.sha256(open(KEYF, "rb").read()).hexdigest(); open(os.path.join(OUT, "HYBRID-SALT-KEY.sha256"), "w").write(h + "\n"); print("salted; key sha256", h)
def analyze():
    assert not os.environ.get("HB_PEEK"), "analysis must not read the key"
    Z = np.load(DATAF); res = {}
    tags = sorted({k.rsplit("_", 1)[0] if k.split("_")[0] in ("H1", "H2", "H3") else k for k in Z.files})
    import dg_core as D
    xl = [0.3016, 0.6812, 0.02239]
    par = dict(H1=("reaction", "reaction_ds", xl + [0.72, 0.9]), H2=("osc_rho", "osc_rho_ds", xl + [0.049, 10.0, 2.70]), H3=("qvac", "qvac_ds", xl + [0.0]))
    FIXP = dict(osc_rho={4: 10.0}, osc_rho_ds={4: 10.0})
    for tag in tags:
        h = tag.split("_")[0]
        if h in par:
            d = dict(bao=Z[tag + "_bao"], sn=Z[tag + "_sn"], cmb=dict(zip(("ts", "ob", "ocb"), [(v, 0) for v in Z[tag + "_cmb"]])), s8=list(Z[tag + "_s8"]), fs8=Z[tag + "_fs8"])
            pm, hm, xs = par[h]
            c0 = D.fit(pm, [xs], d, fixed=FIXP.get(pm), maxiter=1200)[0]
            starts = [xs + [1.0], xs + [10.0]] if h != "H3" else [xs + [-0.9, 1.0], xs + [-0.9, 10.0]]
            c1 = D.fit(hm, starts, d, fixed=FIXP.get(hm), maxiter=1200)[0]; res[tag] = dict(stat=c0 - c1, detect=bool(c0 - c1 > 6.0))
        elif h == "H4":
            y = Z[tag]; t = np.arange(36) / 12.0; A = np.vstack([t, np.ones_like(t)]).T; coef, rs, _, _ = np.linalg.lstsq(A, y, rcond=None)
            sd = np.sqrt(1.06e-12**2 / np.sum((t - t.mean()) ** 2)); res[tag] = dict(stat=float(coef[0] / sd), detect=bool(abs(coef[0] / sd) > 3))
        elif h == "H5":
            cl = Z[tag]; ell = np.arange(2, 30); tmpl = 1.0 / (ell * (ell + 1.0)); nu = 2 * ell + 1
            def nll(model): x = cl / model; return float(np.sum(nu * (x - np.log(x)))) 
            c0 = min(nll(s * tmpl) for s in np.linspace(0.7, 1.3, 61))
            c1 = min(nll(s * tmpl * (1 - np.exp(-(ell / lc) ** 1.5))) for s in np.linspace(0.7, 1.3, 31) for lc in np.linspace(1.0, 8.0, 36))
            res[tag] = dict(stat=c0 - c1, detect=bool(c0 - c1 > 9.0))
        elif h == "H6":
            tt = Z[tag]; freqs = np.arange(50.0, 500.0, 0.5); ph = 2 * np.pi * np.outer(freqs, tt)
            z2 = (np.cos(ph).sum(1) ** 2 + np.sin(ph).sum(1) ** 2) * 2 / len(tt); res[tag] = dict(stat=float(z2.max()), f=float(freqs[np.argmax(z2)]), detect=False)
    # H6 threshold from envelope-preserving nulls (generated here, key-independent)
    rng = np.random.default_rng(7); nulls = []
    for _ in range(60):
        tg = np.arange(0, 1.2, 0.001) + 0.0005; lam = 8000 * 0.001 * np.exp(-0.5 * ((tg - 0.6) / 0.2) ** 2) / (0.2 * np.sqrt(2 * np.pi)); n = rng.poisson(lam); tt = np.repeat(tg - 0.0005, n) + rng.uniform(0, 0.001, n.sum())
        freqs = np.arange(50.0, 500.0, 0.5); ph = 2 * np.pi * np.outer(freqs, tt); nulls.append(float(((np.cos(ph).sum(1) ** 2 + np.sin(ph).sum(1) ** 2) * 2 / len(tt)).max()))
    thr = float(np.quantile(nulls, 0.99))
    for tag in res:
        if tag.startswith("H6"): res[tag]["detect"] = bool(res[tag]["stat"] > thr)
    json.dump(dict(results=res, H6_threshold=thr), open(ANAF, "w"), indent=1); print("analyzed", len(res))
def unseal():
    key = json.load(open(KEYF)); A = json.load(open(ANAF))["results"]; out = {}
    for h in ("H1", "H2", "H3", "H4", "H5", "H6"):
        it = [k for k in key["items"] if k["hybrid"] == h]; inj = [k for k in it if k["injected"]]; non = [k for k in it if not k["injected"]]
        rec = [A[k["tag"]]["detect"] for k in inj]; fp = [A[k["tag"]]["detect"] for k in non]
        out[h] = dict(n=len(it), n_injected=len(inj), recovered=int(sum(rec)), recovery_rate=(float(np.mean(rec)) if rec else None), false_positives=int(sum(fp)), fp_rate=(float(np.mean(fp)) if fp else None),
                      recovered_amps=sorted([k["amp"] for k in inj if A[k["tag"]]["detect"]]), missed_amps=sorted([k["amp"] for k in inj if not A[k["tag"]]["detect"]]))
    out["key_sha256"] = hashlib.sha256(open(KEYF, "rb").read()).hexdigest()
    json.dump(out, open(UNF, "w"), indent=1); print(json.dumps(out))
dict(salt=salt, analyze=analyze, unseal=unseal)[sys.argv[1]]()
