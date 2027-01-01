#!/usr/bin/env python3
"""HIDDEN-COUNT (HYPOTHESIS; the idea: the other side has exactly 12 forces, maybe 8; they merge at chokepoints where the wheels meet) + WHEEL-RATIO + GHOST-PASS + RECIPROCAL-VIEW.
Facts used (verified this pass): SM gauge bosons = 12 (8 gluons + photon + W+ + W- + Z; dim SU(3)xSU(2)xU(1) = 8+3+1); a full mirror copy also has 12; SU(5) has 24 = 12 SM + 12 X,Y (group dimension).
Neff conventions: DeltaNeff = rho'/rho_nu(1 flavour) = g' x^4 / 1.75 for a decoupled hidden sector at temperature ratio x = T'/T while both sectors are relativistic (Berezhiani, Comelli & Villante 2001 PLB 503 362:
full mirror g' = 10.75 -> 6.14 x^4, DeltaN < 1 -> x < 0.64: REPRODUCED below = calibration). Data (verified): PDG 2025 BBN review (Yp = 0.245 +- 0.003; D/H = 25.08 +- 0.29 e-6; BBN-only Nnu = 2.898 +- 0.141; dYp ~ 0.013 dNnu);
Planck 2018 (PDG: 2.92 +- 0.18 T&E; Planck lens+BAO 2.99 +- 0.17); ACT DR6 P-ACT-LB 2.86 +- 0.13 (Calabrese et al. 2025 JCAP; one-tail 95% < 3.08); ACT+BBN 2.89 +- 0.11; CMB-SPA 2.81 +- 0.12 (PDG table / Louis+SPT);
SM value 3.044. Posterior for DeltaN >= 0: Gaussian likelihood in Neff truncated at DeltaN = 0 (one-sided 95% upper limit).
Outliers listed not used: SPT-3G D1 + DESI DR2 3.52 +- 0.23 (PDG Table 26.1). Planck 2018 Omega_c h^2 = 0.1200 +- 0.0012, Omega_b h^2 = 0.02237 +- 0.00015, Omega_m h^2 = 0.1430 +- 0.0011 (TT,TE,EE+lowE+lensing; verified)."""
import json, os, numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
HERE = os.path.dirname(os.path.abspath(__file__)); TR = os.path.join(HERE, "twin-results"); PUB = os.path.abspath(os.path.join(HERE, ".."))
SM = 3.044
DATA = [("Planck 2018 TT,TE,EE+lowE (PDG)", 2.92, 0.18), ("Planck 2018 +lensing+BAO", 2.99, 0.17), ("ACT DR6 P-ACT-LB", 2.86, 0.13), ("CMB-SPA (Planck+ACT+SPT-3G)", 2.81, 0.12), ("BBN only (Yp + D/H), PDG 2025", 2.898, 0.141), ("ACT + BBN", 2.89, 0.11)]
def dN95(mean, sd):
    mu = mean - SM; xs = np.linspace(0, 3, 30001); p = np.exp(-0.5 * ((xs - mu) / sd) ** 2); c = np.cumsum(p); c /= c[-1]; return float(xs[np.searchsorted(c, 0.95)])
LIM = {n: dN95(m, s) for n, m, s in DATA}
LIMU = {n: max(m + 1.645 * s - SM, 0.0) for n, m, s in DATA}   # untruncated one-sided (published-style) convention
# Yp-only linear check: Yp(dN) = 0.2454 (Planck-BBN posterior mean at Planck omega_b; verified) + 0.013 dN (PDG) vs 0.245 +- 0.003
LIM["Yp only (PDG linear, SBBN Yp = 0.2454)"] = float((0.245 + 1.645 * 0.003 - 0.2454) / 0.013)
def x_of(dN, g): return float((dN * 1.75 / g) ** 0.25)
def rho_BE(r):   # energy density of one bosonic dof at m/T = r relative to massless (pi^2/30 T^4)
    f = lambda e: e * e * np.sqrt(max(e * e - r * r, 0.0)) * 0 + e * np.sqrt(max(e * e - r * r, 0.0)) * e / (np.exp(e) - 1) if e > r else 0.0
    return float(quad(lambda e: (e * e * np.sqrt(e * e - r * r) / (np.exp(e) - 1)) if e > r else 0.0, max(r, 1e-9), 60 + r, limit=200)[0] / (np.pi**4 / 15)) if r > 0 else 1.0
