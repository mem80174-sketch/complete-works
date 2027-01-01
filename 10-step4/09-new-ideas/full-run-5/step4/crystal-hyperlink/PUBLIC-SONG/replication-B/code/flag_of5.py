import numpy as np, wave, json
from scipy.signal import butter, sosfiltfilt, find_peaks
from scipy.stats import spearmanr
from repb_common import *
w = wave.open(PS+'/PUBLIC-STEM-SRF-COUNTER-DECAY-.wav'); a = np.frombuffer(w.readframes(w.getnframes()), '<i2').reshape(-1, 2)/32768
x = a.mean(1); fs = 44100; t = np.arange(len(x))/fs
X = np.abs(np.fft.rfft(x*np.hanning(len(x)))); f = np.fft.rfftfreq(len(x), 1/fs)
lg = 20*np.log10(X+1e-12)
from scipy.ndimage import median_filter
bg = median_filter(lg, size=2001)
pk, _ = find_peaks(lg-bg, height=30, distance=40)
lines = []
sos = butter(4, 4.0, 'low', fs=fs, output='sos')
for p in pk:
    f0 = f[p]
    if f0 < 30: continue
    z = x*np.exp(-2j*np.pi*f0*t)
    re = sosfiltfilt(sos, z.real); im = sosfiltfilt(sos, z.imag); env = np.hypot(re, im)
    sl = slice(int(1.0*fs), int(58.5*fs))
    tt = t[sl][::441]; ee = env[sl][::441]
    ok = ee > 0
    c = np.polyfit(tt[ok], np.log(ee[ok]), 1)
    res = np.log(ee[ok])-np.polyval(c, tt[ok]); r2 = 1-res.var()/np.log(ee[ok]).var()
    # quadratic curvature test: is log-envelope linear (mono-exponential)?
    c2 = np.polyfit(tt[ok], np.log(ee[ok]), 2)
    lines.append(dict(f_Hz=float(f0), amp=float(np.mean(ee)), rate_per_s=float(-c[0]), tau_s=float(-1/c[0]) if c[0] < 0 else None, R2_linear=float(r2), quad_coeff=float(c2[0]), dB_change_over_57p5s=float(8.686*c[0]*57.5)))
lines.sort(key=lambda d: -d['amp'])
rho = spearmanr([l['amp'] for l in lines], [l['rate_per_s'] for l in lines]) if len(lines) > 3 else None
out = dict(n_lines=len(lines), lines=lines[:30], spearman_amp_vs_rate=(float(rho.statistic), float(rho.pvalue)) if rho else None,
           overall_rms_dB_first_5s_vs_last_5s=[float(20*np.log10(np.sqrt(np.mean(x[:5*fs]**2)))), float(20*np.log10(np.sqrt(np.mean(x[-6*fs:-fs]**2))))])
json.dump(out, open(WORK+'/flag_of5.json', 'w'), indent=1)
for l in lines[:12]: print(l)
print(out['n_lines'], out['spearman_amp_vs_rate'], out['overall_rms_dB_first_5s_vs_last_5s'])
# sustained-line characterisation and Q
sust = []
for l in lines:
    if l['R2_linear'] < 0.9:
        z = x*np.exp(-2j*np.pi*l['f_Hz']*t); env = np.hypot(sosfiltfilt(sos, z.real), sosfiltfilt(sos, z.imag))
        lv = {str(s): float(20*np.log10(env[int(s*fs)]+1e-12)) for s in [1, 5, 10, 15, 20, 30, 40, 50, 58]}
        sust.append(dict(f_Hz=l['f_Hz'], level_dB_at_seconds=lv, spread_dB_20_to_58s=float(max(lv[k] for k in ['20', '30', '40', '50', '58'])-min(lv[k] for k in ['20', '30', '40', '50', '58']))))
for l in lines:
    if l['tau_s']: l['Q_equiv_pi_f_tau'] = float(np.pi*l['f_Hz']*l['tau_s'])
out['sustained_lines'] = sust
out['note_Q'] = 'Q_equiv=pi*f*tau; SRF niobium cavities quoted ~1e10, so the stem models a ~1e5 Q ring.'
json.dump(out, open(WORK+'/flag_of5.json', 'w'), indent=1)
print(sust, [l.get('Q_equiv_pi_f_tau') for l in lines])
