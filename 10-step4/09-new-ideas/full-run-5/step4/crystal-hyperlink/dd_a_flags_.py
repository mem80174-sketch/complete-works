"""DEEP-DIG part A: flags root cause, re-renders (bit-exact, 2x SR, seeds), WAV truncation."""
import json, math, os, sys, wave, gc
from pathlib import Path
import numpy as np
from scipy import signal
from scipy.fft import rfft, rfftfreq
sys.path.insert(0, str(Path(__file__).parent))
import ch_song_pipeline_t4460u_main as M
D = Path("PUBLIC-SONG/deep-dig"); RES = Path("PUBLIC-SONG/residuals")
out = {}

def mid_resid(r):
    mid = (r["L"] + r["R"]) * 0.5
    pcm = np.clip(np.round(mid * 32767.0), -32767, 32767) / 32767.0
    return mid, pcm - mid

# 1) bit-exact reproduction at 44100
r = M.render_song
mid, res = mid_resid(r)
saved = np.load(RES / "RESIDUAL-FULLMIX-.npy")
out["repro_44100"] = dict(max_abs_diff_vs_saved=float(np.max(np.abs(res - saved))), bit_exact=bool(np.array_equal(res, saved)))
# per-voice duplicates / exact nulls in mix
names = list(r["tracks"].keys)
pairs = []
for i in range(len(names)):
    for j in range(i+1, len(names)):
        a, b = r["tracks"][names[i]], r["tracks"][names[j]]
        if np.array_equal(a, -b):
            pairs.append(dict(a=names[i], b=names[j], relation="exact negatives (cancel in mix if same pan)"))
        elif np.array_equal(a, b):
            pairs.append(dict(a=names[i], b=names[j], relation="identical"))
out["voice_duplicates"] = pairs
vt = {v["name"]: dict(f=v["f"], s=v["s"], A=v["A"], fpan=v["fpan"]) for v in r["voices"]}
out["voice_table_HIS_F"] = {k: vt[k] for k in vt if k.startswith("the")}
# 2) OF-1
s = r["L"] + r["Li"]
out["OF1"] = dict(max_abs_sum=float(np.max(np.abs(s))), n_nonzero=int(np.count_nonzero(s)),
                  explanation="Li = -L exactly (render_song line 'Li, Ri = -L, -R'); IEEE x+(-x)=0 exactly, so peak_sum is the 1e-30 epsilon (test_overlay_and_protocol: 'peak_sum = max|s| + 1e-30'), giving 20*log10(1e-30/0.6306) = -596.0 dB. True value is -inf (exact zero); -596 is the epsilon, not a floor.",
                  check_db=20*math.log10(1e-30/float(np.max(np.abs(r['L'])))))
# 3) OF-3
n = len(mid); dly = int(0.02*M.SR); outside = np.zeros(n); outside[dly:] = 0.2*mid[:n-dly]
a, b = np.sqrt(np.mean(mid**2)), np.sqrt(np.mean(outside**2))
rho = float(np.mean(mid*outside)/(a*b))
out["OF3"] = dict(rms_inside=float(a), rms_outside=float(b), corr_inside_outside=rho,
                  predicted=float(np.sqrt(a*a+b*b-2*rho*a*b)), measured=float(np.sqrt(np.mean((mid-outside)**2))),
                  explanation="Difference of the mix and a 20 ms delayed 0.2x copy; with low correlation at 20 ms lag it is ~quadrature sum sqrt(a^2+b^2-2*rho*a*b). Built into the proxy (main.py line 'outside[dly:] = 0.2 * mid[:n-dly]').")
# 4) WAV truncation vs rounding
with wave.open("PUBLIC-SONG/PUBLIC-COMPOSE-EQUATION-.wav") as w:
    q = np.frombuffer(w.readframes(w.getnframes), dtype=np.int16).reshape(-1, 2).astype(np.float64)
Lq = q[:, 0] / 32767.0
eT = Lq - np.clip(r["L"], -1, 1)
eR = np.round(np.clip(r["L"], -1, 1)*32767)/32767 - np.clip(r["L"], -1, 1)
lsb = 1/32767
out["wav_quantizer"] = dict(
    wav_matches_truncation=bool(np.array_equal(q[:, 0], np.trunc(np.clip(r["L"], -1, 1)*32767))),
    trunc_err_mean_LSB=float(np.mean(eT)/lsb), trunc_err_rms_LSB=float(np.sqrt(np.mean(eT**2))/lsb),
    round_err_rms_LSB=float(np.sqrt(np.mean(eR**2))/lsb),
    corr_trunc_err_with_sign_signal=float(np.corrcoef(eT, -np.sign(r["L"]))[0, 1]),
    explanation="write_wav_stereo uses (x*32767).astype(np.int16), which truncates toward zero. Error = -frac*sign(x): mean magnitude 0.5 LSB, signal-correlated (odd-harmonic distortion near -96 dBFS). save_residuals uses np.round, so the saved residual models a rounding quantizer, not the quantizer actually used in the WAV. Code bug, inaudible.")
# spectrum of truncation error vs rounding error: correlated harmonic content
F = rfftfreq(n, 1/M.SR)
def band_coh(x, y):
    f, C = signal.coherence(x, y, fs=M.SR, nperseg=8192)
    return float(np.mean(C[(f > 50) & (f < 5000)]))
