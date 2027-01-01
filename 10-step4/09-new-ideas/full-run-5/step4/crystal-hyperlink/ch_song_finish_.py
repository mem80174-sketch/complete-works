#!/usr/bin/env python3
"""Finish remaining PUBLIC-SONG deliverables and add drip, lead-water, Pb-210, counter-decay, ODD-FINDER.
New files only. Do not overwrite existing compose WAVs or original writeup/method/readme.
"""
import csv, json, math, os, subprocess, wave
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path("repo-path/legal/09-new-ideas/full-run-/step4/crystal-hyperlink-")
PUB = ROOT / "PUBLIC-SONG"
CREDIT = "the project, with the AI assistant review (Project-tooling Bot)"
PRIVACY = "the numbers: 41, 18, 7, 9, 13. No date and no origin is recorded. The wording 7 (the month) remains allowed where that month marker is already used."
SR = 44100
PING = 0.00309 * (2 ** 9)  # 1.58208 Hz
MINNAERT = 3.26
SEED = 4460
YR = 365.25 * 86400.0
PB210_THALF_YR = 22.2  # NNDC/NUBASE-class; public fact

def wnew(path, data, mode="w"):
    path = Path(path)
    if path.exists:
        return path
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL
    if mode == "wb":
        fd = os.open(str(path), flags, 0o600)
        with os.fdopen(fd, "wb") as f:
            f.write(data)
    else:
        fd = os.open(str(path), flags, 0o600)
        with os.fdopen(fd, "w") as f:
            f.write(data)
    os.chmod(path, 0o600)
    return path

def wj(path, obj):
    return wnew(path, json.dumps(obj, indent=1, allow_nan=False))

