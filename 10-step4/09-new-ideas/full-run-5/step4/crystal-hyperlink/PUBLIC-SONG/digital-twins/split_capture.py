#!/usr/bin/env python3
"""SPLIT-CAPTURE twin (), part of WGM-INTERFERE: event-triggered capture of the backscattered (reverse) light at each carousel-particle pass, amplified by
(a) heterodyne / self-heterodyne beat against a reference tap, (b) WGM microlaser beat-note detection (He et al., Nat. Nanotechnol. 6, 428 (2011); Shao et al., Adv. Mater. 25, 5616 (2013)).
A prism/grating resolves the light by band but does NOT amplify (passive; it divides the power among bands). Event dataset tagged with song phase, spin, heat, the numbers; per-event comparison to the predicted split with look-elsewhere correction. Twin only."""
import json, math
from pathlib import Path
import numpy as np
from scipy import stats
OUT = Path("twin-results"); rng = np.random.default_rng(4460); h = 6.626e-34; nu = 2.998e8/532e-9
# amplification budget
Ps = 1e-12; NEP = 1e-12; B = 1e3; Pref = 1e-3; eta = 0.8
direct = Ps/(NEP*math.sqrt(B)); het = eta*Ps/(h*nu*B)
amp = dict(P_backscatter_W=Ps, direct_SNR=direct, heterodyne_shot_limited_SNR=het, voltage_gain_equiv=math.sqrt(het/direct) if direct > 0 else None, ref_power_W=Pref,
  microlaser="a lasing WGM pair beats at the split frequency with a ~kHz-class beat linewidth vs ~56 MHz passive linewidth (Q=1e7): resolution gain ~5e4 for the splitting readout (needs an active medium and pump); He 2011 detected single virions/nanoparticles this way",
  prism_note="a prism or grating does not amplify: it spreads the light by wavelength, so each band gets ~1/N_bands of the power (SNR per band falls ~ sqrt(N_bands) at fixed integration); use it for per-band attribution (color-specific split) only AFTER the heterodyne/microlaser stage")
# event rates
lap = 2.0; persist_min = 30; events_hour = 3600/lap*0.5*(persist_min/60)/(persist_min/60)       # ~900 passes/h with 50% duty (one particle in orbit half the time)
dsets = {}
cells = [(p, s, hh, hn) for p in range(8) for s in (0, 1) for hh in (0, 1) for hn in range(5)]; nc = len(cells); zg = float(stats.norm.isf(0.01/(2*nc)))
def trial(N, eps, salted_cell, sig_rel=0.02, rs=None):
    idx = rs.integers(0, nc, N); ph = np.array([cells[i][0] for i in idx])*2*np.pi/8; s0 = 1.0
    pred = s0*(1 + 0.03*np.cos(ph))                                   # known: streaming modulates f^2 at the song phase
    y = pred*(1 + sig_rel*rs.standard_normal(N)); y = y + eps*(idx == salted_cell)*s0
    res = y - pred; zc = []
    for c in range(nc):
        m = idx == c
        if m.sum > 2: zc.append(res[m].mean/(sig_rel*s0/math.sqrt(m.sum)))
        else: zc.append(0.0)
    zc = np.array(zc); return zc, idx
det = {}
for N in (1000, 10000, 100000):
    row = {}
    for eps in (0.0, 0.005, 0.01, 0.02, 0.04):
        hit = 0; fp = 0; trials = 100
        for t_ in range(trials):
            rs = np.random.default_rng(1000*N + t_); sc = int(rs.integers(0, nc)); zc, idx = trial(N, eps, sc, rs=rs)
            top = int(np.argmax(np.abs(zc))); flagged = np.abs(zc[top]) > zg
            if eps > 0: hit += bool(flagged and top == sc)
            else: fp += bool(flagged)
        row[str(eps)] = (hit/trials if eps > 0 else fp/trials)
    det[str(N)] = row
mde = {str(N): zg*0.02/math.sqrt(N/nc) for N in (1000, 10000, 100000)}
mde_global = {str(N): 5*0.02/math.sqrt(N) for N in (1000, 10000, 100000)}
R = dict(label="Twin only (classical optics).", amplification=amp, event_rate=dict(lap_s=lap, duty=0.5, passes_per_hour=events_hour, per_8h=8*events_hour, note="one tracked particle at ~0.5 lap/s with 50% duty; losing the particle resets the clock; more particles multiply events"),
  tags=dict(song_phase_bins=8, spin=2, heat=2, HIS_numbers_tag=5, n_cells=nc), look_elsewhere=dict(cells=nc, global_alpha=0.01, per_cell_z_threshold=zg, note="Sidak/Bonferroni over 160 cells; a global (untagged) shift needs only z=5/sqrt(N) precision"),
  per_cell_MDE_relative_to_split_5sigma_equivalent_at_global_alpha=mde, global_mean_MDE_5sigma=mde_global, sig_rel_per_event=0.02,
  injection_recovery_single_cell=det, reading="With heterodyne readout the twin resolves a 2 percent per-event split error; ~900 passes/h gives ~7000 events in 8 h, i.e. ~45 per cell; a single-cell effect needs z = 4.0 (the 160-cell look-elsewhere threshold at global alpha 0.01) times 2 percent over sqrt(45), about 1.2 percent of the split, to be found; pooled tests (for example all heat-on events) pay far less. False-alarm rate at eps = 0 is in the table (should be <= 0.01).")
(OUT/"split_capture.json").write_text(json.dumps(R, indent=1, default=float)); print(het, direct, zg, mde, det)
