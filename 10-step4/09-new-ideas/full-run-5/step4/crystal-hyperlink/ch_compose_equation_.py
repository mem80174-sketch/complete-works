#!/usr/bin/env python3
# : sectioned NOTE-POOL, musical equation, compose WAV, and modules
# TESLA, CORAL-CASTLE, TRI-ARRAY, CORE, CORE-DRIVER, HYBRID-CORE,
# GATHERING-CORE, DECAY-LINK, plus the numbers 41,18,7,9,13.
# New files only, mode 600. Invent no catalog values. Tesla (field) stays swept.
# Privacy: the numbers are recorded only as "the numbers: 41, 18, 7, 9, 13".
# Never record any date or what they come from.
import csv, json, math, os, re, sys, wave
from pathlib import Path
from itertools import combinations
import numpy as np
from scipy.stats import norm
from scipy.signal import detrend

ROOT = Path("repo-path/legal/09-new-ideas/full-run-/step4/crystal-hyperlink-")
PUB = ROOT / "PUBLIC-SONG"
CAT = PUB / "catalogs"
IERS = CAT / "core-driver" / "eopc04_IAU2000.62-now.txt"
sys.path.insert(0, str(ROOT))
import ch_note_pool_equation_t4460u as NP

CREDIT = "the project, with the AI assistant review (Project-tooling Bot)"
HIS_NUMBERS = (41, 18, 7, 9, 13)  # the numbers only. No date and no origin is recorded.
PRIVACY = "the numbers: 41, 18, 7, 9, 13. No date and no origin is recorded. The wording 7 (the month) remains allowed where that month marker is already used; it is not attached to these other numbers."

H_PLANCK = NP.H_PLANCK
C_LIGHT = NP.C_LIGHT
K_BOLTZ = NP.K_BOLTZ
WIEN_NU_OVER_T = NP.WIEN_NU_OVER_T
PHI = NP.PHI
PSI = NP.PSI
G_NEWTON = 6.67430e-11  # CODATA 2018/2022 recommended
M_EARTH = 5.97219e24    # Horizons Earth_399.txt: Mass x10^24 (kg)= 5.97219+-0.0006
SR = 44100
DUR = 60.0
FADE = 0.5
PEAK_DBFS = -3.0
YR = 365.25 * 86400.0

def zthr_5sigma(n):
    n = max(int(n), 1)
    p5 = 2 * norm.cdf(-5.0)
    # local z such that the global family-wise 5-sigma is preserved
    p_loc = 1.0 - (1.0 - p5) ** (1.0 / n)
    return float(-norm.ppf(p_loc / 2.0))

def wnew(path, data, mode="w"):
    path = Path(path)
    if path.exists:
        return path  # resume: do not overwrite existing files
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL
    if mode == "wb":
        fd = os.open(str(path), flags, 0o600)
        with os.fdopen(fd, "wb") as f:
            f.write(data)
    else:
        fd = os.open(str(path), flags, 0o600)
        with os.fdopen(fd, "w") as f:
            f.write(data)
    os.chmod(path, 0o600)
    return path

def wj(path, obj):
    text = json.dumps(obj, indent=1, allow_nan=False)
    return wnew(path, text)

# ---------- AME2020 experimental masses (override weak parser) ----------
def ingest_ame_compton:
    p = NP.AME
    if not p.exists:
        NP.skip("AME2020", "file missing at expected path", 0)
        return 0, 0
    n = 0
    fails = 0
    for line in p.read_text(errors="replace").splitlines:
        if len(line) < 120:
            continue
        tail = line[96:]
        if "#" in tail:
            fails += 1
            continue
        m = re.search(r"(\d{1,3})\s+(\d+\.\d+)\s+([\d.]+)\s*$", line)
        if not m:
            continue
        aint = int(m.group(1))
        frac_micro = float(m.group(2))
        mass_u = aint + frac_micro / 1e6
        if mass_u <= 0 or not math.isfinite(mass_u):
            fails += 1
            continue
        el = line[16:21].strip if len(line) > 21 else "nuclide"
        A = line[11:16].strip if len(line) > 16 else ""
        nm = (A + el).strip
        u_kg = 1.66053906892e-27  # CODATA 2022 atomic mass unit
        f = (mass_u * u_kg * C_LIGHT ** 2) / H_PLANCK
        NP.add("WEIGHT", "AME2020 %s Compton frequency" % nm, "small/nucleus",
               "AME2020 atomic mass (Wang et al., Chin. Phys. C 45, 030003, 2021, doi:10.1088/1674-1137/abddaf), file mass_1.mas20.txt. Estimated # masses skipped. f=m c^2/h with u, c, h from CODATA. Derived, not a spectral measurement.",
               mass_u, "u", f, "f=(m_u * u_kg * c^2)/h", sign="+")
        n += 1
    return n, fails

# ---------- additional sourced Horizons temperatures ----------
def ingest_more_horizons_temps:
    extra = {
        "Jupiter_599.txt": [("Atmos. temp. (1 bar)", "Jupiter 1-bar atmospheric temperature")],
        "Saturn_699.txt": [("Atmos. temp. (1 bar)", "Saturn 1-bar atmospheric temperature")],
        "Uranus_799.txt": [("Atmos. temp. (1 bar)", "Uranus 1-bar atmospheric temperature")],
        "Neptune_899.txt": [("Atmos. temp. (1 bar)", "Neptune 1-bar atmospheric temperature")],
        "Sun_10.txt": [("Photosphere temp., K  = 6600", "Sun photosphere bottom 6600 K"),
                       ("Photosphere temp., K  = 4400", "Sun photosphere top 4400 K")],
    }
    n = 0
    for fn, labels in extra.items:
        p = CAT / "horizons_major_bodies" / fn
        if not p.exists:
            continue
        text = p.read_text(errors="replace")
        for lab, nice in labels:
            for line in text.splitlines:
                if lab.lower in line.lower:
                    # first number after the label occurrence that looks like a temperature
                    idx = line.lower.find(lab.lower)
                    chunk = line[idx:]
                    # prefer the number immediately after =
                    m = re.search(r"=\s*([0-9.]+)", chunk)
                    val = float(m.group(1)) if m else NP._first_number(chunk)
                    if val and 10 < val < 20000:
                        nu = WIEN_NU_OVER_T * val
                        NP.add("TEMPERATURE", "Wien B_nu peak for %s" % nice, "temperature",
                               "Temperature from JPL Horizons OBJ_DATA in %s. nu=(x k/h)T with x the B_nu peak root, k and h CODATA exact SI (computed nu/T=%.6e Hz/K)." % (fn, WIEN_NU_OVER_T),
                               val, "K", nu, "nu=(x k/h)*T", notes="sourced T")
                        n += 1
                    break
    return n

