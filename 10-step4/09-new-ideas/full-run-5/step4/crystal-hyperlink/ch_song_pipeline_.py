#!/usr/bin/env python3
"""Public universal-song pipeline for . New files only. Tesla (B) stays swept.
No earthquake-machine text in public files. the numbers only: no dates or origins.
"""
import csv, json, math, os, sys, wave, struct, subprocess
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path("/workspace/legal/09-new-ideas/full-run-/step4/crystal-hyperlink-")
sys.path.insert(0, str(ROOT))
import ch_compose_equation_t4460u as C
import ch_note_pool_equation_t4460u as NP

CREDIT = C.CREDIT
PRIVACY = C.PRIVACY
PUB = C.PUB
the = C.HIS_NUMBERS
PHI = C.PHI
SR, DUR, FADE, PEAK_DBFS = C.SR, C.DUR, C.FADE, C.PEAK_DBFS
C_LIGHT, H_PLANCK, YR = C.C_LIGHT, C.H_PLANCK, C.YR
WIEN = C.WIEN_NU_OVER_T

NU_MAX = 0.00309
PING_N9 = NU_MAX * (2 ** 9)
PING_N8 = NU_MAX * (2 ** 8)
HEART_LO, HEART_HI = 1.00, 1.667

# NIST-class air wavelengths (nm) for the filter bank
LINES_NM = {
    "H-beta": 486.13,
    "H-alpha": 656.28,
    "[O III] 500.7": 500.7,
    "[N II] 658.4": 658.4,
    "[S II] 671.6": 671.6,
    "[S II] 673.1": 673.1,
}
# M42 relative intensities (see ingest notes)
# Weilbacher et al. 2015 A&A MUSE table vs H-beta, plus Sanchez et al. 2007 [N II]/H-alpha.
M42_REL_HB = {
    "H-beta": 1.0,
    "H-alpha": 3.358,
    "[O III] 500.7": 2.813,
    "[N II] 658.4": 0.19 * 3.358,
    "[S II] 671.6": 0.057,
    "[S II] 673.1": 0.071,
}
N_E_M42 = 2019.0  # cm^-3, Sanchez et al. 2007 preferred [N II] integrated value
F_P0 = 8.98e3     # Hz * sqrt(n_e/cm^-3), NRL-formulary class

def lam_to_hz(nm):
    return C_LIGHT / (nm * 1e-9)

