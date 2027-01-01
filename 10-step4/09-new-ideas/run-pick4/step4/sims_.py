
# ===== : PICK--1..4 (PPA-20C draft, template fix, standard fin block, hybrid fin option) =====
import json as _j76
_W76 = W
_D76 = '/workspace/legal/09-new-ideas/run-pick4-/ppa-20c/data/'
_TIER76 = (('C', 'least', 2e3), ('M', 'mid', 1e4), ('P', 'best', 5e4))     # tier -> pump class (ASSUMED pump classes, same as )
_HGT76 = (0.06, 0.10, 0.15, 0.30)
_COMMON76 = ('plate (stretched vertical rect duct)', 'louvered plate', 'wavy plate', 'offset-strip plate', 'pin round')     # commons tree
_HIS76 = ('hex honeycomb (the hex lattice)', 'pin hex (the hex)', 'pin elliptical', 'gyroid TPMS sheet lattice', 'open-cell metal foam')   # the-own-shapes tree
_DEF76 = {'water': ('louvered plate', 'wavy plate'), 'dielectric (fluorinated class)': ('wavy plate',), 'oil (mineral-oil class)': ('pin elliptical',)}    # the named standard shapes per fluid
_LIC76 = ('sell', 'license', 'rent')
_TERR76 = ('US only', 'US + allies', 'global')

def _best76(fl, mat, shape, dP, H, dT=20.0, L=0.10, wallflow=False):
    """Best manufacturable (gap >= 0.2 mm and wall >= 0.2 mm; foam any solid fraction; holes >= 0.2 mm when wall-flow) design of one shape at one height and pump class. Returns (q, pump, mass, t, S, pat) or None."""
    best = None
    ts = _tlist73(shape); ss = _slist73(shape)
    pats = ((2e-4, 0.10), (2e-4, 0.20)) if wallflow else ((0.0, 0.0),)
    for t in ts:
        if shape not in _PLATE73 and False: continue
        if (not shape.startswith('open')) and t < 2e-4: continue
        for S in ss:
            if S < 2e-4: continue
            for pat in pats:
                if wallflow and shape != 'plate (stretched vertical rect duct)': continue
                try: q, pump, dPu, mass, U = _liq_q73(shape, fl, dP, H, t, S, mat, pat, wallflow, dT, L)
                except Exception: continue
                if best is None or q > best[0]: best = (q, pump, mass, t, S, pat)
    return best

