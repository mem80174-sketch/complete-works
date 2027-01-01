"""PRIVATE MAX DEC10 sims (strictly private). Labels: PUBLISHED (exact, unrounded, with source), DERIVED (math from labeled inputs),
MODELED (simple model, pointer only), ASSUMED (sweep input), CARRIED (value copied unchanged from the Dec 10 R2 run). No over-unity.
No nuclear, blast, weapon or element-change numbers are computed here (non-harm boundary; small energy-only units only)."""
import json, math, os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'PRIVATE_SIMS.json')
R2 = json.load(open('/workspace/legal/09-new-ideas/SUPER-COMBINE-DEC10-R2/sims/SIMS.json'))
S = {}
def put(k, label, unit, w, m, b, verdict, src='', tier='', cls=''):
    S[k] = dict(label=label, unit=unit, worst=w, mid=m, best=b, verdict=verdict, src=src, tier=tier, cls=cls)

# --- PUBLISHED constants (exact as published) ---
SIGMA = 5.670374419e-8      # W m^-2 K^-4, CODATA 2018 (exact from defined constants)
S0 = 1360.8; S0_U = 0.5     # W/m^2 total solar irradiance, Kopp & Lean 2011 GRL 38 L01706
R_EQ = 6378137.0            # m, WGS 84 equatorial radius
T_SID = 86164.0905          # s, sidereal day
H_GEO = 35786e3             # m, geostationary altitude above equator (35,786 km)
LAM = 858e-9                # m, laser wavelength of the Fraunhofer ISE 2021 GaAs converter result
ETA_PPC = 0.689             # Fraunhofer ISE 2021 GaAs thin-film photonic power converter, 68.9 % at 858 nm

# 1. Space beaming side of the light path (HelioMesh / Sunreach, held for counsel)
D = [1.0, 5.0, 10.0]  # ASSUMED transmit aperture, m
spot = [2.44 * LAM * H_GEO / d for d in D]
put('PV-SPACE-SPOT', 'DERIVED (Airy first-null diameter 2.44 lambda L / D; lambda 858 nm and GEO 35,786 km PUBLISHED; aperture 1 / 5 / 10 m ASSUMED)',
    'receiver spot diameter from GEO, m', round(spot[0], 6), round(spot[1], 6), round(spot[2], 6),
    'Receiver size scales as 1/aperture; sets the ground site footprint for the counsel-held space-beaming side. Beam intensity and safety limits NOT computed (counsel and safety review).',
    'Kopp & Lean 2011 not used here; optics formula textbook', 'Private / Commercial', 'COUNSEL-FILING-CANDIDATE (secrecy/export review)')
lz = [0.30, 0.45, 0.60]; ap = [0.50, 0.70, 0.85]; cv = [0.40, 0.55, ETA_PPC]
chain = [lz[i] * ap[i] * cv[i] for i in range(3)]
put('PV-SPACE-CHAIN', 'DERIVED (laser 0.30 / 0.45 / 0.60 ASSUMED x space-to-ground path and capture 0.50 / 0.70 / 0.85 ASSUMED x converter 0.40 / 0.55 ASSUMED / 0.689 PUBLISHED Fraunhofer ISE 2021)',
    'share of laser input electricity delivered as receiver electricity', round(chain[0], 6), round(chain[1], 6), round(chain[2], 6),
    'Pointer only; below the R2 ground P24 chain at worst because the space path loses more. Value is reach and no wires, not efficiency. Over-unity impossible (product of shares under 1).', 'stage shares', 'Private', 'COUNSEL-FILING-CANDIDATE')
put('PV-SPACE-SUN', 'PUBLISHED (Kopp & Lean 2011, total solar irradiance 1360.8 +/- 0.5 W/m2)', 'W/m2 at 1 AU above the atmosphere', S0 - S0_U, S0, S0 + S0_U,
    'Upper bound on what any orbital collector can intercept per m2; any HelioMesh/Sun ring stage must stay under this times its area.', 'Kopp & Lean 2011', 'Private', 'COUNSEL-FILING-CANDIDATE')

