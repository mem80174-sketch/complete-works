#  /  hybrid fin-block sweep (PN-3 P01/P03). Model-only.
# Pump classes 2/10/50 kPa are ASSUMED (same as /).
# Enhancement j/f multipliers are ASSUMED (labelled). Fuel properties sourced or flagged.
# Sealed/military fuel items are named only and are not modeled here.
from __future__ import annotations
import math, itertools, json, os, csv, time, hashlib
from collections import defaultdict

LIB = '/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY'
RUN = '/workspace/legal/09-new-ideas/run-fin-hybrids-'
import sys
if LIB not in sys.path:
    sys.path.insert(0, LIB)
import simlib as SL

# ----- reuse core model -----
_liq_q73 = SL._liq_q73
_rect = SL._rect_fre_nu73
_quad = SL._quad_U73
_dev = SL._dev_nu73
_pin_Eu = SL._pin_Eu73
_fin_eff = SL._fin_eff_gen73
_best76 = SL._best76
W = SL.W
_MAT = SL._MAT73
_PLATE = list(SL._PLATE73)
_SH = list(SL._SH73)
PLAIN = 'plate (stretched vertical rect duct)'
WAVY = 'wavy plate'
LOUV = 'louvered plate'
OFFS = 'offset-strip plate'
PLATES = [PLAIN, WAVY, LOUV, OFFS]
SHORT = {PLAIN: 'plain', WAVY: 'wavy', LOUV: 'louvered', OFFS: 'offset-strip',
         'pin round': 'pin-round', 'pin hex (the hex)': 'pin-hex',
         'pin elliptical': 'pin-ellip', 'hex honeycomb (the hex lattice)': 'hex-honeycomb',
         'gyroid TPMS sheet lattice': 'gyroid', 'open-cell metal foam': 'foam'}
FM0 = {LOUV: (1.7, 2.2), WAVY: (1.35, 1.6), OFFS: (2.0, 3.5), PLAIN: (1.0, 1.0)}
TIERS = (('C', 2e3), ('M', 1e4), ('P', 5e4))
HGT = (0.06, 0.10, 0.15, 0.30)
LENS = (0.10, 0.30, 0.60, 1.00)
TPR = (2e-4, 3e-4, 5e-4)       # practical wall >= 0.2 mm
SPR = (2e-4, 3e-4, 5e-4, 7e-4)  # practical gap >= 0.2 mm
DT = 20.0
K_JUNC = 0.25   # ASSUMED series zone junction loss coefficient
K_TURN = 1.20   # ASSUMED 180-deg wrap turn loss coefficient

# ASSUMED surface-enhancement multipliers (literature-inspired ranges; NOT bench-tested)
ENH = {
    'none':    dict(j=(1.00, 1.00, 1.00), f=(1.00, 1.00, 1.00), note='baseline, no surface enhancement'),
    'dimples': dict(j=(1.15, 1.40, 1.80), f=(1.25, 1.70, 2.50), note='ASSUMED spherical dimples on channel/pin walls; not bench-tested'),
    'grooves': dict(j=(1.08, 1.25, 1.45), f=(1.15, 1.40, 1.80), note='ASSUMED longitudinal grooves; not bench-tested'),
    'rifling': dict(j=(1.20, 1.55, 2.10), f=(1.40, 2.00, 3.20), note='ASSUMED helical grooves on plate/pin walls; not bench-tested'),
}
ENH_LEVEL = ('worst', 'mid', 'best')  # selectable modes; mid is the headline

# ----- fluids: original 3 unchanged; fuels added as extra modes () -----
# al is always k/(rho*cp). beta unused by the pumped model; stored for completeness.
# T_ref is the temperature of the property set. Flash is a SAFETY FLAG for fuel-as-coolant.

def _al(k, rho, cp):
    return k / (rho * cp)

FUEL_META = {}  # name -> dict of flags/sources; not copied from sealed files

def _add_fuel(name, k, rho, nu, cp, beta, T_ref_C, flash_C, flash_note, source, assumed, usable=True, safety_flag=''):
    props = dict(k=k, rho=rho, nu=nu, cp=cp, beta=beta, al=_al(k, rho, cp))
    FUEL_META[name] = dict(T_ref_C=T_ref_C, flash_C=flash_C, flash_note=flash_note,
                           source=source, assumed=assumed, usable=usable, safety_flag=safety_flag,
                           **props)
    return props

# Existing three ( assumptions, unchanged)
BASE_FLUIDS = {
    'water': SL._LIQ73['water'],
    'dielectric (fluorinated class)': SL._LIQ73['dielectric (fluorinated class)'],
    'oil (mineral-oil class)': SL._LIQ73['oil (mineral-oil class)'],
}
FUEL_META['water'] = dict(T_ref_C=25, flash_C=None, flash_note='non-flammable', source='prior _LIQ73 ()', assumed=[], usable=True, safety_flag='none', **BASE_FLUIDS['water'])
FUEL_META['dielectric (fluorinated class)'] = dict(T_ref_C=25, flash_C=None, flash_note='typically non-flammable class; confirm grade', source='prior _LIQ73 ()', assumed=['all _LIQ73 dielectric properties'], usable=True, safety_flag='confirm grade dielectric strength / compatibility', **BASE_FLUIDS['dielectric (fluorinated class)'])
FUEL_META['oil (mineral-oil class)'] = dict(T_ref_C=40, flash_C=None, flash_note='mineral-oil flash is grade-dependent (often well above 100 C); not set here because _LIQ73 did not store it', source='prior _LIQ73 (); nu=10 cSt', assumed=['flash not in prior table'], usable=True, safety_flag='confirm oil flash/fire point before use as a coolant', **BASE_FLUIDS['oil (mineral-oil class)'])

# Diesel ULSD ~20 C. Engineer Underground / Cengel-type table: rho 830, mu 3 mPa·s, nu 3.614 mm2/s, cp 2050, k 0.14.
# Flash ASTM D975 No.2 min 52 C. beta ~8.3e-4 (Martinez liquid-properties notes, diesel ~830e-6).
_add_fuel('diesel (ULSD class)', k=0.14, rho=830.0, nu=3.614e-6, cp=2050.0, beta=8.3e-4, T_ref_C=20,
          flash_C=52, flash_note='ASTM D975 No. 2 minimum flash 52 C (typical product often a little higher)',
          source='Engineer Underground common-liquids table (~20 C; cites CRC / Cengel appendix); flash ASTM D975',
          assumed=[], safety_flag='FLAMMABLE liquid coolant; keep bulk and leak temps below flash; inerted or sealed loop recommended')

