#!/usr/bin/env python3
"""JITTER-GRID () - the project layout. LABEL: FRINGE motivation (QUANTUM-FISSION / foam), standard interferometer physics in the twin.
Layout (project): a side-by-side pair, a facing pair, staggered units, plus 1-3 beams crossing the first four down the middle at slight angles; mixed wavelengths
including a different-colour/'dark' IR laser; plus a shielded third channel.
Citations VERIFIED this run: Chou et al. 2016 PRL 117, 111102 and Chou et al. 2017 CQG 34, 165005 (Holometer, colinear arms: SHEAR-symmetry correlations);
CORRECTION to the steer: the BENT-ARM configuration is Richardson et al. 2021 PRL 126, 241301 ('Interferometric constraints on spacelike coherent rotational
fluctuations'): one arm of each 38.9 m Michelson bent by 90 deg near its midpoint, converting rotations about the plane normal into first-order DARM; 1.1-20 MHz cross-correlation.
Verlinde & Zurek 2019/2021 PLB 822, 136663 (transverse-correlated, longitudinally accumulating fluctuations; toy Michelson).
MODEL (linear, exact light-travel timing): every mirror is displaced by delta r = h(t) E r (E: rotation about z, isotropic stretch, + shear, x shear; r from the
grid origin); a round-trip beam's length change is sum_k u_k.(delta r_end(t_end) - delta r_start(t_start)) over its segments. DARM = L_x - L_y.
All lengths/frequencies are CHOSEN bench values; nothing here is a measurement."""
import numpy as np, json, os
HERE = os.path.dirname(os.path.abspath(__file__)); rng = np.random.default_rng(446122); R = {}
c = 2.99792458e8
E = dict(rotation=np.array([[0, -1, 0], [1, 0, 0], [0, 0, 0]], float), stretch=np.eye(3) * np.array([1, 1, 0]), shear_plus=np.diag([1.0, -1.0, 0.0]),
         shear_cross=np.array([[0, 1, 0], [1, 0, 0], [0, 0, 0]], float))
MODES = ["rotation", "rotation_local", "stretch", "shear_plus", "shear_cross"]
def rot(psi): cs, sn = np.cos(psi), np.sin(psi); return np.array([[cs, -sn, 0], [sn, cs, 0], [0, 0, 1]])
def arm(points):
    """round trip along the polyline points (first point = beamsplitter); returns list of (u, r_start, t_start, r_end, t_end)"""
    pts = [np.asarray(p, float) for p in points]; path = pts + pts[-2::-1]; segs = []; t = 0.0
    for a, b in zip(path[:-1], path[1:]):
        Ls = np.linalg.norm(b - a); u = (b - a) / Ls; segs.append((u, a, t, b, t + Ls / c)); t += Ls / c
    return segs
def instrument(origin, psi, L, kind="michelson", tilt=0.0):
    Rm = rot(psi); o = np.asarray(origin, float)
    def P(v): return o + Rm @ np.asarray(v, float)
    zt = np.tan(tilt)
    if kind == "michelson": xa = [P([0, 0, 0]), P([L, 0, L * zt])]; ya = [P([0, 0, 0]), P([0, L, 0])]
    elif kind == "bent":     xa = [P([0, 0, 0]), P([L / 2, 0, 0]), P([L / 2, L / 2, 0])]; ya = [P([0, 0, 0]), P([0, L, 0])]   # Richardson-2021-style: one arm bent 90 deg at midpoint
    elif kind == "bent_mirror": xa = [P([0, 0, 0]), P([L / 2, 0, 0]), P([L / 2, -L / 2, 0])]; ya = [P([0, 0, 0]), P([0, L, 0])]
    elif kind == "single":   xa = [P([0, 0, 0]), P([L, 0, L * zt])]; ya = None                                              # single crossing beam vs a short reference
    return dict(x=arm(xa), y=(arm(ya) if ya else None), o=o)
def terms(ins, mode):
    """list of (coefficient, position, time) so that DARM = sum coeff * h(position, time); 'rotation_local' rotates about each instrument's own beamsplitter"""
    out = []
    if mode == "rotation_local":
        o = ins["o"]
        for sgn, key in ((1, "x"), (-1, "y")):
            if ins[key] is None: continue
            for u, ra, ta, rb, tb in ins[key]:
                out.append((sgn * u @ (E["rotation"] @ (rb - o)), rb, tb)); out.append((-sgn * u @ (E["rotation"] @ (ra - o)), ra, ta))
        return out
    for sgn, key in ((1, "x"), (-1, "y")):
        if ins[key] is None: continue
        for u, ra, ta, rb, tb in ins[key]:
            out.append((sgn * u @ (E[mode] @ rb), rb, tb)); out.append((-sgn * u @ (E[mode] @ ra), ra, ta))
    return out
