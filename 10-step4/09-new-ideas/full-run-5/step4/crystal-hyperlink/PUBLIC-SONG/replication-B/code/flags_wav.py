import numpy as np, wave, glob, json, os
from repb_common import *
def rd(f):
    w = wave.open(f); n = w.getnframes(); ch = w.getnchannels()
    a = np.frombuffer(w.readframes(n), '<i2').reshape(-1, ch)
    return a, w.getframerate()
out = {}
tracks = sorted(glob.glob(PS+'/PUBLIC-*.wav'))
# ---- OF-1
res1 = []; combos = 0; hits = []
target = -596.0
for f in tracks:
    a, sr = rd(f); x = a.astype(float)/32768; xm = x.mean(1)
    s16 = a.astype(np.int32); z16 = np.abs(s16 + (-s16)).max()
    zf = np.abs(xm + (-xm)).max()
    ref = {'rms': float(np.sqrt(np.mean(xm**2))), 'peak': float(np.abs(xm).max())}
    for eps in [1e-30, 1e-300, 2.2e-16, 1e-12]:
        for rn, rv in ref.items():
            for form in ['20log10(eps/ref)', '10log10(eps/ref)']:
                v = 20*np.log10(eps/rv) if form.startswith('20') else 10*np.log10(eps/rv)
                combos += 1
                if abs(v-target) <= 0.05: hits.append(dict(track=os.path.basename(f), eps=eps, ref=rn, formula=form, value=float(v)))
    res1.append(dict(track=os.path.basename(f), int16_sum_max_abs=int(z16), float_sum_max_abs=float(zf), rms=ref['rms'], peak=ref['peak']))
out['OF-1'] = dict(per_track=res1, combos_tried=combos, hits_within_0p05dB=hits)
# ---- OF-3
target3 = 0.08712682991419995; rows = []; hits3 = []; tried = 0
for f in tracks:
    a, sr = rd(f); xm = (a.astype(float)/32768).mean(1); R = float(np.sqrt(np.mean(xm**2)))
    aimp = 1-target3/R
    row = dict(track=os.path.basename(f), rms=R, implied_attenuation=aimp, implied_dB=float(20*np.log10(aimp)) if aimp > 0 else None)
    for k in np.arange(0.5, 24.01, 0.5):
        tried += 1
        ak = 10**(-k/20)
        if aimp > 0 and abs(aimp/ak-1) < 0.005: hits3.append(dict(track=row['track'], dB=float(k), a=float(ak), implied=float(aimp)))
    rows.append(row)
out['OF-3'] = dict(per_track=rows, candidates_tried=tried, hits_within_0p5pct=hits3)
# ---- OF-4
fr = 1200/np.log(2)
d1 = 1e-4/1000.0                       # 100 ug/L = 1e-4 g/L over 1000 g/L
cents1 = -1200*np.log2(1-0.5*d1)       # frequency shifts by -0.5*d1 -> magnitude
d2 = d1*(1-1000/11340)
cents2 = -1200*np.log2(1-0.5*d2)
out['OF-4'] = dict(drho_over_rho_mass_only=d1, cents_mass_only=float(cents1), drho_over_rho_with_displacement=float(d2), cents_with_displacement=float(cents2),
                   flag_value=8.656170014763026e-05, ratio_mass_only=float(cents1/8.656170014763026e-05),
                   note='The flag value equals the mass-addition-only estimate to the printed precision; including the water displaced by dissolved lead lowers it by about 8.8%.')
json.dump(out, open(WORK+'/flags_wav.json', 'w'), indent=1, default=float)
print(json.dumps(out['OF-1']['hits_within_0p05dB'])); print(json.dumps(out['OF-3']['hits_within_0p5pct']))
for r in out['OF-1']['per_track']: print(r)
for r in out['OF-3']['per_track']: print(r)
print(out['OF-4'])
