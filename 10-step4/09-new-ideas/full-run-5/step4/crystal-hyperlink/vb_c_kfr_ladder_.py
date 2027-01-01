"""KNOWN-FAINT-REFERENCE (truncation residual) recovery ladder: digital pipeline, acoustic bright port, acoustic dark port (still-point null with leak budget). 6 dB steps until recovery fails."""
import json, math, os, sys, wave
from pathlib import Path
import numpy as np
from scipy.fft import rfft, irfft
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
VB = Path("PUBLIC-SONG/virtual-bench"); V3 = Path("PUBLIC-SONG/v3"); SR = 44100; SEED = 44610
rng = np.random.default_rng(SEED)
def wnew(p, b):
    fd = os.open(str(p), os.O_WRONLY|os.O_CREAT|os.O_TRUNC, 0o600); os.write(fd, b if isinstance(b, bytes) else b.encode()); os.close(fd)
L = np.load(V3/"compose_v3_L.tmp.npy"); Rr = np.load(V3/"compose_v3_R.tmp.npy")
# (0) KNOWN-FAINT-REFERENCE file: deliberate truncating quantizer, kept beside the round+TPDF main render
kfr = Path(V3/"KNOWN-FAINT-REFERENCE-TRUNCATED-V3-.wav")
if not kfr.exists():
    q = lambda x: np.clip(x*32767, -32768, 32767).astype(np.int16)  # truncation toward zero (the old bug, kept on purpose)
    tmp = str(kfr)+".tmp.wav"
    with wave.open(tmp, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(np.stack([q(L), q(Rr)], 1).tobytes())
    os.replace(tmp, kfr); os.chmod(kfr, 0o600)
x_full = L.astype(np.float64)
e_tr = np.clip(x_full*32767, -32768, 32767).astype(np.int16)/32767 - x_full
p_full = -0.5*np.sign(x_full)/32767
corr_native = float(np.corrcoef(e_tr, np.sign(x_full))[0, 1])
a_native_fit = float(np.dot(e_tr, p_full)/np.dot(p_full, p_full))
# 20 s excerpt for the acoustic ladders
n = 20*SR; i0 = 20*SR; x = x_full[i0:i0+n]; p = p_full[i0:i0+n]
seg = SR
def finder(r, x, p):
    """Per-1 s segment nuisance fit [x, x^3]; template projected out of nuisance; global a estimate (1.0 = native KFR level)."""
    ns = len(x)//seg; num = den = 0.0
    for s in range(ns):
        sl = slice(s*seg, (s+1)*seg); A = np.stack([x[sl], x[sl]**3], 1)
        Q, _ = np.linalg.qr(A)
        pp = p[sl] - Q@(Q.T@p[sl]); rp = r[sl] - Q@(Q.T@r[sl])
        num += pp@rp; den += pp@pp
    return num/den, den
def smooth_complex(nf, knots, sd):
    kk = rng.normal(0, sd, knots) + 1j*rng.normal(0, sd, knots)
    return np.interp(np.linspace(0, knots-1, nf), np.arange(knots), kk.real) + 1j*np.interp(np.linspace(0, knots-1, nf), np.arange(knots), kk.imag)
X = rfft(x); f = np.fft.rfftfreq(n, 1/SR); xr = np.sqrt(np.mean(x**2)); xm = np.max(np.abs(x))
def residual(port, a):
    if port == "digital":
        y = x + a*p
        d = np.round(y*32767 + rng.uniform(-.5, .5, n) + rng.uniform(-.5, .5, n))/32767
        return d - x
    room = 10**(-59/20)*xr*rng.standard_normal(n)
    if port == "bright":
        Eu = smooth_complex(len(f), 64, 3e-3/math.sqrt(2))                     # unknown transfer-calibration error (-50 dB)
        dtau = 0.5/343*0.05/293; Ed = rng.normal(0, 3e-4) + 1j*2*np.pi*f*rng.normal(0, dtau)  # sensitivity + full-path temperature drift
        lin = irfft(X*(Eu+Ed), n); h3, h5 = rng.normal(0, 3e-4), rng.normal(0, 1e-4)
        adc = 10**(-83/20)*xr*rng.standard_normal(n)
    else:  # dark port: leak known to 3e-3 of itself, plus absolute drifts that do not scale with the null
        leak0 = 10**(-29.6/20)
        Eu = leak0*smooth_complex(len(f), 64, 3e-3/math.sqrt(2))
        dtau = 0.5/343*0.05/(2*293); Ed = rng.normal(0, 3e-4) + 1j*2*np.pi*f*rng.normal(0, dtau) + smooth_complex(len(f), 64, 1e-3/math.sqrt(2))  # amp drift, differential temp drift, reflection drift
        lin = irfft(X*(Eu+Ed), n); h3, h5 = 0.2*rng.normal(0, 3e-4), 0.2*rng.normal(0, 1e-4)
        adc = 10**(-69/20)*xr*rng.standard_normal(n)
    dist = h3*xm*(x/xm)**3 + h5*xm*(x/xm)**5
    return lin + dist + room + adc + a*p
out = dict(what="KNOWN-FAINT-REFERENCE recovery ladder (1.0 = the native truncation residual: -0.5 LSB x sign(signal), about 1.5e-5 of full scale).",
           native=dict(corr_truncation_error_with_sign_signal=corr_native, fitted_native_amplitude=a_native_fit, level_re_full_scale_dB=20*math.log10(0.5/32767), level_re_carrier_rms_dB=20*math.log10(0.5/32767/np.sqrt(np.mean(x_full**2)))),
           assumptions="Bright: transfer calibration error -50 dB, 3e-4 sensitivity drift, 0.05 K full-path temperature drift, speaker distortion unknowns h3 3e-4 and h5 1e-4 (h5 not in the nuisance model), room noise -59 dB re carrier, ADC -83 dB. Dark: 72 Hz room budget null -29.6 dB known to 3e-3 of itself; absolute drifts 3e-4 amplitude, differential temperature, reflection drift -60 dB; distortion difference 20% of bright; mic self-noise -69 dB. Calibration pattern is injected through one speaker so it is not cancelled. 20 s excerpt, per-1 s nuisance fit [x, x^3].",
           rule="Recovered at a level if, in >= 80% of trials, |a_hat|/sd_null > 5 and |a_hat - a| < 0.5 a. Under linearity a_hat(a) = a + a_hat(0), so the null trials define the ladder exactly.", seed=SEED, ports={})
levels_db = np.arange(36, -150, -6.0)
for port, ntr in (("digital", 30), ("bright", 30), ("dark", 30)):
    a0 = np.array([finder(residual(port, 0.0), x, p)[0] for _ in range(ntr)])
    sd = float(np.std(a0, ddof=1)); bias = float(np.mean(a0)); rms = float(np.sqrt(np.mean(a0**2)))
    rows = []
    for L_db in levels_db:
        a = 10**(L_db/20); ah = a + a0
        ok = float(np.mean((np.abs(ah)/max(rms, 1e-30) > 5) & (np.abs(ah-a) < 0.5*a)))
        rows.append(dict(level_dB_re_native=float(L_db), success=ok))
    lim = None
    for r in rows:
        if r["success"] >= 0.8: lim = r["level_dB_re_native"]
        else:
            if lim is not None: break
    out["ports"][port] = dict(null_sd=sd, null_bias=bias, null_rms=rms, rows=rows, recovery_limit_dB_re_native=lim)
    print(port, "sd", sd, "bias", bias, "limit", lim, flush=True)
b, d, g = out["ports"]["bright"]["recovery_limit_dB_re_native"], out["ports"]["dark"]["recovery_limit_dB_re_native"], out["ports"]["digital"]["recovery_limit_dB_re_native"]
out["dark_over_bright_gain_dB"] = (b - d) if (b is not None and d is not None) else None
out["null_depth_dB"] = -29.6
out["honest_note"] = "Dark-port gain is capped by absolute leak drift and room noise, not by the -29.6 dB null; gain equals the null only if every unknown scales with the carrier."
# full-length native digital check (pipeline must recover the real truncation residual)
d_native = e_tr; ah, den = finder(d_native[:60*SR], x_full[:60*SR], p_full[:60*SR])
out["native_full_60s_digital_recovery"] = dict(a_hat=float(ah), note="Finder on the actual truncated render (residual vs float model); 1.0 means full recovery.")
wnew(VB/"KFR-LADDER-RESULTS-.json", json.dumps(out, indent=1, default=float))
fig, ax = plt.subplots(figsize=(8, 4.5))
for port, c in (("digital", "k"), ("bright", "tab:orange"), ("dark", "tab:blue")):
    rr = out["ports"][port]["rows"]; ax.plot([r["level_dB_re_native"] for r in rr], [r["success"] for r in rr], "o-", c=c, label="%s (limit %s dB)" % (port, out["ports"][port]["recovery_limit_dB_re_native"]))
ax.axhline(0.8, ls="--", c="grey"); ax.axvline(0, c="r", alpha=.4); ax.text(0.5, 0.05, "native truncation level", color="r", fontsize=8)
ax.set_xlabel("KNOWN-FAINT-REFERENCE level (dB re native)"); ax.set_ylabel("recovery success fraction"); ax.invert_xaxis(); ax.legend(fontsize=8)
ax.set_title("KFR ladder, 6 dB steps: bright port vs dark port (still-point null, leak budget)\ndark-over-bright gain = %s dB" % out["dark_over_bright_gain_dB"], fontsize=9)
fig.savefig(VB/"KFR-LADDER-BRIGHT-VS-DARK-.png", dpi=125, bbox_inches="tight"); os.chmod(VB/"KFR-LADDER-BRIGHT-VS-DARK-.png", 0o600)
print(json.dumps({k: out[k] for k in ("native", "dark_over_bright_gain_dB", "native_full_60s_digital_recovery")}, indent=1))
