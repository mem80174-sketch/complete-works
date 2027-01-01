#!/usr/bin/env python3
"""PRISM-GRID twin (): prism materials x lights; predicted outcome per cell; anomaly = one cell breaking prediction while its row/column neighbours hold. Blind-salted.
Known terms: Sellmeier dispersion, birefringence (calcite o/e), optical rotation (L/R crystalline quartz, mirror test), gold reflectance, UV fluorescence (calcite), Fresnel loss, internal absorption (ASSUMED typical values). Eye-safe lasers only (class 2/3R with eyewear), UV-A black light at hobby power."""
import json, math, os, hashlib
from pathlib import Path
import numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
OUT = Path("twin-results"); rng = np.random.default_rng(4460)
lights = {"white LED (560)": 560, "halogen (650 eff.)": 650, "UV 365 black light": 365, "red laser 650": 650, "green laser 532": 532, "violet laser 405": 405}
def sell(l, B, C): l2 = (l*1e-3)**2; return math.sqrt(1 + sum(b*l2/(l2 - c) for b, c in zip(B, C)))
def n_bk7(l): return sell(l, (1.03961212, 0.231792344, 1.01046945), (6.00069867e-3, 2.00179144e-2, 103.560653))
def n_fs(l): return sell(l, (0.6961663, 0.4079426, 0.8974794), (0.0684043**2, 0.1162414**2, 9.896161**2))
def n_pmma(l): return 1.4764 + 0.0048/(l*1e-3)**2
def n_calc(l):
    x = (l*1e-3)**2; no = math.sqrt(2.69705 + 0.0192064/(x - 0.01820) - 0.0151624*x); ne = math.sqrt(2.18438 + 0.0087309/(x - 0.01018) - 0.0024411*x); return no, ne
def n_qz(l): x = (l*1e-3)**2; return 1.5443 + 0.0049/(x) *0.1 + 0.0  # ordinary index approx (Cauchy-like, ASSUMED)
def rot_qz(l): x = (l*1e-3)**2; return 7.13/(x - 0.0181)   # deg per mm: fits 21.7 (589) and 48.9 (405)
gold_R = {365: 0.37, 405: 0.38, 532: 0.78, 560: 0.90, 650: 0.95}
Ti = {"BK7": {365: 0.88, 405: 0.97, 532: 0.99, 560: 0.99, 650: 0.99}, "acrylic": {365: 0.55, 405: 0.90, 532: 0.95, 560: 0.95, 650: 0.95}, "fused quartz": {365: 0.99, 405: 0.99, 532: 0.99, 560: 0.99, 650: 0.99},
      "quartz L": {365: 0.92, 405: 0.97, 532: 0.99, 560: 0.99, 650: 0.99}, "quartz R": {365: 0.92, 405: 0.97, 532: 0.99, 560: 0.99, 650: 0.99}, "calcite": {365: 0.80, 405: 0.90, 532: 0.95, 560: 0.95, 650: 0.95}, "gold-coated": {}}
mats = list(Ti)
def predict(m, l):
    A = math.radians(60.0); fl = 0.0
    if m == "gold-coated": return dict(T=gold_R[l], dev=0.0, rot=0.0, fluor=0.0)
    if m == "calcite":
        no, ne = n_calc(l); n = no; dev = math.degrees(2*math.asin(n*math.sin(A/2)) - A); dev2 = math.degrees(2*math.asin(ne*math.sin(A/2)) - A); fl = 0.02 if l == 365 else 0.0
        return dict(T=Ti[m][l]*((1 - ((n - 1)/(n + 1))**2)**2), dev=dev - dev2, rot=0.0, fluor=fl)           # dev = o-e splitting angle (deg)
    n = {"BK7": n_bk7, "acrylic": n_pmma, "fused quartz": n_fs, "quartz L": n_qz, "quartz R": n_qz}[m](l)
    dev = math.degrees(2*math.asin(n*math.sin(A/2)) - A); rot = {"quartz L": -1, "quartz R": +1}.get(m, 0)*rot_qz(l)*1.0
    return dict(T=Ti[m][l]*((1 - ((n - 1)/(n + 1))**2)**2)*math.cos(math.radians(rot)*0)**2, dev=dev, rot=rot, fluor=0.0)
noise = dict(T=0.02, dev=0.005, rot=0.3, fluor=0.005)
cells = [(m, ln) for m in mats for ln in lights]; keys = [f"{m}|{ln}" for m, ln in cells]; r2 = np.random.default_rng(9)
nsalt = int(r2.integers(1, 3)); salted = {keys[i]: dict(ch=str(r2.choice(["T", "rot", "dev"])), sig=float(r2.choice([4.0, 6.0]))) for i in r2.choice(len(cells), nsalt, replace=False)}
kf = Path(__file__).resolve().parents[2]/"PRIVATE-LAYER"/"twin-salt-keys"/"prism_grid_salt.key"; kf.write_text(json.dumps(salted)); os.chmod(kf, 0o600); kh = hashlib.sha256(kf.read_bytes()).hexdigest()
pred = {}; meas = {}
for (m, ln), k in zip(cells, keys):
    l = lights[ln]; p = predict(m, 560 if l == 560 else l); pred[k] = p; q = {}
    for ch, v in p.items(): q[ch] = v + noise[ch]*rng.standard_normal()
    if k in salted: q[salted[k]["ch"]] += salted[k]["sig"]*noise[salted[k]["ch"]]
    meas[k] = q
