#!/usr/bin/env python3
"""BAO-REWIND song bonus (): sonification of the twin-mock rewind and replay. A DETERMINISTIC MAPPING of twin-mock arrays (twin-results/bao_rewind_arrays.npz), not a measurement of the real sky and not evidence for anything. Mapping: wavenumber k (0.023-0.35 h/Mpc) -> pitch 110-880 Hz (log); partial amplitude = BAO wiggle contrast P/P_smooth; time 0-8 s REWIND (growth path D 1 -> 0: spectrum morphs from pre- to post-reconstruction while pitch glides down), 8-10 s hold at 'early universe', 10-18 s forward REPLAY (back to the observed spectrum), 18-22 s residual-map scan (a density slice's |z| residual read as a rhythm). The injected-anomaly region was NOT recovered by the replay residual (see bao_rewind.json), and this track says nothing about that."""
import numpy as np, os, json, subprocess
from scipy.io import wavfile
from scipy.ndimage import uniform_filter1d
HERE = os.path.dirname(os.path.abspath(__file__)); P = os.path.normpath(os.path.join(HERE, "..")); z = np.load(os.path.join(HERE, "twin-results", "bao_rewind_arrays.npz"))
k, Ppre, Ppost, D, S, z20, z20i = z["k"], z["Ppre"], z["Ppost"], z["path_D"], z["path_S"], z["z20"], z["z20inj"]
sm = lambda P: uniform_filter1d(np.log(P), 15, mode="nearest"); wig = lambda P: np.exp(np.log(P) - sm(P))        # contrast around 1
wpre, wpost = wig(Ppre), wig(Ppost); fs = 44100; f = 110 * (880 / 110) ** ((np.log(k) - np.log(k[0])) / (np.log(k[-1]) - np.log(k[0])))
def tone(w, dur, glide0, glide1, ph=None):
    t = np.arange(int(dur * fs)) / fs; out = np.zeros_like(t); gl = glide0 + (glide1 - glide0) * t / dur
    for i in range(len(k)):
        if np.ndim(w) == 1: a = max(w[i] - 0.85, 0.0)
        else: a = np.maximum(np.interp(t / dur, np.linspace(0, 1, w.shape[0]), w[:, i]) - 0.85, 0.0)
        out += a * np.sin(2 * np.pi * np.cumsum(f[i] * gl) / fs)
    return out
tm = np.linspace(0, 1, 9)[:, None]
Wrew = (1 - tm) * wpre[None, :] + tm * wpost[None, :]; Wrep = Wrew[::-1]
rew = tone(Wrew, 8.0, 1.0, 0.5, [np.zeros(1)] * len(k)); hold = tone(wpost, 2.0, 0.5, 0.5, [np.zeros(1)] * len(k)); rep = tone(Wrep, 8.0, 0.5, 1.0, [np.zeros(1)] * len(k))
# residual scan: central slice |z| of the clean replay residual as a rhythmic pulse train
sl = np.abs(z20i[48]); row = sl.mean(axis=0); row = (row - row.min()) / (np.ptp(row) + 1e-9); t = np.arange(int(4 * fs)) / fs; env = np.interp(t / 4, np.linspace(0, 1, len(row)), row); scan = env * np.sin(2 * np.pi * (220 + 440 * env) * t) * (np.sin(2 * np.pi * 4 * t) > 0)
x = np.concatenate([rew, hold, rep, scan]); x = x / (np.abs(x).max() + 1e-9) * 0.7; fade = int(0.05 * fs); x[:fade] *= np.linspace(0, 1, fade); x[-fade:] *= np.linspace(1, 0, fade)
w = os.path.join(P, "PUBLIC-BAO-REWIND-.wav"); wavfile.write(w, fs, (x * 32767).astype(np.int16)); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", w, "-b:a", "128k", w.replace(".wav", ".mp3")], check=False)
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig, ax = plt.subplots(2, 2, figsize=(11, 8)); ax[0, 0].plot(k, wpre, label="before reconstruction (twin mock)"); ax[0, 0].plot(k, wpost, label="after (rewind)"); ax[0, 0].set_xlabel("k [h/Mpc]"); ax[0, 0].set_ylabel("P/P_smooth (BAO wiggles)"); ax[0, 0].legend(fontsize=8); ax[0, 0].set_title("rewind sharpens the wiggles (cf. Eisenstein 2007; Padmanabhan 2012)", fontsize=9)
ax[0, 1].plot(D, S, "o-"); ax[0, 1].set_xlabel("growth path D (1 = today, 0 = initial)"); ax[0, 1].set_ylabel("modelled damping scale [Mpc/h]"); ax[0, 1].set_title("modelled, not fitted: Sigma ~ D", fontsize=9)
im = ax[1, 0].imshow(z20[48], origin="lower", cmap="RdBu_r", vmin=-4, vmax=4, extent=[0, 1000, 0, 1000]); ax[1, 0].set_title("replay residual z (twin mock, R=20 Mpc/h), slice", fontsize=9); plt.colorbar(im, ax=ax[1, 0]); ax[1, 0].set_xlabel("Mpc/h")
im = ax[1, 1].imshow(z20i[48], origin="lower", cmap="RdBu_r", vmin=-4, vmax=4, extent=[0, 1000, 0, 1000]); ax[1, 1].plot([500], [500], "k+", ms=14); ax[1, 1].set_title("with injected +50% sphere (+ = true centre): NOT recovered", fontsize=9); plt.colorbar(im, ax=ax[1, 1]); ax[1, 1].set_xlabel("Mpc/h")
fig.suptitle("BAO-REWIND twin: sonified. Track = 0-8 s rewind, 8-10 s hold, 10-18 s replay, 18-22 s residual scan. Analysis of MOCKS; no real-sky claim."); plt.tight_layout(); plt.savefig(os.path.join(P, "PUBLIC-BAO-REWIND-.png"), dpi=120)
json.dump(dict(label="sonification of twin-mock arrays, deterministic mapping, no measurement", pitch_Hz_range=[float(f[0]), float(f[-1])], seconds=float(len(x) / fs), segments=dict(rewind="0-8 s", hold="8-10 s", replay="10-18 s", residual_scan="18-22 s")), open(os.path.join(P, "PUBLIC-BAO-REWIND-.json"), "w"), indent=1)
print(len(x) / fs, f[0], f[-1])
