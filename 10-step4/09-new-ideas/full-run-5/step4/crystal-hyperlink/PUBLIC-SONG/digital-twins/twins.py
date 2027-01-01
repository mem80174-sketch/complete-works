#!/usr/bin/env python3
"""DIGITAL TWINS of the  home rig (open code).

A twin validates SENSITIVITY and the ANALYSIS PIPELINE. It cannot prove new physics.
Every hypothetical term is labeled HYPOTHETICAL and has a coupling dial eps (0 = standard physics only).

Usage:  python twins.py --twin all            (or one of: oil_lever smoke_piv dark_port orientation_flip thermal_floor echo_box node_trap holo_hitmap)
        python twins.py --twin dark_port --eps 0.01 --seed 7
Outputs go to ./twin-results/: <twin>.json and <twin>.png (null example, injected example, power curve, MDE).
Credit: the project, with the AI assistant review (Project-tooling Bot).
"""
import argparse, json, math, os
from pathlib import Path
import numpy as np
from scipy import signal, stats
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt

KB, T0, G = 1.380649e-23, 293.15, 9.81
ALPHA = 0.0125          # per-twin two-sided alpha (0.05 over 4 senses, Bonferroni)
ZA = stats.norm.isf(ALPHA/2)
OUT = Path("twin-results")

# ----------------------------------------------------------------------------- shared pipeline
def contrast_test(song, ctrl):
    """Same statistic the real bench uses: difference of run means, Welch t, two-sided p."""
    song, ctrl = np.asarray(song, float), np.asarray(ctrl, float)
    d = song.mean - ctrl.mean; se = math.sqrt(song.var(ddof=1)/len(song) + ctrl.var(ddof=1)/len(ctrl))
    t = d/se if se > 0 else 0.0; p = 2*stats.t.sf(abs(t), df=len(song)+len(ctrl)-2)
    return dict(diff=float(d), se=float(se), t=float(t), p=float(p), detected=bool(p < ALPHA))
def lockin(x, fs, f):
    tt = np.arange(len(x))/fs; return float(2*abs(np.mean(x*np.exp(-2j*np.pi*f*tt))))
def power_curve(twin, eps_grid, n_runs, n_mc, seed):
    rng = np.random.default_rng(seed); pw = []
    for e in eps_grid:
        hits = 0
        for _ in range(n_mc):
            s = int(rng.integers(1 << 30)); hits += twin.experiment(e, s, n_runs)["test"]["detected"]
        pw.append(hits/n_mc)
    return pw
def mde_from_curve(grid, pw, target=0.8):
    for e, p in zip(grid, pw):
        if p >= target: return float(e)
    return None

# ----------------------------------------------------------------------------- TIER-1 twins
class OilLever:
    """Laser pointer reflected off a vibrated 20 cSt oil surface onto a screen 2 m away; phone camera 240 fps tracks the spot.
    Known physics: sub-threshold surface wave slope s0 at the 40 Hz Faraday response; spot = 2 L slope.
    Noise: 0.1 px centroid (2.1e-5 m), floor vibration (low-pass random, 5e-6 rad rms), air-draft ripple (0.3-3 Hz, 3e-6 rad), run-to-run drive drift 1%.
    HYPOTHETICAL term T3: extra damping at the still point -> amplitude x 1/(1+eps) in still-point runs only."""
    name = "oil_lever"; fs = 240.0; dur = 10.0; L = 2.0; s0 = 1e-3; fF = 40.0
    limits = "No published limit on a still-point-only damping term (unknown). Standard viscometry of PDMS agrees with tables to ~1%, which bounds only a location-independent change."
    def run(self, eps, rng, still):
        n = int(self.fs*self.dur); t = np.arange(n)/self.fs; A = self.s0*(1+0.01*rng.standard_normal)
        if still: A = A/(1+eps)
        slope = A*np.sin(2*np.pi*self.fF*t + rng.uniform(0, 2*np.pi))
        b, a = signal.butter(2, 5/(self.fs/2)); vib = signal.lfilter(b, a, rng.standard_normal(n)); vib *= 5e-6/(vib.std+1e-30)
        b2, a2 = signal.butter(2, [0.3/(self.fs/2), 3/(self.fs/2)], "band"); dr = signal.lfilter(b2, a2, rng.standard_normal(n)); dr *= 3e-6/(dr.std+1e-30)
        spot = 2*self.L*(slope + vib + dr) + 2.1e-5*rng.standard_normal(n)
        return lockin(spot, self.fs, self.fF)/(2*self.L)
    def experiment(self, eps, seed, n_runs=10):
        rng = np.random.default_rng(seed)
        s = [self.run(eps, rng, True) for _ in range(n_runs)]; c = [self.run(eps, rng, False) for _ in range(n_runs)]
        return dict(still=s, control=c, test=contrast_test(c, s))   # positive diff = amplitude loss at the still point

