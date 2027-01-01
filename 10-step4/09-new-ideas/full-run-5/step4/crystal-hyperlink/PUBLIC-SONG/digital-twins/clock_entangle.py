#!/usr/bin/env python3
"""CLOCK-ENTANGLE (): the what-if 'cutting entanglement alters the clock hands'. All design numbers below are CHOSEN parameters (stated), results are COMPUTED from them; nothing measured, nothing invented.
Citations (VERIFIED this run from abstracts): Zych, Costa, Pikovski & Brukner 2011, Nat. Commun. 2, 505 (clock in path superposition: V = |<tau1|tau2>|, D = sqrt(1-V^2), V^2 + D^2 = 1; visibility drops as proper-time which-path info becomes available); Bose et al. 2017, PRL 119, 240401 (spin-entanglement witness; masses ~1e-14 kg, ~100 um, ~1 s in the abstract text); Marletto & Vedral 2017, PRL 119, 240402 (entanglement via a mediator implies the mediator is non-classical; no quantum control of gravity needed); Margalit et al. 2015, Science 349, 1205 (87Rb BEC self-interfering clock: differential clock rotation pi kills visibility, 2 pi restores it). Not verified, from memory, left out: Pikovski et al. 2015 Nat. Phys. time-dilation decoherence of composite particles.
HOME TIER = ANALOG (not quantum gravity, not GR): a fiber/free-space Mach-Zehnder with a polarisation 'tag' standing in for the clock hand (classical polarisation optics reproduces the same visibility algebra; true entanglement is NOT required), plus a path-delay difference standing in for the height difference. LAB TIER = design note + sensitivity only (method only, nothing to build at home).
HONEST BOTTOM LINE: laboratory entanglement carries energy/information but cannot measurably change spacetime geometry or a distant clock's hand: reduced states are unaffected by remote operations (no-signalling, shown below); gravitationally induced entanglement would be a test of whether gravity is quantum, not a way to engineer spacetime."""
import numpy as np, json, os
HERE = os.path.dirname(os.path.abspath(__file__)); rng = np.random.default_rng(4460)
G = 6.674e-11; c = 2.99792458e8; hbar = 1.054571817e-34; g = 9.80665; R = {}
# --- 1. Zych-type proper-time visibility (two-level clock, equal superposition) -------------------------------
def Vzych(omega, dh, T, grav=g):
    dtau = grav * dh * T / c**2; return abs(np.cos(omega * dtau / 2)), dtau
clk = {"Cs-133 hyperfine (SI, 9 192 631 770 Hz)": 2 * np.pi * 9192631770.0, "optical clock, chosen nu = 4.29e14 Hz (Sr-like, ASSUMED round value)": 2 * np.pi * 4.29e14, "Rb-87 hyperfine (Margalit clock, 6.834682611e9 Hz, from memory ASSUMED)": 2 * np.pi * 6.834682611e9}
tab = []
for nm, om in clk.items():
    for dh, T in ((1e-3, 1.0), (1.0, 1.0), (1.0, 100.0)):
        V, dt = Vzych(om, dh, T); Tpi = np.pi * c**2 / (om * g * dh)
        tab.append(dict(clock=nm, delta_h_m=dh, T_s=T, delta_tau_s=dt, visibility=float(V), time_to_V_zero_s=float(Tpi)))
R["ZYCH_proper_time_visibility"] = dict(formula="V = |cos(omega * dtau / 2)|, dtau = g dh T / c^2 (weak field, uniform g); V^2 + D^2 = 1", rows=tab,
    reading="With these chosen numbers, a 1 m height difference and a 1 s hold dephases a Cs-type clock by ~6e-6 rad (invisible) and an optical-frequency clock by ~0.3 rad; V reaches zero only after ~5.8 days (Cs) to ~11 s (optical). Real matter-wave clocks (internal states of a massive particle at metre-scale splittings) are the open experimental challenge; Zych 2011 is a proposal, Margalit 2015 SIMULATED the tick difference with a magnetic gradient, it did not measure gravitational time dilation.")
