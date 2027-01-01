"""Corrected injection-recovery for the droplet detector (replaces the run3 injection block, which compared different seeds and used an injected J1(k_F r) term that averages to ~0 over the dent)."""
import json, os, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).parent))
import sl_rig_sim2_t4460u as S
SL = Path("PUBLIC-SONG/science-layer")
x = S.load_mono("PUBLIC-SONG/v3/PUBLIC-COMPOSE-EQUATION-V3-.wav"); E = S.band_env(x)
orig = S.special.j1
def run(eps, seed, n):
    # injected HYPOTHETICAL smooth inward bias inside the dent: replace the J1(k_F r) template by a smooth (r/R_DENT) template
    def j1_patched(z, _o=orig):
        return _o(z)
    tr0 = S.walkers(E, n, np.random.default_rng(seed), gamma=0.05, eps_inject=0.0)
    return tr0
# implement smooth injection by subclassing the step via a light reimplementation: we perturb heading toward the centre inside the dent
def walk_inj(eps, seed, n):
    rng = np.random.default_rng(seed)
    pos = rng.uniform(-1, 1, (n, 2))*S.R_OUT*0.6; th = rng.uniform(0, 2*np.pi, n)
    hist = np.zeros((n, S.MEM, 2)) + pos[:, None, :]; age = np.arange(S.MEM)[None, :]
    traj = np.zeros((n, S.N_STEPS, 2)); Em = E.mean()+1e-12
    for k in range(S.N_STEPS):
        r = np.linalg.norm(pos, axis=1); me = np.where(r < S.R_DENT, S.ME_IN, S.ME_OUT)
        d = pos[:, None, :]-hist; dist = np.linalg.norm(d, axis=2)+1e-9; w = np.exp(-(age+1)/me[:, None])
        G = ((-(S.KF*orig(S.KF*dist))*w)[:, :, None]*d/dist[:, :, None]).sum(1)
        rr = np.maximum(r, 1e-9); ur = pos/rr[:, None]; Fs = np.zeros(n)
        for m, z in enumerate(S.J0Z): Fs += (E[m, k]/Em)*(-orig(z*rr/S.R_OUT))
        Fs = 0.05*Fs - eps*np.minimum(rr/S.R_DENT, 1.0)
        perp = np.stack([-np.sin(th), np.cos(th)], 1)
        th = th + 0.15*((G/(S.KF*10.0))*perp).sum(1) + 0.1*Fs*(ur*perp).sum(1) + 0.08*rng.standard_normal(n)
        pos = pos + S.STEP*np.stack([np.cos(th), np.sin(th)], 1)
        r = np.linalg.norm(pos, axis=1); o = r > S.R_OUT
        if o.any():
            nr = pos[o]/r[o, None]; v = np.stack([np.cos(th[o]), np.sin(th[o])], 1); v = v-2*(v*nr).sum(1)[:, None]*nr
            th[o] = np.arctan2(v[:, 1], v[:, 0]); pos[o] = nr*S.R_OUT*0.999
        hist = np.roll(hist, 1, axis=1); hist[:, 0, :] = pos; traj[:, k] = pos
    return traj
N = 120; base = S.metric_D(walk_inj(0.0, 31, N)); sd = float(base.std(ddof=1))
rows = []; rng = np.random.default_rng(5)
for eps in (0.002, 0.005, 0.01, 0.02, 0.05, 0.1, 0.25):
    Di = S.metric_D(walk_inj(eps, 32, N)); hits = 0
    for rep in range(40):
        a = rng.choice(Di, 10, replace=False); b = rng.choice(base, 10, replace=False)
        obs = abs(a.mean()-b.mean()); z = np.concatenate([a, b]); c = 0
        for _ in range(799):
            rng.shuffle(z); c += abs(z[:10].mean()-z[10:].mean()) >= obs
        hits += (c+1)/800 < 0.0125
    rows.append(dict(eps_rad_per_bounce_scale=eps, delta_D=float(Di.mean()-base.mean()), delta_D_over_run_sd=float((Di.mean()-base.mean())/sd), power_10_runs_per_arm_alpha_0p0125=hits/40))
out = dict(what="Corrected injection-recovery: HYPOTHETICAL smooth inward heading bias inside the dent with strength eps (same units as the song-forcing term, whose gamma is 0.05). Independent seeds for base and injected arms, 120 runs each, subsampled 10 vs 10.",
           run_sd_D=sd, base_mean_D=float(base.mean()), rows=rows,
           mde_rule="Minimum detectable epsilon = smallest eps with power >= 0.8 at 10 runs per arm.",
           mde=next((r["eps_rad_per_bounce_scale"] for r in rows if r["power_10_runs_per_arm_alpha_0p0125"] >= 0.8), None),
           supersedes="injection_recovery_10runs and mic_comparison in DROPLET-DETECTOR-RESULTS-.json (the first used a template that averages to ~0 and different seeds; the mic sentence was an unsupported estimate and is withdrawn).")
p = SL/"DROPLET-DETECTOR-INJECTION-V2-.json"
fd = os.open(p, os.O_WRONLY|os.O_CREAT|os.O_TRUNC, 0o600); os.write(fd, json.dumps(out, indent=1).encode()); os.close(fd)
print(json.dumps(out, indent=1))
