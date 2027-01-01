#!/usr/bin/env python3
"""RAINBOW twin (): bows of order k from a levitated droplet and mist; Descartes angles, Airy/Mie supernumeraries, GLORY, phase-conjugate retrace, OAM illumination.
Refs: rainbow refractometry (van Beeck & Riethmuller, Appl. Opt. 1995; Roth, Anders & Frohn 1991); tertiary/quaternary in nature (Grossmann et al., Appl. Opt. 50, F134 (2011); Theusner 2011); lab high-order bows from single drops (Ng, Tse & Lee, Appl. Opt. 37, 1998); Airy 1838; Mie/Debye series (Nussenzveig 1969, 1979 glory; Sci. Am. / Adv. Phys. 2003).
Tier 4 liquids (sealed cell, fume hood; names only): diiodomethane (~1.74), 1-bromonaphthalene (~1.66), Cargille high-index liquids (to ~2.1); molten-metal droplets as an opaque reflection-only control. Twin only."""
import json, math
from pathlib import Path
import numpy as np
from scipy.signal import find_peaks
OUT = Path("twin-results"); lam = 532e-9
def bow(n, k):
    if n > k + 1: return None
    ci = math.sqrt((n*n - 1)/(k*(k + 2))); i = math.acos(ci); r = math.asin(math.sin(i)/n); D = (k*math.pi + 2*i - 2*(k + 1)*r) % (2*math.pi)
    th = D if D <= math.pi else 2*math.pi - D; return dict(order=k, incidence_deg=math.degrees(i), scattering_angle_deg=math.degrees(th), from_antisolar_deg=180 - math.degrees(th), b_over_a=math.sin(i))
liq = {"water": 1.333, "saline 3.5%": 1.3385, "silicone oil 20 cSt": 1.403, "glycerol": 1.4729, "[Tier 4] 1-bromonaphthalene": 1.658, "[Tier 4] diiodomethane": 1.742, "[Tier 4] Cargille high-index (to ~2.1)": 2.10}
dn_dT = {"water": -8e-5, "saline 3.5%": -1e-4, "silicone oil 20 cSt": -3.5e-4, "glycerol": -2.4e-4}
table = {name: {f"k={k}": bow(n, k) for k in range(1, 6)} for name, n in liq.items()}
def dth_dn(n, k, h=1e-4):
    a, b = bow(n + h, k), bow(n - h, k); return (a["scattering_angle_deg"] - b["scattering_angle_deg"])/(2*h) if a and b else None
sens = {name: {f"k={k}": dth_dn(n, k) for k in (1, 2, 3, 4)} for name, n in liq.items()}
def mie_S(m, x, theta):
    nmax = int(x + 4*x**(1/3) + 2); mu = np.cos(theta); mx = m*x; nmx = int(max(nmax, abs(mx)) + 16)
    D = np.zeros(nmx + 1, complex)
    for n in range(nmx, 0, -1): D[n-1] = n/mx - 1/(D[n] + n/mx)
    psi0, psi1 = math.cos(x), math.sin(x); chi0, chi1 = -math.sin(x), math.cos(x); xi1 = psi1 - 1j*chi1
    a = np.zeros(nmax + 1, complex); b = np.zeros(nmax + 1, complex)
    for n in range(1, nmax + 1):
        psi = (2*n - 1)/x*psi1 - psi0; chi = (2*n - 1)/x*chi1 - chi0; xi = psi - 1j*chi
        a[n] = ((D[n]/m + n/x)*psi - psi1)/((D[n]/m + n/x)*xi - xi1); b[n] = ((D[n]*m + n/x)*psi - psi1)/((D[n]*m + n/x)*xi - xi1)
        psi0, psi1, chi0, chi1, xi1 = psi1, psi, chi1, chi, xi
    pi0 = np.zeros_like(mu); pi1 = np.ones_like(mu); S1 = np.zeros_like(mu, complex); S2 = np.zeros_like(mu, complex)
    for n in range(1, nmax + 1):
        tau = n*mu*pi1 - (n + 1)*pi0; f = (2*n + 1)/(n*(n + 1)); S1 += f*(a[n]*pi1 + b[n]*tau); S2 += f*(a[n]*tau + b[n]*pi1)
        pi0, pi1 = pi1, ((2*n + 1)*mu*pi1 - (n + 1)*pi0)/n
    return S1, S2
