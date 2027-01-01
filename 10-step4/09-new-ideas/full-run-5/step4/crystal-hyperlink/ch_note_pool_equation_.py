#!/usr/bin/env python3
# Build sectioned NOTE-POOL from downloaded public catalogs, write SKIPPED,
# score a compose shortlist against controls with LEE using the full pool size,
# write MUSICAL-EQUATION.md, and render a WAV/MP3 exactly from that equation.
# New files only, mode 600. Invent no catalog values. Tesla stays swept.
import csv, json, math, os, re, struct, subprocess, sys, wave
from pathlib import Path
import numpy as np

ROOT = Path("repo-path/legal/09-new-ideas/full-run-/step4/crystal-hyperlink-")
PUB = ROOT / "PUBLIC-SONG"
CAT = PUB / "catalogs"
AME = ROOT / "public-sources" / "mass_1.mas20.txt"
sys.path.insert(0, str(ROOT))
import ch_sweep7_t4460u as S

CREDIT = "the project, with the AI assistant review (Project-tooling Bot)"
PHI = (1.0 + math.sqrt(5.0)) / 2.0
PSI = -1.0 / PHI
ABS_PSI = abs(PSI)
FIB = {1:1,2:1}
for n in range(3, 18):
    FIB[n] = FIB[n-1] + FIB[n-2]
# F10=55 ... F17=1597
FIB_HZ = [FIB[n] for n in range(10, 18)]  # 55..1597 as exact Hz

# CODATA 2018/2022 exact SI values (also present in the downloaded allascii file)
H_PLANCK = 6.62607015e-34
C_LIGHT = 299792458.0
K_BOLTZ = 1.380649e-23
# Peak of B_nu: solve (3-x)=3*exp(-x); x = 2.8214393721220789...
WIEN_X_BNU = 2.8214393721220788934
WIEN_NU_OVER_T = WIEN_X_BNU * (K_BOLTZ / H_PLANCK)  # Hz/K, computed from exact SI + the B_nu root
# the 5.879e10 is this constant to four figures.

LO, HI = 80.0, 8000.0
# 55 Hz was requested as an exact audible Fibonacci pitch; allow down to 15 Hz for the 15+16 beat.
AUD_LO = 15.0

def fold_hz(f, lo=AUD_LO, hi=HI):
    if f is None or f <= 0 or not math.isfinite(f):
        return None, None
    k, x = 0, float(f)
    # cap octaves to avoid pathological loops
    for _ in range(200):
        if x < lo:
            x *= 2.0; k += 1
        elif x > hi:
            x *= 0.5; k -= 1
        else:
            break
    else:
        return None, None
    return x, k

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

POOL = []
SKIPPED = []

def add(section, name, scale, source, exact, unit, derived_hz, derivation, parity="n/a", sign="n/a", notes=""):
    aud, k = fold_hz(derived_hz) if derived_hz is not None else (None, None)
    POOL.append(dict(
        section=section, name=name, scale=scale, source=source,
        exact_value=exact, exact_unit=unit,
        derived_Hz=derived_hz if derived_hz is None else float(derived_hz),
        derivation=derivation,
        octave_k=k, audible_Hz=aud if aud is None else float(aud),
        parity=parity, sign=sign, notes=notes,
        score_z="", lee_survivor="not_scored_individually",
    ))

def skip(catalog, reason, count, notes=""):
    SKIPPED.append(dict(catalog=catalog, reason=reason, count=count, notes=notes))

# ---------- FREQUENCY / WEIGHT ingests ----------
def ingest_atnf:
    p = CAT / "atnf/psrcat_tar/psrcat.db"
    text = p.read_text(errors="replace")
    recs = text.split("@")
    n = 0
    used_f0 = used_p0 = 0
    for rec in recs:
        mname = re.search(r"^PSRJ\s+(\S+)", rec, re.M)
        if not mname:
            continue
        name = mname.group(1)
        mf = re.search(r"^F0\s+([0-9.E+-]+)", rec, re.M)
        mp = re.search(r"^P0\s+([0-9.E+-]+)", rec, re.M)
        if mf:
            f = float(mf.group(1)); der = "ATNF F0 (barycentric rotation frequency, Hz)"
            used_f0 += 1
        elif mp:
            p0 = float(mp.group(1))
            if p0 <= 0:
                continue
            f = 1.0 / p0; der = "1/ATNF P0 (barycentric period to frequency)"
            used_p0 += 1
        else:
            continue
        add("FREQUENCY", "PSR %s spin" % name, "large/pulsar",
            "ATNF Pulsar Catalogue v2.9.0 (Manchester, Hobbs, Teoh and Hobbs, AJ 129, 1993, 2005); downloaded psrcat.db, 4503 pulsars.",
            f, "Hz", f, der, notes="catalog spin frequency")
        n += 1
    return n, used_f0, used_p0