class SmokePIV:
    """Incense smoke over the tray, phone video -> PIV (OpenPIV/PIVlab). Known physics: steady streaming cells, amplitude u0 = 5 mm/s near the rim.
    Noise: 1.25 mm/s per PIV pair, 600 pairs per run, plume drift (random uniform flow 0.5 mm/s rms per run), 3% run-to-run streaming drift.
    HYPOTHETICAL term T6: extra streaming locked to the song's timing, u = u0 (1+eps) for the song, u0 for the timing-scrambled control."""
    name = "smoke_piv"; u0 = 5e-3; npairs = 600; ng = 16
    limits = "No published limit (unknown). Standard streaming theory (Rayleigh/Eckart) predicts dependence on time-averaged intensity only, so song vs scrambled (same spectrum) should match."
    def template(self):
        x = np.linspace(-1, 1, self.ng); X, Y = np.meshgrid(x, x)
        return np.sin(np.pi*X)*np.cos(np.pi*Y/2), -np.cos(np.pi*X)*np.sin(np.pi*Y/2)
    def run(self, eps, rng, song):
        tu, tv = self.template; amp = self.u0*(1+0.03*rng.standard_normal)*((1+eps) if song else 1.0)
        drift = 5e-4*rng.standard_normal(2); se = 1.25e-3/math.sqrt(self.npairs)
        U = amp*tu + drift[0] + se*rng.standard_normal(tu.shape); V = amp*tv + drift[1] + se*rng.standard_normal(tv.shape)
        tu0, tv0 = tu - tu.mean, tv - tv.mean                     # template projection with the mean (drift) removed
        return float(((U*tu0).sum + (V*tv0).sum)/((tu0**2).sum + (tv0**2).sum))/self.u0
    def experiment(self, eps, seed, n_runs=10):
        rng = np.random.default_rng(seed)
        s = [self.run(eps, rng, True) for _ in range(n_runs)]; c = [self.run(eps, rng, False) for _ in range(n_runs)]
        return dict(song=s, control=c, test=contrast_test(s, c))

def one_sample(x):
    x = np.asarray(x, float); m = x.mean; se = x.std(ddof=1)/math.sqrt(len(x)); t = m/se if se > 0 else 0.0
    p = 2*stats.t.sf(abs(t), df=len(x)-1); return dict(mean=float(m), se=float(se), t=float(t), p=float(p), detected=bool(p < ALPHA))
def song_carrier(fs, n, rng):
    t = np.arange(n)/fs; x = np.zeros(n)
    for f, a in ((41, .5), (72, 1), (144, .7), (233, .5), (377, .4), (610, .3)):
        x += a*np.sin(2*np.pi*f*t + rng.uniform(0, 6.3))*(0.6+0.4*np.sin(2*np.pi*1.58208*t + rng.uniform(0, 6.3))**2)
    return x/x.std