def standard_fin_block_t3276u(dT=20.0, L=0.10):
    """ pick 3 (SC--3): the best-per-fluid pumped thin fin as the STANDARD cooling block in campus and rack builds, KEEPING every C / M / P tier and license option as a separate selectable mode ('').
    Standard block = pumped plate or pin fin field on a base, 100 mm default height, practical gap and wall >= 0.2 mm; the named defaults: water louvered or wavy Al, dielectric wavy, oil elliptical pin; Cu option. Older fin modes (round pin, hex pin, hex honeycomb, gyroid, foam, plain plate, offset-strip) stay as options, plus the hybrid wall-flow mode. Tiers: C = 2 kPa pump class (least), M = 10 kPa (mid), P = 50 kPa (best) (ASSUMED pump classes). Trees (): main (best per fluid / tier), commons (common shapes, Al), the shapes. Offerings = modes x license kind (sell / license / rent); territory (US only / US + allies / global) counted as variants. No prices or $ values."""
    modes = []; fls = list(_LIQ73)
    for fl in fls:
        for mat in _MAT73:
            for tier, tn, dP in _TIER76:
                for H in _HGT76:
                    for shape in _COMMON76 + _HIS76:
                        b = _best76(fl, mat, shape, dP, H, dT, L)
                        if b: modes.append({'fluid': fl, 'material': mat, 'tier': tier, 'pump_Pa': dP, 'H_mm': round(H * 1e3), 'shape': shape, 'wall_or_solid': b[3], 'gap_m': b[4], 'q_W_m2': round(b[0]), 'pump_W_m2': round(b[1], 1), 'mass_kg_m2': round(b[2], 2), 'tree': 'commons' if (shape in _COMMON76 and mat == 'Al') else ('the shapes' if shape in _HIS76 else 'commons shapes, Cu'), 'kind': 'plain'})
                    b = _best76(fl, mat, 'plate (stretched vertical rect duct)', dP, H, dT, L, True)
                    if b: modes.append({'fluid': fl, 'material': mat, 'tier': tier, 'pump_Pa': dP, 'H_mm': round(H * 1e3), 'shape': 'HYBRID plain fins + perforated supply-return wall (option, not default)', 'wall_or_solid': b[3], 'gap_m': b[4], 'q_W_m2': round(b[0]), 'pump_W_m2': round(b[1], 1), 'mass_kg_m2': round(b[2], 2), 'tree': 'the shapes', 'kind': 'hybrid option'})
    # main tree: best per fluid x tier x height (any shape, any material)
    main = {}
    for m in modes:
        if m['kind'] != 'plain': continue
        k = (m['fluid'], m['tier'], m['H_mm'])
        if k not in main or m['q_W_m2'] > main[k]['q_W_m2']: main[k] = m
    n_main = len(main)
    for m in modes:
        k = (m['fluid'], m['tier'], m['H_mm'])
        if m['kind'] == 'plain' and main[k] is m: m['tree'] = 'main (best of the best)'
    # defaults at 100 mm, Al, per fluid and tier
    dflt = {}
    for fl in fls:
        dflt[fl] = {}
        for tier, tn, dP in _TIER76:
            cand = [m for m in modes if m['fluid'] == fl and m['material'] == 'Al' and m['tier'] == tier and m['H_mm'] == 100 and m['kind'] == 'plain']
            top = max(cand, key=lambda m: m['q_W_m2']); topns = max([m for m in cand if not m['shape'].startswith('open')], key=lambda m: m['q_W_m2'])
            nm = max([m for m in cand if m['shape'] in _DEF76[fl]], key=lambda m: m['q_W_m2'])
            cu = max([m for m in modes if m['fluid'] == fl and m['material'] == 'Cu' and m['tier'] == tier and m['H_mm'] == 100 and m['kind'] == 'plain' and m['shape'] == nm['shape']], key=lambda m: m['q_W_m2'])
            dflt[fl][tier] = {'default': nm, 'default_Cu': cu, 'model_best': top, 'model_best_no_foam': topns, 'gap_to_model_best_pct': round(100 * (1 - nm['q_W_m2'] / top['q_W_m2']), 1)}
    lo = [min(dflt[fl][t]['default']['q_W_m2'] for fl in fls) for t, _, _ in _TIER76]
    n_modes = len(modes); n_off = n_modes * len(_LIC76)
    parts = _STD_PARTS76; steps = _STD_STEPS76; bench = _STD_BENCH76
    txt = ' | '.join('%s: C/M/P %s W/m2 (default %s)' % (fl, ' / '.join('{:,}'.format(dflt[fl][t]['default']['q_W_m2']) for t, _, _ in _TIER76), dflt[fl]['M']['default']['shape'].split(' (')[0]) for fl in fls)
    return {**_W76(lo[0], lo[1], lo[2], 'W per m2 of footprint, standard block H 100 mm Al, default shape, WEAKEST fluid at C / M / P (2 / 10 / 50 kPa)',
        'Standard fin block: %d selectable modes (%d tier-height-material-shape cells incl. %d hybrid-option modes); %d offerings (modes x %s); territory variants x%d not counted as distinct. Defaults at 100 mm Al: %s. Model-best differs from the named default by up to %.0f%% (see gap_to_model_best); older modes stay as options.' % (n_modes, n_modes, sum(1 for m in modes if m['kind'] != 'plain'), n_off, '/'.join(_LIC76), len(_TERR76), txt, max(dflt[fl][t]['gap_to_model_best_pct'] for fl in fls for t, _, _ in _TIER76)), 'same ASSUMED compact-fin multipliers and pump classes as ; bench test'),
        'modes': modes, 'n_modes': n_modes, 'n_offerings': n_off, 'n_main_tree': n_main, 'defaults': dflt, 'parts': parts, 'steps': steps, 'bench': bench, 'licenses': _LIC76, 'territories': _TERR76,
        'tiers': {t: {'name': tn, 'pump_Pa': dP, 'n_modes': sum(1 for m in modes if m['tier'] == t)} for t, tn, dP in _TIER76}}

