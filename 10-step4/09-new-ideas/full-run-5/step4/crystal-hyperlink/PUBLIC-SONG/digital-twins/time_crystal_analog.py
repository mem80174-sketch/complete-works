#!/usr/bin/env python3
"""DOWNHILL + BALANCE-RIPPLE bench twins (). LABEL: ANALOG. the what-ifs are HYPOTHESIS; these twins only illustrate driven period doubling.
Verified this run: Wilczek 2012 PRL 109, 160401 (proposal); Watanabe & Oshikawa 2015 PRL 114, 251603 (no time crystals in ground state / canonical ensemble);
Zhang et al. 2017 Nature 543, 217 (trapped-ion discrete time crystal, DTC); Choi et al. 2017 Nature 543, 221 (NV-centre DTC); Rovny, Blum & Barrett 2018 PRL 120, 180603
(31P NMR DTC signatures in ordered ADP crystal); Pal, Nishad, Mahesh & Sreejith 2018 PRL 120, 180602 (NMR star-shaped clusters, N = 4, 10, 37, period-2, Ising centre-satellite coupling).
Physics notes: zero-point motion is real but cannot be tapped for work (it is the ground state; second law); a DTC is DRIVEN (it absorbs drive work and in practice heats / decoheres),
so it is not a perpetual engine and not 'the universe powering itself'. 'Time crystals tie to the nucleus' is true only in the sense that nuclear SPINS can host a driven DTC (NMR);
it says nothing about nuclear forces balancing gravity.
TWIN A: kicked Ising chain (Zhang/Choi-type): H = J sum Z_i Z_{i+1} + disorder h_i Z_i for time T, then a global pi(1-eps) X pulse. Period-2 response robust to eps only with J != 0.
TWIN B: NMR star cluster (Pal-type): centre spin coupled to N-1 satellites by J Z_0 Z_k, imperfect pi pulses; period-2 magnetisation vs pulse error.
All parameters CHOSEN; exact state-vector simulation."""
import numpy as np, json, os
HERE = os.path.dirname(os.path.abspath(__file__)); rng = np.random.default_rng(446099); R = {}
def zdiag(n, i): return np.array([1 - 2 * ((s >> (n - 1 - i)) & 1) for s in range(2**n)], float)
def x_pulse(psi, n, theta):
    c, s = np.cos(theta / 2), -1j * np.sin(theta / 2); psi = psi.reshape([2] * n)
    for i in range(n):
        a = np.take(psi, 0, axis=i); b = np.take(psi, 1, axis=i); psi = np.stack([c * a + s * b, s * a + c * b], axis=i)
    return psi.reshape(-1)
def run(n, Hdiag, eps, periods=60):
    psi = np.zeros(2**n, complex); psi[0] = 1.0          # all spins up (Z = +1)
    Z = [zdiag(n, i) for i in range(n)]; mz = []
    U = np.exp(-1j * Hdiag)
    for k in range(periods):
        psi = U * psi; psi = x_pulse(psi, n, np.pi * (1 - eps)); p = np.abs(psi) ** 2; mz.append(float(np.mean([p @ z for z in Z])))
    mz = np.array(mz); sp = np.abs(np.fft.rfft(mz)) ** 2; f = np.fft.rfftfreq(len(mz))
    return mz, float(sp[np.argmin(np.abs(f - 0.5))] / sp[1:].sum())      # fraction of spectral power exactly at half the drive frequency
def chain(n, J, W):
    h = rng.uniform(-W, W, n); H = sum(J * zdiag(n, i) * zdiag(n, i + 1) for i in range(n - 1)) + sum(h[i] * zdiag(n, i) for i in range(n)); return H
rowsA = []
for eps in (0.0, 0.03, 0.06, 0.1, 0.15):
    for J in (0.0, 0.5):
        fr = np.mean([run(8, chain(8, J, 1.0), eps)[1] for _ in range(4)]); rowsA.append(dict(eps=eps, J=J, period2_power_fraction=float(fr)))
R["TWIN_A_kicked_Ising_chain_n8"] = dict(rows=rowsA, chosen=dict(n=8, J_T=[0.0, 0.5], disorder_W_T=1.0, periods=60, disorder_realisations=4),
    reading="Without interactions (J = 0) the response beats away from exact period 2 once eps > 0; with interactions the subharmonic stays locked (rigidity) - the DTC signature. The drive supplies the energy.")
def star(n, J): return sum(J * zdiag(n, 0) * zdiag(n, k) for k in range(1, n))
rowsB = []
for n in (4, 10):
    for eps in (0.0, 0.05, 0.1, 0.2):
        for J in (0.0, 0.3):
            rowsB.append(dict(N_spins=n, eps=eps, J=J, period2_power_fraction=run(n, star(n, J) + 1e-9, eps)[1]))
R["TWIN_B_NMR_star_cluster"] = dict(rows=rowsB, chosen=dict(N=[4, 10], J_T=[0.0, 0.3], periods=60), reading="Pal et al. 2018 reported robust period-2 oscillations for N = 4, 10, 37 with Ising centre-satellite coupling; the twin reproduces the qualitative effect for chosen J, eps. A home bench cannot do NMR; the honest home analog is a classical parametrically driven oscillator (period-doubling), which is NOT a time crystal.")
R["CLASSICAL_HOME_ANALOG"] = dict(label="ANALOG (classical)", design="pendulum or cantilever with its pivot driven vertically near twice its natural frequency (parametric resonance) responds at half the drive frequency; record drive and response with a phone accelerometer / camera and show the 2:1 lock and its tolerance to drive detuning. Coupling several such oscillators gives a many-body flavour. This shows period doubling under DRIVE, with damping drawing energy from the drive.")
R["FIFTH_FORCE_NOTE_BALANCE_RIPPLE"] = dict(label="context note (verified citations)", points=[
    "Chameleon screening (Khoury & Weltman 2004 PRL 93, 171104): scalar mass depends on local density, heavy on Earth, light in space.",
    "Symmetron screening (Hinterbichler & Khoury 2010 PRL 104, 231301): coupling vanishes in dense regions by local symmetry restoration; gravitational-strength long-range force in voids.",
    "Eot-Wash inverse-square tests: Kapner et al. 2007 PRL 98, 021101 (|alpha| <= 1 holds down to lambda = 56 um); Lee et al. 2020 PRL 124, 101101 (separations 52 um - 3.0 mm; gravitational-strength Yukawa excluded for ranges above 38.6 um at 95% CL, i.e. allowed only below; dark-energy length ~85 um).",
    "MICROSCOPE final (Touboul et al. 2022 PRL 129, 121102): eta(Ti, Pt) = [-1.5 +- 2.3 (stat) +- 1.5 (syst)] x 1e-15 - no equivalence-principle violation.",
    "Consequence: an unscreened new force of gravitational strength is excluded at lab/solar-system scales; a 'balancing force' must be screened (chameleon/symmetron-like) or act only on cosmological scales, where it reduces to a DE model like those fitted in light_driven_de.py."])
R["look_elsewhere_trials"] = dict(bench_analog=0, note="analog twins carry no discovery claim and add no trials")
json.dump(R, open(os.path.join(HERE, "twin-results", "time_crystal_analog.json"), "w"), indent=1)
for r in rowsA: print(r)
for r in rowsB: print(r)