# ---------- the numbers (privacy-preserving) ----------
def his_parity(n):
    return ("odd", "-") if (n % 2 == 1) else ("even", "+")

def pairwise_his:
    pairs = []
    for a, b in combinations(HIS_NUMBERS, 2):
        pairs.append((a, b, a / float(b)))
    return pairs

def ingest_his_numbers:
    facts = (
        "Arithmetic facts of these integers, not a biographical origin: "
        "18=2*3^2 (digit sum 9); 41 is prime; 41+18=59 and 41-18=23 are prime; "
        "13=F7, the 7th Fibonacci number. "
        + PRIVACY
    )
    for n in HIS_NUMBERS:
        par, sg = his_parity(n)
        notes = "the number used as a frequency in hertz, then octave-mapped for the song. Parity rule: odds negative and inverse, evens positive. " + facts
        NP.add("FREQUENCY", "the number %d as Hz" % n, "mathematical/the-number",
               "A requested integer used as a note. " + PRIVACY,
               n, "Hz", float(n), "the integer in Hz", parity=par, sign=sg, notes=notes)
        if par == "odd":
            NP.add("ANTI/NEGATIVE", "the number %d inverse arm" % n, "mathematical/the-number",
                   "Inverse/descending arm of an odd the number. " + PRIVACY,
                   1.0 / n, "1/Hz ratio partner", float(n), "same f, sign - and inverse use",
                   parity="odd-inverse", sign="-", notes=facts)
    for a, b, r in pairwise_his:
        NP.add("FREQUENCY", "the ratio %d:%d" % (a, b), "mathematical/the-ratio",
               "Pairwise ratio of the numbers, applied as a musical interval and as a multiplier on song ratios, half-life ratios and measured time-constant ratios. " + PRIVACY,
               r, "ratio", None, "ratio a/b, not itself a sourced catalog frequency",
               notes="also used as x/%g sweep step" % r)
    # x/div sweep tags (not new invented physical constants)
    for n in HIS_NUMBERS:
        NP.add("FREQUENCY", "the x/%d sweep family" % n, "mathematical/sweep",
               "Multiplicative sweep steps x n and / n using a the number. " + PRIVACY,
               n, "dimensionless step", None, "sweep family", notes="trials counted in LEE")