CASES = {}
for N in (8, 12):
    CASES["N=%d massless gauge only (g'=%d)" % (N, 2 * N)] = 2 * N
    CASES["N=%d light-massive gauge, m << T' (3 dof each, g'=%d)" % (N, 3 * N)] = 3 * N
    for r in (1.0, 3.0, 10.0): CASES["N=%d massive gauge, m/T'=%g (g'=%.3g)" % (N, r, 3 * N * rho_BE(r))] = 3 * N * rho_BE(r)
    CASES["N=%d massless gauge + mirror fermions e'+-, 3 nu' (g'=%.2f)" % (N, 2 * N + 8.75)] = 2 * N + 8.75
CASES["SM-like mirror content at BBN (gamma', e'+-, 3 nu'; gluons confined, W/Z heavy; same for N=8 or 12; g'=10.75)"] = 10.75
xmax = {c: {n: x_of(LIM[n], g) for n in LIM} for c, g in CASES.items()}
xmaxU = {c: {n: x_of(LIMU[n], g) for n in LIMU} for c, g in CASES.items()}
bcv = dict(g=10.75, dN_per_x4=10.75 / 1.75, x_for_dN1=x_of(1.0, 10.75), x_for_dN1p5=x_of(1.5, 10.75), published="BCV 2001: 6.14 x^4; DeltaN<1 -> x<0.64; DeltaN<1.5 -> x<0.70")
# count allowed
floor_x4 = (10.75 / 106.75) ** (4 / 3)
count = {n: dict(N_massless_at_x1=int(np.floor(LIM[n] * 1.75 / 2.0)), per_dof_dN_thermal_floor=floor_x4 / 1.75, N_massless_at_thermal_floor=int(np.floor(LIM[n] / (2 * floor_x4 / 1.75))),
                 note="x = 1 with massless gauge bosons (2 dof each): 1.143 per boson; thermal-origin floor assumes decoupling above the EW scale (g*s = 106.75)") for n in LIM}
# ---- running couplings
a_inv, s2, a3 = 127.930, 0.23122, 0.1180   # PDG 2025: alpha-hat^(5)^-1(MZ), MSbar sin^2(theta_W)(MZ), alpha_s(MZ) (EW review / QCD review)
MZ = 91.1876; ai = np.array([(3 / 5) * (1 - s2) * a_inv, s2 * a_inv, 1 / a3])
bSM = np.array([41 / 10, -19 / 6, -7.0]); bMSSM = np.array([33 / 5, 1.0, -3.0])
t = np.linspace(0, np.log(1e19 / MZ), 600); mu = MZ * np.exp(t)
run = lambda b: ai[:, None] - b[:, None] / (2 * np.pi) * t[None, :]
rS, rM = run(bSM), run(bMSSM)
def cross(b, i, j): return float(MZ * np.exp(2 * np.pi * (ai[i] - ai[j]) / (b[i] - b[j])))
cr = dict(SM={"1-2": cross(bSM, 0, 1), "1-3": cross(bSM, 0, 2), "2-3": cross(bSM, 1, 2)}, MSSM={"1-2": cross(bMSSM, 0, 1), "1-3": cross(bMSSM, 0, 2), "2-3": cross(bMSSM, 1, 2)})
def spread(b, m): v = ai - b / (2 * np.pi) * np.log(m / MZ); return float(v.max() - v.min()), v.tolist()
mG = cr["MSSM"]["1-2"]; spr = dict(SM_at_MSSM_scale=spread(bSM, mG), MSSM_at_MSSM_scale=spread(bMSSM, mG))
# ---- WHEEL-RATIO / RECIPROCAL-VIEW
oc, sc, ob, sb, om, sm_ = 0.1200, 0.0012, 0.02237, 0.00015, 0.1430, 0.0011
R = oc / ob; sR = R * np.sqrt((sc / oc) ** 2 + (sb / ob) ** 2)
f = oc / (ob + oc); sf = np.hypot(ob * sc, oc * sb) / (ob + oc) ** 2    # ignores the Omega_b-Omega_c covariance
fm = oc / om; sfm = fm * np.sqrt((sc / oc) ** 2 + (sm_ / om) ** 2)       # CDM / total matter (matter includes 0.06 eV nu)
XM = {k: x_of(LIM[k], 10.75) for k in ("ACT DR6 P-ACT-LB", "Planck 2018 TT,TE,EE+lowE (PDG)", "BBN only (Yp + D/H), PDG 2025")}
rows = []
for lab, Rv in (("Planck 2018: Omega_c/Omega_b", R), ("project 85/15 (5.67:1)", 0.85 / 0.15), ("project 3:1 variant (75/25)", 3.0)):
    fr = Rv / (1 + Rv)
    rows.append(dict(label=lab, ratio=Rv, mirror_fraction=fr, ours_fraction=1 - fr, sigma_from_planck_ratio=float((Rv - R) / sR), x_at_etaratio1=float(Rv ** (1 / 3)),
                     etaratio_needed_at_xmax={k: float(Rv / v**3) for k, v in XM.items()}, etaratio_needed_at_x0p2=float(Rv / 0.2**3)))