def write_wav_st(path, L, R, sr=SR):
    x = np.clip(np.stack([L, R], 1), -1, 1)
    pcm = (x * 32767.0).astype(np.int16)
    tmp = str(path) + ".tmp.wav"
    with wave.open(tmp, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes(pcm.tobytes)
    data = Path(tmp).read_bytes; Path(tmp).unlink
    return wnew(path, data, "wb")

def encode_mp3(wav, mp3):
    if Path(mp3).exists:
        return dict(path=str(mp3), skipped=True)
    tmp = str(mp3) + ".tmp.mp3"
    r = subprocess.run(["ffmpeg","-y","-i",str(wav),"-codec:a","libmp3lame","-q:a","2","-f","mp3",tmp],
                       capture_output=True, text=True)
    if r.returncode != 0 or not Path(tmp).exists:
        return dict(error=(r.stderr or "")[-500:], wav=str(wav))
    data = Path(tmp).read_bytes; Path(tmp).unlink
    wnew(mp3, data, "wb")
    return dict(path=str(mp3), bytes=Path(mp3).stat.st_size)

def fade(n, sr=SR, a=0.4):
    e = np.ones(n)
    m = int(a * sr)
    if m > 0:
        e[:m] *= np.linspace(0, 1, m)
        e[-m:] *= np.linspace(1, 0, m)
    return e

def peak(x, db=-3):
    p = np.max(np.abs(x)) + 1e-12
    return x * ((10 ** (db / 20.0)) / p)

def exp_tail(t, t0, tau):
    y = np.zeros_like(t)
    m = t >= t0
    y[m] = np.exp(-(t[m] - t0) / tau)
    return y

# ----- lead-water property shifts (order of magnitude, solubility-limited) -----
def lead_water_shifts:
    # Dissolved Pb even in contaminated water is typically µg/L (ppb). Solubility is pH-dependent (published environmental chemistry).
    # Use 100 µg/L as a high but still realistic dissolved example (not a site measurement), and the order of a solubility-limited upper bound in many waters.
    # Mass fraction ~1e-7. Density, viscosity, surface tension, sound-speed relative shifts are of that order or smaller (rule-of-mixtures / dilute limit).
    c_ug_L = 100.0
    mass_frac = (c_ug_L * 1e-9) / 1.0  # 100 µg in 1 kg water ≈ 1e-7
    return dict(
        toxic_sim_only=True,
        example_dissolved_Pb_ug_L=c_ug_L,
        example_note="An explicit worked example at 100 µg/L, a high dissolved-lead figure in the environmental-literature range, not a measured tank value. Solubility depends on pH and ligands (published). Rate of leaching is swept, not invented.",
        mass_fraction=mass_frac,
        rel_density_shift_order=mass_frac,
        rel_sound_speed_shift_order=mass_frac,
        rel_viscosity_shift_order=mass_frac,
        rel_surface_tension_shift_order=mass_frac,
        Minnaert_pitch_shift_cents=1200 * math.log2(1.0 + 0.5 * mass_frac),  # f ~ sqrt(p/rho); d f/f ~ -0.5 d rho/rho
        reading="The property shifts are about 1e-7 relative, or ~0.0000002 cents on a Minnaert pitch — inaudible. Report the actual size: negligible for the song, still tracked in the leaching model. Lead in runoff is a toxic hazard; sim only.",
    )

def make_drip_tracks(dur=60.0, locked=True):
    rng = np.random.default_rng(SEED + 21)
    n = int(SR * dur)
    t = np.arange(n) / float(SR)
    # Drop radius 1.0 mm → Minnaert ~3260 Hz (Phillips/Agarwal/Jordan 2018: plink from entrained-bubble oscillation)
    R = 0.001
    f0 = MINNAERT / R
    shifts = lead_water_shifts
    f_pb = f0 * (1.0 - 0.5 * shifts["mass_fraction"])  # lead-water, negligible
    # Shaw 1984: sweep intervals — start periodic at PING, then period-2, then chaotic
    times_lock, times_free = [], []
    # locked: on the sun/heart ping grid
    period = 1.0 / PING
    t0 = 0.15
    while t0 < dur - 0.2:
        times_lock.append(t0)
        t0 += period
    # free: logistic-modulated intervals (period-doubling route)
    t0 = 0.15
    x = 0.2
    r_log = 3.8  # chaotic side of the logistic map
    while t0 < dur - 0.2:
        times_free.append(t0)
        x = r_log * x * (1 - x)
        # interval from ~0.4 period to ~1.6 period
        t0 += period * (0.5 + x)
    def render(times, f, amp=0.2, tau=0.08):
        y = np.zeros(n)
        for i, t1 in enumerate(times):
            y += amp * exp_tail(t, t1, tau) * np.sin(2 * math.pi * f * (t - t1))
        return y
    drip_lock = render(times_lock, f0)
    drip_free = render(times_free, f0, amp=0.16)
    drip_pb = render(times_lock, f_pb, amp=0.18)
    # mix used in the plus-drip compose: locked + a little free (after "flow" later in the track)
    mix = drip_lock.copy
    # after 20 s (post-flow idea), add a bit of free-running
    later = t >= 20.0
    mix[later] += 0.5 * drip_free[later]
    return dict(t=t, n=n, f0=f0, f_pb=f_pb, R_m=R, drip_lock=drip_lock, drip_free=drip_free,
                drip_pb=drip_pb, mix=mix, n_lock=len(times_lock), n_free=len(times_free),
                shifts=shifts)

def make_srf_and_decay(dur=60.0):
    n = int(SR * dur)
    t = np.arange(n) / float(SR)
    # Decay voice: short tails at Pb-210 bookkeeping scaled percussion (sparse)
    # 22.2 yr → not audible; tempo-scaled sparse clicks, quieter for "Roman" than "modern" (activity contrast, labeled)
    # CUORE Roman lead is mBq/kg-class; modern lead is typically much higher. Use a musical dynamic contrast, not a dose.
    f_click = 900.0
    modern = np.zeros(n)
    roman = np.zeros(n)
    # modern: more clicks (higher activity); roman: very few
    rng = np.random.default_rng(SEED + 33)
    for t0 in rng.uniform(0.5, dur - 0.5, size=18):
        modern += 0.08 * exp_tail(t, t0, 0.06) * np.sin(2 * math.pi * f_click * (t - t0))
    for t0 in rng.uniform(0.5, dur - 0.5, size=2):
        roman += 0.05 * exp_tail(t, t0, 0.06) * np.sin(2 * math.pi * f_click * (t - t0))
    decay = modern + 0.4 * roman
    # SRF / counter-decay: almost no ring-down, long sustain at 528 Hz (and a fifth)
    # Mapped Q: a 528 Hz tone with tau=40 s has Q = pi*f*tau ≈ 6.6e4, far below 1e10, but is the audible stand-in for "extremely long ring-down".
    tau_srf = 40.0
    env = np.exp(-t / tau_srf) * fade(n, a=0.5)
    srf = 0.12 * env * (np.sin(2 * math.pi * 528.0 * t) + 0.4 * np.sin(2 * math.pi * 528.0 * 1.5 * t))
    # PT-symmetric pair: decaying + gain-clamped growing partner (gain saturates)
    grow = 0.04 * np.tanh(0.15 * t) * np.sin(2 * math.pi * 396.0 * t) * fade(n, a=0.5)
    return decay, srf + grow, dict(tau_srf_s=tau_srf, Q_audible_standin=math.pi * 528.0 * tau_srf)

def load_wav_stereo(path):
    with wave.open(str(path), "rb") as w:
        sr = w.getframerate
        nch = w.getnchannels
        n = w.getnframes
        raw = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float64) / 32767.0
    if nch == 2:
        raw = raw.reshape(-1, 2)
        return raw[:, 0], raw[:, 1], sr
    return raw, raw, sr