# 2. Space hosts: radiator rejection for the cooling in space (no convection)
eps = [0.80, 0.85, 0.90]; T = [300.0, 350.0, 400.0]
rad = [eps[i] * SIGMA * T[i] ** 4 for i in range(3)]
put('SPACE-RAD', 'DERIVED (Stefan-Boltzmann, sigma 5.670374419e-8 CODATA 2018; emissivity 0.80 / 0.85 / 0.90 and radiator 300 / 350 / 400 K ASSUMED; deep-space sink taken as 0 K, sun-facing load excluded)',
    'W rejected per m2 of one radiating face', round(rad[0], 6), round(rad[1], 6), round(rad[2], 6),
    'Space version of the cooling must dump all heat by radiation; hotter radiators shrink area fast (T^4). Ties to BA seed spreading and tree-vein channels feeding the radiator.', '', 'Private / Military-defensive', 'COUNSEL-FILING-CANDIDATE')
ba = R2['BA-K']
put('SPACE-BA-SPREAD', 'CARRIED PUBLISHED (R2 BA-K: Physics World 9 Jul 2018, about 900 / 1000 / 1300 W/m/K) over copper 401 W/m/K (PUBLISHED, CRC Handbook, 300 K)',
    'BA seed conductivity over copper', round(ba['worst'] / 401, 6), round(ba['mid'] / 401, 6), round(ba['best'] / 401, 6),
    'Spreading under a space radiator hot spot: a 2.244 to 3.242 x better spreader per unit thickness; grown size still caps it (about 4 x 2 x 1 mm PUBLISHED). Making and seeding methods #306 #307 #309 stay secret; only public CVT is cited.', '', 'Commercial / Private', 'PUBLIC SEED + SECRET MAKING')

# 3. Earth-shape speed boost (047 leftover, orbital, held)
vq = 2 * math.pi * R_EQ / T_SID
lat = [45.0, 28.5, 0.0]  # ASSUMED example launch latitudes
put('SPACE-EARTH-SPIN', 'DERIVED (2 pi R / sidereal day, WGS 84 6,378,137 m and 86,164.0905 s PUBLISHED; latitudes 45 / 28.5 / 0 deg ASSUMED examples)',
    'eastward ground speed given free at launch, m/s', round(vq * math.cos(math.radians(lat[0])), 6), round(vq * math.cos(math.radians(lat[1])), 6), round(vq, 6),
    'The earth-shape speed boost project named reads as the known eastward-launch gain; public physics, so only the combination with the units and timing has value; held with the space version.', '', 'Private', 'COUNSEL (space host, filing timing)')

# 4. Rocket ground versions 058-061 (carried, no core trick)
g = R2['RKT-G']
put('RKT-GROUND', 'CARRIED (R2 RKT-G, DERIVED from MODELED JX-PPA-045 exhaust walk)', g['unit'], g['worst'], g['mid'], g['best'],
    'Ground versions take 0.0722 to 0.1729 of exhaust heat into PN-9C cells; filing waits for the space-version filing day; engine core never in text.', '', 'Commercial', 'COUNSEL-FILING-CANDIDATE (timing)')

# 5. F8 see-through relay (055)
put('F8-RELAY', 'CARRIED (R2 RESULTS table, MODELED: 8 to 12 coated relay + layer vs plain periscope; single value carried, no spread in R2)', 'relay match vs plain periscope, x',
    1.718213, 1.718213, 1.718213, 'Strongest held filing candidate on structure; civil version files as 055 after a counsel 35 USC 181 look; any military see-through use stays counsel only.', '', 'Commercial / Military-defensive', 'COUNSEL-FILING-CANDIDATE (U.S.-only first, secrecy review)')