# ---- GHOST-PASS
aHc = 1.43996e-7   # alpha*hbar*c in eV cm
mp_eV, mp_g = 938.272e6, 1.6726e-24
def sig_over_m(v_kms, lnL=20.0): b = v_kms / 2.998e5; return float(16 * np.pi * lnL * (aHc / (mp_eV * b * b)) ** 2 / mp_g)
vv = np.array([500, 1000, 2000, 3000, 4000]); SOM = {int(v): sig_over_m(v) for v in vv}
ghost = dict(rutherford_sigmaT_over_m_cm2_per_g=SOM, bounds=dict(Randall2008_drag68=1.25, Randall2008_massloss68=0.7, Harvey2015_95=0.47, Wittman_2018_revised_upper="~2"),
             ratio_to_bound_at_3000kms=SOM[3000] / 0.47, LZ=dict(SI_90CL_cm2=2.2e-48, at_GeV=40, mass_floor_GeV=9, source="LZ PRL 135 011802 (2025): 4.2 tonne-years; limits for masses >= 9 GeV"),
             mirror_masses_GeV=dict(Hp=0.938, Hep=3.73, Fe56p=52.1), formula="sigma_T = 16 pi lnLambda (alpha hbar c / (m v^2))^2 (identical singly-charged ions, reduced mass m/2; lnLambda = 20 CHOSEN; velocities are typical merger values, FM)")
dg = json.load(open(os.path.join(TR, "dark_gears.json")))
out = dict(module="HIDDEN-COUNT + WHEEL-RATIO + GHOST-PASS + RECIPROCAL-VIEW (HYPOTHESIS; the ideas)",
           counts=dict(SM_gauge_bosons=12, composition="8 gluons + photon + W+ + W- + Z", full_mirror_gauge_bosons=12, SU5_adjoint=24, SU5_decomposition="12 SM + 12 X,Y leptoquark bosons"),
           neff_data=[dict(name=n, mean=m, sd=s, dN95=LIM[n]) for n, m, s in DATA] + [dict(name="Yp only (PDG linear)", dN95=LIM["Yp only (PDG linear, SBBN Yp = 0.2454)"])], SM_Neff=SM, BCV_check=bcv, cases=CASES, x_max=xmax, dN95_untruncated=LIMU, x_max_untruncated=xmaxU, count_allowed=count,
           running=dict(inputs=dict(alpha_inv_MZ=a_inv, sin2=s2, alpha_s=a3, source="PDG 2025 EW and QCD reviews"), alpha_inv_MZ_GUT_norm=ai.tolist(), b_SM=bSM.tolist(), b_MSSM=bMSSM.tolist(), crossings_GeV=cr, spread_at_MSSM_12_crossing=spr,
                        note="1-loop; MSSM threshold at MZ (simplification); SM b = (41/10, -19/6, -7), MSSM (33/5, 1, -3) are textbook values (FM)"),
           wheel_ratio=dict(Omega_c_over_Omega_b=R, sigma=sR, mirror_fraction_of_matter_baryon_plus_cdm=f, sigma_f=sf, cdm_fraction_of_total_matter=fm, sigma_fm=sfm, eta_relation="Omega'_b/Omega_b = (eta'/eta) x^3 (same baryon mass)", rows=rows,
                            screening="chameleon (Khoury & Weltman 2004 PRD 69 044026) / symmetron (Hinterbichler & Khoury 2010 PRL 104 231301): ANALOG of 'equal at contact, stronger elsewhere'; no coupling fitted"),
           ghost_pass=ghost, dark_energy_note="Dark energy is NOT part of the 84/16 matter split (the split is Omega_c/(Omega_b+Omega_c) only).",
           berezhiani_slides="x = T'/T < 0.5 from BBN, cosmological limits x < 0.2 or so; Omega'_B/Omega_B = 1-5 (Berezhiani slides, INT; secondary)",
           look_elsewhere=dict(HIDDEN_COUNT=len(CASES) * 0 + 2 * 2 * 6 + 2, WHEEL_RATIO=3 * 3, GHOST_PASS=5, RECIPROCAL_VIEW=3, note="HIDDEN-COUNT: 2 counts x 2 mass cases x 6 datasets + 2 running tests; WHEEL-RATIO 3 ratios x 3 datasets; GHOST-PASS 3 cluster bounds + LZ + plasma check; RECIPROCAL 3 splits"),
           dark_gears_context=dict(qvac_chi2=[r for r in dg["FITS"]["rows"] if r["key"] == "qvac"][0]["chi2"]))
