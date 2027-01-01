"""DROPLET-DETECTOR comparisons (S2 + exploratory): inside/outside, S vs C, S vs I, with/without smoke-flow, KS/energy distance vs surrogate-vs-surrogate, injection MDE, histogram PNGs."""
import json, math, os, sys
from pathlib import Path
import numpy as np
from scipy import stats
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
sys.path.insert(0, str(Path(__file__).parent))
import sl_rig_sim2_t4460u as S
SL = Path("PUBLIC-SONG/science-layer")
x = S.load_mono("PUBLIC-SONG/v3/PUBLIC-COMPOSE-EQUATION-V3-.wav")
NR = 40; G = 0.05
E_S = S.band_env(x); E_I = S.band_env(-x)
def run(E, seed, tn=0.08, drift=0.0, eps=0.0, n=NR):
    rng = np.random.default_rng(seed)
    tr = S.walkers(E, n, rng, gamma=G, eps_inject=eps, turn_noise=tn)
    if drift:
        tr = tr + drift*np.arange(S.N_STEPS)[None, :, None]/S.F_BOUNCE*np.array([1, 0])[None, None, :]
        r = np.linalg.norm(tr, axis=2); tr[r > S.R_OUT] *= (S.R_OUT/r[r > S.R_OUT])[:, None]
    return tr
trS = run(E_S, 11); trI = run(E_I, 12)
EC1 = [S.band_env(S.scramble(x, np.random.default_rng(500+k))) for k in range(NR)]
EC2 = [S.band_env(S.scramble(x, np.random.default_rng(900+k))) for k in range(NR)]
trC1 = np.concatenate([S.walkers(E, 1, np.random.default_rng(600+k), gamma=G) for k, E in enumerate(EC1)])
trC2 = np.concatenate([S.walkers(E, 1, np.random.default_rng(1000+k), gamma=G) for k, E in enumerate(EC2)])
trSF = run(E_S, 13, tn=0.12, drift=0.0005)   # with smoke/flow: more heading noise + 0.5 mm/s drift (model)
def radial(tr): return np.linalg.norm(tr.reshape(-1, 2), axis=1)[::7]
rS, rI, rC1, rC2, rSF = map(radial, (trS, trI, trC1, trC2, trSF))
def ed(a, b): return float(stats.energy_distance(a[::5], b[::5]))
def ks(a, b): return float(stats.ks_2samp(a[::5], b[::5]).statistic)
out = dict(what="DROPLET-DETECTOR simulation (reduced walker model). Walkers are classical: they detect their own wave field and the bath's modes, not quantum particles.",
           D_S=float(S.metric_D(trS).mean()), D_I=float(S.metric_D(trI).mean()), D_C1=float(S.metric_D(trC1).mean()), D_SF=float(S.metric_D(trSF).mean()),
           energy_distance=dict(S_vs_C=ed(rS, rC1), C_vs_C_null=ed(rC1, rC2), S_vs_I=ed(rS, rI), S_vs_smokeflow=ed(rS, rSF)),
           KS=dict(S_vs_C=ks(rS, rC1), C_vs_C_null=ks(rC1, rC2), S_vs_I=ks(rS, rI), S_vs_smokeflow=ks(rS, rSF)),
           caution="Pooled-sample KS/energy p-values are anti-conservative because positions within a run are correlated; the run-level permutation test on D is the pre-registered statistic. The C-vs-C row is the empirical null for the distance metrics.")
r_all = radial(np.concatenate([trC1, trC2])); hb = np.linspace(0, S.R_OUT, 61); rc = 0.5*(hb[1:]+hb[:-1])
def dens(r):
    h, _ = np.histogram(r, hb); d = h/(2*np.pi*rc*np.diff(hb)); return d/d.mean()
out["radial_vs_J0sq_corr_controls"] = float(np.corrcoef(dens(r_all), S.special.j0(S.KF*rc)**2)[0, 1])
# injection-recovery: smallest eps detected in >=80% of 20 sub-experiments of 10 runs per arm (perm p<0.0125)
rng = np.random.default_rng(77); mde = []
base = S.metric_D(run(E_S, 21, n=200))
for eps in (0.02, 0.05, 0.1, 0.2, 0.4):
    Dinj = S.metric_D(run(E_S, 22, eps=eps, n=200)); hits = 0
    for rep in range(20):
        a = rng.choice(Dinj, 10, replace=False); b = rng.choice(base, 10, replace=False)
        obs = abs(a.mean()-b.mean()); z = np.concatenate([a, b]); c = 0
        for _ in range(999):
            rng.shuffle(z); c += abs(z[:10].mean()-z[10:].mean()) >= obs
        hits += (c+1)/1000 < 0.0125
    mde.append(dict(eps=eps, delta_D=float(Dinj.mean()-base.mean()), power_10_runs_per_arm=hits/20))
out["injection_recovery_10runs"] = mde
out["mic_comparison"] = "A contact mic reads the drive directly and would see the same injected mode change at roughly the 0.05-0.4% level per minute (assumption-labeled estimate in SCIENCE-LAYER-SIM-RESULTS); the droplet histogram is slower and noisier but is a spatial readout a mic cannot give."
fig, axs = plt.subplots(1, 3, figsize=(15, 4.3))
for tr, a, t in ((trS, axs[0], "song"), (trC1, axs[1], "scrambled control")):
    H, xe, ye = np.histogram2d(tr[..., 0].ravel(), tr[..., 1].ravel(), bins=80, range=[[-S.R_OUT, S.R_OUT]]*2)
    a.imshow(H.T, origin="lower", extent=[-60, 60, -60, 60], cmap="viridis"); a.add_patch(plt.Circle((0, 0), S.R_DENT*1e3, fill=False, color="w")); a.set_title("walker positions: "+t); a.set_xlabel("mm")
axs[2].plot(rc*1e3, dens(rS), label="song"); axs[2].plot(rc*1e3, dens(rC1), label="scrambled"); axs[2].plot(rc*1e3, dens(rI), label="inverse", alpha=.7); axs[2].plot(rc*1e3, dens(rSF), label="with smoke/flow", alpha=.7)
axs[2].axvline(S.R_DENT*1e3, c="k", ls="--"); axs[2].legend(); axs[2].set_xlabel("r (mm)"); axs[2].set_title("radial density (normalized)")
tmp = str(SL/"DROPLET-DETECTOR-HISTOGRAMS-.png")+".tmp.png"; fig.savefig(tmp, dpi=130, bbox_inches="tight"); plt.close(fig)
p = SL/"DROPLET-DETECTOR-HISTOGRAMS-.png"
if not p.exists(): os.replace(tmp, p); os.chmod(p, 0o600)
p = SL/"DROPLET-DETECTOR-RESULTS-.json"
if not p.exists():
    fd = os.open(p, os.O_WRONLY|os.O_CREAT|os.O_EXCL, 0o600); os.write(fd, json.dumps(out, indent=1).encode()); os.close(fd)
print(json.dumps(out, indent=1))