_STD_PARTS76 = [
 ('Base plate', 'Under the device or heat source', 'Spreads heat into the fin field', 'Al (k about 200) or Cu (k about 390); thickness ASSUMED 3 mm to 5 mm'),
 ('Fin field', 'On the base plate, facing the flow', 'Carries heat into the liquid; shape per fluid (louvered or wavy plate for water, wavy plate for dielectric, elliptical pin for oil; older shapes as options)', 'Al or Cu; gap and wall at least 0.2 mm; default height 100 mm (60, 150, 300 mm options)'),
 ('Flow shroud / cover', 'Over the fin field', 'Forces all flow through the gaps, none over the tips', 'Same metal, or polymer cover'),
 ('Inlet manifold', 'At the cold end of the fins', 'Spreads flow evenly over the fin field', 'Metal or polymer'),
 ('Outlet manifold', 'At the warm end', 'Collects flow', 'Metal or polymer'),
 ('Ports', 'On the manifolds', 'Liquid in and out', 'Fittings'),
 ('Strainer', 'Ahead of the inlet manifold', 'Protects gaps under 1 mm from particles; mesh ASSUMED about 100 micrometres', 'Mesh'),
 ('Seal or braze joint', 'Between base, shroud and manifolds', 'Keeps the liquid in', 'Gasket, braze or bond'),
 ('Thermal interface', 'Between device and base', 'Moves heat into the base', 'Paste, pad or solder'),
 ('Sensor pockets and pressure taps', 'Base, inlet and outlet', 'Measure temperature and pressure drop during the bench test', 'Thermocouples, pressure ports'),
 ('Pump of the chosen class', 'In the loop', 'C about 2 kPa, M about 10 kPa, P about 50 kPa over the flow length (ASSUMED classes)', 'Pump'),
 ('Hybrid wall (option mode only)', 'One perforated supply-return wall among plain fins', 'Lets flow cross the wall at low pump pressure only', 'Same metal, holes 0.2 mm or larger')]
_STD_STEPS76 = [
 '(1) Choose the fluid, the tier (C, M or P), the material (Al or Cu) and the shape mode from the mode table.',
 '(2) Make the fin field to the mode: stamp or fold (louvered or wavy), skive or machine (plate, pins), or print or cast (honeycomb, gyroid); keep gap and wall at or above 0.2 mm.',
 '(3) Bond the fin field to the base plate (braze, solder or diffusion bond; Cu or Al to match).',
 '(4) Fit the shroud so no flow bypasses the fins.',
 '(5) Fit the inlet and outlet manifolds, the ports and the strainer.',
 '(6) Fit the seals or finish the braze; fit the sensor pockets and pressure taps.',
 '(7) Pressure test and leak test, then flush and fill with the fluid.',
 '(8) Mount the block on the device or heat source with the thermal interface.',
 '(9) Connect the pump of the chosen class and run the bench test list.',
 '(10) For the hybrid mode only: replace one fin with the perforated supply-return wall and add the supply and return manifold; use only below about 5 kPa.']
