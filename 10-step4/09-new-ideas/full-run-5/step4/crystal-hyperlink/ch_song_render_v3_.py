"""V3 fixed render (v2 kept; v3 also avoids the HIS9/F12 144 Hz same-pan partial cancellation found in the v2 audit) (new files only): the collision fix, TPDF-dither rounding quantizer, consistent residuals,
physical outside-station model (image source + ISO 9613-1 + independent ambient noise). Frozen plan: deep-dig/FIXES-PREREG-ADD-.json."""
import json, math, os, sys, wave, subprocess, gc
from pathlib import Path
import numpy as np
from scipy import signal
sys.path.insert(0, str(Path(__file__).parent))
import ch_song_pipeline_t4460u_main as M
PUB = Path("PUBLIC-SONG"); V2 = PUB / "v3"; RV2 = PUB / "residuals-v3"
for d in (V2, RV2):
    d.mkdir(mode=0o700, exist_ok=True); os.chmod(d, 0o700)
SR = 44100
CREDIT = "the project, with the AI assistant review (Project-tooling Bot)"
PRIV = "the numbers: 41, 18, 7, 9, 13. No date and no origin is recorded."

# ---- F1: collision-avoiding fold for the voices ----
_orig_fold = M.fold_into
_seen = set
def fold_v2(f, lo=80.0, hi=8000.0):
    a, k = _orig_fold(f, lo, hi)
    if lo == 40.0 and hi == 4000.0 and float(f).is_integer and int(f) in M.the:
        while round(a, 9) in _seen:
            a *= 2.0; k += 1
        _seen.add(round(a, 9))
    return a, k
M.render_song.__globals__["fold_into"] = fold_v2

# ---- F3: TPDF dither + rounding quantizer ----
def quantize(x, rng):
    d = (rng.uniform(-0.5, 0.5, x.shape) + rng.uniform(-0.5, 0.5, x.shape))
    q = np.clip(np.round(x*32767.0 + d), -32767, 32767)
    return q.astype(np.int16), q/32767.0 - x

def wnew_bytes(p, b):
    if Path(p).exists: return False
    fd = os.open(str(p), os.O_WRONLY|os.O_CREAT|os.O_EXCL, 0o600); os.write(fd, b); os.close(fd); return True

def write_wav(path, L, R, seed):
    rng = np.random.default_rng(seed)
    qL, eL = quantize(np.clip(L, -1, 1), rng); qR, eR = quantize(np.clip(R, -1, 1), rng)
    tmp = str(path) + ".tmp.wav"
    with wave.open(tmp, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(np.stack([qL, qR], 1).tobytes)
    ok = wnew_bytes(path, Path(tmp).read_bytes); os.remove(tmp)
    mp3 = Path(str(path)[:-4] + ".mp3")
    if not mp3.exists:
        t2 = str(mp3) + ".tmp.mp3"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(path), "-codec:a", "libmp3lame", "-q:a", "2", "-f", "mp3", t2], check=True)
        wnew_bytes(mp3, Path(t2).read_bytes); os.remove(t2)
    return eL, eR

def save_npy(p, a):
    if Path(p).exists: return
    fd = os.open(str(p), os.O_WRONLY|os.O_CREAT|os.O_EXCL, 0o600); os.close(fd); np.save(p, a); os.chmod(p, 0o600)

def fade(n, a=0.5):
    e = np.ones(n); m = int(a*SR); e[:m] *= np.linspace(0, 1, m); e[-m:] *= np.linspace(1, 0, m); return e

def peak(x, db=-3):
    return x * (10**(db/20) / (np.max(np.abs(x)) + 1e-12))

# ---- F2: ISO 9613-1 air absorption (dB/m) ----
def iso9613_alpha(f, T=293.15, hr=50.0, pa=101.325):
    T0, T01, pr = 293.15, 273.16, 101.325
    psat = pr * 10**(-6.8346*(T01/T)**1.261 + 4.6151)
    h = hr * (psat/pr) / (pa/pr)
    frO = (pa/pr)*(24 + 4.04e4*h*(0.02+h)/(0.391+h))
    frN = (pa/pr)*(T/T0)**-0.5*(9 + 280*h*math.exp(-4.170*((T/T0)**(-1/3)-1)))
    f = np.asarray(f, float)
    return 8.686*f**2*((1.84e-11*(pr/pa)*(T/T0)**0.5) + (T/T0)**-2.5*(0.01275*np.exp(-2239.1/T)/(frO+f**2/frO) + 0.1068*np.exp(-3352.0/T)/(frN+f**2/frN)))

def propagate(x, r_direct, r_image, refl=0.9, c=343.0):
    n = len(x); X = np.fft.rfft(x); f = np.fft.rfftfreq(n, 1/SR); k = 2*np.pi*f/c
    a = iso9613_alpha(np.maximum(f, 1.0))
    def leg(r): return np.exp(-1j*k*r) / r * 10**(-a*r/20)
    H = leg(r_direct) + refl*leg(r_image)
    return np.fft.irfft(X*H, n=n), H, f

