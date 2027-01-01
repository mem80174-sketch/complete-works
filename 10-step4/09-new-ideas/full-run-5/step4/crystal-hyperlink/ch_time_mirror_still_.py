"""TIME-MIRROR, SOURCE-SINK, CPA, STILL-POINT (+BREATH), GHOST-PASS, transmission PNG. New files only. Song layer + sims."""
import json, math, os, wave, subprocess
from pathlib import Path
import numpy as np
from scipy import special, signal
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
PUB = Path("PUBLIC-SONG"); V2 = PUB/"v2"; TM = PUB/"time-mirror"
TM.mkdir(mode=0o700, exist_ok=True); os.chmod(TM, 0o700)
SR = 44100; C0 = 343.0
CREDIT = "the project, with the AI assistant review (Project-tooling Bot)"
PRIV = "the numbers: 41, 18, 7, 9, 13. No date and no origin is recorded."
def wnew(p, b):
    if Path(p).exists: return
    fd = os.open(str(p), os.O_WRONLY|os.O_CREAT|os.O_EXCL, 0o600); os.write(fd, b); os.close(fd)
def wav(path, L, R, seed):
    rng = np.random.default_rng(seed)
    def q(x): return np.clip(np.round(np.clip(x, -1, 1)*32767 + rng.uniform(-.5, .5, len(x)) + rng.uniform(-.5, .5, len(x))), -32767, 32767).astype(np.int16)
    tmp = str(path)+".tmp.wav"
    with wave.open(tmp, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(np.stack([q(L), q(R)], 1).tobytes)
    wnew(path, Path(tmp).read_bytes); os.remove(tmp)
    mp3 = str(path)[:-4]+".mp3"
    if not Path(mp3).exists:
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(path), "-q:a", "2", "-f", "mp3", mp3+".tmp.mp3"], check=True)
        wnew(mp3, Path(mp3+".tmp.mp3").read_bytes); os.remove(mp3+".tmp.mp3")
def png(fig, p):
    tmp = str(p)+".tmp.png"; fig.savefig(tmp, dpi=130, bbox_inches="tight"); plt.close(fig)
    if not Path(p).exists: wnew(p, Path(tmp).read_bytes)
    os.remove(tmp)
def fade(n, a=0.5):
    e = np.ones(n); m = int(a*SR); e[:m] *= np.linspace(0, 1, m); e[-m:] *= np.linspace(1, 0, m); return e
def peak(x, db=-3): return x*(10**(db/20)/(np.max(np.abs(x))+1e-12))
res = {"credit": CREDIT, "principle": "A simulation of known physics cannot show new physics."}

# ---------- (1) TRM refocus map, 2D, ring of 32 transducers ----------
Rr, N = 2.0, 32
ang = np.linspace(0, 2*np.pi, N, endpoint=False); xi = np.stack([Rr*np.cos(ang), Rr*np.sin(ang)], 1)
g = np.linspace(-1.2, 1.2, 241); X, Y = np.meshgrid(g, g); P = np.stack([X, Y], -1)
freqs = np.linspace(150, 1000, 60)
def G2(r, k): return 0.25j*special.hankel1(0, k*np.maximum(r, 1e-4))
I_trm = np.zeros_like(X); I_plain = np.zeros_like(X); I_sink = np.zeros_like(X)
a_sink = None
for f in freqs:
    k = 2*np.pi*f/C0
    g0 = G2(np.linalg.norm(xi, axis=1), k)
    pt = np.zeros_like(X, complex)
    for i in range(N):
        pt += np.conj(g0[i])*G2(np.linalg.norm(P - xi[i], axis=2), k)
    I_trm += np.abs(pt)**2
    I_plain += np.abs(np.conj(g0[0])*G2(np.linalg.norm(P - xi[0], axis=2), k))**2*N  # same total emitted energy, one transducer
    # active sink (de Rosny & Fink 2002): cancel the outgoing part -> keep converging wave, regularized by sink radius lambda/14
    lam = C0/f; rr = np.maximum(np.hypot(X, Y), lam/14)
    conv = np.abs(special.hankel2(0, k*rr))**2
    I_sink += conv/conv.max*np.abs(pt).max**2
def spot(I):
    c = I.shape[0]//2; prof = I[c, :]/I[c, c]; above = np.where(prof >= 0.5)[0]
    return float(g[above.max]-g[above.min])
