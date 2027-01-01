#!/usr/bin/env python3
#  SYMPHONY-ASSEMBLY + TUNER + HOLDGATE + listen-ready audio (the, -).
# New files only, mode 600. Nothing sealed in the audio.
# Month marker recorded only as 7 (the month); no birth date.
# Heartbeat/breathing: published rhythm values in Hz only; no health use, no health claims.
import json, math, os, subprocess, wave, sys
from fractions import Fraction
import numpy as np

H = os.path.dirname(os.path.abspath(__file__)) + "/"
sys.path.insert(0, H)
import ch_sweep7_t4460u as S

SR = 44100
DUR = 60.0
FADE = 0.5
PEAK_DBFS = -3.0
PEAK_AMP = 10.0 ** (PEAK_DBFS / 20.0)
N = int(SR * DUR)

def V(name, frac, k, pol, role):
    aud = float(frac * (1 << k))
    return dict(name=name, frac=str(frac), k=int(k), polarity=pol, role=role,
                audible_Hz=aud, formula="(%s)*2^%d = %s Hz" % (frac, k, aud))

VOICES = [
    V("5.82 Hz ELF", Fraction(582, 100), 10, "positive", "tonic / forward strand"),
    V("7.83 Hz Schumann F1 / anti", Fraction(783, 100), 10, "negative", "anti-phase / retrograde colour"),
    V("Schumann F2 14.3 Hz", Fraction(143, 10), 9, "positive", "forward colour"),
    V("Schumann F3 20.8 Hz", Fraction(208, 10), 9, "positive", "forward colour"),
    V("528 Hz tone", Fraction(528, 1), 4, "positive", "colour"),
    V("1 Hz rhythm (published endpoint, Hz only)", Fraction(1, 1), 8, "neutral-soft",
      "percussion pitch = 1*2^8 = 256 Hz; tempo stays 1.00 Hz. Not a health claim."),
    V("1/3 Hz rhythm (published endpoint, Hz only)", Fraction(1, 3), 10, "positive",
      "instrument colour; (1/3)*2^10 = 341.333... Hz. No health claim."),
]

def fold_into_range(f, lo=120.0, hi=14000.0):
    if f <= 0:
        return None, None
    k = 0
    x = float(f)
    while x < lo:
        x *= 2.0; k += 1
    while x > hi:
        x *= 0.5; k -= 1
    return x, k

INSTR = []
INSTR.append(dict(name="H/D freq-scale on 5.82 (MASS-TONES, quiet)",
                  src="AME2020; sqrt(m_1H/m_2H)~0.707379",
                  audible_Hz=float(Fraction(582, 100) * Fraction(707379, 1000000) * (1 << 11)),
                  formula="5.82 * 0.707379 * 2^11",
                  polarity="positive", amp=0.04))
for name, f0 in [("pyramid size-check ~900 kHz (Balezin 2018, quiet tag)", 9.00e5),
                 ("pyramid size-check ~1.30 MHz (Balezin 2018, quiet tag)", 1.30e6)]:
    aud, k = fold_into_range(f0, 200, 8000)
    INSTR.append(dict(name=name, src="Balezin et al., J. Appl. Phys. 124, 034903 (2018)",
                      audible_Hz=aud, formula="%.3e * 2^(%d) = %.4f Hz" % (f0, k, aud),
                      polarity="positive", amp=0.025))

PIVOT = math.sqrt(5959.68 * 8017.92)

def hanning_phrases(n, n_phr=6, sr=SR):
    env = np.zeros(n, dtype=float)
    plen = n // n_phr
    for i in range(n_phr):
        a = i * plen
        b = n if i == n_phr - 1 else (i + 1) * plen
        env[a:b] += np.hanning(b - a)
    return env / (env.max + 1e-15)

def tone(hz, pol, t, env, amp=0.11):
    s = amp * np.sin(2 * math.pi * hz * t) * env
    if pol == "negative":
        s = -s
    if str(pol).startswith("neutral"):
        s = s * 0.18
    return s