def ingest_exo:
    p = CAT / "nasa_exoplanet_default_orbper.csv"
    n = 0
    with p.open as f:
        r = csv.DictReader(f)
        for row in r:
            try:
                per = float(row["pl_orbper"])  # days
            except (KeyError, ValueError, TypeError):
                continue
            if per <= 0 or not math.isfinite(per):
                continue
            hz = 1.0 / (per * 86400.0)
            add("FREQUENCY", "exoplanet %s orbital" % row.get("pl_name",""), "large/exoplanet",
                "NASA Exoplanet Archive TAP table ps, default_flag=1, pl_orbper not null, downloaded this run. https://exoplanetarchive.ipac.caltech.edu/",
                per, "days", hz, "f=1/(P*86400)", notes=row.get("pl_refname","")[:180])
            n += 1
    return n

def _first_number(s):
    m = re.search(r"([+-]?\d+(?:\.\d+)?(?:[eE][+-]?\d+)?)", s.replace(",", ""))
    return float(m.group(1)) if m else None

def _period_to_hz_from_line(line):
    """Parse a Horizons period line into Hz when the unit is clear. Skip if not."""
    l = line.strip
    low = l.lower
    # rad/s rotation rate -> f = w/2pi
    m = re.search(r"(?:sid\.?\s*rot\.?\s*rate|rot\.?\s*rate)[^=]*=\s*([+-]?\d+(?:\.\d+)?(?:[eE][+-]?\d+)?)\s*(?:rad/s)?", low)
    if m and "rad" in low:
        w = abs(float(m.group(1)))
        if w > 0:
            return w / (2 * math.pi), "f = |rot. rate| / 2pi"
    # hours minutes seconds like 9h 55m 29.711 s
    m = re.search(r"(?:sid\.?\s*rot\.?\s*period|sidereal rot\.?\s*period)[^=]*=\s*(\d+)\s*h(?:ours)?\s*(\d+)\s*m(?:in)?\s*([0-9.]+)\s*s", low)
    if m:
        sec = int(m.group(1))*3600 + int(m.group(2))*60 + float(m.group(3))
        return (1.0/sec if sec>0 else None), "1 / (h,m,s sidereal rotation period)"
    # ROTPER= hours (asteroid block)
    m = re.search(r"rotper\s*=\s*([0-9.]+)", low)
    if m:
        hours = float(m.group(1))
        if hours > 0:
            return 1.0/(hours*3600.0), "1/(ROTPER hours)"
    # Adopted sid. rot. per.= 25.38 d
    m = re.search(r"(?:sid\.?\s*rot\.?\s*per[^=]*=|sidereal rot\.?\s*period\s*=)\s*([0-9.]+)\s*d", low)
    if m:
        d = float(m.group(1))
        if d > 0:
            return 1.0/(d*86400.0), "1/(sidereal rotation period in days)"
    # Mean sidereal day, hr = 23.9344695944
    m = re.search(r"mean sidereal day,?\s*hr\s*=\s*([0-9.]+)", low)
    if m:
        hr = float(m.group(1))
        if hr > 0:
            return 1.0/(hr*3600.0), "1/(mean sidereal day in hours)"
    # Sidereal orb. per. = 87.969257 d  or  = 11.861.. y
    m = re.search(r"sidereal orb(?:it(?:al)?)?\.?\s*per[^=]*=\s*([0-9.]+)\s*y", low)
    if m:
        y = float(m.group(1))
        if y > 0:
            return 1.0/(y*86400.0*365.25), "1/(sidereal orbit period in Julian-ish years; 365.25 d/y used only as the Horizons 'y' unit conversion, stated here)"
    m = re.search(r"sidereal orb(?:it(?:al)?)?\.?\s*per[^=]*,?\s*d\s*=\s*([0-9.]+)", low)
    if m:
        d = float(m.group(1))
        if d > 0:
            return 1.0/(d*86400.0), "1/(sidereal orbit period in days)"
    m = re.search(r"sidereal orb(?:it(?:al)?)?\.?\s*per[^=]*=\s*([0-9.]+)\s*d", low)
    if m:
        d = float(m.group(1))
        if d > 0:
            return 1.0/(d*86400.0), "1/(sidereal orbit period in days)"
    # Orbital period = 15.945421 d (satellites)
    m = re.search(r"orbital period\s*=\s*([0-9.]+)\s*d", low)
    if m:
        d = float(m.group(1))
        if d > 0:
            return 1.0/(d*86400.0), "1/(orbital period in days)"
    # Mean sidereal orb per = 686.98 d
    m = re.search(r"mean sidereal orb per\s*=\s*([0-9.]+)\s*d", low)
    if m:
        d = float(m.group(1))
        if d > 0:
            return 1.0/(d*86400.0), "1/(mean sidereal orb per in days)"
    # Mean sidereal orb per = 1.8808 y
    m = re.search(r"mean sidereal orb per\s*=\s*([0-9.]+)\s*y", low)
    if m:
        y = float(m.group(1))
        if y > 0:
            return 1.0/(y*86400.0*365.25), "1/(mean sidereal orb per in years; 365.25 d/y stated)"
    # Mean solar day = X d or X s — skip solar day as a "sidereal" tone to avoid mixing, unless clearly labeled
    return None, None

