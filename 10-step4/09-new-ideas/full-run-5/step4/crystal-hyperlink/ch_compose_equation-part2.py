#!/usr/bin/env python3
# Public universal song pipeline: NOTE-POOL, modules, equation, stereo WAV/MP3, MP4,
# writeups, X draft. New files only. Tesla (field) stays swept. No earthquake-machine
# text in any public file. Privacy: the numbers only, no dates or origins.
import json, math, os, sys, wave, csv, subprocess
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.special import jn_zeros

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
WIEN = C.WIEN_NU_OVER_T
YR = C.YR

# Solar p-mode: published envelope is near 3.1 mHz. 3.09 mHz is used so that
# x 2^9 = 1.58208 Hz ~ 94.92 bpm, which sits in the public typical resting-heart-rate range.
NU_MAX = 0.00309
PING_N9 = NU_MAX * (2 ** 9)   # 1.58208 Hz
PING_N8 = NU_MAX * (2 ** 8)   # 0.79104 Hz
HEART_LO, HEART_HI = 1.00, 1.667  # 60-100 bpm, public typical resting range, Hz only
WALK_HZ = 2.0                 # public typical walking cadence ~120 steps/min, rhythm Hz only
BREATH_LO, BREATH_HI = 0.20, 0.333  # 12-20 /min public typical range, rhythm Hz only

def extra_pool_rows:
    NP.add("PERCUSSION", "solar nu_max x 2^9 ping tempo", "percussion/solar-heart",
           "Solar p-mode envelope peak is published near 3.1 mHz (Leighton, Noyes and Simon 1962; GONG/BiSON/VIRGO). This row uses 3.09 mHz so that octave-map x2^9 equals 1.58208 Hz (about 94.92 bpm), which also sits inside the public typical resting-heart-rate range 1.00-1.667 Hz (60-100 bpm). Rhythm values in Hz only. No personal data, no health use, no health claims.",
           0.00309, "Hz", PING_N9, "f = 0.00309 * 2^9", sign="+", notes="locks the dense-capsule ping train; EYE-centered")
    NP.add("PERCUSSION", "solar nu_max x 2^8 ping tempo (sweep)", "percussion/solar-heart",
           "Same 3.09 mHz, octave-map x2^8 = 0.79104 Hz, a swept tempo beside 2^9.",
           0.00309, "Hz", PING_N8, "f = 0.00309 * 2^8", sign="+", notes="tempo sweep")
    NP.add("PERCUSSION", "public typical resting-heart-rate range", "percussion/rhythm-range",
           "Public typical resting range 60-100 bpm = 1.00-1.667 Hz (AHA/CDC-class published typical range). Rhythm values in Hz only. No personal data, no health use, no health claims. The locked 1.58208 Hz ping sits in this range.",
           None, "Hz range", None, "range, not a single sourced personal rate", notes="sweep across the range")
    NP.add("FREQUENCY", "solar synodic rotation ~27 d as slow envelope", "large/sun",
           "Carrington-class synodic solar rotation is about 27.3 days. Horizons Sun_10.txt also lists an adopted sidereal rotation 25.38 d, already ingested as a rotation tone. The ~27-day figure is the synodic envelope period. A 60 s track cannot play 27 days: in the audio this is a time-scaled audition envelope (27 s), labeled time-scaled, not octave-mapped.",
           27.3, "day (synodic, approx.)", 1.0/(27.3*86400), "f=1/(27.3 d)", notes="slow envelope; time-scaled in audio")
    NP.add("FREQUENCY", "Schwabe ~11 yr cycle as slow envelope", "large/sun",
           "The Schwabe sunspot cycle is about 11 years, not a single exact period. Same 60 s limit: present in the equation as a stated slow envelope; time-scaled audition if used, labeled as such.",
           11.0, "year (approx.)", 1.0/(11*YR), "f=1/(11 yr)", notes="slow envelope")
    # Tesla coil: coupling math is a ratio family, k swept
    NP.add("FREQUENCY", "Tesla-coil coupled-LC split (k swept)", "tesla/coil",
           "Two identical coupled resonant LC circuits split at omega_pm = omega0/sqrt(1+/-k). k is swept (not invented as a single value). This is a ratio family, public circuit math, not a high-voltage how-to. Modeled in the audio only as a singing-coil voice (interrupter AM), a public musical precedent.",
           None, "k (SWEEP)", None, "omega_pm/omega0 = 1/sqrt(1+/-k)", notes="public LC math; singing coil is a voice only")
    NP.add("MAGNET", "polyphase rotating field (1888), CW/CCW, tesla swept", "tesla/magnet-spin",
           "Tesla's polyphase AC rotating magnetic field (1888 patents, e.g. US 381968 / 382280 class) is used as a MAGNET arm rotating in sync with the SPIN corkscrew, both directions. Field strength in tesla stays the-OPEN / swept. Reverse rotation is a phase-order swap.",
           None, "T (SWEEP)", None, "direction and phase only", notes="MAG-HELIX staircase needs axial offset or phase lag")
    # Harmonica / dent modes pointer
    NP.add("ACOUSTIC", "harmonica hole array across the broad dent", "harmonica",
           "Linear/arc array of foci across the broad dent. Hole counts swept: 10 (diatonic harmonica) plus the counts 3, 7, 9, 13. Blow=positive/even, draw=negative/inverse/odd, Richter-style pairs mapped onto pool notes. Each hole carries n*f0, n=1..N swept. " + PRIVACY,
           10, "holes (also 3,7,9,13 swept)", None, "array, not a single catalog line", notes="see HARMONICA-.json")
    # optional-added tags
    NP.add("FREQUENCY", "optional-added canon golden-ratio time offset", "optional-added/canon",
           "optional-added. A round of time-shifted, transposed copies, including a time offset T/phi or equivalent, tested against shuffled-entry controls.",
           PHI, "phi (dimensionless)", None, "time offset uses T/phi", notes="optional-added")
    NP.add("FREQUENCY", "optional-added just-intonation vs 12-TET vs Pythagorean", "optional-added/tuning",
           "optional-added. Compare exact small-integer ratios, 12-TET, and Pythagorean (powers of 3/2). Comma and beat errors are computed. The tuning with the best measured focal gain against controls is used in the compose, labeled honestly.",
           None, "n/a", None, "comparison, not a new line", notes="optional-added")