# 6. Pure-energy path, ground (already filed PPA-16) carried
p = R2['P24-PBL']
put('P24-GROUND', 'CARRIED (R2 P24-PBL, DERIVED)', p['unit'], p['worst'], p['mid'], p['best'], 'Already filed (PPA-16 / PN-8A); the private run only stacks the space side on it.', '', 'Commercial', 'FILED (ground) / COUNSEL (space side)')

# 7. Syldrun security layer learning (private, MODELED, 24 passes)
def learn(dist, passes=24, gain=0.35, band=1.0):
    # generic adaptive loop: residual error shrinks by gain each pass toward a floor set by the disturbance
    floor = dist * 0.5; err = 1.5 * dist; curve = []
    for _ in range(passes):
        err = floor + (err - floor) * (1 - gain)
        inside = max(0.0, min(1.0, 1 - max(0.0, err - band * 0.5) / (band)))
        curve.append(round(inside, 6))
    return curve
cw, cm, cb = learn(1.6), learn(0.9), learn(0.3)
lvl = [next(i + 1 for i, v in enumerate(c) if abs(v - c[-1]) < 1e-6) for c in (cw, cm, cb)]
put('SYL-SEC-LEARN', 'MODELED (generic adaptive tracking loop, disturbance 1.6 / 0.9 / 0.3 of the band ASSUMED, gain 0.35 ASSUMED, 24 passes)',
    'share of threat-like disturbance held inside the safe band after 24 learning passes', cw[-1], cm[-1], cb[-1],
    'Learning curve reaches its last value at pass %d / %d / %d (worst / mid / best); the worst case is still rising at pass 24, so more passes help there;' % tuple(lvl) + ' a pointer for the Syldrun security layer (private) and #302 observer; no catch-rate number is claimed or moved from another leftover ( rule).', 'curves in _learning_curves', 'Private', 'PERMANENT TRADE SECRET (security layer) / filed part in PPA-19')
S['_learning_curves'] = dict(worst=cw, mid=cm, best=cb)

# 8. Recapture ledger for private combos (no over-unity)
led = []
def rec(src, route, share_in, conv):
    out = share_in * conv; led.append(dict(source=src, route=route, input_share=round(share_in, 6), converter_assumed=conv, returned_share=round(out, 6), over_unity=out > share_in)); return out
rec('space radiator hot spot', 'BA seed spreader to thermoelectric skin', 1.0, R2['BA-TEG']['best'])
rec('rocket ground exhaust', 'PN-9C split cells thermoelectric skin (R2 BA-TEG mid efficiency, DERIVED)', g['best'], R2['BA-TEG']['mid'])
rec('space-beam receiver waste heat', 'tree-vein loop to store', 1 - ETA_PPC, 0.5)
rec('Syldrun gating idle power', 'shared store (#85 pockets)', 0.1, 0.85)
S['_recapture_ledger'] = led
S['_rules'] = dict(over_unity_found=any(x['over_unity'] for x in led), nuclear_numbers=0, weapon_numbers=0, element_change_numbers=0)

# 9. Items given no numbers on purpose (listed so nothing is dropped)
S['_no_number_items'] = ['TS-M01 to TS-M10 media and Media A / B (needs_sim, file-before-sale trigger)', 'Making methods #282 the-method part, #296 to #299, #308, #310, picks #1 to #4, MS-22 (process secrets)',
    '#306 #307 #309 BA making, seeding, boron target', '#311 to #314 recipes, semiconductors, superconductor, conductors', 'Hyperid making method', 'Protective field dress and GEM protective dress (needs datasheet; protective only)',
    'PN-5A to PN-5D and PN-8H (held drafts, export check)', 'Military sealed B-series and C-series (defensive only)', '36 private science items (test directions only)',
    'Sealed boundary items: element-change trapping, alchemy nuclear side, S-A, S-B, GEM stun (no capability numbers, by the non-harm rule)']
json.dump(S, open(OUT, 'w'), indent=1)
print(len([k for k in S if not k.startswith('_')]), 'sims; over_unity', S['_rules']['over_unity_found'])