class DarkPort:
    """Mic at the still-point null of an antiphase speaker pair (72 Hz room budget, null -29.6 dB).
    Known physics: residual = leak(f) x carrier + speaker distortion difference + room noise + mic noise.
    Noise/leaks: leak known to 3e-3 of itself, absolute drift 1e-3 (temperature, reflections), room noise -59 dB re carrier, mic self-noise -69 dB, distortion unknowns.
    Each run carries the KNOWN-FAINT calibration pattern (sign(carrier)) at a fixed level; the run is valid only if it is recovered.
    HYPOTHETICAL term: a drive-locked residual eps x carrier_rms x sign(carrier delayed 5 ms) that the antiphase pair does not cancel.
    bright=True gives the same twin at the bright (non-cancelled) port for comparison."""
    name = "dark_port"; fs = 8000.0; dur = 10.0; cal_level = 2e-3
    limits = "Generic term; no specific published limit (unknown). The point of this twin is the dark-vs-bright sensitivity gain and the per-run calibration check."
    def __init__(self, bright=False): self.bright = bright
    def run(self, eps, rng):
        n = int(self.fs*self.dur); x = song_carrier(self.fs, n, rng); X = np.fft.rfft(x); nf = len(X)
        def smooth(sd): k = rng.normal(0, sd, (2, 32)); g = np.linspace(0, 31, nf); return np.interp(g, np.arange(32), k[0]) + 1j*np.interp(g, np.arange(32), k[1])
        if self.bright: E_ = smooth(3e-3) + rng.normal(0, 3e-4); h3 = rng.normal(0, 3e-4); adc = 10**(-83/20)
        else: E_ = 10**(-29.6/20)*smooth(3e-3) + rng.normal(0, 3e-4) + smooth(1e-3); h3 = 0.2*rng.normal(0, 3e-4); adc = 10**(-69/20)
        lin = np.fft.irfft(X*E_, n); room = 10**(-59/20)*rng.standard_normal(n); mic = adc*rng.standard_normal(n)
        p_cal = np.sign(x); d = int(0.005*self.fs); p_hyp = np.sign(np.roll(x, d))
        r = lin + h3*x**3 + room + mic + self.cal_level*p_cal + eps*p_hyp
        seg = int(self.fs); num = np.zeros(2); den = np.zeros((2, 2))
        for s in range(n//seg):
            sl = slice(s*seg, (s+1)*seg); Q, _ = np.linalg.qr(np.stack([x[sl], x[sl]**3], 1))
            P = np.stack([p_cal[sl], p_hyp[sl]], 1); P = P - Q@(Q.T@P); rr = r[sl] - Q@(Q.T@r[sl])
            num += P.T@rr; den += P.T@P
        a_cal, a_hyp = np.linalg.solve(den, num)
        return a_cal, a_hyp
    def experiment(self, eps, seed, n_runs=10):
        rng = np.random.default_rng(seed); cal, hyp = zip(*[self.run(eps, rng) for _ in range(n_runs)])
        ok = bool(abs(np.mean(cal)/self.cal_level - 1) < 0.3)
        return dict(calibration_recovered_fraction=float(np.mean(cal)/self.cal_level), calibration_ok=ok, eps_hat=list(map(float, hyp)), test=one_sample(hyp))

class OrientationFlip:
    """1 mm oil droplet in the 40 kHz node, measured upright (0 deg) and inverted (180 deg). Known physics: sag z = m g cos(phi)/K.
    K is calibrated independently each run from the trap resonance (1% per run); camera centroid 3 um averaged over 60 s; air jitter 2 um;
    tilt-coupled leak: the node itself moves 0.5 um rms per orientation change; convection offset 0.3 um.
    HYPOTHETICAL term: an extra force eps m g along gravity (flips with orientation). An acoustic-frame term would not flip."""
    name = "orientation_flip"; m = 950*math.pi/6*1e-9; K = 0.01545
    limits = "A composition-independent extra force along g is just a change of the droplet's effective weight; Eot-Wash torsion balances bound composition-DEPENDENT accelerations to ~1e-13 (Schlamminger et al., PRL 100, 041101 (2008)); free-fall and pendulum tests of g itself are far tighter than this rig. Expect: excluded."
    def run(self, eps, rng):
        Kc = self.K*(1+0.01*rng.standard_normal); sag = self.m*G*(1+eps)/self.K
        meas = lambda sgn: sgn*sag + 0.5e-6*rng.standard_normal + 0.3e-6 + math.sqrt((3e-6)**2/(60*240) + (2e-6)**2/(60*240/40))*rng.standard_normal
        dz = meas(+1) - meas(-1)
        return Kc*dz/(2*self.m*G) - 1.0
    def experiment(self, eps, seed, n_runs=10):
        rng = np.random.default_rng(seed); e = [self.run(eps, rng) for _ in range(n_runs)]
        return dict(eps_hat=list(map(float, e)), test=one_sample(e))

class ThermalFloor:
    """6 um oil droplet just above the levitation minimum (K = 1e-9 N/m), USB microscope 60 fps, 0.3 um centroid noise.
    Known physics: fluctuation-dissipation, T_eff/T = K var / kT = 1. Calibrated kicks from a charged droplet (q E known to 2%).
    HYPOTHETICAL term: non-equilibrium energy input in song runs, T_eff = T (1 + eps)."""
    name = "thermal_floor"; d = 6e-6; K = 1e-9; fs = 60.0; dur = 300.0; sig = 0.3e-6
    limits = "FDT holds to high precision in passive equilibrium systems (optical-tweezer calibrations use it routinely; Berg-Sorensen & Flyvbjerg, Rev. Sci. Instrum. 75, 594 (2004)). No specific limit for a song-driven excess (unknown)."
    def run(self, eps, rng, song):
        gam = 6*math.pi*1.81e-5*self.d/2; tau = gam/self.K; dt = 1/self.fs; a = math.exp(-dt/tau); n = int(self.fs*self.dur)
        Teff = T0*(1+eps) if song else T0; s = math.sqrt(KB*Teff/self.K*(1-a**2))
        F = np.zeros(n); per = int(10*self.fs); on = int(3*self.fs); q, Ek = 20*1.602e-19, 1e4
        for s0 in range(0, n-per, per): F[s0:s0+on] = q*Ek
        x = signal.lfilter([1.0], [1.0, -a], s*rng.standard_normal(n) + (1-a)*np.roll(F, 1)/self.K) + self.sig*rng.standard_normal(n)
        seg = x[:(n//per)*per].reshape(-1, per); resp = seg.mean(0); A = resp[on-1] - resp[int(9.5*self.fs)]
        Kr = q*Ek*(1+0.02*rng.standard_normal)/(A/(1-math.exp(-3/tau)))
        quiet = seg[:, int(6*self.fs):] - resp[int(6*self.fs):][None]; var = quiet.var - self.sig**2
        return Kr*var/(KB*T0)
    def experiment(self, eps, seed, n_runs=10):
        rng = np.random.default_rng(seed); s = [self.run(eps, rng, True) for _ in range(n_runs)]; c = [self.run(eps, rng, False) for _ in range(n_runs)]
        return dict(song=list(map(float, s)), control=list(map(float, c)), test=contrast_test(s, c))

# ----------------------------------------------------------------------------- TIER-2 twins
class EchoBox:
    """Reverberant box with switchable T60 (0.04, 0.115, 0.23, 0.575 s). Known physics: leaks grow with reverberant amplitude ~ sqrt(T60).
    Noise: 2% measurement noise per level; leak with random sign/size per run scaling as sqrt(T60).
    HYPOTHETICAL term T2 (non-reciprocal): forward-minus-inverse asymmetry eps x (T60/0.575), i.e. it accumulates per pass.
    Analysis: fit asymmetry(T60) = b_leak sqrt(T60) + b_eps T60; test b_eps (the leak scaling is a nuisance regressor)."""
    name = "echo_box"; T60 = np.array([0.04, 0.115, 0.23, 0.575])
    limits = "Linear acoustics is reciprocal; no published limit on this parameterization (unknown)."
    def run(self, eps, rng):
        leak = 0.01*rng.standard_normal*np.sqrt(self.T60/0.575); y = eps*self.T60/0.575 + leak + 0.02*rng.standard_normal(4)
        X = np.stack([np.sqrt(self.T60/0.575), self.T60/0.575], 1); b, *_ = np.linalg.lstsq(X, y, rcond=None); return b[1]
    def experiment(self, eps, seed, n_runs=10):
        rng = np.random.default_rng(seed); e = [self.run(eps, rng) for _ in range(n_runs)]; return dict(eps_hat=list(map(float, e)), test=one_sample(e))

class NodeTrap:
    """1 mm plain silicone-oil droplet in the 40 kHz node under a 5 mT rotating field, spun forward and reverse.
    Known physics: acoustic streaming torque spins drops at ~0.5 rev/s regardless of field sense; plain oil has no ferrofluid torque.
    Noise: 0.02 rev/s spin readout per 60 s run; acoustic spin drifts 10% between runs.
    HYPOTHETICAL term T4: extra torque eps B^2 V/mu0 -> spin eps B^2/(6 mu0 eta_air), sign follows the field rotation sense."""
    name = "node_trap"; B = 5e-3
    limits = "Unknown as a specific term; it acts like an anomalous imaginary magnetic susceptibility of PDMS, and liquid susceptibilities are measured to ~1e-8 SI or better (plausibility, not a published bound on this parameterization)."
    def run(self, eps, rng):
        ac = 0.5*(1+0.1*rng.standard_normal); om = eps*self.B**2/(6*4e-7*math.pi*1.81e-5)/(2*math.pi)
        fwd = ac + om + 0.02*rng.standard_normal; rev = ac*(1+0.1*rng.standard_normal*0.1) - om + 0.02*rng.standard_normal
        return (fwd - rev)/2/(self.B**2/(6*4e-7*math.pi*1.81e-5)/(2*math.pi))
    def experiment(self, eps, seed, n_runs=10):
        rng = np.random.default_rng(seed); e = [self.run(eps, rng) for _ in range(n_runs)]; return dict(eps_hat=list(map(float, e)), test=one_sample(e))

class HoloHitmap:
    """40 kHz 4-focus hologram at the dark port, read back by a MEMS-mic XY scan (41 x 41 points).
    Known physics: designed field; element phase drift gives smooth ~1% field errors per run; mic noise 0.5% per point. Error map = sd over 12 control runs.
    HYPOTHETICAL term: a local fractional field change eps in a 1.5 mm spot (e.g. extra loss or force at the still point).
    Analysis: blind hit map (measured - reference)/error, Sidak-corrected global 5-sigma pixel threshold."""
    name = "holo_hitmap"; ng = 41
    limits = "No published limit (unknown)."
    def __init__(self):
        g = np.linspace(-12, 12, self.ng); self.X, self.Y = np.meshgrid(g, g)
        self.design = sum(np.exp(-((self.X-x0)**2+(self.Y-y0)**2)/(2*2.0**2)) for x0, y0 in ((6, 0), (-6, 0), (0, 6), (0, -6))) + 0.05
        self.spot = np.exp(-((self.X-3)**2+(self.Y+3)**2)/(2*1.5**2))
        self.thr = stats.norm.isf((1-(1-2*stats.norm.sf(5))**(1/self.ng**2))/2)
    def measure(self, rng, eps=0.0):
        k = rng.standard_normal((4, 4)); from scipy.ndimage import zoom
        smooth = zoom(k, self.ng/4, order=3)[:self.ng, :self.ng]; smooth = 0.01*smooth/(smooth.std+1e-12)
        return self.design*(1+smooth)*(1+eps*self.spot)*(1+0.005*rng.standard_normal(self.design.shape))
    def experiment(self, eps, seed, n_runs=1):
        rng = np.random.default_rng(seed); ctrl = np.array([self.measure(rng) for _ in range(12)]); ref, err = ctrl.mean(0), ctrl.std(0, ddof=1)
        hm = (self.measure(rng, eps) - ref)/err; zmax = float(np.abs(hm).max); iy, ix = np.unravel_index(np.argmax(np.abs(hm)), hm.shape)
        loc_ok = bool(self.spot[iy, ix] > 0.3)
        return dict(z_max=zmax, threshold=float(self.thr), at_spot=loc_ok, hitmap=hm, test=dict(detected=bool(zmax > self.thr and loc_ok), p=float(2*stats.norm.sf(zmax))))

# ----------------------------------------------------------------------------- runner
TWINS = {"oil_lever": (OilLever, np.geomspace(1e-3, 0.3, 9)), "smoke_piv": (SmokePIV, np.geomspace(3e-3, 0.3, 9)),
         "dark_port": (DarkPort, np.geomspace(1e-5, 3e-3, 9)), "orientation_flip": (OrientationFlip, np.geomspace(1e-3, 0.3, 9)),
         "thermal_floor": (ThermalFloor, np.geomspace(0.01, 0.5, 8)), "echo_box": (EchoBox, np.geomspace(1e-3, 0.1, 9)),
         "node_trap": (NodeTrap, np.geomspace(1e-8, 1e-5, 9)), "holo_hitmap": (HoloHitmap, np.geomspace(0.005, 0.2, 9))}
TIER = {"oil_lever": 1, "smoke_piv": 1, "dark_port": 1, "orientation_flip": 1, "thermal_floor": 1, "echo_box": 2, "node_trap": 2, "holo_hitmap": 2}
def strip(d): return {k: v for k, v in d.items if k != "hitmap"}
def run_twin(name, seed, n_mc, eps_user=None):
    cls, grid = TWINS[name]; tw = cls; OUT.mkdir(exist_ok=True)
    null = tw.experiment(0.0, seed); fa = float(np.mean([tw.experiment(0.0, seed+1000+i)["test"]["detected"] for i in range(n_mc)]))
    pw = power_curve(tw, grid, 10, n_mc, seed+1); mde = mde_from_curve(grid, pw)
    e_inj = eps_user if eps_user is not None else (2*mde if mde else float(grid[-1])); inj = tw.experiment(e_inj, seed+2)
    res = dict(twin=name, tier=TIER[name], doc=(cls.__doc__ or "").strip, seed=seed, n_mc=n_mc, alpha=ALPHA, runs_per_arm=10,
               null_example=strip(null), false_alarm_rate_at_eps0=fa, injected_example=dict(eps=e_inj, **strip(inj)),
               power_curve=dict(eps=list(map(float, grid)), power=pw), min_detectable_eps_80pct=mde, existing_limits=cls.limits,
               label="A digital twin validates sensitivity and the pipeline. It cannot prove new physics.")
    if name == "dark_port":
        b = DarkPort(bright=True); pwb = power_curve(b, np.geomspace(1e-4, 3e-2, 9), 10, n_mc, seed+3)
        mdeb = mde_from_curve(np.geomspace(1e-4, 3e-2, 9), pwb); res["bright_port_mde"] = mdeb
        res["dark_over_bright_gain_dB"] = 20*math.log10(mdeb/mde) if (mde and mdeb) else None
    fig, axs = plt.subplots(1, 3, figsize=(14, 3.8))
    if name == "holo_hitmap":
        axs[0].imshow(null["hitmap"], cmap="RdBu_r", vmin=-8, vmax=8, origin="lower"); axs[1].imshow(inj["hitmap"], cmap="RdBu_r", vmin=-8, vmax=8, origin="lower")
    else:
        for a, ex, t_ in ((axs[0], null, "null"), (axs[1], inj, "injected")):
            keys = [k for k in ex if isinstance(ex[k], list)]
            for k in keys: a.plot(ex[k], "o", label=k)
            a.legend(fontsize=7)
    axs[0].set_title("%s: null example (eps=0)" % name, fontsize=9); axs[1].set_title("injected example eps=%.3g, p=%.2g" % (e_inj, inj["test"]["p"]), fontsize=9)
    axs[2].semilogx(grid, pw, "o-"); axs[2].axhline(0.8, ls="--", c="k"); axs[2].set_xlabel("eps (HYPOTHETICAL coupling)"); axs[2].set_ylabel("power, 10 runs/arm"); axs[2].set_title("MDE = %s" % (("%.3g" % mde) if mde else "> grid"), fontsize=9)
    fig.suptitle("DIGITAL TWIN %s (tier %d) - validates sensitivity and pipeline; cannot prove new physics" % (name, TIER[name]), fontsize=9)
    fig.savefig(OUT/("%s.png" % name), dpi=110, bbox_inches="tight"); plt.close(fig)
    (OUT/("%s.json" % name)).write_text(json.dumps(res, indent=1, default=float))
    print("%-17s tier %d  MDE=%s  false-alarm=%.2f%s" % (name, TIER[name], mde, fa, ("  dark/bright gain %.1f dB" % res["dark_over_bright_gain_dB"]) if res.get("dark_over_bright_gain_dB") else ""), flush=True)
    return res
if __name__ == "__main__":
    ap = argparse.ArgumentParser; ap.add_argument("--twin", default="all"); ap.add_argument("--seed", type=int, default=4460); ap.add_argument("--mc", type=int, default=20); ap.add_argument("--eps", type=float, default=None)
    a = ap.parse_args; names = list(TWINS) if a.twin == "all" else [a.twin]
    summary = {n: run_twin(n, a.seed, a.mc, a.eps)["min_detectable_eps_80pct"] for n in names}
    (OUT/"SUMMARY.json").write_text(json.dumps(dict(seed=a.seed, mc=a.mc, mde=summary), indent=1))