fc = float(np.average(freqs)); lam_c = C0/fc
mask = np.hypot(X, Y) > 0.3
res["TRM"] = dict(ring_radius_m=Rr, n_transducers=N, band_Hz=[150, 1000], centre_lambda_m=lam_c,
                  refocus_gain_TRM=float(I_trm[120, 120]/I_trm[mask].mean),
                  refocus_gain_plain_reversed=float(I_plain[120, 120]/I_plain[mask].mean),
                  spot_fwhm_TRM_m=spot(I_trm), diffraction_limit_lambda_over_2_m=lam_c/2,
                  spot_fwhm_with_active_sink_m=spot(I_sink),
                  note="Fink 1992 TRM: refocus to ~lambda/2. The active sink (de Rosny & Fink, PRL 89, 124301, 2002) cancels the diverging wave; the spot is then set by the sink size (lambda/14 assumed here, as in their experiment), not by diffraction.")
fig, axs = plt.subplots(1, 3, figsize=(15, 4.5))
for ax, I, t in zip(axs, [I_plain, I_trm, I_sink], ["plain reversed playback (1 source)", "time-reversal mirror (32 ch)", "TRM + active sink"]):
    im = ax.imshow(10*np.log10(I/I.max+1e-12), extent=[g[0], g[-1], g[0], g[-1]], vmin=-30, vmax=0, cmap="inferno", origin="lower")
    ax.set_title(t); ax.set_xlabel("m")
plt.colorbar(im, ax=axs, label="dB re max"); png(fig, TM/"TIME-MIRROR-REFOCUS-MAP-.png")

# ---------- (2) CPA / anti-laser two-port resonator ----------
def cpa(phi, det, gr=1.0, ga=2.0):
    s1, s2 = 1.0, np.exp(1j*phi)
    a = np.sqrt(2*gr)*(s1+s2)/(ga+2*gr - 1j*det)
    o1 = -s1+np.sqrt(2*gr)*a; o2 = -s2+np.sqrt(2*gr)*a
    return 1-(np.abs(o1)**2+np.abs(o2)**2)/2
ph = np.linspace(-np.pi, np.pi, 361); de = np.linspace(-6, 6, 241); PH, DE = np.meshgrid(ph, de)
A = cpa(PH, DE)
rng = np.random.default_rng(7)
res["CPA"] = dict(model="single-mode resonator, two ports, radiative rate gr each, internal loss ga=2gr (CPA condition); Chong, Ge, Cao & Stone PRL 105, 053901 (2010); Wan et al. Science 331, 889 (2011); acoustic CPA versions are published.",
                  absorption_at_CPA=float(cpa(0.0, 0.0)), absorption_odd_input=float(cpa(np.pi, 0.0)),
                  random_phase_control_mean=float(np.mean(cpa(rng.uniform(-np.pi, np.pi, 10000), 0.0))))
fig, ax = plt.subplots(figsize=(6, 4.5)); im = ax.imshow(A, extent=[ph[0], ph[-1], de[0], de[-1]], aspect="auto", origin="lower", cmap="viridis", vmin=0, vmax=1)
ax.set_xlabel("relative phase of the two inputs (rad)"); ax.set_ylabel("detuning (units of gr)"); ax.set_title("Coherent perfect absorber: absorbed fraction"); plt.colorbar(im)
png(fig, TM/"SOURCE-SINK-CPA-ABSORB-.png")
# source vs sink at the focus: imperfect sink amplitude/phase error
errs = [(1.0, 0.0), (0.9, 0.0), (1.0, 0.2), (0.8, 0.3)]
res["source_minus_sink"] = [dict(sink_amp=a, sink_phase_rad=p, absorbed_fraction=float(1-abs(1-a*np.exp(1j*p))**2)) for a, p in errs]

