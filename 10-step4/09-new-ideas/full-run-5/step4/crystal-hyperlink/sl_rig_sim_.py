"""SCIENCE LAYER rig simulation (reduced models of known physics). Frozen plan: PUBLIC-SONG/science-layer/SCIENCE-LAYER-PREREG.md."""
import json, math, os, wave, time
from pathlib import Path
import numpy as np
from scipy import signal, special, stats
from scipy.fft import rfft, irfft
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
SL = Path("PUBLIC-SONG/science-layer")
CREDIT = "the project, with the AI assistant review (Project-tooling Bot)"
SR = 44100
LAM_F = 4.75e-3; KF = 2*math.pi/LAM_F          # Harris et al. 2013 (20 cSt, 80 Hz)
R_DENT, R_OUT = 0.020, 0.060
F_BOUNCE = 40.0                                  # walkers bounce at f/2 for 80 Hz drive
U0 = 0.010                                       # ~10 mm/s walking speed (Bush 2015 range)
STEP = U0 / F_BOUNCE
N_STEPS = 2000                                   # 50 s per run
MEM = 60                                         # bounces of wave memory kept (truncation)
ME_IN, ME_OUT = 25.0, 18.0                       # memory (bounces): deeper dent -> longer memory
BANDS = [(40, 60), (60, 80), (80, 100), (100, 130), (130, 160)]
J0Z = special.jn_zeros(0, len(BANDS))

def load_mono(p):
    with wave.open(str(p)) as w:
        x = np.frombuffer(w.readframes(w.getnframes), dtype=np.int16).reshape(-1, w.getnchannels).astype(float)
    return x.mean(1) / 32767.0

def scramble(x, rng):
    X = rfft(x); ph = rng.uniform(0, 2*np.pi, len(X)); ph[0] = 0
    return irfft(np.abs(X)*np.exp(1j*ph), n=len(x))

def band_env(x, nsteps=N_STEPS):
    """Per-bounce band energy (song coupling to dish modes); same for x and -x by construction."""
    out = []
    hop = int(SR / F_BOUNCE)
    need = nsteps*hop
    xx = np.resize(x, need) if len(x) < need else x[:need]
    for lo, hi in BANDS:
        sos = signal.butter(4, [lo, hi], btype="band", fs=SR, output="sos")
        y = signal.sosfilt(sos, xx)
        e = np.sqrt((y.reshape(nsteps, hop)**2).mean(1))
        out.append(e)
    E = np.array(out)
    return E

def walkers(E, n_runs, rng, gamma=0.6, eps_inject=0.0, turn_noise=0.08):
    """Constant-speed walkers steered by own wave memory + song mode forcing. Vectorized over runs."""
    pos = rng.uniform(-1, 1, (n_runs, 2)) * R_OUT * 0.6
    th = rng.uniform(0, 2*np.pi, n_runs)
    hist = np.zeros((n_runs, MEM, 2)) + pos[:, None, :]
    age = np.arange(MEM)[None, :]
    traj = np.zeros((n_runs, N_STEPS, 2))
    Emean = E.mean + 1e-12
    for n in range(N_STEPS):
        r = np.linalg.norm(pos, axis=1)
        me = np.where(r < R_DENT, ME_IN, ME_OUT)
        d = pos[:, None, :] - hist
        dist = np.linalg.norm(d, axis=2) + 1e-9
        w = np.exp(-(age+1) / me[:, None])
        # gradient of sum J0(k|x-x_m|): -k J1 * unit vector
        g = (-(KF*special.j1(KF*dist))*w)[:, :, None] * d / dist[:, :, None]
        G = g.sum(1)
        # song forcing on radial dish modes J0(j0m r / R_OUT): gradient radial
        rr = np.maximum(r, 1e-9); ur = pos / rr[:, None]
        Fs = np.zeros(n_runs)
        for m, z in enumerate(J0Z):
            Fs += (E[m, n] / Emean) * (-(z/R_OUT)*special.j1(z*rr/R_OUT))
        Fs = gamma * Fs * LAM_F
        if eps_inject:
            Fs += eps_inject * (-(KF)*special.j1(KF*rr)) * (rr < R_DENT) * LAM_F
        F = G * 0.02 * LAM_F + Fs[:, None]*ur
        # torque: perpendicular component of force turns heading
        hvec = np.stack([np.cos(th), np.sin(th)], 1); perp = np.stack([-np.sin(th), np.cos(th)], 1)
        th = th + (F*perp).sum(1)/LAM_F*0.5 + turn_noise*rng.standard_normal(n_runs)
        pos = pos + STEP*np.stack([np.cos(th), np.sin(th)], 1)
        # specular reflection at outer wall
        r = np.linalg.norm(pos, axis=1); out = r > R_OUT
        if out.any:
            nrm = pos[out]/r[out, None]
            v = np.stack([np.cos(th[out]), np.sin(th[out])], 1)
            v = v - 2*(v*nrm).sum(1)[:, None]*nrm
            th[out] = np.arctan2(v[:, 1], v[:, 0]); pos[out] = nrm*R_OUT*0.999
        hist = np.roll(hist, 1, axis=1); hist[:, 0, :] = pos
        traj[:, n] = pos
    return traj

def metric_D(traj):
    r = np.linalg.norm(traj, axis=2)
    a_in = math.pi*R_DENT**2; a_out = math.pi*(R_OUT**2 - R_DENT**2)
    din = (r < R_DENT).mean(1)/a_in; dout = (r >= R_DENT).mean(1)/a_out
    return (din - dout)/(din + dout)

def perm_p(a, b, rng, n=5000):
    obs = abs(a.mean-b.mean); z = np.concatenate([a, b]); k = len(a); c = 0
    for _ in range(n):
        rng.shuffle(z); c += abs(z[:k].mean-z[k:].mean) >= obs
    return (c+1)/(n+1)