def ambient(n, rng, level):
    w = rng.standard_normal(n); W = np.fft.rfft(w); f = np.fft.rfftfreq(n, 1/SR); f[0] = f[1]
    pink = np.fft.irfft(W/np.sqrt(f), n=n); brown = np.fft.irfft(W/f, n=n)
    pink /= pink.std; brown /= brown.std
    t = np.arange(n)/SR
    mains = sum(0.3/h*np.sin(2*np.pi*60*h*t + rng.uniform(0, 6.28)) for h in (2, 3, 4))
    y = pink + 0.5*brown + mains
    return level * y / y.std

def main:
    _seen.clear
    _seen.update(round(float(x), 9) for x in (55, 89, 144, 233, 377, 610, 987))  # v3: avoid Fibonacci voices too (HIS9 vs F12 at 144 Hz in v2)
    r = M.render_song
    L, R = r["L"], r["R"]; n = len(L)
    out = {"what": "V3 fixed render", "credit": CREDIT, "fixes_prereg_sha256": open(PUB/"deep-dig/FIXES-PREREG-ADD-.sha256").read.split[0]}
    vt = {v["name"]: dict(f=v["f"], s=v["s"], A=v["A"], fpan=v["fpan"]) for v in r["voices"]}
    out["HIS_v2"] = {k: vt[k] for k in vt if k.startswith("the")}
    # collision audit
    names = list(r["tracks"]); coll = []
    for i in range(len(names)):
        for j in range(i+1, len(names)):
            a, b = r["tracks"][names[i]], r["tracks"][names[j]]
            if np.array_equal(a, b): coll.append([names[i], names[j], "identical"])
            elif np.array_equal(a, -b): coll.append([names[i], names[j], "exact negatives"])
    same_f = [[a, b] for a in vt for b in vt if a < b and abs(vt[a]["f"]-vt[b]["f"]) < 1e-9 and vt[a]["fpan"] == vt[b]["fpan"]]
    silent = [k for k in names if not np.any(r["tracks"][k])]
    out["collision_audit"] = dict(exact_pairs=coll, same_freq_same_pan=same_f, all_zero_voices=silent)
    # compose + inverse
    eL, eR = write_wav(V2/"PUBLIC-COMPOSE-EQUATION-V3-.wav", L, R, 5001)
    write_wav(V2/"PUBLIC-COMPOSE-EQUATION-INVERSE-V3-.wav", -L, -R, 5002)
    np.save(V2/"compose_v3_L.tmp.npy", L); np.save(V2/"compose_v3_R.tmp.npy", R)
    # residuals consistent with the quantizer
    mid = 0.5*(L+R); rng = np.random.default_rng(5003)
    _, e_mid = quantize(np.clip(mid, -1, 1), rng)
    save_npy(RV2/"RESIDUAL-V3-FULLMIX-.npy", e_mid)
    save_npy(RV2/"RESIDUAL-V3-LEFT-WAV-.npy", eL)
    idx = []
    for k, sig in r["tracks"].items:
        v = sig * r["gain"] * M.env_fade(len(sig))
        _, e = quantize(np.clip(v, -1, 1), np.random.default_rng(abs(hash(k)) % 2**32))
        fn = RV2/("RESIDUAL-V3-NOTE-%s-.npy" % k.replace("/", "_")); save_npy(fn, e)
        idx.append(dict(name=k, rms_LSB=float(np.sqrt(np.mean(e**2))*32767), all_zero_voice=bool(not np.any(sig))))
    out["residual_index"] = idx
    f, C = signal.coherence(eL, L, fs=SR, nperseg=8192)
    out["quantizer_check"] = dict(err_rms_LSB=float(np.sqrt(np.mean(eL**2))*32767), expected_rms_LSB=0.5,
                                  coherence_err_vs_signal_50_5000=float(C[(f > 50) & (f < 5000)].mean), null_approx=1/(2*n//8192-1))
    # stems v2
    tr = r["tracks"]
    if "FLOW_song" in tr:
        y = peak(tr["FLOW_song"]*fade(n)); write_wav(V2/"PUBLIC-STEM-FLOW-V3-.wav", y, y, 5010)
    n12 = 12*SR
    for key, nm in [("bubbles", "BUBBLES"), ("element_chord", "ELEMENT-CHORD"), ("mist_chamber", "MIST"), ("harmonica", "HARMONICA")]:
        if key in tr:
            y = peak(tr[key][:n12]*fade(n12, 0.3)); write_wav(V2/("PUBLIC-STEM-%s-12s-V3-.wav" % nm), y, y, 5020+len(nm))
    parts = [tr[k][:n12] for k in ("HI", "Cs133", "Halpha_vis", "Hbeta_vis") if k in tr]
    if parts:
        y = peak(np.sum(parts, 0)*fade(n12, 0.3)); write_wav(V2/"PUBLIC-STEM-BIG-SMALL-12s-V3-.wav", y, y, 5030)
    # finisher stems v2
    import ch_song_finish_t4460u as FN
    drip = FN.make_drip_tracks; dec, srf, _ = FN.make_srf_and_decay
    dmix = peak((drip["mix"] + 0.3*drip["drip_pb"])*fade(n)); write_wav(V2/"PUBLIC-STEM-DRIP-V3-.wav", dmix, dmix, 5040)
    smix = peak((dec+srf)*fade(n)); write_wav(V2/"PUBLIC-STEM-SRF-COUNTER-DECAY-V3-.wav", smix, smix, 5041)
    mist = np.zeros(n); mist[:n12] = tr["mist_chamber"][:n12] if "mist_chamber" in tr else 0
    seq = FN.sequence_stem(drip, peak(mist), peak(tr["FLOW_song"]) if "FLOW_song" in tr else np.zeros(n))
    write_wav(V2/"PUBLIC-STEM-SEQUENCE-MIST-REST-FLOW-V3-.wav", seq, seq, 5042)
    pL = peak((L + 0.35*dmix + 0.25*smix)*fade(n)); pR = peak((R + 0.35*dmix + 0.25*smix)*fade(n))
    write_wav(V2/"PUBLIC-COMPOSE-EQUATION-PLUS-DRIP-V3-.wav", pL, pR, 5043)
    # F2: physical inside/outside stations
    rng = np.random.default_rng(5050)
    h_src = 0.5  # source and mics 0.5 m above the dent floor
    ins, Hin, fax = propagate(mid, 0.5, math.sqrt(0.5**2 + (2*h_src)**2))
    amb_level = 0.1*np.std(ins)*10**(-40/20)  # quiet-room ambient, ~-60 dB re inside signal... recorded for honesty
    st = []
    outs = []
    for s in range(8):
        r_out = 10.0
        o, Ho, _ = propagate(mid, r_out, math.sqrt(r_out**2 + (2*h_src)**2))
        o = o + ambient(n, rng, level=np.std(o)*10**(-20/20))  # 20 dB SNR at outside stations
        outs.append(o)
        pred = np.abs(Ho)**2 / np.maximum(np.abs(Hin)**2, 1e-30)
        fw, Pin = signal.welch(ins, fs=SR, nperseg=8192); _, Po = signal.welch(o, fs=SR, nperseg=8192)
        _, Pamb = signal.welch(o - np.fft.irfft(np.fft.rfft(mid)*Ho, n=n), fs=SR, nperseg=8192)
        predw = np.interp(fw, fax, pred)
        excess = (Po - predw*Pin - Pamb) / (Pamb + predw*Pin) * math.sqrt(2*n//8192 - 1)
        band = (fw > 20) & (fw < 16000)
        _, Cio = signal.coherence(ins, o, fs=SR, nperseg=8192)
        st.append(dict(station=s, rms_ratio_out_over_in=float(np.std(o)/np.std(ins)), max_excess_z=float(np.max(np.abs(excess[band]))),
                       mean_coherence_in_out_50_5000=float(Cio[(fw > 50) & (fw < 5000)].mean)))
    zt = float(__import__("scipy.stats", fromlist=["norm"]).norm.isf(2.87e-7/(8*int(np.sum((np.fft.rfftfreq(8192, 1/SR) > 20) & (np.fft.rfftfreq(8192, 1/SR) < 16000))))))
    out["inside_outside_v2"] = dict(model="point source at dent focus; inside mic 0.5 m; 8 outside stations at 10 m; dent-floor image source (R=0.9); spherical spreading; ISO 9613-1 absorption (20 C, 50% RH); independent pink+brown+mains ambient at 20 dB SNR per outside station. Schumann lines are EM-only and are not in the mic channels.",
                                    stations=st, z_threshold_global_5sigma=zt,
                                    n_flagged=int(sum(s_["max_excess_z"] > zt for s_ in st)),
                                    alpha_dB_per_m_at_1k_4k_10k=[float(v) for v in iso9613_alpha([1000, 4000, 10000])],
                                    old_proxy_status="VOID: the old outside = 0.2 x delayed mid was circular; any inside/outside conclusion from it is withdrawn.")
    # forward vs inverse at an outside station (linear model -> exact sign flip of the song part; ambient independent)
    o_f = outs[0]; o_i, _, _ = propagate(-mid, 10.0, math.sqrt(100 + 1)); o_i = o_i + ambient(n, np.random.default_rng(5099), level=np.std(o_i)*0.1)
    out["forward_inverse_outside"] = dict(sum_rms_over_fwd_rms=float(np.std(o_f + o_i)/np.std(o_f)),
                                          note="The song parts cancel; what is left is the two independent ambient noises (sqrt(2) x 0.1 ~ 0.14 relative). Expected.")
    p = V2/"V3-RENDER-RESULTS-.json"
    wnew_bytes(p, json.dumps(out, indent=1).encode)
    print(json.dumps({k: out[k] for k in ("HIS_v2", "collision_audit", "quantizer_check", "forward_inverse_outside")}, indent=1))
    print(json.dumps(out["inside_outside_v2"], indent=1)[:2500])

if __name__ == "__main__":
    main