def ingest_horizons:
    n_rot = n_orb = n_files = 0
    for p in sorted((CAT / "horizons_major_bodies").glob("*.txt")):
        n_files += 1
        text = p.read_text(errors="replace")
        name = p.stem
        seen = set
        for line in text.splitlines:
            hz, der = _period_to_hz_from_line(line)
            if hz is None:
                continue
            kind = "rotation" if ("rot" in der.lower or "day" in der.lower) and "orb" not in der.lower else "orbit"
            key = (kind, round(math.log10(hz), 8) if hz>0 else 0)
            if key in seen:
                continue
            seen.add(key)
            add("FREQUENCY", "Horizons %s %s" % (name, kind), "large/solar-system",
                "NASA/JPL Horizons API OBJ_DATA=YES, downloaded this run, file %s. https://ssd.jpl.nasa.gov/api/horizons.api" % p.name,
                line.strip[:200], "Horizons line", hz, der)
            if kind == "rotation":
                n_rot += 1
            else:
                n_orb += 1
    return n_files, n_rot, n_orb

def ingest_horizons_temps:
    """Sourced temperatures only, from Horizons files actually downloaded."""
    n = 0
    # manual scrape of known labels in the files we inspected
    want = {
        "Sun_10.txt": [("Effective temp, K", "Sun effective temperature")],
        "Earth_399.txt": [("Mean surface temp (Ts), K", "Earth mean surface Ts"),
                          ("Mean effect. temp (Te), K", "Earth mean effective Te")],
        "Mercury_199.txt": [("Mean Temperature (K)", "Mercury mean temperature")],
        "Venus_299.txt": [("Mean Temperature (K)", "Venus mean temperature")],
        "Mars_499.txt": [("Mean temperature (K)", "Mars mean temperature")],
    }
    for fn, labels in want.items:
        p = CAT / "horizons_major_bodies" / fn
        if not p.exists:
            continue
        text = p.read_text(errors="replace")
        for lab, nice in labels:
            for line in text.splitlines:
                if lab.lower in line.lower:
                    # take the number after the label / after =
                    idx = line.lower.find(lab.lower)
                    chunk = line[idx+len(lab):]
                    val = _first_number(chunk)
                    if val and 1 < val < 20000:
                        nu = WIEN_NU_OVER_T * val
                        add("TEMPERATURE", "Wien B_nu peak for %s" % nice, "temperature",
                            "Temperature from JPL Horizons OBJ_DATA in %s. Wien peak of B_nu: nu/T = x*k/h with x the B_nu peak root 2.82143937212..., k and h CODATA 2018/2022 exact SI. the 5.879e10 Hz/K is this constant to four figures (computed here as %.6e)." % (fn, WIEN_NU_OVER_T),
                            val, "K", nu, "nu = (x k/h) * T", notes="sourced T; not a SWEEP")
                        n += 1
                    break
    return n