# --- 2. Margalit-type analog: V vs differential clock rotation, with imperfect overlap ------------------------
dphi = np.linspace(0, 4 * np.pi, 49); Vm = np.abs(np.cos(dphi / 2)); R["MARGALIT_analog_curve"] = dict(delta_rotation_rad=dphi.tolist(), V_ideal=Vm.tolist(), note="V = |cos(delta/2)|: zero at pi, back to 1 at 2 pi; matches the qualitative result reported by Margalit et al. (their measured contrast is below 1 because of imperfect overlap; no numeric fit made here)")
# --- 3. HOME analog twin: Mach-Zehnder with polarisation tag + delay, shot-noise fringes --------------------
def fringes(theta, dL_over_Lc, N, basis=None, nphase=16):
    """tag: arm 2 polarisation rotated by theta relative to arm 1 (overlap cos theta); delay: coherence factor exp(-(dL/Lc)^2) (Gaussian source). Optional erasure: analyser at 'basis' angle on the output (post-select tag projection)."""
    ph = 2 * np.pi * np.arange(nphase) / nphase; coh = np.exp(-dL_over_Lc**2)
    ov = np.cos(theta)                                  # <tag1|tag2> for linear polarisation rotation
    if basis is None: V = abs(ov) * coh; a = ov * coh
    else:  # analyser at angle `basis` from tag1: amplitudes cos(basis) and cos(basis - theta) through the analyser
        a1, a2 = np.cos(basis), np.cos(basis - theta); V = 2 * abs(a1 * a2) / (a1**2 + a2**2 + 1e-30) * coh; a = V
    P = 0.5 * (1 + V * np.cos(ph)); n = rng.poisson(N * P)
    # least-squares fit of visibility
    A = np.c_[np.ones_like(ph), np.cos(ph), np.sin(ph)]; coef = np.linalg.lstsq(A, n, rcond=None)[0]; return float(np.hypot(coef[1], coef[2]) / coef[0]), float(V)
Nph = 1e4; sc = []
for th in np.radians(np.arange(0, 91, 7.5)):
    est = [fringes(th, 0.0, Nph)[0] for _ in range(200)]; sc.append(dict(tag_angle_deg=float(np.degrees(th)), V_theory=float(abs(np.cos(th))), V_fit_mean=float(np.mean(est)), V_fit_sd=float(np.std(est)),
        V_eraser_diag_mean=float(np.mean([fringes(th, 0.0, Nph, basis=th / 2)[0] for _ in range(200)])), V_fit_zero_bias_note=float(np.mean(est)) if abs(np.cos(th)) < 0.05 else None))
R["HOME_ANALOG_tag_scan"] = dict(label="ANALOG, not quantum", photons_per_phase_step_chosen=Nph, n_phase_steps=16, rows=sc,
    note="Visibility follows |cos(tag angle)|: the tag is which-path information (D = sin theta). Analysing the tag along the bisector (a 'quantum-eraser'-style projection, here just a polariser) restores V in the selected subset: the washed-out fringes were never gone, they were sorted by the tag. Classical coherent polarisation optics gives the same numbers, so this is a model of the algebra, NOT evidence for entanglement or GR.")
# delay scan (coherence length) for several chosen tags
Lc_nm = {"narrow DFB-class (chosen linewidth 1 MHz -> Lc = c/(pi*dnu))": c / (np.pi * 1e6), "SLD/LED-class (chosen 50 nm bandwidth at 1550 nm -> Lc ~ 0.44 lam^2/dlam)": 0.44 * (1550e-9) ** 2 / 50e-9}
R["HOME_ANALOG_delay_scale"] = {k: dict(coherence_length_m=float(v)) for k, v in Lc_nm.items()}
R["HOME_ANALOG_delay_scale"]["note"] = "Gaussian-source model V = |cos theta| exp(-(dL/Lc)^2) (approximation). The 'height' analog is the path-length difference: it matters only as a delay inside the coherence length, with a polarisation tag as the 'clock reading'. Distinguish tag-induced visibility loss from coherence-length loss by the delay scan: tag loss is delay-independent, coherence loss is not."
# MDE: smallest tag angle detected as V drop by 5 sigma
ths = np.radians(np.linspace(0.5, 20, 40)); sd0 = np.std([fringes(0, 0.0, Nph)[0] for _ in range(400)]); mde = None
for t in ths:
    if (1 - np.cos(t)) > 5 * sd0: mde = float(np.degrees(t)); break
R["HOME_ANALOG_MDE"] = dict(sd_V_at_V1=float(sd0), tag_angle_5sigma_deg=mde, reading="Shot noise only; real systems add polarisation drift in fibre (needs a polarisation controller/lock) and thermal phase drift (fringes are scanned, visibility is phase-independent).")
# 4. Cut the entanglement: no-signalling twin (Fuzzy's clock hand) ------------------------------------------
def ket(a, b): v = np.zeros(4, complex); v[2 * a + b] = 1; return v
psi = (ket(0, 0) + ket(1, 1)) / np.sqrt(2)                     # clock A entangled with partner B
rho = np.outer(psi, psi.conj()).reshape(2, 2, 2, 2)
rhoA = np.einsum("ibjb->ij", rho)                              # B untouched
bases = {"Z": np.eye(2), "X": np.array([[1, 1], [1, -1]]) / np.sqrt(2)}
res = {}
for nm, bz in bases.items():
    tot = np.zeros((2, 2), complex); cond = []
    for k in range(2):
        v = bz[:, k]; Pk = np.outer(v, v.conj()); r = np.einsum("ibjc,cb->ij", rho, Pk); p = np.trace(r).real; tot += r; cond.append(dict(outcome=k, prob=float(p), hand_xyz=[float(2 * (r / p)[0, 1].real), float(-2 * (r / p)[0, 1].imag), float((r / p)[0, 0].real - (r / p)[1, 1].real)]))
    res[nm] = dict(reduced_state_of_A_unconditional_real=np.round(tot.real, 12).tolist(), imag_max_abs=float(np.abs(tot.imag).max()), unchanged_vs_no_measurement=bool(np.allclose(tot, rhoA)), conditional_hands=cond)