def I_of(m, x, th): S1, S2 = mie_S(m, x, th); return 0.5*(np.abs(S1)**2 + np.abs(S2)**2)
def mie_ab(m, x):
    nmax = int(x + 4*x**(1/3) + 2); mx = m*x; nmx = int(max(nmax, abs(mx)) + 16); D = np.zeros(nmx + 1, complex)
    for n in range(nmx, 0, -1): D[n-1] = n/mx - 1/(D[n] + n/mx)
    psi0, psi1 = math.cos(x), math.sin(x); chi0, chi1 = -math.sin(x), math.cos(x); xi1 = psi1 - 1j*chi1; a = np.zeros(nmax + 1, complex); b = np.zeros(nmax + 1, complex)
    for n in range(1, nmax + 1):
        psi = (2*n - 1)/x*psi1 - psi0; chi = (2*n - 1)/x*chi1 - chi0; xi = psi - 1j*chi
        a[n] = ((D[n]/m + n/x)*psi - psi1)/((D[n]/m + n/x)*xi - xi1); b[n] = ((D[n]*m + n/x)*psi - psi1)/((D[n]*m + n/x)*xi - xi1); psi0, psi1, chi0, chi1, xi1 = psi1, psi, chi1, chi, xi
    return a, b
def peaks_in(m, x, lo, hi, npts=6000):
    th = np.radians(np.linspace(lo, hi, npts)); I = I_of(m, x, th); I = np.convolve(I, np.ones(3)/3, mode="same"); p, _ = find_peaks(I, prominence=0.02*I.max()); return np.degrees(th[p]), I, th
R = dict(label="Twin only. Mie (unpolarized) for supernumeraries, glory, retrace; Descartes for bows; Airy scaling checked against Mie.", refs=["van Beeck & Riethmuller 1995", "Roth et al. 1991", "Grossmann et al. 2011", "Theusner 2011", "Ng, Tse & Lee 1998", "Airy 1838", "Nussenzveig 1969/1979/2003"],
  bow_angles=table, dtheta_dn_deg_per_RIU=sens, existence_rule="the k-th order bow exists only for n <= k+1: the primary vanishes for n > 2 (Cargille 2.1: no primary bow, secondary exists); molten metal droplets are opaque: no refraction bows at all (any bow-like structure is a candidate)")
# supernumerary spacing vs size and n (Mie)
sp = {}
for a_um in (20, 50, 100):
    x = 2*math.pi*a_um*1e-6/lam; pk, I, th = peaks_in(1.333, x, 136.0, 152.0); pk = pk[:4]; sp[f"a={a_um} um (x={x:.0f})"] = dict(peaks_deg=[round(float(v), 3) for v in pk], first_spacing_mrad=float(np.radians(pk[1] - pk[0])*1e3) if len(pk) > 1 else None)
    print(a_um, sp[f"a={a_um} um (x={x:.0f})"], flush=True)
ks = [v["first_spacing_mrad"] for v in sp.values() if v["first_spacing_mrad"]]; xs = [float(k.split("x=")[1].rstrip(")")) for k, v in sp.items() if v["first_spacing_mrad"]]
expo = float(np.polyfit(np.log(xs), np.log(ks), 1)[0]) if len(ks) >= 2 else None
R["supernumerary_spacing_vs_size"] = dict(rows=sp, fitted_exponent_vs_x=expo, airy_expected_exponent=-2/3, extrapolation_1mm_drop_mrad=(float(ks[-1]*(xs[-1]/(2*math.pi*5e-4/lam))**abs(expo)) if expo else None))
nsp = {}
for n in (1.333, 1.403, 1.473):
    x = 2*math.pi*50e-6/lam; pk, I, th = peaks_in(n, x, 100.0, 160.0, 9000); nsp[str(n)] = dict(peaks_deg=[round(float(v), 3) for v in pk[:5]])