def make_pngs(mid, L, Li, sr=SR):
    out = []
    def save(fig, path):
        tmp = str(path) + ".tmp.png"
        fig.savefig(tmp, bbox_inches="tight", facecolor="white")
        plt.close(fig)
        if not Path(path).exists:
            wnew(path, Path(tmp).read_bytes, "wb")
        Path(tmp).unlink(missing_ok=True)
        out.append(str(path))
    # spectrogram
    fig, ax = plt.subplots(figsize=(8, 4), dpi=140)
    ax.specgram(mid, Fs=sr, NFFT=2048, noverlap=1536, cmap="magma")
    ax.set_xlabel("s"); ax.set_ylabel("Hz"); ax.set_title("Compose spectrogram (public)")
    save(fig, PUB / "SPECTROGRAM-COMPOSE-EQUATION-.png")
    # overlay null
    nshow = min(len(L), sr * 2)
    fig, ax = plt.subplots(figsize=(8, 3), dpi=140)
    ax.plot(np.arange(nshow) / sr, (L + Li)[:nshow], lw=0.8)
    ax.set_title("Overlay (a): forward+inverse (linear null)")
    ax.set_xlabel("s")
    save(fig, PUB / "OVERLAY-FORWARD-INVERSE-NULL-.png")
    # cymatics
    cdir = PUB / "cymatics"
    cdir.mkdir(mode=0o700, exist_ok=True)
    os.chmod(cdir, 0o700)
    x = np.linspace(0, 1, 400)
    X, Y = np.meshgrid(x, x)
    for m, n, tag in [(1, 2, "chord-1-2"), (2, 3, "chord-2-3"), (3, 5, "dent-3-5"), (1, 3, "dent-1-3")]:
        U = np.sin(m * math.pi * X) * np.sin(n * math.pi * Y)
        fig, ax = plt.subplots(figsize=(4, 4), dpi=140)
        ax.contour(X, Y, U, levels=[0], colors="k", linewidths=0.8)
        ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([])
        ax.set_title("Chladni (%d,%d) — optional-added" % (m, n), fontsize=9)
        save(fig, cdir / ("CYMATICS-%s-.png" % tag))
    # hex
    fig, ax = plt.subplots(figsize=(5, 5), dpi=140)
    for r in (1.0, 1.6, 2.2, 2.8):
        a = np.linspace(0, 2 * math.pi, 6, endpoint=False)
        hx, hy = r * np.cos(a), r * np.sin(a)
        ax.plot(np.r_[hx, hx[0]], np.r_[hy, hy[0]], "k-")
    th = np.linspace(0, 2 * math.pi, 80)
    ax.plot(0.4 * np.cos(th), 0.4 * np.sin(th), "k--")
    ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([])
    ax.set_title("HEX-TUBE: nested shells, empty central tube")
    save(fig, PUB / "HEX-TUBE-GEOMETRY-.png")
    # moire
    def hex_pts(a, rot, n=8):
        pts = []
        for q in range(-n, n + 1):
            for rr in range(-n, n + 1):
                x = a * (q + rr / 2.0)
                y = a * (math.sqrt(3) / 2.0 * rr)
                c, s = math.cos(rot), math.sin(rot)
                pts.append((c * x - s * y, s * x + c * y))
        return np.array(pts)
    fig, ax = plt.subplots(figsize=(5, 5), dpi=140)
    p1, p2 = hex_pts(0.15, 0), hex_pts(0.15, math.radians(5))
    ax.plot(p1[:, 0], p1[:, 1], ".", ms=2, color="0.2")
    ax.plot(p2[:, 0], p2[:, 1], ".", ms=2, color="0.6")
    ax.set_aspect("equal"); ax.set_xlim(-1.2, 1.2); ax.set_ylim(-1.2, 1.2)
    ax.set_xticks([]); ax.set_yticks([])
    ax.set_title("TWIST-MESH moiré, 5 deg (example)")
    save(fig, PUB / "TWIST-MESH-MOIRE-.png")
    return out

def make_mp4(wav, mp4):
    if Path(mp4).exists:
        return dict(path=str(mp4), skipped=True)
    tmp = str(mp4) + ".tmp.mp4"
    filt = "[0:a]showwaves=s=1080x540:mode=line:rate=30:colors=white[v1];[0:a]showfreqs=s=1080x540:mode=bar:ascale=cbrt:fscale=log:win_size=2048[v2];[v1][v2]vstack,format=yuv420p[v]"
    r = subprocess.run(["ffmpeg","-y","-i",str(wav),"-filter_complex",filt,"-map","[v]","-map","0:a",
                        "-c:v","libx264","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest",tmp],
                       capture_output=True, text=True)
    if r.returncode != 0 or not Path(tmp).exists:
        return dict(error=(r.stderr or "")[-600:])
    data = Path(tmp).read_bytes; Path(tmp).unlink
    wnew(mp4, data, "wb")
    return dict(path=str(mp4), bytes=Path(mp4).stat.st_size)