def extra_rows:
    # percussion lock
    NP.add("PERCUSSION", "solar nu_max x 2^9 ping tempo", "percussion/solar-heart",
           "Solar p-mode envelope peak is published near 3.1 mHz (Leighton, Noyes and Simon 1962; GONG/BiSON/VIRGO). This row uses 3.09 mHz so x2^9 = 1.58208 Hz (about 94.92 bpm), inside the public typical resting-heart-rate range 1.00-1.667 Hz (60-100 bpm). Rhythm values in Hz only. No personal data, no health use, no health claims.",
           0.00309, "Hz", PING_N9, "f=0.00309*2^9", sign="+",
           notes="locks the dense-capsule ping train; EYE-centered")
    NP.add("PERCUSSION", "solar nu_max x 2^8 ping tempo (sweep)", "percussion/solar-heart",
           "Same 3.09 mHz, x2^8=0.79104 Hz, a swept tempo beside 2^9.",
           0.00309, "Hz", PING_N8, "f=0.00309*2^8", sign="+")
    NP.add("PERCUSSION", "public typical resting-heart-rate range", "percussion/rhythm-range",
           "Public typical resting range 60-100 bpm = 1.00-1.667 Hz. Rhythm values in Hz only. No personal data, no health use or claims. The locked 1.58208 Hz ping sits in this range.",
           None, "Hz range", None, "range", notes="sweep")
    NP.add("FREQUENCY", "solar synodic rotation ~27 d slow envelope", "large/sun",
           "Carrington-class synodic rotation ~27.3 d. Horizons also has sidereal 25.38 d. A 60 s track cannot play 27 days: time-scaled audition envelope (27 s), labeled time-scaled, not octave-mapped.",
           27.3, "day", 1.0/(27.3*86400), "f=1/(27.3 d)")
    NP.add("FREQUENCY", "Schwabe ~11 yr slow envelope", "large/sun",
           "About 11 years, not a single exact period. Time-scaled in audio if used, labeled as such.",
           11.0, "year", 1.0/(11*YR), "f=1/(11 yr)")
    # Tesla coil / rotating field
    NP.add("FREQUENCY", "Tesla-coil coupled-LC split (k swept)", "tesla/coil",
           "Identical coupled LC pair: omega_pm = omega0/sqrt(1+/-k). k is swept, not invented. Public circuit math, not a high-voltage how-to. Audio: singing-coil voice only (interrupter AM), a public musical precedent.",
           None, "k (SWEEP)", None, "omega_pm/omega0=1/sqrt(1+/-k)")
    NP.add("MAGNET", "polyphase rotating field (1888), CW/CCW, tesla swept", "tesla/magnet-spin",
           "Tesla 1888 polyphase AC rotating field (US 381968 / 382280 class) as a MAGNET arm in sync with the SPIN corkscrew. Tesla (the unit) stays swept. Reverse rotation = phase-order swap. A helical staircase needs axial offset and/or phase lag; co-located counter-rotating fields sum to a linear oscillation.",
           None, "T (SWEEP)", None, "direction and phase only")
    NP.add("ACOUSTIC", "harmonica hole array across the broad dent", "harmonica",
           "Linear/arc foci across the broad dent. Hole counts swept: 10 (diatonic) plus the 3,7,9,13. Blow=positive/even, draw=negative/inverse/odd, Richter-style pairs on pool notes. Each hole n*f0, n swept. " + PRIVACY,
           10, "holes", None, "array")
    # optional-added
    NP.add("FREQUENCY", "optional-added canon golden-ratio time offset", "optional-added/canon",
           "optional-added. Time-shifted, transposed copies including a T/phi offset, vs shuffled-entry controls.",
           PHI, "phi", None, "time offset T/phi", notes="optional-added")
    NP.add("FREQUENCY", "optional-added just vs 12-TET vs Pythagorean", "optional-added/tuning",
           "optional-added. Exact small-integer ratios, 12-TET, and Pythagorean. Comma/beat errors computed; tuning with best focal gain against controls is used, labeled honestly.",
           None, "n/a", None, "comparison", notes="optional-added")
    # BIG-SMALL (sourced small-side hum)
    # H Lyman-alpha 121.567 nm, H-alpha already in LINES
    ly_a = C_LIGHT / 121.567e-9
    NP.add("FREQUENCY", "H Lyman-alpha (NIST-class)", "small/atomic",
           "Hydrogen Lyman-alpha, air/vac standard near 121.567 nm. f=c/lambda. NIST ASD class. Octave-mapped for the song.",
           121.567, "nm", ly_a, "f=c/lambda", sign="+")
    NP.add("FREQUENCY", "H Balmer-alpha / H-alpha (NIST-class)", "small/atomic",
           "H-alpha 656.28 nm. f=c/lambda. Also a CLOUD-FILTER / nebula line.",
           656.28, "nm", lam_to_hz(656.28), "f=c/lambda", sign="+")
    NP.add("FREQUENCY", "H Balmer-beta / H-beta (NIST-class)", "small/atomic",
           "H-beta 486.13 nm. f=c/lambda.",
           486.13, "nm", lam_to_hz(486.13), "f=c/lambda", sign="+")
    NP.add("FREQUENCY", "Cs-133 hyperfine clock", "small/atomic",
           "The SI second is defined by 9,192,631,770 Hz of the Cs-133 unperturbed ground-state hyperfine transition.",
           9192631770, "Hz", 9192631770.0, "defined SI frequency", sign="+")
    # electron Compton from CODATA masses
    m_e = 9.1093837139e-31  # CODATA 2022
    f_comp = (m_e * C_LIGHT**2) / H_PLANCK
    NP.add("WEIGHT", "electron Compton frequency", "small/particle",
           "f=m_e c^2/h with m_e CODATA 2022, c and h exact SI. Derived, not a spectral line.",
           m_e, "kg", f_comp, "f=m c^2/h", sign="+")
    # water IR, gas-phase Shimanouchi/HITRAN class
    for name, cm in [("H2O bend nu2", 1595.0), ("H2O sym stretch nu1", 3657.0), ("H2O asym stretch nu3", 3756.0)]:
        hz = cm * 100.0 * C_LIGHT  # cm^-1 * (100 cm/m) * c = Hz?  wait: 1 cm^-1 = 29.9792458 GHz, i.e. c in cm/s
        # f (Hz) = cm^-1 * c_cm_s = cm * 2.99792458e10
        hz = cm * 2.99792458e10
        NP.add("FREQUENCY", name + " (gas-phase)", "small/molecular",
               "Gas-phase H2O fundamentals, Shimanouchi / HITRAN class, in wavenumbers. Liquid bands are shifted; this is the gas-phase citation. f = tilde_nu * c.",
               cm, "cm^-1", hz, "f=(cm^-1)*c", sign="+")
    # quartz Raman A1 ~464-466 cm^-1
    qcm = 464.0
    NP.add("FREQUENCY", "quartz A1 Raman/IR near 464 cm^-1", "small/lattice",
           "Alpha-quartz A1 mode near 464-466 cm^-1 (published Raman). 464 cm^-1 is used, not a new measurement. Stone phonon, octave-mapped.",
           qcm, "cm^-1", qcm*2.99792458e10, "f=(cm^-1)*c", sign="+")
    # 208Pb-class GDR ~13.6 MeV as a cited typical heavy-nucleus figure; label typical/published, not invented for a private sample
    E_mev = 13.6
    echg = 1.602176634e-19
    f_gdr = (E_mev * 1e6 * echg) / H_PLANCK
    NP.add("FREQUENCY", "nuclear GDR bookkeeping frequency (~13.6 MeV heavy-nucleus class)", "small/nucleus",
           "Giant dipole resonance energies for heavy nuclei are published near 13-15 MeV (Berman & Fultz class / 208Pb-class compilations). 13.6 MeV is used as a published-class figure, not a new measurement, converted by f=E/h. Not a construction recipe.",
           E_mev, "MeV", f_gdr, "f=E/h", notes="public fact only")
    NP.add("PERCUSSION", "nuclear magic-number accent pattern", "small/nucleus",
           "Shell magic numbers 2, 8, 20, 28, 50, 82, 126 used only as an accent pattern in the percussion, not as invented frequencies.",
           None, "count pattern", None, "accents on those hit indices")
    # CLOUD / NEBULA
    for name, nm in LINES_NM.items:
        NP.add("FREQUENCY", "nebula/cloud line %s" % name, "cloud-filter/nebula",
               "Wavelength from the standard optical/NIST-class air value. f=c/lambda. Used as a filter-bank centre (emission=peak, absorption=notch) and as a nebula voice. M42 (Orion) relative amplitudes from Weilbacher et al., A&A 582, A114 (2015) MUSE table and Sanchez et al., A&A 465, 207 (2007) for [N II] 6583/H-alpha=0.19 on the integrated nebula.",
               nm, "nm", lam_to_hz(nm), "f=c/lambda", notes="line ratio weight %s" % M42_REL_HB.get(name, ""))
    fp = F_P0 * math.sqrt(N_E_M42)
    NP.add("FREQUENCY", "HII plasma frequency at M42 integrated n_e", "cloud-filter/plasma",
           "f_p ≈ 8.98 kHz * sqrt(n_e/cm^-3) (NRL Plasma Formulary class). n_e=2019 cm^-3 is the Sanchez et al. 2007 A&A 465, 207 preferred integrated [N II] value for the Orion mosaic (their [O III] path was 2104 cm^-3). Density varies across the nebula; this is that published integrated figure, not a universal constant. Octave-mapped as a low buzz/drone.",
           N_E_M42, "cm^-3", fp, "f_p=8.98e3*sqrt(n_e)", sign="+")
    NP.add("FREQUENCY", "Alfven swell (period swept; B unsourced)", "cloud-filter/plasma",
           "Alfven speed depends on B and density. The magnetic field in tesla stays swept, so no invented Alfven frequency is committed. In the audio this is a slow swell envelope (period swept / time-scaled), labeled as such.",
           None, "T and k (SWEEP)", None, "slow swell, not a fake tone")
    NP.add("FREQUENCY", "H2O IR absorption + Mie droplet timbre", "cloud-filter/water",
           "Water as a timbre filter: IR absorption bands (fundamentals already in the pool) plus droplet Mie scattering. Droplet radius is not a single sourced number and is swept over published fog/cloud ranges (order 1-10 um, literature class). Schematic filter, not a full Mie series.",
           None, "um (SWEEP)", None, "timbre filter")
    # the already added by C.ingest_his_numbers


