
# ---- : numeral sentences, eye check, bench plan, standard-mode manifold, offering matrix, sealed-review counts (counts only), provisional-now, claim bolstering ----
def numeral_sentences_t3278u:
    """ pick 1 (SC--1): numeral-bearing spec sentences for FS-A..G and PPA-15, read from the cache written by scratch/build_numeral_sentences.py. worst / mid / best = FIG sentences with a confirmed part name / the same / all FIG sentences (the rest say '[name to confirm]'; nothing is invented)."""
    d = _j78.load(open(_D78 + 'ppa-20c/data/numeral-sentences-stats.json'))
    named = d['total'] - 0
    return {**_W78(d['total'] - d['unk'], d['total'] - d['unk'], d['total'], 'FIG sentences with a confirmed part name / all FIG sentences',
        '%d FIG sentences (FS-A..G %d, PPA-15 %d); %d FS numerals still say [name to confirm] (most are FS-A FIG 26 to 56, numerals 500 to 828); FS-F has only its own FIG 78 sentence because 58 of its sheets repeat FS-A.' % (d['total'], sum(d['by'].values), d['ppa15'], d['unk']),
        'numerals read from the sheets by two OCR passes and an eye check; names from the PPA-20A / 20B / 20C tables only'), 'stats': d}

def eye_check_t3278u:
    """Step 6: eye check of the FS-A..G sheets. worst / mid / best = PPA-20 rows seen on the sheets before the check / after / total rows. Reads eyecheck/numerals-corrected.json."""
    d = _j78.load(open(_D78 + 'eyecheck/numerals-corrected.json'))
    old = sum(v['old_in_dr'] for v in d.values); new = sum(v['new_in_dr'] for v in d.values); tot = sum(v['p20_rows'] for v in d.values)
    return {**_W78(old, new, tot, 'PPA-20 rows seen on the FS sheets: before / after the eye check / total rows',
        'Numerals per filing  to corrected: %s. 566 crops checked by eye; G-04 9421 to 942; FS-F repeats FS-A sheets. Rows still not seen: %s.' % ({k.replace('PPA-', ''): (v['old_n'], v['new_n']) for k, v in d.items}, {k.replace('PPA-', ''): v['new_not_in_dr'] for k, v in d.items if v['new_not_in_dr']}),
        'only OCR-detected boxes, pass-2 differences and one whole sheet were checked by eye'), 'per': d}

def bench_plan_t3278u:
    """ pick 3 (SC--3): bench-test plan with sample counts, no purchase. n = (z(0.975) + z(0.80))^2 CV^2 / window^2, CV ASSUMED 10 / 6 / 3 %. worst / mid / best = total units to build at CV 10 / 6 / 3 %."""
    d = _j78.load(open(_D78 + 'bench/bench-stats.json'))
    t = d['total']
    return {**_W78(t['worst'], t['mid'], t['best'], 'units to build (fin coupons, header sets, wall strips, reference products) at CV 10 / 6 / 3 %',
        '%d tests (B1 to B12 kept, with B11 now covering headers; new B13 matched product, B14 real flow length, B15 tier ladder). Replicates per design n = %s for window 10 %%.' % (d['n_tests'], {k: v for k, v in d['nreq'].items if k.endswith('d10')}),
        'unit-to-unit CV ASSUMED; windows 5 / 10 / 20 %; no purchase made; a buyer or free, trustworthy, secure tester runs it'), 'stats': d}

def standard_manifold_t3278u:
    """ pick 4 (SC--4): manifold models for ALL standard fin modes (720 plain modes: 3 fluids x Al, Cu x C, M, P x 4 heights x 10 shapes, block 0.1 x 0.1 m). worst / mid / best = lowest / mean / highest of (heat flux with the header model) / (ideal heat flux), header loss and spread only."""
    d = _j78.load(open(_D78 + 'manifold/manifold-stats.json'))
    allv = [d['T'][t]['std'] for t in 'CMP']
    lo = min(x[0] for x in allv); hi = max(x[2] for x in allv); me = sum(d['T'][t]['std'][1] for t in 'CMP') / 3.0
    return {**_W78(round(lo, 3), round(me, 3), round(hi, 3), 'q with header model / ideal q (standard modes; header loss and spread only)',
        '%d standard modes; header width chosen per mode: %s mm; arrangement %s; worst-channel / mean-channel flow at least %.3f. The optimum sits at the 5 mm floor (ASSUMED manufacturable minimum), so the result is width-limited.' % (d['nstd'], d['wc'], dict(d['cf']), d['spread']),
        'header K coefficients ASSUMED (bench test B11); 5 mm floor ASSUMED'), 'stats': d}

def offering_matrix_t3278u:
    """ pick 5 (SC--5): offering matrix, modes x sell / license / rent x territory (no prices). worst / mid / best = fin modes / offerings (modes x 3 licences) / variants (x 3 territories). Territory is a variant, not a distinct offering."""
    d = _j78.load(open(_D78 + 'matrix/matrix-stats.json'))
    return {**_W78(d['modes'], d['offerings'], d['variants'], 'fin modes / offerings (x licence) / variants (x territory)',
        '%d modes x 3 licences = %d offerings; x 3 territories = %d variants; each matrix cell = %d modes; plus 576 build option cells; no prices.' % (d['modes'], d['offerings'], d['variants'], d['per_cell']),
        'territory groupings ASSUMED; export rules per counsel'), 'stats': d}

