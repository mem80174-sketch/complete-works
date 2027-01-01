#!/usr/bin/env python3
"""SHADOW-GRAVITON (the term; HYPOTHESIS): the graviton as a link/shadow of the new force.
Bigravity (Hassan & Rosen 2012) GW oscillations: strain-squared envelope, Max, Platscher & Smirnov 2017 PRL 119 111101 eq. (11):
<h^2>(z) = [1 + B^2 + 2B cos(Phi ln(1+z))]/(1+B)^2 with B = y*^2 tan^2(theta), Phi = delta-omega/H (normalised so <h^2>(0)=1).
A GW-inferred distance is d_GW = d/sqrt(<h^2>), so H0_GW = H0_true sqrt(<h^2>(z)).
Real data (verified): GW170817 bright siren H0 = 70.0 +12.0 -8.0 (Abbott et al. 2017 Nature 551 85), v_H = 3017 +- 166 km/s;
GWTC-3 dark sirens (GLADE+ galaxy catalogue alone) H0 = 67 +12 -13 (Abbott et al. 2023 ApJ 949 76). Effective dark-siren z is CHOSEN (scan).
True-H0 anchors (FM): Planck 2018 67.4 +- 0.5; SH0ES (Riess et al. 2022) 73.04 +- 1.04. Delta-omega depends on GW frequency: ignored (noted)."""
import json, os, hashlib, secrets
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); TR = os.path.join(HERE, "twin-results")
KEYDIR = os.path.abspath(os.path.join(HERE, "../../PRIVATE-LAYER/twin-salt-keys")); KEY = os.path.join(KEYDIR, "SHADOW-GRAVITON-SALT-KEY-.json")
C = 299792.458
def env(z, B, Phi): return (1 + B ** 2 + 2 * B * np.cos(Phi * np.log1p(z))) / (1 + B) ** 2
def agauss(x, m, up, lo): s = np.where(x >= m, up, lo); return ((x - m) / s) ** 2
DATA = [("GW170817", 3017 / C, 70.0, 12.0, 8.0)]
DARK = (67.0, 12.0, 13.0)
ANCH = {"Planck2018_FM": (67.4, 0.5), "SH0ES2022_FM": (73.04, 1.04)}
BG = np.linspace(0, 1, 101); PG = np.logspace(0, 4, 241)
def chi2_grid(h0, sh0, zdark, data=None):
    data = data or DATA; out = np.zeros((BG.size, PG.size))
    for i, B in enumerate(BG):
        for j, P in enumerate(PG):
            c = 0.0
            for _, z, m, up, lo in data: c += agauss(h0 * np.sqrt(env(z, B, P)), m, up, lo)
            if zdark is not None: c += agauss(h0 * np.sqrt(env(zdark, B, P)), *DARK)
            out[i, j] = c
    return out