# JP-8 / F-34 ( diesel class). Viscosity closer to kerosene. Martinez: kerosene/Jet A-1 k=0.13, rho=820, cp=2000, mu=2.4 mPa·s at 288 K.
# Flash min 38 C (JP-8 spec). nu = 2.4e-3/820 = 2.93e-6.
_add_fuel('JP-8 / F-34 class', k=0.13, rho=820.0, nu=2.93e-6, cp=2000.0, beta=8.3e-4, T_ref_C=15,
          flash_C=38, flash_note='JP-8 minimum flash about 38 C (lower than ULSD)',
          source='Martinez liquid-properties notes (kerosene / Jet A-1 / RP-1 row); flash from JP-8 class minimum',
          assumed=['beta taken as diesel-class 8.3e-4'], safety_flag='FLAMMABLE; lower flash than ULSD (min ~38 C)')

# HVO / renewable diesel. rho 775-786 at 15 C (CRC Report DP-08-18 / CRC-673 Table 3.2), use mid 780.
# nu 2.5-3.6 mm2/s at 40 C, use mid 3.0e-6. Flash 59 to >125 C, use 59 as conservative min.
# k and cp not found in that CRC table: ASSUMED equal to diesel 20 C table (same hydrocarbon family), labelled.
_add_fuel('renewable diesel (HVO)', k=0.14, rho=780.0, nu=3.0e-6, cp=2050.0, beta=8.3e-4, T_ref_C=40,
          flash_C=59, flash_note='CRC-673 neat HEFA RD flash 59 to >125 C; conservative min 59 C used',
          source='CRC Report DP-08-18 / CRC-673 Table 3.2 (rho, vis, flash). k and cp ASSUMED = diesel 20 C table',
          assumed=['k=0.14 (no sourced HVO k found this run)', 'cp=2050 (no sourced HVO cp in CRC-673; a 2025 SIMEA model table listed 2100 J/kgK at an unspecified state, not used)', 'beta=diesel-class', 'nu is 40 C while diesel table is 20 C'],
          safety_flag='FLAMMABLE; flash often higher than ULSD but treat as a fuel')

# B100. AFDC: SG 0.88, vis 1.9-6.0 mm2/s at 40 C, flash 130 C. k=0.144 and cp=1940 J/kgK from Fuel 285 (2021) 119049 (FIWOME B100).
# Use mid vis 4.0 cSt at 40 C.
_add_fuel('biodiesel B100', k=0.144, rho=880.0, nu=4.0e-6, cp=1940.0, beta=8.3e-4, T_ref_C=40,
          flash_C=130, flash_note='AFDC B100 typical flash 130 C (ASTM D6751 min often 93 or 130 C depending on year/spec)',
          source='AFDC biodiesel basics (rho, vis range, flash 130 C); Fuel 285 (2021) 119049 FIWOME B100 k=0.144 W/mK and cp=1.940 kJ/kgK',
          assumed=['nu mid of 1.9-6.0 cSt at 40 C (=4.0e-6)', 'beta=diesel-class'],
          safety_flag='Combustible liquid; flash much higher than ULSD, still a fuel')

# e-diesel / e-kerosene drop-in. Density from  LHV table: 34.5 MJ/L / 43.5 MJ/kg = 793 kg/m3.
# Other transport properties ASSUMED = diesel 20 C table (drop-in hydrocarbon).
_add_fuel('e-diesel / e-kerosene (drop-in)', k=0.14, rho=793.0, nu=3.614e-6, cp=2050.0, beta=8.3e-4, T_ref_C=20,
          flash_C=52, flash_note='drop-in diesel-class; flash ASSUMED at ULSD minimum 52 C',
          source='rho from  material LHV 34.5 MJ/L / 43.5 MJ/kg. k, nu, cp ASSUMED = diesel 20 C table (drop-in)',
          assumed=['k, nu, cp, beta, flash (drop-in, not separately measured)'],
          safety_flag='FLAMMABLE; treat as diesel-class coolant')

# Dense e-cycloalkane, JP-10-class. NIST IR 6640 + Fortin et al. + MIL-DTL-87107.
# k ~0.111 at ~302 K, 0.067 MPa (NIST IR 6640 app. 1 points 1011-1020 mean).
# nu 2.9697 mm2/s at 298.15 K (NIST IR 6640 Table 8).
# rho ~932 kg/m3 at 298 K (interpolated from 283.15 K 943.4 and 353.15 K 888.7, Table 5) — INTERPOLATED.
# cp INTERPOLATED linearly from Fortin MDSC endpoints 1.282 J/gK at 233 K and 2.266 at 442 K -> ~1.588 J/gK at 298 K.
# flash 54.4 C (MIL-DTL-87107 / Haltermann SDS).
_jp10_cp = 1282.0 + (298.0 - 233.0) / (442.0 - 233.0) * (2266.0 - 1282.0)
_jp10_rho = 943.4 + (298.15 - 283.15) / (353.15 - 283.15) * (888.7 - 943.4)
_add_fuel('dense e-cycloalkane (JP-10-class)', k=0.1114, rho=round(_jp10_rho, 1), nu=2.9697e-6, cp=round(_jp10_cp, 0),
          beta=8.28e-4, T_ref_C=25,
          flash_C=54.4, flash_note='MIL-DTL-87107 / Haltermann JP-10 SDS flash 54.4 C',
          source='NIST IR 6640 (k near 300 K ~0.111 W/mK; nu 2.9697 mm2/s at 298.15 K; density table). cp linear interpolation of Fortin et al. MDSC endpoints. flash MIL-DTL-87107. beta from NIST density slope 283-353 K.',
          assumed=['cp is INTERPOLATED, not a raw 298 K point', 'rho is INTERPOLATED between 283.15 and 353.15 K table values', 'k is the mean of the 0.067 MPa ~302 K NIST points (~0.1114)'],
          safety_flag='FLAMMABLE (flash 54.4 C); JP-10-class synthetic')

# Methanol / e-methanol. Engineer Underground ~20 C: rho 791, mu 0.59 mPa·s, nu 0.746 mm2/s, cp 2530, k 0.20.
# Flash ~11 C (standard SDS / NFPA; closed-cup typically 11-12 C). beta ~1.2e-3 typical — flag if not tightly sourced.
_add_fuel('e-methanol / methanol', k=0.20, rho=791.0, nu=0.746e-6, cp=2530.0, beta=1.20e-3, T_ref_C=20,
          flash_C=11, flash_note='closed-cup flash typically 11-12 C (well below room temperature)',
          source='Engineer Underground common-liquids table (~20 C). flash: standard methanol SDS / NFPA value 11 C',
          assumed=['beta=1.20e-3 (typical published methanol expansion, not re-checked to a single table this run)'],
          safety_flag='HIGH FIRE RISK as a coolant: flash ~11 C, below room temperature; toxic; only a sealed, inerted, listed system would even be consider-able — model mode only')