def ingest_pdg_compton:
    p = CAT / "pdg_mass_width.txt"
    n = 0; skipped_no_mass = 0
    for line in p.read_text(errors="replace").splitlines:
        if not line or line.startswith("*"):
            continue
        # FORMAT (BN, 4I8, 2(1X,E18.0, 1X,E8.0, 1X,E8.0), 1X,A21)
        if len(line) < 50:
            skipped_no_mass += 1
            continue
        try:
            mass = float(line[33:51].strip)
        except ValueError:
            skipped_no_mass += 1
            continue
        if not math.isfinite(mass) or mass <= 0:
            skipped_no_mass += 1
            continue
        name = line[107:128].strip if len(line) >= 128 else line[107:].strip
        # PDG masses in this file are in GeV
        kg = mass * 1.782661921e-27  # 1 GeV/c^2 in kg, from CODATA (GeV unit); label derivation
        # Better: E = mass_GeV * 1e9 * e, f = E/h, with e exact 1.602176634e-19
        e_chg = 1.602176634e-19
        E_j = mass * 1e9 * e_chg
        f = E_j / H_PLANCK
        add("WEIGHT", "PDG %s Compton frequency" % (name or "particle"), "small/particle",
            "PDG Review of Particle Physics 2024 mass_width_2024.txt (Berkeley PDG computer-readable masses, GeV). Compton frequency f=mc^2/h = (m_GeV * 1e9 * e)/h with e and h exact SI (CODATA 2018/2022). Derived, not a measured spectral line.",
            mass, "GeV/c^2", f, "f=(m_GeV*1e9*e)/h", sign="+", notes="particle mass to Compton frequency")
        # antiparticle: same frequency, sign minus (Dirac / CPT; same mass)
        add("ANTI/NEGATIVE", "PDG %s antiparticle Compton (same mass, sign -)" % (name or "particle"), "small/particle",
            "Same PDG 2024 mass; antiparticle assigned the same Compton frequency with sign -. This is a sign convention of the ANTI arm, not a new mass measurement.",
            mass, "GeV/c^2", f, "f=(m_GeV*1e9*e)/h, sigma=-1", sign="-", parity="anti", notes="same Compton frequency, negative sign")
        n += 2
    return n, skipped_no_mass

def ingest_ame_compton:
    if not AME.exists:
        skip("AME2020", "file missing at expected path", 0)
        return 0, 0
    # AME2020 atomic mass: columns after header. Format is documented in the file.
    # Use a tolerant parse of the atomic mass fields (integer + fractional micro-u).
    n = 0; fails = 0
    lines = AME.read_text(errors="replace").splitlines
    started = False
    for line in lines:
        if line.startswith("1N-Z") or (not started and line.strip.startswith("N") and "MASS EXCESS" in line.upper):
            started = False
        if "ATOMIC MASS" in line.upper and "EXCESS" in line.upper:
            continue
        # data lines typically start with space and a digit, or "0  1"
        if len(line) < 96:
            continue
        if "#" in line[96:120] if len(line)>120 else False:
            # estimated mass, skip (not experimental)
            fails += 1
            continue
        # AME2020: atomic mass integer often around cols 96-99, frac 100-112 (varies). Try regex at end.
        m = re.search(r"(\d+)\s+(\d+\s*\.\s*\d+)\s*$", line.replace("#", " "))
        # Better known format: last two fields  xxx yyyyyyyyy
        m2 = re.search(r"(\d{1,3})\s+(\d{6,8})\s*$", line)
        # Official: columns 97-99 integer, 101-112 fraction * 1e-6 u, sometimes with space
        try:
            # From AME2020 documentation: atomic mass in micro-u in columns 97-118 or similar.
            # Use the parser style: chars 96-118
            chunk = line[96:118] if len(line)>=118 else ""
            if not chunk.strip or "#" in line[96:min(len(line),126)]:
                if " #" in line or line.find("#")>=90:
                    fails += 1
                    continue
            # split integer.frac
            mm = re.search(r"(\d+)\s*\.\s*(\d+)", line[90:] if len(line)>90 else "")
            if not mm:
                # integer + fractional without a visible dot (micro-u style): 12 000000000
                mm3 = re.search(r"(\d{1,3})\s+(\d{7,12})", line[90:] if len(line)>90 else "")
                if not mm3:
                    continue
                # This is ambiguous; skip rather than invent
                fails += 1
                continue
            aint = int(mm.group(1))
            frac = float("0." + mm.group(2))
            mass_u = aint + frac
        except Exception:
            fails += 1
            continue
        if mass_u <= 0:
            fails += 1
            continue
        # parse name roughly
        nm = line[16:26].strip if len(line)>26 else "nuclide"
        # 1 u = 1.66053906892e-27 kg (CODATA 2022); f = m c^2 / h
        u_kg = 1.66053906892e-27
        f = (mass_u * u_kg * C_LIGHT**2) / H_PLANCK
        add("WEIGHT", "AME2020 %s Compton frequency" % nm, "small/nucleus",
            "AME2020 atomic mass (Wang et al., Chin. Phys. C 45, 030003, 2021, doi:10.1088/1674-1137/abddaf), file mass_1.mas20.txt downloaded this pass. Estimated # masses skipped. f=m c^2/h with u, c, h from CODATA. Derived, not a spectral measurement.",
            mass_u, "u", f, "f=(m_u * u_kg * c^2)/h", sign="+")
        n += 1
    return n, fails