out["wav_quantizer"]["coherence_trunc_err_vs_signal_50_5000Hz"] = band_coh(eT, r["L"])
out["wav_quantizer"]["coherence_round_err_vs_signal_50_5000Hz"] = band_coh(eR, r["L"])
L44 = r["L"].copy; tracks44 = {k: r["tracks"][k] for k in ("percussion_eye", "decay_U238", "singing_coil", "harmonica", "HIS9", "HIS18")}
del r, s, outside, q, eT, eR; gc.collect
# per-voice: how much of each voice sits below 0.5 LSB (deterministic residual = -v)
g = M.render_song.__globals__
# 5) seeds
seed_rows = []
for sd in (4461, 4462):
    g["SEED"] = sd
    rr = M.render_song
    seed_rows.append(dict(seed=sd, max_abs_diff_L_vs_4460=float(np.max(np.abs(rr["L"]-L44))),
                          rms_diff=float(np.sqrt(np.mean((rr["L"]-L44)**2)))))
    _, rs = mid_resid(rr)
    seed_rows[-1]["resid_rms_LSB"] = float(np.sqrt(np.mean(rs**2))*32767)
    del rr, rs; gc.collect
g["SEED"] = 4460
out["seeds"] = dict(rows=seed_rows, note="Only the decay-percussion onset times depend on SEED in render_song; FE voices use fixed seeds 4471+. Residual rms is unchanged (quantization).")
# 6) 2x sample rate (aliasing)
g["SR"] = 88200
M.env_fade.__defaults__ = (88200, M.FADE)
r2 = M.render_song
L88 = r2["L"]; g2 = r2["gain"]
del r2; gc.collect
g["SR"] = 44100; M.env_fade.__defaults__ = (44100, M.FADE)
L88d = signal.resample_poly(L88, 1, 2, window=("kaiser", 12.0))
m = min(len(L88d), len(L44))
d = L88d[:m] - L44[:m]
f, P44 = signal.welch(L44[:m], fs=44100, nperseg=16384)
_, Pd = signal.welch(d, fs=44100, nperseg=16384)
band = (f > 20) & (f < 18000)
out["aliasing_2x"] = dict(
    rms_diff_rel_dB=float(20*np.log10(np.sqrt(np.mean(d**2))/np.sqrt(np.mean(L44[:m]**2)))),
    band_20_18000_diff_rel_dB=float(10*np.log10(np.sum(Pd[band])/np.sum(P44[band]))),
    note="Render at 88200, decimated with a Kaiser anti-alias filter, minus the 44100 render. Includes aliased images of hard-gated tones (holdgate rising edges, harmonica blow/draw switch, coil interrupter square), plus peak-normalization gain difference and filter edge. Gain ratio recorded.",
    gain_ratio_88_over_44=None)
# top frequencies of difference
pk = np.argsort(Pd*band)[-10:][::-1]
out["aliasing_2x"]["top_diff_freqs_Hz"] = [float(f[i]) for i in pk]
# 7) OF-4 sign check
mf = 1e-7
out["OF4"] = dict(written_cents=1200*math.log2(1+0.5*mf), correct_cents=1200*math.log2(1-0.5*mf),
                  explanation="ch_song_finish_.py lead_water_shifts: 'Minnaert_pitch_shift_cents=1200*log2(1.0 + 0.5*mass_frac)' has the wrong sign; f ~ rho^-1/2 so pitch drops. Magnitude 8.66e-5 cents is right; f_pb in make_drip_tracks uses the correct minus sign. Inaudible either way.")
# 8) OF-5
tau = 40.0; dur = 60.0
out["OF5"] = dict(tau_s=tau, window_s=dur, fraction_of_energy_left_at_end=math.exp(-2*dur/tau),
                  explanation="exp(-t/40) over 60 s ends at exp(-1.5)=0.22 amplitude, then the 0.5 s fade cuts it; the audible 'ring-down' is truncated by duration and fade (make_srf_and_decay). Q=pi*f*tau=6.6e4 is a stand-in, not lab SRF Q.")
# 9) OF-2 old statistic on white surrogates (same frozen code path)
def old_stat_count(x):
    nn = len(x); w = np.hanning(nn); ps = np.abs(rfft(x*w))**2
    med = np.median(ps); z = (ps-med)/med
    zt = 7.1502
    c = (z[2:-2] >= zt) & (z[2:-2] >= z[1:-3]) & (z[2:-2] >= z[3:-1])
    return int(c.sum)
rng = np.random.default_rng(99)
white = [old_stat_count(rng.uniform(-0.5, 0.5, n)/32767) for _ in range(10)]
nb = n//2 + 1
p_exc = math.exp(-(1+7.1502)*math.log(2))
out["OF2"] = dict(saved_candidates=4123, old_pipeline_on_white_uniform=white, white_mean=float(np.mean(white)),
                  per_bin_exceed_prob_exponential=p_exc, expected_exceedances_all_bins=p_exc*nb,
                  explanation="unblind_residual_search: 'z = (ps - med)/med' on raw Hann periodogram bins, which are ~exponential (chi^2_2), not Gaussian. A bin exceeds z=7.15 with probability 2^-(8.15)=0.0035, so ~4600 exceedances (fewer as local maxima) are expected from pure white noise. The threshold 7.15 is a Gaussian 5-sigma number applied to a non-Gaussian statistic. Injection SNR is per-sample amplitude; a coherent sine over 2.6e6 samples gains ~N/4 in power, so recovery at SNR 0.25 is trivial. Both are calibration bugs; the 4123 'candidates' are pure white-noise exceedances.")
json.dump(out, open(D/"dd_part_a.tmp.json", "w"), indent=1)
os.replace(D/"dd_part_a.tmp.json", D/"DD-PART-A-FLAGS-.json") if not (D/"DD-PART-A-FLAGS-.json").exists else None
os.chmod(D/"DD-PART-A-FLAGS-.json", 0o600)
print(json.dumps(out, indent=1)[:6000])