# LOHC dibenzyltoluene, Marlotherm SH (Eastman product guide). Use 40 C (pumpable). Also store 20 C note.
# 40 C: rho 1029, cp 1.63 kJ/kgK, k 0.1279, nu 16.4 mm2/s. Flash 219 C COC ASTM D92.
# beta ~0.000784 /C at 200 C in the guide; near 40 C use density slope 20-40 C: (1042-1029)/1042/20 = 6.24e-4.
_add_fuel('LOHC dibenzyltoluene (40 C)', k=0.1279, rho=1029.0, nu=16.4e-6, cp=1630.0, beta=6.24e-4, T_ref_C=40,
          flash_C=219, flash_note='Eastman Marlotherm SH flash 219 C COC (ASTM D92); also used as a commercial heat-transfer fluid',
          source='Eastman Marlotherm SH product guide (MT10741) 40 C row and flash 219 C. This is the public LOHC carrier (dibenzyltoluene) from .',
          assumed=['beta from 20-40 C density slope'],
          safety_flag='Much higher flash than diesel (219 C) but still combustible; commercial HTF practice applies. At 20 C nu=47.3 cSt (same guide) — sluggish until warm')

# Named-only / not swept as ambient pumped coolants (kept as modes in the catalog)
NONSWEEP = [
    dict(name='LNG / e-methane', reason='cryogenic liquid; not an ambient pumped fin-block fluid in this model', source=' / '),
    dict(name='liquid hydrogen', reason='cryogenic; not an ambient pumped fin-block fluid', source=' / '),
    dict(name='ammonia (pressurized liquid)', reason='can be a refrigerant/coolant under pressure, toxic; not swept this run because a fair property set at a stated state was not locked to a single sourced table in time. Named as a mode only.', source=' / '),
    dict(name='CNG / 700-bar hydrogen', reason='gas, not a liquid coolant', source=''),
    dict(name='iron powder / metal hydride / Al-seawater / Al-air / batteries', reason='not a pumped liquid working fluid', source=''),
    dict(name='S-E-MILITARY-FUEL-POWER-FILE-READY-SEALED', reason='SEALED military fuel/power item, named only; no details copied', source='new-fuel-/sealed/ (name only)'),
    dict(name='concept-only boron / strained-cage / self-oxidizing classes', reason='concept or excluded; no routes; not used as coolants', source=' CONCEPT_ONLY85'),
]

SWEEP_FLUIDS = list(BASE_FLUIDS.keys) + [
    'diesel (ULSD class)', 'JP-8 / F-34 class', 'renewable diesel (HVO)', 'biodiesel B100',
    'e-diesel / e-kerosene (drop-in)', 'dense e-cycloalkane (JP-10-class)',
    'e-methanol / methanol', 'LOHC dibenzyltoluene (40 C)',
]

def install_fluids:
    """Add fuel coolants into the shared _LIQ73 used by _liq_q73, without changing the original three."""
    for nm in SWEEP_FLUIDS:
        if nm in BASE_FLUIDS:
            continue
        meta = FUEL_META[nm]
        SL._LIQ73[nm] = dict(k=meta['k'], rho=meta['rho'], nu=meta['nu'], cp=meta['cp'], beta=meta['beta'], al=meta['al'])

# ----- physics helpers -----
def _jmfm(shape, jmul=1.0, fmul=1.0):
    j, f = FM0.get(shape, (1.0, 1.0))
    return j * jmul, f * fmul

def _plate_q_custom(shape, fl, dP, H, t, S, mat='Al', dT=DT, L=0.10, jmul=1.0, fmul=1.0, a_extra=0.0):
    """Single plate field with optional j/f multipliers and extra inertial loss (turns/junctions). Reuses  equations."""
    f = SL._LIQ73[fl]; k, rho_s = _MAT[mat]
    rho, nu, kf_, cp = f['rho'], f['nu'], f['k'], f['cp']; mu = rho * nu; Pr = nu / f['al']
    p = S + t
    fre, nui = _rect(min(S, H) / max(S, H))
    Dh = 2 * S * H / (S + H)
    jm, fm = _jmfm(shape, jmul, fmul)
    floor = S / p; area_fin = 2 * H / p; solid = t / p; opn = S / p
    a_ = 0.5 * rho * 1.5 + a_extra
    b_ = fre * fm * mu * L / (2 * Dh ** 2)
    U = _quad(a_, b_, dP)
    Re = U * Dh / nu
    Nu = _dev(nui, Dh, L, Re, Pr) * jm
    h = Nu * kf_ / Dh
    m = math.sqrt(2 * h / (k * t)); x = m * H; et = math.tanh(x) / x if x > 1e-12 else 1.0
    UA = (floor * h + area_fin * h * et)
    cap = rho * cp * U * opn * (H / L)
    q = cap * dT * (1 - math.exp(-UA / cap)) if cap > 0 else 0.0
    pump = U * opn * (H / L) * dP
    mass = rho_s * solid * H
    return q, pump, dP, mass, U, UA, cap

def q_series(zones, fl, dP, H, t, S, mat='Al', dT=DT, L=0.10, jmul=1.0, fmul=1.0):
    """Series hybrid: ordered zones along the flow, equal length unless fracs given. Isothermal-base NTU march.
    Junction loss between zones: K_JUNC ASSUMED 0.25."""
    f = SL._LIQ73[fl]; k, rho_s = _MAT[mat]
    rho, nu, kf_, cp = f['rho'], f['nu'], f['k'], f['cp']; mu = rho * nu; Pr = nu / f['al']
    p = S + t
    fre, nui = _rect(min(S, H) / max(S, H))
    Dh = 2 * S * H / (S + H)
    floor = S / p; area_fin = 2 * H / p; solid = t / p; opn = S / p
    # zones: list of (shape, frac)
    fr = [z[1] if len(z) > 1 else 1.0 / len(zones) for z in zones]
    sfr = sum(fr); fr = [x / sfr for x in fr]
    a_ = 0.5 * rho * 1.5 + (len(zones) - 1) * (0.5 * rho * K_JUNC)  # ASSUMED junctions
    b_ = 0.0
    jms = []; fms = []; Ls = []
    for (shape, *_), fi in zip(zones, fr):
        jm, fm = _jmfm(shape, jmul, fmul)
        Li = fi * L
        b_ += fre * fm * mu * Li / (2 * Dh ** 2)
        jms.append(jm); fms.append(fm); Ls.append(Li)
    U = _quad(a_, b_, dP)
    Re = U * Dh / nu
    cap = rho * cp * U * opn * (H / L)  # same mass flow, footprint 1 m2
    dT_in = dT
    q_tot = 0.0
    for jm, Li in zip(jms, Ls):
        if Li <= 0 or cap <= 0: continue
        Nu = _dev(nui, Dh, Li, Re, Pr) * jm
        h = Nu * kf_ / Dh
        m = math.sqrt(2 * h / (k * t)); x = m * H; et = math.tanh(x) / x if x > 1e-12 else 1.0
        UA = (floor * h + area_fin * h * et) * (Li / L)
        qi = cap * dT_in * (1 - math.exp(-UA / cap))
        q_tot += qi
        dT_in = dT_in - qi / cap
        if dT_in < 0: dT_in = 0.0
    pump = U * opn * (H / L) * dP
    mass = rho_s * solid * H
    return q_tot, pump, dP, mass, U