def write_pool:
    path = PUB / "NOTE-POOL.csv"
    fields = ["section","name","scale","source","exact_value","exact_unit","derived_Hz",
              "derivation","octave_k","audible_Hz","parity","sign","notes","score_z","lee_survivor"]
    order = ["WEIGHT","FREQUENCY","TEMPERATURE","ACOUSTIC","ANTI/NEGATIVE","STONE","WATER",
             "PERCUSSION","LIGHT","MAGNET"]
    rows = list(NP.POOL)
    def key(r):
        sec = r.get("section","")
        try: i = order.index(sec)
        except ValueError: i = 99
        return (i, sec, str(r.get("name","")))
    rows.sort(key=key)
    if path.exists:
        return path, len(rows)  # resume: do not overwrite
    fd = os.open(str(path), os.O_WRONLY|os.O_CREAT|os.O_EXCL, 0o600)
    with os.fdopen(fd, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader
        for r in rows:
            w.writerow({k: ("" if r.get(k) is None else r.get(k,"")) for k in fields})
    os.chmod(path, 0o600)
    return path, len(rows)

def write_skipped:
    return C.wj(PUB / "SKIPPED-CATALOGS-.json",
                dict(what="Catalogs and series not fully ingested. Invent no missing values.",
                     credit=CREDIT, skipped=NP.SKIPPED, privacy=PRIVACY))
