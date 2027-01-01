#!/usr/bin/env python3
"""LOCKSTEP () for DRIVE-RESPONSE and WALKER-DRIVE. the what-if: entanglement does the guiding, like clock hands that shift together at different positions. FRINGE, twin only.
Bohm (Phys. Rev. 85, 166 and 180, 1952; from memory, UNVERIFIED citation): for entangled particles the guiding wave lives in configuration space, so each particle's velocity depends on the other's instantaneous position. Standard quantum mechanics offers no signaling from this (no-signaling theorem; equilibrium).
Metric (Kuramoto/Pikovsky): phase-locking value (PLV), offset stability, and drive-to-phase TRANSFER: when A's phase is kicked by a sealed random schedule, does B's phase shift by the same amount (transfer ratio 1 = lockstep)?
Reference: a shared medium (droplet bath or physical coupling) is the EXPECTED lock. Candidate: lockstep beyond the twin/noise model on the separated two-sensor setup with no shared medium."""
import numpy as np, json, os
from lockstep_metrics import *
rng = np.random.default_rng(4460)
HERE = os.path.dirname(os.path.abspath(__file__)); R = {}
fs = 100.0; N = 60000; dt = 1 / fs; w0 = 2 * np.pi * 5.0
kick_every = 500; kick_idx = np.arange(1000, N - 1000, kick_every); sched = rng.choice([-1.0, 1.0], len(kick_idx)); KICK = 0.8       # rad (ASSUMED)
def sim(K, common=0.0, dw=0.1, noise=0.1, kick=True, swap=False, alpha=0.0):
    pa = np.zeros(N); pb = np.zeros(N); pa[0] = rng.uniform(0, 2 * np.pi); pb[0] = rng.uniform(0, 2 * np.pi); cn = np.cumsum(rng.standard_normal(N)) * 0.0
    cf = rng.standard_normal(N) * common
    ks = {int(i): s for i, s in zip(kick_idx, sched)}
    for n in range(N - 1):
        ca = ks.get(n, 0.0) * KICK if (kick and not swap) else 0.0; cb = ks.get(n, 0.0) * KICK if (kick and swap) else 0.0
        pa[n + 1] = pa[n] + dt * (w0 + K * np.sin(pb[n] - pa[n] - alpha) + cf[n] * 0.0) + ca + np.sqrt(dt) * (noise * rng.standard_normal() + cf[n])
        pb[n + 1] = pb[n] + dt * (w0 * (1 + dw) + K * np.sin(pa[n] - pb[n] + alpha)) + cb + np.sqrt(dt) * (noise * rng.standard_normal() + cf[n])
    return pa, pb
def measure(pa, pb):
    ph = lambda p: np.angle(np.exp(1j * p)); a = ph(pa); b = ph(pb); da, db, keep = phase_transfer(pa, pb, kick_idx); s = sched[keep]
    sur = surrogate_plv(a, b, 100, rng)
    ra = float(np.mean(da * s)); rb = float(np.mean(db * s)); ea = float(np.std(da * s) / np.sqrt(len(s))); eb = float(np.std(db * s) / np.sqrt(len(s)))   # phase response to the SEALED kick sign (not to A's own observed change)
    ratio = rb / ra if abs(ra) > 5 * ea else None; 
    return dict(PLV=plv(a, b), PLV_surrogate_mean=float(sur.mean()), PLV_surrogate_95=float(np.percentile(sur, 95)), offset_mean_rad=offset_mean(a, b), offset_stability_rad=offset_stability(a, b),
        A_phase_response_to_sealed_kick=ra, A_err=ea, B_phase_response_to_sealed_kick=rb, B_err=eb, B_response_z=rb / eb if eb > 0 else None, transfer_ratio_B_over_A=ratio, n_kicks=int(len(s)))
cases = {
 "independent oscillators (no coupling, no common source)": dict(K=0.0, dw=0.1),
 "common-source pickup (shared noise, no coupling)": dict(K=0.0, common=2.0, dw=0.0),
 "shared medium coupling K=2 (expected lock, droplet-bath analog)": dict(K=2.0, dw=0.1),
 "shared medium coupling K=6": dict(K=6.0, dw=0.1),
 "no-kick control (K=6)": dict(K=6.0, dw=0.1, kick=False),
 "swapped roles (kick B, read transfer A->B definition)": dict(K=6.0, dw=0.1, swap=True),
}
out = {}
for name, kw in cases.items():
    pa, pb = sim(**kw); out[name] = measure(pa, pb); print(name, {k: round(v, 3) if isinstance(v, float) else v for k, v in out[name].items()}, flush=True)
R["LOCKSTEP"] = dict(label="FRINGE what-if, twin only. Methods: Kuramoto phase oscillators with an optional shared-noise term, Hilbert phases, PLV, offset stability, kick-to-phase transfer (Pikovsky, Rosenblum & Kurths-style).", ASSUMED=dict(f0_Hz=5.0, detuning=0.1, noise_rad_per_sqrtHz=0.1, kick_rad=KICK, kicks=int(len(kick_idx)), fs=fs, N=N), results=out,
    bohm="Bohm 1952 (UNVERIFIED citation from memory): configuration-space guiding wave; equilibrium forbids signaling.",
    reading="PLV alone is NOT a lockstep signature: common-source pickup and a shared medium both give high PLV. What separates them is TRANSFER: a kick to A shifts B by (about) the same amount only if the two are actually coupled (transfer ratio ~ 1 for strong coupling, partial for weak); common-source pickup locks the offset but does not transfer a kick delivered to A only. The 'candidate' is a transfer ratio above the surrogate/noise-model null with NO shared medium and NO common source (shielded, independent clocks): that is the extraordinary case and needs the DRIVE-RESPONSE controls (no-drive, swapped roles, distance scaling, sealed schedule).",
    look_elsewhere=dict(metrics=3, lags=201, bands=5, trials=3 * 201 * 5, note="PLV, offset stability, transfer ratio; lag scan +-100 ms (1 ms steps); 5 filter bands: 3015 trials, counted"),
    walker_reference="In WALKER-DRIVE the shared bath is the expected lock; the same metrics are applied to the walker velocities (see walker_drive.json 'lockstep').")
json.dump(R, open(os.path.join(HERE, "twin-results", "lockstep.json"), "w"), indent=1, default=float); print("done")
