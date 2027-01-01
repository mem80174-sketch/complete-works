"""NOISE-SONG (from the 45 residuals + 5 flags) with measurements, plus stems: PULSE-PERCUSSION, BULLET-HIT, VOLLEY. Main renders use round + TPDF dither."""
import json, math, os, sys, wave, subprocess
from pathlib import Path
import numpy as np
from scipy import signal
PUB = Path("PUBLIC-SONG"); RES = PUB/"residuals"; NS = PUB/"noise-song"; NS.mkdir(exist_ok=True); SR = 44100; n = 60*SR; t = np.arange(n)/SR
TEMPO = 1.58208; rng = np.random.default_rng(44650)
def wav(path, L, R, seed=1):
    r = np.random.default_rng(seed)
    q = lambda x: np.clip(np.round(np.clip(x, -1, 1)*32767 + r.uniform(-.5, .5, len(x)) + r.uniform(-.5, .5, len(x))), -32767, 32767).astype(np.int16)
    tmp = str(path)+".tmp.wav"
    with wave.open(tmp, "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(np.stack([q(L), q(R)], 1).tobytes)
    os.replace(tmp, path); os.chmod(path, 0o600)
    mp3 = str(path)[:-4]+".mp3"; subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(path), "-q:a", "2", "-f", "mp3", mp3+".tmp.mp3"], check=True); os.replace(mp3+".tmp.mp3", mp3); os.chmod(mp3, 0o600)
def norm(L, R, db=-3): s = 10**(db/20)/max(np.abs(L).max, np.abs(R).max, 1e-12); return L*s, R*s
def fade(x, a=1.0): m = int(a*SR); e = np.ones(len(x)); e[:m] = np.linspace(0, 1, m); e[-m:] = np.linspace(1, 0, m); return x*e
files = sorted(f for f in RES.glob("RESIDUAL-*.npy")); C = json.load(open(PUB/"deep-dig/DD-PART-C-CROSS-.json"))
full = np.load(RES/"RESIDUAL-FULLMIX-.npy", mmap_mode="r")[:SR*20].astype(float); full /= full.std+1e-12
voices = []
for f in files:
    x = np.load(f, mmap_mode="r")[:SR*20].astype(float); 
    if x.std == 0: continue
    x = x/x.std; nm = f.stem.replace("RESIDUAL-", "").replace("-", "")
    rho = float(np.corrcoef(x, full)[0, 1]); bic = C["bicoherence"].get(nm, {}).get("max", 0.002)
    voices.append((nm, x, rho, bic))
def build(locked, src):
    L = np.zeros(n); R = np.zeros(n)
    for i, (nm, x, rho, bic) in enumerate(src):
        pan = 0.5 + 0.45*np.tanh(8*rho) * (1 if i % 2 else -1)       # residual coherence -> stereo position
        aud = signal.resample_poly(x[:15*SR], 4, 1)[:n]               # audification: 15 s stretched to 60 s (two octaves down)
        b, a = signal.butter(2, [60/(SR/2), 4000/(SR/2)], "band"); aud = signal.lfilter(b, a, aud)
        g = np.zeros(n); gl = int(0.06*SR); win = np.hanning(gl)
        hits = (np.arange(0, 60, 1/TEMPO) if locked else np.sort(rng.uniform(0, 59.8, 40)))
        for h in hits:
            i0 = int(h*SR) + (0 if locked else 0); s0 = rng.integers(0, len(x)-gl)
            if i0+gl < n: g[i0:i0+gl] += x[s0:s0+gl]*win
        harm = (1+200*bic)                                            # bicoherence -> harmonic emphasis
        v = 0.02*aud + 0.05*g*harm
        L += v*(1-pan); R += v*pan
    # spectral freeze of the full-mix residual (1 s magnitude, fresh phases per frame)
    mag = np.abs(np.fft.rfft(full[:SR])); fr = np.zeros(n); hop = SR//4
    for s0 in range(0, n-SR, hop): fr[s0:s0+SR] += np.fft.irfft(mag*np.exp(2j*np.pi*rng.random(len(mag))), SR)*np.hanning(SR)
    fr /= np.abs(fr).max+1e-12; L += 0.15*fr; R += 0.15*fr
    for k, tf in enumerate((12, 24, 36, 48, 54)):                    # 5 ODD-FINDER flags as short motifs (all explained: artifact / by-design)
        i0 = int(tf*SR); m = int(0.8*SR); tt = np.arange(m)/SR; mot = np.sin(2*np.pi*(220*2**(k/5))*tt)*np.exp(-tt*4)*0.3
        L[i0:i0+m] += mot*(k % 2); R[i0:i0+m] += mot*(1-k % 2)
    return norm(fade(L), fade(R))