json.dump(out, open(os.path.join(TR, "hidden_suite.json"), "w"), indent=1, default=float)
# ---- plots
fig, ax = plt.subplots(2, 2, figsize=(13, 10)); a = ax[0, 0]; xs = np.logspace(-1.5, 0, 200)
for lab, g, ls in (("N=8 massless (g'=16)", 16, "-"), ("N=12 massless (g'=24)", 24, "-"), ("N=8 light-massive (24)", 24, "--"), ("N=12 light-massive (36)", 36, "--"), ("SM-like mirror (10.75)", 10.75, ":")): a.loglog(xs, g / 1.75 * xs**4, ls, label=lab)
for n, c in (("Planck 2018 TT,TE,EE+lowE (PDG)", "tab:gray"), ("ACT DR6 P-ACT-LB", "tab:red"), ("BBN only (Yp + D/H), PDG 2025", "tab:green")): a.axhline(LIM[n], color=c, lw=1, label="95%% %s: %.3g" % (n, LIM[n]))
a.axhline(1.0, color="k", lw=0.6); a.set_xlabel("T'/T"); a.set_ylabel("Delta Neff"); a.set_title("HIDDEN-COUNT: Delta Neff vs T'/T (decoupled hidden sector)"); a.legend(fontsize=6); a.set_ylim(1e-4, 1e2)
a = ax[0, 1]; names = [("N=8 massless", 16), ("N=12 massless", 24), ("N=8 light-massive", 24), ("N=12 light-massive", 36), ("SM-like mirror", 10.75)]; w = 0.25
for k, (n, c) in enumerate((("Planck 2018 TT,TE,EE+lowE (PDG)", "tab:gray"), ("ACT DR6 P-ACT-LB", "tab:red"), ("BBN only (Yp + D/H), PDG 2025", "tab:green"))): a.bar(np.arange(5) + (k - 1) * w, [x_of(LIM[n], g) for _, g in names], w, color=c, label=n)
a.set_xticks(range(5)); a.set_xticklabels([n for n, _ in names], rotation=20, fontsize=7); a.set_ylabel("max T'/T (95%)"); a.set_title("Maximum T'/T by dataset and content"); a.legend(fontsize=6)
for k, (nm, r, b) in enumerate((("SM", rS, bSM), ("MSSM", rM, bMSSM))):
    a = ax[1, k]
    for i, c in enumerate(("tab:blue", "tab:orange", "tab:green")): a.semilogx(mu, r[i], c, label=("alpha1^-1 (GUT norm.)", "alpha2^-1", "alpha3^-1")[i])
    a.set_xlabel("mu (GeV)"); a.set_ylabel("alpha_i^-1"); a.set_title("1-loop running: %s (mainstream-hypothesis: 'chokepoint' = unification scale; SU(5): 24 = 12 SM + 12 X,Y)" % nm, fontsize=8)
    if nm == "MSSM": a.axvline(mG, color="k", ls=":", lw=0.8)
    a.legend(fontsize=7); a.set_ylim(0, 70)