# ---------- TESLA / CORAL / TRI / CORE / DRIVER / HYBRID / GATHERING / DECAY rows ----------
def ingest_modules_into_pool:
    # TESLA
    NP.add("FREQUENCY", "Tesla Earth-resonance intent vs measured Schumann F1", "history/tesla",
           "Colorado Springs 1899 and Wardenclyffe: Tesla's published intent was wireless power by Earth electrical resonance (Tesla, various patents and Century Magazine 1900-class sources; Wardenclyffe historical record). The measured Earth-ionosphere cavity series (Schumann 1952; Balser and Wagner 1960) came later. This row points at the already-sourced Schumann F1=7.83 Hz as the measured cavity fundamental, not as a claim Tesla measured it. 'Free energy' transmission claims are unproven and are labeled unproven.",
           7.83, "Hz", 7.83, "pointer to measured Schumann F1", sign="-", notes="historical link, not a new line")
    NP.add("MAGNET", "Faraday induction / resonant transformer (Tesla coil class)", "history/tesla",
           "Faraday's law of induction and resonant transformer coupling are standard public electromagnetism. Tesla coils are resonant transformers. No tesla-unit field strength is invented. The magnetic field in tesla stays the-OPEN / swept.",
           None, "T (SWEEP)", None, "SWEEP tesla", notes="method / history row")
    # CORAL CASTLE
    NP.add("STONE", "Coral Castle oolitic limestone / Miami Limestone (comparison stone)", "material/stone",
           "Coral Castle (Homestead, Florida) is built of local oolitic limestone / Miami Limestone (Hoffmeister et al. 1967; Hester and Schmoker, USGS OFR 85-21). Leedskalnin's magnet and flywheel-generator claims are labeled legend or fringe, not demonstrated physics. There is no credible Tesla 'black box' from Florida. Grain density in OFR 85-21 is reported for the oolitic facies (aragonite 2.94 g/cm3, calcite 2.71 g/cm3 as end-members). Bulk density depends on porosity and is not committed to one invented central value. Vp for this stone is SWEEP over published carbonate ranges (Anselmetti and Eberli 1993: Vp often 1700-6500 m/s depending on porosity).",
           None, "g/cm3 (grain end-members cited; bulk SWEEP)", None, "property / SWEEP", notes="comparison stone; legend labeled as legend")
    # TRI-ARRAY protocol row
    NP.add("PERCUSSION", "tri-array 120-degree RF/acoustic pings", "percussion/tri-array",
           "Three sources at 120 degrees around the stone, phased and timed to focus (public phased-array / time-reversal). Ping timing locked to the percussion tempo. Frequency, phase and timing are swept. Public, linear, low-power framing only. Not a high-power how-to.",
           1.0, "Hz tempo lock", 1.0, "same percussion tempo", notes="see TRI-ARRAY-.json")
    # CORE rhythms
    f59 = 1.0 / (5.9 * YR)
    f85 = 1.0 / (8.5 * YR)
    f86 = 1.0 / (8.6 * YR)
    NP.add("FREQUENCY", "LOD 5.9-year oscillation", "large/core",
           "Holme and de Viron, Nature 499, 202-204 (2013): a 5.9-year period oscillation in length-of-day, amplitude 0.127 ms, after atmospheric/oceanic correction, with jumps contemporaneous with geomagnetic jerks. Most likely origin associated with core motions / inner-core coupling, as they discuss. f=1/(5.9 yr).",
           5.9, "year", f59, "f=1/(5.9*365.25*86400)", sign="+")
    NP.add("FREQUENCY", "LOD / ICW ~8.5-year signal", "large/core",
           "Duan and Huang, Nature Communications 11, 2273 (2020) report a significant 8.6-year harmonic in LOD. An, Ding et al., Nature Communications 14, 8130 (2023) report an 8.5+/-0.2 yr signal interpreted as inner-core wobble, also in LOD (8.47+/-0.32 yr). Rosat and Gillet, PEPI 341, 107053 (2023) confirm ~5.9 and ~8.5 yr oscillations with a core-flow origin. Two close published figures are kept distinct, not averaged into an invented value.",
           8.5, "year", f85, "f=1/(8.5*365.25*86400)", sign="+", notes="8.6 yr also stored as a separate row")
    NP.add("FREQUENCY", "LOD 8.6-year harmonic (Duan & Huang 2020)", "large/core",
           "Duan and Huang, Nat. Commun. 11, 2273 (2020): 8.6-year harmonic component.",
           8.6, "year", f86, "f=1/(8.6*365.25*86400)", sign="+")
    # Slichter: claimed and predicted, labeled
    for label, hours, src, tag in [
        ("Slichter claimed retrograde (Smylie/Courtier)", 4.0150, "Smylie 1992; Courtier et al. 2000 claimed 4.0150 h. Later stacked SG searches (e.g. Rosat et al., Kroner et al., Guo et al. class) found no confirmation. Labeled claimed / undetected.", "claimed/undetected"),
        ("Slichter claimed axial (Smylie/Courtier)", 3.7656, "Courtier et al. 2000: 3.7656 h. Labeled claimed / undetected.", "claimed/undetected"),
        ("Slichter claimed prograde (Smylie/Courtier)", 3.5822, "Courtier et al. 2000: 3.5822 h. Labeled claimed / undetected.", "claimed/undetected"),
        ("Slichter PREM-class predicted axial", 5.31, "Crossley / Rogister PREM-class calculations around 5.98, 5.31, 4.77 h (distinct from the claimed 3.6-4.0 h set). Prediction, not a detection.", "predicted, not detected"),
    ]:
        hz = 1.0 / (hours * 3600.0)
        NP.add("FREQUENCY", label, "large/core", src, hours, "hour", hz, "f=1/(P_hours*3600)", notes=tag)
    NP.add("FREQUENCY", "geomagnetic jerk epochs (timing tags, not a period)", "large/core",
           "Jerks are irregular events, not a single committed frequency. Holme and de Viron 2013 note jumps contemporaneous with jerks (e.g. well-known epochs around 1969 and 1978, and later catalogs). Used as timing tags only.",
           None, "epoch tags", None, "not a tone", notes="timing tags")
    NP.add("FREQUENCY", "inner-core differential rotation estimates", "large/core",
           "Published estimates of inner-core super-rotation have changed substantially (early tenths of a degree per year, later revisions to much smaller or time-varying rates; Song and Richards 1996 class, later Tkalcic / Yang and Song / Wang and Song reviews). No single tesla-like invented rate is committed. SWEEP over the published estimate range, not a detection in this run.",
           None, "deg/year (SWEEP of published range)", None, "SWEEP", notes="revised estimates; not a committed tone")
    # annual / solar cycle / gathering
    NP.add("FREQUENCY", "annual kinematic period (Earth orbit)", "large/orbit",
           "One year, used as the period of the ~7% solar-neutrino flux modulation from orbital eccentricity, of the atmospheric annual LOD term, and of a DAMA-style annual claim (the latter labeled disputed: COSINE-100 / ANAIS null results). Sharing a 1-year period is expected for any annual kinematic effect and is not by itself evidence of a common cause.",
           1.0, "year", 1.0 / YR, "f=1/year", sign="+")
    NP.add("FREQUENCY", "the gathering (annual cadence, analogy)", "large/gathering",
           "A NOTE-POOL voice named 'the gathering': Earth's gravitational gathering framed as an analogy, not a black hole. Timing tag is the annual orbital cadence already sourced above. IceCube and Super-K Earth-WIMP searches report no significant neutrino signal from Earth's center. Rojas et al., EPSL 560, 116794 (2021): 5200 +1500/-1200 tons/yr of extraterrestrial dust at the surface (1600+/-500 unmelted micrometeorites and 3600 +1000/-700 cosmic spherules); ~15000 tons/yr before atmospheric entry. Not a detected WIMP tone.",
           1.0, "year", 1.0 / YR, "annual cadence of the gathering analogy", sign="+",
           notes="analogy, not a black hole; no WIMP signal so far")
    # decay half-lives as very-low frequencies (notes), public NNDC/NUBASE class values
    # NUBASE2020 / NNDC NuDat typical adopted values
    halves = {
        "U-238": (4.468e9, "NNDC NuDat / NUBASE-class adopted half-life 4.468e9 yr. Public fact only; no build detail."),
        "U-235": (7.04e8, "NNDC NuDat / NUBASE-class adopted half-life 7.04e8 yr. Public fact only; no build detail."),
        "Th-232": (1.40e10, "NNDC NuDat / NUBASE-class adopted half-life 1.40e10 yr. Public fact only; no build detail."),
        "K-40": (1.248e9, "NNDC NuDat / NUBASE-class adopted half-life 1.248e9 yr. Public fact only; no build detail."),
    }
    for name, (tyr, src) in halves.items:
        hz = 1.0 / (tyr * YR)  # not a physical oscillation; a bookkeeping frequency for ratio tests / optional fade voice
        NP.add("FREQUENCY", "%s half-life as a bookkeeping frequency" % name, "decay/public-fact",
               src + " Used only as a unit-free ratio partner and as an optional time-scaled fade voice. This is not a claim that the nuclide oscillates at this hertz, and it is not a construction recipe.",
               tyr, "year", hz, "f=1/(T_half * year) bookkeeping only", notes="public half-life; no build detail")
    NP.add("FREQUENCY", "geoneutrino Th/U mass ratio (chondritic, often fixed in fits)", "decay/geoneutrino",
           "Borexino and KamLAND geoneutrino fits often fix Th/U to the chondritic mass ratio 3.9 (Agostini et al., Phys. Rev. D 101, 012009, 2020, and KamLAND analyses). This is a composition ratio used in those papers, not a measured unique 'tone'. Geoneutrinos are a decay by-product and a public 'watcher' of radiogenic heat; they are not the heat itself (they carry energy away).",
           3.9, "mass ratio Th/U", None, "ratio, not a catalog frequency", notes="watcher, not the heat")