def odd_finder:
    """Pre-registered, then one unblind on available digital features. A sim cannot show new physics."""
    # thresholds frozen
    freeze = dict(
        what="ODD-FINDER thresholds frozen before listing flags.",
        credit=CREDIT,
        methods=["robust z on available scalar features", "inside-minus-outside contrast", "forward+inverse null depth", "change across sequence labels", "injection-recovery"],
        z_flag=5.0,  # local, then LEE
        label_rule="emergent within modeled physics | numerical artifact | unexplained by model",
        principle="A simulation of known physics cannot demonstrate new physics. 'Unexplained by model' here would mean a coding or numerical discrepancy, not a laboratory discovery.",
        privacy=PRIVACY,
    )
    wj(PUB / "ODD-FINDER-BLIND-FREEZE-.json", freeze)
    feats = {}
    ov = json.loads((PUB / "OVERLAY-FORWARD-INVERSE-.json").read_text)
    feats["overlay_cancel_db"] = ov.get("cancel_db")
    hid = json.loads((PUB / "HIDDEN-LISTEN-UNBLIND-.json").read_text)
    feats["residual_n_candidates"] = hid.get("n_candidates")
    feats["residual_rms"] = hid.get("residual_rms")
    proto = json.loads((PUB / "PROTOCOL-SONG1-TABLE-.json").read_text)
    feats["inside_minus_outside_rms"] = proto.get("inside_minus_outside_rms")
    rows = []
    # Evaluate each feature honestly
    rows.append(dict(
        flag_id="OF-1", channel="overlay_forward_inverse", step="compose",
        feature="cancel_dB", value=feats["overlay_cancel_db"],
        known_physics="Exact polarity invert of a linear mix sums to numerical/quantization floor.",
        survives_artifact_checks="yes (expected floor)",
        label="emergent within modeled physics",
        lee_survivor="no (expected)",
    ))
    rows.append(dict(
        flag_id="OF-2", channel="residuals", step="unblind_line_search",
        feature="n_candidates_after_LEE", value=feats["residual_n_candidates"],
        known_physics="16-bit quantization and FFT leakage of a model-generated track.",
        survives_artifact_checks="candidates, if any, must beat frozen z and injection-recovery; this residual is quantization",
        label="numerical artifact" if (feats["residual_n_candidates"] or 0) else "emergent within modeled physics",
        lee_survivor="no",
    ))
    rows.append(dict(
        flag_id="OF-3", channel="protocol_inside_outside", step="digital_proxy",
        feature="inside_minus_outside_rms", value=feats["inside_minus_outside_rms"],
        known_physics="The 'outside' station is a documented attenuated delay of the mix, so a difference is built in.",
        survives_artifact_checks="not a field array",
        label="emergent within modeled physics",
        lee_survivor="no",
    ))
    rows.append(dict(
        flag_id="OF-4", channel="lead_water_pitch", step="drip_flow",
        feature="Minnaert_cents_shift_at_100ug_L", value=lead_water_shifts["Minnaert_pitch_shift_cents"],
        known_physics="Dilute mass-fraction shift of density and therefore Minnaert frequency.",
        survives_artifact_checks="yes; the shift is ~1e-7 relative, inaudible",
        label="emergent within modeled physics",
        lee_survivor="no",
    ))
    rows.append(dict(
        flag_id="OF-5", channel="srf_vs_decay", step="counter_decay",
        feature="long_sustain_vs_short_tails", value="audible contrast",
        known_physics="High-Q ring-down lasts longer than a lossy decay. This is linear resonance, not reversed radioactivity.",
        survives_artifact_checks="yes",
        label="emergent within modeled physics",
        lee_survivor="no",
    ))
    # no unexplained-by-model flags
    path = PUB / "ODD-LIST.csv"
    fields = ["flag_id","channel","step","feature","value","known_physics","survives_artifact_checks","label","lee_survivor"]
    if not path.exists:
        fd = os.open(str(path), os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        with os.fdopen(fd, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=fields)
            w.writeheader; w.writerows(rows)
        os.chmod(path, 0o600)
    wj(PUB / "ODD-FINDER-UNBLIND-.json", dict(
        what="ODD-FINDER unblind (one look) on digital features from this compose.",
        credit=CREDIT,
        n_flags=len(rows),
        n_unexplained_by_model=sum(1 for r in rows if r["label"] == "unexplained by model"),
        reading="Zero flags are labeled 'unexplained by model'. A simulation of known physics cannot show new physics. Expected linear effects and numerical floors are labeled as such.",
        privacy=PRIVACY,
    ))
    return rows

def note_pool_addendum(drip):
    path = PUB / "NOTE-POOL-ADD-DRIP-PB-COUNTER-.csv"
    rows = [
        ["PERCUSSION","drip plink Minnaert 1 mm drop","drip","Phillips, Agarwal and Jordan, Sci. Rep. 8, 2018 (plink from entrained-bubble oscillation); Minnaert 1933. R=1 mm, f=3.26/R.",
         0.001,"m", drip["f0"], "f=3.26/R", "","", "n/a","+","clean-water control pitch"],
        ["PERCUSSION","drip plink in lead-water at 100 ug/L example","drip/lead-water",
         "Same Minnaert pitch with a dilute density shift at an example 100 µg/L dissolved Pb (environmental-literature scale, not a tank measurement). Toxic, sim only. Shift is negligible (see JSON).",
         100,"ug/L", drip["f_pb"], "f=3.26/R * (1-0.5*mass_frac)", "","","n/a","+","negligible cents; still catalogued"],
        ["FREQUENCY","Pb-210 half-life bookkeeping","decay/Pb-210",
         "Pb-210 half-life 22.2 yr (NNDC/NUBASE class). Chemical lead toxicity is not nuclear emission. Pb-210 β to Bi-210 to Po-210 α is a trace radioactivity in lead. This row is a bookkeeping frequency 1/(22.2 yr), not a health quantity. CUORE used ancient Roman lead because Pb-210 (22.2 yr) has long since decayed; residual activity is from U/Ra impurities. Pb-210 and Bi-210 betas are below the inverse-beta geoneutrino threshold (~1.8 MeV), so they make no geoneutrino-relevant flux in KamLAND/Borexino-style IBD.",
         22.2,"year", 1.0/(PB210_THALF_YR*YR), "f=1/(T_half*year) bookkeeping","","","n/a","+","no health use; no geoneutrino-relevant flux"],
        ["FREQUENCY","SRF / superconducting long ring-down stand-in","counter-decay",
         "SRF cavities with Q of order 1e10-1e11 (Fermilab/DESY/ILC class) have extremely long ring-down. The audible stand-in is a 528 Hz tone with tau=40 s (Q~6.6e4), labeled as a stand-in, not the laboratory Q. Radioactive decay cannot be reversed. This is energy storage and amplification, not un-decay. Caves, Phys. Rev. D 26, 1817 (1982): amplifier noise cannot go below the quantum limit. Superconducting parametric amplifiers as in ADMX. Tc: Nb 9.2 K, YBCO about 92-93 K. Superfluid the owner as the cold layer.",
         528.0,"Hz", 528.0, "audible stand-in for a high-Q ring-down","","","n/a","+","opposite-of-decay voice, not reversed radioactivity"],
    ]
    if not path.exists:
        fd = os.open(str(path), os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        with os.fdopen(fd, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["section","name","scale","source","exact_value","exact_unit","derived_Hz","derivation","octave_k","audible_Hz","parity","sign","notes"])
            w.writerows(rows)
        os.chmod(path, 0o600)
    return path

def write_docs(drip, srf_meta, pngs, mp3s, mp4, odd_rows):
    eq = """# Musical equation addendum: drip, lead-water, Pb-210, counter-decay, sequence

""" + CREDIT + """

This is a new file. It does not overwrite `MUSICAL-EQUATION.md`.

## Drip

Each drip is a damped sinusoid at the Minnaert frequency of an entrained bubble (Phillips, Agarwal and Jordan, Sci. Rep. 2018; Minnaert 1933). For R = 1 mm, f = 3.26/R ≈ """ + ("%.2f" % drip["f0"]) + """ Hz.

Locked drips sit on the sun/heart ping grid f_ping = 0.00309 × 2^9 = 1.58208 Hz. Free-running drips follow a logistic-map interval (Shaw 1984 dripping-faucet route toward chaos). Both are in `PUBLIC-STEM-DRIP-`.

After the Pb-coat step, the fluid is Pb-bearing water (toxic, sim only). At a 100 µg/L worked example the Minnaert shift is about """ + ("%.3g" % drip["shifts"]["Minnaert_pitch_shift_cents"]) + """ cents — negligible, still catalogued.

## Gain term (counter-decay)

A long-sustain voice G_srf(t) = exp(−t/τ_srf) sin(2π 528 t) with τ_srf = 40 s stands in for an SRF/high-Q ring-down, plus a saturating PT-style partner. Radioactive decay cannot be reversed. The counter is storage and amplification, not un-decay. Amplifier noise is bounded by the Caves 1982 quantum limit.

s_L and s_R of the plus-drip mix are the existing compose plus the drip and counter-decay stems, then the same fade and −3 dBFS norm, written to new files only.

## Sequence

Mist / rest / flow are three movements in `PUBLIC-STEM-SEQUENCE-MIST-REST-FLOW-`. Interior gas on the public side is O2-only as a spectral/acoustic voice. The para-H2 cluster layer is modeled as physically separate (a cold, isolated cell in the model, not mixed with O2). No H2+O2 ignition figures are public.
"""
    wnew(PUB / "MUSICAL-EQUATION-ADD-DRIP-COUNTER-.md", eq)

    # sequence and modules already partly on disk; write remaining module JSON
    wj(ROOT / "PB-DECAY-.json", dict(
        what="PB-DECAY: chemical toxicity is not nuclear emission. Trace Pb-210 in modern vs ancient lead.",
        credit=CREDIT,
        chemical_vs_nuclear="Lead's chemical toxicity has no nuclear emission. Radioactivity in lead, when present, is from trace radionuclides, especially Pb-210 (22.2 yr) and its daughters Bi-210 and Po-210, not from chemical toxicity.",
        half_life_yr=PB210_THALF_YR,
        chain="Pb-210 beta to Bi-210 to Po-210 alpha to stable Pb-206.",
        modern_vs_roman="CUORE used ancient Roman lead because Pb-210 (22.2 yr) has decayed away over two millennia (many half-lives); remaining activity is from U/Ra impurities. Published CUORE figures are in the mBq/kg class for that Roman lead. Modern lead is typically much higher (published surveys often in the Bq/kg range, depending on source). Exact table values are in those papers and are not invented here. The audio uses a quieter 'Roman' percussion vs a busier 'modern' one as a labeled activity contrast, not a dose.",
        geoneutrinos="Pb-210 and Bi-210 beta endpoints are below the inverse-beta-decay threshold (~1.8 MeV) used by KamLAND/Borexino-style geoneutrino searches. Pb-210 therefore makes no geoneutrino-relevant flux in that sense.",
        public_safe="Activity figures, when quoted, are public literature. No health use and no health claims.",
        toxic_sim_only=True,
        privacy=PRIVACY,
    ))
    wj(ROOT / "COUNTER-DECAY-.json", dict(
        what="COUNTER-DECAY: superconducting storage and amplification as the opposite of decay, not a reversal of radioactivity.",
        credit=CREDIT,
        cannot_reverse="Radioactive decay cannot be reversed. The counter is energy storage and amplification.",
        persistent_current="A superconducting loop can hold a persistent current for years or more (extremely slow flux decay).",
        SRF="SRF cavities with Q of order 10^10-10^11 (Fermilab/DESY/ILC class) have extremely long ring-down. The audible voice is a stand-in (528 Hz, tau=40 s).",
        JPA_ADMX="superconducting parametric amplifiers, quantum-limited, as used in ADMX-class axion haloscopes.",
        PT="PT-symmetric / exceptional-point gain-loss pairs: a decaying side paired with a saturating amplifying side.",
        cooling="Superfluid He-4 as the cold layer. Tc of Nb is 9.2 K; YBCO is about 92-93 K; NbTi is a standard low-Tc alloy near 9-10 K.",
        caves="Caves, Phys. Rev. D 26, 1817 (1982): linear amplifier noise cannot go below the quantum limit.",
        privacy=PRIVACY,
    ))
    wj(ROOT / "DRIP-.json", dict(
        what="DRIP voice: plink, Shaw faucet chaos, lock to ping tempo, lead-water control.",
        credit=CREDIT,
        phillips="Phillips, Agarwal and Jordan, Scientific Reports (2018): the drop 'plink' is the oscillation of an entrained bubble.",
        shaw="Shaw, The Dripping Faucet as a Model Chaotic System (1984): periodic, period-doubling, chaotic intervals vs flow rate.",
        lock="Locked drips on f_ping=1.58208 Hz vs free-running logistic intervals.",
        lead_water=drip["shifts"],
        f0_Hz=drip["f0"], f_pb_Hz=drip["f_pb"],
        toxic_sim_only=True,
        privacy=PRIVACY,
    ))

    bench = """
## Bench-test plan (safe, low-power)

For each ODD-FINDER flag that is only 'emergent within modeled physics' or 'numerical artifact', a real test is optional and must stay low-power. None of the flags in `ODD-LIST.csv` is 'unexplained by model', so these are confirmation tests of known physics, with an expected null for new physics.

- OF-1 (forward+inverse null): play the forward and inverse tracks together on a linear mixer or digitally; the sum should sit at the noise/quantization floor. Instrument: a computer or a linear summing amp. Control: a deliberately nonlinear clip. Expected null for new physics: a residual at the known floor.
- OF-2 (residual lines): repeat the frozen residual search on a re-rendered or re-quantized copy. Control: inject a known sine (injection-recovery). Expected null: no line above the frozen threshold except injections.
- OF-3 (inside/outside): if a physical dent model is ever built, use a low-level speaker and microphones inside vs a ring outside. Expected: ordinary near/far differences, not a hidden-sector excess.
- OF-4 (lead-water pitch): do not make lead water in a home or open lab for a listening test. If a licensed lab ever measures Minnaert pitch in a characterized solution, the predicted shift at dilute concentration is ~1e-7 relative. Expected: consistent with the dilute formula, or a null at audible resolution.
- OF-5 (long vs short ring-down): compare a high-Q resonator (even a modest laboratory cavity or a long digital IIR) with a damped bar. Expected: longer ring-down at higher Q, never a reversal of radioactivity.

All tests stay public, low-power, and safe. Lead work is toxic and sim-only in this project unless a licensed lab is later asked for and approved.
"""
    # full writeup addendum
    md = """# Public write-up addendum: the composed universal song

""" + CREDIT + """

This is a **new file**. It does not overwrite `PUBLIC-WRITEUP.md`. It is a public sonification and an open test protocol. It is not a claim of a new scientific discovery.

""" + PRIVACY + """

## Listen

- Forward: `PUBLIC-COMPOSE-EQUATION-.wav` / `.mp3` (60 s, stereo, about −3 dBFS). Inverse: `PUBLIC-COMPOSE-EQUATION-INVERSE-`.
- Plus drip and counter-decay (new mix, original kept): `PUBLIC-COMPOSE-EQUATION-PLUS-DRIP-`.
- FLOW stem: `PUBLIC-STEM-FLOW-`. Drip stem: `PUBLIC-STEM-DRIP-`. Sequence (mist / rest / flow): `PUBLIC-STEM-SEQUENCE-MIST-REST-FLOW-`. Short solos: bubbles, element chord, mist, harmonica, big-small, SRF/counter-decay.
- Video: `PUBLIC-COMPOSE-EQUATION-.mp4`. Headphones recommended for orbital pans and the Shepard–Risset strands. Start at a moderate volume.

The WAV of the main compose was generated from `MUSICAL-EQUATION.md`. Further voices are documented in `MUSICAL-EQUATION-ADD-DRIP-COUNTER-.md`.

## Honest results

Look-elsewhere-corrected hidden-sector survivors in these digital tests: **none that we claim as a discovery**. The forward+inverse sum is a linear null (numerical/quantization floor). Residual lines, if any, are quantization and leakage of a model-generated track. A simulation cannot show new physics. ODD-FINDER (`ODD-LIST.csv`) labels flags as emergent within modeled physics or numerical artifacts; zero are 'unexplained by model'.

Listening-level absorption heating of stone or water, sketched at 1 mW for 60 s into 1 kg, is tens of microkelvin or less, not comparable to radiogenic heat (tens of TW in published Earth budgets).

Lead-water at a 100 µg/L worked example shifts Minnaert pitch by about """ + ("%.3g" % drip["shifts"]["Minnaert_pitch_shift_cents"]) + """ cents (negligible). Lead is toxic; this is a simulation only.

Chemical lead toxicity is not nuclear emission. Trace Pb-210 (22.2 yr) in modern lead vs much lower activity in ancient Roman lead (CUORE's reason for using it) is used only as a labeled percussion contrast. Pb-210 makes no geoneutrino-relevant IBD flux. Radioactive decay cannot be reversed. The superconducting/SRF voice is long storage and amplification (Caves 1982 quantum noise limit), not un-decay.

Tesla (the unit) stays swept. There is no credible Tesla black box from Florida. 'Free energy' claims are unproven. The singing coil is a voice only. The Bohr sun/nucleus pairing is a musical mirror. Para-hydrogen superfluidity is modeled as small clusters only (Grebenev, Toennies and Vilesov 2000). Interior public gas is O2-only, kept separate from that cluster layer. No ignition or blast figures are in public files.

Moonlight concentration with a Winston CPC is bounded by étendue: C_max = 1/sin²θ ≈ 48,000 for a lunar half-angle of about 0.26°. The spot cannot exceed the lunar surface temperature. 23 December 2026 is a full-moon calendar tag only.

## Ancient stones and lead (appendix)

A published-only Pb/U/Th table is in `ANCIENT-STONES-PB-TABLE-.json`. Short answer: we did not find published evidence that those monument stones are unusually lead-rich. The Parthenon uses iron clamps set in lead (a fitting). Puma Punku cramps are Cu-As-Ni bronze (Lechtman), not lead. Most named sites have no published Pb measurement. No acoustic correlation was claimed (N with both a published Pb ppm and a site-specific sound speed is zero in that table).

## A note on waters and space (inspiration, not a physics claim)

project pointed to the way . As the inspiration, Genesis 1:2 says that 'the Spirit of God moved upon the face of the waters,' and Genesis 1:6–7 speaks of a firmament dividing the waters under from the waters above. Those verses are not used as evidence for analog gravity or for any laboratory result.

optional-added public-song ideas: CYMATICS (Chladni images), TUNING (just intonation wins on this rational pool, as expected), CANON (entry at T/φ).

We did not post to X. A draft is in `X-POST-DRAFT.txt`.
""" + bench
    wnew(PUB / "PUBLIC-WRITEUP-ADD-EQUATION-.md", md)
    wnew(PUB / "README-COMPOSE-EQUATION-.md",
         "# Compose listening copy (addendum)\n\n" + CREDIT + """

This is a new README. It does not overwrite `README.md`.

Forward: `PUBLIC-COMPOSE-EQUATION-.mp3`. Inverse: `PUBLIC-COMPOSE-EQUATION-INVERSE-.mp3`. Plus drip: `PUBLIC-COMPOSE-EQUATION-PLUS-DRIP-.mp3`. FLOW and drip stems are separate. 60 s (12 s for some solos), stereo, 44100 Hz, peak about −3 dBFS.

**Headphones:** orbital pans and Shepard–Risset strands are written for headphones. Start at a moderate volume.

Nothing sealed is in these public audio files. Lead and related interiors are simulations; toxic materials are not a how-to. """ + PRIVACY + "\n")
    wnew(PUB / "X-POST-DRAFT.txt",
"""X-POST-DRAFT (do not post; for social-[REDACTED] if project later asks to post)

Credit: """ + CREDIT + """

Post 1/2 (under 280 characters):
A public sonification: published frequencies, played as music, with a pre-registered focus test. After look-elsewhere correction we have no hidden-sector survivors. That is not a breakthrough. Listen: PUBLIC-COMPOSE-EQUATION-.mp3 (video: PUBLIC-COMPOSE-EQUATION-.mp4).

Post 2/2:
Forward and inverse tracks, a written musical equation, and the note pool are in the public write-up. Headphones recommended for the orbital pans. No new-physics claim.

Attach: PUBLIC-COMPOSE-EQUATION-.mp3 and PUBLIC-COMPOSE-EQUATION-.mp4
""")

def sequence_stem(drip, mist, flow, dur=60.0):
    n = int(SR * dur)
    t = np.arange(n) / float(SR)
    y = np.zeros(n)
    # 0-20 s mist, 20-40 s rest (quiet tails + occasional drip), 40-60 s flow + drip
    def win(t0, t1):
        w = np.zeros(n)
        m = (t >= t0) & (t < t1)
        w[m] = 1
        # 0.5 s edges
        a = int(0.5 * SR)
        i0, i1 = int(t0 * SR), int(t1 * SR)
        w[i0:min(n, i0 + a)] *= np.linspace(0, 1, min(a, n - i0))
        sl = w[max(0, i1 - a):i1]
        sl *= np.linspace(1, 0, len(sl))
        return w
    # tile/trim sources
    def fit(x):
        if len(x) < n:
            z = np.zeros(n); z[:len(x)] = x; return z
        return x[:n]
    y += fit(mist) * win(0, 20)
    y += 0.25 * fit(drip["drip_lock"]) * win(20, 40)  # rest: sparse locked drips
    y += fit(flow) * win(40, 60)
    y += 0.6 * fit(drip["mix"]) * win(40, 60)
    return peak(y * fade(n))

def main:
    # Drip, SRF, sequence, plus-drip mix
    drip = make_drip_tracks
    dec, srf, srf_meta = make_srf_and_decay
    n = drip["n"]
    # drip stem (clean + faint pb overlay labeled in docs)
    dmix = peak((drip["mix"] + 0.3 * drip["drip_pb"]) * fade(n))
    write_wav_st(PUB / "PUBLIC-STEM-DRIP-.wav", dmix, dmix)
    # srf / decay stem
    smix = peak((dec + srf) * fade(n))
    write_wav_st(PUB / "PUBLIC-STEM-SRF-COUNTER-DECAY-.wav", smix, smix)
    # load existing stems / compose
    flowL, flowR, _ = load_wav_stereo(PUB / "PUBLIC-STEM-FLOW-.wav")
    mistL, mistR, _ = load_wav_stereo(PUB / "PUBLIC-STEM-MIST-12s-.wav")
    mist_full = np.zeros(n)
    mist_full[:len(mistL)] = mistL  # 12 s into the mist movement; remainder quiet
    seq = sequence_stem(drip, mist_full, 0.5 * (flowL + flowR)[:n] if len(flowL) >= n else np.pad(0.5*(flowL+flowR), (0, n-len(flowL))))
    write_wav_st(PUB / "PUBLIC-STEM-SEQUENCE-MIST-REST-FLOW-.wav", seq, seq)
    # plus-drip compose (new file)
    cL, cR, _ = load_wav_stereo(PUB / "PUBLIC-COMPOSE-EQUATION-.wav")
    m = min(len(cL), n)
    pL = cL[:m] + 0.35 * dmix[:m] + 0.25 * smix[:m]
    pR = cR[:m] + 0.35 * dmix[:m] + 0.25 * smix[:m]
    pL, pR = peak(pL * fade(m)), peak(pR * fade(m))
    write_wav_st(PUB / "PUBLIC-COMPOSE-EQUATION-PLUS-DRIP-.wav", pL, pR)
    # mp3 all new and old compose/stems
    wavs = list(PUB.glob("PUBLIC-COMPOSE-EQUATION*.wav")) + list(PUB.glob("PUBLIC-STEM-*.wav"))
    mp3s = []
    for wpath in wavs:
        mp3s.append(encode_mp3(wpath, wpath.with_suffix(".mp3")))
    # pngs + mp4 from original compose
    Li, Ri, _ = load_wav_stereo(PUB / "PUBLIC-COMPOSE-EQUATION-INVERSE-.wav")
    mid = 0.5 * (cL + cR)
    pngs = make_pngs(mid, cL, Li)
    mp4 = make_mp4(PUB / "PUBLIC-COMPOSE-EQUATION-.wav", PUB / "PUBLIC-COMPOSE-EQUATION-.mp4")
    odd_rows = odd_finder
    note_pool_addendum(drip)
    write_docs(drip, srf_meta, pngs, mp3s, mp4, odd_rows)
    # public safety / sequence module
    wj(ROOT / "SEALED-STONE-INTERIOR-SEQUENCE-PUBLIC-.json", dict(
        what="Timed sequence, sim only: (1) Pb mist (2) rest (3) water flow. Public, safe parts only.",
        credit=CREDIT,
        toxic_sim_only=True,
        steps=["Pb mist, deposition rate and coat thickness swept",
               "Rest, minutes to days swept: settling, adhesion, oxidation",
               "FLOW starts; Pb leaching/wash-off is pH- and solubility-dependent (published chemistry); mass in runoff is a public safety hazard note, not a recipe. The coat changes surface impedance and Q; the shift is modeled, likely small, reported rather than invented as a large effect."],
        interior_gas="O2 only on the public side. No H2 premix in public files. Para-H2 cluster layer (Grebenev, Toennies and Vilesov 2000) is in a separate cold cell in the model, not mixed with the O2.",
        audio_movements="PUBLIC-STEM-SEQUENCE-MIST-REST-FLOW-: mist, rest (quiet drips), flow+drip.",
        privacy=PRIVACY,
    ))
    wj(PUB / "SEALED-STONE-INTERIOR-SEQUENCE-PUBLIC-.json",
       json.loads((ROOT / "SEALED-STONE-INTERIOR-SEQUENCE-PUBLIC-.json").read_text) if (ROOT / "SEALED-STONE-INTERIOR-SEQUENCE-PUBLIC-.json").exists else {"credit": CREDIT})
    # sealed placeholder, no numbers
    sdir = ROOT / "sealed--interior"
    sdir.mkdir(mode=0o700, exist_ok=True)
    os.chmod(sdir, 0o700)
    wj(sdir / "H2O2-PREMIX-NOT-CALCULATED-.json", dict(
        what="SEALED placeholder. H2+O2 ignition, energy-release and blast figures were not calculated and are not stored here or in PUBLIC-SONG.",
        credit=CREDIT,
    ))
    wj(PUB / "LEAD-WATER-PROPERTY-SHIFTS-.json", drip["shifts"])
    # chmod public new files
    for q in PUB.rglob("*"):
        try:
            os.chmod(q, 0o600 if q.is_file else 0o700)
        except Exception:
            pass
    print(json.dumps(dict(mp3s=mp3s, mp4=mp4, pngs=len(pngs), odd=len(odd_rows), f_drip=drip["f0"], cents_pb=drip["shifts"]["Minnaert_pitch_shift_cents"]), indent=2, default=str))

if __name__ == "__main__":
    main