def ingest_core_and_fib:
    # Schumann, HI, CMB, solar p-mode, earth modes, GW150914 paper, 5.82, 528, Fibonacci, 15/16
    def src_sch:
        return "Measured-average Schumann series (Balser and Wagner, J. Geophys. Res. 65, 1839, 1960, and later compilations)."
    for name, f, par, sg in [
        ("Schumann F1", 7.83, "n/a", "-"),
        ("Schumann F2", 14.3, "n/a", "+"),
        ("Schumann F3", 20.8, "n/a", "+"),
        ("Schumann F4", 27.3, "n/a", "+"),
        ("Schumann F5", 33.8, "n/a", "+"),
    ]:
        add("FREQUENCY", name, "large/earth-ionosphere", src_sch, f, "Hz", f, "published measured average", parity=par, sign=sg)
    add("FREQUENCY", "5.82 Hz tonic", "musical-reference",
        "the stated reference tone, used as a musical tonic, not a new physical constant.",
        5.82, "Hz", 5.82, "stated tone", sign="+")
    add("FREQUENCY", "528 Hz colour", "musical-reference",
        "Musical colour tone already in the arrangement. No health claim.",
        528.0, "Hz", 528.0, "stated colour tone", sign="+")
    add("FREQUENCY", "HI 21 cm line", "large/atomic",
        "Hellwig et al., IEEE Trans. Instrum. Meas. 19, 200-209 (1970): 1420405751.768 Hz.",
        1420405751.768, "Hz", 1420405751.768, "published rest frequency", sign="+")
    add("FREQUENCY", "solar p-mode nu_max", "large/star",
        "Envelope peak near 3.10 mHz (Leighton, Noyes and Simon 1962; GONG/BiSON/VIRGO compilations).",
        0.00310, "Hz", 0.00310, "published envelope peak", sign="+")
    add("FREQUENCY", "Earth 0S0 mode", "large/earth",
        "Spheroidal mode 0S0 near 0.8147 mHz (PREM / Park et al., Science 308, 1139, 2005 class).",
        0.0008147, "Hz", 0.0008147, "published mode", sign="+")
    add("FREQUENCY", "Earth 0S2 mode", "large/earth",
        "Spheroidal mode 0S2 near 0.3093 mHz (same mode-table class).",
        0.0003093, "Hz", 0.0003093, "published mode", sign="+")
    add("FREQUENCY", "Earth hum lower edge 2 mHz", "large/earth",
        "Nawa et al., Nature 395, 235 (1998); Nishida, AREPS 41, 719 (2013). Band edge, not a single line.",
        0.002, "Hz", 0.002, "published band edge", sign="+")
    add("FREQUENCY", "Earth hum upper edge 7 mHz", "large/earth",
        "Same sources as the 2 mHz edge.", 0.007, "Hz", 0.007, "published band edge", sign="+")
    add("FREQUENCY", "CMB TT peak-2/peak-1 as ratio on 5.82 Hz", "large/cosmo",
        "Planck 2018 TT peaks 220.6 and 538.1 (A&A 641 Table 5). Multipoles are not hertz; ratio assigned to frequency by sonification convention.",
        538.1/220.6, "ell2/ell1", 5.82*538.1/220.6, "5.82*(ell2/ell1)", sign="+")
    add("FREQUENCY", "GW150914 chirp start", "large/gw",
        "Abbott et al., PRL 116, 061102 (2016): published sweep about 35-150 Hz. Not invented from the GWOSC mass JSON.",
        35.0, "Hz", 35.0, "published bound", sign="+")
    add("FREQUENCY", "GW150914 chirp end", "large/gw",
        "Same PRL 2016 source.", 150.0, "Hz", 150.0, "published bound", sign="+")
    add("FREQUENCY", "Crab Pulsar PSR B0531+21 spin", "large/pulsar",
        "ATNF v2.9.0 P0=33.3924123 ms at MJD 48442.5, f=29.947 Hz. Also in the downloaded ATNF db (live F0 may differ by spin-down).",
        29.947, "Hz", 29.947, "1/P0 at catalogue epoch", sign="+")
    # Fibonacci with parity: F_n odd => negative AND inverse; even => positive
    for n in range(10, 18):
        f = FIB[n]
        odd = (n % 2 == 1)
        parity = "odd" if odd else "even"
        sign = "-" if odd else "+"
        notes = "F%d=%d Hz exact. Parity rule: odds negative and inverse, evens positive. Cassini: F(n-1)F(n+1)-F(n)^2 = (-1)^n. psi^n is negative for odd n." % (n, f)
        add("FREQUENCY", "Fibonacci F%d as Hz" % n, "mathematical/fibonacci",
            "Fibonacci number used as a frequency in hertz, as requested (F15=610, F16=987). 55 Hz also equals A1 if A4=440 Hz (PUBLIC equal-temperament coincidence, not a detection).",
            f, "Hz", float(f), "F_n in Hz", parity=parity, sign=sign, notes=notes)
        if odd:
            # inverse / descending counterpart: the previous Fibonacci (ratio 1/phi limit)
            finv = FIB[n-1]  # F14 for F15, etc., already a descending partner
            add("ANTI/NEGATIVE", "Fibonacci F%d inverse/descending partner F%d" % (n, n-1), "mathematical/fibonacci",
                "Inverted-ratio partner of an odd-index Fibonacci voice (descending ladder). Same Fibonacci sequence, no invented pitch.",
                finv, "Hz", float(finv), "F_{n-1} Hz", parity="odd-inverse", sign="-", notes="inverse arm of odd F_n")
    # 15 and 16 three ways
    add("FREQUENCY", "F15=610 Hz (odd, negative+inverse)", "mathematical/fibonacci",
        "F15=610, odd index: polarity negative and inverse, by the parity rule.",
        610, "Hz", 610.0, "F15 in Hz", parity="odd", sign="-", notes="sweep (a)")
    add("FREQUENCY", "F16=987 Hz (even, positive)", "mathematical/fibonacci",
        "F16=987, even index: positive, by the parity rule.",
        987, "Hz", 987.0, "F16 in Hz", parity="even", sign="+", notes="sweep (a)")
    add("FREQUENCY", "16:15 just semitone on 15 Hz", "mathematical/ratio",
        "The 16:15 ratio (just diatonic semitone) applied as 16 Hz / 15 Hz. Also the 1 Hz beat of 15+16 Hz (c).",
        16.0/15.0, "ratio", 16.0, "16 Hz, so 16:15 with 15 Hz", parity="n/a", sign="+", notes="sweep (b)(c)")
    add("FREQUENCY", "15 Hz tone (with 16 Hz, 1 Hz beat)", "mathematical/ratio",
        "15 Hz + 16 Hz produce a 1 Hz beat, as requested. These are used at the stated hertz (not octave-mapped) so the beat stays 1 Hz.",
        15.0, "Hz", 15.0, "stated 15 Hz", sign="-", notes="sweep (c); odd 15, treated negative by the 15/16 parity reading")
    add("FREQUENCY", "16 Hz tone (with 15 Hz, 1 Hz beat)", "mathematical/ratio",
        "Partner of the 15 Hz tone. Beat = 1 Hz.",
        16.0, "Hz", 16.0, "stated 16 Hz", sign="+", notes="sweep (c); even 16, treated positive")
    # psi conjugate of fib evens/odds
    for n in range(10, 18):
        f = FIB[n] * ABS_PSI
        add("ANTI/NEGATIVE", "F%d * |psi| conjugate" % n, "mathematical/golden",
            "psi=-1/phi; |psi| spacing with a sign flip. Identities phi*psi=-1, phi+psi=1.",
            f, "Hz", f, "F_n * |psi|", parity="odd" if n%2==1 else "even", sign="-", notes="conjugate arm")