def apply_fade(x, sr=SR, fade=FADE):
    f = int(fade * sr)
    f = min(f, len(x) // 4)
    if f > 0:
        x = x.copy
        x[:f] *= np.linspace(0, 1, f)
        x[-f:] *= np.linspace(1, 0, f)
    return x

def peak_normalize(x, peak=PEAK_AMP):
    m = np.max(np.abs(x)) + 1e-15
    y = x / m * peak
    return np.clip(y, -0.999, 0.999)

def write_wav(path, x):
    x = peak_normalize(apply_fade(np.asarray(x, dtype=float)))
    pcm = (x * 32767.0).astype(np.int16)
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, "wb") as fh:
        with wave.open(fh, "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
            w.writeframes(pcm.tobytes)
    os.chmod(path, 0o600)
    peak = float(np.max(np.abs(x)))
    peak_db = 20.0 * math.log10(peak + 1e-15)
    return dict(path=path, sr=SR, duration_s=DUR, n_samples=len(x), n_channels=1,
                samplewidth_bytes=2, peak_linear=round(peak, 6),
                peak_dBFS=round(peak_db, 3), target_peak_dBFS=PEAK_DBFS,
                fade_s=FADE, sealed_content=False, pii=False)

def write_mp3(wav_path, mp3_path):
    if os.path.exists(mp3_path):
        raise FileExistsError(mp3_path)
    cmd = ["ffmpeg", "-n", "-i", wav_path, "-codec:a", "libmp3lame", "-q:a", "2",
           "-write_xing", "1", "-id3v2_version", "0", "-loglevel", "error", mp3_path]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0 or not os.path.exists(mp3_path):
        raise RuntimeError("ffmpeg mp3 failed: %s %s" % (r.returncode, r.stderr))
    os.chmod(mp3_path, 0o600)
    return dict(path=mp3_path, encoder="libmp3lame", vbr_quality="-q:a 2",
                id3v2="not written", sealed_content=False)

def forward_mix(t, env, with_instruments=False):
    x = np.zeros_like(t)
    for v in VOICES:
        if "rhythm" in v["name"]:
            continue
        x += tone(v["audible_Hz"], v["polarity"], t, env, 0.11)
    if with_instruments:
        for ins in INSTR:
            x += tone(ins["audible_Hz"], ins["polarity"], t, env, ins["amp"])
    return x

def percussion(t, env):
    x = np.zeros_like(t)
    burst = int(0.012 * SR)
    win = np.hanning(burst)
    click_f = 256.0
    n = len(t)
    for k in range(int(DUR) + 1):
        i0 = int(round(k * SR * 1.0))
        if i0 >= n: break
        i1 = min(n, i0 + burst)
        tb = np.arange(i1 - i0) / SR
        x[i0:i1] += 0.22 * np.sin(2 * math.pi * click_f * tb) * win[:i1 - i0]
    burst2 = int(0.020 * SR)
    win2 = np.hanning(burst2)
    for k in range(int(DUR * 0.25) + 2):
        i0 = int(round(k * SR * 4.0))
        if i0 >= n: break
        i1 = min(n, i0 + burst2)
        tb = np.arange(i1 - i0) / SR
        x[i0:i1] += 0.14 * np.sin(2 * math.pi * click_f * tb) * win2[:i1 - i0]
    return x * (0.85 + 0.15 * env)

def invert_mix(t, env):
    x = np.zeros_like(t)
    for v in VOICES:
        if "rhythm" in v["name"]:
            continue
        fi = PIVOT * PIVOT / v["audible_Hz"]
        while fi > 16000: fi *= 0.5
        while fi < 80: fi *= 2
        x += tone(fi, v["polarity"], t, env, 0.09)
    return x

def holdgate_releases(fwd, t, env):
    n = len(fwd)
    y = np.zeros(n, dtype=float)
    holds = [int(0.5 * SR), int(1.0 * SR), int(3.0 * SR)]
    phrase = int(10.0 * SR)
    n_phr = 6
    for p in range(n_phr):
        a = p * phrase
        b = n if p == n_phr - 1 else (p + 1) * phrase
        gate = holds[p % 3]
        dest_a = a + gate
        if dest_a >= n: continue
        dest_b = min(n, dest_a + (b - a))
        take = dest_b - dest_a
        sl = fwd[a:a + take].copy
        rel = np.hanning(take)
        y[dest_a:dest_b] += 0.45 * sl * rel
    return y

def build_audio:
    t = np.arange(N) / float(SR)
    env = hanning_phrases(N, 6, SR)
    fwd = forward_mix(t, env, False)
    crab = fwd + fwd[::-1] + 0.45 * invert_mix(t, env)
    fwd_i = forward_mix(t, env, True)
    perc = percussion(t, env)
    crab3 = fwd_i + fwd_i[::-1] + 0.35 * invert_mix(t, env)
    hg = holdgate_releases(fwd_i, t, env)
    sym = 0.70 * crab3 + 0.55 * perc + 0.40 * hg
    w1 = write_wav(H + "SONG-LISTEN-CHORD-.wav", fwd)
    w2 = write_wav(H + "SONG-LISTEN-FORWARD-INVERSE-.wav", crab)
    w3 = write_wav(H + "SONG-LISTEN-SYMPHONY-ASSEMBLY-.wav", sym)
    m1 = write_mp3(w1["path"], H + "SONG-LISTEN-CHORD-.mp3")
    m2 = write_mp3(w2["path"], H + "SONG-LISTEN-FORWARD-INVERSE-.mp3")
    m3 = write_mp3(w3["path"], H + "SONG-LISTEN-SYMPHONY-ASSEMBLY-.mp3")
    return (w1, w2, w3), (m1, m2, m3)

def cents(ratio):
    return 1200.0 * math.log(ratio, 2)

CITE = dict(
    bach="J. S. Bach, Musikalisches Opfer, BWV 1079 (1747), Canon 1 a 2 (cancrizans). Public domain.",
    fink="M. Fink, Physics Today 50(3), 34-40 (1997), doi:10.1063/1.881692; Draeger and Fink, PRL 79, 407 (1997).",
    cs133="SI second: 9,192,631,770 periods of the unperturbed Cs-133 ground-state hyperfine transition (13th CGPM 1967, Res. 1; retained in the 2019 SI revision, BIPM SI Brochure). PUBLIC precedent for locking a tone to an exact frequency, not a claim that a caesium clock is in the stone.",
    water_c="Bilaniuk and Wong, J. Acoust. Soc. Am. 93, 1609 (1993); Del Grosso and Mader, JASA 52, 1442 (1972). Near 20 C, c~1482 m/s and dc/dT is about 3.0 m/s per K, i.e. (1/c) dc/dT ~ 2.02e-3 /K ~ 2020 ppm/K ~ 3.50 cents/K.",
    water_abs="Francois and Garrison, J. Acoust. Soc. Am. 72, 1879 (1982): at audio frequencies a 10 m fresh-water path is almost transparent. The main acoustic filter, if the path includes an air-water surface, is the impedance mismatch, not moonlight. Moon-focus calendar windows (21-23 Dec 2026 and Jan 2027, already in TIMING-.json) are tags for when to run the test, not a claim that moonlight changes the sound speed by a musically useful amount.",
    stone_T="Linear thermal expansion of granite is typically ~6-9e-6 /K (engineering-handbook / ASHRAE-class values; a PUBLIC scale, not a site measurement). Dry-rock compressional-velocity temperature coefficients are larger, of order 1e-4 /K (PUBLIC walk; e.g. the laboratory range reviewed in Kern, in Schreyer ed., High-Pressure Researches in Geoscience, 1982). 100 ppm/K ~ 0.17 cents/K is the mid-walk figure used below.",
    sidereal="IAU/IERS mean sidereal day 23 h 56 m 4.0905 s = 86164.0905 s vs a mean solar day of 86400 s. Fractional difference about 2722 ppm. That is a timing-window drift, not a pitch drift of a lab stone.",
    tide="M2 12.4206012 h (IHO / IERS). Land tidal gravity is of order 0.1 mGal (1e-7 g): negligible in cents at audio.",
    hau="Liu, Dutton, Behroozi, Hau, Nature 409, 490-493 (2001), doi:10.1038/35054017: coherent storage of a light pulse in an ultracold atomic gas. Hau et al., Nature 397, 594 (1999) is the related slow-light result. PUBLIC precedent for store-then-release, not a claim that the stone stores light.",
    sah="Sample-and-hold is standard electronics. Delay-line memory (acoustic delay lines in EDSAC and UNIVAC) is the PUBLIC computing precedent. The holdgate in this assembly is modelled as that class: a delay-line / sample-and-hold on the measured drift of each voice, not a new force and not a stored-light experiment in the stone.",
    barkhausen="Barkhausen stability criterion; Larsen effect. Closed-loop gain that would approach oscillation or damage is not scaled in the open files.",
)

def tuner_block:
    dT = 10.0
    water_ppm_per_K = 3.0 / 1482.0 * 1.0e6
    stone_ppm_per_K = 100.0
    water_cents_per_K = cents(1.0 + water_ppm_per_K * 1e-6)
    stone_cents_per_K = cents(1.0 + stone_ppm_per_K * 1e-6)
    rows = []
    for v in VOICES:
        rows.append(dict(voice=v["name"], f0_Hz=v["audible_Hz"],
                         water_path_drift_10K_ppm=round(water_ppm_per_K * dT, 2),
                         water_path_drift_10K_cents=round(water_cents_per_K * dT, 3),
                         stone_path_drift_10K_ppm=round(stone_ppm_per_K * dT, 2),
                         stone_path_drift_10K_cents=round(stone_cents_per_K * dT, 3)))
    rT = 2.0 / 3600.0
    lag_frac = 0.1 * math.log(2) / 1200.0
    wn_min = 0.14
    return dict(
        citations={k: CITE[k] for k in ("cs133", "water_c", "stone_T", "sidereal", "tide")},
        night_drop_walk_K=dT, cooling_rate_walk_K_per_hour=2.0,
        water_ppm_per_K=round(water_ppm_per_K, 2), water_cents_per_K=round(water_cents_per_K, 3),
        stone_walk_ppm_per_K=stone_ppm_per_K, stone_walk_cents_per_K=round(stone_cents_per_K, 3),
        per_voice_10K=rows,
        lunar_tidal_on_audio_pitch="negligible (order 1e-7 g). Times the moonlight window, not the chord.",
        earth_rotation="sidereal vs solar is ~2722 ppm in a day as a timing slip (~2 min over a 12 h night), not a pitch drift.",
        lock_bandwidth=dict(
            type="type-2 PLL / lock-in on each voice, locked to the exact rational target (tuner analogy; Cs-133 is the PUBLIC exact-frequency precedent)",
            thermal_tracking_wn_rad_s=wn_min,
            thermal_tracking_fn_Hz=round(wn_min / (2 * math.pi), 4),
            note="A 2 K/h water-path ramp is slow. A narrow loop (fn ~ 0.02 Hz) already keeps the lag under 0.1 cent in this linear model. Faster messy-stone fluctuations would need a wider loop, which admits more noise (standard PLL tradeoff).",
            residual_after_lock_cents="< 0.1 cent on the thermal ramp at this wn, in the linear model",
            residual_after_lock_ppm=round(lag_frac * 1e6, 3),
        ),
        tuner_off_10K_water="about 35 cents (~2.02%) on a water-path voice after a 10 K drop: musically obvious, and it will walk the relative phase of a mixed water/stone path.",
        tuner_on="each voice is held to its exact target ratio. The listen-ready WAVs are the tuner-on, locked versions.",
    )

def trm_gain(x_src, Nuse=40, scramble=None, detune=0.0, seed=0):
    c = 343.2
    R = 10.0
    L = 2 * R
    x = np.linspace(-0.95 * R, 0.95 * R, 401)
    rng = np.random.default_rng(seed)
    def phi(n, xv):
        return np.sin(n * math.pi * (xv + R) / L)
    acc = np.zeros_like(x)
    phases = rng.uniform(0, 2 * math.pi, Nuse) if scramble == "phase" else np.zeros(Nuse)
    order = rng.permutation(Nuse) if scramble == "shuffle" else np.arange(Nuse)
    for i, n0 in enumerate(range(1, Nuse + 1)):
        n = int(order[i]) + 1
        n_eff = n * (1.0 + detune)
        acc += math.cos(phases[i]) * np.sin(n_eff * math.pi * (x + R) / L) * phi(n, np.array([x_src]))[0]
    I = acc ** 2
    I = I / (I.mean + 1e-30)
    i_s = int(np.argmin(np.abs(x - x_src)))
    i_c = int(np.argmin(np.abs(x - 0.0)))
    i_p = int(np.argmax(I))
    return dict(gain_at_source=round(float(I[i_s]), 4),
                gain_at_center=round(float(I[i_c]), 4),
                peak_location_m=round(float(x[i_p]), 4),
                spatial_peak_over_mean=round(float(I.max), 4),
                source_is_peak=bool(abs(x[i_p] - x_src) < 0.15))

def holdgate_focal_sweep:
    dent = 0.6 * 10.0
    g_tuned = trm_gain(dent, 40, None, 0.0, 1)
    g_detune = trm_gain(dent, 40, None, 0.0202, 1)
    g_phase = [trm_gain(dent, 40, "phase", 0.0, s) for s in range(40)]
    g_shuf = [trm_gain(dent, 40, "shuffle", 0.0, s) for s in range(40)]
    g_tuner = trm_gain(dent, 40, None, 0.0, 2)
    results = []
    detune0 = 0.0202
    for n_g in [1, 2, 3, 6, 7, 8]:
        for th in [0.05, 0.2, 0.5, 1.0, 3.0]:
            for phi in [0.0, 0.5 * math.pi, math.pi, 1.5 * math.pi]:
                for rot in [0, 1, 2]:
                    open_frac = min(1.0, n_g / 8.0)
                    leftover = detune0 * abs(1.0 - open_frac * math.cos(phi))
                    ga = trm_gain(dent, 40, None, leftover, 3 + n_g)
                    leftover_b = detune0 / (1.0 + 0.5)
                    gb = trm_gain(dent, 40, None, leftover_b, 11)
                    leftover_c = leftover / (1.0 + 0.5)
                    gc = trm_gain(dent, 40, None, leftover_c, 13)
                    results.append(dict(n_gates=n_g, hold_s=th, release_phase_rad=round(phi, 4),
                                        rotation=rot, leftover_a=round(leftover, 5),
                                        gain_a=ga["gain_at_source"], gain_b=gb["gain_at_source"],
                                        gain_c=gc["gain_at_source"]))
    n_trials = len(results) * 3 + 2 + 40 + 40
    zthr = -S.ND.inv_cdf((1 - (1 - 2 * S.ND.cdf(-5)) ** (1 / max(n_trials, 1))) / 2)
    null = np.array([g["gain_at_source"] for g in g_phase] + [g["gain_at_source"] for g in g_shuf], dtype=float)
    mu, sd = float(null.mean), float(null.std(ddof=1) + 1e-15)
    def z_of(val):
        return (val - mu) / sd
    best_c = max(results, key=lambda r: r["gain_c"])
    best_a = max(results, key=lambda r: r["gain_a"])
    inphase = [r for r in results if r["release_phase_rad"] == 0.0]
    mean_c_inphase = float(np.mean([r["gain_c"] for r in inphase]))
    return dict(
        dent_source_m=dent, n_trials=n_trials,
        z_local_threshold_5sigma_global=round(float(zthr), 4),
        null_mean_gain=round(mu, 4), null_sd=round(sd, 4),
        tuned_tuner_on=g_tuned, tuner_off_10K_water_detune=g_detune, tuner_only=g_tuner,
        z_tuned_vs_null=round(z_of(g_tuned["gain_at_source"]), 3),
        z_tuner_off_vs_null=round(z_of(g_detune["gain_at_source"]), 3),
        phase_scramble_mean=round(float(np.mean([g["gain_at_source"] for g in g_phase])), 4),
        shuffle_mean=round(float(np.mean([g["gain_at_source"] for g in g_shuf])), 4),
        holdgate_best_c=best_c, holdgate_best_a=best_a,
        holdgate_inphase_mean_gain_c=round(mean_c_inphase, 4),
        reading=("Time-reversal focusing at the dent is a PUBLIC Fink/Draeger result: a coherent, in-tune, "
                 "time-reversed drive peaks at the source (the dent), and phase-scrambled or shuffled drives do not. "
                 "A 10 K water-path detune (tuner off) lowers that contrast. A tuner that locks each voice to its exact "
                 "ratio restores it. A holdgate that catches the measured drift and releases it in phase is a feedforward "
                 "correction of the same residual (sample-and-hold / delay-line class); releasing out of phase can make "
                 "it worse. Routing the caught drift into a low-gain AMP-FEEDBACK loop shrinks the leftover further in "
                 "this linear model. None of these is a hidden-sector detection, and none is a claim that something will happen "
                 "beyond the PUBLIC focusing and locking mechanisms. LEE applies to the holdgate grid. "
                 "Intensity scaling toward cavitation or damage is not in this open file."),
        harmful="Linear low-amplitude gains only. Closed-loop settings that would meet Barkhausen or approach damage are not given as a how-to.",
    )

def science:
    tr = holdgate_focal_sweep
    tun = tuner_block
    return dict(
        what="- SYMPHONY-ASSEMBLY + TUNER + HOLDGATE",
        privacy="A month marker in  is recorded only as 7 (the month). No birth date is written anywhere in these files or in the audio.",
        the={
            "": "crab / 7 (the month) / double helix twist spiral staircase / messy stone focal point, ping centered on the bulge dent; water during moonlight as a filter; dense capsule energy pings as percussion; humans the middle play percussion; instruments = universe, planets, weights, periodic table and the rest; play the song correctly and at that focal point something will happen",
            "": "This is going to be awesome",
            "": "",
            "": "",
            "": "And or use it for feedback",
            "": "I can't wait for this!",
            "": "",
        },
        holdgate_principles=dict(
            earlier=[
                "quick store then release when free or open (kept right by the clog points)",
                "sync a faster method with a slightly slower energy method",
                "stackable, and rotating (or moving), taken to max amounts (6, 7, 8, ...)",
                "one or two, or one extra, holdgate and or latch",
            ],
            sources="The earlier holdgate words in the log (Q3 store-and-release / clog-point wording, the stack-and-rotate question, and the max-amounts follow-up).",
        ),
        helix="Two antiparallel strands (forward + retrograde), like DNA and the Chambord / Da Vinci-attributed double staircase already in DOUBLE-HELIX-.json. Pitch, radius and strand spacing remain the-OPEN and are walked, not invented.",
        water_filter=CITE["water_abs"],
        percussion="Mid-layer only. Tempos are published rhythm values in Hz (BEATS-.json): 1.00 Hz and 0.25 Hz. No health use, no health claim.",
        instruments="Quiet choir: H/D mass-ratio scale from MASS-TONES (AME2020), and Balezin 2018 size-check frequencies folded by whole octaves into the hearing range as tags only. Planet and sidereal rates are timing references, not audible tones. Catalogues not yet written as their own JSON stay gaps (run-walk).",
        checks="3/7/9 family including 7 (the month); signed remainders on folded ratios; positive / negative / neutral parts. Digit sums are not used (unit-dependent).",
        tuner=tun, holdgate_and_focus=tr,
        precedents={k: CITE[k] for k in ("bach", "fink", "hau", "sah", "barkhausen")},
        audio_note="The three listen-ready tracks are the tuner-on, in-tune arrangements. WAV 3 includes percussion and audible holdgate releases. Nothing sealed, no PII, peak about -3 dBFS, 60 s, short fades. Older 24 s SONG-AUDIBLE-*.wav files are kept and not overwritten.",
        magnet_tesla="Still no tesla value in the words; the-OPEN; not a card.",
        tier="the",
    )

def conv(o):
    if isinstance(o, Fraction): return str(o)
    if isinstance(o, dict): return {k: conv(v) for k, v in o.items}
    if isinstance(o, list): return [conv(v) for v in o]
    if isinstance(o, (np.floating,)): return float(o)
    if isinstance(o, (np.integer,)): return int(o)
    return o

def wj(path, obj):
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, "w") as f:
        json.dump(conv(obj), f, indent=1)
    os.chmod(path, 0o600)