Lf, Rf = build(False, voices); wav(NS/"PUBLIC-NOISE-SONG-.wav", Lf, Rf, 1)
Lt, Rt = build(True, voices); wav(NS/"PUBLIC-NOISE-SONG-TEMPO-LOCKED-.wav", Lt, Rt, 2)
def surrogate(x): X = np.fft.rfft(x); return np.fft.irfft(np.abs(X)*np.exp(2j*np.pi*rng.random(len(X))), len(x))
sur = [(nm, surrogate(x), rho, bic) for nm, x, rho, bic in voices]
Ls, Rs = build(False, sur); h = n//2
Lab = np.concatenate([Lf[:h], Ls[h:]]); Rab = np.concatenate([Rf[:h], Rs[h:]]); wav(NS/"PUBLIC-NOISE-SONG-AB-NOISE-VS-SURROGATE-.wav", *norm(Lab, Rab), 3)
# ---------- measurements ----------
def higuchi(x, kmax=10):
    N = len(x); Lk = []
    for k in range(1, kmax+1):
        Lm = [np.abs(np.diff(x[m::k])).sum*(N-1)/((len(x[m::k])-1)*k)/k for m in range(k)]
        Lk.append(np.mean(Lm))
    return float(-np.polyfit(np.log(np.arange(1, kmax+1)), np.log(Lk), 1)[0])
def chroma(x):
    f, P = signal.welch(x, SR, nperseg=8192); c = np.zeros(12); ok = (f > 50) & (f < 5000)
    pc = (np.round(12*np.log2(f[ok]/440.0)) % 12).astype(int); np.add.at(c, pc, P[ok]); return c/c.sum
def mfcc(x, nm=26, nc=13):
    f, P = signal.welch(x, SR, nperseg=4096); mel = lambda hz: 2595*np.log10(1+hz/700); edges = 700*(10**(np.linspace(mel(30), mel(16000), nm+2)/2595)-1)
    E = np.array([P[(f >= edges[i]) & (f < edges[i+2])].sum+1e-20 for i in range(nm)]); from scipy.fft import dct; return dct(np.log(E), norm="ortho")[:nc].tolist