def main():
    res = {}
    for an, (h0, sh0) in ANCH.items():
        for zd in [None, 0.05, 0.1, 0.3]:
            g = chi2_grid(h0, sh0, zd); c0 = g[0, 0]; cmin = g.min(); i, j = np.unravel_index(np.argmin(g), g.shape)
            prof = g.min(axis=1); ok = BG[prof - cmin <= 3.84]
            frac_excl = float(((g - cmin) > 5.99).mean())
            res["%s | dark z_eff=%s" % (an, zd)] = dict(chi2_null=float(c0), chi2_min=float(cmin), dchi2=float(c0 - cmin), best_B=float(BG[i]), best_Phi=float(PG[j]),
                                                     B_95_profile_max=float(ok.max()), fraction_of_B_Phi_grid_excluded_95=frac_excl)
    # twin: N bright sirens (CHOSEN N=20, sigma_d 10%, z 0.01-0.1), H0 known (CHOSEN 70); detect via max dchi2 over grid > null 99%
    rng = np.random.default_rng(20261205); BGc = np.linspace(0, 1, 26); PGc = np.logspace(0, 4, 81)
    def sim(B, P, r):
        z = r.uniform(0.01, 0.1, 20); mu = 70 * np.sqrt(env(z, B, P)); return z, mu * (1 + 0.1 * r.standard_normal(20))
    def stat(z, h):
        best = np.inf; s = 0.1 * 70
        c0 = (((h - 70) / s) ** 2).sum()
        for B in BGc[1:]:
            for P in PGc: best = min(best, (((h - 70 * np.sqrt(env(z, B, P))) / s) ** 2).sum())
        return c0 - best
    nulls = np.array([stat(*sim(0, 1, rng)) for _ in range(150)]); thr = float(np.quantile(nulls, 0.99))
    inj = []
    for B, P in [(0.1, 100), (0.2, 100), (0.3, 100), (0.3, 10), (0.3, 1000)]:
        hits = sum(stat(*sim(B, P, rng)) > thr for _ in range(20)); inj.append(dict(B=B, Phi=P, recovered=int(hits), of=20))
    # blind H12
    sr = np.random.default_rng(int.from_bytes(secrets.token_bytes(4), "little")); key = []; mocks = []
    for i in range(12):
        injd = bool(sr.random() < 0.5); B = float(sr.uniform(0.2, 0.4)) if injd else 0.0; P = float(10 ** sr.uniform(1, 3)) if injd else 1.0
        z, h = sim(B, P, sr); mocks.append((z.tolist(), h.tolist())); key.append(dict(i=i, injected=injd, B=B, Phi=P))
    os.makedirs(KEYDIR, exist_ok=True); kb = json.dumps(dict(H12=key)).encode(); open(KEY, "wb").write(kb); os.chmod(KEY, 0o600); hsh = hashlib.sha256(kb).hexdigest(); del key
    open(os.path.join(TR, "SHADOW-GRAVITON-SALT-KEY.sha256"), "w").write(hsh + "\n")
    calls = [bool(stat(np.array(z), np.array(h)) > thr) for z, h in mocks]
    json.dump(dict(rule="max dchi2 > null 99%% quantile %.2f (frozen)" % thr, calls=calls), open(os.path.join(TR, "shadow-graviton-salt-analysis.json"), "w"))
    kb2 = open(KEY, "rb").read(); assert hashlib.sha256(kb2).hexdigest() == hsh; key = json.loads(kb2)["H12"]
    ub = dict(H12=dict(label="SHADOW-GRAVITON oscillation envelope in 20 forecast bright sirens (twin)", injected=sum(k["injected"] for k in key),
                       recovered=sum(k["injected"] and c for k, c in zip(key, calls)), false_flags=sum((not k["injected"]) and c for k, c in zip(key, calls)), nulls=sum(not k["injected"] for k in key)), key_sha256=hsh)
    json.dump(ub, open(os.path.join(TR, "shadow-graviton-salt-unsealed.json"), "w"), indent=1)
    out = dict(module="SHADOW-GRAVITON (HYPOTHESIS; the term)", model="Max, Platscher & Smirnov 2017 PRL 119 111101 eq. 11 envelope", real_data_fits=res,
               twin=dict(design="20 bright sirens, 10% distance errors, z 0.01-0.1, H0=70 known (all CHOSEN)", null_q99=thr, injections=inj), blind=ub,
               look_elsewhere=dict(SHADOW_GRAVITON=8, note="2 H0 anchors x 4 dark-siren choices; B-Phi grid scanned in each (profile)"),
               context=dict(graviton_mass_GWTC3="m_g <= 2.42e-23 eV/c^2 (90%), published PRD 112 084080 (2025); the arXiv/DCC v12-v13 value 1.27e-23 was superseded",
                            single_graviton="Dyson 2013 IJMPA 28 1330041: LIGO-type detectors cannot detect single gravitons; other detector types left open; no single graviton has ever been detected",
                            self_acceleration="bigravity self-accelerating branches as dark energy (Volkov 2012; von Strauss et al. 2012 JCAP; Akrami, Koivisto & Sandstad 2013 JHEP; FM) and their gradient-instability issues (Koennig et al. 2014; FM). Hybrid with DARK-GEARS/CLACKER is a counted trial; background fit PENDING (no verified w(z) mapping)"),
               hybrids=["SHADOW-GRAVITON + DARK-GEARS (self-acceleration as DE; PENDING fit)", "SHADOW-GRAVITON + CLACKER (oscillating exchange; PENDING fit)", "SHADOW-GRAVITON + GRAVITON-TRAP"])
    json.dump(out, open(os.path.join(TR, "shadow_graviton.json"), "w"), indent=1)
    print(json.dumps(dict(res=res, thr=thr, inj=inj, blind=ub), indent=0))
main()