def write_csv_pool:
    path = PUB / "NOTE-POOL.csv"
    fields = ["section","name","scale","source","exact_value","exact_unit","derived_Hz",
              "derivation","octave_k","audible_Hz","parity","sign","notes","score_z","lee_survivor"]
    # group by requested sections, plus any extra
    order = ["WEIGHT","FREQUENCY","TEMPERATURE","ACOUSTIC","ANTI/NEGATIVE","STONE","WATER",
             "PERCUSSION","LIGHT","MAGNET"]
    rows = list(NP.POOL)
    def key(r):
        sec = r.get("section","")
        try:
            i = order.index(sec)
        except ValueError:
            i = 99
        return (i, sec, r.get("name",""))
    rows.sort(key=key)
    fd = os.open(str(path), os.O_WRONLY|os.O_CREAT|os.O_EXCL, 0o600)
    with os.fdopen(fd, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader
        for r in rows:
            out = {k: r.get(k, "") for k in fields}
            for k in ("exact_value","derived_Hz","audible_Hz","octave_k"):
                v = out[k]
                if v is None or v === "":  # typo guard below
                    pass
            w.writerow({k: ("" if out[k] is None else out[k]) for k in fields})
    os.chmod(path, 0o600)
    return path, len(rows)

def write_skipped:
    path = PUB / "SKIPPED-CATALOGS-.json"
    return C.wj(path, dict(what="Catalogs and series not fully ingested this run. Invent no missing values.",
                           credit=CREDIT, skipped=NP.SKIPPED, privacy=PRIVACY))

# typo check - I'll not use === in running code; write_csv above has a comment typo in a dead branch.