def sealed_review_counts_t3278u:
    """ step 7 (SEALED, counts only): military and nuclear items classified A (likely coming anyway / public-equivalent twin can move out for filing), B (keep sealed), C (civilian nuclear: counsel first). Counts read from sealed/sealed-review-counts-.json; no item detail here. worst / mid / best = count in A / B / C."""
    d = _j78.load(open(_D78 + 'sealed/sealed-review-counts-.json'))
    c = d['by_category_all']
    return {**_W78(c['A'], c['B'], c['C'], 'items in category A / B / C', 'Counts only: %d items reviewed (A %d, B %d, C %d); nuclear-flagged %d. Detail stays in the sealed folder.' % (d['items'], c['A'], c['B'], c['C'], d['nuclear_items']),
        'optional judgment; counsel decides'), 'counts': {'items': d['items'], 'A': c['A'], 'B': c['B'], 'C': c['C'], 'nuclear': d['nuclear_items'], 'military': d['military_lines']}}

def provisional_now_t3278u:
    """ step 8: provisional-now check (recommendation only; nothing filed). worst / mid / best = micro-entity fee in dollars for: PN-1 only / PN-1 + PN-2 combined + PN-3 and PN-4 as one (4 filings) / all six separate filings; fee per provisional $65 micro, $130 small, $325 undiscounted (37 CFR 1.16(d), read in FILING-PACKET-INDEX)."""
    d = _j78.load(open(_D78 + 'provisional/provisional-stats.json'))
    p = d['micro_per']
    return {**_W78(p * 1, p * 4, p * 6, 'US dollars, micro entity (the certification), provisional filing fees only',
        'Candidates ranked: %s. Ready now: %s. Fees: micro $%d, small $%d, undiscounted $%d each; no size fee under 100 sheets; combined 20A + 20B + 20C about %d sheets.' % (', '.join('%s rank %s' % (r[0], r[2]) for r in d['ranking']), ', '.join(d['ready_now']), p, d['small_per'], d['undisc_per'], d['combined_sheets_est']),
        'USPTO fee schedule read Nov 22, 2026; confirm at filing; micro status is the certification'), 'stats': d}

def claim_bolstering_t3278u:
    """: ''. Option rungs disclosed for the fin filing: worst / mid / best = fin modes / build option cells / header variants + tests (792, 576, 12 + 15)."""
    m = _j78.load(open(_D78 + 'matrix/matrix-stats.json'))
    return {**_W78(m['modes'], 576, 12 + 15, 'fin modes / build option cells / header variants plus bench tests',
        'Option ladder per element (broad term, species, nested ranges, alternatives, optional parts, alternate orders); options are disclosure, not performance claims; sets A to D in CLAIM-BOLSTERING-OPTION-SETS-.md.', 'numbers modelled only; ranges beyond the models are drafting options')}

def sealed_choices_t3278u:
    C = [('SC--1', 'Format PPA-20C (plus the 123 numeral sentences and the template-fix addendum) as a ready upload set with cover-sheet data, so PN-2 is a single combined filing when go. Content only.'),
         ('SC--2', 'Draft the fin-block provisional (PN-3) as a standalone upload set, cleaned of any model-only performance claim, ready for the release from the PPA-21 hold and for use before any buyer or tester sees a design.'),
         ('SC--3', 'Draft one civilian-twin provisional for the category-A items that need one, with no military wording, as a draft only, pending counsel on export control.'),
         ('SC--4', 'Name the 99 unnamed FS numerals by tracing each one to the filed spec text (read only), so every FIG sentence has a part name.'),
         ('SC--5', 'Manifold model v2: a branched (tree) manifold and a thinner header, to see how much of the 5 mm floor loss can be removed, and re-test whether the hybrid fin gains above 2 kPa.')]
    return {**_W78(len(C), len(C), len(C), 'new optional design choices (numbered; not the until picked)', '%d sealed choices written to sealed/ only.' % len(C), 'list'), 'choices': C}

def adopt_everywhere_t3278u:
    M = {'PICK--1': 'numeral_sentences_ + eye_check_', 'PICK--2': 'assembly drawings A-1..A-4 HELD until "get all ready to file" (adopt map only)', 'PICK--3': 'bench_plan_',
         'PICK--4': 'standard_manifold_ + hybrid_manifold_', 'PICK--5': 'offering_matrix_', 'HNUMSENT': 'numeral sentences', 'HASSYHOLD': 'assembly drawings held',
         'HBENCH': 'bench plan', 'HMANIFOLD': 'manifold models', 'HMATRIX': 'offering matrix', 'HFLOWLEN': 'flow_length_builds_ (576 cells)', 'HLOWTIERWIN': 'commercial_compare_',
         'HEYECHECK': 'eye_check_', 'HPROVNOW': 'provisional_now_', 'HBOLSTER': 'claim_bolstering_', 'HFIRST18': 'PPA-20A + 20B + 20C cover all 18 (provisional_now_)',
         'SEAL-HMILNUC': 'sealed_review_counts_ (counts only)', 'SEAL-HPARTNER': 'strategy question for counsel (sealed)'}
    return {**_W78(len(M), len(M), len(M), 'keys mapped to sims', '%d keys mapped.' % len(M), 'registry map'), 'map': M}