_STD_BENCH76 = [
 'B1: pressure drop against flow for each shape and gap (checks the Shah-London and compact-fin multipliers; louver j 1.7 and f 2.2, wavy 1.35 and 1.6, offset 2.0 and 3.5 are ASSUMED).',
 'B2: heat removed at 20 K for each fluid, shape and tier against the model value.',
 'B3: fluid temperature rise along the flow length (checks the capacity-rate cap).',
 'B4: elliptical pin Euler and Nusselt multipliers (0.6 and 0.9 are ASSUMED).',
 'B5: gyroid and foam correlations (extrapolated; test before use).',
 'B6: gap clogging and strainer mesh with real particles; fouling over time.',
 'B7: corrosion and erosion of 0.2 mm walls in water and dielectric.',
 'B8: pump power against the model (flow times pressure).',
 'B9: orientation and air-bubble sensitivity.',
 'B10: Al against Cu fin efficiency at 100 mm to 300 mm height.',
 'B11: hybrid wall: hole fabrication at 0.2 mm, manifold loss, and gain against plain fins at 2 kPa and 5 kPa.',
 'B12: repeat each tier after 1000 hours.']

def hybrid_fin_option_t3276u(dT=20.0, L=0.10):
    """ pick 4 (SC--4): the hybrid fin = plain thin fins plus one perforated supply-return wall, as an OPTION mode (default OFF), flagged as a low-pump-pressure benefit only. Al, practical holes (>= 0.2 mm) and gaps (>= 0.2 mm), 100 mm and 60 mm fins, three fluids, pump pressure scanned 0.5 to 50 kPa. Compared with (a) the best plain PLATE-type fin and (b) the best plain fin of ANY shape (pins and foam too), with a manifold overhead of 0 / 10 / 20 % of the footprint taken off the wall-flow result (the manifold itself is not modelled; the overhead is an ASSUMED penalty). worst / mid / best = lowest-fluid net gain vs the best plain fin of any shape at 2 kPa with 20 / 10 / 0 % overhead."""
    grid = (500, 1000, 2000, 3000, 5000, 10000, 20000, 50000); res = {}
    for H in (0.06, 0.10):
        res[H] = {}
        for fl in _LIQ73:
            rows = []
            for dP in grid:
                bw = _best76(fl, 'Al', 'plate (stretched vertical rect duct)', dP, H, dT, L, True)
                plate = max(_best76(fl, 'Al', s, dP, H, dT, L)[0] for s in _PLATE73 if _best76(fl, 'Al', s, dP, H, dT, L))
                anyp = max(_best76(fl, 'Al', s, dP, H, dT, L)[0] for s in _SH73 if _best76(fl, 'Al', s, dP, H, dT, L))
                rows.append({'dP_Pa': dP, 'wall_q': round(bw[0]), 'plate_q': round(plate), 'any_q': round(anyp), 'vs_plate': round(bw[0] / plate, 3), 'vs_any': round(bw[0] / anyp, 3), 'net10_vs_any': round(0.9 * bw[0] / anyp, 3), 'net20_vs_any': round(0.8 * bw[0] / anyp, 3), 'hole_mm': bw[5][0] * 1e3, 'porosity': bw[5][1]})
            res[H][fl] = rows
    def at(H, fl, dP): return [r for r in res[H][fl] if r['dP_Pa'] == dP][0]
    w = min(at(0.10, fl, 2000)['net20_vs_any'] for fl in _LIQ73); m = min(at(0.10, fl, 2000)['net10_vs_any'] for fl in _LIQ73); b = min(at(0.10, fl, 2000)['vs_any'] for fl in _LIQ73)
    cross = {}
    for H in res:
        for fl in res[H]:
            k = '%s H %d mm' % (fl, round(H * 1e3)); ok = [r['dP_Pa'] for r in res[H][fl] if r['vs_any'] > 1.0]; ok20 = [r['dP_Pa'] for r in res[H][fl] if r['net20_vs_any'] > 1.0]
            cross[k] = {'largest dP with gain vs any plain fin (no overhead)': max(ok) if ok else None, 'largest dP with gain, 20% overhead': max(ok20) if ok20 else None}
    return {**_W76(w, m, b, 'wall-flow result / best plain fin of any shape at 2 kPa, 100 mm, Al, practical holes; lowest fluid; 20 % / 10 % / 0 % manifold overhead',
        'Hybrid fin option: net gain vs best plain fin at 2 kPa (100 mm): %s. Largest pump pressure with any gain: %s. Gain exists only at low pump pressure and shrinks or vanishes above about 5 kPa; not default; manifold unmodelled.' % (', '.join('%s %.2f/%.2f/%.2f' % (fl.split(' (')[0], at(0.10, fl, 2000)['net20_vs_any'], at(0.10, fl, 2000)['net10_vs_any'], at(0.10, fl, 2000)['vs_any']) for fl in _LIQ73), '; '.join('%s: %s' % (k, v['largest dP with gain vs any plain fin (no overhead)']) for k, v in cross.items)), 'laminar hole + orifice + 1/3-law supply channel; ASSUMED hole Nu; overhead is an ASSUMED penalty; bench test B11'),
        'res': {str(round(H * 1e3)): v for H, v in res.items}, 'cross': cross, 'default': 'OFF'}