def ingest_acoustic:
    # Water at the Bilaniuk & Wong reference temperature 20 C (their polynomial's cited condition)
    c_w = 1482.0  # m/s, order of Bilaniuk & Wong 1993 near 20 C
    R = 10.0  # m, walked lab-cavity size, the-OPEN, not the number
    roots = [2.0816, 3.3421, 4.4934]  # standard spherical-cavity kR table (rigid), first few
    for i, z in enumerate(roots, 1):
        f = z * c_w / (2 * math.pi * R)
        add("ACOUSTIC", "water-filled sphere mode %d (R=10 m walked)" % i, "acoustic/water",
            "Sound speed near 1482 m/s at 20 C from the Bilaniuk & Wong 1993 / Del Grosso & Mader 1972 class. R=10 m is a walked lab size (the-OPEN), not a number the owner stated. kR roots are the standard spherical-cavity table. f=z c/(2 pi R).",
            z, "kR root", f, "f=z c/(2 pi R)", sign="+", notes="20 C is the cited sound-speed condition, not a claim about 'the' stone's water temperature")
    # Stone: density cited, Vp SWEEP if no single downloaded value
    add("STONE", "Aswan granite density 2.679 g/cm3", "material/stone",
        "UCL Digital Egypt / Arnold 1991 class value used earlier in this pass for Aswan granite (~2.679 g/cm3). Not a frequency by itself.",
        2.679, "g/cm3", None, "property, not a tone", notes="property row")
    skip("Stone P-wave speed single value",
         "No single downloaded site measurement for granite/limestone Vp was obtained this run. Acoustic stone modes are a SWEEP over published literature ranges (typically several km/s for granite) rather than one invented central note.",
         0,
         "Density is cited; Vp is swept, not invented.")
    # Wien for water at the sound-speed reference 20 C, labeled as that condition
    T_w = 293.15
    add("TEMPERATURE", "Wien B_nu peak at water sound-speed reference 20 C", "temperature/water",
        "T=293.15 K is the 20 C reference condition of the Bilaniuk & Wong sound-speed work, not a measured tank temperature from this run. Labeled as a PUBLIC reference condition. nu=(x k/h)T.",
        T_w, "K", WIEN_NU_OVER_T * T_w, "nu=(x k/h)*T", notes="reference-condition T, not a new measurement")
    # Lunar surface: cited literature, not in Horizons Moon file
    add("TEMPERATURE", "Wien B_nu peak lunar dayside (Vasavada range mid)", "temperature/moon",
        "Horizons Moon file had no surface T. Vasavada et al., JGR 117, E00H18 (2012) give lunar dayside peak temperatures around 390-400 K and night well below 100 K. No single mid-value is invented as 'the' T: this row uses 390 K as the published lower dayside figure, and the night bound is a SWEEP.",
        390.0, "K", WIEN_NU_OVER_T * 390.0, "nu=(x k/h)*390 K (published dayside lower figure)", notes="sourced literature T; night is SWEEP")
    add("TEMPERATURE", "lunar night T", "temperature/moon",
        "Vasavada et al. 2012 night temperatures are far below 100 K. No single night T is committed. SWEEP.",
        None, "K (SWEEP)", None, "SWEEP", notes="SWEEP, not a committed tone")
    add("TEMPERATURE", "stone T", "temperature/stone",
        "No sourced temperature for 'the stone' was obtained. SWEEP.",
        None, "K (SWEEP)", None, "SWEEP", notes="SWEEP")