Z = np.zeros((len(mats), len(lights))); Zc = {}
for i, m in enumerate(mats):
    for j, ln in enumerate(lights):
        k = f"{m}|{ln}"; z = {ch: (meas[k][ch] - pred[k][ch])/noise[ch] for ch in noise}; Zc[k] = z; Z[i, j] = math.sqrt(sum(v*v for v in z.values()))
from scipy import stats
n_ch = 4; thr_cell = math.sqrt(stats.chi2.isf(0.01/len(cells), n_ch)); thr_nb = math.sqrt(stats.chi2.isf(0.05, n_ch))
flag = []
for i in range(len(mats)):
    for j in range(len(lights)):
        nb = [Z[i, jj] for jj in range(len(lights)) if jj != j] + [Z[ii, j] for ii in range(len(mats)) if ii != i]
        if Z[i, j] > thr_cell and np.median(nb) < thr_nb: flag.append(f"{mats[i]}|{list(lights)[j]}")
det = {str(sg): float(stats.ncx2.sf(thr_cell**2, n_ch, sg**2)) for sg in (3.0, 4.0, 5.0, 6.0, 8.0)}
R = dict(label="Twin only. Cell chi (4 channels: transmission, deviation/splitting, rotation, fluorescence) vs prediction.", n_cells=len(cells), cell_threshold_sigma=thr_cell, neighbour_threshold=thr_nb, detection_prob_vs_salt_sigma=det, rule="anomaly = one cell above the global threshold (alpha 0.01 over all cells) while the median of its row and column neighbours stays below the 5% level",
  blind_salt=dict(key_sha256_committed=kh, key_file_mode="600", n_salted=len(salted), flagged_blind=flag, recovered=sorted(set(flag) & set(salted)), missed=sorted(set(salted) - set(flag)), false_positives=sorted(set(flag) - set(salted))),
  predictions={k: v for k, v in list(pred.items())}, noise=noise, mirror_test="quartz L vs R: rotation equal and opposite; transmissions equal; the L+R sum of rotation should be 0 within the rotation noise (0.3 deg); a nonzero sum or a transmission difference beyond 2% is the chirality candidate (cites the chiral-pair idea; real quartz L/R are exact enantiomorphs up to impurity/strain).",
  notes="Rotation per mm at 589 nm is 21.7 deg (quartz); calcite o-e splitting angle at 589 nm in a 60 deg prism is ~11 deg; gold reflectance falls below ~550 nm; calcite fluoresces weakly under UV (ASSUMED 2% of the beam). Acrylic is UV-opaque in part: UV transmission depends on grade. Eye safety: lasers class 2/3R with eyewear, UV-A at hobby power in an enclosure.",
  bom=dict(prisms="BK7 25 mm ($20-40), acrylic ($10), fused quartz ($60-120), crystalline quartz L and R (~$80-200 each, sourced as matched left/right), calcite (~$30-100, brittle), gold-coated mirror ($30-80)", lights="white LED, halogen bulb, 365 nm black-light LED, red/green/violet laser pointers (<5 mW, class 2/3R) (~$40 total)", detector="DIY grating spectrometer or C12880MA ($60-350), Si photodiode, polarizer pair ($20)", total="~$400-900 for the full grid; ~$150 for the BK7/acrylic/gold/white-LED/laser subset"))
(OUT/"prism_grid.json").write_text(json.dumps(R, indent=1, default=float))
fig, ax = plt.subplots(1, 2, figsize=(13, 4.5)); P = np.array([[pred[f"{m}|{ln}"]["T"] for ln in lights] for m in mats])
im = ax[0].imshow(P, aspect="auto", cmap="viridis"); ax[0].set_xticks(range(len(lights))); ax[0].set_xticklabels(list(lights), rotation=30, ha="right", fontsize=7); ax[0].set_yticks(range(len(mats))); ax[0].set_yticklabels(mats, fontsize=8); ax[0].set_title("predicted transmitted fraction", fontsize=9); plt.colorbar(im, ax=ax[0])
im = ax[1].imshow(Z, aspect="auto", cmap="magma", vmin=0, vmax=8); ax[1].set_xticks(range(len(lights))); ax[1].set_xticklabels(list(lights), rotation=30, ha="right", fontsize=7); ax[1].set_yticks(range(len(mats))); ax[1].set_yticklabels(mats, fontsize=8); ax[1].set_title(f"cell chi vs prediction (blind-salted twin; threshold {thr_cell:.1f})", fontsize=9); plt.colorbar(im, ax=ax[1])
fig.savefig(OUT/"prism_grid_heatmap.png", dpi=110, bbox_inches="tight"); print(R["blind_salt"], thr_cell, [(k, round(Z[mats.index(k.split('|')[0]), list(lights).index(k.split('|')[1])], 1)) for k in salted])