def q_parallel(zones, fl, dP, H, t, S, mat='Al', dT=DT, L=0.10, jmul=1.0, fmul=1.0):
    """Side-by-side hybrid: same L and dP, width fractions; each branch its own U."""
    q_tot = pump = mass = 0.0; Uflow = 0.0; wsum = 0.0
    for item in zones:
        shape = item[0]; w = item[1] if len(item) > 1 else 1.0 / len(zones)
        qq, pp, _, mm, U, *_ = _plate_q_custom(shape, fl, dP, H, t, S, mat, dT, L, jmul, fmul)
        q_tot += qq * w; pump += pp * w; mass += mm * w; Uflow += U * w; wsum += w
    return q_tot, pump, dP, mass, Uflow / max(wsum, 1e-12)

def q_wrap(shape, fl, dP, H, t, S, mat, dT, L_foot, n_pass=2, jmul=1.0, fmul=1.0):
    """Wrap-around: n_pass of footprint length L_foot, (n_pass-1) turns. K_TURN ASSUMED 1.2."""
    L = n_pass * L_foot
    f = SL._LIQ73[fl]; rho = f['rho']
    a_extra = (n_pass - 1) * (0.5 * rho * K_TURN)
    return _plate_q_custom(shape, fl, dP, H, t, S, mat, dT, L, jmul, fmul, a_extra=a_extra)[:5] + (L,)

def q_double(shape1, shape2, fl, dP, H, t1, S1, t2, S2, mat='Al', dT=DT, L=0.10,
             sep=True, twosided=False, hfrac=0.5, jmul=1.0, fmul=1.0):
    """Double-layer fins. Two stacked fields, heights H1=hfrac*H and H2=(1-hfrac)*H.
    twosided: each layer attached to a hot face (wrapped / two-sided block). q is per m2 footprint (two faces).
    one-sided + separator: lower layer standard; upper layer driven through ASSUMED solid conduction along lower fins.
    no separator: hydraulically blended channels (height-weighted a,b) and a stepped-fin thermal model (ASSUMED).
    """
    H1 = max(1e-4, hfrac * H); H2 = max(1e-4, H - H1)
    k, rho_s = _MAT[mat]
    if twosided:
        # each face sees its own layer, flow split in parallel at same dP (two channels)
        q1, p1, _, m1, U1, *_ = _plate_q_custom(shape1, fl, dP, H1, t1, S1, mat, dT, L, jmul, fmul)
        q2, p2, _, m2, U2, *_ = _plate_q_custom(shape2, fl, dP, H2, t2, S2, mat, dT, L, jmul, fmul)
        return q1 + q2, p1 + p2, dP, m1 + m2, 0.5 * (U1 + U2), 'two-sided'
    if sep:
        q1, p1, _, m1, U1, UA1, cap1 = _plate_q_custom(shape1, fl, dP, H1, t1, S1, mat, dT, L, jmul, fmul)
        q2id, p2, _, m2, U2, UA2, cap2 = _plate_q_custom(shape2, fl, dP, H2, t2, S2, mat, dT, L, jmul, fmul)
        # ASSUMED conduction to the separator through the lower solid fraction
        solid1 = t1 / (t1 + S1)
        Gcond = k * solid1 / H1   # W/m2K
        # upper dT reduced: UA_eff = 1 / (1/Gcond + 1/UA2)
        if UA2 > 0 and Gcond > 0:
            UAup = 1.0 / (1.0 / Gcond + 1.0 / UA2)
            q2 = cap2 * dT * (1 - math.exp(-UAup / cap2)) if cap2 > 0 else 0.0
        else:
            q2 = 0.0
        return q1 + q2, p1 + p2, dP, m1 + m2, 0.5 * (U1 + U2), 'one-sided-sep'
    # no separator, one-sided: ONE floor (the base). Stepped-fin efficiency along height.
    # Same-shape / same-pitch must nearly match a single fin of height H (not ~2x). Prior open model double-counted the floor and is corrected here.
    f = SL._LIQ73[fl]; rho, nu, kf_, cp = f['rho'], f['nu'], f['k'], f['cp']; mu = rho * nu; Pr = nu / f['al']
    def coeffs(shape, t, Sg, Hi):
        pch = Sg + t; fre, nui = _rect(min(Sg, Hi) / max(Sg, Hi)); Dh = 2 * Sg * Hi / (Sg + Hi)
        jm, fm = _jmfm(shape, jmul, fmul)
        a = 0.5 * rho * 1.5; b = fre * fm * mu * L / (2 * Dh ** 2)
        opn = Sg / pch
        return a, b, jm, nui, Dh, opn, pch, t, Sg, Hi
    c1 = coeffs(shape1, t1, S1, H1); c2 = coeffs(shape2, t2, S2, H2)
    w1, w2 = H1 / H, H2 / H
    a_ = 0.5 * (c1[0] + c2[0]); b_ = w1 * c1[1] + w2 * c2[1]
    U = _quad(a_, b_, dP)
    def conv(c, U):
        a, b, jm, nui, Dh, opn, pch, t, Sg, Hi = c
        Re = U * Dh / nu
        Nu = _dev(nui, Dh, L, Re, Pr) * jm
        h = Nu * kf_ / Dh
        return h, opn, pch, t, Sg, Hi
    h1, opn1, p1, tt1, Sg1, Hi1 = conv(c1, U)
    h2, opn2, p2, tt2, Sg2, Hi2 = conv(c2, U)
    m1 = math.sqrt(2 * h1 / (k * tt1)); m2 = math.sqrt(2 * h2 / (k * tt2))
    # upper (adiabatic tip) admittance per fin (unit depth): k t m tanh(m H)
    Y2_fin = (k * tt2 * m2) * math.tanh(m2 * Hi2) if m2 * Hi2 > 0 else 0.0
    # joint: scale by pitch ratio (different fin counts — ASSUMED matching at the step)
    Y_tip_per_lower = Y2_fin * (p1 / p2) if p2 > 0 else 0.0
    mu_ = Y_tip_per_lower / (k * tt1 * m1) if (k * tt1 * m1) > 0 else 0.0
    x1 = m1 * Hi1
    sh, ch = math.sinh(x1), math.cosh(x1)
    q_fin_per = (k * tt1 * m1) * (sh + mu_ * ch) / (ch + mu_ * sh) if (ch + mu_ * sh) != 0 else 0.0
    UA = h1 * (Sg1 / p1) + q_fin_per / p1   # one floor + stepped fins, per m2 footprint
    cap = rho * cp * U * (opn1 * H1 + opn2 * H2) / L
    q = cap * dT * (1 - math.exp(-UA / cap)) if cap > 0 else 0.0
    pump = U * (opn1 * H1 + opn2 * H2) / L * dP
    mass = rho_s * ((tt1 / p1) * H1 + (tt2 / p2) * H2)
    return q, pump, dP, mass, U, 'one-sided-open'