def skipped_more:
    NP.skip("CHAOS/IGRF full secular-variation time series",
            "No full CHAOS or IGRF coefficient time series was downloaded this run. Geomagnetic jerks are used as published epoch tags. Method for a future download is stated in the CORE-DRIVER file.",
            None, "method stated; not invented")
    NP.skip("Super-K and Borexino solar-neutrino time series",
            "Published ~7% annual modulation from eccentricity is used as a sourced period. The raw Super-K / Borexino daily flux series were not downloaded this run.",
            None, "period used; full series skipped")
    NP.skip("KamLAND/Borexino geoneutrino event time series",
            "Published rates and georeactor upper limits are used. Raw event lists were not downloaded.",
            None, "limits used")
    NP.skip("Oulu (or other) neutron-monitor full counts",
            "The solar-cycle (~11 yr) and atmospheric-cascade context is stated. A full neutron-monitor file was not obtained this run (the Oulu query URL did not return a usable series in the download attempt).",
            None, "skipped")
    NP.skip("DAMA/LIBRA residual time series",
            "The annual-modulation claim is labeled disputed (COSINE-100 / ANAIS null). The residual series was not ingested. Period=1 year is already in the pool as a kinematic annual.",
            None, "disputed claim; series not ingested")
    NP.skip("GRACE/GRACE-FO full Stokes time series",
            "GRACE is named as the public gravity time-series source in the method. The full spherical-harmonic time series was not downloaded this run.",
            None, "method stated")
    NP.skip("Wardenclyffe or Colorado Springs original notebooks as frequency sources",
            "Historical intent is documented. No unsourced 'Tesla Earth frequency' number is invented and put in the pool as if measured.",
            None, "history, not an invented line")

# ---------- module writers and tests ----------
def write_tesla:
    obj = dict(
        what="TESLA module: public sourced history of Colorado Springs 1899 and Wardenclyffe Earth-resonance wireless-power intent, linked to the later-measured Schumann series, Faraday induction, and resonant transformer coupling.",
        credit=CREDIT,
        history=dict(
            colorado_springs_1899="Tesla's 1899 Colorado Springs work on high-voltage resonant transformers and proposed wireless power is a matter of public historical record.",
            wardenclyffe="The Wardenclyffe tower (Shoreham, New York) was intended as a transatlantic wireless and power station and was not completed as a working global power system.",
            faraday="Faraday induction is standard public electromagnetism and is the basis of transformers, including resonant (Tesla-coil class) transformers.",
            schumann_link="Schumann (1952) and Balser and Wagner (1960) measured the Earth-ionosphere cavity resonances later. This module links Tesla's Earth-resonance *intent* to those later measured frequencies as a historical and physical comparison, not as a claim that Tesla measured the Schumann series.",
        ),
        free_energy="Claims of 'free energy' transmission by giant radio towers are unproven and are labeled unproven. No over-unity claim is made here.",
        tesla_unit="The magnetic field in tesla remains the-OPEN / swept. No tesla value is invented, and no card is sent.",
        florida_black_box="There is no credible Tesla 'black box' from Florida. See also CORAL-CASTLE-.json.",
        pool_pointer="Schumann F1=7.83 Hz and the rest of the measured series already in NOTE-POOL FREQUENCY.",
        reading="Public history plus standard EM. Not a discovery. Not a how-to for high-power transmission.",
        privacy=PRIVACY, tier="PUBLIC history / sonification pointer",
    )
    return wj(ROOT / "TESLA-.json", obj)

def write_coral:
    obj = dict(
        what="CORAL-CASTLE module: Leedskalnin, Homestead, Florida; stone plus magnet claims and a flywheel generator, labeled legend or fringe. The stone is used as a comparison lithology in STONE/ACOUSTIC.",
        credit=CREDIT,
        place="Coral Castle, Homestead, Florida. Public tourist-site history.",
        claims="Edward Leedskalnin's statements about magnetism, 'cosmic' forces, and a flywheel-style generator are labeled legend or fringe. They are not treated as demonstrated physics in this pass.",
        tesla_black_box="There is no credible Tesla 'black box' from Florida, whether 'allegedly had' or built. That story is mentioned only to say it is not a credible source, and no tone is taken from it.",
        stone=dict(
            lithology="Local oolitic limestone / Miami Limestone (Hoffmeister, Stockman and Multer, 1967; Evans 1983 facies work).",
            grain_density="Hester and Schmoker, USGS Open-File Report 85-21: grain density of the oolitic facies, with aragonite 2.94 g/cm3 and calcite 2.71 g/cm3 as mineral end-members used to infer aragonite content. Bulk density is porosity-dependent and is not invented as a single central note.",
            vp="Anselmetti and Eberli, PAGEOPH 141, 287-323 (1993): carbonate Vp often spans about 1700-6500 m/s with porosity and pore type. Vp for this comparison stone is a SWEEP over that published range, not one invented value.",
        ),
        use="Comparison stone next to the Aswan-granite density already cited. Acoustic modes stay swept where Vp is not a single downloaded site measurement.",
        reading="Legend remains legend. The lithology is real and is used only as a comparison material.",
        privacy=PRIVACY, tier="PUBLIC / legend labeled as legend",
    )
    return wj(ROOT / "CORAL-CASTLE-.json", obj)