# ---------- (3) STILL-POINT null map (3D free field, two 72 Hz sources in antiphase) ----------
f72 = 72.0; k = 2*np.pi*f72/C0; lam72 = C0/f72; d = 1.0
gx = np.linspace(-2.5, 2.5, 501); XX, YY = np.meshgrid(gx, gx)
r1 = np.hypot(XX+d, YY); r2 = np.hypot(XX-d, YY)
p_single = np.exp(-1j*k*r1)/np.maximum(r1, 0.05)
p_pair = p_single - np.exp(-1j*k*r2)/np.maximum(r2, 0.05)
p_inph = p_single + np.exp(-1j*k*r2)/np.maximum(r2, 0.05)
att = 20*np.log10(np.abs(p_pair)/np.abs(p_single)+1e-12)
c = 250
row = att[c, :]
qz = gx[(row <= -10)]; qz = qz[np.abs(qz) < 1.0]
width10 = float(qz.max-qz.min) if len(qz) else 0.0
res["STILL_POINT"] = dict(f_Hz=f72, lambda_m=lam72, source_separation_m=2*d, null_at_focus_exact=bool(abs(p_pair[c, c]) < 1e-12),
                          quiet_zone_10dB_width_along_axis_m=width10, rule_lambda_over_10_m=lam72/10,
                          geometry_note="For a symmetric antiphase pair the null is the whole mid-plane (x=0), not a point. The ≥10 dB zone is a slab around that plane; its computed thickness across the axis is compared with the Elliott & Nelson rule of thumb (~lambda/10 diameter for a single secondary source in a diffuse primary field), which describes a different geometry, so the two are compared, not equated.",
                          inphase_control_level_at_focus_dB_re_single=float(20*np.log10(abs(p_inph[c, c])/abs(p_single[c, c]))),
                          links="Related to the active sink (de Rosny & Fink 2002) and to coherent perfect absorption: all three cancel a wave by adding its exact opposite.")
fig, axs = plt.subplots(1, 2, figsize=(12, 5))
im = axs[0].imshow(np.clip(att, -40, 10), extent=[gx[0], gx[-1], gx[0], gx[-1]], origin="lower", cmap="RdBu_r", vmin=-40, vmax=10)
axs[0].contour(gx, gx, att, levels=[-10], colors="k"); axs[0].plot([-d, d], [0, 0], "k^"); axs[0].set_title("STILL-POINT: level re one source (dB), antiphase 72 Hz")
plt.colorbar(im, ax=axs[0]); axs[1].plot(gx, row, label="antiphase"); axs[1].plot(gx, 20*np.log10(np.abs(p_inph[c])/np.abs(p_single[c])), label="in-phase control")
axs[1].axhline(-10, ls="--", c="k"); axs[1].set_xlim(-1, 1); axs[1].set_ylim(-60, 10); axs[1].legend; axs[1].set_xlabel("x across the mid-plane (m)")
png(fig, TM/"STILL-POINT-NULL-MAP-.png")

# ---------- stems ----------
n = 60*SR; t = np.arange(n)/SR
# STILL-POINT: listener walks along the axis x from -0.9 to +0.9 m, ears 0.18 m apart (left ear at x-0.09)
def pair_at(xp, f1, f2, sgn=-1.0, y=0.6):
    ra = np.hypot(xp+d, y); rb = np.hypot(xp-d, y)
    return np.sin(2*np.pi*f1*(t - ra/C0))/ra + sgn*np.sin(2*np.pi*f2*(t - rb/C0))/rb
xl = np.linspace(-0.9, 0.9, n)
def still_stem(f2, seed, name):
    Ls = pair_at(xl-0.09, f72, f2, y=0.0001) ; Rs = pair_at(xl+0.09, f72, f2, y=0.0001)
    # soft octave overtone for audibility on small speakers, same geometry at 144 Hz
    Ls += 0.35*pair_at(xl-0.09, 2*f72, 2*f2, y=0.0001); Rs += 0.35*pair_at(xl+0.09, 2*f72, 2*f2, y=0.0001)
    e = fade(n, 2.0); sc = 10**(-3/20)/max(np.max(np.abs(Ls*e)), np.max(np.abs(Rs*e)))
    wav(PUB/name, Ls*e*sc, Rs*e*sc, seed)