def ingest_magnet_light_perc:
    add("MAGNET", "permanent / ferromagnet family", "magnet/sweep",
        "One of three magnet types, as a sweep family. Tesla is the-OPEN: requested and gave no tesla value. Not a card, not invented. Not converted into a cyclotron tone.",
        None, "T (SWEEP)", None, "SWEEP tesla", notes="family only")
    add("MAGNET", "electromagnet family", "magnet/sweep",
        "Second magnet type, sweep family. Tesla stays swept.",
        None, "T (SWEEP)", None, "SWEEP tesla", notes="family only")
    add("MAGNET", "superconducting magnet family", "magnet/sweep",
        "Third magnet type, sweep family. Tesla stays swept. Public lab magnets exist (e.g. ADMX/HAYSTAC tesla values are theirs, not the).",
        None, "T (SWEEP)", None, "SWEEP tesla", notes="family only")
    add("MAGNET", "dia / para / ferro response family", "magnet/sweep",
        "Material response types, sweep families, not a tesla number. Water diamagnetism is a published susceptibility (already used in earlier open files).",
        None, "dimensionless chi (published water value may be used if needed)", None, "sweep / published chi", notes="response family")
    add("LIGHT", "reverse prism / recombination", "light",
        "Newton recombination is the PUBLIC precedent for putting separated light back together. No unsourced wavelength is invented. Solar and lunar Wien peaks are the TEMPERATURE rows used as light-colour tones when composed.",
        None, "n/a", None, "method, not a new line", notes="method row")
    add("LIGHT", "moon focus", "light",
        "Moonlight concentration is limited by etendue / thermodynamics (cannot exceed the lunar-disk brightness temperature). Not a new frequency. Calendar windows already in TIMING are tags, not tones.",
        None, "n/a", None, "constraint, not a tone", notes="method row")
    add("LIGHT", "crystal HOLDGATE capture on beat", "light",
        "Holdgate: store then release when open, timed to the beat. PUBLIC analogies: sample-and-hold, delay-line memory, Liu/Hau 2001 stored light (precedent, not a claim the stone stores light).",
        None, "n/a", None, "gate G_k(t) in the equation", notes="timing gate")
    add("PERCUSSION", "dense-energy ping train", "percussion",
        "Discrete pings locked to a tempo, with timing and density (hit weight) swept. Never a continuous bombardment. Tempo uses 1.00 Hz and a 4 s (0.25 Hz) grid as plain hertz, not as a health quantity.",
        1.0, "Hz tempo", 1.0, "stated ping tempo", sign="+", notes="P(t) in the equation")
    add("WATER", "water as filter and coupling, on or near the stone", "material/water",
        "Water is a filter (impedance, and neutron moderation in the transmission work) and a coupling medium, not the target. Acoustic c(T) from Bilaniuk & Wong. No unsourced T.",
        None, "n/a", None, "medium, not a single tone", notes="medium row")

