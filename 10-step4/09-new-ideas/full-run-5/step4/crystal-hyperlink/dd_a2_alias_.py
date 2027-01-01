import json, os, sys, gc
from pathlib import Path
import numpy as np
from scipy import signal
sys.path.insert(0, str(Path(__file__).parent))
import ch_song_pipeline_t4460u_main as M
D = Path("PUBLIC-SONG/deep-dig")
r = M.render_song(); t44 = r["tracks"]; g44 = r["gain"]; L44 = r["L"]
del r; gc.collect()
g = M.render_song.__globals__
g["SR"] = 88200; M.env_fade.__defaults__ = (88200, M.FADE)
r2 = M.render_song(); t88 = r2["tracks"]; g88 = r2["gain"]; L88 = r2["L"]
del r2; gc.collect()
rows = []
for k in t44:
    if k not in t88: continue
    a = t44[k]; b = signal.resample_poly(t88[k], 1, 2, window=("kaiser", 12.0))[:len(a)]
    pa = np.sqrt(np.mean(a**2)) + 1e-30
    d = b - a
    f, Pd = signal.welch(d, fs=44100, nperseg=16384)
    hi = np.sum(Pd[f > 10000]) / (np.sum(Pd) + 1e-40)
    rows.append(dict(voice=k, rel_diff_dB=float(20*np.log10(np.sqrt(np.mean(d**2))/pa + 1e-30)),
                     peak_diff_freq_Hz=float(f[np.argmax(Pd)]), diff_share_above_10kHz=float(hi)))
rows.sort(key=lambda x: -x["rel_diff_dB"])
Ld = signal.resample_poly(L88, 1, 2, window=("kaiser", 12.0))[:len(L44)]
res = dict(gain44=g44, gain88=g88, gain_ratio=g88/g44,
           mix_rel_diff_after_gain_match_dB=float(20*np.log10(np.sqrt(np.mean((Ld*(g44/g88)-L44)**2))/np.sqrt(np.mean(L44**2)))),
           per_voice=rows)
p = D / "DD-PART-A2-ALIAS-PER-VOICE-.json"
if not p.exists():
    fd = os.open(p, os.O_WRONLY|os.O_CREAT|os.O_EXCL, 0o600); os.write(fd, json.dumps(res, indent=1).encode()); os.close(fd)
print(json.dumps(dict(gain_ratio=res["gain_ratio"], mix=res["mix_rel_diff_after_gain_match_dB"], top=rows[:14], bottom=rows[-5:]), indent=1))