fig.suptitle("HIDDEN-COUNT (HYPOTHESIS; the idea) - DRAFT, "); fig.tight_layout(); fig.savefig(os.path.join(PUB, "HIDDEN-COUNT-.png"), dpi=110); plt.close(fig)
fig, ax = plt.subplots(1, 3, figsize=(17, 5.2)); a = ax[0]; xs = np.logspace(-2, 0.3, 200)
for Rv, lab, c in ((3.0, "3:1 (75/25)", "tab:blue"), (0.85 / 0.15, "85/15", "tab:orange"), (R, "Planck %.2f:1 (84.3/15.7)" % R, "tab:green")): a.loglog(xs, Rv / xs**3, c, label=lab)
for n, c in (("Planck 2018 TT,TE,EE+lowE (PDG)", "tab:gray"), ("ACT DR6 P-ACT-LB", "tab:red"), ("BBN only (Yp + D/H), PDG 2025", "tab:green")): a.axvline(XM[n], color=c, ls="--", lw=1, label="x_max (full mirror) %s: %.2f" % (n.split(" ")[0] + " " + n.split(" ")[1], XM[n]))
a.axvline(1, color="k", lw=0.6); a.set_xlabel("T'/T"); a.set_ylabel("required eta'/eta"); a.set_title("WHEEL-RATIO / RECIPROCAL-VIEW"); a.legend(fontsize=6)
a = ax[1]; vs = np.linspace(400, 4500, 100); a.semilogy(vs, [sig_over_m(v) for v in vs], label="mirror plasma Rutherford sigma_T/m (lnL = 20)")
for y, lab in ((1.25, "Randall 2008 drag 1.25"), (0.47, "Harvey 2015 0.47"), (2.0, "revised ~2")): a.axhline(y, ls="--", lw=1, label=lab)
a.set_xlabel("collision velocity (km/s)"); a.set_ylabel("sigma/m (cm^2/g)"); a.set_title("GHOST-PASS: cluster-merger bounds"); a.legend(fontsize=6)
a = ax[2]; ms = np.logspace(-0.5, 2.5, 100); a.axvspan(9, 400, color="tab:red", alpha=0.15, label="LZ range (m >= 9 GeV)")
a.plot([40], [2.2e-48], "r*", ms=12, label="LZ 90% SI 2.2e-48 cm^2 @ 40 GeV (verified)")
for mname, mv in (("H'", 0.938), ("the owner'", 3.73), ("Fe'", 52.1)): a.axvline(mv, ls=":", lw=1); a.text(mv, 1e-47, mname, fontsize=8)
a.set_xscale("log"); a.set_yscale("log"); a.set_ylim(1e-50, 1e-44); a.set_xlim(0.3, 300); a.set_xlabel("mirror-particle mass (GeV)"); a.set_ylabel("SI cross section (cm^2)"); a.set_title("GHOST-PASS: LZ covers only m >= 9 GeV (verified point only)"); a.legend(fontsize=6)
fig.suptitle("WHEEL-RATIO / RECIPROCAL-VIEW / GHOST-PASS (HYPOTHESIS) - DRAFT, "); fig.tight_layout(); fig.savefig(os.path.join(PUB, "WHEEL-RECIPROCAL-GHOST-.png"), dpi=110); plt.close(fig)
print("LIMU", LIMU); print(json.dumps(dict(LIM=LIM, bcv=bcv, count={k: v["N_massless_at_x1"] for k, v in count.items()}, floor_per_dof=floor_x4 / 1.75, cr=cr, spr=spr, R=R, sR=sR, f=f, sf=sf, fm=fm, rows=rows, SOM=SOM, XM=XM), default=float, indent=0)[:6000])
for c in list(CASES)[:12]: print(c, {k.split(" ")[0] + k.split(" ")[1]: round(v, 3) for k, v in xmax[c].items()})