def cross(i1, i2, mode, f, lc=np.inf):
    w = 2 * np.pi * f; T1 = terms(i1, mode); T2 = terms(i2, mode); s = 0j
    for a, ra, ta in T1:
        for b, rb, tb in T2:
            Cf = 1.0 if not np.isfinite(lc) else np.exp(-np.sum((ra - rb) ** 2) / lc**2)
            s += a * b * np.exp(1j * w * (ta - tb)) * Cf
    return s
def auto(i, mode, f): return cross(i, i, mode, f).real
L = 1.0; d = 0.10                        # CHOSEN bench: 1 m arms, 10 cm spacing
GEOM = {"A ref (Michelson, +x/+y)": instrument([0, 0, 0], 0, L), "B side-by-side": instrument([0, -d, 0], 0, L), "C facing (rotated 180 deg)": instrument([L + d, L + d, 0], np.pi, L),
        "D staggered (offset L/2)": instrument([L / 2, -2 * d, 0], 0, L), "E 45-deg rotated": instrument([0, -3 * d, 0], np.pi / 4, L),
        "F bent arm (rotation-sensitive)": instrument([0, -4 * d, 0], 0, L, "bent"), "G bent arm, mirror image": instrument([0, -5 * d, 0], 0, L, "bent_mirror"),
        "X1 crossing beam +2 deg": instrument([-0.1, L / 2, 0], np.radians(-2), 1.2, "single"), "X2 crossing beam -2 deg, tilted 1 deg": instrument([-0.1, L / 2 + 0.02, 0], np.radians(2), 1.2, "single", tilt=np.radians(1))}
fr = [1e5, 1e6, 1e7, 5e7]                # Hz; light crossing c/2L = 150 MHz for L = 1 m
tab = []
for name, ins in GEOM.items():
    row = dict(geometry=name)
    for mode in MODES:
        row[mode] = [float(np.sqrt(max(auto(ins, mode, f), 0))) for f in fr]
    tab.append(row)
R["SINGLE_INSTRUMENT_RESPONSE_m_per_unit_jitter"] = dict(freqs_Hz=fr, rows=tab, reading="Straight Michelsons: zero response to rotation (mirror moves transverse to the beam) and to isotropic stretch (common to both arms; DARM cancels) at all orders here; full response to shear. Bent arm: rotation response appears and grows with frequency (light-travel effect), as Richardson et al. 2021 used at MHz. The crossing single beams respond to stretch (no arm cancellation) and, being single-arm, also to laser/frequency noise in practice.")
# pairwise cross-correlation coefficients (coherent field) at 10 MHz
names = list(GEOM); pairs = []
for i in range(len(names)):
    for j in range(i + 1, len(names)):
        row = dict(pair=[names[i], names[j]])
        for mode in MODES:
            a1 = auto(GEOM[names[i]], mode, 1e7); a2 = auto(GEOM[names[j]], mode, 1e7); cc = cross(GEOM[names[i]], GEOM[names[j]], mode, 1e7)
            row[mode] = None if a1 * a2 <= 1e-30 else float(cc.real / np.sqrt(a1 * a2)); row[mode + "_cross_m2"] = float(cc.real)
        pairs.append(row)
R["PAIR_CORRELATIONS_coherent_10MHz"] = pairs
# bench Hellings-Downs analog: correlation vs relative rotation psi between two co-centred Michelsons, strain with random polarisation
psis = np.radians(np.arange(0, 181, 15)); hd = []
for p in psis:
    i1 = instrument([0, 0, 0], 0, L); i2 = instrument([0, 0, 0], p, L); num = 0; den1 = 0; den2 = 0
    for pol in np.linspace(0, np.pi, 12, endpoint=False):     # average over polarisation angle of a + shear rotated by pol
        Ep = rot(pol) @ E["shear_plus"] @ rot(pol).T; E["_tmp"] = Ep
        a1 = auto(i1, "_tmp", 1e5); a2 = auto(i2, "_tmp", 1e5); cc = cross(i1, i2, "_tmp", 1e5).real; num += cc; den1 += a1; den2 += a2
    hd.append(dict(psi_deg=float(np.degrees(p)), corr=float(num / np.sqrt(den1 * den2))))
E.pop("_tmp")
R["BENCH_HELLINGS_DOWNS_ANALOG"] = dict(rows=hd, derivation="For a planar strain with random polarisation the DARM correlation of two co-located Michelsons rotated by psi is cos(2 psi) (quadrupole pattern; numerically reproduced here). Rotation-type jitter gives correlation +1 for same-handed bent arms and -1 for mirror-image bent arms, independent of psi; isotropic stretch gives zero DARM. So the PATTERN (cos 2psi vs constant vs handedness flip) separates shear, rotation and stretch, the bench analogue of the Hellings-Downs angular signature.",
    handedness_check=[p for p in pairs if p["pair"] == ["F bent arm (rotation-sensitive)", "G bent arm, mirror image"]])