def skipped_block:
    skip("JPL SBDB all small bodies",
         "The SBDB Query API reported count=1601293 on a probe. The full asteroid/comet period catalog was not downloaded this run (size). Major planets, major moons and several dwarf planets were taken from Horizons OBJ_DATA instead.",
         1601293, "rot_per/per not ingested in full")
    skip("NIST ASD atomic lines for every element",
         "The complete NIST Atomic Spectra Database was not downloaded this run (size; a complete all-element dump is a very large catalog). No ASD line is invented.",
         None, "count not independently verified this run; skipped for size")
    skip("NNDC/ENSDF nuclear levels",
         "Complete ENSDF was not downloaded this run (size).",
         None, "skipped for size")
    skip("CDMS/JPL/Splatalogue complete molecular line lists",
         "Complete radio-frequency molecular catalogs were not downloaded this run (size; hundreds of thousands to millions of lines). No molecular line is invented.",
         None, "skipped for size")
    skip("Kepler/TESS complete nu_max and delta-nu catalogs",
         "No complete asteroseismology catalog file was obtained this run.",
         None, "skipped, not invented")
    skip("Solar g-mode complete catalog",
         "There is no single agreed, complete published catalog of detected solar g-modes to download. The p-mode envelope peak is included from published sources.",
         None, "honest gap")
    skip("Known QPO complete catalog",
         "No single complete public QPO catalog was obtained this run.",
         None, "skipped, not invented")
    skip("GWOSC event peak frequencies",
         "GWOSC allevents JSON was downloaded (671 event records, many versions). Those records generally list masses, not a published peak frequency. ISCO or chirp frequencies were not invented from masses. GW150914 35-150 Hz is included from Abbott et al. PRL 2016 only.",
         671, "frequency missing in JSON; not invented")
    skip("Remaining Horizons moons, all comets",
         "Horizons OBJ_DATA was fetched for 55 major bodies (planets, selected moons, selected dwarf planets). Other moons and all comets were not fetched this run.",
         None, "partial Horizons ingest")
    skip("Per-tone 3D FOCAL-SURROUND scoring of the entire catalog",
         "A full 15^3-grid time-reversal score for every catalog row was not run (compute). Look-elsewhere n uses the full pool size. A shortlist of sourced and requested musical tones was scored against controls.",
         None, "see COMPOSE-.json")

if __name__ == "__main__" and False:
    pass
print("part1_ok")