def fin_flow_length_sensitivity_t3276u(dT=20.0):
    """Improve lead found while building the standard block: the footprint-based heat flux depends on the flow length L (the model uses 0.1 m). Standard default at 100 mm, Al, mid tier (10 kPa), per fluid, L = 0.05 / 0.1 / 0.2 / 0.3 m. worst / mid / best = ratio q(L 0.3 m)/q(L 0.1 m) lowest / mean / highest over fluids."""
    out = {}
    for fl in _LIQ73:
        sh = _DEF76[fl][0]; out[fl] = {}
        for L in (0.05, 0.1, 0.2, 0.3):
            b = _best76(fl, 'Al', sh, 1e4, 0.10, dT, L); out[fl][L] = round(b[0])
    r = [out[fl][0.3] / out[fl][0.1] for fl in out]
    return {**_W76(round(min(r), 3), round(sum(r) / 3, 3), round(max(r), 3), 'q at L 0.3 m / q at L 0.1 m (default shape, 100 mm, Al, 10 kPa)',
        'Flow-length sensitivity (W/m2, default shape): ' + ' | '.join('%s: %s' % (fl, {k: v for k, v in o.items}) for fl, o in out.items) + '. A longer path lowers the heat flux per footprint area (the same 10 kPa spread over more length, and more fluid heat-up); a shorter path raises it. Choose L with the rack layout; bench test B3.', 'same model; ASSUMED pump classes'), 'by_L': out}

def filing_drawing_numeral_crosscheck_t3276u:
    """Drawing-list and reference-numeral cross-check for all 18 filed applications ( pick 2). Cached from the filed drawings PDFs (text layer for PPA-1..6 and 14..18; OCR of the raster sheets for FS-A..G) and the filed spec texts. worst / mid / best = filed with a parts list / filed with numerals in BOTH drawings and spec text / filed with numerals in their drawings."""
    d = _j76.load(open(_D76 + 'crosscheck-data.json'))
    n_parts = sum(1 for v in d.values if v['parts_list']); both = sum(1 for v in d.values if v['n_both'] >= 10); drn = sum(1 for v in d.values if v['n_dr_nums'] > 0)
    asm = sum(1 for v in d.values if v['assembly_figs_in_filed'])
    fs = [k for k in d if k.startswith('PPA-FS')]
    return {**_W76(n_parts, both, drn, 'filed applications (of 18): with a parts list / numerals in both drawings and spec text / numerals in drawings',
        'Cross-check of 18 filed: parts list %d, assembly drawing 0, ordered parts assembly 0 (a making-method flow chart exists in %d: PPA-2 FIG. 3, PPA-3 FIG. 5, PPA-17 FIG. 59); numerals in drawings %d; in both %d; FS-A..G drawings are raster, numerals found by OCR (verify visually); their spec text carries no numerals.' % (n_parts, asm, drn, both), 'cached parse of the filed PDFs; OCR may misread digits'), 'rows': d, 'fs_ocr': fs}