def q_single(shape, fl, dP, H, t, S, mat='Al', dT=DT, L=0.10, jmul=1.0, fmul=1.0):
    if (jmul != 1.0 or fmul != 1.0) and shape in PLATES:
        return _plate_q_custom(shape, fl, dP, H, t, S, mat, dT, L, jmul, fmul)[:5]
    if (jmul != 1.0 or fmul != 1.0) and shape.startswith('pin'):
        # reuse _liq_q73 then scale? Better: temporarily not. Apply by calling _liq_q73 at an adjusted dP is wrong.
        # Use pin branch of _liq_q73 is closed. Approximate: get baseline, then re-run with patched Eu/Nu — skip and implement thin wrapper.
        return _pin_enhanced(shape, fl, dP, H, t, S, mat, dT, L, jmul, fmul)
    return _liq_q73(shape, fl, dP, H, t, S, mat, (0.0, 0.0), False, dT, L)

def _pin_enhanced(shape, fl, dP, H, t, S, mat, dT, L, jmul, fmul):
    """Pin field with ASSUMED Nu and Euler multipliers (dimple/groove/rifling on pin walls)."""
    f = SL._LIQ73[fl]; k, rho_s = _MAT[mat]
    rho, nu, kf_, cp = f['rho'], f['nu'], f['k'], f['cp']; Pr = nu / f['al']
    d = t
    if shape == 'pin elliptical':
        PT, PL = S + d, S + 2 * d; per = 4.84 * d; Ap = math.pi * d * d / 2; Eum, Num = 0.6, 0.9; dd = d
    elif shape == 'pin hex (the hex)':
        PT = PL = S + d; per = 6 * d / math.sqrt(3); Ap = 3 * math.sqrt(3) / 2 * (d / math.sqrt(3)) ** 2; Eum, Num = 1.05, 0.95; dd = d
    else:
        PT = PL = S + d; per = math.pi * d; Ap = math.pi * d * d / 4; Eum, Num = 1.0, 1.0; dd = d
    Eum *= fmul; Num *= jmul
    rows = max(1.0, L / PL); opn = 1 - dd / PT; sq = PT * PL
    lo, hi = 1e-6, 50.0
    for _ in range(50):
        Uc = 0.5 * (lo + hi); Um = Uc / max(opn, 1e-3); Re = Um * dd / nu
        dpc = rows * Eum * _pin_Eu(Re) * 0.5 * rho * Um ** 2
        lo, hi = (Uc, hi) if dpc < dP else (lo, Uc)
    Uc = 0.5 * (lo + hi); Um = Uc / max(opn, 1e-3); Re = Um * dd / nu
    Nu = (0.9 * Re ** 0.4 if Re <= 100 else 0.52 * Re ** 0.5) * Pr ** 0.36 * Num; Nu = max(Nu, 2.0); h = Nu * kf_ / dd
    et = _fin_eff(h, k, per, Ap, H); area_fin = per * H / sq; solid = Ap / sq; floor = 1 - solid
    q = dT * (floor * h + area_fin * h * et); cap = rho * cp * Uc * opn * (H / L)
    q = cap * dT * (1 - math.exp(-q / dT / cap)) if cap > 0 else 0.0
    return q, Uc * opn * (H / L) * dP, dP, rho_s * solid * H, Uc

def _geom_plate:
    for t in TPR:
        for Sgap in SPR:
            yield t, Sgap

def _geom_shape(shape):
    if shape in PLATES:
        return _geom_plate
    # reuse prior lists but keep practical >= 0.2 mm when it is a wall/gap
    ts = SL._tlist73(shape); ss = SL._slist73(shape)
    out = []
    for t in ts:
        for s in ss:
            if shape.startswith('open-cell'):
                out.append((t, s))  # t is solid fraction
            elif shape.startswith('gyroid'):
                if t >= 1e-4 and s >= 6e-4:
                    out.append((t, s))
            else:
                if t >= 2e-4 and s >= 2e-4:
                    out.append((t, s))
    return out

def best_of(eval_fn, geoms):
    best = None
    for t, s in geoms:
        try:
            r = eval_fn(t, s)
        except Exception:
            continue
        q = r[0]
        if best is None or q > best[0]:
            best = r + (t, s)
    return best

# ----- combo catalog -----
def combo_catalog:
    """All selectable modes. Never drop an either/or side."""
    rows = []
    # singles (plate + comparison shapes)
    for sh in _SH:
        rows.append(dict(family='single', name=SHORT.get(sh, sh), shapes=(sh,), kind='single', comparison=(sh not in PLATES and sh != 'pin elliptical' and sh != 'pin round' and not sh.startswith('open') and not sh.startswith('gyroid'))))
        # mark hex honeycomb / hex pins as comparison-only in later reporting; still computed
    # series 2 and 3 ordered (distinct shapes)
    for n in (2, 3):
        for seq in itertools.permutations(PLATES, n):
            nm = 'series-' + '>'.join(SHORT[s] for s in seq)
            rows.append(dict(family='series-%d' % n, name=nm, shapes=seq, kind='series', comparison=False))
    # side-by-side 2-zone: ordered distinct + 50/50 and 30/70 (30 on first)
    for seq in itertools.permutations(PLATES, 2):
        for split, tag in (((0.5, 0.5), '50-50'), ((0.3, 0.7), '30-70')):
            nm = 'parallel-' + '+'.join(SHORT[s] for s in seq) + '-' + tag
            rows.append(dict(family='parallel-2', name=nm, shapes=seq, kind='parallel', split=split, comparison=False))
    # side-by-side 3-zone ordered, equal width
    for seq in itertools.permutations(PLATES, 3):
        nm = 'parallel-' + '+'.join(SHORT[s] for s in seq) + '-eq'
        rows.append(dict(family='parallel-3', name=nm, shapes=seq, kind='parallel', split=(1/3, 1/3, 1/3), comparison=False))
    # double-layer
    for s1 in PLATES:
        for s2 in PLATES:
            for sep in (True, False):
                for side in ('one-sided', 'two-sided'):
                    for pitch in ('same', 'diff'):
                        nm = 'dbl-%s/%s-%s-%s-%s' % (SHORT[s1], SHORT[s2], 'sep' if sep else 'open', side, pitch)
                        rows.append(dict(family='double', name=nm, shapes=(s1, s2), kind='double',
                                         sep=sep, twosided=(side == 'two-sided'), pitch=pitch, comparison=False))
    # surface enhancements on plates and pins, three multiplier levels (modes)
    for sh in PLATES + ['pin round', 'pin elliptical', 'pin hex (the hex)']:
        for enh in ('dimples', 'grooves', 'rifling'):
            for lvl in ENH_LEVEL:
                nm = 'enh-%s-%s-%s' % (SHORT[sh], enh, lvl)
                rows.append(dict(family='enhancement', name=nm, shapes=(sh,), kind='enhance',
                                 enh=enh, level=lvl, comparison=False))
    # wrap-around (2 and 3 pass) of each plate at two footprint lengths
    for sh in PLATES:
        for npass in (2, 3):
            for Lf in (0.15, 0.30):
                nm = 'wrap-%s-%dpass-Lf%dcm' % (SHORT[sh], npass, int(Lf * 100))
                rows.append(dict(family='wrap', name=nm, shapes=(sh,), kind='wrap', npass=npass, L_foot=Lf, comparison=False))
    return rows