# decorrelation with separation for a finite correlation length (chosen lc values)
dec = []
for lc in (0.05, 0.3, 3.0):
    for sep in (0.05, 0.2, 1.0):
        i1 = instrument([0, 0, 0], 0, L); i2 = instrument([0, -sep, 0], 0, L)
        a = auto(i1, "shear_plus", 1e5); cc = cross(i1, i2, "shear_plus", 1e5, lc).real
        dec.append(dict(lc_m=lc, sep_m=sep, corr=float(cc / a)))
R["SEPARATION_DECORRELATION_shear"] = dict(rows=dec, note="field correlation exp(-|dr|^2/lc^2), CHOSEN lc; a facing/staggered/side-by-side set at several separations measures lc if any common signal exists")
# colour-independence and shielded third channel twin
n = 200000; foam = rng.normal(size=n) * 0.03; temp = np.cumsum(rng.normal(size=n)) * 1e-3; temp -= np.convolve(temp, np.ones(501) / 501, mode="same")
k532, k1550 = 1.0, 0.55                  # CHOSEN relative thermo-optic coefficients (illustrative, not material data)
pick = rng.normal(size=n) * 0.03
SH = 0.2
ch532 = foam + k532 * temp + pick + SH * rng.normal(size=n); ch1550 = foam + k1550 * temp + pick + SH * rng.normal(size=n); shield = pick + SH * rng.normal(size=n)   # shielded: optics dark, electronics shared
def reg(y, X):
    X = np.column_stack(X); b, *_ = np.linalg.lstsq(X, y, rcond=None); return y - X @ b, b
res532, b1 = reg(ch532, [shield]); res1550, b2 = reg(ch1550, [shield])
cc_raw = float(np.mean(ch532 * ch1550)); C13 = float(np.mean(ch532 * shield)); C23 = float(np.mean(ch1550 * shield))
cc_clean = float(cc_raw - np.sign(C13 * C23) * np.sqrt(abs(C13 * C23)))   # three-channel estimator; assumes equal pickup coupling, set in practice by an injected calibration tone (plain regression on a noisy reference under-subtracts)
dlt = ch532 - ch1550                     # geometric (colour-independent) part cancels in the colour difference; dispersive part survives
R["COLOUR_AND_SHIELD_TWIN"] = dict(chosen=dict(foam_rms=0.03, pickup_rms=0.03, shot_rms=SH, temp_var=float(np.var(temp)), thermo_optic_ratio_1550_over_532=k1550), cross_raw=cc_raw, cross_after_shield_regression=cc_clean, true_foam_var=float(np.var(foam)),
    colour_difference_corr_with_temp=float(np.corrcoef(dlt, temp)[0, 1]), reading="The shielded (dark-optics, shared-electronics) channel removes common electronic pickup from the cross-spectrum; the 532-1550 colour difference contains only chromatic (instrumental) path noise, so a signal present in both colours with equal displacement and absent from the colour difference and the shielded channel is the foam-like candidate. Necessary, not sufficient.")
R["GEOMETRY_RANKING"] = dict(shear="co-located parallel Michelsons (A,B) or 90-deg-rotated pairs for the sign flip; cos(2 psi) pattern from E", rotation="bent-arm pairs (F) with a mirror-image twin (G) for the handedness flip; straight arms are blind", stretch="single crossing beams (X1, X2) or unequal-arm designs (Michelson DARM cancels stretch)",
    note="Rank by the coherent cross-response per unit single-instrument noise in the tables above; with equal bench noise the ranking is the |cross| ordering. Bench L = 1 m sits far below Holometer reach (QUANTUM-FISSION sensitivity table).")
R["ROTATION_NOTE"] = "'rotation' = one rigid rotation of the whole grid about the grid origin (an offset instrument then also sees a translation, which couples at high frequency through light travel time); 'rotation_local' = rotation about each instrument's own beamsplitter, the Holometer/Richardson-2021 picture. Straight Michelsons are blind to rotation_local; bent arms are not; the mirror-image bent arm flips sign."
R["look_elsewhere_trials"] = dict(pairs=len(pairs), modes=len(MODES), freq_bands_EST=2000, total=len(pairs) * len(MODES), note="frequency bands shared with QUANTUM-FISSION's 2000 EST; pairs x modes added here")
json.dump(R, open(os.path.join(HERE, "twin-results", "jitter_grid.json"), "w"), indent=1, default=float)
for r in tab: print(r["geometry"], {m: ["%.2g" % v for v in r[m]] for m in MODES})
print([ (h["psi_deg"], round(h["corr"], 3)) for h in hd]); print(R["BENCH_HELLINGS_DOWNS_ANALOG"]["handedness_check"]); print(dec); print(R["COLOUR_AND_SHIELD_TWIN"])
