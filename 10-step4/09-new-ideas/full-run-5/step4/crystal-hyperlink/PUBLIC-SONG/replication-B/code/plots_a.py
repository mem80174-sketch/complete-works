import numpy as np, json, wave
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.signal import welch
from repb_common import *
FS = 44100; H = 2.0**-16
# fig1: quantisation sanity + spectra
fig, ax = plt.subplots(1, 3, figsize=(15, 4))
x = load_series('FULLMIX')[TIERA_START:TIERA_START+2**20]
ax[0].hist(x/H, bins=64, range=(-1, 1), density=True, color='#4477aa'); ax[0].axhline(0.5, color='k', ls='--', label='uniform')
ax[0].set_title('FULLMIX residual amplitude / half-LSB'); ax[0].legend(); ax[0].set_xlabel('residual / (half LSB)')
for nm, col in [('FULLMIX', '#4477aa'), ('NOTE-singing_coil', '#cc3311'), ('NOTE-harmonica', '#ee7733')]:
    y = load_series(nm)[TIERA_START:TIERA_START+2**20]; f, p = welch(y/y.std(), FS, nperseg=2**16)
    ax[1].semilogy(f, p, lw=0.6, label=nm, color=col)
ax[1].set_title('Spectrum (Welch, 0.67 Hz bins)'); ax[1].set_xlabel('Hz'); ax[1].legend()
D = json.load(open(WORK+'/tierA_analysis.json'))
nm = [r['name'].replace('NOTE-', '') for r in D['series']]; mf = [r['max_F'] for r in D['series']]
ax[2].bar(range(len(nm)), mf, color=['#cc3311' if r['n_lines_global5pct'] > 0 else '#999999' for r in D['series']])
ax[2].axhline(180.5, color='k', ls='--'); ax[2].set_yscale('log'); ax[2].set_xticks(range(len(nm))); ax[2].set_xticklabels(nm, rotation=90, fontsize=6)
ax[2].set_title('Tier A: strongest multitaper F per series\n(dashed = global 5% threshold, 180.5)')
plt.tight_layout(); plt.savefig(RB+'/png/REP-B-fig1-quantisation-and-lines.png', dpi=130); plt.close()
# fig: OF-5
w = wave.open(PS+'/PUBLIC-STEM-SRF-COUNTER-DECAY-.wav'); a = np.frombuffer(w.readframes(w.getnframes()), '<i2').reshape(-1, 2)/32768
xx = a.mean(1); t = np.arange(len(xx))/FS
from scipy.signal import butter, sosfiltfilt
sos = butter(4, 4.0, 'low', fs=FS, output='sos')
fig, ax = plt.subplots(figsize=(7, 4))
for f0, c in [(396.0, '#cc3311'), (528.0, '#4477aa'), (792.0, '#228833')]:
    z = xx*np.exp(-2j*np.pi*f0*t); env = np.hypot(sosfiltfilt(sos, z.real), sosfiltfilt(sos, z.imag))
    ax.plot(t[::441], 20*np.log10(env[::441]+1e-12), label=f'{f0:.0f} Hz', color=c)
ax.plot(t[::441], -14.7-8.686*t[::441]/40.0, 'k--', lw=0.7, label='exp(-t/40 s)')
ax.set_ylim(-45, -5); ax.set_xlabel('s'); ax.set_ylabel('line level (dB)'); ax.legend(); ax.set_title('OF-5: SRF-counter-decay stem, per-line envelopes')
plt.tight_layout(); plt.savefig(RB+'/png/REP-B-fig2-OF5-ringdown.png', dpi=130); plt.close()
print('ok')