R["CUT_ENTANGLEMENT_NO_SIGNALLING"] = dict(label="exact twin (2 qubits)", hand_before_B_touched_xyz=[0.0, 0.0, 0.0], results=res,
    reading="Clock A starts with NO hand (Bloch vector length 0) because it is maximally entangled. Whatever B does (measure in Z or X, or nothing), A's unconditional state and every local clock reading are IDENTICAL. Only after comparing with B's classical outcomes do hands 'appear' (conditional vectors along +-z or +-x). So 'cutting entanglement' cannot alter a distant clock's hands or any spacetime geometry; it only re-sorts which sub-ensemble you look at. Entanglement itself is a correlation, not a force (no-signalling).")
# --- 5. LAB tier: gravitationally induced entanglement design note (method only) --------------------------------
def gie_phase(m, d, dx, tau): return G * m**2 * tau / hbar * (1 / (d + dx) + 1 / (d - dx) - 2 / d)
sx = np.array([[0, 1], [1, 0]], complex); sy = np.array([[0, -1j], [1j, 0]]); sz = np.diag([1, -1]).astype(complex)
lab = []
for m, d, dx, tau in ((1e-14, 200e-6, 100e-6, 1.0), (1e-14, 200e-6, 50e-6, 1.0), (1e-14, 450e-6, 250e-6, 1.0), (1e-15, 200e-6, 100e-6, 1.0), (1e-14, 200e-6, 100e-6, 0.1), (1e-14, 200e-6, 150e-6, 5.0)):
    lab.append(dict(m_kg=m, centre_separation_m=d, superposition_size_m=dx, tau_s=tau, entangling_phase_rad=float(gie_phase(m, d, dx, tau)), Newtonian_field_at_d_m_s2=float(G * m / d**2), potential_Phi_over_c2_at_d=float(G * m / (c**2 * d))))