R["peaks_vs_n_a50um"] = nsp
x = 2*math.pi*50e-6/lam; p1, _, _ = peaks_in(1.333, x, 136, 152); p2, _, _ = peaks_in(1.338, x, 136, 152)
R["rainbow_refractometry"] = dict(mie_peak_shift_deg_per_RIU_primary=float((p2[0] - p1[0])/0.005), geometric_deg_per_RIU=sens["water"]["k=1"], note="angle precision -> index: delta_n = delta_theta / |dtheta/dn| (geometric slope ~ +145 deg/RIU = 2.5 rad/RIU for the primary, i.e. 1.7 deg across the red-violet index spread of 0.012; the first-Mie-peak shift is unreliable because the peak index can jump between supernumeraries)",
  delta_n_vs_angle_precision={f"{mr} mrad": float(mr*1e-3/abs(math.radians(sens['water']['k=1']))) for mr in (1.0, 0.1, 0.01, 0.001)}, per_K_water_mrad_per_mK=float(abs(math.radians(sens['water']['k=1']))*8e-5*1e-3*1e3))
# glory: ring structure near 180 deg
gl = {}
for xg in (150.0, 300.0, 600.0):
    th = np.radians(np.linspace(172.0, 179.99, 4000)); I = I_of(1.333, xg, th); gam = 180 - np.degrees(th); mn, _ = find_peaks(-np.convolve(I, np.ones(3)/3, mode="same"), prominence=0.02*I.max())
    gl[f"x={xg:.0f}"] = dict(minima_gamma_deg=[round(float(v), 4) for v in sorted(gam[mn])[:4]], J0_first_zero_deg=float(np.degrees(2.405/xg)))
R["glory"] = dict(rows=gl, note="the Mie ring minima scale as ~1/x (J0^2-like with an effective impact parameter b_g < a, plus surface-wave modulation, Nussenzveig 1979): ring radii measure the droplet size to ~1e-3 relative; and n (via b_g and the extra phase) at the 1e-3-1e-4 level: very sensitive")
# phase-conjugate retrace: fraction of scattered power captured by the conjugator aperture
xg = 300.0; th = np.radians(np.linspace(0.05, 179.95, 6000)); I = I_of(1.333, xg, th); w = np.sin(th); tot = np.trapezoid(I*w, th)
def frac(lo, hi): m = (np.degrees(th) >= lo) & (np.degrees(th) <= hi); return float(np.trapezoid(I[m]*w[m], th[m])/tot)
R["phase_conjugate_retrace"] = dict(x=xg, fraction_of_scattered_power={"forward lobe 0-10 deg": frac(0, 10), "primary bow region 130-146 deg": frac(130, 146), "glory 170-180 deg": frac(170, 180), "back hemisphere 90-180": frac(90, 180), "all": 1.0}, rule="a phase-conjugate mirror that captures a fraction f of the scattered power returns a conjugate wave that retraces through the droplet and reconstructs the incident beam with fidelity ~ f (lossless sphere, ideal conjugator): a deficit beyond f x (conjugator reflectivity) x (known losses) is the candidate")
# OAM illumination: impact-parameter content
a_d = 50e-6; w0s = [61e-6]
def lgfrac(l, w, lo, hi):
    r = np.linspace(0, 6*w, 20000); I = (2*r*r/w**2)**abs(l)*np.exp(-2*r*r/w**2); I /= np.trapezoid(2*np.pi*r*I, r); m = (r >= lo*a_d) & (r <= hi*a_d); return float(np.trapezoid(2*np.pi*r[m]*I[m], r[m]))