def size_class(H, L, family):
    # small: short path and not-tall; large: long path or tall (the oil-for-large hypothesis)
    if family == 'wrap':
        return 'wrap'
    if H <= 0.10 and L <= 0.15:
        return 'small'
    if H >= 0.15 and L >= 0.50:
        return 'large'
    return 'mid'

def eval_combo(c, fl, mat, dP, H, L):
    kind = c['kind']
    if kind == 'single':
        sh = c['shapes'][0]
        b = best_of(lambda t, s: q_single(sh, fl, dP, H, t, s, mat, DT, L), _geom_shape(sh))
        return b
    if kind == 'series':
        seq = c['shapes']
        b = best_of(lambda t, s: q_series([(sh,) for sh in seq], fl, dP, H, t, s, mat, DT, L), _geom_plate)
        return b
    if kind == 'parallel':
        seq = c['shapes']; sp = c['split']
        zones_fn = lambda t, s: q_parallel(list(zip(seq, sp)), fl, dP, H, t, s, mat, DT, L)
        return best_of(zones_fn, _geom_plate)
    if kind == 'enhance':
        sh = c['shapes'][0]; enh = c['enh']; lvl = c['level']
        jmul = ENH[enh]['j'][ENH_LEVEL.index(lvl)]
        fmul = ENH[enh]['f'][ENH_LEVEL.index(lvl)]
        return best_of(lambda t, s: q_single(sh, fl, dP, H, t, s, mat, DT, L, jmul, fmul), _geom_shape(sh))
    if kind == 'wrap':
        sh = c['shapes'][0]; npass = c['npass']; Lf = c['L_foot']
        # wrap ignores the grid L; uses L_foot * npass
        return best_of(lambda t, s: q_wrap(sh, fl, dP, H, t, s, mat, DT, Lf, npass)[:5], _geom_plate)
    if kind == 'double':
        s1, s2 = c['shapes']
        def ev(t, s):
            t2, s2g = (t, s) if c['pitch'] == 'same' else (t, min(7e-4, s * 1.5) if s * 1.5 >= 2e-4 else 3e-4)
            return q_double(s1, s2, fl, dP, H, t, s, t2, s2g, mat, DT, L, sep=c['sep'], twosided=c['twosided'])[:5]
        return best_of(ev, _geom_plate)
    return None

def run_sweep(outdir=None, quick=False):
    """Full model sweep. quick=True uses a reduced L/H set for debugging."""
    install_fluids
    outdir = outdir or os.path.join(RUN, 'scratch')
    os.makedirs(outdir, exist_ok=True)
    combos = combo_catalog
    heights = HGT if not quick else (0.10, 0.30)
    lengths = LENS if not quick else (0.10, 0.60)
    mats = ('Al', 'Cu')
    t0 = time.time
    rows = []
    # For wrap and for non-wrap, loop L only when kind uses L
    n_eval = 0
    for c in combos:
        uses_L = c['kind'] != 'wrap'
        Ls = lengths if uses_L else (None,)
        for fl in SWEEP_FLUIDS:
            for mat in mats:
                for tier, dP in TIERS:
                    for H in heights:
                        for L in Ls:
                            b = eval_combo(c, fl, mat, dP, H, L if L is not None else 0.10)
                            n_eval += 1
                            if not b:
                                continue
                            q, pump, dPu, mass, U, t, s = b[0], b[1], b[2], b[3], b[4], b[-2], b[-1]
                            Luse = (c['L_foot'] * c['npass']) if c['kind'] == 'wrap' else L
                            rows.append({
                                'family': c['family'], 'combo': c['name'], 'kind': c['kind'],
                                'fluid': fl, 'material': mat, 'tier': tier, 'pump_Pa': int(dP),
                                'H_mm': int(round(H * 1e3)), 'L_m': round(Luse, 3),
                                'size_class': size_class(H, Luse, c['family']),
                                't_mm': round(t * 1e3, 3) if t < 1 else t,  # foam solid frac if >=1? foam t is 0.03-0.12
                                'gap_mm': round(s * 1e3, 3) if s < 0.05 else s,
                                'q_W_m2': round(q, 1), 'pump_W_m2': round(pump, 2),
                                'mass_kg_m2': round(mass, 3), 'U_m_s': round(U, 4),
                                'comparison_only': bool(c.get('comparison') or (c['kind']=='single' and c['shapes'][0] in ('hex honeycomb (the hex lattice)', 'pin hex (the hex)'))),
                                'twosided': bool(c.get('twosided')),
                                'enh': c.get('enh', ''), 'enh_level': c.get('level', ''),
                                'assumed': 'pump classes ASSUMED; K_JUNC=0.25 and K_TURN=1.2 ASSUMED; enh j/f ASSUMED if set',
                            })
    dt = time.time - t0
    # rank
    rows.sort(key=lambda r: -r['q_W_m2'])
    for i, r in enumerate(rows, 1):
        r['rank'] = i
    csv_path = os.path.join(outdir, 'FIN-HYBRID-SWEEP-.csv')
    if rows:
        with open(csv_path, 'w', newline='') as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys))
            w.writeheader; w.writerows(rows)
        os.chmod(csv_path, 0o600)
    # sanity: same-shape 2-zone series vs single, one case
    install_fluids
    q_s, *_ = q_series([(PLAIN,), (PLAIN,)], 'water', 1e4, 0.10, 2e-4, 2e-4, 'Al', DT, 0.10)
    q_1 = _liq_q73(PLAIN, 'water', 1e4, 0.10, 2e-4, 2e-4, 'Al', (0.0, 0.0), False, DT, 0.10)[0]
    summary = dict(n_rows=len(rows), n_combos=len(combos), n_fluids=len(SWEEP_FLUIDS),
                   elapsed_s=round(dt, 2), n_eval=n_eval,
                   series_equal_plain_vs_single=dict(series=round(q_s, 2), single=round(q_1, 2),
                                                     rel=round(q_s / q_1, 4) if q_1 else None),
                   K_JUNC_ASSUMED=K_JUNC, K_TURN_ASSUMED=K_TURN,
                   enh_ASSUMED={k: {kk: ENH[k][kk] for kk in ('j', 'f', 'note')} for k in ENH if k != 'none'})
    json_path = os.path.join(outdir, 'sweep-meta-.json')
    with open(json_path, 'w') as f:
        json.dump(summary, f, indent=2)
    os.chmod(json_path, 0o600)
    return rows, summary, csv_path