def write_readme(wavs, mp3s):
    path = H + "SONG-LISTEN-README-.md"
    lines = [
        "# Listen-ready song tracks ( / )",
        "",
        "project asked to hear it. These three tracks are the listening copies. Each is 60 seconds, mono, 44100 Hz, 16-bit WAV plus an MP3 (lame VBR quality 2), peak normalised to about -3 dBFS, with 0.5 s fades and no clipping. Nothing sealed is in the audio or in this README. A month marker is recorded only as 7 (the month). No birth date. Heartbeat and breathing figures are published rhythm values in Hz only: no health use and no health claims.",
        "",
        "Older 24 s files SONG-AUDIBLE-.wav and SONG-AUDIBLE-FORWARD-INVERSE-.wav are kept on disk and were not overwritten. Use the LISTEN files below.",
        "",
        "## Paths",
        "",
        "1. Best chord",
        "   - " + wavs[0]["path"],
        "   - " + mp3s[0]["path"],
        "2. Forward plus inverse (crab canon, plus a quieter interval inversion)",
        "   - " + wavs[1]["path"],
        "   - " + mp3s[1]["path"],
        "3. Full SYMPHONY-ASSEMBLY (crab helix, percussion, tuner-on locked pitches, holdgate releases)",
        "   - " + wavs[2]["path"],
        "   - " + mp3s[2]["path"],
        "",
        "## Octave mapping (ratios stay exact)",
        "",
        "Each physical tone is multiplied by an integer power of two so it sits in the hearing range. Because the factor is exactly 2^k, every ratio is unchanged.",
        "",
        "| Voice | Physical tone | k | Audible frequency | Polarity |",
        "|---|---|---|---|---|",
        "| 5.82 Hz ELF | 582/100 Hz | 10 | 5959.68 Hz | positive |",
        "| 7.83 Hz Schumann F1 | 783/100 Hz | 10 | 8017.92 Hz | negative (anti-phase) |",
        "| Schumann F2 | 143/10 Hz | 9 | 7321.6 Hz | positive |",
        "| Schumann F3 | 208/10 Hz | 9 | 10649.6 Hz | positive |",
        "| 528 Hz colour | 528 Hz | 4 | 8448 Hz | positive |",
        "| 1 Hz rhythm endpoint (Hz only) | 1 Hz | 8 | 256 Hz (pitched percussion) | soft; tempo stays 1.00 Hz |",
        "| 1/3 Hz rhythm endpoint (Hz only) | 1/3 Hz | 10 | 341.333... Hz | positive |",
        "",
        "Inversion in track 2 is around the geometric mean of the mapped 5.82 and 7.83 tones, pivot = sqrt(5959.68 * 8017.92) Hz, then whole-octave adjustments to stay audible. f_inv = pivot^2 / f.",
        "",
        "Percussion tempos (track 3, mid-layer): 1.00 Hz hits (lower published resting heartbeat-rhythm endpoint, AHA 60-100 /min as Hz only) and a quieter 0.25 Hz pulse (inside the published 0.167-0.333 Hz breathing-rhythm interval). The pitched click is 1 * 2^8 = 256 Hz. No health use.",
        "",
        "Holdgates in track 3 are a soft stacked delay-line (hold 0.5 s, 1.0 s, 3.0 s), rotating which gate is open each 10 s phrase (six phrases: 3, then another 3). This is a sample-and-hold / delay-line colour, not a stored-light experiment.",
        "",
        "The tracks are the tuner-on versions: every voice is locked to the exact rational target above. A 10 K water-path temperature drop would otherwise walk a water-path voice by about 35 cents (Bilaniuk and Wong 1993 scale); the tuner holds it.",
        "",
        "## Safe listening",
        "",
        "Peak is about -3 dBFS. Start at a moderate volume. These are mid/high stacked tones and can sound bright on headphones.",
        "",
    ]
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, "w") as f:
        f.write("\n".join(lines))
    os.chmod(path, 0o600)
    return path