oam = {}
for name, l, w in (("Gaussian w=61 um", 0, 61e-6), ("LG l=1 w=61 um (ring at 43 um = primary b)", 1, 61e-6), ("LG l=3 w=35 um", 3, 35e-6)):
    oam[name] = dict(primary_b_window_0p83_0p89_a=lgfrac(l, w, 0.83, 0.89), glory_axial_window_0_0p1_a=lgfrac(l, w, 0.0, 0.1))
R["oam_illumination"] = dict(fractions_of_beam_power=oam, prediction="a vortex beam has a dark core: the axial rays that make the GLORY are suppressed (power in b < 0.1 a falls by ~100x) while a ring tuned to b = 0.86 a (primary) enhances the bow; the pattern stays azimuthally symmetric for a centered sphere, and OAM adds azimuthal phase that a symmetric Mie droplet cannot convert to intensity structure (off-axis droplet breaks it); +l and -l must give identical intensity patterns: a sign-odd difference is the candidate. Gaussian control at equal power.")
# known terms (lock-in)
dn_per_mK = {k: abs(v)*1e-3 for k, v in dn_dT.items()}; dthe = {k: abs(math.radians(sens[k]["k=1"]))*v*1e3 for k, v in dn_per_mK.items()}
R["known_terms_lockin"] = dict(heat_1mK_dn=dn_per_mK, heat_1mK_bow_shift_mrad=dthe, acoustic_oblateness="levitated mm drops in a standing wave are oblate by 1e-2 to 1e-1 (acoustic Bond number): this splits/shifts the bow by mrad-scale: the dominant known song term; use mist/small drops or the null/cancel", rotation_oblateness_estimate=float(1000*10**2*(0.5e-3)**3/0.072), rotation_note="rho w^2 a^3/sigma at w = 10 rad/s, a = 0.5 mm: ~1.7e-4 (negligible vs acoustic)",
  lockin="song, cancel, spin, heat on/off at the beat; the Descartes shift is a calibrated response to temperature (thermistor) and size (glory rings); residual angular shift beyond these goes to the LEAK-LEDGER", liquids_home="water, saline, glycerol, silicone oil (non-toxic)", tier4="high-index liquids and molten-metal opaque controls: sealed cell, fume hood, licensed lab; names only here; handling and exposure numbers are sealed in PRIVATE-LAYER")
# CLOUD-LINK (1): whispering-gallery / MDR positions from the Mie efficiency
xs_scan = np.arange(30.0, 31.5, 2e-4); Q = []
for xv in xs_scan:
    a, b = mie_ab(1.333, xv); n = np.arange(len(a)); Q.append(2/xv**2*np.sum((2*n[1:] + 1)*(np.abs(a[1:])**2 + np.abs(b[1:])**2)))
Q = np.array(Q); pk, pr = find_peaks(Q, prominence=0.05*(Q.max() - Q.min())); R["cloud_link_mdr"] = dict(scan="x = 30.0-31.5, n = 1.333", resonance_x=[round(float(xs_scan[i]), 4) for i in pk[:12]], peak_Q_sca=[round(float(Q[i]), 2) for i in pk[:12]],
  size_shift_per_resonance_um=float(lam/(2*math.pi)*1e6*np.mean(np.diff(xs_scan[pk])) if len(pk) > 1 else 0), note="Morphology-dependent resonances (Ashkin & Dziedzic, PRL 38, 1351 (1977)): the droplet is a photonic atom with spherical-harmonic (Mie vector) modes of order l and radial order q; resonance positions give size to ~1e-5 relative (shifts of 1 resonance ~ 0.1 nm in radius at 20 um) and are read in rainbow/glory intensity; evaporation of a levitated drop sweeps through them",
  analog_label="ANALOG ONLY: the angular basis is the same family as atomic orbitals (spherical harmonics), but the droplet is a classical optical resonator, not a quantum atom")
(OUT/"rainbow.json").write_text(json.dumps(R, indent=1, default=float)); print(R["supernumerary_spacing_vs_size"], R["rainbow_refractometry"], R["glory"]["rows"], R["phase_conjugate_retrace"]["fraction_of_scattered_power"], oam, R["cloud_link_mdr"]["resonance_x"][:6])