still_stem(f72, 6001, "PUBLIC-STEM-STILL-POINT-.wav")
BREATH = 0.125  # design choice: 8 s breathing beat, inside the relaxed 0.1-0.25 Hz range
still_stem(f72 + BREATH, 6002, "PUBLIC-STEM-STILL-POINT-BREATH-.wav")
res["STILL_POINT"]["breath_beat_Hz_design_choice"] = BREATH
res["STILL_POINT"]["stem_note"] = "Listener walks along the axis through the focal point over 60 s (ears 0.18 m apart); the 72 Hz pair (plus a soft 144 Hz overtone pair) cancels on the mid-plane. In the BREATH version, the second voice is detuned by 0.125 Hz (design choice), so the null breathes every 8 s."
# TIME-MIRROR stem: 4 movements x 15 s
seg = 15*SR; ts = np.arange(seg)/SR; tm = np.zeros((2, n))
pan = np.clip(ts/15, 0, 1)
tone = np.sin(2*np.pi*220*ts)*np.exp(-((ts-7.5)/6)**2)
tm[0, :seg] += tone*(1-pan); tm[1, :seg] += tone*pan                       # spatial mirror: travels L->R ...
tm[0, :seg] += 0.6*np.sin(2*np.pi*220*ts)*np.exp(-((ts-11)/2)**2)*pan       # ...and its mirror image R->L, same frequency
ratio = 1.5; t0s = 6.0; ap, am = (1+1/ratio)/2, (1-1/ratio)/2
ph1 = 2*np.pi*220*ts; ph2 = 2*np.pi*220*t0s + 2*np.pi*220*ratio*(ts-t0s)
fwd = np.where(ts < t0s, np.sin(ph1), ap*np.sin(ph2)); back = np.where(ts < t0s, 0, am*np.sin(ph2))
p2 = np.clip(ts/15, 0, 1)
tm[0, seg:2*seg] += fwd*(1-p2) + back*p2; tm[1, seg:2*seg] += fwd*p2 + back*(1-p2)
fgl = 220*ratio**np.clip((ts-5)/4, 0, 1); phg = 2*np.pi*np.cumsum(fgl)/SR
tm[0, 2*seg:3*seg] += np.sin(phg)*0.8; tm[1, 2*seg:3*seg] += np.sin(phg)*0.8
# TRM pulse: 32 arrivals spread in time (forward), then refocused into one click (time-reversed sum)
clk = np.zeros(seg); delays = (np.linalg.norm(xi - np.array([0.6, 0.3]), axis=1)/C0)
for dl in delays: i0 = int((2.0+dl*5)*SR); clk[i0:i0+200] += np.hanning(200)*np.sin(2*np.pi*800*np.arange(200)/SR)/N*4
i0 = int(9.0*SR); clk[i0:i0+200] += np.hanning(200)*np.sin(2*np.pi*800*np.arange(200)/SR)
tm[0, 3*seg:] += clk; tm[1, 3*seg:] += clk
e = fade(n); sc = 10**(-3/20)/np.max(np.abs(tm*e))
wav(PUB/"PUBLIC-STEM-TIME-MIRROR-.wav", tm[0]*e*sc, tm[1]*e*sc, 6003)
res["temporal_reflection"] = dict(model="1D wave with a sudden speed step c1->c2 (momentum k conserved, f2 = f1*c2/c1); continuity of u and u_t gives forward amplitude (1+c1/c2)/2 and time-reflected amplitude (1-c1/c2)/2.",
                                  ratio_c2_over_c1=ratio, forward_amp=ap, reflected_amp=am,
                                  context="Time reflection of EM waves has been reported in metamaterials and films switched faster than a wave cycle; this is an acoustic-voice analog only. The Technion/Science item named by project was not opened this run and is not cited for any number here.",
                                  adiabatic="a slow switch gives a frequency slide with no reflected wave")
# SOURCE-SINK stem: out-pulse (sun-like) and its time reverse (in-collapse), alternating on the ping grid; second half adds CPA tones
PING = 0.00309*2**9; per = 1/PING; ss = np.zeros((2, n))
pl = int(per*SR*0.9); tp = np.arange(pl)/SR
outp = np.sin(2*np.pi*(330*tp - 60*tp**2))*np.exp(-tp/0.12)
inp = outp[::-1]
k_ = 0; tt = 0.3
while tt + per < 30:
    i0 = int(tt*SR); x_ = outp if k_ % 2 == 0 else inp
    w = np.linspace(0, 1, pl) if k_ % 2 == 0 else np.linspace(1, 0, pl)   # out-pulse widens, in-collapse narrows
    ss[0, i0:i0+pl] += x_*(0.5+0.5*w); ss[1, i0:i0+pl] += x_*(0.5+0.5*w[::-1] if False else 0.5+0.5*w)
    ss[1, i0:i0+pl] -= x_*w*0.0
    k_ += 1; tt += per