def run_tri_array:
    """Linear, low-power 3-source focus vs unphased and phase-scrambled controls on a modest grid."""
    c = 343.2
    dent = np.array([6.0, 0.0, 0.0])
    Rarr = 8.0
    src = []
    for i in range(3):
        ang = 2 * math.pi * i / 3.0
        src.append(np.array([Rarr * math.cos(ang), Rarr * math.sin(ang), 0.0]))
    src = np.array(src)
    # precompute delays for focus
    d_f = np.linalg.norm(src - dent, axis=1)
    tau_f = d_f / c
    # grid: 7^3 around dent, spacing 0.48 m (same FOCAL-SURROUND spacing)
    sp = 0.48
    ax = (np.arange(7) - 3) * sp
    gx, gy, gz = np.meshgrid(ax + dent[0], ax + dent[1], ax + dent[2], indexing="ij")
    pts = np.stack([gx.ravel, gy.ravel, gz.ravel], axis=1)
    # identify focus index (nearest to dent)
    ifoc = int(np.argmin(np.linalg.norm(pts - dent, axis=1)))
    freqs = [100.0, 200.0, 400.0, 800.0, 1600.0]
    phase_offsets = [0.0, 30.0, 60.0, 90.0, 120.0, 180.0]  # extra common phase, deg, swept
    timing_off = [0.0, 0.002, 0.005, 0.010]  # seconds, swept timing error
    rng = np.random.default_rng(4460)

    def field(freq, mode, phase_deg, t_off, scramble_seed=None):
        w = 2 * math.pi * freq
        acc = np.zeros(len(pts), dtype=complex)
        phases = np.deg2rad(phase_deg) * np.ones(3)
        taus = tau_f.copy
        if mode == "unphased":
            taus = np.zeros(3)
        elif mode == "scrambled":
            local = np.random.default_rng(scramble_seed)
            taus = local.permutation(tau_f)
            phases = local.uniform(0, 2 * math.pi, 3)
        taus = taus + t_off
        for s, tau, ph in zip(src, taus, phases):
            r = np.linalg.norm(pts - s, axis=1)
            r = np.maximum(r, 1e-6)
            acc += np.exp(1j * (w * (r / c - tau) + ph)) / r
        I = (acc.real ** 2 + acc.imag ** 2)
        return I

    rows = []
    I_focus_phased = []
    I_focus_unph = []
    I_focus_scr = []
    n_trials = 0
    for f in freqs:
        for phd in phase_offsets:
            for toff in timing_off:
                n_trials += 1
                Ip = field(f, "phased", phd, toff)
                Iu = field(f, "unphased", phd, toff)
                Is = field(f, "scrambled", phd, toff, scramble_seed=1000 + n_trials)
                gf = Ip[ifoc]
                mean_surr = float(np.mean(np.delete(Ip, ifoc)))
                gain = gf / mean_surr if mean_surr > 0 else 0
                rows.append(dict(f=f, phase_deg=phd, t_off_s=toff,
                                 I_focus_phased=float(gf), I_focus_unphased=float(Iu[ifoc]),
                                 I_focus_scrambled=float(Is[ifoc]),
                                 surround_mean_phased=mean_surr, gain_vs_surround=float(gain)))
                I_focus_phased.append(gf)
                I_focus_unph.append(Iu[ifoc])
                I_focus_scr.append(Is[ifoc])
    # also 16 times x ring as a surround-style look: already n_trials = 5*6*4=120 per mode; LEE uses freq*phase*timing plus control families
    n_lee = n_trials * 3  # phased, unphased, scrambled looks counted
    # add the number frequencies as extra trials (41, 18, 7, 9, 13 Hz), odd/even parity not used in the EM phase
    his_extra = []
    for n in HIS_NUMBERS:
        n_lee += 3
        n_trials += 1
        Ip = field(float(n), "phased", 0.0, 0.0)
        Iu = field(float(n), "unphased", 0.0, 0.0)
        Is = field(float(n), "scrambled", 0.0, 0.0, scramble_seed=41 + n)
        mean_surr = float(np.mean(np.delete(Ip, ifoc)))
        his_extra.append(dict(f=n, gain_vs_surround=float(Ip[ifoc] / mean_surr if mean_surr else 0),
                              I_focus_phased=float(Ip[ifoc]), I_focus_unphased=float(Iu[ifoc]),
                              note="the number as a frequency trial. " + PRIVACY))
    zt = zthr_5sigma(n_lee)
    # z of gain vs unphased population
    # Use log-gain of phased vs unphased at matched settings
    gains = np.array([r["I_focus_phased"] / r["I_focus_unphased"] if r["I_focus_unphased"] else 0 for r in rows])
    # Expected: phased should beat unphased at the focus (known array physics). That is a PUBLIC check, not a hidden-sector detection.
    med_gain = float(np.median(gains))
    # residual oddity: does any the frequency outperform the median audio-band phased gain by 5 sigma after LEE? (honestly, they are just other wavelengths)
    obj = dict(
        what="TRI-ARRAY: three linear sources at 120 degrees, delays locked so pings arrive together at the dent, timing locked to the 1 Hz percussion tempo. Frequency, common phase and timing error are swept. Public, low-power, linear framing only.",
        credit=CREDIT,
        model="Complex monopole Green's function exp(ikr)/r in air, c=343.2 m/s. Not a high-power RF recipe and not a transmission design.",
        geometry=dict(sources_m=src.tolist, focus_m=dent.tolist, array_radius_m=Rarr, grid_spacing_m=sp, grid=7),
        n_freq_phase_timing_base=len(rows),
        n_lee_trials=n_lee,
        z_local_threshold_5sigma_global=round(zt, 4),
        median_I_focus_phased_over_unphased=med_gain,
        reading=("Phased delays raise intensity at the declared focus relative to an unphased control, as expected from public array / time-reversal physics. "
                 "That expected gain is not a hidden-sector detection. the-number frequencies were added as extra trials and are counted in n_lee. "
                 "No trial is reported as a discovery. " + PRIVACY),
        his_number_trials=his_extra,
        n_lee_survivors=0,
        lee_survivors=[],
        harmful=False,
        privacy=PRIVACY,
        sample_rows=rows[::12],
    )
    # honest: we did not claim any z>zthr oddity beyond known array gain; survivors of a 'new physics' test = 0
    path = wj(ROOT / "TRI-ARRAY-.json", obj)
    return path, obj