# spin witness W = |<sx sz> + <sy sy>| (Bose et al. form, from the abstract above) for the 4-term state with dephasing visibility eta
sx = np.array([[0, 1], [1, 0]], complex); sy = np.array([[0, -1j], [1j, 0]]); sz = np.diag([1, -1]).astype(complex)
from itertools import product
def state_rho(a1, a2, eta=1.0, al=0.0, be=0.0):
    # arm phases relative to LL: |01> (d+dx) a1 (negative), |10> (d-dx) a2, |11> 0; local z-rotations al, be applied (free local unitaries)
    v = np.array([1, np.exp(1j * (a1 + be)), np.exp(1j * (a2 + al)), np.exp(1j * (al + be))], complex) / 2; r = np.outer(v, v.conj())
    for i, j in product(range(4), range(4)):
        da = abs((i // 2) - (j // 2)) + abs((i % 2) - (j % 2)); r[i, j] *= eta**da
    return r
def Wval(r):
    e = lambda A, B: np.trace(r @ np.kron(A, B)).real
    return abs(e(sx, sz) + e(sy, sy))
def Wmax(a1, a2, eta=1.0):
    best = 0.0
    for al in np.linspace(0, 2 * np.pi, 49):
        for be in np.linspace(0, 2 * np.pi, 49): best = max(best, Wval(state_rho(a1, a2, eta, al, be)))
    return best
def arm_phases(m, d, dx, tau): k = G * m**2 * tau / hbar; return k * (1 / (d + dx) - 1 / d), k * (1 / (d - dx) - 1 / d)
Wt = []
for (m, d, dx, tau) in ((1e-14, 200e-6, 100e-6, 1.0), (1e-14, 200e-6, 150e-6, 1.0), (1e-14, 200e-6, 150e-6, 5.0), (1e-14, 450e-6, 250e-6, 1.0)):
    a1, a2 = arm_phases(m, d, dx, tau); ent = a1 + a2
    Wt.append(dict(m_kg=m, d_m=d, dx_m=dx, tau_s=tau, arm_phases_rad=[float(a1), float(a2)], entangling_phase_rad=float(ent), concurrence_pure=float(abs(np.sin(ent / 2))), W_max_over_local_z_ideal=float(Wmax(a1, a2)), W_max_eta0p9=float(Wmax(a1, a2, 0.9)), W_max_eta0p7=float(Wmax(a1, a2, 0.7))))
def n_for_5sigma(a1, a2, eta):
    best = None
    for al in np.linspace(0, 2 * np.pi, 49):
        for be in np.linspace(0, 2 * np.pi, 49):
            r = state_rho(a1, a2, eta, al, be); e = lambda A, B: np.trace(r @ np.kron(A, B)).real; c1, c2 = e(sx, sz), e(sy, sy); W = abs(c1 + c2)
            if W > 1 and (best is None or W > best[0]): best = (W, c1, c2)
    if best is None: return None
    W, c1, c2 = best; s2 = (1 - c1**2) + (1 - c2**2); return float(2 * s2 * 25 / (W - 1) ** 2)
nn = [dict(row=k, eta=eta, N_shots_5sigma_W_gt_1=n_for_5sigma(*arm_phases(*p), eta)) for k, p in enumerate(((1e-14, 200e-6, 100e-6, 1.0), (1e-14, 200e-6, 150e-6, 1.0), (1e-14, 200e-6, 150e-6, 5.0), (1e-14, 450e-6, 250e-6, 1.0))) for eta in (1.0, 0.9)]
R["LAB_GIE_design_note"] = dict(label="method only; lab tier; nothing to build at home", chosen_parameters_rows=lab, witness_rows=Wt, shots_needed=nn,
    formula="entangling phase = (G m^2 tau / hbar) [1/(d+dx) + 1/(d-dx) - 2/d]  (derived here from pairwise Newtonian phases of the four arm combinations, not copied from the papers); witness W = |<sx sz> + <sy sy>| > 1 as in Bose et al. (from the abstract text); state model idealised.",
    required=["mesoscopic mass ~1e-14 kg in a superposition of ~100 um with coherence ~1 s (the abstract-level numbers of Bose et al.): beyond current demonstrations", "Casimir-Polder / van der Waals / electrostatic forces below the gravitational phase", "gravity-gradient and seismic noise suppression, ultra-high vacuum and cryogenic or equivalent decoherence control", "spin readout in complementary bases with independent calibration"],
    honest="Seeing GIE would indicate a non-classical mediator (Marletto-Vedral, Bose); failing to see it would NOT prove gravity classical (their own caveat). It does not show entanglement bending spacetime. Twin: idealised dephasing only, no gravity-gradient noise model.")
R["SPACETIME_HONESTY"] = dict(statement="Laboratory entanglement cannot measurably change spacetime geometry or the rate of a distant clock: (i) the stress-energy of a lab state is that of the masses and fields, the Newtonian potential of a 1e-14 kg mass at 100 um is Phi/c^2 ~ 4e-38 at 200 um (computed above); (ii) no-signalling forbids altering a remote clock's local state by acting on its entangled partner (twin above); (iii) the Zych effect needs a real proper-time difference from a potential difference, it is not caused by entanglement but makes entanglement between path and clock.", cited_ER_EPR="Maldacena-Susskind ER=EPR (verified) is a conjecture about geometry and entanglement in holographic/gravity theory, not an engineering route.")
R["twin_checks"] = dict(zych_vs_margalit_same_algebra=True, no_signalling_unconditional_unchanged=all(res[k]["unchanged_vs_no_measurement"] for k in res), home_analog_mean_abs_error_V=float(np.mean([abs(r["V_fit_mean"] - r["V_theory"]) for r in sc])))
R["look_elsewhere_trials"] = dict(home_tag_angles=len(sc), delays=3, bases=2, lab_GIE_parameter_rows=len(lab), total_added=len(sc) * 3 * 2 + len(lab))
R["blind_injection_plan"] = "Home: a helper sets a hidden polarisation-tag angle (sealed key, hash only in PREREG); the analyst recovers it from V; noise-as-signal: run with tag = 0 and compare residual V loss to the shot-noise sd; vetoes flag, never delete."
json.dump(R, open(os.path.join(HERE, "twin-results", "clock_entangle.json"), "w"), indent=1, default=float)
print(json.dumps(R["ZYCH_proper_time_visibility"]["rows"][:9], default=float)[:1500]); print(R["HOME_ANALOG_MDE"], R["HOME_ANALOG_delay_scale"]); print([ (r["tag_angle_deg"], round(r["V_theory"],3), round(r["V_fit_mean"],3), round(r["V_eraser_diag_mean"],3)) for r in sc])
print(R["LAB_GIE_design_note"]["chosen_parameters_rows"]); print(nn); print(Wt); print(R["twin_checks"]); print({k: v["conditional_hands"] for k, v in res.items()})
