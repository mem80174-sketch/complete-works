#!/usr/bin/env python3
"""Faithful reconstruction of the BAO-REWIND generator (bao_rewind_song.py).
Uses the same mapping, timing, and residual-scan formula.
hold_glide: the frequency scale at the 8-10 s hold (original = 0.5).
"""
import numpy as np, os, subprocess
from scipy.ndimage import uniform_filter1d
from scipy.io import wavfile

HERE = os.path.dirname(os.path.abspath(__file__))
Z = np.load(os.path.join(HERE, "bao_rewind_song_arrays.npz"))
k, Ppre, Ppost, zslice = Z["k"], Z["Ppre"], Z["Ppost"], Z["z20inj_slice48"]
sm = lambda P: uniform_filter1d(np.log(P), 15, mode="nearest")
wig = lambda P: np.exp(np.log(P) - sm(P))
wpre, wpost = wig(Ppre), wig(Ppost)
FS = 44100
# k -> 110-880 Hz, logarithmic in k (original formula)
f0 = 110 * (880 / 110) ** ((np.log(k) - np.log(k[0])) / (np.log(k[-1]) - np.log(k[0])))

def tone(w, dur, glide0, glide1):
    t = np.arange(int(dur * FS)) / FS
    out = np.zeros_like(t)
    gl = glide0 + (glide1 - glide0) * t / dur
    for i in range(len(k)):
        if np.ndim(w) == 1:
            a = max(w[i] - 0.85, 0.0)
        else:
            a = np.maximum(np.interp(t / dur, np.linspace(0, 1, w.shape[0]), w[:, i]) - 0.85, 0.0)
        out += a * np.sin(2 * np.pi * np.cumsum(f0[i] * gl) / FS)
    return out

def residual_scan(dur=4.0):
    # identical formula to the original: env from |z| of slice 48, pitch 220+440*env,
    # gated by sin(2 pi 4 t) > 0. Intentionally uses sin(2 pi f(t) t), not an integral, as the original does.
    sl = np.abs(zslice)
    row = sl.mean(axis=0)
    row = (row - row.min()) / (np.ptp(row) + 1e-9)
    t = np.arange(int(dur * FS)) / FS
    env = np.interp(t / dur, np.linspace(0, 1, len(row)), row)
    return env * np.sin(2 * np.pi * (220 + 440 * env) * t) * (np.sin(2 * np.pi * 4 * t) > 0)

def render(hold_glide=0.5, end_glide=1.0, start_glide=1.0):
    """Rewind start_glide -> hold_glide (8s), hold 2s, replay hold_glide -> end_glide (8s), scan 4s unchanged."""
    tm = np.linspace(0, 1, 9)[:, None]
    Wrew = (1 - tm) * wpre[None, :] + tm * wpost[None, :]
    Wrep = Wrew[::-1]
    rew = tone(Wrew, 8.0, start_glide, hold_glide)
    hold = tone(wpost, 2.0, hold_glide, hold_glide)
    rep = tone(Wrep, 8.0, hold_glide, end_glide)
    scan = residual_scan(4.0)
    x = np.concatenate([rew, hold, rep, scan])
    x = x / (np.abs(x).max() + 1e-9) * 0.7
    fade = int(0.05 * FS)
    x[:fade] *= np.linspace(0, 1, fade)
    x[-fade:] *= np.linspace(1, 0, fade)
    return x

def write_wav_mp3(x, wav_path, bitrate="128k"):
    wavfile.write(wav_path, FS, (x * 32767).astype(np.int16))
    mp3 = wav_path.replace(".wav", ".mp3")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav_path, "-b:a", bitrate, mp3], check=True)
    return mp3

if __name__ == "__main__":
    x = render(0.5)
    print("duration", len(x)/FS, "peak", np.abs(x).max())
    write_wav_mp3(x, os.path.join(HERE, "baseline-recon.wav"))