def ppa20c_build_detail_t3276u:
    """PPA-20C draft: parts rows, sub-assemblies, steps and assembly-drawing counts for PPA-14..18 ( pick 1). worst / mid / best = lowest / mean / highest share of each filing's drawing numerals that appear as rows in the PPA-20C parts tables."""
    st = _j76.load(open(_D76 + 'ppa20c-stats.json')); cc = _j76.load(open(_D76 + 'crosscheck-data.json')); rw = _j76.load(open(_D76 + 'ppa20c-rows.json'))
    share = {}
    for f, v in st['stats'].items:
        rr = rw[f]['rows']; nd = cc[f]['n_dr_nums']; indr = sum(1 for r in rr if r['in_drawing']); share[f] = round(indr / nd, 3)
    vals = list(share.values)
    return {**_W76(min(vals), round(sum(vals) / len(vals), 3), max(vals), 'share of drawing numerals covered by PPA-20C parts rows (min / mean / max over 5 filings)',
        'PPA-20C: %d parts rows, %d sub-assemblies, %d assembly steps, %d assembly drawings listed over PPA-14..18; coverage by filing %s.' % (st['total_rows'], sum(v['sa'] for v in st['stats'].values), sum(v['steps'] for v in st['stats'].values), sum(v['drawings'] for v in st['stats'].values), share), 'cached parse; assembly order PROPOSED, not stated in the filings'), 'stats': st['stats'], 'share': share}

def template_fix_t3276u:
    """PPA-20 template-fix addendum ( pick 2): thin 20B lists filled with new rows, assembly drawing lists added. worst / mid / best = FS-F rows before / FS-F rows after / total rows added across FS-B..G."""
    a = _j76.load(open(_D76 + 'addendum-stats.json')); cc = _j76.load(open(_D76 + 'crosscheck-data.json'))
    before = cc['PPA-FS-F']['p20_rows']; fsf = a['added']['FS-F 64/205,084']
    return {**_W76(before, before + fsf, a['n_added'], 'FS-F rows before / after the addendum / total rows added for FS-B..G',
        'Template fix: %d new rows (%s); new numerals 1101..%d are NOT in the filed drawings; %d new assembly drawings proposed for the 13 covered sections; PPA-20A / 20B untouched.' % (a['n_added'], a['added'], 1100 + a['n_added'], a['n_new_assembly_13']), 'cached build'), 'added': a['added'], 'n_added': a['n_added']}

def sealed_choices_t3276u:
    C = [('SC--1', 'Add reference numerals to the spec text of FS-A..G and PPA-15 so text and drawings use the same numerals (draft the numeral-bearing sentences from the cross-check table), content only.'),
         ('SC--2', 'Redraw / draw the assembly drawings A-1..A-4 for the 18 filed as patent-style figures (draft SVG set), content only.'),
         ('SC--3', 'Bench-test the standard fin block with the 12 test list: build a tiny test plan with sample counts for the assumed multipliers (louver, wavy, elliptical pin, gyroid, foam), no purchases.'),
         ('SC--4', 'Wall-flow hybrid fin: a manifold model (supply and return channel losses) to replace the assumed manifold overhead, so the 2 kPa gain can be confirmed or dropped.'),
         ('SC--5', 'Offering matrix document: modes x sell / license / rent x territory as a one-page table (no prices), for the tier trees.')]
    return {**_W76(len(C), len(C), len(C), 'new optional design choices (numbered; not the until picked)', '%d sealed choices written to sealed/ only.' % len(C), 'list'), 'choices': C}

def adopt_everywhere_t3276u:
    M = {'PICK--1': 'ppa20c_build_detail_', 'PICK--2': 'filing_drawing_numeral_crosscheck_ + template_fix_', 'PICK--3': 'standard_fin_block_ (C/M/P tiers + license options kept)', 'PICK--4': 'hybrid_fin_option_', 'HPPA20C': 'PPA-20C draft', 'HTEMPLATEFIX': 'template fix addendum', 'HFINSTD': 'standard fin block', 'HFINHYBRID': 'hybrid fin option mode', 'COND--3': 'tier ladder keeps C/M/P and license options (792 modes)', 'CHOICE--1..5': 'sealed_choices_'}
    return {**_W76(len(M), len(M), len(M), 'keys mapped to sims', '%d keys mapped.' % len(M), 'registry map'), 'map': M}