def measure(x):
    f, P = signal.welch(x, SR, nperseg=8192); ok = (f > 20) & (f < 16000); Pn = P[ok]/P[ok].sum
    ac = np.correlate(x[:SR*4:4], x[:SR*4:4], "full"); ac = ac[len(ac)//2:]/ac[len(ac)//2]; lag = int(SR/4/TEMPO)
    return dict(spectral_flatness=float(np.exp(np.mean(np.log(P[ok]+1e-30)))/np.mean(P[ok])), crest_factor_dB=float(20*np.log10(np.abs(x).max/x.std)),
                color_alpha_1_over_f=float(-np.polyfit(np.log(f[ok]), np.log(P[ok]+1e-30), 1)[0]), spectral_entropy_bits=float(-(Pn*np.log2(Pn+1e-30)).sum/np.log2(len(Pn))),
                higuchi_fd=higuchi(x[::8][:40000]), autocorr_at_tempo_lag=float(ac[lag]) if lag < len(ac) else None, mfcc=mfcc(x), chroma=chroma(x).tolist)
main = np.load(PUB/"v3/compose_v3_L.tmp.npy")
M = {"free": measure(Lf+Rf), "tempo_locked": measure(Lt+Rt), "surrogate_half": measure(Ls+Rs), "main_song_v3": measure(main)}
cm = np.array(M["main_song_v3"]["chroma"])
for k in ("free", "tempo_locked", "surrogate_half"): M[k]["chroma_consonance_with_main_cosine"] = float(np.dot(cm, M[k]["chroma"])/np.linalg.norm(cm)/np.linalg.norm(M[k]["chroma"]))
M["note"] = "The residuals are near-white quantization noise (DEEP-DIG found no unexplained structure); the noise song is art made from that noise. Free vs surrogate differences are expected to be small, which is itself the honest result."
M["credit"] = "the project, with the AI assistant review (Project-tooling Bot)"
fd = os.open(str(NS/"NOISE-SONG-MEASURES-.json"), os.O_WRONLY|os.O_CREAT|os.O_TRUNC, 0o600); os.write(fd, json.dumps(M, indent=1).encode); os.close(fd)
# ---------- stems: pulse percussion, bullet hit, volley ----------
L = np.zeros(n); R = np.zeros(n)
for i, tb in enumerate(np.arange(0.5, 59.5, 1/TEMPO)):
    i0 = int(tb*SR); m = int(0.05*SR); tt = np.arange(m)/SR; ping = np.sin(2*np.pi*(40000/256)*tt)*np.exp(-tt*120) + 0.4*np.sin(2*np.pi*(41000/128)*tt)*np.exp(-tt*200)
    L[i0:i0+m] += ping*(0.6 if i % 2 else 1.0); R[i0:i0+m] += ping*(1.0 if i % 2 else 0.6)
wav(PUB/"PUBLIC-STEM-PULSE-PERCUSSION-.wav", *norm(fade(L), fade(R)), 11)
L = np.zeros(n); R = np.zeros(n)
for k, tb in enumerate(np.arange(2, 58, 4.0)):
    i0 = int(tb*SR); m = int(0.4*SR); tt = np.arange(m)/SR
    crack = np.diff(np.exp(-((tt-0.002)/0.0004)**2), prepend=0)*40; thump = np.sin(2*np.pi*55*tt)*np.exp(-tt*12)*0.5
    pan = (k % 7)/6.0; hit = crack + thump
    # chain 'tick-tick' precursor: 21 balls rolling the pulse down the chain
    for b in range(21): j = i0 - int((21-b)*0.00025*SR); L[j:j+30] += 0.02*np.hanning(30)*(1-pan); R[j:j+30] += 0.02*np.hanning(30)*pan
    L[i0:i0+m] += hit*(1-pan); R[i0:i0+m] += hit*pan
wav(PUB/"PUBLIC-STEM-BULLET-HIT-.wav", *norm(fade(L), fade(R)), 12)
notes = [41, 18*4, 7*32, 9*16, 13*16, 55, 89, 144, 233, 377, 610, 987, 110, 165, 247.5, 330]
L = np.zeros(n); R = np.zeros(n)
for k, fq in enumerate(notes):                                         # first half: serial, one by one, full strength
    i0 = int((1+k*1.7)*SR); m = int(1.2*SR); tt = np.arange(m)/SR; s = np.sin(2*np.pi*fq*tt)*np.exp(-tt*3); pan = k/15
    L[i0:i0+m] += s*(1-pan); R[i0:i0+m] += s*pan
for v in range(4):                                                      # second half: volley, all 16 at once, each 1/16 of the power (honest hologram split)
    i0 = int((32+v*6.5)*SR); m = int(3*SR); tt = np.arange(m)/SR
    for k, fq in enumerate(notes):
        s = np.sin(2*np.pi*fq*tt)*np.exp(-tt*1.5)/4.0; pan = k/15; L[i0:i0+m] += s*(1-pan); R[i0:i0+m] += s*pan
wav(PUB/"PUBLIC-STEM-VOLLEY-.wav", *norm(fade(L), fade(R)), 13)
print(json.dumps({k: {kk: vv for kk, vv in M[k].items if kk not in ("mfcc", "chroma")} for k in ("free", "tempo_locked", "surrogate_half", "main_song_v3")}, indent=1))