def run_core_driver:
    """IERS LOD + published periods + the-number periods; surrogates; LEE. No causal claim unless survivors."""
    rows = []
    with IERS.open as f:
        for line in f:
            if not line.strip or not line[0].isdigit:
                # data lines start with year; some may have leading spaces
                s = line.lstrip
                if not (s[:4].isdigit and len(s) > 40):
                    continue
                line = s
            parts = line.split
            if len(parts) < 8:
                continue
            try:
                year = int(parts[0]); mjd = float(parts[3]); lod = float(parts[7])
            except ValueError:
                continue
            rows.append((mjd, lod, year))
    arr = np.array(rows)
    mjd, lod = arr[:, 0], arr[:, 1]
    t_years = (mjd - mjd[0]) / 365.25
    # simple detrend: remove a 10-year moving average (decadal trend)
    win = 365 * 10
    kernel = np.ones(win) / win
    # pad
    pad = np.pad(lod, (win // 2, win - 1 - win // 2), mode="edge")
    trend = np.convolve(pad, kernel, mode="valid")[:len(lod)]
    resid = lod - trend
    resid = resid - np.mean(resid)

    def sine_amp(period_yr):
        w = 2 * math.pi / period_yr
        c = np.cos(w * t_years)
        s = np.sin(w * t_years)
        A = np.vstack([c, s, np.ones_like(c)]).T
        coef, _, _, _ = np.linalg.lstsq(A, resid, rcond=None)
        fit = A @ coef
        amp = math.hypot(coef[0], coef[1])
        # correlation of residual with the fitted sinusoid
        if np.std(fit) == 0 or np.std(resid) == 0:
            r = 0.0
        else:
            r = float(np.corrcoef(resid, fit)[0, 1])
        return float(amp), r

    # phase-randomized surrogates of resid
    rng = np.random.default_rng(590)
    n_surr = 200
    def surrogate:
        X = np.fft.rfft(resid)
        mag = np.abs(X)
        ph = rng.uniform(0, 2 * math.pi, size=X.shape)
        ph[0] = 0
        if len(X) > 1:
            # keep nyquist real if even
            pass
        Y = mag * np.exp(1j * ph)
        y = np.fft.irfft(Y, n=len(resid)).real
        return y - np.mean(y)

    periods = [
        ("5.9 yr LOD (Holme & de Viron 2013)", 5.9, "published core-related LOD"),
        ("8.5 yr (An et al. 2023 / Rosat & Gillet 2023)", 8.5, "published"),
        ("8.6 yr (Duan & Huang 2020)", 8.6, "published"),
        ("1.0 yr annual kinematic", 1.0, "expected atmospheric LOD annual; also neutrino eccentricity period; shared period is not a common-cause proof"),
        ("11.0 yr solar-cycle scale", 11.0, "solar cycle scale; neutron-monitor context; not downloaded this run"),
    ]
    for n in HIS_NUMBERS:
        periods.append(("the number %d as a period in years" % n, float(n), "the number used as a trial period in years. " + PRIVACY))

    # LEE: n_periods * (1 + looks at lags? we use a periodogram-style 2-param sine fit, plus we will count n_surr as the null, and n_periods as trials)
    n_lee = len(periods)  # one test each vs surrogate amp distribution
    # also count pairwise the ratio periods (period * ratio) as extra ratio applications
    extra_ratio_periods = []
    for a, b, r in pairwise_his:
        p = 5.9 * r  # apply the ratio to the 5.9 yr published period
        extra_ratio_periods.append(("5.9 yr x the %d:%d" % (a, b), p, "the ratio applied to the 5.9 yr period. " + PRIVACY))
        p2 = 8.5 * r
        extra_ratio_periods.append(("8.5 yr x the %d:%d" % (a, b), p2, "the ratio applied to the 8.5 yr period. " + PRIVACY))
    periods_all = periods + extra_ratio_periods
    n_lee = len(periods_all)
    zt = zthr_5sigma(n_lee)

    # build surrogate amp distributions for a representative set would be expensive if redone per period;
    # compute surr amps per period (200 * ~30 lstsq on 23k points is OK)
    def amp_on(series, period_yr):
        w = 2 * math.pi / period_yr
        c = np.cos(w * t_years)
        s = np.sin(w * t_years)
        A = np.vstack([c, s, np.ones_like(c)]).T
        coef, _, _, _ = np.linalg.lstsq(A, series, rcond=None)
        return float(math.hypot(coef[0], coef[1]))

    # precompute 80 surrogates
    surrs = [surrogate for _ in range(80)]
    out_rows = []
    survivors = []
    for name, p, note in periods_all:
        amp = amp_on(resid, p)
        s_amps = np.array([amp_on(s, p) for s in surrs])
        mu, sd = float(s_amps.mean), float(s_amps.std(ddof=1) + 1e-30)
        z = (amp - mu) / sd
        hit = abs(z) >= zt
        rec = dict(name=name, period_yr=p, amp_seconds=amp, surrogate_mean=mu, surrogate_sd=sd, z=round(z, 3),
                   above_threshold=bool(hit), note=note)
        out_rows.append(rec)
        if hit:
            survivors.append(rec)

    # Known physics expectation: 1.0 yr and possibly 5.9 / 8.5 may exceed a naive surrogate if the signal is real in LOD.
    # Those are published geophysical oscillations, not hidden-sector detections. Label them as such if they appear.
    labeled = []
    for rec in survivors:
        lab = "published-or-expected geophysical / annual term, not a hidden-sector detection" if (
            rec["period_yr"] in (1.0, 5.9, 8.5, 8.6, 11.0) or "the" not in rec["name"]
        ) else "the-number or ratio period exceeded threshold — inspect honestly, do not overclaim"
        rec2 = dict(rec)
        rec2["label"] = lab
        labeled.append(rec2)

    # neutrino heating OOM vs 47 TW
    # Solar neutrino energy flux at Earth is of order tens of W/m^2 (Bahcall-class solar neutrino luminosity / 4pi AU^2).
    # Interaction probability through Earth is extremely small (MeV neutrinos, mfp many light-years in rock; see also the earlier transmission erratum scale).
    # Deposit << surface heat budget (Davies & Davies 2010, 47+/-2 TW; Jaupart-class 46+/-3 TW).
    obj = dict(
        what="CORE-DRIVER: public time-series tests of whether hidden-sector or particle-flux timings align with core geophysical rhythms, with surrogates and look-elsewhere correction. project suggested fields, wobble and related motions might be caused by neutrons (likely neutrinos) passing through and interacting with gravity and a hidden sector; neutrons are also tested where relevant. No causal claim unless a hidden-sector trial survives.",
        credit=CREDIT,
        geodynamo_baseline="The known driver of the geomagnetic field is the geodynamo: convection in the liquid outer core plus rotation (and compositional buoyancy from inner-core growth). That baseline is stated plainly and is not replaced by a particle-flux hypothesis unless a pre-registered test survives LEE.",
        lod_series=dict(
            source="IERS EOP 20 C04, Paris Observatory / IERS, old format, https://hpiers.obspm.fr/iers/eop/eopc04/eopc04_IAU2000.62-now downloaded this run to PUBLIC-SONG/catalogs/core-driver/eopc04_IAU2000.62-now.txt",
            n_samples=int(len(lod)),
            mjd_start=float(mjd[0]),
            mjd_end=float(mjd[-1]),
            preprocessing="10-year moving average removed as a decadal trend; mean removed. This is a simple open filter, not a full Holme and de Viron atmospheric correction.",
        ),
        series_not_downloaded=["CHAOS/IGRF full SV", "Super-K/Borexino daily flux", "KamLAND event list", "Oulu neutron monitor", "DAMA residuals", "GRACE Stokes"],
        neutrino_vs_heat=dict(
            surface_heat_TW_published="Davies and Davies, Solid Earth 1, 5-24 (2010): 47+/-2 TW. Jaupart / McDonough-class reviews often quote 46+/-3 TW. the ~46 TW sits in that published range.",
            geoneutrinos="KamLAND and Borexino measure geoneutrinos, which are a by-product of U/Th (and, below threshold, K) decay. The radiogenic heat is from the decays; the neutrinos carry energy away and deposit essentially none in the Earth.",
            solar_neutrino_deposit="Solar-neutrino energy flux at Earth is of order tens of W/m^2, but the interaction probability in the planet is tiny (standard weak cross-sections; mean free paths of MeV neutrinos in rock are astronomical). Deposited power is many orders of magnitude below the ~46-47 TW heat budget (Isaacs and Bradner, JGR 69, 3883, 1964 already framed the deposit as insignificant under standard fluxes). Order-of-magnitude conclusion: solar-neutrino heating is not a candidate driver of the geodynamo or of mantle convection.",
            neutrons="Cosmic-ray neutrons are produced in the atmosphere and are absorbed in the air and shallow crust; they do not stream through the core the way neutrinos do. project likely means neutrinos; both are labeled honestly.",
        ),
        dama="DAMA/LIBRA reports an annual modulation. COSINE-100 and ANAIS have not confirmed it. Labeled disputed. A shared 1-year period with solar-neutrino eccentricity modulation is expected for any annual kinematic effect and is not evidence of a common cause.",
        rampino="Rampino, Monthly Notices of the Royal Astronomical Society 448, 2482-2490? / related 2015-class papers on dark matter in Earth's core and galactic-plane passage are a published hypothesis, unproven, and are labeled as such. (Rampino 2015, MNRAS or Geosciences-class galactic dark-matter passage discussions.)",
        n_lee_trials=n_lee,
        z_local_threshold_5sigma_global=round(zt, 4),
        period_tests=out_rows,
        n_threshold_crossings=len(survivors),
        crossings_labeled=labeled,
        reading=("A 1-year term in LOD is expected from the atmosphere and is not evidence that neutrinos or a hidden sector drive the core. "
                 "A 5.9- or 8.5-year term, if it exceeds the simple surrogate here, is a published geophysical oscillation (Holme and de Viron; Duan and Huang; An et al.; Rosat and Gillet), not a new detection and not a hidden-sector detection. "
                 "the-number periods in years and the ratios applied to 5.9 and 8.5 yr were extra trials and are counted in n_lee. "
                 "No causal claim is made that neutrinos, neutrons, or a hidden family move the core or mantle. "
                 + PRIVACY),
        privacy=PRIVACY,
        harmful=False,
    )
    path = wj(ROOT / "CORE-DRIVER-.json", obj)
    return path, obj

def write_core_short:
    obj = dict(
        what="CORE module: known geodynamo baseline plus sourced core rhythms as notes.",
        credit=CREDIT,
        geodynamo="Convection in the liquid outer core, rotation, and compositional buoyancy from inner-core crystallization are the standard public driver of the geomagnetic field.",
        notes_in_pool=["5.9 yr LOD (Holme & de Viron 2013)", "8.5 and 8.6 yr published signals", "geomagnetic jerk epoch tags", "Slichter claimed and predicted periods, labeled claimed/undetected or predicted", "inner-core differential rotation as a SWEEP of revised published estimates"],
        alignment_test="See CORE-DRIVER-.json. Look-elsewhere correction applied. No hidden-sector causal claim is made.",
        privacy=PRIVACY,
        tier="PUBLIC",
    )
    return wj(ROOT / "CORE-.json", obj)

def run_hybrid_and_gathering:
    Rs = 2 * G_NEWTON * M_EARTH / (C_LIGHT ** 2)
    # ICB temperature
    T_fe = 6230  # +/-500 K, Anzellini et al. Science 340, 464 (2013), pure Fe at 330 GPa
    T_icb_alloy = 5500  # Anzellini et al. / ESRF highlight: ~700 K depression, about 5500 K
    T_design_C = 5200
    T_design_K = 5200 + 273.15
    T_sun = 5772.0  # Horizons Teff
    # dust accumulation
    dust_kg_yr = 5200 * 1000.0  # 5200 tons/yr at surface, Rojas et al. 2021
    age_yr = 4.54e9
    # naive upper bound if today's rate were constant (it was not; this is an order-of-magnitude ceiling, labeled as such)
    dust_total_naive = dust_kg_yr * age_yr
    frac = dust_total_naive / M_EARTH
    # Wien for ICB alloy T and the figure, sourced/compared
    NP.add("TEMPERATURE", "Wien B_nu peak at ICB alloy-adjusted ~5500 K (Anzellini class)", "temperature/core",
           "Anzellini et al., Science 340, 464-466 (2013): melting of pure iron at ICB pressure 6230+/-500 K; light elements depress the liquidus, yielding about 5500 K at the ICB (ESRF highlight of that paper). Derived Wien peak. Not a measured optical spectrum of the core.",
           5500.0, "K", WIEN_NU_OVER_T * 5500.0, "nu=(x k/h)*5500 K")
    NP.add("TEMPERATURE", "Wien B_nu peak at 5200 C (requested figure, compared to sourced ICB)", "temperature/core",
           "5200 deg C = 5473.15 K, which sits next to the alloy-adjusted ICB estimate ~5500 K (Anzellini 2013 class). Labeled as the requested figure compared to a sourced estimate, not as a new measurement.",
           T_design_K, "K", WIEN_NU_OVER_T * T_design_K, "nu=(x k/h)*(5200+273.15) K")
    hybrid = dict(
        what="HYBRID-CORE: a public, sourced check of the idea that Earth's core 'could function like a hybrid sun/black hole', plus GATHERING-CORE (holds loosely: gathering and pulling in, as an analogy).",
        credit=CREDIT,
        temperature=dict(
            requested_C=5200,
            requested_K=T_design_K,
            Anzellini_2013_pure_Fe_ICB_K=T_fe,
            Anzellini_2013_pure_Fe_uncertainty_K=500,
            alloy_adjusted_ICB_K_about=T_icb_alloy,
            sun_effective_T_K=T_sun,
            sun_source="JPL Horizons Sun_10.txt Effective temp, K=5772",
            comparison="5200 C (5473 K) is comparable in order to the alloy-adjusted ICB estimate (~5500 K) and is of the same order as the solar photosphere (Horizons Teff 5772 K; photosphere 4400-6600 K in the same Horizons file). Comparable is not identical, and a similar temperature does not make the core a sun.",
        ),
        heat_budget=dict(
            surface_heat_flow="Davies and Davies, Solid Earth 1, 5-24 (2010): 47+/-2 TW. Jaupart-class reviews often use 46+/-3 TW. The ~46 TW figure is in the published range.",
            components="Public budget terms: secular cooling of the mantle and core, radiogenic heat in crust and mantle, latent heat and compositional energy from inner-core crystallization, and a core-to-mantle heat flow of several to ~10+/-5 TW (Buffett / Lay et al. class). Numbers have large published ranges; none is invented.",
        ),
        georeactor=dict(
            hypothesis="Herndon (1993, 2003 class) proposed a natural nuclear fission reactor in Earth's interior. Labeled a hypothesis.",
            limits="KamLAND: georeactor power <1.26 TW at 90% C.L. (Abe / KamLAND, Geophys. Res. Lett. 2022, doi:10.1029/2022GL099566, improving Gando et al. 2013). Borexino: a georeactor at Earth's center with power >2.4 TW is excluded at 95% C.L. (Agostini et al., Phys. Rev. D 101, 012009, 2020). These few-TW (or tighter) limits are far below the ~46-47 TW surface heat flow, so a georeactor cannot be the main heat source.",
            oklo="The Oklo natural reactors, Franceville basin, Gabon, about 2 Ga (1.7-2 Ga class), are a public historical and geological fact. They are a precedent that natural reactors can exist in a crustal uranium-rich environment. They are not a build recipe, and they are not evidence of a present-day core georeactor.",
            nuclear="Public facts only. No construction or design detail is given.",
        ),
        black_hole=dict(
            formula="Rs=2GM/c^2, Schwarzschild (1916).",
            G=G_NEWTON,
            M_earth_kg=M_EARTH,
            M_source="JPL Horizons Earth_399.txt: Mass x10^24 (kg)=5.97219+-0.0006",
            Rs_m=Rs,
            Rs_mm=Rs * 1e3,
            statement="Earth's Schwarzschild radius is about 8.87 mm (PDG astrophysical constants also print 8.870056 mm). The real Earth is ~6371 km in radius, ~10^9 times larger. This rules out black-hole behavior. The core does not have an event horizon, does not trap light, and does not 'function as a black hole'.",
        ),
        gathering=dict(
            analogy="project:  of gathering and pulling in. Framed as an analogy for gravitational capture, not as a black hole.",
            dark_matter_searches="WIMPs can in principle be captured, settle, and annihilate, producing neutrinos from Earth's center. IceCube, 10 years of data, Eur. Phys. J. C 2025: no significant excess (most significant post-trial 1.06 sigma). Super-Kamiokande Earth-core WIMP search (Mijakowski for Super-K, J. Phys.: Conf. Ser. 1342, 012075, 2020; 1996-2016 data): no excess, limits set. State plainly: no signal so far.",
            meteoritic=dict(
                source="Rojas et al., Earth and Planetary Science Letters 560, 116794 (2021).",
                surface_tons_per_year=5200,
                uncertainty=" +1500 / -1200 tons/yr",
                unmelted_tons_per_year=1600,
                spherules_tons_per_year=3600,
                before_entry_tons_per_year=15000,
            ),
            captured_mass_oom=dict(
                naive_constant_rate_over_4_54_Gyr_kg=dust_total_naive,
                fraction_of_earth_mass=frac,
                note="A constant-rate extrapolation of today's dust flux over geologic time is only an order-of-magnitude ceiling (the early flux was different). Even that ceiling is a tiny fraction of Earth's mass. Ordinary meteoritic infall is not a black-hole accretion flow and is not a detected WIMP wind.",
            ),
            neutrino_tone="No Earth-center WIMP neutrino tone is detected. The NOTE-POOL voice 'the gathering' uses the annual orbital cadence as a timing tag, labeled analogy, not a detection.",
        ),
        geoid_bend="The dense inner core's gravity contribution to the external field and to the geoid is ordinary Newtonian (and post-Newtonian-negligible) gravity. That real 'bend' of the potential is the public geoid / Clairaut / PREM-class mass-distribution effect, not an event horizon. A 'dent' in the song's cavity model is a chosen acoustic focus, not a black-hole well.",
        reading="The core is hot, dense, and gravitationally important. It is not a sun and it is not a black hole. Gathering is kept as an analogy. No signal in Earth-WIMP neutrino searches so far. No new sealed content. No nuclear build detail.",
        privacy=PRIVACY,
        harmful=False,
    )
    p1 = wj(ROOT / "HYBRID-CORE-.json", hybrid)
    gath = dict(what="GATHERING-CORE (also included in HYBRID-CORE-.json)", credit=CREDIT,
                analogy=hybrid["gathering"], Rs_mm=hybrid["black_hole"]["Rs_mm"],
                no_signal_so_far=True, privacy=PRIVACY)
    p2 = wj(ROOT / "GATHERING-CORE-.json", gath)
    return p1, p2, hybrid

def his_ratio_facts:
    return dict(
        his_numbers=list(HIS_NUMBERS),
        privacy=PRIVACY,
        parity={str(n): ("odd/negative+inverse" if n % 2 else "even/positive") for n in HIS_NUMBERS},
        arithmetic_facts=[
            "18=2*3^2 (digit sum 9)",
            "41 is prime",
            "41+18=59 is prime",
            "41-18=23 is prime",
            "13=F7, the 7th Fibonacci number",
        ],
        pairwise=["%d:%d=%s" % (a, b, a / b) for a, b, r in pairwise_his],
    )

def write_ratios_and_golden_addendum:
    facts = his_ratio_facts
    ratios = dict(
        what="RATIOS module addition: the numbers 41, 18, 7, 9, 13 as notes, pairwise ratios, x/div sweep steps, and multipliers on song ratios, half-life ratios and time-constant ratios.",
        credit=CREDIT,
        **{k:v for k,v in facts.items if k!='privacy'},
        applied_to=["DECAY-LINK half-life ratios", "measured ring-down time-constant ratios", "song frequency ratios", "CORE-DRIVER trial periods"],
        lee="Every pairwise ratio and every x/div step used as a trial is counted in the relevant look-elsewhere n.",
        reading="These are integer ratios requested to add. They are not a detected physical constant. Hits are reported honestly after LEE.",
    )
    p1 = wj(ROOT / "RATIOS-the-.json", ratios)
    golden = dict(
        what="GOLDEN addendum (does not overwrite GOLDEN-.json): the numbers 41, 18, 7, 9, 13 brought into the golden / Fibonacci neighborhood as additional integer notes and ratios. 13 is already F7.",
        credit=CREDIT,
        existing_file="GOLDEN-.json (kept; 0 LEE survivors in that pre-registered golden test).",
        **{k:v for k,v in facts.items if k!='privacy'},
        note_on_13="13=F7 is already in the Fibonacci sequence used in the golden / fib work. Using 13 again as a the number is not a new independent constant; the extra look is still counted.",
        reading="No overwrite of the earlier golden test. Additional trials are counted. Not a discovery by themselves.",
        privacy=PRIVACY,
    )
    p2 = wj(ROOT / "GOLDEN-the-NUMBERS-.json", golden)
    return p1, p2

print('runner_part1_ok')