# ----- registered library functions (W worst/mid/best) -----
_CACHE = {}

def _load_rows:
    p = os.path.join(RUN, 'scratch', 'FIN-HYBRID-SWEEP-.csv')
    if not os.path.isfile(p):
        return []
    with open(p) as f:
        return list(csv.DictReader(f))

def fin_hybrid_combo_sweep_t3369u:
    """ hybrid plain/wavy/louvered/offset-strip sweep (series and side-by-side, 2 and 3 zones), plus double-layer, dimple/groove/rifling, size/height/wrapped length, C/M/P, and  fuel-as-coolant modes. worst/mid/best = lowest / median / highest gain of the best hybrid vs the best single plate shape, mid tier, Al, H 100 mm, L 0.1 m, water/dielectric/oil only (core three). All numbers MODEL, pump classes ASSUMED."""
    rows = [r for r in _load_rows if r]
    def qf(r): return float(r['q_W_m2'])
    gains = []
    for fl in BASE_FLUIDS:
        sub = [r for r in rows if r['fluid']==fl and r['material']=='Al' and r['tier']=='M'
               and int(r['H_mm'])==100 and abs(float(r['L_m'])-0.10)<1e-6 and r['enh']=='' and r['twosided']=='False']
        singles = [r for r in sub if r['kind']=='single' and r['comparison_only']=='False' and r['family']=='single']
        # plate singles only for the "best single shape" baseline
        plate_s = [r for r in singles if any(x in r['combo'] for x in ('plain','wavy','louvered','offset-strip')) or r['combo'] in ('plain','wavy','louvered','offset-strip','pin-round','pin-ellip')]
        # actually SHORT names
        base = [r for r in sub if r['kind']=='single' and r['combo'] in ('plain','wavy','louvered','offset-strip')]
        hyb = [r for r in sub if r['kind'] in ('series','parallel')]
        if not base or not hyb: continue
        bq = max(qf(r) for r in base); hq = max(qf(r) for r in hyb)
        gains.append(hq / bq - 1.0)
    if not gains:
        return {**W(0, 0, 0, 'no rows yet', 'Run the sweep first', 'model'), 'n': 0}
    gains.sort
    w, m, b = gains[0], gains[len(gains)//2], gains[-1]
    return {**W(round(w*100, 2), round(m*100, 2), round(b*100, 2),
                '% gain of best 2/3-zone plate hybrid vs best single plate, mid tier Al H100 L0.1, core three fluids (worst/median/best fluid)',
                'Hybrid vs single-shape gain (model, ASSUMED pumps): worst %.2f%%, mid %.2f%%, best %.2f%%. Enhancement and two-sided rows excluded from this headline.' % (w*100, m*100, b*100),
                'pumped liquid model ; K_JUNC ASSUMED 0.25; bench test needed'),
            'gains': gains, 'n_rows': len(rows)}

def fin_double_layer_t3369u:
    """First test of double-layered fins (never tested before ). worst/mid/best = gain of the best one-sided double-layer vs best single plate, mid tier, Al, H100, L0.1, over the core three fluids."""
    rows = _load_rows
    def qf(r): return float(r['q_W_m2'])
    gains = []
    for fl in BASE_FLUIDS:
        sub = [r for r in rows if r['fluid']==fl and r['material']=='Al' and r['tier']=='M'
               and int(r['H_mm'])==100 and abs(float(r['L_m'])-0.10)<1e-6]
        base = [r for r in sub if r['kind']=='single' and r['combo'] in ('plain','wavy','louvered','offset-strip')]
        dbl = [r for r in sub if r['kind']=='double' and r['twosided']=='False']
        if not base or not dbl: continue
        gains.append(max(qf(r) for r in dbl) / max(qf(r) for r in base) - 1.0)
    if not gains:
        return {**W(0,0,0,'no rows','Run the sweep first','model')}
    gains.sort
    return {**W(round(gains[0]*100,2), round(gains[len(gains)//2]*100,2), round(gains[-1]*100,2),
                '% gain best one-sided double-layer vs best single plate (mid, Al, H100, L0.1; worst/median/best of 3 fluids)',
                'Double-layer (one-sided) model gain: %.2f / %.2f / %.2f %% (ASSUMED stack conduction when a separator is present). Two-sided / wrapped faces are reported separately and are not in this number.' % (gains[0]*100, gains[len(gains)//2]*100, gains[-1]*100),
                'ASSUMED separator conduction; bench test needed')}

def fin_surface_enhancement_t3369u:
    """Dimple / groove / rifling modes. worst/mid/best = mid-multiplier gain vs the same unenhanced shape, water, Al, mid tier, H100, L0.1, over the four plate shapes (min/median/max). Multipliers are ASSUMED."""
    rows = _load_rows
    def qf(r): return float(r['q_W_m2'])
    out = {}
    for enh in ('dimples','grooves','rifling'):
        gs = []
        for sh in ('plain','wavy','louvered','offset-strip'):
            base = [r for r in rows if r['fluid']=='water' and r['material']=='Al' and r['tier']=='M'
                    and int(r['H_mm'])==100 and abs(float(r['L_m'])-0.10)<1e-6 and r['kind']=='single' and r['combo']==sh]
            enh_r = [r for r in rows if r['fluid']=='water' and r['material']=='Al' and r['tier']=='M'
                     and int(r['H_mm'])==100 and abs(float(r['L_m'])-0.10)<1e-6 and r['kind']=='enhance'
                     and r['combo']=='enh-%s-%s-mid' % (sh, enh)]
            if base and enh_r:
                gs.append(qf(enh_r[0]) / qf(base[0]) - 1.0)
        out[enh] = gs
    flat = out.get('rifling') or [0]
    flat=sorted(flat)
    return {**W(round(flat[0]*100,2), round(flat[len(flat)//2]*100,2), round(flat[-1]*100,2),
                '% gain rifling-mid vs same unenhanced plate (water Al mid H100 L0.1; min/median/max over 4 plates). Multipliers ASSUMED.',
                'Rifling mid-multiplier gain (ASSUMED j/f): %s. Dimple and groove gains stored in .by_enh. NOT bench-tested.' % out,
                'ASSUMED j/f multipliers; bench test required'), 'by_enh': out}

def fin_oil_large_vs_hybrid_small_t3369u:
    """The hypothesis: oil (and large) wins on the biggest stuff; other hybrids win on smaller units. worst/mid/best = q(oil, large, best combo, mid, Al) / q(water, small, best hybrid, mid, Al) and the two other core-fluid comparisons as mid/best as defined in the note. Returns the raw comparison table."""
    rows = _load_rows
    def qf(r): return float(r['q_W_m2'])
    def best(fl, size, kinds, H=None, L=None, mat='Al', tier='M', twosided=False):
        cand=[]
        for r in rows:
            if r['fluid']!=fl or r['material']!=mat or r['tier']!=tier: continue
            if r['twosided']!='False' and not twosided: continue
            if r['kind'] not in kinds: continue
            if size and r['size_class']!=size: continue
            if H is not None and int(r['H_mm'])!=H: continue
            if L is not None and abs(float(r['L_m'])-L)>1e-6: continue
            cand.append(r)
        return max(cand, key=qf) if cand else None
    oil_large = best('oil (mineral-oil class)', 'large', ('single','series','parallel','double','enhance'))
    # water/dielectric/hybrids on small
    tab = {}
    for fl in SWEEP_FLUIDS:
        tab[fl] = {
            'best_small': best(fl, 'small', ('single','series','parallel','double','enhance')),
            'best_large': best(fl, 'large', ('single','series','parallel','double','enhance')),
        }
    # headline ratios
    ratios=[]
    note={}
    if oil_large:
        for fl in ('water','dielectric (fluorinated class)','diesel (ULSD class)'):
            sm = tab[fl]['best_small']
            if sm:
                ratios.append(qf(oil_large)/qf(sm))
                note[fl]=dict(oil_large_q=qf(oil_large), small_q=qf(sm), small_combo=sm['combo'], oil_combo=oil_large['combo'])
    ratios=sorted(ratios) or [0,0,0]
    return {**W(round(ratios[0],3), round(ratios[len(ratios)//2],3), round(ratios[-1],3),
                'q oil-large best / q (water or dielectric or diesel)-small best, mid Al, one-sided (worst/median/best of those three)',
                'Hypothesis test (model): oil on large vs others on small. Ratios %s. See table. W/m2 is not the same as total watts on a larger footprint; total W also reported in the write-up.' % note,
                'ASSUMED pumps; size_class cut: small H<=100 mm and L<=0.15 m; large H>=150 mm and L>=0.50 m'),
            'table_keys': {k: {kk: (vv['combo'] if vv else None, float(vv['q_W_m2']) if vv else None) for kk,vv in v.items} for k,v in tab.items if True}}

def fin_tier_order_t3369u:
    """Check C < M < P on q for every same combo/fluid/material/H/L. worst/mid/best = number of violations / 0 / total compared groups. The owner may make exceptions; violations are reported, not silently dropped."""
    rows = _load_rows
    groups=defaultdict(dict)
    for r in rows:
        key=(r['combo'], r['fluid'], r['material'], r['H_mm'], r['L_m'])
        groups[key][r['tier']] = float(r['q_W_m2'])
    viol=[]; n=0
    for key, d in groups.items:
        if not all(t in d for t in ('C','M','P')): continue
        n += 1
        if not (d['C'] <= d['M'] + 1e-6 and d['M'] <= d['P'] + 1e-6):
            viol.append((key, d))
    return {**W(len(viol), 0, n, 'tier-order violations / zero / groups compared (want C <= M <= P in q)',
                'Tier order C <= M <= P holds in %d of %d comparable groups; violations %d. Exceptions listed in .violations (capped).' % (n-len(viol), n, len(viol)),
                'same model'), 'n_violations': len(viol), 'n_groups': n,
            'violations': [{'combo':v[0][0],'fluid':v[0][1],'mat':v[0][2],'H':v[0][3],'L':v[0][4],'C':v[1]['C'],'M':v[1]['M'],'P':v[1]['P']} for v in viol[:25]]}

def fin_fuel_coolant_modes_t3369u:
    """: the new fuels and diesels as extra coolant modes. worst/mid/best = best mid-tier Al H100 L0.1 q among (LOHC or B100 or diesel) as a fraction of water, mid, worst-of-those / mid / best-of-those. Flash flags in .meta. Sealed military fuel named only, not modeled."""
    rows=_load_rows
    def bestq(fl):
        cand=[r for r in rows if r['fluid']==fl and r['material']=='Al' and r['tier']=='M'
              and int(r['H_mm'])==100 and abs(float(r['L_m'])-0.10)<1e-6 and r['twosided']=='False'
              and r['kind'] in ('single','series','parallel')]
        return max((float(r['q_W_m2']) for r in cand), default=None)
    wq=bestq('water')
    fuels=['diesel (ULSD class)','JP-8 / F-34 class','renewable diesel (HVO)','biodiesel B100',
           'e-diesel / e-kerosene (drop-in)','dense e-cycloalkane (JP-10-class)',
           'e-methanol / methanol','LOHC dibenzyltoluene (40 C)','oil (mineral-oil class)']
    rel={}
    for fl in fuels:
        q=bestq(fl)
        rel[fl]=None if (q is None or not wq) else round(q/wq, 4)
    vals=sorted(v for v in rel.values if v is not None) or [0]
    return {**W(vals[0], vals[len(vals)//2], vals[-1],
                'best mid Al H100 L0.1 q of each fuel-coolant / water (worst/median/best fuel in the set)',
                'Fuel-as-coolant modes are selectable. Relative to water (model): %s. Every fuel mode carries a flash/safety flag. Sealed military fuel is named only and was not modeled.' % rel,
                'sourced properties where cited in FUEL_META; assumed values flagged'),
            'vs_water': rel, 'nonsweep': [x['name'] for x in NONSWEEP]}

def sealed_choices_t3369u:
    C = [
        ('SC--1', 'Bench-test the top 3 hybrid plate combos and the mid-multiplier dimple / groove / rifling modes (the j/f multipliers are ASSUMED).'),
        ('SC--2', 'Bench-test double-layer fins (one-sided with and without a separator, and two-sided wrapped) — never tested before this run.'),
        ('SC--3', 'If fuel-as-coolant is to be used, have counsel and a fire-protection review of flash point, leak, and listed-equipment rules before any loop is built. Methanol flash is about 11 C.'),
    ]
    return {**W(len(C), len(C), len(C), 'new optional design choices', '%d sealed choices' % len(C), 'list'), 'choices': C}

def adopt_everywhere_t3369u:
    M = {'HHYBRIDFIN': 'fin_hybrid_combo_sweep_', 'HDOUBLEFIN': 'fin_double_layer_',
         'HENHFIN': 'fin_surface_enhancement_', 'HOILLARGE': 'fin_oil_large_vs_hybrid_small_',
         'HFUELCOOL': 'fin_fuel_coolant_modes_', 'HTIERORD': 'fin_tier_order_'}
    return {**W(len(M), len(M), len(M), 'keys mapped to sims', '%d keys mapped' % len(M), 'registry map'), 'map': M}

if __name__ == '__main__':
    rows, meta, path = run_sweep(quick='--quick' in sys.argv)
    print('rows', meta['n_rows'], 'elapsed', meta['elapsed_s'], 'path', path)
    print('sanity', meta['series_equal_plain_vs_single'])