th = np.arange(30*SR)/SR
phase = np.where(th < 15, 0.0, np.pi)   # 0: CPA phase (absorbed at the centre); pi: odd input (reflected)
a_mid = np.abs(np.cos(phase/2))
cpa_l = 0.4*np.sin(2*np.pi*196*th)*(1-0.9*a_mid*(np.sin(np.pi*th/15)**2))
ss[0, 30*SR:] += cpa_l; ss[1, 30*SR:] += cpa_l
e = fade(n); sc = 10**(-3/20)/np.max(np.abs(ss*e))
wav(PUB/"PUBLIC-STEM-SOURCE-SINK-.wav", ss[0]*e*sc, ss[1]*e*sc, 6004)

# ---------- GHOST-PASS (old proxy as a labeled feature) + TRM inverse track ----------
L = np.load(V2/"compose_v2_L.tmp.npy"); R = np.load(V2/"compose_v2_R.tmp.npy"); mid = 0.5*(L+R)
dly = int(0.02*SR); ghost = np.zeros_like(mid); ghost[dly:] = 0.2*mid[:-dly]
late = np.zeros_like(mid); dl2 = int(0.35*SR); late[dl2:] = 0.2*mid[:-dl2]
wav(PUB/"PUBLIC-STEM-GHOST-PASS-.wav", ghost + 0.5*late, ghost + 0.5*late, 6005)
res["GHOST_PASS"] = dict(definition="The old outside proxy (0.2x mix, 20 ms delay), kept as a labeled ghost track at its true faint level (about -14 dB re mix), plus a 350 ms late shadow (0.1x) so it is heard as a shadow. Zero interaction by construction; used as the transparency baseline control in the science layer.",
                         analogy="Like neutrinos passing through matter with a tiny interaction probability. Analogy only: the song does not detect or involve neutrinos.")
# TRM inverse: focus signal = time-reversed song convolved with the summed channel autocorrelations (ring + floor image)
h = np.zeros(int(0.05*SR))
for i in range(N):
    r0 = Rr; ri = math.hypot(Rr, 1.0)
    h[int(r0/C0*SR) % len(h)] += 1/math.sqrt(r0); h[int(ri/C0*SR) % len(h)] += 0.9/math.sqrt(ri)
ac = np.correlate(h, h, "full"); ac /= ac.max
yL = signal.fftconvolve(L[::-1], ac, "same"); yR = signal.fftconvolve(R[::-1], ac, "same")
sc = 10**(-3/20)/max(np.max(np.abs(yL)), np.max(np.abs(yR)))
wav(V2/"PUBLIC-COMPOSE-EQUATION-TRM-INVERSE-V2-.wav", yL*sc, yR*sc, 6006)
res["TRM_inverse_track"] = "v2/PUBLIC-COMPOSE-EQUATION-TRM-INVERSE-V2-.wav: the time-reversed song as heard at the TRM focus (ring of 32 channels plus a floor image; channel autocorrelations add coherently at the focus). It replaces polarity inversion as the proper 'inverse' in both layers. The polarity-inverted file is kept as the linear-null check."
# ---------- transmission vs frequency PNG ----------
import ch_song_render_v2_t4460u as V
ff = np.geomspace(20, 20000, 400)
def air(rd): return -V.iso9613_alpha(ff)*rd
mass = lambda m: -np.maximum(20*np.log10(m*ff) - 47, 0)
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.semilogx(ff, air(10), label="air, 10 m (ISO 9613-1)"); ax.semilogx(ff, air(1000), label="air, 1 km (ISO 9613-1)")
ax.semilogx(ff, air(10)+mass(10), label="10 m + 10 kg/m² barrier (field-incidence mass law)")
ax.semilogx(ff, np.full_like(ff, 20*math.log10(0.2)), "k--", label="ghost channel (0.2x, zero interaction)")
ax.set_ylim(-80, 5); ax.set_xlabel("Hz"); ax.set_ylabel("transmission (dB, spreading removed)"); ax.legend(fontsize=8)
ax.set_title("Outside transmission vs frequency: low notes pass like ghosts")
png(fig, TM/"TRANSMISSION-VS-FREQUENCY-.png")
res["transmission"] = dict(alpha_dB_per_m=dict(zip(["100", "1000", "4000", "10000"], [float(v) for v in V.iso9613_alpha([100, 1000, 4000, 10000])])),
                           mass_law="TL ~ 20 log10(m f) - 47 dB (field incidence), applied only where positive; 10 kg/m² example.")
res["privacy"] = PRIV
wnew(TM/"TIME-MIRROR-STILL-POINT-RESULTS-.json", json.dumps(res, indent=1).encode)
print(json.dumps(res, indent=1)[:4000])