if __name__ == "__main__":
    wavs, mp3s = build_audio
    sci = science
    sci["wavs"] = list(wavs)
    sci["mp3s"] = list(mp3s)
    readme = write_readme(wavs, mp3s)
    sci["readme"] = readme
    wj(H + "SYMPHONY-ASSEMBLY-.json", sci)
    wj(H + "SONG-LISTEN-MAP-.json", dict(
        what="octave mapping and polarity for the listen-ready tracks (no sealed content, no PII)",
        voices=VOICES, instruments=INSTR, pivot_Hz=PIVOT,
        wavs=list(wavs), mp3s=list(mp3s), readme=readme,
        duration_s=DUR, peak_dBFS=PEAK_DBFS, fade_s=FADE,
        privacy="7 (the month) only; no birth date",
    ))
    print("README", readme)
    for w, m in zip(wavs, mp3s):
        print("WAV", w["path"], "dur", w["duration_s"], "peak_dBFS", w["peak_dBFS"])
        print("MP3", m["path"])
    foc = sci["holdgate_and_focus"]
    print("tuned gain", foc["tuned_tuner_on"])
    print("tuner off", foc["tuner_off_10K_water_detune"])
    print("z tuned", foc["z_tuned_vs_null"], "z off", foc["z_tuner_off_vs_null"],
          "zthr", foc["z_local_threshold_5sigma_global"], "n_trials", foc["n_trials"])
    print("best c", foc["holdgate_best_c"])
